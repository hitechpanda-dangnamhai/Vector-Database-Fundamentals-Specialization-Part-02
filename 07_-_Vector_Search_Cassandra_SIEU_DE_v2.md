# Vector Search trong Cassandra — BẢN SIÊU DỄ (v2)
### Đọc chậm, mỗi lần một ý nhỏ. Không cần biết trước gì cả.

> **Đọc thế nào cho đỡ mệt:** Đọc từ trên xuống, đừng nhảy. Mỗi phần chỉ dạy **một ý**. Gặp từ tiếng Anh, tôi luôn dịch và ví von ngay tại chỗ. Nếu thấy nặng, cứ dừng ở cuối mỗi phần "✅" rồi nghỉ.
>
> **Bài này rốt cuộc dạy gì?** Dạy cách làm một tính năng: *"khách xem một đôi giày → tự động gợi ý vài đôi na ná."* Và làm nó **ngay bên trong Cassandra**, không cần thêm phần mềm nào khác.

> ## ⚠️ HAI CHỖ VIDEO GỐC NÓI SAI — nhớ trước, kẻo học nhầm
> Hai câu này hay bị hỏi bẫy lúc phỏng vấn, nên khắc vào đầu ngay:
>
> **Sai 1 — Tên cái "mục lục" là SAI, không phải "SAS".**
> Cái giúp Cassandra tìm nhanh tên là **SAI**. Video đọc nhầm thành "SAS". Nhớ: **S-A-I**.
>
> **Sai 2 — Tìm giống nhau KHÔNG dùng dấu `=` hay `>=`.**
> Video bảo dùng `=` (bằng) hoặc `>=` (lớn hơn hoặc bằng) — **sai**. Câu lệnh đúng luôn có ba chữ **`ANN OF`** và một chữ **`LIMIT`**. Ví dụ: *"cho tôi 5 thứ gần giống cái này nhất."* Chi tiết ở phần sau.

---

# Phần 0 — 🗺️ Đường đi của cả bài

Bốn chặng, đi lần lượt:

- 🟢 **Chặng 1 (Dễ nhất):** Hiểu bài toán, và hiểu **"vector" là gì** bằng ví dụ đời thường.
- 🟡 **Chặng 2 (Bắt tay làm):** Làm đủ **4 bước**, gõ câu lệnh cho **đúng**, và chạy thử.
- 🔴 **Chặng 3 (Hiểu sâu hơn):** Vì sao nó nhanh, và **một quy tắc vàng**: đừng sửa/xóa vector.
- 🟣 **Chặng 4 (Tư duy sếp):** Khi nào nên dùng Cassandra, khi nào dùng cái khác, trả lời phỏng vấn.

---

# Phần 1 — 🟢 Chặng 1: Hiểu bài toán và "vector"

## 1.1. Câu chuyện mở đầu

Bạn bán giày online. Một khách đang xem **đôi sneaker trắng**. Bạn muốn màn hình hiện thêm: *"Bạn có thể thích mấy đôi này"* — và mấy đôi đó phải **na ná** đôi khách đang xem.

Cách cũ là **tìm theo chữ**: hệ thống dò xem sản phẩm nào có chữ "sneaker" và "trắng". Nhưng cách này **ngốc**: một đôi ghi là "giày thể thao màu kem" thì **rất giống** về kiểu dáng, nhưng vì **không trùng chữ** nên bị bỏ qua.

Vấn đề: **máy cần hiểu "giống nhau", chứ không phải "trùng chữ".**

Đó là việc **vector search** (tìm-kiếm-theo-vector) làm được. Giờ ta hiểu "vector" là gì đã.

## 1.2. "Vector" là gì? — giải thích bằng bản đồ

Hãy tưởng tượng một **tấm bản đồ**. Trên bản đồ, mỗi thành phố có một vị trí. Hai thành phố **gần nhau** thì ở cạnh nhau; **xa nhau** thì cách xa.

