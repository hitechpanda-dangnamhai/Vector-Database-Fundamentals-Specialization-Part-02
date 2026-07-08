# Vector Search trong Cassandra — Triển khai 4 bước
> Chain gối đầu: đuôi node trước = đầu node sau. Ưu tiên độ phủ. Thuật ngữ giữ tiếng Anh, giải thích tiếng Việt. (Apache Cassandra 5.0 + DataStax, giữa 2026)

> ⚠️ HAI ĐÍNH CHÍNH bài gốc: (1) index là **SAI** (Storage-Attached Index), KHÔNG phải "SAS"/secondary index. (2) truy vấn dùng **`ORDER BY col ANN OF [vec] LIMIT k`**, KHÔNG dùng `=`/`>=` trên cột vector.

---

## CHAIN — Vấn đề & lợi thế Cassandra
chủ shop e-commerce muốn dựng **hệ gợi ý AI**: khách thích một kiểu giày → chỉ ra sản phẩm **tương tự** => keyword search không làm được điều "tương tự về kiểu dáng" => Cassandra 5.0 vector search làm được: biến mỗi sản phẩm thành vector, tìm vector gần vector khách thích => điểm hấp dẫn riêng: hệ gợi ý chạy trên nền **phân tán always-on**, hợp petabyte dữ liệu + không được downtime

## CHAIN — Khung 4 bước (xương sống)
**B1 Create vector keyspace & table**: cột `VECTOR<FLOAT, N>` => **B2 Create vector index (SAI)**: `USING 'sai'` => **B3 Load vector data**: sinh embedding + `INSERT` => **B4 Execute vector search queries**: `ORDER BY col ANN OF [vec] LIMIT k`

## CHAIN — Thuật ngữ
**`VECTOR<FLOAT, N>`** = kiểu dữ liệu mới của 5.0, lưu vector N chiều số thực, N cố định = số chiều model => đánh index cột vector cho ANN bằng **SAI (Storage-Attached Index)** — khung index gắn theo SSTable => tìm gần đúng bằng **ANN (Approximate Nearest Neighbor)**, nhanh, scale — Cassandra **chỉ hỗ trợ ANN**, không exact KNN cho vector => chạy ANN bằng toán tử CQL **`ANN OF`** => lấy điểm giống bằng hàm **`similarity_cosine / similarity_dot_product / similarity_euclidean`**

## CHAIN — Bước 1: keyspace & table
vector nằm **cùng bảng** với metadata (giá, category) => chọn `N` = số chiều model (USE=512, OpenAI 3-small=1536) => `product_id` là **partition key** => khai cột `embedding VECTOR<FLOAT, 512>` => có thể thêm vào bảng có sẵn: `ALTER TABLE ... ADD embedding VECTOR<FLOAT, 512>`

## CHAIN — Bước 2: SAI index (tên đúng)
tạo index: Apache `CREATE INDEX ... USING 'sai'`, DataStax `CREATE CUSTOM INDEX ... USING 'StorageAttachedIndex'` => chọn **`similarity_function`** trong OPTIONS (`cosine | dot_product | euclidean`) => SAI (không phải "SAS") gắn theo SSTable, **tự duy trì khi flush/compaction**, không rebuild toàn cluster => chọn similarity_function **ngay lúc tạo index** — đổi sau phải **drop & tạo lại** index

## CHAIN — Bước 3: load vector data
sinh embedding (USE, như bài MongoDB) rồi INSERT qua `cassandra-driver` => load model → `model.embed(descs)` → tensor [n,512] → `.arraySync()` → `t.dispose()` (dọn tensor) => INSERT: vector truyền vào **như mảng số thực** (driver mới hỗ trợ kiểu vector), dùng `{prepare: true}`

## CHAIN — Bước 4: ANN query (cú pháp ĐÚNG)
cú pháp đúng: **`ORDER BY embedding ANN OF [qvec] LIMIT k`** => KHÔNG có toán tử `=`/`>=` trên cột vector (đây là đính chính bài gốc) => kèm `similarity_cosine(embedding, qvec) AS score` để lấy điểm giống => `similarity_cosine` trả điểm **0..1** (1 = giống nhất) => thực tế **không** filter vector bằng `>=`; lấy top-k bằng `ANN OF ... LIMIT`, rồi đọc điểm qua `similarity_cosine` để hiển thị/lọc ở tầng app

