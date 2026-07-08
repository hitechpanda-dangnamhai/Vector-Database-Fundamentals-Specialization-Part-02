# Performing Vector Search trong Cassandra — Pipeline Product Review
> Chain gối đầu: đuôi node trước = đầu node sau. Ưu tiên độ phủ. Thuật ngữ giữ tiếng Anh, giải thích tiếng Việt. (Node.js + Cassandra 5.0, giữa 2026)

> ⚠️ BA ĐÍNH CHÍNH bài gốc: (1) **preprocessing (bỏ stopwords/dấu câu) thường HẠI** với USE — nên embed near-raw. (2) method đúng là **`.embed()`**, KHÔNG phải `.encode()`. (3) tiêu đề là "search" nhưng code chủ yếu là **ingest (lưu)** — thiếu phần query `ANN OF` và thiếu **SAI index**.

---

## CHAIN — Vấn đề review search
có hàng triệu review nhà hàng/sản phẩm, muốn "tìm review **tương tự** review này" hoặc "review nào nói về *đồ ăn giao trễ*" kể cả khi không dùng đúng từ => keyword search bó tay với diễn đạt đa dạng => vector search: biến mỗi review thành vector, tìm review gần nhau về **ý nghĩa** => nhưng trước khi *search*, phải **đưa review vào Cassandra dưới dạng vector** => đó là 90% nội dung bài này (**ingest pipeline**)

## CHAIN — Tám bước pipeline (xương sống)
**B1 Setup dependencies** (`cassandra-driver`, `tfjs-node`, USE, stopwords) => **B2 Connect** `new cassandra.Client(...)` => **B3 Create table** `food_reviews` (+ 🧩 SAI index, bài gốc quên) => **B4 Preprocess text** (tuỳ chọn — thường **nên bỏ**) => **B5 Generate review vector** USE embed → vector => **B6 Insert reviews** prepared statement => **B7 Loop** embed + insert từng review => **B8 Store with vectors** hàm chính: connect → ensure table → loop → close

## CHAIN — Thuật ngữ
**`cassandra-driver`** = thư viện Node.js nói chuyện với Cassandra => **USE** biến câu → vector 512 chiều (local, free) => **Prepared statement** = câu CQL biên dịch trước, tái dùng nhiều lần với giá trị khác (nhanh + an toàn injection) => **Preprocessing** = làm sạch text (lowercase, bỏ dấu câu/stopwords, tách từ) — vốn là kỹ thuật của mô hình cũ (bag-of-words/TF-IDF) => **Stopwords** = từ phổ biến ít nghĩa ("the", "is", "and")

## CHAIN — Một review đi qua pipeline (mầm mống vấn đề)
review *"The food was amazing but the delivery was very slow"* => (tuỳ chọn) preprocess → *"food amazing delivery slow"* (đã bỏ stopwords) => embed → vector 512 số => INSERT vào `food_reviews` kèm `review_vector` => nhưng bước preprocess vừa **vứt mất "but... very slow"** — sắc thái tương phản mà USE vốn hiểu => đây là mầm mống của vấn đề ở phần Staff

## CHAIN — Bước 3: create table (+ SAI index)
tạo bảng `food_reviews` với `review_id int PRIMARY KEY`, các cột metadata, và **`review_vector VECTOR<FLOAT, 512>`** (USE = 512) => dùng `CREATE TABLE IF NOT EXISTS` cho idempotent => 🧩 bài gốc **quên**: phải tạo **SAI index** thì mới search được => `CREATE INDEX IF NOT EXISTS review_vector_idx ON food_reviews(review_vector) USING 'sai'`

## CHAIN — Bước 4-5: preprocess (bug tinh tế) → embed
bản preprocess trong bài giảng: lowercase → bỏ dấu câu → split → filter stopwords → **trả về mảng từ** => 🧩 bug tinh tế: **USE nhận chuỗi câu, không nhận mảng từ** => nếu preprocess trả mảng, phải `.join(" ")` lại thành câu trước khi embed => khuyến nghị: embed text **gần như nguyên bản** (chỉ `.trim()`), không bỏ stopwords => review rỗng → trả `null`, bỏ; embed lỗi → `catch`, log, trả `null`

