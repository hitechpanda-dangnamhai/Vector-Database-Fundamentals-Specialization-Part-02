# Introduction to MongoDB — Nền tảng Document Database
> Chain gối đầu: đuôi node trước = đầu node sau. Ưu tiên độ phủ. Thuật ngữ giữ tiếng Anh, giải thích tiếng Việt. (Đối chiếu docs MongoDB 8.x, giữa 2026)

---

## CHAIN — Vấn đề nền tảng (tại sao MongoDB tồn tại)
**relational database** (MySQL, Postgres) bắt định nghĩa **bảng cứng**, cột cố định TRƯỚC => user có cấu trúc khác nhau → phải tạo cột thừa (để null) hoặc tách chục bảng rồi **JOIN** => thêm field mới → phải `ALTER TABLE`, đôi khi khoá cả bảng => gốc rễ: **dữ liệu thật đời không đều đặn như bảng và đổi liên tục** => relational DB muốn bạn biết trước hình dạng dữ liệu, mà thực tế bạn không biết => cần một DB không bắt biết trước hình dạng → **MongoDB**

## CHAIN — Analogy → định nghĩa MongoDB
SQL giống **tủ hồ sơ ngăn cố định**: mọi tờ khai phải cùng một mẫu, điền đủ mọi ô => MongoDB giống **thư mục đựng tờ giấy tự do**: mỗi tờ ghi tuỳ ý, không bắt cùng mẫu => thêm thông tin? ghi thêm vào tờ đó, không sửa mẫu cả tủ => những "tờ giấy" cùng loại (tất cả user) gom vào một **collection** => vậy **MongoDB = document-oriented NoSQL database**, lưu dữ liệu dạng document giống JSON, không cần **fixed schema**

## CHAIN — Thuật ngữ lõi (document → collection → field)
**Document** = một bản ghi, cặp **field–value** giống JSON, ví dụ `{"name":"John","age":30}` => (chính xác: field–value trong document, không phải key-value store thuần như Redis) => nhiều document gom thành **Collection** = tương đương **table** SQL, nhưng document **không bắt buộc cùng cấu trúc** => mỗi "cột" trong document là một **Field** => value của field có thể là số, chuỗi, mảng, hoặc **document lồng nhau (nested)** => nhóm DB không theo mô hình bảng quan hệ cứng gọi là **NoSQL** ("Not Only SQL") => đặc tính "không khai báo cấu trúc trước" = **schema-less / flexible schema**

## CHAIN — Collection scan → cần index
trong cùng collection, hai document có thể cấu trúc khác nhau (mảng `phones`, nested `company`) — SQL không cho dễ => muốn tìm user "John Doe" khi chưa có index: mở collection → duyệt **từng document** → so `name == "John Doe"` => cách quét toàn bộ đó gọi là **collection scan**, độ phức tạp **O(N)** => 3 document thì ổn, 100 triệu user thì thảm hoạ => đó là lý do cần **index**

## CHAIN — CRUD
4 thao tác nền tảng của mọi DB = **CRUD** => **C**reate = `insertOne` (chèn document) => **R**ead = `find`/`find_one` (tìm document) => **U**pdate = `updateOne` với `$set` (sửa field) => **D**elete = `deleteOne` (xoá) => làm được bằng `mongosh` (shell) và Python `pymongo` (`MongoClient` → chọn db → chọn collection, tạo lazy khi ghi lần đầu)

## CHAIN — BSON (thứ MongoDB thực sự lưu)
"JSON-like" đúng nhưng chưa đủ: trên đĩa MongoDB lưu **BSON** (Binary JSON) => BSON là dạng nhị phân của JSON, thêm **kiểu dữ liệu** JSON không có: `int32/int64`, `double`, `Date`, `ObjectId`, `Binary`, `Decimal128` => BSON **nhanh parse** và tiết kiệm hơn text JSON => giới hạn phải nhớ: **một document tối đa 16 MB** => cần lớn hơn → dùng **GridFS** hoặc tách document

## CHAIN — `_id` và ObjectId
mỗi document bắt buộc có field **`_id` duy nhất** (primary key) => nếu không cung cấp, MongoDB tự sinh **ObjectId** => ObjectId = **12 byte** = timestamp (4B) + ngẫu nhiên (5B) + counter (3B) => vì có timestamp nên ObjectId **gần như tăng dần theo thời gian** => nên sort theo `_id` ≈ sort theo thời gian tạo => ObjectId sinh ở **client**, không round-trip tới server → không nghẽn "auto-increment" như SQL

