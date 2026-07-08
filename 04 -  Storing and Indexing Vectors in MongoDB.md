# Storing & Indexing Vectors trong MongoDB (TensorFlow.js + USE)
### Giáo trình từ Basic → Staff Engineer level (Node.js)

> **Nguồn:** Bài giảng *"Storing and Indexing Vectors in MongoDB"* — (1) các **ứng dụng** của vector search theo ngành, và (2) code **Node.js** dùng **TensorFlow.js** + **Universal Sentence Encoder (USE)** + **MongoClient** để sinh và lưu embedding. Chỗ đào sâu ngoài bài gốc đánh dấu 🧩 **[Ngoài bài gốc]**.
> Khoá học này nhắm tới người có kinh nghiệm **Node.js**, nên giáo trình dùng JavaScript/Node (có ghi chú bản Python khi cần). Nối tiếp 3 bài trước (Vector Search tổng quan, MongoDB fundamentals, Vector Search trên Atlas).
>
> ⚠️ **Lưu ý bài gốc:** Tiêu đề là *"Storing **and Indexing**"* nhưng code trong video chỉ dừng ở **lưu (store)** embedding — chưa tạo index, chưa query. Giáo trình bổ sung đủ cả 3 mảnh (store → index → search) để bạn có bức tranh hoàn chỉnh.

---

# Phần 0 — 🗺️ Bản đồ bài học (Overview)

Bài này dạy **cách sinh vector embedding từ dữ liệu và lưu chúng vào MongoDB**, cùng bức tranh **ứng dụng thực tế** của vector search. Cụ thể: dùng thư viện **TensorFlow.js** với model **Universal Sentence Encoder** để biến mô tả sản phẩm thành vector 512 chiều, rồi ghép vector đó vào document sản phẩm và `insertMany` vào collection. Đây là **Bước 1–2** ("prepare data model" + "generate embeddings") trong quy trình 5 bước đã học, nhưng lần này làm bằng model **chạy local/miễn phí** (USE) thay vì API trả phí.

**Sau khi học xong, bạn sẽ làm được:**
- Kể đúng các ứng dụng vector search (recommendation, e-commerce search, content retrieval, image/video, chatbot) và *tại sao* mỗi cái cần vector.
- Viết code Node.js: load USE → sinh embedding → ghép vào document → lưu MongoDB (chạy được).
- Tránh 3 cái bẫy đặc thù của TensorFlow.js (tensor không lưu thẳng được, memory leak, batch).
- Nối phần "store" sang "index + query" để hoàn chỉnh pipeline.
- Ở tầm staff: thiết kế pipeline embedding ở quy mô lớn, chọn model, và kiến trúc recommendation system.

**Mạch kiến thức basic → staff:**
- 🟢 **Basic:** "store vector" nghĩa là gì → ứng dụng thực tế → embedding là một field → ví dụ lưu tối giản.
- 🟡 **Intermediate:** pipeline TensorFlow.js + USE + MongoClient đầy đủ + tạo index + query + lỗi thường gặp.
- 🔴 **Advanced:** BSON lưu mảng thế nào, USE normalized → cosine vs dot, tensor memory (`tidy`/`dispose`), batch, Big-O, edge case.
- 🟣 **Staff:** embedding ở quy mô lớn (offline pipeline), chọn model, re-embed, kiến trúc recommendation, cost, system design.
- 🎯 **Interview cheatsheet.**

---

# Phần 1 — 🟢 BASIC (Nền tảng)

## 1.1. "Store & index vectors" nghĩa là gì?

Ở bài trước bạn học *khái niệm* vector search. Bài này trả lời câu hỏi thực tế: **vector đó nằm ở đâu, lưu ra sao?** Câu trả lời của MongoDB đơn giản đến bất ngờ: **vector chỉ là một field kiểu mảng số, nằm ngay trong document** cùng với `name`, `price`... Không có bảng riêng, không có kho vector tách biệt.

