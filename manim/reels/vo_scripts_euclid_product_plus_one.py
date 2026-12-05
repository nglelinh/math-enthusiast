"""Lời dẫn tiếng Việt cho reel euclid_product_plus_one.py (euclid-product-plus-one_vi.mp4).

Bản đầu: video câm. Lời đọc sẽ thu sau (Gemini TTS, giọng Algenib) theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Đi dọc trục số, cứ gặp số nguyên tố là một chấm sáng lên. Hai, ba, năm, bảy, mười một. Càng đi xa, các chấm càng thưa. Vậy có lúc nào chúng hết hẳn không?"),
    (20.2, "sieve", "Thử sàng các số từ một đến một trăm. Gạch bội của hai, rồi bội của ba, của năm, của bảy. Còn lại hai mươi lăm số nguyên tố. Sàng cho thấy chúng thưa dần, nhưng không cho biết chúng có hết hay không."),
    (36.0, "assume", "Euclid trả lời bằng một mẹo rất gọn. Giả sử ai đó đưa ra một danh sách đầy đủ, ví dụ chỉ có ba số nguyên tố: hai, ba và năm."),
    (47.0, "build", "Nhân hết chúng lại. Hai nhân ba nhân năm bằng ba mươi. Ba mươi chấm này xếp vừa khít thành hình chữ nhật. Rồi thêm đúng một chấm nữa. Ta được ba mươi mốt."),
    (60.8, "remainder", "Chia ba mươi mốt chấm thành từng cặp: thừa một. Chia thành nhóm ba: lại thừa một. Nhóm năm: vẫn thừa một. Lý do nằm ngay trong phép biến đổi. Ba mươi chia hết cho mọi số trong danh sách, nên ba mươi cộng một luôn dư một."),
    (85.6, "general", "Viết tổng quát. N bằng p một nhân p hai, cứ thế đến p n, rồi cộng một. Muốn chia cho p hai, ta đưa p hai ra phía trước, phần còn lại gom vào trong ngoặc. Lúc này N bằng p hai nhân một số nguyên, cộng một. Vậy N chia p hai dư một. Với mọi p trong danh sách cũng vậy."),
    (108.1, "newprime", "Nhưng N lớn hơn một, nên N có ít nhất một ước nguyên tố. Gọi ước đó là q. Nếu q nằm trong danh sách thì N chia q phải dư một, không thể chia hết. Vậy q là một số nguyên tố mới. Danh sách ban đầu chưa đầy đủ."),
    (126.3, "smallest", "Vì sao N chắc chắn có ước nguyên tố? Lấy ước nhỏ nhất của N mà lớn hơn một, gọi là d. Nếu d tách được thành a nhân b, thì a cũng là ước của N, và a nhỏ hơn d. Điều đó trái với cách chọn d. Vậy d là số nguyên tố. Ví dụ chín mươi mốt: thử hai, ba, năm đều không được, đến bảy thì chia hết."),
    (151.5, "tower", "Một hiểu lầm hay gặp: tích cộng một luôn là số nguyên tố. Thử lần lượt. Ba, bảy, ba mươi mốt, hai trăm mười một, hai nghìn ba trăm mười một, đều là số nguyên tố. Nhưng đến ba mươi nghìn không trăm ba mươi mốt thì không. Nó bằng năm mươi chín nhân năm trăm lẻ chín."),
    (171.4, "tree", "Dù vậy, lập luận vẫn đúng. Năm mươi chín và năm trăm lẻ chín đều không có trong danh sách từ hai đến mười ba. Ta vẫn tìm được số nguyên tố mới, chỉ là nó nằm bên trong N chứ không phải chính N."),
    (187.6, "mullin", "Lặp lại mẹo này mãi, ta được một dãy số. Bắt đầu từ hai. Lấy tích các số đã có, cộng một, rồi chọn ước nguyên tố nhỏ nhất. Ta được ba, bảy, bốn mươi ba, rồi mười ba, năm mươi ba, năm. Các số nhảy lên xuống rất khó đoán. Người ta còn chưa biết dãy này có chứa mọi số nguyên tố hay không."),
    (210.8, "mod4", "Mẹo này còn chạy được trong những tình huống hẹp hơn. Xếp các số lên một đồng hồ bốn vị trí, theo số dư khi chia cho bốn. Nhân hai số nằm ở vị trí một, kết quả vẫn rơi về vị trí một."),
    (226.6, "mod4b", "Giờ lấy các số nguyên tố dạng bốn k cộng ba, ví dụ ba, bảy, mười một. Tính bốn nhân tích của chúng, trừ một, được chín trăm hai mươi ba, nằm ở vị trí ba. Nếu mọi ước của nó đều ở vị trí một thì tích cũng phải ở vị trí một. Vậy phải có một ước ở vị trí ba. Đúng vậy: chín trăm hai mươi ba bằng mười ba nhân bảy mươi mốt, và bảy mươi mốt là số nguyên tố mới dạng bốn k cộng ba."),
    (258.1, "density", "Euclid chỉ nói các số nguyên tố không bao giờ hết, chưa nói chúng thưa đến mức nào. Đường bậc thang này đếm số nguyên tố đến x: hai mươi lăm số dưới một trăm, một trăm sáu mươi tám số dưới một nghìn. Đường cong mảnh là x chia logarit tự nhiên của x, nó bám theo bậc thang. Đó là nội dung của định lý số nguyên tố."),
    (282.6, "summary", "Tóm lại có ba bước. Nhân hết danh sách rồi cộng một. Số mới chia cho mọi số trong danh sách đều dư một. Ước nguyên tố nhỏ nhất của nó là một số nguyên tố mới."),
    (295.5, "puzzle", "Câu đố cho bạn: hai nhân ba nhân năm nhân bảy nhân mười một nhân mười ba nhân mười bảy, cộng một, bằng năm trăm mười nghìn năm trăm mười một. Số này có phải số nguyên tố không? Nếu không, ước nguyên tố nhỏ nhất của nó là bao nhiêu? Bạn để lại đáp án ở phần bình luận nhé."),
]
