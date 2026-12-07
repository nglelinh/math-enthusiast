---
layout: post
title: "Yao: Minimax, Độ phức tạp Giao tiếp (Turing 2000)"
chapter: '09'
order: 8
owner: Nguyen Le Linh
lang: vi
categories:
- chapter09
---

Hãy thử tưởng tượng hai nhà khoa học dữ liệu ở hai châu lục khác nhau: Alice giữ một tệp tin khổng lồ gồm $$1$$ tỉ bit $$x$$, Bob giữ một tệp $$1$$ tỉ bit $$y$$. Họ chỉ muốn trả lời đúng một câu hỏi: *hai tệp của chúng ta có giống hệt nhau từng bit một hay không?* Nếu yêu cầu câu trả lời chắc chắn 100% không bao giờ sai, họ gần như buộc phải gửi toàn bộ $$1$$ tỉ bit qua đường truyền. Nhưng nếu cho phép tung vài đồng xu ngẫu nhiên và chấp nhận sai sót nhỏ hơn một phần tỉ, Alice chỉ cần gửi một mã băm ngắn vài chục bit là đủ!

Chính câu hỏi tưởng chừng giản dị đó đã khai sinh ra cả một đế chế nghiên cứu trong khoa học máy tính lý thuyết do **Andrew Chi-Chih Yao** đặt nền móng. Năm **2000**, ông nhận **Giải A.M. Turing** với lời trích dẫn:

