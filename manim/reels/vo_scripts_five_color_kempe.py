"""Lời dẫn tiếng Việt cho reel five_color_kempe.py (five-color-kempe_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Mỗi bản đồ cho một đồ thị phẳng: mỗi nước là một đỉnh, hai nước chung biên thì nối cạnh. Tô bản đồ sao cho hai nước kề nhau khác màu, chính là tô đỉnh đồ thị. Bốn màu luôn đủ, nhưng chứng minh cần máy tính. Năm màu thì có một chứng minh đẹp, dài chưa đến một trang. Ta cùng đi qua nó."),
    (22.9, "degree", "Bước một: mọi đồ thị phẳng đều có một đỉnh bậc không quá năm. Tổng bậc bằng hai lần số cạnh. Với đồ thị phẳng, số cạnh không quá ba V trừ sáu. Vậy tổng bậc không quá sáu V trừ mười hai. Chia cho V: bậc trung bình nhỏ hơn sáu. Nên phải có ít nhất một đỉnh bậc từ năm trở xuống."),
    (45.4, "induct", "Bước hai: quy nạp theo số đỉnh. Lấy đỉnh v có bậc không quá năm, tạm bỏ nó đi. Đồ thị còn lại nhỏ hơn, nên theo giả thiết quy nạp tô được bằng năm màu. Đặt v trở lại. Nếu các hàng xóm của v dùng không quá bốn màu, còn dư một màu cho v, xong."),
    (65.9, "hard", "Trường hợp khó: v có đúng năm hàng xóm, dùng đủ năm màu, theo thứ tự một, hai, ba, bốn, năm quanh v. Không còn màu nào trống. Ta phải đổi màu một vài đỉnh mà không phá vỡ cách tô."),
    (81.1, "chainA", "Ý tưởng của Kempe. Xét hai màu một và ba. Từ hàng xóm màu một, đi theo các đỉnh chỉ mang màu một hoặc ba: đó là chuỗi Kempe. Nếu chuỗi này không chạm tới hàng xóm màu ba, ta đảo màu một và ba trên cả chuỗi. Cách tô vẫn hợp lệ, vì trong chuỗi hai màu chỉ đổi chỗ, còn ngoài chuỗi không có đỉnh nào màu một hay ba kề với chuỗi. Giờ hàng xóm ấy mang màu ba, và màu một trống cho v."),
    (111.6, "chainB", "Nếu chuỗi một ba có nối tới hàng xóm màu ba thì sao? Khi đó chuỗi cùng với v tạo thành một vòng khép kín. Vòng này nhốt hàng xóm màu hai ở bên trong, còn hàng xóm màu bốn ở bên ngoài. Vì đồ thị phẳng, chuỗi hai bốn xuất phát từ hàng xóm màu hai không thể vượt qua vòng để chạm tới hàng xóm màu bốn. Ta đảo màu hai và bốn trên chuỗi đó, và màu hai trống cho v."),
    (140.8, "theorem", "Cả hai trường hợp đều cho v một màu trống. Vậy mọi đồ thị phẳng tô được bằng năm màu. Mấu chốt là hai điều: đồ thị phẳng có đỉnh bậc thấp, và chuỗi Kempe không thể cắt nhau trong mặt phẳng."),
    (156.0, "kempe", "Năm 1879, Kempe dùng đúng ý tưởng này cho bốn màu. Với bốn màu, đỉnh bậc năm có hai màu bị lặp lại, và ông cần đảo hai chuỗi cùng lúc. Mười một năm sau, Heawood chỉ ra hai chuỗi có thể đan vào nhau: đảo chuỗi thứ nhất làm hỏng chuỗi thứ hai. Lỗ hổng đó chỉ được lấp năm 1976, bằng máy tính."),
    (178.9, "summary", "Tóm lại. Từ công thức Euler, đồ thị phẳng luôn có đỉnh bậc không quá năm. Bỏ đỉnh đó, tô phần còn lại, đặt lại. Nếu năm hàng xóm dùng đủ năm màu, đảo màu trên một chuỗi Kempe để giải phóng một màu."),
    (194.1, "puzzle", "Câu đố: mọi đồ thị phẳng có đỉnh bậc không quá năm. Có đồ thị phẳng nào mà mọi đỉnh đều có bậc đúng năm không? Gợi ý: một khối đa diện đều."),
]
