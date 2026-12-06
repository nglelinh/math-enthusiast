"""Lời dẫn tiếng Việt cho reel fermat_n4_descent.py (fermat-n4-descent_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Phương trình x mũ bốn cộng y mũ bốn bằng z bình phương. Thử vài số nhỏ: một cộng một bằng hai, một cộng mười sáu bằng mười bảy, mười sáu cộng tám mươi mốt bằng chín mươi bảy. Không số nào là bình phương. Fermat khẳng định: không có nghiệm nguyên dương nào. Từ đó suy ra ngay trường hợp số mũ bốn của định lý lớn Fermat."),
    (24.2, "scan", "Ta thử dò theo tam giác Pitago. Mỗi cặp m, n nguyên tố cùng nhau, khác tính chẵn lẻ, cho một bộ ba nguyên thủy: m bình phương trừ n bình phương, hai m n, và m bình phương cộng n bình phương. Ta cần cả hai cạnh góc vuông đều là số chính phương. Mỗi chấm là một bộ ba. Chấm vàng: một cạnh là chính phương. Không có chấm nào có cả hai."),
    (50.4, "setup", "Chứng minh bằng phương pháp lùi vô hạn. Giả sử có nghiệm, và chọn nghiệm có z nhỏ nhất. Khi đó x và y nguyên tố cùng nhau. Viết lại: x bình phương, y bình phương, z là một bộ ba Pitago nguyên thủy. Cho y chẵn. Ta có x bình phương bằng m bình phương trừ n bình phương, y bình phương bằng hai m n, và z bằng m bình phương cộng n bình phương."),
    (77.2, "second", "Dòng đầu viết lại thành x bình phương cộng n bình phương bằng m bình phương. Đây lại là một bộ ba Pitago nguyên thủy. Vì x lẻ nên n chẵn, và tham số hoá cho x bằng r bình phương trừ s bình phương, n bằng hai r s, m bằng r bình phương cộng s bình phương."),
    (98.1, "combine", "Thay vào y bình phương bằng hai m n, ta được y bình phương bằng bốn r s nhân r bình phương cộng s bình phương. Chia bốn: y chia hai, bình phương, bằng r nhân s nhân r bình phương cộng s bình phương. Ba thừa số này đôi một nguyên tố cùng nhau mà tích là số chính phương, nên mỗi thừa số là một số chính phương. Đặt r bằng a bình phương, s bằng b bình phương, và r bình phương cộng s bình phương bằng c bình phương."),
    (130.3, "smaller", "Thay r và s: a mũ bốn cộng b mũ bốn bằng c bình phương. Một nghiệm mới của chính phương trình ban đầu! Nó nhỏ hơn không? Ta có c không vượt quá c bình phương, bằng r bình phương cộng s bình phương, tức là m. Mà m không vượt quá m bình phương, và m bình phương nhỏ hơn m bình phương cộng n bình phương, tức là z. Vậy c nhỏ hơn z."),
    (157.2, "descent", "Mâu thuẫn: z là nhỏ nhất mà ta lại tìm được c nhỏ hơn. Lặp lại, ta được dãy z giảm mãi, mà dãy số nguyên dương giảm mãi thì không thể có. Vậy giả sử sai: phương trình không có nghiệm."),
    (172.4, "consequence", "Hệ quả thứ nhất: x mũ bốn cộng y mũ bốn bằng z mũ bốn cũng vô nghiệm, vì z mũ bốn là bình phương của z bình phương. Đó là trường hợp số mũ bốn của định lý lớn Fermat. Hệ quả thứ hai, cùng cách chứng minh: tam giác vuông có cạnh nguyên không bao giờ có diện tích là số chính phương."),
    (195.2, "summary", "Tóm lại. Giả sử có nghiệm nhỏ nhất. Hai lần tham số hoá Pitago và một lần tách thừa số chính phương cho nghiệm mới nhỏ hơn. Lùi vô hạn dẫn tới mâu thuẫn."),
    (207.2, "puzzle", "Câu đố: vì sao nếu x mũ bốn cộng y mũ bốn bằng z mũ bốn có nghiệm thì x mũ bốn cộng y mũ bốn bằng một bình phương cũng có nghiệm? Nghiệm đó là gì?"),
]
