# Giáo trình MongoDB học chậm

# Phần 19 --- MongoDB & AI Applications (RAG)

> Một trong những ứng dụng nổi bật của MongoDB hiện nay là làm nền tảng
> lưu trữ tri thức cho các hệ thống AI sử dụng **Retrieval-Augmented
> Generation (RAG)**. MongoDB kết hợp với Vector Search giúp LLM truy
> xuất đúng ngữ cảnh thay vì chỉ dựa vào kiến thức đã được huấn luyện.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu kiến trúc RAG.
-   Biết vai trò của MongoDB trong hệ thống AI.
-   Hiểu Chunking, Embedding và Retrieval.
-   Thiết kế Knowledge Base cơ bản.
-   Đánh giá chất lượng Retrieval.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

LLM không biết dữ liệu nội bộ của doanh nghiệp:

-   Tài liệu kỹ thuật.
-   Wiki nội bộ.
-   Hợp đồng.
-   Quy trình nghiệp vụ.

Fine-tuning không phải lúc nào cũng phù hợp.

RAG giúp AI truy xuất đúng tài liệu tại thời điểm đặt câu hỏi.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng một chuyên gia luôn mang theo thư viện.

Khi được hỏi:

1.  Tìm sách liên quan.
2.  Đọc nhanh các trang cần thiết.
3.  Trả lời dựa trên những gì vừa đọc.

Đó chính là cách RAG hoạt động.

------------------------------------------------------------------------

# 4. Kiến trúc RAG

Quy trình điển hình:

1.  Thu thập tài liệu.
2.  Làm sạch dữ liệu.
3.  Chia tài liệu thành các đoạn (Chunking).
4.  Sinh Embedding.
5.  Lưu vào MongoDB.
6.  Tạo Vector Index.
7.  Retrieval.
8.  Prompt LLM.
9.  Sinh câu trả lời.

------------------------------------------------------------------------

# 5. Chunking

Chunk quá lớn:

-   Lãng phí context.
-   Retrieval kém chính xác.

Chunk quá nhỏ:

-   Mất ngữ cảnh.

Một chiến lược tốt thường cân bằng giữa kích thước, ngữ nghĩa và khả
năng truy xuất.

------------------------------------------------------------------------

# 6. Hybrid Search

Thay vì chỉ dùng một phương pháp:

-   Full-text Search.
-   Vector Search.

Có thể kết hợp cả hai để tăng chất lượng kết quả.

Đây được gọi là Hybrid Search.

------------------------------------------------------------------------

# 7. Knowledge Base

Một tài liệu có thể lưu:

-   Nội dung gốc.
-   Metadata.
-   Embedding.
-   Nguồn tài liệu.
-   Phiên bản.
-   Thời gian cập nhật.

Điều này giúp truy xuất và quản trị dữ liệu hiệu quả hơn.

------------------------------------------------------------------------

# 8. Đánh giá Retrieval

Một số chỉ số phổ biến:

-   Recall.
-   Precision.
-   MRR (Mean Reciprocal Rank).
-   nDCG.

Đừng chỉ đánh giá chatbot bằng cảm nhận chủ quan.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

-   Chunk theo số ký tự thay vì ngữ nghĩa.
-   Không cập nhật Embedding khi tài liệu thay đổi.
-   Chỉ dùng Vector Search khi bài toán cần Hybrid Search.
-   Không lưu Metadata để lọc kết quả.

------------------------------------------------------------------------

# 10. Câu cần nhớ

-   RAG giúp LLM sử dụng dữ liệu mới.
-   MongoDB có thể lưu cả tài liệu và Embedding.
-   Chunking quyết định chất lượng Retrieval.
-   Hybrid Search thường cho kết quả tốt hơn.

------------------------------------------------------------------------

# 11. Self-check

1.  RAG khác Fine-tuning như thế nào?
2.  Vì sao cần Chunking?
3.  Hybrid Search mang lại lợi ích gì?
4.  MongoDB đóng vai trò gì trong hệ thống RAG?

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Chương tiếp theo sẽ học **System Design với MongoDB**, tập trung vào
cách lựa chọn mô hình dữ liệu, phân vùng, cache và kiến trúc cho các hệ
thống có hàng triệu người dùng.
