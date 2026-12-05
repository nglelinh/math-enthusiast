"""Lời đọc tiếng Việt cho reel zeta-landscape-valleys (skill course-manim-voice; Gemini TTS, giọng Algenib).
  python zeta_landscape_vo.py synth             (cần: source ~/.config/gemini/tts.env; không in khoá)
  python zeta_landscape_vo.py mux in.mp4 out.mp4 (ghép lời vào bản câm; video copy, audio aac)
Bản phát hành đầu tiên là video câm. Thời điểm bắt đầu từng cảnh do zeta_landscape.py ghi vào
vo/zeta_landscape/starts_vi.json; bản chép kèm mốc thời gian nằm ở vo_scripts_zeta_landscape.py."""
import hashlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SK = os.path.expanduser("~/teaching/skills/course-manim-voice/scripts")
VO_DIR = os.path.join(HERE, "vo", "zeta_landscape")

VO = {
    "hook": "Nhìn các số nguyên tố trên trục số. Hai, ba, năm, bảy, mười một, mười ba. Khoảng cách giữa chúng lúc gần, lúc xa, trông như ngẫu nhiên. Riemann tìm ra một mặt cong trơn giấu nhịp điệu của chúng. Hôm nay mình bay qua mặt cong đó.",
    "euler": "Cầu nối đầu tiên là của Euler. Cây bút xanh cộng một chia n bình phương, trên mọi số nguyên. Cây bút hồng nhân một chia cho một trừ p mũ trừ hai, chỉ trên số nguyên tố. Hai cây bút chạy về cùng một đích, pi bình phương chia sáu, khoảng một phẩy sáu bốn năm. Đẳng thức tổng bằng tích này đúng khi phần thực của s lớn hơn một.",
    "continuation": "Trên trục thực, zeta của x giảm dần về một khi x lớn. Gần x bằng một, nó vọt lên vô cùng. Đó là cực của hàm zeta. Thác triển giải tích cho ta giá trị ở bên trái. Đồ thị cắt trục hoành tại âm hai, âm bốn, âm sáu, âm tám. Đó là các không điểm tầm thường. Các không điểm thú vị hơn nằm ngoài trục thực, trong dải từ không đến một.",
    "landscape": "Giờ cho s là số phức, s bằng sigma cộng i t. Tại mỗi điểm, ta dựng chiều cao bằng trị tuyệt đối của zeta. Mỗi đường màu chạy dọc theo t với một giá trị sigma. Đường vàng ở giữa là sigma bằng một phần hai, gọi là đường tới hạn. Cột cao ở góc, chỗ sigma bằng một và t bằng không, chính là cực ta vừa thấy.",
    "flyover": "Mình bay dọc theo đường tới hạn. Cây bút vàng đi trên đường sigma bằng một phần hai. Tại t bằng mười bốn phẩy một ba, mặt cong chạm xuống đáy. Đó là không điểm không tầm thường đầu tiên. Rồi hai mươi mốt phẩy không hai. Hai mươi lăm phẩy không một. Ba mươi phẩy bốn hai, ba mươi hai phẩy chín bốn. Biểu đồ phía dưới cho thấy độ cao trên đường vàng chạm không đúng tại các điểm đó.",
    "xi": "Nhìn kỹ thì mặt trị tuyệt đối zeta không đối xứng. Bên trái cao hơn bên phải. Riemann nhân zeta với một thừa số chứa hàm Gamma, được hàm xi. Hàm xi thỏa xi của s bằng xi của một trừ s. Trên thang lôgarit, mặt cong giờ đối xứng gương qua đường tới hạn. Vì vậy các không điểm đi theo cặp, rho và một trừ rho. Cắt đôi mặt cong theo đường tới hạn, ta thấy từng miệng hố chạm đúng mặt sàn.",
    "waves": "Vì sao các miệng hố liên quan đến số nguyên tố? Đây là hàm psi của Chebyshev. Nó nhảy lên lốc p tại mỗi lũy thừa của số nguyên tố p. Von Mangoldt chứng minh psi bằng x, trừ tổng trên các không điểm của x mũ rho chia rho, cộng vài số hạng nhỏ. Dùng một không điểm, ta được một con sóng. Mười không điểm, đường cong bắt đầu có bậc. Hai trăm không điểm, nó bám sát cái cầu thang. Riemann viết công thức tương tự cho hàm J của x, rồi lấy lại pi của x bằng nghịch đảo Möbius. Còn công thức pi của x xấp xỉ Li của x trừ tổng Li của x mũ rho chỉ là cách viết gọn.",
    "error": "Mỗi không điểm rho bằng bê ta cộng i gamma cho một con sóng có biên độ cỡ x mũ bê ta. Trên đường tới hạn, bê ta bằng một phần hai, biên độ cỡ căn x. Tới một triệu, sai số thật giữa pi của x và li của x nằm gọn trong dải hẹp này. Giờ thử kéo một không điểm sang bê ta bằng không phẩy chín. Tại x bằng mười mũ mười, căn x là một trăm nghìn, còn x mũ không phẩy chín là một tỷ, lớn gấp mười nghìn lần. Số nguyên tố không hỗn loạn, chúng vẫn thưa dần như cũ. Chỉ là sai số quanh li của x lớn hơn hẳn. Von Koch năm một chín không một chứng minh: giả thuyết Riemann tương đương với sai số cỡ căn x nhân lốc x.",
    "numerics": "Người ta đã kiểm tra bao nhiêu không điểm? Năm hai nghìn không trăm lẻ bốn, Gourdon kiểm tra mười nghìn tỷ không điểm đầu, nhưng kết quả không đăng trên tạp chí có phản biện. Năm hai nghìn không trăm hai mươi mốt, Platt và Trudgian dùng số học khoảng, kiểm tra chặt chẽ đến độ cao ba nghìn tỷ. Đó là hơn mười hai nghìn tỷ không điểm, tất cả nằm trên đường tới hạn. Nhưng kiểm tra hữu hạn vẫn chưa phải là chứng minh.",
    "status": "Ngày hai mươi tháng mười một năm hai nghìn không trăm hai mươi sáu, Levent Alpöge công bố một chứng minh viết bằng Lean, dài khoảng mười bảy triệu dòng. Ngày hôm sau, nhóm Lean và Mathlib xác nhận phát biểu đúng, và các bộ kiểm tra độc lập đều chấp nhận. Ngày bốn tháng mười hai, Viện Clay cho biết họ đang theo dõi, chờ các nhà toán học hiểu được chứng minh. Giải một triệu đô la chưa được trao.",
    "puzzle": "Câu đố cho bạn. Giả sử có một không điểm tại không phẩy chín cộng mười bốn phẩy một ba i. Dùng hai phép đối xứng, bạn tìm thêm được mấy không điểm nữa, và chúng ở đâu? Viết đáp án ở phần bình luận nhé.",
}
VO_KEYS = list(VO)


