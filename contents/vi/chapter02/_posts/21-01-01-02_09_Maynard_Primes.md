---
layout: post
title: "Công trình của Maynard về Số nguyên tố (Huy chương Fields 2022)"
chapter: '02'
order: 9
lang: vi
categories:
- chapter02
---
Dãy số nguyên tố càng đi xa càng thưa dần — ở vùng gần $$10^{100}$$, trung bình phải đi qua hàng trăm số tự nhiên mới gặp lại một số nguyên tố. Thế nhưng thỉnh thoảng, hai số nguyên tố vẫn đứng sát rạt cạnh nhau, chỉ cách nhau đúng $$2$$ đơn vị: $$(3, 5)$$, $$(11, 13)$$, $$(29, 31)$$, $$(101, 103)$$, và thậm chí ở tận vùng hàng trăm nghìn chữ số. Liệu những cặp "số nguyên tố sinh đôi" như thế có xuất hiện mãi mãi không?

Đó là một trong những câu hỏi cổ xưa và bướng bỉnh nhất của toán học. Suốt hàng thế kỷ, các nhà toán học thậm chí không chứng minh nổi rằng tồn tại *một hằng số hữu hạn nào đó* — dù là một tỉ. — sao cho có vô hạn cặp số nguyên tố cách nhau không quá hằng số ấy. Rồi mùa xuân năm 2013, bức tường ấy bất ngờ nứt toác khi Yitang Zhang đưa ra mốc 70 triệu; và chỉ vài tháng sau, một nghiên cứu sinh sau tiến sĩ trẻ tuổi tên là **James Maynard** (cùng lúc với Terence Tao) đã giới thiệu một chiếc sàng tinh gọn và hiệu quả đến mức kéo sập mốc ấy xuống chỉ còn vài trăm, đồng thời mở khóa hàng loạt bài toán khác về cấu trúc của số nguyên tố: khoảng cách cực lớn, số nguyên tố không chứa chữ số 7, và giả thuyết Duffin–Schaeffer trong xấp xỉ Diophantine.

Chính sự sắc bén và linh hoạt ấy đã mang về cho **James Maynard** tấm **Huy chương Fields 2022**.

**Mạch bài học:** Kiến thức cần nhớ (phương pháp sàng, kiểm tra tay chòm chấp nhận được, nguyên lý Dirichlet có trọng số) → Bước tiến lớn Zhang (2013) → Giải thích 4 bước: trọng số sàng nhiều chiều của Maynard và bài toán cực trị trên đơn hình → Khoảng cách lớn, chữ số bị hạn chế & Duffin–Schaeffer → So sánh với Green–Tao.

---

## 1. Khoảng cách giữa các số nguyên tố và cột mốc Zhang (2013)

Ký hiệu $$p_n$$ là số nguyên tố thứ $$n$$ và $$g_n = p_{n+1} - p_n$$. Theo Định lý số nguyên tố, khoảng cách trung bình quanh $$x$$ là $$\ln x \to \infty$$, nhưng trung bình lớn không hề cấm việc thỉnh thoảng hai số nguyên tố đứng cực sát nhau.

Năm 2013, **Yitang Zhang** lần đầu tiên trong lịch sử chứng minh vô điều kiện:

$$
\liminf_{n\to\infty}(p_{n+1}-p_n) \;\le\; 70\,000\,000.
$$

Trước đó, Goldston–Pintz–Yıldırım (GPY, 2005) đã chứng minh khung sàng của họ nằm ngay sát mép vạch đích: chỉ cần số nguyên tố phân bố đều trong cấp số cộng với môđun vượt qua ngưỡng **$$1/2$$** (định lý Bombieri–Vinogradov cổ điển đạt đúng $$1/2$$) là ra khoảng cách bị chặn. Zhang đã làm điều tưởng bất khả thi: vượt qua ngưỡng $$1/2$$ đối với các môđun *trơn* (không có ước nguyên tố lớn), mở tung cánh cửa bị khóa suốt hàng trăm năm.

---

### Video ngắn 1: Khoảng cách bị chặn giữa các Số nguyên tố (70 triệu → 246)

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/maynard-bounded-gaps_vi.mp4"></video>
</div>

