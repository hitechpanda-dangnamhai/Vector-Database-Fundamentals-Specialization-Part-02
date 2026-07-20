# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 10

# Chặng 10 --- Bước 5: Filtering kết hợp với Vector Search

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao Filtering quan trọng.
-   Biết kết hợp Semantic Search với điều kiện nghiệp vụ.
-   Phân biệt Pre-filter và Post-filter.
-   Thiết kế truy vấn phù hợp cho production.

------------------------------------------------------------------------

# 2. Vì sao cần Filtering?

Vector Search trả về các tài liệu **giống về ngữ nghĩa**.

Nhưng người dùng thường có thêm điều kiện:

-   Giá dưới 2.000 USD.
-   Chỉ sản phẩm còn hàng.
-   Chỉ tài liệu tiếng Việt.
-   Chỉ thuộc danh mục Laptop.

Nếu không có Filtering, kết quả có thể đúng về ý nghĩa nhưng sai về nhu
cầu thực tế.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn tìm:

> "Laptop mỏng nhẹ"

Trong cửa hàng có 10.000 laptop.

Vector Search tìm các laptop giống yêu cầu.

Filtering giống như tiếp tục nói:

> "Chỉ lấy loại còn hàng và dưới 2.000 USD."

------------------------------------------------------------------------

# 4. Pre-filter và Post-filter

## Pre-filter

Lọc trước khi tìm vector.

Ưu điểm:

-   Ít vector phải so sánh.
-   Nhanh hơn khi điều kiện chọn lọc tốt.

## Post-filter

Tìm vector trước rồi mới lọc.

Ưu điểm:

-   Không bỏ sót kết quả nếu điều kiện lọc quá rộng.
-   Linh hoạt hơn trong một số bài toán.

------------------------------------------------------------------------

# 5. Ví dụ truy vấn

``` javascript
{
  $vectorSearch: {
    index: "vector_index",
    path: "embedding",
    queryVector: queryEmbedding,
    limit: 5,
    numCandidates: 200,
    filter: {
      category: "Laptop",
      stock: { "$gt": 0 }
    }
  }
}
```

------------------------------------------------------------------------

# 6. Metadata thường dùng

  Field       Mục đích
  ----------- ----------------------
  category    Lọc theo danh mục
  brand       Lọc theo thương hiệu
  language    Lọc theo ngôn ngữ
  price       Lọc theo giá
  stock       Lọc còn hàng
  createdAt   Lọc theo thời gian

Những trường này không dùng để tạo embedding nhưng rất quan trọng khi
truy vấn.

------------------------------------------------------------------------

# 7. Ví dụ thực tế

Người dùng nhập:

> "Tai nghe chống ồn"

Điều kiện:

-   Brand = Sony
-   Giá \< 300 USD

Pipeline:

``` text
Question
   │
   ▼
Embedding
   │
   ▼
Vector Search
   │
   ▼
Filter:
Brand
Price
Stock
   │
   ▼
Top Results
```

------------------------------------------------------------------------

# 8. Sai lầm thường gặp

1.  Không lưu metadata ngay từ khi thiết kế schema.
2.  Đưa mọi thông tin vào embedding thay vì tách thành metadata.
3.  Lọc quá chặt khiến không còn kết quả.
4.  Không benchmark giữa pre-filter và post-filter.

------------------------------------------------------------------------

# 9. Best Practices

-   Chỉ đưa nội dung ngữ nghĩa vào embedding.
-   Lưu metadata riêng để filter.
-   Benchmark hiệu năng với dữ liệu thật.
-   Thiết kế schema để hỗ trợ cả semantic search và business rules.

------------------------------------------------------------------------

# 10. Self-check

## Mức 1

-   Filtering dùng để làm gì?

## Mức 2

-   Metadata khác embedding ở điểm nào?

## Mức 3

-   Khi nào nên cân nhắc pre-filter thay vì chỉ post-filter?

------------------------------------------------------------------------

# 11. Điều kiện học tiếp

Bạn nên chuyển sang Chặng 11 khi:

-   Hiểu vai trò của metadata.
-   Biết kết hợp `$vectorSearch` với `filter`.
-   Giải thích được vì sao Semantic Search cần kết hợp Business Rules.

------------------------------------------------------------------------

# Tổng kết phần Triển khai cơ bản

Đến đây bạn đã đi qua toàn bộ quy trình:

1.  Prepare Data Model
2.  Generate Embeddings
3.  Create Vector Index
4.  `$vectorSearch`
5.  Filtering

Ở chương tiếp theo chúng ta sẽ bắt đầu phần nâng cao: **ANN (Approximate
Nearest Neighbor)** và lý do MongoDB có thể tìm kiếm nhanh trên hàng
triệu vector.
