---
layout: post
title: "04-16: Thặng dư bình phương và những đường cong ẩn giấu"
chapter: '04'
order: 16
lang: vi
categories: [chapter04]
---

<div class="textbook-objectives" markdown="1">
**Mục tiêu bài học**

- Hiểu cách mã hóa các lớp thặng dư bình phương modulo một số nguyên tố lẻ $$p$$ thành dãy nhị phân $$W_p \in \{R, N\}^{p-1}$$ và bài toán đếm số lần xuất hiện $$n_p(S)$$ của một mẫu độ dài $$l$$.
- Nắm được cầu nối cốt lõi biến tổng ký hiệu Legendre thành bài toán đếm điểm trên đường cong đại số $$y^2 = f(x)$$ trên trường hữu hạn $$\mathbb{F}_p$$ và định nghĩa **vết Frobenius** $$a_p$$.
- Hiểu vì sao với độ dài $$l = 4$$, đường cong chi phối có giống $$g = 5$$ nhưng Jacobian của nó lại tách hoàn toàn thành năm đường cong elliptic $$E_0, E_1, E_2, E_3, E_4$$ trong công trình năm 2026 của **Abdulkadyr Buchaev** và **Michael Tsfasman**.
- Phân biệt vai trò của đường cong elliptic ($$l \le 4$$), đường cong siêu elliptic giống $$2$$ ($$l = 5$$), và ý nghĩa của **giả thuyết Sato–Tate tổng quát** đối với phân phối giới hạn của sai số chuẩn hóa.
</div>

## 1. Bài toán mở đầu

Lấy một số nguyên tố lẻ $$p$$ và xét các số nguyên từ $$1$$ đến $$p - 1$$. Với mỗi số $$x$$, ta đánh dấu $$R$$ nếu $$x$$ là **thặng dư bình phương** modulo $$p$$ (tức tồn tại số nguyên $$y$$ sao cho $$y^2 \equiv x \pmod p$$), và đánh dấu $$N$$ nếu ngược lại. Ta thu được một xâu ký tự độ dài $$p - 1$$:

$$
W_p = \bigl(w_p(1), w_p(2), \dots, w_p(p-1)\bigr) \in \{R, N\}^{p-1}.
$$

Chẳng hạn với $$p = 13$$, các bình phương khác $$0$$ modulo $$13$$ là $$1, 3, 4, 9, 10, 12$$, nên

$$
W_{13} = \text{R N R R N N N N R R N R}.
$$

Nhìn thoáng qua, dãy $$R$$ và $$N$$ nhảy múa hoàn toàn ngẫu nhiên, chẳng khác nào kết quả tung một đồng xu cân bằng $$p - 1$$ lần. Nếu thực sự giống đồng xu, một mẫu độ dài $$l$$ bất kỳ — chẳng hạn bốn thặng dư bình phương liên tiếp $$\text{RRRR}$$ — sẽ xuất hiện xấp xỉ $$p / 2^l$$ lần, và độ lệch quanh giá trị trung bình này sẽ dao động một cách ngẫu nhiên.

**Câu hỏi:** Độ lệch của số lần xuất hiện $$n_p(S)$$ quanh $$p / 2^l$$ có thực sự là nhiễu ngẫu nhiên thuần túy hay không, hay ẩn sau nó là một cấu trúc hình học đại số cứng nhắc điều khiển từng dao động?

---

## 2. Trực giác, Video giải thích và Dòng chảy lịch sử

### Video giải thích chi tiết (3:17, Full HD 1080p)

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:860px;height:auto;aspect-ratio:16/9;border-radius:12px;background:#0b1020;" src="{{ site.baseurl }}/public/videos/reels/quadratic-residues-elliptic-curves_vi.mp4"></video>
</div>

Video dài 3 phút 17 giây (Full HD 1080p, thuyết minh tiếng Việt) trình bày trọn vẹn hành trình từ dãy ký hiệu Legendre trông như tung đồng xu đến bài toán đếm điểm trên đường cong đại số, lịch sử qua các cột mốc Aladov – Gauss – Jacobsthal, cơ chế tách Jacobian giống $$5$$ thành các đường cong elliptic của Buchaev và Tsfasman (2026), mở rộng sang độ dài $$5$$ và vai trò của giả thuyết Sato–Tate tổng quát.

