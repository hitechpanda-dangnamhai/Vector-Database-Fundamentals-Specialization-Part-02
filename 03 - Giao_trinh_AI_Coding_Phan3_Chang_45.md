# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần III --- Chặng 45

# Adaptive Context

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao Context không nên cố định.
-   Biết cách xây dựng Adaptive Context.
-   Phân biệt Context Budget và Context Window.
-   Hiểu Context Prioritization, Pruning và Refresh.
-   Biết cách kết hợp Adaptive Context với Planning và Memory.

------------------------------------------------------------------------

# 2. Vấn đề

Một hệ thống AI Coding có thể phải xử lý:

-   Bug nhỏ.
-   Refactoring.
-   Thiết kế kiến trúc.
-   Phân tích bảo mật.

Mỗi nhiệm vụ cần lượng thông tin khác nhau.

Nếu luôn dùng cùng một lượng context, hệ thống sẽ lãng phí tài nguyên
hoặc thiếu thông tin.

------------------------------------------------------------------------

# 3. Adaptive Context là gì?

Adaptive Context là chiến lược điều chỉnh:

-   Loại context.
-   Lượng context.
-   Thứ tự ưu tiên.

theo mục tiêu và trạng thái hiện tại của nhiệm vụ.

Mục tiêu là cung cấp **đủ và phù hợp**, không phải **nhiều nhất**.

------------------------------------------------------------------------

# 4. Context Window và Context Budget

## Context Window

Là giới hạn mà mô hình có thể xử lý trong một lần suy luận.

## Context Budget

Là lượng context mà hệ thống **quyết định sử dụng**.

Budget thường nhỏ hơn Context Window để dành chỗ cho:

-   Prompt.
-   Tool Output.
-   Kết quả suy luận.

------------------------------------------------------------------------

# 5. Context Prioritization

Không phải mọi tài liệu đều quan trọng như nhau.

Ví dụ thứ tự ưu tiên:

1.  Task hiện tại.
2.  Business Rule liên quan.
3.  API và Schema.
4.  Module phụ thuộc.
5.  Tài liệu tham khảo.

Ưu tiên đúng giúp tăng chất lượng mà không tăng token.

------------------------------------------------------------------------

# 6. Context Pruning

Pruning là loại bỏ phần không còn cần thiết.

Ví dụ:

-   Log cũ.
-   Kết quả trung gian.
-   Đoạn mã không liên quan.
-   Tài liệu trùng lặp.

Pruning cần thận trọng để tránh mất thông tin quan trọng.

------------------------------------------------------------------------

# 7. Context Refresh

Trong quá trình làm việc:

-   Code thay đổi.
-   Business Rule cập nhật.
-   Test mới được tạo.

Context cần được làm mới thay vì giữ nguyên từ đầu đến cuối.

------------------------------------------------------------------------

# 8. Adaptive Pipeline

``` text
Developer Goal
      │
      ▼
Planning
      │
      ▼
Retrieval
      │
      ▼
Prioritize
      │
      ▼
Prune
      │
      ▼
Assemble Context
      │
      ▼
LLM
      │
      ▼
Refresh (nếu cần)
```

------------------------------------------------------------------------

# 9. Kết hợp với Hierarchical Memory

Adaptive Context có thể lấy dữ liệu từ:

-   Working Memory.
-   Episodic Memory.
-   Semantic Memory.
-   Long-term Memory.

Memory Router giúp chọn tầng phù hợp trước khi xây dựng context.

------------------------------------------------------------------------

# 10. Kết hợp với Multi-Agent

Mỗi Agent có thể có Context Budget riêng.

Ví dụ:

-   Planner cần Business Rule.
-   Coding Agent cần Code.
-   Reviewer cần Diff và Test.
-   Documentation Agent cần Specification.

Điều này giúp giảm chi phí và tăng tính chuyên biệt.

------------------------------------------------------------------------

# 11. Best Practices

-   Thiết kế Context Budget rõ ràng.
-   Đánh giá chất lượng context thay vì chỉ số lượng.
-   Làm mới context khi có thay đổi quan trọng.
-   Ghi nhận nguồn gốc của từng phần context.
-   Theo dõi hiệu quả bằng Metrics.

------------------------------------------------------------------------

# 12. Sai lầm thường gặp

1.  Luôn dùng tối đa Context Window.
2.  Không loại bỏ thông tin lỗi thời.
3.  Dùng cùng một context cho mọi Agent.
4.  Không theo dõi hiệu quả của chiến lược context.

------------------------------------------------------------------------

# 13. Self-check

-   Context Budget khác Context Window như thế nào?
-   Vì sao cần Context Refresh?
-   Thiết kế Adaptive Context cho một tác vụ sửa lỗi trong hệ thống
    microservice.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 46 sẽ giới thiệu Long-running AI Systems: cách xây dựng các hệ
thống AI có thể làm việc liên tục trong nhiều giờ hoặc nhiều ngày mà vẫn
duy trì trạng thái và chất lượng.
