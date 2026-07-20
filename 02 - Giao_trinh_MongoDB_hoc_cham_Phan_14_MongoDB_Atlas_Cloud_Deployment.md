# Giáo trình MongoDB học chậm

# Phần 14 --- MongoDB Atlas & Cloud Deployment

> Trong thực tế, nhiều doanh nghiệp không tự vận hành MongoDB trên máy
> chủ riêng mà sử dụng **MongoDB Atlas** để giảm chi phí vận hành và
> tăng khả năng mở rộng.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu MongoDB Atlas là gì.
-   Biết cách tạo Cluster.
-   Kết nối ứng dụng với Atlas.
-   Hiểu Auto Scaling, Backup và Monitoring trên Cloud.
-   So sánh Atlas với Self-hosted MongoDB.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Một startup nhỏ cần triển khai MongoDB.

Có hai lựa chọn:

-   Tự cài đặt, cấu hình và vận hành MongoDB.
-   Sử dụng dịch vụ MongoDB Atlas.

Lựa chọn nào phù hợp phụ thuộc vào yêu cầu kỹ thuật, ngân sách và nguồn
lực vận hành.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn cần đi từ Hà Nội vào TP.HCM.

Có hai cách:

-   Tự lái xe (Self-hosted).
-   Đi máy bay (Atlas).

Tự lái giúp bạn kiểm soát mọi thứ nhưng phải tự chịu trách nhiệm bảo
dưỡng, sửa chữa và lập kế hoạch.

Đi máy bay giảm nhiều công việc vận hành nhưng bạn phụ thuộc vào nhà
cung cấp dịch vụ.

------------------------------------------------------------------------

# 4. MongoDB Atlas là gì?

MongoDB Atlas là dịch vụ MongoDB được quản lý hoàn toàn trên nền tảng
đám mây.

Atlas hỗ trợ:

-   Tạo Cluster nhanh.
-   Sao lưu tự động.
-   Monitoring.
-   Auto Scaling.
-   Replication.
-   Sharding.
-   Bảo mật tích hợp.

------------------------------------------------------------------------

# 5. Tạo Cluster

Các bước cơ bản:

1.  Tạo Project.
2.  Tạo Cluster.
3.  Chọn Cloud Provider.
4.  Chọn Region.
5.  Tạo Database User.
6.  Cấu hình IP Access List.
7.  Kết nối ứng dụng.

------------------------------------------------------------------------

# 6. Kết nối ứng dụng

Ví dụ chuỗi kết nối:

``` text
mongodb+srv://username:password@cluster.mongodb.net/mydb
```

Ứng dụng sẽ sử dụng chuỗi kết nối này để truy cập MongoDB Atlas.

------------------------------------------------------------------------

# 7. Auto Scaling

Auto Scaling cho phép Atlas tự động tăng hoặc giảm tài nguyên khi tải
thay đổi.

Lợi ích:

-   Giảm rủi ro quá tải.
-   Tối ưu chi phí.
-   Hạn chế can thiệp thủ công.

------------------------------------------------------------------------

# 8. Monitoring và Backup

Atlas cung cấp sẵn:

-   Dashboard theo dõi hiệu năng.
-   Metrics theo thời gian.
-   Cảnh báo (Alerts).
-   Sao lưu tự động.
-   Khôi phục dữ liệu.

Điều này giúp giảm đáng kể công việc của đội vận hành.

------------------------------------------------------------------------

# 9. Atlas vs Self-hosted

  Tiêu chí   Atlas                       Self-hosted
  ---------- --------------------------- -------------------
  Cài đặt    Dễ                          Tự thực hiện
  Vận hành   Nhà cung cấp                Doanh nghiệp
  Backup     Tích hợp                    Tự xây dựng
  Scaling    Tự động (có thể cấu hình)   Tự thực hiện
  Chi phí    Theo mức sử dụng            Phụ thuộc hạ tầng

------------------------------------------------------------------------

# 10. Sai lầm thường gặp

## Sai lầm 1

Đưa thông tin đăng nhập vào mã nguồn.

Nên sử dụng biến môi trường hoặc hệ thống quản lý bí mật.

## Sai lầm 2

Mở IP Access List cho toàn bộ Internet.

Chỉ nên cấp quyền cho các địa chỉ IP cần thiết.

## Sai lầm 3

Không theo dõi chi phí sử dụng Cloud.

Cần thiết lập cảnh báo và giám sát mức sử dụng tài nguyên.

------------------------------------------------------------------------

# 11. Câu cần nhớ

-   Atlas giúp giảm gánh nặng vận hành.
-   Self-hosted cho phép kiểm soát sâu hơn.
-   Luôn bảo vệ thông tin đăng nhập.
-   Theo dõi cả hiệu năng và chi phí.

------------------------------------------------------------------------

# 12. Self-check

## Mức 1

1.  MongoDB Atlas là gì?
2.  Auto Scaling dùng để làm gì?
3.  Vì sao cần IP Access List?

## Mức 2

So sánh Atlas và Self-hosted.

## Mức 3

Đề xuất giải pháp triển khai MongoDB cho: - Startup 5 người. - Doanh
nghiệp lớn có đội DevOps.

Giải thích lựa chọn của bạn.

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Bạn nên chuyển sang chương tiếp theo khi:

-   Hiểu quy trình triển khai Atlas.
-   Biết ưu và nhược điểm của Atlas.
-   Có thể lựa chọn giữa Atlas và Self-hosted theo từng bối cảnh.

Chương tiếp theo sẽ học **MongoDB Best Practices & Production
Checklist** -- tổng hợp các nguyên tắc quan trọng trước khi đưa MongoDB
vào môi trường thực tế.
