# Đưa Review vào Cassandra để Tìm-theo-nghĩa — BẢN SIÊU DỄ
### Dây chuyền 8 bước bằng Node.js. Đọc chậm, mỗi lần một ý.

> **Đọc thế nào cho đỡ mệt:** Đi từ trên xuống, đừng nhảy. Mỗi phần chỉ dạy **một ý**. Từ tiếng Anh nào cũng được dịch + ví von ngay tại chỗ. Mệt thì dừng ở mỗi mốc "✅" rồi nghỉ.
>
> **Bài này rốt cuộc dạy gì?** Bạn có cả đống **review** (lời đánh giá nhà hàng/món ăn). Bạn muốn máy **hiểu ý** từng review rồi tìm được các review **nói cùng một điều** — dù chúng dùng từ khác nhau. Muốn vậy, trước hết phải **đưa review vào Cassandra dưới dạng vector**. Đó là 90% nội dung bài này (khâu "nạp dữ liệu").

> ## ⚠️ BA CHỖ VIDEO GỐC CHƯA CHUẨN — nhớ trước
> Ba điều này hay bị hỏi bẫy, khắc vào đầu ngay:
>
> **1. Đừng "làm sạch" chữ trước khi cho vào model.**
> Video bỏ bớt các từ vặt ("the", "is", "not"...) trước khi biến chữ thành vector. Với model kiểu USE, việc này **làm KÉM chất lượng** — đây là bài học lớn nhất, giải thích kỹ ở Phần 4.
>
> **2. Tên lệnh là `.embed()`, không phải `.encode()`.**
> Video gọi nhầm. Lệnh đúng để biến chữ thành vector là **`.embed()`**.
>
> **3. Tạo bảng thôi chưa đủ — phải tạo "mục lục" mới tìm được.**
> Video quên bước tạo **mục lục (index) SAI**. Không có nó thì câu tìm kiếm sẽ báo lỗi.

---

# Phần 0 — 🗺️ Đường đi của cả bài

- 🟢 **Chặng 1 (Dễ nhất):** Hiểu bài toán, và nhìn qua **8 bước** của dây chuyền.
- 🟡 **Chặng 2 (Bắt tay làm):** Viết đủ 8 bước bằng Node.js cho chạy được, rồi thêm câu **tìm kiếm**.
- 🔴 **Chặng 3 (Hiểu sâu hơn):** Vì sao "làm sạch chữ" lại hại, và cách làm cho **nhanh + không sập** khi dữ liệu lớn.
- 🟣 **Chặng 4 (Tư duy sếp):** Thiết kế ở quy mô 100 triệu review, chọn model, trả lời phỏng vấn.

---

# Phần 1 — 🟢 Chặng 1: Hiểu bài toán và 8 bước

## 1.1. Câu chuyện mở đầu

Bạn có hàng triệu review nhà hàng. Bạn muốn hỏi máy: *"Tìm cho tôi các review than phiền về **giao hàng trễ**."*

Cách cũ là **tìm theo chữ** (dò xem review nào có đúng chữ "giao trễ"). Nhưng người ta viết đủ kiểu: *"đợi mãi mới tới"*, *"ship rùa bò"*, *"cả tiếng mới có đồ"* — **không câu nào chứa đúng chữ "giao trễ"**, nên bị bỏ sót hết.

Ta cần máy **hiểu ý**, không phải trùng chữ. Đó là việc **tìm-theo-nghĩa** (vector search) làm được.

## 1.2. Nhắc lại "vector" trong một phút

Hãy tưởng tượng một **tấm bản đồ**. Ta đặt mỗi review lên bản đồ đó sao cho: hai review **nói cùng một ý** thì nằm **gần nhau**, khác ý thì **xa nhau**.

Vị trí của một review trên bản đồ, viết bằng một dãy số, gọi là **vector** (hay **embedding** — "tọa độ ý nghĩa"). Tìm "review nói cùng điều" = tìm các điểm gần nhau trên bản đồ. Máy làm việc này cực nhanh.

Ai vẽ ra dãy số đó? Một **model** — coi như **cái máy dịch** từ "câu chữ" sang "tọa độ". Model dùng ở đây tên là **USE** (Universal Sentence Encoder — "bộ mã hóa câu"), nó biến mỗi câu thành **512 số**, chạy miễn phí ngay trên máy bạn.

