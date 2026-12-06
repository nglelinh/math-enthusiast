"""Lời dẫn tiếng Việt cho reel high_dim_concentration.py (high-dim-concentration_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Lấy một quả cầu và chỉ xét lớp vỏ mỏng, dày năm phần trăm bán kính. Trong mặt phẳng, lớp vỏ chiếm khoảng chín phẩy bảy phần trăm diện tích. Trong không gian mười chiều, nó chiếm hơn bốn mươi phần trăm thể tích. Với năm mươi chiều, hơn chín mươi hai phần trăm. Với một trăm chiều, hầu như toàn bộ. Gần như mọi điểm của hình cầu nằm sát bề mặt."),
    (25.5, "shell", "Vì sao? Thể tích của hình cầu bán kính r tỉ lệ với r mũ n. Nên quả cầu bán kính không phẩy chín lăm chỉ chiếm không phẩy chín lăm mũ n thể tích của quả cầu đơn vị. Phần còn lại, tức lớp vỏ, là một trừ không phẩy chín lăm mũ n. Muốn lớp vỏ chứa chín mươi chín phần trăm thể tích, chỉ cần n từ chín mươi trở lên."),
    (51.4, "norm", "Tiếp theo là độ dài vectơ ngẫu nhiên. Lấy n số ngẫu nhiên chuẩn tắc làm toạ độ. Bình phương độ dài là tổng n số hạng, mỗi số hạng trung bình bằng một, nên độ dài chia căn n tụ quanh một. Hãy xem phân bố của đại lượng này khi n tăng: hai chiều thì trải rộng, mười chiều hẹp hơn, một trăm chiều, một nghìn chiều thì gần như một vạch."),
    (77.2, "angle", "Còn góc giữa hai vectơ ngẫu nhiên thì sao? Trong mặt phẳng, góc có thể là bất kỳ. Nhưng khi n tăng, góc dồn về chín mươi độ. Với một nghìn chiều, hai vectơ ngẫu nhiên gần như luôn vuông góc, sai khác chỉ vài độ."),
    (94.3, "why", "Lý do nằm trong một phép tính ngắn. Tích vô hướng của x và y là tổng của n tích x i nhân y i. Các tích này độc lập, trung bình không, phương sai một, nên phương sai của tổng bằng n. Chia cho tích hai độ dài, xấp xỉ n, ta được phương sai của cô sin bằng một chia n. Độ lệch chuẩn của cô sin cỡ một trên căn n."),
    (120.2, "dist", "Hệ quả: khoảng cách giữa các điểm ngẫu nhiên. Lấy một trăm điểm Gauss. Khoảng cách giữa hai điểm bất kỳ xấp xỉ căn hai nhân căn n. Ta so khoảng cách xa nhất với gần nhất. Ở hai chiều, tỉ số này rất lớn. Ở một nghìn chiều, nó chỉ cỡ một phẩy một: mọi điểm gần như cách đều nhau. Đó là một mặt của lời nguyền số chiều."),
    (145.1, "jl", "Tính chất này cũng có mặt tốt. Lấy sáu mươi điểm trong một nghìn chiều, nhân với một ma trận ngẫu nhiên để chiếu xuống k chiều. Ta xét tỉ số giữa khoảng cách sau và trước khi chiếu, với mọi cặp điểm. Với k bằng hai, tỉ số này nằm khắp nơi. Với k bằng mười, hẹp hơn. Với k bằng một trăm, năm trăm, nó gần như bằng một. Đó là bổ đề Johnson và Lindenstrauss: cỡ log N chia epsilon bình phương chiều là đủ để giữ khoảng cách của N điểm."),
    (177.9, "summary", "Tóm lại. Thể tích dồn ra lớp vỏ. Độ dài vectơ ngẫu nhiên tụ quanh căn n. Góc dồn về chín mươi độ. Khoảng cách giữa các điểm gần như bằng nhau. Cả bốn đều là một hiện tượng: tập trung độ đo, và chính nó làm phép chiếu ngẫu nhiên giữ được hình học."),
    (196.9, "puzzle", "Câu đố: trong không gian một trăm chiều, lớp vỏ dày hai phần trăm bán kính chiếm bao nhiêu phần thể tích quả cầu?"),
]
