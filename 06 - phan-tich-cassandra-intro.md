# Phân tích chain — Introduction to Cassandra (Distributed NoSQL)

> Mục tiêu: tách chỗ **SUY RA ĐƯỢC** (hiểu "vì sao" là đủ) khỏi chỗ **PHẢI THUỘC** (định nghĩa / con số / cú pháp). File gốc có 18 chain + nhiều bảng (bảng = nhóm B soạn sẵn, đã gộp vào mục 9).
>
> *File thứ 6 của series, là **bản đối xứng AP** của file 2 (MongoDB, CP). Đây là file có mạng nhân quả **chặt và đẹp** nhất: masterless → scale tuyến tính; append-only → ghi nhanh → SSTable bất biến → tombstone → compaction. Rất nhiều nhóm A "thật".*

---

# PHẦN 1 — PHÂN TÍCH TỪNG CHAIN

## [1] Vấn đề nền tảng (tại sao Cassandra tồn tại)
**A — Nhân quả**
- DB kiểu "một máy chủ chính" **=>** (1) máy chính chết → cả hệ thống dừng ghi — *vì* chỉ máy chính nhận ghi, mất nó là mất khả năng ghi.
- (2) một máy có giới hạn **=>** không nhét nổi petabyte + triệu write/giây — *vì* phần cứng đơn có trần.
- để né cả hai **=>** cần DB **không có "ông chủ" duy nhất**, dữ liệu nhân bản khắp máy/vùng, máy nào cũng nhận ghi, thêm máy là tăng sức = **Cassandra** — *vì* bốn tính chất đó chính là lời giải cho hai vấn đề trên.

**Xương sống:** một-máy-chính có 2 điểm chết (mất máy = dừng ghi; một máy có trần) → cần masterless + nhân bản + ai-cũng-ghi + thêm-máy-tăng-sức = Cassandra.

---

## [2] Analogy → định nghĩa Cassandra
> Chủ yếu **analogy + định nghĩa (B)**.

**A — Nhân quả**
- masterless (không ai làm sếp): một người nghỉ, người khác vẫn nhận việc, không phải "bầu sếp" **=>** **không có single point of failure** — *vì* không có node độc quyền nào để mất.

**B — Ghi nhớ**
- MongoDB = "văn phòng có trưởng phòng" (primary ký); Cassandra = "đồng nghiệp bình đẳng (masterless)"; **gossip** (rỉ tai); **replication** (photo nhiều bản nhiều bàn) — *analogy*.
- **Cassandra = distributed NoSQL, masterless (peer-to-peer)**, tối ưu **write throughput cao + high availability** — *định nghĩa cốt lõi*.

**Xương sống:** masterless → không SPOF → HA + write cao.

---

## [3] Thuật ngữ lõi (node → cluster → SSTable)
> Chain **gần như toàn nhóm B** (từ vựng). Học thuộc.

**B — Ghi nhớ**
- **Node** (một máy) / **Cluster** (toàn hệ) / **Data center** (nhóm node cùng vùng) — *định nghĩa*.
- **Partitioner** (băm partition key → quyết định node) / **Replication** (sao ra nhiều node) / **Gossip** (giao thức "rỉ tai" phi tập trung) — *định nghĩa/tên*.
- write path: **Commit log** (nhật ký phục hồi) → **Memtable** (RAM) → flush → **SSTable** (Sorted String Table, **bất biến**, sắp theo key) — *định nghĩa* (đào sâu ở [7]).
- **CQL** (Cassandra Query Language, giống SQL) — *tên*.

**Xương sống:** không (từ vựng nền).

---

## [4] The ring (consistent hashing)
**A — Nhân quả**
- đọc: **tính lại token** từ partition key → biết ngay hỏi node nào, **không quét cả cluster** — *vì* token là hàm xác định của key, tính lại là ra node.
- **consistent hashing**: thêm/bớt node chỉ xáo trộn **một phần nhỏ** vòng → scale mượt — *vì* cách chia token khiến thêm node chỉ ảnh hưởng khoảng lân cận, không tái phân bổ toàn bộ.

