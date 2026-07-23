# Đưa Review vào Cassandra để Tìm-theo-nghĩa — BẢN SIÊU DỄ
*Putting reviews into Cassandra for meaning-based search — the very easy version*

### Dây chuyền 8 bước bằng Node.js. Đọc chậm, mỗi lần một ý.
*An 8-step pipeline in Node.js. Read slowly, one idea at a time.*

> **Đọc thế nào cho đỡ mệt — how to read this without getting tired**
>
> Bạn đi từ trên xuống.  
> *Go from top to bottom.*
>
> Bạn đừng nhảy cóc.  
> *Do not skip around.*
>
> Mỗi phần chỉ dạy **một ý**.  
> *Each part teaches **one idea** only.*
>
> Từ tiếng Anh nào cũng được dịch ngay tại chỗ.  
> *Every English word gets a translation on the spot.*
>
> Từ tiếng Anh nào cũng được ví von ngay tại chỗ.  
> *Every English word gets an analogy on the spot.*
>
> Bạn thấy mệt.  
> *You feel tired.*
>
> Bạn dừng ở mỗi mốc "✅".  
> *Stop at each "✅" marker.*
>
> Bạn nghỉ một lát.  
> *Take a short break.*

> **Bài này rốt cuộc dạy gì — what this lesson actually teaches**
>
> Bạn có cả đống **review**.  
> *You have a pile of **reviews**.*
>
> review là lời đánh giá nhà hàng hoặc món ăn.  
> *A review is a comment about a restaurant or a dish.*
>
> Bạn muốn máy **hiểu ý** từng review.  
> *You want the machine to **understand the meaning** of each review.*
>
> Bạn muốn máy tìm được các review **nói cùng một điều**.  
> *You want the machine to find reviews that **say the same thing**.*
>
> Các review đó dùng từ khác nhau.  
> *Those reviews use different words.*
>
> Trước hết bạn phải **đưa review vào Cassandra dưới dạng vector**.  
> *First you must **load the reviews into Cassandra as vectors**.*
>
> Đó là 90% nội dung bài này.  
> *That is 90% of this lesson.*
>
> Khâu đó gọi là khâu "nạp dữ liệu".  
> *That step is called the "data loading" step.*

> ## ⚠️ BA CHỖ VIDEO GỐC CHƯA CHUẨN — nhớ trước
> *⚠️ THREE PLACES WHERE THE ORIGINAL VIDEO IS OFF — remember them first*
>
> Ba điều này hay bị hỏi bẫy.  
> *These three points are common trap questions.*
>
> Bạn khắc vào đầu ngay.  
> *Carve them into your head right now.*
>
> **1. Đừng "làm sạch" chữ trước khi cho vào model.**  
> ***1. Do not "clean" the text before feeding it to the model.***
>
> Video bỏ bớt các từ vặt trước khi biến chữ thành vector.  
> *The video drops small words before turning text into a vector.*
>
> Ví dụ là "the", "is" và "not".  
> *Examples are "the", "is" and "not".*
>
> Với model kiểu USE, cách này **làm KÉM chất lượng**.  
> *With a USE-style model, this **HURTS quality**.*
>
> Đây là bài học lớn nhất.  
> *This is the biggest lesson here.*
>
> Phần 4 giải thích kỹ hơn.  
> *Part 4 explains it in depth.*
>
> **2. Tên lệnh là `.embed()`.**  
> ***2. The command name is `.embed()`.***
>
> **Tên lệnh không phải `.encode()`.**  
> ***The command name is not `.encode()`.***
>
> Video gọi nhầm tên lệnh.  
> *The video names it wrongly.*
>
> Lệnh đúng để biến chữ thành vector là **`.embed()`**.  
> *The right command for turning text into a vector is **`.embed()`**.*
>
> **3. Tạo bảng thôi chưa đủ.**  
> ***3. Creating the table alone is not enough.***
>
> **Bạn phải tạo "mục lục" mới tìm được.**  
> ***You must create the "index" to be able to search.***
>
> Video quên bước tạo **mục lục (index) SAI**.  
> *The video forgets the step of creating the **SAI index**.*
>
> Hệ thống không có mục lục đó.  
> *The system has no such index.*
>
> Câu tìm kiếm sẽ báo lỗi.  
> *The search query then throws an error.*

---

# Phần 0 — 🗺️ Đường đi của cả bài
*Part 0 — 🗺️ The route through the whole lesson*

🟢 **Chặng 1** là chặng dễ nhất.  
*🟢 **Stage 1** is the easiest stage.*

Bạn hiểu bài toán.  
*You understand the problem.*

Bạn nhìn qua **8 bước** của dây chuyền.  
*You look over the **8 steps** of the pipeline.*

🟡 **Chặng 2** là chặng bắt tay làm.  
*🟡 **Stage 2** is the hands-on stage.*

Bạn viết đủ 8 bước bằng Node.js cho chạy được.  
*You write all 8 steps in Node.js and make them run.*

Bạn thêm câu **tìm kiếm**.  
*You then add the **search** query.*

🔴 **Chặng 3** là chặng hiểu sâu hơn.  
*🔴 **Stage 3** is the deeper understanding stage.*

"Làm sạch chữ" gây hại.  
*"Cleaning the text" causes harm.*

Chặng này giải thích chỗ đó.  
*This stage explains that point.*

Bạn học cách làm cho nhanh.  
*You learn how to make it fast.*

Bạn học cách không sập lúc dữ liệu lớn.  
*You learn how to avoid crashing on large data.*

🟣 **Chặng 4** là chặng tư duy sếp.  
*🟣 **Stage 4** is the boss-thinking stage.*

Bạn thiết kế ở quy mô 100 triệu review.  
*You design at the scale of 100 million reviews.*

Bạn chọn model.  
*You choose the model.*

Bạn trả lời phỏng vấn.  
*You answer interview questions.*

---

# Phần 1 — 🟢 Chặng 1: Hiểu bài toán và 8 bước
*Part 1 — 🟢 Stage 1: understanding the problem and the 8 steps*

## 1.1. Câu chuyện mở đầu
*1.1. The opening story*

Bạn có hàng triệu review nhà hàng.  
*You have millions of restaurant reviews.*

Bạn muốn hỏi máy một câu.  
*You want to ask the machine one question.*

*"Tìm cho tôi các review than phiền về **giao hàng trễ**."*  
*"Find me the reviews complaining about **late delivery**."*

Cách cũ là **tìm theo chữ**.  
*The old way is **searching by words**.*

Máy dò xem review nào có đúng chữ "giao trễ".  
*The machine looks for reviews with the exact words "giao trễ".*

Người ta viết đủ kiểu.  
*People write it in all sorts of ways.*

Ví dụ là *"đợi mãi mới tới"*, *"ship rùa bò"* và *"cả tiếng mới có đồ"*.  
*Examples are "đợi mãi mới tới", "ship rùa bò" and "cả tiếng mới có đồ".*

**Không câu nào chứa đúng chữ "giao trễ".**  
***No sentence contains the exact words "giao trễ".***

Cách tìm theo chữ bỏ sót hết các câu này.  
*Word-based search misses every one of them.*

Ta cần máy **hiểu ý**.  
*We need the machine to **understand meaning**.*

Ta không cần máy trùng chữ.  
*We do not need the machine to match words.*

Việc đó gọi là **tìm-theo-nghĩa** — vector search.  
*That job is called **vector search**.*

vector search làm được điều đó.  
*Vector search can do exactly that.*

## 1.2. Nhắc lại "vector" trong một phút
*1.2. A one-minute reminder about "vector"*

Hãy tưởng tượng một **tấm bản đồ**.  
*Imagine a **map**.*

Ta đặt mỗi review lên bản đồ đó.  
*We place each review onto that map.*

Hai review **nói cùng một ý**.  
*Two reviews **say the same thing**.*

Chúng nằm **gần nhau**.  
*They sit **close together**.*

Hai review khác ý.  
*Two reviews differ in meaning.*

Chúng nằm **xa nhau**.  
*They sit **far apart**.*

Vị trí của một review trên bản đồ viết bằng một dãy số.  
*A review's position on the map is written as a list of numbers.*

