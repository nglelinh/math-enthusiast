"""Lời dẫn tiếng Việt cho reel sat_to_3color.py (sat-to-3color-gadget_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Bài toán ba màu: tô các đỉnh của đồ thị bằng ba màu sao cho hai đỉnh kề nhau luôn khác màu. Tam giác thì tô được. Nhưng đồ thị bốn đỉnh nối đôi một với nhau thì không: thử kiểu gì, đỉnh cuối cùng cũng hết màu. Karp năm một nghìn chín trăm bảy mươi hai chứng minh bài này khó ngang SAT, bằng một phép quy dẫn. Ta sẽ dựng phép quy dẫn đó."),
    (26.5, "palette", "Bước một: dựng một tam giác bảng màu với ba đỉnh Đúng, Sai và Nền. Ba đỉnh này phải nhận ba màu khác nhau, nên ta gọi tên màu theo chúng. Bước hai: với mỗi biến, tạo hai đỉnh x và không x, nối với nhau và cùng nối với đỉnh Nền. Như vậy mỗi cặp phải nhận một màu Đúng và một màu Sai: đúng là một phép gán giá trị cho biến."),
    (52.4, "orgate", "Bước ba: cổng hoặc. Tam giác nhỏ với hai đỉnh vào nối với hai literal a và b. Nếu cả a và b đều Sai, hai đỉnh vào phải nhận Đúng và Nền, nên đỉnh ra bị ép thành Sai. Nếu ít nhất một literal Đúng, đỉnh ra có thể là Đúng. Đỉnh ra hoạt động như a hoặc b."),
    (73.6, "full", "Ghép hai cổng hoặc cho mệnh đề x một hoặc không x hai hoặc x ba, rồi nối đỉnh ra cuối cùng với Sai và Nền, buộc nó phải là Đúng. Bây giờ thử cả tám phép gán. Bảy phép gán làm mệnh đề đúng, và đồ thị tô được ba màu. Chỉ một phép gán làm mệnh đề sai: x một Sai, x hai Đúng, x ba Sai. Khi đó đỉnh ra bị ép thành Sai nhưng lại nối với Sai, nên không tô được."),
    (103.4, "theorem", "Kết luận: công thức thỏa được khi và chỉ khi đồ thị tô được ba màu. Đồ thị có ba cộng hai n cộng sáu m đỉnh, với n biến và m mệnh đề, nên dựng trong thời gian đa thức. Vậy nếu có thuật toán nhanh cho bài ba màu, ta có thuật toán nhanh cho SAT. Bài ba màu là NP-đầy đủ. Chú ý chiều của phép quy dẫn: ta biến SAT thành ba màu, chứ không phải ngược lại. Chiều đó mới chứng tỏ ba màu là bài khó."),
    (135.3, "karp", "Cook và Levin chứng minh SAT là NP-đầy đủ. Karp nhân rộng kết quả bằng chuỗi quy dẫn: từ SAT sang ba SAT, rồi sang tô màu, clique, phủ đỉnh, tổng tập con, chu trình Hamilton và nhiều bài khác. Tổng cộng hai mươi mốt bài, tất cả cùng khó như nhau. Nếu giải nhanh được một bài, ta giải nhanh được tất cả. Đến nay chưa ai tìm được thuật toán như vậy, và cũng chưa ai chứng minh được là không có."),
    (164.5, "summary", "Tóm lại. Tam giác bảng màu đặt tên cho ba màu. Mỗi cặp đỉnh biến là một phép gán. Cổng hoặc dựng bằng tam giác. Công thức thỏa được khi và chỉ khi đồ thị tô được ba màu. Và đồ thị chỉ lớn cỡ đa thức."),
    (181.4, "puzzle", "Câu đố: với mười biến và hai mươi mệnh đề, đồ thị có bao nhiêu đỉnh?"),
]
