# Vector Search với NoSQL Databases (MongoDB & Cassandra)
> Chain gối đầu: đuôi node trước = đầu node sau. Ưu tiên độ phủ. Thuật ngữ giữ tiếng Anh, giải thích tiếng Việt.

---

## CHAIN — Tại sao cần vector search (vấn đề nền tảng)
80–90% dữ liệu doanh nghiệp là **unstructured** (ảnh, text tự do, audio) => unstructured không có "từ khoá" cho keyword search bám vào => **keyword search** khớp CHỮ (lexical), không khớp Ý NGHĨA (semantic) => ví dụ query *"laptop nhẹ"* vs sản phẩm *"ultrabook 1.2kg, 18h battery"* không trùng một từ nào => keyword search trả **rỗng** dù ý nghĩa giống hệt => giới hạn cốt lõi là "khớp chữ không khớp nghĩa" => cần cách khớp theo Ý NGHĨA => đó là **vector search**

## CHAIN — Vector search = khớp ý nghĩa (analogy → định nghĩa)
vector search = khớp Ý NGHĨA => ý nghĩa được mô hình hoá như một **"bản đồ khổng lồ"** => mỗi món đồ (câu/ảnh/bài hát) là một **toạ độ** trên bản đồ => quy tắc đặt toạ độ: thứ giống nhau về nghĩa nằm **gần nhau** ("chó" sát "cún", xa "ô tô") => toạ độ đó chính là **vector (embedding)** => tìm thứ giống = đặt query lên bản đồ rồi tìm điểm gần nhất => bài toán đó gọi là **similarity search** (= **nearest neighbor / NN search**)

## CHAIN — Vector, dimension, embedding
vector = danh sách số, ví dụ `[0.12, -0.4, 0.9, ...]` => mỗi số trong danh sách là 1 **dimension** (chiều) => **dimension = số phần tử trong vector** => bản đồ thật có hàng trăm–nghìn chiều, không phải 2 => vector do một **model ML** sinh ra thì gọi là **embedding** => ví dụ OpenAI `text-embedding-3-small` sinh vector **1536 chiều**

## CHAIN — Ba metric đo độ giống
"gần" trên bản đồ đo bằng **similarity metric** (thước đo độ giống) => metric mặc định NLP là **cosine similarity** => cosine đo **GÓC** giữa 2 vector, giá trị **[-1, 1]**, càng gần 1 càng giống => cosine bỏ qua độ dài vector, chỉ quan tâm hướng => nếu vector đã **normalize** về độ dài 1 thì **dot product = cosine** => **dot product** = tích vô hướng `∑AᵢBᵢ` => còn **Euclidean (L2)** = `√∑(Aᵢ−Bᵢ)²` đo khoảng cách đường chim bay => Euclidean càng **NHỎ** càng giống (ngược chiều cosine/dot)

## CHAIN — Ví dụ chạy tay cosine
query "cún con" `[0.85, 0.15]` cần tìm item gần nhất => cosine("cún con", "chó" `[0.9,0.1]`) ≈ **0.997** (rất gần) => cosine("cún con", "xe tải" `[0.1,0.9]`) ≈ **0.281** (xa) => kết luận: "cún con" giống "chó" hơn hẳn "xe tải" => máy "hiểu nghĩa" mà **không cần một từ khoá nào trùng** => bản chất chỉ là số học

## CHAIN — Brute-force / exact search
code "hello world" duyệt qua **TOÀN BỘ** database để tính similarity => cách quét hết đó gọi là **brute-force / exact search** => 3 item thì ổn, 3 tỷ item thì "toang" => vì độ phức tạp là **O(N·d)** mỗi query => đó là lý do phải dùng thuật toán **ANN** (xem chain "Brute-force không scale")

