"""Lời dẫn tiếng Việt cho reel expander_walk.py (expander-random-walk-mixing_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Wigderson coi tính ngẫu nhiên là một tài nguyên, giống như thời gian và bộ nhớ. Một công cụ chính để tiết kiệm tài nguyên này là đồ thị giãn. Ta so sánh hai đồ thị cùng hai mươi đỉnh. Đồ thị thứ nhất là một vòng tròn, mỗi đỉnh có hai cạnh. Đồ thị thứ hai là vòng tròn đó cộng thêm mười dây cung ngẫu nhiên, mỗi đỉnh có ba cạnh. Cả hai đều rất thưa."),
    (27.2, "walk", "Thả một quân cờ ở đỉnh số không và cho nó đi ngẫu nhiên. Mỗi bước, với xác suất một nửa nó đứng yên, còn lại nó đi sang một đỉnh kề, chọn đều. Độ sáng của mỗi đỉnh là xác suất quân cờ đang ở đó. Trên vòng tròn, xác suất loang ra rất chậm, chỉ quanh điểm xuất phát. Trên đồ thị có dây cung, sau vài bước xác suất đã phủ khắp đồ thị."),
    (54.1, "tv", "Đo khoảng cách từ phân bố hiện tại tới phân bố đều. Với đồ thị có dây cung, khoảng cách giảm nhanh theo cấp số nhân, và chỉ sau khoảng hai mươi bước đã dưới năm phần trăm. Với vòng tròn, phải mất hơn một trăm bước. Đồ thị thưa nhưng trộn nhanh như vậy gọi là đồ thị giãn."),
    (75.3, "gap", "Tốc độ trộn được quyết định bởi trị riêng lớn thứ hai của ma trận bước đi. Mỗi bước, khoảng cách tới phân bố đều nhân thêm với trị riêng này. Với vòng tròn, nó là không phẩy chín bảy sáu, rất gần một. Với đồ thị giãn, nó là không phẩy tám bảy. Khoảng cách tới một, gọi là khe phổ, càng lớn thì trộn càng nhanh."),
    (99.1, "bits", "Vì sao điều này giúp tiết kiệm ngẫu nhiên? Muốn lấy nhiều mẫu ngẫu nhiên độc lập từ một tập lớn, mỗi mẫu tốn rất nhiều bit. Thay vào đó, chọn một điểm xuất phát rồi đi ngẫu nhiên trên đồ thị giãn: mỗi bước chỉ tốn vài bit để chọn cạnh, nhưng các điểm đi qua hoạt động gần như mẫu độc lập. Đây là cách giảm xác suất sai của thuật toán ngẫu nhiên với rất ít bit."),
    (127.0, "wigderson", "Khó khăn là dựng đồ thị giãn tường minh, không dựa vào may rủi. Reingold, Vadhan và Wigderson đưa ra tích zig-zag, ghép các đồ thị giãn nhỏ thành đồ thị giãn lớn mà bậc vẫn không đổi. Kỹ thuật này về sau giúp Reingold chứng minh bài toán đi được từ đỉnh này đến đỉnh kia giải được chỉ với bộ nhớ lôga. Wigderson nhận giải Abel năm hai nghìn hai mươi mốt và giải Turing năm hai nghìn hai mươi ba."),
    (155.9, "summary", "Tóm lại. Đồ thị giãn thưa nhưng bước đi ngẫu nhiên trộn rất nhanh. Tốc độ trộn được đo bằng khe phổ. Đi bộ trên đồ thị giãn cho mẫu gần độc lập với rất ít bit ngẫu nhiên. Và tích zig-zag dựng được đồ thị giãn một cách tường minh."),
    (174.1, "puzzle", "Câu đố: nếu mỗi bước khoảng cách nhân với không phẩy tám bảy, cần khoảng bao nhiêu bước để khoảng cách giảm đi một trăm lần?"),
]
