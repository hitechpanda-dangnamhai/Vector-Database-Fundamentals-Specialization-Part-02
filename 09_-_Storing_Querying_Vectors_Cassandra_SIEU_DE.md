# Lưu & Tìm Vector trong Cassandra + Ba Cách Đo "Giống Nhau" — BẢN SIÊU DỄ
### Đọc chậm, mỗi lần một ý. Không cần biết trước gì cả.

> **Đọc thế nào cho đỡ mệt:** Đi từ trên xuống, đừng nhảy. Mỗi phần chỉ dạy **một ý**. Từ tiếng Anh nào cũng được dịch + ví von ngay tại chỗ. Mệt thì dừng ở mỗi mốc "✅" rồi nghỉ.
>
> **Bài này rốt cuộc dạy gì?** Hai thứ. (1) Vòng đời đầy đủ của vector trong Cassandra: **lưu → làm mục lục → tìm**. (2) Điều mới và quan trọng nhất: máy đo *"A giống B bao nhiêu"* bằng cách nào — có **ba cách đo**, và chọn đúng cách là chuyện lớn.

> ## ⚠️ MỘT CHỖ VIDEO GỐC NÓI SAI — nhớ trước
> Trong ví dụ, video vừa nói *"tính bằng cách đo **Euclidean**"* rồi ngay sau lại nói *"lấy top 5 theo **cosine**"* — **trộn lẫn hai cách đo trong cùng một truy vấn**. Đây là điều **KHÔNG được làm**: cách đo lúc tìm phải **khớp** với cách đo đã cài trong mục lục. Trộn hai cách = kết quả loạn. (Giải thích kỹ ở Chặng 3.)

---

# Phần 0 — 🗺️ Đường đi của cả bài

- 🟢 **Chặng 1 (Dễ nhất):** Ba cách đo "giống nhau" bằng hình ảnh, và 3 bước lưu/tìm vector.
- 🟡 **Chặng 2 (Bắt tay làm):** Viết code 3 bước cho đúng, viết câu tìm kiếm đầy đủ, và chọn cách đo.
- 🔴 **Chặng 3 (Hiểu sâu hơn):** Một sự thật bất ngờ khiến ba cách đo "bằng nhau", và vì sao đừng trộn chúng.
- 🟣 **Chặng 4 (Tư duy sếp):** Chọn cách đo là quyết định khó sửa, so với MongoDB, trả lời phỏng vấn.

---

# Phần 1 — 🟢 Chặng 1: Ba cách đo và 3 bước

## 1.1. Nhắc lại "vector" trong một phút

Ta biến mỗi sản phẩm thành một **dãy số** gọi là **vector** (hay **embedding** — "tọa độ ý nghĩa"). Đặt lên một tấm bản đồ: sản phẩm **giống nhau** thì **gần nhau**, khác nhau thì xa. Tìm "đồ tương tự" = tìm các điểm gần nhau.

Nhưng "gần nhau" **đo bằng con số** kiểu gì? Máy cần một con số nói *"A giống B bao nhiêu"*. Có ba cách tính con số đó. Đây là trọng tâm bài.

## 1.2. Ba cách đo — bằng hình ảnh "hai mũi tên"

Hãy tưởng tượng mỗi vector là **một mũi tên** vẽ từ giữa bản đồ ra. Muốn biết hai mũi tên (hai sản phẩm) giống nhau cỡ nào, có ba kiểu hỏi:

**① Cosine — "hai mũi tên có chỉ CÙNG HƯỚNG không?"**
Chỉ quan tâm **hướng**, kệ dài ngắn. Hai mũi tên cùng chỉ về hướng đông → rất giống, dù một cái dài một cái ngắn.
> Cho ra **điểm từ 0 đến 1**. Càng gần **1** = càng cùng hướng = càng giống.

**② Euclidean — "hai đầu mũi tên CÁCH NHAU BAO XA?"**
Đo **khoảng cách** giữa hai đầu mũi tên, kiểu đường chim bay.
> Càng **NHỎ** = càng gần = càng giống. (Chú ý: **ngược** với cosine — cosine to là giống, Euclidean nhỏ mới là giống.)

