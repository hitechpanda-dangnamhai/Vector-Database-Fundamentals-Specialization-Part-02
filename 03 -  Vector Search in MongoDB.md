# Vector Search trong MongoDB Atlas — Triển khai 5 bước
### Giáo trình từ Basic → Staff Engineer level (kèm lab chạy được)

> **Nguồn:** Bài giảng *"Vector Search in MongoDB"* — dạy quy trình 5 bước: (1) prepare data model → (2) generate embeddings → (3) create vector search index → (4) vector search query → (5) filtering. Chỗ đào sâu ngoài bài gốc đánh dấu 🧩 **[Ngoài bài gốc]**.
> Bài này nối tiếp 2 bài trước (Vector Search tổng quan + MongoDB fundamentals). Nếu bạn chưa nắm **aggregation pipeline** và **embedding/cosine similarity**, quay lại 2 bài đó trước. Thông tin đối chiếu MongoDB Atlas Vector Search (giữa 2026).
>
> ⚠️ **Đính chính bài gốc:** Video nhắc *"GPT-3"* làm embedding model — đây là thông tin cũ. GPT-3 là model **sinh text**, không phải model embedding hiện đại. Model embedding OpenAI đúng hiện nay là **`text-embedding-3-small` / `text-embedding-3-large`**. Giáo trình dùng thông tin cập nhật.

---

# Phần 0 — 🗺️ Bản đồ bài học (Overview)

Bài này dạy bạn **cách biến MongoDB Atlas thành một vector database** để làm similarity search: tìm sản phẩm/ảnh/text *"giống về ý nghĩa"* ngay cả khi người dùng **không diễn tả được bằng từ khoá** — như một "trợ lý mua sắm hiểu ý bạn". Cốt lõi là biến dữ liệu thành **vector embedding** (biểu diễn toán học trong không gian nhiều chiều, mỗi chiều là một đặc trưng), lưu cạnh document, đánh index, rồi truy vấn bằng **`$vectorSearch`** với thuật toán **ANN** và metric **cosine similarity**, có thể **pre-filter** để tăng hiệu quả.

**Sau khi học xong, bạn sẽ làm được:**
- Thực hiện đủ **5 bước** triển khai vector search trên Atlas, hiểu *tại sao* từng bước tồn tại.
- Viết code **end-to-end chạy thật**: sinh embedding → insert → tạo index → query `$vectorSearch` + filter.
- Chọn embedding model đúng (OpenAI, Hugging Face, Voyage) và tránh các lỗi im lặng.
- Tinh chỉnh `numCandidates`, chọn ANN/ENN, dùng quantization để scale.
- Thiết kế một hệ RAG / image search trên Atlas ở tầm staff và trả lời phỏng vấn.

**Mạch kiến thức basic → staff:**
- 🟢 **Basic:** vấn đề "tìm cái không tả được bằng lời" → vector là gì → 5 bước tổng quan → ví dụ tối giản.
- 🟡 **Intermediate:** đi sâu từng bước 1–5 + code thật + chọn embedding model + lỗi thường gặp.
- 🔴 **Advanced:** HNSW trong Atlas, `numCandidates`/ENN/Flat, quantization, metric (toán), hybrid search, edge case.
- 🟣 **Staff:** Search Nodes, scale tỷ vector, cost/latency, Atlas vs vector DB chuyên dụng, RAG, system design.
- 🎯 **Interview cheatsheet.**

---

# Phần 1 — 🟢 BASIC (Nền tảng)

## 1.1. Vấn đề thực tế

Bạn lướt một shop online tìm *"cái áo khoác kiểu đó"* — bạn nhìn thấy trong đầu nhưng **không gõ nổi thành từ khoá**. Keyword search chịu thua: nó cần từ trùng nhau. Bạn có ảnh mẫu? Ảnh không có "từ khoá". Đây đúng là chỗ **vector search** toả sáng: nó tìm theo **ý nghĩa/đặc trưng**, không theo chữ.

## 1.2. Analogy (từ chính bài giảng)

Vector search của Atlas như một **trợ lý mua sắm tinh ý**: bạn mô tả lờ mờ, đưa một tấm ảnh, hoặc một câu nói — trợ lý *hiểu ý* rồi chỉ ra món gần nhất, dù bạn không nói đúng tên. Nó làm được vì đã **mã hoá mọi thứ (text, ảnh, âm thanh) thành vector** — một dãy số biểu diễn ý nghĩa — rồi tìm các vector **gần nhau**.

