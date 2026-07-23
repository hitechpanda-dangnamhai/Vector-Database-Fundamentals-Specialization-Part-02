# Cassandra — GIÁO TRÌNH SIÊU DỄ HỌC
*Cassandra — A SUPER-EASY COURSE*

### Đi từ số 0 → tầm Staff, mỗi bước một hớp nhỏ
*From zero to Staff level, one small step at a time*

> **Cách đọc file này — hướng dẫn đọc**  
> *How to read this file*
>
> Hãy đọc **theo thứ tự từ trên xuống**.  
> *Read from top to bottom.*
>
> Bạn đừng nhảy cóc.  
> *Do not skip ahead.*
>
> Mỗi tầng sẽ "mở khóa" tầng sau.  
> *Each level unlocks the next level.*
>
> Bạn hiểu tầng 1.  
> *You understand level 1.*
>
> Sau đó tầng 2 sẽ dễ hiểu hơn.  
> *Level 2 then becomes easier.*
>
> Mọi **từ tiếng Anh** được giải nghĩa trong lần xuất hiện đầu tiên.  
> *Every English term receives an explanation at its first appearance.*
>
> Mỗi từ đó được in đậm.  
> *Each such term appears in bold.*
>
> Nghĩa tiếng Việt nằm ngay bên cạnh.  
> *The Vietnamese meaning appears beside it.*
>
> Đôi khi bạn có thể gặp một từ chưa được giải thích.  
> *Sometimes you may find an unexplained term.*
>
> Trường hợp đó là lỗi của giáo trình.  
> *That case is an error in the course.*
>
> Bạn được phép dừng lại tại đó.  
> *You may stop at that point.*
>
> **Một câu để nhớ cả bài — ý chính**  
> *One sentence for the whole course*
>
> Cassandra là **một kho dữ liệu khổng lồ không có ông chủ**.  
> *Cassandra is a huge data store without a leader.*
>
> Cassandra chạy trên rất nhiều máy.  
> *Cassandra runs on many machines.*
>
> Cassandra ghi dữ liệu cực nhanh.  
> *Cassandra writes data very quickly.*
>
> Cassandra gần như không bao giờ sập.  
> *Cassandra almost never goes down.*
>
> Cả file này giải thích tường tận câu trên.  
> *This entire file explains the statement above.*
>
> File giải thích nguyên nhân Cassandra làm được điều đó.  
> *The file explains how Cassandra achieves it.*
>
> File cũng giải thích cái giá phải trả.  
> *The file also explains the cost.*

---

# Phần 0 — 🗺️ Bản đồ: bạn sắp đi đâu
*Part 0 — 🗺️ Map: where you are going*

Trước khi leo núi, bạn hãy nhìn bản đồ.  
*Before climbing the mountain, look at the map.*

Khóa học có 4 chặng.  
*The course has four stages.*

Mỗi chặng dựa trên chặng trước.  
*Each stage builds on the previous stage.*

- 🟢 **BASIC** giới thiệu bản chất của Cassandra.  
  *🟢 **BASIC** introduces the nature of Cassandra.*

- Chặng này giải thích nỗi đau dẫn đến Cassandra.  
  *This stage explains the pain behind Cassandra.*

- Bạn học qua các câu chuyện đời thường.  
  *You learn through everyday stories.*

- Bạn chưa cần viết một dòng code.  
  *You do not need to write any code yet.*

- 🟡 **INTERMEDIATE** giải thích hoạt động bên trong Cassandra.  
  *🟡 **INTERMEDIATE** explains Cassandra's internal operation.*

- Chặng này trình bày cách dữ liệu được chia cho các máy.  
  *This stage presents data distribution across machines.*

- Chặng này trình bày đường đi của lượt ghi.  
  *This stage presents the write path.*

- Chặng này trình bày đường đi của lượt đọc.  
  *This stage presents the read path.*

- Chặng này trình bày cách thiết kế bảng.  
  *This stage presents table design.*

- Cách thiết kế này khác hẳn thói quen cũ.  
  *This design approach differs greatly from old habits.*

- 🔴 **ADVANCED** trình bày các vấn đề khó trong thực tế.  
  *🔴 **ADVANCED** presents difficult production issues.*

- Các vấn đề này thường gây sập hệ thống.  
  *These issues often cause system failures.*

- Chặng này giải thích việc dọn rác.  
  *This stage explains cleanup.*

- Chặng này giải thích "bia mộ".  
  *This stage explains tombstones.*

- Chặng này giải thích sự đồng bộ giữa nhiều máy.  
  *This stage explains synchronization across machines.*

- Chặng này giới thiệu tính năng **vector search — tìm kiếm vector**.  
  *This stage introduces **vector search**.*

- 🟣 **STAFF** trình bày tư duy ra quyết định.  
  *🟣 **STAFF** presents decision-making thinking.*

- Chặng này giải thích thời điểm nên chọn Cassandra.  
  *This stage explains when to choose Cassandra.*

- Chặng này giải thích thời điểm nên tránh Cassandra.  
  *This stage explains when to avoid Cassandra.*

- Chặng này so sánh Cassandra với các đối thủ.  
  *This stage compares Cassandra with its competitors.*

- Chặng này hướng dẫn trả lời câu hỏi thiết kế hệ thống.  
  *This stage teaches system design answers.*

- Các câu hỏi này thường xuất hiện trong phỏng vấn.  
  *These questions often appear in interviews.*

**Sau khóa học, bạn sẽ đọc trôi các đáp án tầm Staff về Cassandra.**  
*After the course, you will read Staff-level Cassandra answers fluently.*

Bạn sẽ tự tin giải thích nguyên nhân.  
*You will explain the reasons confidently.*

Bạn không chỉ nhắc lại định nghĩa.  
*You will not merely repeat definitions.*

> 🧩 **Lai lịch — bối cảnh lịch sử**  
> *🧩 Origin — historical context*
>
> **Facebook** tạo ra Cassandra khoảng 2007–2008.  
> ***Facebook** created Cassandra around 2007–2008.*
>
> Sau đó Facebook công bố mã nguồn mở.  
> *Facebook later released it as open source.*
>
> Cassandra trở thành dự án của **Apache** từ 2009.  
> *Cassandra became an **Apache** project in 2009.*
>
> Apache là một tổ chức phần mềm mã nguồn mở lớn.  
> *Apache is a major open-source software organization.*
>
> Cassandra kết hợp hai ý tưởng nổi tiếng.  
> *Cassandra combines two famous ideas.*
>
> Ý tưởng đầu là cách phân tán dữ liệu kiểu **Amazon Dynamo**.  
> *The first idea is **Amazon Dynamo** style data distribution.*
>
> Ý tưởng thứ hai là cách tổ chức dữ liệu kiểu **Google Bigtable**.  
> *The second idea is **Google Bigtable** style data organization.*
>
> Video gốc nói Meta tạo ra Cassandra.  
> *The original video says Meta created Cassandra.*
>
> Meta là tên mới của Facebook từ sau 2021.  
> *Meta is Facebook's new name after 2021.*
>
> Cách nói trong video không hoàn toàn sai.  
> *The wording in the video is not entirely wrong.*
>
> Tên **Facebook** chính xác hơn về mặt lịch sử.  
> *The name **Facebook** is historically more accurate.*

---

# Phần 1 — 🟢 BASIC: Cassandra là gì và vì sao nó tồn tại
*Part 1 — 🟢 BASIC: what Cassandra is and why it exists*

## 1.1. Bắt đầu từ một nỗi đau có thật
*1.1. Start with a real pain point*

Hãy tưởng tượng một cửa hàng online bán hàng toàn cầu.  
*Imagine a global online store.*

Mỗi giây có hàng nghìn người bấm mua.  
*Thousands of people click buy every second.*

Bạn có **một** cái máy tính để lưu mọi đơn hàng.  
*You have **one** computer for every order.*

Máy đó được gọi là **server — máy chủ**.  
*That machine is called a **server**.*

Server chạy phần mềm phục vụ nhiều người dùng.  
*A server runs software for many users.*

Hai chuyện tồi tệ sẽ xảy ra.  
*Two bad things will happen.*

1. **Cái máy đó có thể chết.**  
   *That machine can fail.*

2. Máy có thể mất điện.  
   *The machine can lose power.*

3. Ổ cứng có thể hỏng.  
   *The disk can fail.*

4. Máy có thể quá tải.  
   *The machine can become overloaded.*

5. **Toàn bộ cửa hàng sẽ ngừng bán.**  
   *The entire store will stop selling.*

6. Mỗi phút ngừng hoạt động gây mất tiền thật.  
   *Every minute of downtime costs real money.*

7. **Cái máy đó có thể đầy.**  
   *That machine can become full.*

8. Cái máy đó có thể quá sức.  
   *That machine can exceed its capacity.*

9. Một máy chỉ chứa được lượng dữ liệu hữu hạn.  
   *One machine holds only a finite amount of data.*

10. Một máy chỉ xử lý được số lượt hữu hạn mỗi giây.  
    *One machine handles only a finite number of requests per second.*

11. Lượng người dùng tăng lên.  
    *The user count increases.*

12. Sau đó máy sẽ bị nghẽn.  
    *The machine then becomes a bottleneck.*

Cassandra ra đời từ một câu hỏi cốt lõi.  
*Cassandra emerged from one core question.*

*"Làm sao xây dựng một kho dữ liệu chịu được lỗi một máy?"*  
*"How can we build a data store that survives one machine failure?"*

*"Làm sao hệ thống gánh thêm khách chỉ bằng cách thêm máy?"*  
*"How can the system handle more customers through additional machines?"*

> **database — cơ sở dữ liệu**  
> ***database — database***
>
> Database là phần mềm chuyên lưu trữ dữ liệu.  
> *A database is software for data storage.*
>
> Database cũng lấy lại dữ liệu theo cách có tổ chức.  
> *A database also retrieves data in an organized way.*
>
> Cassandra là một loại database.  
> *Cassandra is one type of database.*

## 1.2. Analogy: văn phòng có sếp vs nhóm bạn bình đẳng
*1.2. Analogy: an office with a boss versus an equal team*

Đây là hình ảnh quan trọng nhất của cả bài.  
*This is the most important image in the course.*

Bạn hãy giữ hình ảnh này trong đầu.  
*Keep this image in mind.*

**Kiểu cũ có một ông chủ.**  
*The old model has one boss.*

Mô hình này giống một văn phòng có trưởng phòng.  
*This model resembles an office with a manager.*

Mọi giấy tờ phải qua tay trưởng phòng.  
*Every document must pass through the manager.*

Trưởng phòng phải ký mọi giấy tờ.  
*The manager must sign every document.*

Trưởng phòng đó được gọi là **primary — máy chính**.  
*That manager is called the **primary**.*

Primary là thành phần đứng đầu.  
*The primary is the leading component.*

Mọi thứ trong mô hình này khá gọn gàng.  
*Everything in this model is fairly orderly.*

Mọi việc đi qua một đầu mối.  
*Every task passes through one point.*

Mô hình này có một nhược điểm chết người.  
*This model has one fatal weakness.*

Trưởng phòng có thể nghỉ.  
*The manager may become unavailable.*

Khi đó cả phòng sẽ đứng hình.  
*The whole office then stops.*

Cả phòng phải họp bầu người thay.  
*The office must elect a replacement.*

Quá trình này mất một khoảng thời gian.  
*This process takes some time.*

Trong thời gian đó, không ai ký được giấy tờ.  
*During that time, nobody can sign documents.*

**Kiểu Cassandra không có ông chủ.**  
*The Cassandra model has no boss.*

Mô hình này giống một nhóm đồng nghiệp bình đẳng.  
*This model resembles a team of equal colleagues.*

Không ai trong nhóm là sếp.  
*Nobody in the group is the boss.*

Kiểu này được gọi là **masterless — không có máy chủ trung tâm**.  
*This model is called **masterless**.*

Kiểu này cũng được gọi là **peer-to-peer — ngang hàng**.  
*This model is also called **peer-to-peer**.*

Mọi máy trong mô hình đều bình đẳng.  
*Every machine in this model is equal.*

Trong nhóm đó, **ai cũng nhận được việc**.  
*In that group, **everyone can receive work**.*

Bạn có thể đưa giấy tờ cho bất kỳ người nào.  
*You can give a document to any person.*

Người đó sẽ xử lý giấy tờ ngay.  
*That person will process the document immediately.*

Các thành viên **tự rỉ tai nhau**.  
*The members **exchange updates among themselves**.*

Cách này giúp họ biết trạng thái công việc.  
*This method shows them the work status.*

Cách này cũng giúp họ biết người đang nghỉ.  
*This method also shows unavailable members.*

**Mỗi tài liệu được photo thành nhiều bản.**  
***Each document gets several copies.***

Các bản được đặt trên nhiều bàn khác nhau.  
*The copies sit on different desks.*

Kết quả là một người có thể nghỉ.  
*As a result, one person may become unavailable.*

Cả nhóm vẫn tiếp tục hoạt động.  
*The whole group keeps operating.*

Nhóm không cần bầu sếp mới.  
*The group does not need a new boss.*

Hệ thống không có thời gian đứng hình.  
*The system has no pause for leader election.*

Dân kỹ thuật gọi tính chất này là **no single point of failure — không có điểm chết duy nhất**.  
*Engineers call this property **no single point of failure**.*

Hệ thống không có một chỗ hỏng duy nhất.  
*The system has no single failure location.*

Một lỗi đơn lẻ không làm sập toàn hệ thống.  
*One isolated failure does not crash the whole system.*

> **Ghi vào đầu — hình ảnh so sánh**  
> *Remember — comparison image*
>
> MongoDB là một database phổ biến khác.  
> *MongoDB is another popular database.*
>
> MongoDB giống văn phòng có trưởng phòng.  
> *MongoDB resembles an office with a manager.*
>
> Cassandra giống nhóm bạn bình đẳng.  
> *Cassandra resembles a group of equal friends.*
>
> Bạn hãy nhớ cặp so sánh này.  
> *Remember this comparison.*
>
> Bài học sẽ dùng lại nó nhiều lần.  
> *The course will reuse it many times.*

## 1.3. Ba tính chất "bán hàng" của Cassandra
*1.3. Three selling points of Cassandra*

Cassandra có ba lời hứa chính.  
*Cassandra has three main promises.*

1. **High availability — tính sẵn sàng cao.**  
   ***High availability** means high system availability.*

2. Hệ thống gần như luôn dùng được.  
   *The system remains usable almost all the time.*

3. Hệ thống hiếm khi sập.  
   *The system rarely goes down.*

4. Cassandra không có ông chủ để mất.  
   *Cassandra has no leader to lose.*

5. **Cassandra ghi cực nhanh.**  
   ***Cassandra writes extremely fast.***

6. Tầng sau sẽ phân tích nguyên nhân.  
   *A later level will analyze the reason.*

7. Hiện tại bạn chỉ cần nhớ tốc độ ghi.  
   *For now, remember the write speed.*

8. Cassandra hỗ trợ **scale ngang — mở rộng ngang**.  
   *Cassandra supports **horizontal scaling**.*

9. **Scale — mở rộng** là tăng sức chứa hoặc sức xử lý.  
   ***Scaling** increases storage or processing capacity.*

10. Scale ngang dùng thêm nhiều máy.  
    *Horizontal scaling uses more machines.*

11. Scale ngang không yêu cầu một máy khủng hơn.  
    *Horizontal scaling does not require one larger machine.*

12. Với Cassandra, thêm máy tạo thêm sức.  
    *With Cassandra, more machines create more capacity.*

13. Quá trình này diễn ra khá mượt mà.  
    *This process happens smoothly.*

## 1.4. Vài từ vựng nền — chỉ cần nhận mặt
*1.4. Basic vocabulary — recognition is enough*

Bạn chưa cần thuộc các từ này.  
*You do not need to memorize these terms yet.*

Bạn chỉ cần nhận ra chúng trong lần gặp sau.  
*You only need to recognize them later.*

Mọi từ đều xoay quanh hình ảnh nhóm đồng nghiệp.  
*Every term relates to the colleague-group image.*

