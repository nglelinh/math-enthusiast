"""Lời dẫn tiếng Việt cho reel equality_fingerprint.py (equality-fingerprint-yao_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Alice có một chuỗi một trăm bit, Bob cũng có một chuỗi một trăm bit. Họ ở hai nơi khác nhau và muốn biết hai chuỗi có giống nhau không. Cách đơn giản nhất: Alice gửi cả một trăm bit sang cho Bob so sánh. Yao hỏi: có cách nào gửi ít bit hơn không? Ở đây, bit truyền đi chính là tài nguyên ta cần tiết kiệm."),
    (23.9, "det", "Nếu không dùng ngẫu nhiên thì không có cách nào tốt hơn. Viết bảng kết quả: hàng là chuỗi của Alice, cột là chuỗi của Bob, ô bằng một khi hai chuỗi bằng nhau. Với chuỗi ba bit, đó là ma trận đơn vị tám nhân tám, chỉ có đường chéo sáng. Ma trận này có hạng đầy đủ, và lập luận về hạng cho thấy mọi giao thức tất định phải gửi ít nhất n bit."),
    (50.7, "finger", "Nhưng nếu được tung đồng xu thì khác. Alice chọn ngẫu nhiên một số nguyên tố p nhỏ hơn mười nghìn, coi chuỗi của mình là một số nguyên x, và gửi cho Bob hai số: p và x mod p. Mỗi số chỉ cần mười bốn bit, tổng cộng hai mươi tám bit. Bob tính y mod p và so sánh. Nếu khác nhau, chắc chắn hai chuỗi khác nhau. Nếu bằng nhau, Bob trả lời là bằng nhau."),
    (78.6, "trials", "Thử với hai chuỗi chỉ khác nhau đúng một bit. Mỗi lần thử, Alice chọn một số nguyên tố mới. Hai dấu vân tay x mod p và y mod p gần như luôn khác nhau, nên Bob phát hiện ngay. Mười hai lần thử, mười hai lần phát hiện đúng."),
    (96.8, "error", "Khi nào thì sai? Chỉ khi p chia hết hiệu x trừ y. Hiệu này nhỏ hơn hai mũ một trăm, nên có không quá hai mươi mốt ước nguyên tố khác nhau, vì tích của hai mươi hai số nguyên tố nhỏ nhất đã vượt hai mũ một trăm. Trong một nghìn hai trăm hai mươi chín số nguyên tố nhỏ hơn mười nghìn, nhiều nhất hai mươi mốt số là xấu. Xác suất sai không quá một phẩy bảy phần trăm. Lặp lại ba lần độc lập, xác suất sai còn chưa tới năm phần một triệu."),
    (131.0, "yao", "Để chứng minh cận dưới cho thuật toán ngẫu nhiên, Yao đưa ra nguyên lý minimax. Thuật toán ngẫu nhiên tốt nhất trên đầu vào tệ nhất cũng tốn như thuật toán tất định tốt nhất trên phân phối đầu vào tệ nhất. Nhờ đó, muốn chứng minh thuật toán ngẫu nhiên phải tốn kém, ta chỉ cần tìm một phân phối đầu vào làm khó mọi thuật toán tất định."),
    (155.8, "summary", "Tóm lại. Tất định thì phải gửi n bit. Dùng dấu vân tay modulo một số nguyên tố ngẫu nhiên, chỉ cần khoảng hai mươi tám bit cho một trăm bit, với xác suất sai dưới hai phần trăm. Và nguyên lý minimax của Yao là công cụ chính để chứng minh các cận dưới."),
    (175.4, "puzzle", "Câu đố: nếu Alice chọn số nguyên tố nhỏ hơn một triệu thay vì mười nghìn, thì cần gửi bao nhiêu bit, và xác suất sai thay đổi thế nào?"),
]
