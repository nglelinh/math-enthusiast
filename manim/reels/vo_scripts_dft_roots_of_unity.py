"""Lời dẫn tiếng Việt cho reel dft_roots_of_unity.py (dft-roots-of-unity_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Tám điểm chia đều trên đường tròn đơn vị. Đây là các căn bậc tám của một: omega mũ k, với omega bằng e mũ hai pi i chia tám. Nhân với omega là quay bốn mươi lăm độ. Quay tám lần thì về chỗ cũ: omega mũ tám bằng một. Đây chính là nhóm Z chia tám, viết bằng phép quay."),
    (21.9, "chars", "Mỗi số j cho một đồng hồ: tại thời điểm k, kim chỉ omega mũ j k. Đồng hồ j bằng một bước một nấc, j bằng hai bước hai nấc, j bằng bốn thì nhảy qua lại. Đó là các đặc trưng của nhóm. Tính chất then chốt: omega mũ j nhân a cộng b bằng omega mũ j a nhân omega mũ j b. Phép cộng thời gian biến thành phép nhân trên đường tròn."),
    (48.7, "orth", "Cộng tất cả các giá trị của một đồng hồ, xếp các vectơ nối đuôi nhau. Với j bằng một, tám vectơ tạo thành một bát giác khép kín, tổng bằng không. Với j bằng hai, đi hai vòng hình vuông, tổng vẫn bằng không. Chỉ khi j bằng không, mọi vectơ cùng hướng và tổng bằng tám."),
    (69.5, "geom", "Chứng minh bằng chuỗi cấp số nhân. Tổng các omega mũ j k bằng một trừ omega mũ j N, chia một trừ omega mũ j. Mà omega mũ N bằng một, nên tử số bằng không. Vậy tổng bằng không, trừ khi mẫu số bằng không, tức là j chia hết cho N. Đây là quan hệ trực giao, gốc rễ của mọi thứ phía sau."),
    (93.1, "dft", "Biến đổi Fourier rời rạc: F của j bằng tổng f của k nhân omega mũ trừ j k. Hiểu bằng hình: quấn tín hiệu quanh đường tròn với tốc độ j. Nếu tốc độ khớp với một tần số có trong tín hiệu, các vectơ cùng hướng và tổng lớn. Nếu không khớp, chúng triệt tiêu nhau. Tín hiệu này có tần số một và hai, nên phổ có cột ở một, hai, sáu và bảy."),
    (119.9, "inverse", "Lấy lại tín hiệu từ phổ. Thay F vào công thức ngược, đổi thứ tự hai dấu tổng. Tổng bên trong chính là tổng trực giao: bằng N khi m bằng k, bằng không khi khác. Chỉ còn lại N nhân f của k, chia N. Vậy f của k bằng một phần N nhân tổng F của j nhân omega mũ j k."),
    (142.5, "conv", "Định lý tích chập. Tích chập f sao g tại k là tổng f của m nhân g của k trừ m. Lấy biến đổi Fourier rồi đặt k bằng m cộng n. Omega mũ trừ j nhân m cộng n tách thành tích hai luỹ thừa, nhờ tính chất của đặc trưng. Hai tổng tách rời: F nhân G. Tích chập phức tạp trở thành phép nhân từng điểm."),
    (167.0, "multiply", "Ứng dụng: nhân số chính là tích chập các chữ số. Mười hai nhân mười ba: dãy một, hai tích chập với dãy một, ba cho một, năm, sáu, tức một trăm năm mươi sáu. Biến đổi Fourier nhanh làm tích chập với N log N phép tính thay vì N bình. Với N bằng một nghìn không trăm hai mươi bốn, từ khoảng một triệu xuống khoảng mười nghìn."),
    (191.5, "summary", "Tóm lại. Các căn của đơn vị là các đặc trưng của Z chia N. Tổng của một đặc trưng khác hằng bằng không. Từ đó có công thức ngược. Và vì đặc trưng biến tổng thành tích, biến đổi Fourier biến tích chập thành phép nhân."),
    (207.8, "puzzle", "Câu đố: với N bằng sáu, tổng omega mũ hai k bằng bao nhiêu? Còn tổng omega mũ sáu k thì sao?"),
]
