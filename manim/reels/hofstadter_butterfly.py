"""Reel hofstadter-butterfly (chương 6, bài 06_25 Bản đồ hình học không giao hoán).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching hofstadter_butterfly.py HofstadterButterfly
Electron trên lưới trong từ trường: UV = e^{2πiθ} VU; phổ Harper có q dải khi θ = p/q; con bướm Hofstadter;
nhãn khe m + nθ; công thức khoảng cách Connes.   Lời dẫn: vo_scripts_hofstadter_butterfly.py.
"""
from math import gcd
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_hofstadter_butterfly import BEATS


def harper(p, q, nu, ka):
    n = np.arange(q)
    H = np.diag(2 * np.cos(2 * np.pi * p / q * n + nu)).astype(complex)
    for i in range(q - 1):
        H[i, i + 1] = H[i + 1, i] = 1
    if q > 2:
        H[0, q - 1] += np.exp(-1j * ka); H[q - 1, 0] += np.exp(1j * ka)
    elif q == 2:
        H[0, 1] += np.exp(-1j * ka); H[1, 0] += np.exp(1j * ka)
    else:
        H[0, 0] += 2 * np.cos(ka)
    return np.linalg.eigvalsh(H)


def bands(p, q, m=24):
    E = np.array([harper(p, q, nu, ka) for nu in np.linspace(0, 2 * np.pi / q, m) for ka in np.linspace(0, 2 * np.pi, m)])
    return [(E[:, j].min(), E[:, j].max()) for j in range(q)]


B0 = bands(0, 1); B2 = bands(1, 2, 90); B3 = bands(1, 3, 40); B5 = bands(1, 5)
assert abs(B0[0][0] + 4) < 0.05 and abs(B0[0][1] - 4) < 0.05
assert len(B3) == 3 and B3[0][1] < B3[1][0] - 0.1 and B3[1][1] < B3[2][0] - 0.1
assert len(B5) == 5
WI, HI = 720, 900
img = np.zeros((HI, WI))
for q in range(1, 43):
    for p in range(0, q + 1):
        if gcd(p, q) != 1: continue
        th = p / q
        col = int(round(th * (WI - 1)))
        for lo, hi in bands(p, q, 6 if q > 12 else 12):
            r0 = int((4 - hi) / 8 * (HI - 1)); r1 = int((4 - lo) / 8 * (HI - 1))
            img[r0:r1 + 1, max(col - 1, 0):col + 2] += 1
img = np.clip(img, 0, 1)
RGB = np.zeros((HI, WI, 3), np.uint8)
yy = np.linspace(0, 1, HI)[:, None]
RGB[..., 0] = (img * (120 + 125 * yy)).astype(np.uint8)
RGB[..., 1] = (img * (255 - 100 * yy)).astype(np.uint8)
RGB[..., 2] = (img * (200 - 80 * yy)).astype(np.uint8)