## CHAIN — Index B-tree (O(N) → O(log N))
không index → mọi query là collection scan **O(N)** => **index** (mặc định **B-tree**) là cấu trúc sắp xếp sẵn giúp tìm nhanh **O(log N)** => index nhiều field gọi là **compound index**, thứ tự field RẤT quan trọng => quy tắc thứ tự: **ESR** = **E**quality (lọc bằng) → **S**ort (sắp xếp) → **R**ange (khoảng) => sai thứ tự ESR = index vô dụng, query vẫn scan => công cụ kiểm tra query có dùng index không là **`explain()`**

## CHAIN — Index internals & Big-O
index B-tree cho **point lookup** (tìm giá trị bằng) = **O(log N)** thay O(N) => cho **range query** (`age>18`) = duyệt tuần tự trên lá cây, hiệu quả => nếu index chứa đủ mọi field query cần → **covered query**, trả kết quả không cần đọc document (chỉ đọc index) → rất nhanh => nhưng mỗi index làm **write chậm hơn** (mỗi insert/update phải cập nhật mọi index) + tốn RAM/đĩa => nên index là **trade-off đọc-nhanh vs ghi-chậm**, đừng index bừa

## CHAIN — Aggregation pipeline
ngoài `find`, MongoDB có **aggregation pipeline**: dữ liệu chảy qua từng **stage**, mỗi stage biến đổi rồi đưa xuống stage sau (giống pipe `|` Unix) => stage hay dùng: `$match` (như WHERE) → `$group` (gom nhóm, `$sum`) → `$match` (như HAVING) → `$sort` → `$limit` => stage `$lookup` thực hiện **JOIN** giữa các collection => và vector search của MongoDB **`$vectorSearch` chính là một aggregation stage** => nên hiểu pipeline là điều kiện tiên quyết để làm vector search sau này

## CHAIN — Connection string
connection string: `mongodb+srv://<user>:<pass>@<cluster>.mongodb.net/<db>?options` => phần tách: scheme / credentials / host (cluster) / db / options => **`mongodb+srv://`** dùng **DNS seedlist discovery** — MongoDB tự tra DNS tìm các node, không phải liệt kê từng host => option **`w=majority`** = **write concern** (đa số node nhận mới tính thành công) => option **`retryWrites=true`** = tự thử lại write khi lỗi mạng thoáng qua => best practice: tái sử dụng **một** `MongoClient` cả app (nó quản connection pool) — tạo client mỗi request → cạn connection

## CHAIN — Embedding vs Referencing
MongoDB không JOIN mặc định → câu hỏi lớn: nhét dữ liệu liên quan **vào trong** document (embed) hay để **riêng** rồi tham chiếu (reference)? => **embed** = nhét sub-document/mảng vào document cha → **1 lần đọc cực nhanh**, hợp quan hệ "chứa"/1-vài => **reference** = lưu `_id` document khác → cần `$lookup`/nhiều query, hợp many-to-many/dữ liệu lớn đổi nhiều => nguyên tắc: **"data accessed together, stored together"** => địa chỉ user → embed; danh sách 10 triệu đơn hàng → reference => rủi ro embed: document phình >16MB (unbounded array)

## CHAIN — MongoDB Atlas
**Atlas** = bản cloud **fully-managed** => tự lo backup, monitoring, scaling, security (encryption, RBAC, auth) => và **high availability**: dữ liệu trải nhiều node, tự **failover** khi 1 node chết => và **global clusters** (deploy đa vùng cho low latency) => nghĩa là bạn tập trung code, Atlas lo vận hành => **free tier M0** đủ để học và làm lab vector search

## CHAIN — WiredTiger (storage engine)
từ MongoDB 3.2, **WiredTiger** là storage engine mặc định (MMAPv1 cũ đã bị loại) => **document-level concurrency control**: hai write vào hai document khác nhau **không khoá nhau** (khác khoá cả bảng thời xưa) => WiredTiger có **compression** dữ liệu + index (snappy/zstd) tiết kiệm đĩa => và **WiredTiger cache** = phần RAM giữ **working set**, mặc định ~50% (RAM−1GB), từ 8.2 set theo **% RAM** => **working set không vừa RAM = đĩa bị đọc liên tục (thrashing) = latency tăng** — bottleneck kinh điển

