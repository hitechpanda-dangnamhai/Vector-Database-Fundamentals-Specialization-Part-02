# Performing Vector Search trong Cassandra — Pipeline Product Review
### Giáo trình từ Basic → Staff Engineer level (Node.js + Cassandra)

> **Nguồn:** Bài giảng *"Performing Vector Search in Cassandra"* — pipeline 8 bước (Node.js) xây hệ **review search**: setup dependencies → connect → create table `food_reviews` → preprocess text → generate review vector (USE) → insert reviews → loop → store with vectors. Chỗ đào sâu ngoài bài gốc đánh dấu 🧩 **[Ngoài bài gốc]**.
> Nối tiếp bài *Vector Search in Cassandra*. Đây là bài **thực hành lab** (map với lab "product review search with Cassandra vector DB").
>
> ⚠️ **BA ĐIỂM CẦN LƯU Ý (bài gốc chưa chuẩn):**
> 1. **Preprocessing phản tác dụng với USE.** Video xoá stopwords/dấu câu/tách từ trước khi embed. Với model **sentence transformer như USE**, việc này thường **làm GIẢM chất lượng** embedding (Phần 4). Video có nói "optional" — thực ra nó không chỉ optional mà thường **nên bỏ**.
> 2. **Method name:** Video nói *"model's **encode** method"*. Method đúng của tfjs USE là **`.embed()`**, không phải `.encode()`.
> 3. **Tiêu đề vs nội dung:** Tên bài là "performing vector search" nhưng code chủ yếu là **lưu** (ingest). Giáo trình bổ sung phần **query `ANN OF`** để hoàn chỉnh.

---

# Phần 0 — 🗺️ Bản đồ bài học (Overview)

Bài này dựng một **pipeline hoàn chỉnh bằng Node.js** để đưa review (đánh giá sản phẩm/nhà hàng) vào Cassandra dưới dạng vector, phục vụ **review similarity search**: cho một review/câu hỏi, tìm các review gần nhất về ý nghĩa. Quy trình: kết nối Cassandra → tạo bảng có cột `vector` → (tuỳ chọn) làm sạch text → sinh embedding bằng **Universal Sentence Encoder** → INSERT từng review kèm vector. Đây là **phần "load data"** của bài Cassandra vector trước, nhưng làm đầy đủ end-to-end với xử lý lỗi và vòng lặp.

**Sau khi học xong, bạn sẽ làm được:**
- Viết pipeline Node.js: connect → create table → embed → insert (chạy được).
- Hiểu **khi nào preprocessing giúp, khi nào hại** (điểm mấu chốt của bài).
- Xử lý lỗi khi embed fail, và hiểu vì sao insert từng cái trong loop là chưa tối ưu.
- Nối phần lưu sang **query `ANN OF`** để thực sự "perform vector search".
- Ở tầm staff: thiết kế ingest pipeline review ở quy mô lớn, chọn preprocessing, và trả lời phỏng vấn.

**Mạch kiến thức basic → staff:**
- 🟢 **Basic:** review search là gì → 8 bước → ví dụ tối giản.
- 🟡 **Intermediate:** code 8 bước đầy đủ (connect/table/embed/insert/loop) + query + lỗi thường gặp.
- 🔴 **Advanced:** preprocessing với transformer (vì sao hại), `.embed()` API, batch vs loop, error handling, idempotency, edge case.
- 🟣 **Staff:** ingest pipeline review ở scale, chọn preprocessing/model, cost, system design.
- 🎯 **Interview cheatsheet.**

---

# Phần 1 — 🟢 BASIC (Nền tảng)

## 1.1. Vấn đề

Bạn có hàng triệu review nhà hàng/sản phẩm. Bạn muốn: "tìm các review **tương tự** review này", hoặc "review nào nói về *đồ ăn giao trễ*" — kể cả khi review không dùng đúng từ đó. Keyword search bó tay với diễn đạt đa dạng. Vector search giải quyết: biến mỗi review thành vector, tìm review gần nhau về **ý nghĩa**.

