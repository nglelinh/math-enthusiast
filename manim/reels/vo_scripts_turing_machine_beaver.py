"""Lời dẫn tiếng Việt cho reel turing_machine_beaver.py (turing-machine-busy-beaver_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Giải Turing mang tên người đã định nghĩa thế nào là tính toán. Máy Turing chỉ có ba thứ: một băng chia ô, mỗi ô ghi không hoặc một; một đầu đọc đứng ở một ô; và một bảng quy tắc nhỏ. Mỗi bước, máy đọc ô hiện tại, rồi theo bảng: ghi một ký hiệu, dịch sang trái hoặc phải, và chuyển sang trạng thái mới."),
    (23.5, "inc", "Ví dụ đầu tiên: cộng một vào số nhị phân một không một một. Ở trạng thái chạy, đầu đọc đi sang phải cho tới ô trống ở cuối. Rồi nó quay lại, chuyển sang trạng thái nhớ. Gặp số một thì ghi không và đi tiếp sang trái, vì phải nhớ một. Gặp số không thì ghi một và dừng. Kết quả là một một không không, đúng bằng mười một cộng một bằng mười hai."),
    (50.4, "bb2", "Bây giờ một câu hỏi lạ hơn. Với hai trạng thái và băng ban đầu toàn số không, máy nào chạy lâu nhất rồi mới dừng? Đây là bài toán hải ly bận rộn. Nhà vô địch hai trạng thái chạy sáu bước và để lại bốn số một. Hãy theo dõi đầu đọc đi tới đi lui."),
    (70.9, "bb3", "Với ba trạng thái, máy dưới đây ghi được sáu số một sau mười bốn bước, nhiều số một nhất có thể. Máy chạy lâu nhất trong ba trạng thái chạy hai mươi mốt bước. Mỗi trạng thái thêm vào cho phép máy làm những việc phức tạp hơn rất nhiều. Để ý cách đầu đọc quét qua lại, mỗi lượt lại kéo dài dãy số một thêm một chút, rồi gặp đúng ô số một ở trạng thái A thì dừng."),
    (99.4, "growth", "Số bước tối đa tăng rất nhanh. Một trạng thái: một bước. Hai: sáu. Ba: hai mươi mốt. Bốn: một trăm lẻ bảy. Năm: bốn mươi bảy triệu một trăm bảy mươi sáu nghìn tám trăm bảy mươi, mới được chứng minh năm hai nghìn không trăm hai mươi tư nhờ máy tính kiểm chứng. Với sáu trạng thái, con số lớn hơn cả một tháp lũy thừa mười cao mười lăm tầng. Hàm này tăng nhanh hơn mọi hàm tính được, nên không chương trình nào tính được nó."),
    (130.6, "church", "Vì sao một mô hình đơn giản như vậy lại quan trọng? Luận đề Church–Turing nói rằng mọi thứ có thể tính bằng một quy trình máy móc đều tính được bằng máy Turing. Từ một băng và một bảng quy tắc, ta có định nghĩa chính xác cho khái niệm thuật toán, và cũng thấy được giới hạn: có những câu hỏi không máy nào trả lời được. Bài toán dừng là ví dụ nổi tiếng nhất, và hải ly bận rộn chính là bài toán dừng dưới dạng một con số."),
    (162.8, "summary", "Tóm lại. Máy Turing gồm băng, đầu đọc và bảng quy tắc. Nó cộng một được, và làm được mọi thuật toán. Hải ly bận rộn đếm số bước tối đa trước khi dừng; dãy này tăng nhanh hơn mọi hàm tính được. Đó là nền tảng lý thuyết của giải Turing."),
    (181.4, "puzzle", "Câu đố: máy cộng một chạy trên băng một một một. Kết quả là gì, và đầu đọc phải đổi bao nhiêu ô?"),
]
