# Introduction to Cassandra — Nền tảng Distributed NoSQL
### Giáo trình từ Basic → Staff Engineer level

> **Nguồn:** Bài giảng *"Introduction to Cassandra"* — định nghĩa Cassandra, các thành phần kiến trúc (node, cluster, data center, partitioner, replication, gossip, commit log, memtable, SSTable, CQL), ưu điểm, ứng dụng, và tính năng Cassandra **5.0** (vector search, dynamic data masking, SAI). Chỗ đào sâu ngoài bài gốc đánh dấu 🧩 **[Ngoài bài gốc]**.
> Đây là bài mở màn nửa **Cassandra** của khoá học (song song với "Introduction to MongoDB"). Thông tin đối chiếu Cassandra 5.0 (giữa 2026).
>
> ⚠️ **Đính chính nhẹ bài gốc:** Video nói *"Meta first created Cassandra"*. Chính xác lịch sử: Cassandra được tạo tại **Facebook** (~2007–2008, bởi Avinash Lakshman & Prashant Malik — Lakshman cũng đồng tác giả Amazon Dynamo), open-source 2008, thành Apache project 2009. "Meta" là tên Facebook sau 2021 nên loosely đúng, nhưng nói **Facebook** mới chuẩn về mặt lịch sử. 🧩 Cassandra lai hai ý tưởng lớn: **phân tán/replication kiểu Amazon Dynamo** + **data model column-family kiểu Google Bigtable**.

---

# Phần 0 — 🗺️ Bản đồ bài học (Overview)

Bài này dạy **Cassandra là gì và tại sao nó tồn tại**: một **distributed NoSQL database** thiết kế để lưu **khối lượng dữ liệu khổng lồ trải trên nhiều máy**, với **khả năng ghi cực nhanh, luôn sẵn sàng (high availability), không có single point of failure**, và **scale ngang tuyến tính** (thêm máy = thêm sức chứa). Nó giải quyết bài toán mà một database đơn máy (kể cả MongoDB primary đơn) không kham nổi: hệ thống toàn cầu, write-heavy, không được phép sập. Bài cũng giới thiệu Cassandra **5.0** — bản thêm **vector search** (qua SAI), đưa Cassandra vào cuộc chơi AI.

**Sau khi học xong, bạn sẽ làm được:**
- Giải thích kiến trúc **masterless/peer-to-peer** của Cassandra và từng thành phần (ring, partitioner, gossip, write path).
- Hiểu **tunable consistency** (CL, RF) và định vị Cassandra trong **CAP** (AP).
- Viết CQL cơ bản, và hiểu **query-first data modeling** (khác hẳn tư duy quan hệ).
- Biết **khi nào chọn Cassandra vs MongoDB vs khác**, và làm vector search trên Cassandra 5.0.
- Trả lời câu hỏi system design write-heavy ở tầm staff.

**Mạch kiến thức basic → staff:**
- 🟢 **Basic:** distributed NoSQL là gì → analogy → the ring → CQL hello world.
- 🟡 **Intermediate:** từng thành phần kiến trúc + write/read path + partition/clustering key + tunable consistency + query-first modeling.
- 🔴 **Advanced:** LSM-tree internals, compaction, tombstone, consistency (R+W>RF), hinted handoff/read repair, SAI + vector 5.0, Big-O, edge case.
- 🟣 **Staff:** scale tuyến tính, Cassandra vs MongoDB, CAP, data modeling là kỹ năng sống còn, ops (repair/compaction), system design, bảng so sánh vector.
- 🎯 **Interview cheatsheet.**

---

# Phần 1 — 🟢 BASIC (Nền tảng)

## 1.1. Vấn đề thực tế

Bạn vận hành một sàn e-commerce toàn cầu: hàng triệu giao dịch/ngày, user khắp thế giới, và **tuyệt đối không được downtime** (mỗi phút sập = mất tiền). Một database kiểu "một máy chủ chính" gặp hai vấn đề: (1) máy chính chết → cả hệ thống dừng ghi; (2) một máy có giới hạn — không nhét nổi petabyte và triệu write/giây.

