---
layout: post
title: "Euclid và Cantor: Hai Ý tưởng Chứng minh"
chapter: '05'
order: 2
lang: vi
categories:
- chapter05
---

Lấy sáu số nguyên tố đầu tiên nhân lại rồi cộng $$1$$: $$2\cdot 3\cdot 5\cdot 7\cdot 11\cdot 13 + 1 = 30\,031$$. Số $$30\,031$$ **không** phải số nguyên tố — nó phân tích thành $$59 \times 509$$ — nhưng cả hai ước nguyên tố $$59$$ và $$509$$ đều nằm ngoài danh sách ban đầu. Đúng phép dựng đó là chứng minh của Euclid rằng tập số nguyên tố là vô hạn: với mọi danh sách hữu hạn $$p_1,\dots,p_k$$, mọi ước nguyên tố của $$N = p_1\cdots p_k + 1$$ đều buộc phải là một số nguyên tố mới.

## Phần I. Euclid: có vô hạn số nguyên tố

### Từ nghịch lý "bảng nguyên tố khép kín" đến định lý

Trong đời thường, mọi bảng liệt kê đều có cảm giác hữu hạn: bảng tuần hoàn có hơn một trăm nguyên tố hóa học, bảng chữ cái có vài chục ký tự. Khi quan sát dãy số nguyên tố $$2, 3, 5, 7, 11, 13, \ldots$$ ngày càng thưa dần khi đi lên các số rất lớn, một người hoài nghi hoàn toàn có lý khi đặt câu hỏi: *"Biết đâu đến một ngưỡng khổng lồ nào đó, mọi số nguyên lớn hơn đều chỉ là tổ hợp nhân của các số nguyên tố đã xuất hiện trước đó?"*

Ta không thể bác bỏ người hoài nghi chỉ bằng cách chạy máy tính tìm thêm vài triệu số nguyên tố mới — vì họ luôn có thể đáp: *"Thế thì danh sách dừng lại ngay sau số bạn vừa tìm."* Muốn dập tắt nghi ngờ mãi mãi, ta cần một cỗ máy biến **bất kỳ** danh sách hữu hạn nào thành bằng chứng cho thấy nó còn thiếu.

### Định lý

Có vô hạn số nguyên tố.

### Bối cảnh

Lập luận của Euclid (thường gắn với *Cơ sở* (Elements), Quyển IX, Mệnh đề 20) là một trong những chứng minh cổ nhất vẫn được dạy gần như nguyên tinh thần ban đầu. Người Hy Lạp đã biết nhiều số nguyên tố; điều sâu sắc không phải là "có khá nhiều", mà là **không danh sách hữu hạn nào chứa hết chúng**. Đó là một mệnh đề về *mọi* số nguyên tố, nên không thể chứng minh chỉ bằng cách liệt kê. Chứng minh trả lời người hoài nghi: "Biết đâu từ một lúc nào đó, mọi số nguyên đều chỉ phân tích được thành tích các số nguyên tố trong một tập hữu hạn cố định." Euclid chỉ ra người hoài nghi luôn sai.

### Ý tưởng

Giả sử chỉ có hữu hạn số nguyên tố; dựng một số buộc phải có ước nguyên tố nằm ngoài danh sách.

### Lập luận

Giả sử tất cả các số nguyên tố là $$p_1,\ldots,p_k$$. Đặt

$$
N = p_1 p_2 \cdots p_k + 1.
$$

Vì $$N>1$$ nên $$N$$ có ít nhất một ước nguyên tố $$q$$. Mỗi $$p_i$$ chia $$N$$ đều dư 1, nên $$p_i\nmid N$$. Vậy $$q$$ không có trong danh sách. Mâu thuẫn. Do đó không danh sách hữu hạn nào đầy đủ: có vô hạn số nguyên tố.

![Euclid]({{ site.baseurl }}/img/chapter_img/euclid_primes_proof.svg)

