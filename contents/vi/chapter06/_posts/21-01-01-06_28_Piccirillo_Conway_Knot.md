---
layout: post
title: "Piccirillo và nút Conway: Khi ‘bài tập về nhà’ thành Annals"
chapter: '06'
order: 28
lang: vi
categories:
- chapter06
---

Một nút $$K \subset S^3$$ được gọi là **nút lát trơn** (smoothly slice) nếu nó là biên của một đĩa 2 chiều nhúng trơn trong quả cầu 4 chiều $$B^4$$. Nút Conway (11 giao điểm) có mọi bất biến cổ điển — kể cả đa thức Alexander $$\Delta_K(t) = 1$$ — đều khớp với nút lát; thực tế nó *là* nút lát tôpô (Freedman). Năm 2018, **Lisa Piccirillo** dựng một nút đồng hành có cùng vết 4 chiều (knot trace) rồi dùng bất biến $$s$$ của Rasmussen để chứng minh nút Conway **không** là nút lát trơn, khép lại bài toán mở hơn 50 năm.

## 1. Nút, quan hệ concordance, và hai loại đĩa

Một **nút** là một đường tròn nhúng trơn trong $$S^3$$ (một vòng kín trong không gian, xét sai khác một phép đồng luân đẳng cấu, tức là biến dạng mà không cắt dây).

Theo nghĩa cổ điển, một nút là tầm thường trong không gian 3 chiều nếu nó là biên của một đĩa nhúng trong $$S^3$$. **Concordance** (Fox) là phiên bản bốn chiều: ta hỏi nút có là biên của một đĩa nhúng trong **quả cầu 4 chiều** $$B^4$$, có biên là $$S^3$$, hay không.

| Khái niệm | Loại đĩa được phép |
|-----------|-------------------|
| **Slice trơn** (các bài báo hiện đại thường chỉ gọi là "slice") | Đĩa nhúng **trơn** $$\Delta\subset B^4$$, $$\partial\Delta=K$$ |
| **Slice tôpô** | Đĩa **phẳng địa phương** theo nghĩa tôpô (cho phép các đĩa "nhăn" kiểu Freedman) |

Có nhiều nút slice khác nút tầm thường (chẳng hạn nối nút ba lá với ảnh gương của chính nó tạo thành nút vuông — *square knot* — luôn slice trơn), và có nhiều nút slice tôpô nhưng **không** slice trơn. Sự khác biệt này là dấu hiệu, ở chiều thấp, của cùng hiện tượng làm cho đa tạp 4 chiều trơn "hoang dã" hơn đa tạp tôpô; xem §8 và [Donaldson–SW]({{ site.baseurl }}/contents/vi/chapter06/06_23_Donaldson_Seiberg_Witten/).

<div class="textbook-statement" markdown="1">
**Ý chính.** *Nút slice là nút trở thành "nút tầm thường khi nhìn từ bốn chiều"; nhưng phải nói rõ đĩa có trơn hay không.*
</div>

---

## 2. Hồ sơ nút Conway (vì sao đây là trường hợp nhỏ cuối cùng)

| Sự kiện | Chi tiết |
|---------|----------|
| Sơ đồ | **11 điểm giao**; ký hiệu Rolfsen **11n34** |
| Lịch sử | Conway lập bảng nút (khoảng 1970), đầy đủ đến 11 điểm giao |
| Nút anh em | Là **đột biến dương** (positive mutant) của nút **Kinoshita–Terasaka (KT)**; đây là cặp đột biến dương nhỏ nhất |
| Đa thức Alexander | $$\Delta=1$$ (thuộc nhóm nút không tầm thường nhỏ nhất có tính chất này) |
| Slice tôpô | Cả nút Conway và nút KT đều **slice tôpô** (Freedman, thập niên 1980) |
| KT, slice trơn | Dễ chỉ ra là **slice trơn** |
| Conway, slice trơn | **Còn mở cho đến Piccirillo (2018)** |

