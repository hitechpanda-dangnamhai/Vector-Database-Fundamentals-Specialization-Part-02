# Phân tích chain — Storing & Querying Vectors trong Cassandra + Ba phép đo Similarity

> Mục tiêu: tách chỗ **SUY RA ĐƯỢC** (hiểu "vì sao" là đủ) khỏi chỗ **PHẢI THUỘC** (định nghĩa / con số / công thức / cú pháp). File gốc có 15 chain + nhiều bảng (bảng = nhóm B soạn sẵn, đã gộp vào mục 9).
>
> *File thứ 9 của series. Đây là **bài đào sâu về METRIC** (dot / cosine / euclidean) — làm rõ phần mà file 1/3/4/7 chỉ chạm qua. Điểm đắt nhất & MỚI: chứng minh **ba metric hội tụ về cùng ranking khi vector đã normalize**, nên khác biệt CHỈ quan trọng khi KHÔNG normalize.*
>
> *File gốc có 1 đính chính (đã phản ánh): video **trộn hai metric** trong một query (order theo cosine nhưng tính euclidean) — SAI; hàm similarity phải **khớp** metric của index.*

---

# PHẦN 1 — PHÂN TÍCH TỪNG CHAIN

## [1] Vấn đề: đo "giống nhau" bằng con số
> Chủ yếu **định nghĩa (B)**.

**B — Ghi nhớ**
- máy cần một **con số** nói "A giống B bao nhiêu"; có ba cách đo: **dot product** (cùng hướng + cùng mạnh tới đâu) / **cosine** (cùng hướng tới đâu, bỏ độ dài) / **Euclidean** (cách nhau bao xa) — *định nghĩa ba metric*.

**Xương sống:** cần một con số đo độ giống → ba lựa chọn: dot / cosine / euclidean.

---

## [2] Analogy hai người trên bản đồ
> Chain **thuần analogy (B)**.

**B — Ghi nhớ**
- **Euclidean** = cách nhau mấy mét; **Cosine** = nhìn về cùng hướng không (bất kể đứng đâu); **Dot product** = kết hợp hướng lẫn "tầm với" (độ dài) — *analogy*.

**Xương sống:** không (analogy).

---

## [3] Ba metric: công thức 1 dòng
> Chủ yếu **công thức (B)**.

**B — Ghi nhớ**
- **Dot** `A·B = Σ aᵢbᵢ` (càng lớn càng giống, nhạy độ dài); **Cosine** `(A·B)/(‖A‖‖B‖) ∈ [0,1]` trong Cassandra (gần 1 càng giống, bỏ độ dài); **Euclidean** `‖A−B‖ = √(Σ(aᵢ−bᵢ)²)` (càng **NHỎ** càng giống, ngược chiều) — *công thức cần nhớ*.

**Xương sống:** dot Σaᵢbᵢ / cosine (chia chuẩn, 0..1) / euclidean khoảng cách (nhỏ = giống).

---

## [4] Ví dụ chạy tay (A=[1,2], B=[2,3])
**A — Nhân quả**
- ba con số khác nhau (dot 8, cosine 0.992, euclidean 1.414) nhưng **cùng kết luận** "A và B khá giống" **=>** chúng chỉ **khác nhau khi độ dài vector chênh lệch** — *vì* với vector "bình thường" ba thước đo đồng thuận; phân kỳ chỉ xảy ra khi độ dài chênh (báo trước [10]).

**B — Ghi nhớ**
- dot = **8**; cosine ≈ **0.992**; euclidean = √2 ≈ **1.414** — *con số ví dụ (tính tay ra được)*.

**Xương sống:** ba metric cho cùng kết luận trên ví dụ thường; chỉ phân kỳ khi độ dài chênh.

---

## [5] Ba bước lưu & query (xương sống)
> Chain **checklist (B)** — xương sống của file.

**B — Ghi nhớ**
- **B1 Set up** (keyspace → table `VECTOR<FLOAT, N>` → **SAI index**) → **B2 Load** (`INSERT ... [list of numbers]`) → **B3 Query** (`SELECT ... ORDER BY col ANN OF [vec] LIMIT k`) — *khung*.

**Xương sống:** set up (table + SAI) → load (INSERT list số) → query (ANN OF LIMIT).

---

