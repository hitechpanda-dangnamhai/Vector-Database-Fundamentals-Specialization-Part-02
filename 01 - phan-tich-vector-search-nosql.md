# Phân tích chain — Vector Search với NoSQL (MongoDB & Cassandra)

> Mục tiêu: tách rõ chỗ **SUY RA ĐƯỢC** (hiểu "vì sao" là đủ) khỏi chỗ **PHẢI THUỘC** (định nghĩa / con số / cú pháp). File gốc có 25 chain + nhiều bảng. Các bảng/cheatsheet/"ĐÃ PHỦ"/"TỪ KHÓA MỒI" **không phải chain** — chúng là nhóm B soạn sẵn, dùng để tra cứu.
>
> **Cách dùng file này:** đọc mục 7 (xương sống toàn cục) trước để có khung. Học mục 9 (danh sách phải thuộc) như học từ vựng. Luyện mục 10 bằng cách che tài liệu, tự trả lời.

---

# PHẦN 1 — PHÂN TÍCH TỪNG CHAIN

## [1] Tại sao cần vector search
**A — Nhân quả**
- unstructured (ảnh, audio, text tự do) **=>** không có "từ khoá" cho keyword search bám vào — *vì* dữ liệu không có token/cấu trúc rõ để đối chiếu chữ.
- không trùng một từ nào **=>** keyword trả rỗng — *vì* keyword chỉ so khớp mặt chữ, không có chữ trùng thì không có kết quả.
- keyword giới hạn ở "khớp chữ không khớp nghĩa" **=>** cần cách khớp theo ý nghĩa (= vector search) — *vì* nhu cầu thực là tìm theo nghĩa, mà công cụ hiện có không làm được.

**B — Ghi nhớ**
- **80–90% dữ liệu doanh nghiệp là unstructured** — *con số* thực tế ngoài đời, không suy ra được.
- keyword = **lexical** (khớp chữ), vector = **semantic** (khớp nghĩa) — *định nghĩa/quy ước tên gọi*.
- ví dụ *"laptop nhẹ"* vs *"ultrabook 1.2kg, 18h battery"* — *ví dụ minh hoạ*.

**Xương sống:** unstructured nhiều → keyword chỉ khớp chữ → khớp nghĩa thất bại → cần vector search.

---

## [2] Vector search = khớp ý nghĩa (analogy → định nghĩa)
> Chain này **chủ yếu nhóm B + C**. Đừng cố tìm chữ "vì".

**B — Ghi nhớ**
- ý nghĩa mô hình hoá như **"bản đồ khổng lồ"**, mỗi món đồ là một **toạ độ** — *analogy/quy ước*, người ta chọn cách hình dung này.
- quy tắc đặt toạ độ: **thứ giống nhau về nghĩa nằm gần nhau** — *định nghĩa cốt lõi của embedding*, là quy ước thiết kế, không đẻ ra từ logic nào.

**C — Một thứ, hai cách gọi**
- "toạ độ trên bản đồ" ⟺ **vector (embedding)** — cùng một thứ.
- **similarity search** ⟺ **nearest neighbor / NN search** — cùng một bài toán, hai tên. Đừng tìm "vì" ở đây.

**Xương sống:** (gần như không có nhân quả) khớp nghĩa = tìm điểm gần nhau trên bản đồ toạ độ = NN search.

---

## [3] Vector, dimension, embedding
> Chain này **gần như toàn nhóm B**. Học thuộc, đừng cố hiểu "vì sao".

**B — Ghi nhớ**
- **vector = danh sách số** `[0.12, -0.4, 0.9, ...]` — *định nghĩa*.
- **dimension = số phần tử trong vector** — *định nghĩa*.
- **embedding = vector do một model ML sinh ra** — *định nghĩa* (embedding ⟺ vector, chỉ khác ở "do model tạo").
- **text-embedding-3-small → 1536 chiều** — *con số + tên model*.

**Xương sống:** không có (thuần định nghĩa).

---

## [4] Ba metric đo độ giống
**A — Nhân quả**
- vector đã **normalize** về độ dài 1 **=>** **dot product = cosine** — *vì* cosine chỉ quan tâm hướng; khi độ dài = 1, phần độ dài trong công thức triệt tiêu, dot còn lại đúng bằng cosine.
- **Euclidean càng NHỎ càng giống** — *vì* nó là khoảng cách; khoảng cách nhỏ nghĩa là gần, gần nghĩa là giống (ngược chiều cosine/dot).

