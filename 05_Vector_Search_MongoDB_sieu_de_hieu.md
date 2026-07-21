# Performing Vector Search trong MongoDB — Giáo trình SIÊU dễ hiểu
### Từ người chưa biết gì → tư duy Staff Engineer (code Node.js)

> **Nguồn chất liệu:** bài giảng *"Performing Vector Search in MongoDB"* — quy trình query 7 bước và toán tử `$vectorSearch`.
> **Bản này khác gì bản gốc:** viết **chậm hơn, dài hơn**, và **giải thích mọi thuật ngữ / từ tiếng Anh ngay lần đầu xuất hiện**, kèm ví dụ tính tay bằng số thật. Nếu bạn chưa từng nghe "vector", "embedding", "cosine similarity", "ANN"... thì đây là bản dành cho bạn.
> Những chỗ đào sâu vượt ngoài bài gốc được đánh dấu 🧩 **[Ngoài bài gốc]**. Thông tin kỹ thuật đã đối chiếu tài liệu MongoDB Atlas **giữa 2026**.

---

# Phần 0 — 🗺️ Bản đồ bài học (Overview)

**Nói một câu cho người chưa biết gì:** bài này dạy bạn cách **hỏi một cơ sở dữ liệu bằng "ý nghĩa" thay vì bằng "từ khoá"** — bạn đưa vào một câu mô tả (ví dụ "áo ấm mùa đông"), và nó trả về những món hàng *gần giống về ý nghĩa* nhất, kể cả khi món hàng đó không chứa đúng chữ "ấm" hay "mùa đông".

Nếu mấy từ như *cơ sở dữ liệu*, *vector*, *ý nghĩa được biến thành số* nghe còn lạ, thì hoàn toàn bình thường — **Phần 1 sẽ giải thích từng cái một, thật chậm**. Bạn chưa cần biết gì trước cả.

**Sau khi học xong, bạn sẽ làm được:**

- Viết một hàm hoàn chỉnh bằng Node.js tên `searchSimilarProducts(queryText)`: nhận vào một câu, tìm ra các sản phẩm giống nhất, in kết quả ra.
- Hiểu và tự tính được **cosine similarity** (độ giống giữa hai vector) bằng tay với số thật.
- Nắm được có **hai cách** làm vector search, và vì sao một cách "chạy được lúc học nhưng chết lúc lên production".
- Dùng đúng toán tử `$vectorSearch` của MongoDB và giải thích được nó khác cách thủ công ở đâu.
- Ở tầm staff: biết khi nào chấp nhận cách chậm mà chính xác, khi nào bắt buộc dùng cách nhanh mà gần đúng, và thiết kế được đường đi của một query chịu tải hàng nghìn người dùng.

**Mạch kiến thức đi từ dễ → khó:**

- 🟢 **Basic:** vector là gì → tìm "hàng xóm gần nhất" nghĩa là gì → 7 bước của một lần search → ví dụ tính tay.
- 🟡 **Intermediate:** viết đủ code 7 bước → **hai cách** làm (tự tính cosine, và `$vectorSearch`) → ngưỡng lọc → các lỗi hay gặp.
- 🔴 **Advanced:** đào xuống bên dưới — **brute-force O(N) so với ANN O(log N)**, thuật toán HNSW, độ phức tạp Big-O, các trường hợp biên.
- 🟣 **Staff:** đường đi của query ở quy mô 50 triệu sản phẩm, độ trễ, cách chỉnh ngưỡng theo kinh doanh, phương án dự phòng, và một câu hỏi system design mẫu.
- 🎯 **Cheatsheet** để ôn nhanh trước phỏng vấn.

---

# Phần 1 — 🟢 BASIC (Nền tảng)

Đây là phần được viết **chậm và dài nhất**. Mình sẽ không giả định bạn biết bất cứ điều gì trước đó.

## 1.1. Vấn đề thực tế trước (vì sao người ta cần thứ này)

Hãy tưởng tượng bạn là **nhà thiết kế thời trang**. Trong đầu bạn đang có hình ảnh một chiếc áo — kiểu dáng rộng, chất liệu mềm, cảm giác ấm áp — nhưng bạn **không tả nổi nó bằng một từ khoá chính xác nào**.

Bây giờ bạn vào cửa hàng online và gõ vào ô tìm kiếm. Ô tìm kiếm truyền thống hoạt động theo kiểu **keyword search** — *keyword* nghĩa đen là "từ khoá", và *search* là "tìm kiếm", nên **keyword search = tìm kiếm bằng cách so khớp từ khoá**. Bạn gõ "áo ấm", nó đi tìm những sản phẩm có chứa đúng chữ "áo" và chữ "ấm" trong tên hoặc mô tả.

Vấn đề: nếu một chiếc hoodie hoàn hảo cho bạn lại được nhà bán hàng đặt tên là "Winter Fleece Pullover" (không có chữ "áo", không có chữ "ấm"), thì keyword search **bỏ sót nó hoàn toàn**. Nó chỉ biết so chữ, không biết *ý nghĩa*.

Đây là nỗi đau cốt lõi: **con người tìm kiếm theo ý nghĩa, còn máy tính (theo cách cũ) chỉ so khớp chữ cái**. Ta cần một cách để máy hiểu rằng "áo ấm mùa đông" và "Winter Fleece Pullover" *nói về cùng một thứ*, dù không trùng chữ nào.

**Vector search** chính là liều thuốc cho nỗi đau đó. Nó tìm theo *ý nghĩa*, không theo *chữ*.

## 1.2. Analogy đời thường (dựng đầy đủ)

Hãy hình dung một **tấm bản đồ khổng lồ**. Nhưng thay vì đánh dấu các thành phố, tấm bản đồ này đánh dấu **các ý nghĩa**.

Trên tấm bản đồ ý nghĩa này, những khái niệm *gần nghĩa nhau* được đặt *gần nhau*. Ví dụ: điểm "áo ấm mùa đông", điểm "hoodie", điểm "áo len" nằm sát nhau thành một cụm. Còn điểm "giày thể thao" thì nằm ở một góc xa. Điểm "máy giặt" thì ở tận đầu kia bản đồ.

Bây giờ bạn đưa vào một câu mô tả. Hệ thống đặt câu đó lên bản đồ như một **cây kim ghim** vào một toạ độ. Rồi nó nhìn quanh cây kim: **những điểm nào nằm gần cây kim nhất?** Những điểm đó chính là các sản phẩm giống nhất với ý bạn muốn.

Chỗ khớp giữa analogy và kỹ thuật nằm ở đây: **"toạ độ trên bản đồ ý nghĩa" chính là cái mà kỹ thuật gọi là vector.** Và "tìm những điểm gần cây kim nhất" chính là **vector search**. Cả bài học này thực chất chỉ là: *biến câu hỏi thành một điểm trên bản đồ, rồi tìm các điểm gần nó nhất.*

Tấm bản đồ đời thường chỉ có 2 chiều (ngang – dọc). Bản đồ ý nghĩa thật thì có **hàng trăm chiều** — nghe đáng sợ, nhưng ý tưởng "gần nhau = giống nhau" thì y hệt. Ta sẽ quay lại chuyện "nhiều chiều" ở mục 1.4.

## 1.3. Định nghĩa & giải thích từng thuật ngữ

Giờ mình lấp từng "cái hố" thuật ngữ, theo đúng thứ tự bạn sẽ gặp chúng.

**Vector** (nghĩa đen: "đại lượng có hướng"). Ở đây, một vector đơn giản là **một dãy số**. Ví dụ `[0.8, 0.1, 0.3]` là một vector 3 số. Trên tấm bản đồ ở mục 1.2, dãy số này chính là *toạ độ* của một điểm. Bạn cứ hình dung vector = "địa chỉ bằng số" của một ý nghĩa.

**Dimension** (nghĩa đen: "chiều"). Số lượng số trong một vector gọi là số chiều. Vector `[0.8, 0.1, 0.3]` có **3 chiều**. Bản đồ giấy có 2 chiều (nên toạ độ là 2 số: ngang, dọc). Mô hình trong bài này tạo vector **512 chiều** — tức mỗi ý nghĩa được mô tả bằng 512 con số. Nhiều chiều để "gói" được nhiều sắc thái ý nghĩa hơn.