## CHAIN — Replica set (replication)
**replica set** = nhiều node giữ **cùng dữ liệu** => **Primary** = node duy nhất nhận write => **Secondary** sao chép dữ liệu từ primary bằng cách áp lại **oplog** (operations log — nhật ký mọi thao tác ghi) => primary chết → secondary tổ chức **election (RAFT-based, từ 4.0)** bầu primary mới trong vài giây → tự failover, app không sập => write tạm pause trong lúc bầu

## CHAIN — Write/Read concern
độ bền write đo bằng **write concern `w`** => `w:1` = primary xác nhận là xong (nhanh, có thể mất data nếu primary chết trước khi replicate) => `w:"majority"` = **đa số node** ghi mới tính thành công (bền hơn, **mặc định từ 5.0**) => phía đọc có **read preference** (đọc primary mới nhất, hay secondary giảm tải nhưng có thể trễ = **eventual consistency**) => và **read concern**: `readConcern:"majority"` chỉ đọc data đã đa số commit (không bị rollback)

## CHAIN — CAP: MongoDB nghiêng CP
mất primary → cụm tạm **không nhận write** cho tới khi bầu xong primary mới => tức hy sinh **availability** để giữ **consistency** => nên MongoDB replica set nghiêng **CP** (consistency + partition tolerance) => đối lập: Cassandra nghiêng **AP** (vẫn ghi được khi phân mảnh, nhất quán sau)

## CHAIN — Sharding (scale ngang)
khi dữ liệu/throughput vượt sức một máy → **shard**: chia dữ liệu qua nhiều node => **Shard** = mỗi shard là một replica set giữ **một phần** dữ liệu => **`mongos` (router)** = cổng vào, định tuyến query tới đúng shard => **Config servers (CSRS)** = giữ metadata "dữ liệu nào ở shard nào" => dữ liệu chia thành **chunk** theo **shard key**, **balancer** tự cân bằng chunk giữa các shard => 8.0 phân phối nhanh hơn **~50x** + hỗ trợ **reshard** (đổi shard key) không downtime

## CHAIN — Ranged vs Hashed sharding
shard key có hai kiểu chia => **Ranged sharding** = chia theo khoảng giá trị → tốt cho range query nhưng dễ **hot shard** nếu key tăng dần => **Hashed sharding** = băm key → phân tán đều, tránh hot shard, nhưng range query phải hỏi mọi shard => chọn kiểu nào phụ thuộc chất lượng shard key

## CHAIN — Shard key: quyết định sống còn
shard key là quyết định **khó đảo ngược nhất**, cần 3 tính chất => **High cardinality** = nhiều giá trị khác nhau để chia nhỏ (giới tính 2 giá trị = tệ) => **Even distribution** = phân tán đều để không hot shard => **Query isolation** = query phổ biến chỉ chạm một/ít shard, không fan-out tất cả => ví dụ sai kinh điển: `timestamp` làm shard key → mọi write mới dồn vào shard cuối (hot shard) => sửa: **hashed `_id`** (phân tán đều) hoặc **compound `{tenant_id, timestamp}`** (cô lập theo tenant) => 8.0 cho reshard không downtime nhưng vẫn tốn → chọn đúng từ đầu vẫn rẻ hơn nhiều

## CHAIN — Đọc `explain` (đo hiệu năng)
`explain("executionStats")` cho biết query planner chọn gì => **`COLLSCAN`** = đang quét toàn bộ (xấu) => **`IXSCAN`** = dùng index (tốt) => xem `totalDocsExamined`: muốn ~ nhỏ => `totalDocsExamined` ≫ `nReturned` = index chưa chọn lọc tốt => đọc `explain` là kỹ năng phân biệt trình độ

