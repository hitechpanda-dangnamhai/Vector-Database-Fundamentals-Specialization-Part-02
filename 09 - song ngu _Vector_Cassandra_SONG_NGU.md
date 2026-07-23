# Lưu & Tìm Vector trong Cassandra + Ba Cách Đo "Giống Nhau" — BẢN SIÊU DỄ
*Storing & Searching Vectors in Cassandra + Three Ways to Measure "Sameness" — THE SUPER EASY EDITION*

### Đọc chậm, mỗi lần một ý. Không cần biết trước gì cả.
*Read slowly, one idea at a time. No prior knowledge needed.*

> **Đọc thế nào cho đỡ mệt**  
> *How to read this without getting tired*
>
> Hãy đi từ trên xuống.  
> *Go from top to bottom.*
>
> Đừng nhảy cóc.  
> *Do not skip around.*
>
> Mỗi phần chỉ dạy **một ý**.  
> *Each section teaches only one idea.*
>
> Từ tiếng Anh nào cũng được dịch ngay tại chỗ.  
> *Every English term gets translated on the spot.*
>
> Mỗi từ cũng có một ví von đi kèm.  
> *Every term also comes with an analogy.*
>
> Bạn thấy mệt.  
> *You feel tired.*
>
> Hãy dừng ở mỗi mốc "✅" rồi nghỉ.  
> *Stop at each "✅" marker and take a break.*

> **Bài này rốt cuộc dạy gì?**  
> *What does this lesson actually teach?*
>
> Bài này dạy hai thứ.  
> *This lesson teaches two things.*
>
> Thứ nhất là vòng đời đầy đủ của vector trong Cassandra.  
> *The first is the full life cycle of a vector in Cassandra.*
>
> Vòng đời đó là **lưu → làm mục lục → tìm**.  
> *That life cycle is store → index → search.*
>
> Thứ hai là điều mới và quan trọng nhất.  
> *The second is the newest and most important part.*
>
> Máy đo *"A giống B bao nhiêu"* bằng cách nào?  
> *How does a machine measure how much A resembles B?*
>
> Có **ba cách đo**.  
> *There are three ways to measure.*
>
> Chọn đúng cách đo là chuyện lớn.  
> *Picking the right one is a big deal.*

> ## ⚠️ MỘT CHỖ VIDEO GỐC NÓI SAI — nhớ trước
> *⚠️ A PLACE WHERE THE ORIGINAL VIDEO IS WRONG — note it up front*
>
> Trong ví dụ, video nói *"tính bằng cách đo **Euclidean**"*.  
> *In the example, the video says the calculation uses the Euclidean measure.*
>
> Ngay sau đó video lại nói *"lấy top 5 theo **cosine**"*.  
> *Right after that, the video speaks of taking the top 5 by cosine.*
>
> Video đã **trộn lẫn hai cách đo trong cùng một truy vấn**.  
> *The video mixes two measures inside one query.*
>
> Đây là điều **KHÔNG được làm**.  
> *This is something you must NOT do.*
>
> Cách đo lúc tìm phải **khớp** với cách đo đã cài trong mục lục.  
> *The measure at search time must match the one set in the index.*
>
> Trộn hai cách cho ra kết quả loạn.  
> *Mixing the two produces a mess of results.*
>
> Chặng 3 giải thích kỹ chuyện này.  
> *Leg 3 explains this in detail.*

---

# Phần 0 — 🗺️ Đường đi của cả bài
*Part 0 — 🗺️ The route through the whole lesson*

🟢 **Chặng 1 là chặng dễ nhất.**  
*🟢 Leg 1 is the easiest leg.*

Nó dạy ba cách đo "giống nhau" bằng hình ảnh.  
*It teaches the three similarity measures through pictures.*

Nó cũng dạy 3 bước lưu và tìm vector.  
*It also teaches the three steps for storing and searching vectors.*

🟡 **Chặng 2 là chặng bắt tay làm.**  
*🟡 Leg 2 is the hands-on leg.*

Bạn viết code 3 bước cho đúng.  
*You write the three-step code correctly.*

Bạn viết câu tìm kiếm đầy đủ.  
*You write the complete search query.*

Bạn chọn cách đo.  
*You choose the measure.*

🔴 **Chặng 3 là chặng hiểu sâu hơn.**  
*🔴 Leg 3 is the deeper-understanding leg.*

Có một sự thật bất ngờ khiến ba cách đo "bằng nhau".  
*One surprising fact makes the three measures equivalent.*

Chặng này cũng nêu lý do không nên trộn chúng.  
*This leg also gives the reason against mixing them.*

🟣 **Chặng 4 là chặng tư duy sếp.**  
*🟣 Leg 4 is the leadership-thinking leg.*

Chọn cách đo là một quyết định khó sửa.  
*Choosing a measure is a hard-to-undo decision.*

Chặng này so sánh Cassandra với MongoDB.  
*This leg compares Cassandra with MongoDB.*

Chặng này cũng dạy cách trả lời phỏng vấn.  
*This leg also teaches how to answer in an interview.*

---

# Phần 1 — 🟢 Chặng 1: Ba cách đo và 3 bước
*Part 1 — 🟢 Leg 1: Three measures and three steps*

## 1.1. Nhắc lại "vector" trong một phút
*1.1. A one-minute refresher on the vector*

Ta biến mỗi sản phẩm thành một **dãy số**.  
*We turn each product into a list of numbers.*

Dãy số đó gọi là **vector**.  
*That list of numbers is called a vector.*

Nó còn có tên **embedding — tọa độ ý nghĩa**.  
*It also goes by the name embedding.*

Ta đặt các vector lên một tấm bản đồ.  
*We place the vectors onto a map.*

Các sản phẩm **giống nhau** nằm **gần nhau**.  
*Similar products sit close together.*

Các sản phẩm khác nhau nằm xa nhau.  
*Different products sit far apart.*

Tìm "đồ tương tự" chính là tìm các điểm gần nhau.  
*Finding similar items is exactly finding nearby points.*

Nhưng "gần nhau" được **đo bằng con số** kiểu gì?  
*But how is closeness measured as a number?*

Máy cần một con số nói *"A giống B bao nhiêu"*.  
*The machine needs one number stating how much A resembles B.*

Có ba cách tính con số đó.  
*There are three ways to compute that number.*

Đây là trọng tâm của cả bài.  
*This is the heart of the whole lesson.*

## 1.2. Ba cách đo — bằng hình ảnh "hai mũi tên"
*1.2. Three measures — through the "two arrows" picture*

Hãy tưởng tượng mỗi vector là **một mũi tên**.  
*Imagine each vector as one arrow.*

Mũi tên đó vẽ từ giữa bản đồ ra.  
*That arrow is drawn from the centre of the map outward.*

Bạn muốn biết hai mũi tên giống nhau cỡ nào.  
*You want to know how similar two arrows are.*

Hai mũi tên đó là hai sản phẩm.  
*Those two arrows are two products.*

Có ba kiểu hỏi.  
*There are three kinds of question.*

