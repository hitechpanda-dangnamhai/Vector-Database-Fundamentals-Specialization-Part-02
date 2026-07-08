# Vector Search trong Cassandra — Triển khai 4 bước
### Giáo trình từ Basic → Staff Engineer level (CQL + Node.js)

> **Nguồn:** Bài giảng *"Vector Search in Cassandra"* — quy trình 4 bước: (1) tạo vector keyspace & table → (2) tạo vector index → (3) load vector data → (4) execute vector search queries. Chỗ đào sâu ngoài bài gốc đánh dấu 🧩 **[Ngoài bài gốc]**.
> Nối tiếp bài *Introduction to Cassandra*. Thông tin đối chiếu Apache Cassandra 5.0 + DataStax docs (giữa 2026).
>
> ⚠️ **HAI ĐÍNH CHÍNH QUAN TRỌNG (bài gốc sai — đừng học thuộc phần này của video):**
> 1. **Tên index:** Video gọi *"storage-attached secondary index / **SAS index**"*. **SAI viết tắt của Storage-Attached **Index** (Indexing)**, KHÔNG phải "SAS", và không phải "secondary index" kiểu cũ. Cú pháp đúng: `USING 'sai'` (Apache) hoặc `USING 'StorageAttachedIndex'` (DataStax).
> 2. **Toán tử truy vấn:** Video nói dùng **`=`** cho exact match và **`>=`** cho "similarity vượt ngưỡng". **Đây là SAI.** Vector search Cassandra dùng cú pháp **`ORDER BY <cột> ANN OF [query_vector] LIMIT k`** — KHÔNG có toán tử `=`/`>=` trên cột vector. Điểm similarity lấy qua hàm `similarity_cosine(...)`. Nếu bạn nói "dùng `>=` để search vector Cassandra" trong phỏng vấn là **mất điểm ngay**.

---

# Phần 0 — 🗺️ Bản đồ bài học (Overview)

Bài này dạy **cách triển khai vector search trên Cassandra 5.0**: lưu embedding vào cột kiểu `VECTOR<FLOAT, N>`, đánh index bằng **SAI**, rồi truy vấn tương tự bằng **`ANN OF`**. Ví dụ dẫn dắt: hệ **recommendation** cho e-commerce — khách thích một kiểu giày → hệ tìm nhanh các sản phẩm tương tự. Điểm khác biệt so với MongoDB: vector nằm trong một hệ **phân tán, masterless, scale tuyến tính** — hợp workload cực lớn, always-on.

**Sau khi học xong, bạn sẽ làm được:**
- Thực hiện đủ **4 bước**: keyspace/table → SAI index → load data → `ANN OF` query.
- Viết CQL chính xác (không dùng sai `=`/`>=`) và hiểu cơ chế SAI + ANN bên dưới.
- Chạy lab end-to-end bằng Node.js (`cassandra-driver`) hoặc CQL trực tiếp.
- Chọn similarity function, hiểu ràng buộc "no overwrite/delete", và tránh các bẫy.
- Ở tầm staff: thiết kế vector search trên Cassandra ở quy mô lớn, so với MongoDB, và trả lời phỏng vấn.

**Mạch kiến thức basic → staff:**
- 🟢 **Basic:** vấn đề recommendation → 4 bước → ví dụ tối giản CQL.
- 🟡 **Intermediate:** đào sâu 4 bước + CQL đúng + `similarity_cosine` + lab Node.js + lỗi thường gặp.
- 🔴 **Advanced:** SAI internals, ANN qua Lucene HNSW/JVector, partition key × ANN, ràng buộc no-overwrite, Big-O, edge case.
- 🟣 **Staff:** scale tuyến tính, Cassandra vs MongoDB cho vector, cost/ops, system design.
- 🎯 **Interview cheatsheet.**

---

# Phần 1 — 🟢 BASIC (Nền tảng)

## 1.1. Vấn đề & analogy (từ bài giảng)

