# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần II --- Chặng 37

# AI Engineering Operating System (AI-EOS)

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu AI Engineering Operating System (AI-EOS) là gì.
-   Biết cách kết nối các thành phần đã học thành một kiến trúc thống
    nhất.
-   Phân biệt AI-EOS với AI Coding Assistant.
-   Hiểu các nguyên tắc thiết kế một nền tảng AI hỗ trợ phát triển phần
    mềm.

------------------------------------------------------------------------

# 2. AI-EOS là gì?

AI-EOS không phải là một hệ điều hành theo nghĩa truyền thống.

Đây là một **lớp điều phối (orchestration layer)** dành cho AI Software
Engineering, chịu trách nhiệm:

-   Quản lý tri thức.
-   Điều phối Agent.
-   Quản lý Context.
-   Lập kế hoạch.
-   Truy xuất dữ liệu.
-   Theo dõi quá trình thực thi.

Có thể xem AI-EOS là "hệ điều hành" của các thành phần AI.

------------------------------------------------------------------------

# 3. Tại sao cần AI-EOS?

Nếu chỉ có:

-   LLM
-   Vector Database
-   Agent

thì hệ thống vẫn thiếu:

-   Quy trình thống nhất.
-   Điều phối.
-   Quản trị tri thức.
-   Theo dõi trạng thái.
-   Khả năng mở rộng.

AI-EOS cung cấp lớp kết nối giữa các thành phần này.

------------------------------------------------------------------------

# 4. Kiến trúc tham chiếu

``` text
Developer
    │
    ▼
Planning Engine
    │
    ▼
Task Graph
    │
    ▼
Retrieval Engine
    │
    ├── Repository Graph
    ├── Graph of Graphs
    ├── AST
    ├── Dependency Graph
    └── Vector Search
    │
    ▼
Knowledge Bus
    │
    ▼
Multi-Agent Runtime
    │
    ▼
LLM
    │
    ▼
Execution & Feedback
```

------------------------------------------------------------------------

# 5. Các thành phần chính

## Planning Layer

-   Goal Analysis
-   Strategy Selection
-   Scheduling

## Knowledge Layer

-   Documentation
-   Business Rules
-   Memory
-   Repository Knowledge

## Retrieval Layer

-   Semantic Retrieval
-   Structural Retrieval
-   Context Assembly

## Agent Layer

-   Planner
-   Architect
-   Coding
-   Reviewer
-   Tester

## Runtime Layer

-   Tool Calling
-   Execution
-   Monitoring

------------------------------------------------------------------------

# 6. Luồng xử lý

``` text
Goal
 ↓
Planning
 ↓
Task Graph
 ↓
Context Retrieval
 ↓
Agent Execution
 ↓
Review
 ↓
Testing
 ↓
Feedback
 ↓
Replanning (nếu cần)
```

AI-EOS vận hành theo vòng lặp thay vì một lần suy luận.

------------------------------------------------------------------------

# 7. Khả năng mở rộng

AI-EOS nên hỗ trợ:

-   Thay LLM mà không đổi toàn hệ thống.
-   Thay Retrieval Engine.
-   Thêm Agent mới.
-   Thêm Tool mới.
-   Thêm nguồn tri thức mới.

Các thành phần nên giao tiếp qua giao diện rõ ràng.

------------------------------------------------------------------------

# 8. Quan sát hệ thống

Theo dõi:

-   Latency.
-   Token Usage.
-   Recall.
-   Precision.
-   Chi phí.
-   Chất lượng mã.
-   Tỷ lệ kiểm thử thành công.

Observability là điều kiện cần để cải tiến hệ thống.

------------------------------------------------------------------------

# 9. Nguyên tắc thiết kế

-   Module hóa.
-   Tách Planning khỏi Execution.
-   Tách Retrieval khỏi LLM.
-   Tách Knowledge khỏi Memory.
-   Hỗ trợ thay thế từng thành phần.

------------------------------------------------------------------------

# 10. Giới hạn

AI-EOS không tự đảm bảo:

-   Chất lượng yêu cầu đầu vào.
-   Chất lượng dữ liệu.
-   Chất lượng mô hình.

Nó là một kiến trúc giúp tổ chức hệ thống tốt hơn, không phải giải pháp
cho mọi vấn đề.

------------------------------------------------------------------------

# 11. Best Practices

-   Bắt đầu với kiến trúc đơn giản.
-   Chỉ thêm thành phần khi có nhu cầu rõ ràng.
-   Benchmark từng lớp.
-   Tự động hóa đánh giá.
-   Thiết kế theo hướng có thể quan sát và mở rộng.

------------------------------------------------------------------------

# 12. Self-check

-   AI-EOS khác AI Coding Assistant ở điểm nào?
-   Vì sao cần tách Retrieval, Planning và Execution?
-   Thiết kế kiến trúc AI-EOS cho một công ty phát triển nhiều sản phẩm.

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Chặng 38 sẽ tập trung vào AI Software Factory: cách nhiều AI-EOS phối
hợp với quy trình DevOps, CI/CD và quản trị dự án để tạo thành dây
chuyền phát triển phần mềm có mức độ tự động hóa cao.
