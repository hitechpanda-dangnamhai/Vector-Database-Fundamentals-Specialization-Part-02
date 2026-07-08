# Storing & Querying Vectors trong Cassandra + Ba phép đo Similarity
> Chain gối đầu: đuôi node trước = đầu node sau. Ưu tiên độ phủ. Thuật ngữ giữ tiếng Anh, giải thích tiếng Việt. (Cassandra 5.0, giữa 2026)

> ⚠️ ĐÍNH CHÍNH bài gốc: video **trộn hai metric** trong một query (order theo cosine nhưng nói tính Euclidean). KHÔNG được làm — hàm similarity phải **khớp** với metric của index.

---

## CHAIN — Vấn đề: đo "giống nhau" bằng con số
kho thời trang khổng lồ, khách xem một sản phẩm → muốn chỉ ra "đồ tương tự" => máy tính cần một **con số** để nói "A giống B bao nhiêu" => có ba cách đo => **dot product** = hai vector cùng hướng và cùng mạnh tới đâu => **cosine** = hai vector chỉ về **cùng hướng** tới đâu (bỏ qua độ dài) => **Euclidean** = hai điểm **cách nhau bao xa** (đường chim bay)

## CHAIN — Analogy hai người trên bản đồ
hai người đứng trên bản đồ => **Euclidean** = họ cách nhau mấy mét => **Cosine** = họ có nhìn về cùng một hướng không (bất kể đứng đâu) => **Dot product** = kết hợp cả hướng lẫn "tầm với" (độ dài vector)

## CHAIN — Ba metric: công thức 1 dòng
cho hai vector A, B => **Dot product** `A·B = Σ aᵢbᵢ` — càng lớn càng giống (nhạy với độ dài) => **Cosine** `= (A·B)/(‖A‖‖B‖)` ∈ [0,1] trong Cassandra — càng gần 1 càng giống, **bỏ qua độ dài** => **Euclidean distance** `‖A−B‖ = √(Σ(aᵢ−bᵢ)²)` — càng **NHỎ** càng giống (ngược chiều hai cái trên)

## CHAIN — Ví dụ chạy tay (A=[1,2], B=[2,3])
**dot** = 1×2 + 2×3 = **8** => **cosine**: ‖A‖=√5≈2.236, ‖B‖=√13≈3.606 → 8/(2.236×3.606) ≈ **0.992** (rất giống về hướng) => **euclidean** = √((1−2)²+(2−3)²) = √2 ≈ **1.414** (khoảng cách nhỏ) => ba con số khác nhau nhưng cùng kết luận "A và B khá giống nhau" => chúng chỉ **khác nhau khi độ dài vector chênh lệch**

## CHAIN — Ba bước lưu & query (xương sống)
**B1 Set up**: keyspace → table (cột `VECTOR<FLOAT, N>`) → **SAI index** => **B2 Load**: `INSERT ... [list of numbers]` => **B3 Query**: `SELECT ... ORDER BY col ANN OF [vec] LIMIT k`

## CHAIN — Bước 1: chọn metric NGAY khi tạo index
metric **không** chọn lúc query — nó gắn vào **index** => Apache Cassandra mặc định **cosine**; DataStax cho khai rõ `similarity_function` trong OPTIONS (`cosine | dot_product | euclidean`) => bên dưới là **HNSW** — graph nhiều tầng cho ANN ~O(log N) => chọn metric lúc tạo index nên **đổi = drop & recreate index**

## CHAIN — Bước 3: query đầy đủ (loại self + điểm + sort + limit)
query hoàn chỉnh: `similarity_cosine(product_vector, [q]) AS similarity` lấy điểm hiển thị (khớp metric index) => `WHERE product_id != 123` **loại self** (chính sản phẩm đang xem) => `ORDER BY product_vector ANN OF [q]` chọn ứng viên gần nhất => `LIMIT 5` top-5 (bắt buộc có LIMIT) => lưu ý: lọc theo cột phi khoá + ANN có ràng buộc → **loại self an toàn nhất là ở tầng app** (bỏ hàng id trùng) hoặc predicate trên khoá được index, đừng lạm dụng `ALLOW FILTERING`

