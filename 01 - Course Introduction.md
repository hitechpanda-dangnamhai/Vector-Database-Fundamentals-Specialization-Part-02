# Vector Search với NoSQL Databases (MongoDB & Cassandra)
### Giáo trình từ Basic → Staff Engineer level

> ⚠️ **Lưu ý về nguồn gốc:** Bài giảng gốc bạn cung cấp chỉ là *video giới thiệu khoá học* (course welcome), chưa dạy nội dung kỹ thuật cụ thể. Vì vậy **~95% giáo trình này là "mở rộng ngoài bài gốc"** — được dựng lại từ nền tảng và bổ sung bằng kinh nghiệm thực chiến. Những chỗ đặc biệt quan trọng ngoài bài gốc sẽ được đánh dấu 🧩 **[Ngoài bài gốc]**.
>
> Thông tin về MongoDB Atlas Vector Search và Cassandra 5.0 trong tài liệu này đã được đối chiếu với tài liệu chính thức tính đến giữa 2026. Vì đây là lĩnh vực thay đổi nhanh, luôn kiểm tra lại docs chính thức trước khi lên production.

---

# Phần 0 — 🗺️ Bản đồ bài học (Overview)

Giáo trình này dạy bạn cách **lưu trữ, đánh index và truy vấn dữ liệu dưới dạng vector (embedding)** để làm **similarity search** — tìm những thứ *"giống nhau về ý nghĩa"* thay vì *"khớp từ khoá"* — trực tiếp bên trong hai NoSQL database phổ biến: **MongoDB** (document store) và **Apache Cassandra** (wide-column store). Vấn đề nền tảng nó giải quyết: 80–90% dữ liệu doanh nghiệp thu thập là **unstructured** (ảnh, text tự do, audio), và keyword search truyền thống bất lực trước loại dữ liệu này. Vector search là hạ tầng cốt lõi của recommendation systems, semantic search, image search, và **RAG** (Retrieval-Augmented Generation) cho LLM.

**Sau khi học xong, bạn sẽ làm được:**
- Giải thích được embedding, vector, similarity search là gì và **tại sao** cần chúng.
- Tính similarity bằng tay (cosine, dot product, Euclidean) và hiểu ý nghĩa hình học.
- Tạo vector index và chạy vector query thật trên **MongoDB Atlas** (`$vectorSearch`) và **Cassandra 5.0** (`ANN OF`).
- Hiểu cơ chế **HNSW / IVF / brute-force**, phân tích Big-O và trade-off nhanh–chính xác–bộ nhớ.
- Thiết kế một hệ thống vector search ở quy mô hàng tỷ vector, biết khi nào dùng MongoDB/Cassandra và khi nào **không nên**.
- Trả lời trôi chảy câu hỏi system design và các câu bẫy trong phỏng vấn big tech.

**Mạch kiến thức basic → staff:**
- 🟢 **Basic:** Vector là gì → embedding → similarity → tại sao keyword search fail → chạy tay cosine similarity.
- 🟡 **Intermediate:** Embedding sinh ra từ đâu → lưu vào MongoDB → tạo index → chạy `$vectorSearch` → lỗi thường gặp.
- 🔴 **Advanced:** ANN vs KNN → thuật toán HNSW/IVF → Big-O → distance metrics (toán) → tự implement greedy graph search → Cassandra internals (SAI, JVector).
- 🟣 **Staff:** Scale tỷ vector → sharding → quantization → cost/latency/monitoring → MongoDB vs Cassandra vs Pinecone/pgvector → system design.
- 🎯 **Interview cheatsheet.**

---

# Phần 1 — 🟢 BASIC (Nền tảng)

## 1.1. Vấn đề thực tế trước

Bạn có một web bán hàng. Khách chụp ảnh một **đôi giày sneaker trắng** và nói "tìm cho tôi cái gì giống thế này". Với **keyword search** truyền thống bạn bó tay, vì:
- Ảnh không có "từ khoá".
- Ngay cả với text: khách gõ *"laptop nhẹ chạy pin lâu"* nhưng sản phẩm của bạn ghi tiêu đề *"ultrabook 1.2kg, 18h battery"*. **Không có từ nào trùng nhau**, keyword search trả về rỗng — dù ý nghĩa giống hệt.

Đây chính là giới hạn cốt lõi: **keyword search khớp CHỮ, không khớp Ý NGHĨA (semantics).** Vector search sinh ra để khớp ý nghĩa.

## 1.2. Analogy đời thường

Hãy tưởng tượng một **tấm bản đồ khổng lồ**. Mỗi món đồ (một câu, một bức ảnh, một bài hát) được đặt lên một **toạ độ** trên bản đồ đó. Quy tắc đặt: **thứ nào giống nhau về ý nghĩa thì nằm gần nhau**. "Chó" và "cún" nằm sát nhau; "chó" và "ô tô" nằm xa tít.

Khi khách hỏi "tìm thứ giống cái này", ta chỉ việc: đặt câu hỏi của họ lên bản đồ → **tìm những điểm gần nhất xung quanh** → trả về. Đó chính là **similarity search** (còn gọi **nearest neighbor search**).

> **Thuật ngữ:**
> - **Vector / Embedding:** toạ độ của một món đồ trên "bản đồ ý nghĩa" đó — thực chất là một danh sách số, ví dụ `[0.12, -0.4, 0.9, ...]`. Bản đồ thật không có 2 chiều mà có hàng trăm–nghìn chiều (dimensions). *Embedding* là từ chỉ vector được sinh ra bởi một model ML.
> - **Dimension:** số phần tử trong vector. Ví dụ OpenAI `text-embedding-3-small` sinh vector **1536 chiều**.
> - **Similarity search / Nearest Neighbor (NN) search:** bài toán tìm các vector *gần nhất* với vector truy vấn.