**③ Dot product — "vừa CÙNG HƯỚNG vừa CÙNG MẠNH không?"**
Kết hợp cả **hướng lẫn độ dài** mũi tên.
> Càng **LỚN** = càng giống. Nhưng vì tính cả độ dài nên **mũi tên dài dễ được điểm cao oan** (nói kỹ ở Chặng 3).

> **Cách nhớ nhanh (khắc vào đầu):**
> - **Cosine** = *cùng hướng không?* (kệ dài ngắn)
> - **Euclidean** = *cách nhau mấy mét?* (nhỏ = gần)
> - **Dot product** = *hướng nhân độ dài*

## 1.3. Tên tiếng Anh của ba cách đo

> - **Dot product** = tích vô hướng (hướng + độ dài).
> - **Cosine (similarity)** = độ giống theo góc (chỉ hướng).
> - **Euclidean (distance)** = khoảng cách thẳng.

## 1.4. Tính thử bằng tay (dễ bất ngờ)

Lấy hai vector nhỏ: **A = `[1, 2]`** và **B = `[2, 3]`**.

**① Dot product** — nhân từng cặp rồi cộng:
`(1×2) + (2×3) = 2 + 6 = 8`

**② Cosine** — cần "độ dài" mỗi mũi tên trước:
- Độ dài A = `√(1² + 2²) = √5 ≈ 2.236`
- Độ dài B = `√(2² + 3²) = √13 ≈ 3.606`
- Cosine = `8 ÷ (2.236 × 3.606) ≈ 8 ÷ 8.062 ≈ 0.992` → gần 1 → **rất cùng hướng**

**③ Euclidean** — lấy hiệu từng cặp, bình phương, cộng, rồi khai căn:
`√((1−2)² + (2−3)²) = √(1 + 1) = √2 ≈ 1.414`

> **Đọc kết quả:** cosine 0.992 nói "gần như cùng hướng"; Euclidean 1.414 là khoảng cách nhỏ. Ba con số khác nhau nhưng **cùng kết luận**: A và B khá giống. Chúng chỉ **cãi nhau khi hai mũi tên dài ngắn chênh lệch nhiều** — chuyện này để Chặng 3.

## 1.5. Ba bước lưu & tìm — khung xương

```
Bước 1: Chuẩn bị     -> tạo keyspace, tạo bảng (cột vector), tạo MỤC LỤC (chọn cách đo ở đây!)
Bước 2: Đổ dữ liệu   -> INSERT vector vào
Bước 3: Tìm kiếm     -> ORDER BY cột ANN OF [vector] LIMIT k
```

## 1.6. Nhìn thử code (chưa cần hiểu hết)

```sql
-- BƯỚC 1: chuẩn bị
CREATE KEYSPACE recommendations
  WITH replication = {'class':'SimpleStrategy','replication_factor':1};

CREATE TABLE recommendations.products (
  product_id     int PRIMARY KEY,
  name           text,
  product_vector VECTOR<FLOAT, 3>       -- 3 số cho dễ; thật thì 512...
);

CREATE INDEX product_vector_index
  ON recommendations.products(product_vector) USING 'sai';   -- MỤC LỤC

-- BƯỚC 2: đổ dữ liệu
INSERT INTO recommendations.products (product_id, name, product_vector)
VALUES (1, 'T-Shirt', [0.9, 0.1, 0.8]);

-- BƯỚC 3: tìm 5 sản phẩm gần nhất
SELECT name FROM recommendations.products
ORDER BY product_vector ANN OF [0.88, 0.12, 0.79]
LIMIT 5;
```

> **SAI** = cái "mục lục" giúp tìm nhanh (như mục lục cuối sách). **`ANN OF`** = "cho tôi vài thứ gần giống cái này". **`LIMIT`** = lấy mấy cái (bắt buộc có).

## ✅ Nghỉ một chút — tự kiểm Chặng 1
1. Ba cách đo khác nhau ở điểm cốt lõi gì? (Gợi ý: hướng / khoảng cách / hướng-nhân-độ-dài.)
2. Với **Euclidean**, giống nhau thì con số **lớn hay nhỏ**? Ngược với cosine chỗ nào?
3. Kể đúng **3 bước** lưu & tìm vector.

