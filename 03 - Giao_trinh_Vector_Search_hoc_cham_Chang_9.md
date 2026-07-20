# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 9

# Chặng 9 --- Bước 4: Thực hiện `$vectorSearch`

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu `$vectorSearch` hoạt động như thế nào.
-   Biết ý nghĩa của các tham số quan trọng.
-   Viết được truy vấn Vector Search đầu tiên.
-   Hiểu luồng xử lý từ câu hỏi đến kết quả.

------------------------------------------------------------------------

# 2. Từ câu hỏi đến kết quả

Người dùng nhập:

> "Laptop mỏng nhẹ pin lâu"

Pipeline:

``` text
Query
   │
   ▼
Embedding Model
   │
   ▼
Query Vector
   │
   ▼
$vectorSearch
   │
   ▼
Top K Documents
```

Điểm quan trọng là **MongoDB không tìm trực tiếp trên text**, mà tìm
trên **query vector**.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn đứng trước một bản đồ.

Bạn đánh dấu vị trí hiện tại (query vector).

Sau đó tìm những điểm gần nhất trên bản đồ (document vectors).

Đó chính là cách `$vectorSearch` hoạt động.

------------------------------------------------------------------------

# 4. Cấu trúc truy vấn

Ví dụ:

``` javascript
{
  $vectorSearch: {
    index: "vector_index",
    path: "embedding",
    queryVector: queryEmbedding,
    numCandidates: 200,
    limit: 10
  }
}
```

------------------------------------------------------------------------

# 5. Ý nghĩa các tham số

  Tham số         Ý nghĩa
  --------------- ----------------------
  index           Tên Vector Index
  path            Field chứa embedding
  queryVector     Vector của câu hỏi
  numCandidates   Số ứng viên ban đầu
  limit           Số kết quả trả về

`numCandidates` càng lớn thì chất lượng kết quả thường cao hơn, nhưng
thời gian truy vấn cũng tăng.

------------------------------------------------------------------------

# 6. Ví dụ Python

``` python
pipeline = [
    {
        "$vectorSearch": {
            "index": "vector_index",
            "path": "embedding",
            "queryVector": query_vector,
            "numCandidates": 200,
            "limit": 5
        }
    }
]
```

Sau đó truyền `pipeline` vào MongoDB Aggregation.

------------------------------------------------------------------------

# 7. Quy trình đầy đủ

``` text
User Question
      │
      ▼
Embedding Model
      │
      ▼
Query Vector
      │
      ▼
Vector Search
      │
      ▼
Top Candidates
      │
      ▼
Return Documents
```

------------------------------------------------------------------------

# 8. Tối ưu `numCandidates`

-   Quá nhỏ → nhanh nhưng dễ bỏ sót kết quả tốt.
-   Quá lớn → chính xác hơn nhưng tốn CPU và tăng độ trễ.

Trong thực tế cần cân bằng giữa hiệu năng và chất lượng.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

1.  Đưa text trực tiếp vào `queryVector`.
2.  Sai tên `index`.
3.  Sai `path`.
4.  Đặt `limit` lớn nhưng `numCandidates` quá nhỏ.
5.  Query vector được tạo bằng embedding model khác với dữ liệu.

------------------------------------------------------------------------

# 10. Best Practices

-   Tạo query embedding bằng cùng model đã dùng để index.
-   Kiểm tra Index đã sẵn sàng.
-   Điều chỉnh `numCandidates` bằng benchmark.
-   Chỉ trả về số lượng kết quả thực sự cần thiết.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

-   `$vectorSearch` nhận đầu vào là gì?

## Mức 2

-   `limit` khác gì `numCandidates`?

## Mức 3

-   Vì sao phải dùng cùng embedding model cho query và document?

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Bạn chỉ nên chuyển sang Chặng 10 khi:

-   Viết được một truy vấn `$vectorSearch`.
-   Hiểu ý nghĩa của `index`, `path`, `queryVector`, `limit`,
    `numCandidates`.
-   Hiểu luồng xử lý của một truy vấn Vector Search.