Bây giờ làm điều tương tự với **sản phẩm**: ta đặt mỗi đôi giày lên một "tấm bản đồ ý nghĩa". Hai đôi **giống nhau** → đặt **gần nhau**. Khác nhau → đặt **xa nhau**.

- Sneaker trắng và sneaker hồng → **rất gần** (đều là sneaker).
- Bốt da đen → **xa hẳn** (kiểu khác hẳn).

Vị trí của mỗi sản phẩm trên bản đồ đó, viết bằng số, chính là **vector** (một dãy số chỉ vị trí). Người ta còn gọi nó là **embedding** (đọc là "em-bét-đinh", nghĩa: "đặt sản phẩm vào bản đồ").

> **Cách nhớ:** vector / embedding = **"tọa độ ý nghĩa"** của một sản phẩm. Giống nhau thì tọa độ gần nhau.

Vậy tìm "sản phẩm na ná" trở thành: **tìm các điểm gần nhất trên bản đồ.** Việc này máy làm cực nhanh, vì nó chỉ là đo khoảng cách.

## 1.3. Ai vẽ ra tọa độ đó?

Bạn không tự nghĩ ra dãy số. Có một **model** làm hộ.

> **Model** (mô hình) = một chương trình AI đã được "dạy" sẵn. Đưa cho nó mô tả *"đôi sneaker trắng bằng da"* → nó trả về một dãy số (tọa độ). Coi nó như **một cái máy dịch**: dịch từ "chữ mô tả" sang "tọa độ trên bản đồ".

Dãy số đó dài bao nhiêu là do model quyết định. Số lượng con số gọi là **số chiều** (tiếng Anh: **dimension**). Ví dụ có model cho 512 số, có model cho 1536 số. Trong bài này, để dễ nhìn, ta **giả vờ chỉ có 3 số**:

- Sneaker trắng → `[0.9, 0.1, 0.8]`
- Sneaker hồng → `[0.8, 0.1, 0.7]`  ← nhìn là thấy gần sneaker trắng
- Bốt da đen → `[0.1, 0.9, 0.2]`  ← khác hẳn

## 1.4. Hai từ nữa cần làm quen (chỉ cần gật đầu)

> - **ANN** — viết tắt của *Approximate Nearest Neighbor*, nghĩa là **"hàng xóm gần nhất, tính gần đúng"**. Đây là cách máy tìm "mấy điểm gần nhất" **rất nhanh**, chấp nhận sai lệch tí xíu để đổi lấy tốc độ. Cassandra dùng cách này.
> - **SAI** — cái "mục lục" giúp tìm nhanh (giống mục lục cuối sách để khỏi lật từng trang). (Nhắc lại: **KHÔNG** phải "SAS".)

> **Một điểm dễ nhớ mà hay hỏi:** Có hai kiểu tìm hàng xóm. Kiểu **chính xác 100%** thì chậm. Kiểu **gần đúng nhưng nhanh** chính là **ANN**. **Cassandra chỉ có kiểu ANN (nhanh).** Nó **không** có kiểu chính xác 100% cho vector.

## 1.5. Bốn bước — cả bài chỉ có bấy nhiêu

```
Bước 1: Làm cái bảng, có một cột để chứa vector.
Bước 2: Làm "mục lục" (SAI) cho cột vector đó.
Bước 3: Đổ dữ liệu vào (dùng model biến mô tả thành vector, rồi lưu).
Bước 4: Hỏi: "cho tôi vài thứ gần giống cái này nhất".
```

Bốn bước này lặp lại suốt bài. Cứ nhớ khung này.

## 1.6. Nhìn thử câu lệnh (chưa cần hiểu hết)

Cassandra nghe lệnh bằng **CQL** — một ngôn ngữ gõ lệnh, trông giống tiếng Anh. Đọc lướt cho quen mặt thôi:

