"""Lời dẫn tiếng Việt cho reel subset_sum_verify.py (subset-sum-verify_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Cho tám số: mười bốn, chín, hai mươi ba, bảy, ba mươi mốt, mười tám, năm và hai mươi sáu. Có tập con nào cộng lại đúng chín mươi không? Nếu ai đó đưa ta đáp án, mười bốn, chín, hai mươi ba, mười tám và hai mươi sáu, ta chỉ cần cộng năm số là biết đúng hay sai. Kiểm tra đáp án thì nhanh. Nhưng tự tìm ra đáp án thì sao? Hai việc này khác nhau rất xa, và sự khác biệt ấy chính là câu chuyện của cả video hôm nay."),
    (32.9, "brute", "Cách đơn giản nhất là thử hết. Mỗi số có hai khả năng, chọn hoặc không chọn, nên tám số cho hai trăm năm mươi sáu tập con. Ta đếm theo hệ nhị phân: mỗi bit là một số được chọn. Máy tính cộng từng tập, so với chín mươi, và dừng khi gặp tập đúng. Với tám số thì vẫn nhanh."),
    (54.7, "growth", "Nhưng hãy thêm số. Mười sáu số có sáu mươi lăm nghìn tập con. Ba mươi số có hơn một tỉ, máy mất một giây. Bốn mươi số mất mười tám phút. Năm mươi số mất mười ba ngày. Sáu mươi số mất ba mươi sáu năm, trong khi kiểm tra một đáp án chỉ cần sáu mươi phép cộng. Mỗi số thêm vào làm thời gian tìm gấp đôi. Hãy nhớ con số này: sáu mươi số, ba mươi sáu năm."),
    (83.3, "meet", "Có cách thông minh hơn: chia đôi. Với tám số, ta tính tổng của mười sáu tập con bên trái và mười sáu tập con bên phải, rồi sắp xếp. Ta tìm một tổng trái và một tổng phải cộng lại bằng chín mươi. Chỉ cần ba mươi hai tổng thay vì hai trăm năm mươi sáu. Với sáu mươi số, còn khoảng hai mũ ba mươi mốt phép, nhưng phải nhớ hai mũ ba mươi tổng. Vẫn là hàm mũ."),
    (111.5, "dp", "Nếu các số nhỏ, quy hoạch động giúp được. Ta theo dõi những tổng đạt được, từ không đến chín mươi. Thêm mỗi số, tập các tổng đạt được tăng lên. Chỉ cần tám nhân chín mươi, khoảng bảy trăm hai mươi ô. Nhưng nếu các số có sáu mươi chữ số, bảng này khổng lồ. Độ dài của đầu vào mới là thước đo, không phải độ lớn của số."),
    (136.3, "np", "Đây chính là hình ảnh của lớp NP. Một bài toán thuộc NP nếu mỗi đáp án đúng có chứng chỉ, và ta kiểm tra chứng chỉ ấy trong thời gian đa thức. Bài toán tổng tập con thuộc NP. Câu hỏi triệu đô là: có luôn tìm được nhanh như kiểm tra không? Đó là P so với NP, và đến nay chưa ai chứng minh được. Nói cách khác, ta dễ dàng nhận ra lời giải khi nhìn thấy nó, nhưng chưa biết có cách nào tìm ra nó thật nhanh."),
    (168.5, "summary", "Tóm lại. Kiểm tra một đáp án chỉ tốn khoảng n phép cộng. Tìm đáp án bằng cách thử hết tốn hai mũ n. Chia đôi giảm xuống hai mũ n phần hai, nhưng vẫn là hàm mũ. Và chưa ai biết có thuật toán đa thức hay không."),
    (185.5, "puzzle", "Câu đố: với bốn mươi số và một tỉ phép thử mỗi giây, vét cạn mất bao lâu?"),
]
