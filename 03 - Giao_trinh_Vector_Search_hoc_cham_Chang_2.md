# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 2

# Chặng 2 --- Embedding: AI biến dữ liệu thành số như thế nào?

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Embedding là gì.
-   Biết vì sao AI phải chuyển dữ liệu thành các dãy số.
-   Hiểu mối quan hệ giữa Embedding và Vector Search.
-   Chuẩn bị nền tảng cho chương "Vector".

------------------------------------------------------------------------

# 2. Tại sao cần Embedding?

Máy tính không hiểu:

-   "Con mèo"
-   "Chiếc laptop"
-   "Tôi muốn mua áo"

Máy tính chỉ hiểu số.

Vì vậy trước khi tìm kiếm theo ngữ nghĩa, AI phải biến mọi dữ liệu thành
số.

Quá trình này gọi là **Embedding**.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng:

Mỗi đồ vật trong thế giới đều được gắn một tọa độ trên bản đồ.

Ví dụ:

    Táo đỏ      -> (1,2)
    Táo xanh    -> (1,3)
    Xe máy      -> (9,8)

Hai điểm càng gần nhau thì càng giống nhau.

Embedding chính là quá trình AI đặt những tọa độ đó.

------------------------------------------------------------------------

# 4. Định nghĩa đơn giản

Embedding là cách AI biến dữ liệu (text, ảnh, âm thanh...) thành một dãy
số để máy tính có thể xử lý.

------------------------------------------------------------------------

# 5. Định nghĩa kỹ thuật

Embedding là một vector nhiều chiều được sinh ra bởi một mô hình học
máy.

Các vector gần nhau thường mang ý nghĩa gần nhau.

Lưu ý:

-   Con số trong embedding không có ý nghĩa riêng lẻ.
-   Ý nghĩa nằm ở **toàn bộ vector**, không phải từng phần tử.

------------------------------------------------------------------------

# 6. Liên hệ với phần trước

Chặng trước trả lời:

> Vì sao cần Vector Search?

Chặng này trả lời:

> Muốn Vector Search hoạt động thì dữ liệu phải được chuyển thành gì?

Đáp án là:

Embedding.

------------------------------------------------------------------------

# 7. Ví dụ cực nhỏ

Giả sử AI sinh ra:

    Táo đỏ
    [0.90, 0.10]

    Táo xanh
    [0.88, 0.15]

    Xe máy
    [0.05, 0.98]

Chỉ cần nhìn bằng mắt cũng thấy:

Hai quả táo gần nhau hơn xe máy.

Đó là điều AI mong muốn.

------------------------------------------------------------------------

# 8. Code tối thiểu

``` python
# Đây KHÔNG phải embedding thật.
# Chỉ dùng để minh họa.

embeddings = {
    "Red Apple": [0.90, 0.10],
    "Green Apple": [0.88, 0.15],
    "Motorbike": [0.05, 0.98]
}

for name, vector in embeddings.items():
    print(name, vector)
```

Output

    Red Apple [0.9, 0.1]
    Green Apple [0.88, 0.15]
    Motorbike [0.05, 0.98]

------------------------------------------------------------------------

# 9. Ví dụ gần thực tế

Trong production, chúng ta không tự tạo vector.

Ta dùng embedding model như:

-   OpenAI `text-embedding-3-small`
-   OpenAI `text-embedding-3-large`
-   sentence-transformers
-   Voyage AI

Model sẽ tự sinh hàng trăm hoặc hàng nghìn chiều.

------------------------------------------------------------------------

# 10. Sai lầm thường gặp

### Sai lầm 1

Nghĩ mỗi số trong embedding đều có ý nghĩa.

Sai.

Ý nghĩa nằm ở toàn bộ vector.

------------------------------------------------------------------------

### Sai lầm 2

Tự thiết kế embedding bằng tay.

Production luôn dùng embedding model.

------------------------------------------------------------------------

### Sai lầm 3

Dùng hai embedding model khác nhau cho dữ liệu và câu hỏi.

Điều này làm Vector Search hoạt động rất kém.

------------------------------------------------------------------------

# 11. Câu cần thuộc

> Embedding biến dữ liệu thành vector.

> Vector Search chỉ làm việc với vector.

------------------------------------------------------------------------

# 12. Self-check

## Mức 1

Embedding là gì?

## Mức 2

Tại sao AI không tìm trực tiếp trên text?

## Mức 3

Giải thích vì sao dùng hai embedding model khác nhau là nguy hiểm.

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Bạn chỉ nên học Chặng 3 khi:

-   Có thể giải thích Embedding bằng lời của mình.
-   Biết vì sao máy tính cần vector.
-   Hiểu rằng Vector Search không chạy trực tiếp trên text.