**Embedding** (nghĩa đen: "sự nhúng vào"). Đây là **quá trình biến một câu chữ (hoặc ảnh) thành một vector**, và cũng dùng để gọi luôn *chính cái vector kết quả đó*. Nói cách khác: embedding = "nhúng ý nghĩa của câu chữ vào trong một dãy số". Ví dụ, câu "áo thun cotton" được embedding thành `[0.03, -0.08, 0.51, ...]` gồm 512 số. Cứ hình dung embedding như một **tấm nhãn toạ độ** mà máy dán lên mỗi món hàng để biết đặt nó ở đâu trên bản đồ ý nghĩa.

**Embedding model** = **mô hình máy học** (một chương trình đã được huấn luyện) làm nhiệm vụ biến câu chữ thành vector. Bài này dùng một mô hình tên **USE**.

**USE** (viết tắt của **Universal Sentence Encoder** — "bộ mã hoá câu phổ quát"). Đây là một embedding model có sẵn của Google. Đưa một câu vào, nó trả ra một vector **512 chiều**. Chữ *encoder* nghĩa là "bộ mã hoá" — nó mã hoá ý nghĩa của câu thành số.

**Nearest neighbor** (nghĩa đen: "hàng xóm gần nhất"). Sau khi có vector của câu hỏi, việc tìm "các điểm gần nhất trên bản đồ" chính là bài toán tìm nearest neighbors — tìm những vector *hàng xóm* nằm gần vector câu hỏi nhất. Đây là tên gọi chính thức của việc ta đang làm.

**Vector search** = **tìm nearest neighbors của một vector query**. Gộp lại một câu: *biến query thành vector, rồi tìm các vector gần nó nhất*. Toàn bộ bài học xoay quanh đúng câu này.

**Query** (nghĩa đen: "câu truy vấn"). Là *cái bạn hỏi* — ở đây là câu mô tả bạn đưa vào để tìm kiếm, ví dụ "áo ấm mùa đông". **Query vector** = vector của câu hỏi đó sau khi embedding.

**Collection** (nghĩa đen: "bộ sưu tập"). Trong MongoDB, một collection là **một nhóm các bản ghi (document) cùng loại** — tương đương một "bảng" trong cơ sở dữ liệu truyền thống. Ví dụ collection `products` chứa tất cả các document sản phẩm. Mỗi document sản phẩm sẽ có một field chứa vector embedding của nó.

> Nếu bạn chưa quen MongoDB (collection, document, field), thì đó là nội dung của **bài trước** trong khoá; ở đây bạn chỉ cần nhớ: **collection = nhóm sản phẩm, mỗi sản phẩm có sẵn một vector embedding lưu trong đó.**

## 1.4. Đo "độ gần" thế nào? — Cosine similarity, giải thích cực chậm

Ta nói "tìm điểm gần nhất". Nhưng máy tính cần một **con số** để biết hai điểm gần hay xa. Con số đó là **cosine similarity**.

**Cosine similarity** (tạm dịch: "độ tương đồng cô-sin"). Nghe học thuật, nhưng ý tưởng rất đời: nó **đo hai vector có "chỉ về cùng một hướng" hay không**. Kết quả là một số trong khoảng từ `-1` đến `1`:

- Gần **1** → hai vector chỉ gần như *cùng hướng* → **rất giống nhau về ý nghĩa**.
- Gần **0** → hai vector *vuông góc* → chẳng liên quan gì nhau.
- Gần **-1** → hai vector chỉ *ngược hướng* → nghĩa trái ngược.

Vì sao lại đo "hướng" mà không đo "khoảng cách thẳng"? Vì trên bản đồ ý nghĩa, **hướng** đại diện cho *chủ đề/ý nghĩa*, còn *độ dài* của vector thường chỉ phản ánh cường độ, ít quan trọng hơn. Hai câu cùng nói về "áo ấm" sẽ chỉ về cùng một hướng dù câu này dài câu kia ngắn.

Công thức (mình sẽ giải thích từng ký hiệu ngay dưới):

```
cosine(A, B) = (A · B) / (‖A‖ × ‖B‖)
```

Bây giờ lấp từng ký hiệu:

**Dot product** — ký hiệu `A · B` (đọc là "A chấm B", nghĩa đen "tích vô hướng"). Đây là phép: **nhân từng cặp số ở cùng vị trí của hai vector, rồi cộng tất cả lại**. Chỉ vậy thôi. Ví dụ với hai vector 3 chiều `A = [1, 2, 3]` và `B = [4, 5, 6]`:

```
A · B = (1×4) + (2×5) + (3×6) = 4 + 10 + 18 = 32
```

**Norm** — ký hiệu `‖A‖` (đọc là "chuẩn của A", hay "độ dài của A"). Đây là **độ dài của vector**, tính bằng: bình phương từng số, cộng lại, rồi lấy căn bậc hai. Ví dụ:

```
‖A‖ = √(1² + 2² + 3²) = √(1 + 4 + 9) = √14 ≈ 3.742
```

Ghép lại, cosine similarity = (dot product của A và B) chia cho (độ dài A nhân độ dài B). Việc chia cho hai độ dài chính là bước "chuẩn hoá" để chỉ còn lại thông tin về *hướng*.

> 🧩 **[Ngoài bài gốc — một tin vui giúp bạn đỡ mệt]** Mô hình USE trả về vector đã **normalized** (nghĩa đen "đã chuẩn hoá") — tức độ dài của mọi vector nó tạo ra đều **xấp xỉ bằng 1**. Khi `‖A‖ ≈ 1` và `‖B‖ ≈ 1`, mẫu số `‖A‖ × ‖B‖ ≈ 1`, nên **cosine ≈ dot product**. Nghĩa là với USE, bạn thường chỉ cần tính dot product là đủ, khỏi chia. Ta sẽ tận dụng điều này ở phần code. (Nhưng nhớ: chỉ đúng *khi* mô hình có normalize — nếu không chắc thì cứ chia đủ.)

## 1.5. Ví dụ chạy tay (tính bằng số thật, từng bước)

Mình dùng vector **3 chiều** cho dễ tính tay (thực tế là 512 chiều, nhưng nguyên lý y hệt). Giả sử sau khi embedding, ta có:

- Query "áo ấm mùa đông" → `Q = [0.9, 0.1, 0.2]`
- Sản phẩm Hoodie → `H = [0.8, 0.2, 0.1]`
- Sản phẩm T-shirt → `T = [0.2, 0.9, 0.1]`
- Sản phẩm Giày → `G = [0.1, 0.1, 0.9]`

Giả sử cả 4 vector này đã normalized (độ dài ≈ 1), nên ta chỉ cần tính **dot product** để so.

**So Q với Hoodie:**
```
Q · H = (0.9×0.8) + (0.1×0.2) + (0.2×0.1)
      = 0.72     + 0.02     + 0.02
      = 0.76   → rất cao → rất giống ✅
```

**So Q với T-shirt:**
```
Q · T = (0.9×0.2) + (0.1×0.9) + (0.2×0.1)
      = 0.18     + 0.09     + 0.02
      = 0.29   → thấp → không giống mấy ❌
```

**So Q với Giày:**
```
Q · G = (0.9×0.1) + (0.1×0.1) + (0.2×0.9)
      = 0.09     + 0.01     + 0.18
      = 0.28   → thấp → không liên quan ❌
```

Xếp hạng theo điểm giảm dần: **Hoodie (0.76) > T-shirt (0.29) > Giày (0.28)**. Máy sẽ trả Hoodie lên đầu. Đúng trực giác — bạn tìm "áo ấm" thì hoodie phải đứng đầu.

Bạn vừa *tự tay* thực hiện một lần vector search. Toàn bộ phần còn lại của bài chỉ là: làm việc này bằng code, làm cho nó nhanh, và làm cho nó chịu được hàng triệu sản phẩm.

