"""Lời dẫn tiếng Việt cho reel gradient_descent_quadratic.py (gradient-descent-quadratic_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Một viên bi trên đường parabol f bằng x bình. Muốn xuống đáy, ta nhìn độ dốc tại chỗ đang đứng, rồi bước ngược hướng dốc. Dốc càng lớn, bước càng dài. Đó là phương pháp gradient, nền tảng của hầu hết các thuật toán huấn luyện mô hình học máy."),
    (18.0, "update", "Viết thành công thức: x mới bằng x cũ trừ eta nhân đạo hàm. Với f bằng x bình, đạo hàm là hai x. Thay vào, x mới bằng x trừ hai eta x. Đặt x làm thừa số chung: x mới bằng một trừ hai eta, nhân x. Mỗi bước chỉ là phép nhân với cùng một số."),
    (38.8, "power", "Lặp lại k bước, ta được x k bằng một trừ hai eta, mũ k, nhân x không. Cả thuật toán thu về một luỹ thừa. Dãy hội tụ về không khi và chỉ khi trị tuyệt đối của một trừ hai eta nhỏ hơn một, tức là eta nằm giữa không và một."),
    (58.0, "regimes", "Xem từng giá trị eta. Eta bằng không phẩy một: thừa số không phẩy tám, bi lăn chậm. Eta bằng không phẩy bốn: thừa số không phẩy hai, nhanh hơn nhiều. Eta bằng không phẩy năm: thừa số bằng không, tới đáy sau một bước. Eta bằng không phẩy chín: thừa số âm, bi nhảy qua lại hai bên nhưng vẫn hội tụ. Eta bằng một phẩy một: thừa số trừ một phẩy hai, bi văng ra xa dần."),
    (85.6, "twod", "Sang hai chiều với f bằng một phần hai của x bình cộng mười y bình. Các đường mức là những hình elip dẹt. Gradient là x và mười y. Công thức cập nhật tách thành hai phương trình độc lập: x nhân một trừ eta, và y nhân một trừ mười eta. Mỗi hướng có thừa số riêng."),
    (106.4, "zigzag", "Hướng y dốc gấp mười lần, nên nó quyết định bước tối đa: eta phải nhỏ hơn hai phần mười. Chọn eta gần mức đó, theo y bi nảy qua lại, còn theo x thì bước rất ngắn vì thừa số gần một. Kết quả là đường zigzag quen thuộc, tiến chậm dọc theo thung lũng."),
    (126.3, "rate", "Chọn eta tốt nhất bằng hai chia tổng hai trị riêng, thì hai thừa số có trị tuyệt đối bằng nhau, bằng kappa trừ một chia kappa cộng một. Kappa là số điều kiện, tỉ số trị riêng lớn nhất trên nhỏ nhất. Ở đây kappa bằng mười, thừa số khoảng không phẩy tám hai. Muốn sai số giảm một triệu lần, cần khoảng tám mươi bước."),
    (149.8, "rotate", "Với một hàm bậc hai bất kỳ, một phần hai x chuyển vị A x, các trục elip có thể xoay nghiêng. Nhưng đổi sang hệ trục theo các vectơ riêng của A, bài toán lại tách thành từng hướng độc lập. Mọi điều ta vừa thấy vẫn đúng, với a và b thay bằng các trị riêng của A."),
    (171.0, "momentum", "Có cách nào nhanh hơn? Phương pháp quả cầu nặng thêm quán tính: bước mới cộng thêm một phần của bước cũ. Với tham số chọn tốt, thừa số giảm còn căn kappa trừ một chia căn kappa cộng một, khoảng không phẩy năm hai. Cùng điểm xuất phát, chỉ cần hai mươi chín bước thay vì tám mươi."),
    (191.9, "summary", "Tóm lại. Với hàm bậc hai, mỗi bước gradient là phép nhân với một trừ eta lambda theo từng hướng riêng. Hội tụ khi eta nhỏ hơn hai chia trị riêng lớn nhất. Tốc độ do số điều kiện kappa quyết định. Quán tính đổi kappa thành căn kappa."),
    (208.8, "puzzle", "Câu đố: với f bằng x bình cộng bốn y bình, eta lớn nhất là bao nhiêu để còn hội tụ, và eta tốt nhất là bao nhiêu?"),
]
