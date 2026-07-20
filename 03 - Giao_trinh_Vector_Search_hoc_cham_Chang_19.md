# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 19

# Chặng 19 --- Advanced Retrieval: Multi-stage Retrieval và Re-ranking

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu vì sao chỉ một lần Vector Search thường chưa đủ.
-   Biết kiến trúc Multi-stage Retrieval.
-   Hiểu Re-ranking bằng Cross-Encoder.
-   Biết các kỹ thuật nâng cao để cải thiện chất lượng RAG.

------------------------------------------------------------------------

# 2. Vì sao Retrieval một bước chưa đủ?

Trong nhiều hệ thống thực tế:

-   Vector Search rất nhanh.
-   Nhưng Top-K đầu tiên chưa chắc đã là các tài liệu tốt nhất.

Vì vậy, nhiều hệ thống sử dụng nhiều giai đoạn truy xuất.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng bạn tuyển nhân sự.

Vòng 1: - Lọc nhanh hàng nghìn hồ sơ.

Vòng 2: - Phỏng vấn kỹ vài chục ứng viên.

Vòng 3: - Chọn người phù hợp nhất.

Multi-stage Retrieval cũng hoạt động tương tự.

------------------------------------------------------------------------

# 4. Kiến trúc Multi-stage

``` text
User Query
     │
     ▼
Embedding
     │
     ▼
Vector Search
Top 100
     │
     ▼
Re-ranking
Top 20
     │
     ▼
Context Selection
Top 5
     │
     ▼
LLM
```

Mỗi giai đoạn thu hẹp tập kết quả để tăng chất lượng.

------------------------------------------------------------------------

# 5. Re-ranking là gì?

Re-ranking là bước đánh giá lại các ứng viên sau khi đã truy xuất.

Thay vì chỉ dựa trên khoảng cách vector, hệ thống sử dụng mô hình mạnh
hơn để xếp hạng.

Điều này thường cải thiện chất lượng nhưng làm tăng chi phí tính toán.

------------------------------------------------------------------------

# 6. Cross-Encoder

Một kỹ thuật phổ biến là Cross-Encoder.

Khác với Embedding Model:

-   Embedding Model mã hóa độc lập query và document.
-   Cross-Encoder xem đồng thời query và document để đánh giá mức độ
    liên quan.

Ưu điểm: - Độ chính xác cao.

Nhược điểm: - Chậm hơn. - Không phù hợp để áp dụng cho hàng triệu tài
liệu, nên thường chỉ dùng trên tập ứng viên nhỏ.

------------------------------------------------------------------------

# 7. Các kỹ thuật nâng cao

-   Query Expansion: mở rộng truy vấn bằng các từ hoặc ý liên quan.
-   HyDE: tạo tài liệu giả định rồi sinh embedding để tăng chất lượng
    truy xuất.
-   Parent--Child Retrieval: truy xuất theo đoạn nhỏ nhưng trả về tài
    liệu lớn hơn.
-   Multi-Vector Retrieval: biểu diễn một tài liệu bằng nhiều vector
    thay vì một.

------------------------------------------------------------------------

# 8. Trade-off

  Kỹ thuật         Chất lượng         Độ trễ       Chi phí
  ---------------- ------------------ ------------ ------------
  Vector Search    Trung bình - Cao   Thấp         Thấp
  \+ Re-ranking    Cao                Trung bình   Trung bình
  \+ Multi-stage   Rất cao            Cao hơn      Cao hơn

------------------------------------------------------------------------

# 9. Best Practices

-   Dùng Vector Search để lấy Top-K ứng viên.
-   Chỉ Re-rank trên số lượng tài liệu nhỏ.
-   Đo Recall và MRR sau mỗi thay đổi.
-   Cân bằng giữa chất lượng và độ trễ.

------------------------------------------------------------------------

# 10. Sai lầm thường gặp

1.  Re-rank toàn bộ dữ liệu.
2.  Chọn Top-K quá nhỏ ngay từ đầu.
3.  Không benchmark trước và sau khi thêm Re-ranking.
4.  Tăng chất lượng nhưng bỏ qua chi phí vận hành.

------------------------------------------------------------------------

# 11. Self-check

## Mức 1

-   Multi-stage Retrieval là gì?

## Mức 2

-   Vì sao Cross-Encoder chỉ nên dùng sau bước Vector Search?

## Mức 3

-   Thiết kế pipeline Retrieval cho chatbot tài liệu nội bộ với yêu cầu
    vừa nhanh vừa chính xác.

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Ở chương tiếp theo, bạn sẽ học cách tối ưu Context Window cho LLM bằng
Context Compression, Context Selection và các chiến lược giảm Context
Explosion trong hệ thống RAG.
