"""Lời dẫn tiếng Việt cho reel path_sum_heat.py (path-sum-heat-kernel_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Tích phân đường của Feynman nói rằng để đi từ điểm này đến điểm kia, hạt đi theo mọi đường cùng một lúc, và ta cộng đóng góp của tất cả các đường. Hãy thử phiên bản đơn giản nhất. Mỗi bước, một hạt nhảy sang trái hoặc sang phải. Thả rất nhiều đường đi như vậy, và đếm xem chúng kết thúc ở đâu."),
    (22.9, "count", "Số đường đi n bước kết thúc ở vị trí k bằng một hệ số nhị thức: chọn bao nhiêu bước đi sang phải. Đó chính là các số trong tam giác Pascal. Mỗi số bằng tổng hai số phía trên, vì đường đến một điểm phải đi qua một trong hai điểm kề trước đó."),
    (42.7, "limit", "Khi số bước tăng lên và ta co thang đo lại cho hợp lý, các cột nhị thức tiến đến một đường cong chuông. Đó là nhân nhiệt, nghiệm cơ bản của phương trình truyền nhiệt. Tổng trên tất cả các đường đi rời rạc đã hội tụ về một hàm rất cụ thể."),
    (61.9, "wiener", "Giới hạn của các đường đi ngẫu nhiên là chuyển động Brown. Wiener chứng minh rằng có một độ đo xác suất thật sự trên không gian các đường đi liên tục. Nhưng các đường này rất gồ ghề. Phóng to một đoạn, nó vẫn gồ ghề như cũ. Hầu hết các đường liên tục nhưng không khả vi ở bất kỳ đâu."),
    (84.1, "phase", "Feynman không cộng xác suất mà cộng các số phức có độ dài một, với pha bằng tác dụng chia hằng số Planck. Hãy xem trong trường hợp một chiều: nối các mũi tên pha nối đuôi nhau. Gần điểm dừng của pha, các mũi tên cùng hướng và cộng dồn lại. Xa điểm đó, pha quay rất nhanh và các mũi tên cuộn tròn, triệt tiêu nhau. Đó là lý do đường cổ điển chiếm ưu thế: nguyên lý pha dừng."),
    (112.6, "measure", "Vậy vì sao tích phân đường của Feynman chưa chặt chẽ? Trong không gian vô hạn chiều không có độ đo Lebesgue. Một dấu hiệu: thể tích quả cầu đơn vị trong không gian d chiều tăng đến khoảng năm chiều, rồi giảm dần về không. Không thể có một độ đo vừa bất biến tịnh tiến, vừa cho các quả cầu thể tích dương và hữu hạn."),
    (136.5, "footholds", "Lối thoát là đổi sang thời gian ảo. Khi đó các pha dao động trở thành trọng số dương, và ta trở lại độ đo Wiener. Công thức Feynman–Kac nói rằng nghiệm của phương trình nhiệt là trung bình trên các đường đi Brown. Ta kiểm tra bằng cách thả hàng nghìn người đi bộ ngẫu nhiên và lấy trung bình."),
    (158.0, "summary", "Tóm lại. Đếm đường đi trên lưới cho hệ số nhị thức. Giới hạn là nhân nhiệt và độ đo Wiener, hoàn toàn chặt chẽ. Feynman cộng các pha, và nguyên lý pha dừng chọn ra đường cổ điển. Với thời gian thực, độ đo vô hạn chiều vẫn là bài toán mở."),
    (176.9, "puzzle", "Câu đố: có bao nhiêu đường đi mười bước, mỗi bước sang trái hoặc phải, xuất phát từ không và quay về đúng không?"),
]
