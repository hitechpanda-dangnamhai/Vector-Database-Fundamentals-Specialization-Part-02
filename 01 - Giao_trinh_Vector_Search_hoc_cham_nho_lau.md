# GIÁO TRÌNH VECTOR SEARCH — HỌC CHẬM, HIỂU SÂU, NHỚ LÂU

> Chủ đề: Vector Search với MongoDB và Cassandra  
> Đối tượng: Người mới học, cần kiến thức nối tiếp rõ ràng  
> Phương pháp: **Vấn đề → Trực giác → Khái niệm → Toán → Code → Database → Thuật toán → Hệ thống**

---

# 0. Cách sử dụng giáo trình này

Đừng cố đọc hết trong một lần.

Mỗi buổi chỉ nên học **một chặng** theo đúng thứ tự:

1. Đọc phần giải thích bằng lời.
2. Tự nói lại bằng lời của mình.
3. Chạy ví dụ nhỏ.
4. Trả lời câu tự kiểm tra mà không nhìn tài liệu.
5. Chỉ chuyển sang phần sau khi hiểu được ít nhất 70–80%.

## Quy tắc học quan trọng

Bạn chỉ cần nhớ một chuỗi duy nhất:

```text
Dữ liệu
→ Embedding
→ Vector
→ Đo độ gần
→ Tìm Top-K
→ Index
→ ANN
→ Database
→ Scale hệ thống
```

Nếu bị quên hoặc rối, hãy quay về chuỗi này.

---

# 1. Bản đồ kiến thức toàn khóa

Toàn bộ chủ đề Vector Search có thể chia thành 8 chặng.

| Chặng | Câu hỏi cần trả lời |
|---|---|
| 1. Vấn đề | Tại sao keyword search chưa đủ? |
| 2. Vector | Vector và embedding là gì? |
| 3. Similarity | Máy tính biết hai dữ liệu giống nhau bằng cách nào? |
| 4. Exact Search | Tìm vector gần nhất bằng cách đơn giản nhất ra sao? |
| 5. Embedding Pipeline | Vector thật được tạo và lưu thế nào? |
| 6. Database | MongoDB và Cassandra tìm vector ra sao? |
| 7. ANN và HNSW | Tại sao phải tìm gần đúng? |
| 8. System Design | Làm sao phục vụ hàng triệu hoặc hàng tỷ vector? |

Không nên học HNSW, Cassandra SAI hoặc quantization trước khi hiểu chắc chặng 1–5.

---

# CHẶNG 1 — HIỂU VẤN ĐỀ TRƯỚC KHI HỌC CÔNG NGHỆ

## 1.1. Keyword search làm gì?

Keyword search tìm dữ liệu dựa trên từ hoặc cụm từ xuất hiện trong nội dung.

Ví dụ người dùng tìm:

```text
laptop nhẹ pin lâu
```

Nhưng sản phẩm trong database ghi:

```text
ultrabook 1.2kg, battery 18 hours
```

Hai nội dung có ý nghĩa gần giống nhau, nhưng từ ngữ không giống nhau.

Keyword search có thể không tìm thấy.

## 1.2. Vector search giải quyết điều gì?

Vector search không chỉ so sánh chữ.

Nó cố gắng so sánh **ý nghĩa**.

Ta muốn hệ thống hiểu rằng:

```text
laptop nhẹ pin lâu
```

gần nghĩa với:

```text
ultrabook 1.2kg, battery 18 hours
```

## 1.3. Câu cần thuộc

> **Keyword search tìm chữ giống nhau. Vector search tìm ý nghĩa gần nhau.**

Đây là nền móng của toàn bộ khóa học.

## 1.4. Tự kiểm tra

Không nhìn tài liệu, hãy trả lời:

1. Tại sao keyword search có thể thất bại?
2. Vector search khác keyword search ở điểm nào?
3. Cho một ví dụ hai câu khác chữ nhưng gần nghĩa.

---

# CHẶNG 2 — VECTOR VÀ EMBEDDING

## 2.1. Mental model: Bản đồ ý nghĩa

Hãy tưởng tượng có một bản đồ rất lớn.

Mỗi câu, ảnh, sản phẩm hoặc bài hát được đặt tại một vị trí trên bản đồ.

Quy tắc:

- Dữ liệu giống nhau về ý nghĩa nằm gần nhau.
- Dữ liệu khác nhau nằm xa nhau.

Ví dụ:

```text
chó        gần cún con
chó        gần mèo hơn ô tô
chó        xa xe tải
```

## 2.2. Vector là gì?

Vector là một danh sách số.

Ví dụ:

```python
[0.9, 0.1]
```

Ta có thể xem nó như một tọa độ.

Vector hai chiều có hai số.

Vector 1.536 chiều có 1.536 số.

## 2.3. Embedding là gì?

Embedding là vector được một mô hình Machine Learning tạo ra từ dữ liệu.

```text
"chó con"
→ embedding model
→ [0.12, -0.41, 0.83, ...]
```

