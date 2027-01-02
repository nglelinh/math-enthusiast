---
layout: post
title: "Goldwasser, Micali và Nền tảng Mật mã Hiện đại (Turing 2012)"
chapter: '09'
order: 7
lang: vi
categories:
- chapter09
---
Đầu thập niên 1980, mật mã khóa công khai (như RSA) vừa ra đời đã tạo nên cơn sốt, nhưng giới nghiên cứu sớm nhận ra một lỗ hổng đáng lo ngại trong cách tư duy cũ. Giả sử ta gửi đi một thông điệp mật chỉ có hai khả năng: `"MUA"` hoặc `"BÁN"`, và ta dùng RSA nguyên bản (tất định) để mã hóa. Kẻ nghe lén chẳng cần phân tích thừa số số $$n$$ khổng lồ làm gì cả: hắn chỉ việc lấy khóa công khai, tự mã thử chữ `"MUA"` rồi so sánh với bản mã ta vừa gửi đi, khớp là biết ngay.

Trong hai bài báo làm rung chuyển khoa học máy tính (1982–1985), hai nghiên cứu sinh trẻ lúc bấy giờ là **Shafi Goldwasser** và **Silvio Micali** (Giải Turing **2012**) đã biến mật mã học từ một nghệ thuật "vá lỗ hổng theo cảm tính" thành một **ngành khoa học có định nghĩa chặt chẽ và chứng minh toán học**. Họ chứng minh rằng mã hóa an toàn *bắt buộc phải dùng tính ngẫu nhiên* (mã hóa xác suất), định nghĩa chuẩn mực **an ninh ngữ nghĩa**, và cùng Charles Rackoff khai sinh ra một trong những ý tưởng đáng chú ý nhất của toán học hiện đại: **chứng minh không tiết lộ tri thức (zero-knowledge proof)**, thuyết phục ai đó rằng ta biết một bí mật mà không hề làm rò rỉ dù chỉ một bit về bí mật đó. Liên kết: [Khóa công khai]({{ site.baseurl }}/contents/vi/chapter09/09_06_Public_Key_Crypto/), [mật mã ch.03]({{ site.baseurl }}/contents/vi/chapter03/03_05_Number_Theory_Cryptography/), [độ phức tạp]({{ site.baseurl }}/contents/vi/chapter06/06_07_Complexity_Theory/), [Wigderson]({{ site.baseurl }}/contents/vi/chapter08/08_06_Lovasz_Wigderson/).

---

## 1. Từ “trông khó” tới định nghĩa trò chơi

Mật mã tiền hiện đại thường lập luận: “muốn phá phải factoring, mà factoring khó.” Lỗ hổng logic: kẻ tấn công có thể khôi phục **một bit** bản rõ, hoặc phân biệt hai thông điệp, mà không factoring hoàn toàn. Cần định nghĩa **mục tiêu an ninh** và **mô hình tấn công**.

Trường phái Goldwasser–Micali–Rackoff và cộng đồng 1980s đưa mật mã vào khung:

- **Kẻ tấn công (adversary)** là thuật toán (thường là xác suất, thời gian đa thức).  
- **Experiment/game**: người thách thức sinh khóa, kẻ tấn công chọn thách thức, nhận bản mã, cố thắng (đoán bit, khôi phục thông điệp, …).  
- **Lợi thế (advantage)** phải **negligible** theo tham số an ninh $$\lambda$$ nếu lược đồ an toàn.

**Semantic security** (ý): mọi thông tin về bản rõ mà kẻ tấn công tính được từ bản mã, nó cũng tính được *không* cần bản mã, tức bản mã “vô dụng” về mặt tính toán. Tương đương thực dụng với **IND-CPA**: kẻ tấn công chọn hai bản rõ $$m_0,m_1$$; nhận mã của $$m_b$$ ngẫu nhiên; không đoán $$b$$ tốt hơn $$1/2 + \mathrm{negl}$$.

Hệ quả quan trọng: lược đồ **tất định** (cùng $$m$$ luôn ra cùng $$c$$) không thể IND-CPA nếu kẻ tấn công được mã hóa thử, vì nó tự mã $$m_0,m_1$$ và so khớp. Do đó **mã hóa xác suất** là bắt buộc cho an ninh hiện đại: cùng bản rõ, nhiều bản mã.

---

## 2. Quadratic residuosity và lược đồ Goldwasser–Micali

