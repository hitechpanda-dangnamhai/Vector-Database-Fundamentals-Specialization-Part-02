# GIÁO TRÌNH VECTOR SEARCH — HỌC CHẬM, HIỂU SÂU, NHỚ LÂU
*VECTOR SEARCH COURSEBOOK — LEARN SLOWLY, UNDERSTAND DEEPLY, REMEMBER LONG*

> Chủ đề: Vector Search với MongoDB và Cassandra  
> *Topic: Vector Search with MongoDB and Cassandra.*
>
> Đối tượng: người mới học.  
> *Audience: beginners.*
>
> Người học cần kiến thức nối tiếp rõ ràng.  
> *The learner needs clearly connected knowledge.*
>
> Phương pháp: **Vấn đề → Trực giác → Khái niệm → Toán → Code → Database → Thuật toán → Hệ thống**  
> *Method: **Problem → Intuition → Concept → Math → Code → Database → Algorithm → System***

---

# 0. Cách sử dụng giáo trình này
*0. How to use this coursebook*

Đừng cố đọc hết trong một lần.  
*Do not try to read everything in one sitting.*

Mỗi buổi bạn chỉ nên học **một chặng**.  
*In each session you should study only **one stage**.*

Bạn học theo đúng thứ tự sau.  
*You study in exactly the following order.*

1. Đọc phần giải thích bằng lời.  
   *Read the plain-language explanation.*

2. Tự nói lại bằng lời của mình.  
   *Say it back in your own words.*

3. Chạy ví dụ nhỏ.  
   *Run the small example.*

4. Trả lời câu tự kiểm tra.  
   *Answer the self-check questions.*

   Bạn không nhìn tài liệu.  
   *You do not look at the document.*

5. Bạn hiểu được ít nhất 70–80%.  
   *You understand at least 70–80%.*

   Sau đó bạn mới chuyển sang phần sau.  
   *Only then do you move to the next part.*

## Quy tắc học quan trọng
*Important learning rule*

Bạn chỉ cần nhớ một chuỗi duy nhất.  
*You only need to remember one single chain.*

```text
Dữ liệu           / Raw data
→ Embedding       / Embedding
→ Vector          / Vector
→ Đo độ gần       / Measure closeness
→ Tìm Top-K       / Find Top-K
→ Index           / Index
→ ANN             / ANN
→ Database        / Database
→ Scale hệ thống  / Scale the system
```

Bạn có thể quên chuỗi này.  
*You may forget this chain.*

Bạn có thể bị rối.  
*You may get confused.*

Khi đó hãy quay về chuỗi này.  
*In that case, come back to this chain.*

---

# 1. Bản đồ kiến thức toàn khóa
*1. Knowledge map of the whole course*

Toàn bộ chủ đề Vector Search — tìm kiếm theo vector — có thể chia thành 8 chặng.  
*The whole Vector Search topic can be divided into 8 stages.*

| Chặng / Stage | Câu hỏi cần trả lời / Question to answer |
|---|---|
| 1. Vấn đề / Problem | Tại sao keyword search chưa đủ? / Why is keyword search not enough? |
| 2. Vector / Vector | Vector và embedding là gì? / What are vectors and embeddings? |
| 3. Similarity / Similarity | Máy tính biết hai dữ liệu giống nhau bằng cách nào? / How does a computer know two pieces of data are alike? |
| 4. Exact Search / Exact Search | Tìm vector gần nhất bằng cách đơn giản nhất ra sao? / How do you find the nearest vector in the simplest way? |
| 5. Embedding Pipeline / Embedding Pipeline | Vector thật được tạo và lưu thế nào? / How are real vectors created and stored? |
| 6. Database / Database | MongoDB và Cassandra tìm vector ra sao? / How do MongoDB and Cassandra search vectors? |
| 7. ANN và HNSW / ANN and HNSW | Tại sao phải tìm gần đúng? / Why must the search be approximate? |
| 8. System Design / System Design | Làm sao phục vụ hàng triệu hoặc hàng tỷ vector? / How do you serve millions or billions of vectors? |

Bạn chưa nên học HNSW, Cassandra SAI hoặc quantization.  
*You should not study HNSW, Cassandra SAI, or quantization yet.*

Trước hết bạn phải hiểu chắc chặng 1–5.  
*First you must firmly understand stages 1–5.*

---

# CHẶNG 1 — HIỂU VẤN ĐỀ TRƯỚC KHI HỌC CÔNG NGHỆ
*STAGE 1 — UNDERSTAND THE PROBLEM BEFORE LEARNING THE TECHNOLOGY*

## 1.1. Keyword search làm gì?
*1.1. What does keyword search do?*

Keyword search — tìm kiếm theo từ khóa — tìm dữ liệu dựa trên từ hoặc cụm từ.  
*Keyword search finds data based on words or phrases.*

Các từ này xuất hiện trong nội dung.  
*These words appear inside the content.*

Ví dụ người dùng tìm câu sau.  
*For example, a user searches for the text below.*

```text
laptop nhẹ pin lâu
```

Sản phẩm trong database — cơ sở dữ liệu — lại ghi câu sau.  
*The product in the database is written like this instead.*

```text
ultrabook 1.2kg, battery 18 hours
```

Hai nội dung có ý nghĩa gần giống nhau.  
*The two texts have almost the same meaning.*

Từ ngữ của chúng không giống nhau.  
*Their words are not the same.*

Keyword search có thể không tìm thấy.  
*Keyword search may find nothing.*

## 1.2. Vector search giải quyết điều gì?
*1.2. What does vector search solve?*

Vector search không chỉ so sánh chữ.  
*Vector search does not only compare words.*

Nó cố gắng so sánh **ý nghĩa**.  
*It tries to compare **meaning**.*

Ta muốn hệ thống hiểu điều sau.  
*We want the system to understand the following.*

```text
laptop nhẹ pin lâu
```

Câu trên gần nghĩa với câu sau.  
*The text above is close in meaning to the text below.*

```text
ultrabook 1.2kg, battery 18 hours
```

## 1.3. Câu cần thuộc
*1.3. Sentence to memorize*

> **Keyword search tìm chữ giống nhau.**  
> ***Keyword search looks for matching words.***
>
> **Vector search tìm ý nghĩa gần nhau.**  
> ***Vector search looks for close meaning.***

Đây là nền móng của toàn bộ khóa học.  
*This is the foundation of the whole course.*

## 1.4. Tự kiểm tra
*1.4. Self-check*

Bạn không nhìn tài liệu.  
*You do not look at the document.*

Hãy trả lời các câu hỏi sau.  
*Answer the following questions.*

1. Tại sao keyword search có thể thất bại?  
   *Why can keyword search fail?*

2. Vector search khác keyword search ở điểm nào?  
   *How is vector search different from keyword search?*

3. Cho một ví dụ về hai câu khác chữ.  
   *Give an example of two sentences with different words.*

   Hai câu đó phải gần nghĩa với nhau.  
   *Those two sentences must be close in meaning.*

---

# CHẶNG 2 — VECTOR VÀ EMBEDDING
*STAGE 2 — VECTOR AND EMBEDDING*

## 2.1. Mental model: Bản đồ ý nghĩa
*2.1. Mental model: a map of meaning*

Hãy tưởng tượng có một bản đồ rất lớn.  
*Imagine a very large map.*

Mỗi câu, ảnh, sản phẩm hoặc bài hát được đặt tại một vị trí trên bản đồ.  
*Each sentence, image, product, or song sits at one position on the map.*

Quy tắc như sau.  
*The rules are as follows.*

- Dữ liệu giống nhau về ý nghĩa nằm gần nhau.  
  *Data with similar meaning sits close together.*

- Dữ liệu khác nhau nằm xa nhau.  
  *Different data sits far apart.*

Ví dụ như sau.  
*Here is an example.*

```text
chó        gần cún con          / "chó" is near "cún con"
chó        gần mèo hơn ô tô     / "chó" is nearer to "mèo" than to "ô tô"
chó        xa xe tải            / "chó" is far from "xe tải"
```

## 2.2. Vector là gì?
*2.2. What is a vector?*

Vector — dãy số có thứ tự — là một danh sách số.  
*A vector is a list of numbers.*

Ví dụ như sau.  
*Here is an example.*

```python
[0.9, 0.1]
```

Ta có thể xem nó như một tọa độ.  
*We can view it as a coordinate.*

Vector hai chiều có hai số.  
*A two-dimensional vector has two numbers.*

Vector 1.536 chiều có 1.536 số.  
*A 1,536-dimensional vector has 1,536 numbers.*

## 2.3. Embedding là gì?
*2.3. What is an embedding?*

