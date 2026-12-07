"""Lời dẫn tiếng Việt cho reel legendre_duality.py (legendre-transform-duality_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Một đường cong lồi có thể mô tả theo hai cách. Cách thứ nhất: liệt kê các điểm của nó, tức là cho y theo x. Cách thứ hai: liệt kê các đường tiếp tuyến của nó, mỗi tiếp tuyến xác định bởi hệ số góc và giao điểm với trục tung. Phép biến đổi Legendre chuyển từ cách thứ nhất sang cách thứ hai. Đây là một trong những phép đối ngẫu đơn giản và hữu ích nhất của toán học."),
    (28.5, "sweep", "Lấy f bằng cosin hyperbolic của x. Với mỗi hệ số góc p, ta tìm tiếp tuyến của đồ thị có hệ số góc đúng bằng p. Tiếp tuyến cắt trục tung tại điểm trừ f sao của p. Cho p chạy từ trừ ba phẩy sáu đến ba phẩy sáu, tiếp tuyến lăn dọc theo đường cong, và điểm bên dưới vẽ ra đồ thị của f sao. Công thức là f sao của p bằng giá trị lớn nhất của p nhân x trừ f của x."),
    (59.4, "involution", "Làm lại phép biến đổi với f sao, ta được gì? Chính f ban đầu. Phép biến đổi Legendre áp dụng hai lần trở về chỗ cũ, giống như lấy chuyển vị của ma trận hai lần, hay lấy không gian đối ngẫu của không gian đối ngẫu. Ta kiểm tra trên lưới điểm: sai số giữa f sao sao và f nhỏ hơn một phần nghìn."),
    (83.0, "fenchel", "Từ định nghĩa suy ra ngay bất đẳng thức Fenchel–Young: f của x cộng f sao của p luôn lớn hơn hoặc bằng p nhân x. Dấu bằng xảy ra đúng khi p là đạo hàm của f tại x. Với f bằng x bình phương chia hai, f sao cũng là p bình phương chia hai, và bất đẳng thức trở thành bất đẳng thức quen thuộc: x bình phương cộng p bình phương lớn hơn hoặc bằng hai p x."),
    (111.5, "nonconvex", "Nếu f không lồi thì sao? Xét hàm giếng đôi, x mũ bốn chia bốn trừ x bình phương, có hai đáy bằng trừ một. Biến đổi hai lần không trả lại f nữa, mà cho bao lồi của nó: phần lõm ở giữa bị thay bằng đoạn thẳng nằm ngang tại trừ một. Đối ngẫu chỉ nhìn thấy phần lồi của hàm số."),
    (134.0, "physics", "Trong cơ học, Lagrangian L phụ thuộc vào vận tốc v. Biến đổi Legendre theo v cho Hamiltonian H theo động lượng p, với p bằng đạo hàm của L theo v. Với L bằng m v bình phương chia hai, ta được H bằng p bình phương chia hai m, chính là động năng viết theo động lượng. Nhiệt động lực học cũng dùng phép biến đổi này để chuyển giữa nội năng và năng lượng tự do."),
    (161.6, "summary", "Tóm lại. Phép biến đổi Legendre mô tả hàm lồi qua các tiếp tuyến của nó. Áp dụng hai lần thì trở lại hàm ban đầu. Bất đẳng thức Fenchel–Young đến trực tiếp từ định nghĩa. Với hàm không lồi, biến đổi hai lần cho bao lồi. Và nó là cầu nối giữa Lagrangian và Hamiltonian."),
    (181.4, "puzzle", "Câu đố: biến đổi Legendre của hàm e mũ x là hàm nào, và nó xác định với những giá trị p nào?"),
]
