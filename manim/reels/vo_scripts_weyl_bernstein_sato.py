"""Lời dẫn tiếng Việt cho reel weyl_bernstein_sato.py (weyl-algebra-bernstein-sato_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Hai phép toán đơn giản trên đa thức: nhân với x, và lấy đạo hàm theo x. Thử trên x mũ n. Nhân với x rồi đạo hàm cho n cộng một lần x mũ n. Đạo hàm rồi nhân với x cho n lần x mũ n. Hiệu của hai cách làm luôn bằng chính x mũ n. Vậy đạo hàm nhân x trừ x nhân đạo hàm bằng một. Thứ tự không đổi chỗ được."),
    (26.9, "weyl", "Đại số sinh bởi x và đạo hàm với quan hệ này gọi là đại số Weyl. Mỗi phương trình vi phân tuyến tính là một phần tử của nó. Hàm số e mũ hai x bị triệt tiêu bởi đạo hàm trừ hai. Hàm x mũ ba bị triệt tiêu bởi x đạo hàm trừ ba. Hàm hằng bị triệt tiêu bởi đạo hàm. Kashiwara xem mỗi hàm như một mô-đun trên đại số này, gọi là D-module."),
    (54.4, "bs", "Bây giờ lấy f bằng x bình phương và xét lũy thừa x bình phương mũ s cộng một. Đạo hàm một lần cho hai s cộng hai nhân x mũ hai s cộng một. Đạo hàm lần nữa cho hai s cộng hai nhân hai s cộng một nhân x mũ hai s. Kết quả là một đa thức theo s nhân với f mũ s. Đa thức này, sau khi chuẩn hoá, là s cộng một nhân s cộng một nửa. Đó là hàm b của x bình phương, với hai nghiệm là trừ một và trừ một nửa. Hãy nhớ hai số này, vì chúng sẽ xuất hiện lại ở phần sau."),
    (93.9, "general", "Với x mũ k, dùng toán tử đạo hàm bậc k. Nó cho hàm b là tích của s cộng j chia k, với j chạy từ một đến k. Nghiệm là các số hữu tỉ âm trừ j chia k. Với k bằng một, chỉ có nghiệm trừ một. Với k bằng hai, nghiệm trừ một nửa và trừ một. Với k bằng ba, nghiệm trừ một phần ba, trừ hai phần ba và trừ một. Với k bằng bốn và năm, các nghiệm xếp đều nhau, cách nhau một phần k, từ trừ một phần k đến trừ một. Ta thấy các điểm dày lên dần khi k tăng nhưng không bao giờ vượt ra ngoài đoạn từ trừ một đến không."),
    (136.4, "kashiwara", "Với một đa thức bất kỳ, hàm b Bernstein–Sato là đa thức bậc thấp nhất thoả mãn quan hệ như trên. Kashiwara chứng minh nghiệm của nó luôn là số hữu tỉ âm. Các nghiệm này cho biết hàm f mũ s có cực điểm ở đâu, và chúng là đầu vào của nhiều bất biến kỳ dị. Điều đáng chú ý là kết quả này đúng cho mọi đa thức, kể cả những đa thức rất phức tạp, dù ta thường không thể viết toán tử P ra tường minh. Đây là một ví dụ cho thấy đại số Weyl có thể chứng minh các phát biểu giải tích rất sâu."),
    (175.0, "summary", "Tóm lại. Đạo hàm và nhân x không giao hoán, hiệu của chúng bằng một. Phương trình vi phân là phần tử của đại số Weyl, và hàm là mô-đun trên nó. Với x mũ k, hàm b có nghiệm trừ j chia k. Tổng quát, nghiệm luôn là số hữu tỉ âm."),
    (193.8, "puzzle", "Câu đố: với f bằng x mũ bốn, hàm b có những nghiệm nào?"),
]
