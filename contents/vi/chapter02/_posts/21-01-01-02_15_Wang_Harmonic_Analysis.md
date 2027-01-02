---
layout: post
title: "Hong Wang: Giải tích Điều hòa và Lý thuyết Độ đo Hình học (Huy chương Fields 2026)"
chapter: '02'
order: 14
lang: vi
categories:
- chapter02
---

> **Lộ trình học A — Kakeya (bước 2/3)**  
> **1. Bài trước:** [Bản đồ Kakeya, Chương 1]({{ site.baseurl }}/contents/vi/chapter01/01_08_Kakeya_Conjecture/)  
> **2. Bạn đang ở đây:** Bài về Hong Wang, Chương 2 (lý thuyết đầy đủ)  
> **3. Bài tiếp:** [Studio Kakeya, Chương 7]({{ site.baseurl }}/contents/vi/chapter07/07_02_Explore_Kakeya/)  
> *Nếu đây là lần đầu bạn gặp bài toán Kakeya, nên đọc bài ở Chương 1 trước.*

Thay vì quay một đoạn thẳng mảnh có bề rộng $$0$$, xét một họ ống trụ kích thước $$\delta \times \delta \times 1$$ trong $$\mathbb{R}^3$$ hướng theo khoảng $$\delta^{-2}$$ phương tách biệt trên mặt cầu $$S^2$$. Tổng thể tích rời của các ống cỡ $$1$$; câu hỏi cốt tử của **giả thuyết Kakeya chiều 3** là chúng có thể chồng lên nhau mạnh đến mức thể tích hợp nhỏ hơn $$\delta^{\varepsilon}$$ hay không. Đầu năm 2025, **Hong Wang** và **Joshua Zahl** công bố chứng minh dài 127 trang giải trọn giả thuyết tập Kakeya trong $$\mathbb{R}^3$$ (chiều Hausdorff và Minkowski bằng $$3$$), mở ra hướng xử lý mới cho nhiều bài toán giải tích điều hòa.

## 1. Bài toán chiếc kim, Tập Besicovitch và Chiều fractal

Năm 1917, **Sōichi Kakeya** hỏi diện tích nhỏ nhất để xoay liên tục một chiếc kim dài 1 quay $$180^\circ$$ trên mặt phẳng (hình tròn mất $$\pi/4 \approx 0{,}785$$; hình deltoid mất $$\pi/8 \approx 0{,}393$$). **Abram Besicovitch** (1919–1928) gây chấn động khi chứng minh tồn tại **tập Besicovitch / tập Kakeya** (chứa đoạn thẳng dài 1 theo *mọi* hướng) có **độ đo Lebesgue bằng 0** bằng cách cắt tam giác thành nhiều mảnh mỏng rồi trượt chồng lên nhau lặp đi lặp lại (cây Perron / rèm sáo).

![Đoạn đơn vị theo nhiều hướng]({{ site.baseurl }}/img/chapter_img/kakeya_needle_directions.svg)

*Hình. Tập Kakeya phải chứa một đoạn dài 1 theo mọi hướng, nhưng bản thân tập đó không nhất thiết trông "đầy đặn".*

![Cắt và trượt tam giác]({{ site.baseurl }}/img/chapter_img/besicovitch_triangle_overlap.svg)

*Hình. Minh họa kinh điển: cắt một tam giác thành nhiều phần, trượt các phần để chúng chồng lên nhau nhiều hơn, rồi lặp lại.*

![Venetian blind]({{ site.baseurl }}/img/chapter_img/venetian_blinds_kakeya.svg)

*Hình. Sơ đồ kiểu rèm sáo (chỉ minh họa ý tưởng, không phải cách dựng đầy đủ).*

Năm 1971, **Roy Davies** chứng minh trên mặt phẳng 2 chiều: dù diện tích bằng $$0$$, mọi tập Kakeya đều có **chiều Hausdorff bằng 2** ($$\lvert E\rvert = 0$$ nhưng $$\dim_H(E) = 2$$).

![Measure và dimension]({{ site.baseurl }}/img/chapter_img/measure_vs_dimension.svg)