---

# Phần 2 — 🟡 Chặng 2: Bắt tay làm 3 bước

> Chặng 1 cho bức tranh. Giờ làm cho chắc tay, và biết chọn cách đo.

## Bước 1 — Chuẩn bị, và CHỌN CÁCH ĐO ngay lúc tạo mục lục 🧩

Điều quan trọng: cách đo **không chọn lúc tìm kiếm** — nó **gắn cứng vào mục lục** ngay khi tạo. Chọn rồi mà muốn đổi thì phải **xóa mục lục làm lại**.

```sql
-- Bản DataStax: nói rõ dùng cách đo nào
CREATE CUSTOM INDEX product_vector_index
  ON recommendations.products(product_vector)
  USING 'StorageAttachedIndex'
  WITH OPTIONS = { 'similarity_function': 'cosine' };   -- cosine | dot_product | euclidean

-- Bản Apache Cassandra 5.0: mặc định là cosine
CREATE INDEX product_vector_index
  ON recommendations.products(product_vector) USING 'sai';
```

> Bên dưới, mọi cách đo đều chạy trên một cấu trúc tên **HNSW** — bạn chỉ cần biết đây là "mẹo tổ chức để tìm hàng xóm nhanh". Đổi cách đo chỉ đổi *cách tính khoảng cách*, không đổi cái mẹo này.

## Bước 2 — Đổ dữ liệu

```sql
INSERT INTO recommendations.products (product_id, name, product_vector)
VALUES (1, 'T-Shirt', [0.12, -0.08, 0.45, /* ...đủ N số... */]);
```

Vector là **một dãy số thực**, dài **đúng bằng N** đã khai trong `VECTOR<FLOAT, N>`. Sai số lượng là lỗi.

## Bước 3 — Câu tìm kiếm ĐẦY ĐỦ (loại chính nó + điểm + sắp + giới hạn)

Đây là bản hoàn chỉnh — dùng **nhất quán một cách đo** (cosine), không trộn như video:

```sql
SELECT name,
       similarity_cosine(product_vector, [/* vector câu hỏi */]) AS similarity
FROM recommendations.products
WHERE product_id != 123          -- loại chính sản phẩm đang xem (xem lưu ý)
ORDER BY product_vector ANN OF [/* vector câu hỏi */]
LIMIT 5;
```

Giải nghĩa từng phần:
- **`similarity_cosine(...)`** = lấy **điểm giống** để hiển thị. Phải dùng **đúng cosine** vì mục lục cài cosine.
- **`ORDER BY ... ANN OF ...`** = nhờ mục lục chọn các ứng viên gần nhất.
- **`LIMIT 5`** = lấy 5 cái đầu (bắt buộc có `LIMIT`).
- **`WHERE product_id != 123`** = **loại chính sản phẩm đang xem** ra. Vì sao? Một món **giống chính nó 100%** → nếu không loại, nó luôn đứng đầu danh sách "đồ tương tự" → gợi ý vô nghĩa.

> 🧩 **Lưu ý về "loại chính nó":** trong Cassandra, lọc theo cột không phải khóa có ràng buộc. Cách an toàn nhất là **lọc ở phía app** — lấy kết quả về rồi **bỏ dòng nào trùng id**. Đừng lạm dụng `ALLOW FILTERING` (nó bắt quét cả kho, rất chậm).

## Cùng việc đó bằng Node.js

```javascript
const cql = `
  SELECT name, similarity_cosine(product_vector, ?) AS similarity
  FROM recommendations.products
  ORDER BY product_vector ANN OF ?
  LIMIT ?`;
const res = await client.execute(cql, [qVec, qVec, 5], { prepare: true });
res.rows
   .filter(r => r.name !== currentName)      // loại chính nó ở app cho chắc
   .forEach(r => console.log(r.similarity.toFixed(3), r.name));
```

## Bảng chọn cách đo (nhanh)

