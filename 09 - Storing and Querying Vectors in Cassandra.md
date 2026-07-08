# Storing & Querying Vectors trong Cassandra + Ba phép đo Similarity
### Giáo trình từ Basic → Staff Engineer level (CQL + Node.js)

> **Nguồn:** Bài giảng *"Storing and Querying Vectors in Cassandra"* — 3 bước (set up vector search: keyspace/table/index → load data → query data) và **ba phương pháp đo similarity**: dot product, cosine, Euclidean. Chỗ đào sâu ngoài bài gốc đánh dấu 🧩 **[Ngoài bài gốc]**.
> Nối tiếp các bài Cassandra vector trước. Điểm mới của bài này là **ba metric** — nên đó là xương sống của giáo trình. Thông tin đối chiếu Cassandra 5.0 (giữa 2026).
>
> ⚠️ **Đính chính bài gốc:** Trong ví dụ query, video nói *"similarity được tính bằng **Euclidean** similarity search"* rồi ngay sau lại nói *"top 5 dựa trên **cosine** similarity"* — **lẫn lộn hai metric trong cùng một truy vấn**. Đây là điều **KHÔNG nên làm**: hàm similarity bạn tính phải **khớp** với metric của index; trộn Euclidean với cosine cho kết quả sai lệch (Phần 3). Giáo trình dùng nhất quán một metric.

---

# Phần 0 — 🗺️ Bản đồ bài học (Overview)

Bài này hoàn thiện vòng đời vector trong Cassandra: **lưu → đánh index → truy vấn**, và trả lời một câu hỏi nền tảng mà các bài trước lướt qua: *"đo hai vector 'giống nhau' bằng cách nào?"* Có **ba phép đo**: **dot product** (tích vô hướng), **cosine** (góc giữa hai vector), **Euclidean** (khoảng cách thẳng). Chọn đúng metric ảnh hưởng trực tiếp tới chất lượng kết quả — và metric phải được chọn **ngay lúc tạo index**, dùng nhất quán khi query.

**Sau khi học xong, bạn sẽ làm được:**
- Thực hiện đủ 3 bước lưu & query vector trong Cassandra (keyspace/table/index → insert → `ANN OF`).
- Tính bằng tay và phân biệt **dot product vs cosine vs Euclidean**, biết khi nào dùng cái nào.
- Hiểu vì sao **không được trộn metric**, và vì sao dot product cần normalize.
- Viết query đầy đủ: lấy điểm similarity + loại chính nó + sort + limit.
- Ở tầm staff: chọn metric theo model/bài toán, và trả lời phỏng vấn về similarity.

**Mạch kiến thức basic → staff:**
- 🟢 **Basic:** ba metric là gì (trực giác) → 3 bước → chạy tay cả ba trên vector nhỏ.
- 🟡 **Intermediate:** CQL đầy đủ (keyspace/table/index/insert/query) + query hoàn chỉnh + chọn metric + lỗi.
- 🔴 **Advanced:** toán & hình học ba metric, quan hệ giữa chúng, quy tắc "khớp metric", normalize, HNSW, edge case.
- 🟣 **Staff:** chọn metric ở scale, ảnh hưởng recall, filter×ANN, so MongoDB, system design.
- 🎯 **Interview cheatsheet.**

---

# Phần 1 — 🟢 BASIC (Nền tảng)

## 1.1. Vấn đề & analogy

Bạn quản lý kho thời trang khổng lồ. Khách xem một sản phẩm → bạn muốn chỉ ra "đồ tương tự". Nhưng máy tính cần một **con số** để nói "A giống B bao nhiêu". Ba cách đo con số đó:

- **Dot product:** hai vector "cùng hướng và cùng mạnh" tới đâu.
- **Cosine:** hai vector chỉ về **cùng hướng** tới đâu (bỏ qua độ dài) — như hỏi "hai mũi tên có chỉ cùng phía không", không quan tâm dài ngắn.
- **Euclidean:** hai điểm **cách nhau bao xa** trên bản đồ (đường chim bay).

Analogy: hai người đứng trên bản đồ. **Euclidean** = họ cách nhau mấy mét. **Cosine** = họ có nhìn về cùng một hướng không (bất kể đứng đâu). **Dot product** = kết hợp cả hướng lẫn "tầm với" (độ dài vector).

## 1.2. Ba bước (khung xương)