Số $$a$$ là **quadratic residue** modulo $$n$$ nếu $$\gcd(a,n)=1$$ và tồn tại $$x$$ với $$x^2\equiv a\pmod n$$. Với $$n=pq$$, bài toán **quadratic residuosity (QRP)**, phân biệt residue và non-residue khi ký hiệu Jacobi bằng $$+1$$, được tin là khó. Đây là giả định mạnh hơn giả định factoring khó: nếu phân tích được $$n$$ thì giải được QRP, còn chiều ngược lại chưa biết.

**Scheme GM (ý tưởng):**

- Khóa công khai gồm $$n=pq$$ và một non-residue $$z$$ với Jacobi symbol $$(z/n)=1$$.  
- Để mã **một bit** $$b\in\{0,1\}$$: chọn ngẫu nhiên $$r$$, gửi  
  $$
  c \equiv r^2 \cdot z^b \pmod n.
  $$  
  Nếu $$b=0$$, $$c$$ là residue; nếu $$b=1$$, $$c$$ là non-residue (loại Jacobi $$+1$$). Nhờ có số ngẫu nhiên $$r$$ mới ở mỗi lần mã hóa, cùng một bit `0` sẽ sinh ra hàng loạt bản mã $$c$$ hoàn toàn khác nhau.
- Giải bằng cửa sập $$p,q$$: kiểm tra residuality modulo $$p$$ và $$q$$ (hoặc tương đương).

### Ví dụ làm từng bước: Mã hóa xác suất và nhân đồng cấu XOR trên hệ mật Goldwasser–Micali ($$N = 15$$)

Chọn $$p = 3,\ q = 5 \implies N = 15$$. Các số bình phương (thặng dư bậc hai) modulo $$3$$ chỉ có $$\{1\}$$; modulo $$5$$ chỉ có $$\{1, 4\}$$.
1. **Chọn khóa công khai $$z = 2$$:** vì $$2 \not\equiv 1 \pmod 3$$ và $$2 \notin \{1,4\} \pmod 5$$, ta có ký hiệu Legendre $$(2/3)=-1,\ (2/5)=-1 \implies$$ ký hiệu Jacobi $$(2/15)=(-1)(-1)=+1$$. Vậy $$z=2$$ là phi thặng dư "ngụy trang" hoàn hảo.
2. **Mã hóa hai bit $$b_1 = 0$$ và $$b_2 = 1$$:**
   - Chọn ngẫu nhiên $$r_1 = 2$$ cho $$b_1 = 0$$: $$c_1 = 2^2 \cdot 2^0 \bmod 15 = 4$$. (Chủ nhân kiểm tra: $$4\equiv 1\pmod 3$$ và $$4\equiv 4\pmod 5$$ → đều là bình phương → giải ra `0`).
   - Chọn ngẫu nhiên $$r_2 = 4$$ cho $$b_2 = 1$$: $$c_2 = 4^2 \cdot 2^1 \bmod 15 = 32 \bmod 15 = 2$$. (Chủ nhân kiểm tra: $$2$$ không là bình phương mod 3 → giải ra `1`).
3. **Tính đồng cấu XOR không cần giải mã:** nhân hai bản mã trực tiếp modulo 15:
   - $$c_1 \cdot c_2 \bmod 15 = 4 \times 2 = 8$$. Vì $$8 \equiv 2 \pmod 3$$ (không là bình phương), bản mã `8` giải ra bit **`1`**, đúng bằng $$0 \oplus 1$$
   - $$c_2 \cdot c_2 \bmod 15 = 2 \times 2 = 4$$. Bản mã `4` là bình phương, giải ra bit **`0`**, đúng bằng $$1 \oplus 1$$

**An ninh:** dưới giả định QRP, bản mã không tiết lộ $$b$$ cho kẻ tấn công chạy trong thời gian đa thức, đúng tinh thần semantic security cho bit. **Chi phí:** mỗi bit bản rõ phình thành một phần tử modulo $$n$$, không thực dụng về thông lượng, nhưng là **mẫu chuẩn**: định nghĩa + giả định số học + chứng minh bằng quy dẫn.

---

## 3. Zero-knowledge: chứng minh mà không tiết lộ

**Bài toán trực giác.** Peggy (người chứng minh) muốn thuyết phục Victor (người kiểm tra) rằng bà biết một bí mật, ví dụ “đồ thị này 3-tô màu được” hoặc “tôi biết căn bậc hai” hoặc “bản mã mã bit 0”, **mà không** tiết lộ lời chứng.

**Zero-knowledge proof (ZKP)** tương tác (phiên bản cổ điển) thỏa:

1. **Completeness:** nếu phát biểu đúng và người chứng minh trung thực, người kiểm tra chấp nhận với xác suất cao.  
2. **Soundness:** nếu phát biểu sai, mọi người chứng minh gian (dù mạnh) bị từ chối với xác suất cao (hoặc knowledge soundness: có thể trích lời chứng).  
3. **Zero-knowledge:** người kiểm tra không học gì *ngoài* tính đúng của phát biểu—formal qua **simulator**: mọi thứ người kiểm tra thấy có thể mô phỏng mà không cần lời chứng.

### Giải thích: Ba phần chính biến "chứng minh" thành giao thức Zero-Knowledge

1. **Cam kết trước khi bị hỏi (Commitment):** ở mỗi vòng, người chứng minh (Peggy) xáo trộn ngẫu nhiên 3 màu bí mật của đồ thị rồi khóa màu từng đỉnh vào các hộp kín gửi cho Victor, nhờ vậy Peggy không thể đổi màu sau khi biết Victor hỏi cạnh nào.
2. **Thách thức ngẫu nhiên để bẫy kẻ gian (Soundness):** Victor chọn ngẫu nhiên 1 cạnh $$(u,v)$$ trong $$\lvert E\rvert$$ cạnh và yêu cầu mở 2 hộp đầu mút. Nếu Peggy gian dối (đồ thị không tô được 3 màu), phải có ít nhất 1 cạnh cùng màu nên xác suất bị bắt mỗi vòng ít nhất $$1/\lvert E\rvert$$; lặp $$20\lvert E\rvert$$ vòng khiến xác suất lọt lưới giảm xuống $$e^{-20} < 10^{-8}$$
3. **Bản ghi hội thoại không rò rỉ thông tin (Simulator):** trong mỗi vòng, thứ duy nhất Victor thấy là *hai màu ngẫu nhiên khác nhau* (ví dụ Đỏ–Xanh), một dữ liệu mà bản thân Victor có thể tự tung xu sinh ra ở nhà mà không cần Peggy tồn tại.
4. **Từ tương tác sang chứng minh ngắn gọn (zk-SNARK / STARK):** thay người hỏi ngẫu nhiên bằng hàm băm (biến đổi Fiat–Shamir), giao thức nhiều vòng trở thành một bằng chứng tĩnh nhỏ gọn gửi lên blockchain hay hệ thống định danh số.

**Kiểm tra nhanh.** Zero-knowledge **không** giấu việc mệnh đề là đúng (Victor học được rằng "đồ thị tô được 3 màu"); thứ nó giấu tuyệt đối là **lời chứng (witness)**, bảng màu cụ thể.

### Ví dụ: 3-tô màu (Goldreich–Micali–Wigderson)

Người chứng minh biết tô màu $$\chi$$. Mỗi vòng: hoán vị ngẫu nhiên các màu, cam kết (commitment) màu đỉnh; người kiểm tra chọn một cạnh; người chứng minh mở màu hai đầu cạnh; người kiểm tra xem hai màu có khác nhau không. Lặp nhiều vòng. Gian dối trên cạnh xấu bị bắt với xác suất dương (ít nhất $$1/\lvert E\rvert$$) mỗi vòng; người kiểm tra trung thực gần như không học tô màu toàn cục nhờ hoán vị + commitment (hai đầu cạnh mở ra luôn chỉ là một cặp màu ngẫu nhiên khác nhau, ví dụ Đỏ–Xanh). Chi tiết commitment và mô hình cần sách chuyên khảo; ở đây ta chỉ cần nắm **hình dạng chung**: thách thức ngẫu nhiên + mở cục bộ + lặp để khuếch đại soundness.

### Ví dụ số học: residuality / square root

Người chứng minh chứng minh biết căn bậc hai hoặc chứng minh bản mã GM mã bit nào đó, các giao thức sigma cổ điển. Thách thức ngẫu nhiên từ người kiểm tra buộc người chứng minh “cam kết trước,” không thích nghi để gian lận.

---

### Video ngắn: Chứng minh không tiết lộ (Zero-Knowledge) qua bài toán 3-tô màu

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/zkp-3color_vi.mp4"></video>
</div>

Video dài khoảng 1 phút 39 giây (có thuyết minh tiếng Việt): nghịch lý chứng minh không tiết lộ, đồ thị bí mật 5 đỉnh 7 cạnh, hai vòng cam kết–thách thức–mở khóa độc lập, bẫy kẻ gian và khuếch đại độ tin cậy (>95% sau 20 vòng), cùng ý tưởng Simulator.

<div class="interactive-demo" markdown="1">
<div data-demo="zkp-explainer" data-preset="honest" data-lang="vi"></div>
</div>
<script src="{{ '/public/js/explainers/zkp-explainer.js' | relative_url }}"></script>