## 1.3. Vector là gì (định nghĩa của bài)

> **Vector / vector embedding:** biểu diễn toán học của một item trong **không gian nhiều chiều (multidimensional space)**. Mỗi **chiều (dimension)** ứng với một **đặc trưng (feature)** của item — ví dụ với sản phẩm: màu sắc, kích cỡ, hoạ tiết. Item giống nhau → vector nằm gần nhau.

Ví dụ trực giác: áo thun đỏ = `[đỏ=0.9, dài tay=0.1, thể thao=0.8]`; áo thun hồng = `[0.8, 0.1, 0.7]` (gần) ; áo vest đen = `[0.1, 0.9, 0.2]` (xa). Thực tế embedding có hàng trăm–nghìn chiều do model học ra, không phải do người đặt tên.

## 1.4. Năm bước triển khai (khung xương của cả bài)

```
1. Prepare data model     → đưa data vào collection Atlas (text/desc/ảnh...)
2. Generate embeddings    → dùng encoding model biến data thành vector
3. Create vector index    → khai báo field chứa vector để search nhanh
4. Vector search query    → $vectorSearch (ANN) tìm vector gần query nhất
5. Filtering              → pre-filter để lọc + tăng hiệu quả
```

Nhớ khung 5 bước này là nhớ 80% bài. Ba phần sau chỉ là *đào sâu* từng bước.

## 1.5. Code "hello world" (khái niệm 5 bước rút gọn)

```python
# pip install pymongo
from pymongo import MongoClient

client = MongoClient("mongodb+srv://<user>:<pass>@<cluster>.mongodb.net/")
col = client["shop"]["products"]

# Bước 1+2: data model + embedding (ở đây bịa vector 3 chiều cho dễ hình dung)
col.insert_many([
    {"name": "Red T-shirt",  "embedding": [0.9, 0.1, 0.8]},
    {"name": "Pink T-shirt", "embedding": [0.8, 0.1, 0.7]},
    {"name": "Black Vest",   "embedding": [0.1, 0.9, 0.2]},
])
# Bước 3: tạo vector index -> làm ở Atlas UI/CLI (xem Phần 2)

# Bước 4: query — tìm 2 item gần "áo đỏ nhất"
query_vec = [0.88, 0.12, 0.79]
results = col.aggregate([
    {"$vectorSearch": {
        "index": "vector_index", "path": "embedding",
        "queryVector": query_vec, "numCandidates": 10, "limit": 2
    }},
    {"$project": {"name": 1, "_id": 0, "score": {"$meta": "vectorSearchScore"}}}
])
for r in results:
    print(r)   # Red T-shirt (cao nhất), Pink T-shirt
```

## 1.6. ✅ Self-check Basic
1. Vì sao keyword search thất bại khi bạn "không tả được bằng lời", còn vector search thì không?
2. Trong vector embedding, "dimension" đại diện cho cái gì?
3. Kể đúng thứ tự 5 bước triển khai vector search trong Atlas.

---

# Phần 2 — 🟡 INTERMEDIATE (Vận dụng) — Đào sâu 5 bước + code thật

## Bước 1 — Prepare data model

Dữ liệu (mô tả sản phẩm, bài viết, ảnh...) phải nằm trong một **collection Atlas**. Điểm mạnh cốt lõi của MongoDB: **vector nằm CÙNG document với dữ liệu vận hành** (`price`, `category`, `name`), nên bạn không cần một vector DB riêng để đồng bộ.

```python
doc = {
    "name": "UltraBook X1",
    "description": "1.2kg laptop, 18h battery",
    "category": "laptop",
    "price": 1500,
    "embedding": None   # sẽ điền ở bước 2
}
```

> 🧩 **[Ngoài bài gốc]** Với text dài, **chunking** trước khi embed rất quan trọng cho RAG: cắt tài liệu thành đoạn ~200–500 token, mỗi đoạn một document + một embedding. Embed cả cuốn sách vào một vector = mất chi tiết, retrieval kém.

## Bước 2 — Generate embeddings

Dùng **encoding model** biến data → vector số hoá **ngữ nghĩa**. Các lựa chọn bài giảng nêu (đã cập nhật):