### Từ đồng xu đến đường cong: các cột mốc lịch sử

Câu hỏi đếm số lần xuất hiện của một mẫu $$S \in \{R, N\}^l$$ đã kéo dài hơn hai thế kỷ và mỗi bước tăng độ dài $$l$$ lại mở ra một tầng sâu mới của số học:

- **Độ dài $$l = 1$$ (Fermat):** Trong các số $$1, \dots, p-1$$, số lượng $$R$$ và $$N$$ luôn bằng nhau và bằng $$(p-1)/2$$.
- **Độ dài $$l = 2$$ (Aladov, 1896):** Số cặp liên tiếp như $$\text{RR}, \text{RN}, \text{NR}, \text{NN}$$ có công thức đóng hoàn toàn sơ cấp, chỉ phụ thuộc vào $$p \bmod 4$$:

$$
n_p(\text{RR}) = \frac{p - 4 - \left(\frac{-1}{p}\right)}{4}, \qquad n_p(\text{RN}) = \frac{p - \left(\frac{-1}{p}\right)}{4}, \qquad n_p(\text{NN}) = n_p(\text{NR}) = \frac{p - 2 + \left(\frac{-1}{p}\right)}{4}.
$$

- **Độ dài $$l = 3$$ (Gauss 1814 & Jacobsthal 1906):** Khi $$p \equiv 3 \pmod 4$$, mọi mẫu độ dài $$3$$ vẫn chỉ phụ thuộc sơ cấp vào $$p \bmod 8$$. Nhưng khi $$p \equiv 1 \pmod 4$$, xuất hiện một số hạng dao động bậc $$\sqrt{p}$$ mà Jacobsthal (1906) biểu diễn qua phân tích $$p = a^2 + b^2$$ (với $$a$$ lẻ) — tiếp nối mục ghi cuối cùng nổi tiếng trong nhật ký toán học của Gauss năm 1814. Dưới lăng kính hiện đại, số hạng dao động đó chính là **vết Frobenius** của đường cong elliptic $$E_0: y^2 = x(x+1)(x+2)$$.
- **Độ dài $$l = 4$$ cho mẫu $$\text{RRRR}$$ (Kiritchenko–Tsfasman–Vlăduţ–Zakharevich):** Nhóm tác giả chỉ ra rằng mẫu $$\text{RRRR}$$ gắn với một đường cong đại số có giống $$5$$, nhưng nhờ đối xứng đặc biệt nên Jacobian của nó tách thành các đường cong elliptic.
- **Tất cả 16 mẫu độ dài $$4$$ và 32 mẫu độ dài $$5$$ (Buchaev & Tsfasman, 2026):** Trong bản thảo trên arXiv ([arXiv:2607.17418](https://arxiv.org/abs/2607.17418), cập nhật tháng 12/2026, chưa qua bình duyệt), Abdulkadyr Buchaev và Michael Tsfasman (MIPT, Moskva) mở rộng phương pháp hình học đại số để đưa ra công thức tường minh cho **toàn bộ 16 mẫu độ dài 4** và **toàn bộ 32 mẫu độ dài 5**, đồng thời mô tả phân phối giới hạn của sai số chuẩn hóa cho $$l = 4$$ thông qua giả thuyết Sato–Tate tổng quát.

---

## 3. Định nghĩa và Kết quả chính

### 3.1. Ký hiệu Legendre, hàm chỉ thị và vết Frobenius

<div class="textbook-definition" markdown="1">
**Định nghĩa (Ký hiệu Legendre và số đếm mẫu).** Với số nguyên tố lẻ $$p$$ và số nguyên $$a$$, **ký hiệu Legendre** $$\left(\frac{a}{p}\right)$$ nhận giá trị $$+1$$ nếu $$a \not\equiv 0 \pmod p$$ là thặng dư bình phương modulo $$p$$, $$-1$$ nếu $$a$$ không là thặng dư bình phương, và $$0$$ nếu $$p \mid a$$.

Với một mẫu $$S = s_1 s_2 \cdots s_l \in \{R, N\}^l$$, đặt

$$
n_p(S) = \#\bigl\{1 \le x \le p - l : \bigl(w_p(x), w_p(x+1), \dots, w_p(x+l-1)\bigr) = S\bigr\}.
$$
</div>

Để đếm $$n_p(S)$$, ta gắn mỗi ký tự $$s_i$$ với dấu $$\sigma_i = +1$$ nếu $$s_i = R$$ và $$\sigma_i = -1$$ nếu $$s_i = N$$. Với $$1 \le x \le p - l$$, tích sau đây bằng đúng $$1$$ khi cửa sổ bắt đầu tại $$x$$ khớp với $$S$$, và bằng $$0$$ trong mọi trường hợp còn lại:

$$
I_S(x) = \prod_{i=1}^{l} \frac{1}{2}\left(1 + \sigma_i \left(\frac{x + i - 1}{p}\right)\right).
$$

Khai triển tích trên theo mọi tập con khác rỗng $$T \subseteq \{1, \dots, l\}$$, ta tách được số đếm $$n_p(S)$$ thành số hạng chính $$p/2^l$$ cộng với một tổ hợp tuyến tính của các **tổng ký hiệu Legendre**:

$$
\sum_{x \in \mathbb{F}_p} \left(\frac{\prod_{i \in T} (x + i - 1)}{p}\right).
$$

Mỗi tổng như vậy lại chính là số điểm (trừ đi $$p$$) của đường cong afin

$$
C_{S,T}^a : y^2 = f_{S,T}(x) = \prod_{i \in T} \varepsilon_i (x + i - 1)
$$

trên trường hữu hạn $$\mathbb{F}_p$$ (trong đó $$\varepsilon_i$$ là một phần tử cố định thuộc lớp $$R$$ hoặc $$N$$ tương ứng với $$s_i$$).

<div class="textbook-definition" markdown="1">
**Định nghĩa (Giống của đường cong và vết Frobenius).** Gọi $$C_{S,T}$$ là đóng xạ ảnh trơn của $$C_{S,T}^a$$ và đặt $$t = \lvert T \rvert$$. Khi đó giống của $$C_{S,T}$$ là

$$
g(C_{S,T}) = \left\lfloor \frac{t - 1}{2} \right\rfloor.
$$

**Vết Frobenius** của đường cong $$C$$ trên $$\mathbb{F}_p$$ được định nghĩa bởi

$$
a_p(C) = p + 1 - \#C(\mathbb{F}_p).
$$
</div>

Từ công thức giống $$g = \lfloor (t-1)/2 \rfloor$$, ta thấy ngay ba chế độ hình học khác nhau:

- Khi $$t \le 2$$: $$g = 0$$ (đường cong hữu tỷ), nên $$a_p(C_{S,T}) = 0$$ — đó là lý do công thức Aladov ($$l = 2$$) không có số hạng dao động nào.
- Khi $$t = 3$$ hoặc $$t = 4$$: $$g = 1$$ (đường cong **elliptic**), dao động có bậc $$\sqrt{p}$$ theo chặn Hasse $$\lvert a_p(E) \rvert \le 2\sqrt{p}$$.
- Khi $$t \ge 5$$: $$g \ge 2$$ (đường cong **siêu elliptic**), lần đầu xuất hiện ở độ dài $$l = 5$$.

### 3.2. Định lý Buchaev–Tsfasman (2026) cho độ dài $$l = 4$$

Với $$l = 4$$, mọi tập con $$T \subseteq \{1, 2, 3, 4\}$$ có kích thước $$t \ge 3$$ tương ứng với đúng **năm đường cong elliptic** (xác định trên $$\mathbb{Q}$$):

$$
\begin{aligned}
E_0 &: y^2 = x(x+1)(x+2), & E_1 &: y^2 = x(x+1)(x+3), \\
E_2 &: y^2 = x(x+2)(x+3), & E_3 &: y^2 = (x+1)(x+2)(x+3), \\
E_4 &: y^2 = x(x+1)(x+2)(x+3).
\end{aligned}
$$

Điều kỳ diệu là thay vì năm đại lượng độc lập, đối xứng hình học thu gọn chúng xuống chỉ còn tối đa **ba vết Frobenius** $$a_0(p), a_1(p), a_4(p)$$:

1. $$E_0 \cong E_3$$ trên $$\mathbb{Q}$$ (qua phép tịnh tiến $$x \mapsto x + 1$$), nên $$a_0(p) = a_3(p)$$ với mọi $$p$$.
2. Khi $$p \equiv 3 \pmod 4$$, $$E_0$$ đẳng cấu với chính xoắn bậc hai (quadratic twist) của nó, suy ra $$a_0(p) = 0$$.
3. Qua phép biến đổi $$x \mapsto -x - 3$$, ta thấy $$E_1 \cong E_2$$ trên $$\mathbb{F}_p$$ nếu $$p \equiv 1 \pmod 4$$ (tức $$a_1(p) = a_2(p)$$), còn nếu $$p \equiv 3 \pmod 4$$ thì $$E_1$$ là xoắn bậc hai của $$E_2$$ (tức $$a_2(p) = -a_1(p)$$).

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Buchaev & Tsfasman, 2026).** Với mọi số nguyên tố $$p \ge 5$$ và mọi mẫu $$S \in \{R, N\}^4$$, số lần xuất hiện $$n_p(S)$$ được chi phối bởi một đường cong đại số $$C_S$$ có giống $$5$$ mà Jacobian của nó tách thành các đường cong elliptic $$E_0, E_1, E_2, E_3, E_4$$. Cụ thể, tồn tại một tổ hợp tuyến tính nguyên $$A_{S,r}(p)$$ của $$a_0(p), a_1(p), a_4(p)$$ (phụ thuộc vào $$r \in \{1, 3\}$$ với $$p \equiv r \pmod 4$$) và một số hạng biên bị chặn $$c_{p,S}(4)$$ (chỉ phụ thuộc vào $$p \bmod 24$$) sao cho

$$
n_p(S) = \frac{p}{16} - \frac{A_{S,r}(p)}{16} + c_{p,S}(4).
$$

Hơn nữa, nếu $$\kappa_{S,r}$$ là tổng giá trị tuyệt đối các hệ số của $$a_0, a_1, a_4$$ trong $$A_{S,r}(p)$$, thì theo chặn Hasse–Weil:

$$
\left\lvert n_p(S) - \frac{p}{16} \right\rvert \le \frac{\kappa_{S,r}}{8}\sqrt{p} + \frac{39}{16} \le \frac{5}{8}\sqrt{p} + \frac{39}{16}.
$$
</div>

Bảng dưới đây trích biểu thức chính xác của $$A_{S,r}(p)$$ từ Định lý 1 của Buchaev & Tsfasman (2026) cho một số mẫu tiêu biểu trong tổng số 16 mẫu độ dài $$4$$:

| Mẫu $$S$$ | $$A_{S,1}(p)$$ khi $$p \equiv 1 \pmod 4$$ | $$A_{S,3}(p)$$ khi $$p \equiv 3 \pmod 4$$ |
| :--- | :--- | :--- |
| $$\text{RRRR}$$ | $$2a_0 + 2a_1 + a_4$$ | $$a_4$$ |
| $$\text{NNNN}$$ | $$-2a_0 - 2a_1 + a_4$$ | $$a_4$$ |
| $$\text{NRRR}, \text{RRRN}$$ | $$-2a_1 - a_4$$ | $$-a_4$$ |
| $$\text{RNNR}$$ | $$2a_0 - 2a_1 + a_4$$ | $$a_4$$ |
| $$\text{RNRN}$$ | $$a_4$$ | $$2a_1 + a_4$$ |
| $$\text{NNRR}$$ | $$a_4$$ | $$2a_1 + a_4$$ |
| $$\text{RRNN}$$ | $$a_4$$ | $$-2a_1 + a_4$$ |

### 3.3. Độ dài $$l = 5$$ và Giả thuyết Sato–Tate tổng quát

Khi chuyển sang độ dài $$l = 5$$ (cả 32 mẫu trong $$\{R, N\}^5$$), ngoài các đường cong elliptic bậc $$3$$ và bậc $$4$$ mới (chẳng hạn $$E_5: y^2 = x(x+1)(x+4)$$ hay $$E_6: y^2 = x(x+2)(x+4)$$), lần đầu tiên xuất hiện một **đường cong siêu elliptic giống $$2$$** ứng với tập con toàn phần $$T = \{1, 2, 3, 4, 5\}$$:

$$
H : y^2 = x(x+1)(x+2)(x+3)(x+4),
$$

có thể viết đối xứng lại thành $$y^2 = (x-2)(x-1)x(x+1)(x+2)$$. Sự hiện diện của vết Frobenius của đường cong giống $$2$$ này làm cho công thức cho cả 32 mẫu độ dài $$5$$ vẫn hoàn toàn tường minh nhưng phong phú hơn hẳn về mặt hình học số học.

Về mặt thống kê, với độ dài $$l = 4$$, khi chuẩn hóa sai số thành

$$
\Delta_p(S) = \frac{n_p(S) - p/16}{\sqrt{p}},
$$

Buchaev và Tsfasman sử dụng **giả thuyết Sato–Tate tổng quát (GST)** để mô tả phân phối giới hạn của $$\Delta_p(S)$$ khi $$p \to \infty$$. Do đường cong $$E_0$$ có phép nhân phức (CM) còn $$E_1$$ và $$E_4$$ không có CM (và có các quan hệ đẳng cấu/xoắn khác nhau tùy theo $$p \bmod 4$$), hình dạng phân phối giới hạn phụ thuộc mạnh vào từng mẫu $$S$$: có những trường hợp đã được chứng minh vô điều kiện nhờ định lý Sato–Tate cho một đường cong elliptic đơn lẻ, trong khi **bốn trường hợp ở độ dài 4** vẫn phụ thuộc vào giả thuyết Sato–Tate tổng quát (cho tích của nhiều đường cong elliptic không đẳng sinh).

---

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Kiểm chứng trực tiếp với $$p = 13$$ và $$p = 19$$).**