## CHAIN — Cosine vs dot_product (điểm normalize)
`similarity_cosine` **không cần normalize** (nó chia chuẩn sẵn), trả 0..1 => `dot_product` thì **cần** vector đã normalize => vector chưa normalize + dot_product = **kết quả vô nghĩa (im lặng)** => nên chọn hàm khớp với index đã tạo

## CHAIN — SAI + ANN hoạt động thế nào
**SAI** (CEP-7) là khung index modular gắn theo **SSTable** => vector index (CEP-30) là một **extension của SAI** — không viết lại engine index => thuật toán ANN: Apache Cassandra dùng **HNSW của Apache Lucene**; DataStax dùng **JVector** (DiskANN-inspired, index trên đĩa khi vector quá lớn cho RAM) => vì index gắn SSTable nên nó **tự tham gia compaction/repair**, không cần hệ index ngoài

## CHAIN — Partition key × ANN (điểm tinh tế)
Cassandra vốn bắt query theo **partition key** => nhưng ANN search là **cross-partition** (tìm khắp bảng theo similarity) => nên ANN query quét index trên **các node** rồi coordinator gộp top-k → có chi phí **fan-out** => kết hợp ANN với **predicate trên partition key** (nếu có) giúp thu hẹp phạm vi → nhanh hơn (vd tìm sản phẩm tương tự trong một category) => vậy thiết kế bảng vector vẫn cần cân nhắc partition, ANN không xoá bỏ mọi quy tắc modeling

## CHAIN — Ràng buộc "no overwrite/delete"
tài liệu nói rõ: vector search tối ưu trên bảng **KHÔNG overwrite/delete cột vector**; cột vector hay đổi → **search chậm đi** => lý do gắn với LSM: update/delete tạo bản mới + **tombstone** => SAI vector index phải theo dõi nhiều phiên bản qua SSTable, rồi compaction phải dựng lại cấu trúc ANN => best practice: thiết kế vector như **append-only** (ghi bản ghi mới thay vì sửa vector cũ) => đây là khác biệt tư duy lớn so với MongoDB (update embedding tại chỗ thoải mái hơn)

## CHAIN — Vector search ở quy mô Cassandra
vector search **thừa hưởng scale tuyến tính + always-on** của Cassandra => "từ gigabyte tới petabyte trên cùng một hệ", không phải bê data sang vector DB riêng => bottleneck: **ANN fan-out** — query chạm nhiều node → latency phụ thuộc node chậm nhất (**tail latency**) => và **compaction rebuild vector index** khi cột vector đổi nhiều → chi phí lớn → giữ append-only => **RAM/đĩa cho HNSW**: JVector giúp để index trên đĩa nhưng vẫn cần cân dung lượng

## CHAIN — Khung system design (500M SKU write-heavy)
"similar products cho sàn toàn cầu: 500M SKU, write-heavy (cập nhật kho liên tục), always-on đa vùng, gợi ý realtime" => **B1 Clarify**: vector đổi thường xuyên? đa vùng active-active? recall/latency? filter category/region? => **B2 Vì sao Cassandra**: always-on đa vùng + write-heavy + petabyte → sweet spot; vector 5.0 gợi ý ngay trong hệ => **B3 Data model**: bảng `product_embeddings` (partition theo `product_id` hoặc `category` để thu hẹp ANN), `VECTOR<FLOAT,N>` + SAI cosine; thiết kế **embedding append-only** (đổi sản phẩm → ghi bản mới, không overwrite) tránh tombstone làm chậm ANN => **B4 Query**: `ORDER BY embedding ANN OF [qvec] LIMIT k` + predicate category để giảm fan-out => **B5 Trade-off & ops**: chấp nhận ANN (không exact) để scale; giám sát tail latency (fan-out), lên lịch repair/compaction; cần filter phong phú/hybrid/update liên tục → cân nhắc MongoDB cho phần đó => điểm ăn tiền: biết **ràng buộc append-only**, cú pháp `ANN OF` đúng, trade-off Cassandra (AP, write-heavy, chỉ ANN) vs MongoDB

---

## BẢNG — Big-O & giới hạn

| Thao tác | Đặc điểm |
|---|---|
| Insert vector | ~O(1) append + cập nhật SAI index |
| ANN query | ~O(log N) trên mỗi node + fan-out + merge top-k |
| **Exact KNN** | **Không hỗ trợ** cho vector (chỉ ANN) |
| **Least-similar (xa nhất)** | **Không hỗ trợ** |

