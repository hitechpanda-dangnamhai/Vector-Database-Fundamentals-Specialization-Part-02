# MongoDB — GIÁO TRÌNH SIÊU DỄ HỌC
*MongoDB — an extremely easy course*

### Đi từ số 0 → tầm Staff, mỗi bước một hớp nhỏ
*From zero to Staff level, one small sip at a time*

> **Cách đọc file này — how to read this file**
>
> Bạn hãy đọc theo thứ tự từ trên xuống.  
> *Read this file in order from top to bottom.*
>
> Bạn đừng nhảy cóc.  
> *Do not skip around.*
>
> Mỗi tầng được xây để "mở khóa" tầng sau.  
> *Each level is built to unlock the next level.*
>
> Bạn hiểu tầng 1 trước.  
> *You understand level 1 first.*
>
> Khi đó tầng 2 mới trôi.  
> *Only then does level 2 flow smoothly.*
>
> Mọi từ tiếng Anh đều được giải nghĩa ngay lần đầu xuất hiện.  
> *Every English word is explained at its first appearance.*
>
> Từ đó được in đậm.  
> *That word is printed in bold.*
>
> Nghĩa của từ được đặt trong ngoặc.  
> *The meaning of the word is placed in parentheses.*
>
> Bạn gặp một từ chưa hiểu.  
> *You meet a word you do not understand.*
>
> Tôi đã quên giải thích từ đó.  
> *I forgot to explain that word.*
>
> Đó là lỗi của giáo trình.  
> *That is a fault of the course.*
>
> Bạn cứ dừng lại.  
> *Just stop right there.*

> **Một câu để nhớ cả bài — one sentence to remember the whole course**
>
> MongoDB là một cái tủ hồ sơ thông minh.  
> *MongoDB is a smart filing cabinet.*
>
> Nó không bắt mọi hồ sơ theo cùng một mẫu.  
> *It does not force every record into the same form.*
>
> Mỗi bản ghi chứa bao nhiêu thông tin tùy ý.  
> *Each record holds as much information as you want.*
>
> MongoDB có thể lớn ra tới hàng tỷ bản ghi.  
> *MongoDB can grow to billions of records.*
>
> Số bản ghi đó trải trên nhiều máy.  
> *Those records are spread across many machines.*
>
> Cả file này chỉ giải thích tường tận câu trên.  
> *This whole file only explains that sentence in detail.*
>
> Phần sau chỉ ra cơ chế phía sau.  
> *The rest points out the mechanism behind it.*
>
> Phần sau cũng chỉ ra cái giá phải trả.  
> *The rest also points out the price you pay.*

> **Vị trí của bài này — where this lesson sits**
>
> Đây là bài nền tảng.  
> *This is a foundation lesson.*
>
> Sau bài này bạn sẽ học vector search — tìm kiếm theo ngữ nghĩa bằng vector trên MongoDB.  
> *After this lesson you will learn vector search on MongoDB.*
>
> Bạn phải nắm MongoDB trước đã.  
> *You must grasp MongoDB first.*
>
> Thông tin trong bài đối chiếu MongoDB 8.x.  
> *The information here is checked against MongoDB 8.x.*
>
> Mốc thời gian là giữa 2026.  
> *The time reference is mid-2026.*

---

# Phần 0 — 🗺️ Bản đồ: bạn sắp đi đâu
*Part 0 — 🗺️ The map: where you are heading*

Hành trình có bốn chặng.  
*The journey has four stages.*

Mỗi chặng dựa trên chặng trước.  
*Each stage builds on the previous stage.*

🟢 **BASIC** là chặng thứ nhất.  
*🟢 **BASIC** is the first stage.*

Chặng này nói MongoDB là **cái gì**.  
*This stage says **what** MongoDB is.*

MongoDB sinh ra để trị một **nỗi đau**.  
*MongoDB was born to cure one specific **pain**.*

Chặng này chỉ ra nỗi đau đó.  
*This stage points out that pain.*

Chặng này dạy bốn thao tác cơ bản.  
*This stage teaches the four basic operations.*

Bốn thao tác đó là thêm, đọc, sửa và xóa.  
*Those four operations are insert, read, update and delete.*

Bạn học qua chuyện đời thường.  
*You learn through everyday stories.*

🟡 **INTERMEDIATE** là chặng thứ hai.  
*🟡 **INTERMEDIATE** is the second stage.*

Chặng này dạy bạn **dùng MongoDB cho khéo**.  
*This stage teaches you to **use MongoDB skillfully**.*

Bạn học cách MongoDB lưu dữ liệu thật sự.  
*You learn how MongoDB really stores data.*

Bạn học "mục lục" để tìm nhanh.  
*You learn the "index page" for fast lookups.*

Bạn học "dây chuyền" xử lý dữ liệu.  
*You learn the "assembly line" for processing data.*

Bạn gặp câu hỏi thiết kế quan trọng nhất.  
*You meet the most important design question.*

Câu hỏi đó là nhét chung hay để riêng.  
*That question is embed together or keep separate.*

🔴 **ADVANCED** là chặng thứ ba.  
*🔴 **ADVANCED** is the third stage.*

Chặng này cho thấy **bên trong máy chạy ra sao**.  
*This stage shows **how the machine runs inside**.*

Bạn học về bộ máy lưu trữ.  
*You learn about the storage engine.*

Một máy trong hệ thống chết.  
*One machine in the system dies.*

Bạn học cách hệ thống vẫn không sập.  
*You learn how the system still stays up.*

Hệ thống bị quá tải.  
*The system becomes overloaded.*

Bạn học cách chia dữ liệu ra nhiều máy.  
*You learn how to split data across many machines.*

🟣 **STAFF** là chặng thứ tư.  
*🟣 **STAFF** is the fourth stage.*

Chặng này rèn tư duy **ra quyết định**.  
*This stage trains **decision-making** thinking.*

Bạn học thiết kế ở quy mô tỷ bản ghi.  
*You learn design at the scale of billions of records.*

Bạn học cách chọn "chìa khóa chia máy".  
*You learn how to choose the "machine-splitting key".*

Đây là một quyết định sống còn.  
*This is a life-or-death decision.*

Bạn so MongoDB với đối thủ.  
*You compare MongoDB against its rivals.*

Bạn trả lời câu hỏi thiết kế hệ thống trong phỏng vấn.  
*You answer system design questions in interviews.*

**Học xong bạn sẽ đạt ba điều.**  
***After finishing you will reach three things.***

Bạn đọc trôi mọi đáp án tầm Staff về MongoDB.  
*You read every Staff-level answer about MongoDB fluently.*

Bạn nói được "vì sao nó thế".  
*You can say "why it is like that".*

Bạn không chỉ nói được "nó là gì".  
*You do not only say "what it is".*

Bạn sẵn sàng học vector search.  
*You are ready to learn vector search.*

---

# Phần 1 — 🟢 BASIC: MongoDB là gì và vì sao nó tồn tại
*Part 1 — 🟢 BASIC: what MongoDB is and why it exists*

## 1.1. Bắt đầu từ một nỗi đau có thật
*1.1. Starting from a real pain*

> **database — cơ sở dữ liệu**
>
> database là một phần mềm chuyên dụng.  
> *A database is a specialized piece of software.*
>
> Phần mềm này lưu trữ dữ liệu một cách có tổ chức.  
> *This software stores data in an organized way.*
>
> Phần mềm này cũng lấy lại dữ liệu.  
> *This software also retrieves data.*
>
> MongoDB là một loại database.  
> *MongoDB is one kind of database.*

Bạn xây một app mạng xã hội.  
*You build a social network app.*

Bạn nhìn vào hai người dùng.  
*You look at two users.*

**An** có tên, email, **3 số điện thoại** và vài sở thích.  
***An** has a name, an email, **3 phone numbers** and a few hobbies.*

**Bình** có tên và email.  
***Bình** has a name and an email.*

Bình **không có số điện thoại** nào.  
*Bình has **no phone number** at all.*

Bình có **địa chỉ công ty**.  
*Bình has a **company address**.*

Bình có **5 dự án**.  
*Bình has **5 projects**.*

Giờ bạn thử lưu hai người này bằng kiểu database truyền thống.  
*Now you try to store these two people in a traditional database.*

Kiểu database đó tên là **relational database** — cơ sở dữ liệu quan hệ.  
*That kind of database is called a **relational database**.*

Ví dụ là MySQL và PostgreSQL.  
*Examples are MySQL and PostgreSQL.*

Chữ "quan hệ" ám chỉ dữ liệu xếp thành các **bảng**.  
*The word "relational" refers to data arranged into **tables**.*

Các bảng đó có liên hệ với nhau.  
*Those tables are linked to each other.*

Kiểu này bắt bạn **định nghĩa bảng cứng TRƯỚC**.  
*This kind forces you to **define a rigid table FIRST**.*

Mỗi bảng có các cột cố định.  
*Each table has a fixed set of columns.*

Sau đó mọi người dùng phải nhét vừa vào đúng các cột đó.  
*After that every user must fit into exactly those columns.*

Rắc rối lập tức xuất hiện.  
*Trouble shows up immediately.*

An có 3 số điện thoại.  
*An has 3 phone numbers.*

Bình có 0 số điện thoại.  
*Bình has 0 phone numbers.*

Bạn phải tạo sẵn các cột `phone1`, `phone2` và `phone3`.  
*You must create the columns `phone1`, `phone2` and `phone3` in advance.*

Người không dùng sẽ để các cột đó trống.  
*A person without phones leaves those columns empty.*

Ô trống đó gọi là **null** — ô không có giá trị.  
*That empty cell is called **null**.*

Cách làm này rất xấu.  
*This approach is very ugly.*

Cách làm này rất tốn chỗ.  
*This approach wastes a lot of space.*

Bình có "5 dự án".  
*Bình has "5 projects".*

Đây là một cấu trúc lồng nhau phức tạp.  
*This is a complex nested structure.*

Bạn thường phải tách nó ra **nhiều bảng**.  
*You usually have to split it into **many tables**.*

Bạn phải **ghép** các bảng lại lúc cần.  
*You must **join** those tables back together when needed.*

Thao tác ghép này gọi là **JOIN** — phép ghép bảng.  
*This joining operation is called a **JOIN**.*

Việc này rất mệt.  
*This is very tiring.*

Ngày mai sản phẩm cần thêm một trường mới.  
*Tomorrow the product needs one more field.*

Bạn phải chạy lệnh đổi cấu trúc bảng.  
*You must run a command to change the table structure.*

Lệnh đó tên là **ALTER TABLE**.  
*That command is called **ALTER TABLE**.*

Lệnh này đôi khi **khóa cả bảng**.  
*This command sometimes **locks the whole table**.*

Lúc đó app tạm thời không dùng được.  
*At that moment the app is temporarily unusable.*

Đây là nỗi đau cốt lõi.  
*This is the core pain.*

**Dữ liệu đời thực không đều đặn như bảng.**  
***Real-world data is not as regular as a table.***

**Dữ liệu đời thực đổi liên tục.**  
***Real-world data changes constantly.***

Relational database muốn bạn **biết trước hình dạng dữ liệu**.  
*A relational database wants you to **know the shape of the data in advance**.*

Thực tế bạn không biết trước hình dạng đó.  
*In reality you do not know that shape in advance.*

## 1.2. Analogy: tủ hồ sơ mẫu cứng vs thư mục giấy tự do
*1.2. Analogy: a rigid filing cabinet vs a folder of free-form papers*

Đây là hình ảnh trụ cột của cả bài.  
*This is the pillar image of the whole lesson.*

Bạn hãy giữ nó trong đầu suốt bài.  
*Keep it in your head for the whole lesson.*

**Relational database là một tủ hồ sơ có mẫu cố định.**  
***A relational database is a filing cabinet with a fixed form.***

Mọi tờ khai phải cùng **một form**.  
*Every sheet must follow **one single form**.*

Bạn phải điền đủ mọi ô.  
*You must fill in every box.*

Bạn điền cả những ô không liên quan tới mình.  
*You even fill boxes that have nothing to do with you.*

**MongoDB là một thư mục đựng các tờ giấy tự do.**  
***MongoDB is a folder holding free-form sheets of paper.***

Mỗi tờ ghi **bao nhiêu thông tin tùy ý**.  
*Each sheet records **as much information as you like**.*

Không tờ nào bị bắt theo cùng một mẫu.  
*No sheet is forced into the same form.*

Bạn cần thêm thông tin.  
*You need to add more information.*

Bạn cứ ghi thêm vào tờ giấy đó.  
*You simply write more on that sheet.*

Bạn **không phải sửa mẫu của cả tủ**.  
*You **do not have to change the form of the whole cabinet**.*

Trong MongoDB, mỗi "tờ giấy" gọi là một **document** — tài liệu.  
*In MongoDB, each "sheet of paper" is called a **document**.*

Những tờ cùng loại được gom vào một **thư mục**.  
*Sheets of the same type are gathered into one **folder**.*

Ví dụ là tất cả người dùng.  
*An example is all the users.*

Thư mục đó gọi là một **collection** — bộ sưu tập.  
*That folder is called a **collection**.*

## 1.3. Từ vựng nền — chỉ cần nhận mặt
*1.3. Base vocabulary — you only need to recognize it*

> **Document — tài liệu, bản ghi**
>
> Một document là một tờ giấy.  
> *A document is one sheet of paper.*
>
> Document được viết dưới dạng các cặp **field–value** — tên và giá trị.  
> *A document is written as **field–value** pairs.*
>
> Ví dụ là `{ "name": "An", "age": 30 }`.  
> *An example is `{ "name": "An", "age": 30 }`.*
>
> Cách viết này trông giống **JSON**.  
> *This notation looks like **JSON**.*
>
> JSON là viết tắt của JavaScript Object Notation.  
> *JSON stands for JavaScript Object Notation.*
>
> JSON là một cách viết dữ liệu bằng cặp `"tên": giá_trị`.  
> *JSON is a way of writing data as `"name": value` pairs.*
>
> JSON rất phổ biến.  
> *JSON is very popular.*
>
> JSON dễ đọc cho cả người lẫn máy.  
> *JSON is easy to read for humans and machines alike.*

> **Field — trường**
>
> Field là "cột" trong document.  
> *A field is a "column" inside a document.*
>
> Ví dụ là `name` và `age`.  
> *Examples are `name` and `age`.*
>
> Field chính là phần "tên".  
> *A field is exactly the "name" part.*

