---
layout: post
title: "Giả thuyết Riemann: từ tích Euler đến chứng minh bằng Lean (11/2026)"
chapter: '01'
order: 11
owner: Nguyen Le Linh
lang: vi
categories:
- chapter01
---

Bài này đi một mạch ngắn: từ **tích Euler** nối số nguyên tố với hàm zeta, qua **thác triển giải tích** và các **không điểm** trên đường $$\operatorname{Re} s = \tfrac12$$, tới cách các không điểm điều khiển **sai số khi đếm số nguyên tố**. Cuối bài là tin tháng 11/2026: một chứng minh giả thuyết Riemann viết bằng **Lean** đã được kiểm tra bằng máy.

Bài này đi kèm, không thay thế, hai bài đã có:

- [Giả thuyết Riemann]({{ site.baseurl }}/contents/vi/chapter01/01_02_Riemann_Hypothesis/): lịch sử, hàm zeta, công thức hiện, các hệ quả.
- [Khám phá xoắn ốc số nguyên tố]({{ site.baseurl }}/contents/vi/chapter07/07_14_Explore_Prime_Spirals/): định lý Dirichlet và liên hệ gián tiếp với giả thuyết Riemann mở rộng.

## Mục tiêu học tập

Sau bài này, bạn có thể:

- Giải thích vì sao $$\sum 1/n^s = \prod_p 1/(1-p^{-s})$$ chính là sàng Eratosthenes viết bằng chuỗi.
- Nói được thác triển giải tích làm gì, và vì sao $$-2, -4, -6, \dots$$ là các không điểm "tầm thường".
- Phát biểu giả thuyết Riemann, và nối nó với sai số giữa $$\pi(x)$$ và $$\operatorname{li}(x)$$.
- Tóm tắt đúng những gì đã được kiểm chứng về chứng minh bằng Lean (tháng 11/2026), và điều gì chưa.

---

## 1. Tích Euler: sàng Eratosthenes viết bằng chuỗi

Với số thực $$s > 1$$, đặt

$$\zeta(s) = 1 + \frac{1}{2^s} + \frac{1}{3^s} + \frac{1}{4^s} + \cdots = \sum_{n \ge 1} \frac{1}{n^s}.$$

Nhân hai vế với $$1/2^s$$ ta được $$\frac{1}{2^s} + \frac{1}{4^s} + \frac{1}{6^s} + \cdots$$, tức là đúng các số hạng có mẫu chẵn. Trừ đi:

$$\Bigl(1 - \frac{1}{2^s}\Bigr)\zeta(s) = 1 + \frac{1}{3^s} + \frac{1}{5^s} + \frac{1}{7^s} + \cdots$$

Làm tiếp với $$3$$: nhân với $$1 - 3^{-s}$$ xoá các số hạng lẻ chia hết cho 3. Rồi với $$5$$, với $$7$$… Sau mỗi bước, các số còn lại là những số không chia hết cho các số nguyên tố đã dùng — đúng như sàng Eratosthenes. Sàng hết mọi số nguyên tố thì chỉ còn số $$1$$:

<div class="textbook-theorem" markdown="1">
**Định lý (Euler, 1737).** Với $$s > 1$$,

$$\zeta(s) = \sum_{n \ge 1} \frac{1}{n^s} = \prod_{p \text{ nguyên tố}} \frac{1}{1 - p^{-s}}.$$
</div>

<div class="textbook-proof" markdown="1">
**Ý chứng minh.** Mỗi thừa số là một cấp số nhân: $$\frac{1}{1-p^{-s}} = 1 + p^{-s} + p^{-2s} + \cdots$$. Nhân các chuỗi này với nhau, mỗi số hạng có dạng $$(p_1^{a_1} \cdots p_k^{a_k})^{-s}$$. Theo định lý cơ bản của số học, mỗi $$n \ge 1$$ viết được **đúng một cách** thành tích các luỹ thừa nguyên tố, nên mỗi $$1/n^s$$ xuất hiện đúng một lần. Với $$s > 1$$ mọi chuỗi đều hội tụ tuyệt đối, nên được phép nhân và sắp lại.
</div>

