"""Lời dẫn tiếng Việt cho reel pearl_backdoor.py (pearl-backdoor-simpson_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Hai phương pháp điều trị sỏi thận, A và B, mỗi phương pháp thử trên ba trăm năm mươi bệnh nhân. Gộp tất cả lại, A chữa khỏi bảy mươi tám phần trăm, B chữa khỏi tám mươi hai phẩy sáu phần trăm. Vậy B tốt hơn. Nhưng chia theo kích thước sỏi, A thắng ở cả hai nhóm. Làm sao A thua khi gộp mà thắng ở từng nhóm? Đó là nghịch lý Simpson."),
    (26.2, "table", "Nhìn vào bảng. Với sỏi nhỏ, A khỏi tám mươi mốt trên tám mươi bảy, B khỏi hai trăm ba mươi bốn trên hai trăm bảy mươi. Với sỏi lớn, A khỏi một trăm chín hai trên hai trăm sáu ba, B khỏi năm mươi lăm trên tám mươi. Vấn đề nằm ở mẫu số: bác sĩ cho A phần lớn các ca sỏi lớn, vốn khó chữa, còn B nhận phần lớn các ca sỏi nhỏ, vốn dễ chữa."),
    (54.0, "graph", "Ta vẽ đồ thị nhân quả. Kích thước sỏi Z quyết định cả phương pháp X lẫn kết quả Y, và X cũng tác động lên Y. Z là biến gây nhiễu. Khi ta quan sát những người dùng A, ta chọn đúng nhóm sỏi lớn. Khi ta can thiệp, gán A cho mọi người, mũi tên từ Z vào X bị cắt. Kích thước sỏi trở lại phân bố tự nhiên: năm mươi mốt phần trăm nhỏ, bốn mươi chín phần trăm lớn."),
    (83.2, "formula", "Công thức hiệu chỉnh back-door là phép thay trọng số. Xác suất khỏi khi can thiệp X bằng x là tổng theo z của xác suất khỏi trong từng tầng, nhân với xác suất của tầng trong toàn dân. So với xác suất quan sát, chỉ khác ở chỗ trọng số p của z điều kiện theo x được thay bằng p của z."),
    (105.8, "compute", "Tính cho A. Không phẩy năm mốt nhân không phẩy chín ba mốt, cộng không phẩy bốn chín nhân không phẩy bảy ba, được tám mươi ba phẩy ba phần trăm. Tính cho B. Không phẩy năm mốt nhân không phẩy tám bảy, cộng không phẩy bốn chín nhân không phẩy sáu chín, được bảy mươi bảy phẩy chín phần trăm. Nghịch lý biến mất: A thực sự tốt hơn B."),
    (130.6, "weights", "Hãy xem trọng số. Trong số bệnh nhân dùng A, bảy mươi lăm phần trăm là sỏi lớn, lệch xa so với bốn mươi chín phần trăm của toàn dân. Trong số dùng B, chỉ hai mươi ba phần trăm là sỏi lớn. Trọng số lệch ấy làm A bị kéo xuống khi gộp. Khi dùng trọng số của toàn dân cho cả hai phương pháp, so sánh mới công bằng."),
    (155.5, "population", "Một điểm nữa. Hiệu quả từng tầng không đổi, nhưng tác động can thiệp phụ thuộc vào quần thể. Nếu thành phố có tám mươi phần trăm sỏi nhỏ và hai mươi phần trăm sỏi lớn, A khỏi không phẩy tám nhân chín mươi ba phẩy một, cộng không phẩy hai nhân bảy mươi ba, bằng tám mươi chín phần trăm."),
    (177.0, "mediator", "Cẩn thận: cùng một bảng số liệu, đồ thị khác sẽ cho quyết định khác. Nếu Z không phải kích thước sỏi trước điều trị, mà là huyết áp đo sau khi dùng thuốc, tức X dẫn tới Z dẫn tới Y, thì Z nằm trên đường tác động. Điều chỉnh theo Z sẽ chặn mất chính tác dụng của thuốc. Đồ thị quyết định có điều chỉnh hay không."),
    (201.6, "summary", "Tóm lại. Gộp thô có thể đảo ngược so với từng tầng. Vẽ đồ thị để biết biến nào gây nhiễu. Can thiệp là cắt mũi tên vào X. Công thức back-door lấy trung bình các tầng theo trọng số của toàn dân. Và hiệu chỉnh sai biến cũng có thể gây hại."),
    (219.8, "puzzle", "Câu đố: nếu thành phố có ba mươi phần trăm sỏi nhỏ và bảy mươi phần trăm sỏi lớn, xác suất khỏi khi can thiệp B là bao nhiêu?"),
]
