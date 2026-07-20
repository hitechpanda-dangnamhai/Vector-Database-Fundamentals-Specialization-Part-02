# Giáo trình MongoDB học chậm

# Phần 06 --- Aggregation Pipeline

> CRUD giúp bạn lấy dữ liệu. Aggregation Pipeline giúp bạn **biến đổi,
> tổng hợp và phân tích dữ liệu** ngay bên trong MongoDB.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Aggregation Pipeline là gì.
-   Hiểu tư duy "pipeline".
-   Biết các stage phổ biến.
-   Viết được pipeline đơn giản.
-   Biết khi nào nên dùng Aggregation thay vì xử lý trong ứng dụng.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Giả sử Collection `orders` có hàng triệu đơn hàng.

Bạn muốn biết:

-   Doanh thu theo tháng.
-   Top 10 khách hàng.
-   Giá trị đơn hàng trung bình.
-   Số lượng đơn theo từng trạng thái.

Nếu đọc toàn bộ dữ liệu về ứng dụng rồi tính toán, sẽ rất tốn thời gian
và băng thông.

Aggregation cho phép MongoDB thực hiện các phép xử lý này ngay trên máy
chủ cơ sở dữ liệu.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng một dây chuyền sản xuất.

    Nguyên liệu
       │
       ▼
    Lọc
       │
       ▼
    Biến đổi
       │
       ▼
    Nhóm
       │
       ▼
    Kết quả

Mỗi bước trong dây chuyền chính là một **stage** của Aggregation
Pipeline.

------------------------------------------------------------------------

# 4. Aggregation Pipeline là gì?

Aggregation Pipeline là chuỗi các stage.

Mỗi stage nhận dữ liệu từ stage trước, xử lý rồi chuyển sang stage tiếp
theo.

Ví dụ:

``` javascript
db.orders.aggregate([
    { $match: { status: "paid" } },
    { $group: {
        _id: "$customerId",
        total: { $sum: "$amount" }
    }}
])
```

------------------------------------------------------------------------

# 5. Stage phổ biến

  Stage        Mục đích
  ------------ ----------------------------
  `$match`     Lọc dữ liệu
  `$project`   Chọn hoặc đổi tên field
  `$group`     Gom nhóm
  `$sort`      Sắp xếp
  `$limit`     Giới hạn số bản ghi
  `$skip`      Bỏ qua bản ghi
  `$unwind`    Tách từng phần tử của mảng

------------------------------------------------------------------------

# 6. Ví dụ từng bước

Giả sử dữ liệu:

``` json
{ "customer":"A", "amount":100 }
{ "customer":"A", "amount":200 }
{ "customer":"B", "amount":50 }
```

Pipeline:

``` javascript
db.orders.aggregate([
    {
        $group:{
            _id:"$customer",
            total:{
                $sum:"$amount"
            }
        }
    }
])
```

Kết quả:

``` json
{ "_id":"A", "total":300 }
{ "_id":"B", "total":50 }
```

------------------------------------------------------------------------

# 7. Khi nào nên dùng Aggregation?

Nên dùng khi:

-   Thống kê.
-   Báo cáo.
-   Dashboard.
-   ETL nhẹ.
-   Phân tích dữ liệu.

Không nên dùng Aggregation cho mọi bài toán đơn giản như lấy một
document theo `_id`.

------------------------------------------------------------------------

# 8. Hiệu năng

Một số nguyên tắc:

-   Đặt `$match` càng sớm càng tốt để giảm dữ liệu.
-   Kết hợp Index với `$match`.
-   Tránh xử lý lượng dữ liệu quá lớn nếu không cần thiết.
-   Luôn đo bằng `explain()`.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

## Sai lầm 1

Đặt `$group` trước `$match`.

Điều này khiến MongoDB phải nhóm nhiều dữ liệu không cần thiết.

## Sai lầm 2

Không dùng Index.

Aggregation vẫn có thể tận dụng Index ở các stage phù hợp.

## Sai lầm 3

Nhồi toàn bộ logic ứng dụng vào một pipeline quá phức tạp.

Pipeline nên rõ ràng và dễ bảo trì.

------------------------------------------------------------------------

# 10. Câu cần nhớ

-   Aggregation giống dây chuyền xử lý dữ liệu.
-   Mỗi stage làm đúng một nhiệm vụ.
-   `$match` càng sớm thường càng tốt.
-   Dùng Aggregation để xử lý gần dữ liệu thay vì kéo dữ liệu về ứng
    dụng.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

1.  Aggregation Pipeline là gì?
2.  `$match` dùng để làm gì?
3.  `$group` dùng để làm gì?

## Mức 2

Giải thích vì sao nên đặt `$match` trước `$group`.

## Mức 3

Viết pipeline tính tổng doanh thu theo khách hàng.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Bạn nên chuyển sang chương tiếp theo khi:

-   Hiểu tư duy Pipeline.
-   Đọc được một Aggregation đơn giản.
-   Biết vai trò của `$match`, `$group` và `$project`.

Chương tiếp theo sẽ học **Schema Design** --- cách thiết kế dữ liệu đúng
ngay từ đầu để hệ thống vừa nhanh vừa dễ mở rộng.