## 1.6. Bảy bước của một lần query (khung xương)

Bài giảng gói toàn bộ một lần search vào 7 bước. Mình liệt kê kèm giải thích ngắn để bạn thấy bức tranh tổng thể trước khi vào code:

```
1. Define function          → khai báo hàm searchSimilarProducts(queryText)
2. Connect to MongoDB       → mở kết nối tới database
3. Access db & collection   → trỏ vào đúng collection "products"
4. Generate query embedding → dùng USE biến câu hỏi thành query vector
5. Calculate similarity     → so query vector với vector các sản phẩm
6. Log similar products     → in ra kết quả (đã sắp theo độ giống)
7. Close connection         → đóng kết nối cho gọn gàng
```

**Bước 5 là trái tim** — và cũng là chỗ có *hai cách làm* rất khác nhau. Ta sẽ mổ xẻ ở Phần 2 và 3.

## 1.7. Code "hello world" (khung hàm query, Node.js)

Đây là phiên bản đơn giản nhất, dùng cách "xịn" (`$vectorSearch`) luôn cho gọn. Từng dòng quan trọng đều được chú thích bằng lời thường.

```javascript
// Nạp "driver" của MongoDB cho Node.js.
// "driver" nghĩa đen là "trình điều khiển" — là thư viện giúp code Node.js
// nói chuyện được với database MongoDB.
const { MongoClient } = require("mongodb");

// (1) DEFINE — khai báo hàm. "async" nghĩa là hàm này có các bước phải CHỜ
// (đợi network, đợi model...); "await" bên trong sẽ tạm dừng chờ kết quả.
async function searchSimilarProducts(queryText) {

  // (2) CONNECT — tạo một client (đối tượng đại diện cho kết nối) rồi mở kết nối.
  // process.env.MONGO_URI là chuỗi kết nối, lấy từ biến môi trường cho an toàn.
  const client = new MongoClient(process.env.MONGO_URI);
  await client.connect();  // await = chờ mở kết nối xong mới đi tiếp

  // (3) ACCESS — trỏ tới database "product_vector", rồi collection "products".
  const col = client.db("product_vector").collection("products");

  // (4) EMBED — biến câu hỏi thành query vector (hàm embedQuery viết ở Phần 2).
  const queryVec = await embedQuery(queryText);

  // (5) SEARCH — chạy "aggregation pipeline": một chuỗi bước xử lý dữ liệu.
  // $vectorSearch là bước tìm nearest neighbors bằng index (giải thích Phần 2-3).
  const results = await col.aggregate([
    { $vectorSearch: {
        index: "vector_index",   // tên của vector index đã tạo sẵn
        path: "embedding",       // field trong document chứa vector sản phẩm
        queryVector: queryVec,   // vector của câu hỏi
        numCandidates: 50,       // số ứng viên duyệt qua (giải thích Phần 3)
        limit: 5                 // chỉ lấy 5 kết quả giống nhất
    }},
    // $project = chọn field muốn giữ lại trong kết quả.
    // $meta:"vectorSearchScore" lấy ra điểm giống của mỗi kết quả.
    { $project: { name: 1, _id: 0, score: { $meta: "vectorSearchScore" } } }
  ]).toArray();  // .toArray() = thực sự CHẠY pipeline và gom kết quả thành mảng

  // (6) LOG — in kết quả ra màn hình.
  console.log(results);

  // (7) CLOSE — đóng kết nối.
  await client.close();
}
```

Nếu vài dòng ở bước 5 còn mờ (như `aggregate`, `$vectorSearch`, `numCandidates`), **đừng lo** — chúng được giải thích tường tận ngay Phần 2. Ở đây bạn chỉ cần thấy *hình dạng* của một hàm query hoàn chỉnh.

## 1.8. ✅ Self-check Basic

Tự trả lời (gợi ý đáp án ở cuối mỗi câu):

1. "Perform vector search" về bản chất là làm gì với query? *(Gợi ý: biến query thành ..., rồi tìm ... gần nhất.)*
2. Cosine similarity bằng 0.9 và bằng 0.1 — cái nào nghĩa là "giống hơn", vì sao? *(Gợi ý: càng gần 1 càng cùng hướng.)*
3. Vì sao với mô hình USE, ta thường chỉ cần tính dot product mà bỏ qua phần chia độ dài? *(Gợi ý: USE trả vector đã normalized nên ‖v‖ ≈ 1.)*

---

# Phần 2 — 🟡 INTERMEDIATE (Vận dụng) — Đủ 7 bước & hai cách làm

Từ đây, mình giả định bạn đã nắm chắc Phần 1: vector, embedding, cosine ≈ dot product, và ý tưởng "tìm hàng xóm gần nhất".

## 2.1. Bước 4 chi tiết — Generate query embedding bằng USE

Nhắc lại nguyên tắc sống còn: **query phải được embedding bằng ĐÚNG mô hình đã dùng lúc lưu dữ liệu.** Nếu sản phẩm được embedding bằng USE mà bạn lại embedding câu hỏi bằng một mô hình khác, thì hai vector nằm trên *hai tấm bản đồ khác nhau* — so sánh chúng là vô nghĩa, như so toạ độ Hà Nội với toạ độ trên bản đồ sao Hoả.

```javascript
// Nạp mô hình USE và backend chạy nó.
const use = require("@tensorflow-models/universal-sentence-encoder");
require("@tensorflow/tfjs-node");
// "@tensorflow/tfjs-node" là TensorFlow.js chạy trên Node.js — TensorFlow là
// thư viện máy học của Google; "tfjs" là bản JavaScript của nó; "-node" là bản
// chạy phía server (nhanh hơn bản chạy trong trình duyệt).

let _model = null;  // biến giữ mô hình sau khi tải, để KHÔNG tải lại mỗi lần

// Hàm lấy model: nếu chưa tải thì tải, tải rồi thì trả lại ngay.
async function getModel() {
  if (!_model) _model = await use.load();  // use.load() tải mô hình (chậm, ~vài giây)
  return _model;
}

// Hàm biến 1 câu text thành 1 vector 512 số.
async function embedQuery(text) {
  const model = await getModel();       // lấy model (đã cache)
  const t = await model.embed([text]);  // trả về một "tensor" kích thước [1, 512]
  // "tensor" = một khối số nhiều chiều (ở đây là ma trận 1 hàng × 512 cột).
  const vec = t.arraySync()[0];         // đổi tensor -> mảng JS thường; [0] lấy hàng đầu
  t.dispose();                          // 🧩 GIẢI PHÓNG bộ nhớ tensor (xem chú ý bên dưới)
  return vec;                           // -> mảng 512 số
}
```

> 🧩 **[Ngoài bài gốc — vì sao phải `dispose()`]** TensorFlow.js giữ các tensor trong một vùng nhớ đặc biệt (thường trên GPU/WebGL, hoặc vùng nhớ riêng của thư viện) mà **trình dọn rác tự động của JavaScript không đụng tới**. Nếu bạn tạo tensor mà không `dispose()`, chúng tích tụ dần → rò rỉ bộ nhớ (memory leak) → server chậm rồi sập. Với một query path chạy hàng nghìn lần/giây, quên `dispose()` là một trong những lỗi âm thầm giết chết production.

> 🧩 **[Ngoài bài gốc — vì sao cache model bằng `_model`]** `use.load()` mất vài giây và tốn RAM. Nếu bạn gọi nó *mỗi lần* có người search, mỗi query sẽ chờ vài giây và RAM phình liên tục. Nên ta tải **một lần**, giữ trong biến `_model`, rồi tái sử dụng — dân trong nghề gọi là "giữ model ấm" (keep the model warm).

## 2.2. CÁCH A — Tự tính cosine similarity bên trong aggregation pipeline

Trước hết, **aggregation pipeline là gì?** Dịch nghĩa: *aggregation* = "tổng hợp/gộp", *pipeline* = "đường ống". Đây là công cụ xử lý dữ liệu mạnh nhất của MongoDB: bạn xếp một **chuỗi các bước (stage)**, dữ liệu chảy qua từng bước như nước chảy qua đường ống — mỗi stage biến đổi dữ liệu rồi đẩy sang stage kế tiếp.

