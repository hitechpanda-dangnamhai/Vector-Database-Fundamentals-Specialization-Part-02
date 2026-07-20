# Vector Search trong MongoDB Atlas — Giáo trình SIÊU DỄ HIỂU
### Từ người-chưa-biết-gì → Staff Engineer (giải thích tận gốc mọi thuật ngữ, kèm lab chạy được)

> **Nguồn:** Bài giảng *"Vector Search in MongoDB"* — quy trình 5 bước: (1) chuẩn bị data model → (2) sinh embedding → (3) tạo vector search index → (4) truy vấn `$vectorSearch` → (5) filtering.
> **Bản này khác gì bài gốc?** Bài gốc cô đọng và giả định bạn đã biết nhiều thứ (aggregation pipeline, OLTP, token, cosine...). Bản này viết **chậm hơn, dài hơn**, và **dừng lại giải thích mọi thuật ngữ ngay lần đầu nó xuất hiện**, có một ví dụ **tính tay bằng số thật** để bạn *nhìn thấy* dữ liệu biến đổi.
> Chỗ đào sâu vượt ra ngoài bài gốc được đánh dấu 🧩 **[Ngoài bài gốc]**. Thông tin sản phẩm đối chiếu tài liệu MongoDB Atlas giữa năm 2026.
>
> ⚠️ **Đính chính bài gốc:** Video nhắc *"GPT-3"* làm model sinh embedding — đây là thông tin cũ và sai. GPT-3 là model **sinh chữ (text generation)**, không phải model **sinh embedding**. Model embedding của OpenAI đúng hiện nay là **`text-embedding-3-small`** (1536 chiều) và **`text-embedding-3-large`** (3072 chiều). Giáo trình dùng thông tin cập nhật.

---

# Phần 0 — 🗺️ Bản đồ bài học (Overview)

**Câu tóm tắt siêu đơn giản:** bài này dạy bạn cách biến MongoDB thành một cỗ máy **"tìm theo ý nghĩa"** — tức là tìm ra sản phẩm, bài viết, hay tấm ảnh *"na ná ý bạn muốn"* ngay cả khi bạn **không gõ đúng từ khoá**. Giống như bạn nói với một nhân viên bán hàng *"tôi cần cái laptop nhẹ, pin trâu"* và họ hiểu ý rồi chỉ đúng món, chứ không bắt bạn phải đọc đúng mã sản phẩm.

*Nếu vài từ ở trên (như "MongoDB", "embedding") bạn chưa hiểu thì hoàn toàn bình thường — Phần 1 sẽ giải thích từng chữ một, không bỏ sót.*

**Sau khi học xong, bạn sẽ làm được:**

- Thực hiện đủ **5 bước** để dựng vector search trên MongoDB Atlas, và hiểu *tại sao* mỗi bước tồn tại (chứ không học vẹt).
- Viết code **chạy thật từ đầu đến cuối**: sinh embedding → nhét vào database → tạo index → truy vấn có kèm điều kiện lọc.
- Chọn đúng model để sinh embedding (OpenAI, Hugging Face, Voyage) và né được những lỗi *"im lặng"* — loại lỗi không báo gì cả nhưng cho ra kết quả rác.
- Tinh chỉnh các tham số quan trọng (`numCandidates`), chọn giữa "nhanh gần đúng" và "chậm chính xác", và dùng kỹ thuật nén (quantization) để chạy được ở quy mô hàng tỷ bản ghi.
- Thiết kế một hệ thống thật (tìm ảnh giống nhau, hoặc chatbot đọc tài liệu) ở tầm staff engineer, và trả lời phỏng vấn về chủ đề này một cách trôi chảy.

**Mạch kiến thức từ dễ đến khó:**

- 🟢 **Basic** — Vấn đề "tìm cái không tả được bằng lời" → vector là gì → 5 bước tổng quan → một ví dụ tính tay bằng số thật.
- 🟡 **Intermediate** — Đào sâu từng bước 1→5, code chạy thật, cách chọn model embedding, và các lỗi hay gặp.
- 🔴 **Advanced** — Ruột bên trong: thuật toán HNSW, tham số `numCandidates`, chọn metric đo độ giống, nén vector, và các trường hợp biên.
- 🟣 **Staff level** — Chạy ở quy mô tỷ vector, chi phí/độ trễ, khi nào nên/không nên dùng, và một câu hỏi thiết kế hệ thống mẫu.
- 🎯 **Cheatsheet** — Bảng ôn nhanh trước phỏng vấn.

---

# Phần 1 — 🟢 BASIC (Nền tảng)

> Đây là phần được viết **chậm nhất và dài nhất**. Nếu bạn thấy nó dài dòng — đó là cố ý. Mỗi thuật ngữ đều được lấp đầy *trước khi* dùng, để bạn không bị hụt chân.

## 1.1. Vấn đề thực tế: khi bạn "không tả được bằng lời"

Hãy tưởng tượng bạn đang lướt một shop quần áo online. Trong đầu bạn có hình ảnh *"cái áo khoác kiểu đó"* — nhưng khi phải gõ vào ô tìm kiếm, bạn tắc. Nó màu gì nhỉ? Gọi là "bomber" hay "field jacket"? Bạn không biết từ chính xác.

Đây là chỗ **tìm kiếm bằng từ khoá (keyword search)** chịu thua. **Keyword search** — nghĩa đen là "tìm theo từ khoá" — là kiểu tìm kiếm cổ điển: nó chỉ trả về kết quả khi từ bạn gõ **trùng khớp về mặt chữ** với dữ liệu. Bạn gõ "áo khoác gió" thì nó tìm những sản phẩm có đúng chữ "áo khoác gió". Nếu người bán ghi sản phẩm là "áo jacket chống nước" thì keyword search **không nối được hai thứ đó lại**, dù chúng gần như là một.

Tệ hơn nữa: nếu tất cả những gì bạn có là **một tấm ảnh mẫu** thì sao? Ảnh không chứa "từ" nào cả. Keyword search hoàn toàn bó tay.

Đây chính xác là chỗ **vector search** (tạm dịch: "tìm kiếm bằng vector") toả sáng. Thay vì so khớp từng con chữ, nó tìm theo **ý nghĩa và đặc trưng** của sự vật. Nó hiểu rằng "áo khoác gió" và "jacket chống nước" *gần nhau về ý nghĩa*, và nó có thể so sánh hai tấm ảnh xem chúng *trông giống nhau tới đâu*.

> Nói ngắn gọn: **keyword search tìm cái bạn *gõ*; vector search tìm cái bạn *muốn*.**

## 1.2. Analogy: người trợ lý mua sắm tinh ý

Hãy hình dung vector search như một **người trợ lý mua sắm cực kỳ tinh ý** đứng trong cửa hàng.

Bạn không cần biết tên chính xác của món đồ. Bạn chỉ cần mô tả lờ mờ — *"cái gì đó ấm ấm, mặc đi mưa được, trẻ trung một chút"* — hoặc chìa ra một tấm ảnh, hoặc thậm chí ngân nga một giai điệu. Người trợ lý này *hiểu ý* bạn, rồi dẫn bạn tới đúng món gần nhất trong kho.

Vì sao anh ta làm được điều đó? Vì trong đầu anh ta, **mỗi món hàng đều được gắn một "toạ độ ý nghĩa"**. Áo len và áo hoodie nằm gần nhau trên tấm bản đồ trong đầu anh ta (vì cùng "ấm áp, thường ngày"), còn áo vest công sở thì nằm ở một góc xa (vì "trang trọng, cứng nhắc"). Khi bạn mô tả nhu cầu, anh ta cũng biến mô tả đó thành một toạ độ, rồi nhìn quanh xem **món nào có toạ độ gần với toạ độ nhu cầu của bạn nhất**.

Cái "toạ độ ý nghĩa" đó, trong thế giới máy tính, chính là **vector**. Và cái việc "tìm món có toạ độ gần nhất" chính là **vector search**. Chỗ khớp của phép ví von này là: *bản đồ trong đầu người trợ lý = không gian vector; toạ độ mỗi món = vector của món đó; việc dò tìm hàng xóm gần nhất = thuật toán tìm kiếm*.

Giữ vững phép ví von "tấm bản đồ ý nghĩa" này — chúng ta sẽ quay lại nó suốt cả giáo trình.

## 1.3. Vector là gì (định nghĩa, giải thích từng chữ)

Giờ ta lấp cái hố thuật ngữ lớn nhất của cả bài.

> **Vector** (còn gọi là **vector embedding** — nghĩa đen "sự nhúng thành vector") là **một dãy số** dùng để đại diện cho *ý nghĩa* của một sự vật (một câu chữ, một sản phẩm, một tấm ảnh...).

Ta cần bẻ nhỏ định nghĩa này ra.

**Thứ nhất, "một dãy số" nghĩa là gì?** Đơn giản là một danh sách các con số nằm cạnh nhau, ví dụ `[0.9, 0.1, 0.8]`. Ba con số này đứng chung tạo thành một vector *3 chiều*.

**Thứ hai, "chiều (dimension)" là gì?** **Dimension** — nghĩa đen "chiều" — là *số lượng con số* trong dãy. Vector `[0.9, 0.1, 0.8]` có **3 chiều** vì nó gồm 3 số. Mỗi chiều có thể coi như một **đặc trưng (feature)** — tức một *khía cạnh* của sự vật.

Ví dụ, giả sử với một cái áo, ta quy ước:
- Chiều thứ 1 = mức độ "đỏ" (0 = không đỏ, 1 = rất đỏ)
- Chiều thứ 2 = mức độ "dài tay" (0 = cộc tay, 1 = dài tay)
- Chiều thứ 3 = mức độ "thể thao" (0 = trang trọng, 1 = thể thao)

Thì:
- Áo thun đỏ thể thao ≈ `[0.9, 0.1, 0.8]` → rất đỏ, cộc tay, rất thể thao.
- Áo thun hồng thể thao ≈ `[0.8, 0.2, 0.7]` → hồng (gần đỏ), hơi dài tay, khá thể thao → **các con số gần giống áo đỏ**.
- Áo vest đen công sở ≈ `[0.1, 0.9, 0.2]` → không đỏ, dài tay, không thể thao → **các con số rất khác**.

