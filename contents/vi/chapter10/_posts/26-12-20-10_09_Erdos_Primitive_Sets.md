---
layout: post
title: "10-09: Các bài toán của Paul Erdős về tập nguyên thủy"
chapter: '10'
order: 10
lang: vi
categories: [chapter10]
---
Một [số nguyên tố]({{ site.baseurl }}/contents/vi/chapter05/05_02_Euclid_Infinite_Primes/) không chia hết cho số nguyên tố nào khác. Mở rộng tính chất này từ một số sang một tập hợp, ta được khái niệm **tập nguyên thủy**: một tập các số nguyên mà không phần tử nào chia hết một phần tử khác. Paul Erdős nghiên cứu các tập này từ năm 1935 và đặt ra nhiều câu hỏi về độ lớn của chúng. Hai câu hỏi tiêu biểu là giả thuyết tập nguyên thủy, được [Jared Duker Lichtman chứng minh năm 2022](https://arxiv.org/abs/2202.02384), và bài toán [Erdős 1196](https://www.erdosproblems.com/1196) về các tập nguyên thủy gồm toàn số lớn, được giải vào tháng 4/2026 và được nhắc tới trong bài [Năm 2026, năm toán học thay đổi]({{ site.baseurl }}/contents/vi/chapter10/10_08_Year_Mathematics_Changed/). Bài viết trình bày định nghĩa, các kết quả cổ điển và hai bài toán này cùng ý tưởng chứng minh.

---

## 1. Tập nguyên thủy

<div class="textbook-definition" markdown="1">
**Định nghĩa (Tập nguyên thủy).** Một tập $$A$$ gồm các số nguyên lớn hơn $$1$$ được gọi là **tập nguyên thủy** nếu với mọi $$a, b \in A$$ phân biệt, $$a$$ không chia hết $$b$$ và $$b$$ không chia hết $$a$$.
</div>

Theo ngôn ngữ thứ tự, quan hệ chia hết là một thứ tự bộ phận trên tập các số nguyên dương, và tập nguyên thủy chính là một **phản chuỗi** (antichain) của thứ tự này: một tập mà không hai phần tử nào so sánh được với nhau.

<div class="textbook-example" markdown="1">
**Ví dụ.**

- Tập $$\mathcal{P}$$ các số nguyên tố là tập nguyên thủy.
- Với mỗi $$k \ge 1$$, tập $$\mathbb{N}_k$$ gồm các số có đúng $$k$$ thừa số nguyên tố (kể cả bội) là tập nguyên thủy, vì nếu $$a$$ chia hết $$b$$ và $$a \ne b$$ thì $$b$$ có nhiều thừa số nguyên tố hơn $$a$$.
- Với mọi $$x \ge 1$$, tập các số nguyên trong khoảng $$(x, 2x]$$ là tập nguyên thủy, vì nếu $$a < b$$ và $$a$$ chia hết $$b$$ thì $$b \ge 2a > 2x$$.
- Tập các số hoàn hảo chẵn là tập nguyên thủy (mọi số hoàn hảo chẵn có dạng $$2^{p-1}(2^p - 1)$$ với $$2^p - 1$$ nguyên tố nên không số nào chia hết số kia; sự tồn tại của số hoàn hảo lẻ hiện vẫn còn mở).
- Tập $$\{4, 6, 9, 10, 15, 25\}$$ là tập nguyên thủy, còn $$\{4, 6, 12, 18\}$$ không phải, vì $$4 \mid 12$$ và $$6 \mid 12$$.
</div>

![Biểu đồ quan hệ chia hết: một tập nguyên thủy và một tập không nguyên thủy]({{ site.baseurl }}/img/chapter_img/primitive_hasse_vi.svg)

*Hình 1. Một phần của thứ tự chia hết. (a) Tập $$A = \{4, 6, 9, 10, 15, 25\}$$ là nguyên thủy. (b) Tập $$B = \{4, 6, 12, 18\}$$ không nguyên thủy vì chứa các cặp $$4 \mid 12$$, $$6 \mid 12$$ và $$6 \mid 18$$.*

Nguồn gốc của khái niệm nằm ở việc nghiên cứu số phong phú. Davenport chứng minh rằng tập các số phong phú có mật độ tiệm cận dương; Erdős sau đó tìm được một chứng minh sơ cấp dùng các số phong phú nguyên thủy, tức các số phong phú không có ước thực sự nào là số phong phú. Các lập luận này dẫn tới việc định nghĩa tập nguyên thủy và nghiên cứu chúng như một đối tượng riêng.

---

## 2. Mật độ của tập nguyên thủy

<div class="textbook-definition" markdown="1">
**Mật độ tiệm cận.** Với $$S \subset \mathbb{N}$$, mật độ tiệm cận trên và dưới của $$S$$ là

$$
\overline{d}(S) = \limsup_{x \to \infty} \frac{|S \cap [1, x]|}{x}, \qquad \underline{d}(S) = \liminf_{x \to \infty} \frac{|S \cap [1, x]|}{x}.
$$
</div>

Các khoảng $$(x, 2x]$$ cho thấy một tập nguyên thủy hữu hạn có thể chiếm một nửa số nguyên trong $$[1, 2x]$$. Năm 1934, [Besicovitch](https://doi.org/10.1007/BF01448032) chứng minh rằng có những tập nguyên thủy vô hạn có mật độ tiệm cận trên lớn tùy ý, gần $$1/2$$. Ngược lại, năm 1935, [Behrend](https://doi.org/10.1112/jlms/s1-10.37.42) và [Erdős](https://www.renyi.hu/~p_erdos/1935-04.pdf) chứng minh rằng mật độ tiệm cận dưới của mọi tập nguyên thủy bằng $$0$$. Như vậy mật độ của một tập nguyên thủy có thể dao động giữa các giá trị gần $$1/2$$ và các giá trị gần $$0$$.

<div class="textbook-theorem" markdown="1">
**Định lý (Erdős, 1935).** Với mọi tập nguyên thủy $$A$$, chuỗi sau hội tụ, và tổng của nó bị chặn đều theo $$A$$:

$$
f(A) := \sum_{a \in A} \frac{1}{a \log a} \;<\; \infty.
$$
</div>

Vì $$\sum_n \frac{1}{n \log n}$$ phân kỳ, sự hội tụ của $$f(A)$$ cho thấy tập nguyên thủy thưa theo nghĩa trung bình logarit. Đại lượng $$f(A)$$ đo độ lớn của tập nguyên thủy một cách phù hợp hơn mật độ tiệm cận: nó gán cho các số lớn trọng số nhỏ hơn, và hữu hạn với mọi tập nguyên thủy.

---

## 3. Giả thuyết tập nguyên thủy của Erdős

Khi đã biết $$f(A)$$ bị chặn đều, câu hỏi tự nhiên là giá trị lớn nhất bằng bao nhiêu và đạt được ở tập nào. Erdős dự đoán rằng tập các số nguyên tố là tập nguyên thủy lớn nhất theo nghĩa này.

<div class="textbook-statement" markdown="1">
**Giả thuyết tập nguyên thủy của Erdős ([bài toán Erdős 164](https://www.erdosproblems.com/164)).** Với mọi tập nguyên thủy $$A$$,

$$
f(A) \;\le\; f(\mathcal{P}) = \sum_{p} \frac{1}{p \log p} \approx 1{,}6366.
$$
</div>

Giá trị $$f(\mathcal{P})$$ được tính gần đúng bởi Cohen; các chữ số đầu được ghi trong [OEIS A137245](https://oeis.org/A137245). Các kết quả từng phần trước khi giả thuyết được giải:

- Năm 1993, Erdős và Zhang chứng minh $$f(A) < 1{,}84$$ cho mọi tập nguyên thủy $$A$$.
- Năm 2019, Lichtman và Pomerance cải thiện thành $$f(A) < e^{\gamma} \approx 1{,}781$$, với $$\gamma$$ là hằng số Euler–Mascheroni.

Một cách tiếp cận là tách $$A$$ theo thừa số nguyên tố nhỏ nhất. Với mỗi số nguyên tố $$p$$, đặt $$A_p$$ là tập các phần tử của $$A$$ có thừa số nguyên tố nhỏ nhất bằng $$p$$. Số nguyên tố $$p$$ được gọi là **Erdős-mạnh** nếu $$f(A_p) \le f(\{p\})$$ với mọi tập nguyên thủy $$A$$. Nếu mọi số nguyên tố đều Erdős-mạnh thì giả thuyết đúng. Điều kiện đủ

$$
e^{\gamma} \prod_{q < p} \left(1 - \frac{1}{q}\right) \le \frac{1}{\log p}
$$

đúng với mọi số nguyên tố lẻ trong $$10^8$$ số nguyên tố lẻ đầu tiên, nhưng sai với $$p = 2$$ vì $$\log 2 > e^{-\gamma}$$. Do đó trường hợp $$p = 2$$ cần một lập luận khác.

<div class="textbook-theorem" markdown="1">
**Định lý (Lichtman, 2022).** Với mọi tập nguyên thủy $$A$$, ta có $$f(A) \le f(\mathcal{P})$$. Ngoài ra, mọi số nguyên tố lẻ đều Erdős-mạnh.
</div>

Chứng minh được đăng trên arXiv ngày [4/2/2022](https://arxiv.org/abs/2202.02384) và công bố trên [*Forum of Mathematics, Pi*](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/proof-of-the-erdos-primitive-set-conjecture/7D838547DEF207B0442E6DCB8BBAA657) năm 2023. Ý tưởng chính như sau.

**Bước 1. Định lý Mertens.** Với $$a \in A$$, gọi $$P(a)$$ là thừa số nguyên tố lớn nhất của $$a$$. Vì $$P(a) \le a$$,

$$
f(A) = \sum_{a \in A} \frac{1}{a \log a} \;\le\; \sum_{a \in A} \frac{1}{a \log P(a)} \;\approx\; e^{\gamma} \sum_{a \in A} \frac{1}{a} \prod_{p < P(a)} \left(1 - \frac{1}{p}\right).
$$

**Bước 2. Bội thô.** Với mỗi $$a$$, xét tập $$L_a$$ gồm các bội $$ba$$ mà mọi thừa số nguyên tố của $$b$$ đều không nhỏ hơn $$P(a)$$. Mật độ tự nhiên của $$L_a$$ bằng $$a^{-1} \prod_{p < P(a)} (1 - p^{-1})$$. Tính nguyên thủy của $$A$$ kéo theo các tập $$L_a$$ đôi một rời nhau, nên tổng các mật độ này không vượt quá $$1$$. Kết hợp với bước 1 ta thu được cận $$e^{\gamma}$$ của Lichtman và Pomerance; lập luận này bắt nguồn từ chứng minh năm 1935 của Erdős.

**Bước 3. Phần mất mát.** Khi thay $$\log a$$ bằng $$\log P(a)$$, ta mất một hệ số $$\log P(a)/\log a$$. Mất mát nhỏ khi $$a$$ gần với một số nguyên tố, tức khi $$P(a)$$ gần $$a$$, và lớn khi $$a$$ có nhiều thừa số nguyên tố nhỏ. Lichtman chứng minh rằng một tập nguyên thủy không thể chứa quá nhiều phần tử $$a$$ với $$P(a)$$ chỉ nhỏ hơn $$a$$ một chút: nếu $$P(a)^{1+v} > a$$ với mọi $$a \in A$$ thì tổng các mật độ ở bước 2 bị chặn bởi $$\sqrt{v}$$ thay vì $$1$$, với $$0 < v < 1$$.

**Bước 4. Hệ số $$\pi/4$$.** Cân bằng giữa phần tiết kiệm $$1/(1+v)$$ và cận $$\sqrt{v}$$ dẫn tới một hệ số tiết kiệm bằng $$\int_0^1 \frac{dv}{2\sqrt{v}\,(1+v)} = \pi/4$$ cho phần đóng góp của các phần tử hợp số. Vì $$e^{\gamma} \pi/4 < f(\mathcal{P})$$, tổng $$f(A)$$ lớn nhất khi mọi phần tử đều là số nguyên tố. Các số nhỏ được xử lý riêng bằng các cận tường minh.

Câu hỏi liệu $$2$$ có Erdős-mạnh hay không còn mở trong bài báo của Lichtman; năm 2026, câu hỏi này được trả lời khẳng định (xem Mục 5).

![So sánh giá trị của f với các số nguyên tố và các cận trên đã biết]({{ site.baseurl }}/img/chapter_img/primitive_f_bounds_vi.svg)

*Hình 2. Giá trị $$f(\mathcal{P})$$ và các cận trên cho $$f(A)$$: các cận $$1{,}84$$ (1993) và $$e^{\gamma}$$ (2019) cho tập nguyên thủy bất kỳ; các cận $$e^{\gamma}\pi/4 + o(1)$$ và $$1 + o(1)$$ cho tập nguyên thủy nằm trong $$[x, \infty)$$ khi $$x \to \infty$$.*

---

## 4. Tập nguyên thủy gồm các số lớn

Năm 1966, Erdős, Sárközy và Szemerédi đặt câu hỏi về các tập nguyên thủy không chứa số nhỏ.

<div class="textbook-statement" markdown="1">
**Giả thuyết Erdős–Sárközy–Szemerédi (1966), [bài toán Erdős 1196](https://www.erdosproblems.com/1196).**

$$
\lim_{x \to \infty} \sup_{\substack{A \subset [x, \infty) \\ A \text{ nguyên thủy}}} f(A) \;=\; 1.
$$

Cụ thể, trang bài toán hỏi liệu $$f(A) < 1 + o(1)$$ khi $$x \to \infty$$ với mọi tập nguyên thủy $$A \subset [x, \infty)$$ hay không.
</div>

Cận dưới của giới hạn này đến từ các tập $$\mathbb{N}_k$$. Vì $$\mathbb{N}_k \subset [2^k, \infty)$$, ta có $$\sup f(A) \ge f(\mathbb{N}_k)$$ với $$x = 2^k$$. Lichtman và Pomerance chứng minh $$f(\mathbb{N}_k) \gg 1$$, và sau đó Lichtman chứng minh $$f(\mathbb{N}_k) \sim 1$$ khi $$k \to \infty$$. Do đó nếu giới hạn trong giả thuyết tồn tại và hữu hạn thì nó không thể nhỏ hơn $$1$$. Gorodetsky, Lichtman và Wong (2024) chứng minh kết quả chính xác hơn

$$
f(\mathbb{N}_k) = 1 - (c + o(1))\, k^2 2^{-k}, \qquad c \approx 0{,}0656.
$$

Về cận trên, Lichtman (2022) chứng minh

$$
\lim_{x \to \infty} \sup_{\substack{A \subset [x, \infty) \\ A \text{ nguyên thủy}}} f(A) \;\le\; e^{\gamma} \frac{\pi}{4} \approx 1{,}399,
$$

bằng phương pháp của Mục 3. Khoảng cách giữa $$1{,}399$$ và $$1$$ vẫn còn cho tới năm 2026.

---

## 5. Lời giải bài toán Erdős 1196 năm 2026

Tháng 4/2026, Liam Price đưa bài toán 1196 cho GPT-5.4 Pro và nhận được một chứng minh, được đăng trong phần thảo luận của trang bài toán ngày [13/4/2026](https://erdosproblems.ai/wiki/problems/divisors/E1196/claims/2026_04_13_price) (xem [Scientific American, 24/4/2026](https://www.scientificamerican.com/article/amateur-armed-with-chatgpt-vibe-maths-a-60-year-old-problem/)). Ngày [1/5/2026](https://arxiv.org/abs/2605.00301), Boris Alexeev, Kevin Barreto, Yanyang Li, Jared Duker Lichtman, Liam Price, Jibran Iqbal Shah, Quanyu Tang và Terence Tao công bố bài báo trình bày phương pháp và các hệ quả của nó.

<div class="textbook-theorem" markdown="1">
**Định lý (Alexeev–Barreto–Li–Lichtman–Price–Shah–Tang–Tao, 2026).** Nếu $$A$$ là tập nguyên thủy chứa trong $$[x, \infty)$$ với $$x \ge 2$$ thì

$$
f(A) \;\le\; 1 + O\!\left(\frac{1}{\log x}\right).
$$
</div>

Nat Sothanaphan sau đó làm rõ số hạng thứ cấp: cận trên của $$f(A)$$ trên các tập như vậy không vượt quá $$1 + \gamma/\log x + O(1/\log^2 x)$$. Theo kết quả của Gorodetsky, Lichtman và Wong ở Mục 4, cận $$1$$ là tốt nhất có thể, sai khác một số hạng bậc thấp.

**Chuỗi Markov trên thứ tự chia hết.** Phương pháp mới dựa trên các chuỗi Markov đi xuống trên thứ tự chia hết. Mỗi bước của chuỗi thay $$n$$ bằng $$n/q$$, trong đó $$q > 1$$ là một ước của $$n$$, cho tới khi đạt trạng thái hấp thụ $$1$$. Một tập nguyên thủy gặp mỗi chuỗi như vậy nhiều nhất một lần. Do đó, nếu phân bố một khối lượng ban đầu lên các số nguyên, tổng khối lượng đi qua các phần tử của $$A$$ không vượt quá tổng khối lượng ban đầu.

Chuỗi được dùng trong chứng minh là **chuỗi von Mangoldt**, với xác suất chuyển

$$
P(n \searrow n/q) = \frac{\Lambda(q)}{\log n},
$$

trong đó $$\Lambda$$ là hàm von Mangoldt: $$\Lambda(q) = \log p$$ nếu $$q = p^k$$ là lũy thừa của một số nguyên tố $$p$$, và $$\Lambda(q) = 0$$ trong các trường hợp còn lại. Hệ thức $$\sum_{q \mid n} \Lambda(q) = \log n$$ bảo đảm các xác suất này có tổng bằng $$1$$. Chuỗi tất định chia $$n$$ cho thừa số nguyên tố lớn nhất của nó tương ứng với lập luận dùng định lý Mertens ở Mục 3; việc chuyển sang chuỗi von Mangoldt tránh được mất mát vốn xuất hiện với các tập $$L$$-nguyên thủy.

![Các chuỗi chia hết đi xuống qua ngưỡng x]({{ site.baseurl }}/img/chapter_img/primitive_chains_1196_vi.svg)

*Hình 3. Sơ đồ các chuỗi chia hết đi xuống. Mỗi chuỗi gặp tập nguyên thủy $$A$$ nhiều nhất một lần, và khi đi xuống, mỗi chuỗi rời khoảng $$[x, \infty)$$ đúng một lần.*

**Phác thảo chứng minh.** Có thể giả sử $$A \subset [x, X]$$. Gán cho mỗi $$n$$ khối lượng $$\nu_0(n) = 1/(n \log n)$$ và chọn khối lượng ban đầu trên $$[x, X]$$ sao cho khối lượng đi qua mỗi $$n \in [x, X]$$ đúng bằng $$\nu_0(n)$$. Khi đó $$f(A)$$ không vượt quá tổng khối lượng ban đầu, và tổng này bằng tổng khối lượng của các bước chuyển từ một số $$r \ge x$$ xuống một số nhỏ hơn $$x$$. Các bước này được đếm theo số $$n = r/q < x$$, và định lý Mertens cho ước lượng $$1/\log x + O(1/\log^2 x)$$ cho tổng theo $$q$$ với mỗi $$n$$. Cộng theo $$n < x$$ và dùng $$\sum_{n < x} 1/n = \log x + O(1)$$, ta được cận $$1 + O(1/\log x)$$.

Cùng phương pháp này cho một chứng minh ngắn hơn của giả thuyết tập nguyên thủy, chứng minh $$2$$ là Erdős-mạnh, và giải quyết một dạng đã sửa của giả thuyết Banks–Martin. Một phiên bản của chứng minh bài toán 1196 đã được [Math Inc. hình thức hóa trong Lean](https://github.com/math-inc/Erdos1196) (xem [các công trình hình thức hóa lịch sử]({{ site.baseurl }}/contents/vi/chapter10/10_06_Landmark_Formalizations/)).

---

## Tài liệu tham khảo

- A. S. Besicovitch, *On the density of certain sequences of integers*, Math. Ann. 110 (1934): [doi.org/10.1007/BF01448032](https://doi.org/10.1007/BF01448032).
- F. Behrend, *On sequences of numbers not divisible one by another*, J. London Math. Soc. 10 (1935): [doi.org/10.1112/jlms/s1-10.37.42](https://doi.org/10.1112/jlms/s1-10.37.42).
- P. Erdős, *Note on sequences of integers no one of which is divisible by any other*, J. London Math. Soc. 10 (1935): [renyi.hu](https://www.renyi.hu/~p_erdos/1935-04.pdf).
- P. Erdős, A. Sárközy, E. Szemerédi, *On divisibility properties of sequences of integers*, Studia Sci. Math. Hungar. 1 (1966).
- P. Erdős, Z. Zhang, *Upper bound of $$\sum 1/(a_i \log a_i)$$ for primitive sequences*, Proc. Amer. Math. Soc. 117 (1993).
- J. D. Lichtman, *A proof of the Erdős primitive set conjecture*, Forum Math. Pi 11 (2023), e18: [arXiv:2202.02384](https://arxiv.org/abs/2202.02384).
- O. Gorodetsky, J. D. Lichtman, M. D. Wong, *On Erdős sums of almost primes*, C. R. Math. 362 (2024).
- B. Alexeev, K. Barreto, Y. Li, J. D. Lichtman, L. Price, J. I. Shah, Q. Tang, T. Tao, *Primitive sets and von Mangoldt chains: Erdős Problem #1196 and beyond* (2026): [arXiv:2605.00301](https://arxiv.org/abs/2605.00301).
- T. F. Bloom, *Erdős Problem #164*: [erdosproblems.com/164](https://www.erdosproblems.com/164); *Erdős Problem #1196*: [erdosproblems.com/1196](https://www.erdosproblems.com/1196).
- Math Inc., *Lean formalization of Erdős Problem #1196*: [github.com/math-inc/Erdos1196](https://github.com/math-inc/Erdos1196).
- J. Howlett, *Amateur armed with ChatGPT 'vibe maths' a 60-year-old problem*, Scientific American (24/4/2026): [scientificamerican.com](https://www.scientificamerican.com/article/amateur-armed-with-chatgpt-vibe-maths-a-60-year-old-problem/).

### Bài viết liên quan

- [10-08: Năm 2026, năm toán học thay đổi]({{ site.baseurl }}/contents/vi/chapter10/10_08_Year_Mathematics_Changed/)
- [Euclid và Cantor: hai ý tưởng chứng minh]({{ site.baseurl }}/contents/vi/chapter05/05_02_Euclid_Infinite_Primes/)
- [Số nguyên tố có dự đoán được không?]({{ site.baseurl }}/contents/vi/chapter07/07_04_Explore_Prime_Predictability/)
- [Studio: Xoắn ốc số nguyên tố trong toạ độ cực]({{ site.baseurl }}/contents/vi/chapter07/07_14_Explore_Prime_Spirals/)
- [Giả thuyết Số nguyên tố sinh đôi]({{ site.baseurl }}/contents/vi/chapter01/01_06_Twin_Prime_Conjecture/)
- [James Maynard và các khoảng cách giữa các số nguyên tố]({{ site.baseurl }}/contents/vi/chapter02/02_09_Maynard_Primes/)
- [Giả thuyết Riemann]({{ site.baseurl }}/contents/vi/chapter01/01_02_Riemann_Hypothesis/)
- [10-06: Các công trình hình thức hóa lịch sử trong toán học hiện đại]({{ site.baseurl }}/contents/vi/chapter10/10_06_Landmark_Formalizations/)
