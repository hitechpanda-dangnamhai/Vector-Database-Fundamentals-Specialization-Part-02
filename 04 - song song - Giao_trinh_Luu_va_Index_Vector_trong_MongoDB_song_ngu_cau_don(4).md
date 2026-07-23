# Lưu và Index Vector trong MongoDB (TensorFlow.js + USE): Giáo trình SIÊU DỄ HIỂU
*Store and Index Vectors in MongoDB (TensorFlow.js + USE): A SUPER EASY Guide*

### Từ con số 0 đến tư duy Staff Engineer bằng Node.js
*From zero to Staff Engineer thinking with Node.js*

> Giáo trình này dùng phong cách "cầm tay chỉ việc".  
> *This guide uses a step-by-step teaching style.*

> Giáo trình giải thích tận gốc từng thuật ngữ.  
> *The guide explains every term from its foundation.*

> Mỗi thuật ngữ được giải thích ngay lần xuất hiện đầu tiên.  
> *Each term receives an explanation at its first appearance.*

> Nội dung được trình bày chậm.  
> *The content moves at a slow pace.*

> Mỗi đoạn chỉ trình bày một ý.  
> *Each paragraph presents one idea.*

> Giáo trình có các ví dụ chạy tay.  
> *The guide includes manual walkthroughs.*

> Giáo trình có code với chú thích từng dòng.  
> *The guide includes code with line-by-line comments.*

> Bạn có thể gặp một từ tiếng Anh lạ.  
> *You may encounter an unfamiliar English term.*

> Bạn không cần lo lắng.  
> *You do not need to worry.*

> Từ đó sẽ được giải thích ngay tại chỗ.  
> *The term will receive an immediate explanation.*

> Bạn không cần kiến thức trước.  
> *You need no prior knowledge.*

> Tôi đánh dấu kiến thức ngoài bài gốc bằng 🧩 **[Ngoài bài gốc]**.  
> *I mark extra knowledge with 🧩 **[Outside the original lesson]**.*

> Dấu này giúp bạn phân biệt nội dung bổ sung.  
> *This marker helps you identify added material.*

---

# Phần 0: 🗺️ Bản đồ bài học (Overview)
*Part 0: 🗺️ Lesson map (Overview)*

## Một câu tóm tắt siêu đơn giản
*One super simple summary*

Bài này dạy bạn cách biến một câu chữ thành một dãy số.  
*This lesson teaches you to turn text into a number sequence.*

Mô tả sản phẩm là một ví dụ.  
*A product description is one example.*

Bạn sẽ cất dãy số đó trong database — cơ sở dữ liệu MongoDB.  
*You will store this number sequence in the MongoDB database.*

Máy tính có thể dùng dãy số này sau đó.  
*A computer can use this number sequence later.*

Máy tính sẽ tìm các thứ giống nhau về ý nghĩa.  
*The computer will find items with similar meanings.*

Bạn có thể chưa hiểu vài từ trong câu trên.  
*You may not understand some terms in the sentence above.*

Các ví dụ là "dãy số", "MongoDB", "giống nhau về ý nghĩa".  
*Examples include "number sequence," "MongoDB," and "similar in meaning."*

Điều đó hoàn toàn bình thường.  
*This situation is completely normal.*

Phần 1 giải thích từng từ thật chậm.  
*Part 1 explains every term slowly.*

Bạn hãy tiếp tục đọc.  
*Please keep reading.*

## Vài từ trong câu trên
*A few terms from the sentence above*

**MongoDB** được đọc là "mông-gô-đi-bi".  
***MongoDB** is pronounced "mon-go-dee-bee."*

MongoDB là một database — cơ sở dữ liệu.  
*MongoDB is a database.*

Database là một kho phần mềm.  
*A database is a software storage system.*

Kho này dùng để cất dữ liệu.  
*This storage system keeps data.*

Kho này cũng lấy dữ liệu ra khi cần.  
*This storage system also retrieves data on demand.*

Bạn có thể hình dung một tủ hồ sơ khổng lồ.  
*You can imagine a huge filing cabinet.*

Tủ hồ sơ này nằm trên máy tính.  
*This filing cabinet exists on a computer.*

Một app mua hàng có thể nhớ giỏ hàng của bạn.  
*A shopping app can remember your cart.*

Thông tin giỏ hàng nằm trong một database.  
*The cart information lives in a database.*

**Dãy số** là cách nói dân dã của vector — dãy số có thứ tự.  
***Number sequence** is an informal description of a vector.*

Vector được đọc là "véc-tơ".  
*Vector is pronounced "vek-tor."*

Trong bài này, vector là một danh sách nhiều con số.  
*In this lesson, a vector is a list of many numbers.*

Các con số nằm cạnh nhau theo thứ tự.  
*The numbers appear next to each other in order.*

Ví dụ là `[0.03, -0.08, 0.04]`.  
*One example is `[0.03, -0.08, 0.04]`.*

Phần 1 sẽ giải thích vector rất sâu.  
*Part 1 will explain vectors in depth.*

Cụm **"giống nhau về ý nghĩa"** là mục tiêu của bài.  
*The phrase **"similar in meaning"** describes the lesson goal.*

Máy tính bình thường chỉ so sánh mặt chữ.  
*A normal computer compares surface text.*

Máy tính kiểm tra các chữ trùng nhau.  
*The computer checks for matching words.*

Vector giúp máy so sánh ý nghĩa.  
*A vector helps the computer compare meaning.*

Vector giúp máy đo độ gần về ý.  
*A vector helps the computer measure semantic closeness.*

"Áo len ấm" không trùng chữ với "áo giữ nhiệt mùa đông".  
*"Áo len ấm" shares no words with "áo giữ nhiệt mùa đông."*

Hai cụm này có ý nghĩa rất gần nhau.  
*These two phrases have very similar meanings.*

Vector giúp máy nhận ra sự gần nhau đó.  
*A vector helps the computer recognize this similarity.*

## Sau khi học xong, bạn sẽ làm được
*What you will be able to do*

Bạn sẽ kể đúng các ứng dụng của vector search — tìm kiếm vector.  
*You will correctly name applications of vector search.*

Các ứng dụng gồm gợi ý phim, tìm sản phẩm, chatbot.  
*The applications include movie recommendations, product search, and chatbots.*

Bạn sẽ hiểu lý do mỗi ứng dụng cần vector.  
*You will understand each application’s need for vectors.*

Bạn sẽ hiểu hạn chế của tìm kiếm thường.  
*You will understand the limits of regular search.*

Bạn sẽ tự viết một chương trình Node.js.  
*You will write a Node.js program yourself.*

Chương trình sẽ đọc mô tả sản phẩm.  
*The program will read product descriptions.*

Chương trình sẽ sinh vector.  
*The program will generate vectors.*

Chương trình sẽ ghép vector vào dữ liệu.  
*The program will attach vectors to data.*

Chương trình sẽ lưu dữ liệu vào MongoDB.  
*The program will store the data in MongoDB.*

Chương trình sẽ chạy thật.  
*The program will actually run.*

Bạn sẽ tránh được 3 cái bẫy phổ biến.  
*You will avoid three common traps.*

Các bẫy này thường gây lỗi cho người mới.  
*These traps often cause errors for beginners.*

Các bẫy liên quan đến TensorFlow.js.  
*The traps involve TensorFlow.js.*

Giáo trình sẽ trình bày từng cái bẫy.  
*The guide will present every trap.*

Bạn sẽ nối phần "lưu" với phần "tìm kiếm".  
*You will connect the storage part to the search part.*

Bạn sẽ có một quy trình hoàn chỉnh.  
*You will have a complete process.*

Bạn sẽ không dừng ở nửa đường.  
*You will not stop halfway.*

Video gốc chỉ dừng ở nửa đường.  
*The original video stops halfway.*

Ở tầng cao nhất, bạn sẽ suy nghĩ như một Staff Engineer.  
*At the highest level, you will think like a Staff Engineer.*

Bạn sẽ xét quy mô hàng triệu sản phẩm.  
*You will consider a scale of millions of products.*

Bạn sẽ tính chi phí.  
*You will calculate cost.*

Bạn sẽ tìm các điểm hỏng.  
*You will identify failure points.*

Bạn sẽ giải thích hệ thống cho một người sếp không rành kỹ thuật.  
*You will explain the system to a nontechnical manager.*

> **Staff Engineer — kỹ sư cấp Staff** là gì?  
> *What is a **Staff Engineer**?*

> Đây là một cấp bậc kỹ sư phần mềm.  
> *This is a software engineering level.*

> Cấp bậc này cao hơn Senior.  
> *This level ranks above Senior.*

> Senior là một kỹ sư giàu kinh nghiệm.  
> *A Senior is an experienced engineer.*

> Staff phải viết code giỏi.  
> *A Staff Engineer must write code well.*

> Staff cũng phải nghĩ về toàn bộ hệ thống lớn.  
> *A Staff Engineer must also think about the whole large system.*

> Staff phải nghĩ về chi phí.  
> *A Staff Engineer must think about cost.*

> Staff phải nghĩ về các đánh đổi.  
> *A Staff Engineer must think about trade-offs.*

> Staff phải nghĩ về ảnh hưởng tới cả đội.  
> *A Staff Engineer must think about team-wide impact.*

> Cụm "ở tầm staff" sẽ xuất hiện xuyên suốt giáo trình.  
> *The phrase "at staff level" appears throughout the guide.*

> Cụm này chỉ một yêu cầu bắt buộc ở cấp Staff.  
> *This phrase marks a required concern at Staff level.*

## Mạch kiến thức: đi từ dễ tới khó
*Knowledge path: from easy to hard*

- 🟢 **Basic (Nền tảng):** Bạn sẽ hiểu ý nghĩa của "lưu vector".  
  *🟢 **Basic:** You will understand the meaning of "vector storage."*

- Bạn sẽ thấy các ứng dụng đời thực.  
  *You will see real-world applications.*

- Bạn sẽ biết vector chỉ là một field trong dữ liệu.  
  *You will learn that a vector is just a data field.*

- Bạn sẽ xem một ví dụ lưu tối giản.  
  *You will see a minimal storage example.*

- 🟡 **Intermediate (Vận dụng):** Bạn sẽ ráp ba công cụ.  
  *🟡 **Intermediate:** You will assemble three tools.*

- Ba công cụ là TensorFlow.js, USE, MongoClient.  
  *The three tools are TensorFlow.js, USE, and MongoClient.*

- Bạn sẽ tạo một chương trình hoàn chỉnh.  
  *You will create a complete program.*

- Bạn sẽ tạo index — chỉ mục.  
  *You will create an index.*

- Bạn sẽ thực hiện tìm kiếm.  
  *You will perform searches.*

- Bạn sẽ học các lỗi thường gặp.  
  *You will learn common errors.*

- 🔴 **Advanced (Chuyên sâu):** Bạn sẽ nhìn xuống dưới nắp capo.  
  *🔴 **Advanced:** You will look under the hood.*

- Bạn sẽ hiểu cách MongoDB cất mảng số.  
  *You will understand MongoDB number-array storage.*

- Bạn sẽ hiểu lý do dùng cosine.  
  *You will understand the reason for cosine.*

- Bạn sẽ hiểu cái bẫy bộ nhớ của tensor.  
  *You will understand the tensor memory trap.*

- Bạn sẽ hiểu độ phức tạp Big-O.  
  *You will understand Big-O complexity.*

- Bạn sẽ hiểu các trường hợp biên.  
  *You will understand edge cases.*

- 🟣 **Staff level:** Bạn sẽ xét hàng triệu bản ghi.  
  *🟣 **Staff level:** You will consider millions of records.*

- Bạn cũng sẽ xét hàng tỷ bản ghi.  
  *You will also consider billions of records.*

- Bạn sẽ chọn model.  
  *You will choose a model.*

- Bạn sẽ phân tích chi phí.  
  *You will analyze cost.*

- Bạn sẽ phân tích độ trễ.  
  *You will analyze latency.*

- Bạn sẽ phân tích cách hệ thống hỏng.  
  *You will analyze system failure modes.*

- Bạn sẽ xem một câu hỏi phỏng vấn thiết kế hệ thống.  
  *You will see a system design interview question.*

- 🎯 **Cheatsheet phỏng vấn:** Bạn sẽ ôn nhanh trước phỏng vấn.  
  *🎯 **Interview cheatsheet:** You will review quickly before an interview.*

Mỗi tầng dựa trên tầng trước.  
*Each level builds on the previous level.*

Bạn không nên nhảy cóc.  
*You should not skip levels.*

Bạn có thể quên một từ ở tầng sau.  
*You may forget a term at a later level.*

Từ đó chắc chắn đã được giải thích ở tầng trước.  
*The term already has an explanation at an earlier level.*

---

# Phần 1: 🟢 BASIC (Nền tảng)
*Part 1: 🟢 BASIC (Foundation)*

> Đây là phần chậm nhất.  
> *This is the slowest section.*

> Đây cũng là phần dài nhất.  
> *This is also the longest section.*

> Mục tiêu là loại bỏ mọi từ gây hoang mang.  
> *The goal is to remove every confusing term.*

## 1.1. Bắt đầu từ NỖI ĐAU: Tại sao tìm kiếm thường lại "ngu"?
*1.1. Start with the PAIN: Why is regular search "dumb"?*

Bạn hãy cảm nhận vấn đề trước.  
*Please feel the problem first.*

Bạn chưa cần học giải pháp ngay.  
*You do not need the solution yet.*

Đây là nguyên tắc số một của giáo trình.  
*This is the guide’s first principle.*

Bạn cần thấy nỗi đau trước.  
*You need to see the pain first.*

Sau đó bạn mới thấy liều thuốc.  
*You will see the remedy afterward.*

Hãy tưởng tượng bạn làm cho một shop quần áo online.  
*Imagine your work at an online clothing shop.*

Khách nhập một câu vào ô tìm kiếm.  
*A customer enters a phrase in the search box.*

Câu đó là **"áo nhẹ mặc đi làm hằng ngày"**.  
*The phrase is **"áo nhẹ mặc đi làm hằng ngày."***

Kho của bạn có một chiếc áo phù hợp.  
*Your inventory contains a suitable shirt.*

Mô tả của chiếc áo dùng tiếng Anh.  
*The shirt description uses English.*

Mô tả là **"a basic cotton T-shirt for everyday wear"**.  
*The description is **"a basic cotton T-shirt for everyday wear."***

Câu này nghĩa là một chiếc áo thun cotton cơ bản.  
*This sentence describes a basic cotton T-shirt.*

Chiếc áo phù hợp cho việc mặc thường ngày.  
*The shirt suits everyday wear.*

Cách tìm kiếm truyền thống có tên keyword search — tìm kiếm từ khóa.  
*Traditional search is called keyword search.*

Keyword search sẽ bỏ sót chiếc áo này.  
*Keyword search will miss this shirt.*

Tại sao điều đó xảy ra?  
*Why does this happen?*

> **Keyword search — tìm kiếm từ khóa** là một kiểu tìm kiếm.  
> ***Keyword search** is a type of search.*

> Máy tính so chữ trong câu tìm với dữ liệu.  
> *The computer compares query words with stored data.*

> Máy chỉ kiểm tra sự xuất hiện giống hệt.  
> *The computer checks only exact appearances.*

> Máy giống một người soát vé.  
> *The computer resembles a ticket inspector.*

> Người này chỉ biết đối chiếu từng chữ cái.  
> *This person only compares individual letters.*

> Người này không hiểu nghĩa.  
> *This person does not understand meaning.*

Câu khách nhập là "áo nhẹ mặc đi làm".  
*The customer query is "áo nhẹ mặc đi làm."*

Mô tả sản phẩm là "basic cotton T-shirt".  
*The product description is "basic cotton T-shirt."*

Hai câu không có từ nào trùng nhau.  
*The two phrases share no words.*

Một câu dùng tiếng Việt.  
*One phrase uses Vietnamese.*

Một câu dùng tiếng Anh.  
*One phrase uses English.*

Hai câu dùng các từ rất khác nhau.  
*The two phrases use very different words.*

Keyword search thấy kết quả "không trùng chữ".  
*Keyword search sees a "no matching words" result.*

Keyword search kết luận "không liên quan".  
*Keyword search concludes "not relevant."*

Keyword search giấu mất chiếc áo.  
*Keyword search hides the shirt.*

Khách cảm thấy bực.  
*The customer feels frustrated.*

Khách rời khỏi shop.  
*The customer leaves the shop.*

Bạn mất một đơn hàng.  
*You lose a sale.*

Con người hiểu hai câu nói về cùng một thứ.  
*A human understands the shared subject of both phrases.*

Thứ đó là một chiếc áo nhẹ.  
*That subject is a light shirt.*

Chiếc áo mang lại sự thoải mái.  
*The shirt provides comfort.*

Chiếc áo phù hợp cho việc mặc hằng ngày.  
*The shirt suits daily wear.*

Vấn đề là dạy máy tính khả năng hiểu ý.  
*The problem is teaching semantic understanding to a computer.*

Đó là nỗi đau của tìm kiếm thường.  
*This is the pain of regular search.*

Vector search — tìm kiếm vector sinh ra để chữa nỗi đau đó.  
*Vector search exists to solve this pain.*

> **Vector search — tìm kiếm vector** so sánh theo ý nghĩa.  
> ***Vector search** compares meaning.*

> Vector search không so sánh theo mặt chữ.  
> *Vector search does not compare surface text.*

> Nó biến mỗi câu chữ thành một dãy số.  
> *It turns each text phrase into a number sequence.*

> Dãy số đó là một vector.  
> *This number sequence is a vector.*

> Vector đại diện cho ý nghĩa.  
> *The vector represents meaning.*

> Hệ thống tìm các vector gần nhau.  
> *The system finds nearby vectors.*

> Sự gần nhau về số biểu thị sự gần nhau về ý.  
> *Numerical closeness represents semantic closeness.*

Vector search còn có tên semantic search — tìm kiếm ngữ nghĩa.  
*Vector search is also called semantic search.*

Semantic có nghĩa là thuộc về ngữ nghĩa.  
*Semantic means related to meaning.*

Semantic liên quan tới nghĩa của chữ.  
*Semantic concerns the meaning of words.*

Semantic search có nghĩa là tìm kiếm theo nghĩa.  
*Semantic search means search by meaning.*

Bạn sẽ gặp hai tên này nhiều lần.  
*You will encounter both names many times.*

Hai tên này chỉ cùng một khái niệm.  
*Both names refer to the same concept.*

## 1.2. Liều thuốc: Biến câu chữ thành một dãy số (embedding)
*1.2. The remedy: Turn text into a number sequence (embedding)*

Phép màu có một cốt lõi.  
*The magic has one core idea.*

Hệ thống biến câu chữ thành một dãy số.  
*The system turns text into a number sequence.*

Các câu giống nghĩa tạo ra các dãy số gần nhau.  
*Semantically similar sentences produce nearby number sequences.*

Dãy số đó có tên embedding — vector biểu diễn ý nghĩa.  
*This number sequence is called an embedding.*

> **Embedding — vector biểu diễn ý nghĩa** nghe rất trừu tượng.  
> ***Embedding** sounds very abstract.*

> Bạn không cần cố dịch thuật ngữ này.  
> *You do not need to force a literal translation.*

> Trong bài này, embedding chỉ là một vector.  
> *In this lesson, an embedding is simply a vector.*

> Vector này đại diện cho ý nghĩa của một thứ.  
> *This vector represents the meaning of something.*

> Thứ đó có thể là một câu.  
> *The thing can be a sentence.*

> Thứ đó có thể là một tấm ảnh.  
> *The thing can be an image.*

> Thứ đó có thể là một sản phẩm.  
> *The thing can be a product.*

> Tên "nhúng" mô tả một hành động.  
> *The name "embedding" describes an action.*

> Ta nhúng ý nghĩa của câu chữ vào một không gian toàn số.  
> *We embed textual meaning into a numerical space.*

Hãy xem một ví dụ cụ thể.  
*Consider a concrete example.*

Ví dụ này giúp bạn hình dung.  
*This example helps your understanding.*

Model — mô hình sẽ được giải thích ngay bên dưới.  
*The model will receive an explanation below.*

Model có thể nhận câu **"a basic cotton T-shirt for everyday wear"**.  
*A model can receive **"a basic cotton T-shirt for everyday wear."***

Model biến câu đó thành một embedding.  
*The model turns the sentence into an embedding.*

Embedding có dạng như sau.  
*The embedding looks like this.*

```
[-0.004, -0.089, 0.037, 0.012, ..., 0.056]
```

Dãy này thực tế có **512 con số**.  
*This sequence actually contains **512 numbers**.*

Ví dụ đã rút gọn phần hiển thị.  
*The example shortens the display.*

Cách này giúp màn hình bớt rối.  
*This approach reduces visual clutter.*

Bạn không cần hiểu ý nghĩa của từng con số.  
*You do not need to understand each individual number.*

Không ai đọc được câu "0.037 nghĩa là hơi cotton".  
*Nobody can read "0.037 means slightly cotton."*

Các số riêng lẻ vô nghĩa với con người.  
*Individual numbers have no meaning for humans.*

Các số có ý nghĩa với máy.  
*The numbers have meaning for the computer.*

Model đã được huấn luyện cho một mục tiêu.  
*The model received training for one objective.*

Các câu cùng ý sẽ tạo ra các dãy số gần nhau.  
*Sentences with similar meanings produce nearby number sequences.*

> **512 chiều — 512 dimensions** nghĩa là gì?  
> *What does **512 dimensions** mean?*

> Dimension — chiều chỉ số lượng con số trong dãy.  
> *A dimension indicates the number count in the sequence.*

> Một vector 512 chiều có 512 con số.  
> *A 512-dimensional vector contains 512 numbers.*

> Bạn không nên liên tưởng tới không gian 3D trong phim.  
> *You should not imagine cinematic 3D space.*

> Trong bài này, chiều chỉ số lượng ô số.  
> *In this lesson, dimension means the number of numeric slots.*

> Nhiều chiều tạo thêm chỗ cho model.  
> *More dimensions create more space for the model.*

> Model dùng chỗ đó để ghi sắc thái ý nghĩa.  
> *The model uses this space for semantic nuances.*

> Nhiều chiều cũng làm tăng dung lượng lưu.  
> *More dimensions also increase storage usage.*

> Tầng cao hơn sẽ phân tích đánh đổi này.  
> *A later level will analyze this trade-off.*

## 1.3. Analogy: Tấm nhãn tọa độ trên món hàng
*1.3. Analogy: A coordinate label on each item*

Analogy — phép ví von tốt nhất dùng một tấm nhãn tọa độ.  
*The best analogy uses a coordinate label.*

Phép ví von này giải thích embedding.  
*This analogy explains an embedding.*

Bạn hãy dựng đầy đủ hình ảnh này.  
*Please build this full mental image.*

Bạn không nên bỏ nửa chừng.  
*You should not stop halfway.*

Hãy tưởng tượng một kho hàng khổng lồ.  
*Imagine a huge warehouse.*

Mỗi món hàng có một tấm nhãn tọa độ.  
*Each item has a coordinate label.*

Bạn dán tấm nhãn lên món hàng.  
*You attach the label to the item.*

Tấm nhãn giống một tọa độ GPS.  
*The label resembles a GPS coordinate.*

Tọa độ GPS ghi vĩ độ.  
*A GPS coordinate records latitude.*

Tọa độ GPS cũng ghi kinh độ.  
*A GPS coordinate also records longitude.*

Tấm nhãn trong bài không chỉ có 2 con số.  
*The label in this lesson does not contain only two numbers.*

Tấm nhãn ghi **512 con số**.  
*The label contains **512 numbers**.*

Các số là tọa độ trên một bản đồ ý nghĩa.  
*The numbers are coordinates on a meaning map.*

Bản đồ ý nghĩa có 512 chiều.  
*The meaning map has 512 dimensions.*

Các món giống nghĩa nằm gần nhau trên bản đồ.  
*Semantically similar items stay near each other on the map.*

Áo thun basic nằm gần áo thun cotton.  
*A basic T-shirt stays near a cotton T-shirt.*

Hai món giống hai ngôi nhà cùng khu phố.  
*The two items resemble homes in one neighborhood.*

"Giày chạy bộ" nằm ở một khu xa hơn.  
*"Running shoes" sit in a more distant area.*

Ý nghĩa của giày chạy bộ rất khác.  
*The meaning of running shoes is very different.*

Bây giờ khách hỏi "áo nhẹ mặc hằng ngày".  
*Now a customer asks for "áo nhẹ mặc hằng ngày."*

Bạn cũng tạo một tấm nhãn cho câu hỏi.  
*You also create a label for the query.*

Bạn biến câu hỏi thành vector.  
*You turn the query into a vector.*

Việc tìm kiếm trở nên đơn giản.  
*The search becomes simple.*

Bạn xem các món có tọa độ gần câu hỏi nhất.  
*You inspect items with coordinates nearest to the query.*

Các món đó có ý nghĩa gần câu hỏi nhất.  
*Those items have meanings closest to the query.*

Bạn không cần mở từng thùng.  
*You do not need to open every box.*

Bạn không cần đọc từng mô tả.  
*You do not need to read every description.*

Bạn chỉ cần so các tấm nhãn tọa độ.  
*You only need to compare coordinate labels.*

Phép ví von này khớp với kỹ thuật.  
*This analogy matches the technology.*

Tấm nhãn tọa độ là vector embedding.  
*The coordinate label is a vector embedding.*

Bản đồ ý nghĩa là không gian vector.  
*The meaning map is vector space.*

Hai món gần nhau có hai vector gần nhau.  
*Two nearby items have two nearby vectors.*

Hai vector gần nhau có khoảng cách nhỏ.  
*Two nearby vectors have a small distance.*

Khoảng cách nhỏ biểu thị ý nghĩa gần nhau.  
*A small distance represents semantic similarity.*

Bạn hãy nhớ hình ảnh này.  
*Please remember this image.*

Toàn bộ bài học xoay quanh hình ảnh đó.  
*The entire lesson revolves around this image.*

## 1.4. "Store and index vector" nghĩa là gì?
*1.4. What does "store and index vector" mean?*

