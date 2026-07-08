# Phân tích chain — Performing Vector Search trong Cassandra (Ingest Pipeline Review)

> Mục tiêu: tách chỗ **SUY RA ĐƯỢC** (hiểu "vì sao" là đủ) khỏi chỗ **PHẢI THUỘC** (định nghĩa / con số / cú pháp). File gốc có 15 chain + nhiều bảng (bảng = nhóm B soạn sẵn, đã gộp vào mục 9).
>
> *File thứ 8 của series. Tiêu đề là "search" nhưng thực chất **90% là ingest pipeline** (giống file 4 bên MongoDB), có thêm phần query. **Điểm quan trọng nhất & MỚI nhất cả series**: preprocessing kiểu NLP cũ (bỏ stopwords/stemming) **LÀM HẠI** sentence transformer.*
>
> *File gốc có 3 đính chính (đã phản ánh): (1) preprocessing thường hại USE → embed near-raw; (2) method đúng là `.embed()` không phải `.encode()`; (3) bài gốc quên **SAI index** và phần query `ANN OF`.*

---

# PHẦN 1 — PHÂN TÍCH TỪNG CHAIN

## [1] Vấn đề review search
**A — Nhân quả**
- keyword search **bó tay với diễn đạt đa dạng** ("đồ ăn giao trễ" nói bằng nhiều cách) **=>** cần vector search theo **ý nghĩa** — *vì* cùng ý có vô số cách viết, không trùng từ.
- trước khi *search*, phải **đưa review vào Cassandra dưới dạng vector** **=>** 90% bài là **ingest pipeline** — *vì* không có data đã embed thì không có gì để search.

**Xương sống:** keyword thua diễn đạt đa dạng → vector search theo ý nghĩa → nhưng phải ingest (embed + lưu) trước.

---

## [2] Tám bước pipeline (xương sống)
> Chain **checklist (B)** — xương sống của file.

**B — Ghi nhớ**
- **B1 Setup deps** (`cassandra-driver`, `tfjs-node`, USE) → **B2 Connect** → **B3 Create table** (+ **SAI index** — bài gốc quên) → **B4 Preprocess** (thường **NÊN BỎ**) → **B5 Generate vector** (USE embed) → **B6 Insert** (prepared) → **B7 Loop** → **B8 Store** (hàm chính) — *khung cần nhớ*.

**Xương sống:** setup → connect → create table (+SAI) → [preprocess: bỏ] → embed → insert → loop → store.

---

## [3] Thuật ngữ
> Chủ yếu **định nghĩa (B)**.

**A — Nhân quả**
- **Prepared statement** = CQL biên dịch trước, tái dùng **=>** nhanh + an toàn injection — *vì* biên dịch một lần rồi truyền tham số (không nối chuỗi).

**B — Ghi nhớ**
- `cassandra-driver` (client Node); **USE** → vector 512 (local, free); **Preprocessing** = làm sạch text — vốn là kỹ thuật mô hình cũ (**bag-of-words / TF-IDF**); **Stopwords** = từ phổ biến ít nghĩa — *định nghĩa* (foreshadow [13]).

**Xương sống:** không (từ vựng nền).

---

## [4] Một review đi qua pipeline (mầm mống vấn đề)
**A — Nhân quả**
- preprocess bỏ stopwords: *"The food was amazing **but** the delivery was **very slow**"* → *"food amazing delivery slow"* **=>** vứt mất sắc thái tương phản mà USE vốn hiểu — *vì* "but/very" là từ chức năng nhưng mang thông tin về tương phản/mức độ. Đây là **mầm mống vấn đề** (đào sâu ở [13]).

**Xương sống:** preprocess bỏ stopwords → mất "but... very slow" → mất sắc thái (báo trước lỗi ở [13]).

---

## [5] Bước 3: create table (+ SAI index)
**A — Nhân quả**
- bài gốc chỉ tạo bảng **=>** thiếu **SAI index** thì **không search được** — *vì* `ANN OF` cần index để chạy (đính chính bài gốc).

**B — Ghi nhớ**
- `food_reviews` với `review_id int PRIMARY KEY`, metadata, `review_vector VECTOR<FLOAT, 512>` (USE=512); `CREATE TABLE IF NOT EXISTS` (idempotent); `CREATE INDEX IF NOT EXISTS review_vector_idx ON food_reviews(review_vector) USING 'sai'` — *cú pháp*.

**Xương sống:** tạo bảng có cột VECTOR + **PHẢI** tạo SAI index (nếu không, ANN OF không chạy).

---