Dãy số đó gọi là **vector**.  
*That list of numbers is called a **vector**.*

Tên gọi khác là **embedding** — "tọa độ ý nghĩa".  
*Another name for it is an **embedding**.*

Tìm "review nói cùng điều" là tìm các điểm gần nhau trên bản đồ.  
*Finding "reviews that say the same thing" means finding nearby points on the map.*

Máy làm việc này cực nhanh.  
*The machine does this extremely fast.*

Ai vẽ ra dãy số đó?  
*Who draws that list of numbers?*

Một **model** vẽ ra nó.  
*A **model** draws it.*

Bạn coi model như **cái máy dịch**.  
*Think of the model as a **translation machine**.*

Máy này dịch từ "câu chữ" sang "tọa độ".  
*This machine translates from "words" into "coordinates".*

Model dùng ở đây tên là **USE**.  
*The model used here is named **USE**.*

USE là viết tắt của Universal Sentence Encoder — bộ mã hóa câu.  
*USE stands for Universal Sentence Encoder.*

USE biến mỗi câu thành **512 số**.  
*USE turns each sentence into **512 numbers**.*

USE chạy miễn phí ngay trên máy bạn.  
*USE runs for free right on your own machine.*

## 1.3. Nhưng bài này chủ yếu là khâu "nạp", không phải "tìm"
*1.3. But this lesson is mostly about "loading", not "searching"*

Điểm sau khiến nhiều người bất ngờ.  
*The following point surprises many people.*

Bạn muốn *tìm* được review.  
*You want to *search* the reviews.*

Trước hết bạn phải *nạp* mọi review vào kho dưới dạng vector.  
*First you must *load* every review into the store as a vector.*

Khâu nạp chiếm gần hết công sức.  
*The loading step eats up nearly all the effort.*

Khâu nạp cũng là chỗ dễ làm sai.  
*The loading step is also where mistakes happen.*

Bài này tập trung vào khâu nạp.  
*This lesson focuses on the loading step.*

## 1.4. Tám bước — khung xương của dây chuyền
*1.4. Eight steps — the skeleton of the pipeline*

```
1. Chuẩn bị đồ nghề     (mấy thư viện: cassandra-driver, USE...)
1. Set up the tools     (a few libraries: cassandra-driver, USE...)
2. Kết nối tới Cassandra
2. Connect to Cassandra
3. Tạo bảng             (food_reviews, có cột chứa vector)  + tạo MỤC LỤC
3. Create the table     (food_reviews, with a column holding the vector)  + create the INDEX
4. (Tùy chọn) làm sạch chữ  ← CẨN THẬN: thường NÊN BỎ bước này
4. (Optional) clean text    ← CAREFUL: you should usually SKIP this step
5. Biến review thành vector  (dùng USE)
5. Make the review a vector  (using USE)
6. Lưu review vào bảng
6. Save the review into the table
7. Lặp qua từng review     (làm bước 5 + 6 cho từng cái)
7. Loop over each review   (do steps 5 + 6 for each one)
8. Ghép tất cả lại thành hàm chính chạy một phát
8. Combine it all into one main function to run in a single shot
```

## 1.5. Vài từ cần làm quen (chỉ cần gật đầu)
*1.5. A few words to get familiar with (just nod along)*

> **`cassandra-driver` — bộ đồ nghề nối Cassandra**
>
> `cassandra-driver` là bộ đồ nghề cho code Node.js.  
> *`cassandra-driver` is the toolkit for Node.js code.*
>
> Bộ này giúp Node.js nói chuyện được với Cassandra.  
> *This toolkit lets Node.js talk to Cassandra.*

> **USE — model biến câu thành vector**
>
> USE là model biến câu thành vector 512 số.  
> *USE is the model turning a sentence into a 512-number vector.*
>
> Phần trên đã nói về USE.  
> *The section above already covered USE.*

> **Prepared statement — câu lệnh chuẩn bị sẵn**
>
> Prepared statement là một câu lệnh viết sẵn có "ô trống".  
> *A prepared statement is a pre-written command with "blank slots".*
>
> Bạn điền giá trị vào các ô đó sau.  
> *You fill values into those slots later.*
>
> Cách này nhanh hơn ghép chuỗi bằng tay.  
> *This is faster than gluing strings by hand.*
>
> Cách này cũng **an toàn hơn** ghép chuỗi bằng tay.  
> *This is also **safer** than gluing strings by hand.*

> **Stopwords — từ dừng**
>
> Stopwords là các từ vặt hay gặp.  
> *Stopwords are the common little words.*
>
> Người ta "tưởng như" chúng ít nghĩa.  
> *People "assume" they carry little meaning.*
>
> Ví dụ là "the", "is", "and" và "not".  
> *Examples are "the", "is", "and" and "not".*
>
> Chữ "not" nằm trong nhóm này.  
> *The word "not" sits in this group.*
>
> Đó chính là mầm tai họa.  
> *That is exactly the seed of disaster.*
>
> Phần 4 sẽ nói rõ.  
> *Part 4 will spell it out.*

> **Làm sạch chữ — preprocessing**
>
> Làm sạch chữ là cắt gọt câu trước khi đưa vào model.  
> *Preprocessing means trimming the sentence before feeding the model.*
>
> Bạn hạ chữ thường.  
> *You lowercase the letters.*
>
> Bạn bỏ dấu câu.  
> *You strip the punctuation.*
>
> Bạn bỏ stopwords.  
> *You drop the stopwords.*

## 1.6. Một review đi qua dây chuyền (chạy tay)
*1.6. One review going through the pipeline (by hand)*

Review là *"The food was amazing but the delivery was very slow."*  
*The review is "The food was amazing but the delivery was very slow."*

Tạm dịch tiếng Việt là "Đồ ăn tuyệt nhưng giao thì rất chậm."  
*The Vietnamese rendering is "Đồ ăn tuyệt nhưng giao thì rất chậm."*

Bạn **làm sạch chữ**.  
*You **clean the text**.*

Câu còn lại là `"food amazing delivery slow"`.  
*What remains is `"food amazing delivery slow"`.*

Bước này đã bỏ "the", "was", "but" và "very".  
*This step dropped "the", "was", "but" and "very".*

Rồi bạn biến câu thành vector 512 số.  
*Then you turn the sentence into a 512-number vector.*

Rồi bạn lưu vector vào bảng.  
*Then you save the vector into the table.*

> 🧩 **Chỗ cần để ý — the spot to watch**
>
> Bước làm sạch vừa **vứt mất** chữ "but... very slow".  
> *The cleaning step just **threw away** the words "but... very slow".*
>
> Đó là sắc thái "khen rồi chê".  
> *That is the "praise then complain" nuance.*
>
> Model vốn hiểu được sắc thái đó.  
> *The model could understand that nuance perfectly well.*
>
> Đây là mầm mống rắc rối.  
> *This is the seed of the trouble.*
>
> Bạn nhớ chỗ này.  
> *Remember this spot.*
>
> Phần 4 sẽ mổ xẻ nó.  
> *Part 4 will dissect it.*

## 1.7. Nhìn thử code khung (chưa cần hiểu hết)
*1.7. A look at the skeleton code (no need to understand it all yet)*

```javascript
const cassandra = require("cassandra-driver");                          // đồ nghề nối Cassandra
                                                                        // the toolkit that connects to Cassandra
const use = require("@tensorflow-models/universal-sentence-encoder");   // model USE
                                                                        // the USE model
require("@tensorflow/tfjs-node");

const client = new cassandra.Client({
  contactPoints: ["127.0.0.1"],       // địa chỉ máy Cassandra
                                      // the Cassandra machine address
  localDataCenter: "datacenter1",
  keyspace: "reviews_ks",
});

async function run() {
  const model = await use.load();                          // tải model về
                                                           // download the model
  const review = "The food was amazing but delivery was slow";
  const t = await model.embed([review]);                   // .embed() — KHÔNG .encode()
                                                           // .embed() — NOT .encode()
  const vec = t.arraySync()[0];                            // lấy ra vector 512 số
                                                           // take out the 512-number vector
  t.dispose();                                             // dọn bộ nhớ tạm
                                                           // clean up the temporary memory

  await client.execute(
    "INSERT INTO food_reviews (review_id, review_text, review_vector) VALUES (?,?,?)",
    [1, review, vec], { prepare: true }                    // lưu vào bảng
                                                           // save it into the table
  );
  await client.shutdown();
}
run();
```

