# Performing Vector Search trong MongoDB — Query Side
### Giáo trình từ Basic → Staff Engineer level (Node.js)

> **Nguồn:** Bài giảng *"Performing Vector Search in MongoDB"* — quy trình query 7 bước: define function → connect → access db/collection → generate query embedding (USE) → **calculate cosine similarity** → log similar products → close. Bài cũng giới thiệu toán tử **`$vectorSearch`** (index, queryVector, path, numCandidates, limit). Chỗ đào sâu ngoài bài gốc đánh dấu 🧩 **[Ngoài bài gốc]**.
> Nối tiếp 4 bài trước. Vẫn dùng **Node.js + USE (512 chiều)**.
>
> ⚠️ **Điểm quan trọng nhất bài gốc KHÔNG nói rõ:** Bài này thực ra trình bày **HAI cách** làm vector search — (A) tự tính cosine similarity trong aggregation pipeline, và (B) toán tử `$vectorSearch`. **Hai cách này rất khác nhau về hiệu năng** (một cái O(N) không index, một cái ANN có index). Hiểu sự khác biệt này là mấu chốt của cả bài — Phần 3 sẽ mổ xẻ.

---

# Phần 0 — 🗺️ Bản đồ bài học (Overview)

Bốn bài trước bạn học *lưu* vector; bài này học **truy vấn** — cho một câu/ảnh query, tìm document có vector gần nhất. Bài giảng đi qua 7 bước Node.js và cho thấy **hai kỹ thuật**: tự tính **cosine similarity** trong aggregation pipeline (`$project` tính điểm → `$match > 0.7` → `$sort`), và toán tử chuyên dụng **`$vectorSearch`** (dùng index ANN). Cùng ra "sản phẩm tương tự", nhưng cơ chế và khả năng scale khác hẳn.

**Sau khi học xong, bạn sẽ làm được:**
- Viết hàm `searchSimilarProducts(queryText)` hoàn chỉnh (Node.js): embed query → tìm → log → close.
- Tự tính cosine similarity **trong** aggregation pipeline và hiểu vì sao nó **không scale**.
- Dùng `$vectorSearch` đúng cách và giải thích khác biệt với cách thủ công.
- Chọn ngưỡng similarity (0.7...) và hiểu ý nghĩa của nó.
- Ở tầm staff: biết khi nào brute-force chấp nhận được, khi nào bắt buộc ANN, và thiết kế query path chịu tải.

**Mạch kiến thức basic → staff:**
- 🟢 **Basic:** query = tìm hàng xóm gần nhất → 7 bước → ví dụ tối giản.
- 🟡 **Intermediate:** code 7 bước đầy đủ + cả hai cách (manual cosine & `$vectorSearch`) + ngưỡng + lỗi.
- 🔴 **Advanced:** **brute-force O(N) vs ANN O(log N)** — mổ xẻ, Big-O, khi nào dùng cái nào, tính cosine trong aggregation thật sự chạy ra sao, edge case.
- 🟣 **Staff:** query path ở quy mô lớn, latency, threshold tuning, caching, fallback, system design.
- 🎯 **Interview cheatsheet.**

---

# Phần 1 — 🟢 BASIC (Nền tảng)

## 1.1. Vấn đề & analogy (từ bài giảng)

Bạn là **nhà thiết kế thời trang**, đang tìm một mẫu áo trong đầu nhưng **không tả nổi bằng lời**. Keyword search vô dụng. Vector search giải quyết: nó tìm item **giống về hình dạng/ý nghĩa** dựa trên vector trong không gian nhiều chiều. Bạn đưa một mô tả mơ hồ (hoặc ảnh) → nó trả về mẫu gần nhất.

Bản chất kỹ thuật của "perform vector search" chỉ là: **biến query thành vector, rồi tìm các vector gần nó nhất** (nearest neighbors).

## 1.2. Bảy bước query (khung xương)

