# Introduction to MongoDB — Nền tảng Document Database
### Giáo trình từ Basic → Staff Engineer level

> **Nguồn:** Dựa trên bài giảng *"Introduction to MongoDB"* (định nghĩa MongoDB, kiến trúc, use cases, MongoDB Atlas, connection code). Bài gốc dừng ở mức tổng quan; những chỗ đào sâu vượt ngoài bài gốc được đánh dấu 🧩 **[Ngoài bài gốc]**.
> Đây là bài nền tảng của khoá **Vector Search với NoSQL** — bạn phải nắm chắc MongoDB *là gì* trước khi làm vector search trên nó. Thông tin đã đối chiếu docs MongoDB **8.x** (giữa 2026).

---

# Phần 0 — 🗺️ Bản đồ bài học (Overview)

Bài này dạy bạn **MongoDB là gì và tại sao nó tồn tại**: một **document-oriented NoSQL database** lưu dữ liệu dưới dạng document giống JSON, không bắt buộc **fixed schema**, giúp xử lý dữ liệu **unstructured / semi-structured** linh hoạt — thứ mà relational database (bảng cứng) làm rất vất vả. Nó giải quyết bài toán: doanh nghiệp hiện đại có dữ liệu đa dạng, thay đổi nhanh, khối lượng lớn, và cần scale ngang dễ dàng. Bài cũng giới thiệu **MongoDB Atlas** — bản cloud fully-managed — và cách kết nối tới database.

**Sau khi học xong, bạn sẽ làm được:**
- Giải thích MongoDB khác relational DB ở đâu và **khi nào nên / không nên** dùng nó.
- Đọc hiểu document, collection, `_id`/ObjectId, BSON.
- Làm CRUD thật bằng `mongosh` và Python (`pymongo`), viết aggregation pipeline cơ bản.
- Hiểu 3 trụ cột kiến trúc scale: **indexing, replication, sharding** — và cơ chế bên trong (WiredTiger, oplog, shard key).
- Thiết kế schema (embed vs reference), chọn shard key, và trả lời câu hỏi system design ở tầm staff.

**Mạch kiến thức basic → staff:**
- 🟢 **Basic:** document/collection là gì → JSON-like → so với bảng SQL → CRUD hello world.
- 🟡 **Intermediate:** BSON & ObjectId → index cơ bản → aggregation pipeline → connection string → schema design (embed vs reference) → Atlas.
- 🔴 **Advanced:** WiredTiger storage engine → index internals (B-tree, O(log n)) → replica set + oplog + elections → sharding + shard key + balancer → read/write concern.
- 🟣 **Staff:** scale tỷ document, chọn shard key (quyết định sống còn), hot shard, MongoDB vs Postgres vs Cassandra, CAP, cost/monitoring/failure, system design.
- 🎯 **Interview cheatsheet.**

---

# Phần 1 — 🟢 BASIC (Nền tảng)

## 1.1. Vấn đề thực tế trước

Bạn xây một app mạng xã hội. User A có: tên, email, 3 số điện thoại, sở thích. User B: tên, email, không số điện thoại, nhưng có địa chỉ công ty và 5 dự án. Trong **relational database** (MySQL, PostgreSQL), bạn phải định nghĩa **bảng cứng** với cột cố định *trước*. User có cấu trúc khác nhau → bạn phải tạo cột thừa (để null), hoặc tách ra chục bảng rồi JOIN mệt nghỉ. Mỗi lần thêm field mới → phải `ALTER TABLE`, đôi khi khoá cả bảng.

Vấn đề cốt lõi: **dữ liệu thật đời không đều đặn như bảng**, và **nó đổi liên tục**. Relational DB muốn bạn biết trước hình dạng dữ liệu; thực tế bạn không biết.

## 1.2. Analogy đời thường

Relational database giống một **tủ hồ sơ có ngăn cố định**: mọi tờ khai phải cùng một mẫu (form), điền đủ mọi ô. MongoDB giống một **thư mục đựng các tờ giấy tự do**: mỗi tờ (document) có thể ghi bao nhiêu thông tin tuỳ ý, không bắt cùng mẫu. Cần thêm thông tin? Cứ ghi thêm vào tờ đó, không phải sửa mẫu của cả tủ.

Những "tờ giấy" cùng loại (ví dụ tất cả user) được gom vào một **thư mục** = **collection**.

## 1.3. Định nghĩa & thuật ngữ

**MongoDB** = document-oriented NoSQL database, lưu dữ liệu dạng document giống JSON, không cần fixed schema.