## [6] Bước 4-5: preprocess (bug tinh tế) → embed
**A — Nhân quả**
- preprocess bài giảng trả **mảng từ**, mà **USE nhận chuỗi câu** **=>** phải `.join(" ")` lại thành câu trước khi embed — *vì* API USE kỳ vọng câu, đưa mảng thì sai/hỏng.
- khuyến nghị: embed **gần nguyên bản** (chỉ `.trim()`), **không** bỏ stopwords — *vì* preprocessing hại transformer (kết luận [13]).

**B — Ghi nhớ**
- review rỗng → trả `null`, bỏ; embed lỗi → `catch`, log, `null` — *cú pháp/xử lý lỗi*.

**Xương sống:** nếu lỡ tách từ phải join lại thành câu; nên embed near-raw (chỉ trim).

---

## [7] Bước 6-8: insert + loop + hàm chính
> Chủ yếu **cú pháp (B)**.

**A — Nhân quả**
- vector `null` → `console.warn` + `continue` **=>** không chết cả loop — *vì* một review hỏng không nên làm dừng cả job.
- `finally` **luôn** `client.shutdown()` — *vì* phải đóng kết nối dù thành công hay lỗi.

**B — Ghi nhớ**
- `storeReviews`: load model một lần, prepared INSERT, loop; `client.execute(insert, [...], {prepare: true})`; `main`: `try` connect→createTable→storeReviews, `finally` shutdown — *cú pháp*.

**Xương sống:** load model một lần, insert prepared, bỏ qua review lỗi (continue), luôn shutdown.

---

## [8] Bước 8b: thực sự "perform vector search" (bài gốc thiếu)
> Recap file 7. Chủ yếu **cú pháp (B)**.

**B — Ghi nhớ**
- embed query cùng USE → `qVec`; CQL: `SELECT review_text, similarity_cosine(review_vector, ?) AS score FROM food_reviews ORDER BY review_vector ANN OF ? LIMIT ?`; `ANN OF ... LIMIT` là cú pháp đúng (**không** `=`/`>=`) — *cú pháp/đính chính*.

**Xương sống:** search thật = embed query → `ORDER BY review_vector ANN OF [qvec] LIMIT k`, điểm qua similarity_cosine.

---

## [9] `.embed()` API & USE nhận gì
**A — Nhân quả**
- USE xử lý **cả câu**, dùng **thứ tự từ + ngữ cảnh** **=>** đừng phá vỡ câu trước khi đưa vào — *vì* model học ngữ cảnh; cắt xén câu làm mất thông tin (nối [13]).

**B — Ghi nhớ**
- `model.embed(sentences)` với `sentences` là **mảng chuỗi**, trả tensor `[n, 512]`; **KHÔNG có `.encode()`** cho USE chuẩn (biến thể QnA dual-encoder mới có `embedQuery/embedResponses`) — *cú pháp/đính chính*.

**Xương sống:** `.embed([câu])` nhận mảng chuỗi (không `.encode()`); USE ăn cả câu → đừng phá câu.

---

## [10] Batch vs per-review loop
**A — Nhân quả**
- embed **từng câu** bỏ phí vectorization của tfjs **=>** embed **theo batch** (`model.embed([r1..r64])`) nhanh hơn nhiều — *vì* xử lý nhiều câu cùng lúc khai thác song song (recap file 4).
- insert **từng cái** tốn round-trip **=>** dùng **concurrent insert** (Promise.all có kiểm soát) — *vì* giảm số lượt đi–về mạng.
- batch **quá lớn** **=>** OOM (tensor lớn) hoặc quá tải coordinator **=>** phải cân concurrency — *vì* tensor lớn ngốn RAM, dồn quá nhiều insert làm nghẽn node điều phối.

**Xương sống:** batch embed + concurrent insert (nhanh hơn loop) nhưng batch quá lớn → OOM/quá tải → cân concurrency.

---

## [11] Idempotency & append-only
**A — Nhân quả**
- `review_id` là partition key → INSERT lại cùng id = **upsert** **=>** tốt cho **retry an toàn** (idempotent) — *vì* ghi lại không tạo bản trùng.
- **nhưng** ghi đè cột vector nhiều lần **=>** tombstone **=>** ANN chậm — *vì* ràng buộc append-only (nền file 6/7).
- **=>** review nên **immutable** (không sửa) — hợp tự nhiên — *vì* review vốn không sửa, khớp đúng ràng buộc Cassandra.

**B — Ghi nhớ**
- embed fail → **retry có backoff** — *cách làm*.