Phân biệt:

- **Vector**: danh sách số.
- **Embedding**: vector mang ý nghĩa, được sinh từ dữ liệu bởi model.

## 2.4. Dimension là gì?

Dimension là số lượng phần tử trong vector.

```python
[0.9, 0.1]          # 2 dimensions
[0.1, 0.2, 0.3]     # 3 dimensions
```

Index, dữ liệu và query phải sử dụng cùng số chiều.

## 2.5. Nguyên tắc bắt buộc

> **Dữ liệu và câu truy vấn phải được embed bằng cùng một model.**

Lý do:

Mỗi embedding model tạo ra một “bản đồ ý nghĩa” khác nhau.

Vector từ hai model khác nhau không nên đem so sánh trực tiếp.

## 2.6. Câu cần thuộc

```text
Dữ liệu thô
→ embedding model
→ embedding vector
```

## 2.7. Tự kiểm tra

1. Vector khác embedding thế nào?
2. Dimension là gì?
3. Vì sao query và data phải dùng cùng embedding model?

---

# CHẶNG 3 — MÁY TÍNH ĐO ĐỘ GIỐNG NHAU THẾ NÀO?

Khi đã biến dữ liệu thành vector, ta cần biết vector nào gần vector truy vấn nhất.

Có ba phép đo phổ biến:

1. Cosine similarity.
2. Dot product.
3. Euclidean distance.

Ở giai đoạn đầu, chỉ cần hiểu chắc cosine similarity.

---

## 3.1. Cosine similarity

Cosine similarity đo góc giữa hai vector.

- Gần `1`: rất giống.
- Gần `0`: ít liên quan.
- Gần `-1`: ngược hướng.

Công thức:

```text
cos(A, B) = (A · B) / (||A|| × ||B||)
```

Bạn chưa cần thuộc công thức ngay.

Trước tiên chỉ cần nhớ:

> **Cosine chủ yếu quan tâm hướng của vector.**

---

## 3.2. Ví dụ đơn giản

Giả sử:

```python
dog   = [0.9, 0.1]
cat   = [0.8, 0.2]
truck = [0.1, 0.9]

query = [0.85, 0.15]   # puppy
```

Query có hướng gần `dog` và `cat`, nhưng xa `truck`.

Kết quả có thể là:

```text
dog   → 0.997
cat   → 0.981
truck → 0.281
```

Máy tính không thực sự “hiểu” như con người.

Nó biến ý nghĩa thành số, sau đó dùng toán học để đo độ gần.

---

## 3.3. Dot product

Dot product là tích vô hướng:

```text
A · B = A1×B1 + A2×B2 + ... + An×Bn
```

Nếu vector đã normalize về độ dài 1:

```text
dot product = cosine similarity
```

Với người mới, dùng cosine thường dễ an toàn hơn.

---

## 3.4. Euclidean distance

Euclidean distance là khoảng cách đường thẳng giữa hai điểm.

Khác với cosine:

- Cosine càng lớn càng giống.
- Euclidean càng nhỏ càng giống.

---

## 3.5. Code cosine similarity

```python
import numpy as np

def cosine_similarity(a, b):
    a = np.array(a, dtype=float)
    b = np.array(b, dtype=float)

    numerator = np.dot(a, b)
    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    return numerator / denominator
```

Ví dụ:

```python
query = [0.85, 0.15]
dog = [0.9, 0.1]

score = cosine_similarity(query, dog)
print(score)
```

---

## 3.6. Tự kiểm tra

1. Cosine bằng 1 có ý nghĩa gì?
2. Euclidean lớn hay nhỏ thì giống nhau hơn?
3. Khi nào dot product bằng cosine?

---

# CHẶNG 4 — EXACT SEARCH: CÁCH TÌM ĐƠN GIẢN NHẤT

## 4.1. Bài toán Top-K

Ta có:

- Một query vector.
- Nhiều vector trong database.
- Muốn lấy `k` vector gần nhất.

Ví dụ:

```text
Top-3 sản phẩm giống query nhất
```

## 4.2. Brute-force

Cách đơn giản nhất:

1. Tính similarity giữa query và từng vector.
2. Sắp xếp theo score.
3. Lấy `k` kết quả đầu tiên.

```python
def top_k(query, database, k=3):
    results = []

    for name, vector in database.items():
        score = cosine_similarity(query, vector)
        results.append((name, score))

    results.sort(key=lambda item: item[1], reverse=True)

    return results[:k]
```

## 4.3. Ví dụ đầy đủ

```python
database = {
    "dog": [0.9, 0.1],
    "cat": [0.8, 0.2],
    "truck": [0.1, 0.9],
}

query = [0.85, 0.15]

for name, score in top_k(query, database, k=3):
    print(name, round(score, 3))
```

## 4.4. Tại sao brute-force không scale?

Brute-force phải kiểm tra tất cả vector.

Độ phức tạp gần đúng:

```text
O(N × d)
```