Bây giờ ta quay lại tên bài.  
*Now we return to the lesson title.*

Tên bài là **"Storing and Indexing Vectors in MongoDB"**.  
*The title is **"Storing and Indexing Vectors in MongoDB."***

Tên này nghĩa là lưu vector trong MongoDB.  
*This title means storing vectors in MongoDB.*

Tên này cũng nghĩa là đánh index cho vector.  
*This title also means indexing vectors.*

Ta sẽ phân tích từng từ.  
*We will analyze every term.*

**Store — lưu trữ** nghĩa là ghi vector vào kho dữ liệu.  
***Store** means writing a vector into data storage.*

Vector sẽ tồn tại lâu dài.  
*The vector will persist for a long time.*

Vector không mất sau khi chương trình tắt.  
*The vector does not disappear after program shutdown.*

Đây là trọng tâm chính của bài.  
*This is the lesson’s main focus.*

**Index — chỉ mục** giống mục lục cuối sách.  
***Index** resembles the index at the back of a book.*

Index là một cấu trúc phụ.  
*An index is an auxiliary structure.*

Cấu trúc này giúp tìm nhanh.  
*This structure enables fast search.*

Mục lục giúp bạn đến thẳng trang cần tìm.  
*A book index takes you directly to a desired page.*

Bạn không cần lật từng trang.  
*You do not need to scan every page.*

Phần 2 sẽ tạo index.  
*Part 2 will create an index.*

MongoDB có một điểm dễ chịu.  
*MongoDB has one pleasant feature.*

Vector nằm ngay trong dữ liệu sản phẩm.  
*The vector sits directly inside product data.*

Vector giống một field — trường dữ liệu bình thường.  
*The vector behaves like a normal field.*

Bạn không cần một kho vector riêng.  
*You do not need a separate vector store.*

Bạn cần biết ba từ vựng cốt lõi của MongoDB.  
*You need three core MongoDB terms.*

Ba từ này giúp bạn hiểu câu trên.  
*These terms help you understand the statement above.*

Ta sẽ giải thích chúng ngay.  
*We will explain them now.*

> **Document — bản ghi dữ liệu** trong MongoDB giống một object JavaScript.  
> *A MongoDB **document** resembles a JavaScript object.*

> Document cũng giống một dòng trong bảng Excel.  
> *A document also resembles a row in an Excel sheet.*

> Một document có thể chứa toàn bộ thông tin của một chiếc áo.  
> *A document can contain all information about one shirt.*

> Thông tin có thể gồm tên, giá, màu.  
> *The information can include name, price, and color.*

> **Field — trường dữ liệu** là một thuộc tính trong document.  
> *A **field** is an attribute inside a document.*

> Field là một cặp "tên: giá trị".  
> *A field is a "name: value" pair.*

> `name: "T-shirt"` là một field.  
> *`name: "T-shirt"` is one field.*

> `price: 19.99` là một field khác.  
> *`price: 19.99` is another field.*

> Bạn có thể hình dung field như một cột Excel.  
> *You can imagine a field as an Excel column.*

> **Collection — bộ sưu tập document** là một nhóm document cùng loại.  
> *A **collection** is a group of documents of one type.*

> Collection giống một bảng có nhiều dòng.  
> *A collection resembles a table with many rows.*

> Collection `products` chứa các document sản phẩm.  
> *The `products` collection contains product documents.*

Ba từ trên giúp bạn đọc sơ đồ sau.  
*The three terms help you read the following diagram.*

Một document sản phẩm có dạng như dưới đây.  
*A product document has the following form.*

Vector là field `embedding`.  
*The vector is the `embedding` field.*

Field này nằm cạnh các field khác.  
*This field sits beside other fields.*

```json
{
  "name": "T-shirt",
  "price": 19.99,
  "category": "Tops",
  "embedding": [0.031, -0.088, 0.045]
}
```

Vector thật có 512 số.  
*The real vector contains 512 numbers.*

Ví dụ chỉ hiển thị 3 số.  
*The example displays only three numbers.*

Không có bảng vector riêng.  
*There is no separate vector table.*

Không có vector database tách biệt.  
*There is no separate vector database.*

Vector nằm cùng document với `name`.  
*The vector lives in the same document as `name`.*

Vector cũng nằm cùng document với `price`.  
*The vector also lives in the same document as `price`.*

Đây là một ưu điểm lớn của MongoDB.  
*This is a major MongoDB advantage.*

Tầng cao hơn sẽ khai thác ưu điểm này.  
*A later level will use this advantage.*

## 1.5. Ứng dụng thực tế: Vector search xuất hiện khắp nơi
*1.5. Real-world applications: Vector search appears everywhere*

Phần này trả lời câu hỏi "học cái này để làm gì".  
*This section answers "Why should I learn this?"*

Vector search không phải một trò chơi học thuật.  
*Vector search is not an academic toy.*

Vector search là nền tảng của nhiều sản phẩm hằng ngày.  
*Vector search is a foundation of many everyday products.*

Netflix có thể gợi ý phim hợp gu.  
*Netflix can recommend suitable movies.*

Spotify có thể gợi ý nhạc hợp gu.  
*Spotify can recommend suitable music.*

Vector nằm phía sau các gợi ý này.  
*Vectors sit behind these recommendations.*

Hệ thống biến sở thích của bạn thành một vector.  
*The system turns your preferences into a vector.*

Hệ thống cũng biến đặc trưng phim thành vector.  
*The system also turns movie features into vectors.*

Sau đó hệ thống tìm phim có vector gần sở thích của bạn.  
*The system then finds movies near your preference vector.*

Ứng dụng này có tên recommendation — gợi ý.  
*This application is called recommendation.*

Tầng staff sẽ phân tích ứng dụng này kỹ hơn.  
*The staff level will analyze this application more deeply.*

Bài giảng xem đây là ứng dụng số một.  
*The lesson treats this as the primary application.*

Bạn có thể nhập một mô tả mơ hồ vào shop online.  
*You can enter a vague description into an online shop.*

Shop vẫn có thể trả đúng món.  
*The shop can still return the correct item.*

Ứng dụng này có tên e-commerce product search — tìm sản phẩm thương mại điện tử.  
*This application is called e-commerce product search.*

Đây là nỗi đau "áo nhẹ mặc hằng ngày".  
*This is the "áo nhẹ mặc hằng ngày" pain.*

Ta đã bàn về nỗi đau này ở đầu bài.  
*We discussed this pain at the beginning.*

E-commerce có nghĩa là thương mại điện tử.  
*E-commerce means electronic commerce.*

Thương mại điện tử là mua bán online.  
*Electronic commerce is online buying and selling.*

Một nền tảng học tập có thể tìm bài viết theo ý nghĩa.  
*A learning platform can find articles by meaning.*

Một kho tài liệu cũng có thể làm việc đó.  
*A document repository can do the same.*

Hệ thống không cần tìm theo từ khóa.  
*The system does not need keyword matching.*

Ứng dụng này có tên content search and retrieval.  
*This application is called content search and retrieval.*

Retrieval — truy xuất có nghĩa là lấy lại.  
*Retrieval means getting something back.*

Trong bài này, retrieval là lấy tài liệu liên quan.  
*In this lesson, retrieval means fetching relevant documents.*

Một kho ảnh có thể tìm các ảnh trông giống nhau.  
*An image repository can find visually similar images.*

Các ảnh có thể không có chú thích chữ.  
*The images may have no text captions.*

Ứng dụng này có tên image and video search.  
*This application is called image and video search.*

Ảnh cũng có thể biến thành vector.  
*An image can also become a vector.*

Một chatbot có thể hiểu câu hỏi lộn xộn.  
*A chatbot can understand a messy question.*

Chatbot là một trợ lý ảo trả lời bằng chữ.  
*A chatbot is a text-based virtual assistant.*

Chatbot có thể lấy đúng đoạn tài liệu.  
*A chatbot can retrieve the correct passage.*

Chatbot dùng đoạn đó để trả lời.  
*A chatbot uses the passage for its answer.*

Vector nằm phía sau quá trình này.  
*Vectors sit behind this process.*

Kỹ thuật kết hợp này có tên RAG.  
*This combined technique is called RAG.*

RAG tìm tài liệu liên quan trước.  
*RAG finds relevant documents first.*

RAG đưa tài liệu cho AI sau.  
*RAG gives the documents to the AI afterward.*

> **RAG — sinh câu trả lời có bổ trợ bằng truy xuất** là một kỹ thuật.  
> ***RAG** is a technique.*

> RAG là viết tắt của *Retrieval-Augmented Generation*.  
> *RAG stands for *Retrieval-Augmented Generation*.*

> Trước tiên, vector search tìm các đoạn liên quan.  
> *First, vector search finds relevant passages.*

> Các đoạn liên quan khớp với câu hỏi.  
> *The relevant passages match the question.*

> Sau đó hệ thống đưa các đoạn cho AI.  
> *The system then gives the passages to the AI.*

> AI đọc các đoạn đó.  
> *The AI reads those passages.*

> AI trả lời dựa trên tài liệu thật.  
> *The AI answers from real documents.*

> AI giảm việc "chém gió".  
> *The AI reduces unsupported invention.*

> Bạn chỉ cần nhớ một công thức.  
> *You only need to remember one formula.*

> RAG có nghĩa là tìm-liên-quan-rồi-mới-trả-lời.  
> *RAG means retrieve-relevant-content-before-answering.*

> Bài này không đi sâu vào RAG.  
> *This lesson does not cover RAG deeply.*

Các ứng dụng trên có một điểm chung.  
*The applications above share one trait.*

Chúng đều xử lý unstructured data — dữ liệu phi cấu trúc.  
*They all process unstructured data.*

> **Unstructured data — dữ liệu phi cấu trúc** không có khuôn dạng bảng rõ ràng.  
> ***Unstructured data** has no clear tabular format.*

> Một đoạn văn tự do là dữ liệu phi cấu trúc.  
> *A free-form paragraph is unstructured data.*

> Một tấm ảnh là dữ liệu phi cấu trúc.  
> *An image is unstructured data.*

> Một đoạn video là dữ liệu phi cấu trúc.  
> *A video is unstructured data.*

> Hành vi bấm chuột cũng là dữ liệu phi cấu trúc.  
> *Click behavior is also unstructured data.*

> Dữ liệu có cấu trúc có khuôn dạng rõ ràng.  
> *Structured data has a clear format.*

> Bảng "tên | tuổi | lương" là một ví dụ.  
> *The "name | age | salary" table is one example.*

> Keyword search gặp khó với dữ liệu phi cấu trúc.  
> *Keyword search struggles with unstructured data.*

> Dữ liệu này không có cột rõ ràng để so khớp.  
> *This data has no clear column for matching.*

> Vector search có thể hiểu ý.  
> *Vector search can understand meaning.*

> Vector search xử lý được dữ liệu này.  
> *Vector search can process this data.*

Bảng sau giúp bạn ôn lại nhanh.  
*The following table supports quick review.*

Phần giải thích "tại sao" vẫn quan trọng hơn.  
*The earlier "why" explanation remains more important.*

Bảng chỉ dùng để tra nhanh.  
*The table serves only as a quick reference.*

| Ứng dụng / Application | Vector giúp gì / Vector role | Ví dụ đời thực / Real-world example |
|---|---|---|
| Media recommendation / Gợi ý nội dung | Biến sở thích và nội dung thành vector. Gợi ý thứ gần gu. / Turn preferences and content into vectors. Recommend nearby items. | Netflix, Spotify gợi ý / Netflix and Spotify recommendations |
| E-commerce product search / Tìm sản phẩm thương mại điện tử | Tìm theo mô tả hoặc ảnh. Không cần trùng từ. / Search by description or image. Exact words are unnecessary. | "áo nhẹ mặc hằng ngày" → ra đúng / "áo nhẹ mặc hằng ngày" → correct result |
| Content search and retrieval / Tìm và truy xuất nội dung | Tìm tài liệu theo ý nghĩa. / Find documents by meaning. | Kho tri thức, nền tảng học tập / Knowledge bases, learning platforms |
| Image and video search / Tìm ảnh và video | Tìm nội dung giống nhau khi thiếu chú thích. / Find similar content without captions. | Kho ảnh, kiểm duyệt nội dung / Image repositories, content moderation |
| Chatbot hoặc virtual assistant / Chatbot or virtual assistant | Hiểu ý câu hỏi. Lấy đúng câu trả lời. / Understand query meaning. Retrieve the right answer. | Trợ lý ảo dùng RAG / RAG-based virtual assistant |

## 1.6. Ví dụ chạy tay: Từ mô tả đến vector rồi document
*1.6. Manual walkthrough: From description to vector to document*

Bây giờ ta sẽ "chạy tay".  
*Now we will perform a manual walkthrough.*

Ta sẽ làm thủ công từng bước.  
*We will perform every step manually.*

Ta sẽ dùng dữ liệu thật.  
*We will use real data.*

Bạn sẽ nhìn thấy dữ liệu biến đổi.  
*You will see the data change.*

Bạn sẽ không chỉ nghe giải thích.  
*You will not only hear an explanation.*

**Bước 1:** Ta có một mô tả sản phẩm.  
***Step 1:** We have a product description.*

Mô tả là một câu chữ bình thường.  
*The description is ordinary text.*

```
"a basic cotton T-shirt for everyday wear"
```

**Bước 2:** Ta đưa câu này cho một model.  
***Step 2:** We give this sentence to a model.*

Model tạo ra một vector.  
*The model produces a vector.*

Model trong ví dụ là USE.  
*The model in this example is USE.*

Mục 1.7 sẽ giải thích USE.  
*Section 1.7 will explain USE.*

Kết quả là một dãy 512 số.  
*The result is a sequence of 512 numbers.*

Ta chỉ nhìn 5 số đầu.  
*We inspect only the first five numbers.*

Cách này giúp ví dụ dễ đọc.  
*This approach keeps the example readable.*

```
[-0.004, -0.089, 0.037, 0.012, 0.056, ... (thêm 507 số nữa) ...]
```

Các số đều nhỏ.  
*All numbers are small.*

Một số có giá trị âm.  
*Some numbers have negative values.*

Một số có giá trị dương.  
*Some numbers have positive values.*

Các số thường nằm quanh khoảng -1 đến 1.  
*The numbers usually sit around the -1 to 1 range.*

Đây là điều bình thường với embedding.  
*This is normal for an embedding.*

Bạn không cần diễn giải từng số.  
*You do not need to interpret every number.*

**Bước 3:** Ta ghép vector vào document sản phẩm.  
***Step 3:** We attach the vector to the product document.*

Ta lấy thông tin sản phẩm sẵn có.  
*We take the existing product information.*

Ta thêm một field mới.  
*We add a new field.*

Field mới có tên `embedding`.  
*The new field is named `embedding`.*

```json
{
  "name": "T-shirt",
  "price": 19.99,
  "description": "a basic cotton T-shirt for everyday wear",
  "embedding": [-0.004, -0.089, 0.037, ...]
}
```

**Bước 4:** Ta cất document vào collection `products`.  
***Step 4:** We store the document in the `products` collection.*

Collection này nằm trong MongoDB.  
*This collection exists in MongoDB.*

Quá trình đã hoàn tất.  
*The process is complete.*

Chiếc áo hiện có một tấm nhãn tọa độ ý nghĩa.  
*The shirt now has a semantic coordinate label.*

Tấm nhãn nằm cùng dữ liệu sản phẩm.  
*The label stays with the product data.*

Chiếc áo đã sẵn sàng cho tìm kiếm sau này.  
*The shirt is ready for later search.*

Bốn bước trên thể hiện toàn bộ tinh thần của bài.  
*The four steps express the entire lesson idea.*

Phần còn lại sẽ thực hiện chúng bằng code.  
*The remaining sections will implement them with code.*

Phần còn lại sẽ làm chúng cho đúng.  
*The remaining sections will make them correct.*

Phần còn lại sẽ mở rộng chúng cho quy mô lớn.  
*The remaining sections will scale them up.*

## 1.7. Ba nhân vật chính: USE, TensorFlow.js, MongoClient
*1.7. The three main actors: USE, TensorFlow.js, MongoClient*

Ta cần ba công cụ cho bốn bước trên.  
*We need three tools for the four steps above.*

Ta sẽ giới thiệu từng công cụ.  
*We will introduce every tool.*

Mỗi phần sẽ trả lời câu hỏi "nó là gì".  
*Each part will answer "What is it?"*

Mỗi phần cũng trả lời câu hỏi "nó dùng để làm gì".  
*Each part will answer "What does it do?"*

Ta sẽ hiểu công cụ trước khi dùng.  
*We will understand each tool before using it.*

**Nhân vật 1: USE (Universal Sentence Encoder).**  
***Actor 1: USE (Universal Sentence Encoder).***

> **USE — bộ mã hóa câu vạn năng** là viết tắt của *Universal Sentence Encoder*.  
> ***USE** stands for *Universal Sentence Encoder*.*

> USE là một model đã được huấn luyện sẵn.  
> *USE is a pretrained model.*

> USE chuyên biến một câu chữ thành vector 512 chiều.  
> *USE specializes in turning a sentence into a 512-dimensional vector.*

> Universal có nghĩa là dùng được cho nhiều loại câu.  
> *Universal means suitability for many sentence types.*

> Sentence có nghĩa là đầu vào là câu.  
> *Sentence means a sentence input.*

> Encoder — bộ mã hóa biến câu thành số.  
> *Encoder turns a sentence into numbers.*

> **Model — mô hình** là gì?  
> *What is a **model**?*

> Trong học máy, model là một chương trình.  
> *In machine learning, a model is a program.*

> Chương trình này đã học từ rất nhiều dữ liệu.  
> *This program has learned from much data.*

> Model thực hiện một việc cụ thể.  
> *A model performs a specific task.*

> Trong bài này, model nhận một câu.  
> *In this lesson, the model receives a sentence.*

> Model trả về một vector.  
> *The model returns a vector.*

> Model giống một cái máy xay.  
> *A model resembles a grinder.*

> Bạn bỏ câu chữ vào một đầu.  
> *You put text into one end.*

> Vector xuất hiện ở đầu kia.  
> *A vector appears at the other end.*

> **Pre-trained — huấn luyện sẵn** nghĩa là gì?  
> *What does **pretrained** mean?*

> Một người khác đã tốn công dạy model.  
> *Someone else has already trained the model.*

> Bạn chỉ cần tải model về.  
> *You only need to download the model.*

> Bạn không cần tự huấn luyện.  
> *You do not need to train it yourself.*

> USE chạy ngay trên máy của bạn.  
> *USE runs directly on your machine.*

> Cách chạy này có tên local — tại chỗ.  
> *This execution style is called local.*

> USE được dùng miễn phí.  
> *USE is free to use.*

> Bạn không cần trả tiền cho dịch vụ bên ngoài.  
> *You do not need to pay an external service.*

> Bạn không cần API key — khóa truy cập API.  
> *You do not need an API key.*

> Local có nghĩa là chạy trên máy của bạn.  
> *Local means execution on your own machine.*

> Local không gọi máy chủ bên ngoài qua mạng.  
> *Local execution does not call an external server over the network.*

> API key là một chuỗi mật khẩu.  
> *An API key is a password string.*

> Chuỗi này cho phép dùng một dịch vụ bên thứ ba.  
> *This string grants access to a third-party service.*

> USE không cần chuỗi này.  
> *USE does not need this string.*

**Nhân vật 2: TensorFlow.js.**  
***Actor 2: TensorFlow.js.***

> **TensorFlow.js** thường được viết tắt là **tfjs**.  
> ***TensorFlow.js** is often shortened to **tfjs**.*

> TensorFlow.js là một thư viện.  
> *TensorFlow.js is a library.*

> Thư viện này chạy các model học máy.  
> *This library runs machine learning models.*

> Thư viện dùng ngôn ngữ JavaScript.  
> *The library uses JavaScript.*

> Library — thư viện là một bộ code viết sẵn.  
> *A library is a collection of prewritten code.*

> Bạn nhập thư viện vào chương trình.  
> *You import the library into your program.*

> Bạn dùng lại code có sẵn.  
> *You reuse the existing code.*

> Bạn không cần viết mọi thứ từ đầu.  
> *You do not need to write everything from scratch.*

> TensorFlow là một bộ công cụ học máy nổi tiếng.  
> *TensorFlow is a famous machine learning toolkit.*

> Google phát triển TensorFlow.  
> *Google develops TensorFlow.*

> Bản gốc của TensorFlow dùng Python.  
> *The original TensorFlow version uses Python.*

> TensorFlow.js là phiên bản cho JavaScript.  
> *TensorFlow.js is the JavaScript version.*

> TensorFlow.js chạy được trên Node.  
> *TensorFlow.js runs on Node.*

> TensorFlow.js cũng chạy được trong trình duyệt web.  
> *TensorFlow.js also runs in a web browser.*

> USE được đóng gói cho TensorFlow.js.  
> *USE is packaged for TensorFlow.js.*

> USE chạy bên trong TensorFlow.js.  
> *USE runs inside TensorFlow.js.*

**Nhân vật 3: MongoClient.**  
***Actor 3: MongoClient.***

> **MongoClient** là driver — trình điều khiển MongoDB cho Node.js.  
> ***MongoClient** is the MongoDB driver for Node.js.*

> Driver là một thư viện trong lập trình.  
> *A driver is a programming library.*

> Thư viện này giúp chương trình nói chuyện với database.  
> *This library helps a program communicate with a database.*

> Không có driver, Node.js không hiểu MongoDB.  
> *Without a driver, Node.js cannot understand MongoDB.*

> MongoDB cũng không hiểu lệnh Node.js trực tiếp.  
> *MongoDB also cannot directly understand Node.js commands.*

> MongoClient đóng vai trò phiên dịch viên.  
> *MongoClient acts as a translator.*

> Bạn đưa ra lệnh bằng JavaScript.  
> *You issue a command in JavaScript.*

> MongoClient dịch lệnh sang dạng MongoDB hiểu.  
> *MongoClient translates the command into a MongoDB-compatible form.*

> MongoClient mang kết quả trở lại.  
> *MongoClient brings the result back.*

USE sinh vector.  
*USE generates vectors.*

TensorFlow.js là sân khấu cho USE.  
*TensorFlow.js is the stage for USE.*

MongoClient mang vector vào MongoDB.  
*MongoClient carries vectors into MongoDB.*

Đó là toàn bộ dàn diễn viên.  
*That is the entire cast.*

🧩 **[Ngoài bài gốc]:** MongoDB Atlas có một cập nhật quan trọng năm 2026.  
*🧩 **[Outside the original lesson]:** MongoDB Atlas has an important 2026 update.*

MongoDB Atlas có tính năng **`autoEmbed`**.  
*MongoDB Atlas has an **`autoEmbed`** feature.*

Bạn chỉ cần lưu câu chữ thô.  
*You only need to store raw text.*

MongoDB tự sinh embedding.  
*MongoDB generates the embedding automatically.*

MongoDB dùng model Voyage tích hợp sẵn.  
*MongoDB uses an integrated Voyage model.*

Bạn không cần TensorFlow.js cho lối tắt này.  
*You do not need TensorFlow.js for this shortcut.*

Tính năng này nghe rất tiện.  
*This feature sounds very convenient.*

Bài này vẫn dạy cách tự sinh embedding bằng USE.  
*This lesson still teaches manual embedding generation with USE.*

Cách thủ công giúp bạn hiểu bản chất.  
*The manual approach helps you understand the fundamentals.*

Cách tự sinh bằng USE được dùng miễn phí.  
*Self-generation with USE is free.*

Cách này không gửi dữ liệu ra ngoài.  
*This approach does not send data outside.*

Điểm này rất đáng giá với dữ liệu nhạy cảm.  
*This point is valuable for sensitive data.*

Bạn hãy nhớ lối tắt `autoEmbed`.  
*Please remember the `autoEmbed` shortcut.*

Tầng staff sẽ nhắc lại tính năng này.  
*The staff level will mention this feature again.*

## 1.8. Code "hello world": lưu một embedding tối giản
*1.8. “Hello world” code: storing one minimal embedding*

Giờ ta viết đoạn code đơn giản nhất.  
*Now we write the simplest possible code.*

Đoạn code chỉ lưu **một** document kèm embedding.  
*The code stores only **one** document with an embedding.*

Mỗi dòng quan trọng có chú thích bằng lời thường.  
*Each important line has a plain-language comment.*

Bạn đừng sợ.  
*Do not be afraid.*

Chúng ta đọc code từ trên xuống.  
*We read the code from top to bottom.*