Video dài khoảng 1 phút 9 giây (có thuyết minh tiếng Việt): quá trình từ Yitang Zhang (70 triệu) đến sàng đa chiều Maynard (600) và Polymath8b (246), cụm m số nguyên tố bất kỳ và rào cản chẵn lẻ.

## 2. Giải thích: Trọng số nhiều chiều của Maynard tạo nên bước nhảy vọt như thế nào?

Chỉ vài tháng sau Zhang, **James Maynard** (và độc lập là Terence Tao) đã khiến giới toán học sững sờ khi không cần đến phần chứng minh siêu khó về môđun trơn của Zhang mà chỉ dùng đúng **Định lý Bombieri–Vinogradov (1965)** đã có sẵn — vừa hạ chặn từ 70 triệu xuống 600 (rồi Polymath8 kéo xuống **246**), vừa chứng minh được tồn tại vô hạn khoảng ngắn chứa **$$m$$ số nguyên tố** với mọi $$m \ge 2$$ Hãy đọc chậm 4 bước chính:

#### Bước 1: Chỉ ra nút thắt 1 chiều của sàng GPY cổ điển
Trong sàng GPY (2005), trọng số $$w_n$$ có dạng bình phương phụ thuộc vào **một biến duy nhất** là tích $$d_1 d_2 \cdots d_k$$ của các ước $$d_j \mid (n + h_j)$$:

$$
w_n^{\text{GPY}} = \left(\sum_{d \mid \prod (n+h_j)} \lambda_d\right)^2.
$$

Vì chỉ nhìn thấy tích chung $$d = d_1\cdots d_k$$ chứ không phân biệt được ước thuộc về số hạng $$n+h_j$$ nào, tỷ số tối đa $$M_k$$ giữa "phần nguyên tố" và "tổng trọng số" bị **chặn cứng bởi hằng số $$4$$** dù ta chọn chòm dài $$k$$ lớn đến mấy. Do đó GPY không thể vượt ngưỡng khi mức phân bố chỉ là $$\theta = 1/2$$ (vì $$4 \times \frac{1}{2} / 2 = 1$$ — chạm đúng vạch chứ không vượt qua $$1$$).

#### Bước 2: Giải phóng trọng số thành hàm $$k$$ biến độc lập (Sàng Maynard–Tao)
Ý tưởng thiên tài của Maynard là cho hệ số sàng phụ thuộc vào **từng ước riêng biệt** $$(d_1, \dots, d_k)$$ thông qua một hàm mượt $$k$$ biến $$F(t_1, \dots, t_k)$$ xác định trên đơn hình $$\Delta_k = \{t_i \ge 0 : \sum_{i=1}^k t_i \le 1\}$$:

$$
w_n^{\text{Maynard}} = \left(\sum_{\substack{d_i \mid (n+h_i) \\ d_1 \cdots d_k < R}} \mu(d_1)\cdots \mu(d_k)\, F\!\left(\frac{\ln d_1}{\ln R}, \dots, \frac{\ln d_k}{\ln R}\right)\right)^2.
$$

#### Bước 3: Quy bài toán số học về bài toán cực trị giải tích trên đơn hình $$k$$ chiều
Áp dụng định lý Bombieri–Vinogradov (mức phân bố $$\theta = 1/2$$), Maynard tính được tường minh tỷ số giữa tử và mẫu của bất đẳng thức Dirichlet qua hai tích phân $$k$$ chiều của hàm $$F$$ Bài toán số nguyên tố bỗng biến thành bài toán biến phân thuần túy: chọn hàm $$F$$ trên đơn hình $$\Delta_k$$ để cực đại hóa tỷ số $$M_k = \sup_F \frac{\sum_{j=1}^k J_k^{(j)}(F)}{I_k(F)}$$.

#### Bước 4: Phép màu tăng theo $$\ln k$$ — Bắt được $$m$$ số nguyên tố bất kỳ.
Maynard chọn một hàm thử cực kỳ khéo léo (dạng tích đối xứng) và chứng minh:

$$
M_k \;>\; \ln k - 2\ln\ln k - 2 \;\xrightarrow{k \to \infty}\; \infty!
$$

Thay vì bị kẹt ở $$4$$ như GPY, $$M_k$$ **tiến ra vô cực** khi $$k$$ lớn. Do đó với **mọi** số nguyên $$m \ge 2$$ (dù $$m = 2$$ hay $$m = 1000$$), chỉ cần chọn chòm chấp nhận được đủ dài $$k$$ sao cho $$\frac{\theta}{2} M_k > m - 1$$, ta lập tức có vô hạn khoảng có độ dài bị chặn chứa ít nhất $$m$$ số nguyên tố.

<div class="textbook-theorem" markdown="1">
**Định lý (Zhang 2013; Maynard 2013; Polymath8).**  
1. Tồn tại hằng số $$C = 246$$ sao cho $$\liminf_{n\to\infty}(p_{n+1}-p_n) \le 246$$.  
2. (Maynard–Tao) Với mọi $$m \ge 2$$, tồn tại hằng số $$C_m$$ sao cho $$\liminf_{n\to\infty}(p_{n+m-1} - p_n) \le C_m$$.
</div>

Tóm tắt mạch chứng minh:

$$
\text{Chòm } (n+h_1,\dots,n+h_k)
\;\xrightarrow{\text{Trọng số } k \text{ biến } F}\;
\text{Tích phân trên đơn hình } \Delta_k
\;\xrightarrow{M_k \sim \ln k \to \infty}\;
\liminf (p_{n+m-1}-p_n) \le C_m.
$$

---

### Video ngắn 2: Sàng đa chiều Maynard–Tao vượt nút thắt GPY 1 chiều

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/maynard-multidim-sieve_vi.mp4"></video>
</div>

Video dài khoảng 55 giây (có thuyết minh tiếng Việt): chòm chấp nhận được (0, 2, 6), nút thắt phân bố 1/2 của sàng GPY 1 chiều và trọng số hàm trơn k biến trên đơn hình.

## 3. Không chỉ khoảng cách nhỏ: Khoảng cách lớn, Chữ số bị hạn chế và Duffin–Schaeffer

Huy chương Fields 2022 ghi nhận hàng loạt đỉnh cao khác của Maynard:

- **Khoảng cách lớn (giải bài toán treo thưởng 10.000 USD của Erdős):** Dễ tạo ra $$m$$ hợp số liên tiếp bằng $$(m+1)! + 2, \dots, (m+1)! + (m+1)$$, nhưng tìm khoảng trống cực lớn so với $$\ln p_n$$ là bài toán cực khó. Maynard (độc lập, và cùng Ford–Green–Konyagin–Tao) đã phá vỡ kỷ lục tồn tại gần 80 năm cho $$\limsup \frac{p_{n+1} - p_n}{\ln p_n}$$.
- **Số nguyên tố có chữ số bị hạn chế:** Chứng minh có **vô hạn số nguyên tố không chứa chữ số 7** (hay bất kỳ chữ số cấm nào trong hệ thập phân). Dù tập các số không chứa chữ số 7 cực mỏng (mật độ cỡ $$N^{0{,}954}/N \to 0$$), Maynard kết hợp phương pháp đường tròn Fourier với phương pháp sàng để chứng minh nó vẫn chứa vô hạn số nguyên tố.
- **Giả thuyết Duffin–Schaeffer (cùng Dimitris Koukoulopoulos, 2019):** Giải quyết bài toán mở gần 80 năm trong lý thuyết **xấp xỉ Diophantine** bằng công cụ đồ thị và lý thuyết số giải tích.

### Ghi nhận công lao và so sánh với Green–Tao

| | Green–Tao | Zhang–Maynard (khoảng cách bị chặn) |
|--|-----------|------------------------------|
| Câu hỏi | Cấp số cộng độ dài $$k$$ tùy ý trong tập số nguyên tố | $$p_{n+1}-p_n$$ bị chặn với vô hạn $$n$$ |
| Công cụ | Định lý Szemerédi tương đối + hàm trội + nguyên lý chuyển | Sàng đa chiều Maynard + phân bố trong cấp số cộng |
| Số nguyên tố sinh đôi | Không giải được khoảng cách = 2 | Không giải được khoảng cách = 2 (do rào cản chẵn lẻ của sàng) |

