# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần III --- Chặng 41

# Context Explosion

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu hiện tượng Context Explosion.
-   Biết vì sao đây là một trong những giới hạn lớn của AI Coding.
-   Phân biệt kích thước context với chất lượng context.
-   Hiểu các hướng tiếp cận phổ biến để giảm bùng nổ context.

------------------------------------------------------------------------

# 2. Context Explosion là gì?

Context Explosion là hiện tượng lượng thông tin cần cung cấp cho mô hình
tăng nhanh theo quy mô của dự án.

Ví dụ:

-   Dự án nhỏ: vài tệp mã.
-   Dự án vừa: hàng nghìn tệp.
-   Dự án lớn: hàng triệu dòng mã, tài liệu, quy trình và lịch sử thay
    đổi.

Không thể đưa toàn bộ thông tin đó vào một lần suy luận.

------------------------------------------------------------------------

# 3. Vì sao xảy ra?

Khi hệ thống phát triển, AI cần biết:

-   Kiến trúc.
-   Business Rule.
-   API.
-   Database.
-   Dependency.
-   Lịch sử thay đổi.
-   Coding Convention.

Lượng tri thức tăng nhanh hơn khả năng xử lý trong một cửa sổ ngữ cảnh.

------------------------------------------------------------------------

# 4. Context Size ≠ Context Quality

Nhiều context hơn không đồng nghĩa với kết quả tốt hơn.

Ví dụ:

-   5.000 token đúng chủ đề có thể hiệu quả hơn.
-   100.000 token chứa nhiều thông tin không liên quan có thể làm giảm
    chất lượng suy luận.

Mục tiêu là cung cấp **đúng thông tin**, không phải **nhiều thông tin**.

------------------------------------------------------------------------

# 5. Các hệ quả

Context Explosion có thể dẫn đến:

-   Chi phí tăng.
-   Độ trễ tăng.
-   Nhiễu thông tin.
-   Giảm khả năng tập trung của mô hình.
-   Khó kiểm soát chất lượng.

------------------------------------------------------------------------

# 6. Các hướng tiếp cận phổ biến

Một số kỹ thuật thường được sử dụng:

-   Retrieval-Augmented Generation (RAG).
-   Hierarchical Retrieval.
-   Summarization.
-   Caching.
-   Memory.
-   Task Decomposition.

Các kỹ thuật này giúp giảm lượng thông tin phải xử lý trong mỗi lần suy
luận.

------------------------------------------------------------------------

# 7. Vai trò của kiến trúc

Context Explosion không chỉ là vấn đề của mô hình.

Nó còn là vấn đề của:

-   Thiết kế dữ liệu.
-   Retrieval.
-   Planning.
-   Quản lý tri thức.
-   Điều phối Agent.

Một kiến trúc tốt giúp giảm nhu cầu đưa quá nhiều thông tin vào cùng một
thời điểm.

------------------------------------------------------------------------

# 8. Những đánh đổi

Không có giải pháp hoàn hảo.

Ví dụ:

-   Summarization giảm token nhưng có thể mất chi tiết.
-   Retrieval nhanh nhưng có thể bỏ sót thông tin.
-   Cache giảm chi phí nhưng có nguy cơ lỗi thời.

Thiết kế hệ thống luôn là bài toán cân bằng.

------------------------------------------------------------------------

# 9. Best Practices

-   Chỉ cung cấp context liên quan.
-   Đánh giá chất lượng Retrieval.
-   Theo dõi token và độ trễ.
-   Tách bài toán lớn thành nhiều bước.
-   Cập nhật tri thức theo cơ chế có kiểm soát.

------------------------------------------------------------------------

# 10. Self-check

-   Vì sao Context Explosion xảy ra ở các dự án lớn?
-   Nêu ba kỹ thuật giúp giảm Context Explosion.
-   Vì sao "nhiều context hơn" không đồng nghĩa với "AI thông minh hơn"?

------------------------------------------------------------------------

# 11. Điều kiện học tiếp

Chặng 42 sẽ đi sâu vào Hierarchical Memory: cách tổ chức bộ nhớ nhiều
tầng để AI có thể làm việc với lượng tri thức lớn mà không cần tải toàn
bộ vào một lần suy luận.