**B — Ghi nhớ**
- **cosine là metric mặc định NLP**, đo **GÓC**, giá trị **[-1, 1]**, gần 1 = giống — *quy ước + con số* (lý do "vì sao cosine" nằm ở chain [18]).
- công thức: cosine `∑AᵢBᵢ/(√∑Aᵢ²·√∑Bᵢ²)`, dot `∑AᵢBᵢ`, Euclidean `√∑(Aᵢ−Bᵢ)²` — *cú pháp/công thức*.

**Xương sống:** metric đo độ giống → cosine (góc) / dot (= cosine nếu chuẩn hoá) / Euclidean (khoảng cách, nhỏ = giống).

---

## [5] Ví dụ chạy tay cosine
> Chain minh hoạ. Con số là ví dụ (tính tay ra được), phần đáng nhớ là *kết luận*.

**A — Nhân quả**
- 0.997 > 0.281 **=>** "cún con" giống "chó" hơn "xe tải" — *vì* cosine cao hơn nghĩa là gần hơn.

**B — Ghi nhớ**
- cosine("cún con","chó") ≈ **0.997**; cosine("cún con","xe tải") ≈ **0.281** — *con số ví dụ* (tự tính được nhưng cứ nhớ như minh hoạ).

**Xương sống:** số cao hơn → giống hơn; máy "hiểu nghĩa" bằng số học, không cần từ khoá trùng.

---

## [6] Brute-force / exact search
**A — Nhân quả**
- quét **toàn bộ** DB **=>** 3 item ổn, 3 tỷ item "toang" — *vì* chi phí tỉ lệ thuận với N.
- **=>** phải dùng **ANN** — *vì* brute-force không scale.

**B — Ghi nhớ**
- quét hết = **brute-force / exact search** — *tên gọi*.
- độ phức tạp **O(N·d)** mỗi query — *công thức cần nhớ*.

**Xương sống:** quét hết → O(N·d) → N lớn thì chết → phải chuyển sang ANN.

---

## [7] Embedding sinh ra từ đâu + luật cùng model
**A — Nhân quả**
- vector từ model A và model B nằm trên **hai bản đồ khác nhau** **=>** query và data **PHẢI embed cùng một model** — *vì* mỗi model có không gian riêng; so sánh vector chéo model là so hai hệ toạ độ khác nhau → vô nghĩa.

**B — Ghi nhớ**
- **embedding model = mạng neural** học từ hàng tỷ ví dụ để "đặt thứ giống nhau gần nhau" — *định nghĩa*.
- sai luật cùng model = **lỗi #1** khiến RAG trả rác — *tên/nhấn mạnh*.

**Xương sống:** mỗi model = một bản đồ riêng → nên query + data phải cùng model, không thì rác.

---

## [8] Pipeline & 3 việc DB phải làm
> Chain **tổng hợp cấu trúc**, chủ yếu là checklist (B). Suy ra được từ các chain trước, nhưng "3 việc" đáng nhớ như danh sách.

**B — Ghi nhớ**
- pipeline: data thô → embedding model → vector → lưu (DB + index); query → **cùng model** → query vector → tìm NN → **top-k** — *quy trình cần nhớ*.
- DB phải làm 3 việc: **(1) lưu vector cùng document, (2) build index, (3) query top-k** — *checklist*.

**Xương sống:** không mới về nhân quả — chỉ là khung lắp ráp các mảnh đã có.

---

## [9] MongoDB `$vectorSearch`
> Chain **chủ yếu cú pháp (B)** với một mắt xích nhân quả ở cuối.

**A — Nhân quả**
- vector nằm **cùng chỗ** với dữ liệu vận hành (`price`, `category`) **=>** filter + semantic gộp trong **MỘT query**, không cần đồng bộ sang vector DB riêng — *vì* metadata và vector ở chung DB nên lọc và tìm nghĩa làm một lượt.

