# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 20

# Chặng 20 --- Context Explosion: Vì sao càng nhiều Context chưa chắc càng tốt?

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu hiện tượng Context Explosion.
-   Biết vì sao Context Window của LLM là tài nguyên hữu hạn.
-   Hiểu các kỹ thuật Context Selection, Context Compression và Dynamic
    Context Assembly.
-   Biết cách giảm chi phí mà vẫn duy trì chất lượng câu trả lời.

------------------------------------------------------------------------

# 2. Context Explosion là gì?

Một sai lầm phổ biến là:

> "Càng đưa nhiều tài liệu vào LLM thì câu trả lời sẽ càng tốt."

Trong thực tế, điều này thường **không đúng**.

Khi lượng context tăng quá lớn:

-   Chi phí token tăng.
-   Độ trễ tăng.
-   LLM phải xử lý nhiều thông tin nhiễu.
-   Các tài liệu quan trọng có thể bị "chìm" giữa rất nhiều nội dung ít
    liên quan.

Hiện tượng này được gọi là **Context Explosion**.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn hỏi một chuyên gia:

> "Làm sao tối ưu HNSW?"

Có hai cách trả lời:

### Cách A

Đưa cho họ một cuốn sách 1.000 trang.

### Cách B

Đưa cho họ đúng 5 trang liên quan nhất.

Rõ ràng cách B hiệu quả hơn.

LLM cũng hoạt động tương tự.

------------------------------------------------------------------------

# 4. Context Window

LLM chỉ có thể xử lý một lượng token nhất định trong mỗi lần suy luận.

Ví dụ:

-   Prompt
-   System Prompt
-   Context
-   User Question
-   Output

Tất cả đều chia sẻ cùng một ngân sách token.

Nếu Context quá dài:

-   Chỗ dành cho câu trả lời sẽ ít hơn.
-   Chi phí tăng.
-   Khả năng tập trung vào thông tin quan trọng giảm.

------------------------------------------------------------------------

# 5. Context Selection

Ý tưởng:

Không đưa toàn bộ tài liệu vào LLM.

Chỉ chọn những đoạn có khả năng liên quan nhất.

Pipeline:

``` text
Query
   │
   ▼
Vector Search
Top 100
   │
   ▼
Ranking
Top 20
   │
   ▼
Selection
Top 5
   │
   ▼
LLM
```

------------------------------------------------------------------------

# 6. Context Compression

Đôi khi ngay cả Top 5 vẫn quá dài.

Có thể:

-   Tóm tắt từng đoạn.
-   Loại bỏ phần dư thừa.
-   Giữ lại các ý chính.

Mục tiêu:

Giảm token nhưng vẫn giữ thông tin quan trọng.

------------------------------------------------------------------------

# 7. Dynamic Context Assembly

Không phải truy vấn nào cũng cần cùng lượng context.

Ví dụ:

-   Câu hỏi đơn giản → 2 đoạn.
-   Câu hỏi kỹ thuật → 8 đoạn.
-   So sánh nhiều chủ đề → nhiều nguồn khác nhau.

Việc lắp ráp context nên phụ thuộc vào loại truy vấn thay vì một giá trị
cố định.

------------------------------------------------------------------------

# 8. Context Ranking

Không phải mọi đoạn đều quan trọng như nhau.

Có thể kết hợp:

-   Vector Score.
-   Keyword Score.
-   Metadata.
-   Re-ranking.

Để xác định đoạn nào nên được ưu tiên đưa vào Context Window.

------------------------------------------------------------------------

# 9. Best Practices

-   Truy xuất nhiều, nhưng chỉ gửi ít.
-   Re-rank trước khi tạo context.
-   Giới hạn kích thước context theo ngân sách token.
-   Đánh giá chất lượng sau mỗi thay đổi.
-   Theo dõi cả chất lượng và chi phí.

------------------------------------------------------------------------

# 10. Sai lầm thường gặp

1.  Đưa toàn bộ tài liệu vào LLM.
2.  Chọn số lượng chunk cố định cho mọi truy vấn.
3.  Không đo chi phí token.
4.  Không loại bỏ các đoạn trùng lặp.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

-   Context Explosion là gì?

## Mức 2

-   Context Selection khác Context Compression ở điểm nào?

## Mức 3

-   Thiết kế một pipeline giúp giảm chi phí token nhưng vẫn giữ chất
    lượng cho hệ thống RAG.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Sau chương này, bạn đã hiểu một trong những thách thức lớn nhất khi xây
dựng hệ thống AI hiện đại. Chặng tiếp theo sẽ giới thiệu các kiến trúc
phân cấp (Hierarchical Retrieval) và cách tổ chức tri thức để mở rộng
RAG trên kho dữ liệu rất lớn.
