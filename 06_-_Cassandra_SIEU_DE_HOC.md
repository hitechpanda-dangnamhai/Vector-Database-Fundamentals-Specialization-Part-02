# Cassandra — GIÁO TRÌNH SIÊU DỄ HỌC
### Đi từ số 0 → tầm Staff, mỗi bước một hớp nhỏ

> **Cách đọc file này:** Đọc **theo thứ tự từ trên xuống**, đừng nhảy cóc. Mỗi tầng được xây để "mở khóa" tầng sau: hiểu tầng 1 thì tầng 2 mới trôi. Mọi **từ tiếng Anh** đều được giải nghĩa **ngay lần đầu** xuất hiện, in đậm và kèm nghĩa trong ngoặc. Nếu gặp một từ chưa hiểu mà tôi quên giải thích, đó là lỗi của giáo trình — cứ coi như bạn được phép dừng lại.
>
> **Một câu để nhớ cả bài:** Cassandra là **cái kho dữ liệu khổng lồ không có ông chủ, chạy trên rất nhiều máy, ghi cực nhanh và gần như không bao giờ sập.** Cả file này chỉ để giải thích tường tận câu đó — vì sao nó làm được, và cái giá phải trả là gì.

---

# Phần 0 — 🗺️ Bản đồ: bạn sắp đi đâu

Trước khi leo núi, nhìn bản đồ đã. Đây là 4 chặng, mỗi chặng dựa trên chặng trước:

- 🟢 **BASIC** — Cassandra là **cái gì**, sinh ra để giải quyết **nỗi đau nào**. Học qua chuyện đời thường, chưa cần một dòng code.
- 🟡 **INTERMEDIATE** — **Bên trong nó chạy ra sao**: dữ liệu được chia cho các máy thế nào, ghi/đọc đi qua những đâu, và cách thiết kế bảng (khác hẳn thói quen cũ).
- 🔴 **ADVANCED** — Những chỗ **khó và hay gây sập** trong thực tế: dọn rác, "bia mộ", làm sao dữ liệu ở nhiều máy vẫn khớp nhau, và tính năng mới **vector search**.
- 🟣 **STAFF** — Tư duy **ra quyết định**: khi nào chọn Cassandra, khi nào tránh, so với đối thủ, và trả lời câu hỏi thiết kế hệ thống trong phỏng vấn.

**Học xong bạn sẽ:** đọc trôi mọi đáp án tầm Staff về Cassandra, và tự tin nói được "vì sao nó thế" chứ không chỉ "nó là gì".

> 🧩 **Lai lịch (để có bối cảnh):** Cassandra do **Facebook** tạo ra (khoảng 2007–2008), sau đó cho mã nguồn mở và thành dự án của **Apache** (một tổ chức phần mềm mã nguồn mở lớn) từ 2009. Nó lai hai ý tưởng nổi tiếng: cách **phân tán dữ liệu** kiểu **Amazon Dynamo**, và cách **tổ chức dữ liệu** kiểu **Google Bigtable**. (Video gốc nói "Meta tạo ra" — "Meta" là tên mới của Facebook sau 2021 nên không sai hẳn, nhưng nói **Facebook** mới chuẩn về mặt lịch sử.)

---

# Phần 1 — 🟢 BASIC: Cassandra là gì và vì sao nó tồn tại

## 1.1. Bắt đầu từ một nỗi đau có thật

Tưởng tượng bạn mở một cửa hàng online **bán cho cả thế giới**. Mỗi giây có hàng nghìn người bấm mua. Bạn có **một** cái máy tính (gọi là **server** — máy chủ, tức cái máy chạy phần mềm phục vụ nhiều người dùng) để lưu mọi đơn hàng.

Hai chuyện tồi tệ sẽ xảy ra:

1. **Cái máy đó chết** (mất điện, hỏng ổ cứng, quá tải) → **toàn bộ cửa hàng ngừng bán**. Mỗi phút ngừng = mất tiền thật.
2. **Cái máy đó đầy / quá sức.** Một máy chỉ chứa được ngần ấy dữ liệu và xử lý được ngần ấy lượt/giây. Người dùng đông lên là nó nghẽn.

Câu hỏi cốt lõi sinh ra Cassandra: *"Làm sao có một kho dữ liệu mà một máy chết cũng không sao, và cứ đông khách thì chỉ việc thêm máy là gánh được?"*

> **Thuật ngữ đầu tiên — database:** **database** (cơ sở dữ liệu) = phần mềm chuyên để **lưu trữ và lấy lại dữ liệu** một cách có tổ chức. Cassandra là một loại database.

## 1.2. Analogy: văn phòng có sếp vs nhóm bạn bình đẳng

Đây là hình ảnh quan trọng nhất cả bài, hãy giữ nó trong đầu suốt.

**Kiểu cũ (có một ông chủ):** Giống một văn phòng mà **mọi giấy tờ đều phải qua tay trưởng phòng ký**. Trưởng phòng đó gọi là **primary** (nghĩa: cái "chính", cái đứng đầu). Ưu điểm: mọi thứ gọn gàng, một mối. Nhược điểm chết người: **trưởng phòng nghỉ là cả phòng đứng hình** — phải họp bầu người thay, mất một lúc không ai ký được gì.

**Kiểu Cassandra (không có ông chủ):** Giống một **nhóm đồng nghiệp bình đẳng, không ai là sếp**. Tiếng Anh gọi kiểu này là **masterless** (không có "master" — không có máy chủ trung tâm) hay **peer-to-peer** (ngang hàng — máy nào cũng như máy nào). Trong nhóm đó:
- **Ai cũng nhận được việc.** Bạn đưa giấy tờ cho *bất kỳ* ai trong nhóm cũng được, họ xử lý luôn.
- **Họ tự rỉ tai nhau** để biết ai đang làm gì, ai đang nghỉ.
- **Mỗi tài liệu được photo ra nhiều bản** đặt ở nhiều bàn khác nhau.

Kết quả: **một người nghỉ, cả nhóm vẫn chạy.** Không cần "bầu sếp mới", không có phút giây đứng hình. Đây chính là điều dân kỹ thuật gọi là **no single point of failure** (không có "điểm chết duy nhất" — nghĩa là không có chỗ nào mà hễ nó hỏng thì cả hệ thống hỏng theo).

> **Ghi vào đầu:** MongoDB (một database phổ biến khác) giống **văn phòng có trưởng phòng**. Cassandra giống **nhóm bạn bình đẳng**. Nhớ cặp so sánh này, ta sẽ dùng lại nhiều lần.

## 1.3. Ba tính chất "bán hàng" của Cassandra

Gói gọn, người ta chọn Cassandra vì ba lời hứa:

1. **High availability** (tính sẵn sàng cao — nghĩa là gần như *luôn* dùng được, hiếm khi sập). Vì không có ông chủ để mất.
2. **Ghi cực nhanh.** (Vì sao nhanh, tầng sau sẽ mổ xẻ — giờ cứ nhận là nó nhanh.)
3. **Scale ngang** (**scale** = mở rộng sức chứa/sức xử lý; **scale ngang / horizontal scaling** = mở rộng bằng cách **thêm nhiều máy** thay vì mua một máy khủng hơn). Với Cassandra, **thêm máy = thêm sức**, một cách mượt mà.