## [6] Bước 1: chọn metric NGAY khi tạo index
**A — Nhân quả**
- metric **gắn vào index**, không chọn lúc query **=>** đổi = **drop & recreate** index — *vì* index được xây theo một metric cụ thể (recap file 7).

**B — Ghi nhớ**
- Apache Cassandra mặc định **cosine**; DataStax khai `similarity_function` trong OPTIONS (`cosine | dot_product | euclidean`); bên dưới là **HNSW** (~O(log N)) — *cú pháp/tên*.

**Xương sống:** metric chọn lúc tạo index (không phải query); đổi = drop & recreate.

---

## [7] Bước 3: query đầy đủ (loại self + điểm + sort + limit)
**A — Nhân quả**
- lọc theo cột **phi khoá** + ANN có ràng buộc **=>** loại self **an toàn nhất ở tầng app** (hoặc predicate trên khoá được index) — *vì* Cassandra hạn chế filter cột phi khoá; làm ở app tránh `ALLOW FILTERING`.

**B — Ghi nhớ**
- query hoàn chỉnh: `similarity_cosine(product_vector, [q]) AS similarity` (khớp metric index) + `WHERE product_id != 123` (loại self) + `ORDER BY product_vector ANN OF [q]` + `LIMIT 5` (bắt buộc) — *cú pháp*.

**Xương sống:** query = similarity (cùng metric index) + loại self + ANN OF + LIMIT; loại self nên làm ở app.

---

## [8] Vì sao loại self
**A — Nhân quả**
- sản phẩm đang xem giống **chính nó 100%** **=>** luôn đứng đầu kết quả **=>** gợi ý "tương tự" số một là chính nó → vô nghĩa **=>** phải loại theo id — *vì* query vector = chính vector sản phẩm, similarity với chính nó là cực đại.

**Xương sống:** query vector = chính sản phẩm → nó giống nó 100% → đứng đầu → phải loại theo id.

---

## [9] Toán & hình học ba metric
**A — Nhân quả**
- **Dot** `A·B = ‖A‖‖B‖cosθ`: phụ thuộc **cả góc lẫn độ dài** **=>** vector dài → dot lớn dù góc không nhỏ hơn **=>** **thiên vị vector dài** — *vì* công thức có thừa số độ dài, đẩy dot lên bất kể hướng.
- **Cosine** chuẩn hoá bỏ độ dài, chỉ còn **góc** cosθ **=>** robust khi độ dài vector khác nhau (tài liệu dài/ngắn) — *vì* loại bỏ thừa số độ dài.
- **Euclidean** = khoảng cách tuyệt đối **=>** nhạy với **cả vị trí lẫn độ lớn** — *vì* đo hiệu tọa độ, chịu ảnh hưởng cả hai.

**Xương sống:** dot = ‖A‖‖B‖cosθ (thiên vị dài); cosine chỉ góc (robust độ dài); euclidean nhạy cả vị trí lẫn độ lớn.

---

## [10] Quan hệ ba metric khi normalized (điểm ăn điểm) *(gem của file)*
**A — Nhân quả**
- với vector **normalize** (‖v‖=1) **=>** **dot product = cosine** — *vì* mẫu số `‖A‖‖B‖ = 1`, cosine = dot.
- **=>** **Euclidean² = 2 − 2·cosine** → Euclidean và cosine cho **cùng thứ tự xếp hạng** — *vì* Euclidean là hàm đơn điệu (giảm) của cosine, nên xếp hạng trùng (ngược chiều).
- **=>** với vector normalized, **ba metric tương đương về ranking** **=>** khác biệt **CHỈ thực sự quan trọng khi vector KHÔNG normalize** — *kết luận tổng hợp*.

**B — Ghi nhớ**
- công thức chốt: `Euclidean² = 2 − 2·cosine` (khi normalized) — *công thức đáng nhớ*.

**Xương sống:** normalize → dot=cosine, Euclidean²=2−2cosine → ba metric cùng ranking → khác biệt chỉ quan trọng khi KHÔNG normalize.

---

## [11] Quy tắc sống còn: metric query PHẢI khớp metric index *(đính chính)*
**A — Nhân quả**
- `ORDER BY ... ANN OF` chọn ứng viên theo **metric-index**, nhưng `SELECT similarity_euclidean(...)` tính điểm bằng **metric khác** **=>** thứ tự **hàng** theo một thước, cột **điểm** theo thước khác → điểm có thể tăng dần trong khi hàng đáng lẽ giảm dần → **nhìn tưởng loạn/sai** — *vì* hai bước dùng hai thước đo khác nhau, mâu thuẫn thị giác. Đây chính là lỗi trong video.

