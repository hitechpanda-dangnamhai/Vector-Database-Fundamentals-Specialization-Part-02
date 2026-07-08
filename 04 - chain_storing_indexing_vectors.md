# Storing & Indexing Vectors trong MongoDB (TensorFlow.js + USE)
> Chain gối đầu: đuôi node trước = đầu node sau. Ưu tiên độ phủ. Thuật ngữ giữ tiếng Anh, giải thích tiếng Việt. (Node.js; đối chiếu tfjs-models USE + MongoDB, giữa 2026)

---

## CHAIN — "Store vector" nghĩa là gì
bài trước học *khái niệm* vector search, bài này trả lời **vector nằm ở đâu, lưu ra sao** => câu trả lời MongoDB đơn giản bất ngờ: **vector chỉ là một field kiểu mảng số, nằm ngay trong document** cùng `name`, `price` => không có bảng riêng, không kho vector tách biệt => "**store**" = ghi document (kèm field embedding) vào collection => "**index**" = xây cấu trúc để tìm nhanh trên field `embedding` đó => bài này tập trung mảnh **store**

## CHAIN — Analogy dán nhãn toạ độ
lưu embedding vào document giống **dán một nhãn toạ độ vào mỗi món hàng trong kho** => nhãn (vector) ghi "vị trí ý nghĩa" của món hàng trên bản đồ => muốn tìm hàng giống nhau chỉ so các nhãn toạ độ => không phải mở từng thùng đọc mô tả => và bạn **không cần hiểu từng con số** trong vector 512 chiều, model đã học để "áo cotton" ~ "áo thun basic" ra vector gần nhau

## CHAIN — Ba mảnh: tfjs + USE + MongoClient
**TensorFlow.js (tfjs)** = bản TensorFlow chạy bằng JavaScript (Node hoặc browser) => trong đó `@tensorflow/tfjs-node` (backend C++, nhanh) khác `@tensorflow/tfjs` thuần JS (chậm) — server nên dùng `tfjs-node` => **Universal Sentence Encoder (USE)** = model **pre-trained** biến câu → vector **512 chiều**, chạy **local, miễn phí**, không cần API key => **MongoClient** = driver Node.js nói chuyện với MongoDB => ghép 3 cái = pipeline sinh + lưu embedding hoàn toàn tự chủ

## CHAIN — Pipeline sinh & lưu embedding
load model USE bằng `await use.load()` => lấy mảng mô tả, embed **1 lần theo batch**: `model.embed(descriptions)` → **tensor** shape `[n, 512]` => QUAN TRỌNG: `model.embed()` trả **tensor, không phải mảng JS** => nhét tensor thẳng vào Mongo = lưu object rác → phải `.arraySync()` (đồng bộ) hoặc `await .array()` (bất đồng bộ) chuyển sang mảng số => ghép mảng vào từng document (`{...p, embedding: vectors[i]}`) => `insertMany(docs)` (batch, ít round-trip) => cuối cùng `tensor.dispose()` giải phóng bộ nhớ

## CHAIN — Nối tiếp: tạo index & query (USE = 512)
lưu xong mới chỉ có data, muốn **search** cần index + query => tạo vector index qua `createSearchIndex(type: "vectorSearch")`, lưu ý **`numDimensions: 512`** vì USE ra 512 chiều => khai thêm `type: "filter"` (category) để pre-filter => query: embed câu hỏi cùng USE → `.arraySync()[0]` → `$vectorSearch` (`numCandidates`, `limit`, `filter`) → `vectorSearchScore`

## CHAIN — MongoDB lưu mảng vector thế nào (BSON)
vector là một **BSON array of doubles** => mỗi số `float32` của model lưu thành `double` (**8 byte**) trong BSON => nên **1 vector 512 chiều ≈ 4 KB trên đĩa** (chưa nén) => điều này ăn vào giới hạn **16 MB/document** => 1 vector thường không sao, nhưng nhồi *nhiều* vector lớn vào một document thì phải tính

## CHAIN — USE normalized → hệ quả metric
USE trả về vector **xấp xỉ normalized** (độ dài ≈ 1) => với vector đã normalize, **dot product = cosine similarity** (về mặt xếp hạng) => nên chọn `cosine` là an toàn; `dotProduct` cho kết quả tương đương và nhanh hơn chút => đó là lý do có thể dùng inner product làm ma trận tương đồng trực tiếp với USE => nhưng với model **chưa** normalize, dùng dot product mà không normalize = **kết quả sai âm thầm**