*Hình. Từ mọi danh sách hữu hạn, số $$N$$ dựng được buộc phải có một ước nguyên tố mới.*

### Video ngắn: Nhân hết danh sách rồi cộng 1: vì sao số nguyên tố không bao giờ hết

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0b1020;" src="{{ site.baseurl }}/public/videos/reels/euclid-product-plus-one_vi.mp4"></video>
</div>

Video dài khoảng 5 phút 17 giây. Nội dung: số nguyên tố sáng lên dọc trục số và sàng Eratosthenes đến 100 (25 số); các phép biến đổi $$2\cdot 3\cdot 5 \to 30 \to 30+1=31$$ và $$31 = 2\cdot 15+1 = 3\cdot 10+1 = 5\cdot 6+1$$ (xếp chấm thành nhóm, luôn thừa 1); dạng tổng quát $$N=p_1p_2\cdots p_n+1 = p_2\cdot K+1$$; vì sao ước nhỏ nhất lớn hơn 1 luôn là số nguyên tố (ví dụ $$91 = 7\cdot 13$$); tích cộng 1 không phải lúc nào cũng nguyên tố: $$30031 = 59\cdot 509$$; dãy Euclid–Mullin $$2, 3, 7, 43, 13, 53, 5,\ldots$$; biến thể $$4k+3$$ trên đồng hồ số dư ($$4\cdot(3\cdot 7\cdot 11)-1 = 923 = 13\cdot 71$$); và bậc thang $$\pi(x)$$ đến 1000 so với $$x/\ln x$$. Câu đố cuối: $$2\cdot 3\cdot 5\cdot 7\cdot 11\cdot 13\cdot 17+1 = 510511$$ có phải số nguyên tố không?

### Giải thích: kiểm tra bằng tay cỗ máy Euclid và mở rộng sang cấp số cộng

Để thấy rõ vì sao "dư 1" đánh sập mọi danh sách hữu hạn — và vì sao $$N$$ **không cần** phải là số nguyên tố — hãy cầm bút tính trực tiếp từng trường hợp:

1. **Bước 1 — Chạy thử trên các danh sách nhỏ:**

| Danh sách giả định | Tích $$P$$ | Số $$N = P + 1$$ | Phân tích thừa số của $$N$$ | Số nguyên tố mới thoát ra |
|--------------------|------------|------------------|-----------------------------|---------------------------|
| $$\{2\}$$ | $$2$$ | $$3$$ | Nguyên tố | $$3$$ |
| $$\{2, 3\}$$ | $$6$$ | $$7$$ | Nguyên tố | $$7$$ |
| $$\{2, 3, 5\}$$ | $$30$$ | $$31$$ | Nguyên tố | $$31$$ |
| $$\{2, 3, 5, 7, 11\}$$ | $$2310$$ | $$2311$$ | Nguyên tố | $$2311$$ |
| $$\{2, 3, 5, 7, 11, 13\}$$ | $$30030$$ | $$30031$$ | $$59 \times 509$$ (hợp số.) | $$59$$ và $$509$$ |

2. **Bước 2 — Kiểm tra bằng tay trường hợp hợp số đầu tiên ($$30031$$):**
   - Nhân thử: $$2 \times 3 = 6$$; $$6 \times 5 = 30$$; $$30 \times 7 = 210$$; $$210 \times 11 = 2310$$; $$2310 \times 13 = 30030$$. Cộng $$1$$ ra $$N = 30031$$.
   - Kiểm tra chia hết: vì $$30030$$ chia hết cho mọi số trong $$\{2, 3, 5, 7, 11, 13\}$$, nên $$30031$$ chia cho mỗi số ấy đều dư đúng $$1$$ ($$30031 \equiv 1 \pmod{p_i}$$).
   - Kiểm tra phân tích: $$59 \times 509 = 59 \times 500 + 59 \times 9 = 29500 + 531 = 30031$$. Dù $$N$$ là hợp số, cả hai ước nguyên tố $$59$$ và $$509$$ đều **chắc chắn nằm ngoài danh sách ban đầu**.

