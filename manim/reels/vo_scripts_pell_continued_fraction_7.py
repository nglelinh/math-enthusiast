"""Lời dẫn tiếng Việt cho reel pell_continued_fraction_7.py (pell-continued-fraction-7_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Tìm số nguyên dương x và y sao cho x bình phương trừ bảy nhân y bình phương bằng một. Thử y bằng một: bảy cộng một là tám, không phải số chính phương. Y bằng hai: hai mươi chín, cũng không. Y bằng ba: sáu mươi ba cộng một là sáu mươi tư, đúng bằng tám bình phương. Vậy x bằng tám, y bằng ba. Thử từng số thì may mắn mới thấy. Có cách làm có hệ thống không?"),
    (28.2, "why", "Có. Phân tích hiệu hai bình phương: x trừ y căn bảy, nhân x cộng y căn bảy, bằng một. Chia hai vế cho y nhân x cộng y căn bảy, ta được x chia y trừ căn bảy bằng một chia y nhân x cộng y căn bảy. Vế phải rất bé. Nghĩa là mọi nghiệm đều cho một phân số x chia y gần căn bảy một cách đặc biệt tốt. Phân số liên tục cho đúng loại phân số đó."),
    (57.1, "cf", "Khai triển căn bảy từng bước. Căn bảy bằng hai cộng căn bảy trừ hai. Lấy nghịch đảo phần dư rồi nhân liên hợp, ta được căn bảy cộng hai, chia ba. Giá trị này khoảng một phẩy năm lăm, tách phần nguyên một. Lặp lại: tách một, tách một, rồi tới căn bảy cộng hai, tách phần nguyên bốn. Phần dư quay về đúng căn bảy trừ hai như ở bước đầu, nên dãy lặp. Căn bảy bằng hai, chấm phẩy, một, một, một, bốn, rồi lặp lại mãi."),
    (88.3, "table", "Từ các phần nguyên, tính các phân số xấp xỉ bằng công thức: tử mới bằng phần nguyên nhân tử trước, cộng tử trước nữa. Mẫu làm tương tự. Ta được hai chia một, ba chia một, năm chia hai, tám chia ba. Với mỗi phân số, tính p bình phương trừ bảy q bình phương: trừ ba, hai, trừ ba, và một."),
    (110.5, "zigzag", "Trên trục số, các phân số này nhảy qua lại hai bên căn bảy và ngày càng gần: hai, ba, hai rưỡi, rồi tám phần ba. Tới tám phần ba thì sai số chỉ còn hai phần trăm."),
    (124.3, "pattern", "Có một quy luật đẹp. Các giá trị trừ ba, hai, trừ ba, một chính là các mẫu số ba, hai, ba, một xuất hiện trong thuật toán, với dấu đan xen. Khi mẫu số bằng một, hiệu bằng một, và ta được nghiệm. Chu kỳ kết thúc ở phân số tám chia ba."),
    (143.5, "power", "Có nghiệm đầu tiên, các nghiệm khác nhận được bằng cách nâng lên luỹ thừa. Bình phương tám cộng ba căn bảy: sáu mươi tư cộng bốn mươi tám căn bảy cộng sáu mươi ba, bằng một trăm hai mươi bảy cộng bốn mươi tám căn bảy. Kiểm tra: một trăm hai mươi bảy bình phương trừ bảy nhân bốn mươi tám bình phương bằng một. Lũy thừa ba cho hai nghìn không trăm hai mươi bốn và bảy trăm sáu mươi lăm. Mỗi nghiệm mới cũng nằm ở cuối một chu kỳ của phân số liên tục."),
    (177.4, "big", "Nghiệm nhỏ nhất không phải lúc nào cũng nhỏ. Với d bằng mười ba, nghiệm nhỏ nhất đã là sáu trăm bốn mươi chín và một trăm tám mươi. Với d bằng sáu mươi mốt, x có mười chữ số. Chu kỳ phân số liên tục càng dài thì nghiệm nhỏ nhất càng có thể lớn: chu kỳ bằng một, hai, bốn, năm, mười một."),
    (200.3, "summary", "Tóm lại. Nghiệm của x bình phương trừ d y bình phương bằng một cho phân số x chia y rất gần căn d. Phân số liên tục của căn d tuần hoàn, và cuối chu kỳ đầu tiên cho nghiệm nhỏ nhất. Mọi nghiệm khác là luỹ thừa của nghiệm đó."),
    (218.2, "puzzle", "Câu đố: khai triển căn ba thành phân số liên tục, rồi tìm nghiệm nhỏ nhất của x bình phương trừ ba y bình phương bằng một."),
]
