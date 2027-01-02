---
layout: post
title: "Studio khám phá: Lặp và ánh xạ Collatz"
chapter: '07'
order: 9
lang: vi
categories:
- chapter07
---
Hãy chọn một số nguyên dương bất kỳ. Nếu nó chẵn, hãy chia đôi; nếu nó lẻ, hãy nhân 3 rồi cộng 1. Lặp lại đúng hai dòng quy tắc học sinh tiểu học ấy mãi mãi. Thử với số $$6$$: $$6 \to 3 \to 10 \to 5 \to 16 \to 8 \to 4 \to 2 \to 1$$ — chỉ mất 8 bước là rơi gọn về $$1$$. Nhưng hãy thử với số $$27$$: thay vì giảm ngay, nó nhảy vọt như tàu lượn siêu tốc lên tới tận **9.232** và mất **111 bước** mới chịu đáp xuống $$1$$ Gần một thế kỷ qua, hàng loạt bộ óc lớn đã thử sức và Paul Erdős từng thốt lên: *"Toán học vẫn chưa sẵn sàng cho những bài toán kiểu này."*

Bài thực hành này khảo sát trực tiếp quỹ đạo Collatz bằng phép tính và đồ thị. Nhiệm vụ của bạn **không phải** là chứng minh giả thuyết Collatz. Thay vào đó, bạn sẽ bước vào xưởng thực nghiệm với một câu hỏi mở lớn: *Điều gì xảy ra khi ta lặp đi lặp lại một quy tắc tất định đơn giản?* Bạn sẽ **thiết kế thí nghiệm**, **viết nhật ký nghiên cứu có ngày tháng**, và **báo cáo trung thực** tất cả những gì mình khám phá được — kể cả những giả thuyết bị bác bỏ, những lần tràn số hay lỗi mã nguồn, và những ranh giới mà máy tính mạnh nhất cũng không thể vượt qua.

**Mạch bài học:** Kiến thức cần nhớ (hệ động lực rời rạc, xung đột cộng–nhân & xác suất logarit) → Quy tắc Collatz & thời gian dừng → Giải thích: tính tay độ trôi logarit $$\log(3/4)$$ và cây ngược Collatz → Kết quả Tao (2019) & kiểm tra GPU → Hồ sơ thí nghiệm, nhật ký & báo cáo.

**Bài liên quan.** [Collatz (Chương 1)]({{ site.baseurl }}/contents/vi/chapter01/01_07_Collatz_Conjecture/) · [Hỗn độn]({{ site.baseurl }}/contents/vi/chapter04/04_05_Chaos/) · [Giả thuyết Riemann]({{ site.baseurl }}/contents/vi/chapter01/01_02_Riemann_Hypothesis/) (kiểm tra bằng máy tính khác với chứng minh).

---

## 1. Kiến thức toán nền

### 1.1 Ánh xạ Collatz

Với số nguyên dương $$n$$:

$$
T(n)=
\begin{cases}
n/2 & \text{nếu }n\text{ chẵn},\\
3n+1 & \text{nếu }n\text{ lẻ}.
\end{cases}
$$

(Một số tài liệu gộp hai bước thành $$(3n+1)/2$$ khi $$n$$ lẻ. Hãy **chọn một quy ước** trong đề xuất và giữ nguyên, không trộn lẫn hai cách đếm bước.)

Lặp lại: $$n,T(n),T(T(n)),\ldots$$. **Giả thuyết Collatz** nói rằng với mọi $$n$$ dương, dãy này sẽ đến 1 (tức là rơi vào chu trình $$4\to 2\to 1\to 4\to\cdots$$).

![Quy tắc Collatz]({{ site.baseurl }}/img/chapter_img/collatz_tree.svg)

*Hình. Một bước của ánh xạ; giả thuyết nói về mọi quỹ đạo.*

### 1.2 Thời gian dừng