**Đột biến dương.** Hãy hình dung bạn khoanh một hình cầu nhỏ (gọi là *mặt cầu Conway*) cắt sợi dây nút tại đúng bốn điểm, chia nút thành phần bên trong và phần bên ngoài ("tangle"). Cắt phần bên trong ra, xoay $$180^\circ$$ như lật mặt một đồng xu rồi dán bốn đầu dây trở lại — nút mới thu được gọi là một **đột biến** (mutant). Đột biến dương là đột biến giữ được hướng của sợi dây một cách nhất quán. Điều oái oăm là phép đột biến bảo toàn gần như toàn bộ các bất biến 3 chiều kinh điển (đa thức Alexander, Jones, HOMFLY, Kauffman; thể tích hyperbolic; phủ rẽ nhánh hai lá; …). Thậm chí nhiều bất biến hiện đại còn được *giả thuyết* là không đổi dưới phép đột biến. Vì vậy, xác định tính slice của **một đột biến dương của nút đã slice** (như KT) cực kỳ hóc búa: gần như mọi máy dò đều báo kết quả giống hệt nút slice.

**Vì sao $$\Delta=1$$ gây khó.** Các vật cản abel và hầu hết vật cản metabel đều triệt tiêu. Về tính slice tôpô, định lý đĩa của Freedman đã cho câu trả lời khẳng định cho mọi nút có $$\Delta = 1$$; câu hỏi duy nhất còn lại là về tính **trơn**.

### Giải thích: tự tay tính đa thức Alexander–Conway và hiểu điểm mù $$\Delta = 1$$

Để tự tay chạm vào cách một bất biến nút phát hiện (hoặc bỏ sót.) nút không slice, hãy tính **đa thức Conway $$\nabla_K(z)$$** — phiên bản gọn gàng do chính John Conway tìm ra cho đa thức Alexander (với $$\Delta_K(t) = \nabla_K(t^{1/2} - t^{-1/2})$$). Đa thức này xác định hoàn toàn bằng đúng 3 quy tắc sơ cấp:
- $$\nabla_{\text{vòng tròn}}(z) = 1$$;
- $$\nabla_{\text{2 vòng rời nhau}}(z) = 0$$;
- **Quan hệ skein tại một điểm giao:** $$\nabla_{L_+}(z) - \nabla_{L_-}(z) = z\,\nabla_{L_0}(z)$$ (trong đó $$L_+$$ là điểm giao dương, $$L_-$$ là đổi chiều trên–dưới tại điểm giao đó, còn $$L_0$$ là tách mượt không cắt nhau).

1. **Bước 1 — Tính cho liên kết Hopf $$H_+$$ (hai vòng móc vào nhau một lần):** Đổi chiều 1 điểm giao khiến hai vòng bung rời nhau ($$\nabla = 0$$); còn tách mượt tại điểm giao đó ghép hai vòng thành 1 vòng tròn tầm thường duy nhất ($$\nabla = 1$$). Thay vào quan hệ skein:
   $$
   \nabla_{H_+}(z) - 0 = z \cdot 1 \implies \nabla_{H_+}(z) = z.
   $$
2. **Bước 2 — Tính cho nút ba lá phải (trefoil $$3_1$$):** Đổi chiều 1 điểm giao của nút ba lá khiến nó bung thành vòng tròn tầm thường ($$\nabla = 1$$); còn tách mượt tại điểm giao đó biến nó thành chính liên kết Hopf $$H_+$$ ($$\nabla = z$$). Thay vào quan hệ skein:
   $$
   \nabla_{3_1}(z) - 1 = z \cdot z \implies \nabla_{3_1}(z) = 1 + z^2 \quad \bigl(\text{tức } \Delta_{3_1}(t) = t - 1 + t^{-1}\bigr).
   $$
