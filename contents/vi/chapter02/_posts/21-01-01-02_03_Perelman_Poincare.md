---
layout: post
title: "Perelman và Giả thuyết Poincaré (Huy chương Fields 2006)"
chapter: '02'
order: 2
lang: vi
categories:
- chapter02
---

Trên mặt cầu $$S^2$$, mọi vòng dây khép kín đều co liên tục về một điểm; trên mặt xuyến $$T^2$$, vòng dây ôm quanh lỗ rỗng thì không thể co về một điểm. **Giả thuyết Poincaré** (1904) hỏi điều tương tự ở chiều $$3$$: mọi đa tạp 3 chiều đóng, liên thông và đơn liên (mọi vòng kín đều co được về một điểm) có nhất thiết đồng phôi với mặt cầu 3 chiều $$S^3$$ hay không. **Grigori Perelman** (Huy chương Fields 2006) đã giải quyết trọn vẹn bài toán — cùng giả thuyết hình học hóa của Thurston — bằng cách cho metric trên đa tạp tiến hóa theo **dòng Ricci** với phép phẫu thuật kiểm soát kỳ dị.

## 1. Câu hỏi của Poincaré: phát biểu đơn giản, nhưng rất khó

Năm 1904, Henri Poincaré hỏi (theo ngôn ngữ hiện đại):

> Nếu $$M$$ là một đa tạp 3 chiều đóng có nhóm cơ bản tầm thường, thì $$M$$ có đồng phôi với $$S^3$$ không?

"Đóng" nghĩa là compact (hữu hạn, không trải dài ra vô tận) và không có biên. "Đơn liên" nghĩa là mọi vòng kín đều co liên tục được về một điểm: $$\pi_1(M)=\{e\}$$. Mặt cầu 3 chiều $$S^3 = \{(x_1, x_2, x_3, x_4) \in \mathbb{R}^4 : x_1^2 + x_2^2 + x_3^2 + x_4^2 = 1\}$$ là tập các vector đơn vị trong $$\mathbb{R}^4$$, ví dụ mẫu của một đa tạp 3 chiều đóng và đơn liên.

![3-đa tạp đơn liên và 3-cầu]({{ site.baseurl }}/img/chapter_img/poincare_sphere_simply_connected.svg)

*Hình. Câu hỏi của Poincaré: điều kiện $$\pi_1=0$$ có buộc đa tạp phải có tô pô của $$S^3$$ không?*

### Vì sao chiều 3 đặc biệt

- **Chiều 2:** các mặt đóng định hướng được phân loại hoàn toàn theo số lỗ (giống $$g$$: cầu, bánh vòng, bánh vòng hai lỗ, ...); điều kiện đơn liên chỉ để lại mặt cầu 2 chiều $$S^2$$.
- **Chiều $$\ge 5$$:** nghe thật ngược đời, nhưng không gian nhiều chiều lại *dễ* hơn — vì có đủ "chỗ trống" để gỡ rối các đường cong tự cắt nhau. Giả thuyết Poincaré tổng quát ở chiều $$\ge 5$$ được Stephen Smale chứng minh từ năm 1961; chiều 4 được Michael Freedman chứng minh năm 1982 trong phạm trù tô pô.
- **Chiều 3** là vùng giao thoa hiểm hóc nhất: đủ chật để các nút thắt và vòng dây cản đường nhau, nhưng đủ rộng để các công cụ cổ điển dùng cho mặt 2 chiều không còn hiệu quả.

Câu hỏi này trở thành một trong **bảy Bài toán Thiên niên kỷ của Viện Clay** (2000).

---

## 2. Giả thuyết hình học hóa của Thurston: một tổng quan hơn

Một nguyên lý mạnh hơn nhiều là **giả thuyết hình học hóa của William Thurston** (thập niên 1980): mọi đa tạp 3 chiều đóng đều có thể cắt dọc theo các mặt cầu và mặt xuyến cốt yếu thành các mảnh, mỗi mảnh mang một trong **tám hình học thuần nhất** (cầu, Euclid, hyperbolic, và năm hình học khác như $$\mathrm{Nil}$$, $$\mathrm{Sol}$$, các hình học tích $$S^2 \times \mathbb{R}$$, $$H^2 \times \mathbb{R}$$, và phủ phổ dụng của $$\mathrm{SL}_2(\mathbb{R})$$).