Trong đó:

- `N`: số vector.
- `d`: số chiều.

Với 1.000 vector, brute-force có thể chấp nhận được.

Với 1 tỷ vector, nó quá chậm cho truy vấn real-time.

## 4.5. Khái niệm cần nhớ

- **KNN / Exact Nearest Neighbor**: tìm chính xác.
- **Brute-force / Flat search**: quét toàn bộ dữ liệu.
- **Top-K**: lấy `k` kết quả gần nhất.

## 4.6. Tự kiểm tra

1. Brute-force làm những bước nào?
2. Tại sao kết quả brute-force là exact?
3. Tại sao brute-force chậm khi N lớn?

---

# CHẶNG 5 — PIPELINE VECTOR SEARCH HOÀN CHỈNH

Đến đây bạn đã hiểu từng mảnh riêng lẻ.

Bây giờ nối chúng lại.

## 5.1. Pipeline lúc nhập dữ liệu

```text
Dữ liệu thô
→ embedding model
→ vector
→ lưu vector cùng metadata
→ build vector index
```

Ví dụ:

```text
Tên: UltraBook X1
Mô tả: 1.2kg laptop, 18h battery
Category: laptop
Price: 1500
Embedding: [0.013, -0.021, ...]
```

## 5.2. Pipeline lúc tìm kiếm

```text
Câu hỏi người dùng
→ cùng embedding model
→ query vector
→ vector database tìm Top-K
→ trả về document
```

## 5.3. Metadata là gì?

Metadata là dữ liệu mô tả đi kèm vector.

Ví dụ:

```json
{
  "name": "UltraBook X1",
  "category": "laptop",
  "price": 1500,
  "embedding": [0.013, -0.021]
}
```

Vector search thường kết hợp với filter:

```text
Tìm sản phẩm gần nghĩa nhất
NHƯNG chỉ lấy:
- category = laptop
- price < 2000
```

## 5.4. Index để làm gì?

Không có index:

```text
query → quét toàn bộ vector
```

Có vector index:

```text
query → dùng cấu trúc index → tìm nhanh một vùng ứng viên
```

Index không thay thế dữ liệu.

Index là cấu trúc phụ giúp truy vấn nhanh hơn.

## 5.5. Tự kiểm tra

Hãy tự vẽ lại hai pipeline:

1. Pipeline nhập dữ liệu.
2. Pipeline truy vấn.

Nếu chưa vẽ được mà không nhìn bài, chưa nên học tiếp.

---

# CHẶNG 6 — MONGODB VECTOR SEARCH

## 6.1. MongoDB lưu dữ liệu như thế nào?

MongoDB lưu document.

Ta có thể để vector nằm cùng document vận hành.

```json
{
  "name": "UltraBook X1",
  "description": "1.2kg laptop, 18h battery",
  "category": "laptop",
  "price": 1500,
  "embedding": [0.013, -0.021, 0.005]
}
```

Điểm mạnh:

- Vector và metadata nằm cùng nơi.
- Có thể semantic search kết hợp filter.
- Không cần đồng bộ sang một vector database riêng trong nhiều trường hợp.

---

## 6.2. Tạo embedding

```python
from openai import OpenAI

client = OpenAI()

def embed(text: str) -> list[float]:
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text,
    )

    return response.data[0].embedding
```

Điều cần nhớ:

```text
Model quyết định dimension.
Index phải khai báo đúng dimension đó.
```

---

## 6.3. Lưu document

```python
from pymongo import MongoClient

mongo = MongoClient("mongodb+srv://...")
collection = mongo["shop"]["products"]

product = {
    "name": "UltraBook X1",
    "description": "1.2kg laptop, 18h battery",
    "category": "laptop",
    "price": 1500,
}

product["embedding"] = embed(product["description"])

collection.insert_one(product)
```

---

## 6.4. Tạo vector index

Ví dụ cấu hình:

```json
{
  "fields": [
    {
      "type": "vector",
      "path": "embedding",
      "numDimensions": 1536,
      "similarity": "cosine"
    },
    {
      "type": "filter",
      "path": "category"
    },
    {
      "type": "filter",
      "path": "price"
    }
  ]
}
```

Ba thuộc tính phải hiểu:

- `path`: field chứa vector.
- `numDimensions`: số chiều.
- `similarity`: phép đo độ giống.

---

## 6.5. Query bằng `$vectorSearch`

```python
query_vector = embed("light laptop with long battery")

pipeline = [
    {
        "$vectorSearch": {
            "index": "vector_index",
            "path": "embedding",
            "queryVector": query_vector,
            "numCandidates": 100,
            "limit": 5,
            "filter": {
                "category": {"$eq": "laptop"}
            }
        }
    },
    {
        "$project": {
            "_id": 0,
            "name": 1,
            "description": 1,
            "score": {
                "$meta": "vectorSearchScore"
            }
        }
    }
]
```

---

## 6.6. Phân biệt `limit` và `numCandidates`

