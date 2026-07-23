# Performing Vector Search — thực hiện tìm kiếm vector trong MongoDB: Giáo trình SIÊU dễ hiểu
*Performing Vector Search in MongoDB: An Extremely Easy Guide*

### Từ người chưa biết gì đến tư duy Staff Engineer với code Node.js
*From complete beginner to Staff Engineer thinking with Node.js code*

> **Nguồn chất liệu**  
> *Source material*
>
> Nội dung dựa trên bài giảng *"Performing Vector Search in MongoDB"*.  
> *The content uses the lecture "Performing Vector Search in MongoDB".*
>
> Bài giảng trình bày quy trình query — câu truy vấn gồm 7 bước.  
> *The lecture presents a seven-step query process.*
>
> Bài giảng cũng trình bày toán tử `$vectorSearch`.  
> *The lecture also presents the `$vectorSearch` operator.*
>
> **Điểm khác biệt của bản này**  
> *Differences in this version*
>
> Bản này trình bày chậm hơn.  
> *This version moves more slowly.*
>
> Bản này trình bày dài hơn.  
> *This version provides more detail.*
>
> Bản này giải thích mọi thuật ngữ ngay lần xuất hiện đầu tiên.  
> *This version explains every term at its first appearance.*
>
> Bản này cũng giải thích mọi từ tiếng Anh ngay lần xuất hiện đầu tiên.  
> *This version also explains every English word at its first appearance.*
>
> Bản này có ví dụ tính tay bằng số thật.  
> *This version includes manual calculations with real numbers.*
>
> Bạn có thể chưa biết vector — dãy số biểu diễn một điểm.  
> *You may not know vectors yet.*
>
> Bạn có thể chưa biết embedding — phép biến nội dung thành vector.  
> *You may not know embeddings yet.*
>
> Bạn có thể chưa biết cosine similarity — độ tương đồng cosin.  
> *You may not know cosine similarity yet.*
>
> Bạn có thể chưa biết ANN — tìm hàng xóm gần nhất gần đúng.  
> *You may not know ANN yet.*
>
> Bản này dành cho bạn.  
> *This version is for you.*
>
> Những phần đào sâu ngoài bài gốc có dấu 🧩 **[Ngoài bài gốc]**.  
> *The deeper additions use the 🧩 **[Beyond the original lecture]** mark.*
>
> Thông tin kỹ thuật đã được đối chiếu với tài liệu MongoDB Atlas.  
> *The technical information was checked against MongoDB Atlas documentation.*
>
> Thời điểm đối chiếu là giữa 2026.  
> *The verification date is mid-2026.*

---

# Phần 0 — 🗺️ Bản đồ bài học
*Part 0 — 🗺️ Lesson map*

**Một câu cho người chưa biết gì**  
*One sentence for complete beginners*

Bài này dạy bạn cách hỏi database — cơ sở dữ liệu bằng ý nghĩa.  
*This lesson teaches you to query a database by meaning.*

Cách hỏi này không phụ thuộc hoàn toàn vào từ khoá.  
*This approach does not depend entirely on keywords.*

Bạn đưa vào một câu mô tả.  
*You provide a descriptive sentence.*

Ví dụ là "áo ấm mùa đông".  
*An example is "áo ấm mùa đông".*

Hệ thống trả về những món hàng gần giống nhất về ý nghĩa.  
*The system returns the products with the closest meanings.*

Một món hàng có thể không chứa chữ "ấm".  
*A product may not contain the word "ấm".*

Một món hàng cũng có thể không chứa cụm "mùa đông".  
*A product may also omit the phrase "mùa đông".*

Các từ *cơ sở dữ liệu*, *vector* hoặc *ý nghĩa thành số* có thể còn lạ.  
*The terms database, vector, or meaning as numbers may feel unfamiliar.*

Điều đó hoàn toàn bình thường.  
*That is completely normal.*

**Phần 1 giải thích từng khái niệm thật chậm.**  
*Part 1 explains each concept very slowly.*

Bạn chưa cần kiến thức nền.  
*You need no prior knowledge.*

**Sau khi học xong, bạn sẽ làm được các việc sau.**  
*After this lesson, you can do the following tasks.*

Bạn có thể viết một hàm hoàn chỉnh bằng Node.js.  
*You can write a complete function in Node.js.*

Hàm có tên `searchSimilarProducts(queryText)`.  
*The function is named `searchSimilarProducts(queryText)`.*

Hàm nhận vào một câu.  
*The function receives a sentence.*

Hàm tìm các sản phẩm giống nhất.  
*The function finds the most similar products.*

Hàm in kết quả ra màn hình.  
*The function prints the results.*

Bạn có thể hiểu cosine similarity.  
*You can understand cosine similarity.*

Bạn có thể tự tính cosine similarity bằng tay.  
*You can calculate cosine similarity manually.*

Phép tính sử dụng các số thật.  
*The calculation uses real numbers.*

Bạn có thể nắm được hai cách làm vector search.  
*You can understand two vector search methods.*

Một cách chạy được trong lúc học.  
*One method works during learning.*

Cách đó thất bại trong production — môi trường vận hành thật.  
*That method fails in production.*

Bạn có thể dùng đúng toán tử `$vectorSearch` của MongoDB.  
*You can use MongoDB's `$vectorSearch` operator correctly.*

Bạn có thể giải thích điểm khác biệt với cách thủ công.  
*You can explain its difference from the manual method.*

Ở tầm staff, bạn có thể chấp nhận phương pháp exact chậm.  
*At staff level, you can accept a slow exact method.*

Ở tầm staff, bạn cũng nhận ra lúc cần cách nhanh gần đúng.  
*At staff level, you also recognize the need for fast approximation.*

Bạn có thể thiết kế đường đi của một query.  
*You can design a query path.*

Query đó có thể phục vụ hàng nghìn người dùng.  
*That query can serve thousands of users.*

**Mạch kiến thức đi từ dễ đến khó.**  
*The learning path moves from easy to difficult.*

🟢 **Basic — nền tảng:** Bạn học định nghĩa vector.  
*🟢 **Basic:** You learn the vector definition.*

Bạn học ý nghĩa của "hàng xóm gần nhất".  
*You learn the meaning of "nearest neighbor".*

Bạn học 7 bước của một lần search — tìm kiếm.  
*You learn the seven steps of one search.*

Bạn xem một ví dụ tính tay.  
*You study a manual calculation example.*

🟡 **Intermediate — vận dụng:** Bạn viết đủ code cho 7 bước.  
*🟡 **Intermediate:** You write the full code for all seven steps.*

Bạn học hai cách triển khai.  
*You learn two implementation methods.*

Cách đầu tiên tự tính cosine.  
*The first method calculates cosine manually.*

Cách thứ hai dùng `$vectorSearch`.  
*The second method uses `$vectorSearch`.*

Bạn học về ngưỡng lọc.  
*You learn about filtering thresholds.*

Bạn học các lỗi thường gặp.  
*You learn common mistakes.*

🔴 **Advanced — chuyên sâu:** Bạn tìm hiểu cơ chế bên dưới.  
*🔴 **Advanced:** You study the underlying mechanism.*

Bạn so sánh brute-force O(N) với ANN O(log N).  
*You compare brute-force O(N) with ANN O(log N).*

Bạn tìm hiểu thuật toán HNSW.  
*You study the HNSW algorithm.*

Bạn tìm hiểu độ phức tạp Big-O.  
*You study Big-O complexity.*

Bạn tìm hiểu các trường hợp biên.  
*You study edge cases.*

🟣 **Staff:** Bạn tìm hiểu đường đi của query ở 50 triệu sản phẩm.  
*🟣 **Staff:** You study the query path for 50 million products.*

Bạn tìm hiểu độ trễ.  
*You study latency.*

Bạn tìm hiểu cách chỉnh ngưỡng theo kinh doanh.  
*You study business-driven threshold tuning.*

Bạn tìm hiểu phương án dự phòng.  
*You study fallback plans.*

Bạn xem một câu hỏi system design — thiết kế hệ thống mẫu.  
*You study a sample system design question.*

🎯 **Cheatsheet — bảng ghi nhớ:** Phần này giúp bạn ôn nhanh trước phỏng vấn.  
*🎯 **Cheatsheet:** This section supports quick interview review.*

---

# Phần 1 — 🟢 BASIC — Nền tảng
*Part 1 — 🟢 BASIC — Foundations*

Đây là phần chậm nhất.  
*This is the slowest section.*

Đây cũng là phần dài nhất.  
*This is also the longest section.*

Mình không giả định bất kỳ kiến thức nền nào.  
*I assume no prior knowledge.*

## 1.1. Vấn đề thực tế trước
*1.1. The practical problem first*

Phần này giải thích lý do con người cần công nghệ này.  
*This section explains the need for this technology.*

Hãy tưởng tượng bạn là một nhà thiết kế thời trang.  
*Imagine yourself as a fashion designer.*

Trong đầu bạn có hình ảnh một chiếc áo.  
*You have an image of a shirt in your mind.*

Chiếc áo có kiểu dáng rộng.  
*The shirt has a loose shape.*

Chiếc áo có chất liệu mềm.  
*The shirt has a soft material.*

Chiếc áo tạo cảm giác ấm áp.  
*The shirt feels warm.*

Bạn không thể mô tả nó bằng một từ khoá chính xác.  
*You cannot describe it with one exact keyword.*

Bây giờ bạn vào một cửa hàng online.  
*Now you enter an online store.*

Bạn gõ nội dung vào ô tìm kiếm.  
*You type text into the search box.*

Ô tìm kiếm truyền thống dùng keyword search — tìm kiếm từ khoá.  
*The traditional search box uses keyword search.*

Từ *keyword* có nghĩa là "từ khoá".  
*The word keyword means "từ khoá".*

Từ *search* có nghĩa là "tìm kiếm".  
*The word search means "tìm kiếm".*

Keyword search so khớp các từ khoá.  
*Keyword search matches keywords.*

Bạn gõ "áo ấm".  
*You type "áo ấm".*

Hệ thống tìm các sản phẩm chứa đúng chữ "áo".  
*The system finds products with the exact word "áo".*

Hệ thống cũng tìm các sản phẩm chứa đúng chữ "ấm".  
*The system also finds products with the exact word "ấm".*

Các chữ có thể nằm trong tên sản phẩm.  
*The words may appear in the product name.*

Các chữ cũng có thể nằm trong mô tả.  
*The words may also appear in the description.*

Một chiếc hoodie có thể hoàn hảo cho bạn.  
*A hoodie may be perfect for you.*

Nhà bán hàng đặt tên nó là "Winter Fleece Pullover".  
*The seller names it "Winter Fleece Pullover".*

Tên đó không có chữ "áo".  
*That name lacks the word "áo".*

Tên đó cũng không có chữ "ấm".  
*That name also lacks the word "ấm".*

Keyword search bỏ sót sản phẩm đó hoàn toàn.  
*Keyword search misses that product completely.*

Keyword search chỉ biết so sánh chữ.  
*Keyword search only compares text.*

Keyword search không hiểu ý nghĩa.  
*Keyword search does not understand meaning.*

Đây là nỗi đau cốt lõi.  
*This is the core problem.*

Con người tìm kiếm theo ý nghĩa.  
*People search by meaning.*

Máy tính kiểu cũ chỉ so khớp chữ cái.  
*Traditional computers only match characters.*

Ta cần một cách hiểu mới cho máy.  
*We need a new understanding method for computers.*

Máy cần hiểu cụm "áo ấm mùa đông".  
*The computer must understand the phrase "áo ấm mùa đông".*

Máy cũng cần hiểu cụm "Winter Fleece Pullover".  
*The computer must also understand "Winter Fleece Pullover".*

Hai cụm này nói về cùng một thứ.  
*These two phrases describe the same thing.*

Hai cụm này không trùng chữ nào.  
*These two phrases share no words.*

**Vector search là giải pháp cho nỗi đau đó.**  
*Vector search is the solution to that problem.*

Vector search tìm theo ý nghĩa.  
*Vector search searches by meaning.*

Vector search không tìm theo mặt chữ.  
*Vector search does not search by surface text.*

## 1.2. Analogy — phép so sánh đời thường
*1.2. A complete everyday analogy*

Hãy hình dung một tấm bản đồ khổng lồ.  
*Imagine a gigantic map.*

Tấm bản đồ này không đánh dấu các thành phố.  
*This map does not mark cities.*

Tấm bản đồ này đánh dấu các ý nghĩa.  
*This map marks meanings.*

Các khái niệm gần nghĩa nằm gần nhau.  
*Semantically similar concepts stay close together.*

Điểm "áo ấm mùa đông" nằm trong một cụm.  
*The point "áo ấm mùa đông" belongs to one cluster.*

Điểm "hoodie" nằm gần điểm đó.  
*The point "hoodie" stays near that point.*

Điểm "áo len" cũng nằm gần điểm đó.  
*The point "áo len" also stays near that point.*

Ba điểm nằm sát nhau thành một cụm.  
*The three points form a close cluster.*

Điểm "giày thể thao" nằm ở một góc xa.  
*The point "giày thể thao" sits in a distant corner.*

Điểm "máy giặt" nằm ở đầu kia bản đồ.  
*The point "máy giặt" sits across the map.*

Bây giờ bạn đưa vào một câu mô tả.  
*Now you provide a descriptive sentence.*

Hệ thống đặt câu đó lên bản đồ.  
*The system places that sentence on the map.*

Câu đó giống một cây kim ghim.  
*The sentence resembles a map pin.*

Cây kim ghim nằm tại một toạ độ.  
*The pin occupies one coordinate.*

Hệ thống nhìn quanh cây kim.  
*The system looks around the pin.*

Hệ thống tìm những điểm gần cây kim nhất.  
*The system finds the closest points.*

Những điểm đó là các sản phẩm giống nhất.  
*Those points represent the most similar products.*

Các sản phẩm đó gần nhất với ý bạn muốn.  
*Those products best match your intended meaning.*

Phép so sánh này khớp với kỹ thuật.  
*This analogy matches the technical idea.*

"Toạ độ trên bản đồ ý nghĩa" chính là vector.  
*The coordinate on the meaning map is a vector.*

"Tìm những điểm gần cây kim nhất" chính là vector search.  
*Finding the closest points is vector search.*

Toàn bộ bài học có hai việc chính.  
*The entire lesson has two main tasks.*

Việc đầu tiên biến câu hỏi thành một điểm trên bản đồ.  
*The first task turns the query into a map point.*

Việc thứ hai tìm các điểm gần nhất.  
*The second task finds the nearest points.*

Tấm bản đồ đời thường chỉ có 2 chiều.  
*An everyday map has only two dimensions.*

Hai chiều là ngang với dọc.  
*The two dimensions are horizontal and vertical.*

Bản đồ ý nghĩa thật có hàng trăm chiều.  
*A real meaning map has hundreds of dimensions.*

Khái niệm này có thể nghe đáng sợ.  
*This concept may sound intimidating.*

Ý tưởng cốt lõi vẫn không đổi.  
*The core idea remains unchanged.*

Khoảng cách gần biểu thị mức độ giống nhau.  
*Close distance represents similarity.*

Mục 1.4 sẽ giải thích chuyện nhiều chiều.  
*Section 1.4 explains high-dimensional space.*

## 1.3. Định nghĩa từng thuật ngữ
*1.3. Definition of each term*

Bây giờ mình giải thích từng thuật ngữ.  
*Now I explain each term.*

Thứ tự giải thích giống thứ tự xuất hiện.  
*The explanation follows the order of appearance.*

> **Vector — dãy số biểu diễn một điểm**  
> *Vector — a number sequence representing a point*
>
> Nghĩa đen của vector là "đại lượng có hướng".  
> *The literal meaning of vector is "directed quantity".*
>
> Trong bài này, một vector chỉ là một dãy số.  
> *In this lesson, a vector is simply a number sequence.*
>
> Ví dụ là `[0.8, 0.1, 0.3]`.  
> *An example is `[0.8, 0.1, 0.3]`.*
>
> Vector này có 3 số.  
> *This vector has three numbers.*
>
> Trên bản đồ ý nghĩa, dãy số là toạ độ của một điểm.  
> *On the meaning map, the number sequence is a point coordinate.*
>
> Bạn có thể xem vector như địa chỉ bằng số.  
> *You can view a vector as a numeric address.*
>
> Địa chỉ đó đại diện cho một ý nghĩa.  
> *That address represents a meaning.*

