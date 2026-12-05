"""Lời dẫn tiếng Việt cho reel geometric_series_shift.py (geometric-series-shift_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Lấy một hình vuông diện tích một. Tô một nửa, rồi một nửa phần còn lại, rồi lại một nửa phần còn lại. Cộng vô hạn mảnh: một phần hai cộng một phần tư cộng một phần tám, mãi mãi. Hình vuông được lấp gần kín, nên tổng bằng một. Vô hạn số hạng, nhưng tổng hữu hạn."),
    (20.5, "shift", "Giờ làm tổng quát bằng một mẹo dịch chuyển. Gọi S n là một cộng r cộng r bình, cho đến r mũ n. Nhân cả hai vế với r: mọi số hạng dịch sang phải một ô. Đặt hai dòng thẳng hàng rồi trừ đi. Các số hạng ở giữa triệt tiêu từng cặp, chỉ còn số hạng đầu là một và số hạng cuối là r mũ n cộng một."),
    (45.7, "formula", "Vậy S n nhân một trừ r bằng một trừ r mũ n cộng một. Chia cho một trừ r, ta được công thức tổng hữu hạn. Nếu giá trị tuyệt đối của r nhỏ hơn một, r mũ n cộng một tiến về không khi n tăng. Tổng vô hạn bằng một chia một trừ r. Với r bằng một phần hai, tổng bằng hai."),
    (69.5, "partial", "Xem các tổng riêng chạy theo n. Với r bằng một phần hai, tổng tiến nhanh về hai. Với r bằng trừ một phần hai, tổng nhảy qua lại quanh hai phần ba rồi hội tụ. Với r bằng không phẩy chín, tổng tiến chậm về mười. Còn r bằng một phẩy một thì tổng tăng mãi, không có giới hạn."),
    (91.0, "trap", "Cái bẫy: áp dụng mẹo dịch chuyển cho r bằng hai. S bằng một cộng hai cộng bốn cộng tám, mãi mãi. Hai S trừ S cho S bằng trừ một. Tổng các số dương lại bằng số âm? Sai ở chỗ S không phải là một số hữu hạn, nên không được trừ. Mẹo này chỉ đúng khi chuỗi hội tụ. Còn tổng hữu hạn thì luôn đúng: một cộng hai cộng đến năm trăm mười hai bằng hai mũ mười trừ một, tức một nghìn không trăm hai mươi ba. Đó chính là số tiền đã mất trong chiến lược cược gấp đôi."),
    (127.2, "decimal", "Một ứng dụng quen thuộc: không phẩy chín chín chín, lặp mãi. Đây là chín phần mười cộng chín phần trăm cộng chín phần nghìn, một chuỗi cấp số nhân với công bội một phần mười. Theo công thức, tổng bằng chín phần mười chia chín phần mười, đúng bằng một. Không phải gần bằng một, mà bằng đúng một."),
    (148.4, "zeno", "Nghịch lý Zeno: để chạy tới đích, bạn phải chạy nửa đường, rồi nửa đoạn còn lại, mãi mãi. Vô hạn bước, vậy làm sao tới nơi? Nếu chạy đều, thời gian cho các bước cũng là một chuỗi cấp số nhân: một phần hai, một phần tư, một phần tám giây. Tổng thời gian là một giây. Vô hạn bước gói gọn trong thời gian hữu hạn."),
    (172.3, "harmonic", "Nhưng số hạng tiến về không chưa đủ để chuỗi hội tụ. Chuỗi điều hoà một cộng một phần hai cộng một phần ba, cứ thế. Gom thành nhóm: một phần ba cộng một phần tư lớn hơn một phần hai. Bốn số hạng tiếp theo cũng lớn hơn một phần hai. Mỗi nhóm thêm ít nhất một phần hai, nên tổng vượt mọi giới hạn, dù tăng rất chậm, cỡ logarit của n."),
    (198.2, "basel", "Còn chuỗi các nghịch đảo bình phương thì hội tụ. Mỗi số hạng một chia n bình nhỏ hơn một chia n trừ một nhân n, bằng một chia n trừ một trừ một chia n. Tổng này lồng nhau triệt tiêu, nên bị chặn bởi hai. Euler tìm ra giá trị đúng: pi bình chia sáu, khoảng một phẩy sáu bốn năm."),
    (220.4, "summary", "Tóm lại. Nhân với r để dịch chuyển, trừ đi để triệt tiêu: tổng hữu hạn bằng một trừ r mũ n cộng một, chia một trừ r. Khi trị tuyệt đối của r nhỏ hơn một, tổng vô hạn bằng một chia một trừ r. Chỉ được biến đổi tổng vô hạn khi đã biết nó hội tụ."),
    (240.6, "puzzle", "Câu đố: số thập phân không phẩy một hai một hai, lặp mãi, bằng phân số nào? Gợi ý: công bội là một phần trăm."),
]
