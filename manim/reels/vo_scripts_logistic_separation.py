"""Lời dẫn tiếng Việt cho reel logistic_separation.py (logistic-separation_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Một quần thể sống trong môi trường có sức chứa giới hạn. Gọi P là tỉ lệ so với sức chứa, nên P nằm giữa không và một. Lúc ít thì tăng nhanh, gần đầy thì chậm lại. Mô hình đơn giản nhất: đạo hàm của P theo t bằng r nhân P nhân một trừ P. Mọi đường nghiệm, dù xuất phát từ đâu, đều tiến về mức một và có hình chữ S. Ta sẽ giải phương trình này bằng ba phép biến đổi."),
    (29.9, "separate", "Phép biến đổi thứ nhất: tách biến. Chuyển mọi thứ chứa P sang một vế, và dt sang vế kia. Ta được dP chia P nhân một trừ P, bằng r dt. Mỗi vế chỉ chứa một biến, nên có thể lấy tích phân từng vế."),
    (46.4, "partial", "Phép biến đổi thứ hai: tách phân số. Một chia P nhân một trừ P bằng một chia P, cộng một chia một trừ P. Kiểm tra với P bằng một phần tư: vế trái là mười sáu phần ba. Vế phải là bốn cộng bốn phần ba, cũng bằng mười sáu phần ba. Như vậy tích phân trở nên dễ."),
    (67.9, "integrate", "Lấy tích phân hai vế: lôgarit của P, trừ lôgarit của một trừ P, bằng r t cộng một hằng số. Gộp lôgarit, rồi lấy mũ hai vế: P chia một trừ P bằng C nhân e mũ r t."),
    (82.5, "solve", "Phép biến đổi thứ ba: giải ra P. Nhân chéo: P bằng C e mũ r t nhân một trừ P. Chuyển P sang một vế: P nhân một cộng C e mũ r t bằng C e mũ r t. Chia cho một cộng C e mũ r t, rồi chia cả tử và mẫu cho C e mũ r t, ta được P bằng một chia một cộng A e mũ trừ r t, với A bằng một trừ P không chia P không."),
    (112.3, "check", "Thử với r bằng một và P không bằng không phẩy một. Khi đó A bằng chín. Tại t bằng không, P bằng không phẩy một. Tại t bằng hai, P xấp xỉ không phẩy bốn năm. Độ dốc của đường cong tại đó là không phẩy hai bốn tám, đúng bằng P nhân một trừ P, tức không phẩy bốn năm nhân không phẩy năm năm. Công thức đã thoả phương trình."),
    (137.9, "shape", "Hình dạng đường cong. Lúc đầu, A e mũ trừ r t còn lớn nên P tăng gần như theo hàm mũ, giống mô hình tăng trưởng không giới hạn. Ở giữa, tại P bằng một nửa, tốc độ tăng đạt cực đại bằng r chia bốn, vào thời điểm t bằng lôgarit của A chia r. Về cuối, phần còn thiếu một trừ P giảm theo hàm mũ."),
    (162.1, "sigmoid", "Đặt z bằng r nhân t trừ t sao. Khi đó P là xích ma của z, bằng một chia một cộng e mũ trừ z. Đây chính là hàm sigmoid dùng trong hồi quy logistic và mạng nơ ron. Đạo hàm của nó thoả xích ma phẩy bằng xích ma nhân một trừ xích ma, cùng phương trình ban đầu."),
    (183.6, "summary", "Tóm lại. Tách biến, tách phân số, lấy tích phân rồi giải ra P. Nghiệm là một chia một cộng A e mũ trừ r t, đường cong chữ S đi từ không tới một, tăng nhanh nhất ở P bằng một nửa."),
    (198.5, "puzzle", "Câu đố: với r bằng hai và P không bằng một nửa, hãy viết P của t."),
]
