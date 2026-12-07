"""Lời dẫn tiếng Việt cho reel obstacle_free_boundary.py (obstacle-free-boundary_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Hãy tưởng tượng một sợi dây căng giữa hai đầu cùng độ cao không. Bên dưới có một vật chướng ngại hình vòm, nhô cao hơn dây. Dây không thể xuyên qua vật, nên bị đẩy lên. Câu hỏi: dây sẽ có hình dạng thế nào, và chỗ nào nó bám vào vật chướng ngại?"),
    (19.5, "relax", "Ta tìm dây bằng cách giảm năng lượng, tức là làm cho dây ngắn lại. Mỗi vòng lặp, ta làm trơn từng điểm bằng trung bình hai điểm kề bên, rồi ép nó không thấp hơn vật chướng ngại. Đây là phương pháp Gauss–Seidel có chiếu. Sau vài chục vòng, đường cong dần đổi hình, và cuối cùng ổn định."),
    (40.7, "free", "Kết quả có ba đoạn. Hai đoạn thẳng đi từ hai đầu, rồi tiếp xúc với vật chướng ngại ở một điểm. Ở giữa, dây nằm trên vật chướng ngại. Hai điểm chuyển tiếp là biên tự do. Ta không biết trước chúng ở đâu, mà phải tìm cùng lúc với nghiệm. Ở bài này tính được: tiếp điểm có hoành độ một chia hai căn hai, khoảng không phẩy ba năm bốn."),
    (66.2, "regular", "Ta xem độ trơn của nghiệm. Đạo hàm bậc một liên tục, vì đường thẳng tiếp xúc với vòm. Nhưng đạo hàm bậc hai nhảy từ không xuống âm mười sáu, rồi trở lại không. Nghiệm thuộc lớp C một phẩy một: trơn đến đạo hàm bậc một, và đạo hàm bậc hai bị chặn. Không thể trơn hơn thế."),
    (87.4, "raise", "Bây giờ thử nâng vật chướng ngại lên từ từ. Gọi độ cao đỉnh vòm là h. Khi h âm, vòm nằm dưới dây và dây không chạm vào nó, nên vùng tiếp xúc rỗng. Khi h bằng không, dây vừa chạm đỉnh. Tăng h lên, vòm đẩy dây lên, vùng tiếp xúc rộng dần ra hai phía, và hai biên tự do tiến về hai đầu. Công thức cho biết biên nằm ở căn của hai trừ h, chia tám. Khi h gần hai, vòm gần chạm cả hai đầu và vùng tiếp xúc phủ gần hết đoạn. Biên tự do di chuyển liên tục theo h, nhưng ta chỉ biết nó ở đâu sau khi giải xong bài toán."),
    (129.0, "caffarelli", "Caffarelli nghiên cứu cùng bài toán này ở nhiều chiều. Ông chứng minh nghiệm có độ chính quy tối ưu, và biên tự do là một mặt trơn ở hầu hết mọi điểm. Chỉ có một tập nhỏ điểm kỳ dị, nơi vùng tiếp xúc có thể bị thu lại hay mọc nhọn. Hiểu được hình dạng của biên tự do là bước khó nhất của bài toán, và đó là đóng góp lớn của ông."),
    (155.5, "summary", "Tóm lại. Bài toán chướng ngại tìm nghiệm có năng lượng nhỏ nhất nằm trên vật chướng ngại. Nghiệm gồm đoạn thẳng cộng đoạn trùng với vật. Biên tự do là ẩn số của bài toán. Nghiệm có đạo hàm bậc một liên tục, và đạo hàm bậc hai bị chặn nhưng có thể nhảy."),
    (175.0, "puzzle", "Câu đố: nâng đỉnh vòm lên h bằng một phẩy năm. Biên tự do bên trái nằm ở đâu?"),
]