> **Dimension — chiều**  
> *Dimension — one coordinate axis*
>
> Dimension là số lượng số trong một vector.  
> *Dimension is the number count inside a vector.*
>
> Vector `[0.8, 0.1, 0.3]` có 3 chiều.  
> *The vector `[0.8, 0.1, 0.3]` has three dimensions.*
>
> Bản đồ giấy có 2 chiều.  
> *A paper map has two dimensions.*
>
> Toạ độ trên bản đồ giấy có 2 số.  
> *A paper-map coordinate has two numbers.*
>
> Một số biểu thị chiều ngang.  
> *One number represents the horizontal dimension.*
>
> Một số biểu thị chiều dọc.  
> *One number represents the vertical dimension.*
>
> Model trong bài này tạo vector 512 chiều.  
> *The model in this lesson creates 512-dimensional vectors.*
>
> Mỗi ý nghĩa được mô tả bằng 512 con số.  
> *Each meaning uses 512 numbers.*
>
> Nhiều chiều chứa được nhiều sắc thái ý nghĩa hơn.  
> *More dimensions capture more semantic nuances.*

> **Embedding — phép nhúng nội dung vào vector**  
> *Embedding — the process of mapping content into a vector*
>
> Embedding biến một câu chữ thành một vector.  
> *Embedding turns a text sentence into a vector.*
>
> Embedding cũng có thể biến một ảnh thành vector.  
> *Embedding can also turn an image into a vector.*
>
> Từ embedding cũng chỉ vector kết quả.  
> *The word embedding also refers to the resulting vector.*
>
> Embedding nhúng ý nghĩa vào một dãy số.  
> *Embedding places meaning inside a number sequence.*
>
> Ví dụ là câu "áo thun cotton".  
> *An example is the sentence "áo thun cotton".*
>
> Câu này được embedding thành `[0.03, -0.08, 0.51, ...]`.  
> *This sentence becomes `[0.03, -0.08, 0.51, ...]` through embedding.*
>
> Vector kết quả gồm 512 số.  
> *The resulting vector contains 512 numbers.*
>
> Bạn có thể hình dung embedding như một nhãn toạ độ.  
> *You can imagine an embedding as a coordinate label.*
>
> Máy dán nhãn đó lên mỗi món hàng.  
> *The computer attaches that label to each product.*
>
> Nhãn xác định vị trí trên bản đồ ý nghĩa.  
> *The label defines a position on the meaning map.*

> **Embedding model — model tạo embedding**  
> *Embedding model — a model that creates embeddings*
>
> Embedding model là một mô hình máy học.  
> *An embedding model is a machine-learning model.*
>
> Mô hình máy học là một chương trình đã được huấn luyện.  
> *A machine-learning model is a trained program.*
>
> Embedding model biến câu chữ thành vector.  
> *An embedding model turns text into vectors.*
>
> Bài này dùng model tên USE.  
> *This lesson uses a model named USE.*

> **USE — Universal Sentence Encoder**  
> *USE — Universal Sentence Encoder*
>
> USE là viết tắt của Universal Sentence Encoder.  
> *USE stands for Universal Sentence Encoder.*
>
> Cụm này có nghĩa là "bộ mã hoá câu phổ quát".  
> *This phrase means universal sentence encoder.*
>
> USE là một embedding model có sẵn của Google.  
> *USE is a ready-made embedding model from Google.*
>
> Bạn đưa một câu vào USE.  
> *You provide one sentence to USE.*
>
> USE trả ra một vector 512 chiều.  
> *USE returns a 512-dimensional vector.*
>
> Từ *encoder* có nghĩa là "bộ mã hoá".  
> *The word encoder means "bộ mã hoá".*
>
> Encoder mã hoá ý nghĩa của câu thành số.  
> *The encoder converts sentence meaning into numbers.*

> **Nearest neighbor — hàng xóm gần nhất**  
> *Nearest neighbor — the closest neighboring point*
>
> Trước tiên, bạn có vector của câu hỏi.  
> *First, you have the query vector.*
>
> Sau đó, hệ thống tìm các điểm gần nhất trên bản đồ.  
> *Next, the system finds the closest map points.*
>
> Bài toán này gọi là tìm nearest neighbors.  
> *This problem is called nearest-neighbor search.*
>
> Hệ thống tìm các vector hàng xóm.  
> *The system finds neighboring vectors.*
>
> Các vector này nằm gần vector câu hỏi nhất.  
> *These vectors stay closest to the query vector.*
>
> Đây là tên chính thức của công việc này.  
> *This is the official name for this task.*

> **Vector search — tìm kiếm vector gần nhất**  
> *Vector search — finding the nearest vectors*
>
> Vector search tìm nearest neighbors của một query vector.  
> *Vector search finds the nearest neighbors of a query vector.*
>
> Trước tiên, hệ thống biến query thành vector.  
> *First, the system turns the query into a vector.*
>
> Sau đó, hệ thống tìm các vector gần nhất.  
> *Next, the system finds the nearest vectors.*
>
> Toàn bộ bài học xoay quanh quy trình này.  
> *The entire lesson centers on this process.*

> **Query — câu truy vấn**  
> *Query — the input request*
>
> Query là nội dung bạn hỏi.  
> *A query is your input request.*
>
> Trong bài này, query là một câu mô tả.  
> *In this lesson, a query is a descriptive sentence.*
>
> Ví dụ query là "áo ấm mùa đông".  
> *An example query is "áo ấm mùa đông".*
>
> Query vector là vector của câu hỏi.  
> *A query vector is the vector of the question.*
>
> Query vector xuất hiện sau bước embedding.  
> *The query vector appears after embedding.*

> **Collection — nhóm document cùng loại**  
> *Collection — a group of similar documents*
>
> Nghĩa đen của collection là "bộ sưu tập".  
> *The literal meaning of collection is "bộ sưu tập".*
>
> Trong MongoDB, collection chứa các document cùng loại.  
> *In MongoDB, a collection contains similar documents.*
>
> Document — bản ghi là một đơn vị dữ liệu.  
> *A document is one data record.*
>
> Collection tương đương một bảng trong database truyền thống.  
> *A collection resembles a table in a traditional database.*
>
> Ví dụ là collection `products`.  
> *An example is the `products` collection.*
>
> Collection này chứa mọi document sản phẩm.  
> *This collection contains every product document.*
>
> Mỗi document sản phẩm có một field — trường dữ liệu.  
> *Each product document has a field.*
>
> Field đó chứa vector embedding của sản phẩm.  
> *That field contains the product embedding vector.*

> Bạn có thể chưa quen MongoDB.  
> *You may be unfamiliar with MongoDB.*
>
> Bạn có thể chưa quen collection, document hoặc field.  
> *You may be unfamiliar with collections, documents, or fields.*
>
> Các khái niệm này thuộc bài trước trong khoá.  
> *These concepts belong to the previous course lesson.*
>
> Trong bài này, bạn chỉ cần nhớ một điều.  
> *In this lesson, you only need one idea.*
>
> Collection là một nhóm sản phẩm.  
> *A collection is a product group.*
>
> Mỗi sản phẩm có sẵn một vector embedding.  
> *Each product already has an embedding vector.*
>
> Vector đó được lưu trong collection.  
> *That vector is stored in the collection.*

## 1.4. Cách đo độ gần bằng cosine similarity
*1.4. Measuring closeness with cosine similarity*

Ta thường nói "tìm điểm gần nhất".  
*We often say "find the closest point".*

Máy tính cần một con số cụ thể.  
*The computer needs a specific number.*

Con số đó biểu thị hai điểm gần hay xa.  
*That number represents point closeness.*

Con số đó là cosine similarity.  
*That number is cosine similarity.*

> **Cosine similarity — độ tương đồng cosin**  
> *Cosine similarity — similarity based on vector direction*
>
> Tên gọi này nghe có vẻ học thuật.  
> *This name sounds academic.*
>
> Ý tưởng của nó rất đời thường.  
> *Its idea is very practical.*
>
> Cosine similarity đo hướng của hai vector.  
> *Cosine similarity measures the directions of two vectors.*
>
> Nó kiểm tra hai vector có cùng hướng hay không.  
> *It checks the directional alignment of two vectors.*
>
> Kết quả nằm trong khoảng từ `-1` đến `1`.  
> *The result ranges from `-1` to `1`.*

- Điểm gần **1** biểu thị hai vector gần như cùng hướng.  
  *A score near **1** represents almost identical directions.*

- Hai vector đó rất giống nhau về ý nghĩa.  
  *Those two vectors have very similar meanings.*

- Điểm gần **0** biểu thị hai vector vuông góc.  
  *A score near **0** represents perpendicular vectors.*

- Hai vector đó gần như không liên quan.  
  *Those two vectors are almost unrelated.*

- Điểm gần **-1** biểu thị hai vector ngược hướng.  
  *A score near **-1** represents opposite directions.*

- Hai vector đó có nghĩa trái ngược.  
  *Those two vectors have opposite meanings.*

Ta đo hướng thay cho khoảng cách thẳng.  
*We measure direction instead of straight-line distance.*

Trên bản đồ ý nghĩa, hướng đại diện cho chủ đề.  
*On the meaning map, direction represents topic.*

Hướng cũng đại diện cho ý nghĩa.  
*Direction also represents meaning.*

Độ dài vector thường phản ánh cường độ.  
*Vector length often reflects magnitude.*

Thông tin này thường ít quan trọng hơn.  
*This information is often less important.*

Hai câu có thể cùng nói về "áo ấm".  
*Two sentences may both discuss "áo ấm".*

Hai vector của chúng sẽ chỉ cùng hướng.  
*Their two vectors will point in the same direction.*

Một câu có thể dài hơn câu kia.  
*One sentence may be longer than the other.*

**Công thức nằm dưới đây.**  
*The formula appears below.*

Mỗi ký hiệu sẽ được giải thích ngay sau đó.  
*Each symbol receives an explanation afterward.*

```
cosine(A, B) = (A · B) / (‖A‖ × ‖B‖)
```

Bây giờ ta giải thích từng ký hiệu.  
*Now we explain each symbol.*

> **Dot product — tích vô hướng**  
> *Dot product — the sum of element-wise products*
>
> Dot product có ký hiệu `A · B`.  
> *The dot product uses the symbol `A · B`.*
>
> Ta đọc ký hiệu này là "A chấm B".  
> *We read this symbol as "A dot B".*
>
> Phép tính nhân từng cặp số cùng vị trí.  
> *The operation multiplies each aligned number pair.*
>
> Sau đó, phép tính cộng mọi kết quả.  
> *Next, the operation sums every result.*
>
> Quy trình chỉ có hai bước đó.  
> *The process has only those two steps.*
>
> Ví dụ dùng hai vector 3 chiều.  
> *The example uses two three-dimensional vectors.*
>
> Vector đầu tiên là `A = [1, 2, 3]`.  
> *The first vector is `A = [1, 2, 3]`.*
>
> Vector thứ hai là `B = [4, 5, 6]`.  
> *The second vector is `B = [4, 5, 6]`.*

```
A · B = (1×4) + (2×5) + (3×6) = 4 + 10 + 18 = 32
```

> **Norm — độ dài vector**  
> *Norm — vector length*
>
> Norm có ký hiệu `‖A‖`.  
> *The norm uses the symbol `‖A‖`.*
>
> Ta đọc ký hiệu này là "chuẩn của A".  
> *We read this symbol as "the norm of A".*
>
> Ta cũng có thể gọi nó là "độ dài của A".  
> *We can also call it "the length of A".*
>
> Norm biểu thị độ dài của vector.  
> *The norm represents vector length.*
>
> Trước tiên, ta bình phương từng số.  
> *First, we square every number.*
>
> Sau đó, ta cộng các bình phương.  
> *Next, we sum the squared values.*
>
> Cuối cùng, ta lấy căn bậc hai.  
> *Finally, we take the square root.*

```
‖A‖ = √(1² + 2² + 3²) = √(1 + 4 + 9) = √14 ≈ 3.742
```

Bây giờ ta ghép các phần lại.  
*Now we combine the parts.*

Cosine similarity lấy dot product của A với B.  
*Cosine similarity takes the dot product of A and B.*

Kết quả đó được chia cho tích hai độ dài.  
*That result is divided by the product of both lengths.*

Phép chia này là bước normalize — chuẩn hoá.  
*This division is the normalization step.*

Sau bước đó, thông tin về hướng được giữ lại.  
*After that step, directional information remains.*

> 🧩 **[Ngoài bài gốc] Một tin vui giúp bạn đỡ mệt**  
> *🧩 **[Beyond the original lecture] Good news for easier calculations***
>
> Model USE trả về vector đã normalized.  
> *The USE model returns normalized vectors.*
>
> Normalized có nghĩa là "đã chuẩn hoá".  
> *Normalized means "đã chuẩn hoá".*
>
> Độ dài của mọi vector xấp xỉ bằng 1.  
> *The length of every vector is approximately 1.*
>
> Ta có `‖A‖ ≈ 1`.  
> *We have `‖A‖ ≈ 1`.*
>
> Ta cũng có `‖B‖ ≈ 1`.  
> *We also have `‖B‖ ≈ 1`.*
>
> Mẫu số `‖A‖ × ‖B‖` xấp xỉ bằng 1.  
> *The denominator `‖A‖ × ‖B‖` is approximately 1.*
>
> Kết quả là cosine xấp xỉ dot product.  
> *Cosine approximates the dot product.*
>
> Với USE, bạn thường chỉ cần tính dot product.  
> *With USE, you usually only need the dot product.*
>
> Bạn không cần thực hiện phép chia.  
> *You do not need the division.*
>
> Phần code sẽ tận dụng đặc điểm này.  
> *The code section uses this property.*
>
> Quy tắc này chỉ đúng với model có normalize.  
> *This rule only works with a normalized model.*
>
> Trong trường hợp không chắc, bạn phải dùng công thức đầy đủ.  
> *In uncertain cases, you must use the complete formula.*

## 1.5. Ví dụ chạy tay bằng số thật
*1.5. A manual example with real numbers*

Mình dùng vector 3 chiều cho ví dụ.  
*I use three-dimensional vectors for this example.*

Loại vector này dễ tính bằng tay.  
*This vector size supports easy manual calculation.*

Vector thực tế có 512 chiều.  
*The real vectors have 512 dimensions.*

Nguyên lý vẫn giống hệt.  
*The principle remains identical.*

Ta giả sử đã có các embedding sau.  
*We assume the following embeddings.*

- Query "áo ấm mùa đông" có `Q = [0.9, 0.1, 0.2]`.  
  *The query "áo ấm mùa đông" has `Q = [0.9, 0.1, 0.2]`.*

- Sản phẩm Hoodie có `H = [0.8, 0.2, 0.1]`.  
  *The Hoodie product has `H = [0.8, 0.2, 0.1]`.*

- Sản phẩm T-shirt có `T = [0.2, 0.9, 0.1]`.  
  *The T-shirt product has `T = [0.2, 0.9, 0.1]`.*

- Sản phẩm Giày có `G = [0.1, 0.1, 0.9]`.  
  *The Giày product has `G = [0.1, 0.1, 0.9]`.*

Cả 4 vector được giả định đã normalized.  
*All four vectors are assumed to be normalized.*

Độ dài của chúng xấp xỉ bằng 1.  
*Their lengths are approximately 1.*

Ta chỉ cần tính dot product để so sánh.  
*We only need the dot product for comparison.*

**So sánh Q với Hoodie**  
*Comparing Q with Hoodie*

```
Q · H = (0.9×0.8) + (0.1×0.2) + (0.2×0.1)
      = 0.72     + 0.02     + 0.02
      = 0.76   → rất cao → rất giống ✅
```

Điểm 0.76 rất cao.  
*The score 0.76 is very high.*

Hai nội dung rất giống nhau.  
*The two items are very similar.*

**So sánh Q với T-shirt**  
*Comparing Q with T-shirt*

```
Q · T = (0.9×0.2) + (0.1×0.9) + (0.2×0.1)
      = 0.18     + 0.09     + 0.02
      = 0.29   → thấp → không giống mấy ❌
```

Điểm 0.29 khá thấp.  
*The score 0.29 is fairly low.*

Hai nội dung không giống nhau nhiều.  
*The two items are not very similar.*

**So sánh Q với Giày**  
*Comparing Q with Giày*

```
Q · G = (0.9×0.1) + (0.1×0.1) + (0.2×0.9)
      = 0.09     + 0.01     + 0.18
      = 0.28   → thấp → không liên quan ❌
```

Điểm 0.28 khá thấp.  
*The score 0.28 is fairly low.*

Hai nội dung gần như không liên quan.  
*The two items are almost unrelated.*

Thứ hạng được sắp theo điểm giảm dần.  
*The ranking uses descending scores.*

