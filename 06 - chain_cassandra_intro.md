# Introduction to Cassandra — Nền tảng Distributed NoSQL
> Chain gối đầu: đuôi node trước = đầu node sau. Ưu tiên độ phủ. Thuật ngữ giữ tiếng Anh, giải thích tiếng Việt. (Đối chiếu Cassandra 5.0, giữa 2026)

---

## CHAIN — Vấn đề nền tảng (tại sao Cassandra tồn tại)
sàn e-commerce toàn cầu: triệu giao dịch/ngày, user khắp thế giới, **tuyệt đối không downtime** => database kiểu "một máy chủ chính" gặp 2 vấn đề => (1) máy chính chết → cả hệ thống dừng ghi => (2) một máy có giới hạn — không nhét nổi petabyte + triệu write/giây => cần DB **không có "ông chủ" duy nhất**, dữ liệu **nhân bản khắp nhiều máy/vùng**, **máy nào cũng nhận ghi**, **thêm máy là tăng sức** => đó là Cassandra

## CHAIN — Analogy → định nghĩa Cassandra
MongoDB (replica set) như **văn phòng có một trưởng phòng**: giấy tờ phải qua trưởng phòng ký (primary nhận write), nghỉ thì cả phòng bầu người mới => Cassandra như **nhóm đồng nghiệp bình đẳng, không ai làm sếp (masterless)**: ai cũng nhận việc => họ **rỉ tai nhau (gossip)** để biết ai đang làm gì => mỗi tài liệu **photo nhiều bản** đặt nhiều bàn (replication) => một người nghỉ, người khác vẫn nhận việc, không phải "bầu sếp" → **không có single point of failure** => vậy **Cassandra = distributed NoSQL, masterless (peer-to-peer)**, tối ưu **write throughput cao** + **high availability**

## CHAIN — Thuật ngữ lõi (node → cluster → SSTable)
**Node** = một máy/instance chạy Cassandra (đơn vị cơ bản) => nhóm node cùng lưu/xử lý dữ liệu = **Cluster** (toàn hệ) => nhóm node cùng vùng địa lý = **Data center** (cho replicate đa vùng) => **Partitioner** quyết định **dữ liệu nào ở node nào** (băm partition key) => sao dữ liệu ra nhiều node = **Replication** => giao thức "rỉ tai" phi tập trung để node biết trạng thái nhau = **Gossip** => write được ghi vào **Commit log** (nhật ký, để phục hồi crash) trước => rồi vào **Memtable** (RAM, nhận write nhanh) => flush xuống **SSTable** (Sorted String Table — file **bất biến** trên đĩa, sắp theo key) => làm việc với tất cả qua **CQL** (Cassandra Query Language, giống SQL)

## CHAIN — The ring (consistent hashing)
Cassandra sắp các node thành **vòng tròn (token ring)**, mỗi node phụ trách một khoảng "token" => ghi một row: partitioner **băm partition key** → token => token rơi vào khoảng node nào thì node đó giữ => ví dụ băm `"u123"` → token nằm khoảng node C → ghi C, copy sang D và A (nếu RF=3) => đọc sau này: tính lại token → biết ngay hỏi C/D/A, không quét cả cluster => đây là **consistent hashing**: thêm/bớt node chỉ xáo trộn một phần nhỏ vòng → scale mượt

## CHAIN — CQL hello world
**keyspace** (~ database) khai replication: `SimpleStrategy` + `replication_factor` => **table** PHẢI khai primary key = **partition key** (quyết định row nằm ở node nào) => `INSERT` thực chất là **upsert** => `SELECT` nhanh nhất khi truy vấn **theo partition key** (`WHERE user_id = 'u123'`) => CQL trông như SQL nhưng bên dưới là hệ phân tán: không JOIN tuỳ tiện, phải query theo key

## CHAIN — Kiến trúc phân tán (node → rack → DC + gossip + snitch)
tầng vật lý: **Node → Rack → Data center → Cluster** (rack = nhóm máy cùng nguồn/switch) => Cassandra replicate **thông minh theo rack/DC** để một rack/DC sập vẫn còn bản sao chỗ khác => **Partitioner** mặc định **Murmur3Partitioner** (băm nhanh, phân tán đều) => **Gossip**: mỗi giây mỗi node buôn chuyện với vài node về trạng thái (ai sống/chết, token ở đâu) → lan khắp cluster không cần server điều phối trung tâm => **Snitch** cho Cassandra biết node nào ở rack/DC nào → định tuyến replica hợp lý