```
1. Define function          searchSimilarProducts(queryText)
2. Connect to MongoDB        new MongoClient(uri) + connect()
3. Access db & collection    db.collection("products")
4. Generate query embedding  USE embed(queryText) -> query vector
5. Calculate cosine similarity  so query vector với vector các document
6. Log similar products      in kết quả (đã sort theo độ giống)
7. Close connection          client.close()
```

Bước 5 là trái tim — và là chỗ có **hai cách làm** (đào sâu ở Phần 2–3).

## 1.3. Cosine similarity nhắc lại nhanh

Đo **độ giống theo hướng** của 2 vector, giá trị `[-1, 1]`; càng gần 1 càng giống. `cos(A,B) = (A·B)/(‖A‖‖B‖)`. Bài giảng dùng ngưỡng **> 0.7** để lọc "đủ giống".

## 1.4. Ví dụ chạy tay (ngưỡng similarity)

Query "áo ấm mùa đông" → vector Q. Ba document:
- Hoodie: cos(Q, Hoodie) = **0.82** → > 0.7 ✅ giữ
- T-shirt: cos = **0.45** → < 0.7 ❌ loại
- Shoes: cos = **0.30** → < 0.7 ❌ loại

Kết quả: chỉ Hoodie qua ngưỡng. Ngưỡng 0.7 là "bộ lọc chất lượng" — quá thấp thì nhiều rác, quá cao thì bỏ sót (tuning ở Phần 4).

## 1.5. Code "hello world" (khung hàm query Node.js)

```javascript
const { MongoClient } = require("mongodb");

async function searchSimilarProducts(queryText) {   // (1) define
  const client = new MongoClient(process.env.MONGO_URI);
  await client.connect();                            // (2) connect
  const col = client.db("product_vector").collection("products");  // (3) access

  const queryVec = await embedQuery(queryText);      // (4) embed (Phần 2)

  // (5) tìm bằng $vectorSearch (cách đơn giản nhất)
  const results = await col.aggregate([
    { $vectorSearch: { index:"vector_index", path:"embedding",
        queryVector: queryVec, numCandidates:50, limit:5 } },
    { $project: { name:1, _id:0, score:{ $meta:"vectorSearchScore" } } }
  ]).toArray();

  console.log(results);                              // (6) log
  await client.close();                              // (7) close
}
```

## 1.6. ✅ Self-check Basic
1. "Perform vector search" về bản chất là làm gì với query?
2. Kể đúng 7 bước query trong bài giảng.
3. Ngưỡng cosine > 0.7 có tác dụng gì? Đặt quá cao / quá thấp thì sao?

---

# Phần 2 — 🟡 INTERMEDIATE (Vận dụng) — Đầy đủ 7 bước & hai cách làm

## 2.1. Bước 4 — Generate query embedding (USE, cùng model với data)

```javascript
const use = require("@tensorflow-models/universal-sentence-encoder");
require("@tensorflow/tfjs-node");

let _model = null;
async function getModel() {           // load 1 lần, tái sử dụng
  if (!_model) _model = await use.load();
  return _model;
}

async function embedQuery(text) {
  const model = await getModel();
  const t = await model.embed([text]);   // tensor [1, 512]
  const vec = t.arraySync()[0];          // -> mảng 512 số
  t.dispose();                           // 🧩 dọn bộ nhớ tensor
  return vec;
}
```
> 🧩 Query **phải** embed bằng USE — **cùng model đã dùng lúc lưu data**. Khác model = vô nghĩa.

## 2.2. CÁCH A — Tự tính cosine similarity trong aggregation (bài giảng mô tả)

Bài giảng nói: `$project` tính similarity → `$match` giữ score > 0.7 → `$sort` giảm dần → `.toArray()`. Đây là tính cosine **thủ công cho MỌI document** (không dùng index). Vì USE đã normalized (‖v‖≈1), cosine ≈ dot product, nên có thể tính gọn bằng `$reduce`:

```javascript
async function searchManual(queryText) {
  const client = new MongoClient(process.env.MONGO_URI);
  await client.connect();
  const col = client.db("product_vector").collection("products");
  const q = await embedQuery(queryText);

  const results = await col.aggregate([
    { $addFields: {                       // tính dot product = Σ a_i * b_i
        score: {
          $reduce: {
            input: { $range: [0, { $size: "$embedding" }] },
            initialValue: 0,
            in: { $add: [ "$$value",
              { $multiply: [
                { $arrayElemAt: ["$embedding", "$$this"] },
                { $arrayElemAt: [q, "$$this"] }
              ] } ] }
          }
        }
    }},
    { $match: { score: { $gt: 0.7 } } },  // ngưỡng chất lượng
    { $sort:  { score: -1 } },            // giống nhất lên đầu
    { $project: { name: 1, score: 1, _id: 0 } }
  ]).toArray();

  console.log(results);
  await client.close();
}
```

**Đặc điểm CÁCH A:** không cần vector index; chính xác 100% (exact); nhưng **quét toàn bộ collection** → O(N) → **chỉ hợp dataset nhỏ / học tập**. Với triệu document là thảm hoạ.

## 2.3. CÁCH B — Toán tử `$vectorSearch` (bài giảng cũng giới thiệu)

```javascript
const results = await col.aggregate([
  { $vectorSearch: {
      index:        "vector_index",  // tên vector search index đã tạo
      path:         "embedding",     // field chứa vector trong document
      queryVector:  q,               // vector query
      numCandidates: 50,             // số ứng viên ANN duyệt
      limit:        5                // số kết quả trả về
  }},
  { $project: { name:1, _id:0, score:{ $meta:"vectorSearchScore" } } }
]).toArray();
```

Bài giảng liệt kê đúng các field: **index, queryVector, path, numCandidates, limit**. Khác CÁCH A: dùng **index HNSW** → ANN → **~O(log N)** → scale tới triệu/tỷ vector.

## 2.4. So sánh nhanh hai cách (nhớ bảng này là hiểu bài)

| | CÁCH A: cosine thủ công | CÁCH B: `$vectorSearch` |
|---|---|---|
| Cần vector index? | Không | **Có** (HNSW) |
| Độ chính xác | Exact 100% | Approximate (recall cao) |
| Độ phức tạp | **O(N)** — quét hết | **~O(log N)** |
| Scale | Chỉ dataset nhỏ | Triệu–tỷ vector |
| Ngưỡng | `$match score > 0.7` | Lọc bằng `$meta` score sau |
| Khi nào | Học tập, N nhỏ, exact bắt buộc | Production, mặc định |

## 2.5. Ngưỡng similarity 0.7 nghĩa là gì?

0.7 là **ngưỡng chất lượng** do bạn chọn, không phải hằng số thần thánh. Nó nói "chỉ giữ document giống ít nhất 70% về hướng". Với `$vectorSearch`, làm tương tự bằng cách `$match` trên `vectorSearchScore`:
```javascript
{ $match: { score: { $gte: 0.7 } } }   // đặt SAU $project có score
```

## 2.6. ⚠️ Ba lỗi thường gặp
1. **Dùng CÁCH A ở production.** Chạy mượt lúc dev (ít data), chết lúc prod (nhiều data) vì O(N). → Dùng `$vectorSearch` khi N lớn.
2. **Đặt `$match` threshold TRƯỚC `$vectorSearch`.** `$vectorSearch` phải là **stage đầu tiên**; lọc score đặt ở stage sau. Sai thứ tự = lỗi hoặc không lọc được.
3. **Tạo `MongoClient` mỗi lần search.** Trong hàm query gọi liên tục → cạn connection. → Tái sử dụng một client + một model (load USE 1 lần).

