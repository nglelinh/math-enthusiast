"""Lời dẫn tiếng Việt cho reel congruent_number_curve.py (congruent-number-curve_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Tam giác vuông ba, bốn, năm có diện tích sáu. Một số n được gọi là số đồng dư nếu nó là diện tích của một tam giác vuông có ba cạnh là số hữu tỉ. Sáu là số đồng dư. Năm cũng vậy: tam giác ba phần hai, hai mươi phần ba, bốn mươi mốt phần sáu có diện tích năm. Bảy cũng vậy, nhưng một, hai, ba thì không. Làm sao biết một số có phải số đồng dư không?"),
    (28.5, "dictionary", "Có một phép biến đổi biến tam giác thành một điểm trên đường cong elliptic. Với tam giác cạnh a, b, huyền c và diện tích n, đặt x bằng n nhân a cộng c, chia b, và y bằng hai n bình phương nhân a cộng c, chia b bình phương. Với tam giác ba, bốn, năm và n bằng sáu: x bằng mười hai, y bằng ba mươi sáu."),
    (53.4, "curve", "Kiểm tra: ba mươi sáu bình phương bằng một nghìn hai trăm chín mươi sáu. Còn mười hai mũ ba trừ ba mươi sáu nhân mười hai bằng một nghìn bảy trăm hai mươi tám trừ bốn trăm ba mươi hai, cũng bằng một nghìn hai trăm chín mươi sáu. Điểm mười hai, ba mươi sáu nằm trên đường cong y bình phương bằng x mũ ba trừ ba mươi sáu x. Đường cong có hai nhánh: một vòng kín và một nhánh vô hạn."),
    (82.9, "inverse", "Phép biến đổi ngược: từ điểm x, y, tính a bằng x bình phương trừ n bình phương, chia y. B bằng hai n x chia y. C bằng x bình phương cộng n bình phương, chia y. Với mười hai, ba mươi sáu: a bằng một trăm lẻ tám chia ba mươi sáu bằng ba, b bằng bốn, c bằng năm. Ta lấy lại đúng tam giác ba, bốn, năm."),
    (107.8, "five", "Làm tương tự với n bằng năm. Tam giác ba phần hai, hai mươi phần ba, bốn mươi mốt phần sáu cho điểm x bằng hai mươi lăm phần tư, y bằng bảy mươi lăm phần tám. Kiểm tra: x mũ ba trừ hai mươi lăm x bằng năm nghìn sáu trăm hai mươi lăm chia sáu mươi bốn, đúng bằng y bình phương."),
    (130.3, "criterion", "Vậy mỗi tam giác cho một điểm hữu tỉ có y khác không, và ngược lại. Các điểm có y bằng không chỉ là ba điểm không, n và trừ n, ứng với tam giác suy biến. Do đó n là số đồng dư khi và chỉ khi đường cong y bình phương bằng x mũ ba trừ n bình phương x có thêm điểm hữu tỉ khác ba điểm đó. Với n bằng một thì không có, đó chính là định lý Fermat về x mũ bốn trừ y mũ bốn."),
    (162.2, "doubling", "Từ một điểm ta sinh thêm điểm bằng quy tắc tiếp tuyến. Tại P bằng mười hai, ba mươi sáu, hệ số góc là mười một phần hai. Tiếp tuyến cắt đường cong lần nữa tại hai mươi lăm phần tư, ba mươi lăm phần tám. Điểm này cho tam giác mới: bảy phần mười, một trăm hai mươi phần bảy, một nghìn hai trăm lẻ một phần bảy mươi. Diện tích vẫn là sáu."),
    (188.4, "many", "Tiếp tục lấy hai P, ba P, bốn P. Các tam giác khác nhau, ngày càng phức tạp: ở ba P, cạnh huyền có tử số bảy chữ số, ở bốn P là mười ba chữ số. Mọi tam giác đều có diện tích sáu. Vậy một tam giác đồng dư kéo theo vô hạn tam giác."),
    (208.6, "summary", "Tóm lại. Tam giác hữu tỉ diện tích n tương ứng với điểm hữu tỉ có y khác không trên y bình phương bằng x mũ ba trừ n bình phương x. Nhờ luật cộng điểm, một tam giác sinh ra vô hạn tam giác. Câu hỏi n có phải số đồng dư hay không trở thành câu hỏi về hạng của đường cong elliptic."),
    (230.8, "puzzle", "Câu đố: tam giác ba phần hai, hai mươi phần ba, bốn mươi mốt phần sáu có diện tích năm. Tìm điểm tương ứng trên đường cong y bình phương bằng x mũ ba trừ hai mươi lăm x."),
]
