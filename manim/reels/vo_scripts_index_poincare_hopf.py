"""Lời dẫn tiếng Việt cho reel index_poincare_hopf.py (poincare-hopf-index_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Hãy vẽ một vòng tròn quanh một điểm và đặt mũi tên của trường vectơ tại mỗi điểm trên vòng. Khi đi hết một vòng, mũi tên quay được bao nhiêu vòng? Với trường f bằng z, mũi tên quay đúng một vòng. Với f bằng z bình phương, hai vòng. Với liên hợp của z, một vòng theo chiều ngược lại. Số vòng đó là chỉ số của điểm không."),
    (24.8, "fields", "Đây là bốn trường quanh một điểm không. Nguồn, tâm và hố đều có chỉ số cộng một: mũi tên quay một vòng theo chiều dương. Điểm yên ngựa có chỉ số trừ một. Trường z bình phương có chỉ số hai. Chỉ số là một số nguyên, và nó không đổi nếu ta uốn trường một chút."),
    (45.3, "ph", "Định lý Poincaré–Hopf nói: trên một mặt kín, tổng chỉ số của mọi điểm không của một trường vectơ bằng đặc trưng Euler của mặt. Mặt cầu có đặc trưng Euler bằng hai, nên mọi trường trên mặt cầu có điểm không. Đó là định lý quả bóng có lông: không thể chải phẳng lông trên quả bóng. Mặt xuyến có đặc trưng Euler bằng không, và ta chải được lông theo vòng tròn, không có điểm không nào."),
    (72.9, "euler", "Đặc trưng Euler có thể đếm bằng tổ hợp: số đỉnh trừ số cạnh cộng số mặt. Hình lập phương có tám đỉnh, mười hai cạnh, sáu mặt, được hai. Chia mặt xuyến thành lưới bốn nhân bốn: mười sáu đỉnh, ba mươi hai cạnh, mười sáu mặt, được không. Kết quả không phụ thuộc cách chia. Đó là một bất biến tôpô."),
    (95.1, "finite", "Bây giờ lên khung đại số tuyến tính. Với ma trận A từ R mũ n sang R mũ m, chỉ số là số chiều của nhân trừ số chiều của đối nhân. Ma trận hạng ba có nhân hai chiều, đối nhân không, chỉ số hai. Ma trận hạng hai có nhân ba chiều, đối nhân một, chỉ số vẫn hai. Chỉ số bằng n trừ m, không phụ thuộc vào giá trị cụ thể của ma trận."),
    (122.6, "as", "Định lý Atiyah–Singer đưa ý tưởng này lên không gian vô hạn chiều. Với một toán tử elliptic D trên đa tạp, chỉ số giải tích, số chiều nhân trừ số chiều đối nhân, bằng một số tôpô tính từ hình học của đa tạp. Trường hợp đơn giản nhất là Gauss–Bonnet."),
    (141.1, "gb", "Gauss–Bonnet nói: tích phân độ cong Gauss chia cho hai pi bằng đặc trưng Euler. Mặt cầu bán kính R có độ cong một chia R bình phương, diện tích bốn pi R bình phương, nên kết quả luôn là hai, dù R bằng một, hai hay ba. Độ cong là thông tin cục bộ, nhưng tích phân của nó là một số nguyên tôpô."),
    (164.0, "summary", "Tóm lại. Chỉ số của điểm không là số vòng quay của trường. Tổng chỉ số bằng đặc trưng Euler. Trong đại số tuyến tính, chỉ số bằng n trừ m. Và Atiyah–Singer nối chỉ số giải tích của toán tử elliptic với một số tôpô."),
    (179.9, "puzzle", "Câu đố: một mặt kín có hai lỗ, đặc trưng Euler bằng trừ hai. Tổng chỉ số các điểm không của một trường vectơ trên mặt đó là bao nhiêu?"),
]
