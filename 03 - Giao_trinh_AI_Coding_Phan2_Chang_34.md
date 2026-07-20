# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần II --- Chặng 34

# Planning Engine

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vai trò của Planning Engine trong AI Coding.
-   Phân biệt Planning và Task Decomposition.
-   Biết cách xây dựng kế hoạch thực thi nhiều bước.
-   Hiểu cách Planning Engine phối hợp Retrieval, Memory và Agent.

------------------------------------------------------------------------

# 2. Vì sao cần Planning?

Một yêu cầu như:

> "Thêm tính năng đăng nhập bằng OAuth."

không chỉ là sinh mã.

AI cần quyết định:

-   Làm bước nào trước?
-   Có cần sửa Database không?
-   Có cần đọc tài liệu framework?
-   Có cần cập nhật Test?
-   Có cần thay đổi CI/CD?

Planning giúp AI trả lời các câu hỏi này trước khi bắt đầu.

------------------------------------------------------------------------

# 3. Planning ≠ Task Decomposition

**Task Decomposition**:

-   Chia công việc thành các task nhỏ.

**Planning**:

-   Xác định mục tiêu.
-   Chọn chiến lược.
-   Sắp xếp thứ tự.
-   Quyết định tài nguyên cần dùng.
-   Điều chỉnh kế hoạch khi có thay đổi.

Task Decomposition là một phần của Planning.

------------------------------------------------------------------------

# 4. Mental Model

Giống như một kiến trúc sư.

Kiến trúc sư không bắt đầu bằng việc xây tường.

Họ sẽ:

1.  Hiểu yêu cầu.
2.  Thiết kế tổng thể.
3.  Lập kế hoạch thi công.
4.  Phân bổ nguồn lực.
5.  Theo dõi tiến độ.

Planning Engine đóng vai trò tương tự.

------------------------------------------------------------------------

# 5. Planning Pipeline

``` text
Developer Goal
      │
      ▼
Goal Analysis
      │
      ▼
Task Decomposition
      │
      ▼
Dependency Analysis
      │
      ▼
Strategy Selection
      │
      ▼
Execution Plan
```

------------------------------------------------------------------------

# 6. Strategy Selection

Không phải mọi yêu cầu đều có cùng chiến lược.

Ví dụ:

-   Bug Fix.
-   Refactoring.
-   New Feature.
-   Performance Optimization.
-   Security Patch.

Mỗi loại có pipeline và context khác nhau.

------------------------------------------------------------------------

# 7. Resource Allocation

Planning Engine quyết định:

-   Context nào cần đọc?
-   Graph nào cần mở?
-   Agent nào thực hiện?
-   Tool nào cần gọi?
-   Memory nào cần truy xuất?

Điều này giúp tối ưu chi phí và thời gian.

------------------------------------------------------------------------

# 8. Dynamic Replanning

Trong quá trình thực hiện có thể xuất hiện:

-   Build lỗi.
-   Test thất bại.
-   API thay đổi.
-   Dependency mới.

Planning Engine cần cập nhật kế hoạch thay vì tiếp tục theo lộ trình cũ.

------------------------------------------------------------------------

# 9. Kiến trúc

``` text
Goal
 │
 ▼
Planning Engine
 │
 ├── Retrieval
 ├── Memory
 ├── Tool Calling
 ├── Task Graph
 └── Agent Scheduler
        │
        ▼
 Execution
```

Planning là trung tâm điều phối, không trực tiếp sinh mã.

------------------------------------------------------------------------

# 10. Best Practices

-   Tách Planning khỏi Coding.
-   Lưu kế hoạch dưới dạng có cấu trúc.
-   Đánh giá lại sau mỗi mốc quan trọng.
-   Cho phép thay đổi kế hoạch khi có dữ liệu mới.
-   Ghi lại lý do của các quyết định lớn.

------------------------------------------------------------------------

# 11. Sai lầm thường gặp

1.  Không lập kế hoạch trước khi sinh mã.
2.  Kế hoạch quá chi tiết ngay từ đầu.
3.  Không hỗ trợ cập nhật kế hoạch.
4.  Trộn Planning với Execution.

------------------------------------------------------------------------

# 12. Self-check

-   Planning khác Task Decomposition ở điểm nào?
-   Khi nào cần Dynamic Replanning?
-   Thiết kế Planning Engine cho một dự án microservice có nhiều nhóm
    phát triển.

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Chặng 35 sẽ giới thiệu Multi-Agent Coordination: cách nhiều AI Agent
phối hợp với Planning Engine để cùng phát triển, kiểm thử và đánh giá
một hệ thống phần mềm.
