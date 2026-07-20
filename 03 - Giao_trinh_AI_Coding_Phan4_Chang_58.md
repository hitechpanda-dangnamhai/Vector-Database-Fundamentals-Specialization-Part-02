# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần IV --- Chặng 58

# AI Debugging Pipeline

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu quy trình gỡ lỗi với AI.
-   Biết cách phân loại và phân tích lỗi.
-   Hiểu Root Cause Analysis trong AI Engineering.
-   Thiết kế Debugging Pipeline có khả năng lặp và tự kiểm chứng.

------------------------------------------------------------------------

# 2. Vì sao cần Debugging Pipeline?

Không phải mọi lỗi đều xuất phát từ mã nguồn.

Một lỗi có thể đến từ:

-   Requirement.
-   Logic.
-   Cấu hình.
-   Dữ liệu.
-   Hạ tầng.
-   Tích hợp.

Pipeline giúp điều tra có hệ thống thay vì sửa theo cảm tính.

------------------------------------------------------------------------

# 3. Pipeline tham chiếu

``` text
Bug Report
    │
    ▼
Classification
    │
    ▼
Log & Trace Analysis
    │
    ▼
Root Cause Analysis
    │
    ▼
Fix Planning
    │
    ▼
Fix Generation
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

# 4. Bug Classification

Phân loại lỗi giúp chọn chiến lược xử lý.

Ví dụ:

-   Logic Bug.
-   Performance Bug.
-   Security Bug.
-   UI Bug.
-   Configuration Bug.
-   Data Bug.

------------------------------------------------------------------------

# 5. Log & Stack Trace Analysis

AI có thể hỗ trợ:

-   Tóm tắt log.
-   Nhóm lỗi tương tự.
-   Xác định stack trace liên quan.
-   Liên kết lỗi với module nghi ngờ.

Kết quả cần được kiểm chứng bằng dữ liệu thực tế.

------------------------------------------------------------------------

# 6. Root Cause Analysis

Mục tiêu không phải sửa triệu chứng mà là tìm nguyên nhân gốc.

Ví dụ:

``` text
Crash
  │
Null Pointer
  │
Missing Validation
  │
Invalid Business Rule
```

Một bản vá đúng nên xử lý nguyên nhân thay vì chỉ che giấu lỗi.

------------------------------------------------------------------------

# 7. Hypothesis & Fix Planning

AI có thể tạo nhiều giả thuyết:

-   Sai dữ liệu.
-   Sai luồng xử lý.
-   Sai cấu hình.
-   Sai phụ thuộc.

Sau đó lập kế hoạch kiểm chứng từng giả thuyết trước khi sửa.

------------------------------------------------------------------------

# 8. Fix Generation

Sau khi xác định nguyên nhân:

-   Sửa mã.
-   Cập nhật cấu hình.
-   Thêm kiểm tra đầu vào.
-   Cập nhật tài liệu.
-   Thêm kiểm thử.

Không nên chỉ thay đổi mã mà bỏ qua các artifact liên quan.

------------------------------------------------------------------------

# 9. Validation & Regression

Bản sửa cần được xác minh:

-   Build thành công.
-   Unit Test.
-   Integration Test.
-   Regression Test.
-   Review.

Nếu thất bại, quay lại bước phân tích.

------------------------------------------------------------------------

# 10. Feedback & Knowledge Update

Sau mỗi lỗi:

-   Lưu Root Cause.
-   Lưu cách khắc phục.
-   Cập nhật Error Pattern Library.
-   Cập nhật Checklist Review.

Điều này giúp hệ thống cải thiện theo thời gian.

------------------------------------------------------------------------

# 11. Debugging Metrics

Có thể theo dõi:

-   Mean Time to Detect (MTTD).
-   Mean Time to Resolve (MTTR).
-   Tỷ lệ lỗi tái diễn.
-   Số vòng sửa lỗi.
-   Tỷ lệ thành công của bản vá đầu tiên.

------------------------------------------------------------------------

# 12. Best Practices

-   Ưu tiên tìm nguyên nhân gốc.
-   Kiểm chứng mọi giả thuyết.
-   Tự động hóa phân tích log khi phù hợp.
-   Luôn chạy Regression Test sau khi sửa.
-   Ghi nhận bài học từ mỗi lỗi.

------------------------------------------------------------------------

# 13. Self-check

-   Vì sao Root Cause Analysis quan trọng hơn việc chỉ sửa lỗi bề mặt?
-   Khi nào cần Regression Test sau khi sửa?
-   Thiết kế Debugging Pipeline cho một lỗi timeout trong hệ thống
    microservice.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 59 sẽ trình bày AI Refactoring Pipeline: cách AI hỗ trợ cải thiện
cấu trúc mã nguồn, giảm nợ kỹ thuật và nâng cao khả năng bảo trì mà vẫn
giữ nguyên hành vi của hệ thống.