1. **Với $$p = 13 \equiv 1 \pmod 4$$:**
   - Ta có $$W_{13} = \text{R N R R N N N N R R N R}$$.
   - Đếm trực tiếp: $$n_{13}(\text{RRRR}) = 0$$, $$n_{13}(\text{NNNN}) = 1$$, $$n_{13}(\text{RNRN}) = 0$$.
   - Đếm điểm trên $$\mathbb{F}_{13}$$ cho năm đường cong elliptic thu được các vết Frobenius:
     $$a_0(13) = a_3(13) = 6, \qquad a_1(13) = a_2(13) = -2, \qquad a_4(13) = -2.$$
   - Ta kiểm chứng được $$a_0 = a_3$$ và $$a_1 = a_2$$ đúng như lý thuyết cho $$p \equiv 1 \pmod 4$$. Với mẫu $$\text{RRRR}$$:
     $$A_{\text{RRRR}, 1}(13) = 2(6) + 2(-2) + (-2) = 6, \qquad \frac{13 - 6}{16} = \frac{7}{16}.$$
     Cùng với số hạng biên $$c_{13, \text{RRRR}}(4) = -\frac{7}{16}$$, ta thu được $$n_{13}(\text{RRRR}) = \frac{7}{16} - \frac{7}{16} = 0$$.