## 1.3. Định nghĩa đơn giản

**Vector search** = biến mọi dữ liệu thành vector (embedding) rồi tìm các vector **gần nhất** với vector câu hỏi. "Gần" được đo bằng một **similarity metric** (thước đo độ giống).

Ba metric phổ biến nhất:
- **Cosine similarity:** đo **góc** giữa 2 vector. Giá trị từ -1 đến 1; càng gần 1 càng giống. Đây là mặc định trong hầu hết use case NLP.
- **Dot product:** tích vô hướng. Nếu vector đã được chuẩn hoá (normalize về độ dài 1) thì dot product = cosine.
- **Euclidean distance (L2):** khoảng cách đường chim bay. Càng **nhỏ** càng giống (ngược chiều với 2 cái trên).

## 1.4. Ví dụ chạy tay (làm thủ công từng bước)

Giả sử ta có một "bản đồ" **2 chiều** cực đơn giản. Chiều 1 = "mức độ liên quan đến động vật", chiều 2 = "mức độ liên quan đến phương tiện".

| Item | Vector |
|------|--------|
| "chó" (dog) | `[0.9, 0.1]` |
| "mèo" (cat) | `[0.8, 0.2]` |
| "xe tải" (truck) | `[0.1, 0.9]` |

Câu hỏi: **"cún con" (puppy)** → vector `[0.85, 0.15]`. Tìm item gần nhất.

Ta dùng **cosine similarity**:
$$\text{cos}(A, B) = \frac{A \cdot B}{\|A\| \cdot \|B\|}$$

**Bước 1 — với "chó" `[0.9, 0.1]`:**
- Dot product: `0.85*0.9 + 0.15*0.1 = 0.765 + 0.015 = 0.78`
- Độ dài query: `√(0.85² + 0.15²) = √(0.7225 + 0.0225) = √0.745 ≈ 0.863`
- Độ dài "chó": `√(0.9² + 0.1²) = √0.82 ≈ 0.906`
- Cosine: `0.78 / (0.863 * 0.906) ≈ 0.78 / 0.782 ≈ 0.997` ✅ **rất gần**

**Bước 2 — với "xe tải" `[0.1, 0.9]`:**
- Dot product: `0.85*0.1 + 0.15*0.9 = 0.085 + 0.135 = 0.22`
- Độ dài "xe tải": `√(0.1² + 0.9²) = √0.82 ≈ 0.906`
- Cosine: `0.22 / (0.863 * 0.906) ≈ 0.22 / 0.782 ≈ 0.281` ❌ **xa**

**Kết luận:** "cún con" giống "chó" (0.997) hơn hẳn "xe tải" (0.281). Máy tính vừa "hiểu nghĩa" mà **không cần một từ khoá nào trùng nhau**. Đó là toàn bộ phép màu — chỉ là số học.

## 1.5. Code "hello world"

```python
# pip install numpy
import numpy as np

def cosine_similarity(a, b):
    """Đo độ giống giữa 2 vector = cos của góc giữa chúng. Trả về [-1, 1]."""
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    # Tích vô hướng chia cho (độ dài a * độ dài b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# "Bản đồ ý nghĩa" 2 chiều
database = {
    "dog":   [0.9, 0.1],
    "cat":   [0.8, 0.2],
    "truck": [0.1, 0.9],
}
query = [0.85, 0.15]  # "puppy"

# Tính similarity với từng item và sắp xếp giảm dần
results = sorted(
    ((name, cosine_similarity(query, vec)) for name, vec in database.items()),
    key=lambda x: x[1],       # sort theo điểm similarity
    reverse=True              # cao nhất lên đầu
)

for name, score in results:
    print(f"{name:6s} -> {score:.3f}")

# Kết quả:
# dog    -> 0.997
# cat    -> 0.981
# truck  -> 0.281
```

Cái vòng `sorted(...)` duyệt qua **toàn bộ** database để tính similarity — gọi là **brute-force / exact search**. Với 3 item thì ổn; với 3 tỷ item thì "toang" (đó là lý do ta cần Phần 3).

## 1.6. ✅ Self-check Basic
1. Tại sao keyword search trả rỗng cho *"laptop nhẹ"* khi sản phẩm ghi *"ultrabook 1.2kg"*, còn vector search thì không?
2. Cosine similarity bằng 1 nghĩa là gì? Bằng 0? Bằng -1?
3. Trong ví dụ chạy tay, tại sao "cún con" gần "chó" hơn "xe tải" dù không có từ nào trùng nhau?

---

# Phần 2 — 🟡 INTERMEDIATE (Vận dụng)

## 2.1. Embedding thực sự đến từ đâu?

Ở Phần 1 ta *bịa* ra vector 2 chiều. Trong thực tế, vector được sinh bởi một **embedding model** — một mạng neural đã học từ hàng tỷ ví dụ để đặt "thứ giống nhau gần nhau". Bạn đưa text/ảnh vào, nó trả về vector.

```python
# pip install openai
from openai import OpenAI
client = OpenAI()  # cần OPENAI_API_KEY

def embed(text: str) -> list[float]:
    resp = client.embeddings.create(
        model="text-embedding-3-small",  # trả vector 1536 chiều
        input=text
    )
    return resp.data[0].embedding

v = embed("a lightweight laptop with long battery life")
print(len(v))   # 1536
print(v[:5])    # [0.013, -0.021, 0.005, ...]
```

