---
layout: post
title: "04-15: Định lý Vòng Cực Bắc"
chapter: '04'
order: 15
lang: vi
categories: [chapter04]
---

Một phép lát domino ngẫu nhiên của một miền lớn trông hỗn loạn ở giữa, nhưng khi miền có dạng kim cương Aztec, bốn góc của nó lại được lát theo một quy luật cứng nhắc, và ranh giới giữa phần có quy luật và phần hỗn loạn tiến về một đường tròn. Hiện tượng này được W. Jockusch, J. Propp và P. Shor chứng minh và gọi là [Định lý Vòng Cực Bắc](https://arxiv.org/abs/math/9801068). Bài viết trình bày kim cương Aztec, công thức đếm số phép lát, thuật toán xáo trộn domino dùng để lấy mẫu ngẫu nhiên, và phát biểu của định lý cùng quy luật dao động của đường biên.

Các phép lát mặt phẳng nói chung được giới thiệu trong bài [Lát mặt phẳng]({{ site.baseurl }}/contents/vi/chapter04/04_10_Tilings/).

---

## 1. Kim cương Aztec và phép lát domino

<div class="textbook-definition" markdown="1">
**Định nghĩa (Kim cương Aztec).** Với số nguyên $$n \ge 1$$, **kim cương Aztec bậc $$n$$**, ký hiệu $$A_n$$, là hợp của tất cả các ô vuông đơn vị $$[i, i+1] \times [j, j+1]$$ có tâm $$(x, y)$$ thỏa mãn $$\lvert x \rvert + \lvert y \rvert \le n$$, trong đó $$x, y$$ là các số bán nguyên.
</div>

Các hàng của $$A_n$$ có lần lượt $$2, 4, \ldots, 2n, 2n, \ldots, 4, 2$$ ô vuông, nên $$A_n$$ gồm $$2n(n+1)$$ ô vuông. Khi quay $$45^\circ$$, $$A_n$$ có dạng một hình thoi bậc thang.

<div class="textbook-definition" markdown="1">
**Định nghĩa (Phép lát domino).** Một **domino** là hình chữ nhật gồm hai ô vuông đơn vị kề cạnh, nằm ngang hoặc thẳng đứng. Một **phép lát domino** của một miền là cách phủ kín miền đó bằng các domino sao cho các domino không chồng lên nhau và không vượt ra ngoài miền.
</div>

Vì $$A_n$$ có $$2n(n+1)$$ ô vuông, mỗi phép lát của $$A_n$$ dùng đúng $$n(n+1)$$ domino.

![Tất cả các phép lát domino của kim cương Aztec bậc 1, 2 và 3]({{ site.baseurl }}/img/chapter_img/aztec_all_tilings.png)

*Hình 1. Toàn bộ các phép lát domino của $$A_1$$ (2 phép lát), $$A_2$$ (8 phép lát) và $$A_3$$ (64 phép lát). Domino nằm ngang tô vàng, domino thẳng đứng tô xanh.*

### Video: Định lý Vòng Cực Bắc

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0b1020;" src="{{ site.baseurl }}/public/videos/reels/arctic-circle-theorem_vi.mp4"></video>
</div>

Video dài khoảng 1 phút 26 giây, có thuyết minh tiếng Việt. Video minh họa các phép lát của $$A_1, A_2, A_3$$, công thức đếm, rồi các phép lát ngẫu nhiên sinh bằng thuật toán xáo trộn domino với $$n$$ tăng dần đến $$200$$, khi bốn vùng đóng băng và đường tròn cực bắc hiện rõ.

---

## 2. Định lý Đếm Kim cương Aztec

<div class="textbook-theorem" markdown="1">
**Định lý (Elkies, Kuperberg, Larsen, Propp, 1992).** Số phép lát domino của kim cương Aztec bậc $$n$$ bằng

$$
T(n) = 2^{n(n+1)/2}.
$$
</div>

Kết quả được chứng minh trong bài [Alternating-Sign Matrices and Domino Tilings](https://arxiv.org/abs/math/9201305), công bố trên [Journal of Algebraic Combinatorics năm 1992](https://doi.org/10.1023/A:1022420103267). Bài báo đưa ra nhiều chứng minh khác nhau và liên hệ phép lát của $$A_n$$ với các ma trận dấu đan dấu (alternating-sign matrices) và mô hình băng vuông.

| $$n$$ | 1 | 2 | 3 | 4 | 5 | 10 | 200 |
|:--|--:|--:|--:|--:|--:|--:|--:|
| $$T(n)$$ | 2 | 8 | 64 | 1 024 | 32 768 | $$2^{55}$$ | $$2^{20\,100}$$ |

**Ý tưởng chứng minh bằng xáo trộn domino.** Thuật toán xáo trộn ở mục 3 biến các phép lát của $$A_{n-1}$$ thành các phép lát của $$A_n$$. Phân tích số cách thực hiện phép biến đổi này cho hệ thức truy hồi

$$
T(n) = 2^{n}\, T(n-1), \qquad T(0) = 1,
$$

từ đó $$T(n) = 2^{1 + 2 + \cdots + n} = 2^{n(n+1)/2}$$.

---

## 3. Thuật toán xáo trộn domino

Để nghiên cứu một phép lát ngẫu nhiên của $$A_n$$ với $$n$$ lớn, cần lấy mẫu đều trên tập $$2^{n(n+1)/2}$$ phép lát. **Thuật toán xáo trộn domino** (domino shuffling) của Elkies, Kuperberg, Larsen và Propp làm việc này; phiên bản tổng quát cho các miền có trọng số được trình bày trong bài [Generalized Domino-Shuffling](https://arxiv.org/abs/math/0111034) của Propp (2003).

**Hướng của domino.** Tô màu các ô của $$A_n$$ theo kiểu bàn cờ. Mỗi domino được gán một trong bốn hướng bắc, nam, đông, tây như sau:

- domino nằm ngang là **bắc** nếu ô bên trái của nó có màu đen, là **nam** nếu ô bên trái có màu trắng;
- domino thẳng đứng là **tây** nếu ô phía trên của nó có màu đen, là **đông** nếu ô phía trên có màu trắng.

![Một phép lát của A3 với các domino được gán hướng bắc, nam, đông, tây]({{ site.baseurl }}/img/chapter_img/aztec_orientations.png)

*Hình 2. Một phép lát của $$A_3$$ với hướng của từng domino. Các ô màu xám nhạt là một màu của bàn cờ.*

**Các bước.** Bắt đầu từ $$A_0$$ rỗng. Để đi từ một phép lát của $$A_{n-1}$$ sang một phép lát của $$A_n$$:

1. **Hủy.** Xóa mọi cặp domino đối đầu nhau: một domino nam nằm ngay phía trên một domino bắc, hoặc một domino đông nằm ngay bên trái một domino tây.
2. **Trượt.** Mỗi domino còn lại dịch một ô theo hướng của nó: domino bắc đi lên, nam đi xuống, đông sang phải, tây sang trái. Sau bước này các domino nằm trong $$A_n$$.
3. **Tạo mới.** Các ô còn trống của $$A_n$$ hợp thành các khối $$2 \times 2$$ rời nhau. Mỗi khối được lấp bằng hai domino nằm ngang hoặc hai domino thẳng đứng, mỗi khả năng với xác suất $$1/2$$, độc lập giữa các khối.

Nếu phép lát của $$A_{n-1}$$ được chọn đều, phép lát thu được của $$A_n$$ cũng phân bố đều. Vì vậy thuật toán sinh được một mẫu ngẫu nhiên đều của $$A_n$$ sau $$n$$ vòng lặp.

---

## 4. Định lý Vòng Cực Bắc

Trong một phép lát ngẫu nhiên của $$A_n$$ với $$n$$ lớn, bốn góc bị lát một cách đều đặn: góc trên gồm các domino bắc, góc dưới gồm các domino nam, góc trái gồm các domino tây và góc phải gồm các domino đông. Các góc này được gọi là **vùng đóng băng** (polar regions). Phần ở giữa, nơi các domino khác hướng nằm xen kẽ, được gọi là **vùng ôn đới** (temperate region).

Để so sánh các bậc khác nhau, co $$A_n$$ về hình vuông $$[-1, 1]^2$$ sao cho bốn đỉnh của kim cương nằm tại $$(\pm 1, 0)$$ và $$(0, \pm 1)$$. Khi đó biên của kim cương là hình thoi $$\lvert x \rvert + \lvert y \rvert = 1$$.

<div class="textbook-theorem" markdown="1">
**Định lý Vòng Cực Bắc (Jockusch, Propp, Shor).** Với mọi $$\varepsilon > 0$$, xác suất để biên giữa các vùng đóng băng và vùng ôn đới của một phép lát ngẫu nhiên đều của $$A_n$$ nằm trong $$\varepsilon$$-lân cận của đường tròn

$$
x^2 + y^2 = \frac{1}{2}
$$

tiến về $$1$$ khi $$n \to \infty$$.
</div>

Đường tròn $$x^2 + y^2 = 1/2$$ là đường tròn nội tiếp hình thoi $$\lvert x \rvert + \lvert y \rvert = 1$$, tiếp xúc với bốn cạnh của hình thoi. Kết quả được nêu trong bài [Random Domino Tilings and the Arctic Circle Theorem](https://arxiv.org/abs/math/9801068) (1998). Chứng minh dùng kỹ thuật của lý thuyết hệ hạt tương tác.

**Tỉ lệ diện tích.** Hình thoi $$\lvert x \rvert + \lvert y \rvert \le 1$$ có diện tích $$2$$. Đường tròn bán kính $$1/\sqrt{2}$$ có diện tích $$\pi/2$$. Do đó vùng ôn đới chiếm tỉ lệ

$$
\frac{\pi/2}{2} = \frac{\pi}{4} \approx 0{,}7854
$$

diện tích kim cương, tức khoảng $$78{,}54\%$$.

![Phép lát ngẫu nhiên của kim cương Aztec bậc 200 với đường tròn cực bắc]({{ site.baseurl }}/img/chapter_img/aztec_n200_arctic_circle.png)

*Hình 3. Một phép lát ngẫu nhiên đều của $$A_{200}$$, gồm 40 200 domino, sinh bằng thuật toán xáo trộn domino. Đường nét đứt màu đỏ là đường tròn $$x^2 + y^2 = 1/2$$.*

---

## 5. Dao động của đường biên

Định lý Vòng Cực Bắc mô tả hình dạng giới hạn của đường biên. Mức độ lệch của đường biên khỏi đường tròn giới hạn cũng có quy luật.

Xét vùng đóng băng phía bắc. Dọc theo một đường thẳng đứng cố định, gọi vị trí thấp nhất của vùng này là đường biên phía bắc. K. Johansson chứng minh trong bài [Non-intersecting Paths, Random Tilings and Random Matrices](https://arxiv.org/abs/math/0011250) (2000) rằng vị trí này, sau khi chuẩn hóa, hội tụ về **phân phối Tracy–Widom $$F_2$$**, phân phối của trị riêng lớn nhất trong tập hợp Gauss unita (GUE) của lý thuyết ma trận ngẫu nhiên. Độ lệch điển hình có bậc $$n^{1/3}$$.

Trong bài [The arctic circle boundary and the Airy process](https://arxiv.org/abs/math/0306216), công bố trên [Annals of Probability năm 2005](https://doi.org/10.1214/009117904000000937), Johansson chứng minh kết quả mạnh hơn: đường biên phía bắc, xét như một quá trình theo vị trí ngang, hội tụ về **quá trình Airy** sau khi co giãn $$n^{1/3}$$ theo phương thẳng đứng và $$n^{2/3}$$ theo phương ngang.

---

## 6. Bài tập

### Tầng 1

**Bài 1.** Chứng minh rằng $$A_n$$ gồm $$2n(n+1)$$ ô vuông.

**Bài 2.** Liệt kê tất cả các phép lát domino của $$A_2$$ và kiểm tra rằng có đúng 8 phép lát.

**Bài 3.** Kim cương Aztec bậc $$n = 4$$ có tất cả bao nhiêu phép lát domino?

<details markdown="1">
<summary>Lời giải</summary>

$$T(4) = 2^{4 \cdot 5 / 2} = 2^{10} = 1024$$.
</details>

### Tầng 2

**Bài 4.** Dùng hệ thức $$T(n) = 2^n T(n-1)$$ để tính $$T(5)$$ và $$T(6)$$.

<details markdown="1">
<summary>Lời giải</summary>

$$T(5) = 2^5 \cdot 1024 = 32\,768$$ và $$T(6) = 2^6 \cdot 32\,768 = 2\,097\,152$$.
</details>

**Bài 5.** Tứ giác tạo bởi bốn tiếp điểm của đường tròn $$x^2 + y^2 = 1/2$$ với hình thoi $$\lvert x \rvert + \lvert y \rvert = 1$$ là hình gì? Tính diện tích của nó.

<details markdown="1">
<summary>Lời giải</summary>

Tiếp điểm là trung điểm của bốn cạnh, tức $$(\pm 1/2, \pm 1/2)$$ với mọi tổ hợp dấu. Các điểm này là bốn đỉnh của hình vuông có cạnh $$\sqrt{2}/2 \cdot \sqrt{2} = 1$$, diện tích bằng $$1$$, tức một nửa diện tích hình thoi.
</details>

### Tầng 3

**Bài 6.** Trong Hình 2, tìm một cặp domino đối đầu nhau (nếu có) và giải thích vì sao cặp đó bị xóa ở bước hủy khi chuyển sang $$A_4$$.

**Bài 7.** Giả sử đường biên phía bắc lệch khỏi vị trí trung bình một lượng có bậc $$n^{1/3}$$. Với $$n = 200$$, so sánh bậc của độ lệch này với kích thước $$2n$$ của kim cương.

<details markdown="1">
<summary>Lời giải</summary>

$$200^{1/3} \approx 5{,}85$$, trong khi $$2n = 400$$. Độ lệch tương đối vào khoảng $$5{,}85 / 400 \approx 1{,}5\%$$ kích thước kim cương, phù hợp với việc đường biên trong Hình 3 bám sát đường tròn nhưng vẫn gồ ghề.
</details>

---

## Tài liệu tham khảo

- N. Elkies, G. Kuperberg, M. Larsen, J. Propp, *Alternating-Sign Matrices and Domino Tilings (Part I)*, Journal of Algebraic Combinatorics 1 (1992), 111–132: [doi:10.1023/A:1022420103267](https://doi.org/10.1023/A:1022420103267); [arXiv:math/9201305](https://arxiv.org/abs/math/9201305).
- N. Elkies, G. Kuperberg, M. Larsen, J. Propp, *Alternating-Sign Matrices and Domino Tilings (Part II)*, Journal of Algebraic Combinatorics 1 (1992), 219–234: [doi:10.1023/A:1022483817303](https://doi.org/10.1023/A:1022483817303).
- W. Jockusch, J. Propp, P. Shor, *Random Domino Tilings and the Arctic Circle Theorem*: [arXiv:math/9801068](https://arxiv.org/abs/math/9801068).
- J. Propp, *Generalized Domino-Shuffling*, Theoretical Computer Science 303 (2003), 267–301: [doi:10.1016/S0304-3975(02)00815-0](https://doi.org/10.1016/S0304-3975(02)00815-0); [arXiv:math/0111034](https://arxiv.org/abs/math/0111034).
- K. Johansson, *Non-intersecting Paths, Random Tilings and Random Matrices*, Probability Theory and Related Fields 123 (2002), 225–280: [doi:10.1007/s004400100187](https://doi.org/10.1007/s004400100187); [arXiv:math/0011250](https://arxiv.org/abs/math/0011250).
- K. Johansson, *The arctic circle boundary and the Airy process*, Annals of Probability 33 (2005), 1–30: [doi:10.1214/009117904000000937](https://doi.org/10.1214/009117904000000937); [arXiv:math/0306216](https://arxiv.org/abs/math/0306216).

### Bài viết liên quan

- [Lát mặt phẳng]({{ site.baseurl }}/contents/vi/chapter04/04_10_Tilings/)
- [Đối xứng]({{ site.baseurl }}/contents/vi/chapter04/04_04_Symmetry/)
- [Hiện tượng nảy sinh]({{ site.baseurl }}/contents/vi/chapter04/04_12_Emergence/)