> **Value — giá trị**
>
> Value là phần dữ liệu của field.  
> *A value is the data part of a field.*
>
> Value có thể là một con số.  
> *A value can be a number.*
>
> Value có thể là chữ.  
> *A value can be text.*
>
> Value có thể là một **mảng**.  
> *A value can be an **array**.*
>
> **array** — mảng là một danh sách nhiều phần tử.  
> *An **array** is a list of several elements.*
>
> Ví dụ là `["0901","0902"]`.  
> *An example is `["0901","0902"]`.*
>
> Value thậm chí có thể là **một document lồng bên trong**.  
> *A value can even be **a document nested inside**.*
>
> Kiểu lồng nhau này gọi là **nested** — lồng nhau.  
> *This nesting style is called **nested**.*
>
> Một document chứa một document khác.  
> *One document contains another document.*

> **Collection — bộ sưu tập**
>
> Collection là **nhóm các document**.  
> *A collection is a **group of documents**.*
>
> Collection tương đương "bảng" trong SQL.  
> *A collection matches a "table" in SQL.*
>
> "Bảng" trong SQL gọi là **table**.  
> *A "bảng" in SQL is called a **table**.*
>
> Có một khác biệt một trời một vực.  
> *There is a world of difference here.*
>
> Các document trong cùng collection **không bắt buộc cùng cấu trúc**.  
> *Documents in the same collection **are not required to share a structure**.*

> **NoSQL — không chỉ SQL**
>
> NoSQL là viết tắt của "Not Only SQL".  
> *NoSQL stands for "Not Only SQL".*
>
> Nghĩa tiếng Việt là "không chỉ SQL".  
> *The Vietnamese meaning is "không chỉ SQL".*
>
> NoSQL là tên gọi chung cho một nhóm database.  
> *NoSQL is the umbrella name for a group of databases.*
>
> Nhóm này **không theo mô hình bảng quan hệ cứng**.  
> *This group **does not follow the rigid relational table model**.*
>
> MongoDB thuộc nhóm này.  
> *MongoDB belongs to this group.*
>
> **SQL** là ngôn ngữ chuẩn để nói chuyện với database quan hệ.  
> ***SQL** is the standard language for talking to a relational database.*
>
> Bạn thấy `SELECT ... FROM ...`.  
> *You see `SELECT ... FROM ...`.*
>
> Đó là SQL.  
> *That is SQL.*

> **Schema — lược đồ**
>
> Schema là "hình dạng quy định trước" của dữ liệu.  
> *A schema is the "predefined shape" of the data.*
>
> Schema cũng là "cấu trúc quy định trước" của dữ liệu.  
> *A schema is also the "predefined structure" of the data.*
>
> MongoDB có **flexible schema** — lược đồ linh hoạt.  
> *MongoDB has a **flexible schema**.*
>
> Tên gọi khác là **schema-less**.  
> *Another name for it is **schema-less**.*
>
> Bạn **không phải khai báo cấu trúc trước**.  
> *You **do not have to declare the structure in advance**.*

**Đây là bảng đối chiếu SQL ↔ MongoDB.**  
***This is the SQL ↔ MongoDB mapping table.***

Bạn nhớ bảng này.  
*You remember this table.*

Bạn hiểu được nửa bài.  
*You then understand half of the lesson.*

| Relational (SQL) | MongoDB |
|---|---|
| Database / Database | Database / Database |
| Table — bảng / Table | **Collection** / **Collection** |
| Row — dòng / Row | **Document** / **Document** |
| Column — cột / Column | **Field** / **Field** |
| JOIN — ghép bảng / JOIN | **Embedding** hoặc `$lookup`, nói sau / **Embedding** or `$lookup`, explained later |
| Primary key — khóa chính / Primary key | **`_id`**, tự động / **`_id`**, automatic |

> **Primary key — khóa chính**
>
> Primary key là một trường **duy nhất**.  
> *A primary key is a **unique** field.*
>
> Trường này phân biệt từng bản ghi.  
> *This field distinguishes every single record.*
>
> Không bản ghi nào trùng bản ghi nào.  
> *No record duplicates another record.*
>
> Trong MongoDB, primary key tên là **`_id`**.  
> *In MongoDB, the primary key is named **`_id`**.*
>
> Bạn không tự đặt `_id`.  
> *You do not set `_id` yourself.*
>
> Khi đó MongoDB **tự tạo** nó cho bạn.  
> *Then MongoDB **creates it automatically** for you.*

## 1.4. Chạy tay một ví dụ
*1.4. Running one example by hand*

Ta có một collection tên `users`.  
*We have a collection named `users`.*

Collection này chứa hai document.  
*This collection holds two documents.*

Hai document có **cấu trúc khác nhau**.  
*The two documents have **different structures**.*

SQL không cho làm điều này một cách dễ dàng.  
*SQL does not let you do this easily.*

```json
// Document 1
// Document 1
{
  "_id": ObjectId("665f1a..."),   // MongoDB tự thêm nếu bạn không cung cấp
                                  // MongoDB adds this automatically when you do not supply it
  "name": "An",
  "email": "an@example.com",
  "phones": ["0901", "0902"]       // một mảng — SQL phải tách bảng riêng
                                   // an array — SQL would need a separate table
}

// Document 2 — thiếu phones, lại thừa company (VẪN hợp lệ trong cùng collection!)
// Document 2 — no phones, extra company (STILL valid in the same collection!)
{
  "_id": ObjectId("665f1b..."),
  "name": "Bình",
  "email": "binh@example.com",
  "company": { "name": "Acme", "role": "CTO" }   // một document lồng bên trong
                                                 // a nested document inside
}
```

Bạn muốn tìm người tên "An".  
*You want to find the person named "An".*

Hệ thống **chưa có công cụ tìm nhanh**.  
*The system **has no fast lookup tool yet**.*

MongoDB làm việc này một cách thủ công.  
*MongoDB does this job manually.*

1. Mở collection `users`.  
   *Open the `users` collection.*
2. **Duyệt từng document**.  
   ***Scan every document one by one**.*  
   MongoDB so field `name` với chữ "An".  
   *MongoDB compares the `name` field against "An".*
3. Document 1 khớp.  
   *Document 1 matches.*  
   MongoDB trả về nó.  
   *MongoDB returns it.*  
   Document 2 không khớp.  
   *Document 2 does not match.*  
   MongoDB bỏ qua nó.  
   *MongoDB skips it.*

Cách "lật từng tờ để tìm" này gọi là **collection scan** — quét toàn bộ collection.  
*This "flip through every sheet" approach is called a **collection scan**.*

Với 3 tờ giấy, cách này rất nhanh.  
*With 3 sheets, this approach is very fast.*

Với **100 triệu** tờ giấy, cách này là **thảm họa**.  
*With **100 million** sheets, this approach is a **disaster**.*

Tên kỹ thuật của độ chậm này là **O(N)**.  
*The technical name for this slowness is **O(N)**.*

Bạn đọc nó là "Big-O của N".  
*You read it as "Big-O of N".*

**Thời gian tăng thẳng theo số lượng dữ liệu.**  
***The time grows linearly with the amount of data.***

Bạn gấp đôi dữ liệu.  
*You double the data.*

Thời gian cũng gấp đôi.  
*The time doubles as well.*

Vì vậy ta cần **index** — mục lục ở tầng sau.  
*So we need an **index** at the next level.*

## 1.5. Bốn thao tác cơ bản — CRUD
*1.5. The four basic operations — CRUD*

Mọi database đều xoay quanh bốn việc.  
*Every database revolves around four jobs.*

Bốn việc đó viết tắt là **CRUD**.  
*Those four jobs are abbreviated as **CRUD**.*

CRUD gồm **C**reate, **R**ead, **U**pdate và **D**elete.  
*CRUD covers **C**reate, **R**ead, **U**pdate and **D**elete.*

Nghĩa tiếng Việt là tạo, đọc, sửa và xóa.  
*The Vietnamese meanings are tạo, đọc, sửa and xóa.*

Đây là cách làm **bằng `mongosh`**.  
*Here is the way to do it **with `mongosh`**.*

`mongosh` là **MongoDB Shell**.  
*`mongosh` is the **MongoDB Shell**.*

Đó là cửa sổ dòng lệnh để gõ lệnh trực tiếp cho MongoDB.  
*It is a command-line window for typing commands straight to MongoDB.*

```javascript
// CREATE — chèn một document
// CREATE — insert one document
db.users.insertOne({ name: "An", email: "an@example.com", age: 30 })

// READ — tìm document
// READ — find documents
db.users.find({ name: "An" })

// UPDATE — sửa một field ($set nghĩa là "đặt giá trị")
// UPDATE — change one field ($set means "set the value")
db.users.updateOne({ name: "An" }, { $set: { age: 31 } })

// DELETE — xóa
// DELETE — remove
db.users.deleteOne({ name: "An" })
```

Đây là cách làm **bằng Python**.  
*Here is the way to do it **with Python**.*

Bạn dùng thư viện **`pymongo`**.  
*You use the **`pymongo`** library.*

Đó là bộ công cụ để code Python nói chuyện với MongoDB.  
*It is the toolkit that lets Python code talk to MongoDB.*

```python
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")  # kết nối tới MongoDB
                                                    # connect to MongoDB
db = client["mydb"]          # chọn (hoặc tạo) database
                             # pick (or create) the database
users = db["users"]          # chọn (hoặc tạo) collection
                             # pick (or create) the collection

users.insert_one({"name": "An", "email": "an@example.com", "age": 30})  # CREATE
                                                                        # CREATE
doc = users.find_one({"name": "An"})                                    # READ
                                                                        # READ
users.update_one({"name": "An"}, {"$set": {"age": 31}})                 # UPDATE
                                                                        # UPDATE
users.delete_one({"name": "An"})                                        # DELETE
                                                                        # DELETE
client.close()
```

Bạn chưa cần thuộc lòng đoạn code này.  
*You do not need to memorize this code yet.*

Bạn chỉ cần thấy một điều.  
*You only need to notice one thing.*

**Bốn việc đó rất giản dị.**  
***Those four jobs are very simple.***

Cú pháp là "đưa vào một document".  
*The syntax is "hand in one document".*

Cú pháp cũng là "đưa vào một điều kiện tìm".  
*The syntax is also "hand in one search condition".*

## ✅ Tự kiểm tầng BASIC
*✅ Self-check for the BASIC level*

1. Vì sao **hai document** trong cùng một collection có thể có cấu trúc khác nhau?  
   *Why can **two documents** in the same collection have different structures?*  
   Vì sao hai **row** trong cùng một bảng SQL thì không?  
   *Why can two **rows** in the same SQL table not do that?*
2. Hãy điền từ tương đương theo thuật ngữ SQL.  
   *Fill in the equivalent terms in SQL vocabulary.*  
   Collection ↔ ? , Document ↔ ? , Field ↔ ?  
   *Collection ↔ ? , Document ↔ ? , Field ↔ ?*
3. Hệ thống không có index.  
   *The system has no index.*  
   Tìm một document theo `name` tốn độ phức tạp bao nhiêu?  
   *What complexity does finding a document by `name` cost?*  
   Vì sao?  
   *Why?*

---

# Phần 2 — 🟡 INTERMEDIATE: Dùng MongoDB cho khéo
*Part 2 — 🟡 INTERMEDIATE: using MongoDB skillfully*

> **Tầng này thêm gì — what this level adds**
>
> Ở BASIC bạn đã có "thư mục giấy tự do".  
> *At BASIC you already had the "folder of free-form papers".*
>
> Bạn cũng đã có CRUD.  
> *You also already had CRUD.*
>
> Tầng này cho biết MongoDB **thật sự lưu gì**.  
> *This level tells you **what MongoDB really stores**.*
>
> Tầng này dạy cách làm **tìm nhanh**.  
> *This level teaches you how to **search fast**.*
>
> Tầng này dạy **dây chuyền xử lý** dữ liệu.  
> *This level teaches the data **processing pipeline**.*
>
> Tầng này dạy cách **kết nối**.  
> *This level teaches how to **connect**.*
>
> Tầng này nêu câu hỏi thiết kế **quan trọng nhất**.  
> *This level raises the **most important** design question.*
>
> Câu hỏi đó là nhét chung hay để riêng.  
> *That question is embed together or keep separate.*

## 2.1. BSON — thứ MongoDB thực sự lưu (không hẳn là JSON) 🧩
*2.1. BSON — what MongoDB actually stores (not exactly JSON) 🧩*

Ta nói document "trông giống JSON".  
*We said a document "looks like JSON".*

Câu đó đúng.  
*That statement is correct.*

Câu đó chưa đủ.  
*That statement is not complete.*

Trên đĩa, MongoDB lưu ở dạng **BSON** — Binary JSON.  
*On disk, MongoDB stores data as **BSON**.*

BSON là JSON dạng **nhị phân**.  
*BSON is the **binary** form of JSON.*

Dữ liệu được mã hóa thành byte cho máy đọc nhanh.  
*The data is encoded into bytes for fast machine reading.*

BSON thêm được nhiều **kiểu dữ liệu**.  
*BSON adds several extra **data types**.*

JSON chữ thường thiếu các kiểu đó.  
*Plain text JSON lacks those types.*

Ví dụ là số nguyên, số thực, ngày tháng (`Date`), `ObjectId` và dữ liệu nhị phân.  
*Examples are integers, floats, dates (`Date`), `ObjectId` and binary data.*

Nhờ vậy máy **đọc nhanh hơn**.  
*Thanks to that the machine **reads faster**.*

Máy cũng **xử lý nhanh hơn**.  
*The machine also **processes faster**.*

BSON tốn ít chỗ hơn JSON viết bằng chữ.  
*BSON takes less space than text-written JSON.*

> **Giới hạn phải nhớ đời — a limit to remember forever**
>
> Một document tối đa **16 MB**.  
> *One document is capped at **16 MB**.*
>
> Bạn cần lưu thứ lớn hơn mức đó.  
> *You need to store something bigger than that.*
>
> Bạn phải tách nó ra nhỏ.  
> *You must split it into smaller pieces.*
>
> Bạn cũng có thể dùng một cơ chế riêng tên GridFS.  
> *You can also use a separate mechanism called GridFS.*
>
> GridFS dùng để lưu file lớn.  
> *GridFS is used for storing large files.*

## 2.2. `_id` và ObjectId — chìa khóa tự sinh khôn ngoan
*2.2. `_id` and ObjectId — a clever self-generated key*

Mỗi document **bắt buộc** có field `_id`.  
*Every document **must** have an `_id` field.*

Field này là **duy nhất**.  
*This field is **unique**.*

Đây chính là primary key.  
*This is exactly the primary key.*

Bạn không cung cấp `_id`.  
*You do not supply an `_id`.*

MongoDB tự sinh một **ObjectId**.  
*MongoDB then generates an **ObjectId** by itself.*

ObjectId là một mã 12 byte.  
*An ObjectId is a 12-byte code.*

Mã này ghép từ ba phần.  
*This code is assembled from three parts.*

Phần đầu là **mốc thời gian** 4 byte.  
*The first part is a 4-byte **timestamp**.*

Phần giữa là phần **ngẫu nhiên** 5 byte.  
*The middle part is a 5-byte **random** section.*

