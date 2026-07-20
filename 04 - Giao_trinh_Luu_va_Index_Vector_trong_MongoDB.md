# Lưu & Index Vector trong MongoDB (TensorFlow.js + USE) — Giáo trình SIÊU DỄ HIỂU

### Từ con số 0 → tư duy Staff Engineer, dạy bằng Node.js

> Giáo trình này được viết lại theo phong cách "cầm tay chỉ việc": **giải thích tận gốc từng thuật ngữ ngay lần đầu nó xuất hiện**, viết chậm, mỗi đoạn một ý, có ví dụ chạy tay và code chú thích từng dòng.
> Nếu bạn thấy một từ tiếng Anh lạ hoắc ở đâu đó — đừng lo, nó sẽ được giải thích **ngay tại chỗ nó xuất hiện lần đầu**. Bạn không cần biết trước bất cứ điều gì.
> Chỗ nào tôi thêm kiến thức ngoài bài giảng gốc, tôi đánh dấu 🧩 **[Ngoài bài gốc]** để bạn phân biệt.

---

# Phần 0 — 🗺️ Bản đồ bài học (Overview)

## Một câu tóm tắt siêu đơn giản

Bài này dạy bạn cách **biến một câu chữ (ví dụ mô tả sản phẩm) thành một dãy số, rồi cất dãy số đó vào trong kho dữ liệu MongoDB, để sau này máy tính có thể tìm ra những thứ "giống nhau về ý nghĩa".**

Nếu trong câu trên có vài từ bạn chưa hiểu — ví dụ "dãy số", "MongoDB", "giống nhau về ý nghĩa" — thì **hoàn toàn bình thường**. Cả Phần 1 bên dưới sinh ra để giải thích từng từ đó thật chậm. Bạn cứ đọc tiếp.

## Vài từ trong câu trên, giải thích ngay kẻo bạn thắc mắc

**MongoDB** (đọc là "mông-gô-đi-bi") là một **database**. Mà "**database**" (nghĩa đen: "cơ sở dữ liệu") chỉ là một **cái kho phần mềm dùng để cất dữ liệu và lấy ra khi cần** — giống như một cái tủ hồ sơ khổng lồ, nhưng là trên máy tính. Khi bạn mở app mua hàng và nó nhớ được bạn có bao nhiêu sản phẩm trong giỏ, thông tin đó nằm trong một database ở đâu đó.

**Dãy số** ở đây là cách nói dân dã của từ **vector** (đọc là "véc-tơ"). Trong bài này, một vector đơn giản là **một danh sách nhiều con số xếp cạnh nhau**, ví dụ `[0.03, -0.08, 0.04]`. Chúng ta sẽ đào rất sâu vào nó ở Phần 1.

Còn "**giống nhau về ý nghĩa**" là điều kỳ diệu mà bài này hướng tới: máy tính bình thường chỉ biết so *chữ có trùng nhau không*, nhưng với vector, nó so được *ý nghĩa có gần nhau không*. "Áo len ấm" và "áo giữ nhiệt mùa đông" không trùng một chữ nào, nhưng ý nghĩa thì sát nhau — và vector giúp máy nhận ra điều đó.

## Sau khi học xong, bạn sẽ làm được

Bạn sẽ **kể đúng những nơi người ta dùng vector search trong đời thực** (gợi ý phim, tìm sản phẩm, chatbot...) và hiểu *tại sao* mỗi cái cần đến vector chứ không dùng cách tìm kiếm thường.

Bạn sẽ **tự viết được một đoạn chương trình Node.js** đọc mô tả sản phẩm, sinh ra vector, ghép vào dữ liệu, rồi lưu vào MongoDB — và nó chạy thật.

Bạn sẽ **tránh được 3 cái bẫy** rất hay khiến người mới dùng TensorFlow.js bị lỗi (chúng ta sẽ gặp từng cái).

Bạn sẽ **nối được mảnh "lưu" sang mảnh "tìm kiếm"** để có một quy trình hoàn chỉnh, chứ không dừng ở nửa đường như video gốc.

Và ở tầng cao nhất, bạn sẽ **suy nghĩ như một Staff Engineer**: làm sao chạy việc này với hàng triệu sản phẩm, tốn bao nhiêu tiền, hỏng ở đâu, và giải thích cho sếp không rành kỹ thuật thế nào.

> **"Staff Engineer"** là gì? Đó là một cấp bậc kỹ sư phần mềm **cao hơn Senior (kỹ sư giàu kinh nghiệm)**. Staff không chỉ viết code giỏi, mà còn phải nghĩ về cả hệ thống lớn, về chi phí, về đánh đổi, và về ảnh hưởng tới cả đội. Xuyên suốt giáo trình, khi tôi nói "ở tầm staff", nghĩa là "đây là điều một người ở cấp đó bắt buộc phải nghĩ tới".

## Mạch kiến thức: đi từ dễ tới khó

- 🟢 **Basic (Nền tảng):** "lưu vector" thật ra là gì → nó được dùng ở đâu ngoài đời → vector chỉ là một cái field trong dữ liệu → ví dụ lưu tối giản.
- 🟡 **Intermediate (Vận dụng):** ráp đủ bộ ba công cụ TensorFlow.js + USE + MongoClient thành một chương trình hoàn chỉnh → tạo index → tìm kiếm → những lỗi hay gặp.
- 🔴 **Advanced (Chuyên sâu):** bên dưới nắp capo — MongoDB cất mảng số ra sao, vì sao dùng cosine, cái bẫy bộ nhớ của tensor, độ phức tạp Big-O, các trường hợp biên.
- 🟣 **Staff level:** chạy ở quy mô triệu/tỷ bản ghi, chọn model nào, chi phí, độ trễ, cách hỏng, và một câu hỏi phỏng vấn thiết kế hệ thống mẫu.
- 🎯 **Cheatsheet phỏng vấn:** ôn nhanh trước khi đi phỏng vấn.

Mỗi tầng dựa lên tầng trước. Đừng nhảy cóc — nếu bạn thấy một từ ở tầng sau mà quên nghĩa, nó chắc chắn đã được giải thích ở tầng trước.

---

# Phần 1 — 🟢 BASIC (Nền tảng)

> Đây là phần được viết **chậm nhất và dài nhất**. Mục tiêu là sau phần này, không còn từ nào trong bài làm bạn hoang mang.

## 1.1. Bắt đầu từ NỖI ĐAU: vì sao tìm kiếm thường lại "ngu"?

Trước khi học giải pháp, hãy cảm nhận vấn đề. Đây là nguyên tắc số một của giáo trình này: **thấy nỗi đau trước, rồi mới thấy liều thuốc.**

Hãy tưởng tượng bạn làm cho một shop bán quần áo online. Khách gõ vào ô tìm kiếm: **"áo nhẹ mặc đi làm hằng ngày"**.

Trong kho của bạn có một chiếc áo, nhưng mô tả của nó lại ghi: **"a basic cotton T-shirt for everyday wear"** (một chiếc áo thun cotton cơ bản cho mặc thường ngày).

Cách tìm kiếm truyền thống — gọi là **keyword search** — sẽ **trượt** chiếc áo này. Vì sao?

> **"keyword search"** (nghĩa đen: "tìm theo từ khoá") là kiểu tìm kiếm mà máy tính **chỉ so xem chữ trong câu tìm có xuất hiện y hệt trong dữ liệu hay không**. Nó như một người soát vé chỉ biết đối chiếu từng chữ cái, không hiểu nghĩa.

Câu khách gõ ("áo nhẹ mặc đi làm") và mô tả sản phẩm ("basic cotton T-shirt") **không có một từ nào trùng nhau** — một bên tiếng Việt, một bên tiếng Anh, dùng từ khác hẳn. Keyword search thấy "không trùng chữ nào" nên kết luận "không liên quan", và giấu mất chiếc áo. Khách bực, bỏ đi, bạn mất một đơn hàng.

Nhưng con người thì thừa hiểu hai câu đó nói về **cùng một thứ**: một chiếc áo nhẹ, thoải mái, mặc hằng ngày. Vấn đề là: làm sao dạy cho *máy tính* cái khả năng "hiểu ý" đó?

**Đó chính là nỗi đau mà vector search sinh ra để chữa.**

> **"vector search"** (tìm kiếm bằng vector) là kiểu tìm kiếm **so theo *ý nghĩa* thay vì so theo *chữ***. Nó biến mỗi câu chữ thành một dãy số (vector) đại diện cho ý nghĩa, rồi tìm những dãy số *gần nhau* — vì gần nhau về số nghĩa là gần nhau về ý.

Người ta còn gọi vector search là **semantic search**. "**semantic**" (nghĩa đen: "thuộc về ngữ nghĩa") chỉ đơn giản nghĩa là "liên quan tới *nghĩa* của chữ". Nên "semantic search" = "tìm kiếm theo nghĩa". Hai từ này bạn sẽ gặp đi gặp lại; giờ thì bạn đã biết chúng là một.

## 1.2. Liều thuốc: biến câu chữ thành một dãy số (embedding)

Cốt lõi của phép màu là biến câu chữ thành một dãy số sao cho **những câu ý nghĩa giống nhau thì cho ra dãy số gần giống nhau**.

Dãy số đó có một cái tên riêng: **embedding**.

> **"embedding"** (nghĩa đen: "sự nhúng vào", "sự gắn nhúng") — nghe rất trừu tượng, nên đừng cố dịch. Trong ngữ cảnh này, **embedding chỉ là một vector (dãy số) dùng để đại diện cho ý nghĩa của một thứ gì đó** (một câu, một tấm ảnh, một sản phẩm). Người ta gọi là "nhúng" vì ta đang "nhúng" ý nghĩa của câu chữ *vào trong* một không gian toàn số.

Cho một ví dụ thật cụ thể để bạn hình dung. Model (ta sẽ giải thích "model" ngay bên dưới) có thể biến câu **"a basic cotton T-shirt for everyday wear"** thành một embedding như thế này:

```
[-0.004, -0.089, 0.037, 0.012, ..., 0.056]
```

Dãy này thực tế có **512 con số** — ta rút gọn hiển thị cho đỡ rối mắt. Điều quan trọng bạn cần nắm: **bạn KHÔNG cần hiểu từng con số kia nghĩa là gì.** Không ai đọc được "0.037 nghĩa là hơi cotton" cả. Chúng vô nghĩa với con người, nhưng có ý nghĩa với máy: model đã được huấn luyện để những câu cùng ý cho ra những dãy số nằm gần nhau.

> **"512 chiều"** (512 dimensions) nghĩa là gì? "**dimension**" (chiều) ở đây chỉ đơn giản là **số lượng con số trong dãy**. Một vector 512 chiều = một dãy có 512 con số. Đừng liên tưởng tới chiều không gian 3D phim ảnh; ở đây "chiều" chỉ có nghĩa là "có bao nhiêu ô số". Càng nhiều chiều, model càng có nhiều "chỗ" để ghi lại sắc thái ý nghĩa — nhưng cũng càng tốn chỗ lưu (ta sẽ bàn đánh đổi này ở tầng cao hơn).

## 1.3. Analogy: tấm nhãn toạ độ dán lên món hàng

Analogy (phép ví von) hay nhất cho embedding là thế này. Hãy dựng nó thật đầy đủ, đừng bỏ nửa chừng.

Tưởng tượng bạn có một kho hàng khổng lồ. Mỗi món hàng, bạn dán lên nó **một tấm nhãn ghi toạ độ** — giống như toạ độ GPS ghi "vĩ độ, kinh độ". Nhưng thay vì 2 con số (vĩ độ, kinh độ) như bản đồ Trái Đất, tấm nhãn này ghi **512 con số**, tức là toạ độ trên một "bản đồ ý nghĩa" có 512 chiều.

Trên bản đồ ý nghĩa này, những món hàng **có ý nghĩa giống nhau thì nằm gần nhau**. Áo thun basic và áo thun cotton sẽ nằm sát nhau, như hai ngôi nhà cùng khu phố. Còn "giày chạy bộ" thì nằm ở một khu xa hơn, vì ý nghĩa khác hẳn.

Bây giờ khách hỏi "áo nhẹ mặc hằng ngày". Bạn cũng dán cho *câu hỏi đó* một tấm nhãn toạ độ (biến nó thành vector). Rồi việc tìm kiếm trở nên đơn giản: **chỉ cần xem những món hàng nào có toạ độ gần với toạ độ của câu hỏi nhất** — đó là những món "gần nghĩa" nhất. Bạn không cần mở từng thùng đọc mô tả nữa; chỉ cần so mấy tấm nhãn toạ độ.

