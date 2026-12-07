"""Lời dẫn tiếng Việt cho reel conv_feature_map.py (conv-filter-feature-map_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Mạng tích chập của LeCun là ý tưởng toán học đứng sau thị giác máy tính hiện đại. Ta bắt đầu với một ảnh nhỏ mười nhân mười điểm ảnh, vẽ một hình chữ L sáng trên nền tối. Máy tính chỉ thấy một bảng số: số một là sáng, số không là tối. Làm sao để máy tìm ra các cạnh của hình?"),
    (22.5, "slide", "Ta dùng một bộ lọc ba nhân ba, gọi là nhân tích chập. Đặt nó lên một góc ảnh, nhân từng ô với trọng số tương ứng rồi cộng lại, được một số. Trượt bộ lọc sang phải một ô, làm lại. Cứ thế quét hết ảnh, ta được bản đồ đặc trưng tám nhân tám. Bộ lọc này có cột âm bên trái, cột dương bên phải, nên nó sáng lên ở cạnh dọc nơi ảnh chuyển từ tối sang sáng, và tối đi ở cạnh ngược lại."),
    (53.4, "horiz", "Đổi sang bộ lọc nằm ngang, với hàng âm ở trên và hàng dương ở dưới. Bây giờ các cạnh ngang sáng lên, còn cạnh dọc thì biến mất. Mỗi bộ lọc là một câu hỏi nhỏ đặt cho mọi vị trí của ảnh: chỗ này có cạnh dọc không, có cạnh ngang không. Một lớp tích chập dùng nhiều bộ lọc cùng lúc."),
    (75.9, "pool", "Sau đó, hàm ReLU giữ lại các giá trị dương và đặt các giá trị âm bằng không. Tiếp theo, gộp cực đại: chia bản đồ thành các khối hai nhân hai, mỗi khối chỉ giữ số lớn nhất. Bản đồ tám nhân tám co lại còn bốn nhân bốn, nhưng vẫn giữ được thông tin cạnh nằm ở vùng nào."),
    (97.4, "share", "Vì sao tích chập hiệu quả? Một lớp nối đầy đủ từ một trăm điểm ảnh sang sáu mươi tư đầu ra cần sáu nghìn bốn trăm trọng số. Lớp tích chập chỉ cần chín trọng số, dùng chung cho mọi vị trí. Hơn nữa, nếu dịch ảnh sang phải một ô, bản đồ đặc trưng cũng dịch sang phải đúng một ô. Tính chất này gọi là đồng biến với phép dịch, và đó là thiên kiến quy nạp phù hợp cho ảnh."),
    (126.6, "trio", "Giải Turing năm hai nghìn mười tám vinh danh ba người. LeCun với mạng tích chập, dùng để đọc chữ số viết tay từ cuối thập niên tám mươi. Hinton với lan truyền ngược và mạng sâu. Bengio với biểu diễn và mô hình ngôn ngữ. Cả ba cùng chứng minh rằng ghép nhiều lớp đơn giản như thế này rồi học trọng số từ dữ liệu là đủ để giải những bài toán nhận dạng rất khó."),
    (153.8, "summary", "Tóm lại. Tích chập trượt một bộ lọc nhỏ trên ảnh và cho ra bản đồ đặc trưng. Mỗi bộ lọc phát hiện một kiểu chi tiết. ReLU và gộp cực đại làm gọn thông tin. Chia sẻ trọng số giảm số tham số từ hàng nghìn xuống còn chín, và giữ được tính đồng biến với phép dịch."),
    (174.7, "puzzle", "Câu đố: ảnh hai mươi tám nhân hai mươi tám, bộ lọc năm nhân năm, không đệm biên. Bản đồ đặc trưng có kích thước bao nhiêu?"),
]