**Stage** (nghĩa đen "chặng/trạm") = một bước xử lý trong pipeline. Ví dụ một stage lọc bớt document, stage tiếp theo tính toán thêm field, stage sau nữa sắp xếp. Nếu bạn từng dùng dấu `|` (pipe) trong Unix/Linux để nối lệnh, thì đây là ý tưởng y hệt.

Ở CÁCH A, ta dùng pipeline để **tự tay tính cosine similarity cho TỪNG sản phẩm**, rồi lọc và sắp xếp. Vì USE đã normalized nên ta tính dot product là đủ.

```javascript
async function searchManual(queryText) {
  const client = new MongoClient(process.env.MONGO_URI);
  await client.connect();
  const col = client.db("product_vector").collection("products");
  const q = await embedQuery(queryText);  // q = mảng 512 số của câu hỏi

  const results = await col.aggregate([

    // STAGE 1: $addFields = thêm một field mới tên "score" vào mỗi document.
    // "score" chính là dot product giữa embedding của sản phẩm và q.
    { $addFields: {
        score: {
          // $reduce = "gộp dần" một mảng thành một giá trị duy nhất,
          // giống vòng lặp cộng dồn. Ở đây: cộng dồn a_i * b_i.
          $reduce: {
            // input = dãy chỉ số 0,1,2,...,511 (để đi qua từng chiều)
            input: { $range: [0, { $size: "$embedding" }] },
            initialValue: 0,           // bắt đầu tổng từ 0
            // in = việc làm ở mỗi bước: value = value + (embedding[i] * q[i])
            in: { $add: [ "$$value",
              { $multiply: [
                { $arrayElemAt: ["$embedding", "$$this"] },  // embedding[i]
                { $arrayElemAt: [q, "$$this"] }              // q[i]
              ] }
            ] }
          }
        }
    }},

    // STAGE 2: $match = giữ lại document có score vượt ngưỡng 0.7 (đủ giống).
    { $match: { score: { $gt: 0.7 } } },

    // STAGE 3: $sort = sắp xếp giảm dần theo score (giống nhất lên đầu).
    { $sort: { score: -1 } },

    // STAGE 4: $project = chỉ giữ lại name và score trong kết quả, bỏ _id.
    { $project: { name: 1, score: 1, _id: 0 } }

  ]).toArray();  // chạy pipeline, gom kết quả

  console.log(results);
  await client.close();
}
```

Vài ký hiệu lạ trong pipeline, giải thích nhanh: `$$value` là giá trị tổng đang cộng dồn trong `$reduce`; `$$this` là phần tử hiện tại (ở đây là chỉ số i); `$arrayElemAt` lấy phần tử ở vị trí i của một mảng; `$size` trả về độ dài mảng. Dấu `$` trước tên field (như `$embedding`) nghĩa là "lấy giá trị của field này trong document".

**Đặc điểm cốt lõi của CÁCH A** (nhớ kỹ, đây là điểm thi):

- Không cần vector index — chạy được ngay trên collection thường.
- Chính xác **100%** (gọi là *exact* — "chính xác tuyệt đối"), vì nó tính điểm cho *mọi* document, không bỏ sót cái nào.
- Nhưng vì tính cho **mọi** document, nó **quét toàn bộ collection** → tốc độ tỉ lệ thuận với số document → **chỉ hợp dataset nhỏ / học tập**. Với một triệu document là thảm hoạ. (Vì sao "thảm hoạ" thì Phần 3 mổ xẻ bằng Big-O.)

## 2.3. CÁCH B — Toán tử `$vectorSearch`

Đây là cách MongoDB làm sẵn cho bạn, được thiết kế để **nhanh ở quy mô lớn**.

```javascript
const results = await col.aggregate([

  // $vectorSearch PHẢI là stage ĐẦU TIÊN của pipeline.
  { $vectorSearch: {
      index: "vector_index",   // tên vector index đã tạo (bắt buộc phải có index)
      path: "embedding",       // field chứa vector trong mỗi document
      queryVector: q,          // vector của câu hỏi
      numCandidates: 50,       // số "ứng viên" mà thuật toán duyệt qua (mục 3.2)
      limit: 5                 // trả về 5 kết quả giống nhất
  }},

  // Lấy điểm giống ra qua $meta, đặt vào field "score".
  { $project: { name: 1, _id: 0, score: { $meta: "vectorSearchScore" } } }

]).toArray();
```

Điểm khác biệt lớn nhất so với CÁCH A: `$vectorSearch` **không** tính điểm cho mọi document. Nó dựa vào một **index** đặc biệt (loại HNSW — giải thích Phần 3) để **chỉ ghé thăm một số ít document gần query**, nhờ đó nhanh gấp bội. Đánh đổi: kết quả *gần đúng* chứ không tuyệt đối 100% (khái niệm *approximate*, mục 2.4).

**`$meta: "vectorSearchScore"`** — `$meta` nghĩa là "lấy dữ liệu phụ (metadata) mà stage sinh ra". Ở đây nó lấy điểm giống mà `$vectorSearch` tính cho mỗi kết quả. Bạn không tự tính score nữa — MongoDB đã tính sẵn.

## 2.4. So sánh hai cách (nhớ bảng này là hiểu nửa bài)

Trước bảng, hai từ cần lấp:

**Exact** = "chính xác tuyệt đối" — trả về đúng những hàng xóm gần nhất thật sự, không sai một cái. **Approximate** (viết tắt hay gặp: **ANN** = *Approximate Nearest Neighbor*, "hàng xóm gần nhất gần đúng") = chấp nhận sai sót nhỏ để đổi lấy tốc độ. Ngược lại, cách quét hết để chính xác tuyệt đối gọi là **KNN** / **exact KNN** / **brute-force** (mục 3.1).

| Tiêu chí | CÁCH A: cosine thủ công | CÁCH B: `$vectorSearch` |
|---|---|---|
| Cần vector index? | Không | **Có** (index HNSW) |
| Độ chính xác | Exact 100% | Approximate (recall cao, ~95–99%) |
| Độ phức tạp | **O(N)** — quét mọi document | **~O(log N)** — chỉ ghé vài ứng viên |
| Scale tới | Dataset nhỏ (vài nghìn) | Triệu → tỷ vector |
| Lọc ngưỡng | `$match score > 0.7` | `$match` trên `$meta` score, đặt SAU |
| Khi nào dùng | Học tập, N nhỏ, cần exact | Production, mặc định |

*(Ký hiệu O(N), O(log N), recall sẽ được giải thích đầy đủ ở Phần 3 — tạm hiểu O(N) = "chậm dần đều theo số lượng", O(log N) = "gần như không chậm thêm dù dữ liệu tăng khủng".)*

## 2.5. Ngưỡng similarity 0.7 nghĩa là gì?

**Threshold** (nghĩa đen "ngưỡng"). Con số 0.7 là **một cái chốt chặn chất lượng do bạn tự đặt**, không phải hằng số thần thánh. Nó nói: "chỉ giữ lại sản phẩm nào giống câu hỏi ít nhất 0.7 (trên thang cosine)". Sản phẩm nào điểm thấp hơn thì loại, coi như "không đủ giống".

Với CÁCH A, bạn lọc bằng `$match: { score: { $gt: 0.7 } }` như đã thấy. Với CÁCH B, làm tương tự nhưng phải đặt `$match` **sau** stage `$project` đã lấy score ra:

```javascript
// ... sau $vectorSearch và $project có "score" ...
{ $match: { score: { $gte: 0.7 } } }   // chỉ giữ kết quả >= 0.7
```

Chọn ngưỡng cao hay thấp là cả một nghệ thuật (đặt quá cao thì trả về rỗng, quá thấp thì lẫn rác) — bàn kỹ ở Phần 4.

## 2.6. ⚠️ Ba lỗi thường gặp

