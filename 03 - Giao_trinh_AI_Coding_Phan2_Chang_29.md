# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần II --- Chặng 29

# Dependency-aware Retrieval

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Dependency-aware Retrieval là gì.
-   Phân biệt Semantic Retrieval và Dependency Retrieval.
-   Biết các loại dependency trong một hệ thống phần mềm.
-   Thiết kế pipeline chỉ truy xuất những thành phần thực sự ảnh hưởng
    đến tác vụ.

------------------------------------------------------------------------

# 2. Vấn đề

Giả sử lập trình viên yêu cầu:

> "Thêm trường `phoneNumber` vào hồ sơ người dùng."

Nếu AI chỉ dùng Vector Search, nó có thể tìm thấy:

-   Các file có từ "phone".
-   Các đoạn mã xử lý thông tin người dùng.

Nhưng AI có thể bỏ sót những nơi **không giống về ngữ nghĩa** nhưng lại
**phụ thuộc trực tiếp** vào thay đổi này, như:

-   Migration cơ sở dữ liệu.
-   DTO.
-   API.
-   Validation.
-   Frontend Form.
-   Unit Test.

Đây là lý do cần Dependency-aware Retrieval.

------------------------------------------------------------------------

# 3. Semantic vs Dependency Retrieval

  Semantic Retrieval      Dependency Retrieval
  ----------------------- -----------------------------
  Dựa trên embedding      Dựa trên quan hệ phụ thuộc
  Tìm nội dung tương tự   Tìm thành phần bị ảnh hưởng
  Tốt cho tìm kiếm        Tốt cho phân tích thay đổi

Hai kỹ thuật này nên được kết hợp thay vì thay thế lẫn nhau.

------------------------------------------------------------------------

# 4. Các loại Dependency

## Import Dependency

``` text
UserController
      │ imports
      ▼
UserService
```

## Call Dependency

``` text
UserService
      │ calls
      ▼
UserRepository
```

## Type Dependency

``` text
Order
   │ uses
   ▼
Customer
```

## Configuration Dependency

Ví dụ:

-   environment
-   YAML
-   JSON
-   Terraform
-   Docker Compose

------------------------------------------------------------------------

# 5. Runtime vs Static Dependency

### Static Dependency

Có thể xác định bằng cách phân tích mã nguồn:

-   import
-   extends
-   implements

### Runtime Dependency

Chỉ xuất hiện khi chương trình chạy:

-   Reflection
-   Dependency Injection
-   Dynamic Import
-   Plugin

Một hệ thống AI mạnh cần cân nhắc cả hai.

------------------------------------------------------------------------

# 6. Dependency Graph

``` text
UserController
        │
        ▼
UserService
        │
        ▼
UserRepository
        │
        ▼
MongoDB
```

Nếu sửa `UserRepository`, AI có thể lần ngược để xác định những thành
phần chịu ảnh hưởng.

------------------------------------------------------------------------

# 7. Impact Analysis

Impact Analysis trả lời câu hỏi:

> Nếu thay đổi A thì những gì sẽ bị ảnh hưởng?

Ví dụ:

``` text
Database Schema
      │
      ▼
Repository
      │
      ▼
Service
      │
      ▼
Controller
      │
      ▼
Frontend
```

Thay vì sửa từng file độc lập, AI có thể lập kế hoạch thay đổi toàn hệ
thống.

------------------------------------------------------------------------

# 8. Pipeline Dependency-aware Retrieval

``` text
Developer Task
        │
        ▼
Task Analysis
        │
        ▼
Repository Graph
        │
        ▼
Dependency Graph
        │
        ▼
AST / Symbol Graph
        │
        ▼
Semantic Search
        │
        ▼
Context Ranking
        │
        ▼
LLM
```

Điểm quan trọng là **Dependency Graph xuất hiện trước Semantic Search**,
giúp thu hẹp phạm vi cần tìm.

------------------------------------------------------------------------

# 9. Ví dụ thực tế

Yêu cầu:

> "Đổi kiểu dữ liệu `price` từ `int` sang `decimal`."

Hệ thống có thể:

1.  Xác định symbol `price`.
2.  Tìm các nơi tham chiếu.
3.  Theo Dependency Graph mở rộng các thành phần bị ảnh hưởng.
4.  Dùng Semantic Search để bổ sung tài liệu liên quan.
5.  Tạo context cho LLM.

Nhờ vậy, AI có cái nhìn đầy đủ hơn về thay đổi cần thực hiện.

------------------------------------------------------------------------

# 10. Best Practices

-   Kết hợp Dependency Graph và Vector Search.
-   Luôn cập nhật Graph sau mỗi lần build.
-   Lưu metadata cho dependency.
-   Đánh giá tác động trước khi sinh mã.
-   Ưu tiên các dependency trực tiếp, sau đó mới mở rộng nếu cần.

------------------------------------------------------------------------

# 11. Sai lầm thường gặp

1.  Chỉ dùng semantic search.
2.  Bỏ qua dependency gián tiếp.
3.  Không phân biệt static và runtime dependency.
4.  Truy xuất quá nhiều node không liên quan.

------------------------------------------------------------------------

# 12. Self-check

-   Dependency-aware Retrieval khác Semantic Retrieval như thế nào?
-   Vì sao Impact Analysis quan trọng trong AI Coding?
-   Thiết kế pipeline cho tác vụ đổi tên một entity trong toàn bộ
    repository.

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Chặng 30 sẽ trình bày Semantic + Structural Retrieval: cách hợp nhất
Vector Search, Repository Graph, AST và Dependency Graph thành một cơ
chế truy xuất thống nhất cho AI Coding.
