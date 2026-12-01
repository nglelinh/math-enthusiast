"""Lời dẫn tiếng Việt cho reel rh_lean.py (rh-euler-zeta-lean_vi.mp4).

Bản phát hành đầu tiên: video có nhạc nền, chưa có lời. Lời đọc thu sau bằng Gemini TTS
qua rh_lean_vo.py; nguồn chữ chính là rh_lean_vo.VO, file này là bản chép kèm mốc thời gian.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ vo/rh_lean/starts_vi.json khi render bản 1080p30 (sẽ đổi khi render lại theo độ dài lời thật).
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.00, 'sieve',
     'Bắt đầu với tổng một, cộng một phần hai mũ s, cộng một phần ba mũ s, cứ thế mãi. Euler gọi tổng này là zeta của s. Nhân cả tổng với một trừ hai mũ trừ s, mọi số hạng có mẫu chẵn biến mất. Nhân tiếp với một trừ ba mũ trừ s, các bội của ba biến mất. Làm tiếp với năm, rồi với bảy. Giống hệt cái sàng Eratosthenes. Sàng hết mọi số nguyên tố thì chỉ còn lại số một.'),
    (29.50, 'product',
     'Đảo ngược lại, ta được công thức tích Euler. Zeta của s bằng tích, trên mọi số nguyên tố p, của một chia cho một trừ p mũ trừ s. Thử với s bằng hai. Riêng số hai cho một phẩy ba ba. Thêm số ba, được một phẩy năm. Thêm năm, bảy, mười một, tích cứ tăng dần về pi bình phương chia sáu, khoảng một phẩy sáu bốn năm. Vế trái chỉ có số nguyên, vế phải chỉ có số nguyên tố.'),
    (58.70, 'continuation',
     'Riemann cho s là số phức. Tổng chỉ hội tụ khi phần thực của s lớn hơn một, là vùng sáng bên phải. Nhưng zeta mở rộng được một cách duy nhất ra cả mặt phẳng, trừ điểm s bằng một. Cách mở rộng này gọi là thác triển giải tích. Ở phía âm, zeta bằng không tại âm hai, âm bốn, âm sáu, và cứ thế. Đó là các không điểm tầm thường.'),
    (84.57, 'zeros',
     'Các không điểm còn lại nằm trong dải từ không đến một. Giả thuyết Riemann nói tất cả nằm trên đúng đường thẳng có phần thực bằng một phần hai. Cho s chạy dần lên trên đường này. Giá trị zeta vẽ ra một đường cong xoắn vòng. Mỗi lần đường cong đi qua gốc toạ độ, ta có một không điểm. Mười bốn phẩy một ba, hai mươi mốt phẩy không hai, hai mươi lăm phẩy không một, và cứ thế.'),
    (113.50, 'primes',
     'Vì sao các không điểm quan trọng? Vì chúng điều khiển việc đếm số nguyên tố. Gọi pi của x là số số nguyên tố không vượt quá x. Định lý số nguyên tố nói pi của x xấp xỉ x chia lôgarit tự nhiên của x. Hàm tích phân lôgarit li của x còn bám sát hơn. Tới một triệu có bảy mươi tám nghìn bốn trăm chín mươi tám số nguyên tố, còn li cho khoảng bảy mươi tám nghìn sáu trăm hai mươi tám. Giả thuyết Riemann tương đương với việc sai số luôn nhỏ, cỡ căn x nhân lôgarit x.'),
    (149.37, 'numerics',
     'Hơn một trăm năm, người ta kiểm tra bằng máy tính. Năm hai nghìn không trăm lẻ bốn, Gourdon kiểm tra mười nghìn tỷ không điểm đầu tiên. Tất cả đều nằm trên đường một phần hai. Nhưng kiểm tra nhiều đến đâu cũng chưa phải là chứng minh.'),
    (166.90, 'lean',
     'Ngày hai mươi tháng mười một năm hai nghìn không trăm hai mươi sáu, Levent Alpöge ở Anthropic, làm việc cùng Claude, công bố một chứng minh giả thuyết Riemann viết bằng Lean, dài hơn mười bảy triệu dòng. Cộng đồng Lean và Mathlib, cùng Andrew Sutherland ở MIT, đã chạy lại bằng nhiều bộ kiểm tra độc lập, và tất cả đều chấp nhận. Chứng minh còn bao gồm giả thuyết Riemann mở rộng cho các hàm L Dirichlet. Ngày hai mươi lăm tháng mười một, Luke Sernau công bố một bản rút gọn, khoảng bảy mươi sáu nghìn dòng mã, cũng đã qua kiểm tra máy.'),
    (204.10, 'outro',
     'Tóm lại. Tích Euler nối số nguyên tố với hàm zeta. Các không điểm của zeta điều khiển sai số khi đếm số nguyên tố. Điều Riemann đoán từ năm một tám năm chín giờ đã được máy kiểm chứng. Việc tiếp theo là để các nhà toán học đọc và hiểu những ý tưởng mới trong chứng minh.'),
]
