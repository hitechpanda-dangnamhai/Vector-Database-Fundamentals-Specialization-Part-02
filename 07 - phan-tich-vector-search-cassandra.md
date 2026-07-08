# Phân tích chain — Vector Search trong Cassandra (4 bước)

> Mục tiêu: tách chỗ **SUY RA ĐƯỢC** (hiểu "vì sao" là đủ) khỏi chỗ **PHẢI THUỘC** (định nghĩa / con số / cú pháp). File gốc có 13 chain + nhiều bảng (bảng = nhóm B soạn sẵn, đã gộp vào mục 9).
>
> *File thứ 7 của series, là **bản đối xứng Cassandra** của file 3 (Atlas 5 bước), dựng trên nền file 6. Ba ràng buộc RIÊNG khiến Cassandra khác hẳn MongoDB ở vector search: **chỉ hỗ trợ ANN** (không exact KNN), **cột vector phải append-only**, và **ANN là cross-partition → fan-out**.*
>
> *File gốc có 2 đính chính (đã phản ánh vào phân tích): index là **SAI** chứ không phải "SAS"; query dùng **`ANN OF`** chứ không phải `=`/`>=`.*

---

# PHẦN 1 — PHÂN TÍCH TỪNG CHAIN

## [1] Vấn đề & lợi thế Cassandra
**A — Nhân quả**
- khách thích một kiểu giày → muốn sản phẩm **tương tự về kiểu dáng** **=>** keyword search không làm được — *vì* "tương tự" là quan hệ ngữ nghĩa, không có từ trùng để bám.
- điểm hấp dẫn riêng: hệ gợi ý chạy trên nền **phân tán always-on** **=>** hợp petabyte + không downtime — *vì* Cassandra vốn masterless, scale khủng (nền tảng file 6).

**Xương sống:** keyword không tìm được "tương tự" → vector search; lợi thế Cassandra = chạy ngay trên nền phân tán always-on/petabyte.

---

## [2] Khung 4 bước (xương sống)
> Chain **checklist (B)** — xương sống của file.

**B — Ghi nhớ**
- **B1 Create keyspace & table** (cột `VECTOR<FLOAT, N>`) → **B2 Create SAI index** (`USING 'sai'`) → **B3 Load vector data** (embedding + `INSERT`) → **B4 Execute ANN query** (`ORDER BY col ANN OF [vec] LIMIT k`) — *khung cần nhớ*.

**Xương sống:** keyspace/table → SAI index → load → ANN query.

---

## [3] Thuật ngữ
> Chủ yếu **định nghĩa (B)** với một ràng buộc quan trọng.

**B — Ghi nhớ**
- **`VECTOR<FLOAT, N>`** = kiểu mới của 5.0, N cố định = chiều model — *định nghĩa*.
- index ANN bằng **SAI** (gắn SSTable); chạy ANN bằng toán tử **`ANN OF`**; điểm bằng **`similarity_cosine/_dot_product/_euclidean`** — *cú pháp/tên*.
- **Cassandra CHỈ hỗ trợ ANN**, không exact KNN cho vector — *ràng buộc quan trọng* (đối lập MongoDB có ENN/Flat).

**Xương sống:** VECTOR<FLOAT,N> + SAI + ANN OF + similarity_* — và **chỉ ANN**, không exact.

---

## [4] Bước 1: keyspace & table
**A — Nhân quả**
- vector nằm **cùng bảng** với metadata (giá, category) **=>** filter + search cùng chỗ, khỏi hệ riêng — *vì* vector-cạnh-data (mẫu hình trung tâm, giống file 3).
- chọn `N` = số chiều model (USE=512, OpenAI=1536) — *vì* kiểu vector phải khớp chiều model sinh.

**B — Ghi nhớ**
- `product_id` là **partition key**; khai `embedding VECTOR<FLOAT, 512>`; thêm vào bảng có sẵn `ALTER TABLE ... ADD embedding VECTOR<FLOAT, 512>` — *cú pháp*.

**Xương sống:** vector cùng bảng metadata, N khớp model, partition key + cột VECTOR.

---

## [5] Bước 2: SAI index (tên đúng)
**A — Nhân quả**
- SAI gắn theo **SSTable** **=>** tự duy trì khi flush/compaction, **không rebuild toàn cluster** — *vì* index cục bộ theo SSTable (nền file 6).
- chọn `similarity_function` **NGAY lúc tạo index** **=>** đổi sau phải **drop & tạo lại** — *vì* index được xây theo một metric cụ thể; đổi metric = xây lại cấu trúc.

