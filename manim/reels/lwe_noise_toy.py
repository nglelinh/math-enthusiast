"""Reel lwe-noise-toy (chương 6, bài 06_06 Mật mã tương lai).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching lwe_noise_toy.py LweNoiseToy
q = 17, s = (3,5), a = (2,1),(4,3),(1,6), e = (+1,−1,0):  b sạch = (11,10,16), b nhiễu = (12,9,16).
Khử Gauss sạch cho s = (3,5); khử trên b nhiễu cho (5,2) (sai, phương trình 3 không khớp).
Mã hoá m=1 với tập {1,2}: u = (6,4), v = 12;  giải mã d = v − uᵀs = 8;  d = Σe + 8m.
Lời dẫn và mốc giây: vo_scripts_lwe_noise_toy.py.
"""
import numpy as np
from math import pi
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_lwe_noise_toy import BEATS

Q = 17
S = (3, 5)
A = [(2, 1), (4, 3), (1, 6)]
E = [1, -1, 0]
BC = [(a[0] * S[0] + a[1] * S[1]) % Q for a in A]
BN = [(BC[i] + E[i]) % Q for i in range(3)]
assert BC == [11, 10, 16] and BN == [12, 9, 16]
# khử sạch
s2 = (BC[1] - 2 * BC[0]) % Q
assert s2 == 5 and (BC[0] - s2) % Q == 6 and 3 * 2 % Q == 6
# khử nhiễu
s2n = (BN[1] - 2 * BN[0]) % Q
assert s2n == 2 and (BN[0] - s2n) % Q == 10 and (A[2][0] * 5 + A[2][1] * 2) % Q == 0 != BN[2]
# mã hoá / giải mã
u = ((A[0][0] + A[1][0]) % Q, (A[0][1] + A[1][1]) % Q)
v = (BN[0] + BN[1] + 8 * 1) % Q
assert u == (6, 4) and v == 12
d = (v - (u[0] * S[0] + u[1] * S[1])) % Q
assert d == 8 and (u[0] * S[0] + u[1] * S[1]) % Q == 4
v0 = (BN[0] + BN[1]) % Q
assert (v0 - (u[0] * S[0] + u[1] * S[1])) % Q == 0
# d = Σe + 8m
for m in (0, 1):
    vv = (BN[0] + BN[1] + 8 * m) % Q
    assert (vv - (u[0] * S[0] + u[1] * S[1])) % Q == (E[0] + E[1] + 8 * m) % Q
# câu đố
uz = ((A[1][0] + A[2][0]) % Q, (A[1][1] + A[2][1]) % Q)
vz = (BN[1] + BN[2]) % Q
dz = (vz - (uz[0] * S[0] + uz[1] * S[1])) % Q
assert uz == (5, 9) and vz == 8 and dz == 16 == (E[1] + E[2]) % Q

# khuếch đại nhiễu
QQ = 3329
rng = np.random.default_rng(2026)


def solve_mod(Am, b, q):
    n = len(Am)
    M = [list(map(int, Am[i])) + [int(b[i])] for i in range(n)]
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] % q), None)
        if p is None:
            return None
        M[c], M[p] = M[p], M[c]
        inv = pow(M[c][c], -1, q)
        M[c] = [x * inv % q for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] % q:
                f = M[r][c]
                M[r] = [(x - f * y) % q for x, y in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]


AMP = {}
for n in (2, 4, 8, 16):
    errs = []
    for _ in range(150):
        while True:
            Am = rng.integers(0, QQ, size=(n, n))
            s_ = rng.integers(0, QQ, size=n)
            e_ = rng.integers(-1, 2, size=n)
            b_ = (Am @ s_ + e_) % QQ
            x_ = solve_mod(Am, b_, QQ)
            if x_ is not None:
                break
        er = [(int(x_[i]) - int(s_[i])) % QQ for i in range(n)]
        er = [min(t, QQ - t) for t in er]
        errs.append(np.mean(er))
    AMP[n] = float(np.mean(errs))
    assert 0.18 * QQ < AMP[n] < 0.32 * QQ, (n, AMP[n])

