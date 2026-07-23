# Vector Search trong MongoDB Atlas — Giáo trình SIÊU DỄ HIỂU
*Vector Search in MongoDB Atlas — A Super Easy Course*

### Từ người-chưa-biết-gì → Staff Engineer (giải thích tận gốc mọi thuật ngữ, kèm lab chạy được)
*From absolute beginner → Staff Engineer (every term explained from the root, with a runnable lab)*

> **Nguồn — nguồn tài liệu**  
> *Source*
>
> Tài liệu này dựa trên bài giảng *"Vector Search in MongoDB"*.  
> *This material is based on the lecture "Vector Search in MongoDB".*
>
> Bài giảng đó đi theo một quy trình 5 bước.  
> *That lecture follows a five-step process.*
>
> Bước 1 là chuẩn bị data model — mô hình dữ liệu.  
> *Step 1 is preparing the data model.*
>
> Bước 2 là sinh embedding — vector biểu diễn ý nghĩa.  
> *Step 2 is generating embeddings.*
>
> Bước 3 là tạo vector search index — chỉ mục tìm kiếm vector.  
> *Step 3 is creating the vector search index.*
>
> Bước 4 là truy vấn bằng `$vectorSearch`.  
> *Step 4 is querying with `$vectorSearch`.*
>
> Bước 5 là filtering — lọc kết quả.  
> *Step 5 is filtering.*
>
> **Bản này khác gì bài gốc?**  
> *How does this version differ from the original talk?*
>
> Bài gốc rất cô đọng.  
> *The original talk is very condensed.*
>
> Bài gốc giả định bạn đã biết nhiều thứ.  
> *The original talk assumes you already know a lot.*
>
> Ví dụ là aggregation pipeline, OLTP, token và cosine.  
> *Examples include aggregation pipeline, OLTP, token and cosine.*
>
> Bản này viết **chậm hơn, dài hơn**.  
> *This version is written more slowly and at greater length.*
>
> Bản này **dừng lại giải thích mọi thuật ngữ ngay lần đầu nó xuất hiện**.  
> *This version stops to explain every term at its first appearance.*
>
> Bản này có một ví dụ **tính tay bằng số thật**.  
> *This version includes an example worked out by hand with real numbers.*
>
> Ví dụ đó cho bạn *nhìn thấy* dữ liệu biến đổi.  
> *That example lets you see the data being transformed.*
>
> Chỗ đào sâu vượt ra ngoài bài gốc được đánh dấu 🧩 **[Ngoài bài gốc]**.  
> *Deep dives beyond the original talk are marked 🧩 **[Beyond the original]**.*
>
> Thông tin sản phẩm được đối chiếu tài liệu MongoDB Atlas giữa năm 2026.  
> *Product details are checked against the MongoDB Atlas documentation of mid-2026.*
>
> ⚠️ **Đính chính bài gốc**  
> *⚠️ **Correction to the original talk***
>
> Video nhắc *"GPT-3"* làm model sinh embedding.  
> *The video mentions "GPT-3" as the model that generates embeddings.*
>
> Đây là thông tin cũ và sai.  
> *This information is outdated and wrong.*
>
> GPT-3 là model **sinh chữ (text generation)**.  
> *GPT-3 is a text generation model.*
>
> GPT-3 không phải model **sinh embedding**.  
> *GPT-3 is not an embedding model.*
>
> Model embedding đúng hiện nay của OpenAI là **`text-embedding-3-small`**.  
> *The correct OpenAI embedding model today is **`text-embedding-3-small`**.*
>
> Model đó có 1536 chiều.  
> *That model has 1536 dimensions.*
>
> Một model đúng khác là **`text-embedding-3-large`**.  
> *Another correct model is **`text-embedding-3-large`**.*
>
> Model đó có 3072 chiều.  
> *That model has 3072 dimensions.*
>
> Giáo trình này dùng thông tin cập nhật.  
> *This course uses the updated information.*

---

# Phần 0 — 🗺️ Bản đồ bài học (Overview)
*Part 0 — 🗺️ Lesson map (Overview)*

**Câu tóm tắt siêu đơn giản**  
*A super simple summary*

Bài này dạy bạn cách biến MongoDB thành một cỗ máy **"tìm theo ý nghĩa"**.  
*This lesson teaches you to turn MongoDB into a "search by meaning" machine.*

Cỗ máy đó tìm ra sản phẩm, bài viết hay tấm ảnh *"na ná ý bạn muốn"*.  
*That machine finds products, articles or images close to what you have in mind.*

Nó làm được việc đó cả khi bạn **không gõ đúng từ khoá**.  
*It does this even when you do not type the exact keyword.*

Hãy hình dung bạn nói với một nhân viên bán hàng.  
*Imagine you speak to a shop assistant.*

Bạn nói *"tôi cần cái laptop nhẹ, pin trâu"*.  
*You say "I need a light laptop with great battery life".*

Họ hiểu ý bạn ngay.  
*They understand you right away.*

Họ chỉ cho bạn đúng món hàng.  
*They point you to the right item.*

Họ không bắt bạn đọc đúng mã sản phẩm.  
*They do not make you recite the exact product code.*

Bạn có thể chưa hiểu vài từ ở trên như "MongoDB" hay "embedding".  
*You may not understand a few words above, such as "MongoDB" or "embedding".*

Điều đó hoàn toàn bình thường.  
*That is completely normal.*

Phần 1 sẽ giải thích từng chữ một.  
*Part 1 will explain them one word at a time.*

Phần 1 không bỏ sót thuật ngữ nào.  
*Part 1 leaves out no term.*

**Sau khi học xong, bạn sẽ làm được những việc sau.**  
*After finishing, you will be able to do the following.*

Bạn thực hiện đủ **5 bước** để dựng vector search trên MongoDB Atlas.  
*You will carry out all five steps to build vector search on MongoDB Atlas.*

Bạn hiểu *lý do* tồn tại của từng bước.  
*You will understand why each step exists.*

Bạn không học vẹt.  
*You will not learn by rote.*

Bạn viết code **chạy thật từ đầu đến cuối**.  
*You will write code that really runs from end to end.*

Code đó sinh embedding cho dữ liệu.  
*That code generates embeddings for the data.*

Code đó nhét dữ liệu vào database.  
*That code inserts the data into the database.*

Code đó tạo index.  
*That code creates the index.*

Code đó truy vấn có kèm điều kiện lọc.  
*That code queries with filter conditions.*

Bạn chọn đúng model để sinh embedding.  
*You will choose the right model for generating embeddings.*

Lựa chọn gồm OpenAI, Hugging Face và Voyage.  
*The options include OpenAI, Hugging Face and Voyage.*

Bạn né được những lỗi *"im lặng"*.  
*You will avoid "silent" errors.*

Lỗi im lặng không báo gì cả.  
*A silent error reports nothing at all.*

Lỗi im lặng vẫn cho ra kết quả rác.  
*A silent error still produces garbage results.*

Bạn tinh chỉnh các tham số quan trọng như `numCandidates`.  
*You will tune important parameters such as `numCandidates`.*

Bạn chọn giữa "nhanh gần đúng" và "chậm chính xác".  
*You will choose between "fast and approximate" and "slow and exact".*

Bạn dùng kỹ thuật nén — quantization.  
*You will use the compression technique called quantization.*

Kỹ thuật đó cho bạn chạy ở quy mô hàng tỷ bản ghi.  
*That technique lets you run at a scale of billions of records.*

Bạn thiết kế một hệ thống thật ở tầm staff engineer.  
*You will design a real system at staff engineer level.*

Ví dụ là hệ thống tìm ảnh giống nhau hoặc chatbot đọc tài liệu.  
*Examples are an image similarity system or a document-reading chatbot.*

Bạn trả lời phỏng vấn về chủ đề này một cách trôi chảy.  
*You will answer interview questions on this topic fluently.*

**Mạch kiến thức đi từ dễ đến khó.**  
*The knowledge path goes from easy to hard.*

🟢 **Basic** mở đầu bằng vấn đề "tìm cái không tả được bằng lời".  
*🟢 **Basic** starts with the problem of finding what you cannot put into words.*

Phần này giải thích vector là gì.  
*This part explains what a vector is.*

Phần này cho bạn cái nhìn tổng quan về 5 bước.  
*This part gives you an overview of the five steps.*

Phần này có một ví dụ tính tay bằng số thật.  
*This part includes an example worked out by hand with real numbers.*

🟡 **Intermediate** đào sâu từng bước 1 đến 5.  
*🟡 **Intermediate** digs into steps 1 through 5.*

Phần này có code chạy thật.  
*This part has code that really runs.*

Phần này dạy cách chọn model embedding.  
*This part teaches how to choose an embedding model.*

Phần này liệt kê các lỗi hay gặp.  
*This part lists the common mistakes.*

🔴 **Advanced** mở ruột bên trong hệ thống.  
*🔴 **Advanced** opens up the internals of the system.*

Phần này nói về thuật toán HNSW.  
*This part covers the HNSW algorithm.*

Phần này nói về tham số `numCandidates`.  
*This part covers the `numCandidates` parameter.*

Phần này hướng dẫn chọn metric đo độ giống.  
*This part shows how to pick a similarity metric.*

Phần này trình bày kỹ thuật nén vector.  
*This part presents vector compression.*

Phần này bàn về các trường hợp biên.  
*This part discusses edge cases.*

🟣 **Staff level** bàn cách chạy ở quy mô tỷ vector.  
*🟣 **Staff level** discusses running at the scale of billions of vectors.*

Phần này bàn về chi phí và độ trễ.  
*This part discusses cost and latency.*

Phần này chỉ ra khi nào nên dùng công nghệ này.  
*This part shows when you should use this technology.*

Phần này chỉ ra khi nào không nên dùng nó.  
*This part shows when you should not use it.*

Phần này có một câu hỏi thiết kế hệ thống mẫu.  
*This part includes a sample system design question.*

🎯 **Cheatsheet** là bảng ôn nhanh trước phỏng vấn.  
*🎯 **Cheatsheet** is a quick review table before an interview.*

---

# Phần 1 — 🟢 BASIC (Nền tảng)
*Part 1 — 🟢 BASIC (Foundations)*

> Đây là phần được viết **chậm nhất**.  
> *This is the most slowly written part.*
>
> Đây cũng là phần **dài nhất**.  
> *This is also the longest part.*
>
> Bạn có thể thấy nó dài dòng.  
> *You may find it wordy.*
>
> Sự dài dòng đó là cố ý.  
> *That wordiness is intentional.*
>
> Mỗi thuật ngữ đều được lấp đầy *trước khi* dùng.  
> *Every term is filled in before it gets used.*
>
> Nhờ vậy bạn không bị hụt chân.  
> *This way you never lose your footing.*

## 1.1. Vấn đề thực tế: khi bạn "không tả được bằng lời"
*1.1. A real problem: when you cannot put it into words*

Hãy tưởng tượng bạn đang lướt một shop quần áo online.  
*Imagine you are browsing an online clothing shop.*

Trong đầu bạn có hình ảnh *"cái áo khoác kiểu đó"*.  
*In your head you picture "that kind of jacket".*

Bạn phải gõ vào ô tìm kiếm.  
*You have to type into the search box.*

Lúc đó bạn tắc.  
*At that moment you get stuck.*

Nó màu gì nhỉ?  
*What colour was it?*

Người ta gọi nó là "bomber" hay "field jacket"?  
*Do people call it a "bomber" or a "field jacket"?*

Bạn không biết từ chính xác.  
*You do not know the exact word.*

Đây là chỗ **keyword search — tìm kiếm bằng từ khoá** chịu thua.  
*This is where keyword search gives up.*

Keyword search là kiểu tìm kiếm cổ điển.  
*Keyword search is the classic style of search.*

Nó so khớp từ bạn gõ với dữ liệu **về mặt chữ**.  
*It matches your typed words against the data literally.*

Nó chỉ trả về kết quả trùng khớp mặt chữ.  
*It only returns literal matches.*

Bạn gõ "áo khoác gió".  
*You type "áo khoác gió".*

Nó tìm những sản phẩm có đúng chữ "áo khoác gió".  
*It looks for products containing exactly the words "áo khoác gió".*

Người bán ghi sản phẩm là "áo jacket chống nước".  
*The seller labels the product "áo jacket chống nước".*

Keyword search **không nối được hai thứ đó lại**.  
*Keyword search cannot link those two together.*

Hai thứ đó gần như là một.  
*Those two are almost the same thing.*

Tình huống còn tệ hơn trong một trường hợp khác.  
*The situation gets even worse in another case.*

Tất cả những gì bạn có là **một tấm ảnh mẫu**.  
*All you have is a sample photo.*

Ảnh không chứa "từ" nào cả.  
*A photo contains no words at all.*

Keyword search hoàn toàn bó tay.  
*Keyword search is completely helpless.*

Đây chính xác là chỗ **vector search — tìm kiếm bằng vector** toả sáng.  
*This is exactly where vector search shines.*

Nó không so khớp từng con chữ.  
*It does not match character by character.*

Nó tìm theo **ý nghĩa và đặc trưng** của sự vật.  
*It searches by the meaning and the features of things.*

Với nó, "áo khoác gió" và "jacket chống nước" rất *gần nhau về ý nghĩa*.  
*For it, "áo khoác gió" and "jacket chống nước" are very close in meaning.*

Nó cũng so sánh được hai tấm ảnh.  
*It can also compare two photos.*

Nó đo được mức độ *trông giống nhau* của hai tấm ảnh.  
*It can measure how similar two photos look.*

> Keyword search tìm cái bạn ***gõ***.  
> *Keyword search finds what you type.*
>
> Vector search tìm cái bạn ***muốn***.  
> *Vector search finds what you want.*

## 1.2. Analogy: người trợ lý mua sắm tinh ý
*1.2. Analogy: the perceptive shopping assistant*

Hãy hình dung vector search như một **người trợ lý mua sắm cực kỳ tinh ý**.  
*Picture vector search as an extremely perceptive shopping assistant.*

Người trợ lý này đứng trong cửa hàng.  
*This assistant stands inside the shop.*

Bạn không cần biết tên chính xác của món đồ.  
*You do not need to know the exact name of the item.*

Bạn chỉ cần mô tả lờ mờ.  
*You only need a vague description.*

Ví dụ là *"cái gì đó ấm ấm, mặc đi mưa được, trẻ trung một chút"*.  
*An example is "something warm, wearable in the rain, a bit youthful".*

Bạn cũng có thể chìa ra một tấm ảnh.  
*You can also hold out a photo.*

Bạn thậm chí có thể ngân nga một giai điệu.  
*You can even hum a melody.*

Người trợ lý này *hiểu ý* bạn.  
*This assistant grasps your intent.*

Anh ta dẫn bạn tới đúng món gần nhất trong kho.  
*He leads you to the closest matching item in stock.*

Vì sao anh ta làm được điều đó?  
*Why can he do that?*

Trong đầu anh ta, **mỗi món hàng đều được gắn một "toạ độ ý nghĩa"**.  
*In his head, every item carries a "meaning coordinate".*

Áo len và áo hoodie nằm gần nhau trên tấm bản đồ trong đầu anh ta.  
*A sweater and a hoodie sit close together on his mental map.*

Cả hai đều "ấm áp, thường ngày".  
*Both are warm and casual.*

Áo vest công sở nằm ở một góc xa.  
*A business vest sits in a far corner.*

Nó "trang trọng, cứng nhắc".  
*It is formal and stiff.*

Bạn mô tả nhu cầu của mình.  
*You describe your need.*

Anh ta biến mô tả đó thành một toạ độ.  
*He turns that description into a coordinate.*

Anh ta nhìn quanh kho hàng.  
*He looks around the stock.*

Anh ta tìm **món có toạ độ gần với toạ độ nhu cầu của bạn nhất**.  
*He finds the item whose coordinate is nearest to your need.*

Cái "toạ độ ý nghĩa" đó chính là **vector** trong thế giới máy tính.  
*That "meaning coordinate" is exactly a vector in the computing world.*

**Vector search** là phép tìm món có toạ độ gần nhất.  
*Vector search is the act of finding the item with the nearest coordinate.*

Phép ví von này khớp ở ba điểm.  
*This analogy matches at three points.*

Bản đồ trong đầu người trợ lý là *không gian vector*.  
*The assistant's mental map is the vector space.*

Toạ độ mỗi món là *vector của món đó*.  
*Each item's coordinate is that item's vector.*

Việc dò tìm hàng xóm gần nhất là *thuật toán tìm kiếm*.  
*Looking for the nearest neighbour is the search algorithm.*

Hãy giữ vững phép ví von "tấm bản đồ ý nghĩa" này.  
*Hold on to this "map of meaning" analogy.*

Chúng ta sẽ quay lại nó suốt cả giáo trình.  
*We will return to it throughout the course.*

## 1.3. Vector là gì (định nghĩa, giải thích từng chữ)
*1.3. What a vector is (definition, explained word by word)*

Giờ ta lấp cái hố thuật ngữ lớn nhất của cả bài.  
*Now we fill in the biggest terminology gap of the whole lesson.*

> **Vector — dãy số đại diện cho ý nghĩa**  
> *Vector*
>
> Vector còn được gọi là **vector embedding**.  
> *A vector is also called a vector embedding.*
>
> "Embedding" có nghĩa đen là "sự nhúng thành vector".  
> *"Embedding" literally means embedding something into a vector.*
>
> Vector là **một dãy số**.  
> *A vector is a list of numbers.*
>
> Dãy số này đại diện cho *ý nghĩa* của một sự vật.  
> *This list of numbers represents the meaning of a thing.*
>
> Sự vật đó có thể là một câu chữ, một sản phẩm hay một tấm ảnh.  
> *That thing can be a piece of text, a product or an image.*

Ta cần bẻ nhỏ định nghĩa này ra.  
*We need to break this definition into pieces.*

**Thứ nhất, "một dãy số" nghĩa là gì?**  
*First, what does "a list of numbers" mean?*

Đó đơn giản là một danh sách các con số nằm cạnh nhau.  
*It is simply a list of numbers sitting side by side.*

Ví dụ là `[0.9, 0.1, 0.8]`.  
*An example is `[0.9, 0.1, 0.8]`.*

Ba con số này đứng chung tạo thành một vector *3 chiều*.  
*These three numbers together form a 3-dimensional vector.*

**Thứ hai, "chiều (dimension)" là gì?**  
*Second, what is a dimension?*

**Dimension — chiều** là *số lượng con số* trong dãy.  
*The dimension count is the number of values in the list.*

Vector `[0.9, 0.1, 0.8]` có **3 chiều**.  
*The vector `[0.9, 0.1, 0.8]` has 3 dimensions.*

Lý do là nó gồm 3 số.  
*The reason is that it holds 3 numbers.*

Mỗi chiều có thể coi như một **đặc trưng (feature)**.  
*Each dimension can be seen as a feature.*

Feature là một *khía cạnh* của sự vật.  
*A feature is one aspect of a thing.*

Ví dụ sau dùng một cái áo.  
*The following example uses a shirt.*

Ta quy ước ba chiều như sau.  
*We define the three dimensions as follows.*

Chiều thứ 1 là mức độ "đỏ".  
*Dimension 1 is the degree of redness.*

Giá trị 0 nghĩa là không đỏ.  
*The value 0 means not red.*

Giá trị 1 nghĩa là rất đỏ.  
*The value 1 means very red.*

Chiều thứ 2 là mức độ "dài tay".  
*Dimension 2 is the degree of sleeve length.*

Giá trị 0 nghĩa là cộc tay.  
*The value 0 means short sleeve.*

