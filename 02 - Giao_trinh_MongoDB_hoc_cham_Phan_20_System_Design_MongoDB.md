# Giáo trình MongoDB học chậm

# Phần 20 --- System Design với MongoDB

> Khi hệ thống phát triển đến hàng triệu người dùng, câu hỏi không còn
> là "lưu dữ liệu như thế nào?" mà là "thiết kế kiến trúc như thế nào để
> hệ thống vẫn nhanh, ổn định và dễ mở rộng?". Chương này tập trung vào
> tư duy System Design với MongoDB.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vai trò của MongoDB trong System Design.
-   Biết lựa chọn giữa Embed và Reference ở quy mô lớn.
-   Hiểu Cache, CQRS và Event-Driven.
-   Thiết kế hệ thống theo yêu cầu thực tế.
-   Đánh giá các trade-off kiến trúc.

------------------------------------------------------------------------

# 2. Bắt đầu từ yêu cầu

Không nên chọn mô hình dữ liệu trước.

Hãy trả lời:

-   Có bao nhiêu người dùng?
-   Tần suất đọc và ghi?
-   Độ trễ chấp nhận được?
-   Dữ liệu có tăng nhanh không?
-   Có cần hoạt động 24/7 không?

Kiến trúc phải phục vụ yêu cầu nghiệp vụ.

------------------------------------------------------------------------

# 3. Mental Model

Xây một ngôi nhà:

-   Gia đình 4 người và tòa chung cư đều cần nơi ở.
-   Nhưng bản thiết kế hoàn toàn khác nhau.

MongoDB cũng vậy: cùng một cơ sở dữ liệu nhưng cách thiết kế phụ thuộc
quy mô và tải của hệ thống.

------------------------------------------------------------------------

# 4. Embed hay Reference?

## Embed

Phù hợp khi:

-   Quan hệ 1-1 hoặc 1-vài.
-   Luôn đọc cùng nhau.

Ưu điểm:

-   Ít truy vấn.
-   Hiệu năng đọc cao.

## Reference

Phù hợp khi:

-   Quan hệ nhiều-nhiều.
-   Dữ liệu thay đổi độc lập.
-   Tài liệu có kích thước lớn.

------------------------------------------------------------------------

# 5. Cache

Không phải mọi truy vấn đều cần đọc MongoDB.

Có thể dùng lớp Cache cho:

-   Danh sách sản phẩm.
-   Hồ sơ người dùng.
-   Cấu hình hệ thống.

Lợi ích:

-   Giảm tải cơ sở dữ liệu.
-   Giảm độ trễ.

------------------------------------------------------------------------

# 6. CQRS

CQRS (Command Query Responsibility Segregation):

-   Luồng ghi tối ưu cho cập nhật.
-   Luồng đọc tối ưu cho truy vấn.

MongoDB thường được dùng làm Read Model nhờ khả năng truy vấn linh hoạt.

------------------------------------------------------------------------

# 7. Event-Driven

Kết hợp với Change Streams hoặc Message Queue:

-   Order Service tạo đơn hàng.
-   Inventory Service cập nhật tồn kho.
-   Notification Service gửi email.

Các dịch vụ không cần gọi trực tiếp nhau.

------------------------------------------------------------------------

# 8. Ví dụ hệ thống

## Mạng xã hội

-   User
-   Post
-   Comment
-   Feed
-   Notification

## Thương mại điện tử

-   Product
-   Order
-   Inventory
-   Payment

## AI Knowledge Base

-   Documents
-   Chunks
-   Embeddings
-   Metadata

Mỗi bài toán sẽ có cách thiết kế dữ liệu khác nhau.

------------------------------------------------------------------------

# 9. Trade-off

Không có kiến trúc hoàn hảo.

Ví dụ:

-   Embed tăng tốc đọc nhưng khó cập nhật.
-   Reference linh hoạt nhưng cần nhiều truy vấn.
-   Cache tăng hiệu năng nhưng phải xử lý đồng bộ dữ liệu.

Điều quan trọng là hiểu chi phí và lợi ích của từng lựa chọn.

------------------------------------------------------------------------

# 10. Câu cần nhớ

-   Thiết kế bắt đầu từ yêu cầu nghiệp vụ.
-   Không tối ưu sớm khi chưa có số liệu.
-   Trade-off là một phần của System Design.
-   MongoDB là công cụ, không phải lời giải cho mọi bài toán.

------------------------------------------------------------------------

# 11. Self-check

1.  Khi nào nên Embed?
2.  Khi nào nên Reference?
3.  CQRS mang lại lợi ích gì?
4.  Cache giải quyết vấn đề gì?
5.  Hãy thiết kế sơ bộ hệ thống lưu trữ cho một ứng dụng chat.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Chương tiếp theo sẽ học **MongoDB Internals**, tìm hiểu cách MongoDB lưu
dữ liệu, quản lý bộ nhớ, thực thi truy vấn và vận hành bên trong để tối
ưu ở cấp độ Staff Engineer.
