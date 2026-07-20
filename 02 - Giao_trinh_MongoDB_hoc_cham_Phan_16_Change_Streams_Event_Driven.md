# Giáo trình MongoDB học chậm

# Phần 16 --- MongoDB Change Streams & Event-Driven Architecture

> Sau khi nắm vững MongoDB trong môi trường production, bước tiếp theo
> là xây dựng các hệ thống phản ứng theo sự kiện (Event-Driven Systems).
> Change Streams là một trong những tính năng mạnh nhất của MongoDB để
> hiện thực hóa điều đó.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Change Streams là gì.
-   Biết cách theo dõi thay đổi dữ liệu theo thời gian thực.
-   Hiểu Event-Driven Architecture.
-   Biết các trường hợp sử dụng phổ biến.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Một hệ thống thương mại điện tử cần:

-   Gửi email khi có đơn hàng mới.
-   Đồng bộ dữ liệu sang Elasticsearch.
-   Cập nhật Dashboard thời gian thực.

Nếu liên tục truy vấn cơ sở dữ liệu để kiểm tra thay đổi sẽ rất tốn tài
nguyên.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn đăng ký nhận thông báo từ một kênh YouTube.

Bạn không cần kiểm tra mỗi phút xem có video mới hay không.

Khi có video mới, YouTube chủ động gửi thông báo.

Change Streams cũng hoạt động theo cách tương tự.

------------------------------------------------------------------------

# 4. Change Streams là gì?

Change Streams cho phép ứng dụng lắng nghe các thay đổi của dữ liệu theo
thời gian thực mà không cần polling liên tục.

Ví dụ:

``` javascript
const stream = db.collection("orders").watch()

stream.on("change", change => {
    print(change)
})
```

------------------------------------------------------------------------

# 5. Các sự kiện thường gặp

-   insert
-   update
-   replace
-   delete
-   invalidate

Mỗi sự kiện chứa metadata mô tả thay đổi đã xảy ra.

------------------------------------------------------------------------

# 6. Ứng dụng thực tế

-   Đồng bộ Search Engine.
-   Gửi Notification.
-   Audit Log.
-   Cache Invalidation.
-   Streaming Analytics.
-   Đồng bộ giữa nhiều hệ thống.

------------------------------------------------------------------------

# 7. Event-Driven Architecture

Thay vì các dịch vụ gọi trực tiếp nhau:

Service A → Service B

có thể chuyển thành:

Service A → Event → Service B

Điều này giúp giảm phụ thuộc và tăng khả năng mở rộng.

------------------------------------------------------------------------

# 8. Lưu ý

-   Change Streams yêu cầu Replica Set hoặc Sharded Cluster.
-   Không nên xử lý nghiệp vụ quá nặng trực tiếp trong callback.
-   Nên kết hợp Message Queue nếu khối lượng sự kiện lớn.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

-   Dùng Polling thay cho Change Streams.
-   Không xử lý trường hợp mất kết nối.
-   Không lưu Resume Token để tiếp tục sau khi ứng dụng khởi động lại.

------------------------------------------------------------------------

# 10. Câu cần nhớ

-   Change Streams giúp theo dõi thay đổi theo thời gian thực.
-   Event-Driven giúp giảm sự phụ thuộc giữa các dịch vụ.
-   Resume Token rất quan trọng trong production.

------------------------------------------------------------------------

# 11. Self-check

1.  Khi nào nên dùng Change Streams?
2.  Polling khác gì Change Streams?
3.  Vì sao Resume Token quan trọng?

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Chương tiếp theo sẽ học **MongoDB Atlas Search & Vector Search**, nơi
MongoDB được sử dụng như nền tảng cho tìm kiếm toàn văn và ứng dụng AI
hiện đại.
