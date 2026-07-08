# Phân tích chain — Storing & Indexing Vectors trong MongoDB (TensorFlow.js + USE)

> Mục tiêu: tách chỗ **SUY RA ĐƯỢC** (hiểu "vì sao" là đủ) khỏi chỗ **PHẢI THUỘC** (định nghĩa / con số / cú pháp). File gốc có 13 chain + nhiều bảng (bảng = nhóm B soạn sẵn, đã gộp vào mục 9).
>
> *File thứ 4 của series. Khác với file 3 (nặng cú pháp), file này **nặng nhân quả về cơ chế triển khai** — nhiều "vì sao" mới và đắt giá: tensor memory leak, BSON double, store-vs-index, ranh giới offline/realtime. Đây là file có nhiều nhóm A "thật" nhất tính tới giờ.*

---

# PHẦN 1 — PHÂN TÍCH TỪNG CHAIN

## [1] "Store vector" nghĩa là gì
> Chủ yếu **định nghĩa (B)**.

**B — Ghi nhớ**
- trong MongoDB, **vector chỉ là một field kiểu mảng số**, nằm ngay trong document cùng `name`, `price` — không bảng riêng, không kho vector tách biệt — *định nghĩa cốt lõi*.
- **"store"** = ghi document (kèm field `embedding`) vào collection; **"index"** = xây cấu trúc tìm nhanh trên field `embedding` — *định nghĩa (hai thao tác khác nhau, không phải hai tên một thứ)*.

**Xương sống:** store vector = ghi một field mảng số vào document; index = xây cấu trúc tìm nhanh trên field đó.

---

## [2] Analogy dán nhãn toạ độ
> Chain **thuần analogy (B)**.

**B — Ghi nhớ**
- lưu embedding = **dán nhãn toạ độ vào mỗi món hàng**; tìm hàng giống = so nhãn thay vì mở từng thùng đọc mô tả; **không cần hiểu từng con số** trong vector 512 chiều (model đã học "áo cotton" ~ "áo thun basic" → gần nhau) — *analogy*.

**Xương sống:** không (analogy).

---

## [3] Ba mảnh: tfjs + USE + MongoClient
> Chủ yếu **định nghĩa/fact (B)**.

**A — Nhân quả**
- server nên dùng `@tensorflow/tfjs-node` (backend **C++**) thay vì `@tensorflow/tfjs` thuần JS — *vì* backend C++ nhanh hơn hẳn.

**B — Ghi nhớ**
- **TensorFlow.js (tfjs)** = bản TensorFlow chạy bằng JavaScript (Node/browser) — *định nghĩa*.
- **Universal Sentence Encoder (USE)** = model **pre-trained** biến câu → vector **512 chiều**, chạy **local, miễn phí**, không cần API key — *định nghĩa/con số*.
- **MongoClient** = driver Node.js nói chuyện với MongoDB — *định nghĩa*.

**Xương sống:** tfjs (sinh vector) + USE (model 512 chiều local) + MongoClient (lưu) = pipeline tự chủ.

---

## [4] Pipeline sinh & lưu embedding
**A — Nhân quả**
- `model.embed()` trả về **tensor, KHÔNG phải mảng JS** **=>** nhét tensor thẳng vào Mongo = lưu object rác **=>** phải `.arraySync()` / `await .array()` chuyển sang mảng số trước — *vì* tensor là object đặc biệt (bộ nhớ ngoài heap), Mongo lưu nó thành object vô nghĩa.

**B — Ghi nhớ**
- quy trình: `await use.load()` → `model.embed(descriptions)` (batch, ra tensor `[n,512]`) → `.arraySync()` → ghép `{...p, embedding: vectors[i]}` → `insertMany(docs)` → `tensor.dispose()` — *cú pháp/quy trình*.

**Xương sống:** embed batch → tensor → chuyển sang mảng (arraySync) → ghép doc → insertMany → dispose.

---

## [5] Nối tiếp: tạo index & query (USE = 512)
> Chủ yếu **cú pháp (B)**.

**A — Nhân quả**
- `numDimensions: 512` **=>** vì USE ra 512 chiều — *vì* index phải khớp số chiều model sinh (sai = index lỗi).