```sql
-- Bước 1: làm bảng, cột "embedding" chứa vector 3 số
CREATE TABLE product_embeddings (
  product_id int PRIMARY KEY,     -- mã số riêng của mỗi sản phẩm
  name       text,                -- tên
  embedding  VECTOR<FLOAT, 3>     -- cột chứa vector (3 số cho dễ; thật thì 512...)
);

-- Bước 2: làm "mục lục" SAI cho cột vector
CREATE INDEX product_embedding_index
  ON product_embeddings(embedding) USING 'sai';

-- Bước 3: đổ 3 sản phẩm vào
INSERT INTO product_embeddings (product_id, name, embedding)
VALUES (1, 'White Sneaker', [0.9, 0.1, 0.8]);
INSERT INTO product_embeddings (product_id, name, embedding)
VALUES (2, 'Pink Sneaker',  [0.8, 0.1, 0.7]);
INSERT INTO product_embeddings (product_id, name, embedding)
VALUES (3, 'Black Boot',    [0.1, 0.9, 0.2]);

-- Bước 4: "cho tôi 2 thứ gần giống [0.88, 0.12, 0.79] nhất"
SELECT name FROM product_embeddings
ORDER BY embedding ANN OF [0.88, 0.12, 0.79]
LIMIT 2;
```

Để ý câu cuối: nó có **`ANN OF`** (cho tôi thứ gần giống) và **`LIMIT 2`** (lấy 2 cái). **Không có** dấu `=` hay `>=` nào cả. Ghi nhớ hình dáng câu này.

> **`VECTOR<FLOAT, 3>` là gì?** Là kiểu cột "chứa một dãy 3 số thực". **FLOAT** = số có phần lẻ (như 0.9). Số 3 = có 3 số. Thật thì thay 3 bằng 512 hoặc 1536.

## ✅ Nghỉ một chút — tự kiểm Chặng 1
1. Bằng lời của bạn: **vector / embedding** là gì? (Gợi ý: "tọa độ ý nghĩa" trên một bản đồ.)
2. "Tìm sản phẩm na ná" thực chất là tìm gì trên bản đồ đó?
3. Kể **4 bước**. Và câu lệnh tìm kiếm có hai chữ khóa nào? (Không phải `=`/`>=`.)

---

# Phần 2 — 🟡 Chặng 2: Bắt tay làm 4 bước

> Chặng 1 cho bạn bức tranh. Giờ làm từng bước cho chắc tay, và tránh mấy lỗi hay gặp.

## Bước 1 — Làm bảng chứa vector

Điều hay: cột vector nằm **chung bảng** với thông tin thường (tên, giá, loại). Nghĩa là **không cần** một kho riêng cho vector.

```sql
CREATE TABLE product_embeddings (
  product_id int PRIMARY KEY,
  name       text,
  category   text,
  price      decimal,
  embedding  VECTOR<FLOAT, 512>     -- 512 số, vì model ta dùng cho 512 số
);
```

> Chọn số chiều (số 512) **đúng bằng số của model**. Model cho 512 số thì cột phải là 512. Sai số là lỗi ngay.
> 🧩 Đã có bảng cũ, muốn thêm cột vector? Một dòng: `ALTER TABLE ... ADD embedding VECTOR<FLOAT, 512>;`

## Bước 2 — Làm "mục lục" SAI

```sql
-- Cách của Apache Cassandra:
CREATE INDEX product_embedding_index
  ON product_embeddings(embedding) USING 'sai';
```

Hai điều cần nhớ:
- **SAI** (mục lục này) tự cập nhật khi dữ liệu thay đổi — bạn không phải làm lại bằng tay.
- Lúc tạo mục lục, bạn chọn **cách đo độ giống**. Cách phổ biến nhất tên là **cosine** (đọc "cô-sin"). Chọn rồi mà muốn đổi thì phải **xóa mục lục đi làm lại** — nên chọn cho đúng từ đầu.

