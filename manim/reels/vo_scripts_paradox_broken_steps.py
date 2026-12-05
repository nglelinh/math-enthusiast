"""Lời dẫn tiếng Việt cho reel paradox_broken_steps.py (paradox-broken-steps_vi.mp4).

Bản đầu: video câm. Lời đọc thu sau theo đúng các nhịp dưới đây.
Định dạng: (giây bắt đầu, tên nhịp, lời nói). Mốc giây lấy từ dòng "BEAT" khi dựng bản 1080p30.
"""

BEATS = [
    (0.0, "hook", "Một chứng minh rằng hai bằng một. Cho a bằng b. Nhân hai vế với a. Trừ b bình ở cả hai vế. Phân tích thành nhân tử. Chia hai vế cho a trừ b. Còn a cộng b bằng b, tức hai b bằng b, và hai bằng một. Mỗi bước trông rất hợp lệ. Vậy sai ở đâu?"),
    (20.9, "bug", "Thử với số cụ thể, a bằng b bằng một. Dòng phân tích nhân tử là hai nhân không bằng một nhân không, hoàn toàn đúng. Nhưng bước tiếp theo chia cả hai vế cho a trừ b, tức là chia cho không. Từ hai nhân không bằng một nhân không, không thể bỏ số không để suy ra hai bằng một. Phép chia chỉ hợp lệ khi số chia khác không."),
    (46.1, "russell", "Nghịch lý Russell cũng là một bước bị gãy, nhưng ở tầng nền móng. Gọi R là tập của mọi tập không chứa chính nó. Hỏi R có thuộc R không? Nếu R thuộc R, theo định nghĩa thì R không thuộc R. Nếu R không thuộc R, thì R thỏa điều kiện, nên R thuộc R. Cả hai trường hợp đều mâu thuẫn."),
    (68.6, "diagonal", "Xem bằng bảng. Mỗi dòng là một tập, mỗi cột cũng là một tập, ô xanh nghĩa là tập ở dòng chứa tập ở cột. Lấy đường chéo rồi đảo màu từng ô. Dòng mới khác mọi dòng có sẵn ít nhất ở một ô, đúng ô trên đường chéo. Vậy R không thể là một dòng của bảng. Bước gãy là giả sử với mọi tính chất đều có một tập tương ứng. Lý thuyết tập hợp tiên đề chỉ cho phép lọc ra từ một tập đã có."),
    (99.8, "vitali", "Nghịch lý độ đo. Trên đường tròn, quay một góc vô tỉ lần lượt mãi: các điểm không bao giờ trùng lại và phủ dày đường tròn. Gom các điểm khác nhau một góc hữu tỉ vào cùng một lớp. Dùng tiên đề chọn, lấy từ mỗi lớp đúng một điểm, được tập Vitali V."),
    (119.3, "vitali2", "Quay V theo mọi góc hữu tỉ, ta được đếm được bản sao rời nhau, phủ kín đường tròn. Các bản sao có cùng độ dài, gọi là m. Cộng lại phải bằng độ dài đường tròn. Nếu m bằng không, tổng bằng không. Nếu m dương, tổng bằng vô cùng. Không có giá trị nào đúng, nên V không có độ dài. Bước gãy là đòi mọi tập đều đo được."),
    (144.5, "free", "Cốt lõi của nghịch lý Banach Tarski là cây này. Mỗi đỉnh là một từ tạo bởi a, b và nghịch đảo của chúng. Chia cây thành bốn nhánh theo chữ cái đầu tiên. Nhân nhánh a nghịch đảo với a: chữ đầu bị triệt tiêu, nhánh đó phình ra thành gần như cả cây, gồm ba nhánh còn lại và gốc. Vậy nhánh a cùng với a nhân nhánh a nghịch đảo đã ghép đủ cả cây. Làm tương tự với b. Từ bốn mảnh, ta được hai cây đầy đủ."),
    (176.4, "bt", "Các phép quay của mặt cầu chứa một bản sao của cây này. Nhờ tiên đề chọn, ta chia quả cầu thành vài mảnh, rồi chỉ dùng phép quay và tịnh tiến để ghép thành hai quả cầu giống hệt. Không có gì sai về logic. Các mảnh không đo được thể tích, nên không mâu thuẫn với việc bảo toàn thể tích."),
    (198.6, "summary", "Tóm lại. Hai bằng một: chia cho không. Russell: cho phép mọi tính chất tạo thành tập. Vitali và Banach Tarski: đòi mọi tập đều có độ dài hay thể tích. Mỗi nghịch lý chỉ ra một bước ta tưởng là hiển nhiên nhưng không được phép."),
    (214.9, "puzzle", "Câu đố: tìm bước sai trong chuỗi sau. Trừ một bằng căn trừ một bình phương, bằng căn của trừ một nhân trừ một, bằng căn một, bằng một."),
]