## ✅ Nghỉ một chút — tự kiểm Chặng 1
*✅ Take a break — self-check for Stage 1*

1. Vì sao phần lớn công việc "tìm-theo-nghĩa" thực ra nằm ở khâu **nạp dữ liệu**?  
   *Why does most of the "search by meaning" work actually sit in the **data loading** step?*
2. Lệnh đúng để biến chữ thành vector là gì?  
   *What is the correct command for turning text into a vector?*
3. **Prepared statement** hơn gì so với ghép chuỗi bằng tay?  
   *What makes a **prepared statement** better than gluing strings by hand?*

---

# Phần 2 — 🟡 Chặng 2: Viết đủ 8 bước
*Part 2 — 🟡 Stage 2: writing all 8 steps*

> **Chặng này làm gì — what this stage does**
>
> Chặng 1 cho khung.  
> *Stage 1 gave the skeleton.*
>
> Giờ bạn làm từng bước cho chạy được.  
> *Now you build each step until it runs.*
>
> Sau đó bạn thêm câu tìm kiếm ở cuối.  
> *After that you add the search query at the end.*

## Bước 1–2 — Chuẩn bị đồ nghề & kết nối
*Steps 1–2 — Setting up the tools and connecting*

```javascript
const cassandra = require("cassandra-driver");
const use = require("@tensorflow-models/universal-sentence-encoder");
require("@tensorflow/tfjs-node");

const client = new cassandra.Client({
  contactPoints: ["127.0.0.1"],
  localDataCenter: "datacenter1",
  keyspace: "reviews_ks",
});
```

## Bước 3 — Tạo bảng + tạo MỤC LỤC (đừng quên mục lục!)
*Step 3 — Creating the table and the INDEX (do not forget the index!)*

```javascript
async function createTable() {
  // Tạo bảng có cột review_vector chứa 512 số
  // Create a table with a review_vector column holding 512 numbers
  await client.execute(`
    CREATE TABLE IF NOT EXISTS food_reviews (
      review_id     int PRIMARY KEY,
      user_id       int,
      restaurant_id int,
      review_text   text,
      review_vector VECTOR<FLOAT, 512>
    )`);

  // 🧩 Video quên bước này! Phải có MỤC LỤC (SAI) mới tìm-theo-nghĩa được.
  // 🧩 The video forgot this step! You need the SAI INDEX to search by meaning.
  await client.execute(`
    CREATE INDEX IF NOT EXISTS review_vector_idx
      ON food_reviews(review_vector) USING 'sai'`);
}
```

> **SAI — mục lục cho cột vector**
>
> SAI là cái "mục lục" cho Cassandra.  
> *SAI is the "index" for Cassandra.*
>
> Mục lục này giúp Cassandra tìm nhanh trên cột vector.  
> *This index lets Cassandra search the vector column fast.*
>
> Nó giống mục lục cuối sách.  
> *It works like the index at the back of a book.*
>
> Bạn khỏi phải lật từng trang.  
> *You avoid flipping through every page.*
>
> Hệ thống không có SAI.  
> *The system has no SAI.*
>
> Câu tìm kiếm sẽ **báo lỗi**.  
> *The search query then **throws an error**.*

## Bước 4 — "Làm sạch chữ" (⚠️ đọc kỹ Phần 4 trước khi dùng)
*Step 4 — "Cleaning the text" (⚠️ read Part 4 carefully before using it)*

Đây là bản trong video.  
*This is the version from the video.*

Tôi đưa nó vào chỉ để bạn biết mặt.  
*I include it only so you recognize it.*

**Bạn thường KHÔNG nên dùng nó với USE.**  
***You usually SHOULD NOT use it with USE.***

```javascript
// CÓ THỂ GÂY HẠI với USE. Xem Phần 4. Không khuyến nghị.
// MAY HURT quality with USE. See Part 4. Not recommended.
function preprocessText(text, stopwords) {
  return text.toLowerCase()
    .replace(/[^\w\s]/g, "")                  // bỏ dấu câu
                                              // remove punctuation
    .split(/\s+/)                             // cắt thành từng từ
                                              // split into separate words
    .filter(w => !stopwords.includes(w));     // bỏ các từ vặt -> ra một MẢNG TỪ
                                              // drop the small words -> gives an ARRAY OF WORDS
}
```

> 🧩 **Một lỗi ngầm nữa — one more hidden bug**
>
> Bước này hại chất lượng.  
> *This step hurts quality.*
>
> Còn một **lỗi ngầm** nữa.  
> *There is one more **hidden bug**.*
>
> USE nhận **cả một câu**.  
> *USE takes **a whole sentence**.*
>
> USE không nhận *mảng từ rời*.  
> *USE does not take *a loose array of words*.*
>
> Bạn cắt câu thành mảng từ.  
> *You cut the sentence into an array of words.*
>
> Bạn phải **ghép lại thành câu** trước khi đưa vào model.  
> *You must **join it back into a sentence** before feeding the model.*
>
> Việc này rắc rối.  
> *This is a hassle.*
>
> Đây là thêm một lý do để bỏ bước này.  
> *This is one more reason to drop the step.*


## Bước 5 — Biến review thành vector (làm cho đúng)
*Step 5 — Turning the review into a vector (the right way)*

```javascript
async function generateReviewVector(review, model) {
  // Khuyến nghị: đưa chữ GẦN NHƯ NGUYÊN BẢN (chỉ cắt khoảng trắng thừa)
  // Recommended: pass the text NEARLY AS-IS (only trim extra whitespace)
  const text = (review.review_text || "").trim();
  if (!text) return null;                     // review rỗng -> bỏ qua
                                              // empty review -> skip it
  try {
    const t = await model.embed([text]);       // .embed() nhận [một câu]
                                               // .embed() takes [one sentence]
    const vec = t.arraySync()[0];              // -> mảng 512 số
                                               // -> an array of 512 numbers
    t.dispose();                               // dọn bộ nhớ tạm
                                               // clean up the temporary memory
    return vec;
  } catch (err) {
    console.error("Lỗi khi tạo vector:", err.message);
    return null;                              // lỗi thì trả null, đừng để chết cả chương trình
                                              // on error return null, do not kill the whole program
  }
}
```

## Bước 6–7 — Lưu + lặp qua từng review
*Steps 6–7 — Saving and looping over every review*

```javascript
async function storeReviews(reviews) {
  const model = await use.load();
  const insert = `INSERT INTO food_reviews
    (review_id, user_id, restaurant_id, review_text, review_vector)
    VALUES (?, ?, ?, ?, ?)`;

  for (const r of reviews) {
    const vec = await generateReviewVector(r, model);
    if (!vec) {                                // không tạo được vector -> bỏ, không dừng cả vòng
                                               // no vector was produced -> skip it, do not stop the loop
      console.warn(`Bỏ review ${r.review_id}`);
      continue;
    }
    await client.execute(insert,
      [r.review_id, r.user_id, r.restaurant_id, r.review_text, vec],
      { prepare: true });
  }
}
```

## Bước 8 — Hàm chính, chạy một phát
*Step 8 — The main function, run in one shot*

```javascript
async function main() {
  try {
    await client.connect();
    await createTable();
    await storeReviews(SAMPLE_REVIEWS);
    console.log("Nạp xong.");
  } catch (e) {
    console.error(e);
  } finally {
    await client.shutdown();      // dù thành công hay lỗi, luôn đóng kết nối
                                  // success or failure, always close the connection
  }
}
main();
```

## Bước 8b — 🧩 Giờ mới thật sự "tìm kiếm" (video thiếu phần này)
*Step 8b — 🧩 Now comes the real "search" (the video is missing this part)*

