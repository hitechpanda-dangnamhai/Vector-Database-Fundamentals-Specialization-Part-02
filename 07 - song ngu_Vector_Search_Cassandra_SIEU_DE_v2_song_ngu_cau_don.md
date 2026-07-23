# Vector Search trong Cassandra — BẢN SIÊU DỄ (v2)
*Vector Search in Cassandra — THE SUPER EASY EDITION (v2)*

### Đọc chậm, mỗi lần một ý nhỏ. Không cần biết trước gì cả.
*Read slowly, one small idea at a time. You need no prior knowledge.*

> **Đọc thế nào cho đỡ mệt**  
> ***How to read this without getting tired***
>
> Hãy đọc từ trên xuống.  
> *Read from top to bottom.*
>
> Bạn đừng nhảy cóc.  
> *Do not skip around.*
>
> Mỗi phần chỉ dạy **một ý**.  
> *Each part teaches only **one idea**.*
>
> Bạn gặp một từ tiếng Anh.  
> *You meet an English word.*
>
> Tôi luôn dịch từ đó ngay tại chỗ.  
> *I always translate that word on the spot.*
>
> Tôi luôn ví von ngay tại chỗ.  
> *I always give an analogy on the spot.*
>
> Bạn thấy nặng đầu.  
> *You feel your head getting heavy.*
>
> Hãy dừng ở cuối mỗi phần "✅".  
> *Stop at the end of any "✅" part.*
>
> Sau đó hãy nghỉ.  
> *Then take a break.*

> **Bài này rốt cuộc dạy gì?**  
> ***So what does this lesson actually teach?***
>
> Bài này dạy cách làm một tính năng.  
> *This lesson teaches you how to build one feature.*
>
> Tính năng đó là *"khách xem một đôi giày → tự động gợi ý vài đôi na ná."*  
> *The feature is *"a customer views one pair of shoes → the system suggests a few similar pairs."**
>
> Ta làm nó **ngay bên trong Cassandra**.  
> *We build it **right inside Cassandra**.*
>
> Ta không cần thêm phần mềm nào khác.  
> *We need no other software.*

> ## ⚠️ HAI CHỖ VIDEO GỐC NÓI SAI — nhớ trước, kẻo học nhầm
> *⚠️ TWO THINGS THE ORIGINAL VIDEO GOT WRONG — learn them first*
>
> Hai câu này hay bị hỏi bẫy lúc phỏng vấn.  
> *These two points are common trick questions in interviews.*
>
> Bạn hãy khắc vào đầu ngay.  
> *Burn them into your memory right now.*
>
> **Sai 1: tên cái "mục lục" là SAI.**  
> ***Mistake 1: the name of the "index" is SAI.***
>
> **Tên đó không phải "SAS".**  
> ***That name is not "SAS".***
>
> Cái giúp Cassandra tìm nhanh có tên là **SAI**.  
> *The thing that helps Cassandra search fast is called **SAI**.*
>
> Video đọc nhầm thành "SAS".  
> *The video misreads it as "SAS".*
>
> Hãy nhớ **S-A-I**.  
> *Remember **S-A-I**.*
>
> **Sai 2: tìm giống nhau KHÔNG dùng dấu `=`.**  
> ***Mistake 2: a similarity search does NOT use `=`.***
>
> **Tìm giống nhau cũng không dùng dấu `>=`.**  
> ***A similarity search does not use `>=` either.***
>
> Video bảo dùng `=` (bằng) hoặc `>=` (lớn hơn hoặc bằng).  
> *The video says to use `=` (equal) or `>=` (greater or equal).*
>
> Điều này **sai**.  
> *This is **wrong**.*
>
> Câu lệnh đúng luôn có ba chữ **`ANN OF`**.  
> *The correct statement always has the three letters **`ANN OF`**.*
>
> Câu lệnh đúng luôn có một chữ **`LIMIT`**.  
> *The correct statement always has one **`LIMIT`**.*
>
> Ví dụ là *"cho tôi 5 thứ gần giống cái này nhất."*  
> *An example is *"give me the 5 things most similar to this one."**
>
> Chi tiết nằm ở phần sau.  
> *The details come later.*

---

# Phần 0 — 🗺️ Đường đi của cả bài
*Part 0 — 🗺️ The route through the whole lesson*

Bài có bốn chặng.  
*The lesson has four stages.*

Bạn đi lần lượt từng chặng.  
*You go through them one by one.*

- 🟢 **Chặng 1 (Dễ nhất):** Bạn hiểu bài toán.  
  *🟢 **Stage 1 (Easiest):** You understand the problem.*

  Bạn hiểu **"vector" là gì** bằng ví dụ đời thường.  
  *You understand **what a "vector" is** through an everyday example.*

- 🟡 **Chặng 2 (Bắt tay làm):** Bạn làm đủ **4 bước**.  
  *🟡 **Stage 2 (Hands-on):** You do all **4 steps**.*

  Bạn gõ câu lệnh cho **đúng**.  
  *You type the statement **correctly**.*

  Bạn chạy thử.  
  *You run a test.*

- 🔴 **Chặng 3 (Hiểu sâu hơn):** Bạn biết lý do nó chạy nhanh.  
  *🔴 **Stage 3 (Deeper):** You learn the reason for its speed.*

  Bạn học **một quy tắc vàng**.  
  *You learn **one golden rule**.*

  Quy tắc đó là đừng sửa hoặc xóa vector.  
  *That rule is never to edit or delete a vector.*

- 🟣 **Chặng 4 (Tư duy sếp):** Bạn biết lúc nào nên dùng Cassandra.  
  *🟣 **Stage 4 (Manager thinking):** You know when to use Cassandra.*

  Bạn biết lúc nào nên dùng cái khác.  
  *You know when to use something else.*

  Bạn biết cách trả lời phỏng vấn.  
  *You know how to answer in an interview.*

---

# Phần 1 — 🟢 Chặng 1: Hiểu bài toán và "vector"
*Part 1 — 🟢 Stage 1: Understanding the problem and the "vector"*

## 1.1. Câu chuyện mở đầu
*1.1. The opening story*

Bạn bán giày online.  
*You sell shoes online.*

Một khách đang xem **đôi sneaker trắng**.  
*A customer is viewing **a white sneaker**.*

Bạn muốn màn hình hiện thêm dòng chữ *"Bạn có thể thích mấy đôi này"*.  
*You want the screen to also show the line *"You might like these pairs"*.*

Mấy đôi đó phải **na ná** đôi khách đang xem.  
*Those pairs must be **similar** to the pair the customer is viewing.*

Cách cũ là **tìm theo chữ**.  
*The old way is **searching by words**.*

Hệ thống dò các sản phẩm có chữ "sneaker" và "trắng".  
*The system looks for products containing the words "sneaker" and "trắng".*

Cách này rất **ngốc**.  
*This way is very **dumb**.*

Hãy xét một đôi ghi là "giày thể thao màu kem".  
*Consider a pair labeled "giày thể thao màu kem".*

Đôi này **rất giống** về kiểu dáng.  
*This pair is **very similar** in style.*

Đôi này **không trùng chữ**.  
*This pair **shares no words**.*

Hệ thống bỏ qua nó.  
*The system skips it.*

Vấn đề nằm ở đây.  
*Here is the problem.*

**Máy cần hiểu "giống nhau".**  
***The machine needs to understand "similar".***

**Máy không cần "trùng chữ".**  
***The machine does not need "matching words".***

**Vector search** — tìm kiếm theo vector — làm được việc đó.  
***Vector search** can do exactly that.*

Giờ ta hiểu "vector" là gì trước.  
*Now let us first understand what a "vector" is.*

