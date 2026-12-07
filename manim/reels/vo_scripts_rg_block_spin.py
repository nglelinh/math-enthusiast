"""Lời dẫn tiếng Việt cho reel rg_block_spin.py (rg-block-spin-flow_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Đây là ba ảnh chụp mô hình Ising hai chiều: mỗi ô là một spin hướng lên hoặc xuống. Bên trái nhiệt độ thấp, bên phải nhiệt độ cao, ở giữa là nhiệt độ tới hạn. Ta làm một phép rất đơn giản: gộp mỗi khối hai nhân hai thành một ô, theo luật số đông. Rồi lặp lại."),
    (20.3, "block", "Sau vài lần gộp, ảnh lạnh trở thành một màu, tức là trật tự hoàn toàn. Ảnh nóng trở thành nhiễu ngẫu nhiên. Chỉ ảnh ở nhiệt độ tới hạn là trông giống hệt nhau ở mọi thang đo. Đó là bức tranh của Wilson: phép gộp khối là một dòng chảy trên không gian các mô hình, và điểm tới hạn là một điểm bất động."),
    (43.8, "decimate", "Hãy làm phép tính chính xác trong một chiều. Chuỗi spin có hằng số ghép K giữa hai spin kề nhau. Lấy tổng theo mọi spin ở vị trí chẵn. Hai spin lẻ còn lại tương tác với nhau qua một hằng số ghép mới: K phẩy bằng một nửa lôga của cosh hai K."),
    (63.3, "flow1d", "Lặp lại công thức này. Bắt đầu từ K bằng hai, rồi một phẩy hai, rồi không phẩy năm. Mọi điểm đều trôi về không. Trong một chiều, ở mọi nhiệt độ dương, thang đo lớn đều trông như nhiệt độ vô hạn. Vì vậy chuỗi Ising một chiều không có chuyển pha."),
    (82.2, "flow2d", "Trong hai chiều, một phép gần đúng của Migdal và Kadanoff cho công thức K phẩy bằng một nửa lôga của cosh bốn K. Bây giờ có một điểm bất động không tầm thường, K sao xấp xỉ không phẩy ba không năm. Điểm bên trái trôi về không, tức pha mất trật tự. Điểm bên phải trôi ra vô cùng, tức pha trật tự. Điểm bất động là ranh giới, chính là chuyển pha."),
    (108.4, "exponent", "Gần điểm bất động, dòng chảy gần như tuyến tính. Độ dốc lambda cho biết khoảng cách đến điểm tới hạn bị khuếch đại bao nhiêu mỗi bước. Số mũ tới hạn nu bằng lôga hai chia lôga lambda. Phép gần đúng cho khoảng một phẩy ba, so với đáp số chính xác bằng một của Onsager. Không hoàn hảo, nhưng ý tưởng là đúng."),
    (131.2, "universal", "Điều quan trọng nhất là tính phổ quát. Những hệ vi mô rất khác nhau, như nam châm, chất lỏng gần điểm tới hạn hay hợp kim, có thể chảy về cùng một điểm bất động. Khi đó chúng có cùng các số mũ tới hạn, dù chi tiết vi mô khác hẳn nhau. Đó là lý do một mô hình đơn giản như Ising lại dự đoán đúng số mũ của những vật liệu thật."),
    (157.8, "summary", "Tóm lại. Gộp khối là một phép biến đổi thang đo. Lặp lại nó tạo ra dòng chảy trên các hằng số ghép. Một chiều không có điểm bất động khác không, nên không có chuyển pha. Hai chiều có điểm bất động không ổn định, chính là điểm tới hạn, và độ dốc ở đó cho số mũ tới hạn."),
    (179.3, "puzzle", "Câu đố: chuỗi Ising một chiều với K bằng một. Sau một bước lấy tổng theo spin chẵn, K phẩy bằng bao nhiêu?"),
]