Hãy so sánh với chiều 2: mọi mặt đóng 2 chiều chỉ cần **ba** hình học mẫu là đủ — hình học cầu ($$S^2$$, độ cong $$+1$$), hình học phẳng Euclid ($$T^2$$, độ cong $$0$$), và hình học hyperbolic (mặt có từ 2 lỗ trở lên, độ cong $$-1$$). Ở chiều 3, bức tranh phong phú hơn: một đa tạp 3 chiều có thể là sự ghép nối của nhiều mảnh mang các hình học khác nhau trong 8 hình học chuẩn của Thurston.

![Tám hình học (nhãn)]({{ site.baseurl }}/img/chapter_img/geometrization_eight.svg)

*Hình. Tám hình học mẫu của Thurston (chỉ ghi tên).*

**Quan hệ logic.**

$$
\text{Geometrization}
\;\Longrightarrow\;
\text{Giả thuyết Poincaré}.
$$

Nếu $$\pi_1(M)=0$$ thì không thể có mặt xuyến cốt yếu hay mảnh hyperbolic nào (vì các cấu trúc đó luôn sinh ra những vòng dây không co được về một điểm); mô hình đóng, đơn liên duy nhất còn lại trong tám hình học là hình học cầu, do đó $$M\cong S^3$$.

---

### Video ngắn 1: Perelman & Giả thuyết Poincaré (Tổng quan)

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/perelman-poincare_vi.mp4"></video>
</div>

Video dài khoảng 2 phút 6 giây (có thuyết minh tiếng Việt giọng Algenib): câu hỏi Poincaré 1904, giả thuyết hình học hóa Thurston với 8 mô hình hình học, dòng Ricci có phẫu thuật, và cột mốc từ chối giải Fields 2006.

## 3. Dòng Ricci của Hamilton: tính tay trên hai ví dụ mẫu

Năm 1982, Richard Hamilton đưa ra **dòng Ricci**: làm biến dạng metric $$g(t)$$ theo phương trình

$$
\frac{\partial}{\partial t} g_{ij} = -2 R_{ij}.
$$

Hãy tự kiểm tra phương trình này bằng tay trên đúng **hai hình dạng cơ bản nhất** của 3 chiều để thấy vì sao dòng Ricci lại tự sinh ra điểm kỳ dị:

### Ví dụ cầm tay 1: Mặt cầu 3 chiều $$S^3$$ co đều về một điểm
Giả sử tại thời điểm $$t$$, đa tạp là mặt cầu tròn bán kính $$r(t)$$ với metric $$g(t) = r(t)^2\, g_{\text{đơn vị}}$$. Một tính chất cơ bản của hình học vi phân là độ cong Ricci của mặt cầu $$n$$ chiều đơn vị bằng $$(n-1)\, g_{\text{đơn vị}}$$ (và **không đổi** khi nhân metric với hằng số $$r^2$$). Với $$n = 3$$, ta có $$\operatorname{Ric}\bigl(g(t)\bigr) = 2\, g_{\text{đơn vị}}$$. Thay vào phương trình dòng Ricci:

$$
\frac{d}{dt}\bigl(r(t)^2\bigr)\, g_{\text{đơn vị}} \;=\; -2 \cdot 2\, g_{\text{đơn vị}} \;\Longrightarrow\; \frac{d}{dt}\bigl(r^2\bigr) = -4.
$$

Lấy tích phân ngay lập tức cho nghiệm chính xác:

$$
r(t) = \sqrt{r_0^2 - 4t}.
$$

Mặt cầu 3 chiều bán kính ban đầu $$r_0$$ co tròn đều đặn và **biến mất thành một điểm** tại đúng thời điểm $$T = r_0^2 / 4$$

### Ví dụ cầm tay 2: Cái cổ hình trụ $$S^2 \times \mathbb{R}$$ và hiện tượng thắt cổ chai
Bây giờ xét một **cái cổ hình trụ** $$S^2(r) \times \mathbb{R}$$ với metric $$g(t) = r(t)^2\, g_{S^2} + dx^2$$.
- Dọc theo trục thẳng $$\mathbb{R}$$, độ cong bằng $$0$$ nên thành phần $$dx^2$$ **giữ nguyên không đổi**.
- Trên mặt cắt ngang là mặt cầu 2 chiều $$S^2$$ ($$n = 2$$), độ cong Ricci là $$(2 - 1)\, g_{S^2} = g_{S^2}$$.