Giá trị 1 nghĩa là dài tay.  
*The value 1 means long sleeve.*

Chiều thứ 3 là mức độ "thể thao".  
*Dimension 3 is the degree of sportiness.*

Giá trị 0 nghĩa là trang trọng.  
*The value 0 means formal.*

Giá trị 1 nghĩa là thể thao.  
*The value 1 means sporty.*

Kết quả như sau.  
*The results are as follows.*

Áo thun đỏ thể thao có vector khoảng `[0.9, 0.1, 0.8]`.  
*A red sporty T-shirt has a vector of about `[0.9, 0.1, 0.8]`.*

Nó rất đỏ, cộc tay và rất thể thao.  
*It is very red, short-sleeved and very sporty.*

Áo thun hồng thể thao có vector khoảng `[0.8, 0.2, 0.7]`.  
*A pink sporty T-shirt has a vector of about `[0.8, 0.2, 0.7]`.*

Nó hồng gần đỏ, hơi dài tay và khá thể thao.  
*It is pink close to red, slightly longer-sleeved and fairly sporty.*

Các con số của nó **gần giống áo đỏ**.  
*Its numbers are close to those of the red shirt.*

Áo vest đen công sở có vector khoảng `[0.1, 0.9, 0.2]`.  
*A black business vest has a vector of about `[0.1, 0.9, 0.2]`.*

Nó không đỏ, dài tay và không thể thao.  
*It is not red, long-sleeved and not sporty.*

Các con số của nó **rất khác**.  
*Its numbers are very different.*

Đây là nguyên lý vàng.  
*This is the golden principle.*

Hãy khắc nó vào đầu.  
*Carve it into your mind.*

**Hai sự vật giống nhau về ý nghĩa có hai vector với các con số gần giống nhau.**  
*Two things alike in meaning have two vectors with nearly identical numbers.*

Hai vector đó nằm gần nhau trên "tấm bản đồ".  
*Those two vectors sit close together on the map.*

Áo đỏ và áo hồng là hàng xóm.  
*The red shirt and the pink shirt are neighbours.*

Áo vest ở tận đẩu đâu.  
*The vest is far away.*

**Một điểm cực kỳ quan trọng cần nói thẳng.**  
*One extremely important point must be said plainly.*

Đây là chỗ hay gây hiểu nhầm.  
*This is a common source of confusion.*

Trong ví dụ trên tôi *tự đặt tên* cho từng chiều.  
*In the example above I named each dimension myself.*

Các tên đó là "đỏ" và "dài tay".  
*Those names are redness and sleeve length.*

Tôi đặt tên như vậy cho bạn dễ hình dung.  
*I named them that way to make it easy for you to picture.*

Trong thực tế, **con người KHÔNG đặt tên các chiều**.  
*In reality, humans do NOT name the dimensions.*

Các con số này do một **model học ra một cách tự động**.  
*These numbers are learned automatically by a model.*

Model học chúng từ hàng tỷ dữ liệu.  
*The model learns them from billions of data points.*

Mỗi chiều thường **không mang một ý nghĩa gọi tên được**.  
*Each dimension usually carries no nameable meaning.*

Mỗi chiều là một tổ hợp trừu tượng.  
*Each dimension is an abstract combination.*

Con người không diễn giải nổi tổ hợp đó.  
*Humans cannot interpret that combination.*

Vector thật cũng không có 3 chiều.  
*A real vector does not have 3 dimensions either.*

Vector thật thường có **hàng trăm đến hàng nghìn chiều**.  
*A real vector usually has hundreds to thousands of dimensions.*

Một ví dụ là 1536 chiều.  
*One example is 1536 dimensions.*

Tôi dùng 3 chiều chỉ để bạn *nhìn thấy* được.  
*I use 3 dimensions only so that you can see it.*

Cái "model học ra vector" ấy tên là gì?  
*What is the name of that model which learns vectors?*

Nó hoạt động ra sao?  
*How does it work?*

Đó là nội dung Bước 2.  
*That is the content of Step 2.*

Ta sẽ tới đó ngay.  
*We will get there shortly.*

## 1.4. Năm bước triển khai — bộ khung xương của cả bài
*1.4. The five implementation steps — the skeleton of the whole lesson*

Toàn bộ việc dựng vector search trên MongoDB Atlas gói gọn trong **5 bước**.  
*Building vector search on MongoDB Atlas fits into five steps.*

Trước tiên hãy giải thích nhanh hai cái tên hạ tầng.  
*First let us quickly explain two infrastructure names.*

**MongoDB** là một **database — cơ sở dữ liệu**.  
*MongoDB is a database.*

Database là phần mềm chuyên lưu trữ dữ liệu.  
*A database is software dedicated to storing data.*

Database cũng lấy dữ liệu ra khi cần.  
*A database also retrieves data on demand.*

MongoDB lưu dữ liệu dưới dạng những "tờ khai" linh hoạt.  
*MongoDB stores data as flexible "forms".*

Những "tờ khai" đó gọi là **document**.  
*Those "forms" are called documents.*

Ta sẽ giải thích document kỹ ở Phần 2.  
*We will explain documents in detail in Part 2.*

MongoDB không cứng nhắc theo hàng-cột như bảng Excel.  
*MongoDB is not rigidly row-and-column like an Excel sheet.*

**MongoDB Atlas** là **phiên bản chạy trên đám mây (cloud)** của MongoDB.  
*MongoDB Atlas is the cloud version of MongoDB.*

Bạn không phải tự cài đặt máy chủ.  
*You do not have to install a server yourself.*

MongoDB dựng sẵn máy chủ cho bạn trên internet.  
*MongoDB sets up the servers for you on the internet.*

Bạn chỉ việc kết nối vào dùng.  
*You just connect and use it.*

**"Atlas"** là tên thương mại của dịch vụ đó.  
*"Atlas" is the commercial name of that service.*

Vector search là một tính năng có sẵn trong Atlas.  
*Vector search is a built-in feature of Atlas.*

Và đây là 5 bước.  
*And here are the five steps.*

```
1. Prepare data model    → Đưa dữ liệu (mô tả, ảnh...) vào MongoDB
                         → Put data (descriptions, images...) into MongoDB
2. Generate embeddings   → Dùng một model biến dữ liệu đó thành vector
                         → Use a model to turn that data into vectors
3. Create vector index   → Khai báo cho Atlas biết "cột nào chứa vector" để tìm cho nhanh
                         → Tell Atlas which field holds the vector, for fast lookup
4. Vector search query   → Ra lệnh tìm những vector gần với câu hỏi nhất
                         → Ask for the vectors nearest to the query
5. Filtering             → Thêm điều kiện lọc (giá, danh mục...) cho gọn và nhanh
                         → Add filter conditions (price, category...) to stay lean and fast
```

Hãy đọc lướt qua bằng lời thường.  
*Let us read it through in plain words.*

**Bước 1** ta cất dữ liệu vào kho.  
*In step 1 we put the data into the warehouse.*

**Bước 2** ta gắn cho mỗi món một "toạ độ ý nghĩa".  
*In step 2 we attach a "meaning coordinate" to each item.*

Toạ độ đó chính là vector.  
*That coordinate is the vector.*

**Bước 3** ta sắp xếp kho để tìm nhanh.  
*In step 3 we organise the warehouse for fast lookup.*

**Bước 4** ta hỏi "món nào gần ý tôi nhất?".  
*In step 4 we ask "which item is closest to my intent?".*

**Bước 5** ta thêm điều kiện "chỉ lấy đồ dưới 2 triệu thôi".  
*In step 5 we add a condition such as "only items under 2 million".*

Bạn nhớ được khung 5 bước này.  
*You remember this five-step frame.*

Khi đó bạn đã nắm 80% bài.  
*By then you have grasped 80% of the lesson.*

Ba phần Intermediate, Advanced và Staff phía sau chỉ *đào sâu từng bước một*.  
*The later Intermediate, Advanced and Staff parts merely dig into each step.*

## 1.5. Ví dụ TÍNH TAY bằng số thật (để bạn nhìn thấy dữ liệu biến đổi)
*1.5. A HAND-CALCULATED example with real numbers (so you can see the data change)*

Lý thuyết đủ rồi.  
*That is enough theory.*

Giờ ta làm thủ công một lần cho "thấm".  
*Now we do it by hand once to make it sink in.*

Khách tìm *"áo đỏ thể thao"*.  
*A customer searches for "áo đỏ thể thao".*

Ta sẽ tự tay tính điểm của ba cái áo.  
*We will compute the scores of the three shirts ourselves.*

**Dữ liệu dùng lại quy ước 3 chiều [đỏ, dài-tay, thể-thao] ở trên.**  
*The data reuses the 3-dimension convention [red, long-sleeve, sporty] above.*

| Món / Item | Vector / Vector |
|---|---|
| Câu tìm kiếm "áo đỏ thể thao" / Search query "áo đỏ thể thao" | `[0.9, 0.1, 0.8]` |
| Áo thun đỏ / Red T-shirt | `[0.9, 0.1, 0.8]` |
| Áo thun hồng / Pink T-shirt | `[0.8, 0.2, 0.7]` |
| Áo vest đen / Black vest | `[0.1, 0.9, 0.2]` |

Cách đo "độ giống" phổ biến nhất là **cosine similarity — độ tương đồng cosin**.  
*The most common way to measure similarity is cosine similarity.*

Đừng sợ cái tên này.  
*Do not be afraid of the name.*

Ý tưởng của nó rất đơn giản.  
*Its idea is very simple.*

**Nó đo xem hai vector có "chỉ về cùng một hướng" hay không.**  
*It checks whether the two vectors point in the same direction.*

Cùng hướng cho điểm gần 1.  
*The same direction gives a score near 1.*

Điểm gần 1 nghĩa là rất giống.  
*A score near 1 means very similar.*

Vuông góc cho điểm gần 0.  
*A right angle gives a score near 0.*

Điểm gần 0 nghĩa là chẳng liên quan.  
*A score near 0 means unrelated.*

Ngược hướng cho điểm âm.  
*The opposite direction gives a negative score.*

Điểm âm nghĩa là trái ngược.  
*A negative score means opposite.*

Ta sẽ giải thích công thức kỹ hơn ở Phần 3.  
*We will explain the formula in more detail in Part 3.*

Bây giờ bạn chỉ cần biết cách bấm máy.  
*For now you only need to know how to punch the numbers.*

Công thức là `cosine(A, B) = (A · B) / (|A| × |B|)`.  
*The formula is `cosine(A, B) = (A · B) / (|A| × |B|)`.*

`A · B` đọc là "A chấm B".  
*`A · B` is read as "A dot B".*

Phép này gọi là **dot product — tích vô hướng**.  
*This operation is called the dot product.*

Bạn nhân từng cặp số cùng vị trí.  
*You multiply each pair of numbers at the same position.*

Bạn cộng các tích lại.  
*You add those products together.*

`|A|` gọi là **độ dài** hay **norm** của vector.  
*`|A|` is called the length or the norm of the vector.*

Nó là căn bậc hai của tổng bình phương các số.  
*It is the square root of the sum of the squared numbers.*

Nó chính là "chiều dài mũi tên".  
*It is the length of the arrow.*

**Bước tính 1 — Câu tìm kiếm với Áo thun đỏ**  
*Calculation 1 — the query against the Red T-shirt*

Hai vector này y hệt nhau.  
*These two vectors are identical.*

`[0.9, 0.1, 0.8]` giống hệt `[0.9, 0.1, 0.8]`.  
*`[0.9, 0.1, 0.8]` is exactly the same as `[0.9, 0.1, 0.8]`.*

Chúng chỉ về đúng cùng một hướng.  
*They point in exactly the same direction.*

```
cosine = 1.000   → giống nhau tuyệt đối
                 → absolutely identical
```

**Bước tính 2 — Câu tìm kiếm với Áo thun hồng `[0.8, 0.2, 0.7]`**  
*Calculation 2 — the query against the Pink T-shirt `[0.8, 0.2, 0.7]`*

```
Dot product = (0.9×0.8) + (0.1×0.2) + (0.8×0.7)
            = 0.72 + 0.02 + 0.56 = 1.30

|Query| = √(0.9² + 0.1² + 0.8²) = √(0.81+0.01+0.64) = √1.46 ≈ 1.208
|Hồng|  = √(0.8² + 0.2² + 0.7²) = √(0.64+0.04+0.49) = √1.17 ≈ 1.082

cosine = 1.30 / (1.208 × 1.082) = 1.30 / 1.307 ≈ 0.995   → rất giống
                                                         → very similar
```

**Bước tính 3 — Câu tìm kiếm với Áo vest đen `[0.1, 0.9, 0.2]`**  
*Calculation 3 — the query against the Black vest `[0.1, 0.9, 0.2]`*

```
Dot product = (0.9×0.1) + (0.1×0.9) + (0.8×0.2)
            = 0.09 + 0.09 + 0.16 = 0.34

|Vest| = √(0.1² + 0.9² + 0.2²) = √(0.01+0.81+0.04) = √0.86 ≈ 0.927

cosine = 0.34 / (1.208 × 0.927) = 0.34 / 1.121 ≈ 0.303   → khác xa
                                                         → far apart
```

**Kết quả xếp hạng.**  
*The final ranking.*

| Món / Item | Điểm cosine / Cosine score | Diễn giải / Reading |
|---|---|---|
| Áo thun đỏ / Red T-shirt | **1.000** | trùng khớp hoàn hảo / a perfect match |
| Áo thun hồng / Pink T-shirt | **0.995** | hàng xóm sát vách / a next-door neighbour |
| Áo vest đen / Black vest | **0.303** | ở tận đẩu đâu / very far away |

Bạn vừa *tận mắt* thấy điều kỳ diệu.  
*You have just seen the magic with your own eyes.*

Khách gõ "áo đỏ" mà không hề nhắc đến "hồng".  
*The customer typed "áo đỏ" without ever mentioning "hồng".*

Cái áo hồng vẫn được xếp hạng hai với điểm rất cao.  
*The pink shirt still ranks second with a very high score.*

Điểm của nó là 0.995.  
*Its score is 0.995.*

Áo vest bị đẩy xuống chót với 0.303.  
*The vest is pushed to the bottom with 0.303.*

**Máy đã "hiểu" áo hồng gần với áo đỏ hơn là áo vest.**  
*The machine has "understood" that pink is closer to red than a vest is.*

Kết quả đó thuần tuý nhờ các con số.  
*That result comes purely from the numbers.*

Không cần một chữ trùng nhau nào.  
*No matching word is needed at all.*

Đó chính là linh hồn của vector search.  
*That is the very soul of vector search.*

## 1.6. Code "hello world" (5 bước ở dạng rút gọn nhất)
*1.6. The "hello world" code (the five steps in their shortest form)*

Giờ ta viết đoạn code đầu tiên.  
*Now we write our first piece of code.*

Nó dùng ngôn ngữ **Python**.  
*It uses the Python language.*

Python là một ngôn ngữ lập trình phổ biến và dễ đọc.  
*Python is a popular and readable programming language.*

Nó cũng dùng thư viện **pymongo**.  
*It also uses the pymongo library.*

**Thư viện (library)** là một gói code viết sẵn.  
*A library is a package of ready-made code.*

Nhờ nó bạn không phải làm lại từ đầu.  
*Thanks to it you do not start from scratch.*

**pymongo** là thư viện chính thức cho Python "nói chuyện" với MongoDB.  
*pymongo is the official library that lets Python talk to MongoDB.*

Một cái tên khác bạn sẽ gặp là **driver**.  
*Another name you will meet is driver.*

Driver là thư viện làm cầu nối giữa ngôn ngữ lập trình và database.  
*A driver is the library that bridges a programming language and a database.*

pymongo là driver của MongoDB cho Python.  
*pymongo is the MongoDB driver for Python.*

Ở ví dụ này ta *tự bịa* vector 3 chiều cho đơn giản.  
*In this example we make up 3-dimensional vectors for simplicity.*

Việc gọi model thật để ở Phần 2.  
*Calling a real model is left to Part 2.*

```python
# pip install pymongo   ← câu lệnh cài thư viện pymongo (gõ ở terminal, không phải trong code)
# pip install pymongo   ← the command that installs pymongo (type it in a terminal, not in the code)
from pymongo import MongoClient   # lấy công cụ kết nối tới MongoDB
# get the tool that connects to MongoDB

# Kết nối tới database Atlas của bạn. Chuỗi này gọi là "connection string",
# chứa tài khoản/mật khẩu/địa chỉ cụm máy chủ. Thay <user>, <pass>, <cluster> bằng của bạn.
# Connect to your Atlas database. This string is called a "connection string".
# It holds account, password and cluster address. Replace <user>, <pass>, <cluster> with yours.
client = MongoClient("mongodb+srv://<user>:<pass>@<cluster>.mongodb.net/")

# Chọn database tên "shop", trong đó chọn collection tên "products".
# (collection ~ giống một "cái ngăn tủ" chứa nhiều document; sẽ giải thích kỹ ở Phần 2)
# Pick the database named "shop", then the collection named "products".
# (a collection is like a "drawer" holding many documents; explained fully in Part 2)
col = client["shop"]["products"]

# --- Bước 1 + 2: đưa dữ liệu vào, mỗi món kèm sẵn vector 3 chiều (ở đây bịa cho dễ) ---
# --- Steps 1 + 2: insert data, each item carrying a 3-dimensional vector (made up here) ---
col.insert_many([   # insert_many = "chèn nhiều document cùng lúc"
    # insert_many = "insert many documents at once"
    {"name": "Red T-shirt",  "embedding": [0.9, 0.1, 0.8]},   # áo đỏ
    # the red shirt
    {"name": "Pink T-shirt", "embedding": [0.8, 0.2, 0.7]},   # áo hồng
    # the pink shirt
    {"name": "Black Vest",   "embedding": [0.1, 0.9, 0.2]},   # áo vest
    # the vest
])

# --- Bước 3: tạo vector index → làm ở Atlas (xem Phần 2). Tạm bỏ qua ở đây. ---
# --- Step 3: create the vector index → done in Atlas (see Part 2). Skipped here. ---

# --- Bước 4: truy vấn — tìm 2 món gần với "áo đỏ" nhất ---
# --- Step 4: query — find the 2 items nearest to "áo đỏ" ---
query_vec = [0.9, 0.1, 0.8]   # vector của câu tìm kiếm
# the vector of the search query
results = col.aggregate([      # aggregate = chạy một "dây chuyền xử lý" (giải thích ở Phần 2)
    # aggregate = run a "processing pipeline" (explained in Part 2)
    {"$vectorSearch": {                 # đây là "toa xe" ra lệnh tìm theo vector
        # this is the "carriage" that orders a vector search
        "index": "vector_index",        # dùng index nào (đã tạo ở bước 3)
        # which index to use (created in step 3)
        "path": "embedding",            # tìm trong field (cột) tên "embedding"
        # search inside the field named "embedding"
        "queryVector": query_vec,       # vector câu hỏi
        # the query vector
        "numCandidates": 10,            # số ứng viên máy sẽ cân nhắc (giải thích ở Phần 3)
        # how many candidates the engine considers (explained in Part 3)
        "limit": 2                      # chỉ lấy 2 kết quả tốt nhất
        # keep only the 2 best results
    }},
    {"$project": {                      # "gọt" kết quả: chỉ giữ tên + điểm số
        # trim the result: keep only the name and the score
        "name": 1, "_id": 0,
        "score": {"$meta": "vectorSearchScore"}   # lấy điểm similarity ra để xem
        # pull out the similarity score so you can see it
    }}
])
for r in results:
    print(r)   # In ra: Red T-shirt (điểm cao nhất), rồi Pink T-shirt
    # Prints: Red T-shirt (highest score), then Pink T-shirt
```

