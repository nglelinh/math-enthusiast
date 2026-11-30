---
layout: post
title: "Studio: Xoắn ốc số nguyên tố trong toạ độ cực"
chapter: '07'
order: 14
owner: Nguyen Le Linh
lang: vi
categories:
- chapter07
---

> **Lộ trình: Số nguyên tố và lớp đồng dư**  
> **1.** [Số nguyên tố có dự đoán được không?]({{ site.baseurl }}/contents/vi/chapter07/07_04_Explore_Prime_Predictability/)  
> **2. Bạn đang ở đây:** vẽ số nguyên tố trong toạ độ cực, giải thích 6 cánh, 44 cánh và 280 tia  
> **3.** [Giả thuyết Riemann]({{ site.baseurl }}/contents/vi/chapter01/01_02_Riemann_Hypothesis/)  
> *Thời gian:* khoảng 45–90 phút; cần Python (numpy, matplotlib) và giấy bút.

Lấy mỗi số nguyên tố $$p$$ và đặt nó thành một điểm trong toạ độ cực: khoảng cách tới tâm là $$p$$, góc quay là $$p$$ radian. Với vài chục số đầu, các điểm trông lộn xộn. Khi vẽ tới vài nghìn số, chúng cuộn thành các cánh xoắn ốc. Khi vẽ tới khoảng năm mươi nghìn số, chúng duỗi thẳng thành đúng 280 tia.

Hình này trông bí ẩn, nhưng lời giải thích lại khá đơn giản. Nó chỉ cần hai thứ: một phân số gần bằng $$2\pi$$, và câu hỏi số nguyên tố rơi vào những lớp đồng dư nào. Ý tưởng này được nhiều người biết đến qua video "Why do prime numbers make these spirals?" của 3Blue1Brown.

**Mạch bài học:** vẽ mọi số nguyên → vì sao có 6 cánh → thu nhỏ tới 44 cánh → thu nhỏ tới 710 tia → hàm phi Euler và con số 280 → định lý Dirichlet → liên hệ gián tiếp với giả thuyết Riemann mở rộng.

---

## Mục tiêu học tập

Sau bài này, bạn có thể:

- Vẽ các điểm $$(r,\theta)=(n,n)$$ và giải thích vì sao các số cách nhau $$q$$ nằm gần cùng một hướng khi $$q$$ gần một bội của $$2\pi$$.
- Giải thích vì sao 6 cánh, 44 cánh và 710 tia xuất hiện ở các mức thu phóng khác nhau.
- Tính hàm phi Euler $$\varphi(44)=20$$ và $$\varphi(710)=280$$, và giải thích vì sao chỉ các lớp đó còn chứa số nguyên tố.
- Phát biểu định lý Dirichlet về số nguyên tố trong cấp số cộng, và nói đúng mức về liên hệ với giả thuyết Riemann mở rộng.

---

## 1. Vẽ số nguyên trong toạ độ cực

Điểm ứng với số nguyên dương $$n$$ là

$$
P(n) = \big(n\cos n,\; n\sin n\big).
$$

Góc $$n$$ tính bằng radian. Vì một vòng là $$2\pi\approx 6{,}2832$$ radian, mỗi số mới quay thêm gần một vòng so với số trước.

**Minh hoạ 1 (vài số đầu).** Số $$2$$ ở khoảng cách 2, góc 2 radian (khoảng $$115^\circ$$). Số $$3$$ ở góc 3 radian (khoảng $$172^\circ$$). Số $$7$$ ở góc 7 radian, tức là $$7-2\pi\approx 0{,}72$$ radian sau khi bỏ đi một vòng. Mười hai số nguyên tố đầu tiên $$2,3,5,\dots,37$$ chưa cho thấy quy luật nào.

**Minh hoạ 2 (mọi số nguyên tới vài trăm).** Khi vẽ cả các hợp số, các điểm xếp thành **6 cánh xoắn ốc**. Lý do: $$6$$ radian gần bằng một vòng. Góc của $$n+6$$ so với góc của $$n$$ chỉ lệch

$$
6-2\pi \approx -0{,}2832 \text{ radian}.
$$

