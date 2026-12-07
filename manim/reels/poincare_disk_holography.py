"""Reel poincare-disk-holography (chương 6, bài 06_14 AdS/CFT).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching poincare_disk_holography.py PoincareDiskHolography
Đĩa Poincaré: d(0,r) = 2 artanh r; đường trắc địa vuông góc biên; độ dài trắc địa giữa hai điểm ở r = 1−ε
cách nhau góc θ ≈ 2 ln(2 sin(θ/2)/ε) (Ryu–Takayanagi, S = (c/3) ln(ℓ/ε)).   Lời dẫn: vo_scripts_poincare_disk_holography.py.
"""
from math import atanh, acosh, log, sin, cos, tan, pi, tanh
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_poincare_disk_holography import BEATS


def hdist(z1, z2):
    return acosh(1 + 2 * abs(z1 - z2) ** 2 / ((1 - abs(z1) ** 2) * (1 - abs(z2) ** 2)))


assert abs(hdist(0, 0.5) - 2 * atanh(0.5)) < 1e-12
EPS = 1e-3
TH = np.linspace(0.2, pi, 12)
GL = [hdist((1 - EPS) * np.exp(-1j * t / 2), (1 - EPS) * np.exp(1j * t / 2)) for t in TH]
FIT = [2 * log(2 * sin(t / 2) / EPS) for t in TH]
assert max(abs(a - b) for a, b in zip(GL, FIT)) < 0.01
d1 = hdist((1 - EPS) * np.exp(-0.01j), (1 - EPS) * np.exp(0.01j)); d2 = hdist((1 - EPS) * np.exp(-0.02j), (1 - EPS) * np.exp(0.02j))
assert abs((d2 - d1) - 2 * log(2)) < 0.02
CX, CY, RR = 0.0, 2.0, 3.6


def scr(z):
    return np.array([CX + RR * z.real, CY + RR * z.imag, 0])


def hcircle(z0, rho, n=120):
    t = tanh(rho / 2)
    pts = []
    for a in np.linspace(0, 2 * pi, n):
        w = t * np.exp(1j * a)
        pts.append(scr((w + z0) / (1 + np.conj(z0) * w)))
    return pts


def geo(a, b, n=120):
    h = (b - a) / 2; m = (a + b) / 2
    if abs(h - pi / 2) < 1e-6:
        return [scr(np.exp(1j * a) * (1 - 2 * s)) for s in np.linspace(0, 1, n)]
    c = np.exp(1j * m) / cos(h); r = tan(h)
    ang0 = np.angle(np.exp(1j * a) - c); ang1 = np.angle(np.exp(1j * b) - c)
    if ang1 < ang0: ang1 += 2 * pi
    if ang1 - ang0 > pi: ang0, ang1 = ang1, ang0 + 2 * pi
    return [scr(c + r * np.exp(1j * u)) for u in np.linspace(ang0, ang1, n)]