## 1.3. Nhưng bài này chủ yếu là khâu "nạp", không phải "tìm"

Đây là điểm khiến nhiều người bất ngờ. Muốn *tìm* được, trước hết phải *nạp* mọi review vào kho dưới dạng vector. Khâu nạp này chiếm gần hết công sức, và cũng là chỗ dễ làm sai. Nên bài tập trung vào nó.

## 1.4. Tám bước — khung xương của dây chuyền

```
1. Chuẩn bị đồ nghề     (mấy thư viện: cassandra-driver, USE...)
2. Kết nối tới Cassandra
3. Tạo bảng             (food_reviews, có cột chứa vector)  + tạo MỤC LỤC
4. (Tùy chọn) làm sạch chữ  ← CẨN THẬN: thường NÊN BỎ bước này
5. Biến review thành vector  (dùng USE)
6. Lưu review vào bảng
7. Lặp qua từng review     (làm bước 5 + 6 cho từng cái)
8. Ghép tất cả lại thành hàm chính chạy một phát
```

## 1.5. Vài từ cần làm quen (chỉ cần gật đầu)

> - **`cassandra-driver`** = bộ đồ nghề để code Node.js nói chuyện được với Cassandra.
> - **USE** = model biến câu → vector 512 số (đã nói ở trên).
> - **Prepared statement** (câu lệnh chuẩn bị sẵn) = một câu lệnh viết sẵn có "ô trống", rồi điền giá trị vào sau. Nhanh hơn và **an toàn hơn** ghép chuỗi bằng tay.
> - **Stopwords** (từ dừng) = các từ vặt hay gặp mà "tưởng như" ít nghĩa: "the", "is", "and", "not"... (Chữ "not" nằm trong nhóm này, và đó chính là mầm tai họa — xem Phần 4.)
> - **Làm sạch chữ** (preprocessing) = cắt gọt câu trước khi đưa vào model: hạ chữ thường, bỏ dấu câu, bỏ stopwords...

## 1.6. Một review đi qua dây chuyền (chạy tay)

Review: *"The food was amazing but the delivery was very slow."*
(Tạm dịch: "Đồ ăn tuyệt nhưng giao thì rất chậm.")

- Nếu **làm sạch chữ** → còn `"food amazing delivery slow"` (đã bỏ "the", "was", "but", "very"...).
- Rồi biến thành vector 512 số.
- Rồi lưu vào bảng.

> 🧩 Để ý: bước làm sạch vừa **vứt mất** chữ "but... very slow" — cái sắc thái "khen rồi chê" mà model vốn hiểu được. Đây là mầm mống rắc rối. Nhớ chỗ này, Phần 4 sẽ mổ xẻ.

## 1.7. Nhìn thử code khung (chưa cần hiểu hết)

```javascript
const cassandra = require("cassandra-driver");                          // đồ nghề nối Cassandra
const use = require("@tensorflow-models/universal-sentence-encoder");   // model USE
require("@tensorflow/tfjs-node");

const client = new cassandra.Client({
  contactPoints: ["127.0.0.1"],       // địa chỉ máy Cassandra
  localDataCenter: "datacenter1",
  keyspace: "reviews_ks",
});

async function run() {
  const model = await use.load();                          // tải model về
  const review = "The food was amazing but delivery was slow";
  const t = await model.embed([review]);                   // .embed() — KHÔNG .encode()
  const vec = t.arraySync()[0];                            // lấy ra vector 512 số
  t.dispose();                                             // dọn bộ nhớ tạm

  await client.execute(
    "INSERT INTO food_reviews (review_id, review_text, review_vector) VALUES (?,?,?)",
    [1, review, vec], { prepare: true }                    // lưu vào bảng
  );
  await client.shutdown();
}
run();
```

## ✅ Nghỉ một chút — tự kiểm Chặng 1
1. Vì sao phần lớn công việc "tìm-theo-nghĩa" thực ra nằm ở khâu **nạp dữ liệu**?
2. Lệnh đúng để biến chữ thành vector là gì?
3. **Prepared statement** hơn gì so với ghép chuỗi bằng tay?

---

# Phần 2 — 🟡 Chặng 2: Viết đủ 8 bước

> Chặng 1 cho khung. Giờ làm từng bước cho chạy được, rồi thêm câu tìm kiếm ở cuối.

## Bước 1–2 — Chuẩn bị đồ nghề & kết nối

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