Đừng lo nếu vài chỗ còn mờ.  
*Do not worry if a few spots are still fuzzy.*

Các chỗ đó là `aggregate`, `$vectorSearch` và `index`.  
*Those spots are `aggregate`, `$vectorSearch` and `index`.*

Chúng sẽ được mổ xẻ từng cái ở Phần 2.  
*They will be dissected one by one in Part 2.*

Bây giờ bạn chỉ cần thấy một điều.  
*For now you only need to see one thing.*

**Code phản ánh đúng 5 bước.**  
*The code mirrors the five steps exactly.*

Nó chèn dữ liệu ở bước 1 và 2.  
*It inserts data in steps 1 and 2.*

Nó ra lệnh tìm ở bước 4.  
*It issues the search in step 4.*

Nó gọt kết quả ở cuối.  
*It trims the result at the end.*

## 1.7. ✅ Self-check Basic
*1.7. ✅ Self-check Basic*

Hãy tự trả lời trước.  
*Answer on your own first.*

Sau đó bạn mới xem gợi ý.  
*Only then look at the hints.*

**1. Vì sao keyword search "chịu thua" trong tình huống bạn không tả được bằng lời?**  
*1. Why does keyword search give up when you cannot put things into words?*

**Vì sao vector search không chịu thua?**  
*Why does vector search not give up?*

Gợi ý thứ nhất: keyword search cần chữ trùng khớp.  
*First hint: keyword search needs a literal word match.*

Gợi ý thứ hai: vector so sánh "toạ độ ý nghĩa".  
*Second hint: vectors compare "meaning coordinates".*

Gợi ý thứ ba: nhờ vậy nó bắt được cả những thứ liên quan không dùng chung một chữ nào.  
*Third hint: this catches related things that share no word at all.*

**2. Trong một vector embedding, "dimension" đại diện cho cái gì?**  
*2. In a vector embedding, what does a dimension represent?*

**Con người có tự đặt tên cho từng chiều không?**  
*Do humans name each dimension themselves?*

Gợi ý thứ nhất: mỗi chiều là một đặc trưng trừu tượng.  
*First hint: each dimension is an abstract feature.*

Gợi ý thứ hai: con người KHÔNG đặt tên.  
*Second hint: humans do NOT name them.*

Gợi ý thứ ba: model tự học ra các chiều.  
*Third hint: the model learns the dimensions on its own.*

**3. Kể đúng thứ tự 5 bước triển khai vector search trong Atlas.**  
*3. Name the five implementation steps of vector search in Atlas in order.*

Gợi ý là data model → embeddings → vector index → truy vấn `$vectorSearch` → filtering.  
*The hint is data model → embeddings → vector index → `$vectorSearch` query → filtering.*

---

# Phần 2 — 🟡 INTERMEDIATE (Vận dụng) — Đào sâu 5 bước + code chạy thật
*Part 2 — 🟡 INTERMEDIATE (Application) — the five steps in depth, with runnable code*

> Từ đây ta giả định bạn đã nắm chắc Phần 1.  
> *From here we assume you have a firm grasp of Part 1.*
>
> Ta sẽ đi qua từng bước một cách chi tiết.  
> *We will go through each step in detail.*
>
> Code ở phần này gần với công việc thật.  
> *The code in this part is close to real work.*

Trước hết ta phải làm rõ ba khái niệm MongoDB nền tảng.  
*First we must clarify three foundational MongoDB concepts.*

Cả phần này xoay quanh chúng.  
*This whole part revolves around them.*

**Document — tài liệu, bản ghi dữ liệu** là một bản ghi trong MongoDB.  
*A document is one data record in MongoDB.*

Nó trông giống một tờ khai gồm các cặp *tên: giá trị*.  
*It looks like a form made of name–value pairs.*

Ví dụ một sản phẩm là một document.  
*For example, one product is one document.*

Nó được viết ở dạng **JSON**.  
*It is written in JSON.*

JSON là một định dạng văn bản gồm các cặp `"khoá": giá_trị`.  
*JSON is a text format made of `"key": value` pairs.*

Các cặp đó nằm trong dấu ngoặc nhọn `{ }`.  
*Those pairs sit inside curly braces `{ }`.*

**Field — trường** là một ô hay một thuộc tính bên trong document.  
*A field is a slot or an attribute inside a document.*

Ví dụ là `name`, `price` và `embedding`.  
*Examples are `name`, `price` and `embedding`.*

Cứ hình dung field như một *cột* trong bảng Excel.  
*Just picture a field as a column in an Excel sheet.*

Document là một *dòng*.  
*A document is a row.*

**Collection — bộ sưu tập** là một nhóm các document cùng loại.  
*A collection is a group of documents of the same kind.*

Chúng đứng chung một chỗ.  
*They live together in one place.*

Ví dụ là collection `products` chứa tất cả document sản phẩm.  
*An example is the `products` collection holding every product document.*

Nó tương đương một *cái bảng (table)* trong database truyền thống.  
*It is equivalent to a table in a traditional database.*

Tóm lại thứ bậc như sau.  
*In short, the hierarchy is as follows.*

Một **database** chứa nhiều collection.  
*One database holds many collections.*

Một **collection** chứa nhiều document.  
*One collection holds many documents.*

Một **document** chứa nhiều field.  
*One document holds many fields.*

## Bước 1 — Prepare data model (Chuẩn bị mô hình dữ liệu)
*Step 1 — Prepare data model*

Dữ liệu phải nằm trong một **collection** trên Atlas trước khi tìm kiếm.  
*The data must sit in a collection on Atlas before any search.*

Dữ liệu đó là mô tả sản phẩm, bài viết hay ảnh.  
*That data can be product descriptions, articles or images.*

"Chuẩn bị data model" nghĩa là **quyết định mỗi document sẽ gồm những field nào**.  
*Preparing the data model means deciding which fields each document will have.*

MongoDB có một điểm mạnh cốt lõi so với các vector database khác.  
*MongoDB has one core strength over other vector databases.*

**Vector nằm CÙNG một document với dữ liệu vận hành.**  
*The vector sits in the SAME document as the operational data.*

**Operational data — dữ liệu vận hành** là dữ liệu đời thường để chạy business.  
*Operational data is the everyday data you use to run the business.*

Ví dụ là giá tiền, danh mục, tên hàng và tồn kho.  
*Examples are price, category, product name and stock.*

Ở MongoDB bạn nhét luôn vector vào cạnh những field đó.  
*In MongoDB you drop the vector right next to those fields.*

```python
doc = {
    "name": "UltraBook X1",                    # field tên
    # the name field
    "description": "1.2kg laptop, 18h battery", # field mô tả (ta sẽ đem cái này đi embed)
    # the description field (this is the one we will embed)
    "category": "laptop",                       # field danh mục (dùng để lọc sau)
    # the category field (used for filtering later)
    "price": 1500,                              # field giá (dùng để lọc sau)
    # the price field (used for filtering later)
    "embedding": None                           # field vector — hiện để trống, sẽ điền ở Bước 2
    # the vector field — empty for now, filled in Step 2
}
```

Tại sao "vector nằm cạnh data" lại là lợi thế lớn?  
*Why is "the vector next to the data" a big advantage?*

Ở nhiều hệ thống khác bạn phải nuôi **hai** database riêng.  
*In many other systems you have to run two separate databases.*

Một cái giữ giá và tồn kho.  
*One holds price and stock.*

Một cái giữ vector.  
*The other holds the vectors.*

Rồi bạn phải liên tục **đồng bộ (sync)** hai bên cho khớp.  
*Then you must constantly sync the two sides.*

Mỗi lần giá đổi bạn phải cập nhật cả hai chỗ.  
*Every price change forces an update in both places.*

Việc đồng bộ này là nguồn gốc của lỗi.  
*This syncing is a source of bugs.*

Nó cũng sinh ra **data drift — dữ liệu trôi lệch**.  
*It also causes data drift.*

Data drift là tình trạng dữ liệu ở hai nơi *"trôi"* lệch nhau theo thời gian.  
*Data drift is the state where the two copies drift apart over time.*

MongoDB gộp hai thứ làm một.  
*MongoDB merges the two into one.*

Nhờ vậy nó tránh được cả mớ rắc rối đó.  
*This way it avoids that whole mess.*

> 🧩 **[Ngoài bài gốc] — Chunking cho văn bản dài**  
> *🧩 **[Beyond the original] — Chunking for long text***
>
> Bạn muốn tìm kiếm trong **tài liệu dài**.  
> *You want to search inside a long document.*
>
> Ví dụ là một cuốn sách hay một trang hợp đồng.  
> *Examples are a book or a page of a contract.*
>
> ĐỪNG nhét cả cuốn vào một vector.  
> *Do NOT stuff the whole book into one vector.*
>
> Một vector chỉ nén được một *lượng ý nghĩa hữu hạn*.  
> *One vector can compress only a finite amount of meaning.*
>
> Bạn ép cả cuốn sách vào một vector.  
> *You force an entire book into a single vector.*
>
> Mọi chi tiết bị hoà thành một mớ trung bình nhạt nhoà.  
> *Every detail blurs into one bland average.*
>
> Tìm kiếm sẽ rất tệ.  
> *The search will be terrible.*
>
> Giải pháp là **chunking — cắt khúc**.  
> *The solution is chunking.*
>
> Bạn cắt tài liệu thành các đoạn nhỏ khoảng 200–500 **token**.  
> *You cut the document into small pieces of about 200–500 tokens.*
>
> Mỗi đoạn thành một document riêng với một vector riêng.  
> *Each piece becomes its own document with its own vector.*
>
> **Token** là đơn vị chữ của model.  
> *A token is a model's unit of text.*
>
> Model xử lý văn bản theo từng token.  
> *A model processes text token by token.*
>
> Token không hẳn là "từ".  
> *A token is not exactly a word.*
>
> Token thường là một *mẩu từ*.  
> *A token is usually a fragment of a word.*
>
> Ví dụ là "internationalization" bị cắt thành vài token.  
> *For example, "internationalization" gets split into several tokens.*
>
> Ước lượng thô là **1 token ≈ 0.75 từ tiếng Anh**.  
> *A rough estimate is 1 token ≈ 0.75 English words.*
>
> Chunking là kỹ thuật bắt buộc trong công việc **RAG**.  
> *Chunking is a mandatory technique in RAG work.*
>
> RAG được giải thích ở Phần 4.  
> *RAG is explained in Part 4.*

## Bước 2 — Generate embeddings (Sinh vector)
*Step 2 — Generate embeddings*

Đây là bước biến dữ liệu thành vector số.  
*This step turns data into numeric vectors.*

Dữ liệu đó là chữ hoặc ảnh.  
*That data is text or images.*

Công cụ làm việc này gọi là **encoding model** hoặc **embedding model**.  
*The tool for this job is called an encoding model or an embedding model.*

Đó là **một mô hình trí tuệ nhân tạo đã được huấn luyện sẵn**.  
*It is a pre-trained artificial intelligence model.*

Nó đọc vào một câu hay một tấm ảnh.  
*It reads in a sentence or an image.*

Nó nhả ra một vector số hoá *ngữ nghĩa* của đầu vào.  
*It outputs a vector encoding the meaning of that input.*

Bạn không tự viết model này.  
*You do not write this model yourself.*

Bạn *gọi* nó qua thư viện hoặc qua **API**.  
*You call it through a library or through an API.*

> **API — giao diện lập trình ứng dụng**  
> *API — Application Programming Interface*
>
> API là một cái "cửa" cho code của bạn gọi sang một dịch vụ khác trên internet.  
> *An API is a "door" your code uses to call another service on the internet.*
>
> Ví dụ bạn gửi câu "áo đỏ" tới cửa của OpenAI.  
> *For example, you send the phrase "áo đỏ" to OpenAI's door.*
>
> OpenAI gửi lại cho bạn vector.  
> *OpenAI sends a vector back to you.*
>
> Bạn thường cần một **API key** để dùng cửa đó.  
> *You usually need an API key to use that door.*
>
> API key là một chuỗi mật khẩu chứng minh bạn là ai.  
> *An API key is a password string proving your identity.*
>
> Nhà cung cấp cũng dùng nó để tính tiền.  
> *The provider also uses it for billing.*

Đây là ba lựa chọn model phổ biến.  
*Here are three popular model choices.*

Bảng dưới đã cập nhật giữa 2026.  
*The table below is updated to mid-2026.*

| Model / Model | Đặc điểm / Characteristics | Nên dùng khi / Use it when |
|---|---|---|
| **OpenAI** `text-embedding-3-small` (1536 chiều / dimensions), `-large` (3072 chiều / dimensions) | Chất lượng cao, gọi qua API tiện lợi, trả tiền theo lượng dùng / High quality, convenient API access, pay per use | Muốn nhanh gọn, không muốn tự dựng máy chủ / You want speed and no server to run |
| **Hugging Face** (ví dụ họ `sentence-transformers` / e.g. the `sentence-transformers` family) | Kho model khổng lồ, chạy local ngay trên máy bạn, miễn phí, tuỳ biến sâu / A huge model hub, runs locally on your machine, free, deeply customisable | Muốn tự kiểm soát chi phí và dữ liệu, không gửi data ra ngoài / You want control over cost and data, with nothing sent outside |
| **Voyage AI** (nay thuộc MongoDB / now part of MongoDB) | Tối ưu riêng cho việc truy hồi (retrieval), tích hợp thẳng vào Atlas / Tuned specifically for retrieval, integrated directly into Atlas | Muốn chất lượng tốt nhất trong hệ sinh thái MongoDB / You want the best quality inside the MongoDB ecosystem |

Đây là code gọi OpenAI để sinh embedding.  
*Here is the code calling OpenAI to generate embeddings.*

```python
from openai import OpenAI   # thư viện chính thức của OpenAI
# the official OpenAI library
oa = OpenAI()               # tự đọc API key từ biến môi trường OPENAI_API_KEY
# it reads the API key from the OPENAI_API_KEY environment variable

def embed(text: str) -> list[float]:      # hàm nhận vào 1 chuỗi, trả ra 1 danh sách số (vector)
    # a function taking one string and returning one list of numbers (a vector)
    return oa.embeddings.create(          # gọi API sinh embedding
        # call the embedding API
        model="text-embedding-3-small",   # chọn model 1536 chiều
        # pick the 1536-dimension model
        input=text                        # dữ liệu cần biến thành vector
        # the data to turn into a vector
    ).data[0].embedding                   # bóc lấy đúng cái vector từ kết quả trả về
    # pull the vector itself out of the response

# Điền embedding cho từng document rồi mới chèn vào DB
# Fill the embedding of every document before inserting into the DB
for d in docs:
    d["embedding"] = embed(d["description"])   # biến mô tả sản phẩm thành vector
    # turn the product description into a vector
col.insert_many(docs)                          # chèn tất cả vào collection
# insert everything into the collection
```

Bạn cũng có thể dùng **Hugging Face** để chạy miễn phí ngay trên máy.  
*You can also use Hugging Face to run it free on your own machine.*

Cách này không tốn tiền API.  
*This way costs no API money.*

Cách này cũng không gửi data ra ngoài.  
*This way also sends no data outside.*

```python
# pip install sentence-transformers
# pip install sentence-transformers
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")   # model nhẹ, MIỄN PHÍ, ra vector 384 chiều
# a light, FREE model that outputs 384-dimension vectors
vec = model.encode("1.2kg laptop, 18h battery").tolist()   # .tolist() đổi sang danh sách số thường
# .tolist() converts it into a plain list of numbers
```

> 🧩 **Nguyên tắc VÀNG số 1 — dễ sai nhất, hãy khắc cốt ghi tâm**  
> *🧩 **GOLDEN rule number 1 — the easiest one to get wrong, so engrave it***
>
> Dữ liệu lúc lưu và câu hỏi lúc tìm **phải dùng CÙNG MỘT model**.  
> *The stored data and the query must use the SAME model.*
>
> Mỗi model tạo ra một "tấm bản đồ ý nghĩa" riêng.  
> *Each model builds its own "map of meaning".*
>
> Mỗi tấm bản đồ có số chiều và cách bố trí riêng.  
> *Each map has its own dimension count and its own layout.*
>
> Giả sử bạn embed dữ liệu bằng OpenAI với 1536 chiều.  
> *Suppose you embed the data with OpenAI at 1536 dimensions.*
>
> Bạn lại embed câu hỏi bằng MiniLM với 384 chiều.  
> *Then you embed the query with MiniLM at 384 dimensions.*
>
> Khi đó bạn đang so hai toạ độ ở hai tấm bản đồ khác nhau.  
> *You are now comparing coordinates from two different maps.*
>
> Kết quả sẽ là **rác**.  
> *The result will be garbage.*
>
> Tệ hơn nữa, **hệ thống KHÔNG báo lỗi gì cả**.  
> *Even worse, the system reports NO error at all.*
>
> Nó vẫn chạy ngon lành.  
> *It still runs perfectly happily.*
>
> Nó vẫn trả về những kết quả sai bét.  
> *It still returns completely wrong results.*
>
> Đây là loại lỗi "im lặng" đáng sợ nhất.  
> *This is the most frightening kind of silent error.*

> 🧩 **[Ngoài bài gốc] — Cập nhật giữa 2026**  
> *🧩 **[Beyond the original] — Mid-2026 update***
>
> MongoDB đã mua lại Voyage AI.  
> *MongoDB has acquired Voyage AI.*
>
> MongoDB ra mắt **bộ model Voyage 4**.  
> *MongoDB has launched the Voyage 4 model family.*
>
> Bộ này gồm `voyage-4`, `voyage-4-large`, `voyage-4-lite` và `voyage-4-nano`.  
> *The family includes `voyage-4`, `voyage-4-large`, `voyage-4-lite` and `voyage-4-nano`.*
>
> Bộ này còn có `voyage-multimodal-3.5`.  
> *The family also has `voyage-multimodal-3.5`.*
>
> Bạn truy cập chúng ngay trong Atlas qua **Embedding and Reranking API**.  
> *You access them inside Atlas through the Embedding and Reranking API.*
>
> Đáng chú ý hơn là tính năng **Automated Embedding**.  
> *More notable still is the Automated Embedding feature.*
>
> Tính năng này đang ở *public preview* — bản dùng thử công khai.  
> *This feature is in public preview.*
>
> Bạn chỉ cần đẩy chữ vào MongoDB.  
> *You only push text into MongoDB.*
>
> **Atlas TỰ sinh embedding.**  
> *Atlas generates the embedding by ITSELF.*
>
> Atlas cũng tự cập nhật lại embedding mỗi lần dữ liệu đổi.  
> *Atlas also refreshes the embedding on every data change.*
>
> Bạn không phải tự viết bước embed.  
> *You do not write the embedding step yourself.*
>
> Bạn cũng không phải lo re-embed lúc sửa data.  
> *You also stop worrying about re-embedding after data edits.*
>
> Bạn nên cân nhắc tính năng này cho dự án mới giữa 2026.  
> *You should consider this feature for a new project in mid-2026.*
>
> Hãy nhớ kiểm tra tài liệu chính thức.  
> *Remember to check the official documentation.*
>
> "Preview" tức là tính năng còn có thể đổi.  
> *"Preview" means the feature can still change.*

## Bước 3 — Create vector search index (Tạo index cho vector)
*Step 3 — Create vector search index*

