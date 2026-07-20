# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 17

# Chặng 17 --- Search Nodes và Kiến trúc Production

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Search Node là gì.
-   Biết vì sao nên tách Search khỏi Database Node.
-   Hiểu kiến trúc mở rộng cho Vector Search.
-   Biết khi nào cần triển khai Search Nodes.

------------------------------------------------------------------------

# 2. Bài toán Production

Một hệ thống AI Search lớn phải xử lý đồng thời:

-   Ghi dữ liệu mới.
-   Cập nhật embedding.
-   Truy vấn Vector Search.
-   Các truy vấn CRUD thông thường.

Nếu mọi tác vụ đều chạy trên cùng một cụm máy, chúng sẽ cạnh tranh CPU,
RAM và I/O.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng một nhà hàng.

Nếu đầu bếp vừa phải nấu ăn, vừa nhận đơn, vừa tính tiền thì hiệu suất
sẽ giảm.

Giải pháp là phân chia công việc:

-   Quầy thu ngân.
-   Nhà bếp.
-   Nhân viên phục vụ.

Search Nodes cũng là một cách chuyên môn hóa tài nguyên.

------------------------------------------------------------------------

# 4. Search Node là gì?

Search Node là các nút được tối ưu cho việc lập chỉ mục và thực hiện tìm
kiếm.

Ý tưởng là tách tải tìm kiếm khỏi các node xử lý cơ sở dữ liệu thông
thường.

Điều này giúp:

-   Giảm ảnh hưởng giữa ghi dữ liệu và truy vấn.
-   Tăng khả năng mở rộng.
-   Ổn định hiệu năng.

------------------------------------------------------------------------

# 5. Kiến trúc đơn giản

``` text
        Application
             │
             ▼
      MongoDB Cluster
      ├──────────────┐
      │              │
Database Nodes   Search Nodes
 CRUD          Vector Search
```

Database Nodes tập trung vào lưu trữ và cập nhật dữ liệu.

Search Nodes tập trung vào tìm kiếm.

------------------------------------------------------------------------

# 6. Khi nào cần Search Nodes?

Nên cân nhắc khi:

-   Có lượng truy vấn tìm kiếm lớn.
-   Dữ liệu đạt hàng triệu vector.
-   Nhiều người dùng truy cập đồng thời.
-   Độ trễ tìm kiếm trở thành yêu cầu quan trọng.

Với hệ thống nhỏ, có thể chưa cần tách riêng.

------------------------------------------------------------------------

# 7. Trade-off

  Lợi ích                            Chi phí
  ---------------------------------- -------------------------------
  Hiệu năng tốt hơn                  Chi phí hạ tầng tăng
  Dễ mở rộng                         Kiến trúc phức tạp hơn
  Ít ảnh hưởng giữa Search và CRUD   Cần theo dõi nhiều thành phần

Không phải hệ thống nào cũng cần Search Nodes.

------------------------------------------------------------------------

# 8. Ví dụ thực tế

Một website thương mại điện tử:

-   Người dùng tìm kiếm sản phẩm.
-   Nhân viên cập nhật giá.
-   Hệ thống đồng bộ tồn kho.

Nếu mọi tác vụ dùng chung tài nguyên, truy vấn tìm kiếm có thể chậm vào
giờ cao điểm.

Search Nodes giúp giảm tình trạng này.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

1.  Triển khai Search Nodes quá sớm khi dữ liệu còn nhỏ.
2.  Chỉ theo dõi CPU mà bỏ qua độ trễ truy vấn.
3.  Không benchmark trước khi thay đổi kiến trúc.
4.  Nghĩ rằng Search Nodes tự động giải quyết mọi vấn đề hiệu năng.

------------------------------------------------------------------------

# 10. Best Practices

-   Bắt đầu với kiến trúc đơn giản.
-   Đo tải thực tế trước khi mở rộng.
-   Theo dõi latency, throughput và chi phí.
-   Mở rộng theo nhu cầu thay vì dự đoán.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

-   Search Node dùng để làm gì?

## Mức 2

-   Vì sao nên tách Search khỏi CRUD trong một số hệ thống?

## Mức 3

-   Hãy đề xuất thời điểm nên cân nhắc triển khai Search Nodes cho một
    hệ thống Product Search.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Bạn nên chuyển sang Chặng 18 khi:

-   Hiểu vai trò của Search Nodes.
-   Biết lợi ích và chi phí của việc tách Search.
-   Hiểu rằng kiến trúc production phải dựa trên benchmark và nhu cầu
    thực tế.