> **Thuật ngữ (định nghĩa ngay lần đầu):**
> - **Document:** một bản ghi, dạng cặp **field–value** giống JSON. Ví dụ `{ "name": "John Doe", "age": 30 }`. *(Bài gốc gọi đây là "key-value pair" — chính xác hơn là **field–value trong một document**; MongoDB là document store, không phải key-value store thuần như Redis.)* 🧩
> - **Collection:** tập hợp các document, tương đương **table** trong SQL. Nhưng document trong cùng collection **không bắt buộc cùng cấu trúc**.
> - **Field:** một "cột" trong document (`name`, `age`). Value có thể là số, chuỗi, mảng, hoặc **document lồng nhau** (nested).
> - **NoSQL:** "Not Only SQL" — nhóm database không theo mô hình bảng quan hệ cứng.
> - **Schema-less / flexible schema:** không phải khai báo cấu trúc trước.

**Bảng đối chiếu SQL ↔ MongoDB (nhớ cái này là hiểu nửa bài):**

| Relational (SQL) | MongoDB |
|---|---|
| Database | Database |
| Table | Collection |
| Row | Document |
| Column | Field |
| JOIN | Embedding hoặc `$lookup` |
| Primary key | `_id` (tự động) |

## 1.4. Ví dụ chạy tay

Ta có collection `users`. Hai document, **cấu trúc khác nhau** — điều SQL không cho phép dễ dàng:

```json
// Document 1
{
  "_id": ObjectId("665f1a..."),   // MongoDB tự thêm nếu bạn không cung cấp
  "name": "John Doe",
  "email": "john@example.com",
  "phones": ["0901", "0902"]       // mảng — SQL phải tách bảng riêng
}

// Document 2 — thiếu phones, thừa company (hợp lệ trong cùng collection!)
{
  "_id": ObjectId("665f1b..."),
  "name": "Jane Smith",
  "email": "jane@example.com",
  "company": { "name": "Acme", "role": "CTO" }   // document lồng nhau
}
```

Muốn tìm user tên "John Doe", MongoDB làm thủ công (khi chưa có index) như sau:
1. Mở collection `users`.
2. Duyệt **từng document**, so `document.name == "John Doe"`.
3. Document 1 khớp → trả về. Document 2 không khớp → bỏ.

Đây là **collection scan** (quét toàn bộ), O(N). Với 3 document thì ổn; với 100 triệu user thì thảm hoạ → đó là lý do cần **index** (Phần 2–3).

## 1.5. Code "hello world" — CRUD

**Bằng `mongosh` (MongoDB Shell):**
```javascript
// CREATE — chèn document
db.users.insertOne({ name: "John Doe", email: "john@example.com", age: 30 })

// READ — tìm document
db.users.find({ name: "John Doe" })

// UPDATE — sửa field
db.users.updateOne({ name: "John Doe" }, { $set: { age: 31 } })

// DELETE — xoá
db.users.deleteOne({ name: "John Doe" })
```

**Bằng Python (`pymongo`):**
```python
# pip install pymongo
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["mydb"]          # chọn/ tạo database
users = db["users"]          # chọn/ tạo collection (tạo lazy khi ghi lần đầu)

# CREATE
users.insert_one({"name": "John Doe", "email": "john@example.com", "age": 30})

# READ
doc = users.find_one({"name": "John Doe"})
print(doc)   # {'_id': ObjectId(...), 'name': 'John Doe', ...}

# UPDATE
users.update_one({"name": "John Doe"}, {"$set": {"age": 31}})

# DELETE
users.delete_one({"name": "John Doe"})

client.close()
```

Bốn thao tác này = **CRUD** (Create, Read, Update, Delete) — nền tảng của mọi database.

## 1.6. ✅ Self-check Basic
1. Vì sao hai document trong cùng một collection có thể có cấu trúc khác nhau, còn hai row trong cùng một SQL table thì không?
2. Collection ↔ ? , Document ↔ ?, Field ↔ ? trong thuật ngữ SQL.
3. Nếu không có index, tìm một document theo `name` tốn độ phức tạp bao nhiêu, và tại sao?

---

# Phần 2 — 🟡 INTERMEDIATE (Vận dụng)

## 2.1. BSON — thứ MongoDB thực sự lưu (không phải JSON) 🧩

Bài gốc nói "JSON-like documents" — đúng nhưng chưa đủ. Trên đĩa, MongoDB lưu **BSON** (Binary JSON): dạng nhị phân của JSON, thêm **kiểu dữ liệu** mà JSON không có: `int32/int64`, `double`, `Date`, `ObjectId`, `Binary`, `Decimal128`... BSON nhanh để parse và tiết kiệm hơn text JSON.
- **Giới hạn quan trọng phải nhớ:** một document tối đa **16 MB**. Cần lớn hơn → dùng GridFS hoặc tách document.

