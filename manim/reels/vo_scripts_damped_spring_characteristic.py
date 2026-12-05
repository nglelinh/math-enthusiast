"""Lời dẫn tiếng Việt cho reel damped_spring_characteristic.py (damped-spring-characteristic_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Kéo quả nặng xuống rồi thả ra. Lò xo kéo nó lên, nó vượt quá, rồi lại bị kéo xuống. Bên phải là đồ thị vị trí theo thời gian. Biên độ nhỏ dần vì có ma sát. Phương trình nào mô tả chuyển động này?"),
    (16.2, "newton", "Bắt đầu từ định luật Newton. Khối lượng nhân gia tốc bằng tổng lực. Lò xo kéo về với lực trừ k x, ma sát cản với lực trừ c nhân vận tốc. Chia cả hai vế cho m, đặt hai gamma bằng c chia m, omega bình bằng k chia m. Ta được x hai phẩy cộng hai gamma x phẩy cộng omega bình x bằng không."),
    (40.1, "ansatz", "Mẹo quan trọng nhất: đoán nghiệm có dạng e mũ r t. Đạo hàm một lần ra r nhân e mũ r t. Đạo hàm hai lần ra r bình nhân e mũ r t. Thay cả ba vào phương trình."),
    (54.8, "factor", "Mọi số hạng đều có chung e mũ r t, nên ta đặt nó ra ngoài. Vì e mũ r t không bao giờ bằng không, phần trong ngoặc phải bằng không. Phương trình vi phân đã biến thành một phương trình bậc hai bình thường: r bình cộng hai gamma r cộng omega bình bằng không."),
    (74.8, "roots", "Giải bằng công thức nghiệm: r bằng trừ gamma, cộng trừ căn của gamma bình trừ omega bình. Dấu của biểu thức trong căn quyết định mọi thứ."),
    (85.2, "locus", "Cho omega bằng hai rồi tăng dần gamma. Khi gamma nhỏ hơn hai, hai nghiệm là số phức, nằm trên một đường tròn bán kính hai. Khi gamma bằng hai, chúng gặp nhau tại trừ hai. Khi gamma lớn hơn hai, chúng tách ra trên trục thực, một nghiệm chạy về không, một nghiệm chạy ra xa."),
    (105.4, "under", "Trường hợp gamma nhỏ, nghiệm là trừ gamma cộng trừ i omega d. Dùng công thức Euler, e mũ i omega d t bằng cos cộng i sin. Phần thực cho nghiệm x bằng A e mũ trừ gamma t, nhân cos của omega d t cộng phi. Quả nặng dao động, nằm gọn giữa hai đường bao e mũ trừ gamma t."),
    (127.5, "critical", "Khi gamma đúng bằng omega, hai nghiệm trùng nhau. Nghiệm thứ hai lúc này là t nhân e mũ trừ omega t. Quả nặng về vị trí cân bằng nhanh nhất mà không vượt quá."),
    (140.2, "over", "Khi gamma lớn hơn omega, cả hai nghiệm đều âm. Nghiệm là tổng của hai hàm mũ tắt dần. Nhưng một nghiệm rất gần không, nên quả nặng bò về chậm, như bị nhúng trong mật ong."),
    (153.7, "compare", "Đặt ba chế độ cạnh nhau. Dao động tắt dần thì vượt qua vạch cân bằng nhiều lần. Tắt dần quá mức thì chậm. Tắt dần tới hạn về nhanh mà không vượt qua vạch. Giảm xóc ô tô và cơ cấu đóng cửa được thiết kế gần chế độ tới hạn."),
    (172.2, "energy", "Thêm một phép biến đổi nữa. Nhân phương trình với x phẩy. Vế trái trở thành đạo hàm của năng lượng: nửa v bình cộng nửa omega bình x bình. Vế phải bằng trừ hai gamma v bình, luôn âm hoặc bằng không. Vậy năng lượng chỉ có thể giảm."),
    (190.1, "superpose", "Vì phương trình tuyến tính, cộng hai nghiệm vẫn được một nghiệm. Đây là nguyên lý chồng chất trong bài: mọi chuyển động là tổ hợp của các mode e mũ r t."),
    (202.3, "summary", "Tóm lại. Đoán x bằng e mũ r t. Đạo hàm biến thành phép nhân với r. Phương trình vi phân thành phương trình bậc hai. Dấu của gamma bình trừ omega bình cho ba chế độ."),
    (215.2, "puzzle", "Câu đố: phương trình x hai phẩy cộng sáu x phẩy cộng chín x bằng không thuộc chế độ nào? Bạn để lại câu trả lời ở phần bình luận nhé."),
]