> **"Cách đo độ giống" là gì?** Là công thức tính "hai điểm gần nhau cỡ nào". Có mấy công thức: `cosine`, `dot_product`, `euclidean`. Người ta hay dùng **cosine** vì nó dễ và an toàn (nói kỹ ở phần 2.5).

## Bước 3 — Đổ dữ liệu vào (bằng Node.js)

Việc này gồm hai phần nhỏ: (a) nhờ model biến mô tả thành vector, (b) lưu vector vào Cassandra.

```javascript
// Cài đồ nghề trước (chạy 1 lần trong terminal):
// npm install cassandra-driver @tensorflow/tfjs-node @tensorflow-models/universal-sentence-encoder

const cassandra = require("cassandra-driver");                              // đồ nghề nối tới Cassandra
const use = require("@tensorflow-models/universal-sentence-encoder");       // model biến chữ -> vector
require("@tensorflow/tfjs-node");

// Kết nối tới Cassandra
const client = new cassandra.Client({
  contactPoints: ["127.0.0.1"],       // địa chỉ máy Cassandra
  localDataCenter: "datacenter1",
  keyspace: "vector_search",
});

// Ba sản phẩm mẫu, mỗi cái có một câu mô tả
const products = [
  { id: 1, name: "White Sneaker", desc: "classic white leather sneakers" },
  { id: 2, name: "Pink Sneaker",  desc: "pink casual running sneakers" },
  { id: 3, name: "Black Boot",    desc: "heavy black leather winter boots" },
];

async function loadData() {
  const model = await use.load();               // (a) tải model về
  const descs = products.map(p => p.desc);      //     lấy ra 3 câu mô tả
  const t = await model.embed(descs);           //     model biến 3 câu -> 3 vector
  const vectors = t.arraySync();                //     đổi sang dạng mảng số thường
  t.dispose();                                  //     dọn bộ nhớ tạm

  // (b) lưu từng sản phẩm kèm vector vào Cassandra
  const q = "INSERT INTO product_embeddings (product_id, name, embedding) VALUES (?, ?, ?)";
  for (let i = 0; i < products.length; i++) {
    await client.execute(q, [products[i].id, products[i].name, vectors[i]], { prepare: true });
  }
  console.log("Xong, đã lưu vector.");
}
```

> Dấu **`?`** là "ô trống điền sau" — an toàn hơn ghép chuỗi tay. Đừng lo mấy dòng `dispose`, `prepare` — đó là dọn dẹp và tối ưu, không phải trọng tâm.

## Bước 4 — Hỏi "cho tôi thứ gần giống nhất" (câu lệnh ĐÚNG)

```javascript
async function search(cauTimKiem, k = 3) {
  const model = await use.load();
  const t = await model.embed([cauTimKiem]);    // biến câu tìm kiếm thành 1 vector
  const qVec = t.arraySync()[0];
  t.dispose();

  // Câu lệnh ĐÚNG: có ANN OF và LIMIT. similarity_cosine để lấy ĐIỂM giống mà khoe ra.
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
```

Nếu gõ thẳng CQL (không qua Node.js), nó gọn thế này:
```sql
SELECT name, similarity_cosine(embedding, [/*vector câu hỏi*/]) AS score
FROM product_embeddings
ORDER BY embedding ANN OF [/*vector câu hỏi*/]
LIMIT 3;
```

> **Đọc câu lệnh như tiếng Việt:** *"Lấy tên (và điểm giống), từ bảng sản phẩm, **sắp theo mức gần giống** [vector này], **lấy 3 cái** đầu."* — Đó chính là `ORDER BY ... ANN OF ... LIMIT 3`.

## 2.5. Điểm giống, và một cái bẫy im lặng