Hoodie đứng đầu với 0.76.  
*Hoodie ranks first with 0.76.*

T-shirt đứng sau với 0.29.  
*T-shirt follows with 0.29.*

Giày đứng cuối với 0.28.  
*Giày ranks last with 0.28.*

Máy trả Hoodie lên đầu.  
*The computer returns Hoodie first.*

Kết quả này phù hợp trực giác.  
*This result matches intuition.*

Bạn đang tìm "áo ấm".  
*You are searching for "áo ấm".*

Hoodie phải đứng đầu.  
*Hoodie should rank first.*

Bạn vừa tự thực hiện một lần vector search.  
*You just performed a vector search manually.*

Phần còn lại thực hiện công việc này bằng code.  
*The remaining sections perform this work with code.*

Phần còn lại cũng làm quy trình nhanh hơn.  
*The remaining sections also make the process faster.*

Hệ thống cuối cùng phải chịu được hàng triệu sản phẩm.  
*The final system must handle millions of products.*

## 1.6. Bảy bước của một query
*1.6. The seven steps of a query*

Bài giảng chia một lần search thành 7 bước.  
*The lecture divides one search into seven steps.*

Danh sách dưới đây giải thích ngắn từng bước.  
*The list below briefly explains each step.*

Danh sách giúp bạn thấy bức tranh tổng thể.  
*The list shows the overall picture.*

Bạn sẽ xem code sau đó.  
*You will study the code afterward.*

```
1. Define function          → khai báo hàm searchSimilarProducts(queryText)
   Define function          → declare the searchSimilarProducts(queryText) function
2. Connect to MongoDB       → mở kết nối tới database
   Connect to MongoDB       → open a connection to the database
3. Access db & collection   → trỏ vào đúng collection "products"
   Access db & collection   → access the correct "products" collection
4. Generate query embedding → dùng USE biến câu hỏi thành query vector
   Generate query embedding → use USE to turn the query into a query vector
5. Calculate similarity     → so query vector với vector các sản phẩm
   Calculate similarity     → compare the query vector with product vectors
6. Log similar products     → in ra kết quả (đã sắp theo độ giống)
   Log similar products     → print the results ordered by similarity
7. Close connection         → đóng kết nối cho gọn gàng
   Close connection         → close the connection cleanly
```

**Bước 5 là trái tim của quy trình.**  
*Step 5 is the heart of the process.*

Bước này có hai cách làm rất khác nhau.  
*This step has two very different methods.*

Phần 2 sẽ phân tích hai cách đó.  
*Part 2 analyzes both methods.*

Phần 3 sẽ tiếp tục phân tích sâu hơn.  
*Part 3 continues the deeper analysis.*

## 1.7. Code "hello world" cho hàm query Node.js
*1.7. "Hello world" code for a Node.js query function*

Đây là phiên bản đơn giản nhất.  
*This is the simplest version.*

Phiên bản này dùng ngay `$vectorSearch`.  
*This version uses `$vectorSearch` immediately.*

Cách này giúp code gọn hơn.  
*This method keeps the code concise.*

Mỗi dòng quan trọng có comment — chú thích bằng lời thường.  
*Every important line has a plain-language comment.*

```javascript
// Nạp "driver" của MongoDB cho Node.js.
// Load the MongoDB driver for Node.js.
// "driver" nghĩa đen là "trình điều khiển" — là thư viện giúp code Node.js
// The word "driver" literally means a control layer.
// nói chuyện được với database MongoDB.
// This library lets Node.js code communicate with MongoDB.
const { MongoClient } = require("mongodb");

// (1) DEFINE — khai báo hàm. "async" nghĩa là hàm này có các bước phải CHỜ
// (1) DEFINE — declare the function. "async" means this function has waiting steps.
// (đợi network, đợi model...); "await" bên trong sẽ tạm dừng chờ kết quả.
// "await" pauses the function until a result becomes available.
async function searchSimilarProducts(queryText) {

  // (2) CONNECT — tạo một client (đối tượng đại diện cho kết nối) rồi mở kết nối.
  // (2) CONNECT — create a client object for the connection and open it.
  // process.env.MONGO_URI là chuỗi kết nối, lấy từ biến môi trường cho an toàn.
  // process.env.MONGO_URI is the connection string from a secure environment variable.
  const client = new MongoClient(process.env.MONGO_URI);
  await client.connect();  // await = chờ mở kết nối xong mới đi tiếp
  // await = wait for the connection before continuing

  // (3) ACCESS — trỏ tới database "product_vector", rồi collection "products".
  // (3) ACCESS — access the "product_vector" database and the "products" collection.
  const col = client.db("product_vector").collection("products");

  // (4) EMBED — biến câu hỏi thành query vector (hàm embedQuery viết ở Phần 2).
  // (4) EMBED — turn the query into a query vector with the Part 2 embedQuery function.
  const queryVec = await embedQuery(queryText);

  // (5) SEARCH — chạy "aggregation pipeline": một chuỗi bước xử lý dữ liệu.
  // (5) SEARCH — run an aggregation pipeline with a sequence of data-processing stages.
  // $vectorSearch là bước tìm nearest neighbors bằng index (giải thích Phần 2-3).
  // $vectorSearch finds nearest neighbors through an index explained in Parts 2 and 3.
  const results = await col.aggregate([
    { $vectorSearch: {
        index: "vector_index",   // tên của vector index đã tạo sẵn
        // the name of the existing vector index
        path: "embedding",       // field trong document chứa vector sản phẩm
        // the document field containing the product vector
        queryVector: queryVec,   // vector của câu hỏi
        // the query vector
        numCandidates: 50,       // số ứng viên duyệt qua (giải thích Phần 3)
        // the candidate count explained in Part 3
        limit: 5                 // chỉ lấy 5 kết quả giống nhất
        // return only the five most similar results
    }},
    // $project = chọn field muốn giữ lại trong kết quả.
    // $project selects the fields retained in the result.
    // $meta:"vectorSearchScore" lấy ra điểm giống của mỗi kết quả.
    // $meta:"vectorSearchScore" retrieves each result's similarity score.
    { $project: { name: 1, _id: 0, score: { $meta: "vectorSearchScore" } } }
  ]).toArray();  // .toArray() = thực sự CHẠY pipeline và gom kết quả thành mảng
  // .toArray() executes the pipeline and collects the results into an array

  // (6) LOG — in kết quả ra màn hình.
  // (6) LOG — print the results to the screen.
  console.log(results);

  // (7) CLOSE — đóng kết nối.
  // (7) CLOSE — close the connection.
  await client.close();
}
```

Một số dòng trong bước 5 có thể còn khó hiểu.  
*Some lines in Step 5 may remain unclear.*

Các ví dụ là `aggregate`, `$vectorSearch` hoặc `numCandidates`.  
*Examples include `aggregate`, `$vectorSearch`, or `numCandidates`.*

Bạn không cần lo lắng.  
*You do not need to worry.*

Phần 2 giải thích chi tiết các khái niệm đó.  
*Part 2 explains those concepts in detail.*

Ở đây, bạn chỉ cần thấy hình dạng của hàm.  
*Here, you only need to see the function's shape.*

Đây là một hàm query hoàn chỉnh.  
*This is a complete query function.*

## 1.8. ✅ Tự kiểm tra kiến thức Basic
*1.8. ✅ Basic self-check*

Hãy tự trả lời các câu hỏi sau.  
*Answer the following questions yourself.*

Mỗi câu có một gợi ý ở cuối.  
*Each question has a hint at the end.*

1. Về bản chất, "perform vector search" làm gì với query?  
   *At its core, what does "perform vector search" do with a query?*

   Gợi ý: Hệ thống biến query thành một đối tượng.  
   *Hint: The system turns the query into one object.*

   Sau đó, hệ thống tìm các đối tượng gần nhất.  
   *Next, the system finds the nearest objects.*

2. Cosine similarity 0.9 với 0.1 biểu thị hai mức độ khác nhau.  
   *Cosine similarity values 0.9 and 0.1 represent different levels.*

   Điểm nào biểu thị mức độ giống cao hơn?  
   *Which score represents greater similarity?*

   Lý do nằm ở hướng của hai vector.  
   *The reason lies in the directions of the two vectors.*

   Gợi ý: Điểm gần 1 biểu thị hướng gần nhau hơn.  
   *Hint: A score near 1 represents closer directions.*

3. Với USE, ta thường chỉ cần tính dot product.  
   *With USE, we usually only need the dot product.*

   Tại sao ta có thể bỏ qua phép chia độ dài?  
   *Why can we omit the length division?*

   Gợi ý: USE trả về vector đã normalized.  
   *Hint: USE returns normalized vectors.*

   Do đó, `‖v‖ ≈ 1`.  
   *Therefore, `‖v‖ ≈ 1`.*

---

# Phần 2 — 🟡 INTERMEDIATE (Vận dụng) — Đủ 7 bước và hai cách làm
*Part 2 — 🟡 INTERMEDIATE (Application) — All seven steps and two methods*

Từ đây, bài học giả định bạn đã nắm chắc Phần 1.  
*From here, the lesson assumes solid knowledge of Part 1.*

Bạn đã biết vector.  
*You already know vectors.*

Bạn đã biết embedding.  
*You already know embeddings.*

Bạn đã biết cosine similarity gần bằng dot product.  
*You already know that cosine similarity is close to the dot product.*

Bạn cũng hiểu ý tưởng tìm nearest neighbor.  
*You also understand the nearest-neighbor idea.*

## 2.1. Bước 4 chi tiết — Generate query embedding bằng USE
*2.1. Step 4 in detail — Generate a query embedding with USE*

Bạn phải ghi nhớ một nguyên tắc sống còn.  
*You must remember one critical principle.*

Query phải dùng đúng embedding model của dữ liệu đã lưu.  
*The query must use the same embedding model as the stored data.*

Giả sử sản phẩm dùng USE để tạo embedding.  
*Suppose the products use USE for their embeddings.*

Bạn lại dùng một model khác cho câu hỏi.  
*You use a different model for the query.*

Khi đó, hai vector nằm trên hai bản đồ khác nhau.  
*The two vectors then belong to different maps.*

Việc so sánh hai vector đó không có ý nghĩa.  
*Comparing those vectors has no meaning.*

Tình huống này giống việc so hai hệ tọa độ khác nhau.  
*This situation resembles comparing two different coordinate systems.*

Một tọa độ thuộc bản đồ Hà Nội.  
*One coordinate belongs to a Hanoi map.*

Tọa độ còn lại thuộc bản đồ sao Hỏa.  
*The other coordinate belongs to a Mars map.*

```javascript
// Nạp mô hình USE và backend chạy nó.
// Load the USE model and its runtime backend.
const use = require("@tensorflow-models/universal-sentence-encoder");
require("@tensorflow/tfjs-node");
// "@tensorflow/tfjs-node" là TensorFlow.js chạy trên Node.js — TensorFlow là
// "@tensorflow/tfjs-node" is TensorFlow.js for Node.js. TensorFlow is
// thư viện máy học của Google; "tfjs" là bản JavaScript của nó; "-node" là bản
// Google's machine-learning library. "tfjs" is its JavaScript version. "-node" is the version
// chạy phía server (nhanh hơn bản chạy trong trình duyệt).
// that runs on the server and is faster than the browser version.

let _model = null;  // biến giữ mô hình sau khi tải, để KHÔNG tải lại mỗi lần
// a variable that keeps the loaded model and prevents repeated loading

// Hàm lấy model: nếu chưa tải thì tải, tải rồi thì trả lại ngay.
// Model getter: load the model once and return the cached model afterward.
async function getModel() {
  if (!_model) _model = await use.load();  // use.load() tải mô hình (chậm, ~vài giây)
  // use.load() loads the model and takes about several seconds
  return _model;
}

// Hàm biến 1 câu text thành 1 vector 512 số.
// Turn one text sentence into one vector with 512 numbers.
async function embedQuery(text) {
  const model = await getModel();       // lấy model (đã cache)
  // get the cached model
  const t = await model.embed([text]);  // trả về một "tensor" kích thước [1, 512]
  // return a tensor with shape [1, 512]
  // "tensor" = một khối số nhiều chiều (ở đây là ma trận 1 hàng × 512 cột).
  // A tensor is a multidimensional block of numbers. Here it is a 1 × 512 matrix.
  const vec = t.arraySync()[0];         // đổi tensor -> mảng JS thường; [0] lấy hàng đầu
  // convert the tensor to a normal JS array and take the first row
  t.dispose();                          // 🧩 GIẢI PHÓNG bộ nhớ tensor (xem chú ý bên dưới)
  // 🧩 release tensor memory as explained below
  return vec;                           // -> mảng 512 số
  // return an array of 512 numbers
}
```

> 🧩 **[Ngoài bài gốc — lý do cần `dispose()`]**  
> *🧩 **[Beyond the original lesson — the reason for `dispose()`]***
>
> TensorFlow.js giữ tensor trong một vùng nhớ đặc biệt.  
> *TensorFlow.js keeps tensors in a special memory area.*
>
> Vùng nhớ này thường nằm trên GPU hoặc WebGL.  
> *This memory area often resides on the GPU or WebGL.*
>
> Nó cũng có thể nằm trong vùng nhớ riêng của thư viện.  
> *It can also reside in the library's private memory.*
>
> Trình dọn rác JavaScript không quản lý vùng nhớ này.  
> *The JavaScript garbage collector does not manage this memory.*
>
> Tensor không được `dispose()` sẽ tích tụ dần.  
> *Tensors without `dispose()` gradually accumulate.*
>
> Hiện tượng này tạo ra memory leak — rò rỉ bộ nhớ.  
> *This behavior creates a memory leak.*
>
> Server sẽ chậm dần.  
> *The server gradually becomes slower.*
>
> Sau đó, server có thể bị sập.  
> *The server can eventually crash.*
>
> Một query path production có thể chạy hàng nghìn lần mỗi giây.  
> *A production query path can run thousands of times per second.*
>
> Việc quên `dispose()` có thể âm thầm phá hủy production.  
> *Forgetting `dispose()` can silently destroy production.*

> 🧩 **[Ngoài bài gốc — lý do cache model bằng `_model`]**  
> *🧩 **[Beyond the original lesson — the reason for caching the model in `_model`]***
>
> `use.load()` mất khoảng vài giây.  
> *`use.load()` takes several seconds.*
>
> Hàm này cũng tiêu tốn RAM.  
> *This function also consumes RAM.*
>
> Bạn không nên gọi hàm này cho mỗi search.  
> *You should not call this function for every search.*
>
> Cách đó làm mỗi query chờ thêm vài giây.  
> *That approach makes every query wait several more seconds.*
>
> RAM cũng sẽ tăng liên tục.  
> *RAM usage will also keep growing.*
>
> Ta chỉ tải model một lần.  
> *We load the model only once.*
>
> Ta giữ model trong biến `_model`.  
> *We keep the model in the `_model` variable.*
>
> Sau đó, ta tái sử dụng model.  
> *We then reuse the model.*
>
> Kỹ thuật này gọi là giữ model ấm.  
> *This technique is called keeping the model warm.*

## 2.2. CÁCH A — Tự tính cosine similarity bên trong aggregation pipeline
*2.2. METHOD A — Calculate cosine similarity inside the aggregation pipeline*

Trước tiên, bạn cần hiểu aggregation pipeline.  
*First, you need to understand the aggregation pipeline.*

Aggregation mang nghĩa tổng hợp hoặc gộp.  
*Aggregation means combining or summarizing.*

Pipeline mang nghĩa đường ống.  
*Pipeline means a processing pipe.*

Aggregation pipeline là công cụ xử lý dữ liệu mạnh của MongoDB.  
*The aggregation pipeline is a powerful MongoDB data-processing tool.*

Bạn xếp một chuỗi stage theo thứ tự.  
*You arrange a sequence of stages in order.*

Stage — chặng xử lý — là một bước trong pipeline.  
*A stage is one processing step in the pipeline.*

Dữ liệu đi qua từng stage.  
*Data flows through each stage.*

Mỗi stage biến đổi dữ liệu.  
*Each stage transforms the data.*

Sau đó, stage chuyển dữ liệu sang bước kế tiếp.  
*The stage then passes the data to the next step.*

Một stage có thể lọc document.  
*One stage can filter documents.*

Một stage khác có thể tạo thêm field.  
*Another stage can create a field.*

Stage tiếp theo có thể sắp xếp kết quả.  
*The next stage can sort the results.*

Ý tưởng này giống ký tự pipe `|` trong Unix hoặc Linux.  
*This idea resembles the `|` pipe character in Unix or Linux.*