> 🧩 **[Ngoài bài gốc — nguyên tắc bất di bất dịch #1]**
> **Query và data PHẢI được embed bằng CÙNG một model.** Vector từ model A và model B nằm trên hai "bản đồ" khác nhau, so sánh chúng là vô nghĩa. Đây là lỗi #1 khiến hệ thống RAG trả kết quả rác mà không ai hiểu tại sao.

## 2.2. Cách nó thực sự hoạt động bên trong (pipeline)

```
[Data thô] --embedding model--> [vector] --lưu--> [DB + vector index]
                                                          |
[Query thô] --CÙNG model------> [query vector] ----> [DB tìm nearest neighbors] --> top-k kết quả
```

Ba việc DB phải làm: **(1) lưu** vector cùng document, **(2) build index** trên cột vector để tìm nhanh, **(3) query** trả về top-k gần nhất.

## 2.3. MongoDB Atlas Vector Search — ví dụ thực tế

MongoDB làm vector search qua **aggregation stage `$vectorSearch`**. Nó chạy ANN (nhanh) hoặc ENN (chính xác) và cho phép pre-filter bằng MongoDB Query Language.

**Bước 1 — Lưu document kèm field `embedding`:**

```python
# pip install pymongo openai
from pymongo import MongoClient
from openai import OpenAI

client = OpenAI()
mongo = MongoClient("mongodb+srv://<user>:<pass>@<cluster>/")
col = mongo["shop"]["products"]

def embed(text): 
    return client.embeddings.create(
        model="text-embedding-3-small", input=text
    ).data[0].embedding

products = [
    {"name": "UltraBook X1", "desc": "1.2kg laptop, 18h battery", "category": "laptop", "price": 1500},
    {"name": "GamerBeast",   "desc": "heavy 3kg gaming laptop",   "category": "laptop", "price": 2000},
    {"name": "NoiseCancel Pro", "desc": "wireless headphones",    "category": "audio",  "price": 300},
]
for p in products:
    p["embedding"] = embed(p["desc"])   # nhúng vector vào chính document
col.insert_many(products)
```

**Bước 2 — Tạo vector search index** (chạy 1 lần, qua Atlas UI / CLI / driver). Định nghĩa index dạng JSON:

```json
{
  "fields": [
    {
      "type": "vector",
      "path": "embedding",
      "numDimensions": 1536,        // PHẢI khớp model embedding
      "similarity": "cosine"        // cosine | euclidean | dotProduct
    },
    { "type": "filter", "path": "category" },   // field để pre-filter
    { "type": "filter", "path": "price" }
  ]
}
```

**Bước 3 — Query bằng `$vectorSearch`:**

```python
q_vec = embed("a light laptop with great battery")

pipeline = [
    {
        "$vectorSearch": {
            "index": "vector_index",
            "path": "embedding",
            "queryVector": q_vec,
            "numCandidates": 100,   # số ứng viên HNSW duyệt (xem 2.5)
            "limit": 3,             # số kết quả trả về
            "filter": {"category": {"$eq": "laptop"}}  # pre-filter
        }
    },
    {
        "$project": {
            "name": 1, "desc": 1, "_id": 0,
            "score": {"$meta": "vectorSearchScore"}  # lấy điểm similarity
        }
    }
]
for doc in col.aggregate(pipeline):
    print(doc)
# {'name': 'UltraBook X1', 'desc': '1.2kg laptop, 18h battery', 'score': 0.94}
# ...
```

Điểm hay của MongoDB: vector nằm **cùng chỗ** với dữ liệu vận hành (`price`, `category`...), nên bạn filter + semantic search trong **một query duy nhất**, không cần đồng bộ dữ liệu sang một vector DB riêng.

## 2.4. Cassandra 5.0 — ví dụ thực tế (CQL)

Cassandra 5.0 (phát hành 2024) thêm **kiểu dữ liệu `VECTOR`** và **ANN search** thông qua **SAI** (Storage-Attached Index). Cú pháp rất "SQL-like":

```sql
-- 1. Tạo bảng với cột vector kiểu VECTOR<FLOAT, dimension>
CREATE TABLE shop.products (
    id        uuid PRIMARY KEY,
    name      text,
    category  text,
    embedding VECTOR<FLOAT, 1536>   -- dimension cố định = model embedding
);

-- 2. Tạo index ANN bằng SAI (nên tạo index TRƯỚC khi load data)
CREATE INDEX ann_idx ON shop.products(embedding) USING 'sai'
  WITH OPTIONS = { 'similarity_function': 'cosine' };  -- cosine | dot_product | euclidean

-- 3. Insert (thực tế bạn sinh embedding ở app rồi truyền vào)
INSERT INTO shop.products (id, name, category, embedding)
VALUES (now(), 'UltraBook X1', 'laptop', [0.013, -0.021, 0.005, /* ...1536 số... */]);

-- 4. Vector search: ORDER BY ... ANN OF <query_vector> LIMIT k
SELECT name, category
FROM shop.products
ORDER BY embedding ANN OF [0.011, -0.019, 0.006, /* ...1536 số... */]
LIMIT 3;

-- 5. Lấy kèm điểm similarity
SELECT name, similarity_cosine(embedding, [/* query vec */]) AS score
FROM shop.products
ORDER BY embedding ANN OF [/* query vec */]
LIMIT 3;
```

Từ khoá đặc trưng cần nhớ của Cassandra: **`ORDER BY <col> ANN OF <vector> LIMIT k`** và các hàm `similarity_cosine / similarity_dot_product / similarity_euclidean`.

## 2.5. Tham số quan trọng: `numCandidates` (MongoDB)

Đây là "núm vặn" quan trọng nhất khi query. Thuật toán ANN không duyệt hết DB — nó chỉ khám phá một số **ứng viên (candidates)**. `numCandidates` = số ứng viên đó.
- **Cao** → duyệt nhiều node hơn → **recall cao hơn** (ít bỏ sót) nhưng **chậm hơn**.
- **Thấp** → nhanh nhưng dễ bỏ sót kết quả đúng.
- **Rule of thumb:** đặt `numCandidates ≈ 10–20 × limit`. Có pre-filter chặt thì đặt cao hơn.

## 2.6. ⚠️ Ba lỗi thường gặp (và cách tránh)

1. **Dimension mismatch.** Model sinh 1536 chiều nhưng index khai báo 768 → lỗi hoặc kết quả rác. → Luôn để `numDimensions` khớp chính xác model.
2. **Dùng dot product mà quên normalize.** Nếu chọn `dotProduct` nhưng vector chưa được chuẩn hoá về độ dài 1, kết quả **im lặng sai** (vector dài "thắng" oan). → Dùng `cosine` cho an toàn, hoặc normalize trước khi lưu.
3. **`numCandidates` = `limit`.** Nhiều người đặt `numCandidates = limit`, recall rớt thảm mà không hay. → Giữ `numCandidates ≥ 10× limit`.

> 🧩 **[Ngoài bài gốc]** Lỗi thứ 4 hay gặp ở Cassandra: vector search hoạt động **tối ưu trên cột vector không bị overwrite/delete**. Cột vector thay đổi liên tục làm index ANN xuống cấp. Nếu vector cần cập nhật thường xuyên, cân nhắc thiết kế lại data model (ghi bản ghi mới thay vì update).

## 2.7. ✅ Self-check Intermediate
1. Vì sao query vector và data vector phải cùng một embedding model?
2. Trong `$vectorSearch`, `numCandidates` khác `limit` ở điểm nào? Đặt `numCandidates` quá thấp thì hậu quả gì?
3. Viết câu CQL Cassandra tìm 5 sản phẩm gần nhất với một query vector.

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu)

