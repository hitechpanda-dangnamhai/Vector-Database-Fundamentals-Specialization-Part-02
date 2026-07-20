# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần III --- Chặng 42

# Hierarchical Memory

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao AI cần nhiều tầng bộ nhớ.
-   Phân biệt Working Memory, Episodic Memory, Semantic Memory và
    Long-term Memory.
-   Hiểu cách Memory Routing hoạt động.
-   Biết vai trò của Hierarchical Memory trong việc giảm Context
    Explosion.

------------------------------------------------------------------------

# 2. Vì sao cần Hierarchical Memory?

Một hệ thống AI không thể giữ mọi thông tin trong context của mỗi lần
suy luận.

Thay vào đó, thông tin nên được phân loại theo:

-   Mức độ quan trọng.
-   Tần suất sử dụng.
-   Thời gian tồn tại.
-   Phạm vi ảnh hưởng.

Đây là ý tưởng cốt lõi của Hierarchical Memory.

------------------------------------------------------------------------

# 3. Mental Model

Hãy liên tưởng đến con người.

-   Bạn nhớ số điện thoại vừa đọc trong vài giây.
-   Bạn nhớ cuộc họp tuần trước trong vài tuần.
-   Bạn nhớ ngôn ngữ mẹ đẻ trong nhiều năm.

Các loại ký ức có thời gian và mục đích khác nhau.

------------------------------------------------------------------------

# 4. Các tầng bộ nhớ

## Working Memory

Lưu thông tin đang sử dụng trong lần suy luận hiện tại.

Ví dụ:

-   Task hiện tại.
-   Context Retrieval.
-   Kết quả trung gian.

------------------------------------------------------------------------

## Episodic Memory

Lưu các "sự kiện".

Ví dụ:

-   Phiên làm việc.
-   Quyết định của Planner.
-   Lịch sử sửa lỗi.

------------------------------------------------------------------------

## Semantic Memory

Lưu tri thức ổn định.

Ví dụ:

-   Business Rule.
-   Kiến trúc.
-   Coding Convention.
-   Domain Knowledge.

------------------------------------------------------------------------

## Long-term Memory

Lưu dữ liệu ít thay đổi nhưng có giá trị lâu dài.

Ví dụ:

-   Tài liệu thiết kế.
-   Quy trình.
-   Chính sách.
-   Kiến thức của tổ chức.

------------------------------------------------------------------------

# 5. Memory Routing

Không phải mọi truy vấn đều cần tìm trong toàn bộ bộ nhớ.

Ví dụ:

``` text
Question
    │
    ▼
Memory Router
    ├── Working
    ├── Episodic
    ├── Semantic
    └── Long-term
```

Router quyết định nơi cần truy xuất trước.

------------------------------------------------------------------------

# 6. Memory Retrieval

Quá trình truy xuất có thể kết hợp:

-   Metadata.
-   Vector Search.
-   Graph Navigation.
-   Keyword Search.
-   Structured Query.

Mỗi loại bộ nhớ có thể dùng cơ chế truy xuất khác nhau.

------------------------------------------------------------------------

# 7. Memory Consolidation

Thông tin không nên nằm mãi trong Working Memory.

Ví dụ:

Working Memory

↓

Đánh giá

↓

Semantic hoặc Episodic Memory

Quá trình này giúp giảm tải bộ nhớ ngắn hạn.

------------------------------------------------------------------------

# 8. Memory Eviction

Không phải dữ liệu nào cũng cần giữ.

Có thể loại bỏ:

-   Cache hết hạn.
-   Kết quả trung gian không còn giá trị.
-   Thông tin trùng lặp.

Eviction giúp kiểm soát chi phí và dung lượng.

------------------------------------------------------------------------

# 9. Memory Compression

Một số dữ liệu có thể:

-   Tóm tắt.
-   Chuẩn hóa.
-   Gom nhóm.
-   Lưu dưới dạng cấu trúc.

Compression giúp giảm kích thước nhưng cần cân bằng với nguy cơ mất chi
tiết.

------------------------------------------------------------------------

# 10. Best Practices

-   Phân loại bộ nhớ theo mục đích.
-   Không dùng một kho lưu trữ cho mọi loại dữ liệu.
-   Theo dõi vòng đời của thông tin.
-   Kiểm tra chất lượng dữ liệu trước khi lưu lâu dài.
-   Đánh giá hiệu quả của Memory Retrieval.

------------------------------------------------------------------------

# 11. Sai lầm thường gặp

1.  Lưu mọi thứ vào cùng một nơi.
2.  Không có cơ chế xóa hoặc hợp nhất dữ liệu.
3.  Truy xuất mọi tầng bộ nhớ cho mọi câu hỏi.
4.  Không quản lý phiên bản tri thức.

------------------------------------------------------------------------

# 12. Self-check

-   Working Memory khác Semantic Memory ở điểm nào?
-   Vì sao cần Memory Consolidation?
-   Thiết kế Hierarchical Memory cho một AI Coding Platform.

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Chặng 43 sẽ trình bày Recursive Retrieval: cách AI truy xuất tri thức
theo nhiều bước thay vì chỉ thực hiện một lần tìm kiếm.