Vấn đề cốt lõi: cần một database **không có "ông chủ" duy nhất**, dữ liệu **nhân bản khắp nhiều máy/nhiều vùng**, **máy nào cũng nhận được ghi**, và **thêm máy là tăng sức** — mượt mà, không downtime. Đó là Cassandra.

## 1.2. Analogy đời thường

MongoDB (replica set) giống một **văn phòng có một trưởng phòng**: mọi giấy tờ phải qua trưởng phòng ký (primary nhận write); trưởng phòng nghỉ thì cả phòng bầu người mới, tạm dừng vài giây.

Cassandra giống một **nhóm đồng nghiệp bình đẳng, không ai làm sếp** (masterless): **bất kỳ ai cũng nhận được việc**, họ tự **rỉ tai nhau** (gossip) để biết ai đang làm gì, và mỗi tài liệu được **photo ra nhiều bản** đặt ở nhiều bàn (replication). Một người nghỉ? Người khác vẫn nhận việc, không ai phải "bầu sếp". Đó là lý do **không có single point of failure**.

## 1.3. Định nghĩa & thuật ngữ cốt lõi

**Cassandra** = distributed NoSQL database, masterless (peer-to-peer), phân tán dữ liệu trên nhiều node, tối ưu cho **write throughput cao** và **high availability**.

> **Thuật ngữ (định nghĩa ngay):**
> - **Node:** một máy/instance chạy Cassandra — đơn vị cơ bản.
> - **Cluster:** nhóm node cùng lưu và xử lý dữ liệu (toàn bộ hệ thống).
> - **Data center:** nhóm node trong cluster đặt cùng một vùng địa lý; cho phép replicate qua nhiều vùng.
> - **Partitioner:** bộ phận quyết định **dữ liệu nào nằm ở node nào** (băm partition key).
> - **Replication:** sao dữ liệu ra nhiều node để luôn sẵn sàng.
> - **Gossip protocol:** giao thức "rỉ tai" phi tập trung để các node biết trạng thái của nhau.
> - **Commit log:** nhật ký ghi mọi write **trước** khi vào file dữ liệu (để phục hồi khi crash).
> - **Memtable:** cấu trúc trong RAM nhận write nhanh, định kỳ flush xuống đĩa.
> - **SSTable (Sorted String Table):** file dữ liệu **bất biến** trên đĩa, sắp theo key.
> - **CQL (Cassandra Query Language):** ngôn ngữ giống SQL để làm việc với Cassandra.

## 1.4. "The ring" — chạy tay cách Cassandra phân tán

Cassandra sắp các node thành một **vòng tròn (token ring)**. Mỗi node phụ trách một khoảng "token". Khi ghi một row, partitioner **băm partition key** ra một token → token đó rơi vào khoảng của node nào thì node đó giữ (và replicate sang vài node kế tiếp).

Ví dụ 4 node A, B, C, D chia vòng. Ghi row có `user_id="u123"`:
1. Partitioner băm `"u123"` → token = ví dụ nằm trong khoảng của node **C**.
2. Cassandra ghi vào **C**, đồng thời copy sang **D** và **A** (nếu replication factor = 3).
3. Đọc `"u123"` sau này → tính lại token → biết ngay hỏi C/D/A, không phải quét cả cluster.

Đây là **consistent hashing**: thêm/bớt node chỉ xáo trộn một phần nhỏ vòng, không phải sắp lại toàn bộ → scale mượt.

## 1.5. Code "hello world" (CQL)

```sql
-- 1. Tạo keyspace (~ database), khai replication
CREATE KEYSPACE shop
  WITH replication = { 'class': 'SimpleStrategy', 'replication_factor': 3 };

-- 2. Tạo table — PHẢI khai primary key (partition key)
CREATE TABLE shop.users (
  user_id   text PRIMARY KEY,   -- partition key: quyết định row nằm ở node nào
  name      text,
  email     text
);

-- 3. Ghi (INSERT thực chất là "upsert")
INSERT INTO shop.users (user_id, name, email)
VALUES ('u123', 'John Doe', 'john@example.com');

-- 4. Đọc — nhanh nhất khi truy vấn THEO partition key
SELECT * FROM shop.users WHERE user_id = 'u123';
```

