---
layout: post
title: "Tập Kakeya nhỏ nhất có thể là gì?"
chapter: '07'
order: 2
lang: vi
categories:
- chapter07
---

> **Lộ trình học A — Kakeya (bước 3/3)**  
> **1.** [Tổng quan ở Chương 1]({{ site.baseurl }}/contents/vi/chapter01/01_08_Kakeya_Conjecture/)  
> **2.** [Bài Wang ở Chương 2]({{ site.baseurl }}/contents/vi/chapter02/02_15_Wang_Harmonic_Analysis/)  
> **3. Bạn đang ở đây:** Bài thực hành Chương 7 (sổ thí nghiệm)  
> *Cần có trước:* đã học xong bước 1–2, hoặc ít nhất đã đọc bảng trạng thái ở Chương 1 và các mục 1–6 của bài Wang.

Lấy một tam giác cân đáy $$b$$, chiều cao $$1$$ (diện tích $$b/2$$), cắt dọc theo đường trung tuyến thành hai tam giác nhỏ rồi trượt một nửa chồng lên nửa kia một đoạn: mọi đoạn thẳng độ dài $$1$$ nằm trong tam giác gốc vẫn được bảo toàn phương, nhưng diện tích hợp giảm mạnh. Lặp lại phép cắt–trượt này (cây Perron) làm diện tích tiến về $$0$$ dù tập hợp vẫn chứa một đoạn đơn vị theo mọi hướng trong một góc mở. Bài thực hành này tính trực tiếp diện tích qua từng bước cắt–trượt và đối chiếu độ đo Lebesgue với chiều Hausdorff.

## 1. Kiến thức toán nền

### 1.1 Cây kim quay và tập Besicovitch

Năm 1917, **Sōichi Kakeya** hỏi: vùng phẳng nhỏ nhất nào cho phép một cây kim dài 1 quay liên tục để đổi ngược chiều? Quay quanh trung điểm cần một hình tròn bán kính $$1/2$$ (diện tích $$\pi/4 \approx 0.785$$). Hình deltoid cho diện tích nhỏ hơn ($$\pi/8 \approx 0.393$$); trực giác vẫn cho rằng phải có một **cận dưới dương**.

Một **tập Kakeya (tập Besicovitch)** trong $$\mathbb{R}^n$$ chứa một đoạn thẳng dài 1 theo **mọi** hướng; đây là điều kiện **tĩnh**. **Abram Besicovitch** (khoảng 1919–1928) chứng minh rằng trong mặt phẳng tồn tại tập như vậy có **độ đo 0**: với mọi $$\varepsilon>0$$ có một tập diện tích $$<\varepsilon$$ vẫn chứa đủ mọi hướng, và qua giới hạn ta được tập có độ đo đúng bằng 0.

Hai bài toán này liên quan nhưng không giống nhau. Có những vùng cho phép cây kim quay với diện tích **dương nhưng nhỏ tùy ý** (nhờ phép rút gọn của Pál và cách sắp xếp lại của Besicovitch — kỹ thuật trượt cây kim sang xa theo đường thẳng chỉ tốn diện tích nhỏ tùy ý rồi xoay một góc rất nhỏ). Tập Besicovitch có độ đo 0 là một đối tượng giới hạn, và không nhất thiết cho phép cây kim quay nửa vòng liên tục mà không ra khỏi tập. Trong mỗi thí nghiệm, hãy ghi rõ bạn đang trả lời câu hỏi nào.

### 1.2 Vì sao độ đo có thể bằng 0

Độ dài mỗi đoạn luôn bằng 1. Nhưng ta có thể **dùng chung các điểm** cho nhiều hướng và lấy giới hạn kiểu fractal của các lân cận rất mỏng. Một hình chữ nhật dài 1, rộng $$\delta$$ có diện tích cỡ $$\delta$$. Khi $$\delta\to 0$$ diện tích tiến về 0, nhưng ta lại cần vô hạn hướng. Cái khéo của Besicovitch là dùng lại không gian bằng cách cắt và trượt lặp đi lặp lại.

#### Giải thích: Tự tay tính một bước cắt–trượt cây Perron

