# Giáo trình MongoDB học chậm

# Phần 03 --- CRUD (Create, Read, Update, Delete)

> Sau khi đã hiểu Document và Collection, bước tiếp theo là học cách
> thao tác với dữ liệu.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu CRUD là gì.
-   Thêm dữ liệu.
-   Đọc dữ liệu.
-   Cập nhật dữ liệu.
-   Xóa dữ liệu.
-   Biết vòng đời cơ bản của một Document.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Một website quản lý sinh viên cần:

-   Thêm sinh viên mới.
-   Xem thông tin sinh viên.
-   Sửa email.
-   Xóa sinh viên đã nghỉ học.

Bốn thao tác này xuất hiện ở gần như mọi hệ thống.

Đó chính là CRUD.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng một tủ hồ sơ.

Bạn có thể:

    Thêm hồ sơ
    ↓

    Mở hồ sơ

    ↓

    Sửa hồ sơ

    ↓

    Bỏ hồ sơ

Đó chính là:

Create → Read → Update → Delete.

------------------------------------------------------------------------

# 4. CRUD là gì?

CRUD là viết tắt của:

  Chữ   Ý nghĩa
  ----- ---------
  C     Create
  R     Read
  U     Update
  D     Delete

Đây là bốn thao tác cơ bản nhất của mọi cơ sở dữ liệu.

------------------------------------------------------------------------

# 5. Create

## Code tối thiểu

``` javascript
db.users.insertOne({
    name: "Alice",
    age: 25
})
```

Giải thích:

-   users là Collection.
-   insertOne thêm một Document.
-   Nếu thiếu `_id`, MongoDB tự tạo.

------------------------------------------------------------------------

# 6. Read

``` javascript
db.users.find()
```

Đọc toàn bộ dữ liệu.

Đọc một người:

``` javascript
db.users.find({
    name: "Alice"
})
```

------------------------------------------------------------------------

# 7. Update

``` javascript
db.users.updateOne(
    { name: "Alice" },
    {
        $set:{
            age:26
        }
    }
)
```

Giải thích:

-   Điều kiện tìm.
-   `$set` thay đổi giá trị field.
-   Chỉ Document phù hợp mới được cập nhật.

------------------------------------------------------------------------

# 8. Delete

``` javascript
db.users.deleteOne({
    name:"Alice"
})
```

MongoDB sẽ xóa Document đầu tiên thỏa điều kiện.

------------------------------------------------------------------------

# 9. CRUD bằng Python

``` python
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

db = client.school

students = db.students

students.insert_one({
    "name":"Alice",
    "age":20
})

student = students.find_one({
    "name":"Alice"
})

print(student)

students.update_one(
    {"name":"Alice"},
    {
        "$set":{
            "age":21
        }
    }
)

students.delete_one({
    "name":"Alice"
})

client.close()
```

------------------------------------------------------------------------

# 10. Code gần Production

``` python
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

users = client.mydb.users

def create_user(name, age):

    if age < 0:
        raise ValueError("Age must be positive")

    users.insert_one({
        "name": name,
        "age": age
    })

create_user("Alice",25)
```

Điểm khác với ví dụ nhỏ:

-   Validation.
-   Function rõ ràng.
-   Dễ tái sử dụng.

------------------------------------------------------------------------

# 11. Sai lầm thường gặp

## Sai lầm 1

Dùng `find()` nhưng nghĩ chỉ trả về một Document.

Thực tế `find()` trả về Cursor.

Nếu muốn một Document dùng `findOne()`.

------------------------------------------------------------------------

## Sai lầm 2

Quên `$set`.

Sai:

``` javascript
db.users.updateOne(
    {name:"Alice"},
    {age:30}
)
```

Đúng:

``` javascript
db.users.updateOne(
    {name:"Alice"},
    {
        $set:{
            age:30
        }
    }
)
```

------------------------------------------------------------------------

## Sai lầm 3

Delete không có điều kiện.

Ví dụ:

``` javascript
db.users.deleteMany({})
```

Có thể xóa toàn bộ Collection.

------------------------------------------------------------------------

# 12. Câu cần nhớ

-   CRUD là vòng đời của dữ liệu.
-   Create sinh dữ liệu.
-   Read lấy dữ liệu.
-   Update sửa dữ liệu.
-   Delete xóa dữ liệu.

------------------------------------------------------------------------

# 13. Self-check

## Mức 1

1.  CRUD là gì?
2.  insertOne dùng để làm gì?
3.  updateOne dùng để làm gì?

------------------------------------------------------------------------

## Mức 2

Giải thích sự khác nhau giữa:

-   find()
-   findOne()

------------------------------------------------------------------------

## Mức 3

Viết chương trình quản lý sách gồm:

-   thêm sách
-   sửa giá
-   xem sách
-   xóa sách

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Bạn chỉ nên sang chương tiếp theo khi:

-   Tự viết được CRUD không cần nhìn tài liệu.
-   Hiểu sự khác nhau giữa find và findOne.
-   Biết vì sao update cần `$set`.

Chương tiếp theo:

**BSON và ObjectId** --- MongoDB thực sự lưu dữ liệu như thế nào.