2. **Với $$p = 19 \equiv 3 \pmod 4$$:**
   - Ta có $$W_{19} = \text{R N N R R R R N R N R N N N N R R N}$$.
   - Đếm trực tiếp: $$n_{19}(\text{RRRR}) = 1$$, $$n_{19}(\text{NNNN}) = 1$$, $$n_{19}(\text{RNRN}) = 2$$.
   - Các vết Frobenius là:
     $$a_0(19) = a_3(19) = 0, \qquad a_1(19) = -4, \qquad a_2(19) = +4, \qquad a_4(19) = -4.$$
   - Đúng như tiên đoán cho $$p \equiv 3 \pmod 4$$: $$a_0 = 0$$ và $$a_2 = -a_1$$. Hơn nữa $$A_{\text{RRRR}, 3}(19) = a_4(19) = -4$$, nên
     $$\frac{19 - (-4)}{16} - \frac{7}{16} = \frac{23 - 7}{16} = 1 = n_{19}(\text{RRRR}).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dự báo chính xác độ lệch tại $$p = 101$$).**

Với $$p = 101 \equiv 1 \pmod 4$$, giá trị kỳ vọng "tung đồng xu" cho mỗi mẫu độ dài $$4$$ là $$101/16 = 6{,}3125$$. Nhưng khi đếm thực tế, ta lại thấy $$n_{101}(\text{RRRR}) = 8$$ còn $$n_{101}(\text{NNNN}) = 6$$.