```
1. Set up vector search   keyspace -> table (cột vector) -> SAI index
2. Load vector data       INSERT ... [list of numbers]
3. Query vector data      SELECT ... ORDER BY col ANN OF [vec] LIMIT k
```

## 1.3. Ba metric — công thức 1 dòng

Cho hai vector A, B:
- **Dot product:** `A·B = Σ aᵢbᵢ` — càng lớn càng giống (nhạy với độ dài).
- **Cosine:** `cos = (A·B)/(‖A‖‖B‖)` ∈ [0,1] (trong Cassandra) — càng gần 1 càng giống; **bỏ qua độ dài**.
- **Euclidean distance:** `‖A−B‖ = √(Σ(aᵢ−bᵢ)²)` — càng **nhỏ** càng giống (ngược chiều hai cái trên).

## 1.4. Ví dụ chạy tay: tính cả ba trên vector nhỏ

A = `[1, 2]`, B = `[2, 3]`.

**Dot product:**
`1×2 + 2×3 = 2 + 6 = 8`

**Cosine:**
- `‖A‖ = √(1²+2²) = √5 ≈ 2.236`
- `‖B‖ = √(2²+3²) = √13 ≈ 3.606`
- `cos = 8 / (2.236 × 3.606) = 8 / 8.062 ≈ 0.992` → rất giống về hướng

**Euclidean distance:**
`√((1−2)² + (2−3)²) = √(1+1) = √2 ≈ 1.414`

**Đọc kết quả:** cosine 0.992 nói "gần như cùng hướng"; Euclidean 1.414 là khoảng cách nhỏ. Ba con số khác nhau nhưng cùng kết luận "A và B khá giống nhau". Chúng chỉ **khác nhau khi độ dài vector chênh lệch** (Phần 3).

## 1.5. Code "hello world" (CQL 3 bước)

```sql
-- Bước 1: set up
CREATE KEYSPACE recommendations
  WITH replication = {'class':'SimpleStrategy','replication_factor':1};

CREATE TABLE recommendations.products (
  product_id     int PRIMARY KEY,
  name           text,
  product_vector VECTOR<FLOAT, 3>
);

CREATE INDEX product_vector_index
  ON recommendations.products(product_vector) USING 'sai';   -- HNSW bên dưới

-- Bước 2: load
INSERT INTO recommendations.products (product_id, name, product_vector)
VALUES (1, 'T-Shirt', [0.9, 0.1, 0.8]);
-- ... product 2, 3 ...

-- Bước 3: query (chọn 5 gần nhất)
SELECT name FROM recommendations.products
ORDER BY product_vector ANN OF [0.88, 0.12, 0.79]
LIMIT 5;
```

## 1.6. ✅ Self-check Basic
1. Ba metric khác nhau ở điểm cốt lõi gì? (gợi ý: độ dài, góc, khoảng cách)
2. Với Euclidean, giống nhau thì giá trị lớn hay nhỏ? Ngược với cosine/dot chỗ nào?
3. Kể đúng 3 bước lưu & query vector trong Cassandra.

---

# Phần 2 — 🟡 INTERMEDIATE (Vận dụng)

## Bước 1 — Set up: chọn metric NGAY khi tạo index 🧩

Metric không phải chọn lúc query — nó gắn vào **index**. Apache Cassandra mặc định **cosine**; DataStax cho khai rõ:

```sql
-- DataStax: chọn similarity_function
CREATE CUSTOM INDEX product_vector_index
  ON recommendations.products(product_vector)
  USING 'StorageAttachedIndex'
  WITH OPTIONS = { 'similarity_function': 'cosine' };  -- cosine | dot_product | euclidean

-- Apache Cassandra 5.0 (mặc định cosine)
CREATE INDEX product_vector_index
  ON recommendations.products(product_vector) USING 'sai';
```
> Bên dưới là **HNSW** (bài giảng nhắc đúng lần này) — graph nhiều tầng cho ANN ~O(log N).

## Bước 2 — Load vector data

```sql
INSERT INTO recommendations.products (product_id, name, product_vector)
VALUES (1, 'T-Shirt', [0.12, -0.08, 0.45, /* ...N số... */]);
```
Vector là **list số thực**, dài đúng `N` (số chiều khai trong `VECTOR<FLOAT, N>`).

## Bước 3 — Query đầy đủ (loại chính nó + điểm + sort + limit)

Đây là bản hoàn chỉnh mà bài giảng mô tả (đã sửa lẫn lộn metric — dùng **nhất quán cosine**):