```javascript
async function createTable() {
  // Tạo bảng có cột review_vector chứa 512 số
  await client.execute(`
    CREATE TABLE IF NOT EXISTS food_reviews (
      review_id     int PRIMARY KEY,
      user_id       int,
      restaurant_id int,
      review_text   text,
      review_vector VECTOR<FLOAT, 512>
    )`);

  // 🧩 Video quên bước này! Phải có MỤC LỤC (SAI) mới tìm-theo-nghĩa được.
  await client.execute(`
    CREATE INDEX IF NOT EXISTS review_vector_idx
      ON food_reviews(review_vector) USING 'sai'`);
}
```

> **SAI** = cái "mục lục" giúp Cassandra tìm nhanh trên cột vector (như mục lục cuối sách để khỏi lật từng trang). Không có nó, câu tìm kiếm sẽ **báo lỗi**.

## Bước 4 — "Làm sạch chữ" (⚠️ đọc kỹ Phần 4 trước khi dùng)

Đây là bản trong video. **Đưa vào chỉ để bạn biết mặt — thường KHÔNG nên dùng với USE:**

```javascript
// CÓ THỂ GÂY HẠI với USE. Xem Phần 4. Không khuyến nghị.
function preprocessText(text, stopwords) {
  return text.toLowerCase()
    .replace(/[^\w\s]/g, "")                  // bỏ dấu câu
    .split(/\s+/)                             // cắt thành từng từ
    .filter(w => !stopwords.includes(w));     // bỏ các từ vặt -> ra một MẢNG TỪ
}
```

> 🧩 Ngoài chuyện hại chất lượng, còn một **lỗi ngầm**: USE nhận **cả một câu**, không nhận *mảng từ rời*. Nếu bạn cắt câu thành mảng từ, phải **ghép lại thành câu** trước khi đưa vào model. Rắc rối — thêm một lý do để bỏ bước này.

## Bước 5 — Biến review thành vector (làm cho đúng)

```javascript
async function generateReviewVector(review, model) {
  // Khuyến nghị: đưa chữ GẦN NHƯ NGUYÊN BẢN (chỉ cắt khoảng trắng thừa)
  const text = (review.review_text || "").trim();
  if (!text) return null;                     // review rỗng -> bỏ qua
  try {
    const t = await model.embed([text]);       // .embed() nhận [một câu]
    const vec = t.arraySync()[0];              // -> mảng 512 số
    t.dispose();                               // dọn bộ nhớ tạm
    return vec;
  } catch (err) {
    console.error("Lỗi khi tạo vector:", err.message);
    return null;                              // lỗi thì trả null, đừng để chết cả chương trình
  }
}
```

## Bước 6–7 — Lưu + lặp qua từng review

```javascript
async function storeReviews(reviews) {
  const model = await use.load();
  const insert = `INSERT INTO food_reviews
    (review_id, user_id, restaurant_id, review_text, review_vector)
    VALUES (?, ?, ?, ?, ?)`;

  for (const r of reviews) {
    const vec = await generateReviewVector(r, model);
    if (!vec) {                                // không tạo được vector -> bỏ, không dừng cả vòng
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
  }
}
main();
```

## Bước 8b — 🧩 Giờ mới thật sự "tìm kiếm" (video thiếu phần này)

```javascript
async function searchSimilarReviews(cauHoi, k = 3) {
  const model = await use.load();
  const t = await model.embed([cauHoi]);       // biến câu hỏi thành vector
  const qVec = t.arraySync()[0]; t.dispose();

  // Câu tìm kiếm ĐÚNG: có ANN OF và LIMIT
  const res = await client.execute(`
    SELECT review_text, similarity_cosine(review_vector, ?) AS score
    FROM food_reviews
    ORDER BY review_vector ANN OF ?
    LIMIT ?`, [qVec, qVec, k], { prepare: true });

  res.rows.forEach(r => console.log(`${r.score.toFixed(3)}  ${r.review_text}`));
}
// searchSimilarReviews("late delivery and cold food")
```

> **Đọc câu tìm kiếm như tiếng Việt:** *"Lấy nội dung review (kèm điểm giống), sắp theo **mức gần nghĩa** với [câu hỏi], lấy k cái đầu."* Đó là `ORDER BY ... ANN OF ... LIMIT`. **Không** có dấu `=` hay `>=`.
> `similarity_cosine` cho **điểm từ 0 đến 1** (gần 1 = giống nhất).