```json
{
  "name": "T-shirt",
  "price": 19.99,
  "category": "Tops",
  "embedding": [0.031, -0.088, 0.045, /* ...512 số... */]   // ← vector là một field
}
```

"**Index**" = xây cấu trúc để tìm nhanh trên field `embedding` đó (đã học ở bài Atlas). "**Store**" = ghi document (kèm field embedding) vào collection. Bài này tập trung mảnh **store**.

## 1.2. Ứng dụng thực tế (phần "tại sao" của bài giảng)

Vector search không phải đồ chơi học thuật — nó là xương sống của nhiều sản phẩm bạn dùng hằng ngày:

| Ứng dụng | Vector giúp gì | Ví dụ |
|---|---|---|
| **Media recommendation** | Biểu diễn sở thích user + đặc trưng nội dung thành vector → gợi ý phim/nhạc gần "gu" | Netflix, Spotify gợi ý |
| **E-commerce product search** | Tìm sản phẩm theo mô tả/ảnh/review, không cần trùng từ khoá | "áo nhẹ mặc hằng ngày" → ra đúng |
| **Content search & retrieval** | Tìm tài liệu/bài viết theo ý nghĩa | Nền tảng giáo dục, research DB, knowledge base |
| **Image & video search** | Tìm ảnh/video giống nhau dù thiếu keyword | Kho ảnh, content moderation |
| **Chatbot & virtual assistant** | Biểu diễn câu hỏi & câu trả lời thành vector → hiểu ý, trả lời hợp | RAG cho trợ lý ảo |

Điểm chung: dữ liệu **unstructured** (text tự do, ảnh, hành vi) mà keyword search bó tay → vector search "hiểu ý".

## 1.3. Analogy

Lưu embedding vào document giống việc **dán một nhãn toạ độ vào mỗi món hàng trong kho**. Nhãn này (vector) ghi "vị trí ý nghĩa" của món hàng trên bản đồ. Sau này muốn tìm hàng giống nhau, ta chỉ so các nhãn toạ độ — không phải mở từng thùng đọc mô tả.

## 1.4. Ví dụ chạy tay: từ mô tả → vector → document

USE biến câu **"a basic cotton T-shirt for everyday wear"** thành một mảng 512 số, ví dụ `[-0.004, -0.089, 0.037, ...]`. Bạn không cần hiểu từng số nghĩa gì — model đã học để "áo cotton" và "áo thun basic" ra vector gần nhau. Việc của bạn: **gắn mảng đó vào document rồi lưu.**

## 1.5. Code "hello world" (Node.js — lưu embedding tối giản)

```javascript
// npm install mongodb
const { MongoClient } = require("mongodb");

async function main() {
  const client = new MongoClient("mongodb+srv://<user>:<pass>@<cluster>.mongodb.net/");
  await client.connect();
  const col = client.db("product_vector").collection("products");

  // Giả sử đã có embedding (512 số) — ở đây rút gọn còn 3 cho dễ nhìn
  await col.insertOne({
    name: "T-shirt",
    price: 19.99,
    description: "a basic cotton T-shirt for everyday wear",
    embedding: [0.031, -0.088, 0.045]   // thực tế là 512 số từ USE
  });

  console.log("Đã lưu document kèm embedding");
  await client.close();
}
main();
```

## 1.6. ✅ Self-check Basic
1. Trong MongoDB, vector embedding được lưu ở đâu — bảng riêng hay ngay trong document? Dưới dạng gì?
2. Kể 3 ứng dụng thực tế của vector search và điểm chung của chúng.
3. Vì sao ta không cần hiểu ý nghĩa từng con số trong vector 512 chiều?

---

# Phần 2 — 🟡 INTERMEDIATE (Vận dụng) — Pipeline TensorFlow.js đầy đủ

## 2.1. Bức tranh: TensorFlow.js + USE + MongoClient