Embedding — vector mang ý nghĩa — là một vector.  
*An embedding is a vector.*

Một mô hình Machine Learning tạo ra vector này từ dữ liệu.  
*A Machine Learning model creates this vector from data.*

```text
"chó con"
→ embedding model
→ [0.12, -0.41, 0.83, ...]
```

Hãy phân biệt hai khái niệm sau.  
*Distinguish the following two concepts.*

- **Vector**: danh sách số.  
  ***Vector**: a list of numbers.*

- **Embedding**: vector mang ý nghĩa.  
  ***Embedding**: a vector that carries meaning.*

  Model sinh embedding này từ dữ liệu.  
  *A model generates this embedding from data.*

## 2.4. Dimension là gì?
*2.4. What is a dimension?*

Dimension — số chiều — là số lượng phần tử trong vector.  
*The dimension is the number of elements in a vector.*

```python
[0.9, 0.1]          # 2 dimensions
[0.1, 0.2, 0.3]     # 3 dimensions
```

Index nghĩa là chỉ mục.  
*"Index" means an index structure.*

Query nghĩa là câu truy vấn.  
*"Query" means a search request.*

Index, dữ liệu và query phải sử dụng cùng số chiều.  
*The index, the data, and the query must use the same number of dimensions.*

## 2.5. Nguyên tắc bắt buộc
*2.5. A mandatory rule*

> **Dữ liệu và câu truy vấn phải được embed bằng cùng một model.**  
> ***You must embed the data and the query with the same model.***

Lý do như sau.  
*The reason is as follows.*

Mỗi embedding model — mô hình sinh embedding — tạo ra một "bản đồ ý nghĩa" khác nhau.  
*Each embedding model creates a different "map of meaning".*

Bạn không nên so sánh trực tiếp vector từ hai model khác nhau.  
*You should not directly compare vectors from two different models.*

## 2.6. Câu cần thuộc
*2.6. Sentence to memorize*

```text
Dữ liệu thô         / Raw data
→ embedding model   / embedding model
→ embedding vector  / embedding vector
```

## 2.7. Tự kiểm tra
*2.7. Self-check*

1. Vector khác embedding thế nào?  
   *How does a vector differ from an embedding?*

2. Dimension là gì?  
   *What is a dimension?*

3. Vì sao query và data phải dùng cùng embedding model?  
   *Why must the query and the data use the same embedding model?*

---

# CHẶNG 3 — MÁY TÍNH ĐO ĐỘ GIỐNG NHAU THẾ NÀO?
*STAGE 3 — HOW DOES A COMPUTER MEASURE SIMILARITY?*

Bạn đã biến dữ liệu thành vector.  
*You have turned the data into vectors.*

Tiếp theo ta phải tìm vector gần nhất với vector truy vấn.  
*Next we must find the vector closest to the query vector.*

Có ba phép đo phổ biến.  
*There are three common measures.*

1. Cosine similarity — độ tương đồng cosin.  
   *Cosine similarity.*

2. Dot product.  
   *Dot product.*

3. Euclidean distance.  
   *Euclidean distance.*

Ở giai đoạn đầu, bạn chỉ cần hiểu chắc cosine similarity.  
*At the beginning, you only need to firmly understand cosine similarity.*

---

## 3.1. Cosine similarity
*3.1. Cosine similarity*

Cosine similarity đo góc giữa hai vector.  
*Cosine similarity measures the angle between two vectors.*

- Gần `1`: rất giống.  
  *Near `1`: very similar.*

- Gần `0`: ít liên quan.  
  *Near `0`: barely related.*

- Gần `-1`: ngược hướng.  
  *Near `-1`: opposite direction.*

Công thức như sau.  
*The formula is as follows.*

```text
cos(A, B) = (A · B) / (||A|| × ||B||)
```

Bạn chưa cần thuộc công thức ngay.  
*You do not need to memorize the formula right now.*

Trước tiên bạn chỉ cần nhớ câu sau.  
*First you only need to remember the sentence below.*

> **Cosine chủ yếu quan tâm hướng của vector.**  
> ***Cosine mainly cares about the direction of a vector.***

---

## 3.2. Ví dụ đơn giản
*3.2. A simple example*

Ta có dữ liệu ví dụ sau.  
*Here is some example data.*

```python
dog   = [0.9, 0.1]
cat   = [0.8, 0.2]
truck = [0.1, 0.9]

query = [0.85, 0.15]   # puppy
```

Query có hướng gần `dog` và `cat`.  
*The query points in a direction close to `dog` and `cat`.*

Query có hướng xa `truck`.  
*The query points in a direction far from `truck`.*

Kết quả có thể như sau.  
*The result may look like this.*

```text
dog   → 0.997
cat   → 0.981
truck → 0.281
```

Máy tính không thực sự "hiểu" như con người.  
*A computer does not really "understand" like a human.*

Nó biến ý nghĩa thành số.  
*It turns meaning into numbers.*

Sau đó nó dùng toán học để đo độ gần.  
*Then it uses math to measure closeness.*

---

## 3.3. Dot product
*3.3. Dot product*

Dot product nghĩa là tích vô hướng.  
*"Dot product" means the scalar product.*

Công thức như sau.  
*The formula is as follows.*

```text
A · B = A1×B1 + A2×B2 + ... + An×Bn
```

Bạn normalize — chuẩn hóa — vector về độ dài 1.  
*You normalize the vectors to length 1.*

Khi đó ta có kết quả sau.  
*In that case we get the following result.*

```text
dot product = cosine similarity
```

V��i người mới, dùng cosine thường dễ an toàn hơn.  
*For a beginner, using cosine is usually the safer choice.*

---

## 3.4. Euclidean distance
*3.4. Euclidean distance*

Euclidean distance là khoảng cách đường thẳng giữa hai điểm.  
*Euclidean distance is the straight-line distance between two points.*

Nó khác cosine ở điểm sau.  
*It differs from cosine in the following way.*

- Cosine càng lớn càng giống.  
  *A larger cosine means more similar.*

- Euclidean càng nhỏ càng giống.  
  *A smaller Euclidean distance means more similar.*

---

## 3.5. Code cosine similarity
*3.5. Code for cosine similarity*

```python
import numpy as np

def cosine_similarity(a, b):
    a = np.array(a, dtype=float)
    b = np.array(b, dtype=float)

    numerator = np.dot(a, b)
    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    return numerator / denominator
```

V� dụ như sau.  
*Here is an example.*

```python
query = [0.85, 0.15]
dog = [0.9, 0.1]

score = cosine_similarity(query, dog)
print(score)
```

---

## 3.6. Tự kiểm tra
*3.6. Self-check*

1. Cosine bằng 1 có ý nghĩa gì?  
   *What does a cosine of 1 mean?*

2. Euclidean lớn hay nhỏ thì giống nhau hơn?  
   *Does a large or a small Euclidean distance mean more similarity?*

3. Khi nào dot product bằng cosine?  
   *When does the dot product equal the cosine?*

---

# CHẶNG 4 — EXACT SEARCH: CÁCH TÌM ĐƠN GIẢN NHẤT
*STAGE 4 — EXACT SEARCH: THE SIMPLEST WAY TO SEARCH*

## 4.1. Bài toán Top-K
*4.1. The Top-K problem*

Ta có tình huống sau.  
*We have the following situation.*

- Một query vector.  
  *One query vector.*

- Nhiều vector trong database.  
  *Many vectors in the database.*

- Ta muốn lấy `k` vector gần nhất.  
  *We want to take the `k` nearest vectors.*

V� dụ như sau.  
*Here is an example.*

```text
Top-3 sản phẩm giống query nhất
```

## 4.2. Brute-force
*4.2. Brute-force*

Đây là cách đơn giản nhất.  
*This is the simplest way.*

1. Tính similarity giữa query và từng vector.  
   *Compute the similarity between the query and each vector.*

2. Sắp xếp theo score.  
   *Sort by score.*

3. Lấy `k` kết quả đầu tiên.  
   *Take the first `k` results.*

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
*4.3. A complete example*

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
*4.4. Why does brute-force not scale?*

Brute-force phải kiểm tra tất cả vector.  
*Brute-force must check every vector.*

Độ phức tạp gần đúng như sau.  
*The approximate complexity is as follows.*

```text
O(N × d)
```

Ý nghĩa các ký hiệu như sau.  
*The symbols mean the following.*

- `N`: số vector.  
  *`N`: the number of vectors.*

- `d`: số chiều.  
  *`d`: the number of dimensions.*

V��i 1.000 vector, brute-force có thể chấp nhận được.  
*With 1,000 vectors, brute-force is acceptable.*