Tính ba vết Frobenius trên $$\mathbb{F}_{101}$$ cho kết quả:

$$
a_0(101) = -2, \qquad a_1(101) = -6, \qquad a_4(101) = -18.
$$

Áp dụng Định lý 1 với $$c_{101}(4) = -\frac{7}{16}$$:

- Cho $$\text{RRRR}$$: $$A_{\text{RRRR}, 1}(101) = 2(-2) + 2(-6) + (-18) = -34$$, nên

$$
n_{101}(\text{RRRR}) = \frac{101 - (-34)}{16} - \frac{7}{16} = \frac{128}{16} = 8.
$$

- Cho $$\text{NNNN}$$: $$A_{\text{NNNN}, 1}(101) = -2(-2) - 2(-6) + (-18) = -2$$, nên

$$
n_{101}(\text{NNNN}) = \frac{101 - (-2)}{16} - \frac{7}{16} = \frac{96}{16} = 6.
$$

Toàn bộ sự chênh lệch tưởng như ngẫu nhiên giữa $$8$$ và $$6$$ được giải thích chính xác từng đơn vị bởi ba vết Frobenius!
</div>

---

## 5. Ứng dụng và Ý nghĩa trong Toán học hiện đại

- **Cầu nối số học – hình học đại số:** Bài toán thặng dư bình phương là ví dụ trực quan bậc nhất cho triết lý xuyên suốt của toán học hiện đại (từ Weil, Deligne đến [Chương trình Langlands]({{ site.baseurl }}/contents/vi/chapter02/02_02_Langlands_Program/)): những bài toán tổ hợp sơ cấp nhất về số nguyên tố lại được điều khiển bởi đối đồng điều và vết Frobenius của các đa tạp đại số.
- **Đánh giá tính giả ngẫu nhiên (pseudorandomness):** Dãy ký hiệu Legendre là một trong những nguồn sinh bit giả ngẫu nhiên cổ điển (Legendre PRF), được dùng trong lý thuyết mã hóa và mật mã học đối xứng hiện đại. Các chặn tường minh kiểu Hasse–Weil như Hệ quả 1 của Buchaev–Tsfasman cung cấp đảm bảo định lượng chặt về độ đồng đều của các khối bit liên tiếp độ dài $$4$$ và $$5$$.
- **Kiểm chứng thực nghiệm cho giả thuyết Sato–Tate tổng quát:** Các mẫu độ dài $$4$$ cung cấp một "phòng thí nghiệm" cụ thể, dễ tính toán trên máy tính cho phân phối đồng thời của vết Frobenius trên tích các đường cong elliptic.