**Giới hạn cần nhớ:** Do **rào cản chẵn lẻ** (*parity barrier*) cố hữu của phương pháp sàng — chiếc sàng khó phân biệt số nguyên tố (1 thừa số nguyên tố) với tích của hai số nguyên tố lớn (2 thừa số) — việc đi từ $$246$$ xuống $$2$$ (giả thuyết số nguyên tố sinh đôi) vẫn đòi hỏi những ý tưởng hoàn toàn mới.

---

### Video ngắn 3: Vô hạn Số nguyên tố không chứa chữ số 7

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/maynard-missing-digits_vi.mp4"></video>
</div>

Video dài khoảng 1 phút 1 giây (có thuyết minh tiếng Việt): định lý Maynard (2019) về số nguyên tố thiếu chữ số trong hệ thập phân, phân tích Fourier trên chữ số và mở rộng phương pháp vòng tròn.

## Tài liệu tham khảo

### Danh sách URL đầy đủ

1. https://www.youtube.com/watch?v=QKHKD8bRAro  
2. https://www.youtube.com/watch?v=vkMXdShDdtY  
3. https://www.youtube.com/watch?v=D4_sNKoO-RA  
4. https://www.youtube.com/watch?v=ey_57qWhGEM  
5. https://www.simonsfoundation.org/2022/07/05/fields-medal-video-james-maynard/  
6. https://arxiv.org/abs/1311.4600  
7. https://arxiv.org/pdf/1311.4600  
8. https://arxiv.org/abs/1412.5029  
9. https://www.mathunion.org/fileadmin/IMU/Prizes/Fields/2022/laudatio-jm.pdf  
10. https://www.quantamagazine.org/number-theorist-james-maynard-wins-the-fields-medal-20220705/  
11. https://www.numberphile.com/videos/twin-prime-conjecture  
12. https://en.wikipedia.org/wiki/Twin_prime  
13. https://en.wikipedia.org/wiki/James_Maynard_(mathematician)  
14. https://www.mathunion.org/imu-awards/fields-medal/fields-medals-2022  
15. https://www.youtube.com/watch?v=eupAXdWPvX8  

### Bộ tư liệu nghiên cứu

1. IMU, Huy chương Fields 2022 — James Maynard.
2. Y. Zhang, *Bounded gaps between primes* (2013).
3. J. Maynard — khoảng cách nhỏ, trọng số nhiều chiều; khoảng cách lớn; số nguyên tố có chữ số bị hạn chế.
4. Goldston–Pintz–Yıldırım — khung GPY.
5. Polymath8; blog và các bài tổng hợp của T. Tao.
6. Bài tổng quan nhập môn về phương pháp sàng (Selberg; các phương pháp sàng hiện đại).
7. Trong tuyển tập: [Green–Tao]({{ site.baseurl }}/contents/vi/chapter02/02_04_Green_Tao/), [Tổng quan Chương 2]({{ site.baseurl }}/contents/vi/chapter02/).

---

## Video tham khảo

- **Xem trước:** [Twin Prime Conjecture - Numberphile](https://www.youtube.com/watch?v=QKHKD8bRAro) — Numberphile, tiếng Anh. Maynard giải thích giả thuyết số nguyên tố sinh đôi và khoảng cách bị chặn; nên xem trước khi đọc bài.
- [Gaps between Primes - Numberphile](https://www.youtube.com/watch?v=vkMXdShDdtY) — Numberphile, tiếng Anh. Lịch sử bài toán khoảng cách giữa các số nguyên tố; nên xem sau khi đã nắm ý chính của bài.
- [James Maynard - Patterns in prime numbers](https://www.youtube.com/watch?v=ey_57qWhGEM) — G-Research, tiếng Anh. Xem thêm sau hai video trên; bài giảng của Maynard về các cấu hình trong tập số nguyên tố.
