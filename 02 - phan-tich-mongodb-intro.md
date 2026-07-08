# Phân tích chain — Introduction to MongoDB (Document Database)

> Mục tiêu: tách rõ chỗ **SUY RA ĐƯỢC** (hiểu "vì sao" là đủ) khỏi chỗ **PHẢI THUỘC** (định nghĩa / con số / cú pháp). File gốc có 24 chain + nhiều bảng. Các bảng/cheatsheet/"ĐÃ PHỦ"/"TỪ KHÓA MỒI" **không phải chain** — chúng là nhóm B soạn sẵn, đã gộp vào mục 9.
>
> **Cách dùng:** đọc mục 7 (xương sống toàn cục) trước để có khung; học mục 9 như từ vựng; luyện mục 10 bằng cách che tài liệu tự trả lời.
>
> *Đây là file thứ 2 của series (file 1: Vector Search + NoSQL). Vài mẫu hình trùng với file 1 — đã ghi chú ở mục 8.*

---

# PHẦN 1 — PHÂN TÍCH TỪNG CHAIN

## [1] Vấn đề nền tảng (tại sao MongoDB tồn tại)
**A — Nhân quả**
- relational bắt định nghĩa **bảng cứng, cột cố định trước** **=>** user khác cấu trúc thì phải tạo cột thừa (null) hoặc tách bảng rồi **JOIN** — *vì* schema cứng không chứa nổi biến thể, phải né bằng null/JOIN.
- thêm field mới **=>** phải `ALTER TABLE`, đôi khi khoá cả bảng — *vì* cấu trúc đã cố định nên đổi nó là thao tác nặng.
- dữ liệu thật đời **không đều và đổi liên tục** + relational muốn bạn biết trước hình dạng **=>** cần DB không bắt biết trước = **MongoDB** — *vì* có mâu thuẫn giữa "phải biết trước" và "thực tế không biết".

**B — Ghi nhớ**
- `ALTER TABLE`, `JOIN` — *tên khái niệm SQL* (nền để đối chiếu).

**Xương sống:** schema cứng phải biết trước → dữ liệu thật đa dạng & đổi liên tục → cần DB không bắt biết trước = MongoDB.

---

## [2] Analogy → định nghĩa MongoDB
> Chain **chủ yếu nhóm B** (analogy + định nghĩa). Đừng tìm "vì".

**B — Ghi nhớ**
- SQL = **tủ hồ sơ ngăn cố định** (mọi tờ cùng mẫu); MongoDB = **thư mục giấy tự do** (mỗi tờ ghi tuỳ ý) — *analogy*.
- "tờ giấy" cùng loại gom vào một **collection** — *định nghĩa*.
- **MongoDB = document-oriented NoSQL database**, lưu document giống JSON, không cần **fixed schema** — *định nghĩa cốt lõi*.

**Xương sống:** không (thuần định nghĩa/analogy).

---

## [3] Thuật ngữ lõi (document → collection → field)
> Chain **gần như toàn nhóm B**. Học thuộc.

