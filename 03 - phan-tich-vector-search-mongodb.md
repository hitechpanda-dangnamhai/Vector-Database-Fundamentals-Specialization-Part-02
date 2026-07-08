# Phân tích chain — Vector Search trong MongoDB Atlas (5 bước)

> Mục tiêu: tách chỗ **SUY RA ĐƯỢC** (hiểu "vì sao" là đủ) khỏi chỗ **PHẢI THUỘC** (định nghĩa / con số / cú pháp). File gốc có 16 chain + nhiều bảng (bảng = nhóm B soạn sẵn, đã gộp vào mục 9).
>
> *Đây là file thứ 3 của series (1: Vector Search + NoSQL, 2: MongoDB intro). File này **gộp** nền tảng của cả hai thành một công thức thực hành, nên phần lớn nhân quả đã gặp ở file 1 — tôi ghi rõ chỗ nào **mới**. Cái mới đáng giá: chunking, pre/post-filter, **ANN ≠ metric**, hybrid search, cách đo recall@k.*

---

# PHẦN 1 — PHÂN TÍCH TỪNG CHAIN

## [1] Vấn đề: tìm cái không tả được bằng lời
**A — Nhân quả**
- muốn tìm *"cái áo khoác kiểu đó"* nhưng **không gõ nổi thành từ khoá** **=>** keyword search chịu thua — *vì* keyword cần từ trùng nhau, không có từ thì không khớp.
- có ảnh mẫu, mà **ảnh cũng không có từ khoá** **=>** cần tìm theo **ý nghĩa/đặc trưng**, không theo chữ = **vector search** — *vì* không có text để bám thì phải khớp nghĩa.

**Xương sống:** cái cần tìm không diễn thành chữ được → keyword thua → cần khớp theo nghĩa = vector search. *(Giống file 1 chain 1.)*

---

## [2] Analogy → vector là gì
> Chain **chủ yếu nhóm B** (analogy + định nghĩa).

**B — Ghi nhớ**
- vector search Atlas như **"trợ lý mua sắm tinh ý"**: mô tả lờ mờ / đưa ảnh → hiểu ý chỉ món gần nhất — *analogy*.
- **vector / embedding** = biểu diễn toán học của item trong **không gian nhiều chiều**; item giống nhau → vector **gần nhau** — *định nghĩa cốt lõi*.

**⚠ Mắt xích cần cẩn thận (đơn giản hoá)**
- "mỗi **chiều** ứng với **một đặc trưng** (màu, kích cỡ, hoạ tiết)" là **cách nói minh hoạ**, không đúng theo nghĩa đen. Thực tế chiều do model **học ra**, không map sạch sang feature người hiểu được — chính chain cũng tự đính chính ở cuối ("không do người đặt tên"). Nhớ điều này để khỏi hiểu lầm khi đọc tài liệu khác.

**Xương sống:** không (định nghĩa/analogy).

---

## [3] Khung 5 bước (xương sống cả bài)
> Chain **thuần checklist (B)** — nhưng là **xương sống của toàn file**. Học thuộc trình tự này là nhớ 80% bài.

**B — Ghi nhớ**
- **B1 Prepare data model** (data vào collection Atlas) → **B2 Generate embeddings** (encoding model: data → vector) → **B3 Create vector index** (khai field chứa vector) → **B4 Vector search query** (`$vectorSearch` ANN) → **B5 Filtering** (pre-filter) — *khung cần nhớ*.
- ba phần Intermediate/Advanced/Staff chỉ *đào sâu* từng bước — *định hướng*.

**Xương sống:** data model → embeddings → index → `$vectorSearch` → filtering.

---

## [4] Bước 1: Prepare data model
**A — Nhân quả**
- vector nằm **CÙNG document** với dữ liệu vận hành (`price`, `category`) **=>** không cần vector DB riêng để đồng bộ — *vì* mọi thứ chung một chỗ thì khỏi bảo trì hai nguồn (giống file 2 chain 9).
- embed **cả cuốn sách vào một vector** **=>** mất chi tiết, retrieval kém **=>** phải **chunking** — *vì* một vector nén cả cuốn thì trung bình hoá, xoá mất chi tiết cục bộ.