---

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài 1.** Lập dãy ký hiệu Legendre $$W_{17}$$ cho $$p = 17$$ và đếm trực tiếp $$n_{17}(\text{RR})$$, $$n_{17}(\text{RN})$$, $$n_{17}(\text{NR})$$, $$n_{17}(\text{NN})$$. Kiểm chứng lại bằng công thức Aladov.

<details markdown="1">
<summary>Lời giải</summary>

Các bình phương khác $$0$$ modulo $$17$$ là $$1, 2, 4, 8, 9, 13, 15, 16$$, nên

$$
W_{17} = \text{R R N R N N N R R N N N R N R R}.
$$

Đếm trực tiếp các cặp liên tiếp cho $$n_{17}(\text{RR}) = 3$$, $$n_{17}(\text{RN}) = 4$$, $$n_{17}(\text{NR}) = 4$$, $$n_{17}(\text{NN}) = 4$$.

Vì $$17 \equiv 1 \pmod 4$$ nên $$\left(\frac{-1}{17}\right) = +1$$. Công thức Aladov cho:

$$
n_{17}(\text{RR}) = \frac{17 - 4 - 1}{4} = 3, \qquad n_{17}(\text{RN}) = \frac{17 - 1}{4} = 4, \qquad n_{17}(\text{NN}) = n_{17}(\text{NR}) = \frac{17 - 2 + 1}{4} = 4.
$$
</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Dựa vào công thức giống $$g = \lfloor (t-1)/2 \rfloor$$ của đường cong $$y^2 = \prod_{i \in T}(x + i - 1)$$ với $$t = \lvert T \rvert$$, hãy giải thích vì sao:
1. Công thức Aladov ($$l = 2$$) không có số hạng dao động bậc $$\sqrt{p}$$.
2. Đường cong siêu elliptic giống $$g \ge 2$$ chỉ bắt đầu xuất hiện từ độ dài $$l = 5$$.