## 3.1. Vấn đề gốc: brute-force không scale

Brute-force (exact KNN) tính similarity với **mọi** vector → độ phức tạp **O(N·d)** cho mỗi query (N = số vector, d = số chiều). Với N = 1 tỷ, d = 1536, mỗi query cần ~1.5 nghìn tỷ phép nhân → **không thể** phục vụ real-time.

→ Ta chấp nhận đánh đổi: dùng **ANN (Approximate Nearest Neighbor)** — trả về *gần đúng* top-k, nhanh hơn hàng nghìn lần. Khái niệm then chốt là **recall**: tỷ lệ % kết quả đúng mà ANN tìm được so với KNN thật. Đời thực chấp nhận recall 95–99%.

> 🧩 **[Ngoài bài gốc — hiểu lầm phổ biến]** Nhiều người tưởng ANN "kém chính xác" nên tránh. Sự thật: ở quy mô lớn, **exact search là bất khả thi**, và ANN với recall 98% + nhanh gấp 1000× gần như luôn là lựa chọn đúng. "Chính xác 100% nhưng timeout" thua "98% nhưng 20ms".

## 3.2. Ba họ thuật toán ANN

### (a) Brute-force / Flat
Không index, quét hết. Exact, nhưng O(N·d). Chỉ dùng khi N nhỏ (≤ 10k) hoặc sau khi pre-filter đã cắt xuống tập nhỏ. MongoDB gọi đây là **ENN** (exact) và **Flat index**.

### (b) IVF (Inverted File Index)
Chia không gian thành các **cluster** (dùng k-means), mỗi vector thuộc 1 cluster. Query chỉ so sánh với vector trong vài cluster gần nhất (`nprobe` cluster) thay vì toàn bộ.
- Build: O(N) (chạy k-means).
- Query: ~O((N/số_cluster)·nprobe·d) — nhanh hơn brute-force nhiều.
- Trade-off: nếu vector đúng nằm ở cluster không được duyệt → miss (recall giảm). Tăng `nprobe` → recall tăng, chậm hơn.

### (c) HNSW (Hierarchical Navigable Small World) — quan trọng nhất
Đây là thuật toán **mặc định của MongoDB Atlas** và nền tảng ANN của Cassandra 5.0. Ý tưởng:
- Xây một **graph nhiều tầng** (giống *skip list* cho không gian nhiều chiều). Tầng trên cùng thưa (ít node, "đường cao tốc"), tầng dưới dày đặc (mọi node).
- Query bắt đầu từ tầng cao, **tham lam (greedy)** đi tới node gần query nhất, rồi tụt xuống tầng thấp hơn để tinh chỉnh — như đi từ đường cao tốc → quốc lộ → ngõ nhỏ.
- **Query time ~ O(log N)** — đây là lý do HNSW thống trị.

**Hai tham số build-time của HNSW:**
- **`m`**: số kết nối (edge) mỗi node giữ. Cao → recall tốt hơn, tốn RAM và build lâu hơn. Recall cải thiện mạnh tới ~32, sau đó bão hoà. Default thường 16.
- **`efConstruction`**: kích thước danh sách ứng viên lúc build graph. Cao → graph chất lượng hơn, recall tốt hơn, build lâu hơn. Default ~100; production hay dùng 200.
- **Query-time:** `efSearch` (MongoDB gọi là `numCandidates`) — độ rộng khám phá lúc query.

## 3.3. Bảng so sánh thuật toán ANN

| Tiêu chí | Brute-force (Flat/ENN) | IVF | HNSW |
|---|---|---|---|
| Query time | O(N·d) | ~O(N/clusters · nprobe · d) | **~O(log N)** |
| Build time | O(1) (không build) | O(N) k-means | O(N·log N) |
| Recall | 100% (exact) | Trung bình–cao (tuỳ nprobe) | **Rất cao** |
| RAM | Thấp | Trung bình | **Cao** (giữ graph) |
| Cập nhật (insert) | Tức thì | Phải re-cluster định kỳ | Insert được ngay, nhưng graph có thể xuống cấp |
| Khi nào dùng | N nhỏ, hoặc sau filter chặt | RAM hạn chế, N rất lớn | Mặc định cho đa số case cần low-latency |

