# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 23

# Chặng 23 --- Agentic RAG: Khi AI biết lập kế hoạch truy xuất

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Agentic RAG là gì.
-   Phân biệt RAG truyền thống và Agentic RAG.
-   Hiểu các thành phần: Planning, Tool Calling, Memory và Reflection.
-   Biết khi nào nên sử dụng Agent thay vì pipeline RAG đơn giản.

------------------------------------------------------------------------

# 2. Từ RAG đến Agentic RAG

RAG truyền thống thường hoạt động theo một luồng cố định:

``` text
User
  │
  ▼
Embedding
  │
  ▼
Vector Search
  │
  ▼
LLM
```

Pipeline này nhanh và đơn giản, nhưng thiếu khả năng thích nghi.

------------------------------------------------------------------------

# 3. Agentic RAG là gì?

Agentic RAG cho phép AI:

-   Phân tích yêu cầu.
-   Lập kế hoạch.
-   Quyết định cần dùng công cụ nào.
-   Truy xuất nhiều lần nếu cần.
-   Tự đánh giá chất lượng câu trả lời.

Thay vì một pipeline cố định, hệ thống trở thành một vòng lặp có khả
năng ra quyết định.

------------------------------------------------------------------------

# 4. Mental Model

Hãy tưởng tượng hai người nghiên cứu.

Người A:

-   Mở một cuốn sách.
-   Đọc.
-   Trả lời.

Người B:

-   Đọc câu hỏi.
-   Xác định chủ đề.
-   Tra nhiều nguồn.
-   Đối chiếu thông tin.
-   Ghi chú.
-   Kiểm tra lại.
-   Mới đưa ra kết luận.

Agentic RAG gần với cách làm của người B.

------------------------------------------------------------------------

# 5. Planning

Bước đầu tiên là lập kế hoạch.

Ví dụ:

Câu hỏi:

> "So sánh HNSW và IVF, đồng thời cho biết kỹ thuật nào phù hợp với
> RAG."

Agent có thể chia thành:

1.  Tìm HNSW.
2.  Tìm IVF.
3.  So sánh.
4.  Tìm ứng dụng trong RAG.
5.  Tổng hợp.

------------------------------------------------------------------------

# 6. Tool Calling

Agent có thể gọi nhiều công cụ khác nhau:

-   Vector Search.
-   Keyword Search.
-   Knowledge Graph.
-   SQL Database.
-   API.
-   Web Search.

Không phải truy vấn nào cũng cần dùng tất cả công cụ.

------------------------------------------------------------------------

# 7. Memory

Agent có thể lưu:

-   Kết quả truy xuất trước đó.
-   Các bước đã thực hiện.
-   Quyết định đã đưa ra.

Memory giúp tránh lặp lại công việc và hỗ trợ các tác vụ nhiều bước.

------------------------------------------------------------------------

# 8. Reflection

Sau khi tạo câu trả lời, Agent có thể tự đánh giá:

-   Đã trả lời đủ chưa?
-   Có thiếu bằng chứng không?
-   Có cần truy xuất thêm không?

Nếu cần, Agent có thể quay lại bước Retrieval.

------------------------------------------------------------------------

# 9. Kiến trúc Agentic RAG

``` text
User Query
      │
      ▼
Planning
      │
      ▼
Tool Selection
      │
      ▼
Retrieval
      │
      ▼
Reasoning
      │
      ▼
Reflection
      │
      ▼
Final Answer
```

------------------------------------------------------------------------

# 10. Khi nào nên dùng?

Nên dùng Agentic RAG khi:

-   Bài toán cần nhiều bước suy luận.
-   Có nhiều nguồn dữ liệu.
-   Cần phối hợp nhiều công cụ.
-   Cần khả năng thích nghi với từng truy vấn.

Nếu chỉ là FAQ hoặc tìm kiếm tài liệu đơn giản, RAG truyền thống thường
đủ.

------------------------------------------------------------------------

# 11. Best Practices

-   Chỉ thêm Agent khi thật sự cần.
-   Giới hạn số vòng lặp để kiểm soát chi phí.
-   Theo dõi thời gian phản hồi và số lần gọi công cụ.
-   Đánh giá chất lượng bằng benchmark.

------------------------------------------------------------------------

# 12. Sai lầm thường gặp

1.  Biến mọi ứng dụng thành Agent.
2.  Không kiểm soát số lần Tool Calling.
3.  Không lưu trạng thái giữa các bước.
4.  Thiếu cơ chế dừng vòng lặp.

------------------------------------------------------------------------

# 13. Self-check

## Mức 1

-   Agentic RAG khác RAG truyền thống ở điểm nào?

## Mức 2

-   Vai trò của Planning và Reflection là gì?

## Mức 3

-   Thiết kế một Agent có thể sử dụng Vector Search, Knowledge Graph và
    Web Search để trả lời câu hỏi kỹ thuật.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng tiếp theo sẽ đi sâu vào Memory Architecture cho AI Agent:
Short-term Memory, Long-term Memory, Episodic Memory và Semantic Memory,
cùng cách kết hợp chúng với Vector Database.
