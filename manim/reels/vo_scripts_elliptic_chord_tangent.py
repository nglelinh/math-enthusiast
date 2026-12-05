"""Lời dẫn tiếng Việt cho reel elliptic_chord_tangent.py (elliptic-chord-tangent_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Đây là đường cong y bình bằng x lập phương cộng mười bảy. Trên nó có vài điểm nguyên: trừ hai, ba; trừ một, bốn; hai, năm; bốn, chín; tám, hai mươi ba. Từ hai điểm đã biết, liệu ta có tự tạo ra điểm mới không?"),
    (16.3, "chord", "Kẻ đường thẳng qua hai điểm trừ hai, ba và trừ một, bốn. Một đường thẳng cắt đường cong bậc ba tại đúng ba điểm. Điểm thứ ba hiện ra ở bốn, chín. Lấy đối xứng qua trục hoành, ta được điểm bốn, trừ chín. Người ta gọi điểm này là P cộng Q."),
    (35.2, "subst", "Giờ tính cho chắc. Đường thẳng qua hai điểm có hệ số góc bằng một, phương trình là y bằng x cộng năm. Thay vào đường cong: x cộng năm, tất cả bình phương, bằng x lập phương cộng mười bảy. Chuyển hết sang một vế, ta được x lập phương trừ x bình trừ mười x trừ tám bằng không."),
    (56.6, "vieta", "Không cần giải phương trình bậc ba. Theo Viète, tổng ba nghiệm bằng hệ số góc bình phương, ở đây là một. Hai nghiệm đã biết là trừ hai và trừ một. Vậy nghiệm thứ ba là một trừ trừ hai trừ trừ một, bằng bốn. Công thức chung: x ba bằng m bình trừ x một trừ x hai."),
    (77.6, "factor", "Kiểm tra bằng cách phân tích: x lập phương trừ x bình trừ mười x trừ tám bằng x cộng hai, nhân x cộng một, nhân x trừ bốn. Ba nghiệm đúng là ba giao điểm."),
    (90.8, "curve2", "Bài học dùng đường cong y bình bằng x lập phương trừ hai, với điểm P bằng ba, năm. Chỉ có một điểm thì kẻ đường thẳng qua đâu? Ta dùng tiếp tuyến tại P."),
    (103.3, "tangent", "Lấy đạo hàm ẩn: hai y nhân y phẩy bằng ba x bình. Tại ba, năm, hệ số góc bằng hai mươi bảy phần mười. Tiếp tuyến chạm đường cong tại P, nên x bằng ba là nghiệm kép. Viète cho x mới bằng m bình trừ hai lần ba, tức là một trăm hai mươi chín phần một trăm."),
    (123.9, "double", "Thay vào tiếp tuyến, y bằng ba trăm tám mươi ba phần nghìn. Đổi dấu, ta được hai P. Kiểm tra: một trăm hai mươi chín phần trăm, lập phương, trừ hai, đúng bằng ba trăm tám mươi ba phần nghìn, bình phương."),
    (139.5, "heights", "Cứ cộng thêm P, ta được ba P, bốn P, năm P. Toạ độ vẫn hữu tỉ, nhưng số chữ số ở mẫu tăng rất nhanh, gần như theo bình phương của n. Điểm hữu tỉ có thể vô hạn, nhưng ngày càng khó viết ra."),
    (156.0, "mordell", "Mordell chứng minh năm một chín hai hai: mọi điểm hữu tỉ đều sinh ra từ một số hữu hạn điểm bằng phép cộng này. Số điểm độc lập cần dùng gọi là hạng. Với y bình bằng x lập phương trừ hai, hạng bằng một: mọi điểm hữu tỉ đều có dạng n lần P."),
    (175.9, "modp", "Tìm hạng rất khó. Birch và Swinnerton-Dyer làm một việc dễ hơn: đếm điểm của đường cong theo modulo p. Đây là các điểm modulo hai mươi ba, nằm trên một lưới hữu hạn. Đếm được bao nhiêu thì ghi lại."),
    (190.7, "bsd", "Họ nhân dồn tỉ số N p chia p qua rất nhiều số nguyên tố. Với đường cong hạng một, tích này lớn dần. Với y bình bằng x lập phương cộng một, hạng không, tích này gần như đứng yên. Giả thuyết BSD nói rằng tốc độ lớn lên này cho biết chính xác hạng của đường cong."),
    (211.6, "summary", "Tóm lại. Đường thẳng qua hai điểm hữu tỉ cắt đường cong tại điểm hữu tỉ thứ ba. Viète cho x ba bằng m bình trừ x một trừ x hai. Tiếp tuyến dùng cho trường hợp hai điểm trùng nhau. Đếm điểm modulo p là cách đoán hạng."),
    (228.5, "puzzle", "Câu đố: trên y bình bằng x lập phương cộng mười bảy, cộng hai điểm hai, năm và bốn, chín. Bạn được điểm nào? Gợi ý: hệ số góc bằng hai."),
]
