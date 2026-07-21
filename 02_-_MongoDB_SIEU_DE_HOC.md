# MongoDB — GIÁO TRÌNH SIÊU DỄ HỌC
### Đi từ số 0 → tầm Staff, mỗi bước một hớp nhỏ

> **Cách đọc file này:** Đọc **theo thứ tự từ trên xuống**, đừng nhảy cóc. Mỗi tầng được xây để "mở khóa" tầng sau: hiểu tầng 1 thì tầng 2 mới trôi. Mọi **từ tiếng Anh** đều được giải nghĩa **ngay lần đầu** xuất hiện, in đậm và kèm nghĩa trong ngoặc. Gặp từ chưa hiểu mà tôi quên giải thích — coi như lỗi của giáo trình, cứ dừng lại.
>
> **Một câu để nhớ cả bài:** MongoDB là **cái tủ hồ sơ thông minh không bắt mọi hồ sơ cùng một mẫu — mỗi bản ghi ghi bao nhiêu thông tin tùy ý, và có thể lớn ra tới hàng tỷ bản ghi trải trên nhiều máy.** Cả file này chỉ để giải thích tường tận câu đó: nó làm được nhờ đâu, và cái giá phải trả là gì.
>
> Đây là bài **nền tảng** trước khi học vector search trên MongoDB — phải nắm MongoDB *là gì* đã. Thông tin đối chiếu MongoDB **8.x** (giữa 2026).

---

# Phần 0 — 🗺️ Bản đồ: bạn sắp đi đâu

Bốn chặng, mỗi chặng dựa trên chặng trước:

- 🟢 **BASIC** — MongoDB là **cái gì**, sinh ra để trị **nỗi đau nào**, và bốn thao tác cơ bản (thêm/đọc/sửa/xóa). Học qua chuyện đời thường.
- 🟡 **INTERMEDIATE** — **Dùng nó cho khéo**: cách nó lưu thật sự, "mục lục" để tìm nhanh, "dây chuyền" xử lý dữ liệu, và câu hỏi thiết kế quan trọng nhất (nhét chung hay để riêng).
- 🔴 **ADVANCED** — **Bên trong máy chạy ra sao**: bộ máy lưu trữ, làm sao không sập khi một máy chết, và làm sao chia dữ liệu ra nhiều máy khi quá tải.
- 🟣 **STAFF** — Tư duy **ra quyết định**: thiết kế ở quy mô tỷ bản ghi, chọn "chìa khóa chia máy" (quyết định sống còn), so với đối thủ, và trả lời câu hỏi thiết kế hệ thống trong phỏng vấn.

**Học xong bạn sẽ:** đọc trôi mọi đáp án tầm Staff về MongoDB, nói được "vì sao nó thế" chứ không chỉ "nó là gì", và sẵn sàng học vector search.

---

# Phần 1 — 🟢 BASIC: MongoDB là gì và vì sao nó tồn tại

## 1.1. Bắt đầu từ một nỗi đau có thật

> **Database là gì?** **database** (cơ sở dữ liệu) = phần mềm chuyên để **lưu trữ và lấy lại dữ liệu** một cách có tổ chức. MongoDB là một loại database.

Bạn xây một app mạng xã hội. Nhìn hai người dùng:
- **An**: có tên, email, **3 số điện thoại**, vài sở thích.
- **Bình**: có tên, email, **không số điện thoại**, nhưng có **địa chỉ công ty** và **5 dự án**.

Giờ hãy thử lưu hai người này bằng kiểu database truyền thống — gọi là **relational database** (cơ sở dữ liệu **quan hệ**, ví dụ MySQL, PostgreSQL; "quan hệ" ám chỉ dữ liệu xếp thành các **bảng** có liên hệ với nhau). Kiểu này bắt bạn phải **định nghĩa bảng cứng với các cột cố định TRƯỚC**, rồi mọi người dùng phải nhét vừa vào đúng các cột đó.

Rắc rối lập tức xuất hiện:
- An có 3 số điện thoại, Bình có 0 → bạn phải tạo sẵn cột `phone1`, `phone2`, `phone3`... để trống (**null** = ô trống, không có giá trị) cho người không dùng. Xấu và tốn.
- Bình có "5 dự án" — cấu trúc lồng nhau phức tạp → thường phải tách ra **nhiều bảng** rồi **ghép** lại khi cần (thao tác ghép này gọi là **JOIN**), rất mệt.
- Ngày mai sản phẩm cần thêm trường mới → phải chạy lệnh đổi cấu trúc bảng (**ALTER TABLE**), đôi khi **khóa cả bảng** khiến app tạm không dùng được.

Nỗi đau cốt lõi: **dữ liệu đời thực không đều đặn như bảng, và nó đổi liên tục.** Relational database muốn bạn **biết trước hình dạng dữ liệu**; thực tế bạn không biết.

## 1.2. Analogy: tủ hồ sơ mẫu cứng vs thư mục giấy tự do

Đây là hình ảnh trụ cột, giữ nó trong đầu suốt bài.

- **Relational database = tủ hồ sơ có mẫu cố định.** Mọi tờ khai phải cùng **một form**, điền đủ mọi ô, kể cả ô không liên quan tới bạn.
- **MongoDB = một thư mục đựng các tờ giấy tự do.** Mỗi tờ ghi **bao nhiêu thông tin tùy ý**, không bắt cùng mẫu. Cần thêm thông tin? Cứ ghi thêm vào tờ đó, **không phải sửa mẫu của cả tủ**.

Mỗi "tờ giấy" đó, trong MongoDB, gọi là một **document**. Những tờ cùng loại (ví dụ tất cả người dùng) được gom vào một **thư mục** — gọi là **collection**.

## 1.3. Từ vựng nền — chỉ cần nhận mặt

> - **Document** (tài liệu/bản ghi) = **một tờ giấy**, viết dưới dạng các cặp **field–value** (tên–giá trị). Ví dụ: `{ "name": "An", "age": 30 }`. Cách viết này trông giống **JSON** — **JSON** (JavaScript Object Notation) là một cách viết dữ liệu bằng cặp `"tên": giá_trị`, rất phổ biến, dễ đọc cho cả người lẫn máy.
> - **Field** (trường) = "cột" trong document, ví dụ `name`, `age`. Nó chính là phần "tên".
> - **Value** (giá trị) = phần dữ liệu của field. Có thể là số, chữ, một **mảng** (**array** = danh sách nhiều phần tử, ví dụ `["0901","0902"]`), hoặc thậm chí **một document lồng bên trong** (nested — document chứa document).
> - **Collection** (bộ sưu tập) = **nhóm các document**, tương đương "bảng" (table) trong SQL. Nhưng khác một trời một vực: các document trong cùng collection **không bắt buộc cùng cấu trúc**.
> - **NoSQL** = "Not Only SQL" (không chỉ SQL) — tên gọi chung cho nhóm database **không theo mô hình bảng quan hệ cứng**. MongoDB thuộc nhóm này. (**SQL** là ngôn ngữ chuẩn để nói chuyện với database quan hệ; thấy `SELECT ... FROM ...` là SQL.)
> - **Schema** (lược đồ) = "hình dạng/cấu trúc quy định trước" của dữ liệu. MongoDB có **flexible schema** (lược đồ linh hoạt) hay **schema-less** — nghĩa là **không phải khai báo cấu trúc trước**.