Thay vào dòng Ricci, ta được $$\frac{d}{dt}(r^2) = -2 \implies r(t) = \sqrt{r_0^2 - 2t}$$ Cái cổ hình trụ giữ nguyên chiều dài nhưng bán kính co về $$0$$ sau thời gian $$T = r_0^2 / 2$$. Nếu hai đầu quả tạ là hai mặt cầu lớn bán kính $$R_0 \gg r_0$$ (cần thời gian $$R_0^2/4$$ mới co xong), thì **cái cổ ở giữa sẽ thắt đứt thành điểm kỳ dị trước khi hai đầu kịp co xong**.

![Sơ đồ Ricci flow làm mượt]({{ site.baseurl }}/img/chapter_img/ricci_flow_smoothing.svg)

*Hình. Phác thảo: một hình học không đều biến đổi dần về mô hình chuẩn khi dòng còn trơn.*

### Hamilton đạt được gì — và kẹt ở đâu suốt 20 năm?
Hamilton chứng minh dòng Ricci luôn tồn tại trong thời gian ngắn, và nếu đa tạp 3 chiều đóng ban đầu có **độ cong Ricci dương chặt** khắp nơi thì dòng Ricci chuẩn hóa sẽ làm mượt nó thành mặt cầu tròn chuẩn (từ đó suy ra đồng phôi với thương của $$S^3$$). Nhưng trên đa tạp tổng quát, sự xuất hiện của các điểm kỳ dị (như thắt cổ chai ở trên) làm phương trình cổ điển dừng lại. Suốt 20 năm, không ai loại trừ được khả năng xuất hiện những điểm kỳ dị "quái dị" (như mô hình *xì gà* bị sụp thể tích).

---

## 4. Giải thích: Perelman gỡ nút thắt dòng Ricci bằng 4 bước như thế nào?

Để hiểu trọn vẹn bước tiến lớn của Perelman (2002–2003), hãy đi chậm qua 4 bước móc nối chặt chẽ với nhau:

![Thắt cổ chai và phẫu thuật]({{ site.baseurl }}/img/chapter_img/ricci_surgery_neck.svg)

*Hình. Minh họa thắt cổ chai: độ cong tăng vọt trên một cổ hẹp; phẫu thuật cắt bỏ rồi bịt lại.*

#### Bước 1: Dùng kính hiển vi đổi tỷ lệ để nhìn sát điểm kỳ dị (Nghiệm cổ xưa)
Khi độ cong tại điểm $$x_k$$ nổ tung lên mức $$Q_k \to \infty$$ gần thời điểm kỳ dị $$T$$, ta phóng to không gian lên $$\sqrt{Q_k}$$ lần và kéo giãn thời gian lên $$Q_k$$ lần:

$$
\tilde{g}_k(s) = Q_k\, g\!\left(t_k + \frac{s}{Q_k}\right).
$$

Vì độ cong tỷ lệ nghịch với bình phương độ dài, sau khi đổi tỷ lệ thì độ cong tại tâm kính hiển vi luôn bằng đúng $$1$$, còn thời điểm bắt đầu $$t=0$$ bị đẩy lùi về $$s = -Q_k t_k \to -\infty$$. Giới hạn thu được là một **nghiệm cổ xưa** (*ancient solution*) tồn tại từ $$-\infty$$ đến $$0$$.

#### Bước 2: Phiếm hàm Entropy $$\mathcal{W}$$ và Định lý không suy biến $$\kappa$$
Trước Perelman, nỗi sợ lớn nhất là khi phóng to ở Bước 1, không gian bị **xẹp lép** thành chiều thấp hơn (thể tích quả cầu bán kính $$1$$ tiến về $$0$$ — gọi là *suy biến cục bộ*), khiến giới hạn phóng to không còn là đa tạp 3 chiều nữa.
Lấy cảm hứng từ cơ học thống kê, Perelman phát minh ra **phiếm hàm entropy $$\mathcal{W}(g, f, \tau)$$** và chứng minh nó **luôn đơn điệu tăng** dọc theo dòng Ricci:

$$
\frac{d\mathcal{W}}{dt} \;\ge\; 0.
$$

Tính đơn điệu hoạt động như một mũi tên thời gian bất khả đảo ngược: nếu một vùng không gian bị xẹp thể tích quá nhanh trong khi độ cong vẫn bị chặn bởi $$r^{-2}$$, entropy $$\mathcal{W}$$ sẽ buộc phải tụt xuống $$-\infty$$ — mâu thuẫn. Từ đó Perelman suy ra **Định lý không suy biến $$\kappa$$**: hễ độ cong bị chặn bởi $$r^{-2}$$ trên quả cầu bán kính $$r$$, thì thể tích quả cầu đó luôn $$\ge \kappa r^3$$. Mô hình "xì gà" bị loại bỏ hoàn toàn.

#### Bước 3: Phân loại mọi điểm kỳ dị và thực hiện Phẫu thuật
Nhờ không bị sụp thể tích, Perelman phân loại được mọi nghiệm cổ xưa 3 chiều (**định lý về lân cận chuẩn tắc**): bất kỳ chỗ nào độ cong sắp nổ tung thì dưới kính hiển vi chỉ có thể trông giống đúng một trong ba hình: mặt cầu tròn đang co, cái cổ trụ $$S^2 \times \mathbb{R}$$, hoặc cái mũ tròn.
Khi cái cổ trụ đã thắt đủ mảnh, ta tạm dừng dòng Ricci, **cắt** dọc theo mặt cắt ngang $$S^2$$, bỏ đi phần cổ kỳ dị, **bịt** hai đầu cắt bằng hai cái mũ tròn chuẩn, rồi tiếp tục chạy dòng Ricci trên đa tạp mới. Perelman chứng minh tinh tế rằng trên đa tạp 3 chiều đóng, trong mọi khoảng thời gian hữu hạn chỉ cần thực hiện **hữu hạn lần phẫu thuật** (không bao giờ xảy ra thảm họa tích tụ vô hạn ca mổ).

#### Bước 4: Đọc ra tô pô — Tắt hẳn sau thời gian hữu hạn (Poincaré) và Phân tách dài hạn (Thurston)
- **Khi $$\pi_1(M) = 0$$ (Giả thuyết Poincaré):** Perelman chứng minh dòng Ricci có phẫu thuật **tắt hẳn sau thời gian hữu hạn** (mọi mảnh đều co thành mặt cầu tròn rồi biến mất.). Lần ngược lại hữu hạn bước cắt cổ (phép phẫu thuật chính là đảo ngược của phép nối hai đa tạp bằng một cái ống — tổng liên thông), đa tạp ban đầu chỉ có thể là tổng liên thông của các mặt cầu $$S^3$$, tức chính là $$S^3$$
- **Với đa tạp 3 chiều đóng tổng quát:** Cho $$t \to \infty$$, không gian tự tách thành các mảnh "dày" hội tụ về hình học **hyperbolic** và các mảnh "mỏng" là đa tạp đồ thị, hoàn tất trọn vẹn **giả thuyết hình học hóa Thurston**.

Tóm tắt mạch chứng minh:

$$
\text{Đa tạp } M
\;\xrightarrow{\text{Ricci flow}}\;
\text{Kỳ dị}
\;\xrightarrow{\text{Entropy } \mathcal{W} + \kappa\text{-noncollapsing}}\;
\text{Cổ } S^2\times\mathbb{R}
\;\xrightarrow{\text{Phẫu thuật hữu hạn}}\;
\text{8 hình học Thurston } (\Rightarrow S^3).
$$

---

### Video ngắn 2: Dòng Ricci, Phóng to & Phẫu thuật

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/perelman-ricci-surgery_vi.mp4"></video>
</div>

Video dài khoảng 1 phút 10 giây (có thuyết minh tiếng Việt giọng Algenib): cơ chế truyền nhiệt hình học của dòng Ricci, phép phóng to tại điểm kỳ dị cho mô hình cổ S² × ℝ, và quy trình phẫu thuật cắt cổ — bịt mũ diễn ra hữu hạn lần.