**① Cosine hỏi "hai mũi tên có chỉ CÙNG HƯỚNG không?"**  
*① Cosine asks whether the two arrows point in the SAME DIRECTION.*

Nó chỉ quan tâm **hướng**.  
*It cares only about direction.*

Nó kệ dài ngắn.  
*It ignores length.*

Hai mũi tên cùng chỉ về hướng đông là rất giống nhau.  
*Two arrows both pointing east are very similar.*

Một cái dài một cái ngắn cũng không sao.  
*One being long and the other short does not matter.*

> Cosine cho ra **điểm từ 0 đến 1**.  
> *Cosine gives a score from 0 to 1.*
>
> Điểm càng gần **1** nghĩa là càng cùng hướng.  
> *A score closer to 1 means a closer direction match.*
>
> Càng cùng hướng nghĩa là càng giống.  
> *A closer direction match means more similarity.*

**② Euclidean hỏi "hai đầu mũi tên CÁCH NHAU BAO XA?"**  
*② Euclidean asks HOW FAR APART the two arrow tips are.*

Nó đo **khoảng cách** giữa hai đầu mũi tên.  
*It measures the distance between the two arrow tips.*

Đó là kiểu đo đường chim bay.  
*That is a straight-line measurement.*

> Con số càng **NHỎ** nghĩa là càng gần.  
> *A SMALLER number means closer.*
>
> Càng gần nghĩa là càng giống.  
> *Closer means more similar.*
>
> Chú ý: điều này **ngược** với cosine.  
> *Note: this is the reverse of cosine.*
>
> Cosine to là giống.  
> *A big cosine means similar.*
>
> Euclidean nhỏ mới là giống.  
> *A small Euclidean means similar.*

**③ Dot product hỏi "vừa CÙNG HƯỚNG vừa CÙNG MẠNH không?"**  
*③ Dot product asks whether the arrows share BOTH DIRECTION and STRENGTH.*

Nó kết hợp cả **hướng lẫn độ dài** mũi tên.  
*It combines both the direction and the length of the arrows.*

> Con số càng **LỚN** nghĩa là càng giống.  
> *A LARGER number means more similar.*
>
> Nhưng nó tính cả độ dài.  
> *But it counts length too.*
>
> **Mũi tên dài dễ được điểm cao oan.**  
> *A long arrow easily gets an unfairly high score.*
>
> Chặng 3 nói kỹ chuyện này.  
> *Leg 3 covers this in detail.*

> **Cách nhớ nhanh — khắc vào đầu**  
> *A quick memory hook — engrave it*
>
> - **Cosine** hỏi *cùng hướng không?*  
>   *Cosine asks: same direction?*
> - **Euclidean** hỏi *cách nhau mấy mét?*  
>   *Euclidean asks: how many metres apart?*
> - **Dot product** là *hướng nhân độ dài*.  
>   *Dot product is direction times length.*

## 1.3. Tên tiếng Anh của ba cách đo
*1.3. The English names of the three measures*

> - **Dot product** là tích vô hướng, gồm hướng và độ dài.  
>   *Dot product covers both direction and length.*
> - **Cosine similarity** là độ giống theo góc, chỉ tính hướng.  
>   *Cosine similarity is angular similarity, counting direction only.*
> - **Euclidean distance** là khoảng cách thẳng.  
>   *Euclidean distance is straight-line distance.*

## 1.4. Tính thử bằng tay (dễ bất ngờ)
*1.4. A hand calculation (surprisingly easy)*

Ta lấy hai vector nhỏ.  
*We take two small vectors.*

Vector **A = `[1, 2]`**.  
*Vector A = `[1, 2]`.*

Vector **B = `[2, 3]`**.  
*Vector B = `[2, 3]`.*

**① Dot product** nhân từng cặp rồi cộng lại.  
*① The dot product multiplies each pair and adds the results.*

`(1×2) + (2×3) = 2 + 6 = 8`

**② Cosine** cần "độ dài" mỗi mũi tên trước.  
*② Cosine needs the length of each arrow first.*

Độ dài A = `√(1² + 2²) = √5 ≈ 2.236`.  
*Length of A = `√(1² + 2²) = √5 ≈ 2.236`.*

Độ dài B = `√(2² + 3²) = √13 ≈ 3.606`.  
*Length of B = `√(2² + 3²) = √13 ≈ 3.606`.*

Cosine = `8 ÷ (2.236 × 3.606) ≈ 8 ÷ 8.062 ≈ 0.992`.  
*Cosine = `8 ÷ (2.236 × 3.606) ≈ 8 ÷ 8.062 ≈ 0.992`.*

Con số đó gần 1.  
*That number is close to 1.*

Hai mũi tên **rất cùng hướng**.  
*The two arrows point in very much the same direction.*

**③ Euclidean** lấy hiệu từng cặp rồi bình phương.  
*③ Euclidean takes each pair's difference and squares it.*

Sau đó nó cộng lại rồi khai căn.  
*It then adds them up and takes the square root.*

`√((1−2)² + (2−3)²) = √(1 + 1) = √2 ≈ 1.414`

> **Đọc kết quả**  
> *Reading the results*
>
> Cosine 0.992 nói "gần như cùng hướng".  
> *A cosine of 0.992 says "almost the same direction".*
>
> Euclidean 1.414 là một khoảng cách nhỏ.  
> *A Euclidean of 1.414 is a small distance.*
>
> Ba con số khác nhau.  
> *The three numbers differ.*
>
> Chúng vẫn **cùng một kết luận**.  
> *They still reach the same conclusion.*
>
> A và B khá giống nhau.  
> *A and B are fairly similar.*
>
> Chúng chỉ **cãi nhau trong trường hợp hai mũi tên chênh lệch nhiều về độ dài**.  
> *They only disagree in the case of a big length gap between the arrows.*
>
> Chuyện này để dành cho Chặng 3.  
> *That story is saved for Leg 3.*

## 1.5. Ba bước lưu & tìm — khung xương
*1.5. The three storing and searching steps — the skeleton*

```
Bước 1: Chuẩn bị     -> tạo keyspace, tạo bảng (cột vector), tạo MỤC LỤC (chọn cách đo ở đây!)
Step 1: Prepare      -> create the keyspace, the table (vector column), and the INDEX (pick the measure here!)
Bước 2: Đổ dữ liệu   -> INSERT vector vào
Step 2: Load data    -> INSERT the vectors
Bước 3: Tìm kiếm     -> ORDER BY cột ANN OF [vector] LIMIT k
Step 3: Search       -> ORDER BY column ANN OF [vector] LIMIT k
```

## 1.6. Nhìn thử code (chưa cần hiểu hết)
*1.6. A first look at the code (full understanding not required yet)*