**Bảng đối chiếu SQL ↔ MongoDB — nhớ cái này là hiểu nửa bài:**

| Relational (SQL) | MongoDB |
|---|---|
| Database | Database |
| Table (bảng) | **Collection** |
| Row (dòng) | **Document** |
| Column (cột) | **Field** |
| JOIN (ghép bảng) | **Embedding** hoặc `$lookup` (nói sau) |
| Primary key (khóa chính) | **`_id`** (tự động) |

> **Primary key** (khóa chính) = một trường **duy nhất** để phân biệt từng bản ghi, không ai trùng ai. Trong MongoDB nó tên là **`_id`**, và nếu bạn không tự đặt thì MongoDB **tự tạo** cho.

## 1.4. Chạy tay một ví dụ

Ta có collection `users` với hai document **cấu trúc khác nhau** — điều SQL không cho làm dễ dàng:

```json
// Document 1
{
  "_id": ObjectId("665f1a..."),   // MongoDB tự thêm nếu bạn không cung cấp
  "name": "An",
  "email": "an@example.com",
  "phones": ["0901", "0902"]       // một mảng — SQL phải tách bảng riêng
}

// Document 2 — thiếu phones, lại thừa company (VẪN hợp lệ trong cùng collection!)
{
  "_id": ObjectId("665f1b..."),
  "name": "Bình",
  "email": "binh@example.com",
  "company": { "name": "Acme", "role": "CTO" }   // một document lồng bên trong
}
```

Muốn tìm người tên "An" khi **chưa có công cụ tìm nhanh**, MongoDB làm thủ công:
1. Mở collection `users`.
2. **Duyệt từng document**, so `name` có bằng "An" không.
3. Document 1 khớp → trả về. Document 2 không → bỏ qua.

Cách "lật từng tờ để tìm" này gọi là **collection scan** (quét toàn bộ collection). Với 3 tờ thì nhanh; với **100 triệu** tờ thì **thảm họa**. Tên kỹ thuật của độ chậm này là **O(N)** — đọc là "Big-O của N", nghĩa là **thời gian tăng thẳng theo số lượng dữ liệu**: gấp đôi dữ liệu thì gấp đôi thời gian. Đây chính là lý do ta cần **index** (mục lục) ở tầng sau.

## 1.5. Bốn thao tác cơ bản — CRUD

Mọi database đều xoay quanh bốn việc, viết tắt **CRUD**: **C**reate (tạo), **R**ead (đọc), **U**pdate (sửa), **D**elete (xóa).

**Bằng `mongosh`** (**MongoDB Shell** — cửa sổ dòng lệnh để gõ lệnh trực tiếp cho MongoDB):
```javascript
// CREATE — chèn một document
db.users.insertOne({ name: "An", email: "an@example.com", age: 30 })

// READ — tìm document
db.users.find({ name: "An" })

// UPDATE — sửa một field ($set nghĩa là "đặt giá trị")
db.users.updateOne({ name: "An" }, { $set: { age: 31 } })

// DELETE — xóa
db.users.deleteOne({ name: "An" })
```

**Bằng Python** (dùng thư viện **`pymongo`** — bộ công cụ để code Python nói chuyện với MongoDB):
```python
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")  # kết nối tới MongoDB
db = client["mydb"]          # chọn (hoặc tạo) database
users = db["users"]          # chọn (hoặc tạo) collection

users.insert_one({"name": "An", "email": "an@example.com", "age": 30})  # CREATE
doc = users.find_one({"name": "An"})                                    # READ
users.update_one({"name": "An"}, {"$set": {"age": 31}})                 # UPDATE
users.delete_one({"name": "An"})                                        # DELETE
client.close()
```

Chưa cần thuộc, chỉ cần thấy: **bốn việc đó rất giản dị**, và cú pháp là "đưa vào một document / một điều kiện tìm".

## ✅ Tự kiểm tầng BASIC
1. Vì sao **hai document** trong cùng một collection có thể có cấu trúc khác nhau, còn hai **row** trong cùng một bảng SQL thì không?
2. Điền tương đương: Collection ↔ ? , Document ↔ ? , Field ↔ ? (theo thuật ngữ SQL).
3. Nếu không có index, tìm một document theo `name` tốn độ phức tạp bao nhiêu, và vì sao?

---

# Phần 2 — 🟡 INTERMEDIATE: Dùng MongoDB cho khéo

> Ở BASIC bạn đã có "thư mục giấy tự do" + CRUD. Tầng này thêm: MongoDB **thật sự lưu gì**, cách làm **tìm nhanh**, **dây chuyền xử lý** dữ liệu, cách **kết nối**, và câu hỏi thiết kế **quan trọng nhất**: nhét chung hay để riêng.

## 2.1. BSON — thứ MongoDB thực sự lưu (không hẳn là JSON) 🧩

Ta nói document "trông giống JSON" — đúng nhưng chưa đủ. Trên đĩa, MongoDB lưu ở dạng **BSON** (**Binary JSON** — JSON dạng **nhị phân**, tức mã hóa thành byte cho máy đọc nhanh). BSON thêm được các **kiểu dữ liệu** mà JSON chữ thường thiếu: số nguyên, số thực, ngày tháng (`Date`), `ObjectId`, dữ liệu nhị phân... Nhờ vậy máy **đọc và xử lý nhanh hơn**, tốn ít chỗ hơn so với JSON viết bằng chữ.

> **Giới hạn phải nhớ đời:** một document tối đa **16 MB**. Cần lớn hơn → phải tách nhỏ, hoặc dùng cơ chế riêng (GridFS) để lưu file lớn.

## 2.2. `_id` và ObjectId — chìa khóa tự sinh khôn ngoan

Mỗi document **bắt buộc** có field `_id` **duy nhất** (đây là primary key). Không cung cấp thì MongoDB tự sinh một **ObjectId** — một mã 12 byte ghép từ: **mốc thời gian** (4 byte) + phần **ngẫu nhiên** (5 byte) + một **bộ đếm** (3 byte). Hai hệ quả hay bị hỏi:

- Vì có mốc thời gian ở đầu, ObjectId **gần như tăng dần theo thời gian** → sắp xếp theo `_id` ≈ sắp theo thứ tự tạo.
- Nó được sinh **ở phía máy khách** (client — máy/app của bạn), **không phải hỏi server**, nên **không có nút thắt** kiểu "xin số thứ tự tự tăng" như SQL truyền thống.

## 2.3. Index — biến "lật từng tờ" thành "tra mục lục"

Nhớ nỗi đau O(N) ở BASIC? **Index** (chỉ mục) là lời giải.

**Analogy:** Index = **mục lục ở cuối quyển sách**. Không có mục lục, muốn tìm một từ bạn phải đọc từng trang (O(N)). Có mục lục, bạn nhảy thẳng tới đúng trang.

Index mặc định của MongoDB là kiểu **B-tree** (một cấu trúc **cây** giữ dữ liệu **sắp xếp sẵn**, giúp tìm bằng cách "chia đôi liên tục" thay vì lướt hết). Nhờ đó tìm một giá trị chỉ tốn **O(log N)** — đọc là "Big-O của log N", nghĩa là **cực nhanh**: dữ liệu tăng gấp đôi thì công sức chỉ tăng thêm một chút xíu.

```javascript
// Tạo index trên field email (số 1 = sắp tăng dần)
db.users.createIndex({ email: 1 })

// Compound index = index trên NHIỀU field — thứ tự field RẤT quan trọng
db.users.createIndex({ country: 1, age: -1 })   // -1 = giảm dần

// Kiểm tra một câu hỏi có DÙNG index không — công cụ vàng để tìm điểm chậm
db.users.find({ email: "an@example.com" }).explain("executionStats")
```

> **Compound index** (chỉ mục ghép) = index đặt trên nhiều field cùng lúc.
> 🧩 **Quy tắc ESR** (phải nhớ): khi làm compound index, xếp các field theo thứ tự **E → S → R**: **E**quality (field bạn lọc **bằng**, ví dụ `country = "VN"`) trước, rồi **S**ort (field bạn **sắp xếp**), rồi **R**ange (field bạn lọc theo **khoảng**, ví dụ `age > 18`). **Sai thứ tự = index thành vô dụng**, câu hỏi vẫn phải quét toàn bộ. Đây là lỗi hiệu năng kinh điển.

**Cái giá của index** (không có gì miễn phí): mỗi index làm **ghi chậm hơn một chút** (vì mỗi lần thêm/sửa document phải cập nhật cả index) và **tốn thêm RAM/đĩa**. Nên index cho những field **hay tìm**, đừng index bừa.

## 2.4. Aggregation pipeline — "dây chuyền nhà máy" xử lý dữ liệu

Ngoài `find` (tìm đơn giản), MongoDB có công cụ mạnh hơn nhiều: **aggregation pipeline** (đường ống tổng hợp).

> **aggregation** = tổng hợp (gom nhóm, đếm, tính tổng...). **pipeline** = đường ống / dây chuyền.

**Analogy:** dữ liệu **chảy qua từng trạm** trên một dây chuyền, mỗi trạm biến đổi nó một chút rồi đẩy sang trạm sau. Mỗi trạm gọi là một **stage** (công đoạn).

```python
# "Đếm số user theo từng quốc gia, chỉ giữ nước >100 user, sắp nhiều → ít, lấy top 10"
pipeline = [
    {"$match": {"age": {"$gte": 18}}},              # trạm 1: LỌC (như WHERE trong SQL). $gte = lớn hơn hoặc bằng
    {"$group": {"_id": "$country",                   # trạm 2: GOM NHÓM theo country
                "total": {"$sum": 1}}},               #          và đếm số lượng
    {"$match": {"total": {"$gt": 100}}},             # trạm 3: lọc nhóm (>100). $gt = lớn hơn
    {"$sort":  {"total": -1}},                        # trạm 4: SẮP giảm dần
    {"$limit": 10}                                    # trạm 5: lấy 10 cái đầu
]
```

Các trạm hay gặp: **`$match`** (lọc), **`$group`** (gom nhóm), **`$sort`** (sắp xếp), **`$limit`** (giới hạn), và **`$lookup`** — trạm dùng để **"ghép" (JOIN) hai collection với nhau** (MongoDB không JOIN mặc định, nên khi cần thì dùng `$lookup`).

> 🧩 **Vì sao phải hiểu pipeline:** vector search của MongoDB (`$vectorSearch`) **chính là một stage của aggregation pipeline**. Nắm pipeline là điều kiện tiên quyết để học vector search ở bài sau.

## 2.5. Chuỗi kết nối (connection string) — giải phẫu đoạn code hay thấy

Khi app kết nối tới MongoDB, bạn đưa cho nó một **connection string** (chuỗi kết nối) — một dòng chứa mọi thông tin cần để tìm và đăng nhập vào database:

```
mongodb+srv://<user>:<pass>@<cluster>.mongodb.net/<db>?retryWrites=true&w=majority
└────┬────┘   └────┬────┘    └───────┬────────┘        └─────────────┬────────────┘
   scheme      user:mật khẩu      địa chỉ cluster                  tùy chọn
```

- **`mongodb+srv://`** — cách viết dùng **DNS seedlist discovery**: MongoDB **tự tra DNS** (hệ thống phân giải tên miền — cái biến "google.com" thành địa chỉ máy) để **tìm ra các máy trong cluster**, bạn khỏi liệt kê từng máy. (**cluster** = cụm nhiều máy làm việc cùng nhau.)
- **`w=majority`** — đây là **write concern** (mức bảo đảm khi ghi): lệnh ghi chỉ tính thành công khi **đa số máy** đã nhận. (Sẽ nói kỹ ở tầng ADVANCED.)
- **`retryWrites=true`** — tự động **thử lại** lệnh ghi nếu gặp trục trặc mạng thoáng qua.

> **Mẹo code quan trọng:** dùng **một** đối tượng kết nối (`MongoClient`) dùng chung cho cả app. Nó tự quản một **connection pool** (bể kết nối — một nhóm kết nối dựng sẵn để tái sử dụng). Nếu bạn tạo kết nối mới cho mỗi yêu cầu → **cạn bể**, app chậm dần rồi lỗi.

## 2.6. Thiết kế dữ liệu: NHÉT CHUNG hay ĐỂ RIÊNG 🧩 [quyết định quan trọng nhất]

Vì MongoDB không JOIN mặc định, câu hỏi lớn nhất khi thiết kế là: dữ liệu liên quan thì **nhét thẳng vào trong** document (gọi là **embedding** — nhúng), hay **để riêng** rồi chỉ lưu "địa chỉ" trỏ tới (gọi là **referencing** — tham chiếu, tức lưu `_id` của document kia)?

