# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 18

# Chặng 18 --- System Design cho Vector Search & RAG Production

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu kiến trúc tổng thể của một hệ thống RAG.
-   Biết luồng dữ liệu từ lúc tài liệu được đưa vào đến khi LLM tạo câu
    trả lời.
-   Hiểu các thành phần cần có trong môi trường production.
-   Nhận biết các điểm nghẽn và cách tối ưu.

------------------------------------------------------------------------

# 2. Bức tranh tổng thể

``` text
          Data Sources
      (PDF, DB, API, Web)
               │
               ▼
          Ingestion Pipeline
               │
               ▼
        Cleaning & Chunking
               │
               ▼
      Embedding Generation
               │
               ▼
        MongoDB Atlas
     Documents + Vectors
               │
               ▼
         Vector Retrieval
               │
               ▼
      Context Assembly
               │
               ▼
              LLM
               │
               ▼
           Final Answer
```

------------------------------------------------------------------------

# 3. Vai trò từng thành phần

### Data Sources

Nguồn dữ liệu gốc: tài liệu, website, cơ sở dữ liệu, API.

### Ingestion

Thu thập dữ liệu và chuẩn hóa định dạng.

### Chunking

Chia tài liệu thành các đoạn nhỏ để tăng chất lượng truy xuất.

### Embedding

Chuyển mỗi đoạn thành vector.

### MongoDB Atlas

Lưu: - Nội dung - Metadata - Embedding - Vector Index

### Retrieval

Tìm các đoạn liên quan nhất với câu hỏi.

### Context Assembly

Ghép các đoạn được tìm thấy thành context gửi cho LLM.

### LLM

Sinh câu trả lời dựa trên context đã truy xuất.

------------------------------------------------------------------------

# 4. Pipeline cập nhật dữ liệu

``` text
Document Changed
       │
       ▼
 Detect Change
       │
       ▼
 Re-chunk
       │
       ▼
 Re-embed
       │
       ▼
 Update MongoDB
```

Không nên tạo lại toàn bộ embedding nếu chỉ một tài liệu thay đổi.

------------------------------------------------------------------------

# 5. Queue và Batch

Đối với lượng dữ liệu lớn:

-   Đưa tài liệu vào Queue.
-   Sinh embedding theo Batch.
-   Ghi xuống MongoDB theo lô.

Lợi ích:

-   Giảm tải.
-   Dễ mở rộng.
-   Dễ retry khi lỗi.

------------------------------------------------------------------------

# 6. Cache

Có thể cache:

-   Embedding của câu hỏi phổ biến.
-   Kết quả Vector Search.
-   Câu trả lời của LLM.

Điều này giúp giảm chi phí và độ trễ.

------------------------------------------------------------------------

# 7. Monitoring

Theo dõi:

-   Latency.
-   Recall benchmark.
-   Tỷ lệ lỗi embedding.
-   Thời gian indexing.
-   Chi phí LLM.
-   Tốc độ ingest.

------------------------------------------------------------------------

# 8. Các điểm nghẽn thường gặp

-   Chunk quá lớn hoặc quá nhỏ.
-   Embedding model không phù hợp.
-   Vector index chưa tối ưu.
-   Context gửi cho LLM quá dài.
-   Không có benchmark.

------------------------------------------------------------------------

# 9. Best Practices

-   Thiết kế pipeline theo từng bước độc lập.
-   Dùng queue cho ingest.
-   Version hóa embedding.
-   Đánh giá định kỳ bằng benchmark.
-   Theo dõi cả chất lượng và chi phí.

------------------------------------------------------------------------

# 10. Self-check

## Mức 1

-   Vai trò của Chunking là gì?

## Mức 2

-   Vì sao nên dùng Queue khi ingest dữ liệu lớn?

## Mức 3

-   Hãy phác thảo kiến trúc RAG cho hệ thống hỏi đáp tài liệu nội bộ.

------------------------------------------------------------------------

# 11. Điều kiện học tiếp

Bạn đã có nền tảng để thiết kế một hệ thống Vector Search/RAG hoàn
chỉnh. Chặng tiếp theo sẽ đi sâu vào các mẫu kiến trúc nâng cao như
Multi-stage Retrieval, Agentic RAG và các chiến lược tối ưu context cho
LLM.