**TensorFlow.js (tfjs)** là bản TensorFlow chạy bằng JavaScript (trên Node hoặc browser). **Universal Sentence Encoder (USE)** là một model **pre-trained** biến câu → vector **512 chiều**, chạy **local, miễn phí**, không cần API key. **MongoClient** là driver Node.js để nói chuyện với MongoDB. Ghép 3 cái này = pipeline sinh + lưu embedding hoàn toàn tự chủ.

Cài đặt:
```bash
npm install @tensorflow/tfjs-node @tensorflow-models/universal-sentence-encoder mongodb
```

> 🧩 `@tensorflow/tfjs-node` (bản Node, dùng CPU C++ nhanh) khác `@tensorflow/tfjs` (bản thuần JS, chậm hơn). Trong lab server nên dùng `tfjs-node`.

## 2.2. Các bước (bám đúng bài giảng)

1. Import module cần thiết (`tfjs-node`, `universal-sentence-encoder`, `MongoClient`).
2. Định nghĩa `productData` (mảng sản phẩm).
3. Set MongoDB URI + tên database (`product_vector`) + collection (`products`).
4. Định nghĩa hàm async `createVectorEmbeddings`: load USE → sinh embedding cho mô tả → ghép vào document → connect Mongo → `insertMany` → close.

## 2.3. Code đầy đủ — sinh & lưu embedding (bản hoàn chỉnh, chạy được)

```javascript
// createVectorEmbeddings.js
const tf   = require("@tensorflow/tfjs-node");
const use  = require("@tensorflow-models/universal-sentence-encoder");
const { MongoClient } = require("mongodb");

// (3) Cấu hình kết nối
const uri      = process.env.MONGO_URI;        // "mongodb+srv://..."
const dbName   = "product_vector";
const collName = "products";

// (2) Dữ liệu sản phẩm (ví dụ trong bài giảng: T-shirt)
const productData = [
  { id: 1, name: "T-shirt", price: 19.99,
    description: "a basic cotton T-shirt for everyday wear",
    category: "Tops", size: "M", color: "white", stock: 50 },
  { id: 2, name: "Hoodie", price: 39.99,
    description: "a warm fleece hoodie for cold weather",
    category: "Tops", size: "L", color: "black", stock: 30 },
  { id: 3, name: "Running Shoes", price: 89.99,
    description: "lightweight breathable sneakers for jogging",
    category: "Footwear", size: "42", color: "blue", stock: 20 },
];

// (4) Hàm sinh embedding và lưu
async function createVectorEmbeddings() {
  // Load model USE (lần đầu sẽ tải model ~ vài chục MB)
  const model = await use.load();

  // Lấy mảng mô tả, embed 1 lần (batch) -> tensor shape [n, 512]
  const descriptions = productData.map(p => p.description);
  const embeddingsTensor = await model.embed(descriptions);

  // 🧩 QUAN TRỌNG: KHÔNG lưu tensor thẳng vào Mongo.
  // Phải chuyển tensor -> mảng JS thường trước.
  const vectors = embeddingsTensor.arraySync();   // [[512 số], [512 số], ...]

  // Ghép embedding vào từng document
  const docs = productData.map((p, i) => ({ ...p, embedding: vectors[i] }));

  // Kết nối và insert
  const client = new MongoClient(uri);
  try {
    await client.connect();
    const col = client.db(dbName).collection(collName);
    const res = await col.insertMany(docs);
    console.log(`Đã lưu ${res.insertedCount} document kèm embedding 512-dim`);
  } finally {
    await client.close();
    embeddingsTensor.dispose();   // 🧩 giải phóng bộ nhớ tensor (xem Phần 3)
  }
}

createVectorEmbeddings().catch(console.error);
```

**Hai chi tiết bài giảng lướt qua nhưng bạn PHẢI biết:**
- `model.embed()` trả về một **tensor**, không phải mảng JS. Nhét tensor thẳng vào Mongo sẽ lưu ra một object rác. → Luôn `.arraySync()` (đồng bộ) hoặc `await .array()` (bất đồng bộ) để lấy mảng số thật.
- **Embed theo batch** (đưa cả mảng `descriptions` vào một lần) nhanh hơn nhiều so với gọi `embed()` trong vòng lặp từng câu.