### `limit`

Số kết quả cuối cùng trả về.

```text
limit = 5
```

nghĩa là trả về 5 document.

### `numCandidates`

Số ứng viên mà thuật toán ANN khám phá trước khi chọn kết quả cuối.

```text
numCandidates = 100
limit = 5
```

nghĩa là:

1. Xem xét khoảng 100 ứng viên.
2. Chọn ra 5 ứng viên tốt nhất.

Quy luật:

- `numCandidates` cao → recall tốt hơn, chậm hơn.
- `numCandidates` thấp → nhanh hơn, dễ bỏ sót.

Rule of thumb ban đầu:

```text
numCandidates ≈ 10–20 × limit
```

Đây chỉ là điểm khởi đầu, không phải công thức tuyệt đối.

---

## 6.7. Ba lỗi MongoDB phổ biến

### Lỗi 1: Sai dimension

```text
Model tạo 1536 chiều
Index khai báo 768 chiều
```

Kết quả: lỗi hoặc hệ thống không hoạt động đúng.

### Lỗi 2: Query và data dùng khác model

Vector nằm trên hai không gian khác nhau.

Kết quả có thể không crash nhưng trả dữ liệu rất tệ.

### Lỗi 3: `numCandidates` quá thấp

```text
numCandidates = limit
```

Thuật toán không có đủ không gian tìm kiếm.

Recall giảm.

---

## 6.8. Bài tập

Viết lại một query MongoDB:

- Tìm 3 laptop gần nghĩa với `"máy nhẹ cho sinh viên"`.
- Chỉ lấy sản phẩm giá dưới 1.500.
- Dùng `numCandidates = 50`.

---

# CHẶNG 7 — CASSANDRA VECTOR SEARCH

Chỉ học phần này sau khi hiểu MongoDB pipeline.

Logic không thay đổi:

```text
embedding → lưu vector → index → ANN query
```

Chỉ khác cú pháp và kiến trúc database.

## 7.1. Tạo bảng

```sql
CREATE TABLE shop.products (
    id uuid PRIMARY KEY,
    name text,
    category text,
    embedding VECTOR<FLOAT, 1536>
);
```

Điểm cần nhớ:

```text
VECTOR<FLOAT, 1536>
```

nghĩa là vector float có đúng 1.536 chiều.

---

## 7.2. Tạo SAI index

```sql
CREATE INDEX ann_idx
ON shop.products(embedding)
USING 'sai'
WITH OPTIONS = {
    'similarity_function': 'cosine'
};
```

SAI là Storage-Attached Index.

Ở mức nhập môn, chỉ cần hiểu:

> SAI là hạ tầng index mà Cassandra dùng để hỗ trợ truy vấn vector.

---

## 7.3. Query ANN

```sql
SELECT name, category
FROM shop.products
ORDER BY embedding ANN OF [0.011, -0.019, 0.006]
LIMIT 3;
```

Cú pháp phải nhớ:

```text
ORDER BY vector_column ANN OF query_vector
LIMIT k
```

## 7.4. Lấy similarity score

```sql
SELECT
    name,
    similarity_cosine(
        embedding,
        [0.011, -0.019, 0.006]
    ) AS score
FROM shop.products
ORDER BY embedding ANN OF [0.011, -0.019, 0.006]
LIMIT 3;
```

## 7.5. MongoDB và Cassandra khác nhau ở đâu?

| Tiêu chí | MongoDB | Cassandra |
|---|---|---|
| Data model | Document | Wide-column |
| Vector query | `$vectorSearch` | `ANN OF` |
| Index | Atlas Vector Search | SAI |
| Điểm mạnh | Metadata + semantic search thuận tiện | Scale ngang và high availability |
| Phù hợp | Ứng dụng đang dùng MongoDB | Hệ thống distributed, dữ liệu lớn |

## 7.6. Bài tập

Viết câu CQL:

- Tìm 5 sản phẩm gần query vector nhất.
- Lấy thêm cosine score.

---

# CHẶNG 8 — TỪ EXACT KNN ĐẾN ANN

## 8.1. Vấn đề

Brute-force exact search:

```text
Query
→ so sánh với tất cả N vector
```

Độ phức tạp:

```text
O(N × d)
```

Khi N quá lớn, không thể giữ latency thấp.

## 8.2. ANN là gì?

ANN viết tắt của:

```text
Approximate Nearest Neighbor
```

Nó tìm kết quả gần đúng thay vì đảm bảo chính xác tuyệt đối.

Đổi lại, nó nhanh hơn rất nhiều.

## 8.3. Recall là gì?

Recall đo xem ANN tìm được bao nhiêu kết quả đúng so với exact search.

Ví dụ:

- Exact Top-100 là đáp án chuẩn.
- ANN tìm trúng 97 kết quả.

Khi đó:

```text
Recall = 97%
```

## 8.4. Trade-off quan trọng nhất