Phần cuối là một **bộ đếm** 3 byte.  
*The last part is a 3-byte **counter**.*

Có hai hệ quả hay bị hỏi.  
*There are two consequences that get asked often.*

ObjectId có mốc thời gian ở đầu.  
*An ObjectId carries a timestamp at its head.*

ObjectId **gần như tăng dần theo thời gian**.  
*An ObjectId is **almost always increasing over time**.*

Bạn sắp xếp theo `_id`.  
*You sort by `_id`.*

Kết quả gần đúng bằng thứ tự tạo.  
*The result roughly equals creation order.*

ObjectId được sinh **ở phía máy khách**.  
*An ObjectId is generated **on the client side**.*

client là máy hoặc app của bạn.  
*The client is your machine or your app.*

Máy khách **không phải hỏi server**.  
*The client **does not have to ask the server**.*

Vì vậy hệ thống **không có nút thắt**.  
*So the system has **no bottleneck**.*

SQL truyền thống có nút thắt kiểu "xin số thứ tự tự tăng".  
*Traditional SQL has an "ask for the next auto-increment number" bottleneck.*

## 2.3. Index — biến "lật từng tờ" thành "tra mục lục"
*2.3. Index — turning "flip every sheet" into "check the index page"*

Bạn còn nhớ nỗi đau O(N) ở BASIC.  
*You still remember the O(N) pain from BASIC.*

**Index** — chỉ mục là lời giải.  
***Index** is the answer.*

**Analogy:** index là **mục lục ở cuối quyển sách**.  
***Analogy:** an index is the **index page at the back of a book**.*

Quyển sách không có mục lục.  
*The book has no index page.*

Bạn muốn tìm một từ.  
*You want to find one word.*

Bạn phải đọc từng trang.  
*You must read page after page.*

Chi phí là O(N).  
*The cost is O(N).*

Quyển sách có mục lục.  
*The book has an index page.*

Bạn nhảy thẳng tới đúng trang.  
*You jump straight to the right page.*

Index mặc định của MongoDB là kiểu **B-tree**.  
*The default MongoDB index is a **B-tree**.*

B-tree là một cấu trúc **cây**.  
*A B-tree is a **tree** structure.*

Cấu trúc này giữ dữ liệu **sắp xếp sẵn**.  
*This structure keeps the data **pre-sorted**.*

Nó tìm bằng cách "chia đôi liên tục".  
*It searches by "halving again and again".*

Nó không lướt hết dữ liệu.  
*It does not scan through everything.*

Nhờ đó tìm một giá trị chỉ tốn **O(log N)**.  
*Thanks to that, finding one value costs only **O(log N)**.*

Bạn đọc nó là "Big-O của log N".  
*You read it as "Big-O of log N".*

Tốc độ này **cực nhanh**.  
*This speed is **extremely fast**.*

Dữ liệu tăng gấp đôi.  
*The data doubles.*

Công sức chỉ tăng thêm một chút xíu.  
*The effort grows only a tiny bit.*

```javascript
// Tạo index trên field email (số 1 = sắp tăng dần)
// Create an index on the email field (the number 1 means ascending order)
db.users.createIndex({ email: 1 })

// Compound index = index trên NHIỀU field — thứ tự field RẤT quan trọng
// Compound index = an index on MANY fields — field order is VERY important
db.users.createIndex({ country: 1, age: -1 })   // -1 = giảm dần
                                                // -1 means descending order

// Kiểm tra một câu hỏi có DÙNG index không — công cụ vàng để tìm điểm chậm
// Check whether a query really USES an index — the golden tool for finding slow spots
db.users.find({ email: "an@example.com" }).explain("executionStats")
```

> **Compound index — chỉ mục ghép**
>
> Compound index là index đặt trên nhiều field cùng lúc.  
> *A compound index is an index placed on several fields at once.*

> 🧩 **Quy tắc ESR — the ESR rule**
>
> Bạn phải nhớ quy tắc này.  
> *You must remember this rule.*
>
> Bạn làm một compound index.  
> *You build a compound index.*
>
> Bạn xếp các field theo thứ tự **E → S → R**.  
> *You order the fields as **E → S → R**.*
>
> **E** là **E**quality.  
> ***E** stands for **E**quality.*
>
> Đó là field bạn lọc **bằng**.  
> *That is the field you filter with an **exact match**.*
>
> Ví dụ là `country = "VN"`.  
> *An example is `country = "VN"`.*
>
> **S** là **S**ort.  
> ***S** stands for **S**ort.*
>
> Đó là field bạn **sắp xếp**.  
> *That is the field you **sort** on.*
>
> **R** là **R**ange.  
> ***R** stands for **R**ange.*
>
> Đó là field bạn lọc theo **khoảng**.  
> *That is the field you filter by a **range**.*
>
> Ví dụ là `age > 18`.  
> *An example is `age > 18`.*
>
> Bạn xếp sai thứ tự.  
> *You put them in the wrong order.*
>
> **Index thành vô dụng.**  
> ***The index becomes useless.***
>
> Câu hỏi vẫn phải quét toàn bộ.  
> *The query still has to scan everything.*
>
> Đây là lỗi hiệu năng kinh điển.  
> *This is a classic performance mistake.*

Index cũng có **cái giá** của nó.  
*An index also has **its price**.*

Không có gì miễn phí.  
*Nothing is free.*

Mỗi index làm việc **ghi chậm hơn một chút**.  
*Each index makes writes **a little slower**.*

Máy phải cập nhật cả index sau mỗi lần thêm document.  
*The machine must update the index after every document insert.*

Máy cũng cập nhật index sau mỗi lần sửa document.  
*The machine also updates the index after every document change.*

Mỗi index **tốn thêm RAM và đĩa**.  
*Each index **costs extra RAM and disk**.*

Bạn nên index cho những field **hay tìm**.  
*You should index the fields you **search often**.*

Bạn đừng index bừa.  
*Do not create indexes carelessly.*

## 2.4. Aggregation pipeline — "dây chuyền nhà máy" xử lý dữ liệu
*2.4. Aggregation pipeline — the "factory line" for processing data*

`find` là công cụ tìm đơn giản.  
*`find` is the simple search tool.*

MongoDB có một công cụ mạnh hơn nhiều.  
*MongoDB has a far more powerful tool.*

Công cụ đó là **aggregation pipeline** — đường ống tổng hợp.  
*That tool is the **aggregation pipeline**.*

> **aggregation — tổng hợp**
>
> aggregation nghĩa là tổng hợp.  
> *Aggregation means summarizing data.*
>
> Ví dụ là gom nhóm, đếm và tính tổng.  
> *Examples are grouping, counting and summing.*

> **pipeline — đường ống, dây chuyền**
>
> pipeline nghĩa là đường ống.  
> *A pipeline is a pipe.*
>
> pipeline cũng nghĩa là dây chuyền.  
> *A pipeline is also an assembly line.*

**Analogy:** dữ liệu **chảy qua từng trạm** trên một dây chuyền.  
***Analogy:** the data **flows through station after station** on a line.*

Mỗi trạm biến đổi dữ liệu một chút.  
*Each station transforms the data a little.*

Mỗi trạm đẩy dữ liệu sang trạm sau.  
*Each station pushes the data to the next station.*

Mỗi trạm gọi là một **stage** — công đoạn.  
*Each station is called a **stage**.*

```python
# "Đếm số user theo từng quốc gia, chỉ giữ nước >100 user, sắp nhiều → ít, lấy top 10"
# "Count users per country, keep only countries with >100 users, sort high → low, take the top 10"
pipeline = [
    {"$match": {"age": {"$gte": 18}}},              # trạm 1: LỌC (như WHERE trong SQL). $gte = lớn hơn hoặc bằng
                                                    # station 1: FILTER (like WHERE in SQL). $gte means greater than or equal
    {"$group": {"_id": "$country",                   # trạm 2: GOM NHÓM theo country
                                                     # station 2: GROUP by country
                "total": {"$sum": 1}}},               #          và đếm số lượng
                                                      #          and count the items
    {"$match": {"total": {"$gt": 100}}},             # trạm 3: lọc nhóm (>100). $gt = lớn hơn
                                                     # station 3: filter the groups (>100). $gt means greater than
    {"$sort":  {"total": -1}},                        # trạm 4: SẮP giảm dần
                                                      # station 4: SORT descending
    {"$limit": 10}                                    # trạm 5: lấy 10 cái đầu
                                                      # station 5: take the first 10
]
```

Có vài trạm hay gặp.  
*A few stations show up often.*

**`$match`** dùng để lọc.  
***`$match`** is used for filtering.*

**`$group`** dùng để gom nhóm.  
***`$group`** is used for grouping.*

**`$sort`** dùng để sắp xếp.  
***`$sort`** is used for sorting.*

**`$limit`** dùng để giới hạn.  
***`$limit`** is used for limiting.*

**`$lookup`** dùng để **"ghép" hai collection với nhau**.  
***`$lookup`** is used to **"join" two collections together**.*

Phép ghép đó chính là JOIN.  
*That joining operation is exactly a JOIN.*

MongoDB không JOIN mặc định.  
*MongoDB does not join by default.*

Bạn dùng `$lookup` lúc cần ghép.  
*You use `$lookup` when you need a join.*

> 🧩 **Vì sao phải hiểu pipeline — why you must understand the pipeline**
>
> MongoDB có vector search tên **`$vectorSearch`**.  
> *MongoDB has a vector search named **`$vectorSearch`**.*
>
> `$vectorSearch` **chính là một stage của aggregation pipeline**.  
> *`$vectorSearch` **is itself a stage of the aggregation pipeline**.*
>
> Bạn phải nắm pipeline trước.  
> *You must grasp the pipeline first.*
>
> Đây là điều kiện tiên quyết để học vector search ở bài sau.  
> *This is the prerequisite for learning vector search in the next lesson.*

## 2.5. Chuỗi kết nối (connection string) — giải phẫu đoạn code hay thấy
*2.5. The connection string — dissecting a very common piece of code*

App của bạn kết nối tới MongoDB.  
*Your app connects to MongoDB.*

Bạn đưa cho app một **connection string** — chuỗi kết nối.  
*You hand the app a **connection string**.*

Đó là một dòng chứa mọi thông tin cần thiết.  
*It is one line holding every piece of information needed.*

Thông tin này giúp app tìm ra database.  
*This information helps the app locate the database.*

Thông tin này cũng giúp app đăng nhập vào database.  
*This information also helps the app log into the database.*

```
mongodb+srv://<user>:<pass>@<cluster>.mongodb.net/<db>?retryWrites=true&w=majority
└────┬────┘   └────┬────┘    └───────┬────────┘        └─────────────┬────────────┘
   scheme      user:mật khẩu      địa chỉ cluster                  tùy chọn
   scheme      user:password      cluster address                  options
```

**`mongodb+srv://`** là cách viết dùng **DNS seedlist discovery**.  
***`mongodb+srv://`** is the form that uses **DNS seedlist discovery**.*

MongoDB **tự tra DNS**.  
*MongoDB **looks up DNS by itself**.*

DNS là hệ thống phân giải tên miền.  
*DNS is the domain name resolution system.*

DNS biến "google.com" thành địa chỉ máy.  
*DNS turns "google.com" into a machine address.*

MongoDB tra DNS để **tìm ra các máy trong cluster**.  
*MongoDB queries DNS to **discover the machines in the cluster**.*

Bạn khỏi liệt kê từng máy.  
*You avoid listing every machine.*

**cluster** là cụm nhiều máy làm việc cùng nhau.  
*A **cluster** is a group of machines working together.*

**`w=majority`** là một **write concern** — mức bảo đảm khi ghi.  
***`w=majority`** is a **write concern**.*

**Đa số máy** đã nhận lệnh ghi.  
*The **majority of machines** have received the write.*

Lúc đó lệnh ghi mới tính là thành công.  
*Only then does the write count as successful.*

Tầng ADVANCED sẽ nói kỹ hơn.  
*The ADVANCED level will cover this in depth.*

**`retryWrites=true`** bật chế độ **thử lại** lệnh ghi.  
***`retryWrites=true`** turns on write **retries**.*

Mạng gặp trục trặc thoáng qua.  
*The network hits a brief hiccup.*

Hệ thống tự động thử lại.  
*The system retries automatically.*

> **Mẹo code quan trọng — an important coding tip**
>
> Bạn dùng **một** đối tượng kết nối duy nhất.  
> *You use **one** single connection object.*
>
> Đối tượng đó là `MongoClient`.  
> *That object is the `MongoClient`.*
>
> Cả app dùng chung đối tượng này.  
> *The whole app shares this one object.*
>
> Nó tự quản một **connection pool** — bể kết nối.  
> *It manages a **connection pool** by itself.*
>
> Đó là một nhóm kết nối dựng sẵn để tái sử dụng.  
> *That is a set of ready-made connections for reuse.*
>
> Bạn tạo kết nối mới cho mỗi yêu cầu.  
> *You create a new connection for every request.*
>
> **Bể kết nối sẽ cạn.**  
> ***The pool will run dry.***
>
> App chậm dần.  
> *The app slows down.*
>
> App rồi sẽ lỗi.  
> *The app then breaks.*

## 2.6. Thiết kế dữ liệu: NHÉT CHUNG hay ĐỂ RIÊNG 🧩 [quyết định quan trọng nhất]
*2.6. Data design: EMBED TOGETHER or KEEP SEPARATE 🧩 [the most important decision]*

MongoDB không JOIN mặc định.  
*MongoDB does not join by default.*

Vì vậy thiết kế có một câu hỏi lớn nhất.  
*So design has one biggest question.*

Bạn nhét dữ liệu liên quan **thẳng vào trong** document.  
*You put related data **right inside** the document.*

Cách này gọi là **embedding** — nhúng.  
*This approach is called **embedding**.*

Bạn **để** dữ liệu liên quan ra **riêng**.  
*You keep related data **separate**.*

Bạn chỉ lưu "địa chỉ" trỏ tới nó.  
*You store only an "address" pointing to it.*

Cách này gọi là **referencing** — tham chiếu.  
*This approach is called **referencing**.*

Bạn lưu `_id` của document kia.  
*You store the `_id` of the other document.*

| | Embedding — nhúng vào trong / Embedding | Referencing — để riêng, trỏ tới / Referencing |
|---|---|---|
| Cách làm / How it works | Nhét document con hoặc mảng vào document cha / Put a sub-document or array inside the parent document | Chỉ lưu `_id` của document khác / Store only the `_id` of another document |
| Khi đọc / When reading | **1 lần đọc là xong**, cực nhanh / **One read is enough**, extremely fast | Phải `$lookup` hoặc chạy nhiều lần đọc / Needs `$lookup` or several reads |
| Hợp khi nào / When it fits | Quan hệ "chứa", hay đọc chung, số lượng **ít** / A "contains" relation, read together, **small** in number | Quan hệ nhiều-nhiều, dữ liệu **lớn hoặc đổi nhiều** / A many-to-many relation, **large or often changing** data |
| Rủi ro / Risk | Document phình quá 16MB, dữ liệu bị lặp / The document grows past 16MB, data gets duplicated | Thêm truy vấn, tự lo giữ cho khớp nhau / Extra queries, you keep them consistent yourself |