Đây là nguyên lý vàng, hãy khắc vào đầu: **hai sự vật giống nhau về ý nghĩa → hai vector của chúng có các con số gần giống nhau → chúng nằm gần nhau trên "tấm bản đồ".** Áo đỏ và áo hồng là hàng xóm; áo vest ở tận đẩu đâu.

**Một điểm cực kỳ quan trọng cần nói thẳng vì đây là chỗ hay gây hiểu nhầm:** trong ví dụ trên tôi *tự đặt tên* cho từng chiều ("đỏ", "dài tay"...) cho bạn dễ hình dung. Nhưng trong thực tế, **con người KHÔNG đặt tên các chiều**. Các con số này do một **model học ra một cách tự động** từ hàng tỷ dữ liệu, và mỗi chiều thường **không mang một ý nghĩa gọi tên được** — nó là một tổ hợp trừu tượng mà con người không diễn giải nổi. Ngoài ra vector thật không có 3 chiều, mà thường có **hàng trăm đến hàng nghìn chiều** (ví dụ 1536 chiều). Tôi dùng 3 chiều chỉ để bạn *nhìn thấy* được thôi.

Cái "model học ra vector" ấy tên là gì, và nó hoạt động ra sao? Đó là nội dung Bước 2 — ta sẽ tới đó ngay.

## 1.4. Năm bước triển khai — bộ khung xương của cả bài

Toàn bộ việc dựng vector search trên MongoDB Atlas gói gọn trong **5 bước**. Trước khi đi vào chi tiết, hãy giải thích nhanh hai cái tên hạ tầng:

- **MongoDB** là một **database** (cơ sở dữ liệu) — tức một phần mềm chuyên để lưu trữ dữ liệu và lấy ra khi cần. Điểm đặc biệt của MongoDB là nó lưu dữ liệu dưới dạng những "tờ khai" linh hoạt (gọi là **document**, ta sẽ giải thích kỹ ở Phần 2), chứ không cứng nhắc theo hàng-cột như bảng Excel.
- **MongoDB Atlas** là **phiên bản chạy trên đám mây (cloud)** của MongoDB — nghĩa là bạn không phải tự cài đặt máy chủ, mà MongoDB dựng sẵn cho bạn trên internet, bạn chỉ việc kết nối vào dùng. **"Atlas"** là tên thương mại của dịch vụ đó. Vector search là một tính năng có sẵn trong Atlas.

Và đây là 5 bước:

```
1. Prepare data model    → Đưa dữ liệu (mô tả, ảnh...) vào MongoDB
2. Generate embeddings   → Dùng một model biến dữ liệu đó thành vector
3. Create vector index   → Khai báo cho Atlas biết "cột nào chứa vector" để tìm cho nhanh
4. Vector search query   → Ra lệnh tìm những vector gần với câu hỏi nhất
5. Filtering             → Thêm điều kiện lọc (giá, danh mục...) cho gọn và nhanh
```

Đọc lướt qua bằng lời thường: **bước 1** ta cất dữ liệu vào kho; **bước 2** ta gắn cho mỗi món một "toạ độ ý nghĩa" (vector); **bước 3** ta sắp xếp kho để tìm nhanh; **bước 4** ta hỏi "món nào gần ý tôi nhất?"; **bước 5** ta thêm điều kiện "à mà chỉ lấy đồ dưới 2 triệu thôi".

Nhớ được khung 5 bước này là bạn đã nắm 80% bài. Ba phần Intermediate/Advanced/Staff phía sau về bản chất chỉ là *đào sâu từng bước một*.

## 1.5. Ví dụ TÍNH TAY bằng số thật (để bạn nhìn thấy dữ liệu biến đổi)

Lý thuyết đủ rồi. Giờ ta làm thủ công một lần cho "thấm". Ta sẽ tự tay tính xem, khi khách tìm *"áo đỏ thể thao"*, thì máy chấm điểm ba cái áo như thế nào.

**Dữ liệu (dùng lại quy ước 3 chiều [đỏ, dài-tay, thể-thao] ở trên):**

| Món | Vector |
|---|---|
| Câu tìm kiếm: "áo đỏ thể thao" | `[0.9, 0.1, 0.8]` |
| Áo thun đỏ | `[0.9, 0.1, 0.8]` |
| Áo thun hồng | `[0.8, 0.2, 0.7]` |
| Áo vest đen | `[0.1, 0.9, 0.2]` |

Cách máy đo "độ giống" giữa hai vector phổ biến nhất là **cosine similarity** (độ tương đồng cô-sin). Đừng sợ cái tên — ý tưởng của nó rất đơn giản: **nó đo xem hai vector có "chỉ về cùng một hướng" hay không.** Cùng hướng → điểm gần 1 (rất giống). Vuông góc → điểm gần 0 (chẳng liên quan). Ngược hướng → điểm âm (trái ngược). Ta sẽ giải thích công thức kỹ hơn ở Phần 3; bây giờ chỉ cần biết cách bấm máy.

Công thức: `cosine(A, B) = (A · B) / (|A| × |B|)`, trong đó:
- `A · B` (đọc là "A chấm B", gọi là **dot product** / tích vô hướng) = nhân từng cặp số cùng vị trí rồi cộng lại.
- `|A|` (gọi là **độ dài** hay **norm** của vector) = căn bậc hai của tổng bình phương các số. Nó là "chiều dài mũi tên".

**Bước tính 1 — Câu tìm kiếm với Áo thun đỏ** (hai vector y hệt nhau):

Vì `[0.9, 0.1, 0.8]` giống hệt `[0.9, 0.1, 0.8]`, chúng chỉ về đúng cùng một hướng, nên:
```
cosine = 1.000   → giống nhau tuyệt đối
```

**Bước tính 2 — Câu tìm kiếm với Áo thun hồng `[0.8, 0.2, 0.7]`:**
```
Dot product = (0.9×0.8) + (0.1×0.2) + (0.8×0.7)
            = 0.72 + 0.02 + 0.56 = 1.30

|Query| = √(0.9² + 0.1² + 0.8²) = √(0.81+0.01+0.64) = √1.46 ≈ 1.208
|Hồng|  = √(0.8² + 0.2² + 0.7²) = √(0.64+0.04+0.49) = √1.17 ≈ 1.082

cosine = 1.30 / (1.208 × 1.082) = 1.30 / 1.307 ≈ 0.995   → rất giống
```

**Bước tính 3 — Câu tìm kiếm với Áo vest đen `[0.1, 0.9, 0.2]`:**
```
Dot product = (0.9×0.1) + (0.1×0.9) + (0.8×0.2)
            = 0.09 + 0.09 + 0.16 = 0.34

|Vest| = √(0.1² + 0.9² + 0.2²) = √(0.01+0.81+0.04) = √0.86 ≈ 0.927

cosine = 0.34 / (1.208 × 0.927) = 0.34 / 1.121 ≈ 0.303   → khác xa
```

**Kết quả xếp hạng:**

| Món | Điểm cosine | Diễn giải |
|---|---|---|
| Áo thun đỏ | **1.000** | trùng khớp hoàn hảo |
| Áo thun hồng | **0.995** | hàng xóm sát vách |
| Áo vest đen | **0.303** | ở tận đẩu đâu |

Bạn vừa *tận mắt* thấy điều kỳ diệu: dù khách gõ "áo đỏ" mà không hề nhắc đến "hồng", cái áo hồng vẫn được xếp hạng hai với điểm rất cao (0.995), còn áo vest bị đẩy xuống chót (0.303). **Máy đã "hiểu" áo hồng gần với áo đỏ hơn là áo vest** — thuần tuý nhờ các con số, không cần một chữ trùng nhau nào. Đó chính là linh hồn của vector search.

## 1.6. Code "hello world" (5 bước ở dạng rút gọn nhất)

Giờ ta viết đoạn code đầu tiên. Nó dùng ngôn ngữ **Python** (một ngôn ngữ lập trình phổ biến, dễ đọc) và thư viện **pymongo**. **Thư viện (library)** là một gói code viết sẵn để bạn không phải làm lại từ đầu; **pymongo** là thư viện chính thức giúp Python "nói chuyện" được với MongoDB. Một cái tên khác bạn sẽ gặp là **driver** — trong ngữ cảnh này, **driver** chính là thư viện làm cầu nối giữa ngôn ngữ lập trình và database (pymongo là driver của MongoDB cho Python).

Ở ví dụ này, để đơn giản, ta *tự bịa* vector 3 chiều thay vì gọi model thật (việc gọi model để ở Phần 2):

```python
# pip install pymongo   ← câu lệnh cài thư viện pymongo (gõ ở terminal, không phải trong code)
from pymongo import MongoClient   # lấy công cụ kết nối tới MongoDB

# Kết nối tới database Atlas của bạn. Chuỗi này gọi là "connection string",
# chứa tài khoản/mật khẩu/địa chỉ cụm máy chủ. Thay <user>, <pass>, <cluster> bằng của bạn.
client = MongoClient("mongodb+srv://<user>:<pass>@<cluster>.mongodb.net/")

# Chọn database tên "shop", trong đó chọn collection tên "products".
# (collection ~ giống một "cái ngăn tủ" chứa nhiều document; sẽ giải thích kỹ ở Phần 2)
col = client["shop"]["products"]

# --- Bước 1 + 2: đưa dữ liệu vào, mỗi món kèm sẵn vector 3 chiều (ở đây bịa cho dễ) ---
col.insert_many([   # insert_many = "chèn nhiều document cùng lúc"
    {"name": "Red T-shirt",  "embedding": [0.9, 0.1, 0.8]},   # áo đỏ
    {"name": "Pink T-shirt", "embedding": [0.8, 0.2, 0.7]},   # áo hồng
    {"name": "Black Vest",   "embedding": [0.1, 0.9, 0.2]},   # áo vest
])

# --- Bước 3: tạo vector index → làm ở Atlas (xem Phần 2). Tạm bỏ qua ở đây. ---

# --- Bước 4: truy vấn — tìm 2 món gần với "áo đỏ" nhất ---
query_vec = [0.9, 0.1, 0.8]   # vector của câu tìm kiếm
results = col.aggregate([      # aggregate = chạy một "dây chuyền xử lý" (giải thích ở Phần 2)
    {"$vectorSearch": {                 # đây là "toa xe" ra lệnh tìm theo vector
        "index": "vector_index",        # dùng index nào (đã tạo ở bước 3)
        "path": "embedding",            # tìm trong field (cột) tên "embedding"
        "queryVector": query_vec,       # vector câu hỏi
        "numCandidates": 10,            # số ứng viên máy sẽ cân nhắc (giải thích ở Phần 3)
        "limit": 2                      # chỉ lấy 2 kết quả tốt nhất
    }},
    {"$project": {                      # "gọt" kết quả: chỉ giữ tên + điểm số
        "name": 1, "_id": 0,
        "score": {"$meta": "vectorSearchScore"}   # lấy điểm similarity ra để xem
    }}
])
for r in results:
    print(r)   # In ra: Red T-shirt (điểm cao nhất), rồi Pink T-shirt
```

