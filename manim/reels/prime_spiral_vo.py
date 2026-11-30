"""Lời đọc tiếng Việt (+ nhạc nền tuỳ chọn) cho reel prime-spirals-polar (Gemini TTS, skill course-manim-voice).
  python prime_spiral_vo.py synth                      (cần: source ~/.config/gemini/tts.env)
  python prime_spiral_vo.py music  in.mp4 out.mp4      (chỉ nhạc nền, bản chưa có lời)
  python prime_spiral_vo.py mux    in.mp4 out.mp4      (lời đọc + nhạc nền, nhạc tự giảm khi có lời)
Thời điểm bắt đầu của từng cảnh do prime_spiral.py ghi vào vo/prime_spiral/starts_vi.json."""
import hashlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SK = os.path.expanduser("~/teaching/skills/course-manim-voice/scripts")
VO_DIR = os.path.join(HERE, "vo", "prime_spiral")
MUSIC = os.path.join(HERE, "music", "stokes_bed.mp3")   # cùng bản "Healing" với reel Stokes, xem music/MUSIC_CREDITS.md

VO = {
    "intro": "Mình thử một trò chơi với số nguyên tố. Mỗi số nguyên tố p là một điểm. Khoảng cách từ tâm bằng p, và góc quay bằng p radian. Số hai nằm ở góc hai radian, số ba ở góc ba radian, rồi năm, bảy, mười một, cứ thế tiếp tục. Mười hai số nguyên tố đầu tiên trông khá lộn xộn.",
    "ints": "Trước khi xem riêng số nguyên tố, mình vẽ tất cả các số nguyên, màu xám. Thu nhỏ hình lại, các điểm bắt đầu xếp thành sáu cánh xoắn ốc. Lý do là sáu radian gần bằng một vòng. Một vòng là hai pi, khoảng sáu phẩy hai tám. Nên n và n cộng sáu nằm gần cùng một hướng. Tô màu theo số dư khi chia cho sáu, mỗi cánh là một số dư.",
    "primes6": "Bây giờ chỉ giữ lại số nguyên tố. Bốn cánh biến mất. Cánh dư không, dư hai, dư bốn toàn là số chẵn. Cánh dư ba toàn là bội của ba. Chỉ còn cánh dư một và cánh dư năm, cộng thêm hai điểm lẻ loi là số hai và số ba.",
    "zoom44": "Thu nhỏ tiếp, tới khoảng hai mươi nghìn. Sáu cánh tan ra, và xuất hiện bốn mươi bốn cánh mới. Lần này là vì bốn mươi bốn radian rất gần bảy vòng. Bốn mươi bốn chia bảy bằng sáu phẩy hai tám năm bảy, gần hai pi hơn nhiều. Tô màu theo số dư khi chia cho bốn mươi bốn. Giữ lại số nguyên tố, chỉ còn hai mươi cánh. Đó là những số dư không có ước chung với bốn mươi bốn. Có đúng hai mươi số dư như vậy, ta viết phi của bốn mươi bốn bằng hai mươi.",
    "drift": "Nhìn riêng một cánh, ví dụ các số chia bốn mươi bốn dư một. Mỗi bước cộng bốn mươi bốn, góc chỉ lệch thêm khoảng không phẩy không một tám radian. Lệch rất ít, nhưng cộng dồn lại, cánh cong dần thành xoắn ốc.",
    "zoom710": "Thu nhỏ thêm nữa, tới hơn sáu trăm nghìn, tức là khoảng năm mươi nghìn số nguyên tố. Các xoắn ốc duỗi thẳng ra thành các tia. Lần này là bảy trăm mười radian. Bảy trăm mười chia một trăm mười ba gần hai pi tới sáu chữ số thập phân. Nên mỗi bước cộng bảy trăm mười, góc gần như không đổi.",
    "count": "Thử đếm số tia. Đi một vòng quanh tâm, đếm từng tia một. Kết quả là hai trăm tám mươi tia.",
    "why280": "Tại sao lại là hai trăm tám mươi? Vẽ lại tất cả số nguyên, ta có bảy trăm mười tia, mỗi tia là một số dư. Bỏ số chẵn, còn ba trăm năm mươi lăm. Bỏ bội của năm, còn hai trăm tám mươi tư. Bỏ bội của bảy mươi mốt, còn hai trăm tám mươi. Đó là những số dư nguyên tố cùng nhau với bảy trăm mười. Giữ lại số nguyên tố, vẫn đúng hai trăm tám mươi tia đó.",
    "dirichlet": "Mỗi cánh có chứa vô hạn số nguyên tố không? Định lý Dirichlet nói là có. Hơn nữa, các cánh chia đều nhau. Đếm số nguyên tố trong hai mươi cánh của bốn mươi bốn, các cột gần như cao bằng nhau. Giả thuyết Riemann mở rộng, nếu đúng, sẽ cho biết độ lệch giữa các cột nhỏ tới mức nào. Đây chỉ là liên hệ gián tiếp. Hình xoắn ốc không chứng minh gì về giả thuyết đó.",
    "outro": "Tóm lại. Hình xoắn ốc đến từ việc bốn mươi bốn trên bảy, và bảy trăm mười trên một trăm mười ba, rất gần hai pi. Số cánh giữ được số nguyên tố là phi của bốn mươi bốn, bằng hai mươi, và phi của bảy trăm mười, bằng hai trăm tám mươi. Còn việc cánh nào cũng có vô hạn số nguyên tố là nhờ định lý Dirichlet.",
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
