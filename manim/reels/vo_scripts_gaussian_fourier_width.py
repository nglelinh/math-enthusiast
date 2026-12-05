"""Lời dẫn tiếng Việt cho reel gaussian_fourier_width.py (gaussian-fourier-width_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Phía trên là một xung theo thời gian, phía dưới là phổ tần số của nó. Bóp xung hẹp lại, phổ lập tức phình rộng ra. Kéo xung rộng ra, phổ co lại. Tích hai độ rộng thì đứng yên. Đó là nguyên lý bất định, ở dạng thuần tuý toán học."),
    (18.5, "square", "Bắt đầu với hàm Gauss e mũ trừ pi x bình. Biến đổi Fourier là tích phân của nó nhân với e mũ trừ hai pi i x xi. Gộp hai số mũ lại: trừ pi nhân x bình cộng hai i x xi. Phép biến đổi quan trọng là hoàn thành bình phương: x bình cộng hai i x xi bằng x cộng i xi, tất cả bình phương, cộng xi bình."),
    (44.6, "self", "Tách thừa số e mũ trừ pi xi bình ra ngoài tích phân. Phần còn lại là tích phân của e mũ trừ pi nhân x cộng i xi bình phương. Dịch biến không làm đổi tích phân, nên phần này bằng một. Kết quả: biến đổi Fourier của e mũ trừ pi x bình chính là e mũ trừ pi xi bình. Hàm Gauss là ảnh Fourier của chính nó."),
    (69.5, "scale", "Giờ co giãn. Thay x bằng a x, tức là bóp hàm hẹp lại a lần. Đổi biến u bằng a x, d x bằng d u chia a. Tích phân trở thành một chia a nhân f mũ tại xi chia a. Hàm hẹp đi a lần thì phổ rộng ra a lần, và thấp đi a lần."),
    (90.4, "widths", "Đo độ rộng bằng độ lệch chuẩn của bình phương độ lớn. Với hàm Gauss co giãn a lần, sigma x bằng một chia hai a căn pi, còn sigma xi bằng a chia hai căn pi. Nhân lại, a triệt tiêu. Tích luôn bằng một chia bốn pi, khoảng không phẩy không bảy chín sáu, dù a lớn hay nhỏ."),
    (111.9, "other", "Các hình dạng khác thì sao? Lấy hàm e mũ trừ trị tuyệt đối x, có đỉnh nhọn. Phổ của nó là hai chia một cộng bốn pi bình xi bình, có đuôi dài. Tính ra, tích hai độ rộng khoảng không phẩy một một hai, lớn hơn mức của hàm Gauss khoảng căn hai lần. Hàm Gauss là hàm gọn nhất có thể."),
    (134.4, "music", "Trong âm nhạc, một nốt ngắn là một sóng có bao Gauss ngắn. Nốt càng ngắn, phổ của nó càng loe rộng quanh tần số chính, tai nghe cao độ càng mờ. Nốt kéo dài thì phổ là một vạch nhọn, cao độ rất rõ. Muốn vừa ngắn vừa đúng cao độ tuyệt đối là điều không thể."),
    (155.0, "proof", "Ý chứng minh chỉ có ba bước. Tích phân từng phần cho chuẩn của f bình phương bằng trừ hai lần phần thực của tích vô hướng giữa x f và f phẩy. Bất đẳng thức Cauchy Schwarz chặn nó bởi hai lần chuẩn của x f nhân chuẩn của f phẩy. Định lý Plancherel đổi chuẩn của f phẩy thành hai pi nhân chuẩn của xi f mũ. Gom lại, ta được tích hai độ rộng không nhỏ hơn một chia bốn pi."),
    (184.2, "quantum", "Trong cơ học lượng tử, động lượng chính là tần số nhân hằng số Planck: p bằng h xi. Vậy sigma p bằng h nhân sigma xi. Nhân bất đẳng thức với h, ta được sigma x nhân sigma p không nhỏ hơn h chia bốn pi, tức là h gạch chia hai. Đây là hệ thức Kennard, không phải sai số của dụng cụ đo."),
    (207.4, "summary", "Tóm lại. Hoàn thành bình phương cho thấy hàm Gauss là ảnh Fourier của chính nó. Đổi biến cho thấy bóp hẹp a lần thì phổ rộng a lần. Tích hai độ rộng không nhỏ hơn một chia bốn pi, và chỉ hàm Gauss đạt dấu bằng."),
    (223.6, "puzzle", "Câu đố: một xung Gauss bị bóp hẹp ba lần. Độ rộng phổ thay đổi thế nào, và tích hai độ rộng có đổi không?"),
]