Đừng lo nếu vài chỗ (`aggregate`, `$vectorSearch`, `index`...) còn mờ. Chúng sẽ được mổ xẻ từng cái ở Phần 2. Bây giờ chỉ cần thấy: **code phản ánh đúng 5 bước** — chèn dữ liệu (1+2), rồi ra lệnh tìm (4), rồi gọt kết quả.

## 1.7. ✅ Self-check Basic

Tự trả lời trước, rồi mới xem gợi ý:

1. **Vì sao keyword search "chịu thua" khi bạn không tả được bằng lời, còn vector search thì không?**
   *Gợi ý: keyword cần chữ trùng khớp; vector so sánh "toạ độ ý nghĩa" nên bắt được cả những thứ liên quan mà không dùng chung một chữ nào.*
2. **Trong một vector embedding, "dimension" (chiều) đại diện cho cái gì, và con người có tự đặt tên cho từng chiều không?**
   *Gợi ý: mỗi chiều là một đặc trưng trừu tượng; con người KHÔNG đặt tên — model tự học ra.*
3. **Kể đúng thứ tự 5 bước triển khai vector search trong Atlas.**
   *Gợi ý: data model → embeddings → vector index → `$vectorSearch` query → filtering.*

---

# Phần 2 — 🟡 INTERMEDIATE (Vận dụng) — Đào sâu 5 bước + code chạy thật

> Từ đây ta giả định bạn đã nắm chắc Phần 1. Ta sẽ đi qua từng bước một cách chi tiết, với code gần với công việc thật.

Trước hết, ba khái niệm MongoDB nền tảng phải làm rõ vì cả phần này xoay quanh chúng:

- **Document** (nghĩa đen "tài liệu"): là **một bản ghi dữ liệu** trong MongoDB, trông giống một tờ khai gồm các cặp *tên: giá trị*. Ví dụ một sản phẩm là một document. Nó được viết ở dạng **JSON** — một định dạng văn bản gồm các cặp `"khoá": giá_trị` nằm trong dấu ngoặc nhọn `{ }`.
- **Field** (nghĩa đen "trường"): là **một ô/thuộc tính** bên trong document, ví dụ `name`, `price`, `embedding`. Cứ hình dung field như một *cột* trong bảng Excel, còn document là một *dòng*.
- **Collection** (nghĩa đen "bộ sưu tập"): là **một nhóm các document cùng loại** đứng chung một chỗ, ví dụ collection `products` chứa tất cả document sản phẩm. Nó tương đương một *cái bảng (table)* trong database truyền thống.

Tóm lại thứ bậc: **database → chứa nhiều collection → mỗi collection chứa nhiều document → mỗi document chứa nhiều field.**

## Bước 1 — Prepare data model (Chuẩn bị mô hình dữ liệu)

Trước khi tìm kiếm, dữ liệu (mô tả sản phẩm, bài viết, ảnh...) phải nằm trong một **collection** trên Atlas. "Chuẩn bị data model" nghĩa là **quyết định mỗi document sẽ gồm những field nào**.

Điểm mạnh cốt lõi khiến MongoDB khác biệt so với các vector database khác: **vector nằm CÙNG một document với dữ liệu vận hành**. "Dữ liệu vận hành" (**operational data**) là dữ liệu đời thường bạn vẫn dùng để chạy business — giá tiền, danh mục, tên hàng, tồn kho. Ở MongoDB, bạn nhét luôn vector vào cạnh những field đó:

```python
doc = {
    "name": "UltraBook X1",                    # field tên
    "description": "1.2kg laptop, 18h battery", # field mô tả (ta sẽ đem cái này đi embed)
    "category": "laptop",                       # field danh mục (dùng để lọc sau)
    "price": 1500,                              # field giá (dùng để lọc sau)
    "embedding": None                           # field vector — hiện để trống, sẽ điền ở Bước 2
}
```

Tại sao "vector nằm cạnh data" lại là lợi thế lớn? Vì ở nhiều hệ thống khác, bạn phải nuôi **hai** database riêng: một cái giữ giá/tồn kho, một cái giữ vector. Rồi bạn phải liên tục **đồng bộ (sync)** hai bên cho khớp — mỗi lần giá đổi phải cập nhật cả hai chỗ. Việc đồng bộ này là nguồn gốc của lỗi và của cái gọi là **data drift** — tình trạng dữ liệu ở hai nơi *"trôi"* lệch nhau theo thời gian. MongoDB gộp làm một, nên tránh được cả mớ rắc rối đó.

> 🧩 **[Ngoài bài gốc] — Chunking cho văn bản dài.** Nếu bạn muốn tìm kiếm trong **tài liệu dài** (một cuốn sách, một trang hợp đồng), ĐỪNG nhét cả cuốn vào một vector. Một vector chỉ nén được một *lượng ý nghĩa hữu hạn*; ép cả cuốn sách vào đó thì mọi chi tiết bị hoà thành một mớ trung bình nhạt nhoà, tìm kiếm sẽ rất tệ. Giải pháp là **chunking** (nghĩa đen "cắt khúc"): cắt tài liệu thành các đoạn nhỏ ~200–500 **token**, mỗi đoạn thành một document + một vector riêng. **Token** là đơn vị chữ mà model xử lý — không hẳn là "từ", mà thường là *mẩu từ*; ví dụ "internationalization" có thể bị cắt thành vài token. Ước lượng thô: **1 token ≈ 0.75 từ tiếng Anh**. Chunking là kỹ thuật bắt buộc phải biết khi làm RAG (giải thích ở Phần 4).

## Bước 2 — Generate embeddings (Sinh vector)

Đây là bước biến dữ liệu (chữ, ảnh) thành vector số. Công cụ làm việc này gọi là **encoding model** hoặc **embedding model** — là **một mô hình trí tuệ nhân tạo đã được huấn luyện sẵn** để đọc vào một câu/tấm ảnh và nhả ra một vector số hoá *ngữ nghĩa* của nó. Bạn không tự viết model này; bạn *gọi* nó qua thư viện hoặc qua **API**.

> **API** (viết tắt của **Application Programming Interface** — "giao diện lập trình ứng dụng") là **một cái "cửa" để code của bạn gọi sang một dịch vụ khác trên internet**. Ví dụ bạn gửi câu "áo đỏ" tới cửa của OpenAI, và OpenAI gửi lại cho bạn vector. Để dùng cửa đó, bạn thường cần một **API key** — một chuỗi mật khẩu chứng minh bạn là ai và để họ tính tiền.

Ba lựa chọn model phổ biến (bảng đã cập nhật giữa 2026):

| Model | Đặc điểm | Nên dùng khi |
|---|---|---|
| **OpenAI** `text-embedding-3-small` (1536 chiều) / `-large` (3072 chiều) | Chất lượng cao, gọi qua API tiện lợi, trả tiền theo lượng dùng | Muốn nhanh gọn, không muốn tự dựng máy chủ |
| **Hugging Face** (ví dụ họ `sentence-transformers`) | Kho model khổng lồ, **chạy được ngay trên máy bạn (local), miễn phí**, tuỳ biến sâu | Muốn tự kiểm soát chi phí và dữ liệu, không gửi data ra ngoài |
| **Voyage AI** (nay thuộc MongoDB) | Được tối ưu riêng cho việc *truy hồi* (retrieval); tích hợp thẳng vào Atlas | Muốn chất lượng tốt nhất trong hệ sinh thái MongoDB |

Code gọi OpenAI để sinh embedding:

```python
from openai import OpenAI   # thư viện chính thức của OpenAI
oa = OpenAI()               # tự đọc API key từ biến môi trường OPENAI_API_KEY

def embed(text: str) -> list[float]:      # hàm nhận vào 1 chuỗi, trả ra 1 danh sách số (vector)
    return oa.embeddings.create(          # gọi API sinh embedding
        model="text-embedding-3-small",   # chọn model 1536 chiều
        input=text                        # dữ liệu cần biến thành vector
    ).data[0].embedding                   # bóc lấy đúng cái vector từ kết quả trả về

# Điền embedding cho từng document rồi mới chèn vào DB
for d in docs:
    d["embedding"] = embed(d["description"])   # biến mô tả sản phẩm thành vector
col.insert_many(docs)                          # chèn tất cả vào collection
```

Hoặc dùng **Hugging Face** để chạy miễn phí ngay trên máy (không tốn tiền API, không gửi data ra ngoài):

```python
# pip install sentence-transformers
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")   # model nhẹ, MIỄN PHÍ, ra vector 384 chiều
vec = model.encode("1.2kg laptop, 18h battery").tolist()   # .tolist() đổi sang danh sách số thường
```

> 🧩 **Nguyên tắc VÀNG số 1 — dễ sai nhất, hãy khắc cốt ghi tâm:** dữ liệu (lúc lưu) và câu hỏi (lúc tìm) **phải được biến thành vector bằng CÙNG MỘT model.** Mỗi model tạo ra một "tấm bản đồ ý nghĩa" riêng với số chiều và cách bố trí riêng. Nếu bạn embed dữ liệu bằng OpenAI (1536 chiều) nhưng embed câu hỏi bằng MiniLM (384 chiều), thì bạn đang so hai toạ độ ở hai tấm bản đồ khác nhau — kết quả sẽ là **rác**, và tệ hơn: **hệ thống KHÔNG báo lỗi gì cả**, nó vẫn chạy ngon lành và trả về những kết quả sai bét. Đây là loại lỗi "im lặng" đáng sợ nhất.