## 2.4. Nối tiếp: tạo index & query (mảnh bài gốc bỏ trống) 🧩

Lưu xong mới chỉ có data. Muốn **search** thì cần index + query (như bài Atlas), lưu ý **`numDimensions: 512`** vì USE ra 512 chiều:

```javascript
// Tạo vector search index (chạy 1 lần)
await col.createSearchIndex({
  name: "vector_index",
  type: "vectorSearch",
  definition: {
    fields: [
      { type: "vector", path: "embedding", numDimensions: 512, similarity: "cosine" },
      { type: "filter", path: "category" }
    ]
  }
});

// Query: tìm sản phẩm gần "warm clothing for winter"
const qTensor = await model.embed(["warm clothing for winter"]);
const qVec = qTensor.arraySync()[0];
qTensor.dispose();

const results = await col.aggregate([
  { $vectorSearch: {
      index: "vector_index", path: "embedding",
      queryVector: qVec, numCandidates: 50, limit: 2,
      filter: { category: { $eq: "Tops" } }
  }},
  { $project: { name: 1, _id: 0, score: { $meta: "vectorSearchScore" } } }
]).toArray();
console.log(results);   // Hoodie nổi lên đầu (ấm, mùa lạnh)
```

## 2.5. Ứng dụng ↔ kỹ thuật (map cho dễ nhớ)

- **Recommendation:** embedding user (từ lịch sử) + embedding item → tìm item gần vector user.
- **E-commerce search:** embedding query của khách → `$vectorSearch` trên embedding mô tả sản phẩm + `filter` giá/kho.
- **Chatbot/RAG:** embedding câu hỏi → tìm đoạn tài liệu gần nhất → nhét vào prompt LLM.

## 2.6. ⚠️ Ba lỗi thường gặp
1. **Lưu tensor thay vì mảng.** Quên `.arraySync()` → document chứa object tensor vô dụng. → Luôn chuyển sang mảng JS.
2. **Dimension không khớp.** USE = 512, nhưng khai `numDimensions: 1536` (thói quen từ OpenAI) → index sai. → Khớp đúng model: USE→512, OpenAI 3-small→1536.
3. **Embed trong vòng lặp từng câu.** Chậm và tốn bộ nhớ. → Batch: đưa cả mảng vào `model.embed(array)` một lần.

## 2.7. ✅ Self-check Intermediate
1. Vì sao phải gọi `.arraySync()` trước khi lưu kết quả `model.embed()` vào MongoDB?
2. USE ra vector bao nhiêu chiều? `numDimensions` trong index phải đặt bằng bao nhiêu?
3. Embed theo batch khác embed từng câu trong vòng lặp ở điểm nào?

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu)

## 3.1. MongoDB lưu mảng vector thế nào?

Vector là một **BSON array of doubles**. Mỗi số `float32` của model được lưu thành `double` (8 byte) trong BSON → **1 vector 512 chiều ≈ 4KB trên đĩa** (chưa nén). Cần nhớ: điều này ăn vào giới hạn **16MB/document** — thường không sao với 1 vector, nhưng nếu bạn nhét *nhiều* vector lớn vào một document thì phải tính.

## 3.2. USE embeddings đã normalized → hệ quả về metric 🧩

USE trả về vector **xấp xỉ normalized** (độ dài ≈ 1). Hệ quả quan trọng:
- Với vector đã normalize, **dot product = cosine similarity** (về mặt xếp hạng). Nên chọn `cosine` là an toàn; `dotProduct` cũng cho kết quả tương đương và nhanh hơn chút.
- Đây là lý do bạn *có thể* dùng inner product làm ma trận tương đồng trực tiếp với USE (như demo TF Hub làm). Với model **chưa** normalize, dùng dot product mà không normalize = kết quả sai âm thầm.

## 3.3. Tensor memory — cái bẫy chết người của TensorFlow.js 🧩

