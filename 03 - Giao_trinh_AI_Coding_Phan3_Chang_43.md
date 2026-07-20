# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần III --- Chặng 43

# Recursive Retrieval

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao một lần Retrieval thường không đủ.
-   Phân biệt Single-pass Retrieval và Recursive Retrieval.
-   Hiểu Multi-hop Retrieval.
-   Biết cách xây dựng Retrieval Pipeline nhiều bước.
-   Hiểu vai trò của Recursive Retrieval trong AI Coding.

------------------------------------------------------------------------

# 2. Vấn đề

Giả sử AI cần sửa một tính năng.

Để làm được điều đó, AI phải biết:

-   Module nào liên quan?
-   Business Rule nằm ở đâu?
-   API nào đang gọi?
-   Schema nào bị ảnh hưởng?

Một truy vấn duy nhất thường không thể trả lời hết.

------------------------------------------------------------------------

# 3. Single-pass Retrieval

Pipeline đơn giản:

``` text
Question
   │
   ▼
Vector Search
   │
   ▼
Context
   │
   ▼
LLM
```

Ưu điểm:

-   Nhanh.
-   Đơn giản.

Nhược điểm:

-   Dễ bỏ sót thông tin.
-   Không phù hợp với dự án lớn.

------------------------------------------------------------------------

# 4. Recursive Retrieval

Ý tưởng:

``` text
Question
    │
    ▼
Retrieve
    │
    ▼
Đánh giá
    │
    ├── Đủ thông tin → LLM
    └── Chưa đủ → Truy vấn tiếp
```

Quá trình truy xuất diễn ra theo nhiều vòng.

------------------------------------------------------------------------

# 5. Multi-hop Retrieval

Ví dụ:

Đăng nhập OAuth

↓

Auth Service

↓

User Service

↓

Database Schema

↓

Permission Rule

Mỗi bước mở ra một truy vấn mới.

------------------------------------------------------------------------

# 6. Query Expansion

Từ một truy vấn ban đầu:

"OAuth"

Có thể mở rộng thành:

-   OAuth Provider
-   Token Service
-   Session
-   User Mapping
-   Permission

Expansion giúp tăng khả năng tìm đúng tri thức.

------------------------------------------------------------------------

# 7. Progressive Context Building

Không nạp toàn bộ context ngay từ đầu.

Thay vào đó:

``` text
Round 1
↓

Round 2

↓

Round 3

↓

Final Context
```

Mỗi vòng chỉ bổ sung phần còn thiếu.

------------------------------------------------------------------------

# 8. Retrieval Budget

Recursive Retrieval cần giới hạn:

-   Số vòng lặp.
-   Token.
-   Thời gian.
-   Chi phí.

Nếu không, hệ thống có thể truy xuất quá nhiều.

------------------------------------------------------------------------

# 9. Stopping Criteria

Có thể dừng khi:

-   Đã đủ context.
-   Không tìm thấy tài liệu mới.
-   Hết ngân sách.
-   Độ liên quan giảm dưới ngưỡng.

Tiêu chí dừng rất quan trọng để cân bằng chi phí và chất lượng.

------------------------------------------------------------------------

# 10. Kết hợp với Graph of Graphs

Recursive Retrieval có thể đi qua nhiều tầng:

``` text
Organization
   │
Product
   │
Service
   │
Module
   │
File
   │
Symbol
```

Mỗi tầng quyết định truy vấn kế tiếp.

------------------------------------------------------------------------

# 11. Best Practices

-   Bắt đầu từ truy vấn hẹp.
-   Mở rộng có kiểm soát.
-   Theo dõi Retrieval Budget.
-   Ghi lại chuỗi truy xuất để dễ phân tích.
-   Kết hợp Retrieval với Planning.

------------------------------------------------------------------------

# 12. Sai lầm thường gặp

1.  Truy xuất quá sâu.
2.  Không có tiêu chí dừng.
3.  Mở rộng truy vấn không liên quan.
4.  Đưa toàn bộ kết quả vào context cuối.

------------------------------------------------------------------------

# 13. Self-check

-   Vì sao Recursive Retrieval hiệu quả hơn trên dự án lớn?
-   Query Expansion có lợi và có hại ở điểm nào?
-   Thiết kế một Retrieval Pipeline cho hệ thống microservice.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 44 sẽ giới thiệu Recursive Reasoning: cách AI suy luận nhiều vòng
dựa trên kết quả của Recursive Retrieval để giải quyết các bài toán phức
tạp.