## 2.2. `_id` và ObjectId

Mỗi document bắt buộc có field `_id` **duy nhất** (primary key). Nếu bạn không cung cấp, MongoDB tự sinh một **ObjectId** — 12 byte gồm: timestamp (4B) + giá trị ngẫu nhiên (5B) + counter (3B). Hệ quả hay bị hỏi:
- ObjectId **gần như tăng dần theo thời gian** → sort theo `_id` ≈ sort theo thời gian tạo.
- Sinh ở **client**, không cần round-trip tới server → không có nghẽn "auto-increment" như SQL.

## 2.3. Index — biến O(N) thành O(log N)

Không index → mọi query là collection scan O(N). Index (mặc định là **B-tree**) là cấu trúc sắp xếp sẵn giúp tìm nhanh:

```javascript
// Tạo index trên field email (1 = tăng dần)
db.users.createIndex({ email: 1 })

// Compound index (nhiều field) — thứ tự field RẤT quan trọng
db.users.createIndex({ country: 1, age: -1 })

// Xem query có dùng index không (công cụ vàng để debug hiệu năng)
db.users.find({ email: "john@example.com" }).explain("executionStats")
```

> 🧩 **[Ngoài bài gốc — quy tắc ESR]** Với compound index, sắp field theo thứ tự **E-S-R**: **E**quality (lọc bằng) → **S**ort (sắp xếp) → **R**ange (khoảng). Sai thứ tự = index vô dụng, query vẫn scan. Đây là lỗi hiệu năng kinh điển.

## 2.4. Aggregation pipeline — "dây chuyền xử lý" dữ liệu

Ngoài `find`, MongoDB có **aggregation pipeline**: dữ liệu chảy qua từng **stage**, mỗi stage biến đổi rồi đưa xuống stage sau (giống pipe `|` của Unix).

```python
# Đếm số user theo country, chỉ lấy country có >100 user, sắp giảm dần
pipeline = [
    {"$match":   {"age": {"$gte": 18}}},          # lọc (như WHERE)
    {"$group":   {"_id": "$country",              # gom nhóm theo country
                  "total": {"$sum": 1}}},          # đếm
    {"$match":   {"total": {"$gt": 100}}},         # lọc nhóm (như HAVING)
    {"$sort":    {"total": -1}},                    # sắp giảm dần
    {"$limit":   10}
]
for row in db.users.aggregate(pipeline):
    print(row)   # {'_id': 'VN', 'total': 3421}
```

> 🧩 Vector search của MongoDB (`$vectorSearch`) **chính là một aggregation stage** — nên hiểu pipeline là điều kiện tiên quyết để làm vector search ở các bài sau. `$lookup` là stage thực hiện "JOIN" giữa các collection.

## 2.5. Giải phẫu connection string (chính đoạn code trong bài giảng)

```
mongodb+srv://<user>:<pass>@<cluster>.mongodb.net/<db>?retryWrites=true&w=majority
└──┬───┘   └───┬───┘         └────┬──────┘          └┬┘ └──────────┬───────────┘
  scheme    credentials        host (cluster)       db          options
```
- **`mongodb+srv://`**: dùng **DNS seedlist discovery** — MongoDB tự tra DNS để tìm địa chỉ các node trong cluster, bạn không phải liệt kê từng host. (Bài giảng nhắc chính xác điểm này.)
- **`w=majority`**: **write concern** — ghi chỉ tính thành công khi đa số node đã nhận (xem Phần 3).
- **`retryWrites=true`**: tự thử lại write khi có lỗi mạng thoáng qua.

**Best practice code (bài gốc chưa nhấn):** tái sử dụng **một** `MongoClient` cho toàn app (nó quản lý connection pool sẵn); đừng tạo client mới mỗi request → cạn connection.

## 2.6. Schema design: Embedding vs Referencing 🧩 [Ngoài bài gốc — quyết định quan trọng nhất khi dùng MongoDB]

MongoDB không JOIN mặc định, nên câu hỏi lớn: nhét dữ liệu liên quan **vào trong** document (embed) hay để **riêng** rồi tham chiếu (reference)?

| | Embedding (nhúng) | Referencing (tham chiếu) |
|---|---|---|
| Cách | Nhét sub-document/mảng vào document cha | Lưu `_id` của document khác |
| Đọc | 1 lần đọc, cực nhanh | Cần `$lookup` / nhiều query |
| Khi nào | Quan hệ "chứa", đọc chung, 1-vài | Quan hệ many-to-many, dữ liệu lớn/đổi nhiều |
| Rủi ro | Document phình >16MB, trùng lặp dữ liệu | Thêm query, phải tự quản nhất quán |