```javascript
// Trước hết, hãy cài thư viện MongoDB trong terminal.
// First, install the MongoDB library in the terminal.
//   npm install mongodb
//   npm install mongodb
// "npm" là công cụ tải thư viện cho Node.js.
// "npm" is a library installation tool for Node.js.
// Lệnh trên tải gói "mongodb" về máy.
// The command above downloads the "mongodb" package.

const { MongoClient } = require("mongodb");
// Dòng trên lấy MongoClient từ thư viện mongodb.
// The line above gets MongoClient from the mongodb library.
// require(...) có nghĩa là nhập thư viện.
// require(...) means importing a library.
// { MongoClient } chỉ lấy riêng MongoClient.
// { MongoClient } extracts only MongoClient.

async function main() {
  // "async" đánh dấu một hàm bất đồng bộ.
  // "async" marks an asynchronous function.
  // Hàm này chứa các công việc cần chờ.
  // This function contains tasks that require waiting.
  // Kết nối database là một ví dụ.
  // A database connection is one example.
  // Bên trong hàm, ta được phép dùng "await".
  // Inside the function, we may use "await".
  // Phần dưới sẽ giải thích kỹ async và await.
  // The section below explains async and await in detail.

  const client = new MongoClient("mongodb+srv://<user>:<pass>@<cluster>.mongodb.net/");
  // Tạo một "client" đại diện cho chương trình.
  // Create a "client" that represents the program.
  // Client sẽ giao tiếp với MongoDB.
  // The client communicates with MongoDB.
  // Chuỗi dài là địa chỉ và mật khẩu của database.
  // The long string contains the database address and password.
  // Chuỗi này được gọi là connection string hoặc URI.
  // This string is called a connection string or URI.
  // Hãy thay <user>, <pass>, <cluster> bằng thông tin thật.
  // Replace <user>, <pass>, and <cluster> with real values.

  await client.connect();
  // "await" yêu cầu chương trình chờ kết nối hoàn tất.
  // "await" tells the program to wait for the connection.
  // Kết nối mạng cần thời gian.
  // A network connection takes time.
  // Lệnh sau chỉ chạy sau khi kết nối thành công.
  // The next command runs only after a successful connection.

  const col = client.db("product_vector").collection("products");
  // Chọn database tên "product_vector".
  // Select the database named "product_vector".
  // Sau đó chọn collection tên "products".
  // Then select the collection named "products".
  // "col" là tay cầm cho collection này.
  // "col" is the handle for this collection.

  await col.insertOne({
    // "insertOne" chèn một document vào collection.
    // "insertOne" inserts one document into the collection.
    // "await" chờ thao tác lưu hoàn tất.
    // "await" waits for the storage operation.
    name: "T-shirt",
    price: 19.99,
    description: "a basic cotton T-shirt for everyday wear",
    embedding: [0.031, -0.088, 0.045]   // Thực tế đây là 512 số do USE sinh ra.
    // In practice, USE generates 512 numbers here.
  });                                     // Ở đây để 3 số cho dễ nhìn.
  // This example shows only 3 numbers for clarity.

  console.log("Đã lưu document kèm embedding");
  // In một câu để xác nhận công việc đã xong.
  // Print a message to confirm completion.

  await client.close();
  // Đóng kết nối cho gọn gàng.
  // Close the connection cleanly.
  // Việc này giống như tắt điện trước khi rời phòng.
  // This resembles turning off the lights before leaving.
}

main();
// Gọi hàm main() để chương trình thực sự chạy.
// Call main() to actually run the program.
```

Ba khái niệm trong đoạn code cần được giải thích kỹ.  
*Three concepts in the code need detailed explanations.*

Người mới thường vấp ở ba khái niệm này.  
*Beginners often struggle with these three concepts.*

**`async` và `await` là gì?**  
***What are `async` and `await`?***

Trong Node.js, nhiều công việc mất thời gian.  
*In Node.js, many tasks take time.*

Ví dụ gồm kết nối mạng, đọc ổ cứng và gọi database.  
*Examples include network connections, disk reads, and database calls.*

Chương trình có thể đứng chờ từng công việc.  
*A program can block while waiting for each task.*

Cách chờ đó gây lãng phí.  
*That waiting approach wastes resources.*

Cơ chế **async/await** giúp code dễ đọc.  
*The **async/await** mechanism makes code easier to read.*

Code trông giống một chuỗi bước tuần tự.  
*The code looks like a sequence of steps.*

Máy vẫn không bị đơ bên dưới.  
*The machine still does not freeze underneath.*

Một hàm có công việc cần chờ dùng **`async`**.  
*A function with waiting tasks uses **`async`**.*

`async` có nghĩa là bất đồng bộ.  
*`async` means asynchronous.*

Trước một công việc chậm, ta viết **`await`**.  
*Before a slow task, we write **`await`**.*

`await` yêu cầu chương trình đứng tại vị trí đó.  
*`await` tells the program to pause at that point.*

Chương trình chờ công việc hiện tại hoàn tất.  
*The program waits for the current task to finish.*

Sau đó chương trình chạy dòng tiếp theo.  
*The program then runs the next line.*

Bạn chỉ cần nhớ một quy tắc.  
*You only need to remember one rule.*

Công việc database gần như luôn cần `await`.  
*Database work almost always needs `await`.*

Công việc mạng gần như luôn cần `await`.  
*Network work almost always needs `await`.*

**`insertOne` là gì?**  
***What is `insertOne`?***

Đây là lệnh chèn một document vào collection.  
*This command inserts one document into a collection.*

Từ "insert" có nghĩa là chèn hoặc thêm.  
*The word “insert” means adding an item.*

Từ "One" có nghĩa là một cái.  
*The word “One” means a single item.*

Phần sau sẽ giới thiệu **`insertMany`**.  
*A later section introduces **`insertMany`**.*

`insertMany` chèn nhiều document trong một lượt.  
*`insertMany` inserts many documents in one operation.*

Cách này nhanh hơn nhiều.  
*This approach is much faster.*

**Connection string hoặc URI là gì?**  
***What is a connection string or URI?***

Chuỗi `mongodb+srv://...` chứa địa chỉ database.  
*The `mongodb+srv://...` string contains the database address.*

Chuỗi này chứa thông tin đăng nhập.  
*This string contains login information.*

Chuỗi này cũng chứa địa chỉ máy chủ.  
*This string also contains the server address.*

Chương trình dùng chuỗi này để tìm database.  
*The program uses this string to find the database.*

Chương trình cũng dùng chuỗi này để đăng nhập.  
*The program also uses this string to log in.*

**URI** là viết tắt của Uniform Resource Identifier.  
***URI** stands for Uniform Resource Identifier.*

Đây là tên kỹ thuật của một chuỗi định danh tài nguyên.  
*This is the technical name for a resource identifier string.*

Bạn có thể xem nó là địa chỉ nhà của database.  
*You can view it as the database home address.*

## 1.9. ✅ Self-check Basic (tự kiểm tra)
*1.9. ✅ Basic self-check*

Bạn hãy trả lời trong đầu.  
*Answer the questions in your head.*

Sau đó bạn hãy mở gợi ý để đối chiếu.  
*Then open the hints for comparison.*

Một câu trả lời sai không chứng minh bạn kém.  
*A wrong answer does not prove poor ability.*

Các khái niệm này còn rất mới.  
*These concepts are still very new.*

Bạn hãy đọc lại đúng mục.  
*Read the relevant section again.*

Sau đó kiến thức sẽ dễ thấm hơn.  
*The knowledge will become easier to absorb.*

**Câu 1.** Vector embedding nằm ở đâu trong MongoDB?  
***Question 1.** Where does a vector embedding live in MongoDB?*

Nó nằm trong một kho riêng không?  
*Does it live in a separate store?*

Nó nằm ngay trong document không?  
*Does it live directly inside the document?*

Nó có dạng dữ liệu nào?  
*What data type does it use?*

> Nó nằm ngay **trong document**.  
> *It lives directly **inside the document**.*

> Nó là một **field kiểu mảng số**.  
> *It is a **numeric array field**.*

> Field này nằm cạnh `name` và `price`.  
> *This field sits beside `name` and `price`.*

> Bạn không cần một kho vector riêng.  
> *You do not need a separate vector store.*

> Bạn có thể xem lại mục 1.4.  
> *You can review Section 1.4.*

**Câu 2.** Hãy kể ba ứng dụng của vector search.  
***Question 2.** Name three vector search applications.*

Điểm chung của chúng là gì?  
*What common trait do they share?*

> Một ví dụ là recommendation cho phim hoặc nhạc.  
> *One example is movie or music recommendation.*

> Một ví dụ khác là e-commerce search.  
> *Another example is e-commerce search.*

> Ứng dụng này tìm sản phẩm theo mô tả.  
> *This application finds products from descriptions.*

> Chatbot sử dụng RAG là ví dụ thứ ba.  
> *A RAG chatbot is the third example.*

> Các ứng dụng này xử lý **unstructured data**.  
> *These applications process **unstructured data**.*

> Các ứng dụng này tìm theo **ý nghĩa**.  
> *These applications search by **meaning**.*

> Các ứng dụng này không chỉ tìm theo từ khoá.  
> *These applications do not search only by keywords.*

> Bạn có thể xem lại mục 1.5.  
> *You can review Section 1.5.*

**Câu 3.** Ta có cần hiểu từng số trong vector không?  
***Question 3.** Must we understand every number in a vector?*

Vector trong ví dụ có 512 chiều.  
*The example vector has 512 dimensions.*

> Model đã học cách đặt câu cùng nghĩa gần nhau.  
> *The model learned to place similar sentences nearby.*

> Từng con số riêng lẻ không có nghĩa với con người.  
> *Each individual number has no human-readable meaning.*

> Mối quan hệ gần hoặc xa mới có ý nghĩa.  
> *The near-or-far relationship carries the meaning.*

> Máy dùng mối quan hệ này cho tìm kiếm.  
> *The machine uses this relationship for search.*

> Bạn có thể xem lại mục 1.2.  
> *You can review Section 1.2.*

Bạn trả lời trôi chảy được cả ba câu.  
*You can answer all three questions smoothly.*

Khi đó nền móng của bạn đã vững.  
*Your foundation is solid at that point.*

Bây giờ ta lên tầng 🟡.  
*Now we move to the 🟡 level.*

---

# Phần 2: 🟡 INTERMEDIATE (Vận dụng). Ráp pipeline hoàn chỉnh
*Part 2: 🟡 INTERMEDIATE. Building a complete pipeline*

> Từ đây, ta giả định bạn đã nắm chắc Phần 1.  
> *From this point, we assume mastery of Part 1.*

> Bạn đã biết vector là gì.  
> *You know what a vector is.*

> Bạn đã biết embedding là gì.  
> *You know what an embedding is.*

> Bạn đã biết cách lưu embedding trong document.  
> *You know how to store an embedding in a document.*

> Giờ ta ráp một chương trình thật.  
> *Now we assemble a real program.*

> Chương trình này chạy được.  
> *This program can run.*

> Chương trình này gần với công việc thật.  
> *This program resembles real work.*

## 2.1. Pipeline là gì? Pipeline của ta gồm gì?
*2.1. What is a pipeline? What does our pipeline contain?*

Trước hết, bạn sẽ gặp một từ mới.  
*First, you will meet a new term.*

Từ này xuất hiện xuyên suốt phần này.  
*This term appears throughout this section.*

> **pipeline — đường ống**  
> ***pipeline — a processing chain***

> Pipeline là một chuỗi bước xử lý nối tiếp.  
> *A pipeline is a sequence of processing steps.*

> Đầu ra của một bước trở thành đầu vào tiếp theo.  
> *One step output becomes the next step input.*

> Pipeline giống một dây chuyền trong nhà máy.  
> *A pipeline resembles a factory production line.*

> Dữ liệu chảy qua đường ống.  
> *Data flows through the pipeline.*

> Mỗi chặng biến đổi dữ liệu một chút.  
> *Each stage transforms the data slightly.*

> Cuối đường ống xuất hiện thành phẩm.  
> *The finished product appears at the pipeline end.*

Pipeline của ta có bốn chặng.  
*Our pipeline has four stages.*

Bốn chặng giống các bước trong mục 1.6.  
*The four stages match the steps in Section 1.6.*

Lần này, ta viết các bước thành code.  
*This time, we write the steps as code.*

Chặng một tải model USE vào bộ nhớ.  
*Stage one loads the USE model into memory.*

Sau đó model sẵn sàng hoạt động.  
*The model is then ready for use.*

Chặng hai đưa các mô tả sản phẩm vào USE.  
*Stage two sends product descriptions into USE.*

USE tạo vector cho các mô tả.  
*USE creates vectors for the descriptions.*

Chặng ba ghép từng vector vào đúng document.  
*Stage three attaches each vector to its document.*

Chặng bốn đẩy mọi document vào MongoDB.  
*Stage four sends all documents into MongoDB.*

Thao tác lưu diễn ra trong một lượt.  
*The storage operation occurs in one batch.*

Pipeline này có ba nhân vật chính.  
*This pipeline has three main actors.*

Các nhân vật là USE, TensorFlow.js và MongoClient.  
*The actors are USE, TensorFlow.js, and MongoClient.*

Bạn đã gặp chúng trong mục 1.7.  
*You met them in Section 1.7.*

## 2.2. Cài đặt công cụ
*2.2. Installing the tools*

Trong terminal, hãy gõ một lệnh.  
*Enter one command in the terminal.*

Lệnh này tải cả ba thư viện.  
*This command downloads all three libraries.*

```bash
npm install @tensorflow/tfjs-node @tensorflow-models/universal-sentence-encoder mongodb
```

Ba tên dài là ba package.  
*The three long names are three packages.*

Mỗi package tương ứng với một nhân vật.  
*Each package corresponds to one actor.*

Package đầu là TensorFlow.js bản Node.  
*The first package is TensorFlow.js for Node.*

Package thứ hai là model USE.  
*The second package is the USE model.*

Package thứ ba là driver MongoDB.  
*The third package is the MongoDB driver.*

🧩 **[Ngoài bài gốc]:** Vì sao dùng `tfjs-node`?  
*🧩 **[Outside the original lesson]:** Why use `tfjs-node`?*

Tại sao ta không dùng `tfjs` thường?  
*Why do we not use regular `tfjs`?*

TensorFlow.js có hai phiên bản.  
*TensorFlow.js has two versions.*

**`@tensorflow/tfjs`** là bản JavaScript thuần.  
***`@tensorflow/tfjs`** is the pure JavaScript version.*

Phiên bản này chạy được ở mọi nơi.  
*This version runs everywhere.*

Phiên bản này chạy chậm.  
*This version runs slowly.*

JavaScript không tối ưu cho tính toán số nặng.  
*JavaScript is not optimized for heavy numerical computation.*

**`@tensorflow/tfjs-node`** dùng phần lõi C++.  
***`@tensorflow/tfjs-node`** uses a C++ core.*

C++ là một ngôn ngữ chạy rất nhanh.  
*C++ is a very fast language.*

Phần lõi C++ hoạt động ở bên dưới.  
*The C++ core operates underneath.*

Nhờ đó, `tfjs-node` chạy nhanh hơn trên server.  
*Therefore, `tfjs-node` runs faster on servers.*

Trong công việc server thật, hãy chọn `tfjs-node`.  
*For real server work, choose `tfjs-node`.*

Bạn không cần đổi cách viết code.  
*You do not need to change the coding style.*

Bạn chỉ đổi tên package được nhập.  
*You only change the imported package name.*

## 2.3. Code đầy đủ: sinh embedding rồi lưu
*2.3. Complete code: generating and storing embeddings*

Đây là phiên bản đầy đủ.  
*This is the complete version.*

Phiên bản này dài hơn ví dụ "hello world".  
*This version is longer than the “hello world” example.*

Tinh thần của hai phiên bản giống nhau.  
*Both versions share the same idea.*

Tôi chú thích code theo từng **khối**.  
*I comment on the code by **block**.*

Mỗi khối gồm các dòng cùng làm một việc.  
*Each block contains lines with one shared purpose.*

Cách này giúp bạn nhìn thấy cấu trúc.  
*This approach helps you see the structure.*

```javascript
// ===== createVectorEmbeddings.js =====
// ===== createVectorEmbeddings.js =====

// --- KHỐI 1: Nhập ba nhân vật ---
// --- BLOCK 1: Import the three actors ---
const tf   = require("@tensorflow/tfjs-node");                          // sân khấu (TensorFlow.js bản Node)
// stage for TensorFlow.js on Node
const use  = require("@tensorflow-models/universal-sentence-encoder");  // model USE
// USE model
const { MongoClient } = require("mongodb");                             // driver để nói chuyện với Mongo
// driver for communicating with MongoDB

// --- KHỐI 2: Cấu hình kết nối ---
// --- BLOCK 2: Configure the connection ---
const uri      = process.env.MONGO_URI;   // Lấy connection string từ "biến môi trường".
// Get the connection string from an environment variable.
                                          // (Xem giải thích process.env ngay dưới code.)
// See the process.env explanation below the code.
const dbName   = "product_vector";        // Tên database.
// Database name.
const collName = "products";              // Tên collection.
// Collection name.

// --- KHỐI 3: Dữ liệu sản phẩm mẫu ---
// --- BLOCK 3: Sample product data ---
// Đây là một mảng gồm 3 object sản phẩm.
// This is an array of 3 product objects.
// Mỗi object có field "description".
// Each object has a "description" field.
// Ta dùng field này để sinh embedding.
// We use this field to generate embeddings.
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

// --- KHỐI 4: Hàm chính sinh embedding rồi lưu ---
// --- BLOCK 4: Main function for generation and storage ---
async function createVectorEmbeddings() {

  // (4a) Tải model USE vào bộ nhớ.
  // (4a) Load the USE model into memory.
  // Lần chạy đầu tải file model từ mạng.
  // The first run downloads the model file from the network.
  // File model có kích thước khoảng vài chục MB.
  // The model file is several dozen megabytes.
  // Những lần sau thường nhanh hơn.
  // Later runs are usually faster.
  const model = await use.load();

  // (4b) Lấy danh sách câu mô tả.
  // (4b) Extract the description list.
  // Kết quả là một mảng chuỗi.
  // The result is an array of strings.
  // .map(...) lấy p.description từ từng sản phẩm.
  // .map(...) extracts p.description from each product.
  const descriptions = productData.map(p => p.description);

  // (4c) Sinh embedding cho cả mảng trong một lần gọi.
  // (4c) Generate embeddings for the whole array in one call.
  // Cách xử lý này được gọi là batch.
  // This processing method is called a batch.
  // Kết quả không phải mảng số JavaScript thường.
  // The result is not a regular JavaScript numeric array.
  // Kết quả là một tensor.
  // The result is a tensor.
  // Tensor có shape [n, 512].
  // The tensor has the shape [n, 512].
  // n là số câu.
  // n is the number of sentences.
  // Mỗi câu có 512 số.
  // Each sentence has 512 numbers.
  const embeddingsTensor = await model.embed(descriptions);

  // (4d) 🧩 Chuyển tensor thành mảng JavaScript trước khi lưu.
  // (4d) 🧩 Convert the tensor into a JavaScript array before storage.
  // Đây là bước cực kỳ quan trọng.
  // This step is extremely important.
  // MongoDB không dùng trực tiếp tensor này.
  // MongoDB cannot directly use this tensor.
  // .arraySync() tạo mảng số JavaScript ngay lập tức.
  // .arraySync() creates a JavaScript numeric array immediately.
  const vectors = embeddingsTensor.arraySync();   // -> [[512 số], [512 số], [512 số]]
  // -> [[512 numbers], [512 numbers], [512 numbers]]

  // (4e) Ghép từng vector vào đúng document.
  // (4e) Attach each vector to the correct document.
  // { ...p, embedding: vectors[i] } sao chép các field của p.
  // { ...p, embedding: vectors[i] } copies the fields from p.
  // Biểu thức này thêm field embedding.
  // This expression adds the embedding field.
  const docs = productData.map((p, i) => ({ ...p, embedding: vectors[i] }));

  // (4f) Kết nối MongoDB.
  // (4f) Connect to MongoDB.
  // Sau đó chèn mọi document trong một lượt.
  // Then insert all documents in one operation.
  const client = new MongoClient(uri);
  try {
    await client.connect();                                   // chờ nối xong
    // wait for the connection
    const col = client.db(dbName).collection(collName);       // trỏ tới đúng collection
    // point to the correct collection
    const res = await col.insertMany(docs);                   // chèn NHIỀU document một lần
    // insert MANY documents in one operation
    console.log(`Đã lưu ${res.insertedCount} document kèm embedding 512 chiều`);
  } finally {
    // "finally" luôn chạy.
    // "finally" always runs.
    // Trạng thái thành công không làm thay đổi điều này.
    // Success does not change this behavior.
    // Trạng thái lỗi cũng không làm thay đổi điều này.
    // Failure does not change this behavior.
    await client.close();          // luôn đóng kết nối
    // always close the connection
    embeddingsTensor.dispose();    // 🧩 luôn giải phóng bộ nhớ tensor (chi tiết ở Phần 3)
    // 🧩 always release tensor memory (details appear in Part 3)
  }
}

// Gọi hàm chính.
// Call the main function.
// Lỗi sẽ được in ra màn hình.
// Errors will be printed to the screen.
// Chương trình không sập trong im lặng.
// The program does not fail silently.
createVectorEmbeddings().catch(console.error);
```

Một số chi tiết trong code cần được làm rõ.  
*Several details in the code need clarification.*

**`process.env.MONGO_URI` là gì?**  
***What is `process.env.MONGO_URI`?***

`process.env` là túi chứa biến môi trường.  
*`process.env` is a container for environment variables.*

Biến môi trường chứa các giá trị cấu hình.  
*Environment variables store configuration values.*

Mật khẩu thường nằm trong biến môi trường.  
*Passwords often live in environment variables.*

Địa chỉ database cũng thường nằm ở đó.  
*Database addresses also often live there.*

Ta đặt các giá trị này bên ngoài code.  
*We place these values outside the code.*

Cách này tránh viết mật khẩu trực tiếp trong code.  
*This approach avoids hardcoding passwords in the code.*

Mật khẩu trong code có thể bị đẩy lên GitHub.  
*A hardcoded password can reach GitHub.*

Khi đó mật khẩu sẽ bị lộ.  
*The password will then become exposed.*

`MONGO_URI` là tên biến do ta tự đặt.  
*`MONGO_URI` is a variable name that we choose.*

Biến này chứa connection string.  
*This variable stores the connection string.*

Bạn khai báo biến bên ngoài chương trình.  
*You define the variable outside the program.*

Sau đó code đọc biến để sử dụng.  
*The code then reads the variable for use.*

**Tensor là gì?**  
***What is a tensor?***

Đây là một thuật ngữ rất quan trọng.  
*This is a very important term.*

Bạn hãy đọc phần này chậm.  
*Read this section slowly.*

> **tensor — kiểu dữ liệu số nhiều chiều**  
> ***tensor — a multidimensional numeric data type***

> Tensor là kiểu dữ liệu riêng của TensorFlow.  
> *A tensor is a special TensorFlow data type.*

> Tensor chứa số theo dạng nhiều chiều.  
> *A tensor stores numbers in multiple dimensions.*

> Bạn có thể hình dung tensor như một mảng cao cấp.  
> *You can imagine a tensor as an advanced array.*

> Tensor được thiết kế cho tính toán nhanh.  
> *A tensor is designed for fast computation.*

> Tensor có thể nằm trên GPU.  
> *A tensor can reside on a GPU.*

> Tensor không phải mảng JavaScript thường.  
> *A tensor is not a regular JavaScript array.*

> Mảng JavaScript thường có dạng `[1, 2, 3]`.  
> *A regular JavaScript array looks like `[1, 2, 3]`.*

> Tensor là một object đặc biệt của TensorFlow.  
> *A tensor is a special TensorFlow object.*

> Object này gói các con số bên trong.  
> *This object wraps the numbers inside.*

> MongoDB không hiểu tensor.  
> *MongoDB does not understand tensors.*

> MongoDB chỉ hiểu mảng số thường.  
> *MongoDB understands regular numeric arrays.*

> Ta phải mở gói tensor trước khi lưu.  
> *We must unwrap the tensor before storage.*

> Kết quả mở gói là một mảng thường.  
> *The unwrapped result is a regular array.*

> **GPU — bộ xử lý đồ hoạ**  
> ***GPU — Graphics Processing Unit***

> GPU là một loại chip.  
> *A GPU is a type of chip.*

> Chip này vốn phục vụ game và đồ hoạ.  
> *This chip originally serves games and graphics.*

> GPU rất giỏi phép toán số song song.  
> *A GPU excels at parallel numerical operations.*

> Học máy tận dụng GPU để tăng tốc.  
> *Machine learning uses GPUs for acceleration.*

> Máy không có GPU vẫn chạy được.  
> *A machine without a GPU can still run.*

> Khi đó máy sử dụng CPU.  
> *The machine uses the CPU in that case.*

> Tốc độ khi dùng CPU sẽ chậm hơn.  
> *CPU execution will be slower.*

**Vì sao `.arraySync()` có chữ "Sync"?**  
***Why does `.arraySync()` contain “Sync”?***

Phương thức này biến tensor thành mảng số JavaScript.  
*This method converts a tensor into a JavaScript numeric array.*

"Sync" là viết tắt của synchronous.  
*“Sync” is short for synchronous.*

Synchronous có nghĩa là đồng bộ.  
*Synchronous means immediate blocking execution.*

Phương thức làm công việc ngay tại chỗ.  
*The method performs the work at the current point.*

Chương trình đứng chờ công việc hoàn tất.  
*The program waits for the work to finish.*

Một phương thức tương tự là **`.array()`**.  
*A similar method is **`.array()`**.*

Tên phương thức này không có chữ "Sync".  
*This method name does not contain “Sync”.*

`.array()` hoạt động bất đồng bộ.  
*`.array()` operates asynchronously.*

Do đó, bạn phải dùng `await`.  
*Therefore, you must use `await`.*

Hai phương thức cho cùng loại kết quả.  
*Both methods return the same result type.*

Kết quả là một mảng số thường.  
*The result is a regular numeric array.*

Với dữ liệu nhỏ, bạn có thể dùng cả hai.  
*For small data, you can use either method.*

Phần 3 sẽ bàn về khác biệt.  
*Part 3 discusses the difference.*

**`insertMany` khác `insertOne` ở đâu?**  
***How does `insertMany` differ from `insertOne`?***

`insertOne` chèn một document.  
*`insertOne` inserts one document.*

Ví dụ "hello world" sử dụng `insertOne`.  
*The “hello world” example uses `insertOne`.*

`insertMany` chèn một mảng document.  
*`insertMany` inserts an array of documents.*

Toàn bộ thao tác diễn ra trong một lần gọi.  
*The whole operation occurs in one call.*

Mỗi lần gọi database tạo một chuyến qua mạng.  
*Each database call creates one network trip.*

Chuyến đi và về này gọi là **round-trip**.  
*This outgoing and returning trip is a **round-trip**.*

Chèn 1000 document riêng tạo 1000 round-trip.  
*Separate insertion of 1000 documents creates 1000 round-trips.*

Cách đó rất chậm.  
*That approach is very slow.*

Một lệnh `insertMany` chỉ tạo một round-trip.  
*One `insertMany` command creates one round-trip.*

Cách này nhanh hơn nhiều.  
*This approach is much faster.*

Kiểu tối ưu này được gọi là **batch**.  
*This optimization pattern is called a **batch**.*

Ta sẽ gặp lại batch nhiều lần.  
*We will encounter batch processing many times.*

> **batch — mẻ hoặc lô**  
> ***batch — a grouped unit of work***