```javascript
async function searchSimilarReviews(cauHoi, k = 3) {
  const model = await use.load();
  const t = await model.embed([cauHoi]);       // biến câu hỏi thành vector
                                               // turn the question into a vector
  const qVec = t.arraySync()[0]; t.dispose();

  // Câu tìm kiếm ĐÚNG: có ANN OF và LIMIT
  // The CORRECT search query: it has ANN OF and LIMIT
  const res = await client.execute(`
    SELECT review_text, similarity_cosine(review_vector, ?) AS score
    FROM food_reviews
    ORDER BY review_vector ANN OF ?
    LIMIT ?`, [qVec, qVec, k], { prepare: true });

  res.rows.forEach(r => console.log(`${r.score.toFixed(3)}  ${r.review_text}`));
}
// searchSimilarReviews("late delivery and cold food")
```

> **Đọc câu tìm kiếm như tiếng Việt — reading the search query in plain words**
>
> *"Lấy nội dung review kèm điểm giống."*  
> *"Take the review text along with its similarity score."*
>
> *"Sắp theo **mức gần nghĩa** với [câu hỏi]."*  
> *"Order by **closeness in meaning** to [the question]."*
>
> *"Lấy k cái đầu."*  
> *"Take the first k of them."*
>
> Đó là `ORDER BY ... ANN OF ... LIMIT`.  
> *That is `ORDER BY ... ANN OF ... LIMIT`.*
>
> Câu này **không** có dấu `=`.  
> *This query has **no** `=` sign.*
>
> Câu này cũng không có dấu `>=`.  
> *This query has no `>=` sign either.*
>
> `similarity_cosine` cho **điểm từ 0 đến 1**.  
> *`similarity_cosine` gives **a score from 0 to 1**.*
>
> Điểm gần 1 nghĩa là giống nhất.  
> *A score near 1 means the closest match.*

## 2.9. ⚠️ Ba lỗi hay gặp nhất
*2.9. ⚠️ The three most common mistakes*

1. **Quên tạo mục lục SAI.**  
   ***Forgetting to create the SAI index.***  
   Bạn chỉ tạo bảng.  
   *You created the table only.*  
   Câu `ANN OF` báo lỗi.  
   *The `ANN OF` query throws an error.*  
   Cách sửa là tạo index ngay ở bước 3.  
   *The fix is to create the index right in step 3.*
2. **Đưa mảng từ vào `.embed()`.**  
   ***Passing an array of words into `.embed()`.***  
   Bạn không đưa cả câu.  
   *You did not pass the whole sentence.*  
   Vector sẽ sai.  
   *The vector comes out wrong.*  
   Cách sửa là `embed(["cả câu nguyên vẹn"])`.  
   *The fix is `embed(["cả câu nguyên vẹn"])`.*
3. **Không xử lý lỗi lúc tạo vector.**  
   ***Not handling errors while building the vector.***  
   Một review hỏng làm dừng cả vòng lặp.  
   *One broken review stops the whole loop.*  
   Cách sửa là trả `null`.  
   *The fix is to return `null`.*  
   Bạn dùng `continue`.  
   *You use `continue`.*  
   Bạn ghi log.  
   *You write a log line.*

## ✅ Nghỉ một chút — tự kiểm Chặng 2
*✅ Take a break — self-check for Stage 2*

1. Bảng `food_reviews` **thiếu gì** để tìm-theo-nghĩa được?  
   *What is the `food_reviews` table **missing** for meaning-based search?*  
   Bạn thêm nó bằng câu nào?  
   *Which statement do you add it with?*
2. Review bị rỗng.  
   *The review is empty.*  
   Việc tạo vector bị lỗi.  
   *The vector creation fails.*  
   Hàm nên trả gì?  
   *What should the function return?*
3. Viết câu tìm 5 review gần nghĩa nhất với một câu hỏi.  
   *Write the query for the 5 reviews closest in meaning to a question.*

---

# Phần 3 — 🔴 Chặng 3: Hiểu sâu hơn một chút
*Part 3 — 🔴 Stage 3: understanding a little deeper*

> **Chặng này làm gì — what this stage does**
>
> Chặng 2 dạy cách làm chạy được.  
> *Stage 2 taught you how to make it run.*
>
> Chặng này trả lời "vì sao".  
> *This stage answers "why".*
>
> Chặng này cũng dạy cách làm cho nhanh.  
> *This stage also teaches how to make it fast.*
>
> Chặng này dạy cách không sập lúc dữ liệu lớn.  
> *This stage teaches how to avoid crashing on large data.*

## 3.1. Model USE "ăn" cái gì?
*3.1. What does the USE model "eat"?*

Bạn nhớ kỹ điều sau.  
*Remember the following carefully.*

USE nhận **cả câu**.  
*USE takes **a whole sentence**.*

USE **để ý thứ tự từ**.  
*USE **pays attention to word order**.*

USE để ý **ngữ cảnh**.  
*USE pays attention to **context**.*

Bạn đưa cho nó một câu tự nhiên.  
*You give it a natural sentence.*

Nó hiểu tốt.  
*It understands well.*

Bạn đưa cho nó một mớ từ đã bị cắt vụn.  
*You give it a pile of shredded words.*

Nó **hiểu kém**.  
*It **understands poorly**.*

**Bạn đừng phá vỡ câu** trước khi đưa vào.  
***Do not break the sentence apart** before feeding it in.*

Lệnh đúng là `.embed()`.  
*The correct command is `.embed()`.*

Lệnh này nhận một mảng câu.  
*This command takes an array of sentences.*

## 3.2. Làm từng cái thì chậm — "nướng cả khay bánh"
*3.2. One at a time is slow — "bake the whole tray"*

Video làm theo kiểu tuần tự.  
*The video works in a sequential way.*

Video biến từng review thành vector.  
*The video turns each review into a vector.*

Video lưu **từng review một**.  
*The video saves **one review at a time**.*

Video lặp đi lặp lại như vậy.  
*The video repeats that over and over.*

Bạn có triệu review.  
*You have a million reviews.*

Cách này rất chậm.  
*This way is very slow.*

Có hai mẹo.  
*There are two tricks.*

**Biến-thành-vector theo lô** gọi là batch.  
***Vectorizing in bulk** is called batching.*

Bạn không đưa 1 câu mỗi lần.  
*You do not pass 1 sentence at a time.*

Bạn đưa **cả một mớ câu** cùng lúc cho model.  
*You pass **a whole pile of sentences** to the model at once.*

Cách này giống **nướng cả khay bánh**.  
*This is like **baking a whole tray of cakes**.*

Bạn không nướng từng cái bánh.  
*You do not bake one cake at a time.*

Cách này nhanh hơn nhiều.  
*This way is much faster.*

**Bạn lưu song song có chừng mực.**  
***You save in parallel, but in moderation.***

Bạn không lưu tuần tự từng cái.  
*You do not save them one after another.*

Bạn lưu nhiều cái cùng lúc.  
*You save many at the same time.*

**Bạn đừng lưu ào ạt.**  
***Do not save in a flood.***

Cách lưu ào ạt làm ngộp Cassandra.  
*A flood of writes suffocates Cassandra.*

```javascript
// Biến cả mớ thành vector một lần
// Turn the whole batch into vectors in one go
const t = await model.embed(reviews.map(r => r.review_text.trim()));
const vecs = t.arraySync(); t.dispose();
// rồi lưu song song có giới hạn
// then save in parallel with a limit
```

> 🧩 **Cẩn thận với cỡ lô — watch the batch size**
>
> Lô **quá to** làm hết bộ nhớ.  
> *A batch that is **too big** exhausts the memory.*
>
> Hiện tượng đó gọi là **OOM** — Out Of Memory.  
> *That situation is called **OOM**, Out Of Memory.*
>
> Nghĩa là RAM bị tràn.  
> *It means RAM has overflowed.*
>
> Chương trình sẽ chết.  
> *The program then dies.*
>
> Bạn chọn lô vừa phải.  
> *You pick a moderate batch.*
>
> Cỡ lô là vài chục cái.  
> *The batch size is a few dozen items.*
>
> Bạn nhớ gọi `dispose()` mỗi vòng.  
> *Remember to call `dispose()` on every round.*
>
> Lệnh đó dọn bộ nhớ.  
> *That command clears the memory.*