## 1.4. Vài từ vựng nền — chỉ cần nhận mặt

Bạn chưa cần thuộc, chỉ cần **nhận ra** khi gặp lại. Tất cả xoay quanh hình "nhóm đồng nghiệp":

> - **Node** (đọc là "nốt"; nghĩa: **một máy** chạy Cassandra) = một "đồng nghiệp" trong nhóm. Đây là đơn vị nhỏ nhất.
> - **Cluster** (cụm) = **toàn bộ nhóm** các node cùng nhau lưu và xử lý dữ liệu. Cả hệ thống của bạn là một cluster.
> - **Data center** (trung tâm dữ liệu, hay viết tắt **DC**) = một **nhóm node đặt cùng một vùng địa lý** (ví dụ tất cả máy ở Singapore là một DC, tất cả máy ở Mỹ là một DC khác). Có nhiều DC để dữ liệu được nhân bản qua nhiều vùng cho an toàn.
> - **Replication** (nhân bản; gốc từ "replica" = bản sao) = việc **copy dữ liệu ra nhiều node** để nếu một node chết vẫn còn bản khác. (Nhớ "photo tài liệu ra nhiều bàn".)
> - **Gossip** (nghĩa đen: "buôn chuyện") = cách các node **rỉ tai nhau** để biết trạng thái của nhau. Sẽ nói kỹ ở tầng sau.

## 1.5. "The ring" — Cassandra chia dữ liệu cho các máy như thế nào (chạy tay)

Đây là ý tưởng đẹp nhất của Cassandra, và nó **không hề khó** nếu đi từ từ.

Vấn đề cần giải: có 4 máy A, B, C, D. Khi lưu một dòng dữ liệu (ví dụ thông tin khách hàng `user_id = "u123"`), **làm sao biết dòng này để ở máy nào?** Và quan trọng hơn: **lúc cần lấy ra, làm sao biết đi hỏi máy nào** mà không phải hỏi hết cả 4?

Cách Cassandra làm:

**Bước 1 — Xếp các máy thành một vòng tròn.** Hình dung A, B, C, D đứng thành một **vòng** (tiếng Anh: **ring**). Mỗi máy phụ trách một "cung" của vòng.

**Bước 2 — Biến chìa khóa thành một con số.** Cassandra lấy `"u123"` đem **băm** (tiếng Anh: **hash** — một phép toán biến bất kỳ chuỗi nào thành một con số cố định, cùng đầu vào luôn ra cùng con số) thành một con số, gọi là **token** (thẻ/mã số). Bộ phận làm việc băm này tên là **partitioner** (bộ phân vùng — cái quyết định dữ liệu nào về máy nào).

> **Partition là gì?** **partition** (phân vùng) = một **nhóm dữ liệu được gom lại và để cùng một chỗ**. Băm chìa khóa ra token chính là để quyết định dữ liệu rơi vào partition nào, tức nằm ở node nào.

**Bước 3 — Con số đó rơi vào cung của máy nào thì máy đó giữ.** Ví dụ token của `"u123"` rơi vào cung của **C** → C giữ dòng này. Và để an toàn, Cassandra **copy thêm** sang hai máy kế tiếp trên vòng là **D** và **A** (nếu ta cài "giữ 3 bản").

**Bước 4 — Lúc đọc lại thì khỏi cần dò.** Cần `"u123"`? Băm lại → ra đúng token cũ → biết ngay phải hỏi C (hoặc D, A). **Không phải quét cả cluster.** Nhanh gọn.

Vì sao cách này giúp "thêm máy mượt mà"? Tên kỹ thuật là **consistent hashing** (băm nhất quán): khi bạn **thêm hoặc bớt một máy**, chỉ **một phần nhỏ** của vòng bị xáo lại, chứ không phải sắp xếp lại toàn bộ dữ liệu. Nhờ vậy thêm máy không gây "đại địa chấn".

> **Chốt tầng basic:** Dữ liệu được chia cho các máy bằng cách **băm chìa khóa → token → rơi vào máy trên vòng tròn**. Đây là nền để hiểu mọi thứ phía sau.

## 1.6. Nhìn qua một chút code (chưa cần hiểu sâu)

Cassandra được điều khiển bằng một ngôn ngữ tên **CQL** — viết tắt của **Cassandra Query Language** (ngôn ngữ truy vấn của Cassandra). Nó **trông y hệt SQL** (ngôn ngữ chuẩn để nói chuyện với các database kiểu bảng — nếu bạn từng thấy `SELECT ... FROM ...` thì đó là SQL).

```sql
-- 1. Tạo "keyspace" — hiểu tạm là "một cái database con"
CREATE KEYSPACE shop
  WITH replication = { 'class': 'SimpleStrategy', 'replication_factor': 3 };
--     replication_factor: 3  nghĩa là "giữ 3 bản sao mỗi dòng"

-- 2. Tạo bảng — BẮT BUỘC khai "chìa khóa chính"
CREATE TABLE shop.users (
  user_id   text PRIMARY KEY,   -- đây là chìa khóa quyết định dòng nằm ở máy nào
  name      text,
  email     text
);

-- 3. Ghi một dòng vào
INSERT INTO shop.users (user_id, name, email)
VALUES ('u123', 'John Doe', 'john@example.com');

-- 4. Đọc ra — nhanh nhất khi hỏi ĐÚNG theo chìa khóa
SELECT * FROM shop.users WHERE user_id = 'u123';
```

> **keyspace** = "không gian khóa", hiểu nôm na là **một database con** bên trong Cassandra, nơi bạn khai luôn "giữ mấy bản sao".
> **PRIMARY KEY** (khóa chính) = cột dùng làm chìa khóa để băm ra token — tức **quyết định dòng này thuộc máy nào**. Ở tầng sau ta sẽ thấy khóa chính có thể phức tạp hơn một cột.

Nhìn thì giống SQL, nhưng bên dưới là cả một hệ nhiều máy, nên có những **luật chơi khác** (không được hỏi lung tung, không "ghép bảng" tùy tiện) — tầng INTERMEDIATE sẽ nói.

## ✅ Tự kiểm tầng BASIC
1. "Không có ông chủ" (masterless) khác "có một trưởng phòng" (primary) ở điểm nào? Vì sao điều đó làm hệ thống hiếm khi sập?
2. Khi lưu một dòng, Cassandra quyết định "để ở máy nào" bằng cách nào? (Nhắc: băm → token → vòng tròn.)
3. "Thêm máy = thêm sức một cách mượt mà" — nhờ tính chất nào? (Gợi ý: consistent hashing.)

---

# Phần 2 — 🟡 INTERMEDIATE: Bên trong Cassandra chạy ra sao

> Ở BASIC bạn đã có bức tranh "nhóm bạn + vòng tròn". Tầng này lắp thêm chi tiết: cấu trúc các máy, đường đi của một lượt ghi/đọc, và — quan trọng nhất — **cách thiết kế bảng cho đúng** (đây là chỗ người từ SQL hay vấp).

## 2.1. Cấu trúc: máy nằm trong máy, gom lại thành cụm

Nhớ lại từ vựng ở BASIC, giờ xếp chúng thành tầng bậc từ nhỏ đến lớn:

- **Node** = một máy (một đồng nghiệp).
- **Rack** (giá đỡ máy — nghĩa gốc: cái tủ/kệ cắm nhiều máy trong phòng server, thường chung một nguồn điện và một đường mạng) = **một nhóm node đứng chung một chỗ vật lý**.
- **Data center (DC)** = nhiều rack cùng một vùng địa lý.
- **Cluster** = tất cả các DC gộp lại — toàn bộ hệ thống.

Vì sao phải phân biệt rack/DC? Vì Cassandra **cố tình đặt các bản sao ở rack/DC khác nhau.** Nếu cả một rack mất điện, hoặc cả một DC gặp sự cố, thì vẫn còn bản sao ở chỗ khác. Bộ phận giúp Cassandra biết "máy này thuộc rack nào, DC nào" tên là **snitch** (nghĩa lóng: "đứa mách lẻo" — ở đây là bộ báo cho hệ thống biết vị trí của từng máy để xếp bản sao cho khôn).

## 2.2. Gossip — cách các máy biết tin về nhau mà không cần sếp

Nhớ hình "nhóm đồng nghiệp rỉ tai nhau"? Đây là cơ chế thật đằng sau.

**Gossip protocol** (giao thức buôn chuyện — **protocol** nghĩa là "một bộ quy tắc để hai bên nói chuyện với nhau") hoạt động thế này: **mỗi giây, mỗi node chọn vài node khác và trao đổi tin tức**: ai còn sống, ai vừa chết, máy nào đang giữ token nào. Sau vài vòng "buôn chuyện", tin lan ra khắp cluster — **y như tin đồn lan trong công ty**, không cần ai đứng ra thông báo trung tâm.

Điểm hay: **không cần một máy điều phối trung tâm.** Đây chính là cách một hệ "không có ông chủ" vẫn giữ được sự đồng bộ.

## 2.3. Đường đi của một lượt GHI — vì sao Cassandra ghi nhanh khủng khiếp

Đây là trái tim của "ghi cực nhanh". Đi từ từ, ba chặng:

```
Một lượt GHI (WRITE) đi qua:
  (1) Commit log   → ghi nối vào một file nhật ký trên đĩa (để phòng khi mất điện)
  (2) Memtable     → ghi vào RAM (bộ nhớ tạm, cực nhanh)
  (3) [khi RAM đầy] đổ xuống đĩa thành một file SSTable (không sửa được nữa)
```

Giải nghĩa từng cái:

- **Commit log** (nhật ký giao dịch) = một file mà Cassandra **ghi nối thêm** mọi thay đổi vào **trước tiên**. Mục đích duy nhất: nếu máy đột ngột mất điện, khi bật lại có thể **đọc nhật ký để khôi phục** những gì chưa kịp lưu. (Giống bạn ghi vội vào sổ tay trước khi làm việc chính, để lỡ quên còn có cái mà dò lại.)
- **Memtable** (bảng trong bộ nhớ — "mem" là **memory** = RAM, bộ nhớ tạm siêu nhanh nhưng mất khi cúp điện) = nơi dữ liệu vừa ghi được **giữ tạm trong RAM**. Ghi vào RAM thì nhanh hơn ghi vào đĩa rất nhiều lần.
- **SSTable** = viết tắt của **Sorted String Table** (bảng chuỗi đã sắp xếp). Khi memtable đầy, Cassandra **đổ** toàn bộ xuống đĩa thành một file tên là SSTable. Tính chất **cực kỳ quan trọng**: SSTable **immutable** — **immutable** nghĩa là **bất biến, ghi xong không sửa được nữa**.

**Vì sao cách này nhanh?** Vì lúc ghi, Cassandra **chỉ nối thêm** (tiếng Anh: **append** — thêm vào cuối), **không phải đi tìm dòng cũ để sửa tại chỗ.** Tìm-rồi-sửa là việc chậm (phải mò đúng vị trí trên đĩa). Còn nối-vào-cuối thì luôn nhanh và đều.

Kiến trúc "chỉ nối thêm, dọn dẹp để sau" này có tên riêng: **LSM-tree**, viết tắt của **Log-Structured Merge-tree** (cây hợp nhất kiểu-nhật-ký). Bạn chưa cần hiểu chữ "tree", chỉ cần nhớ: **LSM-tree = luôn ghi nối thêm nên ghi nhanh; đổi lại phải dọn dẹp về sau.** Chuyện dọn dẹp để tầng ADVANCED lo.

> 🧩 **Hệ quả của "bất biến":** Nếu SSTable không sửa được, thì **sửa dữ liệu** làm sao? → Cassandra **ghi một bản mới** kèm mốc thời gian mới hơn. **Xóa** làm sao? → ghi một dấu hiệu đặc biệt gọi là **tombstone** ("bia mộ" — đánh dấu "cái này đã xóa"). Lúc đọc, Cassandra gộp mọi bản lại và **lấy bản mới nhất**. Nhớ hai từ update-bằng-bản-mới và tombstone; chúng sẽ gây rắc rối lớn ở tầng sau.

## 2.4. Đường đi của một lượt ĐỌC — vì sao đọc khó hơn ghi

Vì một dòng có thể đã được ghi nhiều lần, các bản của nó **nằm rải rác** trong memtable (RAM) và trong nhiều file SSTable khác nhau trên đĩa. Nên khi đọc, Cassandra phải **gộp** các mảnh này lại rồi lấy bản mới nhất.

Để khỏi phải mở hết mọi file, Cassandra dùng **bloom filter** (bộ lọc Bloom — một mẹo giúp trả lời **rất nhanh** câu "file này **chắc chắn không** chứa chìa khóa cần tìm"). Nhờ đó nó bỏ qua được phần lớn file vô can, chỉ mở vài file thật sự cần.

> **Ghi nhớ cân bằng:** Cassandra **ghi nhanh hơn đọc**. Ghi chỉ là nối thêm; đọc phải đi gom nhiều mảnh. Vì thế Cassandra hợp nhất với việc **ghi nhiều** (write-heavy).

## 2.5. Thiết kế bảng kiểu "QUERY-FIRST" — chỗ vấp lớn nhất 🧩

Đây là phần **quan trọng nhất của cả tầng này**, và là cú sốc lớn nhất với người quen SQL. Hãy đọc chậm.

Trong thế giới SQL cũ, bạn thiết kế bảng **theo dữ liệu**: chia dữ liệu ra gọn gàng, không trùng lặp (gọi là **normalize** — chuẩn hóa), rồi lúc cần thì **ghép các bảng lại** (tiếng Anh: **JOIN** — nối/ghép bảng theo một cột chung).

Cassandra **lật ngược tư duy đó.** Bạn thiết kế bảng **theo câu hỏi bạn sẽ hỏi** — tiếng Anh gọi là **query-first** (câu-hỏi-trước; **query** = câu truy vấn, tức lệnh hỏi dữ liệu). Quy trình:

1. Liệt kê trước: *"Tôi sẽ hỏi hệ thống những câu nào?"*
2. Với **mỗi câu hỏi**, tạo **một bảng riêng** phục vụ đúng câu đó.
3. Chấp nhận **dữ liệu trùng lặp** giữa các bảng — tiếng Anh: **denormalization** (phi-chuẩn-hóa, tức cố tình lưu trùng cho nhanh).