| Cách đo | Đo gì | Dùng khi | Nhớ |
|---|---|---|---|
| **Cosine** | Hướng (kệ dài ngắn) | Chữ/văn bản (mặc định) | Khỏi chuẩn hóa; 0..1 |
| **Dot product** | Hướng + độ dài | Vector **đã chuẩn hóa**; cần nhanh | **Chưa chuẩn hóa → kết quả rác** |
| **Euclidean** | Khoảng cách thẳng | Một số vector ảnh/không gian | Nhạy với độ dài |

## 2.6. ⚠️ Ba lỗi hay gặp nhất

1. **Trộn cách đo** (tính Euclidean nhưng sắp theo cosine, như video) → thứ tự một đằng, điểm một nẻo → loạn. Sửa: dùng **một** cách đo, khớp mục lục.
2. **Dùng dot product mà quên chuẩn hóa** → điểm sai âm thầm (mũi tên dài thắng oan). Sửa: chuẩn hóa, hoặc dùng cosine.
3. **Quên loại chính nó** → sản phẩm đang xem luôn đứng đầu → gợi ý vô nghĩa. Sửa: lọc theo id.

## ✅ Nghỉ một chút — tự kiểm Chặng 2
1. Cách đo được chọn ở **bước nào** — lúc tạo mục lục hay lúc tìm?
2. Vì sao **không nên trộn** Euclidean với cosine trong một truy vấn?
3. Vì sao phải **loại chính sản phẩm đang xem** khỏi kết quả?

---

# Phần 3 — 🔴 Chặng 3: Hiểu sâu hơn — một sự thật bất ngờ

> Chặng 2 dạy cách làm. Chặng này cho bạn một sự thật khiến ba cách đo "hòa nhau", và giải thích rõ vì sao đừng trộn chúng.

## 3.1. Nhìn lại ba cách đo qua "độ dài mũi tên"

- **Dot product** vừa phụ thuộc **hướng** vừa phụ thuộc **độ dài**. Nên một mũi tên **dài** dễ được điểm cao **dù hướng chưa chuẩn** → **thiên vị mũi tên dài**.
- **Cosine** thì **bỏ độ dài đi**, chỉ còn **hướng**. Nên nó **công bằng** kể cả khi mũi tên dài ngắn khác nhau (ví dụ: review dài với review ngắn).
- **Euclidean** đo khoảng cách tuyệt đối → nhạy với **cả vị trí lẫn độ dài**.

## 3.2. ⭐ Sự thật bất ngờ: nếu "làm mọi mũi tên dài bằng nhau" thì ba cách đo hòa nhau

Có một bước tên là **normalize** (chuẩn hóa) — nghĩa là **kéo mọi mũi tên về cùng một độ dài** (độ dài = 1), giữ nguyên hướng. Khi mọi mũi tên **đã dài bằng nhau** thì:

- **Dot product = Cosine** (vì phần "độ dài" bị triệt tiêu, chỉ còn hướng).
- **Euclidean** cũng cho **cùng thứ tự xếp hạng** với cosine.

> **Câu chốt để nhớ:** *"Chuẩn hóa xong, ba cách đo bắt tay nhau. Chúng chỉ cãi nhau khi các mũi tên dài ngắn khác nhau."*

Đây là **chìa khóa** để biết "khi nào chọn cách đo mới thật sự quan trọng": chỉ quan trọng **khi vector chưa chuẩn hóa** (độ dài chênh nhau).

## 3.3. Quy tắc sống còn: cách đo lúc TÌM phải khớp cách đo trong MỤC LỤC

Đây chính là lỗi của video. Hãy hiểu vì sao nó gây loạn.

Mục lục được xây theo **một** cách đo (giả sử cosine). Nếu bạn:
- **Sắp thứ tự** bằng mục lục (tức theo cosine), nhưng
- **Tính điểm hiển thị** bằng cách khác (`similarity_euclidean`),

thì **thứ tự** đi theo cosine, còn **cột điểm** đi theo Euclidean. Kết quả: nhìn vào thấy điểm **lúc tăng lúc giảm lộn xộn**, không ăn khớp với thứ tự → tưởng hệ thống hỏng.

> **Ví von:** trộn cách đo giống như **cân đồ trên cái cân này, rồi đọc số trên cái cân khác** — con số vô nghĩa. → **Luôn dùng cùng một cách đo** cho mục lục và cho điểm hiển thị.

