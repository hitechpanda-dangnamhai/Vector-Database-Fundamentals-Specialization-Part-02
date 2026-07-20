# Giáo trình MongoDB học chậm

# Phần 21 --- MongoDB Internals

> Để tối ưu MongoDB ở cấp độ Senior hoặc Staff Engineer, bạn cần hiểu
> cách MongoDB hoạt động bên trong: dữ liệu được lưu như thế nào, truy
> vấn được thực thi ra sao và cơ chế đồng thời được quản lý như thế nào.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Storage Engine.
-   Biết vai trò của WiredTiger.
-   Hiểu Write Path và Read Path.
-   Nắm cơ chế Query Optimizer.
-   Hiểu Locking và Concurrency Control.

------------------------------------------------------------------------

# 2. Mental Model

Hãy tưởng tượng MongoDB là một thư viện lớn.

-   Storage Engine là kho sách.
-   Query Optimizer là thủ thư chọn đường đi nhanh nhất.
-   Cache là kệ sách gần quầy.
-   Disk là kho lưu trữ phía sau.

Mục tiêu là lấy đúng cuốn sách với ít bước nhất.

------------------------------------------------------------------------

# 3. WiredTiger Storage Engine

WiredTiger là Storage Engine mặc định của MongoDB.

Đặc điểm:

-   Nén dữ liệu.
-   Quản lý Cache.
-   Hỗ trợ Concurrent Access.
-   Journaling.
-   Checkpoint.

Nhờ đó MongoDB đạt hiệu năng cao cho nhiều workload.

------------------------------------------------------------------------

# 4. Read Path

Một truy vấn thường trải qua:

1.  Parser.
2.  Query Planner.
3.  Query Optimizer.
4.  Index Scan hoặc Collection Scan.
5.  Trả kết quả.

Nếu có Index phù hợp, MongoDB sẽ tránh quét toàn bộ Collection.

------------------------------------------------------------------------

# 5. Write Path

Một thao tác ghi gồm:

1.  Nhận yêu cầu.
2.  Ghi Journal.
3.  Cập nhật Cache.
4.  Đồng bộ xuống Disk.
5.  Replication sang Secondary (nếu có).

Điều này giúp cân bằng giữa hiệu năng và độ bền dữ liệu.

------------------------------------------------------------------------

# 6. Cache

WiredTiger duy trì vùng nhớ Cache để:

-   Giảm truy cập Disk.
-   Tăng tốc đọc.
-   Gom các thay đổi trước khi ghi.

Cache không thay thế cho dữ liệu trên đĩa mà chỉ giúp tăng hiệu năng.

------------------------------------------------------------------------

# 7. Query Optimizer

Khi có nhiều Index khả dụng, MongoDB sẽ đánh giá các Execution Plan và
chọn phương án có chi phí thấp hơn.

Vì vậy cùng một truy vấn có thể được thực thi khác nhau khi dữ liệu thay
đổi.

------------------------------------------------------------------------

# 8. Locking & Concurrency

MongoDB sử dụng cơ chế khóa tinh hơn so với khóa toàn bộ cơ sở dữ liệu.

Mục tiêu:

-   Cho phép nhiều truy vấn chạy song song.
-   Giảm tranh chấp tài nguyên.
-   Tăng thông lượng hệ thống.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

-   Cho rằng thêm RAM sẽ giải quyết mọi vấn đề.
-   Không hiểu vai trò của Cache.
-   Tối ưu truy vấn mà không dùng `explain()`.
-   Tạo Index nhưng không theo dõi Execution Plan.

------------------------------------------------------------------------

# 10. Câu cần nhớ

-   WiredTiger là nền tảng hiệu năng của MongoDB.
-   Query Optimizer quyết định cách thực thi truy vấn.
-   Cache giúp giảm I/O.
-   Hiểu Internals giúp tối ưu chính xác hơn.

------------------------------------------------------------------------

# 11. Self-check

1.  WiredTiger có vai trò gì?
2.  Read Path gồm những bước nào?
3.  Vì sao Cache giúp tăng hiệu năng?
4.  Query Optimizer hoạt động để làm gì?

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Chương tiếp theo sẽ học **MongoDB Staff Engineer Case Studies**, phân
tích các tình huống thực tế và cách đưa ra quyết định kiến trúc ở quy mô
lớn.