## 1.2. "Vector" là gì? — giải thích bằng bản đồ
*1.2. What is a "vector"? — explained with a map*

Hãy tưởng tượng một **tấm bản đồ**.  
*Imagine **a map**.*

Trên bản đồ, mỗi thành phố có một vị trí.  
*On the map, each city has one position.*

Hai thành phố **gần nhau** nằm cạnh nhau.  
*Two **nearby** cities sit next to each other.*

Hai thành phố **xa nhau** nằm cách xa nhau.  
*Two **distant** cities sit far apart.*

Bây giờ hãy làm điều tương tự với **sản phẩm**.  
*Now do the same thing with **products**.*

Ta đặt mỗi đôi giày lên một "tấm bản đồ ý nghĩa".  
*We place each pair of shoes onto a "map of meaning".*

Hai đôi **giống nhau** nằm **gần nhau**.  
*Two **similar** pairs sit **close together**.*

Hai đôi khác nhau nằm **xa nhau**.  
*Two different pairs sit **far apart**.*

- Sneaker trắng và sneaker hồng nằm **rất gần** nhau.  
  *A white sneaker and a pink sneaker sit **very close**.*

  Cả hai đều là sneaker.  
  *Both of them are sneakers.*

- Bốt da đen nằm **xa hẳn**.  
  *A black leather boot sits **far away**.*

  Nó có kiểu khác hẳn.  
  *It has a completely different style.*

Vị trí của mỗi sản phẩm trên bản đồ được viết bằng số.  
*The position of each product on that map is written in numbers.*

Dãy số đó chính là **vector** — một dãy số chỉ vị trí.  
*That list of numbers is the **vector**.*

Người ta còn gọi nó là **embedding**.  
*People also call it an **embedding**.*

Ta đọc từ này là "em-bét-đinh".  
*In Vietnamese this word is read as "em-bét-đinh".*

Nghĩa của nó là "đặt sản phẩm vào bản đồ".  
*Its meaning is "placing a product onto the map".*

> **Cách nhớ**  
> ***A way to remember***
>
> Vector hoặc embedding là **"tọa độ ý nghĩa"** của một sản phẩm.  
> *A vector or embedding is the **"coordinate of meaning"** of a product.*
>
> Hai sản phẩm giống nhau có tọa độ gần nhau.  
> *Two similar products have nearby coordinates.*

Vậy việc tìm "sản phẩm na ná" trở thành **tìm các điểm gần nhất trên bản đồ**.  
*So finding "similar products" becomes **finding the nearest points on the map**.*

Máy làm việc này cực nhanh.  
*The machine does this extremely fast.*

Lý do là nó chỉ đo khoảng cách.  
*The reason is its work is only distance measurement.*

## 1.3. Ai vẽ ra tọa độ đó?
*1.3. Who draws those coordinates?*

Bạn không tự nghĩ ra dãy số.  
*You do not invent the list of numbers yourself.*

Có một **model** làm hộ.  
*A **model** does it for you.*

> **Model — mô hình**  
> ***Model***
>
> Model là một chương trình AI đã được "dạy" sẵn.  
> *A model is an AI program trained in advance.*
>
> Bạn đưa cho nó mô tả *"đôi sneaker trắng bằng da"*.  
> *You hand it the description *"a white leather sneaker"*.*
>
> Nó trả về một dãy số.  
> *It returns a list of numbers.*
>
> Dãy số đó là tọa độ.  
> *That list of numbers is a coordinate.*
>
> Hãy coi nó như **một cái máy dịch**.  
> *Think of it as **a translation machine**.*
>
> Nó dịch từ "chữ mô tả" sang "tọa độ trên bản đồ".  
> *It translates from "description text" into "a coordinate on the map".*

Model quyết định độ dài của dãy số.  
*The model decides the length of the list.*

Số lượng con số gọi là **số chiều**.  
*The count of numbers is called the **number of dimensions**.*

Tiếng Anh gọi nó là **dimension**.  
*In English it is called the **dimension**.*

Ví dụ có model cho 512 số.  
*For example, one model gives 512 numbers.*

Có model khác cho 1536 số.  
*Another model gives 1536 numbers.*

Trong bài này, ta **giả vờ chỉ có 3 số**.  
*In this lesson, we **pretend there are only 3 numbers**.*

Cách này giúp bạn dễ nhìn.  
*This choice keeps things easy to see.*

- Sneaker trắng → `[0.9, 0.1, 0.8]`  
  *White sneaker → `[0.9, 0.1, 0.8]`*

- Sneaker hồng → `[0.8, 0.1, 0.7]`  ← nhìn là thấy gần sneaker trắng  
  *Pink sneaker → `[0.8, 0.1, 0.7]`  ← clearly close to the white sneaker*

- Bốt da đen → `[0.1, 0.9, 0.2]`  ← khác hẳn  
  *Black leather boot → `[0.1, 0.9, 0.2]`  ← completely different*

## 1.4. Hai từ nữa cần làm quen (chỉ cần gật đầu)
*1.4. Two more words to meet (a nod is enough)*

> **ANN — hàng xóm gần nhất tính gần đúng**  
> ***ANN — approximate nearest neighbor***
>
> ANN là viết tắt của *Approximate Nearest Neighbor*.  
> *ANN is short for *Approximate Nearest Neighbor*.*
>
> Đây là cách máy tìm "mấy điểm gần nhất" **rất nhanh**.  
> *This is how the machine finds "the nearest points" **very fast**.*
>
> Nó chấp nhận sai lệch tí xíu.  
> *It accepts a tiny error.*
>
> Nó đổi sai lệch đó lấy tốc độ.  
> *It trades that error for speed.*
>
> Cassandra dùng cách này.  
> *Cassandra uses this approach.*

> **SAI — mục lục giúp tìm nhanh**  
> ***SAI — the index that makes search fast***
>
> SAI là cái "mục lục" giúp tìm nhanh.  
> *SAI is the "index" that makes search fast.*
>
> Nó giống mục lục cuối sách.  
> *It is like the index at the back of a book.*
>
> Bạn khỏi phải lật từng trang.  
> *You avoid flipping through every page.*
>
> Nhắc lại: tên của nó **KHÔNG** phải "SAS".  
> *A reminder: its name is **NOT** "SAS".*

> **Một điểm dễ nhớ và hay bị hỏi**  
> ***An easy point that gets asked a lot***
>
> Có hai kiểu tìm hàng xóm.  
> *There are two ways to find neighbors.*
>
> Kiểu **chính xác 100%** chạy chậm.  
> *The **100% exact** way is slow.*
>
> Kiểu **gần đúng** chạy nhanh.  
> *The **approximate** way is fast.*
>
> Kiểu gần đúng chính là **ANN**.  
> *The approximate way is exactly **ANN**.*
>
> **Cassandra chỉ có kiểu ANN.**  
> ***Cassandra only has the ANN way.***
>
> Nó **không** có kiểu chính xác 100% cho vector.  
> *It has **no** 100% exact mode for vectors.*

## 1.5. Bốn bước — cả bài chỉ có bấy nhiêu
*1.5. Four steps — the whole lesson is just this*

```
Bước 1: Làm cái bảng, có một cột để chứa vector.
Step 1: Create the table with one column for the vector.

Bước 2: Làm "mục lục" (SAI) cho cột vector đó.
Step 2: Create the "index" (SAI) for that vector column.

Bước 3: Đổ dữ liệu vào (dùng model biến mô tả thành vector, rồi lưu).
Step 3: Load the data (use the model to turn a description into a vector, then store it).

Bước 4: Hỏi: "cho tôi vài thứ gần giống cái này nhất".
Step 4: Ask: "give me a few things most similar to this one".
```