CQL trông như SQL, nhưng bên dưới là một hệ phân tán — và có những khác biệt lớn (không JOIN tuỳ tiện, phải query theo key) sẽ nói ở Phần 2.

## 1.6. ✅ Self-check Basic
1. "Masterless" của Cassandra khác "một primary" của MongoDB ở điểm nào? Vì sao điều đó cho high availability?
2. Partitioner quyết định điều gì? Consistent hashing giúp scale ra sao?
3. Kể tên 4 thành phần của write path: commit log, memtable, SSTable đóng vai trò gì?

---

# Phần 2 — 🟡 INTERMEDIATE (Vận dụng)

## 2.1. Kiến trúc phân tán — ghép các mảnh

- **Node → Rack → Data center → Cluster:** node là máy; rack là nhóm máy cùng nguồn/switch; data center là nhóm node cùng vùng; cluster là tất cả. Cassandra replicate **thông minh theo rack/DC** để một rack/DC sập vẫn còn bản sao chỗ khác.
- **Partitioner:** mặc định **Murmur3Partitioner** (băm nhanh, phân tán đều). Băm partition key → token → node.
- **Gossip:** mỗi giây, mỗi node "buôn chuyện" với vài node khác về trạng thái (ai sống, ai chết, token nào ở đâu). Sau vài vòng, thông tin lan khắp cluster — **không cần server điều phối trung tâm**.
- **Snitch** 🧩 (bài gốc không nhắc): bộ phận cho Cassandra biết node nào ở rack/DC nào → định tuyến replica hợp lý.

## 2.2. Write path — vì sao Cassandra ghi cực nhanh

```
WRITE → (1) Commit log (append vào đĩa, để phục hồi)
      → (2) Memtable (ghi vào RAM — nhanh)
      → [khi memtable đầy] flush → (3) SSTable (file bất biến trên đĩa)
```
Mấu chốt: write chỉ là **append** (nối thêm), **không cần đọc/sửa tại chỗ**, không tìm kiếm vị trí. Đây là **LSM-tree** (Log-Structured Merge-tree) — lý do Cassandra thắng tuyệt đối ở **write-heavy** workload.

> 🧩 SSTable **bất biến (immutable)**: đã ghi là không sửa. Update = ghi một bản mới với timestamp mới; delete = ghi một **tombstone** (bia mộ) đánh dấu đã xoá. Đọc sẽ hợp nhất các bản, lấy bản mới nhất. Điều này đẻ ra hai vấn đề lớn (compaction & tombstone) ở Phần 3.

## 2.3. Read path (tóm tắt)
Đọc phải hợp nhất dữ liệu từ **memtable + nhiều SSTable** (vì một row có thể nằm rải rác qua nhiều lần ghi). Cassandra dùng **bloom filter** (lọc nhanh "SSTable này chắc chắn không có key") + index để giảm số file phải mở. → Đọc **phức tạp hơn ghi**; Cassandra tối ưu cho ghi hơn đọc.

## 2.4. Data modeling: QUERY-FIRST (khác hẳn quan hệ) 🧩 [quan trọng nhất]

Trong SQL bạn thiết kế theo **dữ liệu** (chuẩn hoá, rồi JOIN khi cần). Trong Cassandra bạn thiết kế theo **query**: *"tôi sẽ hỏi gì?"* → tạo table phục vụ đúng câu hỏi đó, **chấp nhận trùng lặp dữ liệu (denormalization)**.

- **Partition key:** quyết định row nằm ở node nào. Query **phải** có partition key để nhanh.
- **Clustering key:** sắp xếp các row *trong cùng* một partition.

```sql
-- Table thiết kế cho câu hỏi "lấy các bài post của 1 user, mới nhất trước"
CREATE TABLE shop.posts_by_user (
  user_id    text,          -- partition key
  created_at timestamp,      -- clustering key (sắp giảm dần)
  post_id    uuid,
  content    text,
  PRIMARY KEY (user_id, created_at)
) WITH CLUSTERING ORDER BY (created_at DESC);
```