V��i 1 tỷ vector, nó quá chậm cho truy vấn real-time.  
*With 1 billion vectors, it is too slow for real-time queries.*

## 4.5. Khái niệm cần nhớ
*4.5. Concepts to remember*

- **KNN / Exact Nearest Neighbor**: tìm chính xác.  
  ***KNN / Exact Nearest Neighbor**: finds the exact answer.*

- **Brute-force / Flat search**: quét toàn bộ dữ liệu.  
  ***Brute-force / Flat search**: scans the whole dataset.*

- **Top-K**: lấy `k` kết quả gần nhất.  
  ***Top-K**: takes the `k` nearest results.*

## 4.6. Tự kiểm tra
*4.6. Self-check*

1. Brute-force làm những bước nào?  
   *Which steps does brute-force perform?*

2. Tại sao kết quả brute-force là exact?  
   *Why is the brute-force result exact?*

3. Tại sao brute-force chậm khi N lớn?  
   *Why is brute-force slow for a large N?*

---

# CHẶNG 5 — PIPELINE VECTOR SEARCH HOÀN CHỈNH
*STAGE 5 — THE COMPLETE VECTOR SEARCH PIPELINE*

Đến đây bạn đã hiểu từng mảnh riêng lẻ.  
*By now you understand each separate piece.*

Bây giờ hãy nối chúng lại.  
*Now connect them together.*

## 5.1. Pipeline lúc nhập dữ liệu
*5.1. The pipeline at ingestion time*

```text
Dữ liệu thô                    / Raw data
→ embedding model              / embedding model
→ vector                       / vector
→ lưu vector cùng metadata     / store the vector with its metadata
→ build vector index           / build the vector index
```

V� dụ như sau.  
*Here is an example.*

```text
Tên: UltraBook X1                          / Name: UltraBook X1
Mô tả: 1.2kg laptop, 18h battery           / Description: 1.2kg laptop, 18h battery
Category: laptop                           / Category: laptop
Price: 1500                                / Price: 1500
Embedding: [0.013, -0.021, ...]            / Embedding: [0.013, -0.021, ...]
```

## 5.2. Pipeline lúc tìm kiếm
*5.2. The pipeline at search time*

```text
Câu hỏi người dùng             / The user question
→ cùng embedding model         / the same embedding model
→ query vector                 / query vector
→ vector database tìm Top-K    / the vector database finds the Top-K
→ trả về document              / return the documents
```

## 5.3. Metadata là gì?
*5.3. What is metadata?*

Metadata là dữ liệu mô tả đi kèm vector.  
*Metadata is descriptive data stored beside the vector.*

V� dụ như sau.  
*Here is an example.*

```json
{
  "name": "UltraBook X1",
  "category": "laptop",
  "price": 1500,
  "embedding": [0.013, -0.021]
}
```

Vector search thường kết hợp với filter — bộ lọc.  
*Vector search is often combined with a filter.*

```text
Tìm sản phẩm gần nghĩa nhất    / Find the closest product by meaning
NHƯNG chỉ lấy:                 / BUT keep only:
- category = laptop            / - category = laptop
- price < 2000                 / - price < 2000
```

## 5.4. Index để làm gì?
*5.4. What is an index for?*

Không có index, quá trình diễn ra như sau.  
*Without an index, the process runs as follows.*

```text
query → quét toàn bộ vector    / query → scan every vector
```

Có vector index, quá trình diễn ra như sau.  
*With a vector index, the process runs as follows.*

```text
query → dùng cấu trúc index → tìm nhanh một vùng ứng viên
query → use the index structure → quickly find a candidate region
```

Index không thay thế dữ liệu.  
*An index does not replace the data.*

Index là một cấu trúc phụ.  
*An index is an auxiliary structure.*

Cấu trúc này giúp truy vấn nhanh hơn.  
*This structure makes queries faster.*

## 5.5. Tự kiểm tra
*5.5. Self-check*

Hãy tự vẽ lại hai pipeline sau.  
*Draw the following two pipelines from memory.*

1. Pipeline nhập dữ liệu.  
   *The ingestion pipeline.*

2. Pipeline truy vấn.  
   *The query pipeline.*

Bạn chưa vẽ lại được từ trí nhớ.  
*You cannot draw them from memory yet.*

Khi đó bạn chưa nên học tiếp.  
*In that case you should not move on yet.*

---

# CHẶNG 6 — MONGODB VECTOR SEARCH
*STAGE 6 — MONGODB VECTOR SEARCH*

## 6.1. MongoDB lưu dữ liệu như thế nào?
*6.1. How does MongoDB store data?*

MongoDB lưu document.  
*MongoDB stores documents.*

Ta có thể để vector nằm cùng document vận hành.  
*We can keep the vector inside the operational document.*

```json
{
  "name": "UltraBook X1",
  "description": "1.2kg laptop, 18h battery",
  "category": "laptop",
  "price": 1500,
  "embedding": [0.013, -0.021, 0.005]
}
```

Cách này có các điểm mạnh sau.  
*This approach has the following strengths.*

- Vector và metadata nằm cùng nơi.  
  *The vector and the metadata live in the same place.*

- Bạn có thể làm semantic search — tìm kiếm theo ngữ nghĩa — kết hợp filter.  
  *You can run semantic search together with a filter.*

- Trong nhiều trường hợp bạn không cần đồng bộ sang một vector database riêng.  
  *In many cases you do not need to sync to a separate vector database.*

---

## 6.2. Tạo embedding
*6.2. Creating an embedding*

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

Điều cần nhớ như sau.  
*Here is what you must remember.*

```text
Model quyết định dimension.
The model decides the dimension.

Index phải khai báo đúng dimension đó.
The index must declare that same dimension.
```

---

## 6.3. Lưu document
*6.3. Storing the document*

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
*6.4. Creating the vector index*

Đây là một ví dụ cấu hình.  
*Here is a sample configuration.*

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

Bạn phải hiểu ba thuộc tính sau.  
*You must understand the following three properties.*

- `path`: field chứa vector.  
  *`path`: the field holding the vector.*

- `numDimensions`: số chiều.  
  *`numDimensions`: the number of dimensions.*

- `similarity`: phép đo độ giống.  
  *`similarity`: the similarity measure.*

---

## 6.5. Query bằng `$vectorSearch`
*6.5. Querying with `$vectorSearch`*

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
*6.6. Telling `limit` and `numCandidates` apart*

### `limit`
*`limit`*

`limit` là số kết quả cuối cùng trả về.  
*`limit` is the number of final results returned.*

```text
limit = 5
```

Dòng trên nghĩa là hệ thống trả về 5 document.  
*The line above means the system returns 5 documents.*

### `numCandidates`
*`numCandidates`*

`numCandidates` là số ứng viên.  
*`numCandidates` is the number of candidates.*

Thuật toán ANN khám phá các ứng viên này trước.  
*The ANN algorithm explores these candidates first.*

Sau đó thuật toán chọn ra kết quả cuối cùng.  
*Then the algorithm picks the final results.*

```text
numCandidates = 100
limit = 5
```

Cấu hình trên nghĩa là như sau.  
*The configuration above means the following.*

1. Xem xét khoảng 100 ứng viên.  
   *Examine about 100 candidates.*

2. Chọn ra 5 ứng viên tốt nhất.  
   *Pick the 5 best candidates.*

Quy luật như sau.  
*The rule is as follows.*

`numCandidates` cao cho recall — độ bao phủ kết quả đúng — tốt hơn.  
*A high `numCandidates` gives better recall.*

`numCandidates` cao làm truy vấn chậm hơn.  
*A high `numCandidates` makes the query slower.*

`numCandidates` thấp làm truy vấn nhanh hơn.  
*A low `numCandidates` makes the query faster.*

`numCandidates` thấp dễ bỏ sót kết quả.  
*A low `numCandidates` easily misses results.*

Ban đầu bạn có thể dùng quy tắc kinh nghiệm sau.  
*At first you can use the following rule of thumb.*

```text
numCandidates ≈ 10–20 × limit
```

Đây chỉ là điểm khởi đầu.  
*This is only a starting point.*

Đây không phải công thức tuyệt đối.  
*This is not an absolute formula.*

---

## 6.7. Ba lỗi MongoDB phổ biến
*6.7. Three common MongoDB mistakes*

### Lỗi 1: Sai dimension
*Mistake 1: wrong dimension*

```text
Model tạo 1536 chiều          / The model produces 1536 dimensions
Index khai báo 768 chiều      / The index declares 768 dimensions
```

Kết quả là một lỗi.  
*The result is an error.*

