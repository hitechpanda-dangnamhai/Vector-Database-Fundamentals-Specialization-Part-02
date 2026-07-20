# Giáo trình MongoDB học chậm

# Phần 02 --- Document, Collection và Field

> Sau khi hiểu vì sao MongoDB ra đời, bây giờ chúng ta sẽ học **đơn vị
> dữ liệu cơ bản** của MongoDB.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Document là gì.
-   Hiểu Collection là gì.
-   Hiểu Field là gì.
-   So sánh được MongoDB với SQL.
-   Đọc được một Document đơn giản.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Bạn lưu thông tin người dùng.

Người A:

-   Tên
-   Email

Người B:

-   Tên
-   Email
-   Công ty
-   Danh sách kỹ năng

Trong SQL, hai hàng thường phải theo cùng cấu trúc.

MongoDB cho phép hai bản ghi có thêm hoặc bớt field khi phù hợp với bài
toán.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng:

-   Database = Một tòa nhà.
-   Collection = Một tủ hồ sơ.
-   Document = Một hồ sơ.
-   Field = Một dòng thông tin trong hồ sơ.

```{=html}
<!-- -->
```
    Database
    └── users
        ├── Document 1
        ├── Document 2
        └── Document 3

------------------------------------------------------------------------

# 4. Document là gì?

## Giải thích đơn giản

Document giống như một đối tượng (object) chứa nhiều thông tin liên quan
đến cùng một thực thể.

## Định nghĩa kỹ thuật

Document là đơn vị lưu trữ dữ liệu cơ bản của MongoDB, được biểu diễn
dưới dạng BSON và có cú pháp gần giống JSON.

Ví dụ:

``` json
{
  "name": "Alice",
  "age": 25,
  "email": "alice@example.com"
}
```

------------------------------------------------------------------------

# 5. Collection là gì?

Collection là tập hợp nhiều Document cùng loại.

Ví dụ:

    users
    ├── Alice
    ├── Bob
    └── Charlie

Tương tự như Table trong SQL nhưng **không bắt buộc mọi Document có cùng
cấu trúc**.

------------------------------------------------------------------------

# 6. Field là gì?

Field là từng thuộc tính bên trong Document.

Ví dụ:

``` json
{
  "name": "Alice",
  "age": 25
}
```

Có hai field:

-   name
-   age

------------------------------------------------------------------------

# 7. So sánh SQL và MongoDB

  SQL           MongoDB
  ------------- ------------
  Database      Database
  Table         Collection
  Row           Document
  Column        Field
  Primary Key   `_id`

------------------------------------------------------------------------

# 8. Code tối thiểu

``` javascript
db.users.insertOne({
  name: "Alice",
  age: 25
})
```

Ý nghĩa:

-   users là Collection.
-   Document sẽ được thêm vào Collection.
-   MongoDB tự tạo `_id` nếu bạn không cung cấp.

------------------------------------------------------------------------

# 9. Ví dụ gần thực tế

``` json
{
  "_id": "...",
  "name": "Nam",
  "email": "nam@example.com",
  "skills": [
    "Python",
    "MongoDB"
  ],
  "company": {
    "name": "OpenAI",
    "role": "Engineer"
  }
}
```

Document có thể chứa:

-   Mảng
-   Document lồng nhau
-   Chuỗi
-   Số
-   Boolean

------------------------------------------------------------------------

# 10. Sai lầm thường gặp

## Sai lầm 1

Cho rằng Collection bắt buộc giống Table.

Không hoàn toàn đúng vì Collection linh hoạt hơn.

## Sai lầm 2

Cho rằng Document chính là JSON.

MongoDB thực tế lưu BSON.

## Sai lầm 3

Lưu mọi thứ vào một Document khổng lồ.

Điều này có thể dẫn tới document quá lớn và khó bảo trì.

------------------------------------------------------------------------

# 11. Câu cần nhớ

-   Document là đơn vị dữ liệu cơ bản.
-   Collection chứa nhiều Document.
-   Field là từng thuộc tính trong Document.
-   MongoDB lưu BSON nhưng làm việc gần giống JSON.

------------------------------------------------------------------------

# 12. Self-check

## Mức 1

1.  Document là gì?
2.  Collection là gì?
3.  Field là gì?

## Mức 2

Giải thích sự khác nhau giữa Row và Document.

## Mức 3

Hãy thiết kế một Document lưu thông tin sinh viên có: - tên - lớp - danh
sách môn học - địa chỉ

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Bạn chỉ nên học chương tiếp theo khi:

-   Đọc được một Document.
-   Tự viết được một Document JSON đơn giản.
-   Phân biệt được Database, Collection, Document và Field.
-   Hiểu vì sao MongoDB linh hoạt hơn SQL ở mức mô hình dữ liệu.

Chương tiếp theo sẽ bắt đầu thực hành với **CRUD (Create, Read, Update,
Delete)**.