Chỗ phép ví von này "khớp" với kỹ thuật: **tấm nhãn toạ độ = vector embedding**, **bản đồ ý nghĩa = không gian vector**, **hai món gần nhau trên bản đồ = hai vector có khoảng cách nhỏ = hai thứ gần nghĩa**. Nhớ hình ảnh này, vì cả bài xoay quanh nó.

## 1.4. Vậy "store & index vector" nghĩa là gì?

Giờ ta quay lại đúng tên bài: **"Storing and Indexing Vectors in MongoDB"** — lưu và đánh chỉ mục vector trong MongoDB. Ta mổ xẻ từng chữ.

**"Store"** (nghĩa đen: "lưu trữ", "cất") = **ghi cái vector đó vào kho dữ liệu để nó tồn tại lâu dài**, không mất đi khi tắt chương trình. Đây là việc bài này tập trung nhất.

**"Index"** (nghĩa đen: "chỉ mục", như cái mục lục cuối sách) = **xây một cấu trúc phụ giúp tìm nhanh**. Giống mục lục cuối cuốn sách giúp bạn nhảy thẳng tới trang cần tìm thay vì lật từng trang. Ta sẽ làm việc này ở Phần 2.

Và điều khiến MongoDB dễ chịu đến bất ngờ: **vector được lưu ngay bên trong dữ liệu sản phẩm, như một trường bình thường** — không cần một kho vector riêng biệt nào cả.

Để hiểu câu trên, cần biết ba từ vựng cốt lõi của MongoDB. Ta giải thích ngay:

> **"document"** (nghĩa đen: "tài liệu") trong MongoDB là **một bản ghi dữ liệu**, trông giống hệt một object trong JavaScript hay một dòng trong bảng Excel. Ví dụ, toàn bộ thông tin của một chiếc áo (tên, giá, màu...) gói lại thành một document.

> **"field"** (nghĩa đen: "trường", "ô") là **một thuộc tính bên trong document** — một cặp "tên: giá trị". Ví dụ `name: "T-shirt"` là một field, `price: 19.99` là một field khác. Cứ hình dung field như một cột trong Excel.

> **"collection"** (nghĩa đen: "bộ sưu tập") là **một nhóm nhiều document cùng loại**, giống một cái bảng (table) chứa nhiều dòng. Ví dụ collection tên `products` chứa tất cả document sản phẩm.

Với ba từ đó, giờ bạn đọc được sơ đồ này. Một document sản phẩm trong MongoDB trông như sau, và vector chỉ là **một field tên `embedding`** nằm cạnh các field khác:

```json
{
  "name": "T-shirt",
  "price": 19.99,
  "category": "Tops",
  "embedding": [0.031, -0.088, 0.045]
}
```

Con số thật là 512 số, ở đây tôi để 3 số cho dễ nhìn. Chấm hết. **Không có bảng vector riêng, không có cơ sở dữ liệu vector tách biệt. Vector nằm chung nhà với `name` và `price`.** Đây là một ưu điểm lớn của MongoDB mà ta sẽ khai thác ở tầng cao.

## 1.5. Ứng dụng thực tế — vector search len lỏi khắp nơi

Phần này trả lời câu "học cái này để làm gì". Vector search không phải trò chơi học thuật — nó là bộ xương của nhiều sản phẩm bạn dùng mỗi ngày.

Khi Netflix hay Spotify **gợi ý cho bạn phim/nhạc hợp gu**, phía sau là vector: sở thích của bạn được biến thành một vector, đặc trưng từng bộ phim cũng thành vector, rồi hệ thống tìm phim có vector gần với vector sở thích của bạn. Cái này gọi là **recommendation** (gợi ý). Ta sẽ mổ xẻ kỹ ở tầng staff vì bài giảng coi đây là ứng dụng số một.

Khi bạn gõ mô tả mơ hồ vào một shop online và nó vẫn ra đúng món, đó là **e-commerce product search** — đúng nỗi đau "áo nhẹ mặc hằng ngày" ta bàn ở đầu. ("**e-commerce**" = thương mại điện tử, tức mua bán online.)

Khi một nền tảng học tập hay một kho tài liệu **tìm bài viết theo ý nghĩa** thay vì theo từ khoá, đó là **content search & retrieval**. ("**retrieval**", nghĩa đen "sự lấy lại", ở đây nghĩa là "truy xuất / lấy ra tài liệu liên quan".)

Khi kho ảnh tìm được **những tấm ảnh trông giống nhau** dù chẳng có chú thích chữ, đó là **image & video search** — vì ảnh cũng biến thành vector được.

Và khi một **chatbot** (trợ lý ảo trả lời bằng chữ) hiểu được câu hỏi lộn xộn của bạn rồi lôi đúng đoạn tài liệu ra để trả lời, phía sau cũng là vector. Kiểu kết hợp "tìm tài liệu liên quan rồi đưa cho AI trả lời" này có tên riêng là **RAG**.

> **"RAG"** (viết tắt của *Retrieval-Augmented Generation*, tạm dịch "sinh câu trả lời có bổ trợ bằng truy xuất") là kỹ thuật: trước khi để AI trả lời, ta **dùng vector search tìm những đoạn tài liệu liên quan tới câu hỏi**, rồi **đưa kèm** những đoạn đó cho AI đọc. Nhờ vậy AI trả lời dựa trên tài liệu thật thay vì "chém gió". Bạn chỉ cần nhớ: RAG = tìm-liên-quan-rồi-mới-trả-lời. Ta sẽ không đi sâu RAG trong bài này.

Điểm chung của **tất cả** các ứng dụng trên là gì? Chúng đều xử lý **unstructured data**.

> **"unstructured data"** (nghĩa đen: "dữ liệu phi cấu trúc") là **dữ liệu không có khuôn dạng bảng biểu rõ ràng** — như đoạn văn tự do, tấm ảnh, đoạn video, hành vi bấm chuột của người dùng. Ngược lại với nó là dữ liệu có cấu trúc như bảng "tên | tuổi | lương". Keyword search bó tay với dữ liệu phi cấu trúc vì không có cột nào để so cho khớp; còn vector search thì "hiểu ý" nên xử lý được.

Đây là một bảng gọn để bạn ôn lại — nhưng hãy nhớ, phần "tại sao" ở trên mới là cái đáng thấm, bảng chỉ để tra nhanh:

| Ứng dụng | Vector giúp gì | Ví dụ đời thực |
|---|---|---|
| Media recommendation | Biến sở thích + nội dung thành vector rồi gợi ý cái gần gu | Netflix, Spotify gợi ý |
| E-commerce product search | Tìm theo mô tả/ảnh, không cần trùng từ | "áo nhẹ mặc hằng ngày" → ra đúng |
| Content search & retrieval | Tìm tài liệu theo ý nghĩa | Kho tri thức, nền tảng học tập |
| Image & video search | Tìm ảnh/video giống nhau dù thiếu chú thích | Kho ảnh, kiểm duyệt nội dung |
| Chatbot / virtual assistant | Hiểu ý câu hỏi, lôi đúng câu trả lời | Trợ lý ảo dùng RAG |

## 1.6. Ví dụ chạy tay: đi từng bước từ mô tả → vector → document

Bây giờ ta "chạy tay" — nghĩa là **làm thủ công từng bước bằng dữ liệu thật để bạn *nhìn thấy* dữ liệu biến đổi**, chứ không chỉ nghe kể.

**Bước 1 — Ta có một mô tả sản phẩm (một câu chữ thường):**

```
"a basic cotton T-shirt for everyday wear"
```

**Bước 2 — Đưa câu này cho một model để nó nhả ra vector.** Model ở đây là USE (ta giải thích ngay ở mục 1.7). Kết quả nó trả về là một dãy 512 số. Ta chỉ nhìn 5 số đầu cho dễ:

```
[-0.004, -0.089, 0.037, 0.012, 0.056, ... (thêm 507 số nữa) ...]
```

Chú ý: các số đều nhỏ, có âm có dương, quanh khoảng -1 đến 1. Đó là điều bình thường với embedding. Bạn không cần diễn giải chúng.

**Bước 3 — Ghép vector này vào document sản phẩm.** Ta lấy thông tin sản phẩm sẵn có và *thêm vào* một field mới tên `embedding`:

```json
{
  "name": "T-shirt",
  "price": 19.99,
  "description": "a basic cotton T-shirt for everyday wear",
  "embedding": [-0.004, -0.089, 0.037, ...]
}
```

**Bước 4 — Cất document này vào collection `products` của MongoDB.** Xong. Giờ trong kho, chiếc áo này đã mang theo "tấm nhãn toạ độ ý nghĩa" của nó, sẵn sàng cho việc tìm kiếm sau này.

Bốn bước đó chính là toàn bộ tinh thần của bài. Mọi thứ còn lại chỉ là làm nó bằng code, làm cho đúng, và làm cho lớn.

## 1.7. Ba nhân vật chính: USE, TensorFlow.js, MongoClient

Để làm bốn bước trên bằng code, ta cần ba công cụ. Giới thiệu từng đứa theo kiểu "nó là gì, để làm gì" trước khi đụng vào.

**Nhân vật 1 — USE (Universal Sentence Encoder).**

> **"USE"** (viết tắt của *Universal Sentence Encoder*, tạm dịch "bộ mã hoá câu vạn năng") là **một model đã được huấn luyện sẵn, chuyên biến một câu chữ thành một vector 512 chiều**. "**Universal**" vì nó dùng được cho câu chữ đủ loại; "**Sentence**" vì đầu vào là câu; "**Encoder**" (bộ mã hoá) vì nó *mã hoá* câu thành số.

> Vậy "**model**" là gì? Một **model** (mô hình) trong học máy là **một chương trình đã "học" từ rất nhiều dữ liệu để làm được một việc cụ thể** — ở đây là việc "cho câu, trả vector". Nó giống như một cái máy xay: bỏ câu chữ vào một đầu, đầu kia ra vector.

> Và "**pre-trained**" (huấn luyện sẵn) nghĩa là **ai đó đã tốn công dạy model này rồi**, bạn chỉ việc tải về xài, không cần tự huấn luyện. Đây là điểm ngon: USE **chạy ngay trên máy bạn (local), miễn phí, không cần trả tiền cho dịch vụ bên ngoài, không cần khoá API**. ("**local**" = chạy tại chỗ, trên máy của bạn, thay vì gọi qua mạng đến máy chủ người khác. "**API key**" = một chuỗi mật khẩu để dùng dịch vụ trả phí của bên thứ ba — USE không cần cái này.)

**Nhân vật 2 — TensorFlow.js.**

> **"TensorFlow.js"** (thường viết tắt **tfjs**) là **một thư viện để chạy các model học máy bằng ngôn ngữ JavaScript**. "**Thư viện**" (library) là một bộ code viết sẵn mà bạn nhập vào dùng lại, khỏi viết từ đầu. TensorFlow vốn là bộ công cụ học máy nổi tiếng của Google (bản gốc dùng Python); TensorFlow.js là phiên bản cho JavaScript, để chạy được trên Node hoặc trong trình duyệt web. USE ở trên được đóng gói để chạy *bên trong* TensorFlow.js.

**Nhân vật 3 — MongoClient.**

> **"MongoClient"** là **cái "driver" của MongoDB cho Node.js**. Mà "**driver**" (nghĩa đen: "trình điều khiển") trong lập trình là **một thư viện giúp chương trình của bạn *nói chuyện* được với một database**. Không có driver, code Node.js của bạn và MongoDB không hiểu nhau. MongoClient chính là "phiên dịch viên" đó: bạn ra lệnh bằng JavaScript, nó dịch thành lệnh mà MongoDB hiểu, rồi mang kết quả về.

Ghép ba nhân vật: **USE sinh vector → TensorFlow.js là sân khấu để USE diễn → MongoClient mang vector vào cất trong MongoDB.** Đó là toàn bộ dàn diễn viên.

🧩 **[Ngoài bài gốc] — Một cập nhật quan trọng năm 2026:** MongoDB Atlas nay có thêm tính năng **`autoEmbed`**: bạn chỉ cần lưu *câu chữ thô*, và MongoDB **tự sinh embedding hộ bạn** bằng model Voyage tích hợp sẵn, khỏi cần TensorFlow.js. Nghe tiện hơn hẳn phải không? Nhưng bài này vẫn dạy cách tự sinh embedding bằng USE, vì (1) hiểu cách làm thủ công giúp bạn nắm bản chất, và (2) tự sinh thì **miễn phí và không gửi dữ liệu ra ngoài** — điều rất đáng giá với dữ liệu nhạy cảm. Cứ nhớ trong đầu là có lối tắt `autoEmbed`, ta sẽ nhắc lại ở tầng staff.