> “in recognition of his fundamental contributions to the theory of computation, including the complexity-based theory of pseudorandom number generation, cryptography, and communication complexity.”  
> — [ACM Turing Award](https://amturing.acm.org/)

Bài này không liệt kê lý lịch sự nghiệp của Yao, mà dựng lên **ba ý tưởng lớn** đã trở thành công cụ mặc định của ngành: (1) **Nguyên lý Minimax của Yao** giúp chứng minh chặn dưới cho mọi thuật toán ngẫu nhiên bằng tư duy lý thuyết trò chơi; (2) **Độ phức tạp giao tiếp** coi *số bit trao đổi* là tài nguyên cốt lõi thay vì thời gian CPU; và (3) cây cầu **tính giả ngẫu nhiên & tính toán bảo mật đa bên**. Liên kết nền: [độ phức tạp]({{ site.baseurl }}/contents/vi/chapter06/06_07_Complexity_Theory/), [P vs NP]({{ site.baseurl }}/contents/vi/chapter01/01_03_P_vs_NP/), [Wigderson]({{ site.baseurl }}/contents/vi/chapter09/09_13_Wigderson_Complexity/).

---

## Mục tiêu học tập

Sau bài, bạn có thể phát biểu **nguyên lý Yao** (minimax) ở mức tóm tắt chính xác: cost tối ưu randomized worst-case bằng cost tối ưu deterministic trung bình theo phân phối khó nhất; định nghĩa **độ phức tạp giao tiếp** hai bên cho hàm $$f:\{0,1\}^n\times\{0,1\}^n\to\{0,1\}$$ và giải thích vì sao nó khác thời gian máy Turing; nêu một chặn dưới giao tiếp kinh điển (ví dụ equality hoặc set disjointness) và ý nghĩa “thông tin phải đi qua kênh”; mô tả vì sao mô hình giao tiếp nuôi streaming, data structure, circuit depth và multiparty; nối Yao với [ngẫu nhiên–derandomization]({{ site.baseurl }}/contents/vi/chapter09/09_13_Wigderson_Complexity/) mà không tuyên bố mọi thuật toán ngẫu nhiên đã bị “giải mã” deterministic.

**Kiến thức nền.** Xác suất cơ bản (kỳ vọng, phân phối); runtime poly vs mũ; ý minimax trong lý thuyết trò chơi (giá trị maximin/minimax). Biết [đồ thị]({{ site.baseurl }}/contents/vi/chapter03/03_06_Graph_Theory_Networks/) giúp ví dụ, không bắt buộc.

---

## Kiến thức cần nhớ: Độ phức tạp giao tiếp và Nguyên lý Minimax trong tính toán là gì, nghiên cứu những gì?

Khi chứng minh một bài toán *khó* trong mô hình máy Turing thông thường (như P vs NP), ta thường đâm đầu vào ngõ cụt vì thời gian CPU quá phức tạp để phân tích. **Lý thuyết độ phức tạp giao tiếp (Communication Complexity)** do Yao đề xuất năm 1979 mở ra một góc nhìn thông minh đến bất ngờ: **cho phép Alice và Bob có sức mạnh tính toán vô hạn, chỉ đếm đúng số bit họ phải gửi cho nhau!**

Tại sao mô hình tưởng chừng "phi thực tế" này lại cực kỳ quyền năng? Bởi vì chặn dưới về **lượng thông tin tối thiểu phải đi qua một lát cắt** dễ chứng minh hơn nhiều (dùng đại số tuyến tính như hạng ma trận, tổ hợp hình chữ nhật, hay lý thuyết thông tin), rồi sau đó **lan truyền** sang hàng loạt bài toán thực tế:
- **Thuật toán luồng dữ liệu (Streaming):** muốn biết bộ nhớ RAM tối thiểu cần dùng để đếm số phần tử phân biệt trong một luồng 10 tỉ bản ghi? Hãy cắt đôi luồng thành nửa đầu (Alice) và nửa sau (Bob) — toàn bộ trạng thái bộ nhớ RAM chuyển giao ở điểm cắt chính là tin nhắn Alice gửi cho Bob!
- **Thiết kế vi mạch và cấu trúc dữ liệu:** số dây dẫn nối giữa hai nửa con chip chính là kênh giao tiếp.
- **Nguyên lý Minimax của Yao:** Mượn thẳng định lý Minimax của John von Neumann trong lý thuyết trò chơi tổng bằng 0 (như trò Kéo–Búa–Bao), Yao biến cuộc chiến giữa *Người thiết kế thuật toán* và *Kẻ chọn dữ liệu đầu vào ác ý* thành một ván cờ toán học. Muốn chứng minh *mọi* thuật toán ngẫu nhiên đều chậm, bạn không cần phân tích từng thuật toán ngẫu nhiên một — bạn chỉ cần thiết kế **một phân phối dữ liệu đầu vào khó** rồi chứng minh mọi thuật toán *tất định* đều chậm trên phân phối đó!

---

## 1. Yao và không khí Turing 2000

Cuối thập niên 1970–80, complexity không chỉ hỏi “bài này thuộc P hay NP-đầy đủ?”. Người ta hỏi **tài nguyên tinh**: số bit ngẫu nhiên, số bit giao tiếp, độ sâu mạch, số truy vấn. Yao là một trong những người biến các câu hỏi đó thành **định lý và phương pháp**, không chỉ heuristic kỹ thuật.

Citation Turing 2000 nhấn ba cột: pseudorandomness dựa hardness, cryptography, communication complexity. Bài này tập trung **minimax + communication**, vì chúng là “toán thuần” rõ nhất cho khóa học Math Enthusiast: định lý cấu trúc, chặn dưới thông tin, và một chuyển đổi maxim–min đẹp như lý thuyết trò chơi. Phần PRG/crypto sẽ chạm nhẹ và trỏ sang [mật mã]({{ site.baseurl }}/contents/vi/chapter03/03_05_Number_Theory_Cryptography/) cùng bài Wigderson.

Hình ảnh hữu ích: nếu Knuth dạy ta *phân tích* thuật toán, Cook–Karp dạy ta *độ khó worst-case có điều kiện*, thì Yao dạy ta **tách mô hình tài nguyên** và **đổi thứ tự lượng tử hóa** (minimax) để chứng minh cái không thể.

---

## 2. Nguyên lý Yao: minimax cho thuật toán ngẫu nhiên

### Randomized worst-case vs distributional deterministic

Xét lớp thuật toán deterministic $$\mathcal{A}$$ cho bài toán, và lớp “tung xu” là phân phối trên $$\mathcal{A}$$ (mô hình Las Vegas/Monte Carlo tùy chuẩn lỗi). Với input $$x$$, cost $$C(A,x)$$ có thể là thời gian, số so sánh, số bit giao tiếp…

- **Chi phí randomized worst-case** của thuật toán ngẫu nhiên $$R$$ (phân phối trên $$A$$):  
  $$\displaystyle \max_x \mathbb{E}_{A\sim R}[C(A,x)].$$
- **Chi phí deterministic trung bình** trên phân phối input $$D$$:  
  $$\displaystyle \mathbb{E}_{x\sim D}[C(A,x)].$$

<div class="textbook-statement" markdown="1">
**Nguyên lý Yao** (dạng minimax cổ điển áp vào complexity): trong thiết lập zero-sum hữu hạn thích hợp,
</div>

$$
\min_R \max_x \mathbb{E}_{A\sim R} C(A,x)
\;=\;
\max_D \min_A \mathbb{E}_{x\sim D} C(A,x).
$$

Khẩu hiệu đúng: **chi phí tối ưu của thuật toán ngẫu nhiên trong worst-case bằng chi phí deterministic tốt nhất khi input được chọn từ phân phối khó nhất**. Hệ quả phương pháp cực mạnh: để chặn dưới randomized complexity, chỉ cần dựng **một** phân phối $$D$$ khó cho *mọi* thuật toán deterministic, rồi lấy min–average. Không cần “đuổi” mọi protocol ngẫu nhiên.

### Giải thích: Nguyên lý Minimax của Yao vận hành qua 4 bước nào?

1. **Chuyển bài toán chặn dưới thành trò chơi tổng bằng 0:** người thiết kế chọn một thuật toán $$A \in \mathcal{A}$$, đối thủ chọn một đầu vào $$x \in \mathcal{X}$$, tiền phạt là chi phí $$C(A, x)$$.
2. **Xem thuật toán ngẫu nhiên như một chiến lược hỗn hợp:** thay vì cố phân tích vô số cách gieo đồng xu nội bộ, ta coi một thuật toán ngẫu nhiên $$R$$ đơn giản là chọn ngẫu nhiên một thuật toán tất định $$A$$ theo phân phối $$R$$.
3. **Đảo thứ tự min–max nhờ định lý von Neumann:** chi phí tốt nhất của thuật toán ngẫu nhiên trước đầu vào ác nhất luôn lớn hơn hoặc bằng chi phí trung bình tốt nhất của thuật toán **tất định** trên *bất kỳ* phân phối đầu vào $$D$$ nào bạn tự thiết kế.
4. **Hạ gục bài toán bằng 1 phân phối duy nhất:** muốn chứng minh mọi thuật toán ngẫu nhiên đều tốn ít nhất $$L$$ bước, chỉ cần chọn khéo 1 phân phối đầu vào $$D$$ và chứng minh mọi thuật toán tất định đều tốn trung bình $$\ge L$$ trên $$D$$!

**Kiểm tra nhanh.** Nguyên lý Yao *không* nói "ngẫu nhiên là vô dụng" — ngược lại, với hàm Equality, ngẫu nhiên hạ số bit từ $$n$$ xuống $$O(\log n)$$; Yao là công cụ để **chứng minh giới hạn không thể vượt qua** của cả thuật toán ngẫu nhiên.

### Vì sao đây là toán, không chỉ mẹo chứng minh

Minimax của von Neumann (và dạng của Yao cho độ phức tạp) nói rằng trong trò chơi zero-sum, thứ tự “ai đi trước” có thể đổi khi cho phép mixed strategy. Yao biến **algorithm designer vs adversary** thành trò chơi đó. Adversary chọn input (hoặc phân phối); designer chọn thuật toán (hoặc phân phối trên thuật toán). Giá trị trò chơi là complexity. Đây là cầu giữa [lý thuyết trò chơi]({{ site.baseurl }}/contents/vi/chapter06/06_02_Mathematics_of_AI/) (minimax, cân bằng) và chặn dưới thuật toán.

---

## 3. Độ phức tạp giao tiếp: bit là tài nguyên

### Mô hình Yao

Hai bên **Alice** và **Bob** nhận lần lượt $$x,y\in\{0,1\}^n$$. Họ muốn tính $$f(x,y)$$ bằng cách gửi tin nhắn qua kênh; mỗi bên thấy input riêng, không thấy input kia. **Độ phức tạp giao tiếp** $$D(f)$$ (deterministic) là số bit tối thiểu trong protocol đúng mọi $$(x,y)$$. Phiên bản ngẫu nhiên $$R(f)$$ cho phép gieo đồng xu nội bộ và chấp nhận lỗi nhỏ. Multiparty, quantum, nondeterministic là biến thể.

Điểm khái niệm: đây **không** phải “mạng máy tính chậm”. Đây là **mô hình thông tin tối thiểu** cần để tính $$f$$ khi dữ liệu bị phân mảnh. Chặn dưới giao tiếp là định lý về *cấu trúc* $$f$$—thường qua ma trận truyền thông $$M_f[x,y]=f(x,y)$$, phân hoạch hình chữ nhật, rank, mutual information.

### Ví dụ làm từng bước: Ma trận truyền thông $$4\times 4$$ cho Equality và Set Disjointness ($$n = 2$$)

Xét các chuỗi $$n = 2$$ bit theo thứ tự `00, 01, 10, 11`. Lập ma trận truyền thông $$M_f[x, y] = f(x, y)$$ kích thước $$4 \times 4$$:

1. **Hàm Equality ($$\mathrm{EQ}(x,y)=1 \iff x=y$$):**
$$
M_{\mathrm{EQ}} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} = I_4 \implies \operatorname{rank}(M_{\mathrm{EQ}}) = 4.
$$
Mỗi giao thức tất định tốn $$c$$ bit chia ma trận thành tối đa $$2^c$$ hình chữ nhật đơn sắc (mỗi hình chữ nhật có hạng $$\le 1$$), nên $$2^c \ge \operatorname{rank}(M_{\mathrm{EQ}}) = 4 \implies c \ge \log_2 4 = 2$$ bit (tổng quát là $$n$$ bit)!
2. **Mẹo dấu vân tay ngẫu nhiên (Fingerprinting) cho Equality:** giả sử Alice giữ $$x = 100$$, Bob giữ $$y = 105$$ (hiệu $$\lvert x - y\rvert = 5$$). Alice chọn ngẫu nhiên một số nguyên tố $$p \in \{2, 3, 5, 7\}$$ rồi gửi $$(p, x \bmod p)$$ cho Bob:
   - Nếu $$p = 2$$: $$100\bmod 2 = 0 \neq 105\bmod 2 = 1$$ → phát hiện khác nhau!
   - Nếu $$p = 3$$: $$1 \neq 0$$ → phát hiện khác nhau!
   - Nếu $$p = 7$$: $$2 \neq 0$$ → phát hiện khác nhau!
   - Chỉ duy nhất $$p = 5$$ bị trùng ($$0 = 0$$). Khi tệp dài $$n$$ bit, chọn $$p$$ trong khoảng $$O(n^2)$$ chỉ tốn $$O(\log n)$$ bit gửi đi mà xác suất trùng nhỏ tùy ý!