Bốn bước này lặp lại suốt bài.  
*These four steps repeat throughout the lesson.*

Cứ nhớ khung này.  
*Just remember this frame.*

## 1.6. Nhìn thử câu lệnh (chưa cần hiểu hết)
*1.6. A first look at the statements (full understanding not required yet)*

Cassandra nghe lệnh bằng **CQL**.  
*Cassandra takes commands in **CQL**.*

CQL là một ngôn ngữ gõ lệnh.  
*CQL is a command language.*

Nó trông giống tiếng Anh.  
*It looks like English.*

Bạn hãy đọc lướt cho quen mặt.  
*Skim it just to get familiar.*

```sql
-- Bước 1: làm bảng, cột "embedding" chứa vector 3 số
-- Step 1: create the table, the "embedding" column holds a 3-number vector
CREATE TABLE product_embeddings (
  product_id int PRIMARY KEY,     -- mã số riêng của mỗi sản phẩm / unique id of each product
  name       text,                -- tên / name
  embedding  VECTOR<FLOAT, 3>     -- cột chứa vector (3 số cho dễ; thật thì 512...) / the vector column (3 numbers for simplicity; really 512...)
);

-- Bước 2: làm "mục lục" SAI cho cột vector
-- Step 2: create the SAI "index" for the vector column
CREATE INDEX product_embedding_index
  ON product_embeddings(embedding) USING 'sai';

-- Bước 3: đổ 3 sản phẩm vào
-- Step 3: load 3 products in
INSERT INTO product_embeddings (product_id, name, embedding)
VALUES (1, 'White Sneaker', [0.9, 0.1, 0.8]);
INSERT INTO product_embeddings (product_id, name, embedding)
VALUES (2, 'Pink Sneaker',  [0.8, 0.1, 0.7]);
INSERT INTO product_embeddings (product_id, name, embedding)
VALUES (3, 'Black Boot',    [0.1, 0.9, 0.2]);

-- Bước 4: "cho tôi 2 thứ gần giống [0.88, 0.12, 0.79] nhất"
-- Step 4: "give me the 2 things closest to [0.88, 0.12, 0.79]"
SELECT name FROM product_embeddings
ORDER BY embedding ANN OF [0.88, 0.12, 0.79]
LIMIT 2;
```

Hãy để ý câu cuối.  
*Pay attention to the last statement.*

Nó có **`ANN OF`** — nghĩa là cho tôi thứ gần giống.  
*It has **`ANN OF`**, meaning "give me the similar things".*

Nó có **`LIMIT 2`** — nghĩa là lấy 2 cái.  
*It has **`LIMIT 2`**, meaning "take 2 of them".*

Câu này **không có** dấu `=` hay `>=` nào cả.  
*This statement has **no** `=` or `>=` at all.*

Hãy ghi nhớ hình dáng câu này.  
*Memorize the shape of this statement.*

> **`VECTOR<FLOAT, 3>` là gì?**  
> ***What is `VECTOR<FLOAT, 3>`?***
>
> Đây là kiểu cột "chứa một dãy 3 số thực".  
> *This is a column type holding "a list of 3 real numbers".*
>
> **FLOAT** là số có phần lẻ.  
> ***FLOAT** means a number with a decimal part.*
>
> Ví dụ là 0.9.  
> *An example is 0.9.*
>
> Số 3 nghĩa là có 3 số.  
> *The 3 means there are 3 numbers.*
>
> Trong thực tế bạn thay 3 bằng 512 hoặc 1536.  
> *In real life you replace 3 with 512 or 1536.*

## ✅ Nghỉ một chút — tự kiểm Chặng 1
*✅ Take a short break — self-check for Stage 1*

1. Bằng lời của bạn, **vector / embedding** là gì?  
   *In your own words, what is a **vector / embedding**?*

   Gợi ý: đó là "tọa độ ý nghĩa" trên một bản đồ.  
   *Hint: it is a "coordinate of meaning" on a map.*

2. "Tìm sản phẩm na ná" thực chất là tìm gì trên bản đồ đó?  
   *What does "finding similar products" really look for on that map?*

3. Hãy kể **4 bước**.  
   *List the **4 steps**.*

   Câu lệnh tìm kiếm có hai chữ khóa nào?  
   *Which two keywords appear in the search statement?*

   Hai chữ đó không phải `=` hoặc `>=`.  
   *Those two are not `=` or `>=`.*

---

# Phần 2 — 🟡 Chặng 2: Bắt tay làm 4 bước
*Part 2 — 🟡 Stage 2: Getting hands-on with the 4 steps*

> Chặng 1 cho bạn bức tranh tổng thể.  
> *Stage 1 gave you the big picture.*
>
> Giờ hãy làm từng bước cho chắc tay.  
> *Now work through each step for real practice.*
>
> Hãy tránh mấy lỗi hay gặp.  
> *Avoid the common mistakes.*

## Bước 1 — Làm bảng chứa vector
*Step 1 — Create the table that holds the vector*

Đây là điều hay.  
*Here is the nice part.*

Cột vector nằm **chung bảng** với thông tin thường.  
*The vector column sits in the **same table** as the ordinary information.*

Thông tin thường là tên, giá, loại.  
*The ordinary information is the name, the price, and the category.*

Bạn **không cần** một kho riêng cho vector.  
*You **do not need** a separate store for vectors.*

```sql
CREATE TABLE product_embeddings (
  product_id int PRIMARY KEY,
  name       text,
  category   text,
  price      decimal,
  embedding  VECTOR<FLOAT, 512>     -- 512 số, vì model ta dùng cho 512 số / 512 numbers, because our model gives 512 numbers
);
```

> Hãy chọn số chiều **đúng bằng số của model**.  
> *Choose a dimension **exactly equal to the model's number**.*
>
> Model cho 512 số.  
> *The model gives 512 numbers.*
>
> Khi đó cột phải là 512.  
> *In that case the column must be 512.*
>
> Sai số chiều gây lỗi ngay.  
> *A wrong dimension causes an immediate error.*
>
> 🧩 Bạn đã có bảng cũ.  
> *🧩 You already have an old table.*
>
> Bạn muốn thêm cột vector.  
> *You want to add a vector column.*
>
> Chỉ cần một dòng: `ALTER TABLE ... ADD embedding VECTOR<FLOAT, 512>;`  
> *One line is enough: `ALTER TABLE ... ADD embedding VECTOR<FLOAT, 512>;`*

## Bước 2 — Làm "mục lục" SAI
*Step 2 — Create the SAI "index"*

```sql
-- Cách của Apache Cassandra:
-- The Apache Cassandra way:
CREATE INDEX product_embedding_index
  ON product_embeddings(embedding) USING 'sai';
```

Có hai điều cần nhớ.  
*There are two things to remember.*

- **SAI** tự cập nhật khi dữ liệu thay đổi.  
  ***SAI** updates itself whenever the data changes.*

  Bạn không phải làm lại bằng tay.  
  *You never rebuild it by hand.*

- Lúc tạo mục lục, bạn chọn **cách đo độ giống**.  
  *When creating the index, you choose the **similarity measure**.*

  Cách phổ biến nhất tên là **cosine**.  
  *The most common one is called **cosine**.*

  Ta đọc từ này là "cô-sin".  
  *In Vietnamese this word is read as "cô-sin".*

  Bạn muốn đổi cách đo sau khi đã chọn.  
  *You want to change the measure after choosing it.*

  Khi đó bạn phải **xóa mục lục đi làm lại**.  
  *In that case you must **drop the index and rebuild it**.*

  Hãy chọn cho đúng từ đầu.  
  *Choose correctly from the start.*

