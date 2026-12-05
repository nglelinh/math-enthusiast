"""Lời dẫn tiếng Việt cho reel dirac_delta_limit.py (dirac-delta-limit_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Đây là một hình chuông có diện tích bằng một. Cho độ rộng epsilon nhỏ dần: chuông hẹp lại và cao vút lên, nhưng diện tích vẫn luôn bằng một. Giới hạn của nó không phải là một hàm số nào cả. Vậy xung Dirac là gì?"),
    (16.9, "sift", "Thay vì nhìn giá trị tại từng điểm, ta đo tác động của chuông lên một hàm thử phi trơn. Lấy tích phân của chuông nhân phi. Khi chuông hẹp lại, tích phân này tiến về đúng phi tại không. Chuông giống như một cái kim, chỉ đọc giá trị của phi ở một điểm."),
    (36.4, "subst", "Vì sao lại như vậy? Đổi biến x bằng epsilon nhân u. Chuông hẹp g epsilon trở thành chuông chuẩn g một, còn phi của x trở thành phi của epsilon u. Khi epsilon tiến về không, phi của epsilon u tiến về phi của không, đưa được ra ngoài tích phân. Phần còn lại là diện tích chuông, bằng một."),
    (57.9, "define", "Laurent Schwartz lấy chính kết quả này làm định nghĩa. Delta không phải là hàm, mà là một quy tắc: nhận vào hàm thử phi, trả ra phi tại không. Mọi hàm thông thường cũng là quy tắc kiểu này, qua tích phân của f nhân phi."),
    (74.8, "parts", "Còn đạo hàm? Với hàm trơn, tích phân từng phần cho tích phân của f phẩy nhân phi bằng trừ tích phân của f nhân phi phẩy. Số hạng biên bằng không vì phi tắt ở xa. Schwartz biến đẳng thức này thành định nghĩa: đạo hàm của T tác động lên phi bằng trừ T tác động lên phi phẩy. Vế phải luôn có nghĩa, nên mọi phân bố đều có đạo hàm."),
    (100.6, "heaviside", "Áp dụng cho hàm bậc thang H. Trừ tích phân từ không đến vô cùng của phi phẩy bằng trừ phi tại vô cùng cộng phi tại không, tức là phi tại không. Vậy đạo hàm của hàm bậc thang chính là delta. Trên hình: làm trơn bậc thang, đạo hàm của nó là một hình chuông. Bậc thang càng dốc, chuông càng nhọn."),
    (123.2, "absx", "Hàm trị tuyệt đối x có góc nhọn tại không. Đạo hàm của nó là hàm dấu, nhảy từ trừ một lên một. Đạo hàm lần nữa: bước nhảy cao hai, nên trị tuyệt đối x, đạo hàm hai lần, bằng hai delta. Xem ba đồ thị cùng sắc lại khi làm trơn ít dần."),
    (142.7, "green", "Hệ quả: hàm G bằng trừ một phần hai trị tuyệt đối x thoả trừ G hai phẩy bằng delta. Đây là hàm Green. Với nguồn f bất kỳ, chồng các bản sao của G đặt tại từng điểm, nhân với f tại đó. Tổng của chúng, tức tích chập G sao f, là nghiệm của trừ u hai phẩy bằng f."),
    (164.6, "fourier", "Biến đổi Fourier của chuông hẹp là một chuông rộng. Chuông càng hẹp, phổ càng phẳng. Trong giới hạn, biến đổi Fourier của delta là hằng số một: một xung tức thời chứa đều mọi tần số. Vì vậy tiếng nổ bóng bay dùng để đo tiếng vang của nhà hát."),
    (182.8, "danger", "Nhưng có phép toán bị cấm. Thử bình phương delta: tích phân của g epsilon bình phương bằng một chia hai căn pi epsilon, tiến ra vô cùng. Delta bình phương không có nghĩa. Phép toán tuyến tính thì an toàn, còn nhân hai phân bố kỳ dị thì không."),
    (200.6, "summary", "Tóm lại. Chuông diện tích một, hẹp dần, đọc giá trị phi tại không. Delta là quy tắc phi trỏ tới phi tại không. Đạo hàm được định nghĩa bằng tích phân từng phần, nên H phẩy bằng delta và trị tuyệt đối x, đạo hàm hai lần, bằng hai delta. Từ đó có hàm Green."),
    (219.9, "puzzle", "Câu đố: x nhân delta bằng gì? Gợi ý: cho nó tác động lên một hàm thử phi."),
]
