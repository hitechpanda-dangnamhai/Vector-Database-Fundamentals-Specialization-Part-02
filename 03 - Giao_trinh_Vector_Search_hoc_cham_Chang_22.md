# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 22

# Chặng 22 --- Knowledge Graph & Graph RAG

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Knowledge Graph là gì.
-   Phân biệt Knowledge Graph và Vector Database.
-   Hiểu Graph RAG hoạt động như thế nào.
-   Biết khi nào nên kết hợp Graph và Vector Search.

------------------------------------------------------------------------

# 2. Vì sao chỉ dùng Vector Search chưa đủ?

Vector Search rất giỏi trong việc tìm các tài liệu có **ngữ nghĩa tương
tự**.

Tuy nhiên, nó không biểu diễn rõ các **mối quan hệ** giữa các thực thể.

Ví dụ:

> "Những dự án mà nhân viên A tham gia, dưới quyền quản lý của B và có
> liên quan đến khách hàng C."

Đây là bài toán quan hệ (relationship), không chỉ là bài toán tương đồng
ngữ nghĩa.

------------------------------------------------------------------------

# 3. Knowledge Graph là gì?

Knowledge Graph biểu diễn tri thức dưới dạng:

-   Node (thực thể)
-   Edge (mối quan hệ)

Ví dụ:

``` text
Alice
  │ works_for
  ▼
Company X
  │ owns
  ▼
Project Y
```

Thay vì chỉ lưu văn bản, hệ thống lưu cả cấu trúc quan hệ.

------------------------------------------------------------------------

# 4. Mental Model

Hãy tưởng tượng:

-   Vector Database giống như một thư viện giúp tìm cuốn sách có nội
    dung tương tự.
-   Knowledge Graph giống như sơ đồ quan hệ giữa các nhân vật, sự kiện
    và địa điểm trong tất cả các cuốn sách.

Hai cách lưu trữ này bổ sung cho nhau.

------------------------------------------------------------------------

# 5. Graph RAG là gì?

Graph RAG kết hợp:

1.  Vector Retrieval để tìm tài liệu liên quan.
2.  Graph Traversal để mở rộng các thực thể và quan hệ.
3.  Context Assembly để tạo ngữ cảnh đầy đủ cho LLM.

Pipeline:

``` text
User Query
      │
      ▼
Vector Search
      │
      ▼
Entity Extraction
      │
      ▼
Graph Traversal
      │
      ▼
Expanded Context
      │
      ▼
LLM
```

------------------------------------------------------------------------

# 6. Multi-hop Reasoning

Có những câu hỏi cần nhiều bước suy luận.

Ví dụ:

-   A làm việc ở công ty nào?
-   Công ty đó có dự án nào?
-   Dự án nào liên quan đến khách hàng X?

Knowledge Graph giúp mô hình hóa chuỗi quan hệ này một cách tự nhiên.

------------------------------------------------------------------------

# 7. Khi nào nên dùng Graph RAG?

Phù hợp khi:

-   Dữ liệu có nhiều quan hệ.
-   Cần truy vấn nhiều bước.
-   Cần giải thích vì sao có kết quả.
-   Muốn giảm hiện tượng "hallucination" bằng cách dựa trên cấu trúc tri
    thức.

Nếu dữ liệu chủ yếu là các đoạn văn độc lập, Vector Search thuần túy có
thể đã đủ.

------------------------------------------------------------------------

# 8. Trade-off

  Tiêu chí       Vector RAG   Graph RAG
  -------------- ------------ --------------
  Triển khai     Đơn giản     Phức tạp hơn
  Hiểu quan hệ   Hạn chế      Rất tốt
  Multi-hop      Khó          Tốt
  Chi phí        Thấp hơn     Cao hơn

------------------------------------------------------------------------

# 9. Best Practices

-   Dùng Vector Search để tìm ứng viên ban đầu.
-   Chỉ mở rộng Graph khi thực sự cần.
-   Giữ Graph cập nhật với dữ liệu mới.
-   Đo lường chất lượng và độ trễ sau khi thêm bước Graph Traversal.

------------------------------------------------------------------------

# 10. Sai lầm thường gặp

1.  Dùng Graph cho mọi bài toán.
2.  Xây Graph quá chi tiết nhưng ít được khai thác.
3.  Không đồng bộ giữa Graph và Vector Database.
4.  Không benchmark lợi ích trước khi tăng độ phức tạp.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

-   Knowledge Graph gồm những thành phần nào?

## Mức 2

-   Graph RAG khác Vector RAG ở điểm nào?

## Mức 3

-   Thiết kế một kiến trúc Graph RAG cho hệ thống quản lý tri thức doanh
    nghiệp.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Ở chương tiếp theo, bạn sẽ học về Agentic RAG và cách các AI Agent chủ
động lập kế hoạch, truy xuất nhiều nguồn dữ liệu và phối hợp nhiều bước
suy luận trước khi tạo câu trả lời.