```text
Tìm rộng hơn
→ recall cao hơn
→ chậm hơn

Tìm hẹp hơn
→ nhanh hơn
→ recall thấp hơn
```

Các tham số như:

- `numCandidates`
- `efSearch`
- `nprobe`

đều là các “núm vặn” của trade-off này.

## 8.5. Câu cần thuộc

> **Exact 100% nhưng timeout có thể tệ hơn approximate 98% trong 20ms.**

---

# CHẶNG 9 — BA HỌ THUẬT TOÁN TÌM VECTOR

## 9.1. Flat / Brute-force

Cách hoạt động:

```text
Quét tất cả vector
```

Ưu điểm:

- Chính xác.
- Đơn giản.
- Không cần build index phức tạp.

Nhược điểm:

- Chậm khi dữ liệu lớn.

Dùng khi:

- N nhỏ.
- Sau một filter rất chặt.
- Cần ground truth để đo recall.

---

## 9.2. IVF

IVF chia vector thành nhiều cluster.

```text
Toàn bộ vector
→ cluster 1
→ cluster 2
→ cluster 3
...
```

Khi query:

1. Tìm cluster gần query.
2. Chỉ dò một số cluster.
3. Không quét toàn bộ dữ liệu.

Tham số thường gặp:

```text
nprobe
```

- `nprobe` cao → tìm nhiều cluster → recall cao hơn.
- `nprobe` thấp → nhanh hơn.

Mental model:

> IVF giống như tìm nhà bằng cách chọn đúng vài quận trước, thay vì đi khắp thành phố.

---

## 9.3. HNSW

HNSW là graph nhiều tầng.

Mental model:

```text
Tầng trên: đường cao tốc
Tầng giữa: đường lớn
Tầng dưới: đường nhỏ
```

Query bắt đầu từ tầng trên.

Sau đó:

1. Nhảy nhanh đến vùng gần query.
2. Đi xuống tầng thấp hơn.
3. Tinh chỉnh kết quả.

Nó không cần đi qua mọi node.

## 9.4. Các tham số HNSW

### `M`

Số lượng kết nối mỗi node giữ.

- Cao → graph dày hơn.
- Recall tốt hơn.
- Tốn RAM hơn.
- Build lâu hơn.

### `efConstruction`

Số lượng ứng viên xem xét khi build graph.

- Cao → graph tốt hơn.
- Build lâu hơn.

### `efSearch`

Số lượng ứng viên khám phá lúc query.

- Cao → recall cao hơn.
- Query chậm hơn.

Trong MongoDB, `numCandidates` có vai trò gần với `efSearch`.

---

## 9.5. So sánh ngắn

| Thuật toán | Chính xác | Tốc độ | RAM | Khi dùng |
|---|---:|---:|---:|---|
| Flat | 100% | Chậm | Thấp | N nhỏ |
| IVF | Gần đúng | Nhanh | Trung bình | Dữ liệu lớn, RAM hạn chế |
| HNSW | Gần đúng, recall cao | Rất nhanh | Cao | Low-latency search |

---

# CHẶNG 10 — HIỂU HNSW BẰNG CODE ĐƠN GIẢN

Code dưới đây không phải HNSW production.

Nó chỉ minh họa ý tưởng:

```text
Không quét toàn bộ vector.
Chỉ đi qua các hàng xóm trong graph.
```

```python
import numpy as np
from collections import defaultdict

def cosine(a, b):
    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )

class MiniGraphANN:
    def __init__(self, max_neighbors=8):
        self.max_neighbors = max_neighbors
        self.vectors = []
        self.graph = defaultdict(list)

    def build(self, vectors):
        self.vectors = [
            np.array(v, dtype=float)
            for v in vectors
        ]

        for current_id, current_vector in enumerate(self.vectors):
            neighbors = []

            for other_id, other_vector in enumerate(self.vectors):
                if current_id == other_id:
                    continue

                score = cosine(current_vector, other_vector)
                neighbors.append((score, other_id))

            neighbors.sort(reverse=True)

            self.graph[current_id] = [
                node_id
                for _, node_id in neighbors[:self.max_neighbors]
            ]

    def search(self, query, k=3, search_budget=30):
        query = np.array(query, dtype=float)

        entry_node = 0
        visited = set()
        candidates = [
            (cosine(query, self.vectors[entry_node]), entry_node)
        ]
        results = []

        while candidates and len(visited) < search_budget:
            candidates.sort(reverse=True)
            score, node_id = candidates.pop(0)

            if node_id in visited:
                continue

            visited.add(node_id)
            results.append((score, node_id))

            for neighbor_id in self.graph[node_id]:
                if neighbor_id in visited:
                    continue

                neighbor_score = cosine(
                    query,
                    self.vectors[neighbor_id]
                )

                candidates.append(
                    (neighbor_score, neighbor_id)
                )

        results.sort(reverse=True)

        return results[:k]
```

Điểm cần nhìn:

```python
for neighbor_id in self.graph[node_id]:
```

Thuật toán chỉ mở rộng sang hàng xóm.