1. **Dùng CÁCH A ở production.** Lúc dev, collection chỉ vài chục document nên chạy mượt; lên production với hàng triệu document thì mỗi query quét toàn bộ → chậm khủng khiếp rồi treo. *Cách tránh:* dùng `$vectorSearch` khi N lớn.

2. **Đặt `$match` lọc ngưỡng TRƯỚC `$vectorSearch`.** `$vectorSearch` bắt buộc phải là **stage đầu tiên** của pipeline. Nếu bạn đặt một stage khác trước nó, MongoDB báo lỗi. Việc lọc theo score phải nằm ở stage *sau*, vì score chỉ tồn tại *sau khi* `$vectorSearch` chạy xong.

3. **Tạo `MongoClient` mới mỗi lần search.** Mỗi client mở một tập kết nối (gọi là **connection pool** — "bể kết nối", tập các đường kết nối dùng lại được). Nếu mỗi query tạo client mới, các bể kết nối chồng chất → cạn kiệt tài nguyên → độ trễ tăng vọt. *Cách tránh:* tạo **một** client dùng chung cho cả vòng đời ứng dụng (giống việc "giữ model ấm").

## 2.7. ✅ Self-check Intermediate

1. Hai cách "perform vector search" khác nhau ở điểm cốt lõi nào? *(Gợi ý: có/không dùng index → exact/approximate → O(N)/O(log N).)*
2. Vì sao CÁCH A không scale? *(Gợi ý: nó tính điểm cho MỌI document.)*
3. `$vectorSearch` phải đặt ở vị trí nào trong pipeline, và lọc theo ngưỡng score đặt ở đâu? *(Gợi ý: stage đầu tiên; lọc đặt sau.)*

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu)

Phần này nhìn xuống *bên dưới bề mặt*: vì sao một cách nhanh, một cách chậm, đo bằng ngôn ngữ toán học.

## 3.1. Trước hết: Big-O là gì? (lấp hố trước khi dùng)

**Big-O notation** (tạm dịch: "ký hiệu O lớn"). Đây là cách các kỹ sư mô tả **tốc độ của một thuật toán thay đổi thế nào khi dữ liệu lớn dần** — bỏ qua chi tiết vụn vặt, chỉ giữ xu hướng chính. `N` là số lượng dữ liệu (ở đây là số document).

- **O(N)** ("O của N", tuyến tính): thời gian *tỉ lệ thuận* với N. Gấp đôi dữ liệu → gấp đôi thời gian. Như việc đọc từng trang một quyển sách để tìm một từ.
- **O(log N)** ("O của log N", logarit): thời gian tăng *rất chậm* dù N tăng khủng. Gấp đôi dữ liệu chỉ thêm một chút xíu thời gian. Như tra từ điển: bạn lật vào giữa, biết cần đi trái hay phải, loại bỏ một nửa mỗi lần.

Con số cụ thể để thấy sự khác biệt kinh khủng: với N = 1.000.000, thì O(N) ≈ một triệu bước, còn O(log N) ≈ 20 bước. **Đó là lý do một cách "chết" còn cách kia "sống" ở quy mô lớn.**

## 3.2. Vì sao CÁCH A là brute-force

**Brute-force** (nghĩa đen "dùng sức mạnh thô") = giải bài toán bằng cách **thử hết mọi khả năng, không mẹo mực**. CÁCH A tính dot product cho **từng document một**, không bỏ sót, rồi sắp xếp tất cả. Đây đúng là **exact KNN / brute-force**.

Độ phức tạp của nó là **O(N·d)** mỗi query, trong đó N là số document và d là số chiều (ở đây d = 512). Vì sao có `d`? Vì mỗi lần tính dot product cho một document, ta phải nhân-cộng qua 512 chiều. Với N = 1 triệu và d = 512: **512 triệu phép nhân cho MỘT query**, cộng thêm chi phí `$sort` toàn bộ là O(N log N).

> 🧩 **[Ngoài bài gốc — chi tiết dễ bị bỏ qua]** Vì tính bên trong aggregation, MongoDB phải **materialize** (nghĩa đen "hiện thực hoá" — tính ra và lưu tạm) điểm số cho *mọi* document *trước khi* có thể `$match` hay `$sort`. Không có kiểu "thấy đủ tốt thì dừng sớm" (short-circuit). Nên nó chậm *tuyến tính* — thêm document nào là thêm chi phí document đó, không thoát được.

## 3.3. `$vectorSearch` làm khác thế nào? — Thuật toán HNSW

**HNSW** (viết tắt của **Hierarchical Navigable Small World** — tạm dịch "thế giới nhỏ có thể điều hướng, phân tầng"). Đây là thuật toán mà MongoDB Atlas dùng bên trong để làm ANN. Nghe rối, nên mình dựng analogy đầy đủ.

Hãy tưởng tượng bạn cần tìm một ngôi nhà trong một thành phố khổng lồ. Cách brute-force là gõ cửa *từng nhà một* — chết mệt. HNSW xây một hệ thống **nhiều tầng đường**:

- **Tầng trên cùng** chỉ có vài "đường cao tốc" nối các khu vực lớn với nhau — đi nhanh, nhảy được quãng xa.
- **Các tầng dưới** ngày càng chi tiết, nhiều đường nhỏ hơn.
- Bạn bắt đầu ở tầng cao tốc, phóng nhanh về gần khu vực đích, rồi *hạ xuống* các tầng chi tiết dần để tinh chỉnh, cho tới khi tới đúng con hẻm.

Chỗ khớp với kỹ thuật: mỗi "nhà" là một vector document; các "đường" là liên kết giữa những vector gần nhau; việc "phóng từ cao tốc xuống hẻm" giúp bạn tới vùng hàng xóm của query mà **chỉ ghé thăm một số ít node**, thay vì mọi node. Nhờ đó độ phức tạp còn khoảng **O(log N)**.

Cái giá phải trả: kết quả là **approximate** — thỉnh thoảng "đường tắt" bỏ lỡ một hàng xóm thật sự gần. Mức bỏ lỡ này đo bằng **recall**.

**Recall** (nghĩa đen "khả năng gọi lại/nhớ lại") = **tỉ lệ hàng xóm đúng mà thuật toán tìm được, so với tập đúng thật sự**. Recall 95% nghĩa là: trong 100 hàng xóm đáng lẽ phải trả về, nó bắt được 95, bỏ lỡ 5. Với đa số ứng dụng (gợi ý sản phẩm, tìm kiếm ngữ nghĩa), bỏ lỡ vài kết quả trong hàng triệu là hoàn toàn chấp nhận được — đổi lại tốc độ nhanh gấp hàng nghìn lần.

**`numCandidates`** ("số ứng viên") là cái núm điều khiển đánh đổi recall ↔ tốc độ: nó bảo HNSW "hãy khám phá bao nhiêu node ứng viên trước khi chốt". Đặt cao → duyệt nhiều node hơn → recall cao hơn nhưng chậm hơn một chút. Quy tắc kinh nghiệm: `numCandidates ≈ 10–20 lần limit`. 🧩 Theo tài liệu MongoDB giữa 2026, đặt `numCandidates ≈ 20 × limit` thường đạt recall ~90%+; nếu có pre-filter (lọc trước theo brand/giá) thì nên đặt cao hơn.

## 3.4. Bảng Big-O đối chiếu

| Thao tác | CÁCH A (brute-force) | CÁCH B (`$vectorSearch` / HNSW) |
|---|---|---|
| Tính similarity | O(N·d) — mọi document | ~O(log N · d) — chỉ trên ứng viên |
| Sắp xếp | O(N log N) — toàn bộ | Chỉ trên ~numCandidates (rất nhỏ) |
| RAM cho graph HNSW | Không cần | Cần (đồ thị HNSW phải nằm trong RAM) |
| Recall (độ đầy đủ) | 100% | ~95–99% (tuỳ numCandidates) |

## 3.5. USE normalized → dot product là đủ (nói lại cho chắc)

