"""Lời dẫn tiếng Việt cho reel pell_powers_sqrt2.py (pell-powers-sqrt2_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Đây là đường hyperbol x bình trừ hai y bình bằng một. Trên tập số thực, nó có vô số điểm. Nhưng nếu chỉ lấy các điểm có toạ độ nguyên, thì những điểm nào nằm đúng trên đường này?"),
    (13.9, "search", "Thử dò từng y. Với mỗi y, tính hai y bình cộng một, rồi xem đó có phải số chính phương không. y bằng một cho ba, không được. y bằng hai cho chín, là ba bình phương. Ta có nghiệm ba, hai. Dò tiếp thì phải đến y bằng mười hai mới có nghiệm tiếp theo: mười bảy, mười hai."),
    (35.3, "approx", "Để ý tỉ số x chia y. Ba phần hai bằng một phẩy năm. Mười bảy phần mười hai bằng một phẩy bốn một sáu bảy. Chín mươi chín phần bảy mươi là một phẩy bốn một bốn hai chín. Các phân số này tiến rất nhanh về căn hai."),
    (53.1, "factor", "Phép biến đổi đầu tiên: tách vế trái thành tích. x bình trừ hai y bình bằng x cộng y căn hai, nhân x trừ y căn hai. Mỗi nghiệm giờ là một số dạng x cộng y căn hai mà nhân với số liên hợp của nó thì ra một."),
    (71.2, "square", "Giờ bình phương ba cộng hai căn hai. Ba bình cho chín. Hai lần ba nhân hai căn hai cho mười hai căn hai. Hai căn hai bình phương cho tám. Gom phần nguyên: chín cộng tám là mười bảy. Ta được mười bảy cộng mười hai căn hai, đúng nghiệm thứ hai."),
    (89.8, "check", "Kiểm tra lại. Mười bảy bình là hai trăm tám mươi chín. Hai nhân mười hai bình là hai trăm tám mươi tám. Hiệu bằng một."),
    (100.7, "why", "Vì sao luôn ra một? Số liên hợp cũng được bình phương, nên tích của mười bảy cộng mười hai căn hai với mười bảy trừ mười hai căn hai, bằng bình phương của tích ba cộng hai căn hai nhân ba trừ hai căn hai. Tích trong ngoặc bằng một, và một bình phương vẫn là một."),
    (121.2, "compose", "Brahmagupta viết điều này thành một đồng nhất thức từ năm sáu trăm hai mươi tám. Lấy hai nghiệm, ghép chúng lại theo công thức này, ta luôn được một nghiệm mới. Ghép ba, hai với chính nó được mười bảy, mười hai. Ghép tiếp với ba, hai được chín mươi chín, bảy mươi."),
    (140.4, "hop", "Viết gọn, mỗi bước là một phép biến đổi tuyến tính: x mới bằng ba x cộng bốn y, y mới bằng hai x cộng ba y. Điểm nhảy dọc theo hyperbol, mỗi lần xa hơn khoảng năm phẩy tám ba lần. Từ một, không đến ba, hai, rồi mười bảy, mười hai, rồi chín mươi chín, bảy mươi, rồi năm trăm bảy mươi bảy, bốn trăm lẻ tám."),
    (164.6, "growth", "Vì mỗi bước nhân khoảng năm phẩy tám ba, số chữ số tăng đều, cứ khoảng bốn bước lại thêm ba chữ số. Đường thẳng này cho thấy nghiệm tăng theo cấp số nhân."),
    (177.1, "d61", "Nghiệm đầu tiên có thể rất lớn. Với d bằng sáu mươi, nghiệm nhỏ nhất là ba mươi mốt, bốn. Chỉ tăng d thêm một, thành sáu mươi mốt, nghiệm nhỏ nhất đã có x mười chữ số và y chín chữ số."),
    (192.7, "cattle", "Bài toán đàn bò của Archimedes dẫn đến phương trình Pell với d bằng bốn triệu bảy trăm hai mươi chín nghìn bốn trăm chín mươi tư. Đàn bò nhỏ nhất thoả mãn mọi điều kiện có tổng số con là một số dài hai trăm lẻ sáu nghìn năm trăm bốn mươi lăm chữ số."),
    (212.5, "summary", "Tóm lại. Tách x bình trừ d y bình thành tích hai số liên hợp. Nhân các nghiệm với nhau thì được nghiệm mới. Mọi nghiệm dương là luỹ thừa của nghiệm nhỏ nhất."),
    (224.5, "puzzle", "Câu đố: nhân chín mươi chín cộng bảy mươi căn hai với ba cộng hai căn hai. Bạn được nghiệm nào? Kiểm tra xem x bình trừ hai y bình có đúng bằng một không, rồi để lại kết quả ở phần bình luận."),
]