### Video ngắn 3: Phiếm hàm Entropy & Tính không suy biến κ

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/perelman-entropy-kappa_vi.mp4"></video>
</div>

Video dài khoảng 57 giây (có thuyết minh tiếng Việt giọng Algenib): vai trò của đại lượng đơn điệu (entropy W, thể tích rút gọn) và định lý không suy biến κ ngăn không gian sụp thể tích khi phóng to.

---

## 5. Các bài đăng trên arXiv và quá trình kiểm chứng

Ba bài nổi tiếng trên arXiv:

1. *The entropy formula…* (math/0211159, 2002).  
2. *Ricci flow with surgery…* (math/0303109, 2003).  
3. *Finite extinction time…* (math/0307245, 2003).

Các bài này cực kỳ ngắn gọn so với độ sâu của lập luận. Cộng đồng toán học đã dành nhiều năm viết các bản trình bày chi tiết từng bước để kiểm tra mọi mắt xích:

- ghi chú của Kleiner–Lott;
- sách *Ricci Flow and the Poincaré Conjecture* của Morgan–Tian;
- bản trình bày của Cao–Zhu (và các làm rõ sau đó trong tài liệu);
- nhiều khóa giảng trên thế giới.

**Quá trình kiểm chứng**, với các bản viết độc lập kiểm tra kỹ các bài trên arXiv, là một phần trong câu chuyện bài toán Clay được công nhận là đã giải.

![Dòng thời gian]({{ site.baseurl }}/img/chapter_img/perelman_timeline.svg)

*Hình. Một số mốc chọn lọc, từ Poincaré (1904) đến quyết định về Huy chương Fields 2006.*

---

## 6. Đã chứng minh được gì: phát biểu cẩn thận

<div class="textbook-theorem" markdown="1">
**Định lý (Perelman, 2002–2003; các bản chi tiết do những người khác viết).**  
Giả thuyết hình học hóa của Thurston là đúng: mọi đa tạp 3 chiều đóng, định hướng được đều phân tách một cách tự nhiên thành các mảnh hình học thuộc tám kiểu mô hình.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả.** Giả thuyết Poincaré là đúng: mọi đa tạp 3 chiều đóng, đơn liên đều đồng phôi với $$S^3$$.
</div>

### Lưu ý cho chính xác

- Định lý **chính** là hình học hóa, không "chỉ là Poincaré".
- Perelman **từ chối** Huy chương Fields (ICM Madrid 2006) và sau đó từ chối Giải thưởng Thiên niên kỷ của Clay.
- Lý thuyết của Hamilton là nền tảng không thể thiếu; Perelman hoàn tất chương trình đó chứ không thay thế nó.
- Tài liệu chuẩn ghi nhận chứng minh thuộc về Perelman, với các bản trình bày chi tiết của những tác giả kể trên, chứ không phải một "bài báo cuối cùng" theo kiểu truyền thống.

---

## 7. Vì sao kết quả này quan trọng hơn một giả thuyết đơn lẻ

- Cho thấy **phương trình đạo hàm riêng hình học phi tuyến** có thể giải một bài toán thuần tô pô ở tầm Bài toán Thiên niên kỷ.
- Entropy, tính không suy biến và phẫu thuật đã định hình lại ngành giải tích hình học.
- Thay đổi cách cộng đồng tiếp nhận lời giải cho các giả thuyết lớn: bài đăng trên arXiv cùng với sự kiểm chứng của cộng đồng có thể khép lại một bài toán Clay.

**Nghịch lý đáng nhớ:** Tô pô hỏi một câu có/không về tính đồng phôi, nhưng lời giải không hề dựng một phép đồng phôi bằng tay. Thay vào đó, ta đặt một thước đo tùy ý lên $$M$$, cho thước đo tiến hóa theo thời gian dưới dòng Ricci có phẫu thuật, rồi **đọc ra tô pô tĩnh từ động lực học hình học**.

---

## Hiểu lầm thường gặp (kiểm tra thông tin)

