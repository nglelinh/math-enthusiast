"""Lời dẫn tiếng Việt cho reel rp2_betti.py (rational-betti-rp2_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Mặt phẳng xạ ảnh là hình tròn mà ta dán mỗi điểm trên biên với điểm đối xứng. Biên đi qua cạnh a hai lần cùng chiều. Vòng a là một vòng kín trong mặt phẳng xạ ảnh. Đi hai lần thì nó bao quanh cả cái đĩa, nên hai a bằng không. Vậy a không bằng không, nhưng gấp đôi nó thì bằng không: đó là phần tử xoắn bậc hai."),
    (25.2, "mesh", "Để tính được, ta chia mặt phẳng xạ ảnh thành tam giác. Cách nhỏ nhất dùng sáu đỉnh. Một đỉnh ở giữa, nối với năm đỉnh của ngũ giác, cho năm tam giác trong. Năm tam giác còn lại dùng các đường chéo. Tổng cộng sáu đỉnh, mười lăm cạnh, mười tam giác, và đặc trưng Euler là sáu trừ mười lăm cộng mười, bằng một."),
    (48.4, "edges", "Kiểm tra: mỗi cạnh nằm đúng trong hai tam giác, như một mặt kín. Nhưng không thể chọn chiều cho mười tam giác sao cho mọi cạnh được đi theo hai hướng ngược nhau. Mặt phẳng xạ ảnh không định hướng được. Điều này quyết định kết quả khi ta tính đồng điều."),
    (67.2, "betti", "Bây giờ lập ma trận biên và tính hạng. Số Betti bằng số cạnh trừ hạng của hai ma trận biên, tính tương ứng cho từng bậc. Trên trường số hữu tỉ, các số Betti là một, không, không. Trên trường hai phần tử, các số Betti là một, một, một. Cùng một hình, nhưng đổi hệ số thì đồng điều thay đổi. Trên trường hai phần tử, tổng mười tam giác có biên bằng không, vì mỗi cạnh được tính hai lần và hai bằng không. Còn trên số hữu tỉ, dấu không triệt tiêu được nên chu trình đó không tồn tại."),
    (103.1, "torsion", "Giải thích bằng phần tử xoắn. Nhóm đồng điều bậc một của mặt phẳng xạ ảnh là Z chia hai. Nhân với số hữu tỉ thì Z chia hai biến mất, nên b một bằng không. Trên trường hai phần tử thì Z chia hai vẫn còn, và nó còn kéo theo một lớp ở bậc hai. Số hữu tỉ làm mất toàn bộ phần xoắn. Nói cách khác, hệ số hữu tỉ chỉ hỏi có chu trình nào không phải là biên, còn hệ số hai phần tử hỏi thêm: có chu trình nào mà gấp đôi nó thì là biên."),
    (138.3, "sullivan", "Đây là ý tưởng nền của đồng luân hữu tỉ mà Sullivan phát triển. Ta cho phép chia cho mọi số nguyên, nên bỏ qua xoắn. Phần còn lại hoá thành đại số: mô hình tối thiểu của Sullivan là một đại số vi phân phân bậc nắm được toàn bộ dạng hữu tỉ của không gian."),
    (158.5, "summary", "Tóm lại. Mặt phẳng xạ ảnh có sáu đỉnh, mười lăm cạnh, mười mặt, đặc trưng Euler bằng một. Trên số hữu tỉ, Betti là một, không, không. Trên trường hai phần tử, Betti là một, một, một. Chênh lệch này đến từ phần xoắn Z chia hai."),
    (175.1, "puzzle", "Câu đố: mặt xuyến có đặc trưng Euler bằng không. Số Betti của nó trên số hữu tỉ và trên trường hai phần tử có khác nhau không?"),
]