**B — Ghi nhớ**
- node xếp thành **token ring**, mỗi node phụ trách một khoảng token; băm partition key → token → node giữ (RF=3 thì copy sang 2 node kế) — *định nghĩa cơ chế*.

**Xương sống:** băm key → token → node (đọc tính lại là biết, khỏi quét); consistent hashing → thêm node xáo ít → scale mượt.

---

## [5] CQL hello world
> Chủ yếu **cú pháp (B)**.

**A — Nhân quả**
- `SELECT` nhanh nhất khi query **theo partition key** — *vì* chỉ partition key mới định vị được node nhanh (thiếu nó phải quét).

**B — Ghi nhớ**
- **keyspace** (~database) khai replication (`SimpleStrategy` + `replication_factor`); **table** PHẢI khai primary key = **partition key**; `INSERT` thực chất là **upsert** — *cú pháp/định nghĩa*.

**Xương sống:** khai keyspace (RF) + table (partition key) → query theo key (không JOIN tuỳ tiện).

---

## [6] Kiến trúc phân tán (node → rack → DC + gossip + snitch)
**A — Nhân quả**
- replicate **theo rack/DC** **=>** một rack/DC sập vẫn còn bản sao chỗ khác — *vì* bản sao đặt ở rack/DC khác nhau nên hỏng cục bộ không mất hết.
- **Gossip**: mỗi giây mỗi node buôn với vài node **=>** trạng thái lan khắp cluster **không cần server điều phối trung tâm** — *vì* lan truyền peer-to-peer (không SPOF cả ở tầng điều phối).
- **Snitch** cho biết node ở rack/DC nào **=>** định tuyến replica hợp lý — *vì* phải biết topology mới đặt bản sao thông minh.

**B — Ghi nhớ**
- tầng vật lý **Node → Rack → Data center → Cluster**; partitioner mặc định **Murmur3Partitioner** — *định nghĩa/tên*.

**Xương sống:** replicate rack/DC-aware (chống sập cục bộ) + gossip (biết trạng thái, phi tập trung) + snitch (biết topology để định tuyến).

---

## [7] Write path (vì sao ghi cực nhanh)
**A — Nhân quả**
- write chỉ là **append** (commit log → memtable → flush SSTable), **không đọc/sửa tại chỗ, không tìm vị trí** **=>** ghi cực nhanh **=>** thắng tuyệt đối **write-heavy** — *vì* append tuần tự né được seek và read-modify-write, là thao tác đĩa nhanh nhất. Đây là **LSM-tree**.

**B — Ghi nhớ**
- **LSM-tree** (Log-Structured Merge-tree) — *tên kiến trúc*.

**Xương sống:** write = append (commit log → memtable → SSTable); append-only (LSM) → ghi cực nhanh → thắng write-heavy.

---

## [8] SSTable bất biến → update/delete
**A — Nhân quả**
- SSTable **immutable** (đã ghi không sửa) **=>** **update** = ghi một bản mới (timestamp mới) — *vì* không được sửa file cũ nên phải đè bằng bản mới.
- **=>** **delete** = ghi một **tombstone** (bia mộ) — *vì* không xoá được khỏi file bất biến, chỉ đánh dấu đã xoá.
- đọc phải **hợp nhất** các bản, lấy **mới nhất** **=>** đẻ ra hai vấn đề: **compaction** và **tombstone** — *vì* nhiều phiên bản rải rác nên cần dọn, mà tombstone thì tích tụ.

**Xương sống:** SSTable bất biến → update = bản mới, delete = tombstone → đọc gộp lấy mới nhất → sinh ra compaction + tombstone.

---

