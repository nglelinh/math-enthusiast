---
layout: post
title: "Cơ học thống kê và xác suất"
chapter: '06'
order: 27
lang: vi
categories:
- chapter06
---

Trên một lưới hữu hạn $$\Lambda \subset \mathbb{Z}^d$$, gán cho mỗi đỉnh $$i$$ một spin $$\sigma_i \in \{-1, +1\}$$ với năng lượng $$H(\sigma) = -\sum_{i\sim j}\sigma_i\sigma_j$$ và hàm phân hoạch $$Z(\beta) = \sum_{\sigma} e^{-\beta H(\sigma)}$$. Khi $$\lvert\Lambda\rvert$$ hữu hạn, $$\frac{1}{\lvert\Lambda\rvert}\ln Z(\beta)$$ là hàm giải tích theo nghịch đảo nhiệt độ $$\beta$$; nhưng trong giới hạn nhiệt động $$\lvert\Lambda\rvert \to \infty$$ với $$d \ge 2$$, nó xuất hiện điểm không khả vi tại $$\beta_c$$ — định nghĩa toán học của **chuyển pha**.

## 1. Từ vi mô đến vĩ mô trong một công thức

Xét một hệ có hữu hạn cấu hình $$s$$, mỗi cấu hình có năng lượng $$E(s)$$:

$$
Z(\beta)=\sum_s e^{-\beta E(s)},\qquad
\langle O\rangle=\frac{1}{Z}\sum_s O(s)\,e^{-\beta E(s)}.
$$

**Hàm phân hoạch** $$Z(\beta)$$ không chỉ là hằng số chuẩn hóa cho tổng xác suất bằng 1 — nó là "hàm sinh vạn năng" của cả hệ. Chỉ cần lấy đạo hàm của $$\log Z(\beta)$$ theo $$\beta$$, ta rút ngay ra mọi đại lượng vĩ mô: chẳng hạn $$-\frac{\partial}{\partial \beta}\log Z = \langle E\rangle$$ (năng lượng trung bình) và $$\frac{\partial^2}{\partial \beta^2}\log Z = \operatorname{Var}(E)$$ (phương sai năng lượng, tỷ lệ trực tiếp với nhiệt dung.). Năng lượng tự do $$F=-\beta^{-1}\log Z$$ gói gọn toàn bộ nhiệt động học cân bằng, còn xác suất $$p(s)\propto e^{-\beta E(s)}$$ gọi là trọng số **Boltzmann–Gibbs**.

### Giải thích: tự tay giải trọn vẹn mô hình Ising 2 spin

Để thấy tận mắt hàm phân hoạch sinh ra mọi đại lượng vĩ mô như thế nào, hãy tính bằng tay một "nam châm mini" chỉ gồm **2 spin** $$\sigma_1, \sigma_2 \in \{+1, -1\}$$ tương tác với năng lượng $$E(\sigma_1, \sigma_2) = -J\sigma_1\sigma_2$$ (với $$J > 0$$, hai spin thích chỉ cùng chiều):

1. **Liệt kê cả 4 cấu hình và trọng số Boltzmann:**
   - Hai cấu hình cùng chiều $$(+1, +1)$$ và $$(-1, -1)$$: năng lượng $$E = -J$$, mỗi cấu hình có trọng số $$e^{+\beta J}$$.
   - Hai cấu hình ngược chiều $$(+1, -1)$$ và $$(-1, +1)$$: năng lượng $$E = +J$$, mỗi cấu hình có trọng số $$e^{-\beta J}$$.
2. **Tính hàm phân hoạch $$Z(\beta)$$:**
   $$
   Z(\beta) = 2e^{\beta J} + 2e^{-\beta J} = 4\cosh(\beta J).
   $$
3. **Đọc năng lượng trung bình và tương quan bằng đạo hàm của $$\log Z$$:**
   $$
   \langle E \rangle = -\frac{\partial}{\partial\beta}\log\bigl(4\cosh(\beta J)\bigr) = -J\tanh(\beta J).
   $$
   Từ $$E = -J\sigma_1\sigma_2$$, ta đọc ra ngay **độ tương quan hai spin**:
   $$
   \langle \sigma_1\sigma_2 \rangle = \frac{2e^{\beta J} - 2e^{-\beta J}}{4\cosh(\beta J)} = \tanh(\beta J).
   $$