Một khả năng khác là hệ thống không hoạt động đúng.  
*Another possibility is a system that behaves incorrectly.*

### Lỗi 2: Query và data dùng khác model
*Mistake 2: the query and the data use different models*

Vector nằm trên hai không gian khác nhau.  
*The vectors live in two different spaces.*

Hệ thống có thể không crash.  
*The system may not crash.*

Hệ thống vẫn trả về dữ liệu rất tệ.  
*The system still returns very poor data.*

### Lỗi 3: `numCandidates` quá thấp
*Mistake 3: `numCandidates` is too low*

```text
numCandidates = limit
```

Thuật toán không có đủ không gian tìm kiếm.  
*The algorithm does not have enough search space.*

Recall giảm.  
*Recall drops.*

---

## 6.8. Bài tập
*6.8. Exercise*

Hãy viết lại một query MongoDB.  
*Rewrite a MongoDB query.*

- Tìm 3 laptop gần nghĩa với `"máy nhẹ cho sinh viên"`.  
  *Find the 3 laptops closest in meaning to `"máy nhẹ cho sinh viên"`.*

- Chỉ lấy sản phẩm giá dưới 1.500.  
  *Keep only products priced under 1,500.*

- Dùng `numCandidates = 50`.  
  *Use `numCandidates = 50`.*

---

# CHẶNG 7 — CASSANDRA VECTOR SEARCH
*STAGE 7 — CASSANDRA VECTOR SEARCH*

Trước tiên bạn phải hiểu MongoDB pipeline.  
*First you must understand the MongoDB pipeline.*

Sau đó bạn mới học phần này.  
*Only then do you study this part.*

Logic không thay đổi.  
*The logic does not change.*

```text
embedding → lưu vector → index → ANN query
embedding → store the vector → index → ANN query
```

Chỉ có cú pháp và kiến trúc database là khác.  
*Only the syntax and the database architecture differ.*

## 7.1. Tạo bảng
*7.1. Creating the table*

```sql
CREATE TABLE shop.products (
    id uuid PRIMARY KEY,
    name text,
    category text,
    embedding VECTOR<FLOAT, 1536>
);
```

Điểm cần nhớ như sau.  
*Here is the point to remember.*

```text
VECTOR<FLOAT, 1536>
```

Dòng trên nghĩa là một vector float.  
*The line above means a float vector.*

Vector này có đúng 1.536 chiều.  
*This vector has exactly 1,536 dimensions.*

---

## 7.2. Tạo SAI index
*7.2. Creating the SAI index*

```sql
CREATE INDEX ann_idx
ON shop.products(embedding)
USING 'sai'
WITH OPTIONS = {
    'similarity_function': 'cosine'
};
```

SAI là viết tắt của Storage-Attached Index.  
*SAI stands for Storage-Attached Index.*

Ở mức nhập môn, bạn chỉ cần hiểu hai câu sau.  
*At an introductory level, you only need to understand the two sentences below.*

> SAI là hạ tầng index của Cassandra.  
> *SAI is the index infrastructure of Cassandra.*
>
> Cassandra dùng nó để hỗ trợ truy vấn vector.  
> *Cassandra uses it to support vector queries.*

---

## 7.3. Query ANN
*7.3. The ANN query*

```sql
SELECT name, category
FROM shop.products
ORDER BY embedding ANN OF [0.011, -0.019, 0.006]
LIMIT 3;
```

Bạn phải nhớ cú pháp sau.  
*You must remember the following syntax.*

```text
ORDER BY vector_column ANN OF query_vector
LIMIT k
```

## 7.4. Lấy similarity score
*7.4. Getting the similarity score*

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
*7.5. Where do MongoDB and Cassandra differ?*

| Tiêu chí / Criterion | MongoDB | Cassandra |
|---|---|---|
| Data model / Data model | Document / Document | Wide-column / Wide-column |
| Vector query / Vector query | `$vectorSearch` | `ANN OF` |
| Index / Index | Atlas Vector Search | SAI |
| Điểm mạnh / Strength | Metadata + semantic search thuận tiện / Metadata plus semantic search are convenient | Scale ngang và high availability / Horizontal scale and high availability |
| Phù hợp / Best fit | Ứng dụng đang dùng MongoDB / Applications already on MongoDB | Hệ thống distributed, dữ liệu lớn / Distributed systems with large data |

## 7.6. Bài tập
*7.6. Exercise*

Hãy viết một câu CQL.  
*Write a CQL statement.*

- Tìm 5 sản phẩm gần query vector nhất.  
  *Find the 5 products nearest to the query vector.*

- Lấy thêm cosine score.  
  *Also return the cosine score.*

---

# CHẶNG 8 — TỪ EXACT KNN ĐẾN ANN
*STAGE 8 — FROM EXACT KNN TO ANN*

## 8.1. Vấn đề
*8.1. The problem*

Brute-force exact search hoạt động như sau.  
*Brute-force exact search works as follows.*

```text
Query                             / Query
→ so sánh với tất cả N vector     / → compare against all N vectors
```

Độ phức tạp như sau.  
*The complexity is as follows.*

```text
O(N × d)
```

N trở nên quá lớn.  
*N becomes too large.*

Khi đó bạn không thể giữ latency — độ trễ — thấp.  
*In that case you cannot keep latency low.*

## 8.2. ANN là gì?
*8.2. What is ANN?*

ANN là viết tắt của cụm sau.  
*ANN is short for the phrase below.*

```text
Approximate Nearest Neighbor
```

Nó tìm kết quả gần đúng.  
*It finds approximate results.*

Nó không đảm bảo chính xác tuyệt đối.  
*It does not guarantee absolute accuracy.*

Đổi lại, nó nhanh hơn rất nhiều.  
*In exchange, it is much faster.*

## 8.3. Recall là gì?
*8.3. What is recall?*

Recall đo số kết quả đúng của ANN.  
*Recall measures the number of correct results from ANN.*

Ta so sánh con số này với exact search.  
*We compare this number against exact search.*

V� dụ như sau.  
*Here is an example.*

- Exact Top-100 là đáp án chuẩn.  
  *The exact Top-100 is the reference answer.*

- ANN tìm trúng 97 kết quả.  
  *ANN hits 97 of those results.*

Khi đó ta có kết quả sau.  
*In that case we get the following result.*

```text
Recall = 97%
```

## 8.4. Trade-off quan trọng nhất
*8.4. The most important trade-off*

```text
Tìm rộng hơn        / Search wider
→ recall cao hơn    / → higher recall
→ chậm hơn          / → slower

Tìm hẹp hơn         / Search narrower
→ nhanh hơn         / → faster
→ recall thấp hơn   / → lower recall
```

Hãy xem các tham số sau.  
*Look at the following parameters.*

- `numCandidates`  
  *`numCandidates`*

- `efSearch`  
  *`efSearch`*

- `nprobe`  
  *`nprobe`*

Chúng đều là các "núm vặn" của trade-off này.  
*They are all "knobs" for this trade-off.*

## 8.5. Câu cần thuộc
*8.5. Sentence to memorize*

> **Exact 100% có thể bị timeout.**  
> ***A 100% exact search may time out.***
>
> **Kết quả đó có thể tệ hơn approximate 98% trong 20ms.**  
> ***That outcome may be worse than an approximate 98% in 20ms.***

---

# CHẶNG 9 — BA HỌ THUẬT TOÁN TÌM VECTOR
*STAGE 9 — THREE FAMILIES OF VECTOR SEARCH ALGORITHMS*

## 9.1. Flat / Brute-force
*9.1. Flat / Brute-force*

Cách hoạt động như sau.  
*It works as follows.*

```text
Quét tất cả vector      / Scan every vector
```

Ưu điểm như sau.  
*The advantages are as follows.*

- Nó chính xác.  
  *It is exact.*

- Nó đơn giản.  
  *It is simple.*

- Nó không cần build index phức tạp.  
  *It needs no complex index build.*

Nhược điểm như sau.  
*The drawback is as follows.*

- Nó chậm với dữ liệu lớn.  
  *It is slow on large data.*

Bạn dùng nó trong các trường hợp sau.  
*You use it in the following cases.*

- N nhỏ.  
  *N is small.*

- Sau một filter rất chặt.  
  *After a very strict filter.*

- Bạn cần ground truth để đo recall.  
  *You need ground truth for measuring recall.*

---

## 9.2. IVF
*9.2. IVF*

IVF chia vector thành nhiều cluster.  
*IVF splits the vectors into many clusters.*

```text
Toàn bộ vector      / All vectors
→ cluster 1         / → cluster 1
→ cluster 2         / → cluster 2
→ cluster 3         / → cluster 3
...                 / ...
```

