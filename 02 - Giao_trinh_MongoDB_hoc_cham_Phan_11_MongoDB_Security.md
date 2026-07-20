# Giáo trình MongoDB học chậm

# Phần 11 --- MongoDB Security

> Một hệ thống MongoDB chạy được chưa đủ. Trong môi trường production,
> điều quan trọng hơn là **chạy an toàn**. Chương này giới thiệu các
> khái niệm bảo mật nền tảng.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Authentication và Authorization.
-   Biết cơ chế Role-Based Access Control (RBAC).
-   Hiểu TLS/SSL và Encryption at Rest.
-   Biết các nguyên tắc bảo mật cơ bản khi triển khai MongoDB.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Nếu một MongoDB Server:

-   Không có mật khẩu.
-   Mở cổng ra Internet.
-   Không giới hạn quyền truy cập.

Thì bất kỳ ai kết nối được đều có thể đọc hoặc xóa dữ liệu.

Bảo mật phải được xem là một phần của thiết kế hệ thống, không phải bước
bổ sung sau cùng.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng một tòa nhà:

-   Thẻ nhân viên → Authentication.
-   Quyền vào từng phòng → Authorization.
-   Camera và khóa cửa → Network Security.
-   Két sắt → Encryption.

MongoDB cũng áp dụng những nguyên tắc tương tự.

------------------------------------------------------------------------

# 4. Authentication

Authentication trả lời câu hỏi:

> "Bạn là ai?"

MongoDB hỗ trợ nhiều cơ chế xác thực, phổ biến nhất là tài khoản người
dùng với tên đăng nhập và mật khẩu.

Ví dụ:

``` javascript
use admin

db.createUser({
  user: "admin",
  pwd: "StrongPassword123",
  roles: [
    { role: "root", db: "admin" }
  ]
})
```

------------------------------------------------------------------------

# 5. Authorization

Authorization trả lời câu hỏi:

> "Bạn được phép làm gì?"

Ví dụ:

-   Developer chỉ được đọc dữ liệu.
-   DBA được tạo Index.
-   Administrator được quản trị toàn bộ hệ thống.

MongoDB sử dụng **Role-Based Access Control (RBAC)** để quản lý các
quyền này.

------------------------------------------------------------------------

# 6. Mã hóa

## TLS/SSL

Mã hóa dữ liệu khi truyền qua mạng để tránh bị nghe lén.

## Encryption at Rest

Mã hóa dữ liệu lưu trên ổ đĩa nhằm giảm rủi ro nếu thiết bị lưu trữ bị
đánh cắp.

------------------------------------------------------------------------

# 7. Network Security

Một số nguyên tắc quan trọng:

-   Không mở MongoDB trực tiếp ra Internet nếu không cần.
-   Giới hạn địa chỉ IP được phép kết nối.
-   Sử dụng Firewall hoặc VPN.
-   Theo dõi nhật ký (Logs) để phát hiện truy cập bất thường.

------------------------------------------------------------------------

# 8. Security Checklist

Trước khi đưa MongoDB vào production:

-   Bật Authentication.
-   Phân quyền theo nguyên tắc tối thiểu (Least Privilege).
-   Sử dụng mật khẩu mạnh.
-   Bật TLS.
-   Sao lưu định kỳ.
-   Cập nhật phiên bản MongoDB.
-   Giám sát hệ thống.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

## Sai lầm 1

Dùng tài khoản `root` cho ứng dụng.

Nên tạo tài khoản riêng với đúng quyền cần thiết.

## Sai lầm 2

Tắt Authentication để "cho tiện".

Điều này cực kỳ nguy hiểm trong môi trường production.

## Sai lầm 3

Không xoay vòng mật khẩu hoặc khóa truy cập.

Thông tin xác thực nên được thay đổi định kỳ theo chính sách bảo mật.

------------------------------------------------------------------------

# 10. Câu cần nhớ

-   Authentication xác minh danh tính.
-   Authorization xác định quyền.
-   TLS bảo vệ dữ liệu khi truyền.
-   Encryption at Rest bảo vệ dữ liệu khi lưu.
-   Least Privilege là nguyên tắc cốt lõi.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

1.  Authentication là gì?
2.  Authorization là gì?
3.  RBAC là gì?

## Mức 2

Vì sao không nên dùng tài khoản `root` cho ứng dụng?

## Mức 3

Thiết kế chính sách phân quyền cho:

-   Ứng dụng Web.
-   Nhóm Developer.
-   DBA.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Bạn nên chuyển sang chương tiếp theo khi:

-   Hiểu Authentication và Authorization.
-   Biết các nguyên tắc bảo mật cơ bản.
-   Có thể lập một Security Checklist đơn giản.

Chương tiếp theo sẽ học **MongoDB Backup & Restore** -- cách sao lưu,
phục hồi và xây dựng chiến lược bảo vệ dữ liệu trước sự cố.