> **"Cách đo độ giống" là gì?**  
> ***What is a "similarity measure"?***
>
> Đó là công thức tính "hai điểm gần nhau cỡ nào".  
> *It is the formula for "how close two points are".*
>
> Có mấy công thức là `cosine`, `dot_product` và `euclidean`.  
> *The available formulas are `cosine`, `dot_product`, and `euclidean`.*
>
> Người ta hay dùng **cosine**.  
> *People usually pick **cosine**.*
>
> Lý do là nó dễ và an toàn.  
> *The reason is its simplicity and safety.*
>
> Phần 2.5 nói kỹ hơn.  
> *Section 2.5 covers this in detail.*

## Bước 3 — Đổ dữ liệu vào (bằng Node.js)
*Step 3 — Load the data in (with Node.js)*

Việc này gồm hai phần nhỏ.  
*This work has two small parts.*

(a) Bạn nhờ model biến mô tả thành vector.  
*(a) You ask the model to turn a description into a vector.*

(b) Bạn lưu vector vào Cassandra.  
*(b) You store the vector in Cassandra.*

```javascript
// Cài đồ nghề trước (chạy 1 lần trong terminal):
// Install the tools first (run once in the terminal):
// npm install cassandra-driver @tensorflow/tfjs-node @tensorflow-models/universal-sentence-encoder

const cassandra = require("cassandra-driver");                              // đồ nghề nối tới Cassandra / the driver that connects to Cassandra
const use = require("@tensorflow-models/universal-sentence-encoder");       // model biến chữ -> vector / the model that turns text into vectors
require("@tensorflow/tfjs-node");

// Kết nối tới Cassandra
// Connect to Cassandra
const client = new cassandra.Client({
  contactPoints: ["127.0.0.1"],       // địa chỉ máy Cassandra / the address of the Cassandra machine
  localDataCenter: "datacenter1",
  keyspace: "vector_search",
});

// Ba sản phẩm mẫu, mỗi cái có một câu mô tả
// Three sample products, each with one description sentence
const products = [
  { id: 1, name: "White Sneaker", desc: "classic white leather sneakers" },
  { id: 2, name: "Pink Sneaker",  desc: "pink casual running sneakers" },
  { id: 3, name: "Black Boot",    desc: "heavy black leather winter boots" },
];

async function loadData() {
  const model = await use.load();               // (a) tải model về / (a) download the model
  const descs = products.map(p => p.desc);      //     lấy ra 3 câu mô tả / take out the 3 descriptions
  const t = await model.embed(descs);           //     model biến 3 câu -> 3 vector / the model turns 3 sentences into 3 vectors
  const vectors = t.arraySync();                //     đổi sang dạng mảng số thường / convert into a plain number array
  t.dispose();                                  //     dọn bộ nhớ tạm / free the temporary memory

  // (b) lưu từng sản phẩm kèm vector vào Cassandra
  // (b) store each product together with its vector in Cassandra
  const q = "INSERT INTO product_embeddings (product_id, name, embedding) VALUES (?, ?, ?)";
  for (let i = 0; i < products.length; i++) {
    await client.execute(q, [products[i].id, products[i].name, vectors[i]], { prepare: true });
  }
  console.log("Xong, đã lưu vector.");
}
```

> Dấu **`?`** là "ô trống điền sau".  
> *The **`?`** is a "blank to be filled in later".*
>
> Nó an toàn hơn cách ghép chuỗi tay.  
> *It is safer than hand-built string concatenation.*
>
> Đừng lo mấy dòng `dispose` và `prepare`.  
> *Do not worry about the `dispose` and `prepare` lines.*
>
> Đó là phần dọn dẹp và tối ưu.  
> *Those are cleanup and optimization.*
>
> Đó không phải trọng tâm.  
> *Those are not the main point.*

## Bước 4 — Hỏi "cho tôi thứ gần giống nhất" (câu lệnh ĐÚNG)
*Step 4 — Ask "give me the most similar things" (the CORRECT statement)*

```javascript
async function search(cauTimKiem, k = 3) {
  const model = await use.load();
  const t = await model.embed([cauTimKiem]);    // biến câu tìm kiếm thành 1 vector / turn the search sentence into 1 vector
  const qVec = t.arraySync()[0];
  t.dispose();

  // Câu lệnh ĐÚNG: có ANN OF và LIMIT. similarity_cosine để lấy ĐIỂM giống mà khoe ra.
  // The CORRECT statement: it has ANN OF and LIMIT. similarity_cosine fetches the similarity SCORE to display.
  const cql = `
    SELECT name, similarity_cosine(embedding, ?) AS score
    FROM product_embeddings
    ORDER BY embedding ANN OF ?
    LIMIT ?`;
  const res = await client.execute(cql, [qVec, qVec, k], { prepare: true });
  res.rows.forEach(r => console.log(`${r.score.toFixed(3)}  ${r.name}`));
}

// search("comfortable sneakers for running")
// -> hai đôi Sneaker lên đầu, Black Boot xuống cuối
// -> the two Sneakers come first, Black Boot goes last
```

Bạn gõ thẳng CQL không qua Node.js.  
*You type CQL directly without Node.js.*

Khi đó câu lệnh gọn thế này.  
*In that case the statement is this compact.*

```sql
SELECT name, similarity_cosine(embedding, [/*vector câu hỏi / the query vector*/]) AS score
FROM product_embeddings
ORDER BY embedding ANN OF [/*vector câu hỏi / the query vector*/]
LIMIT 3;
```

> **Đọc câu lệnh như tiếng Việt**  
> ***Read the statement as plain language***
>
> *"Lấy tên và điểm giống, từ bảng sản phẩm, **sắp theo mức gần giống** [vector này], **lấy 3 cái** đầu."*  
> **"Take the name and the similarity score, from the product table, **sort by closeness** to [this vector], **take the first 3**."**
>
> Đó chính là `ORDER BY ... ANN OF ... LIMIT 3`.  
> *That is exactly `ORDER BY ... ANN OF ... LIMIT 3`.*

## 2.5. Điểm giống, và một cái bẫy im lặng
*2.5. The similarity score, and one silent trap*

- `similarity_cosine` cho ra **điểm từ 0 đến 1**.  
  *`similarity_cosine` produces a **score from 0 to 1**.*

  Điểm càng gần **1** thì càng giống.  
  *A score closer to **1** means more similar.*

- Đây là cách đúng.  
  *Here is the correct approach.*

  Bạn dùng `ANN OF ... LIMIT` để lấy vài cái gần nhất.  
  *You use `ANN OF ... LIMIT` to take the few nearest ones.*

  Sau đó bạn có thể xem điểm bằng `similarity_cosine`.  
  *After that you can check the score with `similarity_cosine`.*

  Bạn **không** dùng `>=` để lọc như video nói.  
  *You do **not** filter with `>=` the way the video says.*

> 🧩 **Cái bẫy im lặng**  
> *🧩 **The silent trap***
>
> Có một bước gọi là **normalize** — chuẩn hóa.  
> *There is a step called **normalize**.*
>
> Bước này kéo mọi vector về "cùng độ dài" trước khi so.  
> *This step pulls every vector to "the same length" before comparing.*
>
> Với **cosine**, bạn **khỏi lo**.  
> *With **cosine**, you **need not worry**.*
>
> Cosine tự làm bước đó.  
> *Cosine does that step by itself.*
>
> Bạn dùng công thức **dot_product**.  
> *You use the **dot_product** formula.*
>
> Bạn **quên** normalize.  
> *You **forget** to normalize.*
>
> Nó **không báo lỗi**.  
> *It reports **no error**.*
>
> Nó cứ trả về kết quả **sai bét**.  
> *It just returns **completely wrong** results.*
>
> Nó im re.  
> *It stays perfectly quiet.*
>
> Lỗi này rất khó phát hiện.  
> *This bug is very hard to spot.*
>
> → Người mới nên dùng **cosine** cho lành.  
> *→ A beginner should stick with **cosine** to stay safe.*