3. **Hàm Set Disjointness ($$\mathrm{DISJ}(x,y)=1 \iff$$ không có vị trí nào cùng bằng 1):**
$$
M_{\mathrm{DISJ}} = \begin{pmatrix} 1 & 1 & 1 & 1 \\ 1 & 1 & 0 & 0 \\ 1 & 0 & 1 & 0 \\ 1 & 0 & 0 & 0 \end{pmatrix} \implies \det(M_{\mathrm{DISJ}}) = 1 \neq 0 \implies \operatorname{rank}(M_{\mathrm{DISJ}}) = 4.
$$
Đáng kinh ngạc là khác với Equality, ngay cả khi cho phép tung đồng xu ngẫu nhiên, độ phức tạp giao tiếp của $$\mathrm{DISJ}$$ vẫn bị khóa cứng ở $$\Theta(n)$$ bit — trở thành "hòn đá tảng" chứng minh chặn dưới bộ nhớ cho hầu hết thuật toán luồng dữ liệu!

### Equality và Set Disjointness: hai thái cực

- Với **Equality**: ngẫu nhiên đổi độ phức tạp giao tiếp từ $$\Theta(n)$$ xuống $$O(\log n)$$.
- Với **Set Disjointness**: ngay cả ngẫu nhiên cũng không thoát nổi $$\Theta(n)$$.
- **Log-rank conjecture** (còn mở ở dạng đầy đủ) hỏi xem $$D(f)$$ có luôn bị chặn bởi đa thức của $$\log \operatorname{rank}(M_f)$$ hay không — một bài toán đại số tuyến tính – tổ hợp thuần túy sinh ra từ khoa học máy tính!