Bạn là chủ shop e-commerce muốn dựng **hệ gợi ý AI**. Khách thích một kiểu giày → bạn muốn tự động chỉ ra các sản phẩm **tương tự** để tăng trải nghiệm mua. Keyword search không làm được điều "tương tự về kiểu dáng". Cassandra 5.0 vector search làm được: biến mỗi sản phẩm thành vector, rồi tìm vector gần vector sản phẩm khách thích.

Điểm hấp dẫn riêng của Cassandra: hệ gợi ý này chạy trên nền **phân tán always-on** — hợp khi bạn có hàng petabyte dữ liệu và không được phép downtime.

## 1.2. Bốn bước triển khai (khung xương)

```
1. Create vector keyspace & table   -> cột VECTOR<FLOAT, N>
2. Create vector index (SAI)         -> USING 'sai'
3. Load vector data                  -> sinh embedding + INSERT
4. Execute vector search queries     -> ORDER BY col ANN OF [vec] LIMIT k
```

## 1.3. Thuật ngữ

> - **`VECTOR<FLOAT, N>`:** kiểu dữ liệu mới của Cassandra 5.0, lưu vector N chiều số thực. N cố định = số chiều của embedding model.
> - **SAI (Storage-Attached Index):** khung index gắn theo SSTable; dùng để đánh index cột vector cho ANN.
> - **ANN (Approximate Nearest Neighbor):** thuật toán tìm gần đúng vector gần nhất — nhanh, scale. (Cassandra **chỉ hỗ trợ ANN**, không hỗ trợ exact KNN cho vector.)
> - **`ANN OF`:** toán tử CQL để chạy ANN search.
> - **`similarity_cosine / similarity_dot_product / similarity_euclidean`:** hàm tính điểm giống.

## 1.4. Ví dụ chạy tay: dòng đời một vector query

Bảng `products` có 3 sản phẩm với vector 3 chiều (rút gọn cho dễ nhìn):
- Sneaker trắng: `[0.9, 0.1, 0.8]`
- Sneaker hồng: `[0.8, 0.1, 0.7]`
- Bốt da đen: `[0.1, 0.9, 0.2]`

Khách thích Sneaker trắng → query vector = `[0.88, 0.12, 0.79]`. Cassandra:
1. Băm/duyệt qua **SAI index** trên cột vector (không quét toàn bảng).
2. Dùng ANN tìm 2 vector gần nhất theo cosine.
3. Trả về Sneaker trắng (gần nhất) rồi Sneaker hồng. Bốt da bị loại (xa).

## 1.5. Code "hello world" (CQL — 4 bước rút gọn)

```sql
-- Bước 1: keyspace + table với cột vector
CREATE KEYSPACE vector_search
  WITH replication = {'class':'SimpleStrategy','replication_factor':1};

CREATE TABLE vector_search.product_embeddings (
  product_id int PRIMARY KEY,
  name       text,
  embedding  VECTOR<FLOAT, 3>          -- 3 chiều cho demo (thật: 512/768/1536)
);

-- Bước 2: tạo SAI index trên cột vector
CREATE INDEX product_embedding_index
  ON vector_search.product_embeddings(embedding) USING 'sai';

-- Bước 3: load data (thật thì embedding sinh từ ML model)
INSERT INTO vector_search.product_embeddings (product_id, name, embedding)
VALUES (1, 'White Sneaker', [0.9, 0.1, 0.8]);
INSERT INTO vector_search.product_embeddings (product_id, name, embedding)
VALUES (2, 'Pink Sneaker',  [0.8, 0.1, 0.7]);
INSERT INTO vector_search.product_embeddings (product_id, name, embedding)
VALUES (3, 'Black Boot',    [0.1, 0.9, 0.2]);

-- Bước 4: vector search — 2 sản phẩm gần nhất (cú pháp ĐÚNG)
SELECT name FROM vector_search.product_embeddings
ORDER BY embedding ANN OF [0.88, 0.12, 0.79]
LIMIT 2;
```

## 1.6. ✅ Self-check Basic
1. Kiểu dữ liệu nào lưu vector trong Cassandra 5.0? Tham số `N` nghĩa là gì?
2. Kể đúng 4 bước triển khai.
3. Cú pháp truy vấn vector đúng là gì? (Gợi ý: KHÔNG phải `=`/`>=`.)

