# Giáo trình MongoDB học chậm

# Phần 01 --- Vì sao MongoDB ra đời?

> Đây là chương đầu tiên của phần kiến thức. Mục tiêu của chương này là
> **hiểu bài toán**, chưa học cú pháp.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Biết vì sao MongoDB được tạo ra.
-   Hiểu hạn chế của Relational Database trong một số bài toán.
-   Hiểu NoSQL xuất hiện để giải quyết vấn đề gì.
-   Chuẩn bị nền tảng để học Document và Collection.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Giả sử bạn xây dựng một mạng xã hội.

Ban đầu User chỉ có:

-   Tên
-   Email

Sau vài tháng cần thêm:

-   Avatar
-   Danh sách sở thích
-   Facebook
-   Github
-   TikTok
-   Danh sách thiết bị
-   Địa chỉ

Một số user có đủ dữ liệu.

Một số không có.

Nếu dùng SQL truyền thống, mỗi lần thêm trường thường phải thay đổi
schema và dữ liệu giữa các hàng vẫn phải tuân theo cùng một cấu trúc.

Đó là lúc dữ liệu linh hoạt trở thành một bài toán.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng:

**SQL giống một tờ đơn xin việc.**

Ai cũng phải điền đúng các ô đã được in sẵn.

Trong khi đó:

**MongoDB giống một cuốn sổ ghi chú.**

Mỗi trang có thể ghi nhiều hay ít thông tin tùy nhu cầu.

Không cần tất cả các trang đều giống nhau.

Đó chính là tư tưởng của Document Database.

------------------------------------------------------------------------

# 4. NoSQL là gì?

## Giải thích đơn giản

NoSQL là nhóm cơ sở dữ liệu không bắt buộc sử dụng mô hình bảng quan hệ.

## Định nghĩa kỹ thuật

NoSQL (Not Only SQL) là nhóm hệ quản trị cơ sở dữ liệu được thiết kế để
xử lý dữ liệu linh hoạt, khả năng mở rộng ngang và nhiều kiểu mô hình dữ
liệu khác nhau.

------------------------------------------------------------------------

# 5. MongoDB giải quyết điều gì?

MongoDB tập trung vào:

-   Schema linh hoạt.
-   Dữ liệu dạng document.
-   Mở rộng ngang dễ dàng.
-   Phù hợp dữ liệu bán cấu trúc hoặc phi cấu trúc.

Điều này **không có nghĩa MongoDB tốt hơn SQL**.

Mỗi loại database phù hợp với bài toán khác nhau.

------------------------------------------------------------------------

# 6. Sai lầm người mới

## Sai lầm 1

"Nên dùng MongoDB cho mọi dự án."

Sai.

Nếu hệ thống cần transaction phức tạp và ràng buộc mạnh thì
PostgreSQL/MySQL thường phù hợp hơn.

## Sai lầm 2

"NoSQL nghĩa là không có schema."

Sai.

MongoDB chỉ có **schema linh hoạt**, không phải không có schema.

## Sai lầm 3

"MongoDB thay thế SQL."

Sai.

Hai loại database bổ sung cho nhau.

------------------------------------------------------------------------

# 7. Câu cần nhớ

-   MongoDB sinh ra để giải quyết bài toán dữ liệu linh hoạt.
-   Không có database tốt nhất, chỉ có database phù hợp nhất.
-   Hiểu bài toán trước rồi mới chọn công nghệ.

------------------------------------------------------------------------

# 8. Self-check

## Mức 1

1.  Vì sao MongoDB được tạo ra?
2.  NoSQL là gì?

## Mức 2

Giải thích cho một người chưa biết gì sự khác nhau giữa SQL và MongoDB.

## Mức 3

Cho một ví dụ thực tế mà MongoDB phù hợp hơn SQL.

------------------------------------------------------------------------

# 9. Điều kiện học tiếp

Chỉ chuyển sang chương tiếp theo khi bạn có thể:

-   Giải thích bằng lời mình vì sao MongoDB tồn tại.
-   Phân biệt SQL và MongoDB ở mức khái niệm.
-   Hiểu rằng chương tiếp theo sẽ trả lời câu hỏi:

> Document là gì?
