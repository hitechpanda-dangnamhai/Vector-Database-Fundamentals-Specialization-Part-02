# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 3

# Chặng 3 --- Vector: Dãy số này thực sự có ý nghĩa gì?

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu khái niệm **vector** trong AI.
-   Phân biệt **Embedding** và **Vector**.
-   Hiểu vì sao "gần nhau" lại có nghĩa là "giống nhau".
-   Chuẩn bị nền tảng để học Similarity Search.

------------------------------------------------------------------------

# 2. Tại sao cần học phần này?

Ở chương trước, chúng ta biết AI tạo ra **Embedding**.

Nhưng Embedding thực chất là gì?

Câu trả lời là:

> Embedding chính là **một vector**.

Nếu chưa hiểu vector, bạn sẽ không hiểu vì sao Vector Search hoạt động.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bản đồ thành phố.

Mỗi ngôi nhà có một tọa độ.

    A (2,3)
    B (3,4)
    C (9,9)

Nhà A gần nhà B.

Nhà A rất xa nhà C.

Vector cũng giống như vậy.

Mỗi dữ liệu đều có một "tọa độ" trong không gian nhiều chiều.

------------------------------------------------------------------------

# 4. Định nghĩa đơn giản

Vector là một dãy các con số dùng để mô tả một đối tượng.

Đối tượng càng giống nhau thì vector càng gần nhau.

------------------------------------------------------------------------

# 5. Định nghĩa kỹ thuật

Trong AI, vector thường là một mảng số thực:

``` text
[0.12, -0.56, 0.91, ...]
```

Số chiều có thể là:

-   384
-   768
-   1536
-   3072

...tùy embedding model.

Mỗi chiều không mang ý nghĩa riêng, nhưng toàn bộ vector biểu diễn ngữ
nghĩa của dữ liệu.

------------------------------------------------------------------------

# 6. Liên hệ với phần trước

Chặng 2 trả lời:

> AI tạo ra Embedding.

Chặng 3 trả lời:

> Embedding thực chất là một vector.

Chặng tiếp theo sẽ học:

Làm sao biết hai vector giống nhau?

------------------------------------------------------------------------

# 7. Ví dụ cực nhỏ

    Táo đỏ
    [1, 2]

    Táo xanh
    [2, 2]

    Xe máy
    [9, 8]

Nếu vẽ lên mặt phẳng:

    Y
    10 |
     9 |                 Xe máy
     8 |
     7 |
     6 |
     5 |
     4 |
     3 | Táo xanh
     2 | Táo đỏ
     1 |
        ---------------------------- X

Hai quả táo ở gần nhau hơn xe máy.

------------------------------------------------------------------------

# 8. Code tối thiểu

``` python
red_apple = [1, 2]
green_apple = [2, 2]
motorbike = [9, 8]

print(red_apple)
print(green_apple)
print(motorbike)
```

## Output

``` text
[1, 2]
[2, 2]
[9, 8]
```

Đây chỉ là vector minh họa.

Vector thật có hàng trăm hoặc hàng nghìn chiều.

------------------------------------------------------------------------

# 9. Code gần thực tế

``` python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

vector = model.encode("Red Apple")

print(len(vector))
```

Kết quả:

    384

Điều này nghĩa là câu `"Red Apple"` đã được biến thành vector 384 chiều.

------------------------------------------------------------------------

# 10. Sai lầm thường gặp

### Sai lầm 1

Nghĩ vector chỉ có 2 hoặc 3 chiều.

Thực tế production thường có hàng trăm đến hàng nghìn chiều.

### Sai lầm 2

Cho rằng từng chiều đều có ý nghĩa rõ ràng.

Thực tế chỉ toàn bộ vector mới mang ý nghĩa.

### Sai lầm 3

Nhìn hai vector bằng mắt để kết luận chúng giống nhau.

Trong thực tế cần dùng các metric như Cosine Similarity.

------------------------------------------------------------------------

# 11. Câu cần thuộc

> Embedding là một vector.

> Vector là cách máy tính biểu diễn ngữ nghĩa bằng các con số.

> Muốn biết hai vector giống nhau cần một phép đo.

------------------------------------------------------------------------

# 12. Self-check

## Mức 1

-   Vector là gì?

## Mức 2

-   Embedding và Vector khác nhau ở điểm nào?

## Mức 3

-   Vì sao vector thật thường có hàng nghìn chiều?

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Bạn chỉ nên chuyển sang Chặng 4 khi:

-   Hiểu Embedding là một vector.
-   Biết vector chỉ là cách biểu diễn dữ liệu.
-   Hiểu "gần nhau" chưa đủ, còn cần một cách đo khoảng cách.