# lưới
G1, G2 = np.array([3.0, 0.0]), np.array([0.0, 3.0])
B1, B2 = G1, 5 * G1 + G2
assert np.allclose(B2, [15, 3]) and abs(np.linalg.det(np.array([G1, G2])) - np.linalg.det(np.array([B1, B2]))) < 1e-9
TG = np.array([7.4, 4.1])
true_near = np.round(TG / 3) * 3
assert np.allclose(true_near, [6, 3])
cf = np.linalg.solve(np.array([B1, B2]).T, TG)
bab = np.round(cf)[0] * B1 + np.round(cf)[1] * B2
assert np.allclose(bab, [3, 3]) and np.linalg.norm(bab - TG) > np.linalg.norm(true_near - TG) + 2


class LweNoiseToy(BeatScene):
    TITLE = "Nhiễu nhỏ làm khử Gauss sụp đổ (LWE)"
    VO = {n: s for _, n, s in BEATS}

    def eqs(self, bs, y0, colb):
        rows = []
        specs = [("2s₁ + s₂", bs[0]), ("4s₁ + 3s₂", bs[1]), ("s₁ + 6s₂", bs[2])]
        for i, (l, b) in enumerate(specs):
            r = X("{a|%s} {eq|≡} {b|%d}" % (l, b), 46, cols={"b": colb}).move_to([0, y0 - 1.0 * i, 0])
            rows.append(r)
        return rows

    def construct(self):
        # ---------- hook: khử sạch ----------
        e = self.beat("hook")
        self.cap("Hệ sạch: khử Gauss giải ngay (mod 17)")
        rows = self.eqs(BC, 4.6, MINT)
        for r in rows:
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.5)
        self.play(FadeIn(T("(mod 17)", 26, SOFT).move_to([3.2, 4.6, 0])), run_time=0.3)
        K1 = X("{a|P₂ − 2P₁:} {b|s₂} {eq|≡} {c|10 − 22} {eq2|≡} {d|−12} {eq3|≡} {f|5}", 40, cols={"f": GOLD}).move_to([0, 1.2, 0])
        fitw(K1, 8.3).move_to([0, 1.2, 0])
        self.play(FadeIn(K1), run_time=0.9)
        self.play(Create(hl_box(K1["f"])), run_time=0.4)
        K2 = X("{a|2s₁ + 5} {eq|≡} {b|11} {m|⇒} {c|s₁} {eq2|=} {d|3}", 44, cols={"d": GOLD}).move_to([0, -0.3, 0])
        self.play(FadeIn(K2), run_time=0.8)
        self.play(Create(hl_box(K2["d"])), run_time=0.4)
        K3 = X("{a|s} {eq|=} {b|(3, 5)}", 60, cols={"b": GOLD}).move_to([0, -2.3, 0])
        self.play(FadeIn(K3), run_time=0.7)
        show_box(self, stmt_box(K3, "Bí mật tìm được"))
        self.play(FadeIn(fitw(T("chỉ vài dòng khử Gauss", 30, MINT), 8.0).move_to([0, -4.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- noise ----------
        e = self.beat("noise")
        self.cap("Thêm nhiễu e ∈ {−1, 0, 1}: khử y hệt")
        rows = self.eqs(BN, 4.6, RED)
        for r in rows:
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.5)
        self.play(FadeIn(T("(mod 17)", 26, SOFT).move_to([3.2, 4.6, 0])), FadeIn(fitw(T("b = As + e = (12, 9, 16)", 28, RED), 8.0).move_to([0, 1.5, 0])), run_time=0.5)
        N1 = X("{a|P₂ − 2P₁:} {b|s₂} {eq|≡} {c|9 − 24} {eq2|≡} {d|−15} {eq3|≡} {f|2}", 40, cols={"f": RED}).move_to([0, 0.2, 0])
        fitw(N1, 8.3).move_to([0, 0.2, 0])
        self.play(FadeIn(N1), run_time=0.9)
        N2 = X("{a|2s₁ + 2} {eq|≡} {b|12} {m|⇒} {c|s₁} {eq2|=} {d|5}", 44, cols={"d": RED}).move_to([0, -1.2, 0])
        self.play(FadeIn(N2), run_time=0.8)
        N3 = X("{a|s} {eq|=} {b|(5, 2)} {m|≠} {c|(3, 5)}", 56, cols={"b": RED, "c": GOLD}).move_to([0, -2.9, 0])
        self.play(FadeIn(N3), run_time=0.8)
        self.play(Create(Cross(N3["b"], stroke_color=RED, stroke_width=5)), run_time=0.5)
        N4 = X("{a|P₃:} {b|5 + 6·2} {eq|=} {c|17} {eq2|≡} {d|0} {m|≠} {f|16}", 42, cols={"d": RED, "f": GOLD}).move_to([0, -4.5, 0])
        self.play(FadeIn(N4), flash(np.array([0, -4.5, 0]), RED), run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- khuếch đại ----------
        e = self.beat("amplify")
        self.cap("Khử Gauss nhân nhiễu lên (q = 3329)")
        mx = QQ / 4
        def hbar(label, val, y, color, txt):
            w = max(0.08, 5.0 * val / mx)
            b = Rectangle(width=w, height=0.55, stroke_width=0, fill_color=color, fill_opacity=0.75).move_to([-3.0 + w / 2, y, 0])
            return VGroup(T(label, 28, INK).move_to([-3.9, y, 0]).align_to([-4.4, 0, 0], LEFT), b, T(txt, 26, GOLD).move_to([-3.0 + w + 0.9, y, 0]))
        b0 = VGroup(Rectangle(width=0.08, height=0.55, stroke_width=0, fill_color=MINT, fill_opacity=1).move_to([-3.0 + 0.04, 4.2, 0]),
                    T("ban đầu", 26, MINT).move_to([-3.0 + 1.4, 4.2, 0]))
        lab0 = T("|e| ≤ 1", 28, MINT).move_to([-3.0 + 3.0, 4.2, 0])
        self.play(FadeIn(b0), FadeIn(lab0), run_time=0.6)
        ref = DashedLine([-3.0 + 5.0, 4.8, 0], [-3.0 + 5.0, 0.0, 0], color=SOFT, stroke_width=2)
        self.play(Create(ref), FadeIn(T("q/4 ≈ 832", 24, SOFT).move_to([2.0, 5.1, 0])), run_time=0.5)
        for i, n in enumerate((2, 4, 8, 16)):
            y = 3.0 - 0.95 * i
            val = AMP[n]
            w = 5.0 * val / mx
            bar = Rectangle(width=w, height=0.55, stroke_width=0, fill_color=RED, fill_opacity=0.7).move_to([-3.0 + w / 2, y, 0])
            nl = T("n = %d" % n, 28, INK).move_to([-3.9, y, 0])
            vl = T("≈ %d" % round(val), 26, GOLD).move_to([-3.0 + w / 2, y, 0])
            self.play(FadeIn(nl), GrowFromEdge(bar, LEFT), FadeIn(vl), run_time=0.9)
        self.play(FadeIn(fitw(T("sai số trung bình sau khử ≈ q/4: hoàn toàn ngẫu nhiên", 28, RED), 8.2).move_to([0, -1.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("hệ số khử tuỳ ý mod q nhân nhiễu lên và trộn lẫn", 28, SOFT), 8.2).move_to([0, -2.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("(trung bình của 150 hệ ngẫu nhiên mỗi n)", 24, DIM), 8.2).move_to([0, -3.5, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- mã hoá ----------
        e = self.beat("encrypt")
        self.cap("Alice mã hoá bit m = 1")
        pub = VGroup(
            X("{a|a₁ = (2, 1),} {b|b₁ = 12}", 36).move_to([0, 4.7, 0]),
            X("{a|a₂ = (4, 3),} {b|b₂ = 9}", 36).move_to([0, 3.8, 0]),
            X("{a|a₃ = (1, 6),} {b|b₃ = 16}", 36).move_to([0, 2.9, 0]))
        self.play(FadeIn(pub), run_time=0.8)
        self.play(Create(hl_box(pub[0], GOLD)), Create(hl_box(pub[1], GOLD)), run_time=0.7)
        self.play(FadeIn(fitw(T("chọn tập con {1, 2} rồi cộng lại", 28, GOLD), 8.0).move_to([0, 1.8, 0])), run_time=0.5)
        U1 = X("{a|u} {eq|=} {b|a₁ + a₂} {eq2|=} {c|(6, 4)}", 46, cols={"c": C2}).move_to([0, 0.5, 0])
        self.play(FadeIn(U1), run_time=0.8)
        V1 = X("{a|v} {eq|=} {b|b₁ + b₂ + 8m} {eq2|=} {c|12 + 9 + 8}", 44, cols={"c": C4}).move_to([0, -0.9, 0])
        self.play(FadeIn(V1), run_time=0.8)
        V2 = X("{a|v} {eq|=} {b|29} {eq2|≡} {c|12}", 50, cols={"c": GOLD}).move_to([0, -2.4, 0])
        V1b = V1.copy(); self.add(V1b)
        self.play(FadeIn(step_tag("rút gọn mod 17", -1.7, SOFT, 26)), run_time=0.3)
        morph(self, V1b, V2, hl=["c"], rt=1.1)
        C_ = X("{a|bản mã} {eq|=} {b|(u, v)} {eq2|=} {c|((6, 4), 12)}", 44, cols={"c": GOLD}).move_to([0, -4.0, 0])
        self.play(FadeIn(C_), run_time=0.7)
        show_box(self, stmt_box(C_, "Gửi công khai"))
        self.hold(e)
        self.clear_stage()

        # ---------- giải mã ----------
        e = self.beat("decrypt")
        self.cap("Bob giải mã bằng khoá bí mật s")
        D1 = X("{a|d} {eq|=} {b|v − uᵀs} {eq2|=} {c|12 − (6·3 + 4·5)}", 42, cols={"c": C4}).move_to([0, 4.7, 0])
        fitw(D1, 8.3).move_to([0, 4.7, 0])
        self.play(FadeIn(D1), run_time=0.8)
        D2 = X("{a|d} {eq|=} {b|12 − 38} {eq2|≡} {c|12 − 4} {eq3|=} {d|8}", 46, cols={"d": GOLD}).move_to([0, 3.3, 0])
        D1b = D1.copy(); self.add(D1b)
        self.play(FadeIn(step_tag("38 ≡ 4 (mod 17)", 4.0, SOFT, 26)), run_time=0.3)
        morph(self, D1b, D2, hl=["d"], rt=1.2)
        # đồng hồ mod 17
        cx, cy, rad = 0.0, -0.4, 1.7
        ang = lambda k: pi / 2 - 2 * pi * k / Q
        z0 = AnnularSector(inner_radius=rad - 0.35, outer_radius=rad + 0.35, angle=2 * pi * 9 / Q, start_angle=ang(4.5), fill_color=MINT, fill_opacity=0.25, stroke_width=0).move_arc_center_to([cx, cy, 0])
        z1 = AnnularSector(inner_radius=rad - 0.35, outer_radius=rad + 0.35, angle=2 * pi * 8 / Q, start_angle=ang(12.5), fill_color=GOLD, fill_opacity=0.25, stroke_width=0).move_arc_center_to([cx, cy, 0])
        self.play(FadeIn(z0), FadeIn(z1), run_time=0.7)
        ticks = VGroup(*[T(str(k), 20, DIM if k not in (0, 8) else INK).move_to([cx + (rad + 0.65) * np.cos(ang(k)), cy + (rad + 0.65) * np.sin(ang(k)), 0]) for k in range(Q)])
        self.play(FadeIn(ticks), run_time=0.5)
        self.play(FadeIn(T("m = 0", 26, MINT).move_to([cx, cy + 0.35, 0])), FadeIn(T("m = 1", 26, GOLD).move_to([cx, cy - 0.35, 0])), run_time=0.4)
        dd = glow_dot(np.array([cx + rad * np.cos(ang(8)), cy + rad * np.sin(ang(8)), 0]), GOLD, radius=0.14, halo=0.4)
        self.play(FadeIn(dd, scale=0.3), flash(np.array([cx + rad * np.cos(ang(8)), cy + rad * np.sin(ang(8)), 0]), GOLD), run_time=0.7)
        self.play(FadeIn(fitw(T("d = 8 nằm trong vùng của 8 ⇒ m = 1", 32, GOLD), 8.0).move_to([0, -3.7, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("(m = 0 thì d nằm gần 0)", 26, SOFT), 8.0).move_to([0, -4.6, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- vì sao ----------
        e = self.beat("why")
        self.cap("Vì sao Bob đúng: d = Σe + 8m")
        Y0 = X("{a|d} {eq|=} {b|v − uᵀs}", 54).move_to([0, 4.6, 0])
        self.play(FadeIn(Y0), run_time=0.7)
        Y1 = X("{a|d} {eq|=} {b|Σ (bᵢ − aᵢᵀs)} {p|+} {c|8m}", 50, cols={"b": C2}).move_to([0, 2.5, 0])
        Y0b = Y0.copy(); self.add(Y0b)
        self.play(FadeIn(step_tag("thay u = Σaᵢ, v = Σbᵢ + 8m", 3.6, SOFT, 26)), run_time=0.3)
        morph(self, Y0b, Y1, hl=["b"], rt=1.4)
        Y2 = X("{a|d} {eq|=} {b|Σ eᵢ} {p|+} {c|8m}", 58, cols={"b": RED, "c": GOLD}).move_to([0, 0.0, 0])
        Y1b = Y1.copy(); self.add(Y1b)
        self.play(FadeIn(step_tag("bᵢ − aᵢᵀs = eᵢ", 1.3, SOFT, 26)), run_time=0.3)
        morph(self, Y1b, Y2, hl=["b"], rt=1.2)
        show_box(self, stmt_box(Y2, "Giải mã đúng"))
        self.play(FadeIn(fitw(T("điều kiện: |Σ eᵢ| < q/4", 32, MINT), 8.0).move_to([0, -2.4, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("ví dụ: e₁ + e₂ = 1 − 1 = 0  ⇒  d = 8", 30, SOFT), 8.2).move_to([0, -3.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- lưới ----------
        e = self.beat("lattice")
        self.cap("Kẻ nghe lén: tìm điểm lưới gần nhất")
        k = 0.3
        org = np.array([-3.6, 0.6, 0.0])
        P = lambda p: org + k * np.array([p[0], p[1], 0.0])
        pts = VGroup(*[Dot(P((3 * i, 3 * j)), radius=0.05, color=SOFT) for i in range(-1, 6) for j in range(-1, 5)])
        self.play(FadeIn(pts), run_time=0.8)
        tg = glow_dot(P(TG), GOLD, radius=0.1, halo=0.3)
        self.play(FadeIn(tg, scale=0.3), FadeIn(T("điểm cho trước", 24, GOLD).move_to(P(TG) + np.array([0.0, 0.45, 0]))), run_time=0.6)
        g1 = Arrow(P((0, 0)), P(tuple(G1)), buff=0, color=MINT, stroke_width=4, max_tip_length_to_length_ratio=0.25)
        g2 = Arrow(P((0, 0)), P(tuple(G2)), buff=0, color=MINT, stroke_width=4, max_tip_length_to_length_ratio=0.25)
        self.play(GrowArrow(g1), GrowArrow(g2), FadeIn(T("cơ sở tốt (ngắn, vuông góc)", 26, MINT).move_to([0.0, -1.5, 0])), run_time=0.8)
        ring = Circle(radius=0.17, color=MINT, stroke_width=4).move_to(P(tuple(true_near)))
        self.play(Create(ring), FadeIn(T("làm tròn: (6, 3) đúng", 26, MINT).move_to([0.0, -2.3, 0])), run_time=0.8)
        self.play(FadeOut(g1), FadeOut(g2), run_time=0.4)
        b1 = Arrow(P((0, 0)), P(tuple(B1)), buff=0, color=RED, stroke_width=4, max_tip_length_to_length_ratio=0.25)
        b2 = Arrow(P((0, 0)), P(tuple(B2)), buff=0, color=RED, stroke_width=4, max_tip_length_to_length_ratio=0.25)
        self.play(GrowArrow(b1), GrowArrow(b2), FadeIn(T("cùng lưới, cơ sở xấu (dài, lệch)", 26, RED).move_to([0.0, -3.1, 0])), run_time=0.8)
        ring2 = Circle(radius=0.17, color=RED, stroke_width=4).move_to(P(tuple(bab)))
        self.play(Create(ring2), FadeIn(T("làm tròn: (3, 3) sai", 26, RED).move_to([0.0, -3.9, 0])), run_time=0.8)
        self.play(FadeIn(fitw(T("hàng trăm chiều: chưa có thuật toán hiệu quả", 28, GOLD), 8.2).move_to([0, -4.9, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("không nhiễu: khử Gauss tìm s ngay", SOFT), ("có nhiễu nhỏ: khử Gauss cho kết quả ngẫu nhiên", RED),
               ("có khoá: d = Σe + 8m, nhận ra 0 hay 8", GOLD), ("không khoá: bài toán điểm lưới gần nhất", MINT)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.4, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[2], "Giải mã"), 0.5)
        show_box(self, stmt_box(grp[3], "Độ khó"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("m = 0, tập {2, 3}", 38, GOLD, y=-3.0), para("u = ?, v = ?, d = ?", 34, INK, y=-4.2))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
