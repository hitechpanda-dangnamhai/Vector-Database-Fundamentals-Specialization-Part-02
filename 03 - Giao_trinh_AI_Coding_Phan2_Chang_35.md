# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần II --- Chặng 35

# Multi-Agent Coordination

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao một AI Agent không đủ cho các dự án lớn.
-   Biết các vai trò phổ biến trong hệ thống Multi-Agent.
-   Hiểu cơ chế phối hợp, chia sẻ trạng thái và điều phối công việc.
-   Biết các thách thức khi nhiều Agent cùng làm việc.

------------------------------------------------------------------------

# 2. Vì sao cần nhiều Agent?

Một yêu cầu như:

> "Thêm hệ thống phân quyền cho toàn bộ nền tảng."

bao gồm:

-   Phân tích yêu cầu.
-   Thiết kế kiến trúc.
-   Sửa backend.
-   Sửa frontend.
-   Viết test.
-   Cập nhật tài liệu.

Một Agent làm tất cả sẽ nhanh chóng trở thành nút thắt.

------------------------------------------------------------------------

# 3. Mental Model

Hãy hình dung một nhóm phát triển phần mềm:

-   Project Manager
-   Solution Architect
-   Backend Developer
-   Frontend Developer
-   QA
-   Technical Writer

Multi-Agent mô phỏng mô hình cộng tác này.

------------------------------------------------------------------------

# 4. Các vai trò điển hình

``` text
Planner Agent
      │
      ├── Architect Agent
      ├── Coding Agent
      ├── Test Agent
      ├── Reviewer Agent
      └── Documentation Agent
```

Mỗi Agent có mục tiêu và công cụ riêng.

------------------------------------------------------------------------

# 5. Planner Agent

Nhiệm vụ:

-   Phân tích mục tiêu.
-   Tạo Task Graph.
-   Phân bổ công việc.
-   Theo dõi tiến độ.
-   Điều phối các Agent khác.

Planner thường không trực tiếp sinh mã.

------------------------------------------------------------------------

# 6. Architect Agent

Chịu trách nhiệm:

-   Đánh giá kiến trúc.
-   Kiểm tra Business Rule.
-   Phân tích Dependency.
-   Đề xuất thiết kế.

Đây là lớp giúp hạn chế việc sinh mã phá vỡ kiến trúc.

------------------------------------------------------------------------

# 7. Coding, Review và Test Agent

Coding Agent:

-   Sinh mã.

Reviewer Agent:

-   Kiểm tra chất lượng.
-   Phát hiện lỗi thiết kế.
-   Đề xuất cải tiến.

Test Agent:

-   Sinh Unit Test.
-   Sinh Integration Test.
-   Chạy và phân tích kết quả kiểm thử.

------------------------------------------------------------------------

# 8. Shared Memory

Các Agent cần chia sẻ:

-   Task Graph.
-   Planning.
-   Context.
-   Kết quả trung gian.
-   Quyết định đã được chấp nhận.

Nếu không có Shared Memory, các Agent dễ đưa ra quyết định mâu thuẫn.

------------------------------------------------------------------------

# 9. Agent Communication

Ví dụ:

``` text
Planner
   │
   ▼
Architect
   │
   ▼
Coding
   │
   ▼
Reviewer
   │
   ▼
Test
```

Trong thực tế, nhiều luồng có thể chạy song song và trao đổi thông qua
hàng đợi hoặc bộ nhớ dùng chung.

------------------------------------------------------------------------

# 10. Conflict Resolution

Hai Agent có thể:

-   Đề xuất hai cách triển khai khác nhau.
-   Chỉnh sửa cùng một file.
-   Đưa ra kết luận trái ngược.

Cần có cơ chế:

-   Ưu tiên.
-   Bỏ phiếu.
-   Human Review.
-   Quyết định cuối cùng từ Planner.

------------------------------------------------------------------------

# 11. Best Practices

-   Xác định rõ trách nhiệm từng Agent.
-   Hạn chế chồng chéo nhiệm vụ.
-   Ghi lại quyết định quan trọng.
-   Đồng bộ Shared Memory thường xuyên.
-   Theo dõi hiệu quả của từng Agent.

------------------------------------------------------------------------

# 12. Sai lầm thường gặp

1.  Tạo quá nhiều Agent.
2.  Không có Planner điều phối.
3.  Không chia sẻ trạng thái.
4.  Không xử lý xung đột.
5.  Mọi Agent đều có quyền sửa mọi thứ.

------------------------------------------------------------------------

# 13. Self-check

-   Khi nào nên dùng Multi-Agent?
-   Planner Agent khác Coding Agent ở điểm nào?
-   Thiết kế hệ thống Multi-Agent cho một nền tảng thương mại điện tử.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 36 sẽ trình bày Shared Memory & Knowledge Bus, nơi mọi Agent có
thể trao đổi thông tin thông qua một lớp tri thức và sự kiện thống nhất
thay vì giao tiếp trực tiếp từng cặp.