> - **Node — một máy chạy Cassandra**.  
>   ***Node** means one machine running Cassandra.*
>
> - Node giống một đồng nghiệp trong nhóm.  
>   *A node resembles one colleague in the group.*
>
> - Node là đơn vị nhỏ nhất.  
>   *A node is the smallest unit.*
>
> - **Cluster — cụm** là toàn bộ nhóm node.  
>   *A **cluster** is the complete group of nodes.*
>
> - Các node cùng lưu dữ liệu.  
>   *The nodes store data together.*
>
> - Các node cùng xử lý dữ liệu.  
>   *The nodes process data together.*
>
> - Toàn bộ hệ thống của bạn là một cluster.  
>   *Your whole system is one cluster.*
>
> - **Data center — trung tâm dữ liệu** thường viết tắt là **DC**.  
>   ***Data center** is often shortened to **DC**.*
>
> - Một DC là nhóm node trong cùng vùng địa lý.  
>   *A DC is a group of nodes in one geographic region.*
>
> - Các máy ở Singapore có thể tạo thành một DC.  
>   *Machines in Singapore can form one DC.*
>
> - Các máy ở Mỹ có thể tạo thành một DC khác.  
>   *Machines in the United States can form another DC.*
>
> - Hệ thống có thể sử dụng nhiều DC.  
>   *The system can use multiple DCs.*
>
> - Dữ liệu sẽ được nhân bản qua nhiều vùng.  
>   *The data gets replicated across regions.*
>
> - Cách này tăng độ an toàn.  
>   *This approach improves safety.*
>
> - **Replication — nhân bản** bắt nguồn từ "replica".  
>   ***Replication** comes from the word "replica".*
>
> - Replica có nghĩa là bản sao.  
>   *A replica is a copy.*
>
> - Replication copy dữ liệu ra nhiều node.  
>   *Replication copies data to multiple nodes.*
>
> - Một node có thể chết.  
>   *One node may fail.*
>
> - Một node khác vẫn giữ bản sao.  
>   *Another node still holds a copy.*
>
> - Hình ảnh tương ứng là photo tài liệu ra nhiều bàn.  
>   *The matching image is document copies on several desks.*
>
> - **Gossip — buôn chuyện** là cách các node rỉ tai nhau.  
>   ***Gossip** is the nodes' update-sharing method.*
>
> - Cách này giúp các node biết trạng thái của nhau.  
>   *This method gives nodes each other's status.*
>
> - Tầng sau sẽ giải thích gossip kỹ hơn.  
>   *A later level will explain gossip in detail.*

## 1.5. "The ring" — Cassandra chia dữ liệu cho các máy như thế nào (chạy tay)
*1.5. "The ring" — how Cassandra distributes data across machines by hand*

Đây là ý tưởng đẹp nhất của Cassandra.  
*This is Cassandra's most elegant idea.*

Ý tưởng này không hề khó.  
*This idea is not difficult.*

Bạn chỉ cần đi từng bước.  
*You only need to proceed step by step.*

Ta có 4 máy A, B, C, D.  
*We have four machines: A, B, C, and D.*

Ta cần lưu một dòng dữ liệu.  
*We need to store one data row.*

Ví dụ là thông tin khách hàng `user_id = "u123"`.  
*The example is customer data with `user_id = "u123"`.*

Ta cần biết máy lưu dòng này.  
*We need to identify the storage machine.*

Ta cũng cần lấy dòng này về sau.  
*We also need to retrieve this row later.*

Ta cần biết máy cần được hỏi.  
*We need to identify the queried machine.*

Ta không muốn hỏi cả 4 máy.  
*We do not want to query all four machines.*

Cassandra giải quyết vấn đề theo bốn bước.  
*Cassandra solves the problem in four steps.*

**Bước 1 — Xếp các máy thành một vòng tròn.**  
*Step 1 — Arrange the machines in a circle.*

Hãy hình dung A, B, C, D đứng thành một vòng.  
*Imagine A, B, C, and D standing in a circle.*

Vòng này được gọi là **ring — vòng**.  
*This circle is called a **ring**.*

Mỗi máy phụ trách một cung của vòng.  
*Each machine owns one section of the ring.*

**Bước 2 — Biến chìa khóa thành một con số.**  
*Step 2 — Turn the key into a number.*

Cassandra lấy chuỗi `"u123"`.  
*Cassandra takes the string `"u123"`.*

Cassandra thực hiện phép **hash — băm** trên chuỗi đó.  
*Cassandra applies a **hash** to that string.*

Hash biến một chuỗi bất kỳ thành một số cố định.  
*A hash converts any string into a fixed number.*

Cùng một đầu vào luôn tạo cùng một số.  
*The same input always produces the same number.*

Con số đó được gọi là **token — mã số**.  
*That number is called a **token**.*

Bộ phận thực hiện việc băm tên là **partitioner — bộ phân vùng**.  
*The hashing component is called the **partitioner**.*

Partitioner quyết định nơi dữ liệu được lưu.  
*The partitioner decides the data location.*

> **Partition — phân vùng**  
> ***Partition — partition***
>
> Partition là một nhóm dữ liệu.  
> *A partition is a group of data.*
>
> Nhóm dữ liệu này được gom cùng nhau.  
> *This data group stays together.*
>
> Nhóm dữ liệu này được đặt cùng một chỗ.  
> *This data group occupies one location.*
>
> Việc băm chìa khóa tạo ra token.  
> *Key hashing produces a token.*
>
> Token quyết định partition của dữ liệu.  
> *The token determines the data partition.*
>
> Partition cũng xác định node lưu dữ liệu.  
> *The partition also identifies the storage node.*

**Bước 3 — Máy giữ token trong cung của nó.**  
*Step 3 — A machine keeps the token in its range.*

Ví dụ token của `"u123"` rơi vào cung C.  
*For example, the token for `"u123"` falls in C's range.*

Máy C sẽ giữ dòng này.  
*Machine C stores this row.*

Cassandra cần bảo vệ dữ liệu.  
*Cassandra needs to protect the data.*

Cassandra copy thêm dữ liệu sang hai máy kế tiếp.  
*Cassandra copies the data to the next two machines.*

Hai máy đó là D và A.  
*Those two machines are D and A.*

Ví dụ này dùng cấu hình giữ 3 bản.  
*This example uses three copies.*

**Bước 4 — Lúc đọc lại không cần dò.**  
*Step 4 — Retrieval needs no search.*

Bạn cần dữ liệu của `"u123"`.  
*You need the data for `"u123"`.*

Cassandra băm lại chìa khóa.  
*Cassandra hashes the key again.*

Phép băm tạo đúng token cũ.  
*The hash produces the same token.*

Cassandra biết ngay máy C cần được hỏi.  
*Cassandra immediately identifies machine C.*

Cassandra cũng có thể hỏi D hoặc A.  
*Cassandra can also query D or A.*

Cassandra không phải quét cả cluster.  
*Cassandra does not scan the whole cluster.*

Quá trình này diễn ra nhanh.  
*This process is fast.*

Quá trình này cũng rất gọn.  
*This process is also direct.*

Cách này giúp việc thêm máy diễn ra mượt mà.  
*This method makes machine additions smooth.*

Tên kỹ thuật là **consistent hashing — băm nhất quán**.  
*The technical name is **consistent hashing**.*

Bạn có thể thêm một máy.  
*You can add one machine.*

Bạn cũng có thể bớt một máy.  
*You can also remove one machine.*

Chỉ một phần nhỏ của vòng bị xáo lại.  
*Only a small part of the ring changes.*

Toàn bộ dữ liệu không cần được sắp xếp lại.  
*The entire dataset needs no redistribution.*

Nhờ đó, việc thêm máy không gây "đại địa chấn".  
*Therefore, adding a machine causes no major disruption.*

> **Chốt tầng BASIC — cách chia dữ liệu**  
> *BASIC takeaway — data distribution*
>
> Cassandra băm chìa khóa thành token.  
> *Cassandra hashes the key into a token.*
>
> Token rơi vào một máy trên vòng tròn.  
> *The token falls into one machine's ring range.*
>
> Cách này chia dữ liệu cho các máy.  
> *This method distributes data across machines.*
>
> Đây là nền tảng cho mọi phần phía sau.  
> *This is the foundation for every later section.*

## 1.6. Nhìn qua một chút code (chưa cần hiểu sâu)
*1.6. A quick look at code without deep understanding*

Cassandra dùng một ngôn ngữ tên là **CQL — ngôn ngữ truy vấn Cassandra**.  
*Cassandra uses a language called **CQL**.*

CQL là viết tắt của **Cassandra Query Language**.  
*CQL stands for **Cassandra Query Language**.*

CQL trông rất giống SQL.  
*CQL looks very similar to SQL.*

SQL là ngôn ngữ chuẩn cho database kiểu bảng.  
*SQL is the standard language for table-based databases.*

Bạn có thể từng thấy `SELECT ... FROM ...`.  
*You may have seen `SELECT ... FROM ...`.*

Cấu trúc đó thuộc SQL.  
*That structure belongs to SQL.*

```sql
-- 1. Tạo "keyspace" — hiểu tạm là "một cái database con"
-- 1. Create a "keyspace"
-- A keyspace is roughly a small database
CREATE KEYSPACE shop
  WITH replication = { 'class': 'SimpleStrategy', 'replication_factor': 3 };
--     replication_factor: 3  nghĩa là "giữ 3 bản sao mỗi dòng"
--     replication_factor: 3 means "keep three copies of each row"

-- 2. Tạo bảng — BẮT BUỘC khai "chìa khóa chính"
-- 2. Create a table
-- A primary key is REQUIRED
CREATE TABLE shop.users (
  user_id   text PRIMARY KEY,   -- đây là chìa khóa quyết định dòng nằm ở máy nào
                                -- this key decides the row's machine
  name      text,
  email     text
);

-- 3. Ghi một dòng vào
-- 3. Insert one row
INSERT INTO shop.users (user_id, name, email)
VALUES ('u123', 'John Doe', 'john@example.com');

-- 4. Đọc ra — nhanh nhất khi hỏi ĐÚNG theo chìa khóa
-- 4. Read the row
-- A correct key gives the fastest read
SELECT * FROM shop.users WHERE user_id = 'u123';
```

> **keyspace — không gian khóa**  
> ***keyspace — keyspace***
>
> Keyspace giống một database con bên trong Cassandra.  
> *A keyspace resembles a small database inside Cassandra.*
>
> Bạn khai số bản sao trong keyspace.  
> *You declare the replica count in the keyspace.*
>
> **PRIMARY KEY — khóa chính**  
> ***PRIMARY KEY — primary key***
>
> PRIMARY KEY là cột dùng làm chìa khóa.  
> *A PRIMARY KEY column acts as the key.*
>
> Cassandra băm chìa khóa thành token.  
> *Cassandra hashes the key into a token.*
>
> Token quyết định máy chứa dòng dữ liệu.  
> *The token determines the row's machine.*
>
> Ở tầng sau, khóa chính có thể gồm nhiều cột.  
> *At a later level, the primary key can contain several columns.*

CQL nhìn giống SQL.  
*CQL looks like SQL.*

Bên dưới CQL là một hệ thống nhiều máy.  
*Under CQL sits a multi-machine system.*

Hệ thống này có các luật chơi khác.  
*This system has different rules.*

Bạn không được hỏi dữ liệu tùy ý.  
*You cannot query data arbitrarily.*

Bạn không được ghép bảng tùy tiện.  
*You cannot join tables arbitrarily.*

Tầng INTERMEDIATE sẽ giải thích các luật này.  
*The INTERMEDIATE level will explain these rules.*

## ✅ Tự kiểm tầng BASIC
*✅ BASIC self-check*

1. "Không có ông chủ" được gọi là masterless.  
   *"No boss" is called masterless.*

2. "Có một trưởng phòng" được gọi là primary.  
   *"One manager" is called primary.*

3. Hai mô hình khác nhau ở điểm nào?  
   *How do these two models differ?*

4. Tại sao masterless giúp hệ thống hiếm khi sập?  
   *Why does masterless architecture reduce outages?*

5. Cassandra lưu một dòng vào một máy cụ thể.  
   *Cassandra stores a row on a specific machine.*

6. Cassandra quyết định máy đó bằng cách nào?  
   *How does Cassandra select that machine?*

7. Hãy nhớ chuỗi băm → token → vòng tròn.  
   *Remember the sequence: hash → token → ring.*

8. Thêm máy tạo thêm sức một cách mượt mà.  
   *Additional machines smoothly add capacity.*

9. Tính chất nào tạo ra khả năng này?  
   *Which property creates this capability?*

10. Gợi ý là consistent hashing.  
    *The hint is consistent hashing.*

---

# Phần 2 — 🟡 INTERMEDIATE: Bên trong Cassandra chạy ra sao
*Part 2 — 🟡 INTERMEDIATE: how Cassandra works internally*

> Ở BASIC, bạn đã có hình ảnh "nhóm bạn + vòng tròn".  
> *At the BASIC level, you learned the "friends plus ring" image.*
>
> Tầng này bổ sung cấu trúc các máy.  
> *This level adds the machine structure.*
>
> Tầng này trình bày đường đi của một lượt ghi.  
> *This level presents the write path.*
>
> Tầng này trình bày đường đi của một lượt đọc.  
> *This level presents the read path.*
>
> Phần quan trọng nhất là cách thiết kế bảng đúng.  
> *The most important part is correct table design.*
>
> Người quen SQL thường vấp ở phần này.  
> *People familiar with SQL often struggle here.*

## 2.1. Cấu trúc: máy nằm trong máy, gom lại thành cụm
*2.1. Structure: machines form nested groups*

Bạn hãy nhớ lại từ vựng ở BASIC.  
*Recall the BASIC vocabulary.*

Bây giờ ta xếp chúng từ nhỏ đến lớn.  
*Now we arrange them from small to large.*

- **Node** là một máy.  
  *A **node** is one machine.*

- Node giống một đồng nghiệp.  
  *A node resembles one colleague.*

- **Rack — giá đỡ máy** là một nhóm node.  
  *A **rack** is a group of nodes.*

- Các node trong rack đứng chung một chỗ vật lý.  
  *The nodes in a rack share one physical location.*

- Rack vốn là tủ cắm nhiều máy trong phòng server.  
  *A rack is a cabinet for many server machines.*

- Các máy trong rack thường chung một nguồn điện.  
  *Machines in a rack often share one power source.*

- Các máy trong rack thường chung một đường mạng.  
  *Machines in a rack often share one network path.*

- **Data center** gồm nhiều rack trong cùng vùng địa lý.  
  *A **data center** contains several racks in one geographic region.*

- **Cluster** gồm tất cả các DC.  
  *A **cluster** contains all DCs.*

- Cluster là toàn bộ hệ thống.  
  *The cluster is the whole system.*

Ta cần phân biệt rack với DC.  
*We need to distinguish racks from DCs.*

Cassandra cố tình đặt các bản sao ở các rack khác nhau.  
*Cassandra deliberately places replicas in different racks.*

Cassandra cũng có thể đặt bản sao ở các DC khác nhau.  
*Cassandra can also place replicas in different DCs.*

Cả một rack có thể mất điện.  
*An entire rack may lose power.*

Cả một DC có thể gặp sự cố.  
*An entire DC may fail.*

Bản sao vẫn còn ở một chỗ khác.  
*A replica still remains elsewhere.*

Một bộ phận giúp Cassandra biết vị trí từng máy.  
*One component gives Cassandra each machine's location.*

Bộ phận này tên là **snitch — bộ báo vị trí**.  
*This component is called a **snitch**.*

Nghĩa lóng của snitch là "đứa mách lẻo".  
*The slang meaning of snitch is "informer".*

Snitch cho hệ thống biết rack của từng máy.  
*The snitch reports each machine's rack.*

Snitch cũng cho hệ thống biết DC của từng máy.  
*The snitch also reports each machine's DC.*

Thông tin này giúp Cassandra xếp bản sao hợp lý.  
*This information helps Cassandra place replicas wisely.*

## 2.2. Gossip — cách các máy biết tin về nhau mà không cần sếp
*2.2. Gossip — how machines share status without a boss*

Bạn hãy nhớ hình ảnh nhóm đồng nghiệp rỉ tai nhau.  
*Recall the image of colleagues sharing updates.*

Gossip là cơ chế thật đằng sau hình ảnh đó.  
*Gossip is the real mechanism behind that image.*

**Gossip protocol — giao thức buôn chuyện** hoạt động theo quy tắc đơn giản.  
*The **gossip protocol** follows a simple rule.*

**Protocol — giao thức** là một bộ quy tắc giao tiếp.  
*A **protocol** is a set of communication rules.*

Mỗi giây, mỗi node chọn vài node khác.  
*Every second, each node selects a few other nodes.*

Các node trao đổi tin tức.  
*The nodes exchange status information.*

Tin tức cho biết node còn sống.  
*The information identifies live nodes.*