| Khẳng định | Đúng/sai | Sửa lại |
|------------|----------|---------|
| "Ông chỉ chứng minh Poincaré, không chứng minh hình học hóa." | **Sai** | Hình học hóa là định lý chính; Poincaré là hệ quả. |
| "Ông đã nhận Huy chương Fields." | **Sai** | Ông từ chối (2006). |
| "Dòng Ricci luôn hội tụ êm, không cần phẫu thuật." | **Sai** | Trong trường hợp tổng quát, phẫu thuật là thiết yếu. |
| "Chứng minh không cần đến lý thuyết có trước." | **Sai** | Nó hoàn tất chương trình của Hamilton. |
| "Giả thuyết Poincaré ở mọi số chiều đều còn mở cho đến Perelman." | **Sai** | Các chiều cao hơn phần lớn đã được giải sớm hơn; chiều 3 là trường hợp khó nổi tiếng. |

---

## Tài liệu tham khảo

### Danh sách URL đầy đủ

1. https://www.youtube.com/watch?v=GItmC9lxeco  
2. https://www.youtube.com/watch?v=hwOCqA9Xw6A  
3. https://www.youtube.com/watch?v=PwRl5W-whTs  
4. https://www.youtube.com/watch?v=7eJleW0JcKg  
5. https://arxiv.org/abs/math/0211159  
6. https://arxiv.org/abs/math/0303109  
7. https://arxiv.org/abs/math/0307245  
8. https://terrytao.wordpress.com/2008/04/01/285g-lecture-2-the-ricci-flow-approach-to-the-poincare-conjecture/  
9. https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/  
10. https://www.claymath.org/millennium-problems/poincare-conjecture/  
11. https://www.numberphile.com/videos/poincar-conjecture  
12. https://www.numberphile.com/videos/ricci-flow  
13. https://en.wikipedia.org/wiki/Poincar%C3%A9_conjecture  
14. https://en.wikipedia.org/wiki/Grigori_Perelman  
15. https://math.berkeley.edu/~lott/ricciflow/perelman.html  
16. https://en.wikipedia.org/wiki/Ricci_flow  
17. https://en.wikipedia.org/wiki/Geometrization_conjecture  

### Bộ tư liệu nghiên cứu

1. **G. Perelman** (2002). *The entropy formula…*. [arXiv:math/0211159](https://arxiv.org/abs/math/0211159).  
2. **G. Perelman** (2003). *Ricci flow with surgery…*. [arXiv:math/0303109](https://arxiv.org/abs/math/0303109).  
3. **G. Perelman** (2003). *Finite extinction time…*. [arXiv:math/0307245](https://arxiv.org/abs/math/0307245).  
4. **R. S. Hamilton** (1982). Three-manifolds with positive Ricci curvature.  
5. **W. P. Thurston.** Chương trình hình học hóa / các ghi chú về đa tạp 3 chiều.  
6. **J. Morgan & G. Tian.** *Ricci Flow and the Poincaré Conjecture*.  
7. **B. Kleiner & J. Lott.** Ghi chú về các bài của Perelman.  
8. **H.-D. Cao & X.-P. Zhu.** Bản trình bày (nên đọc kèm các làm rõ sau đó trong tài liệu).  
9. **Clay Mathematics Institute.** Giải thưởng Thiên niên kỷ — Poincaré.  
10. **IMU / ICM 2006.** Huy chương Fields 2006 (Perelman từ chối).  

*Ghi chú.* Các thông tin lịch sử và việc ghi nhận công lao theo các nguồn chuẩn (arXiv; Clay/IMU; các bản trình bày lớn). Các hình là minh họa sư phạm, không phải mô phỏng tính toán dòng Ricci.

---

## Video tham khảo

- **Xem trước:** [Poincaré Conjecture - Numberphile](https://www.youtube.com/watch?v=GItmC9lxeco) — Numberphile, tiếng Anh. Giới thiệu giả thuyết Poincaré bằng hình ảnh trực quan; nên xem trước khi đọc bài.
- [Ricci Flow - Numberphile](https://www.youtube.com/watch?v=hwOCqA9Xw6A) — Numberphile, tiếng Anh. Giải thích ý tưởng của dòng Ricci; nên xem sau khi đã nắm ý chính của bài.
- [Poincare Conjecture and Ricci Flow &#124; A Million Dollar Problem in Topology](https://www.youtube.com/watch?v=PwRl5W-whTs) — Aleph 0, tiếng Anh. Xem thêm sau hai video trên; tổng quan về giả thuyết Poincaré và dòng Ricci.