## 3.4. Toán của các distance metric

Cho 2 vector A, B trong không gian d chiều:

- **Cosine similarity** (đo góc, bỏ qua độ dài):
$$\cos(A,B) = \frac{\sum_i A_i B_i}{\sqrt{\sum_i A_i^2}\sqrt{\sum_i B_i^2}} \in [-1, 1]$$
- **Dot product** (nếu vector đã normalize thì = cosine):
$$A \cdot B = \sum_i A_i B_i$$
- **Euclidean (L2) distance** (đo khoảng cách thẳng, càng nhỏ càng giống):
$$\|A-B\|_2 = \sqrt{\sum_i (A_i - B_i)^2}$$

Chọn metric nào? Text embeddings (OpenAI, Cohere...) thường được huấn luyện cho **cosine/dot product**. Dùng sai metric so với lúc train model → recall tụt. Đây là chi tiết dễ sai, nói thẳng là **khó** vì nó không báo lỗi, chỉ âm thầm trả kết quả tệ hơn.

## 3.5. Code nâng cao — tự implement greedy graph search (lõi của HNSW)

Để "thấy" tại sao HNSW nhanh, ta implement phiên bản đơn tầng: xây một **k-NN graph** rồi **greedy traversal** thay vì quét hết.

```python
# pip install numpy
import numpy as np
from collections import defaultdict

def cosine(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

class MiniGraphANN:
    """Minh hoạ lõi HNSW: build kNN graph + greedy search.
    Đây là bản GIẢN LƯỢC (1 tầng, không hierarchy) chỉ để hiểu cơ chế."""

    def __init__(self, M=8):
        self.M = M                      # số hàng xóm mỗi node giữ
        self.vectors = []               # kho vector
        self.graph = defaultdict(list)  # node_id -> [neighbor_ids]

    def build(self, vectors):
        self.vectors = [np.array(v, dtype=float) for v in vectors]
        n = len(self.vectors)
        # Với mỗi node, nối tới M node giống nó nhất (brute-force lúc build)
        for i in range(n):
            sims = [(j, cosine(self.vectors[i], self.vectors[j]))
                    for j in range(n) if j != i]
            sims.sort(key=lambda x: x[1], reverse=True)
            self.graph[i] = [j for j, _ in sims[:self.M]]

    def search(self, query, k=3, ef=10):
        """Greedy: xuất phát từ 1 node, luôn nhảy sang hàng xóm tốt hơn.
        KHÔNG quét toàn bộ N node -> đó là nguồn gốc tốc độ của HNSW."""
        query = np.array(query, dtype=float)
        entry = 0                                   # điểm vào (thực tế: tầng trên cùng)
        visited = set()
        candidates = [(cosine(query, self.vectors[entry]), entry)]
        best = []

        while candidates:
            candidates.sort(reverse=True)           # ưu tiên node gần query nhất
            sim, node = candidates.pop(0)
            if node in visited:
                continue
            visited.add(node)
            best.append((sim, node))
            # chỉ mở rộng qua các HÀNG XÓM trong graph, không phải toàn bộ DB
            for nb in self.graph[node]:
                if nb not in visited:
                    candidates.append((cosine(query, self.vectors[nb]), nb))
            if len(visited) >= ef:                  # ef = ngân sách khám phá
                break

        best.sort(reverse=True)
        return best[:k]

# Demo
np.random.seed(0)
data = [np.random.rand(8) for _ in range(1000)]   # 1000 vector 8 chiều
index = MiniGraphANN(M=8)
index.build(data)

query = np.random.rand(8)
approx = index.search(query, k=3, ef=30)   # ANN: chỉ thăm ~30/1000 node
print("ANN top-3:", [(round(s, 3), i) for s, i in approx])

# So với exact để đo recall
exact = sorted(((cosine(query, v), i) for i, v in enumerate(data)),
               reverse=True)[:3]
print("Exact top-3:", [(round(s, 3), i) for s, i in exact])
```

Điểm mấu chốt trong `search()`: ta **chỉ mở rộng qua hàng xóm trong graph** (`self.graph[node]`), thăm khoảng `ef` node thay vì cả 1000 — đó chính là lý do HNSW đạt ~O(log N). Tăng `ef` → recall lên, chậm hơn (đúng như `numCandidates` của MongoDB).

## 3.6. Cassandra internals 🧩 [Ngoài bài gốc]

- **SAI (Storage-Attached Index):** index gắn theo từng **SSTable**, được duy trì tự động khi flush/compaction — không cần rebuild toàn cluster như secondary index cũ. Vector index dùng lại chính hạ tầng SAI này.
- **Thuật toán ANN:** Apache Cassandra 5.0 dùng ANN dựa trên **HNSW** tích hợp trong SAI. DataStax (Astra/DSE) dùng **JVector** — lấy cảm hứng từ **DiskANN**, tối ưu cho việc để index trên **disk** thay vì bắt buộc nằm hết trong RAM (quan trọng khi vector quá lớn).
- **Cách SAI chạy ANN query:** load một *superset* ứng viên thoả predicate → sắp theo similarity → trả top-`LIMIT`.