tfjs quản lý tensor trên bộ nhớ **ngoài** heap của JS (WebGL/C++), **garbage collector của JS không dọn được**. Không giải phóng → **memory leak**, sập app khi xử lý nhiều data.

```javascript
// XẤU: rò rỉ bộ nhớ khi lặp nhiều
for (const batch of batches) {
  const t = await model.embed(batch);   // tensor không được dispose
  save(t.arraySync());
}

// TỐT: tự dọn bằng tf.tidy hoặc dispose thủ công
for (const batch of batches) {
  const t = await model.embed(batch);
  const arr = t.arraySync();
  t.dispose();                           // giải phóng ngay
  save(arr);
}
// tf.tidy() tự dispose mọi tensor tạo bên trong (nhưng không dùng được với async)
```

Ở scale (embed hàng triệu mô tả), quên `dispose` là nguyên nhân #1 khiến job embedding crash giữa chừng.

## 3.4. Storing vs Indexing — hai chi phí khác nhau
- **Store (insert):** O(1) amortized mỗi document. Nhưng mỗi index (kể cả vector index) làm insert chậm hơn vì phải cập nhật index.
- **Index build (HNSW):** ~O(N·log N), tốn RAM giữ graph. Đây là chi phí một lần (và mỗi lần rebuild).
- **Best practice khi bulk load:** với dataset lớn, cân nhắc **insert data trước rồi build index sau** để tránh vừa ghi vừa cập nhật graph liên tục (đặc biệt đúng với Cassandra ở bài sau; MongoDB Atlas build index bất đồng bộ nên ít nhạy hơn).

## 3.5. Batch & throughput
- Embedding là bước **CPU/GPU-bound** thường **chậm hơn** cả insert Mongo. Batch lớn (ví dụ 32–128 câu/lần) tận dụng vectorization của tfjs → throughput cao hơn nhiều so với từng câu.
- Insert Mongo cũng nên batch bằng `insertMany` (không `insertOne` trong vòng lặp) — giảm round-trip mạng.

## 3.6. ⚠️ Edge case
- **Mô tả rỗng / null:** `model.embed("")` vẫn ra vector nhưng vô nghĩa → validate trước.
- **Ngôn ngữ:** USE lite chủ yếu tiếng Anh; mô tả tiếng Việt cho embedding kém → cần multilingual model (USE-multilingual, hoặc model khác).
- **Document > 16MB:** nhồi quá nhiều vector/field → fail. Tách document.
- **Đổi model sau này:** vector USE (512) và vector model mới (khác chiều) không so được → phải re-embed toàn bộ + đổi index.

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống & lãnh đạo kỹ thuật)

## 4.1. Embedding ở quy mô lớn: đừng embed trong request

Bài giảng embed ngay trong script — ổn cho demo, **sai ở production**. Ở tầm staff:
- **Tách embedding thành offline/async pipeline.** Embed hàng triệu mô tả là job nặng, không nên nằm trong luồng request của user. Dùng queue (Kafka/SQS) + worker embed theo batch, ghi kết quả vào Mongo.
- **Chỉ re-embed cái thay đổi.** Lưu hash của text; text không đổi thì không embed lại → tiết kiệm compute khổng lồ.
- **Embedding cho query thì realtime, embedding cho data thì offline.** Đây là ranh giới quan trọng.

## 4.2. Chọn embedding model: USE có còn hợp không? 🧩

USE (2018) tiện vì local + free + 512 chiều nhẹ, nhưng **đã cũ** — chất lượng semantic thua các model hiện đại. Bảng cân nhắc:

| Model | Chiều | Ưu | Nhược |
|---|---|---|---|
| **USE (tfjs)** | 512 | Local, free, nhẹ, không cần API | Cũ, chủ yếu tiếng Anh, chất lượng vừa |
| **sentence-transformers** (vd `all-MiniLM`, `bge`) | 384–1024 | Local/free, nhiều lựa chọn, multilingual | Cần tự host, quản GPU |
| **OpenAI 3-small/large** | 1536/3072 | Chất lượng cao, tiện API | Trả phí, gửi data ra ngoài |
| **Voyage** (native Atlas) | tuỳ | Tối ưu retrieval, reranker trong Atlas | Trả phí |