## CHAIN — Write path (vì sao ghi cực nhanh)
WRITE → (1) **Commit log** (append vào đĩa, để phục hồi) => → (2) **Memtable** (ghi vào RAM, nhanh) => khi memtable đầy → flush → (3) **SSTable** (file bất biến trên đĩa) => mấu chốt: write chỉ là **append**, không đọc/sửa tại chỗ, không tìm vị trí => đó là **LSM-tree** (Log-Structured Merge-tree) => lý do Cassandra thắng tuyệt đối ở **write-heavy** workload

## CHAIN — SSTable bất biến → update/delete
SSTable **immutable**: đã ghi là không sửa => **update** = ghi một bản mới với timestamp mới => **delete** = ghi một **tombstone** (bia mộ) đánh dấu đã xoá => đọc sẽ **hợp nhất** các bản, lấy bản **mới nhất** => điều này đẻ ra hai vấn đề lớn: **compaction** và **tombstone**

## CHAIN — Read path (đọc phức tạp hơn ghi)
đọc phải **hợp nhất dữ liệu từ memtable + nhiều SSTable** (một row rải qua nhiều lần ghi) => để giảm số file phải mở, dùng **bloom filter** (lọc nhanh "SSTable này chắc chắn không có key") + index => nên đọc **phức tạp hơn ghi** => Cassandra tối ưu cho ghi hơn đọc

## CHAIN — Query-first data modeling (quan trọng nhất)
SQL thiết kế theo **dữ liệu** (chuẩn hoá rồi JOIN); Cassandra thiết kế theo **query** ("tôi sẽ hỏi gì?") => tạo table phục vụ đúng câu hỏi, **chấp nhận trùng lặp (denormalization)** => **partition key** quyết định row nằm ở node nào (query PHẢI có nó để nhanh) => **clustering key** sắp xếp các row *trong cùng* một partition => **không JOIN**, không query tuỳ tiện theo cột không phải key => cần câu hỏi mới → thường tạo **table mới** (cú sốc lớn nhất với người từ SQL)

## CHAIN — Tunable consistency (núm vặn CL + RF)
Cassandra cho **chỉnh mức nhất quán mỗi query** qua **Consistency Level (CL)** kết hợp **Replication Factor (RF)** => **RF** = số bản sao (vd 3) => **CL** = bao nhiêu replica phải trả lời thì query tính thành công (`ONE`, `QUORUM` đa số, `ALL`) => RF=3, ghi `CL=ONE` + đọc `CL=ONE` → nhanh nhất, có thể đọc bản cũ (eventual consistency) => ghi `QUORUM` (2/3) + đọc `QUORUM` (2/3) → **strong consistency** vì **`W+R>RF`** (2+2>3) đảm bảo giao nhau ≥1 replica mới nhất => developer tự cân **nhất quán vs tốc độ**

## CHAIN — LSM-tree → compaction → tombstone hell
SSTable bất biến nên một row có nhiều phiên bản rải qua nhiều SSTable => **compaction** = quá trình nền hợp nhất SSTable, bỏ bản cũ, dọn tombstone → giảm số file, tăng tốc đọc (chi phí "trả sau" của ghi nhanh) => **tombstone hell**: xoá nhiều = nhiều tombstone => tombstone chưa được compaction dọn vẫn phải đọc qua → query chậm dần, thậm chí timeout => nên workload **xoá/ghi-đè nhiều là kẻ thù** của Cassandra => cũng là lý do cột **vector tối ưu khi KHÔNG overwrite/delete nhiều** (tombstone + rebuild index ANN rất tốn)

## CHAIN — Compaction strategy
compaction có nhiều chiến lược => **STCS** (size-tiered) tốt cho write-heavy => **LCS** (leveled) tốt cho read-heavy => Cassandra 5.0 thêm **UCS (Unified Compaction Strategy)** gộp ưu điểm cả hai

## CHAIN — Cơ chế đảm bảo consistency
**Hinted handoff**: node đích chết lúc ghi → node điều phối giữ "hint", giao lại khi node sống => **Read repair**: lúc đọc phát hiện replica lệch → cập nhật bản cũ theo bản mới nhất => **Anti-entropy repair** (`nodetool repair`): đồng bộ đầy đủ giữa replica bằng **Merkle tree**, chạy định kỳ, tốn tài nguyên (gánh nặng vận hành thật) => **Last-write-wins**: xung đột giải quyết theo timestamp mới nhất → nên đồng bộ đồng hồ (**clock skew** gây bug khó)