## BẢNG — Ba lỗi thường gặp

| Lỗi | Hậu quả | Cách tránh |
|---|---|---|
| **Dùng `=`/`>=` trên cột vector** (theo mô tả sai của video) | Cú pháp lỗi | Luôn `ORDER BY col ANN OF [vec] LIMIT k` |
| **Quên `LIMIT`** | ANN query lỗi (bắt buộc trả top-k) | Luôn có `LIMIT` |
| **Dimension không khớp** (khai 512, insert 384) | Lỗi | Khớp đúng model |

## BẢNG — Edge case (Advanced)

| Edge case | Vấn đề | Xử lý |
|---|---|---|
| **Null vector (toàn 0)** | Cosine chia chuẩn → vô nghĩa | Tránh insert vector 0 |
| **Trộn similarity function** (index cosine, SELECT euclidean) | Thứ tự & điểm lệch nhau | Dùng nhất quán hàm khớp index |
| **Cột vector đổi liên tục** | Tombstone + rebuild index → chậm | Append-only |
| **Vector kiểu int/bigint** | Tạo được nhưng không search được | Chỉ **FLOAT** dùng cho vector search |
| **Quên LIMIT** | ANN query lỗi | Luôn thêm LIMIT |

## BẢNG — Cassandra vs MongoDB cho VECTOR SEARCH

| Tiêu chí | MongoDB Atlas | Cassandra 5.0 |
|---|---|---|
| Cú pháp | `$vectorSearch` (aggregation) | `ORDER BY col ANN OF [vec] LIMIT k` |
| Index | HNSW (managed) | SAI + Lucene HNSW / JVector |
| ANN & ENN | ANN + **ENN (exact)** + Flat | **Chỉ ANN** (không exact KNN) |
| Metric | cosine/euclidean/dotProduct | cosine/dot_product/euclidean |
| Pre-filter | Mạnh (`filter` trong index) | Có, nhưng theo mô hình partition/CQL |
| Quantization | scalar int8 / binary int1 | (tuỳ bản; JVector có nén) |
| Update embedding | Thoải mái hơn | **Kỵ overwrite/delete** (append-only) |
| Reranking native | Có (Voyage) | Không (tự làm) |
| Sweet spot | Đổi nhanh, filter+hybrid, đọc phức tạp | Write-heavy, always-on, đa vùng, scale khủng |

> Chốt: Cassandra khi cần **scale write khổng lồ + HA đa vùng**; MongoDB khi cần **filter phong phú + hybrid + update embedding linh hoạt + exact fallback**.

## BẢNG — Cost / Ops / Monitoring / Failure (staff)

| Mục | Chi tiết |
|---|---|
| **Cost** | RF nhân bản storage **gấp RF lần** (vector to → tốn); compaction I/O; index build |
| **Ops** | Giám sát compaction/repair (index vector tham gia), tránh cột vector đổi nhiều, cân partition |
| **Monitoring** | p99 ANN latency (tail do fan-out), recall offline, tombstone trên cột vector, compaction pending, disk/node, index build status |
| **Failure modes** | Cột vector đổi nhiều → chậm; trộn similarity function → sai; null vector; node chậm kéo tail |

## BẢNG — Mental models / analogy

| Analogy | Ý |
|---|---|
| Dấu vân tay ý nghĩa gắn vào sản phẩm ngay trong hệ đang chạy | Không cần vector DB riêng |
| `ANN OF` = "cho tôi k thứ gần cái này nhất" | Không phải "bằng/vượt ngưỡng" |
| Vector Cassandra như bê tông: đổ xong đừng đục lại | Append-only; đục nhiều = nứt (tombstone) |

## BẢNG — Keyword cheatsheet

| Keyword | Định nghĩa 1 dòng |
|---|---|
| `VECTOR<FLOAT, N>` | Kiểu vector N chiều của 5.0 (chỉ FLOAT dùng cho search) |
| SAI (Storage-Attached Index) | Khung index gắn SSTable; nền cho vector index. (KHÔNG "SAS") |
| `USING 'sai'` / `'StorageAttachedIndex'` | Cú pháp tạo vector index |
| `ANN OF` | `ORDER BY col ANN OF [vec] LIMIT k` |
| ANN | Cassandra **chỉ** hỗ trợ ANN cho vector (không exact KNN) |
| `similarity_cosine/dot_product/euclidean` | Hàm tính điểm giống (cosine 0..1) |
| similarity_function | Chọn lúc tạo index; đổi phải drop & tạo lại |
| LIMIT (bắt buộc) | ANN query phải có LIMIT (trả top-k) |
| Append-only vector | Cột vector nên không overwrite/delete |
| Lucene HNSW / JVector | Engine ANN (Apache / DataStax) |