Nguyên tắc thực chiến: **"data that is accessed together, is stored together."** Địa chỉ của user → embed. Danh sách 10 triệu đơn hàng của user → reference.

## 2.7. MongoDB Atlas — cloud fully-managed

Atlas tự lo backup, monitoring, scaling, security (encryption, RBAC, auth), **high availability** (dữ liệu trải trên nhiều node, tự failover khi 1 node chết), và **global clusters** (deploy đa vùng cho low latency). Nghĩa là bạn tập trung code, Atlas lo vận hành. **Free tier M0** đủ để học và làm lab vector search.

## 2.8. ⚠️ Ba lỗi thường gặp
1. **Query không có index** → chạy nhanh lúc dev (ít data), sập lúc prod (nhiều data). → Luôn `explain()` và tạo index cho field hay query.
2. **Nhúng mảng vô hạn (unbounded array)** — ví dụ nhúng mọi comment vào document bài viết → sớm muộn vượt 16MB. → Reference khi mảng có thể lớn không giới hạn.
3. **Tạo `MongoClient` mỗi request** → cạn connection pool, latency tăng vọt. → Một client dùng chung cả vòng đời app.

## 2.9. ✅ Self-check Intermediate
1. BSON khác JSON ở điểm nào, và giới hạn kích thước document là bao nhiêu?
2. Quy tắc ESR cho compound index nói gì?
3. Khi nào nên embed, khi nào nên reference? Cho một ví dụ mỗi loại.

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu)

## 3.1. WiredTiger — storage engine mặc định 🧩

Từ MongoDB 3.2, **WiredTiger** là storage engine mặc định (MMAPv1 cũ đã bị loại bỏ). Điểm cần nhớ:
- **Document-level concurrency control:** hai write vào hai document khác nhau trong cùng collection **không khoá nhau** (khác với khoá cả bảng thời xưa).
- **Compression** dữ liệu và index → tiết kiệm đĩa đáng kể (snappy/zstd).
- **WiredTiger cache:** phần RAM giữ working set. Mặc định ~50% (RAM − 1GB). Từ MongoDB 8.2 có thể set theo **phần trăm RAM**. **Working set không vừa RAM = đĩa bị đọc liên tục = latency tăng** — bottleneck kinh điển.

## 3.2. Index internals & Big-O

Index B-tree cho phép:
- **Point lookup** (tìm theo giá trị bằng): **O(log N)** thay vì O(N).
- **Range query** (`age > 18`): duyệt tuần tự trên lá cây, hiệu quả.
- **Covered query:** nếu index chứa đủ mọi field query cần → MongoDB trả kết quả **không cần đọc document** (chỉ đọc index) → rất nhanh.

Chi phí: mỗi index làm **write chậm hơn** (mỗi insert/update phải cập nhật mọi index) và **tốn RAM/đĩa**. → Index là trade-off đọc-nhanh vs ghi-chậm; đừng index bừa.

## 3.3. Replication — Replica Set (độ bền & sẵn sàng cao)

Một **replica set** gồm nhiều node giữ **cùng dữ liệu**:
- **Primary:** node duy nhất nhận write.
- **Secondary:** sao chép dữ liệu từ primary bằng cách áp lại **oplog** (operations log — nhật ký mọi thao tác ghi).
- **Election (RAFT-based):** primary chết → các secondary **bầu** primary mới trong vài giây → tự failover, app không sập. (Từ MongoDB 4.0 dùng giao thức đồng thuận kiểu RAFT.)

**Write concern `w`** (độ bền của write):
- `w:1` → primary xác nhận là xong (nhanh, có thể mất data nếu primary chết trước khi replicate).
- `w:"majority"` → **đa số node** đã ghi mới tính thành công (bền hơn; là **mặc định từ MongoDB 5.0**).

**Read preference / read concern** (đọc từ đâu, nhất quán ra sao):
- Đọc từ primary (mới nhất) hay secondary (giảm tải nhưng có thể trễ — **eventual consistency**).
- `readConcern:"majority"` → chỉ đọc data đã được đa số commit (không bị rollback).

> 🧩 **[Ngoài bài gốc — CAP]** MongoDB replica set nghiêng về **CP** (consistency + partition tolerance): khi mất primary, cụm tạm **không nhận write** cho tới khi bầu xong primary mới — hy sinh availability để giữ nhất quán. So sánh: Cassandra nghiêng **AP** (vẫn ghi được khi phân mảnh, nhất quán sau).