Nhưng trước khi *search*, bạn phải **đưa review vào Cassandra dưới dạng vector** — và đó là 90% nội dung bài này (ingest pipeline).

## 1.2. Tám bước pipeline (khung xương)

```
1. Setup dependencies      cassandra-driver, tfjs-node, USE, stopwords
2. Connect to Cassandra    new cassandra.Client(...)
3. Create table            food_reviews (... review_vector vector)
4. Preprocess text         (tuỳ chọn — xem cảnh báo Phần 4)
5. Generate review vector  USE embed -> vector
6. Insert reviews          prepared statement
7. Loop through reviews    embed + insert từng review
8. Store with vectors      hàm chính: connect -> ensure table -> loop -> close
```

## 1.3. Thuật ngữ
> - **`cassandra-driver`:** thư viện Node.js để nói chuyện với Cassandra.
> - **Universal Sentence Encoder (USE):** model biến câu → vector 512 chiều (local, free).
> - **Prepared statement:** câu CQL biên dịch trước, tái dùng nhiều lần với giá trị khác nhau (nhanh + an toàn injection).
> - **Preprocessing:** làm sạch text (lowercase, bỏ dấu câu, bỏ stopwords, tách từ) — vốn là kỹ thuật của mô hình cũ (bag-of-words/TF-IDF).
> - **Stopwords:** từ phổ biến ít nghĩa ("the", "is", "and").

## 1.4. Ví dụ chạy tay: một review đi qua pipeline

Review: *"The food was amazing but the delivery was very slow."*
1. (Tuỳ chọn) preprocess → *"food amazing delivery slow"* (đã bỏ stopwords).
2. Embed → vector 512 số.
3. INSERT vào `food_reviews` kèm `review_vector`.

🧩 Nhưng chú ý: bước 1 vừa **vứt mất** "but... very slow" — sắc thái tương phản mà USE vốn hiểu được. Đây là mầm mống của vấn đề ở Phần 4.

## 1.5. Code "hello world" (khung pipeline rút gọn)

```javascript
const cassandra = require("cassandra-driver");
const use = require("@tensorflow-models/universal-sentence-encoder");
require("@tensorflow/tfjs-node");

const client = new cassandra.Client({
  contactPoints: ["127.0.0.1"],
  localDataCenter: "datacenter1",
  keyspace: "reviews_ks",
});

async function run() {
  const model = await use.load();
  const review = "The food was amazing but delivery was slow";
  const t = await model.embed([review]);   // .embed(), KHÔNG .encode()
  const vec = t.arraySync()[0];
  t.dispose();

  await client.execute(
    "INSERT INTO food_reviews (review_id, review_text, review_vector) VALUES (?,?,?)",
    [1, review, vec], { prepare: true }
  );
  await client.shutdown();
}
run();
```

## 1.6. ✅ Self-check Basic
1. Vì sao phần lớn công việc "perform vector search" thực ra nằm ở khâu **ingest** (đưa data vào)?
2. Method đúng để sinh embedding của tfjs USE là gì?
3. Prepared statement giúp gì so với ghép chuỗi CQL trực tiếp?

---

# Phần 2 — 🟡 INTERMEDIATE (Vận dụng) — Đầy đủ 8 bước

## Bước 1–2 — Dependencies & connect

```javascript
const cassandra = require("cassandra-driver");
const use = require("@tensorflow-models/universal-sentence-encoder");
require("@tensorflow/tfjs-node");
// const stopwords = require("stopwords").english;   // nếu vẫn muốn preprocess

const client = new cassandra.Client({
  contactPoints: [process.env.CASSANDRA_HOST || "127.0.0.1"],
  localDataCenter: "datacenter1",
  keyspace: "reviews_ks",
  // credentials nếu cần: authProvider: new cassandra.auth.PlainTextAuthProvider('user','pass')
});
```