| | Embedding (nhúng vào trong) | Referencing (để riêng, trỏ tới) |
|---|---|---|
| Cách làm | Nhét document con / mảng vào document cha | Chỉ lưu `_id` của document khác |
| Khi đọc | **1 lần đọc là xong**, cực nhanh | Phải `$lookup` hoặc chạy nhiều lần đọc |
| Hợp khi nào | Quan hệ "chứa", hay đọc chung, số lượng **ít** | Quan hệ nhiều-nhiều, dữ liệu **lớn / đổi nhiều** |
| Rủi ro | Document phình >16MB; dữ liệu bị lặp | Thêm truy vấn; tự lo giữ cho khớp nhau |

**Câu thần chú để nhớ:** *"Dữ liệu nào hay được đọc cùng nhau thì lưu cùng nhau"* (**accessed together, stored together**).
- Địa chỉ của một người → **embed** (luôn đọc kèm hồ sơ, số lượng ít).
- Danh sách 10 triệu đơn hàng của một người → **reference** (quá lớn, sẽ vượt 16MB nếu nhét vào).

## 2.7. MongoDB Atlas — bản "có người lo hộ" trên mây

**Atlas** là bản **cloud fully-managed** của MongoDB.

> **cloud** (đám mây) = chạy trên máy chủ của nhà cung cấp qua Internet, bạn không tự dựng máy. **fully-managed** (được quản trị trọn gói) = nhà cung cấp lo hết việc vận hành nặng nhọc.

Atlas tự lo: sao lưu (backup), giám sát, mở rộng, bảo mật, và **high availability** (**tính sẵn sàng cao** — hệ thống hiếm khi sập, vì dữ liệu trải trên nhiều máy và **tự chuyển đổi** khi một máy chết). Bạn tập trung viết code, Atlas lo hạ tầng. Có **gói miễn phí M0** đủ để học và làm bài lab vector search.

## 2.8. ⚠️ Ba lỗi kinh điển của người mới

1. **Query không có index** → chạy vèo vèo lúc dev (ít dữ liệu), **sập lúc chạy thật** (nhiều dữ liệu). Sửa: luôn dùng `explain()` và tạo index cho field hay tìm.
2. **Nhúng mảng không giới hạn** (**unbounded array** — mảng có thể phình mãi không chặn), ví dụ nhét *mọi* bình luận vào document bài viết → sớm muộn **vượt 16MB** và hỏng. Sửa: **reference** khi mảng có thể lớn không giới hạn.
3. **Tạo kết nối mới mỗi yêu cầu** → cạn connection pool, chậm rồi lỗi. Sửa: một client dùng chung cả vòng đời app.

## ✅ Tự kiểm tầng INTERMEDIATE
1. BSON khác JSON ở điểm nào, và **giới hạn kích thước** một document là bao nhiêu?
2. **Quy tắc ESR** cho compound index nói gì? Sai thứ tự thì sao?
3. Khi nào nên **embed**, khi nào nên **reference**? Cho một ví dụ mỗi loại.
4. Aggregation pipeline là gì, và vì sao nó liên quan tới vector search?

---

# Phần 3 — 🔴 ADVANCED: Bên trong máy chạy ra sao

> Tầng INTERMEDIATE cho bạn cách *dùng* MongoDB. Tầng này mở nắp capo: **bộ máy lưu trữ**, cách **không sập khi một máy chết** (replica set), và cách **chia dữ liệu ra nhiều máy** khi quá tải (sharding).

## 3.1. WiredTiger — bộ máy lưu trữ bên dưới 🧩

Bên dưới, việc đọc/ghi thật ra do một bộ phận tên **WiredTiger** đảm nhận. Nó là **storage engine** (bộ máy lưu trữ — phần lõi lo việc thật sự đưa dữ liệu xuống đĩa và lấy lên) mặc định của MongoDB. Ba điểm cần nhớ:

- **Document-level locking** (khóa ở mức document): khi hai lệnh ghi vào **hai document khác nhau** trong cùng collection, chúng **không chặn nhau**. (**Locking** = "khóa", tức tạm giữ độc quyền để tránh hai người sửa cùng lúc gây loạn. Ngày xưa có kiểu khóa cả bảng — một người ghi là cả bảng phải chờ; WiredTiger chỉ khóa đúng document đang đụng → chạy song song tốt hơn nhiều.)
- **Compression** (nén): tự nén dữ liệu và index → tiết kiệm đĩa đáng kể.
- **WiredTiger cache** (bộ nhớ đệm): phần **RAM** giữ dữ liệu hay dùng. (**RAM** = bộ nhớ tạm siêu nhanh nhưng mất khi cúp điện; **cache** = vùng nhớ nhanh giữ sẵn thứ hay cần để khỏi phải đi lấy lại từ đĩa chậm.)

> **Khái niệm quan trọng bậc nhất — working set:** **working set** = **phần dữ liệu "nóng"** mà hệ thống đang thực sự đụng tới thường xuyên (không phải toàn bộ dữ liệu). **Nếu working set vừa trong RAM → nhanh. Nếu tràn khỏi RAM → máy phải liên tục đọc đĩa (chậm) → độ trễ tăng vọt.** Đây là điểm nghẽn số 1 của MongoDB khi lớn. Nhớ câu: *"kẻ thù không phải dung lượng đĩa, mà là working set có vừa RAM không."*

## 3.2. Vì sao index vừa nhanh vừa có giá

Với index B-tree:
- **Tìm theo giá trị bằng** (point lookup): **O(log N)** thay vì O(N) — cực nhanh.
- **Tìm theo khoảng** (`age > 18`): duyệt tuần tự trên "lá" của cây, vẫn hiệu quả.
- **Covered query** (truy vấn được index "bao trọn"): nếu index đã chứa đủ mọi field câu hỏi cần, MongoDB trả kết quả **chỉ từ index, khỏi mở document** → nhanh nữa.

Cái giá (nhắc lại, kỹ hơn): mỗi index làm ghi chậm hơn và ăn RAM/đĩa. Nên nó là **đánh đổi**: đọc-nhanh đổi lấy ghi-chậm-hơn. Đừng index bừa.

## 3.3. Replication — không sập khi một máy chết (Replica Set)

Vấn đề: nếu chỉ có **một** máy giữ dữ liệu, máy đó chết là mất trắng và app dừng. Giải pháp: **replication** (**nhân bản** — giữ nhiều bản sao trên nhiều máy).

Một nhóm máy giữ **cùng một dữ liệu** gọi là **replica set** (tập nhân bản). **Analogy: một đội có đội trưởng.**

