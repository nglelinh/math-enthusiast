---
layout: post
title: "Studio: Gauge vòng tròn đồ chơi và trực giác Aharonov–Bohm"
chapter: '07'
order: 12
lang: vi
categories:
- chapter07
---
> **Lộ trình: Hình học gauge (thực hành)**  
> **1.** [Lý thuyết gauge như hình học]({{ site.baseurl }}/contents/vi/chapter06/06_19_Gauge_Geometry_YM/)  
> **2.** Không bắt buộc: [Phân bố]({{ site.baseurl }}/contents/vi/chapter03/03_12_Distributions_Dirac/) (để dùng thông lượng và định lý Stokes cho cẩn thận)  
> **3. Bạn đang ở đây:** tính **holonomy** trong một mô hình đơn giản trên đường tròn  
> *Thời gian:* khoảng 60–120 phút; chỉ cần giải tích và số phức.

Hãy hình dung một thí nghiệm giao thoa điện tử kỳ lạ mà Yakir Aharonov và David Bohm đề xuất năm 1959: ta đặt một ống dây điện (solenoid) cực dài, được che chắn hoàn hảo sao cho toàn bộ từ trường $$B$$ bị giam chặt bên trong ống; còn bên ngoài ống — nơi hai chùm điện tử bay vòng qua hai phía trái và phải — từ trường $$B$$ bằng đúng **0 tại mọi điểm**. Theo điện từ học cổ điển, một hạt mang điện chưa từng chạm vào từ trường thì lực Lorentz tác dụng lên nó bằng 0, nên hình ảnh vân giao thoa trên màn chắn không thể nào thay đổi.

Vậy mà thực nghiệm lại cho thấy **vân giao thoa dịch chuyển rõ rệt** mỗi khi ta vặn dòng điện bên trong ống dây. Chẳng lẽ hạt điện tử "cảm nhận từ xa" được từ trường ở nơi nó không hề đi qua? Bí ẩn tưởng như siêu nhiên đó thực ra lại có một lời giải hình học vô cùng trong sáng. Trong bài thực hành này, bạn sẽ không cần đụng tới phương trình Yang–Mills phức tạp. Chỉ bằng một mô hình "đồ chơi" trên đường tròn $$S^1$$ cùng giải tích số phức cơ bản, bạn sẽ tự tay tính chuỗi khái niệm **liên thông → vận chuyển song song → holonomy**, và tận mắt thấy vì sao **độ cong $$F=0$$ tại mọi điểm dọc đường đi vẫn không ngăn được pha lượng tử bị xoay sau một vòng khép kín**.

**Mạch bài học:** Kiến thức cần nhớ (hình học vi phân, liên thông–độ cong–holonomy & vai trò của tô pô lỗ thủng) → Thiết lập 1-dạng $$A = a\,d\theta$$ trên $$\mathbb{R}^2\setminus\{0\}$$ → Giải thích: tự tay giải phương trình vận chuyển song song và kiểm tra biến đổi gauge lớn → Nhiệm vụ tính holonomy & nhật ký.

---

## 1. Thiết lập

Ta xem $$S^1$$ là đoạn $$\theta\in[0,2\pi]$$ với hai đầu được dán lại. Xét liên thông hằng:

$$
A=a\,d\theta,\qquad a\in\mathbb{R}.
$$

Trong tọa độ Descartes $$(x,y)$$ trên mặt phẳng bỏ đi gốc tọa độ $$\mathbb{R}^2\setminus\{0\}$$, 1-dạng $$d\theta$$ viết tường minh là

$$
d\theta = \frac{-y\,dx + x\,dy}{x^2 + y^2},
$$

hoàn toàn trơn và xác định ở mọi nơi trừ gốc $$(0,0)$$. Ta dễ dàng kiểm tra bằng đạo hàm riêng rằng $$\frac{\partial}{\partial x}\!\left(\frac{x}{x^2+y^2}\right) - \frac{\partial}{\partial y}\!\left(\frac{-y}{x^2+y^2}\right) = 0$$ tại mọi $$(x,y) \neq (0,0)$$, nghĩa là độ cong $$F = dA = 0$$ ở khắp mọi điểm trên $$\mathbb{R}^2 \setminus \{0\}$$.

Ấy thế nhưng tích phân vòng quanh đường tròn đơn vị lại **khác 0**:

$$
\oint_{S^1}A = \int_0^{2\pi} a\,d\theta = 2\pi a.
$$

Nếu $$a \neq 0$$, điều này chứng tỏ $$A$$ *không thể* viết dưới dạng vi phân toàn phần $$d\lambda$$ của bất kỳ hàm đơn trị trơn $$\lambda(x,y)$$ nào trên toàn bộ $$\mathbb{R}^2\setminus\{0\}$$. Về mặt vật lý, định lý Stokes cho thấy tích phân vòng $$2\pi a$$ chính bằng **từ thông $$\Phi$$ tập trung tại gốc** (bên trong ống dây solenoid), hiểu theo nghĩa phân bố Dirac. Phần này cần cẩn thận, xem bài [phân bố]({{ site.baseurl }}/contents/vi/chapter03/03_12_Distributions_Dirac/).

---

### Giải thích: Cầm tay giải phương trình vận chuyển song song và kiểm tra biến đổi gauge

Để thấy công thức holonomy $$U = \exp(iq \oint A)$$ không hề "rơi từ trên trời xuống" mà xuất phát trực tiếp từ phương trình vi phân năm nhất đại học, hãy tự tính từng bước:

1. **Phương trình vận chuyển song song trên $$S^1$$:** Một hàm sóng phức $$\psi(\theta)$$ được gọi là *vận chuyển song song* theo liên thông $$A = a\,d\theta$$ (với điện tích $$q$$) nếu đạo hàm hiệp biến của nó bằng 0:
   $$
   \left(\frac{d}{d\theta} - i q a\right)\psi(\theta) = 0 \iff \frac{d\psi}{d\theta} = i q a\,\psi(\theta).
   $$
2. **Giải nghiệm tường minh với điều kiện đầu $$\psi(0) = 1$$:** Phương trình vi phân cấp 1 đơn giản này có nghiệm duy nhất:
   $$
   \psi(\theta) = e^{i q a \theta}.
   $$
3. **Đi hết một vòng ($$\theta = 2\pi$$) và thay số với $$q = 1$$:**
   - Khi $$a = 0$$: $$\psi(2\pi) = e^{0} = 1$$ (không lệch pha).
   - Khi $$a = 1/2$$: $$\psi(2\pi) = e^{i\pi} = \mathbf{-1}$$ Hạt quay lại đúng điểm xuất phát nhưng pha lượng tử đã **đảo dấu hoàn toàn** — hai chùm giao thoa vòng hai phía ống dây bị đảo từ cộng hưởng (vân sáng) thành triệt tiêu (vân tối).
   - Khi $$a = 1$$: $$\psi(2\pi) = e^{2\pi i} = \mathbf{+1}$$ Dù từ thông $$\Phi = 2\pi$$ khác 0, sự xoay pha đúng một vòng trọn vẹn khiến vân giao thoa khớp lại như cũ (đây chính là hiện tượng **lượng tử hóa từ thông**.).
4. **Kiểm tra phép biến đổi gauge lớn:** Nếu ta đổi pha theo hàm đơn trị $$g(\theta) = e^{i k \theta}$$ (với $$k \in \mathbb{Z}$$), liên thông mới dịch chuyển một lượng nguyên: $$A' = A + \frac{1}{q} k\,d\theta \implies a' = a + \frac{k}{q}$$. Tính lại holonomy mới:
   $$
   U' = e^{i q \cdot 2\pi (a + k/q)} = e^{i q \cdot 2\pi a} \cdot \underbrace{e^{2\pi i k}}_{=\,1} = U!
   $$
   Hệ số thế $$a$$ thay đổi, nhưng **holonomy $$U$$ hoàn toàn bất biến** — đó là lý do chỉ $$U$$ (chứ không phải riêng $$A$$) mới là đại lượng đo được trong phòng thí nghiệm.

---

## 2. Nhiệm vụ

### Nhiệm vụ A: Pha sau một vòng (30 phút)

Với hạt có điện tích $$q$$, tính hệ số holonomy

$$
U=\exp\!\Big(iq\oint_{S^1}A\Big)=\exp(iq\cdot 2\pi a)
$$

cho $$a=0,\;1/2,\;1$$ (lấy $$q=1$$). Ghi rõ trường hợp nào $$U=1$$ và trường hợp nào $$U=-1$$.

