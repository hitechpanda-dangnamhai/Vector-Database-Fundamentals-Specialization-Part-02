# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Phần 1

# Phần 1 --- Bản đồ kiến thức

## Mục tiêu

Hiểu toàn bộ lộ trình học trước khi đi vào chi tiết.

## Bản đồ học tập

  Chặng   Kiến thức             Cần biết trước   Kết quả
  ------- --------------------- ---------------- -------------------------------
  1       Bài toán thực tế      Không            Hiểu vì sao cần Vector Search
  2       Embedding & Vector    1                Hiểu biểu diễn dữ liệu
  3       Similarity            2                Hiểu cách so sánh vector
  4       Quy trình 5 bước      3                Nắm pipeline
  5       Embedding Model       4                Sinh embedding
  6       Vector Index          5                Tạo index
  7       \$vectorSearch        6                Truy vấn
  8       Filtering             7                Kết hợp metadata
  9       HNSW & ANN            8                Hiểu tăng tốc
  10      Hybrid Search & RAG   9                Thiết kế ứng dụng
  11      Staff Design          10               System Design

## Sơ đồ phụ thuộc

``` text
Bài toán
└── Embedding
    └── Vector
        └── Similarity
            └── Vector Search
                ├── Index
                ├── Query
                ├── Filter
                └── HNSW
                     └── Hybrid Search
                          └── RAG
                               └── System Design
```

## Điều kiện học tiếp

Bạn nên chuyển sang Chặng 1 khi: - Hiểu mục tiêu của từng chặng. - Biết
thứ tự học. - Giải thích được vì sao không nên học HNSW trước Vector.
