---
layout: post
title: "Hình học Cao chiều"
chapter: '06'
order: 8
lang: vi
categories:
- chapter06
---

Thể tích hình cầu đơn vị trong $$\mathbb{R}^n$$ là $$V_n = \frac{\pi^{n/2}}{\Gamma(n/2 + 1)}$$: nó tăng tới cực đại $$V_5 \approx 5{,}26$$ ở chiều $$5$$, rồi suy giảm về $$0$$ khi $$n \to \infty$$ ($$V_{20} \approx 0{,}026$$, $$V_{100} \approx 2{,}37 \times 10^{-40}$$). Song song với hiện tượng tập trung độ đo đó, bổ đề Johnson–Lindenstrauss cho phép chiếu $$N$$ điểm từ $$\mathbb{R}^d$$ xuống không gian chiều chỉ $$O(\varepsilon^{-2}\log N)$$ mà vẫn bảo toàn mọi khoảng cách sai lệch không quá $$\varepsilon$$.

## 1. Thể tích: lớp vỏ và xích đạo

Quả cầu đơn vị $$B_2^n=\{x:\|x\|_2\le 1\}$$ có thể tích

$$
\mathrm{Vol}(B_2^n)=\frac{\pi^{n/2}}{\Gamma(n/2+1)},
$$

đại lượng này đạt cực đại (tại $$n=5$$) rồi giảm nhanh hơn hàm mũ về $$0$$ khi $$n$$ tăng. Điều đó gợi ý rằng ở nhiều chiều, "quả cầu đơn vị" nằm lọt thỏm bên trong hình lập phương $$[-1,1]^n$$ (vốn có thể tích $$2^n$$) như một hạt bụi tí hon. Nói theo hình học: với $$r<1$$ gần 1, lớp vỏ $$B_2^n\setminus r B_2^n$$ chứa gần như toàn bộ thể tích khi $$n$$ lớn. Tương tự, hầu hết thể tích nằm trong một dải hẹp dày cỡ $$O(1/\sqrt{n})$$ quanh "xích đạo" vuông góc với bất kỳ hướng cố định nào.

<div class="textbook-theorem" markdown="1">
**Hệ quả.** Phương pháp Monte Carlo, tính tích phân, khái niệm "tập điển hình" đều phải tính đến điều này: **điểm điển hình nằm gần mặt**, không nằm gần gốc. Chuẩn của một vector Gauss chuẩn tập trung quanh $$\sqrt{n}$$.
</div>

Hãy đối chiếu điều này với phân phối Gauss chuẩn $$\mathcal{N}(0, I_n)$$: mật độ xác suất đạt cực đại ngay tại gốc tọa độ $$0$$, nhưng **thể tích** quanh gốc lại quá nhỏ bé so với diện tích khổng lồ của mặt cầu bán kính $$\sqrt{n}$$. Tích của "mật độ" và "diện tích mặt cầu" đạt đỉnh ở lớp vỏ mảnh quanh bán kính $$\sqrt{n}$$ — giống như một bong bóng xà phòng rỗng ruột.

---

## 2. Vector ngẫu nhiên: chuẩn và góc

Với các tọa độ i.i.d. có kỳ vọng 0, phương sai $$\sigma^2$$:

$$
\mathbb{E}\|X\|_2^2=n\sigma^2,
$$

và nếu phân phối không có đuôi quá nặng, $$\|X\|_2$$ tập trung quanh $$\sigma\sqrt{n}$$. Với hai vector đẳng hướng độc lập, tích vô hướng $$X^\top Y = \sum_{i=1}^n X_i Y_i$$ là tổng của $$n$$ số hạng có kỳ vọng 0 nên chỉ dao động cỡ $$\sigma^2\sqrt{n}$$ (giống bước đi ngẫu nhiên), trong khi tích hai chuẩn lại cỡ $$\sigma^2 n$$. Vì vậy cosin của góc giữa chúng thường cỡ $$n^{-1/2}$$: hai vector **gần như trực giao**.

Con số cụ thể: trong $$\mathbb{R}^{1000}$$, $$1/\sqrt{1000} \approx 0.0316$$, tương ứng góc lệch khỏi $$90^\circ$$ chỉ khoảng $$1.8^\circ$$ Điều này giải thích vì sao một mạng nơ-ron hay mô hình ngôn ngữ trong không gian 1000 chiều có thể chứa *hàng triệu* khái niệm gần như trực giao nhau mà ít bị chồng chéo (hiện tượng *superposition*), dù số trục tọa độ trực giao tuyệt đối chỉ là 1000.