## 3.4. Vì sao dot product "kỵ" quên chuẩn hóa

Tài liệu Cassandra nói thẳng: **nếu vector chưa chuẩn hóa mà dùng dot product, nó trả kết quả vô nghĩa một cách âm thầm** (không báo lỗi). Lý do: dot product thiên vị mũi tên dài, nên một mũi tên **to mà lệch hướng** vẫn có thể thắng một mũi tên **vừa mà đúng hướng**. Cosine tránh được vì nó bỏ độ dài. → **Không chắc thì dùng cosine.**

## 3.5. ⚠️ Vài bẫy nhỏ

- **Vector toàn số 0** với cosine → phép chia bị chia cho 0 → vô nghĩa. Đừng lưu vector 0.
- **Dot product mà chưa chuẩn hóa** → rác âm thầm (đã nói).
- **Trộn cách đo** → điểm và thứ tự lệch.
- **Độ dài vector rất chênh** (tài liệu dài vs câu ngắn) → **cosine an toàn hơn** dot/euclidean.
- **Đổi cách đo sau khi đã có dữ liệu** → phải xóa mục lục làm lại (tốn).

## ✅ Nghỉ một chút — tự kiểm Chặng 3
1. Khi mọi vector **đã chuẩn hóa** (dài bằng nhau), ba cách đo có quan hệ gì?
2. Ba cách đo **cãi nhau** khi nào?
3. Giải thích quy tắc "cách đo lúc tìm phải khớp mục lục" bằng ví von cái cân.

---

# Phần 4 — 🟣 Chặng 4: Tư duy "sếp"

> Ba chặng trước dạy "làm thế nào". Chặng này dạy "chọn thế nào" — thứ phân biệt người biết làm với người ra quyết định.

## 4.1. Chọn cách đo là quyết định KHÓ SỬA

Cách đo gắn vào mục lục → đổi = **xóa và xây lại mục lục**, rất tốn khi dữ liệu cỡ petabyte. Nên phải chọn đúng từ đầu:

- **Vector từ chữ/văn bản** (USE, OpenAI, sentence-transformers...) hầu hết hợp với **cosine** → chọn **cosine** (an toàn, khỏi lo chuẩn hóa).
- **Nếu dây chuyền của bạn đã chuẩn hóa vector sẵn** → dùng **dot product** cho nhanh (kết quả tương đương cosine).
- **Một số vector ảnh/không gian** hợp với **Euclidean**.
- **Chọn sai so với cách model được "dạy"** → chất lượng gợi ý **tụt âm thầm** (không báo lỗi). Đây là chỗ khó và hay bị bỏ sót.

## 4.2. Cách đo ảnh hưởng thẳng tới chất lượng

Cách đo không chỉ là "công thức" — nó quyết định **kết quả nào bị coi là gần**. Chọn sai làm gợi ý dở mà **chẳng có lỗi nào báo**. Người giỏi phải: (1) biết model được dạy theo cách đo nào, (2) **đo chất lượng** khi đổi cách đo, (3) **không đổi tùy hứng** vì phải xây lại mục lục.

## 4.3. Lọc kèm tìm kiếm ở quy mô lớn

Loại chính nó (id khác cái đang xem) và lọc theo loại/khu vực đều hữu ích, nhưng Cassandra có ràng buộc (phải thiết kế theo câu hỏi, tránh quét cả kho). Cách thực chiến: **thu hẹp bằng khóa** khi có thể (ví dụ thiết kế để tìm-trong-một-danh-mục), phần còn lại lọc ở app. **Đừng biến tìm kiếm thành quét cả cụm.**

## 4.4. Cassandra vs MongoDB về cách đo

Cả hai đều có đủ ba cách đo với ý nghĩa như nhau:

| | Cassandra | MongoDB |
|---|---|---|
| Cosine | `cosine` (mặc định, 0..1) | `cosine` |
| Dot product | `dot_product` (cần chuẩn hóa) | `dotProduct` (cần chuẩn hóa) |
| Euclidean | `euclidean` | `euclidean` |
| Chọn ở đâu | Lúc tạo mục lục SAI | Trong định nghĩa mục lục vector |
| Đổi cách đo | Xóa & tạo lại mục lục | Sửa & xây lại mục lục |