Nó không quét toàn bộ database.

---

# CHẶNG 11 — FILTER VÀ VECTOR SEARCH

## 11.1. Pre-filter

Lọc trước hoặc trong lúc ANN tìm kiếm.

Ví dụ:

```text
Chỉ tìm trong category = laptop
```

Ưu điểm:

- Kết quả cuối đúng điều kiện.
- Không lãng phí Top-K cho dữ liệu không hợp lệ.

## 11.2. Post-filter

ANN lấy kết quả trước, sau đó mới filter.

Ví dụ:

1. ANN lấy Top-10.
2. Loại tất cả sản phẩm không phải laptop.

Có thể xảy ra:

```text
Top-10 ban đầu
→ filter
→ còn 0 kết quả
```

## 11.3. Filter quá chặt

Nếu mỗi tenant chỉ có vài trăm hoặc vài nghìn vector, HNSW có thể không còn lợi thế lớn.

Khi đó exact/flat search trên tập nhỏ có thể hợp lý hơn.

## 11.4. Câu cần thuộc

> **Tập dữ liệu lớn chưa chắc phải dùng ANN nếu filter đã cắt nó thành một tập rất nhỏ.**

---

# CHẶNG 12 — SCALE HÀNG TRIỆU VÀ HÀNG TỶ VECTOR

## 12.1. Tính dung lượng một vector

Vector 1.536 chiều, mỗi phần tử float32 là 4 byte:

```text
1536 × 4 = 6144 byte
≈ 6 KB
```

Một tỷ vector:

```text
6 KB × 1.000.000.000
≈ 6 TB
```

Đây mới chỉ là raw vectors.

Chưa tính:

- Graph HNSW.
- Metadata.
- Index overhead.
- Replication.
- Cache.

## 12.2. Bottleneck chính

Ở quy mô lớn, vấn đề lớn thường là:

```text
RAM và storage
```

không chỉ là CPU.

## 12.3. Quantization

Quantization giảm độ chính xác số của vector để tiết kiệm bộ nhớ.

Ví dụ:

```text
float32 → int8
```

Mental model:

> Quantization giống nén ảnh: mất một ít chi tiết để giảm rất nhiều dung lượng.

Trade-off:

- Ít RAM hơn.
- Có thể nhanh hơn.
- Recall có thể giảm.
- Có thể cần re-ranking hoặc rescoring.

## 12.4. Sharding

Sharding chia vector sang nhiều node.

```text
1 tỷ vector
→ shard 1
→ shard 2
→ shard 3
→ ...
```

Khi query:

1. Gửi query đến các shard.
2. Mỗi shard trả Top-K cục bộ.
3. Hệ thống merge thành Top-K toàn cục.

## 12.5. Replication

Replication tạo nhiều bản sao để:

- High availability.
- Chịu lỗi.
- Tăng khả năng đọc.

Nhưng replication cũng làm tăng chi phí bộ nhớ và storage.

---

# CHẶNG 13 — THIẾT KẾ MỘT HỆ THỐNG RAG

## 13.1. RAG là gì?

RAG:

```text
Retrieval-Augmented Generation
```

Mục tiêu:

1. Tìm tài liệu liên quan.
2. Đưa tài liệu vào context của LLM.
3. LLM trả lời dựa trên tài liệu đó.

## 13.2. Pipeline RAG cơ bản

```text
Tài liệu
→ chia chunk
→ embedding
→ vector database

Câu hỏi
→ embedding
→ vector search
→ Top-K chunks
→ prompt + context
→ LLM
→ câu trả lời
```

## 13.3. Vector search không phải toàn bộ RAG

RAG còn phụ thuộc vào:

- Cách chunk tài liệu.
- Metadata.
- Query rewriting.
- Hybrid search.
- Re-ranking.
- Prompt.
- Model.
- Evaluation.

Vector search chỉ là tầng retrieval.

## 13.4. Các lỗi RAG thường gặp

### Khác embedding model

Query và document nằm trên hai không gian khác nhau.

### Chunk quá lớn

Chunk chứa nhiều chủ đề.

Embedding bị loãng.

### Chunk quá nhỏ

Thiếu context.

LLM không đủ thông tin trả lời.

### `numCandidates` thấp

Retriever bỏ sót tài liệu tốt.

### Chỉ dùng vector search

Một số query cần keyword chính xác, mã lỗi, tên class hoặc mã sản phẩm.

Khi đó hybrid search có thể tốt hơn.

---

# CHẶNG 14 — MONGODB, CASSANDRA HAY VECTOR DATABASE?

## 14.1. Dùng MongoDB khi

- Hệ thống đã dùng MongoDB.
- Muốn vector và operational data cùng chỗ.
- Cần filter metadata linh hoạt.
- Muốn giảm số hệ thống phải vận hành.

## 14.2. Dùng Cassandra khi

- Dữ liệu rất lớn.
- Write-heavy.
- Cần distributed và high availability.
- Team đã có kinh nghiệm Cassandra.

