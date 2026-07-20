# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 11

# Chặng 11 --- Approximate Nearest Neighbor (ANN)

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu ANN là gì.
-   Biết vì sao Exact Search không còn phù hợp khi dữ liệu rất lớn.
-   Hiểu khái niệm Recall.
-   Nắm được trade-off giữa tốc độ và độ chính xác.

------------------------------------------------------------------------

# 2. Bài toán

Giả sử bạn có:

-   1.000 vector
-   1 triệu vector
-   100 triệu vector

Nếu mỗi truy vấn đều so sánh với **tất cả** vector thì thời gian xử lý
sẽ tăng gần tuyến tính theo số lượng dữ liệu.

Đó là lý do ANN ra đời.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn cần tìm một người trong cả thành phố.

Có hai cách:

**Exact Search**

-   Gõ cửa từng căn nhà.

**ANN**

-   Đến đúng khu phố trước.
-   Sau đó chỉ tìm trong khu vực đó.

Bạn có thể bỏ lỡ một vài trường hợp hiếm, nhưng đổi lại tốc độ nhanh hơn
rất nhiều.

------------------------------------------------------------------------

# 4. Exact Search

``` text
Query
   │
   ▼
So sánh với mọi vector
   │
   ▼
Kết quả chính xác nhất
```

Ưu điểm:

-   Chính xác tuyệt đối.

Nhược điểm:

-   Chậm khi dữ liệu lớn.

------------------------------------------------------------------------

# 5. Approximate Search

``` text
Query
   │
   ▼
Tìm nhóm vector tiềm năng
   │
   ▼
So sánh trong nhóm đó
   │
   ▼
Kết quả gần đúng
```

Ưu điểm:

-   Nhanh hơn rất nhiều.

Nhược điểm:

-   Có thể bỏ sót một số kết quả tốt nhất.

------------------------------------------------------------------------

# 6. Recall

Recall đo khả năng ANN tìm lại được các kết quả mà Exact Search sẽ tìm
thấy.

Ví dụ:

-   Exact Search tìm đúng 10 kết quả.
-   ANN tìm được 9 trong số đó.

Recall ≈ 90%.

Recall càng cao thì chất lượng càng gần Exact Search.

------------------------------------------------------------------------

# 7. Trade-off

  Mục tiêu                  Chọn
  ------------------------- --------------------------------
  Chính xác tuyệt đối       Exact Search
  Dữ liệu rất lớn           ANN
  Ứng dụng thời gian thực   ANN
  Bộ dữ liệu nhỏ            Exact Search hoặc ANN đều được

Trong thực tế, đa số hệ thống AI hiện đại chọn ANN.

------------------------------------------------------------------------

# 8. MongoDB Atlas

MongoDB Atlas sử dụng ANN để tăng tốc Vector Search.

Thuật toán cụ thể phía sau là **HNSW**, sẽ được học ở chương tiếp theo.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

1.  Nghĩ ANN là "sai".
2.  Muốn Recall 100% trong mọi trường hợp.
3.  Không benchmark giữa tốc độ và chất lượng.

------------------------------------------------------------------------

# 10. Best Practices

-   Đo Recall trên dữ liệu thật.
-   Tối ưu theo yêu cầu sản phẩm.
-   Không cố đạt 100% nếu chi phí quá cao.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

-   ANN là gì?

## Mức 2

-   ANN khác Exact Search ở điểm nào?

## Mức 3

-   Vì sao hầu hết Vector Database đều dùng ANN?

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Bạn nên chuyển sang Chặng 12 khi:

-   Hiểu khái niệm Recall.
-   Hiểu trade-off giữa tốc độ và độ chính xác.
-   Biết vì sao ANN là nền tảng của Vector Search hiện đại.