## 3.4. Sharding — scale ngang (horizontal scaling)

Khi dữ liệu/throughput vượt sức một máy, ta **shard**: chia dữ liệu qua nhiều node. Kiến trúc sharded cluster:
- **Shard:** mỗi shard (là một replica set) giữ **một phần** dữ liệu.
- **`mongos` (router):** cổng vào, định tuyến query tới đúng shard.
- **Config servers (CSRS):** giữ metadata "dữ liệu nào ở shard nào".
- **Chunk:** dữ liệu chia thành các khoảng (chunk) theo **shard key**; **balancer** tự cân bằng chunk giữa các shard.

Hai kiểu shard key:
- **Ranged sharding:** chia theo khoảng giá trị (tốt cho range query, dễ tạo hot shard nếu key tăng dần).
- **Hashed sharding:** băm key → phân tán đều (tránh hot shard, nhưng range query phải hỏi mọi shard).

MongoDB 8.0 phân phối dữ liệu qua shard **nhanh hơn tới ~50x** và hỗ trợ **reshard** (đổi shard key) không downtime.

## 3.5. Code nâng cao — đo và tối ưu

```python
# 1. Xem query planner chọn gì: COLLSCAN (xấu) hay IXSCAN (tốt)?
stats = db.users.find({"email": "john@example.com"}).explain("executionStats")
print(stats["queryPlanner"]["winningPlan"]["stage"])       # muốn thấy 'IXSCAN'
print(stats["executionStats"]["totalDocsExamined"])         # muốn số này ~ nhỏ

# 2. Tạo index rồi so lại
db.users.create_index([("email", 1)])

# 3. Aggregation với $lookup (JOIN) + đo
pipe = [
  {"$match": {"status": "active"}},
  {"$lookup": {"from": "orders", "localField": "_id",
               "foreignField": "user_id", "as": "orders"}},
  {"$project": {"name": 1, "order_count": {"$size": "$orders"}}}
]
for r in db.users.aggregate(pipe):
    print(r)
```

**Đọc `explain` là kỹ năng phân biệt trình độ:** `COLLSCAN` = đang quét toàn bộ (xấu); `IXSCAN` = dùng index (tốt); `totalDocsExamined` ≫ `nReturned` = index chưa chọn lọc tốt.

## 3.6. ⚠️ Edge case
- **Jumbo chunk / hot shard:** shard key kém (ví dụ tăng đơn điệu như timestamp) → mọi write dồn vào một shard → shard đó nghẽn trong khi các shard khác rảnh.
- **Orphaned documents:** sau khi di chuyển chunk, bản sao "mồ côi" còn sót → có thể lộ trong query nếu không cẩn thận.
- **Rollback trên replica set:** primary cũ chết trước khi replicate → khi quay lại, những write chưa được đa số nhận sẽ bị **rollback**. → Dùng `w:"majority"` để tránh mất data ngầm.
- **Document 16MB & unbounded array:** query/insert fail bất ngờ khi document phình to.

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống & lãnh đạo kỹ thuật)

## 4.1. Thiết kế ở quy mô lớn: hàng tỷ document

Bài toán: 5 tỷ document, 500k writes/giây, đọc toàn cầu. Tư duy staff:
1. **Working set trước, dung lượng sau.** Câu hỏi đầu tiên không phải "tổng data bao nhiêu TB" mà **"phần dữ liệu nóng (working set) có vừa RAM (WiredTiger cache) không?"**. Nếu không, mọi query đập vào đĩa → chết. Đây là bottleneck #1 của MongoDB ở scale.
2. **Shard để scale write.** Một replica set chỉ có **một primary** → giới hạn write ở một máy. Muốn 500k writes/s → phải shard, phân tán write qua nhiều primary.
3. **Index sizing.** Index phải vừa RAM để nhanh; index quá nhiều/quá lớn → cạnh tranh RAM với data.

## 4.2. Quyết định sống còn: chọn Shard Key 🧩

Đây là quyết định **khó đảo ngược nhất** và là thứ hay được hỏi ở phỏng vấn staff. Một shard key tốt cần 3 tính chất:
- **High cardinality:** nhiều giá trị khác nhau (để chia nhỏ được). Giới tính (2 giá trị) = tệ.
- **Even distribution:** phân tán đều để không có hot shard.
- **Query isolation:** query phổ biến chỉ chạm **một** (hoặc ít) shard, không fan-out tất cả.

