---
layout: post
title: "Studio: Từ điển Vật lý ↔ Toán"
chapter: '07'
order: 11
lang: vi
categories:
- chapter07
---
> **Lộ trình: Liên kết Vật lý–Toán (bài thực hành)**  
> **1.** Bài trung tâm: [Vật lý toán]({{ site.baseurl }}/contents/vi/chapter06/06_11_Mathematical_Physics/)  
> **2.** Đọc ít nhất một bài nền tảng (gauge, không gian Hilbert, tích phân đường, nhóm tái chuẩn hóa, Donaldson–Seiberg–Witten, …)  
> **3. Bạn đang ở đây:** lập một **từ điển vật lý ↔ toán**, mỗi dòng có ghi rõ mức độ chắc chắn  
> *Thời gian:* khoảng 90–150 phút làm trong sổ tay.

Năm 1975, nhà vật lý Dương Chấn Ninh (C. N. Yang) tình cờ trò chuyện với nhà hình học Trần Tỉnh Thân (S. S. Chern) tại Stony Brook và cả hai cùng sững sờ nhận ra một sự trùng hợp kỳ lạ: suốt hai mươi năm, các nhà vật lý hạt nói về *"thế gauge và cường độ trường Yang–Mills"* còn các nhà toán học lại nói về *"liên thông và độ cong trên phân thớ chính"* — hóa ra họ đang mô tả **cùng một đối tượng duy nhất bằng hai thứ tiếng khác nhau**. Ngay lúc đó, Dương Chấn Ninh đã viết ra một bảng "từ điển Wu–Yang" nổi tiếng ghép đôi từng thuật ngữ giữa hai ngành.

Nhưng không phải dòng nào trong cây cầu vật lý–toán cũng đã là định lý hoàn chỉnh. Có những mục đã được chứng minh chặt chẽ (như cơ học lượng tử trên không gian Hilbert hay liên thông cổ điển), nhưng cũng có những mục mà vật lý tính ra kết quả khớp thực nghiệm đến 10 chữ số thập phân trong khi toán học vẫn chưa định nghĩa nổi độ đo (như tích phân đường Feynman ở 4 chiều hay bài toán khe khối lượng Yang–Mills trị giá một triệu đô la). Bài thực hành này mời bạn luyện tay nghề "phiên dịch song ngữ": **mô tả cùng một cơ chế bằng cả ngôn ngữ vật lý lẫn ngôn ngữ toán học**, đồng thời giữ sự trung thực tuyệt đối về mức độ chắc chắn của từng dòng.

**Mạch bài học:** Kiến thức cần nhớ (vật lý toán 2 chiều: nền tảng chặt chẽ ↔ nguồn cảm hứng hình học) → Giải thích: đọc một cơ chế bằng hai thứ tiếng trên ma trận Hamilton $$2 \times 2$$ → Bảng cặp gợi ý Wu–Yang & QFT → Nhiệm vụ biên soạn từ điển & nhật ký.

---

## 1. Các cặp gợi ý (chọn một nhóm)

| Thuật ngữ vật lý | Khái niệm toán (điểm xuất phát) | Điều cần thận trọng |
|-----------|-------------------|-----------|
| Trạng thái / biên độ | Vector trong không gian Hilbert / tia | Pha tổng thể $$e^{i\alpha}$$ không mang ý nghĩa vật lý |
| Đại lượng quan sát được | Toán tử tự liên hợp | Phải chú ý miền xác định nếu toán tử không bị chặn |
| Thế gauge $$A$$ | Liên thông (connection) | Các thế thuộc cùng một quỹ đạo gauge mô tả cùng một trạng thái vật lý |
| Cường độ trường $$F$$ | Độ cong | Trường hợp giao hoán ($$F=dA$$) khác với trường hợp không giao hoán có thêm số hạng $$A\wedge A$$ |
| Số instanton | Số Chern | Đây là tô pô cổ điển |
| Tích phân đường $$\mathcal{D}\phi$$ | Độ đo / giới hạn của các xấp xỉ hữu hạn chiều | Ở 4 chiều thường chỉ là lập luận trực quan, chưa chặt chẽ |
| Khe khối lượng (mass gap) | Khe phổ của toán tử Hamilton | Với Yang–Mills liên tục, đây là bài toán Clay còn mở |
| Hàm beta | Trường vector của nhóm tái chuẩn hóa trên không gian các hằng số tương tác | Kết quả nhiễu loạn khác với kết quả phi nhiễu loạn |
| Dị thường (anomaly) | Đối xứng cổ điển bị phá vỡ khi lượng tử hóa; mật độ chỉ số | Chỉ tính được trong một khuôn khổ cụ thể |
| Không gian moduli ASD | Không gian các liên thông chia cho nhóm gauge | Cần đến các kết quả giải tích của Uhlenbeck |

