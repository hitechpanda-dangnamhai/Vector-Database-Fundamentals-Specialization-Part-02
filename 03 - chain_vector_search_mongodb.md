# Vector Search trong MongoDB Atlas — Triển khai 5 bước
> Chain gối đầu: đuôi node trước = đầu node sau. Ưu tiên độ phủ. Thuật ngữ giữ tiếng Anh, giải thích tiếng Việt. (Đối chiếu Atlas Vector Search, giữa 2026)

---

## CHAIN — Vấn đề: tìm cái không tả được bằng lời
lướt shop tìm *"cái áo khoác kiểu đó"* — thấy trong đầu nhưng **không gõ nổi thành từ khoá** => **keyword search** chịu thua vì cần từ trùng nhau => có ảnh mẫu? ảnh cũng **không có "từ khoá"** => cần tìm theo **ý nghĩa/đặc trưng**, không theo chữ => đó là **vector search**

## CHAIN — Analogy → vector là gì
vector search của Atlas như **trợ lý mua sắm tinh ý**: mô tả lờ mờ / đưa ảnh → nó *hiểu ý* chỉ ra món gần nhất => làm được vì đã **mã hoá mọi thứ (text, ảnh, âm thanh) thành vector** => **vector / embedding** = biểu diễn toán học của item trong **không gian nhiều chiều (multidimensional space)** => mỗi **chiều (dimension)** ứng với một **đặc trưng (feature)** của item (màu, kích cỡ, hoạ tiết) => item giống nhau → vector nằm **gần nhau** => thực tế embedding có hàng trăm–nghìn chiều do **model học ra**, không do người đặt tên

## CHAIN — Khung 5 bước (xương sống cả bài)
nhớ khung 5 bước là nhớ 80% bài => **B1 Prepare data model**: đưa data vào collection Atlas => **B2 Generate embeddings**: dùng encoding model biến data → vector => **B3 Create vector index**: khai field chứa vector để search nhanh => **B4 Vector search query**: `$vectorSearch` (ANN) tìm vector gần query nhất => **B5 Filtering**: pre-filter để lọc + tăng hiệu quả => ba phần Intermediate/Advanced/Staff chỉ là *đào sâu* từng bước

## CHAIN — Bước 1: Prepare data model
dữ liệu (mô tả sản phẩm, bài viết, ảnh) phải nằm trong một **collection Atlas** => điểm mạnh cốt lõi: **vector nằm CÙNG document với dữ liệu vận hành** (`price`, `category`, `name`) => nên không cần vector DB riêng để đồng bộ => field `embedding` để `None`, sẽ điền ở bước 2 => với text dài phải **chunking** trước khi embed: cắt ~200–500 token/đoạn, mỗi đoạn 1 document + 1 embedding => embed cả cuốn sách vào một vector = mất chi tiết, retrieval kém