## CHAIN — Bước 6-8: insert + loop + hàm chính
`storeReviews`: load model một lần, chuẩn bị câu INSERT => loop từng review: gọi `generateReviewVector` => nếu vector null → `console.warn` + `continue` (không chết cả loop) => `client.execute(insert, [...], {prepare: true})` => hàm `main`: `try` connect → createTable → storeReviews; `finally` **luôn `client.shutdown()`** đóng kết nối

## CHAIN — Bước 8b: thực sự "perform vector search" (bài gốc thiếu)
để search thật, embed query cùng USE → `qVec` => chạy CQL: `SELECT review_text, similarity_cosine(review_vector, ?) AS score FROM food_reviews ORDER BY review_vector ANN OF ? LIMIT ?` => `ORDER BY ... ANN OF ... LIMIT` là cú pháp đúng (không `=`/`>=`) => `similarity_cosine` cho điểm giống để hiển thị/sắp

## CHAIN — `.embed()` API & USE nhận gì
tfjs USE: **`model.embed(sentences)`** với `sentences` là **mảng chuỗi**, trả tensor `[n, 512]` => **không có method `.encode()`** cho USE chuẩn (chỉ có biến thể QnA dual-encoder API khác: `embedQuery/embedResponses`) => USE xử lý **cả câu**, dùng thứ tự từ + ngữ cảnh => nên **đừng phá vỡ câu** trước khi đưa vào

## CHAIN — Batch vs per-review loop
bài giảng embed + insert **từng review** trong loop → hai vấn đề ở scale => **embed từng câu** bỏ phí vectorization của tfjs → embed **theo batch** (`model.embed([r1..r64])`) nhanh hơn nhiều => **insert từng cái** tốn round-trip → dùng **batched/concurrent insert** (Promise.all có kiểm soát concurrency) => nhưng batch quá lớn → **OOM** (tensor lớn) hoặc quá tải coordinator → cân concurrency

## CHAIN — Idempotency & append-only
`review_id` là partition key → INSERT lại cùng id = **upsert** (ghi đè) => tốt cho retry an toàn, nhưng ghi đè cột vector nhiều lần → **tombstone → ANN chậm** (ràng buộc append-only) => với review nên **immutable** (review không sửa) — hợp tự nhiên => embed fail nên **retry có backoff**, đừng để một review hỏng làm chết cả job

## CHAIN — Query-first cho review
`review_id` PRIMARY KEY → mỗi review một partition (phân tán đều, không hot) => muốn query "review theo nhà hàng" thì cần **bảng khác** `reviews_by_restaurant((restaurant_id), review_id)` => đó là **query-first modeling** (bài Cassandra fundamentals) => ANN vốn cross-partition; thu hẹp bằng predicate nếu có

## CHAIN — 🎯 Preprocessing với sentence transformer thường HẠI (điểm quan trọng nhất)
bối cảnh: lowercase + bỏ dấu câu/stopwords + stemming là pipeline chuẩn của **bag-of-words/TF-IDF** — nơi từ đếm độc lập, thứ tự & từ chức năng vô nghĩa, bỏ chúng giảm nhiễu => nhưng **USE là sentence transformer** — học **ngữ cảnh + thứ tự từ** => **stopwords mang nghĩa**: *"the food was **not** good"* vs *"...good"* — bỏ "not" **đảo ngược** ý nghĩa => **dấu câu & cấu trúc** giúp model phân đoạn ý => USE được train trên **câu tự nhiên** → đưa chuỗi từ đã cắt xén = **lệch phân phối train** → embedding kém => khuyến nghị staff: **preprocess tối thiểu** (trim, chuẩn hoá unicode, cắt độ dài), **không** bỏ stopwords/stemming => (preprocessing nặng chỉ hợp lý nếu *đồng thời* chạy keyword/TF-IDF cho hybrid search)

## CHAIN — Ingest pipeline review ở quy mô lớn
**offline batch job**, không embed trong luồng request => embed theo batch (32–128), insert với **concurrency kiểm soát** => **chỉ embed cái mới**: lưu hash review (review immutable nên gần như chỉ append) => **backpressure**: đừng để job embed nhanh hơn Cassandra nuốt nổi → giới hạn concurrency, theo dõi pending compactions => **dead-letter**: review embed fail → đẩy sang hàng đợi lỗi, không chặn cả job

