# Giáo trình MongoDB học chậm

# Phần 04 --- BSON và ObjectId

> Đến đây bạn đã biết CRUD. Nhưng MongoDB **không thực sự lưu JSON**.
> Bên dưới, nó lưu một định dạng khác gọi là **BSON**. Chương này sẽ
> giúp bạn hiểu điều đó.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu BSON là gì.
-   Biết vì sao MongoDB không lưu JSON thuần.
-   Hiểu `_id` và ObjectId.
-   Biết ObjectId được tạo như thế nào.
-   Hiểu vì sao MongoDB không cần AUTO_INCREMENT.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Bạn thêm một document:

``` json
{
  "name":"Alice",
  "age":25
}
```

Sau khi đọc lại:

``` json
{
  "_id": ObjectId("687c..."),
  "name":"Alice",
  "age":25
}
```

Câu hỏi:

-   `_id` từ đâu ra?
-   ObjectId là gì?
-   MongoDB có lưu JSON không?

------------------------------------------------------------------------

# 3. Mental Model

JSON giống như một **tài liệu Word** mà con người đọc.

BSON giống như một **file nhị phân** mà máy tính đọc rất nhanh.

MongoDB cho người dùng viết gần giống JSON nhưng lưu dưới dạng BSON để
tối ưu hiệu năng.

------------------------------------------------------------------------

# 4. BSON là gì?

## Giải thích đơn giản

BSON là phiên bản nhị phân của JSON.

## Định nghĩa kỹ thuật

BSON (Binary JSON) là định dạng lưu trữ của MongoDB. Nó hỗ trợ nhiều
kiểu dữ liệu hơn JSON như:

-   Date
-   ObjectId
-   Binary
-   Decimal128
-   Int32
-   Int64

------------------------------------------------------------------------

# 5. JSON và BSON

  JSON              BSON
  ----------------- --------------------
  Dạng text         Dạng nhị phân
  Người đọc dễ      Máy xử lý nhanh
  Ít kiểu dữ liệu   Nhiều kiểu dữ liệu

------------------------------------------------------------------------

# 6. `_id` là gì?

Mỗi Document đều có một trường `_id`.

Nếu bạn không tự tạo, MongoDB sẽ tự sinh.

Ví dụ:

``` json
{
  "_id": ObjectId("687c1234abcd5678ef901234"),
  "name":"Alice"
}
```

`_id` đóng vai trò là khóa định danh duy nhất của Document.

------------------------------------------------------------------------

# 7. ObjectId hoạt động như thế nào?

ObjectId có kích thước **12 byte**.

Nó được tạo để gần như luôn duy nhất.

Đặc điểm quan trọng:

-   Gần như tăng theo thời gian.
-   Có thể tạo ở phía client.
-   Không cần AUTO_INCREMENT như nhiều hệ CSDL quan hệ.

------------------------------------------------------------------------

# 8. Code minh họa

``` javascript
db.users.insertOne({
    name:"Alice"
})

db.users.findOne()
```

Kết quả:

``` json
{
  "_id": ObjectId("687c..."),
  "name":"Alice"
}
```

------------------------------------------------------------------------

# 9. Python

``` python
from bson import ObjectId

new_id = ObjectId()

print(new_id)
```

------------------------------------------------------------------------

# 10. Sai lầm thường gặp

## Sai lầm 1

Nghĩ BSON và JSON là một.

Thực tế BSON là định dạng lưu trữ.

## Sai lầm 2

Tự sửa `_id`.

Thông thường `_id` không nên thay đổi.

## Sai lầm 3

Cho rằng ObjectId chỉ là chuỗi.

Thực tế nó là một kiểu dữ liệu riêng.

------------------------------------------------------------------------

# 11. Câu cần nhớ

-   MongoDB lưu BSON, không lưu JSON thuần.
-   Mỗi Document đều có `_id`.
-   ObjectId gần như luôn duy nhất.
-   Không cần AUTO_INCREMENT.

------------------------------------------------------------------------

# 12. Self-check

## Mức 1

1.  BSON là gì?
2.  `_id` dùng để làm gì?
3.  ObjectId khác chuỗi ở điểm nào?

## Mức 2

Giải thích vì sao MongoDB chọn BSON thay vì JSON.

## Mức 3

Viết chương trình tạo một Document và quan sát `_id` được sinh tự động.

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Bạn chỉ nên chuyển sang chương tiếp theo khi:

-   Phân biệt được JSON và BSON.
-   Hiểu vai trò của `_id`.
-   Biết ObjectId được tạo tự động.

Chương tiếp theo sẽ học **Index** --- vì sao truy vấn trên hàng triệu
document vẫn có thể nhanh.