## CHAIN — Cassandra 5.0 Vector Search
Cassandra 5.0 thêm kiểu **`VECTOR<FLOAT, N>`** (N = dimension cố định = model) => ANN search qua **SAI (Storage-Attached Index)**: `CREATE INDEX ... USING 'sai' WITH similarity_function cosine` => query: **`ORDER BY embedding ANN OF [vec] LIMIT k`** => SAI gắn index theo **từng SSTable**, duy trì tự động khi flush/compaction — không rebuild toàn cluster => ANN dựa **HNSW** (Apache Cassandra) / **JVector** (DataStax, DiskANN-inspired, index trên đĩa) => hàm điểm: `similarity_cosine / similarity_dot_product / similarity_euclidean`

## CHAIN — Scale tuyến tính (lời hứa lớn nhất)
không có primary → **không có nút thắt ghi trung tâm** => thêm node → token ring tự tái phân bổ → throughput tăng gần **tuyến tính** (gấp đôi node ≈ gấp đôi throughput) => đây là thứ MongoDB (một primary/shard) không có mặc định => với write-heavy toàn cầu (IoT, logs, telemetry, feed) đây là lý do chọn Cassandra => bottleneck ở scale là **compaction & repair** (I/O nền), **hot partition**, và **đọc** (merge nhiều SSTable) — **không phải ghi**

## CHAIN — Data modeling là kỹ năng sống còn
với Cassandra, thất bại thường **không do database mà do thiết kế sai** => người ta bê tư duy quan hệ vào → partition lệch, `ALLOW FILTERING`, tombstone => staff phải: (1) liệt kê **query pattern trước** => (2) một table cho mỗi pattern (denormalize) => (3) chọn partition key **cân bằng + đúng query + không unbounded** => (4) review kỹ vì đổi data model sau khi có data là cực đắt

## CHAIN — Khung system design (streaming toàn cầu)
"theo dõi & gợi ý cho streaming toàn cầu: ghi tỷ event xem/ngày, luôn sẵn sàng, gợi ý nội dung tương tự" => **B1 Clarify**: write:read ratio? đa vùng active-active? gợi ý realtime/offline? nhất quán mạnh không? => **B2 Vì sao Cassandra**: tỷ event/ngày + always-on + đa vùng → đúng sweet spot (append LSM, masterless, no-SPOF); MongoDB primary sẽ nghẽn write => **B3 Data model query-first**: `events_by_user` (partition=user_id, clustering=timestamp DESC); **bucket theo tháng** tránh wide partition; denormalize thêm `views_by_content` => **B4 Vector search 5.0**: lưu `embedding VECTOR<FLOAT,N>` + SAI; `ORDER BY embedding ANN OF ... LIMIT k` gợi ý tương tự **ngay trong Cassandra** => **B5 Consistency & ops**: đọc lịch sử `CL=ONE` (eventual ok); nhạy cảm `QUORUM`; lên lịch repair, UCS compaction, giám sát tombstone/hot partition => điểm ăn tiền: gắn Cassandra với **workload (write-heavy, always-on, đa vùng)**, thiết kế **query-first**, nêu chi phí vận hành + trade-off AP

---

## BẢNG — Big-O & định vị hiệu năng

| Thao tác | Đặc điểm |
|---|---|
| Write | ~O(1) append (commit log + memtable) — cực nhanh, ổn định |
| Read theo partition key | Nhanh (bloom filter + index), nhưng phải merge SSTable |
| Read không có partition key | O(N) toàn cluster (`ALLOW FILTERING`) — tránh xa |
| Scale | **Tuyến tính** — gấp đôi node ≈ gấp đôi throughput |

## BẢNG — Ba lỗi thường gặp

| Lỗi | Hậu quả | Cách tránh |
|---|---|---|
| **Tư duy quan hệ** (chuẩn hoá rồi JOIN) | Cassandra không cho | Query-first, denormalize, một table/query pattern |
| **Query cột không phải key** (thiếu `WHERE partition_key`) | Bị chặn hoặc buộc `ALLOW FILTERING` (quét cluster, cực chậm) | Thiết kế partition key theo query |
| **Partition unbounded** (dồn mọi row vào 1 partition) | Node lệch tải, đọc chậm | Chia partition (bucket theo ngày/tháng) |

## BẢNG — Edge case (Advanced)

