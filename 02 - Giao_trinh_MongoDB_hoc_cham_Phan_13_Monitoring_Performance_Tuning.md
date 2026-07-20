# Giáo trình MongoDB học chậm

# Phần 13 --- Monitoring & Performance Tuning

> Khi MongoDB đã chạy trong production, câu hỏi không còn là "có hoạt
> động không?" mà là "có hoạt động tốt không?". Monitoring và
> Performance Tuning giúp bạn trả lời câu hỏi đó.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vai trò của Monitoring.
-   Biết các chỉ số quan trọng cần theo dõi.
-   Sử dụng một số công cụ giám sát cơ bản.
-   Phân tích truy vấn bằng `explain()`.
-   Biết quy trình tối ưu hiệu năng.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Một API trước đây trả kết quả trong **20 ms**.

Sau vài tháng:

-   Mất 2 giây.
-   CPU tăng cao.
-   Người dùng phàn nàn.

Nếu không có Monitoring, bạn sẽ không biết nguyên nhân nằm ở đâu.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng một chiếc ô tô.

Bạn không chỉ lái xe mà còn quan sát:

-   Đồng hồ tốc độ.
-   Nhiệt độ động cơ.
-   Mức nhiên liệu.

MongoDB cũng cần những "đồng hồ" như vậy.

------------------------------------------------------------------------

# 4. Chỉ số quan trọng

Theo dõi định kỳ:

-   CPU.
-   RAM.
-   Disk I/O.
-   Network.
-   Connections.
-   Cache Hit Ratio.
-   Query Latency.
-   Replication Lag.

Không có một chỉ số duy nhất phản ánh toàn bộ sức khỏe hệ thống.

------------------------------------------------------------------------

# 5. Công cụ

## mongostat

``` bash
mongostat
```

Hiển thị nhanh:

-   Insert/s
-   Query/s
-   Update/s
-   Delete/s
-   Connections

## mongotop

``` bash
mongotop
```

Cho biết Collection nào đang tiêu tốn nhiều thời gian đọc/ghi.

------------------------------------------------------------------------

# 6. explain()

``` javascript
db.users.find({
  email: "alice@example.com"
}).explain("executionStats")
```

Các trường quan trọng:

-   executionTimeMillis
-   totalDocsExamined
-   totalKeysExamined

Nếu `totalDocsExamined` rất lớn, hãy xem lại Index.

------------------------------------------------------------------------

# 7. Slow Query

Một truy vấn chậm thường do:

-   Thiếu Index.
-   Aggregation phức tạp.
-   Quét toàn bộ Collection.
-   Trả về quá nhiều dữ liệu.

Giải quyết bằng cách đo đạc trước, tối ưu sau.

------------------------------------------------------------------------

# 8. Quy trình tối ưu

1.  Xác định triệu chứng.
2.  Thu thập số liệu.
3.  Phân tích bằng `explain()`.
4.  Tối ưu Index hoặc Query.
5.  Đo lại kết quả.

Không tối ưu theo cảm tính.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

## Sai lầm 1

Tạo thêm Index mà không đo hiệu quả.

## Sai lầm 2

Chỉ nhìn CPU mà bỏ qua Disk hoặc Network.

## Sai lầm 3

Không theo dõi hệ thống cho đến khi xảy ra sự cố.

------------------------------------------------------------------------

# 10. Câu cần nhớ

-   Không thể tối ưu nếu không đo lường.
-   `explain()` là công cụ quan trọng.
-   Monitoring là công việc liên tục.
-   Luôn so sánh trước và sau khi tối ưu.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

1.  Monitoring là gì?
2.  `mongostat` dùng để làm gì?
3.  `explain()` dùng để làm gì?

## Mức 2

Giải thích vì sao cần đo trước khi tối ưu.

## Mức 3

Đề xuất quy trình xử lý khi một truy vấn tăng từ 30 ms lên 3 giây.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Bạn nên chuyển sang chương tiếp theo khi:

-   Biết các chỉ số cần theo dõi.
-   Đọc được kết quả `explain()`.
-   Có thể xây dựng quy trình tối ưu hiệu năng cơ bản.

Chương tiếp theo sẽ học **MongoDB Atlas & Cloud Deployment** -- triển
khai MongoDB trên nền tảng đám mây, giám sát, sao lưu và mở rộng tự
động.