<details markdown="1">
<summary>Lời giải</summary>

1. Khi $$l = 2$$, mọi tập con $$T \subseteq \{1, 2\}$$ đều có $$t = \lvert T \rvert \le 2$$, nên $$g = \lfloor (t-1)/2 \rfloor = 0$$. Mọi đường cong đều là đường cong hữu tỷ, có vết Frobenius $$a_p = 0$$, do đó không sinh ra dao động bậc $$\sqrt{p}$$.
2. Để $$g = \lfloor (t-1)/2 \rfloor \ge 2$$, ta cần $$(t-1)/2 \ge 2 \iff t \ge 5$$. Vì $$t \le l$$, điều này chỉ xảy ra lần đầu tiên khi $$l = 5$$ (ứng với tập con toàn phần $$T = \{1, 2, 3, 4, 5\}$$).
</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Chứng minh rằng với mọi số nguyên tố lẻ $$p$$, hai đường cong elliptic $$E_0: y^2 = x(x+1)(x+2)$$ và $$E_3: y^2 = (x+1)(x+2)(x+3)$$ luôn có cùng vết Frobenius $$a_0(p) = a_3(p)$$, còn khi $$p \equiv 3 \pmod 4$$ thì $$a_0(p) = 0$$.

<details markdown="1">
<summary>Lời giải</summary>

- Đặt $$u = x + 1$$. Phép đổi biến song ánh trên $$\mathbb{F}_p$$ biến phương trình $$E_3: y^2 = (x+1)(x+2)(x+3)$$ thành $$y^2 = u(u+1)(u+2)$$, chính là $$E_0$$. Do đó $$\#E_0(\mathbb{F}_p) = \#E_3(\mathbb{F}_p)$$ và $$a_0(p) = a_3(p)$$.
- Với $$E_0$$, đặt $$x = t - 1$$ thì phương trình trở thành $$y^2 = t(t^2 - 1)$$. Đặt $$f(t) = t(t^2 - 1)$$; đây là hàm lẻ: $$f(-t) = -f(t)$$. Khi $$p \equiv 3 \pmod 4$$, $$\left(\frac{-1}{p}\right) = -1$$, nên với mọi $$t \in \mathbb{F}_p$$:
  $$\left(\frac{f(-t)}{p}\right) = \left(\frac{-1}{p}\right)\left(\frac{f(t)}{p}\right) = -\left(\frac{f(t)}{p}\right).$$
  Khi cộng trên toàn bộ $$t \in \mathbb{F}_p$$, từng cặp $$t$$ và $$-t$$ triệt tiêu nhau hoàn toàn (và tại $$t = 0$$ thì $$f(0) = 0$$), nên $$a_0(p) = -\sum_{t \in \mathbb{F}_p} \left(\frac{f(t)}{p}\right) = 0$$.
</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Vì sao khi $$p \equiv 3 \pmod 4$$, số đếm $$n_p(\text{RRRR})$$ và $$n_p(\text{NNNN})$$ trong Bảng Định lý 1 chỉ phụ thuộc vào một vết Frobenius duy nhất là $$a_4(p)$$, trong khi khi $$p \equiv 1 \pmod 4$$ lại phụ thuộc vào cả $$a_0(p), a_1(p), a_4(p)$$? Điều này có ý nghĩa gì đối với độ lớn cực đại của dao động $$\lvert n_p(\text{RRRR}) - p/16 \rvert$$?

<details markdown="1">
<summary>Lời giải</summary>

Khi $$p \equiv 3 \pmod 4$$, ta có hai sự triệt tiêu đồng thời: $$a_0(p) = a_3(p) = 0$$ và $$a_1(p) + a_2(p) = 0$$ (vì $$E_1$$ và $$E_2$$ là xoắn bậc hai của nhau). Trong khai triển của $$n_p(\text{RRRR})$$ và $$n_p(\text{NNNN})$$, các số hạng ứng với $$E_0, E_3$$ bằng $$0$$, còn cặp $$E_1, E_2$$ triệt tiêu nhau, chỉ để lại duy nhất $$a_4(p)$$.