3. **Kiểm tra điều kiện slice cổ điển (Fox–Milnor):** Một định lý kinh điển khẳng định nếu nút $$K$$ slice thì đa thức Alexander của nó phải phân tích được thành $$\Delta_K(t) = f(t)f(t^{-1})$$. Với nút ba lá, $$t - 1 + t^{-1}$$ bất khả quy trên $$\mathbb{Z}[t^{\pm 1}]$$ nên **không** viết được dạng $$f(t)f(t^{-1})$$ — ta chứng minh ngay nút ba lá *không slice*.
4. **Cái bẫy của nút Conway:** Trái ngược hoàn toàn, nút Conway có $$\nabla_C(z) = 1$$ (tức $$\Delta_C(t) = 1 = 1 \cdot 1$$) — giống hệt vòng tròn tầm thường. Cả điều kiện Fox–Milnor lẫn mọi vật cản đại số cổ điển đều hoàn toàn "mù", mở màn cho nước cờ 0-vết của Piccirillo ở Mục 4–6 bên dưới.

**Phát biểu phân loại (trong bài báo).** Giải quyết nút Conway là hoàn tất phân loại **nút slice dưới 13 điểm giao** (bảng Cha–Livingston). Các bài phổ biến khoa học nói: trong các nút có **không quá 12 điểm giao**, chỉ còn tính slice trơn của nút Conway là chưa biết. Hai cách nói cho cùng một bức tranh.

**Ví dụ đầu tiên (trong bài báo, không phụ thuộc câu chuyện cá nhân).** Piccirillo cho **ví dụ đầu tiên** về một nút đồng thời:

1. không slice trơn,  
2. **slice tôpô**, và  
3. là **đột biến dương của một nút slice**.

Các ví dụ đột biến không slice trước đó (Kirk–Livingston, …) dùng phương pháp metabel, vốn cũng cản trở tính slice *tôpô*. Vì thế chúng không áp dụng được cho những nút đã slice tôpô theo Freedman như nút Conway.

### Video ngắn: Quy tắc skein và nút Conway

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0b1020;" src="{{ site.baseurl }}/public/videos/reels/conway-skein-slice_vi.mp4"></video>
</div>

Video dài khoảng 3 phút 11 giây. Nội dung: quy tắc skein $$\nabla_{L_+}-\nabla_{L_-}=z\,\nabla_{L_0}$$ tính đa thức Conway; cây skein của nút ba lá cho $$\nabla=1+z^2$$; điều kiện Fox–Milnor $$\Delta(t)=f(t)f(t^{-1})$$; nút Conway có $$\nabla=1$$ như vòng tròn; đột biến từ nút Kinoshita–Terasaka; nút sinh đôi $$K'$$ cùng 0-vết và $$s(K')=2$$. Câu đố: đa thức Alexander của nút hình số tám.

---

## 3. Vì sao các bất biến dùng trực tiếp liên tục thất bại

Hãy coi mỗi công cụ phát hiện tính slice như một dụng cụ có **điểm mù**. Nút Conway nằm đúng ở chỗ giao nhau của các điểm mù đó:

- Là đột biến của một nút slice ⇒ nhiều bất biến 3 chiều và bất biến concordance cho kết quả "trông như slice".  
- $$\Delta=1$$ ⇒ các vật cản đại số cổ điển đều triệt tiêu.  
- Slice tôpô ⇒ các phép thử thuần tôpô không thể cho câu trả lời phủ định.  
- Trên chính sơ đồ nút Conway, bất biến $$s$$ của Rasmussen và các bất biến họ hàng không được biết là cho giá trị đủ để loại trừ trực tiếp (và $$s$$ thường được giả thuyết là triệt tiêu trên những đột biến kiểu này).

Joshua Greene (trích trên Quanta) gọi đây là "nút mà ta không xử lý nổi", một phép thử cho mọi bất biến mới. Mạng nơ-ron của Mark Hughes từng đoán khả năng nút Conway slice là khoảng **50–50**. Đây là giai thoại về độ "cứng đầu" của bài toán, không phải định lý.