Đây là **câu thần chú để nhớ**.  
*This is the **mantra to remember**.*

*"Dữ liệu nào hay được đọc cùng nhau thì lưu cùng nhau."*  
*"Data that is often read together is stored together."*

Tiếng Anh gọi là **accessed together, stored together**.  
*In English it is **accessed together, stored together**.*

Bạn lưu địa chỉ của một người.  
*You store one person's address.*

Bạn nên **embed** nó.  
*You should **embed** it.*

Địa chỉ luôn được đọc kèm hồ sơ.  
*The address is always read along with the profile.*

Số lượng địa chỉ rất ít.  
*The number of addresses is very small.*

Bạn lưu danh sách 10 triệu đơn hàng của một người.  
*You store a list of 10 million orders for one person.*

Bạn nên **reference**.  
*You should **reference** them.*

Danh sách này quá lớn.  
*This list is far too large.*

Nó sẽ vượt 16MB lúc bị nhét vào.  
*It would pass 16MB once embedded.*

## 2.7. MongoDB Atlas — bản "có người lo hộ" trên mây
*2.7. MongoDB Atlas — the "someone handles it for you" version in the cloud*

**Atlas** là bản **cloud fully-managed** của MongoDB.  
***Atlas** is the **fully-managed cloud** version of MongoDB.*

> **cloud — đám mây**
>
> cloud nghĩa là chạy trên máy chủ của nhà cung cấp qua Internet.  
> *Cloud means running on a provider's servers over the Internet.*
>
> Bạn không tự dựng máy.  
> *You do not set up the machines yourself.*

> **fully-managed — được quản trị trọn gói**
>
> Nhà cung cấp lo hết việc vận hành nặng nhọc.  
> *The provider handles all the heavy operational work.*

Atlas tự lo nhiều việc.  
*Atlas takes care of many jobs by itself.*

Atlas lo sao lưu — backup.  
*Atlas handles backup.*

Atlas lo giám sát.  
*Atlas handles monitoring.*

Atlas lo mở rộng.  
*Atlas handles scaling.*

Atlas lo bảo mật.  
*Atlas handles security.*

Atlas lo **high availability** — tính sẵn sàng cao.  
*Atlas handles **high availability**.*

Hệ thống hiếm khi sập.  
*The system rarely goes down.*

Dữ liệu trải trên nhiều máy.  
*The data is spread across many machines.*

Một máy chết.  
*One machine dies.*

Hệ thống **tự chuyển đổi** sang máy khác.  
*The system **fails over** to another machine.*

Bạn tập trung viết code.  
*You focus on writing code.*

Atlas lo hạ tầng.  
*Atlas takes care of the infrastructure.*

Atlas có **gói miễn phí M0**.  
*Atlas offers a **free M0 tier**.*

Gói này đủ để học.  
*This tier is enough for learning.*

Gói này đủ để làm bài lab vector search.  
*This tier is enough for the vector search lab.*

## 2.8. ⚠️ Ba lỗi kinh điển của người mới
*2.8. ⚠️ Three classic beginner mistakes*

1. **Query không có index.**  
   ***A query with no index.***  
   Nó chạy vèo vèo lúc dev.  
   *It runs blazingly fast during development.*  
   Lúc đó dữ liệu còn ít.  
   *At that point the data is still small.*  
   Nó **sập lúc chạy thật**.  
   *It **collapses in production**.*  
   Lúc đó dữ liệu đã nhiều.  
   *At that point the data is already large.*  
   Cách sửa là luôn dùng `explain()`.  
   *The fix is to always use `explain()`.*  
   Bạn cũng tạo index cho field hay tìm.  
   *You also create indexes for the fields you search often.*
2. **Nhúng mảng không giới hạn.**  
   ***Embedding an unbounded array.***  
   Tên tiếng Anh là **unbounded array**.  
   *The English name is **unbounded array**.*  
   Đó là mảng có thể phình mãi không chặn.  
   *That is an array which can grow forever without a cap.*  
   Ví dụ là nhét *mọi* bình luận vào document bài viết.  
   *An example is pushing *every* comment into the post document.*  
   Document sớm muộn sẽ **vượt 16MB**.  
   *Sooner or later the document **passes 16MB**.*  
   Document sẽ hỏng.  
   *The document then breaks.*  
   Mảng có thể lớn không giới hạn.  
   *The array can grow without any limit.*  
   Cách sửa là dùng **reference**.  
   *The fix is to use a **reference**.*
3. **Tạo kết nối mới mỗi yêu cầu.**  
   ***Creating a new connection for every request.***  
   connection pool sẽ cạn.  
   *The connection pool runs dry.*  
   App chậm dần.  
   *The app slows down.*  
   App rồi báo lỗi.  
   *The app then throws errors.*  
   Cách sửa là dùng một client chung.  
   *The fix is to use one shared client.*  
   Client đó sống suốt vòng đời app.  
   *That client lives for the whole app lifetime.*

## ✅ Tự kiểm tầng INTERMEDIATE
*✅ Self-check for the INTERMEDIATE level*

1. BSON khác JSON ở điểm nào?  
   *How does BSON differ from JSON?*  
   **Giới hạn kích thước** một document là bao nhiêu?  
   *What is the **size limit** of one document?*
2. **Quy tắc ESR** cho compound index nói gì?  
   *What does the **ESR rule** say for a compound index?*  
   Sai thứ tự thì sao?  
   *What happens with the wrong order?*
3. Khi nào nên **embed**?  
   *When should you **embed**?*  
   Khi nào nên **reference**?  
   *When should you **reference**?*  
   Cho một ví dụ mỗi loại.  
   *Give one example of each.*
4. Aggregation pipeline là gì?  
   *What is an aggregation pipeline?*  
   Vì sao nó liên quan tới vector search?  
   *Why is it related to vector search?*

---

# Phần 3 — 🔴 ADVANCED: Bên trong máy chạy ra sao
*Part 3 — 🔴 ADVANCED: how the machine runs inside*

> **Tầng này mở nắp capo — this level opens the hood**
>
> Tầng INTERMEDIATE cho bạn cách *dùng* MongoDB.  
> *The INTERMEDIATE level gave you how to *use* MongoDB.*
>
> Tầng này mở nắp capo.  
> *This level opens the hood.*
>
> Bạn học về **bộ máy lưu trữ**.  
> *You learn about the **storage engine**.*
>
> Bạn học cách **không sập khi một máy chết**.  
> *You learn how to **stay up when one machine dies**.*
>
> Cơ chế đó là replica set.  
> *That mechanism is the replica set.*
>
> Bạn học cách **chia dữ liệu ra nhiều máy** lúc quá tải.  
> *You learn how to **split data across machines** under overload.*
>
> Cơ chế đó là sharding.  
> *That mechanism is sharding.*

## 3.1. WiredTiger — bộ máy lưu trữ bên dưới 🧩
*3.1. WiredTiger — the storage engine underneath 🧩*

Bên dưới, việc đọc và ghi thật ra do một bộ phận tên **WiredTiger** đảm nhận.  
*Underneath, reads and writes are actually handled by a part named **WiredTiger**.*

Nó là **storage engine** mặc định của MongoDB.  
*It is the default **storage engine** of MongoDB.*

storage engine là bộ máy lưu trữ.  
*A storage engine is the storage machinery.*

Đó là phần lõi lo việc đưa dữ liệu xuống đĩa.  
*It is the core part that pushes data down to disk.*

Phần lõi này cũng lấy dữ liệu lên lại.  
*This core part also pulls the data back up.*

Có ba điểm cần nhớ.  
*There are three points to remember.*

**Document-level locking** là khóa ở mức document.  
***Document-level locking** means locking at the document level.*

Hai lệnh ghi vào **hai document khác nhau** trong cùng collection.  
*Two writes go into **two different documents** in the same collection.*

Chúng **không chặn nhau**.  
*They **do not block each other**.*

**Locking** nghĩa là "khóa".  
***Locking** means holding a lock.*

Hệ thống tạm giữ độc quyền một phần dữ liệu.  
*The system takes temporary exclusive hold of a piece of data.*

Cách này tránh cảnh hai người sửa cùng lúc gây loạn.  
*This prevents two people from editing at once and causing chaos.*

Ngày xưa có kiểu khóa cả bảng.  
*In the old days there was table-level locking.*

Một người ghi.  
*One person writes.*

Cả bảng phải chờ.  
*The whole table has to wait.*

WiredTiger chỉ khóa đúng document đang đụng.  
*WiredTiger locks only the document being touched.*

Nhờ vậy hệ thống chạy song song tốt hơn nhiều.  
*Thanks to that the system runs in parallel far better.*

**Compression** nghĩa là nén.  
***Compression** means squeezing data down.*

WiredTiger tự nén dữ liệu.  
*WiredTiger compresses the data automatically.*

WiredTiger cũng tự nén index.  
*WiredTiger also compresses the indexes automatically.*

Cách này tiết kiệm đĩa đáng kể.  
*This saves a significant amount of disk.*

**WiredTiger cache** là bộ nhớ đệm.  
***The WiredTiger cache** is a memory buffer.*

Đó là phần **RAM** giữ dữ liệu hay dùng.  
*It is the slice of **RAM** holding frequently used data.*

**RAM** là bộ nhớ tạm siêu nhanh.  
***RAM** is super fast temporary memory.*

Dữ liệu trong RAM mất lúc cúp điện.  
*Data in RAM is lost when the power goes out.*

**cache** là vùng nhớ nhanh.  
*A **cache** is a fast memory area.*

Nó giữ sẵn thứ hay cần.  
*It keeps the frequently needed things ready.*

Máy khỏi phải đi lấy lại từ đĩa chậm.  
*The machine avoids fetching them again from the slow disk.*

> **working set — phần dữ liệu "nóng"**
>
> Đây là khái niệm quan trọng bậc nhất.  
> *This is the single most important concept here.*
>
> working set là **phần dữ liệu "nóng"**.  
> *The working set is the **"hot" slice of data**.*
>
> Hệ thống đang thực sự đụng tới phần này thường xuyên.  
> *The system truly touches this slice all the time.*
>
> Đó không phải toàn bộ dữ liệu.  
> *It is not the entire dataset.*
>
> **Working set vừa trong RAM.**  
> ***The working set fits in RAM.***
>
> **Hệ thống chạy nhanh.**  
> ***The system runs fast.***
>
> **Working set tràn khỏi RAM.**  
> ***The working set spills out of RAM.***
>
> **Máy phải liên tục đọc đĩa.**  
> ***The machine has to read the disk constantly.***
>
> Việc đọc đĩa rất chậm.  
> *Disk reading is very slow.*
>
> **Độ trễ tăng vọt.**  
> ***Latency shoots up.***
>
> Đây là điểm nghẽn số 1 của MongoDB lúc lớn.  
> *This is MongoDB's number one bottleneck at scale.*
>
> Bạn hãy nhớ câu sau.  
> *Remember the following line.*
>
> *"Kẻ thù không phải dung lượng đĩa, mà là working set có vừa RAM không."*  
> *"The enemy is not disk capacity, it is whether the working set fits in RAM."*

## 3.2. Vì sao index vừa nhanh vừa có giá
*3.2. Why an index is both fast and costly*

Đây là các lợi ích của index B-tree.  
*These are the benefits of a B-tree index.*

**Tìm theo giá trị bằng** gọi là point lookup.  
***Exact value lookup** is called a point lookup.*

Chi phí là **O(log N)**.  
*The cost is **O(log N)**.*

Chi phí đó thay cho O(N).  
*That cost replaces O(N).*

Tốc độ này cực nhanh.  
*This speed is extremely fast.*

Bạn **tìm theo khoảng**, ví dụ `age > 18`.  
*You **search by range**, for example `age > 18`.*

Máy duyệt tuần tự trên "lá" của cây.  
*The machine walks sequentially along the "leaves" of the tree.*

Cách này vẫn hiệu quả.  
*This is still efficient.*

**Covered query** là truy vấn được index "bao trọn".  
*A **covered query** is a query fully "covered" by the index.*

Index đã chứa đủ mọi field câu hỏi cần.  
*The index already holds every field the query needs.*

MongoDB trả kết quả **chỉ từ index**.  
*MongoDB returns the result **from the index alone**.*

MongoDB **khỏi mở document**.  
*MongoDB **never opens the document**.*

Cách này còn nhanh hơn nữa.  
*This is faster still.*

Đây là cái giá nói lại kỹ hơn.  
*Here is the price stated again in more detail.*

Mỗi index làm việc ghi chậm hơn.  
*Each index makes writes slower.*

Mỗi index ăn thêm RAM và đĩa.  
*Each index eats extra RAM and disk.*

Vì vậy index là một cuộc **đánh đổi**.  
*So an index is a **trade-off**.*

Bạn đổi ghi-chậm-hơn lấy đọc-nhanh.  
*You trade slower writes for faster reads.*

Đừng index bừa.  
*Do not create indexes carelessly.*

## 3.3. Replication — không sập khi một máy chết (Replica Set)
*3.3. Replication — staying up when one machine dies (Replica Set)*

Đây là vấn đề.  
*Here is the problem.*

Chỉ có **một** máy giữ dữ liệu.  
*Only **one** machine holds the data.*

Máy đó chết.  
*That machine dies.*

Bạn mất trắng dữ liệu.  
*You lose everything.*

App dừng hẳn.  
*The app stops completely.*

Giải pháp là **replication** — nhân bản.  
*The solution is **replication**.*

Hệ thống giữ nhiều bản sao trên nhiều máy.  
*The system keeps many copies on many machines.*

Một nhóm máy giữ **cùng một dữ liệu**.  
*A group of machines holds **the same data**.*

Nhóm đó gọi là **replica set** — tập nhân bản.  
*That group is called a **replica set**.*

**Analogy: một đội có đội trưởng.**  
***Analogy: a team with a captain.***

**Primary** là máy chính.  
*The **primary** is the main machine.*

Nó cũng là "đội trưởng".  
*It is also the "captain".*

Primary là máy **duy nhất nhận lệnh ghi**.  
*The primary is the **only machine that accepts writes**.*

**Secondary** là các máy phụ.  
*The **secondaries** are the backup machines.*

Chúng **chép lại** dữ liệu từ primary.  
*They **copy** the data from the primary.*

Hệ thống luôn có bản dự phòng.  
*The system always has a spare copy.*

**Oplog** là viết tắt của operations log.  
***Oplog** is short for operations log.*