### Video ngắn: Hai chuỗi có bằng nhau? Dấu vân tay modulo số nguyên tố

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0b1020;" src="{{ site.baseurl }}/public/videos/reels/equality-fingerprint-yao_vi.mp4"></video>
</div>

Video dài khoảng 3 phút 9 giây, bản đầu chưa có lời (thuyết minh tiếng Việt sẽ được thêm sau). Nội dung: giao thức tất định cho bài EQ cần $$n$$ bit vì ma trận EQ là ma trận đơn vị; ngẫu nhiên: gửi $$(p, x \bmod p)$$ với $$p<10^4$$ nguyên tố, chỉ 28 bit; sai chỉ khi $$p$$ chia hết $$x-y$$, xác suất $$\le 21/1229\approx 1{,}7\%$$; nguyên lý minimax của Yao. Câu đố: $$p<10^6$$.

---

## 4. Từ giao tiếp sang streaming, mạch, cấu trúc dữ liệu

### Streaming

Một pass trên stream độ dài $$m$$ với bộ nhớ $$s$$ bits có thể mô phỏng như giao tiếp giữa “quá khứ” và “tương lai” của stream. Chặn dưới communication ⇒ chặn dưới memory. Vì thế disjointness và index xuất hiện khắp lý thuyết streaming hiện đại (ước lượng $$F_k$$, heavy hitters có điều kiện hardness…).