## [9] Read path (đọc phức tạp hơn ghi)
**A — Nhân quả**
- một row rải qua nhiều SSTable **=>** đọc phải **hợp nhất memtable + nhiều SSTable** **=>** đọc **phức tạp hơn ghi** — *vì* mỗi write chỉ append một chỗ, nhưng đọc phải gom mọi phiên bản.
- **bloom filter** lọc nhanh "SSTable này chắc chắn không có key" **=>** giảm số file phải mở — *vì* loại sớm các file không chứa key thì đỡ tốn I/O.

**B — Ghi nhớ**
- **bloom filter** + index để giảm số file — *định nghĩa/tên*.

**Xương sống:** row rải nhiều SSTable → đọc phải merge (phức tạp hơn ghi) → bloom filter loại bớt file → Cassandra tối ưu ghi hơn đọc.

---

## [10] Query-first data modeling (quan trọng nhất)
**A — Nhân quả**
- Cassandra **không JOIN** + query **phải theo key** **=>** phải thiết kế table theo **query** ("tôi sẽ hỏi gì?"), chấp nhận **denormalization** — *vì* không có JOIN để ghép lúc đọc, phải chuẩn bị sẵn table đúng hình câu hỏi.
- **partition key** quyết định node **=>** query PHẢI có nó để nhanh — *vì* thiếu key thì không định vị được node (buộc quét).
- câu hỏi mới **=>** thường tạo **table mới** — *vì* mỗi table phục vụ một pattern; pattern mới cần cấu trúc mới (cú sốc lớn nhất với người từ SQL).

**B — Ghi nhớ**
- **partition key** (→ node) vs **clustering key** (sắp xếp row *trong* partition) — *định nghĩa*.

**Xương sống:** không JOIN + query theo key → thiết kế query-first, denormalize, một table/câu hỏi.

---

## [11] Tunable consistency (núm vặn CL + RF)
**A — Nhân quả**
- ghi `CL=ONE` + đọc `CL=ONE` **=>** nhanh nhất nhưng có thể đọc bản cũ (eventual) — *vì* chỉ cần một replica, không đảm bảo replica đọc là replica vừa ghi.
- ghi `QUORUM` (2/3) + đọc `QUORUM` (2/3) **=>** **strong consistency** vì **`W+R>RF`** (2+2>3) — *vì* nếu tập ghi và tập đọc đủ lớn để **chồng lấn**, đọc chắc chắn chạm ≥1 replica có bản mới nhất.

**B — Ghi nhớ**
- **RF** = số bản sao (vd 3); **CL** = số replica phải trả lời (`ONE` / `QUORUM` đa số / `ALL`); quy tắc **`W+R>RF`** = strong consistency — *định nghĩa/công thức cần nhớ*.

**Xương sống:** CL + RF là núm nhất quán–tốc độ; W+R>RF (nhờ chồng lấn) → strong; nếu không → eventual.

---

## [12] LSM-tree → compaction → tombstone hell
**A — Nhân quả**
- SSTable bất biến → nhiều phiên bản rải rác **=>** cần **compaction** (hợp nhất SSTable, bỏ bản cũ, dọn tombstone) — *vì* không dọn thì đọc phải gom quá nhiều file. Compaction là **"chi phí trả sau"** của ghi nhanh — *vì* append đẩy việc dọn dẹp sang sau.
- xoá nhiều = nhiều tombstone; tombstone **chưa được dọn vẫn phải đọc qua** **=>** query chậm dần, thậm chí timeout (**tombstone hell**) — *vì* đọc phải duyệt qua bia mộ.
- **=>** workload **xoá/ghi-đè nhiều là kẻ thù**; cột **vector tối ưu khi KHÔNG overwrite/delete nhiều** — *vì* tombstone + rebuild index ANN rất tốn (nối file 1: Cassandra vector column tránh overwrite/delete).

**Xương sống:** bất biến → nhiều phiên bản → compaction dọn (nợ trả sau); xoá nhiều → tombstone hell → chậm/timeout → tránh workload xoá/ghi-đè nhiều.

---