## 3.7. ⚠️ Edge case cần xử lý
- **Filter + ANN ("post-filter vs pre-filter"):** nếu filter *sau khi* ANN đã chọn top-k, bạn có thể còn 0 kết quả (tất cả bị filter loại). MongoDB pre-filter (filter *trong* index) giải quyết việc này — nhưng khi filter cực chặt (ví dụ multitenant, mỗi user vài nghìn vector), HNSW xuống cấp → dùng **Flat index** (exhaustive trên tập nhỏ) lại tốt hơn.
- **Vector rỗng / null / sai chiều:** phải validate trước khi insert; một vector sai chiều làm hỏng cả query.
- **Cold start:** DB mới, ít vector → ANN đôi khi tệ hơn cả brute-force; nên fallback ENN khi N nhỏ.
- **Duplicate / near-duplicate vectors:** top-k có thể toàn bản trùng; cần dedup ở tầng ứng dụng.

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống & lãnh đạo kỹ thuật)

## 4.1. Thiết kế ở quy mô lớn: hàng tỷ vector

Bài toán: **1 tỷ vector, mỗi vector 1536 chiều (float32)**. Con số bạn phải nhẩm được ngay trong phỏng vấn:

- Kích thước 1 vector: `1536 × 4 bytes = 6.1 KB`.
- 1 tỷ vector (raw): `6.1 KB × 10⁹ ≈ 6.1 TB` — chỉ riêng vector, **chưa tính graph HNSW** (thêm ~`m × N` edge pointers, có thể +50–100% RAM).

→ **Bottleneck số 1 là RAM/bộ nhớ**, không phải CPU. HNSW muốn nhanh thì graph phải nằm trong RAM. 6+ TB RAM là cực đắt.

**Ba đòn bẩy để scale:**

1. **Quantization (nén vector)** 🧩 — MongoDB hỗ trợ:
   - **Scalar quantization (int8):** giảm RAM ~**75%**, recall gần như giữ nguyên.
   - **Binary quantization (int1):** giảm RAM tới ~**97%**, có rescoring tự động để bù độ chính xác. 6 TB → ~180 GB. Đây là kỹ thuật *phải biết* ở tầm staff.
2. **Sharding (scale ngang):** chia N vector qua nhiều node/shard, mỗi shard giữ một phần. Query fan-out tới tất cả shard → gộp top-k. Cassandra vốn được sinh ra để làm việc này (distributed by design); MongoDB shard theo shard key + Search Nodes.
3. **Search Nodes / tách compute (MongoDB, GA):** đưa workload vector search sang node riêng, cách ly khỏi workload OLTP → giảm latency tới ~60% và scale độc lập.

## 4.2. Trade-off ở tầm kiến trúc: khi nào NÊN / KHÔNG NÊN

**NÊN dùng vector search trong NoSQL DB (MongoDB/Cassandra) khi:**
- Bạn **đã** dùng MongoDB/Cassandra cho dữ liệu vận hành → thêm vector search tránh phải vận hành thêm một hệ thống, tránh đồng bộ 2 nguồn dữ liệu (một trong những nguyên nhân data drift kinh điển).
- Cần **filter metadata + semantic search** trong một query (giá, category, tenant).

**KHÔNG NÊN (nên cân nhắc vector DB chuyên dụng) khi:**
- Quy mô cực lớn (chục tỷ vector) + yêu cầu recall/latency khắt khe → Pinecone, Milvus, Weaviate, Qdrant tối ưu sâu hơn.
- Bạn chỉ cần vector search thuần, không có dữ liệu quan hệ đi kèm → dùng DB "béo" cho việc nhỏ là lãng phí.
- Đội đã dùng PostgreSQL → **pgvector** thường là lựa chọn đơn giản, rẻ, đủ tốt cho N vừa phải.

| Lựa chọn | Điểm mạnh | Điểm yếu | Dùng khi |
|---|---|---|---|
| **MongoDB Atlas** | Vector + operational data cùng chỗ, hybrid search, quantization, reranking | Chi phí Atlas, RAM cho HNSW | Đã dùng MongoDB, cần filter + semantic |
| **Cassandra 5.0** | Scale ngang khủng, high availability, distributed sẵn | ANN mới hơn, cột vector không hợp update nhiều | Dữ liệu cực lớn, write-heavy, cần HA |
| **pgvector (Postgres)** | Đơn giản, rẻ, SQL quen thuộc | Không tối ưu cho N cực lớn | Team Postgres, N vừa |
| **Pinecone/Milvus/Qdrant** | Tối ưu sâu cho ANN, scale tốt nhất | Thêm hệ thống phải vận hành + đồng bộ | Vector-first, quy mô rất lớn |

## 4.3. Chi phí, latency, reliability, monitoring

- **Cost:** chi phối bởi **RAM** (giữ index) và **compute** cho embedding. Mẹo staff: quantization + cache query embedding + batch embedding để cắt chi phí OpenAI/Voyage.
- **Latency budget:** một RAG pipeline thường: embed query (~30–80ms) + vector search (~10–50ms) + LLM (~vài trăm ms → giây). Vector search hiếm khi là nút thắt lớn nhất, nhưng **tail latency (p99)** mới là thứ giết trải nghiệm.
- **Reliability / failure modes:** embedding model đổi version → **toàn bộ index cũ thành rác** (vector cũ ở "bản đồ" khác). → Versioning embedding, re-embed có kế hoạch. Index build fail giữa chừng → cần fallback ENN/keyword search.
- **Monitoring bắt buộc theo dõi:** **recall** (đo offline định kỳ với ground-truth), p50/p95/p99 latency, RAM index, tỉ lệ query trả 0 kết quả, drift của distribution embedding.

## 4.4. Ảnh hưởng tổ chức