**B — Ghi nhớ**
- `createSearchIndex(type: "vectorSearch")` với `numDimensions: 512`, thêm `type: "filter"` (category); query: embed cùng USE → `.arraySync()[0]` → `$vectorSearch` (`numCandidates`, `limit`, `filter`) → `vectorSearchScore` — *cú pháp*.

**Xương sống:** index `numDimensions:512` khớp USE + filter field → query embed cùng USE → `$vectorSearch`.

---

## [6] MongoDB lưu mảng vector thế nào (BSON)
**A — Nhân quả**
- mỗi số `float32` của model lưu thành **`double` (8 byte)** trong BSON **=>** 1 vector 512 chiều ≈ **4 KB** trên đĩa (512 × 8 byte) — *vì* BSON mã hoá mọi số thực thành double 8 byte.
- ≈4 KB/vector **=>** ăn vào giới hạn **16 MB/document** **=>** nhồi *nhiều* vector lớn vào một document thì phải tính — *vì* trần document là cứng, nhiều vector cộng lại có thể đụng trần.

**B — Ghi nhớ**
- vector = **BSON array of doubles**; **double = 8 byte** — *định nghĩa/con số*.

> **Lưu ý tinh:** con số này (8 byte → 4 KB cho 512-dim) khác cách tính ở file 1/3 (float32 = 4 byte → 6.1 KB cho 1536-dim *raw*). Lý do: **trên đĩa trong BSON**, số thực thành `double` 8 byte, không phải float32 4 byte. Nhớ phân biệt "raw float32 trong RAM" vs "BSON double trên đĩa".

**Xương sống:** BSON lưu số thành double 8 byte → 512-dim ≈ 4KB/vector → cộng dồn ăn vào trần 16MB/document.

---

## [7] USE normalized → hệ quả metric
**A — Nhân quả**
- USE trả vector **xấp xỉ normalized** (độ dài ≈ 1) **=>** **dot product = cosine similarity** (về xếp hạng) **=>** dùng `dotProduct` cho kết quả tương đương và nhanh hơn chút — *vì* khi độ dài ≈ 1, phần độ dài trong công thức triệt tiêu, dot ~ cosine.
- model **chưa** normalize + dùng dot product không normalize **=>** **kết quả sai âm thầm** — *vì* dot chịu ảnh hưởng độ dài, vector dài "thắng oan". **Lỗi im lặng.**

**B — Ghi nhớ**
- USE trả vector **xấp xỉ normalized** (độ dài ≈ 1) — *fact về model USE*.

**Xương sống:** USE normalized sẵn → dot = cosine (dùng cái nào cũng được); model chưa normalize + dot = sai âm thầm.

---

## [8] Tensor memory (cái bẫy chết người của tfjs) *(nhân quả MỚI, đắt giá)*
**A — Nhân quả**
- tfjs quản tensor trên bộ nhớ **ngoài heap của JS** (WebGL/C++) **=>** **garbage collector của JS không dọn được** **=>** không giải phóng → **memory leak** → sập app khi xử lý nhiều data — *vì* GC của JS chỉ với tới vùng heap JS; tensor nằm ở vùng nhớ khác nên phải giải phóng **thủ công**.
- ở scale (embed hàng triệu mô tả), quên `dispose` = **nguyên nhân #1** khiến job embedding crash giữa chừng — *hệ quả trực tiếp*.

**B — Ghi nhớ**
- sửa: `tensor.dispose()` ngay sau khi `.arraySync()`, hoặc `tf.tidy()` (tự dispose mọi tensor tạo bên trong, **nhưng không dùng được với async**) — *cú pháp + ràng buộc cần nhớ*.

**Xương sống:** tensor sống ngoài heap JS → GC không dọn → không dispose = leak → crash; phải dispose/tidy thủ công.

---

## [9] Store vs Index (hai chi phí khác nhau) *(nhân quả MỚI)*
**A — Nhân quả**
- mỗi index (kể cả vector index) làm **insert chậm hơn** — *vì* mỗi insert phải cập nhật index.
- vừa ghi vừa cập nhật graph HNSW liên tục thì đắt **=>** best practice bulk load: **insert data trước, build index sau** — *vì* build một lần trên toàn bộ rẻ hơn cập nhật graph theo từng insert.

**B — Ghi nhớ**
- **store (insert) = O(1) amortized**/document; **index build (HNSW) = ~O(N·log N)**, tốn RAM giữ graph, là chi phí một lần (và mỗi rebuild) — *công thức*.
- (Atlas build index **bất đồng bộ** nên ít nhạy; Cassandra nhạy hơn — bài sau.)