| Model | Đặc điểm | Dùng khi |
|---|---|---|
| **OpenAI** `text-embedding-3-small/large` | Chất lượng cao, API tiện, 1536/3072 chiều | Nhanh gọn, không muốn tự host |
| **Hugging Face** (sentence-transformers...) | Thư viện khổng lồ, chạy **local/miễn phí**, tuỳ biến | Cần tự host, kiểm soát chi phí/dữ liệu |
| **Voyage AI** (tích hợp MongoDB) | Tối ưu retrieval, có reranker native trong Atlas | Muốn best-in-class trong hệ MongoDB |

```python
from openai import OpenAI
oa = OpenAI()

def embed(text: str) -> list[float]:
    return oa.embeddings.create(
        model="text-embedding-3-small",   # 1536 chiều
        input=text
    ).data[0].embedding

# Điền embedding cho từng document
for d in docs:
    d["embedding"] = embed(d["description"])
col.insert_many(docs)
```

**Hoặc miễn phí bằng Hugging Face (local):**
```python
# pip install sentence-transformers
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")   # 384 chiều, nhẹ, free
vec = model.encode("1.2kg laptop, 18h battery").tolist()
```

> 🧩 **Nguyên tắc vàng #1:** query và data **phải cùng một embedding model**. Trộn OpenAI (1536) với MiniLM (384) là hai "bản đồ" khác nhau → kết quả rác, không báo lỗi.

## Bước 3 — Create vector search index

Khai báo index qua Atlas UI / CLI / driver, chỉ rõ field chứa vector, số chiều, metric. Định nghĩa JSON:

```json
{
  "fields": [
    {
      "type": "vector",
      "path": "embedding",
      "numDimensions": 1536,        // PHẢI khớp model (3-small = 1536)
      "similarity": "cosine"        // cosine | euclidean | dotProduct
    },
    { "type": "filter", "path": "category" },   // field để pre-filter (bước 5)
    { "type": "filter", "path": "price" }
  ]
}
```

Tạo bằng pymongo (driver mới hỗ trợ `create_search_index`):
```python
from pymongo.operations import SearchIndexModel

idx = SearchIndexModel(
    name="vector_index",
    type="vectorSearch",
    definition={"fields": [
        {"type": "vector", "path": "embedding",
         "numDimensions": 1536, "similarity": "cosine"},
        {"type": "filter", "path": "category"},
    ]}
)
col.create_search_index(idx)
```

## Bước 4 — Vector search query (`$vectorSearch`)

`$vectorSearch` là **aggregation stage đầu tiên** trong pipeline; chạy **ANN** (Approximate Nearest Neighbor) để tìm nhanh các vector gần query nhất.

```python
q_vec = embed("a light laptop with great battery")

results = col.aggregate([
    {"$vectorSearch": {
        "index": "vector_index",
        "path": "embedding",
        "queryVector": q_vec,
        "numCandidates": 100,   # số ứng viên ANN duyệt (recall vs speed)
        "limit": 5
    }},
    {"$project": {
        "name": 1, "description": 1, "_id": 0,
        "score": {"$meta": "vectorSearchScore"}   # điểm similarity
    }}
])
```

- **ANN**: tìm *gần đúng* top-k, nhanh gấp nghìn lần quét hết. **Cosine similarity** đo **độ giống về hướng** giữa 2 vector (bài giảng nhấn đúng điểm này).
- 🧩 Lưu ý: **ANN là *thuật toán*, cosine là *metric* — hai thứ khác nhau.** Bài giảng gộp thành "cosine dựa trên ANN"; chính xác là ANN quyết *tìm nhanh thế nào*, cosine quyết *đo giống thế nào*.

## Bước 5 — Filtering (pre-filter)

Kết hợp semantic search với điều kiện metadata (giá, category, còn hàng) **ngay trong** `$vectorSearch` → gọi là **pre-filter**, hiệu quả hơn lọc sau.

```python
results = col.aggregate([
    {"$vectorSearch": {
        "index": "vector_index", "path": "embedding",
        "queryVector": q_vec, "numCandidates": 150, "limit": 5,
        "filter": {                       # pre-filter: chỉ xét laptop < $2000
            "category": {"$eq": "laptop"},
            "price": {"$lt": 2000}
        }
    }},
    {"$project": {"name": 1, "price": 1, "_id": 0,
                  "score": {"$meta": "vectorSearchScore"}}}
])
```