Đây là một hiện tượng có định lý đi kèm, dưới các giả thiết rõ ràng về phân phối (với các cận tập trung định lượng), chứ không phải điều huyền bí của "dữ liệu lớn".

---

## 3. Tập trung độ đo

Nếu $$f:\mathbb{R}^n\to\mathbb{R}$$ là hàm Lipschitz với hằng số $$L$$ (theo khoảng cách Euclid) và $$X$$ là vector Gauss chuẩn, thì $$f(X)$$ tập trung quanh trung vị, với đuôi dưới Gauss (sub-Gaussian):

$$
\mathbb{P}\bigl(\lvert f(X)-\mathrm{Med}\rvert > t\bigr) \le 2e^{-t^2/(2L^2)}
$$

(có nhiều dạng phát biểu tương đương). Điểm đáng kinh ngạc của bất đẳng thức này là **số chiều $$n$$ hoàn toàn biến mất ở vế phải**. Miễn là hàm $$f$$ không thay đổi quá gắt ($$L$$ nhỏ), dù bạn đang ở 10 chiều hay 10 triệu chiều, xác suất lệch khỏi trung vị hơn $$t$$ đều bị chặn bởi cùng một đường cong Gauss hẹp. Kết quả tương tự đúng trên mặt cầu nhiều chiều (bổ đề Lévy) và với một số độ đo tích.

**Vì sao quan trọng.** Ở nhiều chiều, các đối tượng *ngẫu nhiên* thường trở nên **cứng nhắc**: khoảng cách, giá trị kỳ dị của ma trận ngẫu nhiên, trung bình thực nghiệm đều trở nên dự đoán được. Lý thuyết ma trận ngẫu nhiên (định luật Marchenko–Pastur, định luật nửa đường tròn) là chủ đề họ hàng.

### Video ngắn: Tập trung độ đo trong không gian nhiều chiều

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0b1020;" src="{{ site.baseurl }}/public/videos/reels/high-dim-concentration_vi.mp4"></video>
</div>

Video dài khoảng 3 phút 28 giây. Nội dung: thể tích dồn ra lớp vỏ: phần vỏ dày $$5\%$$ chiếm $$1-0{,}95^n$$ (đủ $$99\%$$ khi $$n\ge 90$$); độ dài $$\|x\|/\sqrt n\to1$$; góc giữa hai vector ngẫu nhiên dồn về $$90^\circ$$ vì $$\operatorname{Var}\cos\theta\approx 1/n$$; khoảng cách giữa các điểm gần như bằng nhau; chiếu ngẫu nhiên giữ khoảng cách (Johnson–Lindenstrauss). Câu đố cuối: $$n=100$$, vỏ dày $$2\%$$.

---

## 4. Giảm chiều: Johnson–Lindenstrauss

<div class="textbook-theorem" markdown="1">
**Bổ đề JL (không hình thức).** Với $$0<\varepsilon<1$$ và mọi tập $$N$$ điểm trong không gian Euclid có số chiều bất kỳ, tồn tại một ánh xạ tuyến tính vào không gian có số chiều
</div>

$$
k=O(\varepsilon^{-2}\log N)
$$

giữ mọi khoảng cách giữa các cặp điểm trong phạm vi $$1\pm\varepsilon$$. Một phép chiếu Gauss ngẫu nhiên (hoặc một ánh xạ thưa có cấu trúc) đạt được điều này với xác suất cao. Chú ý phép màu ở đây: **số chiều đích $$k$$ hoàn toàn không phụ thuộc vào số chiều gốc $$d$$**. Dù dữ liệu ban đầu sống trong $$\mathbb{R}^{1{,}000{,}000}$$ hay $$\mathbb{R}^{10{,}000}$$, bạn đều có thể nén xuống cùng một số chiều $$k$$ chỉ phụ thuộc vào $$\log N$$ và sai số $$\varepsilon$$.

**Cách đọc đúng.** JL bảo toàn **khoảng cách Euclid giữa các cặp điểm** cho một tập **hữu hạn**. Nó không tự động bảo toàn mọi cấu trúc đa tạp, các cụm theo một khoảng cách tùy ý, hay "ý nghĩa" của dữ liệu. Đây là một định lý về nhúng metric, không phải thứ miễn phí cho mọi quy trình học máy.

---

### Giải thích: nghịch lý quả cầu trung tâm "chọc thủng" hình lập phương