**Không JOIN**, **không query tuỳ tiện theo cột không phải key** (sẽ chậm/bị chặn). Cần một câu hỏi mới? → Thường tạo **table mới** cho câu hỏi đó. Đây là cú sốc lớn nhất với người từ SQL.

## 2.5. Tunable consistency — "núm vặn" đặc trưng của Cassandra

Cassandra cho bạn **chỉnh mức nhất quán mỗi query** qua **Consistency Level (CL)** kết hợp **Replication Factor (RF)**:
- **RF** = số bản sao (vd 3).
- **CL** = bao nhiêu replica phải trả lời thì query tính thành công: `ONE`, `QUORUM` (đa số), `ALL`...

Ví dụ RF=3:
- Ghi `CL=ONE`, đọc `CL=ONE` → nhanh nhất, nhưng có thể đọc bản cũ (eventual consistency).
- Ghi `CL=QUORUM` (2/3), đọc `CL=QUORUM` (2/3) → **strong consistency** vì `W + R > RF` (2+2 > 3) đảm bảo giao nhau ít nhất 1 replica mới nhất.

Đây là điểm bài giảng gọi "adjustable consistency levels" — developer tự cân **tính nhất quán vs tốc độ**.

## 2.6. ⚠️ Ba lỗi thường gặp
1. **Tư duy quan hệ:** thiết kế table chuẩn hoá rồi định JOIN → Cassandra không cho. → Query-first, denormalize, một table cho một query pattern.
2. **Query theo cột không phải key** (thiếu `WHERE partition_key`) → Cassandra chặn hoặc buộc `ALLOW FILTERING` (quét toàn cluster, cực chậm). → Thiết kế partition key theo query.
3. **Partition quá lớn (unbounded):** dồn quá nhiều row vào một partition (vd mọi event của cả hệ vào 1 partition) → node lệch tải, đọc chậm. → Chia partition (thêm bucket theo ngày/tháng).

## 2.7. ✅ Self-check Intermediate
1. Write path đi qua đâu, và vì sao append-only làm Cassandra ghi nhanh?
2. Partition key vs clustering key khác nhau thế nào?
3. RF=3, muốn strong consistency thì đặt CL đọc/ghi ra sao (giải thích `W+R>RF`)?

---

# Phần 3 — 🔴 ADVANCED (Chuyên sâu)

## 3.1. LSM-tree, compaction & tombstone 🧩

Vì SSTable bất biến, một row có thể có nhiều phiên bản rải qua nhiều SSTable. **Compaction** là quá trình nền hợp nhất các SSTable, bỏ bản cũ, dọn tombstone → giảm số file, tăng tốc đọc. Đây là chi phí "trả sau" của việc ghi nhanh.

**Tombstone hell** (nói thẳng là chỗ **khó** và hay sập production): xoá nhiều = tạo nhiều tombstone; tombstone chưa được compaction dọn vẫn phải đọc qua → query chậm dần, thậm chí timeout. Workload **xoá/ghi-đè nhiều** là kẻ thù của Cassandra.

> 🧩 Đây cũng là lý do (đã học ở bài Cassandra vector) cột **vector hoạt động tối ưu khi KHÔNG overwrite/delete nhiều** — vì tombstone + rebuild index ANN rất tốn.

**Compaction strategy:** STCS (size-tiered, tốt cho write-heavy), LCS (leveled, tốt cho read-heavy), và Cassandra 5.0 thêm **UCS (Unified Compaction Strategy)** gộp ưu điểm cả hai.

## 3.2. Consistency đảm bảo bằng cách nào

- **Hinted handoff:** node đích chết lúc ghi → node điều phối giữ "hint", giao lại khi node sống lại.
- **Read repair:** lúc đọc, nếu phát hiện replica lệch nhau → cập nhật bản cũ theo bản mới nhất.
- **Anti-entropy repair (`nodetool repair`):** đồng bộ đầy đủ giữa các replica bằng Merkle tree; phải chạy định kỳ, tốn tài nguyên — một gánh nặng vận hành thật.
- **Last-write-wins:** xung đột giải quyết theo timestamp mới nhất (nên đồng bộ đồng hồ — clock skew gây bug khó).