```sql
SELECT name,
       similarity_cosine(product_vector, [/* query vec */]) AS similarity
FROM recommendations.products
WHERE product_id != 123          -- loại chính sản phẩm đang xem (xem lưu ý)
ORDER BY product_vector ANN OF [/* query vec */]
LIMIT 5;                          -- 5 sản phẩm gần nhất
```
- **`similarity_cosine(...)`**: lấy điểm để hiển thị (khớp metric index = cosine).
- **`ORDER BY ... ANN OF ...`**: ANN chọn ứng viên gần nhất.
- **`LIMIT 5`**: top-5 (bắt buộc có LIMIT).
- **Loại self:** tránh trả về đúng sản phẩm đang xem.

> 🧩 **Lưu ý về `WHERE` phi khoá:** lọc theo cột không phải partition key + ANN có ràng buộc trong Cassandra; loại self an toàn nhất là lọc ở **tầng ứng dụng** (bỏ hàng có id trùng) hoặc dùng predicate trên khoá được index. Đừng lạm dụng `ALLOW FILTERING`.

## 2.4. Node.js (client)

```javascript
const cql = `
  SELECT name, similarity_cosine(product_vector, ?) AS similarity
  FROM recommendations.products
  ORDER BY product_vector ANN OF ?
  LIMIT ?`;
const res = await client.execute(cql, [qVec, qVec, 5], { prepare: true });
res.rows
   .filter(r => r.name !== currentName)      // loại self ở app cho chắc
   .forEach(r => console.log(r.similarity.toFixed(3), r.name));
```

## 2.5. Chọn metric nào? (bảng nhanh)

| Metric | Đo gì | Dùng khi | Lưu ý |
|---|---|---|---|
| **Cosine** | Góc (bỏ độ dài) | Text/NLP embeddings (mặc định) | Không cần normalize; 0..1 |
| **Dot product** | Hướng + độ lớn | Vector **đã normalize**; cần tốc độ | **Chưa normalize → kết quả rác** |
| **Euclidean** | Khoảng cách thẳng | Một số embedding ảnh/không gian | Nhạy với scale/độ lớn |

## 2.6. ⚠️ Ba lỗi thường gặp
1. **Trộn metric** (tính euclidean nhưng order theo cosine, như video) → thứ tự và điểm không khớp, gây hiểu nhầm. → Dùng **một** metric, khớp index.
2. **Dot product mà quên normalize** → điểm sai âm thầm (vector dài "thắng" oan). → Normalize, hoặc dùng cosine.
3. **Quên loại self** → sản phẩm đang xem luôn đứng đầu (giống 100% chính nó) → gợi ý vô nghĩa. → Loại theo id.

## 2.7. ✅ Self-check Intermediate
1. Metric được chọn ở bước nào — lúc tạo index hay lúc query?
2. Vì sao không nên trộn Euclidean với cosine trong một truy vấn?
3. Vì sao phải loại chính sản phẩm đang xem khỏi kết quả?

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu)

## 3.1. Toán & hình học ba metric

- **Dot product** `A·B = Σaᵢbᵢ`: hình học = `‖A‖‖B‖cosθ`. Vừa phụ thuộc **góc** vừa phụ thuộc **độ dài** cả hai vector. Vector dài → dot lớn dù góc không nhỏ hơn → **thiên vị vector dài**.
- **Cosine** `= A·B / (‖A‖‖B‖)`: chuẩn hoá bỏ độ dài, chỉ còn **góc** `cosθ`. Robust khi độ dài vector khác nhau (ví dụ tài liệu dài/ngắn).
- **Euclidean** `‖A−B‖ = √Σ(aᵢ−bᵢ)²`: khoảng cách tuyệt đối giữa hai điểm; nhạy với **cả vị trí lẫn độ lớn**.

## 3.2. Quan hệ giữa chúng (điểm ăn điểm phỏng vấn) 🧩

Với **vector đã normalize** (‖v‖ = 1):
- **Dot product = cosine** (vì mẫu số = 1).
- **Euclidean² = 2 − 2·cosine** → Euclidean và cosine cho **cùng thứ tự xếp hạng**. Nghĩa là với vector normalized, ba metric về cơ bản tương đương về ranking.

→ Khác biệt giữa ba metric **chỉ thực sự quan trọng khi vector KHÔNG normalize** (độ dài khác nhau). Đây là chìa khoá hiểu "khi nào chọn metric nào mới quan trọng".