- **Primary** (máy chính / "đội trưởng") = máy **duy nhất nhận lệnh ghi**.
- **Secondary** (máy phụ) = các máy **chép lại** dữ liệu từ primary, để luôn có bản dự phòng.
- **Oplog** (**operations log** — nhật ký thao tác): danh sách **mọi lệnh ghi** mà primary đã làm; các secondary **đọc oplog và làm y hệt** để bám theo primary. (Giống đội trưởng ghi lại mọi việc đã làm vào một cuốn sổ, các thành viên chép theo.)
- **Election** (bầu chọn): nếu primary chết, các secondary **phát hiện** (qua tín hiệu "còn sống" gửi định kỳ gọi là **heartbeat** — nhịp tim) rồi **bầu ra primary mới** trong vài giây. Việc tự thay thế này gọi là **failover** (tự chuyển đổi khi hỏng). Nhờ vậy app **không sập**, chỉ khựng ghi vài giây. (Cơ chế bầu dựa trên một thuật toán đồng thuận tên **RAFT** — chỉ cần biết đây là "cách để cả nhóm thống nhất chọn ra một trưởng mới một cách an toàn".)

**Write concern `w`** — "ghi chắc tới đâu?":
- **`w:1`** → chỉ cần **primary** xác nhận là xong. Nhanh, nhưng nếu primary chết ngay sau đó mà secondary chưa kịp chép → **mất dữ liệu**.
- **`w:"majority"`** → phải **đa số máy** đã ghi mới tính thành công. Bền hơn, và là **mặc định từ MongoDB 5.0**.

**Read preference / read concern** — "đọc từ đâu, và tin cậy tới đâu?":
- Đọc từ **primary** = luôn mới nhất. Đọc từ **secondary** = giảm tải cho primary nhưng có thể **hơi cũ** (vì secondary bám theo có độ trễ). Trạng thái "rồi sẽ khớp nhưng chưa khớp ngay" này gọi là **eventual consistency** (nhất quán **sau cùng**).

> 🧩 **CAP — MongoDB nghiêng CP.** **CAP theorem** (định lý CAP) nói: khi hệ nhiều máy bị **chia cắt mạng** (vài máy tạm không nói chuyện được với nhau), bạn **buộc phải chọn** giữa **C** (**Consistency** — luôn khớp/mới nhất) và **A** (**Availability** — luôn dùng được), không thể có cả hai. **MongoDB chọn C**: khi mất primary, cụm **tạm ngừng nhận ghi** cho tới khi bầu xong primary mới — hy sinh "luôn dùng được" để giữ "luôn khớp". (Đối thủ Cassandra chọn ngược lại, ưu tiên A.)

## 3.4. Sharding — chia dữ liệu ra nhiều máy khi quá tải

Replica set giải quyết "không sập", nhưng **mọi lệnh ghi vẫn dồn về một primary** → tới lúc một máy không gánh nổi lượng ghi hoặc dung lượng. Lúc đó cần **sharding** (chia mảnh) — **scale ngang** (**horizontal scaling**: mở rộng bằng cách **thêm máy** thay vì mua máy khủng hơn).

**Analogy: một thư viện quá đông sách → mở nhiều chi nhánh, và có một quầy thông tin chỉ bạn tới đúng chi nhánh.**

Các thành phần của một cụm sharding:
- **Shard** (mảnh) = mỗi mảnh giữ **một phần** dữ liệu (bản thân mỗi shard là một replica set để vẫn an toàn).
- **`mongos`** (router — **bộ định tuyến**) = "quầy thông tin": app hỏi nó, nó **chỉ tới đúng shard** chứa dữ liệu cần.
- **Config server** (máy chủ cấu hình) = kho **metadata** (dữ liệu-về-dữ liệu) ghi "phần nào nằm ở shard nào".
- **Chunk** (khối) = dữ liệu được chia thành các **khoảng** gọi là chunk; một bộ phận tên **balancer** (bộ cân bằng) tự **san chunk cho đều** giữa các shard.

Chia dữ liệu dựa trên **shard key** (chìa khóa chia mảnh — field quyết định mỗi document về shard nào). Hai kiểu:
- **Ranged sharding** (chia theo khoảng giá trị): tốt cho tìm-theo-khoảng, nhưng **dễ tạo hot shard** nếu chìa khóa cứ tăng dần.
- **Hashed sharding** (chia theo **băm** — biến chìa khóa thành số ngẫu-nhiên-đều rồi chia): phân tán **rất đều**, tránh hot shard, nhưng tìm-theo-khoảng thì phải hỏi mọi shard.

> **hot shard** (mảnh "nóng") = một shard bị dồn quá nhiều truy cập/ghi trong khi các shard khác rảnh → nó nghẽn, cả cụm chậm theo. Đây là hậu quả kinh điển của chọn shard key kém.

MongoDB 8.0 phân phối dữ liệu qua shard **nhanh hơn tới ~50 lần** so với trước và cho **reshard** (đổi shard key) **không phải tắt hệ thống** — nhưng vẫn tốn kém, nên chọn đúng từ đầu vẫn hơn nhiều.

## 3.5. Đọc `explain` — kỹ năng phân biệt trình độ

Công cụ `explain()` cho bạn biết MongoDB **thực sự làm gì** để trả lời câu hỏi:
- Thấy **`COLLSCAN`** (collection scan) = đang **quét toàn bộ** → **xấu**, thiếu index.
- Thấy **`IXSCAN`** (index scan) = đang **dùng index** → **tốt**.
- **`totalDocsExamined`** (số document phải xem) lớn hơn nhiều **`nReturned`** (số trả về) = index chưa lọc tốt, cần chỉnh.

```python
stats = db.users.find({"email": "an@example.com"}).explain("executionStats")
print(stats["queryPlanner"]["winningPlan"]["stage"])   # muốn thấy 'IXSCAN'
```

## 3.6. ⚠️ Các tình huống hỏng thường gặp (edge case)

- **Hot shard / jumbo chunk:** shard key kém (ví dụ dùng thời gian tăng đơn điệu) → mọi lệnh ghi mới dồn vào một shard.
- **Rollback trên replica set:** primary cũ chết trước khi secondary chép kịp → khi nó quay lại, các lệnh ghi chưa được đa số nhận sẽ bị **hủy ngược** (**rollback**). Dùng `w:"majority"` để tránh mất dữ liệu ngầm.
- **Document 16MB & mảng vô hạn:** ghi/đọc **bất ngờ lỗi** khi document phình quá cỡ.
- **Working set tràn RAM:** máy đọc đĩa liên tục, độ trễ tăng vọt (gọi là **thrashing** — quần quật đảo dữ liệu).