## CHAIN — Tensor memory (cái bẫy chết người của tfjs)
tfjs quản lý tensor trên bộ nhớ **ngoài heap của JS** (WebGL/C++) => nên **garbage collector của JS không dọn được** => không giải phóng → **memory leak**, sập app khi xử lý nhiều data => sửa: `tensor.dispose()` ngay sau khi lấy `.arraySync()`, hoặc `tf.tidy()` (tự dispose mọi tensor tạo bên trong, nhưng không dùng được với async) => ở scale (embed hàng triệu mô tả), quên `dispose` là **nguyên nhân #1** khiến job embedding crash giữa chừng

## CHAIN — Store vs Index (hai chi phí khác nhau)
**store (insert)** = O(1) amortized mỗi document => nhưng mỗi index (kể cả vector index) làm insert chậm hơn vì phải cập nhật index => **index build (HNSW)** = ~O(N·log N), tốn RAM giữ graph, là chi phí một lần (và mỗi lần rebuild) => best practice bulk load: **insert data trước rồi build index sau** để tránh vừa ghi vừa cập nhật graph liên tục => (đặc biệt đúng với Cassandra bài sau; Atlas build index bất đồng bộ nên ít nhạy hơn)

## CHAIN — Batch & throughput
embedding là bước **CPU/GPU-bound**, thường **chậm hơn cả insert Mongo** => batch lớn (32–128 câu/lần) tận dụng vectorization của tfjs → throughput cao hơn nhiều so với từng câu => insert Mongo cũng nên batch bằng `insertMany` (không `insertOne` trong vòng lặp) => nhờ đó giảm round-trip mạng

## CHAIN — Embedding ở quy mô lớn (offline pipeline)
bài giảng embed ngay trong script — ổn cho demo, **sai ở production** => phải **tách embedding thành offline/async pipeline**: embed hàng triệu mô tả là job nặng, không nằm trong luồng request => dùng queue (Kafka/SQS) + worker embed theo batch, ghi kết quả vào Mongo => **chỉ re-embed cái thay đổi**: lưu hash của text, text không đổi thì không embed lại → tiết kiệm compute khổng lồ => ranh giới quan trọng: **embedding cho data thì offline, embedding cho query thì realtime**

## CHAIN — Kiến trúc recommendation system (ứng dụng #1)
**item embeddings**: offline job embed đặc trưng sản phẩm/nội dung → lưu Mongo + vector index => **user embeddings**: tổng hợp từ lịch sử tương tác (trung bình vector các item đã thích, hoặc model chuyên biệt) → cập nhật định kỳ => **serving**: user vào → lấy user vector → `$vectorSearch` tìm item gần nhất + `filter` (còn hàng, chưa xem) → trả gợi ý => **trade-off**: realtime user vector (chính xác, tốn compute) vs precomputed (rẻ, hơi cũ) → thường **precompute + cache**

## CHAIN — Khung system design (e-commerce 10M SKU)
"product search + similar products cho 10M SKU, mô tả + ảnh, cập nhật hàng ngày" => **B1 Clarify**: search text/ảnh/cả hai? bao nhiêu đổi/ngày? cần filter giá/kho/brand? latency mục tiêu? => **B2 Embedding pipeline offline**: job hàng đêm embed **chỉ sản phẩm mới/đổi** (so hash); text→text embedding, ảnh→CLIP; ghi vector vào doc; queue + worker batch, nhớ `dispose` => **B3 Store + index**: vector trong document, `numDimensions` khớp model, khai `price/brand/inStock` là `filter` => **B4 Serving**: query text/ảnh → embed realtime (cùng model) → `$vectorSearch` + pre-filter; "similar products" = dùng chính embedding sản phẩm đang xem làm query => **B5 Scale**: 10M × 4KB ≈ **40GB** vector → quantization nếu cần; precompute "similar" cho top sản phẩm để cache; recall ~97% => điểm ăn tiền: tách **embed offline (data) vs realtime (query)**, chỉ re-embed cái đổi, tận dụng vector-cạnh-data

---

## BẢNG — Ứng dụng vector search theo ngành

| Ứng dụng | Vector giúp gì | Ví dụ |
|---|---|---|
| **Media recommendation** | Vector sở thích user + đặc trưng nội dung → gợi ý gần "gu" | Netflix, Spotify |
| **E-commerce product search** | Tìm sản phẩm theo mô tả/ảnh/review, không cần trùng từ khoá | "áo nhẹ mặc hằng ngày" → ra đúng |
| **Content search & retrieval** | Tìm tài liệu/bài viết theo ý nghĩa | Giáo dục, research DB, knowledge base |
| **Image & video search** | Tìm ảnh/video giống nhau dù thiếu keyword | Kho ảnh, content moderation |
| **Chatbot & virtual assistant** | Vector hoá câu hỏi + câu trả lời → hiểu ý | RAG cho trợ lý ảo |