> Batch gộp nhiều công việc nhỏ.  
> *A batch groups many small tasks.*

> Hệ thống xử lý cả nhóm trong một lần.  
> *The system processes the whole group once.*

> Cách này giống nướng một khay 12 chiếc bánh.  
> *This resembles baking a tray of 12 cakes.*

> Bạn không bật lò 12 lần.  
> *You do not start the oven 12 times.*

> Pipeline này dùng batch ở hai vị trí.  
> *This pipeline uses batching in two places.*

> Vị trí đầu là lúc sinh embedding.  
> *The first place is embedding generation.*

> Ta đưa cả mảng câu vào `model.embed`.  
> *We send the whole sentence array into `model.embed`.*

> Vị trí thứ hai là lúc lưu dữ liệu.  
> *The second place is data storage.*

> Ta dùng `insertMany` cho cả mảng document.  
> *We use `insertMany` for the whole document array.*

## 2.4. Hai chi tiết bạn phải khắc cốt ghi tâm
*2.4. Two details you must remember*

Video gốc nói nhanh về hai chi tiết.  
*The original video covers two details quickly.*

Hai chi tiết này gây nhiều lỗi cho người mới.  
*These two details cause many beginner errors.*

Tôi tách chúng thành một mục riêng.  
*I separate them into a dedicated section.*

**Một: `model.embed()` trả về tensor.**  
***First: `model.embed()` returns a tensor.***

Kết quả không phải một mảng thường.  
*The result is not a regular array.*

Bạn có thể quên gọi `.arraySync()`.  
*You may forget to call `.arraySync()`.*

Sau đó bạn có thể lưu tensor trực tiếp.  
*You may then store the tensor directly.*

MongoDB sẽ lưu một object vô dụng.  
*MongoDB will store a useless object.*

Object này không dùng được cho tìm kiếm.  
*This object cannot support search.*

Đây là một lỗi kinh điển.  
*This is a classic mistake.*

Bạn hãy nhớ một quy tắc bỏ túi.  
*Remember one practical rule.*

Sau mỗi `embed`, hãy chuyển tensor thành mảng.  
*After every `embed`, convert the tensor into an array.*

Bạn có thể dùng `.arraySync()`.  
*You can use `.arraySync()`.*

Bạn cũng có thể dùng `await .array()`.  
*You can also use `await .array()`.*

**Hai: hãy embed theo batch.**  
***Second: embed in batches.***

Bạn không nên embed từng câu trong vòng lặp.  
*You should not embed each sentence in a loop.*

Hãy đưa cả mảng `descriptions` vào `model.embed()`.  
*Send the whole `descriptions` array into `model.embed()`.*

Bạn chỉ cần gọi phương thức một lần.  
*You only need one method call.*

Cách này nhanh hơn nhiều.  
*This approach is much faster.*

Cách lặp gọi `embed()` cho từng câu chậm hơn.  
*Calling `embed()` for each sentence is slower.*

Lý do sâu xa liên quan đến vectorization.  
*The deeper reason involves vectorization.*

Phần 3 sẽ giải thích lý do này.  
*Part 3 explains this reason.*

Hiện tại, bạn chỉ cần nhớ một điều.  
*For now, remember one thing.*

Hãy gộp các câu vào một lượt embed.  
*Group the sentences into one embedding operation.*

## 2.5. Tạo index rồi tìm kiếm 🧩
*2.5. Creating an index and running a search 🧩*

Bài giảng gốc dừng ở bước lưu xong.  
*The original lesson stops after storage.*

Lúc này kho dữ liệu vẫn nằm im.  
*At this point, the data store remains idle.*

Bạn chưa thể tìm kiếm hiệu quả.  
*You cannot search efficiently yet.*

Để tìm kiếm, ta cần thêm hai việc.  
*Search requires two more tasks.*

Việc đầu tiên là tạo index.  
*The first task is index creation.*

Ta chỉ tạo index một lần.  
*We create the index only once.*

Việc thứ hai là chạy truy vấn.  
*The second task is running a query.*

Ta chạy truy vấn cho mỗi lần tìm.  
*We run a query for each search.*

Phần bổ sung này hoàn thiện bức tranh.  
*This addition completes the picture.*

**Bước A: Tạo vector search index.**  
***Step A: Create a vector search index.***

Bạn chỉ chạy bước này một lần.  
*You run this step only once.*

```javascript
// Tạo chỉ mục vector trên field embedding.
// Create a vector index on the embedding field.
await col.createSearchIndex({
  name: "vector_index",              // tên tự đặt cho index
  // custom index name
  type: "vectorSearch",              // loại index: tìm kiếm vector
  // index type: vector search
  definition: {
    fields: [
      // Khai báo embedding là một field vector.
      // Declare embedding as a vector field.
      // USE tạo vector 512 chiều.
      // USE creates 512-dimensional vectors.
      // Vì vậy numDimensions bằng 512.
      // Therefore, numDimensions equals 512.
      { type: "vector", path: "embedding", numDimensions: 512, similarity: "cosine" },
      // Khai báo category là một field filter.
      // Declare category as a filter field.
      // Field này hỗ trợ lọc theo danh mục.
      // This field supports category filtering.
      { type: "filter", path: "category" }
    ]
  }
});
```

Bốn từ khoá trong code cần được giải thích.  
*Four keywords in the code need explanations.*

> **createSearchIndex — tạo index tìm kiếm**  
> ***createSearchIndex — create a search index***

> Đây là lệnh tạo index tìm kiếm.  
> *This command creates a search index.*

> Bạn chạy lệnh một lần.  
> *You run the command once.*

> Lệnh này dựng một cấu trúc hỗ trợ tìm kiếm.  
> *The command builds a search-support structure.*

> Các truy vấn sau sử dụng cấu trúc này.  
> *Later queries use this structure.*

> Nhờ đó, việc tìm kiếm diễn ra nhanh hơn.  
> *As a result, searching becomes faster.*

> **numDimensions — số chiều của vector**  
> ***numDimensions — the vector dimension count***

> Index cần biết số chiều của vector.  
> *The index needs the vector dimension count.*

> Con số này phải khớp với model.  
> *This number must match the model.*

> USE tạo vector 512 chiều.  
> *USE creates 512-dimensional vectors.*

> Vì vậy, `numDimensions` phải bằng 512.  
> *Therefore, `numDimensions` must equal 512.*

> Một giá trị sai sẽ gây lỗi index.  
> *A wrong value causes index problems.*

> Đây là một lỗi rất thường gặp.  
> *This is a very common mistake.*

> Mục lỗi thường gặp sẽ nhắc lại vấn đề.  
> *The common-errors section revisits this issue.*

> **similarity — độ tương đồng**  
> ***similarity — a vector closeness measure***

> Similarity là cách đo độ gần giữa hai vector.  
> *Similarity measures closeness between two vectors.*

> Trong ví dụ, ta chọn `cosine`.  
> *In the example, we choose `cosine`.*

> Cosine đo độ giống nhau về hướng.  
> *Cosine measures directional similarity.*

> Phần 3 sẽ giải thích cosine kỹ hơn.  
> *Part 3 explains cosine in more detail.*

> Hiện tại, bạn chỉ cần nhớ một điều.  
> *For now, remember one thing.*

> Cosine là lựa chọn phổ biến.  
> *Cosine is a common choice.*

> Cosine cũng là lựa chọn an toàn.  
> *Cosine is also a safe choice.*

> **filter — bộ lọc**  
> ***filter — a filtering field***

> Filter là một field được khai báo trước.  
> *A filter is a field declared in advance.*

> Sau đó truy vấn có thể lọc theo field này.  
> *A query can later filter by this field.*

> Ví dụ khai báo `category` làm filter.  
> *The example declares `category` as a filter.*

> Truy vấn có thể chỉ tìm trong danh mục Tops.  
> *A query can search only within the Tops category.*

> Cách lọc này diễn ra trước phép tính vector.  
> *This filtering happens before vector computation.*

> Cách này được gọi là **pre-filter**.  
> *This approach is called a **pre-filter**.*

> Pre-filter có hiệu quả cao.  
> *A pre-filter is highly efficient.*

**Bước B: Chạy truy vấn tìm sản phẩm gần một câu.**  
***Step B: Run a query for products near a sentence.***

```javascript
// (1) Biến CÂU TÌM KIẾM của khách thành vector — dùng ĐÚNG model USE như lúc lưu.
// (1) Convert the customer's SEARCH QUERY into a vector with the same USE model.
const qTensor = await model.embed(["warm clothing for winter"]); // "quần áo ấm cho mùa đông"
// "warm clothing for winter"
const qVec    = qTensor.arraySync()[0];   // lấy vector đầu tiên (chỉ có 1 câu) ra dạng mảng
// Get the first vector as an array.
qTensor.dispose();                         // dọn bộ nhớ tensor ngay sau khi lấy xong
// Release the tensor memory immediately.

// (2) Chạy tìm kiếm bằng "aggregation pipeline" của MongoDB.
// (2) Run the search with MongoDB's aggregation pipeline.
const results = await col.aggregate([
  { $vectorSearch: {                      // giai đoạn tìm kiếm vector
// Vector search stage.
      index: "vector_index",              // dùng index đã tạo ở Bước A
// Use the index from Step A.
      path: "embedding",                  // tìm trên field embedding
// Search through the embedding field.
      queryVector: qVec,                  // vector của câu tìm kiếm
// Vector for the search query.
      numCandidates: 50,                  // xem xét 50 ứng viên gần nhất (rộng cho chính xác)
// Consider the 50 nearest candidates.
      limit: 2,                           // nhưng chỉ trả về 2 kết quả tốt nhất
// Return only the 2 best results.
      filter: { category: { $eq: "Tops" } }  // chỉ lấy trong danh mục Tops
// Include only the Tops category.
  }},
  { $project: {                           // chọn lọc field để trả về cho gọn
// Select a compact set of returned fields.
      name: 1, _id: 0,                    // lấy name, bỏ _id
// Include name and exclude _id.
      score: { $meta: "vectorSearchScore" }  // kèm "điểm giống nhau" của mỗi kết quả
// Include the similarity score for each result.
  }}
]).toArray();

console.log(results);  // Hoodie (áo nỉ ấm) sẽ nổi lên đầu, vì gần nghĩa "warm winter" nhất
// Hoodie will appear first due to its meaning.
```

Các thuật ngữ mới cần được giải thích lần lượt.  
*The new terms need separate explanations.*

> **aggregate / aggregation pipeline — đường ống tổng hợp**  
> ***aggregate / aggregation pipeline — an aggregation pipeline***

> MongoDB xử lý dữ liệu qua nhiều giai đoạn nối tiếp.  
> *MongoDB processes data through sequential stages.*

> Đây là đúng nghĩa của từ pipeline.  
> *This matches the literal meaning of pipeline.*

> Khái niệm này đã xuất hiện ở đầu phần.  
> *This concept appeared at the start of this part.*

> Bạn cung cấp một danh sách các giai đoạn.  
> *You provide a list of stages.*

> Mỗi giai đoạn là một object trong mảng.  
> *Each stage is an object in the array.*

> Dữ liệu đi qua từng giai đoạn.  
> *The data passes through each stage.*

> Ví dụ trên có hai giai đoạn.  
> *The example has two stages.*

> Giai đoạn đầu là `$vectorSearch`.  
> *The first stage is `$vectorSearch`.*

> Giai đoạn sau là `$project`.  
> *The next stage is `$project`.*

> **$vectorSearch — giai đoạn tìm kiếm vector**  
> ***$vectorSearch — the vector search stage***

> `$vectorSearch` tìm các vector gần nhất.  
> *`$vectorSearch` finds the nearest vectors.*

> Nó so sánh với vector truy vấn.  
> *It compares them with the query vector.*

> Nó phải đứng đầu pipeline.  
> *It must appear first in the pipeline.*

> **numCandidates và limit**  
> ***numCandidates and limit***

> `limit` là số kết quả cuối cùng.  
> *`limit` is the final result count.*

> Ví dụ này dùng `limit: 2`.  
> *This example uses `limit: 2`.*

> `numCandidates` là số ứng viên được xem xét.  
> *`numCandidates` is the number of examined candidates.*

> Ví dụ này xem xét 50 ứng viên.  
> *This example examines 50 candidates.*

> Máy xem xét 50 ứng viên.  
> *The machine examines 50 candidates.*

> Máy chỉ trả về 2 kết quả.  
> *The machine returns only 2 results.*

> Phương pháp tìm này là phương pháp gần đúng.  
> *This search method is approximate.*

> Mục tiêu của phương pháp là tốc độ.  
> *The method targets speed.*

> Phần 3 sẽ giải thích ANN.  
> *Part 3 explains ANN.*

> `numCandidates` lớn giúp kết quả chính xác hơn.  
> *A larger `numCandidates` improves result accuracy.*

> Giá trị lớn cũng tốn nhiều công hơn.  
> *A larger value also requires more work.*

> Đây là đánh đổi giữa tốc độ và độ chính xác.  
> *This is a speed versus accuracy trade-off.*

> `numCandidates` nên lớn hơn `limit` nhiều lần.  
> *`numCandidates` should greatly exceed `limit`.*

> Đây là một quy tắc ngón tay cái.  
> *This is a rule of thumb.*

> **$project — giai đoạn chọn field**  
> ***$project — the field selection stage***

> `$project` chọn các field được trả về.  
> *`$project` selects the returned fields.*

> `name: 1` yêu cầu MongoDB lấy field `name`.  
> *`name: 1` asks MongoDB for the `name` field.*

> `_id: 0` yêu cầu MongoDB bỏ field `_id`.  
> *`_id: 0` asks MongoDB to omit the `_id` field.*

> MongoDB tự thêm field `_id` cho mỗi document.  
> *MongoDB adds the `_id` field to every document.*

> Field này là khoá định danh.  
> *This field is an identifier key.*

> **$meta: vectorSearchScore — điểm số vector search**  
> ***$meta: vectorSearchScore — the vector search score***

> Cú pháp này lấy điểm số độ giống nhau.  
> *This syntax retrieves the similarity score.*

> `$vectorSearch` tính điểm cho mỗi kết quả.  
> *`$vectorSearch` calculates a score for each result.*

> Điểm cao biểu thị ý nghĩa gần hơn.  
> *A higher score indicates closer meaning.*

> `$meta` lấy dữ liệu đi kèm.  
> *`$meta` retrieves accompanying data.*

> Dữ liệu này được tạo trong quá trình tìm kiếm.  
> *This data is generated during the search.*

> Dữ liệu này không phải field có sẵn.  
> *This data is not a stored field.*

Kết quả sẽ có **Hoodie** đứng đầu.  
*The results will place **Hoodie** first.*

Hoodie là một chiếc áo nỉ ấm.  
*Hoodie is a warm fleece garment.*

Trong ba sản phẩm, nó gần nghĩa nhất.  
*It has the closest meaning among the three products.*

Câu truy vấn nói về quần áo ấm mùa đông.  
*The query describes warm winter clothing.*

Máy đã hiểu ý của câu truy vấn.  
*The machine has understood the query meaning.*

Câu truy vấn không trùng chữ với mô tả.  
*The query shares no words with the description.*

Phép màu trong mục 1.1 đã trở thành code.  
*The idea from Section 1.1 is now working code.*

## 2.6. Nối ứng dụng ↔ kỹ thuật cho dễ nhớ
*2.6. Connect applications with techniques for easier recall*

Giờ bạn đã có các công cụ cần thiết.  
*You now have the necessary tools.*

Hãy nối chúng với các ứng dụng trong Phần 1.  
*Connect them with the applications from Part 1.*

Các ứng dụng chỉ là biến thể của cùng một pipeline.  
*The applications are variations of one pipeline.*

Với **recommendation**, hệ thống tạo vector sở thích người dùng.  
*For **recommendation**, the system creates a user preference vector.*

Sở thích được tổng hợp từ lịch sử xem và mua.  
*The preference comes from viewing and purchase history.*

`$vectorSearch` tìm các vector sản phẩm gần nhất.  
*`$vectorSearch` finds the nearest product vectors.*

Các vector này gần vector sở thích người dùng.  
*These vectors are close to the user's preference vector.*

Recommendation là tìm hàng xóm gần nhất.  
*Recommendation is a nearest-neighbor search.*

Điểm xuất phát là vector sở thích của bạn.  
*The starting point is your preference vector.*

Với **e-commerce search**, hệ thống tạo vector câu tìm.  
*For **e-commerce search**, the system creates a query vector.*

`$vectorSearch` tìm trên vector mô tả sản phẩm.  
*`$vectorSearch` searches the product description vectors.*

Truy vấn có thể kèm `filter` theo giá.  
*The query can include a price `filter`.*

Truy vấn cũng có thể lọc theo kho.  
*The query can also filter by stock.*

Đây là quy trình trong Bước B.  
*This is the process from Step B.*

Với **chatbot/RAG**, hệ thống tạo vector câu hỏi.  
*For **chatbot/RAG**, the system creates a question vector.*

Hệ thống tìm các đoạn tài liệu gần nhất.  
*The system finds the nearest document passages.*

AI đọc các đoạn tài liệu đó.  
*The AI reads those document passages.*

Sau đó AI tạo câu trả lời.  
*The AI then generates an answer.*

Tất cả dùng cùng một bộ khung.  
*Every application uses the same framework.*

Bộ khung biến dữ liệu thành vector.  
*The framework converts data into vectors.*

Sau đó bộ khung tìm vector gần nhất.  
*The framework then finds the nearest vectors.*

Chỉ loại dữ liệu đầu vào thay đổi.  
*Only the input data type changes.*

## 2.7. ⚠️ Ba lỗi thường gặp
*2.7. ⚠️ Three common mistakes*

Phần này cũng trình bày cách tránh từng lỗi.  
*This section also explains each prevention method.*

Ba cái bẫy này bắt gần như mọi người mới.  
*These traps affect nearly every beginner.*

Bạn có thể tránh chúng bằng sự chuẩn bị.  
*You can avoid them through preparation.*

**Lỗi 1: Lưu tensor thay vì mảng.**  
***Mistake 1: Storing a tensor instead of an array.***

Bạn quên gọi `.arraySync()`.  
*You forget to call `.arraySync()`.*

Bạn đưa tensor trực tiếp vào document.  
*You put the tensor directly into the document.*

Document sẽ chứa một object tensor vô dụng.  
*The document will contain a useless tensor object.*

Vector search sẽ không tìm được kết quả đúng.  
*Vector search will not find correct results.*

Sau mỗi `embed`, hãy chuyển tensor thành mảng JS.  
*After each `embed`, convert the tensor into a JS array.*

Bạn có thể dùng `.arraySync()`.  
*You can use `.arraySync()`.*

Bạn cũng có thể dùng `await .array()`.  
*You can also use `await .array()`.*

**Lỗi 2: Số chiều không khớp.**  
***Mistake 2: Using mismatched dimensions.***

USE tạo vector 512 chiều.  
*USE creates 512-dimensional vectors.*

Bạn có thể vô tình khai `numDimensions: 1536`.  
*You may accidentally declare `numDimensions: 1536`.*

1536 là số chiều của một model OpenAI.  
*1536 is the dimension count of an OpenAI model.*

Khi đó index sẽ được dựng sai.  
*The index will then be built incorrectly.*

Vector search cũng sẽ bị hỏng.  
*Vector search will also fail.*

Số chiều phải khớp với model đang dùng.  
*The dimension count must match the current model.*

USE cần `numDimensions: 512`.  
*USE requires `numDimensions: 512`.*

OpenAI `text-embedding-3-small` cần 1536 chiều.  
*OpenAI `text-embedding-3-small` requires 1536 dimensions.*

Hãy luôn kiểm tra tài liệu của model.  
*Always check the model documentation.*

**Lỗi 3: Embed từng câu trong vòng lặp.**  
***Mistake 3: Embedding each sentence inside a loop.***

Bạn gọi `model.embed()` cho từng câu.  
*You call `model.embed()` for each sentence.*

Bạn đặt lời gọi đó trong một vòng `for`.  
*You place that call inside a `for` loop.*

Cách này chạy chậm.  
*This approach runs slowly.*

Cách này cũng dễ gây memory leak.  
*This approach can also cause a memory leak.*

Hãy dùng batch cho cả mảng câu.  
*Use a batch for the entire sentence array.*

Chỉ gọi `model.embed(mảng)` một lần.  
*Call `model.embed(array)` only once.*

## 2.8. ✅ Self-check Intermediate
*2.8. ✅ Intermediate self-check*

**Câu 1.**  
***Question 1.***

Tại sao phải gọi `.arraySync()` trước khi lưu?  
*Why must you call `.arraySync()` before storage?*

Kết quả đến từ `model.embed()`.  
*The result comes from `model.embed()`.*

> **Gợi ý**  
> ***Hint***

> `embed()` trả về tensor.  
> *`embed()` returns a tensor.*

> Tensor là kiểu riêng của TensorFlow.  
> *A tensor is a TensorFlow-specific type.*

> Tensor không phải mảng JS.  
> *A tensor is not a JS array.*

> MongoDB chỉ hiểu mảng số thường.  
> *MongoDB understands only normal numeric arrays.*

> Bạn phải mở tensor thành mảng trước.  
> *You must unpack the tensor into an array first.*

> Nếu không, MongoDB sẽ lưu dữ liệu rác.  
> *Otherwise, MongoDB will store useless data.*

> Hãy xem lại mục 2.3 và 2.4.  
> *Review Sections 2.3 and 2.4.*

**Câu 2.**  
***Question 2.***

USE tạo vector bao nhiêu chiều?  
*How many dimensions does USE create?*

`numDimensions` phải có giá trị nào?  
*What value must `numDimensions` use?*

Tại sao hai con số phải khớp nhau?  
*Why must the two numbers match?*

> **Gợi ý**  
> ***Hint***

> USE tạo vector 512 chiều.  
> *USE creates 512-dimensional vectors.*

> Index cần `numDimensions: 512`.  
> *The index needs `numDimensions: 512`.*

> Index phải chuẩn bị đúng số ô.  
> *The index must prepare the correct number of positions.*

> Số chiều lệch sẽ làm index sai.  
> *A mismatched dimension count breaks the index.*

> Hãy xem lại mục 2.5 và 2.7.  
> *Review Sections 2.5 and 2.7.*

**Câu 3.**  
***Question 3.***

Batch khác vòng lặp từng câu như thế nào?  
*How does batching differ from a sentence loop?*

> **Gợi ý**  
> ***Hint***

> Batch đưa cả mảng câu vào một lần.  
> *A batch submits the whole sentence array once.*

> Batch tận dụng tính toán song song.  
> *A batch uses parallel computation.*

> Batch chạy nhanh hơn.  
> *A batch runs faster.*

> Batch giảm nguy cơ memory leak.  
> *A batch reduces memory leak risk.*

> Vòng lặp gọi `embed()` nhiều lần.  
> *A loop calls `embed()` many times.*

> Hãy xem lại mục 2.4 và 2.7.  
> *Review Sections 2.4 and 2.7.*

Bạn đã có thể dùng vector trong MongoDB.  
*You can now use vectors in MongoDB.*

Điều kiện là bạn trả lời tốt ba câu.  
*The condition is a good answer to all three questions.*

Bây giờ chúng ta sẽ nhìn xuống dưới bề mặt.  
*Now we will look beneath the surface.*

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu)
*Part 3 — 🔴 ADVANCED*

> Phần này nhìn xuống dưới bề mặt.  
> *This part looks beneath the surface.*

> MongoDB thực sự lưu mảng số như thế nào?  
> *How does MongoDB actually store numeric arrays?*

> Tại sao hệ thống dùng cosine?  
> *Why does the system use cosine?*

> Tensor có một bẫy bộ nhớ nghiêm trọng.  
> *Tensors have a serious memory trap.*

> Mỗi thao tác cũng có một chi phí thực.  
> *Every operation also has a real cost.*

> Phần này vẫn giải thích mọi thuật ngữ.  
> *This part still explains every term.*

> Nội dung chỉ trở nên khó hơn.  
> *The material only becomes more difficult.*

## 3.1. MongoDB cất mảng vector ra sao?
*3.1. How does MongoDB store vector arrays?*

Phần này cũng trình bày một giới hạn ẩn.  
*This section also presents a hidden limit.*

Phần 1 gọi vector là một field mảng số.  
*Part 1 described a vector as a numeric array field.*

Bây giờ ta xem cách nó nằm trên đĩa.  
*Now we examine its disk representation.*

MongoDB dùng một định dạng nhị phân tên **BSON**.  
*MongoDB uses a binary format named **BSON**.*

> **BSON — JSON dạng nhị phân**  
> ***BSON — Binary JSON***

> BSON là viết tắt của *Binary JSON*.  
> *BSON stands for Binary JSON.*

> MongoDB dùng BSON để mã hoá dữ liệu.  
> *MongoDB uses BSON to encode data.*

> Dữ liệu được chuyển thành các byte.  
> *The data becomes a sequence of bytes.*

> Các byte được lưu trên đĩa.  
> *The bytes are stored on disk.*

> JSON là dạng chữ mà con người đọc được.  
> *JSON is a human-readable text format.*

> Ví dụ JSON là `{"name": "T-shirt"}`.  
> *An example of JSON is `{"name": "T-shirt"}`.*

> BSON là bản đóng gói dạng byte.  
> *BSON is the byte-packed form.*

> BSON gọn cho máy.  
> *BSON is compact for machines.*

> BSON cũng giúp máy xử lý nhanh.  
> *BSON also supports fast machine processing.*

> Bạn không cần viết BSON bằng tay.  
> *You do not need to write BSON manually.*

> MongoDB tự chuyển object thành BSON.  
> *MongoDB converts objects into BSON automatically.*

Trong BSON, vector là một `array of doubles`.  
*In BSON, a vector is an `array of doubles`.*

Đây là một mảng số kiểu `double`.  
*This is an array of `double` values.*

> **double — số thực độ chính xác kép**  
> ***double — a double-precision floating-point number***

> Một số `double` chiếm 8 byte.  
> *One `double` occupies 8 bytes.*

