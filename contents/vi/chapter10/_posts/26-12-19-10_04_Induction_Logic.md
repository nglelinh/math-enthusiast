---
layout: post
title: "10-04 Quy nạp Cấu trúc, Logic Cổ điển vs. Kiến thiết & Chứng minh Số học"
chapter: '10'
order: 5
lang: vi
categories:
- chapter10
---

<div class="textbook-objectives" markdown="1">
**Mục tiêu học tập**

- Hiểu cách **kiểu quy nạp (inductive types)** trong Lean 4 định nghĩa đồng thời dữ liệu (`Nat`, `List`, cây nhị phân) và nguyên lý **quy nạp toán học** tương ứng.
- Thành thạo chiến thuật `induction` để chứng minh các công thức tổng, tính chất số học và các định lý kinh điển (như vô hạn số nguyên tố hay tính vô tỷ của $$\sqrt{2}$$).
- Phân biệt rõ **chứng minh kiến thiết (constructive)** với **chứng minh phản chứng cổ điển (`by_contra`, `Classical.em`)** trong Lean 4.
</div>

## 1. Bài toán mở đầu

Mọi người học toán đều quen thuộc với nguyên lý quy nạp toán học trên tập số tự nhiên $$\mathbb{N}$$: kiểm tra trường hợp cơ sở $$n = 0$$, giả sử đúng với $$n$$, rồi chứng minh cho $$n + 1$$. Nhưng tại sao quy nạp lại đúng? Trong sách giáo khoa truyền thống, quy nạp thường được đặt làm một tiên đề riêng biệt.

Trong Lean 4, số tự nhiên `Nat` được định nghĩa chỉ bằng **hai dòng** theo tinh thần Peano: hoặc là `zero`, hoặc là `succ n`. Và điều kỳ diệu là: ngay khi bạn định nghĩa xong một kiểu quy nạp như vậy, Lean 4 **tự động sinh ra nguyên lý quy nạp tương ứng** — không chỉ cho `Nat`, mà cho mọi danh sách `List`, cây nhị phân, biểu thức số học, hay đồ thị!

**Câu hỏi:** Quy nạp cấu trúc trong Lean 4 vận hành ra sao, và làm thế nào ta chứng minh các định lý số học kinh điển (cả bằng quy nạp lẫn bằng phản chứng cổ điển) trong Lean 4?

## 2. Trực giác và Khám phá

Hãy nhìn định nghĩa gốc của số tự nhiên trong nhân Lean 4:

```lean
inductive MyNat where
  | zero : MyNat
  | succ : MyNat → MyNat
```

Mọi số tự nhiên đều được xây dựng hữu hạn từ `zero` bằng cách áp dụng `succ` nhiều lần. Do đó, nếu một tính chất $$P$$ thỏa mãn `P zero` và `∀ n, P n → P (succ n)`, thì bằng cách áp dụng bước quy nạp đúng $$k$$ lần ta chắc chắn có `P k`!

Tương tự, với danh sách `List α` (hoặc rỗng `[]`, hoặc ghép đầu `x :: xs`), chiến thuật `induction l` tự động tạo ra hai nhánh: trường hợp rỗng `[]` và trường hợp `x :: xs` kèm giả thiết quy nạp cho phần đuôi `xs`.

Bên cạnh đó, Lean 4 hỗ trợ mượt mà cả hai trường phái logic:
- **Logic kiến thiết (Constructive):** Để chứng minh $$\exists x, P(x)$$, ta xây dựng trực tiếp vật chứng $$x$$.
- **Logic cổ điển (Classical):** Khi cần chứng minh phản chứng (ví dụ $$\sqrt{2}$$ là số vô tỷ hoặc định lý Euclid về vô hạn số nguyên tố), chiến thuật `by_contra h` giả sử điều ngược lại `¬P` và dẫn tới `False`.

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 10.5 (Nguyên lý Quy nạp Cấu trúc).**
Với mỗi kiểu quy nạp $$T$$ có các hàm khởi tạo $$c_1, \dots, c_k$$, Lean 4 tự động sinh ra bộ đệ quy (recursor) `T.rec`: để chứng minh $$\forall x : T, P(x)$$, chỉ cần chứng minh $$P$$ bảo toàn qua từng hàm khởi tạo $$c_i$$ với giả thiết quy nạp cho các tham số kiểu $$T$$ của $$c_i$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 10.2 (Công thức tổng Gauss & Vô hạn số nguyên tố).**
1. Với mọi $$n \in \mathbb{N}$$:
$$2 \sum_{k=0}^{n} k = n(n + 1).$$
2. *(Euclid)* Với mọi $$n \in \mathbb{N}$$, tồn tại một số nguyên tố $$p \ge n$$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 10.5 (Chứng minh công thức Gauss bằng `induction` trong Lean 4).**
Ta định nghĩa hàm tính tổng $$S(n) = 0 + 1 + \dots + n$$ bằng đệ quy cấu trúc và chứng minh $$2 S(n) = n(n + 1)$$:

```lean
import Mathlib.Tactic

def sumTo : Nat → Nat
  | 0 => 0
  | n + 1 => sumTo n + (n + 1)

theorem two_mul_sumTo (n : Nat) : 2 * sumTo n = n * (n + 1) := by
  induction n with
  | zero =>
    rfl
  | succ k ih =>
    simp [sumTo]
    linarith
```