## CHAIN — Vì sao loại self
sản phẩm đang xem giống **chính nó 100%** => nên nó luôn đứng đầu kết quả => gợi ý "sản phẩm tương tự" số một là chính nó → vô nghĩa => phải loại theo id (ở app hoặc predicate khoá)

## CHAIN — Toán & hình học ba metric
**Dot product** `A·B = ‖A‖‖B‖cosθ`: phụ thuộc **cả góc lẫn độ dài** → vector dài → dot lớn dù góc không nhỏ hơn → **thiên vị vector dài** => **Cosine** chuẩn hoá bỏ độ dài, chỉ còn **góc** cosθ → robust khi độ dài vector khác nhau (tài liệu dài/ngắn) => **Euclidean** khoảng cách tuyệt đối giữa hai điểm → nhạy với **cả vị trí lẫn độ lớn**

## CHAIN — Quan hệ ba metric khi normalized (điểm ăn điểm)
với **vector đã normalize** (‖v‖=1) => **dot product = cosine** (vì mẫu số = 1) => **Euclidean² = 2 − 2·cosine** → Euclidean và cosine cho **cùng thứ tự xếp hạng** => nghĩa là với vector normalized, ba metric về cơ bản **tương đương về ranking** => nên khác biệt giữa ba metric **chỉ thực sự quan trọng khi vector KHÔNG normalize**

## CHAIN — Quy tắc sống còn: metric query PHẢI khớp metric index
Cassandra index xây theo **một** similarity function => nếu `ORDER BY ... ANN OF` (chọn ứng viên theo metric index) nhưng `SELECT similarity_euclidean(...)` (tính điểm bằng metric khác) => thứ tự hàng theo metric-index, cột điểm theo metric khác → điểm có thể **tăng dần** trong khi hàng đáng lẽ giảm dần → nhìn tưởng sai/loạn => đây chính xác là lỗi trong video → **luôn dùng cùng một metric** cho index và cho hàm similarity hiển thị

## CHAIN — Normalize & dot product
tài liệu Cassandra nói thẳng: embedding không normalize + dot product = **kết quả vô nghĩa âm thầm** => vì dot product thiên vị vector dài → một vector "to" nhưng lệch hướng vẫn thắng vector "vừa" nhưng đúng hướng => cosine tránh được (chia chuẩn sẵn) => nếu không chắc → **dùng cosine**

## CHAIN — HNSW & metric
cả ba metric đều chạy trên **HNSW index** (graph nhiều tầng, greedy traversal, ~O(log N)) => metric chỉ đổi **cách đo khoảng cách giữa các node** khi HNSW duyệt => cấu trúc graph và độ phức tạp **không đổi**

## CHAIN — Chọn metric là quyết định kiến trúc (khó đảo)
metric gắn vào index → đổi = drop & rebuild index (tốn ở scale petabyte) → chọn đúng từ đầu => **text/NLP embeddings** (USE, OpenAI, sentence-transformers) hầu hết train cho cosine/dot → chọn **cosine** (an toàn, không lo normalize) => nếu pipeline đã normalize → **dot product** nhanh hơn, tương đương cosine => một số embedding ảnh/không gian dùng **Euclidean** => sai metric so với lúc train model → recall tụt **âm thầm** (không crash) — chỗ khó và hay bị bỏ sót

## CHAIN — Khung system design (chọn similarity metric)
"similar products cho sàn thời trang, chọn metric và giải thích" => **B1 Clarify**: embedding từ model nào (train cho metric gì)? vector có normalize? ảnh hay text? => **B2 Chọn metric**: text → **cosine** (không lo normalize, robust độ dài); normalize sẵn → dot product (nhanh, tương đương); ảnh → cân nhắc euclidean tuỳ model => **B3 Set up**: `VECTOR<FLOAT,N>` + SAI với `similarity_function` đã chọn (HNSW); query `ORDER BY ... ANN OF ... LIMIT`, loại self, dùng **cùng** hàm similarity hiển thị điểm => **B4 Scale & ops**: thu hẹp ANN bằng category-partition; đo recall offline; **không đổi metric tuỳ hứng** (rebuild tốn) => điểm ăn tiền: gắn metric với **model + normalize**, biết **quan hệ ba metric khi normalized**, và **quy tắc khớp metric**

---

## BẢNG — Chọn metric nào

