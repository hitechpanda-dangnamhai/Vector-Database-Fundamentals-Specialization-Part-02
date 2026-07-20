# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần IV --- Chặng 55

# AI Code Generation Pipeline

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu quy trình sinh mã đầu-cuối.
-   Biết vai trò của từng giai đoạn trong Code Generation Pipeline.
-   Phân biệt Code Synthesis và Code Completion.
-   Hiểu cách kết hợp Planning, Context và Validation.

------------------------------------------------------------------------

# 2. Từ Requirement đến Code

Một hệ thống AI Coding không nên chuyển trực tiếp:

``` text
Requirement
    │
    ▼
Source Code
```

Thay vào đó cần nhiều bước trung gian để giảm lỗi và tăng khả năng kiểm
soát.

------------------------------------------------------------------------

# 3. Pipeline tham chiếu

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
Intermediate Representation
      │
      ▼
Context Assembly
      │
      ▼
Prompt Assembly
      │
      ▼
Code Synthesis
      │
      ▼
Validation
      │
      ▼
Build & Test
      │
      ▼
Final Artifact
```

------------------------------------------------------------------------

# 4. Requirement Analysis

Mục tiêu:

-   Làm rõ yêu cầu.
-   Xác định phạm vi.
-   Trích xuất Business Rule.
-   Phát hiện điểm chưa rõ.

Đây là đầu vào cho Planner.

------------------------------------------------------------------------

# 5. Intermediate Representation (IR)

IR là biểu diễn trung gian giúp giảm sự phụ thuộc vào ngôn ngữ tự nhiên.

IR có thể gồm:

-   Feature.
-   Task Graph.
-   API Contract.
-   Data Model.
-   Acceptance Criteria.

LLM sinh mã từ IR ổn định hơn so với từ yêu cầu thô.

------------------------------------------------------------------------

# 6. Context & Prompt Assembly

Pipeline cần:

-   Thu thập mã liên quan.
-   Lấy Business Rule.
-   Lấy tài liệu.
-   Áp dụng Context Budget.
-   Ghép Prompt theo mục tiêu.

Prompt là kết quả của quá trình xây dựng context, không chỉ là văn bản
người dùng nhập.

------------------------------------------------------------------------

# 7. Code Synthesis

Code Synthesis bao gồm:

-   Tạo tệp mới.
-   Sửa mã hiện có.
-   Sinh Test.
-   Sinh Migration.
-   Sinh Documentation.

Không chỉ tập trung vào một đoạn mã đơn lẻ.

------------------------------------------------------------------------

# 8. Incremental Generation

Thay vì sinh toàn bộ dự án:

``` text
Task 1 → Validate
Task 2 → Validate
Task 3 → Validate
```

Sinh mã theo từng bước giúp dễ kiểm soát và giảm lỗi tích lũy.

------------------------------------------------------------------------

# 9. Validation

Sau khi sinh mã:

-   Static Analysis.
-   Lint.
-   Compile.
-   Unit Test.
-   Security Scan.
-   Architecture Rule Check.

Validation là một phần của pipeline, không phải bước tùy chọn.

------------------------------------------------------------------------

# 10. Self Review

Agent có thể tự đánh giá:

-   Có thiếu yêu cầu?
-   Có vi phạm Business Rule?
-   Có thể đơn giản hơn?
-   Có tạo lỗi mới không?

Nếu cần, quay lại bước Code Synthesis.

------------------------------------------------------------------------

# 11. Metrics

Nên đo:

-   Compile Success Rate.
-   Test Pass Rate.
-   Defect Density.
-   Token Cost.
-   Iteration Count.
-   Review Success Rate.

Các chỉ số này giúp tối ưu pipeline theo thời gian.

------------------------------------------------------------------------

# 12. Best Practices

-   Dùng IR trước khi sinh mã.
-   Sinh mã theo từng Increment.
-   Tích hợp Validation tự động.
-   Theo dõi Metrics.
-   Cho phép Refinement nhiều vòng.

------------------------------------------------------------------------

# 13. Self-check

-   Vì sao cần Intermediate Representation?
-   Prompt Assembly khác Prompt viết tay như thế nào?
-   Thiết kế Pipeline sinh mã cho một REST API.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 56 sẽ trình bày AI Code Review Pipeline: cách xây dựng quy trình
đánh giá mã nguồn tự động với AI và con người cùng phối hợp.
