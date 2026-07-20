# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần III --- Chặng 44

# Recursive Reasoning

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao một lần suy luận thường không đủ.
-   Phân biệt Reasoning và Retrieval.
-   Hiểu Recursive Reasoning và Iterative Reasoning.
-   Biết cách xây dựng vòng lặp suy luận - kiểm chứng.
-   Hiểu vai trò của Reflection trong AI Coding.

------------------------------------------------------------------------

# 2. Retrieval ≠ Reasoning

Hai khái niệm này thường bị nhầm lẫn.

**Retrieval** trả lời câu hỏi:

> "Cần lấy thông tin nào?"

**Reasoning** trả lời câu hỏi:

> "Dựa trên thông tin đó, nên kết luận gì?"

Ví dụ:

-   Retrieval tìm thấy tài liệu về OAuth.
-   Reasoning quyết định cách tích hợp OAuth vào hệ thống hiện tại.

------------------------------------------------------------------------

# 3. Vì sao cần nhiều vòng suy luận?

Một yêu cầu như:

> "Thêm cơ chế phân quyền theo vai trò và theo tài nguyên."

đòi hỏi AI phải:

-   Hiểu yêu cầu.
-   Đưa ra giả thuyết thiết kế.
-   Kiểm tra với Business Rule.
-   Đánh giá tác động.
-   Điều chỉnh giải pháp.

Một lần suy luận khó bao quát toàn bộ quá trình này.

------------------------------------------------------------------------

# 4. Recursive Reasoning

Ý tưởng:

``` text
Question
    │
    ▼
Reason
    │
    ▼
Evaluate
    │
    ├── Đủ tốt → Output
    └── Chưa đủ → Reason tiếp
```

Kết quả của một vòng suy luận trở thành đầu vào cho vòng tiếp theo.

------------------------------------------------------------------------

# 5. Iterative Reasoning

Khác với việc suy luận sâu theo một nhánh, Iterative Reasoning nhấn mạnh
việc cải tiến dần.

``` text
Draft 1
   │
Review
   │
Improve
   │
Draft 2
   │
Review
   │
Draft 3
```

Mỗi vòng hướng tới chất lượng tốt hơn.

------------------------------------------------------------------------

# 6. Reflection Loop

Reflection là bước tự đánh giá.

Ví dụ:

-   Có bỏ sót yêu cầu nào không?
-   Có vi phạm Business Rule không?
-   Có giải pháp đơn giản hơn không?

Reflection giúp phát hiện lỗi trước khi thực thi.

------------------------------------------------------------------------

# 7. Hypothesis & Verification

Một quy trình phổ biến:

``` text
Observation
     │
Hypothesis
     │
Verification
     │
Accepted?
   ├── Yes → Continue
   └── No  → New Hypothesis
```

Điều này đặc biệt hữu ích khi bài toán có nhiều phương án thiết kế.

------------------------------------------------------------------------

# 8. Kết hợp với Retrieval

Recursive Reasoning thường hoạt động cùng Recursive Retrieval.

``` text
Question
    │
Retrieve
    │
Reason
    │
Need more information?
    ├── Yes → Retrieve again
    └── No  → Continue reasoning
```

Suy luận và truy xuất hỗ trợ lẫn nhau.

------------------------------------------------------------------------

# 9. Giới hạn

Recursive Reasoning cần kiểm soát:

-   Số vòng lặp.
-   Thời gian.
-   Token.
-   Chi phí.

Không phải mọi nhiệm vụ đều cần suy luận nhiều vòng.

------------------------------------------------------------------------

# 10. Best Practices

-   Tách Retrieval khỏi Reasoning.
-   Đánh giá sau mỗi vòng.
-   Lưu lại các quyết định quan trọng.
-   Dừng khi đạt tiêu chí chất lượng.
-   Kết hợp với Planning Engine.

------------------------------------------------------------------------

# 11. Sai lầm thường gặp

1.  Suy luận lặp lại nhưng không cải thiện.
2.  Không có bước kiểm chứng.
3.  Dùng quá nhiều vòng cho bài toán đơn giản.
4.  Không ghi lại lý do của quyết định.

------------------------------------------------------------------------

# 12. Self-check

-   Retrieval và Reasoning khác nhau ở điểm nào?
-   Reflection Loop giúp cải thiện chất lượng ra sao?
-   Thiết kế một vòng lặp Reasoning cho tính năng "Quản lý quyền truy
    cập".

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Chặng 45 sẽ trình bày Adaptive Context: cách hệ thống tự điều chỉnh
lượng và loại context theo mục tiêu, nhiệm vụ và trạng thái của quá
trình suy luận.