**Xương sống:** upsert giúp retry an toàn NHƯNG overwrite cột vector → tombstone → ANN chậm → giải bằng review immutable (append-only).

---

## [12] Query-first cho review
**A — Nhân quả**
- `review_id` PK → mỗi review một partition **=>** phân tán đều, không hot — *vì* id duy nhất rải đều.
- muốn query "review theo nhà hàng" **=>** cần **bảng khác** `reviews_by_restaurant((restaurant_id), review_id)` — *vì* không JOIN + query theo key → pattern mới cần table mới (query-first, nền file 6).

**B — Ghi nhớ**
- ANN vốn **cross-partition**; thu hẹp bằng predicate nếu có — *nguyên tắc (recap file 7)*.

**Xương sống:** review_id PK (phân tán đều); query mới → bảng mới (denormalize); ANN cross-partition, thu hẹp bằng predicate.

---

## [13] 🎯 Preprocessing với sentence transformer thường HẠI *(điểm quan trọng nhất — MỚI cả series)*
**A — Nhân quả**
- BoW/TF-IDF: từ đếm **độc lập**, thứ tự & từ chức năng vô nghĩa **=>** bỏ stopwords/dấu câu giảm nhiễu (hợp lý **cho mô hình cũ**) — *vì* mô hình cũ không dùng thứ tự.
- **nhưng USE là sentence transformer** — học **ngữ cảnh + thứ tự từ** **=>** **stopwords mang nghĩa**: bỏ **"not"** trong *"the food was not good"* **đảo ngược** ý nghĩa — *vì* transformer dùng cả câu; "not" tuy là từ chức năng nhưng lật hoàn toàn nghĩa.
- USE được train trên **câu tự nhiên** **=>** đưa chuỗi từ đã cắt xén = **lệch phân phối train** **=>** embedding kém — *vì* model kỳ vọng input giống lúc train; input khác phân phối thì chất lượng tụt (một dạng **lỗi im lặng** — không crash, chỉ kém đi).

**B — Ghi nhớ**
- khuyến nghị staff: **preprocess tối thiểu** (trim, chuẩn hoá unicode, cắt độ dài), **KHÔNG** bỏ stopwords/stemming; preprocess nặng chỉ hợp nếu *đồng thời* chạy TF-IDF cho **hybrid** — *nguyên tắc cần nhớ*.

**Xương sống:** preprocessing kiểu cũ hợp BoW nhưng HẠI transformer (bỏ "not" đảo nghĩa; chuỗi cắt xén lệch phân phối train → embedding kém) → embed near-raw.

---

## [14] Ingest pipeline review ở quy mô lớn
**A — Nhân quả**
- embed hàng triệu review là job nặng **=>** **offline batch**, không embed trong luồng request — *vì* job nặng trong request path làm treo (recap file 4).
- lưu **hash** review, review immutable nên gần như chỉ append **=>** chỉ embed cái mới — *vì* re-embed cái không đổi là lãng phí.
- **backpressure**: đừng để job embed nhanh hơn Cassandra nuốt nổi **=>** giới hạn concurrency, theo dõi pending compactions — *vì* ingest nhanh hơn khả năng ghi/compaction thì hệ dồn ứ.

**B — Ghi nhớ**
- **dead-letter**: review embed fail → đẩy sang hàng đợi lỗi, không chặn cả job — *tên/kiến trúc*.

**Xương sống:** offline batch + chỉ embed cái mới (hash) + backpressure (đừng ngập Cassandra) + dead-letter (cô lập lỗi).

---

## [15] Khung system design (review insights 100M)
> Chain **thuần checklist (B)**.

**B — Ghi nhớ**
- **B1 Clarify** (immutable? đa ngôn ngữ? realtime/batch? filter?) → **B2 Ingest** (offline batch, **embed near-raw KHÔNG bỏ stopwords**, batch 64, dispose, concurrency, dead-letter; chỉ embed mới) → **B3 Model** (đa ngôn ngữ → multilingual sentence-transformer; `VECTOR<FLOAT,N>` + SAI cosine) → **B4 Query** (`ANN OF [qvec] LIMIT k`; "chủ đề phàn nàn" = embed câu mẫu "giao trễ"/"đồ nguội" rồi ANN gom review gần) → **B5 Trade-off** (review immutable né overwrite; chỉ ANN; giám sát tail latency + recall) — *khung*.
- điểm ăn tiền: biết **preprocessing hại transformer**, giữ immutable/append-only, cú pháp `ANN OF` đúng — *nguyên tắc*.

**Xương sống:** không (khung tổng hợp). *Điểm hay: "chủ đề phàn nàn" = embed câu mẫu rồi ANN gom review gần (query-by-example).*

