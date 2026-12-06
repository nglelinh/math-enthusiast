"""Lời dẫn tiếng Việt cho reel rsa_euler_theorem.py (rsa-euler-theorem_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Một chiếc đồng hồ có bảy vạch. Nhân liên tiếp với ba, chỉ giữ phần dư khi chia cho bảy. Ba, hai, sáu, bốn, năm, một. Sau sáu bước, ta quay về một. Không phải ngẫu nhiên: điều này đúng với mọi số không chia hết cho bảy."),
    (17.2, "fermat", "Vì sao? Lấy các số từ một đến sáu, nhân mỗi số với ba rồi lấy dư cho bảy. Ta được ba, sáu, hai, năm, một, bốn: đúng các số cũ, chỉ đổi chỗ. Nhân tất cả lại: ba mũ sáu nhân sáu giai thừa đồng dư với sáu giai thừa. Giản ước sáu giai thừa, ta được ba mũ sáu đồng dư một. Đó là định lý Fermat nhỏ."),
    (41.7, "euler", "Với số n bất kỳ, chỉ giữ các số nguyên tố cùng nhau với n. Với n bằng mười lăm, có tám số như vậy, và tám bằng hai nhân bốn, tức là p trừ một nhân q trừ một. Cùng mẹo hoán vị, ta được định lý Euler: a mũ phi của n đồng dư một, với mọi a nguyên tố cùng nhau với n."),
    (64.9, "keys", "Giờ dựng RSA với số nhỏ. Chọn hai số nguyên tố năm và mười một, n bằng năm mươi lăm, phi bằng bốn nhân mười, bằng bốn mươi. Chọn e bằng ba. Tìm d sao cho e nhân d đồng dư một theo modulo bốn mươi. Thuật toán Euclid cho bốn mươi bằng mười ba nhân ba cộng một, nên d bằng trừ mười ba, tức hai mươi bảy. Khoá công khai là năm mươi lăm và ba. Khoá bí mật là hai mươi bảy."),
    (94.4, "encrypt", "Mã hoá tin nhắn m bằng bảy: c bằng bảy mũ ba, chia năm mươi lăm dư mười ba. Giải mã: mười ba mũ hai mươi bảy. Viết hai mươi bảy dưới dạng nhị phân, bình phương liên tiếp: mười ba, bốn, mười sáu, ba mươi sáu, ba mươi mốt. Nhân các luỹ thừa ứng với chữ số một, ta được bảy. Tin nhắn trở về nguyên vẹn."),
    (118.3, "why", "Vì sao luôn đúng? E nhân d bằng một cộng k nhân phi. Vậy m mũ e d bằng m nhân m mũ phi, tất cả mũ k. Theo định lý Euler, m mũ phi đồng dư một, nên kết quả đồng dư m. Mỗi bước chỉ là tách luỹ thừa rồi thay một khối bằng số một."),
    (138.8, "security", "Ai cũng biết n và e. Muốn tìm d, cần phi của n, tức là cần biết p và q. Với năm mươi lăm, phân tích quá dễ. Nhưng với một số có sáu trăm chữ số, chưa ai biết cách phân tích trong thời gian chấp nhận được. Nhân hai số nguyên tố thì dễ, tách ngược lại thì khó: đó là cửa sập của RSA."),
    (162.4, "summary", "Tóm lại. Nhân với a hoán vị các số dư, nên a mũ phi đồng dư một. Chọn e d đồng dư một theo modulo phi. Khi đó m mũ e d đồng dư m. Luỹ thừa nhanh bằng bình phương liên tiếp, còn độ an toàn dựa vào việc phân tích số lớn rất khó."),
    (181.6, "puzzle", "Câu đố: với p bằng ba, q bằng mười một và e bằng ba, khoá bí mật d bằng bao nhiêu?"),
]
