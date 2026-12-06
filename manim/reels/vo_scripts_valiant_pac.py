"""Lời dẫn tiếng Việt cho reel valiant_pac.py (pac-learning-threshold_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Có một ngưỡng bí mật t sao trên đoạn từ không đến một. Điểm nào lớn hơn hoặc bằng ngưỡng có nhãn dương, điểm nhỏ hơn có nhãn âm. Ta chỉ thấy các điểm ngẫu nhiên và nhãn của chúng. Thuật toán rất đơn giản: lấy điểm dương nhỏ nhất làm ngưỡng ước lượng. Ngưỡng này luôn lệch về bên phải, và vùng lệch chính là vùng ta đoán sai."),
    (24.5, "pac", "Valiant, năm một chín tám bốn, định nghĩa thế nào là học được. Một thuật toán học PAC nếu với mọi sai số epsilon và độ tin cậy delta, nó dùng một số mẫu hợp lý và cho giả thuyết có sai số không quá epsilon, với xác suất ít nhất một trừ delta. PAC nghĩa là xấp xỉ đúng với xác suất cao."),
    (47.0, "calc", "Ta tính được số mẫu. Giả thuyết sai quá epsilon chỉ khi không có mẫu nào rơi vào đoạn dài epsilon ngay sau ngưỡng thật. Xác suất đó là một trừ epsilon, mũ m. Mà một trừ epsilon nhỏ hơn hoặc bằng e mũ trừ epsilon, nên xác suất này không quá e mũ trừ epsilon m. Cho nó nhỏ hơn delta, ta được m lớn hơn hoặc bằng một chia epsilon, nhân logarit của một chia delta."),
    (74.2, "sim", "Hãy kiểm tra bằng mô phỏng, với epsilon bằng không phẩy không năm. Năm mẫu: thất bại bảy mươi bảy phần trăm. Hai mươi mẫu: ba mươi sáu phần trăm. Sáu mươi mẫu: khoảng bốn phần trăm, đúng như tính toán. Hai trăm mẫu: gần như không bao giờ thất bại. Số liệu mô phỏng bám sát công thức."),
    (95.1, "table", "Số mẫu cần thiết tăng tuyến tính theo một chia epsilon, nhưng chỉ tăng theo logarit của một chia delta. Epsilon không phẩy một, delta không phẩy không năm cần ba mươi mẫu. Epsilon không phẩy không năm cần sáu mươi. Epsilon không phẩy không một cần ba trăm. Muốn delta nhỏ như một phần nghìn chỉ cần một trăm ba chín mẫu."),
    (117.3, "free", "Điều đẹp là kết quả không phụ thuộc phân phối của dữ liệu. Nếu các điểm lấy theo mật độ ba x bình phương, dồn về bên phải, thì sai số đo bằng khối lượng xác suất của vùng lệch, và xác suất thất bại vẫn khoảng năm phần trăm ở sáu mươi mẫu. Miễn là mẫu huấn luyện và dữ liệu kiểm tra cùng một phân phối."),
    (141.2, "valiant", "Đó là nền tảng của lý thuyết học tính toán. Học là một bài toán độ phức tạp: cần số mẫu đa thức và thời gian đa thức. Một số lớp, như ngưỡng hay hội của các biến Boolean, học được dễ dàng. Còn những lớp khác, nếu học được thì sẽ phá được mật mã, nên được tin là khó."),
    (162.7, "summary", "Tóm lại. PAC là xấp xỉ đúng với xác suất cao. Với ngưỡng, số mẫu là một chia epsilon nhân logarit một chia delta. Kết quả đúng với mọi phân phối. Và học là bài toán độ phức tạp, không chỉ thống kê."),
    (177.6, "puzzle", "Câu đố: epsilon bằng không phẩy một, delta bằng không phẩy không một, cần ít nhất bao nhiêu mẫu để học ngưỡng?"),
]