## [13] Compaction strategy
> Chủ yếu **tên + đặc điểm (B)**.

**B — Ghi nhớ**
- **STCS** (size-tiered) tốt write-heavy; **LCS** (leveled) tốt read-heavy; Cassandra 5.0 thêm **UCS** (Unified) gộp ưu điểm cả hai — *tên/đặc điểm cần nhớ*.

**Xương sống:** không (danh sách chiến lược).

---

## [14] Cơ chế đảm bảo consistency
> Chủ yếu **cơ chế/tên (B)** với một mắt xích nhân quả.

**A — Nhân quả**
- **Last-write-wins** giải xung đột theo timestamp mới nhất **=>** nên đồng bộ đồng hồ; **clock skew** (lệch đồng hồ) gây bug khó — *vì* quyết định bản thắng dựa timestamp, đồng hồ lệch thì chọn sai bản.

**B — Ghi nhớ**
- **Hinted handoff** (node đích chết → coordinator giữ hint, giao lại khi sống); **Read repair** (đọc phát hiện lệch → cập nhật bản cũ); **Anti-entropy repair** (`nodetool repair`, Merkle tree, định kỳ, tốn tài nguyên) — *cơ chế/tên cần nhớ*.

**Xương sống:** ba cơ chế đồng bộ (hinted handoff / read repair / anti-entropy repair) + last-write-wins (cẩn thận clock skew).

---

## [15] Cassandra 5.0 Vector Search
> Recap file 1. Chủ yếu **cú pháp (B)**.

**A — Nhân quả**
- SAI gắn index theo **từng SSTable** **=>** tự duy trì khi flush/compaction, **không rebuild toàn cluster** — *vì* index cục bộ theo SSTable nên chỉ cập nhật phần thay đổi.

**B — Ghi nhớ**
- **`VECTOR<FLOAT, N>`**; ANN qua **SAI** (`CREATE INDEX ... USING 'sai' WITH similarity_function cosine`); query **`ORDER BY embedding ANN OF [vec] LIMIT k`**; ANN dựa **HNSW** (Apache) / **JVector** (DataStax, DiskANN-inspired, index trên đĩa); hàm điểm `similarity_cosine/_dot_product/_euclidean` — *cú pháp/tên*.

**Xương sống:** SAI theo SSTable → tự bảo trì, không rebuild toàn cluster (phần còn lại là cú pháp cần nhớ).

---

## [16] Scale tuyến tính (lời hứa lớn nhất)
**A — Nhân quả**
- không có primary **=>** **không có nút thắt ghi trung tâm** **=>** thêm node → token ring tự tái phân bổ → throughput tăng gần **tuyến tính** — *vì* mọi node nhận ghi, thêm node = thêm năng lực, không có điểm nghẽn chung (thứ MongoDB một-primary không có mặc định).
- bottleneck ở scale là **compaction & repair (I/O nền), hot partition, đọc** — **không phải ghi** — *vì* ghi đã tối ưu bằng append, phần đắt dồn sang dọn dẹp và đọc.

**B — Ghi nhớ**
- "gấp đôi node ≈ gấp đôi throughput" — *quy tắc/con số*.

**Xương sống:** không primary → không nút thắt ghi → thêm node = throughput tuyến tính; bottleneck là compaction/repair/đọc, không phải ghi.

---

## [17] Data modeling là kỹ năng sống còn
**A — Nhân quả**
- bê **tư duy quan hệ** (chuẩn hoá + JOIN) vào Cassandra **=>** partition lệch / `ALLOW FILTERING` / tombstone — *vì* mô hình quan hệ giả định JOIN và chuẩn hoá; áp lên Cassandra thì query thiếu key → quét, chuẩn hoá → xoá/update nhiều → tombstone.
- đổi data model **sau khi có data** cực đắt **=>** phải review kỹ từ đầu — *vì* đã denormalize và phân tán, sửa cấu trúc = ghi lại/di chuyển khối dữ liệu lớn.

