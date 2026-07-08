# Performing Vector Search trong MongoDB — Query Side
> Chain gối đầu: đuôi node trước = đầu node sau. Ưu tiên độ phủ. Thuật ngữ giữ tiếng Anh, giải thích tiếng Việt. (Node.js + USE 512 chiều)

---

## CHAIN — "Perform vector search" là gì
nhà thiết kế thời trang tìm mẫu áo trong đầu nhưng **không tả nổi bằng lời** => keyword search vô dụng => vector search tìm item **giống về hình dạng/ý nghĩa** dựa trên vector trong không gian nhiều chiều => bản chất kỹ thuật chỉ là: **biến query thành vector, rồi tìm các vector gần nó nhất** (nearest neighbors)

## CHAIN — Bảy bước query (xương sống)
7 bước query, bước 5 là trái tim => **B1 Define function** `searchSimilarProducts(queryText)` => **B2 Connect** `new MongoClient(uri) + connect()` => **B3 Access** db & collection `db.collection("products")` => **B4 Generate query embedding** USE `embed(queryText)` → query vector => **B5 Calculate cosine similarity** so query vector với vector các document => **B6 Log** kết quả (đã sort theo độ giống) => **B7 Close** `client.close()` => và bước 5 có **HAI cách làm** khác hẳn nhau

## CHAIN — Query embedding phải cùng model
bước 4 embed query bằng USE => query **phải** embed bằng **cùng model đã dùng lúc lưu data** => khác model = hai "bản đồ" khác nhau = vô nghĩa => tối ưu: load model **1 lần rồi tái sử dụng** (`getModel()` cache `_model`) => embed rồi `.arraySync()[0]` lấy mảng 512 số => và `t.dispose()` dọn bộ nhớ tensor

## CHAIN — Cosine similarity & ngưỡng 0.7
cosine đo **độ giống theo hướng** của 2 vector, `[-1,1]`, càng gần 1 càng giống, `cos(A,B)=(A·B)/(‖A‖‖B‖)` => bài giảng dùng ngưỡng **> 0.7** để lọc "đủ giống" => ví dụ query "áo ấm mùa đông": Hoodie 0.82 ✅, T-shirt 0.45 ❌, Shoes 0.30 ❌ => ngưỡng 0.7 là **"bộ lọc chất lượng"** => quá thấp thì nhiều rác, quá cao thì bỏ sót

## CHAIN — CÁCH A: cosine thủ công trong aggregation
CÁCH A: `$project`/`$addFields` tính similarity → `$match` giữ score > 0.7 → `$sort` giảm dần → `.toArray()` => tính cosine **thủ công cho MỌI document**, không dùng index => vì USE đã normalized (‖v‖≈1), cosine ≈ dot product → tính gọn bằng `$reduce` + `$arrayElemAt` (Σ aᵢ·bᵢ) => đặc điểm: không cần vector index, **chính xác 100% (exact)** => nhưng **quét toàn bộ collection → O(N) → chỉ hợp dataset nhỏ / học tập**, triệu document là thảm hoạ

## CHAIN — Vì sao CÁCH A là brute-force
CÁCH A tính `dot product` cho **từng document** rồi sort => đây đúng là **exact KNN / brute-force**, độ phức tạp **O(N·d)** mỗi query (N document, d=512) => N=1 triệu → 512 triệu phép nhân/query + `$sort` O(N log N) trên toàn bộ => **không index nào được dùng**, mọi document bị đọc và tính => chi tiết dễ bỏ qua: MongoDB phải **materialize** score cho mọi document trước khi `$match`/`$sort`, **không short-circuit** => càng nhiều document càng chậm tuyến tính