```sql
-- BƯỚC 1: chuẩn bị
-- STEP 1: prepare
CREATE KEYSPACE recommendations
  WITH replication = {'class':'SimpleStrategy','replication_factor':1};

CREATE TABLE recommendations.products (
  product_id     int PRIMARY KEY,
  name           text,
  product_vector VECTOR<FLOAT, 3>       -- 3 số cho dễ; thật thì 512...
  -- 3 numbers for simplicity; in reality 512 and up...
);

CREATE INDEX product_vector_index
  ON recommendations.products(product_vector) USING 'sai';   -- MỤC LỤC
  -- THE INDEX

-- BƯỚC 2: đổ dữ liệu
-- STEP 2: load the data
INSERT INTO recommendations.products (product_id, name, product_vector)
VALUES (1, 'T-Shirt', [0.9, 0.1, 0.8]);

-- BƯỚC 3: tìm 5 sản phẩm gần nhất
-- STEP 3: find the 5 nearest products
SELECT name FROM recommendations.products
ORDER BY product_vector ANN OF [0.88, 0.12, 0.79]
LIMIT 5;
```

> **SAI** là cái "mục lục" giúp tìm nhanh.  
> *SAI is the index making search fast.*
>
> Nó giống mục lục cuối sách.  
> *It is like the index at the back of a book.*
>
> **`ANN OF`** nghĩa là "cho tôi vài thứ gần giống cái này".  
> *`ANN OF` means "give me a few things close to this one".*
>
> **`LIMIT`** nghĩa là lấy mấy cái.  
> *`LIMIT` says how many to take.*
>
> `LIMIT` là thành phần bắt buộc có.  
> *`LIMIT` is a mandatory part.*

## ✅ Nghỉ một chút — tự kiểm Chặng 1
*✅ Take a break — self-check for Leg 1*

**1. Ba cách đo khác nhau ở điểm cốt lõi gì?**  
*1. What is the core difference between the three measures?*

Gợi ý là hướng, khoảng cách, và hướng nhân độ dài.  
*The hint is direction, distance, and direction times length.*

**2. Với Euclidean, giống nhau thì con số lớn hay nhỏ?**  
*2. With Euclidean, does similarity mean a large or a small number?*

**Nó ngược với cosine ở chỗ nào?**  
*Where is it the reverse of cosine?*

**3. Kể đúng 3 bước lưu và tìm vector.**  
*3. Name the three steps for storing and searching vectors correctly.*

---

# Phần 2 — 🟡 Chặng 2: Bắt tay làm 3 bước
*Part 2 — 🟡 Leg 2: Getting hands-on with the three steps*

> Chặng 1 cho bạn bức tranh tổng thể.  
> *Leg 1 gave you the big picture.*
>
> Giờ ta làm cho chắc tay.  
> *Now we build real fluency.*
>
> Ta cũng học cách chọn cách đo.  
> *We also learn how to choose the measure.*

## Bước 1 — Chuẩn bị, và CHỌN CÁCH ĐO ngay lúc tạo mục lục 🧩
*Step 1 — Prepare, and CHOOSE THE MEASURE right when creating the index 🧩*

Đây là điều quan trọng.  
*Here is the important part.*

Cách đo **không được chọn lúc tìm kiếm**.  
*The measure is not chosen at search time.*

Nó **gắn cứng vào mục lục** ngay lúc tạo.  
*It is baked into the index at creation time.*

Bạn chọn xong rồi lại muốn đổi.  
*You pick one and later want to change it.*

Bạn phải **xóa mục lục làm lại**.  
*You must drop the index and rebuild it.*

```sql
-- Bản DataStax: nói rõ dùng cách đo nào
-- The DataStax edition: state explicitly which measure to use
CREATE CUSTOM INDEX product_vector_index
  ON recommendations.products(product_vector)
  USING 'StorageAttachedIndex'
  WITH OPTIONS = { 'similarity_function': 'cosine' };   -- cosine | dot_product | euclidean
  -- cosine | dot_product | euclidean

-- Bản Apache Cassandra 5.0: mặc định là cosine
-- The Apache Cassandra 5.0 edition: cosine is the default
CREATE INDEX product_vector_index
  ON recommendations.products(product_vector) USING 'sai';
```

> Bên dưới, mọi cách đo đều chạy trên một cấu trúc tên **HNSW**.  
> *Underneath, every measure runs on a structure called HNSW.*
>
> Bạn chỉ cần biết đây là "mẹo tổ chức để tìm hàng xóm nhanh".  
> *You only need to know it as a trick for organising fast neighbour lookups.*
>
> Đổi cách đo chỉ đổi *cách tính khoảng cách*.  
> *Changing the measure only changes the distance calculation.*
>
> Nó không đổi cái mẹo này.  
> *It does not change that trick.*

## Bước 2 — Đổ dữ liệu
*Step 2 — Load the data*

```sql
INSERT INTO recommendations.products (product_id, name, product_vector)
VALUES (1, 'T-Shirt', [0.12, -0.08, 0.45, /* ...đủ N số... */]);
-- /* ...enough N numbers... */
```

Vector là **một dãy số thực**.  
*A vector is a list of real numbers.*

Nó dài **đúng bằng N** đã khai trong `VECTOR<FLOAT, N>`.  
*Its length is exactly the N declared in `VECTOR<FLOAT, N>`.*

Sai số lượng là lỗi.  
*A wrong count is an error.*

## Bước 3 — Câu tìm kiếm ĐẦY ĐỦ (loại chính nó + điểm + sắp + giới hạn)
*Step 3 — The COMPLETE search query (self-exclusion, score, ordering, limit)*

Đây là bản hoàn chỉnh.  
*This is the complete version.*

Nó dùng **nhất quán một cách đo** là cosine.  
*It consistently uses one measure, namely cosine.*

Nó không trộn hai cách như video.  
*It does not mix two measures like the video.*

```sql
SELECT name,
       similarity_cosine(product_vector, [/* vector câu hỏi */]) AS similarity
       -- /* the query vector */
FROM recommendations.products
WHERE product_id != 123          -- loại chính sản phẩm đang xem (xem lưu ý)
                                 -- exclude the product being viewed (see the note)
ORDER BY product_vector ANN OF [/* vector câu hỏi */]
                                 -- /* the query vector */
LIMIT 5;
```

Ta giải nghĩa từng phần.  
*Let us explain each part.*

**`similarity_cosine(...)`** lấy **điểm giống** để hiển thị.  
*`similarity_cosine(...)` fetches the similarity score for display.*

Nó phải dùng **đúng cosine**.  
*It must use cosine exactly.*

Lý do là mục lục đã cài cosine.  
*The index was set up with cosine.*

**`ORDER BY ... ANN OF ...`** nhờ mục lục chọn các ứng viên gần nhất.  
*`ORDER BY ... ANN OF ...` asks the index for the nearest candidates.*

**`LIMIT 5`** lấy 5 cái đầu.  
*`LIMIT 5` takes the first five.*

Câu lệnh bắt buộc phải có `LIMIT`.  
*The statement must include a `LIMIT`.*

**`WHERE product_id != 123`** loại chính sản phẩm đang xem ra.  
*`WHERE product_id != 123` excludes the product currently being viewed.*

Vì sao phải làm vậy?  
*Why do that?*

Một món **giống chính nó 100%**.  
*An item is 100% identical to itself.*

Bạn không loại nó ra.  
*Suppose you do not exclude it.*

Nó luôn đứng đầu danh sách "đồ tương tự".  
*It always tops the similar-items list.*

