"""Lời dẫn tiếng Việt cho reel fractal_uncertainty.py (fractal-uncertainty-cantor_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Bắt đầu từ đoạn không một. Bỏ một phần ba ở giữa, rồi lặp lại với mỗi đoạn còn lại. Sau n bước, còn hai mũ n đoạn nhỏ, tổng độ dài là hai phần ba mũ n, tiến về không. Nhưng tập Cantor vẫn trải khắp đoạn. Phóng to vào bất kỳ chỗ nào, ta luôn thấy một lỗ trống chiếm một tỉ lệ cố định. Tính chất có lỗ ở mọi thang đo này gọi là tính xốp."),
    (27.9, "classic", "Nguyên lý bất định cổ điển nói: một hàm không thể vừa hẹp trong không gian vừa hẹp trong tần số. Bóp hẹp hình chuông bên trái, thì biến đổi Fourier của nó ở bên phải phình rộng ra. Tích hai độ rộng không bao giờ nhỏ hơn một hằng số. Câu hỏi của bài này: nếu thay khoảng hẹp bằng một tập fractal đầy lỗ thì sao?"),
    (51.7, "discrete", "Thử với chín điểm. Tập Cantor thế hệ hai gồm bốn điểm: không, hai, sáu và tám. Đặt một vectơ có biên độ một nửa trên bốn điểm đó. Tính biến đổi Fourier rời rạc. Năng lượng của nó rải ra khắp chín tần số. Phần rơi lại đúng trên bốn điểm Cantor chỉ khoảng sáu mươi hai phần trăm. Phần còn lại tràn vào các lỗ."),
    (75.3, "scaling", "Bây giờ tăng số điểm: ba mũ n điểm, giữ lại hai mũ n điểm Cantor. Ta đo phần năng lượng lớn nhất có thể giữ lại trên tập Cantor ở cả hai phía, tức là chuẩn của toán tử cắt, biến đổi Fourier, rồi cắt. Chuẩn này giảm đều khi n tăng, như một luỹ thừa âm của N. Đó là nguyên lý bất định fractal: một hàm không thể cùng lúc sống trên một tập xốp và có biến đổi Fourier sống trên một tập xốp. Bourgain và Dyatlov chứng minh điều này cho mọi tập xốp một chiều."),
    (110.1, "trapped", "Vì sao nhà vật lý quan tâm? Ba cái đĩa phản xạ tạo thành một bàn bi-a mở. Phần lớn các tia bật vài lần rồi thoát ra ngoài. Nhưng có những tia bị giam rất lâu. Vẽ số lần bật theo góc bắn, ta thấy các đỉnh xếp thành một cấu trúc fractal. Tập các quỹ đạo bị giam mãi là một tập Cantor, và nó xốp."),
    (134.0, "spread", "Trên một mặt hỗn loạn compact, các sóng năng lượng cao trông như những gợn ngẫu nhiên. Dyatlov và Jin dùng nguyên lý bất định fractal để chứng minh: sóng không thể trốn khỏi bất kỳ miền mở nào. Cho một đĩa nhỏ chạy khắp nơi. Con số bên dưới là khối lượng trong đĩa chia cho diện tích của đĩa. Nó dao động, nhưng không bao giờ tụt về gần không: đĩa nào cũng giữ lại một phần khối lượng."),
    (162.2, "lines", "Lên nhiều chiều thì phát biểu ngây thơ bị phá vỡ bởi đường thẳng. Một hàm sống trên một đường thẳng có biến đổi Fourier sống trên đường vuông góc. Xoay đường này, đường kia xoay theo. Một tập chứa đường thẳng có thể tránh được nguyên lý bất định. Năm hai không hai ba, Alex Cohen chứng minh: nếu tập xốp theo mọi đường thẳng, thì nguyên lý bất định fractal vẫn đúng trong mọi chiều."),
    (189.1, "summary", "Tóm lại. Tập Cantor có lỗ ở mọi thang đo. Hàm và biến đổi Fourier của nó không thể cùng sống trên tập xốp. Tập bị giam giữ của hệ hỗn loạn là fractal xốp. Vì vậy sóng năng lượng cao không thể trốn khỏi bất kỳ miền nào."),
    (206.6, "puzzle", "Câu đố: với hai mươi bảy điểm, tập Cantor có tám điểm. Đặt vectơ đều có chuẩn một trên tám điểm đó. Năng lượng của hệ số Fourier tại tần số không là bao nhiêu?"),
]