3. **Bước 3 — Kiểm tra sức mạnh tổng quát (vô hạn số nguyên tố dạng $$4k + 3$$):**
   Cùng một chiêu Euclid nhưng chỉ đổi nhẹ công thức: giả sử chỉ có hữu hạn số nguyên tố dạng $$4k+3$$ là $$p_1, p_2, \ldots, p_m$$ (chẳng hạn $$\{3, 7, 11\}$$). Đặt
   $$
   M = 4 p_1 p_2 \cdots p_m - 1.
   $$
   - Thử bằng tay với $$\{3, 7\}$$: $$M = 4 \cdot 3 \cdot 7 - 1 = 83$$ (nguyên tố dạng $$4k+3$$).
   - Thử bằng tay với $$\{3, 7, 11\}$$: $$M = 4 \cdot 3 \cdot 7 \cdot 11 - 1 = 923 = 13 \times 71$$. Lưu ý $$13 \equiv 1 \pmod 4$$ nhưng $$71 \equiv 3 \pmod 4$$ Vì tích các số dạng $$4k+1$$ luôn có dạng $$4k+1$$, mà $$M \equiv 3 \pmod 4$$, nên $$M$$ **bắt buộc** phải có ít nhất một ước nguyên tố $$q \equiv 3 \pmod 4$$. Hơn nữa $$M \equiv -1 \pmod{p_i}$$, nên $$q$$ nằm ngoài danh sách. Chỉ một phép kiểm tra tay đã cho thấy kỹ thuật Euclid là cả một phương pháp chứ không phải mẹo dùng một lần.

### Ý tưởng chứng minh *là* gì

- **Phản chứng:** giả sử có một danh sách hữu hạn đầy đủ các số nguyên tố.  
- **Đối tượng làm chứng:** $$N=P+1$$, với $$P$$ là tích mọi số nguyên tố đã liệt kê.  
- **Cản trở cục bộ:** không số nguyên tố nào trong danh sách chia hết $$N$$.  
- **Kết luận toàn cục:** có vô hạn số nguyên tố.

### Ý tưởng chứng minh *không phải* là gì

- Không khẳng định $$N$$ luôn là số nguyên tố ($$30031 = 59 \cdot 509$$ là phản ví dụ ngay ở bước thứ 6).  
- Không sinh ra các số nguyên tố theo thứ tự tăng dần.  
- Không cho cách kiểm tra tính nguyên tố trong thực tế, cũng không nói gì về mật độ số nguyên tố.  
- Không cần đến định lý phân tích duy nhất ở dạng đầy đủ: ở mức ý tưởng, chỉ cần "mọi số nguyên $$>1$$ đều có ước nguyên tố".

### Vì sao đây là chứng minh mẫu mực

Cần rất ít định nghĩa mà hiệu quả về khái niệm thì rất lớn. Phong cách của Euclid (dựng một đối tượng làm chứng thoát khỏi mọi danh sách hữu hạn) lặp lại khắp lý thuyết số. Định lý Dirichlet về số nguyên tố trong cấp số cộng khó hơn nhiều, nhưng *ý tưởng thoát ra* thì vẫn quen thuộc.

### Video ngắn: Khoảng trống giữa các số nguyên tố dài tuỳ ý

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0b1020;" src="{{ site.baseurl }}/public/videos/reels/prime-gaps-factorial_vi.mp4"></video>
</div>

Video dài khoảng 3 phút 8 giây. Nội dung: ở đây ta đặt $$k$$ làm thừa số chung: $$n!+k=k\left(\tfrac{n!}{k}+1\right)$$ với $$2\le k\le n$$ nên $$n!+2,\dots,n!+n$$ là $$n-1$$ hợp số liên tiếp (ví dụ $$7!+k$$ từ $$5042$$ đến $$5047$$); khoảng cách thật giữa các số nguyên tố (kỷ lục $$6$$ sau $$23$$, $$8$$ sau $$89$$, $$14$$ sau $$113$$); cách dùng tích các số nguyên tố $$7\#=210$$ thay cho $$7!$$; định lý Bertrand $$n<p<2n$$. Câu đố cuối: bốn hợp số liên tiếp bắt đầu từ $$5!+2$$.