> 🧩 **[Ngoài bài gốc] — Cập nhật giữa 2026:** MongoDB (sau khi mua lại Voyage AI) đã ra mắt **bộ model Voyage 4** (`voyage-4`, `voyage-4-large`, `voyage-4-lite`, `voyage-4-nano`, và `voyage-multimodal-3.5`) truy cập được ngay trong Atlas qua **Embedding and Reranking API**. Đáng chú ý hơn, có tính năng **Automated Embedding** (đang ở *public preview* — "bản dùng thử công khai"): bạn chỉ cần đẩy chữ vào MongoDB, **Atlas TỰ sinh embedding và tự cập nhật lại mỗi khi dữ liệu đổi**, bạn không phải tự viết bước embed và không phải lo re-embed khi sửa data. Nếu bắt đầu dự án mới giữa 2026, nên cân nhắc tính năng này (nhớ kiểm tra tài liệu chính thức vì "preview" tức là còn có thể đổi).

## Bước 3 — Create vector search index (Tạo index cho vector)

**Index** (nghĩa đen "mục lục / chỉ mục") là **một cấu trúc phụ giúp tìm kiếm nhanh hơn rất nhiều**. Ví von: một cuốn sách 1000 trang, nếu không có mục lục cuối sách thì muốn tìm chữ "cosine" bạn phải lật từng trang; có mục lục thì tra một phát ra ngay số trang. **Vector index** cũng vậy — nó là "mục lục" giúp Atlas không phải so sánh câu hỏi với *toàn bộ* vector trong kho, mà nhảy thẳng tới vùng gần đúng.

Để tạo, bạn khai báo cho Atlas biết ba thứ: field nào chứa vector, vector có bao nhiêu chiều, và dùng cách đo độ giống nào. Khai báo dưới dạng JSON:

```json
{
  "fields": [
    {
      "type": "vector",              // đây là field chứa vector
      "path": "embedding",           // tên field (khớp với lúc chèn dữ liệu ở Bước 1)
      "numDimensions": 1536,         // SỐ CHIỀU — phải khớp model (3-small = 1536)
      "similarity": "cosine"         // cách đo độ giống: cosine | euclidean | dotProduct
    },
    { "type": "filter", "path": "category" },   // khai "category" để dùng lọc ở Bước 5
    { "type": "filter", "path": "price" }       // khai "price" để lọc theo giá
  ]
}
```

Hai chỗ dễ sai, phải nhấn mạnh:

- **`numDimensions` bắt buộc khớp với số chiều của model.** Model `text-embedding-3-small` ra 1536 chiều, thì ở đây phải ghi `1536`. Ghi lệch (ví dụ 768) sẽ lỗi hoặc cho kết quả sai.
- **`similarity`** là cách đo độ giống, có ba lựa chọn: `cosine` (đo hướng — an toàn nhất cho chữ), `euclidean` (đo khoảng cách thẳng), `dotProduct` (tích vô hướng). Ta sẽ phân tích khi nào dùng cái nào ở Phần 3.
- Những field bạn muốn dùng để **lọc** sau này (như `category`, `price`) phải được **khai trước ở đây** với `type: filter`. Nếu không khai, bạn sẽ không lọc được chúng bên trong `$vectorSearch` (đây là lỗi rất hay gặp — sẽ nói ở Bước 5).

Tạo index bằng code pymongo:

```python
from pymongo.operations import SearchIndexModel   # công cụ mô tả một search index

idx = SearchIndexModel(
    name="vector_index",       # đặt tên cho index (sẽ nhắc lại tên này khi query)
    type="vectorSearch",       # loại index: tìm kiếm vector
    definition={"fields": [
        {"type": "vector", "path": "embedding",
         "numDimensions": 1536, "similarity": "cosine"},
        {"type": "filter", "path": "category"},   # khai field lọc
    ]}
)
col.create_search_index(idx)   # ra lệnh tạo. Lưu ý: Atlas cần vài giây–phút để "build" xong.
```

## Bước 4 — Vector search query (`$vectorSearch`)

Giờ ta ra lệnh tìm. Nhưng trước hết phải lấp một cái hố thuật ngữ lớn: **aggregation pipeline**.

> **Aggregation pipeline** (tạm dịch "dây chuyền tổng hợp") là **cách MongoDB xử lý dữ liệu qua nhiều chặng nối tiếp nhau**, giống một dây chuyền trong nhà máy. Dữ liệu đi vào chặng 1, được xử lý, rồi kết quả chảy sang chặng 2, rồi chặng 3... Mỗi chặng gọi là một **stage** (nghĩa đen "công đoạn"). Bạn liệt kê các stage trong một danh sách `[ ]`, và MongoDB chạy chúng theo đúng thứ tự.

`$vectorSearch` chính là **một stage** — và nó phải là **stage ĐẦU TIÊN** trong pipeline. Nhiệm vụ của nó: chạy thuật toán **ANN** để tìm nhanh những vector gần câu hỏi nhất.

> **ANN** (viết tắt của **Approximate Nearest Neighbor** — "hàng xóm gần nhất *gần đúng*") là **một thuật toán tìm vector gần nhất một cách nhanh nhưng chỉ *gần đúng*.** "Gần đúng" nghe có vẻ tệ, nhưng đây là đánh đổi cực kỳ đáng giá: thay vì so sánh câu hỏi với *cả tỷ* vector (chậm kinh khủng), ANN dùng mẹo để chỉ xét một phần nhỏ và vẫn tìm ra *gần như* đúng top đầu, nhanh gấp hàng nghìn lần. Ta sẽ mổ xẻ nó (thuật toán HNSW) ở Phần 3.

```python
q_vec = embed("a light laptop with great battery")   # BƯỚC QUAN TRỌNG: embed câu hỏi bằng CÙNG model

results = col.aggregate([                    # bắt đầu một aggregation pipeline
    {"$vectorSearch": {                      # STAGE 1: tìm theo vector
        "index": "vector_index",             # dùng index đã tạo ở Bước 3
        "path": "embedding",                 # tìm trong field "embedding"
        "queryVector": q_vec,                # vector của câu hỏi
        "numCandidates": 100,                # số ứng viên ANN sẽ cân nhắc (recall vs tốc độ — Phần 3)
        "limit": 5                           # trả về 5 kết quả tốt nhất
    }},
    {"$project": {                           # STAGE 2: "gọt" — chỉ giữ lại field cần thiết
        "name": 1, "description": 1, "_id": 0,
        "score": {"$meta": "vectorSearchScore"}   # lôi điểm similarity ra để xem
    }}
])
```

Vài chỗ đáng làm rõ trong đoạn trên:

- **`$project`** là một stage khác, nghĩa là "chọn giữ / bỏ field nào". Ghi `"name": 1` = giữ field name; `"_id": 0` = bỏ field `_id` (mã định danh tự động của MongoDB) cho gọn.
- **`$meta: "vectorSearchScore"`** là cách lôi ra **điểm similarity** mà Atlas chấm cho mỗi kết quả (con số 0.995, 0.303... như ta tính tay ở Phần 1). `$meta` nghĩa là "lấy dữ liệu *bên lề*" — điểm số không nằm trong document gốc mà do phép tìm kiếm sinh ra.

> 🧩 **[Ngoài bài gốc] — Một điểm bài giảng gốc nói CHƯA CHÍNH XÁC, cần đính chính:** nhiều tài liệu (kể cả video gốc) hay nói gộp kiểu *"cosine dựa trên ANN"* làm người học tưởng ANN và cosine là một. **Không phải.** Chúng là **hai thứ khác nhau, ở hai tầng khác nhau:**
> - **ANN là *thuật toán tìm*** — nó quyết định *"tìm nhanh bằng cách nào"* (đi tắt qua kho vector ra sao để khỏi quét hết).
> - **Cosine là *metric đo*** — nó quyết định *"đo độ giống giữa hai vector thế nào"* (bằng góc, bằng khoảng cách...).
> Nói cách khác: ANN dùng để *chọn ra một nhúm ứng viên tiềm năng cho nhanh*, rồi cosine dùng để *chấm điểm* các ứng viên đó. Trộn lẫn hai khái niệm này là một trong những câu bẫy phỏng vấn kinh điển.

## Bước 5 — Filtering (Lọc — dùng pre-filter)

Thường bạn không chỉ muốn "món gần ý nhất", mà "món gần ý nhất **mà còn thoả điều kiện** — ví dụ là laptop, giá dưới 2000 đô". Việc kèm điều kiện lọc theo **metadata** gọi là filtering. (**Metadata** — "dữ liệu mô tả" — là những field thông thường không phải vector: giá, danh mục, tồn kho...)

Cách làm đúng là đặt điều kiện lọc **ngay bên trong** `$vectorSearch`. Kiểu này gọi là **pre-filter** (lọc *trước/trong khi* tìm):

```python
results = col.aggregate([
    {"$vectorSearch": {
        "index": "vector_index", "path": "embedding",
        "queryVector": q_vec, "numCandidates": 150, "limit": 5,
        "filter": {                       # PRE-FILTER: chỉ xét laptop giá < 2000
            "category": {"$eq": "laptop"},   # $eq = "bằng" (equals)
            "price": {"$lt": 2000}           # $lt = "nhỏ hơn" (less than)
        }
    }},
    {"$project": {"name": 1, "price": 1, "_id": 0,
                  "score": {"$meta": "vectorSearchScore"}}}
])
```

Vì sao phải là **pre-filter** chứ không phải **post-filter**? Đây là điểm tinh tế nhưng cực kỳ quan trọng, hãy đọc chậm.

- **Pre-filter** = áp điều kiện lọc **ngay khi** thuật toán ANN đang chọn ứng viên. ANN chỉ xét những vector đã thoả điều kiện (laptop, <2000). Kết quả: vừa nhanh, vừa đủ.
- **Post-filter** = để ANN chọn xong top-5 rồi mới lọc *sau* bằng một stage `$match` (stage "lọc theo điều kiện" thông thường). Vấn đề: nếu cả 5 món ANN chọn ra *đều không phải laptop*, thì sau khi lọc bạn còn lại... **0 kết quả** — dù trong kho thừa laptop! Vì ANN đã "chốt sổ" top-5 trước khi biết đến điều kiện lọc của bạn.