## CHAIN — Khung system design (review insights 100M)
"ingest 100M review, tìm review tương tự + phát hiện chủ đề phàn nàn, trên Cassandra" => **B1 Clarify**: review immutable/sửa được? đa ngôn ngữ? realtime/batch? filter nhà hàng/thời gian? => **B2 Ingest**: offline batch, **embed near-raw (KHÔNG bỏ stopwords)**, batch 64, dispose tensor, insert concurrency kiểm soát, dead-letter; chỉ embed review mới (immutable → append-only hợp Cassandra) => **B3 Model**: đa ngôn ngữ → multilingual sentence-transformer; `VECTOR<FLOAT,N>` + SAI cosine => **B4 Query**: `ORDER BY review_vector ANN OF [qvec] LIMIT k`; "chủ đề phàn nàn" = embed câu mẫu ("giao trễ", "đồ nguội") rồi ANN gom review gần => **B5 Trade-off & ops**: review immutable né ràng buộc overwrite; chỉ ANN (không exact); giám sát tail latency + recall => điểm ăn tiền: **biết preprocessing hại transformer**, giữ immutable/append-only, cú pháp `ANN OF` đúng

---

## BẢNG — Ba lỗi thường gặp

| Lỗi | Hậu quả | Cách tránh |
|---|---|---|
| **Quên tạo SAI index** (bài gốc chỉ tạo bảng) | Không chạy được `ANN OF` | Tạo index ở bước 3 (`USING 'sai'`) |
| **Truyền mảng từ vào `embed`** thay vì chuỗi câu | Embedding sai/hỏng | `embed(["cả câu"])`, `.join(" ")` nếu lỡ tách |
| **Không xử lý embed fail / vector null** | INSERT lỗi làm dừng cả loop | Kiểm tra null, `continue`, log |

## BẢNG — Edge case (Advanced)

| Edge case | Vấn đề | Xử lý |
|---|---|---|
| **Review rỗng / chỉ dấu câu** | Sau preprocess còn chuỗi rỗng → embed vô nghĩa | Validate |
| **Review đa ngôn ngữ** | USE lite chủ yếu tiếng Anh → tiếng Việt kém | Multilingual model |
| **Tensor không dispose trong loop dài** | Memory leak | `dispose()` mỗi vòng |
| **Cột vector bị overwrite** (sửa review) | Tombstone → ANN chậm | Ưu tiên immutable |

## BẢNG — Preprocessing: bag-of-words vs sentence transformer

| | Bag-of-words / TF-IDF | Sentence transformer (USE) |
|---|---|---|
| Bỏ stopwords | ✅ Giảm nhiễu (từ đếm độc lập) | ❌ Đổi nghĩa ("not"/"but") |
| Bỏ dấu câu / cấu trúc | ✅ Không quan trọng | ❌ Giúp phân đoạn ý |
| Stemming | ✅ Gom biến thể | ❌ Lệch phân phối train |
| Khuyến nghị | Preprocess nặng | **Preprocess tối thiểu** (trim, normalize) |

## BẢNG — Cost / Monitoring / Failure (staff)

| Mục | Chi tiết |
|---|---|
| **Cost** | Compute embedding (lớn nhất nếu API), storage RF×vector, compaction I/O |
| **Monitoring** | Throughput ingest (reviews/s), embed fail rate, tensor memory (`tf.memory()`), pending compactions, tombstone cột vector, p99 ANN latency, recall offline |
| **Failure modes** | Embed OOM (quên dispose/batch to); cột vector overwrite → chậm; USE tải fail → retry/fallback; đa ngôn ngữ → embedding kém âm thầm |

## BẢNG — Mental models / analogy

| Analogy | Ý |
|---|---|
| Bỏ stopwords cho transformer = xé bớt chữ rồi bảo hiểu ý | "not good" thành "good" |
| Ingest = dây chuyền: đọc review → dán vân tay ý nghĩa → xếp kho | Pipeline ingest |
| Review immutable như bê tông đổ một lần | Hợp Cassandra (đừng đục lại) |
| Batch embed = nướng cả khay bánh | Không nướng từng cái |

## BẢNG — Keyword cheatsheet

