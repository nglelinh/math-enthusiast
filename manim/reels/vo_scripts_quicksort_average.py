"""Lời dẫn tiếng Việt cho reel quicksort_average.py (quicksort-average-comparisons_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Quicksort chọn một phần tử chốt, chia mảng thành nhỏ hơn chốt và lớn hơn chốt, rồi làm tiếp trên hai nửa. Mỗi lần chia với đoạn n phần tử tốn đúng n trừ một phép so sánh. Hãy xem một lần chạy trên mười phần tử. Tổng số phép so sánh phụ thuộc vào việc chốt rơi vào chỗ nào. Câu hỏi: trung bình trên mọi thứ tự có thể, ta tốn bao nhiêu phép so sánh?"),
    (27.2, "recurrence", "Gọi C n là số phép so sánh trung bình. Chốt có thể đứng ở thứ hạng k bất kỳ, mỗi khả năng với xác suất một phần n. Khi đó hai nửa có cỡ k và n trừ một trừ k. Vậy C n bằng n trừ một, cộng trung bình của C k cộng C n trừ một trừ k. Hai tổng này giống hệt nhau nên gộp lại thành hai phần n nhân tổng các C k."),
    (55.0, "small", "Thử các giá trị nhỏ. C không và C một bằng không. C hai bằng một. C ba bằng hai, cộng hai phần ba nhân một, bằng tám phần ba. C bốn bằng ba, cộng một phần hai nhân một cộng tám phần ba, bằng hai mươi chín phần sáu. Các số cứ phức tạp dần, ta cần một công thức đóng."),
    (76.9, "trick", "Mẹo là nhân hai vế với n để mất mẫu số. Ta được n nhân C n bằng n nhân n trừ một, cộng hai tổng C k. Viết lại cho n trừ một rồi trừ hai đẳng thức: phần lớn tổng triệt tiêu, chỉ còn hai nhân C n trừ một. Chuyển vế, ta được n nhân C n bằng n cộng một nhân C n trừ một, cộng hai nhân n trừ một."),
    (103.1, "divide", "Chia hai vế cho n nhân n cộng một. Vế trái thành C n chia n cộng một. Vế phải là C n trừ một chia n, cộng hai nhân n trừ một chia n nhân n cộng một. Đặt D n bằng C n chia n cộng một. Khi đó hiệu D n trừ D n trừ một bằng một phân thức. Tách phân thức đơn giản: bốn chia n cộng một, trừ hai chia n."),
    (130.0, "telescope", "Cộng các hiệu từ hai đến n: nhiều số hạng triệt tiêu theo kiểu viết gọn. Tổng của bốn chia k cộng một cho ta bốn lần số điều hoà, tổng của hai chia k cho ta hai lần số điều hoà. Sau khi gọn lại, D n bằng hai H n, cộng bốn chia n cộng một, trừ bốn. Nhân với n cộng một: C n bằng hai nhân n cộng một nhân H n, trừ bốn n."),
    (157.5, "check", "Kiểm tra. Với n bằng bốn, H bốn bằng hai mươi lăm phần mười hai. Hai nhân năm nhân hai mươi lăm phần mười hai là một trăm hai mươi lăm phần sáu, trừ mười sáu bằng hai mươi chín phần sáu, đúng bằng giá trị tính tay. Ta cũng chạy mô phỏng: với một trăm phần tử, chạy hai nghìn lần, trung bình rất gần với công thức."),
    (181.7, "asymptotic", "Số điều hoà H n xấp xỉ lô ga rít tự nhiên của n. Nên C n xấp xỉ hai n lô ga rít tự nhiên của n, tức khoảng một phẩy ba chín n nhân lô ga rít cơ số hai của n. Chỉ nhiều hơn phương án tốt nhất có thể khoảng ba mươi chín phần trăm. Vậy quicksort ngẫu nhiên trung bình gần tối ưu, dù trường hợp xấu nhất là n bình phương."),
    (208.6, "summary", "Tóm lại. Chốt ngẫu nhiên cho truy hồi C n bằng n trừ một cộng hai phần n tổng C k. Nhân với n rồi trừ cho bước trước để triệt tiêu tổng. Chia cho n nhân n cộng một để viết gọn. Cuối cùng C n bằng hai nhân n cộng một nhân H n trừ bốn n."),
    (228.8, "puzzle", "Câu đố: dùng công thức, tính C năm. Gợi ý: H năm bằng một trăm ba mươi bảy phần sáu mươi."),
]