**Index — mục lục, chỉ mục** là một cấu trúc phụ giúp tìm kiếm nhanh hơn rất nhiều.  
*An index is an auxiliary structure for much faster search.*

Hãy ví von với một cuốn sách 1000 trang.  
*Compare it to a book of 1000 pages.*

Cuốn sách không có mục lục cuối sách.  
*The book has no index at the back.*

Bạn phải lật từng trang để tìm chữ "cosine".  
*You must flip through every page to find the word "cosine".*

Cuốn sách có mục lục.  
*Now the book has an index.*

Bạn tra một phát ra ngay số trang.  
*You look it up once and get the page number.*

**Vector index** cũng vậy.  
*A vector index works the same way.*

Nó là "mục lục" cho Atlas.  
*It is the "index page" for Atlas.*

Atlas không phải so sánh câu hỏi với *toàn bộ* vector trong kho.  
*Atlas does not compare the query against every vector in storage.*

Atlas nhảy thẳng tới vùng gần đúng.  
*Atlas jumps straight to the roughly correct region.*

Bạn khai báo cho Atlas biết ba thứ để tạo index.  
*You declare three things to Atlas in order to create the index.*

Thứ nhất là field nào chứa vector.  
*The first is which field holds the vector.*

Thứ hai là vector có bao nhiêu chiều.  
*The second is how many dimensions the vector has.*

Thứ ba là cách đo độ giống.  
*The third is the similarity measure.*

Bạn khai báo dưới dạng JSON.  
*You declare it in JSON.*

```json
{
  "fields": [
    {
      "type": "vector",              // đây là field chứa vector
      // this is the field holding the vector
      "path": "embedding",           // tên field (khớp với lúc chèn dữ liệu ở Bước 1)
      // the field name (matching the one inserted in Step 1)
      "numDimensions": 1536,         // SỐ CHIỀU — phải khớp model (3-small = 1536)
      // DIMENSION COUNT — must match the model (3-small = 1536)
      "similarity": "cosine"         // cách đo độ giống: cosine | euclidean | dotProduct
      // the similarity measure: cosine | euclidean | dotProduct
    },
    { "type": "filter", "path": "category" },   // khai "category" để dùng lọc ở Bước 5
    // declare "category" so it can be used for filtering in Step 5
    { "type": "filter", "path": "price" }       // khai "price" để lọc theo giá
    // declare "price" so results can be filtered by price
  ]
}
```

Có hai chỗ dễ sai ở đây.  
*There are two easy places to go wrong here.*

**`numDimensions` bắt buộc khớp với số chiều của model.**  
*`numDimensions` must match the model's dimension count.*

Model `text-embedding-3-small` ra 1536 chiều.  
*The model `text-embedding-3-small` outputs 1536 dimensions.*

Vậy ở đây bạn phải ghi `1536`.  
*So here you must write `1536`.*

Bạn ghi lệch một con số khác như 768.  
*You write a different number such as 768.*

Hệ thống sẽ lỗi hoặc cho kết quả sai.  
*The system will error out or return wrong results.*

**`similarity`** là cách đo độ giống.  
*`similarity` is the way similarity gets measured.*

Nó có ba lựa chọn.  
*It has three options.*

`cosine` đo hướng của vector.  
*`cosine` measures vector direction.*

`cosine` là lựa chọn an toàn nhất cho chữ.  
*`cosine` is the safest option for text.*

`euclidean` đo khoảng cách thẳng.  
*`euclidean` measures straight-line distance.*

`dotProduct` là tích vô hướng.  
*`dotProduct` is the dot product.*

Ta sẽ phân tích cách chọn ở Phần 3.  
*We will analyse the choice in Part 3.*

Bạn muốn dùng vài field để **lọc** sau này.  
*You may want to use certain fields for filtering later.*

Ví dụ là `category` và `price`.  
*Examples are `category` and `price`.*

Những field đó phải được **khai trước ở đây** với `type: filter`.  
*Those fields must be declared here in advance with `type: filter`.*

Bạn không khai chúng.  
*Suppose you do not declare them.*

Khi đó bạn sẽ không lọc được chúng bên trong `$vectorSearch`.  
*You then cannot filter on them inside `$vectorSearch`.*

Đây là lỗi rất hay gặp.  
*This is a very common mistake.*

Ta sẽ nói kỹ ở Bước 5.  
*We will cover it in detail in Step 5.*

Đây là cách tạo index bằng code pymongo.  
*Here is how to create the index with pymongo code.*

```python
from pymongo.operations import SearchIndexModel   # công cụ mô tả một search index
# the tool that describes a search index

idx = SearchIndexModel(
    name="vector_index",       # đặt tên cho index (sẽ nhắc lại tên này khi query)
    # name the index (this name comes back at query time)
    type="vectorSearch",       # loại index: tìm kiếm vector
    # the index type: vector search
    definition={"fields": [
        {"type": "vector", "path": "embedding",
         "numDimensions": 1536, "similarity": "cosine"},
        {"type": "filter", "path": "category"},   # khai field lọc
        # declare the filter field
    ]}
)
col.create_search_index(idx)   # ra lệnh tạo. Lưu ý: Atlas cần vài giây–phút để "build" xong.
# issue the create command. Note: Atlas needs seconds to minutes to finish building.
```

## Bước 4 — Vector search query (`$vectorSearch`)
*Step 4 — Vector search query (`$vectorSearch`)*

Giờ ta ra lệnh tìm.  
*Now we issue the search.*

Nhưng trước hết phải lấp một cái hố thuật ngữ lớn.  
*But first we must fill one large terminology gap.*

Cái hố đó là **aggregation pipeline**.  
*That gap is the aggregation pipeline.*

> **Aggregation pipeline — dây chuyền tổng hợp**  
> *Aggregation pipeline*
>
> Đây là cách MongoDB xử lý dữ liệu qua nhiều chặng nối tiếp nhau.  
> *This is how MongoDB processes data through several consecutive phases.*
>
> Nó giống một dây chuyền trong nhà máy.  
> *It is like an assembly line in a factory.*
>
> Dữ liệu đi vào chặng 1.  
> *The data enters phase 1.*
>
> Dữ liệu được xử lý ở đó.  
> *The data gets processed there.*
>
> Kết quả chảy sang chặng 2 rồi chặng 3.  
> *The result flows on to phase 2, then phase 3.*
>
> Mỗi chặng gọi là một **stage — công đoạn**.  
> *Each phase is called a stage.*
>
> Bạn liệt kê các stage trong một danh sách `[ ]`.  
> *You list the stages inside a list `[ ]`.*
>
> MongoDB chạy chúng theo đúng thứ tự.  
> *MongoDB runs them in exactly that order.*

`$vectorSearch` chính là **một stage**.  
*`$vectorSearch` is itself one stage.*

Nó phải là **stage ĐẦU TIÊN** trong pipeline.  
*It must be the FIRST stage in the pipeline.*

Nhiệm vụ của nó là chạy thuật toán **ANN**.  
*Its job is to run the ANN algorithm.*

Thuật toán đó tìm nhanh những vector gần câu hỏi nhất.  
*That algorithm quickly finds the vectors nearest to the query.*

> **ANN — Approximate Nearest Neighbor, hàng xóm gần nhất gần đúng**  
> *ANN — Approximate Nearest Neighbor*
>
> ANN là một thuật toán tìm vector gần nhất một cách nhanh.  
> *ANN is an algorithm for finding the nearest vectors quickly.*
>
> Kết quả của nó chỉ *gần đúng*.  
> *Its result is only approximate.*
>
> "Gần đúng" nghe có vẻ tệ.  
> *"Approximate" sounds bad.*
>
> Đây thực ra là đánh đổi cực kỳ đáng giá.  
> *This is in fact an extremely worthwhile trade-off.*
>
> Cách quét đầy đủ so sánh câu hỏi với *cả tỷ* vector.  
> *A full scan compares the query against a billion vectors.*
>
> Cách đó chậm kinh khủng.  
> *That way is terribly slow.*
>
> ANN dùng mẹo để chỉ xét một phần nhỏ.  
> *ANN uses tricks to examine only a small portion.*
>
> Nó vẫn tìm ra *gần như* đúng top đầu.  
> *It still finds almost exactly the right top results.*
>
> Nó nhanh gấp hàng nghìn lần.  
> *It is thousands of times faster.*
>
> Ta sẽ mổ xẻ thuật toán HNSW ở Phần 3.  
> *We will dissect the HNSW algorithm in Part 3.*

```python
q_vec = embed("a light laptop with great battery")   # BƯỚC QUAN TRỌNG: embed câu hỏi bằng CÙNG model
# CRITICAL STEP: embed the query with the SAME model

results = col.aggregate([                    # bắt đầu một aggregation pipeline
    # start an aggregation pipeline
    {"$vectorSearch": {                      # STAGE 1: tìm theo vector
        # STAGE 1: search by vector
        "index": "vector_index",             # dùng index đã tạo ở Bước 3
        # use the index created in Step 3
        "path": "embedding",                 # tìm trong field "embedding"
        # search inside the "embedding" field
        "queryVector": q_vec,                # vector của câu hỏi
        # the query vector
        "numCandidates": 100,                # số ứng viên ANN sẽ cân nhắc (recall vs tốc độ — Phần 3)
        # how many candidates ANN considers (recall versus speed — Part 3)
        "limit": 5                           # trả về 5 kết quả tốt nhất
        # return the 5 best results
    }},
    {"$project": {                           # STAGE 2: "gọt" — chỉ giữ lại field cần thiết
        # STAGE 2: trim — keep only the needed fields
        "name": 1, "description": 1, "_id": 0,
        "score": {"$meta": "vectorSearchScore"}   # lôi điểm similarity ra để xem
        # pull out the similarity score so you can see it
    }}
])
```

Có vài chỗ đáng làm rõ trong đoạn trên.  
*A few spots in the block above deserve clarification.*

**`$project`** là một stage khác.  
*`$project` is another stage.*

Nó nghĩa là "chọn giữ hay bỏ field nào".  
*It means choosing which fields to keep or drop.*

Ghi `"name": 1` nghĩa là giữ field `name`.  
*Writing `"name": 1` means keeping the `name` field.*

Ghi `"_id": 0` nghĩa là bỏ field `_id` cho gọn.  
*Writing `"_id": 0` means dropping the `_id` field for tidiness.*

`_id` là mã định danh tự động của MongoDB.  
*`_id` is MongoDB's automatic identifier.*

**`$meta: "vectorSearchScore"`** là cách lôi ra **điểm similarity**.  
*`$meta: "vectorSearchScore"` is how you pull out the similarity score.*

Atlas chấm điểm đó cho mỗi kết quả.  
*Atlas assigns that score to every result.*

Đó là những con số kiểu 0.995 hay 0.303 ta tính tay ở Phần 1.  
*Those are numbers like 0.995 or 0.303 from our hand calculation in Part 1.*

`$meta` nghĩa là "lấy dữ liệu *bên lề*".  
*`$meta` means fetching side-channel data.*

Điểm số không nằm trong document gốc.  
*The score does not live in the original document.*

Điểm số do phép tìm kiếm sinh ra.  
*The score is produced by the search itself.*

> 🧩 **[Ngoài bài gốc] — Một điểm bài giảng gốc nói CHƯA CHÍNH XÁC**  
> *🧩 **[Beyond the original] — A point the original talk states INACCURATELY***
>
> Nhiều tài liệu hay nói gộp kiểu *"cosine dựa trên ANN"*.  
> *Many sources lump things together as "cosine is based on ANN".*
>
> Video gốc cũng nói như vậy.  
> *The original video says this too.*
>
> Cách nói đó làm người học tưởng ANN và cosine là một.  
> *That phrasing makes learners think ANN and cosine are the same thing.*
>
> **Không phải.**  
> *They are not.*
>
> Chúng là hai thứ khác nhau ở hai tầng khác nhau.  
> *They are two different things at two different layers.*
>
> **ANN là *thuật toán tìm*.**  
> *ANN is the search algorithm.*
>
> Nó quyết định *"tìm nhanh bằng cách nào"*.  
> *It decides how to search quickly.*
>
> Nó chọn cách đi tắt qua kho vector để khỏi quét hết.  
> *It picks shortcuts through the vector store to avoid a full scan.*
>
> **Cosine là *metric đo*.**  
> *Cosine is the similarity metric.*
>
> Nó quyết định *"đo độ giống giữa hai vector thế nào"*.  
> *It decides how similarity between two vectors is measured.*
>
> Cách đo có thể bằng góc hoặc bằng khoảng cách.  
> *The measure can be by angle or by distance.*
>
> Nói cách khác, ANN chọn ra một nhúm ứng viên tiềm năng cho nhanh.  
> *In other words, ANN quickly picks a handful of promising candidates.*
>
> Cosine dùng để *chấm điểm* các ứng viên đó.  
> *Cosine is then used to score those candidates.*
>
> Trộn lẫn hai khái niệm này là một câu bẫy phỏng vấn kinh điển.  
> *Mixing up these two concepts is a classic interview trap.*

## Bước 5 — Filtering (Lọc — dùng pre-filter)
*Step 5 — Filtering (using a pre-filter)*

Thường bạn không chỉ muốn "món gần ý nhất".  
*Usually you do not just want "the item closest to my intent".*

Bạn muốn thêm **một điều kiện** cho món gần ý nhất.  
*You want to add a condition to that closest item.*

Ví dụ điều kiện là laptop giá dưới 2000 đô.  
*An example condition is a laptop under 2000 dollars.*

Việc kèm điều kiện lọc theo **metadata** gọi là filtering.  
*Attaching conditions on metadata is called filtering.*

**Metadata — dữ liệu mô tả** là những field thông thường không phải vector.  
*Metadata is the ordinary non-vector fields.*

Ví dụ là giá, danh mục và tồn kho.  
*Examples are price, category and stock.*

Cách làm đúng là đặt điều kiện lọc **ngay bên trong** `$vectorSearch`.  
*The correct approach places the filter right inside `$vectorSearch`.*

Kiểu này gọi là **pre-filter — lọc trước hoặc trong khi tìm**.  
*This style is called a pre-filter.*

```python
results = col.aggregate([
    {"$vectorSearch": {
        "index": "vector_index", "path": "embedding",
        "queryVector": q_vec, "numCandidates": 150, "limit": 5,
        "filter": {                       # PRE-FILTER: chỉ xét laptop giá < 2000
            # PRE-FILTER: consider only laptops priced under 2000
            "category": {"$eq": "laptop"},   # $eq = "bằng" (equals)
            # $eq = equals
            "price": {"$lt": 2000}           # $lt = "nhỏ hơn" (less than)
            # $lt = less than
        }
    }},
    {"$project": {"name": 1, "price": 1, "_id": 0,
                  "score": {"$meta": "vectorSearchScore"}}}
])
```

Vì sao phải là **pre-filter**?  
*Why must it be a pre-filter?*

Vì sao không dùng **post-filter**?  
*Why not use a post-filter?*

Đây là một điểm rất tinh tế.  
*This point is very subtle.*

Đây cũng là một điểm cực kỳ quan trọng.  
*This point is also extremely important.*

Hãy đọc chậm.  
*Read it slowly.*

**Pre-filter** áp điều kiện lọc **ngay trong quá trình** ANN chọn ứng viên.  
*A pre-filter applies the condition during ANN's candidate selection.*

ANN chỉ xét những vector đã thoả điều kiện.  
*ANN only considers vectors already meeting the condition.*

Điều kiện đó là laptop dưới 2000.  
*That condition is a laptop under 2000.*

Kết quả vừa nhanh vừa đủ.  
*The result is both fast and complete.*

**Post-filter** để ANN chọn xong top-5 trước.  
*A post-filter lets ANN finish choosing the top 5 first.*

Bạn lọc *sau* bằng một stage `$match`.  
*You then filter afterwards with a `$match` stage.*

`$match` là stage "lọc theo điều kiện" thông thường.  
*`$match` is the ordinary condition-filtering stage.*

Vấn đề nằm ở một tình huống xấu.  
*The problem lies in one bad case.*

Cả 5 món ANN chọn ra *đều không phải laptop*.  
*All 5 items ANN picked are not laptops.*

Sau khi lọc bạn còn lại **0 kết quả**.  
*After filtering you are left with zero results.*

Trong kho vẫn thừa laptop.  
*The store still has plenty of laptops.*

ANN đã "chốt sổ" top-5 trước khi biết đến điều kiện lọc của bạn.  
*ANN locked in the top 5 before learning your condition.*

> 🧩 **Ví von cho dễ nhớ**  
> *🧩 **An analogy to make it stick***
>
> Pre-filter giống như **lọc ứng viên trước khi phỏng vấn**.  
> *A pre-filter is like screening candidates before the interview.*
>
> Bạn chỉ mời người đủ tiêu chí vào phòng.  
> *You invite only qualified people into the room.*
>
> Post-filter giống như **phỏng vấn xong 5 người rồi mới phát hiện chả ai đủ tiêu chí**.  
> *A post-filter is like interviewing 5 people and only then finding nobody qualifies.*
>
> Cách đó mất công vô ích.  
> *That way wastes effort.*
>
> Cách đó có khi tuyển hụt.  
> *That way can also leave the role unfilled.*
>
> Hãy luôn ưu tiên pre-filter.  
> *Always prefer the pre-filter.*
>
> Hãy nhớ khai field lọc là `type: filter` trong index ở Bước 3.  
> *Remember to declare filter fields as `type: filter` in the Step 3 index.*
>
> Bạn bỏ qua khai báo đó.  
> *You skip that declaration.*
>
> Pre-filter sẽ không chạy.  
> *The pre-filter will then not work.*

## 2.6. 🧪 LAB END-TO-END (copy vào là chạy được)
*2.6. 🧪 END-TO-END LAB (copy it in and it runs)*

Đây là bài lab hoàn chỉnh.  
*This is a complete lab.*

Nó gộp cả 5 bước cho bạn chạy thử thật.  
*It merges all five steps into a real run.*

Yêu cầu thứ nhất là một cụm Atlas.  
*The first requirement is an Atlas cluster.*

Gói miễn phí M0 là đủ.  
*The free M0 tier is enough.*

Yêu cầu thứ hai là một `OPENAI_API_KEY`.  
*The second requirement is an `OPENAI_API_KEY`.*

