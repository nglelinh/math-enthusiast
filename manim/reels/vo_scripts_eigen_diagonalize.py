"""Lời dẫn tiếng Việt cho reel eigen_diagonalize.py (eigen-diagonalize_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Đây là ma trận A gồm hai, một, một, hai. Nhân A với từng vectơ trên đường tròn đơn vị, đường tròn bị kéo thành một hình elip. Hầu hết các vectơ vừa dài ra vừa bị xoay. Nhưng có hai hướng đặc biệt: vectơ nằm trên đó chỉ dài ra, không xoay chút nào. Đó là các vectơ riêng."),
    (21.0, "eq", "Viết thành phương trình: A nhân v bằng lambda nhân v. Chuyển sang một vế, ta được A trừ lambda I, nhân v, bằng không. Muốn có nghiệm v khác không, ma trận A trừ lambda I phải suy biến, tức là định thức của nó bằng không."),
    (38.1, "charpoly", "Tính định thức: hai trừ lambda, bình phương, trừ một. Đây là hiệu hai bình phương, nên tách thành hai trừ lambda trừ một, nhân hai trừ lambda cộng một. Hai nghiệm là lambda bằng một và lambda bằng ba. Đó là hai hệ số co giãn."),
    (55.0, "vectors", "Với lambda bằng ba, giải A trừ ba I nhân v bằng không, ta được x bằng y, vectơ riêng là một, một. Với lambda bằng một, ta được x bằng trừ y, vectơ riêng là trừ một, một. Xem phép biến đổi: vectơ vàng dài gấp ba, vectơ xanh giữ nguyên, cả hai không đổi hướng."),
    (75.2, "diag", "Ghép hai phương trình lại. Đặt P là ma trận có hai cột là hai vectơ riêng, D là ma trận đường chéo ba và một. Hai đẳng thức A v một bằng ba v một và A v hai bằng v hai gộp thành A P bằng P D. Nhân bên phải với P nghịch đảo: A bằng P D P nghịch đảo. Đó là chéo hoá."),
    (99.7, "geom", "Ý nghĩa hình học: đọc từ phải sang trái. Khi chuẩn hoá các cột, P là một phép xoay bốn mươi lăm độ. P nghịch đảo xoay lưới để các vectơ riêng nằm trên hai trục. D kéo giãn gấp ba theo trục ngang, giữ nguyên trục dọc. Rồi P xoay trở lại. Ba bước đơn giản ghép thành phép biến đổi ban đầu."),
    (122.2, "power", "Lợi ích lớn nhất là tính luỹ thừa. A bình bằng P D P nghịch đảo nhân P D P nghịch đảo. Ở giữa, P nghịch đảo nhân P bằng ma trận đơn vị, nên chúng triệt tiêu. Còn lại P D bình P nghịch đảo. Tổng quát, A mũ n bằng P D mũ n P nghịch đảo, và D mũ n chỉ cần luỹ thừa từng số trên đường chéo."),
    (147.4, "iterate", "Nhân A liên tục vào một vectơ bất kỳ. Thành phần theo hướng lambda bằng ba lớn gấp ba mỗi bước, còn thành phần kia đứng yên. Sau vài bước, vectơ gần như nằm trên hướng một, một. Đây là phương pháp luỹ thừa, cách máy tính tìm vectơ riêng lớn nhất."),
    (165.9, "fib", "Áp dụng cho dãy Fibonacci. Cặp số kế tiếp được tạo ra bằng ma trận một, một, một, không. Phương trình đặc trưng là lambda bình trừ lambda trừ một bằng không, nghiệm là phi và psi. Chéo hoá cho công thức Binet: F n bằng phi mũ n trừ psi mũ n, chia căn năm. Các điểm Fibonacci bám dần vào đường thẳng có hệ số góc phi."),
    (190.1, "rnn", "Trong mạng hồi quy, cùng một ma trận được nhân lặp đi lặp lại. Nếu giá trị riêng lớn nhất lớn hơn một, độ dài tín hiệu tăng theo hàm mũ và bùng nổ. Nếu nhỏ hơn một, tín hiệu tắt dần về không. Trên thang logarit, cả hai là những đường thẳng, độ dốc chính là log của giá trị riêng."),
    (212.0, "summary", "Tóm lại. A v bằng lambda v. Định thức của A trừ lambda I bằng không cho các giá trị riêng. Ghép vectơ riêng thành P thì A bằng P D P nghịch đảo. Khi đó A mũ n bằng P D mũ n P nghịch đảo, và giá trị riêng lớn nhất quyết định dáng điệu lâu dài."),
    (232.3, "puzzle", "Câu đố: tìm các giá trị riêng của ma trận bốn, một, hai, ba. Gợi ý: tổng hai giá trị riêng bằng tổng đường chéo, tích bằng định thức."),
]