Tin tức cho biết node vừa chết.  
*The information identifies newly failed nodes.*

Tin tức cho biết máy đang giữ token nào.  
*The information identifies each machine's tokens.*

Sau vài vòng, tin tức lan khắp cluster.  
*After several rounds, the information spreads across the cluster.*

Cách lan truyền giống tin đồn trong công ty.  
*The spread resembles office gossip.*

Không ai cần thông báo từ một điểm trung tâm.  
*Nobody needs a central announcement.*

Điểm hay là hệ thống không cần máy điều phối trung tâm.  
*The system needs no central coordinator.*

Một hệ masterless vẫn giữ được sự đồng bộ.  
*A masterless system still maintains coordination.*

Gossip tạo ra khả năng đó.  
*Gossip creates that capability.*

## 2.3. Đường đi của một lượt GHI — vì sao Cassandra ghi nhanh khủng khiếp
*2.3. The WRITE path — why Cassandra writes extremely fast*

Đây là trái tim của tốc độ ghi cực nhanh.  
*This is the heart of Cassandra's write speed.*

Một lượt ghi đi qua ba chặng.  
*A write passes through three stages.*

Bạn hãy xem từng chặng theo thứ tự.  
*Examine each stage in order.*

```
Một lượt GHI (WRITE) đi qua:
A WRITE passes through:

  (1) Commit log   → ghi nối vào một file nhật ký trên đĩa
      Commit log   → append to a log file on disk
      Mục đích là phòng khi mất điện
      The purpose is power-loss protection

  (2) Memtable     → ghi vào RAM
      Memtable     → write into RAM
      RAM là bộ nhớ tạm cực nhanh
      RAM is extremely fast temporary memory

  (3) [khi RAM đầy] đổ xuống đĩa thành một file SSTable
      [when RAM is full] flush to disk as an SSTable file
      SSTable không sửa được nữa
      An SSTable cannot be modified
```

Bây giờ ta giải nghĩa từng thành phần.  
*Now we explain each component.*

- **Commit log — nhật ký giao dịch** là một file.  
  *A **commit log** is a file.*

- Cassandra ghi nối thêm mọi thay đổi vào file này.  
  *Cassandra appends every change to this file.*

- Commit log luôn nhận dữ liệu trước tiên.  
  *The commit log always receives data first.*

- Commit log có một mục đích duy nhất.  
  *The commit log has one purpose.*

- Máy có thể mất điện đột ngột.  
  *The machine may suddenly lose power.*

- Sau đó máy có thể bật lại.  
  *The machine may later restart.*

- Cassandra đọc nhật ký để khôi phục dữ liệu.  
  *Cassandra reads the log for data recovery.*

- Nhật ký chứa dữ liệu chưa kịp lưu hoàn chỉnh.  
  *The log contains unfinished data writes.*

- Hình ảnh tương ứng là ghi vội vào sổ tay.  
  *The matching image is a quick notebook entry.*

- Bạn có thể quên công việc chính.  
  *You may forget the main task.*

- Khi đó bạn vẫn có sổ tay để dò lại.  
  *You still have the notebook for reference.*

- **Memtable — bảng trong bộ nhớ** giữ dữ liệu mới ghi.  
  *A **memtable** holds newly written data.*

- "Mem" là viết tắt của **memory — bộ nhớ**.  
  *"Mem" is short for **memory**.*

- Memory ở đây là RAM.  
  *Memory here means RAM.*

- RAM là bộ nhớ tạm rất nhanh.  
  *RAM is very fast temporary memory.*

- RAM mất dữ liệu sau khi cúp điện.  
  *RAM loses data after a power loss.*

- Memtable giữ tạm dữ liệu trong RAM.  
  *The memtable temporarily holds data in RAM.*

- Ghi vào RAM nhanh hơn ghi vào đĩa nhiều lần.  
  *Writing to RAM is much faster than writing to disk.*

- **SSTable** là viết tắt của **Sorted String Table**.  
  ***SSTable** stands for **Sorted String Table**.*

- Cụm này có nghĩa là bảng chuỗi đã sắp xếp.  
  *The phrase means a sorted string table.*

- Memtable có thể đầy.  
  *A memtable can become full.*

- Cassandra đổ toàn bộ memtable xuống đĩa.  
  *Cassandra flushes the whole memtable to disk.*

- Dữ liệu trở thành một file SSTable.  
  *The data becomes an SSTable file.*

- SSTable có một tính chất cực kỳ quan trọng.  
  *An SSTable has one extremely important property.*

- SSTable là **immutable — bất biến**.  
  *An SSTable is **immutable**.*

- Cassandra không sửa SSTable sau khi ghi xong.  
  *Cassandra never modifies a completed SSTable.*

Cách ghi này rất nhanh.  
*This write method is very fast.*

Cassandra chỉ nối thêm dữ liệu lúc ghi.  
*Cassandra only appends data during a write.*

Cách này được gọi là **append — thêm vào cuối**.  
*This method is called **append**.*

Cassandra không tìm dòng cũ.  
*Cassandra does not search for the old row.*

Cassandra không sửa dòng cũ tại chỗ.  
*Cassandra does not update the old row in place.*

Việc tìm rồi sửa thường chậm.  
*Searching before updating is usually slow.*

Hệ thống phải tìm đúng vị trí trên đĩa.  
*The system must locate the exact disk position.*

Việc nối vào cuối luôn nhanh hơn.  
*Appending at the end is consistently faster.*

Tốc độ của thao tác này cũng ổn định.  
*The speed of this operation is also stable.*

Kiến trúc này chỉ nối thêm dữ liệu.  
*This architecture only appends data.*

Việc dọn dẹp được để lại cho bước sau.  
*Cleanup is deferred to a later step.*

Kiến trúc này có tên là **LSM-tree**.  
*This architecture is called an **LSM-tree**.*

LSM-tree là viết tắt của **Log-Structured Merge-tree**.  
*LSM-tree stands for **Log-Structured Merge-tree**.*

Tên tiếng Việt là cây hợp nhất kiểu nhật ký.  
*The Vietnamese meaning is log-structured merge tree.*

Bạn chưa cần hiểu chữ "tree".  
*You do not need to understand the word "tree" yet.*

Bạn chỉ cần nhớ cơ chế chính.  
*You only need to remember the main mechanism.*

LSM-tree luôn ghi nối thêm.  
*An LSM-tree always appends writes.*

Do đó tốc độ ghi rất nhanh.  
*Therefore, write speed is very high.*

Hệ thống phải dọn dẹp về sau.  
*The system must clean up later.*

Tầng ADVANCED sẽ giải thích việc dọn dẹp.  
*The ADVANCED level will explain cleanup.*

> 🧩 **Hệ quả của "bất biến" — update và delete**  
> *🧩 Consequences of immutability — update and delete*
>
> SSTable không thể được sửa.  
> *An SSTable cannot be modified.*
>
> Cassandra sửa dữ liệu bằng một bản mới.  
> *Cassandra updates data through a new version.*
>
> Bản mới có mốc thời gian mới hơn.  
> *The new version has a newer timestamp.*
>
> SSTable cũng không hỗ trợ xóa tại chỗ.  
> *An SSTable also prevents in-place deletion.*
>
> Cassandra ghi một dấu hiệu đặc biệt.  
> *Cassandra writes a special marker.*
>
> Dấu hiệu này được gọi là **tombstone — bia mộ**.  
> *This marker is called a **tombstone**.*
>
> Tombstone đánh dấu dữ liệu đã bị xóa.  
> *A tombstone marks deleted data.*
>
> Lúc đọc, Cassandra gộp mọi phiên bản.  
> *During a read, Cassandra merges all versions.*
>
> Cassandra lấy phiên bản mới nhất.  
> *Cassandra selects the newest version.*
>
> Bạn hãy nhớ cách update bằng bản mới.  
> *Remember the new-version update method.*
>
> Bạn cũng hãy nhớ tombstone.  
> *Also remember tombstones.*
>
> Hai cơ chế này sẽ gây rắc rối về sau.  
> *These two mechanisms will cause later problems.*

## 2.4. Đường đi của một lượt ĐỌC — vì sao đọc khó hơn ghi
*2.4. The READ path — why reads are harder than writes*

Một dòng có thể được ghi nhiều lần.  
*A row can receive multiple writes.*

Các phiên bản của dòng nằm rải rác.  
*The row versions remain scattered.*

Một phiên bản có thể nằm trong memtable.  
*One version may reside in the memtable.*

Các phiên bản khác có thể nằm trong nhiều SSTable.  
*Other versions may reside in several SSTables.*

Các SSTable nằm trên đĩa.  
*The SSTables reside on disk.*

Lúc đọc, Cassandra phải gộp các mảnh.  
*During a read, Cassandra must merge the pieces.*

Sau đó Cassandra lấy phiên bản mới nhất.  
*Cassandra then selects the newest version.*

Cassandra không muốn mở mọi file.  
*Cassandra does not want to open every file.*

Cassandra sử dụng **bloom filter — bộ lọc Bloom**.  
*Cassandra uses a **Bloom filter**.*

Bloom filter là một mẹo kiểm tra rất nhanh.  
*A Bloom filter is a very fast checking technique.*

Mẹo này trả lời một câu hỏi cụ thể.  
*This technique answers one specific question.*

*"File này chắc chắn không chứa chìa khóa cần tìm phải không?"*  
*"Does this file definitely not contain the requested key?"*

Bloom filter giúp Cassandra bỏ qua nhiều file vô can.  
*A Bloom filter helps Cassandra skip many irrelevant files.*

Cassandra chỉ mở vài file cần thiết.  
*Cassandra opens only a few necessary files.*

> **Ghi nhớ cân bằng — ghi và đọc**  
> *Balanced takeaway — writes and reads*
>
> Cassandra ghi nhanh hơn đọc.  
> *Cassandra writes faster than it reads.*
>
> Ghi chỉ nối thêm dữ liệu.  
> *A write only appends data.*
>
> Đọc phải gom nhiều mảnh.  
> *A read must collect several pieces.*
>
> Cassandra rất hợp với hệ thống ghi nhiều.  
> *Cassandra suits write-heavy systems very well.*
>
> Kiểu tải này được gọi là **write-heavy — ghi nhiều**.  
> *This workload is called **write-heavy**.*

## 2.5. Thiết kế bảng kiểu "QUERY-FIRST" — chỗ vấp lớn nhất 🧩
*2.5. "QUERY-FIRST" table design — the biggest stumbling block 🧩*

Đây là phần quan trọng nhất của tầng này.  
*This is the most important part of this level.*

Phần này gây sốc cho người quen SQL.  
*This part shocks people familiar with SQL.*

Bạn hãy đọc phần này thật chậm.  
*Read this section slowly.*

Trong thế giới SQL cũ, bạn thiết kế bảng theo dữ liệu.  
*In the traditional SQL world, you design tables around data.*

Bạn chia dữ liệu thành các phần gọn gàng.  
*You divide data into tidy parts.*

Bạn tránh lưu dữ liệu trùng lặp.  
*You avoid duplicate data.*

Cách này được gọi là **normalize — chuẩn hóa**.  
*This approach is called **normalize**.*

Lúc cần, bạn ghép các bảng lại.  
*At query time, you combine the tables.*

Thao tác đó được gọi là **JOIN — nối bảng**.  
*That operation is called a **JOIN**.*

JOIN ghép bảng theo một cột chung.  
*A JOIN combines tables through a shared column.*

Cassandra lật ngược tư duy đó.  
*Cassandra reverses that approach.*

Bạn thiết kế bảng theo câu hỏi dự kiến.  
*You design tables around expected questions.*

Cách này được gọi là **query-first — câu hỏi trước**.  
*This approach is called **query-first**.*

**Query — câu truy vấn** là một lệnh hỏi dữ liệu.  
*A **query** is a data request.*

Quy trình query-first gồm ba bước.  
*The query-first process has three steps.*

1. Bạn liệt kê trước các câu hỏi của hệ thống.  
   *First, list the system's questions.*

2. Mỗi câu hỏi có một bảng riêng.  
   *Each question receives its own table.*

3. Bảng đó phục vụ đúng câu hỏi tương ứng.  
   *That table serves the matching question.*

4. Bạn chấp nhận dữ liệu trùng giữa các bảng.  
   *You accept duplicate data across tables.*

5. Cách này được gọi là **denormalization — phi chuẩn hóa**.  
   *This approach is called **denormalization**.*

6. Denormalization cố tình lưu trùng dữ liệu.  
   *Denormalization deliberately duplicates data.*

7. Mục tiêu là tăng tốc truy vấn.  
   *The goal is faster queries.*

Cách làm này có vẻ ngược đời.  
*This approach may seem unusual.*

Cassandra không cho JOIN tùy tiện.  
*Cassandra does not allow arbitrary JOIN operations.*

Cassandra cũng không cho hỏi dữ liệu lung tung.  
*Cassandra also rejects arbitrary queries.*

Cassandra chỉ nhanh với câu hỏi đúng theo chìa khóa.  
*Cassandra is fast only for key-aligned queries.*

Do đó bảng phải khớp với câu hỏi.  
*Therefore, each table must match its query.*

Bây giờ ta phân tích khóa chính.  
*Now we analyze the primary key.*

Ở BASIC, khóa chính được mô tả bằng một cột.  
*At the BASIC level, the primary key used one column.*

Thực tế khóa chính có thể gồm hai phần.  
*In practice, a primary key can have two parts.*

- **Partition key — khóa phân vùng** quyết định máy lưu dòng.  
  *The **partition key** determines the row's machine.*

- Cassandra băm partition key.  
  *Cassandra hashes the partition key.*

- Đây chính là phép băm trong phần BASIC.  
  *This is the same hash from the BASIC section.*

- Một truy vấn nhanh phải nêu partition key.  
  *A fast query must specify the partition key.*

- **Clustering key — khóa sắp xếp** quyết định thứ tự dòng.  
  *The **clustering key** determines row order.*

- Thứ tự này áp dụng bên trong một partition.  
  *This order applies inside one partition.*

- Chữ "cluster" ở đây có nghĩa gom và sắp.  
  *The word "cluster" here means grouping and ordering.*

Ví dụ sau minh họa hai loại khóa.  
*The following example illustrates both key types.*

```sql
-- Bảng thiết kế cho đúng câu hỏi:
-- A table designed for one exact query:

-- "lấy các bài đăng của MỘT user, sắp mới nhất lên trước"
-- "get one user's posts with the newest post first"
CREATE TABLE shop.posts_by_user (
  user_id    text,           -- partition key: gom mọi bài của 1 user về cùng chỗ
                             -- partition key: group one user's posts together
  created_at timestamp,      -- clustering key: sắp theo thời gian
                             -- clustering key: sort by time
  post_id    uuid,
  content    text,
  PRIMARY KEY (user_id, created_at)
) WITH CLUSTERING ORDER BY (created_at DESC);
-- DESC = descending = giảm dần → mới nhất nằm trên
-- DESC = descending → the newest item appears first
```

Mọi bài của cùng một `user_id` được gom lại.  
*All posts for one `user_id` stay together.*

Các bài đó nằm trên cùng một máy.  
*Those posts reside on the same machine.*

Partition key tạo ra cách gom này.  
*The partition key creates this grouping.*

Bên trong partition, các bài được sắp theo thời gian.  
*Inside the partition, the posts are ordered by time.*

Thứ tự thời gian là giảm dần.  
*The time order is descending.*

Clustering key tạo ra thứ tự này.  
*The clustering key creates this order.*

Truy vấn có thể lấy 20 bài mới nhất.  
*The query can retrieve the newest 20 posts.*

Ví dụ truy vấn dùng user `u123`.  
*The example query uses user `u123`.*

Truy vấn này chạy cực nhanh.  
*This query runs extremely fast.*

Thiết kế này có một cái giá.  
*This design has a cost.*

Bạn có thể cần một câu hỏi mới.  
*You may need a new question.*

Ví dụ là mọi bài chứa hashtag X.  
*One example is every post containing hashtag X.*

Bảng hiện tại không trả lời nhanh câu hỏi đó.  
*The current table cannot answer that question quickly.*

Bạn thường phải tạo một bảng khác.  
*You usually need another table.*

Bảng mới phục vụ riêng câu hỏi mới.  
*The new table serves the new question.*

Cassandra thường lưu trùng dữ liệu qua nhiều bảng.  
*Cassandra commonly duplicates data across tables.*

Cách làm này hoàn toàn bình thường trong Cassandra.  
*This practice is completely normal in Cassandra.*