```python
"""
Lab: News Finder — tìm bài báo "giống về ý nghĩa" trên MongoDB Atlas.
Chuẩn bị:  pip install pymongo openai
Đặt sẵn 2 biến môi trường: MONGO_URI (chuỗi kết nối Atlas) và OPENAI_API_KEY.
"""
# Lab: News Finder — find articles "similar in meaning" on MongoDB Atlas.
# Setup:  pip install pymongo openai
# Prepare 2 environment variables: MONGO_URI (the Atlas connection string) and OPENAI_API_KEY.
import os, time
from pymongo import MongoClient
from pymongo.operations import SearchIndexModel
from openai import OpenAI

oa = OpenAI()
client = MongoClient(os.environ["MONGO_URI"])   # đọc chuỗi kết nối từ biến môi trường
# read the connection string from the environment variable
col = client["demo"]["news"]                    # database "demo", collection "news"
# the "demo" database and the "news" collection

def embed(text: str) -> list[float]:            # hàm sinh embedding — DÙNG CHUNG cho cả data & query
    # the embedding function — SHARED by both the data and the query
    return oa.embeddings.create(model="text-embedding-3-small",
                                input=text).data[0].embedding

# --- Bước 1 + 2: chuẩn bị dữ liệu và sinh embedding cho từng bài ---
# --- Steps 1 + 2: prepare the data and generate an embedding for each article ---
articles = [
    {"title": "Central bank raises interest rates",      "topic": "finance"},
    {"title": "New AI model beats humans at coding",     "topic": "tech"},
    {"title": "Stock markets fall after inflation data", "topic": "finance"},
    {"title": "Startup launches open-source LLM",        "topic": "tech"},
]
for a in articles:
    a["embedding"] = embed(a["title"])   # biến tiêu đề thành vector
    # turn the headline into a vector
col.delete_many({})                      # xoá dữ liệu cũ cho sạch (để chạy lại được nhiều lần)
# clear the old data (so the lab can be re-run many times)
col.insert_many(articles)                # chèn dữ liệu mới
# insert the new data

# --- Bước 3: tạo vector index (chỉ tạo nếu chưa có — gọi là "idempotent") ---
# --- Step 3: create the vector index (only if missing — this is called "idempotent") ---
existing = [i["name"] for i in col.list_search_indexes()]   # danh sách index đang có
# the list of indexes that already exist
if "vector_index" not in existing:
    col.create_search_index(SearchIndexModel(
        name="vector_index", type="vectorSearch",
        definition={"fields": [
            {"type": "vector", "path": "embedding",
             "numDimensions": 1536, "similarity": "cosine"},
            {"type": "filter", "path": "topic"},   # khai "topic" để pre-filter
            # declare "topic" for the pre-filter
        ]}
    ))
    print("Đang build index... (Atlas cần ~1 phút)")
    # this message says: building the index... (Atlas needs about 1 minute)
    time.sleep(60)   # tạm ngủ 60s chờ build. Thực tế nên POLL trạng thái index thay vì ngủ cứng.
    # sleep 60s to wait for the build. In practice, POLL the index status instead of a hard sleep.

# --- Bước 4 + 5: truy vấn + pre-filter ---
# --- Steps 4 + 5: query plus pre-filter ---
q_vec = embed("markets react to economic news")   # embed câu hỏi bằng CÙNG model
# embed the query with the SAME model
pipeline = [
    {"$vectorSearch": {
        "index": "vector_index", "path": "embedding",
        "queryVector": q_vec, "numCandidates": 50, "limit": 3,
        "filter": {"topic": {"$eq": "finance"}}   # chỉ lấy tin tài chính
        # keep finance news only
    }},
    {"$project": {"title": 1, "topic": 1, "_id": 0,
                  "score": {"$meta": "vectorSearchScore"}}}
]
for r in col.aggregate(pipeline):
    print(f"{r['score']:.3f}  {r['title']}")
# Kỳ vọng: 2 bài "finance" nổi lên đầu; bài AI/coding bị filter loại dù nội dung cũng "hot".
# Expected: the 2 "finance" articles rise to the top. The AI/coding article is filtered out despite being "hot" too.
```

Chạy xong bạn sẽ thấy hai bài tài chính đứng đầu với điểm cao.  
*After the run you will see the two finance articles on top with high scores.*

Đây là điều thú vị nhất.  
*Here is the most interesting bit.*

Câu hỏi *"markets react to economic news"* **không chứa chữ nào** trùng với tiêu đề *"Central bank raises interest rates"*.  
*The query "markets react to economic news" shares no word with the headline "Central bank raises interest rates".*

Hai câu đó vẫn khớp nhau.  
*Those two still match each other.*

Lý do là chúng gần nhau về *ý nghĩa*.  
*The reason is their closeness in meaning.*

Đó là vector search đang làm việc.  
*That is vector search at work.*

## 2.7. ⚠️ Ba lỗi thường gặp (và cách tránh)
*2.7. ⚠️ Three common mistakes (and how to avoid them)*

**Lỗi 1 — `numDimensions` không khớp model.**  
*Mistake 1 — `numDimensions` does not match the model.*

Bạn khai 768 trong index.  
*You declare 768 in the index.*

Model lại ra 1536 chiều.  
*The model outputs 1536 dimensions instead.*

Việc tạo index sẽ lỗi hoặc kết quả sẽ sai bét.  
*The index creation fails or the results come out completely wrong.*

Cách tránh là luôn tra số chiều của model trước.  
*The fix is to always look up the model's dimension count first.*

Sau đó bạn khai đúng con số ấy.  
*Then you declare exactly that number.*

**Lỗi 2 — Query lúc index chưa build xong.**  
*Mistake 2 — Querying before the index finishes building.*

Atlas cần thời gian "xây" index sau lệnh tạo.  
*Atlas needs time to build the index after the create command.*

Query ngay lập tức sẽ ra 0 kết quả một cách khó hiểu.  
*An immediate query returns zero results in a confusing way.*

Cách tránh là chờ trạng thái index chuyển sang `READY`.  
*The fix is to wait for the index status to turn `READY`.*

Bạn nên poll trạng thái thay vì đoán mò.  
*You should poll the status instead of guessing.*

**Lỗi 3 — Dùng post-filter thay vì pre-filter.**  
*Mistake 3 — Using a post-filter instead of a pre-filter.*

Cách đó dễ ra 0 kết quả.  
*That approach easily returns zero results.*

Cách đó cũng chậm.  
*That approach is also slow.*

Cách tránh là khai `type: filter` trong index.  
*The fix is to declare `type: filter` in the index.*

Sau đó bạn đặt điều kiện lọc *bên trong* `$vectorSearch`.  
*Then you put the filter condition inside `$vectorSearch`.*

## 2.8. ✅ Self-check Intermediate
*2.8. ✅ Self-check Intermediate*

**1. Vì sao query và data phải dùng cùng embedding model?**  
*1. Why must the query and the data use the same embedding model?*

**Điều gì xảy ra trong trường hợp ngược lại?**  
*What happens in the opposite case?*

**Chỗ tệ nhất nằm ở đâu?**  
*Where does the worst part lie?*

Gợi ý thứ nhất: khác model nghĩa là khác "bản đồ".  
*First hint: a different model means a different map.*

Gợi ý thứ hai: kết quả sẽ là rác.  
*Second hint: the results will be garbage.*

Gợi ý thứ ba: tệ nhất là hệ thống KHÔNG báo lỗi.  
*Third hint: worst of all, the system reports NO error.*

Đây là lỗi im lặng.  
*This is a silent error.*

**2. `numDimensions` trong định nghĩa index liên quan gì tới model bạn chọn?**  
*2. How does `numDimensions` in the index definition relate to your chosen model?*

Gợi ý: nó phải bằng đúng số chiều model xuất ra.  
*Hint: it must equal exactly the model's output dimension count.*

Ví dụ là `3-small` cho 1536 chiều.  
*An example is `3-small` at 1536 dimensions.*

**3. Pre-filter khác post-filter ở đâu?**  
*3. Where do a pre-filter and a post-filter differ?*

**Tại sao pre-filter thường tốt hơn?**  
*Why is a pre-filter usually better?*

Gợi ý thứ nhất: pre-filter lọc trong lúc ANN chọn ứng viên.  
*First hint: a pre-filter filters during ANN's candidate selection.*

Gợi ý thứ hai: cách đó nhanh và không hụt kết quả.  
*Second hint: that way is fast and misses nothing.*

Gợi ý thứ ba: post-filter lọc sau khi ANN đã chốt top-k.  
*Third hint: a post-filter filters after ANN has locked the top-k.*

Gợi ý thứ tư: cách đó dễ trả về rỗng.  
*Fourth hint: that way easily returns nothing.*

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu) — Nhìn xuống bên dưới bề mặt
*Part 3 — 🔴 ADVANCED — Looking beneath the surface*

> Ở phần này ta mổ ruột hệ thống.  
> *In this part we open up the system's internals.*
>
> Ta xem thuật toán bên trong `$vectorSearch`.  
> *We look at the algorithm inside `$vectorSearch`.*
>
> Ta xem các tham số điều khiển.  
> *We look at the control parameters.*
>
> Ta xem phần toán của cách đo độ giống.  
> *We look at the mathematics of the similarity measure.*
>
> Ta xem kỹ thuật nén để chạy ở quy mô lớn.  
> *We look at compression for running at large scale.*

Trước hết có một khái niệm sẽ xuất hiện liên tục.  
*First there is one concept coming back again and again.*

Khái niệm đó là **trade-off**.  
*That concept is the trade-off.*

> **Trade-off — sự đánh đổi**  
> *Trade-off*
>
> Đây là tình huống bạn **không thể được tất cả cùng lúc**.  
> *This is a situation where you cannot have everything at once.*
>
> Bạn muốn hơn ở cái này.  
> *You want more of one thing.*
>
> Bạn phải chịu kém ở cái kia.  
> *You must accept less of another.*
>
> Ví dụ đầu tiên: tốc độ cao thường đi kèm độ chính xác thấp.  
> *First example: high speed usually comes with low accuracy.*
>
> Ví dụ thứ hai: mức RAM thấp thường đi kèm chất lượng tìm kém.  
> *Second example: low RAM usually comes with poorer search quality.*
>
> Cả phần Advanced và Staff xoay quanh việc chọn đánh đổi đúng hoàn cảnh.  
> *The Advanced and Staff parts revolve around picking the right trade-off for the situation.*

## 3.1. Bên dưới `$vectorSearch`: thuật toán HNSW
*3.1. Beneath `$vectorSearch`: the HNSW algorithm*

Bạn gọi `$vectorSearch`.  
*You call `$vectorSearch`.*

Atlas dùng một thuật toán ANN tên là **HNSW**.  
*Atlas then uses an ANN algorithm called HNSW.*

> **HNSW — Hierarchical Navigable Small World, thế giới nhỏ có thể điều hướng, phân tầng**  
> *HNSW — Hierarchical Navigable Small World*
>
> Đây là một cách sắp xếp các vector thành một mạng lưới nhiều tầng.  
> *This is a way of arranging vectors into a multi-layer network.*
>
> Mạng lưới đó gọi là **graph**.  
> *That network is called a graph.*
>
> Cấu trúc này tìm hàng xóm gần nhất cực nhanh.  
> *This structure finds nearest neighbours extremely fast.*
>
> **Graph — đồ thị** là một tập các điểm nối với nhau bằng các đường.  
> *A graph is a set of points joined by edges.*
>
> Mỗi vector là một điểm.  
> *Each vector is one point.*
>
> Mỗi vector nối tới vài hàng xóm gần nó.  
> *Each vector links to a few of its close neighbours.*

Hãy hình dung cách nó chạy một cách nôm na.  
*Let us picture how it runs in plain terms.*

Bạn cần tìm một căn nhà trong thành phố.  
*You need to find a house in a city.*

HNSW xây nhiều *tầng bản đồ*.  
*HNSW builds several map layers.*

Tầng trên cùng chỉ có vài điểm mốc lớn như "quận".  
*The top layer holds only a few large landmarks such as districts.*

Tầng đó rất thưa thớt.  
*That layer is very sparse.*

Mỗi bước ở tầng đó nhảy rất xa.  
*Each step on that layer jumps very far.*

Bạn nhảy giữa các quận cho tới lúc tới gần khu vực đúng.  
*You hop between districts until you reach the right area.*

Rồi bạn *tụt xuống* tầng chi tiết hơn là "phường".  
*Then you drop down to a finer layer, the ward level.*

Rồi bạn xuống tầng chi tiết nhất là "từng con hẻm".  
*Then you go to the finest layer, the individual alleys.*

Ở đó bạn chốt căn nhà.  
*There you settle on the house.*

Cách đi từ thô đến mịn đưa bạn tới đích sau rất ít bước.  
*Going from coarse to fine brings you to the target in very few steps.*

Bạn không phải gõ cửa từng nhà.  
*You do not knock on every door.*

Cách đi này có một cái tên riêng.  
*This way of moving has its own name.*

Nó là **greedy traversal — duyệt tham lam**.  
*It is called greedy traversal.*

Ở mỗi tầng bạn luôn bước tới hàng xóm gần đích nhất.  
*On each layer you always step to the neighbour closest to the target.*

Mỗi bước cứ chọn cái tốt nhất trước mắt.  
*Each step simply takes the best option in sight.*

Giờ ta nói về **độ phức tạp**.  
*Now we talk about complexity.*

HNSW cho thời gian tìm kiếm khoảng **O(log N)**.  
*HNSW gives a search time of about O(log N).*

Cách quét toàn bộ gọi là **brute-force**.  
*The full-scan approach is called brute-force.*

Brute-force là **O(N)**.  
*Brute-force is O(N).*

> **Big-O — ký hiệu O(...)**  
> *Big-O notation*
>
> Đây là cách nhà lập trình mô tả độ phình to của công việc.  
> *This is how programmers describe the growth of the workload.*
>
> Công việc phình to theo mức phình to của dữ liệu.  
> *The workload grows along with the data.*
>
> `O(N)` nghĩa là dữ liệu tăng gấp đôi kéo công việc tăng gấp đôi.  
> *`O(N)` means doubling the data doubles the work.*
>
> Đó là quan hệ tuyến tính.  
> *That is a linear relationship.*
>
> `O(log N)` nghĩa là dữ liệu tăng *gấp đôi* chỉ kéo công việc tăng *thêm một chút xíu*.  
> *`O(log N)` means doubling the data adds only a tiny amount of work.*
>
> Quan hệ đó cực kỳ tốt với N lớn.  
> *That relationship is extremely good for large N.*
>
> Với 1 tỷ vector, `log N` chỉ khoảng 30.  
> *With 1 billion vectors, `log N` is only about 30.*
>
> Trong khi đó `N` là 1 tỷ.  
> *Meanwhile `N` is 1 billion.*
>
> Đó là lý do HNSW nhanh đến kinh ngạc.  
> *That is why HNSW is astonishingly fast.*

Có hai nhóm tham số điều khiển HNSW cần biết cho Atlas.  
*There are two parameter groups controlling HNSW in Atlas.*

**`numCandidates`** được điều chỉnh *lúc query*.  
*`numCandidates` is tuned at query time.*

Nó là một con số điểm trên graph.  
*It is a count of points on the graph.*

HNSW sẽ ghé thăm đúng số điểm đó.  
*HNSW will visit exactly that many points.*

Giá trị càng lớn càng dễ tìm ra đúng top thật.  
*A larger value makes finding the true top more likely.*

Khi đó recall cao hơn.  
*Recall is then higher.*

Giá trị càng lớn cũng càng chậm.  
*A larger value is also slower.*

Quy tắc ngón tay cái là `numCandidates ≈ 10–20 × limit`.  
*The rule of thumb is `numCandidates ≈ 10–20 × limit`.*

Bạn muốn 5 kết quả.  
*Suppose you want 5 results.*

Hãy đặt khoảng 50–100.  
*Set it to about 50–100.*

**`m`** và **`efConstruction`** được điều chỉnh *lúc xây index*.  
*`m` and `efConstruction` are tuned at index build time.*

`m` là số hàng xóm mỗi điểm được nối tới.  
*`m` is the number of neighbours each point links to.*

`efConstruction` là độ "kỹ càng" lúc xây.  
*`efConstruction` is the thoroughness of the build.*

Production hay dùng `m=32, efConstruction=200`.  
*Production commonly uses `m=32, efConstruction=200`.*

Chất lượng tìm kiếm thường bão hoà quanh `m≈32`.  
*Search quality usually saturates around `m≈32`.*

Tăng thêm đem lại ít lợi ích.  
*Going higher brings little benefit.*

Tăng thêm lại tốn RAM.  
*Going higher costs more RAM.*

Ở đây xuất hiện thuật ngữ **recall**.  
*The term recall appears here.*

Ta phải giải thích nó ngay.  
*We must explain it right away.*

Đây là thước đo chất lượng cốt lõi.  
*This is the core quality metric.*

> **Recall — sự thu hồi, tỉ lệ bắt trúng**  
> *Recall*
>
> Recall là tỉ lệ phần trăm bắt trúng của thuật toán gần đúng.  
> *Recall is the hit percentage of an approximate algorithm.*
>
> Tỉ lệ đó tính trên tập kết quả *đúng thật*.  
> *That percentage is measured against the truly correct set.*
>
> Giả sử top-5 đúng tuyệt đối gồm {A,B,C,D,E}.  
> *Suppose the absolutely correct top 5 is {A,B,C,D,E}.*
>
> ANN chỉ tìm ra {A,B,C,D,X}.  
> *ANN only finds {A,B,C,D,X}.*
>
> Nó bắt được 4 trên 5.  
> *It catches 4 out of 5.*
>
> Recall bằng 80%.  
> *Recall equals 80%.*
>
> **Ground truth — chân lý gốc** là tập kết quả đúng tuyệt đối để đối chiếu.  
> *Ground truth is the absolutely correct result set used for comparison.*
>
> Người ta thường tính nó bằng cách quét brute-force.  
> *People usually compute it with a brute-force scan.*
>
> Tăng `numCandidates` làm recall tăng.  
> *Raising `numCandidates` raises recall.*
>
> Tăng `numCandidates` cũng làm hệ thống chậm hơn.  
> *Raising `numCandidates` also makes the system slower.*
>
> Đây chính là trade-off *tốc độ ↔ độ chính xác*.  
> *This is exactly the speed versus accuracy trade-off.*

## 3.2. ANN vs ENN vs Flat trong Atlas 🧩
*3.2. ANN vs ENN vs Flat in Atlas 🧩*

"Gần đúng cho nhanh" không phải lúc nào cũng là lựa chọn tốt nhất.  
*"Approximate for speed" is not always the best choice.*

Atlas cho ba chế độ.  
*Atlas offers three modes.*

| Chế độ / Mode | Cơ chế / Mechanism | Khi nào dùng / When to use |
|---|---|---|
| **ANN (HNSW)** | Gần đúng, ~O(log N), mặc định / Approximate, about O(log N), the default | Đa số trường hợp: N lớn, cần độ trễ thấp / Most cases: large N with low latency needs |
| **ENN (exact)** | Quét chính xác 100%, bật bằng `exact: true` / A 100% exact scan, enabled with `exact: true` | N nhỏ (≤ ~10k) hoặc sau khi filter đã cắt còn rất ít, cần recall tuyệt đối / Small N (≤ ~10k) or a heavily filtered set, where perfect recall is required |
| **Flat index** | Quét vét cạn, khai `indexingMethod: "flat"` / An exhaustive scan, declared with `indexingMethod: "flat"` | Đa-tenant với filter cực chặt, mỗi tenant chỉ vài nghìn vector, HNSW xuống cấp ở đây / Multi-tenant with very tight filters, a few thousand vectors per tenant, where HNSW degrades |

> **ENN — Exact Nearest Neighbor, hàng xóm gần nhất chính xác**  
> *ENN — Exact Nearest Neighbor*
>
> ENN ngược với ANN.  
> *ENN is the opposite of ANN.*
>
> Nó **so câu hỏi với TẤT CẢ vector**.  
> *It compares the query against ALL vectors.*
>
> Nó đảm bảo tìm ra đúng top thật.  
> *It guarantees finding the true top results.*
>
> Recall của nó bằng 100%.  
> *Its recall is 100%.*
>
> Đổi lại nó chậm hơn với N lớn.  
> *In exchange it is slower for large N.*
>
> Với N nhỏ, chênh lệch tốc độ không đáng kể.  
> *For small N, the speed gap is negligible.*
>
> ENN là lựa chọn ngon trong trường hợp đó.  
> *ENN is a great choice in that case.*
>
> Bạn khỏi lo kết quả sai.  
> *You stop worrying about wrong results.*