> 🧩 **Ví von cho dễ nhớ:** pre-filter giống như **lọc ứng viên trước khi phỏng vấn** (chỉ mời người đủ tiêu chí vào phòng). Post-filter giống như **phỏng vấn xong 5 người rồi mới phát hiện chả ai đủ tiêu chí** — mất công vô ích và có khi tuyển hụt. Luôn ưu tiên pre-filter, và **nhớ khai field lọc là `type: filter` trong index ở Bước 3**, nếu không pre-filter sẽ không chạy.

## 2.6. 🧪 LAB END-TO-END (copy vào là chạy được)

Đây là bài lab hoàn chỉnh, gộp cả 5 bước, để bạn chạy thử thật. Yêu cầu: một cụm Atlas (gói miễn phí M0 là đủ) và một `OPENAI_API_KEY`.

```python
"""
Lab: News Finder — tìm bài báo "giống về ý nghĩa" trên MongoDB Atlas.
Chuẩn bị:  pip install pymongo openai
Đặt sẵn 2 biến môi trường: MONGO_URI (chuỗi kết nối Atlas) và OPENAI_API_KEY.
"""
import os, time
from pymongo import MongoClient
from pymongo.operations import SearchIndexModel
from openai import OpenAI

oa = OpenAI()
client = MongoClient(os.environ["MONGO_URI"])   # đọc chuỗi kết nối từ biến môi trường
col = client["demo"]["news"]                    # database "demo", collection "news"

def embed(text: str) -> list[float]:            # hàm sinh embedding — DÙNG CHUNG cho cả data & query
    return oa.embeddings.create(model="text-embedding-3-small",
                                input=text).data[0].embedding

# --- Bước 1 + 2: chuẩn bị dữ liệu và sinh embedding cho từng bài ---
articles = [
    {"title": "Central bank raises interest rates",      "topic": "finance"},
    {"title": "New AI model beats humans at coding",     "topic": "tech"},
    {"title": "Stock markets fall after inflation data", "topic": "finance"},
    {"title": "Startup launches open-source LLM",        "topic": "tech"},
]
for a in articles:
    a["embedding"] = embed(a["title"])   # biến tiêu đề thành vector
col.delete_many({})                      # xoá dữ liệu cũ cho sạch (để chạy lại được nhiều lần)
col.insert_many(articles)                # chèn dữ liệu mới

# --- Bước 3: tạo vector index (chỉ tạo nếu chưa có — gọi là "idempotent") ---
existing = [i["name"] for i in col.list_search_indexes()]   # danh sách index đang có
if "vector_index" not in existing:
    col.create_search_index(SearchIndexModel(
        name="vector_index", type="vectorSearch",
        definition={"fields": [
            {"type": "vector", "path": "embedding",
             "numDimensions": 1536, "similarity": "cosine"},
            {"type": "filter", "path": "topic"},   # khai "topic" để pre-filter
        ]}
    ))
    print("Đang build index... (Atlas cần ~1 phút)")
    time.sleep(60)   # tạm ngủ 60s chờ build. Thực tế nên POLL trạng thái index thay vì ngủ cứng.

# --- Bước 4 + 5: truy vấn + pre-filter ---
q_vec = embed("markets react to economic news")   # embed câu hỏi bằng CÙNG model
pipeline = [
    {"$vectorSearch": {
        "index": "vector_index", "path": "embedding",
        "queryVector": q_vec, "numCandidates": 50, "limit": 3,
        "filter": {"topic": {"$eq": "finance"}}   # chỉ lấy tin tài chính
    }},
    {"$project": {"title": 1, "topic": 1, "_id": 0,
                  "score": {"$meta": "vectorSearchScore"}}}
]
for r in col.aggregate(pipeline):
    print(f"{r['score']:.3f}  {r['title']}")
# Kỳ vọng: 2 bài "finance" nổi lên đầu; bài AI/coding bị filter loại dù nội dung cũng "hot".
```

Chạy xong bạn sẽ thấy hai bài tài chính đứng đầu với điểm cao, và — điều thú vị — câu hỏi *"markets react to economic news"* **không chứa chữ nào** trùng với tiêu đề *"Central bank raises interest rates"*, nhưng vẫn khớp, vì chúng gần nhau về *ý nghĩa*. Đó là vector search làm việc.

## 2.7. ⚠️ Ba lỗi thường gặp (và cách tránh)

1. **`numDimensions` không khớp model.** Bạn khai 768 nhưng model ra 1536 → tạo index lỗi hoặc kết quả sai bét. *Cách tránh: luôn tra số chiều của model rồi khai đúng.*
2. **Query khi index chưa build xong.** Sau khi ra lệnh tạo index, Atlas cần thời gian "xây" nó. Query ngay lập tức sẽ ra 0 kết quả một cách khó hiểu. *Cách tránh: chờ trạng thái index chuyển sang `READY` (poll trạng thái) rồi mới query, thay vì đoán mò.*
3. **Dùng post-filter thay vì pre-filter.** Dễ ra 0 kết quả và chậm. *Cách tránh: khai `type: filter` trong index và đặt điều kiện lọc *bên trong* `$vectorSearch`.*

## 2.8. ✅ Self-check Intermediate

1. **Vì sao query và data phải dùng cùng embedding model? Nếu không thì điều gì xảy ra, và tệ ở chỗ nào?**
   *Gợi ý: khác model = khác "bản đồ" → kết quả rác; tệ nhất là KHÔNG báo lỗi (lỗi im lặng).*
2. **`numDimensions` trong định nghĩa index liên quan gì tới model bạn chọn?**
   *Gợi ý: phải bằng đúng số chiều model xuất ra (3-small = 1536).*
3. **Pre-filter khác post-filter ở đâu, và tại sao pre-filter thường tốt hơn?**
   *Gợi ý: pre-filter lọc trong lúc ANN chọn (nhanh, không hụt); post-filter lọc sau khi ANN đã chốt top-k (dễ trả rỗng).*

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu) — Nhìn xuống bên dưới bề mặt

> Ở phần này ta mổ ruột: thuật toán bên trong `$vectorSearch`, các tham số điều khiển, phần toán của cách đo độ giống, và kỹ thuật nén để chạy ở quy mô lớn.

Trước hết, một khái niệm sẽ xuất hiện liên tục: **trade-off**.

> **Trade-off** (nghĩa đen "sự đánh đổi") là tình huống bạn **không thể được tất cả cùng lúc — muốn hơn cái này thì phải chịu kém cái kia.** Ví dụ nhanh hơn thì thường kém chính xác hơn; tốn ít RAM hơn thì thường tìm kém chuẩn hơn. Cả phần Advanced và Staff xoay quanh việc *chọn đánh đổi nào cho đúng hoàn cảnh*.

## 3.1. Bên dưới `$vectorSearch`: thuật toán HNSW

Khi bạn gọi `$vectorSearch`, Atlas dùng một thuật toán ANN tên là **HNSW**.

> **HNSW** (viết tắt của **Hierarchical Navigable Small World** — "thế giới nhỏ có thể điều hướng, phân tầng") là **một cách sắp xếp các vector thành một mạng lưới (graph) nhiều tầng để tìm hàng xóm gần nhất cực nhanh.** **Graph** ở đây nghĩa là "đồ thị" — một tập các điểm (mỗi vector là một điểm) nối với nhau bằng các đường (mỗi vector nối tới vài hàng xóm gần nó).

Cách nó chạy, hình dung nôm na: tưởng tượng bạn cần tìm một căn nhà trong thành phố. HNSW xây nhiều *tầng bản đồ*. Tầng trên cùng chỉ có vài điểm mốc lớn (như "quận"), thưa thớt nên nhảy rất xa mỗi bước. Bạn nhảy giữa các quận cho tới khi tới gần khu vực đúng, rồi *tụt xuống* tầng chi tiết hơn ("phường"), rồi tầng chi tiết nhất ("từng con hẻm") để chốt căn nhà. Nhờ đi từ thô đến mịn như vậy, bạn tới đích sau rất ít bước — thay vì gõ cửa từng nhà.

Cách đi "luôn bước tới hàng xóm gần đích nhất ở mỗi tầng" gọi là **greedy traversal** ("duyệt tham lam" — mỗi bước cứ chọn cái tốt nhất trước mắt).

Về **độ phức tạp**: HNSW cho thời gian tìm kiếm khoảng **O(log N)**, còn quét toàn bộ ("brute-force") là **O(N)**.

> **Big-O** (ký hiệu O(...)) là **cách nhà lập trình mô tả "công việc phình to ra sao khi dữ liệu phình to".** `O(N)` nghĩa là nếu dữ liệu tăng gấp đôi thì công việc cũng tăng gấp đôi (tuyến tính). `O(log N)` nghĩa là dữ liệu tăng *gấp đôi* thì công việc chỉ tăng *thêm một chút xíu* — cực kỳ tốt khi N lớn. Với 1 tỷ vector, `log N` chỉ khoảng 30, còn `N` là 1 tỷ. Đó là lý do HNSW nhanh đến kinh ngạc.

Hai tham số điều khiển HNSW cần biết cho Atlas:

- **`numCandidates`** (điều chỉnh *lúc query*): số điểm trên graph mà HNSW sẽ ghé thăm khi tìm. Càng lớn → càng có khả năng tìm ra đúng top thật (recall cao) nhưng càng chậm. Quy tắc ngón tay cái: `numCandidates ≈ 10–20 × limit`. Muốn 5 kết quả thì đặt khoảng 50–100.
- **`m`** và **`efConstruction`** (điều chỉnh *lúc xây index*): `m` là số hàng xóm mỗi điểm được nối tới; `efConstruction` là độ "kỹ càng" khi xây. Production hay dùng `m=32, efConstruction=200`. Chất lượng tìm kiếm thường bão hoà quanh `m≈32`, tăng thêm ít lợi mà tốn RAM.