Vậy các số $$n, n+6, n+12, \dots$$ đi gần cùng một hướng, mỗi bước quay ngược lại một chút. Cộng dồn các bước lệch đó, ta được một cánh xoắn ốc. Mỗi cánh là một lớp đồng dư modulo 6.

**Minh hoạ 3 (chỉ giữ số nguyên tố).** Ở các cánh $$n\equiv 0,2,4 \pmod 6$$, mọi số đều chẵn. Ở cánh $$n\equiv 3\pmod 6$$, mọi số đều chia hết cho 3. Vì vậy, ngoài hai điểm lẻ loi là $$2$$ và $$3$$, số nguyên tố chỉ nằm trên **2 cánh**: $$n\equiv 1$$ và $$n\equiv 5 \pmod 6$$.

---

## 2. Thu nhỏ: 44 cánh

Khi vẽ tới khoảng $$20\,000$$, sáu cánh tan ra và một cấu trúc mới hiện lên: **44 cánh xoắn ốc**. Lần này phân số gần $$2\pi$$ là

$$
\frac{44}{7} \approx 6{,}2857, \qquad 44 - 7\cdot 2\pi \approx 0{,}0177 \text{ radian}.
$$

Nghĩa là $$44$$ radian gần bằng 7 vòng. Các số $$n, n+44, n+88,\dots$$ mỗi bước chỉ lệch thêm khoảng $$0{,}0177$$ radian. Độ lệch này nhỏ hơn nhiều so với $$0{,}2832$$ của bước 6, nên chỉ thấy được khi đã thu nhỏ đủ xa.

**Minh hoạ 4 (đếm cánh của số nguyên tố).** Tô màu theo $$n \bmod 44$$ rồi bỏ hợp số. Lớp $$a$$ còn số nguyên tố (ngoài vài số nhỏ) khi và chỉ khi $$\gcd(a,44)=1$$. Vì $$44 = 4\cdot 11$$, ta bỏ các số dư chẵn và số dư $$11, 33$$. Còn lại

$$
1, 3, 5, 7, 9, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 35, 37, 39, 41, 43,
$$

đúng **20 cánh**.

<div class="textbook-definition" markdown="1">
**Định nghĩa (hàm phi Euler).** Với số nguyên dương $$m$$, $$\varphi(m)$$ là số các số nguyên $$a$$ với $$1\le a\le m$$ và $$\gcd(a,m)=1$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý (công thức tích).** Nếu $$m = p_1^{k_1}\cdots p_r^{k_r}$$ thì

$$
\varphi(m) = m\prod_{i=1}^{r}\Big(1-\frac{1}{p_i}\Big).
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (ý chính).** Số $$a$$ nguyên tố cùng nhau với $$m$$ khi và chỉ khi $$a$$ không chia hết cho $$p_i$$ nào. Theo định lý phần dư Trung Hoa, chọn $$a \bmod m$$ tương đương với chọn độc lập $$a \bmod p_i^{k_i}$$ cho từng $$i$$. Trong $$p_i^{k_i}$$ số dư modulo $$p_i^{k_i}$$, có $$p_i^{k_i-1}$$ số chia hết cho $$p_i$$, nên còn $$p_i^{k_i}(1-1/p_i)$$ lựa chọn. Nhân các số lựa chọn lại, ta được công thức.
</div>

Áp dụng: $$\varphi(44) = 44\,(1-\tfrac12)(1-\tfrac1{11}) = 20$$ và $$\varphi(6) = 6\,(1-\tfrac12)(1-\tfrac13) = 2$$, khớp với số cánh đếm được.

---

## 3. Thu nhỏ nữa: 280 tia thẳng

Vẽ số nguyên tố tới khoảng $$620\,000$$ (hơn $$50\,000$$ số nguyên tố). Các xoắn ốc biến mất. Thay vào đó là các **tia gần như thẳng**. Phân số gần $$2\pi$$ lúc này là phân số nổi tiếng của Tổ Xung Chi:

$$
\frac{710}{113} = 2\cdot\frac{355}{113} \approx 6{,}28318584, \qquad 710 - 113\cdot 2\pi \approx 0{,}00006 \text{ radian}.
$$