**B — Ghi nhớ**
- Apache `CREATE INDEX ... USING 'sai'`; DataStax `CREATE CUSTOM INDEX ... USING 'StorageAttachedIndex'`; chọn `similarity_function` (`cosine | dot_product | euclidean`) trong OPTIONS — *cú pháp*.
- **SAI = Storage-Attached Index** (KHÔNG phải "SAS") — *đính chính cần nhớ*.

**Xương sống:** tạo SAI (tự duy trì theo SSTable); chọn metric lúc tạo (đổi = drop & recreate).

---

## [6] Bước 3: load vector data
> Chủ yếu **cú pháp (B)**. Recap pipeline embed của file 4.

**B — Ghi nhớ**
- sinh embedding (USE): `model.embed(descs)` → tensor `[n,512]` → `.arraySync()` → `t.dispose()`; `INSERT` qua `cassandra-driver`, vector truyền **như mảng số thực**, dùng `{prepare: true}` — *cú pháp/quy trình*.

**Xương sống:** embed (arraySync + dispose) → INSERT vector như mảng số thực.

---

## [7] Bước 4: ANN query (cú pháp ĐÚNG)
**A — Nhân quả**
- thực tế **KHÔNG** filter vector bằng `>=` **=>** lấy top-k bằng `ANN OF ... LIMIT`, rồi đọc điểm qua `similarity_cosine` để lọc ở **tầng app** — *vì* ANN trả top-k theo thứ tự giống nhất, không phải quét theo ngưỡng; ngưỡng áp sau (cùng nguyên lý "search trước, lọc điểm sau" của file 5).

**B — Ghi nhớ**
- cú pháp đúng: **`ORDER BY embedding ANN OF [qvec] LIMIT k`**; kèm `similarity_cosine(embedding, qvec) AS score`; điểm trả **0..1** (1 = giống nhất) — *cú pháp/con số*.
- **KHÔNG dùng `=`/`>=` trên cột vector** — *đính chính cần nhớ*.

**Xương sống:** `ANN OF ... LIMIT` lấy top-k (KHÔNG =/>=); đọc điểm qua similarity_cosine (0..1), lọc ngưỡng ở app.

---

## [8] Cosine vs dot_product (điểm normalize)
**A — Nhân quả**
- `similarity_cosine` **chia chuẩn sẵn** **=>** không cần normalize, trả 0..1 — *vì* công thức cosine tự chuẩn hoá độ dài.
- `dot_product` **cần** vector đã normalize; chưa normalize + dot_product **=>** **kết quả vô nghĩa (im lặng)** — *vì* dot chịu ảnh hưởng độ dài (lỗi im lặng, recap file 1/3/4).

**Xương sống:** cosine tự chuẩn hoá (an toàn, 0..1); dot_product cần normalize, quên = sai âm thầm → chọn hàm khớp index.

---

## [9] SAI + ANN hoạt động thế nào
> Recap file 6. Chủ yếu **fact/tên (B)**.

**A — Nhân quả**
- index gắn **SSTable** **=>** tự tham gia compaction/repair, **không cần hệ index ngoài** — *vì* nó là một phần của hạ tầng SSTable.

**B — Ghi nhớ**
- **SAI (CEP-7)** = khung index modular gắn SSTable; **vector index (CEP-30)** = extension của SAI; ANN: Apache dùng **HNSW của Lucene**, DataStax dùng **JVector** (DiskANN-inspired, index trên đĩa khi vector quá lớn cho RAM) — *tên/fact*.

**Xương sống:** SAI (CEP-7) + vector extension (CEP-30) gắn SSTable → tự tham gia compaction/repair; engine HNSW-Lucene / JVector.

---

## [10] Partition key × ANN (điểm tinh tế) *(nhân quả MỚI, đặc trưng)*
**A — Nhân quả**
- Cassandra vốn bắt query theo **partition key**, nhưng ANN là **cross-partition** (tìm khắp bảng theo similarity) **=>** phải quét index trên **các node** rồi coordinator gộp top-k → chi phí **fan-out** — *vì* vector gần nhất có thể nằm ở **bất kỳ** partition nào, không định vị được một node như query-theo-key.
- kết hợp ANN với **predicate trên partition key** **=>** thu hẹp phạm vi → nhanh hơn — *vì* giới hạn về một partition/category thì ít node phải hỏi.

