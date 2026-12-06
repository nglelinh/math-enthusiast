"""Lời dẫn tiếng Việt cho reel lwe_noise_toy.py (lwe-noise-toy_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Hệ phương trình sạch: A nhân s bằng b, tính theo modulo mười bảy. Ba phương trình, hai ẩn. Ta lấy phương trình hai trừ hai lần phương trình một, được s hai bằng mười trừ hai mươi hai, tức âm mười hai, đồng dư năm. Thế vào phương trình một: hai s một cộng năm bằng mười một, nên s một bằng ba. Bí mật là ba và năm, chỉ mất vài dòng khử Gauss."),
    (26.5, "noise", "Bây giờ mỗi vế phải bị cộng thêm một nhiễu nhỏ, chỉ âm một, không, hoặc một. Các vế phải trở thành mười hai, chín, mười sáu. Khử y hệt như trước: s hai bằng chín trừ hai lần mười hai, bằng âm mười lăm, đồng dư hai. Rồi s một bằng năm. Kết quả là năm và hai, sai hoàn toàn. Thế vào phương trình ba thì không khớp: năm cộng mười hai bằng mười bảy, đồng dư không, chứ không phải mười sáu."),
    (56.0, "amplify", "Vì sao một nhiễu bé xíu lại phá hết? Mỗi bước khử nhân một hàng với một hệ số tuỳ ý theo modulo q, nên nhiễu bị nhân lên và trộn lẫn. Với q bằng ba nghìn ba trăm hai chín, ta thử khử với n bằng hai, bốn, tám, mười sáu. Nhiễu ban đầu tối đa bằng một, nhưng sai số sau khi khử luôn cỡ một phần tư của q, tức khoảng tám trăm ba mươi hai: hoàn toàn ngẫu nhiên."),
    (84.9, "encrypt", "Vậy người có khoá mã hoá thế nào? Alice muốn gửi bit m bằng một. Cô chọn một tập con các phương trình công khai, ví dụ phương trình một và hai, cộng chúng lại. Vectơ u bằng hai cộng bốn, một cộng ba, tức sáu và bốn. Vế phải cộng thêm tám nhân m: v bằng mười hai cộng chín cộng tám, bằng hai mươi chín, đồng dư mười hai. Alice gửi u và v."),
    (111.4, "decrypt", "Bob biết s bằng ba và năm. Anh tính d bằng v trừ u chuyển vị nhân s. Tích vô hướng sáu nhân ba cộng bốn nhân năm bằng ba mươi tám, đồng dư bốn. Vậy d bằng mười hai trừ bốn, bằng tám. Trên vòng số modulo mười bảy, tám gần tám hơn gần không. Bob kết luận m bằng một. Nếu m bằng không, d sẽ nằm gần không."),
    (136.3, "why", "Vì sao Bob đúng? Thay v và u vào. Tích u chuyển vị nhân s cộng hết các a i nhân s, nên v trừ u chuyển vị s bằng tổng các b i trừ a i nhân s, cộng tám m. Mỗi b i trừ a i nhân s chính là nhiễu e i. Vậy d bằng tổng nhiễu cộng tám m. Chỉ cần tổng nhiễu nhỏ hơn một phần tư q, Bob nhận ra gần không hay gần tám."),
    (164.5, "lattice", "Còn kẻ nghe lén chỉ có A và b. Tìm s tương đương tìm điểm của một lưới gần một điểm cho trước. Nếu có một cơ sở ngắn và gần vuông góc, chỉ cần làm tròn toạ độ là xong. Nhưng nếu lưới được cho bằng một cơ sở dài và lệch, làm tròn cho ra điểm sai. Khi có hàng trăm chiều, việc tìm cơ sở tốt chưa có thuật toán hiệu quả, kể cả trên máy tính lượng tử."),
    (193.0, "summary", "Tóm lại. Không nhiễu thì khử Gauss giải được trong vài bước. Có nhiễu nhỏ thì khử Gauss cho kết quả ngẫu nhiên. Người có khoá thì trừ đi tích vô hướng và chỉ còn nhiễu nhỏ cộng với tám m. Còn người không có khoá phải giải bài toán điểm lưới gần nhất."),
    (211.6, "puzzle", "Câu đố: mã hoá bit không bằng tập phương trình hai và ba. Tính u, v, rồi d, và cho biết d gần số nào."),
]