## CHAIN — Bước 2: Generate embeddings + luật cùng model
**encoding model** biến data → vector số hoá **ngữ nghĩa** => lựa chọn: OpenAI `text-embedding-3-small/large` (API tiện, 1536/3072 chiều), Hugging Face sentence-transformers (local/free, ví dụ `all-MiniLM-L6-v2` 384 chiều), Voyage AI (tối ưu retrieval, reranker native trong Atlas) => query và data **PHẢI cùng một embedding model** => trộn OpenAI (1536) với MiniLM (384) là hai "bản đồ" khác nhau => kết quả rác, **không báo lỗi** (nguyên tắc vàng #1)

## CHAIN — Bước 3: Create vector index
khai index qua Atlas UI/CLI/driver, định nghĩa dạng JSON => field `type: "vector"` cần `path`, `numDimensions` **PHẢI khớp model** (3-small = 1536), `similarity` (`cosine | euclidean | dotProduct`) => thêm field `type: "filter"` (category, price) để **pre-filter** ở bước 5 => tạo bằng pymongo qua `SearchIndexModel(type="vectorSearch", ...)` + `col.create_search_index(idx)`

## CHAIN — Bước 4: `$vectorSearch` query
`$vectorSearch` là **aggregation stage đầu tiên** trong pipeline => nó chạy **ANN** (Approximate Nearest Neighbor) tìm nhanh vector gần query nhất => cần: `index`, `path`, `queryVector`, `numCandidates`, `limit` => lấy điểm qua `{"$meta": "vectorSearchScore"}` trong `$project` => ANN tìm gần đúng top-k, nhanh gấp nghìn lần quét hết => điểm chấm bằng **cosine similarity** = đo độ giống về **hướng** giữa 2 vector => LƯU Ý: **ANN là *thuật toán* (tìm nhanh thế nào), cosine là *metric* (đo giống thế nào)** — hai thứ khác nhau, đừng gộp

## CHAIN — Bước 5: Filtering (pre-filter)
kết hợp semantic search với điều kiện metadata (giá, category, còn hàng) **ngay trong** `$vectorSearch` => đó gọi là **pre-filter** => pre-filter áp điều kiện *trước/trong khi* ANN chọn ứng viên → vừa nhanh vừa đủ kết quả => nếu `$match` *sau* `$vectorSearch` (**post-filter**), ANN đã chốt top-k rồi mới lọc → dễ còn **0 kết quả** => nên luôn ưu tiên pre-filter, và field lọc **phải khai `type: filter`** trong index

## CHAIN — HNSW trong Atlas
bên dưới `$vectorSearch` Atlas dùng **HNSW** (Hierarchical Navigable Small World) => HNSW = graph nhiều tầng, greedy traversal, query **~O(log N)** thay vì quét hết O(N·d) => tham số query-time **`numCandidates`** = số node HNSW khám phá => `numCandidates` cao → **recall** cao, chậm hơn; rule `≈ 10–20 × limit` => tham số build-time **`m` & `efConstruction`** (số kết nối/độ rộng candidate list) => production hay dùng `m=32, efConstruction=200`, recall bão hoà quanh `m≈32`

## CHAIN — ANN vs ENN vs Flat
**ANN (HNSW)** = gần đúng, ~O(log N), mặc định, cho N lớn cần low latency => khi cần recall 100% cho N nhỏ (≤10k) hoặc sau filter rất chặt → dùng **ENN (exact)** đặt `exact: true` => khi multitenant filter cực chặt (mỗi tenant vài nghìn vector) HNSW xuống cấp → dùng **Flat index** (`indexingMethod: "flat"`, exhaustive)

## CHAIN — Chọn metric đúng (lỗi im lặng)
**cosine** (mặc định NLP) đo **góc**, bỏ qua độ dài, an toàn nhất, công thức `(A·B)/(‖A‖·‖B‖) ∈ [-1,1]` => **dotProduct** nhanh nhưng chỉ đúng nếu vector đã **normalize** về độ dài 1, không thì *âm thầm sai* => **euclidean (L2)** đo khoảng cách, hợp một số embedding ảnh => chọn metric phải **khớp cách model được train** => dùng sai làm recall tụt mà **không crash, chỉ trả kết quả tệ hơn** → chỗ này khó

## CHAIN — Quantization (nén vector để scale)
vector `float32` 1536 chiều = **6.1 KB/vector** => ở triệu–tỷ vector, **RAM là bottleneck** => **scalar quantization (int8)** giảm RAM ~**75%**, recall gần như giữ nguyên => **binary quantization (int1)** giảm RAM tới ~**97%**, có **rescoring** tự động bù độ chính xác => khai trong index qua `"quantization": "scalar"`

## CHAIN — Hybrid search
vector search giỏi ngữ nghĩa nhưng **dở với từ chính xác** (mã SKU, tên riêng) => nên kết hợp `$vectorSearch` (semantic) với `$search` (full-text) => rồi hợp nhất điểm (ví dụ **Reciprocal Rank Fusion**) => đó là **hybrid search** => thường cho kết quả tốt nhất trong thực tế

## CHAIN — Đo recall của ANN
để biết ANN tốt cỡ nào, so với brute-force => lấy toàn bộ vector về, tính exact top-k làm **ground truth** => lấy ANN top-k từ Atlas `$vectorSearch` => **recall@k = |exact ∩ ann| / |exact|** => tăng `numCandidates` → recall tăng

## CHAIN — Scale trên Atlas (3 đòn bẩy)
bottleneck = **RAM giữ HNSW graph**: 1 tỷ vector 1536-dim ≈ 6.1 TB raw + graph overhead → không khả thi nếu không nén => **đòn bẩy #1 Quantization**: binary int1 đưa 6.1 TB → **~180 GB** => **đòn bẩy #2 Search Nodes (GA)**: tách workload vector search sang node riêng, cách ly OLTP → giảm latency ~60%, scale độc lập (tăng search node không đụng cluster chính) => **đòn bẩy #3 Sharding**: phân vector qua shard, query fan-out + merge top-k

## CHAIN — Khung system design (image search 200M sản phẩm)
"find similar products by image, 200M sản phẩm, p99 < 100ms" => **B1 Clarify**: QPS? recall (95/99%)? ảnh update? cần filter giá/kho/category? => **B2 Pipeline**: ảnh → image embedding model (CLIP) → vector 512–768 chiều → nhét vào document; query ảnh đi **cùng model** => **B3 Index + filter**: vector index `cosine`, khai `category/price/inStock` là `filter` để pre-filter; `numCandidates ≈ 200` cho recall ~97% => **B4 Scale**: 200M × ~3KB ≈ 600GB → scalar quantization vừa RAM; Search Nodes tách OLTP; shard nếu cần; cache embedding query phổ biến => **B5 Trade-off & failure**: chọn recall 97% đạt p99, fallback category-browse khi vector lỗi, versioning embedding re-index dần => điểm ăn tiền: **con số + trade-off có chủ đích** + tận dụng lợi thế Atlas (vector cạnh data → pre-filter + hybrid trong một query)

---

## BẢNG — 3 embedding model (Bước 2)

| Model | Đặc điểm | Dùng khi |
|---|---|---|
| **OpenAI** `text-embedding-3-small/large` | Chất lượng cao, API tiện, **1536/3072** chiều | Nhanh gọn, không muốn tự host |
| **Hugging Face** (sentence-transformers, `all-MiniLM-L6-v2` 384 chiều) | Thư viện khổng lồ, chạy **local/free**, tuỳ biến | Cần tự host, kiểm soát chi phí/dữ liệu |
| **Voyage AI** (tích hợp MongoDB) | Tối ưu retrieval, có **reranker native** trong Atlas | Muốn best-in-class trong hệ MongoDB |

## BẢNG — ANN vs ENN vs Flat trong Atlas

| Chế độ | Cơ chế | Khi nào dùng |
|---|---|---|
| **ANN (HNSW)** | Gần đúng, ~O(log N), mặc định | Đa số case, N lớn, cần low latency |
| **ENN (exact)** | Quét chính xác, `exact: true` | N nhỏ (≤10k) hoặc sau filter rất chặt; cần recall 100% |
| **Flat index** | Exhaustive, `indexingMethod: "flat"` | Multitenant filter cực chặt (mỗi tenant vài nghìn vector) — HNSW xuống cấp ở đây |

## BẢNG — Ba lỗi thường gặp (Bước 1–5)

| Lỗi | Hậu quả | Cách tránh |
|---|---|---|
| **`numDimensions` không khớp model** (khai 768, model ra 1536) | Tạo index lỗi hoặc kết quả sai | Luôn khớp `numDimensions` với model |
| **Query trước khi index build xong** | 0 kết quả | Poll trạng thái index `READY` trước khi query |
| **Post-filter thay pre-filter** | Dễ trả rỗng và chậm | Khai `type: filter`, lọc trong `$vectorSearch` |

## BẢNG — Edge case (Advanced)

| Edge case | Vấn đề | Xử lý |
|---|---|---|
| **Filter cực chặt + HNSW** | Filter cắt xuống vài nghìn vector → HNSW xuống cấp | Chuyển **ENN / Flat** |
| **Cập nhật embedding thường xuyên** | Index build lại tốn kém | Thiết kế để vector ít đổi |
| **Đổi embedding model** | Toàn bộ index cũ thành rác (khác không gian) | Versioning + re-embed có kế hoạch |
| **Vector null / sai chiều** | Hỏng query | Validate trước khi insert |

## BẢNG — NÊN / KHÔNG NÊN dùng Atlas Vector Search

| | Tình huống |
|---|---|
| ✅ **NÊN** | Đã dùng MongoDB cho operational data → vector + data + filter trong **một query, một hệ thống** (tránh data drift); cần hybrid search, Queryable Encryption trên cùng vector |
| ❌ **KHÔNG** | Chục tỷ vector + latency/recall khắt khe nhất → Milvus/Pinecone/Qdrant |
| ❌ **KHÔNG** | Chỉ cần vector search thuần, không có dữ liệu quan hệ → dùng DB "béo" cho việc nhỏ là lãng phí |
| ❌ **KHÔNG** | Team đã ở Postgres, N vừa → **pgvector** rẻ và đủ |

## BẢNG — So sánh Atlas / Pinecone-Milvus-Qdrant / pgvector

| Tiêu chí | MongoDB Atlas | Pinecone/Milvus/Qdrant | pgvector |
|---|---|---|---|
| Vector + operational data | ✅ cùng chỗ | ❌ tách riêng | ✅ cùng chỗ |
| Tối ưu ANN chuyên sâu | Tốt | ✅ Tốt nhất | Khá |
| Vận hành thêm hệ thống | Không | Có | Không |
| Hợp khi | Đã dùng Mongo, cần filter+hybrid | Vector-first, scale cực lớn | Team Postgres, N vừa |

## BẢNG — Cost / Latency / Failure / Monitoring (staff)

| Mục | Chi tiết |
|---|---|
| **Cost** | RAM (HNSW) + compute embedding. Cắt bằng quantization, cache query embedding, batch embedding |
| **Latency RAG** | embed query ~30–80ms + `$vectorSearch` ~10–50ms + LLM vài trăm ms–giây; **p99** giết UX |
| **Failure modes** | Đổi embedding model → index rác; index build fail → fallback keyword/text; filter chặt → recall rớt |
| **Monitoring** | recall (offline với ground-truth), p95/p99, RAM index, tỉ lệ query 0-kết-quả, trạng thái build index, drift phân phối embedding |

## BẢNG — Mental models / analogy

| Analogy | Ý |
|---|---|
| "Trợ lý mua sắm hiểu ý" | Mô tả lờ mờ / đưa ảnh → chỉ đúng món |
| "Bản đồ ý nghĩa" | Mọi item là toạ độ, search = tìm hàng xóm gần nhất |
| Pre-filter vs post-filter | Lọc trước khi xếp hàng vs xếp hàng xong mới loại (phí, dễ hụt) |
| Quantization = nén JPEG | Mất chút chi tiết, tiết kiệm RAM khổng lồ |

## BẢNG — Keyword cheatsheet

| Keyword | Định nghĩa 1 dòng |
|---|---|
| Vector / embedding | Biểu diễn toán học của item trong không gian nhiều chiều; giống nhau → gần nhau |
| Dimension | Mỗi chiều = một feature; số chiều do embedding model quyết định |
| Encoding / embedding model | Model biến data → vector (OpenAI 3-small/large, Hugging Face, Voyage) |
| `$vectorSearch` | Aggregation stage của Atlas chạy ANN/ENN |
| ANN | Approximate Nearest Neighbor — nhanh, gần đúng, ~O(log N) |
| ENN / `exact:true` | Exact NN — chính xác 100%, cho N nhỏ / filter chặt |
| HNSW | Graph nhiều tầng, thuật toán ANN mặc định của Atlas |
| Cosine similarity | Metric đo giống theo **hướng**, ∈[-1,1] |
| numCandidates | Số ứng viên ANN duyệt; cao → recall cao, chậm (~10–20×limit) |
| numDimensions | Số chiều khai trong index; PHẢI khớp model |
| Pre-filter (`filter`) | Lọc metadata *trong* `$vectorSearch`; cần khai `type: filter` |
| `vectorSearchScore` | `$meta` lấy điểm similarity của kết quả |
| Quantization | Nén vector (scalar int8 ~-75% RAM, binary int1 ~-97%) |
| Search Nodes | Node riêng cách ly workload vector search, scale độc lập |
| Hybrid search | Kết hợp `$vectorSearch` + `$search` (semantic + keyword) |
| RAG | Retrieval-Augmented Generation — vector search cấp context cho LLM |
| recall | % kết quả đúng ANN tìm được so với exact |

---

## TỪ KHÓA MỒI (mỗi chain 1 từ)
- Vấn đề tìm cái không tả được → **không có từ khoá**
- Analogy → vector là gì → **trợ lý mua sắm**
- Khung 5 bước → **5 bước**
- Bước 1 data model → **cùng document**
- Bước 2 embeddings → **cùng model**
- Bước 3 index → **numDimensions**
- Bước 4 `$vectorSearch` → **aggregation stage đầu tiên**
- Bước 5 filtering → **pre-filter**
- HNSW trong Atlas → **numCandidates**
- ANN/ENN/Flat → **exact:true**
- Chọn metric → **lỗi im lặng**
- Quantization → **6.1 KB**
- Hybrid search → **SKU/tên riêng**
- Đo recall → **ground truth**
- Scale 3 đòn bẩy → **RAM HNSW**
- System design image → **CLIP**

---

## ĐÃ PHỦ
- ✅ Vấn đề "tìm cái không tả được bằng lời"; ảnh không có từ khoá
- ✅ Analogy trợ lý mua sắm; vector = biểu diễn toán học, dimension = feature, model học ra
- ✅ Khung 5 bước (data model → embeddings → index → $vectorSearch → filtering)
- ✅ B1: collection Atlas, vector cùng document operational data, **chunking** 200–500 token cho RAG
- ✅ B2: encoding model, 3 lựa chọn (OpenAI 1536/3072, HuggingFace MiniLM 384/free, Voyage reranker); **luật cùng model** (nguyên tắc vàng #1)
- ✅ B3: index JSON (numDimensions khớp model, similarity cosine/euclidean/dotProduct, type:filter), SearchIndexModel/create_search_index
- ✅ B4: $vectorSearch là stage đầu tiên, ANN, vectorSearchScore, **ANN≠cosine** (thuật toán vs metric)
- ✅ B5: pre-filter vs post-filter (post dễ trả 0), phải khai type:filter
- ✅ HNSW Atlas: ~O(log N), numCandidates (10–20×limit), m=32/efConstruction=200, bão hoà m≈32
- ✅ ANN vs ENN (exact:true) vs Flat (indexingMethod flat, multitenant) + bảng
- ✅ Metric: cosine (góc, [-1,1]), dotProduct (cần normalize, sai im lặng), euclidean (ảnh); công thức
- ✅ Quantization: 6.1 KB/vector, scalar int8 -75%, binary int1 -97% + rescoring, khai "quantization"
- ✅ Hybrid search: $vectorSearch + $search, Reciprocal Rank Fusion, cho từ chính xác (SKU/tên riêng)
- ✅ Đo recall@k = |exact∩ann|/|exact|, tăng numCandidates → recall tăng
- ✅ Edge case: filter chặt→ENN/Flat, cập nhật embedding tốn build, đổi model→index rác, null/sai chiều
- ✅ Scale 3 đòn bẩy: quantization (6.1TB→180GB), Search Nodes (GA, -60% latency), sharding
- ✅ NÊN/KHÔNG NÊN + bảng Atlas/Pinecone-Milvus-Qdrant/pgvector
- ✅ Cost/latency/failure/monitoring; org impact; system design 5 bước image search 200M (CLIP, 512–768, numCandidates 200, 600GB)
- ✅ Đính chính: GPT-3 là model **sinh text**, không phải embedding → dùng text-embedding-3-small/large
- ✅ Ghi chú 2026: $vectorSearch GA (ANN từ 6.0.11+, ENN 7.0.10+), scalar/binary quantization, Search Nodes GA, Flat index, reranking Voyage, ~8192 dims, Automated Embedding
- ✅ Keyword cheatsheet + mental models

**Chưa đưa vào (chủ ý — không phải kiến thức):** Self-check (1.6, 2.8, 2.9), LAB end-to-end & code đầy đủ (giữ ý cơ chế), câu hỏi phỏng vấn & one-liner (lặp ý đã có trong chain/bảng), lời dẫn/cảm xúc.
