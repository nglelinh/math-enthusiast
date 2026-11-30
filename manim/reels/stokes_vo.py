"""Lời đọc tiếng Việt + nhạc nền cho reel stokes-theorem-circulation-curl (Gemini TTS, skill course-manim-voice).
  python stokes_vo.py synth                      (cần: source ~/.config/gemini/tts.env)
  python stokes_vo.py music  in.mp4 out.mp4      (chỉ nhạc nền, bản chưa có lời)
  python stokes_vo.py mux    in.mp4 out.mp4      (lời đọc + nhạc nền, nhạc tự giảm khi có lời)
Thời điểm bắt đầu của từng cảnh do stokes_reel.py ghi vào vo/stokes/starts_vi.json."""
import hashlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SK = os.path.expanduser("~/teaching/skills/course-manim-voice/scripts")
VO_DIR = os.path.join(HERE, "vo", "stokes")
MUSIC = os.path.join(HERE, "music", "stokes_bed.mp3")   # xem music/MUSIC_CREDITS.md

VO = {
    "intro": "Hôm nay mình nói về định lý Stokes. Định lý này nối hai thứ với nhau: cái xảy ra trên cả một mặt, và cái xảy ra dọc theo đường biên của mặt đó. Vế trái là tích phân của F chấm d r, đi một vòng dọc theo đường cong C. Vế phải là tích phân của rota F trên mặt S. Mình sẽ đi từng bước, để thấy vì sao hai vế này bằng nhau.",
    "circ": "Bắt đầu với lưu số. Cho một điểm chạy một vòng dọc theo đường cong C. Ở mỗi vị trí, mũi tên trắng là trường F, còn mũi tên nhỏ là bước đi d r. Tích vô hướng F chấm d r cho biết trường đang đẩy cùng chiều hay ngược chiều với hướng đi. Cộng hết các tích nhỏ này trên cả vòng, ta được lưu số. Ở đây lưu số dương, vì trường quay cùng chiều với vòng đi.",
    "curl": "Giờ thu nhỏ vòng đi lại, chỉ còn một ô vuông rất nhỏ quanh một điểm. Lấy lưu số quanh ô nhỏ đó, chia cho diện tích của ô, ta được độ xoáy tại điểm đó. Người ta gọi nó là rota, viết là nabla nhân có hướng F. Trong mặt phẳng, rota bằng đạo hàm của Q theo x, trừ đạo hàm của P theo y. Với trường F bằng trừ y, x, ta được một trừ âm một, tức là hai, ở mọi điểm. Mỗi vòng xoay nhỏ trên hình là độ xoáy tại một chỗ.",
    "cancel": "Bây giờ chia cả miền thành nhiều ô nhỏ, rồi cộng lưu số của tất cả các ô. Nhìn hai ô nằm cạnh nhau. Trên cạnh chung, ô bên trái đi lên, còn ô bên phải đi xuống. Hai phần này ngược dấu, nên triệt tiêu nhau. Mọi cạnh bên trong đều như vậy. Cuối cùng chỉ còn lại các cạnh nằm ở mép ngoài, tức là đúng đường biên. Vậy tổng độ xoáy bên trong bằng lưu số quanh biên.",
    "green": "Khi miền nằm phẳng trong mặt phẳng, kết quả này có tên là định lý Green. Tích phân đường của P d x cộng Q d y quanh C, bằng tích phân kép của đạo hàm Q theo x trừ đạo hàm P theo y, trên miền D. Vế trái chỉ cần biết trường ở trên biên. Vế phải thì cộng độ xoáy trên cả miền. Với trường của mình, độ xoáy bằng hai, nên lưu số bằng hai lần diện tích miền D.",
    "stokes": "Định lý Stokes làm điều tương tự, nhưng cho một mặt cong trong không gian ba chiều. Mặt S có biên là đường cong C. Tại mỗi điểm trên mặt có một vectơ pháp tuyến n. Ta lấy rota F chấm n, tức là phần độ xoáy vuông góc với mặt, rồi cộng trên cả mặt. Cách chia ô vẫn đúng: các cạnh bên trong triệt tiêu, chỉ còn lại biên. Chỉ cần nhớ một điều: chiều đi trên C và chiều của n phải khớp nhau theo quy tắc bàn tay phải.",
    "indep": "Từ đây có một hệ quả rất tiện. Lấy hai mặt khác nhau nhưng có cùng một đường biên C, ví dụ một cái đĩa phẳng và một nửa mặt cầu. Vế trái chỉ phụ thuộc vào C. Vậy thông lượng của rota qua hai mặt này phải bằng nhau. Nghĩa là mình được tự chọn mặt nào dễ tính nhất.",
    "example": "Làm một ví dụ có số. Cho F bằng trừ y, x, không. C là đường tròn đơn vị trong mặt phẳng x y. Đặt r của t bằng cos t, sin t, không, với t chạy từ không đến hai pi. Khi đó F chấm r phẩy bằng sin bình t cộng cos bình t, tức là bằng một. Tích phân từ không đến hai pi, lưu số bằng hai pi. Phía bên kia, rota F bằng không, không, hai. Trên đĩa đơn vị, pháp tuyến hướng lên, nên tích phân mặt bằng hai nhân diện tích pi, cũng là hai pi. Trên nửa mặt cầu, kết quả vẫn là hai pi. Ba cách tính, cùng một con số: khoảng sáu phẩy hai tám.",
    "outro": "Tóm lại. Lưu số quanh biên bằng tổng độ xoáy trên mặt. Định lý Green là trường hợp phẳng, định lý Stokes dành cho mặt cong. Và mọi mặt có cùng biên đều cho cùng một kết quả. Lần sau gặp một tích phân đường khó, bạn thử đổi sang tích phân mặt, hoặc làm ngược lại.",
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