Để tin hoàn toàn rằng việc cắt và trượt thực sự *giảm diện tích mà không làm mất bất kỳ hướng nào*, hãy lấy giấy bút kiểm tra từng tọa độ của phép biến đổi đơn giản nhất:

1. **Hình ban đầu:** Xét tam giác $$T$$ có đáy là đoạn $$[0, 2]$$ trên trục hoành và đỉnh tại $$A = (1, 1)$$.
   - Diện tích ban đầu: $$\operatorname{Area}(T) = \frac{1}{2} \times 2 \times 1 = 1$$.
   - Tập các hướng chứa trong $$T$$: mọi đoạn thẳng nối từ đỉnh $$A(1,1)$$ xuống một điểm $$(t, 0)$$ trên đáy $$[0, 2]$$ đều dài $$\ge 1$$ và quét kín toàn bộ góc nghiêng từ $$-45^\circ$$ đến $$+45^\circ$$.
2. **Bước cắt đôi:** Cắt $$T$$ dọc theo đường cao $$x = 1$$ thành hai tam giác vuông bằng nhau:
   - $$T_1$$ có 3 đỉnh $$(0,0), (1,0), (1,1)$$, mô tả bởi bất đẳng thức $$0 \le y \le x \le 1$$, diện tích $$1/2$$.
   - $$T_2$$ có 3 đỉnh $$(1,0), (2,0), (1,1)$$, diện tích $$1/2$$.
3. **Bước trượt chồng lấn:** Giữ nguyên $$T_1$$, và **trượt $$T_2$$ sang trái đúng 1 đơn vị** để đáy của nó nằm đè khít lên đoạn $$[0, 1]$$ Gọi tam giác mới là $$T_2'$$:
   - 3 đỉnh của $$T_2'$$ là $$(0,0), (1,0), (0,1)$$, mô tả bởi $$0 \le y \le 1 - x$$ với $$0 \le x \le 1$$.
   - Vì phép tịnh tiến song song **không làm đổi hướng của bất kỳ đoạn thẳng nào**, tập hợp mới $$E_1 = T_1 \cup T_2'$$ vẫn chứa trọn vẹn mọi hướng từ $$-45^\circ$$ đến $$+45^\circ$$
