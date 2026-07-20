# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần IV --- Chặng 56

# AI Code Review Pipeline

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu quy trình đánh giá mã nguồn với AI.
-   Biết cách kết hợp AI và lập trình viên trong Code Review.
-   Thiết kế Review Pipeline có khả năng mở rộng.
-   Xây dựng Checklist và Metrics cho Code Review.

------------------------------------------------------------------------

# 2. Vì sao cần Code Review?

Code Generation không đảm bảo:

-   Mã đúng.
-   Mã an toàn.
-   Mã dễ bảo trì.

Code Review là lớp kiểm soát chất lượng trước khi tích hợp.

------------------------------------------------------------------------

# 3. Review Pipeline

``` text
Generated Code
      │
      ▼
Static Analysis
      │
      ▼
Architecture Review
      │
      ▼
Security Review
      │
      ▼
Business Rule Review
      │
      ▼
Human Review
      │
      ▼
Merge Decision
```

------------------------------------------------------------------------

# 4. Static Analysis

Các bước đầu tiên thường gồm:

-   Lint.
-   Format.
-   Kiểm tra kiểu dữ liệu.
-   Phát hiện mã chết.
-   Kiểm tra quy ước đặt tên.

Các kiểm tra này có thể được tự động hóa.

------------------------------------------------------------------------

# 5. Architecture Review

AI có thể kiểm tra:

-   Vi phạm kiến trúc.
-   Phụ thuộc không mong muốn.
-   Tầng truy cập dữ liệu.
-   Boundary giữa các module.

Mục tiêu là bảo vệ cấu trúc dài hạn của hệ thống.

------------------------------------------------------------------------

# 6. Security Review

Một số nội dung cần đánh giá:

-   Injection.
-   Xử lý dữ liệu đầu vào.
-   Quản lý bí mật.
-   Kiểm soát truy cập.
-   Ghi log phù hợp.

AI chỉ nên hỗ trợ phát hiện dấu hiệu rủi ro; các vấn đề quan trọng vẫn
cần được xác minh.

------------------------------------------------------------------------

# 7. Business Rule Review

Ngoài mã nguồn, cần xem xét:

-   Có đáp ứng yêu cầu nghiệp vụ?
-   Có thiếu Acceptance Criteria?
-   Có thay đổi hành vi ngoài dự kiến?

Đây là bước mà chỉ kiểm thử kỹ thuật thường không bao quát hết.

------------------------------------------------------------------------

# 8. Human-in-the-Loop

Con người vẫn chịu trách nhiệm với các quyết định:

-   Chấp nhận.
-   Yêu cầu sửa đổi.
-   Từ chối.
-   Phê duyệt phát hành.

AI đóng vai trò trợ lý, không thay thế hoàn toàn người đánh giá.

------------------------------------------------------------------------

# 9. Feedback Loop

``` text
Review
   │
Feedback
   │
Planner
   │
Generate
   │
Review Again
```

Quy trình lặp lại cho đến khi đạt tiêu chí chất lượng.

------------------------------------------------------------------------

# 10. Review Checklist

Ví dụ:

-   Đúng yêu cầu?
-   Đúng kiến trúc?
-   Đủ kiểm thử?
-   Không tạo lỗi bảo mật phổ biến?
-   Có tài liệu cần thiết?

Checklist giúp việc đánh giá nhất quán hơn.

------------------------------------------------------------------------

# 11. Review Metrics

Có thể theo dõi:

-   Review Pass Rate.
-   Defect Density.
-   Thời gian review.
-   Tỷ lệ sửa lại.
-   Số vòng lặp.

Metrics giúp cải thiện quy trình theo thời gian.

------------------------------------------------------------------------

# 12. Best Practices

-   Tự động hóa các kiểm tra lặp lại.
-   Chuẩn hóa checklist.
-   Kết hợp AI và con người.
-   Ghi lại phản hồi để cải thiện pipeline.
-   Đo lường chất lượng sau mỗi lần thay đổi.

------------------------------------------------------------------------

# 13. Self-check

-   Static Analysis khác Code Review ở điểm nào?
-   Vì sao cần Business Rule Review?
-   Thiết kế Review Pipeline cho một Pull Request lớn.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 57 sẽ trình bày AI Testing Pipeline: cách AI hỗ trợ tạo, thực thi
và phân tích kiểm thử nhằm nâng cao chất lượng phần mềm.