---

## Phần II. Cantor: tập số thực không đếm được

### Từ nghịch lý Khách sạn Vô hạn đến định lý

Trước thế kỷ XIX, ngay cả những bộ óc vĩ đại cũng thường coi "vô hạn" là một khối duy nhất: đã vô hạn thì cái nào cũng lớn như nhau. Trực giác này càng được củng cố bởi **Nghịch lý Khách sạn Hilbert**: một khách sạn có vô hạn phòng đánh số $$1, 2, 3, \ldots$$ dù đã kín chỗ vẫn luôn đón thêm được một khách mới (mỗi khách ở phòng $$n$$ dọn sang phòng $$n+1$$), thậm chí đón thêm được cả một chuyến xe buýt chở vô hạn khách mới (mỗi khách cũ dọn sang phòng $$2n$$, nhường toàn bộ phòng lẻ cho khách mới). Bằng cách sắp xếp khéo léo như thế, ta nhét gọn cả tập số nguyên $$\mathbb{Z}$$ lẫn tập số hữu tỷ $$\mathbb{Q}$$ vào đúng những căn phòng đánh số $$1, 2, 3, \ldots$$.

Câu hỏi tự nhiên nảy sinh: *liệu có thể làm điều tương tự cho mọi số thực trong khoảng $$(0,1)$$ không?* Georg Cantor chứng minh rằng **không** — có một loại vô hạn "dày đặc" đến mức làm vỡ tung cả Khách sạn Hilbert.

### Định lý

Tập số thực không đếm được: không có song ánh giữa $$\mathbb{N}$$ và $$\mathbb{R}$$. Nói cách khác, không dãy nào liệt kê hết được các số thực.

### Bối cảnh

Lập luận đường chéo của Georg Cantor (cuối thế kỷ XIX) buộc toán học chấp nhận **các cỡ vô hạn khác nhau**. Vô hạn đếm được, tức là cỡ của tập số tự nhiên, số nguyên, và cả số hữu tỉ, không phải là lực lượng (cardinality) vô hạn duy nhất. Tập số thực lớn hơn hẳn. Điều này gây sốc về mặt triết học và rất phong phú về mặt kỹ thuật: nó mở đường cho lý thuyết tập hợp hiện đại và đưa phương pháp đường chéo vào logic và khoa học máy tính.

### Ý tưởng

Mọi danh sách số thực được đưa ra đều bỏ sót ít nhất một số. Số đó được dựng sao cho khác số thứ $$n$$ ở chữ số thứ $$n$$.

### Lập luận (ở mức ý tưởng, dùng biểu diễn thập phân)

Chỉ cần chứng minh $$(0,1)$$ không đếm được. Giả sử

$$
r_1,r_2,r_3,\ldots
$$

liệt kê mọi số trong $$(0,1)$$ dưới dạng thập phân vô hạn. Gọi chữ số thứ $$n$$ của $$r_n$$ là $$d_{nn}$$. Định nghĩa $$d=0.e_1 e_2 e_3\ldots$$ bằng cách chọn $$e_n\neq d_{nn}$$, chẳng hạn $$e_n=4$$ nếu $$d_{nn}\neq 4$$, ngược lại $$e_n=5$$. Khi đó $$d\in(0,1)$$ nhưng $$d\neq r_n$$ với mọi $$n$$, vì hai số khác nhau ở chữ số thứ $$n$$. Vậy danh sách không đầy đủ.

![Đường chéo]({{ site.baseurl }}/img/chapter_img/cantor_diagonal.svg)

*Hình. Đổi các chữ số trên đường chéo; số mới khác mọi hàng.*

### Ví dụ làm từng bước với 4 số thực cụ thể