## CHAIN — Embedding sinh ra từ đâu + luật cùng model
thực tế vector không bịa mà do **embedding model** sinh ra => embedding model = mạng neural học từ hàng tỷ ví dụ để "đặt thứ giống nhau gần nhau" => đưa text/ảnh vào model, nó trả về vector => vector từ model A và model B nằm trên **hai bản đồ khác nhau** => nên query và data **PHẢI embed bằng CÙNG một model** => sai điều này là **lỗi #1** khiến RAG trả rác mà không ai hiểu vì sao

## CHAIN — Pipeline & 3 việc DB phải làm
pipeline: data thô → embedding model → vector → lưu vào DB + vector index => query thô → **CÙNG model** → query vector → DB tìm nearest neighbors → **top-k** => để làm được, DB phải làm 3 việc => (1) **lưu** vector cùng document => (2) **build index** trên cột vector để tìm nhanh => (3) **query** trả về top-k gần nhất

## CHAIN — MongoDB `$vectorSearch`
MongoDB làm vector search qua aggregation stage **`$vectorSearch`** => `$vectorSearch` chạy **ANN** (nhanh) hoặc **ENN** (chính xác) => và cho phép **pre-filter** bằng MongoDB Query Language => query cần các field: `index`, `path`, `queryVector`, `numCandidates`, `limit`, `filter` => lấy điểm similarity qua `{"$meta": "vectorSearchScore"}` => vì vector nằm **cùng chỗ** với dữ liệu vận hành (`price`, `category`) => nên filter + semantic search gộp trong **MỘT query**, không cần đồng bộ sang vector DB riêng

## CHAIN — MongoDB vector index (JSON definition)
tạo vector search index chạy **1 lần**, định nghĩa dạng JSON => field `type: "vector"` cần `numDimensions` **PHẢI khớp** model embedding (1536) => và `similarity` chọn `cosine | euclidean | dotProduct` => thêm field `type: "filter"` (category, price) để **pre-filter** => index này là nền cho `$vectorSearch` chạy

## CHAIN — Cassandra 5.0 CQL
Cassandra **5.0** (phát hành 2024) thêm kiểu dữ liệu **`VECTOR<FLOAT, N>`** => N = dimension cố định = model embedding (1536) => ANN search chạy qua **SAI** (Storage-Attached Index) => tạo index: `CREATE INDEX ... USING 'sai' WITH similarity_function = cosine|dot_product|euclidean` => nên tạo index **TRƯỚC** khi load data => query: **`ORDER BY <col> ANN OF <vector> LIMIT k`** => lấy điểm qua `similarity_cosine / similarity_dot_product / similarity_euclidean`

## CHAIN — `numCandidates` (núm vặn recall–speed của MongoDB)
ANN không duyệt hết DB, chỉ khám phá một số **ứng viên (candidates)** => `numCandidates` = số ứng viên đó => `numCandidates` **cao** → duyệt nhiều node → **recall cao** (ít bỏ sót) nhưng **chậm** => `numCandidates` **thấp** → nhanh nhưng dễ **bỏ sót** kết quả đúng => rule of thumb: **`numCandidates ≈ 10–20 × limit`** => có pre-filter chặt thì đặt cao hơn

## CHAIN — Brute-force không scale → ANN → recall
brute-force (exact KNN) tính similarity với **MỌI** vector => độ phức tạp **O(N·d)** mỗi query => N=1 tỷ, d=1536 → **~1.5 nghìn tỷ** phép nhân mỗi query => không thể phục vụ real-time => nên chấp nhận đánh đổi dùng **ANN** (Approximate Nearest Neighbor) => ANN trả gần đúng top-k, **nhanh hơn hàng nghìn lần** => giá phải trả đo bằng **recall** => recall = % kết quả đúng ANN tìm được so với KNN thật => đời thực chấp nhận **recall 95–99%** => vì ở quy mô lớn exact là bất khả thi: "100% mà timeout" thua "98% mà 20ms"

