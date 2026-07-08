# Phân tích chain — Performing Vector Search trong MongoDB (Query Side)

> Mục tiêu: tách chỗ **SUY RA ĐƯỢC** (hiểu "vì sao" là đủ) khỏi chỗ **PHẢI THUỘC** (định nghĩa / con số / cú pháp). File gốc có 12 chain + nhiều bảng (bảng = nhóm B soạn sẵn, đã gộp vào mục 9).
>
> *File thứ 5 của series, là **mặt query** cặp đôi với file 4 (mặt store). Trục chính: **hai cách tính độ giống** — CÁCH A (cosine thủ công, brute-force, O(N)) vs CÁCH B (`$vectorSearch`, ANN, O(log N)) — và khi nào dùng cái nào. Điểm mới nổi bật: **ngưỡng similarity là quyết định sản phẩm, không phải hằng số**.*

---

# PHẦN 1 — PHÂN TÍCH TỪNG CHAIN

## [1] "Perform vector search" là gì
**A — Nhân quả**
- query **không tả nổi bằng lời** **=>** keyword search vô dụng **=>** vector search tìm item giống về hình dạng/ý nghĩa — *vì* không có từ trùng để keyword bám.

**B — Ghi nhớ**
- bản chất kỹ thuật: **biến query thành vector, rồi tìm các vector gần nó nhất (nearest neighbors)** — *định nghĩa cốt lõi*.

**Xương sống:** query không diễn được bằng chữ → keyword thua → biến query thành vector, tìm nearest neighbors.

---

## [2] Bảy bước query (xương sống)
> Chain **checklist (B)** — là xương sống của file. Điểm mấu chốt: **bước 5 có HAI cách**.

**B — Ghi nhớ**
- **B1 Define** `searchSimilarProducts(queryText)` → **B2 Connect** `new MongoClient(uri)+connect()` → **B3 Access** `db.collection("products")` → **B4 Generate query embedding** (USE `embed`) → **B5 Calculate cosine similarity** ← *trái tim* → **B6 Log** (đã sort) → **B7 Close** `client.close()` — *khung cần nhớ*.
- bước 5 có **HAI cách làm khác hẳn nhau** (CÁCH A vs CÁCH B) — *định hướng cả bài*.

**Xương sống:** 7 bước: define → connect → access → embed → **tính độ giống (2 cách)** → log → close.

---

## [3] Query embedding phải cùng model
**A — Nhân quả**
- query embed bằng **khác model** so với lúc lưu data **=>** hai "bản đồ" khác nhau = vô nghĩa **=>** query PHẢI cùng model — *vì* mỗi model có không gian riêng (recap nguyên tắc vàng file 1/3).
- load model **1 lần rồi tái sử dụng** (`getModel()` cache `_model`) — *vì* `use.load()` mỗi request thì tốn (giống reuse client).

**B — Ghi nhớ**
- embed → `.arraySync()[0]` lấy mảng 512 số → `t.dispose()` dọn tensor — *cú pháp*.

**Xương sống:** query embed đúng model lúc lưu; load model một lần, arraySync, dispose.

---

## [4] Cosine similarity & ngưỡng 0.7
**A — Nhân quả**
- ngưỡng **quá thấp** → nhiều rác; **quá cao** → bỏ sót — *vì* ngưỡng là ranh giới cắt: đặt đâu quyết định giữ/bỏ bao nhiêu (núm precision–recall, đào sâu ở [11]).

**B — Ghi nhớ**
- cosine đo **độ giống theo hướng**, `[-1,1]`, gần 1 = giống, `cos(A,B)=(A·B)/(‖A‖‖B‖)` — *định nghĩa/công thức*.
- ví dụ query "áo ấm mùa đông": Hoodie **0.82** ✅, T-shirt **0.45** ❌, Shoes **0.30** ❌ — *ví dụ*.

**⚠ Con số 0.7 KHÔNG phải chân lý**
- ngưỡng **0.7** chỉ là số trong bài giảng ("bộ lọc chất lượng"). Chain [11] nói rõ: phân phối score khác nhau theo model/data → **không được cắm cứng 0.7**. Nhớ như *con số ví dụ cần tune*, không phải hằng số học thuộc.