Giả sử ai đó đưa ra một danh sách mở đầu bằng bốn số thực quen thuộc trong $$(0,1)$$ (lấy từ $$\pi/10, e/10, \phi/10, \sqrt{2}/10$$):

$$
\begin{align*}
r_1 &= 0.\mathbf{3}1415\ldots,\\
r_2 &= 0.2\mathbf{7}182\ldots,\\
r_3 &= 0.16\mathbf{1}80\ldots,\\
r_4 &= 0.141\mathbf{4}2\ldots.
\end{align*}
$$

Đọc dọc đường chéo (in đậm): $$d_{11}=3$$, $$d_{22}=7$$, $$d_{33}=1$$, $$d_{44}=4$$. Áp dụng quy tắc an toàn (khác $$4$$ thì chọn $$4$$, bằng $$4$$ thì chọn $$5$$):

$$
e_1 = 4,\quad e_2 = 4,\quad e_3 = 4,\quad e_4 = 5 \implies d = 0.4445\ldots
$$

Kiểm tra trực tiếp: $$d \neq r_1$$ (chữ số 1 là $$4 \neq 3$$), $$d \neq r_2$$ (chữ số 2 là $$4 \neq 7$$), $$d \neq r_3$$ (chữ số 3 là $$4 \neq 1$$), $$d \neq r_4$$ (chữ số 4 là $$5 \neq 4$$). Vì $$d$$ chỉ dùng hai chữ số $$4$$ và $$5$$, nó không bao giờ có đuôi toàn $$0$$ hay toàn $$9$$, nên tránh trọn vẹn bẫy biểu diễn kép $$0.1999\ldots = 0.2000\ldots$$.

### Chi tiết kỹ thuật (một chứng minh chặt chẽ cần lưu ý gì)

- **Biểu diễn thập phân không duy nhất.** Đẳng thức kiểu $$0.1999\ldots=0.2000\ldots$$ cho thấy khác chữ số chưa chắc là khác số thực. Chứng minh cẩn thận sẽ giới hạn các biểu diễn được dùng (ví dụ cấm đuôi toàn chữ số 9), chọn quy tắc đổi chữ số tránh biểu diễn kép (như dùng 4 và 5 ở trên), hoặc dùng một cơ số hay cách mã hóa kiểm soát được sự mơ hồ này.  
- **Biểu diễn nhị phân** cũng gặp vấn đề biểu diễn kép tương tự (đuôi toàn chữ số 1).  
- Phiên bản đường chéo dùng khi giảng dạy vẫn nắm đúng **ý tưởng**; một khóa học đầy đủ sẽ xử lý chuyện biểu diễn mà không thay đổi chiến lược thoát ra.

### Ý tưởng chứng minh *là* gì

- **Liệt kê rồi thoát ra:** với mọi dãy được cho là "đầy đủ", dựng một phần tử bị thiếu.  
- **Khác nhau trên đường chéo:** tọa độ thứ $$n$$ của đối tượng làm chứng được chọn khác với đối tượng thứ $$n$$ trong danh sách.  
- **Khoảng cách về lực lượng:** $$\lvert\mathbb{R}\rvert > \lvert\mathbb{N}\rvert$$ theo nghĩa **không có song ánh**.

### Ý tưởng chứng minh *không phải* là gì

- Không có nghĩa là "bạn không đếm được xa". Không đếm được nghĩa là *không tồn tại song ánh với $$\mathbb{N}$$*, không phải con người hết kiên nhẫn.  
- Không chứng minh tập số thực là "cỡ vô hạn ngay sau đếm được". Có hay không một lực lượng trung gian là **giả thuyết continuum**, và nó độc lập với lý thuyết tập hợp chuẩn theo nghĩa kỹ thuật.  
- Không đòi hỏi dựng $$d$$ bằng một công thức "tự nhiên" không phụ thuộc danh sách; phép dựng *phụ thuộc vào danh sách được đưa ra*, và đó chính là điểm chính.

