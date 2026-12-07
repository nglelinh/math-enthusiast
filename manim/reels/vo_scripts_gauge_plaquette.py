"""Lời dẫn tiếng Việt cho reel gauge_plaquette.py (gauge-plaquette-invariance_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Trong lý thuyết gauge, vật lý không nằm ở từng con số riêng lẻ mà ở những đại lượng không đổi khi ta đổi cách ghi. Ta xét mô hình đơn giản nhất: lưới bốn nhân bốn điểm, trên mỗi cạnh có một góc, và màu của mũi tên cho biết góc đó. Đây là một trường gauge U một trên lưới."),
    (21.9, "plaquette", "Ta tính cho một ô vuông. Đi vòng quanh ô theo chiều ngược kim đồng hồ, cộng các góc theo hướng đi và trừ các góc đi ngược hướng. Tổng này gọi là góc plaquette, và nó đo độ cong của trường trong ô đó. Lần lượt làm cho cả chín ô, ta được chín số, đều lấy theo mod ba trăm sáu mươi độ."),
    (44.7, "gauge", "Bây giờ đổi chuẩn. Mỗi điểm của lưới nhận một góc xoay tùy ý. Mỗi cạnh nối hai điểm bị cộng góc của điểm đến và trừ góc của điểm đi. Màu của các cạnh thay đổi hoàn toàn. Nhưng nhìn vào chín ô: các số vẫn y nguyên. Khi cộng quanh một vòng kín, các góc xoay ở mỗi đỉnh triệt tiêu từng đôi một."),
    (67.9, "stokes", "Lấy một vòng lớn bao quanh bốn ô, gồm tám cạnh. Tổng các góc trên tám cạnh đó bằng tổng bốn góc plaquette bên trong. Đây là định lý Stokes rời rạc: thông lượng qua miền bằng tích phân dọc biên. Cạnh ở bên trong được đi hai lần, theo hai hướng ngược nhau, nên triệt tiêu."),
    (88.1, "flat", "Có phải trường nào cũng đổi chuẩn được về không? Không. Nếu mọi góc cạnh có dạng góc của điểm đến trừ góc của điểm đi, thì chín plaquette đều bằng không: trường phẳng, nhìn rối nhưng chỉ là chuẩn thuần túy. Còn khi có plaquette khác không, không phép đổi chuẩn nào xoá được nó, vì nó là đại lượng bất biến."),
    (110.3, "energy", "Năng lượng Yang–Mills là tổng của một trừ cô-sin góc plaquette trên mọi ô. Đại lượng này chỉ phụ thuộc vào plaquette nên không đổi khi đổi chuẩn. Trường phẳng có năng lượng không, trường có độ cong thì có năng lượng dương. Yang–Mills hỏi: trong các trường có thể, trường nào có năng lượng nhỏ nhất?"),
    (130.5, "uhlenbeck", "Đó là chỗ Uhlenbeck làm việc, trên các đa tạp liên tục thay vì lưới. Một dãy liên thông có năng lượng bị chặn có thể không hội tụ vì chuẩn đổi lung tung. Uhlenbeck chứng minh rằng có thể chọn chuẩn thích hợp để dãy con hội tụ, trừ ở vài điểm nơi năng lượng tập trung thành các bong bóng, gọi là instanton."),
    (153.4, "summary", "Tóm lại. Góc trên từng cạnh phụ thuộc cách chọn chuẩn, nhưng góc plaquette thì không. Tổng quanh vòng lớn bằng tổng các plaquette bên trong. Năng lượng chỉ phụ thuộc độ cong. Và công trình của Uhlenbeck cho thấy ta luôn tìm được một chuẩn tốt để giải tích hoạt động."),
    (171.9, "puzzle", "Câu đố: một ô có bốn cạnh theo chiều ngược kim đồng hồ với góc năm mươi, bảy mươi, trừ hai mươi và ba mươi độ. Góc plaquette là bao nhiêu?"),
]