**B — Ghi nhớ**
- 4 bước staff: (1) liệt kê **query pattern trước** (2) một table/pattern (denormalize) (3) partition key **cân bằng + đúng query + không unbounded** (4) review kỹ — *checklist*.

**Xương sống:** thất bại thường do thiết kế sai → query-first, một table/pattern, partition key cân bằng, review kỹ (sửa sau rất đắt).

---

## [18] Khung system design (streaming toàn cầu)
> Chain **thuần checklist (B)**.

**B — Ghi nhớ**
- **B1 Clarify** (write:read? active-active? realtime/offline? nhất quán mạnh?) → **B2 Vì sao Cassandra** (tỷ event/ngày + always-on + đa vùng → sweet spot; MongoDB primary sẽ nghẽn write) → **B3 Data model query-first** (`events_by_user`: partition=user_id, clustering=timestamp DESC; **bucket theo tháng** tránh wide partition; denormalize `views_by_content`) → **B4 Vector search 5.0** (`VECTOR<FLOAT,N>` + SAI; `ANN OF ... LIMIT k` gợi ý ngay trong Cassandra) → **B5 Consistency & ops** (đọc lịch sử `CL=ONE`; nhạy cảm `QUORUM`; lịch repair, UCS, giám sát tombstone/hot partition) — *khung*.
- điểm ăn tiền: gắn Cassandra với **workload (write-heavy, always-on, đa vùng)**, thiết kế **query-first**, nêu **chi phí vận hành + trade-off AP** — *nguyên tắc*.

**Xương sống:** không (khung tổng hợp). *Điểm hay: bucket theo tháng để tránh wide partition (áp dụng [17]).*

---

# PHẦN 2 — CÁC MỤC TOÀN CỤC

## 7. XƯƠNG SỐNG TOÀN CỤC

> **một-máy-chính có 2 điểm chết (mất máy = dừng ghi; một máy có trần) → cần masterless + nhân bản + ai-cũng-ghi + thêm-máy-tăng-sức = Cassandra → mọi node bình đẳng, gossip để biết trạng thái nhau, KHÔNG có SPOF → dữ liệu đặt lên token ring bằng consistent hashing (băm partition key → token → node): đọc tính lại token là biết hỏi node nào (khỏi quét), thêm/bớt node chỉ xáo phần nhỏ (scale mượt) → write = append (commit log → memtable → flush SSTable); append-only LSM-tree nên ghi CỰC NHANH → nhưng SSTable BẤT BIẾN nên update = ghi bản mới, delete = tombstone → đọc phải hợp nhất nhiều phiên bản (phức tạp hơn ghi, cần bloom filter) và sinh ra compaction (dọn, nợ trả sau) + tombstone hell (xoá nhiều = chậm) → vì KHÔNG JOIN và query phải theo key, phải thiết kế QUERY-FIRST (một table/câu hỏi, denormalize, partition key cân bằng) → nhất quán chỉnh bằng CL + RF: W+R>RF cho strong, nếu không thì eventual (AP) → không có primary nên KHÔNG có nút thắt ghi → thêm node = throughput tăng gần TUYẾN TÍNH (lời hứa lớn nhất), bottleneck dồn sang compaction/repair/đọc, không phải ghi.**

Các mắt xích trên **suy ra được**. Mọi thứ khác (cú pháp CQL / `VECTOR<FLOAT,N>` / `ANN OF`, con số RF=3 / W+R>RF, tên Murmur3 / SAI / JVector / Merkle tree) là **từ vựng và số liệu treo lên khung**.

---

## 8. MẪU HÌNH LẶP LẠI

**Mẫu hình #1 — Masterless / no-SPOF → scale tuyến tính** *(trục AP, đối lập trực tiếp file 2)*
- [1], [2], [16]. *Vì sao là một:* mọi node bình đẳng nhận ghi → không nút thắt ghi trung tâm → thêm node là tăng sức. Đây là **mặt đối lập** của file 2 (MongoDB: một primary = giới hạn write, chọn **CP**). Ghi nhớ cặp: **file 2 = CP, query linh hoạt; file 6 = AP, query-first**.