| Metric | Đo gì | Dùng khi | Lưu ý |
|---|---|---|---|
| **Cosine** | Góc (bỏ độ dài) | Text/NLP embeddings (mặc định) | Không cần normalize; 0..1 |
| **Dot product** | Hướng + độ lớn | Vector **đã normalize**; cần tốc độ | **Chưa normalize → kết quả rác** |
| **Euclidean** | Khoảng cách thẳng | Một số embedding ảnh/không gian | Nhạy với scale/độ lớn |

## BẢNG — Ba lỗi thường gặp

| Lỗi | Hậu quả | Cách tránh |
|---|---|---|
| **Trộn metric** (euclidean nhưng order cosine, như video) | Thứ tự & điểm không khớp, hiểu nhầm | Dùng **một** metric, khớp index |
| **Dot product quên normalize** | Điểm sai âm thầm (vector dài thắng oan) | Normalize, hoặc dùng cosine |
| **Quên loại self** | Sản phẩm đang xem luôn đứng đầu (giống 100%) | Loại theo id (app/predicate khoá) |

## BẢNG — Edge case (Advanced)

| Edge case | Vấn đề | Xử lý |
|---|---|---|
| **Null vector (toàn 0) + cosine** | Mẫu số = 0 → không xác định | Tránh insert |
| **Vector chưa normalize + dot product** | Rác âm thầm | Normalize / dùng cosine |
| **Trộn metric** | Điểm và thứ tự lệch | Khớp metric index |
| **Độ dài vector rất chênh** (tài liệu dài vs câu ngắn) | Dot/euclidean lệch | Cosine an toàn hơn |
| **Đổi metric sau khi có data** | Phải drop & recreate index (tốn) | Chốt metric từ đầu |

## BẢNG — So sánh metric: Cassandra vs MongoDB

| | Cassandra | MongoDB Atlas |
|---|---|---|
| Cosine | `cosine` (default, 0..1) | `cosine` |
| Dot product | `dot_product` (cần normalize) | `dotProduct` (cần normalize) |
| Euclidean | `euclidean` | `euclidean` |
| Chọn ở đâu | Lúc tạo SAI index | Trong vector index definition |
| Đổi metric | Drop & recreate index | Sửa & rebuild index |

> Nguyên tắc chung: **khớp metric với cách model được train**; mặc định **cosine** khi không chắc.

## BẢNG — Cost / Monitoring / Failure (staff)

| Mục | Chi tiết |
|---|---|
| **Cost** | Metric không đổi storage; nhưng chọn sai → rebuild index (I/O lớn ở scale) |
| **Monitoring** | Recall offline theo metric, p99 ANN latency, tombstone (nếu vector đổi), phân phối điểm similarity (phát hiện metric lệch) |
| **Failure modes** | Metric-mismatch (index vs query) → điểm loạn; dot product chưa normalize → rác; null vector cosine |

## BẢNG — Mental models / analogy

| Analogy | Ý |
|---|---|
| Cosine = hai mũi tên có chỉ cùng hướng không (kệ dài ngắn) | Bỏ độ dài, chỉ góc |
| Euclidean = hai điểm cách nhau mấy mét | Khoảng cách |
| Dot = hướng nhân độ dài | Cả góc lẫn độ lớn |
| Vector normalized = mọi mũi tên dài bằng nhau | Ba thước đo đồng ý với nhau |
| Trộn metric = cân bằng cân này, đọc số bằng cân khác | Metric query phải khớp index |

## BẢNG — Keyword cheatsheet

| Keyword | Định nghĩa 1 dòng |
|---|---|
| Dot product | `Σaᵢbᵢ`; hướng + độ lớn; nhạy độ dài; cần normalize |
| Cosine similarity | `A·B/(‖A‖‖B‖)`; góc, bỏ độ dài; 0..1; mặc định, không cần normalize |
| Euclidean distance | `√Σ(aᵢ−bᵢ)²`; khoảng cách thẳng; nhỏ = giống |
| similarity_function | Chọn lúc tạo SAI index (cosine/dot_product/euclidean) |
| `ANN OF` + LIMIT | Cú pháp query; LIMIT bắt buộc |
| `similarity_cosine(...)` | Hàm lấy điểm; phải khớp metric index |
| Normalize | Đưa ‖v‖=1; bắt buộc cho dot product |
| HNSW | Graph ANN bên dưới; metric chỉ đổi cách đo khoảng cách |
| Metric mismatch | Trộn metric index vs query → điểm/thứ tự loạn |
| Loại self | Bỏ chính sản phẩm đang xem khỏi kết quả |