Ở đây xuất hiện thuật ngữ **recall** — phải giải thích vì nó là thước đo chất lượng cốt lõi.

> **Recall** (nghĩa đen "sự nhớ lại / thu hồi") là **tỉ lệ phần trăm kết quả *đúng thật* mà thuật toán gần đúng tìm ra được.** Cụ thể: nếu top-5 đúng tuyệt đối gồm {A,B,C,D,E}, mà ANN chỉ tìm ra {A,B,C,D,X}, thì nó bắt được 4/5 → recall = 80%. **Ground truth** ("chân lý gốc") là tập kết quả đúng tuyệt đối để đối chiếu — thường tính bằng cách quét brute-force. Tăng `numCandidates` → recall tăng → nhưng chậm hơn. Đây chính là trade-off *tốc độ ↔ độ chính xác*.

## 3.2. ANN vs ENN vs Flat trong Atlas 🧩

Không phải lúc nào "gần đúng cho nhanh" cũng là lựa chọn tốt nhất. Atlas cho ba chế độ:

| Chế độ | Cơ chế | Khi nào dùng |
|---|---|---|
| **ANN (HNSW)** | Gần đúng, ~O(log N), mặc định | Đa số trường hợp: N lớn, cần độ trễ thấp |
| **ENN (exact)** | Quét *chính xác 100%*, bật bằng `exact: true` | N nhỏ (≤ ~10k) hoặc sau khi filter đã cắt còn rất ít; cần recall tuyệt đối |
| **Flat index** | Quét vét cạn, khai `indexingMethod: "flat"` | Đa-tenant với filter cực chặt (mỗi tenant chỉ vài nghìn vector) — HNSW xuống cấp ở tình huống này |

> **ENN** (viết tắt **Exact Nearest Neighbor** — "hàng xóm gần nhất *chính xác*") thì ngược với ANN: nó **so câu hỏi với TẤT CẢ vector**, đảm bảo tìm ra đúng top thật (recall = 100%), đổi lại chậm hơn khi N lớn. Nhưng nếu N nhỏ, chênh lệch tốc độ không đáng kể, nên ENN là lựa chọn ngon vì khỏi lo sai.

```python
# ENN: chính xác tuyệt đối, hợp với tập nhỏ hoặc sau filter chặt
{"$vectorSearch": {"index": "vector_index", "path": "embedding",
                   "queryVector": q_vec, "exact": True, "limit": 50}}
```

## 3.3. Metric — chọn đúng cách đo độ giống (phần toán)

Có ba cách đo độ giống ("metric"). Chọn sai là một **lỗi im lặng**: không crash, chỉ khiến kết quả tệ đi mà không ai hay.

**Cosine similarity** — đo **góc** giữa hai vector, bỏ qua độ dài của chúng.
```
cosine(A, B) = (A · B) / (‖A‖ · ‖B‖)   ∈ [-1, 1]
```
Trong đó `A · B` là dot product, `‖A‖` là độ dài (norm). Vì chia cho độ dài nên cosine chỉ quan tâm *hướng*, không quan tâm *độ dài mũi tên*. Đây là lựa chọn **mặc định và an toàn nhất** cho embedding văn bản (NLP).

**dotProduct** — chỉ lấy `A · B`, **không chia cho độ dài**. Nhanh hơn cosine một chút. NHƯNG chỉ cho kết quả đúng **nếu mọi vector đã được normalize** về độ dài 1.

> **Normalize** (chuẩn hoá) một vector nghĩa là **chia nó cho chính độ dài của nó**, để độ dài mới bằng đúng 1 — giữ nguyên hướng, chỉ co/giãn độ dài. Khi mọi vector đều dài 1, thì dotProduct và cosine cho kết quả giống hệt nhau. Nếu vector *chưa* normalize mà bạn lại chọn dotProduct, những vector "dài" hơn sẽ được điểm cao một cách bất công → recall tụt mà **không báo lỗi**.

**euclidean (còn gọi L2)** — đo **khoảng cách đường chim bay** giữa hai điểm đầu mút. Gần nhau về khoảng cách = giống nhau. Hợp với một số loại embedding ảnh.

> **Quy tắc:** chọn metric phải **khớp với cách model được huấn luyện.** Model NLP thường huấn luyện theo cosine → chọn cosine. Đây là chỗ **khó thật sự** vì chọn sai *không làm chương trình chết*, nó chỉ âm thầm trả kết quả kém hơn — loại lỗi khó phát hiện nhất.

## 3.4. Quantization — nén vector 🧩 [cực quan trọng để scale]

Một vector `float32` 1536 chiều chiếm **6.1 KB**. (**float32** là kiểu số thực dùng 32 bit = 4 byte mỗi số; 1536 × 4 byte ≈ 6.1 KB.) Nghe nhỏ, nhưng nhân với **một tỷ** vector là ~6.1 TB — và tệ hơn, HNSW cần giữ phần lớn chỗ đó **trong RAM** để tìm nhanh. RAM đắt và có hạn, nên đây là **nút thắt cổ chai (bottleneck)** lớn nhất khi scale.

Giải pháp là **quantization** — "lượng tử hoá", nói nôm na là **nén vector lại bằng cách dùng số thô hơn**:

- **Scalar quantization (int8):** đổi mỗi số từ float32 (4 byte) sang int8 (1 byte, giá trị nguyên trong khoảng nhỏ). Giảm RAM ~**75%**, mà recall gần như giữ nguyên.
- **Binary quantization (int1):** ép mỗi chiều xuống chỉ còn 1 bit (0 hoặc 1). Giảm RAM tới ~**97%**! Đánh đổi độ chính xác nhiều hơn, nhưng Atlas có cơ chế **rescoring** (chấm điểm lại): dùng bản nén để lọc thô ra một nhúm ứng viên thật nhanh, rồi dùng bản gốc chính xác để chấm lại nhúm nhỏ đó → gần như bù lại được độ chính xác đã mất.

```json
{ "type": "vector", "path": "embedding", "numDimensions": 1536,
  "similarity": "cosine", "quantization": "scalar" }
```

> 🧩 **Ví von:** quantization giống như **nén ảnh sang JPEG** — bạn mất một chút chi tiết mà mắt thường khó thấy, đổi lại file nhỏ đi rất nhiều. Với vector cũng vậy: mất chút độ chính xác đổi lấy tiết kiệm RAM khổng lồ. Ở quy mô lớn, đây gần như là *bắt buộc*.

## 3.5. Hybrid search — kết hợp ngữ nghĩa + từ khoá

Vector search giỏi *ý nghĩa*, nhưng lại **dở với những chuỗi cần khớp CHÍNH XÁC** — mã sản phẩm (SKU), tên riêng, mã lỗi. Ví dụ tìm "iPhone SKU A2342", vector có thể trả về "điện thoại Apple na ná" mà bỏ lỡ đúng mã đó.

> **SKU** (viết tắt **Stock Keeping Unit**) là **mã định danh riêng của một mặt hàng cụ thể trong kho** — như số căn cước của sản phẩm.

Giải pháp là **hybrid search** ("tìm kiếm lai") — kết hợp `$vectorSearch` (ngữ nghĩa) với `$search` (tìm toàn văn theo từ khoá, dựa trên thuật toán tính điểm cổ điển tên **BM25**), rồi **hợp nhất điểm** của hai bên. Cách hợp nhất phổ biến là **RRF**.

> **RRF** (viết tắt **Reciprocal Rank Fusion** — "hợp nhất theo nghịch đảo thứ hạng") là **một công thức trộn hai bảng xếp hạng thành một.** Ý tưởng: một tài liệu đứng cao ở *cả hai* bảng (cả ngữ nghĩa lẫn từ khoá) sẽ được đẩy lên đầu bảng chung. Nó cho điểm theo *nghịch đảo thứ hạng* (đứng thứ 1 được nhiều điểm, thứ 10 ít điểm) rồi cộng lại.

Trong thực tế production, hybrid search thường cho kết quả **tốt nhất**, vì nó vừa bắt được ý nghĩa vừa không bỏ lỡ chuỗi khớp chính xác.

> 🧩 **[Ngoài bài gốc] — Reranking:** Atlas nay có thêm **Native Reranking** (đang public preview, dùng model Voyage AI), chạy thẳng trong aggregation pipeline. **Reranker** ("bộ xếp hạng lại") là một model đọc *đồng thời* câu hỏi và từng kết quả ứng viên rồi chấm điểm lại chính xác hơn — khác với embedding (chấm câu hỏi và tài liệu *riêng rẽ*). MongoDB công bố nó cải thiện chất lượng truy hồi tới ~30%. Quy trình mạnh nhất hiện nay thường là: vector search lấy ~100 ứng viên → reranker chấm lại → giữ top 5–10.

## 3.6. Code nâng cao — tự đo recall của ANN so với brute-force

Muốn biết ANN của mình có "đủ tốt" không, ta tự đo recall bằng cách so với kết quả brute-force (chính xác):

```python
import numpy as np   # thư viện tính toán số học nhanh

def cosine(a, b):    # tự viết hàm cosine để tính "chân lý gốc"
    a, b = np.array(a), np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# 1) Tính top-5 CHÍNH XÁC bằng cách quét toàn bộ (đây là ground truth)
all_docs = list(col.find({}, {"embedding": 1, "title": 1}))   # lấy hết vector về máy
exact = sorted(all_docs,
               key=lambda d: cosine(q_vec, d["embedding"]),
               reverse=True)[:5]                                # xếp giảm dần, lấy 5 đầu
exact_ids = {d["_id"] for d in exact}                          # tập id đúng thật

# 2) Lấy top-5 từ ANN của Atlas
ann = list(col.aggregate([
    {"$vectorSearch": {"index": "vector_index", "path": "embedding",
                       "queryVector": q_vec, "numCandidates": 100, "limit": 5}},
    {"$project": {"_id": 1}}
]))
ann_ids = {d["_id"] for d in ann}

# 3) Recall = số món ANN bắt trúng / số món đúng thật
recall = len(exact_ids & ann_ids) / len(exact_ids)   # & = giao hai tập hợp
print(f"recall@5 = {recall:.2f}")   # tăng numCandidates thì recall sẽ tăng
```

