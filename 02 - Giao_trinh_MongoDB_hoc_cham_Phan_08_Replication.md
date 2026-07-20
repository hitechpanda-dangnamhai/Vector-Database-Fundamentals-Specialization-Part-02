# Giáo trình MongoDB học chậm

# Phần 08 --- Replication (Sao chép dữ liệu)

> Khi hệ thống có hàng triệu người dùng, việc chỉ lưu dữ liệu trên một
> máy chủ là rất rủi ro. Replication giúp MongoDB duy trì hoạt động ngay
> cả khi một máy gặp sự cố.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Replication là gì.
-   Biết Replica Set hoạt động như thế nào.
-   Phân biệt Primary và Secondary.
-   Hiểu Failover.
-   Biết vì sao Replication giúp tăng tính sẵn sàng (High Availability).

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Giả sử ứng dụng của bạn chỉ có **một máy chủ MongoDB**.

    Client
       │
       ▼
    MongoDB Server

Nếu máy chủ này:

-   Mất điện.
-   Hỏng ổ cứng.
-   Lỗi hệ điều hành.
-   Bị ngắt kết nối mạng.

→ Toàn bộ ứng dụng sẽ không thể đọc hoặc ghi dữ liệu.

Đây là **Single Point of Failure (SPOF)**.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng một thư viện chỉ có **một bản gốc** của cuốn sách.

Nếu cuốn sách bị mất, mọi người đều không thể đọc.

Giải pháp là tạo nhiều bản sao.

Nếu một bản bị hỏng, vẫn còn các bản khác.

Replica Set cũng hoạt động theo ý tưởng này.

------------------------------------------------------------------------

# 4. Replication là gì?

Replication là quá trình sao chép dữ liệu từ một máy chủ MongoDB sang
một hoặc nhiều máy chủ khác.

Mục tiêu:

-   Tăng độ tin cậy.
-   Tăng khả năng chịu lỗi.
-   Giảm nguy cơ mất dữ liệu.

------------------------------------------------------------------------

# 5. Replica Set

Replica Set là nhóm nhiều MongoDB Server cùng lưu một tập dữ liệu.

Ví dụ:

``` text
             Client
                │
                ▼
          Primary Node
           /          \
          ▼            ▼
 Secondary Node   Secondary Node
```

Thông thường:

-   Chỉ Primary nhận thao tác ghi.
-   Secondary sao chép dữ liệu từ Primary.
-   Có thể cấu hình đọc từ Secondary trong một số trường hợp.

------------------------------------------------------------------------

# 6. Primary và Secondary

## Primary

-   Nhận Insert.
-   Nhận Update.
-   Nhận Delete.
-   Ghi dữ liệu đầu tiên.

## Secondary

-   Đồng bộ dữ liệu từ Primary.
-   Có thể phục vụ truy vấn đọc nếu cấu hình cho phép.
-   Sẵn sàng thay thế Primary khi cần.

------------------------------------------------------------------------

# 7. Failover

Giả sử Primary gặp sự cố.

Replica Set sẽ tổ chức một quá trình **Election** để chọn một Secondary
trở thành Primary mới.

    Primary (Down)

    ↓

    Election

    ↓

    Secondary A

    ↓

    Primary mới

Quá trình này diễn ra tự động, giúp ứng dụng tiếp tục hoạt động sau một
khoảng thời gian ngắn.

------------------------------------------------------------------------

# 8. Lợi ích của Replication

-   Tăng High Availability.
-   Giảm thời gian gián đoạn.
-   Hỗ trợ sao lưu.
-   Có thể phân tán tải đọc.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

## Sai lầm 1

Cho rằng Replication giúp tăng tốc ghi dữ liệu.

Thực tế thao tác ghi vẫn chủ yếu diễn ra trên Primary.

## Sai lầm 2

Nhầm Replication với Backup.

Replication giúp duy trì dịch vụ hoạt động, nhưng nếu dữ liệu bị xóa
nhầm trên Primary thì thay đổi đó cũng sẽ được sao chép sang Secondary.

## Sai lầm 3

Nghĩ rằng Secondary luôn có dữ liệu tức thời.

Việc đồng bộ có thể có độ trễ nhỏ (Replication Lag).

------------------------------------------------------------------------

# 10. Câu cần nhớ

-   Replication giúp tăng khả năng chịu lỗi.
-   Replica Set gồm Primary và một hoặc nhiều Secondary.
-   Primary xử lý ghi dữ liệu.
-   Secondary sao chép dữ liệu.
-   Failover diễn ra tự động khi Primary gặp sự cố.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

1.  Replication là gì?
2.  Replica Set là gì?
3.  Vai trò của Primary?

## Mức 2

Giải thích quá trình Failover bằng lời của bạn.

## Mức 3

Thiết kế Replica Set gồm 1 Primary và 2 Secondary, mô tả điều gì xảy ra
khi Primary bị tắt.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Bạn nên chuyển sang chương tiếp theo khi:

-   Hiểu vì sao một máy chủ là rủi ro.
-   Phân biệt Primary và Secondary.
-   Giải thích được Failover.

Chương tiếp theo sẽ học **Sharding** -- kỹ thuật chia nhỏ dữ liệu để mở
rộng hệ thống theo chiều ngang (Horizontal Scaling).
