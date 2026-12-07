"""Lời dẫn tiếng Việt cho reel hofstadter_butterfly.py (hofstadter-butterfly_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Một electron nhảy trên lưới ô vuông, và có một từ trường xuyên qua mặt phẳng. Mỗi ô vuông chứa một lượng từ thông theta. Khi electron đi một vòng quanh một ô, hàm sóng của nó nhận thêm một pha bằng hai pi theta. Chiếc đồng hồ nhỏ đi theo electron cho thấy pha đó. Pha này không phụ thuộc electron đi nhanh hay chậm, chỉ phụ thuộc từ thông bị bao quanh."),
    (25.9, "noncomm", "Gọi U là bước sang phải và V là bước lên trên. Đi phải rồi lên, hay lên rồi phải, ta tới cùng một điểm nhưng pha khác nhau. Vì vậy U V bằng e mũ hai pi i theta nhân V U. Đây là quan hệ định nghĩa của xuyến không giao hoán, một trong những ví dụ đầu tiên của hình học không giao hoán."),
    (49.4, "bands", "Phổ năng lượng phụ thuộc rất nhạy vào theta. Khi theta bằng không, phổ là một dải liền từ trừ bốn đến bốn. Khi theta bằng một phần hai, phổ tách thành hai dải. Khi theta bằng một phần ba, ba dải. Với theta bằng p trên q tối giản, phổ có q dải."),
    (68.6, "butterfly", "Bây giờ vẽ phổ cho mọi theta từ không đến một, với năng lượng trên trục dọc. Hình hiện ra là con bướm Hofstadter. Mỗi phần nhỏ của nó lại chứa các bản sao thu nhỏ của cả hình. Với theta vô tỉ, phổ là một tập Cantor: không chứa khoảng nào, nhưng không đếm được. Cho một vạch dọc quét qua: tại mỗi theta, các chấm sáng trên vạch chính là phổ. Dừng ở theta bằng một phần ba, ta thấy lại đúng ba dải như lúc nãy. Hofstadter tìm ra hình này năm một chín bảy sáu, khi còn là nghiên cứu sinh, bằng một máy tính bỏ túi."),
    (107.2, "gaps", "Các khe trống trong con bướm được đánh số bằng số nguyên. Định lý gán nhãn khe nói rằng mật độ trạng thái trong mỗi khe có dạng m cộng n theta với m, n nguyên. Số n chính là độ dẫn Hall lượng tử, một số Chern. Connes dùng hình học không giao hoán để giải thích vì sao những số này phải nguyên."),
    (130.1, "connes", "Ý tưởng lớn của Connes là đọc hình học từ một bộ ba phổ: một đại số, một không gian Hilbert và một toán tử Dirac. Khoảng cách giữa hai điểm là giá lớn nhất của chênh lệch f giữa hai điểm, với điều kiện giao hoán tử của D và f có chuẩn không quá một. Trên đường thẳng, hàm tối ưu dốc đúng một đơn vị, và ta nhận lại khoảng cách quen thuộc. Điểm hay là công thức này chỉ dùng đại số và toán tử, không cần điểm, nên vẫn dùng được cho xuyến không giao hoán."),
    (164.9, "summary", "Tóm lại. Từ trường làm các bước nhảy không giao hoán: U V bằng pha nhân V U. Phổ tách thành q dải khi theta bằng p trên q, và vẽ theo theta ta được con bướm Hofstadter. Các khe mang nhãn nguyên, chính là độ dẫn Hall. Và hình học có thể đọc ra từ phổ."),
    (185.1, "puzzle", "Câu đố: với theta bằng một phần năm, phổ năng lượng có bao nhiêu dải?"),
]