## 2.9. ⚠️ Ba lỗi hay gặp nhất

1. **Quên tạo mục lục SAI** (chỉ tạo bảng) → câu `ANN OF` báo lỗi. Sửa: tạo index ngay ở bước 3.
2. **Đưa mảng từ vào `.embed()`** thay vì cả câu → vector sai. Sửa: `embed(["cả câu nguyên vẹn"])`.
3. **Không xử lý lỗi khi tạo vector** → một review hỏng làm dừng cả vòng lặp. Sửa: trả `null`, `continue`, ghi log.

## ✅ Nghỉ một chút — tự kiểm Chặng 2
1. Bảng `food_reviews` **thiếu gì** để tìm-theo-nghĩa được? Thêm bằng câu nào?
2. Khi review rỗng hoặc tạo vector lỗi thì hàm nên trả gì?
3. Viết câu tìm 5 review gần nghĩa nhất với một câu hỏi.

---

# Phần 3 — 🔴 Chặng 3: Hiểu sâu hơn một chút

> Chặng 2 dạy cách làm chạy được. Chặng này trả lời "vì sao", và cách làm cho nhanh + không sập khi dữ liệu lớn.

## 3.1. Model USE "ăn" cái gì?

Nhớ kỹ: USE nhận **cả câu**, và nó **để ý thứ tự từ + ngữ cảnh**. Đưa cho nó một câu tự nhiên thì nó hiểu tốt. Đưa cho nó một mớ từ đã bị cắt vụn thì nó **hiểu kém**. → **Đừng phá vỡ câu** trước khi đưa vào. Lệnh đúng là `.embed()`, nhận một mảng câu.

## 3.2. Làm từng cái thì chậm — "nướng cả khay bánh"

Video làm kiểu: biến-thành-vector rồi lưu **từng review một**, lặp đi lặp lại. Khi có triệu review thì cách này chậm. Hai mẹo:

- **Biến-thành-vector theo lô** (batch): thay vì đưa 1 câu, đưa **cả một mớ câu** cùng lúc cho model. Giống **nướng cả khay bánh thay vì nướng từng cái** — nhanh hơn nhiều.
- **Lưu song song có chừng mực:** thay vì lưu tuần tự từng cái, lưu nhiều cái cùng lúc — nhưng **đừng lưu ào ạt** kẻo làm ngộp Cassandra.

```javascript
// Biến cả mớ thành vector một lần
const t = await model.embed(reviews.map(r => r.review_text.trim()));
const vecs = t.arraySync(); t.dispose();
// rồi lưu song song có giới hạn
```

> 🧩 Cẩn thận: lô **quá to** → hết bộ nhớ (**OOM** — Out Of Memory, tức tràn RAM, chương trình chết). Vậy nên chọn lô vừa phải (vài chục cái), và nhớ `dispose()` (dọn bộ nhớ) mỗi vòng.

## 3.3. Chạy lại cho an toàn (retry)

Lỡ mạng trục trặc, bạn chạy lại đoạn nạp. Vì `review_id` là khóa, lưu lại cùng id = **ghi đè** (upsert) — nên chạy lại không sinh bản trùng, khá tiện.

**Nhưng nhớ quy tắc vàng đã học:** ghi đè cột vector nhiều lần sẽ làm Cassandra **chậm dần** (sinh ra "bia mộ" — tombstone — như bài trước). May thay, **review vốn không sửa** (viết xong là xong) → rất hợp với Cassandra. Cứ để review **cố định, chỉ thêm-không-sửa** (append-only).

## 3.4. ⚠️ Vài bẫy nhỏ

- **Review rỗng / chỉ có dấu câu** → sau khi cắt gọt còn chuỗi rỗng → vector vô nghĩa. Nên kiểm tra trước.
- **Review tiếng Việt (hay tiếng khác):** USE bản nhẹ chủ yếu giỏi **tiếng Anh**. Đưa tiếng Việt vào, nó vẫn chạy nhưng **hiểu kém mà không báo lỗi** → kết quả tệ âm thầm. Cần model **đa ngôn ngữ**.
- **Quên `dispose()` trong vòng lặp dài** → rò rỉ bộ nhớ, lâu dần sập.
- **Sửa review (ghi đè vector) nhiều** → chậm. Ưu tiên giữ review cố định.