Mỗi bước cộng $$710$$, góc chỉ lệch $$0{,}00006$$ radian. Đi hết tới $$620\,000$$ mới được khoảng 870 bước, tổng độ lệch chỉ khoảng $$0{,}05$$ radian. Vì vậy mỗi lớp $$n \bmod 710$$ trông như một tia thẳng.

**Minh hoạ 5 (vì sao 280).** Vẽ mọi số nguyên, ta thấy 710 tia, mỗi tia là một số dư modulo 710. Vì $$710 = 2\cdot 5\cdot 71$$:

- bỏ các số dư chẵn: còn $$355$$ tia;
- bỏ tiếp các bội của 5: còn $$284$$ tia;
- bỏ tiếp các bội của 71: còn $$280$$ tia.

Đúng bằng $$\varphi(710) = 710\,(1-\tfrac12)(1-\tfrac15)(1-\tfrac1{71}) = 1\cdot 4\cdot 70 = 280$$. Khi chỉ giữ số nguyên tố, vẫn còn đúng 280 tia đó. Với các số tới $$620\,000$$, mỗi tia chứa từ 163 đến 196 số nguyên tố.

---

## 4. Định lý Dirichlet

Hình vẽ cho thấy mỗi lớp $$a$$ với $$\gcd(a,m)=1$$ đều có số nguyên tố, ít nhất trong phạm vi đã vẽ. Định lý sau nói điều này đúng mãi mãi.

<div class="textbook-theorem" markdown="1">
**Định lý (Dirichlet, 1837).** Nếu $$\gcd(a,m)=1$$ thì có vô hạn số nguyên tố $$p \equiv a \pmod m$$. Hơn nữa (dạng định lượng, de la Vallée Poussin),

$$
\pi(x; m, a) \sim \frac{1}{\varphi(m)}\,\frac{x}{\ln x}, \qquad x\to\infty,
$$

trong đó $$\pi(x;m,a)$$ là số số nguyên tố $$p\le x$$ với $$p\equiv a \pmod m$$.
</div>

Chiều ngược lại thì dễ: nếu $$d=\gcd(a,m)>1$$ thì mọi số $$n\equiv a \pmod m$$ đều chia hết cho $$d$$, nên lớp đó có nhiều nhất một số nguyên tố (chính là $$d$$, nếu $$d$$ nguyên tố và $$d \equiv a$$).

**Minh hoạ 6 (các cánh chia đều).** Đếm số nguyên tố $$p\le 620\,000$$ trong 20 cánh của modulo 44: cánh ít nhất có 2506 số, cánh nhiều nhất có 2557 số, đều gần $$50\,612/20 \approx 2531$$. Đây là dạng định lượng của định lý Dirichlet nhìn thấy bằng mắt.

Chứng minh của Dirichlet dùng các hàm $$L$$: với mỗi đặc trưng $$\chi$$ modulo $$m$$, đặt $$L(s,\chi)=\sum_{n\ge1}\chi(n)n^{-s}$$. Bước khó nhất là chứng minh $$L(1,\chi)\neq 0$$ với mọi đặc trưng không tầm thường.

---

## 5. Liên hệ (gián tiếp) với giả thuyết Riemann mở rộng

Định lý Dirichlet nói các lớp chia đều **về lâu dài**. Nó không nói sai số nhỏ tới đâu. **Giả thuyết Riemann mở rộng (GRH)** nói mọi hàm $$L(s,\chi)$$ có các không điểm không tầm thường nằm trên đường $$\operatorname{Re}s=\tfrac12$$. Nếu GRH đúng thì

$$
\pi(x;m,a) = \frac{\operatorname{Li}(x)}{\varphi(m)} + O\big(\sqrt{x}\,\ln x\big),
$$

tức là độ lệch giữa các cột trong Minh hoạ 6 nhỏ cỡ $$\sqrt{x}\ln x$$.