Quyết định staff: dữ liệu nhạy cảm / kiểm soát chi phí → self-host (sentence-transformers). Cần chất lượng cao nhanh → OpenAI/Voyage. **Đổi model = re-embed toàn bộ + đổi `numDimensions`** → chọn kỹ từ đầu.

## 4.3. Kiến trúc một recommendation system (ứng dụng #1 của bài)
- **Item embeddings:** offline job embed đặc trưng sản phẩm/nội dung → lưu Mongo + vector index.
- **User embeddings:** tổng hợp từ lịch sử tương tác (trung bình vector các item đã thích, hoặc model chuyên biệt) → cập nhật định kỳ.
- **Serving:** khi user vào, lấy user vector → `$vectorSearch` tìm item gần nhất, `filter` (còn hàng, chưa xem) → trả gợi ý.
- **Trade-off:** realtime user vector (chính xác, tốn compute) vs precomputed (rẻ, hơi cũ). Thường precompute + cache.

## 4.4. Chi phí, latency, reliability, monitoring
- **Cost:** compute embedding (thường là khoản lớn nhất, nhất là API) + RAM giữ index. Cắt bằng: chỉ embed cái đổi, batch, quantization, cache.
- **Latency:** embedding query realtime (~10–50ms với USE local) + `$vectorSearch` (~10–50ms). USE local **không có network latency** như API — một lợi thế thật.
- **Failure modes:** job embedding leak memory (quên dispose) → crash; model tải fail → cần retry/fallback; đổi model → index cũ hỏng.
- **Monitoring:** throughput embedding (docs/giây), memory tfjs (số tensor sống — `tf.memory()`), tỉ lệ embed fail, recall offline, độ tươi của item/user embeddings.

## 4.5. Ảnh hưởng tổ chức
- **Giải thích cho non-technical:** *"Mỗi sản phẩm được gắn một 'dấu vân tay ý nghĩa'. Nhờ đó hệ thống gợi ý đồ tương tự và tìm theo mô tả mơ hồ — đúng thứ giữ khách ở lại lâu hơn và mua nhiều hơn."* Gắn với **conversion / engagement**, không nói "tensor 512 chiều".
- **Chi phí ẩn phải nêu:** ai chạy job embedding, chạy khi nào, chi phí compute, kế hoạch re-embed khi đổi model. Quyết định **self-host model vs API** là quyết định về ngân sách + bảo mật dữ liệu + headcount — cần staff cân.

## 4.6. 📐 Câu hỏi system design mẫu + hướng trả lời staff

> **"Thiết kế e-commerce product search + 'similar products' cho 10 triệu SKU, mô tả + ảnh, cập nhật hàng ngày."**

**Khung staff:**
1. **Clarify:** search theo text hay ảnh hay cả hai? bao nhiêu sản phẩm đổi/ngày? cần filter (giá/kho/brand)? latency mục tiêu?
2. **Embedding pipeline (offline):** job hàng đêm embed **chỉ sản phẩm mới/đổi** (so hash). Text → text embedding, ảnh → image embedding (CLIP). Ghi vector vào document Mongo. Dùng queue + worker batch, nhớ `dispose` tensor.
3. **Store + index:** vector nằm trong document sản phẩm; index `numDimensions` khớp model, khai `price/brand/inStock` là `filter`.
4. **Serving:** query text/ảnh → embed realtime (cùng model) → `$vectorSearch` + pre-filter → trả. "Similar products" = dùng chính embedding sản phẩm đang xem làm query.
5. **Scale + trade-off:** 10M × 4KB ≈ 40GB vector → quantization nếu cần; precompute "similar" cho top sản phẩm để cache; chọn recall ~97%. Nói rõ: *"tôi embed offline chỉ cái thay đổi để cắt chi phí, giữ vector cạnh data để filter giá/kho trong một query, và cache similar cho long-tail traffic."*