**Viết:** với giá trị thông lượng $$\Phi = 2\pi a$$ nào thì holonomy là tầm thường ($$U=1$$)?

### Nhiệm vụ B: Phép biến đổi gauge (20 phút)

Trên mặt phẳng bỏ gốc, xét $$A'=A+d\lambda$$ với $$\lambda$$ là hàm trơn, đơn trị. Chứng minh $$\oint_{S^1} A'=\oint_{S^1} A$$ (do $$\oint_{S^1} d\lambda = \lambda(2\pi) - \lambda(0) = 0$$), từ đó suy ra hệ số holonomy $$U$$ là **bất biến gauge** (tức là đại lượng có thể đo được bằng thực nghiệm.).

Thảo luận (định tính): điều gì thay đổi nếu $$\lambda(\theta) = k\theta$$ tăng thêm $$2\pi k$$ ($$k \in \mathbb{Z}$$) sau khi đi hết một vòng (hàm góc đa trị, nhưng $$g(\theta) = e^{i\lambda(\theta)}$$ vẫn đơn trị — còn gọi là **phép biến đổi gauge lớn**)?

### Nhiệm vụ C: Ý chính của hiệu ứng Aharonov–Bohm (20 phút)

Viết không quá 120 chữ: vì sao vân giao thoa lại phụ thuộc vào thông lượng ở vùng mà hạt không hề đi qua, trong khi dọc đường đi thì $$B=0$$? (Gợi ý: hai đường đi vòng qua hai bên ống dây hợp lại thành một vòng kín bao quanh lỗ thủng, nên hiệu pha giữa hai nhánh chính bằng tích phân vòng $$\oint A$$.)

### Nhiệm vụ D: Thêm dòng vào từ điển (15 phút)

Thêm bốn dòng vào bảng vật lý ↔ toán: $$A$$, $$F$$, holonomy, phép biến đổi gauge. Mỗi dòng ghi rõ trạng thái.

### Nhiệm vụ E: Nhật ký

Ghi lại một lỗi bạn suýt mắc (ví dụ "$$F=0$$ ở mọi nơi nên $$A=0$$" hoặc nhầm lẫn giữa biến đổi gauge nhỏ và biến đổi gauge lớn).

---

## 3. Tiêu chí đạt

| Tiêu chí | Đạt |
|----------|-----|
| Tính toán | $$U$$ đúng với cả ba giá trị $$a$$ |
| Định lý Stokes | Giải thích cẩn thận mối liên hệ giữa thông lượng và tích phân vòng |
| Hiệu ứng AB | Trình bày rõ ràng, không khẳng định có truyền tín hiệu nhanh hơn ánh sáng |
| Nhật ký | Có ít nhất một cách hiểu sai được ghi lại |

---

## 4. Mở rộng (không bắt buộc)

Thay $$U(1)$$ bằng một liên thông ma trận $$SU(2)$$ hằng dọc theo vòng tròn (ví dụ $$A = i a \sigma_3\, d\theta$$ với $$\sigma_3 = \operatorname{diag}(1,-1)$$). Nếu $$A$$ hằng trong một gauge cố định, mũ có sắp thứ tự đường đi trở thành mũ ma trận thông thường. Tính $$\mathcal{P}\exp\oint A$$ khi $$A$$ là một phần tử sinh dạng đường chéo đơn giản và kiểm tra xem ma trận kết quả có thuộc $$SU(2)$$ không.

---

## Xem thêm

- [Lý thuyết gauge như hình học]({{ site.baseurl }}/contents/vi/chapter06/06_19_Gauge_Geometry_YM/)  
- [Thực hành: từ điển vật lý ↔ toán]({{ site.baseurl }}/contents/vi/chapter07/07_11_Explore_Physics_Math_Dictionary/)  
- [Nhóm Lie]({{ site.baseurl }}/contents/vi/chapter03/03_11_Lie_Groups_Particle_Physics/)

## Tài liệu tham khảo

- Y. Aharonov, D. Bohm, *Significance of electromagnetic potentials in the quantum theory*, Physical Review 115 (1959), 485–491.
- J. C. Baez, J. P. Muniain, *Gauge Fields, Knots and Gravity*, World Scientific (1994).