**Xương sống:** store rẻ (O(1)) nhưng mỗi index làm ghi chậm; index build đắt (~O(N·log N)) → bulk load thì insert trước, build sau.

---

## [10] Batch & throughput *(nhân quả MỚI)*
**A — Nhân quả**
- embedding là bước **CPU/GPU-bound**, thường chậm hơn cả insert Mongo — *fact/định nghĩa*.
- **batch lớn (32–128 câu/lần)** tận dụng vectorization của tfjs **=>** throughput cao hơn nhiều so với từng câu — *vì* xử lý nhiều câu cùng lúc khai thác song song phần cứng và khấu hao overhead.
- `insertMany` thay `insertOne` trong vòng lặp **=>** giảm round-trip mạng — *vì* một lần gửi nhiều thay vì nhiều lần gửi một.

**Xương sống:** embed batch (tận dụng vectorization) + insertMany (giảm round-trip) → throughput cao hơn nhiều so với làm từng cái.

---

## [11] Embedding ở quy mô lớn (offline pipeline) *(ranh giới then chốt)*
**A — Nhân quả**
- embed hàng triệu mô tả là **job nặng** **=>** không được nằm trong luồng request **=>** phải tách thành **offline/async pipeline** — *vì* job nặng trong request path làm treo request.
- lưu **hash** của text, text không đổi thì không embed lại **=>** tiết kiệm compute khổng lồ — *vì* re-embed cái không đổi là lãng phí thuần.

**B — Ghi nhớ**
- kiến trúc: queue (Kafka/SQS) + worker embed theo batch, ghi Mongo — *tên/kiến trúc*.
- **ranh giới quan trọng: embedding cho DATA → offline; embedding cho QUERY → realtime** — *nguyên tắc then chốt cần nhớ*.

**Xương sống:** embed data là job nặng → tách offline (queue+worker), chỉ re-embed cái đổi (hash); query thì embed realtime.

---

## [12] Kiến trúc recommendation system (ứng dụng #1) *(kiến trúc MỚI)*
**A — Nhân quả**
- **user embedding** = trung bình vector các item đã thích **=>** cho một điểm "trung tâm gu" trên bản đồ nội dung — *vì* trung bình các thứ đã thích định vị sở thích.
- realtime user vector chính xác nhưng tốn compute **=>** thường **precompute + cache** — *vì* đánh đổi chính xác lấy rẻ/nhanh (làm sớm vs làm muộn).

**B — Ghi nhớ**
- **item embeddings** (offline, đặc trưng sản phẩm → Mongo + index); **user embeddings** (tổng hợp lịch sử, cập nhật định kỳ); **serving** (user vector → `$vectorSearch` + `filter` còn hàng/chưa xem → gợi ý) — *kiến trúc*.

**Xương sống:** item embed offline + user embed từ lịch sử → `$vectorSearch` tìm item gần vector user + filter → precompute+cache cho rẻ.

---

## [13] Khung system design (e-commerce 10M SKU)
> Chain **thuần checklist (B)**.

**B — Ghi nhớ**
- **B1 Clarify** (text/ảnh? đổi/ngày? filter? latency?) → **B2 Embedding pipeline offline** (embed **chỉ sản phẩm mới/đổi** so hash; text→text, ảnh→**CLIP**; queue+worker, nhớ `dispose`) → **B3 Store+index** (vector trong document, `numDimensions` khớp model, `price/brand/inStock` là filter) → **B4 Serving** (query realtime cùng model → `$vectorSearch` + pre-filter; **"similar products" = dùng chính embedding sản phẩm đang xem làm query**) → **B5 Scale** (10M × 4KB ≈ **40GB** → quantization; precompute "similar" top sản phẩm để cache; recall ~97%) — *khung + con số*.
- điểm ăn tiền: tách **embed offline (data) vs realtime (query)**, chỉ re-embed cái đổi, tận dụng vector-cạnh-data — *nguyên tắc*.

**Xương sống:** không (khung tổng hợp). *Điểm hay: "similar products" tự dùng embedding sản phẩm đang xem làm query — không cần embed lại.*

---

# PHẦN 2 — CÁC MỤC TOÀN CỤC

## 7. XƯƠNG SỐNG TOÀN CỤC