## Bước 3 — Create table

```javascript
async function createTable() {
  await client.execute(`
    CREATE TABLE IF NOT EXISTS food_reviews (
      review_id     int PRIMARY KEY,
      user_id       int,
      restaurant_id int,
      review_text   text,
      review_vector VECTOR<FLOAT, 512>      -- USE = 512 chiều
    )`);
  // 🧩 Bài gốc quên: phải tạo SAI index thì mới search được (xem Bước 8b)
  await client.execute(`
    CREATE INDEX IF NOT EXISTS review_vector_idx
      ON food_reviews(review_vector) USING 'sai'`);
}
```

## Bước 4 — Preprocess text (⚠️ đọc kỹ Phần 4 trước khi dùng)

```javascript
// Bản trong bài giảng — CÓ THỂ GÂY HẠI với USE (xem 4.x). Đưa vào để hiểu, không khuyến nghị.
function preprocessText(text, stopwords) {
  return text.toLowerCase()
    .replace(/[^\w\s]/g, "")          // bỏ dấu câu
    .split(/\s+/)
    .filter(w => !stopwords.includes(w));   // bỏ stopwords -> mảng từ
}
```
> 🧩 Ngoài rủi ro chất lượng, còn một **bug tinh tế**: USE nhận **chuỗi câu**, không nhận *mảng từ*. Nếu preprocess trả mảng, phải `.join(" ")` lại thành câu trước khi `embed`.

## Bước 5 — Generate review vector

```javascript
async function generateReviewVector(review, model) {
  // Khuyến nghị: embed text GẦN NHƯ NGUYÊN BẢN (chỉ trim), không bỏ stopwords
  const text = (review.review_text || "").trim();
  if (!text) return null;                      // review rỗng -> bỏ
  try {
    const t = await model.embed([text]);        // .embed() nhận [string]
    const vec = t.arraySync()[0];               // -> mảng 512 số
    t.dispose();                                // 🧩 dọn tensor
    return vec;
  } catch (err) {
    console.error("Embed lỗi:", err.message);
    return null;
  }
}
```

## Bước 6–7 — Insert + loop

```javascript
async function storeReviews(reviews) {
  const model = await use.load();
  const insert = `INSERT INTO food_reviews
    (review_id, user_id, restaurant_id, review_text, review_vector)
    VALUES (?, ?, ?, ?, ?)`;

  for (const r of reviews) {
    const vec = await generateReviewVector(r, model);
    if (!vec) { console.warn(`Bỏ review ${r.review_id} (không tạo được vector)`); continue; }
    await client.execute(insert,
      [r.review_id, r.user_id, r.restaurant_id, r.review_text, vec],
      { prepare: true });
  }
}
```

## Bước 8 — Hàm chính (store with vectors)

```javascript
async function main() {
  try {
    await client.connect();
    await createTable();
    await storeReviews(SAMPLE_REVIEWS);
    console.log("Hoàn tất ingest");
  } catch (e) {
    console.error(e);
  } finally {
    await client.shutdown();     // luôn đóng kết nối
  }
}
main();
```

## Bước 8b — 🧩 THỰC SỰ "perform vector search" (bài gốc thiếu)

```javascript
async function searchSimilarReviews(queryText, k = 3) {
  const model = await use.load();
  const t = await model.embed([queryText]);
  const qVec = t.arraySync()[0]; t.dispose();

  const res = await client.execute(`
    SELECT review_text, similarity_cosine(review_vector, ?) AS score
    FROM food_reviews
    ORDER BY review_vector ANN OF ?
    LIMIT ?`, [qVec, qVec, k], { prepare: true });

  res.rows.forEach(r => console.log(`${r.score.toFixed(3)}  ${r.review_text}`));
}
// searchSimilarReviews("late delivery and cold food")
```

