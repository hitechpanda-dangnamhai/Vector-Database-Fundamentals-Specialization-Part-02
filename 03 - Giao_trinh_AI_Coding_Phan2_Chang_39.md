# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần II --- Chặng 39

# AI Engineering Metrics & Evaluation

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao cần đo lường hệ thống AI Engineering.
-   Phân biệt các nhóm chỉ số kỹ thuật và chỉ số nghiệp vụ.
-   Biết cách đánh giá Retrieval, Planning, Agent và toàn hệ thống.
-   Xây dựng một vòng lặp cải tiến dựa trên dữ liệu.

------------------------------------------------------------------------

# 2. Vì sao phải đo lường?

Một hệ thống AI có thể:

-   Sinh mã nhanh.
-   Nhưng sai nhiều.

Hoặc:

-   Sinh mã chính xác.
-   Nhưng rất tốn token.

Nếu không đo lường, chúng ta không biết hệ thống thực sự tốt hơn hay chỉ
tạo cảm giác tốt hơn.

------------------------------------------------------------------------

# 3. Các nhóm chỉ số

Có thể chia thành:

-   Retrieval Metrics.
-   Planning Metrics.
-   Agent Metrics.
-   Code Quality Metrics.
-   Runtime Metrics.
-   Cost Metrics.
-   Business Metrics.

Mỗi nhóm phản ánh một khía cạnh khác nhau của hệ thống.

------------------------------------------------------------------------

# 4. Retrieval Metrics

Ví dụ:

-   Recall.
-   Precision.
-   Context Coverage.
-   Context Relevance.
-   Retrieval Latency.

Mục tiêu là cung cấp đúng ngữ cảnh với chi phí hợp lý.

------------------------------------------------------------------------

# 5. Planning Metrics

Đo lường:

-   Tỷ lệ hoàn thành kế hoạch.
-   Số lần phải lập kế hoạch lại.
-   Độ dài trung bình của Task Graph.
-   Tỷ lệ Task thất bại.
-   Thời gian hoàn thành kế hoạch.

Planning tốt giúp giảm chi phí thực thi.

------------------------------------------------------------------------

# 6. Agent Metrics

Ví dụ:

-   Task Success Rate.
-   Review Acceptance Rate.
-   Test Pass Rate.
-   Collaboration Efficiency.
-   Tool Usage.

Không chỉ đánh giá từng Agent mà còn đánh giá khả năng phối hợp.

------------------------------------------------------------------------

# 7. Code Quality Metrics

Có thể theo dõi:

-   Test Coverage.
-   Static Analysis.
-   Cyclomatic Complexity.
-   Duplication.
-   Security Findings.
-   Maintainability Index.

Các chỉ số này nên được thu thập tự động.

------------------------------------------------------------------------

# 8. Runtime Metrics

Quan sát:

-   Token Usage.
-   Latency.
-   Memory Usage.
-   Queue Length.
-   Retry Count.
-   Failure Rate.

Đây là nền tảng của Observability.

------------------------------------------------------------------------

# 9. Cost Metrics

Theo dõi:

-   Chi phí theo Task.
-   Chi phí theo Agent.
-   Chi phí theo dự án.
-   Token trên mỗi tính năng.
-   Chi phí trên mỗi thay đổi thành công.

Mục tiêu là tối ưu hiệu quả, không chỉ giảm chi phí tuyệt đối.

------------------------------------------------------------------------

# 10. Business Metrics

Ví dụ:

-   Lead Time.
-   Deployment Frequency.
-   Defect Rate.
-   Time to Recovery.
-   Developer Satisfaction.

Các chỉ số kỹ thuật cần được liên hệ với kết quả kinh doanh.

------------------------------------------------------------------------

# 11. Continuous Evaluation

``` text
Collect
   │
   ▼
Measure
   │
   ▼
Analyze
   │
   ▼
Improve
   │
   ▼
Deploy
   │
   └──────────────┐
                  ▼
               Collect
```

Đánh giá là một vòng lặp liên tục.

------------------------------------------------------------------------

# 12. Best Practices

-   Xác định chỉ số trước khi tối ưu.
-   Tự động thu thập dữ liệu.
-   So sánh theo cùng điều kiện.
-   Kết hợp chỉ số kỹ thuật và nghiệp vụ.
-   Tránh tối ưu một chỉ số làm giảm chất lượng tổng thể.

------------------------------------------------------------------------

# 13. Sai lầm thường gặp

1.  Chỉ đo token mà bỏ qua chất lượng.
2.  Chỉ đo tốc độ mà bỏ qua độ chính xác.
3.  Không có dữ liệu nền để so sánh.
4.  Đánh giá trên quá ít ví dụ.

------------------------------------------------------------------------

# 14. Self-check

-   Vì sao Retrieval cần cả Precision và Recall?
-   Kể tên ba chỉ số đánh giá Agent.
-   Thiết kế dashboard đánh giá cho một AI Software Factory.

------------------------------------------------------------------------

# 15. Điều kiện học tiếp

Chặng 40 sẽ tổng kết toàn bộ Phần II bằng cách xây dựng một kiến trúc AI
Engineering hoàn chỉnh, kết nối từ Context Engineering đến AI Software
Factory và đề xuất lộ trình triển khai theo từng giai đoạn trong thực
tế.