Gợi ý khi đó trở nên vô nghĩa.  
*The recommendation then becomes meaningless.*

> 🧩 **Lưu ý về "loại chính nó"**  
> *🧩 A note on self-exclusion*
>
> Trong Cassandra, lọc theo cột không phải khóa có ràng buộc.  
> *In Cassandra, filtering on a non-key column has restrictions.*
>
> Cách an toàn nhất là **lọc ở phía app**.  
> *The safest approach is filtering on the app side.*
>
> Bạn lấy kết quả về.  
> *You fetch the results back.*
>
> Bạn bỏ dòng nào trùng id.  
> *You drop any row with a matching id.*
>
> Đừng lạm dụng `ALLOW FILTERING`.  
> *Do not abuse `ALLOW FILTERING`.*
>
> Nó bắt hệ thống quét cả kho.  
> *It forces the system to scan the whole store.*
>
> Cách đó rất chậm.  
> *That way is very slow.*

## Cùng việc đó bằng Node.js
*The same job in Node.js*

```javascript
const cql = `
  SELECT name, similarity_cosine(product_vector, ?) AS similarity
  FROM recommendations.products
  ORDER BY product_vector ANN OF ?
  LIMIT ?`;
const res = await client.execute(cql, [qVec, qVec, 5], { prepare: true });
res.rows
   .filter(r => r.name !== currentName)      // loại chính nó ở app cho chắc
   // exclude the item itself on the app side, to be safe
   .forEach(r => console.log(r.similarity.toFixed(3), r.name));
```

## Bảng chọn cách đo (nhanh)
*A quick measure-selection table*

| Cách đo / Measure | Đo gì / What it measures | Dùng khi / Use it when | Nhớ / Remember |
|---|---|---|---|
| **Cosine** | Hướng, kệ dài ngắn / Direction, ignoring length | Chữ và văn bản, đây là mặc định / Text, and it is the default | Khỏi chuẩn hóa, điểm 0..1 / No normalizing needed, score 0..1 |
| **Dot product** | Hướng cộng độ dài / Direction plus length | Vector **đã chuẩn hóa**, cần nhanh / Already-normalized vectors, when speed matters | **Chưa chuẩn hóa thành kết quả rác** / Unnormalized input gives garbage results |
| **Euclidean** | Khoảng cách thẳng / Straight-line distance | Một số vector ảnh hoặc không gian / Certain image or spatial vectors | Nhạy với độ dài / Sensitive to length |

## 2.6. ⚠️ Ba lỗi hay gặp nhất
*2.6. ⚠️ The three most common mistakes*

**Lỗi 1 — Trộn cách đo.**  
*Mistake 1 — Mixing measures.*

Bạn tính điểm bằng Euclidean.  
*You compute the score with Euclidean.*

Bạn lại sắp xếp theo cosine, giống như video.  
*You then order by cosine, just like the video.*

Thứ tự đi một đằng, điểm đi một nẻo.  
*The ordering goes one way and the score goes another.*

Kết quả trở nên loạn.  
*The result becomes a mess.*

Cách sửa là dùng **một** cách đo duy nhất.  
*The fix is to use one single measure.*

Cách đo đó phải khớp mục lục.  
*That measure must match the index.*

**Lỗi 2 — Dùng dot product mà quên chuẩn hóa.**  
*Mistake 2 — Using dot product without normalizing.*

Điểm số sai một cách âm thầm.  
*The scores go wrong silently.*

Mũi tên dài thắng oan.  
*Long arrows win unfairly.*

Cách sửa thứ nhất là chuẩn hóa vector.  
*The first fix is to normalize the vectors.*

Cách sửa thứ hai là dùng cosine.  
*The second fix is to use cosine.*

**Lỗi 3 — Quên loại chính nó.**  
*Mistake 3 — Forgetting self-exclusion.*

Sản phẩm đang xem luôn đứng đầu.  
*The product being viewed always ranks first.*

Gợi ý trở nên vô nghĩa.  
*The recommendation becomes meaningless.*

Cách sửa là lọc theo id.  
*The fix is to filter by id.*

## ✅ Nghỉ một chút — tự kiểm Chặng 2
*✅ Take a break — self-check for Leg 2*

**1. Cách đo được chọn ở bước nào?**  
*1. At which step is the measure chosen?*

**Lúc tạo mục lục hay lúc tìm?**  
*At index creation time or at search time?*

**2. Vì sao không nên trộn Euclidean với cosine trong một truy vấn?**  
*2. Why should you not mix Euclidean with cosine in one query?*

**3. Vì sao phải loại chính sản phẩm đang xem khỏi kết quả?**  
*3. Why must you exclude the product being viewed from the results?*

---

# Phần 3 — 🔴 Chặng 3: Hiểu sâu hơn — một sự thật bất ngờ
*Part 3 — 🔴 Leg 3: Going deeper — a surprising fact*

> Chặng 2 dạy bạn cách làm.  
> *Leg 2 taught you how to do it.*
>
> Chặng này cho bạn một sự thật khiến ba cách đo "hòa nhau".  
> *This leg gives you a fact making the three measures agree.*
>
> Chặng này cũng giải thích rõ lý do không nên trộn chúng.  
> *This leg also spells out the reason against mixing them.*

## 3.1. Nhìn lại ba cách đo qua "độ dài mũi tên"
*3.1. Revisiting the three measures through arrow length*

**Dot product** phụ thuộc cả **hướng** lẫn **độ dài**.  
*Dot product depends on both direction and length.*

Một mũi tên **dài** dễ được điểm cao.  
*A long arrow easily earns a high score.*

Điều đó xảy ra **dù hướng của nó chưa chuẩn**.  
*That happens even with a poorly aligned direction.*

Dot product **thiên vị mũi tên dài**.  
*Dot product is biased toward long arrows.*

**Cosine** thì **bỏ độ dài đi**.  
*Cosine throws length away.*

Nó chỉ còn giữ lại **hướng**.  
*It keeps only direction.*

Nó **công bằng** với các mũi tên dài ngắn khác nhau.  
*It is fair to arrows of differing lengths.*

Ví dụ là một review dài so với một review ngắn.  
*An example is a long review versus a short review.*

**Euclidean** đo khoảng cách tuyệt đối.  
*Euclidean measures absolute distance.*

Nó nhạy với **cả vị trí lẫn độ dài**.  
*It is sensitive to both position and length.*

## 3.2. ⭐ Sự thật bất ngờ: nếu "làm mọi mũi tên dài bằng nhau" thì ba cách đo hòa nhau
*3.2. ⭐ The surprising fact: make every arrow the same length and the three measures agree*

Có một bước tên là **normalize — chuẩn hóa**.  
*There is a step called normalize.*

Nó **kéo mọi mũi tên về cùng một độ dài**.  
*It pulls every arrow to the same length.*

Độ dài đó bằng 1.  
*That length is 1.*

Nó giữ nguyên hướng.  
*It keeps the direction unchanged.*

Giả sử mọi mũi tên **đã dài bằng nhau**.  
*Suppose every arrow now has the same length.*

