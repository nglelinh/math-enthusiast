"""Lời dẫn tiếng Việt cho reel least_squares_normal_eq.py (least-squares-normal-eq_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Bốn điểm dữ liệu: không không một, một hai, hai hai, ba bốn. Không đường thẳng nào đi qua cả bốn điểm. Ta tìm đường thẳng gần nhất, theo nghĩa tổng bình phương các sai lệch theo chiều dọc nhỏ nhất. Mỗi sai lệch là cạnh của một hình vuông, và ta muốn tổng diện tích các hình vuông nhỏ nhất. Hãy xoay và dịch đường thẳng, xem tổng diện tích thay đổi."),
    (25.5, "matrix", "Viết dưới dạng ma trận. Đường thẳng y bằng c cộng m x. Mỗi điểm cho một phương trình: c cộng m nhân x bằng y. Bốn phương trình, hai ẩn: A x bằng b. Hệ này vô nghiệm, vì vectơ b không nằm trong không gian sinh bởi các cột của A. Nên ta tìm x làm cho A x gần b nhất."),
    (48.0, "expand", "Phép biến đổi thứ nhất: viết bình phương độ dài thành tích vô hướng, rồi khai triển. Chuẩn bình phương của A x trừ b bằng, A x trừ b chuyển vị nhân A x trừ b. Khai triển ra x chuyển vị A chuyển vị A x, trừ hai b chuyển vị A x, cộng b chuyển vị b."),
    (69.2, "gradient", "Phép biến đổi thứ hai: lấy gradient và cho bằng không. Gradient của số hạng thứ nhất là hai A chuyển vị A x. Của số hạng thứ hai là trừ hai A chuyển vị b. Số hạng cuối là hằng số. Đặt bằng không và chia hai: A chuyển vị A x bằng A chuyển vị b. Đây là phương trình chuẩn."),
    (91.4, "solve", "Áp dụng cho bài toán của ta. A chuyển vị A bằng ma trận bốn, sáu, sáu, mười bốn. A chuyển vị b bằng chín và mười tám. Hai phương trình: bốn c cộng sáu m bằng chín, và sáu c cộng mười bốn m bằng mười tám. Giải ra: m bằng không phẩy chín, c bằng không phẩy chín. Đường thẳng tốt nhất là y bằng không phẩy chín cộng không phẩy chín x."),
    (117.6, "geometry", "Ý nghĩa hình học. Các cột của A sinh ra một mặt phẳng. Vectơ b nằm ngoài mặt phẳng đó. A x chấm là hình chiếu vuông góc của b lên mặt phẳng. Phần dư r bằng b trừ A x chấm vuông góc với mọi cột của A, nghĩa là A chuyển vị nhân r bằng không. Đó chính là phương trình chuẩn viết lại."),
    (140.8, "verify", "Kiểm tra. Giá trị trên đường thẳng là không phẩy chín, một phẩy tám, hai phẩy bảy, ba phẩy sáu. Phần dư là không phẩy một, không phẩy hai, trừ không phẩy bảy, không phẩy bốn. Tổng các phần dư bằng không, và tổng x nhân phần dư cũng bằng không: phần dư vuông góc với hai cột. Tổng bình phương là không phẩy bảy mươi."),
    (164.0, "poly", "Cùng phương trình chuẩn dùng cho mọi mô hình tuyến tính theo hệ số. Thêm cột x bình phương, ta khớp được parabol: y bằng một phẩy mười lăm, cộng không phẩy mười lăm x, cộng không phẩy hai mươi lăm x bình phương. Tổng bình phương sai lệch giảm còn không phẩy bốn lăm. Thêm cột thì sai lệch không bao giờ tăng."),
    (186.6, "summary", "Tóm lại. Bình phương khoảng cách khai triển được, gradient bằng không cho A chuyển vị A x bằng A chuyển vị b. Về hình học, đó là hình chiếu vuông góc lên không gian cột của A. Đó là nền tảng của hồi quy tuyến tính."),
    (202.8, "puzzle", "Câu đố: ba điểm không một, một một, hai bốn. Tìm đường thẳng bình phương tối thiểu."),
]
