# Giáo trình MongoDB học chậm

# Phần 09 --- Sharding (Phân mảnh dữ liệu)

> Replication giúp hệ thống **không bị dừng khi một máy hỏng**, nhưng
> nếu dữ liệu lớn đến mức **một máy không còn đủ khả năng lưu trữ hoặc
> xử lý**, chúng ta cần một giải pháp khác: **Sharding**.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Sharding là gì.
-   Phân biệt Vertical Scaling và Horizontal Scaling.
-   Hiểu Shard, Shard Key, Chunk.
-   Biết vai trò của Mongos và Config Server.
-   Hiểu vì sao việc chọn Shard Key quyết định hiệu năng của toàn hệ
    thống.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Giả sử hệ thống của bạn phát triển từ:

-   10.000 người dùng
-   1 triệu người dùng
-   100 triệu người dùng

Collection `orders` đã đạt:

-   5 TB dữ liệu
-   Hàng chục nghìn request mỗi giây

Một máy chủ duy nhất không còn:

-   Đủ dung lượng lưu trữ.
-   Đủ CPU.
-   Đủ RAM.
-   Đủ I/O.

Đây là lúc cần **Horizontal Scaling**.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn có một thư viện.

Ban đầu chỉ có **một phòng** chứa sách.

Khi số lượng sách tăng quá lớn, bạn mở thêm nhiều phòng:

    Phòng A
    Phòng B
    Phòng C

Mỗi phòng giữ một phần sách.

Người quản lý biết cuốn sách nằm ở phòng nào.

Trong MongoDB:

-   Mỗi phòng là một **Shard**.
-   Người quản lý là **Mongos**.

------------------------------------------------------------------------

# 4. Vertical Scaling và Horizontal Scaling

## Vertical Scaling

Nâng cấp chính máy chủ hiện tại:

-   CPU mạnh hơn.
-   RAM lớn hơn.
-   SSD nhanh hơn.

Ưu điểm:

-   Đơn giản.

Nhược điểm:

-   Có giới hạn phần cứng.
-   Chi phí tăng nhanh.

------------------------------------------------------------------------

## Horizontal Scaling

Thêm nhiều máy chủ mới.

Ví dụ:

    Server 1
    Server 2
    Server 3
    Server 4

Dữ liệu được chia ra giữa các máy.

MongoDB sử dụng Sharding để thực hiện điều này.

------------------------------------------------------------------------

# 5. Shard là gì?

Shard là một MongoDB Server (hoặc Replica Set) chỉ lưu **một phần dữ
liệu** của toàn hệ thống.

Ví dụ:

    Users A-H

    ↓

    Shard 1

    Users I-Q

    ↓

    Shard 2

    Users R-Z

    ↓

    Shard 3

Không shard nào chứa toàn bộ dữ liệu.

------------------------------------------------------------------------

# 6. Shard Key

Shard Key là trường được MongoDB dùng để quyết định Document sẽ nằm ở
shard nào.

Ví dụ:

``` javascript
{
    userId: 12345
}
```

Nếu chọn `userId` làm Shard Key, MongoDB sẽ dựa vào giá trị này để phân
phối dữ liệu.

------------------------------------------------------------------------

# 7. Chunk

MongoDB không di chuyển từng Document riêng lẻ.

Thay vào đó, dữ liệu được chia thành các **Chunk**.

    Chunk 1
    Chunk 2
    Chunk 3

Khi một shard quá tải, MongoDB sẽ di chuyển Chunk sang shard khác để cân
bằng.

------------------------------------------------------------------------

# 8. Mongos và Config Server

## Mongos

Là bộ định tuyến.

Client chỉ kết nối tới Mongos.

Mongos biết:

-   Document nằm ở shard nào.
-   Truy vấn cần gửi tới đâu.

## Config Server

Lưu metadata của hệ thống Sharding:

-   Danh sách shard.
-   Chunk.
-   Shard Key.

------------------------------------------------------------------------

# 9. Balancer

Balancer theo dõi lượng dữ liệu giữa các shard.

Nếu phát hiện mất cân bằng:

    Shard A : 70%

    Shard B : 15%

    Shard C : 15%

Balancer sẽ tự động chuyển Chunk để cân bằng tải.

------------------------------------------------------------------------

# 10. Sai lầm thường gặp

## Sai lầm 1

Chọn Shard Key có quá ít giá trị.

Ví dụ:

    status

    paid

    pending

Dữ liệu sẽ tập trung vào rất ít shard.

------------------------------------------------------------------------

## Sai lầm 2

Chọn Shard Key luôn tăng dần.

Ví dụ:

    timestamp

Có thể khiến dữ liệu mới liên tục đổ vào cùng một shard (Hot Shard).

------------------------------------------------------------------------

## Sai lầm 3

Cho rằng Sharding luôn giúp hệ thống nhanh hơn.

Sharding làm tăng độ phức tạp và chỉ nên dùng khi thật sự cần.

------------------------------------------------------------------------

# 11. Câu cần nhớ

-   Replication giúp tăng tính sẵn sàng.
-   Sharding giúp tăng khả năng mở rộng.
-   Shard Key là quyết định quan trọng nhất.
-   Mongos định tuyến truy vấn.
-   Balancer cân bằng dữ liệu.

------------------------------------------------------------------------

# 12. Self-check

## Mức 1

1.  Sharding là gì?
2.  Shard Key là gì?
3.  Mongos dùng để làm gì?

## Mức 2

So sánh Vertical Scaling và Horizontal Scaling.

## Mức 3

Thiết kế hệ thống gồm:

-   3 Shard
-   3 Config Server
-   1 Mongos

Giải thích đường đi của một truy vấn.

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Bạn chỉ nên học chương tiếp theo khi:

-   Hiểu vai trò của Sharding.
-   Biết sự khác nhau giữa Replication và Sharding.
-   Hiểu tại sao việc chọn Shard Key lại quan trọng.

Chương tiếp theo sẽ học **MongoDB Transactions** --- cách đảm bảo nhiều
thao tác cập nhật dữ liệu cùng thành công hoặc cùng thất bại.