Vì sao phải làm ngược đời vậy? Vì **Cassandra không cho JOIN tùy tiện** và không cho hỏi lung tung. Nó chỉ nhanh khi bạn hỏi **đúng theo chìa khóa**. Nên phải thiết kế sẵn bảng khớp với câu hỏi.

Giờ mổ xẻ "chìa khóa chính" — ở BASIC ta nói nó là một cột, thật ra nó có thể gồm **hai phần**:

- **Partition key** (khóa phân vùng) = phần **quyết định dòng nằm ở máy nào** (chính là cái đem đi băm ở BASIC). **Muốn hỏi nhanh, câu hỏi bắt buộc phải nêu partition key.**
- **Clustering key** (khóa sắp xếp; "cluster" ở đây nghĩa là gom-và-sắp) = phần **quyết định thứ tự các dòng bên trong cùng một partition.**

Ví dụ cho dễ thấy:

```sql
-- Bảng thiết kế cho đúng câu hỏi:
-- "lấy các bài đăng của MỘT user, sắp mới nhất lên trước"
CREATE TABLE shop.posts_by_user (
  user_id    text,          -- partition key: gom mọi bài của 1 user về cùng chỗ
  created_at timestamp,      -- clustering key: sắp theo thời gian
  post_id    uuid,
  content    text,
  PRIMARY KEY (user_id, created_at)
) WITH CLUSTERING ORDER BY (created_at DESC);
-- DESC = descending = giảm dần → mới nhất nằm trên
```

Đọc bảng trên: mọi bài của cùng một `user_id` được gom về **cùng một máy** (nhờ partition key), và trong đống đó chúng được **sắp theo thời gian giảm dần** (nhờ clustering key). Vậy câu hỏi "cho tôi 20 bài mới nhất của user u123" chạy **cực nhanh**.

**Cái giá:** cần một câu hỏi *mới* (ví dụ "cho tôi mọi bài chứa hashtag X")? Bảng trên **không trả lời nhanh được**. Bạn thường phải **tạo một bảng khác** cho câu hỏi đó. Đúng vậy — lưu trùng dữ liệu ra nhiều bảng là **bình thường** trong Cassandra.

## 2.6. "Núm vặn" nhất quán — điều rất đặc trưng của Cassandra

**Vấn đề:** dữ liệu có nhiều bản sao ở nhiều máy. Khi bạn ghi, có cần **cả 3 bản** cập nhật xong mới tính là "ghi thành công" không? Hay chỉ cần **1 bản** là đủ? Câu trả lời ảnh hưởng tới **tốc độ** và **độ tin cậy**.

Cassandra cho bạn **tự vặn** thứ này cho **từng câu lệnh** — nên gọi là **tunable consistency** (**tunable** = chỉnh được; **consistency** = tính nhất quán, tức "mọi bản sao có khớp nhau và cho ra kết quả mới nhất không"). Hai núm bạn vặn:

- **Replication factor (RF)** — hệ số nhân bản = **giữ bao nhiêu bản sao** mỗi dòng. Ví dụ RF = 3 nghĩa là mỗi dòng có 3 bản trên 3 máy.
- **Consistency level (CL)** — mức nhất quán = **bao nhiêu bản phải trả lời** thì một lệnh mới tính là xong. Các mức hay dùng:
  - **ONE** = chỉ cần 1 bản trả lời → nhanh nhất, nhưng có thể vô tình đọc trúng bản cũ.
  - **QUORUM** (số đông; nghĩa gốc: "đủ túc số") = **quá bán** số bản trả lời (RF=3 thì cần 2).
  - **ALL** = tất cả các bản phải trả lời → chắc nhất nhưng chậm và dễ hỏng nếu một máy chết.

**Mẹo vàng để có nhất quán mạnh** (nhớ công thức này, phỏng vấn hay hỏi):

> Nếu **(số bản khi GHI) + (số bản khi ĐỌC) > (tổng số bản RF)** thì bạn được đảm bảo đọc ra bản mới nhất.
> Viết gọn: **W + R > RF** (W = write, R = read).
> Ví dụ RF=3, ghi QUORUM (2) + đọc QUORUM (2) = 4 > 3 ✅ → **strong consistency** (nhất quán mạnh — luôn đọc ra dữ liệu mới nhất).

Vì sao công thức đúng? Trực giác: nếu tập máy bạn ghi và tập máy bạn đọc **buộc phải chồng lấn ít nhất 1 máy**, thì máy chồng lấn đó chắc chắn giữ bản mới nhất → bạn không thể bỏ sót. "W + R > RF" chính là điều kiện để hai tập luôn giao nhau.

> **Nếu chỉ nhớ một câu về consistency:** Cassandra **mặc định ưu tiên "luôn dùng được" hơn "luôn khớp tuyệt đối"**, nhưng cho bạn **vặn núm** để đổi lấy sự khớp tuyệt đối khi cần (trả giá bằng tốc độ). Nó là **cái núm, không phải công tắc bật/tắt.**

## 2.7. ⚠️ Ba lỗi kinh điển của người mới (tránh ngay)

1. **Bê nguyên tư duy SQL sang.** Thiết kế bảng gọn gàng không trùng lặp rồi định JOIN → **Cassandra không cho**. Sửa: **query-first**, mỗi câu hỏi một bảng, chấp nhận trùng.
2. **Hỏi theo cột không phải khóa.** Nếu câu hỏi thiếu partition key, Cassandra sẽ chặn, hoặc bắt bạn thêm `ALLOW FILTERING` (nghĩa là "cho phép quét lọc" — nó **quét toàn bộ cluster** để tìm, **cực chậm**). Sửa: thiết kế partition key khớp với câu hỏi.
3. **Partition phình to không giới hạn** (tiếng Anh: **unbounded** = không có chặn trên). Ví dụ dồn *mọi* sự kiện của cả hệ thống vào **một** partition → một máy gánh hết, lệch tải, đọc chậm. Sửa: **chia nhỏ partition**, ví dụ thêm "theo tháng" (gọi là **bucketing** — chia thùng).

## ✅ Tự kiểm tầng INTERMEDIATE
1. Một lượt ghi đi qua commit log → memtable → SSTable. Vì sao "chỉ nối thêm" (append) làm nó nhanh?
2. Phân biệt **partition key** (quyết định gì?) và **clustering key** (quyết định gì?).
3. RF=3, muốn chắc chắn đọc ra dữ liệu mới nhất thì đặt CL đọc và ghi ở mức nào? Giải thích bằng "W + R > RF".
4. Vì sao trong Cassandra ta cố tình **lưu trùng dữ liệu** ra nhiều bảng?

---

# Phần 3 — 🔴 ADVANCED: Những chỗ khó và hay gây sập

> Tầng INTERMEDIATE cho bạn "ghi = nối thêm, dọn dẹp để sau" và "SSTable bất biến". Tầng này trả lời: **dọn dẹp là gì, tại sao xóa nhiều lại nguy hiểm, làm sao các bản sao vẫn khớp nhau**, và tính năng thời thượng **vector search**.

## 3.1. Dọn rác (compaction) và "bia mộ" (tombstone) — cái giá của ghi nhanh

