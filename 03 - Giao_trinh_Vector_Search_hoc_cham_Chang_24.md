# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 24

# Chặng 24 --- Memory Architecture cho AI Agent

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu các loại Memory trong AI Agent.
-   Phân biệt Short-term, Long-term, Episodic và Semantic Memory.
-   Hiểu vai trò của Vector Database trong việc lưu trữ Memory.
-   Biết cách thiết kế hệ thống Memory có khả năng mở rộng.

------------------------------------------------------------------------

# 2. Vì sao AI Agent cần Memory?

Nếu Agent không có Memory:

-   Mỗi yêu cầu đều bắt đầu từ đầu.
-   Không nhớ các bước đã thực hiện.
-   Không học từ các tương tác trước.

Memory giúp Agent duy trì ngữ cảnh và tái sử dụng kiến thức.

------------------------------------------------------------------------

# 3. Mental Model

Hãy so sánh với con người.

Bạn có:

-   Trí nhớ ngắn hạn.
-   Trí nhớ dài hạn.
-   Ký ức về các sự kiện.
-   Kiến thức chung.

Một AI Agent mạnh cũng cần các lớp Memory tương tự.

------------------------------------------------------------------------

# 4. Short-term Memory

Lưu thông tin phục vụ tác vụ hiện tại.

Ví dụ:

-   Các bước đã thực hiện.
-   Kết quả truy xuất gần nhất.
-   Context của cuộc hội thoại.

Thông thường chỉ tồn tại trong thời gian ngắn.

------------------------------------------------------------------------

# 5. Long-term Memory

Lưu các thông tin có giá trị lâu dài.

Ví dụ:

-   Hồ sơ người dùng.
-   Kiến thức đã học.
-   Các quy tắc nghiệp vụ.
-   Cấu hình hệ thống.

Thường được lưu trong cơ sở dữ liệu hoặc Vector Database.

------------------------------------------------------------------------

# 6. Episodic Memory

Lưu các sự kiện đã xảy ra.

Ví dụ:

-   Người dùng đã hỏi gì.
-   Agent đã thực hiện những bước nào.
-   Kết quả cuối cùng ra sao.

Giúp Agent tham chiếu lại lịch sử hành động.

------------------------------------------------------------------------

# 7. Semantic Memory

Lưu kiến thức tổng quát.

Ví dụ:

-   HNSW là gì.
-   MongoDB Atlas hỗ trợ Vector Search.
-   Embedding dùng để biểu diễn ngữ nghĩa.

Đây là loại Memory gần với tri thức nền.

------------------------------------------------------------------------

# 8. Working Memory

Working Memory là vùng làm việc tạm thời.

Ví dụ:

-   Kết quả từ nhiều Tool.
-   Các giả thuyết đang được kiểm tra.
-   Kế hoạch hiện tại.

Nó thường bị xóa sau khi hoàn thành tác vụ.

------------------------------------------------------------------------

# 9. Vai trò của Vector Database

Vector Database có thể lưu:

-   Memory dưới dạng embedding.
-   Metadata.
-   Timestamp.
-   User ID.
-   Session ID.

Điều này cho phép Agent truy xuất các ký ức có ngữ nghĩa gần với truy
vấn hiện tại.

------------------------------------------------------------------------

# 10. Memory Consolidation

Không phải mọi Memory đều cần giữ mãi.

Một hệ thống tốt nên:

-   Gộp các thông tin trùng lặp.
-   Loại bỏ dữ liệu lỗi thời.
-   Tóm tắt các sự kiện cũ.
-   Chuyển thông tin quan trọng từ Short-term sang Long-term.

------------------------------------------------------------------------

# 11. Best Practices

-   Tách rõ từng loại Memory.
-   Đặt chính sách lưu giữ và xóa dữ liệu.
-   Version hóa Memory khi cần.
-   Kết hợp Metadata để tăng chất lượng truy xuất.
-   Theo dõi chi phí lưu trữ và truy vấn.

------------------------------------------------------------------------

# 12. Sai lầm thường gặp

1.  Lưu mọi thứ vào Long-term Memory.
2.  Không xóa Memory lỗi thời.
3.  Không phân biệt Session và User.
4.  Không đánh giá chất lượng Memory Retrieval.

------------------------------------------------------------------------

# 13. Self-check

## Mức 1

-   Short-term Memory khác Long-term Memory ở điểm nào?

## Mức 2

-   Episodic Memory và Semantic Memory khác nhau như thế nào?

## Mức 3

-   Thiết kế hệ thống Memory cho một AI Agent hỗ trợ lập trình viên
    trong nhiều dự án khác nhau.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Ở chương tiếp theo, bạn sẽ học về AI Engineering Architecture: cách kết
hợp Memory, Vector Search, Graph RAG, Tool Calling và Agent thành một hệ
thống AI hoàn chỉnh có thể vận hành trong môi trường production.