## 3.3. Quy tắc sống còn: metric query PHẢI khớp metric index

Cassandra index được xây theo **một** similarity function. Nếu bạn `ORDER BY ... ANN OF` (dùng metric của index để chọn ứng viên) nhưng lại `SELECT similarity_euclidean(...)` (tính điểm bằng metric khác), thì:
- **Thứ tự** hàng theo metric-của-index, nhưng **cột điểm** theo metric khác → điểm có thể **tăng dần** trong khi hàng đáng lẽ giảm dần → nhìn vào tưởng sai/loạn.
Đây chính xác là lỗi trong video (order ANN theo cosine nhưng nói tính Euclidean). → **Luôn dùng cùng một metric** cho index và cho hàm similarity hiển thị.

## 3.4. Normalize — vì sao quan trọng với dot product
Tài liệu Cassandra nói thẳng: *nếu embedding không được normalize, dot product trả kết quả vô nghĩa một cách âm thầm.* Vì dot product thiên vị vector dài, một vector "to" nhưng lệch hướng vẫn có thể thắng vector "vừa" nhưng đúng hướng. Cosine tránh được điều này (chia chuẩn sẵn). → Nếu không chắc, **dùng cosine**.

## 3.5. HNSW nhắc lại
Cả ba metric đều chạy trên **HNSW index** (graph nhiều tầng, greedy traversal, ~O(log N)). Metric chỉ đổi **cách đo khoảng cách giữa các node** khi HNSW duyệt; cấu trúc graph và độ phức tạp không đổi.

## 3.6. ⚠️ Edge case
- **Null vector (toàn 0) với cosine:** mẫu số = 0 → không xác định. Tránh insert.
- **Vector chưa normalize + dot product** → rác âm thầm.
- **Trộn metric** → điểm và thứ tự lệch.
- **Độ dài vector rất chênh** (tài liệu dài vs câu ngắn) → cosine an toàn hơn dot/euclidean.
- **Đổi metric sau khi có data** → phải drop & recreate index (tốn).

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống & lãnh đạo kỹ thuật)

## 4.1. Chọn metric là quyết định kiến trúc (khó đảo)
Metric gắn vào index → đổi = drop & rebuild index (tốn ở scale petabyte). Vì vậy chọn đúng từ đầu:
- **Text/NLP embeddings (USE, OpenAI, sentence-transformers):** hầu hết train cho **cosine/dot product** → chọn **cosine** (an toàn, không lo normalize).
- **Nếu pipeline đã normalize vector** → dot product nhanh hơn, tương đương cosine.
- **Một số embedding ảnh/không gian** dùng Euclidean.
- **Sai metric so với lúc train model** → recall tụt **âm thầm** (không crash) — đây là chỗ khó và hay bị bỏ sót.

## 4.2. Metric × recall × chất lượng
Metric không chỉ là "công thức" — nó định hình **kết quả nào được coi là gần**. Chọn sai làm gợi ý kém mà không có lỗi báo. Staff phải: (1) biết model được train cho metric nào, (2) đo **recall/quality offline** khi đổi metric, (3) không đổi metric tuỳ hứng vì phải rebuild index.

## 4.3. Filter × ANN ở scale
Loại self (id != current) và filter (category, region) hữu ích nhưng có ràng buộc trong Cassandra (query-first, tránh `ALLOW FILTERING`). Cách thực chiến: thu hẹp bằng **partition key** khi có thể (vd ANN trong một category được thiết kế thành khoá), phần còn lại lọc ở app. Đừng biến ANN thành full-cluster scan.

## 4.4. So sánh metric: Cassandra vs MongoDB
Cả hai hỗ trợ cosine / dot product / euclidean với ngữ nghĩa tương đương:

| | Cassandra | MongoDB Atlas |
|---|---|---|
| Cosine | `cosine` (default, 0..1) | `cosine` |
| Dot product | `dot_product` (cần normalize) | `dotProduct` (cần normalize) |
| Euclidean | `euclidean` | `euclidean` |
| Chọn ở đâu | Lúc tạo SAI index | Trong vector index definition |
| Đổi metric | Drop & recreate index | Sửa & rebuild index |

Nguyên tắc chung cho cả hai: **khớp metric với cách model được train**; mặc định **cosine** khi không chắc.