## 1.8. Code "hello world": lưu một embedding tối giản

Giờ ta viết đoạn code đơn giản nhất có thể — chỉ lưu **một** document kèm embedding. Mỗi dòng quan trọng đều có chú thích ngay bên cạnh bằng lời thường. Đừng sợ, ta đọc từ trên xuống.

```javascript
// Trước hết, ở terminal (cửa sổ dòng lệnh) cài thư viện MongoDB:
//   npm install mongodb
// ("npm" là công cụ tải thư viện cho Node.js; lệnh trên tải gói "mongodb" về máy.)

const { MongoClient } = require("mongodb");
// Dòng trên: "lấy" MongoClient ra từ thư viện mongodb để dùng.
// require(...) = "nhập thư viện". { MongoClient } = "chỉ moi đúng cái MongoClient ra".

async function main() {
  // "async" đánh dấu hàm này là bất đồng bộ — nghĩa là bên trong có những việc
  // phải CHỜ (như nối mạng tới database), và ta được phép dùng "await" để chờ.
  // (Giải thích kỹ async/await ngay sau đoạn code này.)

  const client = new MongoClient("mongodb+srv://<user>:<pass>@<cluster>.mongodb.net/");
  // Tạo một "client" — người đại diện sẽ đi nói chuyện với MongoDB.
  // Chuỗi dài kia là "địa chỉ + mật khẩu" của database (gọi là connection string / URI).
  // Bạn thay <user>, <pass>, <cluster> bằng thông tin thật của bạn.

  await client.connect();
  // "await" = ĐỨNG CHỜ cho tới khi kết nối xong mới đi tiếp.
  // Nối mạng cần thời gian, nên phải chờ, không thì lệnh sau chạy khi chưa kết nối -> lỗi.

  const col = client.db("product_vector").collection("products");
  // Chọn database tên "product_vector", rồi trong đó chọn collection tên "products".
  // "col" giờ là tay cầm để thao tác với đúng cái bảng products đó.

  await col.insertOne({
    // "insertOne" = chèn MỘT document vào collection. Chờ (await) cho nó lưu xong.
    name: "T-shirt",
    price: 19.99,
    description: "a basic cotton T-shirt for everyday wear",
    embedding: [0.031, -0.088, 0.045]   // Thực tế đây là 512 số do USE sinh ra.
  });                                     // Ở đây để 3 số cho dễ nhìn.

  console.log("Đã lưu document kèm embedding");
  // In ra màn hình một câu để biết đã xong.

  await client.close();
  // Đóng kết nối cho gọn gàng (như tắt điện khi ra khỏi phòng).
}

main();
// Gọi hàm main() để mọi thứ bên trên thực sự chạy.
```

Ba khái niệm trong đoạn code trên cần nói kỹ hơn, vì người mới hay vấp:

**"async" và "await" là gì?** Trong Node.js, nhiều việc **mất thời gian** (nối mạng, đọc ổ cứng, gọi database). Nếu chương trình cứ đứng khựng chờ từng việc thì rất phí. Cơ chế **async/await** cho phép viết code trông như "chờ tuần tự cho dễ đọc" nhưng bên dưới máy không bị đơ. Cụ thể: hàm nào có việc phải chờ thì đánh dấu **`async`** (asynchronous = bất đồng bộ); và ngay trước một việc-mất-thời-gian, ta viết **`await`** để nói "đứng đây chờ việc này xong đã, rồi mới chạy dòng tiếp". Bạn chỉ cần nhớ: **thấy việc dính tới database hay mạng, gần như luôn phải `await`.**

**"insertOne" là gì?** Đây là **lệnh chèn một document vào collection**. "insert" = chèn/thêm, "One" = một cái. Lát nữa ta sẽ gặp người anh em của nó là **`insertMany`** — chèn *nhiều* document một lượt, nhanh hơn nhiều.

**"connection string / URI" là gì?** Chuỗi `mongodb+srv://...` là **địa chỉ đầy đủ để tìm và đăng nhập vào database của bạn** — trong đó có tên đăng nhập, mật khẩu, và địa chỉ máy chủ. "**URI**" (Uniform Resource Identifier) chỉ là tên kỹ thuật cho "một chuỗi định danh tài nguyên"; bạn cứ hiểu nó là "địa chỉ nhà của database".

## 1.9. ✅ Self-check Basic (tự kiểm tra)

Trả lời trong đầu, rồi mở gợi ý đối chiếu. Nếu lỡ sai, **không phải bạn kém — mà là mấy khái niệm này vốn mới toanh**; đọc lại đúng mục là thấm ngay.

**Câu 1.** Trong MongoDB, vector embedding được lưu ở đâu — một kho riêng hay ngay trong document? Và nó nằm dưới dạng gì?
> *Gợi ý:* Ngay **trong document**, như một **field kiểu mảng số**, nằm cạnh `name`, `price`... Không cần kho vector riêng. (Xem lại mục 1.4.)

**Câu 2.** Kể 3 ứng dụng thực tế của vector search, và nêu điểm chung của chúng.
> *Gợi ý:* Ví dụ recommendation (gợi ý phim/nhạc), e-commerce search (tìm sản phẩm theo mô tả), chatbot/RAG. Điểm chung: đều xử lý **unstructured data** và cần tìm theo **ý nghĩa** chứ không theo từ khoá. (Mục 1.5.)

**Câu 3.** Vì sao ta không cần hiểu ý nghĩa từng con số trong vector 512 chiều?
> *Gợi ý:* Vì **model đã học** để những câu cùng ý cho ra vector gần nhau. Các con số riêng lẻ vô nghĩa với người, nhưng *tương quan gần/xa giữa các vector* mới là cái có ý nghĩa, và đó là thứ máy dùng để tìm kiếm. (Mục 1.2.)

Nếu ba câu này bạn trả lời trôi chảy, nền móng đã vững. Ta lên tầng 🟡.

---

# Phần 2 — 🟡 INTERMEDIATE (Vận dụng) — Ráp pipeline hoàn chỉnh

> Từ đây ta giả định bạn đã nắm chắc Phần 1: vector là gì, embedding là gì, lưu vào document ra sao. Giờ ta ráp một chương trình **thật, chạy được**, gần với công việc thật.

## 2.1. "Pipeline" là gì, và pipeline của ta gồm gì?

Trước hết, một từ bạn sẽ nghe suốt phần này:

> **"pipeline"** (nghĩa đen: "đường ống") là **một chuỗi các bước xử lý nối tiếp nhau, đầu ra của bước này là đầu vào của bước kia** — như dây chuyền trong nhà máy. Dữ liệu chảy qua ống, mỗi chặng biến đổi nó một chút, cuối ống ra thành phẩm.

Pipeline của ta có bốn chặng, đúng như bốn bước chạy tay ở mục 1.6, nhưng lần này viết thành code:

Chặng một, **tải model USE về bộ nhớ** để sẵn sàng dùng. Chặng hai, **đưa các mô tả sản phẩm cho USE để nó nhả ra vector**. Chặng ba, **ghép mỗi vector vào đúng document của nó**. Chặng bốn, **đẩy tất cả document vào MongoDB một lượt**.

Ba nhân vật USE, TensorFlow.js, MongoClient (đã quen ở mục 1.7) sẽ cùng đóng vai trong pipeline này.

## 2.2. Cài đặt công cụ

Ở terminal, gõ một lệnh để tải cả ba thư viện về:

```bash
npm install @tensorflow/tfjs-node @tensorflow-models/universal-sentence-encoder mongodb
```

Ba cái tên dài kia là ba gói (package) tương ứng ba nhân vật: TensorFlow.js bản Node, model USE, và driver MongoDB.

🧩 **[Ngoài bài gốc] — Vì sao là `tfjs-node` chứ không phải `tfjs` thường?** Có hai bản TensorFlow.js. Bản **`@tensorflow/tfjs`** thuần JavaScript — chạy được ở mọi nơi nhưng **chậm**, vì JavaScript không tối ưu cho tính toán số nặng. Bản **`@tensorflow/tfjs-node`** dùng phần lõi viết bằng **C++** (một ngôn ngữ chạy rất nhanh) ở bên dưới, nên **nhanh hơn nhiều** khi chạy trên máy chủ. Khi làm việc thật trên server, luôn chọn `tfjs-node`. Bạn không cần đổi cách viết code — chỉ đổi tên gói nhập vào.

## 2.3. Code đầy đủ — sinh và lưu embedding (bản hoàn chỉnh, chạy được)

Đây là bản đầy đủ. Dài hơn "hello world" ở Phần 1, nhưng tinh thần y hệt. Tôi chú thích theo từng **khối** (từng cụm dòng cùng làm một việc), để bạn thấy được cấu trúc.

```javascript
// ===== createVectorEmbeddings.js =====

// --- KHỐI 1: Nhập ba nhân vật ---
const tf   = require("@tensorflow/tfjs-node");                          // sân khấu (TensorFlow.js bản Node)
const use  = require("@tensorflow-models/universal-sentence-encoder");  // model USE
const { MongoClient } = require("mongodb");                             // driver để nói chuyện với Mongo

// --- KHỐI 2: Cấu hình kết nối ---
const uri      = process.env.MONGO_URI;   // Lấy connection string từ "biến môi trường".
                                          // (Xem giải thích process.env ngay dưới code.)
const dbName   = "product_vector";        // Tên database.
const collName = "products";              // Tên collection.

// --- KHỐI 3: Dữ liệu sản phẩm mẫu ---
// Đây là một MẢNG (array) gồm 3 object sản phẩm. Mỗi object có field "description"
// — chính là câu chữ mà ta sẽ đem đi sinh embedding.
const productData = [
  { id: 1, name: "T-shirt",       price: 19.99,
    description: "a basic cotton T-shirt for everyday wear",
    category: "Tops",     size: "M",  color: "white", stock: 50 },
  { id: 2, name: "Hoodie",        price: 39.99,
    description: "a warm fleece hoodie for cold weather",
    category: "Tops",     size: "L",  color: "black", stock: 30 },
  { id: 3, name: "Running Shoes", price: 89.99,
    description: "lightweight breathable sneakers for jogging",
    category: "Footwear", size: "42", color: "blue",  stock: 20 },
];

// --- KHỐI 4: Hàm chính: sinh embedding rồi lưu ---
async function createVectorEmbeddings() {

  // (4a) Tải model USE về bộ nhớ.
  //      Lần đầu chạy, nó tự tải file model (~vài chục MB) từ mạng về; lần sau nhanh hơn.
  const model = await use.load();

  // (4b) Lấy riêng danh sách các câu mô tả ra thành một mảng chuỗi.
  //      .map(...) = "với mỗi sản phẩm p, lấy ra p.description".
  const descriptions = productData.map(p => p.description);

  // (4c) Sinh embedding cho CẢ MẢNG mô tả trong MỘT lần gọi (đây gọi là "batch").
  //      Kết quả trả về KHÔNG phải mảng số thường, mà là một "tensor" (xem giải thích dưới).
  //      Hình dạng (shape) của tensor là [n, 512]: n câu, mỗi câu 512 số.
  const embeddingsTensor = await model.embed(descriptions);

  // (4d) 🧩 CỰC KỲ QUAN TRỌNG: chuyển tensor -> mảng JavaScript thường TRƯỚC khi lưu.
  //      Nếu nhét thẳng tensor vào Mongo, bạn sẽ lưu ra một cục rác vô dụng.
  //      .arraySync() = "biến tensor thành mảng số JS, làm ngay lập tức (đồng bộ)".
  const vectors = embeddingsTensor.arraySync();   // -> [[512 số], [512 số], [512 số]]

  // (4e) Ghép mỗi vector vào đúng document của nó.
  //      { ...p, embedding: vectors[i] } = "copy hết field của sản phẩm p, rồi thêm field embedding".
  const docs = productData.map((p, i) => ({ ...p, embedding: vectors[i] }));

  // (4f) Kết nối tới Mongo và chèn tất cả một lượt.
  const client = new MongoClient(uri);
  try {
    await client.connect();                                   // chờ nối xong
    const col = client.db(dbName).collection(collName);       // trỏ tới đúng collection
    const res = await col.insertMany(docs);                   // chèn NHIỀU document một lần
    console.log(`Đã lưu ${res.insertedCount} document kèm embedding 512 chiều`);
  } finally {
    // "finally" = phần LUÔN chạy dù ở trên thành công hay lỗi.
    await client.close();          // luôn đóng kết nối
    embeddingsTensor.dispose();    // 🧩 luôn giải phóng bộ nhớ tensor (chi tiết ở Phần 3)
  }
}

// Gọi hàm; nếu có lỗi thì in ra thay vì để chương trình sập im lặng.
createVectorEmbeddings().catch(console.error);
```