---

# Phần 2 — 🟡 INTERMEDIATE (Vận dụng) — Đào sâu 4 bước + lab

## Bước 1 — Vector keyspace & table

Vector nằm **cùng bảng** với metadata (giá, category...). Chọn `N` = số chiều model (USE=512, OpenAI 3-small=1536). `product_id` là **partition key**.

```sql
CREATE TABLE vector_search.product_embeddings (
  product_id int PRIMARY KEY,
  name       text,
  category   text,
  price      decimal,
  embedding  VECTOR<FLOAT, 512>          -- USE = 512 chiều
);
```
> 🧩 Có thể thêm cột vector vào bảng có sẵn: `ALTER TABLE ... ADD embedding VECTOR<FLOAT, 512>;`

## Bước 2 — Vector index (SAI) — tên đúng

```sql
-- Apache Cassandra 5.0
CREATE INDEX product_embedding_index
  ON vector_search.product_embeddings(embedding) USING 'sai';

-- DataStax (DSE/Astra/HCD) — tương đương, chọn similarity function
CREATE CUSTOM INDEX product_embedding_index
  ON vector_search.product_embeddings(embedding)
  USING 'StorageAttachedIndex'
  WITH OPTIONS = { 'similarity_function': 'cosine' };  -- cosine|dot_product|euclidean
```
- **SAI** (không phải "SAS"): index gắn theo SSTable, tự duy trì khi flush/compaction, không rebuild toàn cluster.
- Chọn **similarity_function ngay lúc tạo index** — đổi sau phải drop & tạo lại index.

## Bước 3 — Load vector data (Node.js lab)

Sinh embedding (USE, như bài MongoDB) rồi INSERT qua `cassandra-driver`:

```javascript
// npm install cassandra-driver @tensorflow/tfjs-node @tensorflow-models/universal-sentence-encoder
const cassandra = require("cassandra-driver");
const use = require("@tensorflow-models/universal-sentence-encoder");
require("@tensorflow/tfjs-node");

const client = new cassandra.Client({
  contactPoints: ["127.0.0.1"],
  localDataCenter: "datacenter1",
  keyspace: "vector_search",
});

const products = [
  { id: 1, name: "White Sneaker", desc: "classic white leather sneakers" },
  { id: 2, name: "Pink Sneaker",  desc: "pink casual running sneakers" },
  { id: 3, name: "Black Boot",    desc: "heavy black leather winter boots" },
];

async function loadData() {
  const model = await use.load();
  const descs = products.map(p => p.desc);
  const t = await model.embed(descs);        // tensor [n, 512]
  const vectors = t.arraySync();             // -> mảng JS
  t.dispose();                               // 🧩 dọn tensor

  const q = "INSERT INTO product_embeddings (product_id, name, embedding) VALUES (?, ?, ?)";
  for (let i = 0; i < products.length; i++) {
    // vector truyền vào như mảng số thực (driver mới hỗ trợ kiểu vector)
    await client.execute(q, [products[i].id, products[i].name, vectors[i]],
                          { prepare: true });
  }
  console.log("Đã load embedding");
}
```

## Bước 4 — Execute vector search queries (cú pháp ĐÚNG)

```javascript
async function search(queryText, k = 3) {
  const model = await use.load();
  const t = await model.embed([queryText]);
  const qVec = t.arraySync()[0];
  t.dispose();

  // Cú pháp đúng: ORDER BY ... ANN OF ... LIMIT
  // Kèm similarity_cosine để lấy điểm giống
  const cql = `
    SELECT name, similarity_cosine(embedding, ?) AS score
    FROM product_embeddings
    ORDER BY embedding ANN OF ?
    LIMIT ?`;
  const res = await client.execute(cql, [qVec, qVec, k], { prepare: true });
  res.rows.forEach(r => console.log(`${r.score.toFixed(3)}  ${r.name}`));
}

// search("comfortable sneakers for running")
// -> Pink/White Sneaker nổi lên đầu, Black Boot cuối
```

**CQL thuần tương đương:**
```sql
SELECT name, similarity_cosine(embedding, [/*qvec*/]) AS score
FROM product_embeddings
ORDER BY embedding ANN OF [/*qvec*/]
LIMIT 3;
```

