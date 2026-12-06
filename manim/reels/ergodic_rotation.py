"""Reel birkhoff-rotation-equidistribution (chương 8, bài 08_05 Furstenberg–Margulis).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching ergodic_rotation.py ErgodicRotation
Phép quay x -> x + α (mod 1), cung A = [0; 0,3); α = (√5−1)/2 (ergodic) so với α = 2/5 (không).
Lời dẫn: vo_scripts_ergodic_rotation.py.
"""
import numpy as np
from math import sqrt, pi, cos, sin
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_ergodic_rotation import BEATS

AL = (sqrt(5) - 1) / 2
LEN = 0.3


def avg(N, x0, a=AL):
    x = (x0 + np.arange(N) * a) % 1.0
    return float(np.mean(x < LEN))


def cnt(N, x0, a=AL):
    x = (x0 + np.arange(N) * a) % 1.0
    return int(np.sum(x < LEN))


for N in (10, 100, 1000, 10000):
    for x0 in (0.0, 0.17, 0.5):
        assert abs(cnt(N, x0) - LEN * N) <= 1.0 + 1e-9, (N, x0)
assert avg(5, 0.05, 0.4) == 0.4 and avg(5, 0.1, 0.4) == 0.2 and abs(avg(4, 0.1, 0.25) - 0.25) < 1e-12
S = {n for n in range(0, 400) if (n * AL) % 1.0 < LEN}
assert all((2 + 8 * k) in S for k in range(5)) and abs(len([n for n in S if n < 200]) / 200 - LEN) < 0.01
HIST = {}
for N in (10, 50, 200, 1000):
    x = (np.arange(N) * AL) % 1.0
    HIST[N] = np.histogram(x, bins=10, range=(0, 1))[0] / N
assert abs(HIST[1000] - 0.1).max() < 0.0011 and abs(HIST[200] - 0.1).max() < 0.0051 and abs(HIST[50] - 0.1).max() <= 0.0201


def vn(v, d=3):
    return ("%.*f" % (d, v)).replace(".", ",")