### Data structures

Cell-probe và static data structure lower bounds thường **giảm** về multiparty communication hoặc pointer chasing. Câu hỏi “cấu trúc bao nhiêu bit, truy vấn bao nhiêu probe?” trở thành câu hỏi thông tin giữa người dựng và người hỏi.

### Circuit depth và parallel time

Karchmer–Wigderson và các công trình sau đó nối communication complexity với độ sâu mạch và branching program. Intuition: wire giữa hai nửa mạch “giao tiếp” giá trị trung gian. Chặn dưới giao tiếp đa bên nuôi chặn dưới song song.

### Multiparty number-on-forehead

Mỗi bên thấy mọi input *trừ* input trán mình—mô hình lạ nhưng mạnh cho chặn dưới mạch AC$$^0$$ và tách lớp. Yao không “sở hữu” mọi định lý sau này; ông **mở sân** để các định lý đó có ngôn ngữ chung.

---

## 5. Pseudorandomness và mật mã (cột citation còn lại)

Yao còn gắn với quan điểm **computational indistinguishability**: hai phân phối “giống nhau” nếu mọi test hiệu quả không phân biệt được với lợi thế không đáng kể. Từ đó: định nghĩa modern của bit generator an toàn, và cầu “hardness ⇒ pseudorandomness” mà chương trình derandomization (Impagliazzo, Wigderson, …) khai thác.

