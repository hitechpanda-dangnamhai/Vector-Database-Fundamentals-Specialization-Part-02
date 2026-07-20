# Giáo trình MongoDB học chậm

# Phần 12 --- Backup & Restore

> Replication giúp hệ thống tiếp tục hoạt động khi một node gặp sự cố.
> Tuy nhiên, nếu dữ liệu bị xóa nhầm hoặc bị mã độc tấn công thì
> Replication cũng sẽ sao chép lỗi đó. Vì vậy **Backup** là lớp bảo vệ
> không thể thiếu.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu sự khác nhau giữa Backup và Replication.
-   Biết các chiến lược sao lưu phổ biến.
-   Sử dụng `mongodump` và `mongorestore`.
-   Hiểu Point-in-Time Recovery (PITR).
-   Xây dựng chiến lược sao lưu cho production.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Một lập trình viên vô tình chạy:

``` javascript
db.users.deleteMany({})
```

Replica Set sẽ nhanh chóng đồng bộ thao tác này sang các Secondary.

Kết quả: **mọi bản sao đều mất dữ liệu**.

Nếu không có Backup, việc khôi phục gần như không thể.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn đang viết luận văn.

-   Replication giống như đồng bộ tài liệu giữa nhiều máy tính.
-   Backup giống như lưu một bản chụp theo từng ngày.

Nếu bạn vô tình xóa tài liệu hôm nay, chỉ Backup của hôm qua mới giúp
bạn lấy lại.

------------------------------------------------------------------------

# 4. Backup là gì?

Backup là bản sao dữ liệu được lưu độc lập với hệ thống đang vận hành.

Mục tiêu:

-   Khôi phục sau lỗi.
-   Phòng chống xóa nhầm.
-   Đáp ứng yêu cầu tuân thủ và kiểm toán.

------------------------------------------------------------------------

# 5. Các chiến lược Backup

## Full Backup

Sao lưu toàn bộ dữ liệu.

Ưu điểm:

-   Dễ khôi phục.

Nhược điểm:

-   Tốn thời gian và dung lượng.

## Incremental Backup

Chỉ sao lưu phần thay đổi kể từ lần sao lưu trước.

Ưu điểm:

-   Nhanh.
-   Tiết kiệm dung lượng.

Nhược điểm:

-   Phục hồi phức tạp hơn.

------------------------------------------------------------------------

# 6. Mongodump và Mongorestore

Sao lưu:

``` bash
mongodump --db school --out ./backup
```

Khôi phục:

``` bash
mongorestore ./backup
```

Đây là hai công cụ cơ bản để sao lưu và phục hồi dữ liệu MongoDB.

------------------------------------------------------------------------

# 7. Point-in-Time Recovery (PITR)

PITR cho phép phục hồi dữ liệu về **một thời điểm cụ thể**.

Ví dụ:

-   09:00 dữ liệu đúng.
-   09:15 xóa nhầm.
-   10:00 phát hiện lỗi.

PITR có thể phục hồi về trạng thái lúc 09:14 thay vì chỉ về bản backup
gần nhất.

------------------------------------------------------------------------

# 8. Disaster Recovery

Một kế hoạch Disaster Recovery nên trả lời:

-   Backup được lưu ở đâu?
-   Bao lâu sao lưu một lần?
-   Ai chịu trách nhiệm phục hồi?
-   Mất bao lâu để hệ thống hoạt động trở lại?

Hai khái niệm quan trọng:

-   **RPO (Recovery Point Objective):** chấp nhận mất bao nhiêu dữ liệu.
-   **RTO (Recovery Time Objective):** cần bao lâu để khôi phục dịch vụ.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

## Sai lầm 1

Cho rằng Replication thay thế Backup.

Không đúng.

## Sai lầm 2

Có Backup nhưng chưa từng kiểm tra khả năng Restore.

Một Backup không thể khôi phục gần như vô giá trị.

## Sai lầm 3

Lưu Backup trên cùng máy chủ với dữ liệu gốc.

Nếu máy chủ hỏng hoàn toàn, cả dữ liệu và Backup đều mất.

------------------------------------------------------------------------

# 10. Câu cần nhớ

-   Backup và Replication phục vụ hai mục đích khác nhau.
-   Luôn kiểm thử quy trình Restore.
-   Backup nên được lưu ở vị trí độc lập.
-   Xác định rõ RPO và RTO.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

1.  Backup khác Replication ở điểm nào?
2.  `mongodump` dùng để làm gì?
3.  `mongorestore` dùng để làm gì?

## Mức 2

Giải thích RPO và RTO bằng ví dụ.

## Mức 3

Thiết kế chiến lược sao lưu cho hệ thống thương mại điện tử có dữ liệu
thay đổi liên tục.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Bạn nên chuyển sang chương tiếp theo khi:

-   Phân biệt Backup và Replication.
-   Biết quy trình sao lưu và phục hồi cơ bản.
-   Hiểu vai trò của RPO, RTO và PITR.

Chương tiếp theo sẽ học **Monitoring & Performance Tuning** -- cách giám
sát, phát hiện nút thắt và tối ưu MongoDB trong môi trường production.