Khi query, quá trình diễn ra như sau.  
*At query time, the process runs as follows.*

1. Tìm cluster gần query.  
   *Find the clusters near the query.*

2. Chỉ dò một số cluster.  
   *Probe only a few clusters.*

3. Không quét toàn bộ dữ liệu.  
   *Skip a full scan of the data.*

Tham số thường gặp như sau.  
*The common parameter is as follows.*

```text
nprobe
```

`nprobe` cao làm hệ thống dò nhiều cluster hơn.  
*A high `nprobe` makes the system probe more clusters.*

`nprobe` cao cho recall cao hơn.  
*A high `nprobe` gives higher recall.*

`nprobe` thấp làm truy vấn nhanh hơn.  
*A low `nprobe` makes the query faster.*

Mental model như sau.  
*The mental model is as follows.*

> IVF giống như cách tìm nhà.  
> *IVF is like looking for a house.*
>
> Bạn chọn đúng vài quận trước.  
> *You pick the right few districts first.*
>
> Bạn không đi khắp thành phố.  
> *You do not walk the whole city.*

---

## 9.3. HNSW
*9.3. HNSW*

HNSW là graph nhiều tầng.  
*HNSW is a multi-layer graph.*

Mental model như sau.  
*The mental model is as follows.*

```text
Tầng trên: đường cao tốc    / Top layer: highways
Tầng giữa: đường lớn        / Middle layer: main roads
Tầng dưới: đường nhỏ        / Bottom layer: small streets
```

Query bắt đầu từ tầng trên.  
*The query starts at the top layer.*

Sau đó quá trình diễn ra như sau.  
*Then the process runs as follows.*

1. Nhảy nhanh đến vùng gần query.  
   *Jump quickly to the region near the query.*

2. Đi xuống tầng thấp hơn.  
   *Move down to a lower layer.*

3. Tinh chỉnh kết quả.  
   *Refine the results.*

Nó không cần đi qua mọi node.  
*It does not need to visit every node.*

## 9.4. Các tham số HNSW
*9.4. The HNSW parameters*

### `M`
*`M`*

`M` là số lượng kết nối mỗi node giữ.  
*`M` is the number of connections each node keeps.*

- `M` cao cho graph dày hơn.  
  *A high `M` gives a denser graph.*

- Recall tốt hơn.  
  *Recall gets better.*

- Nó tốn RAM hơn.  
  *It uses more RAM.*

- Quá trình build lâu hơn.  
  *The build takes longer.*

### `efConstruction`
*`efConstruction`*

`efConstruction` là số lượng ứng viên xem xét lúc build graph.  
*`efConstruction` is the number of candidates examined during the graph build.*

- Giá trị cao cho graph tốt hơn.  
  *A high value gives a better graph.*

- Quá trình build lâu hơn.  
  *The build takes longer.*

### `efSearch`
*`efSearch`*

`efSearch` là số lượng ứng viên khám phá lúc query.  
*`efSearch` is the number of candidates explored at query time.*

- Giá trị cao cho recall cao hơn.  
  *A high value gives higher recall.*

- Query chậm hơn.  
  *The query gets slower.*

Trong MongoDB, `numCandidates` có vai trò gần với `efSearch`.  
*In MongoDB, `numCandidates` plays a role close to `efSearch`.*

---

## 9.5. So sánh ngắn
*9.5. A short comparison*

| Thuật toán / Algorithm | Chính xác / Accuracy | Tốc độ / Speed | RAM / RAM | Khi dùng / When to use |
|---|---:|---:|---:|---|
| Flat | 100% | Chậm / Slow | Thấp / Low | N nhỏ / N is small |
| IVF | Gần đúng / Approximate | Nhanh / Fast | Trung bình / Medium | Dữ liệu lớn, RAM hạn chế / Large data, limited RAM |
| HNSW | Gần đúng, recall cao / Approximate, high recall | Rất nhanh / Very fast | Cao / High | Low-latency search / Low-latency search |

---

# CHẶNG 10 — HIỂU HNSW BẰNG CODE ĐƠN GIẢN
*STAGE 10 — UNDERSTANDING HNSW THROUGH SIMPLE CODE*

Code dưới đây không phải HNSW production.  
*The code below is not production HNSW.*

Nó chỉ minh họa ý tưởng sau.  
*It only illustrates the following idea.*

```text
Không quét toàn bộ vector.
Do not scan every vector.

Chỉ đi qua các hàng xóm trong graph.
Only walk the neighbors in the graph.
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

Đây là điểm cần nhìn.  
*Here is the line to look at.*

```python
for neighbor_id in self.graph[node_id]:
```

Thuật toán chỉ mở rộng sang hàng xóm.  
*The algorithm only expands to neighbors.*

Nó không quét toàn bộ database.  
*It does not scan the whole database.*

---

# CHẶNG 11 — FILTER VÀ VECTOR SEARCH
*STAGE 11 — FILTERS AND VECTOR SEARCH*

## 11.1. Pre-filter
*11.1. Pre-filter*

Pre-filter lọc trước hoặc trong lúc ANN tìm kiếm.  
*A pre-filter filters before or during the ANN search.*

V� dụ như sau.  
*Here is an example.*

```text
Chỉ tìm trong category = laptop     / Search only inside category = laptop
```

Ưu điểm như sau.  
*The advantages are as follows.*

- Kết quả cuối đúng điều kiện.  
  *The final results match the condition.*

- Hệ thống không lãng phí Top-K cho dữ liệu không hợp lệ.  
  *The system wastes no Top-K slot on invalid data.*

## 11.2. Post-filter
*11.2. Post-filter*

ANN lấy kết quả trước.  
*ANN takes the results first.*

Sau đó hệ thống mới filter.  
*Only then does the system filter.*

V� dụ như sau.  
*Here is an example.*

1. ANN lấy Top-10.  
   *ANN takes the Top-10.*

2. Loại tất cả sản phẩm không phải laptop.  
   *Remove every product outside the laptop category.*

Tình huống sau có thể xảy ra.  
*The following situation can happen.*

```text
Top-10 ban đầu      / The initial Top-10
→ filter            / → filter
→ còn 0 kết quả     / → 0 results left
```

## 11.3. Filter quá chặt
*11.3. A filter that is too strict*

Mỗi tenant chỉ có vài trăm hoặc vài nghìn vector.  
*Each tenant has only a few hundred or a few thousand vectors.*

Khi đó HNSW có thể không còn lợi thế lớn.  
*In that case HNSW may lose its big advantage.*

Khi đó exact/flat search trên tập nhỏ có thể hợp lý hơn.  
*In that case exact or flat search on the small set can make more sense.*

## 11.4. Câu cần thuộc
*11.4. Sentence to memorize*

> **Filter đã cắt tập dữ liệu lớn thành một tập rất nhỏ.**  
> ***The filter has cut a large dataset down to a very small set.***
>
> **Khi đó bạn chưa chắc phải dùng ANN.**  
> ***In that case you may not need ANN at all.***

---

# CHẶNG 12 — SCALE HÀNG TRIỆU VÀ HÀNG TỶ VECTOR
*STAGE 12 — SCALING TO MILLIONS AND BILLIONS OF VECTORS*

## 12.1. Tính dung lượng một vector
*12.1. Computing the size of one vector*

Hãy xét một vector 1.536 chiều.  
*Consider a 1,536-dimensional vector.*

Mỗi phần tử float32 chiếm 4 byte.  
*Each float32 element takes 4 bytes.*

```text
1536 × 4 = 6144 byte
≈ 6 KB
```

Bây giờ hãy xét một tỷ vector.  
*Now consider one billion vectors.*

```text
6 KB × 1.000.000.000
≈ 6 TB
```

Đây mới chỉ là raw vectors.  
*This covers only the raw vectors.*

Con số này chưa tính các phần sau.  
*This number does not yet include the following parts.*

- Graph HNSW.  
  *The HNSW graph.*

- Metadata.  
  *Metadata.*

- Index overhead.  
  *Index overhead.*

- Replication.  
  *Replication.*

- Cache.  
  *Cache.*

## 12.2. Bottleneck chính
*12.2. The main bottleneck*

Ở quy mô lớn, vấn đề lớn thường nằm ở đây.  
*At large scale, the big problem usually sits here.*

```text
RAM và storage      / RAM and storage
```

V��n đề không chỉ là CPU.  
*The problem is not only the CPU.*

## 12.3. Quantization
*12.3. Quantization*

Quantization giảm độ chính xác số của vector.  
*Quantization lowers the numeric precision of a vector.*

Mục đích là tiết kiệm bộ nhớ.  
*The goal is saving memory.*

V� dụ như sau.  
*Here is an example.*

```text
float32 → int8
```

Mental model như sau.  
*The mental model is as follows.*

> Quantization giống việc nén ảnh.  
> *Quantization is like compressing an image.*
>
> Bạn mất một ít chi tiết.  
> *You lose a little detail.*
>
> Bạn giảm được rất nhiều dung lượng.  
> *You cut the size down a lot.*

Trade-off như sau.  
*The trade-off is as follows.*

- Hệ thống tốn ít RAM hơn.  
  *The system uses less RAM.*

- Hệ thống có thể nhanh hơn.  
  *The system can be faster.*

- Recall có thể giảm.  
  *Recall can drop.*

- Bạn có thể cần re-ranking hoặc rescoring.  
  *You may need re-ranking or rescoring.*

## 12.4. Sharding
*12.4. Sharding*

Sharding chia vector sang nhiều node.  
*Sharding splits the vectors across many nodes.*

```text
1 tỷ vector     / 1 billion vectors
→ shard 1       / → shard 1
→ shard 2       / → shard 2
→ shard 3       / → shard 3
→ ...           / → ...
```

Khi query, quá trình diễn ra như sau.  
*At query time, the process runs as follows.*

1. Gửi query đến các shard.  
   *Send the query to the shards.*

2. Mỗi shard trả Top-K cục bộ.  
   *Each shard returns a local Top-K.*

3. Hệ thống merge thành Top-K toàn cục.  
   *The system merges them into a global Top-K.*

## 12.5. Replication
*12.5. Replication*

Replication tạo nhiều bản sao.  
*Replication creates multiple copies.*

Mục đích như sau.  
*The goals are as follows.*

- High availability.  
  *High availability.*

- Chịu lỗi.  
  *Fault tolerance.*

- Tăng khả năng đọc.  
  *Higher read capacity.*

Replication cũng làm tăng chi phí bộ nhớ và storage.  
*Replication also raises memory and storage cost.*

---

# CHẶNG 13 — THIẾT KẾ MỘT HỆ THỐNG RAG
*STAGE 13 — DESIGNING A RAG SYSTEM*

## 13.1. RAG là gì?
*13.1. What is RAG?*

RAG là viết tắt của cụm sau.  
*RAG is short for the phrase below.*

```text
Retrieval-Augmented Generation
```

Mục tiêu như sau.  
*The goals are as follows.*

1. Tìm tài liệu liên quan.  
   *Find the relevant documents.*

2. Đưa tài liệu vào context của LLM.  
   *Put the documents into the context of the LLM.*

3. LLM trả lời dựa trên tài liệu đó.  
   *The LLM answers from those documents.*

## 13.2. Pipeline RAG cơ bản
*13.2. The basic RAG pipeline*

```text
Tài liệu              / Documents
→ chia chunk          / → split into chunks
→ embedding           / → embedding
→ vector database     / → vector database