*Hình. Độ đo và số chiều là hai cách đo "kích thước" khác nhau.*

| Số chiều không gian | Tình trạng Giả thuyết Kakeya ($$\dim_H(K) = \dim_M(K) = n$$) |
|------------------|------------|
| $$n=1$$ | Hiển nhiên |
| $$n=2$$ | Đã chứng minh (Davies, 1971) |
| $$n=3$$ | Đã chứng minh (**Wang–Zahl**, 2025) |
| $$n\ge 4$$ | Còn mở (mới có các chặn dưới một phần) |

---

### Video ngắn 1: Bài toán Chiếc kim Kakeya & Bước tiến lớn 3 chiều (Wang–Zahl, 2025)

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/wang-kakeya-3d_vi.mp4"></video>
</div>

Video dài khoảng 34 giây (có thuyết minh tiếng Việt): tập Besicovitch diện tích 0, chiều Hausdorff dim_H(K) = 3 và bước ngoặt lịch sử sau hơn 50 năm.

## 2. Giải thích: Wang và Zahl giải Giả thuyết Kakeya 3 chiều bằng 4 bước như thế nào?

Tại sao từ 2 chiều (Davies 1971) lên 3 chiều lại mất hơn nửa thế kỷ? Trên mặt phẳng, hai đường thẳng không song song *bắt buộc cắt nhau tại đúng một điểm*, nên chỉ cần bất đẳng thức Cauchy–Schwarz đơn giản là xong. Trong không gian 3 chiều, hàng triệu "sợi mì spaghetti" (ống $$\delta$$) có thể **chéo nhau không cắt**, bó chặt trong những tấm mỏng, hoặc xếp lên mặt cong hyperboloid một tầng (**regulus**). Hãy đọc chậm 4 bước tiến lớn của **Hong Wang và Joshua Zahl** ([arXiv:2502.17655](https://arxiv.org/abs/2502.17655), 127 trang):

![δ-tube chồng lấp]({{ site.baseurl }}/img/chapter_img/kakeya_delta_tubes.svg)

*Hình. Nhiều ống $$\delta$$; những vùng các ống chồng lên nhau nhiều là nơi hình học trở nên phức tạp.*

#### Bước 1: Chuyển từ tập Kakeya sang ước lượng thể tích cho họ tập lồi tổng quát
Thay vì chỉ nhìn các ống $$\delta$$ cứng nhắc, Wang và Zahl phát biểu một định lý mạnh và linh hoạt hơn về **thể tích hợp của các tập lồi** trong $$\mathbb{R}^3$$: nếu một họ ống $$\delta$$ thỏa điều kiện **không tập trung bất thường** (không có quá nhiều ống bị nhét vào chung một tập lồi $$V$$ nào đó), thì hợp của chúng phải có thể tích gần lớn nhất có thể ($$\ge c_\varepsilon \delta^\varepsilon$$).

#### Bước 2: Phân tích cấu trúc đa thang — Dính (*sticky*), Hạt (*grainy*), Phẳng (*plany*)
Theo chương trình của Katz–Łaba–Tao (1999), nếu giả sử phản chứng có một họ ống $$\delta$$ có thể tích quá nhỏ (tức chồng lấp cực mạnh), thì khi phóng to ở các thang trung gian $$1 \to \rho \to \delta$$, các ống đó **không thể xếp hỗn loạn** mà buộc phải rơi vào những cấu trúc hình học cực kỳ đặc biệt: hoặc **dính** (các ống mảnh bó thành từng ống dày hơn ở thang $$\rho$$ — trường hợp Wang–Zahl đã giải riêng năm 2022 trên *JAMS* 2026, [arXiv:2210.09581](https://arxiv.org/abs/2210.09581)), hoặc tụ thành các "hạt" dẹt (*grainy* / *plany*).

#### Bước 3: Kỹ thuật tự cải thiện và Quy nạp đa thang
Bước tiến lớn quyết định của bài báo 2025 là nối khít mọi trường hợp (từ dính đến không dính) vào một cỗ máy **quy nạp theo thang**: nếu ở thang này các ống chồng lấp xấu (thể tích nhỏ), cấu trúc ẩn ép chúng phải tạo thành những cụm hình học mà khi nhìn ở thang lớn hơn (hoặc chiếu sang hướng khác), số ống trong một tập lồi $$V$$ bị vượt ngưỡng — dẫn đến **tự cải thiện** cận dưới thể tích.

$$
\text{Thể tích nhỏ ở thang } \delta
\;\Longrightarrow\;
\text{Cấu trúc dính / hạt / phẳng}
\;\Longrightarrow\;
\text{Tự cải thiện ở thang trung gian } \rho
\;\Longrightarrow\;
\text{Mâu thuẫn nếu } \dim < 3.
$$

#### Bước 4: Đóng trọn Giả thuyết Kakeya 3 chiều
<div class="textbook-theorem" markdown="1">
**Định lý (Wang–Zahl, 2025).**  
Mọi tập Kakeya $$K\subset\mathbb{R}^3$$ thỏa $$\dim_H(K) = \dim_M(K) = 3$$.
</div>

![Dòng thời gian]({{ site.baseurl }}/img/chapter_img/kakeya_history_timeline.svg)

*Hình. Một số mốc từ Kakeya (1917) đến Huy chương Fields của Wang (2026).*

---

### Video ngắn 2: Cấu trúc Hạt dính, Hạn chế Fourier & Bản đồ Bourgain–Stein

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/wang-fourier-restriction_vi.mp4"></video>
</div>

Video dài khoảng 32 giây (có thuyết minh tiếng Việt): quy nạp đa thang chặt cộng hưởng ống δ-mảnh, kỷ lục hạn chế Fourier ℝ³ và hệ sinh thái PDE tán sắc.

## 3. Liên kết Giải tích điều hòa và các công trình khác trong lời trích dẫn IMU

![Từ Kakeya đến harmonic analysis]({{ site.baseurl }}/img/chapter_img/kakeya_to_harmonic_analysis.svg)

*Hình. Chuỗi khái niệm từ hình học các ống đến giải tích Fourier và PDE.*

Lời trích dẫn Huy chương Fields 2026 của Hong Wang rộng hơn nhiều so với chỉ một bài báo Kakeya:

| Chủ đề | Cộng sự (chọn lọc) | Đóng góp chính |
|--------|--------------------------|----------------|
| **Làm trơn địa phương** (sóng trên mặt phẳng) | Larry Guth, Ruixiang Zhang | Dùng kỹ thuật đa thang và tách (*decoupling*) giải giả thuyết làm trơn địa phương trên mặt phẳng |
| **Tập khoảng cách Falconer** | Guth, Alex Iosevich, Yumeng Ou | Bước tiến lớn lớn liên hệ chiều Hausdorff với tập các khoảng cách |
| **Tập Furstenberg** (mặt phẳng) | Kevin Ren | Giải trọn giả thuyết Furstenberg trên mặt phẳng ([arXiv:2308.08819](https://arxiv.org/abs/2308.08819)): số chiều $$\ge \min\bigl(s+t,\frac{3s+t}{2},s+1\bigr)$$ |
| **Bài toán hạn chế Fourier** | nhiều cộng sự | Các tiến bộ sâu sắc cho chuỗi giả thuyết hạn chế |
| **Kakeya ba chiều** | Joshua Zahl | Trường hợp tập dính (JAMS 2026) và số chiều đầy đủ bằng 3 (arXiv:2502.17655) |

**Tiểu sử ngắn:** Hong Wang sinh tại Quế Lâm (Trung Quốc), học tại Đại học Bắc Kinh và École Polytechnique, làm tiến sĩ tại MIT dưới sự hướng dẫn của **Larry Guth**, sau đó công tác tại IAS, UCLA, rồi NYU Courant và IHES. Bà là **người phụ nữ thứ ba** nhận Huy chương Fields.

---

## Nhầm lẫn thường gặp

| Khẳng định | Kết luận | Sửa lại |
|------------|----------|---------|
| "Một mình Wang giải bài toán Kakeya ba chiều." | **Sai** | Đây là công trình chung với Joshua Zahl. |
| "Tập Kakeya ba chiều phải có thể tích dương." | **Sai** | Vẫn có tập độ đo bằng 0; định lý nói về **số chiều** bằng 3. |
| "Giải Fields chỉ vì bài toán Kakeya." | **Sai** | IMU còn nêu làm trơn địa phương, bài toán hạn chế, Falconer, Furstenberg. |
| "Chuyển động của chiếc kim chính là tập Besicovitch." | **Sai** | Một bên là **chuyển động liên tục**, một bên là **tập cố định** chứa mọi hướng. |
| "Bài toán Kakeya đã giải xong ở mọi số chiều." | **Sai** | Trường hợp $$n\ge 4$$ vẫn còn mở. |

---

## Ghi chú từ các video chính

- **C1. Chuyển động của chiếc kim và tập Kakeya:** "Xoay chiếc kim $$180^\circ$$" là bài toán chuyển động liên tục; giả thuyết tập Kakeya hiện đại nói về tập cố định chứa đoạn dài 1 theo mọi hướng.
- **C2. Độ đo bằng 0 và Chiều Hausdorff:** Độ đo bằng 0 **không** kéo theo số chiều bằng 0; số chiều đầy đủ **không** kéo theo độ đo Lebesgue dương.

---

## Tài liệu tham khảo

### Danh sách URL đầy đủ

1. https://www.youtube.com/watch?v=5J3tYU_-IZI  
2. https://www.youtube.com/watch?v=LJcWhcM4okQ  
3. https://www.youtube.com/watch?v=FQXbRGmAbUY  
4. https://www.youtube.com/watch?v=IM-n9c-ARHU  
5. https://www.youtube.com/watch?v=XUkfpgFakMQ  
6. https://www.youtube.com/watch?v=pxVMKoZsVc8  
7. https://arxiv.org/abs/2502.17655  
8. https://arxiv.org/abs/2210.09581  
9. https://arxiv.org/abs/2308.08819  
10. https://www.mathunion.org/fileadmin/documents/2026-07/Hong_Wang_Citations.pdf  
11. https://www.quantamagazine.org/once-in-a-century-proof-settles-maths-kakeya-conjecture-20250314/  
12. https://www.math.ubc.ca/~ilaba/kakeya.html  
13. https://www.mathunion.org/imu-awards/fields-medal/fields-medals-2026  
14. https://en.wikipedia.org/wiki/Kakeya_set  
15. https://en.wikipedia.org/wiki/Restriction_problem  

### Gói nghiên cứu

1. **H. Wang & J. Zahl** (2025). *Volume estimates… Kakeya… three dimensions*. [arXiv:2502.17655](https://arxiv.org/abs/2502.17655).  
2. **H. Wang & J. Zahl** (2026). Sticky Kakeya sets…. *J. Amer. Math. Soc.*, *39*, 515–585. [arXiv:2210.09581](https://arxiv.org/abs/2210.09581).  
3. **K. Ren & H. Wang** (2023). *Furstenberg sets estimate in the plane*. [arXiv:2308.08819](https://arxiv.org/abs/2308.08819).  
4. **R. O. Davies** (1971). Some remarks on the Kakeya problem. *Proc. Cambridge Philos. Soc.*, *69*.  
5. **IMU** (2026). *Fields Medal 2026 — Hong Wang* (short & long citations). [PDF](https://www.mathunion.org/fileadmin/documents/2026-07/Hong_Wang_Citations.pdf).  
6. **I. Łaba**. [The Kakeya problem…](https://www.math.ubc.ca/~ilaba/kakeya.html).  
7. **T. Tao** (2014). Blog *Stickiness, graininess, planiness…*.  
8. **L. Guth**. Outline / survey chứng minh Wang–Zahl.  
9. **Quanta Magazine** (2025, 2026) — Kakeya và Fields của Wang.  
10. Thông cáo **NYU / IHES / CNRS** về Fields 2026.  
11. Liên kết trong tuyển tập: **Bài toán lớn — Kakeya** và **Khám phá — tập Kakeya nhỏ nhất**.  
12. **Video phổ thông ★ (Quanta, tiếng Anh):** [Once-in-a-Century Proof: Kakeya](https://www.youtube.com/watch?v=5J3tYU_-IZI) (khoảng 15 phút). Nói về chuỗi giả thuyết hạn chế / Bochner–Riesz / làm trơn địa phương, về tập dính và tính "hạt", có phỏng vấn Tao, Wang và Zahl. [Bài Quanta](https://www.quantamagazine.org/once-in-a-century-proof-settles-maths-kakeya-conjecture-20250314/). Truy cập 2026-08-03.  
13. **Video phổ thông A (CHALK, tiếng Anh):** [What is Hausdorff Dimension?](https://www.youtube.com/watch?v=LJcWhcM4okQ) (khoảng 13 phút). Giải thích hàm cỡ, $$\mathcal{H}^s$$ và $$s=\dim_H$$; nên bắt đầu từ `&t=19s`. Truy cập 2026-08-03.  
14. **Video phổ thông A′ (CHALK, tiếng Anh):** [Estimating Hausdorff / MDP](https://www.youtube.com/watch?v=FQXbRGmAbUY) (khoảng 9 phút). Chặn trên bằng phép phủ và nguyên lý phân bố khối lượng (Mass Distribution Principle). Truy cập 2026-08-03.  
15. **Video phổ thông B (Mathologer, tiếng Anh):** [Kakeya needle — squeegee](https://www.youtube.com/watch?v=IM-n9c-ARHU) (khoảng 17 phút). Về chuyển động liên tục của chiếc kim: phép tịnh tiến song song, deltoid, cây Perron; nên bắt đầu từ `&t=632s`. Truy cập 2026-08-03.  
16. **Video phổ thông C (Pham Manh Tuyen):** [Giả Thuyết Kakeya…](https://www.youtube.com/watch?v=XUkfpgFakMQ) (khoảng 15 phút). Đi từ deltoid và cây Perron đến chiều Minkowski/Hausdorff, rồi phác thảo kết quả Wang–Zahl. Truy cập 2026-08-03.  
17. **Video phổ thông D (TOÁN PRO):** [Phỏng Đoán Kakeya…](https://www.youtube.com/watch?v=pxVMKoZsVc8). Kể lại quá trình cải thiện các chặn dưới. Truy cập 2026-08-03. Nếu phụ đề ghi sai tên hoặc năm, hãy sửa theo bài này.

*Ghi chú.* Các khẳng định về định lý Kakeya (2025–2026) và lời trích dẫn giải Fields đã được đối chiếu với phần tóm tắt trên arXiv và PDF chính thức của IMU. Video phổ thông và các bài của Quanta chỉ dùng làm bối cảnh, không dùng cho chi tiết kỹ thuật.

---

## Video tham khảo

- **Xem trước** — [A Once-in-a-Century Proof: The Kakeya Conjecture](https://www.youtube.com/watch?v=5J3tYU_-IZI) — Quanta Magazine, tiếng Anh. Video phổ thông về bài toán Kakeya và chứng minh Wang–Zahl, có phỏng vấn các tác giả. Nên xem trước khi đọc bài.
- [What is Hausdorff Dimension? Intuition, Gauge Functions, and Hausdorff Measures](https://www.youtube.com/watch?v=LJcWhcM4okQ) — CHALK, tiếng Anh. Giải thích chiều Hausdorff và độ đo Hausdorff, hỗ trợ cho mục 2–3. Nên xem khi đọc đến phần số chiều.
- [Methods for Estimating Hausdorff Dimension: Bounds and The Mass Distribution Principle](https://www.youtube.com/watch?v=FQXbRGmAbUY) — CHALK, tiếng Anh. Các cách ước lượng chiều Hausdorff (chặn trên bằng phép phủ, chặn dưới bằng nguyên lý phân bố khối lượng). Dành cho người muốn hiểu kỹ hơn phần kỹ thuật.