**B — Ghi nhớ**
- ANN **không xoá bỏ** quy tắc modeling — thiết kế bảng vector vẫn cần cân nhắc partition — *nguyên tắc*.

**Xương sống:** ANN là cross-partition → fan-out khắp node → gộp top-k; thêm predicate partition key để thu hẹp.

---

## [11] Ràng buộc "no overwrite/delete" *(ràng buộc đặc trưng nhất)*
**A — Nhân quả**
- update/delete cột vector **=>** tạo bản mới + **tombstone** **=>** SAI vector index phải theo dõi nhiều phiên bản qua SSTable, rồi **compaction phải dựng lại cấu trúc ANN** **=>** search chậm đi — *vì* mỗi thay đổi đẻ ra phiên bản mới; xây lại graph ANN trong compaction rất tốn (nền LSM/tombstone file 6).
- **=>** best practice: thiết kế vector **append-only** (ghi bản ghi mới thay vì sửa vector cũ) — *vì* né tombstone + rebuild.

**B — Ghi nhớ**
- khác biệt tư duy lớn so với MongoDB (update embedding tại chỗ thoải mái hơn) — *đối chiếu cần nhớ*.

**Xương sống:** cột vector đổi nhiều → tombstone → SAI theo nhiều phiên bản → compaction rebuild ANN → chậm → phải append-only.

---

## [12] Vector search ở quy mô Cassandra
**A — Nhân quả**
- vector search **thừa hưởng** scale tuyến tính + always-on của Cassandra **=>** "gigabyte tới petabyte trên cùng một hệ", không bê sang vector DB riêng — *vì* nó chạy trên chính hạ tầng phân tán (nền file 6).
- ANN **fan-out** → query chạm nhiều node **=>** latency phụ thuộc **node chậm nhất** (**tail latency**) — *vì* phải chờ mọi node trả về mới gộp top-k.
- compaction rebuild vector index khi cột đổi nhiều → chi phí lớn **=>** giữ append-only — *vì* (recap [11]).

**B — Ghi nhớ**
- **JVector** giúp để index trên đĩa nhưng vẫn cần cân dung lượng RAM/đĩa cho HNSW — *tên/fact*.

**Xương sống:** thừa hưởng scale tuyến tính + always-on; bottleneck = fan-out (tail latency) + compaction rebuild, không phải ghi.

---

## [13] Khung system design (500M SKU write-heavy)
> Chain **thuần checklist (B)**.

**B — Ghi nhớ**
- **B1 Clarify** (vector đổi thường? active-active? recall/latency? filter?) → **B2 Vì sao Cassandra** (always-on đa vùng + write-heavy + petabyte → sweet spot) → **B3 Data model** (`product_embeddings` partition theo `product_id`/`category` để thu hẹp ANN; `VECTOR<FLOAT,N>` + SAI cosine; **embedding append-only**) → **B4 Query** (`ANN OF [qvec] LIMIT k` + predicate category giảm fan-out) → **B5 Trade-off & ops** (chấp nhận ANN không exact để scale; giám sát tail latency; **cần filter phong phú/hybrid/update liên tục → cân nhắc MongoDB**) — *khung*.
- điểm ăn tiền: biết **ràng buộc append-only**, cú pháp `ANN OF` đúng, trade-off Cassandra (AP, write-heavy, chỉ ANN) vs MongoDB — *nguyên tắc*.

**Xương sống:** không (khung tổng hợp). *Điểm hay: nêu rõ khi nào KHÔNG dùng Cassandra (filter/hybrid/update liên tục → MongoDB).*

---

# PHẦN 2 — CÁC MỤC TOÀN CỤC

## 7. XƯƠNG SỐNG TOÀN CỤC