> Điểm chung: dữ liệu **unstructured** mà keyword search bó tay → vector search "hiểu ý".

## BẢNG — Ứng dụng ↔ kỹ thuật (map nhanh)

| Ứng dụng | Cách làm |
|---|---|
| Recommendation | embedding user (từ lịch sử) + embedding item → tìm item gần vector user |
| E-commerce search | embedding query khách → `$vectorSearch` trên embedding mô tả + `filter` giá/kho |
| Chatbot/RAG | embedding câu hỏi → tìm đoạn tài liệu gần nhất → nhét vào prompt LLM |

## BẢNG — Ba lỗi thường gặp (tfjs)

| Lỗi | Hậu quả | Cách tránh |
|---|---|---|
| **Lưu tensor thay vì mảng** (quên `.arraySync()`) | Document chứa object tensor vô dụng | Luôn chuyển sang mảng JS trước khi lưu |
| **Dimension không khớp** (USE=512 nhưng khai 1536) | Index sai | Khớp model: USE→512, OpenAI 3-small→1536 |
| **Embed trong vòng lặp từng câu** | Chậm, tốn bộ nhớ | Batch: `model.embed(array)` một lần |

## BẢNG — Edge case (Advanced)

| Edge case | Vấn đề | Xử lý |
|---|---|---|
| **Mô tả rỗng / null** | `model.embed("")` ra vector vô nghĩa | Validate trước |
| **Ngôn ngữ** | USE lite chủ yếu tiếng Anh; tiếng Việt embedding kém | Dùng multilingual model (USE-multilingual…) |
| **Document > 16MB** | Nhồi quá nhiều vector/field → fail | Tách document |
| **Đổi model sau này** | Vector USE (512) vs model mới (khác chiều) không so được | Re-embed toàn bộ + đổi index |

## BẢNG — Chọn embedding model

| Model | Chiều | Ưu | Nhược |
|---|---|---|---|
| **USE (tfjs)** | 512 | Local, free, nhẹ, không cần API | Cũ (2018), chủ yếu tiếng Anh, chất lượng vừa |
| **sentence-transformers** (`all-MiniLM`, `bge`) | 384–1024 | Local/free, nhiều lựa chọn, multilingual | Cần tự host, quản GPU |
| **OpenAI 3-small/large** | 1536/3072 | Chất lượng cao, tiện API | Trả phí, gửi data ra ngoài |
| **Voyage** (native Atlas) | tuỳ | Tối ưu retrieval, reranker trong Atlas | Trả phí |

> Quyết định: dữ liệu nhạy cảm/kiểm soát chi phí → self-host; cần chất lượng cao nhanh → OpenAI/Voyage. **Đổi model = re-embed toàn bộ + đổi `numDimensions`**.

## BẢNG — Cost / Latency / Failure / Monitoring (staff)

| Mục | Chi tiết |
|---|---|
| **Cost** | Compute embedding (thường lớn nhất, nhất là API) + RAM giữ index. Cắt: chỉ embed cái đổi, batch, quantization, cache |
| **Latency** | Embed query realtime (~10–50ms USE local) + `$vectorSearch` (~10–50ms). USE local **không có network latency** như API |
| **Failure modes** | Job leak memory (quên dispose) → crash; model tải fail → retry/fallback; đổi model → index cũ hỏng |
| **Monitoring** | Throughput embedding (docs/giây), memory tfjs (`tf.memory()` — số tensor sống), tỉ lệ embed fail, recall offline, độ tươi item/user embeddings |

## BẢNG — Mental models / analogy

| Analogy | Ý |
|---|---|
| Dán nhãn toạ độ vào mỗi món hàng | Vector = dấu vân tay ý nghĩa gắn vào document |
| Tensor như đồ mượn thư viện | Dùng xong phải trả (`dispose`), không thì RAM đầy |
| Embed offline vs realtime | Nấu sẵn (data) vs làm nóng khi khách gọi (query) |
| Recommendation | Tìm hàng xóm của vector sở thích trên bản đồ nội dung |

## BẢNG — Keyword cheatsheet