## CHAIN — HNSW (cơ chế)
**HNSW** (Hierarchical Navigable Small World) là **mặc định của MongoDB Atlas** và nền ANN của Cassandra 5.0 => ý tưởng: **graph nhiều tầng** giống *skip list* cho không gian nhiều chiều => tầng trên **thưa** ("đường cao tốc"), tầng dưới **dày** (mọi node) => query bắt đầu tầng cao, **greedy** đi tới node gần query nhất, rồi tụt xuống tầng thấp tinh chỉnh (cao tốc → quốc lộ → ngõ nhỏ) => nhờ đó **query time ~ O(log N)** => O(log N) là lý do HNSW thống trị

## CHAIN — Tham số HNSW
HNSW có tham số build-time **`m`** = số edge mỗi node giữ => `m` cao → recall tốt hơn nhưng tốn RAM + build lâu => recall cải thiện mạnh tới **~32** rồi bão hoà, **default ~16** => tham số build-time thứ hai **`efConstruction`** = kích thước danh sách ứng viên lúc build => `efConstruction` cao → graph chất lượng hơn, recall tốt hơn, build lâu; **default ~100, production ~200** => còn tham số query-time là **`efSearch`** (MongoDB gọi là `numCandidates`) = độ rộng khám phá lúc query

## CHAIN — Greedy graph search (lõi HNSW, tự implement)
để thấy vì sao HNSW nhanh, implement bản đơn tầng: build **kNN graph** + **greedy traversal** => build: mỗi node nối tới **M node giống nó nhất** => search: xuất phát từ 1 entry node, luôn nhảy sang **hàng xóm tốt hơn** => điểm mấu chốt: chỉ mở rộng qua **HÀNG XÓM trong graph** (`self.graph[node]`), không quét toàn bộ DB => nhờ đó chỉ thăm **~ef node** thay vì cả N => đó chính là nguồn gốc **O(log N)** => tăng `ef` → recall lên, chậm hơn (đúng như `numCandidates`)

## CHAIN — IVF (Inverted File Index)
**IVF** chia không gian thành các **cluster** bằng **k-means** => mỗi vector thuộc 1 cluster => query chỉ so với vector trong vài cluster gần nhất (**`nprobe`** cluster) thay vì toàn bộ => build **O(N)** (chạy k-means), query **~O((N/số_cluster)·nprobe·d)** => trade-off: nếu vector đúng nằm ở cluster không được duyệt → **miss** (recall giảm) => tăng `nprobe` → recall tăng, chậm hơn

## CHAIN — Chọn metric đúng (lỗi im lặng)
text embeddings (OpenAI, Cohere) thường được huấn luyện cho **cosine/dot product** => dùng metric khác với lúc train model → **recall tụt** => lỗi này KHÓ vì nó **không báo lỗi** => nó chỉ âm thầm trả kết quả tệ hơn => nên chọn metric đúng theo model (thường **cosine**)

## CHAIN — Cassandra internals (SAI / JVector)
**SAI** (Storage-Attached Index) gắn theo từng **SSTable** => SAI duy trì tự động khi flush/compaction, **không cần rebuild toàn cluster** như secondary index cũ => vector index dùng lại chính hạ tầng SAI => thuật toán ANN trong SAI dựa trên **HNSW** => DataStax (Astra/DSE) thay bằng **JVector** => JVector lấy cảm hứng từ **DiskANN**, tối ưu để index nằm trên **disk** thay vì bắt buộc trong RAM => cách SAI chạy ANN query: load một **superset** ứng viên thoả predicate → sắp theo similarity → trả **top-`LIMIT`**

## CHAIN — Scale tỷ vector: RAM là bottleneck
1 vector 1536 chiều float32 = `1536 × 4 bytes` = **6.1 KB** => 1 tỷ vector raw = `6.1 KB × 10⁹` ≈ **6.1 TB** => chưa tính graph HNSW (thêm ~`m×N` edge pointer, **+50–100% RAM**) => HNSW muốn nhanh thì graph phải nằm trong **RAM** => nên **bottleneck số 1 là RAM/bộ nhớ, không phải CPU** => 6+ TB RAM cực đắt → cần các đòn bẩy để scale