## 2.7. ✅ Self-check Intermediate
1. Hai cách "perform vector search" trong bài khác nhau ở điểm cốt lõi nào?
2. Vì sao CÁCH A (cosine thủ công) không scale?
3. `$vectorSearch` phải nằm ở vị trí nào trong pipeline? Lọc theo ngưỡng score đặt ở đâu?

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu)

## 3.1. Mổ xẻ: vì sao cosine thủ công là brute-force

CÁCH A tính `dot product` cho **từng document** rồi sort. Đây đúng là **exact KNN / brute-force**: độ phức tạp **O(N·d)** mỗi query (N document, d=512 chiều). Với N=1 triệu: 512 triệu phép nhân/query, cộng chi phí `$sort` O(N log N) trên toàn bộ. **Không có index nào được dùng** — mọi document bị đọc và tính. Đây là lý do nó chỉ hợp N nhỏ.

🧩 Chi tiết dễ bị bỏ qua: vì tính trong aggregation, MongoDB phải **materialize** score cho mọi document trước khi `$match`/`$sort` — không có "short-circuit". Càng nhiều document, càng chậm tuyến tính.

## 3.2. `$vectorSearch` làm gì khác? (HNSW)

`$vectorSearch` **không** tính similarity cho mọi document. Nó dùng **HNSW index** (graph nhiều tầng) để chỉ khám phá ~`numCandidates` node gần query → ~**O(log N)**. Đánh đổi: kết quả **approximate** (recall < 100%), nhưng ở scale lớn đây gần như luôn là lựa chọn đúng.

**`numCandidates`** điều khiển recall–speed: cao → duyệt nhiều node → recall cao, chậm hơn. Rule: `numCandidates ≈ 10–20 × limit`.

## 3.3. Bảng Big-O

| Thao tác | CÁCH A (manual) | CÁCH B (`$vectorSearch`/HNSW) |
|---|---|---|
| Tính similarity | O(N·d) mọi doc | ~O(log N · d) trên ứng viên |
| Sort | O(N log N) | Chỉ trên ~numCandidates |
| Cần RAM cho graph | Không | Có (HNSW in RAM) |
| Recall | 100% | 95–99% (tuỳ numCandidates) |

## 3.4. USE normalized → dot product đủ

USE trả vector **xấp xỉ normalized** (‖v‖≈1). Khi đó `cos(A,B) = A·B / (‖A‖‖B‖) ≈ A·B`. Nên CÁCH A có thể bỏ phần chia chuẩn (như code 2.2 làm) mà xếp hạng vẫn đúng → nhanh hơn chút. 🧩 Nhưng nếu **không chắc** model có normalize không → phải chia đủ chuẩn, kẻo score sai lệch.

## 3.5. Khi nào brute-force (CÁCH A) lại HỢP LÝ?
- N nhỏ (vài nghìn document) → O(N) vẫn nhanh, khỏi tốn công tạo/duy trì index.
- Cần **exact 100%** (không chấp nhận recall < 100%), ví dụ compliance.
- Sau khi **pre-filter chặt** cắt xuống tập nhỏ → tính exact trên phần còn lại (MongoDB có **ENN**/`exact:true` chính là để làm điều này gọn hơn).

## 3.6. ⚠️ Edge case
- **Collection rỗng / chưa có embedding:** query trả rỗng, không lỗi rõ ràng → validate.
- **Query embedding khác chiều data** (đổi model giữa chừng): CÁCH A ra score rác/lỗi độ dài; CÁCH B lỗi dimension.
- **Ngưỡng 0.7 cho ra 0 kết quả:** với một số model/khoảng cách, score phân bố khác → 0.7 có thể quá chặt. Đo phân phối score thực tế rồi chỉnh ngưỡng.
- **`$sort` không giới hạn trên N lớn (CÁCH A):** tốn RAM/spill to disk → thêm `$limit` sớm nếu buộc dùng.

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống & lãnh đạo kỹ thuật)

## 4.1. Query path ở quy mô lớn