| Edge case | Vấn đề | Xử lý |
|---|---|---|
| **Tombstone tích tụ** | Đọc timeout | Giám sát `tombstone_warn_threshold` |
| **Wide partition** | Node lệch, đọc chậm, OOM | Bucket partition |
| **`ALLOW FILTERING`** | Quét toàn cluster | Gần như luôn là dấu hiệu thiết kế sai |
| **Vector cột overwrite/delete nhiều** | Index ANN xuống cấp | Ghi bản mới thay vì update |
| **Repair không chạy định kỳ** | Replica lệch, đọc data cũ | Lên lịch `nodetool repair` |

## BẢNG — Khi nào NÊN / KHÔNG NÊN dùng Cassandra

| | Tình huống |
|---|---|
| ✅ **NÊN** | Write-heavy cực lớn; always-on/no-SPOF; multi-DC active-active (ghi mọi vùng); time-series/event/telemetry; query pattern biết trước & ổn định |
| ❌ **KHÔNG** | Query ad-hoc/linh hoạt, cần JOIN, lọc nhiều cột tuỳ ý → Postgres/MongoDB |
| ❌ **KHÔNG** | Giao dịch ACID phức tạp nhiều bảng (chỉ có lightweight transaction đắt) |
| ❌ **KHÔNG** | Xoá/ghi-đè nhiều → tombstone hell |
| ❌ **KHÔNG** | Data nhỏ, team nhỏ → vận hành nặng (repair/compaction/tuning) quá sức |

## BẢNG — MongoDB vs Cassandra (ôn phỏng vấn)

| Tiêu chí | MongoDB | Cassandra |
|---|---|---|
| Kiến trúc | Replica set (1 primary/shard) | **Masterless** (peer-to-peer) |
| CAP | **CP** (nhất quán mạnh mặc định) | **AP** (tunable consistency) |
| Data model | Document (JSON linh hoạt) | Wide-column, query-first, denormalized |
| Write throughput | Tốt (giới hạn ở primary/shard) | **Xuất sắc** (append LSM, không SPOF) |
| Query linh hoạt | Cao (ad-hoc, aggregation, `$lookup`) | **Thấp** (theo key, không JOIN) |
| Consistency | Mạnh (majority) | Chỉnh được ONE→ALL |
| Multi-DC active-active | Hạn chế | **Thế mạnh** |
| Vector search | `$vectorSearch` (HNSW, quantization, hybrid) | `ANN OF` qua SAI (HNSW/JVector) |
| Hợp khi | Đổi nhanh, đọc phức tạp, filter+semantic | Write-heavy, always-on, đa vùng, query cố định |

## BẢNG — Cost / Ops / Monitoring (staff)

| Mục | Chi tiết |
|---|---|
| **Cost** | Nhiều node; RF nhân bản → tốn storage **gấp RF lần**; I/O cho compaction/repair |
| **Ops nặng** | `nodetool repair` định kỳ, tune compaction, giám sát tombstone, cân bằng token — "rẻ để scale, đắt để vận hành" |
| **Monitoring** | p99 read latency, tombstone count/query, pending compactions, repair status, replica lag, hot partition, disk/node |

## BẢNG — Mental models / analogy

| Analogy | Ý |
|---|---|
| Nhóm đồng nghiệp bình đẳng (Cassandra) vs văn phòng có trưởng phòng (MongoDB) | Masterless vs 1 primary |
| Mạng kho hàng toàn cầu không kho trung tâm | Kho nào cũng nhận, một kho cháy vẫn chạy |
| Write = ghi vào sổ nháp (append), dọn dẹp để sau (compaction) | LSM-tree |
| Query-first = sắp hàng theo cách khách sẽ tìm | Không theo cách kho gọn nhất |

## BẢNG — Keyword cheatsheet

| Keyword | Định nghĩa 1 dòng |
|---|---|
| Distributed / masterless | Không có node chủ; mọi node bình đẳng, nhận được ghi |
| Node / Cluster / Data center | Máy / nhóm node toàn hệ / nhóm node cùng vùng |
| Partitioner | Băm partition key → token → quyết định row ở node nào |
| Token ring / consistent hashing | Vòng token; thêm/bớt node chỉ xáo trộn một phần |
| Replication factor (RF) | Số bản sao của mỗi row |
| Consistency level (CL) | Số replica phải trả lời (ONE/QUORUM/ALL); tunable |
| Gossip | Giao thức peer-to-peer để node biết trạng thái nhau |
| Commit log | Nhật ký ghi trước, để phục hồi khi crash |
| Memtable | Buffer ghi trong RAM, flush thành SSTable |
| SSTable | File dữ liệu **bất biến** trên đĩa, sắp theo key |
| LSM-tree | Kiến trúc append-only → write cực nhanh |
| Compaction | Hợp nhất SSTable, dọn bản cũ/tombstone |
| Tombstone | Bia mộ đánh dấu row đã xoá; tích tụ → chậm |
| Partition key / clustering key | Quyết định node / sắp xếp trong partition |
| Query-first modeling | Thiết kế table theo query, denormalize, không JOIN |
| CQL | Ngôn ngữ giống SQL cho Cassandra |
| SAI / VECTOR / ANN OF | Index & kiểu & cú pháp vector search của Cassandra 5.0 |