> **keyword không tìm được "tương tự" → vector search; lợi thế Cassandra = chạy ngay trên nền phân tán always-on/petabyte → CÔNG THỨC 4 BƯỚC: (1) keyspace & table với cột `VECTOR<FLOAT,N>` (N khớp model), vector cùng bảng metadata, partition key → (2) tạo SAI index `USING 'sai'`, chọn `similarity_function` NGAY lúc tạo (đổi = drop & recreate); SAI gắn SSTable nên tự duy trì → (3) sinh embedding (USE) + `INSERT` vector như mảng số thực → (4) query `ORDER BY col ANN OF [vec] LIMIT k` (KHÔNG =/>=, LIMIT bắt buộc), lấy điểm qua `similarity_cosine` (0..1), lọc ngưỡng ở tầng app → Cassandra CHỈ hỗ trợ ANN (không exact KNN, không least-similar) → ANN là CROSS-PARTITION nên fan-out khắp node → coordinator gộp top-k → tail latency (thêm predicate partition key để thu hẹp) → cột vector phải APPEND-ONLY (update/delete → tombstone → SAI theo nhiều phiên bản → compaction rebuild ANN → chậm) → thừa hưởng scale tuyến tính + always-on; bottleneck = fan-out + compaction rebuild, KHÔNG phải ghi → khi cần filter phong phú/hybrid/update linh hoạt/exact fallback thì cân nhắc MongoDB.**

Các mắt xích trên **suy ra được**. Mọi thứ khác (cú pháp `VECTOR<FLOAT,N>`/`USING 'sai'`/`ANN OF`, con số 512/0..1, tên SAI/CEP-7/JVector/Lucene) là **từ vựng và cú pháp treo lên khung**.

---

## 8. MẪU HÌNH LẶP LẠI

**Mẫu hình #1 — Append-only / kỵ overwrite-delete (LSM → tombstone)** *(ràng buộc đặc trưng nhất, nền file 6)*
- [5] đổi metric phải drop & recreate, [11] cột vector append-only, [12] compaction rebuild.
- *Vì sao là một:* mọi thay đổi trên Cassandra là ghi thêm → tombstone; với cột vector còn tệ hơn vì compaction phải **dựng lại cả cấu trúc ANN**. Đây là điểm phân biệt lớn nhất với MongoDB (update embedding tại chỗ thoải mái).

**Mẫu hình #2 — "Search trước, lọc ngưỡng sau"** *(trùng file 5, file 3 pre/post)*
- [7]: `ANN OF ... LIMIT` lấy top-k, ngưỡng similarity áp ở tầng app.
- *Vì sao là một:* ANN/vector search trả thứ hạng gần nhất, không lọc theo ngưỡng trong lúc search; ngưỡng là bước sau.

**Mẫu hình #3 — Fan-out + gộp top-k → tail latency** *(giống sharding fan-out file 1/2)*
- [10], [12]. *Vì sao là một:* vì kết quả rải nhiều node, phải hỏi hết rồi merge; latency = node chậm nhất.

**Mẫu hình #4 — Lỗi im lặng (dot chưa normalize)** ([8], recap file 1/3/4).

**Mẫu hình #5 — Vector cạnh data, một hệ** ([1],[4],[12], trùng mẫu hình trung tâm file 3).

**Mẫu hình #6 — "Chỉ ANN" = mặt cực đoan của "đừng chạm hết N"**
- [3], Big-O ([9]/bảng): Cassandra **không** có exact KNN cho vector (khác MongoDB có ENN/Flat).
- *Vì sao đáng nhớ:* nơi MongoDB cho bạn chọn exact khi N nhỏ, Cassandra ép luôn ANN → cần hiểu recall < 100% là mặc định, không có đường lui exact.

**Mẫu hình #7 — Con số + trade-off + "khi nào KHÔNG dùng"** ([13]).

**Cặp đối xứng đáng ghim: file 3 (Atlas) ↔ file 7 (Cassandra)** — bảng "Cassandra vs MongoDB cho vector search" là chốt hạ: Atlas (ANN+ENN+Flat, filter mạnh, hybrid/Voyage rerank, update thoải mái, đổi-nhanh) vs Cassandra (chỉ ANN, append-only, write-heavy/always-on/đa vùng, scale khủng).

---

## 9. NHÓM B GỘP LẠI — DANH SÁCH PHẢI HỌC THUỘC

Gộp cả từ các bảng trong file gốc.

### 9.1 Con số & fact
- `VECTOR<FLOAT, N>`: N = chiều model (USE **512**, OpenAI **1536**).
- `similarity_cosine` trả **0..1** (1 = giống nhất).
- RF → storage tốn **gấp RF lần**.
- Big-O: insert **~O(1)** append + cập nhật SAI; ANN **~O(log N)/node + fan-out + merge**.