CÁCH A tự tính cosine similarity cho từng sản phẩm.  
*METHOD A calculates cosine similarity for every product.*

Sau đó, pipeline lọc kết quả.  
*The pipeline then filters the results.*

Cuối cùng, pipeline sắp xếp kết quả.  
*Finally, the pipeline sorts the results.*

USE đã normalized các vector.  
*USE has normalized the vectors.*

Ta chỉ cần tính dot product.  
*We only need the dot product.*

```javascript
async function searchManual(queryText) {
  const client = new MongoClient(process.env.MONGO_URI);
  await client.connect();
  const col = client.db("product_vector").collection("products");
  const q = await embedQuery(queryText);  // q = mảng 512 số của câu hỏi
  // q is the query array with 512 numbers

  const results = await col.aggregate([

    // STAGE 1: $addFields = thêm một field mới tên "score" vào mỗi document.
    // STAGE 1: $addFields adds a new field named "score" to every document.
    // "score" chính là dot product giữa embedding của sản phẩm và q.
    // "score" is the dot product between the product embedding and q.
    { $addFields: {
        score: {
          // $reduce = "gộp dần" một mảng thành một giá trị duy nhất,
          // $reduce gradually combines an array into one value.
          // giống vòng lặp cộng dồn. Ở đây: cộng dồn a_i * b_i.
          // It resembles an accumulation loop. Here it accumulates a_i * b_i.
          $reduce: {
            // input = dãy chỉ số 0,1,2,...,511 (để đi qua từng chiều)
            // input is the index sequence 0,1,2,...,511 for traversing every dimension
            input: { $range: [0, { $size: "$embedding" }] },
            initialValue: 0,           // bắt đầu tổng từ 0
            // start the total at zero
            // in = việc làm ở mỗi bước: value = value + (embedding[i] * q[i])
            // in defines each step: value = value + (embedding[i] * q[i])
            in: { $add: [ "$$value",
              { $multiply: [
                { $arrayElemAt: ["$embedding", "$$this"] },  // embedding[i]
                // embedding[i]
                { $arrayElemAt: [q, "$$this"] }              // q[i]
                // q[i]
              ] }
            ] }
          }
        }
    }},

    // STAGE 2: $match = giữ lại document có score vượt ngưỡng 0.7 (đủ giống).
    // STAGE 2: $match keeps documents with a score above the 0.7 threshold.
    { $match: { score: { $gt: 0.7 } } },

    // STAGE 3: $sort = sắp xếp giảm dần theo score (giống nhất lên đầu).
    // STAGE 3: $sort orders documents by descending score.
    { $sort: { score: -1 } },

    // STAGE 4: $project = chỉ giữ lại name và score trong kết quả, bỏ _id.
    // STAGE 4: $project keeps only name and score and removes _id.
    { $project: { name: 1, score: 1, _id: 0 } }

  ]).toArray();  // chạy pipeline, gom kết quả
  // run the pipeline and collect the results

  console.log(results);
  await client.close();
}
```

Pipeline trên dùng một số ký hiệu đặc biệt.  
*The pipeline above uses several special symbols.*

`$$value` là tổng đang được cộng dồn.  
*`$$value` is the running total.*

`$$this` là phần tử hiện tại.  
*`$$this` is the current element.*

Trong ví dụ này, `$$this` là chỉ số `i`.  
*In this example, `$$this` is the index `i`.*

`$arrayElemAt` lấy một phần tử theo vị trí.  
*`$arrayElemAt` retrieves an element by position.*

`$size` trả về độ dài của mảng.  
*`$size` returns the array length.*

Dấu `$` trước tên field biểu thị giá trị field.  
*The `$` prefix before a field name refers to its value.*

Ví dụ là `$embedding`.  
*An example is `$embedding`.*

CÁCH A không cần vector index.  
*METHOD A does not require a vector index.*

Nó chạy trực tiếp trên collection thường.  
*It runs directly on a normal collection.*

CÁCH A cho kết quả exact 100%.  
*METHOD A produces 100% exact results.*

Exact — chính xác tuyệt đối — nghĩa là không bỏ sót document.  
*Exact means that no document is missed.*

Lý do là pipeline tính điểm cho mọi document.  
*The reason is that the pipeline scores every document.*

Đặc điểm này cũng tạo ra nhược điểm lớn.  
*This property also creates a major disadvantage.*

Pipeline phải quét toàn bộ collection.  
*The pipeline must scan the entire collection.*

Thời gian chạy tăng theo số document.  
*Runtime grows with the document count.*

Cách này chỉ phù hợp với dataset nhỏ hoặc học tập.  
*This method suits only small datasets or learning.*

Một triệu document có thể tạo ra thảm họa hiệu năng.  
*One million documents can create a performance disaster.*

Phần 3 sẽ giải thích vấn đề bằng Big-O.  
*Part 3 explains this problem with Big-O.*

## 2.3. CÁCH B — Toán tử `$vectorSearch`
*2.3. METHOD B — The `$vectorSearch` operator*

MongoDB cung cấp sẵn CÁCH B.  
*MongoDB provides METHOD B directly.*

Cách này được thiết kế cho quy mô lớn.  
*This method is designed for large scale.*

```javascript
const results = await col.aggregate([

  // $vectorSearch PHẢI là stage ĐẦU TIÊN của pipeline.
  // $vectorSearch MUST be the FIRST stage in the pipeline.
  { $vectorSearch: {
      index: "vector_index",   // tên vector index đã tạo (bắt buộc phải có index)
      // the name of the existing vector index
      path: "embedding",       // field chứa vector trong mỗi document
      // the field containing the vector in each document
      queryVector: q,          // vector của câu hỏi
      // the query vector
      numCandidates: 50,       // số "ứng viên" mà thuật toán duyệt qua (mục 3.2)
      // the number of candidates explored by the algorithm
      limit: 5                 // trả về 5 kết quả giống nhất
      // return the five most similar results
  }},

  // Lấy điểm giống ra qua $meta, đặt vào field "score".
  // Retrieve the similarity score through $meta and store it in "score".
  { $project: { name: 1, _id: 0, score: { $meta: "vectorSearchScore" } } }

]).toArray();
```

CÁCH B khác CÁCH A ở một điểm lớn.  
*METHOD B differs from METHOD A in one major way.*

`$vectorSearch` không tính điểm cho mọi document.  
*`$vectorSearch` does not score every document.*

Nó dựa vào một index đặc biệt.  
*It relies on a special index.*

Index này dùng loại HNSW.  
*This index uses HNSW.*

Phần 3 sẽ giải thích HNSW.  
*Part 3 explains HNSW.*

Thuật toán chỉ ghé một số document gần query.  
*The algorithm visits only some documents near the query.*

Nhờ đó, tốc độ tăng lên rất nhiều.  
*This approach greatly improves speed.*

Đổi lại, kết quả không exact 100%.  
*In return, the result is not 100% exact.*

Kết quả thuộc loại approximate — gần đúng.  
*The result is approximate.*

Mục 2.4 sẽ giải thích khái niệm này.  
*Section 2.4 explains this concept.*

`$meta` lấy metadata do stage tạo ra.  
*`$meta` retrieves metadata produced by the stage.*

Trong ví dụ này, metadata là điểm similarity.  
*In this example, the metadata is the similarity score.*

`$meta: "vectorSearchScore"` lấy điểm của từng kết quả.  
*`$meta: "vectorSearchScore"` retrieves each result's score.*

Bạn không cần tự tính score.  
*You do not need to calculate the score yourself.*

MongoDB đã tính score sẵn.  
*MongoDB has already calculated the score.*

## 2.4. So sánh hai cách
*2.4. Comparison of the two methods*

Bạn cần hiểu hai thuật ngữ trước bảng.  
*You need to understand two terms before the table.*

Exact nghĩa là chính xác tuyệt đối.  
*Exact means completely accurate.*

Cách exact trả về đúng nearest neighbors thật sự.  
*An exact method returns the true nearest neighbors.*

Cách này không bỏ sót kết quả đúng.  
*This method does not miss correct results.*

Approximate nghĩa là gần đúng.  
*Approximate means nearly correct.*

ANN là viết tắt của Approximate Nearest Neighbor.  
*ANN stands for Approximate Nearest Neighbor.*

ANN chấp nhận một sai số nhỏ.  
*ANN accepts a small error.*

Đổi lại, ANN đạt tốc độ cao.  
*In return, ANN achieves high speed.*

Cách quét toàn bộ dữ liệu gọi là brute-force.  
*The full-scan method is called brute-force.*

Nó cũng được gọi là KNN hoặc exact KNN.  
*It is also called KNN or exact KNN.*

| Tiêu chí / Criterion | CÁCH A: cosine thủ công / METHOD A: manual cosine | CÁCH B: `$vectorSearch` / METHOD B: `$vectorSearch` |
|---|---|---|
| Cần vector index? / Requires a vector index? | Không / No | Có, dùng index HNSW / Yes, with an HNSW index |
| Độ chính xác / Accuracy | Exact 100% / 100% exact | Approximate, recall cao khoảng 95–99% / Approximate, with roughly 95–99% recall |
| Độ phức tạp / Complexity | O(N), quét mọi document / O(N), scans every document | Khoảng O(log N), chỉ ghé một số ứng viên / About O(log N), visits only some candidates |
| Quy mô phù hợp / Suitable scale | Dataset nhỏ, khoảng vài nghìn / Small datasets, around several thousand | Hàng triệu đến hàng tỷ vector / Millions to billions of vectors |
| Lọc ngưỡng / Threshold filtering | `$match score > 0.7` / `$match score > 0.7` | `$match` trên score sau `$meta` / `$match` on the score after `$meta` |
| Trường hợp dùng / Use case | Học tập, N nhỏ hoặc cần exact / Learning, small N, or exact requirements | Production mặc định / Default production choice |

Phần 3 sẽ giải thích O(N), O(log N) và recall.  
*Part 3 explains O(N), O(log N), and recall.*

Tạm thời, O(N) biểu thị tốc độ giảm theo dữ liệu.  
*For now, O(N) represents performance that degrades with data size.*

O(log N) tăng rất chậm theo dữ liệu.  
*O(log N) grows very slowly with data size.*

## 2.5. Ngưỡng similarity 0.7 nghĩa là gì?
*2.5. What does a similarity threshold of 0.7 mean?*

Threshold — ngưỡng — là một chốt chất lượng.  
*A threshold is a quality gate.*

Bạn tự chọn giá trị này.  
*You choose this value yourself.*

Giá trị 0.7 không phải hằng số thần thánh.  
*The value 0.7 is not a magical constant.*

Nó chỉ giữ sản phẩm có điểm từ 0.7.  
*It keeps only products with scores from 0.7.*

Điểm được đo trên thang cosine similarity.  
*The score is measured on the cosine-similarity scale.*

Sản phẩm dưới ngưỡng sẽ bị loại.  
*Products below the threshold are removed.*

Hệ thống xem chúng là chưa đủ giống.  
*The system treats them as insufficiently similar.*

CÁCH A dùng `$match` để lọc score.  
*METHOD A uses `$match` to filter the score.*

Bạn đã thấy cú pháp `$gt: 0.7`.  
*You have already seen the `$gt: 0.7` syntax.*

CÁCH B cũng dùng `$match`.  
*METHOD B also uses `$match`.*

Stage này phải nằm sau `$project`.  
*This stage must appear after `$project`.*

Lúc đó, field `score` đã tồn tại.  
*At that point, the `score` field already exists.*

```javascript
// ... sau $vectorSearch và $project có "score" ...
// ... after $vectorSearch and $project create "score" ...
{ $match: { score: { $gte: 0.7 } } }   // chỉ giữ kết quả >= 0.7
// keep only results with a score >= 0.7
```

Việc chọn ngưỡng là một nghệ thuật.  
*Threshold selection is an art.*

Ngưỡng quá cao có thể trả về rỗng.  
*An overly high threshold can return no results.*

Ngưỡng quá thấp có thể trả về rác.  
*An overly low threshold can return irrelevant results.*

Phần 4 sẽ bàn kỹ việc chọn ngưỡng.  
*Part 4 discusses threshold selection in detail.*

## 2.6. ⚠️ Ba lỗi thường gặp
*2.6. ⚠️ Three common mistakes*

1. **Dùng CÁCH A ở production.**  
   *Use METHOD A in production.*

   Collection lúc development chỉ có vài chục document.  
   *The development collection has only a few dozen documents.*

   Hệ thống chạy rất mượt.  
   *The system runs smoothly.*

   Production có thể chứa hàng triệu document.  
   *Production can contain millions of documents.*

   Mỗi query sẽ quét toàn bộ collection.  
   *Every query will scan the entire collection.*

   Hệ thống sẽ chậm nghiêm trọng.  
   *The system will become extremely slow.*

   Sau đó, hệ thống có thể bị treo.  
   *The system can then freeze.*

   Cách tránh là dùng `$vectorSearch` cho N lớn.  
   *The solution is `$vectorSearch` for large N.*

2. **Đặt `$match` trước `$vectorSearch`.**  
   *Place `$match` before `$vectorSearch`.*

   `$vectorSearch` phải là stage đầu tiên.  
   *`$vectorSearch` must be the first stage.*

   Một stage khác đứng trước sẽ gây lỗi.  
   *Another preceding stage will cause an error.*

   Score chỉ tồn tại sau `$vectorSearch`.  
   *The score exists only after `$vectorSearch`.*

   Bộ lọc score phải nằm phía sau.  
   *The score filter must come afterward.*

3. **Tạo `MongoClient` mới cho mỗi search.**  
   *Create a new `MongoClient` for every search.*

   Mỗi client mở một connection pool.  
   *Each client opens a connection pool.*

   Connection pool — bể kết nối — chứa các kết nối tái sử dụng.  
   *A connection pool contains reusable connections.*

   Nhiều client tạo ra nhiều pool chồng chất.  
   *Many clients create many overlapping pools.*

   Tài nguyên có thể bị cạn kiệt.  
   *Resources can become exhausted.*

   Độ trễ sẽ tăng mạnh.  
   *Latency will rise sharply.*

   Ứng dụng nên dùng chung một client.  
   *The application should share one client.*

   Client đó tồn tại trong toàn bộ vòng đời ứng dụng.  
   *That client lives for the application's entire lifetime.*

   Cách này giống kỹ thuật giữ model ấm.  
   *This approach resembles keeping the model warm.*

## 2.7. ✅ Self-check Intermediate
*2.7. ✅ Intermediate self-check*

1. Hai cách perform vector search khác nhau ở điểm nào?  
   *How do the two vector-search methods differ?*

   Gợi ý: Hãy so sánh việc sử dụng index.  
   *Hint: Compare their use of an index.*

   Hãy so sánh exact với approximate.  
   *Compare exact with approximate.*

   Hãy so sánh O(N) với O(log N).  
   *Compare O(N) with O(log N).*

2. Vì sao CÁCH A không scale?  
   *Why does METHOD A not scale?*

   Gợi ý: Nó tính điểm cho mọi document.  
   *Hint: It scores every document.*

3. `$vectorSearch` nằm ở vị trí nào trong pipeline?  
   *Where does `$vectorSearch` appear in the pipeline?*

   Bộ lọc score nằm ở vị trí nào?  
   *Where does the score filter appear?*

   Gợi ý: `$vectorSearch` đứng đầu.  
   *Hint: `$vectorSearch` comes first.*

   Bộ lọc nằm ở stage phía sau.  
   *The filter appears in a later stage.*

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu)
*Part 3 — 🔴 ADVANCED (Deep dive)*

Phần này nhìn xuống bên dưới bề mặt.  
*This part looks beneath the surface.*

Nó giải thích lý do một cách chạy nhanh.  
*It explains why one method runs quickly.*

Nó cũng giải thích lý do cách kia chạy chậm.  
*It also explains why the other method runs slowly.*

Ngôn ngữ toán học sẽ mô tả sự khác biệt.  
*Mathematical language will describe the difference.*

## 3.1. Trước hết: Big-O là gì?
*3.1. First: what is Big-O?*

Big-O notation — ký hiệu O lớn — mô tả xu hướng tốc độ.  
*Big-O notation describes a performance trend.*

Kỹ sư dùng nó cho thuật toán.  
*Engineers use it for algorithms.*

Nó cho biết tốc độ thay đổi theo quy mô dữ liệu.  
*It shows how performance changes with data size.*

Big-O bỏ qua các chi tiết nhỏ.  
*Big-O ignores minor details.*

Nó chỉ giữ lại xu hướng chính.  
*It keeps only the dominant trend.*