Câu hỏi               / The question
→ embedding           / → embedding
→ vector search       / → vector search
→ Top-K chunks        / → Top-K chunks
→ prompt + context    / → prompt + context
→ LLM                 / → LLM
→ câu trả lời         / → the answer
```

## 13.3. Vector search không phải toàn bộ RAG
*13.3. Vector search is not the whole of RAG*

RAG còn phụ thuộc vào các yếu tố sau.  
*RAG also depends on the following factors.*

- Cách chunk tài liệu.  
  *The way you chunk the documents.*

- Metadata.  
  *Metadata.*

- Query rewriting.  
  *Query rewriting.*

- Hybrid search.  
  *Hybrid search.*

- Re-ranking.  
  *Re-ranking.*

- Prompt.  
  *The prompt.*

- Model.  
  *The model.*

- Evaluation.  
  *Evaluation.*

Vector search chỉ là tầng retrieval.  
*Vector search is only the retrieval layer.*

## 13.4. Các lỗi RAG thường gặp
*13.4. Common RAG mistakes*

### Khác embedding model
*Different embedding models*

Query và document nằm trên hai không gian khác nhau.  
*The query and the document live in two different spaces.*

### Chunk quá lớn
*Chunks that are too large*

Chunk chứa nhiều chủ đề.  
*The chunk contains many topics.*

Embedding bị loãng.  
*The embedding becomes diluted.*

### Chunk quá nhỏ
*Chunks that are too small*

Chunk thiếu context.  
*The chunk lacks context.*

LLM không có đủ thông tin để trả lời.  
*The LLM lacks enough information for an answer.*

### `numCandidates` thấp
*A low `numCandidates`*

Retriever bỏ sót tài liệu tốt.  
*The retriever misses good documents.*

### Chỉ dùng vector search
*Using vector search alone*

Một số query cần keyword chính xác, mã lỗi, tên class hoặc mã sản phẩm.  
*Some queries need an exact keyword, an error code, a class name, or a product code.*

Khi đó hybrid search có thể tốt hơn.  
*In that case hybrid search can be better.*

---

# CHẶNG 14 — MONGODB, CASSANDRA HAY VECTOR DATABASE?
*STAGE 14 — MONGODB, CASSANDRA, OR A VECTOR DATABASE?*

## 14.1. Dùng MongoDB khi
*14.1. Use MongoDB when*

- Hệ thống đã dùng MongoDB.  
  *The system already uses MongoDB.*

- Bạn muốn vector và operational data nằm cùng chỗ.  
  *You want the vectors and the operational data in the same place.*

- Bạn cần filter metadata linh hoạt.  
  *You need flexible metadata filtering.*

- Bạn muốn giảm số hệ thống phải vận hành.  
  *You want fewer systems to operate.*

## 14.2. Dùng Cassandra khi
*14.2. Use Cassandra when*

- Dữ liệu rất lớn.  
  *The data is very large.*

- Workload là write-heavy.  
  *The workload is write-heavy.*

- Bạn cần distributed và high availability.  
  *You need a distributed setup and high availability.*

- Team đã có kinh nghiệm Cassandra.  
  *The team already has Cassandra experience.*

## 14.3. Dùng pgvector khi
*14.3. Use pgvector when*

- Team đã dùng PostgreSQL.  
  *The team already uses PostgreSQL.*

- Quy mô vừa.  
  *The scale is moderate.*

- Bạn muốn hệ thống đơn giản.  
  *You want a simple system.*

- Bạn không muốn thêm database mới.  
  *You do not want to add a new database.*

## 14.4. Dùng vector database chuyên dụng khi
*14.4. Use a dedicated vector database when*

- Vector là workload chính.  
  *Vectors are the main workload.*

- Quy mô rất lớn.  
  *The scale is very large.*

- Yêu cầu latency và recall khắt khe.  
  *The latency and recall requirements are strict.*

- Bạn chấp nhận vận hành thêm một hệ thống.  
  *You accept operating one more system.*

## 14.5. Câu staff-level cần nhớ
*14.5. A staff-level sentence to remember*

> **Bạn không chọn database chỉ theo benchmark.**  
> ***You do not choose a database on benchmarks alone.***
>
> **Bạn phải tính cả dữ liệu hiện có, kỹ năng team, chi phí vận hành và độ phức tạp đồng bộ.**  
> ***You must also weigh the existing data, the team skills, the operating cost, and the sync complexity.***

---

# CHẶNG 15 — MONITORING VÀ EVALUATION
*STAGE 15 — MONITORING AND EVALUATION*

Bạn không thể kiểm tra một hệ thống vector search chỉ bằng cảm giác.  
*You cannot check a vector search system by feeling alone.*

## 15.1. Recall
*15.1. Recall*

Hãy đo ANN so với exact ground truth.  
*Measure ANN against the exact ground truth.*

## 15.2. Latency
*15.2. Latency*

Hãy theo dõi các chỉ số sau.  
*Track the following metrics.*

- p50.  
  *p50.*

- p95.  
  *p95.*

- p99.  
  *p99.*

p99 rất quan trọng.  
*p99 matters a lot.*

Lý do là nó phản ánh trải nghiệm của nhóm query chậm nhất.  
*The reason is its reflection of the slowest group of queries.*

## 15.3. Zero-result rate
*15.3. Zero-result rate*

Zero-result rate là tỷ lệ query không trả kết quả.  
*The zero-result rate is the share of queries with no results.*

Nguyên nhân có thể là các điều sau.  
*The causes can be the following.*

- Filter quá chặt.  
  *A filter that is too strict.*

- Index chưa đủ dữ liệu.  
  *An index without enough data.*

- Query embedding lỗi.  
  *A broken query embedding.*

- Post-filter.  
  *Post-filtering.*

- Dimension sai.  
  *A wrong dimension.*

## 15.4. Index memory
*15.4. Index memory*

Hãy theo dõi các chỉ số sau.  
*Track the following metrics.*

- Raw vector size.  
  *Raw vector size.*

- Graph size.  
  *Graph size.*

- Cache hit.  
  *Cache hits.*

- RAM pressure.  
  *RAM pressure.*

## 15.5. Embedding version
*15.5. Embedding version*

Hãy lưu version như sau.  
*Store the version like this.*

```json
{
  "embedding_model": "model-A",
  "embedding_version": "v1"
}
```

Khi đổi model, bạn nên làm các bước sau.  
*When changing the model, follow the steps below.*

1. Tạo vector version mới.  
   *Create a new vector version.*

2. Re-embed dần.  
   *Re-embed gradually.*

3. Build index mới.  
   *Build a new index.*

4. So sánh chất lượng.  
   *Compare the quality.*

5. Chuyển traffic.  
   *Switch the traffic.*

6. Xóa index cũ sau.  
   *Delete the old index afterwards.*

Bạn có thể thay model.  
*You may replace the model.*

Bạn không nên dùng lẫn vector cũ và vector mới.  
*You should not mix old vectors with new vectors.*

---

# CHẶNG 16 — THỨ TỰ HỌC ĐỀ XUẤT TRONG 14 NGÀY
*STAGE 16 — A SUGGESTED 14-DAY STUDY ORDER*

## Ngày 1
*Day 1*

Nội dung học như sau.  
*Here is what to study.*

- Keyword search và vector search.  
  *Keyword search and vector search.*

- Bản đồ ý nghĩa.  
  *The map of meaning.*

Mục tiêu như sau.  
*Here is the goal.*

Bạn tự giải thích được vector search.  
*You can explain vector search on your own.*

Bạn không dùng từ kỹ thuật.  
*You use no technical words.*

## Ngày 2
*Day 2*

Nội dung học như sau.  
*Here is what to study.*

- Vector.  
  *Vector.*

- Embedding.  
  *Embedding.*

- Dimension.  
  *Dimension.*

- Cùng embedding model.  
  *The same embedding model.*

Mục tiêu như sau.  
*Here is the goal.*

Bạn vẽ được pipeline `text → model → vector`.  
*You can draw the pipeline `text → model → vector`.*

## Ngày 3
*Day 3*

Nội dung học như sau.  
*Here is what to study.*

- Cosine.  
  *Cosine.*

- Dot product.  
  *Dot product.*

- Euclidean.  
  *Euclidean.*

Mục tiêu như sau.  
*Here is the goal.*

Bạn biết lúc nào score cao là tốt.  
*You know when a high score is good.*

Bạn biết lúc nào score thấp là tốt.  
*You know when a low score is good.*

## Ngày 4
*Day 4*

Nội dung học như sau.  
*Here is what to study.*

- Code cosine.  
  *Coding cosine.*

- Brute-force Top-K.  
  *Brute-force Top-K.*

Mục tiêu như sau.  
*Here is the goal.*

Bạn tự viết được hàm tìm Top-K.  
*You can write a Top-K function on your own.*

## Ngày 5
*Day 5*

Hãy ôn toàn bộ ngày 1–4.  
*Review all of days 1–4.*

Bạn không học thêm nội dung mới.  
*You study no new material.*

Hãy tự làm lại ví dụ `dog, cat, truck`.  
*Redo the `dog, cat, truck` example yourself.*

## Ngày 6
*Day 6*

Nội dung học như sau.  
*Here is what to study.*

- Embedding pipeline.  
  *The embedding pipeline.*

- Metadata.  
  *Metadata.*

- Vector index.  
  *The vector index.*

## Ngày 7
*Day 7*

Nội dung học MongoDB như sau.  
*Here is what to study about MongoDB.*

- Lưu embedding.  
  *Storing embeddings.*

- Tạo index.  
  *Creating the index.*

- `$vectorSearch`.  
  *`$vectorSearch`.*

## Ngày 8
*Day 8*

Nội dung ôn MongoDB như sau.  
*Here is what to review about MongoDB.*

- `limit`.  
  *`limit`.*

- `numCandidates`.  
  *`numCandidates`.*

- Filter.  
  *Filters.*

- Ba lỗi phổ biến.  
  *The three common mistakes.*

## Ngày 9
*Day 9*

Nội dung học Cassandra như sau.  
*Here is what to study about Cassandra.*

- `VECTOR<FLOAT, N>`.  
  *`VECTOR<FLOAT, N>`.*

- SAI.  
  *SAI.*

- `ANN OF`.  
  *`ANN OF`.*

## Ngày 10
*Day 10*

Nội dung học như sau.  
*Here is what to study.*

- KNN.  
  *KNN.*

- ANN.  
  *ANN.*

- Recall.  
  *Recall.*

- Trade-off speed–quality.  
  *The speed–quality trade-off.*

## Ngày 11
*Day 11*

Nội dung học như sau.  
*Here is what to study.*

- Flat.  
  *Flat.*

- IVF.  
  *IVF.*

- HNSW.  
  *HNSW.*

Bạn chỉ cần hiểu mental model.  
*You only need to understand the mental model.*

## Ngày 12
*Day 12*

Nội dung học như sau.  
*Here is what to study.*

- `M`.  
  *`M`.*

- `efConstruction`.  
  *`efConstruction`.*

- `efSearch`.  
  *`efSearch`.*

- Graph traversal.  
  *Graph traversal.*

## Ngày 13
*Day 13*

Nội dung học như sau.  
*Here is what to study.*

- RAM.  
  *RAM.*

- Quantization.  
  *Quantization.*

- Sharding.  
  *Sharding.*

- Replication.  
  *Replication.*

## Ngày 14
*Day 14*

Nội dung học như sau.  
*Here is what to study.*

- RAG.  
  *RAG.*

- Chọn database.  
  *Choosing a database.*

- Monitoring.  
  *Monitoring.*

- System design.  
  *System design.*

Sau ngày 14, hãy quay lại làm một project nhỏ.  
*After day 14, come back and build a small project.*

---

# CHẶNG 17 — PROJECT THỰC HÀNH NÊN LÀM
*STAGE 17 — PRACTICE PROJECTS WORTH DOING*

## Project 1: Vector Search không database
*Project 1: Vector Search without a database*

Dữ liệu như sau.  
*Here is the data.*

```python
documents = [
    "laptop nhẹ pin lâu",
    "máy gaming hiệu năng cao",
    "tai nghe chống ồn",
    "ultrabook 1.2kg dùng 18 giờ",
]
```

Yêu cầu như sau.  
*Here are the requirements.*

1. Tạo embedding cho từng câu.  
   *Create an embedding for each sentence.*

2. Nhập query.  
   *Take a query as input.*

3. Tính cosine với tất cả document.  
   *Compute the cosine against every document.*

4. Trả Top-3.  
   *Return the Top-3.*

Mục tiêu như sau.  
*Here is the goal.*

Bạn hiểu toàn bộ lõi vector search.  
*You understand the whole core of vector search.*

---

## Project 2: MongoDB Semantic Product Search
*Project 2: MongoDB Semantic Product Search*

Document như sau.  
*Here is the document.*

```json
{
  "name": "...",
  "description": "...",
  "category": "...",
  "price": 0,
  "embedding": []
}
```

Yêu cầu như sau.  
*Here are the requirements.*

1. Import 100 sản phẩm.  
   *Import 100 products.*

2. Embed description.  
   *Embed the description.*

3. Tạo vector index.  
   *Create the vector index.*

4. Search bằng câu tự nhiên.  
   *Search with a natural sentence.*

5. Filter theo category và price.  
   *Filter by category and price.*

6. Hiển thị score.  
   *Display the score.*

---

## Project 3: RAG nhỏ
*Project 3: A small RAG*

Nguồn dữ liệu như sau.  
*Here is the data source.*

- 10 file Markdown.  
  *10 Markdown files.*

- Chia thành chunks.  
  *Split them into chunks.*

- Tạo embedding.  
  *Create the embeddings.*

- Lưu MongoDB hoặc Cassandra.  
  *Store them in MongoDB or Cassandra.*

- Query Top-K.  
  *Query the Top-K.*

- Đưa chunks vào LLM.  
  *Feed the chunks into the LLM.*

Hãy thêm phần evaluation như sau.  
*Add an evaluation part as follows.*

- 20 câu hỏi.  
  *20 questions.*

- Ghi expected document.  
  *Record the expected document.*

- Đo Recall@5.  
  *Measure Recall@5.*

---

# CHẶNG 18 — CÂU HỎI TỰ KIỂM TRA TOÀN KHÓA
*STAGE 18 — SELF-CHECK QUESTIONS FOR THE WHOLE COURSE*

## Cấp 1 — Nền tảng
*Level 1 — Foundations*

1. Vector search giải quyết vấn đề gì?  
   *What problem does vector search solve?*

2. Embedding là gì?  
   *What is an embedding?*

3. Dimension là gì?  
   *What is a dimension?*

4. Cosine similarity đo điều gì?  
   *What does cosine similarity measure?*

5. Top-K là gì?  
   *What is Top-K?*

## Cấp 2 — Vận dụng
*Level 2 — Application*

1. Tại sao query và data phải dùng cùng embedding model?  
   *Why must the query and the data use the same embedding model?*

2. Tại sao cần vector index?  
   *Why do you need a vector index?*

3. `limit` khác `numCandidates` thế nào?  
   *How does `limit` differ from `numCandidates`?*

4. Cassandra dùng cú pháp nào để ANN search?  
   *Which syntax does Cassandra use for ANN search?*

5. Pre-filter khác post-filter thế nào?  
   *How does a pre-filter differ from a post-filter?*

## Cấp 3 — Chuyên sâu
*Level 3 — Advanced*

1. Vì sao brute-force là `O(N × d)`?  
   *Why is brute-force `O(N × d)`?*

2. ANN đánh đổi điều gì?  
   *What does ANN trade away?*

3. Recall là gì?  
   *What is recall?*

4. HNSW nhanh vì sao?  
   *Why is HNSW fast?*

5. `M`, `efConstruction`, `efSearch` ảnh hưởng thế nào?  
   *How do `M`, `efConstruction`, and `efSearch` affect the system?*

## Cấp 4 — System Design
*Level 4 — System Design*

1. Một tỷ vector 1.536 chiều cần bao nhiêu raw storage?  
   *How much raw storage do one billion 1,536-dimensional vectors need?*

2. Vì sao RAM là bottleneck?  
   *Why is RAM the bottleneck?*

3. Quantization giải quyết gì?  
   *What does quantization solve?*

4. Khi nào nên dùng MongoDB?  
   *When should you use MongoDB?*

5. Khi nào nên dùng Cassandra?  
   *When should you use Cassandra?*

6. Khi nào nên dùng vector database chuyên dụng?  
   *When should you use a dedicated vector database?*

7. Làm sao đổi embedding model an toàn?  
   *How do you change the embedding model safely?*

---

# CHẶNG 19 — CHEATSHEET MỘT TRANG
*STAGE 19 — ONE-PAGE CHEATSHEET*

```text
1. Keyword search khớp chữ.
   Keyword search matches words.

