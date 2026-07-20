# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 5

# Chặng 5 --- Bức tranh tổng thể: Quy trình 5 bước của Vector Search

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Nhớ được toàn bộ quy trình triển khai Vector Search trên MongoDB
    Atlas.
-   Biết mục đích của từng bước.
-   Hiểu mối quan hệ giữa các bước trước khi đi vào chi tiết.

------------------------------------------------------------------------

# 2. Tại sao cần học phần này?

Nhiều người học ngay cách tạo Index hoặc viết `$vectorSearch`.

Điều đó khiến họ biết **làm** nhưng không biết **vì sao phải làm**.

Trước khi đi vào từng bước, chúng ta cần nhìn toàn bộ pipeline.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn mở một thư viện.

Muốn tìm đúng cuốn sách, bạn phải:

1.  Đưa sách vào thư viện.
2.  Gắn mã phân loại cho từng cuốn.
3.  Lập danh mục tra cứu.
4.  Tìm cuốn phù hợp.
5.  Lọc theo điều kiện (ngôn ngữ, chủ đề...).

Vector Search cũng hoạt động gần giống như vậy.

------------------------------------------------------------------------

# 4. Quy trình 5 bước

``` text
Raw Data
   │
   ▼
(1) Prepare Data Model
   │
   ▼
(2) Generate Embeddings
   │
   ▼
(3) Create Vector Index
   │
   ▼
(4) Vector Search Query
   │
   ▼
(5) Filtering
   │
   ▼
Relevant Results
```

------------------------------------------------------------------------

# 5. Giải thích từng bước

## Bước 1 --- Prepare Data Model

Đưa dữ liệu vào MongoDB.

Ví dụ:

-   tên sản phẩm
-   mô tả
-   giá
-   category

Ở bước này **chưa có embedding**.

------------------------------------------------------------------------

## Bước 2 --- Generate Embeddings

Dùng embedding model để tạo vector.

Ví dụ:

    "Một chiếc laptop nhẹ"

    ↓

    [0.12, -0.44, ...]

------------------------------------------------------------------------

## Bước 3 --- Create Vector Index

MongoDB cần biết:

-   vector nằm ở field nào
-   vector có bao nhiêu chiều
-   dùng metric nào

Nếu không có index, việc tìm kiếm sẽ rất chậm.

------------------------------------------------------------------------

## Bước 4 --- Vector Search

Khi người dùng nhập câu hỏi:

    Laptop pin trâu

Hệ thống:

-   tạo embedding cho câu hỏi
-   so sánh với các vector đã lưu
-   lấy những vector giống nhất

------------------------------------------------------------------------

## Bước 5 --- Filtering

Sau khi tìm theo ngữ nghĩa, có thể lọc thêm:

-   category = laptop
-   price \< 2000
-   còn hàng

Kết quả vừa đúng ngữ nghĩa vừa đúng yêu cầu.

------------------------------------------------------------------------

# 6. Ví dụ hoàn chỉnh

Người dùng nhập:

> Tôi muốn laptop nhẹ pin lâu.

Pipeline:

``` text
Query
↓

Embedding

↓

Vector Search

↓

Top 20 kết quả

↓

Filter:
category=laptop
price<2000

↓

Top 5 cuối cùng
```

------------------------------------------------------------------------

# 7. Code minh họa

``` python
pipeline = [
    "Prepare Data",
    "Generate Embedding",
    "Create Index",
    "Vector Search",
    "Filtering"
]

for step in pipeline:
    print(step)
```

------------------------------------------------------------------------

# 8. Sai lầm thường gặp

1.  Tạo index trước khi có embedding.
2.  Dùng dữ liệu chưa được embed để search.
3.  Lọc sau cùng bằng cách không tận dụng pre-filter khi phù hợp.

------------------------------------------------------------------------

# 9. Câu cần thuộc

> Data → Embedding → Index → Search → Filter.

> Mỗi bước đều phụ thuộc vào bước trước.

------------------------------------------------------------------------

# 10. Self-check

### Mức 1

-   Kể tên 5 bước.

### Mức 2

-   Vì sao phải tạo embedding trước khi tạo index?

### Mức 3

-   Nếu bỏ bước Create Vector Index thì chuyện gì xảy ra?

------------------------------------------------------------------------

# 11. Điều kiện học tiếp

Bạn chỉ nên chuyển sang Chặng 6 khi:

-   Kể được đúng thứ tự 5 bước.
-   Hiểu vai trò của từng bước.
-   Vẽ lại pipeline mà không cần nhìn tài liệu.