## 2.9. ⚠️ Ba lỗi thường gặp
1. **Quên tạo SAI index** (bài gốc chỉ tạo bảng) → không chạy được `ANN OF`. → Tạo index ở bước 3.
2. **Truyền mảng từ vào `embed`** thay vì chuỗi câu → embedding sai/hỏng. → `embed(["cả câu"])`.
3. **Không xử lý embed fail / vector null** → INSERT lỗi làm dừng cả loop. → Kiểm tra null, `continue`, log.

## 2.10. ✅ Self-check Intermediate
1. Bảng `food_reviews` thiếu gì để có thể search? Thêm bằng câu nào?
2. `generateReviewVector` nên trả gì khi review rỗng hoặc embed fail?
3. Viết câu truy vấn tìm 5 review gần nhất với một câu query.

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu)

## 3.1. `.embed()` API & USE nhận gì
tfjs USE: `model.embed(sentences)` với `sentences` là **mảng chuỗi**, trả tensor `[n, 512]`. Không có method `.encode()` cho model USE chuẩn (có một biến thể QnA dual-encoder với API khác — `embedQuery/embedResponses`). USE xử lý **cả câu**, dùng thứ tự từ + ngữ cảnh → **đừng phá vỡ câu** trước khi đưa vào.

## 3.2. Batch vs per-review loop 🧩

Bài giảng embed + insert **từng review** trong vòng lặp. Hai vấn đề ở scale:
- **Embed từng câu** bỏ phí khả năng vectorization của tfjs. Embed **theo batch** (`model.embed([r1, r2, ..., r64])`) nhanh hơn nhiều.
- **Insert từng cái** tốn round-trip. Dùng **batched/concurrent insert** (hoặc `cassandra-driver` với `Promise.all` có kiểm soát concurrency).

```javascript
// Batch embed rồi insert song song có giới hạn
const t = await model.embed(reviews.map(r => r.review_text.trim()));
const vecs = t.arraySync(); t.dispose();
// insert với concurrency giới hạn (tránh làm ngập cluster)
```
> 🧩 Cẩn thận: batch quá lớn → OOM (tensor lớn) hoặc quá tải coordinator. Cân concurrency.

## 3.3. Idempotency & retry
- `review_id` là partition key → INSERT lại cùng id = **upsert** (ghi đè). Tốt cho retry an toàn, nhưng nhớ: ghi đè cột vector nhiều lần → **tombstone** → ANN chậm (ràng buộc append-only đã học). Với review, nên **immutable** (review không sửa) là hợp tự nhiên.
- Embed fail nên retry có backoff; đừng để một review hỏng làm chết cả job.

## 3.4. Vì sao chọn `restaurant_id`/`review_id` làm khoá?
`review_id` PRIMARY KEY → mỗi review một partition (phân tán đều, không hot). Nếu muốn query "review theo nhà hàng" thì cần bảng khác `reviews_by_restaurant((restaurant_id), review_id)` — **query-first modeling** (bài Cassandra fundamentals). ANN thì cross-partition; thu hẹp bằng predicate nếu có.

## 3.5. ⚠️ Edge case
- **Review rỗng/chỉ dấu câu** → sau preprocess còn chuỗi rỗng → embed vô nghĩa. Validate.
- **Review đa ngôn ngữ** → USE lite chủ yếu tiếng Anh; review tiếng Việt embed kém → cần multilingual model.
- **Tensor không dispose trong loop dài** → memory leak (đã học). `dispose()` mỗi vòng.
- **Cột vector bị overwrite** (sửa review) → tombstone → ANN chậm. Ưu tiên immutable.

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống & lãnh đạo kỹ thuật)

## 4.1. 🎯 Điểm quan trọng nhất bài: Preprocessing với sentence transformer thường HẠI

Đây là insight phân biệt junior với staff, và là chỗ bài giảng dễ gây hiểu sai:

**Bối cảnh lịch sử:** lowercase + bỏ dấu câu + bỏ stopwords + stemming là pipeline chuẩn của mô hình **bag-of-words / TF-IDF** — nơi từ được đếm độc lập, thứ tự và từ chức năng ("but", "not", "very") gần như vô nghĩa. Bỏ chúng giảm nhiễu.

