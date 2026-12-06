"""Lời dẫn tiếng Việt cho reel energy_from_newton.py (energy-from-newton_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Một vật nặng gắn vào lò xo, dao động qua lại. Định luật Newton cho: m nhân x hai chấm bằng trừ k x. Phương trình này giải được, nhưng có một cách nhìn nhanh hơn: tìm một đại lượng không đổi trong suốt chuyển động. Chỉ cần một phép nhân và hai lần nhận ra đạo hàm."),
    (20.5, "multiply", "Phép biến đổi thứ nhất: nhân hai vế với vận tốc v, bằng x một chấm. Vế trái thành m nhân x hai chấm nhân x một chấm. Vế phải thành trừ k nhân x nhân x một chấm."),
    (34.7, "recognize", "Phép biến đổi thứ hai: nhận ra đạo hàm. Đạo hàm của một nửa v bình phương theo t là v nhân đạo hàm của v, tức x một chấm nhân x hai chấm. Đạo hàm của một nửa x bình phương là x nhân x một chấm. Thay vào, ta được: đạo hàm của một nửa m v bình phương bằng trừ đạo hàm của một nửa k x bình phương. Chuyển vế: đạo hàm của tổng bằng không."),
    (62.6, "conserve", "Vậy một nửa m v bình phương cộng một nửa k x bình phương là hằng số, theo thời gian. Đó là năng lượng: động năng cộng thế năng. Nhìn mô phỏng: khi vật đi qua vị trí cân bằng, động năng lớn nhất, thế năng bằng không. Ở hai đầu, vật dừng, toàn bộ năng lượng là thế năng. Tổng luôn không đổi."),
    (85.1, "phase", "Vẽ cặp vị trí và vận tốc trên mặt phẳng. Vì một nửa m v bình phương cộng một nửa k x bình phương bằng E, điểm này luôn nằm trên một đường elip. Chuyển động tuần hoàn chính là điểm quay đều trên elip đó. Năng lượng lớn hơn thì elip lớn hơn."),
    (104.3, "use", "Dùng ngay để tính mà không cần giải phương trình. Cho m bằng một, k bằng bốn, kéo ra A bằng một rồi thả. Năng lượng là một nửa nhân bốn nhân một, bằng hai. Tại vị trí cân bằng, một nửa nhân một nhân v bình phương bằng hai, nên v bằng hai. Đó là tốc độ lớn nhất."),
    (125.5, "damping", "Thêm ma sát: m x hai chấm bằng trừ k x trừ c nhân x một chấm. Cũng nhân với v: đạo hàm của năng lượng bằng trừ c nhân v bình phương, không dương. Năng lượng giảm dần, và điểm trên mặt phẳng xoắn vào gốc."),
    (142.4, "well", "Cách làm này đúng cho mọi lực có thế năng U. Từ m x hai chấm bằng trừ U phẩy của x, nhân với v, ta được năng lượng một nửa m v bình phương cộng U của x không đổi. Hình cho thấy một giếng thế đôi. Vật chỉ đi được ở nơi U không vượt quá E, và dừng lại ở các điểm quay."),
    (165.6, "summary", "Tóm lại. Nhân phương trình Newton với v, nhận ra đạo hàm của hai vế, ta được định luật bảo toàn năng lượng. Có ma sát thì năng lượng giảm theo c nhân v bình phương. Mọi lực có thế đều cho năng lượng một nửa m v bình phương cộng U không đổi."),
    (0.0, "puzzle", "Câu đố: m bằng hai, k bằng tám, kéo ra A bằng một rồi thả. Tốc độ lớn nhất là bao nhiêu?"),
]
