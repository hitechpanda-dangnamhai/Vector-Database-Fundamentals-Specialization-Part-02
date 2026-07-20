# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần III --- Chặng 48

# Continual Learning & Knowledge Evolution

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Continual Learning trong bối cảnh AI Engineering.
-   Phân biệt học liên tục với huấn luyện lại mô hình.
-   Hiểu Knowledge Evolution và Concept Drift.
-   Biết cách quản lý vòng đời của tri thức.
-   Thiết kế quy trình cập nhật tri thức có kiểm soát.

------------------------------------------------------------------------

# 2. Vì sao tri thức luôn thay đổi?

Trong một dự án phần mềm:

-   Business Rule thay đổi.
-   API thay đổi.
-   Framework cập nhật.
-   Quy định bảo mật mới xuất hiện.

Nếu tri thức không được cập nhật, AI sẽ đưa ra quyết định dựa trên dữ
liệu lỗi thời.

------------------------------------------------------------------------

# 3. Continual Learning là gì?

Trong giáo trình này, Continual Learning được hiểu là khả năng hệ thống:

-   Tiếp nhận tri thức mới.
-   Kiểm chứng tri thức.
-   Tích hợp vào Knowledge Base.
-   Giảm tác động đến các tri thức đang đúng.

Điều này không nhất thiết đồng nghĩa với việc cập nhật trọng số của mô
hình nền.

------------------------------------------------------------------------

# 4. Knowledge Evolution

Knowledge Evolution mô tả quá trình tri thức phát triển theo thời gian.

``` text
Version 1
    │
Review
    │
Version 2
    │
Review
    │
Version 3
```

Mỗi phiên bản đều cần có lý do thay đổi và khả năng truy vết.

------------------------------------------------------------------------

# 5. Knowledge Versioning

Mỗi tri thức nên có:

-   Phiên bản.
-   Thời gian tạo.
-   Nguồn gốc.
-   Người hoặc hệ thống cập nhật.
-   Trạng thái kiểm chứng.

Điều này giúp dễ dàng quay lại phiên bản trước nếu cần.

------------------------------------------------------------------------

# 6. Concept Drift

Concept Drift xảy ra khi ý nghĩa hoặc quy tắc của một khái niệm thay đổi
theo thời gian.

Ví dụ:

Một quy trình xác thực người dùng được thay bằng cơ chế mới.

Hệ thống cần nhận biết rằng tri thức cũ không còn phù hợp.

------------------------------------------------------------------------

# 7. Domain Drift

Không chỉ khái niệm thay đổi, toàn bộ lĩnh vực cũng có thể thay đổi.

Ví dụ:

-   Công nghệ mới.
-   Quy định pháp lý mới.
-   Mô hình triển khai mới.

Điều này yêu cầu cập nhật nhiều phần của Knowledge Base.

------------------------------------------------------------------------

# 8. Knowledge Validation

Không nên đưa mọi thông tin mới vào hệ thống.

Có thể kiểm chứng thông qua:

-   Chuyên gia.
-   Tài liệu chính thức.
-   Kết quả kiểm thử.
-   Quy trình phê duyệt.

Validation giúp giảm nguy cơ lan truyền tri thức sai.

------------------------------------------------------------------------

# 9. Knowledge Retirement

Một số tri thức cần được loại bỏ hoặc đánh dấu không còn hiệu lực.

Ví dụ:

-   API đã ngừng sử dụng.
-   Quy trình cũ.
-   Business Rule hết hiệu lực.

Retirement giúp Retrieval tránh ưu tiên dữ liệu lỗi thời.

------------------------------------------------------------------------

# 10. Governance

Quản trị tri thức cần xác định:

-   Ai được cập nhật?
-   Ai phê duyệt?
-   Khi nào phát hành phiên bản mới?
-   Cách xử lý xung đột giữa các nguồn tri thức.

------------------------------------------------------------------------

# 11. Best Practices

-   Phiên bản hóa mọi tri thức quan trọng.
-   Theo dõi nguồn gốc dữ liệu.
-   Tự động phát hiện tri thức lỗi thời.
-   Đánh giá tác động trước khi cập nhật.
-   Lưu lịch sử thay đổi.

------------------------------------------------------------------------

# 12. Sai lầm thường gặp

1.  Ghi đè tri thức cũ mà không lưu lịch sử.
2.  Không kiểm chứng dữ liệu mới.
3.  Không phát hiện Concept Drift.
4.  Giữ quá nhiều tri thức lỗi thời.

------------------------------------------------------------------------

# 13. Self-check

-   Continual Learning khác Fine-tuning ở điểm nào?
-   Vì sao Knowledge Versioning quan trọng?
-   Thiết kế quy trình cập nhật Knowledge Base cho một nền tảng AI
    Coding.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 49 sẽ giới thiệu Knowledge Governance & Trust: cách xây dựng hệ
thống tri thức đáng tin cậy, có khả năng kiểm toán và phục vụ các yêu
cầu về chất lượng, bảo mật và tuân thủ.