## CHAIN — Đòn bẩy #1: Quantization
đòn bẩy #1 cắt RAM là **quantization** (nén vector) => **scalar quantization (int8)** giảm RAM **~75%**, recall gần như giữ nguyên => **binary quantization (int1)** giảm RAM tới **~97%**, có **rescoring** tự động bù độ chính xác => ví dụ **6 TB → ~180 GB** => quantization như nén ảnh JPEG: mất chút chi tiết, tiết kiệm dung lượng khổng lồ

## CHAIN — Đòn bẩy #2 & #3: Sharding + Search Nodes
đòn bẩy #2 là **sharding** (scale ngang) => chia N vector qua nhiều node/shard, mỗi shard giữ một phần => query **fan-out** tới tất cả shard rồi **gộp top-k** => Cassandra sinh ra để làm việc này (**distributed by design**); MongoDB shard theo shard key => đòn bẩy #3 là **Search Nodes** (MongoDB, GA) tách compute vector search khỏi **OLTP** => nhờ tách compute, **latency giảm ~60%** và scale độc lập

## CHAIN — Reliability: đổi model = index thành rác
embedding model đổi version → vector cũ nằm ở **"bản đồ" khác** => nên **toàn bộ index cũ thành rác** => đây là **lỗi im lặng**: không crash, chỉ trả rác => cách chống: **versioning embedding** + re-embed có kế hoạch => và **fallback ENN/keyword** khi index build fail giữa chừng

## CHAIN — Latency budget của RAG
RAG latency budget: embed query **~30–80ms** + vector search **~10–50ms** + LLM **vài trăm ms → giây** => vector search hiếm khi là nút thắt lớn nhất => nhưng **tail latency p99** mới là thứ giết trải nghiệm => nên monitoring phải theo **p50/p95/p99**

## CHAIN — Khung trả lời system design (5 bước)
gặp câu system design ("image similarity 500M sản phẩm, p99 < 100ms") => **B1 Clarify**: QPS? recall chấp nhận (95/99%)? ảnh update? cần filter? => **B2 Pipeline**: ảnh → image embedding model (CLIP/ResNet) → vector 512–1024 chiều → lưu+index; query đi **CÙNG model** => **B3 Storage & index**: 500M×~2–4KB ≈ **1–2 TB** → quantization int8 nhét RAM; HNSW ~O(log N); có filter → pre-filter => **B4 Scale**: shard theo range/hash, fan-out + merge top-k, tách search nodes khỏi OLTP, cache query phổ biến => **B5 Trade-off & failure**: chọn recall 97% đạt p99, fallback keyword khi vector down, versioning để re-index, monitor recall offline => điểm ăn tiền: luôn nói **CON SỐ** + luôn nêu **trade-off có chủ đích**, không chỉ liệt kê công nghệ

---

## BẢNG — So sánh 3 họ thuật toán ANN

| Tiêu chí | Brute-force (Flat/ENN) | IVF | HNSW |
|---|---|---|---|
| Query time | O(N·d) | ~O(N/clusters · nprobe · d) | **~O(log N)** |
| Build time | O(1) (không build) | O(N) k-means | O(N·log N) |
| Recall | 100% (exact) | Trung bình–cao (tuỳ nprobe) | **Rất cao** |
| RAM | Thấp | Trung bình | **Cao** (giữ graph) |
| Cập nhật (insert) | Tức thì | Phải re-cluster định kỳ | Insert ngay, nhưng graph có thể xuống cấp |
| Khi nào dùng | N nhỏ (≤10k) hoặc sau filter chặt | RAM hạn chế, N rất lớn | Mặc định đa số case cần low-latency |

> MongoDB gọi brute-force là **ENN** và **Flat index**.

## BẢNG — Toán 3 distance metric

| Metric | Công thức | Ý nghĩa |
|---|---|---|
| Cosine | `∑AᵢBᵢ / (√∑Aᵢ² · √∑Bᵢ²)` ∈ [-1,1] | Đo góc, bỏ qua độ dài; càng gần 1 càng giống |
| Dot product | `∑AᵢBᵢ` | Tích vô hướng; = cosine nếu vector đã normalize |
| Euclidean (L2) | `√∑(Aᵢ−Bᵢ)²` | Khoảng cách thẳng; càng **nhỏ** càng giống |