## 2.6. "Núm vặn" nhất quán — điều rất đặc trưng của Cassandra
*2.6. The consistency "dial" — a distinctive Cassandra feature*

Dữ liệu có nhiều bản sao trên nhiều máy.  
*Data has several replicas across machines.*

Một lượt ghi phải cập nhật các bản sao.  
*A write must update the replicas.*

Hệ thống có thể chờ cả 3 bản.  
*The system may wait for all three replicas.*

Sau đó lượt ghi mới được xem là thành công.  
*The write then counts as successful.*

Hệ thống cũng có thể chỉ chờ 1 bản.  
*The system may instead wait for one replica.*

Lựa chọn này ảnh hưởng đến tốc độ.  
*This choice affects speed.*

Lựa chọn này cũng ảnh hưởng đến độ tin cậy.  
*This choice also affects reliability.*

Cassandra cho phép điều chỉnh lựa chọn này.  
*Cassandra lets you adjust this choice.*

Bạn có thể chỉnh nó cho từng câu lệnh.  
*You can adjust it for each statement.*

Khả năng này được gọi là **tunable consistency — tính nhất quán điều chỉnh được**.  
*This capability is called **tunable consistency**.*

**Tunable — điều chỉnh được** mô tả khả năng thay đổi mức.  
***Tunable** describes an adjustable level.*

**Consistency — tính nhất quán** mô tả độ khớp giữa các bản sao.  
***Consistency** describes agreement among replicas.*

Consistency cũng liên quan đến dữ liệu mới nhất.  
*Consistency also concerns the newest data.*

Cassandra cung cấp hai núm điều chỉnh chính.  
*Cassandra provides two main controls.*

- **Replication factor (RF) — hệ số nhân bản** là số bản sao.  
  ***Replication factor (RF)** is the replica count.*

- RF xác định số bản được giữ cho mỗi dòng.  
  *RF determines the copies stored for each row.*

- RF = 3 nghĩa là mỗi dòng có 3 bản.  
  *RF = 3 means each row has three copies.*

- Ba bản đó nằm trên 3 máy.  
  *Those copies reside on three machines.*

- **Consistency level (CL) — mức nhất quán** là số phản hồi cần thiết.  
  ***Consistency level (CL)** is the required response count.*

- Một lệnh chỉ hoàn thành sau đủ số phản hồi.  
  *A statement completes only after enough responses.*

- Cassandra có vài mức CL phổ biến.  
  *Cassandra has several common CL values.*

  - **ONE** chỉ cần 1 bản trả lời.  
    ***ONE** requires one replica response.*

  - ONE tạo tốc độ cao nhất.  
    *ONE provides the highest speed.*

  - Một lượt đọc ONE có thể gặp bản cũ.  
    *A ONE read may receive an old replica.*

  - **QUORUM — số đông** yêu cầu quá bán số bản.  
    ***QUORUM** requires a majority of replicas.*

  - Nghĩa gốc của quorum là "đủ túc số".  
    *The original meaning of quorum is a sufficient attendance count.*

  - Với RF = 3, QUORUM cần 2 bản.  
    *With RF = 3, QUORUM requires two replicas.*

  - **ALL** yêu cầu tất cả các bản trả lời.  
    ***ALL** requires every replica response.*

  - ALL cho độ chắc chắn cao nhất.  
    *ALL provides the strongest assurance.*

  - ALL có tốc độ thấp hơn.  
    *ALL has lower speed.*

  - Một máy chết có thể làm lệnh ALL thất bại.  
    *One failed machine can break an ALL request.*

**Có một mẹo vàng cho nhất quán mạnh.**  
*There is one golden rule for strong consistency.*

Công thức này thường xuất hiện trong phỏng vấn.  
*This formula often appears in interviews.*

> Số bản ghi được ký hiệu là W.  
> *The write replica count is W.*
>
> Số bản đọc được ký hiệu là R.  
> *The read replica count is R.*
>
> Tổng số bản sao được ký hiệu là RF.  
> *The total replica count is RF.*
>
> Điều kiện là **W + R > RF**.  
> *The condition is **W + R > RF**.*
>
> Điều kiện này bảo đảm đọc ra bản mới nhất.  
> *This condition guarantees the newest version.*
>
> Ví dụ dùng RF = 3.  
> *The example uses RF = 3.*
>
> Ghi QUORUM cần 2 bản.  
> *A QUORUM write requires two replicas.*
>
> Đọc QUORUM cũng cần 2 bản.  
> *A QUORUM read also requires two replicas.*
>
> Khi đó 2 + 2 = 4.  
> *In that case, 2 + 2 = 4.*
>
> Giá trị 4 lớn hơn 3.  
> *The value 4 is greater than 3.*
>
> Điều kiện được thỏa mãn.  
> *The condition is satisfied.*
>
> Kết quả là **strong consistency — nhất quán mạnh**.  
> *The result is **strong consistency**.*
>
> Hệ thống luôn đọc ra dữ liệu mới nhất.  
> *The system always reads the newest data.*

Công thức này đúng nhờ sự chồng lấn.  
*This formula works through overlap.*

Tập máy ghi chứa W máy.  
*The write set contains W machines.*

Tập máy đọc chứa R máy.  
*The read set contains R machines.*

Hai tập buộc phải chồng lấn ít nhất một máy.  
*The two sets must overlap by at least one machine.*

Máy chồng lấn giữ bản mới nhất.  
*The overlapping machine holds the newest version.*

Do đó lượt đọc không thể bỏ sót bản mới.  
*Therefore, the read cannot miss the newest version.*

Điều kiện W + R > RF tạo ra giao nhau.  
*The condition W + R > RF creates this intersection.*

> **Một câu cần nhớ về consistency — cái núm**  
> *One consistency takeaway — the dial*
>
> Cassandra mặc định ưu tiên khả năng luôn dùng được.  
> *Cassandra favors continued availability by default.*
>
> Cassandra không mặc định ưu tiên độ khớp tuyệt đối.  
> *Cassandra does not favor perfect agreement by default.*
>
> Bạn có thể vặn núm để tăng độ nhất quán.  
> *You can turn the dial toward stronger consistency.*
>
> Độ nhất quán cao hơn làm tốc độ giảm.  
> *Stronger consistency reduces speed.*
>
> Consistency là một cái núm.  
> *Consistency is a dial.*
>
> Consistency không phải công tắc bật hoặc tắt.  
> *Consistency is not an on-off switch.*

## 2.7. ⚠️ Ba lỗi kinh điển của người mới (tránh ngay)
*2.7. ⚠️ Three classic beginner mistakes*

1. **Người mới bê nguyên tư duy SQL sang Cassandra.**  
   *Beginners often carry SQL thinking into Cassandra.*

2. Họ thiết kế bảng gọn gàng.  
   *They design tidy tables.*

3. Họ tránh dữ liệu trùng lặp.  
   *They avoid duplicate data.*

4. Sau đó họ định dùng JOIN.  
   *They then expect to use JOIN.*

5. Cassandra không hỗ trợ cách làm đó.  
   *Cassandra does not support that approach.*

6. Cách sửa là dùng query-first.  
   *The fix is query-first design.*

7. Mỗi câu hỏi cần một bảng.  
   *Each question needs one table.*

8. Bạn phải chấp nhận dữ liệu trùng.  
   *You must accept duplicate data.*

9. **Người mới hỏi theo cột không phải khóa.**  
   *Beginners often query a non-key column.*

10. Câu hỏi có thể thiếu partition key.  
    *The query may omit the partition key.*

11. Cassandra có thể chặn câu hỏi đó.  
    *Cassandra may reject that query.*

12. Cassandra cũng có thể yêu cầu `ALLOW FILTERING`.  
    *Cassandra may also require `ALLOW FILTERING`.*

13. `ALLOW FILTERING` có nghĩa là cho phép quét lọc.  
    *`ALLOW FILTERING` means permit filtering through scanning.*

14. Thao tác này quét toàn bộ cluster.  
    *This operation scans the whole cluster.*

15. Thao tác này cực kỳ chậm.  
    *This operation is extremely slow.*

16. Cách sửa là thiết kế partition key phù hợp.  
    *The fix is a suitable partition key.*

17. Partition key phải khớp với câu hỏi.  
    *The partition key must match the query.*

18. **Người mới tạo partition phình to không giới hạn.**  
    *Beginners often create unbounded partitions.*

19. Tính chất này được gọi là **unbounded — không có chặn trên**.  
    *This property is called **unbounded**.*

20. Ví dụ là mọi sự kiện nằm trong một partition.  
    *One example puts every event in one partition.*

21. Khi đó một máy phải gánh toàn bộ dữ liệu.  
    *One machine then carries all the data.*

22. Tải sẽ bị phân bố lệch.  
    *The load becomes uneven.*

23. Tốc độ đọc sẽ giảm.  
    *Read speed decreases.*

24. Cách sửa là chia partition nhỏ hơn.  
    *The fix is smaller partitions.*

25. Bạn có thể chia dữ liệu theo tháng.  
    *You can divide data by month.*

26. Kỹ thuật này được gọi là **bucketing — chia thùng**.  
    *This technique is called **bucketing**.*

## ✅ Tự kiểm tầng INTERMEDIATE
*✅ INTERMEDIATE self-check*

1. Một lượt ghi đi qua commit log.  
   *A write passes through the commit log.*

2. Sau đó dữ liệu đi vào memtable.  
   *The data then enters the memtable.*

3. Cuối cùng dữ liệu trở thành SSTable.  
   *The data finally becomes an SSTable.*

4. Tại sao thao tác append giúp ghi nhanh?  
   *Why does append make writes fast?*

5. Partition key quyết định điều gì?  
   *What does the partition key determine?*

6. Clustering key quyết định điều gì?  
   *What does the clustering key determine?*

7. Giả sử RF bằng 3.  
   *Assume RF equals 3.*

8. Bạn muốn chắc chắn đọc ra bản mới nhất.  
   *You want to guarantee the newest version.*

9. CL đọc nên đặt ở mức nào?  
   *Which read CL should you use?*

10. CL ghi nên đặt ở mức nào?  
    *Which write CL should you use?*

11. Hãy giải thích bằng công thức W + R > RF.  
    *Explain your answer with W + R > RF.*

12. Tại sao Cassandra cố tình lưu trùng dữ liệu?  
    *Why does Cassandra deliberately duplicate data?*

---

# Phần 3 — 🔴 ADVANCED: Những chỗ khó và hay gây sập
*Part 3 — 🔴 ADVANCED: difficult areas with failure risks*

> Tầng INTERMEDIATE giới thiệu cơ chế ghi nối thêm.  
> *The INTERMEDIATE level introduced append-only writes.*
>
> Việc dọn dẹp được để lại cho bước sau.  
> *Cleanup remains deferred to a later step.*
>
> Tầng đó cũng giới thiệu SSTable bất biến.  
> *That level also introduced immutable SSTables.*
>
> Tầng này giải thích hoạt động dọn dẹp.  
> *This level explains cleanup.*
>
> Tầng này giải thích nguy cơ từ việc xóa nhiều.  
> *This level explains the danger of frequent deletion.*
>
> Tầng này giải thích sự đồng bộ giữa các bản sao.  
> *This level explains replica synchronization.*
>
> Tầng này cũng giới thiệu vector search.  
> *This level also introduces vector search.*

## 3.1. Dọn rác (compaction) và "bia mộ" (tombstone) — cái giá của ghi nhanh
*3.1. Cleanup (compaction) and tombstones — the cost of fast writes*

Mỗi lần sửa một dòng, Cassandra không sửa tại chỗ.  
*Cassandra does not update a row in place.*

Cassandra ghi một phiên bản mới.  
*Cassandra writes a new version.*

Mỗi lần xóa, Cassandra ghi một tombstone.  
*Every deletion writes a tombstone.*

SSTable luôn bất biến.  
*An SSTable always remains immutable.*

Một dòng dần có nhiều phiên bản.  
*A row gradually gains many versions.*

Các phiên bản nằm trong nhiều file.  
*The versions reside in several files.*

Số file sẽ tiếp tục tăng.  
*The file count continues to grow.*

Lượt đọc phải gom nhiều mảnh hơn.  
*Reads must collect more pieces.*

Do đó tốc độ đọc sẽ giảm dần.  
*Therefore, read speed gradually decreases.*

Giải pháp là **compaction — nén và hợp nhất**.  
*The solution is **compaction**.*

Compaction là một tiến trình chạy nền.  
*Compaction is a background process.*

Tiến trình này gộp nhiều SSTable.  
*The process merges several SSTables.*

Kết quả là số SSTable ít hơn.  
*The result is fewer SSTables.*

Trong lúc gộp, Cassandra loại bỏ bản cũ.  
*During the merge, Cassandra removes old versions.*

Các bản này đã bị phiên bản mới thay thế.  
*Newer versions have replaced those versions.*

Cassandra cũng dọn các tombstone quá hạn.  
*Cassandra also removes expired tombstones.*

Đây là phần dọn dẹp để sau.  
*This is the deferred cleanup.*

Tầng trước đã giới thiệu ý tưởng này.  
*The previous level introduced this idea.*

Compaction là cái giá trả sau của ghi nhanh.  
*Compaction is the deferred cost of fast writes.*

**Tombstone là một kẻ thù âm thầm.**  
*A tombstone is a silent enemy.*

Vấn đề này thường gây sập hệ thống production.  
*This issue often harms production systems.*

Mỗi lượt xóa tạo một tombstone.  
*Every deletion creates one tombstone.*

Nhiều lượt xóa tạo ra nhiều tombstone.  
*Many deletions create many tombstones.*

Các tombstone có thể chất thành đống.  
*The tombstones can accumulate.*

Compaction cần thời gian để dọn chúng.  
*Compaction needs time to remove them.*

Trước lúc đó, lượt đọc vẫn gặp tombstone.  
*Before cleanup, reads still encounter tombstones.*

Mỗi lượt đọc phải lướt qua đống bia mộ.  
*Every read must scan the tombstone pile.*

Tốc độ đọc sẽ giảm dần.  
*Read speed gradually decreases.*

Trường hợp nặng có thể gây **timeout — quá thời gian chờ**.  
*Severe cases can cause a **timeout**.*

Một lệnh timeout vượt quá thời gian cho phép.  
*A timed-out request exceeds the allowed duration.*

Hệ thống sẽ hủy lệnh đó.  
*The system cancels that request.*

Kết luận thực chiến rất rõ ràng.  
*The production conclusion is clear.*

Cassandra không hợp workload xóa nhiều.  
*Cassandra does not suit deletion-heavy workloads.*

Cassandra cũng không hợp workload ghi đè nhiều.  
*Cassandra also does not suit overwrite-heavy workloads.*

**Workload — kiểu tải công việc** mô tả hoạt động chính của hệ thống.  
*A **workload** describes a system's main activity.*

> 🧩 Cột vector hoạt động tốt nhất với ít update.  
> *🧩 A vector column works best with few updates.*
>
> Cột vector cũng hoạt động tốt nhất với ít delete.  
> *A vector column also works best with few deletions.*
>
> Mỗi update tạo thêm tombstone hoặc phiên bản mới.  
> *Each update creates another tombstone or version.*
>
> Mỗi delete cũng tạo thêm tombstone.  
> *Each deletion also creates another tombstone.*
>
> Chỉ mục tìm kiếm có thể phải xây lại.  
> *The search index may require rebuilding.*
>
> Việc xây lại chỉ mục rất tốn kém.  
> *Index rebuilding is very expensive.*

Có vài **compaction strategy — chiến lược dọn** phổ biến.  
*Several common **compaction strategies** exist.*

Bạn chỉ cần nhận ra tên của chúng.  
*You only need to recognize their names.*

- **STCS** là viết tắt của **Size-Tiered**.  
  ***STCS** stands for **Size-Tiered**.*

- STCS gộp SSTable theo kích thước.  
  *STCS merges SSTables by size.*

- STCS phù hợp với hệ thống ghi nhiều.  
  *STCS suits write-heavy systems.*

- **LCS** là viết tắt của **Leveled**.  
  ***LCS** stands for **Leveled**.*

- LCS gộp SSTable theo tầng.  
  *LCS merges SSTables by level.*

- LCS phù hợp với hệ thống đọc nhiều.  
  *LCS suits read-heavy systems.*

- **UCS** là viết tắt của **Unified Compaction Strategy**.  
  ***UCS** stands for **Unified Compaction Strategy**.*