- **Thời gian dừng toàn phần** $$\sigma_\infty(n)$$: số lần áp dụng $$T$$ để đến 1. Ví dụ: với $$n=6$$, quỹ đạo là $$6 \to 3 \to 10 \to 5 \to 16 \to 8 \to 4 \to 2 \to 1$$ nên $$\sigma_\infty(6) = 8$$.  
- **Thời gian dừng** $$\sigma(n)$$: số bước để đến một giá trị **nhỏ hơn hẳn** $$n$$. Với $$n=6$$, chỉ sau 1 bước ta đã được $$3 < 6$$ nên $$\sigma(6) = 1$$; nhưng với $$n=7$$ ($$7 \to 22 \to 11 \to 34 \to 17 \to 52 \to 26 \to 13 \to 40 \to 20 \to 10 \to 5 < 7$$), ta có $$\sigma(7) = 11$$ và $$\sigma_\infty(7) = 16$$.  
- **Giá trị cực đại của quỹ đạo:** giá trị lớn nhất mà quỹ đạo đạt được trước khi về 1 (với $$n=7$$ là $$52$$; với $$n=27$$ vọt lên $$9232$$).

Hãy ghi rõ định nghĩa bạn dùng trong mã nguồn và trong nhật ký.

### 1.3 Vì sao bài toán khó

#### Giải thích: Tự tay tính độ trôi logarit $$\log(3/4)$$ và cấu trúc cây ngược

Tại sao hầu hết mọi quỹ đạo Collatz đều rơi về 1, nhưng con người vẫn chưa chứng minh được cho *mọi* $$n$$? Hãy tự kiểm tra hai phép tính ngắn sau:

**Ví dụ 1 — Tính kỳ vọng mức giảm sau mỗi chu kỳ lẻ → lẻ (Ánh xạ Syracuse):**
Xuất phát từ một số lẻ $$n$$ lớn, ta tính $$3n + 1$$ (chắc chắn chẵn) rồi chia cho $$2$$ liên tiếp $$k$$ lần cho đến khi gặp số lẻ tiếp theo $$n' = \frac{3n+1}{2^k} \approx \frac{3}{2^k} n$$.
Nếu mô hình hóa $$3n+1$$ như một số chẵn "ngẫu nhiên":
- Xác suất nó chỉ chia hết cho $$2^1$$ (không chia hết cho 4) là $$1/2$$;
- Xác suất nó chia hết cho đúng $$2^2 = 4$$ là $$1/4$$;
- Tổng quát, xác suất chia hết cho đúng $$2^k$$ là $$2^{-k}$$.