Chạy thử với nhiều mức `numCandidates` khác nhau, bạn sẽ *thấy tận mắt* trade-off tốc độ ↔ recall: số càng cao, recall càng gần 1.00 nhưng query càng chậm.

## 3.7. ⚠️ Edge case (các trường hợp biên)

> **Edge case** (nghĩa đen "trường hợp ở rìa/biên") là **những tình huống hiếm, cực đoan, nằm ngoài kịch bản thông thường** — nhưng nếu không lường trước thì hệ thống hỏng đúng lúc bạn không ngờ.

- **Filter cực chặt + HNSW:** khi điều kiện lọc cắt kho xuống chỉ còn vài nghìn vector, HNSW **xuống cấp** (cấu trúc graph thưa thớt trong vùng bị lọc khiến nó lạc đường). → Chuyển sang ENN hoặc Flat index cho tình huống này.
- **Cập nhật embedding thường xuyên:** mỗi lần đổi vector, index HNSW phải xây lại một phần — tốn kém. → Thiết kế sao cho vector ít phải đổi.
- **Đổi embedding model:** như đã cảnh báo, **toàn bộ index cũ trở thành rác** (vì đó là "bản đồ" khác). → Phải re-embed lại toàn bộ dữ liệu, và làm **versioning** (đánh phiên bản) để chuyển đổi có kế hoạch, không đứt gãy dịch vụ.
- **Vector rỗng hoặc sai số chiều:** một document lỡ có `embedding = null` hoặc sai chiều → validate (kiểm tra) *trước khi* chèn vào DB.

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống & lãnh đạo kỹ thuật)

> Đây là phần phân biệt **senior** với **staff**. Senior giải đúng bài toán được giao; staff quyết *có nên giải theo cách này không*, ở quy mô lớn thì hỏng chỗ nào, tốn bao nhiêu tiền, và giải thích cho sếp không rành kỹ thuật ra sao.

## 4.1. Scale trên Atlas: Search Nodes + quantization

Trước hết, làm rõ hai khái niệm scale:

> **Scale dọc (vertical)** = làm cho *một máy* mạnh hơn (thêm RAM, thêm CPU). Có giới hạn — một máy chỉ to được đến một mức. **Scale ngang (horizontal)** = thêm *nhiều máy* chạy song song và chia việc cho chúng. Đây là cách xử lý dữ liệu khổng lồ.

**Nút thắt cổ chai khi scale vector search chính là RAM** để giữ graph HNSW. Một tỷ vector 1536 chiều ≈ 6.1 TB dữ liệu thô + phần graph → **không khả thi** nếu không nén. Ba đòn bẩy để giải quyết:

- **Đòn bẩy 1 — Quantization:** binary int1 kéo 6.1 TB xuống còn ~180 GB. Đây là kỹ thuật *bắt buộc phải biết* ở tầm staff — nó là khác biệt giữa "chạy được" và "phá sản vì tiền RAM".
- **Đòn bẩy 2 — Search Nodes (đã GA — *generally available*, tức phát hành chính thức):** đây là các **máy chủ RIÊNG chỉ lo việc tìm kiếm**, tách khỏi cụm database chính. Vì sao quan trọng? Vì database chính đang bận phục vụ **OLTP** — **Online Transaction Processing**, tức các giao dịch đời thường như đặt hàng, cập nhật giỏ hàng, thanh toán. Nếu vector search chạy chung, nó "giành" tài nguyên với các giao dịch này, làm cả hai chậm. Tách Search Nodes ra giúp **cách ly workload** (khối lượng công việc), giảm độ trễ tới ~60% và cho phép tăng giảm sức mạnh tìm kiếm độc lập, không đụng tới cụm chính.
- **Đòn bẩy 3 — Sharding (phân mảnh):** chia vector ra nhiều **shard** (mảnh) trên nhiều máy. Khi query, hệ thống **fan-out** — bắn câu hỏi tới *tất cả* các shard cùng lúc, rồi gom top-k của từng shard lại và trộn ra top-k chung.

## 4.2. Khi nào NÊN / KHÔNG NÊN dùng Atlas Vector Search

Đây là loại quyết định kiến trúc điển hình của staff. Không có câu trả lời "luôn đúng"; có trade-off.

**NÊN dùng Atlas khi:** bạn *đã* dùng MongoDB cho operational data. Khi đó vector + data + filter nằm trong **một query, một hệ thống** — không phải nuôi và đồng bộ một vector DB riêng (vốn là nguồn gốc của data drift). Bạn cũng được hybrid search và bảo mật (như **Queryable Encryption** — khả năng mã hoá dữ liệu mà *vẫn truy vấn được* trên đó) ngay trên cùng vector.

**KHÔNG NÊN (nên cân nhắc DB chuyên dụng) khi:**
- Bạn có **chục tỷ vector** và yêu cầu độ trễ/recall khắt khe nhất → các DB chuyên biệt như **Milvus / Pinecone / Qdrant** được tối ưu ANN sâu hơn.
- Bạn *chỉ* cần vector search thuần, không có dữ liệu quan hệ đi kèm → dùng một DB "béo" như Mongo cho một việc nhỏ là lãng phí.
- Team bạn đã ở Postgres và N vừa phải → **pgvector** (tiện mở rộng vector cho PostgreSQL) rẻ và đủ dùng.

| | MongoDB Atlas | Pinecone/Milvus/Qdrant | pgvector |
|---|---|---|---|
| Vector nằm cạnh operational data | ✅ cùng chỗ | ❌ tách riêng | ✅ cùng chỗ |
| Tối ưu ANN chuyên sâu | Tốt | ✅ Tốt nhất | Khá |
| Phải vận hành thêm hệ thống riêng | Không | Có | Không |
| Hợp nhất khi | Đã dùng Mongo, cần filter + hybrid | Vector-first, scale cực lớn | Team Postgres, N vừa |

## 4.3. Chi phí, độ trễ, độ tin cậy, giám sát

Bốn khía cạnh vận hành staff phải nắm:

- **Cost (chi phí):** hai khoản chính là RAM (để giữ HNSW) và compute để sinh embedding. Cắt bằng: quantization (giảm RAM), cache lại embedding của các câu hỏi hay lặp, và **batch** embedding (gộp nhiều câu gọi model một lần thay vì gọi lẻ).
- **Latency (độ trễ):** một truy vấn RAG tiêu tốn thời gian ở nhiều chặng — embed câu hỏi (~30–80ms) + `$vectorSearch` (~10–50ms) + gọi LLM sinh câu trả lời (vài trăm ms đến vài giây). Điều staff phải nhớ: **đo bằng p99, không phải trung bình**.

> **p50 / p95 / p99** là các mốc **phân vị (percentile)** của độ trễ. **p99 = 99% số request nhanh hơn con số này** (chỉ 1% chậm hơn). Vì sao quan trọng hơn trung bình? Vì trung bình che giấu những cú lag hiếm nhưng chết người — chính cái 1% chậm nhất mới là thứ làm người dùng bực và bỏ đi. **QPS** (Queries Per Second — số truy vấn mỗi giây) là thước đo tải: hệ chịu được bao nhiêu query đồng thời.

- **Reliability & failure modes (độ tin cậy & các kiểu hỏng):** đổi embedding model → index cũ thành rác; index build thất bại → cần **fallback** (phương án dự phòng) sang keyword search để đỡ trắng màn hình; filter quá chặt → recall HNSW rớt.
- **Monitoring (giám sát):** theo dõi định kỳ recall (đo offline với ground truth), p95/p99, mức RAM của index, tỉ lệ query trả 0 kết quả, trạng thái build index, và **drift** phân phối embedding (dữ liệu thực tế dần lệch khỏi lúc train model).

## 4.4. Ảnh hưởng tổ chức

Staff không chỉ code — họ *giải thích và ra quyết định có hệ quả tiền bạc*.

**Giải thích cho người không rành kỹ thuật (stakeholder):** đừng nói *"chúng ta chạy HNSW trên embedding 1536 chiều với cosine"*. Hãy nói: *"Thay vì bắt khách gõ đúng từ, hệ thống hiểu **ý** họ — như một nhân viên hiểu 'tôi cần laptop nhẹ, pin trâu' và chỉ đúng sản phẩm, kể cả khi khách đưa ảnh thay vì chữ."* Gắn với **kết quả kinh doanh** (tỉ lệ chuyển đổi, khách hài lòng), không phải thuật ngữ.

**Chi phí ẩn phải nêu *trước* deadline:** chi phí gọi embedding model, chi phí pipeline re-embed khi đổi model, và kỹ năng mới team phải học (đo recall, tuning). Đặc biệt, quyết định **Atlas vs vector DB riêng** không phải chỉ là quyết định kỹ thuật — nó là quyết định **kiến trúc + ngân sách + nhân sự vận hành**. Nhìn thấy được cả ba chiều đó chính là thứ phân biệt staff với senior.

## 4.5. 📐 Câu hỏi system design mẫu + hướng trả lời staff

> **"Thiết kế tính năng 'tìm sản phẩm giống nhau bằng ảnh' cho 200 triệu sản phẩm trên MongoDB Atlas, với p99 < 100ms."**

Khung trả lời staff gồm 5 bước — **clarify → thiết kế → scale → trade-off**:

1. **Clarify (làm rõ trước khi vẽ):** QPS bao nhiêu? Recall chấp nhận được là 95% hay 99%? Ảnh sản phẩm có cập nhật thường xuyên không? Có cần lọc theo giá/kho/danh mục không? *(Hỏi trước khi thiết kế là dấu hiệu của staff — không lao vào giải sai bài.)*
2. **Pipeline dữ liệu:** ảnh → đưa qua một **image embedding model** (ví dụ **CLIP** — một model của OpenAI học chung không gian cho *cả ảnh lẫn chữ*, nên có thể embed ảnh và text về cùng "bản đồ") → ra vector 512–768 chiều → nhét vào document sản phẩm (Bước 1–2). Ảnh câu hỏi phải đi qua **cùng model**.
3. **Index + filter:** vector index với `similarity: cosine`; khai `category / price / inStock` là `type: filter` để **pre-filter** (Bước 3+5). Đặt `numCandidates ≈ 200` để đạt recall ~97%.
4. **Scale:** 200 triệu × ~3KB ≈ 600GB → dùng **scalar quantization** để vừa RAM; bật **Search Nodes** tách khỏi OLTP; **shard** nếu cần; cache embedding của các ảnh câu hỏi phổ biến.
5. **Trade-off & failure:** chọn recall 97% để đạt p99 100ms (với gợi ý sản phẩm, sai lệch 3% người dùng chịu được); **fallback** sang duyệt-the-danh-mục khi service vector lỗi; versioning embedding để re-index dần. Nói thẳng cái đánh đổi: *"tôi đổi 3% recall lấy p99 100ms, và giữ vector cạnh operational data để lọc giá/kho **trong cùng một query** thay vì đồng bộ sang vector DB riêng."*