Đã nêu ở Phần 1, nhắc lại ở tầng sâu: USE trả vector **xấp xỉ normalized** (`‖v‖ ≈ 1`). Khi đó công thức `cos(A,B) = A·B / (‖A‖·‖B‖)` rút gọn thành `≈ A·B`. Nên CÁCH A có thể *bỏ* phần chia độ dài mà thứ hạng kết quả *vẫn đúng* → nhanh hơn một chút.

> 🧩 **[Cảnh báo edge case]** Điều này **chỉ đúng khi mô hình thật sự normalize**. Nếu bạn đổi sang một mô hình khác không normalize, mà vẫn bỏ phần chia độ dài, thì điểm số sẽ *sai lệch* — một vector dài bất thường có thể "thắng" chỉ vì nó dài, chứ không phải vì cùng hướng. Không chắc thì cứ chia đủ chuẩn.

## 3.6. Khi nào brute-force (CÁCH A) lại HỢP LÝ?

Đừng vội coi CÁCH A là "sai". Nó đúng trong vài tình huống:

- **N nhỏ** (vài nghìn document): O(N) vẫn nhanh, và bạn khỏi phải tạo/duy trì index cho mệt.
- **Cần exact 100%**: một số bài toán tuân thủ (compliance) không chấp nhận bỏ lỡ dù chỉ một kết quả.
- **Sau khi pre-filter chặt**: nếu bạn đã lọc trước xuống một tập nhỏ (ví dụ chỉ còn sản phẩm của một thương hiệu), thì tính exact trên phần còn lại là rẻ.

> 🧩 **[Ngoài bài gốc — dùng ENN thay vì tự viết `$reduce`]** MongoDB Atlas có sẵn chế độ **ENN** (**Exact Nearest Neighbor** — "hàng xóm gần nhất chính xác") ngay trong `$vectorSearch`, bật bằng `exact: true`. Nó cho kết quả chính xác 100% *mà không cần bạn tự viết công thức dot product bằng `$reduce`*. Theo tài liệu giữa 2026, ENN giữ độ trễ dư 1 giây cho tập ≤ 10.000 vector (hoặc sau khi filter thu về ≤ 10.000). Nên trong thực tế: cần exact → dùng `exact: true`, đừng tự tính tay như CÁCH A trừ khi mục đích là *học* cơ chế.

```javascript
// Cần chính xác tuyệt đối trên tập nhỏ? Bật ENN — gọn hơn tự viết $reduce nhiều.
{ $vectorSearch: {
    index: "vector_index", path: "embedding",
    queryVector: q, exact: true, limit: 10   // exact:true => ENN, KHÔNG cần numCandidates
}}
```

## 3.7. ⚠️ Edge case (trường hợp biên)

**Edge case** (nghĩa đen "trường hợp ở rìa") = những tình huống *hiếm hoặc cực đoan* dễ làm code hỏng nếu bạn chỉ nghĩ tới trường hợp bình thường. Vài cái quan trọng:

- **Collection rỗng hoặc document chưa có embedding:** query trả về rỗng mà *không báo lỗi rõ ràng*, dễ tưởng nhầm là "không có sản phẩm giống". *Cách xử:* kiểm tra dữ liệu đầu vào và log số document có embedding.
- **Query vector khác số chiều với data** (do lỡ đổi mô hình giữa chừng): CÁCH B báo lỗi dimension (lệch chiều); CÁCH A cho ra điểm rác. *Cách xử:* cố định một mô hình, ghi rõ số chiều trong index.
- **Ngưỡng 0.7 cho ra 0 kết quả:** với một số mô hình, phân bố điểm khác nhau, nên 0.7 có thể quá chặt. *Cách xử:* đo phân bố score thực tế rồi chỉnh ngưỡng (Phần 4).
- **`$sort` không giới hạn trên N lớn ở CÁCH A:** sắp xếp cả triệu document tốn RAM, có thể tràn ra đĩa (spill to disk) làm chậm thêm. *Cách xử:* thêm `$limit` sớm, hoặc bỏ hẳn CÁCH A ở scale lớn.

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống & lãnh đạo kỹ thuật)

Đây là phần phân biệt một senior engineer (giỏi code) với một staff engineer (thiết kế được cả hệ thống và giải thích được cho tổ chức).

## 4.1. Đường đi của query ở quy mô lớn (query path)

Mỗi lần search, độ trễ (latency) tổng gồm **hai phần cộng lại**:

- **Embed query:** biến câu hỏi thành vector bằng USE. Chạy cục bộ (local), không qua mạng, nên thường ~10–50 mili-giây.
- **Search:** tìm hàng xóm. CÁCH B (`$vectorSearch`) ~10–50 mili-giây và *gần như không tăng* dù data lớn; CÁCH A tăng *tuyến tính* theo N → ở scale lớn là không dùng được.

Tư duy staff cho query path chịu tải:

- **Không bao giờ dùng CÁCH A cho collection lớn.** Nó là công cụ dạy học / cho N nhỏ. Ở production mặc định là `$vectorSearch`.
- **Cache query embedding** cho các câu hỏi phổ biến. *Cache* nghĩa là "lưu lại kết quả đã tính để lần sau khỏi tính lại". Nhiều người dùng gõ cùng một câu ("áo khoác nam") → tính embedding một lần, lưu lại, lần sau lấy ngay → bỏ hẳn bước embed.
- **Giữ model ấm.** Đừng `use.load()` mỗi request (tải lại model = độ trễ khủng và tốn RAM). Tải một lần lúc khởi động server.
- **Reuse MongoClient** (một client dùng chung cả app, tận dụng connection pool sẵn).

## 4.2. Chỉnh ngưỡng similarity — đây là quyết định SẢN PHẨM, không phải kỹ thuật thuần

Con số 0.7 ảnh hưởng trực tiếp tới hai đại lượng mà người dùng *cảm nhận được*:

**Precision** (nghĩa đen "độ chính xác") = trong những kết quả trả về, bao nhiêu phần trăm *thật sự đúng ý*. Precision cao = ít rác. **Recall** (đã học ở Phần 3) = trong những thứ đáng lẽ đúng, bắt được bao nhiêu. Hai đại lượng này thường *đánh đổi* nhau:

- **Ngưỡng cao** (ví dụ 0.85) → ít kết quả nhưng rất đúng (precision cao, recall thấp). Rủi ro: nhiều query trả về **rỗng** → người dùng thấy trang trắng → thất vọng.
- **Ngưỡng thấp** (ví dụ 0.5) → nhiều kết quả nhưng lẫn rác (recall cao, precision thấp).

**Điều một staff làm** (khác người mới): *không* cắm 0.7 chỉ vì thấy trong tutorial. Thay vào đó: **đo phân bố điểm số trên traffic thật** (traffic = lưu lượng người dùng thực), rồi **A/B test** các ngưỡng khác nhau theo *chỉ số kinh doanh* (tỉ lệ click, tỉ lệ mua hàng). *A/B test* = thử nghiệm chia đôi: nhóm A thấy ngưỡng này, nhóm B thấy ngưỡng kia, xem nhóm nào mua nhiều hơn.

## 4.3. Độ tin cậy & phương án dự phòng (reliability & fallback)

**Fallback** (nghĩa đen "phương án lùi về") = kế hoạch B khi hệ thống chính hỏng. Ở tầm staff, bạn phải luôn có fallback:

- **Model tải lỗi / hết RAM** (thường do quên `dispose()` gây rò rỉ): query path sập. *Fallback:* health check định kỳ; khi vector search chết, tự chuyển sang **keyword search** cũ (dùng toán tử `$search` của MongoDB) để người dùng vẫn tìm được, dù kém thông minh hơn.
- **Vector service chậm/lỗi tạm thời:** trả kết quả cũ từ cache, hoặc lùi về kiểu duyệt theo danh mục (category-browse).
- **Recall trôi (drift)** theo thời gian: khi collection phình to mà `numCandidates` vẫn để cũ, recall có thể tụt dần. *Xử:* đo recall offline định kỳ; nếu tụt thì tăng `numCandidates` hoặc xây lại index.

## 4.4. Giám sát (monitoring) cho query path

Những chỉ số một staff bắt buộc theo dõi:

- **p50 / p95 / p99 latency**, tách riêng phần *embed* và phần *search*. (p99 = "độ trễ mà 99% request nhanh hơn nó" — chính 1% chậm nhất này mới giết trải nghiệm, không phải trung bình.)
- **Tỉ lệ query trả về 0 kết quả** — dấu hiệu ngưỡng quá chặt hoặc data thiếu.
- **Recall đo offline** định kỳ.
- **Tỉ lệ cache hit** của query embedding (bao nhiêu % query lấy được từ cache).
- **Bộ nhớ TensorFlow.js** (`tf.memory()`) — để bắt sớm rò rỉ tensor.
- **QPS** (Queries Per Second — số query mỗi giây) — để biết tải thực tế.

## 4.5. Tối ưu ở quy mô 50 triệu vector 🧩

> 🧩 **[Ngoài bài gốc — kiến thức vận hành thực chiến]**

- **Quantization** (nghĩa đen "lượng tử hoá") = nén mỗi số trong vector xuống ít bit hơn để tiết kiệm RAM. Theo tài liệu MongoDB giữa 2026: *scalar quantization* (nén xuống int8) cắt ~75% RAM; *binary quantization* (nén xuống 1 bit) cắt tới ~97% RAM, có bước "chấm điểm lại" (rescoring) để bù độ chính xác. Ở 50 triệu vector 512 chiều, đây là thứ quyết định "vector có vừa RAM không" — mà "vừa RAM hay không" chính là bottleneck số một (bottleneck = "điểm nghẽn", chỗ chậm nhất kìm cả hệ thống).
- **Search Nodes** = loại node chuyên xử lý vector search, tách riêng khỏi node lo dữ liệu vận hành. Tách ra giúp một bên tải nặng không kéo bên kia chậm; tài liệu ghi cải thiện độ trễ tới ~60%.
- **Pre-filter** trước khi vector search: nếu người dùng đã chọn "chỉ áo nam, giá < 500k", hãy lọc trước rồi mới search trên phần còn lại → nhanh hơn và đúng hơn.

## 4.6. Ảnh hưởng tổ chức

**Giải thích cho người không kỹ thuật** (stakeholder — người liên quan như sếp, phòng kinh doanh): tránh nói "HNSW, embedding, dot product". Thay vào đó gắn với kết quả kinh doanh:

> *"Khách mô tả mơ hồ hoặc đưa một tấm ảnh, hệ thống vẫn trả về đúng thứ họ muốn — nhờ vậy họ tìm ra hàng nhanh hơn và mua nhiều hơn. Ta còn có một 'núm vặn độ khắt khe' để cân giữa 'ít mà đúng' và 'nhiều mà rộng', và ta chỉnh núm đó dựa trên số liệu mua hàng thật."*

**Chi phí ẩn cần nêu ra:** giữ model ấm tốn RAM; cache tốn hạ tầng; chỉnh ngưỡng theo mùa/chiến dịch tốn công người. Và quyết định lớn nhất — **exact (brute-force/ENN) hay approximate (ANN)** — thực chất là quyết định về *SLA + chi phí + độ chính xác*, staff phải nêu rõ đánh đổi cho stakeholder chứ không âm thầm chọn. (*SLA* = Service Level Agreement — cam kết mức dịch vụ, ví dụ "99% query trả về dưới 150ms".)

## 4.7. 📐 Câu hỏi system design mẫu + hướng trả lời staff

> **"Thiết kế 'visual similarity search' (tìm sản phẩm giống nhau bằng hình ảnh/mô tả) cho một nền tảng thời trang: 50 triệu sản phẩm, trả kết quả dưới 150ms, và cho phép người dùng tự chỉnh 'độ giống tối thiểu'."**

Khung trả lời staff theo 5 bước (clarify → data → index → scale → trade-off):

1. **Clarify (làm rõ trước khi thiết kế):** Query bằng ảnh, text, hay cả hai? 50 triệu cố định hay còn tăng? Có cần lọc trước theo brand/giá/size không? "Độ giống tối thiểu" là một thanh trượt người dùng kéo được?

2. **Query path:** ảnh/text → embed realtime (mô hình giữ ấm; cache cho query lặp lại) → **`$vectorSearch`** (tuyệt đối *không* dùng cosine thủ công vì 50 triệu → O(N) là chết) → **pre-filter** brand/size ngay trong `$vectorSearch` → `$match` theo ngưỡng người dùng chọn.

3. **Tuning:** đặt `numCandidates ≈ 200` để đạt recall ~97%; ngưỡng mặc định *đo từ traffic thật* chứ không cắm 0.7; ánh xạ thanh trượt của người dùng sang giá trị ngưỡng.

4. **Scale:** dùng **quantization** để 50 triệu vector vừa RAM; tách **Search Nodes** để cô lập tải vector; cache kết quả "sản phẩm tương tự" cho các mặt hàng top.

5. **Trade-off & fallback (chốt đắt giá):**
   > *"Tôi chọn ANN thay vì tính cosine thủ công, vì ở 50 triệu sản phẩm brute-force là O(N) không thể đạt 150ms. Tôi chấp nhận recall ~97% để giữ p99 dưới 150ms — vài kết quả bỏ lỡ không ảnh hưởng trải nghiệm mua sắm. Ngưỡng similarity là một tham số sản phẩm nên tôi để người dùng điều khiển và log lại để tinh chỉnh. Khi vector service lỗi, tôi fallback sang keyword search; khi ngưỡng người dùng đặt quá cao ra rỗng, tôi gợi ý nới ngưỡng thay vì trả về trang trắng."*

Điểm ăn tiền: **phân biệt rạch ròi brute-force vs ANN**, gắn mọi lựa chọn với **con số + đánh đổi có chủ đích**, và coi ngưỡng similarity là **quyết định sản phẩm** chứ không phải hằng số kỹ thuật.

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN (Interview Cheatsheet)

## 5.1. Keywords bắt buộc nhớ

| Keyword | Định nghĩa 1 dòng |
|---|---|
| **Vector** | Dãy số làm "toạ độ ý nghĩa" của một câu/ảnh. |
| **Embedding** | Quá trình (và kết quả) biến câu chữ thành vector. |
| **Dimension** | Số lượng số trong vector (USE = 512). |
| **USE** | Universal Sentence Encoder — model của Google, ra vector 512 chiều. |
| **Query embedding** | Vector của câu truy vấn; phải cùng model với data. |
| **Nearest neighbor** | Hàng xóm gần nhất — vector nằm gần query nhất. |
| **Cosine similarity** | Đo giống theo hướng, ∈ [-1, 1]; ngưỡng phổ biến > 0.7. |
| **Dot product** | Nhân từng cặp số rồi cộng lại; ≈ cosine khi vector normalized. |
| **Normalized** | Vector có độ dài ≈ 1; khi đó cosine ≈ dot product. |
| **Aggregation pipeline** | Chuỗi stage biến đổi dữ liệu; nền của `$vectorSearch`. |
| **Manual cosine (CÁCH A)** | Tự tính similarity mọi document → exact, **O(N)**, không index. |
| **`$vectorSearch` (CÁCH B)** | Toán tử ANN dùng HNSW → **~O(log N)**, scale được. |
| **index / path / queryVector / numCandidates / limit** | 5 field cốt lõi của `$vectorSearch`. |
| **`$meta:"vectorSearchScore"`** | Lấy điểm similarity từ `$vectorSearch`. |
| **Brute-force / exact KNN** | Quét hết, chính xác 100%, không scale. |
| **ANN** | Approximate Nearest Neighbor — gần đúng, nhanh, scale. |
| **HNSW** | Đồ thị nhiều tầng cho ANN; cốt lõi của `$vectorSearch`. |
| **ENN / `exact:true`** | Exact Nearest Neighbor có sẵn — chính xác 100%, cho ≤10k vector. |
| **numCandidates** | Số ứng viên ANN duyệt; cao → recall cao, chậm hơn (~10–20×limit). |
| **Recall** | Tỉ lệ hàng xóm đúng tìm được so với tập đúng thật. |
| **Precision** | Tỉ lệ kết quả trả về mà thật sự đúng ý. |
| **Threshold (0.7)** | Ngưỡng chất lượng; là tham số sản phẩm, không phải hằng số. |
| **Quantization** | Nén vector xuống ít bit để tiết kiệm RAM (int8 ~75%, int1 ~97%). |