Khẩu hiệu khóa học: **hardness không chỉ là rào cản; hardness là nguyên liệu**. Hàm đủ khó có thể ép bit trông ngẫu nhiên với mọi observer poly-time. Xem [mật mã số học]({{ site.baseurl }}/contents/vi/chapter03/03_05_Number_Theory_Cryptography/) và [Wigderson]({{ site.baseurl }}/contents/vi/chapter09/09_13_Wigderson_Complexity/). Turing 2000 vinh danh đúng sự thống nhất đó—không chỉ một paper communication.

### Yao’s millionaires và secure computation (bối cảnh)

Giao thức “hai triệu phú” so sánh tài sản mà không lộ số—mầm của secure multiparty computation (MPC) và kỹ thuật mạch xáo trộn (*garbled circuits*). Ở đây complexity giao tiếp gặp mật mã: bao nhiêu bit, dưới giả thiết số học nào, leakage nào chấp nhận được. Bài học Math Enthusiast: cùng một người có thể vừa chứng minh *chặn dưới thông tin thuần*, vừa thiết kế *giao thức dương* dưới giả thiết crypto.

---

## 6. Minimax trong learning và online algorithms (cầu ngang)

Nguyên lý dạng Yao xuất hiện lại khi phân tích **online learning** và statistical decision: regret minimax, distributional hardness cho estimation. Không phải mọi minimax đều “định lý Yao 1977”, nhưng thói quen tư duy giống nhau: worst-case randomized = best response trên prior khó. [Lý thuyết ML]({{ site.baseurl }}/contents/vi/chapter06/06_10_ML_Theory/) dùng ngôn ngữ đó cho rates; bài này cho bạn gốc complexity.

---

## 7. Nhầm lẫn thường gặp

| Tuyên bố | Chỉnh |
|----------|--------|
| “Độ phức tạp giao tiếp = latency mạng.” | Mô hình tài nguyên *thông tin*; không phải kỹ thuật TCP. |
| “Nguyên lý Yao ⇒ randomness vô dụng.” | Nói về *giá trị tối ưu* worst-case vs distributional; EQ randomized vẫn rẻ hơn deterministic. |
| “Communication complexity chỉ cho lý thuyết thuần.” | Nuôi streaming, data structure, circuit, crypto protocols. |
| “Chặn dưới $$n$$ bit ⇒ bài NP-đầy đủ.” | Sai phạm trù; đây là mô hình khác P vs NP. |
| “Rank ma trận = thời gian CPU.” | Rank là invariant đại số; conjecture nối với $$D(f)$$, không phải runtime Turing. |
| “Yao chỉ communication.” | Citation còn PRG/crypto; communication là một trụ. |

**Không nên tuyên bố.** “Đã derandomize mọi thứ vì có minimax.” Minimax là công cụ *chứng minh và so sánh*, không phải thuật toán biến Monte Carlo thành deterministic zero-error miễn phí.

---

## 8. Đọc định lý chặn dưới giao tiếp như thế nào

Khi paper nói “$$R_{1/3}(\mathrm{DISJ})=\Omega(n)$$”, checklist:

1. **Mô hình:** private vs public coins? error một phía hay hai phía?  
2. **Hàm promise:** full disjointness hay gap version?  
3. **Loại chặn:** information complexity, corruption bound, discrepancy?  
4. **Giảm bài:** streaming/data structure reduce *về* DISJ thế nào (ai là Alice/Bob)?  
5. **Hằng số và asymptotically:** $$\Omega(n)$$ hay $$\Omega(n/\log n)$$?  

Đọc đúng giới hạn của một kết quả về độ phức tạp giao tiếp chính là làm theo danh sách trên, cùng với sự dè dặt về các hằng số cụ thể.

