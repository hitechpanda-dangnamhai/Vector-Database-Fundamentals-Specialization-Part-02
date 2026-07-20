# Giáo trình MongoDB học chậm

# Phần 18 --- MongoDB Time Series Collections

> Nhiều hệ thống hiện đại liên tục sinh dữ liệu theo thời gian: cảm biến
> IoT, log hệ thống, dữ liệu tài chính, telemetry. MongoDB cung cấp
> **Time Series Collections** để lưu trữ và truy vấn loại dữ liệu này
> hiệu quả hơn.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Time Series Collection là gì.
-   Biết khi nào nên sử dụng.
-   Hiểu Bucket Pattern.
-   Biết TTL và Downsampling.
-   Thiết kế dữ liệu cho các hệ thống theo thời gian.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Một cảm biến nhiệt độ gửi dữ liệu mỗi 5 giây.

Sau một năm:

-   Hơn 6 triệu bản ghi.
-   Truy vấn chậm.
-   Tốn dung lượng.

Nếu lưu như Collection thông thường sẽ không tối ưu.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng sổ điểm danh.

Thay vì mỗi tờ giấy chỉ ghi một người, bạn gom nhiều người trong cùng
một ngày vào một quyển.

Time Series Collection cũng gom nhiều điểm dữ liệu gần nhau thành
**Bucket**.

------------------------------------------------------------------------

# 4. Time Series Collection

Ví dụ tạo Collection:

``` javascript
db.createCollection("temperature", {
  timeseries: {
    timeField: "timestamp",
    metaField: "sensor",
    granularity: "minutes"
  }
})
```

Các trường quan trọng:

-   `timeField`: thời điểm ghi nhận.
-   `metaField`: thông tin chung (thiết bị, khu vực...).
-   `granularity`: mức chi tiết của dữ liệu.

------------------------------------------------------------------------

# 5. Bucket Pattern

MongoDB tự động nhóm nhiều điểm dữ liệu thành Bucket.

Lợi ích:

-   Giảm dung lượng lưu trữ.
-   Tăng tốc truy vấn.
-   Tối ưu việc ghi liên tục.

Thông thường bạn không cần tự quản lý Bucket.

------------------------------------------------------------------------

# 6. TTL (Time To Live)

Nhiều dữ liệu chỉ cần lưu trong một khoảng thời gian.

Ví dụ:

-   Log: 30 ngày.
-   Telemetry: 90 ngày.

TTL Index giúp MongoDB tự động xóa dữ liệu hết hạn.

------------------------------------------------------------------------

# 7. Downsampling

Không phải lúc nào cũng cần giữ dữ liệu ở độ phân giải cao.

Ví dụ:

-   Lưu dữ liệu mỗi giây trong 7 ngày.
-   Sau đó chỉ giữ giá trị trung bình theo phút hoặc giờ.

Điều này giúp tiết kiệm tài nguyên.

------------------------------------------------------------------------

# 8. Ứng dụng thực tế

-   IoT Sensor.
-   Server Monitoring.
-   Application Metrics.
-   GPS Tracking.
-   Stock Market Tick Data.
-   Smart Factory.
-   Telemetry.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

-   Dùng Collection thường cho dữ liệu Time Series rất lớn.
-   Không cấu hình TTL.
-   Thiết kế `metaField` không hợp lý.
-   Không xác định chính sách lưu trữ dài hạn.

------------------------------------------------------------------------

# 10. Câu cần nhớ

-   Time Series tối ưu cho dữ liệu theo thời gian.
-   Bucket Pattern giúp tăng hiệu năng.
-   TTL tự động dọn dữ liệu cũ.
-   Downsampling giảm chi phí lưu trữ.

------------------------------------------------------------------------

# 11. Self-check

1.  Time Series Collection dùng khi nào?
2.  Bucket Pattern mang lại lợi ích gì?
3.  Vì sao cần TTL?
4.  Downsampling giải quyết vấn đề gì?

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Chương tiếp theo sẽ học **MongoDB & AI Applications (RAG)**, kết nối
MongoDB với LLM, Embedding và Retrieval-Augmented Generation để xây dựng
các ứng dụng AI hiện đại.