Nhớ lại: mỗi lần sửa một dòng, Cassandra **không sửa tại chỗ** mà **ghi một bản mới**. Xóa thì ghi một **tombstone**. SSTable thì **bất biến**. Hệ quả tất yếu: **một dòng dữ liệu dần dần có nhiều phiên bản nằm rải khắp nhiều file.** Nếu cứ để vậy, số file phồng lên và đọc ngày càng chậm (phải gom nhiều mảnh).

Giải pháp là **compaction** (nén/hợp nhất): một tiến trình chạy nền, **gộp nhiều SSTable thành ít hơn**, trong lúc gộp thì **vứt các bản cũ đã bị thay** và **dọn các tombstone quá hạn**. Đây chính là phần "dọn dẹp để sau" mà ta hứa từ tầng trước. Nó là **cái giá trả sau** của việc ghi nhanh.

**Tombstone — kẻ thù âm thầm (chỗ hay gây sập production):** mỗi lần xóa tạo một tombstone. Nếu bạn **xóa rất nhiều**, tombstone chất đống. Chừng nào compaction chưa dọn, **mỗi lượt đọc vẫn phải lướt qua đống bia mộ đó** → đọc chậm dần, nặng thì **timeout** (**timeout** = quá thời gian chờ cho phép, lệnh bị hủy vì lâu quá). Kết luận thực chiến: **workload xóa nhiều / ghi đè nhiều là không hợp Cassandra** (**workload** = kiểu tải công việc, tức đặc trưng "hệ thống của bạn chủ yếu làm gì").

> 🧩 Đây cũng là lý do (nối với bài vector search) mà **cột vector chạy tốt nhất khi ÍT sửa/xóa** — vì mỗi lần sửa/xóa vừa đẻ tombstone vừa buộc **xây lại chỉ mục tìm kiếm** rất tốn.

**Vài chiến lược dọn (compaction strategy)** — chỉ cần nhận mặt:
- **STCS** (Size-Tiered) — gộp theo kích thước, hợp với **ghi nhiều**.
- **LCS** (Leveled) — gộp theo tầng, hợp với **đọc nhiều**.
- **UCS** (Unified Compaction Strategy) — bản mới ở **Cassandra 5.0**, gộp ưu điểm của cả hai.

## 3.2. Làm sao các bản sao vẫn khớp nhau (dù không có ông chủ)

Không có ông chủ điều phối, vậy 3 bản sao của một dòng làm sao đồng bộ? Cassandra có mấy cơ chế, hình dung như "mấy cách nhóm bạn tự sửa sai cho nhau":

- **Hinted handoff** (trao lại theo "gợi ý"): lúc bạn ghi mà **một máy đích đang chết**, máy đang điều phối sẽ **giữ giùm một mẩu ghi chú** (**hint** = gợi ý/nhắc). Khi máy kia sống lại, nó **giao lại** mẩu đó để cập nhật. (Như đồng nghiệp nghỉ ốm, bạn ghi giùm lời nhắn, hôm sau đưa lại.)
- **Read repair** (sửa lúc đọc): khi đọc mà phát hiện các bản sao **lệch nhau**, Cassandra **âm thầm cập nhật bản cũ theo bản mới nhất** ngay trong lúc đọc.
- **Anti-entropy repair** (đồng bộ chống-lệch, chạy bằng lệnh `nodetool repair`): một cuộc **đồng bộ đầy đủ** giữa các bản sao. Nó dùng **Merkle tree** (một cấu trúc giúp so sánh hai kho dữ liệu **rất nhanh** để tìm ra đúng chỗ khác nhau, khỏi so từng dòng). Việc này **phải chạy định kỳ** và **tốn tài nguyên** — một gánh nặng vận hành **có thật**. (`nodetool` = công cụ dòng lệnh để quản trị Cassandra.)
- **Last-write-wins** (bản ghi mới nhất thắng): khi hai bản đụng nhau, Cassandra chọn bản có **mốc thời gian mới hơn**. Hệ quả: đồng hồ các máy phải chuẩn; nếu lệch giờ (**clock skew** = lệch đồng hồ) thì có thể "thắng" nhầm bản → bug rất khó tìm.

## 3.3. Nhanh/chậm ở mức nào — bảng định vị hiệu năng

Ký hiệu **O(...)** đọc là "Big-O", là cách dân lập trình mô tả **độ phức tạp** — đại khái công việc phồng lên thế nào khi dữ liệu lớn dần. **O(1)** = nhanh và **không đổi** dù dữ liệu bao nhiêu. **O(N)** = phải lướt qua **toàn bộ N phần tử** → càng nhiều dữ liệu càng chậm.

| Thao tác | Đặc điểm |
|---|---|
| Ghi (write) | ~**O(1)** — chỉ nối thêm (commit log + memtable). Cực nhanh, ổn định. |
| Đọc theo **partition key** | Nhanh (nhờ bloom filter + chỉ mục), nhưng phải gộp vài SSTable. |
| Đọc **không có** partition key | **O(N)** quét cả cluster (`ALLOW FILTERING`) — **tránh xa**. |
| Scale (mở rộng) | **Tuyến tính** — gấp đôi số máy ≈ gấp đôi sức. |

> **linear scaling** (scale tuyến tính) = thêm máy thì sức tăng theo **tỉ lệ thẳng**: gấp đôi máy ≈ gấp đôi khả năng. Đây là lời hứa lớn nhất của Cassandra — tầng STAFF sẽ đào sâu.

## 3.4. Cassandra 5.0: Vector Search (đưa Cassandra vào cuộc chơi AI)

Trước hết, **vector** ở đây là gì? Trong AI, người ta biến một nội dung (câu chữ, ảnh, sản phẩm) thành một **dãy số** gọi là **embedding** (nghĩa: "phép nhúng" — biểu diễn nội dung thành một điểm trong không gian số). Hai nội dung **giống nhau về ý nghĩa** thì hai dãy số của chúng **nằm gần nhau**. Nhờ vậy, muốn tìm "sản phẩm tương tự", ta chỉ cần tìm các dãy số **gần nhất** với dãy số của món đang xét.

Việc tìm "hàng xóm gần nhất" đó gọi là **ANN** — viết tắt **Approximate Nearest Neighbor** (láng giềng gần nhất **gần đúng**; "gần đúng" vì tìm chính xác tuyệt đối thì quá chậm, nên chấp nhận sai số nhỏ để nhanh).

**Cassandra 5.0** thêm khả năng này ngay trong database:

```sql
CREATE TABLE shop.products (
  id uuid PRIMARY KEY,
  name text,
  embedding VECTOR<FLOAT, 512>          -- kiểu VECTOR: một dãy 512 số thực (float)
);

-- Tạo chỉ mục để tìm vector nhanh
CREATE INDEX ann_idx ON shop.products(embedding) USING 'sai'
  WITH OPTIONS = { 'similarity_function': 'cosine' };
--  cosine: cách đo "hai vector giống nhau đến đâu"

-- Tìm 5 sản phẩm giống nhất với một vector cho trước
SELECT name FROM shop.products
ORDER BY embedding ANN OF [/* 512 con số của món đang xét */]
LIMIT 5;
```