- UCS là chiến lược mới trong **Cassandra 5.0**.  
  *UCS is a new strategy in **Cassandra 5.0**.*

- UCS kết hợp ưu điểm của STCS và LCS.  
  *UCS combines the strengths of STCS and LCS.*

## 3.2. Làm sao các bản sao vẫn khớp nhau (dù không có ông chủ)
*3.2. How replicas stay aligned without a boss*

Cassandra không có ông chủ điều phối.  
*Cassandra has no coordinating boss.*

Một dòng có thể có 3 bản sao.  
*A row may have three replicas.*

Các bản sao vẫn cần được đồng bộ.  
*The replicas still require synchronization.*

Cassandra có vài cơ chế sửa sai.  
*Cassandra has several correction mechanisms.*

Bạn có thể hình dung một nhóm bạn tự sửa sai.  
*Imagine a group of friends correcting each other.*

- **Hinted handoff — trao lại theo gợi ý** xử lý máy đích bị lỗi.  
  ***Hinted handoff** handles a failed destination machine.*

- Một lượt ghi có thể gặp máy đích đang chết.  
  *A write may encounter a failed destination machine.*

- Máy điều phối sẽ giữ giùm một mẩu ghi chú.  
  *The coordinator keeps a small note.*

- Mẩu ghi chú đó được gọi là **hint — lời nhắc**.  
  *That note is called a **hint**.*

- Máy đích có thể hoạt động trở lại.  
  *The destination machine may recover.*

- Máy điều phối sẽ giao lại hint.  
  *The coordinator then delivers the hint.*

- Máy đích dùng hint để cập nhật dữ liệu.  
  *The destination uses the hint for its update.*

- Hình ảnh tương ứng là đồng nghiệp nghỉ ốm.  
  *The matching image is a sick colleague.*

- Bạn giữ giùm một lời nhắn.  
  *You hold a message for that colleague.*

- Hôm sau bạn giao lại lời nhắn.  
  *You deliver the message the next day.*

- **Read repair — sửa lúc đọc** xử lý bản sao lệch nhau.  
  ***Read repair** handles inconsistent replicas.*

- Cassandra có thể phát hiện sự lệch trong lúc đọc.  
  *Cassandra may detect divergence during a read.*

- Cassandra âm thầm cập nhật bản cũ.  
  *Cassandra silently updates the old replica.*

- Phiên bản mới nhất được dùng làm nguồn.  
  *The newest version serves as the source.*

- Việc sửa diễn ra ngay trong lượt đọc.  
  *The repair happens during the read.*

- **Anti-entropy repair — đồng bộ chống lệch** là đồng bộ đầy đủ.  
  ***Anti-entropy repair** is a full synchronization process.*

- Cơ chế này chạy bằng lệnh `nodetool repair`.  
  *This mechanism runs through `nodetool repair`.*

- Nó đồng bộ dữ liệu giữa các bản sao.  
  *It synchronizes data among replicas.*

- Nó sử dụng **Merkle tree — cây Merkle**.  
  *It uses a **Merkle tree**.*

- Merkle tree so sánh hai kho dữ liệu rất nhanh.  
  *A Merkle tree compares two data stores quickly.*

- Cấu trúc này tìm đúng vùng khác nhau.  
  *This structure finds the exact differing region.*

- Hệ thống không phải so từng dòng.  
  *The system does not compare every row.*

- `nodetool repair` phải chạy định kỳ.  
  *`nodetool repair` must run periodically.*

- Quá trình này tốn nhiều tài nguyên.  
  *This process consumes substantial resources.*

- Đây là một gánh nặng vận hành thật sự.  
  *This is a real operational burden.*

- **nodetool — công cụ quản trị dòng lệnh** quản lý Cassandra.  
  ***nodetool** is Cassandra's command-line administration tool.*

- **Last-write-wins — bản ghi mới nhất thắng** giải quyết xung đột.  
  ***Last-write-wins** resolves conflicts.*

- Hai phiên bản có thể đụng nhau.  
  *Two versions may conflict.*

- Cassandra chọn phiên bản có timestamp mới hơn.  
  *Cassandra selects the version with the newer timestamp.*

- Đồng hồ của các máy phải chính xác.  
  *The machine clocks must be accurate.*

- Các đồng hồ có thể bị lệch.  
  *The clocks may drift apart.*

- Hiện tượng này được gọi là **clock skew — lệch đồng hồ**.  
  *This phenomenon is called **clock skew**.*

- Clock skew có thể làm bản sai chiến thắng.  
  *Clock skew may let the wrong version win.*

- Lỗi này rất khó tìm.  
  *This bug is very difficult to diagnose.*

## 3.3. Nhanh/chậm ở mức nào — bảng định vị hiệu năng
*3.3. Performance levels — a positioning table*

Ký hiệu **O(...)** được đọc là "Big-O".  
*The notation **O(...)** is read as "Big-O".*

Lập trình viên dùng nó để mô tả độ phức tạp.  
*Programmers use it to describe complexity.*

Độ phức tạp mô tả mức tăng của công việc.  
*Complexity describes growth in required work.*

Dữ liệu lớn hơn có thể làm công việc tăng.  
*Larger data may increase the work.*

**O(1)** biểu thị thời gian gần như không đổi.  
***O(1)** represents nearly constant work.*

Lượng dữ liệu có thể tăng.  
*The data volume may grow.*

Thời gian thao tác vẫn gần như giữ nguyên.  
*The operation time remains nearly unchanged.*

**O(N)** yêu cầu lướt qua toàn bộ N phần tử.  
***O(N)** requires scanning all N elements.*

Nhiều dữ liệu hơn tạo thời gian lâu hơn.  
*More data creates longer execution time.*

| Thao tác / Operation | Đặc điểm / Characteristic |
|---|---|
| Ghi (`write`) / Write | ~**O(1)**. Chỉ nối thêm vào commit log với memtable. Tốc độ rất cao. Tốc độ ổn định. / ~**O(1)**. It only appends to the commit log and memtable. Speed is very high. Speed is stable. |
| Đọc theo **partition key** / Read by **partition key** | Nhanh nhờ bloom filter với index. Cassandra vẫn phải gộp vài SSTable. / Fast through Bloom filters and indexes. Cassandra still merges several SSTables. |
| Đọc không có **partition key** / Read without a **partition key** | **O(N)**. Cassandra quét cả cluster qua `ALLOW FILTERING`. Bạn phải tránh thao tác này. / **O(N)**. Cassandra scans the whole cluster through `ALLOW FILTERING`. You must avoid this operation. |
| Scale / Scaling | Gần tuyến tính. Số máy tăng gấp đôi. Sức hệ thống tăng gần gấp đôi. / Nearly linear. The machine count doubles. System capacity nearly doubles. |

> **linear scaling — scale tuyến tính**  
> ***linear scaling — linear scaling***
>
> Bạn thêm máy vào hệ thống.  
> *You add machines to the system.*
>
> Sức hệ thống tăng theo tỉ lệ gần thẳng.  
> *System capacity grows at a nearly proportional rate.*
>
> Số máy tăng gấp đôi.  
> *The machine count doubles.*
>
> Khả năng hệ thống tăng gần gấp đôi.  
> *System capacity nearly doubles.*
>
> Đây là lời hứa lớn nhất của Cassandra.  
> *This is Cassandra's greatest promise.*
>
> Tầng STAFF sẽ phân tích sâu hơn.  
> *The STAFF level will analyze it further.*

## 3.4. Cassandra 5.0: Vector Search (đưa Cassandra vào cuộc chơi AI)
*3.4. Cassandra 5.0: Vector Search for AI*

Trước tiên, ta cần hiểu vector trong AI.  
*First, we need to understand vectors in AI.*

Hệ thống AI có thể nhận một nội dung.  
*An AI system can receive some content.*

Nội dung có thể là câu chữ.  
*The content may be text.*

Nội dung có thể là một hình ảnh.  
*The content may be an image.*

Nội dung cũng có thể là một sản phẩm.  
*The content may also be a product.*

AI biến nội dung thành một dãy số.  
*AI converts the content into a number sequence.*

Dãy số này được gọi là **embedding — phép nhúng**.  
*This number sequence is called an **embedding**.*

Embedding biểu diễn nội dung thành một điểm số học.  
*An embedding represents content as a mathematical point.*

Điểm này nằm trong một không gian số.  
*This point exists in a numeric space.*

Hai nội dung có thể giống nhau về ý nghĩa.  
*Two pieces of content may share similar meaning.*

Hai embedding tương ứng sẽ nằm gần nhau.  
*Their embeddings will lie near each other.*

Ta có thể tìm các sản phẩm tương tự.  
*We can search for similar products.*

Ta chỉ cần tìm các dãy số gần nhất.  
*We only need to find the nearest number sequences.*

Dãy số đích đại diện cho món đang xét.  
*The target sequence represents the current item.*

Việc tìm hàng xóm gần nhất được gọi là **ANN**.  
*Nearest-neighbor retrieval is called **ANN**.*

ANN là viết tắt của **Approximate Nearest Neighbor**.  
*ANN stands for **Approximate Nearest Neighbor**.*

Tên tiếng Việt là láng giềng gần nhất gần đúng.  
*The Vietnamese meaning is approximate nearest neighbor.*

Tìm chính xác tuyệt đối thường quá chậm.  
*Perfectly exact search is often too slow.*

ANN chấp nhận một sai số nhỏ.  
*ANN accepts a small error.*

Đổi lại, ANN chạy nhanh hơn nhiều.  
*In return, ANN runs much faster.*

**Cassandra 5.0** thêm khả năng này vào database.  
***Cassandra 5.0** adds this capability to the database.*

```sql
CREATE TABLE shop.products (
  id uuid PRIMARY KEY,
  name text,
  embedding VECTOR<FLOAT, 512>          -- kiểu VECTOR: một dãy 512 số thực (float)
                                         -- VECTOR type: a sequence of 512 float values
);

-- Tạo chỉ mục để tìm vector nhanh
-- Create an index for fast vector search
CREATE INDEX ann_idx ON shop.products(embedding) USING 'sai'
  WITH OPTIONS = { 'similarity_function': 'cosine' };
-- cosine: cách đo "hai vector giống nhau đến đâu"
-- cosine: a measure of vector similarity

-- Tìm 5 sản phẩm giống nhất với một vector cho trước
-- Find the five products most similar to a given vector
SELECT name FROM shop.products
ORDER BY embedding ANN OF [/* 512 con số của món đang xét */]
LIMIT 5;
```

Bây giờ ta giải nghĩa các từ mới.  
*Now we explain the new terms.*

- **VECTOR<FLOAT, 512>** là một kiểu dữ liệu vector.  
  ***VECTOR<FLOAT, 512>** is a vector data type.*

- Kiểu này chứa một dãy 512 số thực.  
  *This type contains 512 floating-point values.*

- Con số 512 là **dimension — số chiều**.  
  *The number 512 is the **dimension**.*

- Model AI quy định số chiều này.  
  *The AI model determines this dimension.*

- Số chiều phải cố định.  
  *The dimension must remain fixed.*

- **SAI** là viết tắt của **Storage-Attached Index**.  
  ***SAI** stands for **Storage-Attached Index**.*

- SAI có nghĩa là chỉ mục gắn liền lưu trữ.  
  *SAI means storage-attached index.*

- **Index — chỉ mục** là một cấu trúc phụ.  
  *An **index** is an auxiliary structure.*

- Index giúp hệ thống tìm dữ liệu nhanh.  
  *An index helps the system find data quickly.*

- Index giống mục lục cuối sách.  
  *An index resembles a book's index.*

- SAI gắn index theo từng SSTable.  
  *SAI attaches an index to each SSTable.*

- Cassandra có thể đổ RAM xuống đĩa.  
  *Cassandra may flush RAM data to disk.*

- Cassandra cũng có thể chạy compaction.  
  *Cassandra may also run compaction.*

- SAI tự bảo trì trong các quá trình đó.  
  *SAI maintains itself during those processes.*

- Hệ thống không phải xây lại toàn cluster.  
  *The system does not rebuild the whole cluster.*

- **ANN OF [...]** là cú pháp tìm vector gần nhất.  
  ***ANN OF [...]** is nearest-vector search syntax.*

- Cú pháp nhận một dãy số truy vấn.  
  *The syntax accepts a query vector.*

- Cassandra tìm các vector gần dãy đó.  
  *Cassandra finds vectors near that sequence.*

- Thuật toán bên dưới dựa trên **HNSW**.  
  *The underlying algorithm uses **HNSW**.*

- HNSW tổ chức vector thành mạng nhiều tầng.  
  *HNSW organizes vectors into a multilayer network.*

- Mạng này giúp nhảy nhanh đến vùng gần.  
  *This network enables fast jumps to nearby regions.*

- Mục tiêu là tìm hàng xóm nhanh.  
  *The goal is fast neighbor search.*

- Bạn chỉ cần nhớ mental model này.  
  *You only need to remember this mental model.*

- DataStax là một công ty Cassandra thương mại.  
  *DataStax is a commercial Cassandra company.*

- Bản DataStax dùng biến thể **JVector**.  
  *The DataStax version uses a **JVector** variant.*

- JVector cho phép index nằm trên đĩa.  
  *JVector allows the index to reside on disk.*

## 3.5. ⚠️ Các tình huống hỏng thường gặp (edge case)
*3.5. ⚠️ Common failure cases*

- **Tombstone có thể chất thành đống.**  
  ***Tombstones can accumulate.***

- Khi đó lượt đọc có thể timeout.  
  *Reads may then time out.*

- Bạn cần giám sát số lượng tombstone.  
  *You need to monitor tombstone counts.*

- Bạn phải cẩn thận với workload xóa nhiều.  
  *You must be careful with deletion-heavy workloads.*

- **Wide partition — partition quá lớn** gây lệch tải.  
  *A **wide partition** causes load imbalance.*

- Một máy có thể phải gánh quá nhiều dữ liệu.  
  *One machine may carry too much data.*

- Tốc độ đọc sẽ giảm.  
  *Read speed will decrease.*

- Máy có thể gặp **OOM — hết bộ nhớ**.  
  *The machine may encounter **OOM**.*

- OOM là viết tắt của **Out Of Memory**.  
  *OOM stands for **Out Of Memory**.*

- Tiến trình có thể chết sau OOM.  
  *The process may crash after OOM.*

- Sự xuất hiện của **`ALLOW FILTERING`** là dấu hiệu xấu.  
  ***`ALLOW FILTERING`** is a bad sign.*

- Nó gần như luôn báo hiệu thiết kế sai.  
  *It almost always signals a bad design.*

- Cassandra đang bị yêu cầu quét cả cluster.  
  *Cassandra is being forced to scan the whole cluster.*

- **Cột vector có thể bị sửa quá nhiều.**  
  *A vector column may receive too many updates.*

- Cột vector cũng có thể bị xóa quá nhiều.  
  *A vector column may also receive too many deletions.*

- Khi đó chỉ mục ANN sẽ xuống cấp.  
  *The ANN index then degrades.*

- Bạn nên ghi một bản mới.  
  *You should write a new version.*

- Bạn nên tránh cập nhật liên tục.  
  *You should avoid continuous updates.*

- **Repair có thể bị bỏ quên.**  
  ***Repair may be forgotten.***

- Các bản sao sẽ lệch nhau lâu ngày.  
  *The replicas will remain divergent for a long time.*

- Lượt đọc có thể trả về dữ liệu cũ.  
  *Reads may return old data.*

## ✅ Tự kiểm tầng ADVANCED
*✅ ADVANCED self-check*

1. SSTable là bất biến.  
   *An SSTable is immutable.*

2. Vậy thao tác sửa thực chất làm gì?  
   *What does an update actually do?*

3. Thao tác xóa thực chất làm gì?  
   *What does a deletion actually do?*

4. Compaction giải quyết vấn đề nào?  
   *Which problem does compaction solve?*

5. Tombstone là gì?  
   *What is a tombstone?*

6. Tại sao xóa nhiều gây nguy hiểm?  
   *Why are frequent deletions dangerous?*

7. Hãy kể hai cơ chế đồng bộ bản sao.  
   *Name two replica synchronization mechanisms.*

8. `nodetool repair` nặng nề ở điểm nào?  
   *Why is `nodetool repair` expensive?*

9. Vector search trong Cassandra 5.0 có nhiều thành phần.  
   *Vector search in Cassandra 5.0 has several components.*

10. Hãy nêu kiểu VECTOR.  
    *Name the VECTOR type.*