Nguyên tắc chung: **khớp cách đo với cách model được dạy**; không chắc thì mặc định **cosine**.

## 4.5. Trả lời câu hỏi thiết kế (như phỏng vấn)

> **Đề:** *"Làm 'sản phẩm tương tự' cho sàn thời trang. Chọn cách đo similarity và giải thích."*

Trả lời 5 nhịp, đọc như văn nói:

1. **Hỏi lại cho rõ:** vector từ model nào (dạy theo cách đo gì)? đã chuẩn hóa chưa? là ảnh hay chữ?
2. **Chọn cách đo:** vector từ chữ → **cosine** (khỏi lo chuẩn hóa, không sợ mô tả dài/ngắn). Nếu đã chuẩn hóa sẵn → dot product (nhanh, tương đương). Ảnh → cân nhắc euclidean tùy model.
3. **Chuẩn bị:** cột `VECTOR<FLOAT,N>` + mục lục SAI với cách đo đã chọn. Câu tìm `ORDER BY ... ANN OF ... LIMIT`, **loại chính nó**, và dùng **cùng** cách đo để hiển thị điểm.
4. **Quy mô & vận hành:** thu hẹp tìm kiếm bằng danh mục; đo chất lượng khi đổi cách đo; **không đổi tùy hứng** (xây lại mục lục tốn). Nói rõ: *"Tôi chọn cosine vì vector chữ của tôi được dạy theo nó và cosine không bị ảnh hưởng bởi mô tả dài/ngắn; và tôi KHÔNG trộn cách đo để điểm với thứ tự luôn khớp nhau."*

> Điểm ăn tiền: gắn cách đo với **model + đã-chuẩn-hóa-chưa**, biết **ba cách đo hòa nhau khi chuẩn hóa**, và **quy tắc khớp cách đo**.

## ✅ Nghỉ một chút — tự kiểm Chặng 4
1. Vì sao "chọn cách đo" là quyết định **khó sửa**?
2. Với vector từ chữ, cách đo mặc định nên là gì, và vì sao?
3. Nêu một câu **trade-off** bạn sẽ nói khi chọn cosine trong phỏng vấn.

---

# Phần 5 — 🎯 Ôn nhanh trước khi phỏng vấn

## 5.1. Mười điều nếu chỉ nhớ được mười điều

1. **3 bước:** chuẩn bị (bảng + mục lục **chọn cách đo**) → đổ dữ liệu → tìm bằng `ANN OF`.
2. **Ba cách đo:** dot product (hướng + độ dài), cosine (chỉ hướng), euclidean (khoảng cách).
3. Euclidean: **nhỏ = giống**; cosine/dot: **lớn = giống**.
4. Cách đo chọn **lúc tạo mục lục**; đổi = xóa & làm lại.
5. **Không trộn cách đo** — lúc tìm phải khớp mục lục (lỗi của video).
6. **Dot product cần chuẩn hóa**; quên → rác âm thầm. Cosine khỏi cần.
7. Vector **đã chuẩn hóa** → dot = cosine, và euclidean cùng thứ tự với cosine.
8. Khác biệt giữa ba cách đo **chỉ đáng kể khi vector chưa chuẩn hóa**.
9. **Loại chính nó** (id khác cái đang xem) kẻo nó luôn đứng đầu.
10. Không chắc thì dùng **cosine**; khớp với cách model được dạy.

## 5.2. Code cần thuộc lòng

**Tự tính ba cách đo bằng JavaScript (hay bị bảo viết):**
```javascript
const dot    = (a,b) => a.reduce((s,x,i)=>s+x*b[i],0);   // tích vô hướng
const norm   = a => Math.hypot(...a);                     // độ dài mũi tên
const cosine = (a,b) => dot(a,b)/(norm(a)*norm(b));       // hướng
const euclid = (a,b) => Math.hypot(...a.map((x,i)=>x-b[i])); // khoảng cách
```