---

## TỪ KHÓA MỒI (mỗi chain 1 từ)
- Vấn đề & lợi thế → **always-on**
- Khung 4 bước → **4 bước**
- Thuật ngữ → **VECTOR<FLOAT,N>**
- Bước 1 keyspace & table → **partition key**
- Bước 2 SAI index → **similarity_function**
- Bước 3 load data → **arraySync**
- Bước 4 ANN query → **ANN OF**
- Cosine vs dot_product → **normalize**
- SAI + ANN → **Lucene HNSW / JVector**
- Partition key × ANN → **fan-out**
- Ràng buộc no overwrite/delete → **append-only**
- Scale Cassandra → **tail latency**
- System design 500M → **write-heavy**

---

## ĐÃ PHỦ
- ✅ Vấn đề recommendation "tương tự về kiểu dáng"; lợi thế Cassandra always-on/petabyte
- ✅ Khung 4 bước (keyspace/table → SAI index → load → ANN OF query)
- ✅ Thuật ngữ: VECTOR<FLOAT,N>, SAI, ANN (chỉ ANN, không exact KNN), ANN OF, similarity_* functions
- ✅ B1: vector cùng bảng metadata, N=chiều model, partition key, ALTER TABLE ADD
- ✅ B2: USING 'sai' (Apache) / 'StorageAttachedIndex' (DataStax), similarity_function trong OPTIONS, SAI tự duy trì, chọn lúc tạo (đổi = drop & recreate)
- ✅ B3: sinh embedding USE + cassandra-driver, vector = mảng số thực, prepare:true, dispose tensor
- ✅ B4: **ORDER BY col ANN OF [vec] LIMIT k** (đúng), KHÔNG =/>=; similarity_cosine 0..1; không filter bằng >= mà lấy top-k rồi đọc điểm ở app
- ✅ Cosine không cần normalize (0..1) vs dot_product cần normalize (không thì sai im lặng)
- ✅ SAI internals: CEP-7 khung modular gắn SSTable, vector index CEP-30 extension, Lucene HNSW (Apache)/JVector (DataStax DiskANN), tự tham gia compaction/repair
- ✅ Partition key × ANN: ANN cross-partition, fan-out, coordinator gộp top-k, kết hợp predicate partition thu hẹp
- ✅ Ràng buộc no overwrite/delete: LSM → tombstone → SAI theo nhiều phiên bản → compaction rebuild ANN; best practice append-only; khác MongoDB
- ✅ Big-O bảng (insert O(1), ANN ~O(log N)+fan-out, không exact KNN, không least-similar)
- ✅ 3 lỗi (=/>=, quên LIMIT, dimension); edge case (null vector, trộn function, đổi liên tục, int/bigint không dùng được, quên LIMIT)
- ✅ Scale: thừa hưởng tuyến tính+always-on, bottleneck fan-out tail latency + compaction rebuild + RAM/đĩa HNSW
- ✅ Bảng Cassandra vs MongoDB cho vector; cost (RF×storage)/ops/monitoring/failure
- ✅ Org impact; system design 500M SKU (partition category, append-only, predicate giảm fan-out)
- ✅ ĐÍNH CHÍNH: SAI không phải "SAS"; ANN OF không phải =/>=
- ✅ Ghi chú 2026: VECTOR<FLOAT,N> chỉ FLOAT, SAI CEP-7 + ANN CEP-30 (Lucene HNSW/JVector), cosine default (không normalize)/dot_product (normalize)/euclidean, chỉ ANN không least-similar, append-only; driver Node/Python hỗ trợ kiểu vector

**Chưa đưa vào (chủ ý — không phải kiến thức):** Self-check (1.6, 2.7), lab code đầy đủ (giữ ý cú pháp cốt lõi), câu hỏi phỏng vấn & one-liner (lặp ý đã có trong chain/bảng), lời dẫn/cảm xúc.