11. Hãy nêu chỉ mục SAI.  
    *Name the SAI index.*

12. Hãy nêu cú pháp ANN OF.  
    *Name the ANN OF syntax.*

---

# Phần 4 — 🟣 STAFF: Tư duy ra quyết định & thiết kế hệ thống
*Part 4 — 🟣 STAFF: decision-making and system design*

> Ba tầng trước giải thích hoạt động của Cassandra.  
> *The previous three levels explained Cassandra's operation.*
>
> Tầng này giải thích thời điểm nên dùng Cassandra.  
> *This level explains when to use Cassandra.*
>
> Tầng này giải thích thời điểm không nên dùng Cassandra.  
> *This level explains when to avoid Cassandra.*
>
> Tầng này so sánh Cassandra với đối thủ.  
> *This level compares Cassandra with its competitors.*
>
> Tầng này hướng dẫn trả lời câu hỏi thiết kế hệ thống.  
> *This level teaches system design answers.*
>
> Các câu hỏi này xuất hiện trong phỏng vấn.  
> *These questions appear in interviews.*
>
> Phần này phân biệt người biết Cassandra.  
> *This section distinguishes people who know Cassandra.*
>
> Phần này cũng phân biệt người ra quyết định được.  
> *This section also distinguishes capable decision-makers.*

## 4.1. Scale tuyến tính — lời hứa lớn nhất, và mặt sau của nó
*4.1. Linear scaling — the greatest promise and its downside*

Cassandra không có primary.  
*Cassandra has no primary.*

Cassandra không có một ông chủ.  
*Cassandra has no single boss.*

Do đó Cassandra không có nút thắt ghi trung tâm.  
*Therefore, Cassandra has no central write bottleneck.*

Bạn có thể thêm một máy.  
*You can add one machine.*

Vòng token sẽ tự chia lại.  
*The token ring redistributes itself.*

Sức ghi tăng gần tuyến tính.  
*Write capacity grows almost linearly.*

Mô hình một trưởng phòng không có ưu điểm này.  
*The single-manager model lacks this advantage.*

MongoDB mặc định giống mô hình đó.  
*MongoDB resembles that model by default.*

Cassandra phù hợp với hệ thống ghi nhiều.  
*Cassandra suits write-heavy systems.*

Cassandra cũng phù hợp với hệ thống toàn cầu.  
*Cassandra also suits global systems.*

Ví dụ đầu tiên là hệ thống IoT.  
*The first example is an IoT system.*

Ví dụ thứ hai là hệ thống log.  
*The second example is a logging system.*

Ví dụ thứ ba là hệ thống đo lường.  
*The third example is a measurement system.*

Ví dụ thứ tư là bảng tin mạng xã hội.  
*The fourth example is a social media feed.*

Các workload này giải thích lựa chọn Cassandra.  
*These workloads explain the choice of Cassandra.*

Staff phải hiểu mặt sau của lựa chọn này.  
*Staff engineers must understand the downside.*

Nút thắt của Cassandra không nằm ở ghi.  
*Cassandra's bottleneck does not sit in writes.*

Nút thắt có thể nằm ở compaction.  
*The bottleneck may sit in compaction.*

Nút thắt cũng có thể nằm ở repair.  
*The bottleneck may also sit in repair.*

Hai quá trình này tạo I/O nền.  
*These processes create background I/O.*

I/O nền tiêu tốn nhiều tài nguyên.  
*Background I/O consumes substantial resources.*

Một nút thắt khác là **hot partition — partition nóng**.  
*Another bottleneck is a **hot partition**.*

Một hot partition nhận quá nhiều lượt truy cập.  
*A hot partition receives too many requests.*

Nó cũng có thể chứa quá nhiều dữ liệu.  
*It may also contain too much data.*

Một máy sẽ bị quá tải.  
*One machine becomes overloaded.*

Các máy khác có thể vẫn rảnh.  
*Other machines may remain idle.*

Lượt đọc cũng có thể trở thành nút thắt.  
*Reads can also become a bottleneck.*

Cassandra phải gộp nhiều SSTable lúc đọc.  
*Cassandra must merge multiple SSTables during reads.*

## 4.2. Khi nào NÊN, khi nào KHÔNG NÊN dùng Cassandra
*4.2. When to use Cassandra and when to avoid it*

**NÊN dùng Cassandra trong các trường hợp sau.**  
*Use Cassandra in the following cases.*

- Workload có mức **write-heavy** cực lớn.  
  *The workload has extremely heavy writes.*

- Hệ thống ghi rất nhiều dữ liệu.  
  *The system writes massive amounts of data.*

- Hệ thống cần **always-on — luôn hoạt động**.  
  *The system requires **always-on** operation.*

- Hệ thống không được phép sập.  
  *The system must not go down.*

- Hệ thống cần no single point of failure.  
  *The system needs no single point of failure.*

- Hệ thống cần **multi-datacenter active-active — nhiều DC cùng ghi**.  
  *The system needs **multi-datacenter active-active** operation.*

- Nhiều vùng có thể ghi cùng lúc.  
  *Multiple regions can write at the same time.*

- Mô hình này không có một vùng chỉ đọc.  
  *This model has no read-only region.*

- Dữ liệu có dạng **time-series — chuỗi theo thời gian**.  
  *The data has a **time-series** form.*

- Ví dụ là dữ liệu log.  
  *One example is log data.*

- Ví dụ khác là dữ liệu sự kiện.  
  *Another example is event data.*

- Ví dụ khác là số đo cảm biến.  
  *Another example is sensor measurements.*

- Các câu hỏi đã được biết trước.  
  *The queries are known in advance.*

- Các câu hỏi có tính ổn định.  
  *The queries remain stable.*

- Hệ thống có thể dùng thiết kế query-first.  
  *The system can use query-first design.*

**KHÔNG NÊN dùng Cassandra trong các trường hợp sau.**  
*Avoid Cassandra in the following cases.*

- Hệ thống cần truy vấn linh hoạt.  
  *The system needs flexible queries.*

- Kiểu truy vấn này được gọi là **ad-hoc — tùy hứng**.  
  *This query style is called **ad-hoc**.*

- Các câu hỏi không được biết trước.  
  *The questions are not known in advance.*

- Hệ thống cần JOIN.  
  *The system needs JOIN operations.*

- Hệ thống cần lọc tùy ý theo nhiều cột.  
  *The system needs arbitrary filtering across many columns.*

- Bạn nên chọn **relational database — database quan hệ**.  
  *You should choose a **relational database**.*

- **Postgres** là một lựa chọn phù hợp.  
  ***Postgres** is one suitable choice.*

- MongoDB cũng có thể là một lựa chọn.  
  *MongoDB can also be a suitable choice.*

- Relational database dùng mô hình bảng quan hệ truyền thống.  
  *A relational database uses the traditional relational table model.*

- Hệ thống cần giao dịch ACID phức tạp.  
  *The system needs complex ACID transactions.*

- Các giao dịch có thể trải qua nhiều bảng.  
  *The transactions may span multiple tables.*

- **Transaction — giao dịch** là một nhóm thao tác.  
  *A **transaction** is a group of operations.*

- Nhóm thao tác phải thành công toàn bộ.  
  *The operation group must fully succeed.*

- Trường hợp khác là hủy toàn bộ.  
  *The alternative is a complete rollback.*

- Cách này thường được gọi là "được ăn cả, ngã về không".  
  *This behavior is often described as all or nothing.*

- **ACID** gồm bốn đảm bảo mạnh.  
  ***ACID** contains four strong guarantees.*

- **Atomicity — tính nguyên tử** là đảm bảo đầu tiên.  
  ***Atomicity** is the first guarantee.*

- **Consistency — tính nhất quán** là đảm bảo thứ hai.  
  ***Consistency** is the second guarantee.*

- **Isolation — tính cô lập** là đảm bảo thứ ba.  
  ***Isolation** is the third guarantee.*

- **Durability — tính bền** là đảm bảo thứ tư.  
  ***Durability** is the fourth guarantee.*

- Cassandra yếu trong nhóm giao dịch này.  
  *Cassandra is weak in this transaction category.*

- Cassandra chỉ có **lightweight transaction — giao dịch nhẹ**.  
  *Cassandra only has **lightweight transactions**.*

- Lightweight transaction có chi phí cao.  
  *A lightweight transaction is expensive.*

- Workload xóa nhiều không phù hợp.  
  *A deletion-heavy workload is unsuitable.*

- Workload ghi đè nhiều cũng không phù hợp.  
  *An overwrite-heavy workload is also unsuitable.*

- Hai workload này dễ tạo **tombstone hell — địa ngục bia mộ**.  
  *These workloads can create **tombstone hell**.*

- Dữ liệu có thể quá nhỏ.  
  *The dataset may be too small.*

- Team vận hành có thể quá nhỏ.  
  *The operations team may be too small.*

- Cassandra yêu cầu nhiều công việc repair.  
  *Cassandra requires substantial repair work.*

- Cassandra yêu cầu nhiều công việc compaction.  
  *Cassandra requires substantial compaction work.*

- Cassandra cũng cần nhiều tinh chỉnh.  
  *Cassandra also needs substantial tuning.*

- Chi phí vận hành có thể quá sức.  
  *The operational cost may be overwhelming.*

- Lựa chọn Cassandra có thể không đáng.  
  *Choosing Cassandra may not be worthwhile.*

## 4.3. 🆚 MongoDB vs Cassandra — bảng ôn phỏng vấn
*4.3. 🆚 MongoDB versus Cassandra — interview review table*

Trước tiên, ta cần hiểu một khái niệm thường gặp.  
*First, we need to understand one common concept.*

Khái niệm đó là **CAP theorem — định lý CAP**.  
*That concept is the **CAP theorem**.*

Một hệ phân tán có thể gặp chia cắt mạng.  
*A distributed system may experience a network partition.*

Hiện tượng này được gọi là **network partition — chia cắt mạng**.  
*This phenomenon is called a **network partition**.*

Một vài máy tạm thời không giao tiếp được.  
*Several machines temporarily cannot communicate.*

Trong tình huống đó, hệ thống phải chọn một ưu tiên.  
*In that situation, the system must choose one priority.*

Hệ thống không thể giữ trọn cả hai ưu tiên.  
*The system cannot fully preserve both priorities.*

- **C (Consistency) — tính nhất quán** ưu tiên dữ liệu mới nhất.  
  ***C (Consistency)** prioritizes the newest data.*

- Mọi bản đọc cần cho kết quả khớp nhau.  
  *Every read should return matching results.*

- **A (Availability) — tính sẵn sàng** ưu tiên khả năng phục vụ.  
  ***A (Availability)** prioritizes service continuity.*

- Hệ thống luôn tiếp nhận yêu cầu.  
  *The system continues accepting requests.*

**Cassandra chọn AP.**  
***Cassandra chooses AP.***

Cassandra ưu tiên khả năng luôn dùng được.  
*Cassandra prioritizes continued availability.*

Dữ liệu có thể chưa khớp ngay.  
*The data may not match immediately.*

Trạng thái này được gọi là **eventual consistency — nhất quán cuối cùng**.  
*This state is called **eventual consistency**.*

Các bản sao cuối cùng sẽ khớp nhau.  
*The replicas eventually become consistent.*

**MongoDB mặc định thiên CP.**  
***MongoDB favors CP by default.***

MongoDB ưu tiên độ khớp mạnh hơn.  
*MongoDB prioritizes stronger consistency.*

| Tiêu chí / Criterion | MongoDB | Cassandra |
|---|---|---|
| Kiến trúc / Architecture | Có 1 primary trong mỗi shard. / One primary exists in each shard. | **Masterless**. Các node ngang hàng. / **Masterless**. Nodes are peers. |
| CAP | Thiên **CP**. Nhất quán mạnh. / Favors **CP**. Strong consistency. | Thiên **AP**. Nhất quán điều chỉnh được. / Favors **AP**. Tunable consistency. |
| Cách tổ chức dữ liệu / Data organization | Document. JSON linh hoạt. / Documents. Flexible JSON. | Bảng rộng. Query-first. Dữ liệu lưu trùng. / Wide tables. Query-first. Duplicate data. |
| Sức ghi / Write capacity | Tốt. Primary hoặc shard có thể nghẽn. / Good. A primary or shard may bottleneck. | **Xuất sắc**. Append LSM. Không có nút thắt trung tâm. / **Excellent**. LSM appends. No central bottleneck. |
| Hỏi linh hoạt / Query flexibility | Cao. Hỗ trợ ad-hoc, tổng hợp, ghép. / High. Supports ad-hoc queries, aggregation, joins. | **Thấp**. Truy vấn phải theo khóa. Không JOIN. / **Low**. Queries must follow keys. No JOIN. |
| Nhiều vùng cùng ghi / Multi-region writes | Hạn chế. / Limited. | **Thế mạnh**. / **Core strength**. |
| Vector search | Có `$vectorSearch`. / Supports `$vectorSearch`. | Có `ANN OF` qua SAI. / Supports `ANN OF` through SAI. |
| Trường hợp phù hợp / Best fit | Yêu cầu thay đổi nhanh. Đọc phức tạp. / Rapidly changing requirements. Complex reads. | Ghi nhiều. Luôn bật. Đa vùng. Query cố định. / Heavy writes. Always-on. Multi-region. Fixed queries. |

> **Document / JSON — mô hình tài liệu linh hoạt**  
> ***Document / JSON — flexible document model***
>
> MongoDB lưu mỗi bản ghi như một tờ khai.  
> *MongoDB stores each record like a form.*
>
> Tờ khai này có cấu trúc mềm dẻo.  
> *This form has a flexible structure.*
>
> Bạn có thể thêm trường tùy ý.  
> *You can add fields freely.*
>
> Bạn cũng có thể bớt trường tùy ý.  
> *You can also remove fields freely.*
>
> Cassandra thích cấu trúc định trước.  
> *Cassandra prefers predefined structures.*
>
> Cấu trúc đó được thiết kế theo câu hỏi.  
> *That structure is designed around queries.*

## 4.4. Thiết kế bảng là KỸ NĂNG SỐNG CÒN 🧩
*4.4. Table design is a SURVIVAL SKILL 🧩*

Staff phải hiểu một điều quan trọng.  
*Staff engineers must understand one important point.*

Thất bại Cassandra thường không bắt nguồn từ database.  
*Cassandra failures often do not originate in the database.*

Thiết kế bảng sai thường là nguyên nhân.  
*Bad table design is often the cause.*

Người dùng có thể bê tư duy quan hệ sang Cassandra.  
*Users may bring relational thinking into Cassandra.*

Khi đó partition có thể bị lệch.  
*The partitions may then become imbalanced.*

Hệ thống có thể phải dùng `ALLOW FILTERING`.  
*The system may need `ALLOW FILTERING`.*

Hệ thống cũng có thể tạo quá nhiều tombstone.  
*The system may also create too many tombstones.*

Người dẫn dắt kỹ thuật phải làm bốn việc.  
*Technical leaders must perform four tasks.*

1. **Liệt kê các query pattern trước.**  
   *List the query patterns first.*

2. Query pattern là mẫu câu hỏi dự kiến.  
   *A query pattern is an expected query form.*

3. **Mỗi câu hỏi cần một bảng riêng.**  
   ***Each question needs its own table.***

4. Dữ liệu trùng lặp là chấp nhận được.  
   *Duplicate data is acceptable.*

5. **Partition key phải cân bằng tải.**  
   ***The partition key must balance load.***

6. Partition key phải khớp câu hỏi.  
   *The partition key must match the query.*

7. Partition key không được phình vô hạn.  
   *The partition key must not grow without bounds.*

8. **Thiết kế phải được review kỹ từ đầu.**  
   ***The design needs careful early review.***

9. Dữ liệu có thể đã được lưu rất nhiều.  
   *The system may already contain massive data.*

10. Việc đổi thiết kế lúc đó cực kỳ đắt.  
    *Changing the design then becomes extremely expensive.*

## 4.5. Chi phí & vận hành — "rẻ để scale, đắt để vận hành"
*4.5. Cost and operations — cheap to scale, expensive to operate*

- **Cassandra tốn nhiều dung lượng lưu trữ.**  
  ***Cassandra consumes substantial storage.***

- Hệ thống giữ nhiều bản sao theo RF.  
  *The system keeps multiple replicas according to RF.*

- Dung lượng tăng theo hệ số RF.  
  *Storage consumption grows with RF.*

- RF = 3 tạo mức lưu trữ gấp 3.  
  *RF = 3 creates triple storage consumption.*