## 3.3. Big-O & định vị hiệu năng

| Thao tác | Đặc điểm |
|---|---|
| Write | ~O(1) append (commit log + memtable) — cực nhanh, ổn định |
| Read theo partition key | Nhanh (bloom filter + index), nhưng phải merge SSTable |
| Read không có partition key | O(N) toàn cluster (`ALLOW FILTERING`) — tránh xa |
| Scale | **Tuyến tính** — gấp đôi node ≈ gấp đôi throughput |

## 3.4. Cassandra 5.0 Vector Search (nối bài trước)

Cassandra 5.0 thêm **kiểu `VECTOR<FLOAT, N>`** và **ANN search** qua **SAI (Storage-Attached Index)**:

```sql
CREATE TABLE shop.products (
  id uuid PRIMARY KEY,
  name text,
  embedding VECTOR<FLOAT, 512>          -- dimension cố định = model
);

CREATE INDEX ann_idx ON shop.products(embedding) USING 'sai'
  WITH OPTIONS = { 'similarity_function': 'cosine' };

SELECT name FROM shop.products
ORDER BY embedding ANN OF [/* query vector 512 số */]
LIMIT 5;
```
- **SAI** gắn index theo từng SSTable, duy trì tự động khi flush/compaction — không rebuild toàn cluster.
- ANN dựa trên **HNSW** (Apache Cassandra) / **JVector** (DataStax, DiskANN-inspired, để index trên đĩa).
- Hàm điểm: `similarity_cosine / similarity_dot_product / similarity_euclidean`.

## 3.5. ⚠️ Edge case
- **Tombstone tích tụ** → đọc timeout. Giám sát `tombstone_warn_threshold`.
- **Wide partition** (partition quá lớn) → node lệch, đọc chậm, OOM.
- **`ALLOW FILTERING`** → quét toàn cluster; gần như luôn là dấu hiệu thiết kế sai.
- **Vector cột bị overwrite/delete nhiều** → index ANN xuống cấp (nên ghi bản mới thay vì update).
- **Repair không chạy định kỳ** → replica lệch lâu dài, đọc ra data cũ.

---

# Phần 4 — 🟣 STAFF LEVEL (Tư duy hệ thống & lãnh đạo kỹ thuật)

## 4.1. Scale tuyến tính — lời hứa lớn nhất của Cassandra

Không có primary → **không có nút thắt ghi trung tâm**. Thêm node → token ring tự tái phân bổ → throughput tăng gần **tuyến tính**. Đây là thứ MongoDB (một primary/shard) không có mặc định. Với write-heavy toàn cầu (IoT, logs, telemetry, feed), đây là lý do người ta chọn Cassandra.

Bottleneck cần lưu ở scale: **compaction & repair** (I/O nền), **partition lệch** (hot partition), và **đọc** (phải merge nhiều SSTable) — không phải ghi.

## 4.2. Khi nào NÊN / KHÔNG NÊN dùng Cassandra

**NÊN:** write-heavy cực lớn, cần always-on/no-SPOF, multi-datacenter active-active (ghi được ở mọi vùng), dữ liệu time-series/event/telemetry, query pattern biết trước và ổn định.

**KHÔNG NÊN:**
- Query **ad-hoc/linh hoạt**, cần JOIN, cần lọc theo nhiều cột tuỳ ý → quan hệ (Postgres) hoặc MongoDB hợp hơn.
- **Giao dịch ACID phức tạp nhiều bảng** → Cassandra yếu (chỉ có lightweight transaction đắt đỏ).
- **Xoá/ghi-đè nhiều** → tombstone hell.
- Dữ liệu nhỏ, team nhỏ → Cassandra vận hành nặng (repair, compaction, tuning) là quá sức.

## 4.3. 🆚 MongoDB vs Cassandra (bảng ôn phỏng vấn)