<div class="textbook-statement" markdown="1">
**Bài học nghiên cứu.** Khi một đối tượng nổi tiếng như được thiết kế để đánh lừa mọi thước đo chuẩn, hãy **đổi sang một đối tượng khác** vẫn giữ tính chất bốn chiều mà ta quan tâm.
</div>

---

## 4. 0-vết và bổ đề chuyển

### 4.1. Định nghĩa

**Vết với khung 0** (0-framed knot trace), gọi tắt là **0-vết**, của nút $$K$$ là đa tạp 4 chiều trơn

$$
X(K) \;=\; B^4 \;\cup\; \text{(2-handle framing 0 gắn dọc $$K$$)}.
$$

Trực giác: lấy quả cầu 4 chiều $$B^4$$, rồi dán thêm một "quai cầm" 4 chiều (một đĩa dày $$D^2 \times D^2$$) dọc theo chính nút $$K$$ nằm trên biên $$S^3$$ với độ xoắn (framing) bằng không. 0-vết **mã hóa nút $$K$$ thành một đối tượng 4 chiều rất mạnh** — giống như đúc khuôn thạch cao 4 chiều từ chiếc nút 3 chiều.

### 4.2. Bổ đề nhúng (kết quả quen thuộc trong ngành; kiểu Kirby–Melvin)

<div class="textbook-lemma" markdown="1">
**Bổ đề (dạng dùng cho thảo luận).**  
Nút $$K$$ slice trơn **khi và chỉ khi** $$X(K)$$ nhúng trơn được vào $$S^4$$.
</div>

*Ý của một chiều.* Nếu $$K$$ là biên của một đĩa trơn trong quả cầu 4 chiều, ta dán quả cầu còn lại với một lân cận của đĩa để dựng một bản sao nhúng của vết trong $$S^4$$. Chiều ngược lại lấy lại đĩa trơn từ phép nhúng vết, bằng cách "tháo" lõi của 2-handle sau khi bỏ điểm đỉnh nón (cần cẩn thận về mặt PL; trơn ở ngoài một điểm).

### 4.3. Cùng vết ⇒ cùng tính slice