## CHAIN — Scale tỷ document (tư duy staff)
bài toán 5 tỷ document, 500k writes/s, đọc toàn cầu => câu hỏi đầu KHÔNG phải "tổng bao nhiêu TB" mà **"working set có vừa RAM (WiredTiger cache) không?"** => nếu không vừa → mọi query đập đĩa → chết (bottleneck #1) => một replica set chỉ có **một primary** → giới hạn write ở một máy => muốn 500k writes/s → phải **shard**, phân tán write qua nhiều primary => đồng thời **index phải vừa RAM**; index quá nhiều/lớn → cạnh tranh RAM với data

## CHAIN — ACID trong MongoDB
mỗi thao tác **single-document là atomic** mặc định => từ **4.0** hỗ trợ **multi-document transaction** => nhưng transaction **không phải thế mạnh**, tốn hiệu năng => nên thiết kế nên tránh cần nó: nhúng dữ liệu để 1 document atomic là đủ

## CHAIN — Khung system design (feed 50 triệu user)
gặp câu "thiết kế social feed 50 triệu user với MongoDB" => **B1 Clarify**: read-heavy hay write-heavy? feed real-time hay chấp nhận trễ? cần vector search không? => **B2 Data model**: collection `posts` embed metadata + author snapshot (tránh JOIN khi đọc feed), `users`, `follows`; comments dùng reference vì unbounded => **B3 Index**: compound theo ESR, ví dụ `{author_id:1, created_at:-1}` => **B4 Scale**: shard `posts` theo hashed `_id` hoặc `{author_id, created_at}` (coi chừng hot shard tác giả nổi tiếng); replica set HA; đọc secondary cho feed (chấp nhận trễ) => **B5 Trade-off + vector search**: nhúng embedding vào `posts` + `$vectorSearch` → không cần vector DB riêng, tránh đồng bộ 2 nguồn => điểm ăn tiền: gắn mọi lựa chọn với **con số + trade-off có chủ đích**

---

## BẢNG — Đối chiếu SQL ↔ MongoDB

| Relational (SQL) | MongoDB |
|---|---|
| Database | Database |
| Table | Collection |
| Row | Document |
| Column | Field |
| JOIN | Embedding hoặc `$lookup` |
| Primary key | `_id` (tự động) |

## BẢNG — Embedding vs Referencing

| | Embedding (nhúng) | Referencing (tham chiếu) |
|---|---|---|
| Cách | Nhét sub-document/mảng vào document cha | Lưu `_id` của document khác |
| Đọc | 1 lần đọc, cực nhanh | Cần `$lookup` / nhiều query |
| Khi nào | Quan hệ "chứa", đọc chung, 1-vài | Many-to-many, dữ liệu lớn/đổi nhiều |
| Rủi ro | Document phình >16MB, trùng lặp dữ liệu | Thêm query, phải tự quản nhất quán |

> Nguyên tắc: **"data accessed together, stored together."**

## BẢNG — Ba lỗi thường gặp

| Lỗi | Hậu quả | Cách tránh |
|---|---|---|
| **Query không index** | Nhanh lúc dev (ít data), sập lúc prod | Luôn `explain()`, tạo index cho field hay query |
| **Unbounded array** (nhúng mọi comment vào bài viết) | Sớm muộn vượt 16MB | Reference khi mảng lớn không giới hạn |
| **Tạo `MongoClient` mỗi request** | Cạn connection pool, latency vọt | Một client dùng chung cả vòng đời app |

## BẢNG — Edge case (Advanced)

| Edge case | Vấn đề | Xử lý |
|---|---|---|
| **Jumbo chunk / hot shard** | Shard key tăng đơn điệu → write dồn 1 shard | Hashed / compound shard key |
| **Orphaned documents** | Sau di chuyển chunk, bản "mồ côi" còn sót | Cẩn thận filter; cleanup |
| **Rollback trên replica set** | Primary cũ chết trước khi replicate → write bị rollback | `w:"majority"` để tránh mất data ngầm |
| **Document 16MB & unbounded array** | Query/insert fail bất ngờ khi document phình | Reference thay embed |

## BẢNG — Khi nào NÊN / KHÔNG NÊN dùng MongoDB

| | Tình huống |
|---|---|
| ✅ **NÊN** | Schema linh hoạt/đổi nhanh; document tự nhiên (catalog, profile, CMS, event); cần scale ngang; vector search + operational data cùng chỗ |
| ❌ **KHÔNG** | Giao dịch phức tạp nhiều bảng, toàn vẹn mạnh (ngân hàng, kế toán) → **PostgreSQL** |
| ❌ **KHÔNG** | Ghi cực lớn, cần AP/luôn-ghi-được, multi-DC active-active → **Cassandra** (masterless) |
| ❌ **KHÔNG** | Phân tích ad-hoc SQL phức tạp, JOIN nhiều bảng → data warehouse (Snowflake/BigQuery) |

## BẢNG — So sánh MongoDB / PostgreSQL / Cassandra

| Tiêu chí | MongoDB | PostgreSQL | Cassandra |
|---|---|---|---|
| Mô hình | Document | Quan hệ | Wide-column |
| Schema | Linh hoạt | Cứng (mạnh mẽ) | Bán linh hoạt |
| Nhất quán | CP (mặc định mạnh) | Mạnh (ACID) | AP (eventual, tunable) |
| Scale write | Sharding | Chủ yếu vertical | Xuất sắc (masterless) |
| JOIN | `$lookup` (hạn chế) | Xuất sắc | Không khuyến khích |
| Hợp khi | Document, đổi nhanh | Giao dịch, toàn vẹn | Ghi lớn, HA đa vùng |

## BẢNG — Cost / Latency / Failure / Monitoring (staff)

| Mục | Chi tiết |
|---|---|
| **Cost** | Chi phối bởi **RAM** (working set + index) + storage; Atlas theo tier + I/O. Mẹo: compression, **TTL index** tự xoá data cũ, archive cold storage |
| **Latency** | Đọc index-in-RAM ~dưới ms; đập đĩa ~chục ms; **p99** giết UX. Đọc secondary giảm tải nhưng đánh đổi độ mới (staleness) |
| **Failure modes** | Primary chết → vài giây election (write pause); working set tràn RAM → thrashing; hot shard → nghẽn cục bộ; unbounded array → document fail |
| **Monitoring bắt buộc** | Replication lag, cache hit ratio (WiredTiger), p95/p99, số connection, `COLLSCAN` rate, chunk distribution, **oplog window** (đủ dài để secondary bắt kịp) |

## BẢNG — Ghi chú cập nhật (giữa 2026)

| Mục | Cập nhật |
|---|---|
| Version | **MongoDB 8.x** (8.0/8.1/8.2); WiredTiger mặc định (MMAPv1 bỏ từ lâu) |
| 8.0 | Sharding phân phối data nhanh hơn ~**50x**, đọc nhanh tới ~36%, `bulkWrite` đa collection, reshard shard key không downtime |
| 8.2 | Cấu hình WiredTiger cache theo **% RAM** |
| Mặc định | `w=majority` từ 5.0; `mongosh` là shell mặc định từ 5.0; **Queryable Encryption** GA từ 7.0 |

## BẢNG — Mental models / analogy

| Analogy | Ý |
|---|---|
| Tủ hồ sơ mẫu cứng (SQL) vs thư mục giấy tự do (MongoDB) | Fixed schema vs flexible schema |
| Index = mục lục sách | Không có nó phải đọc từng trang |
| Pipeline = dây chuyền nhà máy / pipe Unix | Data chảy qua từng trạm xử lý |
| Replica set = đội có đội trưởng | Primary chỉ huy, chết thì cả đội bầu ngay |
| Sharding = thư viện nhiều chi nhánh, mongos là quầy chỉ đường | Chia data + router định tuyến |

## BẢNG — Keyword cheatsheet

| Keyword | Định nghĩa 1 dòng |
|---|---|
| Document | Bản ghi field–value dạng JSON; đơn vị dữ liệu cơ bản |
| Collection | Nhóm document; tương đương table SQL |
| BSON | Binary JSON lưu trên đĩa; giới hạn 16MB/document |
| `_id` / ObjectId | Primary key duy nhất; ObjectId 12-byte, gần như tăng theo thời gian |
| Flexible schema | Không cần định nghĩa cấu trúc trước |
| CRUD | Create, Read, Update, Delete |
| Index (B-tree) | O(N)→O(log N); trade-off ghi chậm hơn |
| Compound index / ESR | Index nhiều field; sắp Equality→Sort→Range |
| Aggregation pipeline | Chuỗi stage biến đổi dữ liệu; nền của `$vectorSearch` |
| `$lookup` | Stage JOIN giữa collection |
| Embedding vs Referencing | Nhúng vào document vs lưu tham chiếu `_id` |
| WiredTiger | Storage engine mặc định; document-level locking + compression + cache |
| Replica set | Nhóm node cùng data; primary + secondary + oplog + election |
| Oplog | Nhật ký thao tác ghi để secondary sao chép |
| Write concern (`w`) | Độ bền write; `majority` mặc định từ 5.0 |
| Read concern / preference | Đọc từ đâu và mức nhất quán |
| Sharding | Chia data qua nhiều node để scale ngang |
| Shard key | Field quyết định cách chia data; chọn sai rất khó sửa |
| mongos / config server | Router định tuyến / kho metadata sharding |
| MongoDB Atlas | Bản cloud fully-managed (backup, HA, scaling, security) |

---

## TỪ KHÓA MỒI (mỗi chain 1 từ)
- Vấn đề nền tảng → **bảng cứng**
- Analogy → định nghĩa → **thư mục giấy tự do**
- Thuật ngữ lõi → **field–value**
- Collection scan → **O(N)**
- CRUD → **Create-Read-Update-Delete**
- BSON → **Binary JSON**
- `_id` / ObjectId → **12 byte**
- Index B-tree → **ESR**
- Index internals → **covered query**
- Aggregation pipeline → **stage**
- Connection string → **mongodb+srv**
- Embedding vs Referencing → **accessed together**
- Atlas → **fully-managed**
- WiredTiger → **working set**
- Replica set → **oplog**
- Write/Read concern → **w:majority**
- CAP → **CP**
- Sharding → **mongos**
- Ranged vs Hashed → **hot shard**
- Shard key → **cardinality**
- Đọc explain → **IXSCAN**
- Scale tỷ document → **working set vừa RAM**
- ACID → **multi-document transaction**
- System design feed → **clarify**

---

## ĐÃ PHỦ
- ✅ Vấn đề nền tảng: relational bảng cứng, ALTER TABLE khoá bảng, dữ liệu đời không đều
- ✅ Analogy tủ hồ sơ vs thư mục giấy; định nghĩa MongoDB = document-oriented NoSQL, JSON-like, no fixed schema
- ✅ Thuật ngữ: Document, Collection (=table), Field (=column), nested value, NoSQL (Not Only SQL), schema-less; bảng SQL↔Mongo
- ✅ Collection scan O(N) → lý do cần index; ví dụ 2 document khác cấu trúc
- ✅ CRUD (mongosh + pymongo), MongoClient/db/collection lazy
- ✅ BSON: binary, thêm kiểu (int32/64, double, Date, ObjectId, Binary, Decimal128), nhanh parse, **16MB limit**, GridFS
- ✅ `_id`/ObjectId: 12 byte (4B timestamp + 5B random + 3B counter), gần như tăng theo thời gian, sinh client-side
- ✅ Index B-tree O(N)→O(log N); compound index; **ESR**; explain()
- ✅ Index internals: point lookup O(log N), range query, **covered query**, trade-off write chậm + tốn RAM/đĩa
- ✅ Aggregation pipeline: stage, $match/$group/$sort/$limit, $lookup=JOIN, $vectorSearch là stage
- ✅ Connection string: scheme/credentials/host/db/options, **mongodb+srv = DNS seedlist**, w=majority, retryWrites, reuse 1 MongoClient
- ✅ Embedding vs Referencing + bảng + "accessed together, stored together"
- ✅ Atlas: fully-managed, backup/monitoring/scaling/security/HA/global clusters, **free M0**
- ✅ WiredTiger: mặc định từ 3.2, document-level concurrency, compression snappy/zstd, cache ~50%(RAM-1GB)→8.2 %RAM, working set thrashing
- ✅ Replica set: primary/secondary/oplog, **election RAFT-based từ 4.0**, failover vài giây
- ✅ Write concern w:1 vs w:majority (mặc định 5.0); read preference/read concern majority; eventual consistency
- ✅ CAP: MongoDB **CP** vs Cassandra **AP**
- ✅ Sharding: shard/mongos/config servers CSRS/chunk/balancer; ranged vs hashed; 8.0 ~50x + reshard no downtime
- ✅ Shard key 3 tính chất (cardinality, distribution, isolation), timestamp=hot shard, hashed _id/compound
- ✅ explain: COLLSCAN vs IXSCAN, totalDocsExamined vs nReturned
- ✅ Edge case: jumbo chunk/hot shard, orphaned documents, rollback, 16MB/unbounded
- ✅ Scale tỷ document: working set vừa RAM (bottleneck #1), shard để scale write (1 primary limit), index sizing
- ✅ ACID: single-doc atomic, multi-doc transaction từ 4.0 (tránh dùng)
- ✅ NÊN/KHÔNG NÊN + bảng MongoDB/Postgres/Cassandra
- ✅ Cost/latency/failure/monitoring; org impact; system design 5 bước feed
- ✅ Ghi chú 2026: 8.x, 8.0 ~50x/bulkWrite/reshard, 8.2 cache %RAM, w=majority & mongosh mặc định 5.0, Queryable Encryption GA 7.0
- ✅ Mental models + keyword cheatsheet

**Chưa đưa vào (chủ ý — không phải kiến thức):** các câu Self-check (1.6, 2.9), code đầy đủ (giữ ý cơ chế), câu hỏi phỏng vấn & one-liner (lặp ý đã có trong chain/bảng), lời dẫn/cảm xúc.
