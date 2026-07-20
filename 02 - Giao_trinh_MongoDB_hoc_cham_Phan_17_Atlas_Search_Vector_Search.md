# Giáo trình MongoDB học chậm

# Phần 17 --- MongoDB Atlas Search & Vector Search

> MongoDB không còn chỉ là một cơ sở dữ liệu NoSQL. Với **Atlas Search**
> và **Vector Search**, MongoDB có thể phục vụ tìm kiếm toàn văn và tìm
> kiếm ngữ nghĩa (semantic search), mở đường cho các ứng dụng AI và RAG
> hiện đại.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Atlas Search và Vector Search.
-   Phân biệt Full-text Search và Semantic Search.
-   Hiểu Embedding và Vector Index.
-   Biết các ứng dụng AI phổ biến với MongoDB.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Người dùng tìm kiếm:

> "điện thoại chụp ảnh đẹp"

Trong cơ sở dữ liệu chỉ có:

> "smartphone camera 50MP"

Tìm kiếm theo từ khóa có thể không trả về kết quả phù hợp.

Semantic Search giúp tìm các tài liệu **có ý nghĩa gần giống**, thay vì
chỉ khớp từ.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng thư viện:

-   Full-text Search: tìm đúng từ xuất hiện trong sách.
-   Vector Search: tìm những cuốn sách có nội dung tương tự, dù dùng từ
    khác.

------------------------------------------------------------------------

# 4. Atlas Search

Atlas Search xây dựng trên Apache Lucene và hỗ trợ:

-   Full-text Search.
-   Relevance Scoring.
-   Highlight.
-   Autocomplete.
-   Synonym.
-   Fuzzy Search.

Ví dụ:

``` javascript
db.products.aggregate([
  {
    $search: {
      text: {
        query: "camera",
        path: "description"
      }
    }
  }
])
```

------------------------------------------------------------------------

# 5. Vector Search

Ý tưởng:

1.  Chuyển văn bản thành Embedding.
2.  Lưu Vector vào MongoDB.
3.  Xây dựng Vector Index.
4.  Truy vấn bằng Vector gần nhất.

Kết quả dựa trên **độ tương đồng ngữ nghĩa** thay vì chuỗi ký tự.

------------------------------------------------------------------------

# 6. Embedding

Embedding là biểu diễn văn bản bằng một dãy số thực.

Ví dụ:

    "MongoDB"

    ↓

    [0.13, -0.55, 0.82, ...]

Các câu có ý nghĩa giống nhau sẽ có vector gần nhau trong không gian
nhiều chiều.

------------------------------------------------------------------------

# 7. Ứng dụng

-   AI Chatbot.
-   RAG (Retrieval-Augmented Generation).
-   Recommendation System.
-   Semantic Search.
-   Document Retrieval.
-   Knowledge Base.

------------------------------------------------------------------------

# 8. Lưu ý

-   Chọn đúng mô hình Embedding.
-   Không trộn nhiều loại Embedding trong cùng một Index.
-   Cập nhật Vector khi dữ liệu thay đổi.
-   Đánh giá chất lượng bằng Recall và Precision.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

-   Cho rằng Vector Search thay thế hoàn toàn Full-text Search.
-   Không chuẩn hóa dữ liệu trước khi tạo Embedding.
-   Chỉ đánh giá bằng tốc độ mà bỏ qua chất lượng kết quả.

------------------------------------------------------------------------

# 10. Câu cần nhớ

-   Full-text Search tìm theo từ khóa.
-   Vector Search tìm theo ý nghĩa.
-   Embedding là nền tảng của Semantic Search.
-   MongoDB có thể kết hợp cả hai phương pháp.

------------------------------------------------------------------------

# 11. Self-check

1.  Embedding là gì?
2.  Full-text Search khác Vector Search như thế nào?
3.  Vì sao RAG cần Vector Search?

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Chương tiếp theo sẽ học **MongoDB Time Series Collections**, phục vụ các
hệ thống IoT, Monitoring và dữ liệu theo thời gian.