## 2.6. ⚠️ Ba lỗi hay gặp nhất
*2.6. ⚠️ The three most common mistakes*

1. **Bạn gõ `=` hoặc `>=` cho vector** theo video sai.  
   ***You type `=` or `>=` for a vector**, following the faulty video.*

   Kết quả là lỗi.  
   *The result is an error.*

   Hãy luôn dùng `ORDER BY cột ANN OF [vec] LIMIT k`.  
   *Always use `ORDER BY column ANN OF [vec] LIMIT k`.*

2. **Bạn quên `LIMIT`**.  
   ***You forget `LIMIT`**.*

   Kết quả là lỗi.  
   *The result is an error.*

   Câu ANN **bắt buộc** có `LIMIT`.  
   *An ANN statement **must** have `LIMIT`.*

   Lý do là nó trả về "vài cái gần nhất".  
   *The reason is its return of "the few nearest ones".*

   Bạn phải nói rõ "vài" là mấy.  
   *You must state how many "a few" means.*

3. **Bạn khai sai số chiều**.  
   ***You declare the wrong dimension**.*

   Kết quả là lỗi.  
   *The result is an error.*

   Cột khai 512 số.  
   *The column declares 512 numbers.*

   Khi đó vector đổ vào cũng phải 512 số.  
   *In that case the incoming vector must also have 512 numbers.*

   Hãy dùng cùng một model để khỏi lệch.  
   *Use the same model to avoid a mismatch.*

## ✅ Nghỉ một chút — tự kiểm Chặng 2
*✅ Take a short break — self-check for Stage 2*

1. Hãy viết câu CQL tìm 5 sản phẩm gần giống nhất.  
   *Write a CQL statement for the 5 most similar products.*

   Câu lệnh phải kèm điểm giống.  
   *The statement must include the similarity score.*

2. Vì sao người mới nên chọn **cosine**?  
   *Why should a beginner choose **cosine**?*

   Nhắc lại: có cái bẫy quên normalize.  
   *A reminder: there is the forgotten-normalize trap.*

3. Bạn chọn "cách đo độ giống" ở **bước nào**?  
   *At **which step** do you choose the "similarity measure"?*

   Việc đổi nó có dễ không?  
   *Is changing it easy?*

---

# Phần 3 — 🔴 Chặng 3: Hiểu sâu hơn một chút
*Part 3 — 🔴 Stage 3: Going a little deeper*

> Chặng 2 dạy cách làm.  
> *Stage 2 taught you how to do it.*
>
> Chặng này trả lời câu hỏi "vì sao".  
> *This stage answers the "why".*
>
> Chặng này cho bạn **một quy tắc vàng**.  
> *This stage gives you **one golden rule**.*
>
> Quy tắc đó rất dễ quên.  
> *That rule is very easy to forget.*
>
> Quy tắc đó rất quan trọng.  
> *That rule is very important.*

## 3.1. Vì sao tìm được nhanh?
*3.1. Why is the search fast?*

Bạn còn nhớ "mục lục" **SAI** chứ?  
*Do you still remember the **SAI** "index"?*

Máy có thể lật từng sản phẩm để so.  
*The machine could flip through every product to compare.*

Cách đó chậm khủng khiếp với hàng triệu món.  
*That way is terribly slow with millions of items.*

SAI giúp Cassandra **nhảy thẳng tới vùng gần đúng** trên bản đồ.  
*SAI lets Cassandra **jump straight to the roughly right region** on the map.*

Sau đó máy chỉ so vài ứng viên.  
*After that the machine compares only a few candidates.*

Bên trong nó dùng một cách xếp dữ liệu thông minh.  
*Inside, it uses a clever way of arranging the data.*

Cách đó tên là **HNSW** hoặc **JVector**.  
*That method is called **HNSW** or **JVector**.*

Bạn chỉ cần biết đây là "mẹo tổ chức để tìm hàng xóm nhanh".  
*You only need to know this is a "trick for organizing data to find neighbors fast".*

Bạn không cần thuộc nó.  
*You do not need to memorize it.*

## 3.2. Một điểm hơi ngược đời
*3.2. A slightly counter-intuitive point*

Bình thường Cassandra thích bạn hỏi **đúng địa chỉ**.  
*Normally Cassandra prefers a question with **an exact address**.*

Nó biết món nằm ở máy nào.  
*It knows which machine holds the item.*

Nó đi thẳng tới máy đó.  
*It goes straight to that machine.*

Tìm theo độ giống thì khác.  
*A similarity search is different.*

Máy **phải hỏi khắp các máy**.  
*The system **must ask every machine**.*

Sau đó máy gom kết quả lại.  
*After that it gathers the results.*

Lý do là "món giống nhất" có thể nằm ở bất kỳ đâu.  
*The reason is the possible location of "the most similar item" anywhere.*

Việc "hỏi khắp rồi gom" gọi là **fan-out** — tỏa ra rồi thu về.  
*The "ask everywhere and gather" work is called **fan-out**.*

Nó **tốn hơn** một chút.  
*It costs **a bit more**.*

Đây là mẹo cho nhanh.  
*Here is a trick for speed.*

Bạn **thu hẹp phạm vi** được.  
*You can **narrow the scope**.*

Khi đó bạn nên làm.  
*In that case you should do it.*

V� dụ là *"chỉ tìm trong danh mục giày thể thao"*.  
*An example is *"search only inside the sports shoe category"*.*

Máy khỏi phải lục cả kho.  
*The machine avoids digging through the whole warehouse.*

Kết quả là nhanh hơn.  
*The result is faster.*

## 3.3. ⭐ QUY TẮC VÀNG: đừng sửa, đừng xóa vector
*3.3. ⭐ THE GOLDEN RULE: do not edit, do not delete a vector*

Đây là điều **quan trọng nhất** của chặng này.  
*This is the **most important** thing in this stage.*

Đây cũng là chỗ khác biệt lớn nhất so với các database khác.  
*This is also the biggest difference from other databases.*

**Đây là câu chuyện để hiểu.**  
***Here is the story that makes it click.***

Cassandra ghi dữ liệu giống **đổ bê tông**.  
*Cassandra writes data like **pouring concrete**.*

Đổ xong thì nó **cứng lại**.  
*Once poured, it **hardens**.*

Bạn không sửa được nữa.  
*You cannot edit it anymore.*

Bạn muốn "sửa"?  
*You want to "edit" it?*

Nó **đổ một khối mới** đè lên.  
*It **pours a new block** on top.*

Bạn muốn "xóa"?  
*You want to "delete" it?*

Nó **dán một tờ giấy "đã bỏ"** lên khối cũ.  
*It **sticks a "discarded" note** onto the old block.*

Tờ giấy này tên là **tombstone** — bia mộ.  
*That note is called a **tombstone**.*

V��n đề nằm ở đây.  
*Here is the problem.*

Bạn **sửa hoặc xóa vector liên tục**.  
*You **edit or delete vectors constantly**.*

Khi đó **khối cũ và giấy "đã bỏ"** chồng chất lên nhau.  
*In that case **old blocks and "discarded" notes** pile up.*

Mỗi lần tìm kiếm, máy phải lội qua đống lộn xộn đó.  
*On every search, the machine wades through that mess.*

Hệ thống **chậm dần**.  
*The system **slows down over time**.*

Mục lục vector phải **dựng đi dựng lại**.  
*The vector index must be **rebuilt again and again**.*