> Byte là đơn vị nhớ căn bản.  
> *A byte is a basic memory unit.*

> Từ `double` chỉ độ chính xác kép.  
> *The word `double` indicates double precision.*

> Kiểu này lưu số lẻ với độ chính xác cao.  
> *This type stores decimals with high precision.*

> Mỗi số cần 8 byte bộ nhớ.  
> *Each number requires 8 bytes of memory.*

Một vector USE có 512 số.  
*A USE vector contains 512 numbers.*

Mỗi số cần 8 byte.  
*Each number requires 8 bytes.*

Phép tính là `512 × 8 = 4096 byte`.  
*The calculation is `512 × 8 = 4096 bytes`.*

Giá trị này xấp xỉ 4KB cho mỗi vector.  
*This value is about 4KB per vector.*

Con số này chưa tính nén.  
*This number excludes compression.*

Hãy ghi nhớ mốc **~4KB/vector**.  
*Remember the **~4KB/vector** figure.*

Mốc này ảnh hưởng chi phí lưu trữ.  
*This figure affects storage cost.*

Mốc này cũng ảnh hưởng bộ nhớ.  
*This figure also affects memory usage.*

Tầng staff sẽ dùng lại con số này.  
*The staff-level section will reuse this figure.*

🧩 **[Ngoài bài gốc]: Giới hạn ẩn**  
*🧩 **[Outside the original lesson]: The hidden limit***

MongoDB giới hạn mỗi document ở mức **16MB**.  
*MongoDB limits each document to **16MB**.*

Một vector 4KB còn rất nhỏ.  
*A 4KB vector is still very small.*

Một document có thể chứa nhiều vector lớn.  
*A document can contain many large vectors.*

Ví dụ là một bài viết dài.  
*An example is a long article.*

Bài viết có thể được chia thành 500 đoạn.  
*The article may be split into 500 passages.*

Mỗi đoạn có thể có một vector.  
*Each passage may have one vector.*

`500 × 4KB` bằng khoảng `2MB`.  
*`500 × 4KB` equals about `2MB`.*

Kích thước này vẫn nằm trong giới hạn.  
*This size remains within the limit.*

Một model khác có thể tạo 3072 chiều.  
*Another model may create 3072 dimensions.*

Mỗi vector đó chiếm khoảng 24KB.  
*Each such vector occupies about 24KB.*

500 vector sẽ chiếm khoảng 12MB.  
*Five hundred vectors will occupy about 12MB.*

Con số này đã gần giới hạn 16MB.  
*This figure is near the 16MB limit.*

Bạn nên cân nhắc tách mỗi đoạn.  
*You should consider separating each passage.*

Mỗi đoạn có thể trở thành một document riêng.  
*Each passage can become a separate document.*

Đừng dồn mọi đoạn vào một document.  
*Do not pack every passage into one document.*

## 3.2. Vì sao dùng cosine?
*3.2. Why use cosine?*

Phần này cũng giải thích từ `normalized`.  
*This section also explains `normalized`.*

Đây là một phần hơi khó.  
*This is a somewhat difficult section.*

Sự khó khăn này là có thật.  
*The difficulty is real.*

Nó cũng gây ra nhiều nhầm lẫn.  
*It also causes considerable confusion.*

Chúng ta sẽ đi thật chậm.  
*We will proceed very slowly.*

Ta cần đo độ gần giữa hai vector.  
*We need to measure closeness between two vectors.*

Có nhiều phương pháp đo khác nhau.  
*Several measurement methods exist.*

Hai phương pháp là phổ biến nhất.  
*Two methods are the most common.*

**Cách 1: dot product — tích vô hướng.**  
***Method 1: dot product.***

> **dot product — tích vô hướng**  
> ***dot product — inner product***

> Dot product còn có tên là inner product.  
> *Dot product is also called inner product.*

> Phép tính nhân các số cùng vị trí.  
> *The calculation multiplies values at matching positions.*

> Sau đó phép tính cộng mọi tích lại.  
> *The calculation then sums every product.*

> Hai vector ví dụ là `[1, 2]` và `[3, 4]`.  
> *The example vectors are `[1, 2]` and `[3, 4]`.*

> Dot product bằng `1×3 + 2×4`.  
> *The dot product equals `1×3 + 2×4`.*

> Kết quả trung gian là `3 + 8`.  
> *The intermediate result is `3 + 8`.*

> Kết quả cuối cùng là `11`.  
> *The final result is `11`.*

> Phép tính tạo ra một con số duy nhất.  
> *The calculation produces one number.*

> Số lớn thường biểu thị hướng gần nhau hơn.  
> *A larger number often indicates closer directions.*

> Số lớn cũng có thể biểu thị độ mạnh lớn.  
> *A larger number can also indicate greater magnitude.*

**Cách 2: cosine similarity — độ tương đồng cosin.**  
***Method 2: cosine similarity.***

> **cosine similarity — độ tương đồng cosin**  
> ***cosine similarity — cosine-based similarity***

> Cosine similarity bắt đầu từ dot product.  
> *Cosine similarity starts with the dot product.*

> Sau đó nó chia cho độ dài hai vector.  
> *It then divides by both vector lengths.*

> Phép đo chỉ còn quan tâm tới góc.  
> *The measure then focuses only on the angle.*

> Phép đo không quan tâm tới độ dài.  
> *The measure ignores vector length.*

> Kết quả nằm trong khoảng -1 đến 1.  
> *The result ranges from -1 to 1.*

> Giá trị 1 biểu thị cùng hướng hoàn toàn.  
> *A value of 1 indicates identical direction.*

> Đây là mức giống nhau cao nhất.  
> *This is the highest similarity level.*

> Giá trị 0 biểu thị hai vector vuông góc.  
> *A value of 0 indicates perpendicular vectors.*

> Hai vector đó không liên quan.  
> *Those vectors are unrelated.*

> Giá trị -1 biểu thị hai hướng ngược nhau.  
> *A value of -1 indicates opposite directions.*

Cosine thường được chọn nhiều hơn.  
*Cosine is often chosen more frequently.*

Nó chỉ quan tâm tới hướng của vector.  
*It focuses only on vector direction.*

Hướng đại diện cho ý nghĩa.  
*Direction represents meaning.*

Cosine không bị đánh lừa bởi độ dài.  
*Cosine is not misled by vector length.*

Hai câu có thể cùng ý.  
*Two sentences may share the same meaning.*

Một câu có thể dài hơn câu kia.  
*One sentence may be longer than the other.*

Hai vector có thể có độ dài khác nhau.  
*The two vectors may have different lengths.*

Cosine bỏ qua khác biệt về độ dài.  
*Cosine ignores the length difference.*

Nó chỉ nhìn hướng của hai vector.  
*It examines only the two vector directions.*

Đây là điều semantic search cần.  
*This is what semantic search needs.*

USE tạo ra vector đã `normalized`.  
*USE produces `normalized` vectors.*

Đây là phần khó tiếp theo.  
*This is the next difficult point.*

> **normalized — đã chuẩn hoá**  
> ***normalized — adjusted to a standard length***

> Vector đã được chỉnh về độ dài 1.  
> *The vector has been adjusted to length 1.*

> Hãy hình dung mọi vector bị kéo hoặc nén.  
> *Imagine every vector being stretched or compressed.*

> Mọi vector có cùng một độ dài chuẩn.  
> *Every vector has the same standard length.*

> Độ dài chuẩn này bằng đúng 1.  
> *This standard length equals exactly 1.*

> Các vector chỉ còn khác nhau về hướng.  
> *The vectors then differ only by direction.*

Việc normalized tạo ra một hệ quả đẹp.  
*Normalization creates a useful consequence.*

Dot product và cosine cho cùng thứ tự.  
*Dot product and cosine produce the same ranking.*

Điều này đúng với vector đã normalized.  
*This holds for normalized vectors.*

Cosine bằng dot product chia cho hai độ dài.  
*Cosine equals dot product divided by both lengths.*

Mỗi độ dài đều bằng 1.  
*Each length equals 1.*

Mẫu số sẽ bằng `1 × 1`.  
*The denominator becomes `1 × 1`.*

Phép chia cho 1 không đổi kết quả.  
*Division by 1 does not change the result.*

Do đó dot product bằng cosine.  
*Therefore, dot product equals cosine.*

USE đã tạo vector normalized.  
*USE already creates normalized vectors.*

`cosine` và `dotProduct` cho kết quả tương đương.  
*`cosine` and `dotProduct` give equivalent results.*

`dotProduct` có thể nhanh hơn một chút.  
*`dotProduct` can be slightly faster.*

Nó bỏ được phép chia.  
*It avoids the division operation.*

Một cái bẫy vẫn tồn tại.  
*One trap still exists.*

Một model có thể chưa normalized.  
*A model may produce unnormalized vectors.*

Bạn có thể dùng dot product trực tiếp.  
*You may use dot product directly.*

Khi đó độ dài không được loại bỏ.  
*The vector lengths then remain unremoved.*

Kết quả sẽ sai một cách âm thầm.  
*The result will be silently incorrect.*

Hệ thống sẽ không báo lỗi.  
*The system will report no error.*

Thứ tự xếp hạng sẽ bị lệch.  
*The ranking order will become distorted.*

Vector có độ lớn cao sẽ được ưu tiên.  
*Vectors with larger magnitude will receive preference.*

Quy tắc an toàn là chọn `cosine`.  
*The safe rule is to choose `cosine`.*

Cosine tự xử lý khác biệt về độ dài.  
*Cosine handles length differences automatically.*

Nó đúng với model đã normalized.  
*It works with normalized models.*

Nó cũng đúng với model chưa normalized.  
*It also works with unnormalized models.*

## 3.3. Ví dụ chạy tay: tính cosine bằng số thật
*3.3. Manual example: calculate cosine with real numbers*

Đừng chỉ nghe định nghĩa.  
*Do not rely only on the definition.*

Ta sẽ tính tay một lần.  
*We will calculate it manually once.*

Ví dụ dùng vector 2 chiều.  
*The example uses two-dimensional vectors.*

Kích thước nhỏ giúp phép tính gọn hơn.  
*The small size keeps the calculation compact.*

Hai vector là `A = [3, 4]` và `B = [4, 3]`.  
*The two vectors are `A = [3, 4]` and `B = [4, 3]`.*

**Bước 1: Tính dot product.**  
***Step 1: Calculate the dot product.***

Phép tính là `3×4 + 4×3`.  
*The calculation is `3×4 + 4×3`.*

Kết quả là `12 + 12 = 24`.  
*The result is `12 + 12 = 24`.*

**Bước 2: Tính độ dài mỗi vector.**  
***Step 2: Calculate each vector length.***

Độ dài là căn bậc hai của tổng bình phương.  
*Length is the square root of the squared-value sum.*

- Độ dài A là `√(3² + 4²)`.  
  *The length of A is `√(3² + 4²)`.*

- Kết quả tiếp theo là `√(9 + 16)`.  
  *The next result is `√(9 + 16)`.*

- Độ dài A bằng `√25 = 5`.  
  *The length of A equals `√25 = 5`.*

- Độ dài B là `√(4² + 3²)`.  
  *The length of B is `√(4² + 3²)`.*

- Kết quả tiếp theo là `√(16 + 9)`.  
  *The next result is `√(16 + 9)`.*

- Độ dài B bằng `√25 = 5`.  
  *The length of B equals `√25 = 5`.*

**Bước 3: Tính cosine.**  
***Step 3: Calculate cosine.***

Cosine bằng dot product chia tích hai độ dài.  
*Cosine equals dot product divided by both lengths.*

Phép tính là `24 ÷ (5 × 5)`.  
*The calculation is `24 ÷ (5 × 5)`.*

Kết quả là `24 ÷ 25 = 0.96`.  
*The result is `24 ÷ 25 = 0.96`.*

Giá trị 0.96 rất gần 1.  
*The value 0.96 is very close to 1.*

Hai vector rất giống nhau về hướng.  
*The two vectors have very similar directions.*

Kết quả này là hợp lý.  
*This result is reasonable.*

`[3,4]` và `[4,3]` gần như đối xứng.  
*`[3,4]` and `[4,3]` are nearly symmetrical.*

Chúng chỉ lệch nhau một chút.  
*They differ only slightly.*

Bây giờ hãy thử hai hướng khác nhau.  
*Now try two different directions.*

Hai vector là `A = [1, 0]` và `C = [0, 1]`.  
*The two vectors are `A = [1, 0]` and `C = [0, 1]`.*

Dot product bằng `1×0 + 0×1`.  
*The dot product equals `1×0 + 0×1`.*

Kết quả của dot product là 0.  
*The dot product result is 0.*

Mỗi vector có độ dài 1.  
*Each vector has a length of 1.*

Cosine bằng `0 ÷ 1 = 0`.  
*Cosine equals `0 ÷ 1 = 0`.*

Hai vector vuông góc với nhau.  
*The two vectors are perpendicular.*

Chúng không liên quan với nhau.  
*They are unrelated.*

Kết quả này khớp với định nghĩa.  
*This result matches the definition.*

`$vectorSearch` thực hiện chính phép tính này.  
*`$vectorSearch` performs this exact calculation.*

Nó thực hiện phép tính hàng loạt.  
*It performs the calculation at scale.*

Vector thật có 512 chiều.  
*Real vectors have 512 dimensions.*

Ví dụ chỉ dùng 2 chiều.  
*The example uses only 2 dimensions.*

Bạn vừa tự thực hiện phép tính của hệ thống.  
*You just performed the system's calculation yourself.*

## 3.4. Cái bẫy chết người của TensorFlow.js
*3.4. The dangerous TensorFlow.js trap*

Bẫy này liên quan tới bộ nhớ tensor.  
*This trap concerns tensor memory.*

🧩 Mục này rất quan trọng.  
*🧩 This section is very important.*

Đây là lý do số một gây sập job embedding.  
*This is the main cause of embedding job crashes.*

Rủi ro xuất hiện ở quy mô lớn.  
*The risk appears at large scale.*

Hãy đọc phần này thật kỹ.  
*Read this section carefully.*

JavaScript có một cơ chế tự dọn rác.  
*JavaScript has an automatic cleanup mechanism.*

Cơ chế này tên là **garbage collector**.  
*This mechanism is called the **garbage collector**.*

> **garbage collector — bộ dọn rác**  
> ***garbage collector — an automatic memory cleaner***

> Tên viết tắt của nó là **GC**.  
> *Its abbreviation is **GC**.*

> GC tự thu hồi bộ nhớ không còn được dùng.  
> *GC reclaims unused memory automatically.*

> JavaScript bình thường dùng cơ chế này.  
> *Normal JavaScript uses this mechanism.*

> Bạn có thể tạo một mảng.  
> *You can create an array.*

> Sau đó bạn có thể bỏ tham chiếu tới nó.  
> *You can later drop its reference.*

> GC sẽ tự dọn mảng đó.  
> *GC will clean that array automatically.*

> Bạn không phải tự xử lý bộ nhớ.  
> *You do not need to manage that memory manually.*

Tensor của TensorFlow.js nằm ngoài tầm GC.  
*TensorFlow.js tensors remain outside GC's reach.*

Đây là điểm éo le.  
*This is the troublesome point.*

Tfjs ưu tiên tốc độ tính toán.  
*Tfjs prioritizes computation speed.*

Nó lưu tensor ngoài vùng nhớ JavaScript.  
*It stores tensors outside JavaScript memory.*

Tensor có thể nằm trong lõi C++.  
*Tensors may reside in the C++ core.*

Tensor cũng có thể nằm trên GPU.  
*Tensors may also reside on the GPU.*

GC của JavaScript không nhìn thấy vùng đó.  
*JavaScript GC cannot see that memory region.*

GC cũng không thể dọn vùng đó.  
*GC cannot clean that region either.*

Bạn có thể tạo tensor liên tục.  
*You may create tensors continuously.*

Bạn phải tự giải phóng chúng.  
*You must release them manually.*

Tensor chưa giải phóng sẽ chất đống.  
*Unreleased tensors will accumulate.*

Chúng sẽ chiếm hết RAM.  
*They will consume all available RAM.*

Chương trình sẽ sập vì hết bộ nhớ.  
*The program will crash from memory exhaustion.*

Lỗi này có tên **OOM**.  
*This error is called **OOM**.*

> **OOM — hết bộ nhớ**  
> ***OOM — Out Of Memory***

> OOM là viết tắt của *Out Of Memory*.  
> *OOM stands for Out Of Memory.*

> Chương trình yêu cầu thêm RAM.  
> *The program requests more RAM.*

> Hệ thống không còn RAM khả dụng.  
> *The system has no available RAM.*

> Chương trình buộc phải dừng.  
> *The program must terminate.*

> Một job có thể xử lý hàng triệu câu.  
> *A job may process millions of sentences.*

> Tensor chưa dọn sẽ gây OOM giữa chừng.  
> *Unreleased tensors will cause an OOM midway.*

> Đây giống như một quả bom hẹn giờ.  
> *This resembles a time bomb.*

> **memory leak — rò rỉ bộ nhớ**  
> ***memory leak — unreleased memory growth***

> Memory leak làm bộ nhớ tăng dần.  
> *A memory leak causes gradual memory growth.*

> Bộ nhớ không được trả lại cho hệ thống.  
> *The memory is not returned to the system.*

> Hiện tượng này giống một bồn nước rò.  
> *This behavior resembles a leaking water tank.*

> Bồn nước sẽ đầy dần.  
> *The tank will gradually fill.*

> Cuối cùng nước sẽ tràn.  
> *The water will eventually overflow.*

> Tensor chưa dọn tạo ra memory leak.  
> *Unreleased tensors create a memory leak.*

Bạn có hai cách dọn tensor.  
*You have two tensor cleanup methods.*

`.dispose()` giải phóng một tensor cụ thể.  
*`.dispose()` releases one specific tensor.*

`tf.tidy()` tự dọn các tensor bên trong.  
*`tf.tidy()` cleans tensors created inside its scope.*

Hãy so sánh đoạn XẤU và đoạn TỐT.  
*Compare the BAD and GOOD examples.*

```javascript
// ❌ XẤU: rò rỉ bộ nhớ khi lặp nhiều mẻ
// ❌ BAD: memory leak across many batches
for (const batch of batches) {
  const t = await model.embed(batch);   // tạo tensor mới mỗi vòng...
// Create a new tensor during every iteration.
  save(t.arraySync());                   // ...dùng xong nhưng KHÔNG dispose -> chất đống -> OOM
// Use the tensor without disposal, which causes accumulation and OOM.
}

// ✅ TỐT: dọn ngay sau khi dùng
// ✅ GOOD: clean the tensor immediately after use
for (const batch of batches) {
  const t   = await model.embed(batch);  // tạo tensor
// Create a tensor.
  const arr = t.arraySync();             // moi mảng số ra
// Extract the numeric array.
  t.dispose();                           // GIẢI PHÓNG tensor ngay -> RAM được trả lại
// RELEASE the tensor immediately and return its RAM.
  save(arr);                             // lưu mảng (mảng JS thì GC lo được, không cần dispose)
// Store the array because GC manages normal JS arrays.
}
```

> **batches — mảng các mẻ**  
> ***batches — an array of processing batches***

> Ta chia danh sách lớn thành nhiều mẻ nhỏ.  
> *We split a large list into small batches.*

> Mỗi mẻ có thể chứa vài chục câu.  
> *Each batch may contain several dozen sentences.*

> Hệ thống xử lý từng mẻ lần lượt.  
> *The system processes each batch sequentially.*

> Cách này tránh nạp mọi thứ cùng lúc.  
> *This approach avoids loading everything at once.*

> Bộ nhớ sẽ không bị nhồi đầy.  
> *The memory will not become overloaded.*

`tf.tidy()` có một lưu ý quan trọng.  
*`tf.tidy()` has one important limitation.*

Nó tự dispose mọi tensor bên trong.  
*It disposes every tensor inside its scope.*

Tính năng này rất tiện.  
*This feature is very convenient.*

Nó không dùng được với hàm async.  
*It cannot work with an async function.*

Hàm async có chứa `await`.  
*An async function contains `await`.*

`model.embed()` là một hàm async.  
*`model.embed()` is an async function.*

Pipeline embedding thường phải dispose thủ công.  
*An embedding pipeline usually requires manual disposal.*

Đoạn TỐT minh hoạ cách này.  
*The GOOD example demonstrates this approach.*

Chi tiết này thường làm người mới bối rối.  
*This detail often confuses beginners.*

🧩 **[Ngoài bài gốc]: Cách kiểm tra memory leak**  
*🧩 **[Outside the original lesson]: How to detect a memory leak***

Hãy gọi `tf.memory()`.  
*Call `tf.memory()`.*

Hàm này cho biết số tensor đang sống.  
*This function reports the live tensor count.*

Hàm này cũng báo số byte đang dùng.  
*This function also reports the used byte count.*

Hãy theo dõi số liệu qua từng mẻ.  
*Track the figures across each batch.*

Con số có thể tăng đều.  
*The numbers may rise continuously.*

Con số có thể không giảm.  
*The numbers may never decrease.*

Khi đó hệ thống đang memory leak.  
*The system then has a memory leak.*

Một lệnh `dispose` đang bị thiếu.  
*One `dispose` call is missing.*

`tf.memory()` là công cụ chẩn đoán quan trọng nhất.  
*`tf.memory()` is the primary diagnostic tool.*

Nó rất hữu ích cho job embedding phình bộ nhớ.  
*It is useful for a growing embedding job.*

## 3.5. Chi phí thực: store rẻ, index mới đắt
*3.5. Real cost: storage is cheap, indexing is expensive*

Phần 1 gộp store và index.  
*Part 1 grouped storage and indexing together.*

Tầng này phải tách hai việc.  
*This level must separate the two operations.*

Chi phí của chúng rất khác nhau.  
*Their costs differ greatly.*

Ta cần một công cụ để nói về chi phí.  
*We need one tool for discussing cost.*

> **Big-O — ký hiệu độ phức tạp**  
> ***Big-O — complexity notation***

> Big-O ước lượng công sức của một thao tác.  
> *Big-O estimates an operation's required work.*

> Công sức có thể là thời gian.  
> *The work may represent time.*

> Công sức cũng có thể là bộ nhớ.  
> *The work may also represent memory.*

> Mức công sức phụ thuộc kích thước dữ liệu N.  
> *The effort depends on data size N.*

> `O(1)` biểu thị công sức cố định.  
> *`O(1)` represents constant work.*

> Công sức này không phụ thuộc N.  
> *This work does not depend on N.*

> Đây thường là trường hợp nhanh nhất.  
> *This is usually the fastest case.*

> `O(N)` tăng theo tỉ lệ với N.  
> *`O(N)` grows proportionally with N.*

> Dữ liệu tăng gấp đôi.  
> *The data doubles.*

> Công sức cũng tăng gần gấp đôi.  
> *The work also nearly doubles.*

> `O(N·log N)` lớn hơn `O(N)` một chút.  
> *`O(N·log N)` grows slightly faster than `O(N)`.*

> Nó tăng nhanh hơn `O(N)`.  
> *It grows faster than `O(N)`.*

> Mức tăng vẫn thường chấp nhận được.  
> *The growth often remains acceptable.*

> Bạn chỉ cần cảm giác so sánh này.  
> *You only need this comparative intuition.*

**Store: chèn document.**  
***Store: insert a document.***

Mỗi lần chèn tốn khoảng `O(1)`.  
*Each insertion costs about `O(1)`.*

Công gần như cố định cho mỗi document.  
*The work is nearly constant per document.*

Việc chèn thường rất rẻ.  
*Insertion is usually very cheap.*

Mỗi index tạo thêm một chi phí phụ.  
*Every index adds an extra cost.*

Một document mới phải cập nhật mọi index.  
*A new document must update every index.*

Do đó nhiều index làm chèn chậm hơn.  
*Therefore, more indexes slow insertion.*

**Index build: dựng chỉ mục vector.**  
***Index build: construct a vector index.***

Công việc này đắt hơn nhiều.  
*This operation is much more expensive.*

Vector index thường dùng cấu trúc **HNSW**.  
*A vector index often uses the **HNSW** structure.*

> **HNSW — mạng lưới thế giới nhỏ phân tầng**  
> ***HNSW — Hierarchical Navigable Small World***

> HNSW là viết tắt của *Hierarchical Navigable Small World*.  
> *HNSW stands for Hierarchical Navigable Small World.*

> Đây là một cấu trúc dữ liệu dạng graph.  
> *This is a graph-based data structure.*

> Nó giúp tìm vector gần nhất rất nhanh.  
> *It finds the nearest vectors very quickly.*

> Nó không cần so với toàn bộ vector.  
> *It does not compare against every vector.*

> Hãy hình dung một mạng đường cao tốc nhiều tầng.  
> *Imagine a multilayer highway network.*

> Các tuyến đường nối các vector với nhau.  
> *The routes connect vectors with one another.*

> Truy vấn đi nhanh qua tầng cao.  
> *A query moves quickly through upper layers.*

> Sau đó truy vấn xuống các đường nhỏ.  
> *The query then descends to smaller roads.*

> Nó không cần đi bộ hỏi từng nhà.  
> *It does not need to visit every house.*

> Bạn không cần tự cài HNSW.  
> *You do not need to implement HNSW yourself.*

> MongoDB thực hiện công việc đó.  
> *MongoDB performs that work.*

> Bạn chỉ cần biết nền tảng của vector index.  
> *You only need to know the vector index foundation.*

Dựng HNSW tốn khoảng `O(N·log N)` thời gian.  
*Building HNSW costs about `O(N·log N)` time.*

Graph cũng cần RAM.  
*The graph also requires RAM.*

Đây thường là chi phí một lần.  
*This is usually a one-time cost.*

Chi phí lặp lại sau mỗi lần dựng lại.  
*The cost repeats after every rebuild.*

Hãy nhớ một câu ngắn.  
*Remember one short statement.*

Lưu dữ liệu thì rẻ.  
*Data storage is cheap.*

Index mới ngốn RAM và thời gian.  
*The index consumes RAM and time.*

Điều này tạo ra một **best practice**.  
*This creates a **best practice**.*