**Nhưng USE là sentence transformer** — nó học **ngữ cảnh + thứ tự từ**. Với nó:
- **Stopwords mang nghĩa:** *"the food was **not** good"* vs *"the food was good"* — bỏ "not" (stopword ở nhiều list) **đảo ngược** ý nghĩa. *"but... very slow"* mang sắc thái tương phản.
- **Dấu câu & cấu trúc** giúp model phân đoạn ý.
- **USE được train trên câu tự nhiên** → đưa vào chuỗi từ đã cắt xén = lệch phân phối train → embedding kém.

**Khuyến nghị staff:** với embedding hiện đại (USE, sentence-transformers, OpenAI...), **preprocess tối thiểu** — trim khoảng trắng, chuẩn hoá unicode, cắt độ dài quá mức. **Không** bỏ stopwords, **không** stemming. Bài giảng gọi bước này "optional" — chính xác hơn: với USE nó thường **nên bỏ**. (Preprocessing nặng vẫn hợp lý nếu bạn *đồng thời* chạy keyword/TF-IDF cho hybrid search.)

## 4.2. Ingest pipeline review ở quy mô lớn
- **Offline batch job**, không embed trong luồng request. Embed theo batch (32–128), insert với concurrency kiểm soát.
- **Chỉ embed cái mới:** lưu hash review; review immutable nên gần như chỉ append.
- **Backpressure:** đừng để job embed nhanh hơn Cassandra nuốt nổi → giới hạn concurrency, theo dõi pending compactions.
- **Dead-letter:** review embed fail → đẩy sang hàng đợi lỗi, không chặn cả job.

## 4.3. Chọn model & metric
- USE (512, local, free, tiếng Anh) tốt để học/demo. Review đa ngôn ngữ / cần chất lượng cao → sentence-transformers multilingual hoặc OpenAI/Voyage.
- Index cosine (không cần normalize). Nếu dùng dot_product phải normalize.

## 4.4. Cost, ops, monitoring
- **Cost:** compute embedding (lớn nhất nếu dùng API), storage RF×vector, compaction I/O.
- **Monitoring:** throughput ingest (reviews/s), embed fail rate, tensor memory (`tf.memory()`), pending compactions, tombstone trên cột vector, p99 ANN latency, recall offline.
- **Failure modes:** embed OOM (quên dispose/batch to); cột vector overwrite → chậm; USE tải fail → retry/fallback; đa ngôn ngữ → embedding kém âm thầm.

## 4.5. Ảnh hưởng tổ chức
- **Giải thích cho non-technical:** *"Ta 'đọc hiểu' từng review và gắn cho nó một dấu vân tay ý nghĩa, để tìm được review nói cùng điều dù dùng từ khác — giúp phát hiện xu hướng phàn nàn (giao trễ, đồ nguội) mà tìm-từ-khoá bỏ sót."*
- **Chi phí ẩn phải nêu:** quyết định preprocessing (dễ bị làm sai → giảm chất lượng âm thầm), chọn model, pipeline re-embed. Là staff, bạn phải **chặn cái sai "bỏ stopwords cho transformer"** ở review — vì nó không crash, chỉ làm kết quả tệ đi mà không ai biết.

## 4.6. 📐 Câu hỏi system design mẫu + hướng trả lời staff

> **"Thiết kế hệ 'review insights': ingest 100 triệu review, tìm review tương tự + phát hiện chủ đề phàn nàn, trên Cassandra."**

