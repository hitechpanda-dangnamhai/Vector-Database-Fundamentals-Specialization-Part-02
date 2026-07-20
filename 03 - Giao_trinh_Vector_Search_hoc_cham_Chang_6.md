# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 6

# Chặng 6 --- Bước 1: Thiết kế Data Model

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Biết cách thiết kế document để phục vụ Vector Search.
-   Hiểu vì sao embedding nên nằm cùng document.
-   Biết sự khác nhau giữa dữ liệu nghiệp vụ và dữ liệu vector.
-   Chuẩn bị sẵn schema cho các bước tiếp theo.

------------------------------------------------------------------------

# 2. Vì sao Data Model quan trọng?

Một hệ thống Vector Search tốt không bắt đầu từ truy vấn.

Nó bắt đầu từ **cách lưu dữ liệu**.

Nếu schema được thiết kế kém:

-   Khó tạo index.
-   Khó filter.
-   Tốn chi phí lưu trữ.
-   Hiệu năng tìm kiếm giảm.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng mỗi document là một **hồ sơ hoàn chỉnh**.

Ví dụ một sản phẩm:

-   Tên
-   Mô tả
-   Giá
-   Danh mục
-   Embedding

Thay vì lưu embedding ở nơi khác, ta giữ chúng trong cùng document để
việc tìm kiếm và trả kết quả diễn ra thuận tiện.

------------------------------------------------------------------------

# 4. Schema cơ bản

``` json
{
  "name": "Laptop ABC",
  "description": "Laptop mỏng nhẹ, pin lâu",
  "category": "Laptop",
  "price": 1200,
  "embedding": [0.12, -0.44, 0.87]
}
```

Trong thực tế, `embedding` sẽ có hàng trăm hoặc hàng nghìn phần tử.

------------------------------------------------------------------------

# 5. Vai trò của từng field

  Field         Vai trò
  ------------- ---------------------------
  name          Hiển thị
  description   Nội dung để tạo embedding
  category      Dùng để filter
  price         Điều kiện tìm kiếm
  embedding     Phục vụ Vector Search

------------------------------------------------------------------------

# 6. Ví dụ với tài liệu dài

Một tài liệu dài thường được chia thành nhiều đoạn (chunk).

``` text
Document
 ├── Chunk 1
 ├── Chunk 2
 ├── Chunk 3
```

Mỗi chunk sẽ có embedding riêng.

Điều này giúp tìm đúng đoạn liên quan thay vì chỉ biết tài liệu nào phù
hợp.

------------------------------------------------------------------------

# 7. Code minh họa

``` python
document = {
    "title": "Introduction to MongoDB",
    "content": "MongoDB supports vector search.",
    "embedding": [0.12, -0.44, 0.87]
}

print(document.keys())
```

------------------------------------------------------------------------

# 8. Thiết kế gần production

``` python
product = {
    "_id": "...",
    "name": "Laptop ABC",
    "description": "...",
    "category": "Laptop",
    "price": 1200,
    "stock": 50,
    "embedding": [ ... ]
}
```

Các trường như `category`, `price`, `stock` sẽ được dùng trong bước
Filtering.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

1.  Lưu embedding ở collection khác mà không có lý do rõ ràng.
2.  Không lưu metadata để filter.
3.  Dùng một embedding cho cả tài liệu rất dài.
4.  Thay đổi embedding model nhưng không cập nhật dữ liệu cũ.

------------------------------------------------------------------------

# 10. Câu cần thuộc

> Một document nên chứa cả dữ liệu nghiệp vụ và embedding liên quan.

> Metadata giúp kết hợp Semantic Search với Filtering.

------------------------------------------------------------------------

# 11. Self-check

### Mức 1

-   Embedding thường được lưu ở field nào?

### Mức 2

-   Vì sao cần lưu `category` hoặc `price`?

### Mức 3

-   Vì sao tài liệu dài nên được chia thành nhiều chunk?

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Bạn nên chuyển sang Chặng 7 khi:

-   Thiết kế được schema cơ bản.
-   Hiểu vai trò của metadata.
-   Hiểu vì sao chunking quan trọng đối với tài liệu dài.