## CHAIN — CÁCH B: `$vectorSearch` (ANN)
CÁCH B: toán tử **`$vectorSearch`** dùng **index HNSW** => 5 field cốt lõi: `index`, `path`, `queryVector`, `numCandidates`, `limit` => `$vectorSearch` **không** tính similarity cho mọi document => nó dùng HNSW (graph nhiều tầng) chỉ khám phá ~`numCandidates` node gần query → **~O(log N)** => đánh đổi: kết quả **approximate** (recall < 100%) nhưng ở scale lớn gần như luôn đúng => `numCandidates` cao → duyệt nhiều node → recall cao, chậm hơn; rule `≈ 10–20 × limit`

## CHAIN — Vị trí trong pipeline & lọc ngưỡng
`$vectorSearch` phải là **stage đầu tiên** trong pipeline => đặt `$match` threshold TRƯỚC nó = lỗi hoặc không lọc được => lấy điểm qua `{"$meta": "vectorSearchScore"}` trong `$project` => lọc ngưỡng bằng `$match { score: { $gte: 0.7 } }` đặt **SAU** `$project` có score => tức: search trước, lọc điểm sau

## CHAIN — Khi nào brute-force (CÁCH A) lại hợp lý
CÁCH A không phải luôn sai — có lúc hợp lý => N nhỏ (vài nghìn document) → O(N) vẫn nhanh, khỏi tốn công tạo/duy trì index => cần **exact 100%** (không chấp nhận recall < 100%), ví dụ compliance => sau khi **pre-filter chặt** cắt xuống tập nhỏ → tính exact trên phần còn lại => MongoDB có **ENN / `exact:true`** chính là để làm điều này gọn hơn thay vì tự viết `$reduce`

## CHAIN — Query path ở quy mô lớn
mỗi query = 2 phần latency: **embed query** (USE local ~10–50ms, không network) + **search** => CÁCH B search ~10–50ms; CÁCH A tăng tuyến tính theo N → **không dùng được ở scale** => nên: không bao giờ dùng CÁCH A cho collection lớn => **cache query embedding** cho query phổ biến (bỏ bước embed) => **load model một lần, giữ ấm** (đừng `use.load()` mỗi request) => và **reuse MongoClient** (connection pool) toàn app

## CHAIN — Threshold tuning (quyết định sản phẩm)
ngưỡng 0.7 ảnh hưởng trực tiếp **precision vs recall** user cảm nhận => ngưỡng **cao** → ít kết quả nhưng rất đúng (precision cao, recall thấp) → có thể trả rỗng, user thất vọng => ngưỡng **thấp** → nhiều kết quả nhưng lẫn rác => staff làm: **đo phân phối score trên traffic thật** => A/B test ngưỡng theo metric kinh doanh (click-through, conversion), không cắm 0.7 vì thấy trong tutorial

## CHAIN — Khung system design (visual similarity 50M)
"visual similarity search cho nền tảng thời trang, 50M sản phẩm, < 150ms, cho chỉnh độ giống tối thiểu" => **B1 Clarify**: ảnh/text/cả hai? 50M cố định hay tăng? filter brand/giá/size? "độ giống tối thiểu" là ngưỡng user chỉnh? => **B2 Query path**: embed realtime (model giữ ấm, cache query lặp) → **`$vectorSearch`** (KHÔNG cosine thủ công vì 50M → O(N) chết) + pre-filter brand/size → `$match` theo ngưỡng user => **B3 Tuning**: `numCandidates ≈ 200` cho recall ~97%; ngưỡng mặc định đo từ traffic, map slider → score threshold => **B4 Scale**: quantization để 50M vector vừa RAM; Search Nodes tách workload; cache "similar" cho top sản phẩm => **B5 Trade-off & fallback**: approximate 97% đạt p99 150ms; fallback keyword khi vector lỗi; ngưỡng user quá cao ra rỗng → gợi ý nới ngưỡng thay vì trang trắng => điểm ăn tiền: **phân biệt rõ brute-force vs ANN** + ngưỡng similarity là quyết định sản phẩm, không phải hằng số

---

## BẢNG — So sánh hai cách làm (nhớ bảng này là hiểu bài)