## ✅ Nghỉ một chút — tự kiểm Chặng 3
1. Vì sao **đừng cắt vụn câu** trước khi đưa vào USE?
2. "Nướng cả khay bánh" nghĩa là gì trong ngữ cảnh này, và cẩn thận điều gì?
3. Vì sao **review** lại hợp tự nhiên với Cassandra? (Nhắc: chỉ thêm-không-sửa.)

---

# Phần 4 — 🟣 Chặng 4: Tư duy "sếp" (chỗ ăn điểm nhất)

> Ba chặng trước dạy "làm thế nào". Chặng này có **bài học lớn nhất của cả bài** — thứ phân biệt người mới với người giỏi.

## 4.1. ⭐ VÌ SAO "làm sạch chữ" lại HẠI với model như USE

Đây là điểm quan trọng nhất. Đọc thật chậm.

**Ngày xưa, máy đọc chữ kiểu "đếm từ".** Nó chỉ đếm mỗi từ xuất hiện bao nhiêu lần, **không quan tâm thứ tự** cũng không hiểu các từ vặt. Với kiểu cũ này, bỏ bớt "the, is, and" giúp bớt nhiễu → **có ích**. (Kiểu cũ này tên là bag-of-words / TF-IDF, bạn không cần nhớ tên.)

**Nhưng USE thì khác hẳn — nó "đọc hiểu" cả câu**, để ý thứ tự và ngữ cảnh. Với nó, mấy từ vặt lại **mang nghĩa sống còn:**

- Câu *"the food was **not** good"* (đồ ăn **không** ngon). Chữ **"not"** nằm trong danh sách stopwords ở nhiều thư viện. Bỏ nó đi → còn *"the food was good"* (đồ ăn ngon). **Ý nghĩa bị đảo ngược 180 độ!**
- Chữ **"but"** (nhưng) báo hiệu "khen rồi chê". Bỏ đi là mất luôn sắc thái.
- USE được "dạy" trên **câu tự nhiên**. Đưa cho nó một mớ từ cắt vụn = đưa thứ nó chưa từng thấy → nó hiểu lệch.

> **Cách nhớ đắt giá:** *"Bỏ stopwords cho model kiểu USE giống như **xé bớt chữ trong câu rồi bắt người ta đoán ý** — 'not good' biến thành 'good'."*

**Kết luận của sếp:** với các model hiện đại (USE và tương tự), **chỉ làm sạch tối thiểu** — cắt khoảng trắng thừa là đủ. **Đừng bỏ stopwords, đừng cắt gốc từ.** Video nói bước này "tùy chọn" — chính xác hơn là **thường nên bỏ hẳn**.

> **Vì sao đây là "bẫy nguy hiểm"?** Làm sai bước này **không làm chương trình sập**. Nó chỉ **lặng lẽ làm kết quả tệ đi**, chẳng ai thấy lỗi. Người giỏi phải **chặn cái sai này từ đầu**.

## 4.2. Nạp dữ liệu ở quy mô lớn (làm sao không sập)

- **Làm ngoài giờ, theo mẻ.** Đừng biến-thành-vector ngay lúc người dùng đang chờ. Gom lại chạy thành mẻ.
- **Chỉ xử lý cái mới.** Review cũ đã có vector rồi thì thôi. Vì review không sửa → gần như chỉ thêm mới.
- **Đừng dồn quá nhanh.** Nếu bạn tạo vector nhanh hơn Cassandra kịp nuốt → nghẽn. Giữ nhịp vừa phải.
- **Cái nào lỗi thì để riêng.** Review nào tạo vector hỏng → đẩy vào "hàng đợi lỗi" xử lý sau, đừng để nó chặn cả mẻ.

## 4.3. Chọn model cho đúng

- **USE** (512 số, miễn phí, chạy tại máy, giỏi tiếng Anh) — tốt để học và demo.
- Review **nhiều thứ tiếng** hoặc cần **chất lượng cao** → dùng model **đa ngôn ngữ** (multilingual), hoặc model trả phí xịn hơn.
- Dùng cách đo **cosine** cho lành (khỏi lo bước chuẩn hóa).

## 4.4. Nói cho người không rành kỹ thuật