- `similarity_cosine` cho ra **điểm từ 0 đến 1**. Càng gần **1** = càng giống.
- Cách đúng: dùng `ANN OF ... LIMIT` để lấy vài cái gần nhất, rồi (nếu muốn) xem điểm bằng `similarity_cosine`. **Không** dùng `>=` để lọc như video nói.

> 🧩 **Cái bẫy im lặng:** Có một bước gọi là **normalize** (chuẩn hóa — kéo mọi vector về "cùng độ dài" trước khi so). Với **cosine**, bạn **khỏi lo**, nó tự làm. Nhưng nếu bạn dùng công thức **dot_product** mà **quên** normalize, nó **không báo lỗi** — nó cứ trả về kết quả **sai bét mà im re**. Rất khó phát hiện. → Người mới nên dùng **cosine** cho lành.

## 2.6. ⚠️ Ba lỗi hay gặp nhất

1. **Gõ `=` hoặc `>=` cho vector** (theo video sai) → lỗi. Luôn dùng `ORDER BY cột ANN OF [vec] LIMIT k`.
2. **Quên `LIMIT`** → lỗi. Câu ANN **bắt buộc** có `LIMIT` (vì nó trả "vài cái gần nhất", phải nói vài là mấy).
3. **Sai số chiều** → lỗi. Cột khai 512 số thì vector đổ vào cũng phải 512 số. Dùng cùng một model để khỏi lệch.

## ✅ Nghỉ một chút — tự kiểm Chặng 2
1. Viết câu CQL tìm 5 sản phẩm gần giống nhất, kèm điểm.
2. Vì sao người mới nên chọn **cosine**? (Nhắc: cái bẫy quên normalize.)
3. Chọn "cách đo độ giống" ở **bước nào**? Đổi nó có dễ không?

---

# Phần 3 — 🔴 Chặng 3: Hiểu sâu hơn một chút

> Chặng 2 dạy cách làm. Chặng này trả lời "vì sao", và cho bạn **một quy tắc vàng** dễ quên mà rất quan trọng.

## 3.1. Vì sao tìm được nhanh?

Nhớ "mục lục" **SAI** chứ? Thay vì lật từng sản phẩm để so (chậm khủng khiếp khi có triệu món), SAI giúp Cassandra **nhảy thẳng tới vùng gần đúng** trên bản đồ rồi chỉ so vài ứng viên. Bên trong nó dùng một cách xếp dữ liệu thông minh (tên là **HNSW** hoặc **JVector** — bạn chỉ cần biết đây là "mẹo tổ chức để tìm hàng xóm nhanh", không cần thuộc).

## 3.2. Một điểm hơi ngược đời

Bình thường Cassandra thích bạn hỏi **đúng địa chỉ** (nó biết món ở máy nào để đi thẳng). Nhưng tìm-theo-độ-giống thì **phải hỏi khắp các máy** rồi gom lại — vì "món giống nhất" có thể nằm ở bất kỳ đâu. Việc "hỏi khắp rồi gom" gọi là **fan-out** (tỏa ra rồi thu về). Nó **tốn hơn** một chút.

Mẹo cho nhanh: nếu bạn **thu hẹp phạm vi** được thì nên làm. Ví dụ: *"chỉ tìm trong danh mục giày thể thao"* → máy khỏi phải lục cả kho → nhanh hơn.

## 3.3. ⭐ QUY TẮC VÀNG: đừng sửa, đừng xóa vector

Đây là điều **quan trọng nhất** của chặng này, và là chỗ khác biệt lớn nhất so với các database khác.

**Câu chuyện để hiểu:** Cassandra ghi dữ liệu giống **đổ bê tông** — đổ xong thì **cứng lại, không sửa được nữa**. Muốn "sửa"? Nó **đổ một khối mới** đè lên. Muốn "xóa"? Nó **dán một tờ giấy "đã bỏ"** lên khối cũ (tờ giấy này tên là **tombstone** — "bia mộ").

