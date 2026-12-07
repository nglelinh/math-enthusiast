"""Reel elliptic-ap-hasse (chương 8, bài 08_12 Serre).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching elliptic_ap_hasse.py EllipticAp
y²=x³+x+1 trên Fₚ: #E = p+1−aₚ, |aₚ| ≤ 2√p; #E(F_{p²}) = (p+1)² − aₚ² (đếm trực tiếp trên F_25).
Lời dẫn: vo_scripts_elliptic_ap_hasse.py.
"""
from math import sqrt, pi
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_elliptic_ap_hasse import BEATS


def sols(p):
    return {x: [y for y in range(p) if (y * y - (x ** 3 + x + 1)) % p == 0] for x in range(p)}


def npts(p):
    return sum(len(v) for v in sols(p).values()) + 1


PR = [3, 5, 7, 11, 13, 17, 19, 23, 29]
AP = {p: p + 1 - npts(p) for p in PR}
assert all(abs(a) <= 2 * sqrt(p) + 1e-9 for p, a in AP.items())
assert npts(13) == 13 + 1 - AP[13]
# F_25 = F_5[t]/(t^2-2) (2 là không-thặng-dư mod 5)
def f25_mul(u, v):
    return ((u[0] * v[0] + 2 * u[1] * v[1]) % 5, (u[0] * v[1] + u[1] * v[0]) % 5)
def f25_add(u, v):
    return ((u[0] + v[0]) % 5, (u[1] + v[1]) % 5)
EL = [(a, b) for a in range(5) for b in range(5)]
cnt = 1
for x in EL:
    rhs = f25_add(f25_add(f25_mul(x, f25_mul(x, x)), x), (1, 0))
    cnt += sum(1 for y in EL if f25_mul(y, y) == rhs)
assert cnt == (5 + 1) ** 2 - AP[5] ** 2, (cnt, AP[5])
N25 = cnt
assert max(a for a in range(-20, 21) if abs(a) <= 2 * sqrt(11)) == 6


def ap_fast(p):
    sq = [0] * p
    for y in range(p):
        sq[y * y % p] += 1
    return p + 1 - (sum(sq[(x ** 3 + x + 1) % p] for x in range(p)) + 1)


def _isprime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


ST_P = [q for q in range(5, 3000) if _isprime(q) and q != 31]
ST = [ap_fast(q) / (2 * sqrt(q)) for q in ST_P]
assert all(ap_fast(q) == AP[q] for q in PR if q != 3) and all(abs(t) <= 1 for t in ST)
assert abs(np.mean(np.abs(ST)) - 4 / (3 * np.pi)) < 0.05
HIST, _ = np.histogram(ST, bins=10, range=(-1, 1))