## 14.3. Dùng pgvector khi

- Team đã dùng PostgreSQL.
- Quy mô vừa.
- Muốn hệ thống đơn giản.
- Không muốn thêm database mới.

## 14.4. Dùng vector database chuyên dụng khi

- Vector là workload chính.
- Quy mô rất lớn.
- Yêu cầu latency và recall khắt khe.
- Chấp nhận vận hành thêm một hệ thống.

## 14.5. Câu staff-level cần nhớ

> **Chọn database không chỉ theo benchmark; phải tính cả dữ liệu hiện có, kỹ năng team, chi phí vận hành và độ phức tạp đồng bộ.**

---

# CHẶNG 15 — MONITORING VÀ EVALUATION

Một hệ thống vector search không thể chỉ kiểm tra bằng cảm giác.

## 15.1. Recall

Đo ANN so với exact ground truth.

## 15.2. Latency

Theo dõi:

- p50.
- p95.
- p99.

p99 quan trọng vì nó phản ánh trải nghiệm của nhóm query chậm nhất.

## 15.3. Zero-result rate

Tỷ lệ query không trả kết quả.

Có thể do:

- Filter quá chặt.
- Index chưa đủ dữ liệu.
- Query embedding lỗi.
- Post-filter.
- Dimension sai.

## 15.4. Index memory

Theo dõi:

- Raw vector size.
- Graph size.
- Cache hit.
- RAM pressure.

## 15.5. Embedding version

Lưu version:

```json
{
  "embedding_model": "model-A",
  "embedding_version": "v1"
}
```

Khi đổi model, nên:

1. Tạo vector version mới.
2. Re-embed dần.
3. Build index mới.
4. So sánh chất lượng.
5. Chuyển traffic.
6. Xóa index cũ sau.

Không nên thay model rồi dùng lẫn vector cũ và mới.

---

# CHẶNG 16 — THỨ TỰ HỌC ĐỀ XUẤT TRONG 14 NGÀY

## Ngày 1

Học:

- Keyword search và vector search.
- Bản đồ ý nghĩa.

Mục tiêu:

Tự giải thích được vector search mà không dùng từ kỹ thuật.

## Ngày 2

Học:

- Vector.
- Embedding.
- Dimension.
- Cùng embedding model.

Mục tiêu:

Vẽ được pipeline `text → model → vector`.

## Ngày 3

Học:

- Cosine.
- Dot product.
- Euclidean.

Mục tiêu:

Biết khi nào score cao hoặc thấp là tốt.

## Ngày 4

Học:

- Code cosine.
- Brute-force Top-K.

Mục tiêu:

Tự viết được hàm tìm Top-K.

## Ngày 5

Ôn toàn bộ ngày 1–4.

Không học thêm.

Tự làm lại ví dụ `dog, cat, truck`.

## Ngày 6

Học:

- Embedding pipeline.
- Metadata.
- Vector index.

## Ngày 7

Học MongoDB:

- Lưu embedding.
- Tạo index.
- `$vectorSearch`.

## Ngày 8

Ôn MongoDB:

- `limit`.
- `numCandidates`.
- Filter.
- Ba lỗi phổ biến.

## Ngày 9

Học Cassandra:

- `VECTOR<FLOAT, N>`.
- SAI.
- `ANN OF`.

## Ngày 10

Học:

- KNN.
- ANN.
- Recall.
- Trade-off speed–quality.

## Ngày 11

Học:

- Flat.
- IVF.
- HNSW.

Chỉ cần hiểu mental model.

## Ngày 12

Học:

- `M`.
- `efConstruction`.
- `efSearch`.
- Graph traversal.

## Ngày 13

Học:

- RAM.
- Quantization.
- Sharding.
- Replication.

## Ngày 14

Học:

- RAG.
- Chọn database.
- Monitoring.
- System design.

Sau ngày 14, quay lại làm một project nhỏ.

---

# CHẶNG 17 — PROJECT THỰC HÀNH NÊN LÀM

## Project 1: Vector Search không database

Dữ liệu:

```python
documents = [
    "laptop nhẹ pin lâu",
    "máy gaming hiệu năng cao",
    "tai nghe chống ồn",
    "ultrabook 1.2kg dùng 18 giờ",
]
```

Yêu cầu:

1. Tạo embedding cho từng câu.
2. Nhập query.
3. Tính cosine với tất cả document.
4. Trả Top-3.

Mục tiêu:

Hiểu toàn bộ lõi vector search.

---

## Project 2: MongoDB Semantic Product Search

Document:

```json
{
  "name": "...",
  "description": "...",
  "category": "...",
  "price": 0,
  "embedding": []
}
```

Yêu cầu:

1. Import 100 sản phẩm.
2. Embed description.
3. Tạo vector index.
4. Search bằng câu tự nhiên.
5. Filter theo category và price.
6. Hiển thị score.

---

## Project 3: RAG nhỏ