> 🧩 **Pre-filter vs post-filter:** pre-filter (trong index) áp điều kiện *trước/trong khi* ANN chọn ứng viên → vừa nhanh vừa đủ kết quả. Nếu bạn `$match` *sau* `$vectorSearch` (post-filter), ANN đã chọn xong top-k rồi mới lọc → dễ còn 0 kết quả. Luôn ưu tiên pre-filter cho field lọc phổ biến, và **phải khai field đó là `type: filter` trong index**.

## 2.6. 🧪 LAB END-TO-END (copy chạy được)

```python
"""
Lab: News Finder — tìm bài báo tương tự theo ý nghĩa trên MongoDB Atlas.
Yêu cầu: một cluster Atlas (free M0 ok), OPENAI_API_KEY.
  pip install pymongo openai
"""
import os, time
from pymongo import MongoClient
from pymongo.operations import SearchIndexModel
from openai import OpenAI

oa = OpenAI()
client = MongoClient(os.environ["MONGO_URI"])   # mongodb+srv://...
col = client["demo"]["news"]

def embed(text: str) -> list[float]:
    return oa.embeddings.create(model="text-embedding-3-small",
                                input=text).data[0].embedding

# --- Bước 1+2: data model + embeddings ---
articles = [
    {"title": "Central bank raises interest rates",      "topic": "finance"},
    {"title": "New AI model beats humans at coding",     "topic": "tech"},
    {"title": "Stock markets fall after inflation data", "topic": "finance"},
    {"title": "Startup launches open-source LLM",        "topic": "tech"},
]
for a in articles:
    a["embedding"] = embed(a["title"])
col.delete_many({})
col.insert_many(articles)

# --- Bước 3: tạo vector index (idempotent) ---
existing = [i["name"] for i in col.list_search_indexes()]
if "vector_index" not in existing:
    col.create_search_index(SearchIndexModel(
        name="vector_index", type="vectorSearch",
        definition={"fields": [
            {"type": "vector", "path": "embedding",
             "numDimensions": 1536, "similarity": "cosine"},
            {"type": "filter", "path": "topic"},
        ]}
    ))
    print("Đang build index... (Atlas cần ~1 phút)")
    time.sleep(60)   # thực tế: poll trạng thái index thay vì sleep cứng

# --- Bước 4+5: query + filter ---
q_vec = embed("markets react to economic news")
pipeline = [
    {"$vectorSearch": {
        "index": "vector_index", "path": "embedding",
        "queryVector": q_vec, "numCandidates": 50, "limit": 3,
        "filter": {"topic": {"$eq": "finance"}}   # chỉ tin tài chính
    }},
    {"$project": {"title": 1, "topic": 1, "_id": 0,
                  "score": {"$meta": "vectorSearchScore"}}}
]
for r in col.aggregate(pipeline):
    print(f"{r['score']:.3f}  {r['title']}")
# Kỳ vọng: 2 bài finance nổi lên đầu, "AI/coding" bị filter loại.
```

## 2.7. ⚠️ Ba lỗi thường gặp
1. **`numDimensions` không khớp model** (khai 768 nhưng model ra 1536) → tạo index lỗi hoặc kết quả sai.
2. **Query trước khi index build xong.** Tạo index xong Atlas cần thời gian build; query ngay → 0 kết quả. → Poll trạng thái index `READY` trước khi query.
3. **Post-filter thay vì pre-filter** → dễ trả rỗng và chậm. → Khai `type: filter` và lọc trong `$vectorSearch`.

## 2.8. ✅ Self-check Intermediate
1. Vì sao query và data phải cùng embedding model? Điều gì xảy ra nếu không?
2. `numDimensions` trong index definition liên quan gì tới model bạn chọn?
3. Pre-filter khác post-filter chỗ nào, và tại sao pre-filter thường tốt hơn?

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu)

## 3.1. Bên dưới `$vectorSearch`: HNSW

Atlas dùng **HNSW** (Hierarchical Navigable Small World) — graph nhiều tầng, greedy traversal, query **~O(log N)** — thay vì quét hết O(N·d). (Chi tiết thuật toán xem giáo trình *Vector Search tổng quan*.) Điều cần biết riêng cho Atlas:
- **`numCandidates`** (query-time): số node HNSW khám phá. Cao → **recall** cao, chậm hơn. Rule: `numCandidates ≈ 10–20 × limit`.
- **`m` & `efConstruction`** (build-time): số kết nối mỗi node / độ rộng candidate list. Production hay dùng `m=32, efConstruction=200`; recall bão hoà quanh `m≈32`.