**Khung staff:**
1. **Clarify:** review immutable hay sửa được? đa ngôn ngữ? realtime hay batch? cần filter theo nhà hàng/thời gian?
2. **Ingest:** offline batch — **embed near-raw text** (KHÔNG bỏ stopwords), batch 64, dispose tensor, insert concurrency kiểm soát, dead-letter cho lỗi. Chỉ embed review mới (immutable → append-only, hợp Cassandra).
3. **Model:** đa ngôn ngữ → multilingual sentence-transformer; cột `VECTOR<FLOAT,N>` + SAI cosine.
4. **Query:** `ORDER BY review_vector ANN OF [qvec] LIMIT k`; "chủ đề phàn nàn" = embed các câu mẫu ("giao trễ", "đồ nguội") rồi ANN gom review gần.
5. **Trade-off & ops:** review immutable né được ràng buộc overwrite của Cassandra; chỉ ANN (không exact); giám sát tail latency + recall. Nói rõ: *"tôi cố tình KHÔNG bỏ stopwords vì với sentence embedding, 'not'/'but' đổi nghĩa; và tôi giữ review immutable để né tombstone làm chậm ANN."*

Điểm ăn tiền: **biết preprocessing hại transformer**, giữ **immutable/append-only** hợp Cassandra, và cú pháp `ANN OF` đúng.

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN (Interview Cheatsheet)

## 5.1. Keywords bắt buộc nhớ

| Keyword | Định nghĩa 1 dòng |
|---|---|
| **`cassandra-driver`** | Client Node.js cho Cassandra. |
| **`model.embed([text])`** | Sinh embedding USE (KHÔNG phải `.encode()`); nhận **chuỗi câu**. |
| **Prepared statement** | CQL biên dịch trước, tái dùng, chống injection. |
| **Preprocessing** | Làm sạch text; **hại cho sentence transformer** (bỏ stopwords đổi nghĩa). |
| **Stopwords** | Từ phổ biến; "not"/"but" nằm trong nhiều list → nguy hiểm khi bỏ. |
| **`VECTOR<FLOAT,512>` + SAI** | Cột vector + index để `ANN OF`. |
| **`ORDER BY col ANN OF [vec] LIMIT k`** | Cú pháp search đúng. |
| **`similarity_cosine`** | Hàm lấy điểm giống. |
| **Batch embed / concurrency insert** | Tối ưu ingest thay vì loop từng cái. |
| **Immutable / append-only** | Review không sửa → né tombstone, hợp Cassandra. |
| **dispose / tf.memory()** | Quản bộ nhớ tensor. |

## 5.2. Core concepts (nếu chỉ nhớ mấy điều)
1. Pipeline: connect → create table (**+ SAI index**) → embed → insert → (query `ANN OF`).
2. **Preprocessing nặng HẠI USE:** bỏ stopwords/dấu câu phá ngữ cảnh; "not"/"but" đổi nghĩa. → embed near-raw.
3. Method là **`.embed()`**, nhận **chuỗi câu**, không phải mảng từ, không phải `.encode()`.
4. Bài gốc quên **SAI index** — không có nó thì không `ANN OF` được.
5. **Batch embed + concurrency insert** thay vì loop từng review ở scale.
6. Xử lý **embed fail / vector null**: skip + log, đừng chết cả job.
7. Review nên **immutable/append-only** → né tombstone làm chậm ANN.
8. `dispose()` tensor mỗi vòng, tránh memory leak.
9. USE 512 chiều, tiếng Anh; đa ngôn ngữ → multilingual model.
10. Cú pháp đúng: `ORDER BY col ANN OF [vec] LIMIT k` (+ `similarity_cosine` cho điểm).

## 5.3. Mental models / analogy
- **Bỏ stopwords cho transformer = xé bớt chữ trong câu rồi bảo người ta hiểu ý — 'not good' thành 'good'.**
- **Ingest = dây chuyền: đọc review → dán vân tay ý nghĩa → xếp kho.**
- **Review immutable như bê tông đổ một lần — hợp với Cassandra (đừng đục lại).**
- **Batch embed = nướng cả khay bánh, không nướng từng cái.**

