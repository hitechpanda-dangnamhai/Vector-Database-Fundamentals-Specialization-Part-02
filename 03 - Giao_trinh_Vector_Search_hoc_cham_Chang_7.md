# Giáo trình Vector Search MongoDB Atlas (Học chậm) --- Chặng 7

# Chặng 7 --- Bước 2: Generate Embeddings

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu quy trình tạo embedding.
-   Biết cách chọn embedding model.
-   Biết cách lưu embedding vào MongoDB.
-   Hiểu khái niệm embedding version.

------------------------------------------------------------------------

# 2. Tại sao cần Generate Embeddings?

Vector Search không thể tìm trực tiếp trên văn bản.

Pipeline luôn là:

``` text
Text
   │
   ▼
Embedding Model
   │
   ▼
Vector
```

Không có vector thì không thể Vector Search.

------------------------------------------------------------------------

# 3. Mental Model

Hãy tưởng tượng một phiên dịch viên.

Con người nói tiếng Việt.

Máy tính chỉ hiểu "ngôn ngữ vector".

Embedding model chính là người phiên dịch.

------------------------------------------------------------------------

# 4. Chọn Embedding Model

Một số lựa chọn phổ biến:

  Model                           Phù hợp
  ------------------------------- --------------------------------
  OpenAI text-embedding-3-small   Cân bằng chi phí và chất lượng
  OpenAI text-embedding-3-large   Chất lượng cao
  sentence-transformers           Chạy cục bộ
  Voyage AI                       Semantic Search

Điều quan trọng là **query và dữ liệu phải dùng cùng một model**.

------------------------------------------------------------------------

# 5. Quy trình tạo Embedding

``` text
Document
    │
    ▼
Chunk (nếu cần)
    │
    ▼
Embedding Model
    │
    ▼
Vector
    │
    ▼
MongoDB
```

------------------------------------------------------------------------

# 6. Ví dụ Python

``` python
from openai import OpenAI

client = OpenAI()

response = client.embeddings.create(
    model="text-embedding-3-small",
    input="Laptop mỏng nhẹ pin lâu"
)

vector = response.data[0].embedding

print(len(vector))
```

Kết quả là một vector có hàng nghìn hoặc hàng trăm chiều (tùy model).

------------------------------------------------------------------------

# 7. Lưu vào MongoDB

``` python
doc = {
    "name": "Laptop ABC",
    "description": "Laptop mỏng nhẹ pin lâu",
    "embedding": vector
}
```

Sau đó insert document như bình thường.

------------------------------------------------------------------------

# 8. Embedding Version

Nên lưu thêm:

``` json
{
  "embedding_model": "text-embedding-3-small",
  "embedding_version": 1
}
```

Điều này giúp biết dữ liệu được tạo bằng model nào.

Khi đổi model, có thể tái tạo embedding một cách có kiểm soát.

------------------------------------------------------------------------

# 9. Sai lầm thường gặp

1.  Dùng model A để index và model B để query.
2.  Không lưu phiên bản embedding.
3.  Tạo lại embedding mỗi lần người dùng tìm kiếm thay vì chỉ tạo cho
    query.
4.  Không batch dữ liệu khi tạo embedding số lượng lớn.

------------------------------------------------------------------------

# 10. Best Practices

-   Batch khi xử lý nhiều document.
-   Lưu embedding cùng metadata.
-   Theo dõi model và version.
-   Chỉ regenerate khi thực sự cần.

------------------------------------------------------------------------

# 11. Self-check

### Mức 1

-   Embedding model làm nhiệm vụ gì?

### Mức 2

-   Vì sao phải dùng cùng embedding model cho dữ liệu và query?

### Mức 3

-   Vì sao nên lưu embedding version?

------------------------------------------------------------------------

# 12. Điều kiện học tiếp

Bạn nên chuyển sang Chặng 8 khi:

-   Biết cách tạo embedding.
-   Hiểu pipeline từ text sang vector.
-   Hiểu vai trò của embedding version.
