# Giáo trình AI Coding & AI Software Engineering (Học chậm) --- Phần II

# Chặng 26 --- Context Engineering cho AI Coding

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao AI Coding thất bại dù mô hình rất mạnh.
-   Phân biệt Prompt Engineering và Context Engineering.
-   Hiểu các loại context cần cho AI lập trình.
-   Biết cách xây dựng pipeline cung cấp context tối ưu.

------------------------------------------------------------------------

# 2. Vấn đề

Nhiều người nghĩ:

> AI code kém vì model chưa đủ mạnh.

Trong thực tế, nguyên nhân phổ biến hơn là:

-   Thiếu context.
-   Sai context.
-   Context lỗi thời.
-   Context quá dài.

Một LLM không thể suy luận đúng nếu không nhìn thấy đúng bức tranh của
hệ thống.

------------------------------------------------------------------------

# 3. Prompt ≠ Context

## Prompt

Là yêu cầu trực tiếp.

Ví dụ:

> "Thêm chức năng đăng nhập bằng Google."

## Context

Là toàn bộ thông tin giúp AI hiểu hệ thống:

-   Kiến trúc.
-   Business Rule.
-   Coding Convention.
-   Dependencies.
-   API.
-   Database.
-   Các file liên quan.

Prompt chỉ là câu hỏi.

Context là thế giới mà AI cần hiểu.

------------------------------------------------------------------------

# 4. Mental Model

Hãy tưởng tượng bạn thuê một lập trình viên mới.

Bạn chỉ nói:

> "Thêm chức năng thanh toán."

Khả năng cao họ sẽ hỏi:

-   Hệ thống viết bằng gì?
-   Có framework nào?
-   Database ra sao?
-   Coding convention?
-   Module nào chịu trách nhiệm?

LLM cũng cần các thông tin tương tự.

------------------------------------------------------------------------

# 5. Các lớp Context

``` text
Business Context
        │
Architecture Context
        │
Repository Context
        │
Dependency Context
        │
Task Context
        │
Current Conversation
```

Không phải mọi lớp đều cần cho mọi tác vụ.

------------------------------------------------------------------------

# 6. Context Engineering

Context Engineering là quá trình:

1.  Xác định thông tin cần thiết.
2.  Truy xuất đúng dữ liệu.
3.  Loại bỏ nhiễu.
4.  Tổ chức context theo cấu trúc dễ hiểu.
5.  Gửi đúng lượng context cho LLM.

Mục tiêu không phải là "nhiều context", mà là **đúng context**.

------------------------------------------------------------------------

# 7. Pipeline

``` text
Developer Task
      │
      ▼
Task Analysis
      │
      ▼
Context Retrieval
      │
      ▼
Ranking & Filtering
      │
      ▼
Context Assembly
      │
      ▼
LLM
```

------------------------------------------------------------------------

# 8. Vai trò của Retrieval

Nguồn context có thể gồm:

-   Repository Graph.
-   AST.
-   Documentation.
-   Git History.
-   Issue Tracker.
-   Business Rules.
-   Vector Database.

LLM không nên đọc toàn bộ repository.

------------------------------------------------------------------------

# 9. Best Practices

-   Chia context thành nhiều lớp.
-   Truy xuất theo nhu cầu.
-   Version hóa context.
-   Theo dõi token và độ chính xác.
-   Đánh giá chất lượng đầu ra sau mỗi thay đổi.

------------------------------------------------------------------------

# 10. Sai lầm thường gặp

1.  Nhét toàn bộ repository vào prompt.
2.  Chỉ dùng semantic search.
3.  Không xét dependency.
4.  Không cập nhật context khi mã nguồn thay đổi.

------------------------------------------------------------------------

# 11. Self-check

-   Prompt Engineering khác Context Engineering ở điểm nào?
-   Vì sao "đúng context" quan trọng hơn "nhiều context"?
-   Hãy thiết kế pipeline context cho một tác vụ thêm tính năng mới.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Chặng 27 sẽ xây dựng Repository Graph và Code Graph để AI hiểu cấu trúc
toàn bộ mã nguồn thay vì chỉ đọc từng file riêng lẻ.