Ví dụ kinh điển: dùng `timestamp` làm shard key → mọi write mới dồn vào shard cuối (hot shard). Sửa: dùng **hashed `_id`** (phân tán đều) hoặc **compound key** `{ tenant_id, timestamp }` (cô lập theo tenant). MongoDB 8.0 cho **reshard** không downtime, nhưng vẫn tốn kém — **chọn đúng từ đầu vẫn rẻ hơn nhiều.**

## 4.3. Khi nào NÊN / KHÔNG NÊN dùng MongoDB

**NÊN:** schema linh hoạt/đổi nhanh, dữ liệu dạng document tự nhiên (catalog, profile, CMS, event), cần scale ngang dễ, đọc/ghi theo document, muốn vector search + operational data cùng chỗ.

**KHÔNG NÊN (cân nhắc khác):**
- **Giao dịch phức tạp nhiều bảng, ràng buộc toàn vẹn mạnh** (ngân hàng, kế toán) → PostgreSQL/quan hệ vẫn hợp hơn (dù MongoDB có multi-document transaction, nó không phải thế mạnh và tốn kém).
- **Ghi cực lớn, cần AP/luôn-ghi-được, multi-datacenter active-active** → **Cassandra** (masterless, ghi được cả khi phân mảnh).
- **Truy vấn phân tích ad-hoc kiểu SQL phức tạp, JOIN nhiều bảng** → data warehouse (Snowflake/BigQuery).

| Tiêu chí | MongoDB | PostgreSQL | Cassandra |
|---|---|---|---|
| Mô hình | Document | Quan hệ | Wide-column |
| Schema | Linh hoạt | Cứng (mạnh mẽ) | Bán linh hoạt |
| Nhất quán | CP (mặc định mạnh) | Mạnh (ACID) | AP (eventual, tunable) |
| Scale write | Sharding | Chủ yếu vertical | Xuất sắc (masterless) |
| JOIN | `$lookup` (hạn chế) | Xuất sắc | Không khuyến khích |
| Hợp khi | Document, đổi nhanh | Giao dịch, toàn vẹn | Ghi lớn, HA đa vùng |

## 4.4. Chi phí, latency, reliability, monitoring
- **Cost:** chi phối bởi **RAM** (giữ working set + index) và storage. Atlas tính theo tier + I/O. Mẹo: compression, TTL index để tự xoá data cũ, archive sang cold storage.
- **Latency:** đọc từ index-in-RAM ~ dưới ms; đọc đập đĩa ~ chục ms; **p99** mới là thứ giết UX. Đọc secondary giảm tải nhưng đánh đổi độ mới (staleness).
- **Failure modes:** primary chết → vài giây election (write pause); working set tràn RAM → thrashing; hot shard → nghẽn cục bộ; unbounded array → document fail.
- **Monitoring bắt buộc:** replication lag (secondary trễ bao nhiêu), cache hit ratio (WiredTiger), p95/p99 latency, số connection, `COLLSCAN` rate, chunk distribution giữa shard, oplog window (đủ dài để secondary bắt kịp).

## 4.5. Ảnh hưởng tổ chức
- **Giải thích cho non-technical:** *"MongoDB như một tủ hồ sơ thông minh — không bắt mọi hồ sơ cùng một mẫu, nên khi sản phẩm đổi yêu cầu, team thêm thông tin mới trong ngày thay vì mất tuần đổi cấu trúc database."* Nhấn vào **tốc độ ra tính năng** và **khả năng chịu tải khi user tăng**, đừng nói "BSON, oplog".
- **Ảnh hưởng roadmap:** schema linh hoạt = ship nhanh giai đoạn đầu, nhưng **thiếu kỷ luật schema = nợ kỹ thuật** (mỗi document một kiểu → code xử lý loạn). Staff phải áp **schema validation** và quy ước ngay từ đầu. Chọn shard key là quyết định kiến trúc cần review kỹ vì đổi lại rất tốn.

## 4.6. 📐 Câu hỏi system design mẫu + hướng trả lời staff

> **"Thiết kế backend cho một content/social feed phục vụ 50 triệu user, dùng MongoDB."**