**Câu tìm kiếm Cassandra (một cách đo nhất quán):**
```sql
SELECT name, similarity_cosine(product_vector, [/*q*/]) AS sim
FROM recommendations.products
ORDER BY product_vector ANN OF [/*q*/]
LIMIT 5;
```

## 5.3. Ba câu ví von để nhớ

- **Cosine = hai mũi tên có chỉ cùng hướng không (kệ dài ngắn); Euclidean = cách nhau mấy mét; dot = hướng nhân độ dài.**
- **Chuẩn hóa = mọi mũi tên dài bằng nhau → ba cách đo bắt tay nhau.**
- **Trộn cách đo = cân đồ trên cân này, đọc số trên cân khác.**

## 5.4. Câu hỏi phỏng vấn + trả lời ngắn

1. **"Ba cách đo similarity khác nhau thế nào?"**
   → Dot product (hướng + độ dài), cosine (chỉ hướng, bỏ độ dài), euclidean (khoảng cách thẳng). Euclidean nhỏ = giống; hai cái kia lớn = giống.

2. **"Chọn cách đo nào?"** *(câu trade-off)*
   → Khớp cách model được dạy. Chữ → cosine (khỏi lo chuẩn hóa). Đã chuẩn hóa sẵn → dot product (nhanh, tương đương). Ảnh → có thể euclidean.

3. **"Được tính euclidean rồi sắp theo cosine không?"** *(bẫy — chính là lỗi video)*
   → **Không.** Cách đo lúc tìm phải khớp mục lục; trộn → điểm và thứ tự lệch, gây hiểu nhầm.

4. **"Khi nào dot product bằng cosine?"** *(câu ăn điểm)*
   → Khi vector **đã chuẩn hóa** (dài = 1): dot = cosine, và euclidean cùng thứ tự. Khác biệt chỉ khi độ dài chênh.

5. **"Dùng dot product mà kết quả sai, vì sao?"**
   → Vector chưa chuẩn hóa → dot thiên vị mũi tên dài → rác âm thầm. Chuẩn hóa, hoặc chuyển cosine.

6. **"Vì sao loại chính sản phẩm đang xem?"**
   → Nó giống chính nó 100% → luôn đứng đầu → gợi ý vô nghĩa. Lọc theo id (tốt nhất ở app).

7. **"Đổi cách đo ở production tốn gì?"**
   → Cách đo gắn mục lục → phải **xóa & xây lại mục lục** → tốn khi dữ liệu lớn. Chốt đúng từ đầu.

## 5.5. Vài câu "một dòng" nói ra là ghi điểm

- *"Cosine hỏi hai mũi tên có cùng hướng không; Euclidean hỏi cách nhau bao xa; dot product hỏi cả hai."*
- *"Vector đã chuẩn hóa thì ba cách đo bắt tay nhau — khác biệt chỉ lộ khi độ dài chênh."*
- *"Đừng cân trên cân này rồi đọc số trên cân khác — cách đo lúc tìm phải khớp mục lục."*
- *"Dot product không tha tội quên chuẩn hóa, và nó im lặng trả rác."*
- *"Cách đo gắn vào mục lục — chọn sai là hẹn lịch xây lại, không phải sửa một dòng."*
- *"Quên loại chính nó thì 'sản phẩm tương tự' số một luôn là chính nó."*

---

### 📌 Ghi nhớ nhanh (giữa 2026)
- **Sửa lại video gốc:** **không trộn cách đo** — hàm similarity lúc tìm phải khớp cách đo của mục lục.
- Cassandra 5.0: ba cách đo `cosine` (mặc định, 0..1, khỏi chuẩn hóa) / `dot_product` (cần chuẩn hóa) / `euclidean`; chọn lúc tạo mục lục SAI; đổi = xóa & làm lại. Bên dưới là HNSW. Cú pháp `ORDER BY cột ANN OF [vector] LIMIT k` (+ `similarity_cosine`).
- Quan hệ: vector đã chuẩn hóa → dot = cosine, euclidean cùng thứ tự. Khác biệt chỉ đáng kể khi chưa chuẩn hóa.
- Muốn chắc, xem tài liệu chính thức (cassandra.apache.org/doc, docs.datastax.com).
