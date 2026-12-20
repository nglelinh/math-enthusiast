---
layout: post
title: "10-03 Nghệ thuật Chiến thuật (Tactics): Xây dựng Chứng minh Tương tác trong Lean 4"
chapter: '10'
order: 4
lang: vi
categories:
- chapter10
---

<div class="textbook-objectives" markdown="1">
**Mục tiêu học tập**

- Hiểu cơ chế **trạng thái mục tiêu (tactic state / Infoview)** trong Lean 4: cách một chứng minh được xây dựng lùi từ kết luận về giả thiết.
- Thành thạo bộ chiến thuật cốt lõi: `intro`, `exact`, `apply`, `rw`, `constructor`, `rcases`, `have`, `calc`.
- Biết kết hợp các chiến thuật tự động mạnh của Mathlib (`simp`, `ring`, `linarith`, `omega`, `nlinarith`) để giải phóng tư duy khỏi các biến đổi đại số cơ học.
</div>

## 1. Bài toán mở đầu

Ở Bài 10-01 và 10-02, ta viết chứng minh bằng biểu thức hàm (proof term) như `fun hpq hqr hp => hqr (hpq hp)`. Với mệnh đề 2 dòng thì cách đó rất thanh lịch, nhưng với một định lý đại số hay bất đẳng thức dài 20 bước — ví dụ chứng minh $$a^2 + b^2 \ge 2ab$$ hay biến đổi hệ thức lượng giác — viết trực tiếp một biểu thức lambda khổng lồ bằng tay gần như bất khả thi.

**Câu hỏi:** Làm thế nào để người làm toán có thể tương tác từng bước với máy tính giống như đang giải một ván cờ — mỗi bước biến đổi đều thấy rõ *ta đang có giả thiết gì* và *còn phải chứng minh mục tiêu nào*?

## 2. Trực giác và Khám phá

Khi bạn gõ `:= by` trong Lean 4, bạn bước vào **chế độ chiến thuật (tactic mode)**. Khung **Infoview** bên phải màn hình luôn hiển thị **trạng thái chứng minh (goal state)** theo định dạng chuẩn:

```text
a b : ℝ
h1 : a ≤ b
h2 : b ≤ c
⊢ a ≤ c
```

Phía trên ký hiệu `⊢` (turnstile) là **ngữ cảnh giả thiết** bạn đang có trong tay; ngay sau `⊢` là **mục tiêu hiện tại** cần đóng. Mỗi chiến thuật (tactic) là một "nước đi" hợp lệ giúp biến đổi trạng thái đó — chia mục tiêu lớn thành các mục tiêu con nhỏ hơn, đơn giản hóa biểu thức, hoặc đóng hoàn toàn mục tiêu.

Khi không còn mục tiêu nào (`No goals`), Lean 4 tự động ghép toàn bộ lịch sử chiến thuật thành một **proof term** hoàn chỉnh rồi chuyển cho **nhân kiểm chứng** duyệt lại từ đầu đến cuối!

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 10.4 (Chiến thuật — Tactic).**
Trong Lean 4, một *chiến thuật (tactic)* là một chương trình meta (metaprogram) tác động lên danh sách các mục tiêu mở (metavariables), thu hẹp dần chúng cho đến khi danh sách rỗng và sinh ra một biểu thức kiểu hợp lệ cho nhân kiểm chứng.
</div>

<div class="textbook-statement" markdown="1">
**Bảng tra nhanh các chiến thuật thiết yếu trong Lean 4 & Mathlib:**

| Nhóm | Chiến thuật | Chức năng chính |
| :--- | :--- | :--- |
| Suy luận logic | `intro x h` | Đưa biến $$\forall$$ hoặc giả thiết $$\to$$ từ mục tiêu lên ngữ cảnh |
| | `exact h` | Đóng ngay mục tiêu bằng giả thiết/biểu thức `h` khớp chính xác |
| | `apply thm` | Áp dụng định lý `A → B` khi mục tiêu là `B`, chuyển mục tiêu về `A` |
| Cấu trúc | `constructor` / `rcases` | Tách mục tiêu $$\land, \leftrightarrow$$ hoặc phân rã giả thiết $$\land, \lor, \exists$$ |
| | `have h : P := ...` | Tạo bổ đề trung gian ngay bên trong chứng minh |
| Biến đổi | `rw [h]` / `rw [← h]` | Thay thế đẳng thức từ trái sang phải (hoặc ngược lại `←`) |
| | `calc` | Viết chuỗi biến đổi đẳng thức / bất đẳng thức nhiều dòng rõ như sách |
| Tự động hóa | `ring` | Tự động chứng minh mọi đẳng thức trên vành giao hoán |
| | `linarith` / `nlinarith` | Tự động chứng minh bất đẳng thức tuyến tính (hoặc đa thức bậc hai) |
| | `omega` | Giải hoàn toàn số học tuyến tính trên `Nat` và `Int` |
| | `simp` | Rút gọn biểu thức bằng hàng nghìn bổ đề chuẩn đã gắn nhãn `@[simp]` |
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 10.4 (Chứng minh bất đẳng thức $$2ab \le a^2 + b^2$$ bằng `calc` và `linarith`).**
Với mọi $$a, b \in \mathbb{R}$$, ta muốn chứng minh $$2ab \le a^2 + b^2$$:

```lean
import Mathlib.Tactic

theorem two_mul_le_add_sq (a b : ℝ) : 2 * a * b ≤ a ^ 2 + b ^ 2 := by
  have h : 0 ≤ (a - b) ^ 2 := sq_nonneg (a - b)
  linarith

-- Phiên bản tường minh từng bước bằng calc:
theorem two_mul_le_add_sq_calc (a b : ℝ) : 2 * a * b ≤ a ^ 2 + b ^ 2 := by
  have h : 0 ≤ (a - b) ^ 2 := sq_nonneg (a - b)
  calc
    2 * a * b = a ^ 2 + b ^ 2 - (a - b) ^ 2 := by ring
    _ ≤ a ^ 2 + b ^ 2 - 0 := by linarith
    _ = a ^ 2 + b ^ 2 := by ring
```

**Phân tích:**
- Khối `calc` đọc tự nhiên hệt như chứng minh trên giấy, nhưng mỗi dấu `=` và `≤` đều được máy kiểm tra ngay lập tức bằng `ring` và `linarith`.
- Nếu vô tình gõ nhầm dấu `+ (a - b) ^ 2` thay vì `- (a - b) ^ 2`, Lean 4 báo lỗi đỏ ngay tại dòng `by ring` chứ không để sai sót lọt xuống các dòng sau.
</div>

## 5. Ứng dụng

- **Tư duy phản hồi tức thì (Interactive Proof Engineering):** Infoview biến việc chứng minh toán học thành trải nghiệm tương tác sống động — học sinh và nhà nghiên cứu không bao giờ phải đoán xem bước biến đổi của mình có hợp lệ hay thiếu điều kiện chia cho $$0$$ hay không.
- **Tự động hóa phần cơ học:** Khi chứng minh các định lý giải tích dài, `ring`, `field_simp`, `linarith` và `positivity` loại bỏ 70–80% công việc biến đổi đại số lặp đi lặp lại, giúp người làm toán tập trung hoàn toàn vào ý tưởng cốt lõi.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài 1.** Cho mục tiêu `a b : ℝ, h1 : a + b = 10, h2 : a - b = 4 ⊢ a = 7`. Chiến thuật duy nhất nào của Mathlib có thể đóng mục tiêu này trong 1 dòng?

<details markdown="1">
<summary>Lời giải gợi ý</summary>

Chiến thuật `linarith` đóng mục tiêu ngay trong một dòng vì `a = 7` là tổ hợp tuyến tính trực tiếp của `h1` và `h2` (`(h1 + h2) / 2`).
</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Phân biệt sự khác nhau giữa `exact h` và `apply h`. Khi nào dùng `apply h` thay vì `exact h`?

<details markdown="1">
<summary>Lời giải gợi ý</summary>

`exact h` yêu cầu kiểu của `h` **trùng khớp hoàn toàn** với mục tiêu hiện tại và đóng mục tiêu ngay lập tức. `apply h` dùng khi `h` có dạng kéo theo `A₁ → A₂ → ... → B` mà phần kết luận `B` khớp với mục tiêu; khi đó Lean tạo ra các mục tiêu con mới là `A₁, A₂, ...`.
</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Viết chứng minh trong Lean 4 bằng chiến thuật cho bất đẳng thức: với mọi $$a, b, c \in \mathbb{R}$$, $$ab + bc + ca \le a^2 + b^2 + c^2$$.

<details markdown="1">
<summary>Lời giải gợi ý</summary>

```lean
theorem sum_pair_le_sum_sq (a b c : ℝ) :
    a * b + b * c + c * a ≤ a ^ 2 + b ^ 2 + c ^ 2 := by
  have h1 : 0 ≤ (a - b) ^ 2 := sq_nonneg (a - b)
  have h2 : 0 ≤ (b - c) ^ 2 := sq_nonneg (b - c)
  have h3 : 0 ≤ (c - a) ^ 2 := sq_nonneg (c - a)
  linarith
```
Vì $$2(a^2 + b^2 + c^2 - ab - bc - ca) = (a-b)^2 + (b-c)^2 + (c-a)^2 \ge 0$$, `linarith` tự tìm ra tổ hợp tuyến tính từ `h1, h2, h3` sau khi khai triển bình phương (hoặc dùng `nlinarith` trực tiếp).
</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** So sánh hai phong cách viết chứng minh trong Lean 4: dùng một chuỗi `calc` tường minh với việc gọi một lệnh `nlinarith` hay `aesop` duy nhất. Khi nào nên ưu tiên phong cách nào?

<details markdown="1">
<summary>Lời giải gợi ý</summary>

`calc` rõ ràng cho người đọc, dễ bảo trì và dễ gỡ lỗi khi định lý thay đổi — rất thích hợp cho các bước ý tưởng chính trong giáo trình hoặc dự án cộng đồng. Các lệnh tự động mạnh như `linarith`/`ring`/`omega` lý tưởng để đóng nhanh các bổ đề phụ cơ học, miễn là thời gian biên dịch nhanh và không làm ẩn mất ý tưởng toán học chính.
</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Trong Lean 4, bất kỳ người dùng nào cũng có thể tự viết **chiến thuật mới (custom tactics)** bằng chính ngôn ngữ Lean 4 (metaprogramming). Hãy tưởng tượng một dạng bài toán đại số hoặc tổ hợp bạn hay gặp và mô tả các bước thuật toán cho một chiến thuật tự động giúp giải dạng bài đó.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chế độ chiến thuật (`:= by`) và khung **Infoview** cho phép xây dựng chứng minh tương tác từng bước, luôn hiển thị rõ giả thiết và mục tiêu mở `⊢`.
- Bộ chiến thuật cốt lõi (`intro`, `apply`, `exact`, `rw`, `rcases`, `have`, `calc`) kết hợp với các bộ giải tự động (`ring`, `linarith`, `omega`, `simp`) giúp viết chứng minh vừa tự nhiên như toán trên giấy vừa chính xác tuyệt đối.
</div>