Best practice này áp dụng khi nạp dữ liệu lớn.  
*This best practice applies to large data loads.*

> **best practice khi bulk load**  
> ***best practice for bulk loading***

> Bulk load là nạp nhiều dữ liệu một lần.  
> *Bulk loading inserts a large data volume at once.*

> Hãy chèn toàn bộ data trước.  
> *Insert all data first.*

> Sau đó hãy dựng index.  
> *Build the index afterward.*

> Đừng cập nhật index sau từng lần chèn.  
> *Do not update the index after every insertion.*

> Cách cập nhật liên tục rất tốn kém.  
> *Continuous index updates are very expensive.*

> MongoDB Atlas dựng index bất đồng bộ.  
> *MongoDB Atlas builds indexes asynchronously.*

> Công việc chạy ở nền.  
> *The work runs in the background.*

> Vì vậy Atlas ít nhạy cảm hơn.  
> *Therefore, Atlas is less sensitive to this issue.*

> Một số database khác nhạy cảm hơn.  
> *Some other databases are more sensitive.*

> Cassandra là một ví dụ.  
> *Cassandra is one example.*

> Bạn có thể gặp Cassandra trong bài sau.  
> *You may encounter Cassandra in a later lesson.*

> Với Cassandra, hãy chèn trước rồi tạo index.  
> *With Cassandra, insert first and index afterward.*

## 3.6. Vì sao batch nhanh hơn?
*3.6. Why is batching faster?*

Đây là lời hứa từ Phần 2.  
*This is a promise from Part 2.*

Phần 2 chưa giải thích nguyên nhân.  
*Part 2 did not explain the reason.*

Bây giờ ta sẽ trả lời câu hỏi đó.  
*Now we will answer that question.*

Bước sinh embedding là bước **CPU-bound**.  
*Embedding generation is a **CPU-bound** step.*

Nó có thể là GPU-bound trên máy có GPU.  
*It can be GPU-bound on a GPU machine.*

> **CPU-bound — bị giới hạn bởi CPU**  
> ***CPU-bound — limited by CPU computation***

> Tốc độ phụ thuộc sức tính toán của CPU.  
> *The speed depends on CPU computing power.*

> Mạng không phải giới hạn chính.  
> *The network is not the main limit.*

> Ổ đĩa cũng không phải giới hạn chính.  
> *The disk is not the main limit.*

> Sinh vector cần nhiều phép nhân số.  
> *Vector generation requires many numeric multiplications.*

> Nó cũng cần nhiều phép cộng số.  
> *It also requires many numeric additions.*

> Đây là công việc thuần tính toán.  
> *This is a computation-heavy task.*

> Vì vậy công việc bị trói vào CPU.  
> *Therefore, the work is bound by the CPU.*

`insertMany` vào MongoDB là việc **I/O-bound**.  
*`insertMany` into MongoDB is an **I/O-bound** operation.*

Nó phụ thuộc tốc độ vào-ra dữ liệu.  
*It depends on data input-output speed.*

Mạng và ổ đĩa ảnh hưởng việc này.  
*The network and disk affect this operation.*

Một mẻ câu được đưa vào `model.embed()`.  
*A sentence batch is passed into `model.embed()`.*

TensorFlow sẽ dùng **vectorization**.  
*TensorFlow will use **vectorization**.*

> **vectorization — véc-tơ hoá**  
> ***vectorization — parallel numeric processing***

> Vectorization xử lý nhiều dữ liệu cùng lúc.  
> *Vectorization processes many data items simultaneously.*

> Nó thực hiện nhiều phép tính song song.  
> *It performs many calculations in parallel.*

> Nó không xử lý tuần tự từng mục.  
> *It does not process each item sequentially.*

> CPU hiện đại hỗ trợ cách làm này.  
> *Modern CPUs support this approach.*

> GPU cũng hỗ trợ cách làm này.  
> *GPUs also support this approach.*

> Một lệnh có thể xử lý cả lô số.  
> *One instruction can process a batch of numbers.*

> Một mẻ giúp tfjs sắp xếp phép toán.  
> *A batch helps tfjs organize the operations.*

> Tfjs tận dụng tốt khả năng phần cứng.  
> *Tfjs uses the hardware capabilities effectively.*

> Cách này nhanh hơn nhiều lần.  
> *This approach can be many times faster.*

> Lời gọi từng câu có chi phí khởi động.  
> *Each single-sentence call has startup overhead.*

> Chi phí đó lặp lại nhiều lần.  
> *That overhead repeats many times.*

Hãy embed theo mẻ lớn.  
*Embed with large batches.*

Một mẻ có thể chứa 32–128 câu.  
*A batch may contain 32–128 sentences.*

Cách này tạo throughput cao.  
*This approach produces high throughput.*

`insertMany` cũng dùng batch.  
*`insertMany` also uses batching.*

Nó giảm số round-trip qua mạng.  
*It reduces the number of network round-trips.*

Batch được dùng ở cả hai đầu.  
*Batching is used at both ends.*

Đây là chìa khoá của throughput.  
*This is the key to throughput.*

> **throughput — thông lượng**  
> ***throughput — completed work per unit of time***

> Throughput đo lượng việc hoàn thành theo thời gian.  
> *Throughput measures completed work over time.*

> Ví dụ là số câu mỗi giây.  
> *An example is sentences per second.*

> Throughput cao biểu thị nhiều việc hoàn thành nhanh.  
> *High throughput indicates rapid completion of more work.*

> Throughput khác với latency.  
> *Throughput differs from latency.*

> Latency đo độ trễ của một việc.  
> *Latency measures the delay of one operation.*

> Tầng staff sẽ phân biệt hai khái niệm.  
> *The staff-level section will distinguish these concepts.*

## 3.7. ⚠️ Edge case
*3.7. ⚠️ Edge cases*

Phần này trình bày các trường hợp biên.  
*This section presents boundary cases.*

> **edge case — trường hợp biên**  
> ***edge case — an unusual boundary condition***

> Edge case là một tình huống hiếm.  
> *An edge case is a rare situation.*

> Tình huống này thường bất thường.  
> *This situation is usually unusual.*

> Nó nằm ở mép của trường hợp bình thường.  
> *It lies at the edge of normal behavior.*

> Lập trình viên dễ bỏ quên edge case.  
> *Developers can easily overlook edge cases.*

> Hệ thống thường vỡ tại những điểm này.  
> *Systems often fail at these points.*

> Staff engineer nghĩ tới edge case từ sớm.  
> *A staff engineer considers edge cases early.*

> Họ xử lý chúng trước khi có sự cố.  
> *They handle them before failures occur.*

**Mô tả rỗng hoặc null.**  
***Empty or null descriptions.***

`model.embed("")` vẫn tạo một vector.  
*`model.embed("")` still creates a vector.*

Vector đó không có ý nghĩa hữu ích.  
*That vector has no useful meaning.*

Một batch có thể chứa mô tả rỗng.  
*A batch may contain an empty description.*

Khi đó bạn sẽ lưu rác vào database.  
*You will then store useless data in the database.*

Hãy validate dữ liệu trước khi embed.  
*Validate the data before embedding.*

Hãy loại bỏ mô tả rỗng.  
*Remove empty descriptions.*

Hãy loại bỏ giá trị null.  
*Remove null values.*

**Ngôn ngữ.**  
***Language.***

USE bản lite chủ yếu giỏi tiếng Anh.  
*The USE lite version mainly handles English well.*

Nó vẫn tạo vector cho tiếng Việt.  
*It still creates vectors for Vietnamese.*

Chất lượng vector có thể kém.  
*The vector quality may be poor.*

Kết quả tìm kiếm có thể bị lệch.  
*The search results may become inaccurate.*

Dữ liệu của bạn có thể đa ngôn ngữ.  
*Your data may be multilingual.*

Khi đó hãy dùng model multilingual.  
*Use a multilingual model in that case.*

USE-multilingual là một lựa chọn.  
*USE-multilingual is one option.*

BGE-M3 là một model hiện đại khác.  
*BGE-M3 is another modern model.*

Tầng staff sẽ trình bày model này.  
*The staff-level section will present this model.*

**Document vượt 16MB.**  
***A document exceeds 16MB.***

Mục 3.1 đã cảnh báo giới hạn này.  
*Section 3.1 already warned about this limit.*

Quá nhiều vector có thể làm document quá lớn.  
*Too many vectors can make a document too large.*

Quá nhiều field cũng gây vấn đề tương tự.  
*Too many fields can cause the same problem.*

MongoDB sẽ từ chối document đó.  
*MongoDB will reject that document.*

Hãy tách dữ liệu thành nhiều document nhỏ.  
*Split the data into smaller documents.*

**Đổi model về sau.**  
***Changing the model later.***

Đây là edge case tốn kém nhất.  
*This is the most expensive edge case.*

USE tạo vector 512 chiều.  
*USE creates 512-dimensional vectors.*

Một model mới có thể tạo số chiều khác.  
*A new model may create a different dimension count.*

Hai model dùng các hệ toạ độ khác nhau.  
*The two models use different coordinate systems.*

Vector của chúng không thể so sánh trực tiếp.  
*Their vectors cannot be compared directly.*

Tình huống này giống hai loại thước khác nhau.  
*This situation resembles two different measuring systems.*

Hai loại thước có đơn vị khác nhau.  
*The two measuring systems use different units.*

Đổi model yêu cầu re-embed toàn bộ dữ liệu.  
*Changing the model requires re-embedding all data.*

Bạn cũng phải đổi `numDimensions` của index.  
*You must also change the index `numDimensions`.*

Đây là một quyết định lớn.  
*This is a major decision.*

Tầng staff sẽ phân tích quyết định này.  
*The staff-level section will analyze this decision.*

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống & lãnh đạo kỹ thuật)
*Part 4: 🟣 STAFF LEVEL (Systems thinking and technical leadership)*

> Phần này phân biệt hai kiểu kỹ sư.  
> *This section distinguishes two types of engineers.*

> Kiểu thứ nhất *giỏi code*.  
> *The first type is skilled at coding.*

> Kiểu thứ hai *nghĩ được cả hệ thống*.  
> *The second type can think about the whole system.*

> Phần này ít nói về cú pháp.  
> *This section says little about syntax.*

> Phần này tập trung vào **quy mô, chi phí, đánh đổi và con người**.  
> *This section focuses on **scale, cost, trade-offs, and people**.*

> Mọi thuật ngữ vẫn được giải thích.  
> *Every term still receives an explanation.*

## 4.1. Sai lầm chí mạng: đừng embed ngay trong request
*4.1. A fatal mistake: do not embed inside the request*

Bài giảng gốc embed ngay trong script.  
*The original lesson embeds directly inside the script.*

Cách này hoàn hảo cho việc học.  
*This approach is perfect for learning.*

Cách này **sai ở production**.  
*This approach is **wrong in production**.*

> **production — môi trường chạy thật**.  
> ***production** means the live environment.*

> production là hệ thống phục vụ người dùng thật.  
> *Production is a system serving real users.*

> Môi trường thử nghiệm phục vụ việc học hoặc kiểm thử.  
> *A test environment supports learning or testing.*

> Cụm “sai ở production” có một ý nghĩa cụ thể.  
> *The phrase “wrong in production” has a specific meaning.*

> Cách làm đó ổn trong bản demo.  
> *The approach works in a demo.*

> Cách làm đó gây họa với dữ liệu lớn.  
> *The approach causes problems with large data.*

> Cách làm đó cũng gây họa cho người dùng thật.  
> *The approach also causes problems for real users.*

> **request — yêu cầu**.  
> ***request** means a request.*

> Một request là một lượt gọi tới hệ thống.  
> *A request is one call to the system.*

> Người dùng tạo ra lượt gọi này.  
> *A user creates this call.*

> Ví dụ là thao tác tìm kiếm và tải trang.  
> *Examples include searching and loading a page.*

> Mỗi request cần được trả lời nhanh.  
> *Every request needs a fast response.*

> Thời gian thường là vài chục đến vài trăm mili-giây.  
> *The time is usually tens to hundreds of milliseconds.*

> Một phản hồi chậm tạo ra cảm giác lag.  
> *A slow response creates noticeable lag.*

Sinh embedding cho cả kho hàng triệu sản phẩm là việc rất nặng.  
*Creating embeddings for millions of products is very demanding.*

Công việc này cũng mất nhiều thời gian.  
*This work also takes a long time.*

Bạn có thể nhét công việc này vào một request.  
*You can place this work inside a request.*

Request đó sẽ treo hàng phút.  
*The request will hang for minutes.*

Đó là một thảm họa.  
*That is a disaster.*

Đây là nguyên tắc số một ở tầm staff.  
*This is the first staff-level principle.*

**Hãy tách embedding của DỮ LIỆU khỏi luồng request.**  
***Separate DATA embedding from the request flow.***

**Hãy đặt công việc đó trong một offline pipeline chạy nền.**  
***Place that work in a background offline pipeline.***

> **offline pipeline — đường ống chạy ngoài luồng**.  
> ***offline pipeline** means an out-of-band pipeline.*

> Đây là một quy trình xử lý chạy ở nền.  
> *This is a background processing workflow.*

> Quy trình không chạy trong lúc người dùng chờ.  
> *The workflow does not run during the user wait.*

> Từ “offline” không có nghĩa là mất mạng.  
> *The word “offline” does not mean no network.*

> Từ này chỉ trạng thái không gắn với request cụ thể.  
> *This word describes independence from a specific request.*

> Quy trình có thể chạy theo lịch.  
> *The workflow can run on a schedule.*

> Ví dụ là một lần mỗi đêm.  
> *One example is a nightly run.*

> Quy trình cũng có thể chạy qua hàng đợi.  
> *The workflow can also run through a queue.*

> Quy trình có thể xử lý thong thả.  
> *The workflow can process work without user pressure.*

Người ta thường dùng **queue + worker** cho offline pipeline.  
*People often use a **queue plus workers** for an offline pipeline.*

> **queue — hàng đợi**.  
> ***queue** means a work queue.*

> Queue là danh sách các việc cần làm.  
> *A queue is a list of pending jobs.*

> Các việc được xếp thành hàng.  
> *The jobs wait in an ordered line.*

> Việc đến trước được xử lý trước.  
> *An earlier job receives earlier processing.*

> Kafka và SQS là các hệ thống queue phổ biến.  
> *Kafka and SQS are popular queue systems.*

> Bạn chỉ cần xem chúng là phần mềm giữ hàng đợi việc.  
> *You only need to view them as job queue software.*

> Ứng dụng đưa việc “hãy embed sản phẩm X” vào queue.  
> *The application puts “embed product X” into the queue.*

> Sau đó ứng dụng xử lý công việc khác.  
> *The application then handles other work.*

> **worker — công nhân xử lý nền**.  
> ***worker** means a background processing worker.*

> Worker là một tiến trình chạy nền.  
> *A worker is a background process.*

> Worker liên tục lấy việc từ queue.  
> *A worker continuously takes jobs from the queue.*

> Trong bài này, worker lấy sản phẩm ra.  
> *In this lesson, a worker retrieves products.*

> Worker embed sản phẩm theo mẻ.  
> *The worker embeds products in batches.*

> Worker ghi vector vào MongoDB.  
> *The worker writes vectors into MongoDB.*

> Nhiều worker có thể chạy song song.  
> *Multiple workers can run in parallel.*

> Cách này làm pipeline nhanh hơn.  
> *This approach makes the pipeline faster.*

Một tối ưu khổng lồ là **chỉ re-embed dữ liệu đã thay đổi**.  
*A huge optimization is **re-embedding only changed data**.*

> **re-embed — sinh lại embedding**.  
> ***re-embed** means creating an embedding again.*

> Bạn nên lưu một hash của đoạn text.  
> *You should store a hash of the text.*

> **hash — giá trị băm**.  
> ***hash** means a hash value.*

> Hash là một chuỗi ngắn được tính từ nội dung.  
> *A hash is a short string computed from content.*

> Nội dung thay đổi sẽ tạo hash khác.  
> *Changed content produces a different hash.*

> Hash giống dấu vân tay của văn bản.  
> *A hash resembles a text fingerprint.*

> Hệ thống so sánh hash trước bước embed.  
> *The system compares hashes before embedding.*

> Text không đổi sẽ giữ nguyên hash.  
> *Unchanged text keeps the same hash.*

> Hệ thống bỏ qua text đó.  
> *The system skips that text.*

> Hệ thống không cần embed lại text đó.  
> *The system does not need to embed that text again.*

> Cách này tiết kiệm lượng compute khổng lồ.  
> *This approach saves a huge amount of compute.*

> **compute — sức tính toán**.  
> ***compute** means computing power.*

> Trong ngữ cảnh này, compute cũng ngụ ý chi phí.  
> *In this context, compute also implies cost.*

> Chi phí đó dùng để trả cho sức tính toán.  
> *That cost pays for computing power.*

Đây là ranh giới vàng của kiến trúc.  
*This is the golden architectural boundary.*

**Embedding cho DỮ LIỆU chạy offline.**  
***DATA embedding runs offline.***

Cách này giống việc nấu sẵn.  
*This approach resembles advance preparation.*

**Embedding cho CÂU TRUY VẤN chạy realtime.**  
***QUERY embedding runs in real time.***

Cách này giống việc làm nóng khi khách gọi.  
*This approach resembles heating food after an order.*

Bạn không biết trước câu khách sẽ gõ.  
*You do not know the user's query beforehand.*

Câu truy vấn phải được embed ngay lúc đó.  
*The query must receive its embedding at that moment.*

Câu truy vấn thường chỉ là một câu ngắn.  
*The query is usually only one short sentence.*

Việc embed câu truy vấn thường nhanh.  
*Query embedding is usually fast.*

Cả kho data được nấu sẵn từ trước.  
*The entire data catalog receives advance processing.*

## 4.2. Chọn model embedding: USE có còn hợp không? 🧩
*4.2. Choosing an embedding model: is USE still suitable? 🧩*

USE ra đời năm 2018.  
*USE was released in 2018.*

USE tiện nhờ ba đặc điểm.  
*USE is convenient because of three characteristics.*

Các đặc điểm đó là **local, free và 512 chiều nhẹ**.  
*Those characteristics are **local execution, free use, and a light 512 dimensions**.*

USE **đã cũ**.  
*USE **is old**.*

Chất lượng ngữ nghĩa của USE thua xa các model 2026.  
*USE semantic quality trails far behind 2026 models.*

Ở tầm staff, chọn model là một quyết định kiến trúc.  
*At staff level, model selection is an architectural decision.*

Quyết định này có hệ quả dài hạn.  
*This decision has long-term consequences.*

Quyết định này không chỉ là chuyện gõ import.  
*This decision is not merely an import statement.*

🧩 **[Ngoài bài gốc] — Bức tranh model năm 2026**  
*🧩 **[Outside the original lesson] — The 2026 model landscape***

Thông tin này đã được tra cứu cập nhật.  
*This information received an updated review.*

| Model / Model | Số chiều / Dimensions | Điểm mạnh / Strengths | Điểm yếu / Weaknesses |
|---|---|---|---|
| **USE (tfjs)** | 512 | Local, free, nhẹ, chạy ngay trong Node / Local, free, light, runs directly in Node | Cũ từ 2018, chủ yếu tiếng Anh, chất lượng vừa / Old from 2018, mainly English, moderate quality |
| **BGE-M3** (self-host) | 1024 | Free, đa ngôn ngữ với hơn 100 ngôn ngữ, chất lượng ngang API thương mại / Free, multilingual with over 100 languages, quality comparable to commercial APIs | Phải tự host, cần GPU cho throughput cao / Requires self-hosting, needs a GPU for high throughput |
| **OpenAI text-embedding-3** (small/large) | 1536 hoặc tới 3072, có thể chỉnh / 1536 or up to 3072, configurable | Chất lượng cao, gọi API tiện, có thể chỉnh số chiều / High quality, convenient API, configurable dimensions | Trả phí theo token, gửi dữ liệu ra ngoài / Token-based cost, external data transfer |
| **Voyage 4** (voyage-4 / -lite / -nano) | Tuỳ biến / Configurable | Tối ưu retrieval, mạnh với code và kỹ thuật, native trong Atlas qua `autoEmbed`, cả họ dùng chung không gian vector, có thể index bằng model lớn rồi query bằng model nhỏ / Optimized for retrieval, strong for code and technical content, native in Atlas through `autoEmbed`, one shared vector space across the family, supports large-model indexing with small-model querying | Trả phí cho bản API / Paid API version |

> **token — đơn vị chữ dùng để đo độ dài hoặc tính tiền**.  
> ***token** means a text unit for length measurement or billing.*

> Một token có kích thước gần bằng một mẩu từ.  
> *A token has roughly the size of a word fragment.*

> Một từ tiếng Anh thường gồm 1–2 token.  
> *An English word usually contains 1–2 tokens.*

> Phí theo token tỉ lệ với lượng chữ đem đi embed.  
> *Token-based cost scales with the embedded text amount.*

> **self-host — tự vận hành**.  
> ***self-host** means operating the model yourself.*

> Bạn tự tải model về máy chủ của mình.  
> *You download the model onto your own server.*

> Cách này thay thế việc gọi API của người khác.  
> *This approach replaces calls to another provider's API.*

> Bạn kiểm soát dữ liệu.  
> *You control the data.*

> Bạn không trả phí theo token.  
> *You do not pay per token.*

> Bạn phải tự lo hạ tầng.  
> *You must manage the infrastructure yourself.*

> GPU là phần hạ tầng đặc biệt quan trọng.  
> *The GPU is a particularly important infrastructure component.*

**Quyết định kiểu staff** cần dựa trên hoàn cảnh.  
*A **staff-level decision** needs situational reasoning.*

Dữ liệu nhạy cảm phù hợp với self-host.  
*Sensitive data suits self-hosting.*

Nhu cầu siết chi phí dài hạn cũng phù hợp với self-host.  
*Long-term cost control also suits self-hosting.*

BGE-M3 là một lựa chọn self-host.  
*BGE-M3 is a self-hosted option.*

Bạn có thể cần chất lượng cao với cách triển khai nhanh.  
*You may need high quality with fast deployment.*

Bạn có thể chấp nhận trả phí.  
*You may accept paid usage.*

Bạn có thể chấp nhận gửi data ra ngoài.  
*You may accept external data transfer.*

OpenAI hoặc Voyage phù hợp với trường hợp này.  
*OpenAI or Voyage suits this case.*

Bạn có thể đang học bằng tiếng Anh.  
*You may be learning with English content.*

Bạn có thể đang làm prototype tiếng Anh.  
*You may be building an English prototype.*

Bạn có thể muốn giải pháp free tuyệt đối.  
*You may want a completely free solution.*

USE vẫn ổn cho trường hợp này.  
*USE remains suitable for this case.*

Luôn nhớ cái giá ẩn của việc đổi model.  
*Always remember the hidden cost of changing models.*

**Đổi model yêu cầu re-embed toàn bộ kho.**  
***Changing models requires re-embedding the entire catalog.***

**Đổi model cũng yêu cầu đổi `numDimensions`.**  
***Changing models also requires changing `numDimensions`.***

Đây là lý do bạn phải chọn kỹ ngay từ đầu.  
*This is the reason for careful early selection.*

Một lựa chọn sai có thể lộ ra sau một năm.  
*A bad choice may surface after one year.*

Việc sửa sai có thể re-embed hàng chục triệu bản ghi.  
*The correction may re-embed tens of millions of records.*

Công việc đó tốn tiền.  
*That work costs money.*

Công việc đó tốn thời gian.  
*That work takes time.*