**B — Ghi nhớ**
- **chunking**: cắt ~**200–500 token/đoạn**, mỗi đoạn 1 document + 1 embedding — *con số/quy trình (mới so với file 1)*.

**Xương sống:** vector cùng document (khỏi đồng bộ) + chunk text dài (một vector/cuốn thì mất chi tiết).

---

## [5] Bước 2: Generate embeddings + luật cùng model
**A — Nhân quả**
- trộn OpenAI (1536) với MiniLM (384) = **hai "bản đồ" khác nhau** **=>** kết quả rác, **không báo lỗi** **=>** query và data **PHẢI cùng một model** — *vì* mỗi model có không gian riêng, so vector chéo model là vô nghĩa (nguyên tắc vàng #1, giống file 1 chain 7). Đây là **lỗi im lặng**.

**B — Ghi nhớ**
- **encoding model** = model biến data → vector số hoá ngữ nghĩa — *định nghĩa*.
- 3 lựa chọn: OpenAI `text-embedding-3-small/large` (**1536/3072**), Hugging Face `all-MiniLM-L6-v2` (**384**, local/free), **Voyage AI** (reranker native trong Atlas) — *tên/con số*.

**Xương sống:** embed bằng encoding model; query + data cùng model (sai = rác âm thầm).

---

## [6] Bước 3: Create vector index
> Chủ yếu **cú pháp (B)**.

**A — Nhân quả**
- `numDimensions` **PHẢI khớp model** (3-small = 1536) — *vì* vector có số chiều cố định; index khai sai chiều thì lỗi hoặc trả rác.

**B — Ghi nhớ**
- index JSON: `type: "vector"` cần `path`, `numDimensions`, `similarity` (`cosine | euclidean | dotProduct`); thêm `type: "filter"` cho pre-filter — *cú pháp*.
- tạo bằng pymongo: `SearchIndexModel(type="vectorSearch", ...)` + `col.create_search_index(idx)` — *cú pháp*.

**Xương sống:** khai index đúng chiều + metric + filter field → nền cho `$vectorSearch`.

---

## [7] Bước 4: `$vectorSearch` query
**A — Nhân quả**
- ANN tìm **gần đúng** top-k **=>** nhanh gấp nghìn lần quét hết — *vì* không so với mọi vector (giống file 1).

**B — Ghi nhớ**
- `$vectorSearch` là **aggregation stage đầu tiên** trong pipeline; cần `index`, `path`, `queryVector`, `numCandidates`, `limit`; lấy điểm qua `{"$meta": "vectorSearchScore"}` trong `$project` — *cú pháp*.

**⚠ Chỗ dễ nhầm (ngược với nhóm C — đây là HAI thứ khác nhau bị gộp nhầm)**
- **ANN = *thuật toán*** (tìm nhanh *thế nào*); **cosine = *metric*** (đo giống *thế nào*). Hai trục độc lập — bạn có thể chạy ANN với cosine, hoặc ANN với euclidean. **Đừng gộp làm một.** Nhóm C là "hai tên một thứ"; đây là ngược lại: người ta hay tưởng chúng là một thứ trong khi là hai.

**Xương sống:** `$vectorSearch` (stage đầu) chạy ANN, nhanh gấp nghìn lần quét hết; chấm điểm bằng metric (mặc định cosine).

---

## [8] Bước 5: Filtering (pre-filter)
**A — Nhân quả**
- **pre-filter** áp điều kiện *trước/trong khi* ANN chọn ứng viên **=>** vừa nhanh vừa đủ kết quả — *vì* ANN chỉ chọn trong tập đã hợp lệ.
- **post-filter** (`$match` *sau* `$vectorSearch`): ANN đã chốt top-k rồi mới lọc **=>** dễ còn **0 kết quả** — *vì* top-k có thể toàn bản không thoả filter, lọc xong rỗng.

**B — Ghi nhớ**
- pre-filter cần field lọc khai **`type: filter`** trong index — *cú pháp/quy tắc*.

**Xương sống:** lọc *trong* `$vectorSearch` (pre-filter) → nhanh + đủ; lọc *sau* (post-filter) → dễ hụt về 0.

---

## [9] HNSW trong Atlas
> Recap file 1 (chain 14+15).

**A — Nhân quả**
- HNSW greedy trên **graph nhiều tầng** **=>** query **~O(log N)** thay O(N·d) — *vì* mỗi tầng cắt giảm không gian tìm.
- `numCandidates` cao **=>** recall cao, chậm hơn — *vì* duyệt nhiều node hơn (núm vặn recall–speed).

**B — Ghi nhớ**
- `numCandidates` = số node HNSW khám phá; rule **`≈ 10–20 × limit`** — *định nghĩa/con số*.
- build-time `m` & `efConstruction`; production hay dùng **`m=32, efConstruction=200`**, recall bão hoà quanh `m≈32` — *con số*.

**Xương sống:** Atlas chạy HNSW (~O(log N)); `numCandidates` là núm vặn recall–speed.

---

## [10] ANN vs ENN vs Flat
**A — Nhân quả**
- cần recall 100% cho **N nhỏ (≤10k)** hoặc sau filter rất chặt **=>** dùng **ENN (exact)** `exact: true` — *vì* tập nhỏ thì quét chính xác vừa rẻ vừa đúng tuyệt đối.
- multitenant filter **cực chặt** (mỗi tenant vài nghìn vector) **=>** HNSW **xuống cấp** → dùng **Flat index** — *vì* filter cắt còn quá ít vector thì graph mất tác dụng, quét thẳng lại tốt hơn.

**B — Ghi nhớ**
- **ANN (HNSW)** mặc định; **ENN** `exact: true`; **Flat** `indexingMethod: "flat"` (exhaustive); ngưỡng N ≤ **10k** — *tên/cú pháp/con số*.

**Xương sống:** N lớn → ANN; N nhỏ / filter chặt → ENN/Flat (quét hết lại rẻ và chính xác). *(Mặt trái của "đừng chạm hết N".)*

---

## [11] Chọn metric đúng (lỗi im lặng)
> Recap file 1 (chain 4+18).

**A — Nhân quả**
- **dotProduct** chỉ đúng nếu vector đã **normalize**; không thì **âm thầm sai** — *vì* dot chịu ảnh hưởng độ dài, vector dài "thắng oan".
- dùng metric sai cách model train **=>** recall tụt, **không crash, chỉ trả kết quả tệ hơn** — *vì* sai metric là sai hình học, không phải sai cú pháp. **Lỗi im lặng.**

**B — Ghi nhớ**
- **cosine** (mặc định, đo góc, an toàn nhất, `(A·B)/(‖A‖·‖B‖) ∈ [-1,1]`); **dotProduct** (nhanh, cần normalize); **euclidean L2** (khoảng cách, hợp một số embedding ảnh) — *định nghĩa/công thức*.

**Xương sống:** chọn metric khớp cách model train (mặc định cosine); sai = recall tụt âm thầm.

---

## [12] Quantization (nén vector để scale)
> Recap file 1 (chain 21). Chủ yếu **con số (B)**.

**A — Nhân quả**
- 6.1 KB/vector × triệu–tỷ vector **=>** **RAM là bottleneck** **=>** cần nén — *vì* toàn bộ phải nằm trong RAM để nhanh.

**B — Ghi nhớ**
- `float32` 1536 chiều = **6.1 KB/vector**; **scalar int8 ~-75%** (recall gần giữ), **binary int1 ~-97%** (có **rescoring** bù) — *con số*.
- khai `"quantization": "scalar"` trong index — *cú pháp*.

**Xương sống:** vector float32 nặng → RAM là nút thắt → nén (scalar/binary) để vừa RAM.

---

## [13] Hybrid search *(nội dung MỚI)*
**A — Nhân quả**
- vector search **dở với từ chính xác** (mã SKU, tên riêng) **=>** nên kết hợp `$vectorSearch` (semantic) với `$search` (full-text) — *vì* embedding làm "mờ" token chính xác thành nghĩa gần đúng, còn keyword bắt đúng chuỗi ký tự; hai cái **bù nhau**.

**B — Ghi nhớ**
- **hybrid search** = `$vectorSearch` + `$search`, hợp nhất điểm bằng **Reciprocal Rank Fusion (RRF)** — *định nghĩa/tên*.

**Xương sống:** vector giỏi nghĩa nhưng dở token chính xác → ghép full-text → hybrid (RRF) → thường tốt nhất thực tế.

---

## [14] Đo recall của ANN *(công thức MỚI)*
**A — Nhân quả**
- tăng `numCandidates` **=>** recall tăng — *vì* duyệt nhiều ứng viên hơn thì bắt được nhiều kết quả đúng hơn.

**B — Ghi nhớ**
- **ground truth** = exact top-k tính bằng brute-force (lấy toàn bộ vector về tính) — *định nghĩa/quy trình*.
- **`recall@k = |exact ∩ ann| / |exact|`** — *công thức cần nhớ*.

**Xương sống:** dựng ground truth bằng brute-force → so ANN top-k → recall@k là tỉ lệ giao (đo chứ không đoán).

---

## [15] Scale trên Atlas (3 đòn bẩy)
> Recap file 1 (chain 20–22).

**A — Nhân quả**
- **RAM giữ HNSW graph** là bottleneck (1 tỷ vector ≈ 6.1 TB + graph) **=>** không nén thì bất khả thi — *vì* graph phải nằm RAM để nhanh.
- **Search Nodes** tách workload vector search sang node riêng, cách ly **OLTP** **=>** latency ~-60%, scale độc lập — *vì* không còn tranh tài nguyên với tải giao dịch.

**B — Ghi nhớ**
- #1 Quantization (binary int1: **6.1 TB → ~180 GB**); #2 Search Nodes (GA, **~-60% latency**); #3 Sharding (fan-out + merge top-k) — *tên/con số*.

**Xương sống:** RAM giữ graph là nút thắt → nén (quantization) + tách compute (Search Nodes) + chia (sharding).

---

## [16] Khung system design (image search 200M)
> Chain **thuần checklist (B)** — giống file 1 chain 25 / file 2 chain 24.

**B — Ghi nhớ**
- **B1 Clarify** (QPS? recall 95/99%? update? filter?) → **B2 Pipeline** (ảnh → CLIP → **512–768** chiều → document, query cùng model) → **B3 Index+filter** (`cosine`, khai `category/price/inStock` là filter, `numCandidates ≈ 200` cho recall ~97%) → **B4 Scale** (200M × ~3KB ≈ **600 GB** → scalar quant; Search Nodes; shard; cache query phổ biến) → **B5 Trade-off & failure** (recall 97% đạt p99, fallback category-browse, versioning re-index) — *khung + con số cần nhớ*.
- điểm ăn tiền: **con số + trade-off có chủ đích** + tận dụng lợi thế Atlas (vector cạnh data → pre-filter + hybrid trong một query) — *nguyên tắc*.

**Xương sống:** không (khung tổng hợp).

---

# PHẦN 2 — CÁC MỤC TOÀN CỤC

## 7. XƯƠNG SỐNG TOÀN CỤC

> **cái cần tìm không diễn được thành chữ → keyword thua → cần khớp nghĩa = vector search → mã hoá mọi thứ thành vector (item giống → gần nhau) → CÔNG THỨC 5 BƯỚC: (1) data + vector CÙNG document (khỏi đồng bộ), chunk text dài (một vector/cuốn = mất chi tiết) → (2) embed bằng encoding model, query + data CÙNG model (sai = rác im lặng) → (3) khai vector index, numDimensions khớp model, khai field filter → (4) `$vectorSearch` (aggregation stage đầu, chạy ANN, nhanh nghìn lần quét hết; ANN là thuật toán, cosine là metric — đừng gộp) → (5) pre-filter TRONG `$vectorSearch` (post-filter dễ về 0 kết quả) → bên dưới là HNSW ~O(log N), `numCandidates` là núm vặn recall–speed; N nhỏ / filter chặt thì quét hết (ENN/Flat) lại tốt hơn → chọn metric khớp model (sai = lỗi im lặng) → ở quy mô lớn RAM giữ graph là bottleneck → gỡ bằng quantization + Search Nodes + sharding → nâng chất lượng thực tế bằng hybrid (vector + full-text) và ĐO recall@k so với ground truth.**

Các mắt xích trên **suy ra được**. Mọi thứ khác (cú pháp `SearchIndexModel`/`exact:true`/`indexingMethod`, con số 1536/384/6.1KB/200, tên Voyage/CLIP/RRF) là **từ vựng và số liệu treo lên khung này**.

---

## 8. MẪU HÌNH LẶP LẠI

Phần lớn mẫu hình đã xuất hiện ở file 1–2; đây là các mẫu **xuyên suốt** cộng vài cái riêng của file 3.

**Mẫu hình #1 — Vector cạnh operational data → "một query, một hệ thống"** *(luận điểm trung tâm của Atlas)*
- vector cùng document ([4]), pre-filter ([8]), hybrid search ([13]), system design ([16]).
- *Vì sao là một:* để vector chung chỗ với `price`/`category` → lọc + tìm nghĩa + full-text gộp một query, khỏi vận hành thêm hệ thống và khỏi đồng bộ hai nguồn (data drift).

**Mẫu hình #2 — Núm vặn recall–speed**
- `numCandidates` ([9], [14]). *Vì sao là một:* duyệt nhiều ứng viên hơn → recall cao hơn nhưng chậm hơn (giống file 1).

**Mẫu hình #3 — Lỗi im lặng (không crash, chỉ trả rác)**
- cùng model ([5]), sai metric ([11]), đổi model → index rác (bảng edge case).
- *Vì sao là một:* đều không báo lỗi, chỉ âm thầm tệ đi → phải đo recall offline, không đợi hệ thống "kêu".

**Mẫu hình #4 — "Đừng chạm hết N" và MẶT TRÁI của nó**
- ANN/HNSW chỉ đi hàng xóm ([9]) → nhanh; **nhưng** khi N nhỏ / filter cắt còn vài nghìn vector thì **quét hết** (ENN/Flat) lại tốt hơn ([10]).
- *Vì sao đáng nhớ:* cùng một nguyên lý cho hai kết luận ngược nhau tuỳ N — đừng máy móc "luôn dùng ANN".

**Mẫu hình #5 — Làm sớm vs làm muộn (pre vs post)**
- pre-filter vs post-filter ([8]). *Vì sao là một:* lọc *trước* thì kết quả đúng + nhanh; lọc *sau* thì ANN đã chốt, dễ hụt về 0. Nguyên lý "ràng buộc điều kiện càng sớm càng tốt".

**Mẫu hình #6 — Con số + trade-off có chủ đích** ([16], giống file 1–2).

**Điểm MỚI đáng ghim riêng (không phải mẫu hình lặp):**
- **ANN ≠ metric** ([7]): thuật toán tìm nhanh vs thước đo độ giống — hai trục độc lập, hay bị gộp nhầm.
- **Hybrid search** ([13]): embedding làm mờ token chính xác → ghép keyword để bắt SKU/tên riêng.

---

## 9. NHÓM B GỘP LẠI — DANH SÁCH PHẢI HỌC THUỘC

Gộp cả từ các bảng trong file gốc. Học như từ vựng.

### 9.1 Con số
- embedding chiều: OpenAI 3-small **1536**, 3-large **3072**; MiniLM **384**; CLIP **512–768**. Max ~**8192** (2026).
- chunk **200–500 token/đoạn**.
- `numCandidates ≈ 10–20 × limit`; ví dụ **≈200** cho recall ~**97%**.
- HNSW production `m=32, efConstruction=200`; recall bão hoà `m≈32`.
- ENN hợp N ≤ **10k**.
- `float32` 1536 = **6.1 KB/vector**; 1 tỷ ≈ **6.1 TB**; binary int1 → ~**180 GB**.
- scalar int8 **~-75%** RAM; binary int1 **~-97%** RAM; Search Nodes latency **~-60%**.
- 200M × ~3KB ≈ **600 GB**.
- cosine ∈ **[-1, 1]**.
- latency RAG: embed **30–80ms** + `$vectorSearch` **10–50ms** + LLM **vài trăm ms–giây**.
- Atlas: ANN GA từ **6.0.11+**, ENN từ **7.0.10+**.

### 9.2 Định nghĩa & tên gọi
- **vector / embedding** = biểu diễn toán học trong không gian nhiều chiều; **dimension** (chiều do model học, *không* map sạch sang feature).
- **encoding / embedding model** (OpenAI, Hugging Face/sentence-transformers, **Voyage AI** + reranker).
- **`$vectorSearch`** (aggregation stage đầu tiên); **ANN (HNSW)** / **ENN** (`exact:true`) / **Flat** (`indexingMethod:"flat"`).
- **HNSW**, **`numCandidates`**, `m`, `efConstruction`.
- **cosine / dotProduct / euclidean**; **ANN = thuật toán** vs **cosine = metric** (đừng gộp).
- **pre-filter** vs **post-filter** (`type: filter`).
- **quantization** (scalar int8 / binary int1), **rescoring**.
- **Search Nodes** (cách ly OLTP), **sharding** (fan-out + merge top-k).
- **hybrid search** = `$vectorSearch` + `$search` (full-text) hợp bằng **Reciprocal Rank Fusion (RRF)**.
- **recall**, **recall@k**, **ground truth**, **chunking**.

### 9.3 Cú pháp
- index JSON: `type:"vector"` + `path` + `numDimensions` + `similarity: cosine|euclidean|dotProduct`; `type:"filter"`; `"quantization":"scalar"`.
- pymongo: `SearchIndexModel(type="vectorSearch", ...)` + `col.create_search_index(idx)`.
- `$vectorSearch` fields: `index`, `path`, `queryVector`, `numCandidates`, `limit`; điểm qua `{"$meta":"vectorSearchScore"}` trong `$project`.
- ENN `exact: true`; Flat `indexingMethod: "flat"`.
- công thức: cosine `(A·B)/(‖A‖·‖B‖)`; recall `recall@k = |exact ∩ ann| / |exact|`.

---

## 10. BỘ CÂU HỎI "VÌ SAO" (luyện tái tạo — không kèm đáp án)

> **Cách luyện:** che tài liệu, trả lời bằng lời của mình. Chỗ ấp úng = lỗ hổng cần đào, không phải "chưa thuộc".

1. Vì sao keyword search thua khi bạn tìm "cái áo khoác kiểu đó" hoặc đưa một tấm ảnh?
2. Vì sao đặt vector cùng document với `price`/`category` giúp bỏ được một hệ thống *và* một nguồn lỗi?
3. Vì sao embed cả một cuốn sách vào một vector là ý tồi — chunking sửa điều gì?
4. Vì sao query và data phải cùng embedding model, và vì sao sai điều này đặc biệt nguy hiểm (so với một lỗi bình thường)?
5. Vì sao pre-filter vừa nhanh vừa tránh "0 kết quả", còn post-filter thì không?
6. Phân biệt: **ANN** và **cosine** — cái nào là "thuật toán", cái nào là "metric", và vì sao gộp chúng là sai?
7. Vì sao khi filter cắt xuống còn vài nghìn vector thì nên bỏ HNSW mà dùng ENN/Flat?
8. Vì sao `dotProduct` có thể "âm thầm sai" nếu vector chưa normalize?
9. Vì sao vector search dở với mã SKU / tên riêng, và hybrid search bù bằng cách nào?
10. Vì sao muốn biết ANN tốt cỡ nào phải dựng "ground truth" bằng brute-force — recall@k tính thế nào?
11. Vì sao ở quy mô tỷ vector, RAM (không phải CPU hay đĩa) là bottleneck?
12. Vì sao Search Nodes giảm latency ~60% — nó tách cái gì khỏi cái gì?
13. Vì sao tăng `numCandidates` làm recall tăng nhưng chậm đi?
14. Nếu chỉ nhớ MỘT khung để dựng lại cả bài, đó là gì? (gợi ý: 5 bước)

---

## CHIẾN LƯỢC HỌC (ngắn)
- **Nhóm A:** tự hỏi "vì sao", hiểu là xong — đừng chép lại.
- **Nhóm B:** học thuộc riêng như từ vựng (mục 9). File này B khá nặng vì là *công thức thực hành* (cú pháp 5 bước) — nhưng phần nhân quả gần như trùng file 1, nên nếu đã nắm file 1 thì ở đây chủ yếu là học **cú pháp** + 3 điểm mới (chunking, pre/post-filter, hybrid, recall@k, ANN≠metric).
- **Cách học đúng = tái tạo:** che bản gốc, tự dựng lại 5 bước theo logic (mục 10), không chép nhiều lần.