---

# PHẦN 2 — CÁC MỤC TOÀN CỤC

## 7. XƯƠNG SỐNG TOÀN CỤC

> **keyword thua diễn đạt đa dạng → vector search theo ý nghĩa → nhưng phải INGEST trước (90% bài) → 8 bước: setup → connect → create table (`review_vector VECTOR<FLOAT,512>` + PHẢI có SAI index) → [preprocess — NÊN BỎ] → embed bằng USE → insert prepared → loop → store → ĐIỂM MẤU CHỐT: USE là sentence transformer học ngữ cảnh + thứ tự từ, nên PREPROCESSING KIỂU CŨ (bỏ stopwords/stemming) LÀM HẠI (bỏ "not" đảo nghĩa; chuỗi cắt xén → lệch phân phối train → embedding kém) → embed near-raw (chỉ trim/normalize) → ở scale: batch embed + concurrent insert (cẩn thận OOM/quá tải coordinator), chỉ embed cái mới (hash), backpressure + dead-letter → `review_id` PK = upsert (retry an toàn) NHƯNG overwrite cột vector → tombstone → ANN chậm → nên review IMMUTABLE (append-only, hợp tự nhiên) → query thật: `ORDER BY review_vector ANN OF [qvec] LIMIT k` (không =/>=), điểm qua similarity_cosine; ANN cross-partition → thu hẹp bằng predicate; query mới → bảng mới (query-first).**

Các mắt xích trên **suy ra được**. Mọi thứ khác (cú pháp `CREATE INDEX ... USING 'sai'`/`ANN OF`/`.embed()`, con số 512/batch 64, tên prepared statement/backpressure/dead-letter) là **từ vựng và cú pháp treo lên khung**.

---

## 8. MẪU HÌNH LẶP LẠI

**Mẫu hình #1 — Preprocessing kiểu cũ HẠI transformer** *(mẫu hình RIÊNG & quan trọng nhất, mới cả series)*
- [4], [6], [9], [13].
- *Vì sao là một:* bê thói quen NLP cũ (BoW/TF-IDF: bỏ stopwords/dấu câu/stemming) sang model mới học-ngữ-cảnh = **lệch phân phối train** → embedding kém âm thầm. "not"/"but" là từ chức năng nhưng lật/đổi nghĩa. **Bài học chống trực giác nhất của cả bộ 8 file.**

**Mẫu hình #2 — Append-only / immutable né tombstone** *(recap file 6/7, có nét mới)*
- [11], [14], [15].
- *Vì sao là một:* overwrite cột vector → tombstone → ANN chậm. Nét mới ở đây: `upsert` vừa là **bạn** (retry idempotent) vừa là **kẻ thù** (overwrite) → hoà giải bằng dữ liệu **immutable** (review vốn không sửa).

**Mẫu hình #3 — Offline batch + chỉ-embed-cái-mới + khấu hao** *(recap file 4/5, thêm mới)*
- [10], [14]. Batch embed + concurrent insert (giảm overhead); chỉ embed cái mới (hash). **Mới:** backpressure (đừng ngập Cassandra) + dead-letter (cô lập lỗi).

**Mẫu hình #4 — ANN OF + cross-partition + "search trước, điểm sau"** ([8], [12], recap file 7).

**Mẫu hình #5 — Query-first: query mới → bảng mới** ([12], recap file 6).

**Mẫu hình #6 — Lỗi im lặng (nhiều biến thể)**
- embedding kém do preprocess ([13]); đa ngôn ngữ với USE lite (embedding kém âm thầm); dot chưa normalize.
- *Vì sao là một:* đều **không crash**, chỉ trả kết quả tệ hơn → phải đo recall offline, không đợi hệ "kêu".

**Mẫu hình #7 — Con số + trade-off + đính chính** ([15]).

**Cặp đối xứng: file 5 (MongoDB perform) ↔ file 8 (Cassandra perform/ingest)** — cùng "mặt query/ingest", nhưng file 8 nghiêng về ingest (như file 4) và mang ràng buộc Cassandra (append-only, chỉ ANN, cross-partition).

---

## 9. NHÓM B GỘP LẠI — DANH SÁCH PHẢI HỌC THUỘC

Gộp cả từ các bảng trong file gốc.

### 9.1 Con số
- USE **512** chiều; `similarity_cosine` **0..1**.
- batch embed **32–128** (ví dụ **64**).
- RF → storage tốn **gấp RF lần**.

