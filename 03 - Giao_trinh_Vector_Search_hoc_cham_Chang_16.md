# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 16

# Chặng 16 --- Đánh giá chất lượng Vector Search

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao cần đánh giá hệ thống tìm kiếm.
-   Biết các chỉ số Recall, Precision, F1, MRR và NDCG.
-   Hiểu cách xây dựng bộ benchmark.
-   Biết cách đánh giá trước và sau khi tối ưu hệ thống.

------------------------------------------------------------------------

# 2. Vì sao cần Benchmark?

Một hệ thống có thể:

-   Rất nhanh nhưng kết quả kém.
-   Rất chính xác nhưng quá chậm.

Trong production, chúng ta phải **đo lường**, không chỉ dựa vào cảm
giác.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn có hai đầu bếp.

-   Người A nấu rất nhanh.
-   Người B nấu chậm hơn nhưng ngon hơn.

Nếu không có tiêu chí chấm điểm, bạn không thể biết ai phù hợp hơn.

Benchmark của Vector Search cũng có vai trò tương tự.

------------------------------------------------------------------------

# 4. Recall

Recall trả lời câu hỏi:

> Hệ thống tìm được bao nhiêu kết quả đúng?

Ví dụ:

-   Có 10 tài liệu liên quan.
-   Hệ thống tìm được 8.

Recall = 8 / 10 = 80%.

Recall cao giúp giảm nguy cơ bỏ sót thông tin.

------------------------------------------------------------------------

# 5. Precision

Precision trả lời:

> Trong các kết quả trả về, có bao nhiêu kết quả thực sự đúng?

Ví dụ:

-   Trả về 10 tài liệu.
-   Chỉ 7 tài liệu đúng.

Precision = 7 / 10 = 70%.

------------------------------------------------------------------------

# 6. F1 Score

F1 Score cân bằng giữa Recall và Precision.

Nếu chỉ tăng Recall bằng cách trả về rất nhiều tài liệu, Precision có
thể giảm.

F1 giúp đánh giá cân bằng hơn.

------------------------------------------------------------------------

# 7. MRR

MRR (Mean Reciprocal Rank) đánh giá:

> Kết quả đúng đầu tiên xuất hiện ở vị trí nào?

Nếu kết quả đúng đứng đầu danh sách, MRR sẽ cao.

MRR rất hữu ích cho chatbot và RAG.

------------------------------------------------------------------------

# 8. NDCG

NDCG (Normalized Discounted Cumulative Gain) đánh giá:

-   Thứ hạng của kết quả.
-   Mức độ liên quan của từng kết quả.

Nó phù hợp khi tài liệu có nhiều mức độ liên quan khác nhau.

------------------------------------------------------------------------

# 9. Quy trình Benchmark

``` text
Query Set
    │
    ▼
Ground Truth
    │
    ▼
Vector Search
    │
    ▼
Đo Recall
Đo Precision
Đo Latency
Đo MRR
Đo NDCG
```

------------------------------------------------------------------------

# 10. A/B Testing

Ví dụ:

-   Model A: `text-embedding-3-small`
-   Model B: `text-embedding-3-large`

Không nên kết luận chỉ bằng một vài truy vấn.

Hãy chạy cùng một tập benchmark rồi so sánh các chỉ số.

------------------------------------------------------------------------

# 11. Sai lầm thường gặp

1.  Chỉ đo độ trễ mà không đo chất lượng.
2.  Chỉ thử trên vài truy vấn "đẹp".
3.  Không có Ground Truth.
4.  Thay đổi nhiều yếu tố cùng lúc khiến khó xác định nguyên nhân.

------------------------------------------------------------------------

# 12. Best Practices

-   Xây dựng bộ truy vấn đại diện.
-   Lưu Ground Truth.
-   So sánh nhiều phiên bản embedding.
-   Đánh giá Recall và Latency cùng lúc.
-   Theo dõi kết quả sau mỗi lần thay đổi hệ thống.

------------------------------------------------------------------------

# 13. Self-check

## Mức 1

-   Recall khác Precision ở điểm nào?

## Mức 2

-   Khi nào MRR quan trọng hơn Recall?

## Mức 3

-   Hãy thiết kế một bộ benchmark đơn giản cho hệ thống Product Search.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Bạn nên chuyển sang Chặng 17 khi:

-   Hiểu các chỉ số đánh giá chính.
-   Biết cách xây dựng benchmark.
-   Có thể giải thích vì sao tối ưu hệ thống phải dựa trên số liệu.