## 4.5. Chi phí, ops, monitoring
- **Cost:** metric không đổi chi phí storage; nhưng chọn sai → phải rebuild index (tốn I/O lớn ở scale).
- **Monitoring:** recall offline theo metric, p99 ANN latency, tombstone (nếu vector đổi), phân phối điểm similarity (phát hiện metric lệch).
- **Failure modes:** metric-mismatch (index vs query) → điểm loạn; dot product chưa normalize → rác; null vector cosine.

## 4.6. Ảnh hưởng tổ chức
- **Giải thích cho non-technical:** *"Có ba cách đo 'giống nhau': cùng hướng (cosine), khoảng cách (Euclidean), hay kết hợp (dot product). Ta chọn cách khớp với cách AI của ta 'nghĩ', vì chọn sai thì gợi ý kém mà hệ thống vẫn báo chạy bình thường."*
- **Chi phí ẩn:** chọn metric là quyết định gần như một chiều (đổi phải rebuild). Staff phải chốt metric dựa trên **model embedding**, và **chặn lỗi trộn metric** trong review code — vì nó không crash, chỉ làm chất lượng tụt.

## 4.7. 📐 Câu hỏi system design mẫu + hướng trả lời staff

> **"Thiết kế 'similar products' cho sàn thời trang, chọn similarity metric và giải thích."**

**Khung staff:**
1. **Clarify:** embedding từ model nào (train cho metric gì)? vector có normalize không? ảnh hay text?
2. **Chọn metric:** text embedding → **cosine** (không lo normalize, robust độ dài). Nếu pipeline normalize sẵn → dot product (nhanh, tương đương). Ảnh → cân nhắc euclidean tuỳ model.
3. **Set up:** `VECTOR<FLOAT,N>` + SAI index với `similarity_function` đã chọn (HNSW). Query `ORDER BY ... ANN OF ... LIMIT`, loại self, dùng **cùng** hàm similarity để hiển thị điểm.
4. **Scale & ops:** thu hẹp ANN bằng category-partition; đo recall offline; **không đổi metric tuỳ hứng** (rebuild tốn). Nói rõ: *"tôi chọn cosine vì embedding text của tôi train cho nó và cosine không nhạy độ dài mô tả dài/ngắn; tôi KHÔNG trộn metric để điểm và thứ tự nhất quán."*

Điểm ăn tiền: gắn metric với **model + normalize**, biết **quan hệ ba metric khi normalized**, và **quy tắc khớp metric**.

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN (Interview Cheatsheet)

## 5.1. Keywords bắt buộc nhớ

| Keyword | Định nghĩa 1 dòng |
|---|---|
| **Dot product** | `Σaᵢbᵢ`; hướng + độ lớn; nhạy độ dài; cần normalize. |
| **Cosine similarity** | `A·B/(‖A‖‖B‖)`; góc, bỏ độ dài; 0..1; mặc định, không cần normalize. |
| **Euclidean distance** | `√Σ(aᵢ−bᵢ)²`; khoảng cách thẳng; nhỏ = giống. |
| **similarity_function** | Chọn lúc tạo SAI index (cosine/dot_product/euclidean). |
| **`ANN OF` + LIMIT** | Cú pháp query; LIMIT bắt buộc. |
| **`similarity_cosine(...)`** | Hàm lấy điểm; phải khớp metric index. |
| **Normalize** | Đưa ‖v‖=1; bắt buộc cho dot product. |
| **HNSW** | Graph ANN bên dưới; metric chỉ đổi cách đo khoảng cách. |
| **Metric mismatch** | Trộn metric index vs query → điểm/thứ tự loạn. |
| **Loại self** | Bỏ chính sản phẩm đang xem khỏi kết quả. |