---

## Video và tài liệu

Các video gợi ý nằm ở phần *Video tham khảo* cuối bài. Hãy dùng video để làm quen với bối cảnh, không dùng thay cho chứng minh.

## Tài liệu tham khảo trực tuyến

1. Trang giải Turing của Yao — https://amturing.acm.org/award_winners/yao_1611524.cfm  
2. Wikipedia — Andrew Yao — https://en.wikipedia.org/wiki/Andrew_Yao  
3. Wikipedia — Communication complexity — https://en.wikipedia.org/wiki/Communication_complexity  
4. Wikipedia — Yao's principle — https://en.wikipedia.org/wiki/Yao%27s_principle  
5. Wikipedia — Pseudorandom generator — https://en.wikipedia.org/wiki/Pseudorandom_generator  
6. Viện IIIS, Thanh Hoa — https://iiis.tsinghua.edu.cn/en/  
7. Trang giải Turing của Wigderson (tính ngẫu nhiên) — https://amturing.acm.org/award_winners/wigderson_3844537.cfm  
8. Mục từ tổng quan (liên quan sách của Kushilevitz–Nisan) — https://en.wikipedia.org/wiki/Communication_complexity  

1. ACM A.M. Turing Award — Andrew C. Yao (2000), citation và lecture.  
2. Kushilevitz & Nisan — *Communication Complexity* (sách nền).  
3. Rao & Yehudayoff — *Communication Complexity* (Cambridge; hiện đại, information).  
4. Yao — papers nền về minimax principle và communication protocols (thập niên 1970–80).  
5. Khóa: [độ phức tạp]({{ site.baseurl }}/contents/vi/chapter06/06_07_Complexity_Theory/); [P vs NP]({{ site.baseurl }}/contents/vi/chapter01/01_03_P_vs_NP/); [Wigderson]({{ site.baseurl }}/contents/vi/chapter09/09_13_Wigderson_Complexity/); [mật mã]({{ site.baseurl }}/contents/vi/chapter03/03_05_Number_Theory_Cryptography/).

---

## Hướng đi tiếp

- Ngẫu nhiên như tài nguyên toàn cục: [Wigderson]({{ site.baseurl }}/contents/vi/chapter09/09_13_Wigderson_Complexity/).  
- Hardness nuôi crypto: [mật mã số học]({{ site.baseurl }}/contents/vi/chapter03/03_05_Number_Theory_Cryptography/) và [mật mã biên giới]({{ site.baseurl }}/contents/vi/chapter06/06_06_Future_Cryptography/).  
- Learning rates minimax: [lý thuyết ML]({{ site.baseurl }}/contents/vi/chapter06/06_10_ML_Theory/).  
- Thực hành: cài fingerprinting EQ; đo số bit vs xác suất lỗi trên $$n$$ tăng.  
- Đọc: một chapter Kushilevitz–Nisan về rectangle → một survey information complexity → một paper streaming lower bound.  
- Tiếp chương: [Valiant và học tính toán]({{ site.baseurl }}/contents/vi/chapter09/09_09_Valiant_Learning/).

## Video tham khảo

- **Xem trước** — [Andrew C. Yao - Some Perspectives on Computational and Communication Complexity](https://www.youtube.com/watch?v=g7KzDojwAuM) — IEEE Information Theory Society, tiếng Anh. Xem trước để làm quen với chủ đề.
- [【Kyoto Prize Commemorative Lecture】Andrew Chi-Chih Yao “A Journey Through Computer Science”](https://www.youtube.com/watch?v=9BPksehCgOU) — Kyoto Prize, tiếng Anh. Xem sau khi đã nắm ý chính.
- [Andrew Chi Chih Yao: Building Up Computer Science by Asking Good Questions #ICBS2024](https://www.youtube.com/watch?v=lRwCImYTLkE) — BIMSA, tiếng Anh. Góc nhìn bổ sung.