**B — Ghi nhớ**
- **luôn dùng cùng một metric** cho index và cho hàm similarity hiển thị — *nguyên tắc sống còn*.

**Xương sống:** ANN OF sắp theo metric-index; hàm điểm phải cùng metric, không thì hàng và điểm lệch nhau → loạn.

---

## [12] Normalize & dot product
> Recap [9] + lỗi im lặng.

**A — Nhân quả**
- embedding **không normalize** + dot product **=>** **kết quả vô nghĩa âm thầm** — *vì* dot thiên vị vector dài → một vector "to" nhưng lệch hướng vẫn thắng vector "vừa" đúng hướng. Cosine tránh được (chia chuẩn sẵn).

**B — Ghi nhớ**
- không chắc → **dùng cosine** — *nguyên tắc*.

**Xương sống:** dot chưa normalize = rác âm thầm (vector to lệch hướng thắng oan) → không chắc thì cosine.

---

## [13] HNSW & metric *(đừng nhầm: metric ⊥ thuật toán)*
**A — Nhân quả**
- cả ba metric đều chạy trên **HNSW index** **=>** metric chỉ đổi **cách đo khoảng cách giữa các node** khi HNSW duyệt **=>** cấu trúc graph và độ phức tạp **KHÔNG đổi** — *vì* HNSW là cấu trúc điều hướng; metric chỉ là hàm tính "gần" tại mỗi bước, không thay đổi topology hay ~O(log N).

**Xương sống:** metric ⊥ HNSW — đổi metric chỉ đổi cách đo khoảng cách, không đổi cấu trúc/độ phức tạp graph.

---

## [14] Chọn metric là quyết định kiến trúc (khó đảo)
**A — Nhân quả**
- metric gắn index → đổi = drop & rebuild (tốn ở petabyte) **=>** chọn đúng từ đầu — *vì* rebuild toàn bộ rất đắt ở quy mô lớn.
- **text/NLP** (USE, OpenAI, sentence-transformers) hầu hết train cho cosine/dot **=>** chọn **cosine** (an toàn, không lo normalize) — *vì* khớp cách model train, khỏi lo chuẩn hoá.
- pipeline **đã normalize** → **dot product** nhanh hơn, tương đương cosine ([10]); một số embedding **ảnh** → **Euclidean**.
- sai metric so với lúc train **=>** recall tụt **âm thầm** (không crash) — *vì* sai hình học, không sai cú pháp (lỗi im lặng).

**B — Ghi nhớ**
- mapping: text→**cosine**, normalize→**dot**, ảnh→**euclidean** — *cần nhớ*.

**Xương sống:** metric là quyết định kiến trúc khó đảo → chọn theo model+normalize (text cosine, normalize dot, ảnh euclidean); sai = recall tụt âm thầm.

---

## [15] Khung system design (chọn similarity metric)
> Chain **thuần checklist (B)**.

**B — Ghi nhớ**
- **B1 Clarify** (model train cho metric gì? normalize? ảnh/text?) → **B2 Chọn metric** (text→cosine; normalize→dot; ảnh→euclidean tuỳ model) → **B3 Set up** (`VECTOR<FLOAT,N>` + SAI với `similarity_function`; query `ORDER BY ... ANN OF ... LIMIT`, loại self, **cùng** hàm similarity) → **B4 Scale & ops** (category-partition thu hẹp ANN; recall offline; **không đổi metric tuỳ hứng**) — *khung*.
- điểm ăn tiền: gắn metric với **model + normalize**, biết **quan hệ ba metric khi normalized**, và **quy tắc khớp metric** — *nguyên tắc*.

**Xương sống:** không (khung tổng hợp).

---

# PHẦN 2 — CÁC MỤC TOÀN CỤC

## 7. XƯƠNG SỐNG TOÀN CỤC

