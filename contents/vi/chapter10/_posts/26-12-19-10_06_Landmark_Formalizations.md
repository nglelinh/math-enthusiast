---
layout: post
title: "10-06: Các Công trình Hình thức hóa Lịch sử trong Toán học Hiện đại"
chapter: '10'
order: 7
lang: vi
categories: [chapter10]
---
## 1. Động lực: Liệu Lean có Đủ sức cho Toán học Nghiên cứu Đỉnh cao?

Trong nhiều thập kỷ, nhiều nhà toán học thuần túy tỏ ra hoài nghi về kiểm chứng hình thức (formal verification). Họ cho rằng máy tính chỉ có thể kiểm tra các định lý kinh điển trong giáo trình đại học hoặc các bài toán tổ hợp thuần túy tính toán, chứ không thể chạm tới sự trừu tượng tầng tầng lớp lớp của hình học đại số, giải tích hàm hay lý thuyết số hiện đại.

Trong thập kỷ 2020, cộng đồng Lean đã làm thay đổi hoàn toàn nhận thức đó bằng một loạt cột mốc lịch sử — không chỉ hình thức hóa lại toán học cũ, mà còn **kiểm chứng trực tiếp các kết quả nghiên cứu vừa mới công bố** và thậm chí phối hợp với các nhà toán học đoạt huy chương Fields theo thời gian thực.

---

## 2. Nhìn lại Tiền sử: Định lý Bốn Màu và Giả thuyết Kepler

Trước khi Lean ra đời, hai công trình lớn đã mở đường cho kỷ nguyên toán học được máy tính kiểm chứng:

- **Định lý Bốn Màu (Four Color Theorem, 2005 — Coq):** Georges Gonthier cùng nhóm nghiên cứu đã hình thức hóa toàn bộ chứng minh của Appel–Haken và Robertson–Sanders–Seymour–Thomas trong Coq, chấm dứt tranh cãi kéo dài 30 năm về việc liệu đoạn mã kiểm tra hàng trăm cấu hình đồ thị có lỗi lập trình hay không.
- **Giả thuyết Kepler (Flyspeck Project, 2014 — HOL Light & Isabelle):** Thomas Hales mất hơn một thập kỷ cùng cộng đồng quốc tế để kiểm chứng hình thức bài toán xếp khít hình cầu trong $$\mathbb{R}^3$$, sau khi các phản biện tạp chí *Annals of Mathematics* thừa nhận họ chỉ có thể chắc chắn "99%" về chứng minh dài hàng trăm trang kèm hàng gigabyte mã tính toán của ông.

Hai công trình này chứng minh máy tính kiểm tra được các chứng minh nặng về tính toán (computation-heavy), nhưng câu hỏi vẫn còn đó: **còn toán học trừu tượng hiện đại (concept-heavy) thì sao?**

---

## 3. Thí nghiệm Tensor Lỏng (Liquid Tensor Experiment, 2020–2022)

Tháng 12 năm 2020, **Peter Scholze** (Huy chương Fields 2018) đăng một lời thách thức nổi tiếng trên blog *Xena* của Kevin Buzzard: ông cùng Dustin Clausen vừa xây dựng lý thuyết *Condensed Mathematics* (Toán học Cô đặc) nhằm hợp nhất đại số và tôpô, nhưng có một định lý trung tâm — gọi là **Định lý chính về Không gian Vector Lỏng** (Main Theorem on Liquid Vector Spaces) — có chứng minh kỹ thuật phức tạp đến mức chính Scholze cũng lo lắng liệu có ẩn chứa lỗ hổng tinh vi nào không.

Scholze thách thức cộng đồng Lean hình thức hóa định lý này. Dự án **Liquid Tensor Experiment (LTE)** do Johan Commelin dẫn dắt đã quy tụ các nhà toán học khắp thế giới:
- Chỉ sau **6 tháng** (tháng 6/2021), nửa quan trọng nhất của định lý đã được chứng minh hoàn toàn trong Lean.
- Đến **tháng 7/2022**, toàn bộ định lý được kiểm chứng 100% không còn bất kỳ `sorry` nào.
- Đáng chú ý hơn cả: trong quá trình hình thức hóa, cộng đồng Lean đã **tìm ra một cách đơn giản hóa chứng minh** ngắn gọn và trong sáng hơn cả bản thảo gốc của Clausen và Scholze.

Scholze sau đó viết trên *Nature*: ông hoàn toàn bị thuyết phục rằng trình trợ lý chứng minh đã đạt đến độ chín để xử lý toán học nghiên cứu tuyến đầu.

---

## 4. Giả thuyết PFR và Mô hình "Blueprint" Cộng tác (2023)

Tháng 11 năm 2023, **Timothy Gowers, Ben Green, Freddie Manners và Terence Tao** công bố bài báo chứng minh **Giả thuyết Polynomial Freiman–Ruzsa (PFR)** trên đặc số 2 — một bài toán mở lớn trong tổ hợp cộng tính (additive combinatorics):