## 5.4. Code cần thuộc lòng
```javascript
// Embed đúng (near-raw, .embed, dispose)
const t = await model.embed([text.trim()]);
const vec = t.arraySync()[0]; t.dispose();

// Insert prepared
await client.execute(
  "INSERT INTO food_reviews (review_id, review_text, review_vector) VALUES (?,?,?)",
  [id, text, vec], { prepare: true });

// Search
await client.execute(
  `SELECT review_text, similarity_cosine(review_vector, ?) AS score
   FROM food_reviews ORDER BY review_vector ANN OF ? LIMIT ?`,
  [qVec, qVec, 5], { prepare: true });
```

## 5.5. Câu hỏi phỏng vấn thường gặp + gợi ý trả lời

1. **"Có nên bỏ stopwords trước khi embed bằng USE không?"** *(câu bẫy kinh điển)*
   → **Không.** USE là sentence transformer hiểu ngữ cảnh; bỏ "not"/"but" đổi nghĩa, và lệch phân phối train. Preprocess tối thiểu (trim/normalize). Bỏ stopwords chỉ hợp bag-of-words/TF-IDF.

2. **"Method nào của tfjs USE sinh embedding?"**
   → `model.embed([sentences])` → tensor [n,512]. Nhận chuỗi câu, không phải mảng từ. (`.encode()` không đúng cho USE chuẩn.)

3. **"Bảng đã tạo, `ANN OF` báo lỗi, vì sao?"**
   → Thiếu **SAI index** trên cột vector. `CREATE INDEX ... USING 'sai'`.

4. **"Loop embed+insert từng review có vấn đề gì ở scale?"** *(câu staff)*
   → Bỏ phí batching (embed) + nhiều round-trip (insert) + dễ memory leak. → Batch embed, concurrency insert có giới hạn, dispose tensor.

5. **"Xử lý review embed fail thế nào?"**
   → Trả null, skip + log/dead-letter, retry backoff; đừng để một review hỏng chặn cả job.

6. **"Vì sao review nên immutable trong Cassandra?"**
   → Overwrite cột vector → tombstone → ANN chậm (append-only). Review vốn immutable tự nhiên → hợp.

7. **"USE ổn cho review tiếng Việt không?"**
   → USE lite chủ yếu tiếng Anh → embedding tiếng Việt kém âm thầm. Dùng multilingual model.

## 5.6. One-liner đắt giá
- *"Bỏ stopwords cho sentence transformer là tự tay biến 'not good' thành 'good' — đừng."*
- *"USE ăn cả câu, không ăn mảnh từ; và method là `.embed()`, không phải `.encode()`."*
- *"Tạo bảng chưa đủ — không có SAI index thì `ANN OF` chỉ là câu lệnh lỗi."*
- *"Review là dữ liệu immutable trời cho — tận dụng để né tombstone của Cassandra."*
- *"Ở scale, embed theo khay và insert có kiểm soát; loop từng cái là công thức cho OOM và nghẽn."*
- *"Preprocessing sai không crash — nó chỉ lặng lẽ làm kết quả tệ đi, nên staff phải chặn từ review."*

---

### 📌 Ghi chú cập nhật (giữa 2026)
- **Đính chính bài gốc:** method là **`.embed()`** (không `.encode()`); preprocessing nặng (bỏ stopwords/dấu câu) thường **hại** embedding USE — nên embed near-raw; bảng cần **SAI index** mới `ANN OF` được.
- USE: 512 chiều, nhận chuỗi câu, chủ yếu tiếng Anh. Đa ngôn ngữ → multilingual sentence-transformer.
- Cassandra: `ORDER BY col ANN OF [vec] LIMIT k` + `similarity_cosine`; cột vector nên immutable/append-only (né tombstone). Node.js `cassandra-driver` bản mới hỗ trợ kiểu vector.
- Ở scale: batch embed + concurrency insert + dispose tensor + dead-letter cho lỗi.
- Kiểm tra tài liệu chính thức (tfjs-models USE, cassandra.apache.org/doc, docs.datastax.com) trước khi lên production.