### 9.2 Định nghĩa & tên gọi
- **ingest pipeline** (embed → insert; 90% bài).
- `cassandra-driver`; **prepared statement** (biên dịch trước, chống injection).
- **preprocessing** = làm sạch text (lowercase/bỏ dấu câu/stopwords/tách từ) — kỹ thuật **BoW / TF-IDF**.
- **stopwords** ("the"/"is"/"and"; **NGUY HIỂM**: "not"/"but" → đảo nghĩa).
- **sentence transformer (USE)** học ngữ cảnh + thứ tự; **lệch phân phối train** → embedding kém.
- `model.embed([sentences])` — nhận **mảng chuỗi**, **KHÔNG `.encode()`** (QnA dual-encoder có `embedQuery/embedResponses`).
- **SAI index** (bài gốc quên); `ORDER BY ... ANN OF ... LIMIT` (không `=`/`>=`).
- **upsert** (review_id PK, retry idempotent); **immutable / append-only**.
- **batch embed** / **concurrent insert** (Promise.all); **OOM**; **coordinator quá tải**.
- **backpressure**; **dead-letter**; **pending compactions**.
- **query-first**: `reviews_by_restaurant`; **ANN cross-partition**.
- **multilingual model** (đa ngôn ngữ); `tf.memory()` / `dispose`.
- **query-by-example**: embed câu mẫu → ANN gom review gần ("chủ đề phàn nàn").

### 9.3 Cú pháp
- `CREATE TABLE IF NOT EXISTS food_reviews (review_id int PRIMARY KEY, ..., review_vector VECTOR<FLOAT, 512>)`.
- `CREATE INDEX IF NOT EXISTS review_vector_idx ON food_reviews(review_vector) USING 'sai'`.
- `SELECT review_text, similarity_cosine(review_vector, ?) AS score FROM food_reviews ORDER BY review_vector ANN OF ? LIMIT ?`.
- `client.execute(insert, [...], {prepare: true})`; `client.shutdown()` trong `finally`.
- `model.embed([text])` → `[n,512]`; `.arraySync()`; `.dispose()`; `.trim()`; `.join(" ")`.
- `reviews_by_restaurant((restaurant_id), review_id)`.

---

## 10. BỘ CÂU HỎI "VÌ SAO" (luyện tái tạo — không kèm đáp án)

> **Cách luyện:** che tài liệu, trả lời bằng lời của mình. Chỗ ấp úng = lỗ hổng cần đào.

1. Vì sao bài "search" mà 90% lại là ingest — search cần tiền đề gì?
2. Vì sao bảng vector phải có SAI index — thiếu nó thì sao? (đính chính bài gốc)
3. **Vì sao bỏ stopwords/dấu câu — vốn chuẩn cho TF-IDF — lại LÀM HẠI khi dùng USE?** (điểm quan trọng nhất)
4. Câu "the food was not good" minh hoạ điều gì về việc bỏ stopwords?
5. Vì sao "đưa chuỗi từ đã cắt xén vào USE" cho embedding kém — liên hệ "phân phối train"?
6. Vì sao USE nhận chuỗi câu chứ không nhận mảng từ, và method đúng là gì (không `.encode()`)?
7. Vì sao embed/insert từng review trong loop là tồi ở scale, và batch/concurrency sửa gì?
8. Vì sao batch quá lớn lại phản tác dụng (hai cách hỏng)?
9. Vì sao `review_id` làm partition key vừa tốt (retry) vừa nguy (tombstone) — và review immutable giải ra sao?
10. Vì sao muốn query "review theo nhà hàng" phải tạo bảng mới thay vì thêm điều kiện?
11. Backpressure và dead-letter giải quyết vấn đề gì trong ingest ở scale?
12. Vì sao đa ngôn ngữ với USE lite là một "lỗi im lặng"?
13. Nếu chỉ nhớ MỘT bài học đặc trưng nhất của file, đó là gì? (gợi ý: đừng preprocess kiểu cũ cho transformer)

---

## CHIẾN LƯỢC HỌC (ngắn)
- **Nhóm A:** điểm đắt nhất là chain [13] (preprocessing hại transformer) — hiểu một lần là nhớ mãi vì nó chống trực giác. Tự hỏi "vì sao", đừng chép.
- **Nhóm B:** học thuộc 3 đính chính (SAI index bắt buộc; `.embed()` không `.encode()`; `ANN OF` không `=`/`>=`) + cú pháp ingest ở mục 9.
- **Cách học đúng = tái tạo:** che bản gốc, tự dựng lại 8 bước + giải thích vì sao preprocess hại USE theo logic (mục 10).
