"""Lời đọc tiếng Việt (+ nhạc nền tuỳ chọn) cho reel rh-euler-zeta-lean (Gemini TTS, skill course-manim-voice).
  python rh_lean_vo.py synth                      (cần: source ~/.config/gemini/tts.env)
  python rh_lean_vo.py music  in.mp4 out.mp4      (chỉ nhạc nền, bản chưa có lời)
  python rh_lean_vo.py mux    in.mp4 out.mp4      (lời đọc + nhạc nền, nhạc tự giảm khi có lời)
Thời điểm bắt đầu của từng cảnh do rh_lean.py ghi vào vo/rh_lean/starts_vi.json."""
import hashlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SK = os.path.expanduser("~/teaching/skills/course-manim-voice/scripts")
VO_DIR = os.path.join(HERE, "vo", "rh_lean")
MUSIC = os.path.join(HERE, "music", "stokes_bed.mp3")   # cùng bản "Healing" với reel Stokes, xem music/MUSIC_CREDITS.md

VO = {
    "sieve": "Bắt đầu với tổng một, cộng một phần hai mũ s, cộng một phần ba mũ s, cứ thế mãi. Euler gọi tổng này là zeta của s. Nhân cả tổng với một trừ hai mũ trừ s, mọi số hạng có mẫu chẵn biến mất. Nhân tiếp với một trừ ba mũ trừ s, các bội của ba biến mất. Làm tiếp với năm, rồi với bảy. Giống hệt cái sàng Eratosthenes. Sàng hết mọi số nguyên tố thì chỉ còn lại số một.",
    "product": "Đảo ngược lại, ta được công thức tích Euler. Zeta của s bằng tích, trên mọi số nguyên tố p, của một chia cho một trừ p mũ trừ s. Thử với s bằng hai. Riêng số hai cho một phẩy ba ba. Thêm số ba, được một phẩy năm. Thêm năm, bảy, mười một, tích cứ tăng dần về pi bình phương chia sáu, khoảng một phẩy sáu bốn năm. Vế trái chỉ có số nguyên, vế phải chỉ có số nguyên tố.",
    "continuation": "Riemann cho s là số phức. Tổng chỉ hội tụ khi phần thực của s lớn hơn một, là vùng sáng bên phải. Nhưng zeta mở rộng được một cách duy nhất ra cả mặt phẳng, trừ điểm s bằng một. Cách mở rộng này gọi là thác triển giải tích. Ở phía âm, zeta bằng không tại âm hai, âm bốn, âm sáu, và cứ thế. Đó là các không điểm tầm thường.",
    "zeros": "Các không điểm còn lại nằm trong dải từ không đến một. Giả thuyết Riemann nói tất cả nằm trên đúng đường thẳng có phần thực bằng một phần hai. Cho s chạy dần lên trên đường này. Giá trị zeta vẽ ra một đường cong xoắn vòng. Mỗi lần đường cong đi qua gốc toạ độ, ta có một không điểm. Mười bốn phẩy một ba, hai mươi mốt phẩy không hai, hai mươi lăm phẩy không một, và cứ thế.",
    "primes": "Vì sao các không điểm quan trọng? Vì chúng điều khiển việc đếm số nguyên tố. Gọi pi của x là số số nguyên tố không vượt quá x. Định lý số nguyên tố nói pi của x xấp xỉ x chia lôgarit tự nhiên của x. Hàm tích phân lôgarit li của x còn bám sát hơn. Tới một triệu có bảy mươi tám nghìn bốn trăm chín mươi tám số nguyên tố, còn li cho khoảng bảy mươi tám nghìn sáu trăm hai mươi tám. Giả thuyết Riemann tương đương với việc sai số luôn nhỏ, cỡ căn x nhân lôgarit x.",
    "numerics": "Hơn một trăm năm, người ta kiểm tra bằng máy tính. Năm hai nghìn không trăm lẻ bốn, Gourdon kiểm tra mười nghìn tỷ không điểm đầu tiên. Tất cả đều nằm trên đường một phần hai. Nhưng kiểm tra nhiều đến đâu cũng chưa phải là chứng minh.",
    "lean": "Ngày hai mươi tháng mười một năm hai nghìn không trăm hai mươi sáu, Levent Alpöge ở Anthropic, làm việc cùng Claude, công bố một chứng minh giả thuyết Riemann viết bằng Lean, dài hơn mười bảy triệu dòng. Cộng đồng Lean và Mathlib, cùng Andrew Sutherland ở MIT, đã chạy lại bằng nhiều bộ kiểm tra độc lập, và tất cả đều chấp nhận. Chứng minh còn bao gồm giả thuyết Riemann mở rộng cho các hàm L Dirichlet. Ngày hai mươi lăm tháng mười một, Luke Sernau công bố một bản rút gọn, khoảng bảy mươi sáu nghìn dòng mã, cũng đã qua kiểm tra máy.",
    "outro": "Tóm lại. Tích Euler nối số nguyên tố với hàm zeta. Các không điểm của zeta điều khiển sai số khi đếm số nguyên tố. Điều Riemann đoán từ năm một tám năm chín giờ đã được máy kiểm chứng. Việc tiếp theo là để các nhà toán học đọc và hiểu những ý tưởng mới trong chứng minh.",
}
VO_KEYS = list(VO)

# Âm lượng nhạc nền: khoảng -24 LUFS khi đứng một mình, giảm thêm ~12 dB khi có lời (sidechain).
BED_LUFS = -24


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


def bed_chain(total):
    fo = max(total - 4.0, 0)
    return (f"atrim=0:{total:.3f},asetpts=N/SR/TB,aresample=48000,"
            f"aformat=channel_layouts=stereo,loudnorm=I={BED_LUFS}:TP=-3:LRA=7,"
            f"afade=t=in:st=0:d=3,afade=t=out:st={fo:.3f}:d=4")


def music_only(vin, vout):
    total = probe(vin)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vin, "-stream_loop", "-1", "-i", MUSIC, "-filter_complex",
                    f"[1:a]{bed_chain(total)}[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "160k", "-t", f"{total:.3f}", "-movflags", "+faststart", vout], check=True)


def mux(vin, vout):
    sys.path.insert(0, SK)
    from vo_gemini import build_vo_track
    starts = json.load(open(os.path.join(VO_DIR, "starts_vi.json")))
    segs = [(wav_path(k), starts[k]) for k in VO]
    total = probe(vin)
    for (w, s), k in zip(segs, VO):
        end = s + probe(w)
        nxt = [starts[j] for j in VO if starts[j] > s]
        assert end <= min(nxt + [total]) + 0.01, ("lời đọc dài hơn cảnh", k, end)
    vo = os.path.join(VO_DIR, "track.m4a")
    build_vo_track(segs, total, vo)
    # lời: chuẩn hoá -16 LUFS; nhạc: -24 LUFS rồi sidechaincompress theo lời (giảm ~12 dB khi có lời)
    fc = (f"[1:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-1.5:LRA=11,asplit=2[v1][v2];"
          f"[2:a]{bed_chain(total)}[bed];"
          f"[bed][v1]sidechaincompress=threshold=0.02:ratio=8:attack=60:release=600:makeup=1[duck];"
          f"[duck][v2]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vin, "-i", vo, "-stream_loop", "-1", "-i", MUSIC, "-filter_complex", fc,
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-t", f"{total:.3f}", "-movflags", "+faststart", vout], check=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "synth":
        synth()
    elif cmd == "music":
        music_only(sys.argv[2], sys.argv[3])
    else:
        mux(sys.argv[2], sys.argv[3])