4. **Thử hai mốc nhiệt độ bằng số cụ thể:**
   - **Nhiệt độ cao ($$\beta J = 0.1$$):** $$\langle \sigma_1\sigma_2 \rangle = \tanh(0.1) \approx 0.10$$ — hai spin gần như chỉ ngẫu nhiên độc lập nhau.
   - **Nhiệt độ thấp ($$\beta J = 3$$):** $$\langle \sigma_1\sigma_2 \rangle = \tanh(3) \approx 0.995$$ — xác suất hai spin khóa cùng chiều vượt quá $$99.7\%$$
   - Nhưng hãy để ý: hàm $$\tanh(\beta J)$$ hoàn toàn trơn nhẵn, không hề có góc nhọn. Điều đó minh họa sống động vì sao chỉ khi cho số spin $$N \to \infty$$ mới có thể xuất hiện bước nhảy chuyển pha sắc lẹm.

**Cơ chế chính.** Một đại lượng vĩ mô ở trạng thái cân bằng là **kỳ vọng theo một phân bố xác suất có trọng số theo năng lượng**, chứ không phải giá trị dọc theo một quỹ đạo cơ học riêng lẻ.

---

## 2. Giới hạn nhiệt động và các pha

Với bất kỳ hệ **hữu hạn** nào (dù $$N = 10^{23}$$), hàm phân hoạch $$Z_N(\beta)$$ là một tổng hữu hạn các hàm mũ dương $$e^{-\beta E(s)} > 0$$, nên mật độ năng lượng tự do $$f_N(\beta) = -\frac{1}{\beta N}\log Z_N(\beta)$$ luôn là một **hàm giải tích trơn vô hạn**, không bao giờ có góc nhọn hay bước nhảy. Chỉ khi lấy **giới hạn nhiệt động** $$N \to \infty$$ (với mật độ cố định), giới hạn $$f(\beta) = \lim_{N\to\infty} f_N(\beta)$$ mới có thể xuất hiện **điểm kỳ dị không giải tích** — đó mới là định nghĩa toán học chặt chẽ của **chuyển pha** (chuyển pha loại một ứng với đạo hàm bậc nhất nhảy vọt như nước hóa hơi; chuyển pha loại hai hay điểm tới hạn ứng với đạo hàm bậc hai phân kỳ như nam châm ở nhiệt độ Curie). Vì vậy, ở thể tích vô hạn, ta định nghĩa trạng thái cân bằng thông qua họ các điều kiện tương thích địa phương (phương trình DLR — Dobrushin–Lanford–Ruelle) cho **độ đo Gibbs**; khi phương trình DLR có nhiều hơn một nghiệm, hệ có sự cùng tồn tại của nhiều pha.

**Mô hình Ising.** Trên mỗi đỉnh $$i$$ của một mạng lưới (như lưới vuông $$\mathbb{Z}^d$$), ta đặt một spin $$\sigma_i \in \{+1, -1\}$$ với năng lượng $$E(\sigma) = -J\sum_{i\sim j}\sigma_i\sigma_j$$ (các spin hàng xóm thích chỉ cùng chiều để giảm năng lượng).
- Ở **1 chiều** ($$\mathbb{Z}$$): Ernst Ising chứng minh năm 1925 rằng *không có chuyển pha* ở mọi nhiệt độ dương (chỉ cần một vết đứt gãy cũng đủ phá trật tự toàn dây).
- Ở **2 chiều** ($$\mathbb{Z}^2$$): Lars Onsager (1944) giải chính xác năng lượng tự do và chỉ ra một chuyển pha sắc nét tại $$\beta_c J = \frac{1}{2}\ln(1+\sqrt{2})$$ — một trong những cột mốc vĩ đại nhất nơi vật lý gặp toán học chặt chẽ.
- Ở **3 chiều** trở lên: chuyển pha tồn tại (lập luận đường biên Peierls), nhưng không có công thức giải tích đóng kiểu Onsager; việc hiểu chính xác các số mũ tới hạn của Ising 3 chiều vẫn là một lĩnh vực nghiên cứu sôi động (từ bootstrap bảo giác đến xác suất hình học).

---

## 3. Cấu trúc xác suất