Nghĩa tiếng Việt là nhật ký thao tác.  
*The Vietnamese meaning is nhật ký thao tác.*

Oplog là danh sách **mọi lệnh ghi** mà primary đã làm.  
*The oplog is the list of **every write** the primary has done.*

Các secondary đọc oplog.  
*The secondaries read the oplog.*

Chúng làm y hệt các lệnh đó.  
*They replay exactly those operations.*

Nhờ vậy chúng bám theo primary.  
*That way they stay in step with the primary.*

Đội trưởng ghi lại mọi việc đã làm vào một cuốn sổ.  
*The captain writes every action into a notebook.*

Các thành viên chép theo.  
*The members copy it down.*

**Election** nghĩa là bầu chọn.  
***Election** means a vote.*

Primary chết.  
*The primary dies.*

Các secondary **phát hiện** điều đó.  
*The secondaries **detect** it.*

Chúng nhận biết qua tín hiệu "còn sống" gửi định kỳ.  
*They notice through a periodic "still alive" signal.*

Tín hiệu đó gọi là **heartbeat** — nhịp tim.  
*That signal is called a **heartbeat**.*

Các secondary **bầu ra primary mới** trong vài giây.  
*The secondaries **elect a new primary** within a few seconds.*

Việc tự thay thế này gọi là **failover** — tự chuyển đổi khi hỏng.  
*This self-replacement is called **failover**.*

Nhờ vậy app **không sập**.  
*Thanks to that the app **does not go down**.*

App chỉ khựng ghi vài giây.  
*The app only stalls on writes for a few seconds.*

Cơ chế bầu dựa trên một thuật toán đồng thuận tên **RAFT**.  
*The election mechanism rests on a consensus algorithm named **RAFT**.*

Bạn chỉ cần biết một điều.  
*You only need to know one thing.*

RAFT là cách để cả nhóm thống nhất chọn ra một trưởng mới một cách an toàn.  
*RAFT is how a group safely agrees on a new leader.*

**Write concern `w`** trả lời câu hỏi "ghi chắc tới đâu?".  
***Write concern `w`** answers the question "how safe is this write?".*

Với **`w:1`**, chỉ **primary** cần xác nhận.  
*With **`w:1`**, only the **primary** must confirm.*

Cách này rất nhanh.  
*This is very fast.*

Primary chết ngay sau đó.  
*The primary dies right afterwards.*

Secondary chưa kịp chép.  
*The secondary has not copied it yet.*

Bạn **mất dữ liệu**.  
*You **lose data**.*

Với **`w:"majority"`**, **đa số máy** phải ghi xong.  
*With **`w:"majority"`**, the **majority of machines** must finish the write.*

Lúc đó lệnh mới tính là thành công.  
*Only then does the command count as successful.*

Cách này bền hơn.  
*This is more durable.*

Đây là **mặc định từ MongoDB 5.0**.  
*This is the **default since MongoDB 5.0**.*

**Read preference** và **read concern** trả lời hai câu hỏi khác.  
***Read preference** and **read concern** answer two other questions.*

Hai câu hỏi là "đọc từ đâu?" và "tin cậy tới đâu?".  
*The two questions are "where do I read from?" and "how much can I trust it?".*

Bạn đọc từ **primary**.  
*You read from the **primary**.*

Dữ liệu luôn mới nhất.  
*The data is always the freshest.*

Bạn đọc từ **secondary**.  
*You read from a **secondary**.*

Cách này giảm tải cho primary.  
*This takes load off the primary.*

Dữ liệu có thể **hơi cũ**.  
*The data can be **slightly stale**.*

Secondary bám theo primary với một độ trễ.  
*A secondary follows the primary with some lag.*

Trạng thái "rồi sẽ khớp nhưng chưa khớp ngay" gọi là **eventual consistency** — nhất quán sau cùng.  
*The "will match later but not right now" state is called **eventual consistency**.*

> 🧩 **CAP theorem — định lý CAP**
>
> MongoDB nghiêng về **CP**.  
> *MongoDB leans toward **CP**.*
>
> CAP theorem nói về hệ nhiều máy.  
> *The CAP theorem talks about multi-machine systems.*
>
> Hệ bị **chia cắt mạng**.  
> *The system suffers a **network partition**.*
>
> Vài máy tạm không nói chuyện được với nhau.  
> *Some machines temporarily cannot talk to each other.*
>
> Bạn **buộc phải chọn** giữa C và A.  
> *You **are forced to choose** between C and A.*
>
> **C** là **Consistency** — luôn khớp và mới nhất.  
> ***C** is **Consistency**.*
>
> **A** là **Availability** — luôn dùng được.  
> ***A** is **Availability**.*
>
> Bạn không thể có cả hai.  
> *You cannot have both.*
>
> **MongoDB chọn C.**  
> ***MongoDB picks C.***
>
> Cụm mất primary.  
> *The cluster loses its primary.*
>
> Cụm **tạm ngừng nhận ghi**.  
> *The cluster **stops accepting writes for a while**.*
>
> Cụm chờ bầu xong primary mới.  
> *The cluster waits for a new primary to be elected.*
>
> MongoDB hy sinh "luôn dùng được".  
> *MongoDB sacrifices "always usable".*
>
> MongoDB giữ "luôn khớp".  
> *MongoDB keeps "always consistent".*
>
> Đối thủ Cassandra chọn ngược lại.  
> *The rival Cassandra chooses the opposite.*
>
> Cassandra ưu tiên A.  
> *Cassandra favors A.*

## 3.4. Sharding — chia dữ liệu ra nhiều máy khi quá tải
*3.4. Sharding — splitting data across machines under overload*

Replica set giải quyết chuyện "không sập".  
*A replica set solves the "do not go down" problem.*

**Mọi lệnh ghi vẫn dồn về một primary.**  
***Every write still piles onto one primary.***

Tới lúc nào đó một máy không gánh nổi lượng ghi.  
*At some point one machine cannot carry the write volume.*

Một máy cũng không gánh nổi dung lượng.  
*One machine also cannot carry the storage volume.*

Lúc đó bạn cần **sharding** — chia mảnh.  
*At that point you need **sharding**.*

Đây là kiểu **scale ngang**.  
*This is **horizontal scaling**.*

Tên tiếng Anh là **horizontal scaling**.  
*The English name is **horizontal scaling**.*

Bạn mở rộng bằng cách **thêm máy**.  
*You scale out by **adding machines**.*

Bạn không phải mua máy khủng hơn.  
*You do not have to buy a bigger machine.*

**Analogy: một thư viện quá đông sách mở nhiều chi nhánh.**  
***Analogy: a library with too many books opens many branches.***

**Có một quầy thông tin chỉ bạn tới đúng chi nhánh.**  
***An information desk points you to the right branch.***

Đây là các thành phần của một cụm sharding.  
*These are the components of a sharded cluster.*

**Shard** nghĩa là mảnh.  
*A **shard** is a piece.*

Mỗi shard giữ **một phần** dữ liệu.  
*Each shard holds **one portion** of the data.*

Bản thân mỗi shard là một replica set.  
*Each shard is itself a replica set.*

Nhờ vậy dữ liệu vẫn an toàn.  
*That keeps the data safe.*

**`mongos`** là router — bộ định tuyến.  
***`mongos`** is the router.*

Nó đóng vai "quầy thông tin".  
*It plays the role of the "information desk".*

App hỏi `mongos`.  
*The app asks `mongos`.*

`mongos` **chỉ tới đúng shard** chứa dữ liệu cần.  
*`mongos` **points to the right shard** holding the needed data.*

**Config server** là máy chủ cấu hình.  
*The **config server** is the configuration server.*

Đó là kho **metadata** — dữ liệu-về-dữ liệu.  
*It is the store of **metadata**.*

Kho này ghi "phần nào nằm ở shard nào".  
*This store records "which portion sits on which shard".*

**Chunk** nghĩa là khối.  
*A **chunk** is a block.*

Dữ liệu được chia thành các **khoảng**.  
*The data is cut into **ranges**.*

Mỗi khoảng gọi là một chunk.  
*Each range is called a chunk.*

Một bộ phận tên **balancer** — bộ cân bằng lo việc này.  
*A part named the **balancer** handles this job.*

balancer tự **san chunk cho đều** giữa các shard.  
*The balancer automatically **spreads chunks evenly** across the shards.*

Hệ thống chia dữ liệu dựa trên **shard key** — chìa khóa chia mảnh.  
*The system splits data based on the **shard key**.*

Đó là field quyết định mỗi document về shard nào.  
*That is the field deciding which shard each document goes to.*

Có hai kiểu chia.  
*There are two styles of splitting.*

**Ranged sharding** là chia theo khoảng giá trị.  
***Ranged sharding** splits by value ranges.*

Kiểu này tốt cho tìm-theo-khoảng.  
*This style is good for range searches.*

Chìa khóa cứ tăng dần.  
*The key keeps increasing.*

Kiểu này **dễ tạo hot shard**.  
*This style **easily creates a hot shard**.*

**Hashed sharding** là chia theo **băm**.  
***Hashed sharding** splits by **hashing**.*

Hệ thống biến chìa khóa thành số ngẫu-nhiên-đều.  
*The system turns the key into an evenly random number.*

Sau đó hệ thống chia theo số đó.  
*The system then splits by that number.*

Cách này phân tán **rất đều**.  
*This spreads the data **very evenly**.*

Cách này tránh được hot shard.  
*This avoids a hot shard.*

Tìm-theo-khoảng thì phải hỏi mọi shard.  
*A range search then has to ask every shard.*

> **hot shard — mảnh "nóng"**
>
> Một shard bị dồn quá nhiều truy cập và ghi.  
> *One shard receives far too many reads and writes.*
>
> Các shard khác thì rảnh.  
> *The other shards sit idle.*
>
> Shard đó nghẽn.  
> *That shard chokes.*
>
> Cả cụm chậm theo.  
> *The whole cluster slows down with it.*
>
> Bạn chọn shard key kém.  
> *You picked a poor shard key.*
>
> Đây là hậu quả kinh điển.  
> *This is the classic consequence.*

MongoDB 8.0 phân phối dữ liệu qua shard **nhanh hơn tới ~50 lần** so với trước.  
*MongoDB 8.0 distributes data across shards **up to ~50 times faster** than before.*

MongoDB 8.0 cho phép **reshard** — đổi shard key.  
*MongoDB 8.0 allows a **reshard**.*

Bạn **không phải tắt hệ thống**.  
*You **do not have to shut the system down**.*

Thao tác reshard vẫn tốn kém.  
*The reshard operation is still expensive.*

Bạn nên chọn đúng shard key ngay từ đầu.  
*You should pick the right shard key from the start.*

## 3.5. Đọc `explain` — kỹ năng phân biệt trình độ
*3.5. Reading `explain` — the skill that separates levels*

Công cụ `explain()` cho bạn biết MongoDB **thực sự làm gì**.  
*The `explain()` tool tells you **what MongoDB really does**.*

Bạn thấy **`COLLSCAN`**.  
*You see **`COLLSCAN`**.*

Đó là collection scan.  
*That is a collection scan.*

MongoDB đang **quét toàn bộ**.  
*MongoDB is **scanning everything**.*

Đây là dấu hiệu **xấu**.  
*This is a **bad** sign.*

Hệ thống đang thiếu index.  
*The system is missing an index.*

Bạn thấy **`IXSCAN`**.  
*You see **`IXSCAN`**.*

Đó là index scan.  
*That is an index scan.*

MongoDB đang **dùng index**.  
*MongoDB is **using an index**.*

Đây là dấu hiệu **tốt**.  
*This is a **good** sign.*

**`totalDocsExamined`** là số document phải xem.  
***`totalDocsExamined`** is the number of documents examined.*

**`nReturned`** là số document trả về.  
***`nReturned`** is the number of documents returned.*

`totalDocsExamined` lớn hơn nhiều `nReturned`.  
*`totalDocsExamined` is much larger than `nReturned`.*

Index chưa lọc tốt.  
*The index is not filtering well.*

Bạn cần chỉnh lại index.  
*You need to adjust the index.*

```python
stats = db.users.find({"email": "an@example.com"}).explain("executionStats")
print(stats["queryPlanner"]["winningPlan"]["stage"])   # muốn thấy 'IXSCAN'
                                                       # you want to see 'IXSCAN'
```

## 3.6. ⚠️ Các tình huống hỏng thường gặp (edge case)
*3.6. ⚠️ Common failure situations (edge cases)*

**Hot shard và jumbo chunk.**  
***Hot shard and jumbo chunk.***

shard key kém, ví dụ dùng thời gian tăng đơn điệu.  
*A poor shard key, for example a monotonically increasing timestamp.*

Mọi lệnh ghi mới dồn vào một shard.  
*Every new write piles onto a single shard.*

**Rollback trên replica set.**  
***Rollback on a replica set.***

Primary cũ chết trước lúc secondary chép kịp.  
*The old primary dies before the secondary can copy.*

Primary cũ quay lại.  
*The old primary comes back.*

Các lệnh ghi chưa được đa số nhận sẽ bị **hủy ngược**.  
*Writes not acknowledged by the majority get **rolled back**.*

Việc hủy ngược đó gọi là **rollback**.  
*That undoing is called a **rollback**.*

Bạn dùng `w:"majority"`.  
*You use `w:"majority"`.*

Cách này tránh mất dữ liệu ngầm.  
*This avoids silent data loss.*

**Document 16MB và mảng vô hạn.**  
***The 16MB document and the infinite array.***

Document phình quá cỡ.  
*The document swells past the limit.*

Lệnh ghi **bất ngờ báo lỗi**.  
*Writes **fail unexpectedly**.*

Lệnh đọc cũng bất ngờ báo lỗi.  
*Reads also fail unexpectedly.*

**Working set tràn RAM.**  
***The working set overflows RAM.***

Máy đọc đĩa liên tục.  
*The machine reads the disk nonstop.*

Độ trễ tăng vọt.  
*Latency shoots up.*

Hiện tượng này gọi là **thrashing** — quần quật đảo dữ liệu.  
*This phenomenon is called **thrashing**.*

## ✅ Tự kiểm tầng ADVANCED
*✅ Self-check for the ADVANCED level*

1. **Working set** là gì?  
   *What is the **working set**?*  
   Vì sao "working set có vừa RAM không" là câu hỏi quan trọng nhất về hiệu năng?  
   *Why is "does the working set fit in RAM" the top performance question?*
2. Trong replica set, **primary / secondary / oplog / election** mỗi cái làm gì?  
   *In a replica set, what does each of **primary / secondary / oplog / election** do?*  
   Khi primary chết thì chuyện gì xảy ra?  
   *What happens when the primary dies?*