- **Giải thích cho non-technical stakeholder:** *"Thay vì tìm theo đúng từ khách gõ, hệ thống hiểu **ý** họ muốn — như một nhân viên hiểu 'tôi cần cái gì đó nhẹ, pin trâu' và chỉ đúng chiếc laptop, dù khách không nói tên sản phẩm."* Đừng nói "cosine similarity trên embedding 1536 chiều".
- **Ảnh hưởng roadmap/team:** vector search kéo theo (1) chi phí embedding model, (2) pipeline re-embed khi đổi model, (3) kỹ năng mới cho team (đánh giá recall, tuning HNSW). Là staff, bạn phải nêu các "chi phí ẩn" này *trước khi* team cam kết deadline.
- **Build vs buy:** quyết định dùng DB sẵn có vs vector DB mới là quyết định kiến trúc + ngân sách + headcount vận hành — đúng loại quyết định phân biệt staff với senior.

## 4.5. 📐 Câu hỏi system design mẫu + hướng trả lời staff

> **"Thiết kế một hệ thống image similarity search cho 500 triệu sản phẩm, p99 < 100ms."**

**Hướng trả lời của staff engineer (khung 5 bước):**
1. **Clarify requirements:** QPS bao nhiêu? Recall chấp nhận được (95%? 99%)? Ảnh update thường xuyên không? Có cần filter (giá, kho) không? → định hình bài toán trước khi vẽ box.
2. **Pipeline:** ảnh → **image embedding model** (CLIP/ResNet) → vector 512–1024 chiều → lưu + index. Query ảnh đi **cùng model**.
3. **Storage & index:** 500M × ~2–4KB ≈ 1–2 TB. → **quantization (int8)** để nhét vào RAM khả thi. **HNSW** cho ~O(log N). Nếu có filter (category) → pre-filter trong index.
4. **Scale:** **shard** theo range/hash, query fan-out + merge top-k. Search nodes tách khỏi OLTP. Cache embedding của query phổ biến.
5. **Trade-off & failure:** chọn recall 97% để đạt p99; fallback keyword/category khi vector service down; versioning embedding cho re-index dần; monitor recall offline. Nêu rõ: *"tôi đánh đổi 3% recall lấy p99 100ms, vì UX của gợi ý sản phẩm chịu được điều đó."*

Điểm ăn tiền: **luôn nói ra con số** (RAM, latency, recall) và **luôn nêu trade-off có chủ đích**, không chỉ liệt kê công nghệ.

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN (Interview Cheatsheet)

## 5.1. Keywords bắt buộc nhớ

| Keyword | Định nghĩa 1 dòng |
|---|---|
| **Embedding / Vector** | Biểu diễn số nhiều chiều của dữ liệu; thứ giống nhau → vector gần nhau. |
| **Dimension** | Số phần tử trong vector (vd 1536 cho OpenAI). |
| **Similarity search / NN search** | Tìm các vector gần nhất với query vector. |
| **KNN (Exact NN)** | Tìm chính xác k gần nhất; chậm, O(N·d). |
| **ANN (Approximate NN)** | Tìm gần đúng; nhanh, đánh đổi recall lấy speed. |
| **Recall** | % kết quả đúng mà ANN tìm được so với exact. |
| **HNSW** | Graph nhiều tầng, greedy search, ~O(log N); mặc định MongoDB/Cassandra. |
| **IVF** | Chia cluster (k-means), chỉ dò vài cluster (nprobe). |
| **Cosine / Dot product / Euclidean** | Ba metric đo độ giống; cosine đo góc, phổ biến nhất. |
| **numCandidates / efSearch** | Số ứng viên duyệt lúc query; cao → recall cao, chậm hơn. |
| **m / efConstruction** | Tham số build HNSW (số edge / độ rộng candidate list). |
| **Quantization** | Nén vector (scalar int8 ~ -75% RAM, binary int1 ~ -97%). |
| **`$vectorSearch`** | Aggregation stage của MongoDB để chạy ANN/ENN. |
| **SAI** | Storage-Attached Index của Cassandra; nền tảng cho vector index. |
| **`ANN OF`** | Cú pháp CQL Cassandra: `ORDER BY col ANN OF [vec] LIMIT k`. |
| **RAG** | Retrieval-Augmented Generation — vector search cấp context cho LLM. |
| **Pre-filter vs post-filter** | Lọc metadata trong index (pre) hay sau khi ANN (post). |

## 5.2. Core concepts (nếu chỉ nhớ mấy điều này)
1. Vector search khớp **ý nghĩa**, không khớp từ khoá — thay keyword bằng "gần nhau trên bản đồ ngữ nghĩa".
2. Query và data **phải cùng embedding model**; đổi model = index cũ thành rác.
3. Brute-force exact là O(N·d) → **không scale**; đời thực dùng **ANN**, đánh đổi ~2–5% recall lấy tốc độ gấp nghìn lần.
4. **HNSW** = graph nhiều tầng + greedy traversal → ~O(log N); là mặc định của cả MongoDB và Cassandra 5.0.
5. Núm vặn recall–speed: `numCandidates`/`efSearch` cao → recall cao, chậm hơn. Rule: `numCandidates ≈ 10–20 × limit`.
6. Ở quy mô lớn, **bottleneck là RAM**, không phải CPU → **quantization** là kỹ thuật cứu cánh.
7. MongoDB mạnh vì vector **nằm cùng operational data** → hybrid (filter + semantic) trong 1 query.
8. Cassandra mạnh vì **distributed/HA sẵn**, nhưng cột vector **không hợp update/delete nhiều**.
9. Chọn metric đúng theo model (thường **cosine**); dùng dot product mà không normalize = âm thầm sai.
10. Biết **khi nào KHÔNG dùng**: vector-first quy mô cực lớn → vector DB chuyên dụng; team Postgres → pgvector.

