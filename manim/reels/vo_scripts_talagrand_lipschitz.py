"""Lời dẫn tiếng Việt cho reel talagrand_lipschitz.py (lipschitz-concentration-gauss_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Lấy một vectơ ngẫu nhiên Gauss trong n chiều và đo độ dài của nó. Khi n tăng từ một lên một nghìn, độ dài trung bình tăng như căn của n, nhưng độ lệch quanh trung vị gần như không đổi, luôn dưới một. Số chiều tăng mà độ nhòe không tăng. Đây là hiện tượng tập trung của độ đo. Hãy ghi nhớ hiện tượng này, vì nó là điểm khởi đầu của cả phần còn lại."),
    (27.5, "theorem", "Phát biểu chính xác như sau. Hàm f là L-Lipschitz nếu f của x và f của y khác nhau không quá L nhân khoảng cách giữa x và y. Nếu X là vectơ Gauss chuẩn, thì xác suất f của X lệch khỏi trung vị quá t không vượt quá hai nhân e mũ trừ t bình phương chia hai L bình phương. Vế phải không chứa n. Điều này đúng cho mọi hàm Lipschitz, không chỉ cho độ dài."),
    (55.7, "tails", "Hãy thử với độ dài, có hằng số Lipschitz bằng một. Cận cho t bằng một lớn hơn một, nên vô ích. Với t bằng hai, cận là hai mươi bảy phần trăm, thực tế chỉ khoảng nửa phần trăm. Với t bằng ba, cận là hai phẩy hai phần trăm, thực tế gần như bằng không. Cận chắc chắn đúng, dù không sắc."),
    (78.2, "others", "Các hàm khác cũng thế. Tổng các tọa độ chia căn n có hằng số Lipschitz bằng một, độ lệch chuẩn đúng bằng một ở mọi n. Còn giá trị lớn nhất của các tọa độ cũng là hàm một-Lipschitz, và độ nhòe của nó còn thu hẹp lại khi n tăng. Mọi hàm hằng số một đều bị giữ chặt."),
    (108.6, "lmatters", "Nhưng hằng số L quan trọng. Bình phương độ dài có hằng số Lipschitz cỡ hai căn n, nên độ lệch chuẩn tăng như căn của hai n. Tổng các tọa độ không chia căn n cũng có L bằng căn n, và độ lệch chuẩn là căn n. Cận không sai: độ lệch chuẩn vẫn cỡ L. Ta chỉ cần chuẩn hoá đúng thước đo."),
    (131.8, "why", "Vì sao đáng kinh ngạc? Trong hai chiều, hàm có thể dao động tự do. Ở nghìn chiều, bất kỳ hàm trơn nào cũng gần như hằng số trên hầu hết không gian. Đó là lý do một mô hình thống kê có thể đúng với hầu hết dữ liệu mới, và là nền cho các kết quả của Talagrand về xác suất nhiều chiều. Nói cách khác, ở số chiều lớn, ngẫu nhiên lại trở nên rất dễ đoán."),
    (159.7, "summary", "Tóm lại. Hàm L-Lipschitz của vectơ Gauss tập trung quanh trung vị với đuôi Gauss, cận không phụ thuộc số chiều. Độ nhòe chỉ phụ thuộc hằng số Lipschitz. Muốn so sánh, hãy chuẩn hoá hàm cho hằng số một. Đó là một trong những ý tưởng nền tảng của xác suất nhiều chiều."),
    (178.3, "puzzle", "Câu đố: hàm có hằng số Lipschitz L bằng hai. Cận trên cho xác suất lệch khỏi trung vị quá bốn là bao nhiêu?"),
]
