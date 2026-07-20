# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần II --- Chặng 38

# AI Software Factory

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu khái niệm AI Software Factory.
-   Phân biệt AI Coding Assistant, AI-EOS và AI Software Factory.
-   Hiểu cách AI tích hợp với DevOps và CI/CD.
-   Biết các thành phần cần có để vận hành ở quy mô doanh nghiệp.

------------------------------------------------------------------------

# 2. AI Software Factory là gì?

AI Software Factory là một hệ thống trong đó nhiều quy trình phát triển
phần mềm được tự động hóa và điều phối bởi AI.

Mục tiêu không phải thay thế con người, mà là:

-   Tăng năng suất.
-   Giảm lỗi lặp lại.
-   Chuẩn hóa quy trình.
-   Hỗ trợ mở rộng quy mô phát triển.

------------------------------------------------------------------------

# 3. Từ Assistant đến Factory

``` text
AI Coding Assistant
        │
        ▼
AI Engineering OS
        │
        ▼
AI Software Factory
```

-   **Assistant** hỗ trợ lập trình viên.
-   **AI-EOS** điều phối các thành phần AI.
-   **Factory** điều phối toàn bộ vòng đời phát triển phần mềm.

------------------------------------------------------------------------

# 4. Kiến trúc tham chiếu

``` text
Developer
      │
      ▼
AI-EOS
      │
      ├── Planning
      ├── Retrieval
      ├── Knowledge
      ├── Multi-Agent
      └── Tool Runtime
      │
      ▼
DevOps Platform
      │
      ├── Source Control
      ├── CI
      ├── CD
      ├── Artifact
      ├── Monitoring
      └── Production
```

AI-EOS là "bộ não", DevOps là "hệ tuần hoàn".

------------------------------------------------------------------------

# 5. Vai trò của DevOps

AI cần tương tác với:

-   Git Repository.
-   Build Server.
-   Test Pipeline.
-   Container Registry.
-   Deployment Platform.

Các công cụ này cung cấp phản hồi để AI điều chỉnh kế hoạch.

------------------------------------------------------------------------

# 6. Continuous Evaluation

Sau mỗi thay đổi, hệ thống đánh giá:

-   Build thành công?
-   Test đạt?
-   Lint đạt?
-   Hiệu năng thay đổi?
-   Bảo mật có bị ảnh hưởng?

Đánh giá liên tục giúp phát hiện lỗi sớm.

------------------------------------------------------------------------

# 7. Human-in-the-loop

Con người vẫn giữ vai trò:

-   Phê duyệt thay đổi lớn.
-   Đánh giá kiến trúc.
-   Ra quyết định kinh doanh.
-   Giám sát các tình huống ngoại lệ.

AI hỗ trợ, không tự động thay thế toàn bộ quy trình.

------------------------------------------------------------------------

# 8. AI Governance

Doanh nghiệp cần xác định:

-   Quyền của từng Agent.
-   Quyền truy cập dữ liệu.
-   Chính sách bảo mật.
-   Kiểm toán hoạt động.
-   Nhật ký quyết định.

Governance giúp hệ thống đáng tin cậy hơn.

------------------------------------------------------------------------

# 9. Quality Gate

Trước khi triển khai, có thể yêu cầu:

1.  Review hoàn tất.
2.  Test đạt ngưỡng.
3.  Không có lỗi nghiêm trọng.
4.  Kiểm tra bảo mật.
5.  Phê duyệt của con người (nếu cần).

Quality Gate giúp giảm rủi ro đưa lỗi vào môi trường sản xuất.

------------------------------------------------------------------------

# 10. Quan sát và cải tiến

Theo dõi:

-   Thời gian hoàn thành task.
-   Tỷ lệ build thành công.
-   Tỷ lệ test.
-   Chi phí token.
-   Mức sử dụng công cụ.
-   Chất lượng mã theo thời gian.

Dữ liệu này giúp tối ưu hệ thống.

------------------------------------------------------------------------

# 11. Best Practices

-   Tự động hóa từng bước nhỏ trước.
-   Đặt Human-in-the-loop ở các điểm rủi ro cao.
-   Theo dõi chỉ số vận hành.
-   Đánh giá và cải tiến liên tục.
-   Xây dựng kiến trúc mở để dễ tích hợp công cụ mới.

------------------------------------------------------------------------

# 12. Sai lầm thường gặp

1.  Kỳ vọng AI thay thế hoàn toàn đội ngũ phát triển.
2.  Thiếu cơ chế kiểm soát và phê duyệt.
3.  Không đánh giá chất lượng sau mỗi thay đổi.
4.  Thiết kế quá phức tạp ngay từ đầu.

------------------------------------------------------------------------

# 13. Self-check

-   AI Software Factory khác AI-EOS ở điểm nào?
-   Vai trò của Human-in-the-loop là gì?
-   Thiết kế Quality Gate cho một dự án có yêu cầu bảo mật cao.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 39 sẽ giới thiệu AI Engineering Metrics & Evaluation: các chỉ số
đánh giá chất lượng Retrieval, Agent, Planning và toàn bộ AI Software
Factory.