**Minh hoạ 1.** Với $$s = 2$$, Euler biết $$\zeta(2) = \pi^2/6 \approx 1{,}6449$$. Các tích riêng phần:

| Lấy các $$p \le$$ | 2 | 3 | 5 | 7 | 11 |
|---|---|---|---|---|---|
| Tích $$\prod 1/(1-p^{-2})$$ | 1,3333 | 1,5000 | 1,5625 | 1,5951 | 1,6083 |

Tích tăng dần về $$1{,}6449$$. Vế trái chỉ có số nguyên, vế phải chỉ có số nguyên tố.

<div class="textbook-theorem" markdown="1">
**Hệ quả nhỏ.** Khi $$s \to 1^+$$, vế trái tiến ra vô cùng (chuỗi điều hoà), nên vế phải cũng phải vô hạn: **có vô hạn số nguyên tố**.
</div>

---

## 2. Thác triển giải tích và không điểm tầm thường

Riemann (1859) cho $$s = \sigma + it$$ là số phức. Chuỗi $$\sum n^{-s}$$ chỉ hội tụ khi $$\operatorname{Re} s > 1$$. Nhưng có **đúng một** hàm giải tích trên $$\mathbb{C} \setminus \{1\}$$ trùng với chuỗi trên miền đó; hàm này vẫn gọi là $$\zeta(s)$$. Cách mở rộng duy nhất ấy gọi là **thác triển giải tích**. Tại $$s = 1$$, $$\zeta$$ có một cực đơn.

Hàm này thoả **phương trình hàm**

$$\zeta(s) = 2^s \pi^{s-1} \sin\Bigl(\frac{\pi s}{2}\Bigr) \Gamma(1-s)\, \zeta(1-s),$$

nối giá trị tại $$s$$ với giá trị tại $$1 - s$$. Thừa số $$\sin(\pi s/2)$$ bằng $$0$$ tại $$s = -2, -4, -6, \dots$$, nên $$\zeta(-2) = \zeta(-4) = \cdots = 0$$. Đó là các **không điểm tầm thường**.

Mọi không điểm còn lại (gọi là **không điểm không tầm thường**) nằm trong **dải tới hạn** $$0 < \operatorname{Re} s < 1$$, và đối xứng qua đường $$\operatorname{Re} s = \tfrac12$$.

<div class="textbook-statement" markdown="1">
**Giả thuyết Riemann (RH).** Mọi không điểm không tầm thường của $$\zeta(s)$$ đều có phần thực bằng $$\tfrac12$$.
</div>

**Minh hoạ 2.** Phần ảo của mười không điểm đầu tiên trên đường $$\operatorname{Re} s = \tfrac12$$:

$$14{,}13;\ 21{,}02;\ 25{,}01;\ 30{,}42;\ 32{,}94;\ 37{,}59;\ 40{,}92;\ 43{,}33;\ 48{,}01;\ 49{,}77.$$

Nếu vẽ $$\zeta(\tfrac12 + it)$$ khi $$t$$ tăng, ta được một đường cong xoắn vòng; mỗi lần nó đi qua gốc toạ độ là một không điểm (xem video bên dưới).

---

## 3. Không điểm và việc đếm số nguyên tố

Gọi $$\pi(x)$$ là số số nguyên tố không vượt quá $$x$$.

<div class="textbook-theorem" markdown="1">
**Định lý số nguyên tố (Hadamard, de la Vallée Poussin, 1896).**

$$\pi(x) \sim \frac{x}{\ln x}, \qquad \text{và tốt hơn,} \qquad \pi(x) \sim \operatorname{li}(x) = \int_0^x \frac{dt}{\ln t}.$$
</div>

**Minh hoạ 3.** Tại $$x = 10^6$$:

| | giá trị |
|---|---|
| $$\pi(10^6)$$ | 78 498 |
| $$10^6 / \ln 10^6$$ | ≈ 72 382 |
| $$\operatorname{li}(10^6)$$ | ≈ 78 628 |

$$\operatorname{li}(x)$$ sai chưa tới 0,2%, còn $$x/\ln x$$ sai khoảng 8%.