## 3.3. Chạy lại cho an toàn (retry)
*3.3. Re-running safely (retry)*

Mạng bị trục trặc.  
*The network hits a problem.*

Bạn chạy lại đoạn nạp.  
*You re-run the loading part.*

`review_id` là khóa.  
*`review_id` is the key.*

Lưu lại cùng một id nghĩa là **ghi đè**.  
*Saving again with the same id means an **overwrite**.*

Thao tác đó gọi là **upsert**.  
*That operation is called an **upsert**.*

Chạy lại không sinh bản trùng.  
*Re-running creates no duplicate rows.*

Điều này khá tiện.  
*This is quite convenient.*

Bạn nhớ **quy tắc vàng** đã học.  
*Remember the **golden rule** you learned.*

Ghi đè cột vector nhiều lần làm Cassandra **chậm dần**.  
*Overwriting the vector column many times makes Cassandra **slower and slower**.*

Thao tác đó sinh ra "bia mộ" — tombstone.  
*That operation creates a **tombstone**.*

Bài trước đã nói về tombstone.  
*The previous lesson covered tombstones.*

May thay, **review vốn không sửa**.  
*Luckily, **a review is never edited**.*

Người ta viết xong là xong.  
*People write it once and stop.*

Review rất hợp với Cassandra.  
*Reviews fit Cassandra very well.*

Bạn cứ để review **cố định**.  
*Just keep the reviews **fixed**.*

Review chỉ **thêm-không-sửa**.  
*Reviews are **add-only**.*

Kiểu này gọi là **append-only**.  
*This style is called **append-only**.*

## 3.4. ⚠️ Vài bẫy nhỏ
*3.4. ⚠️ A few small traps*

**Review bị rỗng.**  
***The review is empty.***

**Review chỉ có dấu câu.**  
***The review holds punctuation only.***

Sau khi cắt gọt, nó còn chuỗi rỗng.  
*After trimming, an empty string is left.*

Vector sẽ vô nghĩa.  
*The vector becomes meaningless.*

Bạn nên kiểm tra trước.  
*You should check this beforehand.*

**Review viết bằng tiếng Việt hay tiếng khác.**  
***The review is written in Vietnamese or another language.***

USE bản nhẹ chủ yếu giỏi **tiếng Anh**.  
*The light USE model is mainly good at **English**.*

Bạn đưa tiếng Việt vào.  
*You feed Vietnamese into it.*

Nó vẫn chạy.  
*It still runs.*

Nó **hiểu kém**.  
*It **understands poorly**.*

Nó không báo lỗi.  
*It reports no error.*

Kết quả tệ đi âm thầm.  
*The results quietly get worse.*

Bạn cần model **đa ngôn ngữ**.  
*You need a **multilingual** model.*

**Bạn quên `dispose()` trong vòng lặp dài.**  
***You forget `dispose()` inside a long loop.***

Bộ nhớ bị rò rỉ.  
*Memory leaks away.*

Chương trình lâu dần sẽ sập.  
*The program eventually crashes.*

**Bạn sửa review nhiều lần.**  
***You edit the reviews many times.***

Thao tác đó ghi đè vector.  
*That operation overwrites the vector.*

Hệ thống sẽ chậm.  
*The system gets slow.*

Bạn ưu tiên giữ review cố định.  
*You prefer to keep the reviews fixed.*

## ✅ Nghỉ một chút — tự kiểm Chặng 3
*✅ Take a break — self-check for Stage 3*

1. Vì sao **đừng cắt vụn câu** trước khi đưa vào USE?  
   *Why should you **not shred the sentence** before feeding USE?*
2. "Nướng cả khay bánh" nghĩa là gì trong ngữ cảnh này?  
   *What does "baking a whole tray" mean in this context?*  
   Bạn phải cẩn thận điều gì?  
   *What must you be careful about?*
3. Vì sao **review** lại hợp tự nhiên với Cassandra?  
   *Why do **reviews** fit Cassandra so naturally?*  
   Nhắc bạn: chỉ thêm-không-sửa.  
   *A hint: they are add-only.*

---

# Phần 4 — 🟣 Chặng 4: Tư duy "sếp" (chỗ ăn điểm nhất)
*Part 4 — 🟣 Stage 4: "boss" thinking (where you score the most)*

> **Chặng này có gì — what this stage holds**
>
> Ba chặng trước dạy "làm thế nào".  
> *The three earlier stages taught "how to do it".*
>
> Chặng này có **bài học lớn nhất của cả bài**.  
> *This stage holds **the biggest lesson of the whole course**.*
>
> Bài học đó phân biệt người mới với người giỏi.  
> *That lesson separates a beginner from an expert.*

## 4.1. ⭐ VÌ SAO "làm sạch chữ" lại HẠI với model như USE
*4.1. ⭐ WHY "cleaning the text" HURTS models like USE*

Đây là điểm quan trọng nhất.  
*This is the most important point.*

Bạn đọc thật chậm.  
*Read it very slowly.*

**Ngày xưa, máy đọc chữ kiểu "đếm từ".**  
***In the old days, machines read text by "counting words".***

Nó chỉ đếm mỗi từ xuất hiện bao nhiêu lần.  
*It only counted how many times each word appeared.*

Nó **không quan tâm thứ tự**.  
*It **ignored word order**.*

Nó cũng không hiểu các từ vặt.  
*It also did not understand the small words.*

Với kiểu cũ này, bỏ bớt "the, is, and" giúp bớt nhiễu.  
*With that old style, dropping "the, is, and" cut down the noise.*

Cách làm đó **có ích**.  
*That practice was **useful**.*

Kiểu cũ này tên là bag-of-words.  
*That old style is named bag-of-words.*

Tên gọi khác là TF-IDF.  
*Another name for it is TF-IDF.*

Bạn không cần nhớ tên.  
*You do not need to remember the names.*

**USE thì khác hẳn.**  
***USE is completely different.***

Nó **"đọc hiểu" cả câu**.  
*It **"reads and understands" the whole sentence**.*

Nó để ý thứ tự.  
*It pays attention to order.*

Nó để ý ngữ cảnh.  
*It pays attention to context.*

Với USE, mấy từ vặt lại **mang nghĩa sống còn**.  
*For USE, those small words carry **life-or-death meaning**.*

Hãy xem câu *"the food was **not** good"*.  
*Look at the sentence "the food was **not** good".*

Nghĩa tiếng Việt là "đồ ăn **không** ngon".  
*The Vietnamese meaning is "đồ ăn không ngon".*

Chữ **"not"** nằm trong danh sách stopwords ở nhiều thư viện.  
*The word **"not"** sits in the stopword list of many libraries.*

Bạn bỏ chữ "not" đi.  
*You drop the word "not".*

Câu còn lại là *"the food was good"*.  
*What remains is "the food was good".*

Nghĩa tiếng Việt là "đồ ăn ngon".  
*The Vietnamese meaning is "đồ ăn ngon".*

**Ý nghĩa bị đảo ngược 180 độ!**  
***The meaning is flipped 180 degrees!***

Chữ **"but"** nghĩa là "nhưng".  
*The word **"but"** means "nhưng".*

Chữ này báo hiệu "khen rồi chê".  
*This word signals "praise then complain".*

Bạn bỏ nó đi.  
*You drop it.*

Bạn mất luôn sắc thái đó.  
*You lose that nuance entirely.*

USE được "dạy" trên **câu tự nhiên**.  
*USE was "taught" on **natural sentences**.*

Bạn đưa cho nó một mớ từ cắt vụn.  
*You hand it a pile of shredded words.*

Đó là thứ nó chưa từng thấy.  
*That is something it has never seen.*

Nó hiểu lệch.  
*It understands things wrongly.*

> **Cách nhớ đắt giá — a valuable way to remember**
>
> *"Bỏ stopwords cho model kiểu USE giống như xé bớt chữ trong câu."*  
> *"Dropping stopwords for a USE-style model is like tearing words out of a sentence."*
>
> *"Bạn xé xong rồi bắt người ta đoán ý."*  
> *"You tear them out and then make people guess the meaning."*
>
> *"'not good' biến thành 'good'."*  
> *"'not good' turns into 'good'."*

