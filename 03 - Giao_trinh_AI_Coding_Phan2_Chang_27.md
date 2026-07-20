# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần II --- Chặng 27

# Repository Graph & Code Graph

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao AI không nên đọc source code như văn bản thuần.
-   Hiểu Repository Graph là gì.
-   Hiểu Code Graph là gì.
-   Biết cách biểu diễn toàn bộ repository dưới dạng đồ thị.
-   Chuẩn bị nền tảng cho Dependency Retrieval và Graph of Graphs.

------------------------------------------------------------------------

# 2. Vấn đề

Một repository lớn có thể chứa:

-   Hàng chục nghìn file
-   Hàng triệu dòng code
-   Hàng trăm package

LLM không thể đọc toàn bộ repository trong một context window.

Do đó cần một cấu trúc giúp AI biết:

-   File nào liên quan?
-   Module nào ảnh hưởng?
-   Hàm nào đang được gọi?
-   Thành phần nào cần sửa?

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng một thành phố.

-   Mỗi ngôi nhà là một file.
-   Mỗi con đường là dependency.
-   Mỗi khu phố là một module.
-   Toàn bộ thành phố là repository.

Nếu chỉ nhìn từng ngôi nhà riêng lẻ, bạn sẽ không hiểu cách cả thành phố
vận hành.

Repository Graph chính là bản đồ của thành phố.

------------------------------------------------------------------------

# 4. Repository Graph là gì?

Repository Graph mô tả mối quan hệ giữa các thành phần ở mức cao.

Ví dụ:

``` text
Repository
│
├── Backend
├── Frontend
├── Shared
├── Database
└── Infrastructure
```

Các node có thể là:

-   Folder
-   Package
-   Module
-   Service
-   Project

Các edge thể hiện:

-   import
-   dependency
-   ownership
-   build
-   deployment

------------------------------------------------------------------------

# 5. Code Graph là gì?

Code Graph đi xuống mức chi tiết hơn.

Ví dụ:

``` text
UserController
      │
calls ▼
UserService
      │
calls ▼
UserRepository
      │
uses ▼
MongoDB
```

Node có thể là:

-   Class
-   Function
-   Interface
-   Method
-   Variable
-   API Endpoint

Edge có thể là:

-   calls
-   implements
-   inherits
-   imports
-   references
-   creates
-   reads
-   writes

------------------------------------------------------------------------

# 6. Hai lớp Graph

``` text
Repository Graph
        │
        ▼
 Module Graph
        │
        ▼
 Package Graph
        │
        ▼
 File Graph
        │
        ▼
 Code Graph
```

Repository Graph giúp AI định vị.

Code Graph giúp AI hiểu chi tiết.

------------------------------------------------------------------------

# 7. Lợi ích

Thay vì đọc:

10.000 file

AI chỉ cần:

Repository Graph

↓

Module liên quan

↓

Một vài file

↓

Một vài function

↓

Sinh code

Đây là nền tảng của Context Engineering.

------------------------------------------------------------------------

# 8. Vector Search có đủ không?

Không.

Vector Search trả lời:

"Cái gì giống nhau?"

Graph trả lời:

"Cái gì liên quan?"

Ví dụ:

Function A gọi Function B.

Hai function có thể hoàn toàn không giống nhau về ngữ nghĩa nhưng vẫn
phụ thuộc trực tiếp.

------------------------------------------------------------------------

# 9. Best Practices

-   Tách Repository Graph và Code Graph.
-   Cập nhật Graph sau mỗi thay đổi.
-   Kết hợp Graph với Vector Database.
-   Lưu metadata cho từng node.
-   Hỗ trợ truy vấn nhiều cấp độ.

------------------------------------------------------------------------

# 10. Sai lầm thường gặp

1.  Chỉ index từng file.
2.  Không lưu dependency.
3.  Không lưu ownership.
4.  Không lưu module hierarchy.
5.  Đồng nhất Graph với Vector Database.

------------------------------------------------------------------------

# 11. Self-check

-   Repository Graph khác Code Graph như thế nào?
-   Vì sao AI cần cả hai?
-   Hãy thiết kế Repository Graph cho một hệ thống microservice.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Ở chương tiếp theo, chúng ta sẽ đi sâu vào AST (Abstract Syntax Tree) và
Symbol Graph để AI hiểu cấu trúc ngôn ngữ lập trình thay vì chỉ nhìn
source code dạng văn bản.