| | CÁCH A: cosine thủ công | CÁCH B: `$vectorSearch` |
|---|---|---|
| Cần vector index? | Không | **Có** (HNSW) |
| Độ chính xác | Exact 100% | Approximate (recall cao) |
| Độ phức tạp | **O(N)** — quét hết | **~O(log N)** |
| Scale | Chỉ dataset nhỏ | Triệu–tỷ vector |
| Ngưỡng | `$match score > 0.7` | Lọc bằng `$meta` score sau |
| Khi nào | Học tập, N nhỏ, exact bắt buộc | Production, mặc định |

## BẢNG — Big-O chi tiết

| Thao tác | CÁCH A (manual) | CÁCH B (`$vectorSearch`/HNSW) |
|---|---|---|
| Tính similarity | O(N·d) mọi doc | ~O(log N · d) trên ứng viên |
| Sort | O(N log N) | Chỉ trên ~numCandidates |
| Cần RAM cho graph | Không | Có (HNSW in RAM) |
| Recall | 100% | 95–99% (tuỳ numCandidates) |

## BẢNG — Ba lỗi thường gặp

| Lỗi | Hậu quả | Cách tránh |
|---|---|---|
| **Dùng CÁCH A ở production** | Mượt lúc dev, chết lúc prod (O(N)) | Dùng `$vectorSearch` khi N lớn |
| **`$match` threshold TRƯỚC `$vectorSearch`** | Lỗi hoặc không lọc được | `$vectorSearch` là stage đầu; lọc score ở stage sau |
| **Tạo `MongoClient` mỗi lần search** | Cạn connection | Reuse 1 client + load USE 1 lần |

## BẢNG — Edge case (Advanced)

| Edge case | Vấn đề | Xử lý |
|---|---|---|
| **Collection rỗng / chưa embedding** | Query trả rỗng, không lỗi rõ | Validate |
| **Query khác chiều data** (đổi model giữa chừng) | CÁCH A: score rác/lỗi độ dài; CÁCH B: lỗi dimension | Giữ cùng model, re-embed khi đổi |
| **Ngưỡng 0.7 ra 0 kết quả** | Score phân bố khác tuỳ model → 0.7 quá chặt | Đo phân phối score thực rồi chỉnh |
| **`$sort` không giới hạn trên N lớn (CÁCH A)** | Tốn RAM / spill to disk | Thêm `$limit` sớm nếu buộc dùng |

## BẢNG — Reliability & Monitoring (staff)