Đây là **kết luận của sếp**.  
*Here is the **boss-level conclusion**.*

Với các model hiện đại, bạn **chỉ làm sạch tối thiểu**.  
*With modern models, you **clean only the bare minimum**.*

USE và các model tương tự thuộc nhóm này.  
*USE and similar models belong to this group.*

Cắt khoảng trắng thừa là đủ.  
*Trimming extra whitespace is enough.*

**Bạn đừng bỏ stopwords.**  
***Do not remove stopwords.***

**Bạn đừng cắt gốc từ.**  
***Do not stem the words.***

Video nói bước này "tùy chọn".  
*The video calls this step "optional".*

Chính xác hơn là bạn **thường nên bỏ hẳn** bước này.  
*More accurately, you **should usually drop it entirely**.*

> **Vì sao đây là "bẫy nguy hiểm" — why this is a "dangerous trap"**
>
> Làm sai bước này **không làm chương trình sập**.  
> *Getting this step wrong **does not crash the program**.*
>
> Nó chỉ **lặng lẽ làm kết quả tệ đi**.  
> *It just **quietly makes the results worse**.*
>
> Chẳng ai thấy lỗi.  
> *Nobody sees an error.*
>
> Người giỏi phải **chặn cái sai này từ đầu**.  
> *A strong engineer must **block this mistake from the start**.*

## 4.2. Nạp dữ liệu ở quy mô lớn (làm sao không sập)
*4.2. Loading data at large scale (how to avoid crashing)*

**Bạn làm ngoài giờ, theo mẻ.**  
***You run it off-hours, in batches.***

Bạn đừng biến-thành-vector ngay lúc người dùng đang chờ.  
*Do not vectorize while the user is waiting.*

Bạn gom lại rồi chạy thành mẻ.  
*You gather them up and run them as a batch.*

**Bạn chỉ xử lý cái mới.**  
***You process only the new ones.***

Review cũ đã có vector rồi.  
*The old reviews already have vectors.*

Bạn bỏ qua chúng.  
*You skip them.*

Review không sửa.  
*Reviews are never edited.*

Hệ thống gần như chỉ thêm mới.  
*The system almost only adds new rows.*

**Bạn đừng dồn quá nhanh.**  
***Do not push too fast.***

Bạn tạo vector nhanh hơn Cassandra kịp nuốt.  
*You create vectors faster than Cassandra can swallow them.*

Hệ thống sẽ nghẽn.  
*The system chokes.*

Bạn giữ nhịp vừa phải.  
*You keep a moderate pace.*

**Cái nào lỗi thì để riêng.**  
***Set the failed ones aside.***

Một review tạo vector hỏng.  
*One review fails to produce a vector.*

Bạn đẩy nó vào "hàng đợi lỗi".  
*You push it into an "error queue".*

Bạn xử lý nó sau.  
*You handle it later.*

Bạn đừng để nó chặn cả mẻ.  
*Do not let it block the whole batch.*

## 4.3. Chọn model cho đúng
*4.3. Choosing the right model*

**USE** cho 512 số.  
***USE** gives 512 numbers.*

USE miễn phí.  
*USE is free.*

USE chạy tại máy bạn.  
*USE runs on your own machine.*

USE giỏi tiếng Anh.  
*USE is good at English.*

USE tốt để học.  
*USE is good for learning.*

USE tốt để demo.  
*USE is good for a demo.*

Review của bạn có **nhiều thứ tiếng**.  
*Your reviews come in **many languages**.*

Bạn cần **chất lượng cao**.  
*You need **high quality**.*

Bạn dùng model **đa ngôn ngữ** — multilingual.  
*You use a **multilingual** model.*

Bạn cũng có thể dùng model trả phí xịn hơn.  
*You can also use a better paid model.*

Bạn dùng cách đo **cosine** cho lành.  
*You use **cosine** for safety.*

Bạn khỏi lo bước chuẩn hóa.  
*You then need not worry about the normalize step.*

## 4.4. Nói cho người không rành kỹ thuật
*4.4. Explaining it to a non-technical person*

*"Ta cho máy 'đọc hiểu' từng review."*  
*"We let the machine 'read and understand' each review."*

*"Ta gắn cho mỗi review một **dấu vân tay ý nghĩa**."*  
*"We attach a **meaning fingerprint** to each review."*

*"Nhờ đó ta tìm được các review nói cùng một điều."*  
*"That lets us find reviews saying the same thing."*

*"Các review đó dùng từ khác nhau."*  
*"Those reviews use different words."*

*"Cách này giúp phát hiện xu hướng phàn nàn."*  
*"This helps us spot complaint trends."*

*"Ví dụ là giao trễ và đồ nguội."*  
*"Examples are late delivery and cold food."*

*"Cách tìm-theo-chữ bỏ sót các xu hướng đó."*  
*"Word-based search misses those trends."*

Bạn nêu thêm **chi phí ẩn**.  
*You also raise the **hidden cost**.*

Bước "làm sạch chữ" rất dễ làm sai.  
*The "text cleaning" step is very easy to get wrong.*

Cái sai đó **không báo lỗi**.  
*That mistake **raises no error**.*

Nó chỉ âm thầm làm kết quả kém đi.  
*It only quietly degrades the results.*

Bạn là người dẫn dắt.  
*You are the one leading.*

Bạn phải chặn nó ngay từ khâu review code.  
*You must block it right at code review.*

## 4.5. 📐 Trả lời câu hỏi thiết kế (như phỏng vấn)
*4.5. 📐 Answering a design question (interview style)*

> **Đề — the prompt**
>
> *"Hãy làm hệ 'thấu hiểu review'."*  
> *"Build a 'review understanding' system."*
>
> *"Hệ này nạp 100 triệu review."*  
> *"The system loads 100 million reviews."*
>
> *"Hệ này tìm review tương tự."*  
> *"The system finds similar reviews."*
>
> *"Hệ này phát hiện chủ đề phàn nàn."*  
> *"The system detects complaint topics."*
>
> *"Bạn làm trên Cassandra."*  
> *"You build it on Cassandra."*

Bạn trả lời theo 5 nhịp.  
*You answer in 5 beats.*

Bạn đọc như văn nói.  
*You deliver it like spoken language.*

1. **Hỏi lại cho rõ.**  
   ***Clarify first.***  
   Review có sửa được không?  
   *Can a review be edited?*  
   Review có nhiều thứ tiếng không?  
   *Are the reviews in many languages?*  
   Hệ cần tức thời không?  
   *Does the system need to be instant?*  
   Hệ chạy theo mẻ được không?  
   *Can the system run in batches?*  
   Người dùng có cần lọc theo nhà hàng không?  
   *Do users need to filter by restaurant?*  
   Người dùng có cần lọc theo thời gian không?  
   *Do users need to filter by time?*
2. **Khâu nạp.**  
   ***The loading step.***  
   Bạn chạy theo mẻ ngoài giờ.  
   *You run batches off-hours.*  
   Bạn **đưa chữ gần như nguyên bản**.  
   *You **pass the text nearly as-is**.*  
   Bạn **KHÔNG bỏ stopwords**.  
   *You **do NOT remove stopwords**.*  
   Bạn gom lô khoảng 64 cái.  
   *You group batches of about 64 items.*  
   Bạn dọn bộ nhớ mỗi vòng.  
   *You clear the memory every round.*  
   Bạn lưu song song có chừng mực.  
   *You save in parallel, in moderation.*  
   Cái lỗi thì bạn để riêng.  
   *You set the failed ones aside.*  
   Bạn chỉ nạp review mới.  
   *You load only the new reviews.*  
   Review không sửa.  
   *Reviews are never edited.*  
   Đặc điểm đó hợp với Cassandra.  
   *That trait suits Cassandra.*
3. **Chọn model.**  
   ***Choosing the model.***  
   Dữ liệu có nhiều thứ tiếng.  
   *The data spans many languages.*  
   Bạn dùng model đa ngôn ngữ.  
   *You use a multilingual model.*  
   Bạn tạo cột vector.  
   *You create the vector column.*  
   Bạn tạo mục lục SAI theo cosine.  
   *You create the SAI index with cosine.*