> Nếu $$A \subset \mathbb{F}_2^n$$ thỏa mãn $$\lvert A + A \rvert \le K \lvert A \rvert$$, thì $$A$$ có thể được phủ bởi tối đa $$2 K^{12}$$ lớp ghép của một không gian con $$H \le \mathbb{F}_2^n$$ có kích thước $$\lvert H \rvert \le \lvert A \rvert$$.

Ngay khi bài báo vừa lên arXiv, **Terence Tao** (Huy chương Fields 2006) khởi xướng dự án hình thức hóa PFR bằng Lean 4, áp dụng công cụ **Lean Blueprint** (do Patrick Massot phát triển):

1. **Viết bản thiết kế (Blueprint):** Toàn bộ chứng minh được chia nhỏ thành một đồ thị phụ thuộc (dependency graph) gồm hàng chục bổ đề bằng LaTeX, mỗi nút tương ứng trực tiếp với một `lemma` trong Lean 4.
2. **Phân tán công việc song song:** Hàng chục cộng tác viên trên toàn cầu nhận các nút "lá" độc lập (được tô màu xanh trên đồ thị) và chứng minh chúng song song, không cần hiểu toàn bộ bài báo.
3. **Lắp ghép không cần tin tưởng lẫn nhau:** Nhờ nhân kiểm chứng (kernel) của Lean 4, Tao không cần đọc thủ công từng dòng mã của cộng tác viên — nếu Lean biên dịch thành công mà không có `sorry`, bổ đề đó chắc chắn đúng 100%.

Kết quả gây chấn động giới toán học: **chỉ trong đúng 3 tuần**, toàn bộ chứng minh PFR đã được hình thức hóa hoàn toàn trong Lean 4. Hơn nữa, trong quá trình làm việc, nhóm còn phát hiện một vài sai sót nhỏ về hằng số trong bản nháp gốc và tinh chỉnh lại để chứng minh chặt chẽ hơn.

---

## 5. Lộn Trái Mặt Cầu (Sphere Eversion) và Định lý Lớn Fermat (FLT)

Bên cạnh LTE và PFR, hai dự án biểu tượng khác cho thấy tầm vóc ngày càng rộng của Lean:

### 5.1. Sphere Eversion (2022)
Định lý Smale (1958) khẳng định ta có thể lộn mặt trong ra mặt ngoài của mặt cầu $$S^2$$ trong $$\mathbb{R}^3$$ một cách trơn tru (cho phép tự cắt, nhưng không được tạo nếp gấp hay chèn thủng). Patrick Massot, Oliver Nash và Floris van Doorn đã hình thức hóa hoàn chỉnh **nguyên lý $$h$$ (h-principle)** của Gromov — một nhánh chính của tôpô vi phân hiện đại — và từ đó suy ra định lý Sphere Eversion trong Lean.

### 5.2. Dự án Định lý Lớn Fermat (Fermat's Last Theorem — Đang tiến hành)
Năm 2024, **Kevin Buzzard** (Imperial College London) được cấp tài trợ nghiên cứu lớn để dẫn dắt dự án nhiều năm nhằm hình thức hóa toàn bộ chứng minh **Định lý Lớn Fermat** của Andrew Wiles và Richard Taylor trong Lean 4:

$$\forall n \ge 3, \quad \nexists\, a, b, c \in \mathbb{Z}_{>0} \text{ sao cho } a^n + b^n = c^n$$

Mục tiêu của dự án không chỉ là "kiểm tra lại Wiles" (mọi người đều tin chứng minh của Wiles đúng), mà là **xây dựng hạ tầng toán học thế kỷ 20 và 21 trong Mathlib**: dạng môđun (modular forms), biểu diễn Galois, hình học đại số sơ đồ (schemes), và định lý nâng môđun (modularity lifting). Một khi hoàn thành, bất kỳ nhà lý thuyết số nào cũng có thể đứng trên vai hệ thống này để nghiên cứu các bài toán mới.

---

## 6. Bảng Tổng hợp Các Cột mốc Tiêu biểu

| Công trình | Năm | Hệ thống | Lĩnh vực trung tâm | Ý nghĩa lịch sử |
| :--- | :--- | :--- | :--- | :--- |
| Định lý Bốn Màu | 2005 | Coq | Lý thuyết đồ thị | Loại bỏ nghi ngờ về mã kiểm tra tổ hợp |
| Giả thuyết Kepler | 2014 | HOL Light / Isabelle | Hình học rời rạc | Kiểm chứng 100% chứng minh nặng tính toán |
| Liquid Tensor Experiment | 2022 | Lean 3 | Toán học cô đặc / Đại số đồng điều | Chinh phục toán học trừu tượng tuyến đầu |
| Sphere Eversion | 2022 | Lean 3 | Tôpô vi phân ($$h$$-principle) | Đưa hình học vi phân hiện đại vào Lean |
| Giả thuyết PFR | 2023 | Lean 4 | Tổ hợp cộng tính / Entropy | Cộng tác đám đông hoàn thành trong 3 tuần |
| Fermat's Last Theorem | 2024– | Lean 4 | Lý thuyết số đại số | Xây dựng hạ tầng lý thuyết số thế kỷ 21 |

