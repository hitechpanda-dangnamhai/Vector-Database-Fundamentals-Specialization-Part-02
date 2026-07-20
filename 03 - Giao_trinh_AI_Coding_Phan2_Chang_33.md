# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần II --- Chặng 33

# Task Decomposition & Task Graph

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao AI không nên xử lý một yêu cầu lớn trong một lần.
-   Hiểu Task Decomposition là gì.
-   Biết cách xây dựng Task Graph.
-   Phân biệt Sequential Task và Parallel Task.
-   Hiểu mối liên hệ giữa Task Graph và Context Retrieval.

------------------------------------------------------------------------

# 2. Vấn đề

Một yêu cầu như:

> "Xây dựng chức năng thanh toán bằng QR Code."

Thực tế bao gồm nhiều công việc:

-   Phân tích yêu cầu.
-   Thiết kế API.
-   Thêm bảng dữ liệu.
-   Viết Service.
-   Viết UI.
-   Viết Test.
-   Cập nhật tài liệu.

Nếu AI cố gắng sinh toàn bộ trong một lần, kết quả thường:

-   Thiếu sót.
-   Không nhất quán.
-   Vượt giới hạn context.
-   Khó kiểm tra.

------------------------------------------------------------------------

# 3. Task Decomposition là gì?

Task Decomposition là quá trình chia một yêu cầu lớn thành nhiều nhiệm
vụ nhỏ hơn.

Ví dụ:

``` text
Feature
│
├── Database
├── Backend
├── Frontend
├── Test
└── Documentation
```

Mỗi task có mục tiêu và context riêng.

------------------------------------------------------------------------

# 4. Mental Model

Hãy tưởng tượng xây một ngôi nhà.

Không ai làm mọi việc cùng lúc.

Thay vào đó:

1.  Thiết kế.
2.  Làm móng.
3.  Xây tường.
4.  Lắp điện.
5.  Sơn.
6.  Nghiệm thu.

Phần mềm cũng nên được chia nhỏ theo cách tương tự.

------------------------------------------------------------------------

# 5. Task Graph

Task Graph mô tả quan hệ giữa các task.

``` text
Database
    │
    ▼
Repository
    │
    ▼
Service
   ├────────┐
   ▼        ▼
API      Unit Test
   │
   ▼
Frontend
```

Các cạnh (edge) biểu thị sự phụ thuộc giữa các nhiệm vụ.

------------------------------------------------------------------------

# 6. Sequential và Parallel Task

## Sequential Task

Task B chỉ bắt đầu khi Task A hoàn thành.

Ví dụ:

Schema → Repository → Service

## Parallel Task

Các task độc lập có thể thực hiện đồng thời.

Ví dụ:

-   Viết tài liệu.
-   Thiết kế icon.
-   Chuẩn bị dữ liệu mẫu.

Điều này giúp tăng hiệu suất khi sử dụng nhiều AI Agent.

------------------------------------------------------------------------

# 7. Context theo từng Task

Mỗi task chỉ cần một phần của repository.

Ví dụ:

Task "Repository"

Context:

-   Database Schema
-   Repository Interface
-   Entity

Không cần:

-   Frontend
-   README
-   Docker

Điều này giúp giảm token và tăng độ chính xác.

------------------------------------------------------------------------

# 8. Task Planner

Task Planner chịu trách nhiệm:

1.  Phân tích yêu cầu.
2.  Tạo Task Graph.
3.  Xác định dependency.
4.  Quyết định task nào chạy song song.
5.  Chọn context cho từng task.

Planner là thành phần trung tâm của nhiều hệ thống Agent.

------------------------------------------------------------------------

# 9. Kết hợp với Graph of Graphs

Pipeline:

``` text
Developer Task
      │
      ▼
Task Planner
      │
      ▼
Task Graph
      │
      ▼
Graph of Graphs
      │
      ▼
Context Retrieval
      │
      ▼
LLM
```

Task Graph quyết định **làm gì**.

Graph of Graphs quyết định **đọc ở đâu**.

------------------------------------------------------------------------

# 10. Best Practices

-   Chia task theo mục tiêu rõ ràng.
-   Giữ mỗi task nhỏ và độc lập khi có thể.
-   Theo dõi dependency giữa các task.
-   Đánh giá kết quả từng bước trước khi tiếp tục.

------------------------------------------------------------------------

# 11. Sai lầm thường gặp

1.  Chia task quá lớn.
2.  Chia task quá nhỏ gây chi phí điều phối cao.
3.  Bỏ qua dependency.
4.  Dùng cùng một context cho mọi task.

------------------------------------------------------------------------

# 12. Self-check

-   Vì sao Task Decomposition giúp AI Coding hiệu quả hơn?
-   Task Graph khác Repository Graph ở điểm nào?
-   Thiết kế Task Graph cho tính năng "Đăng nhập bằng OAuth".

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Chặng 34 sẽ giới thiệu Planning Engine: cách AI lập kế hoạch thực thi,
lựa chọn chiến lược và điều phối nhiều Task Graph để hoàn thành một dự
án phần mềm phức tạp.
