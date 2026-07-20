# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần II --- Chặng 31

# Hierarchical Code Retrieval

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu giới hạn của Flat Retrieval.
-   Hiểu Hierarchical Code Retrieval là gì.
-   Biết cách tổ chức repository thành nhiều tầng.
-   Hiểu Progressive Retrieval và Adaptive Retrieval Depth.
-   Chuẩn bị nền tảng cho Graph of Graphs.

------------------------------------------------------------------------

# 2. Vấn đề của Flat Retrieval

Giả sử repository có:

-   80.000 file
-   5 triệu dòng code
-   600 microservices
-   2.000 package

Nếu mỗi lần AI đều tìm kiếm trên toàn bộ repository thì:

-   Chi phí tăng.
-   Recall giảm.
-   Precision giảm.
-   Context Ranking khó hơn.
-   Latency cao.

Đây gọi là Flat Retrieval.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn cần tìm một cuốn sách trong thư viện quốc gia.

Có hai cách:

### Flat Search

Tìm trực tiếp trong hàng triệu cuốn sách.

### Hierarchical Search

Quốc gia

↓

Thành phố

↓

Thư viện

↓

Kệ sách

↓

Cuốn sách

Cách thứ hai nhanh hơn rất nhiều.

Repository cũng tương tự.

------------------------------------------------------------------------

# 4. Hierarchical Repository

Repository có thể chia thành nhiều tầng.

``` text
Organization
│
├── Product
│
├── Service
│
├── Module
│
├── Package
│
├── File
│
└── Symbol
```

AI không cần xuống ngay tầng cuối.

------------------------------------------------------------------------

# 5. Progressive Retrieval

Thay vì:

Repository

↓

File

AI sẽ:

Repository

↓

Product

↓

Service

↓

Module

↓

Package

↓

File

↓

Function

Mỗi bước giúp giảm không gian tìm kiếm.

------------------------------------------------------------------------

# 6. Adaptive Retrieval Depth

Không phải task nào cũng cần xuống Function Level.

Ví dụ:

### Đổi README

Chỉ cần:

Repository

↓

Documentation

------------------------------------------------------------------------

### Thêm API

Có thể cần:

Repository

↓

Service

↓

Module

↓

Controller

↓

Service

↓

Repository

------------------------------------------------------------------------

### Refactor

Có thể cần:

Repository

↓

Package

↓

File

↓

Class

↓

Method

↓

AST

AI nên quyết định độ sâu dựa trên loại tác vụ.

------------------------------------------------------------------------

# 7. Context Budget Allocation

LLM có giới hạn context.

Do đó cần phân bổ "ngân sách context".

Ví dụ:

40%

Business Rule

30%

Code

20%

Documentation

10%

History

Tỷ lệ có thể thay đổi tùy nhiệm vụ.

------------------------------------------------------------------------

# 8. Retrieval Pipeline

``` text
Task
 │
 ▼
Planner
 │
 ▼
Repository Level
 │
 ▼
Service Level
 │
 ▼
Module Level
 │
 ▼
Package Level
 │
 ▼
File Level
 │
 ▼
Symbol Level
 │
 ▼
AST
 │
 ▼
Context Assembly
 │
 ▼
LLM
```

Đây là Retrieval phân cấp.

------------------------------------------------------------------------

# 9. Ưu điểm

Hierarchical Retrieval giúp:

-   Giảm số node phải xét.
-   Giảm token.
-   Giảm latency.
-   Dễ mở rộng.
-   Hỗ trợ repository rất lớn.
-   Tăng khả năng kiểm soát context.

------------------------------------------------------------------------

# 10. Best Practices

-   Thiết kế nhiều tầng rõ ràng.
-   Không xuống tầng thấp nếu chưa cần.
-   Kết hợp với Dependency Graph.
-   Đánh giá hiệu quả ở từng tầng.
-   Cache kết quả của các tầng trên.

------------------------------------------------------------------------

# 11. Sai lầm thường gặp

1.  Luôn truy xuất đến Function Level.
2.  Không có Planner quyết định độ sâu.
3.  Thiết kế hierarchy không phản ánh kiến trúc thực tế.
4.  Không cache kết quả.

------------------------------------------------------------------------

# 12. Self-check

-   Flat Retrieval và Hierarchical Retrieval khác nhau ở điểm nào?
-   Vì sao cần Adaptive Retrieval Depth?
-   Thiết kế cấu trúc phân cấp cho một hệ thống SaaS gồm nhiều
    microservice.

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Chặng 32 sẽ giới thiệu Graph of Graphs, một kiến trúc phân cấp trong đó
mỗi node ở một tầng có thể đại diện cho một đồ thị con ở tầng dưới, mở
ra khả năng mở rộng cho các codebase cực lớn.
