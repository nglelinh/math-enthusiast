"""Lời dẫn tiếng Việt cho reel conway_skein.py (conway-skein-slice_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Nút Conway có mười một chỗ bắt chéo. Suốt năm mươi năm, không ai biết nó có phải là nút slice hay không, tức là có bao một cái đĩa trơn trong không gian bốn chiều hay không. Khó ở chỗ hầu hết các bất biến quen thuộc đều không phân biệt được nó với vòng tròn."),
    (20.2, "skein", "Bất biến cổ điển nhất là đa thức Conway, tính bằng quy tắc skein. Lấy một chỗ bắt chéo dương, đổi nó thành bắt chéo âm, và tách nó ra. Ba hình vẽ liên hệ với nhau: nabla của L cộng trừ nabla của L trừ bằng z nhân nabla của L không. Vòng tròn có nabla bằng một, và hai vòng tròn rời có nabla bằng không."),
    (44.1, "tree", "Áp dụng cho nút ba lá. Đổi một chỗ bắt chéo, nút ba lá trở thành vòng tròn. Tách chỗ đó, ta được liên kết Hopf. Áp dụng tiếp cho liên kết Hopf: đổi chỗ bắt chéo cho hai vòng rời, tách thì cho một vòng tròn. Gộp lại: nabla của Hopf bằng z, và nabla của nút ba lá bằng một cộng z bình phương."),
    (67.3, "alexander", "Thay z bằng căn t trừ một chia căn t, ta được đa thức Alexander. Định lý Fox–Milnor nói rằng nút slice phải có đa thức Alexander dạng f của t nhân f của một chia t. Nút ba lá không thoả, nên không slice. Nhưng nút Conway có đa thức Conway bằng một, đúng như vòng tròn. Theo Freedman, nó slice theo nghĩa tôpô. Bất biến này không giúp được gì cho câu hỏi trơn."),
    (93.8, "mutant", "Nút Conway là một biến thể của nút Kinoshita–Terasaka: cắt ra một mẩu bốn đầu dây, xoay nửa vòng, rồi dán lại. Phép biến đổi này giữ nguyên rất nhiều bất biến. Nút Kinoshita–Terasaka thì slice. Vì vậy mọi bất biến không phân biệt được hai nút này đều vô dụng. Ví dụ, đa thức Alexander, đa thức Jones và chữ ký của hai nút giống hệt nhau. Vì thế suốt nửa thế kỷ, nút Conway là nút mười một chỗ bắt chéo cuối cùng mà người ta chưa biết có slice hay không."),
    (126.3, "piccirillo", "Năm hai không mười tám, Lisa Piccirillo, khi đó là nghiên cứu sinh, tìm ra một lối đi vòng. Bà dựng một nút khác, K phẩy, có cùng một đa tạp vết bốn chiều với nút Conway. Hai nút có cùng vết thì cùng slice hoặc cùng không slice. Rồi bà tính bất biến s của Rasmussen cho K phẩy: s bằng hai, khác không. Vậy K phẩy không slice, và nút Conway cũng không slice. Bài báo đăng trên Annals of Mathematics năm hai không hai mươi, và lời giải chỉ dài vài trang."),
    (159.2, "summary", "Tóm lại. Quy tắc skein tính đa thức Conway: nút ba lá cho một cộng z bình phương. Fox–Milnor dùng đa thức Alexander để loại các nút không slice. Nút Conway có đa thức bằng một nên lọt lưới. Piccirillo chuyển bài toán sang một nút sinh đôi có cùng vết, rồi dùng bất biến s để kết luận."),
    (180.1, "puzzle", "Câu đố: nút hình số tám có đa thức Conway bằng một trừ z bình phương. Hãy tính đa thức Alexander của nó."),
]