def wav_path(key):
    return os.path.join(VO_DIR, "%s_%s.wav" % (key, hashlib.md5(VO[key].encode()).hexdigest()[:8]))


def synth():
    sys.path.insert(0, SK)
    from vo_gemini import synth_segment, QuotaExhausted
    os.makedirs(VO_DIR, exist_ok=True)
    dpath = os.path.join(VO_DIR, "durations.json")
    dur = json.load(open(dpath)) if os.path.exists(dpath) else {}
    for k, text in VO.items():
        try:
            d, used = synth_segment(text, wav_path(k))
        except QuotaExhausted:
            print("QUOTA EXHAUSTED at", k); json.dump(dur, open(dpath, "w")); sys.exit(2)
        dur[k] = d
        print(k, "%.1fs" % d, used)
        json.dump(dur, open(dpath, "w"))


def probe(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", p]).decode().strip())


def mux(vin, vout):
    sys.path.insert(0, SK)
    from vo_gemini import build_vo_track, mux as vmux
    starts = json.load(open(os.path.join(VO_DIR, "starts_vi.json")))
    segs = [(wav_path(k), starts[k]) for k in VO]
    total = probe(vin)
    for (w, s), k in zip(segs, VO):
        end = s + probe(w)
        nxt = [starts[j] for j in VO if starts[j] > s]
        assert end <= min(nxt + [total]) + 0.01, ("lời đọc dài hơn cảnh", k, end)
    vo = os.path.join(VO_DIR, "track.m4a")
    build_vo_track(segs, total, vo)
    vmux(vin, vo, vout)


if __name__ == "__main__":
    {"synth": lambda: synth(), "mux": lambda: mux(sys.argv[2], sys.argv[3])}[sys.argv[1]]()