---

## 7. Bài học về Quy trình Cộng tác Toán học Mới

Các dự án trên định hình một phương thức làm toán hoàn toàn mới: **Toán học cộng tác có kiểm chứng bằng máy (Verified Collaborative Mathematics)**. Trước đây, một bài báo toán học hiếm khi có quá 3–5 đồng tác giả vì chi phí giao tiếp và kiểm tra chéo quá lớn. Với Lean 4 và Blueprint:
- Một bài toán lớn có thể được rã thành đồ thị hàng trăm bổ đề nhỏ.
- Hàng chục người từ nhiều múi giờ, thậm chí ở các trình độ khác nhau (từ sinh viên đại học đến người đoạt huy chương Fields), có thể cùng đóng góp trên GitHub.
- Nhân kiểm chứng của Lean đóng vai trò "trọng tài tuyệt đối", đảm bảo các mảnh ghép khớp nhau hoàn hảo về mặt logic.

---

## 8. Hệ thống Bài tập (5 Bậc)

### Bậc 1 — Nhận diện và Hiểu bối cảnh
1. Sự khác biệt trung tâm giữa loại bài toán được hình thức hóa trong Định lý Bốn Màu / Giả thuyết Kepler và loại bài toán trong Liquid Tensor Experiment là gì?
2. Trong dự án PFR của Terence Tao, công cụ **Lean Blueprint** đóng vai trò gì giúp dự án hoàn thành chỉ trong 3 tuần?

### Bậc 2 — Phân tích Cơ chế Cộng tác
3. Giải thích vì sao một người dẫn dắt dự án Lean không cần phải tự tay đọc và kiểm tra từng dòng chứng minh của cộng tác viên, nhưng vẫn **bắt buộc** phải kiểm tra rất kỹ phần **phát biểu định lý (statement)** và **định nghĩa (definitions)**.
4. Nếu một cộng tác viên viết một định nghĩa sai (ví dụ định nghĩa nhầm "số nguyên tố" là mọi số lớn hơn $$1$$), nhân Lean có báo lỗi không? Điều này cho thấy giới hạn nào của kiểm chứng hình thức?

### Bậc 3 — Thiết kế Blueprint Nhỏ
5. Hãy thiết kế một "Blueprint" gồm 4–5 bổ đề phụ thuộc lẫn nhau (vẽ sơ đồ phụ thuộc dạng mũi tên $$A \to B$$) để chứng minh định lý kinh điển: **Tập hợp các số nguyên tố là vô hạn**, hoặc **$$\sqrt{2}$$ là số vô tỷ**. Chỉ rõ bổ đề nào có thể được giao cho hai người chứng minh song song.

### Bậc 4 — Thực hành Ý tưởng PFR trong Lean 4
6. Trong Lean 4, một trong những kỹ thuật nhỏ thường gặp khi làm Blueprint là dùng `sorry` làm "chỗ giữ chỗ" (placeholder) cho các bổ đề chưa xong để người khác có thể chứng minh định lý chính trước. Hãy viết một đoạn khung Lean 4 gồm 2 bổ đề `lemma helper1` (để `sorry`), `lemma helper2` (để `sorry`), và 1 định lý chính `theorem main_thm` dùng `helper1` và `helper2` để hoàn thành chứng minh. Sau đó thay thế dần hai `sorry` bằng chứng minh thật cho định lý: *"Với mọi số nguyên $$n$$, $$n^2 + n$$ luôn là số chẵn."*

### Bậc 5 — Tư duy Phản biện và Tầm nhìn
7. Khi Peter Scholze thử thách cộng đồng Lean với Liquid Tensor Experiment, ông nói rằng giá trị lớn nhất không chỉ là nhận được dấu tích "đúng/sai", mà là quá trình hình thức hóa đã buộc mọi người hiểu rõ hơn cấu trúc sâu của chứng minh. Hãy phân tích cơ chế nào khiến việc viết chứng minh cho máy tính lại giúp con người tìm ra chứng minh đơn giản hơn.
8. So sánh mục tiêu của dự án hình thức hóa **Định lý Lớn Fermat** với việc chỉ dịch chứng minh gốc năm 1995 của Wiles sang Lean. Vì sao nhóm của Kevin Buzzard lại chọn dùng các công cụ hiện đại hơn (như chứng minh sau này của Taylor–Wiles–Kisin) thay vì bám sát từng bước bản gốc năm 1995?

## Tài liệu tham khảo

- J. Avigad, L. de Moura, S. Kong, S. Ullrich, [*Theorem Proving in Lean 4*](https://lean-lang.org/theorem_proving_in_lean4/).
- J. Avigad, P. Massot, [*Mathematics in Lean*](https://leanprover-community.github.io/mathematics_in_lean/).
- Cộng đồng Lean, [*Tài liệu Mathlib4*](https://leanprover-community.github.io/mathlib4_docs/) và [trang chủ Lean 4](https://lean-lang.org/).