Vấn đề: nếu bạn **sửa/xóa vector liên tục**, thì chồng chất **bao nhiêu là khối cũ + giấy "đã bỏ"**. Mỗi lần tìm kiếm, máy phải lội qua đống lộn xộn đó → **chậm dần**. Và mục lục vector phải **dựng đi dựng lại** → càng tốn.

> **Quy tắc vàng, nói kiểu dân dã:** *"Vector như bê tông đã đổ — đừng đục lại."* Cần đổi sản phẩm? **Ghi một bản mới** (thêm vào), đừng sửa đè cái cũ. Cách làm "chỉ thêm, không sửa" này tên là **append-only** (chỉ-nối-thêm).

## 3.4. Nhanh cỡ nào (nói đơn giản)

- **Lưu một vector:** rất nhanh (chỉ thêm vào).
- **Tìm kiếm:** nhanh nhờ mục lục, nhưng cộng thêm chút chi phí "hỏi khắp máy" (fan-out).
- **Tìm chính xác 100%:** **không có.** Cassandra chỉ có kiểu gần đúng (ANN).
- **Tìm "khác nhất"** (ngược lại của giống): **cũng không có.**

## 3.5. ⚠️ Vài bẫy nhỏ

- **Vector toàn số 0** → công thức cosine bị chia cho 0, ra kết quả vô nghĩa. Đừng lưu vector toàn 0.
- **Trộn công thức:** làm mục lục bằng `cosine` nhưng lúc xem điểm lại dùng `euclidean` → thứ tự một đằng, điểm một nẻo, rối. Dùng **một** công thức nhất quán.
- **Sửa/xóa vector nhiều** → chậm (đã nói ở quy tắc vàng).
- **Quên `LIMIT`** → lỗi.

## ✅ Nghỉ một chút — tự kiểm Chặng 3
1. Vì sao SAI giúp tìm nhanh (thay vì lật từng món)?
2. **fan-out** nghĩa là gì, và làm sao cho nhanh hơn?
3. Giải thích **quy tắc vàng "đừng sửa/xóa vector"** bằng ví dụ bê tông.

---

# Phần 4 — 🟣 Chặng 4: Tư duy "sếp" (chọn cái gì, vì sao)

> Ba chặng trước dạy "làm thế nào". Chặng này dạy "chọn thế nào" — thứ phân biệt người biết làm với người ra quyết định được.

## 4.1. Điểm mạnh lớn nhất của Cassandra

Làm vector search **ngay trong Cassandra** thì bạn được thừa hưởng hai thứ Cassandra vốn giỏi:
- **Luôn bật, khó sập** (vì Cassandra không có "một máy chủ chính" để mà chết cả hệ).
- **Cứ thêm máy là thêm sức**, một cách đều đặn — chịu được lượng dữ liệu khổng lồ.

Và bạn **không phải** bê dữ liệu sang một phần mềm vector riêng rồi lo đồng bộ hai nơi. Tất cả một chỗ.

**Điểm phải để ý:** vì tìm kiếm phải "hỏi khắp máy" (fan-out), tốc độ bị **cái máy chậm nhất** kéo xuống. Hiện tượng "một anh chậm làm cả nhóm chờ" này tên là **tail latency** (độ trễ ở phần đuôi — nhóm chậm nhất). Nên thu hẹp phạm vi khi có thể.

## 4.2. Cassandra hay MongoDB cho vector? (bảng so cho dễ chọn)

| Câu hỏi | MongoDB | Cassandra |
|---|---|---|
| Có tìm chính xác 100% không? | **Có** (và cả gần đúng) | **Không** (chỉ gần đúng ANN) |
| Sửa/cập nhật vector? | **Thoải mái** | **Kỵ** — nên chỉ thêm (append-only) |
| Lọc kèm điều kiện phức tạp? | **Mạnh** | Có, nhưng hạn chế hơn |
| Chịu tải ghi khổng lồ, đa vùng? | Khá | **Rất mạnh** |
| Hợp khi | Cần linh hoạt, lọc nhiều, đổi vector liên tục | Ghi cực nhiều, luôn bật, nhiều vùng, cực lớn |

