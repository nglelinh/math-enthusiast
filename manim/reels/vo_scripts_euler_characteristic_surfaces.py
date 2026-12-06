"""Lời dẫn tiếng Việt cho reel euler_characteristic_surfaces.py (euler-characteristic-surfaces_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Quấn một sợi dây chun quanh quả cầu, rồi kéo nó trượt dần lên đỉnh: sợi dây co lại thành một điểm. Trên chiếc bánh donut, sợi dây vòng quanh lỗ thì kẹt lại, không thể co được. Làm sao phân biệt hai mặt này bằng một con số?"),
    (17.5, "count", "Phủ mặt cầu bằng các đa giác, ví dụ sáu mặt của hình lập phương. Đếm đỉnh, cạnh, mặt: tám trừ mười hai cộng sáu bằng hai. Con số V trừ E cộng F gọi là đặc trưng Euler, ký hiệu chi."),
    (32.5, "moves", "Vì sao chi không phụ thuộc cách chia? Thử ba phép chia nhỏ. Thêm một điểm giữa cạnh: V tăng một, E tăng một. Thêm một đường chéo trong mặt: E tăng một, F tăng một. Thêm một đỉnh giữa mặt nối với bốn góc: V tăng một, E tăng bốn, F tăng ba. Mỗi lần, chi giữ nguyên. Hai cách chia bất kỳ đều có chung một cách chia mịn hơn, nên chi chỉ phụ thuộc vào mặt."),
    (60.0, "torus", "Mặt xuyến làm từ một hình vuông, dán cạnh trên với cạnh dưới, cạnh trái với cạnh phải. Chia hình vuông thành lưới ba nhân ba. Sau khi dán, mười sáu điểm lưới chỉ còn chín đỉnh, hai mươi bốn cạnh còn mười tám, và có chín mặt. Chín trừ mười tám cộng chín bằng không. Mặt xuyến có chi bằng không, khác với mặt cầu."),
    (83.2, "handles", "Thêm một quai vào mặt cầu: khoét hai lỗ tròn, mất hai mặt, rồi nối bằng một ống trụ có chi bằng không. Chi giảm đi hai. Mặt có g quai có chi bằng hai trừ hai g. Mặt cầu hai, xuyến không, xuyến hai lỗ trừ hai."),
    (100.4, "gauss", "Điều kỳ diệu: chi còn bằng tổng độ cong. Định lý Gauss Bonnet: tích phân độ cong trên cả mặt bằng hai pi nhân chi. Mặt cầu bán kính R có độ cong một chia R bình và diện tích bốn pi R bình, tích bằng bốn pi, đúng bằng hai pi nhân hai. Trên mặt xuyến, phần ngoài cong dương, phần trong cong âm, triệt tiêu nhau thành không."),
    (125.0, "classify", "Trong hai chiều, chi cùng với tính định hướng phân loại mọi mặt đóng. Mặt nào có chi bằng hai thì là mặt cầu, và đó cũng là mặt duy nhất mà mọi vòng dây đều co được. Giả thuyết Poincaré hỏi điều tương tự trong ba chiều. Nhưng mọi đa tạp ba chiều đóng đều có chi bằng không, nên con số này không giúp được gì."),
    (148.8, "flow", "Perelman dùng một công cụ khác: dòng Ricci, làm đều độ cong theo thời gian, giống như nhiệt lan tỏa. Đây là phiên bản một chiều: một đường cong khép kín méo mó, chảy theo độ cong của nó, dần trở thành một đường tròn. Trong ba chiều, Perelman kiểm soát được những chỗ dòng chảy bị thắt cổ chai, cắt chúng đi, và chứng minh được giả thuyết."),
    (173.0, "summary", "Tóm lại. Chi bằng V trừ E cộng F không đổi khi chia nhỏ. Mặt cầu có chi bằng hai, xuyến bằng không, mỗi quai trừ đi hai. Gauss Bonnet nối chi với độ cong. Trong ba chiều cần đến dòng Ricci."),
    (187.6, "puzzle", "Câu đố: một khối lập phương bị khoan một đường hầm vuông xuyên qua. Hãy đếm đỉnh, cạnh, mặt của bề mặt và tính chi."),
]