Để cảm nhận cú sốc thực sự của hình học cao chiều chỉ bằng định lý Pytago, hãy tự tay làm một thí nghiệm hình học nổi tiếng trong khối lập phương $$[-2, 2]^n$$ (cạnh dài $$4$$, khoảng cách từ tâm $$0$$ tới mỗi mặt tường đúng bằng $$2$$).

1. **Xếp $$2^n$$ quả cầu đơn vị vào các góc:** Đặt $$2^n$$ quả cầu bán kính $$1$$ có tâm tại tất cả các điểm $$(\pm 1, \pm 1, \dots, \pm 1)$$. Ở chiều $$n=2$$, đó là 4 hình tròn bán kính 1 xếp khít trong hình vuông $$[-2, 2]^2$$. Ở chiều $$n=3$$, đó là 8 quả cầu xếp trong hộp lập phương $$[-2, 2]^3$$.
2. **Nhét một quả cầu nhỏ vào chính giữa gốc tọa độ $$0$$** sao cho nó chạm vừa khít tất cả $$2^n$$ quả cầu ở góc. Bán kính $$r_n$$ của quả cầu ở giữa bằng khoảng cách từ gốc $$0$$ đến tâm $$(\pm 1,\dots,\pm 1)$$ trừ đi bán kính $$1$$ của quả cầu góc:
   $$
   r_n = \sqrt{1^2 + 1^2 + \cdots + 1^2} - 1 = \sqrt{n} - 1.
   $$
3. **Thay từng giá trị $$n$$ vào công thức siêu ngắn ấy:**
   - $$n = 2$$: $$r_2 = \sqrt{2} - 1 \approx 0.41$$ (lọt thỏm giữa 4 hình tròn).
   - $$n = 4$$: $$r_4 = \sqrt{4} - 1 = 1$$ (to đúng bằng các quả cầu ở góc.).
   - $$n = 9$$: $$r_9 = \sqrt{9} - 1 = 2$$ (vừa chạm mặt tường của hình lập phương $$[-2, 2]^9$$).
   - $$n = 16$$: $$r_{16} = \sqrt{16} - 1 = 3 > 2$$ — **quả cầu bị kẹp ở chính giữa các quả cầu góc bỗng phình to chọc thủng ra hẳn bên ngoài khối lập phương $$[-2, 2]^{16}$$**

4. **Kiểm tra nhanh một phép chiếu Johnson–Lindenstrauss bằng tay:** Xét hai vector trực giao $$x = (1, 0, 0, 0)^\top$$ và $$y = (0, 1, 0, 0)^\top$$ trong $$\mathbb{R}^4$$ (bình phương khoảng cách $$\|x - y\|_2^2 = 2$$). Chiếu chúng xuống $$\mathbb{R}^2$$ bằng ma trận ngẫu nhiên chuẩn hóa

   $$
   R = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & -1 & 1 & 1 \\ 1 & 1 & -1 & 1 \end{pmatrix}.
   $$

   Ta có $$Rx = \frac{1}{\sqrt{2}}\begin{pmatrix}1\\1\end{pmatrix}$$, $$Ry = \frac{1}{\sqrt{2}}\begin{pmatrix}-1\\1\end{pmatrix}$$, và bình phương khoảng cách mới là

   $$
   \|Rx - Ry\|_2^2 = \frac{1}{2}\bigl((1 - (-1))^2 + (1 - 1)^2\bigr) = \frac{4}{2} = 2.
   $$

   Khoảng cách được giữ nguyên dù số chiều giảm một nửa. Trong thực tế, phép chiếu ngẫu nhiên bảo toàn khoảng cách theo kỳ vọng đúng bằng $$1$$, và hiện tượng tập trung độ đo đảm bảo độ lệch quanh $$1$$ rất nhỏ khi số chiều đích $$k = O(\varepsilon^{-2}\log N)$$.

## 5. Nhiều "lời nguyền", không phải một

| Hiện tượng | Nội dung đại thể |
|------------|--------------|
| Thể tích trống rỗng | Phủ bằng lưới cần số mẫu tăng theo hàm mũ |
| Tập trung khoảng cách | Điểm gần nhất và điểm xa nhất có khoảng cách xấp xỉ nhau |
| Chi phí thống kê | Tốc độ ước lượng xấu đi theo số chiều của không gian hoặc số chiều nội tại |
| Chi phí tính toán | Thuật toán mở rộng kém nếu không khai thác cấu trúc |
| Bề mặt tối ưu | Hàm mất mát không lồi trong nhiều chiều (liên quan nhưng là chuyện khác) |