| Tiêu chí | MongoDB | Cassandra |
|---|---|---|
| Kiến trúc | Replica set (1 primary/shard) | **Masterless** (peer-to-peer) |
| CAP | **CP** (nhất quán mạnh mặc định) | **AP** (tunable consistency) |
| Data model | Document (JSON linh hoạt) | Wide-column, query-first, denormalized |
| Write throughput | Tốt (giới hạn ở primary/shard) | **Xuất sắc** (append LSM, không SPOF) |
| Query linh hoạt | Cao (ad-hoc, aggregation, `$lookup`) | **Thấp** (phải theo key, không JOIN) |
| Consistency | Mạnh (majority) | Chỉnh được ONE→ALL |
| Multi-DC active-active | Hạn chế | **Thế mạnh** |
| Vector search | `$vectorSearch` (HNSW, quantization, hybrid) | `ANN OF` qua SAI (HNSW/JVector) |
| Hợp khi | Đổi nhanh, đọc phức tạp, filter+semantic | Write-heavy, always-on, đa vùng, query cố định |

## 4.4. Data modeling là KỸ NĂNG SỐNG CÒN 🧩
Với Cassandra, thất bại thường không do database mà do **thiết kế sai**: người ta bê tư duy quan hệ vào → partition lệch, `ALLOW FILTERING`, tombstone. Staff phải: (1) liệt kê **query pattern trước**, (2) thiết kế một table cho mỗi pattern (denormalize), (3) chọn partition key **cân bằng + đúng query + không unbounded**, (4) review kỹ vì đổi data model sau khi có data là cực đắt.

## 4.5. Chi phí, vận hành, monitoring
- **Cost:** nhiều node (RF nhân bản → tốn storage gấp RF lần); I/O cho compaction/repair.
- **Ops nặng:** `nodetool repair` định kỳ, tune compaction, giám sát tombstone, cân bằng token. Đây là chi phí ẩn lớn — Cassandra "rẻ để scale, đắt để vận hành".
- **Monitoring:** p99 read latency, tombstone count/query, pending compactions, repair status, replica lag, hot partition, disk usage per node.
- **Failure modes:** tombstone timeout; hot partition; repair chưa chạy → data cũ; clock skew → last-write-wins sai.

## 4.6. Ảnh hưởng tổ chức
- **Giải thích cho non-technical:** *"Cassandra như một mạng lưới kho hàng khắp thế giới, không có kho trung tâm — kho nào cũng nhận hàng, một kho cháy thì các kho khác vẫn chạy. Đổi lại, ta phải sắp hàng theo cách khách sẽ tìm, chứ không thể tìm kiểu gì cũng được."*
- **Chi phí ẩn phải nêu trước:** vận hành Cassandra cần kỹ năng chuyên (repair, compaction, modeling). Quyết định **Cassandra vs MongoDB/Postgres** là quyết định về workload (write-heavy? always-on? query cố định?) + năng lực vận hành của team — đúng loại quyết định staff.

## 4.7. 📐 Câu hỏi system design mẫu + hướng trả lời staff

> **"Thiết kế hệ thống theo dõi & gợi ý cho một nền tảng streaming toàn cầu: ghi hàng tỷ sự kiện xem/ngày, luôn sẵn sàng, và gợi ý nội dung tương tự."**

**Khung staff:**
1. **Clarify:** write:read ratio? cần đa vùng active-active? gợi ý realtime hay offline? nhất quán cần mạnh không (xem-lịch-sử chấp nhận eventual)?
2. **Vì sao Cassandra:** ghi tỷ event/ngày + always-on + đa vùng → đúng sweet spot (append LSM, masterless, no-SPOF). MongoDB primary sẽ nghẽn write.
3. **Data model query-first:** `events_by_user` (partition=user_id, clustering=timestamp DESC) cho lịch sử xem; **bucket theo tháng** để tránh wide partition. Denormalize: có thể thêm `views_by_content` cho câu hỏi khác.
4. **Vector search (5.0):** lưu `embedding VECTOR<FLOAT,N>` của nội dung + SAI index; `ORDER BY embedding ANN OF ... LIMIT k` để gợi ý tương tự — **ngay trong Cassandra**, tận dụng scale sẵn có.
5. **Consistency & ops:** đọc lịch sử `CL=ONE` (nhanh, eventual ok); thao tác nhạy cảm `QUORUM`. Lên lịch repair, chọn UCS compaction, giám sát tombstone/hot partition. Trade-off: *"tôi chọn AP + eventual consistency cho event tracking vì mất 1 view cũ vài giây không sao, đổi lại always-on toàn cầu và write không nghẽn."*