**Xương sống:** cosine đo hướng ([-1,1]); ngưỡng lọc "đủ giống" — cao thì đúng-mà-ít, thấp thì nhiều-mà-lẫn.

---

## [5] CÁCH A: cosine thủ công trong aggregation
**A — Nhân quả**
- USE đã **normalized** (‖v‖≈1) **=>** cosine ≈ dot product **=>** tính gọn bằng `$reduce` + `$arrayElemAt` (chỉ Σ aᵢ·bᵢ, bỏ chia chuẩn) — *vì* độ dài ≈1 nên phần chuẩn hoá triệt tiêu (recap file 4 chain 7).
- tính cosine **thủ công cho MỌI document**, không index **=>** **O(N)** **=>** chỉ hợp dataset nhỏ / học tập, triệu document là thảm hoạ — *vì* quét hết nên chi phí tuyến tính theo N.

**B — Ghi nhớ**
- CÁCH A: `$project`/`$addFields` (tính similarity) → `$match` (score > 0.7) → `$sort` (giảm) → `.toArray()`; operator `$reduce` + `$arrayElemAt` — *cú pháp*.
- đặc điểm: không cần vector index, **chính xác 100% (exact)** — *đặc điểm*.

**Xương sống:** tự tính dot cho mọi document (USE normalized nên bỏ chia chuẩn) → exact 100% nhưng O(N) → chỉ hợp N nhỏ.

---

## [6] Vì sao CÁCH A là brute-force
**A — Nhân quả**
- tính `dot product` cho **từng document** rồi sort **=>** đúng là **exact KNN / brute-force**, **O(N·d)** mỗi query — *vì* chạm mọi document.
- MongoDB phải **materialize** score cho mọi document *trước* `$match`/`$sort` **=>** **không short-circuit** **=>** càng nhiều document càng chậm tuyến tính — *vì* muốn lọc/sắp theo score thì phải có score của tất cả trước, không thể dừng sớm.

**B — Ghi nhớ**
- N=1 triệu, d=512 → **512 triệu phép nhân/query** + `$sort` **O(N log N)** — *con số/công thức*.

**Xương sống:** dot cho từng doc + sort = exact KNN O(N·d); phải materialize hết, không dừng sớm → tuyến tính.

---

## [7] CÁCH B: `$vectorSearch` (ANN)
**A — Nhân quả**
- `$vectorSearch` dùng **HNSW** chỉ khám phá ~`numCandidates` node gần query, **không** tính similarity cho mọi document **=>** **~O(log N)** — *vì* đi theo graph, không quét hết (recap file 1/3).
- đánh đổi: kết quả **approximate** (recall < 100%) — *vì* không xét hết nên có thể sót; nhưng ở scale lớn gần như luôn đúng.
- `numCandidates` cao → recall cao, chậm hơn — *vì* duyệt nhiều node hơn (núm vặn recall–speed).

**B — Ghi nhớ**
- 5 field cốt lõi: `index`, `path`, `queryVector`, `numCandidates`, `limit`; rule `numCandidates ≈ 10–20 × limit` — *cú pháp/con số*.

**Xương sống:** `$vectorSearch` dùng HNSW, chỉ dò ~numCandidates node → ~O(log N), approximate, `numCandidates` là núm vặn.

---

## [8] Vị trí trong pipeline & lọc ngưỡng
**A — Nhân quả**
- `$vectorSearch` phải là **stage đầu tiên**; đặt `$match` threshold **TRƯỚC** nó = lỗi hoặc không lọc được **=>** phải lọc ngưỡng **SAU** — *vì* score (`vectorSearchScore`) chỉ **tồn tại sau khi** search chạy, nên lọc theo score phải đứng sau.

**B — Ghi nhớ**
- lấy điểm qua `{"$meta": "vectorSearchScore"}` trong `$project`; lọc `$match { score: { $gte: 0.7 } }` đặt sau — *cú pháp*.

**Xương sống:** search trước (stage đầu) → lọc điểm sau (score chỉ có sau khi search).

---