Hãy tính **kỳ vọng độ thay đổi logarit** $$\mathbb{E}[\log(n'/n)]$$ sau một bước lẻ → lẻ:
$$
\mathbb{E}\!\left[\log\frac{n'}{n}\right] \approx \sum_{k=1}^{\infty} \frac{1}{2^k} \log\!\left(\frac{3}{2^k}\right) = \log 3 \underbrace{\sum_{k=1}^{\infty} \frac{1}{2^k}}_{=\,1} \;-\; \log 2 \underbrace{\sum_{k=1}^{\infty} \frac{k}{2^k}}_{=\,2} = \log 3 - 2\log 2 = \log\!\left(\frac{3}{4}\right) \approx -0.2877 < 0!
$$
(Mẹo kiểm tra nhanh $$\sum_{k=1}^\infty k/2^k = 2$$: đặt $$S = \frac{1}{2} + \frac{2}{4} + \frac{3}{8} + \dots$$, thì $$2S - S = 1 + \frac{1}{2} + \frac{1}{4} + \dots = 2$$.)
Dấu **âm** ($$-0.2877$$) cho thấy theo trung bình hình học, mỗi chu kỳ lẻ → lẻ làm số $$n$$ thu nhỏ đi khoảng **$$3/4$$ lần**. Nhưng hãy nhớ đây chỉ là **lập luận gần đúng**: ta *giả sử* số dư theo lũy thừa của 2 là độc lập ở mỗi bước — điều chưa ai chứng minh được cho mọi quỹ đạo.

**Ví dụ 2 — Dựng bằng tay 6 tầng đầu của cây ngược Collatz:**
Đi ngược từ $$1$$: mọi số $$m$$ luôn có tiền ảnh $$2m$$; ngoài ra nếu $$m \equiv 4 \pmod 6$$ (tức $$m-1$$ chia hết cho 3 và kết quả là số lẻ) thì $$m$$ còn có tiền ảnh lẻ là $$(m-1)/3$$:
- Tầng 0: $$1$$
- Tầng 1: $$2$$
- Tầng 2: $$4$$ (chú ý $$4 \equiv 4 \pmod 6$$ nhưng cho tiền ảnh $$1$$ là chu trình cũ)
- Tầng 3: $$8$$
- Tầng 4: $$16$$ (vì $$16 \equiv 4 \pmod 6$$, **nhánh rẽ đầu tiên xuất hiện.**)
- Tầng 5: $$32$$ và $$(16-1)/3 = \mathbf{5}$$
- Tầng 6: từ $$32 \to 64$$; từ $$5 \to 10$$ (vì $$10 \equiv 4 \pmod 6$$ nên tầng 7 lại tách thêm $$3$$).

Giả thuyết Collatz tương đương với câu hỏi: *liệu cái cây ngược mọc từ gốc $$1$$ này có chứa trọn vẹn mọi số nguyên dương không?*

**Những điểm cần nắm khi viết hồ sơ (rút ra từ tư liệu video và nghiên cứu).**

- **$$\operatorname{Col}_{\min}(N)$$** là giá trị nhỏ nhất trên quỹ đạo xuất phát từ $$N$$. Giả thuyết Collatz đầy đủ nói rằng giá trị này $$=1$$ với mọi $$N$$ dương (**còn mở**).  
- **Tao (2019):** với hầu hết $$N$$ (theo mật độ logarit), $$\operatorname{Col}_{\min}(N)<f(N)$$ với mọi hàm $$f\to\infty$$. Đây là **định lý về "hầu hết" các số**, không phải lời giải giả thuyết Collatz. Nếu nhắc đến, hãy trích [arXiv:1909.03562](https://arxiv.org/abs/1909.03562).  
- **Ánh xạ Syracuse / ánh xạ tăng tốc** làm thay đổi cách đếm bước: trong đề xuất, hãy ghi rõ bạn dùng $$T$$ hay ánh xạ chỉ trên số lẻ.  
- Hằng số $$\log 3/\log 4\approx 0.7925$$ (kết quả của Korec) là phần đọc thêm tùy chọn.

### 1.4 Cây ngược

Mọi số $$m$$ đều có tiền ảnh $$2m$$; ngoài ra $$(m-1)/3$$ cũng có thể là tiền ảnh nếu $$m \equiv 4 \pmod 6$$ (để $$(m-1)/3$$ là số nguyên dương lẻ). Cây gồm các số chảy về 1 là một đối tượng thí nghiệm phong phú: có thể khảo sát số lượng nút ở mỗi độ sâu $$k$$, hay các quy luật theo đồng dư.

### 1.5 Các phép lặp khác ngoài Collatz

Ví dụ: ánh xạ logistic $$x\mapsto rx(1-x)$$; phương pháp Newton; phương pháp Babylon tính căn bậc hai… Nếu đổi đề, hãy **giữ nguyên cấu trúc hồ sơ**. Collatz được chọn làm đề mặc định vì dễ lập trình và thật sự còn là bài toán mở.

### 1.6 Kiểm tra bằng máy tính và chứng minh

Giả thuyết Collatz đã được kiểm tra cho mọi số đến một cận rất lớn (hãy trích nguồn tin cậy, vì cận này thay đổi theo thời gian, chẳng hạn vượt mốc $$2^{68} \approx 2.95 \times 10^{20}$$). Bài học giống với giả thuyết Riemann: việc kiểm tra rất nhiều không điểm nằm trên đường tới hạn làm ta tin hơn, nhưng không giải quyết được bài toán. **Không thể kiểm tra hết vô hạn trường hợp bằng một tìm kiếm hữu hạn.**

---

## 2. Cấu trúc hồ sơ thực hành

| Mốc | Tuần (theo lịch học) | Sản phẩm |
|-----|-----------------|----------|
| Đề xuất | W11 | Câu hỏi, định nghĩa, phương pháp, công cụ, tiêu chí (1–2 trang) |
| Nhật ký | W13 | Các mục có ngày tháng; thí nghiệm; các hướng bế tắc |
| Báo cáo cuối | W15 | Khoảng 6–10 trang: kết quả + giới hạn + câu hỏi tiếp theo |

**Về AI.** Được dùng AI hỗ trợ viết mã nếu khai báo rõ; nhưng **nhật ký thí nghiệm và phần diễn giải** phải do bạn tự viết.

---

## 3. Giả thuyết, chứng minh và thí nghiệm

| Nhãn | Ví dụ |
|------|-------|
| **Định lý** | Lũy thừa của 2 về 1 sau $$\log_2 n$$ lần chia đôi |
| **Giả thuyết** | Giả thuyết Collatz đầy đủ |
| **Kiểm tra bằng máy tính** | Đã kiểm tra mọi $$n\le N$$ (có trích dẫn) |
| **Quan sát** | "Thời gian dừng trung bình với $$n\le 10^4$$ là …" |
| **Lập luận gần đúng** | Mô hình nhân trung bình |

**Tiêu chí thành công (có thể điều chỉnh, nhưng phải cụ thể):**

1. Đề xuất được duyệt, với định nghĩa cố định trước khi viết mã lớn.  
2. Ít nhất 2 thí nghiệm ở mục 5 có hình hoặc bảng.  
3. Nhật ký có ít nhất 8 mục, trong đó ít nhất 2 lần thất bại.  
4. Báo cáo nói rõ điều gì **chưa** được chứng minh.  
5. Một giả thuyết bằng số được kết luận: đúng / sai / chưa kết luận được.  
6. Một đoạn về sự khác nhau giữa kiểm tra bằng máy tính và chứng minh, có trích dẫn cận đã kiểm tra.

Những việc không phải mục tiêu: "chứng minh Collatz", "tìm phản ví dụ nổi tiếng mà không có phương pháp".

---

## 4. Cách ghi nhật ký nghiên cứu

**Ngày · Mục đích · Việc đã làm · Kết quả · Nhãn · Diễn giải · Bước tiếp theo.**

Thất bại cũng được tính. Một lỗi lệch một đơn vị (off-by-one) là một sự kiện cần ghi lại, không sửa âm thầm. Ghi rõ ngôn ngữ lập trình, vấn đề tràn số (số nguyên lớn của Python hay kiểu số có độ dài cố định), và hạt giống ngẫu nhiên nếu có lấy mẫu.

---

## 5. Các thí nghiệm

Làm **ít nhất hai** trong các thí nghiệm A–G; nếu muốn đi sâu, hãy làm ba.

### Thí nghiệm A — Tính quỹ đạo bằng tay (20–40 phút)

Tính quỹ đạo của $$n=1,2,\ldots,20$$ bằng tay hoặc bằng một chương trình nhỏ. Ghi lại số bước để về 1.

**Giả thuyết đặt ra trước khi tính:** "Số lẻ luôn cần nhiều bước hơn số chẵn kề nó." Sau đó kiểm tra.

**Tiêu chí thành công:** bảng đầy đủ + kết luận về giả thuyết (đúng / sai / chưa kết luận được).

### Thí nghiệm B — Đồ thị thời gian dừng (45–120 phút)

Với $$n=1$$ đến $$N$$ (bắt đầu với $$N=200$$, sau đó $$10^4$$ hoặc $$10^5$$), vẽ thời gian dừng toàn phần theo $$n$$. Đánh dấu các giá trị kỷ lục.

![Phác stopping time]({{ site.baseurl }}/img/chapter_img/collatz_stopping_time.svg)

*Hình. Phác họa cho thấy thời gian dừng rất không đều. Hãy vẽ đồ thị thật và đưa vào nhật ký.*

**Tiêu chí thành công:** đồ thị + 5 giá trị $$n$$ có thời gian dừng kỷ lục trong phạm vi + chú thích phân biệt quan sát với "quy luật".

### Thí nghiệm C — Quy luật theo đồng dư (40–90 phút)

Chia các số theo $$n\bmod 8$$ hoặc $$n\bmod 16$$. So sánh thời gian dừng trung bình và giá trị cực đại trung bình giữa các lớp.

**Lưu ý:** tương quan không phải là quy luật; với môđun nhỏ rất dễ bị đánh lừa; kiểm tra quá nhiều môđun sẽ dẫn đến sai lệch do kiểm định bội (multiple testing).

**Tiêu chí thành công:** bảng trung bình theo số dư + một đoạn diễn giải thận trọng.

### Thí nghiệm D — Cây ngược (mở rộng, 60–120 phút)

Liệt kê mọi số về 1 sau đúng $$k$$ bước, với $$k\le K$$ (chọn $$K$$ vừa sức máy tính). Vẽ số lượng theo $$k$$. Những lớp đồng dư nào chiếm ưu thế ở các tầng đầu?

**Tiêu chí thành công:** mô tả thuật toán + bảng đếm + một điều bất ngờ.

### Thí nghiệm E — Tìm hiểu kết quả kiểm tra bằng máy tính (30–45 phút)

Tìm nguồn tin cậy cho biết giả thuyết Collatz đã được kiểm tra đến đâu. Trích dẫn nguồn. Viết ba câu về sự khác nhau giữa kiểm tra và chứng minh, liên hệ với bài giả thuyết Riemann.

**Tiêu chí thành công:** có trích dẫn + có suy nghĩ riêng (không chỉ dựa vào blog không rõ nguồn).

### Thí nghiệm F — Mô hình xác suất đơn giản (45–90 phút)

Xây dựng một mô hình xác suất thô: số lẻ được biến thành $$3n+1$$ rồi chia 2 cho đến khi lại lẻ; ước lượng kỳ vọng của độ thay đổi logarit sau mỗi chu kỳ. So sánh bậc độ lớn với giá trị trung bình thực nghiệm.

**Tiêu chí thành công:** dẫn xuất mô hình + so sánh với thực nghiệm + ghi rõ "đây không phải chứng minh".

### Thí nghiệm G — Một phép lặp khác (nếu đổi đề)

Ánh xạ logistic với $$r=4$$: vẽ biểu đồ tần suất các giá trị lặp; minh họa sự phụ thuộc nhạy vào điều kiện đầu. Hoặc phương pháp Newton cho $$z^2-1$$ trên số phức (các miền hút), chỉ khi giảng viên đồng ý. Dùng lại cấu trúc đề xuất / nhật ký / báo cáo.

**Tiêu chí thành công:** hồ sơ đạt chất lượng như với đề Collatz.

---

## 6. Mẫu đề xuất

1. **Câu hỏi.** Ví dụ: thời gian dừng tăng như thế nào khi $$n\le N$$? Lớp đồng dư nào có quỹ đạo dài hơn?  
2. **Định nghĩa.** $$T$$, thời gian dừng, ánh xạ Syracuse rút gọn (nếu dùng).  
3. **Phương pháp.** Ngôn ngữ lập trình, phạm vi, loại đồ thị, phần cứng.  
4. **Tiêu chí.** Không đặt mục tiêu "chứng minh Collatz"; ví dụ: vẽ đồ thị với $$N=10^5$$; đưa ra hai giả thuyết bằng số; bác bỏ một phỏng đoán ngây thơ.  
5. **Rủi ro.** Tràn số; lỗi lệch một đơn vị; sai lệch thống kê; "p-hacking" khi thử nhiều môđun; dùng mã do AI viết mà không hiểu.  
6. **Khai báo việc dùng AI.**

Nộp đề xuất trước khi viết mã lớn, để tránh việc nhìn đồ thị rồi mới đặt câu hỏi cho khớp.

---

## 7. Dàn ý báo cáo

1. Giới thiệu: phát biểu giả thuyết Collatz; nói rõ điều gì không được chứng minh.  
2. Định nghĩa và phương pháp.  
3. Các thí nghiệm: thiết kế, kết quả, hình vẽ.  
4. Các giả thuyết bằng số đúng hay sai theo *phép kiểm tra của bạn*.  
5. Giới hạn (phạm vi, sai lệch, lỗi).  
6. Liên hệ với các chủ đề khác của tuyển tập.  
7. Tài liệu tham khảo + khai báo việc dùng AI.

**Tiêu chí chấm chính:** câu hỏi rõ ràng, nhật ký chất lượng, tính toán nhỏ nhưng đúng, trung thực về giới hạn. Không ai chờ đợi một "định lý Collatz mới".

---

## 10. Danh sách kiểm tra theo tiêu chí chấm

| ☐ | Đề xuất + định nghĩa cố định + tiêu chí |
| ☐ | Ít nhất 2 thí nghiệm có hình/bảng |
| ☐ | Nhật ký ít nhất 8 mục, ít nhất 2 lần thất bại |
| ☐ | Phân biệt kiểm tra và chứng minh, có trích dẫn |
| ☐ | Báo cáo có gắn nhãn định lý / giả thuyết / quan sát |
| ☐ | Khai báo việc dùng AI |
| ☐ | Câu hỏi mở cho bước tiếp theo |

---

## 11. Tài liệu và liên kết

1. Lagarias overview: https://arxiv.org/abs/2111.02635 · PDF https://arxiv.org/pdf/2111.02635 · SFU http://www.cecm.sfu.ca/organics/papers/lagarias/  
2. Tao almost-all: https://arxiv.org/abs/1909.03562 · PDF https://arxiv.org/pdf/1909.03562 · blog https://terrytao.wordpress.com/2019/09/10/almost-all-collatz-orbits-attain-almost-bounded-values/  
3. Tao 2011: https://terrytao.wordpress.com/2011/08/25/the-collatz-conjecture-littlewood-offord-theory-and-powers-of-2-and-3/  
4. Video chính: https://www.youtube.com/watch?v=094y1Z2wpJg · https://www.youtube.com/watch?v=5mFpVDpKX70 · https://www.youtube.com/watch?v=t1I9uHF9X5Y · https://mathtube.org/lecture/video/notorious-collatz-conjecture · https://www.youtube.com/watch?v=X2p5eMWyaFs · https://terrytao.files.wordpress.com/2020/02/collatz.pdf · https://www.youtube.com/watch?v=k-dtx8s2ehM · https://www.youtube.com/watch?v=Lr6qc_9M0Ks  
5. Video phụ: https://www.youtube.com/watch?v=m4CjXk_b8zo · https://www.youtube.com/watch?v=LqKpkdRRLZw · https://www.youtube.com/watch?v=O2_h3z1YgEU · https://youtu.be/wH141HLD57o · https://www.youtube.com/watch?v=vT4VJyXWHlo · https://www.numberphile.com/videos/uncrackable-the-collatz-conjecture  
6. Web: https://en.wikipedia.org/wiki/Collatz_conjecture · https://www.quantamagazine.org/mathematician-proves-huge-result-on-dangerous-problem-20191211/ · https://chamberland.math.grinnell.edu/3x.html · https://dmi.unibas.ch/en/news/details/lecture-in-basel-terence-tao-and-the-notorious-collatz-conjecture/ · https://mathematics.stanford.edu/events/kiddie-colloquium/almost-almost-collatz · https://www.mathematics.pitt.edu/content/note-collatz-conjecture · http://www.math.grinnell.edu/~chamberl/papers/3x_survey_eng.pdf · https://web.williams.edu/Mathematics/sjmiller/public_html/372Fa15/addcomments/Lagarias_3x+1AndItsGeneralizations.pdf · https://www.rism.it/rism-channel/2021/riemann-prize-week/the-notorious-collatz-conjecture-terence-tao  
8. Các bài thực hành khác: dùng lại cấu trúc hồ sơ này.

---

## Bước tiếp theo

Bài thực hành này có thể làm như một dự án kéo dài vài tuần. Hãy giữ lại các đồ thị và tự đánh giá theo phương pháp, không phải theo kết quả gây ấn tượng. Nếu bạn thấy mình bị cuốn vào Collatz quá mức, hãy đặt điểm dừng rõ ràng và viết về giới hạn của tính toán như một **nội dung** của dự án, không coi đó là thất bại cá nhân.

## Video tham khảo

- **Xem trước:** [The Simplest Math Problem No One Can Solve - Collatz Conjecture](https://www.youtube.com/watch?v=094y1Z2wpJg) — Veritasium, tiếng Anh. Giới thiệu giả thuyết Collatz; nên xem trước khi đọc bài.
- [UNCRACKABLE? The Collatz Conjecture - Numberphile](https://www.youtube.com/watch?v=5mFpVDpKX70) — Numberphile, tiếng Anh. Nên xem sau khi đã nắm ý chính của bài.
- [The 3x+1 Problem: Status and Recent Work Part 1](https://www.youtube.com/watch?v=t1I9uHF9X5Y) — Experimental mathematics, tiếng Anh. Xem thêm sau hai video trên: tình hình nghiên cứu bài toán 3x+1.