**B — Ghi nhớ**
- MongoDB dùng aggregation stage **`$vectorSearch`**, chạy **ANN** (nhanh) hoặc **ENN** (chính xác), cho phép **pre-filter** — *cú pháp/tên*.
- field cần: `index`, `path`, `queryVector`, `numCandidates`, `limit`, `filter` — *cú pháp*.
- lấy điểm qua `{"$meta": "vectorSearchScore"}` — *cú pháp*.

**Xương sống:** vector chung DB với metadata → lọc + tìm nghĩa trong một query.

---

## [10] MongoDB vector index (JSON definition)
> Chủ yếu **cú pháp (B)**.

**A — Nhân quả**
- `numDimensions` **PHẢI khớp** model (1536) — *vì* vector có số chiều cố định của model; index khai sai chiều thì hoặc lỗi hoặc trả rác.

**B — Ghi nhớ**
- index tạo **1 lần**, JSON, `type: "vector"` cần `numDimensions`; `similarity` chọn `cosine | euclidean | dotProduct`; thêm `type: "filter"` để pre-filter — *cú pháp*.

**Xương sống:** index khai đúng chiều + metric + filter field → nền cho `$vectorSearch`.

---

## [11] Cassandra 5.0 CQL
> Chủ yếu **cú pháp/fact (B)**.

**B — Ghi nhớ**
- **Cassandra 5.0** (2024) thêm **`VECTOR<FLOAT, N>`**, N = dimension model (1536) — *cú pháp + con số*.
- ANN chạy qua **SAI**; tạo index `CREATE INDEX ... USING 'sai' WITH similarity_function = cosine|dot_product|euclidean` — *cú pháp*.
- query `ORDER BY <col> ANN OF <vector> LIMIT k`; điểm qua `similarity_cosine/_dot_product/_euclidean` — *cú pháp*.

**⚠ Mắt xích bị nhảy**
- "**nên tạo index TRƯỚC khi load data**" — đây là **quy tắc thực hành**, không suy ra được từ bước trước trong chain. Nhớ như dữ kiện (lý do thật: build index sau khi đã nạp nhiều data thì tốn kém/rebuild).

**Xương sống:** không (thuần cú pháp).

---

