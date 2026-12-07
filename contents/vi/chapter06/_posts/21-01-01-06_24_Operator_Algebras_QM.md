---
layout: post
title: "Đại số toán tử từ lý thuyết lượng tử"
chapter: '06'
order: 24
owner: Nguyen Le Linh
lang: vi
categories:
- chapter06
---

Trong cơ học lượng tử cho một hạt hay một vài qubit, mọi thứ gói gọn đẹp đẽ trong một không gian Hilbert duy nhất $$\mathcal{H}$$: định lý Stone–von Neumann thậm chí còn bảo đảm rằng với hữu hạn bậc tự do, mọi cách biểu diễn hệ thức giao hoán chuẩn đều tương đương nhau — chỉ cần chọn một không gian Hilbert là xong. Nhưng khi ta bước sang một **mảnh tinh thể vô hạn chứa $$10^{23}$$ spin** hay một **trường lượng tử** trải khắp không–thời gian, định lý duy nhất đó sụp đổ! Có vô số không gian Hilbert *không tương đương nhau* ứng với các pha vật chất khác nhau (như pha sắt từ hướng lên so với hướng xuống, hay hai nhiệt độ khác nhau). Trước tình thế ấy, John von Neumann, Francis Murray, Israel Gelfand và Mark Naimark đề xuất một cuộc đảo ngược tư duy: **đừng bắt đầu từ không gian trạng thái — hãy bắt đầu từ đại số các đại lượng đo được (đại số toán tử)**, còn không gian Hilbert chỉ xuất hiện sau như một *biểu diễn* phụ thuộc vào trạng thái vật lý bạn đang đứng trong đó.

Đây là một **bài tổng quan** trong nhánh Cầu nối Vật lý–Toán: đủ cấu trúc để bạn đọc tiếp các tài liệu sâu hơn, nhưng không phải giáo trình giải tích hàm. Mục tiêu là nắm cơ chế chính và học cách nói chính xác, tránh thổi phồng. Nên đọc kèm bài [không gian Hilbert và cơ học lượng tử]({{ site.baseurl }}/contents/vi/chapter06/06_18_Hilbert_Spectral_QM/) và bài [vật lý toán]({{ site.baseurl }}/contents/vi/chapter06/06_11_Mathematical_Physics/).

---

## Kiến thức cần nhớ: Lý thuyết Đại số toán tử đứng trên ba trụ cột nào?

Ở đại học, bạn đã quen với tập $$M_n(\mathbb{C})$$ các ma trận vuông $$n \times n$$: ta cộng được, nhân được (không giao hoán), lấy chuyển vị liên hợp $$A \mapsto A^*$$, và đo kích thước bằng chuẩn toán tử $$\|A\|$$. **Lý thuyết đại số toán tử** mở rộng giải tích ma trận sang vô hạn chiều qua ba trụ cột:

### 1. C*-đại số = "Tô pô học không giao hoán"
Một C*-đại số là đại số Banach có phép liên hợp thỏa đồng nhất thức vàng $$\|a^*a\| = \|a\|^2$$. Khi giao hoán, nó luôn có dạng $$C_0(X)$$ (hàm liên tục trên không gian $$X$$). Khi không giao hoán, nó là ngôn ngữ trừu tượng chuẩn để mô tả tập hợp các đại lượng đo được của một hệ lượng tử mà chưa cần gắn cứng vào một không gian Hilbert duy nhất.

### 2. Đại số von Neumann = "Lý thuyết độ đo không giao hoán"
Đóng theo tô pô yếu hơn (tương đương $$M'' = M$$), đại số von Neumann chứa rất nhiều **phép chiếu trực giao** (tương ứng với các phép đo "có/không"). Bảng phân loại các nhân tử (factor) thành **kiểu I, II, III** của Murray–von Neumann và Connes phát hiện những hiện tượng vô hạn chiều chưa từng có ở ma trận hữu hạn: "chiều liên tục" (kiểu II, nơi sinh ra đa thức nút Jones!) và đại số không có dấu vết hữu hạn nào (kiểu III, xuất hiện trong mọi vùng không–thời gian của lý thuyết trường lượng tử và vật lý hố đen).