4. **Tính diện tích mới bằng tay:** Phần giao nhau $$T_1 \cap T_2'$$ là tập các điểm thỏa mãn đồng thời $$y \le x$$ và $$y \le 1 - x$$ trên $$[0, 1]$$ — đó chính là một tam giác cân có đáy $$[0, 1]$$ (độ dài $$1$$) và đỉnh giao nhau tại $$(1/2, 1/2)$$ (chiều cao $$1/2$$). Do đó:
   $$
   \operatorname{Area}(T_1 \cap T_2') = \frac{1}{2} \times 1 \times \frac{1}{2} = \frac{1}{4},
   $$
   suy ra diện tích hợp mới tụt xuống ngay:
   $$
   \operatorname{Area}(T_1 \cup T_2') = \frac{1}{2} + \frac{1}{2} - \frac{1}{4} = \frac{3}{4} = 0.75.
   $$

Chỉ sau **một nhát cắt và một cú trượt**, bạn đã giảm ngay **25% diện tích** mà không đánh mất một độ góc nào. Nếu tiếp tục chia nhỏ đáy thành $$2^k$$ tam giác mảnh và trượt chồng chúng theo quy tắc **cây Perron** (giống như xếp các nan mành sáo đan chéo nhau), tổng diện tích có thể co nhỏ hơn bất kỳ $$\varepsilon > 0$$ nào (giảm chậm theo cỡ $$1/\log k$$). Ghép ba cây Perron thành hình "con cá" để phủ đủ $$180^\circ$$, ta thu được vùng quay cây kim có diện tích nhỏ tùy ý.

<div class="textbook-statement" markdown="1">
**Ý chính.** Chồng lấn không phải là lỗi; đó là cơ chế hình học để tiết kiệm diện tích.
</div>

### 1.3 Số chiều khác với độ đo

**Roy Davies (1971):** mọi tập Kakeya trong mặt phẳng đều có **số chiều Hausdorff bằng 2**:

$$
\lvert E\rvert = 0 \quad\text{có thể, nhưng}\quad \dim_H(E) = 2.
$$

Đây là điều nghịch lý đầu tiên: **diện tích bằng 0 nhưng số chiều vẫn đầy đủ**. **Số chiều Minkowski** (đếm hộp) dễ ước lượng bằng thực nghiệm hơn: phủ tập bằng các hộp cạnh $$r$$ và xem số hộp $$N(r)$$ tăng theo quy luật nào khi $$r\to 0$$, cụ thể $$\dim_M(E) = \lim_{r\to 0} \frac{\log N(r)}{\log(1/r)}$$. Ví dụ, với một đoạn thẳng dài 1, $$N(r) \approx 1/r$$ nên số chiều là 1; với một hình vuông cạnh 1, $$N(r) \approx 1/r^2$$ nên số chiều là 2. Điều kỳ lạ của tập Kakeya trong mặt phẳng là dù tổng diện tích $$N(r)\cdot r^2$$ có thể nhỏ tùy ý (chẳng hạn giảm chậm như $$1/\log(1/r)$$), số hộp $$N(r)$$ vẫn phải lớn cỡ $$r^{-2}/\log(1/r)$$, khiến số mũ tiệm cận vẫn đúng bằng $$2$$ Số chiều Hausdorff là khái niệm tinh hơn, xây dựng từ lý thuyết độ đo. Với nhiều tập "đủ đẹp", hai số chiều này bằng nhau; lý thuyết Kakeya nghiên cứu cẩn thận cả hai.

> **Thể tích bằng 0 không bắt buộc số chiều phải nhỏ hơn số chiều của không gian chứa nó.**  
> Một tập trong $$\mathbb{R}^3$$ có thể có độ đo 0 nhưng vẫn có số chiều Minkowski bằng 3.

### 1.4 Giả thuyết và tình trạng hiện nay

<div class="textbook-statement" markdown="1">
**Giả thuyết (phát biểu gọn).** Mọi tập Kakeya trong $$\mathbb{R}^n$$ có số chiều Hausdorff (và Minkowski) bằng $$n$$.
</div>

| Số chiều | Tình trạng (ở mức bài thực hành) |
|-------|-------------------------|
| $$n=2$$ | Đã chứng minh (Davies và các kết quả liên quan) |
| $$n=3$$ | Đã chứng minh: **Wang–Zahl (2025)** |
| $$n\ge 4$$ | Còn mở ở dạng đầy đủ; đã có một số cận dưới |

Kết quả Wang–Zahl là bài chính về giải tích điều hòa ở Chương 2: các ước lượng **ống độ dày δ** ở nhiều tỷ lệ, các tính chất tụ cụm, tính "gần phẳng" và "dạng hạt", cùng kỹ thuật decoupling, buộc mọi cấu hình hướng cực đoan phải có số chiều cao. Bài thực hành không chứng minh định lý này; mục đích là để bạn **cảm nhận** được sự chênh lệch giữa độ đo và số chiều, và ghi đúng tình trạng hiện nay.

---

## 2. Giả thuyết, chứng minh và thí nghiệm

| Nhãn | Nghĩa | Ví dụ |
|------|-------|-------|
| **Định lý** | Đã có chứng minh, có trích dẫn | Davies: số chiều 2 trong mặt phẳng |
| **Giả thuyết** | Còn mở | Kakeya dạng đầy đủ cho $$n\ge 4$$ |
| **Cách dựng** | Một đối tượng cụ thể | Mô phỏng lưới với 36 hướng |
| **Quan sát** | Điều *bạn* thấy trong trường hợp hữu hạn | Số ô bị phủ tăng chậm hơn số hướng |

Thành công của bài thực hành **không** phải là "chứng minh lại Wang–Zahl". Thành công là tạo ra sản phẩm và nhật ký mà người khác có thể kiểm tra lại.

**Tiêu chí thành công (ghi trong đề xuất):**

1. Ít nhất một hình vẽ hoặc chương trình với từ 12 hướng trở lên, có đo lượng "mực" (diện tích hoặc số ô lưới).  
2. Hai định nghĩa về "nhỏ" (bản 1 trước khi đọc, bản 2 sau khi đọc Besicovitch/Davies).  
3. Bảng trạng thái cho chiều 2, 3 và ≥4 viết bằng lời của bạn.  
4. Một **trực giác sai** đã được sửa.  
5. Một câu nối ống δ hoặc Fourier (dù còn mơ hồ) với lý do vì sao số chiều quan trọng.

---

## 3. Cách ghi nhật ký nghiên cứu

Mỗi mục gồm: **Ngày · Ý định · Việc đã làm · Kết quả · Nhãn · Diễn giải · Bước tiếp theo**.

Thất bại cũng được tính. Ví dụ một mục nhật ký tốt: "Thử đặt các đoạn ngẫu nhiên thì phủ gần hết hình vuông; chuyển sang cách buộc các đoạn dùng chung vùng gần gốc."

**Dùng AI.** Được phép dùng để hỗ trợ viết mã hoặc tìm tài liệu nếu ghi rõ; nhật ký thí nghiệm và phần diễn giải phải do bạn tự viết.

---

## 4. Các thí nghiệm

Làm **ít nhất hai** trong năm thí nghiệm A–E. Thời gian ghi kèm chỉ để tham khảo.

### A — Vẽ nhiều hướng (20–40 phút)

Đặt 8–12 đoạn thẳng dài 1 sao cho tốn ít mực nhất. Gợi ý: cây Perron hoặc hình con cá ghép ba cây.

**Giả thuyết trước khi vẽ:** "Các hướng gần song song cần những dải gần như tách rời nhau."  
**Sau khi vẽ:** sửa lại giả thuyết. Không bắt buộc: phác cây Perron và hình con cá ba cây (xem tư liệu ở Chương 1).

**Tiêu chí:** có hình vẽ, ước lượng diện tích và một bản sửa định nghĩa "nhỏ".

### B — Chuyển động hay tập tĩnh (15–25 phút)

Viết nửa trang đối thoại giữa hai nhân vật:

- *Chuyển động:* "Tôi cần một đường đi của cây kim qua mọi góc."  
- *Tĩnh:* "Tôi chỉ cần hợp của các vị trí, không cần đường đi liên tục nằm trong tập."

Sau đó trả lời: bài toán "diện tích nhỏ nhất để quay nửa vòng liên tục" có giống bài toán "tập Besicovitch có số chiều nhỏ nhất" không? Dẫn một câu từ Chương 1 hoặc Chương 2 để hỗ trợ.

**Tiêu chí:** một bảng do bạn tự lập, tách rõ hai bài toán.

### C — Mô phỏng trên lưới (30–90 phút)

Dùng lưới $$M\times M$$ và $$K$$ hướng (góc $$k\pi/K$$); đếm số ô bị phủ theo từng chiến lược: (1) giữ cố định tâm; (2) dịch đoạn theo kiểu tham lam để chồng lấn nhiều nhất; (3) đặt ngẫu nhiên để làm mốc so sánh. Lập bảng hoặc vẽ đồ thị số ô theo $$K$$. Việc dùng chung ô có tốt hơn mốc ngẫu nhiên không?

**Tiêu chí:** đồ thị hoặc bảng cho ít nhất 2 chiến lược, kèm một câu nhận xét về tốc độ tăng.

### D — Bản tin về số chiều (20–30 phút)

Viết bốn câu: Besicovitch và độ đo 0; Davies và số chiều 2; Wang–Zahl và số chiều 3; phần còn mở. Có thể tham khảo thêm tư liệu (Quanta, CHALK, Mathologer, Pham Manh Tuyen, TOÁN PRO), nhưng phải đối chiếu lời giới thiệu trong video với nội dung tuyển tập.

**Tiêu chí:** bốn câu và một ghi chú về tư liệu *đã được đối chiếu với bài giảng*.

### E — Trực giác về ống δ (mở rộng, 30–60 phút)

Thể tích một ống dài 1, bán kính $$\delta$$ cỡ $$\delta^{n-1}$$; nếu $$N$$ ống chồng lấn nhiều thì thể tích của hợp có thể $$\ll N\delta^{n-1}$$. Viết một lập luận ước lượng nhanh: nếu thể tích hợp nhỏ như vậy thì cấu hình các ống buộc phải có tính chất hình học gì? Nối ý đó (chưa chặt chẽ cũng được) với lý do giải tích điều hòa quan tâm đến bài toán Kakeya.

**Tiêu chí:** một trang phân tích về số chiều và một câu hỏi mở.

---

## 7. Bảng tự kiểm tra

| ☐ | Sản phẩm với ít nhất 12 hướng |
| ☐ | Định nghĩa "nhỏ" bản 1 và bản 2 |
| ☐ | Bảng trạng thái chiều 2 / 3 / ≥4 đúng |
| ☐ | Nhật ký ít nhất 3 mục có ngày tháng |
| ☐ | Một trực giác sai đã sửa |
| ☐ | Một câu về ống δ/Fourier |
| ☐ | Một câu hỏi mở cho tuần sau |

---

## 8. Tài liệu và liên kết

### Bộ tư liệu nghiên cứu video (mọi URL)

1. Quanta — Once-in-a-Century Proof: Kakeya — https://www.youtube.com/watch?v=5J3tYU_-IZI  
2. Mathologer — Kakeya needle (squeegee) — https://www.youtube.com/watch?v=IM-n9c-ARHU  
3. CHALK — What is Hausdorff Dimension? — https://www.youtube.com/watch?v=LJcWhcM4okQ  
4. CHALK — Estimating Hausdorff dim / MDP — https://www.youtube.com/watch?v=FQXbRGmAbUY  
5. Pham Manh Tuyen — Giả thuyết Kakeya (VI) — https://www.youtube.com/watch?v=XUkfpgFakMQ  
6. TOÁN PRO — Phỏng đoán Kakeya (VI) — https://www.youtube.com/watch?v=pxVMKoZsVc8  
7. Wang–Zahl Kakeya 3D (arXiv) — https://arxiv.org/abs/2502.17655  
8. Wang–Zahl sticky Kakeya (arXiv) — https://arxiv.org/abs/2210.09581  
9. Quanta article Kakeya 2025 — https://www.quantamagazine.org/once-in-a-century-proof-settles-maths-kakeya-conjecture-20250314/  
10. Wikipedia — Kakeya set — https://en.wikipedia.org/wiki/Kakeya_set  

1. [Kakeya ở Chương 1]({{ site.baseurl }}/contents/vi/chapter01/01_08_Kakeya_Conjecture/), [bài Wang ở Chương 2]({{ site.baseurl }}/contents/vi/chapter02/02_15_Wang_Harmonic_Analysis/).  
2. Cách dựng của Besicovitch; kết quả của Davies; Wang–Zahl arXiv:2502.17655 (ở mức phát biểu; đừng nói là đã đọc hết hơn 100 trang nếu chưa đọc).  
3. Bài thực hành gần: [xếp cầu]({{ site.baseurl }}/contents/vi/chapter07/07_03_Explore_Sphere_Packing/).  
4. So sánh cách làm toán: [bốn màu]({{ site.baseurl }}/contents/vi/chapter01/01_09_Four_Color_Theorem/) (chứng minh có máy tính hỗ trợ, so với một giả thuyết giải tích còn mở).

---

## Video tham khảo

- **Xem trước:** [A Once-in-a-Century Proof: The Kakeya Conjecture](https://www.youtube.com/watch?v=5J3tYU_-IZI) — Quanta Magazine, tiếng Anh. Giới thiệu bài toán Kakeya và chứng minh năm 2025 cho chiều 3; nên xem trước khi đọc bài.
- [The Kakeya needle problem (the squeegee approach)](https://www.youtube.com/watch?v=IM-n9c-ARHU) — Mathologer, tiếng Anh. Giải thích trực quan cách cho cây kim quay trong diện tích nhỏ tùy ý; nên xem sau khi đã nắm ý chính của bài.
- [What is Hausdorff Dimension? Intuition, Gauge Functions, and Hausdorff Measures](https://www.youtube.com/watch?v=LJcWhcM4okQ) — CHALK, tiếng Anh. Xem thêm sau hai video trên, để hiểu khái niệm số chiều Hausdorff.