```python
# ENN: chính xác tuyệt đối, hợp với tập nhỏ hoặc sau filter chặt
# ENN: absolutely exact, suited to small sets or heavily filtered ones
{"$vectorSearch": {"index": "vector_index", "path": "embedding",
                   "queryVector": q_vec, "exact": True, "limit": 50}}
```

## 3.3. Metric — chọn đúng cách đo độ giống (phần toán)
*3.3. Metric — choosing the right similarity measure (the maths)*

Có ba cách đo độ giống.  
*There are three ways to measure similarity.*

Mỗi cách gọi là một **metric**.  
*Each way is called a metric.*

Chọn sai metric là một **lỗi im lặng**.  
*Picking the wrong metric is a silent error.*

Chương trình không crash.  
*The program does not crash.*

Kết quả chỉ âm thầm tệ đi.  
*The results merely get worse in silence.*

**Cosine similarity** đo **góc** giữa hai vector.  
*Cosine similarity measures the angle between two vectors.*

Nó bỏ qua độ dài của chúng.  
*It ignores their lengths.*

```
cosine(A, B) = (A · B) / (‖A‖ · ‖B‖)   ∈ [-1, 1]
```

Trong công thức đó `A · B` là dot product.  
*In that formula `A · B` is the dot product.*

`‖A‖` là độ dài hay norm.  
*`‖A‖` is the length or norm.*

Công thức chia cho độ dài.  
*The formula divides by the length.*

Vậy cosine chỉ quan tâm *hướng*.  
*So cosine cares only about direction.*

Cosine không quan tâm *độ dài mũi tên*.  
*Cosine does not care about the arrow's length.*

Đây là lựa chọn **mặc định và an toàn nhất** cho embedding văn bản.  
*This is the default and safest choice for text embeddings.*

Lĩnh vực đó gọi tắt là NLP.  
*That field is abbreviated as NLP.*

**dotProduct** chỉ lấy `A · B`.  
*dotProduct takes only `A · B`.*

Nó **không chia cho độ dài**.  
*It does not divide by the length.*

Nó nhanh hơn cosine một chút.  
*It is slightly faster than cosine.*

NHƯNG nó có một điều kiện.  
*BUT it comes with a condition.*

Mọi vector phải được normalize về độ dài 1.  
*Every vector must be normalized to length 1.*

> **Normalize — chuẩn hoá**  
> *Normalize*
>
> Normalize một vector nghĩa là **chia nó cho chính độ dài của nó**.  
> *Normalizing a vector means dividing it by its own length.*
>
> Độ dài mới bằng đúng 1.  
> *The new length is exactly 1.*
>
> Phép này giữ nguyên hướng.  
> *This operation keeps the direction.*
>
> Phép này chỉ co giãn độ dài.  
> *This operation only rescales the length.*
>
> Mọi vector đều dài 1 sau khi normalize.  
> *After normalizing, every vector has length 1.*
>
> Lúc đó dotProduct và cosine cho kết quả giống hệt nhau.  
> *dotProduct and cosine then give identical results.*
>
> Giả sử vector *chưa* được normalize.  
> *Suppose the vectors are not normalized.*
>
> Bạn lại chọn dotProduct.  
> *And you still pick dotProduct.*
>
> Những vector "dài" hơn sẽ được điểm cao một cách bất công.  
> *Longer vectors then get unfairly high scores.*
>
> Recall tụt xuống.  
> *Recall drops.*
>
> Hệ thống **không báo lỗi**.  
> *The system reports no error.*

**euclidean** còn được gọi là **L2**.  
*euclidean is also called L2.*

Nó đo **khoảng cách đường chim bay** giữa hai điểm đầu mút.  
*It measures the straight-line distance between the two end points.*

Gần nhau về khoảng cách nghĩa là giống nhau.  
*Closeness in distance means similarity.*

Nó hợp với một số loại embedding ảnh.  
*It suits certain kinds of image embeddings.*

> **Quy tắc chọn metric**  
> *The rule for choosing a metric*
>
> Metric phải **khớp với cách model được huấn luyện**.  
> *The metric must match the way the model was trained.*
>
> Model NLP thường được huấn luyện theo cosine.  
> *NLP models are usually trained with cosine.*
>
> Vậy bạn chọn cosine cho chúng.  
> *So you pick cosine for them.*
>
> Đây là chỗ **khó thật sự**.  
> *This is the genuinely hard part.*
>
> Chọn sai *không làm chương trình chết*.  
> *A wrong choice does not kill the program.*
>
> Nó chỉ âm thầm trả kết quả kém hơn.  
> *It just silently returns worse results.*
>
> Đây là loại lỗi khó phát hiện nhất.  
> *This is the hardest kind of bug to spot.*

## 3.4. Quantization — nén vector 🧩 [cực quan trọng để scale]
*3.4. Quantization — compressing vectors 🧩 [critical for scaling]*

Một vector `float32` 1536 chiều chiếm **6.1 KB**.  
*One 1536-dimension `float32` vector takes 6.1 KB.*

**float32** là kiểu số thực dùng 32 bit.  
*`float32` is a real-number type using 32 bits.*

32 bit bằng 4 byte mỗi số.  
*32 bits equal 4 bytes per number.*

Phép tính là 1536 × 4 byte ≈ 6.1 KB.  
*The arithmetic is 1536 × 4 bytes ≈ 6.1 KB.*

Con số đó nghe nhỏ.  
*That number sounds small.*

Hãy nhân nó với **một tỷ** vector.  
*Multiply it by one billion vectors.*

Kết quả là khoảng 6.1 TB.  
*The result is about 6.1 TB.*

Tệ hơn nữa, HNSW cần giữ phần lớn chỗ đó **trong RAM**.  
*Worse still, HNSW must keep most of that in RAM.*

Chỉ như vậy nó mới tìm nhanh.  
*Only that way does it search fast.*

RAM đắt và có hạn.  
*RAM is expensive and limited.*

Đây là **nút thắt cổ chai (bottleneck)** lớn nhất lúc scale.  
*This is the biggest bottleneck when scaling.*

Giải pháp là **quantization — lượng tử hoá**.  
*The solution is quantization.*

Nói nôm na, nó **nén vector lại bằng cách dùng số thô hơn**.  
*In plain terms, it compresses vectors by using coarser numbers.*

**Scalar quantization (int8)** đổi mỗi số từ float32 sang int8.  
*Scalar quantization (int8) converts each number from float32 to int8.*

float32 chiếm 4 byte.  
*float32 takes 4 bytes.*

int8 chỉ chiếm 1 byte.  
*int8 takes only 1 byte.*

int8 là giá trị nguyên trong một khoảng nhỏ.  
*int8 is an integer within a small range.*

Cách này giảm RAM khoảng **75%**.  
*This approach cuts RAM by about 75%.*

Recall gần như giữ nguyên.  
*Recall stays almost unchanged.*

**Binary quantization (int1)** ép mỗi chiều xuống chỉ còn 1 bit.  
*Binary quantization (int1) squeezes each dimension down to 1 bit.*

Giá trị chỉ còn 0 hoặc 1.  
*The value is only 0 or 1.*

Cách này giảm RAM tới khoảng **97%**!  
*This approach cuts RAM by about 97%!*

Nó đánh đổi độ chính xác nhiều hơn.  
*It trades away more accuracy.*

Atlas có cơ chế **rescoring — chấm điểm lại**.  
*Atlas has a rescoring mechanism.*

Nó dùng bản nén để lọc thô ra một nhúm ứng viên thật nhanh.  
*It uses the compressed copy for a fast rough shortlist.*

Nó dùng bản gốc chính xác để chấm lại nhúm nhỏ đó.  
*It uses the exact original to rescore that small group.*

Cơ chế này gần như bù lại được độ chính xác đã mất.  
*This mechanism nearly recovers the lost accuracy.*

```json
{ "type": "vector", "path": "embedding", "numDimensions": 1536,
  "similarity": "cosine", "quantization": "scalar" }
```

> 🧩 **Ví von**  
> *🧩 **An analogy***
>
> Quantization giống như **nén ảnh sang JPEG**.  
> *Quantization is like compressing an image to JPEG.*
>
> Bạn mất một chút chi tiết.  
> *You lose a little detail.*
>
> Mắt thường khó thấy phần chi tiết đó.  
> *The naked eye barely notices that detail.*
>
> Đổi lại file nhỏ đi rất nhiều.  
> *In exchange the file shrinks a lot.*
>
> Với vector cũng vậy.  
> *The same holds for vectors.*
>
> Bạn mất chút độ chính xác.  
> *You lose a bit of accuracy.*
>
> Bạn đổi lấy khoản tiết kiệm RAM khổng lồ.  
> *You gain an enormous RAM saving.*
>
> Ở quy mô lớn, đây gần như là *bắt buộc*.  
> *At large scale this is almost mandatory.*

## 3.5. Hybrid search — kết hợp ngữ nghĩa + từ khoá
*3.5. Hybrid search — combining semantics with keywords*

Vector search giỏi về *ý nghĩa*.  
*Vector search is strong on meaning.*

Nó lại **dở với những chuỗi cần khớp CHÍNH XÁC**.  
*It is weak on strings needing an EXACT match.*

Ví dụ là mã sản phẩm (SKU), tên riêng và mã lỗi.  
*Examples are product codes (SKU), proper names and error codes.*

Bạn tìm "iPhone SKU A2342".  
*You search for "iPhone SKU A2342".*

Vector có thể trả về "điện thoại Apple na ná".  
*The vector may return roughly similar Apple phones.*

Nó có thể bỏ lỡ đúng cái mã đó.  
*It may miss that exact code.*

> **SKU — Stock Keeping Unit, mã định danh mặt hàng**  
> *SKU — Stock Keeping Unit*
>
> SKU là mã định danh riêng của một mặt hàng cụ thể trong kho.  
> *A SKU is the unique identifier of one specific item in stock.*
>
> Nó giống như số căn cước của sản phẩm.  
> *It is like a product's ID card number.*

Giải pháp là **hybrid search — tìm kiếm lai**.  
*The solution is hybrid search.*

Nó kết hợp `$vectorSearch` cho phần ngữ nghĩa.  
*It combines `$vectorSearch` for the semantic side.*

Nó kết hợp `$search` cho phần từ khoá.  
*It combines `$search` for the keyword side.*

`$search` là tìm toàn văn dựa trên thuật toán tính điểm cổ điển **BM25**.  
*`$search` is full-text search based on the classic BM25 scoring algorithm.*

Sau đó hệ thống **hợp nhất điểm** của hai bên.  
*The system then merges the scores from both sides.*

Cách hợp nhất phổ biến là **RRF**.  
*The common merging method is RRF.*

> **RRF — Reciprocal Rank Fusion, hợp nhất theo nghịch đảo thứ hạng**  
> *RRF — Reciprocal Rank Fusion*
>
> RRF là một công thức trộn hai bảng xếp hạng thành một.  
> *RRF is a formula blending two ranked lists into one.*
>
> Một tài liệu đứng cao ở *cả hai* bảng sẽ được đẩy lên đầu bảng chung.  
> *A document ranking high on both lists rises to the top of the merged list.*
>
> Hai bảng đó là bảng ngữ nghĩa và bảng từ khoá.  
> *Those two lists are the semantic one and the keyword one.*
>
> RRF cho điểm theo *nghịch đảo thứ hạng*.  
> *RRF assigns points by the reciprocal of the rank.*
>
> Đứng thứ 1 được nhiều điểm.  
> *Rank 1 earns many points.*
>
> Đứng thứ 10 được ít điểm.  
> *Rank 10 earns few points.*
>
> Sau đó nó cộng điểm hai bên lại.  
> *It then adds the two scores together.*

Trong thực tế production, hybrid search thường cho kết quả **tốt nhất**.  
*In real production, hybrid search usually gives the best results.*

Nó vừa bắt được ý nghĩa.  
*It captures meaning.*

Nó vừa không bỏ lỡ chuỗi khớp chính xác.  
*It also misses no exact string match.*

> 🧩 **[Ngoài bài gốc] — Reranking**  
> *🧩 **[Beyond the original] — Reranking***
>
> Atlas nay có thêm **Native Reranking**.  
> *Atlas now also offers Native Reranking.*
>
> Tính năng này đang ở public preview.  
> *This feature is in public preview.*
>
> Nó dùng model của Voyage AI.  
> *It uses a Voyage AI model.*
>
> Nó chạy thẳng trong aggregation pipeline.  
> *It runs directly inside the aggregation pipeline.*
>
> **Reranker — bộ xếp hạng lại** là một model chấm điểm lại kết quả.  
> *A reranker is a model rescoring the results.*
>
> Nó đọc *đồng thời* câu hỏi và từng kết quả ứng viên.  
> *It reads the query and each candidate result together.*
>
> Nhờ vậy nó chấm chính xác hơn.  
> *This way it scores more accurately.*
>
> Embedding hoạt động theo cách khác.  
> *An embedding works in a different way.*
>
> Embedding chấm câu hỏi và tài liệu *riêng rẽ*.  
> *An embedding encodes the query and the document separately.*
>
> MongoDB công bố nó cải thiện chất lượng truy hồi tới khoảng 30%.  
> *MongoDB reports a retrieval quality gain of up to about 30%.*
>
> Quy trình mạnh nhất hiện nay thường có ba chặng.  
> *The strongest pipeline today usually has three legs.*
>
> Vector search lấy khoảng 100 ứng viên.  
> *Vector search fetches about 100 candidates.*
>
> Reranker chấm lại nhóm đó.  
> *The reranker rescores that group.*
>
> Hệ thống giữ top 5–10.  
> *The system keeps the top 5 to 10.*

## 3.6. Code nâng cao — tự đo recall của ANN so với brute-force
*3.6. Advanced code — measuring ANN recall against brute-force*

Bạn muốn biết ANN của mình có "đủ tốt" không.  
*You want to know whether your ANN is good enough.*

Ta tự đo recall bằng cách so với kết quả brute-force chính xác.  
*We measure recall ourselves against the exact brute-force result.*

```python
import numpy as np   # thư viện tính toán số học nhanh
# a library for fast numerical computation

def cosine(a, b):    # tự viết hàm cosine để tính "chân lý gốc"
    # a hand-written cosine function for computing the ground truth
    a, b = np.array(a), np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# 1) Tính top-5 CHÍNH XÁC bằng cách quét toàn bộ (đây là ground truth)
# 1) Compute the EXACT top 5 with a full scan (this is the ground truth)
all_docs = list(col.find({}, {"embedding": 1, "title": 1}))   # lấy hết vector về máy
# pull every vector down to the local machine
exact = sorted(all_docs,
               key=lambda d: cosine(q_vec, d["embedding"]),
               reverse=True)[:5]                                # xếp giảm dần, lấy 5 đầu
# sort descending and take the first 5
exact_ids = {d["_id"] for d in exact}                          # tập id đúng thật
# the set of truly correct ids

# 2) Lấy top-5 từ ANN của Atlas
# 2) Get the top 5 from Atlas ANN
ann = list(col.aggregate([
    {"$vectorSearch": {"index": "vector_index", "path": "embedding",
                       "queryVector": q_vec, "numCandidates": 100, "limit": 5}},
    {"$project": {"_id": 1}}
]))
ann_ids = {d["_id"] for d in ann}

# 3) Recall = số món ANN bắt trúng / số món đúng thật
# 3) Recall = items ANN caught / items truly correct
recall = len(exact_ids & ann_ids) / len(exact_ids)   # & = giao hai tập hợp
# & = the intersection of two sets
print(f"recall@5 = {recall:.2f}")   # tăng numCandidates thì recall sẽ tăng
# raising numCandidates raises recall
```

Hãy chạy thử với nhiều mức `numCandidates` khác nhau.  
*Try running it at several different `numCandidates` levels.*

Bạn sẽ *thấy tận mắt* trade-off tốc độ ↔ recall.  
*You will see the speed versus recall trade-off with your own eyes.*

Giá trị lớn hơn đẩy recall gần 1.00 hơn.  
*A larger value pushes recall closer to 1.00.*

Số càng cao cũng làm query càng chậm.  
*A higher number also makes the query slower.*

## 3.7. ⚠️ Edge case (các trường hợp biên)
*3.7. ⚠️ Edge cases*

> **Edge case — trường hợp ở rìa, ở biên**  
> *Edge case*
>
> Đây là những tình huống hiếm và cực đoan.  
> *These are rare and extreme situations.*
>
> Chúng nằm ngoài kịch bản thông thường.  
> *They fall outside the ordinary scenario.*
>
> Bạn không lường trước chúng.  
> *You fail to anticipate them.*
>
> Hệ thống sẽ hỏng đúng lúc bạn không ngờ.  
> *The system then breaks at the least expected moment.*

**Filter cực chặt kết hợp HNSW.**  
*A very tight filter combined with HNSW.*

Điều kiện lọc cắt kho xuống chỉ còn vài nghìn vector.  
*The filter shrinks the store down to a few thousand vectors.*

HNSW **xuống cấp** trong tình huống này.  
*HNSW degrades in this situation.*

Cấu trúc graph trở nên thưa thớt trong vùng bị lọc.  
*The graph structure becomes sparse inside the filtered region.*

Thuật toán vì thế lạc đường.  
*The algorithm therefore loses its way.*

Cách xử lý là chuyển sang ENN hoặc Flat index.  
*The fix is to switch to ENN or a Flat index.*

**Cập nhật embedding thường xuyên.**  
*Updating embeddings frequently.*

Mỗi lần đổi vector, index HNSW phải xây lại một phần.  
*Each vector change forces a partial rebuild of the HNSW index.*

Việc đó tốn kém.  
*That is expensive.*

Cách xử lý là thiết kế sao cho vector ít phải đổi.  
*The fix is to design for rarely changing vectors.*

**Đổi embedding model.**  
*Changing the embedding model.*

Như đã cảnh báo, **toàn bộ index cũ trở thành rác**.  
*As warned before, the entire old index becomes garbage.*

Model mới cho một "bản đồ" hoàn toàn khác.  
*The new model gives a completely different map.*

Bạn phải re-embed lại toàn bộ dữ liệu.  
*You must re-embed all of the data.*

Bạn cũng phải làm **versioning — đánh phiên bản**.  
*You must also do versioning.*

Nhờ vậy việc chuyển đổi có kế hoạch.  
*This way the migration is planned.*

Dịch vụ không bị đứt gãy.  
*The service suffers no outage.*

**Vector rỗng hoặc sai số chiều.**  
*An empty vector or a wrong dimension count.*

Một document lỡ có `embedding = null`.  
*One document accidentally has `embedding = null`.*

Một document khác lỡ sai số chiều.  
*Another document accidentally has the wrong dimension count.*

Cách xử lý là validate — kiểm tra — *trước khi* chèn vào DB.  
*The fix is to validate before inserting into the DB.*

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống & lãnh đạo kỹ thuật)
*Part 4 — 🟣 STAFF LEVEL (Systems thinking and technical leadership)*

> Đây là phần phân biệt **senior** với **staff**.  
> *This is the part separating a senior from a staff engineer.*
>
> Senior giải đúng bài toán được giao.  
> *A senior solves the assigned problem correctly.*
>
> Staff quyết định *có nên giải theo cách này không*.  
> *A staff engineer decides whether this approach is the right one.*
>
> Staff biết hệ thống hỏng chỗ nào ở quy mô lớn.  
> *A staff engineer knows where the system breaks at scale.*
>
> Staff biết nó tốn bao nhiêu tiền.  
> *A staff engineer knows how much it costs.*
>
> Staff giải thích được cho sếp không rành kỹ thuật.  
> *A staff engineer can explain it to a non-technical boss.*

