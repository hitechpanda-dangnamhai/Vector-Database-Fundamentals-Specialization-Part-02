# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần II --- Chặng 30

# Semantic + Structural Retrieval

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao một cơ chế Retrieval duy nhất là chưa đủ cho AI Coding.
-   Phân biệt Semantic Retrieval và Structural Retrieval.
-   Biết cách hợp nhất nhiều nguồn truy xuất thành một pipeline thống
    nhất.
-   Hiểu khái niệm Multi-stage Retrieval dành cho mã nguồn.

------------------------------------------------------------------------

# 2. Bài toán

Một lập trình viên yêu cầu:

> "Thêm cơ chế phân quyền cho chức năng tạo hóa đơn."

AI cần trả lời các câu hỏi:

-   File nào liên quan?
-   Service nào xử lý?
-   API nào gọi tới?
-   Business Rule nằm ở đâu?
-   Database có cần thay đổi không?
-   Test nào bị ảnh hưởng?

Không có một kỹ thuật Retrieval nào có thể trả lời tất cả.

------------------------------------------------------------------------

# 3. Hai góc nhìn Retrieval

## Semantic Retrieval

Trả lời:

> "Thông tin nào có nội dung giống với yêu cầu?"

Nguồn:

-   Vector Database
-   Documentation
-   Wiki
-   Comment
-   Code Embedding

------------------------------------------------------------------------

## Structural Retrieval

Trả lời:

> "Thành phần nào liên quan về cấu trúc?"

Nguồn:

-   Repository Graph
-   Module Graph
-   Dependency Graph
-   AST
-   Symbol Graph
-   Call Graph

------------------------------------------------------------------------

# 4. So sánh

  Semantic       Structural
  -------------- --------------------
  Hiểu ý nghĩa   Hiểu cấu trúc
  Embedding      Graph
  Tìm tài liệu   Tìm dependency
  Dễ mở rộng     Chính xác với code

Hai cách tiếp cận này bổ sung cho nhau.

------------------------------------------------------------------------

# 5. Multi-stage Retrieval

Thay vì truy xuất một lần, hệ thống thực hiện nhiều giai đoạn.

``` text
Developer Task
      │
      ▼
Task Analysis
      │
      ▼
Structural Retrieval
      │
      ▼
Semantic Retrieval
      │
      ▼
Ranking
      │
      ▼
Context Assembly
      │
      ▼
LLM
```

Structural Retrieval giúp thu hẹp phạm vi.

Semantic Retrieval giúp bổ sung tri thức liên quan.

------------------------------------------------------------------------

# 6. Context Ranking

Không phải mọi kết quả đều quan trọng như nhau.

Ví dụ:

-   File đang sửa.
-   Dependency trực tiếp.
-   Business Rule.
-   Test liên quan.
-   Documentation.

Hệ thống cần xếp hạng theo mức độ liên quan trước khi gửi cho LLM.

------------------------------------------------------------------------

# 7. Context Assembly

Sau khi truy xuất, AI phải ghép các mảnh context.

Ví dụ:

``` text
Task
 │
 ├── Repository Graph
 ├── AST
 ├── Dependency
 ├── Documentation
 ├── Business Rule
 └── Related Code
```

Mục tiêu là tạo một context ngắn gọn nhưng đầy đủ.

------------------------------------------------------------------------

# 8. Ví dụ thực tế

Yêu cầu:

> "Đổi tên Customer thành Client."

Pipeline có thể là:

1.  Phân tích task.
2.  Xác định symbol `Customer`.
3.  Mở rộng Dependency Graph.
4.  Truy xuất tài liệu thiết kế.
5.  Tìm test liên quan.
6.  Xếp hạng.
7.  Ghép context.
8.  Sinh mã.

------------------------------------------------------------------------

# 9. Kiến trúc tổng quát

``` text
Task
 │
 ▼
Planning
 │
 ▼
Repository Graph
 │
 ▼
Dependency Graph
 │
 ▼
AST
 │
 ▼
Semantic Search
 │
 ▼
Ranking
 │
 ▼
Context Assembly
 │
 ▼
LLM
```

Đây là một pipeline Retrieval đa tầng thay vì một bước tìm kiếm đơn lẻ.

------------------------------------------------------------------------

# 10. Best Practices

-   Ưu tiên Structural Retrieval trước.
-   Chỉ dùng Semantic Retrieval để bổ sung.
-   Giới hạn số lượng context.
-   Theo dõi Recall và Precision của từng tầng.
-   Đánh giá pipeline định kỳ.

------------------------------------------------------------------------

# 11. Sai lầm thường gặp

1.  Chỉ dùng embedding.
2.  Chỉ dùng graph.
3.  Không xếp hạng context.
4.  Gửi quá nhiều thông tin vào prompt.
5.  Không đánh giá hiệu quả của từng tầng Retrieval.

------------------------------------------------------------------------

# 12. Self-check

-   Semantic Retrieval và Structural Retrieval khác nhau như thế nào?
-   Vì sao Context Ranking quan trọng?
-   Thiết kế một pipeline Retrieval cho repository microservice gồm hàng
    nghìn file.

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Chặng 31 sẽ giới thiệu Hierarchical Code Retrieval, nơi repository được
tổ chức thành nhiều tầng để AI có thể mở rộng hoặc thu hẹp phạm vi truy
xuất theo từng nhiệm vụ.
