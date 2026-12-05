"""Lời dẫn tiếng Việt cho reel dirac_square_root.py (dirac-square-root_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Một câu hỏi lạ: x bình cộng y bình có căn bậc hai dạng a x cộng b y không? Tức là tìm a và b để a x cộng b y, bình phương lên, đúng bằng x bình cộng y bình. Với số thông thường thì không được. Dirac đã giải bài toán này, và từ đó phát hiện ra phản vật chất."),
    (22.5, "expand", "Khai triển: hình vuông cạnh a x cộng b y gồm bốn mảnh. Hai mảnh vuông cho a bình x bình và b bình y bình. Hai mảnh chữ nhật cho a b x y và b a x y. Muốn kết quả là x bình cộng y bình, cần a bình bằng b bình bằng một, và a b cộng b a bằng không. Với số thực, a b cộng b a bằng hai a b, chỉ bằng không khi a hoặc b bằng không."),
    (52.4, "pauli", "Lối thoát: cho a và b là ma trận, vì phép nhân ma trận không giao hoán. Lấy hai ma trận Pauli sigma một và sigma hai. Nhân sigma một với sigma hai, ta được ma trận chéo i, trừ i. Đổi thứ tự, ta được trừ i, i. Cộng lại: ma trận không. Hai ma trận này phản giao hoán."),
    (73.9, "square", "Bình phương từng ma trận: sigma một bình bằng ma trận đơn vị, sigma hai bình cũng vậy, sigma ba cũng vậy. Đủ cả hai điều kiện. Vậy sigma một x cộng sigma hai y, bình phương lên, bằng x bình cộng y bình nhân ma trận đơn vị."),
    (91.4, "picture", "Hình dung phản giao hoán bằng hai phép biến đổi phẳng. Sigma một hoán đổi hai trục, tức là phản chiếu qua đường chéo. Sigma ba lật trục đứng. Làm sigma một rồi sigma ba, chữ F quay một góc vuông theo một chiều. Làm theo thứ tự ngược lại, nó quay theo chiều ngược lại. Hai kết quả là đối của nhau."),
    (113.6, "laplace", "Áp dụng cho đạo hàm. Đặt D bằng sigma một đạo hàm theo x cộng sigma hai đạo hàm theo y cộng sigma ba đạo hàm theo z. Bình phương D: các số hạng chéo như đạo hàm theo x rồi theo y đi kèm sigma một sigma hai cộng sigma hai sigma một, bằng không, nên triệt tiêu. Chỉ còn tổng các đạo hàm bậc hai: D bình bằng toán tử Laplace. D là căn bậc hai của Laplace."),
    (141.5, "dirac", "Dirac làm điều tương tự với năng lượng. Thuyết tương đối cho E bình bằng p bình cộng m bình. Ông muốn một phương trình bậc nhất: E bằng alpha p cộng beta m. Bình phương lên và so sánh: alpha bình bằng beta bình bằng một, alpha beta cộng beta alpha bằng không. Trong ba chiều không gian, cần bốn ma trận như vậy, nhỏ nhất là cỡ bốn nhân bốn. Hàm sóng vì thế có bốn thành phần."),
    (169.4, "spin", "Một phần của bốn thành phần đó mô tả spin một phần hai. Phép quay góc theta quanh trục z tác động lên spinor bằng e mũ trừ i theta chia hai. Quay một vòng ba trăm sáu mươi độ, mũi tên trở về chỗ cũ, nhưng spinor chỉ quay được nửa vòng pha và đổi dấu. Phải quay bảy trăm hai mươi độ mới trở về như cũ. Thí nghiệm giao thoa neutron đã đo được dấu trừ này."),
    (197.2, "positron", "Còn một điều bất ngờ nữa. E bình bằng p bình cộng m bình có hai nghiệm: E dương và E âm. Hai nhánh hyperbol cách nhau một khe rộng hai m. Dirac không bỏ nhánh âm, mà giải thích nó là một loại hạt mới cùng khối lượng, điện tích trái dấu. Năm một chín ba hai, Anderson tìm thấy positron trong tia vũ trụ."),
    (220.4, "summary", "Tóm lại. Muốn a x cộng b y, bình phương, bằng x bình cộng y bình, cần a bình bằng b bình bằng một và a b cộng b a bằng không. Số không làm được, ma trận Pauli làm được. Từ đó D bình bằng Laplace, phương trình Dirac, spin một phần hai và phản vật chất."),
    (240.4, "puzzle", "Câu đố: tìm hai ma trận hai nhân hai, toàn số thực, sao cho bình phương mỗi ma trận là ma trận đơn vị và chúng phản giao hoán."),
]