- **Cassandra có chi phí vận hành lớn.**  
  ***Cassandra has high operational cost.***

- Team phải chạy `nodetool repair` định kỳ.  
  *The team must run `nodetool repair` periodically.*

- Team phải tinh chỉnh compaction.  
  *The team must tune compaction.*

- Team phải theo dõi tombstone.  
  *The team must monitor tombstones.*

- Team phải cân bằng token.  
  *The team must balance tokens.*

- Đây là một chi phí ẩn lớn.  
  *This is a large hidden cost.*

- **Cassandra cần giám sát kỹ.**  
  ***Cassandra needs careful monitoring.***

- Team cần theo dõi độ trễ đọc p99.  
  *The team must monitor p99 read latency.*

- **p99 latency — độ trễ p99** mô tả nhóm yêu cầu chậm nhất.  
  ***p99 latency** describes the slowest request group.*

- 99% yêu cầu nhanh hơn giá trị p99.  
  *Ninety-nine percent of requests are faster than the p99 value.*

- Team cần theo dõi tombstone trên mỗi truy vấn.  
  *The team must monitor tombstones per query.*

- Team cần theo dõi số compaction đang chờ.  
  *The team must monitor pending compactions.*

- Team cần theo dõi trạng thái repair.  
  *The team must monitor repair status.*

- Team cần theo dõi độ lệch giữa các bản sao.  
  *The team must monitor replica divergence.*

- Team cần theo dõi hot partition.  
  *The team must monitor hot partitions.*

- Team cần theo dõi dung lượng đĩa trên mỗi máy.  
  *The team must monitor disk usage on each machine.*

**Cách giải thích cho người không rành kỹ thuật như sau.**  
*Use the following explanation for nontechnical people.*

*"Cassandra giống một mạng lưới kho hàng toàn cầu."*  
*"Cassandra resembles a global warehouse network."*

*"Mạng lưới này không có kho trung tâm."*  
*"This network has no central warehouse."*

*"Mọi kho đều có thể nhận hàng."*  
*"Every warehouse can receive goods."*

*"Một kho có thể bị cháy."*  
*"One warehouse may burn down."*

*"Các kho khác vẫn tiếp tục hoạt động."*  
*"The other warehouses continue operating."*

*"Hàng hóa phải được xếp theo cách khách sẽ tìm."*  
*"Goods must be arranged around customer searches."*

*"Người dùng không thể lục lọi theo mọi cách."*  
*"Users cannot search in every arbitrary way."*

## 4.6. 📐 Câu hỏi thiết kế hệ thống mẫu + khung trả lời tầm staff
*4.6. 📐 Sample system design question with a Staff-level answer framework*

> **Đề — bài toán thiết kế**  
> ***Prompt — design problem***
>
> Hãy thiết kế hệ thống theo dõi lượt xem.  
> *Design a view-tracking system.*
>
> Hệ thống cũng cần gợi ý nội dung.  
> *The system also needs content recommendations.*
>
> Nền tảng streaming hoạt động trên toàn cầu.  
> *The streaming platform operates globally.*
>
> Hệ thống ghi hàng tỷ sự kiện xem mỗi ngày.  
> *The system records billions of viewing events daily.*
>
> Hệ thống phải luôn sẵn sàng.  
> *The system must remain available.*
>
> Hệ thống cần gợi ý nội dung tương tự.  
> *The system needs similar-content recommendations.*

Một câu trả lời ấn tượng có năm nhịp.  
*An impressive answer has five stages.*

1. **Nhịp 1 là hỏi lại cho rõ.**  
   *Stage 1 is clarification.*

2. Hãy hỏi tỉ lệ ghi trên đọc.  
   *Ask about the write-to-read ratio.*

3. Hãy hỏi nhu cầu active-active đa vùng.  
   *Ask about multi-region active-active requirements.*

4. Hãy hỏi tốc độ tạo gợi ý.  
   *Ask about recommendation timing.*

5. Gợi ý có thể cần **realtime — tức thời**.  
   *Recommendations may need **realtime** processing.*

6. Gợi ý cũng có thể dùng **offline — xử lý theo mẻ**.  
   *Recommendations may also use **offline** batch processing.*

7. Hãy hỏi yêu cầu nhất quán của lịch sử xem.  
   *Ask about consistency requirements for viewing history.*

8. Lịch sử có thể cần khớp tuyệt đối.  
   *The history may require perfect consistency.*

9. Hệ thống cũng có thể chấp nhận eventual consistency.  
   *The system may also accept eventual consistency.*

10. **Nhịp 2 giải thích lựa chọn Cassandra.**  
    *Stage 2 explains the Cassandra choice.*

11. Hệ thống ghi hàng tỷ sự kiện mỗi ngày.  
    *The system writes billions of events daily.*

12. Hệ thống phải luôn bật.  
    *The system must remain always on.*

13. Hệ thống hoạt động qua nhiều vùng.  
    *The system operates across many regions.*

14. Đây là sở trường của Cassandra.  
    *This is Cassandra's strength.*

15. Cassandra dùng cơ chế append LSM.  
    *Cassandra uses LSM appends.*

16. Cassandra có kiến trúc masterless.  
    *Cassandra has a masterless architecture.*

17. Cassandra không có nút thắt ghi trung tâm.  
    *Cassandra has no central write bottleneck.*

18. MongoDB dùng một primary trong mô hình này.  
    *MongoDB uses one primary in this model.*

19. Primary đó có thể gây nghẽn ghi.  
    *That primary may create a write bottleneck.*

20. **Nhịp 3 dùng thiết kế bảng query-first.**  
    *Stage 3 uses query-first table design.*

21. Hãy tạo bảng `events_by_user`.  
    *Create an `events_by_user` table.*

22. Partition key là `user_id`.  
    *The partition key is `user_id`.*

23. Clustering key là timestamp giảm dần.  
    *The clustering key is a descending timestamp.*

24. Bảng này phục vụ truy vấn lịch sử xem.  
    *This table serves viewing-history queries.*

25. Partition có thể phình theo thời gian.  
    *The partition may grow over time.*

26. Hãy chia bucket theo tháng.  
    *Use monthly buckets.*

27. Bucketing giúp giới hạn kích thước partition.  
    *Bucketing limits partition size.*

28. Một câu hỏi khác cần một bảng khác.  
    *A different query needs another table.*

29. Ví dụ là bảng `views_by_content`.  
    *One example is the `views_by_content` table.*

30. **Nhịp 4 thêm vector search của Cassandra 5.0.**  
    *Stage 4 adds Cassandra 5.0 vector search.*

31. Hãy lưu embedding của nội dung.  
    *Store the content embedding.*

32. Kiểu dữ liệu là `VECTOR<FLOAT, N>`.  
    *The data type is `VECTOR<FLOAT, N>`.*

33. Hãy tạo chỉ mục SAI.  
    *Create an SAI index.*

34. Hãy dùng `ORDER BY embedding ANN OF ... LIMIT k`.  
    *Use `ORDER BY embedding ANN OF ... LIMIT k`.*

35. Truy vấn này tìm nội dung tương tự.  
    *This query finds similar content.*

36. Vector nằm ngay trong Cassandra.  
    *The vectors reside directly in Cassandra.*

37. Thiết kế tận dụng khả năng scale sẵn có.  
    *The design uses Cassandra's existing scaling capability.*

38. **Nhịp 5 trình bày nhất quán với vận hành.**  
    *Stage 5 presents consistency and operations.*

39. Lịch sử xem có thể dùng CL = ONE.  
    *Viewing history may use CL = ONE.*

40. Mức này có tốc độ cao.  
    *This level provides high speed.*

41. Eventual consistency có thể chấp nhận được.  
    *Eventual consistency may be acceptable.*

42. Thao tác nhạy cảm nên dùng QUORUM.  
    *Sensitive operations should use QUORUM.*

43. Team phải lên lịch repair.  
    *The team must schedule repair.*

44. Team có thể chọn UCS compaction.  
    *The team may choose UCS compaction.*

45. Team phải giám sát tombstone.  
    *The team must monitor tombstones.*

46. Team cũng phải giám sát hot partition.  
    *The team must also monitor hot partitions.*

47. Câu trả lời cần nêu rõ **trade-off — đánh đổi**.  
    *The answer must state the **trade-off** clearly.*

48. Bạn có thể dùng câu sau.  
    *You can use the following sentence.*

49. *"Tôi chọn AP với eventual consistency cho việc đếm lượt xem."*  
    *"I choose AP with eventual consistency for view counting."*

50. *"Một lượt xem cũ có thể trễ vài giây."*  
    *"An old view may arrive several seconds late."*

51. *"Độ trễ đó không gây hậu quả nghiêm trọng."*  
    *"That delay causes no serious harm."*

52. *"Đổi lại, hệ thống luôn hoạt động toàn cầu."*  
    *"In return, the system remains globally available."*

53. *"Sức ghi cũng không bị nghẽn."*  
    *"Write throughput also avoids a bottleneck."*

**Điểm ăn tiền nằm ở cách liên kết lựa chọn.**  
*The strongest point lies in connecting the decision.*

Bạn phải gắn Cassandra với bản chất workload.  
*You must connect Cassandra to the workload.*

Workload này ghi nhiều.  
*This workload has heavy writes.*

Workload này cần luôn bật.  
*This workload needs continuous availability.*

Workload này hoạt động đa vùng.  
*This workload operates across regions.*

Bạn phải dùng thiết kế query-first.  
*You must use query-first design.*

Bạn phải chủ động nêu chi phí vận hành.  
*You must proactively mention operational cost.*

Bạn cũng phải nêu đánh đổi AP.  
*You must also mention the AP trade-off.*

Người phỏng vấn muốn thấy quyết định có ý thức.  
*The interviewer wants to see conscious decision-making.*

Họ không muốn nghe lý do "Cassandra ngầu".  
*They do not want the reason "Cassandra is cool."*

## ✅ Tự kiểm tầng STAFF
*✅ STAFF self-check*

1. Hãy kể 3 tình huống nên dùng Cassandra.  
   *Name three situations for Cassandra.*

2. Hãy kể 3 tình huống không nên dùng Cassandra.  
   *Name three situations against Cassandra.*

3. Hãy nêu lý do gốc cho từng tình huống.  
   *State the root reason for each situation.*

4. Cassandra chọn A hay C trong CAP?  
   *Does Cassandra choose A or C in CAP?*

5. Lựa chọn đó có ý nghĩa gì với người dùng cuối?  
   *What does that choice mean for end users?*

6. Dữ liệu có thể đã được lưu rất nhiều.  
   *The system may already store massive data.*

7. Tại sao đổi thiết kế bảng lúc đó rất đắt?  
   *Why is changing table design then expensive?*

8. Staff cần làm gì để tránh vấn đề đó?  
   *What should Staff engineers do to avoid that problem?*

9. Hãy nêu một câu trade-off cho Cassandra.  
   *State one Cassandra trade-off sentence.*

10. Câu đó phải phù hợp với hệ ghi nhiều.  
    *That sentence must fit a write-heavy system.*

---

# Phần 5 — 🎯 ĐỌC ĐÁP ÁN & CHỐT ĐỂ ĐI PHỎNG VẤN
*Part 5 — 🎯 REVIEW ANSWERS AND PREPARE FOR INTERVIEWS*

## 5.1. Những điểm đáp án tầm Staff PHẢI khớp (checklist)
*5.1. Required Staff-level answer points*

Sau khóa học, bạn có thể đọc đáp án gốc.  
*After the course, you can read the original answers.*

Các ý sau không còn xa lạ.  
*The following points should no longer feel unfamiliar.*

1. Cassandra có kiến trúc **masterless / distributed**.  
   *Cassandra has a **masterless / distributed** architecture.*

2. Kiến trúc này tạo high availability.  
   *This architecture creates high availability.*

3. Kiến trúc này loại bỏ single point of failure.  
   *This architecture removes a single point of failure.*

4. Kiến trúc này hỗ trợ scale tuyến tính.  
   *This architecture supports linear scaling.*

5. Cassandra ghi cực nhanh nhờ LSM-tree.  
   *Cassandra writes extremely fast through an LSM-tree.*

6. Đường ghi đi qua commit log.  
   *The write path passes through the commit log.*

7. Sau đó dữ liệu đi vào memtable.  
   *The data then enters the memtable.*

8. Cuối cùng dữ liệu trở thành SSTable.  
   *The data finally becomes an SSTable.*

9. Các thao tác ghi chỉ dùng append.  
   *The write operations only use append.*

10. Cassandra thiên AP.  
    *Cassandra favors AP.*

11. Cassandra hỗ trợ tunable consistency.  
    *Cassandra supports tunable consistency.*

12. Bạn có thể điều chỉnh CL với RF.  
    *You can adjust CL with RF.*

13. Điều kiện W + R > RF tạo nhất quán mạnh.  
    *The condition W + R > RF creates strong consistency.*

14. Cassandra dùng **query-first modeling**.  
    *Cassandra uses **query-first modeling**.*

15. Thiết kế bắt đầu từ câu hỏi.  
    *The design starts from queries.*

16. Các bảng có thể lưu trùng dữ liệu.  
    *The tables may duplicate data.*

17. Cách này được gọi là denormalize.  
    *This approach is called denormalization.*

18. Cassandra không hỗ trợ JOIN tùy ý.  
    *Cassandra does not support arbitrary JOIN operations.*

19. Truy vấn phải nêu partition key.  
    *Queries must specify the partition key.*

20. Partition key phải cân bằng tải.  
    *The partition key must balance load.*

21. Partition key phải khớp query.  
    *The partition key must match the query.*

22. Partition key không được phình vô hạn.  
    *The partition key must not grow without bounds.*

23. Partition key sai tạo hot partition.  
    *A bad partition key creates a hot partition.*

24. SSTable luôn bất biến.  
    *An SSTable always remains immutable.*

25. Cassandra cần compaction để dọn dữ liệu.  
    *Cassandra needs compaction for cleanup.*

26. Tombstone là kẻ thù của hệ thống xóa nhiều.  
    *Tombstones are the enemy of deletion-heavy systems.*

27. Cassandra 5.0 hỗ trợ vector search qua SAI.  
    *Cassandra 5.0 supports vector search through SAI.*

28. Kiểu vector là `VECTOR<FLOAT, N>`.  
    *The vector type is `VECTOR<FLOAT, N>`.*

29. Cú pháp truy vấn dùng `ORDER BY ... ANN OF ... LIMIT`.  
    *The query syntax uses `ORDER BY ... ANN OF ... LIMIT`.*

30. Cột vector tối ưu với ít update.  
    *A vector column works best with few updates.*

31. Cột vector tối ưu với ít delete.  
    *A vector column works best with few deletions.*

32. Cách này tránh nhiều tombstone.  
    *This approach avoids many tombstones.*

33. Cách này cũng giảm việc xây lại index.  
    *This approach also reduces index rebuilding.*

34. Cassandra khác MongoDB về CAP.  
    *Cassandra differs from MongoDB in CAP behavior.*

35. Cassandra thiên AP.  
    *Cassandra favors AP.*

36. MongoDB thiên CP.  
    *MongoDB favors CP.*

37. Cassandra hợp với ghi nhiều.  
    *Cassandra suits heavy writes.*

38. Cassandra hợp với hệ thống đa vùng.  
    *Cassandra suits multi-region systems.*

39. Cassandra hợp với query cố định.  
    *Cassandra suits fixed queries.*

40. MongoDB hợp với truy vấn linh hoạt.  
    *MongoDB suits flexible queries.*

41. MongoDB hợp với thao tác đọc phức tạp.  
    *MongoDB suits complex reads.*

42. Cassandra rẻ để scale.  
    *Cassandra is cheap to scale.*

43. Cassandra đắt để vận hành.  
    *Cassandra is expensive to operate.*

44. Repair là một chi phí thật.  
    *Repair is a real cost.*

45. Compaction là một chi phí thật.  
    *Compaction is a real cost.*

46. Thiết kế bảng cũng là một chi phí thật.  
    *Table design is also a real cost.*

## 5.2. Từ khóa bắt buộc thuộc (mỗi từ một dòng)
*5.2. Required keywords*