Câu hỏi thật sự là: **sai số $$\pi(x) - \operatorname{li}(x)$$ lớn cỡ nào?** Công thức hiện của Riemann cho thấy sai số này là tổng các "sóng" $$x^\rho$$, một sóng cho mỗi không điểm $$\rho$$. Độ lớn của sóng là $$x^{\operatorname{Re}\rho}$$, nên không điểm càng xa đường $$\tfrac12$$ thì sai số càng lớn.

<div class="textbook-theorem" markdown="1">
**Định lý (von Koch, 1901).** Giả thuyết Riemann tương đương với

$$\pi(x) = \operatorname{li}(x) + O\bigl(\sqrt{x}\,\ln x\bigr).$$

Schoenfeld (1976) cho hằng số cụ thể: nếu RH đúng thì $$\vert \pi(x) - \operatorname{li}(x)\vert  < \frac{\sqrt{x}\,\ln x}{8\pi}$$ với mọi $$x \ge 2657$$.
</div>

Nói gọn: RH nghĩa là các số nguyên tố "ngẫu nhiên vừa đủ" — sai số không lớn hơn cỡ căn bậc hai.

---

## 4. Kiểm tra bằng máy tính

Hơn một thế kỷ, người ta tính các không điểm và kiểm tra xem chúng có nằm trên đường $$\tfrac12$$ không. Năm 2004, X. Gourdon kiểm tra **$$10^{13}$$ (mười nghìn tỷ) không điểm đầu tiên**: tất cả đều nằm trên đường $$\operatorname{Re} s = \tfrac12$$. Nhưng kiểm tra hữu hạn không phải là chứng minh: có vô hạn không điểm.

---

## 5. Tin tháng 11/2026: chứng minh bằng Lean

Phần này chỉ nêu những điều đã được các nguồn bên dưới xác nhận.

**Ngày 20/11/2026.** Levent Alpöge, nhà toán học ở Anthropic, công bố một chứng minh giả thuyết Riemann dưới dạng một thư viện **Lean** dài khoảng **17 triệu dòng**. Ông nói với Scientific American: *"I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis."*

**Ai đã kiểm tra, và kiểm tra gì.**

- Nhóm Lean FRO và Mathlib Initiative viết trên blog cộng đồng Lean (21/11/2026) rằng họ hoàn toàn tin tưởng: **cả phát biểu lẫn chứng minh đều đúng**; chứng minh được kiểm tra bằng nhân Lean và các bộ kiểm tra độc lập (con-leche, con-ron…), còn phát biểu được đối chiếu bằng `comparator`. Phát biểu được dùng là định nghĩa `RiemannHypothesis` có sẵn trong Mathlib:

```lean
def RiemannHypothesis : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1),
    s.re = 1 / 2
```

  Đọc thành lời: mọi $$s$$ mà $$\zeta(s) = 0$$, không phải $$-2, -4, -6, \dots$$, và khác $$1$$, đều có phần thực $$\tfrac12$$ — đúng như định nghĩa ở mục 2.
- Andrew Sutherland (MIT) độc lập biên dịch lại kết quả trong Lean. Theo trang tổng quan của ông: thư viện có 175 187 tệp, 17 374 215 dòng (15 531 759 dòng mã), chỉ dùng ba tiên đề chuẩn của Lean (`propext`, `Classical.choice`, `Quot.sound`), và được chấp nhận bởi nhân (kernel) của Lean cùng các bộ kiểm tra độc lập như nanoda và con-leche.
- Thư viện còn chứng minh **giả thuyết Riemann mở rộng (GRH) cho các hàm L Dirichlet** — đúng loại hàm xuất hiện trong [bài xoắn ốc số nguyên tố]({{ site.baseurl }}/contents/vi/chapter07/07_14_Explore_Prime_Spirals/).

**Ngày 25/11/2026: bản rút gọn.** Luke Sernau công bố một bản ngắn hơn nhiều (kho `lsernau/grh-lean`): bản gọn có 794 tệp, 112 827 dòng, trong đó **76 149 dòng mã**; nó chứng minh cùng năm định lý chính. Cả hai bản đều qua `lake comparator --paranoid`. Trang của Sutherland ghi rõ: bản này **mới được kiểm tra bằng máy**; chưa nhà toán học nào đọc hết, và chưa có bài báo đi kèm.