**Phân tích từng bước:**
- Ở nhánh `zero`: cả hai vế đều rút gọn về `0`, nên `rfl` đóng mục tiêu ngay lập tức.
- Ở nhánh `succ k ih`: ta có giả thiết quy nạp `ih : 2 * sumTo k = k * (k + 1)`. Lệnh `simp [sumTo]` mở định nghĩa `sumTo (k + 1) = sumTo k + (k + 1)`, rồi `linarith` (kết hợp với `ih`) tự động xác nhận $$2(\text{sumTo } k + k + 1) = k(k + 1) + 2(k + 1) = (k + 1)(k + 2)$$!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 10.6 (Chứng minh phản chứng: nếu $$n^2$$ chẵn thì $$n$$ chẵn).**

```lean
import Mathlib.Tactic

theorem even_of_sq_even (n : ℤ) (h : Even (n ^ 2)) : Even n := by
  by_contra hodd
  rw [Int.not_even_iff_odd] at hodd
  rcases hodd with ⟨k, rfl⟩
  rcases h with ⟨m, hm⟩
  omega
```

Ở đây `by_contra hodd` giả sử `n` không chẵn, tức `n = 2 * k + 1`; khi đó $$(2k + 1)^2 = 4k^2 + 4k + 1 = m + m$$ là điều vô lý về tính chẵn lẻ, và `omega` đóng ngay mâu thuẫn!
</div>

## 5. Ứng dụng

- **Chứng minh tính đúng đắn của thuật toán đệ quy:** Từ thuật toán Euclid tìm ước chung lớn nhất `gcd`, sắp xếp trộn (Merge Sort), cho đến bộ phân tích cú pháp (parser), quy nạp cấu trúc giúp chứng minh chương trình *luôn dừng* và *luôn trả về kết quả đúng*.
- **Số học máy kiểm chứng:** Toàn bộ lý thuyết số sơ cấp (định lý cơ bản của số học, định lý nhỏ Fermat, thặng dư bậc hai) trong Mathlib đều được xây dựng sạch sẽ từ các kiểu quy nạp như `Nat`.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài 1.** Với định nghĩa `sumTo` ở Ví dụ 10.5, tính giá trị `sumTo 4` theo đúng các bước mở đệ quy của Lean 4 và kiểm tra đẳng thức $$2 \cdot \text{sumTo}(4) = 4 \cdot 5$$.

<details markdown="1">
<summary>Lời giải gợi ý</summary>

`sumTo 4 = sumTo 3 + 4 = sumTo 2 + 3 + 4 = sumTo 1 + 2 + 3 + 4 = 0 + 1 + 2 + 3 + 4 = 10`. Ta có $$2 \cdot 10 = 20 = 4 \cdot 5$$.
</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Tại sao trong Ví dụ 10.5 ta viết công thức là `2 * sumTo n = n * (n + 1)` thay vì `sumTo n = n * (n + 1) / 2` trên kiểu `Nat`?

<details markdown="1">
<summary>Lời giải gợi ý</summary>

Trên kiểu `Nat`, phép chia `/` là phép chia nguyên làm tròn xuống (truncated division), vốn kém thân thiện với các quy tắc đại số tuyến tính. Nhân chéo mẫu số `2` lên vế trái giữ mọi biểu thức nằm hoàn toàn trong phép cộng và phép nhân chuẩn của `Nat`, giúp `linarith` và `ring` xử lý gọn trong một dòng.
</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Viết định nghĩa đệ quy `sumOdd : Nat → Nat` cho tổng $$n$$ số lẻ đầu tiên ($$1 + 3 + \dots + (2n - 1)$$) và chứng minh bằng `induction` trong Lean 4 rằng `sumOdd n = n * n`.

<details markdown="1">
<summary>Lời giải gợi ý</summary>

```lean
def sumOdd : Nat → Nat
  | 0 => 0
  | n + 1 => sumOdd n + (2 * n + 1)

theorem sumOdd_eq_sq (n : Nat) : sumOdd n = n * n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp [sumOdd, ih]
    ring
```
</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Trong chứng minh Euclid về vô hạn số nguyên tố, ta xét $$N = n! + 1$$ và lấy ước nguyên tố nhỏ nhất $$p$$ của $$N$$. Hãy chỉ ra chứng minh này có tính *kiến thiết* (cho ra thuật toán tìm $$p > n$$) hay phụ thuộc vào phản chứng cổ điển.

<details markdown="1">
<summary>Lời giải gợi ý</summary>

Dù thường được trình bày như chứng minh phản chứng ở trường phổ thông, thực chất đây là một **chứng minh kiến thiết**: với mọi $$n$$, $$N = n! + 1 \ge 2$$ có ước nguyên tố nhỏ nhất $$p = \texttt{Nat.minFac}(n! + 1)$$ tính được hoàn toàn bằng thuật toán, và ta chứng minh trực tiếp $$p > n$$ mà không cần Tiên đề Chọn.
</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Hãy thiết kế kiểu quy nạp `inductive BinTree (α : Type)` cho cây nhị phân trong Lean 4 (gồm lá rỗng `leaf` và nút `node val left right`), định nghĩa hàm `mirror` (lật đối xứng cây) và phát biểu định lý `mirror (mirror t) = t` chứng minh bằng quy nạp cấu trúc.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Mọi kiểu quy nạp trong Lean 4 (`Nat`, `List`, cây nhị phân) đều tự động đi kèm nguyên lý **quy nạp cấu trúc** thông qua chiến thuật `induction`.
- Lean 4 hỗ trợ song song cả chứng minh **kiến thiết** (sinh thuật toán trực tiếp) và chứng minh **cổ điển** (`by_contra`, `Classical.em`), giúp hình thức hóa tự nhiên toàn bộ lý thuyết số và giải tích.
</div>