Chi phí càng tốn hơn.  
*The cost climbs even higher.*

> **Quy tắc vàng nói kiểu dân dã**  
> ***The golden rule in plain words***
>
> *"Vector như bê tông đã đổ."*  
> **"A vector is like poured concrete."**
>
> *"Đừng đục lại."*  
> **"Do not chisel it open again."**
>
> Bạn cần đổi sản phẩm?  
> *You need to change a product?*
>
> Hãy **ghi một bản mới**.  
> ***Write a new record***.*
>
> Đừng sửa đè cái cũ.  
> *Do not overwrite the old one.*
>
> Cách làm "chỉ thêm, không sửa" này tên là **append-only** — chỉ nối thêm.  
> *This "only add, never edit" style is called **append-only**.*

## 3.4. Nhanh cỡ nào (nói đơn giản)
*3.4. How fast is it (in simple terms)*

- **Lưu một vector** rất nhanh.  
  ***Storing one vector** is very fast.*

  Máy chỉ thêm vào.  
  *The machine only appends.*

- **Tìm kiếm** nhanh nhờ mục lục.  
  ***Searching** is fast thanks to the index.*

  Nó cộng thêm chút chi phí fan-out.  
  *It adds a little fan-out cost.*

- **Tìm chính xác 100%** thì **không có**.  
  ***A 100% exact search* does **not exist** here.*

  Cassandra chỉ có kiểu gần đúng ANN.  
  *Cassandra only has the approximate ANN mode.*

- **Tìm "khác nhất"** là ngược lại của giống.  
  ***Finding "the most different"** is the opposite of similarity.*

  Cassandra **cũng không có** kiểu này.  
  *Cassandra **does not have** this mode either.*

## 3.5. ⚠️ Vài bẫy nhỏ
*3.5. ⚠️ A few small traps*

- **Vector toàn số 0** làm công thức cosine bị chia cho 0.  
  ***An all-zero vector** makes the cosine formula divide by 0.*

  Kết quả trở nên vô nghĩa.  
  *The result becomes meaningless.*

  Đừng lưu vector toàn số 0.  
  *Never store an all-zero vector.*

- **Bạn trộn công thức**.  
  ***You mix the formulas**.*

  Bạn làm mục lục bằng `cosine`.  
  *You build the index with `cosine`.*

  Lúc xem điểm bạn lại dùng `euclidean`.  
  *When reading the score you use `euclidean` instead.*

  Thứ tự đi một đằng.  
  *The ordering goes one way.*

  Điểm số đi một nẻo.  
  *The score goes another way.*

  Mọi thứ rối tung.  
  *Everything gets confusing.*

  Hãy dùng **một** công thức nhất quán.  
  *Use **one** consistent formula.*

- **Bạn sửa hoặc xóa vector nhiều**.  
  ***You edit or delete vectors a lot**.*

  Hệ thống chậm đi.  
  *The system slows down.*

  Quy tắc vàng đã nói điều này.  
  *The golden rule already covered this.*

- **Bạn quên `LIMIT`**.  
  ***You forget `LIMIT`**.*

  Kết quả là lỗi.  
  *The result is an error.*

## ✅ Nghỉ một chút — tự kiểm Chặng 3
*✅ Take a short break — self-check for Stage 3*

1. Vì sao SAI giúp tìm nhanh?  
   *Why does SAI make the search fast?*

   Vì sao máy không phải lật từng món?  
   *Why does the machine avoid flipping through every item?*

2. **fan-out** nghĩa là gì?  
   *What does **fan-out** mean?*

   Làm sao cho nó nhanh hơn?  
   *How do you make it faster?*

3. Hãy giải thích **quy tắc vàng "đừng sửa/xóa vector"** bằng ví dụ bê tông.  
   *Explain the **golden rule "do not edit or delete a vector"** with the concrete analogy.*

---

# Phần 4 — 🟣 Chặng 4: Tư duy "sếp" (chọn cái gì, vì sao)
*Part 4 — 🟣 Stage 4: Manager thinking (what to choose, and why)*

> Ba chặng trước dạy "làm thế nào".  
> *The three earlier stages taught "how to do it".*
>
> Chặng này dạy "chọn thế nào".  
> *This stage teaches "how to choose".*
>
> Điều đó phân biệt người biết làm với người ra quyết định được.  
> *That separates a doer from a decision maker.*

## 4.1. Điểm mạnh lớn nhất của Cassandra
*4.1. The biggest strength of Cassandra*

Bạn làm vector search **ngay trong Cassandra**.  
*You do vector search **right inside Cassandra**.*

Bạn được thừa hưởng hai thứ Cassandra vốn giỏi.  
*You inherit two things Cassandra is already good at.*

- **Hệ thống luôn bật và khó sập**.  
  ***The system is always on and hard to bring down**.*

  Lý do là Cassandra không có "một máy chủ chính".  
  *The reason is the absence of "one main server".*

  Không có máy nào chết kéo cả hệ theo.  
  *No single machine can take the whole system down.*

- **Cứ thêm máy là thêm sức** một cách đều đặn.  
  ***Every added machine adds capacity** in a steady way.*

  Hệ thống chịu được lượng dữ liệu khổng lồ.  
  *The system handles an enormous amount of data.*

Bạn **không phải** bê dữ liệu sang một phần mềm vector riêng.  
*You **do not have to** move the data into a separate vector product.*

Bạn không phải lo đồng bộ hai nơi.  
*You do not have to worry about syncing two places.*

Tất cả nằm một chỗ.  
*Everything sits in one place.*

**Đây là điểm phải để ý.**  
***Here is the point to watch.***

Tìm kiếm phải "hỏi khắp máy".  
*The search must "ask every machine".*

Tốc độ bị **cái máy chậm nhất** kéo xuống.  
*The speed gets dragged down by **the slowest machine**.*

Hiện tượng "một anh chậm làm cả nhóm chờ" tên là **tail latency**.  
*The "one slow guy makes everyone wait" effect is called **tail latency**.*

Nghĩa của nó là độ trễ ở phần đuôi.  
*Its meaning is the latency at the tail end.*

Hãy thu hẹp phạm vi khi có thể.  
*Narrow the scope whenever you can.*

## 4.2. Cassandra hay MongoDB cho vector? (bảng so cho dễ chọn)
*4.2. Cassandra or MongoDB for vectors? (a comparison table for easy choosing)*

| Câu hỏi / Question | MongoDB | Cassandra |
|---|---|---|
| Có tìm chính xác 100% không? / Is there a 100% exact search? | **Có** (và cả gần đúng) / **Yes** (plus approximate) | **Không** (chỉ gần đúng ANN) / **No** (approximate ANN only) |
| Sửa/cập nhật vector? / Editing or updating vectors? | **Thoải mái** / **No problem** | **Kỵ** — nên chỉ thêm (append-only) / **Avoid it** — prefer append-only |
| Lọc kèm điều kiện phức tạp? / Filtering with complex conditions? | **Mạnh** / **Strong** | Có, nhưng hạn chế hơn / Yes, but more limited |
| Chịu tải ghi khổng lồ, đa vùng? / Huge write load across regions? | Khá / Decent | **Rất mạnh** / **Very strong** |
| Hợp khi / Best fit when | Cần linh hoạt, lọc nhiều, đổi vector liên tục / You need flexibility, heavy filtering, constant vector changes | Ghi cực nhiều, luôn bật, nhiều vùng, cực lớn / Massive writes, always on, many regions, very large |

**Chốt gọn như sau.**  
***Here is the short verdict.***

- Bạn cần **ghi cực nhiều + luôn bật + nhiều vùng** → chọn **Cassandra**.  
  *You need **massive writes + always on + many regions** → pick **Cassandra**.*