> **"store vector" = vector chỉ là một field mảng số trong document (không kho riêng) → sinh embedding bằng tfjs + USE (512 chiều, local) → `model.embed()` trả TENSOR (không phải mảng) nên phải `.arraySync()` trước khi lưu, VÀ phải `dispose()` vì tensor nằm ngoài heap JS, GC không dọn (leak → crash) → lưu batch bằng `insertMany` (giảm round-trip); vì embedding CPU/GPU-bound chậm hơn insert, batch lớn tăng throughput → trên đĩa vector là BSON array of doubles (8 byte/số → 512-dim ≈ 4KB), ăn vào trần 16MB/doc → store rẻ O(1) nhưng index build HNSW ~O(N·log N), nên bulk load thì insert trước, build index sau → ở production embedding phải tách offline/async (queue + worker, chỉ re-embed cái đổi theo hash); RANH GIỚI: data embed offline, query embed realtime → ứng dụng: recommendation (item embed offline + user embed từ lịch sử, precompute+cache), e-commerce ("similar" = tự dùng embedding sản phẩm đang xem làm query).**

Các mắt xích trên **suy ra được**. Mọi thứ khác (cú pháp `use.load`/`arraySync`/`insertMany`/`createSearchIndex`, con số 512/8 byte/4KB/40GB, tên USE/CLIP/Kafka) là **từ vựng và số liệu treo lên khung**.

---

## 8. MẪU HÌNH LẶP LẠI

**Mẫu hình #1 — Làm sẵn vs làm khi cần (precompute/offline vs realtime)** *(mẫu hình trùm của file này)*
- insert-trước-index-sau ([9]), ranh giới data-offline/query-realtime ([11]), precompute+cache user vector ([12]), embed chỉ cái đổi + cache "similar" ([13]).
- *Vì sao là một:* việc nặng và ít đổi thì **nấu sẵn** (offline/precompute); việc phải tươi theo yêu cầu thì **làm nóng khi khách gọi** (realtime). Ranh giới này quyết định toàn bộ kiến trúc production.

**Mẫu hình #2 — Gom nhiều thao tác thành một để khấu hao overhead (batch)**
- `model.embed(array)` batch ([4]), batch 32–128 + `insertMany` ([10]).
- *Vì sao là một:* mỗi lần gọi/round-trip có overhead cố định; gom nhiều việc vào một lần thì chia nhỏ overhead → throughput cao hơn nhiều so với làm từng cái.

**Mẫu hình #3 — Chỉ làm lại cái đã đổi**
- re-embed theo hash ([11]), embed chỉ sản phẩm mới/đổi ([13]).
- *Vì sao là một:* embedding lại thứ không đổi là lãng phí thuần; so hash để bỏ qua.

**Mẫu hình #4 — Lỗi im lặng (dot chưa normalize)** *(trùng file 1/3)*
- [7]: model chưa normalize + dotProduct → sai âm thầm, không crash.

**Mẫu hình #5 — Vector là một field cạnh data** *(trùng file 3 mẫu hình trung tâm)*
- [1], [5], [13]: không kho riêng → filter + search trong một document/một query.

**Điểm MỚI đắt giá của file này (ghim riêng, không phải mẫu hình lặp):**
- **Tensor memory leak** ([8]): tensor sống *ngoài* heap JS → GC không với tới → phải `dispose()`/`tf.tidy()` thủ công. Đây là "vì sao mũi tên tồn tại" hay nhất của file.
- **Store ≠ Index về chi phí** ([9]): store O(1), index build ~O(N·log N) → thứ tự bulk load quan trọng.
- **BSON double 8 byte** ([6]): kích thước trên đĩa khác cách tính float32 raw ở các file trước.

---

## 9. NHÓM B GỘP LẠI — DANH SÁCH PHẢI HỌC THUỘC

Gộp cả từ các bảng trong file gốc.

### 9.1 Con số
- **USE = 512 chiều** (model 2018, xấp xỉ normalized).
- BSON: mỗi số = `double` **8 byte** → 1 vector 512-dim ≈ **4 KB** đĩa (chưa nén). Trần **16 MB/document**.
- batch embed **32–128 câu/lần**.
- store insert **O(1) amortized**; index build HNSW **~O(N·log N)**.
- 10M SKU × ~4KB ≈ **40 GB** vector.
- chiều model tham chiếu: USE 512, MiniLM/bge 384–1024, OpenAI 1536/3072.
- latency: embed query USE local **~10–50ms** (không có network latency như API) + `$vectorSearch` **~10–50ms**.