`N` là số lượng dữ liệu.  
*`N` is the amount of data.*

Trong bài này, `N` là số document.  
*In this lesson, `N` is the document count.*

- **O(N) — tuyến tính.**  
  *O(N) is linear.*

  Thời gian chạy tỉ lệ thuận với N.  
  *Runtime is proportional to N.*

  Dữ liệu tăng gấp đôi.  
  *The data doubles.*

  Thời gian cũng tăng gần gấp đôi.  
  *The runtime also nearly doubles.*

  Cách này giống việc đọc từng trang sách.  
  *This method resembles reading every page of a book.*

  Mục tiêu là tìm một từ.  
  *The goal is finding one word.*

- **O(log N) — logarit.**  
  *O(log N) is logarithmic.*

  Thời gian tăng rất chậm.  
  *Runtime grows very slowly.*

  Điều này vẫn đúng với N rất lớn.  
  *This remains true for very large N.*

  Dữ liệu tăng gấp đôi.  
  *The data doubles.*

  Thời gian chỉ tăng một chút.  
  *The runtime increases only slightly.*

  Cách này giống việc tra từ điển.  
  *This method resembles looking up a dictionary word.*

  Bạn mở vào giữa cuốn từ điển.  
  *You open the dictionary near the middle.*

  Sau đó, bạn chọn nửa trái hoặc nửa phải.  
  *You then choose the left half or the right half.*

  Mỗi bước loại bỏ một nửa dữ liệu.  
  *Each step removes half of the data.*

Với `N = 1.000.000`, O(N) gần một triệu bước.  
*With `N = 1,000,000`, O(N) is close to one million steps.*

Với cùng N, O(log N) gần 20 bước.  
*With the same N, O(log N) is close to 20 steps.*

Sự khác biệt này rất lớn.  
*This difference is enormous.*

Nó quyết định khả năng sống ở quy mô lớn.  
*It determines viability at large scale.*

## 3.2. Vì sao CÁCH A là brute-force
*3.2. Why METHOD A is brute-force*

Brute-force mang nghĩa dùng sức mạnh thô.  
*Brute-force means using raw force.*

Cách này thử mọi khả năng.  
*This method tries every possibility.*

Nó không dùng đường tắt.  
*It uses no shortcut.*

CÁCH A tính dot product cho từng document.  
*METHOD A calculates a dot product for every document.*

Nó không bỏ qua document nào.  
*It skips no document.*

Sau đó, nó sắp xếp toàn bộ kết quả.  
*It then sorts all results.*

Đây là exact KNN.  
*This is exact KNN.*

Đây cũng là brute-force.  
*This is also brute-force.*

Độ phức tạp mỗi query là O(N·d).  
*The complexity of each query is O(N·d).*

`N` là số document.  
*`N` is the document count.*

`d` là số chiều vector.  
*`d` is the vector dimension.*

Trong bài này, `d = 512`.  
*In this lesson, `d = 512`.*

Mỗi dot product đi qua 512 chiều.  
*Each dot product traverses 512 dimensions.*

Mỗi chiều cần phép nhân và phép cộng.  
*Each dimension requires multiplication and addition.*

Giả sử `N = 1 triệu`.  
*Suppose `N = 1 million`.*

Khi đó, một query cần 512 triệu phép nhân.  
*One query then requires 512 million multiplications.*

Pipeline còn phải sắp xếp kết quả.  
*The pipeline must also sort the results.*

Chi phí sắp xếp là O(N log N).  
*The sorting cost is O(N log N).*

> 🧩 **[Ngoài bài gốc — chi tiết dễ bị bỏ qua]**  
> *🧩 **[Beyond the original lesson — an easily missed detail]***
>
> MongoDB tính score bên trong aggregation.  
> *MongoDB calculates the score inside the aggregation.*
>
> Nó phải materialize điểm của mọi document.  
> *It must materialize the score of every document.*
>
> Materialize nghĩa là tính và lưu tạm kết quả.  
> *Materialize means calculating and temporarily storing a result.*
>
> Việc này xảy ra trước `$match`.  
> *This happens before `$match`.*
>
> Việc này cũng xảy ra trước `$sort`.  
> *This also happens before `$sort`.*
>
> Pipeline không thể dừng sớm.  
> *The pipeline cannot stop early.*
>
> Cơ chế dừng sớm còn gọi là short-circuit.  
> *Early stopping is also called short-circuiting.*
>
> CÁCH A không có cơ chế đó.  
> *METHOD A lacks that mechanism.*
>
> Mỗi document mới tạo thêm chi phí.  
> *Every new document adds more cost.*
>
> Tốc độ tăng tuyến tính theo N.  
> *Runtime grows linearly with N.*

## 3.3. `$vectorSearch` làm khác thế nào? — Thuật toán HNSW
*3.3. How does `$vectorSearch` work differently? — The HNSW algorithm*

HNSW là viết tắt của Hierarchical Navigable Small World.  
*HNSW stands for Hierarchical Navigable Small World.*

Tên này có thể dịch là thế giới nhỏ phân tầng.  
*The name can mean a hierarchical navigable small world.*

MongoDB Atlas dùng HNSW cho ANN.  
*MongoDB Atlas uses HNSW for ANN.*

Một analogy sẽ giúp bạn hiểu cơ chế.  
*An analogy will help you understand the mechanism.*

Bạn cần tìm một ngôi nhà trong thành phố lớn.  
*You need to find a house in a huge city.*

Brute-force sẽ gõ cửa từng ngôi nhà.  
*Brute-force will knock on every door.*

Cách đó rất tốn sức.  
*That method is extremely expensive.*

HNSW xây một hệ thống đường nhiều tầng.  
*HNSW builds a multilayer road system.*

- Tầng cao nhất chỉ có vài đường cao tốc.  
  *The highest layer contains only a few highways.*

  Những đường này nối các khu vực lớn.  
  *These roads connect large regions.*

  Chúng cho phép những bước nhảy xa.  
  *They allow long jumps.*

- Các tầng dưới có nhiều chi tiết hơn.  
  *Lower layers contain more detail.*

  Chúng có nhiều đường nhỏ hơn.  
  *They contain more local roads.*

- Bạn bắt đầu ở tầng cao tốc.  
  *You start on the highway layer.*

  Bạn di chuyển nhanh về khu vực đích.  
  *You move quickly toward the target region.*

  Sau đó, bạn hạ xuống tầng thấp hơn.  
  *You then descend to a lower layer.*

  Mỗi tầng giúp tinh chỉnh vị trí.  
  *Each layer refines the location.*

  Cuối cùng, bạn tới đúng con hẻm.  
  *Finally, you reach the correct alley.*

Trong kỹ thuật, mỗi ngôi nhà là một vector document.  
*In technical terms, each house is a vector document.*

Mỗi con đường là một liên kết graph.  
*Each road is a graph connection.*

Liên kết nối các vector gần nhau.  
*Connections link nearby vectors.*

Thuật toán di chuyển từ tầng cao xuống tầng thấp.  
*The algorithm moves from higher layers to lower layers.*

Nó nhanh chóng đến vùng gần query.  
*It quickly reaches the region near the query.*

Nó chỉ ghé một số ít node.  
*It visits only a small number of nodes.*

Nó không ghé mọi node.  
*It does not visit every node.*

Nhờ đó, độ phức tạp gần O(log N).  
*Therefore, the complexity is near O(log N).*

HNSW phải trả một cái giá.  
*HNSW must pay a price.*

Kết quả thuộc loại approximate.  
*The result is approximate.*

Một đường tắt có thể bỏ lỡ hàng xóm thật.  
*A shortcut can miss a true neighbor.*

Recall đo mức độ bỏ lỡ này.  
*Recall measures this loss.*

Recall — độ đầy đủ — là một tỷ lệ.  
*Recall is a ratio of completeness.*

Nó so sánh kết quả tìm được với tập đúng.  
*It compares found results with the true set.*

Recall 95% có một ý nghĩa cụ thể.  
*Recall of 95% has a specific meaning.*

Trong 100 hàng xóm đúng, thuật toán tìm được 95.  
*Among 100 true neighbors, the algorithm finds 95.*

Thuật toán bỏ lỡ 5 hàng xóm.  
*The algorithm misses five neighbors.*

Nhiều ứng dụng chấp nhận mức bỏ lỡ nhỏ.  
*Many applications accept this small loss.*

Ví dụ là gợi ý sản phẩm.  
*Product recommendation is one example.*

Ví dụ khác là semantic search.  
*Semantic search is another example.*

Đổi lại, hệ thống nhanh hơn hàng nghìn lần.  
*In return, the system can be thousands of times faster.*

`numCandidates` là núm điều khiển quan trọng.  
*`numCandidates` is an important control knob.*

Nó quy định số node ứng viên được khám phá.  
*It controls the number of explored candidate nodes.*

Thuật toán khám phá các node trước khi chốt.  
*The algorithm explores these nodes before finalizing results.*

Giá trị cao làm thuật toán duyệt nhiều node hơn.  
*A higher value makes the algorithm visit more nodes.*

Recall sẽ cao hơn.  
*Recall will be higher.*

Query cũng chậm hơn một chút.  
*The query will also be slightly slower.*

Một quy tắc kinh nghiệm dùng tỷ lệ 10–20 lần `limit`.  
*A rule of thumb uses 10–20 times the `limit`.*

Theo tài liệu MongoDB giữa 2026, tỷ lệ 20 lần thường đạt recall trên 90%.  
*According to mid-2026 MongoDB documentation, a 20-times ratio often reaches over 90% recall.*

Pre-filter có thể làm việc tìm kiếm khó hơn.  
*Pre-filtering can make the search harder.*

Trong trường hợp đó, bạn nên tăng `numCandidates`.  
*In that case, you should increase `numCandidates`.*

## 3.4. Bảng Big-O đối chiếu
*3.4. Big-O comparison table*

| Thao tác / Operation | CÁCH A: brute-force / METHOD A: brute-force | CÁCH B: `$vectorSearch` và HNSW / METHOD B: `$vectorSearch` and HNSW |
|---|---|---|
| Tính similarity / Similarity calculation | O(N·d), mọi document / O(N·d), every document | Khoảng O(log N·d), chỉ trên ứng viên / About O(log N·d), only on candidates |
| Sắp xếp / Sorting | O(N log N), toàn bộ dữ liệu / O(N log N), all data | Chỉ trên khoảng `numCandidates` / Only on roughly `numCandidates` |
| RAM cho graph HNSW / RAM for the HNSW graph | Không cần / Not required | Cần, graph nên nằm trong RAM / Required, the graph should stay in RAM |
| Recall / Recall | 100% / 100% | Khoảng 95–99%, tùy `numCandidates` / About 95–99%, depending on `numCandidates` |

## 3.5. USE normalized → dot product là đủ
*3.5. USE is normalized → the dot product is enough*

Phần 1 đã nêu tính chất này.  
*Part 1 already introduced this property.*

Ở đây, ta nhắc lại ở mức sâu hơn.  
*Here, we revisit it at a deeper level.*

USE trả về vector gần normalized.  
*USE returns approximately normalized vectors.*

Do đó, `‖v‖ ≈ 1`.  
*Therefore, `‖v‖ ≈ 1`.*

Công thức cosine có dạng sau.  
*The cosine formula has the following form.*

`cos(A,B) = A·B / (‖A‖·‖B‖)`  
*`cos(A,B) = A·B / (‖A‖·‖B‖)`*

Hai norm đều gần 1.  
*Both norms are close to 1.*

Mẫu số gần 1.  
*The denominator is close to 1.*

Công thức rút gọn thành `cos(A,B) ≈ A·B`.  
*The formula simplifies to `cos(A,B) ≈ A·B`.*

CÁCH A có thể bỏ phần chia độ dài.  
*METHOD A can omit the length division.*

Thứ hạng kết quả vẫn đúng.  
*The result ranking remains correct.*

Cách này nhanh hơn một chút.  
*This method is slightly faster.*

> 🧩 **[Cảnh báo edge case]**  
> *🧩 **[Edge-case warning]***
>
> Tính chất trên chỉ đúng với model có normalize.  
> *The property above applies only to models with normalization.*
>
> Một model khác có thể không normalize vector.  
> *Another model may not normalize its vectors.*
>
> Khi đó, việc bỏ phép chia sẽ làm sai score.  
> *In that case, omitting the division produces incorrect scores.*
>
> Một vector dài bất thường có thể thắng.  
> *An unusually long vector can win.*
>
> Lý do nằm ở độ dài của nó.  
> *The reason lies in its length.*
>
> Lý do không nằm ở hướng tương đồng.  
> *The reason does not lie in directional similarity.*
>
> Bạn nên dùng đầy đủ công thức khi chưa chắc chắn.  
> *You should use the full formula when uncertain.*

## 3.6. Khi nào brute-force lại hợp lý?
*3.6. When is brute-force reasonable?*

Bạn không nên xem CÁCH A là sai hoàn toàn.  
*You should not treat METHOD A as completely wrong.*

Nó phù hợp trong một số tình huống.  
*It fits several situations.*

- **N nhỏ, khoảng vài nghìn document.**  
  *N is small, around several thousand documents.*

  O(N) vẫn có thể chạy nhanh.  
  *O(N) can still run quickly.*

  Bạn không cần tạo vector index.  
  *You do not need to create a vector index.*

  Bạn cũng không cần duy trì index.  
  *You also do not need to maintain the index.*

- **Bài toán cần exact 100%.**  
  *The problem requires 100% exact results.*

  Một số bài toán compliance có yêu cầu này.  
  *Some compliance problems have this requirement.*

  Chúng không chấp nhận bỏ lỡ kết quả.  
  *They do not accept missed results.*

- **Pre-filter đã thu nhỏ dữ liệu mạnh.**  
  *A pre-filter has greatly reduced the data.*

  Ví dụ chỉ còn sản phẩm của một thương hiệu.  
  *For example, only one brand's products remain.*

  Khi đó, exact search trên tập còn lại có chi phí thấp.  
  *Exact search on the remaining set then has low cost.*

> 🧩 **[Ngoài bài gốc — dùng ENN thay cho `$reduce`]**  
> *🧩 **[Beyond the original lesson — use ENN instead of `$reduce`]***
>
> MongoDB Atlas có chế độ ENN.  
> *MongoDB Atlas provides ENN mode.*
>
> ENN là viết tắt của Exact Nearest Neighbor.  
> *ENN stands for Exact Nearest Neighbor.*
>
> Nó có nghĩa là nearest neighbor chính xác.  
> *It means exact nearest-neighbor search.*
>
> Bạn bật ENN bằng `exact: true`.  
> *You enable ENN with `exact: true`.*
>
> ENN cho kết quả exact 100%.  
> *ENN produces 100% exact results.*
>
> Bạn không cần tự viết dot product bằng `$reduce`.  
> *You do not need to implement the dot product with `$reduce`.*
>
> Theo tài liệu giữa 2026, ENN có thể giữ độ trễ dưới 1 giây.  
> *According to mid-2026 documentation, ENN can keep latency below one second.*
>
> Điều này áp dụng cho tập tối đa 10.000 vector.  
> *This applies to sets of at most 10,000 vectors.*
>
> Nó cũng áp dụng sau filter còn tối đa 10.000 vector.  
> *It also applies after filtering leaves at most 10,000 vectors.*
>
> Trong thực tế, nhu cầu exact nên dùng `exact: true`.  
> *In practice, exact requirements should use `exact: true`.*
>
> Bạn chỉ nên tự tính tay cho mục đích học tập.  
> *You should calculate manually only for learning purposes.*

```javascript
// Cần chính xác tuyệt đối trên tập nhỏ? Bật ENN — gọn hơn tự viết $reduce nhiều.
// Need exact results on a small set? Enable ENN instead of writing $reduce.
{ $vectorSearch: {
    index: "vector_index", path: "embedding",
    queryVector: q, exact: true, limit: 10   // exact:true => ENN, KHÔNG cần numCandidates
    // exact:true enables ENN and does not require numCandidates
}}
```

## 3.7. ⚠️ Edge case — trường hợp biên
*3.7. ⚠️ Edge cases*

Edge case là trường hợp hiếm hoặc cực đoan.  
*An edge case is a rare or extreme situation.*

Nó dễ làm code hỏng.  
*It can easily break code.*

Vấn đề thường xuất hiện khi bạn chỉ nghĩ về trường hợp bình thường.  
*The problem often appears when you consider only normal cases.*

Một số edge case quan trọng nằm dưới đây.  
*Several important edge cases appear below.*