## ✅ Tự kiểm tầng ADVANCED
1. **Working set** là gì, và vì sao "working set có vừa RAM không" là câu hỏi quan trọng nhất về hiệu năng?
2. Trong replica set: **primary / secondary / oplog / election** mỗi cái làm gì? Khi primary chết thì chuyện gì xảy ra?
3. MongoDB nghiêng **C hay A** trong CAP? Điều đó nghĩa là gì với người dùng khi mất primary?
4. Sharding để làm gì, và **shard key** ảnh hưởng thế nào tới hot shard?

---

# Phần 4 — 🟣 STAFF: Tư duy ra quyết định & thiết kế hệ thống

> Ba tầng trước cho bạn "nó chạy thế nào". Tầng này là "**thiết kế ở quy mô lớn, chọn cái gì và vì sao, so với đối thủ ra sao**". Đây là chỗ phân biệt người *biết* MongoDB với người *ra quyết định* được về MongoDB.

## 4.1. Thiết kế ở quy mô tỷ document

Bài toán: 5 tỷ document, 500.000 lệnh ghi mỗi giây, đọc từ khắp thế giới. Tư duy staff, theo thứ tự ưu tiên:

1. **Working set trước, dung lượng sau.** Câu hỏi đầu tiên **không** phải "tổng dữ liệu bao nhiêu TB" mà là **"phần dữ liệu nóng có vừa RAM không?"**. Không vừa → mọi câu hỏi đập vào đĩa → chết. Đây là nút thắt #1.
2. **Shard để scale ghi.** Một replica set chỉ có **một primary** → sức ghi bị chặn ở một máy. Muốn 500k ghi/giây → **phải sharding**, phân tán lệnh ghi qua nhiều primary.
3. **Cỡ index.** Index cũng phải vừa RAM để nhanh; index quá nhiều/quá to → **giành RAM** với dữ liệu.

## 4.2. Quyết định sống còn: chọn Shard Key 🧩

Đây là quyết định **khó đảo ngược nhất** và là câu **hay được hỏi ở phỏng vấn staff**. Một shard key tốt cần ba tính chất:

- **High cardinality** (**cardinality** = số lượng giá trị khác nhau; **high** = cao) → nhiều giá trị khác nhau để chia được nhỏ. Lấy "giới tính" (chỉ 2 giá trị) làm shard key = **tệ**, không chia nhỏ được.
- **Even distribution** (phân tán đều) → không dồn cục vào một shard (tránh hot shard).
- **Query isolation** (cô lập truy vấn) → các câu hỏi phổ biến chỉ chạm **một (hoặc ít) shard**, thay vì phải hỏi **tất cả** (hỏi tất cả gọi là **fan-out**, rất tốn).

Ví dụ kinh điển: dùng `timestamp` (thời gian) làm shard key → mọi document mới dồn vào **shard cuối cùng** (hot shard). Sửa: dùng **hashed `_id`** (phân tán đều) hoặc **compound key** như `{ tenant_id, timestamp }` (cô lập theo từng khách hàng). MongoDB 8.0 cho reshard không downtime, nhưng vẫn tốn — **chọn đúng từ đầu vẫn rẻ hơn nhiều.**

## 4.3. Khi nào NÊN / KHÔNG NÊN dùng MongoDB

**NÊN dùng khi:**
- Schema **linh hoạt / đổi nhanh**, dữ liệu **tự nhiên có dạng document** (catalog sản phẩm, hồ sơ người dùng, hệ quản trị nội dung, sự kiện).
- Cần **scale ngang** dễ dàng.
- Muốn để **vector search** nằm chung chỗ với dữ liệu vận hành (khỏi phải dựng một database vector riêng).

**KHÔNG NÊN (cân nhắc thứ khác):**
- **Giao dịch phức tạp nhiều bảng, cần toàn vẹn cực mạnh** (ngân hàng, kế toán) → **PostgreSQL** (relational) hợp hơn. (MongoDB có làm được **transaction** nhưng đó không phải thế mạnh và **tốn hiệu năng**. **Transaction** = một nhóm thao tác "được ăn cả, ngã về không" — hoặc thành công hết, hoặc hủy hết; **ACID** là bộ bốn bảo đảm mạnh của giao dịch: Atomicity-nguyên tử, Consistency-nhất quán, Isolation-cô lập, Durability-bền.)
- **Ghi cực lớn, cần luôn-ghi-được kể cả khi mạng chia cắt, nhiều vùng cùng ghi** → **Cassandra** (không có ông chủ, ghi được cả khi phân mảnh — chọn A trong CAP).
- **Phân tích kiểu SQL phức tạp, JOIN nhiều bảng** → kho dữ liệu phân tích (data warehouse như Snowflake/BigQuery).

**Bảng so 3 database (ôn phỏng vấn):**

| Tiêu chí | MongoDB | PostgreSQL | Cassandra |
|---|---|---|---|
| Mô hình dữ liệu | Document | Quan hệ (bảng) | Wide-column (bảng rộng) |
| Schema | Linh hoạt | Cứng (chặt chẽ) | Bán linh hoạt |
| Nhất quán (CAP) | **CP** (mặc định mạnh) | Mạnh (ACID) | **AP** (eventual, chỉnh được) |
| Scale ghi | **Sharding** | Chủ yếu scale dọc | **Xuất sắc** (không có ông chủ) |
| Ghép bảng (JOIN) | `$lookup` (hạn chế) | **Xuất sắc** | Không khuyến khích |
| Hợp khi | Document, đổi nhanh | Giao dịch, toàn vẹn | Ghi lớn, luôn-bật đa vùng |

> **scale dọc (vertical scaling)** = mở rộng bằng cách **mua một máy mạnh hơn** (thêm CPU/RAM cho chính máy đó), đối lập với scale ngang (thêm nhiều máy). Scale dọc có trần cứng — không có máy nào to vô hạn.

## 4.4. Chi phí, độ trễ, độ tin cậy, giám sát

- **Chi phí:** chủ yếu do **RAM** (giữ working set + index) và dung lượng. Mẹo tiết kiệm: bật nén; dùng **TTL index** (**Time-To-Live** — index tự **xóa dữ liệu quá hạn** sau một khoảng thời gian) để dọn dữ liệu cũ; đẩy dữ liệu ít dùng sang lưu trữ rẻ (cold storage).
- **Độ trễ (latency):** đọc từ index-nằm-trong-RAM ~ dưới 1 mili-giây; đọc phải đập vào đĩa ~ chục mili-giây. Thứ thật sự giết trải nghiệm người dùng là **p99 latency** — **độ trễ mà 99% yêu cầu nhanh hơn con số này**, tức nhìn vào nhóm **chậm nhất**, không nhìn số trung bình.
- **Các kiểu hỏng:** primary chết → vài giây bầu lại (khựng ghi); working set tràn RAM → chậm quần quật; hot shard → nghẽn cục bộ; mảng vô hạn → document lỗi.
- **Phải giám sát:** **replication lag** (secondary trễ bao nhiêu so với primary), tỉ lệ trúng cache (cache hit ratio) của WiredTiger, p95/p99, số kết nối, tỉ lệ `COLLSCAN`, độ phân bố chunk giữa các shard, và **oplog window** (nhật ký oplog phải đủ dài để secondary kịp bám theo).