## 3.2. ANN vs ENN vs Flat trong Atlas 🧩

| Chế độ | Cơ chế | Khi nào dùng |
|---|---|---|
| **ANN (HNSW)** | Gần đúng, ~O(log N), mặc định | Đa số case, N lớn, cần low latency |
| **ENN (exact)** | Quét chính xác, đặt `exact: true` | N nhỏ (≤10k) hoặc sau filter rất chặt; cần recall 100% |
| **Flat index** | Exhaustive, `indexingMethod: "flat"` | Multitenant filter cực chặt (mỗi tenant vài nghìn vector) — HNSW xuống cấp ở đây |

```python
# ENN: chính xác tuyệt đối cho tập nhỏ
{"$vectorSearch": {"index": "vector_index", "path": "embedding",
                   "queryVector": q_vec, "exact": True, "limit": 50}}
```

## 3.3. Metric — chọn đúng theo model

- **Cosine** (mặc định NLP): đo **góc**, bỏ qua độ dài. An toàn nhất.
- **dotProduct**: nhanh, **nhưng chỉ đúng nếu vector đã normalize** về độ dài 1 — nếu không, kết quả *âm thầm sai*.
- **euclidean (L2)**: đo khoảng cách; hợp một số embedding ảnh.

Công thức cosine: `cos(A,B) = (A·B) / (‖A‖·‖B‖) ∈ [-1, 1]`. **Chọn metric phải khớp cách model được train** — dùng sai làm recall tụt mà không báo lỗi. Đây là chỗ **khó** vì nó không crash, chỉ trả kết quả tệ hơn.

## 3.4. Quantization — nén vector 🧩 [rất quan trọng để scale]

Vector `float32` 1536 chiều = 6.1KB/vector. Ở triệu–tỷ vector, RAM là bottleneck. Atlas hỗ trợ:
- **Scalar quantization (int8):** giảm RAM ~**75%**, recall gần như giữ nguyên.
- **Binary quantization (int1):** giảm RAM tới ~**97%**, có **rescoring** tự động bù độ chính xác.

```json
{ "type": "vector", "path": "embedding", "numDimensions": 1536,
  "similarity": "cosine", "quantization": "scalar" }
```

## 3.5. Hybrid search — kết hợp semantic + keyword

Vector search giỏi ngữ nghĩa nhưng dở với **từ chính xác** (mã SKU, tên riêng). Kết hợp `$vectorSearch` (semantic) với `$search` (full-text) rồi hợp nhất điểm (ví dụ Reciprocal Rank Fusion) → **hybrid search**, thường cho kết quả tốt nhất trong thực tế.

## 3.6. Code nâng cao — đo recall của ANN so với brute-force

```python
import numpy as np
def cosine(a, b):
    a, b = np.array(a), np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Lấy toàn bộ vector về, tính exact top-k (ground truth)
all_docs = list(col.find({}, {"embedding": 1, "title": 1}))
exact = sorted(all_docs, key=lambda d: cosine(q_vec, d["embedding"]),
               reverse=True)[:5]
exact_ids = {d["_id"] for d in exact}

# ANN top-k từ Atlas
ann = list(col.aggregate([
    {"$vectorSearch": {"index": "vector_index", "path": "embedding",
                       "queryVector": q_vec, "numCandidates": 100, "limit": 5}},
    {"$project": {"_id": 1}}
]))
ann_ids = {d["_id"] for d in ann}

recall = len(exact_ids & ann_ids) / len(exact_ids)
print(f"recall@5 = {recall:.2f}")   # tăng numCandidates -> recall tăng
```

## 3.7. ⚠️ Edge case
- **Filter cực chặt + HNSW:** khi filter cắt xuống vài nghìn vector, HNSW xuống cấp → chuyển ENN/Flat.
- **Cập nhật embedding thường xuyên:** index build lại tốn kém; thiết kế để vector ít đổi.
- **Đổi embedding model:** toàn bộ index cũ thành rác (khác không gian). → Versioning + re-embed có kế hoạch.
- **Vector null/sai chiều:** validate trước khi insert.

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống & lãnh đạo kỹ thuật)

## 4.1. Scale trên Atlas: Search Nodes + quantization