- **Collection rỗng hoặc document chưa có embedding.**  
  *The collection is empty or documents lack embeddings.*

  Query sẽ trả về rỗng.  
  *The query will return no results.*

  MongoDB có thể không báo lỗi rõ ràng.  
  *MongoDB may not report a clear error.*

  Bạn có thể hiểu nhầm kết quả.  
  *You can misinterpret the result.*

  Bạn có thể nghĩ không có sản phẩm tương tự.  
  *You may think no similar product exists.*

  Cách xử lý là kiểm tra dữ liệu đầu vào.  
  *The solution is validating the input data.*

  Bạn cũng nên log số document có embedding.  
  *You should also log the number of documents with embeddings.*

- **Query vector có dimension khác dữ liệu.**  
  *The query vector has a different dimension from the data.*

  Nguyên nhân có thể là việc đổi model.  
  *A model change can cause this issue.*

  CÁCH B sẽ báo lỗi dimension.  
  *METHOD B will report a dimension error.*

  CÁCH A có thể tạo score rác.  
  *METHOD A can produce meaningless scores.*

  Cách xử lý là cố định một model.  
  *The solution is fixing one model.*

  Bạn cũng phải ghi rõ dimension trong index.  
  *You must also specify the dimension in the index.*

- **Ngưỡng 0.7 trả về 0 kết quả.**  
  *The 0.7 threshold returns zero results.*

  Mỗi model có phân bố score khác nhau.  
  *Each model has a different score distribution.*

  Ngưỡng 0.7 có thể quá chặt.  
  *The 0.7 threshold can be too strict.*

  Cách xử lý là đo phân bố score thật.  
  *The solution is measuring the real score distribution.*

  Sau đó, bạn chỉnh ngưỡng phù hợp.  
  *You then adjust the threshold appropriately.*

  Phần 4 sẽ giải thích cách làm này.  
  *Part 4 explains this process.*

- **`$sort` không có giới hạn trên N lớn.**  
  *`$sort` has no limit on large N.*

  CÁCH A có thể sắp xếp hàng triệu document.  
  *METHOD A can sort millions of documents.*

  Việc này tiêu tốn nhiều RAM.  
  *This consumes a large amount of RAM.*

  Dữ liệu có thể spill to disk.  
  *The data can spill to disk.*

  Spill to disk nghĩa là tràn sang ổ đĩa.  
  *Spill to disk means overflowing onto disk storage.*

  Hiệu năng sẽ giảm thêm.  
  *Performance will degrade further.*

  Một cách xử lý là thêm `$limit` sớm.  
  *One solution is adding `$limit` early.*

  Cách tốt hơn là bỏ CÁCH A ở quy mô lớn.  
  *A better solution is avoiding METHOD A at large scale.*

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống và lãnh đạo kỹ thuật)
*Part 4 — 🟣 STAFF LEVEL (Systems thinking and technical leadership)*

Phần này phân biệt senior engineer với staff engineer.  
*This part distinguishes a senior engineer from a staff engineer.*

Senior engineer giỏi viết code.  
*A senior engineer writes code well.*

Staff engineer thiết kế được cả hệ thống.  
*A staff engineer can design the whole system.*

Staff engineer cũng giải thích được thiết kế cho tổ chức.  
*A staff engineer can also explain the design to the organization.*

## 4.1. Đường đi của query ở quy mô lớn
*4.1. The query path at large scale*

Mỗi search có tổng latency từ hai phần.  
*Each search has total latency from two parts.*

Latency — độ trễ — là thời gian chờ kết quả.  
*Latency is the waiting time for a result.*

- **Embed query.**  
  *Embed the query.*

  Bước này biến câu hỏi thành vector bằng USE.  
  *This step turns the query into a vector with USE.*

  Model chạy cục bộ.  
  *The model runs locally.*

  Nó không đi qua network.  
  *It does not use the network.*

  Thời gian thường khoảng 10–50 mili-giây.  
  *The time is usually around 10–50 milliseconds.*

- **Search.**  
  *Run the search.*

  Bước này tìm các nearest neighbors.  
  *This step finds the nearest neighbors.*

  CÁCH B thường mất khoảng 10–50 mili-giây.  
  *METHOD B usually takes around 10–50 milliseconds.*

  Thời gian gần như không tăng nhiều theo dữ liệu.  
  *The time barely grows with the data size.*

  CÁCH A tăng tuyến tính theo N.  
  *METHOD A grows linearly with N.*

  CÁCH A không phù hợp ở quy mô lớn.  
  *METHOD A is unsuitable at large scale.*

Một staff engineer cần tối ưu toàn bộ query path.  
*A staff engineer must optimize the entire query path.*

- **Không dùng CÁCH A cho collection lớn.**  
  *Do not use METHOD A for a large collection.*

  CÁCH A phù hợp với học tập.  
  *METHOD A suits learning.*

  Nó cũng phù hợp với N nhỏ.  
  *It also suits small N.*

  Production nên mặc định dùng `$vectorSearch`.  
  *Production should default to `$vectorSearch`.*

- **Cache query embedding cho câu hỏi phổ biến.**  
  *Cache query embeddings for popular queries.*

  Cache nghĩa là lưu lại kết quả đã tính.  
  *A cache stores previously calculated results.*

  Lần sau, hệ thống không cần tính lại.  
  *The system avoids recalculation next time.*

  Nhiều người có thể gõ cùng một câu.  
  *Many users can enter the same query.*

  Ví dụ là "áo khoác nam".  
  *An example is "áo khoác nam".*

  Hệ thống chỉ cần embedding câu đó một lần.  
  *The system only needs to embed that query once.*

  Các lần sau lấy vector từ cache.  
  *Later requests retrieve the vector from the cache.*

  Cách này loại bỏ bước embed lặp lại.  
  *This approach removes repeated embedding work.*

- **Giữ model ấm.**  
  *Keep the model warm.*

  Bạn không nên gọi `use.load()` cho mỗi request.  
  *You should not call `use.load()` for every request.*

  Việc tải lại model tạo latency rất lớn.  
  *Reloading the model creates enormous latency.*

  Nó cũng tiêu tốn nhiều RAM.  
  *It also consumes substantial RAM.*

  Model nên được tải một lần lúc khởi động.  
  *The model should load once during startup.*

- **Reuse MongoClient.**  
  *Reuse MongoClient.*

  Toàn bộ ứng dụng nên dùng chung một client.  
  *The whole application should share one client.*

  Cách này tận dụng connection pool có sẵn.  
  *This approach reuses the existing connection pool.*

## 4.2. Chỉnh ngưỡng similarity — một quyết định sản phẩm
*4.2. Tuning the similarity threshold — a product decision*

Giá trị 0.7 ảnh hưởng trực tiếp đến trải nghiệm người dùng.  
*The value 0.7 directly affects the user experience.*

Nó tác động đến precision.  
*It affects precision.*

Nó cũng tác động đến recall.  
*It also affects recall.*

Precision — độ chính xác — đo chất lượng kết quả trả về.  
*Precision measures the quality of returned results.*

Nó cho biết tỷ lệ kết quả thật sự đúng ý.  
*It shows the share of results that truly match the intent.*

Precision cao nghĩa là ít kết quả rác.  
*High precision means fewer irrelevant results.*

Recall đo khả năng tìm đủ kết quả đúng.  
*Recall measures the ability to find all correct results.*

Hai đại lượng thường có sự đánh đổi.  
*The two metrics usually involve a trade-off.*

- **Ngưỡng cao, ví dụ 0.85.**  
  *A high threshold, such as 0.85.*

  Hệ thống trả về ít kết quả.  
  *The system returns fewer results.*

  Các kết quả thường rất đúng.  
  *The results are usually highly relevant.*

  Precision sẽ cao.  
  *Precision will be high.*

  Recall sẽ thấp.  
  *Recall will be low.*

  Nhiều query có thể trả về rỗng.  
  *Many queries can return no results.*

  Người dùng sẽ thấy một trang trắng.  
  *Users will see an empty page.*

  Trải nghiệm này dễ gây thất vọng.  
  *This experience can cause frustration.*

- **Ngưỡng thấp, ví dụ 0.5.**  
  *A low threshold, such as 0.5.*

  Hệ thống trả về nhiều kết quả.  
  *The system returns more results.*

  Recall sẽ cao.  
  *Recall will be high.*

  Precision sẽ thấp hơn.  
  *Precision will be lower.*

  Kết quả có thể chứa nhiều rác.  
  *The results can contain more irrelevant items.*

Một staff engineer không cắm cứng 0.7.  
*A staff engineer does not hard-code 0.7.*

Tutorial không thể quyết định ngưỡng production.  
*A tutorial cannot determine a production threshold.*

Staff engineer đo phân bố score trên traffic thật.  
*A staff engineer measures score distributions on real traffic.*

Traffic là lưu lượng người dùng thực tế.  
*Traffic is the real user workload.*

Sau đó, đội ngũ chạy A/B test.  
*The team then runs an A/B test.*

A/B test chia người dùng thành hai nhóm.  
*An A/B test splits users into two groups.*

Nhóm A thấy một ngưỡng.  
*Group A sees one threshold.*

Nhóm B thấy một ngưỡng khác.  
*Group B sees another threshold.*

Đội ngũ so sánh chỉ số kinh doanh.  
*The team compares business metrics.*

Ví dụ là tỷ lệ click.  
*One example is click-through rate.*

Ví dụ khác là tỷ lệ mua hàng.  
*Another example is purchase rate.*

Ngưỡng tốt nhất phải dựa trên số liệu thật.  
*The best threshold must rely on real data.*

## 4.3. Độ tin cậy và phương án dự phòng
*4.3. Reliability and fallback plans*

Fallback — phương án lùi — là kế hoạch B.  
*A fallback is a backup plan.*

Nó được dùng khi hệ thống chính gặp lỗi.  
*It is used when the primary system fails.*

Staff engineer phải luôn chuẩn bị fallback.  
*A staff engineer must always prepare a fallback.*

- **Model tải lỗi hoặc hết RAM.**  
  *The model fails to load or runs out of RAM.*

  Một nguyên nhân phổ biến là quên `dispose()`.  
  *A common cause is forgetting `dispose()`.*

  Việc đó tạo memory leak.  
  *That mistake creates a memory leak.*

  Query path có thể bị sập.  
  *The query path can fail.*

  Hệ thống nên có health check định kỳ.  
  *The system should have periodic health checks.*

  Khi vector search hỏng, hệ thống chuyển sang keyword search.  
  *When vector search fails, the system switches to keyword search.*

  MongoDB cung cấp toán tử `$search` cho phương án này.  
  *MongoDB provides the `$search` operator for this fallback.*

  Kết quả có thể kém thông minh hơn.  
  *The results may be less intelligent.*

  Người dùng vẫn có thể tìm sản phẩm.  
  *Users can still find products.*

- **Vector service chậm hoặc lỗi tạm thời.**  
  *The vector service is slow or temporarily unavailable.*

  Hệ thống có thể trả kết quả cũ từ cache.  
  *The system can return cached results.*

  Nó cũng có thể chuyển sang category-browse.  
  *It can also switch to category browsing.*

- **Recall bị drift theo thời gian.**  
  *Recall drifts over time.*

  Drift là sự thay đổi dần theo thời gian.  
  *Drift is a gradual change over time.*

  Collection có thể tăng kích thước.  
  *The collection can grow in size.*

  `numCandidates` có thể vẫn giữ giá trị cũ.  
  *`numCandidates` may remain at its old value.*

  Recall có thể giảm dần.  
  *Recall can gradually decline.*

  Đội ngũ phải đo recall offline định kỳ.  
  *The team must measure recall offline periodically.*

  Recall thấp có thể yêu cầu tăng `numCandidates`.  
  *Low recall can require a higher `numCandidates`.*

  Một lựa chọn khác là xây lại index.  
  *Another option is rebuilding the index.*

## 4.4. Giám sát query path
*4.4. Monitoring the query path*

Monitoring — giám sát — giúp phát hiện vấn đề sớm.  
*Monitoring helps detect problems early.*

Một staff engineer phải theo dõi các chỉ số sau.  
*A staff engineer must track the following metrics.*

- **p50, p95 và p99 latency.**  
  *p50, p95, and p99 latency.*

  Bạn nên tách latency phần embed.  
  *You should separate embedding latency.*

  Bạn cũng nên tách latency phần search.  
  *You should also separate search latency.*

  p99 là ngưỡng của 99% request nhanh hơn.  
  *p99 is the threshold below which 99% of requests complete.*

  Một phần trăm request còn lại chậm hơn.  
  *The remaining one percent is slower.*

  Nhóm chậm nhất thường phá hỏng trải nghiệm.  
  *The slowest group often damages the experience.*

  Giá trị trung bình có thể che giấu vấn đề này.  
  *The average can hide this problem.*

- **Tỷ lệ query trả về 0 kết quả.**  
  *The rate of queries with zero results.*

  Tỷ lệ cao có thể báo ngưỡng quá chặt.  
  *A high rate can indicate an overly strict threshold.*

  Nó cũng có thể báo dữ liệu còn thiếu.  
  *It can also indicate missing data.*

- **Recall offline định kỳ.**  
  *Periodic offline recall.*

  Chỉ số này kiểm tra độ đầy đủ của ANN.  
  *This metric checks ANN completeness.*

- **Tỷ lệ cache hit của query embedding.**  
  *The cache-hit rate for query embeddings.*

  Nó cho biết phần trăm query lấy được từ cache.  
  *It shows the percentage of queries served from the cache.*

- **Bộ nhớ TensorFlow.js.**  
  *TensorFlow.js memory usage.*

  Bạn có thể theo dõi bằng `tf.memory()`.  
  *You can track it with `tf.memory()`.*

  Chỉ số này giúp phát hiện tensor leak sớm.  
  *This metric helps detect tensor leaks early.*

- **QPS.**  
  *QPS.*

  QPS là viết tắt của Queries Per Second.  
  *QPS stands for Queries Per Second.*

  Nó biểu thị số query mỗi giây.  
  *It represents the number of queries per second.*

  Chỉ số này cho biết tải thực tế.  
  *This metric reveals the real workload.*

## 4.5. Tối ưu ở quy mô 50 triệu vector 🧩
*4.5. Optimization at 50 million vectors 🧩*

> 🧩 **[Ngoài bài gốc — kiến thức vận hành thực chiến]**  
> *🧩 **[Beyond the original lesson — practical operations knowledge]***

- **Quantization.**  
  *Quantization.*

  Quantization — lượng tử hóa — nén từng số trong vector.  
  *Quantization compresses each number in a vector.*

  Nó dùng ít bit hơn.  
  *It uses fewer bits.*

  Mục tiêu là tiết kiệm RAM.  
  *The goal is saving RAM.*

  Theo tài liệu giữa 2026, scalar quantization dùng int8.  
  *According to mid-2026 documentation, scalar quantization uses int8.*

  Cách này giảm khoảng 75% RAM.  
  *This method reduces RAM usage by about 75%.*

  Binary quantization dùng 1 bit.  
  *Binary quantization uses one bit.*

  Cách này có thể giảm tới khoảng 97% RAM.  
  *This method can reduce RAM usage by up to about 97%.*

  Hệ thống có thể dùng rescoring.  
  *The system can use rescoring.*

  Rescoring chấm điểm lại các ứng viên.  
  *Rescoring scores the candidates again.*

  Nó giúp bù lại độ chính xác.  
  *It helps recover accuracy.*

  Quy mô 50 triệu vector 512 chiều rất lớn.  
  *A scale of 50 million 512-dimensional vectors is enormous.*

  RAM trở thành yếu tố quyết định.  
  *RAM becomes the deciding factor.*

  Vector phải vừa trong RAM.  
  *The vectors must fit in RAM.*

  Đây thường là bottleneck số một.  
  *This is often the primary bottleneck.*

  Bottleneck — điểm nghẽn — giới hạn toàn hệ thống.  
  *A bottleneck limits the entire system.*

- **Search Nodes.**  
  *Search Nodes.*

  Search Nodes chuyên xử lý vector search.  
  *Search Nodes specialize in vector search.*

  Chúng tách khỏi node dữ liệu vận hành.  
  *They are separate from operational data nodes.*

  Tải nặng của search không kéo database chậm.  
  *Heavy search load does not slow the operational database.*

  Tải database cũng không kéo search chậm.  
  *Database load also does not slow search.*

  Tài liệu ghi nhận mức giảm latency tới khoảng 60%.  
  *The documentation reports latency reductions of up to about 60%.*

