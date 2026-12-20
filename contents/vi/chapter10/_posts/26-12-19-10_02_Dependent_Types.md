---
layout: post
title: "10-02 Lý thuyết Kiểu Phụ thuộc & Nhân Kiểm chứng của Lean 4"
chapter: '10'
order: 3
lang: vi
categories:
- chapter10
---

<div class="textbook-objectives" markdown="1">
**Mục tiêu học tập**

- Hiểu tại sao logic mệnh đề đơn giản chưa đủ để diễn đạt toán học thực thụ, và cách **Lý thuyết Kiểu Phụ thuộc (Dependent Type Theory)** mở rộng Curry–Howard sang lượng từ $$\forall$$ (kiểu $$\Pi$$) và $$\exists$$ (kiểu $$\Sigma$$).
- Hiểu hệ thống phân cấp vũ trụ (`Prop`, `Type 0`, `Type 1`, ...) giúp tránh nghịch lý Russell và cách `Prop` đạt được tính *bất khả phân biệt chứng minh (proof irrelevance)*.
- Nắm kiến trúc **Nhân kiểm chứng (Trusted Kernel)** của Lean 4 và 3 tiên đề duy nhất Lean 4 thêm vào ngoài lý thuyết kiểu lõi (`propext`, `Quot.sound`, `Classical.choice`).
</div>

## 1. Bài toán mở đầu

Với tương ứng Curry–Howard ở Bài 10-01, ta đã diễn đạt được $$P \to Q$$ hay $$P \land Q$$. Nhưng toán học thực thụ không chỉ có các mệnh đề cố định $$P, Q$$ — nó đầy rẫy các lượng từ như *"với mọi số nguyên tố $$p$$ lớn hơn $$2$$, $$p$$ là số lẻ"* ($$\forall p \in \mathbb{N},\; \text{Prime}(p) \land p > 2 \to \text{Odd}(p)$$) hay *"tồn tại vô hạn số nguyên tố"* ($$\forall n, \exists p > n, \text{Prime}(p)$$).

Trong hệ kiểu đơn giản (như Java hay C), kiểu của đầu ra **không thể phụ thuộc vào giá trị** của đầu vào. Vậy làm sao biểu diễn một mệnh đề $$P(n)$$ mà bản thân **kiểu dữ liệu** thay đổi theo từng giá trị cụ thể của $$n$$?

**Câu hỏi:** Cần nâng cấp hệ thống kiểu như thế nào để diễn đạt trọn vẹn lượng từ $$\forall$$, $$\exists$$, đẳng thức và toàn bộ giải tích, đại số hiện đại — mà vẫn giữ nhân kiểm chứng nhỏ gọn và không rơi vào nghịch lý tập hợp?

## 2. Trực giác và Khám phá

Câu trả lời là **Kiểu phụ thuộc (Dependent Types)** — ý tưởng nền tảng của **Phép tính Cấu trúc Quy nạp (Calculus of Inductive Constructions — CIC)** mà Lean 4 sử dụng:

- **Hàm phụ thuộc ($$\Pi$$-type) cho lượng từ $$\forall$$:** Một chứng minh của $$\forall x : A,\; P(x)$$ là một hàm nhận bất kỳ phần tử `x : A` nào và trả về một bằng chứng thuộc kiểu `P x` — chú ý rằng **kiểu đầu ra `P x` phụ thuộc trực tiếp vào giá trị `x`**! Khi `P` không phụ thuộc vào `x`, kiểu $$\Pi$$ thu gọn về hàm thường `A → P`.
- **Cặp phụ thuộc ($$\Sigma$$-type) cho lượng từ $$\exists$$:** Một chứng minh của $$\exists x : A,\; P(x)$$ là một cặp `⟨a, h⟩` gồm một **vật chứng cụ thể `a : A`** và một **chứng minh `h : P a`** rằng vật chứng đó thỏa mãn tính chất $$P$$.
- **Kiểu phụ thuộc trong cấu trúc dữ liệu:** Không chỉ dùng cho logic, kiểu phụ thuộc còn cho phép định nghĩa kiểu `Vector α n` (mảng độ dài đúng bằng $$n$$). Khi đó phép nối hai vector có kiểu chính xác `append : Vector α m → Vector α n → Vector α (m + n)` — lỗi vượt biên mảng bị loại bỏ hoàn toàn ở cấp độ kiểu!

Để tránh nghịch lý Russell (kiểu của mọi kiểu, hay `Type : Type` dẫn tới mâu thuẫn giống nghịch lý Girard), Lean 4 tổ chức các kiểu thành một thang **vũ trụ (Universes)**:

$$\texttt{Prop} : \texttt{Type 0} : \texttt{Type 1} : \texttt{Type 2} : \cdots$$

Trong đó `Prop` (hay `Sort 0`) là vũ trụ đặc biệt dành cho mệnh đề toán học, có tính chất **bất khả phân biệt chứng minh (proof irrelevance)**: nếu `h1 h2 : P` là hai chứng minh khác nhau của cùng một mệnh đề `P : Prop`, thì trong Lean 4 ta có `h1 = h2` — điều quan trọng là $$P$$ *đúng*, chứ không phải bạn chứng minh nó bằng cách nào.

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 10.3 (Kiểu phụ thuộc $$\Pi$$ và $$\Sigma$$ trong Lean 4).**
Cho kiểu $$A$$ và họ kiểu $$B : A \to \texttt{Sort } u$$:
1. **Kiểu hàm phụ thuộc ($$\Pi$$-type):** `(x : A) → B x` (hoặc `∀ x : A, B x` khi `B x : Prop`) là kiểu các hàm ánh xạ mỗi `x : A` vào một phần tử thuộc `B x`.
2. **Kiểu cặp phụ thuộc ($$\Sigma$$-type):** `Σ x : A, B x` (hoặc `∃ x : A, B x` khi `B x : Prop`) là kiểu các cặp `⟨a, b⟩` với `a : A` và `b : B a`.
</div>

<div class="textbook-statement" markdown="1">
**Ba tiên đề duy nhất trong nền tảng tiêu chuẩn của Lean 4:**
Ngoài các quy tắc lõi của Phép tính Cấu trúc Quy nạp (CIC), toàn bộ thư viện **Mathlib** chỉ sử dụng đúng **3 tiên đề chuẩn**:
1. **`propext` (Tính ngoại diên mệnh đề):** Nếu $$P \leftrightarrow Q$$ thì $$P = Q$$.
2. **`Quot.sound` (Tính đúng đắn của kiểu thương):** Cho phép xây dựng tập thương $$A / \!\sim$$ (như $$\mathbb{Z}$$ từ $$\mathbb{N} \times \mathbb{N}$$, $$\mathbb{Q}$$ từ $$\mathbb{Z} \times \mathbb{N}^+$$, $$\mathbb{R}$$ từ dãy Cauchy, và nhóm thương $$G/N$$).
3. **`Classical.choice` (Tiên đề Chọn):** Tương đương với Tiên đề Chọn trong ZFC và kéo theo Luật Loại trừ Trung gian (`Classical.em : ∀ P, P ∨ ¬P`).

Bạn có thể kiểm tra tức thì một định lý bất kỳ trong Lean 4 phụ thuộc vào những tiên đề nào bằng lệnh `#print axioms ten_dinh_ly`!
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 10.3 (Chứng minh lượng từ $$\forall$$ và $$\exists$$ trong Lean 4).**
Chứng minh mệnh đề: *"Với mọi số tự nhiên $$n$$, tồn tại số tự nhiên $$m$$ sao cho $$m > n$$"*, và kiểm tra tiên đề sử dụng:

```lean
theorem exists_gt_nat : ∀ n : Nat, ∃ m : Nat, m > n :=
  fun n => ⟨n + 1, Nat.lt_succ_self n⟩

#print axioms exists_gt_nat
-- Output: 'exists_gt_nat' does not depend on any axioms
```

**Phân tích:**
- Hàm `fun n => ...` xử lý lượng từ `∀ n : Nat`.
- Cặp `⟨n + 1, Nat.lt_succ_self n⟩` cung cấp vật chứng cụ thể `m = n + 1` cùng chứng minh rằng `n < n + 1`.
- Lệnh `#print axioms` xác nhận định lý này thuần túy kiến thiết, thậm chí **không cần đến cả 3 tiên đề chuẩn** (và đặc biệt không chứa `sorryAx`)!
</div>

## 5. Ứng dụng

- **Kiểm toán độ tin cậy tuyệt đối:** Chỉ bằng một lệnh `#print axioms`, bất kỳ nhà toán học nào trên thế giới cũng có thể xác minh trong vài giây rằng một chứng minh dài 50.000 dòng mã Lean không hề giấu `sorry` hay tiên đề lạ.
- **Lập trình kiểm chứng hình thức:** Kiểu phụ thuộc giúp xây dựng cấu trúc dữ liệu mang sẵn bất biến toán học (như ma trận kích thước $$m \times n$$ chỉ nhân được với ma trận $$n \times k$$, hay cây nhị phân cân bằng luôn giữ độ sâu logarit).

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài 1.** Trong Lean 4, viết một biểu thức chứng minh trực tiếp cho mệnh đề `∃ n : Nat, n * n = 49` mà không dùng chiến thuật.