| Từ khóa / Keyword | Nghĩa gọn / Short meaning |
|---|---|
| **Masterless / distributed** | Không có máy chủ trung tâm. Mọi máy đều nhận ghi. / No central server. Every machine accepts writes. |
| **Node / Cluster / Data center** | Một máy / toàn bộ nhóm máy / nhóm máy trong cùng vùng. / One machine / the whole machine group / machines in one region. |
| **Partitioner** | Băm partition key thành token. Token quyết định máy lưu dòng. / Hashes the partition key into a token. The token selects the row's machine. |
| **Token ring / consistent hashing** | Vòng token. Thêm máy chỉ xáo một phần nhỏ. Bớt máy cũng chỉ xáo một phần nhỏ. / Token ring. Adding or removing a machine changes only a small portion. |
| **Replication factor (RF)** | Số bản sao của mỗi dòng. / Replica count for each row. |
| **Consistency level (CL)** | Số bản phải trả lời. Các mức gồm ONE, QUORUM, ALL. Mức này điều chỉnh được. / Required replica responses. Levels include ONE, QUORUM, ALL. This setting is tunable. |
| **W + R > RF** | Điều kiện bảo đảm đọc ra bản mới nhất. / Condition that guarantees the newest version. |
| **Gossip** | Các máy trao đổi trạng thái với nhau. / Machines exchange status information. |
| **Commit log** | Nhật ký ghi trước. Nó hỗ trợ khôi phục sau mất điện. / Write-ahead log. It supports recovery after power loss. |
| **Memtable** | Bộ đệm ghi trong RAM. Nó được đổ thành SSTable. / Write buffer in RAM. It flushes into an SSTable. |
| **SSTable** | File dữ liệu bất biến trên đĩa. Dữ liệu đã được sắp xếp. / Immutable data file on disk. The data is sorted. |
| **LSM-tree** | Kiến trúc chỉ nối thêm. Kiến trúc này tạo tốc độ ghi cao. / Append-only architecture. It creates high write speed. |
| **Compaction** | Gộp SSTable. Dọn bản cũ. Dọn tombstone. / Merges SSTables. Removes old versions. Removes tombstones. |
| **Tombstone** | Dấu bia mộ cho dữ liệu đã xóa. Tombstone chất đống gây chậm. / Deletion marker. Tombstone accumulation causes slowness. |
| **Partition key / clustering key** | Quyết định máy / quyết định thứ tự trong partition. / Determines the machine / determines order inside the partition. |
| **Query-first modeling** | Thiết kế theo câu hỏi. Lưu trùng dữ liệu. Không JOIN. / Design around queries. Duplicate data. No JOIN. |
| **CAP → AP** | Cassandra ưu tiên khả năng luôn dùng được lúc mạng chia cắt. / Cassandra prioritizes availability during a network partition. |
| **CQL** | Ngôn ngữ giống SQL của Cassandra. / Cassandra's SQL-like language. |
| **SAI / VECTOR / ANN OF** | Chỉ mục / kiểu dữ liệu / cú pháp vector search của Cassandra 5.0. / Index / data type / vector search syntax in Cassandra 5.0. |

## 5.3. Mental model để nhớ cả bài (dùng khi bí)
*5.3. Mental models for the whole course*

- **Cassandra giống nhóm đồng nghiệp bình đẳng.**  
  ***Cassandra resembles a team of equal colleagues.***

- **MongoDB giống văn phòng có trưởng phòng.**  
  ***MongoDB resembles an office with a manager.***

- **Cassandra giống mạng kho hàng toàn cầu.**  
  ***Cassandra resembles a global warehouse network.***

- Mạng lưới này không có kho trung tâm.  
  *This network has no central warehouse.*

- Mọi kho đều nhận hàng.  
  *Every warehouse accepts goods.*

- Một kho có thể bị cháy.  
  *One warehouse may burn down.*

- Các kho khác vẫn tiếp tục hoạt động.  
  *The other warehouses continue operating.*

- **Ghi giống việc viết vội vào sổ nháp.**  
  ***A write resembles a quick notebook entry.***

- Cassandra dùng append.  
  *Cassandra uses append.*

- Compaction xử lý việc dọn dẹp về sau.  
  *Compaction handles cleanup later.*

- **Query-first giống cách xếp hàng theo câu hỏi của khách.**  
  ***Query-first resembles arranging goods around customer searches.***

- Query-first không ưu tiên sự gọn gàng của kho.  
  *Query-first does not prioritize warehouse tidiness.*

- **Consistency là một cái núm.**  
  ***Consistency is a dial.***

- Consistency không phải một công tắc.  
  *Consistency is not a switch.*

- Công thức W + R > RF bật mức khớp mạnh.  
  *The formula W + R > RF enables strong agreement.*

## 5.4. Code cần thuộc lòng
*5.4. Code to memorize*

```sql
-- Keyspace + bảng query-first
-- Keyspace + query-first table
CREATE KEYSPACE app WITH replication =
  {'class':'NetworkTopologyStrategy','dc1':3};   -- giữ 3 bản ở data center "dc1"
                                                  -- keep three replicas in data center "dc1"

CREATE TABLE app.posts_by_user (
  user_id text, created_at timestamp, post_id uuid, content text,
  PRIMARY KEY (user_id, created_at)              -- partition key + clustering key
                                                  -- partition key + clustering key
) WITH CLUSTERING ORDER BY (created_at DESC);     -- mới nhất lên trước
                                                  -- newest item first

-- Vector search (Cassandra 5.0)
-- Vector search (Cassandra 5.0)
CREATE INDEX v_idx ON app.items(embedding) USING 'sai'
  WITH OPTIONS = {'similarity_function':'cosine'};
SELECT name FROM app.items ORDER BY embedding ANN OF [/* vector */] LIMIT 5;
```

## 5.5. Câu phỏng vấn hay gặp + gợi ý trả lời gọn
*5.5. Common interview questions with concise answers*

1. **"Cassandra khác MongoDB thế nào?"**  
   *"How does Cassandra differ from MongoDB?"*

2. Cassandra có kiến trúc masterless.  
   *Cassandra has a masterless architecture.*

3. Cassandra thiên AP.  
   *Cassandra favors AP.*

4. MongoDB có primary.  
   *MongoDB has a primary.*

5. MongoDB thiên CP.  
   *MongoDB favors CP.*

6. Cassandra hợp với ghi nhiều.  
   *Cassandra suits heavy writes.*

7. Cassandra hợp với hệ thống đa vùng.  
   *Cassandra suits multi-region systems.*

8. Cassandra hợp với query cố định.  
   *Cassandra suits fixed queries.*

9. MongoDB hợp với query linh hoạt.  
   *MongoDB suits flexible queries.*

10. MongoDB hợp với thao tác đọc phức tạp.  
    *MongoDB suits complex reads.*

11. Cassandra không hỗ trợ JOIN tùy ý.  
    *Cassandra does not support arbitrary JOIN operations.*

12. Cassandra yêu cầu thiết kế query-first.  
    *Cassandra requires query-first design.*

13. **"Tại sao Cassandra ghi nhanh?"**  
    *"Why does Cassandra write quickly?"*

14. Cassandra dùng LSM-tree.  
    *Cassandra uses an LSM-tree.*

15. Cassandra append vào commit log.  
    *Cassandra appends to the commit log.*

16. Cassandra cũng ghi vào memtable trong RAM.  
    *Cassandra also writes to the memtable in RAM.*

17. Cassandra không tìm dòng cũ.  
    *Cassandra does not search for the old row.*

18. Cassandra không sửa dữ liệu tại chỗ.  
    *Cassandra does not modify data in place.*

19. Sau đó dữ liệu được đổ thành SSTable bất biến.  
    *The data later flushes into an immutable SSTable.*

20. **"Cassandra có nhất quán không?"**  
    *"Is Cassandra consistent?"*

21. Đây là một câu hỏi bẫy.  
    *This is a trick question.*

22. Cassandra có consistency điều chỉnh được.  
    *Cassandra has tunable consistency.*

23. Mặc định Cassandra thiên AP.  
    *Cassandra favors AP by default.*

24. Với RF = 3, đọc QUORUM cần 2 bản.  
    *With RF = 3, a QUORUM read needs two replicas.*

25. Với RF = 3, ghi QUORUM cũng cần 2 bản.  
    *With RF = 3, a QUORUM write also needs two replicas.*

26. Khi đó W + R > RF.  
    *The condition W + R > RF then holds.*

27. Hệ thống đạt nhất quán mạnh.  
    *The system achieves strong consistency.*

28. Đổi lại, tốc độ sẽ thấp hơn.  
    *In return, speed becomes lower.*

29. **"Thiết kế bảng Cassandra thế nào?"**  
    *"How should Cassandra tables be designed?"*

30. Đây là câu hỏi phân biệt staff.  
    *This question distinguishes Staff-level candidates.*

31. Hãy liệt kê câu hỏi trước.  
    *List the queries first.*

32. Hãy tạo một bảng cho mỗi câu hỏi.  
    *Create one table for each query.*

33. Hãy chấp nhận dữ liệu trùng.  
    *Accept duplicate data.*

34. Hãy chọn partition key cân bằng tải.  
    *Choose a load-balancing partition key.*

35. Partition key phải khớp query.  
    *The partition key must match the query.*

36. Partition key không được phình vô hạn.  
    *The partition key must not grow without bounds.*

37. Bạn không nên bê tư duy quan hệ sang Cassandra.  
    *You should not bring relational thinking into Cassandra.*

38. **"Tombstone là gì?"**  
    *"What is a tombstone?"*

39. **"Tại sao tombstone nguy hiểm?"**  
    *"Why is a tombstone dangerous?"*

40. Tombstone là dấu đánh dấu dữ liệu đã xóa.  
    *A tombstone is a deletion marker.*

41. SSTable là bất biến.  
    *An SSTable is immutable.*

42. Cassandra không xóa dữ liệu tại chỗ.  
    *Cassandra does not delete data in place.*

43. Tombstone có thể chất thành đống.  
    *Tombstones may accumulate.*

44. Mỗi lượt đọc phải lướt qua chúng.  
    *Every read must scan them.*

45. Truy vấn có thể chậm.  
    *Queries may become slow.*

46. Truy vấn cũng có thể timeout.  
    *Queries may also time out.*

47. Workload xóa nhiều không hợp Cassandra.  
    *Deletion-heavy workloads do not suit Cassandra.*

48. **"Khi nào không dùng Cassandra?"**  
    *"When should Cassandra be avoided?"*

49. Không dùng Cassandra cho query tùy hứng.  
    *Avoid Cassandra for arbitrary queries.*

50. Không dùng Cassandra cho workload cần JOIN.  
    *Avoid Cassandra for workloads requiring JOIN.*

51. Không dùng Cassandra cho ACID phức tạp.  
    *Avoid Cassandra for complex ACID transactions.*

52. Không dùng Cassandra cho workload xóa nhiều.  
    *Avoid Cassandra for deletion-heavy workloads.*

53. Không dùng Cassandra cho workload ghi đè nhiều.  
    *Avoid Cassandra for overwrite-heavy workloads.*

54. Không dùng Cassandra cho dữ liệu nhỏ.  
    *Avoid Cassandra for small datasets.*

55. Không dùng Cassandra cho team vận hành quá nhỏ.  
    *Avoid Cassandra for very small operations teams.*

56. Postgres có thể phù hợp hơn.  
    *Postgres may be more suitable.*

57. MongoDB cũng có thể phù hợp hơn.  
    *MongoDB may also be more suitable.*

58. **"Cassandra làm vector search thế nào?"**  
    *"How does Cassandra perform vector search?"*

59. Cassandra 5.0 có kiểu `VECTOR<FLOAT, N>`.  
    *Cassandra 5.0 has the `VECTOR<FLOAT, N>` type.*

60. Cassandra 5.0 có chỉ mục SAI.  
    *Cassandra 5.0 has the SAI index.*

61. Cú pháp tạo chỉ mục dùng `USING 'sai'`.  
    *The index syntax uses `USING 'sai'`.*

62. Truy vấn dùng `ORDER BY col ANN OF [vec] LIMIT k`.  
    *The query uses `ORDER BY col ANN OF [vec] LIMIT k`.*

63. Vector nằm sẵn trong hệ phân tán.  
    *The vectors already reside in the distributed system.*

64. Hệ thống đó có khả năng scale tốt.  
    *That system scales well.*

## 5.6. Câu "một dòng" đắt giá (nói ra là ăn điểm)
*5.6. High-value one-line statements*

- *"Cassandra không có ông chủ."*  
  *"Cassandra has no boss."*

- *"Do đó hệ thống không mất người lãnh đạo lúc một máy chết."*  
  *"Therefore, the system loses no leader after one machine failure."*

- *"Cassandra ghi nhanh nhờ việc viết vào sổ nháp."*  
  *"Cassandra writes quickly through notebook-style appends."*

- *"Việc dọn dẹp được để lại cho bước sau."*  
  *"Cleanup remains deferred to a later step."*

- *"Trong Cassandra, bạn thiết kế theo câu hỏi."*  
  *"In Cassandra, you design around queries."*

- *"Bạn không thiết kế theo dữ liệu."*  
  *"You do not design around data."*

- *"Cassandra không hỗ trợ JOIN tùy ý."*  
  *"Cassandra does not support arbitrary JOIN operations."*

- *"Câu hỏi phải có partition key."*  
  *"The query must include the partition key."*

- *"Consistency của Cassandra là một cái núm."*  
  *"Cassandra consistency is a dial."*

- *"Consistency không phải một công tắc."*  
  *"Consistency is not a switch."*

- *"Điều kiện W + R > RF tạo nhất quán mạnh."*  
  *"The condition W + R > RF creates strong consistency."*

- *"Tombstone là cái giá của ghi nhanh."*  
  *"A tombstone is a cost of fast writes."*

- *"Tombstone cũng là cái giá của SSTable bất biến."*  
  *"A tombstone is also a cost of immutable SSTables."*

- *"Xóa nhiều giống việc tự đào hố."*  
  *"Frequent deletion resembles digging your own hole."*

- *"Cassandra rẻ để scale."*  
  *"Cassandra is cheap to scale."*

- *"Cassandra đắt để vận hành."*  
  *"Cassandra is expensive to operate."*

- *"Repair không bao giờ ngủ."*  
  *"Repair never sleeps."*

- *"Compaction cũng không bao giờ ngủ."*  
  *"Compaction never sleeps."*

---

### 📌 Ghi chú cập nhật (giữa 2026)
*📌 Update notes (mid-2026)*

- Facebook tạo Cassandra khoảng 2007–2008.  
  *Facebook created Cassandra around 2007–2008.*

- Cassandra trở thành dự án Apache từ 2009.  
  *Cassandra became an Apache project in 2009.*

- Cassandra kết hợp ý tưởng phân tán của Amazon Dynamo.  
  *Cassandra combines Amazon Dynamo's distribution ideas.*

- Cassandra cũng kết hợp cách tổ chức dữ liệu của Google Bigtable.  
  *Cassandra also combines Google Bigtable's data organization.*

- Cassandra 5.0 thêm vector search.  
  *Cassandra 5.0 adds vector search.*

- Vector search dùng `VECTOR<FLOAT,N>`.  
  *Vector search uses `VECTOR<FLOAT,N>`.*

- Vector search dùng SAI.  
  *Vector search uses SAI.*

- Vector search dùng cú pháp `ANN OF`.  
  *Vector search uses `ANN OF` syntax.*

- Cơ chế bên dưới dựa trên HNSW.  
  *The underlying mechanism uses HNSW.*

- Bản DataStax sử dụng JVector.  
  *The DataStax version uses JVector.*

- Cassandra 5.0 thêm **dynamic data masking — che dữ liệu động**.  
  *Cassandra 5.0 adds **dynamic data masking**.*

- Cassandra 5.0 bổ sung SAI.  
  *Cassandra 5.0 includes SAI.*

- Cassandra 5.0 bổ sung **Unified Compaction Strategy (UCS)**.  
  *Cassandra 5.0 includes the **Unified Compaction Strategy (UCS)**.*

- Cột vector tối ưu với ít update.  
  *A vector column works best with few updates.*

- Cột vector tối ưu với ít delete.  
  *A vector column works best with few deletions.*

- Hàm đo độ giống có thể là `similarity_cosine`.  
  *The similarity function may be `similarity_cosine`.*

- Hàm đo độ giống có thể là `dot_product`.  
  *The similarity function may be `dot_product`.*

- Hàm đo độ giống có thể là `euclidean`.  
  *The similarity function may be `euclidean`.*

- Trước production, bạn luôn phải đối chiếu tài liệu chính thức.  
  *Before production, always check the official documentation.*

- Tài liệu chính thức nằm tại **cassandra.apache.org/doc**.  
  *The official documentation is at **cassandra.apache.org/doc**.*