## 5.2. Core concepts (nếu chỉ nhớ mấy điều)
1. **3 bước:** set up (keyspace/table/**index chọn metric**) → load → query `ANN OF`.
2. **Ba metric:** dot product (hướng+độ lớn), cosine (góc), euclidean (khoảng cách).
3. Euclidean: **nhỏ = giống**; cosine/dot: **lớn = giống**.
4. Metric chọn **lúc tạo index**; đổi = drop & recreate.
5. **Không trộn metric** — query similarity phải khớp index (lỗi trong video).
6. **Dot product cần normalize**; chưa normalize → rác âm thầm. Cosine không cần.
7. Vector **normalized** → dot = cosine, và euclidean cùng ranking với cosine.
8. Khác biệt metric chỉ quan trọng khi vector **không normalize**.
9. **Loại self** (id != current) kẻo sản phẩm đang xem luôn đứng đầu.
10. Mặc định an toàn: **cosine**; khớp với cách model được train.

## 5.3. Mental models / analogy
- **Cosine = hai mũi tên có chỉ cùng hướng không (kệ dài ngắn); Euclidean = hai điểm cách nhau mấy mét; dot = hướng nhân độ dài.**
- **Vector normalized = mọi mũi tên dài bằng nhau → ba thước đo đồng ý với nhau.**
- **Trộn metric = cân bằng cái cân này, đọc số bằng cân khác.**

## 5.4. Code cần thuộc lòng

**Tính 3 metric bằng tay (JS, hay bị bảo viết):**
```javascript
const dot = (a,b) => a.reduce((s,x,i)=>s+x*b[i],0);
const norm = a => Math.hypot(...a);
const cosine = (a,b) => dot(a,b)/(norm(a)*norm(b));
const euclid = (a,b) => Math.hypot(...a.map((x,i)=>x-b[i]));
```
**Query Cassandra (metric nhất quán):**
```sql
SELECT name, similarity_cosine(product_vector, [/*q*/]) AS sim
FROM recommendations.products
ORDER BY product_vector ANN OF [/*q*/]
LIMIT 5;
```

## 5.5. Câu hỏi phỏng vấn thường gặp + gợi ý trả lời

1. **"Ba cách đo similarity khác nhau thế nào?"**
   → Dot product (hướng+độ lớn), cosine (chỉ góc, bỏ độ dài), euclidean (khoảng cách thẳng). Euclidean nhỏ=giống; hai cái kia lớn=giống.

2. **"Chọn metric nào?"** *(câu trade-off)*
   → Khớp cách model train; text → cosine (không lo normalize). Normalize sẵn → dot product (nhanh, tương đương). Ảnh → có thể euclidean.

3. **"Có được tính euclidean rồi order theo cosine không?"** *(câu bẫy — chính là lỗi video)*
   → Không. Metric query phải khớp metric index; trộn → điểm và thứ tự lệch, gây hiểu nhầm.

4. **"Dot product và cosine khi nào bằng nhau?"** *(câu ăn điểm)*
   → Khi vector **normalized** (‖v‖=1): mẫu số cosine =1 → dot = cosine; euclidean cũng cùng ranking. Khác biệt chỉ khi độ dài chênh.

5. **"Dùng dot product mà kết quả sai, vì sao?"**
   → Vector chưa normalize → dot thiên vị vector dài → rác âm thầm. Normalize hoặc chuyển cosine.

6. **"Vì sao loại chính sản phẩm đang xem?"**
   → Nó giống chính nó 100% → luôn đứng đầu → gợi ý vô nghĩa. Lọc theo id (tốt nhất ở app hoặc predicate khoá).

7. **"Đổi metric ở production tốn gì?"**
   → Metric gắn index → phải **drop & recreate index** → rebuild tốn I/O ở scale. Nên chốt đúng từ đầu.

## 5.6. One-liner đắt giá
- *"Cosine hỏi hai mũi tên có cùng hướng không; Euclidean hỏi cách nhau bao xa; dot product hỏi cả hai."*
- *"Với vector normalized, ba metric bắt tay nhau — khác biệt chỉ lộ khi độ dài chênh."*
- *"Đừng cân bằng cái cân này rồi đọc số bằng cân khác — metric query phải khớp metric index."*
- *"Dot product không tha tội quên normalize, và nó im lặng trả rác."*
- *"Metric gắn vào index — chọn sai là hẹn lịch rebuild, không phải sửa một dòng query."*
- *"Quên loại self thì gợi ý 'sản phẩm tương tự' số một luôn là chính nó."*

---

### 📌 Ghi chú cập nhật (giữa 2026)
- **Đính chính bài gốc:** không trộn metric — hàm similarity query phải khớp `similarity_function` của index.
- Cassandra 5.0: ba metric `cosine` (mặc định, 0..1, không cần normalize) / `dot_product` (cần normalize) / `euclidean`; chọn lúc tạo SAI index; đổi = drop & recreate. ANN qua HNSW (Apache Lucene) / JVector (DataStax). Cú pháp `ORDER BY col ANN OF [vec] LIMIT k` (+ `similarity_cosine`).
- Quan hệ: vector normalized → dot = cosine, euclidean cùng ranking. Khác biệt metric chỉ đáng kể khi không normalize.
- Kiểm tra tài liệu chính thức (cassandra.apache.org/doc, docs.datastax.com) trước khi lên production.