*"Ta cho máy 'đọc hiểu' từng review và gắn cho nó một **dấu vân tay ý nghĩa**. Nhờ đó tìm được các review nói cùng một điều dù dùng từ khác nhau — giúp phát hiện xu hướng phàn nàn (giao trễ, đồ nguội) mà cách tìm-theo-chữ bỏ sót."*

Và nêu **chi phí ẩn:** bước "làm sạch chữ" rất dễ làm sai, mà sai thì **không báo lỗi, chỉ âm thầm kém đi**. Là người dẫn dắt, bạn phải chặn nó ngay từ khâu review code.

## 4.5. 📐 Trả lời câu hỏi thiết kế (như phỏng vấn)

> **Đề:** *"Làm hệ 'thấu hiểu review': nạp 100 triệu review, tìm review tương tự + phát hiện chủ đề phàn nàn, trên Cassandra."*

Trả lời 5 nhịp, đọc như văn nói:

1. **Hỏi lại cho rõ:** review có sửa được không? nhiều thứ tiếng không? cần tức thời hay chạy theo mẻ? có lọc theo nhà hàng/thời gian?
2. **Khâu nạp:** chạy theo mẻ ngoài giờ; **đưa chữ gần như nguyên bản (KHÔNG bỏ stopwords)**; gom lô ~64 cái; dọn bộ nhớ mỗi vòng; lưu song song có chừng mực; cái lỗi để riêng. Chỉ nạp review mới (review không sửa → hợp Cassandra).
3. **Chọn model:** nhiều thứ tiếng → model đa ngôn ngữ; cột vector + mục lục SAI (cosine).
4. **Tìm kiếm:** `ORDER BY review_vector ANN OF [câu hỏi] LIMIT k`. Còn "phát hiện chủ đề phàn nàn" = biến các câu mẫu ("giao trễ", "đồ nguội") thành vector rồi gom các review gần chúng.
5. **Nói rõ đánh đổi:** *"Tôi cố ý KHÔNG bỏ stopwords, vì với model hiểu-cả-câu thì 'not'/'but' đổi nghĩa; và tôi giữ review cố định để né chuyện chậm của Cassandra."*

> Điểm ăn tiền: biết **"làm sạch chữ hại model hiểu-câu"**, giữ review **cố định (append-only)** cho hợp Cassandra, và viết **đúng cú pháp `ANN OF`**.

## ✅ Nghỉ một chút — tự kiểm Chặng 4
1. Vì sao bỏ stopwords **hại** với USE nhưng **có ích** với cách "đếm từ" ngày xưa? Cho ví dụ với chữ "not".
2. Vì sao đây là bẫy **nguy hiểm** hơn một lỗi thường?
3. Ở quy mô lớn, kể 3 việc cần làm để khâu nạp không sập.

---

# Phần 5 — 🎯 Ôn nhanh trước khi phỏng vấn

## 5.1. Mười điều nếu chỉ nhớ được mười điều

1. Dây chuyền: kết nối → tạo bảng (**+ mục lục SAI**) → tạo vector → lưu → (tìm bằng `ANN OF`).
2. **Bỏ stopwords HẠI model hiểu-câu (USE):** "not"/"but" đổi nghĩa. → Đưa chữ gần như nguyên bản.
3. Lệnh đúng là **`.embed()`**, nhận **cả câu** (không phải mảng từ, không phải `.encode()`).
4. Video **quên mục lục SAI** — không có nó thì `ANN OF` báo lỗi.
5. Ở quy mô lớn: **tạo vector theo lô + lưu song song có chừng mực**, đừng làm từng cái.
6. Review lỗi / vector rỗng: **bỏ qua + ghi log**, đừng để chết cả mẻ.
7. Review nên **cố định (append-only)** → né chuyện chậm của Cassandra.
8. **Dọn bộ nhớ (`dispose`) mỗi vòng**, kẻo rò rỉ rồi sập.
9. USE giỏi tiếng Anh; nhiều thứ tiếng → dùng model đa ngôn ngữ.
10. Cú pháp đúng: `ORDER BY cột ANN OF [vector] LIMIT k` (+ `similarity_cosine` để lấy điểm).

## 5.2. Code cần thuộc lòng