**Mẫu hình #2 — "Ghi nhanh bây giờ, trả nợ sau" (LSM append-only)** *(đánh đổi chi phối cả kiến trúc)*
- [7] append → ghi nhanh; [8] bất biến → update/delete thành ghi thêm; [9] đọc phải merge; [12] compaction + tombstone.
- *Vì sao là một:* toàn bộ tốc độ ghi đến từ việc **hoãn** mọi việc khó (sửa tại chỗ, dọn dẹp, hợp nhất) sang **đọc và compaction**. Một quyết định (append-only) kéo theo cả chuỗi hệ quả.

**Mẫu hình #3 — Immutability → mọi thay đổi là ghi thêm → tombstone là kẻ thù**
- [8], [12], edge case cột vector.
- *Vì sao là một:* file bất biến nên update/delete đều là ghi mới → tombstone tích tụ → workload xoá/ghi-đè nhiều (kể cả cột vector hay overwrite) đều đâm vào cùng một bức tường.

**Mẫu hình #4 — Query-first / bắt buộc có key** *(đối lập file 2)*
- [5], [10], [17], [18]. *Vì sao là một:* không JOIN + partition key định vị node → phải thiết kế theo câu hỏi; thiếu key = `ALLOW FILTERING` = quét cả cluster. Ngược với MongoDB (index/aggregation linh hoạt, thêm sau).

**Mẫu hình #5 — Núm vặn nhất quán vs tốc độ (CL/RF)** *(cùng họ với write/read concern của MongoDB, file 2 [16])*
- [11]. *Vì sao là một:* đều là "chọn bao nhiêu bản sao phải đồng ý" — chặt hơn thì bền/nhất quán hơn nhưng chậm hơn. Khác biệt: Cassandra chỉnh được **mỗi query**.

**Mẫu hình #6 — Phi tập trung để tránh SPOF**
- gossip ([2],[6]), consistent hashing ([4]), snitch ([6]).
- *Vì sao là một:* mọi cơ chế điều phối đều peer-to-peer, không có "trung tâm" để mất.

**Mẫu hình #7 — Con số + trade-off + gắn workload** ([18], trùng cả series).

---

## 9. NHÓM B GỘP LẠI — DANH SÁCH PHẢI HỌC THUỘC

Gộp cả từ các bảng trong file gốc.

### 9.1 Con số & fact
- **RF** ví dụ 3 → storage tốn **gấp RF lần**.
- **CL**: `ONE` / `QUORUM` (đa số, vd 2/3) / `ALL`.
- **`W+R > RF`** (vd 2+2>3) → strong consistency.
- gossip: mỗi giây mỗi node buôn với **vài node**.
- scale: **gấp đôi node ≈ gấp đôi throughput**.
- **Cassandra 5.0**: vector, UCS, SAI, trie memtables, BTI SSTable, dynamic data masking.
- lịch sử: tạo tại **Facebook** 2007–08 (Lakshman & Malik), Apache 2009; lai **Dynamo** (phân tán) + **Bigtable** (data model).

### 9.2 Định nghĩa & tên gọi
- **distributed / masterless (peer-to-peer)**; **no SPOF**; **CAP: AP** (vs MongoDB **CP**).
- **Node / Cluster / Data center / Rack**.
- **Partitioner** (Murmur3Partitioner); **token ring / consistent hashing**.
- **Replication / Replication Factor (RF)**; **Consistency Level (CL)**.
- **Gossip**; **Snitch**.
- **Commit log / Memtable / SSTable** (immutable, sorted); **LSM-tree**.
- **Compaction** (STCS write-heavy / LCS read-heavy / **UCS** 5.0); **Tombstone** (tombstone hell).
- **Bloom filter**.
- **Partition key** (→ node) / **Clustering key** (sắp trong partition).
- **Query-first modeling / denormalization**; **không JOIN**; **`ALLOW FILTERING`** (dấu hiệu thiết kế sai).
- **CQL**; **keyspace**; `INSERT` = **upsert**.
- **Hinted handoff / Read repair / Anti-entropy repair** (`nodetool repair`, Merkle tree); **Last-write-wins** (clock skew).
- **`VECTOR<FLOAT,N>` / SAI / `ANN OF` / HNSW / JVector** (DiskANN) / `similarity_cosine/_dot_product/_euclidean`.
- **lightweight transaction** (đắt); **wide/hot partition**; **bucket theo ngày/tháng**.

