"""Lời dẫn tiếng Việt cho reel elliptic_ap_hasse.py (elliptic-ap-hasse_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Đường cong elliptic y bình phương bằng x lập phương cộng x cộng một, nhưng ta giải nó trên một thế giới hữu hạn: các số dư modulo mười ba. Với mỗi x từ không đến mười hai, ta kiểm tra xem có y nào làm cho phương trình đúng không. Có cột có hai điểm, có cột một điểm, có cột không có điểm nào. Cộng tất cả, rồi thêm một điểm ở vô cực, ta được số điểm của đường cong trên trường này."),
    (29.9, "ap", "Số điểm đó viết dưới dạng p cộng một trừ a p. Nếu mỗi giá trị của x có đúng một nửa khả năng cho nghiệm thì ta kỳ vọng p cộng một điểm. Con số a p đo độ lệch so với kỳ vọng. Đây là con số mà các nhà lý thuyết số muốn hiểu, vì nó chứa thông tin về đường cong ở mọi số nguyên tố."),
    (54.4, "hasse", "Ta tính a p cho các số nguyên tố từ ba đến hai mươi chín và vẽ trên đồ thị. Các điểm không nằm lung tung. Chúng luôn nằm trong dải giữa trừ hai căn p và cộng hai căn p. Đó là định lý Hasse. Nó nói độ lệch không bao giờ vượt quá hai căn p, rất nhỏ so với p."),
    (76.6, "sato", "Hasse nói a p nằm trong dải. Nhưng bên trong dải, các điểm phân bố ra sao? Chia a p cho hai căn p để được một số giữa trừ một và một. Tính cho mọi số nguyên tố nhỏ hơn ba nghìn, khoảng bốn trăm ba mươi số, rồi vẽ biểu đồ tần suất. Các cột không đều nhau: nhiều ở giữa, ít ở hai mép. Chúng bám theo đường nửa vòng tròn. Đây là định lý Sato–Tate, được chứng minh năm hai nghìn không trăm mười một, đúng cho đường cong không có phép nhân phức như đường cong này."),
    (111.8, "square", "Còn trên trường có p bình phương phần tử, tức mở rộng bậc hai thì sao? Thay vì đếm lại, ta dùng công thức: số điểm bằng p cộng một, bình phương, trừ a p bình phương. Với p bằng năm, ta đếm trực tiếp trên trường hai mươi lăm phần tử và thấy đúng bằng công thức. Biết a p là biết số điểm trên mọi mở rộng."),
    (136.0, "serre", "Định lý Hasse là giả thuyết Riemann cho đường cong elliptic trên trường hữu hạn. Weil mở rộng nó thành các giả thuyết Weil cho đa tạp bất kỳ. Serre góp phần viết lại hình học đại số bằng ngôn ngữ đồng điều, tạo ra khung để chứng minh chúng, và giải Abel đầu tiên năm hai nghìn không trăm linh ba vinh danh ông."),
    (158.9, "summary", "Tóm lại. Số điểm của đường cong trên trường hữu hạn là p cộng một trừ a p. Hasse cho biết a p nằm trong khoảng cộng trừ hai căn p. Từ a p ta suy ra số điểm trên mọi mở rộng trường. Và đây là phiên bản của giả thuyết Riemann trong thế giới hữu hạn."),
    (179.4, "puzzle", "Câu đố: với p bằng mười một, giá trị lớn nhất mà a p có thể nhận là bao nhiêu?"),
]