### Những kết quả kế thừa ý tưởng

Định lý bất toàn của Gödel, tính không quyết định được của bài toán dừng (Turing), và nhiều lập luận đường chéo khác trong logic và khoa học máy tính có chung một thao tác: *với mọi danh sách được cho là chứa hết lời giải, dựng một phản ví dụ bằng cách đổi trên đường chéo.* Khi thấy Euclid và Cantor cạnh nhau, bạn sẽ bắt đầu nhận ra "phép dựng thoát ra" là một họ phương pháp, không phải những mẹo rời rạc.

---

## Phần III. So sánh hai chứng minh

| | Euclid | Cantor |
|--|--------|--------|
| Mục tiêu | Có vô hạn số nguyên tố | Tập số thực không đếm được |
| Giả định cần bác bỏ | Có danh sách hữu hạn đầy đủ các số nguyên tố | Có danh sách đếm được đầy đủ các số thực |
| Công cụ | Lấy tích rồi cộng 1 | Đổi chữ số trên đường chéo |
| Đối tượng làm chứng | Ước nguyên tố của $$N$$ | Số thực $$d$$ bị thiếu |
| Lĩnh vực | Lý thuyết số | Lý thuyết tập hợp / nền tảng |

**Điểm chung.** Một chứng minh ngắn có thể thay đổi thế giới. Mô thức dùng lại được: **thoát ra khỏi mọi danh sách "có cỡ không đủ".**

**Điểm khác.** Euclid cho thấy một tập "nguyên tử" (các số nguyên tố) là vô hạn. Cantor phân biệt các cấp độ của chính sự vô hạn. Euclid đánh bại tính hữu hạn; Cantor đánh bại tính đếm được.

---

## Viết một đoạn trình bày ý tưởng chứng minh (luyện cho bài A4)

Một đoạn trình bày tốt gồm:

1. **Phát biểu định lý** bằng lời, kèm ký hiệu nếu có ích.  
2. **Giả thiết phản chứng.**  
3. **Phép dựng quan trọng** (công thức của $$N$$; quy tắc chọn chữ số trên đường chéo).  
4. **Vì sao đối tượng làm chứng hoạt động** (dư 1; khác chữ số).  
5. **Điều chứng minh không khẳng định** ($$N$$ có thể là hợp số; biểu diễn thập phân không duy nhất).  
6. **Một câu về ý nghĩa.**

Chấm điểm dựa trên *độ rõ ràng của bộ khung*, không dựa trên phần tiểu sử trang trí.

---

## Nhầm lẫn thường gặp

1. "Euclid chứng minh $$N$$ luôn là số nguyên tố." Sai; chỉ biết $$N$$ có ước nguyên tố mới.  
2. "Euclid cho công thức số nguyên tố thứ $$n$$." Sai; chứng minh chỉ cho biết tập số nguyên tố không bị chặn.  
3. "Cantor liệt kê hết số thực rồi tìm ra mâu thuẫn số học." Không; ông chỉ ra rằng không có danh sách đầy đủ nào.  
4. "Không đếm được nghĩa là không đếm được xa." Nó nghĩa là không có song ánh với $$\mathbb{N}$$.  
5. "Ý tưởng chứng minh thì mơ hồ." Ý tưởng chứng minh là bộ khung đúng cộng với việc ghi rõ những chỗ cần xử lý kỹ thuật.  
6. "Theo cùng lập luận, số hữu tỉ cũng không đếm được." Không: $$\mathbb{Q}$$ là *đếm được*.

---

## Kiến thức rút ra từ phần tìm hiểu video

### Tình trạng

**Đã được chứng minh** (kết quả cổ điển; Euclid, *Cơ sở* IX.20). Vấn đề đã khép lại; việc dạy *ý tưởng* chứng minh thì vẫn còn nhiều điều để bàn.

### Phát biểu chính

