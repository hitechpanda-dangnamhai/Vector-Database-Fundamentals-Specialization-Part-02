# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 25

# Chặng 25 --- AI Engineering Architecture: Bức tranh toàn cảnh

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Kết nối toàn bộ các thành phần đã học thành một kiến trúc thống
    nhất.
-   Hiểu luồng dữ liệu end-to-end của một hệ thống AI hiện đại.
-   Biết cách phân tách các tầng trong hệ thống để dễ mở rộng và bảo
    trì.
-   Hiểu các điểm cần giám sát khi đưa hệ thống vào production.

------------------------------------------------------------------------

# 2. Kiến trúc tổng thể

``` text
          Data Sources
     (PDF, API, Database)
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
     Vector Database (MongoDB)
               │
      ┌────────┴────────┐
      ▼                 ▼
 Keyword Search   Vector Search
      └────────┬────────┘
               ▼
        Hybrid Retrieval
               │
               ▼
      Re-ranking / Graph
               │
               ▼
     Context Engineering
               │
               ▼
     Memory + Tool Calling
               │
               ▼
         Agent Workflow
               │
               ▼
              LLM
               │
               ▼
        Final Response
```

------------------------------------------------------------------------

# 3. Các tầng chính

## Data Layer

-   Tài liệu
-   CSDL
-   API
-   Web

## Knowledge Layer

-   Chunk
-   Metadata
-   Embedding
-   Knowledge Graph

## Retrieval Layer

-   Keyword Search
-   Vector Search
-   Hybrid Search
-   Multi-stage Retrieval

## Intelligence Layer

-   Context Assembly
-   Memory
-   Tool Calling
-   Planning
-   Reflection

## Application Layer

-   Chatbot
-   AI Assistant
-   Copilot
-   Search Engine

------------------------------------------------------------------------

# 4. Quan sát hệ thống (Observability)

Theo dõi:

-   Latency
-   Recall
-   Precision
-   Token Usage
-   Chi phí LLM
-   Error Rate
-   Throughput

Không thể cải thiện thứ mà bạn không đo lường.

------------------------------------------------------------------------

# 5. Chi phí

Các nguồn chi phí chính:

-   Embedding
-   Vector Storage
-   LLM
-   Search Infrastructure
-   Network

Luôn đánh giá giữa chất lượng và tổng chi phí sở hữu (TCO).

------------------------------------------------------------------------

# 6. Khả năng mở rộng

Khi hệ thống phát triển:

-   Tách Ingestion.
-   Tách Embedding Service.
-   Tách Search Nodes.
-   Dùng Queue.
-   Scale độc lập từng thành phần.

Tránh thiết kế một dịch vụ làm mọi việc.

------------------------------------------------------------------------

# 7. Nguyên tắc thiết kế

-   Module hóa.
-   Có benchmark.
-   Có monitoring.
-   Có fallback.
-   Có version cho model và embedding.
-   Có khả năng thay thế từng thành phần.

------------------------------------------------------------------------

# 8. Sai lầm thường gặp

1.  Chỉ tập trung vào LLM.
2.  Bỏ qua chất lượng dữ liệu.
3.  Không đánh giá Retrieval.
4.  Thiếu monitoring.
5.  Tối ưu cục bộ thay vì tối ưu toàn hệ thống.

------------------------------------------------------------------------

# 9. Best Practices

-   Thiết kế pipeline rõ ràng.
-   Đo lường liên tục.
-   Tự động hóa đánh giá.
-   Tối ưu từng tầng nhưng luôn kiểm tra tác động lên toàn hệ thống.
-   Chuẩn bị cho việc thay đổi model và công nghệ trong tương lai.

------------------------------------------------------------------------

# 10. Self-check

## Mức 1

-   Hãy liệt kê các tầng chính của một hệ thống AI Retrieval.

## Mức 2

-   Vì sao Retrieval, Memory và LLM nên được tách thành các thành phần
    độc lập?

## Mức 3

-   Thiết kế kiến trúc AI cho một trợ lý doanh nghiệp có khả năng tìm
    kiếm tài liệu, truy cập API nội bộ và ghi nhớ lịch sử làm việc của
    người dùng.

------------------------------------------------------------------------

# 11. Kết thúc phần I

Bạn đã hoàn thành phần nền tảng của giáo trình.

Các chương tiếp theo có thể đi sâu vào:

-   AI Coding Systems
-   Enterprise RAG
-   Multi-Agent Systems
-   Distributed Memory
-   AI Operating Systems
-   Context Engineering nâng cao
-   AI Software Engineering