## [9] Khi nào brute-force (CÁCH A) lại hợp lý
**A — Nhân quả**
- **N nhỏ** (vài nghìn document) **=>** O(N) vẫn nhanh, khỏi tốn công tạo/duy trì index — *vì* với N nhỏ chi phí quét hết không đáng, mà index thì phải dựng và bảo trì.
- cần **exact 100%** (compliance) **=>** phải brute-force/ENN — *vì* ANN chỉ gần đúng.
- sau **pre-filter chặt** cắt xuống tập nhỏ **=>** tính exact trên phần còn lại — *vì* tập đã nhỏ, quét hết vừa rẻ vừa đúng tuyệt đối (mặt trái "đừng chạm hết N", giống file 3 [10]).

**B — Ghi nhớ**
- MongoDB có **ENN / `exact:true`** để làm điều này gọn thay vì tự viết `$reduce` — *cú pháp/tên*.

**Xương sống:** brute-force/ENN hợp lý khi N nhỏ, cần exact 100%, hoặc sau pre-filter chặt.

---

## [10] Query path ở quy mô lớn
**A — Nhân quả**
- CÁCH A tăng **tuyến tính theo N** **=>** không dùng được ở scale — *vì* O(N) (recap).
- **cache query embedding** cho query phổ biến **=>** bỏ được bước embed — *vì* embed lại query giống nhau là lãng phí.
- **load model một lần, giữ ấm** (đừng `use.load()` mỗi request) + **reuse MongoClient** — *vì* load/tạo lại mỗi request tốn (recap file 2/4).

**B — Ghi nhớ**
- mỗi query = 2 phần latency: **embed query** (USE local ~10–50ms, không network) + **search** (CÁCH B ~10–50ms) — *con số*.

**Xương sống:** ở scale không dùng CÁCH A; cắt latency bằng cache query embedding + model giữ ấm + reuse client.

---

## [11] Threshold tuning (quyết định sản phẩm) *(theme MỚI)*
**A — Nhân quả**
- ngưỡng **cao** **=>** ít kết quả nhưng rất đúng (**precision cao, recall thấp**) → có thể trả rỗng, user thất vọng — *vì* cắt chặt thì bỏ nhiều, giữ ít.
- ngưỡng **thấp** **=>** nhiều kết quả nhưng lẫn rác — *vì* cắt lỏng thì giữ cả cái không đủ giống.
- phân phối score khác nhau tuỳ model/data **=>** phải **đo phân phối score trên traffic thật** + **A/B test** theo metric kinh doanh (CTR, conversion), **không cắm 0.7 vì thấy trong tutorial** — *vì* 0.7 không phổ quát.

**B — Ghi nhớ**
- **precision vs recall** = hai mặt của việc chọn ngưỡng — *định nghĩa*.

**Xương sống:** ngưỡng là núm precision–recall; đo phân phối score thật + A/B test, đừng cắm hằng số tutorial.

---

## [12] Khung system design (visual similarity 50M)
> Chain **thuần checklist (B)**.

**B — Ghi nhớ**
- **B1 Clarify** (ảnh/text? cố định/tăng? filter? "độ giống tối thiểu" = ngưỡng user chỉnh?) → **B2 Query path** (embed realtime, model giữ ấm, cache; **`$vectorSearch` KHÔNG cosine thủ công** vì 50M → O(N) chết; pre-filter brand/size; `$match` ngưỡng user) → **B3 Tuning** (`numCandidates ≈ 200` recall ~97%; ngưỡng đo từ traffic, map slider → score threshold) → **B4 Scale** (quantization vừa RAM; Search Nodes; cache "similar" top sản phẩm) → **B5 Trade-off & fallback** (approximate 97% đạt p99 150ms; fallback keyword; **ngưỡng user quá cao ra rỗng → gợi ý nới thay vì trang trắng**) — *khung + con số*.
- điểm ăn tiền: **phân biệt rõ brute-force vs ANN** + ngưỡng similarity là quyết định sản phẩm — *nguyên tắc*.

**Xương sống:** không (khung tổng hợp). *Điểm hay: ra rỗng thì gợi ý nới ngưỡng, đừng trả trang trắng.*

---

# PHẦN 2 — CÁC MỤC TOÀN CỤC

## 7. XƯƠNG SỐNG TOÀN CỤC