| Ý tưởng | Vai trò |
|---------|---------|
| Độ lệch lớn | Xác suất của sự kiện hiếm giảm theo hàm mũ, với "chi phí" (hàm tốc độ) tính được, liên hệ trực tiếp với entropy và năng lượng tự do |
| Tương quan suy giảm / tính trộn | Liên quan đến tính duy nhất của độ đo Gibbs và tốc độ hội tụ của thuật toán lấy mẫu MCMC |
| Giới hạn tỷ lệ | Trường liên tục xuất hiện từ mô hình mạng lưới (liên hệ với nhóm tái chuẩn hóa, SLE trong 2 chiều — mang về các Huy chương Fields cho Werner, Smirnov, Duminil-Copin) |
| Hiện tượng tập trung | Cấu hình điển hình nằm sát giá trị kỳ vọng (theo tinh thần các kết quả của Michel Talagrand cho thủy tinh spin) |

Cơ học thống kê là **nguồn sinh ra hàng loạt định lý xác suất hiện đại**, chứ không chỉ là nơi áp dụng bài toán đếm tổ hợp ở trình độ đại học.

### Video ngắn: Percolation: ngưỡng thấm

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0b1020;" src="{{ site.baseurl }}/public/videos/reels/percolation-threshold_vi.mp4"></video>
</div>

Video dài khoảng 3 phút 6 giây. Nội dung: mở mỗi ô với xác suất $$p$$ và tô màu các cụm; xác suất vượt qua với $$L=16, 32, 64$$ dốc dần quanh $$p_c\approx 0{,}593$$; tỷ lệ cụm lớn nhất tăng vọt sau ngưỡng; đối ngẫu cạnh trên lưới vuông và định lý Kesten $$p_c=1/2$$; bất biến thang đo tại ngưỡng, Smirnov và công thức Cardy. Câu đố: $$p=0{,}3$$, xác suất cả 4 ô kề đều đóng.

---

## 4. Liên kết với lý thuyết trường lượng tử và nhóm tái chuẩn hóa

Về mặt hình thức, lý thuyết trường lượng tử Euclid trông giống hệt một lý thuyết trường thống kê liên tục, trong đó tác dụng Euclid $$S_E[\phi]$$ đóng vai trò năng lượng $$E(s)$$ và $$\hbar$$ đóng vai trò nhiệt độ $$k_B T$$ ([tích phân đường]({{ site.baseurl }}/contents/vi/chapter06/06_20_Path_Integrals_Math_Status/)). Hiện tượng tới hạn (nơi độ dài tương quan tiến ra vô cùng) và quá trình lấy giới hạn liên tục từ mạng lưới được tổ chức bằng nhóm tái chuẩn hóa ([nhóm tái chuẩn hóa]({{ site.baseurl }}/contents/vi/chapter06/06_22_Renormalization_Group/)). Lý thuyết trường kiến thiết thường kiểm soát các xấp xỉ trên mạng lưới hữu hạn rồi lấy giới hạn nhiệt động và giới hạn bước lưới về $$0$$ — cùng một tinh thần giải tích với cơ học thống kê trên thể tích vô hạn.

---

## 5. Nói chính xác, tránh thổi phồng

| Khẳng định | Đánh giá | Sửa lại |
|------------|------|-----|
| "Chuyển pha là khi đồ thị trông gián đoạn." | Thiếu chặt chẽ | Về mặt toán học, chuyển pha gắn với giới hạn nhiệt động và điểm kỳ dị của năng lượng tự do. |
| "Cơ học thống kê chỉ dùng cho hóa học." | Sai | Nó liên hệ trực tiếp với toán thuần túy qua xác suất, phương trình đạo hàm riêng, lý thuyết trường lượng tử. |
| "Onsager giải được Ising 2 chiều nên mọi hiện tượng tới hạn đã được hiểu." | Sai | Ising 2 chiều là một kết quả đẹp; lý thuyết tổng quát (đặc biệt ở chiều 3 và các hệ không cân bằng, chảy rối) vẫn còn rất nhiều vấn đề mở. |

---

## Tài liệu tham khảo

1. Baxter, *Exactly Solved Models in Statistical Mechanics* (Các mô hình giải được chính xác trong cơ học thống kê).  
2. Georgii, *Gibbs Measures and Phase Transitions* (Độ đo Gibbs và chuyển pha).  
3. Trong tuyển tập: [Vật lý toán]({{ site.baseurl }}/contents/vi/chapter06/06_11_Mathematical_Physics/), [Nhóm tái chuẩn hóa]({{ site.baseurl }}/contents/vi/chapter06/06_22_Renormalization_Group/), [Xác suất]({{ site.baseurl }}/contents/vi/chapter03/03_04_Probability_Data_Science/).
