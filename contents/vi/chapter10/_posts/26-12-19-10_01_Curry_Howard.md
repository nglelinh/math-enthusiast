---
layout: post
title: "10-01 Tương ứng Curry–Howard: Mệnh đề là Kiểu, Chứng minh là Chương trình"
chapter: '10'
order: 2
lang: vi
categories:
- chapter10
---

<div class="textbook-objectives" markdown="1">
**Mục tiêu học tập**

- Hiểu sâu sắc **tương ứng Curry–Howard** (*Propositions as Types, Proofs as Programs*): nền tảng hợp nhất giữa logic toán học và khoa học máy tính hiện đại.
- Dịch trực tiếp các phép nối logic ($$\to$$, $$\land$$, $$\lor$$, $$\neg$$, $$\bot$$, $$\top$$) sang các cấu trúc kiểu dữ liệu trong **Lean 4** (hàm, tích Descartes, tổng rời rạc, kiểu rỗng `False`, kiểu đơn vị `True`).
- Tự viết được các chứng minh logic mệnh đề trực tiếp bằng **biểu thức hàm (proof term)** trong Lean 4 trước khi dùng chiến thuật.
</div>

## 1. Bài toán mở đầu

Trong lập trình, bạn viết một hàm nhận đầu vào kiểu `Int` và trả về kết quả kiểu `String`, có chữ ký `f : Int → String`. Trong toán học, bạn chứng minh một định lý dạng "nếu $$P$$ thì $$Q$$", viết là $$P \to Q$$. Bề ngoài, hai thế giới này có vẻ chẳng liên quan gì đến nhau: một bên chạy mã trên CPU, một bên viết lập luận logic trên giấy.

Thế nhưng giữa thế kỷ XX, hai nhà logic học **Haskell Curry** (1934) và **William Alvin Howard** (1969) phát hiện ra một sự trùng khớp đáng kinh ngạc: hai ký hiệu `→` đó không phải trùng hợp ngẫu nhiên — chúng thực chất là **cùng một đối tượng toán học**.

**Câu hỏi:** Làm thế nào việc *kiểm tra kiểu (type checking)* của một trình biên dịch lại có thể đóng vai trò là *bộ kiểm tra tính đúng đắn của một chứng minh toán học*?

## 2. Trực giác và Khám phá

Hãy tưởng tượng bạn cần chứng minh mệnh đề $$P \to Q$$. Một chứng minh của $$P \to Q$$ là một quy trình biến *bất kỳ* bằng chứng nào của $$P$$ thành một bằng chứng của $$Q$$. Đó chính xác là định nghĩa của một **hàm số** nhận đầu vào kiểu $$P$$ và trả về đầu ra kiểu $$Q$$!

Từ góc nhìn này, toàn bộ bảng từ điển logic mệnh đề tự động biến thành bảng kiểu dữ liệu quen thuộc:

- **Mệnh đề $$P$$** tương ứng với một **Kiểu dữ liệu `P : Prop`**.
- **Chứng minh `h` của $$P$$** tương ứng với một **Phần tử (chương trình) `h : P`** có kiểu `P`.
- **Suy diễn $$P \to Q$$** là **kiểu hàm `P → Q`**. Quy tắc *Modus Ponens* (có $$P \to Q$$ và có $$P$$ thì suy ra $$Q$$) chính là **gọi hàm `f x`**!
- **Hội $$P \land Q$$** là **kiểu cặp (tích Descartes) `P ∧ Q`**: muốn chứng minh $$P \land Q$$, bạn phải cung cấp *đồng thời* một bằng chứng của $$P$$ và một bằng chứng của $$Q$$, tức cặp `⟨hp, hq⟩`.
- **Tuyển $$P \lor Q$$** là **kiểu tổng rời rạc `P ∨ Q`**: bạn cung cấp *hoặc* bằng chứng của $$P$$ (`Or.inl hp`) *hoặc* bằng chứng của $$Q$$ (`Or.inr hq`).
- **Mệnh đề sai $$\bot$$ (`False`)** là **kiểu rỗng** không có phần tử nào. Phủ định $$\neg P$$ được định nghĩa là hàm `P → False`: nếu có bằng chứng của $$P$$, ta biến nó thành mâu thuẫn!