Mỗi query gồm 2 phần latency: **embed query** (USE local ~10–50ms, không có network) + **search** (CÁCH B ~10–50ms; CÁCH A tăng tuyến tính theo N → không dùng được ở scale). Ở tầm staff:
- **Không bao giờ dùng CÁCH A cho collection lớn.** Nó là công cụ dạy học / N nhỏ.
- **Cache query embedding** cho query phổ biến (nhiều user gõ cùng thứ) → bỏ bước embed.
- **Load model một lần, giữ ấm.** Đừng `use.load()` mỗi request (tải lại model = latency khủng).
- **Reuse MongoClient** (connection pool) toàn app.

## 4.2. Threshold tuning — quyết định sản phẩm, không phải kỹ thuật thuần
Ngưỡng 0.7 ảnh hưởng trực tiếp **precision vs recall** mà user cảm nhận:
- Ngưỡng cao → ít kết quả nhưng rất đúng (precision cao, recall thấp) → có thể trả rỗng, user thất vọng.
- Ngưỡng thấp → nhiều kết quả nhưng lẫn rác.
Staff làm: **đo phân phối score trên traffic thật**, A/B test ngưỡng theo metric kinh doanh (click-through, conversion), không cắm 0.7 vì thấy trong tutorial.

## 4.3. Reliability & fallback
- **Model tải fail / OOM (quên dispose):** query path sập → cần health check + fallback sang keyword/`$search`.
- **Vector service degrade:** trả kết quả cũ từ cache, hoặc fallback category-browse.
- **Recall drift:** đo offline định kỳ; nếu tụt (do data phình, numCandidates cũ) → tăng numCandidates hoặc rebuild index.