Có vô hạn số nguyên tố. Ý tưởng chứng minh: từ danh sách hữu hạn $$p_1,\ldots,p_k$$, lập $$N=P+1$$ với $$P=\prod p_i$$; mọi ước nguyên tố của $$N$$ đều là số mới.

### Các định nghĩa cần nắm chắc

- **Số nguyên tố.** Số nguyên $$p>1$$ chỉ có hai ước dương là $$1$$ và $$p$$.
- **Số Euclid (ở mức ý tưởng).** Cho các số nguyên tố $$p_1,\ldots,p_k$$, đặt $$N=p_1\cdots p_k+1$$. $$N$$ không nhất thiết là số nguyên tố.

### Những hiểu lầm cần tránh

- Cho rằng bản thân $$N$$ luôn là số nguyên tố (sai; ví dụ $$2\cdot3\cdot5\cdot7\cdot11\cdot13+1=30031=59\cdot509$$).
- Nhầm việc có vô hạn số nguyên tố với việc có công thức cho số nguyên tố thứ $$n$$.

---

## Tài liệu

1. Euclid, *Elements*, IX.20.  
2. Stillwell — *Roads to Infinity*; sách nhập môn chứng minh.  
3. Bài liên quan: [Vô hạn]({{ site.baseurl }}/contents/vi/chapter04/04_02_Infinity/), [Cantor]({{ site.baseurl }}/contents/vi/chapter05/05_03_Cantor_Diagonal/), [Gödel]({{ site.baseurl }}/contents/vi/chapter05/05_04_Godel_Incompleteness/).

---

### Video (lộ trình gợi ý)

- Numberphile — Infinite Primes (James Grime / Euclid) (ORIENTATION): https://www.youtube.com/watch?v=ctC33JAV4FI
- blackpenredpen — Euclid's proof infinitely many primes (CORE): https://www.youtube.com/watch?v=816JCX5tKD8
- Wrath of Math — Proof: infinitely many primes (FOUNDATION): https://www.youtube.com/watch?v=ZYkZws-23R8
- Maths and Stats — Number Theory: Infinitude of Primes (Euclid) (FOUNDATION): https://www.youtube.com/watch?v=YPb0JC18AC4

### Bài báo và web (từ gói nghiên cứu)

- Euclid, Elements IX.20 (standard translation editions): https://en.wikipedia.org/wiki/Euclid%27s_Elements
- Wikipedia — Euclid's theorem (survey of proofs): https://en.wikipedia.org/wiki/Euclid%27s_theorem
- Proofs that there are infinitely many primes (math encyclopedia style): https://mathworld.wolfram.com/EuclidsTheorems.html
- Wikipedia — Euclid's theorem: https://en.wikipedia.org/wiki/Euclid%27s_theorem
- MacTutor / history of primes (background): https://mathshistory.st-andrews.ac.uk/HistTopics/Prime_numbers/
- Stanford Encyclopedia-style / intro number theory notes (search Euclid primes): https://en.wikipedia.org/wiki/Prime_number

### Trong tuyển tập

## Video tham khảo

- **Xem trước**: [👉 Chứng minh số nguyên tố là vô hạn – Ý tưởng thiên tài của Euclid](https://www.youtube.com/watch?v=chbe-Mdc-Ds) (Toán Tám Chín, tiếng Việt). Trình bày ngắn gọn bằng tiếng Việt ý tưởng của Euclid: một danh sách hữu hạn số nguyên tố không bao giờ đủ. Khớp với Phần I.
- [Infinite Primes - Numberphile](https://www.youtube.com/watch?v=ctC33JAV4FI) (Numberphile, tiếng Anh). Chứng minh có vô hạn số nguyên tố. Xem sau khi đã đọc Phần I.
- [Euclid's proof that there are infinitely many primes. Classic math proof.](https://www.youtube.com/watch?v=816JCX5tKD8) (blackpenredpen, tiếng Anh). Viết lại chứng minh Euclid từng bước trên bảng. Hữu ích khi luyện viết bài A4.