## BẢNG — Ba lỗi thường gặp (+ lỗi Cassandra)

| Lỗi | Hậu quả | Cách tránh |
|---|---|---|
| **Dimension mismatch** (model 1536, index khai 768) | Lỗi hoặc kết quả rác | `numDimensions` khớp chính xác model |
| **Dùng dotProduct mà quên normalize** | Sai **im lặng** (vector dài thắng oan) | Dùng `cosine`, hoặc normalize trước khi lưu |
| **`numCandidates = limit`** | Recall rớt thảm mà không hay | Giữ `numCandidates ≥ 10× limit` |
| 🧩 **Cassandra: cột vector bị overwrite/delete nhiều** | Index ANN xuống cấp | Ghi bản ghi mới thay vì update; thiết kế lại data model |

## BẢNG — Edge case cần xử lý

| Edge case | Vấn đề | Xử lý |
|---|---|---|
| **Post-filter vs pre-filter** | Filter *sau* ANN có thể còn 0 kết quả | MongoDB **pre-filter** (lọc trong index) |
| **Filter cực chặt** (multitenant, mỗi user vài nghìn vector) | HNSW xuống cấp | Dùng **Flat index / ENN** trên tập nhỏ |
| **Vector rỗng/null/sai chiều** | Hỏng cả query | Validate trước khi insert |
| **Cold start** (DB mới, ít vector) | ANN đôi khi tệ hơn brute-force | Fallback **ENN** khi N nhỏ |
| **Duplicate / near-duplicate** | Top-k toàn bản trùng | Dedup ở tầng ứng dụng |

## BẢNG — NÊN / KHÔNG NÊN dùng vector search trong MongoDB/Cassandra

| | Tình huống |
|---|---|
| ✅ **NÊN** | Đã dùng MongoDB/Cassandra cho operational data → tránh vận hành thêm hệ thống, tránh đồng bộ 2 nguồn (data drift) |
| ✅ **NÊN** | Cần **filter metadata + semantic** trong một query (giá, category, tenant) |
| ❌ **KHÔNG** | Quy mô cực lớn (chục tỷ) + recall/latency khắt khe → vector DB chuyên dụng |
| ❌ **KHÔNG** | Chỉ cần vector search thuần, không có dữ liệu quan hệ đi kèm |
| ❌ **KHÔNG** | Team đã dùng PostgreSQL, N vừa → **pgvector** |

## BẢNG — So sánh lựa chọn hệ thống

| Lựa chọn | Điểm mạnh | Điểm yếu | Dùng khi |
|---|---|---|---|
| **MongoDB Atlas** | Vector + operational cùng chỗ, hybrid, quantization, reranking | Chi phí Atlas, RAM cho HNSW | Đã dùng MongoDB, cần filter + semantic |
| **Cassandra 5.0** | Scale ngang khủng, HA, distributed sẵn | ANN mới hơn, cột vector không hợp update nhiều | Dữ liệu cực lớn, write-heavy, cần HA |
| **pgvector (Postgres)** | Đơn giản, rẻ, SQL quen | Không tối ưu cho N cực lớn | Team Postgres, N vừa |
| **Pinecone/Milvus/Qdrant** | Tối ưu sâu cho ANN, scale tốt nhất | Thêm hệ thống phải vận hành + đồng bộ | Vector-first, quy mô rất lớn |

## BẢNG — Cost / Monitoring (staff)

| Mục | Chi tiết |
|---|---|
| **Cost** | Chi phối bởi **RAM** (giữ index) + **compute** embedding. Mẹo: quantization + cache query embedding + batch embedding |
| **Monitoring bắt buộc** | recall (đo offline với ground-truth), p50/p95/p99 latency, RAM index, tỉ lệ query trả 0 kết quả, drift distribution embedding |