2. Vector search khớp ý nghĩa.
   Vector search matches meaning.

3. Embedding model biến dữ liệu thành vector.
   An embedding model turns data into vectors.

4. Query và data phải dùng cùng model.
   The query and the data must use the same model.

5. Cosine đo độ giống theo hướng.
   Cosine measures similarity by direction.

6. Brute-force quét toàn bộ vector.
   Brute-force scans every vector.

7. Exact KNN chính xác nhưng không scale.
   Exact KNN is accurate. It does not scale.

8. ANN nhanh hơn nhưng đánh đổi recall.
   ANN is faster. It trades away recall.

9. HNSW tìm trên graph nhiều tầng.
   HNSW searches on a multi-layer graph.

10. numCandidates/efSearch cao → recall cao, latency cao.
    A high numCandidates/efSearch gives high recall and high latency.

11. MongoDB dùng $vectorSearch.
    MongoDB uses $vectorSearch.

12. Cassandra dùng ORDER BY ... ANN OF.
    Cassandra uses ORDER BY ... ANN OF.

13. Filter nên được xử lý cẩn thận.
    Filters need careful handling.

14. Ở quy mô lớn, RAM là vấn đề lớn.
    At large scale, RAM is the big problem.

15. Quantization giảm bộ nhớ.
    Quantization reduces memory.