**B — Ghi nhớ**
- **Document** = bản ghi cặp **field–value** giống JSON (`{"name":"John","age":30}`) — *định nghĩa* (khác key-value store thuần như Redis).
- **Collection** = nhóm document = tương đương **table** SQL, nhưng document **không bắt buộc cùng cấu trúc** — *định nghĩa*.
- **Field** = "cột"; value có thể là số/chuỗi/mảng/**document lồng nhau (nested)** — *định nghĩa*.
- **NoSQL** = "Not Only SQL"; **schema-less / flexible schema** = không khai báo cấu trúc trước — *tên gọi*.

**C — Một thứ, hai cách gọi (mapping SQL ↔ Mongo)**
- Document ⟺ Row; Collection ⟺ Table; Field ⟺ Column — cùng khái niệm, hai hệ tên.

**Xương sống:** không (thuần định nghĩa).

---

## [4] Collection scan → cần index
**A — Nhân quả**
- chưa có index **=>** phải mở collection, duyệt **từng document** so `name` — *vì* không có cấu trúc tra nhanh thì chỉ còn cách quét.
- **O(N)**, 3 doc ổn nhưng 100 triệu thì thảm hoạ **=>** cần **index** — *vì* chi phí tỉ lệ thuận N, N lớn thì sập.

**B — Ghi nhớ**
- quét toàn bộ = **collection scan**, độ phức tạp **O(N)** — *tên gọi + công thức*.

**Xương sống:** không index → quét hết O(N) → N lớn thì chết → cần index. *(Cùng khuôn với brute-force→ANN ở file 1.)*

---

## [5] CRUD
> Chain **thuần cú pháp (B)**.

**B — Ghi nhớ**
- **CRUD** = 4 thao tác nền: **C**reate `insertOne` / **R**ead `find`, `find_one` / **U**pdate `updateOne` + `$set` / **D**elete `deleteOne` — *cú pháp*.
- chạy bằng `mongosh` (shell) và Python `pymongo` (`MongoClient` → chọn db → chọn collection, tạo **lazy** khi ghi lần đầu) — *cú pháp/fact*.

**Xương sống:** không (thuần cú pháp).

---

## [6] BSON (thứ MongoDB thực sự lưu)
**A — Nhân quả**
- BSON là **nhị phân** **=>** nhanh parse + tiết kiệm hơn text JSON — *vì* không phải parse chuỗi text.
- có giới hạn **16 MB/document** **=>** cần lớn hơn thì dùng **GridFS** hoặc tách document — *vì* trần cứng buộc phải chia nhỏ.

**B — Ghi nhớ**
- **BSON = Binary JSON** — *định nghĩa*.
- thêm kiểu JSON không có: `int32/int64`, `double`, `Date`, `ObjectId`, `Binary`, `Decimal128` — *danh sách cần nhớ*.
- **document tối đa 16 MB**; **GridFS** cho file lớn — *con số + tên*.

**Xương sống:** MongoDB lưu BSON (binary, nhanh) → trần 16MB/doc → lớn hơn thì GridFS/tách.

---

## [7] `_id` và ObjectId
**A — Nhân quả**
- ObjectId có **timestamp (4B) ở đầu** **=>** gần như **tăng dần theo thời gian** — *vì* byte đầu là thời gian nên thứ tự byte gần khớp thứ tự tạo.
- **=>** sort theo `_id` ≈ sort theo thời gian tạo — *vì* đã gần như tăng theo thời gian.
- ObjectId sinh ở **client** **=>** không round-trip server → không nghẽn "auto-increment" như SQL — *vì* không phải hỏi server cấp số tuần tự.

**B — Ghi nhớ**
- mỗi document bắt buộc có **`_id` duy nhất** (primary key); không cung cấp thì MongoDB tự sinh **ObjectId** — *định nghĩa*.
- **ObjectId = 12 byte** = timestamp(4B) + random(5B) + counter(3B) — *con số/cấu trúc*.

**Xương sống:** `_id` bắt buộc → ObjectId (12B có timestamp) → gần tăng theo thời gian → sort `_id` ~ theo thời gian, sinh client-side không nghẽn.

---

## [8] Index B-tree (O(N) → O(log N))
**A — Nhân quả**
- index (mặc định **B-tree**) là cấu trúc **sắp xếp sẵn** **=>** tìm nhanh **O(log N)** thay O(N) — *vì* dữ liệu có thứ tự thì tìm kiếm theo cây, không phải quét.
- **sai thứ tự ESR** **=>** index vô dụng, query vẫn scan — *vì* planner cần thứ tự field khớp pattern query mới dùng được index.

**B — Ghi nhớ**
- **compound index** = index nhiều field, thứ tự RẤT quan trọng — *định nghĩa*.
- **ESR = Equality → Sort → Range** — *quy tắc thứ tự cần nhớ*.
- **`explain()`** = công cụ kiểm tra query có dùng index không — *cú pháp*.

**Xương sống:** index B-tree sắp sẵn → O(N)→O(log N); compound theo ESR, sai thứ tự = vô dụng.

---

## [9] Index internals & Big-O
**A — Nhân quả**
- index chứa **đủ mọi field query cần** **=>** **covered query**: trả kết quả không cần đọc document → rất nhanh — *vì* mọi thứ đã có trong index, bỏ được bước đọc document.
- mỗi index **=>** write chậm hơn (mỗi insert/update phải cập nhật mọi index) + tốn RAM/đĩa — *vì* thêm cấu trúc phải bảo trì.
- **=>** index là **trade-off đọc-nhanh vs ghi-chậm**, đừng index bừa — *vì* lợi đọc luôn kèm hại ghi.

**B — Ghi nhớ**
- **covered query** = query đọc hoàn toàn từ index — *định nghĩa*.
- point lookup **O(log N)**, range query duyệt tuần tự trên lá cây — *công thức/cơ chế*.

**Xương sống:** index đủ field → covered query (nhanh nhất); nhưng mỗi index làm ghi chậm → cân nhắc, đừng index bừa.

---

## [10] Aggregation pipeline
**A — Nhân quả**
- **`$vectorSearch` chính là một aggregation stage** **=>** hiểu pipeline là điều kiện tiên quyết để làm vector search — *vì* vector search chạy bên trong pipeline. *(Nối thẳng sang file 1.)*

**B — Ghi nhớ**
- **aggregation pipeline** = dữ liệu chảy qua từng **stage**, mỗi stage biến đổi rồi đưa xuống stage sau (giống pipe `|` Unix) — *định nghĩa*.
- `$lookup` = stage **JOIN** giữa collection — *cú pháp*.

**C — Một thứ, hai cách gọi (mapping SQL)**
- `$match` ⟺ WHERE; `$group`+`$sum` ⟺ GROUP BY; `$match` (sau group) ⟺ HAVING; `$lookup` ⟺ JOIN — cùng khái niệm, hai cú pháp.

**Xương sống:** pipeline = chuỗi stage biến đổi; `$vectorSearch` là một stage → hiểu pipeline trước rồi mới làm vector search.

---

## [11] Connection string
> Chủ yếu **cú pháp (B)** với hai mắt xích nhân quả.

**A — Nhân quả**
- **`mongodb+srv://`** dùng **DNS seedlist discovery** **=>** MongoDB tự tra DNS tìm node, không phải liệt kê từng host — *vì* danh sách node lấy từ DNS.
- tạo `MongoClient` **mỗi request** **=>** cạn connection pool — *vì* mỗi client mở pool riêng, nhiều client = cạn.

**B — Ghi nhớ**
- cấu trúc: `mongodb+srv://<user>:<pass>@<cluster>.mongodb.net/<db>?options` (scheme/credentials/host/db/options) — *cú pháp*.
- `w=majority` = **write concern**; `retryWrites=true` = tự thử lại write khi lỗi mạng thoáng qua — *cú pháp/tên*.

**Xương sống:** `mongodb+srv` tự tìm node qua DNS; tái sử dụng **một** MongoClient cho cả app (nó quản pool).

---

## [12] Embedding vs Referencing
**A — Nhân quả**
- **embed** (nhét sub-document/mảng vào document cha) **=>** **1 lần đọc cực nhanh** — *vì* mọi thứ nằm trong một document.
- **reference** (lưu `_id` document khác) **=>** cần `$lookup`/nhiều query — *vì* dữ liệu ở nơi khác, phải join.
- embed **unbounded array** **=>** document phình >16MB — *vì* mảng lớn vô giới hạn đụng trần 16MB.

**B — Ghi nhớ**
- nguyên tắc: **"data accessed together, stored together"** — *nguyên tắc cần nhớ*.
- embed hợp quan hệ "chứa"/1-vài; reference hợp many-to-many/dữ liệu lớn đổi nhiều — *định nghĩa*.

**Xương sống:** đọc chung thì embed (một phát, nhanh); dữ liệu lớn/đổi nhiều thì reference ($lookup) — theo "accessed together, stored together".

---

## [13] MongoDB Atlas
> Chủ yếu **fact/định nghĩa (B)**.

**A — Nhân quả**
- Atlas **fully-managed** (backup/monitoring/scaling/security/HA/failover) **=>** bạn tập trung code, Atlas lo vận hành — *vì* nhà cung cấp gánh phần ops.

**B — Ghi nhớ**
- **Atlas** = bản cloud fully-managed; có **high availability** (đa node, tự failover), **global clusters** (đa vùng low latency) — *định nghĩa/tính năng*.
- **free tier M0** đủ để học và làm lab vector search — *fact*.

**Xương sống:** Atlas quản lý hộ toàn bộ vận hành → bạn chỉ code.

---

## [14] WiredTiger (storage engine)
**A — Nhân quả**
- **document-level concurrency control** **=>** hai write vào hai document khác nhau **không khoá nhau** — *vì* khoá ở mức document, không phải cả bảng như thời xưa.
- **working set không vừa RAM** **=>** đĩa bị đọc liên tục (**thrashing**) **=>** latency tăng — *vì* phải nạp từ đĩa thay vì đọc từ RAM. **Bottleneck kinh điển.**

**B — Ghi nhớ**
- **WiredTiger** = storage engine mặc định từ **3.2** (MMAPv1 đã loại) — *fact/version*.
- **compression** snappy/zstd cho data + index — *tên*.
- **WiredTiger cache** = RAM giữ working set, mặc định **~50% (RAM−1GB)**, từ **8.2** set theo **%RAM** — *con số*.

**Xương sống:** WiredTiger khoá theo document (song song tốt); cache giữ working set trong RAM — không vừa RAM = thrashing = chậm.

---

## [15] Replica set (replication)
**A — Nhân quả**
- **Primary** là node **duy nhất** nhận write; primary chết **=>** cụm phải **election** bầu primary mới **=>** tự failover, app không sập — *vì* có node dự phòng cùng dữ liệu để thay thế.
- trong lúc bầu **=>** write tạm pause — *vì* chưa có ai được quyền nhận write.

**B — Ghi nhớ**
- **replica set** = nhiều node giữ **cùng dữ liệu**; **Secondary** sao chép bằng áp lại **oplog** (operations log) — *định nghĩa/tên*.
- **election RAFT-based** từ **4.0**, bầu trong vài giây — *fact/version*.

**Xương sống:** replica set = nhiều bản sao; một primary nhận write; mất primary → election → failover vài giây (write pause tạm thời).

---

## [16] Write / Read concern
**A — Nhân quả**
- **`w:1`** (primary xác nhận là xong) **=>** nhanh nhưng có thể **mất data** nếu primary chết trước khi replicate — *vì* chưa nhân bản, mất primary là mất luôn.
- **`w:"majority"`** (đa số node ghi mới tính thành công) **=>** bền hơn — *vì* đa số đã có nên một node chết vẫn còn.
- đọc **secondary** **=>** có thể trễ = **eventual consistency** — *vì* secondary sao chép có độ trễ.
- **`readConcern:"majority"`** **=>** không bị rollback — *vì* chỉ đọc data đã đa số commit.

**B — Ghi nhớ**
- **write concern `w`**; `w:"majority"` là **mặc định từ 5.0** — *tên/version*.
- **read preference** (đọc từ đâu) vs **read concern** (mức nhất quán) — *định nghĩa*.

**Xương sống:** w càng chặt (1 → majority) càng bền nhưng chậm; đọc secondary rẻ nhưng có thể cũ.

---

## [17] CAP: MongoDB nghiêng CP
**A — Nhân quả**
- mất primary **=>** cụm tạm **không nhận write** cho tới khi bầu xong **=>** hy sinh **availability** để giữ **consistency** **=>** nghiêng **CP** — *vì* thà từ chối ghi còn hơn ghi ra trạng thái không nhất quán.

**B — Ghi nhớ**
- **CP** (consistency + partition tolerance) = MongoDB replica set; **AP** = Cassandra (vẫn ghi khi phân mảnh, nhất quán sau) — *định nghĩa quy ước (CAP theorem)*.

**Xương sống:** mất primary → ngừng write để giữ nhất quán → đó là chọn CP (bỏ A).

---

## [18] Sharding (scale ngang)
**A — Nhân quả**
- dữ liệu/throughput vượt sức một máy **=>** phải **shard** (chia qua nhiều node) — *vì* một máy có giới hạn.
- data rải nhiều shard **=>** cần **`mongos`** định tuyến query tới đúng shard — *vì* client không biết dữ liệu ở shard nào.

**B — Ghi nhớ**
- **Shard** = một replica set giữ **một phần** dữ liệu; **`mongos`** = router; **Config servers (CSRS)** = giữ metadata "dữ liệu nào ở shard nào"; data chia thành **chunk** theo **shard key**, **balancer** tự cân bằng — *định nghĩa/tên*.
- 8.0 phân phối nhanh hơn **~50x** + **reshard** không downtime — *con số/fact*.

**Xương sống:** vượt một máy → shard; mongos định tuyến, config servers giữ bản đồ, balancer cân chunk.

---

## [19] Ranged vs Hashed sharding
**A — Nhân quả**
- **Ranged** (chia theo khoảng) **=>** tốt cho range query nhưng **key tăng dần → hot shard** — *vì* giá trị gần nhau cùng shard (lợi cho range, nhưng bản ghi mới dồn một khoảng).
- **Hashed** (băm key) **=>** phân tán đều, tránh hot shard, nhưng **range query phải hỏi mọi shard** — *vì* giá trị gần nhau bị băm rải khắp nơi.

**B — Ghi nhớ**
- **Ranged / Hashed sharding** — *tên/định nghĩa*.

**Xương sống:** ranged = cục bộ query nhưng dễ hot shard; hashed = phân tán đều nhưng mất cục bộ query (một núm vặn đối xứng — xem Mẫu hình #4).

---

## [20] Shard key: quyết định sống còn
**A — Nhân quả**
- low cardinality (giới tính 2 giá trị) **=>** chia nhỏ kém — *vì* quá ít giá trị để phân tán.
- **timestamp** làm shard key **=>** mọi write mới dồn vào shard cuối (**hot shard**) — *vì* timestamp tăng đơn điệu, bản ghi mới luôn cùng khoảng cuối.
- **compound `{tenant_id, timestamp}`** **=>** query theo tenant chỉ chạm shard của tenant đó (**query isolation**) — *vì* dữ liệu một tenant gom cùng chỗ.

**B — Ghi nhớ**
- shard key là quyết định **khó đảo ngược nhất**, cần 3 tính chất: **high cardinality / even distribution / query isolation** — *checklist cần nhớ*.
- sửa hot shard: **hashed `_id`** hoặc **compound `{tenant_id, timestamp}`** — *ví dụ/công thức*.

**Xương sống:** shard key phải nhiều giá trị + phân tán đều + cô lập query; timestamp = hot shard; chọn đúng từ đầu (reshard vẫn tốn).

---

## [21] Đọc `explain` (đo hiệu năng)
**A — Nhân quả**
- `totalDocsExamined` ≫ `nReturned` **=>** index chưa chọn lọc tốt — *vì* phải xét nhiều document để trả về ít nghĩa là index lọc kém.

**B — Ghi nhớ**
- `explain("executionStats")`; **`COLLSCAN`** = quét toàn bộ (xấu); **`IXSCAN`** = dùng index (tốt); xem `totalDocsExamined` (muốn nhỏ), `nReturned` — *cú pháp/tên cần nhớ*.

**C — Một thứ, hai cách gọi**
- `COLLSCAN` ⟺ collection scan ([4]); `IXSCAN` ⟺ index scan — mã trong explain vs tên khái niệm.

**Xương sống:** explain cho biết COLLSCAN (xấu) hay IXSCAN (tốt); docs-examined ≫ returned = index kém.

---

## [22] Scale tỷ document (tư duy staff)
**A — Nhân quả**
- câu hỏi đầu là **"working set có vừa RAM không?"**; không vừa **=>** query đập đĩa → chết (**bottleneck #1**) — *vì* thrashing giết latency ([14]).
- một replica set chỉ có **một primary** **=>** giới hạn write ở một máy **=>** muốn 500k writes/s phải **shard** (nhiều primary) — *vì* một điểm ghi là nút thắt, chia shard = nhiều điểm ghi.
- index quá nhiều/lớn **=>** cạnh tranh RAM với data — *vì* cả hai đều cần nằm trong RAM.

**B — Ghi nhớ**
- (con số bài toán 5 tỷ document / 500k writes/s là *ví dụ*.)

**Xương sống:** working set vừa RAM là câu hỏi #1 → một primary giới hạn write → shard để có nhiều primary → index cũng phải vừa RAM.

---

## [23] ACID trong MongoDB
**A — Nhân quả**
- multi-document transaction **tốn hiệu năng** **=>** nên thiết kế **tránh** cần nó: nhúng dữ liệu để 1 document atomic là đủ — *vì* transaction đắt, tận dụng tính atomic sẵn có của single-document (nối với [12] embed).

**B — Ghi nhớ**
- **single-document là atomic** mặc định; **multi-document transaction** hỗ trợ từ **4.0** — *định nghĩa/version*.

**Xương sống:** single-doc atomic sẵn; transaction đa doc đắt → thiết kế embed để né.

---

## [24] Khung system design (feed 50 triệu user)
> Chain **thuần checklist (B)** — gói mọi thứ trên thành quy trình. Học thuộc trình tự.

**B — Ghi nhớ**
- **B1 Clarify** (read/write-heavy? real-time? cần vector search?) → **B2 Data model** (`posts` embed metadata + author snapshot, comments reference vì unbounded) → **B3 Index** (compound ESR, ví dụ `{author_id:1, created_at:-1}`) → **B4 Scale** (shard `posts` hashed `_id` hoặc `{author_id, created_at}`, coi chừng hot shard tác giả nổi tiếng; đọc secondary cho feed) → **B5 Trade-off + vector search** (nhúng embedding + `$vectorSearch`, không cần vector DB riêng) — *khung cần nhớ*.
- điểm ăn tiền: gắn mọi lựa chọn với **con số + trade-off có chủ đích** — *nguyên tắc*.

**Xương sống:** không (là khung tổng hợp, không phải chuỗi nhân quả mới).

---

# PHẦN 2 — CÁC MỤC TOÀN CỤC

## 7. XƯƠNG SỐNG TOÀN CỤC

> **relational buộc biết trước hình dạng (schema cứng) → dữ liệu đời đa dạng & đổi liên tục → cần DB không bắt biết trước = MongoDB (document, flexible schema, lưu BSON, trần 16MB/doc) → truy vấn không index = collection scan O(N), N lớn thì chết → index B-tree đưa O(N)→O(log N), nhưng mỗi index làm GHI chậm nên là trade-off → mô hình hoá quan hệ bằng embed (đọc một phát, nhanh) vs reference ($lookup) theo "accessed together, stored together" → khi cần HA & bền: replica set (một primary nhận write, secondary áp oplog, mất primary → election → failover) → mất primary thì PAUSE write để giữ nhất quán → nghiêng CP → khi write vượt sức một máy: shard để có nhiều primary → shard key là quyết định sống còn (cardinality / even distribution / query isolation), sai (vd timestamp) → hot shard → ở quy mô tỷ document, câu hỏi #1 là working set có vừa RAM (WiredTiger cache) không — không vừa = thrashing = chết.**

Các mắt xích trên **suy ra được** — hiểu là đủ. Mọi thứ khác (cú pháp CRUD/`explain`/connection string, con số 16MB/12 byte/50x, tên WiredTiger/oplog/mongos) là **từ vựng và số liệu treo lên khung này**.

---

## 8. MẪU HÌNH LẶP LẠI

**Mẫu hình #1 — Mọi lựa chọn là một TRADE-OFF có chủ đích** *(mẫu hình trùm của cả tài liệu)*
- index (đọc-nhanh vs ghi-chậm, [9]), write concern (`w:1` nhanh vs `w:majority` bền, [16]), ranged vs hashed ([19]), embed vs reference ([12]), CP vs AP ([17]), transaction (tiện vs đắt, [23]), đọc secondary (rẻ vs cũ, [16]).
- *Vì sao là một:* không lựa chọn nào miễn phí; mỗi cái được A thì mất B. Kỹ năng thật là **nêu rõ cái giá kèm con số**, không chỉ chọn.

**Mẫu hình #2 — Quét toàn bộ O(N) → cấu trúc tra nhanh O(log N)** *(trùng khuôn file 1: brute-force→ANN)*
- collection scan → index ([4], [8], [21]).
- *Vì sao là một:* ý tưởng gốc là **đừng chạm hết N**; xây cấu trúc sắp sẵn để tìm mà không quét.

**Mẫu hình #3 — RAM / working set là bottleneck (thrashing)** *(trùng file 1: RAM cho HNSW graph)*
- WiredTiger cache ([14]), scale tỷ document ([22]), index phải vừa RAM ([22]).
- *Vì sao là một:* thứ nóng phải nằm trong RAM; tràn RAM → đập đĩa → latency nổ. Câu hỏi đầu tiên khi scale luôn là "có vừa RAM không".

**Mẫu hình #4 — "Phân tán đều vs cục bộ query" (núm vặn shard key)**
- ranged vs hashed ([19]), 3 tính chất shard key ([20]).
- *Vì sao là một:* phân tán đều tránh hot shard nhưng làm query rải khắp; gom cục bộ giúp query nhưng dễ nghẽn. Shard key tốt phải cân cả hai (compound key là cách hoà giải).

**Mẫu hình #5 — "Một điểm ghi duy nhất = giới hạn write → nhân bản điểm ghi"**
- một primary/replica set ([15], [17]) → shard để có nhiều primary ([18], [22]).
- *Vì sao là một:* một node độc quyền write là trần scale ghi; cách gỡ là chia ra nhiều node cùng nhận write.

**Mẫu hình #6 — Khung 5 bước + "con số + trade-off"**
- [24] (giống hệt file 1). Mọi câu system design đi theo Clarify → Data model/Pipeline → Index → Scale → Trade-off & failure.

---

## 9. NHÓM B GỘP LẠI — DANH SÁCH PHẢI HỌC THUỘC

Phần **duy nhất** cần học thuộc (gộp cả từ các bảng trong file gốc). Học như từ vựng.

### 9.1 Con số & version
- document BSON tối đa **16 MB** (lớn hơn → GridFS).
- **ObjectId = 12 byte** = 4B timestamp + 5B random + 3B counter.
- WiredTiger cache mặc định **~50% (RAM−1GB)**; từ **8.2** theo **%RAM**.
- WiredTiger mặc định từ **3.2**; election RAFT & multi-document transaction từ **4.0**; `w=majority` + `mongosh` mặc định từ **5.0**; Queryable Encryption GA từ **7.0**.
- **MongoDB 8.x**: 8.0 sharding phân phối nhanh ~**50x**, đọc ~+36%, reshard không downtime.
- free tier **M0**.
- collection scan **O(N)** → index B-tree **O(log N)**.

### 9.2 Định nghĩa & tên gọi
- relational/fixed schema vs document/**flexible (schema-less)**; **NoSQL** = "Not Only SQL".
- **Document**(=row) / **Collection**(=table) / **Field**(=column) / nested value.
- **BSON** = Binary JSON; kiểu thêm: `int32/int64, double, Date, ObjectId, Binary, Decimal128`; **GridFS**.
- **`_id`** = primary key; **ObjectId** sinh client-side.
- **collection scan** / **index (B-tree)** / **compound index** / **ESR** (Equality→Sort→Range) / **covered query** / point lookup / range query.
- **aggregation pipeline** / **stage** / `$match`/`$group`/`$sort`/`$limit` / **`$lookup`**(=JOIN) / **`$vectorSearch`** (là một stage).
- **embed vs reference**; nguyên tắc **"data accessed together, stored together"**.
- **MongoDB Atlas** (fully-managed); global clusters; **M0**.
- **WiredTiger**; **document-level concurrency**; compression snappy/zstd; **working set**; **thrashing**.
- **replica set** / **Primary** / **Secondary** / **oplog** / **election** (RAFT).
- **write concern** (`w:1`, `w:majority`) / **read preference** / **read concern** (majority) / **eventual consistency**.
- **CAP**: **CP** (MongoDB) vs **AP** (Cassandra).
- **sharding** / **shard**(=replica set) / **`mongos`**(router) / **config servers (CSRS)** / **chunk** / **shard key** / **balancer**.
- **ranged vs hashed sharding**; **hot shard**.
- shard key 3 tính chất: **high cardinality / even distribution / query isolation**.
- **`COLLSCAN`** / **`IXSCAN`** / `totalDocsExamined` / `nReturned`.
- **single-document atomic** / **multi-document transaction**.

### 9.3 Cú pháp
- **CRUD**: `insertOne` / `find`, `find_one` / `updateOne` + `$set` / `deleteOne`; `mongosh`, `pymongo` (`MongoClient`).
- **connection string**: `mongodb+srv://<user>:<pass>@<cluster>.mongodb.net/<db>?options`; DNS seedlist; `w=majority`; `retryWrites=true`; tái dùng **một** `MongoClient`.
- **`explain("executionStats")`**.
- compound index ví dụ `{author_id:1, created_at:-1}`; shard key ví dụ hashed `_id`, compound `{tenant_id, timestamp}`.

---

## 10. BỘ CÂU HỎI "VÌ SAO" (luyện tái tạo — không kèm đáp án)

> **Cách luyện:** che toàn bộ tài liệu, trả lời bằng lời của mình. Chỗ nào ấp úng = **lỗ hổng cần đào**, không phải "chưa thuộc". Đi theo logic, đừng nhớ chữ.

1. Vì sao relational buộc bạn phải biết trước hình dạng dữ liệu, và vì sao đó là vấn đề trong thực tế?
2. Vì sao query không index trên 100 triệu document là thảm hoạ, và index B-tree sửa nó thế nào (từ O gì sang O gì)?
3. Vì sao thêm index làm write chậm đi — và vì sao lời khuyên là "đừng index bừa"?
4. Vì sao ObjectId gần như tăng dần theo thời gian, và vì sao sinh nó ở client tránh được điểm nghẽn của auto-increment SQL?
5. Vì sao embed cho đọc nhanh còn reference cần nhiều query — nguyên tắc nào quyết định chọn cái nào?
6. Vì sao unbounded array là cái bẫy? (liên hệ giới hạn 16MB)
7. Vì sao khi scale, câu hỏi đầu tiên là "working set có vừa RAM không" chứ không phải tổng dung lượng?
8. Vì sao một replica set không tự chịu nổi 500k writes/s, và sharding giải quyết ra sao?
9. Vì sao dùng `timestamp` làm shard key gây hot shard, và hai cách sửa là gì?
10. Vì sao ranged sharding tốt cho range query nhưng hashed thì không — đánh đổi nằm ở đâu?
11. Vì sao mất primary khiến MongoDB tạm ngừng nhận write, và điều đó đặt nó vào CP chứ không AP?
12. Vì sao `w:1` nhanh nhưng có thể mất data, còn `w:"majority"` bền hơn?
13. Vì sao đọc từ secondary có thể trả về data cũ (eventual consistency)?
14. Vì sao MongoDB khuyên tránh multi-document transaction, và thiết kế thay thế là gì?
15. Nếu chỉ nhớ MỘT nguyên lý xuyên suốt cả tài liệu, đó là gì? (gợi ý: mọi lựa chọn là một trade-off có chủ đích)

---

## CHIẾN LƯỢC HỌC (ngắn)
- **Nhóm A:** tự hỏi "vì sao", hiểu là xong — đừng chép lại. Phần lớn tài liệu này là A.
- **Nhóm B:** học thuộc riêng như từ vựng (mục 9). Số lượng ít so với tổng.
- **Cách học đúng = tái tạo:** che bản gốc, tự dựng lại chuỗi theo logic (mục 10), không chép nhiều lần.
