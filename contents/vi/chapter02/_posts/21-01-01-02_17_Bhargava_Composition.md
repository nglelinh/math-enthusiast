---
layout: post
title: "Luật hợp thành của Bhargava và hạng trung bình (Huy chương Fields 2014)"
chapter: '02'
order: 17
lang: vi
categories:
- chapter02
---

Ghi tám số nguyên lên tám đỉnh của một khối lập phương $$2\times 2\times 2$$, rồi cắt khối theo ba cặp mặt đối diện: mỗi nhát cắt cho hai ma trận $$2\times 2$$ là $$(M_i, N_i)$$, và định thức $$Q_i(x,y) = -\det(M_i x - N_i y)$$ sinh ra đúng ba dạng toàn phương nhị nguyên có cùng biệt thức. Từ phép cắt hình học sơ cấp này, **Manjul Bhargava** (Huy chương Fields 2014) tái phát hiện luật hợp thành của Gauss cho dạng toàn phương, tìm thêm 13 luật hợp thành bậc cao mới, và chứng minh một tỷ lệ dương các đường cong elliptic có hạng $$0$$ và hạng $$1$$.

## 1. Đếm các vành hạng $$2, 3, 4, 5$$ bằng Luật hợp thành bậc cao

Một **vành hạng $$n$$** trên $$\mathbb{Z}$$ (như vành số nguyên của trường số bậc $$n$$) có biệt thức $$\mathrm{disc}$$. Bài toán đếm hỏi: có bao nhiêu lớp đẳng cấu với $$\vert\mathrm{disc}\vert < X$$ khi $$X \to \infty$$?

Trong luận án tiến sĩ (hướng dẫn bởi Andrew Wiles) và loạt 4 bài báo *Higher composition laws I–IV* trên *Annals of Mathematics* (2004–2008), Bhargava khám phá ra các **tham số hóa bằng quỹ đạo nguyên** cho mọi hạng nhỏ:
- **Hạng 2:** Khối lập phương $$2\times 2\times 2$$ (thu lại luật Gauss).
- **Hạng 3:** Dạng bậc ba nhị phân $$ax^3 + bx^2y + cxy^2 + dy^3$$ (mở rộng kết quả cổ điển Davenport–Heilbronn).
- **Hạng 4:** Cặp dạng toàn phương ba biến (cặp ma trận đối xứng $$3\times 3$$) — lần đầu tiên đếm chính xác tiệm cận mật độ trường bậc 4.
- **Hạng 5:** Bộ tứ dạng đối xứng lệch $$5\times 5$$ — lần đầu tiên đếm chính xác mật độ trường bậc 5.

Từ bậc $$6$$ trở đi hiện vẫn là bài toán mở lớn vì không còn không gian vector tiền thuần nhất tương ứng.

---

### Video ngắn 1: Khối lập phương Bhargava & Luật Hợp thành Bậc cao

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/bhargava-cubes-composition_vi.mp4"></video>
</div>

Video dài khoảng 34 giây (có thuyết minh tiếng Việt): cắt khối lập phương 2×2×2 thành 3 dạng toàn phương, luật hợp thành cho vành bậc 3–5 và hình học các số.

## 2. Giải thích: Bhargava và Shankar chặn "Hạng trung bình của đường cong elliptic" như thế nào?

Làm sao từ các phép tham số hóa đa thức, **Manjul Bhargava và Arul Shankar** lại chặn được hạng trung bình của *tất cả* các đường cong elliptic trên $$\mathbb{Q}$$ (một kết quả mà ngay cả Giả thuyết Riemann mở rộng trước đó cũng chưa chứng minh được)? Hãy theo dõi mạch 4 bước:

#### Bước 1: Thay nhóm Mordell–Weil khó tính bằng nhóm 2-Selmer hữu hạn
Tính trực tiếp hạng $$r_E$$ của đường cong elliptic cực kỳ khó. Thay vào đó, ta xét **nhóm 2-Selmer** $$\mathrm{Sel}_2(E)$$ — một nhóm hữu hạn luôn tính được bằng điều kiện địa phương tại từng số nguyên tố $$p$$, nằm trong dãy khớp cơ bản:

$$
0 \longrightarrow E(\mathbb{Q})/2E(\mathbb{Q}) \longrightarrow \mathrm{Sel}_2(E) \longrightarrow \Sha(E)[2] \longrightarrow 0.
$$

Vì kích thước của $$E(\mathbb{Q})/2E(\mathbb{Q})$$ ít nhất bằng $$2^{r_E}$$, ta luôn có bất đẳng thức vàng:

$$
2^{r_E} \;\le\; \#\mathrm{Sel}_2(E).
$$

#### Bước 2: Tham số hóa nhóm 2-Selmer bằng dạng bậc 4 nhị phân.
Birch và Swinnerton-Dyer đã biết từ lâu rằng mỗi phần tử của nhóm 2-Selmer $$\mathrm{Sel}_2(E)$$ ứng với một quỹ đạo của **dạng bậc 4 nhị phân** $$f(x, y) = ax^4 + bx^3y + cx^2y^2 + dxy^3 + ey^4$$ có hai bất biến $$(I, J)$$ đúng bằng hệ số $$(A, B)$$ của đường cong elliptic $$y^2 = x^3 + Ax + B$$ Đếm kích thước trung bình của $$\mathrm{Sel}_2(E)$$ bỗng biến thành bài toán **hình học các số**: đếm số quỹ đạo dạng bậc 4 nhị phân có bất biến bị chặn.

#### Bước 3: Kỹ thuật "lấy trung bình trên nhóm Lie" để diệt đỉnh nhọn (*cusp*)
Đếm điểm lưới trên miền cơ bản của dạng bậc 4 nhị phân khó hơn nhiều so với dạng bậc 2 vì miền có các "mũi nhọn" (*cusp*) cực mảnh kéo dài ra vô tận. Bhargava và Shankar sáng tạo ra kỹ thuật **lấy trung bình miền cơ bản dọc theo một tập compact của nhóm Lie** kết hợp với phương pháp sàng hình học để chứng minh phần sai số ở đỉnh nhọn triệt tiêu — và tính ra con số tuyệt đẹp:

$$
\text{Trung bình của } \#\mathrm{Sel}_2(E) \;=\; \mathbf{3}!
$$