## 2.5. Điểm similarity trong Cassandra
- `similarity_cosine` trả điểm **0..1** (1 = giống nhất). Bài gốc nói dùng `>=` để "vượt ngưỡng" — thực tế bạn **không** filter vector bằng `>=`; bạn lấy top-k bằng `ANN OF ... LIMIT`, rồi (nếu muốn) đọc điểm qua `similarity_cosine` để hiển thị/lọc ở tầng app.
- 🧩 **Cosine không cần normalize** (nó chia chuẩn sẵn). Nhưng **dot_product thì cần** — vector chưa normalize + dot product = kết quả vô nghĩa (im lặng).

## 2.6. ⚠️ Ba lỗi thường gặp
1. **Dùng `=`/`>=` trên cột vector** (theo mô tả sai của video) → cú pháp lỗi. → Luôn `ORDER BY col ANN OF [vec] LIMIT k`.
2. **Quên `LIMIT`.** ANN query **bắt buộc** có `LIMIT` (nó trả top-k). Thiếu → lỗi.
3. **Dimension không khớp.** Cột khai `VECTOR<FLOAT, 512>` nhưng insert vector 384 chiều → lỗi. → Khớp đúng model.

## 2.7. ✅ Self-check Intermediate
1. Viết đúng câu CQL tìm 5 sản phẩm gần nhất + lấy điểm cosine.
2. Vì sao cosine không cần normalize còn dot_product thì cần?
3. `similarity_function` được chọn ở bước nào, và đổi nó có dễ không?

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu)

## 3.1. SAI + ANN hoạt động thế nào 🧩

- **SAI** (CEP-7) là khung index modular gắn theo **SSTable**. Vector index (CEP-30) là một **extension của SAI** — không viết lại engine index.
- **Thuật toán ANN:** Apache Cassandra dùng **HNSW của Apache Lucene**; DataStax dùng **JVector** (DiskANN-inspired, để index trên đĩa khi vector quá lớn cho RAM).
- Vì index gắn SSTable, nó **tự tham gia compaction/repair** — không cần hệ index ngoài. Query ANN có thể kết hợp filter CQL thường trong cùng workflow phân tán.

## 3.2. Partition key × ANN — điểm tinh tế 🧩

Cassandra vốn bắt query theo **partition key**. Nhưng ANN search là **cross-partition** (tìm khắp bảng theo similarity). Hệ quả:
- ANN query quét index trên **các node** rồi coordinator gộp top-k → có chi phí fan-out.
- Kết hợp ANN với **predicate trên partition key** (nếu có) giúp thu hẹp phạm vi → nhanh hơn. Ví dụ tìm sản phẩm tương tự **trong một category** nếu category là phần của khoá/được index.
- Đây là lý do thiết kế bảng vector vẫn cần cân nhắc partition (đừng nghĩ ANN xoá bỏ mọi quy tắc modeling của Cassandra).

## 3.3. Ràng buộc "no overwrite/delete" — vì sao 🧩

Tài liệu chính thức nói rõ: **vector search hoạt động tối ưu trên bảng KHÔNG overwrite/delete cột vector**; cột vector hay đổi → **search chậm đi**. Lý do gắn với kiến trúc LSM (bài trước):
- Update/delete tạo bản mới + **tombstone**; SAI vector index phải theo dõi nhiều phiên bản qua SSTable, rồi compaction phải dựng lại cấu trúc ANN.
- → **Best practice:** thiết kế vector như **append-only** (ghi bản ghi mới thay vì sửa vector cũ). Đây là khác biệt tư duy lớn so với MongoDB (update embedding tại chỗ thoải mái hơn).

## 3.4. Big-O & giới hạn
| Thao tác | Đặc điểm |
|---|---|
| Insert vector | ~O(1) append + cập nhật SAI index |
| ANN query | ~O(log N) trên mỗi node + fan-out + merge top-k |
| Exact KNN | **Không hỗ trợ** cho vector (chỉ ANN) |
| Least-similar (xa nhất) | **Không hỗ trợ** |