## BẢNG — Ghi chú cập nhật (giữa 2026)

| Hệ | Cập nhật |
|---|---|
| **MongoDB Atlas** | `$vectorSearch` GA; scalar/binary quantization; **Search Nodes** GA; **Flat index** (public preview, cho multitenant filter chặt); reranking native qua **Voyage AI**; tối đa **~8192 dims** |
| **Cassandra 5.0** | `VECTOR<FLOAT, N>` + ANN qua **SAI** (CEP-7 + CEP-30, HNSW-based); DataStax dùng **JVector** (DiskANN-inspired, index trên disk); cột vector tối ưu khi **không** overwrite/delete nhiều |

## BẢNG — Mental models / analogy (để nói cho ấn tượng)

| Analogy | Ý |
|---|---|
| **Bản đồ ý nghĩa** | Mọi thứ là toạ độ; giống nhau thì gần nhau; search = tìm hàng xóm |
| **HNSW = cao tốc → quốc lộ → ngõ nhỏ** | Tầng thưa nhảy nhanh, tầng dày tinh chỉnh; không đi hết mọi đường |
| **ANN = hỏi đường thay vì đo GPS mọi nhà** | Chấp nhận "gần đúng" để nhanh khủng khiếp |
| **Quantization = nén JPEG** | Mất chút chi tiết, tiết kiệm dung lượng khổng lồ |
| Non-technical | "Hệ thống hiểu **ý** khách muốn, như nhân viên hiểu 'cần cái gì nhẹ, pin trâu' rồi chỉ đúng laptop" — đừng nói "cosine trên 1536 chiều" |

## BẢNG — Keyword bắt buộc nhớ (cheatsheet)

| Keyword | Định nghĩa 1 dòng |
|---|---|
| Embedding / Vector | Biểu diễn số nhiều chiều; thứ giống nhau → vector gần nhau |
| Dimension | Số phần tử trong vector (1536 cho OpenAI) |
| Similarity / NN search | Tìm vector gần nhất với query vector |
| KNN (Exact NN) | Tìm chính xác k gần nhất; chậm, O(N·d) |
| ANN (Approximate NN) | Tìm gần đúng; nhanh, đổi recall lấy speed |
| Recall | % kết quả đúng ANN tìm được so với exact |
| HNSW | Graph nhiều tầng, greedy, ~O(log N); mặc định MongoDB/Cassandra |
| IVF | Chia cluster k-means, dò vài cluster (nprobe) |
| Cosine/Dot/Euclidean | 3 metric; cosine đo góc, phổ biến nhất |
| numCandidates / efSearch | Số ứng viên duyệt lúc query; cao → recall cao, chậm |
| m / efConstruction | Tham số build HNSW (số edge / độ rộng candidate list) |
| Quantization | Nén vector (scalar int8 ~-75%, binary int1 ~-97%) |
| `$vectorSearch` | Aggregation stage MongoDB chạy ANN/ENN |
| SAI | Storage-Attached Index của Cassandra; nền cho vector index |
| `ANN OF` | CQL: `ORDER BY col ANN OF [vec] LIMIT k` |
| RAG | Retrieval-Augmented Generation — vector search cấp context cho LLM |
| Pre-filter vs post-filter | Lọc metadata trong index (pre) hay sau ANN (post) |

---

## TỪ KHÓA MỒI (mỗi chain 1 từ)
- Tại sao cần vector search → **unstructured**
- Vector search = khớp ý nghĩa → **bản đồ**
- Vector/dimension/embedding → **danh sách số**
- Ba metric → **cosine**
- Ví dụ chạy tay → **0.997**
- Brute-force → **quét hết**
- Embedding từ đâu + cùng model → **model neural**
- Pipeline & 3 việc DB → **pipeline**
- MongoDB `$vectorSearch` → **aggregation stage**
- MongoDB index JSON → **numDimensions**
- Cassandra CQL → **VECTOR<FLOAT,N>**
- numCandidates → **ứng viên**
- Brute-force không scale → **O(N·d)**
- HNSW cơ chế → **graph nhiều tầng**
- Tham số HNSW → **m**
- Greedy graph search → **hàng xóm**
- IVF → **cluster**
- Chọn metric đúng → **lỗi im lặng**
- Cassandra internals → **SAI**
- Scale tỷ vector RAM → **6.1 TB**
- Quantization → **nén vector**
- Sharding + Search Nodes → **fan-out**
- Reliability đổi model → **index rác**
- Latency budget → **p99**
- System design 5 bước → **clarify**