#### Bước 4: Suy ra hạng trung bình bị chặn và tỷ lệ dương có hạng 0 và 1
Từ $$\mathbb{E}[2^{r_E}] \le \mathbb{E}[\#\mathrm{Sel}_2(E)] = 3$$ và bất đẳng thức sơ cấp $$2r \le 2^r$$ (đúng với mọi số nguyên $$r \ge 0$$: thử $$r=0: 0\le 1$$; $$r=1: 2\le 2$$; $$r=2: 4\le 4$$; $$r=3: 6\le 8$$), ta lấy kỳ vọng hai vế và thu ngay:

$$
2\,\mathbb{E}[r_E] \;\le\; \mathbb{E}[2^{r_E}] \;\le\; 3 \;\Longrightarrow\; \mathbb{E}[r_E] \;\le\; \mathbf{1{,}5}!
$$

Lần đầu tiên trong lịch sử, hạng trung bình của đường cong elliptic được chứng minh là **hữu hạn** vô điều kiện. Sau đó, bằng cách lặp lại chiến lược này cho nhóm 3-Selmer (trung bình $$= 4$$), 4-Selmer ($$= 7$$), 5-Selmer ($$= 6$$), Bhargava–Shankar kéo chặn trên hạng trung bình xuống **dưới $$0{,}885$$**, chứng minh phần lớn đường cong có hạng $$0$$ hoặc $$1$$, và một tỷ lệ dương có hạng $$0$$ (cùng Bhargava–Skinner chứng minh một tỷ lệ dương có hạng $$1$$ và thỏa mãn BSD.).

Tóm tắt mạch chứng minh:

$$
\text{Đường cong } E(\mathbb{Q})
\;\xrightarrow{\text{2-Selmer}}\;
\text{Quỹ đạo dạng bậc 4 nhị phân}
\;\xrightarrow{\text{Hình học các số}}\;
\mathbb{E}[\#\mathrm{Sel}_2] = 3
\;\xrightarrow{2r \le 2^r}\;
\mathbb{E}[r_E] \le 1{,}5.
$$

---

### Video ngắn 2: Chặn Hạng Trung bình Đường cong Elliptic (Bhargava–Shankar)

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/bhargava-elliptic-rank_vi.mp4"></video>
</div>

Video dài khoảng 34 giây (có thuyết minh tiếng Việt): đếm nhóm Selmer qua quỹ đạo dạng bậc 4, chặn trên 0,885 và ranh giới với giả thuyết BSD.

## 3. Ghi nhận công lao và phân biệt với Giả thuyết BSD

| Thành phần | Vai trò |
|------------|---------|
| Luật hợp thành Gauss | Tiền thân của trường hợp hạng 2 |
| Sato–Shintani, Wright, Yukie, Datskovsky–Wright | Phép đếm trên không gian tiền thuần nhất; mật độ bậc ba |
| Bhargava, *Higher composition laws* I–IV | Khối lập phương & tham số hóa vành hạng $$2$$–$$5$$ |
| Bhargava–Shankar | Kích thước 2-Selmer trung bình bằng $$3$$; 3/4/5-Selmer; tỷ lệ dương có hạng $$0$$; hạng trung bình $$< 0{,}885$$ |
| Bhargava–Skinner và cộng sự | Tỷ lệ dương đường cong có hạng $$1$$ và thỏa mãn BSD |
| BSD (Birch, Swinnerton-Dyer; bài toán Clay) | **Vẫn còn mở:** sự bằng nhau giữa hạng đại số và hạng giải tích nói chung |

Bhargava sinh năm 1974 tại Hamilton (Canada), làm việc tại Đại học Princeton, và là **người gốc Ấn đầu tiên** nhận Huy chương Fields (2014).

---

## Nhầm lẫn thường gặp

| Khẳng định | Sửa lại |
|------------|-----|
| "Bhargava giải được BSD." | Ông chặn hạng *đại số* trung bình thông qua nhóm Selmer và chứng minh BSD cho một tỷ lệ dương đường cong; BSD tổng quát vẫn còn mở. |
| "Hạng trung bình bằng $$1/2$$." | Đó là dự đoán heuristic. Định lý chứng minh hạng trung bình hữu hạn ($$\le 1{,}5$$ từ 2-Selmer, $$< 0{,}885$$ từ 5-Selmer). |
| "Ông phát minh ra hình học các số." | Minkowski, Davenport–Heilbronn và trường phái tiền thuần nhất đã xây dựng cơ sở trước. |
| "Hợp thành bậc cao áp dụng cho mọi đa thức ở mọi bậc." | Đó là một họ các phép tham số hóa bằng quỹ đạo trên những biểu diễn cụ thể (bậc $$\le 5$$). |
| "Đếm vành nghĩa là liệt kê hết chúng." | Nghĩa là tìm công thức tiệm cận cho số lớp đẳng cấu có biệt thức bị chặn bởi $$X$$. |

---

## Tài liệu tham khảo

1. International Mathematical Union, Huy chương Fields 2014: lời trích dẫn và bản tin về Manjul Bhargava.
2. **M. Bhargava**, *Higher composition laws* I–IV, *Ann. of Math.* (2004–2008).
3. **M. Bhargava, A. Shankar**, *Binary quartic forms having bounded invariants, and the boundedness of the average rank of elliptic curves*, *Ann. of Math.* 181 (2015).
4. **M. Bhargava, A. Shankar**, *Ternary cubic forms having bounded invariants, and the existence of a positive proportion of elliptic curves having rank 0*, *Ann. of Math.* 181 (2015).
5. Truyền thống đếm trước đó: Davenport–Heilbronn; Datskovsky–Wright; các bài tổng quan về không gian vector tiền thuần nhất (Wright, Yukie).
6. Trong tuyển tập: [BSD]({{ site.baseurl }}/contents/vi/chapter01/01_04_Birch_Swinnerton_Dyer/), [Tsimerman]({{ site.baseurl }}/contents/vi/chapter02/02_14_Tsimerman_Arithmetic/), [Avila]({{ site.baseurl }}/contents/vi/chapter02/02_16_Avila_Dynamics/).

---

## Video tham khảo

- **Xem trước** — [Manjul Bhargava, The average rank of elliptic curves](https://www.youtube.com/watch?v=t5S8PO2PQgU) — Clay Mathematics Institute, tiếng Anh. Bài giảng của Bhargava về hạng trung bình của đường cong elliptic, nội dung chính của mục 3. Nên xem trước khi đọc bài.
- [Manjul Bhargava - The average rank of elliptic curves: data, conjectures, and theorems](https://www.youtube.com/watch?v=zm1v_FaTglw) — princetonmathematics, tiếng Anh. Trình bày dữ liệu, các dự đoán và các định lý về hạng trung bình, giúp phân biệt rõ phần đã chứng minh và phần còn là giả thuyết. Nên xem sau khi đọc mục 3.
- [Manjul Bhargava - Rational points on elliptic and hyperelliptic curves MCA 2013](https://www.youtube.com/watch?v=6NHO-0FKAjM) — MCA2013, tiếng Anh. Bài giảng về điểm hữu tỷ trên đường cong elliptic và siêu elliptic, mở rộng phương pháp sang các đường cong khác. Dành cho người muốn tìm hiểu thêm.