class PoincareDiskHolography(BeatScene):
    TITLE = "Đĩa Poincaré và entropy toàn ảnh"
    VO = {n: s for _, n, s in BEATS}

    def disk(self):
        return VGroup(Circle(radius=RR, color=C2, stroke_width=5).move_to([CX, CY, 0]), Circle(radius=RR, stroke_width=0, fill_color=C1, fill_opacity=0.12).move_to([CX, CY, 0]))

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Đĩa Poincaré: biên ở xa vô hạn")
        D = self.disk()
        self.play(FadeIn(D), run_time=0.8)
        rt = ValueTracker(0.0)
        dot = always_redraw(lambda: Dot(scr(complex(rt.get_value(), 0)), radius=0.12, color=GOLD))
        seg = always_redraw(lambda: Line(scr(0j), scr(complex(rt.get_value(), 0)), color=GOLD, stroke_width=4))
        rd = always_redraw(lambda: T("r = %s    khoảng cách = %s" % (("%.3f" % rt.get_value()).replace(".", ","), ("%.2f" % (2 * atanh(min(rt.get_value(), 0.99999)))).replace(".", ",")), 30, INK).move_to([0, -2.4, 0]))
        self.add(seg, dot, rd)
        self.play(rt.animate.set_value(0.9), run_time=4.0, rate_func=linear)
        self.play(rt.animate.set_value(0.99), run_time=3.0, rate_func=linear)
        self.play(rt.animate.set_value(0.999), run_time=2.0, rate_func=linear)
        ff = fitw(T("d(0, r) = 2 artanh r → ∞ khi r → 1", 32, GOLD), 8.0).move_to([0, -3.7, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Khoảng cách hyperbolic"))
        self.hold(e)
        self.clear_stage()

        # ---------- circles ----------
        e = self.beat("circles")
        self.cap("Các hình tròn cùng bán kính hyperbolic")
        D = self.disk(); self.play(FadeIn(D), run_time=0.5)
        cs = VGroup()
        for k, rr in enumerate((0.0, 0.45, 0.7, 0.85, 0.93, 0.97)):
            for a in ((0,) if rr == 0 else np.linspace(0, 2 * pi, 6 + 3 * k, endpoint=False)):
                cs.add(VMobject(color=[GOLD, MINT, C5, C3, RED, C2][k], stroke_width=3).set_points_smoothly(hcircle(rr * np.exp(1j * a), 0.55)))
        self.play(LaggedStart(*[Create(c) for c in cs], lag_ratio=0.03), run_time=5.0)
        self.play(FadeIn(fitw(T("cùng kích thước thật, càng gần biên càng nhỏ", 28, INK), 8.2).move_to([0, -2.4, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("mép đĩa chứa vô số hình tròn như vậy", 30, MINT), 8.2).move_to([0, -3.5, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- geodesics ----------
        e = self.beat("geodesics")
        self.cap("Đường trắc địa: cung vuông góc với biên")
        D = self.disk(); self.play(FadeIn(D), run_time=0.5)
        gs = VGroup()
        for k, th in enumerate((0.4, 0.9, 1.5, 2.2, 2.8, pi)):
            a = -pi / 2 - th / 2 + 0.0
            gs.add(VMobject(color=[MINT, MINT, GOLD, GOLD, RED, RED][k], stroke_width=5).set_points_smoothly(geo(-pi / 2 - th / 2, -pi / 2 + th / 2)))
        for g in gs:
            self.play(Create(g), run_time=0.9)
            self.wait(0.2)
        self.play(FadeIn(fitw(T("đoạn càng rộng, cung càng lấn vào tâm", 28, INK), 8.2).move_to([0, -2.4, 0])), run_time=0.6)
        ff = fitw(T("cung đối diện = đường kính qua tâm", 32, GOLD), 8.0).move_to([0, -3.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Trắc địa"))
        self.hold(e)
        self.clear_stage()

        # ---------- rt ----------
        e = self.beat("rt")
        self.cap("Ryu–Takayanagi: entropy = độ dài trắc địa / 4G")
        th = ValueTracker(0.3)
        D = self.disk(); self.play(FadeIn(D), run_time=0.4)
        arc_b = always_redraw(lambda: Arc(radius=RR, start_angle=pi / 2 - th.get_value() / 2, angle=th.get_value(), arc_center=[CX, CY, 0], color=GOLD, stroke_width=10))
        g = always_redraw(lambda: VMobject(color=MINT, stroke_width=6).set_points_smoothly(geo(pi / 2 - th.get_value() / 2, pi / 2 + th.get_value() / 2)))
        self.add(arc_b, g)
        self.play(th.animate.set_value(pi), run_time=4.0)
        # đồ thị độ dài
        ox, oy = -3.6, -5.4
        mx = lambda t: ox + 7.2 * t / pi
        my = lambda L: oy + 0.25 * (L - 6)
        ax = VGroup(Line([ox, oy, 0], [ox + 7.4, oy, 0], color=DIM), Line([ox, oy, 0], [ox, oy + 2.4, 0], color=DIM))
        self.play(FadeIn(ax), run_time=0.4)
        cv = VMobject(color=GOLD, stroke_width=4).set_points_smoothly([np.array([mx(t), my(2 * log(2 * sin(t / 2) / EPS)), 0]) for t in np.linspace(0.2, pi, 60)])
        self.play(Create(cv), run_time=1.2)
        ds = VGroup(*[Dot([mx(t), my(L), 0], radius=0.09, color=MINT) for t, L in zip(TH, GL)])
        self.play(LaggedStart(*[FadeIn(d, scale=2) for d in ds], lag_ratio=0.1), run_time=1.6)
        self.play(FadeIn(T("góc θ của đoạn →", 22, SOFT).move_to([2.6, oy - 0.35, 0])), FadeIn(T("độ dài", 22, SOFT).move_to([ox + 0.5, oy + 2.7, 0])), run_time=0.4)
        self.play(FadeIn(fitw(T("L ≈ 2 ln( 2 sin(θ/2) / ε )", 32, GOLD), 8.0).move_to([0, -1.9, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- log ----------
        e = self.beat("log")
        self.cap("Entropy tăng theo lôga")
        ff = fitw(T("S = (c/3) · ln(ℓ / ε)", 48, GOLD), 7.4).move_to([0, 3.8, 0])
        self.play(FadeIn(ff), run_time=0.8)
        show_box(self, stmt_box(ff, "CFT hai chiều"))
        self.play(FadeIn(fitw(T("hình học trong lòng đĩa", 32, MINT), 8.2).move_to([0, 1.7, 0])), run_time=0.6)
        self.play(FadeIn(T("⇕", 48, INK).move_to([0, 0.7, 0])), run_time=0.4)
        self.play(FadeIn(fitw(T("lượng tử trên biên", 32, C2), 8.2).move_to([0, -0.3, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("tinh thần của AdS/CFT", 34, GOLD), 8.2).move_to([0, -1.5, 0])), run_time=0.6)
        ox, oy = -3.4, -5.6
        ax = VGroup(Line([ox, oy, 0], [ox + 7.0, oy, 0], color=DIM), Line([ox, oy, 0], [ox, oy + 2.8, 0], color=DIM))
        self.play(FadeIn(ax), FadeIn(T("ln ℓ →", 22, SOFT).move_to([ox + 6.4, oy - 0.35, 0])), FadeIn(T("S", 24, SOFT).move_to([ox - 0.3, oy + 2.8, 0])), run_time=0.5)
        lt = ValueTracker(0.0)
        ln_ = always_redraw(lambda: Line([ox, oy + 0.2, 0], [ox + 6.8 * lt.get_value() + 1e-3, oy + 0.2 + 2.4 * lt.get_value(), 0], color=GOLD, stroke_width=5))
        dt = always_redraw(lambda: Dot([ox + 6.8 * lt.get_value(), oy + 0.2 + 2.4 * lt.get_value(), 0], radius=0.11, color=MINT))
        self.add(ln_, dt)
        self.play(lt.animate.set_value(1.0), run_time=4.0, rate_func=linear)
        self.play(FadeIn(T("đường thẳng: hệ số góc c/3", 26, MINT).move_to([0.6, oy + 3.1, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- dictionary ----------
        e = self.beat("dictionary")
        self.cap("Từ điển AdS/CFT")
        rows = [("lý thuyết trường trên biên", "hấp dẫn trong lòng", C2), ("thang đo", "hướng đi vào trong", MINT), ("entropy vướng víu", "mặt cực tiểu", GOLD)]
        for k, (a, b, c) in enumerate(rows):
            y = 3.6 - 1.5 * k
            self.play(FadeIn(fitw(T(a + "   ↔   " + b, 30, c), 8.4).move_to([0, y, 0])), run_time=0.8)
            self.wait(0.5)
        ff = fitw(T("bài khó bên này có thể dễ bên kia", 32, GOLD), 8.0).move_to([0, -1.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Đối ngẫu"))
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("biên đĩa Poincaré ở xa vô hạn", SOFT), ("trắc địa: cung vuông góc biên", MINT), ("độ dài ≈ 2 ln(ℓ/ε)", GOLD), ("Ryu–Takayanagi: độ dài ↔ entropy", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[3], "Ryu–Takayanagi"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("đoạn nhỏ, tăng gấp đôi độ dài", 38, GOLD, y=1.0, w=8.0), para("độ dài trắc địa tăng thêm bao nhiêu?", 34, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