Vài chi tiết trong đoạn trên cần làm rõ ngay:

**`process.env.MONGO_URI` là gì?** `process.env` là **túi chứa "biến môi trường" (environment variables)** — những giá trị cấu hình ta để *bên ngoài* code, thường là mật khẩu và địa chỉ. Ta làm vậy để **không viết thẳng mật khẩu vào code** (viết thẳng vào rồi lỡ đẩy lên GitHub thì lộ). `MONGO_URI` là tên biến ta tự đặt, chứa chuỗi kết nối. Bạn khai báo nó ngoài chương trình rồi code đọc ra dùng.

**"tensor" là gì?** Đây là từ quan trọng bậc nhất của cả tầng này, nên đọc chậm.

> **"tensor"** (đọc "ten-sơ") là **kiểu dữ liệu riêng của TensorFlow để chứa số theo dạng nhiều chiều** — bạn có thể hình dung nó như một cái mảng số "cao cấp", được thiết kế để tính toán nhanh và có thể nằm trên GPU. Điểm mấu chốt cần nhớ: **tensor KHÔNG phải là mảng JavaScript thường.** Một mảng JS thường là thứ như `[1, 2, 3]` mà bạn quen thuộc; còn tensor là một *object đặc biệt* của TensorFlow, gói số bên trong nó. MongoDB không hiểu tensor — nó chỉ hiểu mảng số thường. Nên ta luôn phải "mở gói" tensor ra thành mảng thường trước khi lưu.

> "**GPU**" (Graphics Processing Unit, bộ xử lý đồ hoạ) là **loại chip vốn để chạy game/đồ hoạ, nhưng rất giỏi làm phép toán số song song**, nên học máy tận dụng nó để chạy nhanh. Không có GPU vẫn chạy được (dùng CPU), chỉ chậm hơn.

**`.arraySync()` — vì sao có chữ "Sync"?** Nó **biến tensor thành mảng số JavaScript thường**. "Sync" = *synchronous* (đồng bộ), nghĩa là **làm ngay lập tức, đứng chờ tại chỗ cho xong**. Có một người anh em là **`.array()`** (không "Sync"), làm *bất đồng bộ* nên phải `await`. Cả hai cho ra cùng kết quả — mảng số thường. Với dữ liệu nhỏ dùng cái nào cũng được; ta sẽ bàn khác biệt ở Phần 3.

**`insertMany` — khác `insertOne` ở đâu?** `insertOne` chèn một document (ta dùng ở "hello world"). **`insertMany` chèn cả một mảng document trong MỘT lần gọi.** Vì sao quan trọng? Vì mỗi lần gọi database là một lần "đi và về qua mạng" (gọi là một **round-trip** — một vòng khứ hồi). Chèn 1000 document bằng 1000 lệnh `insertOne` = 1000 vòng khứ hồi, rất chậm. Gói lại thành một `insertMany` = một vòng, nhanh hơn nhiều. Đây là kiểu tối ưu "gộp lại làm một lượt" gọi là **batch** — ta sẽ gặp lại từ này liên tục.

> **"batch"** (nghĩa đen: "mẻ", "lô") = **gộp nhiều việc lẻ thành một mẻ để xử lý một lần**. Như nướng một khay 12 chiếc bánh thay vì bật lò 12 lần cho từng chiếc. Batch xuất hiện ở *cả hai* chỗ trong pipeline này: batch khi sinh embedding (đưa cả mảng câu cho `model.embed` một lần), và batch khi lưu (dùng `insertMany`).

## 2.4. Hai chi tiết bài giảng lướt qua nhưng bạn PHẢI khắc cốt ghi tâm

Có hai điều mà video gốc nói nhanh, nhưng chúng là nguồn gốc của **rất nhiều** lỗi ở người mới. Tôi tách riêng ra đây:

**Một: `model.embed()` trả về tensor, không phải mảng.** Nếu bạn quên `.arraySync()` và nhét thẳng cái tensor vào document, MongoDB sẽ lưu một object rác không dùng được cho tìm kiếm. Đây là lỗi kinh điển. Quy tắc bỏ túi: **sau mỗi `embed`, gần như luôn có một dòng `.arraySync()` (hoặc `await .array()`).**

**Hai: hãy embed theo batch, đừng embed từng câu trong vòng lặp.** Đưa cả mảng `descriptions` vào `model.embed()` một lần nhanh hơn nhiều so với gọi `embed()` cho từng câu trong một vòng lặp. Lý do sâu xa (vectorization) để dành cho Phần 3; giờ chỉ cần nhớ: **gộp lại embed một lượt.**

## 2.5. Nối tiếp mảnh còn thiếu: tạo index và tìm kiếm 🧩

Bài giảng gốc dừng ở "lưu xong". Nhưng lưu xong thì mới chỉ có kho dữ liệu nằm im — **chưa tìm kiếm được**. Để tìm, ta cần hai việc nữa: **tạo index** (một lần), rồi **chạy truy vấn** (mỗi khi cần tìm). Ta bổ sung cho đủ bức tranh.

**Bước A — Tạo vector search index (chỉ chạy một lần).**

```javascript
// Tạo "chỉ mục vector" trên field embedding.
await col.createSearchIndex({
  name: "vector_index",              // tên tự đặt cho index
  type: "vectorSearch",              // loại index: tìm kiếm vector
  definition: {
    fields: [
      // Khai báo field embedding là loại vector, USE ra 512 chiều nên numDimensions = 512
      { type: "vector", path: "embedding", numDimensions: 512, similarity: "cosine" },
      // Khai thêm field category để có thể LỌC theo danh mục khi tìm
      { type: "filter", path: "category" }
    ]
  }
});
```

Bốn từ khoá trong đoạn trên cần giải thích ngay:

> **"createSearchIndex"** = lệnh **tạo index tìm kiếm**. Chạy một lần để dựng cấu trúc; sau đó mọi truy vấn đều nhanh nhờ nó.

> **"numDimensions"** = **số chiều của vector mà index cần chuẩn bị chỗ cho**. Con số này **bắt buộc phải khớp với số chiều model sinh ra**. USE ra 512 chiều → `numDimensions: 512`. Khai sai số này là một lỗi rất hay gặp (xem mục lỗi thường gặp).

> **"similarity"** (độ tương đồng) = **cách đo "gần nhau" giữa hai vector**. Ở đây ta chọn `"cosine"`. "**cosine**" (cô-sin) là một cách tính độ giống nhau về *hướng* của hai vector; ta sẽ mổ xẻ nó tường tận ở Phần 3. Giờ chỉ cần biết: `cosine` là lựa chọn an toàn và phổ biến nhất.

> **"filter"** (bộ lọc) = **một field ta khai trước để sau này có thể lọc kết quả theo nó**. Ví dụ khai `category` là filter thì lúc tìm ta có thể nói "chỉ tìm trong danh mục Tops thôi". Lọc kiểu này (lọc *trước* khi tính vector) gọi là **pre-filter**, rất hiệu quả.

**Bước B — Chạy truy vấn tìm sản phẩm gần một câu.**

```javascript
// (1) Biến CÂU TÌM KIẾM của khách thành vector — dùng ĐÚNG model USE như lúc lưu.
const qTensor = await model.embed(["warm clothing for winter"]); // "quần áo ấm cho mùa đông"
const qVec    = qTensor.arraySync()[0];   // lấy vector đầu tiên (chỉ có 1 câu) ra dạng mảng
qTensor.dispose();                         // dọn bộ nhớ tensor ngay sau khi lấy xong

// (2) Chạy tìm kiếm bằng "aggregation pipeline" của MongoDB.
const results = await col.aggregate([
  { $vectorSearch: {                      // giai đoạn tìm kiếm vector
      index: "vector_index",              // dùng index đã tạo ở Bước A
      path: "embedding",                  // tìm trên field embedding
      queryVector: qVec,                  // vector của câu tìm kiếm
      numCandidates: 50,                  // xem xét 50 ứng viên gần nhất (rộng cho chính xác)
      limit: 2,                           // nhưng chỉ trả về 2 kết quả tốt nhất
      filter: { category: { $eq: "Tops" } }  // chỉ lấy trong danh mục Tops
  }},
  { $project: {                           // chọn lọc field để trả về cho gọn
      name: 1, _id: 0,                    // lấy name, bỏ _id
      score: { $meta: "vectorSearchScore" }  // kèm "điểm giống nhau" của mỗi kết quả
  }}
]).toArray();

console.log(results);  // Hoodie (áo nỉ ấm) sẽ nổi lên đầu, vì gần nghĩa "warm winter" nhất
```

Chùm thuật ngữ mới ở đây, giải thích lần lượt:

> **"aggregate" / "aggregation pipeline"** (đường ống tổng hợp) là **cách MongoDB xử lý dữ liệu qua nhiều giai đoạn nối tiếp** — đúng nghĩa "pipeline" ta học ở đầu phần. Bạn đưa vào một *danh sách các giai đoạn* (mỗi giai đoạn là một object trong mảng), dữ liệu chảy qua từng giai đoạn. Ở trên có hai giai đoạn: `$vectorSearch` rồi `$project`.

> **"$vectorSearch"** là **giai đoạn tìm những vector gần nhất với vector truy vấn**. Nó phải là giai đoạn *đầu tiên* của pipeline.

> **"numCandidates" và "limit"**: `limit` là **số kết quả cuối cùng bạn muốn nhận** (ở đây 2). `numCandidates` là **số ứng viên mà máy xem xét trong lúc tìm** (ở đây 50). Vì sao xét 50 mà chỉ trả 2? Vì cách tìm này là *gần đúng cho nhanh* (ta sẽ hiểu ở Phần 3 mục ANN); xét rộng hơn (`numCandidates` lớn) thì kết quả chính xác hơn nhưng tốn công hơn. Đây là một **đánh đổi tốc độ ↔ chính xác** — quy tắc ngón tay cái: `numCandidates` nên lớn hơn `limit` nhiều lần.

> **"$project"** là **giai đoạn chọn lọc xem trả về field nào**. `name: 1` = "lấy field name"; `_id: 0` = "bỏ field _id"; ( `_id` là field khoá định danh mà MongoDB tự thêm cho mỗi document).

> **"$meta: vectorSearchScore"** = **lấy ra "điểm số độ giống nhau"** mà `$vectorSearch` tính cho mỗi kết quả. Điểm càng cao = càng gần nghĩa với câu tìm kiếm. "**$meta**" nghĩa là "lấy một dữ liệu *đi kèm* (metadata) do quá trình tìm sinh ra", chứ không phải field có sẵn trong document.

Chạy xong, kết quả trả về sẽ có **Hoodie** (áo nỉ ấm) đứng đầu — vì trong ba sản phẩm, nó gần nghĩa "quần áo ấm mùa đông" nhất. Máy đã "hiểu ý", dù câu tìm kiếm không trùng một chữ nào với mô tả sản phẩm. Đây chính là phép màu ở mục 1.1, giờ đã thành code chạy được.

## 2.6. Nối ứng dụng ↔ kỹ thuật cho dễ nhớ

Giờ bạn đã có công cụ, hãy nối lại với các ứng dụng ở Phần 1 để thấy chúng thực ra chỉ là *biến tấu* của cùng một pipeline:

Với **recommendation** (gợi ý): ta biến *sở thích người dùng* (tổng hợp từ lịch sử xem/mua) thành một vector, rồi `$vectorSearch` tìm những *sản phẩm* có vector gần vector sở thích đó. "Gợi ý" chỉ là "tìm hàng xóm gần nhất của vector sở thích bạn trên bản đồ".

Với **e-commerce search**: ta biến *câu tìm của khách* thành vector, rồi `$vectorSearch` trên vector mô tả sản phẩm, kèm `filter` theo giá/kho. Đúng như Bước B ở trên.

Với **chatbot/RAG**: ta biến *câu hỏi của người dùng* thành vector, tìm những *đoạn tài liệu* gần nhất, rồi nhét mấy đoạn đó vào cho AI đọc trước khi trả lời.

Thấy chưa? Cùng một bộ khung "biến-thành-vector → tìm-vector-gần-nhất", chỉ khác *thứ gì* được biến thành vector.

