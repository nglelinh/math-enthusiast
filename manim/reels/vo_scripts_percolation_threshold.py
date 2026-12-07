"""Lời dẫn tiếng Việt cho reel percolation_threshold.py (percolation-threshold_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Mỗi ô của một lưới vuông được mở với xác suất p, độc lập với nhau. Các ô mở kề nhau tạo thành cụm, mỗi cụm một màu. Tăng p dần lên. Lúc đầu chỉ có những cụm nhỏ lẻ tẻ. Rồi đến một ngưỡng, đột nhiên xuất hiện một cụm khổng lồ nối từ mép này sang mép kia."),
    (21.2, "crossing", "Đo xác suất có một đường mở đi từ mép trái sang mép phải. Với lưới nhỏ, đường cong tăng từ từ. Lưới càng lớn, đường cong càng dốc, và tất cả cắt nhau gần p bằng không phẩy năm chín ba. Trong giới hạn lưới vô hạn, nó trở thành một bước nhảy: dưới ngưỡng thì gần như chắc chắn không nối, trên ngưỡng thì gần như chắc chắn nối."),
    (46.0, "giant", "Một đại lượng khác: tỉ lệ ô thuộc cụm lớn nhất. Dưới ngưỡng, tỉ lệ này gần bằng không. Vượt ngưỡng, nó tăng vọt. Đây là một chuyển pha, giống hệt nước đóng băng hay nam châm mất từ tính, nhưng mô hình chỉ gồm những đồng xu độc lập."),
    (63.9, "fire", "Một cách hình dung khác là cháy rừng. Mỗi ô mở là một cái cây. Châm lửa ở mép trái, lửa lan sang các cây kề bên, màu cam là đầu đám cháy. Với p bằng không phẩy năm tư, dưới ngưỡng, lửa chỉ đốt vài cụm nhỏ rồi tắt. Với p bằng không phẩy sáu tư, trên ngưỡng, lửa tìm được đường đi qua cụm khổng lồ và cháy sang tận mép phải. Chỉ thay đổi p một chút, mà kết cục khác hẳn."),
    (93.4, "kesten", "Với percolation trên các cạnh của lưới vuông, ngưỡng được biết chính xác. Lưới đối ngẫu có các đỉnh ở tâm các ô. Mỗi cạnh mở cắt một cạnh đóng của lưới đối ngẫu. Khi p bằng một nửa, hai lưới có cùng phân phối, và một đường mở từ trái sang phải xảy ra đúng khi không có đường đóng của lưới đối ngẫu từ trên xuống dưới. Kesten chứng minh năm một chín tám không rằng ngưỡng bằng đúng một phần hai."),
    (122.6, "smirnov", "Ngay tại ngưỡng, các cụm có kích thước ở mọi thang đo, và chúng không thay đổi thống kê khi phóng to. Smirnov chứng minh rằng trên lưới tam giác, xác suất vượt qua có tính bất biến bảo giác, đúng như công thức Cardy dự đoán. Biên ngoài của các cụm này là một đường fractal có số chiều bảy phần tư. Ông nhận huy chương Fields năm hai không mười một vì kết quả này."),
    (149.5, "summary", "Tóm lại. Mở mỗi ô với xác suất p. Có một ngưỡng sắc nét nơi cụm vô hạn xuất hiện. Xác suất vượt qua trở thành bước nhảy khi lưới lớn dần. Với cạnh trên lưới vuông, ngưỡng bằng một nửa nhờ tính đối ngẫu. Tại ngưỡng, hình ảnh bất biến theo thang đo. Một mô hình chỉ gồm những đồng xu, mà lại chứa cả một lý thuyết bảo giác."),
    (174.4, "puzzle", "Câu đố: với p bằng không phẩy ba, biết một ô đang mở, xác suất để cả bốn ô kề nó đều đóng là bao nhiêu?"),
]