class EllipticAp(BeatScene):
    TITLE = "Đếm điểm đường cong trên trường hữu hạn"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        p = 13
        self.cap("y² = x³ + x + 1  trên các số dư mod 13")
        c = 0.6
        x0, y0 = -3.6, 4.0
        P = lambda x, y: np.array([x0 + c * x, y0 - c * y, 0])
        grid = VGroup(*[Dot(P(x, y), radius=0.035, color=DIM) for x in range(p) for y in range(p)])
        self.play(FadeIn(grid), run_time=0.8)
        S = sols(p)
        found = VGroup(); tot = 0
        cn = T("số điểm = 0", 34, GOLD).move_to([0, -4.9, 0]); self.add(cn)
        for x in range(p):
            bar = Rectangle(width=c, height=c * p, stroke_width=0, fill_color=C1, fill_opacity=0.25).move_to([x0 + c * x, y0 - c * (p - 1) / 2, 0])
            new = VGroup(*[Dot(P(x, y), radius=0.15, color=MINT) for y in S[x]])
            tot += len(S[x])
            ncn = T("số điểm = %d" % tot, 34, GOLD).move_to([0, -4.9, 0])
            self.play(FadeIn(bar), FadeIn(new), Transform(cn, ncn), run_time=0.45)
            self.play(FadeOut(bar), run_time=0.12)
            found.add(new)
        ncn = T("%d điểm + 1 điểm ở vô cực = %d" % (tot, tot + 1), 34, GOLD).move_to([0, -4.9, 0])
        self.play(Transform(cn, ncn), run_time=0.6)
        self.play(FadeIn(fitw(T("x = 0 … 12 nằm ngang, y = 0 … 12 nằm dọc", 24, SOFT), 8.2).move_to([0, -4.0, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- ap ----------
        e = self.beat("ap")
        self.cap("Độ lệch aₚ")
        f1 = fitw(T("#E(Fₚ) = p + 1 − aₚ", 48, GOLD), 7.4).move_to([0, 3.8, 0])
        self.play(FadeIn(f1), run_time=0.8)
        show_box(self, stmt_box(f1, "Định nghĩa"))
        rowsd = [("p = 13", INK), ("kỳ vọng: p + 1 = 14", C2), ("thực tế: %d" % npts(13), MINT), ("a₁₃ = 14 − %d = %d" % (npts(13), AP[13]), GOLD)]
        for k, (s, col) in enumerate(rowsd):
            self.play(FadeIn(fitw(T(s, 36, col), 8.0).move_to([0, 1.6 - 1.4 * k, 0])), run_time=0.7)
            self.wait(0.4)
        self.play(FadeIn(fitw(T("aₚ cho biết đường cong lệch bao nhiêu so với kỳ vọng", 28, SOFT), 8.2).move_to([0, -4.3, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- hasse ----------
        e = self.beat("hasse")
        self.cap("Định lý Hasse: |aₚ| ≤ 2√p")
        ox, oy = -4.0, 1.2
        mx = lambda p: ox + 8.0 * p / 30.0
        my = lambda a: oy + 0.33 * a
        ax1 = Line([ox, oy, 0], [ox + 8.2, oy, 0], color=DIM, stroke_width=2)
        ax2 = Line([ox, oy - 4.0, 0], [ox, oy + 4.0, 0], color=DIM, stroke_width=2)
        self.play(FadeIn(ax1), FadeIn(ax2), run_time=0.6)
        ps = np.linspace(0.3, 30, 120)
        up = VMobject(color=GOLD, stroke_width=5).set_points_smoothly([np.array([mx(q), my(2 * sqrt(q)), 0]) for q in ps])
        dn = VMobject(color=GOLD, stroke_width=5).set_points_smoothly([np.array([mx(q), my(-2 * sqrt(q)), 0]) for q in ps])
        self.play(Create(up), Create(dn), run_time=1.6)
        self.play(FadeIn(T("±2√p", 28, GOLD).move_to([mx(29), my(2 * sqrt(29)) + 0.6, 0])), run_time=0.4)
        for q in PR:
            d = Dot([mx(q), my(AP[q]), 0], radius=0.14, color=MINT)
            self.play(FadeIn(d, scale=2.0), run_time=0.55)
            self.wait(0.15)
        self.play(FadeIn(T("p", 24, SOFT).move_to([ox + 8.4, oy, 0])), FadeIn(T("aₚ", 24, SOFT).move_to([ox, oy + 4.3, 0])), run_time=0.4)
        ff = fitw(T("|aₚ| ≤ 2√p", 52, GOLD), 6.0).move_to([0, -3.6, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Định lý Hasse"))
        self.play(FadeIn(fitw(T("độ lệch rất nhỏ so với p", 30, MINT), 8.2).move_to([0, -4.9, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- Sato–Tate ----------
        e = self.beat("sato")
        self.cap("Bên trong dải: phân bố Sato–Tate")
        f0 = fitw(T("x = aₚ / (2√p),  %d số nguyên tố p < 3000" % len(ST_P), 30, INK), 8.2).move_to([0, 4.3, 0])
        self.play(FadeIn(f0), run_time=0.7)
        bx0, by0, bw = -3.75, -1.0, 0.75
        hs = 5.0 / max(HIST)
        base = Line([bx0 - 0.1, by0, 0], [bx0 + 10 * bw + 0.1, by0, 0], color=DIM, stroke_width=2)
        self.play(FadeIn(base), run_time=0.4)
        bars = VGroup()
        for k, hcount in enumerate(HIST):
            r = Rectangle(width=bw * 0.9, height=max(hcount * hs, 0.02), stroke_width=0, fill_color=C2, fill_opacity=0.8)
            r.move_to([bx0 + bw * (k + 0.5), by0, 0], aligned_edge=DOWN)
            bars.add(r)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.15), run_time=2.4)
        dens = lambda x: (2 / pi) * sqrt(max(1 - x * x, 0))
        scale = len(ST) * 0.2 * hs
        sc = VMobject(color=GOLD, stroke_width=6).set_points_smoothly([np.array([bx0 + bw * 5 * (x + 1), by0 + scale * dens(x), 0]) for x in np.linspace(-1, 1, 121)])
        self.play(Create(sc), run_time=1.6)
        self.play(FadeIn(T("−1", 24, SOFT).move_to([bx0, by0 - 0.4, 0])), FadeIn(T("0", 24, SOFT).move_to([0, by0 - 0.4, 0])), FadeIn(T("1", 24, SOFT).move_to([bx0 + 10 * bw, by0 - 0.4, 0])), run_time=0.4)
        ff = fitw(T("tần suất bám theo nửa vòng tròn", 36, GOLD), 7.6).move_to([0, -2.8, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Định lý Sato–Tate (2011)"))
        self.play(FadeIn(fitw(T("đúng cho đường cong không có phép nhân phức", 26, SOFT), 8.2).move_to([0, -4.1, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- square ----------
        e = self.beat("square")
        self.cap("Trường có p² phần tử: biết aₚ là biết hết")
        f1 = fitw(T("#E(Fₚ²) = (p + 1)² − aₚ²", 42, GOLD), 7.6).move_to([0, 4.0, 0])
        self.play(FadeIn(f1), run_time=0.8)
        show_box(self, stmt_box(f1, "Công thức"))
        rowsd = [("p = 5:  #E(F₅) = %d,  a₅ = %d" % (npts(5), AP[5]), INK), ("công thức: 6² − (%d)² = %d" % (AP[5], 36 - AP[5] ** 2), C2), ("đếm trực tiếp trên F₂₅ (25 phần tử): %d" % N25, MINT)]
        for k, (s, col) in enumerate(rowsd):
            self.play(FadeIn(fitw(T(s, 32, col), 8.2).move_to([0, 1.8 - 1.6 * k, 0])), run_time=0.8)
            self.wait(0.5)
        self.play(FadeIn(fitw(T("hai số khớp nhau", 38, GOLD), 8.0).move_to([0, -3.5, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("lý do: aₚ = α + β, p = αβ  ⇒  α² + β² = aₚ² − 2p", 24, SOFT), 8.2).move_to([0, -4.7, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- Serre ----------
        e = self.beat("serre")
        self.cap("Giả thuyết Riemann trên trường hữu hạn")
        t1 = para("Hasse: giả thuyết Riemann cho đường cong elliptic", 32, INK, y=3.7, w=7.6)
        self.play(FadeIn(t1), run_time=0.7)
        t2 = para("Weil: mở rộng cho đa tạp bất kỳ", 34, GOLD, y=1.8, w=7.4)
        self.play(FadeIn(t2), run_time=0.7)
        show_box(self, stmt_box(t2, "Giả thuyết Weil"))
        self.play(FadeIn(fitw(T("Serre: viết lại hình học đại số bằng đồng điều", 30, MINT), 8.2).move_to([0, -0.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("giải Abel đầu tiên, năm 2003", 32, GOLD), 8.2).move_to([0, -2.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("#E(Fₚ) = p + 1 − aₚ", GOLD), ("|aₚ| ≤ 2√p (Hasse)", MINT), ("aₚ cho biết số điểm trên mọi mở rộng", C2), ("Riemann trong thế giới hữu hạn", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Định lý Hasse"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("p = 11", 44, GOLD, y=1.0, w=8.0), para("aₚ lớn nhất có thể là bao nhiêu?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