Một số việc lại **dễ hơn** khi số chiều tăng (tập trung, chiếu ngẫu nhiên, một số kết quả hình học lồi). "Lời nguyền" là danh sách những cách một phương pháp có thể thất bại khi nó dựa vào trực giác chiều thấp, chứ không phải một nỗi khổ chung cho mọi bài toán.

---

## 6. Số chiều nội tại và số chiều của không gian chứa

Dữ liệu trong $$\mathbb{R}^n$$ thường nằm gần một cấu trúc ít chiều: không gian con, đa tạp, vector thưa. **Số chiều nội tại** quyết định số mẫu cần thiết khi thuật toán khai thác được cấu trúc đó (khôi phục tín hiệu thưa, học đa tạp, PCA). Cảm biến nén: một vector $$s$$-thưa trong $$\mathbb{R}^n$$ có thể khôi phục từ $$m=O(s\log(n/s))$$ phép đo tuyến tính khi thỏa tính chất đẳng cự hạn chế (RIP). Đây là sự kết hợp giữa hình học nhiều chiều và tối ưu lồi hoặc thuật toán tham lam.

**Cảnh báo.** "Giả thuyết đa tạp" đôi khi đủ hữu ích, đôi khi chỉ là hình vẽ minh họa. Việc ước lượng số chiều nội tại từ dữ liệu thực tế rất dễ sai.

---

## 7. Liên hệ với học máy và thuật toán

1. **Láng giềng gần nhất:** hiện tượng tập trung khoảng cách có thể làm phương pháp láng giềng gần nhất cổ điển kém đi nếu các đặc trưng ít thông tin.  
2. **Hàm nhân / đặc trưng ngẫu nhiên:** xấp xỉ tích vô hướng trong không gian đặc trưng nhiều chiều nhờ hiện tượng tập trung.  
3. **Mạng nơ-ron:** chế độ quá tham số hóa nằm trong không gian tham số rất nhiều chiều; độ lệch ngầm (implicit bias) và hình học của các tập đồng mức là đề tài nghiên cứu (xem Lý thuyết học máy, Toán học của AI).  
4. **Tối ưu:** các vật lồi nhiều chiều có thể có hình học chiếu dễ chịu (hàm mục tiêu Lipschitz tập trung).  
5. **Quyền riêng tư / băm:** băm nhạy địa phương (LSH) dựa trên xác suất va chạm theo hình học.

---

## 8. Hướng nghiên cứu

1. Hình học phi Euclid nhiều chiều (đồ thị, nhúng hyperbolic, khoảng cách vận chuyển tối ưu).  
2. Mô tả hình học chính xác của biên quyết định trong mạng nơ-ron.  
3. Thống nhất lý thuyết ma trận ngẫu nhiên với ma trận Hessian / Jacobian trong học sâu.  
4. Hình học thuật toán: tìm láng giềng gần nhất, cận dưới cho bài toán phân cụm.  
5. Giải tích hàm hình học (định lý Dvoretzky: mọi vật lồi nhiều chiều có lát cắt gần với hình cầu Euclid). Đây là toán thuần túy sâu nhưng có tiếng vang trong ứng dụng.

### Tính tỷ lệ lớp vỏ

$$
\frac{\mathrm{Vol}(r B_2^n)}{\mathrm{Vol}(B_2^n)}=r^n.
$$

Với $$r=0.9$$, $$n=100$$: $$0.9^{100}\approx 2.7\times 10^{-5}$$. Gần như toàn bộ "khối lượng" của quả cầu đơn vị nằm trong một lớp vỏ mỏng. Các thuật toán giả định "điểm nằm gần tâm" theo trực giác chiều thấp sẽ sai ở nhiều chiều.

### Phác họa phép chiếu ngẫu nhiên

JL cho $$k\sim C\varepsilon^{-2}\log N$$. Với $$N=10^6$$, $$\varepsilon=0.1$$: $$\log N$$ cỡ 14, nên $$k$$ cỡ vài nghìn. Đây là thông điệp về bậc độ lớn, không phải một hằng số chính xác không phụ thuộc chứng minh; nhưng nó đủ cho thấy số chiều cần để giữ **khoảng cách** chỉ tăng theo logarit của $$N$$ và không phụ thuộc số chiều ban đầu. Còn vẽ dữ liệu ra 2 chiều thì luôn mất thông tin, theo cách riêng của nó.