## 4. Interactive proof, IP, và bạn hàng độ phức tạp

Zero-knowledge sống trong hệ sinh thái **interactive proof**: người chứng minh mạnh (đôi khi không giới hạn) và bộ kiểm tra chạy trong thời gian đa thức trao đổi tin nhắn. Định lý nổi tiếng $$\mathbf{IP}=\mathbf{PSPACE}$$ (Shamir et al.) cho thấy tương tác + tính ngẫu nhiên tăng sức mạnh kiểm chứng vượt NP. ZK gắn thêm ràng buộc “không rò rỉ.”

Cầu sang [Wigderson]({{ site.baseurl }}/contents/vi/chapter08/08_06_Lovasz_Wigderson/): tính ngẫu nhiên là tài nguyên; commitment và PRG dựa trên hardness; expander và derandomization chạm cùng văn hóa pseudorandomness. Goldwasser–Micali đặt **mật mã** vào đúng thành phố độ phức tạp, không phải ngoại ô ad hoc.

**NIZK, zk-SNARK, blockchain.** Sau này: non-interactive ZK (Fiat–Shamir), SNARK/STARK với proof ngắn và verify nhanh, ứng dụng blockchain, private rollup, authentication. Di sản 2012 là **định nghĩa và khả năng tồn tại**; engineering 2020s là nén và concrete cost.

---

## 5. Reduction an ninh: nghề chứng minh

Một lemma kiểu GM: nếu kẻ tấn công phá IND-CPA của lược đồ X với advantage không negligible, thì tồn tại thuật toán dùng kẻ tấn công đó để phá giả định Y (QRP, DDH, RSA, LWE, …) với advantage liên quan. Chứng minh an ninh là **reduction**, anh em tinh thần Karp, khác mục tiêu: không chứng minh NP-đầy đủ, mà chứng minh “phá crypto ⇒ phá mỏ số học.”

**Giới hạn.** Quy dẫn tiệm cận không tự động là concrete security tốt. Constant lớn, mô hình idealized (ROM), và gap giữa proof và implementation (side channel, bug) vẫn tồn tại. “Provable security” là tầng toán; sản phẩm cần thêm engineering và audit.

---

## 6. Xây dựng một lĩnh vực

Lời trích dẫn giải Turing 2012 vinh danh **nền tảng**. Goldwasser và Micali (cùng học trò và cộng sự) đã định hình chương trình học mật mã lý thuyết trên toàn thế giới: định nghĩa an ninh theo trò chơi, zero-knowledge, giả ngẫu nhiên, mã hóa an toàn. Đây là kiểu đóng góp làm thay đổi cả một lĩnh vực, chứ không chỉ một công cụ đơn lẻ.

Đây cũng là dịp nhắc rằng toán–tin hiện đại là công sức của cả một cộng đồng, không chỉ của vài cái tên quen thuộc từ 1936 đến 1978. Hãy đọc lời trích dẫn và bài báo gốc để thấy rõ điều đó.

---

## 7. Nhầm lẫn thường gặp

| Khẳng định | Chỉnh |
|------------|-------|
| “Zero-knowledge giấu mọi thứ kể cả phát biểu.” | Người kiểm tra học rằng phát biểu **đúng**; không học lời chứng. |
| “Có zero-knowledge nghĩa là P = NP.” | Không. Zero-knowledge là một tính chất của giao thức tương tác; nó không làm hai lớp P và NP trùng nhau. |
| “GM lược đồ thay AES trong TLS.” | GM là mẫu lý thuyết bit-wise; thực tế dùng AEAD đối xứng + KEM/signature hiện đại. |
| “Semantic security = information-theoretic secrecy.” | Semantic security là **tính toán** (kẻ tấn công chạy trong thời gian đa thức); one-time pad là thông tin lý thuyết. |
| “Provable security ⇒ không bị hack.” | Proof trong mô hình; bug, side channel, phishing nằm ngoài game. |
| “Mã hóa tất định đủ nếu modulus lớn.” | Tất định xung đột IND-CPA khi kẻ tấn công mã hóa thử được. |

---

## Video và tài liệu

Các video gợi ý nằm ở phần *Video tham khảo* cuối bài. Hãy dùng video để làm quen với bối cảnh, không dùng thay cho chứng minh.

## Tài liệu tham khảo trực tuyến

