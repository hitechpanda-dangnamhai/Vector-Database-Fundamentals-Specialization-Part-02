# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần IV --- Chặng 54

# AI Planning Patterns

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu các mẫu lập kế hoạch phổ biến trong AI Engineering.
-   Biết khi nào nên dùng từng Planning Pattern.
-   Thiết kế Planning phù hợp với AI Coding và Multi-Agent.
-   Nhận biết các anti-pattern trong lập kế hoạch.

------------------------------------------------------------------------

# 2. Vì sao cần Planning Pattern?

Không có một chiến lược Planning phù hợp cho mọi bài toán.

Ví dụ:

-   Sửa một bug nhỏ.
-   Thiết kế kiến trúc mới.
-   Refactor toàn bộ monorepo.

Mỗi nhiệm vụ cần một cách lập kế hoạch khác nhau.

------------------------------------------------------------------------

# 3. Sequential Planning

Đây là mẫu đơn giản nhất.

``` text
Task A
  │
Task B
  │
Task C
```

Ưu điểm:

-   Dễ triển khai.
-   Dễ theo dõi.

Hạn chế:

-   Khó tận dụng xử lý song song.

------------------------------------------------------------------------

# 4. Hierarchical Planning

Bài toán lớn được chia thành nhiều cấp.

``` text
Goal
 │
 ├── Feature A
 │     ├── Task A1
 │     └── Task A2
 │
 └── Feature B
       ├── Task B1
       └── Task B2
```

Đây là mẫu rất phù hợp với các dự án phần mềm lớn.

------------------------------------------------------------------------

# 5. Goal Decomposition

Thay vì lập kế hoạch theo trình tự, hệ thống phân rã mục tiêu thành các
mục tiêu con có thể đo lường.

Ví dụ:

-   Xây dựng hệ thống đăng nhập.
-   Thiết kế API.
-   Viết kiểm thử.
-   Tài liệu hóa.

------------------------------------------------------------------------

# 6. Dependency-aware Planning

Một số Task chỉ có thể bắt đầu khi Task khác hoàn thành.

Ví dụ:

-   Chỉ sinh Migration sau khi Schema được xác nhận.
-   Chỉ chạy Integration Test sau khi Build thành công.

Planner cần nhận biết các quan hệ phụ thuộc này.

------------------------------------------------------------------------

# 7. Adaptive Planning

Trong quá trình thực hiện:

-   Requirement có thể thay đổi.
-   Context có thể được cập nhật.
-   Agent có thể thất bại.

Planner cần điều chỉnh kế hoạch thay vì giữ nguyên từ đầu đến cuối.

------------------------------------------------------------------------

# 8. Replanning

Nếu kế hoạch ban đầu không còn phù hợp:

``` text
Plan V1
   │
Execution
   │
Unexpected Event
   │
Replan
   │
Plan V2
```

Replanning giúp hệ thống thích nghi với thay đổi.

------------------------------------------------------------------------

# 9. Planning under Uncertainty

Không phải lúc nào cũng có đầy đủ thông tin.

Chiến lược thường dùng:

-   Thực hiện bước an toàn trước.
-   Thu thập thêm dữ liệu.
-   Trì hoãn các quyết định rủi ro cao.

------------------------------------------------------------------------

# 10. Hybrid Planning

Trong thực tế, nhiều hệ thống kết hợp:

-   Hierarchical Planning.
-   Dependency-aware Planning.
-   Adaptive Planning.
-   Replanning.

Việc kết hợp giúp tận dụng ưu điểm của từng mẫu.

------------------------------------------------------------------------

# 11. Planning Anti-patterns

Một số sai lầm phổ biến:

-   Lập kế hoạch quá chi tiết ngay từ đầu.
-   Không cập nhật khi Requirement thay đổi.
-   Bỏ qua phụ thuộc giữa các Task.
-   Không có tiêu chí hoàn thành rõ ràng.

------------------------------------------------------------------------

# 12. Best Practices

-   Bắt đầu từ Goal.
-   Chia nhỏ theo cấp.
-   Theo dõi Dependency.
-   Cho phép Replanning.
-   Đo tiến độ theo Task và Milestone.

------------------------------------------------------------------------

# 13. Self-check

-   Khi nào nên dùng Hierarchical Planning?
-   Adaptive Planning khác Replanning như thế nào?
-   Thiết kế Planning cho một dự án chuyển đổi từ monolith sang
    microservice.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 55 sẽ trình bày AI Code Generation Pipeline: cách tổ chức toàn bộ
quy trình sinh mã từ Requirement đến mã nguồn có thể chạy được.
