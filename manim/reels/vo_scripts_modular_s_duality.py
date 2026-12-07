"""Lời dẫn tiếng Việt cho reel modular_s_duality.py (modular-sl2z-s-duality_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Lấy một số phức tau ở nửa mặt phẳng trên. Hai số một và tau sinh ra một lưới điểm, và dán các cạnh của một ô lưới lại ta được một hình xuyến. Điều bất ngờ là nhiều giá trị tau khác nhau lại cho cùng một lưới, và do đó cùng một hình xuyến. Ta sẽ xem những giá trị nào là tương đương."),
    (23.2, "moves", "Có hai phép biến đổi cơ bản. Phép T cộng thêm một: tau thành tau cộng một, mọi điểm dịch sang phải một đơn vị. Phép S đổi tau thành trừ một chia tau: các điểm nhảy qua đường tròn đơn vị, điểm ở ngoài vào trong và điểm ở trong ra ngoài. Cả hai đều giữ nguyên lưới, chỉ đổi cách chọn hai vectơ cơ sở."),
    (46.7, "group", "Hai phép S và T sinh ra nhóm modular SL hai Z, gồm các ma trận nguyên hai nhân hai có định thức bằng một. Mỗi ma trận a, b, c, d tác động lên tau bằng phân thức a tau cộng b, chia c tau cộng d. Kiểm tra trên các ma trận: S bình phương bằng trừ đơn vị, và S T mũ ba cũng bằng trừ đơn vị, nên cả hai tác động như phép đồng nhất."),
    (74.6, "reduce", "Mọi điểm đều có thể đưa về một vùng gọi là miền cơ bản: phần thực nằm giữa trừ một nửa và một nửa, và trị tuyệt đối không nhỏ hơn một. Thuật toán rất đơn giản. Dùng T để đưa phần thực về khoảng giữa. Nếu điểm còn nằm trong đường tròn đơn vị thì dùng S đẩy nó ra ngoài. Lặp lại. Phần ảo tăng sau mỗi lần dùng S, nên thuật toán dừng sau vài bước."),
    (102.1, "tiles", "Áp dụng các phần tử của nhóm lên miền cơ bản, ta được những tam giác cong lát kín nửa mặt phẳng. Chúng thu nhỏ dần khi tiến về trục thực. Mỗi tam giác là một bản sao của cùng một miền, và mỗi điểm của nửa mặt phẳng nằm trong đúng một bản sao, trừ các điểm trên cạnh."),
    (123.3, "sduality", "Trong vật lý, tau là hằng số ghép: phần ảo tỉ lệ với bốn pi chia g bình phương. Phép S đổi g thành bốn pi chia g. Khi một bên ghép mạnh thì bên kia ghép yếu. Cùng lúc, S đổi điện tích điện thành điện tích từ. Lưới các điện tích quay một góc vuông, và điều kiện lượng tử hoá Dirac đảm bảo lưới vẫn được giữ nguyên. Đó là đối ngẫu Montonen–Olive."),
    (149.8, "langlands", "Kapustin và Witten chỉ ra rằng khi rút gọn lý thuyết gauge bốn chiều, đối ngẫu S này trở thành chương trình Langlands hình học: nó đổi nhóm G thành nhóm đối ngẫu Langlands của G. Ví dụ, nhóm SO năm đổi thành nhóm Sp bốn: hệ rễ của chúng giống nhau, chỉ là rễ dài và rễ ngắn đổi vai trò cho nhau. Một phép biến đổi đơn giản trên nửa mặt phẳng trở thành cầu nối giữa hai ngành toán."),
    (178.4, "summary", "Tóm lại. Tau và các ảnh của nó dưới SL hai Z cho cùng một lưới. Nhóm này sinh bởi T là cộng một và S là trừ một chia tau. Mỗi điểm đưa được về miền cơ bản. Trong vật lý, S đổi ghép mạnh thành ghép yếu, và đổi điện thành từ."),
    (197.6, "puzzle", "Câu đố: hãy đưa điểm tau bằng không phẩy ba cộng không phẩy hai i về miền cơ bản. Bạn cần mấy lần dùng phép S?"),
]