- Bạn cần **linh hoạt + lọc phong phú + đổi vector liên tục** → chọn **MongoDB**.  
  *You need **flexibility + rich filtering + constant vector changes** → pick **MongoDB**.*

## 4.3. Trả lời câu hỏi thiết kế (như phỏng vấn)
*4.3. Answering a design question (interview style)*

> **Đề:** *"Làm gợi ý 'sản phẩm tương tự' cho sàn bán hàng toàn cầu: 500 triệu sản phẩm, cập nhật kho liên tục, luôn bật ở nhiều nước, gợi ý tức thời."*  
> ***The task:** *"Build a 'similar products' recommendation for a global marketplace: 500 million products, constant inventory updates, always on across many countries, instant suggestions."**

Câu trả lời có 5 nhịp.  
*The answer has 5 beats.*

Cứ đọc như văn nói.  
*Just read it like natural speech.*

1. **Hãy hỏi lại cho rõ.**  
   ***Ask clarifying questions.***

   Vector có đổi nhiều không?  
   *Do the vectors change often?*

   Có cần nhiều nước cùng ghi không?  
   *Do many countries need to write at the same time?*

   Có cần lọc theo loại hoặc khu vực không?  
   *Is filtering by category or region required?*

2. **Vì sao chọn Cassandra?**  
   ***Why Cassandra?***

   "Luôn bật + ghi cực nhiều + siêu lớn" đúng sở trường của nó.  
   *"Always on + massive writes + huge scale" is exactly its strength.*

   Nó lại làm vector ngay trong hệ.  
   *It also does vectors right inside the same system.*

3. **Thiết kế bảng.**  
   ***Design the table.***

   Một bảng có cột vector và mục lục SAI dùng cosine.  
   *One table with a vector column and a SAI index using cosine.*

   **Điều quan trọng như sau.**  
   ***Here is the important part.***

   Hãy thiết kế theo kiểu **chỉ-thêm-không-sửa**.  
   *Design it in the **append-only** style.*

   Cách này né được chuyện chậm.  
   *This choice dodges the slowdown problem.*

4. **Câu tìm kiếm như sau.**  
   ***Here is the search statement.***

   `ORDER BY embedding ANN OF [vector] LIMIT k`  
   *`ORDER BY embedding ANN OF [vector] LIMIT k`*

   Bạn kèm lọc theo "loại sản phẩm" để nhanh hơn.  
   *You add a "product category" filter for extra speed.*

5. **Hãy nói rõ đánh đổi.**  
   ***State the trade-off clearly.***

   *"Tôi chọn Cassandra."*  
   **"I choose Cassandra."**

   *"Luô-bật và ghi-nhiều là sống còn."*  
   **"Always-on and heavy-write are critical here."**

   *"Đổi lại tôi chấp nhận chỉ có tìm gần đúng."*  
   **"In exchange I accept approximate search only."**

   *"Tôi thiết kế vector chỉ-thêm-không-sửa."*  
   **"I design the vectors as append-only."**

> Người phỏng vấn thích nghe bạn **nêu cái được và cái mất**.  
> *An interviewer likes hearing you **name the gains and the losses**.*
>
> Họ không thích nghe "vì Cassandra ngầu".  
> *They do not want to hear "because Cassandra is cool".*

## ✅ Nghỉ một chút — tự kiểm Chặng 4
*✅ Take a short break — self-check for Stage 4*

1. Làm vector trong Cassandra được thừa hưởng hai điểm mạnh nào?  
   *Which two strengths do you inherit by doing vectors in Cassandra?*

   Điểm yếu cần để ý là gì?  
   *Which weakness do you need to watch?*

2. Khi nào bạn chọn Cassandra?  
   *When do you choose Cassandra?*

   Khi nào bạn chọn MongoDB?  
   *When do you choose MongoDB?*

   Hãy nêu mỗi bên một lý do.  
   *Give one reason for each side.*

3. Vì sao trong đề trên ta cố ý thiết kế **chỉ-thêm-không-sửa**?  
   *Why do we deliberately design **append-only** in the task above?*

---

# Phần 5 — 🎯 Ôn nhanh trước khi phỏng vấn
*Part 5 — 🎯 A fast review before the interview*

## 5.1. Mười điều nếu chỉ nhớ được mười điều
*5.1. Ten things, if ten is all you can remember*

1. **4 bước:** làm bảng có cột vector → làm mục lục **SAI** → đổ dữ liệu → hỏi bằng **`ANN OF`**.  
   ***4 steps:** create the table with a vector column → create the **SAI** index → load the data → query with **`ANN OF`**.*

2. Câu tìm kiếm **đúng** là `ORDER BY cột ANN OF [vector] LIMIT k`.  
   *The **correct** search statement is `ORDER BY column ANN OF [vector] LIMIT k`.*

   **Không bao giờ** dùng `=` hay `>=`.  
   ***Never** use `=` or `>=`.*

3. Mục lục tên là **SAI**.  
   *The index is called **SAI**.*

   Tên đó không phải "SAS".  
   *That name is not "SAS".*

4. Cassandra **chỉ tìm gần đúng ANN**.  
   *Cassandra **only does approximate ANN search**.*

   Nó không có tìm chính xác 100%.  
   *It has no 100% exact search.*

   Nó không có tìm "khác nhất".  
   *It has no "most different" search.*

5. Điểm giống lấy bằng `similarity_cosine`.  
   *You get the similarity score with `similarity_cosine`.*

   Điểm chạy từ 0 đến 1.  
   *The score runs from 0 to 1.*

   Người mới nên dùng **cosine**.  
   *A beginner should use **cosine**.*

6. **Số chiều** phải khớp model.  
   *The **dimension** must match the model.*

   **`LIMIT` là bắt buộc.**  
   ***`LIMIT` is mandatory.***

7. **Quy tắc vàng:** vector **chỉ-thêm-không-sửa**.  
   ***The golden rule:** vectors are **append-only**.*

   Sửa hoặc xóa nhiều làm hệ thống chậm.  
   *Heavy editing or deleting slows the system down.*

8. Tìm kiếm phải **hỏi khắp máy**.  
   *A search **must ask every machine**.*

   Hãy coi chừng máy chậm kéo tail latency.  
   *Watch out for a slow machine dragging up tail latency.*

9. Bạn chọn "cách đo giống" lúc **tạo mục lục**.  
   *You choose the "similarity measure" when **creating the index**.*

   Bạn muốn đổi nó.  
   *You want to change it.*

   Khi đó bạn phải xóa và làm lại.  
   *In that case you must drop it and rebuild.*

10. Sở trường của nó là **ghi cực nhiều, luôn bật, nhiều vùng, siêu lớn**.  
    *Its strengths are **massive writes, always on, many regions, huge scale**.*

    Vector nằm ngay trong hệ.  
    *The vectors sit right inside the same system.*

## 5.2. Câu lệnh phải thuộc lòng
*5.2. Statements to know by heart*

```sql
-- Bảng + mục lục
-- Table + index
CREATE TABLE ks.items (id int PRIMARY KEY, name text, embedding VECTOR<FLOAT,512>);
CREATE INDEX v_idx ON ks.items(embedding) USING 'sai';

-- Đổ dữ liệu
-- Load the data
INSERT INTO ks.items (id, name, embedding) VALUES (1, 'X', [/*512 số / 512 numbers*/]);

-- Tìm kiếm (đúng) + điểm
-- Search (the correct way) + score
SELECT name, similarity_cosine(embedding, [/*vector câu hỏi / the query vector*/]) AS score
FROM ks.items
ORDER BY embedding ANN OF [/*vector câu hỏi / the query vector*/]
LIMIT 5;
```