## 2.7. ⚠️ Ba lỗi thường gặp (và cách tránh)

Ba cái bẫy này bắt gần như mọi người mới. Biết trước thì né được.

**Lỗi 1 — Lưu tensor thay vì mảng.** Quên `.arraySync()`, nhét thẳng tensor vào document. Kết quả: document chứa một object tensor vô dụng, tìm kiếm không ra gì. **Cách tránh:** sau mỗi `embed`, luôn chuyển sang mảng JS bằng `.arraySync()` (hoặc `await .array()`).

**Lỗi 2 — Số chiều không khớp.** USE ra 512 chiều, nhưng bạn quen tay khai `numDimensions: 1536` (con số của model OpenAI) → index dựng sai, tìm kiếm hỏng. **Cách tránh:** luôn khớp số chiều với đúng model đang dùng. USE → 512. OpenAI `text-embedding-3-small` → 1536. Nhớ kiểm tra tài liệu model.

**Lỗi 3 — Embed từng câu trong vòng lặp.** Gọi `model.embed()` cho từng câu một trong một vòng `for` → vừa chậm vừa dễ rò rỉ bộ nhớ. **Cách tránh:** batch — đưa cả mảng câu vào `model.embed(mảng)` một lần.

## 2.8. ✅ Self-check Intermediate

**Câu 1.** Vì sao phải gọi `.arraySync()` trước khi lưu kết quả `model.embed()` vào MongoDB?
> *Gợi ý:* Vì `embed()` trả về **tensor** (kiểu riêng của TensorFlow), không phải mảng JS. MongoDB chỉ hiểu mảng số thường, nên phải "mở gói" tensor thành mảng trước, không thì lưu ra rác. (Mục 2.3–2.4.)

**Câu 2.** USE ra vector bao nhiêu chiều? Trong index, `numDimensions` phải đặt bằng bao nhiêu, và vì sao?
> *Gợi ý:* **512 chiều** → `numDimensions: 512`. Phải khớp vì index cần chuẩn bị đúng số ô cho vector; khai lệch thì index sai. (Mục 2.5, 2.7.)

**Câu 3.** Embed theo batch khác embed từng câu trong vòng lặp ở điểm nào?
> *Gợi ý:* Batch đưa **cả mảng** câu vào một lần gọi → tận dụng tính toán song song, nhanh hơn và ít rủi ro rò rỉ bộ nhớ hơn so với gọi `embed()` lặp đi lặp lại từng câu. (Mục 2.4, 2.7.)

Vững ba câu này thì bạn đã *dùng* được vector trong MongoDB. Giờ ta chui xuống dưới nắp capo.

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu)

> Ở tầng này ta nhìn **xuống dưới bề mặt**: MongoDB thực sự cất mảng số ra sao, vì sao dùng cosine, cái bẫy bộ nhớ chết người của tensor, và chi phí thực của từng thao tác. Vẫn giải thích mọi thuật ngữ — chỉ là nội dung khó hơn.

## 3.1. MongoDB cất mảng vector ra sao? (và một cái giới hạn ẩn)

Ở Phần 1 ta nói "vector chỉ là một field mảng số". Giờ mổ xẻ *chính xác* nó nằm thế nào trên đĩa.

MongoDB lưu mọi dữ liệu dưới một định dạng nhị phân tên là **BSON**.

> **"BSON"** (viết tắt của *Binary JSON*, "JSON dạng nhị phân") là **cách MongoDB mã hoá dữ liệu thành các byte để cất trên đĩa**. Bạn quen JSON (dạng chữ, người đọc được như `{"name": "T-shirt"}`); BSON là bản "đóng gói thành byte" của nó, gọn và nhanh cho máy. Bạn không viết BSON bằng tay — MongoDB tự chuyển JSON/object của bạn thành BSON.

Trong BSON, vector của ta được lưu như một **"array of doubles"** — một mảng các số kiểu `double`.

> **"double"** là **một kiểu số thực chiếm 8 byte** (byte = đơn vị nhớ căn bản của máy tính). "Double" nghĩa là "độ chính xác kép" — nó lưu số lẻ với độ chính xác cao, tốn 8 byte mỗi số.

Từ đó suy ra một con số đáng nhớ. Một vector USE có 512 số, mỗi số 8 byte → **512 × 8 = 4096 byte ≈ 4KB cho mỗi vector** (chưa nén). Ghi nhớ con số **~4KB/vector** này, vì nó quyết định chi phí lưu trữ và bộ nhớ ở quy mô lớn (ta dùng lại ở tầng staff).

🧩 **[Ngoài bài gốc] — Cái giới hạn ẩn:** MongoDB có luật **mỗi document tối đa 16MB**. Một vector 4KB thì chẳng nhằm nhò gì. Nhưng nếu bạn nhét *nhiều* vector lớn vào cùng một document (ví dụ một bài viết dài bị cắt thành 500 đoạn, mỗi đoạn một vector), thì 500 × 4KB = 2MB — vẫn ổn, nhưng nếu vector to hơn (model 3072 chiều = ~24KB/vector) thì 500 đoạn đã ~12MB, sát trần. Bài học: **cân nhắc tách mỗi đoạn thành một document riêng** thay vì dồn hết vào một document.

## 3.2. Vì sao dùng cosine? Và "normalized" nghĩa là gì? 🧩

Đây là chỗ hơi khó — nói thẳng luôn: **chỗ này khó thật, và đây là lý do người ta hay nhầm.** Ta đi thật chậm.

Ta cần đo "hai vector gần nhau tới đâu". Có vài cách đo, hai cách phổ biến nhất là:

**Cách 1 — dot product (tích vô hướng).**

> **"dot product"** (tích vô hướng, còn gọi *inner product*) của hai vector = **nhân từng cặp số cùng vị trí rồi cộng tất cả lại**. Ví dụ hai vector `[1, 2]` và `[3, 4]` có dot product = `1×3 + 2×4 = 3 + 8 = 11`. Nó cho một con số duy nhất; số càng lớn thường nghĩa là hai vector càng "cùng hướng và cùng mạnh".

**Cách 2 — cosine similarity (độ tương đồng cosin).**

> **"cosine similarity"** = **dot product, nhưng đã chia cho độ dài của hai vector**, để chỉ còn đo *góc* giữa chúng chứ không quan tâm độ dài. Kết quả luôn nằm trong khoảng -1 đến 1: bằng 1 là cùng hướng hoàn toàn (giống nhau nhất), 0 là vuông góc (không liên quan), -1 là ngược hướng.

Vì sao cosine hay được chọn hơn? Vì nó **chỉ quan tâm *hướng* (ý nghĩa) chứ không bị đánh lừa bởi *độ dài* vector**. Hai câu cùng ý nhưng một câu dài một câu ngắn có thể cho vector dài ngắn khác nhau; cosine bỏ qua khác biệt độ dài đó, chỉ nhìn hướng — đúng cái ta cần.

Bây giờ tới chỗ khó: **USE trả về vector đã "normalized".**

> **"normalized"** (đã chuẩn hoá) nghĩa là **vector đã được chỉnh cho có độ dài bằng 1**. Hình dung: mọi vector đều bị "kéo hoặc nén" về cùng một độ dài chuẩn (dài đúng bằng 1), chỉ còn khác nhau ở hướng.

Hệ quả cực đẹp của việc này: **với vector đã normalized, dot product và cosine cho ra cùng thứ tự xếp hạng.** Lý do: cosine = dot product ÷ (độ dài × độ dài); mà nếu độ dài đều bằng 1 thì phép chia đó chia cho 1, tức *không đổi gì cả* → dot product = cosine. Vì USE đã normalized, bạn dùng `cosine` hay `dotProduct` đều cho kết quả tương đương (dotProduct nhanh hơn một chút vì bỏ được phép chia).

Và đây là cái bẫy khiến "người ta hay nhầm": nếu bạn dùng một model **CHƯA** normalized mà lại đo bằng dot product không chia độ dài, kết quả sẽ **sai một cách âm thầm** — không báo lỗi, chỉ là xếp hạng lệch, những thứ dài (vector có độ lớn cao) tự dưng được ưu ái. Nên quy tắc an toàn: **cứ chọn `cosine`**, vì nó tự chuẩn hoá, đúng dù model có normalized hay không.

## 3.3. Ví dụ chạy tay: tính cosine bằng số thật

Đừng chỉ nghe định nghĩa — ta tính tay một lần cho thấm. Dùng vector 2 chiều cho gọn.

Cho hai vector: `A = [3, 4]` và `B = [4, 3]`.

**Bước 1 — dot product:** `3×4 + 4×3 = 12 + 12 = 24`.

**Bước 2 — độ dài mỗi vector** (căn bậc hai của tổng bình phương):
- Độ dài A = √(3² + 4²) = √(9 + 16) = √25 = 5.
- Độ dài B = √(4² + 3²) = √(16 + 9) = √25 = 5.

**Bước 3 — cosine** = dot product ÷ (độ dài A × độ dài B) = 24 ÷ (5 × 5) = 24 ÷ 25 = **0.96**.

Kết quả 0.96 rất gần 1 → hai vector này **rất giống nhau về hướng**. Hợp lý, vì `[3,4]` và `[4,3]` gần như đối xứng, chỉ hơi lệch.

Giờ thử hai vector khác hướng: `A = [1, 0]` và `C = [0, 1]`. Dot product = `1×0 + 0×1 = 0`, độ dài đều là 1, cosine = 0 ÷ 1 = **0** → vuông góc, không liên quan. Đúng như định nghĩa.

Đây chính xác là phép tính mà `$vectorSearch` làm hàng loạt bên trong, chỉ khác là với 512 chiều thay vì 2. Bạn vừa tự tay làm điều mà cả hệ thống tìm kiếm làm.

## 3.4. Cái bẫy chết người của TensorFlow.js: bộ nhớ tensor 🧩

Đây là mục quan trọng nhất của Phần 3, và là lý do #1 khiến job embedding sập ở quy mô lớn. Đọc kỹ.

Nhắc lại: JavaScript có một cơ chế tự dọn rác tên là **garbage collector**.

> **"garbage collector"** (bộ dọn rác, viết tắt **GC**) là **phần của ngôn ngữ tự động thu hồi bộ nhớ của những thứ bạn không còn dùng nữa**. Trong JavaScript bình thường, bạn tạo một mảng rồi quên nó đi, GC sẽ tự dọn — bạn không phải lo.

Nhưng đây là chỗ éo le: **tensor của TensorFlow.js KHÔNG nằm trong tầm với của GC.** Vì lý do tốc độ, tfjs cất tensor ở vùng nhớ *bên ngoài* JavaScript (trong phần lõi C++/GPU). GC của JS **không thấy và không dọn được** vùng đó.

Hệ quả: nếu bạn cứ tạo tensor mà **không tự tay giải phóng**, chúng chất đống mãi, ăn hết RAM, và chương trình **sập vì hết bộ nhớ** — lỗi này có tên **OOM**.

> **"OOM"** (viết tắt của *Out Of Memory*, "hết bộ nhớ") là **lỗi khi chương trình xin thêm RAM nhưng không còn, buộc phải chết**. Với job embedding chạy hàng triệu câu, quên dọn tensor là "hẹn giờ" cho một cú OOM giữa chừng.

> **"memory leak"** (rò rỉ bộ nhớ) là **hiện tượng bộ nhớ bị chiếm dụng ngày một nhiều mà không được trả lại** — như cái bồn nước rò, cứ đầy dần rồi tràn. Quên dọn tensor chính là một memory leak.

Cách dọn: dùng **`.dispose()`** (giải phóng một tensor cụ thể) hoặc **`tf.tidy()`** (tự dọn mọi tensor tạo bên trong nó).

Nhìn cạnh nhau đoạn XẤU và đoạn TỐT:

```javascript
// ❌ XẤU: rò rỉ bộ nhớ khi lặp nhiều mẻ
for (const batch of batches) {
  const t = await model.embed(batch);   // tạo tensor mới mỗi vòng...
  save(t.arraySync());                   // ...dùng xong nhưng KHÔNG dispose -> chất đống -> OOM
}

// ✅ TỐT: dọn ngay sau khi dùng
for (const batch of batches) {
  const t   = await model.embed(batch);  // tạo tensor
  const arr = t.arraySync();             // moi mảng số ra
  t.dispose();                           // GIẢI PHÓNG tensor ngay -> RAM được trả lại
  save(arr);                             // lưu mảng (mảng JS thì GC lo được, không cần dispose)
}
```

