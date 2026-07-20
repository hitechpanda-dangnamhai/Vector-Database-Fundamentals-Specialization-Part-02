# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 12

# Chặng 12 --- HNSW: Thuật toán đứng sau Vector Search hiện đại

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu HNSW là gì.
-   Biết vì sao HNSW nhanh hơn tìm kiếm tuần tự.
-   Hiểu ý tưởng "đồ thị nhiều tầng" (Hierarchical Graph).
-   Nắm được trực giác về quá trình xây dựng và tìm kiếm trong HNSW.

------------------------------------------------------------------------

# 2. Vì sao cần HNSW?

Ở chương trước, chúng ta biết ANN giúp tăng tốc tìm kiếm bằng cách
**không phải so sánh với mọi vector**.

Nhưng câu hỏi tiếp theo là:

> Làm thế nào ANN biết nên tìm ở đâu trước?

Một trong những câu trả lời phổ biến nhất là **HNSW**.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn muốn tìm một quán cà phê trong một thành phố lớn.

Có nhiều cách:

-   Đi bộ qua từng con đường (Exact Search).
-   Có bản đồ chia thành nhiều khu vực và các tuyến đường chính (HNSW).

Bạn sẽ:

1.  Đi theo đường lớn để đến đúng khu vực.
2.  Chuyển sang các đường nhỏ hơn.
3.  Cuối cùng đi bộ vài bước để đến đúng quán.

Đây chính là ý tưởng cốt lõi của HNSW.

------------------------------------------------------------------------

# 4. HNSW là gì?

HNSW là viết tắt của:

**Hierarchical Navigable Small World**

Có thể hiểu đơn giản là:

-   **Hierarchical**: Có nhiều tầng.
-   **Navigable**: Có thể điều hướng.
-   **Small World**: Mỗi điểm được nối với một số điểm gần, giúp nhanh
    chóng di chuyển đến khu vực mong muốn.

Thay vì lưu vector theo danh sách, HNSW lưu chúng trong một **đồ thị
(graph)**.

------------------------------------------------------------------------

# 5. Cấu trúc nhiều tầng

Ví dụ minh họa:

``` text
Level 3
      A
      │
Level 2
   B ─── C
    │     │
Level 1
 D ─ E ─ F ─ G
 │   │   │   │
Level 0
Rất nhiều node chứa vector
```

-   Tầng trên có ít node, giúp định hướng nhanh.
-   Tầng dưới chứa nhiều node hơn, giúp tinh chỉnh kết quả.

------------------------------------------------------------------------

# 6. Quá trình tìm kiếm

Khi có một Query Vector:

``` text
Query
   │
   ▼
Top Layer
   │
   ▼
Di chuyển đến node gần nhất
   │
   ▼
Xuống tầng thấp hơn
   │
   ▼
Lặp lại
   │
   ▼
Level 0
   │
   ▼
Top-K kết quả
```

Ý tưởng là:

-   Không duyệt toàn bộ graph.
-   Chỉ đi theo các cạnh (edges) có khả năng dẫn đến vector gần nhất.

------------------------------------------------------------------------

# 7. Vì sao HNSW nhanh?

Thay vì so sánh với hàng triệu vector:

    1 → 2 → 3 → ... → 1,000,000

HNSW sử dụng các liên kết giữa node để "nhảy" nhanh đến khu vực phù hợp.

Giống như:

-   Từ đường cao tốc.
-   Xuống đường chính.
-   Cuối cùng vào đường nhỏ.

------------------------------------------------------------------------

# 8. Ưu điểm và hạn chế

## Ưu điểm

-   Tốc độ rất cao.
-   Recall tốt.
-   Phù hợp với dữ liệu lớn.
-   Được nhiều Vector Database sử dụng.

## Hạn chế

-   Cần thêm bộ nhớ để lưu graph.
-   Việc xây dựng index tốn thời gian hơn so với danh sách đơn giản.
-   Có nhiều tham số cần tinh chỉnh trong hệ thống lớn.

------------------------------------------------------------------------

# 9. MongoDB Atlas và HNSW

MongoDB Atlas sử dụng HNSW để xây dựng Vector Index.

Khi bạn tạo Vector Index, Atlas sẽ xây dựng graph HNSW phía sau.

Là người sử dụng, bạn không cần tự cài đặt thuật toán, nhưng hiểu HNSW
sẽ giúp:

-   Giải thích hiệu năng.
-   Hiểu trade-off.
-   Tối ưu hệ thống khi dữ liệu lớn.

------------------------------------------------------------------------

# 10. Sai lầm thường gặp

1.  Nghĩ HNSW là một loại Embedding.
2.  Nghĩ HNSW thay đổi nội dung vector.
3.  Cho rằng HNSW luôn trả kết quả chính xác tuyệt đối.
4.  Bỏ qua chi phí xây dựng và cập nhật graph.

------------------------------------------------------------------------

# 11. Best Practices

-   Dùng HNSW cho hệ thống có lượng dữ liệu lớn.
-   Benchmark tốc độ và Recall trên dữ liệu thực.
-   Hiểu HNSW để tối ưu cấu hình, không chỉ dựa vào mặc định.

------------------------------------------------------------------------

# 12. Self-check

## Mức 1

-   HNSW là viết tắt của gì?

## Mức 2

-   Vì sao HNSW không cần so sánh với mọi vector?

## Mức 3

-   Giải thích bằng lời của bạn cách HNSW tìm kiếm từ tầng trên xuống
    tầng dưới.

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Bạn nên chuyển sang Chặng 13 khi:

-   Hiểu cấu trúc nhiều tầng của HNSW.
-   Hiểu vai trò của graph trong ANN.
-   Biết vì sao HNSW là nền tảng của nhiều Vector Database hiện đại.