4. **Tìm kiếm.**  
   ***Searching.***  
   Câu lệnh là `ORDER BY review_vector ANN OF [câu hỏi] LIMIT k`.  
   *The statement is `ORDER BY review_vector ANN OF [the question] LIMIT k`.*  
   Chủ đề phàn nàn được phát hiện theo cách khác.  
   *Complaint topics are detected in a different way.*  
   Bạn biến các câu mẫu thành vector.  
   *You turn sample phrases into vectors.*  
   Ví dụ là "giao trễ" và "đồ nguội".  
   *Examples are "giao trễ" and "đồ nguội".*  
   Bạn gom các review gần các vector đó.  
   *You group the reviews closest to those vectors.*
5. **Nói rõ đánh đổi.**  
   ***State the trade-off clearly.***  
   *"Tôi cố ý KHÔNG bỏ stopwords."*  
   *"I deliberately do NOT remove stopwords."*  
   *"Với model hiểu-cả-câu, 'not' và 'but' đổi nghĩa."*  
   *"For a sentence-level model, 'not' and 'but' change the meaning."*  
   *"Tôi giữ review cố định."*  
   *"I keep the reviews immutable."*  
   *"Cách đó né được chuyện chậm của Cassandra."*  
   *"That dodges Cassandra's slowdown problem."*

> **Điểm ăn tiền — what wins you marks**
>
> Bạn biết **"làm sạch chữ hại model hiểu-câu"**.  
> *You know that **"text cleaning hurts sentence-level models"**.*
>
> Bạn giữ review **cố định (append-only)**.  
> *You keep reviews **immutable (append-only)**.*
>
> Đặc điểm đó hợp với Cassandra.  
> *That trait suits Cassandra.*
>
> Bạn viết **đúng cú pháp `ANN OF`**.  
> *You write the **correct `ANN OF` syntax**.*

## ✅ Nghỉ một chút — tự kiểm Chặng 4
*✅ Take a break — self-check for Stage 4*

1. Vì sao bỏ stopwords **hại** với USE?  
   *Why does removing stopwords **hurt** with USE?*  
   Vì sao nó **có ích** với cách "đếm từ" ngày xưa?  
   *Why was it **useful** with the old "word counting" approach?*  
   Cho ví dụ với chữ "not".  
   *Give an example with the word "not".*
2. Vì sao đây là bẫy **nguy hiểm** hơn một lỗi thường?  
   *Why is this trap **more dangerous** than an ordinary bug?*
3. Ở quy mô lớn, kể 3 việc cần làm để khâu nạp không sập.  
   *At large scale, name 3 things that keep the loading step from crashing.*

---

# Phần 5 — 🎯 Ôn nhanh trước khi phỏng vấn
*Part 5 — 🎯 A quick review before the interview*

## 5.1. Mười điều nếu chỉ nhớ được mười điều
*5.1. Ten things, if you can only remember ten*

1. Đây là cả dây chuyền.  
   *Here is the whole pipeline.*  
   kết nối → tạo bảng (**+ mục lục SAI**) → tạo vector → lưu → tìm bằng `ANN OF`.  
   *connect → create the table (**+ SAI index**) → build vectors → save → search with `ANN OF`.*
2. **Bỏ stopwords HẠI model hiểu-câu như USE.**  
   ***Removing stopwords HURTS a sentence-level model like USE.***  
   Chữ "not" và "but" đổi nghĩa.  
   *The words "not" and "but" flip the meaning.*  
   Bạn đưa chữ gần như nguyên bản.  
   *You pass the text nearly as-is.*
3. Lệnh đúng là **`.embed()`**.  
   *The correct command is **`.embed()`**.*  
   Lệnh này nhận **cả câu**.  
   *This command takes **a whole sentence**.*  
   Lệnh này không nhận mảng từ.  
   *This command does not take an array of words.*  
   Lệnh đúng không phải `.encode()`.  
   *The correct command is not `.encode()`.*
4. Video **quên mục lục SAI**.  
   *The video **forgets the SAI index**.*  
   Hệ thống không có mục lục đó.  
   *The system has no such index.*  
   `ANN OF` sẽ báo lỗi.  
   *`ANN OF` then throws an error.*
5. Ở quy mô lớn, bạn **tạo vector theo lô**.  
   *At large scale, you **build vectors in batches**.*  
   Bạn **lưu song song có chừng mực**.  
   *You **save in parallel, in moderation**.*  
   Bạn đừng làm từng cái.  
   *Do not do them one at a time.*
6. Review bị lỗi.  
   *A review fails.*  
   Vector bị rỗng.  
   *The vector comes out empty.*  
   Bạn **bỏ qua** nó.  
   *You **skip** it.*  
   Bạn **ghi log**.  
   *You **write a log line**.*  
   Bạn đừng để chết cả mẻ.  
   *Do not let the whole batch die.*
7. Review nên **cố định**.  
   *Reviews should stay **immutable**.*  
   Kiểu đó gọi là **append-only**.  
   *That style is called **append-only**.*  
   Cách này né chuyện chậm của Cassandra.  
   *This dodges Cassandra's slowdown.*
8. Bạn **dọn bộ nhớ bằng `dispose` mỗi vòng**.  
   *You **free the memory with `dispose` every round**.*  
   Bộ nhớ sẽ rò rỉ.  
   *Otherwise the memory leaks.*  
   Chương trình sẽ sập.  
   *The program then crashes.*
9. USE giỏi tiếng Anh.  
   *USE is good at English.*  
   Dữ liệu có nhiều thứ tiếng.  
   *The data spans many languages.*  
   Bạn dùng model đa ngôn ngữ.  
   *You use a multilingual model.*
10. Cú pháp đúng là `ORDER BY cột ANN OF [vector] LIMIT k`.  
    *The correct syntax is `ORDER BY column ANN OF [vector] LIMIT k`.*  
    Bạn thêm `similarity_cosine` để lấy điểm.  
    *You add `similarity_cosine` to get the score.*

## 5.2. Code cần thuộc lòng
*5.2. Code you should know by heart*

```javascript
// Tạo vector ĐÚNG (gần như nguyên bản, .embed, dọn bộ nhớ)
// Build the vector the RIGHT way (nearly as-is, .embed, free the memory)
const t = await model.embed([text.trim()]);
const vec = t.arraySync()[0]; t.dispose();

// Lưu (prepared)
// Save it (prepared statement)
await client.execute(
  "INSERT INTO food_reviews (review_id, review_text, review_vector) VALUES (?,?,?)",
  [id, text, vec], { prepare: true });

// Tìm kiếm
// Search
await client.execute(
  `SELECT review_text, similarity_cosine(review_vector, ?) AS score
   FROM food_reviews ORDER BY review_vector ANN OF ? LIMIT ?`,
  [qVec, qVec, 5], { prepare: true });
```

## 5.3. Ba câu ví von để nhớ
*5.3. Three analogies to remember*

**Bỏ stopwords cho model hiểu-câu là xé bớt chữ trong câu.**  
***Removing stopwords for a sentence-level model is tearing words out of a sentence.***

**Bạn xé xong rồi bắt người ta đoán ý.**  
***You tear them out and then make people guess the meaning.***

**"not good" thành "good".**  
***"not good" becomes "good".***

**Khâu nạp là một dây chuyền.**  
***The loading step is an assembly line.***

**Dây chuyền đó đọc review → dán vân tay ý nghĩa → xếp vào kho.**  
***That line reads the review → attaches a meaning fingerprint → files it into the store.***

**Tạo vector theo lô là nướng cả khay bánh.**  
***Building vectors in batches is baking a whole tray of cakes.***

**Bạn không nướng từng cái bánh.**  
***You do not bake one cake at a time.***

## 5.4. Câu hỏi phỏng vấn + trả lời ngắn
*5.4. Interview questions with short answers*