Nguồn dữ liệu:

- 10 file Markdown.
- Chia thành chunks.
- Tạo embedding.
- Lưu MongoDB hoặc Cassandra.
- Query Top-K.
- Đưa chunks vào LLM.

Thêm evaluation:

- 20 câu hỏi.
- Ghi expected document.
- Đo Recall@5.

---

# CHẶNG 18 — CÂU HỎI TỰ KIỂM TRA TOÀN KHÓA

## Cấp 1 — Nền tảng

1. Vector search giải quyết vấn đề gì?
2. Embedding là gì?
3. Dimension là gì?
4. Cosine similarity đo điều gì?
5. Top-K là gì?

## Cấp 2 — Vận dụng

1. Tại sao query và data phải dùng cùng embedding model?
2. Tại sao cần vector index?
3. `limit` khác `numCandidates` thế nào?
4. Cassandra dùng cú pháp nào để ANN search?
5. Pre-filter khác post-filter thế nào?

## Cấp 3 — Chuyên sâu

1. Vì sao brute-force là `O(N × d)`?
2. ANN đánh đổi điều gì?
3. Recall là gì?
4. HNSW nhanh vì sao?
5. `M`, `efConstruction`, `efSearch` ảnh hưởng thế nào?

## Cấp 4 — System Design

1. Một tỷ vector 1.536 chiều cần bao nhiêu raw storage?
2. Vì sao RAM là bottleneck?
3. Quantization giải quyết gì?
4. Khi nào nên dùng MongoDB?
5. Khi nào nên dùng Cassandra?
6. Khi nào nên dùng vector database chuyên dụng?
7. Làm sao đổi embedding model an toàn?

---

# CHẶNG 19 — CHEATSHEET MỘT TRANG

```text
1. Keyword search khớp chữ.
2. Vector search khớp ý nghĩa.
3. Embedding model biến dữ liệu thành vector.
4. Query và data phải dùng cùng model.
5. Cosine đo độ giống theo hướng.
6. Brute-force quét toàn bộ vector.
7. Exact KNN chính xác nhưng không scale.
8. ANN nhanh hơn nhưng đánh đổi recall.
9. HNSW tìm trên graph nhiều tầng.
10. numCandidates/efSearch cao → recall cao, latency cao.
11. MongoDB dùng $vectorSearch.
12. Cassandra dùng ORDER BY ... ANN OF.
13. Filter nên được xử lý cẩn thận.
14. Ở quy mô lớn, RAM là vấn đề lớn.
15. Quantization giảm bộ nhớ.
16. Sharding chia vector qua nhiều node.
17. RAG dùng vector search để lấy context cho LLM.
18. Đổi embedding model phải re-embed và re-index.
```

---

# CHẶNG 20 — PHƯƠNG PHÁP GHI NHỚ DÀNH CHO NGƯỜI HỌC CHẬM

## 20.1. Không học thuộc câu dài

Chỉ học keyword:

```text
Keyword → chữ
Vector → nghĩa
Embedding → tọa độ
Cosine → góc
Top-K → gần nhất
Brute-force → quét hết
ANN → gần đúng
HNSW → graph
Recall → tìm trúng bao nhiêu
Quantization → nén
Sharding → chia
RAG → tìm rồi mới hỏi LLM
```

## 20.2. Dùng phương pháp “giải thích cho đứa trẻ 10 tuổi”

Ví dụ giải thích HNSW:

> Muốn tìm một ngôi nhà, ta không đi từng con hẻm trong cả thành phố. Ta đi đường cao tốc đến đúng khu vực, xuống đường lớn, rồi mới vào ngõ nhỏ.

Nếu bạn nói được như vậy, bạn đã hiểu.

## 20.3. Ôn theo khoảng cách

Ôn lại một chủ đề vào:

```text
Sau 1 ngày
Sau 3 ngày
Sau 7 ngày
Sau 14 ngày
Sau 30 ngày
```

## 20.4. Mỗi phần phải có một output

Sau mỗi chặng, bắt buộc tạo một trong các output:

- Một đoạn giải thích 5 câu.
- Một sơ đồ.
- Một ví dụ.
- Một đoạn code.
- Năm flashcards.

Chỉ đọc mà không tạo output rất dễ quên.

---

# KẾT LUẬN

Bạn không cần hiểu ngay toàn bộ Vector Search.

Hãy nhớ đúng thứ tự:

```text
Tại sao cần tìm theo ý nghĩa?
→ Dữ liệu biến thành vector thế nào?
→ Đo độ giống ra sao?
→ Tìm Top-K bằng brute-force thế nào?
→ Vì sao brute-force không scale?
→ ANN và HNSW giải quyết ra sao?
→ MongoDB/Cassandra triển khai thế nào?
→ Scale, giám sát và vận hành ra sao?
```

Nếu học đúng chuỗi này, mỗi kiến thức mới đều có một “móc” để gắn vào kiến thức cũ.

Đó là cách học chậm nhưng chắc.
