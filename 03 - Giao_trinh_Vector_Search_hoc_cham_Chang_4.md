# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 4

# Chặng 4 --- Similarity: Làm thế nào để biết hai Vector giống nhau?

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu khái niệm Similarity.
-   Biết sự khác nhau giữa Distance và Similarity.
-   Hiểu trực giác của Cosine Similarity.
-   Biết khi nào dùng Cosine, Euclidean và Dot Product.
-   Chuẩn bị nền tảng cho `$vectorSearch`.

------------------------------------------------------------------------

# 2. Tại sao cần học phần này?

Ở chương trước chúng ta đã có các vector.

Ví dụ:

``` text
Táo đỏ     [1, 2]
Táo xanh   [2, 2]
Xe máy     [9, 8]
```

Nhưng chỉ nhìn vào các con số, máy tính **không tự biết** vector nào
giống nhau.

Nó cần một **thước đo**.

Thước đo đó gọi là **Similarity Metric**.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn có ba ngôi nhà trên bản đồ.

Nếu hai ngôi nhà ở gần nhau thì bạn nói:

> "Hai nhà này gần."

Máy tính cũng làm điều tương tự.

Nó đo khoảng cách hoặc độ giống giữa các vector.

------------------------------------------------------------------------

# 4. Định nghĩa đơn giản

Similarity là cách đo xem hai vector giống nhau đến mức nào.

Giá trị càng lớn (hoặc khoảng cách càng nhỏ) thì hai dữ liệu càng giống
nhau.

------------------------------------------------------------------------

# 5. Định nghĩa kỹ thuật

Có ba metric phổ biến:

  -----------------------------------------------------------------------
  Metric             Ý tưởng                Thường dùng
  ------------------ ---------------------- -----------------------------
  Cosine Similarity  So sánh góc giữa hai   NLP, Embedding
                     vector                 

  Euclidean Distance Đo khoảng cách hình    Dữ liệu tọa độ
                     học                    

  Dot Product        Nhân từng chiều rồi    Một số embedding đã normalize
                     cộng                   
  -----------------------------------------------------------------------

MongoDB Atlas mặc định khuyến nghị **Cosine Similarity** cho hầu hết bài
toán NLP.

------------------------------------------------------------------------

# 6. Liên hệ với phần trước

Chặng 3 trả lời:

> Vector là gì?

Chặng này trả lời:

> Làm sao biết hai vector có giống nhau không?

Chặng tiếp theo sẽ học:

Quy trình 5 bước của Vector Search trong MongoDB Atlas.

------------------------------------------------------------------------

# 7. Ví dụ cực nhỏ

Cho hai vector:

``` text
A = [1, 2]

B = [2, 3]
```

Trực giác cho thấy:

A và B khá giống nhau.

Nếu có thêm:

``` text
C = [100, -50]
```

thì C rất khác A.

Similarity metric sẽ lượng hóa trực giác này thành con số.

------------------------------------------------------------------------

# 8. Giải thích Cosine Similarity

Cosine Similarity không đo độ dài.

Nó đo **góc** giữa hai vector.

-   Góc nhỏ → rất giống.
-   Góc khoảng 90° → gần như không liên quan.
-   Góc 180° → ngược hoàn toàn.

Đây là lý do Cosine rất phù hợp với embedding.

------------------------------------------------------------------------

# 9. Code tối thiểu

``` python
import math

a = [1, 2]
b = [2, 3]

dot = a[0]*b[0] + a[1]*b[1]

norm_a = math.sqrt(a[0]**2 + a[1]**2)
norm_b = math.sqrt(b[0]**2 + b[1]**2)

cosine = dot / (norm_a * norm_b)

print(round(cosine, 3))
```

Output dự kiến

``` text
0.992
```

Giá trị gần 1 nghĩa là hai vector rất giống nhau.

------------------------------------------------------------------------

# 10. Code gần thực tế

``` python
from sklearn.metrics.pairwise import cosine_similarity

vectors = [
    [1, 2],
    [2, 3],
]

score = cosine_similarity([vectors[0]], [vectors[1]])

print(score)
```

Trong production, các vector thường có 384, 768 hoặc 1536 chiều.

------------------------------------------------------------------------

# 11. Sai lầm thường gặp

### Sai lầm 1

Nhầm Distance với Similarity.

Khoảng cách nhỏ thường tương ứng với độ giống lớn, nhưng hai khái niệm
không giống nhau.

### Sai lầm 2

Nghĩ Cosine luôn là lựa chọn tốt nhất.

Một số mô hình được huấn luyện cho Dot Product hoặc Euclidean.

Cần chọn metric phù hợp với embedding model.

### Sai lầm 3

So sánh vector bằng mắt.

Trong thực tế luôn dùng metric toán học.

------------------------------------------------------------------------

# 12. Câu cần thuộc

> Vector chỉ là dữ liệu.

> Similarity mới quyết định vector nào giống nhau.

> MongoDB Atlas thường dùng Cosine Similarity cho embedding văn bản.

------------------------------------------------------------------------

# 13. Self-check

## Mức 1

-   Similarity là gì?
-   Cosine Similarity đo điều gì?

## Mức 2

-   Vì sao Cosine thường phù hợp hơn Euclidean cho NLP?

## Mức 3

-   Nếu thay đổi embedding model, vì sao có thể phải thay đổi metric?

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Bạn chỉ nên chuyển sang Chặng 5 khi:

-   Hiểu sự khác nhau giữa Distance và Similarity.
-   Biết Cosine Similarity đo góc giữa hai vector.
-   Hiểu rằng Vector Search cần một metric để xếp hạng kết quả.