1. **"Có nên bỏ stopwords trước khi embed bằng USE không?"** *(bẫy kinh điển)*  
   ***"Should you remove stopwords before embedding with USE?"** (the classic trap)*  
   Câu trả lời là **không**.  
   *The answer is **no**.*  
   USE hiểu cả câu.  
   *USE understands the whole sentence.*  
   Bỏ "not" và "but" làm đổi nghĩa.  
   *Dropping "not" and "but" changes the meaning.*  
   Kết quả sẽ lệch.  
   *The result comes out skewed.*  
   Bạn chỉ làm sạch tối thiểu.  
   *You clean only the bare minimum.*  
   Bỏ stopwords chỉ hợp cách "đếm từ" ngày xưa.  
   *Removing stopwords only suits the old "word counting" approach.*

2. **"Lệnh nào của USE tạo vector?"**  
   ***"Which USE command builds the vector?"***  
   Lệnh là `model.embed([câu])`.  
   *The command is `model.embed([sentence])`.*  
   Kết quả là bảng số [n, 512].  
   *The result is an [n, 512] number table.*  
   Lệnh nhận **cả câu**.  
   *The command takes **a whole sentence**.*  
   Lệnh không nhận mảng từ.  
   *The command does not take an array of words.*  
   Lệnh không phải `.encode()`.  
   *The command is not `.encode()`.*

3. **"Tạo bảng xong, `ANN OF` báo lỗi, vì sao?"**  
   ***"The table is created and `ANN OF` errors out, why?"***  
   Cột vector thiếu **mục lục SAI**.  
   *The vector column is missing the **SAI index**.*  
   Bạn chạy `CREATE INDEX ... USING 'sai'`.  
   *You run `CREATE INDEX ... USING 'sai'`.*

4. **"Làm từng review trong vòng lặp có vấn đề gì khi dữ liệu lớn?"** *(câu phân biệt trình độ)*  
   ***"What is wrong with looping review by review on large data?"** (the level-separating question)*  
   Cách đó bỏ phí lợi thế gom lô.  
   *That approach wastes the batching advantage.*  
   Cách đó tốn nhiều lượt đi-về.  
   *That approach costs many round trips.*  
   Cách đó dễ rò bộ nhớ.  
   *That approach leaks memory easily.*  
   Bạn gom lô.  
   *You batch them.*  
   Bạn lưu song song có giới hạn.  
   *You save in parallel with a limit.*  
   Bạn dọn bộ nhớ.  
   *You free the memory.*

5. **"Review tạo vector lỗi thì xử lý sao?"**  
   ***"How do you handle a review whose vector fails?"***  
   Bạn trả `null`.  
   *You return `null`.*  
   Bạn bỏ qua review đó.  
   *You skip that review.*  
   Bạn ghi log.  
   *You write a log line.*  
   Bạn thử lại sau.  
   *You retry it later.*  
   Bạn đừng để một cái hỏng chặn cả mẻ.  
   *Do not let one broken item block the whole batch.*

6. **"Vì sao review nên cố định trong Cassandra?"**  
   ***"Why should reviews stay immutable in Cassandra?"***  
   Ghi đè cột vector sinh ra "bia mộ".  
   *Overwriting the vector column creates tombstones.*  
   Việc tìm kiếm sẽ chậm.  
   *Searching then gets slow.*  
   Review vốn không sửa.  
   *Reviews are never edited anyway.*  
   Đặc điểm đó hợp tự nhiên với Cassandra.  
   *That trait fits Cassandra naturally.*

7. **"USE ổn cho review tiếng Việt không?"**  
   ***"Is USE fine for Vietnamese reviews?"***  
   Câu trả lời là không hẳn.  
   *The answer is not really.*  
   USE bản nhẹ chủ yếu giỏi tiếng Anh.  
   *The light USE model is mainly good at English.*  
   Nó hiểu tiếng Việt kém một cách âm thầm.  
   *It handles Vietnamese poorly and silently.*  
   Bạn dùng model đa ngôn ngữ.  
   *You use a multilingual model.*

## 5.5. Vài câu "một dòng" nói ra là ghi điểm
*5.5. A few "one-liners" that score points*

*"Bỏ stopwords cho model hiểu-câu là tự tay biến 'not good' thành 'good'."*  
*"Removing stopwords for a sentence-level model turns 'not good' into 'good' with your own hands."*

*"Đừng làm việc đó."*  
*"Do not do it."*

*"USE ăn cả câu."*  
*"USE eats a whole sentence."*

*"USE không ăn mảnh từ."*  
*"USE does not eat word fragments."*

*"Lệnh là `.embed()`."*  
*"The command is `.embed()`."*

*"Lệnh không phải `.encode()`."*  
*"The command is not `.encode()`."*

*"Tạo bảng thôi chưa đủ."*  
*"Creating the table alone is not enough."*

*"Bảng thiếu mục lục SAI."*  
*"The table lacks the SAI index."*

*"`ANN OF` chỉ là một câu lệnh lỗi."*  
*"`ANN OF` is then just a broken statement."*

*"Review là dữ liệu cố định trời cho."*  
*"Reviews are immutable data by nature."*

*"Hãy tận dụng nó để né chuyện chậm của Cassandra."*  
*"Use that to dodge Cassandra's slowdown."*

*"Ở quy mô lớn, hãy tạo vector theo lô."*  
*"At large scale, build the vectors in batches."*

*"Hãy lưu có kiểm soát."*  
*"Save under control."*

*"Làm từng cái là công thức cho tràn bộ nhớ."*  
*"Doing them one at a time is a recipe for memory overflow."*

*"Làm từng cái cũng gây nghẽn."*  
*"Doing them one at a time also causes congestion."*

*"Làm sạch chữ sai không gây sập."*  
*"Wrong text cleaning causes no crash."*

*"Nó chỉ lặng lẽ làm kết quả tệ đi."*  
*"It only quietly makes the results worse."*

*"Bạn phải chặn nó từ đầu."*  
*"You must block it from the start."*

---

### 📌 Ghi nhớ nhanh (giữa 2026)
*📌 Quick recall (mid-2026)*

**Đây là chỗ sửa lại video gốc.**  
***Here are the corrections to the original video.***

Lệnh là **`.embed()`**.  
*The command is **`.embed()`**.*

Lệnh không phải `.encode()`.  
*The command is not `.encode()`.*

Làm sạch chữ nặng tay thường **HẠI** với USE.  
*Heavy-handed text cleaning usually **HURTS** with USE.*

Ví dụ là bỏ stopwords và bỏ dấu câu.  
*Examples are removing stopwords and stripping punctuation.*

Bạn nên đưa chữ gần như nguyên bản.  
*You should pass the text nearly as-is.*

Bảng cần **mục lục SAI**.  
*The table needs the **SAI index**.*

Lúc đó `ANN OF` mới chạy được.  
*Only then does `ANN OF` work.*

USE cho 512 số.  
*USE gives 512 numbers.*

USE nhận cả câu.  
*USE takes a whole sentence.*

USE chủ yếu giỏi tiếng Anh.  
*USE is mainly good at English.*

Dữ liệu có nhiều thứ tiếng.  
*The data spans many languages.*

Bạn dùng model đa ngôn ngữ.  
*You use a multilingual model.*

Cú pháp Cassandra là `ORDER BY cột ANN OF [vector] LIMIT k`.  
*The Cassandra syntax is `ORDER BY column ANN OF [vector] LIMIT k`.*

Bạn dùng thêm `similarity_cosine`.  
*You also use `similarity_cosine`.*

Cột vector nên cố định — append-only.  
*The vector column should stay immutable, append-only.*

Cách này né được "bia mộ".  
*This dodges the tombstones.*

Ở quy mô lớn, bạn gom lô.  
*At large scale, you batch the work.*

Bạn lưu song song có kiểm soát.  
*You save in parallel under control.*

Bạn dọn bộ nhớ.  
*You free the memory.*

Bạn để riêng cái lỗi.  
*You set the failed ones aside.*

Bạn muốn chắc chắn.  
*You want to be sure.*

Bạn xem tài liệu chính thức.  
*You read the official documentation.*

Nguồn là tfjs-models USE, cassandra.apache.org/doc và docs.datastax.com.  
*The sources are tfjs-models USE, cassandra.apache.org/doc and docs.datastax.com.*