> **"batches"** ở đây là **mảng các mẻ** — ta chia danh sách khổng lồ thành nhiều mẻ nhỏ (mỗi mẻ vài chục câu) rồi xử lý từng mẻ. Chia mẻ như vậy tránh nhồi tất cả vào bộ nhớ một lúc.

**Một lưu ý về `tf.tidy()`:** nó rất tiện — tự dispose mọi tensor tạo bên trong — **nhưng không dùng được với hàm async** (hàm có `await`). Mà `model.embed()` lại là async. Nên trong pipeline embedding thực tế, ta thường **dispose thủ công** như đoạn TỐT ở trên. Đây là một chi tiết nhỏ nhưng hay làm người mới bối rối, nên tôi nói rõ.

🧩 **[Ngoài bài gốc] — Cách kiểm tra rò rỉ:** gọi **`tf.memory()`** để xem hiện có bao nhiêu tensor đang sống và tốn bao nhiêu byte. Nếu con số cứ tăng đều qua mỗi mẻ mà không giảm, bạn đang rò rỉ — thiếu một `dispose` đâu đó. Đây là công cụ chẩn đoán số một khi job embedding phình bộ nhớ.

## 3.5. Chi phí thực: "store" rẻ, "index" mới đắt

Ở Phần 1 ta gộp "store và index". Ở tầng này phải tách bạch, vì **chi phí của chúng khác hẳn nhau**. Để nói về chi phí, cần một công cụ:

> **"Big-O"** là **cách ký hiệu ước lượng công sức (thời gian hoặc bộ nhớ) một thao tác tốn, theo kích thước dữ liệu N**. Ví dụ **O(1)** = "tốn công cố định, không phụ thuộc N" (nhanh nhất). **O(N)** = "công tăng tỉ lệ thuận với N" (gấp đôi dữ liệu, gấp đôi công). **O(N·log N)** = "hơi tệ hơn O(N) một chút, tăng nhanh hơn nhưng vẫn chấp nhận được". Bạn chỉ cần cảm giác so sánh này để đọc phần dưới.

**Store (chèn document):** mỗi lần chèn tốn cỡ **O(1)** — công gần như cố định cho mỗi document. Chèn rất rẻ. (Có một cái giá phụ: mỗi index bạn có sẽ làm việc chèn chậm hơn chút, vì chèn xong phải cập nhật cả index.)

**Index build (dựng chỉ mục vector):** đắt hơn nhiều. Vector index thường dùng một cấu trúc tên **HNSW**.

> **"HNSW"** (viết tắt *Hierarchical Navigable Small World*, tạm dịch "mạng lưới thế giới nhỏ điều hướng được, phân tầng") là **một cấu trúc dữ liệu dạng đồ thị giúp tìm vector gần nhất *rất nhanh* mà không phải so với toàn bộ**. Hình dung nó như một mạng lưới đường cao tốc nhiều tầng nối các vector: muốn tới vector gần nhất, bạn "phóng" qua đường cao tốc tầng cao rồi đi dần xuống đường nhỏ, thay vì đi bộ hỏi từng nhà. Bạn không cần tự cài HNSW — MongoDB làm hộ; chỉ cần biết index vector dựa trên nó.

Dựng HNSW tốn cỡ **O(N·log N)** thời gian và **tốn RAM** để giữ cái đồ thị. Đây là chi phí *một lần* (và mỗi lần dựng lại). Nên câu cửa miệng đáng nhớ: **"lưu thì rẻ, index mới là chỗ ngốn RAM và thời gian".**

Điều này dẫn tới một **best practice** (thực hành tốt) khi nạp dữ liệu lớn:

> **"best practice khi bulk load"**: **"bulk load"** = nạp một lượng lớn dữ liệu vào một lần. Khi bulk load, có kỹ thuật **chèn hết data trước, rồi mới dựng index sau** — thay vì vừa chèn vừa cập nhật index liên tục (rất tốn). Với MongoDB Atlas, việc dựng index chạy *bất đồng bộ ở nền* nên nó ít nhạy cảm với vấn đề này hơn một số database khác (ví dụ Cassandra, một database khác mà bạn có thể gặp ở bài sau, thì rất nên chèn trước index sau).

## 3.6. Vì sao batch nhanh hơn? (lời hứa từ Phần 2)

Ở Phần 2 tôi nợ bạn lý do "vì sao embed theo batch nhanh hơn từng câu". Trả nợ ở đây.

Bước sinh embedding là bước **CPU-bound** (hoặc GPU-bound nếu có GPU).

> **"CPU-bound"** nghĩa là **tốc độ bị giới hạn bởi sức tính toán của CPU** (bộ xử lý trung tâm), chứ không phải bởi mạng hay ổ đĩa. Việc sinh vector là hàng đống phép nhân cộng số — thuần tính toán — nên nó bị "trói" (bound) vào CPU. Ngược lại, `insertMany` vào Mongo lại là việc **I/O-bound** (bị trói vào tốc độ vào-ra dữ liệu qua mạng/đĩa).

Khi bạn đưa cả một mẻ câu vào `model.embed()` một lần, TensorFlow tận dụng **vectorization**.

> **"vectorization"** (véc-tơ hoá) ở đây nghĩa là **làm nhiều phép tính cùng lúc trên nhiều dữ liệu song song**, thay vì làm tuần tự từng cái. Phần cứng hiện đại (CPU/GPU) được thiết kế để "một lệnh xử lý cả một lô số một nhịp". Đưa cả mẻ vào giúp tfjs xếp gọn phép toán để tận dụng khả năng này → nhanh gấp nhiều lần so với gọi lẻ từng câu (mỗi lần gọi lẻ còn tốn chi phí "khởi động" lặp đi lặp lại).

Vậy nên: **embed theo mẻ lớn** (ví dụ 32–128 câu/mẻ) cho throughput cao. **`insertMany`** cũng batch để giảm số round-trip mạng. Batch ở cả hai đầu — đó là chìa khoá throughput.

> **"throughput"** (thông lượng) = **lượng việc làm xong trong một đơn vị thời gian**, ví dụ "số câu embed được mỗi giây". Throughput cao = chạy được nhiều việc nhanh. Đừng nhầm với "latency" (độ trễ của *một* việc) — ta sẽ phân biệt kỹ ở tầng staff.

## 3.7. ⚠️ Edge case (các trường hợp biên)

> **"edge case"** (nghĩa đen: "trường hợp ở rìa/biên") là **những tình huống hiếm, bất thường, nằm ở "mép" của cái bình thường** — dễ bị bỏ quên lúc code nhưng lại là nơi hệ thống hay vỡ. Staff engineer nổi tiếng ở chỗ *nghĩ tới edge case trước khi nó cắn*.

**Mô tả rỗng hoặc null.** `model.embed("")` (câu rỗng) vẫn trả về một vector, nhưng là vector *vô nghĩa*. Nếu bạn lỡ embed hàng loạt mô tả trong đó có cái rỗng, bạn cất rác vào kho. **Cách xử lý:** kiểm tra (validate) loại bỏ mô tả rỗng/null *trước khi* embed.

**Ngôn ngữ.** USE bản lite chủ yếu giỏi **tiếng Anh**. Đưa mô tả *tiếng Việt* vào, nó vẫn ra vector nhưng chất lượng kém, tìm kiếm lệch. **Cách xử lý:** nếu dữ liệu đa ngôn ngữ, dùng model **multilingual** (đa ngôn ngữ) như USE-multilingual, hoặc các model hiện đại như BGE-M3 (ta gặp ở tầng staff).

**Document vượt 16MB.** Như đã cảnh báo ở 3.1 — nhồi quá nhiều vector/field vào một document sẽ fail. **Cách xử lý:** tách nhỏ thành nhiều document.

**Đổi model về sau.** Đây là edge case đắt giá nhất. Vector do USE sinh (512 chiều) và vector do một model mới sinh (chiều khác, "hệ toạ độ" khác) **không so sánh được với nhau** — như đo bằng hai loại thước khác đơn vị. **Cách xử lý:** đổi model = **re-embed lại toàn bộ dữ liệu** + đổi `numDimensions` của index. Đây là quyết định lớn, ta bàn ở tầng staff.

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống & lãnh đạo kỹ thuật)

> Đây là phần phân biệt một kỹ sư *giỏi code* với một kỹ sư *nghĩ được cả hệ thống*. Ở đây ta ít nói về cú pháp, nhiều về **quy mô, chi phí, đánh đổi, và con người**. Vẫn giải thích mọi thuật ngữ.

## 4.1. Sai lầm chí mạng: đừng embed ngay trong request

Bài giảng gốc embed ngay trong script — hoàn hảo để học, nhưng **sai ở production**.

> **"production"** (môi trường chạy thật) là **hệ thống đang phục vụ người dùng thật**, đối lập với môi trường thử nghiệm/học tập. "Sai ở production" nghĩa là cách làm đó ổn khi demo nhưng gây họa khi có người dùng thật và dữ liệu lớn.

> **"request"** (yêu cầu) là **một lượt người dùng gọi tới hệ thống** — ví dụ bấm tìm kiếm, tải trang. Mỗi request cần được trả lời nhanh (thường trong vài chục đến vài trăm mili-giây), không thì người dùng thấy lag.

Vấn đề: sinh embedding cho *cả kho hàng triệu sản phẩm* là việc **rất nặng và lâu**. Nếu bạn nhét việc đó vào bên trong một request của người dùng, request sẽ treo hàng phút — thảm hoạ. Nên nguyên tắc số một ở tầm staff:

**Tách embedding của DỮ LIỆU ra thành một "offline pipeline" chạy nền, riêng khỏi luồng request.**

> **"offline pipeline"** ("đường ống chạy ngoài luồng") là **một quy trình xử lý chạy ở nền, không nằm trong lúc người dùng đang chờ**. "Offline" ở đây không phải "mất mạng", mà là "không gắn với một request cụ thể" — nó chạy theo lịch (ví dụ mỗi đêm) hoặc theo hàng đợi, thong thả.

Để dựng offline pipeline, người ta thường dùng **queue + worker**.

> **"queue"** (hàng đợi) là **một danh sách xếp hàng các việc cần làm**, ai tới trước làm trước. Các hệ thống queue phổ biến tên là **Kafka** hoặc **SQS** (bạn chỉ cần biết đó là "phần mềm chuyên giữ hàng đợi việc"). Ứng dụng bỏ việc "hãy embed sản phẩm X" vào queue rồi đi lo chuyện khác.

> **"worker"** (công nhân) là **một tiến trình chạy nền, liên tục lấy việc từ queue ra làm** — ở đây là lấy sản phẩm ra, embed theo mẻ, ghi vector vào Mongo. Muốn nhanh hơn thì chạy nhiều worker song song.

Và một tối ưu khổng lồ: **chỉ re-embed cái gì đã thay đổi.**

> **"re-embed"** = sinh lại embedding. Mẹo: lưu một **hash** của đoạn text. "**hash**" (băm) là **một chuỗi ngắn tính ra từ nội dung, đổi nội dung thì hash đổi**; như "dấu vân tay" của văn bản. Trước khi embed, so hash: nếu text không đổi (hash y cũ) thì **bỏ qua, khỏi embed lại** → tiết kiệm compute khổng lồ. ("**compute**" = sức tính toán, và ở đây cũng ngụ ý *tiền* trả cho sức tính toán đó.)

Chốt lại ranh giới vàng: **embedding cho DỮ LIỆU thì làm offline (nấu sẵn); embedding cho CÂU TRUY VẤN của người dùng thì làm realtime (làm nóng khi khách gọi).** Câu truy vấn phải embed ngay lúc đó vì bạn không biết trước khách sẽ gõ gì; nhưng chỉ một câu ngắn nên nhanh. Còn cả kho data thì nấu sẵn từ trước.

## 4.2. Chọn model embedding: USE có còn hợp không? 🧩

USE ra đời năm 2018, tiện vì **local + free + 512 chiều nhẹ**. Nhưng nó **đã cũ** — chất lượng ngữ nghĩa thua xa các model 2026. Ở tầm staff, chọn model là một *quyết định kiến trúc* có hệ quả dài hạn, không phải chuyện gõ import.

🧩 **[Ngoài bài gốc] — Bức tranh model năm 2026** (đã tra cứu cập nhật):

