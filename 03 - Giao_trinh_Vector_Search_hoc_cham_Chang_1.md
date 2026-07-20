# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 1

# Chặng 1 --- Vì sao chúng ta cần Vector Search?

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu bài toán mà Vector Search sinh ra để giải quyết.
-   Phân biệt Keyword Search và Vector Search.
-   Chưa cần biết AI hay Embedding vẫn có thể hiểu vấn đề.

------------------------------------------------------------------------

# 2. Tại sao cần học phần này?

Giả sử bạn vào một cửa hàng quần áo.

Trong đầu bạn nghĩ:

> "Mình muốn một chiếc áo giống chiếc mình từng thấy."

Bạn **không biết tên** chiếc áo.

Bạn **không biết từ khóa**.

Keyword Search gần như bó tay.

Đây chính là bài toán mà Vector Search ra đời để giải quyết.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng:

-   Keyword Search giống một nhân viên chỉ hiểu **đúng từ bạn nói**.
-   Vector Search giống một nhân viên **hiểu ý bạn muốn nói**.

Keyword Search hỏi:

> "Bạn gõ đúng tên chưa?"

Vector Search hỏi:

> "Ý bạn có phải là cái này không?"

------------------------------------------------------------------------

# 4. Định nghĩa đơn giản

Vector Search là cách tìm dữ liệu theo **ý nghĩa**, thay vì tìm theo từ
khóa giống nhau.

------------------------------------------------------------------------

# 5. Định nghĩa kỹ thuật

Vector Search chuyển dữ liệu thành các vector số học.

Khi truy vấn, hệ thống cũng chuyển câu hỏi thành một vector.

Sau đó tính xem vector nào gần nhau nhất.

Vector gần nhau ⇒ dữ liệu có ý nghĩa gần nhau.

------------------------------------------------------------------------

# 6. Liên hệ với phần trước

Phần 0 cho biết cách học.

Phần 1 cho biết toàn bộ lộ trình.

Đến đây chúng ta mới bắt đầu học kiến thức đầu tiên.

Sau chương này chúng ta sẽ học:

Embedding.

------------------------------------------------------------------------

# 7. Ví dụ cực nhỏ

Có ba sản phẩm

-   Táo đỏ
-   Táo xanh
-   Xe máy

Bạn tìm:

> "Một loại trái cây màu đỏ"

Keyword Search có thể thất bại.

Vector Search vẫn có thể trả về:

-   Táo đỏ

vì hiểu ngữ nghĩa.

------------------------------------------------------------------------

# 8. Code tối thiểu

``` python
products = [
    "Red Apple",
    "Green Apple",
    "Motorbike"
]

query = "A red fruit"

print("Sau này Vector Search sẽ tìm được:", query)
```

Output kỳ vọng

    Red Apple

Đây chỉ là minh họa ý tưởng. Chúng ta chưa thực sự dùng AI.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

1.  Nghĩ Vector Search thay thế hoàn toàn Keyword Search.
2.  Nghĩ Vector Search luôn chính xác 100%.
3.  Học HNSW trước khi hiểu bài toán.

------------------------------------------------------------------------

# 10. Câu cần thuộc

> Keyword Search tìm theo chữ.

> Vector Search tìm theo ý nghĩa.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

-   Vector Search giải quyết bài toán gì?

## Mức 2

-   Giải thích sự khác nhau giữa Keyword Search và Vector Search bằng
    lời của bạn.

## Mức 3

-   Hãy nghĩ một ví dụ mà Keyword Search thất bại nhưng Vector Search
    thành công.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Chỉ chuyển sang Chặng 2 khi bạn có thể:

-   Giải thích vì sao cần Vector Search.
-   Tự nghĩ được ít nhất hai ví dụ thực tế.
