# Giáo trình MongoDB học chậm

# Phần 10 --- Transactions (Giao dịch)

> Trong nhiều tình huống, một thao tác nghiệp vụ bao gồm nhiều bước cập
> nhật dữ liệu. Nếu một bước thành công nhưng bước khác thất bại, dữ
> liệu có thể rơi vào trạng thái không nhất quán. Transactions giúp giải
> quyết vấn đề này.

------------------------------------------------------------------------

# 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Transaction là gì.
-   Biết tính chất ACID.
-   Hiểu khi nào cần Transaction.
-   Viết Transaction đơn giản bằng MongoDB.
-   Hiểu chi phí khi sử dụng Transaction.

------------------------------------------------------------------------

# 2. Vấn đề thực tế

Giả sử bạn xây dựng ứng dụng ngân hàng.

A chuyển 100.000 đồng cho B.

Quy trình:

1.  Trừ tiền tài khoản A.
2.  Cộng tiền tài khoản B.

Nếu bước 1 thành công nhưng bước 2 thất bại thì tiền sẽ "biến mất".

Đây là lý do Transactions tồn tại.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn ký hợp đồng mua nhà.

Chỉ khi:

-   Người mua chuyển tiền.
-   Người bán ký giấy.

thì giao dịch mới hoàn tất.

Nếu một bên không thực hiện, toàn bộ giao dịch bị hủy.

Transaction cũng hoạt động theo nguyên tắc **all-or-nothing**.

------------------------------------------------------------------------

# 4. Transaction là gì?

Transaction là tập hợp nhiều thao tác được thực hiện như một đơn vị duy
nhất.

Kết quả chỉ có hai khả năng:

-   **Commit**: mọi thao tác đều thành công.
-   **Abort/Rollback**: tất cả thay đổi bị hủy.

------------------------------------------------------------------------

# 5. ACID

  Thuộc tính    Ý nghĩa
  ------------- ------------------------------------------------
  Atomicity     Hoặc thành công toàn bộ, hoặc thất bại toàn bộ
  Consistency   Dữ liệu luôn hợp lệ
  Isolation     Các Transaction không ảnh hưởng lẫn nhau
  Durability    Sau khi Commit, dữ liệu không bị mất

------------------------------------------------------------------------

# 6. Ví dụ với MongoDB

``` javascript
const session = db.getMongo().startSession()

session.startTransaction()

try {

    session.getDatabase("bank")
        .accounts
        .updateOne(
            {name:"A"},
            {$inc:{balance:-100}}
        )

    session.getDatabase("bank")
        .accounts
        .updateOne(
            {name:"B"},
            {$inc:{balance:100}}
        )

    session.commitTransaction()

}catch(err){

    session.abortTransaction()

}
```

Ý tưởng chính:

-   Bắt đầu Transaction.
-   Thực hiện nhiều thao tác.
-   Commit nếu thành công.
-   Abort nếu có lỗi.

------------------------------------------------------------------------

# 7. Khi nào nên dùng?

Nên dùng khi:

-   Chuyển tiền.
-   Đặt hàng.
-   Thanh toán.
-   Đồng bộ nhiều Collection.

Không nên dùng cho mọi CRUD đơn giản vì sẽ làm tăng chi phí xử lý.

------------------------------------------------------------------------

# 8. Trade-off

Ưu điểm:

-   Đảm bảo tính nhất quán.
-   Giảm lỗi nghiệp vụ.

Nhược điểm:

-   Tốn tài nguyên hơn.
-   Giảm thông lượng.
-   Có thể tăng thời gian khóa tài nguyên.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

## Sai lầm 1

Dùng Transaction cho mọi thao tác.

Không phải CRUD nào cũng cần Transaction.

## Sai lầm 2

Transaction càng dài càng tốt.

Transaction nên ngắn để giảm khả năng xung đột.

## Sai lầm 3

Nhầm Transaction với Replication.

Replication giải quyết tính sẵn sàng.

Transaction giải quyết tính nhất quán.

------------------------------------------------------------------------

# 10. Câu cần nhớ

-   Transaction = nhiều thao tác như một thao tác.
-   Commit khi thành công.
-   Abort khi thất bại.
-   Chỉ dùng khi thật sự cần.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

1.  Transaction là gì?
2.  Commit là gì?
3.  Abort là gì?

## Mức 2

Giải thích Atomicity bằng ví dụ chuyển tiền.

## Mức 3

Thiết kế Transaction cho hệ thống đặt hàng gồm:

-   Trừ tồn kho.
-   Tạo đơn hàng.
-   Ghi lịch sử thanh toán.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Bạn nên chuyển sang chương tiếp theo khi:

-   Hiểu ACID.
-   Biết khi nào cần Transaction.
-   Viết được Transaction cơ bản.

Chương tiếp theo sẽ học **MongoDB Security** -- xác thực, phân quyền và
bảo vệ dữ liệu trong môi trường production.
