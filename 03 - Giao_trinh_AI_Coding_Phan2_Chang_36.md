# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần II --- Chặng 36

# Shared Memory & Knowledge Bus

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao Multi-Agent cần một lớp chia sẻ tri thức.
-   Phân biệt Shared Memory, Event Bus và Knowledge Bus.
-   Hiểu Blackboard Pattern.
-   Biết cách đồng bộ trạng thái giữa nhiều Agent.
-   Thiết kế kiến trúc trao đổi thông tin có khả năng mở rộng.

------------------------------------------------------------------------

# 2. Vấn đề

Giả sử có 6 Agent:

-   Planner
-   Architect
-   Coding
-   Reviewer
-   Test
-   Documentation

Nếu mỗi Agent giao tiếp trực tiếp với tất cả Agent còn lại thì số lượng
kết nối tăng rất nhanh.

Ví dụ:

``` text
Planner <------> Coding
Planner <------> Test
Planner <------> Reviewer
Coding <------> Test
Coding <------> Reviewer
...
```

Hệ thống trở nên khó mở rộng và khó bảo trì.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng một văn phòng.

Thay vì mỗi nhân viên phải gọi điện cho tất cả mọi người, công ty có:

-   Bảng thông báo.
-   Hệ thống quản lý công việc.
-   Kho tài liệu chung.

Mọi người chỉ cần đọc và cập nhật vào đó.

Knowledge Bus đóng vai trò tương tự.

------------------------------------------------------------------------

# 4. Shared Memory

Shared Memory là nơi lưu trạng thái chung.

Có thể bao gồm:

-   Task Graph.
-   Execution Plan.
-   Context đã truy xuất.
-   Quyết định đã được phê duyệt.
-   Kết quả trung gian.
-   Nhật ký hoạt động.

Mọi Agent đều đọc từ cùng một nguồn dữ liệu.

------------------------------------------------------------------------

# 5. Event Bus

Event Bus truyền các sự kiện.

Ví dụ:

``` text
Task Created
Task Started
Code Generated
Review Failed
Test Passed
Deployment Ready
```

Agent chỉ lắng nghe những sự kiện mà mình quan tâm.

Điều này giúp giảm sự phụ thuộc trực tiếp giữa các Agent.

------------------------------------------------------------------------

# 6. Knowledge Bus

Knowledge Bus mở rộng ý tưởng của Event Bus.

Ngoài sự kiện, nó còn lưu:

-   Kiến thức.
-   Metadata.
-   Quyết định.
-   Business Rule.
-   Context.
-   Memory.

Agent có thể:

-   Publish.
-   Subscribe.
-   Query.

Knowledge Bus trở thành trung tâm trao đổi tri thức của hệ thống.

------------------------------------------------------------------------

# 7. Blackboard Pattern

Blackboard Pattern là một mẫu kiến trúc lâu đời trong AI.

Ý tưởng:

``` text
             Blackboard
          ┌──────────────┐
Planner ─▶│              │
Coder  ─▶ │ Shared State │◀─ Reviewer
Tester ─▶ │              │◀─ Architect
          └──────────────┘
```

Các Agent không cần biết trực tiếp về nhau.

Chúng chỉ đọc và ghi lên "bảng đen".

------------------------------------------------------------------------

# 8. Memory Versioning

Thông tin có thể thay đổi theo thời gian.

Ví dụ:

Business Rule v1

↓

Business Rule v2

↓

Business Rule v3

Shared Memory nên hỗ trợ:

-   Version.
-   Timestamp.
-   Author.
-   Reason.

Điều này giúp truy vết các quyết định.

------------------------------------------------------------------------

# 9. Context Synchronization

Một Agent cập nhật:

-   API.
-   Schema.
-   Business Rule.

Các Agent khác cần biết thay đổi này.

Có thể dùng:

-   Event.
-   Pub/Sub.
-   Incremental Update.
-   Snapshot.

Đồng bộ kịp thời giúp tránh làm việc trên dữ liệu lỗi thời.

------------------------------------------------------------------------

# 10. Kiến trúc tổng quát

``` text
             Knowledge Bus
          ┌──────────────────┐
 Planner  │                  │
 Architect│                  │
 Coding   │ Shared Memory    │
 Reviewer │ Event Stream     │
 Tester   │ Knowledge Store  │
 Docs     │                  │
          └──────────────────┘
```

Knowledge Bus đóng vai trò "xương sống" của hệ thống Multi-Agent.

------------------------------------------------------------------------

# 11. Best Practices

-   Chỉ lưu thông tin cần chia sẻ.
-   Phiên bản hóa dữ liệu quan trọng.
-   Tách Event và Knowledge.
-   Thiết kế giao thức Publish/Subscribe rõ ràng.
-   Ghi log mọi thay đổi quan trọng.

------------------------------------------------------------------------

# 12. Sai lầm thường gặp

1.  Cho Agent giao tiếp trực tiếp với mọi Agent khác.
2.  Không quản lý phiên bản Shared Memory.
3.  Đồng bộ toàn bộ dữ liệu thay vì chỉ đồng bộ phần thay đổi.
4.  Không có cơ chế kiểm soát quyền truy cập.

------------------------------------------------------------------------

# 13. Self-check

-   Shared Memory khác Event Bus ở điểm nào?
-   Vì sao Blackboard Pattern vẫn còn giá trị trong các hệ thống AI hiện
    đại?
-   Thiết kế Knowledge Bus cho một AI Software Factory.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 37 sẽ giới thiệu AI Engineering Operating System (AI-EOS): cách
kết hợp Planning Engine, Graph of Graphs, Multi-Agent, Shared Memory và
Retrieval thành một nền tảng thống nhất để phát triển phần mềm bằng AI.
