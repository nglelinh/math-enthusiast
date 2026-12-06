"""Lời dẫn tiếng Việt cho reel shannon_capacity_c5.py (shannon-capacity-c5_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Một kênh truyền tin có năm chữ cái, xếp quanh một vòng. Hai chữ kề nhau có thể bị nhận nhầm với nhau. Ta muốn chọn nhiều chữ nhất mà không cặp nào nhầm được. Chọn chữ không và chữ hai: ổn. Thêm chữ thứ ba thì chữ nào cũng kề một trong hai chữ đã chọn. Vậy với một lần gửi, nhiều nhất chỉ có hai chữ an toàn."),
    (24.5, "pairs", "Bây giờ gửi từng cặp chữ, tức là hai lần dùng kênh. Hai từ mã nhầm được với nhau nếu ở cả hai vị trí, hai chữ giống nhau hoặc kề nhau. Ta vẽ năm nhân năm ô. Mỗi từ mã che một khối ba nhân ba ô quanh nó, có quấn vòng. Chọn các cặp i, hai i modulo năm: không không, một hai, hai bốn, ba một, bốn ba. Không khối nào chứa từ mã khác. Vậy có năm từ mã an toàn, nhiều hơn hai nhân hai bằng bốn."),
    (56.4, "table", "Ta kiểm tra bằng cách thử mọi tập con của hai mươi lăm từ mã. Không có tập sáu từ mã nào an toàn. Vậy với một lần, nhiều nhất hai từ mã. Với hai lần, nhiều nhất năm từ mã. Mỗi lần dùng kênh, ta gửi được căn bậc hai của năm từ mã, bằng hai phẩy hai ba sáu, lớn hơn hai."),
    (78.9, "bits", "Tính theo bit thông tin. Một lần dùng kênh với hai từ mã cho đúng một bit. Hai lần dùng kênh với năm từ mã cho lô ga rít cơ số hai của năm, bằng hai phẩy ba hai bit, tức một phẩy một sáu bit mỗi lần. Ghép nhiều lần dùng kênh lại cho ta lợi hơn gửi từng lần riêng lẻ."),
    (101.1, "theta", "Còn có thể làm tốt hơn nữa không? Lovász đưa ra một số, gọi là theta, là cận trên cho mọi tổ hợp. Với chu trình năm đỉnh, theta bằng năm nhân cô sin của pi trên năm, chia cho một cộng cô sin của pi trên năm. Cô sin ba mươi sáu độ bằng một cộng căn năm, chia bốn. Thay vào và rút gọn, kết quả đúng bằng căn năm."),
    (126.3, "sandwich", "Hai cận gặp nhau. Cận dưới là căn bậc hai của năm, lấy từ năm từ mã của hai lần dùng kênh. Cận trên là theta của chu trình năm, cũng bằng căn năm. Vậy dung lượng Shannon của chu trình năm đỉnh chính xác bằng căn năm. Đây là kết quả mà Lovász chứng minh năm một chín bảy chín."),
    (147.8, "odd", "Với chu trình lẻ bất kỳ, theta cho một giá trị cụ thể. Ba đỉnh: một. Năm đỉnh: hai phẩy hai ba sáu. Bảy đỉnh: ba phẩy ba mốt bảy. Chín đỉnh: bốn phẩy ba sáu. Mỗi giá trị lớn hơn số độc lập của một lần dùng kênh, bằng n trừ một chia hai. Phần dư đó chính là lợi ích của việc ghép nhiều lần dùng kênh."),
    (172.0, "summary", "Tóm lại. Một lần dùng kênh, tối đa hai từ mã an toàn. Hai lần dùng, năm từ mã. Đại lượng tốt nhất là căn năm. Cận trên theta của Lovász trùng với cận dưới nên dung lượng chính xác bằng căn năm. Một bài toán rời rạc được giải bằng công cụ liên tục."),
    (191.0, "puzzle", "Câu đố: tính theta của chu trình ba đỉnh, bằng ba nhân cô sin sáu mươi độ, chia cho một cộng cô sin sáu mươi độ."),
]
