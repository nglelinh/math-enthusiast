"""Lời dẫn tiếng Việt cho reel handshake_euler.py (handshake-euler_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Sáu người trong một buổi tiệc, mỗi đường nối là một cái bắt tay. Bậc của một đỉnh là số cái bắt tay của người đó. Nếu cộng bậc của tất cả mọi người, ta được bao nhiêu? Câu trả lời không phụ thuộc ai bắt tay ai."),
    (17.0, "count", "Mẹo đếm hai lần. Mỗi cái bắt tay có hai đầu, mỗi đầu thuộc về một người. Cắt mỗi cạnh làm đôi và gửi mỗi nửa về đỉnh của nó. Mỗi cạnh góp đúng hai vào tổng bậc. Mười cạnh cho tổng bậc bằng hai mươi."),
    (33.5, "lemma", "Đó là bổ đề bắt tay: tổng bậc của mọi đỉnh bằng hai lần số cạnh. Hệ quả: số đỉnh có bậc lẻ luôn là số chẵn. Vì tổng các bậc chẵn là số chẵn, nên phần còn lại, tổng các bậc lẻ, cũng phải chẵn, và muốn vậy thì số các số lẻ phải chẵn."),
    (53.4, "seven", "Thử áp dụng: bảy người, có thể mỗi người bắt tay đúng ba người khác không? Tổng bậc sẽ là bảy nhân ba bằng hai mươi mốt, một số lẻ. Nhưng tổng bậc phải bằng hai lần số cạnh, là số chẵn. Vậy không thể, dù ta thử vẽ cách nào."),
    (71.6, "euler", "Chuyển sang đồ thị phẳng, vẽ được trên mặt phẳng mà các cạnh không cắt nhau. Đếm số đỉnh V, số cạnh E và số miền F, tính cả miền vô hạn bên ngoài. Ở đây sáu trừ mười cộng sáu bằng hai. Công thức Euler nói V trừ E cộng F luôn bằng hai với mọi đồ thị phẳng liên thông."),
    (93.2, "cycle", "Chứng minh bằng cách rút gọn từng bước mà không làm thay đổi V trừ E cộng F. Bước một: xoá một cạnh nằm trên chu trình. Hai miền hai bên cạnh đó nhập làm một. E giảm một, F giảm một, nên hiệu không đổi. Lặp lại cho đến khi không còn chu trình."),
    (113.0, "tree", "Giờ đồ thị là một cây, chỉ còn một miền. Bước hai: xoá một lá cùng cạnh nối với nó. V giảm một, E giảm một, hiệu vẫn không đổi. Cuối cùng còn một đỉnh, không cạnh, một miền: một trừ không cộng một bằng hai. Vì mọi bước giữ nguyên giá trị, ban đầu nó cũng bằng hai."),
    (134.3, "bound", "Từ công thức Euler suy ra một giới hạn về số cạnh. Mỗi miền được bao bởi ít nhất ba cạnh, mỗi cạnh giáp hai miền, nên ba F không quá hai E. Thay F bằng hai trừ V cộng E. Khai triển, chuyển vế, ta được E không quá ba V trừ sáu."),
    (153.5, "k5", "Áp dụng cho K năm, năm đỉnh nối đôi một. Có mười cạnh, nhưng giới hạn chỉ cho phép ba nhân năm trừ sáu bằng chín. Mười lớn hơn chín, nên K năm không phẳng: vẽ cách nào cũng có hai cạnh cắt nhau."),
    (169.3, "k33", "Bài toán ba nhà và ba nguồn điện, nước, ga là đồ thị K ba ba. Đồ thị này không có tam giác, nên mỗi miền cần ít nhất bốn cạnh. Lặp lại phép biến đổi, ta được E không quá hai V trừ bốn, tức là tám. Nhưng K ba ba có chín cạnh. Vậy không thể nối mà không cắt nhau."),
    (191.5, "solids", "Công thức Euler còn đúng cho các khối đa diện lồi. Khối bốn mặt: bốn trừ sáu cộng bốn. Lập phương: tám trừ mười hai cộng sáu. Khối tám mặt, mười hai mặt, hai mươi mặt: tất cả đều bằng hai."),
    (206.4, "summary", "Tóm lại. Đếm hai lần: tổng bậc bằng hai lần số cạnh, nên số đỉnh bậc lẻ là chẵn. Rút gọn mà giữ bất biến: V trừ E cộng F bằng hai. Kết hợp với đếm cạnh quanh miền: E không quá ba V trừ sáu, nên K năm và K ba ba không phẳng."),
    (225.3, "puzzle", "Câu đố: một đồ thị phẳng đơn có mười đỉnh thì có nhiều nhất bao nhiêu cạnh? Và nếu mọi đỉnh có bậc ít nhất sáu thì sao?"),
]