Điểm ăn tiền: gắn lựa chọn Cassandra với **bản chất workload (write-heavy, always-on, đa vùng)**, thiết kế **query-first**, và biết nêu chi phí vận hành + trade-off AP.

---

# Phần 5 — 🎯 CHỐT LẠI ĐỂ ĐI PHỎNG VẤN (Interview Cheatsheet)

## 5.1. Keywords bắt buộc nhớ

| Keyword | Định nghĩa 1 dòng |
|---|---|
| **Distributed / masterless** | Không có node chủ; mọi node bình đẳng, nhận được ghi. |
| **Node / Cluster / Data center** | Máy / nhóm node toàn hệ / nhóm node cùng vùng. |
| **Partitioner** | Băm partition key → token → quyết định row ở node nào. |
| **Token ring / consistent hashing** | Vòng token; thêm/bớt node chỉ xáo trộn một phần. |
| **Replication factor (RF)** | Số bản sao của mỗi row. |
| **Consistency level (CL)** | Số replica phải trả lời (ONE/QUORUM/ALL); tunable. |
| **Gossip** | Giao thức peer-to-peer để node biết trạng thái nhau. |
| **Commit log** | Nhật ký ghi trước, để phục hồi khi crash. |
| **Memtable** | Buffer ghi trong RAM, flush thành SSTable. |
| **SSTable** | File dữ liệu **bất biến** trên đĩa, sắp theo key. |
| **LSM-tree** | Kiến trúc append-only → write cực nhanh. |
| **Compaction** | Hợp nhất SSTable, dọn bản cũ/tombstone. |
| **Tombstone** | Bia mộ đánh dấu row đã xoá; tích tụ → chậm. |
| **Partition key / clustering key** | Quyết định node / sắp xếp trong partition. |
| **Query-first modeling** | Thiết kế table theo query, denormalize, không JOIN. |
| **CQL** | Ngôn ngữ giống SQL cho Cassandra. |
| **SAI / VECTOR / ANN OF** | Index & kiểu & cú pháp vector search của Cassandra 5.0. |

## 5.2. Core concepts (nếu chỉ nhớ mấy điều)
1. Cassandra **masterless, distributed** → high availability, **no single point of failure**, scale **tuyến tính**.
2. **Write cực nhanh** nhờ LSM-tree (commit log → memtable → SSTable, append-only).
3. **AP + tunable consistency:** chỉnh CL/RF; `W+R>RF` → strong consistency.
4. **Query-first modeling:** thiết kế theo câu hỏi, denormalize, **không JOIN**, phải query theo **partition key**.
5. **Partition key** cân bằng + đúng query + không unbounded; sai = hot partition.
6. SSTable bất biến → **compaction** dọn dẹp; **tombstone** (xoá nhiều) là kẻ thù.
7. Cassandra 5.0: **vector search** qua **SAI**, kiểu `VECTOR<FLOAT,N>`, `ORDER BY ... ANN OF ... LIMIT`.
8. Cột vector tối ưu khi **ít overwrite/delete** (tránh tombstone + rebuild index).
9. **Cassandra vs MongoDB:** AP vs CP; write-heavy/đa vùng/query cố định vs linh hoạt/đọc phức tạp.
10. "Rẻ để scale, đắt để vận hành" — repair/compaction/modeling là chi phí thật.

## 5.3. Mental models / analogy
- **Nhóm đồng nghiệp bình đẳng (Cassandra) vs văn phòng có trưởng phòng (MongoDB).**
- **Mạng kho hàng toàn cầu không kho trung tâm:** kho nào cũng nhận, một kho cháy vẫn chạy.
- **Write = ghi vào sổ nháp (append), dọn dẹp để sau (compaction).**
- **Query-first = sắp hàng theo cách khách sẽ tìm, không phải theo cách kho gọn nhất.**