**Kiểm tra bằng máy nghĩa là gì?** Lean là trợ lý chứng minh: mỗi bước suy luận phải được nhân của Lean chấp nhận. Nếu phát biểu đúng là RH (đã đối chiếu với định nghĩa của Mathlib) và các bộ kiểm tra độc lập đều chấp nhận, thì không còn chỗ cho lỗi logic bị bỏ sót. Điều máy **không** làm là giải thích *vì sao* chứng minh đúng; việc đọc, hiểu và rút ra ý tưởng mới vẫn là việc của các nhà toán học.

---

## Video ngắn: từ tích Euler đến chứng minh bằng Lean

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#000;" src="{{ site.baseurl }}/public/videos/reels/rh-euler-zeta-lean_vi.mp4"></video>
</div>

Video dài khoảng 3 phút 45 giây, có nhạc nền; thuyết minh tiếng Việt sẽ được thêm sau. Video đi qua sàng Euler, tích riêng phần hội tụ về $$\pi^2/6$$, thác triển giải tích, các không điểm trên đường $$\operatorname{Re} s = 1/2$$, đồ thị $$\pi(x)$$ so với $$x/\ln x$$ và $$\operatorname{li}(x)$$, $10^{13}$ không điểm đã kiểm tra, và các dòng Lean của chứng minh.

<small>Nhạc nền: "Healing" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. <a href="http://creativecommons.org/licenses/by/4.0/">http://creativecommons.org/licenses/by/4.0/</a></small>

---

## Bài tập

1. Tính tay $$\prod_{p \le 5} \frac{1}{1 - p^{-2}}$$ và kiểm tra ra $$25/16$$.
2. Viết $$\bigl(1 - 2^{-s}\bigr)\bigl(1 - 3^{-s}\bigr)\zeta(s)$$ thành chuỗi. Những $$n$$ nào còn lại?
3. Dùng $$\pi(10^6) = 78\,498$$ và $$\operatorname{li}(10^6) \approx 78\,628$$, kiểm tra rằng sai số nhỏ hơn $$\sqrt{x}\ln x / (8\pi)$$ tại $$x = 10^6$$.
4. Đọc định nghĩa `RiemannHypothesis` trong Lean ở mục 5 và giải thích vai trò của từng giả thiết `riemannZeta s = 0`, `¬∃ n, s = -2 * (n + 1)`, `s ≠ 1`.

## Hiểu lầm thường gặp

- *"Kiểm tra $$10^{13}$$ không điểm là đủ."* Không: có vô hạn không điểm; kiểm tra hữu hạn chỉ là bằng chứng.
- *"Chứng minh bằng máy thì không ai cần đọc."* Máy bảo đảm tính đúng; còn hiểu chứng minh, và học từ nó, vẫn cần con người.
- *"RH nói các số nguyên tố có quy luật đơn giản."* RH nói sai số khi đếm số nguyên tố nhỏ cỡ $$\sqrt{x}\ln x$$, không đưa ra công thức cho số nguyên tố thứ $$n$$.

## Tài liệu tham khảo

- Lean FRO và Mathlib Initiative, *The Riemann Hypothesis*, blog cộng đồng Lean (21/11/2026): [leanprover-community.github.io/blog/posts/riemann-hypothesis/](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
- Scientific American, *Anthropic mathematician claims to prove Riemann hypothesis, most famous problem in all of math* (20/11/2026): [scientificamerican.com](https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/)
- A. Sutherland, trang tổng quan chứng minh: [math.mit.edu/~drew/grh/](https://math.mit.edu/~drew/grh/) và bản rút gọn: [math.mit.edu/~drew/shortgrh/](https://math.mit.edu/~drew/shortgrh/)
- Mathlib, `Mathlib/NumberTheory/LSeries/RiemannZeta.lean` (định nghĩa `RiemannHypothesis`).
- X. Gourdon, *The $$10^{13}$$ first zeros of the Riemann Zeta function, and zeros computation at very large height* (2004).
- L. Schoenfeld, *Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II*, Math. Comp. 30 (1976).
