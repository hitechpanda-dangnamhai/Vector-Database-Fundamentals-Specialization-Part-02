# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 15

# Chặng 15 --- Hybrid Search: Kết hợp Keyword Search và Vector Search

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu Hybrid Search là gì.
-   Biết vì sao chỉ dùng Keyword Search hoặc chỉ dùng Vector Search đều
    có hạn chế.
-   Hiểu các mô hình Hybrid Search phổ biến.
-   Biết khi nào nên áp dụng Hybrid Search trong thực tế.

------------------------------------------------------------------------

# 2. Vì sao cần Hybrid Search?

Giả sử người dùng tìm:

> "iPhone 15 Pro Max 256GB"

Trong trường hợp này:

-   Keyword Search rất mạnh vì tên sản phẩm chính xác.
-   Vector Search có thể trả về các điện thoại tương tự nhưng không đúng
    mẫu.

Ngược lại, nếu người dùng tìm:

> "điện thoại chụp ảnh đẹp cho du lịch"

Keyword Search khó hiểu ý nghĩa.

Vector Search lại phát huy tác dụng.

=\> Mỗi phương pháp có điểm mạnh riêng.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn tuyển nhân viên.

Một người đánh giá:

-   Hồ sơ (Keyword).

Người khác đánh giá:

-   Kỹ năng và tiềm năng (Semantic).

Hybrid Search kết hợp cả hai góc nhìn để đưa ra quyết định tốt hơn.

------------------------------------------------------------------------

# 4. So sánh

  Đặc điểm                Keyword      Vector
  ----------------------- ------------ ------------
  Từ khóa chính xác       ⭐⭐⭐⭐⭐   ⭐⭐
  Hiểu ngữ nghĩa          ⭐           ⭐⭐⭐⭐⭐
  Chịu lỗi chính tả       ⭐           ⭐⭐⭐⭐
  Tìm tài liệu tương tự   ⭐           ⭐⭐⭐⭐⭐

Hybrid Search cố gắng tận dụng ưu điểm của cả hai.

------------------------------------------------------------------------

# 5. Một số cách kết hợp

## Cách 1: Keyword trước

``` text
Keyword Search
      │
      ▼
100 kết quả
      │
      ▼
Vector Re-ranking
      │
      ▼
Top 10
```

## Cách 2: Vector trước

``` text
Vector Search
      │
      ▼
Top Candidates
      │
      ▼
Keyword Filter
```

## Cách 3: Song song

``` text
Keyword Search
        │
        ├────┐
        │    │
Vector Search│
        │    │
        ▼    ▼
      Merge + Ranking
```

------------------------------------------------------------------------

# 6. Re-ranking

Sau khi có danh sách ứng viên, hệ thống có thể tính điểm mới.

Ví dụ:

    Final Score

    =
    0.6 × Vector Score
    +
    0.4 × Keyword Score

Đây chỉ là một ví dụ. Trong thực tế, cách tính điểm phụ thuộc vào từng
hệ thống.

------------------------------------------------------------------------

# 7. Ví dụ Product Search

Người dùng nhập:

> "Laptop gaming RTX"

Keyword Search:

-   Tìm đúng từ "RTX".

Vector Search:

-   Hiểu rằng "gaming laptop" liên quan đến GPU mạnh.

Hybrid Search:

-   Trả về đúng laptop có RTX và phù hợp ngữ nghĩa.

------------------------------------------------------------------------

# 8. Ví dụ RAG

Người dùng hỏi:

> "Làm sao tối ưu HNSW?"

Keyword Search:

-   Tìm đúng tài liệu có chữ HNSW.

Vector Search:

-   Tìm thêm tài liệu nói về ANN, Recall hoặc Index tuning dù không nhắc
    đúng từ "HNSW".

Kết quả đầy đủ hơn.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

1.  Nghĩ Hybrid Search luôn tốt hơn mọi trường hợp.
2.  Không chuẩn hóa điểm giữa Keyword và Vector.
3.  Chỉ đánh giá bằng một vài ví dụ thay vì benchmark trên tập dữ liệu
    đủ lớn.
4.  Không theo dõi chất lượng sau khi thay đổi cách kết hợp.

------------------------------------------------------------------------

# 10. Best Practices

-   Xác định rõ mục tiêu của hệ thống (Product Search, RAG, FAQ...).
-   Thử nhiều chiến lược kết hợp.
-   Đo Recall, Precision và độ trễ.
-   Điều chỉnh trọng số dựa trên dữ liệu thực tế.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

-   Hybrid Search là gì?

## Mức 2

-   Khi nào Keyword Search tốt hơn Vector Search?

## Mức 3

-   Hãy thiết kế một pipeline Hybrid Search cho website thương mại điện
    tử.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Bạn nên chuyển sang Chặng 16 khi:

-   Hiểu vì sao Hybrid Search ngày càng phổ biến.
-   Biết ít nhất hai cách kết hợp Keyword và Vector Search.
-   Có thể giải thích vai trò của Re-ranking.