**Dot product bằng Cosine.**  
*Dot product equals cosine.*

Lý do là phần "độ dài" bị triệt tiêu.  
*The length part cancels out.*

Chỉ còn lại hướng.  
*Only direction remains.*

**Euclidean** cũng cho **cùng thứ tự xếp hạng** với cosine.  
*Euclidean also gives the same ranking order as cosine.*

> **Câu chốt để nhớ**  
> *The line to remember*
>
> *"Chuẩn hóa xong, ba cách đo bắt tay nhau."*  
> *"Once normalized, the three measures shake hands."*
>
> *"Chúng chỉ cãi nhau khi các mũi tên dài ngắn khác nhau."*  
> *"They quarrel only when the arrows differ in length."*

Đây là **chìa khóa** cho một câu hỏi quan trọng.  
*This is the key to one important question.*

Khi nào việc chọn cách đo mới thật sự quan trọng?  
*When does the choice of measure really matter?*

Nó chỉ quan trọng **lúc vector chưa chuẩn hóa**.  
*It matters only for unnormalized vectors.*

Đó là trường hợp độ dài chênh nhau.  
*That is the case of differing lengths.*

## 3.3. Quy tắc sống còn: cách đo lúc TÌM phải khớp cách đo trong MỤC LỤC
*3.3. The survival rule: the measure at SEARCH time must match the one in the INDEX*

Đây chính là lỗi của video.  
*This is exactly the video's mistake.*

Hãy hiểu lý do nó gây loạn.  
*Let us understand why it causes chaos.*

Mục lục được xây theo **một** cách đo.  
*The index is built with one single measure.*

Ta giả sử đó là cosine.  
*Let us assume that measure is cosine.*

Bạn **sắp thứ tự** bằng mục lục, tức theo cosine.  
*You order the results through the index, so by cosine.*

Bạn lại **tính điểm hiển thị** bằng cách khác.  
*You compute the displayed score with a different measure.*

Cách khác đó là `similarity_euclidean`.  
*That different measure is `similarity_euclidean`.*

**Thứ tự** khi đó đi theo cosine.  
*The ordering then follows cosine.*

**Cột điểm** lại đi theo Euclidean.  
*The score column follows Euclidean instead.*

Bạn nhìn vào và thấy điểm **lúc tăng lúc giảm lộn xộn**.  
*You look at it and see scores rising and falling at random.*

Cột điểm không ăn khớp với thứ tự.  
*The score column does not line up with the ordering.*

Bạn sẽ tưởng hệ thống hỏng.  
*You will think the system is broken.*

> **Ví von**  
> *An analogy*
>
> Trộn cách đo giống như **cân đồ trên cái cân này**.  
> *Mixing measures is like weighing an item on one scale.*
>
> Rồi bạn **đọc số trên cái cân khác**.  
> *Then you read the number off a different scale.*
>
> Con số đó vô nghĩa.  
> *That number is meaningless.*
>
> **Luôn dùng cùng một cách đo** cho mục lục và cho điểm hiển thị.  
> *Always use the same measure for the index and for the displayed score.*

## 3.4. Vì sao dot product "kỵ" quên chuẩn hóa
*3.4. Why dot product cannot forgive a missing normalization*

Tài liệu Cassandra nói thẳng một điều.  
*The Cassandra documentation states one thing plainly.*

Vector chưa chuẩn hóa được đem dùng với dot product.  
*Unnormalized vectors get used with dot product.*

**Nó trả kết quả vô nghĩa một cách âm thầm.**  
*It returns meaningless results silently.*

Hệ thống không báo lỗi.  
*The system reports no error.*

Lý do nằm ở sự thiên vị của dot product.  
*The reason lies in dot product's bias.*

Nó thiên vị mũi tên dài.  
*It favours long arrows.*

Một mũi tên **to và lệch hướng** vẫn có thể thắng.  
*A big and misaligned arrow can still win.*

Nó thắng một mũi tên **vừa và đúng hướng**.  
*It beats a moderate and well-aligned arrow.*

Cosine tránh được chuyện này.  
*Cosine avoids this problem.*

Lý do là cosine bỏ độ dài đi.  
*Cosine throws length away.*

**Trong trường hợp không chắc, hãy dùng cosine.**  
*In case of doubt, use cosine.*

## 3.5. ⚠️ Vài bẫy nhỏ
*3.5. ⚠️ A few small traps*

**Bẫy 1 — Vector toàn số 0 dùng với cosine.**  
*Trap 1 — An all-zero vector used with cosine.*

Phép chia bị chia cho 0.  
*The division becomes a division by zero.*

Kết quả vô nghĩa.  
*The result is meaningless.*

Đừng lưu vector 0.  
*Do not store zero vectors.*

**Bẫy 2 — Dot product mà chưa chuẩn hóa.**  
*Trap 2 — Dot product without normalization.*

Nó cho rác một cách âm thầm.  
*It silently produces garbage.*

Phần trên đã nói chuyện này.  
*The section above already covered this.*

**Bẫy 3 — Trộn cách đo.**  
*Trap 3 — Mixing measures.*

Điểm và thứ tự bị lệch nhau.  
*The score and the ordering fall out of sync.*

**Bẫy 4 — Độ dài vector rất chênh nhau.**  
*Trap 4 — Vector lengths differing widely.*

Ví dụ là tài liệu dài so với câu ngắn.  
*An example is a long document versus a short sentence.*

**Cosine an toàn hơn** dot product và euclidean.  
*Cosine is safer than dot product and euclidean.*

**Bẫy 5 — Đổi cách đo sau khi đã có dữ liệu.**  
*Trap 5 — Changing the measure after the data exists.*

Bạn phải xóa mục lục làm lại.  
*You must drop the index and rebuild it.*

Việc đó rất tốn kém.  
*That is very expensive.*

## ✅ Nghỉ một chút — tự kiểm Chặng 3
*✅ Take a break — self-check for Leg 3*

**1. Mọi vector đã chuẩn hóa và dài bằng nhau. Ba cách đo có quan hệ gì?**  
*1. Every vector is normalized to equal length. How do the three measures relate?*

**2. Ba cách đo cãi nhau khi nào?**  
*2. When do the three measures disagree?*

**3. Giải thích quy tắc "cách đo lúc tìm phải khớp mục lục" bằng ví von cái cân.**  
*3. Explain the matching rule using the weighing-scale analogy.*

---

# Phần 4 — 🟣 Chặng 4: Tư duy "sếp"
*Part 4 — 🟣 Leg 4: Thinking like a boss*

> Ba chặng trước dạy "làm thế nào".  
> *The previous three legs taught the how.*
>
> Chặng này dạy "chọn thế nào".  
> *This leg teaches the choosing.*
>
> Đó là thứ phân biệt người biết làm với người ra quyết định.  
> *That is what separates a doer from a decision maker.*

## 4.1. Chọn cách đo là quyết định KHÓ SỬA
*4.1. Choosing a measure is a HARD-TO-UNDO decision*

Cách đo gắn vào mục lục.  
*The measure is bound to the index.*