## 5.4. Code cần thuộc lòng (CQL)
```sql
-- Keyspace + table query-first
CREATE KEYSPACE app WITH replication =
  {'class':'NetworkTopologyStrategy','dc1':3};

CREATE TABLE app.posts_by_user (
  user_id text, created_at timestamp, post_id uuid, content text,
  PRIMARY KEY (user_id, created_at)
) WITH CLUSTERING ORDER BY (created_at DESC);

-- Vector search (5.0)
CREATE INDEX v_idx ON app.items(embedding) USING 'sai'
  WITH OPTIONS = {'similarity_function':'cosine'};
SELECT name FROM app.items ORDER BY embedding ANN OF [/* vec */] LIMIT 5;
```

## 5.5. Câu hỏi phỏng vấn thường gặp + gợi ý trả lời

1. **"Cassandra khác MongoDB thế nào?"**
   → Masterless/AP vs primary/CP; write-heavy/đa vùng/query cố định vs linh hoạt/đọc phức tạp. Cassandra không JOIN, phải query-first.

2. **"Vì sao Cassandra ghi nhanh?"**
   → LSM-tree: write chỉ append vào commit log + memtable (RAM), không tìm/sửa tại chỗ; flush thành SSTable bất biến sau.

3. **"Cassandra nhất quán hay không?"** *(câu bẫy)*
   → **Tunable.** AP mặc định nhưng chỉnh được: `W+R>RF` (vd QUORUM đọc+ghi với RF=3) cho strong consistency, đổi lại chậm hơn.

4. **"Thiết kế data model Cassandra thế nào?"** *(câu phân biệt staff)*
   → Query-first: liệt kê query trước → một table cho mỗi query → denormalize → chọn partition key cân bằng, đúng query, không unbounded. Không bê tư duy quan hệ.

5. **"Tombstone là gì, sao nguy hiểm?"**
   → Bia mộ khi xoá (SSTable bất biến nên không xoá tại chỗ). Tích tụ → đọc phải quét qua → chậm/timeout. Workload xoá nhiều không hợp Cassandra.

6. **"Khi nào KHÔNG dùng Cassandra?"**
   → Query ad-hoc/JOIN/ACID phức tạp/xoá-ghi-đè nhiều/data nhỏ team nhỏ. Chọn Postgres hoặc MongoDB.

7. **"Cassandra làm vector search thế nào?"**
   → 5.0: kiểu `VECTOR<FLOAT,N>` + SAI index (`USING 'sai'`) + `ORDER BY col ANN OF [vec] LIMIT k`; ANN dựa HNSW/JVector; hàm `similarity_cosine`. Ưu điểm: vector nằm trong hệ phân tán scale sẵn.

## 5.6. One-liner đắt giá
- *"Cassandra không có ông chủ — nên không có ai để mất khi một node chết."*
- *"Write nhanh vì Cassandra chỉ ghi vào sổ nháp; dọn dẹp (compaction) là chuyện để sau."*
- *"Trong Cassandra bạn thiết kế theo câu hỏi, không theo dữ liệu — không JOIN, query phải có partition key."*
- *"Consistency của Cassandra là một cái núm, không phải công tắc: `W+R>RF` là bạn có strong consistency."*
- *"Tombstone là cái giá của việc ghi nhanh và bất biến — xoá nhiều là tự đào hố."*
- *"Cassandra rẻ để scale, đắt để vận hành: repair và compaction không bao giờ ngủ."*

---

### 📌 Ghi chú cập nhật (giữa 2026)
- Cassandra được tạo tại **Facebook** (2007–2008), Apache project từ 2009; lai **Amazon Dynamo** (phân tán) + **Google Bigtable** (data model).
- **Cassandra 5.0**: vector search (`VECTOR<FLOAT,N>` + SAI + `ANN OF`, ANN dựa HNSW; DataStax dùng JVector/DiskANN-inspired), dynamic data masking, SAI, trie-based memtables/BTI SSTable, **Unified Compaction Strategy (UCS)**.
- Vector column tối ưu khi ít overwrite/delete. Hàm điểm: `similarity_cosine/dot_product/euclidean`.
- Kiểm tra tài liệu chính thức (cassandra.apache.org/doc) trước khi lên production.