- **Pre-filter trước vector search.**  
  *Pre-filter before vector search.*

  Người dùng có thể chọn áo nam.  
  *A user can select men's clothing.*

  Người dùng cũng có thể chọn giá dưới 500k.  
  *The user can also select a price below 500k.*

  Hệ thống nên lọc các điều kiện này trước.  
  *The system should apply these conditions first.*

  Sau đó, vector search chạy trên tập nhỏ hơn.  
  *Vector search then runs on a smaller set.*

  Cách này có thể nhanh hơn.  
  *This approach can be faster.*

  Kết quả cũng có thể đúng hơn.  
  *The results can also be more relevant.*

## 4.6. Ảnh hưởng tổ chức
*4.6. Organizational impact*

Staff engineer phải giải thích cho người không kỹ thuật.  
*A staff engineer must explain the system to nontechnical people.*

Stakeholder là người liên quan.  
*A stakeholder is an involved person.*

Ví dụ là quản lý hoặc phòng kinh doanh.  
*Examples include managers or the business team.*

Bạn nên tránh thuật ngữ HNSW.  
*You should avoid the term HNSW.*

Bạn cũng nên tránh embedding hoặc dot product.  
*You should also avoid embedding or dot product.*

Thay vào đó, bạn nên nói về kết quả kinh doanh.  
*Instead, you should discuss business outcomes.*

> Khách hàng có thể mô tả nhu cầu mơ hồ.  
> *Customers can describe a vague need.*
>
> Khách hàng cũng có thể đưa một hình ảnh.  
> *Customers can also provide an image.*
>
> Hệ thống vẫn tìm được sản phẩm phù hợp.  
> *The system can still find suitable products.*
>
> Nhờ đó, khách hàng tìm sản phẩm nhanh hơn.  
> *As a result, customers find products faster.*
>
> Khả năng mua hàng cũng có thể tăng.  
> *Purchase likelihood can also increase.*
>
> Hệ thống có một núm điều chỉnh độ khắt khe.  
> *The system has a strictness control.*
>
> Núm này cân bằng ít kết quả chính xác với nhiều kết quả rộng.  
> *This control balances fewer precise results with broader results.*
>
> Đội ngũ chỉnh núm dựa trên số liệu mua hàng.  
> *The team tunes this control with purchase data.*

Staff engineer cũng phải nêu chi phí ẩn.  
*A staff engineer must also state hidden costs.*

Việc giữ model ấm tiêu tốn RAM.  
*Keeping the model warm consumes RAM.*

Cache cần thêm hạ tầng.  
*A cache requires additional infrastructure.*

Ngưỡng có thể cần thay đổi theo mùa.  
*The threshold may need seasonal changes.*

Chiến dịch kinh doanh cũng có thể yêu cầu điều chỉnh.  
*Business campaigns can also require adjustments.*

Những thay đổi này tốn công vận hành.  
*These changes require operational effort.*

Quyết định lớn nhất là exact hoặc approximate.  
*The biggest decision is exact versus approximate.*

Exact có thể dùng brute-force hoặc ENN.  
*Exact search can use brute-force or ENN.*

Approximate thường dùng ANN.  
*Approximate search usually uses ANN.*

Đây là quyết định về SLA.  
*This is a decision about the SLA.*

Đây cũng là quyết định về chi phí.  
*This is also a decision about cost.*

Nó còn là quyết định về độ chính xác.  
*It is also a decision about accuracy.*

SLA là viết tắt của Service Level Agreement.  
*SLA stands for Service Level Agreement.*

SLA là cam kết mức dịch vụ.  
*An SLA is a service-level commitment.*

Ví dụ là 99% query dưới 150ms.  
*An example is 99% of queries below 150ms.*

Staff engineer phải trình bày rõ các đánh đổi.  
*A staff engineer must explain the trade-offs clearly.*

Staff engineer không nên âm thầm chọn một phương án.  
*A staff engineer should not choose silently.*

## 4.7. 📐 Câu hỏi system design mẫu và hướng trả lời staff
*4.7. 📐 Sample system-design question and a staff-level answer*

> **Hãy thiết kế visual similarity search cho một nền tảng thời trang.**  
> ***Design a visual similarity search system for a fashion platform.***
>
> Nền tảng có 50 triệu sản phẩm.  
> *The platform has 50 million products.*
>
> Hệ thống phải trả kết quả dưới 150ms.  
> *The system must return results within 150ms.*
>
> Người dùng được chỉnh độ giống tối thiểu.  
> *Users can adjust the minimum similarity.*
>
> Query có thể dùng hình ảnh hoặc mô tả.  
> *A query can use an image or a description.*

Khung trả lời staff gồm năm bước.  
*A staff-level answer uses five steps.*

Các bước là clarify, data, index, scale và trade-off.  
*The steps are clarify, data, index, scale, and trade-off.*

1. **Clarify — làm rõ trước khi thiết kế.**  
   *Clarify before designing.*

   Query dùng hình ảnh hay text?  
   *Does the query use an image or text?*

   Query có dùng cả hai loại không?  
   *Does the query use both types?*

   50 triệu sản phẩm có tiếp tục tăng không?  
   *Will the 50 million products continue growing?*

   Hệ thống có cần filter theo brand không?  
   *Does the system need a brand filter?*

   Hệ thống có cần filter theo giá không?  
   *Does the system need a price filter?*

   Hệ thống có cần filter theo size không?  
   *Does the system need a size filter?*

   Độ giống tối thiểu có phải thanh trượt không?  
   *Is minimum similarity controlled by a slider?*

2. **Thiết kế query path.**  
   *Design the query path.*

   Hình ảnh hoặc text được embedding realtime.  
   *The image or text is embedded in real time.*

   Model phải được giữ ấm.  
   *The model must stay warm.*

   Query lặp lại nên dùng cache.  
   *Repeated queries should use a cache.*

   Search phải dùng `$vectorSearch`.  
   *Search must use `$vectorSearch`.*

   Không được dùng cosine thủ công cho 50 triệu sản phẩm.  
   *Manual cosine must not be used for 50 million products.*

   O(N) không thể đáp ứng quy mô này.  
   *O(N) cannot support this scale.*

   Brand và size nên dùng pre-filter.  
   *Brand and size should use pre-filters.*

   Bộ lọc nằm bên trong `$vectorSearch`.  
   *The filter belongs inside `$vectorSearch`.*

   Sau đó, `$match` áp dụng ngưỡng người dùng.  
   *Afterward, `$match` applies the user's threshold.*

3. **Tuning.**  
   *Tune the search.*

   Có thể đặt `numCandidates ≈ 200`.  
   *You can set `numCandidates ≈ 200`.*

   Mục tiêu có thể là recall khoảng 97%.  
   *The target can be about 97% recall.*

   Ngưỡng mặc định phải dựa trên traffic thật.  
   *The default threshold must rely on real traffic.*

   Bạn không nên cắm cứng 0.7.  
   *You should not hard-code 0.7.*

   Thanh trượt cần ánh xạ sang threshold.  
   *The slider must map to a threshold.*

4. **Scale.**  
   *Scale the system.*

   Quantization giúp 50 triệu vector vừa RAM.  
   *Quantization helps 50 million vectors fit in RAM.*

   Search Nodes giúp cô lập tải vector.  
   *Search Nodes isolate vector-search load.*

   Kết quả sản phẩm tương tự phổ biến nên được cache.  
   *Popular similar-product results should be cached.*

5. **Trade-off và fallback.**  
   *Trade-off and fallback.*

   > Tôi chọn ANN thay cho cosine thủ công.  
   > *I choose ANN instead of manual cosine.*
   >
   > Brute-force là O(N) với 50 triệu sản phẩm.  
   > *Brute-force is O(N) with 50 million products.*
   >
   > Nó không thể đạt 150ms.  
   > *It cannot reach 150ms.*
   >
   > Tôi chấp nhận recall khoảng 97%.  
   > *I accept about 97% recall.*
   >
   > Mục tiêu là giữ p99 dưới 150ms.  
   > *The goal is keeping p99 below 150ms.*
   >
   > Một vài kết quả bỏ lỡ không phá hỏng trải nghiệm mua sắm.  
   > *A few missed results do not damage the shopping experience.*
   >
   > Similarity threshold là một tham số sản phẩm.  
   > *The similarity threshold is a product parameter.*
   >
   > Người dùng có thể điều khiển tham số này.  
   > *Users can control this parameter.*
   >
   > Hệ thống sẽ log lựa chọn của người dùng.  
   > *The system will log user choices.*
   >
   > Dữ liệu log sẽ hỗ trợ tinh chỉnh.  
   > *The log data will support tuning.*
   >
   > Vector service có thể gặp lỗi.  
   > *The vector service can fail.*
   >
   > Khi đó, hệ thống fallback sang keyword search.  
   > *The system then falls back to keyword search.*
   >
   > Ngưỡng quá cao có thể trả về rỗng.  
   > *An overly high threshold can return no results.*
   >
   > Hệ thống sẽ gợi ý người dùng nới ngưỡng.  
   > *The system will suggest lowering the threshold.*
   >
   > Hệ thống không nên trả về trang trắng.  
   > *The system should not return an empty page.*

Một câu trả lời tốt phải phân biệt brute-force với ANN.  
*A strong answer must distinguish brute-force from ANN.*

Mỗi lựa chọn phải gắn với con số.  
*Every choice must connect to a number.*

Mỗi lựa chọn cũng phải nêu rõ đánh đổi.  
*Every choice must also state its trade-off.*

Similarity threshold là một quyết định sản phẩm.  
*The similarity threshold is a product decision.*

Nó không phải một hằng số kỹ thuật.  
*It is not a technical constant.*

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN
*Part 5 — 🎯 INTERVIEW CHEATSHEET*

## 5.1. Keywords bắt buộc nhớ
*5.1. Required keywords*

| Keyword / Keyword | Định nghĩa một dòng / One-line definition |
|---|---|
| **Vector** | Dãy số làm tọa độ ý nghĩa của câu hoặc ảnh / A number sequence that acts as semantic coordinates for a sentence or image |
| **Embedding** | Quá trình biến câu chữ thành vector / The process of turning text into a vector |
| **Embedding** | Vector kết quả của quá trình embedding / The resulting vector from the embedding process |
| **Dimension** | Số lượng số trong vector / The number of values in a vector |
| **USE** | Universal Sentence Encoder của Google / Google's Universal Sentence Encoder |
| **USE** | Model tạo vector 512 chiều / A model that creates 512-dimensional vectors |
| **Query embedding** | Vector của câu query / The vector of a query sentence |
| **Query embedding** | Nó phải dùng cùng model với data / It must use the same model as the data |
| **Nearest neighbor** | Vector nằm gần query nhất / The vector closest to the query |
| **Cosine similarity** | Chỉ số đo độ giống theo hướng / A metric that measures directional similarity |
| **Cosine similarity** | Giá trị nằm trong khoảng `[-1, 1]` / A value in the range `[-1, 1]` |
| **Dot product** | Phép nhân từng cặp số cùng vị trí / Multiplication of corresponding values |
| **Dot product** | Sau đó, phép toán cộng các tích / The operation then sums the products |
| **Normalized** | Vector có độ dài gần 1 / A vector with length near 1 |
| **Normalized** | Khi đó, cosine gần bằng dot product / Cosine then approximates the dot product |
| **Aggregation pipeline** | Chuỗi stage biến đổi dữ liệu / A sequence of data-transformation stages |
| **Aggregation pipeline** | Nó là nền tảng của `$vectorSearch` / It is the foundation of `$vectorSearch` |
| **Manual cosine — CÁCH A** | Tự tính similarity cho mọi document / Manually calculates similarity for every document |
| **Manual cosine — CÁCH A** | Exact, độ phức tạp O(N) / Exact, with O(N) complexity |
| **`$vectorSearch` — CÁCH B** | Toán tử ANN dùng HNSW / An ANN operator that uses HNSW |
| **`$vectorSearch` — CÁCH B** | Cách này có độ phức tạp gần O(log N) / This method has near O(log N) complexity |
| **`index`, `path`, `queryVector`, `numCandidates`, `limit`** | Năm field cốt lõi của `$vectorSearch` / The five core fields of `$vectorSearch` |
| **`$meta:"vectorSearchScore"`** | Cách lấy similarity score từ `$vectorSearch` / The way to retrieve the similarity score from `$vectorSearch` |
| **Brute-force / exact KNN** | Quét toàn bộ dữ liệu / Scans all data |
| **Brute-force / exact KNN** | Chính xác 100%, không có khả năng scale / 100% exact, without scalability |
| **ANN** | Approximate Nearest Neighbor / Approximate Nearest Neighbor |
| **ANN** | Cách này gần đúng, nhanh và scale tốt / This method is approximate, fast, and scalable |
| **HNSW** | Graph nhiều tầng cho ANN / A multilayer graph for ANN |
| **HNSW** | Nó là nền tảng của `$vectorSearch` / It is the foundation of `$vectorSearch` |
| **ENN / `exact:true`** | Exact Nearest Neighbor có sẵn / Built-in Exact Nearest Neighbor search |
| **ENN / `exact:true`** | Nó phù hợp với tập tối đa khoảng 10.000 vector / It suits sets of up to about 10,000 vectors |
| **`numCandidates`** | Số ứng viên ANN khám phá / The number of ANN candidates explored |
| **`numCandidates`** | Giá trị cao làm recall lẫn latency tăng / A higher value raises both recall and latency |
| **Recall** | Tỷ lệ hàng xóm đúng được tìm thấy / The proportion of true neighbors found |
| **Precision** | Tỷ lệ kết quả trả về thật sự đúng ý / The proportion of returned results that are relevant |
| **Threshold 0.7** | Ngưỡng chất lượng do sản phẩm quyết định / A quality threshold chosen by product requirements |
| **Threshold 0.7** | Nó không phải một hằng số / It is not a constant |
| **Quantization** | Kỹ thuật nén vector xuống ít bit / A technique that compresses vectors to fewer bits |
| **Quantization** | int8 giảm RAM khoảng 75% / int8 reduces RAM usage by about 75% |
| **Quantization** | int1 giảm RAM tới khoảng 97% / int1 reduces RAM usage by up to about 97% |

## 5.2. Core concepts
*5.2. Core concepts*

Bạn có thể chỉ nhớ các ý sau.  
*You can remember only the following ideas.*

1. Query được embedding thành vector.  
   *A query is embedded into a vector.*

   Sau đó, hệ thống tìm vector gần nhất.  
   *The system then finds the nearest vectors.*

   Quy trình có bảy bước.  
   *The process has seven steps.*

   Các bước là define, connect, access, embed, similarity, log và close.  
   *The steps are define, connect, access, embed, similarity, log, and close.*

2. Vector search có hai cách chính.  
   *Vector search has two main methods.*

   CÁCH A tự tính cosine.  
   *METHOD A calculates cosine manually.*

   Cách này exact.  
   *This method is exact.*

   Nó có độ phức tạp O(N).  
   *It has O(N) complexity.*

   Nó không dùng vector index.  
   *It does not use a vector index.*

   CÁCH B dùng `$vectorSearch`.  
   *METHOD B uses `$vectorSearch`.*

   Cách này dùng ANN.  
   *This method uses ANN.*

   Nó có độ phức tạp gần O(log N).  
   *It has near O(log N) complexity.*

   Nó dùng HNSW index.  
   *It uses an HNSW index.*

3. CÁCH A không scale.  
   *METHOD A does not scale.*

   Bạn chỉ nên dùng nó với N nhỏ.  
   *You should use it only with small N.*

   Bạn cũng có thể dùng nó cho nhu cầu exact.  
   *You can also use it for exact requirements.*

   Production nên mặc định dùng `$vectorSearch`.  
   *Production should default to `$vectorSearch`.*

4. `$vectorSearch` phải là stage đầu tiên.  
   *`$vectorSearch` must be the first stage.*

   Bộ lọc score phải nằm ở stage sau.  
   *The score filter must appear in a later stage.*

5. `numCandidates` cao làm recall tăng.  
   *A higher `numCandidates` increases recall.*

   Nó cũng làm query chậm hơn.  
   *It also makes the query slower.*

   Một quy tắc dùng khoảng 10–20 lần `limit`.  
   *A rule of thumb uses about 10–20 times the `limit`.*

6. USE trả vector normalized.  
   *USE returns normalized vectors.*

   Cosine gần bằng dot product.  
   *Cosine approximates the dot product.*

   CÁCH A có thể bỏ phép chia độ dài.  
   *METHOD A can omit the length division.*

7. Query phải dùng đúng model của data.  
   *The query must use the data's model.*

   Hai model khác nhau tạo hai không gian khác nhau.  
   *Two different models create two different spaces.*

   Việc so sánh khi đó không có ý nghĩa.  
   *The comparison then has no meaning.*