16. Sharding chia vector qua nhiều node.
    Sharding splits vectors across many nodes.

17. RAG dùng vector search để lấy context cho LLM.
    RAG uses vector search to fetch context for the LLM.

18. Đổi embedding model phải re-embed và re-index.
    Changing the embedding model requires re-embedding and re-indexing.
```

---

# CHẶNG 20 — PHƯƠNG PHÁP GHI NHỚ DÀNH CHO NGƯỜI HỌC CHẬM
*STAGE 20 — MEMORY METHODS FOR SLOW LEARNERS*

## 20.1. Không học thuộc câu dài
*20.1. Do not memorize long sentences*

Bạn chỉ học keyword.  
*You learn only the keywords.*

```text
Keyword → chữ                    / Keyword → words
Vector → nghĩa                   / Vector → meaning
Embedding → tọa độ               / Embedding → coordinates
Cosine → góc                     / Cosine → angle
Top-K → gần nhất                 / Top-K → the nearest
Brute-force → quét hết           / Brute-force → scan everything
ANN → gần đúng                   / ANN → approximate
HNSW → graph                     / HNSW → graph
Recall → tìm trúng bao nhiêu     / Recall → how many hits
Quantization → nén               / Quantization → compression
Sharding → chia                  / Sharding → splitting
RAG → tìm rồi mới hỏi LLM        / RAG → retrieve first, then ask the LLM
```

## 20.2. Dùng phương pháp "giải thích cho đứa trẻ 10 tuổi"
*20.2. Use the "explain it to a 10-year-old" method*

Đây là ví dụ giải thích HNSW.  
*Here is a sample explanation of HNSW.*

> Ta muốn tìm một ngôi nhà.  
> *We want to find a house.*
>
> Ta không đi từng con hẻm trong cả thành phố.  
> *We do not walk every alley in the whole city.*
>
> Ta đi đường cao tốc đến đúng khu vực.  
> *We take the highway to the right area.*
>
> Sau đó ta xuống đường lớn.  
> *Then we drop down to the main road.*
>
> Cuối cùng ta mới vào ngõ nhỏ.  
> *Finally we enter the small lane.*

Bạn nói được như vậy.  
*You can say it that way.*

Khi đó bạn đã hiểu.  
*In that case you have understood it.*

## 20.3. Ôn theo khoảng cách
*20.3. Spaced review*

Hãy ôn lại một chủ đề vào các mốc sau.  
*Review a topic at the following points.*

```text
Sau 1 ngày      / After 1 day
Sau 3 ngày      / After 3 days
Sau 7 ngày      / After 7 days
Sau 14 ngày     / After 14 days
Sau 30 ngày     / After 30 days
```

## 20.4. Mỗi phần phải có một output
*20.4. Every part must have an output*

Sau mỗi chặng, bạn bắt buộc tạo một output sau.  
*After each stage, you must create one of the outputs below.*

- Một đoạn giải thích 5 câu.  
  *A five-sentence explanation.*

- Một sơ đồ.  
  *A diagram.*

- Một ví dụ.  
  *An example.*

- Một đoạn code.  
  *A piece of code.*

- Năm flashcards.  
  *Five flashcards.*

Bạn chỉ đọc.  
*You only read.*

Bạn không tạo output.  
*You create no output.*

Khi đó bạn rất dễ quên.  
*In that case you forget very easily.*

---

# KẾT LUẬN
*CONCLUSION*

Bạn không cần hiểu ngay toàn bộ Vector Search.  
*You do not need to understand all of Vector Search at once.*

Hãy nhớ đúng thứ tự sau.  
*Remember exactly the following order.*

```text
Tại sao cần tìm theo ý nghĩa?
Why do we need to search by meaning?

→ Dữ liệu biến thành vector thế nào?
→ How does data turn into vectors?

→ Đo độ giống ra sao?
→ How do we measure similarity?

→ Tìm Top-K bằng brute-force thế nào?
→ How do we find the Top-K by brute-force?

→ Vì sao brute-force không scale?
→ Why does brute-force not scale?

→ ANN và HNSW giải quyết ra sao?
→ How do ANN and HNSW solve it?

→ MongoDB/Cassandra triển khai thế nào?
→ How do MongoDB and Cassandra implement it?

→ Scale, giám sát và vận hành ra sao?
→ How do we scale, monitor, and operate it?
```

Bạn học đúng chuỗi này.  
*You study in exactly this chain.*

Khi đó mỗi kiến thức mới đều có một "móc" để gắn vào kiến thức cũ.  
*In that case every new piece of knowledge has a "hook" for the old knowledge.*

Đó là cách học chậm.  
*That is the slow way to learn.*

Đó cũng là cách học chắc.  
*That is also the solid way to learn.*