- **Bottleneck = RAM giữ HNSW graph.** 1 tỷ vector 1536-dim ≈ 6.1TB raw + graph overhead → không khả thi nếu không nén.
- **Đòn bẩy #1 — Quantization:** binary int1 đưa 6.1TB → ~180GB. Đây là kỹ thuật *phải biết* ở tầm staff.
- **Đòn bẩy #2 — Search Nodes (GA):** tách workload vector search sang node riêng, cách ly khỏi OLTP → giảm latency tới ~60%, scale độc lập. Bạn tăng search node mà không đụng cluster chính.
- **Đòn bẩy #3 — Sharding:** phân vector qua shard, query fan-out + merge top-k.

## 4.2. Khi nào NÊN / KHÔNG NÊN dùng Atlas Vector Search

**NÊN:** đã dùng MongoDB cho operational data → vector + data + filter trong **một query, một hệ thống**, không phải đồng bộ sang vector DB riêng (nguồn gốc data drift). Cần hybrid search, security (Queryable Encryption) trên cùng vector.

**KHÔNG NÊN (cân nhắc chuyên dụng):**
- Chục tỷ vector + latency/recall khắt khe nhất → Milvus/Pinecone/Qdrant tối ưu sâu hơn.
- Chỉ cần vector search thuần, không có dữ liệu quan hệ → dùng DB "béo" cho việc nhỏ là lãng phí.
- Team đã ở Postgres, N vừa → **pgvector** rẻ và đủ.

| | MongoDB Atlas | Pinecone/Milvus/Qdrant | pgvector |
|---|---|---|---|
| Vector + operational data | ✅ cùng chỗ | ❌ tách riêng | ✅ cùng chỗ |
| Tối ưu ANN chuyên sâu | Tốt | ✅ Tốt nhất | Khá |
| Vận hành thêm hệ thống | Không | Có | Không |
| Hợp khi | Đã dùng Mongo, cần filter+hybrid | Vector-first, scale cực lớn | Team Postgres, N vừa |

## 4.3. Chi phí, latency, reliability, monitoring
- **Cost:** RAM (HNSW) + compute embedding. Cắt bằng quantization, cache query embedding, batch embedding.
- **Latency budget RAG:** embed query (~30–80ms) + `$vectorSearch` (~10–50ms) + LLM (vài trăm ms–giây). **p99** là thứ giết UX, không phải trung bình.
- **Failure modes:** đổi embedding model → index cũ thành rác; index build fail → cần fallback keyword/text search; filter chặt → HNSW recall rớt.
- **Monitoring:** recall (đo offline định kỳ với ground-truth), p95/p99, RAM index, tỉ lệ query 0-kết-quả, trạng thái build index, drift phân phối embedding.

## 4.4. Ảnh hưởng tổ chức
- **Giải thích cho non-technical:** *"Thay vì bắt khách gõ đúng từ, hệ thống hiểu **ý** họ — như nhân viên hiểu 'tôi cần cái laptop nhẹ pin trâu' và chỉ đúng sản phẩm, kể cả khi khách đưa ảnh thay vì chữ."* Đừng nói "HNSW trên embedding 1536 chiều".
- **Chi phí ẩn phải nêu trước deadline:** chi phí embedding model, pipeline re-embed khi đổi model, kỹ năng mới cho team (đo recall, tuning). Quyết định **Atlas vs vector DB riêng** là quyết định kiến trúc + ngân sách + headcount vận hành — đúng loại phân biệt staff với senior.

## 4.5. 📐 Câu hỏi system design mẫu + hướng trả lời staff

> **"Thiết kế 'find similar products by image' cho 200 triệu sản phẩm trên MongoDB Atlas, p99 < 100ms."**

**Khung staff (5 bước):**
1. **Clarify:** QPS? recall chấp nhận (95%/99%)? ảnh update thường xuyên? cần filter (giá/kho/category)?
2. **Pipeline:** ảnh → **image embedding model** (CLIP) → vector 512–768 chiều → nhét vào document sản phẩm (Bước 1–2). Query ảnh đi **cùng model**.
3. **Index + filter:** vector index `similarity: cosine`, khai `category/price/inStock` là `filter` để **pre-filter** (Bước 3+5). `numCandidates ≈ 200` cho recall ~97%.
4. **Scale:** 200M × ~3KB ≈ 600GB → **scalar quantization** để vừa RAM; **Search Nodes** tách khỏi OLTP; shard nếu cần; cache embedding của query ảnh phổ biến.
5. **Trade-off & failure:** chọn recall 97% để đạt p99 100ms (UX gợi ý chịu được); fallback category-browse khi vector service lỗi; versioning embedding để re-index dần. Nói rõ: *"tôi đánh đổi 3% recall lấy p99, và giữ vector cạnh operational data để filter giá/kho trong cùng query thay vì đồng bộ sang vector DB riêng."*

