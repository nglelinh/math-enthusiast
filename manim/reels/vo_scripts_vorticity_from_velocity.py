"""Lời dẫn tiếng Việt cho reel vorticity_from_velocity.py (vorticity-from-velocity_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Thả một bánh xe cánh quạt nhỏ vào dòng chảy. Trong dòng chảy quay tròn, bánh xe vừa đi vòng vừa tự quay. Trong dòng chảy trượt, các đường dòng thẳng tắp, nhưng bánh xe vẫn quay, vì lớp nước phía trên chảy nhanh hơn lớp phía dưới. Độ xoáy đo đúng tốc độ tự quay này."),
    (20.2, "curl", "Với vận tốc u bằng u, v trong mặt phẳng, độ xoáy omega bằng đạo hàm của v theo x trừ đạo hàm của u theo y. Dòng quay tròn có u bằng trừ y, v bằng x, nên omega bằng một trừ trừ một, bằng hai. Dòng trượt có u bằng y, v bằng không, nên omega bằng trừ một. Bánh xe tự quay với tốc độ góc bằng một nửa omega."),
    (45.7, "vortex", "Điều bất ngờ: dòng xoáy điểm, u bằng trừ y, x chia r bình. Các hạt đi vòng tròn quanh tâm, nhưng tính ra omega bằng không ở mọi nơi, trừ chính tâm. Bánh xe đi một vòng quanh tâm mà không hề tự quay. Đi vòng tròn không có nghĩa là có độ xoáy."),
    (65.2, "div", "Nước gần như không nén được: độ phân kỳ, đạo hàm của u theo x cộng đạo hàm của v theo y, bằng không. Cả ba dòng chảy vừa xem đều thỏa điều này. Ý nghĩa hình học: một mảng chất lỏng có thể bị kéo méo, nhưng diện tích không đổi. Hình vuông trong dòng trượt thành hình bình hành có cùng diện tích."),
    (88.1, "energy", "Giờ đến phương trình Navier Stokes. Nhân hai vế với u rồi tích phân trên toàn miền. Số hạng phi tuyến u nhân u gradient u có tích phân bằng không, nhờ độ phân kỳ bằng không. Số hạng áp suất cũng bằng không vì cùng lý do. Chỉ còn số hạng nhớt: đạo hàm theo thời gian của năng lượng bằng trừ nu nhân tích phân bình phương gradient của u. Năng lượng chỉ có thể giảm."),
    (115.3, "taylor", "Ví dụ cụ thể là xoáy Taylor Green: một lưới các xoáy quay ngược chiều nhau. Đây là nghiệm chính xác. Độ xoáy bằng hai sin x sin y, và cả vận tốc lẫn độ xoáy đều tắt dần theo e mũ trừ hai nu t. Năng lượng giảm theo e mũ trừ bốn nu t, đúng như đẳng thức năng lượng dự đoán."),
    (137.8, "twod", "Trong hai chiều, độ xoáy chỉ bị dòng chảy mang đi và khuếch tán: omega chấm bằng nu nhân Laplace của omega. Giá trị lớn nhất của độ xoáy không thể tăng. Đó là lý do bài toán hai chiều đã được giải trọn vẹn: nghiệm trơn tồn tại mãi mãi."),
    (156.0, "stretch", "Trong ba chiều có thêm một số hạng: omega nhân gradient của u. Đó là kéo giãn xoáy. Một ống xoáy bị kéo dài thì mảnh lại, và quay nhanh hơn, như vận động viên trượt băng thu tay lại. Độ xoáy nhân diện tích mặt cắt được giữ nguyên, nên diện tích giảm mười lần thì độ xoáy tăng mười lần. Chưa ai chứng minh được độ xoáy không thể bùng nổ đến vô hạn trong thời gian hữu hạn. Đó là trái tim của bài toán Thiên niên kỷ."),
    (187.6, "summary", "Tóm lại. Độ xoáy là đạo hàm của v theo x trừ đạo hàm của u theo y, gấp đôi tốc độ tự quay. Không nén nghĩa là độ phân kỳ bằng không. Từ đó năng lượng chỉ giảm. Trong hai chiều độ xoáy bị kiểm soát, trong ba chiều kéo giãn xoáy có thể làm nó tăng."),
    (207.5, "puzzle", "Câu đố: với dòng u bằng x, v bằng trừ y, hãy tính độ phân kỳ và độ xoáy. Một hình vuông nhỏ sẽ biến thành hình gì?"),
]