Đổi cách đo nghĩa là **xóa và xây lại mục lục**.  
*Changing it means dropping and rebuilding the index.*

Việc đó rất tốn với dữ liệu cỡ petabyte.  
*That is very costly at petabyte scale.*

Vậy bạn phải chọn đúng ngay từ đầu.  
*So you must choose correctly from the start.*

**Vector từ chữ và văn bản** hầu hết hợp với **cosine**.  
*Vectors from text mostly suit cosine.*

Ví dụ là USE, OpenAI và sentence-transformers.  
*Examples are USE, OpenAI and sentence-transformers.*

Hãy chọn **cosine** cho chúng.  
*Choose cosine for them.*

Cosine an toàn và khỏi lo chuẩn hóa.  
*Cosine is safe and needs no normalization worry.*

Dây chuyền của bạn đã chuẩn hóa vector sẵn.  
*Your pipeline already normalizes the vectors.*

Hãy dùng **dot product** cho nhanh.  
*Then use dot product for speed.*

Kết quả của nó tương đương cosine.  
*Its results are equivalent to cosine.*

**Một số vector ảnh và không gian** hợp với **Euclidean**.  
*Certain image and spatial vectors suit Euclidean.*

Bạn chọn sai so với cách model được "dạy".  
*You pick a measure mismatched with the model's training.*

Chất lượng gợi ý **tụt âm thầm**.  
*Recommendation quality drops silently.*

Hệ thống không báo lỗi.  
*The system reports no error.*

Đây là chỗ khó và hay bị bỏ sót.  
*This spot is hard and often overlooked.*

## 4.2. Cách đo ảnh hưởng thẳng tới chất lượng
*4.2. The measure directly affects quality*

Cách đo không chỉ là một "công thức".  
*A measure is not merely a formula.*

Nó quyết định **kết quả nào bị coi là gần**.  
*It decides which results count as close.*

Chọn sai làm gợi ý dở đi.  
*A wrong choice makes recommendations worse.*

**Chẳng có lỗi nào được báo.**  
*No error gets reported at all.*

Người giỏi phải làm ba việc.  
*A strong engineer does three things.*

Việc thứ nhất là biết model được dạy theo cách đo nào.  
*The first is knowing which measure the model was trained on.*

Việc thứ hai là **đo chất lượng** mỗi lần đổi cách đo.  
*The second is measuring quality on every measure change.*

Việc thứ ba là **không đổi tùy hứng**.  
*The third is never changing on a whim.*

Lý do là phải xây lại mục lục.  
*The index would need a full rebuild.*

## 4.3. Lọc kèm tìm kiếm ở quy mô lớn
*4.3. Filtering alongside search at large scale*

Loại chính nó là việc hữu ích.  
*Self-exclusion is useful.*

Bạn lọc theo id khác cái đang xem.  
*You filter on an id different from the one being viewed.*

Lọc theo loại và khu vực cũng hữu ích.  
*Filtering by type and region is useful too.*

Cassandra lại có ràng buộc riêng.  
*Cassandra has its own restrictions.*

Bạn phải thiết kế theo câu hỏi.  
*You must design around the queries.*

Bạn phải tránh quét cả kho.  
*You must avoid scanning the whole store.*

Cách thực chiến là **thu hẹp bằng khóa** trong khả năng cho phép.  
*The practical approach narrows things down by key where possible.*

Ví dụ là thiết kế để tìm trong một danh mục.  
*An example is designing for search within one category.*

Phần còn lại được lọc ở app.  
*The rest gets filtered on the app side.*

**Đừng biến tìm kiếm thành quét cả cụm.**  
*Do not turn a search into a full cluster scan.*

## 4.4. Cassandra vs MongoDB về cách đo
*4.4. Cassandra versus MongoDB on measures*

Cả hai đều có đủ ba cách đo.  
*Both have all three measures.*

Ý nghĩa của chúng ở hai bên là như nhau.  
*Their meanings are the same on both sides.*

| Tiêu chí / Criterion | Cassandra | MongoDB |
|---|---|---|
| Cosine | `cosine` (mặc định, 0..1) / `cosine` (default, 0..1) | `cosine` |
| Dot product | `dot_product` (cần chuẩn hóa) / `dot_product` (needs normalization) | `dotProduct` (cần chuẩn hóa) / `dotProduct` (needs normalization) |
| Euclidean | `euclidean` | `euclidean` |
| Chọn ở đâu / Where you choose it | Lúc tạo mục lục SAI / At SAI index creation | Trong định nghĩa mục lục vector / In the vector index definition |
| Đổi cách đo / Changing the measure | Xóa và tạo lại mục lục / Drop and recreate the index | Sửa và xây lại mục lục / Edit and rebuild the index |

Nguyên tắc chung là **khớp cách đo với cách model được dạy**.  
*The general rule matches the measure to the model's training.*

Trong trường hợp không chắc, hãy mặc định **cosine**.  
*In case of doubt, default to cosine.*

## 4.5. Trả lời câu hỏi thiết kế (như phỏng vấn)
*4.5. Answering a design question (interview style)*

> **Đề:** *"Làm 'sản phẩm tương tự' cho sàn thời trang. Chọn cách đo similarity và giải thích."*  
> *Prompt: "Build a similar-products feature for a fashion marketplace. Pick a similarity measure and explain."*

Hãy trả lời theo 5 nhịp, đọc như văn nói.  
*Answer in five beats, spoken naturally.*

**1. Hỏi lại cho rõ.**  
*1. Ask clarifying questions.*

Vector đến từ model nào?  
*Which model do the vectors come from?*

Model đó được dạy theo cách đo gì?  
*Which measure was that model trained on?*

Vector đã chuẩn hóa chưa?  
*Are the vectors normalized yet?*

Đây là vector ảnh hay vector chữ?  
*Are these image vectors or text vectors?*

**2. Chọn cách đo.**  
*2. Choose the measure.*

Vector từ chữ nên dùng **cosine**.  
*Text vectors should use cosine.*

Bạn khỏi lo chuẩn hóa.  
*You stop worrying about normalization.*

Bạn cũng không sợ mô tả dài ngắn khác nhau.  
*You also stop fearing descriptions of differing lengths.*

Vector đã chuẩn hóa sẵn hợp với dot product.  
*Already-normalized vectors suit dot product.*

Nó nhanh và cho kết quả tương đương.  
*It is fast and gives equivalent results.*

Với vector ảnh, hãy cân nhắc euclidean tùy model.  
*For image vectors, consider euclidean depending on the model.*

**3. Chuẩn bị.**  
*3. Prepare.*

Bạn khai cột `VECTOR<FLOAT,N>`.  
*You declare a `VECTOR<FLOAT,N>` column.*

Bạn tạo mục lục SAI với cách đo đã chọn.  
*You create the SAI index with the chosen measure.*

Câu tìm dùng `ORDER BY ... ANN OF ... LIMIT`.  
*The query uses `ORDER BY ... ANN OF ... LIMIT`.*

Bạn nhớ **loại chính nó**.  
*You remember the self-exclusion.*