3. MongoDB nghiêng **C hay A** trong CAP?  
   *Does MongoDB lean toward **C or A** in CAP?*  
   Điều đó nghĩa là gì với người dùng lúc mất primary?  
   *What does that mean for users when the primary is lost?*
4. Sharding để làm gì?  
   *What is sharding for?*  
   **Shard key** ảnh hưởng thế nào tới hot shard?  
   *How does the **shard key** affect a hot shard?*

---

# Phần 4 — 🟣 STAFF: Tư duy ra quyết định & thiết kế hệ thống
*Part 4 — 🟣 STAFF: decision thinking and system design*

> **Tầng này khác gì — what makes this level different**
>
> Ba tầng trước cho bạn "nó chạy thế nào".  
> *The three earlier levels gave you "how it runs".*
>
> Tầng này nói về **thiết kế ở quy mô lớn**.  
> *This level is about **design at large scale**.*
>
> Tầng này trả lời "**chọn cái gì và vì sao**".  
> *This level answers "**what to choose and why**".*
>
> Tầng này so MongoDB với đối thủ.  
> *This level compares MongoDB against its rivals.*
>
> Đây là chỗ phân biệt hai loại người.  
> *This is where two kinds of people part ways.*
>
> Loại thứ nhất *biết* MongoDB.  
> *The first kind *knows* MongoDB.*
>
> Loại thứ hai *ra quyết định* được về MongoDB.  
> *The second kind can *make decisions* about MongoDB.*

## 4.1. Thiết kế ở quy mô tỷ document
*4.1. Designing at the scale of billions of documents*

Đây là bài toán.  
*Here is the problem.*

Hệ thống có 5 tỷ document.  
*The system holds 5 billion documents.*

Hệ thống nhận 500.000 lệnh ghi mỗi giây.  
*The system takes 500,000 writes per second.*

Người dùng đọc từ khắp thế giới.  
*Users read from all over the world.*

Đây là tư duy staff theo thứ tự ưu tiên.  
*Here is the staff-level thinking in priority order.*

1. **Working set trước, dung lượng sau.**  
   ***Working set first, capacity second.***  
   Câu hỏi đầu tiên **không** phải "tổng dữ liệu bao nhiêu TB".  
   *The first question is **not** "how many TB of data in total".*  
   Câu hỏi đầu tiên là **"phần dữ liệu nóng có vừa RAM không?"**.  
   *The first question is **"does the hot data fit in RAM?"**.*  
   Working set không vừa RAM.  
   *The working set does not fit in RAM.*  
   Mọi câu hỏi đập vào đĩa.  
   *Every query slams into the disk.*  
   Hệ thống chết.  
   *The system dies.*  
   Đây là nút thắt #1.  
   *This is bottleneck #1.*
2. **Shard để scale ghi.**  
   ***Shard in order to scale writes.***  
   Một replica set chỉ có **một primary**.  
   *A replica set has only **one primary**.*  
   Sức ghi bị chặn ở một máy.  
   *Write capacity is capped at one machine.*  
   Bạn muốn 500k lệnh ghi mỗi giây.  
   *You want 500k writes per second.*  
   Bạn **phải sharding**.  
   *You **must shard**.*  
   Sharding phân tán lệnh ghi qua nhiều primary.  
   *Sharding spreads the writes across many primaries.*
3. **Cỡ index.**  
   ***Index size.***  
   Index cũng phải vừa RAM.  
   *The indexes must fit in RAM too.*  
   Lúc đó index mới nhanh.  
   *Only then are the indexes fast.*  
   Index quá nhiều hoặc quá to.  
   *Too many or too large indexes.*  
   Index sẽ **giành RAM** với dữ liệu.  
   *The indexes then **fight the data for RAM**.*

## 4.2. Quyết định sống còn: chọn Shard Key 🧩
*4.2. The life-or-death decision: choosing the shard key 🧩*

Đây là quyết định **khó đảo ngược nhất**.  
*This is the **hardest decision to reverse**.*

Đây cũng là câu **hay được hỏi ở phỏng vấn staff**.  
*It is also a **frequent question in staff interviews**.*

Một shard key tốt cần ba tính chất.  
*A good shard key needs three properties.*

**High cardinality** là tính chất thứ nhất.  
***High cardinality** is the first property.*

**cardinality** là số lượng giá trị khác nhau.  
***Cardinality** is the number of distinct values.*

**high** nghĩa là cao.  
***High** means a large count.*

Shard key cần nhiều giá trị khác nhau.  
*A shard key needs many distinct values.*

Nhờ vậy dữ liệu chia được nhỏ.  
*That lets the data be split finely.*

Bạn lấy "giới tính" làm shard key.  
*You take "gender" as the shard key.*

Trường này chỉ có 2 giá trị.  
*This field has only 2 values.*

Lựa chọn đó **tệ**.  
*That choice is **bad**.*

Dữ liệu không chia nhỏ được.  
*The data cannot be split finely.*

**Even distribution** là tính chất thứ hai.  
***Even distribution** is the second property.*

Nghĩa tiếng Việt là phân tán đều.  
*The Vietnamese meaning is phân tán đều.*

Dữ liệu không dồn cục vào một shard.  
*The data does not clump onto one shard.*

Cách này tránh hot shard.  
*This avoids a hot shard.*

**Query isolation** là tính chất thứ ba.  
***Query isolation** is the third property.*

Nghĩa tiếng Việt là cô lập truy vấn.  
*The Vietnamese meaning is cô lập truy vấn.*

Các câu hỏi phổ biến chỉ chạm **một shard**.  
*Common queries touch only **one shard**.*

Chúng cũng có thể chạm **ít shard**.  
*They may also touch **a few shards**.*

Chúng không phải hỏi **tất cả** shard.  
*They do not have to ask **every** shard.*

Việc hỏi tất cả gọi là **fan-out**.  
*Asking every shard is called a **fan-out**.*

Cách đó rất tốn.  
*That is very expensive.*

Đây là ví dụ kinh điển.  
*Here is the classic example.*

Bạn dùng `timestamp` làm shard key.  
*You use `timestamp` as the shard key.*

Mọi document mới dồn vào **shard cuối cùng**.  
*Every new document piles onto the **last shard**.*

Đó chính là hot shard.  
*That is exactly a hot shard.*

Cách sửa thứ nhất là dùng **hashed `_id`**.  
*The first fix is to use a **hashed `_id`**.*

Cách này phân tán đều.  
*This distributes evenly.*

Cách sửa thứ hai là dùng **compound key** như `{ tenant_id, timestamp }`.  
*The second fix is a **compound key** such as `{ tenant_id, timestamp }`.*

Cách này cô lập theo từng khách hàng.  
*This isolates queries per customer.*

MongoDB 8.0 cho reshard không downtime.  
*MongoDB 8.0 allows resharding with no downtime.*

Thao tác đó vẫn tốn.  
*That operation is still costly.*

**Chọn đúng từ đầu vẫn rẻ hơn nhiều.**  
***Choosing right from the start is still far cheaper.***

## 4.3. Khi nào NÊN / KHÔNG NÊN dùng MongoDB
*4.3. When you SHOULD and SHOULD NOT use MongoDB*

**Bạn NÊN dùng MongoDB trong các trường hợp sau.**  
***You SHOULD use MongoDB in the following cases.***

Schema của bạn **linh hoạt**.  
*Your schema is **flexible**.*

Schema **đổi nhanh**.  
*The schema **changes fast**.*

Dữ liệu **tự nhiên có dạng document**.  
*The data is **naturally document-shaped**.*

Ví dụ là catalog sản phẩm, hồ sơ người dùng, hệ quản trị nội dung và sự kiện.  
*Examples are product catalogs, user profiles, content management systems and events.*

Bạn cần **scale ngang** dễ dàng.  
*You need easy **horizontal scaling**.*

Bạn muốn để **vector search** nằm chung chỗ với dữ liệu vận hành.  
*You want **vector search** to sit next to your operational data.*

Bạn khỏi phải dựng một database vector riêng.  
*You then avoid standing up a separate vector database.*

**Bạn KHÔNG NÊN dùng MongoDB trong các trường hợp sau.**  
***You SHOULD NOT use MongoDB in the following cases.***

Hãy cân nhắc thứ khác.  
*Consider something else instead.*

Bạn có **giao dịch phức tạp nhiều bảng**.  
*You have **complex multi-table transactions**.*

Bạn cần **toàn vẹn cực mạnh**.  
*You need **very strong integrity**.*

Ví dụ là ngân hàng và kế toán.  
*Examples are banking and accounting.*

**PostgreSQL** hợp hơn.  
***PostgreSQL** fits better.*

PostgreSQL là một relational database.  
*PostgreSQL is a relational database.*

MongoDB cũng làm được **transaction**.  
*MongoDB can also do **transactions**.*

Đó không phải thế mạnh của MongoDB.  
*That is not MongoDB's strength.*

Transaction **tốn hiệu năng**.  
*Transactions **cost performance**.*

Transaction là một nhóm thao tác "được ăn cả, ngã về không".  
*A transaction is an all-or-nothing group of operations.*

Chỉ có hai kết cục.  
*There are only two outcomes.*

Cả nhóm thao tác thành công hết.  
*The whole group succeeds.*

Cả nhóm thao tác bị hủy hết.  
*The whole group is cancelled.*

**ACID** là bộ bốn bảo đảm mạnh của giao dịch.  
***ACID** is the set of four strong transaction guarantees.*

Bốn chữ là Atomicity, Consistency, Isolation và Durability.  
*The four words are Atomicity, Consistency, Isolation and Durability.*

Nghĩa tiếng Việt là nguyên tử, nhất quán, cô lập và bền.  
*The Vietnamese meanings are nguyên tử, nhất quán, cô lập and bền.*

Bạn có lượng **ghi cực lớn**.  
*You have an **enormous write volume**.*

Bạn cần **luôn-ghi-được** kể cả lúc mạng chia cắt.  
*You need writes to **always succeed**, even during a network split.*

Nhiều vùng cùng ghi một lúc.  
*Many regions write at the same time.*

**Cassandra** hợp hơn.  
***Cassandra** fits better.*

Cassandra **không có ông chủ**.  
*Cassandra is **masterless**.*

Cassandra ghi được cả lúc mạng phân mảnh.  
*Cassandra still writes during a network partition.*

Cassandra chọn A trong CAP.  
*Cassandra picks A in CAP.*

Bạn cần **phân tích kiểu SQL phức tạp**.  
*You need **complex SQL-style analytics**.*

Bạn cần **JOIN nhiều bảng**.  
*You need to **JOIN many tables**.*

Kho dữ liệu phân tích hợp hơn.  
*An analytical data store fits better.*

Tên tiếng Anh là **data warehouse**.  
*The English name is **data warehouse**.*

Ví dụ là Snowflake và BigQuery.  
*Examples are Snowflake and BigQuery.*

**Đây là bảng so 3 database để ôn phỏng vấn.**  
***Here is the 3-database comparison table for interview review.***

| Tiêu chí / Criterion | MongoDB | PostgreSQL | Cassandra |
|---|---|---|---|
| Mô hình dữ liệu / Data model | Document / Document | Quan hệ, dạng bảng / Relational, table-based | Wide-column, bảng rộng / Wide-column |
| Schema / Schema | Linh hoạt / Flexible | Cứng, chặt chẽ / Rigid and strict | Bán linh hoạt / Semi-flexible |
| Nhất quán theo CAP / Consistency in CAP | **CP**, mặc định mạnh / **CP**, strong by default | Mạnh, theo ACID / Strong, via ACID | **AP**, eventual, chỉnh được / **AP**, eventual, tunable |
| Scale ghi / Write scaling | **Sharding** / **Sharding** | Chủ yếu scale dọc / Mostly vertical scaling | **Xuất sắc**, không có ông chủ / **Excellent**, masterless |
| Ghép bảng, JOIN / Joining tables, JOIN | `$lookup`, hạn chế / `$lookup`, limited | **Xuất sắc** / **Excellent** | Không khuyến khích / Not encouraged |
| Hợp khi / Best fit | Document, đổi nhanh / Documents, fast change | Giao dịch, toàn vẹn / Transactions, integrity | Ghi lớn, luôn-bật đa vùng / Heavy writes, always-on multi-region |

> **scale dọc — vertical scaling**
>
> scale dọc là mở rộng bằng cách **mua một máy mạnh hơn**.  
> *Vertical scaling means growing by **buying a stronger machine**.*
>
> Bạn thêm CPU và RAM cho chính máy đó.  
> *You add CPU and RAM to that same machine.*
>
> Cách này đối lập với scale ngang.  
> *This is the opposite of horizontal scaling.*
>
> scale ngang là thêm nhiều máy.  
> *Horizontal scaling means adding more machines.*
>
> Scale dọc có **trần cứng**.  
> *Vertical scaling has a **hard ceiling**.*
>
> Không có máy nào to vô hạn.  
> *No machine is infinitely large.*

## 4.4. Chi phí, độ trễ, độ tin cậy, giám sát
*4.4. Cost, latency, reliability, monitoring*

**Chi phí** chủ yếu do **RAM**.  
***Cost** is driven mainly by **RAM**.*

RAM giữ working set.  
*RAM holds the working set.*

RAM cũng giữ index.  
*RAM also holds the indexes.*

Dung lượng cũng tốn tiền.  
*Storage capacity also costs money.*

Đây là các mẹo tiết kiệm.  
*Here are the saving tips.*

Bạn bật nén.  
*You turn on compression.*

Bạn dùng **TTL index**.  
*You use a **TTL index**.*

TTL là viết tắt của **Time-To-Live**.  
*TTL stands for **Time-To-Live**.*

Index này tự **xóa dữ liệu quá hạn** sau một khoảng thời gian.  
*This index **deletes expired data** automatically after a set period.*

Cách này dọn dữ liệu cũ.  
*This cleans out old data.*

Bạn đẩy dữ liệu ít dùng sang lưu trữ rẻ.  
*You push rarely used data to cheap storage.*

Kho rẻ đó gọi là **cold storage**.  
*That cheap store is called **cold storage**.*

**Độ trễ** trong tiếng Anh là **latency**.  
***Độ trễ** in English is **latency**.*

Đọc từ index nằm trong RAM tốn dưới 1 mili-giây.  
*A read from an in-RAM index costs under 1 millisecond.*

Đọc phải đập vào đĩa tốn chục mili-giây.  
*A read that hits the disk costs tens of milliseconds.*

Một con số thật sự giết trải nghiệm người dùng.  
*One number truly kills the user experience.*

Con số đó là **p99 latency**.  
*That number is the **p99 latency**.*

**99% yêu cầu nhanh hơn con số này.**  
***99% of requests are faster than this number.***

Bạn nhìn vào nhóm **chậm nhất**.  
*You look at the **slowest** group.*

Bạn không nhìn số trung bình.  
*You do not look at the average.*

Đây là **các kiểu hỏng**.  
*Here are the **failure modes**.*