Giải nghĩa mấy từ mới:
- **VECTOR<FLOAT, 512>** = kiểu dữ liệu "một dãy 512 số thực". Con số 512 (gọi là **dimension** — số chiều) do mô hình AI bạn dùng quy định, phải cố định.
- **SAI** = **Storage-Attached Index** (chỉ mục gắn liền lưu trữ). **Index** (chỉ mục) là cấu trúc phụ giúp tìm nhanh — như mục lục cuối sách. SAI **gắn chỉ mục theo từng SSTable** và **tự bảo trì** khi Cassandra đổ RAM xuống đĩa hay dọn rác, nên **không phải xây lại toàn cluster**.
- **ANN OF [...]** = cú pháp bảo Cassandra "tìm các vector gần nhất với dãy số này".
- Bên dưới, thuật toán tìm dựa trên **HNSW** (một cách xếp các vector thành mạng nhiều tầng để nhảy tới vùng gần nhanh — chỉ cần biết đây là "cách tổ chức để tìm hàng xóm nhanh"); bản DataStax (một công ty làm Cassandra thương mại) dùng biến thể **JVector** để chỉ mục nằm trên đĩa.

## 3.5. ⚠️ Các tình huống hỏng thường gặp (edge case)

- **Tombstone chất đống** → đọc timeout. Cần giám sát và cẩn thận với workload xóa nhiều.
- **Wide partition** (partition quá to) → một máy lệch tải, đọc chậm, có thể **OOM** (**Out Of Memory** = hết bộ nhớ, tiến trình chết).
- **`ALLOW FILTERING`** xuất hiện → gần như luôn là dấu hiệu **thiết kế sai** (đang bắt Cassandra quét cả cluster).
- **Cột vector bị sửa/xóa nhiều** → chỉ mục ANN xuống cấp. Nên **ghi bản mới** thay vì cập nhật liên tục.
- **Quên chạy repair định kỳ** → các bản sao lệch nhau lâu ngày, đọc ra dữ liệu cũ.

## ✅ Tự kiểm tầng ADVANCED
1. Vì SSTable bất biến, "sửa" và "xóa" thực chất làm gì? Từ đó **compaction** để làm gì?
2. **Tombstone** là gì, vì sao **xóa nhiều** lại nguy hiểm cho Cassandra?
3. Kể 2 cơ chế giúp các bản sao khớp nhau, và nói `nodetool repair` nặng nề ở chỗ nào.
4. Vector search trong Cassandra 5.0 gồm những mảnh nào? (Gợi ý: kiểu VECTOR, chỉ mục SAI, cú pháp ANN OF.)

---

# Phần 4 — 🟣 STAFF: Tư duy ra quyết định & thiết kế hệ thống

> Ba tầng trước cho bạn "nó chạy thế nào". Tầng này là "**khi nào nên/không nên dùng**, so với đối thủ ra sao, và trả lời câu hỏi thiết kế trong phỏng vấn thế nào". Đây là chỗ phân biệt người *biết* Cassandra với người *ra quyết định* được về Cassandra.

## 4.1. Scale tuyến tính — lời hứa lớn nhất, và mặt sau của nó

Vì **không có primary** (không có ông chủ), nên **không có nút thắt cổ chai khi ghi**. Thêm một máy → vòng token tự chia lại → sức ghi tăng gần **tuyến tính**. Đây đúng là thứ mà mô hình "một trưởng phòng ký" (như MongoDB mặc định) **không có**. Với hệ **ghi nhiều, toàn cầu** (IoT, log, đo lường, bảng tin mạng xã hội), đây là lý do người ta chọn Cassandra.

Nhưng **staff phải biết mặt sau**: nút thắt của Cassandra **không** nằm ở ghi, mà ở:
- **Compaction & repair** — I/O nền tốn tài nguyên.
- **Hot partition** (partition "nóng" — một partition bị dồn quá nhiều truy cập/dữ liệu, khiến một máy quá tải trong khi máy khác rảnh).
- **Đọc** — phải gộp nhiều SSTable.

## 4.2. Khi nào NÊN, khi nào KHÔNG NÊN dùng Cassandra

**NÊN dùng khi:**
- **Write-heavy** cực lớn (ghi rất nhiều).
- Cần **always-on** (luôn bật, không được sập) / no single point of failure.
- **Multi-datacenter active-active** — nhiều vùng đều **ghi được** cùng lúc (không phải một vùng ghi, vùng kia chỉ đọc).
- Dữ liệu kiểu **time-series** (chuỗi theo thời gian: log, sự kiện, số đo cảm biến).
- **Câu hỏi biết trước và ổn định** (thiết kế query-first được).

**KHÔNG NÊN dùng khi:**
- Cần **hỏi linh hoạt / ad-hoc** (**ad-hoc** = tùy hứng, không định trước), cần **JOIN**, cần lọc theo nhiều cột tùy ý → chọn **relational database** như **Postgres** (database kiểu bảng-quan-hệ truyền thống) hoặc MongoDB.
- Cần **giao dịch ACID phức tạp nhiều bảng.** **Transaction** (giao dịch) = một nhóm thao tác "được ăn cả, ngã về không" (hoặc thành công hết, hoặc hủy hết). **ACID** là bốn đảm bảo mạnh của giao dịch truyền thống (Atomicity-nguyên tử, Consistency-nhất quán, Isolation-cô lập, Durability-bền). Cassandra **yếu** khoản này (chỉ có "lightweight transaction" — giao dịch nhẹ, nhưng **đắt**).
- **Xóa / ghi đè nhiều** → dính "tombstone hell" (địa ngục bia mộ).
- **Dữ liệu nhỏ, team nhỏ** → chi phí vận hành Cassandra (repair, compaction, tinh chỉnh) là **quá sức**, không đáng.

## 4.3. 🆚 MongoDB vs Cassandra — bảng ôn phỏng vấn

Trước hết một khái niệm hay bị hỏi: **CAP theorem** (định lý CAP). Nó nói: khi hệ phân tán bị **chia cắt mạng** (network partition — vài máy tạm không nói chuyện được với nhau), bạn **buộc phải chọn** giữa hai điều, không thể có cả hai:
- **C (Consistency)** — luôn khớp/mới nhất.
- **A (Availability)** — luôn dùng được.

**Cassandra chọn AP** (ưu tiên **luôn dùng được**, chấp nhận có lúc dữ liệu chưa khớp ngay — gọi là **eventual consistency**, nghĩa "rốt cuộc rồi sẽ khớp"). **MongoDB mặc định thiên CP** (ưu tiên khớp/nhất quán mạnh).

| Tiêu chí | MongoDB | Cassandra |
|---|---|---|
| Kiến trúc | Có 1 primary (mỗi mảnh) | **Masterless** (ngang hàng) |
| CAP | Thiên **CP** (nhất quán mạnh) | **AP** (nhất quán chỉnh được) |
| Cách tổ chức dữ liệu | Document (JSON linh hoạt) | Kiểu bảng rộng, query-first, lưu trùng |
| Sức ghi | Tốt (nghẽn ở primary/mảnh) | **Xuất sắc** (append LSM, không nút thắt) |
| Hỏi linh hoạt | Cao (ad-hoc, tổng hợp, ghép) | **Thấp** (phải theo khóa, không JOIN) |
| Nhiều vùng cùng ghi | Hạn chế | **Thế mạnh** |
| Vector search | có, kiểu `$vectorSearch` | có, kiểu `ANN OF` qua SAI |
| Hợp khi | Thay đổi nhanh, đọc phức tạp | Ghi nhiều, luôn bật, đa vùng, query cố định |