### 3. Phép dựng GNS và Lý thuyết trường lượng tử đại số (AQFT)
Thay vì chọn sẵn không gian Hilbert, **phép dựng GNS** cho phép dựng ra một không gian Hilbert riêng $$\mathcal{H}_\omega$$ trực tiếp từ bất kỳ trạng thái kỳ vọng $$\omega$$ nào — nhờ đó giải thích tự nhiên các pha vật chất và khu vực siêu chọn khác nhau trên cùng một đại số quan sát.

---

## Mục tiêu học tập

Sau bài học, bạn có thể:

- Giải thích vì sao **các đại lượng quan sát được tạo thành một đại số** (có phép cộng, phép nhân, phép liên hợp), chứ không chỉ là "một danh sách ma trận".
- Phân biệt ở mức ý tưởng **C*-đại số** (đầy đủ theo chuẩn, thỏa $$\|a^*a\|=\|a\|^2$$) với **đại số von Neumann** (đóng theo tô pô toán tử yếu).
- Phát biểu ý chính của **phép dựng GNS**: từ một trạng thái dựng ra một biểu diễn trên không gian Hilbert.
- Nêu một động lực từ vật lý: hệ có vô hạn bậc tự do, quy tắc siêu chọn, hoặc tính địa phương trong lý thuyết trường lượng tử đại số.
- Tránh cách hiểu sai: "đại số toán tử chỉ là đại số tuyến tính viết cầu kỳ cho cùng các qubit hữu hạn".

**Kiến thức nền.** Bài [không gian Hilbert và phổ trong cơ học lượng tử]({{ site.baseurl }}/contents/vi/chapter06/06_18_Hilbert_Spectral_QM/); số phức và ma trận liên hợp.

---

## 1. Từ ma trận đến đại lượng quan sát trừu tượng

Trên $$\mathbb{C}^n$$, các đại lượng quan sát được là các ma trận Hermite ($$A = A^*$$). Tập các ma trận Hermite là một không gian vectơ thực, đóng với phép lấy đa thức của từng ma trận, nhưng chú ý rằng tích $$AB$$ của hai ma trận Hermite nói chung không còn Hermite nếu $$AB \neq BA$$ — nên muốn có phép nhân đầy đủ, ta làm việc trong toàn bộ đại số phức $$M_n(\mathbb{C})$$ chứa chúng. Ở dạng trừu tượng, khái niệm **\*-đại số có đơn vị** gói gọn đúng các phép toán đó: cộng, nhân, phần tử đơn vị, và phép đối hợp $$a\mapsto a^*$$ (những phần tử tự liên hợp $$a = a^*$$ chính là các đại lượng quan sát).

<div class="textbook-statement" markdown="1">
**Ý chính về mặt vật lý.** Những gì phòng thí nghiệm đo được và kết hợp được với nhau mới là thực thể cơ bản; không gian Hilbert chỉ là một **biểu diễn** của đại số đó, chứ không phải là đối tượng duy nhất định trước cho mọi pha vật lý.
</div>

### Video ngắn: Kính lọc phân cực và toán tử

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0b1020;" src="{{ site.baseurl }}/public/videos/reels/polarizer-noncommuting-observables_vi.mp4"></video>
</div>

Video dài khoảng 3 phút 9 giây, bản đầu chưa có lời (thuyết minh tiếng Việt sẽ được thêm sau). Nội dung: ba kính lọc ngang, chéo, dọc cho lại $$1/8$$ cường độ; định luật Malus $$I=\tfrac12\cos^2\theta\sin^2\theta$$; phép chiếu ngang và chéo không giao hoán; vết của giao hoán tử bằng 0 nên $$xp-px=i\hbar$$ cần vô hạn chiều; ma trận đồng hồ và dịch với $$ZX=\omega XZ$$; đẳng thức C* $$\lVert A^*A\rVert=\lVert A\rVert^2$$ và phép dựng GNS. Câu đố: kính lọc $$0^\circ, 30^\circ, 90^\circ$$.

---

## 2. C*-đại số (kiểm soát bằng chuẩn)

Một **C*-đại số** là một *-đại số Banach (tức đầy đủ theo một chuẩn $$\|\cdot\|$$) thỏa mãn đúng một đẳng thức vàng gọi là **đồng nhất thức C***:

$$
\|a^*a\| = \|a\|^2.
$$

Đẳng thức trông ngắn ngủi này lại có sức mạnh phi thường: nó khóa chặt *chuẩn giải tích* vào *cấu trúc đại số* (nếu một *-đại số có chuẩn C* thì chuẩn đó là **duy nhất**!). Nhờ nó, ta có phép tính hàm liên tục với các phần tử chuẩn tắc, công thức bán kính phổ, và một lý thuyết biểu diễn cực kỳ phong phú.

Hai ví dụ nền tảng luôn đáng nhớ:
1. **Không giao hoán:** $$B(\mathcal{H})$$ — đại số tất cả toán tử tuyến tính bị chặn trên một không gian Hilbert $$\mathcal{H}$$ (ví dụ hữu hạn chiều chính là $$M_n(\mathbb{C})$$).
2. **Giao hoán:** $$C_0(X)$$ — đại số các hàm liên tục triệt tiêu ở vô cực trên một không gian Hausdorff compact địa phương $$X$$, với chuẩn cực đại $$\|f\| = \sup_{x\in X}\vert f(x)\vert $$ và phép đối hợp là liên hợp phức $$f^*(x) = \overline{f(x)}$$. **Định lý Gelfand–Naimark** khẳng định *mọi* C*-đại số giao hoán đều có dạng này!

**Cầu nối sang hình học.** Hình học không giao hoán bắt đầu khi ta coi một C*-đại số không giao hoán như "đại số hàm trên một không gian lượng tử" (xem [bài tổng quan về NCG]({{ site.baseurl }}/contents/vi/chapter06/06_25_Noncommutative_Geometry_Map/)).

---

## 3. Đại số von Neumann (đóng theo tô pô yếu)