## 3.5. ⚠️ Edge case
- **Null vector (toàn 0):** với cosine, công thức chia chuẩn → vô nghĩa. Tránh insert vector 0.
- **Trộn similarity function:** tạo index bằng cosine nhưng SELECT `similarity_euclidean` → thứ tự (theo cosine) và điểm (euclidean) lệch nhau, gây hiểu nhầm. → Dùng nhất quán hàm khớp index.
- **Cột vector đổi liên tục** → tombstone + rebuild index → chậm. → Append-only.
- **Vector kiểu int/bigint:** tạo được nhưng **không dùng được cho vector search** (chỉ FLOAT).
- **Quên LIMIT** → ANN query lỗi.

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống & lãnh đạo kỹ thuật)

## 4.1. Vector search ở quy mô Cassandra

Lợi thế: vector search **thừa hưởng scale tuyến tính + always-on** của Cassandra. "Từ gigabyte tới petabyte trên cùng một hệ" — bạn không phải bê data sang vector DB riêng. Bottleneck cần lưu:
- **ANN fan-out:** query chạm nhiều node → latency phụ thuộc node chậm nhất (tail latency). Thiết kế để thu hẹp phạm vi khi có thể.
- **Compaction rebuild vector index:** cột vector đổi nhiều → chi phí lớn. Giữ append-only.
- **RAM/đĩa cho HNSW:** JVector giúp để index trên đĩa, nhưng vẫn cần cân dung lượng.

## 4.2. Cassandra vs MongoDB cho VECTOR SEARCH (bảng ôn phỏng vấn)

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

**Chốt:** chọn Cassandra khi vector search cần **scale write khổng lồ + high availability đa vùng**; chọn MongoDB khi cần **filter phong phú + hybrid + cập nhật embedding linh hoạt + exact fallback**.

## 4.3. Chi phí, vận hành, monitoring
- **Cost:** RF nhân bản storage gấp RF lần (vector to → tốn); compaction I/O; index build.
- **Ops:** giám sát compaction/repair (index vector tham gia), tránh cột vector đổi nhiều, cân partition.
- **Monitoring:** p99 ANN latency (tail do fan-out), recall (đo offline), tombstone trên cột vector, compaction pending, disk per node, index build status.
- **Failure modes:** cột vector đổi nhiều → search chậm; trộn similarity function → kết quả sai; null vector; node chậm kéo tail latency.

## 4.4. Ảnh hưởng tổ chức
- **Giải thích cho non-technical:** *"Ta gắn 'dấu vân tay ý nghĩa' vào mỗi sản phẩm ngay trong hệ đang chạy — hệ gợi ý 'đồ tương tự' mà không cần dựng thêm một database riêng, và vẫn giữ được khả năng chịu tải toàn cầu."*
- **Chi phí ẩn phải nêu:** ràng buộc append-only cho vector (ảnh hưởng cách thiết kế cập nhật sản phẩm); ops Cassandra vốn nặng. Quyết định **làm vector trong Cassandra vs MongoDB vs vector DB riêng** là quyết định workload + vận hành — staff cân.

## 4.5. 📐 Câu hỏi system design mẫu + hướng trả lời staff

> **"Thiết kế recommendation 'similar products' cho sàn e-commerce toàn cầu: 500 triệu SKU, write-heavy (cập nhật kho liên tục), always-on đa vùng, gợi ý tương tự realtime."**

**Khung staff:**
1. **Clarify:** vector đổi thường xuyên không? cần đa vùng active-active? recall/latency mục tiêu? filter theo category/region?
2. **Vì sao Cassandra:** always-on đa vùng + write-heavy + petabyte → sweet spot Cassandra; vector search 5.0 cho gợi ý ngay trong hệ.
3. **Data model:** bảng `product_embeddings` (partition theo `product_id` hoặc `category` để thu hẹp ANN), cột `VECTOR<FLOAT, N>` + SAI index cosine. **Thiết kế embedding append-only** (đổi sản phẩm → ghi bản ghi/vector mới, không overwrite) để tránh tombstone làm chậm ANN.
4. **Query:** `ORDER BY embedding ANN OF [qvec] LIMIT k`, kết hợp predicate category nếu có để giảm fan-out.
5. **Trade-off & ops:** chấp nhận ANN (không exact) để scale; giám sát tail latency (fan-out), lên lịch repair/compaction; nếu cần filter phong phú/hybrid/cập nhật embedding liên tục → cân nhắc MongoDB cho phần đó. Nói rõ: *"tôi chọn Cassandra vì write-heavy + always-on đa vùng là sống còn; đổi lại tôi thiết kế vector append-only để né ràng buộc overwrite, và chấp nhận chỉ có ANN."*