> **Document / JSON:** cách lưu mỗi bản ghi như một "tờ khai" mềm dẻo, thêm bớt trường tùy ý — đó là MongoDB. Ngược lại Cassandra thích cấu trúc định trước theo câu hỏi.

## 4.4. Thiết kế bảng là KỸ NĂNG SỐNG CÒN 🧩

Điều staff phải thấm: với Cassandra, **thất bại thường không do database, mà do thiết kế bảng sai.** Người ta bê tư duy quan hệ vào → partition lệch, phải `ALLOW FILTERING`, đẻ tombstone. Cho nên người dẫn dắt kỹ thuật phải:

1. **Liệt kê các câu hỏi (query pattern) TRƯỚC.**
2. **Một bảng cho mỗi câu hỏi** (chấp nhận lưu trùng).
3. Chọn **partition key** vừa **cân bằng tải**, vừa **khớp câu hỏi**, vừa **không phình vô hạn**.
4. **Review thật kỹ ngay từ đầu** — vì đổi thiết kế **sau khi đã có dữ liệu** là cực đắt.

## 4.5. Chi phí & vận hành — "rẻ để scale, đắt để vận hành"

- **Tốn dung lượng:** giữ RF bản sao nghĩa là tốn storage **gấp RF lần** (RF=3 → tốn gấp 3).
- **Vận hành nặng:** phải chạy `nodetool repair` định kỳ, tinh chỉnh compaction, canh tombstone, cân bằng token. Đây là **chi phí ẩn lớn**.
- **Cần giám sát:** độ trễ đọc ở mức **p99** (**p99 latency** = độ trễ mà 99% yêu cầu nhanh hơn con số này — tức nhìn vào nhóm chậm nhất), số tombstone mỗi truy vấn, số compaction đang chờ, tình trạng repair, độ lệch giữa các bản sao, hot partition, dung lượng đĩa mỗi máy.

**Nói cho người không rành kỹ thuật:** *"Cassandra như một mạng lưới kho hàng trải khắp thế giới, không có kho trung tâm — kho nào cũng nhận hàng, một kho cháy thì các kho khác vẫn chạy. Đổi lại, ta phải xếp hàng hóa theo đúng cách khách sẽ tìm, chứ không thể lục lọi kiểu gì cũng ra."*

## 4.6. 📐 Câu hỏi thiết kế hệ thống mẫu + khung trả lời tầm staff

> **Đề:** *"Thiết kế hệ thống theo dõi lượt xem và gợi ý nội dung cho một nền tảng streaming toàn cầu: ghi hàng tỷ sự kiện xem mỗi ngày, luôn sẵn sàng, và gợi ý nội dung tương tự."*

Cách trả lời gây ấn tượng, đi theo 5 nhịp:

1. **Hỏi lại cho rõ (clarify):** Tỉ lệ ghi/đọc? Có cần nhiều vùng cùng ghi (active-active) không? Gợi ý cần **realtime** (tức thời) hay **offline** (tính sẵn theo mẻ)? Lịch sử xem có cần khớp tuyệt đối, hay chấp nhận eventual?
2. **Vì sao chọn Cassandra:** ghi hàng tỷ sự kiện/ngày + luôn bật + đa vùng → **đúng sở trường** (append LSM, masterless, không nút thắt). MongoDB một primary sẽ **nghẽn ghi**.
3. **Thiết kế bảng query-first:** bảng `events_by_user` với **partition key = user_id**, **clustering key = timestamp giảm dần** để lấy lịch sử xem. Và **chia thùng theo tháng** (bucket) để tránh partition phình. Cần câu hỏi khác thì **thêm bảng** (ví dụ `views_by_content`).
4. **Vector search (5.0):** lưu **embedding** của nội dung dạng `VECTOR<FLOAT, N>` + chỉ mục **SAI**; dùng `ORDER BY embedding ANN OF ... LIMIT k` để gợi ý nội dung tương tự — **ngay trong Cassandra**, tận dụng khả năng scale sẵn có.
5. **Nhất quán & vận hành:** đọc lịch sử để **CL = ONE** (nhanh, eventual chấp nhận được); thao tác nhạy cảm để **QUORUM**. Lên lịch **repair**, chọn **UCS** compaction, giám sát tombstone/hot partition. Nêu rõ **trade-off** (đánh đổi): *"Tôi chọn AP + eventual consistency cho việc đếm lượt xem, vì lỡ trễ vài giây một lượt xem cũ thì không sao, đổi lại hệ thống luôn bật toàn cầu và ghi không nghẽn."*

**Điểm ăn tiền:** gắn lựa chọn Cassandra với **bản chất tải công việc** (ghi nhiều, luôn bật, đa vùng), thiết kế **query-first**, và **chủ động nêu chi phí vận hành + đánh đổi AP**. Người phỏng vấn muốn thấy bạn ra quyết định có ý thức, không phải "vì Cassandra ngầu".

## ✅ Tự kiểm tầng STAFF
1. Kể 3 tình huống **nên** dùng Cassandra và 3 tình huống **không nên**. Với mỗi cái, lý do gốc là gì?
2. Cassandra chọn **A hay C** trong CAP? Điều đó nghĩa là gì với người dùng cuối?
3. Vì sao "đổi thiết kế bảng sau khi đã có dữ liệu" lại đắt, và staff làm gì để tránh?
4. Nêu một câu **trade-off** bạn sẽ nói trong phỏng vấn khi chọn Cassandra cho hệ ghi-nhiều.

---

# Phần 5 — 🎯 ĐỌC ĐÁP ÁN & CHỐT ĐỂ ĐI PHỎNG VẤN

## 5.1. Những điểm đáp án tầm Staff PHẢI khớp (checklist)

Học xong, khi đọc đáp án gốc, các ý sau phải "khớp" chứ không còn lạ:

1. Cassandra **masterless / distributed** → **high availability**, **no single point of failure**, **scale tuyến tính**.
2. **Ghi cực nhanh** nhờ **LSM-tree** (commit log → memtable → SSTable, chỉ append).
3. **AP + tunable consistency**: vặn CL/RF; **W + R > RF** cho nhất quán mạnh.
4. **Query-first modeling**: thiết kế theo câu hỏi, lưu trùng (denormalize), **không JOIN**, phải hỏi theo **partition key**.
5. **Partition key** phải cân bằng + đúng query + không phình vô hạn; sai = **hot partition**.
6. SSTable **bất biến** → cần **compaction** dọn dẹp; **tombstone** (xóa nhiều) là kẻ thù.
7. **Cassandra 5.0**: vector search qua **SAI**, kiểu `VECTOR<FLOAT, N>`, cú pháp `ORDER BY ... ANN OF ... LIMIT`.
8. Cột vector tối ưu khi **ít sửa/xóa** (tránh tombstone + xây lại chỉ mục).
9. **Cassandra vs MongoDB**: AP vs CP; ghi-nhiều/đa-vùng/query-cố-định vs linh hoạt/đọc-phức-tạp.
10. "**Rẻ để scale, đắt để vận hành**" — repair/compaction/thiết kế bảng là chi phí thật.