| Keyword | Định nghĩa 1 dòng |
|---|---|
| TensorFlow.js (tfjs) | Bản TensorFlow chạy bằng JavaScript (Node/browser) |
| `tfjs-node` | Bản Node dùng backend C++, nhanh hơn tfjs thuần JS |
| Universal Sentence Encoder (USE) | Model pre-trained câu → vector **512 chiều**, local & free |
| `model.embed(texts)` | Trả về **tensor** [n, 512], KHÔNG phải mảng JS |
| `.arraySync()` / `.array()` | Chuyển tensor → mảng JS để lưu Mongo |
| `.dispose()` / `tf.tidy()` | Giải phóng bộ nhớ tensor (tránh memory leak) |
| `insertMany` | Chèn nhiều document một lần (batch, ít round-trip) |
| Embedding field | Vector lưu như BSON array trong document |
| numDimensions | Số chiều index; với USE = **512** |
| normalized embedding | Vector độ dài ≈1 → dot product = cosine |
| Offline embedding pipeline | Sinh embedding cho data theo batch, ngoài luồng request |
| Recommendation system | Ứng dụng #1: gợi ý item gần vector sở thích user |

---

## TỪ KHÓA MỒI (mỗi chain 1 từ)
- "Store vector" nghĩa là gì → **một field mảng số**
- Analogy dán nhãn → **nhãn toạ độ**
- Ba mảnh tfjs+USE+MongoClient → **512 chiều**
- Pipeline sinh & lưu → **tensor**
- Nối index & query → **numDimensions 512**
- BSON lưu mảng → **BSON array of doubles**
- USE normalized → metric → **dot = cosine**
- Tensor memory → **dispose**
- Store vs Index → **hai chi phí**
- Batch & throughput → **CPU/GPU-bound**
- Offline pipeline → **re-embed cái đổi**
- Recommendation architecture → **item + user embeddings**
- System design e-commerce → **offline vs realtime**

---

## ĐÃ PHỦ
- ✅ "Store vector" = một field mảng số trong document, không kho riêng; store vs index
- ✅ Analogy dán nhãn toạ độ; không cần hiểu từng số
- ✅ Ứng dụng: recommendation, e-commerce search, content retrieval, image/video, chatbot/RAG + điểm chung unstructured (bảng)
- ✅ tfjs (tfjs-node vs tfjs thuần JS), USE (pre-trained, 512 chiều, local/free), MongoClient
- ✅ Pipeline: use.load → model.embed batch → **tensor [n,512]** → `.arraySync()`/`.array()` → ghép doc → insertMany → dispose
- ✅ Nối index & query: createSearchIndex numDimensions 512, filter, embed query cùng USE
- ✅ BSON array of doubles, double 8 byte, **1 vector 512-dim ≈ 4KB**, ăn vào 16MB/document
- ✅ USE normalized (độ dài ≈1) → dot product = cosine (ranking); model chưa normalize + dot = sai im lặng
- ✅ Tensor memory: ngoài heap JS, GC không dọn, memory leak; dispose/tf.tidy (tidy không dùng async); nguyên nhân #1 crash
- ✅ Store O(1) vs index HNSW ~O(N·log N); bulk load insert trước build index sau
- ✅ Batch: embedding CPU/GPU-bound chậm hơn insert, batch 32–128, insertMany không insertOne loop
- ✅ Offline embedding pipeline: queue Kafka/SQS + worker batch, re-embed chỉ cái đổi (hash), data offline / query realtime
- ✅ Recommendation architecture: item embeddings offline, user embeddings tổng hợp, serving $vectorSearch+filter, precompute+cache
- ✅ 3 lỗi tfjs; edge case (rỗng/null, ngôn ngữ, 16MB, đổi model)
- ✅ Chọn model (USE/sentence-transformers/OpenAI/Voyage) + bảng, đổi model = re-embed + đổi numDimensions
- ✅ Cost/latency (USE local không network latency)/failure/monitoring (tf.memory)
- ✅ Org impact; system design e-commerce 10M SKU (offline pipeline, CLIP ảnh, 40GB, cache similar)
- ✅ Ghi chú 2026: USE tfjs lite (Transformer, vocab 8k, 2018), 512 chiều xấp xỉ normalized; numDimensions 512; quản tensor bằng dispose/tidy/tf.memory

**Chưa đưa vào (chủ ý — không phải kiến thức):** Self-check (1.6, 2.7), code đầy đủ (giữ ý cơ chế), câu hỏi phỏng vấn & one-liner (lặp ý đã có trong chain/bảng), lời dẫn/cảm xúc.