**Khung trả lời staff (5 bước):**
1. **Clarify:** read-heavy hay write-heavy? Feed thời gian thực hay chấp nhận trễ? Cần vector search (gợi ý nội dung) không?
2. **Data model:** collection `posts` (embed metadata + author snapshot để tránh JOIN khi đọc feed), `users`, `follows`. Áp dụng "accessed together, stored together". Cân nhắc embed vs reference cho comments (reference vì unbounded).
3. **Index:** compound index theo ESR — ví dụ `{ author_id: 1, created_at: -1 }` cho feed theo tác giả, thời gian.
4. **Scale:** shard `posts` theo **hashed `_id`** hoặc `{ author_id, created_at }` (cân nhắc hot shard với tác giả nổi tiếng). Replica set cho HA; đọc secondary cho feed (chấp nhận trễ nhẹ).
5. **Trade-off & vector search:** để gợi ý "bài viết tương tự", nhúng embedding vào chính document `posts` + `$vectorSearch` (nối tiếp bài học vector search) → **không cần vector DB riêng**, tránh đồng bộ 2 nguồn. Nêu rõ: *"tôi đọc feed từ secondary để scale read, chấp nhận staleness vài trăm ms vì feed không cần nhất quán tuyệt đối; nhưng post-creation đọc từ primary để user thấy bài mình vừa đăng."*

Điểm ăn tiền: gắn mọi lựa chọn với **con số + trade-off có chủ đích**, và biết nối MongoDB core sang vector search (đúng mạch khoá học).

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN (Interview Cheatsheet)

## 5.1. Keywords bắt buộc nhớ

| Keyword | Định nghĩa 1 dòng |
|---|---|
| **Document** | Bản ghi field–value dạng JSON; đơn vị dữ liệu cơ bản. |
| **Collection** | Nhóm document; tương đương table SQL. |
| **BSON** | Binary JSON MongoDB lưu trên đĩa; giới hạn 16MB/document. |
| **`_id` / ObjectId** | Primary key duy nhất; ObjectId 12-byte, gần như tăng theo thời gian. |
| **Flexible schema** | Không cần định nghĩa cấu trúc trước. |
| **CRUD** | Create, Read, Update, Delete. |
| **Index (B-tree)** | Cấu trúc tăng tốc query O(N)→O(log N); trade-off ghi chậm hơn. |
| **Compound index / ESR** | Index nhiều field; sắp Equality→Sort→Range. |
| **Aggregation pipeline** | Chuỗi stage biến đổi dữ liệu; nền của `$vectorSearch`. |
| **`$lookup`** | Stage thực hiện JOIN giữa collection. |
| **Embedding vs Referencing** | Nhúng dữ liệu vào document vs lưu tham chiếu `_id`. |
| **WiredTiger** | Storage engine mặc định; document-level locking + compression + cache. |
| **Replica set** | Nhóm node giữ cùng data; primary + secondary + oplog + election. |
| **Oplog** | Nhật ký thao tác ghi để secondary sao chép. |
| **Write concern (`w`)** | Độ bền write; `majority` là mặc định từ 5.0. |
| **Read concern / preference** | Đọc từ đâu và mức nhất quán. |
| **Sharding** | Chia data qua nhiều node để scale ngang. |
| **Shard key** | Field quyết định cách chia data; chọn sai rất khó sửa. |
| **mongos / config server** | Router định tuyến query / kho metadata sharding. |
| **MongoDB Atlas** | Bản cloud fully-managed (backup, HA, scaling, security). |

## 5.2. Core concepts (nếu chỉ nhớ mấy điều này)
1. MongoDB lưu **document JSON-like linh hoạt**, không fixed schema → hợp dữ liệu đổi nhanh / unstructured.
2. SQL map: **table→collection, row→document, column→field, PK→`_id`**.
3. Thực chất lưu **BSON**, document tối đa **16MB**.
4. Không index = **collection scan O(N)**; có index (B-tree) = **O(log N)**. Luôn `explain()`.
5. Compound index sắp theo **ESR**; sai thứ tự = index vô dụng.
6. **Aggregation pipeline** là công cụ xử lý mạnh nhất — và `$vectorSearch` là một stage của nó.
7. Schema design = **embed** (accessed together) vs **reference** (unbounded/many-to-many).
8. **Replica set** cho HA (oplog + election, tự failover); MongoDB nghiêng **CP**.
9. **Sharding** cho scale ngang; **shard key** là quyết định sống còn (cardinality, distribution, isolation).
10. **Atlas** lo vận hành; free tier M0 đủ để làm lab vector search.

## 5.3. Mental models / analogy
- **Tủ hồ sơ mẫu cứng (SQL) vs thư mục giấy tự do (MongoDB).**
- **Index = mục lục sách:** không có nó phải đọc từng trang tìm từ khoá.
- **Pipeline = dây chuyền nhà máy / pipe Unix:** data chảy qua từng trạm xử lý.
- **Replica set = đội có đội trưởng:** đội trưởng (primary) chỉ huy, chết thì cả đội bầu đội trưởng mới ngay.
- **Sharding = chia thư viện ra nhiều chi nhánh, mongos là quầy thông tin chỉ bạn tới đúng chi nhánh.**