> **cần một con số đo "A giống B bao nhiêu" → ba metric: dot (hướng × độ lớn), cosine (chỉ góc, bỏ độ dài), euclidean (khoảng cách) → công thức + ví dụ chạy tay cho cùng kết luận "khá giống", chỉ phân kỳ khi độ dài chênh → 3 bước: set up (VECTOR + SAI index) → load (INSERT list số) → query (`ORDER BY col ANN OF [vec] LIMIT k`) → metric CHỌN LÚC TẠO INDEX (không phải query), đổi = drop & recreate → query đầy đủ: dùng cùng similarity function để lấy điểm + LOẠI SELF (sản phẩm giống chính nó 100% → luôn đứng đầu) + ANN OF + LIMIT → toán/hình học: dot = ‖A‖‖B‖cosθ nên THIÊN VỊ vector dài; cosine chuẩn hoá chỉ còn góc; euclidean nhạy cả vị trí lẫn độ lớn → ĐIỂM MẤU CHỐT: với vector NORMALIZE, dot = cosine và Euclidean²=2−2cosine → ba metric TƯƠNG ĐƯƠNG VỀ RANKING → khác biệt CHỈ quan trọng khi KHÔNG normalize → QUY TẮC SỐNG CÒN: metric query PHẢI khớp metric index (trộn = thứ tự/điểm loạn) → dot chưa normalize = rác âm thầm → không chắc dùng cosine → metric chỉ đổi cách đo khoảng cách, KHÔNG đổi cấu trúc HNSW → chọn metric là quyết định kiến trúc khó đảo: text→cosine, normalize→dot, ảnh→euclidean, sai = recall tụt âm thầm.**

Các mắt xích trên **suy ra được**. Mọi thứ khác (công thức Σaᵢbᵢ / Euclidean²=2−2cosine, cú pháp `similarity_cosine`/`ANN OF`, con số ví dụ 8/0.992/1.414) là **công thức và cú pháp treo lên khung**.

---

## 8. MẪU HÌNH LẶP LẠI

**Mẫu hình #1 — Ba metric hội tụ khi normalized** *(gem của file, làm sâu file 1 chain 4)*
- [1–4], [9], [10], [12], [14].
- *Vì sao là một:* toàn bộ câu chuyện metric quy về một điểm — khi vector `‖v‖=1` thì dot=cosine và Euclidean²=2−2cosine, ba thước đo **cùng ranking**. Hệ quả thực dụng: nếu đã normalize thì **chọn metric ít quan trọng**; khác biệt chỉ nổi lên khi **không** normalize (khi đó dot thiên vị vector dài).

**Mẫu hình #2 — Lỗi im lặng (metric)** *(recap + biến thể mismatch)*
- [11] trộn metric (điểm/thứ tự loạn), [12] dot chưa normalize (rác), [14] sai metric so với train (recall tụt).
- *Vì sao là một:* đều **không crash**, chỉ cho kết quả loạn/tệ → phải đo (recall offline, xem phân phối điểm).

**Mẫu hình #3 — Metric ⊥ thuật toán (đừng nhầm)** *(echo file 3 chain 7: ANN≠metric)*
- [13]: metric chỉ đổi *cách đo khoảng cách*, không đổi cấu trúc/độ phức tạp HNSW.
- *Vì sao đáng nhớ:* "chọn thuật toán tìm nhanh" và "chọn thước đo giống" là **hai trục độc lập** — đúng như file 3 phân biệt ANN (thuật toán) với cosine (metric).

**Mẫu hình #4 — Chọn lúc tạo index, đổi = rebuild (quyết định khó đảo)** ([6], [14], recap file 7).

**Mẫu hình #5 — "Search trước, xử lý sau" + ràng buộc filter phi khoá Cassandra** ([7], [8]: loại self ở tầng app).

**Mẫu hình #6 — Con số + trade-off + gắn model/normalize** ([15]).

**Điểm MỚI đáng ghim riêng:**
- **Loại self** ([8]): query-by-example luôn trả chính nó (giống 100%) → phải bỏ theo id. Nhỏ nhưng thực dụng, chưa gặp ở file trước.
- **Euclidean² = 2 − 2·cosine** ([10]): công thức chứng minh hội tụ ranking.

---

## 9. NHÓM B GỘP LẠI — DANH SÁCH PHẢI HỌC THUỘC

Gộp cả từ các bảng trong file gốc.

