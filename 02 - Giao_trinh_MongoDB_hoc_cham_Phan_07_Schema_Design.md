# Giáo trình MongoDB học chậm

# Phần 07 --- Schema Design

> Một schema tốt giúp hệ thống dễ mở rộng, dễ bảo trì và đạt hiệu năng
> cao. Chương này tập trung vào **cách thiết kế dữ liệu**, không chỉ
> cách lưu dữ liệu.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Schema Design trong MongoDB.
-   Biết khi nào nên **Embed** và khi nào nên **Reference**.
-   Hiểu tư duy thiết kế theo truy vấn (Query-driven Design).
-   Tránh các anti-pattern phổ biến.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Một hệ thống bán hàng có:

-   Người dùng
-   Đơn hàng
-   Sản phẩm

Câu hỏi là:

-   Có nên lưu toàn bộ đơn hàng bên trong document User?
-   Hay lưu riêng thành Collection `orders`?

Không có một đáp án đúng cho mọi trường hợp. Thiết kế phụ thuộc vào cách
dữ liệu được truy vấn.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng một hồ sơ nhân viên.

Có hai cách lưu chứng chỉ:

**Cách 1 -- Embed**

Đặt tất cả chứng chỉ ngay trong hồ sơ.

Ưu điểm: mở một lần là thấy hết.

**Cách 2 -- Reference**

Lưu chứng chỉ ở một tủ riêng, trong hồ sơ chỉ ghi mã tham chiếu.

Ưu điểm: dễ quản lý khi số lượng chứng chỉ rất lớn.

------------------------------------------------------------------------

# 4. Embed

Ví dụ:

``` json
{
  "name": "Alice",
  "addresses": [
    {
      "city": "HCM",
      "street": "Nguyen Hue"
    }
  ]
}
```

Ưu điểm:

-   Đọc nhanh.
-   Không cần join ở ứng dụng.
-   Phù hợp dữ liệu nhỏ và gắn chặt với document.

Nhược điểm:

-   Document có thể phình to.
-   Khó cập nhật khi dữ liệu được dùng ở nhiều nơi.

------------------------------------------------------------------------

# 5. Reference

Ví dụ:

``` json
// users
{
  "_id": 1,
  "name": "Alice"
}

// orders
{
  "userId": 1,
  "total": 250
}
```

Ưu điểm:

-   Giảm trùng lặp dữ liệu.
-   Phù hợp quan hệ một-nhiều rất lớn.
-   Dễ mở rộng.

Nhược điểm:

-   Cần nhiều truy vấn hoặc Aggregation để ghép dữ liệu.

------------------------------------------------------------------------

# 6. Query-driven Design

Trong MongoDB, hãy thiết kế schema dựa trên **cách ứng dụng đọc dữ
liệu**, thay vì cố mô phỏng cơ sở dữ liệu quan hệ.

Ví dụ:

Nếu màn hình hồ sơ người dùng luôn hiển thị địa chỉ, việc embed địa chỉ
sẽ hợp lý hơn.

Nếu địa chỉ được quản lý độc lập và dùng ở nhiều nơi, reference sẽ phù
hợp hơn.

------------------------------------------------------------------------

# 7. Anti-pattern thường gặp

## Anti-pattern 1

Embed dữ liệu tăng không giới hạn.

Ví dụ:

-   Lịch sử đăng nhập.
-   Tin nhắn.
-   Nhật ký hệ thống.

Các dữ liệu này nên tách thành Collection riêng.

## Anti-pattern 2

Reference mọi thứ.

Điều này làm tăng số lượng truy vấn và khiến ứng dụng phức tạp hơn.

## Anti-pattern 3

Thiết kế giống hệt SQL mà không xem xét cách MongoDB hoạt động.

------------------------------------------------------------------------

# 8. Checklist thiết kế Schema

Trước khi tạo Collection, hãy tự hỏi:

-   Dữ liệu có luôn được đọc cùng nhau không?
-   Dữ liệu có tăng vô hạn không?
-   Dữ liệu có được chia sẻ giữa nhiều document không?
-   Truy vấn phổ biến nhất là gì?
-   Có cần cập nhật từng phần thường xuyên không?

------------------------------------------------------------------------

# 9. Câu cần nhớ

-   MongoDB không khuyến khích sao chép mô hình SQL một cách máy móc.
-   Embed giúp đọc nhanh.
-   Reference giúp mở rộng tốt.
-   Thiết kế schema nên xuất phát từ nhu cầu truy vấn.

------------------------------------------------------------------------

# 10. Self-check

## Mức 1

1.  Embed là gì?
2.  Reference là gì?
3.  Khi nào nên dùng Embed?

## Mức 2

So sánh ưu và nhược điểm của Embed và Reference.

## Mức 3

Thiết kế schema cho hệ thống blog gồm:

-   User
-   Post
-   Comment

Giải thích vì sao bạn chọn Embed hoặc Reference cho từng phần.

------------------------------------------------------------------------

# 11. Điều kiện học tiếp

Bạn nên chuyển sang chương tiếp theo khi:

-   Phân biệt được Embed và Reference.
-   Biết phân tích schema theo nhu cầu truy vấn.
-   Nhận diện được các anti-pattern phổ biến.

Chương tiếp theo sẽ học **Replication** -- cơ chế sao chép dữ liệu để
tăng tính sẵn sàng và khả năng chịu lỗi của MongoDB.
