# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 21

# Chặng 21 --- Hierarchical Retrieval: Truy xuất phân cấp cho kho tri thức lớn

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Hierarchical Retrieval là gì.
-   Biết vì sao một Vector Index duy nhất có thể trở thành điểm nghẽn.
-   Hiểu cách tổ chức tri thức theo nhiều cấp.
-   Biết khi nào nên áp dụng Recursive Retrieval.

------------------------------------------------------------------------

# 2. Bài toán

Khi dữ liệu tăng lên:

-   Hàng triệu tài liệu.
-   Hàng tỷ chunk.
-   Nhiều domain khác nhau.

Nếu mọi thứ đều nằm trong một không gian tìm kiếm duy nhất:

-   Chi phí tìm kiếm tăng.
-   Nhiễu tăng.
-   Context Explosion dễ xảy ra hơn.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn vào một thư viện.

Bạn không tìm sách bằng cách xem từng cuốn.

Bạn đi theo nhiều cấp:

``` text
Thư viện
    │
    ▼
Khu vực
    │
    ▼
Kệ sách
    │
    ▼
Quyển sách
    │
    ▼
Trang
```

Hierarchical Retrieval cũng áp dụng ý tưởng tương tự.

------------------------------------------------------------------------

# 4. Kiến trúc phân cấp

``` text
User Query
      │
      ▼
Domain Selection
      │
      ▼
Collection Selection
      │
      ▼
Vector Search
      │
      ▼
Chunk Retrieval
      │
      ▼
LLM
```

Mỗi tầng giúp thu hẹp phạm vi tìm kiếm.

------------------------------------------------------------------------

# 5. Parent--Child Retrieval

Ví dụ:

-   Parent: Tài liệu.
-   Child: Các chunk.

Quy trình:

1.  Tìm các chunk liên quan.
2.  Xác định tài liệu cha.
3.  Lấy thêm các chunk lân cận nếu cần.

Cách này giúp giữ được ngữ cảnh đầy đủ hơn.

------------------------------------------------------------------------

# 6. Recursive Retrieval

Thay vì chỉ tìm một lần:

``` text
Query
  │
  ▼
Search cấp 1
  │
  ▼
Phát hiện Domain
  │
  ▼
Search cấp 2
  │
  ▼
Chi tiết hơn
```

Kết quả của bước trước định hướng cho bước tiếp theo.

------------------------------------------------------------------------

# 7. Domain-based Retrieval

Thay vì tìm trên toàn bộ dữ liệu:

-   Chọn đúng domain.
-   Sau đó mới thực hiện Vector Search.

Ví dụ:

-   Pháp lý
-   Tài chính
-   Y tế
-   Kỹ thuật

Điều này giúp tăng Precision và giảm chi phí.

------------------------------------------------------------------------

# 8. Liên hệ với Context Explosion

Hierarchical Retrieval giúp:

-   Giảm số lượng chunk cần xét.
-   Giảm token gửi tới LLM.
-   Tăng chất lượng context.
-   Dễ mở rộng khi dữ liệu tăng.

------------------------------------------------------------------------

# 9. Best Practices

-   Thiết kế taxonomy rõ ràng.
-   Kết hợp metadata và Vector Search.
-   Chỉ mở rộng xuống tầng sâu hơn khi cần.
-   Benchmark từng tầng của pipeline.

------------------------------------------------------------------------

# 10. Sai lầm thường gặp

1.  Phân cấp quá nhiều tầng.
2.  Không có tiêu chí chọn domain.
3.  Tổ chức dữ liệu thiếu nhất quán.
4.  Không đánh giá độ chính xác ở từng bước.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

-   Hierarchical Retrieval là gì?

## Mức 2

-   Parent--Child Retrieval giúp cải thiện điều gì?

## Mức 3

-   Thiết kế kiến trúc phân cấp cho hệ thống hỏi đáp tài liệu của một
    doanh nghiệp đa phòng ban.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Ở chương tiếp theo, bạn sẽ học về Knowledge Graph, Graph RAG và cách kết
hợp Vector Search với đồ thị tri thức để giải quyết các truy vấn có quan
hệ phức tạp.