| Mục | Chi tiết |
|---|---|
| **Reliability/fallback** | Model tải fail/OOM → health check + fallback keyword/`$search`; vector degrade → cache/category-browse; recall drift → tăng numCandidates hoặc rebuild index |
| **Monitoring query path** | p50/p95/**p99** (tách embed vs search), tỉ lệ query **0-kết-quả** (ngưỡng chặt/data thiếu), recall offline, cache hit rate query embedding, memory tfjs (`tf.memory()`), QPS |

## BẢNG — Mental models / analogy

| Analogy | Ý |
|---|---|
| Nhà thiết kế tả mơ hồ → hệ thống chỉ đúng mẫu | Vector search hiểu ý |
| Manual cosine = hỏi từng người trong phòng; `$vectorSearch` = hỏi đúng vài người gần nhất nhờ "sơ đồ chỗ ngồi" (HNSW) | Brute-force vs ANN |
| Ngưỡng 0.7 = núm vặn độ khắt khe | Vặn cao "ít mà đúng", vặn thấp "nhiều mà rộng" |

## BẢNG — Keyword cheatsheet

| Keyword | Định nghĩa 1 dòng |
|---|---|
| Query embedding | Vector của câu/ảnh truy vấn (cùng model với data) |
| Cosine similarity | Đo giống theo hướng, ∈[-1,1]; ngưỡng phổ biến >0.7 |
| Manual cosine (aggregation) | Tự tính similarity mọi document → exact, **O(N)**, không index |
| `$vectorSearch` | Toán tử ANN dùng HNSW index → **~O(log N)**, scale |
| index / path / queryVector / numCandidates / limit | 5 field cốt lõi của `$vectorSearch` |
| `$meta: "vectorSearchScore"` | Lấy điểm similarity từ `$vectorSearch` |
| `$reduce` / `$arrayElemAt` | Operator tự tính dot product trong pipeline |
| Threshold (0.7) | Ngưỡng chất lượng lọc kết quả; tham số sản phẩm |
| Brute-force / exact KNN | Quét hết, chính xác 100%, không scale |
| ANN | Gần đúng, nhanh, scale; đánh đổi recall |
| `.toArray()` | Thực thi pipeline, trả mảng kết quả |

---

## TỪ KHÓA MỒI (mỗi chain 1 từ)
- "Perform vector search" là gì → **nearest neighbors**
- Bảy bước query → **bước 5 trái tim**
- Query embedding cùng model → **cùng model**
- Cosine & ngưỡng 0.7 → **bộ lọc chất lượng**
- CÁCH A cosine thủ công → **$reduce**
- Vì sao CÁCH A là brute-force → **O(N·d)**
- CÁCH B `$vectorSearch` → **HNSW**
- Vị trí pipeline & lọc ngưỡng → **stage đầu tiên**
- Khi nào brute-force hợp lý → **exact:true / ENN**
- Query path scale → **model giữ ấm**
- Threshold tuning → **precision vs recall**
- System design visual similarity → **50M**

---

## ĐÃ PHỦ
- ✅ "Perform vector search" = biến query thành vector rồi tìm nearest neighbors
- ✅ 7 bước query (define→connect→access→embed→similarity→log→close), bước 5 có 2 cách
- ✅ Query embedding phải cùng model, load 1 lần tái sử dụng, .arraySync()[0], dispose
- ✅ Cosine [-1,1], công thức, ngưỡng 0.7; ví dụ Hoodie 0.82/T-shirt 0.45/Shoes 0.30
- ✅ CÁCH A: cosine thủ công ($project/$match>0.7/$sort), $reduce+$arrayElemAt, không index, exact 100%, O(N)
- ✅ Mổ xẻ brute-force: O(N·d), 1M→512 triệu phép nhân, materialize không short-circuit
- ✅ CÁCH B: $vectorSearch, 5 field (index/path/queryVector/numCandidates/limit), HNSW ~O(log N), approximate, numCandidates 10–20×limit
- ✅ $vectorSearch là stage đầu tiên, $meta vectorSearchScore, $match ngưỡng ở stage sau
- ✅ Bảng so sánh 2 cách + bảng Big-O
- ✅ Khi nào brute-force hợp lý: N nhỏ, exact 100% (compliance), sau pre-filter chặt → ENN/exact:true
- ✅ USE normalized → cosine ≈ dot product → bỏ chia chuẩn (nhưng không chắc thì chia đủ)
- ✅ Query path scale: 2 phần latency (embed + search), cache query embedding, model giữ ấm, reuse client
- ✅ Threshold tuning: precision vs recall, đo phân phối score, A/B test theo metric kinh doanh
- ✅ 3 lỗi; edge case (rỗng, khác chiều, ngưỡng ra 0, $sort không limit)
- ✅ Reliability/fallback (health check, keyword fallback, recall drift); monitoring (p99 tách embed/search, 0-result, cache hit, tf.memory, QPS)
- ✅ Org impact; system design 50M visual similarity (numCandidates 200, slider→threshold, quantization, Search Nodes)
- ✅ Ghi chú 2026: $vectorSearch field cốt lõi + filter/exact, cosine thủ công = brute-force O(N), USE 512 xấp xỉ normalized

**Chưa đưa vào (chủ ý — không phải kiến thức):** Self-check (1.6, 2.7), code đầy đủ (giữ ý cơ chế), câu hỏi phỏng vấn & one-liner (lặp ý đã có trong chain/bảng), lời dẫn/cảm xúc.