> **query không tả được bằng chữ → keyword thua → biến query thành vector, tìm nearest neighbors → 7 bước query, trái tim là bước 5 (tính độ giống) có HAI cách → query PHẢI embed cùng model lúc lưu data (khác model = vô nghĩa) → CÁCH A (cosine thủ công trong aggregation): tính dot cho MỌI document (USE normalized nên bỏ chia chuẩn), exact 100% nhưng O(N), phải materialize hết không short-circuit → thảm hoạ ở scale → CÁCH B (`$vectorSearch` + HNSW): chỉ dò ~numCandidates node, ~O(log N), approximate nhưng gần như luôn đúng → `$vectorSearch` phải là stage ĐẦU (score chỉ có sau search, nên lọc ngưỡng đặt SAU) → CÁCH A vẫn hợp lý khi N nhỏ / cần exact 100% / sau pre-filter chặt (ENN/`exact:true`) → ở scale: cache query embedding + model giữ ấm + reuse client → ngưỡng 0.7 KHÔNG phải hằng số: nó là núm precision–recall, phải đo phân phối score thật + A/B test.**

Các mắt xích trên **suy ra được**. Mọi thứ khác (cú pháp 7 bước / `$reduce` / `$vectorSearch` field, con số 0.7/512 triệu/O(log N), tên materialize/ENN/vectorSearchScore) là **từ vựng và số liệu treo lên khung**.

---

## 8. MẪU HÌNH LẶP LẠI

**Mẫu hình #1 — Brute-force O(N) vs ANN O(log N) — chọn theo N** *(trục chính của file, trùng file 1/3)*
- CÁCH A vs CÁCH B ([5],[6],[7]); mặt trái: N nhỏ / exact / sau pre-filter chặt thì brute-force (ENN) lại đúng ([9]).
- *Vì sao là một:* cùng một đánh đổi "quét hết (chính xác, chậm) vs đi tắt (gần đúng, nhanh)"; kết luận đảo chiều tuỳ N. Ở file này nó hiện ra thành **hai đoạn code khác hẳn**.

**Mẫu hình #2 — Núm vặn recall–speed (`numCandidates`)** ([7], recap file 1/3).

**Mẫu hình #3 — Cùng model / khác model = rác** ([3], edge case đổi model — recap file 1/3/4).

**Mẫu hình #4 — Làm sẵn / giữ ấm / cache để khấu hao** ([10]: cache query embedding, model giữ ấm, reuse client — trùng file 4).
- *Vì sao là một:* thứ lặp lại và tốn (load model, mở connection, embed query phổ biến) thì làm sẵn/giữ lại, đừng làm lại mỗi request.

**Mẫu hình #5 — Con số + trade-off có chủ đích** ([12], trùng cả series).

**Điểm MỚI đắt giá của file này (ghim riêng):**
- **Ngưỡng similarity là quyết định SẢN PHẨM, không phải hằng số** ([4],[11],[12]): 0.7 tutorial ≠ chân lý → đo phân phối score thật, A/B test theo metric kinh doanh. Đây là theme riêng của file 5.
- **Materialize, không short-circuit** ([6]): vì sao CÁCH A không thể dừng sớm → tuyến tính.
- **Thứ tự stage: search trước, lọc điểm sau** ([8]): score chỉ tồn tại *sau* khi `$vectorSearch` chạy.

---

## 9. NHÓM B GỘP LẠI — DANH SÁCH PHẢI HỌC THUỘC

Gộp cả từ các bảng trong file gốc.

### 9.1 Con số
- ngưỡng ví dụ **0.7** — *con số cần TUNE, không cắm cứng*; ví dụ Hoodie 0.82 / T-shirt 0.45 / Shoes 0.30.
- cosine ∈ **[-1, 1]**.
- CÁCH A: **O(N·d)**; N=1 triệu, d=512 → **512 triệu phép nhân/query**; `$sort` **O(N log N)**.
- CÁCH B: **~O(log N)**; `numCandidates ≈ 10–20 × limit`; ví dụ **≈200** cho recall ~**97%**; recall **95–99%**.
- USE **512 chiều** (xấp xỉ normalized).
- latency: embed query USE local **~10–50ms** (không network) + search **~10–50ms**.
- system design: **50M** sản phẩm, p99 < **150ms**.