**Chốt gọn:** 
- Cần **ghi cực nhiều + luôn bật + nhiều vùng** → chọn **Cassandra**.
- Cần **linh hoạt + lọc phong phú + đổi vector liên tục** → chọn **MongoDB**.

## 4.3. Trả lời câu hỏi thiết kế (như phỏng vấn)

> **Đề:** *"Làm gợi ý 'sản phẩm tương tự' cho sàn bán hàng toàn cầu: 500 triệu sản phẩm, cập nhật kho liên tục, luôn bật ở nhiều nước, gợi ý tức thời."*

Trả lời có 5 nhịp — cứ đọc như văn nói:

1. **Hỏi lại cho rõ:** vector có đổi nhiều không? cần nhiều nước cùng ghi không? cần lọc theo loại/khu vực không?
2. **Vì sao Cassandra:** vì "luôn bật + ghi cực nhiều + siêu lớn" đúng sở trường của nó; lại làm vector ngay trong hệ.
3. **Thiết kế bảng:** một bảng có cột vector + mục lục SAI (cosine). **Quan trọng:** thiết kế theo kiểu **chỉ-thêm-không-sửa** (append-only) để né chuyện chậm.
4. **Câu tìm kiếm:** `ORDER BY embedding ANN OF [vector] LIMIT k`, kèm lọc theo "loại sản phẩm" nếu có để nhanh hơn.
5. **Nói rõ đánh đổi:** *"Tôi chọn Cassandra vì luô-bật và ghi-nhiều là sống còn; đổi lại tôi chấp nhận chỉ có tìm gần đúng, và thiết kế vector chỉ-thêm-không-sửa."*

> Người phỏng vấn thích nghe bạn **nêu cái được và cái mất**, chứ không phải "vì Cassandra ngầu".

## ✅ Nghỉ một chút — tự kiểm Chặng 4
1. Làm vector trong Cassandra được thừa hưởng hai điểm mạnh nào? Điểm yếu cần để ý là gì?
2. Khi nào chọn Cassandra, khi nào chọn MongoDB? (mỗi bên một lý do)
3. Vì sao trong đề trên ta cố ý thiết kế **chỉ-thêm-không-sửa**?

---

# Phần 5 — 🎯 Ôn nhanh trước khi phỏng vấn

## 5.1. Mười điều nếu chỉ nhớ được mười điều

1. **4 bước:** làm bảng có cột vector → làm mục lục **SAI** → đổ dữ liệu → hỏi bằng **`ANN OF`**.
2. Câu tìm kiếm **đúng**: `ORDER BY cột ANN OF [vector] LIMIT k`. **Không bao giờ** `=` hay `>=`.
3. Mục lục tên là **SAI** (không phải "SAS").
4. Cassandra **chỉ tìm gần đúng (ANN)**, không có tìm chính xác 100%, không có "khác nhất".
5. Điểm giống lấy bằng `similarity_cosine` (0 đến 1). Người mới nên dùng **cosine**.
6. **Số chiều** phải khớp model. **`LIMIT` bắt buộc.**
7. **Quy tắc vàng:** vector **chỉ-thêm-không-sửa** (append-only). Sửa/xóa nhiều = chậm.
8. Tìm kiếm phải **hỏi khắp máy** (fan-out) → coi chừng máy chậm kéo tail latency.
9. Chọn "cách đo giống" lúc **tạo mục lục**; đổi thì xóa làm lại.
10. Sở trường: **ghi cực nhiều, luôn bật, nhiều vùng, siêu lớn** — vector nằm ngay trong hệ.

## 5.2. Câu lệnh phải thuộc lòng

