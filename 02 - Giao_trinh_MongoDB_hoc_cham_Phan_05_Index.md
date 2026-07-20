# Giáo trình MongoDB học chậm

# Phần 05 --- Index: Vì sao truy vấn có thể nhanh hơn hàng nghìn lần?

> Khi dữ liệu tăng từ vài trăm lên vài triệu document, Index là yếu tố
> quyết định hiệu năng.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Index là gì.
-   Biết vì sao Index tăng tốc truy vấn.
-   Hiểu Full Collection Scan.
-   Biết khi nào nên và không nên tạo Index.
-   Tạo được Index đầu tiên.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Giả sử Collection `users` có:

-   100 document
-   10.000 document
-   10.000.000 document

Bạn cần tìm:

``` javascript
{name: "Alice"}
```

Nếu MongoDB phải đọc từng document một thì thời gian sẽ tăng theo số
lượng dữ liệu.

Đó gọi là **Full Collection Scan**.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng một cuốn từ điển.

Nếu **không có mục lục**, bạn phải lật từng trang để tìm từ "MongoDB".

Nếu **có mục lục**, bạn nhảy gần như ngay lập tức tới khu vực cần tìm.

Index chính là "mục lục" của Collection.

------------------------------------------------------------------------

# 4. Full Collection Scan

Không có Index:

``` text
Doc1
Doc2
Doc3
...
Doc999999
```

MongoDB phải kiểm tra từng document.

Chi phí tăng theo lượng dữ liệu.

------------------------------------------------------------------------

# 5. Index là gì?

Index là cấu trúc dữ liệu bổ sung giúp MongoDB xác định nhanh vị trí của
document mà không cần quét toàn bộ Collection.

Đổi lại, Index cũng tiêu tốn:

-   Dung lượng lưu trữ.
-   Thời gian cập nhật khi ghi dữ liệu.

------------------------------------------------------------------------

# 6. Tạo Index

``` javascript
db.users.createIndex({
    name: 1
})
```

`1` nghĩa là sắp xếp tăng dần.

Muốn giảm dần:

``` javascript
db.users.createIndex({
    age: -1
})
```

------------------------------------------------------------------------

# 7. Truy vấn sử dụng Index

``` javascript
db.users.find({
    name: "Alice"
})
```

Nếu có Index phù hợp, MongoDB sẽ tra cứu qua Index thay vì đọc toàn bộ
Collection.

------------------------------------------------------------------------

# 8. Kiểm tra bằng explain()

``` javascript
db.users.find({
    name: "Alice"
}).explain("executionStats")
```

Hãy chú ý các thông tin:

-   totalDocsExamined
-   totalKeysExamined
-   executionTimeMillis

Đây là cách đánh giá Index có thực sự được sử dụng hay không.

------------------------------------------------------------------------

# 9. Khi nào KHÔNG nên tạo Index?

Không nên tạo Index cho mọi field.

Ví dụ một field chỉ có hai giá trị:

``` text
true
false
```

Index thường không mang lại nhiều lợi ích.

Quá nhiều Index còn làm chậm thao tác Insert, Update và Delete.

------------------------------------------------------------------------

# 10. Sai lầm thường gặp

## Sai lầm 1

Tạo Index cho mọi cột.

Điều này làm tăng chi phí ghi dữ liệu.

## Sai lầm 2

Không kiểm tra bằng `explain()`.

Đừng giả định Index đang được sử dụng.

## Sai lầm 3

Quên rằng `_id` đã có Index mặc định.

MongoDB tự tạo Index cho trường `_id`.

------------------------------------------------------------------------

# 11. Câu cần nhớ

-   Index giúp giảm số document cần đọc.
-   Index không miễn phí.
-   Luôn đo hiệu năng bằng `explain()`.
-   `_id` đã có Index mặc định.

------------------------------------------------------------------------

# 12. Self-check

## Mức 1

1.  Index là gì?
2.  Full Collection Scan là gì?
3.  Vì sao Index làm truy vấn nhanh hơn?

## Mức 2

Khi nào không nên tạo Index?

## Mức 3

Tạo Index cho Collection `users` theo trường `email` và dùng `explain()`
để kiểm tra.

------------------------------------------------------------------------

# 13. Điều kiện học tiếp

Bạn nên chuyển sang chương tiếp theo khi:

-   Hiểu trade-off giữa tốc độ đọc và ghi.
-   Biết tạo Index.
-   Biết kiểm tra Index bằng `explain()`.

Chương tiếp theo sẽ học **Aggregation Pipeline** -- công cụ mạnh mẽ để
xử lý và phân tích dữ liệu trong MongoDB.