---

## 2. Nhiệm vụ

### Nhiệm vụ A: Chọn chủ đề (15 phút)

Chọn **một nhóm** chủ đề, ví dụ "hình học gauge", "phổ trong cơ học lượng tử", "tỷ lệ và nhóm tái chuẩn hóa", "instanton và định lý chỉ số". Viết ba câu: một câu về phía vật lý, một câu về phía toán, và một câu nói rõ điều bạn **không** khẳng định.

### Nhiệm vụ B: Lập từ điển (45–60 phút)

Dùng bảng sau:

| Vật lý | Toán | Trạng thái | Bài nguồn |
|--------|------|------------|-----------|
| … | … | định lý / vật lý chuẩn / mở / phép so sánh | … |

Cần **ít nhất 8 dòng**. Nếu nhóm bạn chọn liên quan đến lý thuyết trường lượng tử, phải có ít nhất hai dòng ghi trạng thái **mở** hoặc **phép so sánh**.

### Nhiệm vụ C: Mô tả cơ chế (15 phút)

Viết một đoạn ngắn (không quá 120 chữ) giải thích **cơ chế**: vì sao vai trò vật lý này lại ứng với đối tượng toán học kia (tương tự ví dụ toán tử tự liên hợp ↔ giá trị đo thực ở mục Giải thích).

### Nhiệm vụ D: Sửa một câu sai (15 phút)

Chép một câu phổ biến nhưng nói không chính xác (tự đặt ra hoặc lấy từ sách báo, ví dụ *"Tích phân đường Feynman chỉ là tích phân Riemann trên không gian vô hạn chiều"*), rồi viết lại cho đúng.

### Nhiệm vụ E: Nhật ký

Ghi ngày, thời gian đã làm, và một lần đi sai hướng (ví dụ một dòng bạn phải xóa vì nhầm loại trạng thái).

---

## 3. Tiêu chí đạt

| Tiêu chí | Đạt |
|----------|-----|
| Số dòng | Ít nhất 8 dòng, mỗi dòng có trạng thái và nguồn |
| Cơ chế | Đoạn hoặc câu giải thích cơ chế rõ ràng |
| Trung thực | Không có khẳng định kiểu "đã chứng minh lý thuyết của vạn vật" mà không ghi trạng thái |
| Nhật ký | Có ít nhất một lần sai và sửa |

---

## 4. Mở rộng (không bắt buộc)

Lập thêm một từ điển nhỏ (4 dòng) so sánh **hình học gauge cổ điển** với **phát biểu bài toán Clay về Yang–Mills lượng tử**. Cùng một thuật ngữ nhưng trạng thái hai bên khác hẳn nhau: ở phía cổ điển, phương trình Yang–Mills là hệ phương trình đạo hàm riêng hoàn toàn xác định trên phân thớ chính; còn ở phía lượng tử trong 4 chiều, việc xây dựng lý thuyết trường thỏa tiên đề Wightman/Osterwalder–Schrader kèm khe khối lượng dương vẫn là một trong bảy Bài toán Thiên niên kỷ chưa có lời giải.

---

## Xem thêm

- [Lý thuyết gauge như hình học]({{ site.baseurl }}/contents/vi/chapter06/06_19_Gauge_Geometry_YM/)  
- [Bài toán khe khối lượng Yang–Mills]({{ site.baseurl }}/contents/vi/chapter01/01_10_Yang_Mills_Mass_Gap/)  
- [Thực hành: từ điển đối ngẫu]({{ site.baseurl }}/contents/vi/chapter07/07_10_Explore_Duality_Dictionary/)  
- [Thực hành: gauge trên đường tròn]({{ site.baseurl }}/contents/vi/chapter07/07_12_Explore_Toy_Circle_Gauge/)

## Tài liệu tham khảo

- M. Nakahara, *Geometry, Topology and Physics*, 2nd ed., CRC Press (2003).
- T. T. Wu, C. N. Yang, *Concept of nonintegrable phase factors and global formulation of gauge fields*, Physical Review D 12 (1975), 3845–3857.
- J. C. Baez, J. P. Muniain, *Gauge Fields, Knots and Gravity*, World Scientific (1994).
