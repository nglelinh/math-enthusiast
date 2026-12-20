---
layout: post
title: "10-08: Năm 2026, năm toán học thay đổi"
chapter: '10'
order: 9
lang: vi
categories: [chapter10]
---

Ngày 19/12/2026, [Quanta Magazine đăng video *The Year Mathematics Changed Forever*](https://youtu.be/PFJg8_-cTds), dài 28 phút, điểm lại chuỗi kết quả mà các hệ thống trí tuệ nhân tạo (AI) tạo ra trong năm 2026. Video bắt đầu từ một bài toán của Paul Erdős về tập nguyên thủy, đi qua việc bác bỏ giả thuyết khoảng cách đơn vị, cuộc chạy đua quanh phương trình Navier–Stokes, đợt công bố hàng trăm bản thảo ngày 6/10, và kết thúc ở chứng minh [giả thuyết Riemann]({{ site.baseurl }}/contents/vi/chapter01/01_02_Riemann_Hypothesis/) công bố ngày 20/11/2026. Bài viết này trình bày phần toán học của từng kết quả, đối chiếu với các nguồn gốc, và ghi lại phản ứng của cộng đồng toán học.

![Các mốc chính của toán học và AI năm 2026]({{ site.baseurl }}/img/chapter_img/ai_math_2026_timeline_vi.svg)

*Hình 1. Các mốc chính được nhắc tới trong video, kèm hai mốc kiểm chứng sau đó.*

---

## 1. Tháng 4/2026: bài toán Erdős 1196 về tập nguyên thủy

<div class="textbook-definition" markdown="1">
**Định nghĩa (Tập nguyên thủy).** Một tập $$A$$ các số nguyên dương được gọi là **tập nguyên thủy** nếu không có hai phần tử phân biệt nào của $$A$$ chia hết cho nhau.
</div>

Mọi tập gồm toàn [số nguyên tố]({{ site.baseurl }}/contents/vi/chapter05/05_02_Euclid_Infinite_Primes/) đều là tập nguyên thủy, nên khái niệm này mở rộng tính chất "không chia hết cho nhau" từ một số sang một tập hợp. Với một tập nguyên thủy $$A$$, người ta xét tổng

$$
\sum_{a \in A} \frac{1}{a \log a}.
$$

[Bài toán Erdős 1196](https://www.erdosproblems.com/1196), do Erdős, Sárközy và Szemerédi đặt ra, hỏi: nếu $$A \subset [x, \infty)$$ là tập nguyên thủy thì tổng trên có bị chặn bởi $$1 + o(1)$$ khi $$x \to \infty$$ hay không. [Jared Duker Lichtman](https://arxiv.org/abs/2202.02384) đã chứng minh cận $$e^{\gamma}\,\pi/4 + o(1) \approx 1{,}399 + o(1)$$, nhưng cận $$1$$ vẫn chưa đạt được.

[Tháng 4/2026](https://www.scientificamerican.com/article/amateur-armed-with-chatgpt-vibe-maths-a-60-year-old-problem/), Liam Price, một người không được đào tạo toán chuyên sâu, đưa bài toán cho GPT-5.4 Pro và nhận được một lời giải sau khoảng hơn một giờ. Kevin Barreto, cộng tác viên của Price, chuyển kết quả cho các chuyên gia. Lichtman đọc kỹ từng dòng và thấy lời giải không chỉ đúng mà còn chứa một cách tiếp cận có thể dùng lại: thay vì đi sâu vào phân tích các phần tử ra thừa số nguyên tố, lời giải viết lại bài toán ngay từ đầu theo một hướng khác.

<div class="textbook-theorem" markdown="1">
**[Định lý (GPT-5.4 Pro, 2026)](https://arxiv.org/abs/2605.00301).** Với mọi tập nguyên thủy $$A \subset \mathbb{N}$$ và mọi $$x > 1$$,

$$
\sum_{\substack{a \in A \\ a > x}} \frac{1}{a \log a} \;\le\; 1 + O\!\left(\frac{1}{\log x}\right).
$$
</div>

Theo Terence Tao, những người làm bài toán trước đó đều bắt đầu bằng cùng một dãy bước, và "tập thể đã rẽ nhầm ngay ở bước đầu". Phần toán học của bài toán, từ định nghĩa tập nguyên thủy và định lý Erdős năm 1935 đến giả thuyết tập nguyên thủy và bài toán 1196, được trình bày trong bài [Các bài toán của Paul Erdős về tập nguyên thủy]({{ site.baseurl }}/contents/vi/chapter10/10_09_Erdos_Primitive_Sets/).

---

## 2. Tháng 5/2026: giả thuyết khoảng cách đơn vị bị bác bỏ

[Ngày 20/5/2026, OpenAI công bố](https://openai.com/index/model-disproves-discrete-geometry-conjecture/) một mô hình nội bộ đã bác bỏ giả thuyết khoảng cách đơn vị trên mặt phẳng, bài toán Erdős đặt ra năm 1946. Bài toán này thuộc [hình học tổ hợp]({{ site.baseurl }}/contents/vi/chapter02/02_11_Modern_Combinatorics_Geometry/), ngành nghiên cứu các cấu hình rời rạc bằng công cụ hình học và tổ hợp.

<div class="textbook-definition" markdown="1">
**Bài toán khoảng cách đơn vị.** Gọi $$u(n)$$ là số lớn nhất các cặp điểm cách nhau đúng một đơn vị trong một tập $$n$$ điểm trên mặt phẳng. Bài toán hỏi $$u(n)$$ tăng nhanh đến đâu theo $$n$$.
</div>

Ba điểm thẳng hàng cho 2 cặp, tam giác đều cho 3 cặp. Đặt $$n$$ điểm trên một đường thẳng cho $$n - 1$$ cặp. Erdős xét lưới vuông được co giãn hợp lý và thu được

$$
u(n) \;\ge\; n^{\,1 + C/\log\log n}
$$

với một hằng số $$C > 0$$. Vì $$\log\log n \to \infty$$, số mũ chỉ lớn hơn $$1$$ một lượng tiến về $$0$$. Erdős dự đoán không cấu hình nào làm tốt hơn đáng kể.

<div class="textbook-statement" markdown="1">
**Giả thuyết khoảng cách đơn vị (Erdős).** $$u(n) = n^{1 + o(1)}$$, tức là $$u(n)/n^{1+\varepsilon} \to 0$$ với mọi $$\varepsilon > 0$$.
</div>

Cận trên tốt nhất đã biết, $$u(n) = O(n^{4/3})$$, do Spencer, Szemerédi và Trotter chứng minh năm 1984 và về cơ bản không thay đổi từ đó.

![Ba điểm thẳng hàng, tam giác đều và lưới vuông cùng các cặp cách nhau một đơn vị]({{ site.baseurl }}/img/chapter_img/unit_distance_configs_vi.svg)

*Hình 2. Các cấu hình đơn giản trong bài toán khoảng cách đơn vị. Đoạn màu đỏ nối các cặp cách nhau đúng một đơn vị.*

<div class="textbook-theorem" markdown="1">
**[Định lý (mô hình nội bộ của OpenAI, 2026)](https://openai.com/index/model-disproves-discrete-geometry-conjecture/).** Tồn tại $$\delta > 0$$ sao cho $$u(n) \ge n^{1+\delta}$$ với vô hạn giá trị $$n$$. Do đó giả thuyết khoảng cách đơn vị sai.
</div>

Chứng minh gốc không cho $$\delta$$ tường minh; [Will Sawin](https://arxiv.org/abs/2605.20579) (Princeton) sau đó chỉ ra có thể lấy $$\delta = 0{,}014$$.

**Công cụ từ lý thuyết số đại số.** Cấu hình của Erdős có thể hiểu qua vành số nguyên Gauss $$\mathbb{Z}[i] = \{a + bi : a, b \in \mathbb{Z}\}$$. Chứng minh mới thay $$\mathbb{Z}[i]$$ bằng các trường số đại số có nhiều đối xứng hơn, cho nhiều hiệu có độ dài đơn vị hơn. Để bảo đảm các trường số cần thiết tồn tại, lập luận dùng **tháp trường lớp** và **lý thuyết Golod–Shafarevich**; năm 1964, Golod và Shafarevich chứng minh rằng có những tháp trường lớp vô hạn. Các điểm được dựng trong không gian nhiều chiều rồi chiếu về mặt phẳng, và số cặp cách nhau một đơn vị vượt cận mà Erdős dự đoán. Một nhóm nhà toán học bên ngoài đã kiểm tra chứng minh và [viết một bài đi kèm](https://arxiv.org/abs/2605.20695) giải thích lập luận.

Noga Alon nhận xét rằng việc đáp số đúng không phải $$n^{1+o(1)}$$ là điều bất ngờ. Tim Gowers viết trong [bài đi kèm](https://arxiv.org/abs/2605.20695) rằng kết quả là "a milestone in AI mathematics".

---

## 3. Tháng 9/2026: phương trình Euler và Navier–Stokes

[Phương trình Navier–Stokes]({{ site.baseurl }}/contents/vi/chapter01/01_05_Navier_Stokes/) mô tả chuyển động của chất lỏng không nén được. Với vận tốc $$u(x,t)$$ và áp suất $$p(x,t)$$,

$$
\partial_t u + (u \cdot \nabla) u = -\nabla p + \nu \Delta u + f, \qquad \nabla \cdot u = 0,
$$

trong đó $$\nu > 0$$ là độ nhớt và $$f$$ là ngoại lực. Khi $$\nu = 0$$ ta được phương trình Euler cho chất lỏng lý tưởng không có ma sát trong.

<div class="textbook-statement" markdown="1">
**Bài toán Thiên niên kỷ Navier–Stokes (Viện Clay, 2000).** Với dữ liệu ban đầu trơn, phân kỳ bằng không, hỏi nghiệm của phương trình Navier–Stokes ba chiều có luôn tồn tại và giữ trơn với mọi thời gian hay không, hoặc có dữ liệu làm nghiệm phát triển kỳ dị (chẳng hạn vận tốc trở nên không bị chặn) trong thời gian hữu hạn.
</div>

Từ năm 2023, Diego Córdoba và Luis Martínez-Zoroa xây dựng một chương trình tạo kỳ dị cho các phương trình chất lỏng. Chiến lược là dựng dòng chảy theo từng tầng: mỗi tầng là một nhiễu động tần số cao hơn, được tầng trước khuếch đại, tạo thành một **thác** gồm vô hạn tầng tiến tới thời điểm bùng nổ; ngoại lực được chọn để giữ cho các tầng tương tác trong tầm kiểm soát và để ngoại lực vẫn trơn.

Mùa xuân 2026, Tristan Buckmaster (Đại học New York) và Levent Alpöge (Anthropic) dùng nhiều tác tử AI để phát triển chiến lược này. Theo video, AI sửa ngoại lực để điều khiển dòng chảy, nhờ đó thác tiếp tục qua một chất lỏng trơn cho tới khi tạo ra kỳ dị. [Ngày 7/9/2026, hai tác giả công bố](https://terrytao.wordpress.com/2026/09/07/finite-time-blowup-with-smooth-forcing-term-for-the-incompressible-porous-medium-boussinesq-and-incompressible-euler-equations/) kết quả bùng nổ trong thời gian hữu hạn với ngoại lực trơn cho phương trình môi trường xốp không nén được, phương trình Boussinesq hai chiều và phương trình Euler ba chiều không nén được. [Terence Tao viết trên blog](https://terrytao.wordpress.com/2026/09/07/finite-time-blowup-with-smooth-forcing-term-for-the-incompressible-porous-medium-boussinesq-and-incompressible-euler-equations/) cùng ngày rằng các tác giả đã phải viết lại bản thảo từ những gì họ gọi là "bản viết tệ nhất chúng tôi từng thấy trong lịch sử toán học".

[Ngày 8/9/2026, OpenAI công bố một chứng minh](https://openai.com/index/navier-stokes-solution/), kèm bản hình thức hóa trong Lean, rằng một chất lỏng ban đầu đứng yên và trơn, chịu một ngoại lực trơn, có thể phát triển kỳ dị trong thời gian hữu hạn, với năng lượng hữu hạn trong suốt quá trình. Theo OpenAI, kết quả này giải quyết các phát biểu (C) và (D) trong [phát biểu chính thức của bài toán Thiên niên kỷ](https://www.claymath.org/millennium/navier-stokes-equation/), và hệ thống đã dùng khoảng 10.000 tác tử AI. Video cho biết chứng minh dựng một dòng xoáy vừa cuộn vào trong vừa bị kéo giãn; khi vùng trung tâm co lại, vận tốc tăng và trở nên không bị chặn trong thời gian hữu hạn.

<div class="textbook-statement" markdown="1">
**Tranh chấp quyền ưu tiên.** Khoảng 12 giờ trước thông báo của OpenAI, Buckmaster cho biết tiến triển của ông và Alpöge có thể đã bị lộ sang OpenAI. OpenAI nói công việc bắt đầu từ ngày 1/9 sau một tin đồn, và kết quả của họ không chịu ảnh hưởng từ dữ liệu người dùng. Ngày 11/9, 28 người đoạt Huy chương Fields ký tuyên bố [*A Severe Misalignment of AI in Mathematics*](https://mathandai.org/). [Viện Clay (11/9/2026)](https://www.claymath.org/news/navier-stokes-announcement/) cho biết đang theo dõi các thông báo và sẽ đánh giá theo quy trình xét giải vốn không vội vàng.
</div>

[Quanta đưa tin ngày 20/11/2026](https://www.quantamagazine.org/updates/transformation/a-claimed-proof-of-the-riemann-hypothesis/) rằng Alpöge và Buckmaster còn công bố một kết quả về Navier–Stokes trong đó kỳ dị xuất hiện ngay cả khi không có ngoại lực.

---

## 4. Ngày 6/10/2026: 722 bản thảo và giả thuyết quasi-Riemann

[Ngày 6/10/2026, OpenAI đăng 722 bản thảo](https://github.com/openai/math), xếp vào 372 chủ đề, trên GitHub, với các kết quả được cho là giải quyết nhiều bài toán mở trong đại số, lý thuyết số, khoa học máy tính lý thuyết, logic, xác suất và tô pô. [Trong vòng một ngày, 3 bài bị rút lại và 14 bài được sửa](https://en.wikipedia.org/wiki/OpenAI_bulk_release_of_mathematical_papers). Khoảng một nửa số bản thảo đi kèm chứng minh được [Lean]({{ site.baseurl }}/contents/vi/chapter10/10_00_Tong_quan/) kiểm tra; việc đối chiếu phát biểu trong mã Lean với phát biểu trong bài vẫn phải làm thủ công.

Video nhắc tới một nghiên cứu sinh tiến sĩ ở Caltech đã xây dựng luận án quanh giả thuyết $$p_c < p_u$$ trong [lý thuyết thấm (percolation)]({{ site.baseurl }}/contents/vi/chapter02/02_28_Smirnov_Percolation/), và thấy một bản thảo trong đợt công bố này tuyên bố chứng minh chính giả thuyết đó.

### Giả thuyết quasi-Riemann

[Hàm zeta Riemann]({{ site.baseurl }}/contents/vi/chapter01/01_11_Riemann_Euler_Zeta_Lean/) $$\zeta(s)$$ có các không điểm không tầm thường nằm trong dải tới hạn $$0 < \operatorname{Re}(s) < 1$$. Giả thuyết Riemann nói rằng tất cả chúng nằm trên đường $$\operatorname{Re}(s) = 1/2$$.

<div class="textbook-statement" markdown="1">
**Giả thuyết quasi-Riemann (kết quả được công bố ngày 6/10/2026).** Hàm $$\zeta(s)$$ và mọi hàm $$L$$ Dirichlet không có không điểm trong nửa mặt phẳng $$\operatorname{Re}(s) > 7/8$$. Vì các không điểm không tầm thường đối xứng qua đường $$\operatorname{Re}(s) = 1/2$$, chúng đều nằm trong dải $$1/8 \le \operatorname{Re}(s) \le 7/8$$.
</div>

Theo video, lập luận dựa trên một chiến lược Henrik Iwaniec đề xuất năm 2002 và dùng hàm Möbius $$\mu(n)$$: $$\mu(n) = 0$$ nếu $$n$$ chia hết cho bình phương một số nguyên tố, còn lại $$\mu(n) = (-1)^k$$ nếu $$n$$ là tích của $$k$$ số nguyên tố phân biệt. Nếu các dấu cộng và trừ triệt tiêu nhau đủ mạnh, có thể loại trừ không điểm của $$\zeta$$ trong một số vùng. Các nhà toán học nhận xét rằng chứng minh không dùng kỹ thuật mới, mà kết hợp các bước đã biết theo một cách trước đó chưa ai ghép được.

![Dải tới hạn với dải 1/8 đến 7/8 của giả thuyết quasi-Riemann và đường 1/2 của giả thuyết Riemann]({{ site.baseurl }}/img/chapter_img/quasi_rh_strip_vi.svg)

*Hình 3. Dải tới hạn. Kết quả quasi-Riemann thu hẹp vùng có thể chứa không điểm về dải $$1/8 \le \operatorname{Re}(s) \le 7/8$$; giả thuyết Riemann đặt tất cả trên đường $$\operatorname{Re}(s) = 1/2$$.*

---

## 5. Ngày 20/11/2026: giả thuyết Riemann

[Sáng 20/11/2026, Levent Alpöge đăng trên trang cá nhân một bài bốn trang](https://alpo.ge/remark.pdf), mở đầu bằng câu: *"I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis."* Kèm theo là khoảng 17 triệu dòng mã Lean, chứng minh giả thuyết Riemann và dạng mở rộng của nó, giả thuyết Riemann tổng quát (GRH) cho các hàm $$L$$ Dirichlet.

<div class="textbook-statement" markdown="1">
**Giả thuyết Riemann (Riemann, 1859).** Mọi không điểm không tầm thường của $$\zeta(s)$$ đều có phần thực bằng $$1/2$$.
</div>

**Kiểm chứng.** [Ngày 21/11/2026, Lean FRO và Mathlib Initiative tuyên bố](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) có đầy đủ cơ sở tin rằng chứng minh đúng: phát biểu được chứng minh trùng với định nghĩa `RiemannHypothesis` có sẵn trong [Mathlib]({{ site.baseurl }}/contents/vi/chapter10/10_05_Mathlib_Ecosystem/), thư viện biên dịch được, và bản xuất của chứng minh được nhiều bộ kiểm tra độc lập chấp nhận, chỉ dùng ba tiên đề chuẩn của Lean (xem [nhân kiểm chứng của Lean 4]({{ site.baseurl }}/contents/vi/chapter10/10_02_Dependent_Types/)). [Andrew Sutherland (MIT)](https://math.mit.edu/~drew/grh/) là người đầu tiên biên dịch lại thư viện. Ngày 25/11, Luke Sernau cùng đồng nghiệp công bố một bản ngắn hơn nhiều, khoảng 76.000 dòng ở bản gọn, chứng minh cùng các định lý. [Viện Clay viết ngày 4/12/2026](https://www.claymath.org/news/millennium-prize-problems-update/) rằng thông báo là "một thời điểm có ý nghĩa lịch sử rất lớn", và rằng con đường tới sự hiểu biết chặt chẽ của con người sẽ gian nan; giải thưởng chưa được trao.

Cùng ngày 20/11, [Ravi Vakil](https://math216.wordpress.com/2026/11/20/hurried-announcement-alessandro-masullo-grh/), chủ tịch Hội Toán học Hoa Kỳ, đăng một bản thảo 940 trang của Alessandro Masullo (Stanford) đề xuất một chứng minh GRH do con người viết, không dùng AI. Bản thảo này vẫn đang được xem xét.

### Ý tưởng của chứng minh

Theo lời kể trong video, điều gây bất ngờ đầu tiên là hướng đi: thay vì bắt đầu từ các không điểm của $$\zeta(s)$$, chứng minh bắt đầu từ việc đếm số nguyên tố (xem thêm [Số nguyên tố có dự đoán được không?]({{ site.baseurl }}/contents/vi/chapter07/07_04_Explore_Prime_Predictability/)).

- **Gauss và Chebyshev.** Trong thập niên 1790, Gauss nhận thấy số số nguyên tố không vượt quá $$x$$ xấp xỉ $$x/\log x$$. Khoảng nửa thế kỷ sau, Chebyshev dùng phân tích ra thừa số nguyên tố để chứng minh $$\pi(x)$$ nằm trong một khoảng quanh ước lượng đó, với sai số tương đối cỡ 10%.
- **Sai số và không điểm.** Định lý số nguyên tố cho số hạng chính; giả thuyết Riemann tương đương với việc sai số nhỏ tới mức $$\pi(x) = \operatorname{li}(x) + O\!\left(\sqrt{x}\,\log x\right)$$.
- **Hàm theta của dàn.** Một hàm theta của dàn có các hệ số đếm số điểm của dàn nằm trên các mặt cầu. Chứng minh khai thác đối xứng của một số dàn để dựng ra những số mà một phần các thừa số nguyên tố đã biết trước khi tính.
- **Nâng theta.** Kỹ thuật nâng theta chuyển một họ dàn sang họ dàn khác trong số chiều cao hơn; mỗi lần nâng buộc một số số nguyên tố xuất hiện làm thừa số, khuếch đại phần đóng góp của chúng.

Theo video, ý tưởng của Chebyshev kết hợp với hàm theta và phép nâng theta cho cận đủ chính xác về số lượng số nguyên tố để suy ra giả thuyết Riemann. Cộng đồng vẫn đang tìm hiểu chi tiết cách các cận này được chứng minh.

---

## 6. Phản ứng của cộng đồng

Video ghi lại cả sự phấn khích lẫn sự mất mát. Nhiều nhà toán học nói họ không ngờ được thấy những bài toán này được giải trong đời mình. Cùng lúc, các bản thảo do AI viết thường khó đọc; một số nhà toán học mô tả chúng giống dữ liệu thực nghiệm hơn là lời chứng minh viết cho người đọc. Maksym Radziwill nhận xét rằng mục đích của toán học là trả lời câu hỏi "vì sao", còn một chứng minh chỉ gồm mã Lean không trả lời câu hỏi đó.

[Jacob Tsimerman]({{ site.baseurl }}/contents/vi/chapter02/02_14_Tsimerman_Arithmetic/), một trong bốn người đoạt Huy chương Fields năm 2026, cho biết sau đó ông chuyển hướng sang an toàn AI. Một số nghiên cứu sinh và nhà nghiên cứu trẻ cân nhắc rời ngành. Video kết thúc bằng nhận định rằng toán học đã thay đổi hoàn toàn nhưng vẫn có một tương lai sôi động, và rằng con người cùng máy móc có thể làm được nhiều hơn mỗi bên làm riêng.

---

## Tài liệu tham khảo

- Quanta Magazine, *The Year Mathematics Changed Forever* (video, 19/12/2026): [youtu.be/PFJg8_-cTds](https://youtu.be/PFJg8_-cTds).
- T. F. Bloom, *Erdős Problem #1196*: [erdosproblems.com/1196](https://www.erdosproblems.com/1196).
- J. Howlett, *Amateur armed with ChatGPT 'vibe maths' a 60-year-old problem*, Scientific American (24/4/2026): [scientificamerican.com](https://www.scientificamerican.com/article/amateur-armed-with-chatgpt-vibe-maths-a-60-year-old-problem/).
- OpenAI, *An OpenAI model has disproved a central conjecture in discrete geometry* (20/5/2026): [openai.com](https://openai.com/index/model-disproves-discrete-geometry-conjecture/).
- T. Tao, *Finite time blowup with smooth forcing term for the incompressible porous medium, Boussinesq, and incompressible Euler equations* (7/9/2026): [terrytao.wordpress.com](https://terrytao.wordpress.com/2026/09/07/finite-time-blowup-with-smooth-forcing-term-for-the-incompressible-porous-medium-boussinesq-and-incompressible-euler-equations/).
- OpenAI, *On the Navier–Stokes Millennium Prize Problem* (8/9/2026): [openai.com](https://openai.com/index/navier-stokes-solution/).
- Clay Mathematics Institute, *Navier-Stokes Announcement* (11/9/2026): [claymath.org](https://www.claymath.org/news/navier-stokes-announcement/).
- *OpenAI bulk release of mathematical papers*, Wikipedia: [en.wikipedia.org](https://en.wikipedia.org/wiki/OpenAI_bulk_release_of_mathematical_papers).
- Quanta Magazine, *A claimed proof of the Riemann hypothesis* (20/11/2026): [quantamagazine.org](https://www.quantamagazine.org/updates/transformation/a-claimed-proof-of-the-riemann-hypothesis/).
- Quanta Magazine, *As mathematicians race to verify AI Riemann proof, a human proof emerges* (20/11/2026): [quantamagazine.org](https://www.quantamagazine.org/updates/transformation/as-mathematicians-race-to-verify-ai-riemann-proof-a-human-proof-emerges/).
- Lean FRO và Mathlib Initiative, *Lean verification of the Riemann Hypothesis* (21/11/2026): [leanprover-community.github.io](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).
- C. Moskowitz, *The AI Riemann hypothesis proof is true, independent mathematicians confirm*, Scientific American (20/11/2026): [scientificamerican.com](https://www.scientificamerican.com/article/the-ai-riemann-hypothesis-proof-is-almost-certainly-true-independent-mathematicians-attest/).
- Clay Mathematics Institute, *Millennium Prize Problems Update* (4/12/2026): [claymath.org](https://www.claymath.org/news/millennium-prize-problems-update/).

### Bài viết liên quan

- [Tổng quan: Những bài toán lớn của toán học]({{ site.baseurl }}/contents/vi/chapter01/01_00_Tong_quan/)
- [Giả thuyết Riemann]({{ site.baseurl }}/contents/vi/chapter01/01_02_Riemann_Hypothesis/)
- [Giả thuyết Riemann: từ tích Euler đến chứng minh bằng Lean (11/2026)]({{ site.baseurl }}/contents/vi/chapter01/01_11_Riemann_Euler_Zeta_Lean/)
- [Bài toán Navier–Stokes]({{ site.baseurl }}/contents/vi/chapter01/01_05_Navier_Stokes/)
- [Euclid và Cantor: hai ý tưởng chứng minh]({{ site.baseurl }}/contents/vi/chapter05/05_02_Euclid_Infinite_Primes/)
- [Số nguyên tố có dự đoán được không?]({{ site.baseurl }}/contents/vi/chapter07/07_04_Explore_Prime_Predictability/)
- [June Huh và tổ hợp–hình học hiện đại (Huy chương Fields 2022)]({{ site.baseurl }}/contents/vi/chapter02/02_11_Modern_Combinatorics_Geometry/)
- [Percolation và mô hình Ising phẳng của Smirnov (Huy chương Fields 2010)]({{ site.baseurl }}/contents/vi/chapter02/02_28_Smirnov_Percolation/)
- [Jacob Tsimerman: O-minimality và hình học số học (Huy chương Fields 2026)]({{ site.baseurl }}/contents/vi/chapter02/02_14_Tsimerman_Arithmetic/)
- [Toán học của AI]({{ site.baseurl }}/contents/vi/chapter06/06_02_Mathematics_of_AI/)
- [Tổng quan: Lean 4 và kỷ nguyên chứng minh toán học máy kiểm chứng]({{ site.baseurl }}/contents/vi/chapter10/10_00_Tong_quan/)
- [10-02: Lý thuyết kiểu phụ thuộc và nhân kiểm chứng của Lean 4]({{ site.baseurl }}/contents/vi/chapter10/10_02_Dependent_Types/)
- [10-05: Mathlib và kiến trúc hệ thống đại số bằng typeclass]({{ site.baseurl }}/contents/vi/chapter10/10_05_Mathlib_Ecosystem/)
- [10-06: Các công trình hình thức hóa lịch sử trong toán học hiện đại]({{ site.baseurl }}/contents/vi/chapter10/10_06_Landmark_Formalizations/)
- [10-07: Lean 4, trí tuệ nhân tạo và tương lai của chứng minh toán học]({{ site.baseurl }}/contents/vi/chapter10/10_07_AI_And_Future/)
- [10-09: Các bài toán của Paul Erdős về tập nguyên thủy]({{ site.baseurl }}/contents/vi/chapter10/10_09_Erdos_Primitive_Sets/)