## [12] `numCandidates` (núm vặn recall–speed của MongoDB)
**A — Nhân quả**
- `numCandidates` **cao** → duyệt nhiều node → **recall cao nhưng chậm**; **thấp** → nhanh nhưng **bỏ sót** — *vì* càng xét nhiều ứng viên càng ít sót kết quả đúng, nhưng tốn thời gian. Đây là **núm vặn recall–speed** kinh điển (xem Mẫu hình #1).

**B — Ghi nhớ**
- `numCandidates` = số ứng viên ANN khám phá — *định nghĩa*.
- rule of thumb: **`numCandidates ≈ 10–20 × limit`** — *con số/quy ước*.

**Xương sống:** nhiều ứng viên hơn → recall cao hơn, chậm hơn (và ngược lại).

---

## [13] Brute-force không scale → ANN → recall
**A — Nhân quả**
- 1.5 nghìn tỷ phép nhân/query **=>** không thể real-time **=>** chấp nhận **ANN** — *vì* exact quá đắt nên phải chấp nhận gần đúng.
- ANN **gần đúng** **=>** giá phải trả là **recall** — *vì* bỏ bớt phép so nên có thể sót → cần thước đo % sót.

**B — Ghi nhớ**
- **O(N·d)**; N=1 tỷ, d=1536 → **~1.5 nghìn tỷ** phép nhân — *công thức + con số*.
- **recall = % kết quả đúng ANN tìm được so với KNN thật** — *định nghĩa*.
- đời thực chấp nhận **recall 95–99%** — *con số/quy ước* ("98% mà 20ms" thắng "100% mà timeout").

**Xương sống:** exact quá đắt → dùng ANN gần đúng → đo chất lượng bằng recall → chấp nhận 95–99%.

---

## [14] HNSW (cơ chế)
**A — Nhân quả**
- greedy đi từ tầng cao (thưa) xuống tầng thấp (dày) **=>** **query time ~ O(log N)** — *vì* cấu trúc nhiều tầng như skip list, mỗi tầng cắt giảm không gian tìm kiếm theo cấp số.
- **=>** HNSW thống trị — *vì* O(log N) là nhanh nhất trong các họ ANN phổ biến.

**B — Ghi nhớ**
- **HNSW = mặc định MongoDB Atlas + nền ANN Cassandra 5.0** — *fact/tên*.
- cơ chế: **graph nhiều tầng** giống skip list; tầng trên thưa ("cao tốc"), dưới dày — *định nghĩa cơ chế*.

**Xương sống:** graph nhiều tầng + greedy → O(log N) → nên là mặc định.

---

## [15] Tham số HNSW
**A — Nhân quả**
- `m` (số edge/node) **cao** → **recall tốt hơn nhưng tốn RAM + build lâu** — *vì* nhiều edge = graph kết nối tốt hơn (ít sót) nhưng lưu nhiều pointer và dựng lâu hơn.
- `efConstruction` **cao** → **graph chất lượng hơn, recall tốt hơn, build lâu** — *vì* xét rộng hơn lúc dựng thì graph tốt hơn nhưng tốn thời gian build.

**B — Ghi nhớ**
- `m`: recall bão hoà ~**32**, **default ~16** — *con số* (điểm bão hoà là kết quả thực nghiệm, không suy ra được).
- `efConstruction`: **default ~100, production ~200** — *con số*.

**C — Một thứ, hai cách gọi**
- **`efSearch`** ⟺ **`numCandidates`** (MongoDB) — cùng một tham số query-time, hai tên.

**Xương sống:** `m` và `efConstruction` cao → recall cao hơn nhưng đắt hơn (đánh đổi build-time).

---

## [16] Greedy graph search (lõi HNSW)
**A — Nhân quả**
- chỉ mở rộng qua **HÀNG XÓM trong graph**, không quét toàn bộ DB **=>** chỉ thăm **~ef node** thay vì cả N **=>** **nguồn gốc O(log N)** — *vì* đi theo cạnh graph đến hàng xóm tốt hơn thì không cần chạm tới N vector; đây là lời giải thích cốt lõi "vì sao HNSW nhanh".
- tăng `ef` → recall lên, chậm hơn — *vì* thăm nhiều node hơn (cùng núm vặn với [12]).

**B — Ghi nhớ**
- build **kNN graph**: mỗi node nối tới **M node giống nó nhất** — *định nghĩa cơ chế*.

**Xương sống:** chỉ đi qua hàng xóm → thăm ~ef node thay vì N → đó là gốc của O(log N).

---

## [17] IVF (Inverted File Index)
**A — Nhân quả**
- query chỉ so với vector trong vài cluster gần nhất (`nprobe` cluster) **=>** nhanh hơn quét toàn bộ — *vì* bỏ qua đa số cluster.
- vector đúng nằm ở cluster **không được duyệt** **=>** **miss (recall giảm)** — *vì* cluster đó không được so.
- tăng `nprobe` → recall tăng, chậm hơn — *vì* duyệt nhiều cluster hơn (lại là núm vặn recall–speed).

**B — Ghi nhớ**
- **IVF = chia không gian thành cluster bằng k-means**, mỗi vector thuộc 1 cluster — *định nghĩa*.
- build **O(N)**, query **~O((N/số_cluster)·nprobe·d)** — *công thức*.

**Xương sống:** chia cluster → chỉ dò vài cluster gần → nhanh nhưng có thể miss → `nprobe` là núm vặn.

---

## [18] Chọn metric đúng (lỗi im lặng)
**A — Nhân quả**
- dùng metric khác với lúc train model **=>** **recall tụt** — *vì* model tối ưu hình học cho một metric (cosine/dot); dùng metric khác thì thước đo không khớp cách model bố trí vector.
- lỗi này **không báo lỗi** **=>** chỉ âm thầm trả kết quả tệ hơn — *vì* sai metric không gây crash, chỉ làm kết quả xấu đi. Đây là **lỗi im lặng** (Mẫu hình #2).

**B — Ghi nhớ**
- text embeddings (OpenAI, Cohere) thường train cho **cosine/dot product** → chọn theo model (thường **cosine**) — *fact/quy ước*.

**Xương sống:** metric lệch với lúc train → recall tụt, mà không crash → phải chọn metric theo model.

---

## [19] Cassandra internals (SAI / JVector)
> Chủ yếu **cơ chế/fact (B)**.

**A — Nhân quả**
- SAI gắn theo từng **SSTable** **=>** duy trì tự động khi flush/compaction, **không cần rebuild toàn cluster** — *vì* index cục bộ theo SSTable nên chỉ cập nhật phần thay đổi.

**B — Ghi nhớ**
- **SAI** (Storage-Attached Index) là nền cho vector index; thuật toán ANN trong SAI dựa trên **HNSW** — *fact/tên*.
- **DataStax (Astra/DSE) thay bằng JVector**, cảm hứng từ **DiskANN**, tối ưu index nằm trên **disk** thay vì bắt buộc RAM — *tên/fact*.
- cơ chế query: load **superset** ứng viên thoả predicate → sắp theo similarity → trả **top-`LIMIT`** — *cơ chế*.

**Xương sống:** SAI theo SSTable → tự bảo trì, không rebuild toàn cluster (phần còn lại là tên riêng cần nhớ).

---

## [20] Scale tỷ vector: RAM là bottleneck
**A — Nhân quả**
- HNSW muốn nhanh thì graph phải nằm trong **RAM** **=>** **bottleneck số 1 là RAM, không phải CPU** — *vì* toàn bộ vector + graph phải nạp RAM để đạt O(log N).
- 6+ TB RAM cực đắt **=>** cần các **đòn bẩy** để scale — *vì* chi phí RAM là rào cản chính.

**B — Ghi nhớ**
- 1 vector 1536 float32 = `1536 × 4 bytes` = **6.1 KB**; 1 tỷ vector ≈ **6.1 TB** — *con số* (float32 = 4 bytes là dữ kiện; phần nhân là số học).
- graph HNSW thêm **+50–100% RAM** — *con số*.

**Xương sống:** vector + graph phải trong RAM → RAM là nút thắt → RAM đắt → cần đòn bẩy giảm RAM.

---

## [21] Đòn bẩy #1: Quantization
> Chủ yếu **con số (B)**. Mắt xích nhân quả nằm ở nối với [20]: *vì RAM là bottleneck nên nén vector*.

**B — Ghi nhớ**
- **quantization = nén vector** (như nén JPEG: mất chút chi tiết, tiết kiệm khổng lồ) — *định nghĩa/analogy*.
- **scalar quantization (int8)** giảm RAM **~75%**, recall gần như giữ nguyên — *con số*.
- **binary quantization (int1)** giảm **~97%**, có **rescoring** tự động bù chính xác — *con số/tên*.
- ví dụ **6 TB → ~180 GB** — *con số*.

**Xương sống:** nén vector → cắt RAM 75–97% (đây là đòn bẩy #1 cho nút thắt RAM ở [20]).

---

## [22] Đòn bẩy #2 & #3: Sharding + Search Nodes
**A — Nhân quả**
- chia N vector qua nhiều shard **=>** query **fan-out** tới tất cả shard rồi **gộp top-k** — *vì* mỗi shard chỉ giữ một phần, phải hỏi hết rồi trộn kết quả.
- **Search Nodes** tách compute vector search khỏi **OLTP** **=>** **latency giảm ~60%** + scale độc lập — *vì* không còn tranh tài nguyên với tải giao dịch.

**B — Ghi nhớ**
- **sharding** = scale ngang; Cassandra distributed by design, MongoDB shard theo shard key — *tên/fact*.
- **Search Nodes** (MongoDB, GA); latency **~-60%** — *tên + con số*.

**Xương sống:** chia shard → fan-out + merge; tách compute khỏi OLTP → nhanh hơn, scale riêng.

---

## [23] Reliability: đổi model = index thành rác
**A — Nhân quả**
- embedding model đổi version **=>** vector cũ nằm ở **"bản đồ" khác** **=>** **toàn bộ index cũ thành rác** — *vì* model mới sinh không gian toạ độ khác; vector cũ và mới không so sánh được (cùng nguyên lý "cùng model" ở [7]).
- **=>** đây là **lỗi im lặng**: không crash, chỉ trả rác — *vì* hệ thống vẫn chạy, chỉ kết quả sai (Mẫu hình #2).

**B — Ghi nhớ**
- cách chống: **versioning embedding** + re-embed có kế hoạch; **fallback ENN/keyword** khi index build fail — *cách làm cần nhớ*.

**Xương sống:** đổi model → không gian đổi → index cũ thành rác (âm thầm) → phải versioning + re-embed.

---

## [24] Latency budget của RAG
**A — Nhân quả**
- LLM tốn vài trăm ms → giây **=>** vector search hiếm khi là nút thắt lớn nhất — *vì* nó nhanh hơn LLM một-hai bậc.
- **tail latency p99** mới giết trải nghiệm **=>** monitoring phải theo **p50/p95/p99** — *vì* trung bình đẹp vẫn có thể có đuôi chậm làm hỏng UX.

**B — Ghi nhớ**
- ngân sách: embed query **~30–80ms** + vector search **~10–50ms** + LLM **vài trăm ms → giây** — *con số*.
- **p50/p95/p99** = percentile latency cần theo dõi — *tên/con số*.

**Xương sống:** LLM là phần chậm nhất → vector search không phải nút thắt → nhưng p99 mới quan trọng → monitor percentile.

---

## [25] Khung trả lời system design (5 bước)
> Chain **thuần checklist (B)** — nó gói lại mọi thứ trên thành quy trình. Không có nhân quả mới; học thuộc trình tự.

**B — Ghi nhớ**
- **B1 Clarify** (QPS? recall 95/99%? update? filter?) → **B2 Pipeline** (ảnh → CLIP/ResNet → 512–1024 chiều → lưu+index, query **cùng model**) → **B3 Storage & index** (ước lượng dung lượng → quantization → HNSW O(log N) → pre-filter) → **B4 Scale** (shard, fan-out+merge, tách search nodes, cache) → **B5 Trade-off & failure** (chọn recall đạt p99, fallback, versioning, monitor) — *khung cần nhớ*.
- điểm ăn tiền: luôn nói **CON SỐ** + luôn nêu **trade-off có chủ đích** — *nguyên tắc*.

**Xương sống:** không (là khung tổng hợp, không phải chuỗi nhân quả mới).

---

# PHẦN 2 — CÁC MỤC TOÀN CỤC

## 7. XƯƠNG SỐNG TOÀN CỤC

Nối xương sống các chain thành **một mạch nhân quả duy nhất**. Nắm mạch này là dựng lại được ~80% tài liệu; phần còn lại (cú pháp, con số) chỉ là từ vựng treo lên khung.

> **unstructured nhiều → keyword chỉ khớp chữ, khớp nghĩa thất bại → cần khớp theo nghĩa = vector search → nghĩa = toạ độ trên "bản đồ", thứ giống nhau nằm gần nhau (embedding); mỗi model là một bản đồ riêng nên query + data phải CÙNG model → tìm thứ giống = tìm điểm gần nhất (NN search) → làm chính xác (brute-force) tốn O(N·d), N tỷ thì bất khả thi → chấp nhận gần đúng (ANN), đo chất lượng bằng recall (chấp nhận 95–99%) → ANN nhanh nhờ KHÔNG quét hết N: HNSW đi theo hàng xóm trong graph nhiều tầng (~O(log N)), IVF chỉ dò vài cluster → mọi thuật toán có một núm vặn recall–speed (numCandidates/efSearch/nprobe): duyệt nhiều hơn = recall cao hơn nhưng chậm hơn → ở quy mô tỷ vector, graph phải nằm trong RAM nên RAM là bottleneck → gỡ bằng đòn bẩy: quantization (nén), sharding (fan-out), tách search nodes khỏi OLTP → rủi ro chính là LỖI IM LẶNG (sai metric, đổi model → index rác): không crash, chỉ trả rác → chống bằng versioning + fallback + monitoring (recall offline, p50/p95/p99).**

Các mắt xích trên **suy ra được** — hiểu là đủ. Mọi thứ khác (cú pháp `$vectorSearch`/`VECTOR<FLOAT,N>`, con số 1536/6.1 TB/-75%, tên SAI/JVector/HNSW) là **từ vựng và số liệu treo lên khung này**.

---

## 8. MẪU HÌNH LẶP LẠI

Gom các chain nói **cùng một nguyên lý** dù tên khác nhau. Hiểu một lần, dùng cho nhiều chain — giảm hẳn số thứ phải học.

**Mẫu hình #1 — Núm vặn recall–speed (đánh đổi phủ vs nhanh)**
- Chain [12] `numCandidates`, [15] `m`/`efConstruction`/`efSearch`, [16] `ef`, [17] `nprobe`.
- *Vì sao là một:* mọi tham số này đều điều khiển **"xét bao nhiêu ứng viên"**. Xét nhiều hơn → ít bỏ sót (recall cao) nhưng chậm hơn. Đây là **một** núm vặn xuất hiện dưới nhiều tên ở nhiều thuật toán/DB.

**Mẫu hình #2 — Lỗi im lặng (không crash, chỉ trả rác)**
- Chain [18] sai metric, [23] đổi model → index rác; cộng bảng lỗi: dimension mismatch, dotProduct quên normalize, post-filter → 0 kết quả.
- *Vì sao là một:* tất cả đều **không báo lỗi**, hệ thống vẫn chạy, chỉ recall/kết quả âm thầm tệ đi. Nguy hiểm vì khó phát hiện → phải monitor recall offline, không đợi hệ thống "kêu".

**Mẫu hình #3 — "Cùng không gian embedding" (vector chỉ so được trong cùng bản đồ)**
- Chain [7] query + data cùng model, [23] đổi model = index rác, [10]/[11] `numDimensions`/N phải khớp model.
- *Vì sao là một:* vector chỉ có nghĩa **trong không gian của model sinh ra nó**. Trộn model khác / chiều khác = so hai hệ toạ độ khác nhau = vô nghĩa.

**Mẫu hình #4 — "Đừng chạm hết N" là nguồn gốc mọi tốc độ ANN**
- Chain [14]/[16] HNSW đi hàng xóm, [17] IVF dò vài cluster, [22] sharding fan-out.
- *Vì sao là một:* tất cả tăng tốc bằng cách **chỉ xét một phần nhỏ** thay vì toàn bộ database. Đây là ý tưởng gốc chung; các thuật toán chỉ khác ở *cách chọn* phần nhỏ đó.

**Mẫu hình #5 — "Nói con số + nêu trade-off"**
- Xuyên suốt, cô đọng ở [25]. Mọi quyết định (recall vs speed, RAM vs độ chính xác, exact vs approximate) đều là đánh đổi có chủ đích, kèm con số cụ thể.

---

## 9. NHÓM B GỘP LẠI — DANH SÁCH PHẢI HỌC THUỘC

Đây là phần **duy nhất** cần học thuộc (đã gộp cả từ các bảng/cheatsheet trong file gốc). Học như học từ vựng.

### 9.1 Con số
- **80–90%** dữ liệu doanh nghiệp là unstructured.
- **1536** chiều — `text-embedding-3-small` (OpenAI). Max **~8192** dims (cập nhật 2026).
- cosine range **[-1, 1]**; ví dụ chạy tay **0.997** (chó) vs **0.281** (xe tải).
- brute-force **O(N·d)**; 1 tỷ × 1536 ≈ **1.5 nghìn tỷ** phép nhân/query.
- recall chấp nhận **95–99%**.
- `numCandidates ≈ **10–20 × limit**`.
- HNSW `m`: bão hoà **~32**, default **~16**; `efConstruction`: default **~100**, production **~200**.
- 1 vector 1536 float32 = **6.1 KB**; 1 tỷ ≈ **6.1 TB**; graph HNSW **+50–100% RAM**.
- quantization: scalar int8 **~-75%**, binary int1 **~-97%**; ví dụ **6 TB → 180 GB**.
- Search Nodes: latency **~-60%**.
- latency budget: embed **30–80ms**, vector search **10–50ms**, LLM **vài trăm ms → giây**.
- Cassandra **5.0** ra **2024**.

### 9.2 Định nghĩa & tên gọi
- **unstructured / lexical (keyword) / semantic (vector)**.
- **vector = embedding** = danh sách số; **dimension** = số phần tử trong vector.
- **similarity search = nearest neighbor (NN) search**; **KNN** = exact NN; **ANN** = approximate NN.
- **recall** = % kết quả đúng ANN tìm được so với exact.
- **cosine** (góc) / **dot product** (tích vô hướng, = cosine nếu normalize) / **Euclidean L2** (khoảng cách, nhỏ = giống).
- **HNSW** (graph nhiều tầng, greedy, ~O(log N), mặc định MongoDB/Cassandra); **IVF** (cluster k-means, `nprobe`); tham số **`m` / `efConstruction` / `efSearch`(=`numCandidates`) / `nprobe`**.
- **quantization** (scalar/binary), **rescoring**.
- **sharding / fan-out / Search Nodes / OLTP**.
- **pre-filter** (lọc trong index) vs **post-filter** (lọc sau ANN, dễ ra 0 kết quả).
- **SAI** (Storage-Attached Index, theo SSTable, HNSW-based) / **JVector** (DiskANN-inspired, index trên disk).
- **ENN / Flat index** = brute-force của MongoDB.
- **RAG** = Retrieval-Augmented Generation. **p50/p95/p99** = percentile latency.

### 9.3 Cú pháp
- **MongoDB** `$vectorSearch` field: `index`, `path`, `queryVector`, `numCandidates`, `limit`, `filter`; điểm qua `{"$meta": "vectorSearchScore"}`.
- **MongoDB index JSON**: `type:"vector"` + `numDimensions` + `similarity: cosine|euclidean|dotProduct`; `type:"filter"`.
- **Cassandra**: `VECTOR<FLOAT, N>`; `CREATE INDEX ... USING 'sai' WITH similarity_function = cosine|dot_product|euclidean`; `ORDER BY <col> ANN OF <vector> LIMIT k`; `similarity_cosine/_dot_product/_euclidean`.
- **Công thức**: cosine `∑AᵢBᵢ/(√∑Aᵢ²·√∑Bᵢ²)`, dot `∑AᵢBᵢ`, Euclidean `√∑(Aᵢ−Bᵢ)²`.

---

## 10. BỘ CÂU HỎI "VÌ SAO" (luyện tái tạo — không kèm đáp án)

> **Cách luyện:** che toàn bộ tài liệu, trả lời bằng lời của mình. Chỗ nào ấp úng = **lỗ hổng cần đào**, không phải "chưa thuộc". Đi theo logic, đừng nhớ chữ.

1. Vì sao keyword search trả rỗng cho *"laptop nhẹ"* dù có sản phẩm nghĩa giống hệt?
2. Vì sao query và data bắt buộc phải embed bằng **cùng một** embedding model?
3. Vì sao khi vector đã normalize thì dot product bằng cosine?
4. Vì sao brute-force không dùng được ở quy mô tỷ vector — con số nào chứng minh?
5. Vì sao dùng ANN thì phải chấp nhận đánh đổi, và đại lượng nào đo cái giá đó?
6. Vì sao HNSW đạt ~O(log N)? (Mắt xích cốt lõi: nó *không* làm gì?)
7. Vì sao tăng `numCandidates`/`nprobe`/`ef` làm recall tăng nhưng chậm đi — và vì sao ba tham số này thực chất là một?
8. Vì sao ở quy mô tỷ vector, bottleneck là RAM chứ không phải CPU?
9. Vì sao quantization cắt được RAM tới ~97% mà recall gần như giữ nguyên (analogy nào)?
10. Vì sao sai metric hoặc đổi embedding model là "lỗi im lặng" — và vì sao lỗi im lặng nguy hiểm hơn lỗi crash?
11. Vì sao đổi version embedding model biến toàn bộ index cũ thành rác? (liên hệ với câu 2)
12. Vì sao trong RAG, vector search hiếm khi là nút thắt, nhưng vẫn phải monitor p99?
13. Vì sao đặt vector cùng chỗ với dữ liệu vận hành cho phép gộp filter + semantic trong một query?
14. Vì sao IVF có thể "miss" kết quả đúng, và tăng `nprobe` chống lại điều đó thế nào?
15. Nếu chỉ được nhớ MỘT nguyên lý để dựng lại cả tài liệu, đó là gì? (gợi ý: xem xương sống toàn cục)

---

## CHIẾN LƯỢC HỌC (ngắn)
- **Nhóm A:** tự hỏi "vì sao", hiểu là xong — đừng chép lại. Phần lớn tài liệu này là A.
- **Nhóm B:** học thuộc riêng như từ vựng (mục 9). Số lượng ít so với tổng.
- **Cách học đúng = tái tạo:** che bản gốc, tự dựng lại chuỗi theo logic (mục 10). Không chép nhiều lần.