Điểm ăn tiền: **con số + trade-off có chủ đích**, và tận dụng lợi thế riêng của Atlas (vector cạnh data → pre-filter + hybrid trong một query).

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN (Interview Cheatsheet)

## 5.1. Keywords bắt buộc nhớ

| Keyword | Định nghĩa 1 dòng |
|---|---|
| **Vector / embedding** | Biểu diễn toán học của item trong không gian nhiều chiều; giống nhau → gần nhau. |
| **Dimension** | Mỗi chiều = một feature; số chiều do embedding model quyết định. |
| **Encoding / embedding model** | Model biến data → vector (OpenAI 3-small/large, Hugging Face, Voyage). |
| **`$vectorSearch`** | Aggregation stage của Atlas chạy ANN/ENN. |
| **ANN** | Approximate Nearest Neighbor — nhanh, gần đúng, ~O(log N). |
| **ENN / `exact:true`** | Exact NN — chính xác 100%, cho N nhỏ / filter chặt. |
| **HNSW** | Graph nhiều tầng, thuật toán ANN mặc định của Atlas. |
| **Cosine similarity** | Metric đo độ giống theo **hướng** của 2 vector, ∈[-1,1]. |
| **numCandidates** | Số ứng viên ANN duyệt; cao → recall cao, chậm hơn (~10–20×limit). |
| **numDimensions** | Số chiều khai trong index; PHẢI khớp model. |
| **Pre-filter (`filter`)** | Lọc metadata *trong* `$vectorSearch`; cần khai `type: filter`. |
| **`vectorSearchScore`** | `$meta` lấy điểm similarity của kết quả. |
| **Quantization** | Nén vector (scalar int8 ~-75% RAM, binary int1 ~-97%). |
| **Search Nodes** | Node riêng cách ly workload vector search, scale độc lập. |
| **Hybrid search** | Kết hợp `$vectorSearch` + `$search` (semantic + keyword). |
| **RAG** | Retrieval-Augmented Generation — vector search cấp context cho LLM. |
| **recall** | % kết quả đúng ANN tìm được so với exact. |

## 5.2. Core concepts (nếu chỉ nhớ mấy điều)
1. Vector search tìm theo **ý nghĩa/đặc trưng**, không theo từ khoá — "tìm cái không tả được bằng lời".
2. **5 bước:** data model → embeddings → vector index → `$vectorSearch` query → filtering.
3. Query & data **cùng embedding model**; `numDimensions` khớp model.
4. `$vectorSearch` là **aggregation stage** chạy **ANN (HNSW)**; **cosine** là metric (ANN ≠ cosine).
5. `numCandidates` cao → recall cao, chậm hơn (~10–20×limit); N nhỏ/filter chặt → ENN/Flat.
6. **Pre-filter** (khai `type:filter`) tốt hơn post-filter: nhanh hơn, tránh trả rỗng.
7. Lợi thế Atlas: **vector nằm cạnh operational data** → filter + hybrid trong một query, không cần vector DB riêng.
8. Scale = **RAM bottleneck** → **quantization** (int8/int1) + **Search Nodes** + sharding.
9. Đổi embedding model = index cũ thành rác → versioning + re-embed có kế hoạch.
10. Chọn metric sai (dot product chưa normalize) = lỗi **im lặng**, recall tụt không báo.

## 5.3. Mental models / analogy
- **"Trợ lý mua sắm hiểu ý":** mô tả lờ mờ / đưa ảnh → nó chỉ đúng món.
- **"Bản đồ ý nghĩa":** mọi item là toạ độ, search = tìm hàng xóm gần nhất.
- **Pre-filter như lọc trước khi xếp hàng, post-filter như xếp hàng xong mới loại — cái sau phí và dễ hụt.**
- **Quantization như nén JPEG:** mất chút chi tiết, tiết kiệm RAM khổng lồ.

## 5.4. Code cần thuộc lòng