Do đó, với $$p \equiv 3 \pmod 4$$ thì $$\kappa_{\text{RRRR}, 3} = 1$$ (chặn dao động chính là $$\frac{1}{8}\sqrt{p}$$), nhỏ hơn năm lần so với trường hợp $$p \equiv 1 \pmod 4$$ có $$\kappa_{\text{RRRR}, 1} = 2 + 2 + 1 = 5$$ (chặn dao động chính lên đến $$\frac{5}{8}\sqrt{p}$$).
</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Viết một đoạn mã Python ngắn để tính $$n_p(\text{RRRR})$$ và $$\Delta_p(\text{RRRR}) = \bigl(n_p(\text{RRRR}) - p/16\bigr)/\sqrt{p}$$ cho tất cả các số nguyên tố $$5 \le p \le 20\,000$$, vẽ biểu đồ tần suất riêng cho hai họ $$p \equiv 1 \pmod 4$$ và $$p \equiv 3 \pmod 4$$. So sánh độ rộng hai phân phối bạn thu được với nhận xét ở Bài 4 và thảo luận xem hình dạng phân phối cho $$p \equiv 3 \pmod 4$$ có gợi nhắc đến quy luật bán nguyệt Sato–Tate hay không.

---

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Dãy ký hiệu Legendre $$W_p \in \{R, N\}^{p-1}$$ trông giống tung đồng xu, nhưng số lần xuất hiện $$n_p(S)$$ của mọi mẫu độ dài $$l$$ được quy về tổng ký hiệu Legendre và từ đó về bài toán **đếm điểm trên các đường cong đại số** trên $$\mathbb{F}_p$$.
- Với $$l = 2$$ (Aladov), mọi đường cong đều có giống $$0$$ nên không có dao động $$\sqrt{p}$$. Với $$l = 3$$ (Gauss 1814, Jacobsthal 1906), xuất hiện đường cong elliptic $$E_0: y^2 = x(x+1)(x+2)$$.
- Công trình năm 2026 của **Abdulkadyr Buchaev** và **Michael Tsfasman** ([arXiv:2607.17418](https://arxiv.org/abs/2607.17418), bản thảo chưa bình duyệt) đưa ra công thức tường minh cho **cả 16 mẫu độ dài 4** và **cả 32 mẫu độ dài 5**: với $$l = 4$$, đường cong giống $$5$$ có Jacobian tách hoàn toàn thành năm đường cong elliptic $$E_0, \dots, E_4$$ (rút gọn còn tối đa ba vết Frobenius $$a_0, a_1, a_4$$); với $$l = 5$$, xuất hiện thêm đường cong siêu elliptic giống $$2$$.
- Phân phối giới hạn của sai số chuẩn hóa cho $$l = 4$$ được mô tả qua **giả thuyết Sato–Tate tổng quát**, trong đó bốn trường hợp độ dài $$4$$ vẫn phụ thuộc giả thuyết này.
</div>

---

## Tài liệu tham khảo

- A. Buchaev, M. Tsfasman, *Quadratic residue patterns of length 4 and 5*, arXiv preprint (2026, bản thảo chưa qua bình duyệt): [arXiv:2607.17418](https://arxiv.org/abs/2607.17418).
- The Primary, *Hidden geometric curves dictate how squares align along prime number lines* (27/12/2026): [theprimary.com](https://theprimary.com/science/2026-12-27/elliptic-curves-quadratic-residues-primes).
- V. Kiritchenko, M. Tsfasman, S. Vlăduţ, I. Zakharevich, *Quadratic residue patterns, algebraic curves and a K3 surface*, Indagationes Mathematicae.
- E. Jacobsthal, *Über die Darstellung der Primzahlen der Form $$4n + 1$$ als Summe zweier Quadrate*, Journal für die reine und angewandte Mathematik 132 (1907), 238–245.

### Bài viết liên quan

- [04-15: Định lý Vòng Cực Bắc]({{ site.baseurl }}/contents/vi/chapter04/04_15_Arctic_Circle/)
- [01-04: Giả thuyết Birch và Swinnerton-Dyer]({{ site.baseurl }}/contents/vi/chapter01/01_04_Birch_Swinnerton_Dyer/)
- [02-18: Deligne và các Giả thuyết Weil]({{ site.baseurl }}/contents/vi/chapter02/02_18_Deligne_Weil/)
- [07-05: Ngẫu nhiên và Trật tự]({{ site.baseurl }}/contents/vi/chapter07/07_05_Explore_Randomness_Order/)
