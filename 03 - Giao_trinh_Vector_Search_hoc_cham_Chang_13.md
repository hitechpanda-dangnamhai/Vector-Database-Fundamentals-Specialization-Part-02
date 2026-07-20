# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 13

# Chặng 13 --- Tối ưu HNSW: Hiểu các tham số M, efConstruction và efSearch

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu ba tham số quan trọng của HNSW.
-   Biết ảnh hưởng của từng tham số đến tốc độ, bộ nhớ và Recall.
-   Hiểu khái niệm tuning trong hệ thống Vector Search.
-   Biết khi nào nên ưu tiên tốc độ và khi nào nên ưu tiên chất lượng.

------------------------------------------------------------------------

# 2. Vì sao cần tuning?

HNSW không chỉ là một thuật toán.

Khi xây dựng Vector Index, chúng ta có thể điều chỉnh nhiều tham số để
đạt sự cân bằng giữa:

-   Tốc độ tìm kiếm.
-   Độ chính xác (Recall).
-   Thời gian xây dựng Index.
-   Lượng bộ nhớ sử dụng.

Không có một cấu hình tốt nhất cho mọi hệ thống.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn xây dựng mạng lưới đường trong một thành phố.

-   Làm nhiều đường hơn → đi nhanh hơn nhưng tốn chi phí xây dựng.
-   Làm ít đường hơn → tiết kiệm nhưng dễ tắc.

Các tham số của HNSW cũng hoạt động theo cách tương tự.

------------------------------------------------------------------------

# 4. Tham số `M`

`M` quyết định số lượng kết nối (edges) mà mỗi node có thể giữ.

-   `M` nhỏ:
    -   Ít cạnh.
    -   Ít bộ nhớ.
    -   Tìm kiếm chậm hơn hoặc Recall thấp hơn.
-   `M` lớn:
    -   Nhiều cạnh.
    -   Tốn RAM hơn.
    -   Dễ tìm được đường đi tốt hơn.

------------------------------------------------------------------------

# 5. Tham số `efConstruction`

`efConstruction` ảnh hưởng đến **quá trình xây dựng graph**.

Giá trị càng lớn:

-   Graph được xây dựng cẩn thận hơn.
-   Recall thường cao hơn.
-   Thời gian tạo Index lâu hơn.

Điều này chỉ ảnh hưởng khi **xây dựng hoặc cập nhật Index**.

------------------------------------------------------------------------

# 6. Tham số `efSearch`

`efSearch` ảnh hưởng đến **quá trình truy vấn**.

Giá trị càng lớn:

-   Duyệt nhiều node hơn.
-   Recall tăng.
-   Độ trễ truy vấn cũng tăng.

Đây là tham số thường được điều chỉnh để cân bằng tốc độ và chất lượng.

------------------------------------------------------------------------

# 7. Trade-off

  Tham số          Tăng giá trị sẽ...
  ---------------- -------------------------------
  M                Tăng RAM, tăng Recall
  efConstruction   Tăng thời gian xây Index
  efSearch         Tăng Recall nhưng tăng độ trễ

------------------------------------------------------------------------

# 8. Ví dụ trực quan

Giả sử bạn tìm đường trong một khu rừng.

-   `M` giống số lượng lối mòn được mở.
-   `efConstruction` giống việc khảo sát địa hình trước khi mở đường.
-   `efSearch` giống số lượng lối mòn bạn sẵn sàng thử khi tìm đường.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

1.  Luôn đặt các tham số ở mức cao nhất.
2.  Chỉ đo tốc độ mà không đo Recall.
3.  Không benchmark với dữ liệu thực tế.
4.  Tăng `efSearch` quá cao làm tăng độ trễ không cần thiết.

------------------------------------------------------------------------

# 10. Best Practices

-   Bắt đầu với cấu hình mặc định của hệ thống.
-   Đo Recall và độ trễ trên dữ liệu thật.
-   Điều chỉnh từng tham số một để đánh giá tác động.
-   Ghi lại kết quả benchmark trước khi triển khai production.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

-   `M` dùng để làm gì?
-   `efSearch` ảnh hưởng đến giai đoạn nào?

## Mức 2

-   Vì sao `efConstruction` chỉ tác động khi tạo Index?

## Mức 3

-   Nếu hệ thống cần độ chính xác cao hơn nhưng vẫn phải giữ độ trễ
    thấp, bạn sẽ thử điều chỉnh tham số nào trước? Vì sao?

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Bạn nên chuyển sang Chặng 14 khi:

-   Phân biệt được vai trò của `M`, `efConstruction` và `efSearch`.
-   Hiểu rằng tuning luôn là bài toán đánh đổi (trade-off).
-   Biết cách tiếp cận benchmark thay vì chỉ dựa vào cảm tính.