<div class="textbook-theorem" markdown="1">
**Hệ quả.** Nếu $$X(K)\cong X(K')$$ như các đa tạp 4 chiều trơn (vi phôi với nhau) thì

$$
K \text{ smoothly slice} \quad\Longleftrightarrow\quad K' \text{ smoothly slice}.
$$
</div>

**Điểm tinh tế quan trọng (trong bài báo).** Nút $$K'$$ như vậy **không cần** *concordant* với $$K$$. Hai nút có cùng vết chỉ chung nhau **tính slice**, không nhất thiết chung lớp concordance. Nhưng thế là quá đủ để chứng minh một nút không slice.

---

## 5. Dựng nút "sinh đôi" $$K'$$ của Piccirillo

### 5.1. Chiến lược (tóm tắt)

> Bỏ sơ đồ nút Conway sang một bên. Dựng một nút $$K'$$ có cùng 0-vết với nó. Phát hiện $$K'$$ không slice bằng một bất biến hiện đại, mà bất biến này vốn bất lực khi áp dụng trực tiếp lên nút Conway.

### 5.2. Mẫu đối ngẫu được và số tháo nút bằng một

Dựng các nút khác nhau có vết vi phôi là một kỹ thuật cổ điển nhưng ít được dùng: **mẫu đối ngẫu được** (dualizable patterns; Akbulut; Lickorish; Gompf–Miyazaki; Piccirillo hệ thống hóa lại trong các công trình của cô về vết và shake genus). Một trường hợp đặc biệt thuận tiện: với nút có **số tháo nút bằng một** (tức chỉ cần đổi chiều trên–dưới tại đúng *một* điểm giao là nút lập tức bung thành vòng tròn tầm thường), có một công thức dựng tường minh bằng handle và link để sinh ra nút "sinh đôi cùng vết" $$K'$$.

Nút Conway may mắn có số tháo nút bằng đúng một. Piccirillo áp dụng cách dựng này (khéo léo đơn giản hóa phép tính handle để sơ đồ không quá cồng kềnh) và chỉ ra tường minh một nút sinh đôi $$K'$$ sao cho:

$$
X(C) \;\cong\; X(K').
$$

(Hình 2 và Hình 4–5 trong bài báo là các phép tính handle chi tiết; để thảo luận, chỉ cần nắm cơ chế tồn tại của nút sinh đôi $$K'$$.)

### 5.3. Nhận xét trước đó cùng Miller

Cùng với **Allison Miller**, Piccirillo đã chỉ ra rằng hai nút cùng vết **không nhất thiết** giống nhau đối với mọi bất biến slice. Điều đó cho hy vọng: có thể $$s$$ (hoặc các số hạng hiệu chỉnh trong lý thuyết Floer) "thấy" được $$K'$$, dù không loại trừ được trực tiếp $$C$$.

---

## 6. Loại trừ $$K'$$ bằng bất biến $$s$$ của Rasmussen

### 6.1. $$s$$ là gì (bản đồ khái niệm)

- **Đồng điều Khovanov** là một phạm trù hóa của đa thức Jones (Khovanov, 2000): thay vì chỉ gán một đa thức cho nút, ta gán cả một hệ không gian vector có bậc mà đặc trưng Euler trả lại đa thức Jones.  
- **Biến dạng Lee** của vi phân cho một dãy phổ đi từ đồng điều Khovanov đến **đồng điều Lee**.  
- Với mọi nút, đồng điều Lee trên $$\mathbb{Q}$$ có chiều bằng hai, tập trung ở bậc đồng điều $$0$$.  
- **Jacob Rasmussen** rút ra một số nguyên chẵn $$s(K)$$ từ bậc lượng tử của hai phần tử sinh còn sống sót đó.

<div class="textbook-theorem" markdown="1">
**Định lý (Rasmussen).** Nếu $$K$$ slice trơn thì $$s(K)=0$$.
</div>

(Tổng quát hơn, $$\vert s(K)\vert /2$$ cho cận dưới của giống slice trơn; ở đây ta chỉ cần nó phải bằng không khi nút slice.)

### 6.2. Tính toán cho nút sinh đôi

Piccirillo tính đồng điều Khovanov hữu tỷ của $$K'$$ (bằng chương trình FastKh của Bar-Natan, kiểu Knot Atlas), rồi dùng **song bậc của các vi phân trong dãy phổ** để chỉ ra phần tử sinh ở bậc $$(0,3)$$ còn sống sót. Kết luận:

$$
s(K') \;=\; 2 \;\neq\; 0.
$$

Vậy $$K'$$ **không** slice trơn. Theo hệ quả về cùng vết, nút Conway cũng không slice trơn.

**Nhận xét (trong bài báo).** Với *mọi* nút có cùng 0-vết với nút Conway, bất biến Heegaard Floer **$$\tau$$** chỉ có thể bằng không: $$\tau(K')=0$$. Vậy $$\tau$$ "mù" trên cả họ nút cùng vết này; **$$s$$ thì không**. Đó chính là lý do việc chuyển sang nút sinh đôi kết hợp đúng bất biến $$s$$ mang tính quyết định.

### 6.3. Khung chứng minh

1. **Bổ đề:** slice ⇔ 0-vết nhúng trơn được vào $$S^4$$.  
2. **Dựng:** mẫu đối ngẫu được / số tháo nút bằng 1 ⇒ nút sinh đôi $$K'$$ với $$X(C)\cong X(K')$$.  
3. **Tính:** đồng điều Khovanov + dãy phổ Lee ⇒ $$s(K')=2$$.  
4. **Rasmussen:** $$s\neq 0$$ ⇒ $$K'$$ không slice.  
5. **Chuyển:** nút Conway không slice.

```text
Conway C  ── cùng 0-trace ──►  K'
     │                           │
     │                      s(K') = 2 ≠ 0
     │                           │
     └──── không smoothly slice ◄┘
```

---

## 7. Câu chuyện con người và cách kể cho đúng

| Cách nói trên báo chí | Đọc cẩn thận |
|------------------|--------------|
| "Giải trong chưa đầy một tuần." | Đúng theo lời cô kể, nhưng đó là sau nhiều năm làm việc với *vết*; còn bài toán thì đã mở hàng chục năm. |
| "Cô nghĩ đó là bài tập về nhà." | Đó là tự đánh giá về mức độ "danh giá", không phải độ khó; Gordon là người chỉnh lại đánh giá đó. |
| "Chỉ làm vào buổi tối." | Làm trong thời gian hạn chế không có nghĩa là việc không quan trọng. |
| "Một bài báo làm nên sự nghiệp." | Một kết quả nổi bật, *cộng với* một chương trình nghiên cứu mạch lạc (vết, shake genus, concordance). |

**Chuyên gia thấy gì.** Ô trống cuối cùng trong bảng các nút ít điểm giao là một **phép thử chuẩn** cho các công cụ. Lấp ô đó bằng một phương pháp có thể dùng lại (nút sinh đôi cùng vết + lý thuyết đồng điều hiện đại) là lý do cộng đồng cho rằng bài này xứng đáng đăng trên *Annals*.

**Một tuần đó đo cái gì.** Khi chiến lược "dựng một nút sinh đôi dễ xử lý hơn" đã nằm sẵn trong tay từ nhiều năm nghiên cứu chuyên sâu, phần tính toán có thể xong nhanh. **Nghĩ ra chiến lược** mới là phần nghiên cứu.

---

## 8. Vì sao chiều bốn phá vỡ quy luật

### 8.1. Freedman và Donaldson (thập niên 1980)

- **Freedman:** đa tạp 4 chiều tôpô và các đĩa phẳng địa phương linh hoạt đến bất ngờ.  
- **Donaldson:** đa tạp 4 chiều trơn bị **lý thuyết gauge** ràng buộc chặt (instanton; sau này là Seiberg–Witten). Xem [hình học gauge]({{ site.baseurl }}/contents/vi/chapter06/06_19_Gauge_Geometry_YM/) và [Donaldson–SW]({{ site.baseurl }}/contents/vi/chapter06/06_23_Donaldson_Seiberg_Witten/).

Kết hợp lại, chúng tạo ra cả một ngành về những đối tượng tồn tại theo nghĩa tôpô nhưng không tồn tại theo nghĩa trơn, trong đó có các nút **slice tôpô nhưng không slice trơn**.

### 8.2. Cấu trúc trơn lạ trên $$\mathbb{R}^4$$

Với mọi số chiều $$n\neq 4$$, mọi đa tạp trơn đồng phôi với không gian Euclid $$\mathbb{R}^n$$ đều vi phôi với cấu trúc trơn chuẩn. Ở **chiều bốn**, có **vô hạn không đếm được** cấu trúc trơn đôi một không vi phôi trên đa tạp tôpô $$\mathbb{R}^4$$ (các **$$\mathbb{R}^4$$ lạ**: Freedman, Donaldson, Casson, Taubes, Gompf…).

Không phải 3, không phải 5, không phải 11: chỉ có **bốn** là ngoại lệ. Tính slice của nút thường được gọi là **công cụ dò ở chiều thấp nhất** cho thế giới cấu trúc lạ đó.

### 8.3. Công cụ của Piccirillo và của Donaldson

| Chương trình | Công cụ dò cấu trúc trơn 4 chiều |
|--------------|----------------|
| Donaldson / SW | Không gian moduli các liên thông / đơn cực trên đa tạp 4 chiều đóng |
| Piccirillo (nút Conway) | Vết của nút + bất biến $$s$$ của Khovanov–Rasmussen |

Cùng loại câu hỏi (nhúng trơn trong chiều 4), nhưng công cụ khác nhau. Tuyển tập xếp cả hai dưới chủ đề "chiều bốn đặc biệt".

---

## 9. Nói chính xác, tránh thổi phồng

| Khẳng định | Đánh giá | Chỉnh lại |
|------------|------|-----|
| "Mọi nút có không quá 12 điểm giao từng là bài toán mở." | Sai | Trong các trường hợp nhỏ đó, chỉ còn tính slice *trơn* của nút Conway. |
| "Nút này không slice theo bất kỳ nghĩa nào." | Thiếu | Nó **có** slice tôpô; nó **không** slice trơn. |
| "Cô phát minh lại tôpô 4 chiều trong một tuần." | Nói quá | Cô giải quyết một trường hợp còn sót nổi tiếng bằng một phép quy gọn sắc sảo, dùng các công cụ đã có. |
| "$$s$$ triệt tiêu trên mọi đột biến nên không thể chứng minh." | Nhầm lẫn | Áp dụng trực tiếp lên nút Conway thì $$s$$ vô dụng; trên **nút sinh đôi cùng vết**, $$s(K')=2$$ thì dùng được. |
| "Cùng vết ⇒ cùng nút." | Sai | Hai nút sinh đôi có thể khác nhau (thậm chí không concordant). |
| "Vì chiều 4 kỳ lạ nên mọi bài toán về nút đều vô vọng." | Sai | Hầu hết các nút nhỏ *đã* được phân loại; nút Conway khó, nhưng không có gì huyền bí. |

---

## 10. Liên hệ trong tuyển tập

| Bài | Liên hệ |
|--------------|-----|
| [Donaldson–SW]({{ site.baseurl }}/contents/vi/chapter06/06_23_Donaldson_Seiberg_Witten/) | Đa tạp 4 chiều trơn và tôpô; công cụ dò bằng lý thuyết gauge |
| [Uhlenbeck]({{ site.baseurl }}/contents/vi/chapter08/08_04_Uhlenbeck_Gauge/) | Kiểm soát giải tích không gian moduli (chủ đề họ hàng) |
| [Gauge như hình học]({{ site.baseurl }}/contents/vi/chapter06/06_19_Gauge_Geometry_YM/) | Liên thông sau Donaldson |
| [Bài thực hành chiều 4]({{ site.baseurl }}/contents/vi/chapter07/07_06_Explore_Fourth_Dimension/) | Tọa độ và cấu trúc trơn lạ |
| [Chiều cao]({{ site.baseurl }}/contents/vi/chapter04/04_08_Higher_Dimensions/) | Hình học nhiều chiều $$D$$ (chủ đề khác) |

---

## Tài liệu tham khảo

1. **Lisa Piccirillo**, “The Conway knot is not slice,” *Ann. of Math.* **191** (2) (2020), 581–591. DOI [10.4007/annals.2020.191.2.5](https://doi.org/10.4007/annals.2020.191.2.5). PDF [Annals](https://annals.math.princeton.edu/2020/191-2/p05).  
2. **arXiv:1808.02923** — cùng paper; HTML [ar5iv](https://ar5iv.labs.arxiv.org/html/1808.02923).  
3. **Erica Klarreich**, “Graduate Student Solves Decades-Old Conway Knot Problem,” *Quanta Magazine*, 19 May 2020 — câu chuyện; đối chiếu (1).  
4. **Jacob Rasmussen**, “Khovanov homology and the slice genus,” *Invent. Math.* **182** (2010) — bất biến $$s$$.  
5. **Allison N. Miller & Lisa Piccirillo**, “Knot traces and concordance,” *Journal of Topology* **11** (2018).  
6. **Lisa Piccirillo**, luận án / tài liệu “Knot traces and the slice genus” (UT Austin).  
7. Bảng sliceness Cha–Livingston (crossings nhỏ).  
8. Liên kết khóa ở §10.
