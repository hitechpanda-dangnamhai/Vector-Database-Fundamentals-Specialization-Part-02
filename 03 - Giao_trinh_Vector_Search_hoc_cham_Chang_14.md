# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 14

# Chặng 14 --- Quantization: Giảm bộ nhớ cho Vector Search

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao vector tiêu tốn nhiều RAM.
-   Hiểu Quantization là gì.
-   Phân biệt Scalar Quantization và Binary Quantization.
-   Hiểu trade-off giữa bộ nhớ, tốc độ và Recall.

------------------------------------------------------------------------

# 2. Bài toán

Giả sử:

-   100 triệu vector
-   Mỗi vector 1536 chiều
-   Mỗi chiều dùng số thực 32-bit (4 byte)

Dung lượng lưu trữ sẽ rất lớn, có thể lên tới hàng trăm GB chỉ cho phần
vector.

Vì vậy cần một cách **nén vector** mà vẫn giữ được chất lượng tìm kiếm ở
mức chấp nhận được.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn có một bức ảnh độ phân giải rất cao.

Bạn có thể:

-   Giữ nguyên ảnh gốc → chất lượng cao, dung lượng lớn.
-   Nén ảnh → nhỏ hơn, nhưng mất một phần chi tiết.

Quantization cũng làm điều tương tự với vector.

------------------------------------------------------------------------

# 4. Quantization là gì?

Quantization là kỹ thuật giảm lượng dữ liệu cần để biểu diễn một vector.

Mục tiêu:

-   Giảm RAM.
-   Giảm kích thước Index.
-   Tăng tốc xử lý.

Đổi lại có thể giảm một phần Recall.

------------------------------------------------------------------------

# 5. Scalar Quantization

Ý tưởng:

Thay vì lưu mỗi chiều bằng số thực 32-bit, chuyển thành số nguyên với độ
chính xác thấp hơn.

Ví dụ:

    0.812345

    ↓

    81

Ưu điểm:

-   Tiết kiệm bộ nhớ.
-   Dễ triển khai.

Nhược điểm:

-   Mất một phần độ chính xác.

------------------------------------------------------------------------

# 6. Binary Quantization

Ý tưởng:

Biểu diễn vector bằng các bit.

Ví dụ:

    [0.8, -0.2, 0.5]

    ↓

    101

Ưu điểm:

-   Giảm bộ nhớ rất mạnh.
-   Tăng tốc tính toán.

Nhược điểm:

-   Recall thường giảm nhiều hơn Scalar Quantization.

------------------------------------------------------------------------

# 7. Trade-off

  Phương pháp           RAM        Tốc độ      Recall
  --------------------- ---------- ----------- ----------------
  Float32               Cao        Chuẩn       Cao nhất
  Scalar Quantization   Thấp hơn   Nhanh hơn   Giảm nhẹ
  Binary Quantization   Rất thấp   Rất nhanh   Giảm nhiều hơn

Không có lựa chọn tốt nhất cho mọi hệ thống.

------------------------------------------------------------------------

# 8. Khi nào nên dùng?

Nên cân nhắc Quantization khi:

-   Có hàng chục hoặc hàng trăm triệu vector.
-   Chi phí RAM quá cao.
-   Chấp nhận giảm nhẹ Recall để đổi lấy hiệu năng.

Nếu dữ liệu nhỏ hoặc yêu cầu chính xác tuyệt đối, có thể không cần
Quantization.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

1.  Cho rằng nén luôn tốt hơn.
2.  Không đo Recall sau khi Quantization.
3.  Dùng Binary Quantization cho bài toán cần độ chính xác rất cao.
4.  Tối ưu bộ nhớ nhưng bỏ qua chất lượng kết quả.

------------------------------------------------------------------------

# 10. Best Practices

-   Benchmark trước và sau khi Quantization.
-   Theo dõi Recall, độ trễ và RAM cùng lúc.
-   Chọn kỹ thuật phù hợp với mục tiêu hệ thống.
-   Không áp dụng Quantization chỉ vì "đang là xu hướng".

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

-   Quantization là gì?

## Mức 2

-   Scalar Quantization khác Binary Quantization ở điểm nào?

## Mức 3

-   Trong trường hợp nào bạn sẽ chấp nhận giảm Recall để tiết kiệm RAM?

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Bạn nên chuyển sang Chặng 15 khi:

-   Hiểu mục tiêu của Quantization.
-   Biết ưu và nhược điểm của từng kỹ thuật.
-   Hiểu rằng Quantization luôn là một bài toán đánh đổi.
