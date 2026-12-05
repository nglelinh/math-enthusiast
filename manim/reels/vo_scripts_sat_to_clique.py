"""Lời dẫn tiếng Việt cho reel sat_to_clique.py (sat-to-clique_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Đây là một công thức logic với ba biến x, y, z. Mỗi ngoặc là một mệnh đề, và mệnh đề đúng khi có ít nhất một chữ đúng. Câu hỏi: có cách gán đúng sai nào làm cả ba mệnh đề cùng đúng không? Kiểm tra một cách gán thì rất nhanh. Nhưng để tìm, có thể phải thử hai mũ n cách. Với một trăm biến, đó là khoảng mười mũ ba mươi cách."),
    (26.5, "search", "Thử lần lượt tám cách gán cho ba biến. Ở mỗi dòng, ta xem từng mệnh đề có chữ nào đúng không. Chấm xanh là mệnh đề đúng, chấm đỏ là mệnh đề sai. Dòng nào cả ba chấm đều xanh là cách gán thỏa mãn, ví dụ x đúng, y sai, z sai."),
    (45.7, "vertices", "Giờ ta biến bài toán logic thành bài toán đồ thị. Biến đổi một: mỗi chữ trong mỗi mệnh đề trở thành một đỉnh. Có ba mệnh đề, mỗi mệnh đề ba chữ, nên có chín đỉnh, xếp thành ba nhóm."),
    (60.4, "edges", "Biến đổi hai: nối hai đỉnh khi chúng nằm ở hai nhóm khác nhau và không mâu thuẫn. Mâu thuẫn nghĩa là một đỉnh là x, đỉnh kia là phủ định của x, vì hai chữ đó không thể cùng đúng. Các cặp mâu thuẫn bị gạch đỏ rồi bỏ đi. Trong cùng một nhóm thì không nối."),
    (80.8, "claim", "Phát biểu chính: công thức thỏa được khi và chỉ khi đồ thị có một clique gồm k đỉnh, với k là số mệnh đề. Clique là một tập đỉnh mà hai đỉnh bất kỳ trong đó đều được nối với nhau."),
    (96.4, "forward", "Chiều thuận. Lấy cách gán x đúng, y sai, z sai. Trong mỗi mệnh đề, chọn một chữ đúng: x, phủ định y, và x. Các chữ cùng đúng thì không thể mâu thuẫn, và chúng nằm ở ba nhóm khác nhau, nên đôi một được nối. Ta được một tam giác, tức một clique cỡ ba."),
    (116.6, "backward", "Chiều ngược. Giả sử có một clique cỡ k. Trong một nhóm không có cạnh nào, nên clique lấy đúng một đỉnh ở mỗi nhóm. Các đỉnh trong clique không mâu thuẫn nhau, nên ta gán cho tất cả chúng là đúng cùng một lúc. Khi đó mỗi mệnh đề có một chữ đúng, và công thức được thỏa mãn."),
    (138.4, "size", "Phép biến đổi này chạy nhanh. Với k mệnh đề, đồ thị có ba k đỉnh và không quá chín nhân k nhân k trừ một chia hai cạnh. Kích thước tăng theo đa thức, không theo hàm mũ. Ví dụ của ta có chín đỉnh và hai mươi mốt cạnh. Trong khi đó, số cách gán thì tăng gấp đôi mỗi khi thêm một biến."),
    (161.6, "direction", "Chú ý chiều của phép quy dẫn. Ta biến SAT thành CLIQUE. Vậy nếu ai đó có thuật toán nhanh cho CLIQUE, ta giải được SAT nhanh: dựng đồ thị, rồi hỏi thuật toán kia. Vì SAT là NP đầy đủ, CLIQUE cũng khó ít nhất như SAT. Quy dẫn ngược chiều thì không chứng minh được gì về độ khó của CLIQUE."),
    (183.8, "domino", "Dây chuyền còn tiếp tục. Lấy đồ thị bù: nối những cặp chưa nối, xoá những cặp đã nối. Một clique trong đồ thị cũ trở thành một tập độc lập trong đồ thị bù, tức là không có hai đỉnh nào kề nhau. Phần còn lại, ngoài tập độc lập, là một phủ đỉnh: mọi cạnh đều chạm vào nó. Ba bài toán, cùng một độ khó."),
    (207.7, "summary", "Tóm lại. Mỗi chữ thành một đỉnh, nối các chữ không mâu thuẫn ở hai mệnh đề khác nhau. Công thức thỏa được khi và chỉ khi có clique cỡ k. Phép dựng có kích thước đa thức, nên CLIQUE là NP đầy đủ."),
    (223.0, "puzzle", "Câu đố: một công thức có năm mệnh đề, mỗi mệnh đề ba chữ. Đồ thị có bao nhiêu đỉnh, và ta cần tìm clique cỡ bao nhiêu?"),
]