### 9.2 Định nghĩa & tên gọi
- **store** (ghi document) vs **index** (xây cấu trúc tìm nhanh) — hai thao tác khác nhau.
- **embedding field** = **BSON array of doubles** trong document.
- **TensorFlow.js (tfjs)**; **`tfjs-node`** (backend C++, nhanh) vs `tfjs` thuần JS (chậm).
- **Universal Sentence Encoder (USE)** — pre-trained, local, free, 512 chiều.
- **MongoClient** = driver Node.
- **tensor** (bộ nhớ ngoài heap JS); **`.arraySync()`** (đồng bộ) / **`.array()`** (bất đồng bộ); **`.dispose()`** / **`tf.tidy()`** (tidy *không* dùng được với async).
- **normalized embedding** → dot product = cosine (về xếp hạng).
- **CPU/GPU-bound**; **`insertMany`** (batch).
- **offline embedding pipeline** (queue Kafka/SQS + worker); ranh giới **data offline / query realtime**.
- **re-embed theo hash** (chỉ cái đổi).
- **item embeddings / user embeddings**; **precompute + cache**.
- **multilingual model** (USE-multilingual) cho tiếng không phải Anh.
- **`tf.memory()`** = số tensor đang sống (monitoring).

### 9.3 Cú pháp
- `await use.load()`; `model.embed(texts)` → tensor `[n,512]`; `.arraySync()` / `await .array()`; `.dispose()`; `tf.tidy()`.
- `insertMany(docs)`; `{...p, embedding: vectors[i]}`.
- `createSearchIndex(type:"vectorSearch")`, `numDimensions:512`, `type:"filter"`.
- query: embed → `.arraySync()[0]` → `$vectorSearch(numCandidates, limit, filter)` → `vectorSearchScore`.
- monitoring: `tf.memory()`.

---

## 10. BỘ CÂU HỎI "VÌ SAO" (luyện tái tạo — không kèm đáp án)

> **Cách luyện:** che tài liệu, trả lời bằng lời của mình. Chỗ ấp úng = lỗ hổng cần đào.

1. Vì sao "store a vector" trong MongoDB đơn giản bất ngờ — vector nằm ở đâu?
2. Vì sao `model.embed()` trả về thứ không lưu thẳng vào Mongo được, và phải làm gì trước khi lưu?
3. Vì sao quên `tensor.dispose()` gây memory leak — vì sao GC của JS không cứu được ở đây?
4. Vì sao trên đĩa một vector 512 chiều tốn ~4KB chứ không phải 2KB? (liên hệ BSON double)
5. Vì sao một vector thì ổn nhưng nhồi nhiều vector vào một document phải cẩn thận?
6. Vì sao với USE có thể dùng `dotProduct` thay `cosine` mà kết quả tương đương?
7. Vì sao khi bulk load nên insert data trước rồi build index sau, thay vì vừa insert vừa index?
8. Vì sao batch embedding (32–128 câu) nhanh hơn nhiều so với embed từng câu?
9. Vì sao ở production phải tách embedding thành offline pipeline, không embed trong luồng request?
10. Ranh giới "data embed offline, query embed realtime" nghĩa là gì — vì sao hai bên khác nhau?
11. Vì sao chỉ nên re-embed cái đã đổi (dùng hash), và điều đó tiết kiệm gì?
12. Trong recommendation, user vector được tạo thế nào, và vì sao thường precompute + cache?
13. Với tính năng "similar products", cái gì được dùng làm query vector?
14. Nếu chỉ nhớ MỘT ranh giới then chốt của cả bài, đó là gì? (gợi ý: offline vs realtime)

---

## CHIẾN LƯỢC HỌC (ngắn)
- **Nhóm A:** file này A rất "thật" (cơ chế: leak tensor, chi phí store/index, batch, offline). Nắm bằng cách tự hỏi "vì sao" — hiểu là xong, không chép.
- **Nhóm B:** học thuộc cú pháp tfjs + con số (512 / 8 byte / 4KB) ở mục 9.
- **Cách học đúng = tái tạo:** che bản gốc, tự dựng lại pipeline (embed → arraySync → dispose → insertMany → index) theo logic ở mục 10.
