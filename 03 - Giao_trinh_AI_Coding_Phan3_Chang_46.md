# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần III --- Chặng 46

# Long-running AI Systems

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu đặc điểm của các hệ thống AI hoạt động trong thời gian dài.
-   Biết cách quản lý trạng thái qua nhiều phiên làm việc.
-   Hiểu Checkpoint, Resume và Recovery.
-   Thiết kế quy trình xử lý có khả năng tiếp tục sau khi bị gián đoạn.

------------------------------------------------------------------------

# 2. Vấn đề

Nhiều tác vụ AI Coding không thể hoàn thành trong vài phút.

Ví dụ:

-   Phân tích toàn bộ monorepo.
-   Refactor hàng nghìn tệp.
-   Di chuyển framework.
-   Sinh và chạy toàn bộ bộ kiểm thử.

Các tác vụ này có thể kéo dài hàng giờ hoặc nhiều ngày.

------------------------------------------------------------------------

# 3. Long-running AI System là gì?

Đây là hệ thống có khả năng:

-   Duy trì trạng thái.
-   Theo dõi tiến độ.
-   Tạm dừng và tiếp tục.
-   Phục hồi sau lỗi.
-   Hoạt động qua nhiều phiên làm việc.

Không phụ thuộc vào một lần suy luận duy nhất.

------------------------------------------------------------------------

# 4. Session Management

Một Session nên lưu:

-   Mục tiêu.
-   Task Graph.
-   Planning.
-   Context hiện tại.
-   Kết quả trung gian.
-   Nhật ký hoạt động.

Điều này cho phép tiếp tục công việc sau khi người dùng quay lại.

------------------------------------------------------------------------

# 5. Persistent State

Một phần trạng thái cần được lưu bền vững.

Ví dụ:

-   Quyết định kiến trúc.
-   Tiến độ.
-   Artifact đã tạo.
-   Kết quả kiểm thử.

Persistent State khác với Working Memory vì tồn tại sau khi phiên kết
thúc.

------------------------------------------------------------------------

# 6. Checkpoint

Checkpoint là ảnh chụp trạng thái tại một thời điểm.

Ví dụ:

``` text
Start
  │
Checkpoint A
  │
Checkpoint B
  │
Checkpoint C
```

Nếu xảy ra lỗi, hệ thống có thể quay lại checkpoint gần nhất.

------------------------------------------------------------------------

# 7. Resume & Recovery

Khi khởi động lại:

1.  Đọc Persistent State.
2.  Khôi phục Session.
3.  Xác định Task còn dang dở.
4.  Đồng bộ Context.
5.  Tiếp tục thực thi.

Không cần thực hiện lại toàn bộ quy trình.

------------------------------------------------------------------------

# 8. Incremental Progress

Thay vì chờ hoàn thành toàn bộ:

-   Lưu kết quả từng bước.
-   Đánh giá từng mốc.
-   Cập nhật tiến độ liên tục.

Điều này giúp giảm rủi ro mất dữ liệu.

------------------------------------------------------------------------

# 9. Failure Handling

Các lỗi thường gặp:

-   Tool thất bại.
-   Hết thời gian.
-   Mất kết nối.
-   Thay đổi mã nguồn.
-   Xung đột khi hợp nhất.

Hệ thống cần xác định lỗi nào có thể tự thử lại và lỗi nào cần con người
can thiệp.

------------------------------------------------------------------------

# 10. Human Interrupt

Người dùng có thể:

-   Tạm dừng.
-   Thay đổi mục tiêu.
-   Chỉnh sửa kế hoạch.
-   Hủy một Task.

Hệ thống cần cập nhật Planning và Task Graph thay vì bỏ toàn bộ tiến độ.

------------------------------------------------------------------------

# 11. Best Practices

-   Lưu trạng thái định kỳ.
-   Thiết kế Checkpoint nhỏ và rõ ràng.
-   Theo dõi tiến độ theo Task.
-   Tách dữ liệu tạm và dữ liệu lâu dài.
-   Có cơ chế Resume đáng tin cậy.

------------------------------------------------------------------------

# 12. Sai lầm thường gặp

1.  Chỉ lưu trạng thái trong RAM.
2.  Không có Checkpoint.
3.  Resume nhưng không đồng bộ Context.
4.  Khởi động lại từ đầu sau mọi lỗi.

------------------------------------------------------------------------

# 13. Self-check

-   Persistent State khác Working Memory ở điểm nào?
-   Khi nào nên tạo Checkpoint?
-   Thiết kế cơ chế Resume cho một AI Refactoring Agent.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 47 sẽ giới thiệu Self-Improving AI Systems: cách hệ thống học từ
phản hồi, kết quả thực thi và lịch sử làm việc để cải thiện hiệu quả
theo thời gian.