### 9.1 Công thức & con số
- **Dot** `A·B = Σ aᵢbᵢ` = `‖A‖‖B‖cosθ`.
- **Cosine** `(A·B)/(‖A‖‖B‖) ∈ [0,1]` (Cassandra).
- **Euclidean** `√(Σ(aᵢ−bᵢ)²)` (nhỏ = giống).
- khi normalized: **dot = cosine**; **Euclidean² = 2 − 2·cosine**.
- ví dụ A=[1,2], B=[2,3]: dot **8**, cosine ≈ **0.992**, euclidean √2 ≈ **1.414**.
- `similarity_cosine` trả **0..1**.

### 9.2 Định nghĩa & tên gọi
- **dot product** (hướng + độ lớn; nhạy độ dài; cần normalize) / **cosine** (góc, bỏ độ dài; 0..1; không cần normalize) / **euclidean** (khoảng cách; nhỏ = giống).
- **thiên vị vector dài** (dot); **robust độ dài** (cosine).
- **similarity_function** (chọn lúc tạo SAI index; đổi = drop & recreate).
- **normalize** (‖v‖=1) — bắt buộc cho dot product.
- **metric mismatch** (index vs query → điểm/thứ tự loạn); **loại self**.
- **HNSW**: metric chỉ đổi cách đo khoảng cách; graph/độ phức tạp **không** đổi.
- mapping: **text→cosine, normalize→dot, ảnh→euclidean**; sai metric → **recall tụt âm thầm**.
- `ANN OF` + **LIMIT bắt buộc**.

### 9.3 Cú pháp
- table + index: `VECTOR<FLOAT, N>`; `CREATE INDEX ... USING 'sai' WITH ... similarity_function` (Apache default cosine; DataStax khai OPTIONS).
- load: `INSERT ... [list of numbers]` (đúng N chiều).
- query: `SELECT similarity_cosine(product_vector, [q]) AS similarity ... WHERE product_id != 123 ORDER BY product_vector ANN OF [q] LIMIT 5`.
- đối chiếu MongoDB: `dotProduct` (cần normalize), chọn metric trong vector index definition, đổi = sửa & rebuild.

---

## 10. BỘ CÂU HỎI "VÌ SAO" (luyện tái tạo — không kèm đáp án)

> **Cách luyện:** che tài liệu, trả lời bằng lời của mình. Chỗ ấp úng = lỗ hổng cần đào.

1. Vì sao ba metric thường cho cùng kết luận, và khi nào chúng phân kỳ?
2. Vì sao dot product "thiên vị vector dài" — công thức `A·B = ‖A‖‖B‖cosθ` nói gì?
3. Vì sao cosine "robust" khi độ dài vector chênh lệch còn dot thì không?
4. **Vì sao với vector normalized thì dot = cosine, và Euclidean cùng ranking với cosine?** (điểm ăn điểm)
5. Nếu vector đã normalize thì có cần đắn đo chọn metric không — vì sao?
6. Vì sao phải loại self (sản phẩm đang xem) khỏi kết quả "tương tự"?
7. Vì sao metric của hàm similarity phải khớp metric của index — trộn thì loạn ra sao?
8. Vì sao dot product chưa normalize cho "rác âm thầm"?
9. Vì sao đổi metric = drop & recreate index, và vì sao đó là quyết định "khó đảo"?
10. Vì sao metric KHÔNG đổi cấu trúc hay độ phức tạp của HNSW — nó chỉ đổi cái gì?
11. Vì sao "sai metric so với lúc train model" làm recall tụt mà không crash?
12. Nếu chỉ nhớ MỘT điều về ba metric, đó là gì? (gợi ý: normalize làm chúng hội tụ; không chắc thì cosine)

---

## CHIẾN LƯỢC HỌC (ngắn)
- **Nhóm A:** phần đáng hiểu nhất là **hình học** (dot thiên vị dài) và **hội tụ khi normalized** ([9],[10]) — hiểu một lần là khỏi học vẹt "khi nào dùng metric nào". Tự hỏi "vì sao", đừng chép.
- **Nhóm B:** học thuộc ba công thức + `Euclidean²=2−2cosine` + mapping (text/normalize/ảnh) + cú pháp `ANN OF`/`similarity_cosine` ở mục 9.
- **Cách học đúng = tái tạo:** che bản gốc, tự dựng lại chuỗi "ba metric → hình học → hội tụ khi normalized → khớp metric → chọn theo model" theo logic (mục 10).
