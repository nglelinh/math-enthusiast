"""Lời dẫn tiếng Việt cho reel hilbert_hotel_maps.py (hilbert-hotel-maps_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Một khách sạn có vô hạn phòng, đánh số một, hai, ba, và cứ thế mãi. Hôm nay khách sạn kín: phòng nào cũng có người. Một vị khách mới đến xin phòng. Chủ khách sạn nói: được thôi. Bằng cách nào?"),
    (14.6, "shift", "Chủ khách sạn nhờ mỗi khách chuyển sang phòng bên cạnh. Khách phòng n chuyển sang phòng n cộng một. Phòng một trống, khách mới vào ở. Không ai bị mất phòng, vì n cộng một luôn là một phòng có thật. Phép gán n thành n cộng một là một song ánh từ tập các số tự nhiên lên tập các số tự nhiên bỏ đi số một."),
    (38.8, "bus", "Bây giờ một xe buýt chở vô hạn khách đến, hành khách số k, với k bằng một, hai, ba, mãi. Lần này nhích một phòng không đủ. Chủ khách sạn nhờ khách phòng n chuyển sang phòng hai n. Các phòng chẵn đều có người, các phòng lẻ trống hết. Hành khách số k vào phòng hai k trừ một."),
    (60.3, "grid", "Khó hơn nữa: vô hạn chiếc xe buýt, mỗi xe chở vô hạn khách. Ta xếp khách vào một bảng. Hàng i là xe số i, cột j là ghế số j, cả i và j bắt đầu từ không. Ta cần gán mỗi ô của bảng một phòng khác nhau, và không bỏ sót ô nào. Cách làm: đi theo các đường chéo. Đường chéo thứ nhất có một ô, thứ hai có hai ô, thứ ba có ba ô, và cứ thế. Mỗi đường chéo hữu hạn nên rồi sẽ đi hết."),
    (92.2, "formula", "Có công thức cho cách đánh số đó. Phòng của hành khách ở xe i, ghế j là i cộng j nhân i cộng j cộng một, chia hai, cộng j, cộng một. Thử với xe hai, ghế một: ba nhân bốn chia hai bằng sáu, cộng một bằng bảy, cộng một là tám. Trong bảng, ô đó đúng là số tám. Phép gán này là song ánh: biết số phòng, ta tìm lại được xe và ghế."),
    (119.4, "dedekind", "Điều gì xảy ra ở đây? Số tự nhiên và số chẵn tưởng như số chẵn ít hơn, nhưng phép n thành hai n ghép từng phần tử một. Một tập vô hạn có thể song ánh với một phần thực sự của chính nó. Đây là định nghĩa của Dedekind về tập vô hạn."),
    (139.0, "rational", "Cùng cách đó chứng minh tập các số hữu tỷ đếm được. Xếp các phân số p trên q vào bảng, tử số là hàng, mẫu số là cột. Đi theo đường chéo và bỏ qua các phân số chưa tối giản vì đã gặp rồi, như hai phần hai, hay hai phần bốn. Mỗi số hữu tỷ dương nhận đúng một số thứ tự."),
    (161.8, "summary", "Tóm lại. Nhích một chỗ cho thêm một khách. Nhân đôi cho thêm vô hạn khách. Đường chéo cho thêm vô hạn xe buýt. Và tập vô hạn là tập song ánh với một phần của chính nó."),
    (175.1, "puzzle", "Câu đố: hành khách ở xe hai, ghế ba sẽ ở phòng số mấy?"),
]