Nhờ cầu nối kỳ diệu này, bài toán *"kiểm tra xem `proof` có phải là một chứng minh hợp lệ của định lý `Theorem` không?"* trở thành bài toán quen thuộc của trình biên dịch: *"kiểm tra xem biểu thức `proof` có đúng kiểu `Theorem` không?"*.

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 10.2 (Tương ứng Curry–Howard).**
*Tương ứng Curry–Howard* là đẳng cấu cấu trúc giữa **hệ suy diễn tự nhiên trực giác (intuitionistic natural deduction)** và **phép tính lambda có kiểu đơn giản (simply typed lambda calculus)**:

| Logic Toán học | Lý thuyết Kiểu / Lean 4 | Ý nghĩa chứng minh |
| :--- | :--- | :--- |
| Mệnh đề $$P$$ | Kiểu `P : Prop` | Đặc tả điều cần chứng minh |
| Chứng minh của $$P$$ | Phần tử `h : P` | Vật chứng làm đầy kiểu `P` |
| $$P \to Q$$ | Hàm `P → Q` | Hàm biến chứng minh $$P$$ thành chứng minh $$Q$$ |
| $$P \land Q$$ | Cặp `P ∧ Q` (`And P Q`) | Cặp `⟨hp, hq⟩` |
| $$P \lor Q$$ | Tổng `P ∨ Q` (`Or P Q`) | `Or.inl hp` hoặc `Or.inr hq` |
| $$\top$$ (Luôn đúng) | `True` (kiểu 1 phần tử) | `True.intro` |
| $$\bot$$ (Mâu thuẫn) | `False` (kiểu rỗng) | Không có phần tử khởi tạo |
| $$\neg P$$ | `P → False` | Từ $$P$$ suy ra mâu thuẫn |
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 10.1 (Quy tắc Modus Ponens và Hợp thành suy diễn).**
Với mọi mệnh đề $$P, Q, R$$:
1. Nếu có $$h_1 : P \to Q$$ và $$h_2 : P$$, thì $$h_1(h_2) : Q$$.
2. Nếu có $$f : P \to Q$$ và $$g : Q \to R$$, thì hàm hợp $$x \mapsto g(f(x))$$ là một chứng minh hợp lệ của $$P \to R$$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 10.2 (Viết chứng minh thuần bằng hàm trong Lean 4).**
Ta chứng minh hai định lý kinh điển: tính bắc cầu của phép kéo theo và tính giao hoán của phép hội $$P \land Q \to Q \land P$$, hoàn toàn không dùng chiến thuật mà dùng trực tiếp **proof term**:

```lean
-- Tính bắc cầu: (P -> Q) -> (Q -> R) -> (P -> R)
theorem imp_trans (P Q R : Prop) : (P → Q) → (Q → R) → P → R :=
  fun hpq hqr hp => hqr (hpq hp)

-- Tính giao hoán của phép hội: P ∧ Q -> Q ∧ P
theorem and_comm_demo (P Q : Prop) : P ∧ Q → Q ∧ P :=
  fun h => ⟨h.right, h.left⟩

-- Phản đảo (Contrapositive): (P -> Q) -> (¬Q -> ¬P)
theorem contrapositive (P Q : Prop) : (P → Q) → (¬Q → ¬P) :=
  fun hpq hnq hp => hnq (hpq hp)
```

**Kiểm tra từng dòng:**
- Ở `imp_trans`, `fun hpq hqr hp => ...` nhận ba đối số: `hpq : P → Q`, `hqr : Q → R`, và `hp : P`. Khi gọi `hpq hp`, ta thu được một bằng chứng kiểu `Q`; áp dụng tiếp `hqr` lên nó ta thu được kiểu `R`.
- Ở `contrapositive`, vì `¬Q` là `Q → False` và `¬P` là `P → False`, nên nhận thêm `hp : P`, gọi `hpq hp : Q`, rồi đưa vào `hnq : Q → False` sẽ trả về `False` — hoàn toàn khớp kiểu!
</div>

## 5. Ứng dụng

Tương ứng Curry–Howard là "động cơ bí mật" đứng sau cả lập trình an toàn lẫn chứng minh toán học hiện đại:

- **Thiết kế ngôn ngữ lập trình hiện đại:** Các ngôn ngữ như Rust, Haskell, OCaml và Lean 4 dùng hệ thống kiểu mạnh (`Option`, `Result`, kiểu tổng đại số) để loại trừ lỗi null và lỗi logic ngay tại thời điểm biên dịch.
- **Thống nhất viết code và chứng minh:** Trong Lean 4, bạn có thể viết một thuật toán sắp xếp (như Merge Sort) và viết định lý chứng minh thuật toán đó *luôn trả về mảng đã sắp xếp* trong **cùng một ngôn ngữ**, dùng chung một trình kiểm tra kiểu.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài 1.** Xác định kiểu (mệnh đề tương ứng) của biểu thức hàm `fun (hp : P) (_hq : Q) => hp` và cho biết nó chứng minh quy tắc logic nào.

<details markdown="1">
<summary>Lời giải gợi ý</summary>

Biểu thức nhận `hp : P` và `_hq : Q` rồi trả về `hp : P`, nên có kiểu `P → Q → P`. Đây là tiên đề kinh điển của logic mệnh đề: nếu $$P$$ đúng thì với mọi $$Q$$, ta vẫn có $$Q \to P$$.
</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Tại sao trong tương ứng Curry–Howard, kiểu rỗng `False` (không có phần tử nào) lại biểu diễn cho sự mâu thuẫn, và nguyên lý *Ex Falso Quodlibet* ($$\bot \to P$$, "từ điều sai suy ra mọi thứ") có chứng minh là gì?

<details markdown="1">
<summary>Lời giải gợi ý</summary>

Một mệnh đề đúng khi và chỉ khi kiểu tương ứng có ít nhất một phần tử (inhabited). Vì không thể tạo ra phần tử nào của `False`, mệnh đề `False` không thể chứng minh được trong hệ nhất quán. Nguyên lý `False → P` (`False.elim`) hợp lệ vì ta cần định nghĩa hàm xử lý *mọi* trường hợp khởi tạo của `False` — mà có 0 trường hợp, nên định nghĩa hoàn tất một cách rỗng (vacuously true).
</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Viết biểu thức hàm (proof term) trong Lean 4 chứng minh tính giao hoán của phép tuyển `P ∨ Q → Q ∨ P` bằng cách phân tích trường hợp (`Or.elim` hoặc `match`).

<details markdown="1">
<summary>Lời giải gợi ý</summary>

```lean
theorem or_comm_demo (P Q : Prop) : P ∨ Q → Q ∨ P :=
  fun h => match h with
  | Or.inl hp => Or.inr hp
  | Or.inr hq => Or.inl hq
```
Nếu `h` thuộc nhánh trái (`Or.inl hp`), ta đặt `hp` vào nhánh phải của `Q ∨ P` (`Or.inr hp`), và ngược lại.
</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Hãy giải thích vì sao mệnh đề $$P \to \neg\neg P$$ có thể chứng minh trực tiếp bằng một hàm ngắn gọn `fun hp hnp => hnp hp`, trong khi chiều ngược lại $$\neg\neg P \to P$$ (khử phủ định kép) lại **không** thể viết chỉ bằng phép tính lambda thuần túy mà cần thêm tiên đề loại trừ trung gian.

<details markdown="1">
<summary>Lời giải gợi ý</summary>

Mệnh đề $$P \to (P \to \bot) \to \bot$$ chỉ cần áp dụng hàm `hnp` lên `hp` để ra $$\bot$$. Ngược lại, từ một hàm `((P → False) → False)` ta không có cách kiến thiết nào trích xuất ra một phần tử cụ thể của `P` mà không dùng tiên đề cổ điển (`Classical.em : P ∨ ¬P` hoặc `Classical.byContradiction`).
</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Luật *Currying* trong lập trình nói rằng một hàm hai biến `(A × B) → C` đẳng cấu với `A → (B → C)`. Hãy diễn dịch luật Currying này sang ngôn ngữ logic mệnh đề và kiểm tra xem hai mệnh đề $$(P \land Q) \to R$$ và $$P \to (Q \to R)$$ có tương đương nhau trong Lean 4 hay không.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tương ứng Curry–Howard** đồng nhất **mệnh đề = kiểu** và **chứng minh = chương trình có kiểu đó**.
- Các phép nối $$\to, \land, \lor, \top, \bot, \neg$$ ánh xạ chính xác sang hàm, cặp, tổng rời rạc, kiểu đơn vị, kiểu rỗng và hàm về `False`.
- Kiểm chứng một định lý trong Lean 4 thực chất là kiểm tra kiểu của biểu thức chứng minh trong nhân Lean.
</div>
