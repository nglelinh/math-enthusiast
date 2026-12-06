"""Lời dẫn tiếng Việt cho reel ml_union_bound.py (ml-union-bound-overfit_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Bốn mươi mẫu, nhãn là tung đồng xu. Một bộ phân loại đoán bừa có sai số thật bằng không phẩy năm. Nhưng trên bốn mươi mẫu, sai số đo được dao động quanh không phẩy năm với độ lệch chuẩn khoảng không phẩy không tám. Mẫu càng nhỏ, con số đo được càng không đáng tin."),
    (20.2, "hoeffding", "Bất đẳng thức Hoeffding nói rõ mức dao động đó. Xác suất sai số đo được lệch khỏi sai số thật quá epsilon không vượt quá hai nhân e mũ trừ hai n epsilon bình phương. Với epsilon bằng không phẩy một, bốn mươi mẫu cho cận khoảng chín mươi phần trăm, rất yếu. Hai trăm mẫu cho ba phẩy bảy phần trăm. Một nghìn mẫu cho cận cỡ mười mũ trừ chín."),
    (45.7, "select", "Bây giờ thử nhiều bộ phân loại và chọn cái tốt nhất trên mẫu. Cả nghìn bộ đều đoán bừa, sai số thật vẫn là không phẩy năm. Nhưng chọn cái tốt nhất trong mười bộ, trong một nghìn bộ, trong một trăm nghìn bộ, sai số đo được rơi xuống rất thấp. Ta tưởng đã học được, trong khi chỉ là chọn may mắn."),
    (68.6, "union", "Cận hợp giải thích hiện tượng này. Xác suất có ít nhất một bộ phân loại bị đánh giá lệch không vượt quá tổng xác suất của từng bộ. Mỗi bộ cho hai e mũ trừ hai n epsilon bình phương, vậy tổng là H nhân con số đó. Đặt tổng bằng delta rồi giải ra epsilon. Kết quả: epsilon bằng căn của logarit của hai H chia delta, chia hai n."),
    (93.8, "gap", "Hãy so sánh cận với thực nghiệm, ở n bằng bốn mươi và delta bằng không phẩy không năm. Với một bộ, cận là không phẩy hai mốt. Với mười bộ, không phẩy hai bảy. Với một nghìn bộ, không phẩy ba sáu. Với một trăm nghìn bộ, không phẩy bốn bốn. Khoảng cách giữa sai số đo được và sai số thật đúng là nằm dưới các cận này."),
    (118.3, "samples", "Đảo lại, ta hỏi cần bao nhiêu mẫu. Giải ra n lớn hơn hoặc bằng logarit của hai H chia delta, chia hai epsilon bình phương. Với epsilon không phẩy một và delta không phẩy không năm, một nghìn bộ cần năm trăm ba mươi mẫu. Một triệu bộ cần tám trăm bảy sáu. Một tỉ bộ cần một nghìn hai trăm hai mốt. Số mẫu chỉ tăng theo logarit của kích thước lớp."),
    (144.2, "capacity", "Đó là lý do ta phải hạn chế lớp hàm. Số mẫu cần thiết tăng theo logarit của H, tức theo số bit để mô tả một hàm trong lớp. Với lớp vô hạn thì cận này vô nghĩa, và ta cần một thước đo khác về sức chứa, như số chiều VC hay độ phức tạp Rademacher."),
    (164.7, "summary", "Tóm lại. Sai số trên mẫu là ước lượng nhiễu của sai số thật. Hoeffding cho cận cho từng hàm, cận hợp mở rộng ra cả lớp với cái giá là logarit H. Chọn tốt nhất trên mẫu luôn lạc quan. Và số mẫu cần chỉ tăng theo logarit của lớp."),
    (182.3, "puzzle", "Câu đố: lớp có một triệu hàm, epsilon bằng không phẩy một, delta bằng không phẩy không năm, cần ít nhất bao nhiêu mẫu?"),
]