| Keyword | Định nghĩa 1 dòng |
|---|---|
| `cassandra-driver` | Client Node.js cho Cassandra |
| `model.embed([text])` | Sinh embedding USE (KHÔNG `.encode()`); nhận **chuỗi câu** |
| Prepared statement | CQL biên dịch trước, tái dùng, chống injection |
| Preprocessing | Làm sạch text; **hại cho sentence transformer** |
| Stopwords | Từ phổ biến; "not"/"but" nằm trong nhiều list → nguy hiểm khi bỏ |
| `VECTOR<FLOAT,512>` + SAI | Cột vector + index để `ANN OF` |
| `ORDER BY col ANN OF [vec] LIMIT k` | Cú pháp search đúng |
| `similarity_cosine` | Hàm lấy điểm giống |
| Batch embed / concurrency insert | Tối ưu ingest thay vì loop từng cái |
| Immutable / append-only | Review không sửa → né tombstone, hợp Cassandra |
| dispose / tf.memory() | Quản bộ nhớ tensor |

---

## TỪ KHÓA MỒI (mỗi chain 1 từ)
- Vấn đề review search → **ingest**
- Tám bước pipeline → **8 bước**
- Thuật ngữ → **prepared statement**
- Một review đi qua pipeline → **but... very slow**
- Bước 3 create table → **SAI index**
- Bước 4-5 preprocess → embed → **mảng từ vs câu**
- Bước 6-8 insert/loop/main → **shutdown**
- Bước 8b query thật → **ANN OF**
- `.embed()` API → **mảng chuỗi**
- Batch vs loop → **vectorization**
- Idempotency & append-only → **upsert**
- Query-first cho review → **reviews_by_restaurant**
- Preprocessing HẠI transformer → **not/but đổi nghĩa**
- Ingest ở scale → **dead-letter**
- System design 100M → **near-raw**

---

## ĐÃ PHỦ
- ✅ Vấn đề review search; 90% là ingest pipeline
- ✅ 8 bước (dependencies → connect → create table → preprocess → generate vector → insert → loop → store)
- ✅ Thuật ngữ: cassandra-driver, USE 512, prepared statement, preprocessing, stopwords
- ✅ Một review qua pipeline; preprocess vứt mất sắc thái "but... very slow"
- ✅ B3: food_reviews, review_vector VECTOR<FLOAT,512>, IF NOT EXISTS, **SAI index (bài gốc quên)**
- ✅ B4-5: preprocess bản gốc (bug trả mảng từ → phải join), khuyến nghị near-raw + trim, null/catch cho rỗng/fail
- ✅ B6-8: load model 1 lần, prepared insert, null → warn+continue, main try/finally shutdown
- ✅ B8b: query thật `similarity_cosine` + `ORDER BY ... ANN OF ... LIMIT`
- ✅ .embed() API: mảng chuỗi → tensor [n,512], không .encode() (QnA dual-encoder API khác), USE ăn cả câu
- ✅ Batch vs loop: embed batch vectorization, concurrent insert giảm round-trip, cẩn thận OOM/quá tải
- ✅ Idempotency: review_id PK → upsert, overwrite → tombstone → ANN chậm, review immutable hợp; retry backoff
- ✅ Query-first: review_id PK phân tán đều, reviews_by_restaurant cho query khác, ANN cross-partition
- ✅ **Preprocessing HẠI transformer** (điểm quan trọng nhất): BoW/TF-IDF vs USE, stopwords "not"/"but" đổi nghĩa, dấu câu/cấu trúc, lệch phân phối train, preprocess tối thiểu, ngoại lệ hybrid
- ✅ Ingest ở scale: offline batch, embed batch 32-128, chỉ embed cái mới (hash), backpressure, dead-letter
- ✅ 3 lỗi (quên SAI index, mảng từ vào embed, không xử lý null); edge case (rỗng, đa ngôn ngữ, dispose, overwrite)
- ✅ Chọn model & metric (USE tiếng Anh vs multilingual; cosine không normalize, dot_product cần normalize)
- ✅ Cost/monitoring (tf.memory, tombstone, p99, recall)/failure; org impact
- ✅ System design 100M review insights (embed near-raw, batch 64, dead-letter, immutable, câu mẫu chủ đề phàn nàn)
- ✅ ĐÍNH CHÍNH: .embed() không .encode(); preprocessing nặng hại USE; bảng cần SAI index
- ✅ Ghi chú 2026: USE 512 chuỗi câu tiếng Anh, cassandra-driver hỗ trợ kiểu vector, batch+concurrency+dispose+dead-letter

**Chưa đưa vào (chủ ý — không phải kiến thức):** Self-check (1.6, 2.10), code đầy đủ (giữ ý cơ chế/cú pháp), câu hỏi phỏng vấn & one-liner (lặp ý đã có trong chain/bảng), lời dẫn/cảm xúc.