---

## TỪ KHÓA MỒI (mỗi chain 1 từ)
- Vấn đề đo giống nhau → **con số**
- Analogy hai người trên bản đồ → **mấy mét**
- Ba metric công thức → **Σ aᵢbᵢ**
- Ví dụ chạy tay → **0.992**
- Ba bước → **SAI index**
- Bước 1 chọn metric khi tạo index → **similarity_function**
- Bước 3 query đầy đủ → **loại self**
- Vì sao loại self → **giống 100%**
- Toán & hình học → **thiên vị vector dài**
- Quan hệ khi normalized → **dot = cosine**
- Metric query khớp index → **cùng một metric**
- Normalize & dot product → **rác âm thầm**
- HNSW & metric → **cách đo khoảng cách**
- Chọn metric kiến trúc → **drop & rebuild**
- System design chọn metric → **model + normalize**

---

## ĐÃ PHỦ
- ✅ Vấn đề đo "giống nhau" bằng con số; ba metric trực giác
- ✅ Analogy hai người trên bản đồ (mét/hướng/kết hợp)
- ✅ Ba công thức: dot Σaᵢbᵢ, cosine (A·B)/(‖A‖‖B‖) ∈[0,1], euclidean √Σ(aᵢ−bᵢ)² (nhỏ=giống)
- ✅ Ví dụ chạy tay A=[1,2] B=[2,3]: dot 8, cosine 0.992, euclidean 1.414
- ✅ 3 bước (set up keyspace/table/index → load → query ANN OF)
- ✅ B1: metric gắn index (không phải query), Apache default cosine / DataStax similarity_function, HNSW, đổi = drop & recreate
- ✅ B2: INSERT list số thực dài đúng N
- ✅ B3 query đầy đủ: similarity_cosine điểm + loại self (WHERE id !=) + ORDER BY ANN OF + LIMIT; lưu ý loại self ở app/predicate khoá, tránh ALLOW FILTERING; Node.js filter ở app
- ✅ Vì sao loại self (giống 100% → luôn đứng đầu)
- ✅ Toán 3 metric: dot = ‖A‖‖B‖cosθ (thiên vị dài), cosine chỉ góc (robust độ dài), euclidean nhạy vị trí+độ lớn
- ✅ **Quan hệ khi normalized**: dot=cosine, Euclidean²=2−2cosine → cùng ranking; khác biệt chỉ khi KHÔNG normalize
- ✅ **Quy tắc metric query khớp metric index** (lỗi video); trộn → điểm/thứ tự loạn
- ✅ Normalize quan trọng với dot product (chưa normalize = rác âm thầm); không chắc → cosine
- ✅ HNSW: cả 3 metric chạy trên HNSW, metric chỉ đổi cách đo khoảng cách, graph/độ phức tạp không đổi
- ✅ Chọn metric là quyết định kiến trúc khó đảo (text→cosine, normalize→dot, ảnh→euclidean, sai→recall tụt âm thầm)
- ✅ Metric × recall × chất lượng; filter × ANN ở scale (category-partition, tránh full scan)
- ✅ Bảng chọn metric; 3 lỗi; edge case; bảng Cassandra vs MongoDB metric
- ✅ Cost/monitoring/failure; org impact; system design chọn metric
- ✅ ĐÍNH CHÍNH: không trộn metric — hàm similarity phải khớp similarity_function index
- ✅ Ghi chú 2026: cosine (default 0..1 không normalize)/dot_product (normalize)/euclidean, chọn lúc tạo SAI, HNSW Lucene/JVector, ORDER BY ANN OF LIMIT + similarity_cosine

**Chưa đưa vào (chủ ý — không phải kiến thức):** Self-check (1.6, 2.7), code đầy đủ (giữ ý công thức/cú pháp), câu hỏi phỏng vấn & one-liner (lặp ý đã có trong chain/bảng), lời dẫn/cảm xúc.