```javascript
// Tạo vector ĐÚNG (gần như nguyên bản, .embed, dọn bộ nhớ)
const t = await model.embed([text.trim()]);
const vec = t.arraySync()[0]; t.dispose();

// Lưu (prepared)
await client.execute(
  "INSERT INTO food_reviews (review_id, review_text, review_vector) VALUES (?,?,?)",
  [id, text, vec], { prepare: true });

// Tìm kiếm
await client.execute(
  `SELECT review_text, similarity_cosine(review_vector, ?) AS score
   FROM food_reviews ORDER BY review_vector ANN OF ? LIMIT ?`,
  [qVec, qVec, 5], { prepare: true });
```

## 5.3. Ba câu ví von để nhớ

- **Bỏ stopwords cho model hiểu-câu = xé bớt chữ trong câu rồi bắt đoán ý — "not good" thành "good".**
- **Khâu nạp = dây chuyền: đọc review → dán vân tay ý nghĩa → xếp vào kho.**
- **Tạo vector theo lô = nướng cả khay bánh, không nướng từng cái.**

## 5.4. Câu hỏi phỏng vấn + trả lời ngắn

1. **"Có nên bỏ stopwords trước khi embed bằng USE không?"** *(bẫy kinh điển)*
   → **Không.** USE hiểu cả câu; bỏ "not"/"but" đổi nghĩa và làm lệch. Chỉ làm sạch tối thiểu. Bỏ stopwords chỉ hợp cách "đếm từ" ngày xưa.

2. **"Lệnh nào của USE tạo vector?"**
   → `model.embed([câu])` → ra bảng số [n, 512]. Nhận **cả câu**, không phải mảng từ. (Không phải `.encode()`.)

3. **"Tạo bảng xong, `ANN OF` báo lỗi, vì sao?"**
   → Thiếu **mục lục SAI** trên cột vector. `CREATE INDEX ... USING 'sai'`.

4. **"Làm từng review trong vòng lặp có vấn đề gì khi dữ liệu lớn?"** *(câu phân biệt trình độ)*
   → Bỏ phí việc gom lô + tốn nhiều lượt đi-về + dễ rò bộ nhớ. → Gom lô, lưu song song có giới hạn, dọn bộ nhớ.

5. **"Review tạo vector lỗi thì xử lý sao?"**
   → Trả null, bỏ qua + ghi log, thử lại sau; đừng để một cái hỏng chặn cả mẻ.

6. **"Vì sao review nên cố định trong Cassandra?"**
   → Ghi đè cột vector → sinh "bia mộ" → tìm chậm. Review vốn không sửa → hợp tự nhiên.

7. **"USE ổn cho review tiếng Việt không?"**
   → Không hẳn — USE nhẹ chủ yếu tiếng Anh, tiếng Việt hiểu kém âm thầm. Dùng model đa ngôn ngữ.

## 5.5. Vài câu "một dòng" nói ra là ghi điểm

- *"Bỏ stopwords cho model hiểu-câu là tự tay biến 'not good' thành 'good' — đừng làm."*
- *"USE ăn cả câu, không ăn mảnh từ; và lệnh là `.embed()`, không phải `.encode()`."*
- *"Tạo bảng chưa đủ — thiếu mục lục SAI thì `ANN OF` chỉ là câu lệnh lỗi."*
- *"Review là dữ liệu cố định trời cho — tận dụng để né chuyện chậm của Cassandra."*
- *"Ở quy mô lớn: tạo vector theo lô, lưu có kiểm soát; làm từng cái là công thức cho tràn bộ nhớ và nghẽn."*
- *"Làm sạch chữ sai không gây sập — nó chỉ lặng lẽ làm kết quả tệ đi, nên phải chặn từ đầu."*

---

### 📌 Ghi nhớ nhanh (giữa 2026)
- **Sửa lại video gốc:** lệnh là **`.embed()`** (không `.encode()`); **làm sạch chữ nặng tay (bỏ stopwords/dấu câu) thường HẠI** với USE — nên đưa chữ gần như nguyên bản; bảng cần **mục lục SAI** mới `ANN OF` được.
- USE: 512 số, nhận cả câu, chủ yếu tiếng Anh. Nhiều thứ tiếng → model đa ngôn ngữ.
- Cassandra: `ORDER BY cột ANN OF [vector] LIMIT k` + `similarity_cosine`; cột vector nên cố định (append-only) để né "bia mộ".
- Quy mô lớn: gom lô + lưu song song có kiểm soát + dọn bộ nhớ + để riêng cái lỗi.
- Muốn chắc, xem tài liệu chính thức (tfjs-models USE, cassandra.apache.org/doc, docs.datastax.com).