## 5.3. Mental models / analogy gây ấn tượng
- **"Bản đồ ý nghĩa":** mọi thứ là một toạ độ; giống nhau thì gần nhau; search = tìm hàng xóm.
- **HNSW như đi từ cao tốc → quốc lộ → ngõ nhỏ:** tầng thưa để nhảy nhanh, tầng dày để tinh chỉnh → không cần đi hết mọi con đường.
- **ANN như hỏi đường thay vì đo GPS mọi ngôi nhà:** chấp nhận "gần đúng" để nhanh khủng khiếp.
- **Quantization như nén ảnh JPEG:** mất chút chi tiết, tiết kiệm dung lượng khổng lồ.

## 5.4. Code cần thuộc lòng

**(a) Cosine similarity — hay bị bảo viết tay:**
```python
import numpy as np
def cosine(a, b):
    a, b = np.array(a), np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
```

**(b) Brute-force top-k (exact KNN) — nền của mọi thứ:**
```python
def topk(query, vectors, k=3):
    sims = sorted(((cosine(query, v), i) for i, v in enumerate(vectors)),
                  reverse=True)
    return sims[:k]   # [(score, index), ...]
```

**(c) MongoDB `$vectorSearch` — hay bị bảo "viết query đi":**
```python
pipeline = [
  {"$vectorSearch": {
     "index": "vector_index", "path": "embedding",
     "queryVector": q_vec, "numCandidates": 100, "limit": 5,
     "filter": {"category": {"$eq": "laptop"}}}},
  {"$project": {"name": 1, "score": {"$meta": "vectorSearchScore"}}}
]
```

**(d) Cassandra CQL — cú pháp `ANN OF`:**
```sql
SELECT name FROM shop.products
ORDER BY embedding ANN OF [/* query vector */]
LIMIT 5;
```

## 5.5. Câu hỏi phỏng vấn thường gặp + gợi ý trả lời

1. **"Vector search khác keyword search chỗ nào?"**
   → Keyword khớp chữ (lexical), vector khớp nghĩa (semantic). Vector tìm được "ultrabook 1.2kg" cho query "laptop nhẹ" dù không trùng từ nào.

2. **"ANN vs KNN, chọn cái nào?"** *(câu trade-off)*
   → KNN exact nhưng O(N·d) không scale. ANN gần đúng nhưng ~O(log N). Ở quy mô thật gần như luôn chọn ANN với recall 95–99%. Nói rõ: "exact 100% mà timeout thua approximate 98% mà 20ms".

3. **"HNSW hoạt động thế nào?"**
   → Graph nhiều tầng như skip list; greedy đi từ tầng thưa (cao tốc) xuống tầng dày (ngõ nhỏ); query ~O(log N). Tham số: `m`, `efConstruction` (build), `efSearch/numCandidates` (query).

4. **"Scale 1 tỷ vector 1536 chiều thì lo gì nhất?"** *(câu bẫy — họ muốn nghe con số)*
   → RAM. 1 vector = 6.1KB → 1 tỷ ≈ 6.1TB raw + graph overhead. Bottleneck là bộ nhớ. Giải: **quantization** (int8 -75%, binary -97%), sharding, search nodes.

5. **"Tại sao query của tôi trả kết quả rác dù index đúng?"** *(câu bẫy)*
   → Nghi ngờ theo thứ tự: (1) query và data khác embedding model? (2) dimension mismatch? (3) dùng dot product mà chưa normalize? (4) sai metric so với lúc train model? (5) `numCandidates` quá thấp → recall rớt.

6. **"Khi nào KHÔNG dùng vector search trong MongoDB/Cassandra?"** *(câu phân biệt staff)*
   → Khi vector-first + quy mô cực lớn + latency khắt khe → vector DB chuyên dụng (Pinecone/Milvus). Khi team đã ở Postgres và N vừa → pgvector. Đừng thêm hệ thống nếu không cần.

7. **"Filter + vector search kết hợp thế nào?"**
   → Pre-filter (lọc trong index, MongoDB làm được) an toàn hơn post-filter (dễ trả 0 kết quả). Nhưng filter cực chặt (multitenant) làm HNSW xuống cấp → dùng Flat/ENN trên tập nhỏ.

## 5.6. One-liner đắt giá (chốt để thể hiện độ sâu)
- *"Vector search không tìm cái khách gõ, nó tìm cái khách **ý**."*
- *"Ở quy mô tỷ vector, kẻ thù là **RAM**, không phải CPU — nên quantization là bạn thân."*
- *"Exact 100% mà timeout thua approximate 98% mà 20ms — recall là thứ để tune, không phải thờ."*
- *"Query và data khác model là lỗi im lặng chết người: không crash, chỉ trả rác."*
- *"Chọn MongoDB/Cassandra cho vector khi bạn muốn vector **cạnh** dữ liệu vận hành; chọn vector DB chuyên dụng khi vector **là** dữ liệu."*
- *"HNSW nhanh vì nó không đi hết mọi con đường — nó đi cao tốc trước."*

---

### 📌 Ghi chú cập nhật (giữa 2026)
- MongoDB Atlas: `$vectorSearch` GA; hỗ trợ scalar/binary **quantization**, **Search Nodes** (GA), **Flat index** (public preview, cho multitenant filter chặt), reranking native qua Voyage AI. Hỗ trợ tối đa ~8192 dims.
- Cassandra **5.0**: kiểu `VECTOR<FLOAT, N>` + ANN qua **SAI** (CEP-7 + CEP-30, HNSW-based). DataStax dùng **JVector** (DiskANN-inspired, để index trên disk). Lưu ý: cột vector hoạt động tối ưu khi **không** overwrite/delete nhiều.
- Luôn kiểm tra docs chính thức (MongoDB Atlas Vector Search docs, Apache Cassandra docs) trước khi lên production vì API/best practice thay đổi liên tục.