Bạn dùng **cùng** cách đo để hiển thị điểm.  
*You use the same measure for the displayed score.*

**4. Quy mô và vận hành.**  
*4. Scale and operations.*

Bạn thu hẹp tìm kiếm bằng danh mục.  
*You narrow the search by category.*

Bạn đo chất lượng mỗi lần đổi cách đo.  
*You measure quality on every measure change.*

Bạn **không đổi tùy hứng**.  
*You never change on a whim.*

Xây lại mục lục rất tốn.  
*Rebuilding the index is costly.*

Hãy nói rõ lựa chọn của bạn.  
*State your choice out loud.*

*"Tôi chọn cosine vì vector chữ của tôi được dạy theo nó."*  
*"I choose cosine because my text vectors were trained on it."*

*"Cosine không bị ảnh hưởng bởi mô tả dài hay ngắn."*  
*"Cosine is unaffected by long or short descriptions."*

*"Tôi KHÔNG trộn cách đo, để điểm với thứ tự luôn khớp nhau."*  
*"I do NOT mix measures, so the score and the ordering always agree."*

> Điểm ăn tiền nằm ở ba thứ.  
> *The winning points come from three things.*
>
> Thứ nhất là gắn cách đo với **model và tình trạng đã-chuẩn-hóa-chưa**.  
> *The first is tying the measure to the model and its normalization state.*
>
> Thứ hai là biết **ba cách đo hòa nhau sau khi chuẩn hóa**.  
> *The second is knowing the three measures agree after normalization.*
>
> Thứ ba là nắm vững **quy tắc khớp cách đo**.  
> *The third is mastering the matching rule.*

## ✅ Nghỉ một chút — tự kiểm Chặng 4
*✅ Take a break — self-check for Leg 4*

**1. Vì sao "chọn cách đo" là quyết định khó sửa?**  
*1. Why is choosing a measure a hard-to-undo decision?*

**2. Với vector từ chữ, cách đo mặc định nên là gì?**  
*2. For text vectors, what should the default measure be?*

**Lý do là gì?**  
*What is the reason?*

**3. Nêu một câu trade-off bạn sẽ nói khi chọn cosine trong phỏng vấn.**  
*3. Give one trade-off sentence you would say when picking cosine in an interview.*

---

# Phần 5 — 🎯 Ôn nhanh trước khi phỏng vấn
*Part 5 — 🎯 A quick review before the interview*

## 5.1. Mười điều nếu chỉ nhớ được mười điều
*5.1. Ten things, if you can remember only ten*

**1.** Ba bước là chuẩn bị → đổ dữ liệu → tìm bằng `ANN OF`.  
*1. The three steps are prepare → load data → search with `ANN OF`.*

Bước chuẩn bị gồm tạo bảng và tạo mục lục.  
*The prepare step covers the table and the index.*

Bạn **chọn cách đo** ngay trong bước đó.  
*You choose the measure right in that step.*

**2.** Ba cách đo là dot product, cosine và euclidean.  
*2. The three measures are dot product, cosine and euclidean.*

Dot product tính hướng cộng độ dài.  
*Dot product counts direction plus length.*

Cosine chỉ tính hướng.  
*Cosine counts direction only.*

Euclidean tính khoảng cách.  
*Euclidean counts distance.*

**3.** Với Euclidean, **nhỏ là giống**.  
*3. With Euclidean, small means similar.*

Với cosine và dot product, **lớn là giống**.  
*With cosine and dot product, large means similar.*

**4.** Cách đo được chọn **lúc tạo mục lục**.  
*4. The measure is chosen at index creation time.*

Đổi nó nghĩa là xóa và làm lại.  
*Changing it means dropping and rebuilding.*

**5. Không trộn cách đo.**  
*5. Do not mix measures.*

Cách đo lúc tìm phải khớp mục lục.  
*The measure at search time must match the index.*

Đây chính là lỗi của video.  
*This is exactly the video's mistake.*

**6.** **Dot product cần chuẩn hóa.**  
*6. Dot product needs normalization.*

Quên chuẩn hóa sẽ cho rác âm thầm.  
*Forgetting it silently produces garbage.*

Cosine khỏi cần chuẩn hóa.  
*Cosine needs no normalization.*

**7.** Vector **đã chuẩn hóa** cho dot product bằng cosine.  
*7. For normalized vectors, dot product equals cosine.*

Euclidean khi đó cùng thứ tự với cosine.  
*Euclidean then shares cosine's ordering.*

**8.** Khác biệt giữa ba cách đo **chỉ đáng kể với vector chưa chuẩn hóa**.  
*8. The three measures differ meaningfully only for unnormalized vectors.*

**9. Hãy loại chính nó** bằng id khác cái đang xem.  
*9. Exclude the item itself by an id different from the one being viewed.*

Nếu không, nó luôn đứng đầu.  
*Otherwise it always ranks first.*

**10.** Không chắc thì hãy dùng **cosine**.  
*10. When in doubt, use cosine.*

Hãy khớp nó với cách model được dạy.  
*Match it to the model's training.*

## 5.2. Code cần thuộc lòng
*5.2. Code to know by heart*

**Tự tính ba cách đo bằng JavaScript — hay bị bảo viết tại chỗ.**  
*Computing the three measures in JavaScript — often asked for on the spot.*

```javascript
const dot    = (a,b) => a.reduce((s,x,i)=>s+x*b[i],0);   // tích vô hướng
// the dot product
const norm   = a => Math.hypot(...a);                     // độ dài mũi tên
// the arrow length
const cosine = (a,b) => dot(a,b)/(norm(a)*norm(b));       // hướng
// direction
const euclid = (a,b) => Math.hypot(...a.map((x,i)=>x-b[i])); // khoảng cách
// distance
```

**Câu tìm kiếm Cassandra dùng một cách đo nhất quán.**  
*The Cassandra query using one consistent measure.*

```sql
SELECT name, similarity_cosine(product_vector, [/*q*/]) AS sim
FROM recommendations.products
ORDER BY product_vector ANN OF [/*q*/]
LIMIT 5;
```

## 5.3. Ba câu ví von để nhớ
*5.3. Three analogies to remember*

**Cosine hỏi hai mũi tên có chỉ cùng hướng không, kệ dài ngắn.**  
*Cosine asks whether the two arrows point the same way, ignoring length.*

**Euclidean hỏi chúng cách nhau mấy mét.**  
*Euclidean asks how many metres apart they are.*

**Dot product là hướng nhân độ dài.**  
*Dot product is direction times length.*

**Chuẩn hóa làm mọi mũi tên dài bằng nhau.**  
*Normalizing makes every arrow the same length.*

**Ba cách đo khi đó bắt tay nhau.**  
*The three measures then shake hands.*

**Trộn cách đo là cân đồ trên cân này rồi đọc số trên cân khác.**  
*Mixing measures is weighing on one scale and reading another.*

## 5.4. Câu hỏi phỏng vấn + trả lời ngắn
*5.4. Interview questions with short answers*

**1. "Ba cách đo similarity khác nhau thế nào?"**  
*1. "How do the three similarity measures differ?"*