## 4.5. Ảnh hưởng tới tổ chức

- **Nói cho người không rành kỹ thuật:** *"MongoDB như một tủ hồ sơ thông minh — không bắt mọi hồ sơ cùng một mẫu, nên khi sản phẩm đổi yêu cầu, team thêm thông tin mới **trong ngày** thay vì mất **cả tuần** đổi cấu trúc database."* Nhấn vào **tốc độ ra tính năng** và **chịu tải khi người dùng tăng**, đừng nói "BSON, oplog".
- **Con dao hai lưỡi của schema linh hoạt:** ship nhanh giai đoạn đầu, nhưng **thiếu kỷ luật = nợ kỹ thuật** (mỗi document một kiểu → code xử lý loạn). Staff phải áp **schema validation** (đặt ra một số quy tắc bắt buộc cho document) và quy ước **ngay từ đầu**.

## 4.6. 📐 Câu hỏi thiết kế hệ thống mẫu + khung trả lời staff

> **Đề:** *"Thiết kế backend cho một bảng tin (feed) mạng xã hội phục vụ 50 triệu người dùng, dùng MongoDB."*

Trả lời theo 5 nhịp:

1. **Hỏi lại cho rõ (clarify):** Đọc nhiều hay ghi nhiều? Feed cần **thời gian thực** hay chấp nhận trễ nhẹ? Có cần vector search (gợi ý nội dung) không?
2. **Thiết kế dữ liệu:** collection `posts` (nhúng sẵn thông tin tác giả để khỏi phải JOIN mỗi lần đọc feed), `users`, `follows`. Áp "accessed together, stored together". Bình luận thì **reference** (vì số lượng vô hạn).
3. **Index:** compound index theo **ESR**, ví dụ `{ author_id: 1, created_at: -1 }` cho feed theo tác giả, theo thời gian.
4. **Scale:** shard `posts` theo **hashed `_id`** (tránh hot shard), hoặc `{ author_id, created_at }` — nhưng cảnh giác tác giả nổi tiếng gây hot shard. Dùng replica set cho HA; đọc feed từ **secondary** để giảm tải (chấp nhận trễ nhẹ).
5. **Đánh đổi + vector search:** để gợi ý "bài tương tự", **nhúng embedding** ngay vào document `posts` + dùng `$vectorSearch` → **khỏi cần database vector riêng**, tránh phải đồng bộ hai nguồn. Nói rõ trade-off: *"Tôi đọc feed từ secondary để scale đọc, chấp nhận trễ vài trăm mili-giây vì feed không cần khớp tuyệt đối; nhưng ngay sau khi đăng bài thì đọc từ primary để người dùng thấy bài mình vừa đăng."*

> **embedding (trong vector search)** = biến một nội dung (chữ, ảnh) thành một **dãy số** sao cho hai nội dung **giống nhau về ý nghĩa** thì hai dãy số **gần nhau**. Nhờ vậy "tìm bài tương tự" = "tìm dãy số gần nhất". `$vectorSearch` làm đúng việc đó, và nó là một **stage** của aggregation pipeline (nên ta mới cần hiểu pipeline ở tầng INTERMEDIATE).

**Điểm ăn tiền:** gắn mọi lựa chọn với **con số + đánh đổi có chủ đích**, và biết nối MongoDB lõi sang vector search (đúng mạch khóa học).

## ✅ Tự kiểm tầng STAFF
1. Ở quy mô lớn, câu hỏi hiệu năng **đầu tiên** phải hỏi là gì (và vì sao không phải "tổng bao nhiêu TB")?
2. Ba tính chất của một **shard key** tốt là gì? Cho một ví dụ shard key **tệ** và cách sửa.
3. MongoDB **CP** còn Cassandra **AP** — khác biệt này ảnh hưởng thế nào tới lựa chọn khi cần "luôn ghi được kể cả mất mạng cục bộ"?
4. Nêu một câu **trade-off** bạn sẽ nói trong phỏng vấn khi thiết kế feed đọc-nhiều.

---

# Phần 5 — 🎯 ĐỌC ĐÁP ÁN & CHỐT ĐỂ ĐI PHỎNG VẤN

## 5.1. Những điểm đáp án tầm Staff PHẢI khớp (checklist)

1. MongoDB lưu **document giống JSON, linh hoạt**, không schema cứng → hợp dữ liệu đổi nhanh / không đều.
2. Ánh xạ SQL: **table→collection, row→document, column→field, primary key→`_id`**.
3. Thực chất lưu **BSON**, document tối đa **16MB**.
4. Không index = **collection scan O(N)**; có index (B-tree) = **O(log N)**. Luôn dùng `explain()`.
5. Compound index sắp theo **ESR**; sai thứ tự = index vô dụng.
6. **Aggregation pipeline** là công cụ mạnh nhất — và `$vectorSearch` là một stage của nó.
7. Thiết kế dữ liệu = **embed** (đọc chung) vs **reference** (vô hạn / nhiều-nhiều).
8. **Replica set** cho HA (oplog + election, tự failover); MongoDB nghiêng **CP**.
9. **Sharding** cho scale ngang; **shard key** là quyết định sống còn (cardinality, distribution, isolation).
10. **Atlas** lo vận hành; gói M0 miễn phí đủ để làm lab vector search.

## 5.2. Từ khóa bắt buộc thuộc