### 9.2 Định nghĩa & tên gọi
- **`VECTOR<FLOAT, N>`** (chỉ **FLOAT** dùng cho search; int/bigint tạo được nhưng **không** search được).
- **SAI (Storage-Attached Index)** — *KHÔNG phải "SAS"*; **CEP-7**; vector index = extension **CEP-30**.
- **`ANN OF`** (`ORDER BY col ANN OF [vec] LIMIT k`); **`LIMIT` bắt buộc**.
- **Cassandra CHỈ hỗ trợ ANN** — không **exact KNN**, không **least-similar** (xa nhất).
- **`similarity_cosine`** (no normalize, 0..1) / **`similarity_dot_product`** (cần normalize) / **`similarity_euclidean`**.
- `similarity_function` chọn **lúc tạo index** (đổi = **drop & recreate**).
- **Lucene HNSW** (Apache) / **JVector** (DataStax, DiskANN, index đĩa).
- ANN **cross-partition** → **fan-out** → coordinator gộp top-k → **tail latency**; **predicate partition key** để thu hẹp.
- **append-only vector** (kỵ overwrite/delete).
- `cassandra-driver`, `{prepare:true}`.

### 9.3 Cú pháp
- table: `embedding VECTOR<FLOAT, 512>`; `ALTER TABLE ... ADD embedding VECTOR<FLOAT, 512>`.
- index: Apache `CREATE INDEX ... USING 'sai' WITH OPTIONS ... similarity_function`; DataStax `CREATE CUSTOM INDEX ... USING 'StorageAttachedIndex'`.
- query: `ORDER BY embedding ANN OF [qvec] LIMIT k`; `similarity_cosine(embedding, qvec) AS score`.
- load: `INSERT` vector như mảng số thực, `{prepare:true}`; embed → `.arraySync()` → `.dispose()`.

---

## 10. BỘ CÂU HỎI "VÌ SAO" (luyện tái tạo — không kèm đáp án)

> **Cách luyện:** che tài liệu, trả lời bằng lời của mình. Chỗ ấp úng = lỗ hổng cần đào.

1. Vì sao keyword search không làm được "tìm sản phẩm tương tự về kiểu dáng"?
2. Vì sao phải chọn `similarity_function` ngay lúc tạo index, và đổi sau lại phải drop & recreate?
3. Vì sao Cassandra dùng `ORDER BY ... ANN OF ... LIMIT` chứ không `=`/`>=` trên cột vector, và ngưỡng similarity áp ở đâu?
4. Vì sao `similarity_cosine` không cần normalize còn `dot_product` thì cần (và hậu quả nếu quên)?
5. Vì sao ANN trong Cassandra là "cross-partition", và điều đó sinh ra fan-out + tail latency thế nào?
6. Vì sao thêm predicate trên partition key giúp ANN nhanh hơn?
7. Vì sao cột vector phải "append-only" — update/delete gây hại gì cho SAI + compaction?
8. Vì sao Cassandra chỉ hỗ trợ ANN, không exact KNN — khác gì MongoDB (ENN/Flat)?
9. Vì sao vector search trên Cassandra "thừa hưởng" scale tuyến tính + always-on?
10. Ở quy mô lớn, hai bottleneck chính là gì, và vì sao KHÔNG phải ghi?
11. Khi nào nên chọn MongoDB thay vì Cassandra cho vector search?
12. Nếu chỉ nhớ MỘT ràng buộc đặc trưng nhất của vector search Cassandra, đó là gì? (gợi ý: append-only)

---

## CHIẾN LƯỢC HỌC (ngắn)
- **Nhóm A:** ba ràng buộc riêng (append-only, chỉ-ANN, cross-partition fan-out) là phần đáng hiểu nhất — mỗi cái đều suy ra từ nền Cassandra (LSM/tombstone, masterless). Tự hỏi "vì sao", đừng chép.
- **Nhóm B:** học thuộc cú pháp `ANN OF`/`USING 'sai'` + hai đính chính (SAI≠SAS; ANN OF≠=/>=) ở mục 9.
- **Cách học đúng = tái tạo:** che bản gốc, tự dựng lại 4 bước + giải thích ba ràng buộc theo logic (mục 10). Đối chiếu bảng Cassandra vs MongoDB để chốt "khi nào dùng cái nào".