### Bài thực hành thảo luận

Lấy mẫu 200 vector Gauss ở các chiều $$d\in\{2,20,200\}$$. Vẽ biểu đồ tần suất của $$\|X\|_2/\sqrt{d}$$ và của $$\vert \cos\vert $$ giữa các cặp vector độc lập. Thảo luận: khẳng định "mọi điểm trong dữ liệu nhiều chiều đều cách đều nhau" đúng dưới mô hình nào, và sai khi dữ liệu không đẳng hướng hoặc có cấu trúc?

---

## Kiến thức rút ra từ nghiên cứu video

### Trạng thái

**Xác suất cổ điển và hiện đại.** Hiện tượng tập trung độ đo và bổ đề JL là định lý; các khía cạnh hình học của phân tích dữ liệu vẫn đang được nghiên cứu.

### Phát biểu chính

Tập trung: hàm Lipschitz trên mặt cầu nhiều chiều hoặc với phân phối Gauss nhiều chiều gần như là hằng số. Johnson–Lindenstrauss: $$n$$ điểm trong không gian Euclid nhúng được vào $$O(\varepsilon^{-2}\log n)$$ chiều mà giữ khoảng cách trong phạm vi $$1\pm\varepsilon$$.

### Định nghĩa cần nắm chắc

- **Tập trung.** Biến ngẫu nhiên $$X$$ tập trung nếu $$P(\vert X-\mathbb{E}X\vert >t)$$ giảm nhanh theo $$t$$.
- **Số chiều nội tại.** Số bậc tự do hiệu dụng của một tập dữ liệu, thường $$\ll$$ số chiều $$d$$ của không gian chứa.

### Những hiểu lầm cần tránh

- Nghĩ rằng mọi hiện tượng nhiều chiều đều là "lời nguyền" (hiện tượng tập trung cũng giúp tạo ra thuật toán).
- Bỏ qua việc dữ liệu thường nằm gần các cấu trúc ít chiều.

---

## Tài liệu tham khảo

1. Vershynin — *High-Dimensional Probability*.
2. Boucheron–Lugosi–Massart — concentration.
3. Dasgupta & Gupta — JL; Ball — essay thể tích cao chiều.
4. [Toán AI]({{ site.baseurl }}/contents/vi/chapter06/06_02_Mathematics_of_AI/), [ML theory]({{ site.baseurl }}/contents/vi/chapter06/06_10_ML_Theory/), [Vận chuyển tối ưu]({{ site.baseurl }}/contents/vi/chapter06/06_09_Optimal_Transport/).

---

### Video (lộ trình gợi ý)

- Roman Vershynin, Xác suất nhiều chiều, bài giảng 1 (chính): https://www.youtube.com/watch?v=nKmYjFoiuYM
- Simons Institute, Hình học nhiều chiều và hiện tượng tập trung, phần I (nền tảng): https://www.youtube.com/watch?v=UHvT1MxFuvo
- Trang khóa học của Vershynin, đủ các bài giảng (tổng hợp): https://www.math.uci.edu/~rvershyn/teaching/hdp/hdp.html

### Bài báo và trang web (từ gói nghiên cứu)

- Vershynin — High-Dimensional Probability (book PDF via author): https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-book.html
- Wikipedia — Concentration of measure: https://en.wikipedia.org/wiki/Concentration_of_measure
- Wikipedia — Johnson–Lindenstrauss lemma: https://en.wikipedia.org/wiki/Johnson%E2%80%93Lindenstrauss_lemma
- Wikipedia — Curse of dimensionality: https://en.wikipedia.org/wiki/Curse_of_dimensionality
- Wikipedia — High-dimensional statistics: https://en.wikipedia.org/wiki/High-dimensional_statistics

### Trong tuyển tập

## Video tham khảo

- **Xem trước:** [Lecture 1](https://www.youtube.com/watch?v=nKmYjFoiuYM) (Roman Vershynin, tiếng Anh). Bài giảng mở đầu khóa Xác suất nhiều chiều của Vershynin, trình bày các hiện tượng hình học lạ ở nhiều chiều. Nên xem trước khi đọc mục 1 đến 3.
- [High Dimensional Geometry and Concentration I](https://www.youtube.com/watch?v=UHvT1MxFuvo) (Simons Institute for the Theory of Computing, tiếng Anh). Bài giảng về hình học nhiều chiều và hiện tượng tập trung độ đo. Nên xem lần thứ hai, khi đã nắm ý chính.