## 5.2. Từ khóa bắt buộc thuộc (mỗi từ một dòng)

| Từ khóa | Nghĩa gọn |
|---|---|
| **Masterless / distributed** | Không có máy chủ; máy nào cũng nhận ghi. |
| **Node / Cluster / Data center** | Một máy / cả nhóm máy / nhóm máy cùng vùng. |
| **Partitioner** | Băm partition key → token → quyết định dòng ở máy nào. |
| **Token ring / consistent hashing** | Vòng token; thêm/bớt máy chỉ xáo một phần nhỏ. |
| **Replication factor (RF)** | Số bản sao mỗi dòng. |
| **Consistency level (CL)** | Số bản phải trả lời (ONE/QUORUM/ALL); chỉnh được. |
| **W + R > RF** | Điều kiện để đọc chắc chắn ra bản mới nhất. |
| **Gossip** | Các máy "buôn chuyện" để biết trạng thái nhau. |
| **Commit log** | Nhật ký ghi trước, để khôi phục khi mất điện. |
| **Memtable** | Bộ đệm ghi trong RAM, đổ xuống thành SSTable. |
| **SSTable** | File dữ liệu **bất biến** trên đĩa, đã sắp xếp. |
| **LSM-tree** | Kiến trúc chỉ-nối-thêm → ghi cực nhanh. |
| **Compaction** | Gộp SSTable, dọn bản cũ và tombstone. |
| **Tombstone** | "Bia mộ" đánh dấu đã xóa; chất đống → chậm. |
| **Partition key / clustering key** | Quyết định máy / quyết định thứ tự trong partition. |
| **Query-first modeling** | Thiết kế theo câu hỏi, lưu trùng, không JOIN. |
| **CAP → AP** | Khi mạng chia cắt, Cassandra chọn "luôn dùng được". |
| **CQL** | Ngôn ngữ giống SQL của Cassandra. |
| **SAI / VECTOR / ANN OF** | Chỉ mục / kiểu / cú pháp vector search của 5.0. |

## 5.3. Mental model để nhớ cả bài (dùng khi bí)

- **Nhóm đồng nghiệp bình đẳng (Cassandra)** vs **văn phòng có trưởng phòng (MongoDB).**
- **Mạng kho hàng toàn cầu không có kho trung tâm:** kho nào cũng nhận hàng, một kho cháy vẫn chạy.
- **Ghi = viết vội vào sổ nháp (append); dọn dẹp (compaction) để sau.**
- **Query-first = xếp hàng theo cách khách sẽ tìm, không phải theo cách kho gọn nhất.**
- **Consistency là cái núm, không phải công tắc: W + R > RF là bật được "khớp tuyệt đối".**

## 5.4. Code cần thuộc lòng

```sql
-- Keyspace + bảng query-first
CREATE KEYSPACE app WITH replication =
  {'class':'NetworkTopologyStrategy','dc1':3};   -- giữ 3 bản ở data center "dc1"

CREATE TABLE app.posts_by_user (
  user_id text, created_at timestamp, post_id uuid, content text,
  PRIMARY KEY (user_id, created_at)              -- partition key + clustering key
) WITH CLUSTERING ORDER BY (created_at DESC);     -- mới nhất lên trước

-- Vector search (Cassandra 5.0)
CREATE INDEX v_idx ON app.items(embedding) USING 'sai'
  WITH OPTIONS = {'similarity_function':'cosine'};
SELECT name FROM app.items ORDER BY embedding ANN OF [/* vector */] LIMIT 5;
```

## 5.5. Câu phỏng vấn hay gặp + gợi ý trả lời gọn

1. **"Cassandra khác MongoDB thế nào?"**
   → Masterless/AP vs có-primary/CP; ghi-nhiều/đa-vùng/query-cố-định vs linh hoạt/đọc-phức-tạp. Cassandra **không JOIN**, phải **query-first**.

2. **"Vì sao Cassandra ghi nhanh?"**
   → **LSM-tree**: ghi chỉ **append** vào commit log + memtable (RAM), không tìm-sửa tại chỗ; sau đó đổ thành SSTable bất biến.

3. **"Cassandra có nhất quán không?"** *(câu bẫy)*
   → **Chỉnh được (tunable).** Mặc định thiên AP, nhưng đặt **QUORUM** đọc+ghi với RF=3 (tức **W + R > RF**) là có **nhất quán mạnh**, đổi lại chậm hơn.

4. **"Thiết kế bảng Cassandra thế nào?"** *(câu phân biệt staff)*
   → **Query-first**: liệt kê câu hỏi trước → một bảng mỗi câu hỏi → lưu trùng → chọn partition key cân bằng, đúng query, không phình. **Đừng bê tư duy quan hệ.**

5. **"Tombstone là gì, sao nguy hiểm?"**
   → "Bia mộ" khi xóa (vì SSTable bất biến, không xóa tại chỗ được). Chất đống → mỗi lần đọc phải lướt qua → chậm/timeout. **Workload xóa nhiều không hợp Cassandra.**

6. **"Khi nào KHÔNG dùng Cassandra?"**
   → Query tùy hứng/JOIN/ACID phức tạp/xóa-ghi-đè nhiều/dữ liệu nhỏ team nhỏ → chọn Postgres hoặc MongoDB.

7. **"Cassandra làm vector search thế nào?"**
   → 5.0: kiểu `VECTOR<FLOAT, N>` + chỉ mục **SAI** (`USING 'sai'`) + `ORDER BY col ANN OF [vec] LIMIT k`. Ưu điểm: vector nằm sẵn trong hệ phân tán đã scale tốt.

## 5.6. Câu "một dòng" đắt giá (nói ra là ăn điểm)

- *"Cassandra không có ông chủ — nên không có ai để mất khi một máy chết."*
- *"Ghi nhanh vì Cassandra chỉ viết vào sổ nháp; dọn dẹp là chuyện để sau."*
- *"Trong Cassandra bạn thiết kế theo câu hỏi, không theo dữ liệu — không JOIN, câu hỏi phải có partition key."*
- *"Consistency của Cassandra là cái núm, không phải công tắc: W + R > RF là có nhất quán mạnh."*
- *"Tombstone là cái giá của ghi-nhanh-và-bất-biến — xóa nhiều là tự đào hố."*
- *"Cassandra rẻ để scale, đắt để vận hành: repair và compaction không bao giờ ngủ."*

---

### 📌 Ghi chú cập nhật (giữa 2026)
- Cassandra do **Facebook** tạo (~2007–2008), thành dự án Apache từ 2009; lai **Amazon Dynamo** (phân tán) + **Google Bigtable** (cách tổ chức dữ liệu).
- **Cassandra 5.0**: thêm vector search (`VECTOR<FLOAT,N>` + SAI + `ANN OF`, dựa trên HNSW; bản DataStax dùng JVector), dynamic data masking (che dữ liệu nhạy cảm), chỉ mục SAI, và **Unified Compaction Strategy (UCS)**.
- Cột vector tối ưu khi **ít sửa/xóa**. Hàm đo độ giống: `similarity_cosine / dot_product / euclidean`.
- Trước khi lên production, luôn đối chiếu tài liệu chính thức tại **cassandra.apache.org/doc**.