| Từ khóa | Nghĩa gọn một dòng |
|---|---|
| **Document** | Bản ghi field–value dạng JSON; đơn vị dữ liệu cơ bản. |
| **Collection** | Nhóm document; tương đương table SQL. |
| **BSON** | JSON nhị phân MongoDB lưu trên đĩa; tối đa 16MB/document. |
| **`_id` / ObjectId** | Khóa chính duy nhất; ObjectId 12 byte, gần như tăng theo thời gian. |
| **Flexible schema** | Không cần định nghĩa cấu trúc trước. |
| **CRUD** | Create, Read, Update, Delete. |
| **Index (B-tree)** | Cấu trúc tăng tốc O(N)→O(log N); đổi lại ghi chậm hơn. |
| **Compound index / ESR** | Index nhiều field; sắp Equality→Sort→Range. |
| **Aggregation pipeline** | Chuỗi stage biến đổi dữ liệu; nền của `$vectorSearch`. |
| **`$lookup`** | Stage làm JOIN giữa các collection. |
| **Embed vs Reference** | Nhúng dữ liệu vào document vs lưu tham chiếu `_id`. |
| **WiredTiger** | Bộ máy lưu trữ mặc định; khóa mức document + nén + cache. |
| **Working set** | Phần dữ liệu nóng; phải vừa RAM nếu không sẽ chậm. |
| **Replica set** | Nhóm máy giữ cùng data; primary + secondary + oplog + election. |
| **Oplog** | Nhật ký thao tác ghi để secondary chép theo. |
| **Write concern (`w`)** | Độ bền khi ghi; `majority` là mặc định từ 5.0. |
| **Read preference / concern** | Đọc từ đâu và mức nhất quán ra sao. |
| **CAP → CP** | Khi mất primary, ưu tiên nhất quán (tạm ngừng ghi). |
| **Sharding** | Chia data qua nhiều máy để scale ngang. |
| **Shard key** | Field quyết định cách chia data; chọn sai rất khó sửa. |
| **mongos / config server** | Bộ định tuyến / kho metadata sharding. |
| **MongoDB Atlas** | Bản cloud fully-managed (backup, HA, scaling, bảo mật). |

## 5.3. Mental model để nhớ cả bài (dùng khi bí)

- **Tủ hồ sơ mẫu cứng (SQL) vs thư mục giấy tự do (MongoDB).**
- **Index = mục lục sách:** không có nó phải lật từng trang tìm từ khóa.
- **Aggregation pipeline = dây chuyền nhà máy:** dữ liệu chảy qua từng trạm xử lý.
- **Replica set = đội có đội trưởng:** đội trưởng (primary) chỉ huy; chết thì cả đội bầu người mới ngay.
- **Sharding = thư viện nhiều chi nhánh; `mongos` là quầy thông tin chỉ bạn tới đúng chi nhánh.**

## 5.4. Code cần thuộc lòng

```python
# (a) CRUD
users.insert_one({"name": "A"})
users.find_one({"name": "A"})
users.update_one({"name": "A"}, {"$set": {"age": 30}})
users.delete_one({"name": "A"})

# (b) Index + explain (chứng minh hiểu hiệu năng)
db.users.create_index([("email", 1)])
db.users.find({"email": "x"}).explain("executionStats")   # muốn thấy IXSCAN

# (c) Aggregation group + sort (hay bị bảo viết)
db.orders.aggregate([
  {"$match": {"status": "paid"}},
  {"$group": {"_id": "$user_id", "spent": {"$sum": "$amount"}}},
  {"$sort":  {"spent": -1}},
  {"$limit": 10}
])
```

## 5.5. Câu phỏng vấn hay gặp + gợi ý trả lời gọn

1. **"MongoDB khác relational DB thế nào? Khi nào chọn cái nào?"**
   → Document linh hoạt vs bảng cứng. Chọn MongoDB khi schema đổi nhanh / dữ liệu tự nhiên là document / cần scale ngang; chọn SQL khi cần giao dịch phức tạp + toàn vẹn mạnh + JOIN nhiều.

2. **"MongoDB có ACID không?"** *(câu bẫy)*
   → Có: mỗi thao tác trên **một document** là atomic mặc định; từ 4.0 hỗ trợ **giao dịch nhiều document**. Nhưng transaction không phải thế mạnh, tốn hiệu năng — thiết kế nên **nhúng dữ liệu** để một document là đủ, tránh cần transaction.

3. **"Vì sao query nhanh lúc dev, chậm lúc chạy thật?"**
   → Thiếu index → collection scan O(N); ít data không thấy, nhiều data thì lộ. Dùng `explain()` để bắt `COLLSCAN`, thêm index đúng ESR.

4. **"Chọn shard key thế nào?"** *(câu phân biệt staff)*
   → Ba tiêu chí: high cardinality, even distribution, query isolation. Tránh key tăng đơn điệu (hot shard). Ưu tiên hashed hoặc compound key. Nhấn: đổi shard key rất tốn dù 8.0 cho reshard.

5. **"Primary chết thì sao?"**
   → Secondary phát hiện qua heartbeat, tổ chức **election** (kiểu RAFT), bầu primary mới trong vài giây; ghi tạm khựng. `w:"majority"` đảm bảo ghi đã commit không bị rollback.

6. **"Embed hay reference?"** *(câu trade-off)*
   → "Accessed together, stored together." Embed cho quan hệ ít + đọc chung; reference cho vô hạn / nhiều-nhiều. Cảnh giác mảng vô hạn vượt 16MB.

7. **"MongoDB là CP hay AP?"**
   → **CP**: khi mất primary / mạng chia cắt, cụm ưu tiên nhất quán (tạm không nhận ghi) hơn là luôn sẵn sàng. Ngược với Cassandra (AP).

## 5.6. Câu "một dòng" đắt giá (nói ra là ăn điểm)

- *"MongoDB không bắt bạn biết trước hình dạng dữ liệu — vì đời thực thì bạn không biết."*
- *"Ở quy mô lớn, kẻ thù không phải dung lượng đĩa mà là **working set có vừa RAM không**."*
- *"Không có index, mọi câu query đẹp đẽ của bạn là một vòng lặp chạy qua cả tỷ document."*
- *"Shard key chọn một lần, trả giá mãi mãi — chọn cho cardinality, distribution và isolation."*
- *"Aggregation pipeline là nơi MongoDB thật sự mạnh — và cũng là nơi vector search sống (`$vectorSearch`)."*
- *"Schema linh hoạt là con dao hai lưỡi: ship nhanh hôm nay, hỗn loạn ngày mai nếu không có kỷ luật validation."*

---

### 📌 Ghi chú cập nhật (giữa 2026)
- Bản hiện hành: **MongoDB 8.x**. **WiredTiger** là bộ máy lưu trữ mặc định (bản cũ MMAPv1 đã bỏ từ lâu).
- MongoDB 8.0: chia dữ liệu qua shard nhanh hơn ~**50 lần**, đọc nhanh hơn tới ~36%, có lệnh `bulkWrite` đa collection, và **reshard shard key không downtime**.
- MongoDB 8.2: cấu hình WiredTiger cache theo **phần trăm RAM**.
- **Write concern mặc định = `majority`** từ 5.0; **`mongosh`** là shell mặc định từ 5.0; **Queryable Encryption** (mã hóa vẫn truy vấn được) có chính thức từ 7.0.
- Trước khi lên production, luôn đối chiếu tài liệu chính thức tại **mongodb.com/docs** vì API/best practice đổi liên tục.
