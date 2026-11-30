"""Lời dẫn tiếng Việt cho reel stokes_reel.py (stokes-theorem-circulation-curl_vi.mp4).

Bản phát hành đầu tiên: video có nhạc nền, chưa có lời. Lời đọc thu bằng Gemini TTS (giọng Algenib)
qua stokes_vo.py; nguồn chữ chính là stokes_vo.VO, file này là bản chép kèm mốc thời gian.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ vo/stokes/starts_vi.json khi render bản 1080p60 (sẽ đổi khi render lại theo độ dài lời thật).
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.00, 'intro',
     'Hôm nay mình nói về định lý Stokes. Định lý này nối hai thứ với nhau: cái xảy ra trên cả một mặt, và cái xảy ra dọc theo đường biên của mặt đó. Vế trái là tích phân của F chấm d r, đi một vòng dọc theo đường cong C. Vế phải là tích phân của rota F trên mặt S. Mình sẽ đi từng bước, để thấy vì sao hai vế này bằng nhau.'),
    (26.27, 'circ',
     'Bắt đầu với lưu số. Cho một điểm chạy một vòng dọc theo đường cong C. Ở mỗi vị trí, mũi tên trắng là trường F, còn mũi tên nhỏ là bước đi d r. Tích vô hướng F chấm d r cho biết trường đang đẩy cùng chiều hay ngược chiều với hướng đi. Cộng hết các tích nhỏ này trên cả vòng, ta được lưu số. Ở đây lưu số dương, vì trường quay cùng chiều với vòng đi.'),
    (53.87, 'curl',
     'Giờ thu nhỏ vòng đi lại, chỉ còn một ô vuông rất nhỏ quanh một điểm. Lấy lưu số quanh ô nhỏ đó, chia cho diện tích của ô, ta được độ xoáy tại điểm đó. Người ta gọi nó là rota, viết là nabla nhân có hướng F. Trong mặt phẳng, rota bằng đạo hàm của Q theo x, trừ đạo hàm của P theo y. Với trường F bằng trừ y, x, ta được một trừ âm một, tức là hai, ở mọi điểm. Mỗi vòng xoay nhỏ trên hình là độ xoáy tại một chỗ.'),
    (87.15, 'cancel',
     'Bây giờ chia cả miền thành nhiều ô nhỏ, rồi cộng lưu số của tất cả các ô. Nhìn hai ô nằm cạnh nhau. Trên cạnh chung, ô bên trái đi lên, còn ô bên phải đi xuống. Hai phần này ngược dấu, nên triệt tiêu nhau. Mọi cạnh bên trong đều như vậy. Cuối cùng chỉ còn lại các cạnh nằm ở mép ngoài, tức là đúng đường biên. Vậy tổng độ xoáy bên trong bằng lưu số quanh biên.'),
    (114.75, 'green',
     'Khi miền nằm phẳng trong mặt phẳng, kết quả này có tên là định lý Green. Tích phân đường của P d x cộng Q d y quanh C, bằng tích phân kép của đạo hàm Q theo x trừ đạo hàm P theo y, trên miền D. Vế trái chỉ cần biết trường ở trên biên. Vế phải thì cộng độ xoáy trên cả miền. Với trường của mình, độ xoáy bằng hai, nên lưu số bằng hai lần diện tích miền D.'),
    (143.37, 'stokes',
     'Định lý Stokes làm điều tương tự, nhưng cho một mặt cong trong không gian ba chiều. Mặt S có biên là đường cong C. Tại mỗi điểm trên mặt có một vectơ pháp tuyến n. Ta lấy rota F chấm n, tức là phần độ xoáy vuông góc với mặt, rồi cộng trên cả mặt. Cách chia ô vẫn đúng: các cạnh bên trong triệt tiêu, chỉ còn lại biên. Chỉ cần nhớ một điều: chiều đi trên C và chiều của n phải khớp nhau theo quy tắc bàn tay phải.'),
    (174.95, 'indep',
     'Từ đây có một hệ quả rất tiện. Lấy hai mặt khác nhau nhưng có cùng một đường biên C, ví dụ một cái đĩa phẳng và một nửa mặt cầu. Vế trái chỉ phụ thuộc vào C. Vậy thông lượng của rota qua hai mặt này phải bằng nhau. Nghĩa là mình được tự chọn mặt nào dễ tính nhất.'),
    (195.87, 'example',
     'Làm một ví dụ có số. Cho F bằng trừ y, x, không. C là đường tròn đơn vị trong mặt phẳng x y. Đặt r của t bằng cos t, sin t, không, với t chạy từ không đến hai pi. Khi đó F chấm r phẩy bằng sin bình t cộng cos bình t, tức là bằng một. Tích phân từ không đến hai pi, lưu số bằng hai pi. Phía bên kia, rota F bằng không, không, hai. Trên đĩa đơn vị, pháp tuyến hướng lên, nên tích phân mặt bằng hai nhân diện tích pi, cũng là hai pi. Trên nửa mặt cầu, kết quả vẫn là hai pi. Ba cách tính, cùng một con số: khoảng sáu phẩy hai tám.'),
    (238.13, 'outro',
     'Tóm lại. Lưu số quanh biên bằng tổng độ xoáy trên mặt. Định lý Green là trường hợp phẳng, định lý Stokes dành cho mặt cong. Và mọi mặt có cùng biên đều cho cùng một kết quả. Lần sau gặp một tích phân đường khó, bạn thử đổi sang tích phân mặt, hoặc làm ngược lại.'),
]