Dot product tính hướng cộng độ dài.  
*Dot product counts direction plus length.*

Cosine chỉ tính hướng và bỏ độ dài.  
*Cosine counts direction only and drops length.*

Euclidean tính khoảng cách thẳng.  
*Euclidean counts straight-line distance.*

Với Euclidean, nhỏ là giống.  
*With Euclidean, small means similar.*

Với hai cái kia, lớn là giống.  
*With the other two, large means similar.*

**2. "Chọn cách đo nào?"** *(câu trade-off)*  
*2. "Which measure do you pick?" (a trade-off question)*

Hãy khớp cách model được dạy.  
*Match the model's training.*

Với vector chữ, hãy chọn cosine.  
*For text vectors, pick cosine.*

Bạn khỏi lo chuẩn hóa.  
*You avoid the normalization worry.*

Với vector đã chuẩn hóa sẵn, hãy chọn dot product.  
*For already-normalized vectors, pick dot product.*

Nó nhanh và tương đương cosine.  
*It is fast and equivalent to cosine.*

Với vector ảnh, bạn có thể chọn euclidean.  
*For image vectors, euclidean is possible.*

**3. "Được tính euclidean rồi sắp theo cosine không?"** *(bẫy — chính là lỗi video)*  
*3. "May I compute euclidean and then order by cosine?" (a trap — the video's exact mistake)*

Câu trả lời là **không**.  
*The answer is no.*

Cách đo lúc tìm phải khớp mục lục.  
*The measure at search time must match the index.*

Trộn hai cách làm điểm và thứ tự lệch nhau.  
*Mixing the two throws score and ordering out of sync.*

Chuyện đó gây hiểu nhầm.  
*That causes misunderstanding.*

**4. "Khi nào dot product bằng cosine?"** *(câu ăn điểm)*  
*4. "When does dot product equal cosine?" (a scoring question)*

Điều đó xảy ra với vector **đã chuẩn hóa** về độ dài 1.  
*It happens for vectors normalized to length 1.*

Khi đó dot product bằng cosine.  
*Dot product then equals cosine.*

Euclidean khi đó cùng thứ tự.  
*Euclidean then shares the same ordering.*

Khác biệt chỉ lộ ra lúc độ dài chênh nhau.  
*The difference shows only with differing lengths.*

**5. "Dùng dot product mà kết quả sai, vì sao?"**  
*5. "Dot product gives wrong results — why?"*

Vector của bạn chưa chuẩn hóa.  
*Your vectors are not normalized.*

Dot product thiên vị mũi tên dài.  
*Dot product favours long arrows.*

Kết quả là rác âm thầm.  
*The result is silent garbage.*

Hãy chuẩn hóa vector.  
*Normalize the vectors.*

Hoặc hãy chuyển sang cosine.  
*Or switch to cosine.*

**6. "Vì sao loại chính sản phẩm đang xem?"**  
*6. "Why exclude the product being viewed?"*

Nó giống chính nó 100%.  
*It is 100% identical to itself.*

Nó luôn đứng đầu danh sách.  
*It always tops the list.*

Gợi ý trở nên vô nghĩa.  
*The recommendation becomes meaningless.*

Hãy lọc theo id.  
*Filter by id.*

Cách tốt nhất là lọc ở app.  
*The best place is the app side.*

**7. "Đổi cách đo ở production tốn gì?"**  
*7. "What does changing the measure in production cost?"*

Cách đo gắn vào mục lục.  
*The measure is bound to the index.*

Bạn phải **xóa và xây lại mục lục**.  
*You must drop and rebuild the index.*

Việc đó rất tốn với dữ liệu lớn.  
*That is very costly with large data.*

Hãy chốt đúng ngay từ đầu.  
*Settle it correctly from the start.*

## 5.5. Vài câu "một dòng" nói ra là ghi điểm
*5.5. A few one-liners that score points*

*"Cosine hỏi hai mũi tên có cùng hướng không; Euclidean hỏi cách nhau bao xa; dot product hỏi cả hai."*  
*"Cosine asks about direction, Euclidean asks about distance, dot product asks about both."*

*"Vector đã chuẩn hóa thì ba cách đo bắt tay nhau — khác biệt chỉ lộ khi độ dài chênh."*  
*"Normalized vectors make the three measures shake hands, and differences appear only with length gaps."*

*"Đừng cân trên cân này rồi đọc số trên cân khác — cách đo lúc tìm phải khớp mục lục."*  
*"Do not weigh on one scale and read another — the search measure must match the index."*

*"Dot product không tha tội quên chuẩn hóa, và nó im lặng trả rác."*  
*"Dot product forgives no missing normalization, and it returns garbage in silence."*

*"Cách đo gắn vào mục lục — chọn sai là hẹn lịch xây lại, không phải sửa một dòng."*  
*"The measure is bound to the index, so a wrong pick books a rebuild rather than a one-line fix."*

*"Quên loại chính nó thì 'sản phẩm tương tự' số một luôn là chính nó."*  
*"Forget the self-exclusion and the number one similar product is always itself."*

---

### 📌 Ghi nhớ nhanh (giữa 2026)
*📌 Quick reminders (mid-2026)*

**Sửa lại video gốc.**  
*A correction to the original video.*

**Không trộn cách đo.**  
*Do not mix measures.*

Hàm similarity lúc tìm phải khớp cách đo của mục lục.  
*The similarity function at search time must match the index's measure.*

**Cassandra 5.0 có ba cách đo.**  
*Cassandra 5.0 offers three measures.*

`cosine` là mặc định, cho điểm 0..1, khỏi chuẩn hóa.  
*`cosine` is the default, scores 0..1, and needs no normalization.*

`dot_product` cần chuẩn hóa.  
*`dot_product` needs normalization.*

`euclidean` là cách đo thứ ba.  
*`euclidean` is the third measure.*

Bạn chọn cách đo lúc tạo mục lục SAI.  
*You choose the measure at SAI index creation.*

Đổi cách đo nghĩa là xóa và làm lại.  
*Changing it means dropping and rebuilding.*

Bên dưới là **HNSW**.  
*Underneath sits HNSW.*

Cú pháp là `ORDER BY cột ANN OF [vector] LIMIT k`.  
*The syntax is `ORDER BY column ANN OF [vector] LIMIT k`.*

Bạn thêm `similarity_cosine` để lấy điểm.  
*You add `similarity_cosine` to get the score.*

**Quan hệ giữa ba cách đo.**  
*The relationship between the three measures.*

Vector đã chuẩn hóa cho dot product bằng cosine.  
*Normalized vectors make dot product equal cosine.*

Euclidean khi đó cùng thứ tự.  
*Euclidean then shares the same ordering.*

Khác biệt chỉ đáng kể với vector chưa chuẩn hóa.  
*The difference matters only for unnormalized vectors.*

**Muốn chắc, hãy xem tài liệu chính thức.**  
*For certainty, check the official documentation.*

Địa chỉ là cassandra.apache.org/doc và docs.datastax.com.  
*The addresses are cassandra.apache.org/doc and docs.datastax.com.*