## 4.4. Monitoring cho query path
p50/p95/**p99** latency (tách embed vs search), tỉ lệ query **0-kết-quả** (dấu hiệu ngưỡng quá chặt hoặc data thiếu), recall offline, cache hit rate của query embedding, memory tfjs (`tf.memory()`), QPS.

## 4.5. Ảnh hưởng tổ chức
- **Giải thích cho non-technical:** *"Khách mô tả mơ hồ hoặc đưa ảnh, hệ thống trả về đúng thứ họ muốn — và ta có một 'núm vặn độ khắt khe' (ngưỡng) để cân giữa 'ít mà đúng' và 'nhiều mà rộng'."*
- **Chi phí ẩn:** giữ model ấm (RAM), cache, tuning ngưỡng theo mùa/campaign. Quyết định **exact (brute-force) vs approximate (ANN)** là quyết định về SLA + chi phí + độ chính xác — staff phải nêu rõ trade-off cho stakeholder.

## 4.6. 📐 Câu hỏi system design mẫu + hướng trả lời staff

> **"Thiết kế 'visual similarity search' cho một nền tảng thời trang, 50 triệu sản phẩm, trả kết quả < 150ms, và cho phép chỉnh 'độ giống tối thiểu'."**

**Khung staff:**
1. **Clarify:** query bằng ảnh hay text hay cả hai? 50M cố định hay tăng? cần filter (brand/giá/size)? "độ giống tối thiểu" là ngưỡng user chỉnh được?
2. **Query path:** ảnh/text → embed realtime (model giữ ấm, cache cho query lặp) → **`$vectorSearch`** (KHÔNG dùng cosine thủ công vì 50M → O(N) chết) + pre-filter brand/size → `$match` theo ngưỡng user chọn.
3. **Tuning:** `numCandidates ≈ 200` cho recall ~97%; ngưỡng mặc định đo từ traffic, cho user kéo slider (map slider → score threshold).
4. **Scale:** quantization để vector 50M vừa RAM; Search Nodes tách workload; cache "similar" cho top sản phẩm.
5. **Trade-off & fallback:** approximate 97% để đạt p99 150ms; fallback keyword khi vector service lỗi; nếu ngưỡng user quá cao ra rỗng → gợi ý nới ngưỡng thay vì trả trang trắng. Nói rõ: *"tôi chọn ANN thay vì tính cosine thủ công vì ở 50M, brute-force là O(N) không thể đạt 150ms; ngưỡng là tham số sản phẩm nên tôi để user điều khiển và log để tinh chỉnh."*

Điểm ăn tiền: **phân biệt rõ brute-force vs ANN** và biết ngưỡng similarity là quyết định sản phẩm, không phải hằng số.

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN (Interview Cheatsheet)

## 5.1. Keywords bắt buộc nhớ

| Keyword | Định nghĩa 1 dòng |
|---|---|
| **Query embedding** | Vector của câu/ảnh truy vấn (cùng model với data). |
| **Cosine similarity** | Đo giống theo hướng, ∈[-1,1]; ngưỡng phổ biến >0.7. |
| **Manual cosine (aggregation)** | Tự tính similarity mọi document → exact, **O(N)**, không index. |
| **`$vectorSearch`** | Toán tử ANN dùng HNSW index → **~O(log N)**, scale. |
| **index / path / queryVector / numCandidates / limit** | 5 field cốt lõi của `$vectorSearch`. |
| **`$meta: "vectorSearchScore"`** | Lấy điểm similarity từ `$vectorSearch`. |
| **`$reduce` / `$arrayElemAt`** | Operator để tự tính dot product trong pipeline. |
| **Threshold (0.7)** | Ngưỡng chất lượng lọc kết quả; tham số sản phẩm. |
| **Brute-force / exact KNN** | Quét hết, chính xác 100%, không scale. |
| **ANN** | Gần đúng, nhanh, scale; đánh đổi recall. |
| **`.toArray()`** | Thực thi pipeline, trả mảng kết quả. |

## 5.2. Core concepts (nếu chỉ nhớ mấy điều)
1. Query = **embed câu hỏi rồi tìm vector gần nhất**; 7 bước: define→connect→access→embed→similarity→log→close.
2. Có **hai cách**: tự tính cosine (exact, O(N), không index) vs `$vectorSearch` (ANN, O(log N), có index).
3. **CÁCH A không scale** — chỉ N nhỏ / cần exact; production dùng `$vectorSearch`.
4. `$vectorSearch` phải là **stage đầu**; lọc ngưỡng score đặt ở stage sau.
5. `numCandidates` cao → recall cao, chậm hơn (~10–20×limit).
6. USE normalized → cosine ≈ dot product → CÁCH A có thể bỏ chia chuẩn.
7. Query **cùng embedding model** với data; khác model = rác.
8. Ngưỡng 0.7 là **tham số sản phẩm** (precision vs recall), không phải hằng số — đo & A/B test.
9. Giữ **model ấm + reuse client + cache query embedding** cho query path chịu tải.
10. Fallback keyword/`$search` khi vector service lỗi.

## 5.3. Mental models / analogy
- **Nhà thiết kế tả mơ hồ → hệ thống chỉ đúng mẫu:** vector search hiểu ý.
- **Manual cosine = đi hỏi từng người trong phòng; `$vectorSearch` = hỏi đúng vài người gần nhất nhờ "sơ đồ chỗ ngồi" (HNSW).**
- **Ngưỡng 0.7 = núm vặn độ khắt khe:** vặn cao "ít mà đúng", vặn thấp "nhiều mà rộng".

## 5.4. Code cần thuộc lòng

**(a) `$vectorSearch` + threshold (cách production):**
```javascript
col.aggregate([
  { $vectorSearch:{ index:"vector_index", path:"embedding",
      queryVector:q, numCandidates:50, limit:5 } },
  { $project:{ name:1, _id:0, score:{ $meta:"vectorSearchScore" } } },
  { $match:{ score:{ $gte:0.7 } } }
]).toArray();
```
**(b) Cosine thủ công trong pipeline (khi N nhỏ / được hỏi):**
```javascript
{ $addFields:{ score:{ $reduce:{
    input:{ $range:[0,{ $size:"$embedding" }] }, initialValue:0,
    in:{ $add:["$$value",{ $multiply:[
      { $arrayElemAt:["$embedding","$$this"] },
      { $arrayElemAt:[q,"$$this"] } ]}]} }}}}
```
**(c) Embed query cùng model + dispose:**
```javascript
const t = await model.embed([text]); const q = t.arraySync()[0]; t.dispose();
```

## 5.5. Câu hỏi phỏng vấn thường gặp + gợi ý trả lời

1. **"Nêu các bước perform vector search trong MongoDB."**
   → define → connect → access db/collection → embed query (cùng model) → tính similarity → log → close.

2. **"Có mấy cách tính vector search, khác nhau sao?"** *(câu cốt lõi của bài)*
   → (A) tự tính cosine trong aggregation: exact, O(N), không index, chỉ N nhỏ. (B) `$vectorSearch`: ANN + HNSW, ~O(log N), scale. Production chọn B.

3. **"Query cosine thủ công của tôi chậm dần khi data lớn, vì sao?"** *(câu bẫy)*
   → Đó là brute-force O(N·d): tính similarity cho mọi document, không dùng index. Chuyển sang `$vectorSearch` (ANN) hoặc pre-filter + ENN.

4. **"`$vectorSearch` đặt ở đâu trong pipeline? Lọc ngưỡng ở đâu?"**
   → `$vectorSearch` là **stage đầu tiên**; lọc `score` bằng `$match` ở stage sau (score lấy qua `$meta`).

5. **"Ngưỡng 0.7 chọn thế nào?"** *(câu trade-off)*
   → Không cắm cứng. Đo phân phối score trên traffic thật, A/B test theo metric kinh doanh; cao→precision, thấp→recall. Cho user chỉnh nếu hợp.

6. **"USE normalized thì ảnh hưởng gì tới cách tính?"**
   → ‖v‖≈1 nên cosine ≈ dot product → có thể bỏ chia chuẩn cho nhanh. Nhưng nếu không chắc model normalize thì phải chia đủ.

7. **"Thiết kế query path chịu 10k QPS?"** *(câu staff)*
   → Model giữ ấm, cache query embedding, reuse client, `$vectorSearch` (không brute-force), pre-filter, fallback keyword, monitor p99 + 0-result rate.

## 5.6. One-liner đắt giá
- *"Tính cosine trong aggregation là đi hỏi từng người trong phòng; `$vectorSearch` là hỏi đúng vài người gần nhất nhờ sơ đồ chỗ ngồi."*
- *"Brute-force exact 100% nhưng O(N) — đẹp trên tutorial, chết trên production."*
- *"`$vectorSearch` luôn đứng đầu pipeline; lọc điểm số là chuyện của stage sau."*
- *"Ngưỡng 0.7 không phải hằng số vũ trụ — nó là núm precision–recall bạn phải đo và vặn."*
- *"USE normalized nên cosine ≈ dot product — biết điều này để tối ưu, nhưng đừng đoán bừa model có normalize hay không."*
- *"Latency query = embed + search; giữ model ấm và cache query là cách rẻ nhất để cắt cả hai."*

---

### 📌 Ghi chú cập nhật (giữa 2026)
- `$vectorSearch` là stage đầu pipeline; field cốt lõi: `index`, `path`, `queryVector`, `numCandidates`, `limit` (+ `filter`, `exact` cho ENN). Score qua `$meta:"vectorSearchScore"`.
- Cách tính cosine thủ công trong aggregation là **brute-force O(N)** — dùng cho học/N nhỏ; production dùng ANN index. Với N nhỏ hoặc cần exact, cân nhắc `exact:true` (ENN) thay vì tự viết `$reduce`.
- USE ra 512 chiều, xấp xỉ normalized (cosine ≈ dot product). Query phải cùng model với data.
- Kiểm tra tài liệu chính thức (mongodb.com/docs/atlas/atlas-vector-search) trước khi lên production.