---

## TỪ KHÓA MỒI (mỗi chain 1 từ)
- Vấn đề nền tảng → **không có ông chủ**
- Analogy → định nghĩa → **masterless**
- Thuật ngữ lõi → **node**
- The ring → **consistent hashing**
- CQL hello world → **partition key**
- Kiến trúc phân tán → **gossip**
- Write path → **LSM-tree**
- SSTable bất biến → **tombstone**
- Read path → **bloom filter**
- Query-first modeling → **thiết kế theo query**
- Tunable consistency → **W+R>RF**
- LSM → compaction → tombstone hell → **xoá nhiều**
- Compaction strategy → **UCS**
- Cơ chế consistency → **nodetool repair**
- Cassandra 5.0 vector → **VECTOR<FLOAT,N>**
- Scale tuyến tính → **không nút thắt ghi**
- Data modeling sống còn → **query pattern trước**
- System design streaming → **write-heavy**

---

## ĐÃ PHỦ
- ✅ Vấn đề: toàn cầu, no downtime, một-máy-chính fail (2 vấn đề)
- ✅ Analogy trưởng phòng vs đồng nghiệp bình đẳng; định nghĩa masterless distributed NoSQL, write cao + HA, no-SPOF
- ✅ Thuật ngữ: node, cluster, data center, partitioner, replication, gossip, commit log, memtable, SSTable, CQL
- ✅ The ring: token ring, băm partition key→token→node, RF=3 copy, consistent hashing
- ✅ CQL: keyspace (SimpleStrategy RF), table PRIMARY KEY, INSERT=upsert, SELECT theo partition key
- ✅ Kiến trúc: node→rack→DC→cluster, rack/DC-aware, Murmur3Partitioner, gossip, snitch
- ✅ Write path: commit log→memtable→SSTable, LSM-tree, append-only, write-heavy
- ✅ SSTable immutable: update=bản mới+timestamp, delete=tombstone, đọc merge lấy mới nhất
- ✅ Read path: merge memtable+SSTable, bloom filter+index, đọc phức tạp hơn ghi
- ✅ Query-first modeling: theo query, denormalize, partition key vs clustering key, không JOIN, table mới cho câu hỏi mới
- ✅ Tunable consistency: RF + CL (ONE/QUORUM/ALL), W+R>RF → strong consistency
- ✅ Compaction (dọn SSTable/tombstone), tombstone hell, vector column tránh overwrite/delete
- ✅ Compaction strategy: STCS/LCS/UCS (5.0)
- ✅ Cơ chế consistency: hinted handoff, read repair, anti-entropy repair (nodetool/Merkle tree), last-write-wins (clock skew)
- ✅ Cassandra 5.0 vector: VECTOR<FLOAT,N>, SAI (per SSTable, tự duy trì), ANN OF, HNSW/JVector (DiskANN), similarity_* functions
- ✅ Big-O bảng; scale tuyến tính (không nút thắt ghi, bottleneck compaction/repair/hot partition/read)
- ✅ Data modeling kỹ năng sống còn (4 bước); 3 lỗi; edge case
- ✅ NÊN/KHÔNG NÊN + bảng MongoDB vs Cassandra
- ✅ Cost (RF × storage)/ops nặng/monitoring; org impact; system design streaming (events_by_user, bucket tháng, vector 5.0)
- ✅ Đính chính: tạo tại **Facebook** 2007–08 (Lakshman & Malik), open-source 2008, Apache 2009; lai Dynamo (phân tán) + Bigtable (data model)
- ✅ Ghi chú 2026: 5.0 vector/dynamic data masking/SAI/trie memtables/BTI SSTable/UCS; hàm similarity_*; kiểm tra docs

**Chưa đưa vào (chủ ý — không phải kiến thức):** Self-check (1.6, 2.7), code CQL đầy đủ (giữ ý cú pháp cốt lõi), câu hỏi phỏng vấn & one-liner (lặp ý đã có trong chain/bảng), lời dẫn/cảm xúc.