## 4.3. Thiết kế một recommendation system (ứng dụng #1 của bài)
*4.3. Designing a recommendation system (the lesson's top application)*

Bài giảng xem recommendation là ứng dụng số một.  
*The lesson treats recommendation as the top application.*

Ta sẽ phác kiến trúc của hệ thống này.  
*We will outline this system architecture.*

Kiến trúc có ba mảnh.  
*The architecture has three components.*

**Item embeddings — vector cho từng món hàng hoặc nội dung.**  
***Item embeddings — vectors for each item or content unit.***

Một offline job embed đặc trưng của mỗi sản phẩm.  
*An offline job embeds each product's characteristics.*

Đặc trưng có thể gồm phần mô tả.  
*The characteristics may include the description.*

Đặc trưng đôi khi cũng gồm hình ảnh.  
*The characteristics may sometimes include images.*

Job lưu kết quả vào MongoDB.  
*The job stores the result in MongoDB.*

Job cũng tạo vector index.  
*The job also creates a vector index.*

Đây là phần “nấu sẵn”.  
*This is the advance preparation stage.*

Phần này cập nhật sau khi có hàng mới.  
*This stage updates after new product arrival.*

Phần này cũng cập nhật sau khi sản phẩm thay đổi.  
*This stage also updates after product changes.*

**User embeddings — vector cho từng người dùng.**  
***User embeddings — vectors for each user.***

Hệ thống tổng hợp vector từ lịch sử tương tác.  
*The system derives the vector from interaction history.*

Một ví dụ là trung bình vector của các món đã thích.  
*One example is the average vector of liked items.*

Một ví dụ khác là trung bình vector của các món đã mua.  
*Another example is the average vector of purchased items.*

Vector này đại diện cho “gu” của người dùng.  
*This vector represents the user's taste.*

Hệ thống cập nhật vector này định kỳ.  
*The system updates this vector periodically.*

**Serving — lúc phục vụ.**  
***Serving — the delivery stage.***

> **serving — phục vụ kết quả trực tuyến**.  
> ***serving** means online result delivery.*

> Đây là lúc hệ thống trả kết quả cho người dùng online.  
> *This is the moment of result delivery to an online user.*

> Hệ thống lấy vector “gu” của người dùng.  
> *The system retrieves the user's taste vector.*

> `$vectorSearch` tìm các item gần vector đó nhất.  
> *`$vectorSearch` finds items nearest to that vector.*

> Một `filter` loại bỏ sản phẩm hết hàng.  
> *A `filter` removes out-of-stock products.*

> Một `filter` cũng loại bỏ sản phẩm đã xem.  
> *A `filter` also removes previously viewed products.*

> Hệ thống trả về danh sách gợi ý.  
> *The system returns a recommendation list.*

Kiến trúc này có một đánh đổi đáng cân nhắc.  
*This architecture has a notable trade-off.*

> **trade-off — đánh đổi**.  
> ***trade-off** means a compromise.*

> Một trade-off cho bạn một lợi ích.  
> *A trade-off gives you one benefit.*

> Trade-off cũng lấy đi một lợi ích khác.  
> *The trade-off also removes another benefit.*

> Không có lựa chọn hoàn hảo.  
> *No perfect choice exists.*

> Tư duy staff yêu cầu nêu rõ trade-off.  
> *Staff thinking requires an explicit trade-off.*

> Tư duy staff cũng yêu cầu lựa chọn có chủ đích.  
> *Staff thinking also requires an intentional choice.*

> Tư duy staff không giả vờ có giải pháp thần thánh.  
> *Staff thinking does not pretend to offer a magical solution.*

Tính vector user realtime cho kết quả chính xác.  
*Real-time user vector computation gives accurate results.*

Vector realtime cũng giữ được độ tươi mới.  
*The real-time vector also stays fresh.*

Cách này tốn compute trong mỗi lần phục vụ.  
*This approach consumes compute during every serving request.*

**precompute — tính sẵn từ trước** tạo chi phí thấp hơn.  
***precompute — advance computation** creates lower cost.*

Kết quả precompute có thể hơi cũ.  
*A precomputed result may be slightly stale.*

Cách phổ biến là **precompute + cache**.  
*A common approach is **precompute plus cache**.*

> **precompute — tính sẵn trước để dùng sau**.  
> ***precompute** means advance computation for later use.*

> **cache — bộ nhớ đệm**.  
> ***cache** means temporary storage.*

> Cache giữ sẵn kết quả đã tính.  
> *A cache stores previously computed results.*

> Lần sử dụng sau lấy kết quả ngay.  
> *The next use retrieves the result immediately.*

> Hệ thống không cần tính lại kết quả đó.  
> *The system does not need to recompute that result.*

> Hệ thống precompute vector user.  
> *The system precomputes the user vector.*

> Hệ thống lưu vector đó trong cache.  
> *The system stores that vector in a cache.*

> Cách này tạo tốc độ phục vụ nhanh.  
> *This approach creates fast serving speed.*

> Vector có thể cũ vài giờ.  
> *The vector may be a few hours old.*

> Hệ thống chấp nhận độ cũ đó.  
> *The system accepts that staleness.*

## 4.4. Chi phí, độ trễ, độ tin cậy, giám sát
*4.4. Cost, latency, reliability, and monitoring*

Staff engineer phải trả lời câu hỏi về chi phí.  
*A staff engineer must answer cost questions.*

Staff engineer cũng phải trả lời câu hỏi về kiểu hỏng.  
*A staff engineer must also answer failure questions.*

Câu hỏi không chỉ là “hệ thống có chạy không”.  
*The question is not only “does the system run.”*

Có bốn góc nhìn chính.  
*There are four main perspectives.*

**Cost — chi phí.**  
***Cost — system expense.***

Khoản lớn nhất thường là compute cho embedding.  
*The largest expense is usually embedding compute.*

Chi phí này đặc biệt lớn với API tính tiền theo token.  
*This expense is especially large with token-based APIs.*

Khoản tiếp theo là RAM cho index HNSW.  
*The next expense is RAM for the HNSW index.*

Bạn có thể cắt chi phí bằng nhiều kỹ thuật.  
*You can reduce cost with several techniques.*

Kỹ thuật đầu tiên là chỉ embed dữ liệu đã đổi.  
*The first technique embeds only changed data.*

Mục 4.1 đã giải thích kỹ thuật này.  
*Section 4.1 explained this technique.*

Các kỹ thuật khác gồm batch, quantization và cache.  
*Other techniques include batching, quantization, and caching.*

> **quantization — lượng tử hoá**.  
> ***quantization** means vector quantization.*

> Quantization nén vector bằng ít bit hơn.  
> *Quantization compresses vectors with fewer bits.*

> Kiểu double dùng 8 byte cho mỗi số.  
> *The double type uses 8 bytes per number.*

> Một dạng nén có thể dùng 1 byte.  
> *A compressed form may use 1 byte.*

> Một dạng nén khác có thể dùng 1 bit.  
> *Another compressed form may use 1 bit.*

> Quantization làm giảm độ chính xác một chút.  
> *Quantization slightly reduces accuracy.*

> Quantization tiết kiệm rất nhiều bộ nhớ.  
> *Quantization saves substantial memory.*

> Quantization cũng tăng mạnh tốc độ tìm kiếm.  
> *Quantization also greatly improves search speed.*

> MongoDB 2026 hỗ trợ quantization tự động.  
> *MongoDB 2026 supports automatic quantization.*

> MongoDB hỗ trợ scalar quantization.  
> *MongoDB supports scalar quantization.*

> MongoDB cũng hỗ trợ binary quantization.  
> *MongoDB also supports binary quantization.*

> Quantization cứu chi phí RAM ở quy mô lớn.  
> *Quantization controls RAM cost at large scale.*

> Quy mô này có thể gồm hàng chục triệu vector.  
> *This scale may include tens of millions of vectors.*

**Latency — độ trễ.**  
***Latency — response delay.***

> **latency — thời gian hoàn thành một việc**.  
> ***latency** means the completion time of one task.*

> Latency khác throughput.  
> *Latency differs from throughput.*

> Throughput là số việc được xử lý mỗi giây.  
> *Throughput is the number of tasks processed per second.*

> Một lần tìm kiếm có thể mất 40ms.  
> *One search may take 40ms.*

> Con số 40ms mô tả latency.  
> *The 40ms figure describes latency.*

USE local cần khoảng ~10–50ms cho một query embedding.  
*Local USE needs about ~10–50ms for one query embedding.*

`$vectorSearch` cần thêm khoảng ~10–50ms.  
*`$vectorSearch` needs another ~10–50ms.*

USE local có một lợi thế thật sự trước model API.  
*Local USE has a real advantage over API models.*

USE local không có network latency.  
*Local USE has no network latency.*

Network latency đến từ cuộc gọi tới máy chủ bên ngoài.  
*Network latency comes from calls to an external server.*

USE local không gửi dữ liệu ra ngoài.  
*Local USE does not send data outside.*

Mỗi lần embed qua API cần một chuyến khứ hồi Internet.  
*Each API embedding needs an Internet round trip.*

Chuyến đi này cộng thêm hàng chục mili-giây.  
*This trip adds tens of milliseconds.*

Chuyến đi này đôi khi cộng thêm hàng trăm mili-giây.  
*This trip sometimes adds hundreds of milliseconds.*

**Reliability và failure modes — độ tin cậy và các kiểu hỏng.**  
***Reliability and failure modes — dependability and failure patterns.***

> **reliability — độ tin cậy**.  
> ***reliability** means system dependability.*

> Reliability mô tả khả năng chạy đúng theo thời gian.  
> *Reliability describes correct operation over time.*

> Reliability cũng mô tả khả năng tránh sự cố.  
> *Reliability also describes resistance to outages.*

> **failure mode — kiểu hỏng**.  
> ***failure mode** means a specific failure pattern.*

> Đây là một cách cụ thể khiến hệ thống hỏng.  
> *This is one specific way for a system to fail.*

> Việc liệt kê failure mode thể hiện tư duy staff.  
> *Listing failure modes demonstrates staff thinking.*

Bài này có vài failure mode đặc thù.  
*This lesson has several specific failure modes.*

Một job embedding có thể rò rỉ bộ nhớ.  
*An embedding job may leak memory.*

Nguyên nhân có thể là thiếu lệnh `dispose`.  
*A missing `dispose` call may be the cause.*

Job có thể gặp OOM giữa chừng.  
*The job may hit OOM during processing.*

Mục 3.4 đã phân tích lỗi này.  
*Section 3.4 analyzed this failure.*

Việc tải model có thể thất bại.  
*Model loading may fail.*

Hệ thống cần cơ chế retry.  
*The system needs a retry mechanism.*

Retry có nghĩa là thử lại.  
*Retry means another attempt.*

Hệ thống cũng có thể cần fallback.  
*The system may also need a fallback.*

Fallback là phương án dự phòng.  
*A fallback is a backup option.*

Việc đổi model có thể làm index cũ hỏng.  
*Changing the model may break the old index.*

Nguyên nhân là số chiều không khớp.  
*The cause is a dimension mismatch.*

**Monitoring — giám sát.**  
***Monitoring — system observation.***

> **monitoring — giám sát hệ thống**.  
> ***monitoring** means system observation.*

> Monitoring theo dõi các chỉ số sức khoẻ.  
> *Monitoring tracks health metrics.*

> Việc theo dõi diễn ra theo thời gian thực.  
> *The tracking occurs in real time.*

> Monitoring giúp phát hiện sự cố sớm.  
> *Monitoring helps detect incidents early.*

> Một hệ thống không có monitoring sẽ che giấu sự cố.  
> *A system without monitoring hides incidents.*

> Người dùng có thể phát hiện sự cố trước đội kỹ thuật.  
> *Users may discover the incident before the engineering team.*

Bạn nên theo dõi throughput embedding.  
*You should track embedding throughput.*

Chỉ số này đo số câu mỗi giây.  
*This metric measures sentences per second.*

Bạn nên theo dõi bộ nhớ tfjs.  
*You should track tfjs memory.*

`tf.memory()` cho biết số tensor đang sống.  
*`tf.memory()` reports the number of live tensors.*

Chỉ số này giúp cảnh báo rò rỉ.  
*This metric helps warn about leaks.*

Bạn nên theo dõi tỉ lệ embed thất bại.  
*You should track the embedding failure rate.*

Bạn cũng nên theo dõi độ tươi của item embeddings.  
*You should also track item embedding freshness.*

Bạn cũng nên theo dõi độ tươi của user embeddings.  
*You should also track user embedding freshness.*

Độ tươi cho biết tuổi của dữ liệu.  
*Freshness indicates the age of the data.*

Độ tươi cũng cho biết thời điểm cập nhật gần nhất.  
*Freshness also indicates the latest update time.*

## 4.5. Ảnh hưởng tổ chức: giải thích cho người không rành kỹ thuật
*4.5. Organizational impact: explaining the system to nontechnical people*

Đây là một kỹ năng staff thuần tuý.  
*This is a pure staff-level skill.*

Kỹ năng này dịch chuyện kỹ thuật thành chuyện kinh doanh.  
*This skill translates technical matters into business matters.*

Đừng nói câu sau với sếp sản phẩm.  
*Do not say the following sentence to a product leader.*

Đừng nói câu này với giám đốc.  
*Do not say this sentence to an executive.*

> “Chúng ta dùng tensor 512 chiều với cosine similarity.”  
> *“We use 512-dimensional tensors with cosine similarity.”*

Họ không quan tâm đến cách diễn đạt đó.  
*They do not care about that wording.*

Cách diễn đạt đó làm họ thấy mù mờ.  
*That wording creates confusion for them.*

Hãy dùng cách diễn đạt sau.  
*Use the following wording.*

> Mỗi sản phẩm được gắn một “dấu vân tay ý nghĩa”.  
> *Each product receives a “meaning fingerprint.”*

> Hệ thống dùng dấu vân tay đó để gợi ý đồ tương tự.  
> *The system uses that fingerprint for similar-item recommendations.*

> Khách có thể gõ một mô tả mơ hồ.  
> *A customer may type a vague description.*

> Hệ thống vẫn tìm được sản phẩm phù hợp.  
> *The system still finds a suitable product.*

> Khả năng này giữ khách ở lại lâu hơn.  
> *This capability keeps customers longer.*

> Khả năng này cũng giúp khách mua nhiều hơn.  
> *This capability also helps customers buy more.*

Cách nói trên gắn trực tiếp vào kết quả kinh doanh.  
*The wording above connects directly to business outcomes.*

Một kết quả là **conversion**.  
*One outcome is **conversion**.*

> **conversion — tỉ lệ chuyển đổi**.  
> ***conversion** means the conversion rate.*

> Đây là tỉ lệ khách ghé trở thành khách mua.  
> *This is the rate of visitors becoming buyers.*

Một kết quả khác là **engagement**.  
*Another outcome is **engagement**.*

> **engagement — mức độ tương tác**.  
> ***engagement** means the level of user interaction.*

> Chỉ số này phản ánh mức độ khách tương tác.  
> *This metric reflects customer interaction.*

> Chỉ số này cũng phản ánh thời gian khách ở lại.  
> *This metric also reflects customer retention time.*

Đây là ngôn ngữ dành cho người không kỹ thuật.  
*This is language for nontechnical people.*

Họ hiểu ngôn ngữ này.  
*They understand this language.*

Họ cũng quan tâm đến ngôn ngữ này.  
*They also care about this language.*

Staff phải nêu ra các chi phí ẩn.  
*A staff engineer must surface hidden costs.*

Cả tổ chức cần cùng quyết định các chi phí đó.  
*The whole organization needs a shared decision about those costs.*

Ai sẽ chạy job embedding?  
*Who will run the embedding job?*

Job sẽ chạy vào thời điểm nào?  
*When will the job run?*

Job sẽ tốn bao nhiêu compute?  
*How much compute will the job consume?*

Kế hoạch re-embed sau lần đổi model là gì?  
*What is the re-embedding plan after a model change?*

Quyết định self-host model không chỉ là quyết định kỹ thuật.  
*A self-hosting decision is not only technical.*

Quyết định dùng API cũng không chỉ là quyết định kỹ thuật.  
*An API decision is also not only technical.*

Các quyết định này liên quan đến ngân sách.  
*These decisions involve budget.*

Các quyết định này liên quan đến bảo mật dữ liệu.  
*These decisions involve data security.*

Các quyết định này cũng liên quan đến nhân sự.  
*These decisions also involve staffing.*

Self-host cần người vận hành GPU.  
*Self-hosting needs a GPU operator.*

Việc cân bằng các yếu tố này thuộc trách nhiệm staff.  
*Balancing these factors belongs to staff responsibility.*

Một junior thường chỉ tập trung vào code chạy.  
*A junior usually focuses only on working code.*

## 4.6. 📐 Câu hỏi system design mẫu + hướng trả lời staff
*4.6. 📐 Sample system design question and staff-level answer approach*

> **system design — thiết kế hệ thống**.  
> ***system design** means system architecture design.*

> Đây là một dạng câu hỏi phỏng vấn.  
> *This is an interview question type.*

> Câu hỏi yêu cầu bạn phác kiến trúc hệ thống lớn.  
> *The question asks for a large-system architecture outline.*

> Câu hỏi kiểm tra tư duy tổng thể.  
> *The question tests holistic thinking.*

> Câu hỏi không kiểm tra code lặt vặt.  
> *The question does not test minor coding details.*

> Câu trả lời staff đi theo một khung.  
> *A staff-level answer follows a framework.*

> Khung đó là **clarify → thiết kế → scale → trade-off**.  
> *The framework is **clarify → design → scale → trade-off**.*

**Đề bài:**  
***Prompt:***

> Thiết kế chức năng tìm kiếm sản phẩm cho một sàn thương mại điện tử.  
> *Design product search for an e-commerce marketplace.*

> Hãy thêm chức năng gợi ý “sản phẩm tương tự”.  
> *Add a “similar products” recommendation feature.*

> Sàn có 10 triệu SKU.  
> *The marketplace has 10 million SKUs.*

> Mỗi sản phẩm có mô tả và ảnh.  
> *Each product has a description and an image.*

> Dữ liệu được cập nhật hàng ngày.  
> *The data receives daily updates.*

> **SKU — mã đơn vị lưu kho**.  
> ***SKU** means Stock Keeping Unit.*

> SKU là mã định danh cho một loại hàng cụ thể.  
> *An SKU is an identifier for one specific product type.*

> Cụm “10 triệu SKU” chỉ 10 triệu mặt hàng khác nhau.  
> *The phrase “10 million SKUs” means 10 million distinct items.*

**Bước 1 — Clarify (làm rõ đề trước khi vẽ).**  
***Step 1 — Clarify the requirements before drawing.***

Staff không lao vào vẽ ngay.  
*A staff engineer does not start drawing immediately.*

Staff hỏi lại về loại tìm kiếm.  
*A staff engineer asks about the search type.*

Hệ thống cần tìm theo chữ không?  
*Does the system need text search?*

Hệ thống cần tìm theo ảnh không?  
*Does the system need image search?*

Hệ thống cần hỗ trợ cả hai không?  
*Does the system need both?*

Staff hỏi số sản phẩm thay đổi mỗi ngày.  
*A staff engineer asks about daily product changes.*

Staff hỏi về các bộ lọc cần thiết.  
*A staff engineer asks about required filters.*

Hệ thống có cần lọc theo giá không?  
*Does the system need price filtering?*

Hệ thống có cần lọc theo kho không?  
*Does the system need inventory filtering?*

Hệ thống có cần lọc theo thương hiệu không?  
*Does the system need brand filtering?*

Staff hỏi về mục tiêu latency.  
*A staff engineer asks about the latency target.*

Một mục tiêu ví dụ là dưới 100ms.  
*One example target is under 100ms.*

Các câu hỏi rõ ràng thể hiện sự hiểu biết.  
*Clear questions demonstrate understanding.*

Thiết kế phụ thuộc vào yêu cầu.  
*The design depends on the requirements.*

**Bước 2 — Embedding pipeline (offline).**  
***Step 2 — Offline embedding pipeline.***

Một job chạy mỗi đêm.  
*One job runs every night.*

Job chỉ embed sản phẩm mới.  
*The job embeds only new products.*

Job cũng embed sản phẩm vừa thay đổi.  
*The job also embeds recently changed products.*

Job so sánh hash của dữ liệu.  
*The job compares data hashes.*

Job bỏ qua sản phẩm không đổi.  
*The job skips unchanged products.*

Mô tả được chuyển thành text embedding.  
*The description becomes a text embedding.*

Ảnh được chuyển thành image embedding.  
*The image becomes an image embedding.*

Một model như CLIP có thể tạo image embedding.  
*A model such as CLIP can create image embeddings.*

> **CLIP — model embedding chung cho ảnh và chữ**.  
> ***CLIP** means a shared embedding model for images and text.*

> CLIP đưa ảnh vào một không gian vector.  
> *CLIP places images in a vector space.*

> CLIP cũng đưa chữ vào cùng không gian đó.  
> *CLIP also places text in the same space.*

> CLIP cho phép tìm ảnh bằng câu chữ.  
> *CLIP enables image search with text.*

> CLIP cũng cho phép tìm chữ bằng ảnh.  
> *CLIP also enables text search with images.*

> Bạn chỉ cần nhớ một ý.  
> *You only need to remember one point.*

> Có những model chuyên embed ảnh.  
> *Specialized image embedding models exist.*

> CLIP là ví dụ kinh điển.  
> *CLIP is the classic example.*

Pipeline ghi vector vào document MongoDB.  
*The pipeline writes vectors into MongoDB documents.*

Pipeline dùng queue.  
*The pipeline uses a queue.*

Pipeline dùng nhiều worker.  
*The pipeline uses multiple workers.*

Các worker xử lý theo mẻ.  
*The workers process data in batches.*

Worker phải `dispose` tensor.  
*The worker must `dispose` tensors.*

Cách này ngăn OOM.  
*This approach prevents OOM.*

Đây là bài học xương máu từ Phần 3.  
*This is the hard lesson from Part 3.*

**Bước 3 — Store + index.**  
***Step 3 — Store plus index.***

Vector nằm ngay trong document sản phẩm.  
*The vector stays inside the product document.*

Cách này tận dụng ưu điểm của MongoDB.  
*This approach uses a MongoDB advantage.*

Ưu điểm đó là vector nằm cạnh dữ liệu.  
*That advantage is vector and data co-location.*

Index khai `numDimensions` khớp model.  
*The index sets `numDimensions` to match the model.*

Index khai `price` là field `filter`.  
*The index declares `price` as a `filter` field.*

Index khai `brand` là field `filter`.  
*The index declares `brand` as a `filter` field.*

Index khai `inStock` là field `filter`.  
*The index declares `inStock` as a `filter` field.*

Các field này hỗ trợ pre-filter.  
*These fields support pre-filtering.*

**Bước 4 — Serving.**  
***Step 4 — Serving.***

Câu tìm có thể là chữ.  
*The search query may be text.*

Câu tìm cũng có thể là ảnh.  
*The search query may also be an image.*

Hệ thống embed câu tìm theo realtime.  
*The system embeds the query in real time.*

Hệ thống dùng đúng model đã dùng lúc lưu.  
*The system uses the same storage-time model.*

`$vectorSearch` tìm các vector gần nhất.  
*`$vectorSearch` finds the nearest vectors.*

Pre-filter loại bỏ dữ liệu không phù hợp.  
*Pre-filtering removes unsuitable data.*

Hệ thống trả kết quả.  
*The system returns the results.*

Có một mẹo cho “sản phẩm tương tự”.  
*There is one trick for “similar products.”*

Hệ thống lấy embedding của sản phẩm đang xem.  
*The system takes the current product embedding.*

Embedding đó trở thành query vector.  
*That embedding becomes the query vector.*

Hệ thống không cần tính vector mới.  
*The system does not need a new vector computation.*

**Bước 5 — Scale + trade-off.**  
***Step 5 — Scale plus trade-offs.***

> **scale — mở rộng quy mô**.  
> ***scale** means increasing system capacity.*

> Scale giúp hệ thống gánh nhiều dữ liệu hơn.  
> *Scaling helps the system handle more data.*

> Scale cũng giúp hệ thống gánh nhiều người dùng hơn.  
> *Scaling also helps the system handle more users.*

> Scale dọc dùng máy mạnh hơn.  
> *Vertical scaling uses a stronger machine.*

> Scale ngang dùng thêm nhiều máy.  
> *Horizontal scaling uses more machines.*

> **bottleneck — điểm nghẽn**.  
> ***bottleneck** means the system constraint.*

> Bottleneck là chỗ chậm nhất trong hệ thống.  
> *A bottleneck is the slowest system component.*

> Chỗ này kìm tốc độ của toàn hệ thống.  
> *This component limits the whole system speed.*

> Bottleneck giống cổ chai.  
> *A bottleneck resembles a bottle neck.*

> Cổ chai làm nước chảy chậm.  
> *A bottle neck slows water flow.*

Bạn nên tính nhanh trước mặt người phỏng vấn.  
*You should calculate quickly before the interviewer.*

10 triệu vector × 4KB xấp xỉ **40GB**.  
*Ten million vectors × 4KB is about **40GB**.*

Con số này chỉ tính riêng vector.  
*This figure covers vectors alone.*

RAM có thể trở nên căng.  
*RAM may become constrained.*

Quantization có thể nén dữ liệu.  
*Quantization can compress the data.*

Các sản phẩm bán chạy thuộc nhóm top.  
*Popular products belong to the top group.*

Hệ thống precompute “sản phẩm tương tự” cho nhóm này.  
*The system precomputes “similar products” for this group.*

Hệ thống cache kết quả đó.  
*The system caches that result.*

Cách này cho tốc độ phục vụ tức thì.  
*This approach provides immediate serving speed.*

Phần long-tail gồm vô số sản phẩm ít người xem.  
*The long tail contains countless rarely viewed products.*

Hệ thống tính kết quả long-tail lúc cần.  
*The system computes long-tail results on demand.*

Mức recall mục tiêu có thể khoảng ~97%.  
*The target recall may be about ~97%.*

> **recall — độ bao phủ kết quả đúng**.  
> ***recall** means coverage of correct results.*

> Recall đo tỉ lệ kết quả gần nhất được tìm đúng.  
> *Recall measures the share of true nearest results found.*

> `$vectorSearch` dùng cách tìm gần đúng ANN.  
> *`$vectorSearch` uses approximate ANN search.*

> Cách này đổi một phần chính xác lấy tốc độ.  
> *This approach trades some accuracy for speed.*

> ANN có thể bỏ sót vài kết quả.  
> *ANN may miss some results.*

> Recall 97% nghĩa là hệ thống bắt được 97%.  
> *A 97% recall means the system captures 97%.*

> Tỉ lệ này tính trên số kết quả đáng ra phải bắt.  
> *This rate uses all expected results as the base.*

> Đây là trade-off giữa tốc độ và chính xác.  
> *This is the trade-off between speed and accuracy.*

> Phần 2 đã mô tả trade-off này qua `numCandidates`.  
> *Part 2 described this trade-off through `numCandidates`.*

> **ANN — Approximate Nearest Neighbor**.  
> ***ANN** means Approximate Nearest Neighbor.*

> ANN là cách tìm nhanh.  
> *ANN is a fast search method.*

> ANN chấp nhận sai sót nhỏ.  
> *ANN accepts small errors.*

> **ENN — Exact Nearest Neighbor**.  
> ***ENN** means Exact Nearest Neighbor.*

> ENN cho độ chính xác tuyệt đối.  
> *ENN gives exact accuracy.*

> ENN phải quét toàn bộ dữ liệu.  
> *ENN must scan all data.*

> ENN chạy chậm.  
> *ENN runs slowly.*

> HNSW là một thuật toán ANN.  
> *HNSW is an ANN algorithm.*

> MongoDB hỗ trợ cả ANN và ENN.  
> *MongoDB supports ANN and ENN.*

> Production gần như luôn dùng ANN.  
> *Production almost always uses ANN.*

**Câu chốt ăn điểm** có thể dùng cách diễn đạt sau.  
*A **high-scoring closing statement** can use the following wording.*

> Tôi embed offline chỉ những dữ liệu đã thay đổi.  
> *I embed only changed data offline.*

> Cách này cắt giảm chi phí.  
> *This approach reduces cost.*

> Tôi giữ vector nằm cạnh dữ liệu.  
> *I keep vectors beside the data.*

> Cách này hỗ trợ lọc giá và kho trong cùng truy vấn.  
> *This approach supports price and inventory filtering in one query.*

> Tôi cache “sản phẩm tương tự” cho nhóm ít truy cập.  
> *I cache “similar products” for the low-traffic group.*

Câu trả lời có ba ý chính.  
*The answer has three main points.*

Ý đầu tiên là tách offline và realtime.  
*The first point separates offline and real-time work.*

Ý thứ hai là chỉ re-embed dữ liệu đã đổi.  
*The second point re-embeds only changed data.*

Ý thứ ba tận dụng vector nằm cạnh dữ liệu trong MongoDB.  
*The third point uses MongoDB vector and data co-location.*

Ba ý này thể hiện tư duy staff.  
*These three points demonstrate staff-level thinking.*

Cách tư duy này vượt xa việc chỉ gọi API.  
*This thinking goes beyond merely calling an API.*

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN (Interview Cheatsheet)
*Part 5: 🎯 INTERVIEW REVIEW (Interview Cheatsheet)*

> Phần này hỗ trợ ôn nhanh trước buổi phỏng vấn.  
> *This section supports quick review before an interview.*

> Các phần trước đã giải thích mọi thuật ngữ.  
> *The earlier sections explained every term.*

> Phần này chỉ là bản rút gọn để tra cứu.  
> *This section is only a compact reference.*

## 5.1. Keywords bắt buộc nhớ
*5.1. Required keywords*

| Keyword / Keyword | Định nghĩa 1 dòng / One-line definition |
|---|---|
| **embedding** | Vector đại diện cho ý nghĩa của câu, ảnh hoặc vật / A vector representing the meaning of a sentence, image, or object |
| **vector / semantic search** | Tìm theo ý nghĩa qua các vector gần nhau, không tìm theo mặt chữ / Search by meaning through nearby vectors, not surface text |
| **unstructured data** | Dữ liệu không có dạng bảng, gồm văn bản tự do, ảnh, video và hành vi / Non-tabular data, including free text, images, video, and behavior |
| **document / field / collection** | Bản ghi, thuộc tính trong bản ghi, nhóm nhiều bản ghi / A record, a record property, a group of records |
| **TensorFlow.js (tfjs)** | Thư viện chạy model học máy bằng JavaScript / A library for running machine learning models with JavaScript |
| **`tfjs-node`** | Bản Node dùng lõi C++, nhanh hơn tfjs thuần JavaScript / The Node version with a C++ core, faster than pure JavaScript tfjs |
| **USE** | Universal Sentence Encoder, model biến câu thành vector 512 chiều, local và free / Universal Sentence Encoder, a local and free model producing 512-dimensional sentence vectors |
| **model.embed(texts)** | Trả về tensor `[n, 512]`, không trả về mảng JavaScript / Returns a `[n, 512]` tensor, not a JavaScript array |
| **tensor** | Kiểu dữ liệu số của TensorFlow, cần chuyển thành mảng trước khi lưu / TensorFlow numerical data type, requires array conversion before storage |
| **`.arraySync()` / `.array()`** | Chuyển tensor thành mảng JavaScript để lưu vào MongoDB / Converts a tensor into a JavaScript array for MongoDB storage |
| **`.dispose()` / `tf.tidy()`** | Giải phóng bộ nhớ tensor, tránh memory leak và OOM / Releases tensor memory, prevents memory leaks and OOM |
| **`insertMany`** | Chèn nhiều document trong một batch, giảm round-trip / Inserts many documents in one batch, reduces round trips |
| **BSON** | Định dạng nhị phân của MongoDB, vector là array of doubles khoảng 4KB cho 512 chiều / MongoDB binary format, stores a 512-dimensional vector as an array of doubles around 4KB |
| **numDimensions** | Số chiều của index, phải khớp model, USE dùng 512 / Index dimension count, must match the model, USE uses 512 |
| **cosine / dot product** | Cách đo độ giống, hai phép tương đương với vector USE đã normalized / Similarity measures, equivalent for normalized USE vectors |
| **normalized** | Vector có độ dài bằng 1, dot product bằng cosine / A vector with length 1, making dot product equal cosine |
| **HNSW / ANN** | Cấu trúc và thuật toán tìm gần đúng rất nhanh, đổi recall lấy tốc độ / Fast approximate search structure and algorithm, trades recall for speed |
| **`$vectorSearch`** | Giai đoạn aggregation của MongoDB dùng để tìm vector gần nhất / MongoDB aggregation stage for nearest-vector search |
| **numCandidates / limit** | Số ứng viên được xét, số kết quả được trả, tạo trade-off giữa chính xác và tốc độ / Candidate count, result count, creates an accuracy and speed trade-off |
| **quantization** | Nén vector bằng ít bit hơn để tiết kiệm RAM và tăng tốc / Compresses vectors with fewer bits for lower RAM use and higher speed |
| **offline embedding pipeline** | Sinh embedding cho data theo batch ngoài luồng request / Creates data embeddings in batches outside the request flow |
| **recommendation system** | Gợi ý item gần vector “gu” của người dùng / Recommends items near the user's taste vector |
| **latency vs throughput** | Thời gian cho một việc, số việc mỗi giây / Time for one task, tasks per second |

## 5.2. Core concepts (nếu chỉ được nhớ vài điều)
*5.2. Core concepts (the essential points)*

1. Vector được lưu ngay trong document.  
   *A vector is stored directly inside the document.*

   Vector có dạng một field mảng số.  
   *The vector has the form of a numeric array field.*

   Vector không cần một kho riêng.  
   *The vector does not need a separate store.*

2. Các ứng dụng gồm recommendation và e-commerce search.  
   *The applications include recommendation and e-commerce search.*

   Các ứng dụng cũng gồm content retrieval và image/video search.  
   *The applications also include content retrieval and image/video search.*

   Chatbot và RAG cũng thuộc nhóm ứng dụng này.  
   *Chatbots and RAG also belong to this application group.*

   Tất cả ứng dụng xử lý **unstructured data**.  
   *All applications process **unstructured data**.*

   Các ứng dụng tìm theo **ý nghĩa**.  
   *The applications search by **meaning**.*

3. Pipeline Node đi theo một chuỗi cố định.  
   *The Node pipeline follows a fixed sequence.*

   Chuỗi đó là `load USE → embed(descriptions) → .arraySync() → ghép vào doc → insertMany`.  
   *The sequence is `load USE → embed(descriptions) → .arraySync() → attach to docs → insertMany`.*

4. `model.embed()` trả về **tensor**.  
   *`model.embed()` returns a **tensor**.*

   Kết quả không phải mảng JavaScript.  
   *The result is not a JavaScript array.*

   Bạn phải chuyển tensor thành mảng trước khi lưu.  
   *You must convert the tensor into an array before storage.*

5. USE tạo vector **512 chiều**.  
   *USE creates **512-dimensional** vectors.*

   Index phải dùng `numDimensions: 512`.  
   *The index must use `numDimensions: 512`.*

   Vector USE đã normalized.  
   *USE vectors are normalized.*

   Cosine xấp xỉ dot product trong trường hợp này.  
   *Cosine approximately equals dot product in this case.*

6. `.dispose()` và `tf.tidy()` giải phóng bộ nhớ tensor.  
   *`.dispose()` and `tf.tidy()` release tensor memory.*

   Các công cụ này tránh memory leak.  
   *These tools prevent memory leaks.*

   Memory leak là bẫy lớn nhất của tfjs ở quy mô lớn.  
   *Memory leaks are the biggest tfjs trap at large scale.*

7. Bạn nên dùng batch trong bước embed.  
   *You should use batching during embedding.*

   Bạn cũng nên dùng batch trong bước insert.  
   *You should also use batching during insertion.*

   Đừng xử lý từng phần tử trong vòng lặp.  
   *Do not process every element in a loop.*

8. Production cần embed data theo offline pipeline.  
   *Production needs data embedding through an offline pipeline.*

   Pipeline chỉ re-embed dữ liệu đã đổi.  
   *The pipeline re-embeds only changed data.*

   Query được embed theo realtime.  
   *The query receives real-time embedding.*

9. Đổi embedding model yêu cầu re-embed toàn bộ.  
   *Changing the embedding model requires full re-embedding.*

   Việc đổi cũng yêu cầu cập nhật `numDimensions`.  
   *The change also requires a `numDimensions` update.*

   Bạn phải chọn model kỹ từ đầu.  
   *You must choose the model carefully from the start.*

10. Store có chi phí gần O(1).  
    *Storage has nearly O(1) cost.*

    Store rất rẻ.  
    *Storage is very cheap.*

    Index HNSW mới là phần ngốn RAM.  
    *The HNSW index is the RAM-intensive part.*

    Index HNSW cũng ngốn thời gian.  
    *The HNSW index also consumes time.*

    Chi phí index gần O(N·log N).  
    *Index cost is about O(N·log N).*

## 5.3. Mental models / analogy (để trả lời trôi chảy, gây ấn tượng)
*5.3. Mental models and analogies (for fluent, impressive answers)*

- Vector giống một dấu vân tay ý nghĩa gắn vào document.  
  *A vector resembles a meaning fingerprint attached to a document.*

- Cách này giống việc dán nhãn toạ độ lên mỗi món hàng.  
  *This resembles attaching a coordinate label to every item.*

- Tìm kiếm giống việc so sánh các nhãn toạ độ.  
  *Search resembles comparing coordinate labels.*

- Tensor giống một món đồ mượn từ thư viện.  
  *A tensor resembles an item borrowed from a library.*

- Bạn phải trả món đồ bằng `dispose` sau khi dùng.  
  *You must return the item with `dispose` after use.*

- RAM sẽ đầy sau nhiều lần không trả tensor.  
  *RAM will fill after many unreturned tensors.*

- Kết quả cuối cùng là OOM.  
  *The final result is OOM.*

- Embed offline giống việc nấu sẵn data.  
  *Offline embedding resembles preparing data in advance.*

- Embed realtime giống việc làm nóng query khi khách gọi.  
  *Real-time embedding resembles heating a query after an order.*

- Recommendation là tìm hàng xóm gần nhất của vector “gu”.  
  *Recommendation finds the nearest neighbors of a taste vector.*

- Không gian nội dung giống một bản đồ.  
  *The content space resembles a map.*

- Cosine chỉ nhìn hướng của vector.  
  *Cosine only considers vector direction.*

- Cosine bỏ qua độ dài của vector.  
  *Cosine ignores vector length.*

- Cách này tránh ảnh hưởng từ câu dài hoặc ngắn.  
  *This approach avoids effects from long or short sentences.*

## 5.4. Code cần thuộc lòng
*5.4. Essential code to memorize*

**(a) Sinh embedding và lưu bằng Node:**  
**(a) Generate embeddings and store them with Node:**

Đây là phiên bản rút gọn.  
*This is the shortened version.*

```javascript
const model   = await use.load();
const t       = await model.embed(descriptions);  // tensor [n,512]
// tensor [n,512]
const vectors = t.arraySync();                     // -> mảng JS
// -> JavaScript array
t.dispose();                                       // dọn bộ nhớ tensor
// release tensor memory
const docs = productData.map((p, i) => ({ ...p, embedding: vectors[i] }));
await col.insertMany(docs);
```

**(b) Tạo index cho USE với 512 chiều:**  
**(b) Create an index for USE with 512 dimensions:**

```javascript
await col.createSearchIndex({
  name: "vector_index", type: "vectorSearch",
  definition: { fields: [
    { type: "vector", path: "embedding", numDimensions: 512, similarity: "cosine" }
  ]}
});
```

**(c) Tính cosine bằng tay:**  
**(c) Calculate cosine manually:**

Interviewer rất hay yêu cầu đoạn code này.  
*Interviewers often request this code.*

Yêu cầu này cũng áp dụng với JavaScript.  
*This request also applies to JavaScript.*

```javascript
const cosine = (a, b) => {
  let dot = 0, na = 0, nb = 0;
  for (let i = 0; i < a.length; i++) {
    dot += a[i] * b[i];   // tích vô hướng
    // dot product
    na  += a[i] ** 2;      // bình phương độ dài a
    // squared length of a
    nb  += b[i] ** 2;      // bình phương độ dài b
    // squared length of b
  }
  return dot / (Math.sqrt(na) * Math.sqrt(nb));  // chia cho tích hai độ dài
  // divide by the product of both lengths
};
```

## 5.5. Câu hỏi phỏng vấn thường gặp và gợi ý trả lời
*5.5. Common interview questions and answer hints*

**1. "Vector search dùng vào việc gì trong thực tế?"**  
**1. "What is vector search used for in practice?"**

> Recommendation là một ứng dụng phổ biến.  
> *Recommendation is a common application.*
>
> E-commerce search là một ứng dụng phổ biến.  
> *E-commerce search is a common application.*
>
> Content retrieval là một ứng dụng phổ biến.  
> *Content retrieval is a common application.*
>
> Image search là một ứng dụng phổ biến.  
> *Image search is a common application.*
>
> Video search là một ứng dụng phổ biến.  
> *Video search is a common application.*
>
> Chatbot và RAG cũng là các ứng dụng phổ biến.  
> *Chatbots and RAG are also common applications.*
>
> Các ứng dụng này xử lý unstructured data.  
> *These applications process unstructured data.*
>
> Chúng tìm kiếm theo ý nghĩa.  
> *They search by meaning.*

**2. "`model.embed()` trả về gì?"**  
**2. "What does `model.embed()` return?"**

**Bạn lưu kết quả vào Mongo thế nào?**  
**How do you store the result in Mongo?**

Đây là một bẫy về tfjs.  
*This is a tfjs trap.*

> `model.embed()` trả về tensor.  
> *`model.embed()` returns a tensor.*
>
> Nó không trả về mảng.  
> *It does not return an array.*
>
> Bạn phải dùng `.arraySync()` hoặc `await .array()`.  
> *You must use `.arraySync()` or `await .array()`.*
>
> Thao tác này lấy ra mảng số.  
> *This operation extracts a numeric array.*
>
> Sau đó bạn ghép mảng vào document.  
> *Then you attach the array to the document.*

**3. "tfjs xử lý 1 triệu mô tả rồi crash."**  
**3. "tfjs processes one million descriptions and crashes."**

**Nguyên nhân là gì?**  
**What is the cause?**

Đây là một bẫy về bộ nhớ.  
*This is a memory trap.*

> Code không gọi `dispose()` cho tensor.  
> *The code does not call `dispose()` on tensors.*
>
> Điều này tạo ra memory leak.  
> *This creates a memory leak.*
>
> Tensor nằm ngoài garbage collector của JavaScript.  
> *Tensors live outside the JavaScript garbage collector.*
>
> Cuối cùng hệ thống gặp OOM.  
> *Eventually the system encounters OOM.*
>
> Bạn phải gọi `dispose()` sau mỗi mẻ.  
> *You must call `dispose()` after every batch.*
>
> Bạn cũng có thể dùng `tf.tidy()`.  
> *You can also use `tf.tidy()`.*
>
> `tf.tidy()` không dùng được với async.  
> *`tf.tidy()` does not work with async.*

**4. "USE tạo ra bao nhiêu chiều?"**  
**4. "How many dimensions does USE produce?"**

**Số chiều ảnh hưởng thế nào?**  
**How does the dimension count affect the system?**

> USE tạo vector 512 chiều.  
> *USE produces 512-dimensional vectors.*
>
> Index cần `numDimensions: 512`.  
> *The index needs `numDimensions: 512`.*
>
> USE tạo vector gần normalized.  
> *USE produces nearly normalized vectors.*
>
> Vì thế cosine gần bằng dot product.  
> *Therefore cosine is close to dot product.*

**5. "Embedding nên chạy trong request hay offline?"**  
**5. "Should embedding run inside a request or offline?"**

Đây là một câu hỏi ở tầm staff.  
*This is a staff-level question.*

> Data cần chạy qua offline batch pipeline.  
> *Data needs an offline batch pipeline.*
>
> Pipeline chỉ re-embed phần đã thay đổi.  
> *The pipeline re-embeds only changed content.*
>
> Query cần được embed theo realtime.  
> *Queries need real-time embedding.*
>
> Bạn không được embed toàn bộ catalog trong request.  
> *You must not embed the entire catalog inside a request.*

**6. "USE đã cũ."**  
**6. "USE is old."**

**Trường hợp nào vẫn nên dùng USE?**  
**When should you still use USE?**

**Trường hợp nào nên đổi model?**  
**When should you change models?**

Đây là một câu hỏi về trade-off.  
*This is a trade-off question.*

> USE phù hợp với yêu cầu chạy local.  
> *USE suits local execution requirements.*
>
> USE phù hợp với yêu cầu miễn phí.  
> *USE suits free usage requirements.*
>
> USE phù hợp với hệ thống cần model nhẹ.  
> *USE suits systems that need a lightweight model.*
>
> USE phù hợp với nội dung tiếng Anh.  
> *USE suits English content.*
>
> USE phù hợp với chất lượng vừa đủ.  
> *USE suits moderate quality requirements.*
>
> BGE-M3 self-host phù hợp với yêu cầu đa ngôn ngữ.  
> *Self-hosted BGE-M3 suits multilingual requirements.*
>
> OpenAI và Voyage phù hợp với yêu cầu chất lượng cao.  
> *OpenAI and Voyage suit high-quality requirements.*
>
> Việc đổi model yêu cầu re-embed toàn bộ.  
> *A model change requires full re-embedding.*
>
> Việc đổi model cũng yêu cầu đổi `numDimensions`.  
> *A model change also requires a `numDimensions` change.*

**7. "Thiết kế recommendation system với MongoDB thế nào?"**  
**7. "How do you design a recommendation system with MongoDB?"**

Đây là một câu hỏi system design.  
*This is a system design question.*

> Hệ thống tạo item embeddings theo offline pipeline.  
> *The system creates item embeddings through an offline pipeline.*
>
> Hệ thống tạo user embeddings từ lịch sử.  
> *The system creates user embeddings from history.*
>
> `$vectorSearch` tìm item gần vector user.  
> *`$vectorSearch` finds items near the user vector.*
>
> Filter loại bỏ các item không phù hợp.  
> *Filters remove unsuitable items.*
>
> Precompute giúp hệ thống scale tốt hơn.  
> *Precomputation helps the system scale better.*
>
> Cache giúp hệ thống phục vụ nhanh hơn.  
> *Caching helps the system serve faster.*

**8. "Store và index khác nhau về chi phí thế nào?"**  
**8. "How do storage and indexing costs differ?"**

Đây là một bẫy về hiểu sâu.  
*This is a deep-understanding trap.*

> Store có chi phí gần O(1).  
> *Storage has nearly O(1) cost.*
>
> Store rất rẻ.  
> *Storage is very cheap.*
>
> Index HNSW có chi phí gần O(N·log N).  
> *An HNSW index has about O(N·log N) cost.*
>
> Index HNSW dùng nhiều RAM cho đồ thị.  
> *An HNSW index uses substantial RAM for its graph.*
>
> Bulk load lớn nên chèn data trước.  
> *A large bulk load should insert data first.*
>
> Sau đó hệ thống mới dựng index.  
> *Then the system builds the index.*

## 5.6. One-liner đắt giá
*5.6. Valuable one-liners*

Đây là các câu chốt ngắn.  
*These are short closing lines.*

Chúng thể hiện chiều sâu kỹ thuật.  
*They demonstrate technical depth.*

- *"Vector không cần kho riêng."*  
  *"A vector does not need a separate store."*

- *"Trong MongoDB, vector chỉ là một field."*  
  *"In MongoDB, a vector is just a field."*

- *"Field này nằm cạnh giá và tồn kho."*  
  *"This field sits beside price and inventory."*

- *"`model.embed()` trả về tensor."*  
  *"`model.embed()` returns a tensor."*

- *"Nó không trả về mảng."*  
  *"It does not return an array."*

- *"Quên `.arraySync()` sẽ làm bạn lưu rác."*  
  *"Forgetting `.arraySync()` makes you store garbage."*

- *"Trong TensorFlow.js, tensor không tự dọn."*  
  *"In TensorFlow.js, tensors do not clean themselves up."*

- *"Quên `dispose` sẽ dẫn đến OOM."*  
  *"Forgetting `dispose` leads to OOM."*

- *"Data cần được embed offline."*  
  *"Data needs offline embedding."*

- *"Query cần được embed theo realtime."*  
  *"Queries need real-time embedding."*

- *"Đổi embedding model là re-embed cả kho."*  
  *"Changing the embedding model means re-embedding the whole store."*

- *"Một quyết định sai sẽ tạo ra chi phí lớn."*  
  *"One wrong decision creates a major cost."*

- *"USE local không có network latency."*  
  *"Local USE has no network latency."*

- *"USE local không gửi data ra ngoài."*  
  *"Local USE does not send data outside."*

- *"Store rất rẻ."*  
  *"Storage is very cheap."*

- *"Index mới là phần đốt RAM."*  
  *"The index is the RAM-intensive part."*

- *"Với bulk load, hãy chèn data trước."*  
  *"For bulk loads, insert the data first."*

- *"Sau đó hãy dựng index."*  
  *"Then build the index."*

---

## 📌 Ghi chú cập nhật
*📌 Update notes*

Các ghi chú này được tra cứu giữa năm 2026.  
*These notes were researched in mid-2026.*

- USE vẫn tạo vector 512 chiều.  
  *USE still produces 512-dimensional vectors.*

- Vector của USE gần normalized.  
  *USE vectors are nearly normalized.*

- Gói `@tensorflow-models/universal-sentence-encoder` là bản tfjs của USE Lite.  
  *The `@tensorflow-models/universal-sentence-encoder` package is the tfjs version of USE Lite.*

- Model USE được phát hành từ năm 2018.  
  *The USE model dates from 2018.*

- USE phù hợp cho việc học.  
  *USE suits learning purposes.*

- USE giúp người học nắm bản chất.  
  *USE helps learners understand the fundamentals.*

- Production có thể cân nhắc BGE-M3.  
  *Production can consider BGE-M3.*

- BGE-M3 hỗ trợ self-host.  
  *BGE-M3 supports self-hosting.*

- BGE-M3 hỗ trợ đa ngôn ngữ.  
  *BGE-M3 supports multilingual content.*

- Production có thể cân nhắc OpenAI text-embedding-3.  
  *Production can consider OpenAI text-embedding-3.*

- Model này cho phép chỉnh số chiều.  
  *This model allows dimension adjustment.*

- Các số chiều phổ biến là 1536 và 3072.  
  *Common dimension counts are 1536 and 3072.*

- Production cũng có thể cân nhắc họ Voyage 4.  
  *Production can also consider the Voyage 4 family.*

- Họ Voyage 4 ra mắt vào tháng 1 năm 2026.  
  *The Voyage 4 family launched in January 2026.*

- `voyage-4`, `voyage-4-lite` và `voyage-4-nano` dùng chung không gian vector.  
  *`voyage-4`, `voyage-4-lite`, and `voyage-4-nano` share one vector space.*

- Họ model này tối ưu retrieval.  
  *This model family optimizes retrieval.*

- Họ model này mạnh với code.  
  *This model family performs well with code.*

- 🧩 MongoDB Atlas hiện hỗ trợ `autoEmbed`.  
  *🧩 MongoDB Atlas now supports `autoEmbed`.*

- Bạn có thể lưu text thô.  
  *You can store raw text.*

- MongoDB có thể tự tạo embedding bằng model Voyage native.  
  *MongoDB can create embeddings with a native Voyage model.*

- Index cần khai `type: "autoEmbed"`.  
  *The index needs `type: "autoEmbed"`.*

- Truy vấn dùng `query: { text: "..." }`.  
  *The query uses `query: { text: "..." }`.*

- Cách này bỏ qua bước TensorFlow.js.  
  *This approach skips the TensorFlow.js step.*

- `autoEmbed` tiện cho prototype.  
  *`autoEmbed` is convenient for prototypes.*

- Bạn vẫn nên tự chủ embedding cho yêu cầu miễn phí tuyệt đối.  
  *You should still control embedding for completely free usage.*

- Bạn vẫn nên tự chủ embedding cho dữ liệu nội bộ.  
  *You should still control embedding for internal data.*

- API cốt lõi không thay đổi.  
  *The core API remains unchanged.*

- `createSearchIndex` vẫn dùng `type: "vectorSearch"`.  
  *`createSearchIndex` still uses `type: "vectorSearch"`.*

- `numDimensions` phải khớp với model.  
  *`numDimensions` must match the model.*

- `similarity` có thể dùng giá trị `"cosine"`.  
  *`similarity` can use the `"cosine"` value.*

- `$vectorSearch` vẫn nằm trong aggregation pipeline.  
  *`$vectorSearch` still belongs in the aggregation pipeline.*

- ANN ưu tiên tốc độ.  
  *ANN prioritizes speed.*

- ENN ưu tiên độ chính xác tuyệt đối.  
  *ENN prioritizes exact accuracy.*

- `insertMany` vẫn phù hợp với throughput cao.  
  *`insertMany` still suits high throughput.*

- Embedding theo batch vẫn là phương pháp chuẩn.  
  *Batch embedding remains the standard method.*

- Bạn phải quản lý bộ nhớ tensor với dataset lớn.  
  *You must manage tensor memory with large datasets.*

- Bạn có thể dùng `dispose`.  
  *You can use `dispose`.*

- Bạn có thể dùng `tidy`.  
  *You can use `tidy`.*

- Bạn nên kiểm tra `tf.memory()`.  
  *You should inspect `tf.memory()`.*

- Atlas hỗ trợ scalar quantization.  
  *Atlas supports scalar quantization.*

- Atlas hỗ trợ binary quantization.  
  *Atlas supports binary quantization.*

- Quantization giúp giảm chi phí RAM.  
  *Quantization helps reduce RAM costs.*

- Lợi ích này rõ rệt với hàng chục triệu vector.  
  *This benefit becomes clear with tens of millions of vectors.*

- Trước production, bạn phải kiểm tra tài liệu chính thức mới nhất.  
  *Before production, you must check the latest official documentation.*

- Bạn nên kiểm tra README của tfjs-models USE.  
  *You should check the tfjs-models USE README.*

- Bạn nên kiểm tra `mongodb.com/docs`.  
  *You should check `mongodb.com/docs`.*

- Phiên bản có thể thay đổi sau thời điểm này.  
  *Versions may change after this point.*

- Tính năng cũng có thể thay đổi sau thời điểm này.  
  *Features may also change after this point.*