## 5.3. Ba câu ví von để nhớ
*5.3. Three analogies to remember*

- **Vector là tọa độ ý nghĩa trên một tấm bản đồ.**  
  ***A vector is a coordinate of meaning on a map.***

  **Hai thứ giống nhau nằm gần nhau.**  
  ***Two similar things sit close together.***

- **`ANN OF` nghĩa là "cho tôi vài thứ gần cái này nhất".**  
  ***`ANN OF` means "give me a few things closest to this one".***

  **Nó không phải "bằng" hay "vượt ngưỡng".**  
  ***It is not "equal to" or "above a threshold".***

- **Vector như bê tông đã đổ.**  
  ***A vector is like poured concrete.***

  **Đừng đục lại nó.**  
  ***Do not chisel it open again.***

  **Hãy chỉ-thêm-không-sửa.**  
  ***Stay append-only.***

  **Đục nhiều là nứt.**  
  ***Too much chiseling cracks it.***

## 5.4. Câu hỏi phỏng vấn + trả lời ngắn
*5.4. Interview questions with short answers*

1. **"Cú pháp tìm vector của Cassandra?"** *(bẫy)*  
   ***"What is Cassandra's vector search syntax?"** *(a trap)**

   → `ORDER BY cột ANN OF [vector] LIMIT k`.  
   *→ `ORDER BY column ANN OF [vector] LIMIT k`.*

   Điểm giống lấy qua `similarity_cosine`.  
   *The similarity score comes from `similarity_cosine`.*

   **Không** dùng `=` hoặc `>=`.  
   ***No** `=` or `>=`.*

2. **"Mục lục cho vector tên gì?"**  
   ***"What is the vector index called?"***

   → Tên là **SAI**, viết tắt của Storage-Attached Index.  
   *→ It is called **SAI**, short for Storage-Attached Index.*

   Bạn tạo nó bằng `USING 'sai'`.  
   *You create it with `USING 'sai'`.*

   Tên đó không phải "SAS".  
   *That name is not "SAS".*

3. **"Cassandra có tìm chính xác 100% cho vector không?"** *(bẫy)*  
   ***"Does Cassandra have a 100% exact vector search?"** *(a trap)**

   → Không.  
   *→ No.*

   Chỉ có **ANN** gần đúng.  
   *There is only approximate **ANN**.*

   `LIMIT` là bắt buộc.  
   *`LIMIT` is mandatory.*

4. **"Vì sao vector nên chỉ-thêm-không-sửa?"** *(câu ăn điểm)*  
   ***"Why should vectors be append-only?"** *(a scoring question)**

   → Lý do là cách ghi kiểu "bê tông".  
   *→ The reason is the "concrete" style of writing.*

   Sửa hoặc xóa đẻ ra "bia mộ" tombstone.  
   *Editing or deleting spawns tombstones.*

   Máy còn phải dựng lại mục lục.  
   *The machine also has to rebuild the index.*

   Tìm kiếm chậm dần.  
   *The search slows down over time.*

5. **"cosine khác dot_product chỗ nào?"**  
   ***"How does cosine differ from dot_product?"***

   → cosine tự chuẩn hóa.  
   *→ cosine normalizes by itself.*

   Nó an toàn và cho điểm 0..1.  
   *It is safe and gives a score from 0 to 1.*

   dot_product **trả rác khi bạn quên chuẩn hóa**.  
   *dot_product **returns garbage when you forget to normalize**.*

   Nó **không báo lỗi**.  
   *It raises **no error**.*

   Người mới nên dùng cosine.  
   *A beginner should use cosine.*

6. **"Cassandra hay MongoDB cho vector?"**  
   ***"Cassandra or MongoDB for vectors?"***

   → Cassandra hợp với ghi-nhiều, luôn-bật và nhiều-vùng.  
   *→ Cassandra suits heavy-write, always-on, multi-region needs.*

   Cassandra chỉ có ANN.  
   *Cassandra has ANN only.*

   Cassandra kỵ việc sửa.  
   *Cassandra dislikes edits.*

   MongoDB linh hoạt và lọc mạnh.  
   *MongoDB is flexible and filters well.*

   MongoDB cho đổi vector thoải mái.  
   *MongoDB lets you change vectors freely.*

   MongoDB có tìm chính xác.  
   *MongoDB has an exact search.*

   Bạn chọn theo nhu cầu.  
   *You choose according to your needs.*

## 5.5. Vài câu "một dòng" nói ra là ghi điểm
*5.5. A few "one-liners" that score points*

- *"Cassandra tìm vector bằng `ANN OF ... LIMIT`."*  
  **"Cassandra searches vectors with `ANN OF ... LIMIT`."**

  *"Nó không bao giờ dùng `=` hay `>=`."*  
  **"It never uses `=` or `>=`."**

- *"Mục lục vector của Cassandra là **SAI**."*  
  **"Cassandra's vector index is **SAI**."**

  *"Nó không phải 'SAS'."*  
  **"It is not 'SAS'."**

- *"Cassandra chỉ có tìm gần đúng."*  
  **"Cassandra only has approximate search."**

  *"Nó nhanh."*  
  **"It is fast."**

  *"Nó không chính xác tuyệt đối."*  
  **"It is not absolutely exact."**

- *"Vector như bê tông đã đổ."*  
  **"A vector is like poured concrete."**

  *"Hãy chỉ-thêm-không-sửa."*  
  **"Stay append-only."**

  *"Đục nhiều là nứt hiệu năng."*  
  **"Too much chiseling cracks the performance."**

- *"cosine tha cho tội quên chuẩn hóa."*  
  **"cosine forgives the sin of skipping normalization."**

  *"dot_product thì không tha."*  
  **"dot_product does not forgive."**

  *"Nó còn im lặng trả rác."*  
  **"It even returns garbage in silence."**

---

### 📌 Ghi nhớ nhanh (giữa 2026)
*📌 Quick recap (mid-2026)*

- **Sửa lại video gốc.**  
  ***Corrections to the original video.***

  Mục lục là **SAI**.  
  *The index is **SAI**.*

  Tên đó không phải "SAS".  
  *That name is not "SAS".*

  Tìm kiếm dùng **`ORDER BY cột ANN OF [vector] LIMIT k`**.  
  *The search uses **`ORDER BY column ANN OF [vector] LIMIT k`**.*

  Cú pháp đó không phải `=` hoặc `>=`.  
  *That syntax is not `=` or `>=`.*

- Cassandra 5.0 có cột `VECTOR<FLOAT, N>`.  
  *Cassandra 5.0 has the `VECTOR<FLOAT, N>` column.*

  Nó có mục lục SAI.  
  *It has the SAI index.*

  Nó tìm gần đúng bằng ANN.  
  *It searches approximately with ANN.*

  Có ba cách đo.  
  *There are three measures.*

  **cosine** dễ dùng.  
  ***cosine** is easy to use.*

  cosine khỏi cần chuẩn hóa.  
  *cosine needs no normalization.*

  dot_product phải chuẩn hóa.  
  *dot_product requires normalization.*

  euclidean là cách thứ ba.  
  *euclidean is the third one.*

  Nó **chỉ** có ANN.  
  *It has **only** ANN.*

  Nó **không** có tìm chính xác 100%.  
  *It has **no** 100% exact search.*

  Vector nên **chỉ-thêm-không-sửa**.  
  *Vectors should be **append-only**.*

- Bạn muốn chắc chắn.  
  *You want to be sure.*

  Hãy xem tài liệu chính thức tại cassandra.apache.org/doc và docs.datastax.com.  
  *Check the official documentation at cassandra.apache.org/doc and docs.datastax.com.*