**(a) `$vectorSearch` + filter (hay bị bảo viết):**
```python
db.col.aggregate([
  {"$vectorSearch": {"index":"vector_index","path":"embedding",
     "queryVector": q, "numCandidates":100, "limit":5,
     "filter": {"category": {"$eq":"laptop"}}}},
  {"$project": {"name":1,"score":{"$meta":"vectorSearchScore"}}}
])
```
**(b) Index definition:**
```json
{"fields":[
  {"type":"vector","path":"embedding","numDimensions":1536,"similarity":"cosine"},
  {"type":"filter","path":"category"}
]}
```
**(c) Sinh embedding cùng model cho cả data & query:**
```python
def embed(t): return oa.embeddings.create(
    model="text-embedding-3-small", input=t).data[0].embedding
```

## 5.5. Câu hỏi phỏng vấn thường gặp + gợi ý trả lời

1. **"Kể 5 bước triển khai vector search trên Atlas."**
   → data model → generate embeddings → create vector index → `$vectorSearch` query → filtering. Giải thích ngắn *tại sao* mỗi bước.

2. **"ANN với cosine similarity, hai cái đó là một à?"** *(câu bẫy)*
   → Không. **ANN là thuật toán tìm nhanh** (HNSW); **cosine là metric đo giống**. Atlas dùng ANN để chọn ứng viên, cosine để chấm điểm.

3. **"Query trả 0 kết quả dù data có, sai ở đâu?"** *(câu debug)*
   → Nghi theo thứ tự: index chưa build xong; query/data khác model; dimension mismatch; post-filter loại hết; field filter chưa khai `type:filter`.

4. **"Pre-filter vs post-filter, dùng cái nào?"**
   → Pre-filter (trong `$vectorSearch`, cần khai `type:filter`): nhanh hơn, không hụt kết quả. Post-filter (`$match` sau) dễ trả rỗng vì ANN đã chốt top-k.

5. **"Scale 1 tỷ vector trên Atlas lo gì nhất?"** *(câu con số)*
   → RAM giữ HNSW. Giải: **quantization** (int8 -75%, binary -97%), **Search Nodes** tách workload, sharding. Nêu được ~6KB/vector.

6. **"Khi nào KHÔNG dùng Atlas mà chọn vector DB riêng?"** *(câu staff)*
   → Vector-first, chục tỷ vector, latency/recall khắt khe → Milvus/Pinecone. Team Postgres N vừa → pgvector. Đừng thêm hệ thống nếu vector nằm cạnh data đã đủ.

7. **"Đổi embedding model có ảnh hưởng gì?"**
   → Toàn bộ index cũ vô dụng (khác không gian vector). Phải re-embed toàn bộ + versioning, có kế hoạch migration.

## 5.6. One-liner đắt giá
- *"Vector search tìm cái khách **ý**, không phải cái khách **gõ** — kể cả khi khách đưa ảnh thay vì chữ."*
- *"ANN quyết tìm nhanh thế nào, cosine quyết đo giống thế nào — đừng gộp hai khái niệm."*
- *"Pre-filter là lọc trước khi ANN chọn; post-filter là hối hận sau khi ANN đã chốt."*
- *"Lợi thế lớn nhất của Atlas không phải tốc độ ANN, mà là vector **nằm cạnh** data để filter và hybrid trong một query."*
- *"Ở tỷ vector, kẻ thù là RAM — quantization là bạn thân, Search Nodes là cứu cánh."*
- *"Query và data khác model là lỗi im lặng chết người: không crash, chỉ trả rác."*

---

### 📌 Ghi chú cập nhật (giữa 2026)
- Embedding model OpenAI hiện dùng: **`text-embedding-3-small` (1536)** / **`-large` (3072)** — không phải GPT-3 (đó là model sinh text).
- Atlas Vector Search: `$vectorSearch` GA (ANN từ MongoDB 6.0.11+, ENN 7.0.10+); hỗ trợ **scalar/binary quantization**, **Search Nodes** (GA), **Flat index** (multitenant), **reranking native (Voyage AI)**, tối đa ~8192 dims. Có cả **Automated Embedding** (Atlas tự sinh embedding) — kiểm tra docs cho trạng thái mới nhất.
- Luôn kiểm tra tài liệu chính thức (mongodb.com/docs/atlas/atlas-vector-search) trước khi lên production.