Điểm ăn tiền: tách **embed offline (data) vs realtime (query)**, chỉ re-embed cái đổi, và tận dụng vector-cạnh-data của Mongo.

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN (Interview Cheatsheet)

## 5.1. Keywords bắt buộc nhớ

| Keyword | Định nghĩa 1 dòng |
|---|---|
| **TensorFlow.js (tfjs)** | Bản TensorFlow chạy bằng JavaScript (Node/browser). |
| **`tfjs-node`** | Bản Node dùng backend C++, nhanh hơn tfjs thuần JS. |
| **Universal Sentence Encoder (USE)** | Model pre-trained biến câu → vector **512 chiều**, local & free. |
| **`model.embed(texts)`** | Trả về **tensor** [n, 512], KHÔNG phải mảng JS. |
| **`.arraySync()` / `.array()`** | Chuyển tensor → mảng JS để lưu vào Mongo. |
| **`.dispose()` / `tf.tidy()`** | Giải phóng bộ nhớ tensor (tránh memory leak). |
| **`insertMany`** | Chèn nhiều document một lần (batch, ít round-trip). |
| **Embedding field** | Vector lưu như một BSON array trong document. |
| **numDimensions** | Số chiều index; với USE = **512**. |
| **normalized embedding** | Vector độ dài ≈1 → dot product = cosine. |
| **Offline embedding pipeline** | Sinh embedding cho data theo batch, ngoài luồng request. |
| **Recommendation system** | Ứng dụng #1: gợi ý item gần vector sở thích user. |

## 5.2. Core concepts (nếu chỉ nhớ mấy điều)
1. Vector lưu **ngay trong document** như một field mảng số — không cần kho riêng.
2. Ứng dụng: recommendation, e-commerce search, content retrieval, image/video, chatbot — đều xử lý **unstructured data**.
3. Pipeline Node: load USE → `embed(descriptions)` → **`.arraySync()`** → ghép vào doc → `insertMany`.
4. `model.embed()` trả **tensor**; phải chuyển sang mảng JS trước khi lưu.
5. USE ra **512 chiều** → `numDimensions: 512`; đã normalized nên cosine ≈ dot product.
6. **`.dispose()`/`tf.tidy()`** để tránh memory leak — cái bẫy lớn nhất của tfjs ở scale.
7. **Batch** cả embed lẫn insert; đừng làm từng cái trong vòng lặp.
8. Ở production: **embed data offline, chỉ re-embed cái đổi**; embed query realtime.
9. Đổi embedding model = re-embed toàn bộ + đổi `numDimensions` → chọn kỹ.
10. Store rẻ, **index (HNSW) mới là chi phí RAM/thời gian** — bulk load nên cân nhắc index sau.

## 5.3. Mental models / analogy
- **"Dán nhãn toạ độ vào mỗi món hàng":** vector = dấu vân tay ý nghĩa gắn vào document.
- **Tensor như đồ mượn thư viện:** dùng xong phải trả (`dispose`), không thì kho (RAM) đầy.
- **Embed offline vs realtime = nấu sẵn (data) vs làm nóng khi khách gọi (query).**
- **Recommendation = tìm hàng xóm của vector sở thích bạn trên bản đồ nội dung.**

## 5.4. Code cần thuộc lòng

**(a) Sinh + lưu embedding (Node, rút gọn):**
```javascript
const model = await use.load();
const t = await model.embed(descriptions);   // tensor [n,512]
const vectors = t.arraySync();                // -> mảng JS
t.dispose();                                  // dọn bộ nhớ
const docs = productData.map((p,i) => ({ ...p, embedding: vectors[i] }));
await col.insertMany(docs);
```
**(b) Index USE (512 chiều):**
```javascript
await col.createSearchIndex({ name:"vector_index", type:"vectorSearch",
  definition:{ fields:[
    { type:"vector", path:"embedding", numDimensions:512, similarity:"cosine" }
  ]}});
```
**(c) Cosine bằng tay (hay bị bảo viết, kể cả JS):**
```javascript
const cos = (a,b) => {
  let dot=0, na=0, nb=0;
  for (let i=0;i<a.length;i++){ dot+=a[i]*b[i]; na+=a[i]**2; nb+=b[i]**2; }
  return dot / (Math.sqrt(na)*Math.sqrt(nb));
};
```

