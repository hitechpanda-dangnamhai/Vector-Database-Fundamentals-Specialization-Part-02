# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần IV --- Chặng 52

# AI Software Factory

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu khái niệm AI Software Factory.
-   Phân biệt AI Coding Workflow và Software Factory.
-   Biết cách điều phối nhiều Pipeline và nhiều Agent.
-   Hiểu Artifact Flow và Continuous Validation.
-   Có nền tảng để xây dựng một dây chuyền phát triển phần mềm với AI.

------------------------------------------------------------------------

# 2. Software Factory là gì?

Software Factory là cách tổ chức quá trình phát triển phần mềm như một
dây chuyền sản xuất.

Mỗi công đoạn có:

-   Đầu vào.
-   Đầu ra.
-   Tiêu chí chất lượng.
-   Khả năng đo lường.

AI giúp tự động hóa nhiều công đoạn trong dây chuyền này.

------------------------------------------------------------------------

# 3. Từ Workflow đến Factory

Một Workflow xử lý một nhiệm vụ.

Một Factory quản lý:

-   Nhiều Workflow.
-   Nhiều Agent.
-   Nhiều dự án.
-   Nhiều Artifact.

Factory tập trung vào điều phối ở quy mô lớn.

------------------------------------------------------------------------

# 4. Kiến trúc tham chiếu

``` text
Requirement
      │
      ▼
 Planning Center
      │
      ▼
 Pipeline Orchestrator
      │
 ┌────┼───────────────┐
 ▼    ▼               ▼
Code Review      Testing
 ▼    ▼               ▼
Documentation  Security Scan
      │
      ▼
 Release Pipeline
```

------------------------------------------------------------------------

# 5. Pipeline Orchestration

Pipeline Orchestrator chịu trách nhiệm:

-   Khởi tạo Pipeline.
-   Theo dõi trạng thái.
-   Đồng bộ phụ thuộc.
-   Phân phối công việc.
-   Xử lý lỗi.

Đây là "bộ điều phối" của Factory.

------------------------------------------------------------------------

# 6. Artifact Flow

Artifact có thể gồm:

-   Source Code.
-   Test.
-   Documentation.
-   Build.
-   Report.
-   Release Note.

Mỗi Pipeline tạo hoặc cập nhật các Artifact khác nhau.

------------------------------------------------------------------------

# 7. Parallel Development

Nhiều Agent có thể làm việc đồng thời:

-   Coding Agent.
-   Review Agent.
-   Test Agent.
-   Documentation Agent.

Điều này giúp rút ngắn thời gian hoàn thành nhưng cần cơ chế đồng bộ.

------------------------------------------------------------------------

# 8. Continuous Validation

Sau mỗi bước:

-   Kiểm tra chất lượng.
-   Chạy kiểm thử.
-   Phân tích tĩnh.
-   Đánh giá Security.

Các lỗi được phát hiện sớm thay vì chờ đến cuối quy trình.

------------------------------------------------------------------------

# 9. Human-in-the-Loop

Con người vẫn giữ vai trò:

-   Phê duyệt thiết kế.
-   Quyết định phát hành.
-   Xử lý tình huống đặc biệt.
-   Đánh giá các thay đổi có rủi ro cao.

AI hỗ trợ, không thay thế hoàn toàn.

------------------------------------------------------------------------

# 10. Metrics Dashboard

Factory nên theo dõi:

-   Thời gian hoàn thành.
-   Tỷ lệ lỗi.
-   Tỷ lệ thành công của Agent.
-   Chi phí Token.
-   Chất lượng kiểm thử.

Các chỉ số giúp tối ưu quy trình.

------------------------------------------------------------------------

# 11. Governance

Factory cần:

-   Quyền truy cập.
-   Chính sách triển khai.
-   Kiểm toán.
-   Theo dõi phiên bản.
-   Truy vết Artifact.

Governance giúp hệ thống phù hợp với môi trường doanh nghiệp.

------------------------------------------------------------------------

# 12. Best Practices

-   Chuẩn hóa Pipeline.
-   Tách biệt vai trò Agent.
-   Theo dõi Metrics liên tục.
-   Tự động hóa nhưng vẫn giữ điểm kiểm soát của con người.
-   Thiết kế để mở rộng.

------------------------------------------------------------------------

# 13. Self-check

-   AI Software Factory khác AI Coding Workflow ở điểm nào?
-   Vì sao Artifact Flow quan trọng?
-   Thiết kế Factory cho một dự án microservice.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 53 sẽ trình bày Agent Runtime & Orchestration: cách các AI Agent
được khởi tạo, giao tiếp, phối hợp và kết thúc nhiệm vụ trong một hệ
thống AI Engineering.