## 5.4. Code cần thuộc lòng

**(a) CRUD (pymongo):**
```python
users.insert_one({"name": "A"})
users.find_one({"name": "A"})
users.update_one({"name": "A"}, {"$set": {"age": 30}})
users.delete_one({"name": "A"})
```
**(b) Index + explain (chứng minh hiểu hiệu năng):**
```python
db.users.create_index([("email", 1)])
db.users.find({"email": "x"}).explain("executionStats")  # muốn thấy IXSCAN
```
**(c) Aggregation group + sort (hay bị bảo viết):**
```python
db.orders.aggregate([
  {"$match": {"status": "paid"}},
  {"$group": {"_id": "$user_id", "spent": {"$sum": "$amount"}}},
  {"$sort": {"spent": -1}},
  {"$limit": 10}
])
```

## 5.5. Câu hỏi phỏng vấn thường gặp + gợi ý trả lời

1. **"MongoDB khác relational DB thế nào? Khi nào chọn cái nào?"**
   → Document linh hoạt vs bảng cứng. Chọn MongoDB khi schema đổi nhanh/document tự nhiên/cần scale ngang; chọn SQL khi cần giao dịch phức tạp + toàn vẹn mạnh + JOIN nhiều.

2. **"MongoDB có ACID không?"** *(câu bẫy)*
   → Có: mỗi thao tác single-document là atomic mặc định; từ 4.0 hỗ trợ **multi-document transaction**. Nhưng transaction không phải thế mạnh, tốn hiệu năng — thiết kế nên tránh cần nó (nhúng dữ liệu để 1 document atomic là đủ).

3. **"Vì sao query nhanh lúc dev, chậm lúc prod?"**
   → Thiếu index → collection scan O(N); ít data thì không thấy, nhiều data thì lộ. `explain()` để phát hiện `COLLSCAN`, thêm index đúng ESR.

4. **"Chọn shard key thế nào?"** *(câu phân biệt staff)*
   → 3 tiêu chí: high cardinality, even distribution, query isolation. Tránh key tăng đơn điệu (hot shard). Ưu tiên hashed hoặc compound key. Nhấn: đổi shard key rất tốn dù 8.0 cho reshard.

5. **"Điều gì xảy ra khi primary chết?"**
   → Secondary phát hiện qua heartbeat, tổ chức **election** (RAFT-based), bầu primary mới trong vài giây; write tạm pause. `w:"majority"` đảm bảo write đã commit không bị rollback.

6. **"Embedding hay referencing?"** *(câu trade-off)*
   → "Accessed together, stored together." Embed cho 1-vài + đọc chung; reference cho unbounded/many-to-many. Cảnh giác unbounded array vượt 16MB.

7. **"MongoDB là CP hay AP?"**
   → CP: khi phân mảnh/mất primary, cụm ưu tiên nhất quán (tạm không nhận write) hơn là luôn sẵn sàng. Đối lập với Cassandra (AP).

## 5.6. One-liner đắt giá
- *"MongoDB không bắt bạn biết trước hình dạng dữ liệu — vì đời thực thì bạn không biết."*
- *"Ở scale, kẻ thù không phải dung lượng đĩa mà là **working set có vừa RAM không**."*
- *"Không có index, mọi query đẹp đẽ của bạn là một vòng `for` chạy qua cả tỷ document."*
- *"Shard key chọn một lần, trả giá mãi mãi — chọn cho cardinality, distribution và isolation."*
- *"Aggregation pipeline là nơi MongoDB thật sự mạnh — và cũng là nơi vector search sống (`$vectorSearch`)."*
- *"Schema linh hoạt là con dao hai lưỡi: ship nhanh hôm nay, hỗn loạn ngày mai nếu không có kỷ luật validation."*

---

### 📌 Ghi chú cập nhật (giữa 2026)
- Version hiện hành: **MongoDB 8.x** (8.0/8.1/8.2). **WiredTiger** là storage engine mặc định (MMAPv1 đã bị bỏ từ lâu).
- MongoDB 8.0: sharding phân phối data nhanh hơn ~**50x**, đọc nhanh hơn tới ~36%, lệnh `bulkWrite` đa collection; reshard shard key không downtime.
- MongoDB 8.2: cấu hình WiredTiger cache theo **% RAM**.
- **Write concern mặc định = `majority`** từ 5.0; **`mongosh`** là shell mặc định từ 5.0; **Queryable Encryption** GA từ 7.0.
- Kiểm tra docs chính thức (mongodb.com/docs) trước khi lên production vì API/best practice thay đổi liên tục.