Điểm ăn tiền: biết **ràng buộc append-only của vector Cassandra**, cú pháp `ANN OF` đúng, và trade-off Cassandra (AP, write-heavy, chỉ ANN) vs MongoDB.

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN (Interview Cheatsheet)

## 5.1. Keywords bắt buộc nhớ

| Keyword | Định nghĩa 1 dòng |
|---|---|
| **`VECTOR<FLOAT, N>`** | Kiểu dữ liệu vector N chiều của Cassandra 5.0 (chỉ FLOAT dùng được cho search). |
| **SAI (Storage-Attached Index)** | Khung index gắn SSTable; nền cho vector index. (KHÔNG phải "SAS".) |
| **`USING 'sai'` / `'StorageAttachedIndex'`** | Cú pháp tạo vector index. |
| **`ANN OF`** | Toán tử ANN: `ORDER BY col ANN OF [vec] LIMIT k`. |
| **ANN** | Approximate NN — Cassandra **chỉ** hỗ trợ ANN cho vector (không exact KNN). |
| **`similarity_cosine/dot_product/euclidean`** | Hàm tính điểm giống (0..1 với cosine). |
| **similarity_function** | Chọn lúc tạo index; đổi phải drop & tạo lại. |
| **LIMIT (bắt buộc)** | ANN query phải có LIMIT (trả top-k). |
| **Append-only vector** | Cột vector nên không overwrite/delete (tránh tombstone làm chậm). |
| **Lucene HNSW / JVector** | Engine ANN (Apache / DataStax). |

## 5.2. Core concepts (nếu chỉ nhớ mấy điều)
1. **4 bước:** keyspace/table (`VECTOR<FLOAT,N>`) → SAI index → load data → `ANN OF` query.
2. Cú pháp đúng: **`ORDER BY col ANN OF [vec] LIMIT k`** — KHÔNG `=`/`>=`.
3. Index là **SAI** (Storage-Attached Index), không phải "SAS/secondary index".
4. Cassandra vector **chỉ ANN**, không exact KNN, không "least-similar".
5. Điểm giống qua `similarity_cosine(...)`; cosine 0..1, không cần normalize; dot_product **cần** normalize.
6. `N` (số chiều) = model; insert sai chiều → lỗi. LIMIT bắt buộc.
7. **Vector nên append-only** — overwrite/delete làm ANN chậm (tombstone + rebuild index).
8. ANN là **cross-partition** (fan-out); thu hẹp bằng predicate partition nếu có.
9. similarity_function chọn **lúc tạo index**; đổi = drop & recreate.
10. Sweet spot: **write-heavy + always-on + đa vùng + scale khủng**, vector ngay trong hệ.

## 5.3. Mental models / analogy
- **"Dấu vân tay ý nghĩa gắn vào sản phẩm ngay trong hệ đang chạy"** — không cần vector DB riêng.
- **`ANN OF` = 'cho tôi k thứ gần cái này nhất', không phải 'cho tôi thứ bằng/vượt ngưỡng'.**
- **Vector Cassandra như bê tông: đổ xong đừng đục lại (append-only) — đục nhiều là nứt (tombstone).**

## 5.4. Code cần thuộc lòng (CQL)
```sql
-- Table + SAI index
CREATE TABLE ks.items (id int PRIMARY KEY, name text, embedding VECTOR<FLOAT,512>);
CREATE INDEX v_idx ON ks.items(embedding) USING 'sai';

-- Load
INSERT INTO ks.items (id, name, embedding) VALUES (1, 'X', [/*512 số*/]);

-- Search (đúng cú pháp) + điểm
SELECT name, similarity_cosine(embedding, [/*qvec*/]) AS score
FROM ks.items
ORDER BY embedding ANN OF [/*qvec*/]
LIMIT 5;
```