1. Trang giải Turing của Goldwasser — https://amturing.acm.org/award_winners/goldwasser_8627889.cfm  
2. Trang giải Turing của Micali — https://amturing.acm.org/award_winners/micali_9954407.cfm  
3. Wikipedia — Shafi Goldwasser — https://en.wikipedia.org/wiki/Shafi_Goldwasser  
4. Wikipedia — Silvio Micali — https://en.wikipedia.org/wiki/Silvio_Micali  
5. Wikipedia — Zero-knowledge proof — https://en.wikipedia.org/wiki/Zero-knowledge_proof  
6. Wikipedia — Semantic security — https://en.wikipedia.org/wiki/Semantic_security  
7. Wikipedia — Hệ mật Goldwasser–Micali — https://en.wikipedia.org/wiki/Goldwasser%E2%80%93Micali_cryptosystem  
8. Trang giải Turing 2023 của Wigderson (hệ chứng minh) — https://amturing.acm.org/award_winners/wigderson_3844537.cfm  
9. Thông báo của ACM năm 2012 — https://awards.acm.org/about/2012-turing  

1. Goldwasser, S., & Micali, S. (1984). Probabilistic encryption. *J. Comput. Syst. Sci.*  
2. Goldwasser, S., Micali, S., & Rackoff, C. (1989). The knowledge complexity of interactive proof systems. *SIAM J. Comput.*  
3. ACM Turing Award 2012 citation: Goldwasser & Micali.  
4. Goldreich, O. *Foundations of Cryptography* — chuẩn mực định nghĩa.  
5. [Khóa công khai]({{ site.baseurl }}/contents/vi/chapter09/09_06_Public_Key_Crypto/); [Độ phức tạp]({{ site.baseurl }}/contents/vi/chapter06/06_07_Complexity_Theory/); [Wigderson]({{ site.baseurl }}/contents/vi/chapter08/08_06_Lovasz_Wigderson/).

---

## Chứng minh như sản phẩm mật mã

Di sản sâu nhất có lẽ không phải một modulus hay một protocol cụ thể, mà là **chuẩn nghề**: đề xuất lược đồ kèm định nghĩa an ninh, mô hình kẻ tấn công, và chứng minh bằng quy dẫn. Cộng đồng có thể bác giả định, siết định nghĩa (CCA thay CPA), hoặc chỉ ra gap, nhưng cuộc chơi là toán học, không phải khẩu hiệu brochure.

Khi ai đó nói “hệ này an toàn,” hãy hỏi: *an toàn theo game nào? kẻ tấn công được làm gì? giả định tên gì? quy dẫn có cụ thể không?* Bốn câu hỏi theo tinh thần Goldwasser–Micali đó nâng thảo luận từ tin đồn sang khoa học.

## Homomorphic XOR và gợi ý đồng cấu

Nhân hai bản mã GM (mod $$n$$) cho bản mã của XOR hai bit, ví dụ sớm cho tính toán trên dữ liệu mã hóa. FHE hiện đại (Gentry và hậu duệ, lattice) mạnh hơn nhiều, nhưng **câu hỏi** đã được đặt: mật mã không chỉ giấu dữ liệu; nó có thể cho phép **xử lý có kiểm soát**. Chương Turing nối câu hỏi đó với độ phức tạp và giả định đại số.

## Tóm tắt sợi chỉ chương 09 đến đây

| Bài | Sợi chỉ |
|-----|---------|
| Turing Award là gì? | Spotlight thể chế |
| Turing 1936 | Chân trời tính được |
| Cook–Karp | Bản đồ độ khó hiệu quả |
| Knuth | Đo chi phí thuật toán |
| DH / RSA | Cửa sập số học trên kênh công cộng |
| Goldwasser–Micali | Định nghĩa an ninh + zero-knowledge |

Đọc theo thứ tự: từ “cái gì tính được” tới “cái gì tính được *hiệu quả*,” tới “cái gì *chứng minh được là khó đủ* để tin cậy.” Đó là nền toán học của tính toán trong tuyển tập *Math Enthusiast*.

## Video tham khảo

- **Xem trước** — [Zero Knowledge Proofs - Computerphile](https://www.youtube.com/watch?v=HUs1bH85X9I) — Computerphile, tiếng Anh. Xem trước để làm quen với chủ đề.
- [CESC 2022 - Shafi Goldwasser: History of ZK](https://www.youtube.com/watch?v=WjFu2cy_0vM) — Berkeley RDI, tiếng Anh. Xem sau khi đã nắm ý chính.
- [Micali on the impact of "Probabilistic Encryption" (1984)](https://www.youtube.com/watch?v=W5GwfZtGUEY) — Turing Awardee Clips, tiếng Anh. Cách tiếp cận bổ sung.