| Model | Số chiều | Điểm mạnh | Điểm yếu |
|---|---|---|---|
| **USE (tfjs)** | 512 | Local, free, nhẹ, chạy ngay trong Node | Cũ (2018), chủ yếu tiếng Anh, chất lượng vừa |
| **BGE-M3** (self-host) | 1024 | Free, đa ngôn ngữ (100+), chất lượng ngang API thương mại | Phải tự host, cần GPU cho throughput cao |
| **OpenAI text-embedding-3** (small/large) | 1536 / tới 3072 (chỉnh được) | Chất lượng cao, gọi API tiện, chỉnh chiều được | Trả phí theo token, **gửi dữ liệu ra ngoài** |
| **Voyage 4** (voyage-4 / -lite / -nano) | tuỳ biến | Tối ưu retrieval, mạnh với code/kỹ thuật; native trong Atlas qua `autoEmbed`; cả họ dùng chung không gian vector nên index bằng model to, query bằng model nhỏ được | Trả phí (bản API) |

> "**token**" là **đơn vị chữ mà model tính tiền/đo độ dài** — cỡ một mẩu từ (một từ tiếng Anh thường là 1–2 token). "Trả phí theo token" nghĩa là bạn trả tiền tỉ lệ với lượng chữ đem đi embed.

> "**self-host**" (tự vận hành) = **bạn tự tải model về chạy trên máy chủ của mình**, thay vì gọi API của người khác. Đổi lại: bạn kiểm soát dữ liệu và không trả phí theo token, nhưng phải tự lo hạ tầng (đặc biệt là GPU).

**Quyết định kiểu staff:** dữ liệu nhạy cảm hoặc cần siết chi phí lâu dài → self-host (BGE-M3). Cần chất lượng cao mà nhanh gọn, chấp nhận trả phí và gửi data ra ngoài → OpenAI/Voyage. Đang học hoặc prototype tiếng Anh, muốn free tuyệt đối → USE vẫn ổn.

Và luôn nhắc lại cái giá ẩn: **đổi model = re-embed toàn bộ kho + đổi `numDimensions`.** Đây là lý do phải chọn kỹ *ngay từ đầu* — chọn sai, một năm sau sửa là re-embed hàng chục triệu bản ghi, tốn tiền và thời gian.

## 4.3. Thiết kế một recommendation system (ứng dụng #1 của bài)

Bài giảng coi recommendation là ứng dụng số một, nên ta phác kiến trúc của nó. Có ba mảnh:

**Item embeddings (vector cho từng món hàng/nội dung).** Một offline job embed đặc trưng của mỗi sản phẩm (mô tả, có khi cả ảnh) → lưu vào Mongo kèm vector index. Đây là phần "nấu sẵn", cập nhật khi có hàng mới hoặc hàng đổi.

**User embeddings (vector cho từng người dùng).** Tổng hợp từ lịch sử tương tác — ví dụ **lấy trung bình vector của những món người đó đã thích/mua**. Vector này đại diện cho "gu" của người dùng, cập nhật định kỳ.

**Serving (lúc phục vụ).**

> "**serving**" (phục vụ) = **lúc hệ thống thực sự trả kết quả cho người dùng đang online**. Khi user vào, ta lấy vector "gu" của họ → `$vectorSearch` tìm những item có vector gần nhất → kèm `filter` (còn hàng, chưa xem) → trả về danh sách gợi ý.

Ở đây có một **đánh đổi** đáng cân:

> Nhắc lại cho chắc: "**trade-off**" (đánh đổi) là **tình huống được cái này thì mất cái kia, không có lựa chọn hoàn hảo** — cốt lõi tư duy staff là *nêu rõ và chọn có chủ đích*, thay vì giả vờ có giải pháp thần thánh.

Đánh đổi cụ thể: tính vector user **realtime** (ngay lúc họ vào) thì *chính xác, tươi mới* nhưng *tốn compute mỗi lần*; còn **precompute** (tính sẵn từ trước, lưu lại) thì *rẻ* nhưng *hơi cũ*. Cách phổ biến: **precompute + cache**.

> "**precompute**" = tính sẵn trước, để dành. "**cache**" (bộ nhớ đệm) là **kho tạm giữ sẵn kết quả đã tính, để lần sau lấy ngay khỏi tính lại**. Precompute vector user rồi cache lại → phục vụ nhanh, chấp nhận nó "cũ" vài giờ.

## 4.4. Chi phí, độ trễ, độ tin cậy, giám sát

Staff engineer phải trả lời được "cái này tốn gì và hỏng thế nào", không chỉ "nó chạy không". Bốn góc nhìn:

**Cost (chi phí).** Khoản lớn nhất thường là **compute để sinh embedding** (nhất là khi dùng API trả phí theo token). Kế đến là **RAM giữ index HNSW**. Cắt chi phí bằng: chỉ embed cái đổi (mục 4.1), batch, **quantization**, và cache.

> "**quantization**" (lượng tử hoá) là **kỹ thuật nén vector bằng cách lưu mỗi số bằng ít bit hơn** — ví dụ thay vì 8 byte/số (double), dùng 1 byte hoặc thậm chí 1 bit. Đổi lại độ chính xác giảm chút nhưng **tiết kiệm bộ nhớ và tăng tốc tìm kiếm rất nhiều**. MongoDB 2026 hỗ trợ tự động quantization (scalar và binary). Đây là cần câu cứu chi phí RAM khi bạn có hàng chục triệu vector.

**Latency (độ trễ).**

> "**latency**" (độ trễ) = **thời gian để xong MỘT việc** (khác throughput = số việc/giây). Ví dụ "một lần tìm kiếm mất 40ms" là nói về latency.

Với USE chạy local, embed một câu truy vấn tốn cỡ ~10–50ms, `$vectorSearch` tốn thêm ~10–50ms. Một lợi thế *thật sự* của USE local so với model API: **không có network latency** (độ trễ do phải gọi qua mạng tới máy chủ bên ngoài) và **không gửi dữ liệu ra ngoài**. Với API, mỗi lần embed là một chuyến khứ hồi qua Internet, cộng thêm hàng chục–trăm mili-giây.

**Reliability & failure modes (độ tin cậy & các kiểu hỏng).**

> "**reliability**" (độ tin cậy) = **hệ thống chạy đúng và không sập ra sao qua thời gian**. "**failure mode**" (kiểu hỏng) = **một cách cụ thể mà hệ thống có thể hỏng**. Liệt kê trước các kiểu hỏng là dấu hiệu của tư duy staff.

Vài failure mode đặc thù bài này: job embedding **rò rỉ bộ nhớ** (quên `dispose`) → OOM giữa chừng (đã bàn ở 3.4); **tải model fail** → cần thử lại (retry) hoặc có phương án dự phòng (fallback); **đổi model** làm index cũ hỏng vì lệch chiều.

**Monitoring (giám sát).**

> "**monitoring**" (giám sát) = **theo dõi các chỉ số sức khoẻ của hệ thống theo thời gian thực** để phát hiện sự cố sớm. Không giám sát thì bạn chỉ biết hỏng khi người dùng la làng.

Nên theo dõi: throughput embedding (số câu/giây), bộ nhớ tfjs (số tensor đang sống qua `tf.memory()` — cảnh báo rò rỉ), tỉ lệ embed fail, và **độ tươi** của item/user embeddings (dữ liệu đã cũ bao lâu chưa cập nhật).

## 4.5. Ảnh hưởng tổ chức: giải thích cho người không rành kỹ thuật

Đây là kỹ năng staff thuần tuý: **dịch chuyện kỹ thuật thành chuyện kinh doanh**.

Đừng bao giờ nói với sếp sản phẩm hay giám đốc: "chúng ta dùng tensor 512 chiều với cosine similarity". Họ không quan tâm, và bạn làm họ thấy mù mờ. Hãy nói thế này:

> *"Mỗi sản phẩm được gắn một 'dấu vân tay ý nghĩa'. Nhờ đó hệ thống gợi ý được đồ tương tự và tìm được ngay cả khi khách gõ mô tả mơ hồ — đúng thứ giữ khách ở lại lâu hơn và mua nhiều hơn."*

Chú ý cách nói trên gắn thẳng vào **kết quả kinh doanh**: **conversion** (tỉ lệ khách ghé thành khách mua) và **engagement** (mức độ khách tương tác, ở lại). Đó là ngôn ngữ mà người không kỹ thuật hiểu và quan tâm.

Và staff phải **nêu ra các chi phí ẩn để cả tổ chức quyết định cùng nhau**: ai sẽ chạy job embedding, chạy khi nào, tốn bao nhiêu compute, và kế hoạch re-embed khi đổi model là gì. Đặc biệt, quyết định **self-host model hay dùng API** không chỉ là quyết định kỹ thuật — nó là quyết định về **ngân sách + bảo mật dữ liệu + nhân sự** (self-host cần người vận hành GPU). Cân những thứ đó là việc của staff, không phải của một junior chỉ lo code chạy.

## 4.6. 📐 Câu hỏi system design mẫu + hướng trả lời staff

> "**system design**" (thiết kế hệ thống) là **dạng câu hỏi phỏng vấn yêu cầu bạn phác kiến trúc một hệ thống lớn**, kiểm tra tư duy tổng thể chứ không phải code lặt vặt. Cách trả lời staff đi theo khung: **clarify → thiết kế → scale → trade-off**.

**Đề bài:** *"Thiết kế chức năng tìm kiếm sản phẩm + gợi ý 'sản phẩm tương tự' cho một sàn thương mại điện tử có 10 triệu SKU, mỗi sản phẩm có mô tả + ảnh, cập nhật hàng ngày."*

> "**SKU**" (viết tắt *Stock Keeping Unit*) = **một mã định danh cho một loại hàng cụ thể trong kho**. "10 triệu SKU" nghĩa là 10 triệu mặt hàng khác nhau.

**Bước 1 — Clarify (làm rõ đề trước khi vẽ).** Staff không lao vào vẽ ngay; họ hỏi lại: Tìm theo *chữ*, theo *ảnh*, hay cả hai? Mỗi ngày bao nhiêu sản phẩm đổi? Có cần lọc theo giá/kho/thương hiệu không? Mục tiêu độ trễ là bao nhiêu (ví dụ dưới 100ms)? Hỏi rõ chứng tỏ bạn hiểu rằng *thiết kế phụ thuộc vào yêu cầu*.

**Bước 2 — Embedding pipeline (offline).** Một job hàng đêm chỉ embed **những sản phẩm mới hoặc vừa đổi** (so hash để bỏ qua cái không đổi). Mô tả → text embedding; ảnh → **image embedding** bằng một model như **CLIP**.

> "**CLIP**" là **một model biến cả ảnh lẫn chữ vào *cùng một* không gian vector**, nhờ vậy có thể tìm ảnh bằng câu chữ và ngược lại. Bạn chỉ cần biết: có model chuyên embed ảnh, và CLIP là cái kinh điển.

Ghi vector vào document Mongo. Dùng queue + nhiều worker chạy theo mẻ, và **nhớ `dispose` tensor** để không OOM (bài học xương máu từ Phần 3).

**Bước 3 — Store + index.** Vector nằm ngay trong document sản phẩm (tận dụng ưu điểm "vector cạnh dữ liệu" của Mongo). Index khai `numDimensions` khớp model, và khai `price`, `brand`, `inStock` là các field `filter` để lọc trước.

**Bước 4 — Serving.** Câu tìm (chữ hoặc ảnh) → embed **realtime** bằng đúng model đã dùng lúc lưu → `$vectorSearch` + pre-filter → trả kết quả. Mẹo hay: **"sản phẩm tương tự" = lấy chính embedding của sản phẩm đang xem làm câu truy vấn** — khỏi cần tính gì mới.

**Bước 5 — Scale + trade-off.**

> "**scale**" (mở rộng quy mô) = **làm cho hệ thống gánh được nhiều dữ liệu/người dùng hơn**. Có "**scale dọc**" (vertical: máy khoẻ hơn) và "**scale ngang**" (horizontal: thêm nhiều máy). "**bottleneck**" (điểm nghẽn) là **chỗ chậm nhất kìm cả hệ thống** — như cổ chai làm nước chảy chậm.

Tính nhanh trước mặt người phỏng vấn: 10 triệu vector × 4KB ≈ **40GB chỉ riêng vector** → nếu RAM căng thì dùng **quantization** để nén. Với các sản phẩm bán chạy (top), **precompute sẵn "sản phẩm tương tự" và cache** để phục vụ tức thì; phần đuôi dài (long-tail, tức vô số sản phẩm ít người xem) thì tính khi cần. Chọn mức **recall** khoảng ~97%.

