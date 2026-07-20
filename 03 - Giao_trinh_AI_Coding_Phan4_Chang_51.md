# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần IV --- Chặng 51

# AI Coding Workflow

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu một AI Coding Workflow hoàn chỉnh.
-   Biết vai trò của từng giai đoạn trong quy trình.
-   Hiểu cách Context, Planning, Retrieval và Agent phối hợp.
-   Có nền tảng để triển khai một AI Software Factory.

------------------------------------------------------------------------

# 2. Vì sao cần Workflow?

Một LLM có thể sinh mã.

Nhưng một dự án phần mềm cần nhiều hơn:

-   Hiểu yêu cầu.
-   Lập kế hoạch.
-   Viết mã.
-   Kiểm thử.
-   Đánh giá.
-   Triển khai.

Workflow giúp chuẩn hóa toàn bộ quá trình.

------------------------------------------------------------------------

# 3. Quy trình tổng quát

``` text
Requirement
      │
      ▼
Requirement Analysis
      │
      ▼
Planning
      │
      ▼
Context Assembly
      │
      ▼
Retrieval
      │
      ▼
Code Generation
      │
      ▼
Review
      │
      ▼
Testing
      │
      ▼
Refinement
      │
      ▼
Delivery
```

------------------------------------------------------------------------

# 4. Requirement Analysis

Đầu vào có thể là:

-   User Story.
-   Tài liệu nghiệp vụ.
-   Bug Report.
-   Feature Request.

Mục tiêu là chuyển yêu cầu thành các nhiệm vụ có thể thực thi.

------------------------------------------------------------------------

# 5. Planning

Planning tạo:

-   Task Graph.
-   Thứ tự thực hiện.
-   Phụ thuộc giữa các Task.
-   Tiêu chí hoàn thành.

Planning tốt giúp giảm số lần sửa đổi sau này.

------------------------------------------------------------------------

# 6. Context Assembly

Trước khi gọi LLM, hệ thống cần:

-   Thu thập tài liệu liên quan.
-   Lấy Business Rule.
-   Truy xuất mã nguồn.
-   Áp dụng Context Budget.

Đây là bước quyết định chất lượng đầu vào.

------------------------------------------------------------------------

# 7. Code Generation

Agent sinh:

-   Code.
-   Test.
-   Documentation.
-   Migration.
-   Configuration.

Không nên chỉ sinh mã mà bỏ qua các artifact liên quan.

------------------------------------------------------------------------

# 8. Review & Testing

Sau khi sinh mã:

-   Static Analysis.
-   Code Review.
-   Unit Test.
-   Integration Test.

Kết quả được phản hồi về Planner nếu cần chỉnh sửa.

------------------------------------------------------------------------

# 9. Refinement Loop

Nếu phát hiện lỗi:

``` text
Review
   │
Issue
   │
Planning
   │
Generate
   │
Test
```

Workflow lặp lại cho đến khi đạt tiêu chí chất lượng.

------------------------------------------------------------------------

# 10. Delivery

Đầu ra có thể gồm:

-   Source Code.
-   Test Report.
-   Documentation.
-   Release Note.

Mỗi artifact nên có khả năng truy vết về Requirement ban đầu.

------------------------------------------------------------------------

# 11. Best Practices

-   Chuẩn hóa từng bước.
-   Đo Metrics cho từng giai đoạn.
-   Giữ Workflow dạng module.
-   Tự động hóa khi phù hợp.
-   Luôn có bước đánh giá chất lượng.

------------------------------------------------------------------------

# 12. Sai lầm thường gặp

1.  Bỏ qua bước Planning.
2.  Dùng cùng Context cho mọi Task.
3.  Không kiểm thử tự động.
4.  Không ghi nhận kết quả của từng vòng lặp.

------------------------------------------------------------------------

# 13. Self-check

-   Vì sao Workflow quan trọng hơn một Prompt đơn lẻ?
-   Planning ảnh hưởng thế nào đến Code Generation?
-   Thiết kế Workflow cho tính năng "Đăng nhập bằng OAuth".

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 52 sẽ trình bày AI Software Factory: cách mở rộng AI Coding
Workflow thành một dây chuyền phát triển phần mềm với nhiều Agent và
nhiều pipeline hoạt động đồng thời.