Một **đại số von Neumann** là một *-đại số các toán tử bị chặn trên không gian Hilbert $$\mathcal{H}$$, đóng theo tô pô toán tử yếu. Định lý giao hoán tử kép nổi tiếng của von Neumann chỉ ra rằng điều kiện tô pô này tương đương hoàn toàn với điều kiện đại số thuần túy $$M'' = M$$ (với $$M'$$ là tập mọi toán tử giao hoán với tất cả phần tử của $$M$$).

Các khối xây dựng cơ bản nhất của đại số von Neumann là các **nhân tử (factor)** — những đại số có tâm tầm thường ($$M \cap M' = \mathbb{C}\cdot I$$). Murray và von Neumann khởi đầu, rồi Alain Connes (Huy chương Fields 1982) hoàn thiện bảng phân loại kinh điển các nhân tử thành ba kiểu:
- **Kiểu I:** Bao gồm $$M_n(\mathbb{C})$$ và $$B(\mathcal{H})$$ — đây là thế giới cơ học lượng tử thông thường, nơi tồn tại các phép chiếu tối tiểu (tương ứng với trạng thái thuần cô lập).
- **Kiểu II:** Không còn phép chiếu tối tiểu nào (mọi không gian con đều có thể chia nhỏ mãi!), nhưng vẫn tồn tại một hàm vết (trace) cho phép gán "số chiều liên tục" nhận mọi giá trị thực trong $$[0,1]$$ hoặc $$[0,\infty]$$. Kiểu này xuất hiện tự nhiên khi lấy giới hạn chuỗi spin vô hạn ở nhiệt độ vô cùng, và gắn sâu sắc với lý thuyết nút (đa thức Jones ra đời từ chính chỉ số của đại số con kiểu $$\mathrm{II}_1$$!).
- **Kiểu III:** Không có cả phép chiếu tối tiểu lẫn vết hữu hạn! Nhờ lý thuyết modular **Tomita–Takesaki**, Connes phân loại sâu hơn kiểu III và phát hiện chính thời gian nhiệt động học (trạng thái KMS) sinh ra dòng tự đẳng cấu nội tại của đại số. Đây chính là kiểu đại số xuất hiện trong các vùng hữu hạn của lý thuyết trường lượng tử và gần đây còn trở lại nóng hổi trong vật lý hố đen lượng tử.

---

## 4. Trạng thái, phép dựng GNS, siêu chọn

Nếu ta không có sẵn không gian Hilbert, làm sao định nghĩa "trạng thái lượng tử"? Ta chỉ cần một **trạng thái** trên C*-đại số $$\mathcal{A}$$: một phiếm hàm tuyến tính $$\omega: \mathcal{A} \to \mathbb{C}$$ dương ($$\omega(a^*a) \ge 0$$) và chuẩn hóa ($$\omega(1) = 1$$) — bạn có thể hiểu $$\omega(a)$$ đơn giản là **giá trị kỳ vọng** đo được của đại lượng $$a$$!

**Phép dựng GNS (Gelfand–Naimark–Segal)** cho một kết quả tuyệt đẹp: từ bất kỳ trạng thái $$\omega$$ nào trên $$\mathcal{A}$$, ta có thể dựng ngược ra một bộ ba $$(\mathcal{H}_\omega, \pi_\omega, \Omega)$$ gồm một không gian Hilbert, một biểu diễn của $$\mathcal{A}$$, và một vectơ đơn vị cyclic $$\Omega$$ sao cho

$$
\omega(a) = \langle \pi_\omega(a)\Omega, \Omega \rangle.
$$

### Giải thích: tự tay chạy phép dựng GNS trên $$M_2(\mathbb{C})$$

Phép dựng GNS nghe rất trừu tượng, nhưng trên đại số ma trận $$2\times 2$$ là $$\mathcal{A} = M_2(\mathbb{C})$$, bạn có thể làm từng bước bằng tay trong 4 dòng:

1. **Chọn một trạng thái thuần $$\omega_1$$:** Với ma trận $$A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$$, đặt $$\omega_1(A) = a$$ (lấy phần tử góc trên trái). Dễ kiểm tra $$\omega_1(I) = 1$$ và $$\omega_1(A^*A) = \vert a\vert ^2 + \vert c\vert ^2 \ge 0$$.
2. **Định nghĩa nửa tích vô hướng và tìm phần tử "có độ dài 0":** Đặt $$\langle A, B\rangle_{\omega_1} = \omega_1(A^*B) = \overline{a_1}a_2 + \overline{c_1}c_2$$ — thực chất chính là tích vô hướng của **cột thứ nhất** của $$A$$ và $$B$$! Các ma trận có "độ dài 0" (tập hạt nhân $$\mathcal{N}_{\omega_1}$$) là những ma trận có $$\vert a\vert ^2 + \vert c\vert ^2 = 0$$, tức mọi ma trận dạng $$\begin{pmatrix} 0 & b \\ 0 & d \end{pmatrix}$$ (cột 1 bằng 0).
3. **Lấy không gian thương $$\mathcal{H}_{\omega_1} = \mathcal{A}/\mathcal{N}_{\omega_1}$$:** Hai ma trận đồng dư nhau khi và chỉ khi có chung cột 1, nên $$\mathcal{H}_{\omega_1} \cong \mathbb{C}^2$$ với vectơ cyclic $$\Omega = [I] = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$$! Phép nhân trái $$\pi_{\omega_1}(A)[B] = [AB]$$ chính là nhân ma trận $$A$$ vào cột 1, và ta kiểm tra ngay:
   $$
   \langle \Omega, \pi_{\omega_1}(A)\Omega \rangle = \begin{pmatrix} 1 & 0 \end{pmatrix}\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} 1 \\ 0 \end{pmatrix} = a = \omega_1(A)!
   $$
4. **Đổi sang trạng thái hỗn hợp $$\omega_{\mathrm{tr}}(A) = \frac{1}{2}\operatorname{tr}(A) = \frac{a+d}{2}$$:** Lúc này $$\omega_{\mathrm{tr}}(A^*A) = \frac{1}{2}(\vert a\vert ^2+\vert b\vert ^2+\vert c\vert ^2+\vert d\vert ^2) = 0 \iff A = 0$$! Hạt nhân rỗng, nên không gian Hilbert GNS thu được có tới **4 chiều** ($$\mathcal{H}_{\omega_{\mathrm{tr}}} \cong \mathbb{C}^4$$), hoàn toàn khác $$\mathbb{C}^2$$!

Điều kỳ diệu tương tự xảy ra ở vô hạn chiều: xét một chuỗi vô hạn các spin $$1/2$$ nằm dọc trục số nguyên $$\mathbb{Z}$$. Trạng thái $$\omega_\uparrow$$ (tất cả spin đều chỉ lên) và trạng thái $$\omega_\downarrow$$ (tất cả spin đều chỉ xuống) cùng xác định trên chung một C*-đại số các phép đo cục bộ. Nhưng khi dùng phép dựng GNS, hai không gian Hilbert $$\mathcal{H}_{\omega_\uparrow}$$ và $$\mathcal{H}_{\omega_\downarrow}$$ lại **không tương đương unita** — không có thao tác hữu hạn nào lật được cùng lúc vô hạn spin từ lên sang xuống! Trong ngôn ngữ vật lý, các biểu diễn không tương đương như vậy tách thế giới thành các **khu vực siêu chọn** (superselection sector), giải thích cả hiện tượng phá vỡ đối xứng tự phát lẫn sự bảo toàn tuyệt đối của điện tích.

---

## 5. Lý thuyết trường lượng tử đại số (ý chính)

**Lưới Haag–Kastler** (Algebraic QFT) gán cho mỗi vùng mở bị chặn $$\mathcal{O}$$ trong không–thời gian Minkowski một đại số von Neumann $$\mathcal{A}(\mathcal{O})$$ gồm các đại lượng có thể đo đạc bên trong vùng $$\mathcal{O}$$, thỏa ba tiên đề vật lý cốt lõi:
1. *Đẳng điệu:* vùng lớn hơn chứa đại số lớn hơn ($$\mathcal{O}_1 \subset \mathcal{O}_2 \Rightarrow \mathcal{A}(\mathcal{O}_1) \subset \mathcal{A}(\mathcal{O}_2)$$).
2. *Tính địa phương (nhân quả Einstein):* hai đại lượng đo ở hai vùng cách nhau kiểu không gian (ánh sáng không kịp truyền tới nhau) thì phải **giao hoán** ($$[\mathcal{A}(\mathcal{O}_1), \mathcal{A}(\mathcal{O}_2)] = 0$$).
3. *Tính hiệp biến Poincaré:* đối xứng không–thời gian tác động nhất quán lên lưới đại số.

Hạt, tán xạ và trường được dựng lại từ chính cấu trúc của lưới này. Về trạng thái hiện nay: đây là một khung tiên đề toán học rất mạnh và sắc bén, nhưng việc xây dựng tường minh một lưới thỏa mọi tiên đề cho lý thuyết có tương tác ở 4 chiều vẫn là thách thức cực khó — cùng họ bài toán mở với lý thuyết trường lượng tử kiến thiết ([bài toán khe khối lượng Yang–Mills]({{ site.baseurl }}/contents/vi/chapter01/01_10_Yang_Mills_Mass_Gap/), [tích phân đường]({{ site.baseurl }}/contents/vi/chapter06/06_20_Path_Integrals_Math_Status/)).

---

## 6. Nói chính xác, tránh thổi phồng

| Khẳng định | Đánh giá | Sửa lại |
|------------|------|-----|
| "Mọi lý thuyết lượng tử chỉ là ma trận." | Thiếu | Hệ vô hạn cần đến đại số và biểu diễn. |
| "von Neumann đã giải xong lý thuyết trường lượng tử." | Nói quá | Lý thuyết cấu trúc rất sâu, nhưng việc dựng các lý thuyết cụ thể vẫn còn mở. |
| "Có C*-đại số là xong hình học không giao hoán." | Sai | C*-đại số chỉ là một trụ cột; bộ ba phổ còn đi xa hơn. |

---

## Tài liệu tham khảo

1. Bratteli & Robinson, *Operator Algebras and Quantum Statistical Mechanics* (Đại số toán tử và cơ học thống kê lượng tử).  
2. Haag, *Local Quantum Physics* (Vật lý lượng tử địa phương).  
3. Trong khóa học: [Không gian Hilbert và cơ học lượng tử]({{ site.baseurl }}/contents/vi/chapter06/06_18_Hilbert_Spectral_QM/), [Hình học không giao hoán]({{ site.baseurl }}/contents/vi/chapter06/06_25_Noncommutative_Geometry_Map/), [Vật lý toán]({{ site.baseurl }}/contents/vi/chapter06/06_11_Mathematical_Physics/).  