### 9.3 Cú pháp
- keyspace: `SimpleStrategy` + `replication_factor`.
- table: `PRIMARY KEY` (partition key + clustering key); `SELECT ... WHERE partition_key = ...`; `INSERT` (upsert).
- vector: `CREATE INDEX ... USING 'sai' WITH similarity_function = cosine`; `ORDER BY embedding ANN OF [vec] LIMIT k`; `similarity_cosine/_dot_product/_euclidean`.
- ops: `nodetool repair`; `tombstone_warn_threshold`.

---

## 10. BỘ CÂU HỎI "VÌ SAO" (luyện tái tạo — không kèm đáp án)

> **Cách luyện:** che tài liệu, trả lời bằng lời của mình. Chỗ ấp úng = lỗ hổng cần đào.

1. Vì sao kiến trúc "một máy chủ chính" gặp đúng hai vấn đề — và Cassandra né chúng bằng bốn tính chất nào?
2. Vì sao Cassandra ghi cực nhanh — "append-only" né được những thao tác đĩa nào?
3. Vì sao SSTable bất biến buộc update và delete phải trở thành "ghi thêm", và điều đó đẻ ra tombstone thế nào?
4. Vì sao đọc trong Cassandra phức tạp hơn ghi, và bloom filter giúp gì?
5. Vì sao compaction là "chi phí trả sau" của ghi nhanh, và tombstone hell làm query chậm ra sao?
6. Vì sao consistent hashing giúp thêm/bớt node chỉ xáo trộn một phần nhỏ (scale mượt)?
7. Vì sao đọc QUORUM + ghi QUORUM cho strong consistency — công thức `W+R>RF` nói gì?
8. Vì sao Cassandra bắt thiết kế "query-first" và chấp nhận denormalize thay vì chuẩn hoá + JOIN?
9. Vì sao partition key bắt buộc có trong query, và thiếu nó dẫn tới `ALLOW FILTERING` (quét cả cluster)?
10. Vì sao Cassandra scale gần tuyến tính còn MongoDB thì không mặc định? (liên hệ một primary)
11. Vì sao workload xoá/ghi-đè nhiều là "kẻ thù", và vì sao cột vector nên tránh overwrite/delete?
12. Vì sao last-write-wins khiến clock skew (lệch đồng hồ) thành bug khó?
13. Vì sao SAI không phải rebuild toàn cluster khi flush/compaction?
14. Nếu chỉ nhớ MỘT đánh đổi cốt lõi định hình cả Cassandra, đó là gì? (gợi ý: append-only ghi nhanh, trả nợ ở đọc/compaction; AP để đổi lấy always-on)

---

## CHIẾN LƯỢC HỌC (ngắn)
- **Nhóm A:** file này A rất "thật" và **liên kết chặt** — hiểu một mắt xích (append-only) là kéo ra được cả chuỗi (bất biến → tombstone → compaction → đọc chậm). Tự hỏi "vì sao", đừng chép.
- **Nhóm B:** học thuộc từ vựng phân tán + cú pháp CQL/vector ở mục 9.
- **Cách học đúng = tái tạo:** che bản gốc, tự dựng lại chuỗi "masterless → ring → write path → bất biến → compaction → query-first → tunable → scale tuyến tính" theo logic (mục 10).
