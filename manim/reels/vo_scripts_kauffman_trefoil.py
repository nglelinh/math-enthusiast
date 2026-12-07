"""Lời dẫn tiếng Việt cho reel kauffman_trefoil.py (kauffman-bracket-trefoil_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Đây là nút ba lá, nút đơn giản nhất khác với vòng tròn. Nó có ba chỗ bắt chéo. Câu hỏi: làm sao chứng minh rằng không thể gỡ nó thành một vòng tròn, dù ta kéo dây thế nào? Ta cần một con số, hay một đa thức, không đổi khi biến dạng dây nhưng khác nhau giữa hai nút."),
    (21.5, "crossing", "Kauffman đưa ra một quy tắc rất gọn. Ở mỗi chỗ bắt chéo, ta tách dây theo hai cách. Cách A nối hai dây theo một hướng, cách B nối theo hướng còn lại. Ngoặc của nút bằng A nhân ngoặc của cách tách A, cộng A mũ trừ một nhân ngoặc của cách tách B. Mỗi vòng tròn rời thêm vào nhân với d bằng trừ A bình phương trừ A mũ trừ hai."),
    (47.7, "states", "Nút ba lá có ba chỗ bắt chéo, mỗi chỗ có hai cách tách, nên có hai mũ ba bằng tám trạng thái. Sau khi tách hết, mỗi trạng thái chỉ còn là vài vòng tròn rời nhau. Ta đếm số vòng trong từng trạng thái: tất cả A cho hai vòng, tất cả B cho ba vòng, các trạng thái trộn cho một hoặc hai vòng."),
    (71.2, "sum", "Mỗi trạng thái đóng góp A mũ số chữ A trừ số chữ B, nhân d mũ số vòng trừ một. Cộng tám đóng góp lại và rút gọn. Nhiều số hạng triệt tiêu nhau, và chỉ còn ba số hạng: trừ A mũ năm, trừ A mũ trừ ba, cộng A mũ trừ bảy."),
    (90.8, "jones", "Ngoặc Kauffman thay đổi một chút khi ta xoắn dây, nên ta nhân thêm một hệ số theo độ xoắn của hình vẽ để sửa lại. Sau đó đặt A bằng t mũ trừ một phần tư. Ta được đa thức Jones của nút ba lá: t cộng t mũ ba trừ t mũ bốn. Vòng tròn có đa thức Jones bằng một. Hai đa thức khác nhau, nên nút ba lá không thể gỡ thành vòng tròn."),
    (118.0, "mirror", "Còn hơn thế. Lấy ảnh gương của nút ba lá, đổi mọi chỗ bắt chéo trên thành dưới. Đa thức Jones đổi t thành một chia t. Hai đa thức khác nhau, vì vậy nút ba lá trái và nút ba lá phải là hai nút khác nhau. Không thể biến nút này thành ảnh gương của nó."),
    (138.5, "witten", "Năm một chín tám chín, Witten giải thích đa thức Jones bằng vật lý. Trong lý thuyết Chern–Simons ba chiều, ta lấy tích phân đường của một vòng Wilson chạy dọc theo nút. Giá trị kỳ vọng đó chính là đa thức Jones. Từ góc nhìn này, tính bất biến của đa thức đến từ việc lý thuyết không phụ thuộc vào metric. Witten nhận huy chương Fields năm một chín chín không, một phần vì kết quả này."),
    (166.0, "summary", "Tóm lại. Tách mỗi chỗ bắt chéo theo hai cách, đếm số vòng của từng trạng thái, rồi cộng có trọng số. Chuẩn hoá theo độ xoắn được đa thức Jones. Nút ba lá có đa thức t cộng t mũ ba trừ t mũ bốn, khác vòng tròn và khác ảnh gương của nó."),
    (185.6, "puzzle", "Câu đố: một vòng tròn có đúng một chỗ xoắn, tức là một chỗ bắt chéo với chính nó. Ngoặc Kauffman của hình vẽ đó bằng bao nhiêu?"),
]
