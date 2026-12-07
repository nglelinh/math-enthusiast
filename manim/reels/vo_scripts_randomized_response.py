"""Lời dẫn tiếng Việt cho reel randomized_response.py (randomized-response-privacy_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Bạn muốn biết bao nhiêu phần trăm sinh viên từng gian lận khi thi. Nếu hỏi thẳng, ít ai dám trả lời thật, vì câu trả lời có thể bị lộ. Làm sao để vừa có số liệu đúng, vừa bảo đảm không ai bị lộ? Câu trả lời là tung đồng xu, và nó dẫn tới khái niệm quyền riêng tư vi phân."),
    (22.5, "coin", "Quy tắc như sau. Mỗi người tung đồng xu thứ nhất mà không cho ai thấy. Nếu ra ngửa, người đó trả lời thật. Nếu ra sấp, người đó tung đồng xu thứ hai và trả lời Có nếu ngửa, Không nếu sấp, bất kể sự thật. Khi nghe một người nói Có, ta không biết đó là sự thật hay chỉ là kết quả của đồng xu. Người trả lời luôn có lý do để chối, vì một nửa số câu trả lời là do đồng xu quyết định."),
    (53.7, "crowd", "Thử với bốn trăm sinh viên, trong đó hai mươi phần trăm thật sự từng gian lận. Mỗi người tung xu và trả lời. Các câu trả lời Có xuất hiện khắp nơi, không chỉ ở những người gian lận. Tỉ lệ Có kỳ vọng là một phần tư cộng một nửa tỉ lệ thật. Đếm xong, ta đảo công thức để ước lượng tỉ lệ thật, và được con số rất gần hai mươi phần trăm."),
    (80.6, "ratio", "Riêng tư đến mức nào? Nếu bạn thật sự gian lận, xác suất bạn trả lời Có là ba phần tư. Nếu không gian lận, xác suất đó vẫn là một phần tư. Tỉ số giữa hai xác suất này không vượt quá ba. Đó chính là định nghĩa quyền riêng tư vi phân với tham số epsilon bằng lôga tự nhiên của ba, khoảng một phẩy một. Epsilon càng nhỏ, câu trả lời càng ít tiết lộ về từng người."),
    (108.8, "accuracy", "Cái giá là độ chính xác. Lặp lại cuộc khảo sát ba mươi lần với một trăm người, các ước lượng dao động rộng. Với một nghìn người, chúng gom lại gần hơn. Với mười nghìn người, gần như trùng với hai mươi phần trăm. Sai số giảm theo một chia căn của n. Riêng tư cho từng người, nhưng vẫn chính xác cho cả tập thể."),
    (132.3, "dwork", "Năm hai nghìn không trăm lẻ sáu, Dwork, McSherry, Nissim và Smith định nghĩa chính xác quyền riêng tư vi phân và đưa ra cơ chế cộng nhiễu Laplace. Ngày nay, Apple, Google và Cục điều tra dân số Hoa Kỳ năm hai nghìn hai mươi đều dùng nó. Đây là ví dụ hiếm hoi khi một định nghĩa toán học trở thành tiêu chuẩn công nghiệp. Ý tưởng cốt lõi vẫn giống hệt trò tung đồng xu ở trên."),
    (160.2, "summary", "Tóm lại. Tung xu che câu trả lời của từng người. Tỉ số xác suất không vượt quá ba, nên epsilon bằng lôga của ba. Đảo công thức cho ta ước lượng đúng của cả nhóm. Và sai số giảm theo một chia căn của số người tham gia."),
    (177.7, "puzzle", "Câu đố: nếu đồng xu thứ nhất cho trả lời thật với xác suất ba phần tư thay vì một nửa, thì epsilon bằng bao nhiêu?"),
]