class HofstadterButterfly(BeatScene):
    TITLE = "Con bướm Hofstadter"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Electron trên lưới, từ thông θ mỗi ô")
        grid = VGroup(*[Dot([x, y, 0], radius=0.06, color=DIM) for x in np.arange(-3.6, 3.7, 1.2) for y in np.arange(0.0, 4.9, 1.2)])
        flux = VGroup(*[T("⊙", 22, C3).move_to([x + 0.6, y + 0.6, 0]) for x in np.arange(-3.6, 3.0, 1.2) for y in np.arange(0.0, 4.0, 1.2)])
        self.play(FadeIn(grid), run_time=0.5); self.play(FadeIn(flux), run_time=0.6)
        sq = [np.array([-0.6, 1.2, 0]), np.array([0.6, 1.2, 0]), np.array([0.6, 2.4, 0]), np.array([-0.6, 2.4, 0]), np.array([-0.6, 1.2, 0])]
        pt = ValueTracker(0.0)
        def pos():
            s = pt.get_value() * 4; k = min(int(s), 3); f = s - k
            return sq[k] * (1 - f) + sq[k + 1] * f
        el = always_redraw(lambda: Dot(pos(), radius=0.14, color=GOLD))
        trc = TracedPath(pos, stroke_color=GOLD, stroke_width=5, dissipating_time=1.2)
        clk = always_redraw(lambda: VGroup(Circle(radius=0.6, color=MINT, stroke_width=3).move_to([0, -1.4, 0]), Line([0, -1.4, 0], [0.55 * np.sin(2 * PI * 0.3 * pt.get_value()), -1.4 + 0.55 * np.cos(2 * PI * 0.3 * pt.get_value()), 0], color=MINT, stroke_width=6)))
        self.add(trc, el, clk)
        self.play(pt.animate.set_value(1.0), run_time=4.0, rate_func=linear)
        ff = fitw(T("một vòng quanh ô: pha 2πθ", 32, GOLD), 8.0).move_to([0, -2.9, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Aharonov–Bohm trên lưới"))
        self.hold(e)
        self.clear_stage()

        # ---------- noncomm ----------
        e = self.beat("noncomm")
        self.cap("Bước phải U, bước lên V")
        o = np.array([-1.2, 1.0, 0]); a = o + RIGHT * 2.4; b = o + UP * 2.4; c = o + RIGHT * 2.4 + UP * 2.4
        self.play(FadeIn(VGroup(*[Dot(p, radius=0.08, color=DIM) for p in (o, a, b, c)])), run_time=0.3)
        p1 = VMobject(color=MINT, stroke_width=6).set_points_as_corners([o, a, c])
        p2 = VMobject(color=C2, stroke_width=6).set_points_as_corners([o, b, c])
        d1 = Dot(o, radius=0.12, color=MINT); d2 = Dot(o, radius=0.12, color=C2)
        self.play(Create(p1), MoveAlongPath(d1, p1), run_time=1.6)
        self.play(FadeIn(T("U rồi V", 26, MINT).move_to(a + DOWN * 0.4)), run_time=0.3)
        self.play(Create(p2), MoveAlongPath(d2, p2), run_time=1.6)
        self.play(FadeIn(T("V rồi U", 26, C2).move_to(b + LEFT * 1.0)), run_time=0.3)
        self.play(FadeIn(T("pha chênh 2πθ", 26, GOLD).move_to(o + np.array([1.2, 1.2, 0]))), run_time=0.4)
        ff = fitw(T("UV = e^(2πiθ) VU".replace("e^(2πiθ)", "exp(2πiθ)"), 40, GOLD), 7.0).move_to([0, -1.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Xuyến không giao hoán"))
        self.hold(e)
        self.clear_stage()

        # ---------- bands ----------
        e = self.beat("bands")
        self.cap("θ = p/q ⇒ q dải năng lượng")
        ey = lambda E: 0.6 + 0.85 * E
        self.play(FadeIn(Line([-4.0, ey(-4), 0], [-4.0, ey(4), 0], color=DIM)), FadeIn(T("E = 4", 20, SOFT).move_to([-3.4, ey(4), 0])), FadeIn(T("E = −4", 20, SOFT).move_to([-3.4, ey(-4), 0])), run_time=0.4)
        for k, (B, lab, x, c) in enumerate(((B0, "θ = 0", -1.8, MINT), (B2, "θ = 1/2", 0.6, GOLD), (B3, "θ = 1/3", 3.0, RED))):
            segs = VGroup(*[Line([x, ey(lo), 0], [x, ey(hi), 0], color=c, stroke_width=22) for lo, hi in B])
            self.play(LaggedStart(*[GrowFromCenter(s) for s in segs], lag_ratio=0.2), FadeIn(T(lab, 26, c).move_to([x, ey(-4) - 0.5, 0])), run_time=1.2)
            self.wait(0.6)
        ff = fitw(T("θ = p/q tối giản: q dải", 32, GOLD), 8.0).move_to([0, -4.7, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Phổ Harper"))
        self.hold(e)
        self.clear_stage()

        # ---------- butterfly ----------
        e = self.beat("butterfly")
        self.cap("Vẽ phổ cho mọi θ ∈ [0, 1]")
        im = ImageMobject(RGB).stretch_to_fit_width(8.0).stretch_to_fit_height(8.4).move_to([0, 0.2, 0])
        cover = Rectangle(width=8.1, height=8.5, stroke_width=0, fill_color=BLACK, fill_opacity=1).move_to([0, 0.2, 0])
        self.add(im, cover)
        self.play(cover.animate.stretch_to_fit_width(0.01).move_to([4.05, 0.2, 0]), run_time=7.0, rate_func=linear)
        self.remove(cover)
        self.play(FadeIn(T("θ →", 24, SOFT).move_to([3.6, -4.3, 0])), FadeIn(T("E", 24, SOFT).move_to([-4.3, 4.2, 0])), run_time=0.4)
        sw = ValueTracker(0.02)
        sline = always_redraw(lambda: Line([-4.0 + 8.0 * sw.get_value(), -4.0, 0], [-4.0 + 8.0 * sw.get_value(), 4.4, 0], color=WHITE, stroke_width=2, stroke_opacity=0.8))
        self.add(sline)
        self.play(sw.animate.set_value(0.98), run_time=6.0, rate_func=linear)
        self.play(sw.animate.set_value(1 / 3), run_time=1.5)
        l13 = T("θ = 1/3: ba dải", 26, GOLD).move_to([-0.2, -4.6, 0])
        self.play(FadeIn(l13), run_time=0.4)
        self.wait(1.0)
        self.play(FadeOut(l13), run_time=0.3)
        self.remove(sline)
        zm = Rectangle(width=2.6, height=2.8, color=GOLD, stroke_width=3).move_to([-1.4, 1.6, 0])
        self.play(Create(zm), run_time=0.6)
        self.play(Indicate(zm, color=WHITE), run_time=1.0)
        self.play(FadeOut(zm), run_time=0.3)
        ff = fitw(T("θ vô tỉ: phổ là một tập Cantor", 32, GOLD), 8.0).move_to([0, -4.9, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Fractal"))
        self.hold(e)
        self.play(FadeOut(im), run_time=0.4)
        self.clear_stage()

        # ---------- gaps ----------
        e = self.beat("gaps")
        self.cap("Nhãn của khe: m + nθ")
        ey = lambda E: 0.8 + 0.85 * E
        segs = VGroup(*[Line([0, ey(lo), 0], [0, ey(hi), 0], color=MINT, stroke_width=26) for lo, hi in B3])
        self.play(FadeIn(segs), FadeIn(T("θ = 1/3", 28, MINT).move_to([0, ey(-4) - 0.5, 0])), run_time=0.6)
        g1 = (B3[0][1] + B3[1][0]) / 2; g2 = (B3[1][1] + B3[2][0]) / 2
        for g, txt, c in ((g1, "1/3 = 0 + 1·θ  ⇒ n = 1", GOLD), (g2, "2/3 = 1 − 1·θ  ⇒ n = −1", RED)):
            self.play(Create(DashedLine([-0.6, ey(g), 0], [0.6, ey(g), 0], color=c)), FadeIn(fitw(T(txt, 24, c), 3.4).move_to([2.4, ey(g), 0])), run_time=0.8)
            self.wait(0.4)
        ff = fitw(T("n = độ dẫn Hall = số Chern (nguyên)", 30, GOLD), 8.0).move_to([0, -3.9, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Gán nhãn khe"))
        self.hold(e)
        self.clear_stage()

        # ---------- connes ----------
        e = self.beat("connes")
        self.cap("Connes: hình học từ bộ ba phổ (A, H, D)")
        ff = fitw(T("d(p, q) = sup { |f(p) − f(q)| : ‖[D, f]‖ ≤ 1 }", 30, GOLD), 8.2).move_to([0, 4.0, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Công thức khoảng cách"))
        ox, oy = -3.6, -0.8
        self.play(FadeIn(Line([ox, oy, 0], [ox + 7.2, oy, 0], color=DIM)), run_time=0.3)
        P, Q = -2.0, 2.0
        self.play(FadeIn(Dot([P, oy, 0], radius=0.12, color=MINT)), FadeIn(Dot([Q, oy, 0], radius=0.12, color=RED)), FadeIn(T("p", 26, MINT).move_to([P, oy - 0.4, 0])), FadeIn(T("q", 26, RED).move_to([Q, oy - 0.4, 0])), run_time=0.4)
        sl = ValueTracker(0.2)
        fct = always_redraw(lambda: VMobject(color=GOLD, stroke_width=5).set_points_as_corners([np.array([x, oy + 0.6 * sl.get_value() * (min(max(x, P), Q) - P), 0]) for x in np.linspace(ox, ox + 7.2, 60)]))
        rd = always_redraw(lambda: T(("độ dốc = %.2f   f(q) − f(p) = %.2f" % (sl.get_value(), sl.get_value() * (Q - P))).replace(".", ","), 26, INK).move_to([0, -1.8, 0]))
        self.add(fct, rd)
        self.play(sl.animate.set_value(1.0), run_time=3.0)
        self.play(FadeIn(fitw(T("độ dốc ≤ 1 ⇒ sup = |p − q|: khoảng cách quen thuộc", 26, MINT), 8.2).move_to([0, -3.0, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("UV = pha · VU: xuyến không giao hoán", SOFT), ("θ = p/q ⇒ q dải", MINT), ("con bướm Hofstadter, khe nhãn nguyên", GOLD), ("hình học đọc từ phổ (Connes)", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for rr in grp:
            self.play(FadeIn(rr, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[2], "Hofstadter"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("θ = 1/5", 44, GOLD, y=1.0, w=8.0), para("phổ có bao nhiêu dải?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