<details markdown="1">
<summary>Lời giải gợi ý</summary>

```lean
theorem exists_sq_49 : ∃ n : Nat, n * n = 49 :=
  ⟨7, rfl⟩
```
Nhân Lean tự rút gọn `7 * 7` thành `49`, nên `rfl` chứng minh ngay `49 = 49`.
</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Tại sao `Type : Type` lại nguy hiểm trong lý thuyết kiểu, và hệ thống phân cấp `Type 0 : Type 1 : Type 2 : ...` giải quyết vấn đề đó như thế nào?

<details markdown="1">
<summary>Lời giải gợi ý</summary>

Theo **nghịch lý Girard** (phiên bản lý thuyết kiểu của nghịch lý Russell), nếu `Type : Type` thì mọi kiểu — kể cả `False` — đều có thể được chứng minh, làm sụp đổ toàn bộ tính nhất quán của hệ thống. Phân cấp vũ trụ ngăn một kiểu chứa chính nó: mọi đối tượng ở tầng `Type u` chỉ có thể sống trong tầng cao hơn `Type (u + 1)`.
</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Chứng minh định lý: nếu $$(\exists x : A, P(x))$$ và $$(\forall x : A, P(x) \to Q)$$ (với $$Q$$ không phụ thuộc $$x$$), thì $$Q$$ đúng. Viết chứng minh trực tiếp bằng proof term trong Lean 4.

<details markdown="1">
<summary>Lời giải gợi ý</summary>

```lean
theorem exists_elim_demo {A : Type} {P : A → Prop} {Q : Prop}
    (hex : ∃ x : A, P x) (h : ∀ x : A, P x → Q) : Q :=
  let ⟨x, hx⟩ := hex
  h x hx
```
Ta tách cặp tồn tại `hex` thành phần tử `x : A` và chứng minh `hx : P x`, rồi áp dụng hàm phụ thuộc `h` lên `x` và `hx` để thu được `Q`.
</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** So sánh nền tảng **Lý thuyết Tập hợp ZFC** (truyền thống trong sách giáo khoa toán) với **Lý thuyết Kiểu Phụ thuộc** của Lean 4. Tại sao câu hỏi *"liệu $$2 \in \pi$$ có đúng không?"* lại hợp lệ về mặt cú pháp trong ZFC nhưng bị báo lỗi kiểu ngay lập tức trong Lean 4?

<details markdown="1">
<summary>Lời giải gợi ý</summary>

Trong ZFC, mọi đối tượng đều là tập hợp (kể cả số tự nhiên, số thực, hàm số), nên câu hỏi vô nghĩa về mặt toán học như $$2 \in \pi$$ vẫn đúng cú pháp. Trong Lean 4, mỗi đối tượng mang một **kiểu tường minh** (`2 : ℕ`, `π : ℝ`, tập hợp `S : Set ℝ`), nên phép thuộc `∈` chỉ áp dụng giữa phần tử kiểu `α` và tập kiểu `Set α`. Nhờ vậy, hàng loạt nhầm lẫn loại đối tượng bị bắt ngay lập tức trước khi chứng minh.
</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Tìm hiểu khái niệm *nhân kiểm chứng độc lập (external kernel checker)* như `lean4checker` hoặc `nanoda_lib`. Tại sao cộng đồng Lean lại xây dựng thêm các chương trình kiểm chứng độc lập viết bằng Rust/C++ chỉ để đọc lại file đã biên dịch từ Lean 4?

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Kiểu phụ thuộc** mở rộng Curry–Howard sang toàn bộ toán học hiện đại: $$\forall$$ là kiểu hàm phụ thuộc ($$\Pi$$-type) và $$\exists$$ là kiểu cặp phụ thuộc ($$\Sigma$$-type).
- Thang vũ trụ `Prop : Type 0 : Type 1 : ...` ngăn nghịch lý tự quy chiếu, trong khi `Prop` đảm bảo tính bất khả phân biệt chứng minh.
- Toàn bộ Mathlib chỉ dựa vào nhân kiểm chứng nhỏ gọn của Lean 4 cùng **3 tiên đề chuẩn** (`propext`, `Quot.sound`, `Classical.choice`), có thể kiểm toán tức thì bằng `#print axioms`.
</div>