Cần nói rõ hai điều. Thứ nhất, hình xoắn ốc **không** chứng minh và cũng không bác bỏ GRH; các cánh và các tia chỉ đến từ $$44/7$$, $$710/113$$ và hàm $$\varphi$$. Thứ hai, liên hệ chỉ nằm ở chỗ: GRH, nếu đúng, cho biết các tia được lấp đều tới mức nào.

---

## Video ngắn: xoắn ốc số nguyên tố, từ 6 cánh tới 280 tia

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#000;" src="{{ site.baseurl }}/public/videos/reels/prime-spirals-polar_vi.mp4"></video>
</div>

Video dài khoảng 3 phút 47 giây, có nhạc nền; thuyết minh tiếng Việt sẽ được thêm sau. Video đi từ 12 số nguyên tố đầu tiên, qua 6 cánh (mod 6), 44 cánh và 20 cánh còn số nguyên tố (mod 44), tới 710 tia của mọi số nguyên và 280 tia của số nguyên tố (mod 710), rồi đếm số nguyên tố trong từng cánh.

<small>Nhạc nền: "Healing" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. <a href="http://creativecommons.org/licenses/by/4.0/">http://creativecommons.org/licenses/by/4.0/</a></small>

---

## 6. Thí nghiệm

**A — Vẽ lại hình (20–30 phút).** Dùng numpy và matplotlib:

```python
import numpy as np, matplotlib.pyplot as plt
N = 620_000
s = np.ones(N + 1, bool); s[:2] = False
for i in range(2, int(N**0.5) + 1):
    if s[i]: s[i*i::i] = False
for R in (400, 20_000, N):
    n = np.arange(1, R + 1)
    p = n[s[1:R + 1]]
    plt.figure(figsize=(6, 6), facecolor="k")
    plt.scatter(p * np.cos(p), p * np.sin(p), s=0.3, c=p % 44, cmap="hsv")
    plt.axis("equal"); plt.axis("off"); plt.show()
```

**B — Tìm phân số khác (20 phút).** Các phân số liên tục của $$2\pi$$ là $$6, \tfrac{19}{3}, \tfrac{25}{4}, \tfrac{44}{7}, \tfrac{333}{53}, \tfrac{710}{113}, \dots$$ Thử vẽ ở các mức thu phóng khác nhau. Mức nào cho thấy cấu trúc modulo 25 hay modulo 333? Tại sao các mẫu số $$3,4,53$$ ít khi thấy rõ?

**C — Đếm theo lớp (15 phút).** Với $$m=44$$ và $$m=710$$, đếm $$\pi(x;m,a)$$ với $$x=10^4,10^5,6\cdot10^5$$. Tỉ lệ giữa cột cao nhất và thấp nhất thay đổi thế nào khi $$x$$ tăng?

---

## Hiểu lầm thường gặp

| Hiểu lầm | Thực tế |
|---|---|
| "Số nguyên tố có cấu trúc xoắn ốc." | Cấu trúc đến từ cách vẽ (góc $$n$$ radian) và từ $$44/7$$, $$710/113$$ gần $$2\pi$$. Vẽ mọi số nguyên cũng thấy cánh và tia. |
| "280 tia là một tính chất bí ẩn của số nguyên tố." | $$280=\varphi(710)$$: chỉ là số lớp đồng dư không chia hết cho 2, 5, 71. |
| "Hình này là bằng chứng cho giả thuyết Riemann." | Không. GRH chỉ liên quan tới độ đều giữa các lớp, không tới hình dạng cánh. |

---

## Tài liệu tham khảo

1. 3Blue1Brown, *Why do prime numbers make these spirals? (Dirichlet's theorem and pi approximations)*, 2019: [https://www.youtube.com/watch?v=EK32jo7i5LQ](https://www.youtube.com/watch?v=EK32jo7i5LQ).
2. Reel "Prime Numbers in Polar Coordinates" của matheorems (Facebook), nguồn gợi ý cho bài này.
3. T. M. Apostol, *Introduction to Analytic Number Theory*, Springer, chương 6–7 (hàm phi Euler, định lý Dirichlet).
4. H. Davenport, *Multiplicative Number Theory*, chương 1–4 và 20 (định lý Dirichlet, GRH và sai số trong cấp số cộng).