class ErgodicRotation(BeatScene):
    TITLE = "Quỹ đạo của phép quay phân bố đều"
    VO = {n: s for _, n, s in BEATS}
    CX, CY, R = 0.0, 2.6, 1.8

    def pt(self, x, r=None):
        r = r or self.R
        return np.array([self.CX + r * cos(2 * pi * x), self.CY + r * sin(2 * pi * x), 0])

    def circle(self):
        c = Circle(radius=self.R, stroke_color=DIM, stroke_width=3).move_to([self.CX, self.CY, 0])
        arc = Arc(radius=self.R, start_angle=0, angle=2 * pi * LEN, stroke_color=GOLD, stroke_width=9, arc_center=[self.CX, self.CY, 0])
        lab = T("A", 30, GOLD).move_to(self.pt(LEN / 2, self.R + 0.5))
        return c, arc, lab

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("x → x + α, α = 0,618…,  cung A dài 0,3")
        c, arc, lab = self.circle()
        self.play(Create(c), Create(arc), FadeIn(lab), run_time=1.0)
        dot = Dot(self.pt(0), radius=0.14, color=INK)
        self.play(FadeIn(dot), run_time=0.3)
        trail = VGroup()
        hits = 0
        txt = None
        N_SHOW = 60
        for n in range(N_SHOW):
            x = (n * AL) % 1.0
            inA = x < LEN
            hits += inA
            dot.move_to(self.pt(x))
            tdot = Dot(self.pt(x), radius=0.06, color=GOLD if inA else C2)
            self.add(tdot)
            if txt is not None:
                self.remove(txt)
            txt = VGroup(T("bước n = %d" % (n + 1), 30, SOFT).move_to([0, 0.0, 0]),
                         T("rơi vào A: %d   tỉ lệ = %s" % (hits, vn(hits / (n + 1))), 36, MINT if abs(hits / (n + 1) - LEN) < 0.03 else INK).move_to([0, -1.0, 0]))
            self.add(txt)
            self.wait(0.35 if n < 12 else 0.1)
        assert hits == cnt(N_SHOW, 0.0) and abs(hits / N_SHOW - LEN) < 0.02
        self.play(FadeIn(fitw(T("tỉ lệ → 0,3 = độ dài của A", 34, GOLD), 8.2).move_to([0, -2.4, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("điểm nhảy lung tung, tỉ lệ thì ổn định", 30, SOFT), 8.2).move_to([0, -3.5, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- Birkhoff ----------
        e = self.beat("birkhoff")
        self.cap("Định lý ergodic của Birkhoff")
        F = X("{a|(1/N) Σ_{n<N} f(Tⁿx)} {to|→} {b|∫ f dμ}", 46, cols={"a": C2, "b": GOLD}).move_to([0, 4.2, 0])
        fitw(F, 7.6).move_to([0, 4.2, 0])
        self.play(FadeIn(F), run_time=0.9)
        show_box(self, stmt_box(F, "Định lý Birkhoff"))
        self.play(FadeIn(fitw(T("T ergodic, với hầu hết điểm x", 30, SOFT), 8.2).move_to([0, 2.2, 0])), run_time=0.5)
        self.play(FadeIn(fitw(T("trung bình theo thời gian = trung bình theo không gian", 32, MINT), 8.2).move_to([0, 0.9, 0])), run_time=0.7)
        d2 = para("phép quay với α vô tỉ là ergodic", 34, GOLD, y=-0.9, w=8.0)
        self.play(FadeIn(d2), run_time=0.7)
        show_box(self, stmt_box(d2, "Định lý (Weyl)"))
        self.play(FadeIn(fitw(T("f = 1_A:  tỉ lệ rơi vào A → độ dài của A = 0,3", 30, INK), 8.2).move_to([0, -2.8, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("một quỹ đạo đại diện cho cả vòng tròn", 32, GOLD), 8.2).move_to([0, -4.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- hữu tỉ ----------
        e = self.beat("rational")
        self.cap("α = 2/5: chỉ có 5 điểm")
        for x0, nm, col in ((0.05, "xuất phát 0,05", C2), (0.1, "xuất phát 0,1", C5)):
            c, arc, lab = self.circle()
            self.play(Create(c), Create(arc), FadeIn(lab), run_time=0.7)
            pts = [(x0 + n * 0.4) % 1.0 for n in range(5)]
            dots = VGroup(*[Dot(self.pt(x), radius=0.1, color=GOLD if x < LEN else col) for x in pts])
            self.play(FadeIn(dots, lag_ratio=0.25), run_time=1.5)
            inA = sum(1 for x in pts if x < LEN)
            tx = VGroup(T(nm, 30, col).move_to([0, 0.2, 0]), T("rơi vào A: %d / 5 = %s" % (inA, vn(inA / 5, 1)), 38, GOLD).move_to([0, -0.9, 0]))
            self.play(FadeIn(tx), run_time=0.6)
            self.wait(1.8)
            if x0 == 0.05:
                self.play(FadeOut(VGroup(c, arc, lab, dots, tx)), run_time=0.6)
        self.play(FadeIn(fitw(T("0,4 và 0,2: cả hai đều khác 0,3", 34, RED), 8.2).move_to([0, -2.2, 0])), run_time=0.6)
        ff = fitw(T("không ergodic: kết quả phụ thuộc điểm xuất phát", 30, MINT), 7.8).move_to([0, -3.5, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Nhận xét"))
        self.hold(e)
        self.clear_stage()

        # ---------- hội tụ ----------
        e = self.beat("converge")
        self.cap("Trung bình theo thời gian, ba điểm xuất phát")
        ax = Axes(x_range=[0, 300, 100], y_range=[0, 0.6, 0.1], x_length=7.2, y_length=4.0,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, 2.3, 0])
        tk = VGroup(T("0", 22, DIM).move_to(ax.c2p(0, 0) + 0.3 * DOWN), T("N = 300", 22, DIM).move_to(ax.c2p(300, 0) + 0.3 * DOWN),
                    T("0,3", 22, GOLD).move_to(ax.c2p(0, 0.3) + 0.5 * LEFT), T("0,6", 22, DIM).move_to(ax.c2p(0, 0.6) + 0.5 * LEFT))
        self.play(Create(ax), FadeIn(tk), run_time=0.8)
        ln = DashedLine(ax.c2p(0, 0.3), ax.c2p(300, 0.3), color=GOLD, stroke_width=3)
        self.play(Create(ln), run_time=0.5)
        for x0, col in ((0.0, C2), (0.17, C5), (0.5, C4)):
            ys = [avg(N, x0) for N in range(1, 301)]
            pl = VMobject(color=col, stroke_width=3).set_points_as_corners([ax.c2p(N, y) for N, y in zip(range(1, 301), ys)])
            self.play(Create(pl), run_time=1.6)
        XS = [-3.2, -0.9, 2.2]
        hd = VGroup(*[fitw(T(c_, 24, col), 2.4).move_to([x, -0.5, 0]) for c_, x, col in zip(["N", "số lần rơi vào A", "lệch so với 0,3·N"], XS, [SOFT, MINT, GOLD])])
        self.play(FadeIn(hd), run_time=0.4)
        for k, N in enumerate((10, 100, 1000, 10000)):
            y = -1.4 - 0.85 * k
            cc = cnt(N, 0.0)
            r = VGroup(T(str(N), 28, INK).move_to([XS[0], y, 0]), T(str(cc), 28, MINT).move_to([XS[1], y, 0]), T("%s" % vn(abs(cc - LEN * N), 1), 28, GOLD).move_to([XS[2], y, 0]))
            self.play(FadeIn(r, shift=0.1 * UP), run_time=0.6)
            self.wait(0.5)
        ff = fitw(T("|số lần − 0,3·N| ≤ 1", 38, MINT), 7.8).move_to([0, -5.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- phân bố đều ----------
        e = self.beat("equi")
        self.cap("Chia vòng tròn thành 10 đoạn bằng nhau")
        ax = Axes(x_range=[0, 1, 0.1], y_range=[0, 0.3, 0.1], x_length=7.2, y_length=3.6,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, 2.4, 0])
        self.play(Create(ax), FadeIn(T("0,1", 22, GOLD).move_to(ax.c2p(0, 0.1) + 0.5 * LEFT)), run_time=0.7)
        ref = DashedLine(ax.c2p(0, 0.1), ax.c2p(1, 0.1), color=GOLD, stroke_width=3)
        self.play(Create(ref), run_time=0.4)

        def bars(h):
            g = VGroup()
            for i, v in enumerate(h):
                p0 = ax.c2p(i / 10, 0); p1 = ax.c2p((i + 1) / 10, 0)
                hh = max(ax.c2p(0, v)[1] - p0[1], 0.02)
                r = Rectangle(width=(p1[0] - p0[0]) * 0.9, height=hh, stroke_width=0, fill_color=C2, fill_opacity=0.75)
                r.move_to([(p0[0] + p1[0]) / 2, p0[1] + hh / 2, 0])
                g.add(r)
            return g
        cur = None; lab = None
        for N in (10, 50, 200, 1000):
            g = bars(HIST[N])
            dev = abs(HIST[N] - 0.1).max()
            l1 = T("N = %d" % N, 36, GOLD).move_to([0, 0.0, 0])
            l2 = fitw(T("lệch tối đa %s so với 0,1" % vn(float(dev)), 28, MINT), 8.2).move_to([0, -1.1, 0])
            if cur is None:
                self.play(FadeIn(g), FadeIn(l1), FadeIn(l2), run_time=0.9); cur = g
            else:
                self.play(Transform(cur, g), FadeOut(lab[0]), FadeOut(lab[1]), FadeIn(l1), FadeIn(l2), run_time=1.4)
            lab = (l1, l2)
            self.wait(2.0)
        self.play(FadeIn(fitw(T("mỗi đoạn dần về đúng 1/10", 34, GOLD), 8.2).move_to([0, -2.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("quỹ đạo phân bố đều trên vòng tròn", 32, MINT), 8.2).move_to([0, -3.8, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- Furstenberg ----------
        e = self.beat("furstenberg")
        self.cap("Furstenberg: từ ergodic đến Szemerédi")
        d1 = para("S = { n : {nα} ∈ A }  có mật độ ≈ 0,3", 32, INK, y=3.8, w=8.0)
        self.play(FadeIn(d1), run_time=0.7)
        # dải số nguyên 0..40
        xs0 = -4.0; dx = 8.0 / 40
        marks = VGroup()
        for n in range(0, 41):
            col = GOLD if n in S else DIM
            marks.add(Dot([xs0 + n * dx, 2.3, 0], radius=0.055 if n in S else 0.03, color=col))
        self.play(FadeIn(marks), run_time=0.9)
        ap = [2 + 8 * k for k in range(5)]
        apd = VGroup(*[Dot([xs0 + n * dx, 2.3, 0], radius=0.12, color=MINT) for n in ap])
        self.play(FadeIn(apd, lag_ratio=0.3), run_time=1.5)
        self.play(FadeIn(fitw(T("cấp số cộng dài 5:  2, 10, 18, 26, 34   (công sai 8)", 30, MINT), 8.2).move_to([0, 1.0, 0])), run_time=0.7)
        d2 = para("tập có mật độ dương chứa cấp số cộng dài tùy ý", 32, GOLD, y=-1.0, w=8.0)
        self.play(FadeIn(d2), run_time=0.7)
        show_box(self, stmt_box(d2, "Định lý Szemerédi"))
        self.play(FadeIn(fitw(T("Furstenberg (1977): chứng minh bằng lý thuyết ergodic", 28, SOFT), 8.2).move_to([0, -3.2, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("α vô tỉ: trung bình thời gian = không gian", MINT), ("α hữu tỉ: phụ thuộc điểm xuất phát", RED),
               ("quỹ đạo phân bố đều, sai số cỡ 1/N", GOLD), ("ergodic → định lý tổ hợp (Szemerédi)", SOFT)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.0) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[0], "Birkhoff + Weyl"), 0.5)
        show_box(self, stmt_box(grp[2], "Phân bố đều"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("α = 1/4,  x₀ = 0,1,  A = [0; 0,3)", 36, GOLD, y=-3.2), para("trung bình theo thời gian = ?", 34, INK, y=-4.4))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