### 9.2 Định nghĩa & tên gọi
- **perform vector search** = biến query → vector → tìm **nearest neighbors**.
- **7 bước query** (define → connect → access → embed → similarity → log → close); **bước 5 có 2 cách**.
- **query embedding** (cùng model với data).
- **cosine similarity** (hướng, [-1,1]); **manual cosine** (aggregation) = exact / O(N) / không index.
- **CÁCH A** (manual / brute-force / exact KNN) vs **CÁCH B** (`$vectorSearch` / ANN / HNSW).
- **materialize** (tính score hết trước `$match`/`$sort`, **không short-circuit**).
- **`$vectorSearch`** = stage **đầu tiên**; 5 field `index/path/queryVector/numCandidates/limit`.
- **`vectorSearchScore`** (`$meta`).
- **ENN / `exact:true`** (khi cần exact 100% / N nhỏ / sau pre-filter chặt).
- **precision vs recall**; **threshold tuning**.
- **cache query embedding**; **model giữ ấm**; **reuse MongoClient**.
- **fallback** keyword/`$search`; **`tf.memory()`**.

### 9.3 Cú pháp
- 7 bước: `new MongoClient(uri)+connect()`; `db.collection("products")`; `embed(queryText)`; `getModel()` cache `_model`; `.arraySync()[0]`; `t.dispose()`; `client.close()`.
- **CÁCH A**: `$project`/`$addFields` (similarity) → `$match {score>0.7}` → `$sort` → `.toArray()`; `$reduce` + `$arrayElemAt` (Σ aᵢ·bᵢ).
- **CÁCH B**: `$vectorSearch {index, path, queryVector, numCandidates, limit}`; `{"$meta":"vectorSearchScore"}` trong `$project`; `$match {score:{$gte:0.7}}` đặt **SAU**.
- ENN: `exact: true`. Công thức cosine `(A·B)/(‖A‖‖B‖)`.

---

## 10. BỘ CÂU HỎI "VÌ SAO" (luyện tái tạo — không kèm đáp án)

> **Cách luyện:** che tài liệu, trả lời bằng lời của mình. Chỗ ấp úng = lỗ hổng cần đào.

1. Vì sao "perform vector search" rút gọn thành hai việc — hai việc đó là gì?
2. Vì sao bước 5 là "trái tim", và hai cách làm khác nhau ở đâu?
3. Vì sao query phải embed bằng đúng model đã dùng lúc lưu data?
4. Vì sao với USE có thể tính cosine gọn bằng `$reduce` (chỉ Σ aᵢ·bᵢ, bỏ chia chuẩn)?
5. Vì sao CÁCH A là brute-force O(N), và vì sao MongoDB "không short-circuit" được (phải materialize)?
6. Vì sao CÁCH B đạt ~O(log N) — nó KHÔNG làm gì mà CÁCH A phải làm?
7. Vì sao `$vectorSearch` phải là stage đầu tiên, và vì sao lọc ngưỡng phải đặt SAU nó?
8. Kể ba tình huống brute-force (CÁCH A / ENN) lại hợp lý hơn ANN.
9. Vì sao ngưỡng cao cho precision cao nhưng recall thấp (và có thể trả rỗng)?
10. Vì sao KHÔNG nên cắm 0.7 chỉ vì thấy trong tutorial — staff làm gì thay vào đó?
11. Ở quy mô lớn, hai phần latency của một query là gì, và ba cách cắt chúng?
12. Khi ngưỡng user quá cao ra rỗng, nên làm gì thay vì trả trang trắng?
13. Nếu chỉ nhớ MỘT quyết định cốt lõi của cả bài, đó là gì? (gợi ý: brute-force vs ANN theo N)

---

## CHIẾN LƯỢC HỌC (ngắn)
- **Nhóm A:** trục "brute-force vs ANN" và "vì sao materialize/không short-circuit" là phần đáng hiểu nhất — tự hỏi "vì sao", đừng chép.
- **Nhóm B:** học thuộc 7 bước + cú pháp hai cách + phân biệt (ENN/exact) ở mục 9. Nhớ 0.7 là số *cần tune*.
- **Cách học đúng = tái tạo:** che bản gốc, tự dựng lại 7 bước và giải thích khác biệt A/B theo logic (mục 10).
