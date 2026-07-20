# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần IV --- Chặng 59

# AI Refactoring Pipeline

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vai trò của Refactoring trong AI Engineering.
-   Phân biệt Refactoring và Bug Fixing.
-   Thiết kế AI Refactoring Pipeline an toàn.
-   Biết cách giảm Technical Debt mà không thay đổi hành vi hệ thống.

------------------------------------------------------------------------

# 2. Refactoring là gì?

Refactoring là quá trình **cải thiện cấu trúc bên trong của mã nguồn mà
không làm thay đổi hành vi bên ngoài**.

Mục tiêu:

-   Dễ đọc.
-   Dễ bảo trì.
-   Dễ mở rộng.
-   Giảm độ phức tạp.

Khác với sửa lỗi, refactoring không nhằm bổ sung chức năng mới.

------------------------------------------------------------------------

# 3. Khi nào cần Refactoring?

Một số dấu hiệu phổ biến:

-   Hàm quá dài.
-   Lớp có quá nhiều trách nhiệm.
-   Mã lặp lại.
-   Phụ thuộc chặt chẽ.
-   Tên biến hoặc hàm khó hiểu.

Các dấu hiệu này thường được gọi là **Code Smells**.

------------------------------------------------------------------------

# 4. Pipeline tham chiếu

``` text
Existing Code
      │
      ▼
Code Smell Detection
      │
      ▼
Technical Debt Analysis
      │
      ▼
Refactoring Planning
      │
      ▼
Incremental Refactoring
      │
      ▼
Validation
      │
      ▼
Regression Test
      │
      ▼
Knowledge Update
```

------------------------------------------------------------------------

# 5. Code Smell Detection

AI có thể hỗ trợ phát hiện:

-   Duplicate Code.
-   Long Method.
-   Large Class.
-   Feature Envy.
-   God Object.
-   Dead Code.

Các dấu hiệu này gợi ý cơ hội refactoring, nhưng không tự động đồng
nghĩa với việc cần thay đổi.

------------------------------------------------------------------------

# 6. Technical Debt Analysis

Technical Debt là chi phí bảo trì phát sinh do các quyết định thiết kế
hoặc triển khai trước đó.

AI có thể hỗ trợ:

-   Xác định khu vực nợ kỹ thuật.
-   Ước lượng tác động.
-   Đề xuất thứ tự ưu tiên xử lý.

Việc ưu tiên vẫn cần cân nhắc mục tiêu kinh doanh và nguồn lực.

------------------------------------------------------------------------

# 7. Refactoring Planning

Trước khi thay đổi mã:

-   Xác định phạm vi.
-   Phân tích phụ thuộc.
-   Lập kế hoạch theo từng bước nhỏ.
-   Xác định tiêu chí hoàn thành.

Planning giúp giảm rủi ro.

------------------------------------------------------------------------

# 8. Incremental Refactoring

Không nên refactor toàn bộ hệ thống trong một lần.

Ví dụ:

``` text
Module A
   │
Validate
   │
Module B
   │
Validate
```

Cách tiếp cận theo từng phần giúp dễ kiểm soát và quay lui khi cần.

------------------------------------------------------------------------

# 9. Validation

Sau mỗi thay đổi:

-   Build.
-   Static Analysis.
-   Unit Test.
-   Integration Test.
-   Review.

Nếu hành vi thay đổi ngoài dự kiến, cần điều tra trước khi tiếp tục.

------------------------------------------------------------------------

# 10. Continuous Refactoring

Refactoring không phải là hoạt động diễn ra một lần.

Có thể tích hợp vào:

-   Pull Request.
-   Sprint.
-   CI/CD.
-   Technical Debt Backlog.

Điều này giúp hệ thống cải thiện dần theo thời gian.

------------------------------------------------------------------------

# 11. Refactoring Metrics

Có thể theo dõi:

-   Cyclomatic Complexity.
-   Maintainability Index.
-   Technical Debt Ratio.
-   Duplicate Code Ratio.
-   Build Success Rate sau Refactoring.

Các chỉ số cần được diễn giải trong bối cảnh của dự án.

------------------------------------------------------------------------

# 12. Best Practices

-   Refactor theo từng bước nhỏ.
-   Luôn có Regression Test.
-   Không trộn Refactoring với thay đổi nghiệp vụ lớn.
-   Theo dõi Metrics trước và sau khi Refactor.
-   Ghi nhận các quyết định kiến trúc quan trọng.

------------------------------------------------------------------------

# 13. Self-check

-   Refactoring khác Bug Fixing ở điểm nào?
-   Vì sao cần Regression Test sau Refactoring?
-   Thiết kế Refactoring Pipeline cho một monolith có nhiều Code Smells.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 60 sẽ trình bày AI Pair Programming: cách lập trình viên và AI
cộng tác hiệu quả trong suốt vòng đời phát triển phần mềm.