## 5.5. Câu hỏi phỏng vấn thường gặp + gợi ý trả lời

1. **"Cú pháp vector search của Cassandra?"** *(câu bẫy — nhiều người nói sai `=`/`>=`)*
   → `SELECT ... ORDER BY col ANN OF [query_vec] LIMIT k`. Điểm giống lấy qua `similarity_cosine(col, [vec])`. **Không** có toán tử `=`/`>=` trên vector.

2. **"Index cho vector tên gì, tạo sao?"**
   → **SAI (Storage-Attached Index)**: `CREATE INDEX ... USING 'sai'` (Apache) / `USING 'StorageAttachedIndex'` (DataStax). Không phải "SAS".

3. **"Cassandra có exact KNN cho vector không?"** *(câu bẫy)*
   → Không. Chỉ **ANN** (approximate). "Least-similar" cũng không hỗ trợ. LIMIT bắt buộc.

4. **"Vì sao vector nên append-only trong Cassandra?"** *(câu phân biệt staff)*
   → LSM: overwrite/delete → tombstone + phải rebuild ANN index qua compaction → search chậm. Docs khuyến nghị bảng vector không overwrite/delete cột vector.

5. **"Cosine vs dot_product khác gì khi dùng?"**
   → Cosine chia chuẩn sẵn (không cần normalize, 0..1). Dot_product **cần** vector normalize, nếu không kết quả vô nghĩa. Chọn hàm khớp với index.

6. **"Cassandra vs MongoDB cho vector search?"**
   → Cassandra: chỉ ANN, kỵ overwrite, sweet spot write-heavy/always-on/đa vùng. MongoDB: ANN+ENN+Flat, pre-filter mạnh, hybrid, quantization, cập nhật linh hoạt, reranking. Chọn theo workload.

7. **"ANN query chậm bất thường, nghi gì?"**
   → Cột vector bị overwrite/delete nhiều (tombstone); fan-out cross-partition + node chậm (tail); trộn similarity function; index chưa build xong.

## 5.6. One-liner đắt giá
- *"Cassandra tìm vector bằng `ORDER BY ... ANN OF ... LIMIT`, không bao giờ bằng `=` hay `>=`."*
- *"Index vector của Cassandra là **SAI** — Storage-Attached Index, không phải 'SAS'."*
- *"Cassandra chỉ có ANN: nhanh và gần đúng, không có exact KNN cho vector."*
- *"Vector trong Cassandra như bê tông đã đổ — append-only, đừng đục lại kẻo tombstone làm nứt hiệu năng."*
- *"Cosine tha cho bạn tội quên normalize; dot_product thì không — và nó im lặng trả rác."*
- *"Chọn Cassandra cho vector khi always-on đa vùng và write-heavy là sống còn; chọn MongoDB khi cần filter phong phú và cập nhật linh hoạt."*

---

### 📌 Ghi chú cập nhật (giữa 2026)
- **Đính chính bài gốc:** index là **SAI** (Storage-Attached Index), không phải "SAS"; truy vấn dùng **`ORDER BY col ANN OF [vec] LIMIT k`**, không phải `=`/`>=`.
- Cassandra 5.0: `VECTOR<FLOAT, N>` (chỉ FLOAT dùng cho search), SAI (CEP-7) + ANN qua SAI (CEP-30, Lucene HNSW; DataStax JVector). Similarity: `cosine` (default, không cần normalize) / `dot_product` (cần normalize) / `euclidean`. Chỉ ANN, không exact KNN, không least-similar. Cột vector tối ưu khi **không** overwrite/delete.
- Node.js `cassandra-driver` bản mới hỗ trợ kiểu vector (truyền mảng số). Python có `cassandra-driver` + CassIO/LangChain.
- Kiểm tra tài liệu chính thức (cassandra.apache.org/doc, docs.datastax.com) trước khi lên production.