> "**recall**" (độ bao phủ) ở đây = **tỉ lệ tìm đúng được những kết quả thực sự gần nhất**. Vì `$vectorSearch` là *gần đúng* (ANN) để đổi lấy tốc độ, nó có thể bỏ sót vài kết quả; recall 97% nghĩa là bắt được 97% số đáng ra phải bắt. Đây chính là đánh đổi tốc độ ↔ chính xác đã nhắc ở Phần 2 (`numCandidates`).

> Nhân tiện: "**ANN**" (*Approximate Nearest Neighbor*, "hàng xóm gần nhất gần đúng") là **cách tìm nhanh nhưng chấp nhận sai sót nhỏ**, đối lập với "**ENN**" (*Exact*, chính xác tuyệt đối nhưng phải quét hết, chậm). HNSW là một thuật toán ANN. MongoDB cho chọn cả hai; production gần như luôn dùng ANN.

**Câu chốt ăn điểm** trong phần trả lời: *"Tôi embed offline chỉ những cái thay đổi để cắt chi phí, giữ vector nằm cạnh dữ liệu để lọc giá/kho trong cùng một truy vấn, và cache 'sản phẩm tương tự' cho nhóm ít truy cập."* Ba ý đó — **tách offline/realtime, chỉ re-embed cái đổi, tận dụng vector-cạnh-dữ liệu của Mongo** — là dấu hiệu bạn tư duy ở tầm staff chứ không chỉ biết gọi API.

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN (Interview Cheatsheet)

> Phần này để ôn nhanh ngay trước buổi phỏng vấn. Mọi thuật ngữ đã được giải thích ở các phần trên; đây chỉ là bản rút gọn để tra.

## 5.1. Keywords bắt buộc nhớ

| Keyword | Định nghĩa 1 dòng |
|---|---|
| **embedding** | Vector (dãy số) đại diện cho ý nghĩa của một câu/ảnh/vật. |
| **vector / semantic search** | Tìm theo *ý nghĩa* (vector gần nhau) thay vì theo *chữ*. |
| **unstructured data** | Dữ liệu không dạng bảng: văn bản tự do, ảnh, video, hành vi. |
| **document / field / collection** | Bản ghi / thuộc tính trong bản ghi / nhóm nhiều bản ghi. |
| **TensorFlow.js (tfjs)** | Thư viện chạy model học máy bằng JavaScript. |
| **`tfjs-node`** | Bản Node dùng lõi C++, nhanh hơn tfjs thuần JS. |
| **USE** | Universal Sentence Encoder — model biến câu → vector **512 chiều**, local & free. |
| **model.embed(texts)** | Trả về một **tensor** [n, 512], KHÔNG phải mảng JS. |
| **tensor** | Kiểu dữ liệu số của TensorFlow; phải chuyển sang mảng trước khi lưu. |
| **`.arraySync()` / `.array()`** | Chuyển tensor → mảng JS để lưu vào Mongo. |
| **`.dispose()` / `tf.tidy()`** | Giải phóng bộ nhớ tensor (tránh memory leak/OOM). |
| **`insertMany`** | Chèn nhiều document một lần (batch, ít round-trip). |
| **BSON** | Định dạng nhị phân MongoDB dùng để lưu; vector = array of doubles (~4KB/512-dim). |
| **numDimensions** | Số chiều index, phải khớp model; USE = **512**. |
| **cosine / dot product** | Cách đo độ giống; USE đã normalized nên hai cái tương đương. |
| **normalized** | Vector có độ dài = 1 → dot product = cosine. |
| **HNSW / ANN** | Cấu trúc/thuật toán tìm gần đúng cực nhanh (đánh đổi recall lấy tốc độ). |
| **`$vectorSearch`** | Giai đoạn aggregation của Mongo để tìm vector gần nhất. |
| **numCandidates / limit** | Số ứng viên xét / số kết quả trả (đánh đổi chính xác ↔ tốc độ). |
| **quantization** | Nén vector (ít bit hơn) để tiết kiệm RAM, tăng tốc. |
| **offline embedding pipeline** | Sinh embedding cho data theo mẻ, ngoài luồng request. |
| **recommendation system** | Ứng dụng #1: gợi ý item gần vector "gu" của user. |
| **latency vs throughput** | Thời gian một việc vs số việc mỗi giây. |

## 5.2. Core concepts (nếu chỉ được nhớ vài điều)

1. Vector lưu **ngay trong document** như một field mảng số — không cần kho riêng.
2. Ứng dụng: recommendation, e-commerce search, content retrieval, image/video, chatbot/RAG — tất cả xử lý **unstructured data**, tìm theo **ý nghĩa**.
3. Pipeline Node: load USE → `embed(descriptions)` → **`.arraySync()`** → ghép vào doc → `insertMany`.
4. `model.embed()` trả về **tensor**, phải chuyển sang mảng JS trước khi lưu.
5. USE ra **512 chiều** → `numDimensions: 512`; đã normalized nên cosine ≈ dot product.
6. **`.dispose()` / `tf.tidy()`** để tránh memory leak — cái bẫy lớn nhất của tfjs ở quy mô lớn.
7. **Batch** cả lúc embed lẫn lúc insert; đừng làm từng cái trong vòng lặp.
8. Ở production: **embed data offline, chỉ re-embed cái đổi**; embed query realtime.
9. Đổi embedding model = re-embed toàn bộ + đổi `numDimensions` → chọn kỹ từ đầu.
10. Store rẻ (O(1)); **index HNSW mới là chỗ ngốn RAM/thời gian** (O(N·log N)).

## 5.3. Mental models / analogy (để trả lời trôi chảy, gây ấn tượng)

- **"Dán nhãn toạ độ vào mỗi món hàng":** vector = dấu vân tay ý nghĩa gắn vào document; tìm kiếm = so nhãn toạ độ.
- **Tensor như đồ mượn thư viện:** dùng xong phải trả (`dispose`), không thì kho (RAM) đầy → OOM.
- **Embed offline vs realtime = nấu sẵn (data) vs làm nóng khi khách gọi (query).**
- **Recommendation = tìm hàng xóm gần nhất của vector "gu" bạn trên bản đồ nội dung.**
- **cosine = chỉ nhìn *hướng*, bỏ qua *độ dài* — nên không bị câu dài/ngắn đánh lừa.**

## 5.4. Code cần thuộc lòng

**(a) Sinh + lưu embedding (Node, rút gọn):**
```javascript
const model   = await use.load();
const t       = await model.embed(descriptions);  // tensor [n,512]
const vectors = t.arraySync();                     // -> mảng JS
t.dispose();                                       // dọn bộ nhớ tensor
const docs = productData.map((p, i) => ({ ...p, embedding: vectors[i] }));
await col.insertMany(docs);
```

**(b) Tạo index cho USE (512 chiều):**
```javascript
await col.createSearchIndex({
  name: "vector_index", type: "vectorSearch",
  definition: { fields: [
    { type: "vector", path: "embedding", numDimensions: 512, similarity: "cosine" }
  ]}
});
```

**(c) Cosine bằng tay (interviewer rất hay bắt viết, kể cả bằng JS):**
```javascript
const cosine = (a, b) => {
  let dot = 0, na = 0, nb = 0;
  for (let i = 0; i < a.length; i++) {
    dot += a[i] * b[i];   // tích vô hướng
    na  += a[i] ** 2;      // bình phương độ dài a
    nb  += b[i] ** 2;      // bình phương độ dài b
  }
  return dot / (Math.sqrt(na) * Math.sqrt(nb));  // chia cho tích hai độ dài
};
```

## 5.5. Câu hỏi phỏng vấn thường gặp + gợi ý trả lời

**1. "Vector search dùng vào việc gì trong thực tế?"**
> Recommendation, e-commerce search, content retrieval, image/video search, chatbot/RAG. Điểm chung: dữ liệu unstructured, tìm theo ý nghĩa.

**2. "`model.embed()` trả về gì, lưu vào Mongo thế nào?"** *(bẫy tfjs)*
> Trả về **tensor**, không phải mảng. Phải `.arraySync()` / `await .array()` để lấy mảng số rồi mới ghép vào document.

**3. "tfjs của bạn xử lý 1 triệu mô tả thì crash, vì sao?"** *(bẫy bộ nhớ)*
> Không `dispose()` tensor → memory leak (tensor nằm ngoài garbage collector của JS) → OOM. Sửa: `dispose()` sau mỗi mẻ, hoặc `tf.tidy()` (nhưng tidy không dùng được với async).

**4. "USE ra bao nhiêu chiều, ảnh hưởng gì?"**
> 512 chiều → `numDimensions: 512`. USE đã normalized nên cosine ≈ dot product.

**5. "Embedding nên chạy ở đâu — trong request hay offline?"** *(câu staff)*
> Data: offline batch pipeline, chỉ re-embed cái đổi. Query: realtime. Không bao giờ embed cả catalog trong luồng request.

**6. "USE cũ rồi, khi nào vẫn nên dùng, khi nào nên đổi?"** *(trade-off)*
> Dùng khi cần local/free/nhẹ, tiếng Anh, chất lượng vừa đủ. Đổi (BGE-M3 self-host, OpenAI, Voyage) khi cần chất lượng cao hoặc đa ngôn ngữ — nhớ đổi model = re-embed toàn bộ + đổi numDimensions.

**7. "Thiết kế recommendation system với MongoDB?"** *(system design)*
> Item embeddings (offline) + user embeddings (tổng hợp lịch sử) → `$vectorSearch` tìm item gần vector user + filter. Precompute + cache cho scale.

**8. "Store và index khác nhau về chi phí thế nào?"** *(bẫy về hiểu sâu)*
> Store gần O(1), rất rẻ. Index HNSW ~O(N·log N) và ngốn RAM giữ đồ thị. Bulk load lớn thì cân nhắc chèn data trước, dựng index sau.

## 5.6. One-liner đắt giá (câu chốt ngắn, sắc, thể hiện độ sâu)

- *"Vector không cần kho riêng — trong MongoDB nó chỉ là một field nằm cạnh giá và tồn kho."*
- *"`model.embed()` cho bạn tensor, không phải mảng — quên `.arraySync()` là lưu rác."*
- *"Trong TensorFlow.js, tensor không tự dọn — quên `dispose` là hẹn giờ cho một cú OOM."*
- *"Embed data thì nấu sẵn offline, embed query thì làm nóng khi khách gọi."*
- *"Đổi embedding model là re-embed cả kho — quyết định một lần, trả giá toàn tập."*
- *"USE local thắng API ở một điểm rất thật: không có network latency và không gửi data ra ngoài."*
- *"Store thì rẻ, index mới là chỗ đốt RAM — nên với bulk load hãy chèn trước, index sau."*

---

## 📌 Ghi chú cập nhật (tra cứu giữa năm 2026)

- **USE** vẫn xuất **512 chiều** và **xấp xỉ normalized**; gói `@tensorflow-models/universal-sentence-encoder` là bản tfjs của USE lite. Model này khá cũ (2018) — tốt để **học và nắm bản chất**, nhưng cho production cân nhắc **BGE-M3** (self-host, đa ngôn ngữ), **OpenAI text-embedding-3** (chỉnh chiều được, 1536/3072), hoặc họ **Voyage 4** (ra tháng 1/2026; voyage-4/-lite/-nano dùng chung không gian vector, tối ưu retrieval, mạnh với code).
- 🧩 **MongoDB `autoEmbed`:** Atlas nay cho phép **lưu text thô và để MongoDB tự sinh embedding** bằng model Voyage native (khai `type: "autoEmbed"` trong index, và `query: { text: "..." }` khi tìm) — bỏ qua được cả bước TensorFlow.js. Tiện cho prototype; vẫn nên tự chủ embedding khi cần free tuyệt đối hoặc giữ dữ liệu trong nhà.
- API cốt lõi **không đổi**: `createSearchIndex` với `type: "vectorSearch"`, `numDimensions` khớp model, `similarity: "cosine"`, rồi `$vectorSearch` (chọn ANN cho nhanh, hoặc ENN cho chính xác tuyệt đối) trong aggregation pipeline. `insertMany` + embedding theo mẻ vẫn là chuẩn cho throughput.
- Luôn **quản lý bộ nhớ tensor** (`dispose`/`tidy`, kiểm tra `tf.memory()`) khi xử lý dataset lớn.
- **quantization** (scalar/binary) trong Atlas là công cụ chính để cắt chi phí RAM khi vector lên hàng chục triệu.
- Trước khi lên production, luôn đối chiếu tài liệu chính thức mới nhất (README của tfjs-models USE và `mongodb.com/docs`), vì phiên bản và tính năng có thể đổi tiếp sau thời điểm này.
