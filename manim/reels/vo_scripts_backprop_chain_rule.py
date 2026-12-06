"""Lời dẫn tiếng Việt cho reel backprop_chain_rule.py (backprop-chain-rule_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Huấn luyện một mô hình là đi xuống dốc của hàm mất mát. Mỗi bước, ta lấy tham số trừ đi eta nhân gradient. Gradient chỉ cho ta hướng dốc nhất. Vấn đề là mô hình có thể có một tỉ tham số, nên ta cần một tỉ đạo hàm riêng. Làm sao tính được nhanh? Câu trả lời là quy tắc chuỗi, sắp xếp khéo trên một đồ thị tính toán."),
    (25.2, "forward", "Ta lấy một mạng nhỏ làm ví dụ. Đầu vào x bằng hai. Đại lượng a bằng w một nhân x cộng b một, với w một bằng một và b một bằng âm không phẩy năm, nên a bằng một phẩy năm. Rồi h bằng a bình phương, bằng hai phẩy hai lăm. Đầu ra y bằng w hai nhân h, với w hai bằng không phẩy tám, nên y bằng một phẩy tám. Mục tiêu là một, và mất mát L bằng y trừ t, bình phương, bằng không phẩy sáu mươi bốn. Đây là lượt chạy tiến."),
    (59.1, "local", "Bây giờ viết đạo hàm cục bộ cho từng mũi tên, mỗi cái chỉ dính hai nút kề nhau. Đạo hàm của L theo y bằng hai nhân y trừ t, bằng một phẩy sáu. Đạo hàm của y theo h bằng w hai, bằng không phẩy tám. Đạo hàm của h theo a bằng hai a, bằng ba. Mỗi đạo hàm cục bộ này tính được ngay bằng một phép nhân nhỏ."),
    (84.0, "backward", "Lượt chạy ngược. Bắt đầu từ cuối, đạo hàm của L theo y là một phẩy sáu. Nhân với không phẩy tám, được đạo hàm theo h bằng một phẩy hai tám. Nhân với ba, được đạo hàm theo a bằng ba phẩy tám tư. Cuối cùng nhân với x bằng hai, ta có đạo hàm theo w một bằng bảy phẩy sáu tám. Đạo hàm theo b một bằng ba phẩy tám tư, và đạo hàm theo w hai bằng một phẩy sáu nhân hai phẩy hai lăm, bằng ba phẩy sáu."),
    (116.2, "chain", "Đó chính là quy tắc chuỗi. Đạo hàm của L theo w một bằng tích của các đạo hàm cục bộ dọc đường đi từ L về w một: một phẩy sáu, nhân không phẩy tám, nhân ba, nhân hai, bằng bảy phẩy sáu tám. Điều quan trọng là các tích dở dang được dùng lại cho nhiều tham số, nên không phải tính lại từ đầu."),
    (139.8, "check", "Kiểm tra bằng cách nhích thử. Nhích w một lên một phần nghìn rồi xuống một phần nghìn, chạy tiến cả hai lần, lấy hiệu hai mất mát chia cho hai phần nghìn, ta được bảy phẩy sáu tám. Với b một và w hai cũng vậy. Ba con số của lượt chạy ngược khớp với đạo hàm số tới hai chữ số thập phân. Quy tắc chuỗi cho kết quả chính xác, không phải xấp xỉ."),
    (166.6, "cost", "Vì sao cách này nhanh? Nếu nhích từng tham số một, với n tham số ta phải chạy tiến n cộng một lần. Với backprop, ta chỉ chạy tiến một lần và chạy ngược một lần, chi phí chỉ cỡ ba lượt chạy tiến, dù có mười, một nghìn, hay một tỉ tham số."),
    (185.8, "descent", "Có gradient rồi thì đi xuống. Với eta bằng không phẩy không một, w một mới là một trừ không phẩy không một nhân bảy phẩy sáu tám, bằng không phẩy chín hai ba hai. Lặp lại vài lần, mất mát giảm từ không phẩy sáu bốn xuống gần không. Mỗi vòng là một lượt chạy tiến và một lượt chạy ngược."),
    (207.7, "summary", "Tóm lại. Mất mát là hàm hợp của nhiều hàm đơn giản. Quy tắc chuỗi nhân các đạo hàm cục bộ dọc đồ thị. Chạy ngược một lần cho trọn bộ đạo hàm riêng. Và gradient descent dùng chúng để đi xuống."),
    (222.3, "puzzle", "Câu đố: giữ nguyên mọi thứ, nhưng đổi w hai thành không phẩy năm. Đạo hàm của L theo w một bây giờ bằng bao nhiêu?"),
]