```sql
-- Bảng + mục lục
CREATE TABLE ks.items (id int PRIMARY KEY, name text, embedding VECTOR<FLOAT,512>);
CREATE INDEX v_idx ON ks.items(embedding) USING 'sai';

-- Đổ dữ liệu
INSERT INTO ks.items (id, name, embedding) VALUES (1, 'X', [/*512 số*/]);

-- Tìm kiếm (đúng) + điểm
SELECT name, similarity_cosine(embedding, [/*vector câu hỏi*/]) AS score
FROM ks.items
ORDER BY embedding ANN OF [/*vector câu hỏi*/]
LIMIT 5;
```

## 5.3. Ba câu ví von để nhớ

- **Vector = tọa độ ý nghĩa trên một tấm bản đồ; giống nhau thì gần nhau.**
- **`ANN OF` = "cho tôi vài thứ gần cái này nhất" — không phải "bằng" hay "vượt ngưỡng".**
- **Vector như bê tông đã đổ: đừng đục lại (chỉ-thêm-không-sửa), đục nhiều là nứt.**

## 5.4. Câu hỏi phỏng vấn + trả lời ngắn

1. **"Cú pháp tìm vector của Cassandra?"** *(bẫy)*
   → `ORDER BY cột ANN OF [vector] LIMIT k`. Điểm giống qua `similarity_cosine`. **Không** `=`/`>=`.

2. **"Mục lục cho vector tên gì?"**
   → **SAI** (Storage-Attached Index), tạo bằng `USING 'sai'`. Không phải "SAS".

3. **"Cassandra có tìm chính xác 100% cho vector không?"** *(bẫy)*
   → Không. Chỉ **ANN** (gần đúng). `LIMIT` bắt buộc.

4. **"Vì sao vector nên chỉ-thêm-không-sửa?"** *(câu ăn điểm)*
   → Vì cách ghi kiểu "bê tông": sửa/xóa đẻ ra "bia mộ" (tombstone) + phải dựng lại mục lục → tìm chậm dần.

5. **"cosine khác dot_product chỗ nào?"**
   → cosine tự chuẩn hóa (an toàn, 0..1). dot_product **quên chuẩn hóa là trả rác mà không báo lỗi**. Người mới dùng cosine.

6. **"Cassandra hay MongoDB cho vector?"**
   → Cassandra: ghi-nhiều/luôn-bật/nhiều-vùng, nhưng chỉ ANN và kỵ sửa. MongoDB: linh hoạt, lọc mạnh, đổi vector thoải mái, có tìm chính xác. Chọn theo nhu cầu.

## 5.5. Vài câu "một dòng" nói ra là ghi điểm

- *"Cassandra tìm vector bằng `ANN OF ... LIMIT`, không bao giờ bằng `=` hay `>=`."*
- *"Mục lục vector của Cassandra là **SAI**, không phải 'SAS'."*
- *"Cassandra chỉ có tìm gần đúng — nhanh, không chính xác tuyệt đối."*
- *"Vector như bê tông đã đổ: chỉ-thêm-không-sửa, đục nhiều là nứt hiệu năng."*
- *"cosine tha cho tội quên chuẩn hóa; dot_product thì không, mà còn im lặng trả rác."*

---

### 📌 Ghi nhớ nhanh (giữa 2026)
- **Sửa lại video gốc:** mục lục là **SAI** (không phải "SAS"); tìm kiếm dùng **`ORDER BY cột ANN OF [vector] LIMIT k`** (không phải `=`/`>=`).
- Cassandra 5.0: cột `VECTOR<FLOAT, N>`, mục lục SAI, tìm gần đúng (ANN). Ba cách đo: **cosine** (dễ, khỏi chuẩn hóa) / dot_product (phải chuẩn hóa) / euclidean. **Chỉ** ANN, **không** chính xác 100%. Vector nên **chỉ-thêm-không-sửa**.
- Muốn chắc, xem tài liệu chính thức: cassandra.apache.org/doc và docs.datastax.com.