Primary chết.  
*The primary dies.*

Cụm mất vài giây để bầu lại.  
*The cluster spends a few seconds on a re-election.*

Lệnh ghi khựng trong lúc đó.  
*Writes stall during that window.*

Working set tràn RAM.  
*The working set overflows RAM.*

Hệ thống chậm quần quật.  
*The system grinds slowly.*

Hot shard xuất hiện.  
*A hot shard appears.*

Hệ thống nghẽn cục bộ.  
*The system chokes in one spot.*

Mảng phình vô hạn.  
*An array grows without bound.*

Document bị lỗi.  
*The document breaks.*

Đây là **các thứ phải giám sát**.  
*Here are the **things to monitor**.*

**replication lag** là độ trễ của secondary so với primary.  
***Replication lag** is how far a secondary trails the primary.*

**cache hit ratio** là tỉ lệ trúng cache của WiredTiger.  
*The **cache hit ratio** is WiredTiger's cache success rate.*

Bạn theo dõi p95 và p99.  
*You track p95 and p99.*

Bạn theo dõi số kết nối.  
*You track the connection count.*

Bạn theo dõi tỉ lệ `COLLSCAN`.  
*You track the `COLLSCAN` rate.*

Bạn theo dõi độ phân bố chunk giữa các shard.  
*You track chunk distribution across the shards.*

Bạn theo dõi **oplog window**.  
*You track the **oplog window**.*

Nhật ký oplog phải đủ dài.  
*The oplog must stay long enough.*

Secondary mới kịp bám theo.  
*Only then can a secondary keep up.*

## 4.5. Ảnh hưởng tới tổ chức
*4.5. Impact on the organization*

**Bạn nói chuyện với người không rành kỹ thuật.**  
***You talk to a non-technical person.***

*"MongoDB như một tủ hồ sơ thông minh."*  
*"MongoDB is like a smart filing cabinet."*

*"Nó không bắt mọi hồ sơ cùng một mẫu."*  
*"It does not force every record into one form."*

*"Sản phẩm đổi yêu cầu."*  
*"The product changes its requirements."*

*"Team thêm thông tin mới trong ngày."*  
*"The team adds new information within a day."*

*"Team không mất cả tuần để đổi cấu trúc database."*  
*"The team does not spend a whole week changing the database structure."*

Bạn nhấn vào **tốc độ ra tính năng**.  
*You emphasize **feature delivery speed**.*

Bạn nhấn vào khả năng **chịu tải lúc người dùng tăng**.  
*You emphasize **handling load as users grow**.*

Bạn đừng nói "BSON, oplog".  
*Do not say "BSON, oplog".*

**Schema linh hoạt là con dao hai lưỡi.**  
***A flexible schema is a double-edged sword.***

Bạn ship nhanh ở giai đoạn đầu.  
*You ship fast in the early stage.*

Bạn thiếu kỷ luật.  
*You lack discipline.*

Bạn sẽ có **nợ kỹ thuật**.  
*You will pile up **technical debt**.*

Mỗi document một kiểu.  
*Every document takes its own shape.*

Code xử lý sẽ loạn.  
*The handling code turns into a mess.*

Staff phải áp **schema validation**.  
*A staff engineer must enforce **schema validation**.*

Đó là một số quy tắc bắt buộc cho document.  
*That is a set of required rules for documents.*

Staff cũng áp quy ước **ngay từ đầu**.  
*A staff engineer also sets conventions **from day one**.*

## 4.6. 📐 Câu hỏi thiết kế hệ thống mẫu + khung trả lời staff
*4.6. 📐 A sample system design question and a staff answer framework*

> **Đề — the prompt**
>
> *"Hãy thiết kế backend cho một bảng tin — feed mạng xã hội."*  
> *"Design the backend for a social network feed."*
>
> *"Hệ thống phục vụ 50 triệu người dùng."*  
> *"The system serves 50 million users."*
>
> *"Bạn dùng MongoDB."*  
> *"You use MongoDB."*

Bạn trả lời theo 5 nhịp.  
*You answer in 5 beats.*

1. **Hỏi lại cho rõ — clarify.**  
   ***Clarify first.***  
   Hệ thống đọc nhiều hay ghi nhiều?  
   *Is the system read-heavy or write-heavy?*  
   Feed cần **thời gian thực** không?  
   *Does the feed need to be **real-time**?*  
   Feed chấp nhận trễ nhẹ không?  
   *Can the feed tolerate slight lag?*  
   Hệ thống có cần vector search không?  
   *Does the system need vector search?*  
   Vector search dùng để gợi ý nội dung.  
   *Vector search is used for content recommendations.*
2. **Thiết kế dữ liệu.**  
   ***Data design.***  
   Bạn dùng collection `posts`.  
   *You use a `posts` collection.*  
   Bạn nhúng sẵn thông tin tác giả vào `posts`.  
   *You embed the author information inside `posts`.*  
   App khỏi phải JOIN mỗi lần đọc feed.  
   *The app then avoids a JOIN on every feed read.*  
   Bạn dùng collection `users`.  
   *You use a `users` collection.*  
   Bạn dùng collection `follows`.  
   *You use a `follows` collection.*  
   Bạn áp nguyên tắc "accessed together, stored together".  
   *You apply the "accessed together, stored together" principle.*  
   Bình luận thì dùng **reference**.  
   *Comments use a **reference**.*  
   Số lượng bình luận là vô hạn.  
   *The number of comments is unbounded.*
3. **Index.**  
   ***Indexes.***  
   Bạn làm compound index theo **ESR**.  
   *You build a compound index following **ESR**.*  
   Ví dụ là `{ author_id: 1, created_at: -1 }`.  
   *An example is `{ author_id: 1, created_at: -1 }`.*  
   Index này phục vụ feed theo tác giả.  
   *This index serves the feed by author.*  
   Index này cũng phục vụ feed theo thời gian.  
   *This index also serves the feed by time.*
4. **Scale.**  
   ***Scaling.***  
   Bạn shard `posts` theo **hashed `_id`**.  
   *You shard `posts` on a **hashed `_id`**.*  
   Cách này tránh hot shard.  
   *This avoids a hot shard.*  
   Bạn cũng có thể shard theo `{ author_id, created_at }`.  
   *You could also shard on `{ author_id, created_at }`.*  
   Bạn hãy cảnh giác với tác giả nổi tiếng.  
   *Stay wary of a famous author.*  
   Tác giả nổi tiếng gây hot shard.  
   *A famous author creates a hot shard.*  
   Bạn dùng replica set cho HA.  
   *You use a replica set for HA.*  
   Bạn đọc feed từ **secondary**.  
   *You read the feed from a **secondary**.*  
   Cách này giảm tải.  
   *This lowers the load.*  
   Bạn chấp nhận trễ nhẹ.  
   *You accept slight lag.*
5. **Đánh đổi và vector search.**  
   ***Trade-offs and vector search.***  
   Bạn muốn gợi ý "bài tương tự".  
   *You want to recommend "similar posts".*  
   Bạn **nhúng embedding** ngay vào document `posts`.  
   *You **embed the embedding** right inside the `posts` document.*  
   Bạn dùng `$vectorSearch`.  
   *You use `$vectorSearch`.*  
   Bạn **khỏi cần database vector riêng**.  
   *You **need no separate vector database**.*  
   Bạn tránh phải đồng bộ hai nguồn.  
   *You avoid syncing two sources.*  
   Bạn nói rõ trade-off — sự đánh đổi.  
   *You state the trade-off clearly.*  
   *"Tôi đọc feed từ secondary để scale đọc."*  
   *"I read the feed from a secondary to scale reads."*  
   *"Tôi chấp nhận trễ vài trăm mili-giây."*  
   *"I accept a few hundred milliseconds of lag."*  
   *"Feed không cần khớp tuyệt đối."*  
   *"The feed does not need perfect consistency."*  
   *"Người dùng vừa đăng bài."*  
   *"The user has just posted."*  
   *"Tôi đọc từ primary ngay sau đó."*  
   *"I read from the primary right after that."*  
   *"Người dùng thấy bài mình vừa đăng."*  
   *"The user sees the post they just made."*

> **embedding — dãy số biểu diễn nội dung, trong vector search**
>
> embedding biến một nội dung thành một **dãy số**.  
> *An embedding turns a piece of content into a **list of numbers**.*
>
> Nội dung đó là chữ.  
> *That content can be text.*
>
> Nội dung đó cũng có thể là ảnh.  
> *That content can also be an image.*
>
> Hai nội dung **giống nhau về ý nghĩa**.  
> *Two pieces of content are **alike in meaning**.*
>
> Hai dãy số của chúng **gần nhau**.  
> *Their two number lists are **close together**.*
>
> Nhờ vậy "tìm bài tương tự" thành "tìm dãy số gần nhất".  
> *So "find similar posts" becomes "find the nearest number list".*
>
> `$vectorSearch` làm đúng việc đó.  
> *`$vectorSearch` does exactly that job.*
>
> `$vectorSearch` là một **stage** của aggregation pipeline.  
> *`$vectorSearch` is a **stage** of the aggregation pipeline.*
>
> Vì vậy ta cần hiểu pipeline ở tầng INTERMEDIATE.  
> *That is why we needed the pipeline at the INTERMEDIATE level.*

Đây là **điểm ăn tiền**.  
*Here is the **point that wins you marks**.*

Bạn gắn mọi lựa chọn với **con số**.  
*You tie every choice to a **number**.*

Bạn gắn mọi lựa chọn với **đánh đổi có chủ đích**.  
*You tie every choice to a **deliberate trade-off**.*

Bạn biết nối MongoDB lõi sang vector search.  
*You know how to link core MongoDB to vector search.*

Đó là đúng mạch khóa học.  
*That follows the thread of this course.*

## ✅ Tự kiểm tầng STAFF
*✅ Self-check for the STAFF level*

1. Ở quy mô lớn, câu hỏi hiệu năng **đầu tiên** phải hỏi là gì?  
   *At large scale, what is the **first** performance question to ask?*  
   Vì sao câu đó không phải "tổng bao nhiêu TB"?  
   *Why is it not "how many TB in total"?*
2. Ba tính chất của một **shard key** tốt là gì?  
   *What are the three properties of a good **shard key**?*  
   Cho một ví dụ shard key **tệ** và cách sửa.  
   *Give one example of a **bad** shard key and its fix.*
3. MongoDB chọn **CP**.  
   *MongoDB picks **CP**.*  
   Cassandra chọn **AP**.  
   *Cassandra picks **AP**.*  
   Bạn cần "luôn ghi được kể cả mất mạng cục bộ".  
   *You need "writes always work, even during a local network loss".*  
   Khác biệt này ảnh hưởng thế nào tới lựa chọn?  
   *How does this difference affect your choice?*
4. Bạn thiết kế một feed đọc-nhiều.  
   *You design a read-heavy feed.*  
   Nêu một câu **trade-off** bạn sẽ nói trong phỏng vấn.  
   *State one **trade-off** sentence you would say in the interview.*

---

# Phần 5 — 🎯 ĐỌC ĐÁP ÁN & CHỐT ĐỂ ĐI PHỎNG VẤN
*Part 5 — 🎯 Reading the answers and locking them in for interviews*

## 5.1. Những điểm đáp án tầm Staff PHẢI khớp (checklist)
*5.1. The points a Staff-level answer MUST hit (checklist)*

1. MongoDB lưu **document giống JSON**.  
   *MongoDB stores **JSON-like documents**.*  
   Document rất **linh hoạt**.  
   *The documents are very **flexible**.*  
   MongoDB không có schema cứng.  
   *MongoDB has no rigid schema.*  
   MongoDB hợp với dữ liệu đổi nhanh.  
   *MongoDB fits fast-changing data.*  
   MongoDB cũng hợp với dữ liệu không đều.  
   *MongoDB also fits irregular data.*
2. Đây là ánh xạ từ SQL.  
   *Here is the mapping from SQL.*  
   **table → collection, row → document, column → field, primary key → `_id`**.  
   ***table → collection, row → document, column → field, primary key → `_id`**.*
3. MongoDB thực chất lưu **BSON**.  
   *MongoDB actually stores **BSON**.*  
   Một document tối đa **16MB**.  
   *One document is capped at **16MB**.*
4. Không có index nghĩa là **collection scan O(N)**.  
   *No index means a **collection scan at O(N)**.*  
   Có index B-tree nghĩa là **O(log N)**.  
   *A B-tree index means **O(log N)**.*  
   Bạn luôn dùng `explain()`.  
   *You always use `explain()`.*
5. Compound index sắp theo **ESR**.  
   *A compound index is ordered by **ESR**.*  
   Sai thứ tự làm index vô dụng.  
   *The wrong order makes the index useless.*
6. **Aggregation pipeline** là công cụ mạnh nhất.  
   *The **aggregation pipeline** is the most powerful tool.*  
   `$vectorSearch` là một stage của nó.  
   *`$vectorSearch` is one of its stages.*
7. Thiết kế dữ liệu là chọn giữa **embed** và **reference**.  
   *Data design is a choice between **embed** and **reference**.*  
   Bạn embed lúc dữ liệu hay được đọc chung.  
   *You embed when the data is read together.*  
   Bạn reference lúc dữ liệu vô hạn hoặc quan hệ nhiều-nhiều.  
   *You reference for unbounded data or many-to-many relations.*
8. **Replica set** lo HA.  
   *A **replica set** provides HA.*  
   Nó gồm oplog và election.  
   *It includes the oplog and elections.*  
   Nó tự failover.  
   *It fails over automatically.*  
   MongoDB nghiêng **CP**.  
   *MongoDB leans **CP**.*
9. **Sharding** lo scale ngang.  
   ***Sharding** provides horizontal scaling.*  
   **Shard key** là quyết định sống còn.  
   *The **shard key** is the life-or-death decision.*  
   Ba tiêu chí là cardinality, distribution và isolation.  
   *The three criteria are cardinality, distribution and isolation.*
10. **Atlas** lo vận hành.  
    ***Atlas** handles operations.*  
    Gói M0 miễn phí đủ để làm lab vector search.  
    *The free M0 tier is enough for the vector search lab.*

## 5.2. Từ khóa bắt buộc thuộc
*5.2. Keywords you must memorize*