8. Ngưỡng 0.7 là tham số sản phẩm.  
   *The 0.7 threshold is a product parameter.*

   Nó cân bằng precision với recall.  
   *It balances precision with recall.*

   Đội ngũ phải đo dữ liệu thật.  
   *The team must measure real data.*

   Đội ngũ cũng nên chạy A/B test.  
   *The team should also run A/B tests.*

   Bạn không nên cắm cứng giá trị này.  
   *You should not hard-code this value.*

9. Query path chịu tải cần ba kỹ thuật.  
   *A high-load query path needs three techniques.*

   Bạn phải giữ model ấm.  
   *You must keep the model warm.*

   Bạn phải reuse client.  
   *You must reuse the client.*

   Bạn nên cache query embedding.  
   *You should cache query embeddings.*

10. Vector service luôn cần fallback.  
    *A vector service always needs a fallback.*

    Keyword search là một fallback phù hợp.  
    *Keyword search is a suitable fallback.*

    MongoDB `$search` có thể thực hiện phương án này.  
    *MongoDB `$search` can implement this fallback.*

## 5.3. Mental models và analogy
*5.3. Mental models and analogies*

- **Bản đồ ý nghĩa.**  
  *The semantic map.*

  Mỗi câu hoặc ảnh là một điểm.  
  *Each sentence or image is a point.*

  Các điểm gần nhau có ý nghĩa giống nhau.  
  *Nearby points have similar meanings.*

  Search ghim query lên bản đồ.  
  *Search pins the query onto the map.*

  Sau đó, search tìm các điểm gần nhất.  
  *Search then finds the nearest points.*

- **Manual cosine giống việc gõ cửa từng nhà.**  
  *Manual cosine resembles knocking on every door.*

  `$vectorSearch` với HNSW dùng hệ thống đường nhiều tầng.  
  *`$vectorSearch` with HNSW uses a multilayer road system.*

  Nó nhanh chóng tới đúng khu vực.  
  *It quickly reaches the correct region.*

  Nó chỉ ghé một số ít ngôi nhà.  
  *It visits only a few houses.*

- **Ngưỡng 0.7 giống một núm khắt khe.**  
  *The 0.7 threshold resembles a strictness knob.*

  Vặn cao tạo ít kết quả chính xác.  
  *Turning it higher creates fewer precise results.*

  Đây là phía precision.  
  *This is the precision side.*

  Vặn thấp tạo nhiều kết quả rộng.  
  *Turning it lower creates more broad results.*

  Đây là phía recall.  
  *This is the recall side.*

## 5.4. Code cần thuộc lòng
*5.4. Code to memorize*

**(a) `$vectorSearch` với threshold cho production**  
***Production `$vectorSearch` with a threshold***

```javascript
col.aggregate([
  { $vectorSearch: { index:"vector_index", path:"embedding",
      queryVector:q, numCandidates:50, limit:5 } },
  { $project: { name:1, _id:0, score:{ $meta:"vectorSearchScore" } } },
  { $match: { score:{ $gte:0.7 } } }          // lọc ngưỡng ĐẶT SAU
  // place threshold filtering AFTER vector search
]).toArray();
```

**(b) Embed query bằng cùng model với `dispose()`**  
***Embed the query with the same model and `dispose()`***

```javascript
const t = await model.embed([text]);   // tensor [1, 512]
// a tensor with shape [1, 512]
const q = t.arraySync()[0];            // -> mảng 512 số
// convert it into an array with 512 numbers
t.dispose();                           // GIẢI PHÓNG tensor, tránh memory leak
// release the tensor and prevent a memory leak
```

**(c) Cosine thủ công trong pipeline**  
***Manual cosine inside the pipeline***

Đoạn code này phù hợp khi phỏng vấn.  
*This code is useful during interviews.*

Nó cũng phù hợp với N nhỏ.  
*It also suits small N.*

```javascript
{ $addFields: { score: { $reduce: {
    input: { $range:[0, { $size:"$embedding" }] }, initialValue: 0,
    in: { $add:["$$value", { $multiply:[
      { $arrayElemAt:["$embedding","$$this"] },
      { $arrayElemAt:[q,"$$this"] } ]}]} }}}}
```

## 5.5. Câu hỏi phỏng vấn thường gặp và gợi ý trả lời
*5.5. Common interview questions and answer hints*

1. **Hãy nêu các bước perform vector search trong MongoDB.**  
   ***State the steps for performing vector search in MongoDB.***

   Đầu tiên, bạn define hàm.  
   *First, define the function.*

   Sau đó, bạn connect tới MongoDB.  
   *Next, connect to MongoDB.*

   Bạn access database và collection.  
   *Access the database and collection.*

   Bạn embed query bằng cùng model.  
   *Embed the query with the same model.*

   Bạn tính hoặc tìm similarity.  
   *Calculate or search for similarity.*

   Bạn log kết quả.  
   *Log the results.*

   Cuối cùng, bạn close kết nối.  
   *Finally, close the connection.*

2. **Vector search có mấy cách?**  
   ***How many vector-search methods are there?***

   **Hai cách khác nhau như thế nào?**  
   ***How do the two methods differ?***

   CÁCH A tự tính cosine trong aggregation.  
   *METHOD A calculates cosine inside the aggregation.*

   Cách này exact.  
   *This method is exact.*

   Nó có độ phức tạp O(N).  
   *It has O(N) complexity.*

   Nó không dùng index.  
   *It uses no index.*

   Nó chỉ phù hợp với N nhỏ.  
   *It suits only small N.*

   CÁCH B dùng `$vectorSearch`.  
   *METHOD B uses `$vectorSearch`.*

   Cách này dùng ANN và HNSW.  
   *This method uses ANN and HNSW.*

   Nó có độ phức tạp gần O(log N).  
   *It has near O(log N) complexity.*

   Nó có thể scale.  
   *It can scale.*

   Production nên chọn CÁCH B.  
   *Production should choose METHOD B.*

3. **Query cosine thủ công chậm dần theo data.**  
   ***A manual cosine query slows as data grows.***

   **Nguyên nhân là gì?**  
   ***What is the cause?***

   Đó là brute-force O(N·d).  
   *It is brute-force O(N·d).*

   Nó tính similarity cho mọi document.  
   *It calculates similarity for every document.*

   Nó không dùng index.  
   *It uses no index.*

   Bạn nên chuyển sang `$vectorSearch`.  
   *You should switch to `$vectorSearch`.*

   Cách đó dùng ANN.  
   *That method uses ANN.*

   Một lựa chọn khác là pre-filter chặt.  
   *Another option is a strict pre-filter.*

   Sau đó, bạn có thể dùng ENN với `exact:true`.  
   *You can then use ENN with `exact:true`.*

4. **`$vectorSearch` nằm ở đâu trong pipeline?**  
   ***Where does `$vectorSearch` appear in the pipeline?***

   **Bộ lọc ngưỡng nằm ở đâu?**  
   ***Where does the threshold filter appear?***

   `$vectorSearch` là stage đầu tiên.  
   *`$vectorSearch` is the first stage.*

   `$match` lọc score nằm ở stage sau.  
   *The score-filtering `$match` appears in a later stage.*

   Score được lấy qua `$meta:"vectorSearchScore"`.  
   *The score comes from `$meta:"vectorSearchScore"`.*

5. **Nên chọn ngưỡng 0.7 như thế nào?**  
   ***How should you choose the 0.7 threshold?***

   Bạn không nên cắm cứng 0.7.  
   *You should not hard-code 0.7.*

   Bạn phải đo phân bố score trên traffic thật.  
   *You must measure the score distribution on real traffic.*

   Bạn nên A/B test theo metric kinh doanh.  
   *You should run A/B tests with business metrics.*

   Ngưỡng cao ưu tiên precision.  
   *A high threshold favors precision.*

   Ngưỡng thấp ưu tiên recall.  
   *A low threshold favors recall.*

   Người dùng có thể chỉnh ngưỡng trong trường hợp phù hợp.  
   *Users can adjust the threshold when appropriate.*

6. **USE normalized ảnh hưởng thế nào đến phép tính?**  
   ***How does USE normalization affect the calculation?***

   Norm của vector gần 1.  
   *The vector norm is close to 1.*

   Cosine gần bằng dot product.  
   *Cosine approximates the dot product.*

   Bạn có thể bỏ phép chia chuẩn.  
   *You can omit the normalization division.*

   Cách này nhanh hơn một chút.  
   *This method is slightly faster.*

   Một model khác có thể không normalize.  
   *Another model may not normalize its vectors.*

   Khi chưa chắc chắn, bạn phải dùng công thức đầy đủ.  
   *When uncertain, you must use the full formula.*

   Nếu không, score có thể sai.  
   *Otherwise, the score can be wrong.*

7. **`numCandidates` ảnh hưởng thế nào?**  
   ***How does `numCandidates` affect the search?***

   Giá trị cao làm HNSW duyệt nhiều node hơn.  
   *A higher value makes HNSW visit more nodes.*

   Recall sẽ cao hơn.  
   *Recall will be higher.*

   Query cũng chậm hơn.  
   *The query will also be slower.*

   Quy tắc kinh nghiệm là 10–20 lần `limit`.  
   *The rule of thumb is 10–20 times the `limit`.*

   Pre-filter có thể yêu cầu giá trị cao hơn.  
   *A pre-filter can require a higher value.*

8. **Hãy thiết kế query path chịu 10.000 QPS.**  
   ***Design a query path for 10,000 QPS.***

   Bạn phải giữ model ấm.  
   *You must keep the model warm.*

   Bạn nên cache query embedding.  
   *You should cache query embeddings.*

   Bạn phải reuse MongoClient.  
   *You must reuse MongoClient.*

   Bạn nên dùng `$vectorSearch`.  
   *You should use `$vectorSearch`.*

   Bạn không nên dùng brute-force.  
   *You should not use brute-force.*

   Bạn nên dùng pre-filter khi có điều kiện.  
   *You should use pre-filters when available.*

   Hệ thống cần fallback keyword search.  
   *The system needs a keyword-search fallback.*

   Bạn phải monitor p99.  
   *You must monitor p99.*

   Bạn cũng phải monitor tỷ lệ zero-result.  
   *You must also monitor the zero-result rate.*

## 5.6. One-liner đắt giá
*5.6. Valuable one-liners*

- Vector search ghim câu hỏi lên bản đồ ý nghĩa.  
  *Vector search pins a query onto the semantic map.*

  Sau đó, nó tìm nearest neighbors.  
  *It then finds the nearest neighbors.*

  Ý tưởng cốt lõi chỉ có vậy.  
  *That is the entire core idea.*

- Tính cosine trong aggregation giống việc gõ cửa từng nhà.  
  *Calculating cosine in aggregation resembles knocking on every door.*

  `$vectorSearch` đi cao tốc.  
  *`$vectorSearch` takes the highway.*

  Sau đó, nó hạ xuống đúng khu vực.  
  *It then descends into the correct region.*

- Brute-force chính xác 100%.  
  *Brute-force is 100% exact.*

  Nó có độ phức tạp O(N).  
  *It has O(N) complexity.*

  Nó đẹp trong tutorial.  
  *It looks good in a tutorial.*

  Nó thất bại trong production lớn.  
  *It fails in large production systems.*

- `$vectorSearch` luôn đứng đầu pipeline.  
  *`$vectorSearch` always comes first in the pipeline.*

  Việc lọc score thuộc về stage sau.  
  *Score filtering belongs to a later stage.*

- Ngưỡng 0.7 không phải hằng số vũ trụ.  
  *The 0.7 threshold is not a universal constant.*

  Nó là núm cân bằng precision và recall.  
  *It is a knob for balancing precision and recall.*

  Bạn phải đo núm này.  
  *You must measure this knob.*

  Sau đó, bạn mới điều chỉnh nó.  
  *Only then should you tune it.*

- Ở quy mô lớn, số document chưa phải kẻ thù chính.  
  *At large scale, the document count is not the primary enemy.*

  Vấn đề chính là khả năng chứa vector trong RAM.  
  *The main issue is fitting vectors in RAM.*

  Hệ thống cần quantization.  
  *The system needs quantization.*

- Query latency bằng embed latency cộng search latency.  
  *Query latency equals embedding latency plus search latency.*

  Việc giữ model ấm giúp giảm chi phí.  
  *Keeping the model warm helps reduce cost.*

  Cache query cũng giúp giảm chi phí.  
  *Caching queries also helps reduce cost.*

---

### 📌 Ghi chú cập nhật
*📌 Update notes*

Thông tin đã được đối chiếu với MongoDB Atlas giữa 2026.  
*The information was checked against MongoDB Atlas documentation in mid-2026.*

- `$vectorSearch` phải là stage đầu tiên.  
  *`$vectorSearch` must be the first stage.*

  Các field cốt lõi gồm `index`, `path`, `queryVector`, `numCandidates` và `limit`.  
  *The core fields are `index`, `path`, `queryVector`, `numCandidates`, and `limit`.*

  Field `filter` hỗ trợ pre-filter.  
  *The `filter` field supports pre-filtering.*

  Tùy chọn `exact:true` bật ENN.  
  *The `exact:true` option enables ENN.*

  Score được lấy qua `$meta:"vectorSearchScore"`.  
  *The score is retrieved through `$meta:"vectorSearchScore"`.*

- ANN dùng graph HNSW.  
  *ANN uses an HNSW graph.*

  Tham số build-time quan trọng gồm `m`.  
  *Important build-time parameters include `m`.*

  `m` là số liên kết mỗi node.  
  *`m` is the number of links per node.*

  Giá trị quanh 32 thường phù hợp.  
  *A value around 32 is often suitable.*

  Tham số khác là `efConstruction`.  
  *Another parameter is `efConstruction`.*

  Giá trị khoảng 200 thường phù hợp cho production.  
  *A value around 200 is often suitable for production.*

  ENN dùng `exact:true`.  
  *ENN uses `exact:true`.*

  Nó cho kết quả chính xác 100%.  
  *It produces 100% exact results.*

  Nó phù hợp với tập tối đa 10.000 vector.  
  *It suits sets of up to 10,000 vectors.*

  Nó cũng phù hợp sau filter thu nhỏ.  
  *It also suits a reduced post-filter set.*

  ENN chỉ cần `limit`.  
  *ENN requires only `limit`.*

  Nó không cần `numCandidates`.  
  *It does not require `numCandidates`.*

- `numCandidates` phải lớn hơn hoặc bằng `limit`.  
  *`numCandidates` must be greater than or equal to `limit`.*

  Giá trị khoảng 20 lần `limit` thường đạt recall trên 90%.  
  *A value around 20 times the `limit` often reaches over 90% recall.*

  Pre-filter có thể yêu cầu giá trị cao hơn.  
  *A pre-filter can require a higher value.*

- Scalar quantization dùng int8.  
  *Scalar quantization uses int8.*

  Nó giảm RAM khoảng 75%.  
  *It reduces RAM usage by about 75%.*

  Binary quantization dùng int1.  
  *Binary quantization uses int1.*

  Nó giảm RAM tới khoảng 97%.  
  *It reduces RAM usage by up to about 97%.*

  Rescoring giúp bù lại độ chính xác.  
  *Rescoring helps recover accuracy.*

  Search Nodes đã đạt trạng thái GA.  
  *Search Nodes have reached GA status.*

  Chúng tách riêng search workload.  
  *They isolate the search workload.*

  Mức giảm latency có thể tới khoảng 60%.  
  *Latency reduction can reach about 60%.*

- MongoDB hỗ trợ nhiều embedding provider.  
  *MongoDB supports many embedding providers.*

  Số chiều tối đa là 8192.  
  *The maximum dimension is 8192.*

  Các ví dụ gồm OpenAI, Cohere, Voyage và Jina.  
  *Examples include OpenAI, Cohere, Voyage, and Jina.*

  USE trong bài này có 512 chiều.  
  *USE in this lesson has 512 dimensions.*

  Vector USE gần normalized.  
  *USE vectors are approximately normalized.*

  Cosine gần bằng dot product.  
  *Cosine approximates the dot product.*

- Bạn phải kiểm tra tài liệu chính thức trước production.  
  *You must check the official documentation before production.*

  Địa chỉ là `mongodb.com/docs/atlas/atlas-vector-search`.  
  *The address is `mongodb.com/docs/atlas/atlas-vector-search`.*

  API có thể thay đổi theo thời gian.  
  *The API can change over time.*

  Best practice cũng có thể thay đổi.  
  *Best practices can also change.*
