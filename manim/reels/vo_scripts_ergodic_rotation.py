"""Lời dẫn tiếng Việt cho reel ergodic_rotation.py (birkhoff-rotation-equidistribution_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Một điểm trên vòng tròn chu vi một, mỗi bước quay thêm một góc alpha bằng không phẩy sáu một tám, tỉ số vàng. Ta đếm xem điểm rơi vào cung dài không phẩy ba bao nhiêu lần. Sau vài chục bước, tỉ lệ rơi vào cung đã gần không phẩy ba, đúng bằng độ dài của cung. Điểm cứ nhảy, nhưng tỉ lệ thì ổn định. Hãy theo dõi con số này, vì nó sẽ xuất hiện lại suốt video."),
    (28.2, "birkhoff", "Đó là định lý ergodic của Birkhoff. Với phép biến đổi ergodic T, trung bình theo thời gian của f, tức là một phần N của tổng f của T mũ n x, hội tụ về trung bình theo không gian, tích phân của f, với hầu hết điểm x. Phép quay với alpha vô tỉ là ergodic. Quỹ đạo của một điểm đại diện cho cả vòng tròn. Đây là một trong những định lý nền tảng của lý thuyết hệ động lực."),
    (57.4, "rational", "Còn khi alpha hữu tỉ thì sao? Lấy alpha bằng hai phần năm. Quỹ đạo chỉ có năm điểm. Xuất phát từ không phẩy không năm, hai trong năm điểm rơi vào cung, trung bình là không phẩy bốn. Xuất phát từ không phẩy một, chỉ một điểm rơi vào, trung bình là không phẩy hai. Hai giá trị khác nhau, và cả hai đều khác không phẩy ba. Không ergodic thì trung bình theo thời gian phụ thuộc điểm xuất phát."),
    (85.9, "converge", "Với alpha vô tỉ, mọi điểm xuất phát đều cho cùng giới hạn. Đây là ba điểm xuất phát khác nhau, ba đường trung bình cùng tiến về không phẩy ba. Và tốc độ rất nhanh: sai số nhân N chưa bao giờ vượt quá một, nghĩa là số lần rơi vào cung lệch nhiều nhất một đơn vị so với giá trị kỳ vọng. Hãy nhìn bảng bên dưới để thấy sai số thật nhỏ."),
    (112.4, "equi", "Một cách nhìn khác là cho mười đoạn bằng nhau. Với mười điểm, chỗ này chỗ kia, chưa đều. Với năm mươi điểm, mỗi đoạn có khoảng mười phần trăm. Với hai trăm, và một nghìn điểm, mỗi đoạn đều đúng không phẩy một, sai lệch dưới một phần nghìn. Quỹ đạo phân bố đều trên vòng tròn."),
    (133.0, "furstenberg", "Furstenberg dùng ý tưởng này để chứng minh định lý Szemerédi bằng lý thuyết ergodic. Tập các n sao cho n alpha nằm trong cung có mật độ gần không phẩy ba. Trong tập đó ta tìm thấy cấp số cộng dài năm: hai, mười, mười tám, hai sáu, ba mươi bốn. Định lý nói rằng mọi tập có mật độ dương đều chứa cấp số cộng dài tùy ý. Ý tưởng là biến bài toán đếm số nguyên thành bài toán về hệ động lực."),
    (162.8, "summary", "Tóm lại. Với phép quay vô tỉ, trung bình theo thời gian bằng trung bình theo không gian. Phép quay hữu tỉ thì không. Quỹ đạo phân bố đều, sai số cỡ một phần N. Và ý tưởng ergodic cho phép chứng minh các định lý tổ hợp như Szemerédi."),
    (180.1, "puzzle", "Câu đố: alpha bằng một phần tư, bắt đầu từ không phẩy một, cung dài không phẩy ba. Trung bình theo thời gian bằng bao nhiêu?"),
]