## 5.5. Câu hỏi phỏng vấn thường gặp + gợi ý trả lời

1. **"Vector search dùng vào việc gì trong thực tế?"**
   → Recommendation, e-commerce search, content retrieval, image/video search, chatbot/RAG. Điểm chung: dữ liệu unstructured, tìm theo ý nghĩa.

2. **"`model.embed()` trả về gì, lưu vào Mongo thế nào?"** *(câu bẫy tfjs)*
   → Trả về **tensor**, không phải mảng. Phải `.arraySync()`/`await .array()` để lấy mảng số rồi mới ghép vào document.

3. **"tfjs của bạn xử lý 1 triệu mô tả thì crash, vì sao?"** *(câu bẫy memory)*
   → Không `dispose()` tensor → memory leak (tensor nằm ngoài GC của JS). Sửa: `dispose()` sau mỗi batch hoặc `tf.tidy()`.

4. **"USE ra bao nhiêu chiều, và điều đó ảnh hưởng gì?"**
   → 512 chiều → `numDimensions: 512`. USE normalized nên cosine ≈ dot product.

5. **"Embedding nên chạy ở đâu — trong request hay offline?"** *(câu staff)*
   → Data: offline batch pipeline, chỉ re-embed cái đổi. Query: realtime. Không embed cả catalog trong luồng request.

6. **"USE cũ rồi, khi nào vẫn nên dùng, khi nào nên đổi?"**
   → Dùng khi cần local/free/nhẹ, tiếng Anh, chất lượng vừa đủ. Đổi (sentence-transformers/OpenAI/Voyage) khi cần chất lượng cao/multilingual — nhớ đổi model = re-embed toàn bộ.

7. **"Thiết kế recommendation system với MongoDB?"**
   → Item embeddings (offline) + user embeddings (tổng hợp lịch sử) → `$vectorSearch` tìm item gần user vector + filter. Precompute + cache cho scale.

## 5.6. One-liner đắt giá
- *"Vector không cần kho riêng — trong MongoDB nó chỉ là một field cạnh giá và tồn kho."*
- *"`model.embed()` cho bạn tensor, không phải mảng — quên `.arraySync()` là lưu rác."*
- *"Trong TensorFlow.js, tensor không tự dọn — quên `dispose` là hẹn giờ cho OOM."*
- *"Embed data thì nấu sẵn offline, embed query thì làm nóng khi khách gọi."*
- *"Đổi embedding model là re-embed cả kho — quyết định một lần, trả giá toàn tập."*
- *"USE local thắng API ở một điểm thật: không có network latency và không gửi data ra ngoài."*

---

### 📌 Ghi chú cập nhật (giữa 2026)
- **USE** vẫn xuất **512 chiều** và **xấp xỉ normalized**; `@tensorflow-models/universal-sentence-encoder` là bản tfjs của USE lite (Transformer, vocab 8k). Model khá cũ (2018) — tốt để học, nhưng cân nhắc sentence-transformers / OpenAI `text-embedding-3-*` / Voyage cho chất lượng cao hơn hoặc multilingual.
- Với MongoDB Atlas, index vector cho USE dùng `numDimensions: 512`. `insertMany` + batch embedding là chuẩn cho throughput.
- Nhớ quản lý bộ nhớ tensor (`dispose`/`tidy`) — kiểm tra `tf.memory()` khi xử lý dataset lớn.
- Kiểm tra tài liệu chính thức (tfjs-models USE README, mongodb.com/docs) trước khi lên production.