## 4.1. Scale trên Atlas: Search Nodes + quantization
*4.1. Scaling on Atlas: Search Nodes plus quantization*

Trước hết ta làm rõ hai khái niệm scale.  
*First we clarify two scaling concepts.*

> **Scale dọc (vertical) và scale ngang (horizontal)**  
> *Vertical scale and horizontal scale*
>
> **Scale dọc** là làm cho *một máy* mạnh hơn.  
> *Vertical scale means making one machine stronger.*
>
> Bạn thêm RAM và thêm CPU.  
> *You add RAM and CPU.*
>
> Cách này có giới hạn.  
> *This approach has a ceiling.*
>
> Một máy chỉ to được đến một mức.  
> *One machine can only grow so far.*
>
> **Scale ngang** là thêm *nhiều máy* chạy song song.  
> *Horizontal scale means adding many machines running in parallel.*
>
> Bạn chia việc cho chúng.  
> *You split the work across them.*
>
> Đây là cách xử lý dữ liệu khổng lồ.  
> *This is the way to handle enormous data.*

**Nút thắt cổ chai khi scale vector search chính là RAM.**  
*The bottleneck when scaling vector search is RAM.*

RAM dùng để giữ graph HNSW.  
*The RAM holds the HNSW graph.*

Một tỷ vector 1536 chiều chiếm khoảng 6.1 TB dữ liệu thô.  
*One billion 1536-dimension vectors take about 6.1 TB of raw data.*

Phần graph còn cộng thêm nữa.  
*The graph itself adds even more.*

Quy mô đó **không khả thi** trong trạng thái chưa nén.  
*That scale is not feasible in an uncompressed state.*

Có ba đòn bẩy để giải quyết.  
*There are three levers for solving this.*

**Đòn bẩy 1 — Quantization.**  
*Lever 1 — Quantization.*

Binary int1 kéo 6.1 TB xuống còn khoảng 180 GB.  
*Binary int1 pulls 6.1 TB down to about 180 GB.*

Đây là kỹ thuật *bắt buộc phải biết* ở tầm staff.  
*This is a must-know technique at staff level.*

Nó là khác biệt giữa "chạy được" và "phá sản vì tiền RAM".  
*It is the difference between a working system and bankruptcy from RAM costs.*

**Đòn bẩy 2 — Search Nodes.**  
*Lever 2 — Search Nodes.*

Tính năng này đã **GA — generally available**, tức phát hành chính thức.  
*This feature is already GA, meaning generally available.*

Đây là các **máy chủ RIÊNG chỉ lo việc tìm kiếm**.  
*These are dedicated servers handling search only.*

Chúng tách khỏi cụm database chính.  
*They are separated from the main database cluster.*

Vì sao điều đó quan trọng?  
*Why does that matter?*

Database chính đang bận phục vụ **OLTP**.  
*The main database is busy serving OLTP.*

**OLTP — Online Transaction Processing** là các giao dịch đời thường.  
*OLTP stands for Online Transaction Processing.*

Ví dụ là đặt hàng, cập nhật giỏ hàng và thanh toán.  
*Examples are placing orders, updating carts and paying.*

Vector search chạy chung với chúng.  
*Vector search then runs alongside them.*

Nó "giành" tài nguyên với các giao dịch này.  
*It competes with those transactions for resources.*

Cả hai bên đều chậm đi.  
*Both sides slow down.*

Tách Search Nodes ra giúp **cách ly workload — khối lượng công việc**.  
*Separating Search Nodes isolates the workload.*

Cách này giảm độ trễ tới khoảng 60%.  
*This cuts latency by up to about 60%.*

Cách này cũng cho phép tăng giảm sức mạnh tìm kiếm độc lập.  
*It also lets you scale search power independently.*

Cụm chính không bị đụng tới.  
*The main cluster is left untouched.*

**Đòn bẩy 3 — Sharding, tức phân mảnh.**  
*Lever 3 — Sharding.*

Bạn chia vector ra nhiều **shard — mảnh** trên nhiều máy.  
*You split the vectors into shards across many machines.*

Lúc query, hệ thống thực hiện **fan-out**.  
*At query time the system performs a fan-out.*

Nó bắn câu hỏi tới *tất cả* các shard cùng lúc.  
*It fires the query at every shard simultaneously.*

Nó gom top-k của từng shard lại.  
*It gathers the top-k from each shard.*

Nó trộn chúng ra top-k chung.  
*It merges them into one overall top-k.*

## 4.2. Khi nào NÊN / KHÔNG NÊN dùng Atlas Vector Search
*4.2. When you SHOULD and SHOULD NOT use Atlas Vector Search*

Đây là loại quyết định kiến trúc điển hình của staff.  
*This is a typical staff-level architecture decision.*

Không có câu trả lời "luôn đúng".  
*There is no always-correct answer.*

Ở đây chỉ có trade-off.  
*There are only trade-offs here.*

**NÊN dùng Atlas trong trường hợp sau.**  
*You SHOULD use Atlas in the following case.*

Bạn *đã* dùng MongoDB cho operational data.  
*You already use MongoDB for operational data.*

Khi đó vector, data và filter nằm trong **một query, một hệ thống**.  
*Vector, data and filter then live in one query and one system.*

Bạn không phải nuôi một vector database riêng.  
*You do not run a separate vector database.*

Bạn cũng không phải đồng bộ hai bên.  
*You also do not sync two sides.*

Việc đồng bộ vốn là nguồn gốc của data drift.  
*Syncing is the very source of data drift.*

Bạn còn được hybrid search ngay trên cùng vector.  
*You also get hybrid search on the same vectors.*

Bạn được thêm các tính năng bảo mật như **Queryable Encryption**.  
*You get security features such as Queryable Encryption.*

Queryable Encryption mã hoá dữ liệu của bạn.  
*Queryable Encryption encrypts your data.*

Bạn *vẫn truy vấn được* trên phần dữ liệu đã mã hoá.  
*You can still query the encrypted data.*

**KHÔNG NÊN dùng Atlas trong ba trường hợp sau.**  
*You should NOT use Atlas in the following three cases.*

Trong các trường hợp đó bạn nên cân nhắc một database chuyên dụng.  
*In those cases you should consider a specialised database.*

Trường hợp thứ nhất là bạn có **chục tỷ vector**.  
*The first case is tens of billions of vectors.*

Bạn cũng có yêu cầu độ trễ và recall khắt khe nhất.  
*You also have the strictest latency and recall requirements.*

Các database chuyên biệt được tối ưu ANN sâu hơn.  
*Specialised databases are more deeply optimised for ANN.*

Ví dụ là **Milvus**, **Pinecone** và **Qdrant**.  
*Examples are Milvus, Pinecone and Qdrant.*

Trường hợp thứ hai là bạn *chỉ* cần vector search thuần.  
*The second case is needing pure vector search only.*

Bạn không có dữ liệu quan hệ đi kèm.  
*You have no relational data alongside it.*

Dùng một database "béo" như Mongo cho một việc nhỏ là lãng phí.  
*Using a heavy database like Mongo for one small job is wasteful.*

Trường hợp thứ ba là team bạn đã ở Postgres.  
*The third case is a team already on Postgres.*

Số lượng vector N của bạn chỉ vừa phải.  
*Your vector count N is only moderate.*

**pgvector** khi đó rẻ và đủ dùng.  
*pgvector is then cheap and good enough.*

pgvector là tiện mở rộng vector cho PostgreSQL.  
*pgvector is the vector extension for PostgreSQL.*

| Tiêu chí / Criterion | MongoDB Atlas | Pinecone/Milvus/Qdrant | pgvector |
|---|---|---|---|
| Vector nằm cạnh operational data / Vector next to operational data | ✅ cùng chỗ / same place | ❌ tách riêng / separate | ✅ cùng chỗ / same place |
| Tối ưu ANN chuyên sâu / Deep ANN optimisation | Tốt / Good | ✅ Tốt nhất / Best | Khá / Fair |
| Phải vận hành thêm hệ thống riêng / Extra system to operate | Không / No | Có / Yes | Không / No |
| Hợp nhất khi / Best fit when | Đã dùng Mongo, cần filter + hybrid / Already on Mongo, needs filter plus hybrid | Vector-first, scale cực lớn / Vector-first at very large scale | Team Postgres, N vừa / A Postgres team with moderate N |

## 4.3. Chi phí, độ trễ, độ tin cậy, giám sát
*4.3. Cost, latency, reliability, monitoring*

Staff phải nắm bốn khía cạnh vận hành.  
*A staff engineer must master four operational aspects.*

**Cost — chi phí.**  
*Cost.*

Hai khoản chính là RAM và compute.  
*The two main items are RAM and compute.*

RAM dùng để giữ HNSW.  
*RAM holds the HNSW graph.*

Compute dùng để sinh embedding.  
*Compute generates the embeddings.*

Cách cắt thứ nhất là quantization để giảm RAM.  
*The first cut is quantization to reduce RAM.*

Cách cắt thứ hai là cache lại embedding của các câu hỏi hay lặp.  
*The second cut is caching embeddings of frequently repeated queries.*

Cách cắt thứ ba là **batch** embedding.  
*The third cut is batch embedding.*

Bạn gộp nhiều câu gọi model một lần thay vì gọi lẻ.  
*You group many sentences into one model call instead of separate calls.*

**Latency — độ trễ.**  
*Latency.*

Một truy vấn RAG tiêu tốn thời gian ở nhiều chặng.  
*One RAG query spends time across several legs.*

Chặng embed câu hỏi mất khoảng 30–80ms.  
*Embedding the query takes about 30–80ms.*

Chặng `$vectorSearch` mất khoảng 10–50ms.  
*The `$vectorSearch` leg takes about 10–50ms.*

Chặng gọi LLM sinh câu trả lời mất vài trăm ms đến vài giây.  
*Calling the LLM for the answer takes hundreds of milliseconds to seconds.*

Staff phải nhớ một điều.  
*A staff engineer must remember one thing.*

Hãy **đo bằng p99, không phải trung bình**.  
*Measure with p99, not the average.*

> **p50 / p95 / p99 và QPS**  
> *p50 / p95 / p99 and QPS*
>
> Đây là các mốc **phân vị (percentile)** của độ trễ.  
> *These are latency percentiles.*
>
> **p99 nghĩa là 99% số request nhanh hơn con số này.**  
> *p99 means 99% of requests are faster than this number.*
>
> Chỉ 1% chậm hơn nó.  
> *Only 1% are slower.*
>
> Vì sao p99 quan trọng hơn trung bình?  
> *Why does p99 matter more than the average?*
>
> Trung bình che giấu những cú lag hiếm nhưng chết người.  
> *The average hides rare but deadly lag spikes.*
>
> Chính cái 1% chậm nhất làm người dùng bực và bỏ đi.  
> *That slowest 1% is exactly what annoys users into leaving.*
>
> **QPS — Queries Per Second, số truy vấn mỗi giây** là thước đo tải.  
> *QPS stands for Queries Per Second and measures load.*
>
> Nó cho biết hệ chịu được bao nhiêu query đồng thời.  
> *It tells you how many concurrent queries the system can take.*

**Reliability và failure modes — độ tin cậy và các kiểu hỏng.**  
*Reliability and failure modes.*

Kiểu hỏng thứ nhất là đổi embedding model.  
*The first failure mode is changing the embedding model.*

Index cũ khi đó thành rác.  
*The old index then becomes garbage.*

Kiểu hỏng thứ hai là index build thất bại.  
*The second failure mode is a failed index build.*

Bạn cần một **fallback — phương án dự phòng** sang keyword search.  
*You need a fallback to keyword search.*

Nhờ vậy người dùng đỡ gặp màn hình trắng.  
*This spares the user a blank screen.*

Kiểu hỏng thứ ba là filter quá chặt.  
*The third failure mode is an overly tight filter.*

Recall của HNSW khi đó rớt.  
*HNSW recall then drops.*

**Monitoring — giám sát.**  
*Monitoring.*

Hãy theo dõi recall một cách định kỳ.  
*Track recall regularly.*

Bạn đo nó offline với ground truth.  
*You measure it offline against the ground truth.*

Hãy theo dõi p95 và p99.  
*Track p95 and p99.*

Hãy theo dõi mức RAM của index.  
*Track the index's RAM footprint.*

Hãy theo dõi tỉ lệ query trả về 0 kết quả.  
*Track the share of queries returning zero results.*

Hãy theo dõi trạng thái build index.  
*Track the index build status.*

Hãy theo dõi **drift** phân phối embedding.  
*Track drift in the embedding distribution.*

Drift là tình trạng dữ liệu thực tế dần lệch khỏi lúc train model.  
*Drift is real data slowly diverging from the model's training data.*

## 4.4. Ảnh hưởng tổ chức
*4.4. Organisational impact*

Staff không chỉ code.  
*A staff engineer does not only write code.*

Họ *giải thích và ra quyết định có hệ quả tiền bạc*.  
*They explain things and make decisions with financial consequences.*

**Giải thích cho người không rành kỹ thuật.**  
*Explaining to a non-technical stakeholder.*

Người đó gọi là **stakeholder — bên liên quan**.  
*That person is called a stakeholder.*

Đừng nói *"chúng ta chạy HNSW trên embedding 1536 chiều với cosine"*.  
*Do not say "we run HNSW over 1536-dimension embeddings with cosine".*

Hãy nói theo cách sau.  
*Say it the following way instead.*

Hệ thống không bắt khách gõ đúng từ.  
*The system does not force customers to type the exact word.*

Hệ thống hiểu **ý** của họ.  
*The system understands their intent.*

Nó giống một nhân viên hiểu câu "tôi cần laptop nhẹ, pin trâu".  
*It is like an assistant grasping "I need a light laptop with great battery life".*

Nhân viên đó chỉ đúng sản phẩm.  
*That assistant points to the right product.*

Khách đưa ảnh thay vì chữ.  
*The customer offers a photo instead of text.*

Hệ thống vẫn làm được việc đó.  
*The system still does the job.*

Hãy gắn câu chuyện với **kết quả kinh doanh**.  
*Tie the story to business outcomes.*

Ví dụ là tỉ lệ chuyển đổi và mức hài lòng của khách.  
*Examples are conversion rate and customer satisfaction.*

Đừng gắn nó với thuật ngữ kỹ thuật.  
*Do not tie it to technical jargon.*

**Chi phí ẩn phải nêu *trước* deadline.**  
*Hidden costs must be raised before the deadline.*

Khoản thứ nhất là chi phí gọi embedding model.  
*The first item is the cost of calling the embedding model.*

Khoản thứ hai là chi phí pipeline re-embed lúc đổi model.  
*The second item is the re-embedding pipeline cost on a model change.*

Khoản thứ ba là kỹ năng mới team phải học.  
*The third item is the new skills the team must learn.*

Ví dụ là đo recall và tuning tham số.  
*Examples are measuring recall and tuning parameters.*

Quyết định **Atlas hay vector database riêng** không chỉ là quyết định kỹ thuật.  
*Choosing Atlas versus a separate vector database is not only a technical decision.*

Nó là quyết định **kiến trúc, ngân sách và nhân sự vận hành**.  
*It is a decision about architecture, budget and operations staffing.*

Nhìn thấy được cả ba chiều đó phân biệt staff với senior.  
*Seeing all three dimensions separates a staff engineer from a senior.*

## 4.5. 📐 Câu hỏi system design mẫu + hướng trả lời staff
*4.5. 📐 A sample system design question with a staff-level answer*

> **"Thiết kế tính năng 'tìm sản phẩm giống nhau bằng ảnh' cho 200 triệu sản phẩm trên MongoDB Atlas, với p99 < 100ms."**  
> *"Design an image-based similar-product feature for 200 million products on MongoDB Atlas, with p99 under 100ms."*

Khung trả lời staff đi theo mạch **clarify → thiết kế → scale → trade-off**.  
*The staff answer follows the arc clarify → design → scale → trade-off.*

**1. Clarify — làm rõ trước khi vẽ.**  
*1. Clarify before drawing anything.*

QPS là bao nhiêu?  
*What is the QPS?*

Recall chấp nhận được là 95% hay 99%?  
*Is the acceptable recall 95% or 99%?*

Ảnh sản phẩm có cập nhật thường xuyên không?  
*Do product images change often?*

Có cần lọc theo giá, kho và danh mục không?  
*Is filtering by price, stock and category needed?*

Hỏi trước khi thiết kế là dấu hiệu của staff.  
*Asking before designing is a staff-level signal.*

Người đó không lao vào giải sai bài.  
*Such a person does not rush into solving the wrong problem.*

**2. Pipeline dữ liệu.**  
*2. The data pipeline.*

Ảnh đi qua một **image embedding model**.  
*The image goes through an image embedding model.*

Ví dụ là **CLIP** của OpenAI.  
*An example is CLIP from OpenAI.*

CLIP học chung một không gian cho *cả ảnh lẫn chữ*.  
*CLIP learns one shared space for both images and text.*

Nhờ vậy nó embed ảnh và text về cùng một "bản đồ".  
*This lets it embed images and text onto the same map.*

Đầu ra là vector 512–768 chiều.  
*The output is a 512–768 dimension vector.*

Bạn nhét vector đó vào document sản phẩm.  
*You drop that vector into the product document.*

Đó là Bước 1 và Bước 2.  
*That is Step 1 and Step 2.*

Ảnh câu hỏi phải đi qua **cùng model**.  
*The query image must go through the same model.*

**3. Index và filter.**  
*3. Index and filter.*

Bạn tạo vector index với `similarity: cosine`.  
*You create a vector index with `similarity: cosine`.*

Bạn khai `category`, `price` và `inStock` là `type: filter`.  
*You declare `category`, `price` and `inStock` as `type: filter`.*

Nhờ vậy bạn dùng được **pre-filter**.  
*This enables the pre-filter.*

Đó là Bước 3 và Bước 5.  
*That is Step 3 and Step 5.*

Bạn đặt `numCandidates ≈ 200` để đạt recall khoảng 97%.  
*You set `numCandidates ≈ 200` to reach about 97% recall.*

**4. Scale.**  
*4. Scale.*

200 triệu × khoảng 3KB ≈ 600GB.  
*200 million × about 3KB ≈ 600GB.*

Bạn dùng **scalar quantization** để vừa RAM.  
*You use scalar quantization to fit into RAM.*

Bạn bật **Search Nodes** tách khỏi OLTP.  
*You turn on Search Nodes separated from OLTP.*

Bạn **shard** khi cần.  
*You shard when needed.*

Bạn cache embedding của các ảnh câu hỏi phổ biến.  
*You cache embeddings of popular query images.*

**5. Trade-off và failure.**  
*5. Trade-offs and failures.*

Bạn chọn recall 97% để đạt p99 100ms.  
*You pick 97% recall in order to hit a p99 of 100ms.*

Với gợi ý sản phẩm, người dùng chịu được sai lệch 3%.  
*For product recommendations, users tolerate a 3% miss.*

Bạn chuẩn bị **fallback** sang duyệt theo danh mục.  
*You prepare a fallback to category browsing.*

Fallback đó dùng lúc service vector lỗi.  
*That fallback is for a vector service failure.*

Bạn làm versioning embedding để re-index dần.  
*You version the embeddings for a gradual re-index.*

Hãy nói thẳng cái đánh đổi.  
*State the trade-off plainly.*

Bạn đổi 3% recall lấy p99 100ms.  
*You trade 3% recall for a p99 of 100ms.*

Bạn giữ vector cạnh operational data.  
*You keep the vectors next to the operational data.*

Nhờ vậy bạn lọc giá và kho **trong cùng một query**.  
*This lets you filter price and stock within a single query.*