Điểm ăn tiền của một câu trả lời staff: **có con số cụ thể + đánh đổi có chủ đích**, và biết tận dụng lợi thế riêng của Atlas (vector nằm cạnh data → pre-filter + hybrid trong một query).

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN (Interview Cheatsheet)

## 5.1. Keywords bắt buộc nhớ

| Keyword | Định nghĩa 1 dòng |
|---|---|
| **Vector / embedding** | Dãy số biểu diễn *ý nghĩa* của một item; giống nhau → gần nhau. |
| **Dimension** | Mỗi chiều = một đặc trưng trừu tượng; số chiều do model quyết định. |
| **Embedding model** | Model biến data → vector (OpenAI 3-small/large, Hugging Face, Voyage 4). |
| **`$vectorSearch`** | Stage đầu của aggregation pipeline, chạy ANN/ENN để tìm vector gần. |
| **Aggregation pipeline** | Dây chuyền xử lý dữ liệu qua nhiều stage nối tiếp. |
| **ANN** | Approximate Nearest Neighbor — tìm nhanh, gần đúng, ~O(log N). |
| **ENN / `exact:true`** | Exact NN — chính xác 100%, dùng cho N nhỏ / sau filter chặt. |
| **HNSW** | Graph nhiều tầng, thuật toán ANN mặc định của Atlas. |
| **Cosine similarity** | Metric đo độ giống theo **hướng** của 2 vector, ∈ [-1, 1]. |
| **dotProduct / euclidean** | Metric khác; dotProduct chỉ đúng nếu vector đã normalize. |
| **numCandidates** | Số ứng viên ANN duyệt; cao → recall cao, chậm hơn (~10–20×limit). |
| **numDimensions** | Số chiều khai trong index; PHẢI khớp model. |
| **Pre-filter (`filter`)** | Lọc metadata *trong* `$vectorSearch`; cần khai `type: filter`. |
| **`vectorSearchScore`** | `$meta` để lấy điểm similarity của kết quả. |
| **Quantization** | Nén vector (scalar int8 ~-75% RAM; binary int1 ~-97% + rescoring). |
| **Search Nodes** | Node riêng cách ly workload vector search, scale độc lập. |
| **Hybrid search** | Kết hợp `$vectorSearch` (ngữ nghĩa) + `$search` (từ khoá), trộn bằng RRF. |
| **RAG** | Retrieval-Augmented Generation — vector search cấp ngữ cảnh cho LLM. |
| **Recall** | % kết quả đúng mà ANN tìm được so với exact. |
| **Reranker** | Model chấm lại ứng viên đọc *cùng lúc* query + tài liệu (Voyage, native). |

## 5.2. Core concepts (nếu chỉ được nhớ mười điều)

1. Vector search tìm theo **ý nghĩa/đặc trưng**, không theo từ khoá — "tìm cái không tả được bằng lời".
2. **5 bước:** data model → embeddings → vector index → `$vectorSearch` query → filtering.
3. Query & data **phải cùng một embedding model**; `numDimensions` khớp model.
4. `$vectorSearch` là **một stage** trong aggregation pipeline, chạy **ANN (HNSW)**; **cosine** là metric. **ANN ≠ cosine.**
5. `numCandidates` cao → recall cao, chậm hơn (~10–20×limit); N nhỏ hoặc filter chặt → dùng ENN/Flat.
6. **Pre-filter** (khai `type:filter`) tốt hơn post-filter: nhanh hơn và tránh trả 0 kết quả.
7. Lợi thế cốt lõi của Atlas: **vector nằm cạnh operational data** → filter + hybrid trong một query, khỏi vector DB riêng.
8. Scale = **nút thắt RAM** → **quantization** (int8/int1) + **Search Nodes** + sharding.
9. Đổi embedding model = index cũ thành rác → versioning + re-embed có kế hoạch.
10. Chọn metric sai (dotProduct khi chưa normalize) = **lỗi im lặng**, recall tụt mà không báo.

## 5.3. Mental models / analogy

- **"Trợ lý mua sắm hiểu ý":** mô tả lờ mờ / đưa ảnh → nó chỉ đúng món.
- **"Tấm bản đồ ý nghĩa":** mọi item là một toạ độ; search = tìm hàng xóm gần nhất.
- **Pre-filter = lọc ứng viên trước khi mời vào phỏng vấn; post-filter = phỏng vấn xong mới loại → phí và dễ hụt.**
- **Quantization = nén JPEG:** mất chút chi tiết, tiết kiệm RAM khổng lồ.
- **ANN chọn ứng viên cho nhanh, cosine chấm điểm cho chuẩn — hai việc khác nhau.**

## 5.4. Code cần thuộc lòng

**(a) `$vectorSearch` + pre-filter (hay bị bắt viết tại chỗ):**
```python
db.col.aggregate([
  {"$vectorSearch": {"index": "vector_index", "path": "embedding",
     "queryVector": q, "numCandidates": 100, "limit": 5,
     "filter": {"category": {"$eq": "laptop"}}}},
  {"$project": {"name": 1, "score": {"$meta": "vectorSearchScore"}}}
])
```
**(b) Định nghĩa index:**
```json
{"fields": [
  {"type": "vector", "path": "embedding", "numDimensions": 1536, "similarity": "cosine"},
  {"type": "filter", "path": "category"}
]}
```
**(c) Sinh embedding CÙNG model cho cả data lẫn query:**
```python
def embed(t):
    return oa.embeddings.create(model="text-embedding-3-small", input=t).data[0].embedding
```

## 5.5. Câu hỏi phỏng vấn thường gặp + gợi ý trả lời

1. **"Kể 5 bước triển khai vector search trên Atlas."**
   → data model → generate embeddings → create vector index → `$vectorSearch` query → filtering. Giải thích ngắn *tại sao* mỗi bước.

2. **"ANN với cosine similarity là một à?"** *(câu bẫy)*
   → Không. **ANN là thuật toán tìm nhanh** (HNSW); **cosine là metric đo giống**. ANN chọn ứng viên, cosine chấm điểm.

3. **"Query trả 0 kết quả dù data có, sai ở đâu?"** *(câu debug)*
   → Nghi theo thứ tự: index chưa build xong; query & data khác model; số chiều lệch; dùng post-filter loại hết; field lọc chưa khai `type:filter`.

4. **"Pre-filter vs post-filter, dùng cái nào?"**
   → Pre-filter (trong `$vectorSearch`, cần khai `type:filter`): nhanh, không hụt. Post-filter (`$match` sau) dễ trả rỗng vì ANN đã chốt top-k.

5. **"Scale 1 tỷ vector trên Atlas lo gì nhất?"** *(câu con số)*
   → RAM giữ HNSW. Giải: **quantization** (int8 -75%, binary -97%), **Search Nodes** tách workload, sharding. Nêu được ~6KB/vector, ~6TB cho 1 tỷ.

6. **"Khi nào KHÔNG dùng Atlas mà chọn vector DB riêng?"** *(câu staff)*
   → Vector-first, chục tỷ vector, latency/recall khắt khe nhất → Milvus/Pinecone. Team Postgres N vừa → pgvector. Đừng thêm hệ thống nếu vector nằm cạnh data đã đủ.

7. **"Đổi embedding model có ảnh hưởng gì?"**
   → Toàn bộ index cũ vô dụng (khác không gian vector). Phải re-embed toàn bộ + versioning + kế hoạch migration.

## 5.6. One-liner đắt giá

- *"Vector search tìm cái khách **ý**, không phải cái khách **gõ** — kể cả khi khách đưa ảnh thay vì chữ."*
- *"ANN quyết tìm nhanh thế nào, cosine quyết đo giống thế nào — đừng gộp hai khái niệm."*
- *"Pre-filter là lọc trước khi ANN chọn; post-filter là hối hận sau khi ANN đã chốt."*
- *"Lợi thế lớn nhất của Atlas không phải tốc độ ANN, mà là vector **nằm cạnh** data để filter và hybrid trong một query."*
- *"Ở tỷ vector, kẻ thù là RAM — quantization là bạn thân, Search Nodes là cứu cánh."*
- *"Query và data khác model là lỗi im lặng chết người: không crash, chỉ trả rác."*

---

### 📌 Ghi chú cập nhật (giữa 2026)

- **Embedding model OpenAI:** dùng `text-embedding-3-small` (1536 chiều) hoặc `-large` (3072 chiều) — **không phải GPT-3** (đó là model sinh chữ).
- **Atlas Vector Search:** `$vectorSearch` đã GA; ANN từ MongoDB 6.0.11+, ENN từ 6.0.16 / 7.0.10+. Hỗ trợ **scalar/binary quantization**, **Search Nodes** (GA), **Flat index** (đa-tenant), tối đa **~8192 chiều**, tương thích **Queryable Encryption**.
- **Mới giữa 2026 (đáng để ý):** bộ model **Voyage 4** (voyage-4, -large, -lite, -nano, multimodal-3.5) truy cập qua **Atlas Embedding & Reranking API**; **Automated Embedding** (Atlas tự sinh & tự cập nhật embedding — đang *public preview*); **Native Reranking** trong pipeline (public preview, cải thiện chất lượng tới ~30%); MongoDB 8.3 GA. Vì nhiều thứ còn "preview", hãy kiểm tra tài liệu chính thức trước khi lên production.
- **Nguồn tra cứu chính thức:** `mongodb.com/docs/atlas/atlas-vector-search`.
