"""Lời dẫn tiếng Việt cho reel prime_spiral.py (prime-spirals-polar_vi.mp4).

Bản phát hành đầu tiên: video có nhạc nền, chưa có lời. Lời đọc thu sau bằng Gemini TTS (giọng Algenib)
qua prime_spiral_vo.py; nguồn chữ chính là prime_spiral_vo.VO, file này là bản chép kèm mốc thời gian.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ vo/prime_spiral/starts_vi.json khi render bản 1080p60 (sẽ đổi khi render lại theo độ dài lời thật).
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.00, 'intro',
     'Mình thử một trò chơi với số nguyên tố. Mỗi số nguyên tố p là một điểm. Khoảng cách từ tâm bằng p, và góc quay bằng p radian. Số hai nằm ở góc hai radian, số ba ở góc ba radian, rồi năm, bảy, mười một, cứ thế tiếp tục. Mười hai số nguyên tố đầu tiên trông khá lộn xộn.'),
    (21.23, 'ints',
     'Trước khi xem riêng số nguyên tố, mình vẽ tất cả các số nguyên, màu xám. Thu nhỏ hình lại, các điểm bắt đầu xếp thành sáu cánh xoắn ốc. Lý do là sáu radian gần bằng một vòng. Một vòng là hai pi, khoảng sáu phẩy hai tám. Nên n và n cộng sáu nằm gần cùng một hướng. Tô màu theo số dư khi chia cho sáu, mỗi cánh là một số dư.'),
    (46.80, 'primes6',
     'Bây giờ chỉ giữ lại số nguyên tố. Bốn cánh biến mất. Cánh dư không, dư hai, dư bốn toàn là số chẵn. Cánh dư ba toàn là bội của ba. Chỉ còn cánh dư một và cánh dư năm, cộng thêm hai điểm lẻ loi là số hai và số ba.'),
    (64.73, 'zoom44',
     'Thu nhỏ tiếp, tới khoảng hai mươi nghìn. Sáu cánh tan ra, và xuất hiện bốn mươi bốn cánh mới. Lần này là vì bốn mươi bốn radian rất gần bảy vòng. Bốn mươi bốn chia bảy bằng sáu phẩy hai tám năm bảy, gần hai pi hơn nhiều. Tô màu theo số dư khi chia cho bốn mươi bốn. Giữ lại số nguyên tố, chỉ còn hai mươi cánh. Đó là những số dư không có ước chung với bốn mươi bốn. Có đúng hai mươi số dư như vậy, ta viết phi của bốn mươi bốn bằng hai mươi.'),
    (99.00, 'drift',
     'Nhìn riêng một cánh, ví dụ các số chia bốn mươi bốn dư một. Mỗi bước cộng bốn mươi bốn, góc chỉ lệch thêm khoảng không phẩy không một tám radian. Lệch rất ít, nhưng cộng dồn lại, cánh cong dần thành xoắn ốc.'),
    (114.27, 'zoom710',
     'Thu nhỏ thêm nữa, tới hơn sáu trăm nghìn, tức là khoảng năm mươi nghìn số nguyên tố. Các xoắn ốc duỗi thẳng ra thành các tia. Lần này là bảy trăm mười radian. Bảy trăm mười chia một trăm mười ba gần hai pi tới sáu chữ số thập phân. Nên mỗi bước cộng bảy trăm mười, góc gần như không đổi.'),
    (135.87, 'count',
     'Thử đếm số tia. Đi một vòng quanh tâm, đếm từng tia một. Kết quả là hai trăm tám mươi tia.'),
    (146.97, 'why280',
     'Tại sao lại là hai trăm tám mươi? Vẽ lại tất cả số nguyên, ta có bảy trăm mười tia, mỗi tia là một số dư. Bỏ số chẵn, còn ba trăm năm mươi lăm. Bỏ bội của năm, còn hai trăm tám mươi tư. Bỏ bội của bảy mươi mốt, còn hai trăm tám mươi. Đó là những số dư nguyên tố cùng nhau với bảy trăm mười. Giữ lại số nguyên tố, vẫn đúng hai trăm tám mươi tia đó.'),
    (174.90, 'dirichlet',
     'Mỗi cánh có chứa vô hạn số nguyên tố không? Định lý Dirichlet nói là có. Hơn nữa, các cánh chia đều nhau. Đếm số nguyên tố trong hai mươi cánh của bốn mươi bốn, các cột gần như cao bằng nhau. Giả thuyết Riemann mở rộng, nếu đúng, sẽ cho biết độ lệch giữa các cột nhỏ tới mức nào. Đây chỉ là liên hệ gián tiếp. Hình xoắn ốc không chứng minh gì về giả thuyết đó.'),
    (202.43, 'outro',
     'Tóm lại. Hình xoắn ốc đến từ việc bốn mươi bốn trên bảy, và bảy trăm mười trên một trăm mười ba, rất gần hai pi. Số cánh giữ được số nguyên tố là phi của bốn mươi bốn, bằng hai mươi, và phi của bảy trăm mười, bằng hai trăm tám mươi. Còn việc cánh nào cũng có vô hạn số nguyên tố là nhờ định lý Dirichlet.'),
]