Bạn không phải đồng bộ sang một vector database riêng.  
*You avoid syncing to a separate vector database.*

Điểm ăn tiền của một câu trả lời staff nằm ở hai thứ.  
*The winning part of a staff answer lies in two things.*

Thứ nhất là **con số cụ thể và đánh đổi có chủ đích**.  
*The first is concrete numbers and deliberate trade-offs.*

Thứ hai là biết tận dụng lợi thế riêng của Atlas.  
*The second is exploiting Atlas's own advantage.*

Vector nằm cạnh data cho phép pre-filter và hybrid trong một query.  
*Vectors beside the data enable pre-filter and hybrid in one query.*

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN (Interview Cheatsheet)
*Part 5 — 🎯 WRAPPING UP FOR THE INTERVIEW (Cheatsheet)*

## 5.1. Keywords bắt buộc nhớ
*5.1. Keywords you must remember*

| Keyword / Keyword | Định nghĩa 1 dòng / One-line definition |
|---|---|
| **Vector / embedding** | Dãy số biểu diễn ý nghĩa của một item, giống nhau thành gần nhau / A list of numbers representing an item's meaning, where alike means close |
| **Dimension** | Mỗi chiều là một đặc trưng trừu tượng, số chiều do model quyết định / Each dimension is an abstract feature, and the model fixes the count |
| **Embedding model** | Model biến data thành vector (OpenAI 3-small/large, Hugging Face, Voyage 4) / The model turning data into vectors (OpenAI 3-small/large, Hugging Face, Voyage 4) |
| **`$vectorSearch`** | Stage đầu của aggregation pipeline, chạy ANN hoặc ENN để tìm vector gần / The first aggregation pipeline stage, running ANN or ENN to find near vectors |
| **Aggregation pipeline** | Dây chuyền xử lý dữ liệu qua nhiều stage nối tiếp / A data processing line running through consecutive stages |
| **ANN** | Approximate Nearest Neighbor — tìm nhanh, gần đúng, ~O(log N) / Approximate Nearest Neighbor — fast, approximate, about O(log N) |
| **ENN / `exact:true`** | Exact NN — chính xác 100%, dùng cho N nhỏ hoặc sau filter chặt / Exact NN — 100% accurate, for small N or after a tight filter |
| **HNSW** | Graph nhiều tầng, thuật toán ANN mặc định của Atlas / A multi-layer graph, the default ANN algorithm in Atlas |
| **Cosine similarity** | Metric đo độ giống theo **hướng** của 2 vector, ∈ [-1, 1] / A metric measuring similarity by the direction of 2 vectors, ∈ [-1, 1] |
| **dotProduct / euclidean** | Metric khác, dotProduct chỉ đúng với vector đã normalize / Other metrics, where dotProduct is correct only for normalized vectors |
| **numCandidates** | Số ứng viên ANN duyệt, cao thành recall cao và chậm hơn (~10–20×limit) / The candidate count ANN visits, higher meaning higher recall and more delay (~10–20×limit) |
| **numDimensions** | Số chiều khai trong index, PHẢI khớp model / The dimension count declared in the index, which MUST match the model |
| **Pre-filter (`filter`)** | Lọc metadata *trong* `$vectorSearch`, cần khai `type: filter` / Metadata filtering inside `$vectorSearch`, requiring `type: filter` |
| **`vectorSearchScore`** | `$meta` để lấy điểm similarity của kết quả / The `$meta` key for reading a result's similarity score |
| **Quantization** | Nén vector (scalar int8 ~-75% RAM, binary int1 ~-97% kèm rescoring) / Vector compression (scalar int8 ~-75% RAM, binary int1 ~-97% with rescoring) |
| **Search Nodes** | Node riêng cách ly workload vector search, scale độc lập / Dedicated nodes isolating the vector search workload, scaled independently |
| **Hybrid search** | Kết hợp `$vectorSearch` (ngữ nghĩa) với `$search` (từ khoá), trộn bằng RRF / Combining `$vectorSearch` (semantic) with `$search` (keyword), merged by RRF |
| **RAG** | Retrieval-Augmented Generation — vector search cấp ngữ cảnh cho LLM / Retrieval-Augmented Generation — vector search feeding context to an LLM |
| **Recall** | Phần trăm kết quả đúng mà ANN tìm được so với exact / The percentage of correct results ANN finds compared with exact search |
| **Reranker** | Model chấm lại ứng viên, đọc *cùng lúc* query và tài liệu (Voyage, native) / A model rescoring candidates by reading query and document together (Voyage, native) |

## 5.2. Core concepts (nếu chỉ được nhớ mười điều)
*5.2. Core concepts (if you may remember only ten things)*

**1.** Vector search tìm theo **ý nghĩa và đặc trưng**.  
*1. Vector search searches by meaning and features.*

Nó không tìm theo từ khoá.  
*It does not search by keyword.*

Nó giúp bạn "tìm cái không tả được bằng lời".  
*It helps you find what you cannot put into words.*

**2.** Năm bước là data model → embeddings → vector index → truy vấn `$vectorSearch` → filtering.  
*2. The five steps are data model → embeddings → vector index → `$vectorSearch` query → filtering.*

**3.** Query và data **phải dùng cùng một embedding model**.  
*3. The query and the data must use the same embedding model.*

`numDimensions` phải khớp model.  
*`numDimensions` must match the model.*

**4.** `$vectorSearch` là **một stage** trong aggregation pipeline.  
*4. `$vectorSearch` is one stage in the aggregation pipeline.*

Nó chạy **ANN (HNSW)**.  
*It runs ANN, namely HNSW.*

**Cosine** là metric.  
*Cosine is the metric.*

**ANN ≠ cosine.**  
*ANN is not cosine.*

**5.** `numCandidates` cao cho recall cao.  
*5. A high `numCandidates` gives high recall.*

`numCandidates` cao cũng chậm hơn.  
*A high `numCandidates` is also slower.*

Mức tham chiếu là khoảng 10–20 × limit.  
*The reference level is about 10–20 × limit.*

Với N nhỏ hoặc filter chặt, hãy dùng ENN hoặc Flat.  
*For small N or a tight filter, use ENN or Flat.*

**6.** **Pre-filter** tốt hơn post-filter.  
*6. A pre-filter beats a post-filter.*

Bạn phải khai `type: filter` cho nó.  
*You must declare `type: filter` for it.*

Nó nhanh hơn.  
*It is faster.*

Nó tránh trả về 0 kết quả.  
*It avoids returning zero results.*

**7.** Lợi thế cốt lõi của Atlas là **vector nằm cạnh operational data**.  
*7. Atlas's core advantage is the vector sitting beside the operational data.*

Bạn làm filter và hybrid trong một query.  
*You do filtering and hybrid search in one query.*

Bạn khỏi cần một vector database riêng.  
*You need no separate vector database.*

**8.** Scale gặp **nút thắt RAM**.  
*8. Scaling hits the RAM bottleneck.*

Ba lời giải là **quantization** (int8 hoặc int1), **Search Nodes** và sharding.  
*The three answers are quantization (int8 or int1), Search Nodes and sharding.*

**9.** Đổi embedding model biến index cũ thành rác.  
*9. Changing the embedding model turns the old index into garbage.*

Bạn cần versioning và một kế hoạch re-embed.  
*You need versioning and a re-embedding plan.*

**10.** Chọn sai metric là một **lỗi im lặng**.  
*10. Picking the wrong metric is a silent error.*

Ví dụ là dùng dotProduct với vector chưa normalize.  
*An example is dotProduct on unnormalized vectors.*

Recall tụt xuống.  
*Recall drops.*

Hệ thống không báo gì cả.  
*The system gives no warning at all.*

## 5.3. Mental models / analogy
*5.3. Mental models and analogies*

**"Trợ lý mua sắm hiểu ý".**  
*"The shopping assistant who gets your intent."*

Bạn mô tả lờ mờ hoặc đưa ảnh.  
*You describe it vaguely or hand over a photo.*

Nó chỉ đúng món.  
*It points to the right item.*

**"Tấm bản đồ ý nghĩa".**  
*"The map of meaning."*

Mọi item là một toạ độ.  
*Every item is a coordinate.*

Search là việc tìm hàng xóm gần nhất.  
*Search is finding the nearest neighbour.*

**Pre-filter là lọc ứng viên trước khi mời vào phỏng vấn.**  
*A pre-filter screens candidates before inviting them to interview.*

Post-filter là phỏng vấn xong mới loại.  
*A post-filter rejects only after the interview is over.*

Cách sau tốn công và dễ hụt người.  
*The latter wastes effort and easily comes up empty.*

**Quantization là nén JPEG.**  
*Quantization is JPEG compression.*

Bạn mất chút chi tiết.  
*You lose a little detail.*

Bạn tiết kiệm RAM khổng lồ.  
*You save an enormous amount of RAM.*

**ANN chọn ứng viên cho nhanh.**  
*ANN picks candidates for speed.*

**Cosine chấm điểm cho chuẩn.**  
*Cosine scores them for accuracy.*

Đó là hai việc khác nhau.  
*These are two different jobs.*

## 5.4. Code cần thuộc lòng
*5.4. Code to know by heart*

**(a) `$vectorSearch` kèm pre-filter — hay bị bắt viết tại chỗ.**  
*(a) `$vectorSearch` with a pre-filter — often asked for on the spot.*

```python
db.col.aggregate([
  {"$vectorSearch": {"index": "vector_index", "path": "embedding",
     "queryVector": q, "numCandidates": 100, "limit": 5,
     "filter": {"category": {"$eq": "laptop"}}}},
  {"$project": {"name": 1, "score": {"$meta": "vectorSearchScore"}}}
])
```

**(b) Định nghĩa index.**  
*(b) The index definition.*

```json
{"fields": [
  {"type": "vector", "path": "embedding", "numDimensions": 1536, "similarity": "cosine"},
  {"type": "filter", "path": "category"}
]}
```

**(c) Sinh embedding CÙNG model cho cả data lẫn query.**  
*(c) Generate embeddings with the SAME model for both data and query.*

```python
def embed(t):
    return oa.embeddings.create(model="text-embedding-3-small", input=t).data[0].embedding
```

## 5.5. Câu hỏi phỏng vấn thường gặp + gợi ý trả lời
*5.5. Common interview questions with suggested answers*

**1. "Kể 5 bước triển khai vector search trên Atlas."**  
*1. "Name the five steps to implement vector search on Atlas."*

Trả lời là data model → generate embeddings → create vector index → truy vấn `$vectorSearch` → filtering.  
*The answer is data model → generate embeddings → create vector index → `$vectorSearch` query → filtering.*

Hãy giải thích ngắn *tại sao* mỗi bước tồn tại.  
*Briefly explain why each step exists.*

**2. "ANN với cosine similarity là một à?"** *(câu bẫy)*  
*2. "Are ANN and cosine similarity the same thing?" (a trap question)*

Trả lời là không.  
*The answer is no.*

**ANN là thuật toán tìm nhanh**, cụ thể là HNSW.  
*ANN is the fast search algorithm, specifically HNSW.*

**Cosine là metric đo độ giống.**  
*Cosine is the similarity metric.*

ANN chọn ứng viên.  
*ANN picks the candidates.*

Cosine chấm điểm.  
*Cosine scores them.*

**3. "Query trả 0 kết quả dù data có, sai ở đâu?"** *(câu debug)*  
*3. "The query returns zero results although the data exists — what is wrong?" (a debugging question)*

Hãy nghi ngờ theo thứ tự sau.  
*Suspect the causes in the following order.*

Nghi ngờ thứ nhất là index chưa build xong.  
*The first suspect is an index still finishing its build.*

Nghi ngờ thứ hai là query và data khác model.  
*The second suspect is a query and data on different models.*

Nghi ngờ thứ ba là số chiều bị lệch.  
*The third suspect is a mismatched dimension count.*

Nghi ngờ thứ tư là post-filter đã loại hết kết quả.  
*The fourth suspect is a post-filter wiping out every result.*

Nghi ngờ thứ năm là field lọc chưa khai `type: filter`.  
*The fifth suspect is a filter field never declared as `type: filter`.*

**4. "Pre-filter vs post-filter, dùng cái nào?"**  
*4. "Pre-filter versus post-filter — which one do you use?"*

Pre-filter nằm trong `$vectorSearch`.  
*The pre-filter sits inside `$vectorSearch`.*

Nó cần khai `type: filter`.  
*It needs a `type: filter` declaration.*

Nó nhanh và không hụt kết quả.  
*It is fast and misses nothing.*

Post-filter là một `$match` chạy sau.  
*The post-filter is a `$match` running afterwards.*

Nó dễ trả về rỗng.  
*It easily returns nothing.*

Lý do là ANN đã chốt top-k từ trước.  
*ANN had already locked the top-k beforehand.*

**5. "Scale 1 tỷ vector trên Atlas lo gì nhất?"** *(câu con số)*  
*5. "Scaling 1 billion vectors on Atlas — what worries you most?" (a numbers question)*

Nỗi lo lớn nhất là RAM để giữ HNSW.  
*The biggest worry is the RAM holding HNSW.*

Lời giải thứ nhất là **quantization**.  
*The first answer is quantization.*

int8 giảm khoảng 75%.  
*int8 cuts about 75%.*

binary giảm khoảng 97%.  
*binary cuts about 97%.*

Lời giải thứ hai là **Search Nodes** để tách workload.  
*The second answer is Search Nodes for workload separation.*

Lời giải thứ ba là sharding.  
*The third answer is sharding.*

Hãy nêu được con số khoảng 6KB mỗi vector.  
*Be able to quote about 6KB per vector.*

Hãy nêu được khoảng 6TB cho 1 tỷ vector.  
*Be able to quote about 6TB for 1 billion vectors.*

**6. "Khi nào KHÔNG dùng Atlas mà chọn vector DB riêng?"** *(câu staff)*  
*6. "When do you NOT use Atlas and pick a dedicated vector DB?" (a staff question)*

Trường hợp thứ nhất là vector-first với chục tỷ vector.  
*The first case is vector-first work with tens of billions of vectors.*

Yêu cầu latency và recall khắt khe nhất cũng thuộc trường hợp này.  
*The strictest latency and recall demands belong to this case too.*

Khi đó bạn chọn Milvus hoặc Pinecone.  
*You then pick Milvus or Pinecone.*

Trường hợp thứ hai là team Postgres với N vừa phải.  
*The second case is a Postgres team with moderate N.*

Khi đó bạn chọn pgvector.  
*You then pick pgvector.*

Đừng thêm hệ thống mới một cách thừa thãi.  
*Do not add a new system needlessly.*

Vector nằm cạnh data thường đã đủ dùng.  
*Vectors beside the data are usually enough.*

**7. "Đổi embedding model có ảnh hưởng gì?"**  
*7. "What happens if you change the embedding model?"*

Toàn bộ index cũ trở nên vô dụng.  
*The entire old index becomes useless.*

Lý do là không gian vector đã khác.  
*The vector space is now different.*

Bạn phải re-embed toàn bộ dữ liệu.  
*You must re-embed all of the data.*

Bạn phải làm versioning.  
*You must do versioning.*

Bạn phải có kế hoạch migration.  
*You must have a migration plan.*

## 5.6. One-liner đắt giá
*5.6. High-value one-liners*

*"Vector search tìm cái khách **ý**, không phải cái khách **gõ** — kể cả khi khách đưa ảnh thay vì chữ."*  
*"Vector search finds what the customer means, not what they type — even with a photo instead of words."*

*"ANN quyết tìm nhanh thế nào, cosine quyết đo giống thế nào — đừng gộp hai khái niệm."*  
*"ANN decides how to search fast, cosine decides how to measure likeness — never merge the two."*

*"Pre-filter là lọc trước khi ANN chọn; post-filter là hối hận sau khi ANN đã chốt."*  
*"A pre-filter screens before ANN picks; a post-filter regrets after ANN has locked in."*

*"Lợi thế lớn nhất của Atlas không phải tốc độ ANN, mà là vector **nằm cạnh** data để filter và hybrid trong một query."*  
*"Atlas's biggest edge is not ANN speed but vectors beside the data, for filtering and hybrid in one query."*

*"Ở tỷ vector, kẻ thù là RAM — quantization là bạn thân, Search Nodes là cứu cánh."*  
*"At a billion vectors the enemy is RAM — quantization is your friend, Search Nodes your rescue."*

*"Query và data khác model là lỗi im lặng chết người: không crash, chỉ trả rác."*  
*"A query and data on different models is a deadly silent error: no crash, just garbage."*

---

### 📌 Ghi chú cập nhật (giữa 2026)
*📌 Update notes (mid-2026)*

**Embedding model OpenAI.**  
*The OpenAI embedding model.*

Hãy dùng `text-embedding-3-small` với 1536 chiều.  
*Use `text-embedding-3-small` at 1536 dimensions.*

Hãy dùng `-large` với 3072 chiều.  
*Use `-large` at 3072 dimensions.*

Đừng dùng GPT-3.  
*Do not use GPT-3.*

GPT-3 là model sinh chữ.  
*GPT-3 is a text generation model.*

**Atlas Vector Search.**  
*Atlas Vector Search.*

`$vectorSearch` đã GA.  
*`$vectorSearch` is already GA.*

ANN có từ MongoDB 6.0.11 trở lên.  
*ANN is available from MongoDB 6.0.11 onward.*

ENN có từ 6.0.16 và 7.0.10 trở lên.  
*ENN is available from 6.0.16 and 7.0.10 onward.*

Atlas hỗ trợ **scalar và binary quantization**.  
*Atlas supports scalar and binary quantization.*

Atlas hỗ trợ **Search Nodes** ở mức GA.  
*Atlas supports Search Nodes at GA level.*

Atlas hỗ trợ **Flat index** cho đa-tenant.  
*Atlas supports the Flat index for multi-tenant setups.*

Atlas hỗ trợ tối đa khoảng **8192 chiều**.  
*Atlas supports up to about 8192 dimensions.*

Atlas tương thích **Queryable Encryption**.  
*Atlas is compatible with Queryable Encryption.*

**Mới giữa 2026 và đáng để ý.**  
*New in mid-2026 and worth noting.*

Bộ model **Voyage 4** gồm voyage-4, -large, -lite, -nano và multimodal-3.5.  
*The Voyage 4 family includes voyage-4, -large, -lite, -nano and multimodal-3.5.*

Bạn truy cập chúng qua **Atlas Embedding & Reranking API**.  
*You access them through the Atlas Embedding & Reranking API.*

**Automated Embedding** cho Atlas tự sinh và tự cập nhật embedding.  
*Automated Embedding lets Atlas generate and refresh embeddings by itself.*

Tính năng đó đang ở *public preview*.  
*That feature is in public preview.*

**Native Reranking** chạy ngay trong pipeline.  
*Native Reranking runs right inside the pipeline.*

Tính năng đó cũng đang ở public preview.  
*That feature is also in public preview.*

Nó cải thiện chất lượng tới khoảng 30%.  
*It improves quality by up to about 30%.*

MongoDB 8.3 đã GA.  
*MongoDB 8.3 is now GA.*

Nhiều thứ vẫn còn ở mức "preview".  
*Many of these are still at preview level.*

Hãy kiểm tra tài liệu chính thức trước khi lên production.  
*Check the official documentation before going to production.*

**Nguồn tra cứu chính thức.**  
*The official reference source.*

Địa chỉ là `mongodb.com/docs/atlas/atlas-vector-search`.  
*The address is `mongodb.com/docs/atlas/atlas-vector-search`.*