| Từ khóa / Keyword | Nghĩa gọn một dòng / One-line meaning |
|---|---|
| **Document** | Bản ghi field–value dạng JSON, đơn vị dữ liệu cơ bản. / A JSON-style field–value record, the basic unit of data. |
| **Collection** | Nhóm document, tương đương table trong SQL. / A group of documents, equal to a SQL table. |
| **BSON** | JSON nhị phân MongoDB lưu trên đĩa, tối đa 16MB mỗi document. / The binary JSON stored on disk, max 16MB per document. |
| **`_id`, ObjectId** | Khóa chính duy nhất, ObjectId dài 12 byte, gần như tăng theo thời gian. / The unique primary key, a 12-byte ObjectId, almost always increasing over time. |
| **Flexible schema** | Không cần định nghĩa cấu trúc trước. / No need to define the structure in advance. |
| **CRUD** | Create, Read, Update, Delete. / Create, Read, Update, Delete. |
| **Index (B-tree)** | Cấu trúc tăng tốc từ O(N) xuống O(log N), đổi lại ghi chậm hơn. / A structure cutting O(N) down to O(log N), at the cost of slower writes. |
| **Compound index, ESR** | Index nhiều field, sắp Equality → Sort → Range. / A multi-field index, ordered Equality → Sort → Range. |
| **Aggregation pipeline** | Chuỗi stage biến đổi dữ liệu, nền của `$vectorSearch`. / A chain of stages transforming data, the base of `$vectorSearch`. |
| **`$lookup`** | Stage làm JOIN giữa các collection. / The stage that joins collections. |
| **Embed vs Reference** | Nhúng dữ liệu vào document, hoặc lưu tham chiếu `_id`. / Embed the data in the document, or store an `_id` reference. |
| **WiredTiger** | Bộ máy lưu trữ mặc định, khóa mức document, nén và cache. / The default storage engine, document-level locking, compression and cache. |
| **Working set** | Phần dữ liệu nóng, phải vừa RAM để khỏi chậm. / The hot data slice, it must fit RAM to stay fast. |
| **Replica set** | Nhóm máy giữ cùng dữ liệu, gồm primary, secondary, oplog và election. / A group of machines holding the same data, with primary, secondary, oplog and election. |
| **Oplog** | Nhật ký thao tác ghi để secondary chép theo. / The write operations log that secondaries replay. |
| **Write concern (`w`)** | Độ bền khi ghi, `majority` là mặc định từ 5.0. / Write durability, `majority` is the default since 5.0. |
| **Read preference, read concern** | Đọc từ đâu và mức nhất quán ra sao. / Where you read from and at what consistency. |
| **CAP → CP** | Khi mất primary, cụm ưu tiên nhất quán và tạm ngừng ghi. / When the primary is lost, the cluster favors consistency and pauses writes. |
| **Sharding** | Chia dữ liệu qua nhiều máy để scale ngang. / Splitting data across machines for horizontal scaling. |
| **Shard key** | Field quyết định cách chia dữ liệu, chọn sai rất khó sửa. / The field deciding how data splits, a wrong pick is very hard to fix. |
| **mongos, config server** | Bộ định tuyến và kho metadata của sharding. / The router and the sharding metadata store. |
| **MongoDB Atlas** | Bản cloud fully-managed, lo backup, HA, scaling và bảo mật. / The fully-managed cloud version covering backup, HA, scaling and security. |

## 5.3. Mental model để nhớ cả bài (dùng khi bí)
*5.3. Mental models for remembering the whole lesson (use them when stuck)*

**SQL là tủ hồ sơ mẫu cứng.**  
***SQL is the filing cabinet with a rigid form.***

**MongoDB là thư mục giấy tự do.**  
***MongoDB is the folder of free-form papers.***

**Index là mục lục sách.**  
***An index is a book's index page.***

Sách không có mục lục.  
*The book has no index page.*

Bạn phải lật từng trang để tìm từ khóa.  
*You must flip page after page to find a keyword.*

**Aggregation pipeline là dây chuyền nhà máy.**  
***The aggregation pipeline is a factory line.***

Dữ liệu chảy qua từng trạm xử lý.  
*The data flows through one processing station after another.*

**Replica set là đội có đội trưởng.**  
***A replica set is a team with a captain.***

Đội trưởng là primary.  
*The captain is the primary.*

Đội trưởng chỉ huy.  
*The captain gives the orders.*

Đội trưởng chết.  
*The captain dies.*

Cả đội bầu người mới ngay.  
*The team elects a new one immediately.*

**Sharding là thư viện nhiều chi nhánh.**  
***Sharding is a library with many branches.***

`mongos` là quầy thông tin.  
*`mongos` is the information desk.*

Quầy này chỉ bạn tới đúng chi nhánh.  
*This desk points you to the right branch.*

## 5.4. Code cần thuộc lòng
*5.4. Code you should know by heart*

```python
# (a) CRUD
# (a) CRUD
users.insert_one({"name": "A"})
users.find_one({"name": "A"})
users.update_one({"name": "A"}, {"$set": {"age": 30}})
users.delete_one({"name": "A"})

# (b) Index + explain (chứng minh hiểu hiệu năng)
# (b) Index + explain (proves you understand performance)
db.users.create_index([("email", 1)])
db.users.find({"email": "x"}).explain("executionStats")   # muốn thấy IXSCAN
                                                          # you want to see IXSCAN

# (c) Aggregation group + sort (hay bị bảo viết)
# (c) Aggregation group + sort (you are often asked to write this)
db.orders.aggregate([
  {"$match": {"status": "paid"}},
  {"$group": {"_id": "$user_id", "spent": {"$sum": "$amount"}}},
  {"$sort":  {"spent": -1}},
  {"$limit": 10}
])
```

## 5.5. Câu phỏng vấn hay gặp + gợi ý trả lời gọn
*5.5. Common interview questions with short suggested answers*

1. **"MongoDB khác relational DB thế nào?"**  
   ***"How does MongoDB differ from a relational DB?"***  
   **"Khi nào chọn cái nào?"**  
   ***"When do you pick which one?"***  
   MongoDB dùng document linh hoạt.  
   *MongoDB uses flexible documents.*  
   Relational DB dùng bảng cứng.  
   *A relational DB uses rigid tables.*  
   Bạn chọn MongoDB lúc schema đổi nhanh.  
   *You pick MongoDB when the schema changes fast.*  
   Bạn chọn MongoDB lúc dữ liệu tự nhiên là document.  
   *You pick MongoDB when the data is naturally a document.*  
   Bạn chọn MongoDB lúc cần scale ngang.  
   *You pick MongoDB when you need horizontal scaling.*  
   Bạn chọn SQL lúc cần giao dịch phức tạp.  
   *You pick SQL when you need complex transactions.*  
   Bạn chọn SQL lúc cần toàn vẹn mạnh.  
   *You pick SQL when you need strong integrity.*  
   Bạn chọn SQL lúc cần JOIN nhiều.  
   *You pick SQL when you need many JOINs.*

2. **"MongoDB có ACID không?"** *(câu bẫy)*  
   ***"Does MongoDB have ACID?"** (a trap question)*  
   Câu trả lời là có.  
   *The answer is yes.*  
   Mỗi thao tác trên **một document** là atomic mặc định.  
   *Every operation on **one document** is atomic by default.*  
   Từ bản 4.0, MongoDB hỗ trợ **giao dịch nhiều document**.  
   *Since 4.0, MongoDB supports **multi-document transactions**.*  
   Transaction không phải thế mạnh của MongoDB.  
   *Transactions are not MongoDB's strength.*  
   Transaction tốn hiệu năng.  
   *Transactions cost performance.*  
   Bạn nên thiết kế theo hướng **nhúng dữ liệu**.  
   *You should design toward **embedding the data**.*  
   Một document là đủ.  
   *One document is then enough.*  
   Bạn tránh được nhu cầu transaction.  
   *You avoid needing a transaction at all.*

3. **"Vì sao query nhanh lúc dev, chậm lúc chạy thật?"**  
   ***"Why is the query fast in dev and slow in production?"***  
   Hệ thống thiếu index.  
   *The system is missing an index.*  
   Query rơi vào collection scan O(N).  
   *The query falls back to an O(N) collection scan.*  
   Dữ liệu ít nên bạn không thấy.  
   *The data is small, so you do not notice.*  
   Dữ liệu nhiều thì lỗi lộ ra.  
   *With large data the flaw shows up.*  
   Bạn dùng `explain()` để bắt `COLLSCAN`.  
   *You use `explain()` to catch a `COLLSCAN`.*  
   Bạn thêm index đúng ESR.  
   *You add an index in proper ESR order.*

4. **"Chọn shard key thế nào?"** *(câu phân biệt staff)*  
   ***"How do you choose a shard key?"** (the staff-level separator)*  
   Có ba tiêu chí.  
   *There are three criteria.*  
   Ba tiêu chí là high cardinality, even distribution và query isolation.  
   *They are high cardinality, even distribution and query isolation.*  
   Bạn tránh key tăng đơn điệu.  
   *You avoid a monotonically increasing key.*  
   Key đó gây hot shard.  
   *That key creates a hot shard.*  
   Bạn ưu tiên hashed key hoặc compound key.  
   *You prefer a hashed key or a compound key.*  
   Bạn nhấn mạnh một điều.  
   *You stress one point.*  
   Đổi shard key rất tốn.  
   *Changing a shard key is very expensive.*  
   Bản 8.0 vẫn cho reshard.  
   *Version 8.0 does still allow resharding.*

5. **"Primary chết thì sao?"**  
   ***"What happens when the primary dies?"***  
   Secondary phát hiện qua heartbeat.  
   *The secondaries detect it through the heartbeat.*  
   Chúng tổ chức **election** kiểu RAFT.  
   *They run a RAFT-style **election**.*  
   Chúng bầu primary mới trong vài giây.  
   *They elect a new primary within seconds.*  
   Lệnh ghi tạm khựng.  
   *Writes stall briefly.*  
   `w:"majority"` đảm bảo ghi đã commit không bị rollback.  
   *`w:"majority"` guarantees committed writes are not rolled back.*

6. **"Embed hay reference?"** *(câu trade-off)*  
   ***"Embed or reference?"** (the trade-off question)*  
   Nguyên tắc là "accessed together, stored together".  
   *The principle is "accessed together, stored together".*  
   Bạn embed cho quan hệ ít.  
   *You embed for small relations.*  
   Bạn embed cho dữ liệu hay đọc chung.  
   *You embed for data read together.*  
   Bạn reference cho dữ liệu vô hạn.  
   *You reference for unbounded data.*  
   Bạn reference cho quan hệ nhiều-nhiều.  
   *You reference for many-to-many relations.*  
   Bạn cảnh giác với mảng vô hạn.  
   *Stay wary of an unbounded array.*  
   Mảng đó vượt 16MB.  
   *That array passes 16MB.*

7. **"MongoDB là CP hay AP?"**  
   ***"Is MongoDB CP or AP?"***  
   Câu trả lời là **CP**.  
   *The answer is **CP**.*  
   Cụm mất primary.  
   *The cluster loses its primary.*  
   Mạng bị chia cắt.  
   *The network splits.*  
   Cụm ưu tiên nhất quán.  
   *The cluster favors consistency.*  
   Cụm tạm không nhận ghi.  
   *The cluster stops accepting writes for a while.*  
   Cụm không chọn "luôn sẵn sàng".  
   *The cluster does not pick "always available".*  
   Cassandra thì ngược lại.  
   *Cassandra does the opposite.*  
   Cassandra là AP.  
   *Cassandra is AP.*

## 5.6. Câu "một dòng" đắt giá (nói ra là ăn điểm)
*5.6. Valuable "one-liners" (say them and you score)*

*"MongoDB không bắt bạn biết trước hình dạng dữ liệu."*  
*"MongoDB does not force you to know the shape of your data in advance."*

*"Ngoài đời thực bạn không biết hình dạng đó."*  
*"In the real world you do not know that shape."*

*"Ở quy mô lớn, kẻ thù không phải dung lượng đĩa."*  
*"At scale, the enemy is not disk capacity."*

*"Kẻ thù là working set có vừa RAM không."*  
*"The enemy is whether the working set fits in RAM."*

*"Hệ thống không có index."*  
*"The system has no index."*

*"Mọi câu query đẹp đẽ của bạn thành một vòng lặp chạy qua cả tỷ document."*  
*"Every elegant query of yours becomes a loop over a billion documents."*

*"Shard key chọn một lần."*  
*"You choose a shard key once."*

*"Bạn trả giá mãi mãi."*  
*"You pay for it forever."*

*"Hãy chọn cho cardinality, distribution và isolation."*  
*"Choose it for cardinality, distribution and isolation."*

*"Aggregation pipeline là nơi MongoDB thật sự mạnh."*  
*"The aggregation pipeline is where MongoDB is truly strong."*

*"Đó cũng là nơi vector search sống."*  
*"It is also where vector search lives."*

*"Stage đó là `$vectorSearch`."*  
*"That stage is `$vectorSearch`."*

*"Schema linh hoạt là con dao hai lưỡi."*  
*"A flexible schema is a double-edged sword."*

*"Hôm nay bạn ship nhanh."*  
*"Today you ship fast."*

*"Ngày mai bạn gặp hỗn loạn."*  
*"Tomorrow you meet chaos."*

*"Bạn thiếu kỷ luật validation."*  
*"You lacked validation discipline."*

---

### 📌 Ghi chú cập nhật (giữa 2026)
*📌 Update notes (mid-2026)*

Bản hiện hành là **MongoDB 8.x**.  
*The current version is **MongoDB 8.x**.*

**WiredTiger** là bộ máy lưu trữ mặc định.  
***WiredTiger** is the default storage engine.*

Bộ máy cũ MMAPv1 đã bỏ từ lâu.  
*The old MMAPv1 engine was dropped long ago.*

MongoDB 8.0 chia dữ liệu qua shard nhanh hơn khoảng **50 lần**.  
*MongoDB 8.0 distributes data across shards about **50 times faster**.*

MongoDB 8.0 đọc nhanh hơn tới khoảng **36%**.  
*MongoDB 8.0 reads up to about **36%** faster.*

MongoDB 8.0 có lệnh `bulkWrite` đa collection.  
*MongoDB 8.0 has a multi-collection `bulkWrite` command.*

MongoDB 8.0 cho **reshard shard key không downtime**.  
*MongoDB 8.0 allows **resharding the shard key with no downtime**.*

MongoDB 8.2 cấu hình WiredTiger cache theo **phần trăm RAM**.  
*MongoDB 8.2 configures the WiredTiger cache as a **percentage of RAM**.*

**Write concern mặc định là `majority`** từ bản 5.0.  
*The **default write concern is `majority`** since 5.0.*

**`mongosh`** là shell mặc định từ bản 5.0.  
***`mongosh`** has been the default shell since 5.0.*

**Queryable Encryption** có chính thức từ bản 7.0.  
***Queryable Encryption** has been official since 7.0.*

Đó là kiểu mã hóa vẫn truy vấn được.  
*That is encryption you can still query.*

Bạn sắp lên production.  
*You are about to go to production.*

Bạn luôn đối chiếu tài liệu chính thức tại **mongodb.com/docs**.  
*Always check the official documentation at **mongodb.com/docs**.*

API và best practice đổi liên tục.  
*The API and best practices change constantly.*