## 5.2. Core concepts (nếu chỉ nhớ mấy điều này)

1. Query = **embed câu hỏi rồi tìm vector gần nhất**; 7 bước: define → connect → access → embed → similarity → log → close.
2. Có **hai cách**: tự tính cosine (exact, O(N), không index) vs `$vectorSearch` (ANN, ~O(log N), có index HNSW).
3. **CÁCH A không scale** — chỉ dùng khi N nhỏ hoặc cần exact; production mặc định `$vectorSearch`.
4. `$vectorSearch` phải là **stage đầu tiên**; lọc ngưỡng score đặt ở stage sau.
5. `numCandidates` cao → recall cao nhưng chậm hơn (~10–20 × limit).
6. USE trả vector **normalized** → cosine ≈ dot product → CÁCH A có thể bỏ chia độ dài.
7. Query phải dùng **đúng model** với data; khác model = so sánh vô nghĩa.
8. Ngưỡng 0.7 là **tham số sản phẩm** (precision vs recall) — đo & A/B test, đừng cắm cứng.
9. Query path chịu tải: **giữ model ấm + reuse client + cache query embedding**.
10. Luôn có **fallback** (keyword/`$search`) khi vector service lỗi.

## 5.3. Mental models / analogy (để trả lời trôi chảy)

- **Bản đồ ý nghĩa:** mỗi câu/ảnh là một điểm; gần nhau = giống nghĩa; search = ghim query rồi tìm điểm gần nhất.
- **Manual cosine = gõ cửa từng nhà; `$vectorSearch`/HNSW = đi theo hệ thống đường nhiều tầng để tới đúng khu chỉ ghé vài nhà.**
- **Ngưỡng 0.7 = núm vặn độ khắt khe:** vặn cao "ít mà đúng" (precision), vặn thấp "nhiều mà rộng" (recall).

## 5.4. Code cần thuộc lòng

**(a) `$vectorSearch` + threshold (cách production):**
```javascript
col.aggregate([
  { $vectorSearch: { index:"vector_index", path:"embedding",
      queryVector:q, numCandidates:50, limit:5 } },
  { $project: { name:1, _id:0, score:{ $meta:"vectorSearchScore" } } },
  { $match: { score:{ $gte:0.7 } } }          // lọc ngưỡng ĐẶT SAU
]).toArray();
```

**(b) Embed query cùng model + dispose (chống rò rỉ):**
```javascript
const t = await model.embed([text]);   // tensor [1, 512]
const q = t.arraySync()[0];            // -> mảng 512 số
t.dispose();                           // GIẢI PHÓNG tensor, tránh memory leak
```

**(c) Cosine thủ công trong pipeline (khi bị hỏi / N nhỏ):**
```javascript
{ $addFields: { score: { $reduce: {
    input: { $range:[0, { $size:"$embedding" }] }, initialValue: 0,
    in: { $add:["$$value", { $multiply:[
      { $arrayElemAt:["$embedding","$$this"] },
      { $arrayElemAt:[q,"$$this"] } ]}]} }}}}
```

## 5.5. Câu hỏi phỏng vấn thường gặp + gợi ý trả lời

1. **"Nêu các bước perform vector search trong MongoDB."**
   → define → connect → access db/collection → embed query (cùng model) → tính similarity → log → close.

2. **"Có mấy cách làm vector search, khác nhau sao?"** *(câu cốt lõi)*
   → (A) tự tính cosine trong aggregation: exact, O(N), không index, chỉ N nhỏ. (B) `$vectorSearch`: ANN + HNSW, ~O(log N), scale. Production chọn B.

3. **"Query cosine thủ công của tôi chậm dần khi data lớn, vì sao?"** *(câu bẫy)*
   → Đó là brute-force O(N·d): tính similarity cho mọi document, không dùng index. Chuyển sang `$vectorSearch` (ANN), hoặc pre-filter chặt rồi ENN (`exact:true`).

4. **"`$vectorSearch` đặt ở đâu trong pipeline? Lọc ngưỡng ở đâu?"**
   → `$vectorSearch` là **stage đầu tiên**; lọc `score` bằng `$match` ở stage sau (score lấy qua `$meta:"vectorSearchScore"`).

5. **"Ngưỡng 0.7 chọn thế nào?"** *(câu trade-off)*
   → Không cắm cứng. Đo phân bố score trên traffic thật, A/B test theo metric kinh doanh; cao → precision, thấp → recall; cho user chỉnh nếu hợp lý.

6. **"USE normalized thì ảnh hưởng gì tới cách tính?"**
   → ‖v‖ ≈ 1 nên cosine ≈ dot product → có thể bỏ chia chuẩn cho nhanh. Nhưng nếu không chắc model normalize thì phải chia đủ, kẻo score sai.

7. **"numCandidates ảnh hưởng gì?"**
   → Cao → HNSW duyệt nhiều node → recall cao hơn nhưng chậm hơn. Rule ~10–20 × limit; có pre-filter thì đặt cao hơn.

8. **"Thiết kế query path chịu 10.000 QPS?"** *(câu staff)*
   → Giữ model ấm, cache query embedding, reuse client, dùng `$vectorSearch` (không brute-force), pre-filter, fallback keyword, monitor p99 + tỉ lệ 0-kết-quả.

## 5.6. One-liner đắt giá (câu chốt ngắn, sắc)

- *"Vector search là ghim câu hỏi lên bản đồ ý nghĩa rồi tìm hàng xóm gần nhất — có vậy thôi."*
- *"Tính cosine trong aggregation là gõ cửa từng nhà; `$vectorSearch` là đi cao tốc rồi hạ xuống đúng khu."*
- *"Brute-force chính xác 100% nhưng O(N) — đẹp trên tutorial, chết trên production."*
- *"`$vectorSearch` luôn đứng đầu pipeline; lọc điểm số là chuyện của stage sau."*
- *"Ngưỡng 0.7 không phải hằng số vũ trụ — nó là núm precision–recall bạn phải đo và vặn."*
- *"Ở scale, kẻ thù không phải số document mà là vector có vừa RAM không — nên mới có quantization."*
- *"Latency query = embed + search; giữ model ấm và cache query là cách rẻ nhất cắt cả hai."*

---

### 📌 Ghi chú cập nhật (đối chiếu tài liệu MongoDB Atlas, giữa 2026)

- `$vectorSearch` là stage đầu pipeline. Field cốt lõi: `index`, `path`, `queryVector`, `numCandidates`, `limit` (+ `filter` để pre-filter, `exact:true` để dùng ENN). Điểm lấy qua `$meta:"vectorSearchScore"`.
- **ANN** dùng đồ thị **HNSW** (tham số build-time chính: `m` — số liên kết mỗi node, tốt quanh 32; `efConstruction` — ~200 cho production). **ENN** (`exact:true`) cho kết quả chính xác 100%, hợp tập ≤ 10.000 vector hoặc sau filter thu nhỏ; ENN chỉ cần `limit`, không cần `numCandidates`.
- Quy tắc `numCandidates`: đặt ≥ `limit`; ~20 × limit thường đạt recall 90%+; có pre-filter thì đặt cao hơn.
- **Quantization**: scalar (int8) cắt ~75% RAM; binary (int1) cắt tới ~97% (có rescoring bù độ chính xác). **Search Nodes** (GA) tách workload, giảm độ trễ tới ~60%.
- Hỗ trợ nhiều nhà cung cấp embedding, tối đa 8192 chiều (OpenAI, Cohere, Voyage, Jina...). USE trong bài này = 512 chiều, xấp xỉ normalized (cosine ≈ dot product).
- Luôn kiểm tra tài liệu chính thức tại `mongodb.com/docs/atlas/atlas-vector-search` trước khi lên production, vì API và best practice thay đổi liên tục.
