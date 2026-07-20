# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 8

# Chặng 8 --- Bước 3: Create Vector Index

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Vector Index là gì.
-   Biết vì sao Vector Search cần Index.
-   Biết các thuộc tính quan trọng của Vector Index trong MongoDB Atlas.
-   Có thể tạo một Vector Index cơ bản.

------------------------------------------------------------------------

# 2. Vì sao cần Vector Index?

Giả sử bạn có:

-   1.000 document
-   100.000 document
-   10 triệu document

Nếu mỗi lần tìm kiếm đều so sánh với **mọi vector**, thời gian xử lý sẽ
tăng rất nhanh.

Vector Index giúp MongoDB tìm được các vector gần nhất nhanh hơn mà
không cần duyệt toàn bộ dữ liệu.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng một thư viện có hàng triệu cuốn sách.

Nếu không có danh mục, bạn phải đi qua từng kệ.

Vector Index giống như hệ thống chỉ dẫn giúp bạn đến đúng khu vực trước,
rồi mới chọn cuốn sách phù hợp nhất.

------------------------------------------------------------------------

# 4. Vector Index gồm những gì?

Một Vector Index thường cần biết:

-   **path**: field chứa embedding.
-   **dimensions**: số chiều của vector.
-   **similarity**: cách đo độ giống (cosine, euclidean hoặc
    dotProduct).

Ví dụ:

``` json
{
  "fields": [
    {
      "type": "vector",
      "path": "embedding",
      "numDimensions": 1536,
      "similarity": "cosine"
    }
  ]
}
```

------------------------------------------------------------------------

# 5. Ý nghĩa từng thuộc tính

  Thuộc tính      Ý nghĩa
  --------------- ------------------------
  path            Field chứa vector
  numDimensions   Số chiều của vector
  similarity      Metric dùng để so sánh

Ba thông tin này phải khớp với embedding mà bạn đã tạo.

------------------------------------------------------------------------

# 6. Quy trình tạo Index

``` text
Documents
      │
      ▼
Embedding
      │
      ▼
Vector Index
      │
      ▼
Sẵn sàng cho Vector Search
```

------------------------------------------------------------------------

# 7. Ví dụ minh họa

Giả sử dùng `text-embedding-3-small` tạo vector 1536 chiều.

Khi tạo Index:

-   `path = embedding`
-   `numDimensions = 1536`
-   `similarity = cosine`

Nếu khai báo sai số chiều, MongoDB sẽ không thể lập chỉ mục đúng.

------------------------------------------------------------------------

# 8. Sai lầm thường gặp

1.  Sai `numDimensions`.
2.  Chọn sai `similarity` so với embedding model.
3.  Đổi embedding model nhưng quên tạo lại Index nếu yêu cầu thay đổi
    cấu hình.
4.  Tạo Index trước khi dữ liệu embedding sẵn sàng.

------------------------------------------------------------------------

# 9. Best Practices

-   Đặt tên field rõ ràng (`embedding`).
-   Lưu thông tin embedding model cùng dữ liệu.
-   Kiểm tra số chiều trước khi tạo Index.
-   Chỉ tạo một cấu hình Index phù hợp cho mỗi loại embedding.

------------------------------------------------------------------------

# 10. Self-check

### Mức 1

-   Vector Index dùng để làm gì?

### Mức 2

-   `path` và `numDimensions` có ý nghĩa gì?

### Mức 3

-   Điều gì xảy ra nếu embedding có 1536 chiều nhưng Index khai báo 768?

------------------------------------------------------------------------

# 11. Điều kiện học tiếp

Bạn chỉ nên chuyển sang Chặng 9 khi:

-   Hiểu vai trò của Vector Index.
-   Biết ba thuộc tính quan trọng: `path`, `numDimensions`,
    `similarity`.
-   Có thể giải thích vì sao Index giúp tăng tốc tìm kiếm.
