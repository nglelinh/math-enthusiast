"""Lời dẫn tiếng Việt cho reel prime_gaps_factorial.py (prime-gaps-factorial_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Nhìn các số nguyên tố đầu tiên, khoảng cách giữa hai số liền nhau lúc rộng, lúc hẹp. Từ hai mươi ba đến hai mươi chín có năm hợp số liên tiếp, là hai mươi bốn đến hai mươi tám. Câu hỏi: khoảng trống có thể dài tuỳ ý không? Có, và chỉ cần một phép biến đổi."),
    (20.5, "factor", "Lấy bảy giai thừa, bằng năm nghìn không trăm bốn mươi. Xét các số từ năm nghìn không trăm bốn mươi hai đến năm nghìn không trăm bốn mươi bảy. Mỗi số có dạng bảy giai thừa cộng k. Vì k chia hết bảy giai thừa, ta đặt k ra ngoài: k nhân, mở ngoặc, bảy giai thừa chia k, cộng một. Ví dụ k bằng ba: năm nghìn không trăm bốn mươi ba bằng ba nhân một nghìn sáu trăm tám mươi mốt."),
    (49.7, "row", "Làm lần lượt cho k bằng hai, ba, bốn, năm, sáu, bảy. Mỗi số đều là tích của k với một số lớn hơn một, nên không số nào là nguyên tố. Sáu hợp số liên tiếp."),
    (63.2, "general", "Với n bất kỳ, các số n giai thừa cộng hai, cộng ba, đến cộng n đều là hợp số. Đó là n trừ một số liên tiếp. Chọn n lớn bao nhiêu cũng được, nên khoảng trống giữa hai số nguyên tố có thể dài tuỳ ý."),
    (80.4, "real", "Trong thực tế khoảng trống nhỏ hơn nhiều. Biểu đồ này cho biết khoảng cách từ mỗi số nguyên tố đến số nguyên tố kế tiếp. Kỷ lục lần lượt là sáu sau hai mươi ba, tám sau tám mươi chín, mười bốn sau một trăm mười ba."),
    (97.6, "waste", "So sánh: để có sáu hợp số liên tiếp, giai thừa cho ta số năm nghìn không trăm bốn mươi hai, còn thực tế đã có từ hai mươi bốn. Để có mười hai hợp số, giai thừa cho ta hơn bốn mươi triệu, còn thực tế chỉ cần một trăm mười bốn. Giai thừa rất lãng phí, nhưng nó chứng minh được rằng có tồn tại."),
    (121.2, "primorial", "Có thể tiết kiệm hơn. Thay giai thừa bằng tích các số nguyên tố không vượt quá n. Với n bằng bảy, tích là hai trăm mười. Các số từ hai trăm mười hai đến hai trăm mười bảy đều là hợp số, vì mỗi số chung một ước nguyên tố với hai trăm mười."),
    (140.7, "bertrand", "Ngược lại, khoảng trống không thể lớn quá nhanh. Bertrand chứng minh rằng giữa n và hai n luôn có một số nguyên tố. Nhìn chung, khoảng cách trung bình gần bằng lôgarit tự nhiên của n. Còn khoảng cách bằng hai thì có vô hạn lần không, đó vẫn là bài toán mở."),
    (159.9, "summary", "Tóm lại. Số n giai thừa cộng k bằng k nhân một số lớn hơn một, nên là hợp số. Do đó có n trừ một hợp số liên tiếp, và khoảng trống giữa các số nguyên tố lớn tuỳ ý. Cách làm này chỉ chứng minh sự tồn tại, không cho khoảng trống nhỏ nhất."),
    (179.2, "puzzle", "Câu đố: bắt đầu từ năm giai thừa cộng hai, hãy viết bốn hợp số liên tiếp và phân tích từng số."),
]