---

## ĐÃ PHỦ
- ✅ Vấn đề nền tảng: 80–90% unstructured, keyword khớp chữ vs semantic, ví dụ "laptop nhẹ"/"ultrabook 1.2kg"
- ✅ Analogy bản đồ ý nghĩa, toạ độ, similarity search = NN search
- ✅ Vector / embedding / dimension; con số **1536** (text-embedding-3-small)
- ✅ 3 metric: cosine (góc, [-1,1], mặc định), dot product (=cosine nếu normalize), Euclidean L2 (nhỏ = giống) + công thức toán
- ✅ Ví dụ chạy tay: 0.997 vs 0.281; cosine similarity code
- ✅ Brute-force / exact / ENN, O(N·d)
- ✅ Embedding model; **luật cùng model** (lỗi #1); pipeline; 3 việc DB
- ✅ MongoDB `$vectorSearch`: ANN/ENN, pre-filter, index JSON (numDimensions, similarity, filter), vectorSearchScore, vector cùng operational data
- ✅ Cassandra 5.0: VECTOR<FLOAT,N>, SAI, `ANN OF`, similarity_* functions, tạo index trước load
- ✅ `numCandidates`: cao/thấp, rule 10–20× limit
- ✅ 3 lỗi thường gặp + lỗi Cassandra overwrite/delete
- ✅ Brute-force không scale (1.5 nghìn tỷ phép nhân) → ANN → recall 95–99% → "98% mà 20ms"
- ✅ 3 họ ANN: Flat/ENN, IVF (k-means, nprobe), HNSW + bảng so sánh
- ✅ HNSW cơ chế (graph nhiều tầng, greedy, O(log N)) + tham số m (~32 bão hoà, default 16), efConstruction (100/200), efSearch/numCandidates
- ✅ Greedy graph search: build kNN graph, chỉ mở rộng hàng xóm, ~ef node
- ✅ Chọn metric đúng (lỗi im lặng)
- ✅ Cassandra internals: SAI theo SSTable, HNSW-based, JVector/DiskANN, superset→sort→top-LIMIT
- ✅ Edge cases: pre/post-filter, filter chặt → Flat, null/sai chiều, cold start, duplicate
- ✅ Scale: 6.1 KB/vector, 6.1 TB, +50–100% graph, RAM là bottleneck
- ✅ 3 đòn bẩy: quantization (int8 -75%, int1 -97%, 6TB→180GB), sharding (fan-out, distributed), Search Nodes (-60% latency)
- ✅ NÊN/KHÔNG NÊN + bảng so sánh MongoDB/Cassandra/pgvector/Pinecone
- ✅ Cost, latency budget (30–80 + 10–50 + LLM), p99, reliability (đổi model = index rác, versioning), monitoring (recall/p*/RAM/0-result/drift)
- ✅ System design 5 bước; org impact (non-technical, chi phí ẩn)
- ✅ Mental models / analogy; keyword cheatsheet; ghi chú cập nhật giữa 2026 (Flat preview, Voyage reranking, ~8192 dims, CEP-7/CEP-30)

**Chưa đưa vào (chủ ý — không phải kiến thức):** các câu Self-check (1.6, 2.7), phần code đầy đủ (chỉ giữ ý cơ chế), câu hỏi phỏng vấn & one-liner (lặp lại ý đã có trong chain/bảng), lời dẫn dắt/cảm xúc.
