# Giáo trình AI Coding & AI Software Engineering (Học chậm)

# Phần II --- Chặng 28

# AST (Abstract Syntax Tree) & Symbol Graph

## 1. Mục tiêu

Sau chương này bạn sẽ:

-   Hiểu AST là gì.
-   Hiểu vì sao AST quan trọng hơn việc đọc source code dạng văn bản.
-   Biết Symbol Graph là gì.
-   Hiểu Call Graph, Type Graph và Scope Graph.
-   Thấy cách AI Coding Assistant khai thác AST để phân tích và sinh mã.

------------------------------------------------------------------------

# 2. Vấn đề

Con người đọc source code như văn bản.

Trình biên dịch thì không.

Compiler trước tiên sẽ phân tích mã nguồn thành một cấu trúc có thứ bậc
gọi là **Abstract Syntax Tree (AST)**.

Điều này giúp máy tính hiểu ý nghĩa của chương trình thay vì chỉ nhìn
chuỗi ký tự.

------------------------------------------------------------------------

# 3. Mental Model

Ví dụ:

``` typescript
const total = price + tax;
```

Con người nhìn thấy một dòng mã.

AST nhìn thấy:

``` text
VariableDeclaration
│
├── Identifier(total)
└── BinaryExpression(+)
    ├── Identifier(price)
    └── Identifier(tax)
```

AST loại bỏ các chi tiết không cần thiết (khoảng trắng, dấu chấm
phẩy...) và giữ lại cấu trúc ngôn ngữ.

------------------------------------------------------------------------

# 4. AST là gì?

AST là biểu diễn cây của mã nguồn.

Mỗi node đại diện cho một thành phần cú pháp, ví dụ:

-   VariableDeclaration
-   FunctionDeclaration
-   ClassDeclaration
-   IfStatement
-   CallExpression
-   ReturnStatement

AST là nền tảng của:

-   Compiler
-   Linter
-   Formatter
-   Refactoring Tool
-   AI Coding Assistant

------------------------------------------------------------------------

# 5. Vì sao AI nên dùng AST?

Nếu chỉ dùng Vector Search:

-   AI biết đoạn mã nào giống nhau.

Nếu dùng AST:

-   AI biết đoạn mã đó đang làm gì.
-   AI biết phạm vi biến.
-   AI biết kiểu dữ liệu.
-   AI biết cấu trúc hàm và lớp.

AST cung cấp thông tin cấu trúc mà văn bản thuần không thể hiện rõ.

------------------------------------------------------------------------

# 6. Symbol Graph

Sau khi xây dựng AST, trình phân tích có thể tạo **Symbol Graph**.

Một symbol có thể là:

-   Function
-   Class
-   Interface
-   Enum
-   Variable
-   Constant
-   Namespace

Graph mô tả mối quan hệ giữa các symbol.

Ví dụ:

``` text
UserController
      │ references
      ▼
UserService
      │ references
      ▼
UserRepository
```

------------------------------------------------------------------------

# 7. Call Graph

Call Graph tập trung vào các lời gọi hàm.

``` text
main()
 │
 ├── login()
 │
 ├── validate()
 │
 └── saveUser()
```

Nó giúp AI trả lời:

-   Hàm nào sẽ bị ảnh hưởng nếu sửa một lời gọi?
-   Chuỗi thực thi diễn ra như thế nào?

------------------------------------------------------------------------

# 8. Type Graph

Type Graph mô tả quan hệ kiểu dữ liệu.

Ví dụ:

``` text
Order
 │
 ├── Customer
 ├── Product
 └── Payment
```

Điều này đặc biệt hữu ích với TypeScript, Java, Kotlin, C#...

------------------------------------------------------------------------

# 9. Scope Graph

Scope Graph biểu diễn phạm vi của các biến và symbol.

Ví dụ:

``` typescript
function demo() {
    let x = 1;

    if (true) {
        let y = 2;
    }
}
```

AI có thể biết:

-   `x` có hiệu lực ở đâu.
-   `y` chỉ tồn tại trong khối `if`.

Điều này giúp tránh sinh mã sai phạm vi.

------------------------------------------------------------------------

# 10. Kết hợp AST + Graph + Vector

Một hệ thống AI Coding mạnh có thể kết hợp:

``` text
Repository Graph
        │
        ▼
Code Graph
        │
        ▼
AST
        │
        ▼
Symbol Graph
        │
        ▼
Vector Search
        │
        ▼
LLM
```

Mỗi lớp bổ sung một góc nhìn khác nhau:

-   Graph → Quan hệ.
-   AST → Cấu trúc.
-   Vector → Ngữ nghĩa.

------------------------------------------------------------------------

# 11. Best Practices

-   Không lưu AST thô vào prompt.
-   Trích xuất metadata hữu ích từ AST.
-   Đồng bộ AST sau mỗi lần build hoặc thay đổi mã nguồn.
-   Kết hợp AST với Repository Graph để giảm lượng context cần gửi cho
    LLM.

------------------------------------------------------------------------

# 12. Sai lầm thường gặp

1.  Chỉ dựa vào tìm kiếm văn bản.
2.  Không cập nhật AST khi mã thay đổi.
3.  Nhầm lẫn AST với Call Graph.
4.  Gửi toàn bộ AST vào context của LLM.

------------------------------------------------------------------------

# 13. Self-check

-   AST khác source code ở điểm nào?
-   Symbol Graph hỗ trợ AI Coding như thế nào?
-   Thiết kế pipeline sử dụng AST và Vector Search để tìm vị trí cần
    refactor.

------------------------------------------------------------------------

# 14. Điều kiện học tiếp

Chặng 29 sẽ trình bày Dependency-aware Retrieval: cách AI xác định chính
xác các file, module và symbol cần truy xuất thay vì chỉ dựa vào độ
tương đồng ngữ nghĩa.
