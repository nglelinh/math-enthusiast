"""Reel t-duality-circle-spectrum (chương 6, bài 06_13 Đối xứng gương).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching t_duality_spectrum.py TDualitySpectrum
E(n,w;R) = n²/R² + w²R²; phổ tại R và 1/R trùng nhau (đổi n ↔ w).   Lời dẫn: vo_scripts_t_duality_spectrum.py.
"""
from fractions import Fraction as Fr
from math import log, exp, pi
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_t_duality_spectrum import BEATS

E = lambda n, w, R: n * n / (R * R) + w * w * R * R
RNG = range(-4, 5)
for R in (Fr(1, 2), Fr(2, 3), Fr(3), Fr(7, 5)):
    s1 = sorted(E(n, w, R) for n in RNG for w in RNG)
    s2 = sorted(E(n, w, 1 / R) for n in RNG for w in RNG)
    assert s1 == s2
assert min(E(n, w, Fr(2)) for n in RNG for w in RNG if (n, w) != (0, 0)) == Fr(1, 4)
MODES = [(1, 0), (0, 1), (2, 0), (0, 2), (1, 1), (3, 0), (0, 3), (2, 1), (1, 2)]


def col(n, w):
    if w == 0: return GOLD
    if n == 0: return MINT
    return "#c58cff"


class TDualitySpectrum(BeatScene):
    TITLE = "Đối ngẫu T: R và 1/R cho cùng một phổ"
    VO = {n: s for _, n, s in BEATS}

    def P(self, R, e):
        return np.array([2.2 * log(R), -3.0 + 0.85 * min(e, 7.0), 0])

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Dây đóng trên vòng tròn bán kính R")
        c0 = np.array([-2.2, 2.4, 0]); c1 = np.array([2.2, 2.4, 0])
        base = VGroup(Circle(radius=1.3, color=DIM, stroke_width=2).move_to(c0), Circle(radius=1.3, color=DIM, stroke_width=2).move_to(c1))
        self.play(FadeIn(base), run_time=0.6)
        ph = ValueTracker(0)
        wave = always_redraw(lambda: VMobject(color=GOLD, stroke_width=6).set_points_smoothly([c0 + (1.3 + 0.25 * np.sin(3 * t - ph.get_value())) * np.array([np.cos(t), np.sin(t), 0]) for t in np.linspace(0, 2 * pi, 200)]))
        coil = VMobject(color=MINT, stroke_width=5).set_points_smoothly([c1 + (1.3 + 0.12 * np.sin(t / 2 * 1.0) * 0 + 0.18 * (t / (6 * pi) - 0.5)) * np.array([np.cos(t), np.sin(t), 0]) for t in np.linspace(0, 6 * pi, 400)])
        self.add(wave)
        self.play(ph.animate.set_value(4 * pi), Create(coil), run_time=3.0, rate_func=linear)
        self.play(FadeIn(T("sóng: n = 3 nút", 28, GOLD).move_to(c0 + 1.9 * DOWN)), FadeIn(T("quấn: w = 3 vòng", 28, MINT).move_to(c1 + 1.9 * DOWN)), run_time=0.6)
        self.play(ph.animate.set_value(8 * pi), run_time=3.0, rate_func=linear)
        self.play(FadeIn(fitw(T("hai kiểu chuyển động: chạy quanh và quấn quanh", 28, INK), 8.2).move_to([0, -1.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- energy ----------
        e = self.beat("energy")
        self.cap("Năng lượng theo bán kính")
        ff = fitw(X("{a|E} {eq|=} {b|n²/R²} {p|+} {c|w² R²}", 54, cols={"b": GOLD, "c": MINT}), 7.4).move_to([0, 3.8, 0])
        self.play(FadeIn(ff), run_time=0.8)
        show_box(self, stmt_box(ff, "Phổ năng lượng"))
        rows = [("sóng: vòng nhỏ ⇒ năng lượng lớn", GOLD), ("quấn: vòng lớn ⇒ năng lượng lớn", MINT)]
        for k, (s, c) in enumerate(rows):
            self.play(FadeIn(fitw(T(s, 32, c), 8.2).move_to([0, 1.4 - 1.3 * k, 0])), run_time=0.7)
            self.wait(0.6)
        Rt = ValueTracker(1.0)
        rc = always_redraw(lambda: Circle(radius=0.5 * Rt.get_value(), color=INK, stroke_width=4).move_to([0, -3.2, 0]))
        rd = always_redraw(lambda: T("R = %s   sóng n=1: %s   quấn w=1: %s" % tuple(("%.2f" % v).replace(".", ",") for v in (Rt.get_value(), 1 / Rt.get_value() ** 2, Rt.get_value() ** 2)), 24, INK).move_to([0, -5.0, 0]))
        self.add(rc, rd)
        self.play(Rt.animate.set_value(2.0), run_time=2.0)
        self.play(Rt.animate.set_value(0.5), run_time=2.5)
        self.play(Rt.animate.set_value(1.0), run_time=1.5)
        self.hold(e)
        self.clear_stage()

        # ---------- sweep ----------
        e = self.beat("sweep")
        self.cap("Các mức năng lượng theo R (thang lôga)")
        ax = VGroup(Line(self.P(exp(-1.85), 0), self.P(exp(1.85), 0), color=DIM, stroke_width=2))
        ticks = VGroup(*[T(t, 22, SOFT).move_to(self.P(v, 0) + 0.4 * DOWN) for t, v in (("1/4", 0.25), ("1/2", 0.5), ("1", 1.0), ("2", 2.0), ("4", 4.0))])
        self.play(FadeIn(ax), FadeIn(ticks), run_time=0.6)
        curves = VGroup()
        for n, w in MODES:
            rs = np.exp(np.linspace(-1.8, 1.8, 200))
            pts = [self.P(r, E(n, w, r)) for r in rs if E(n, w, r) <= 7.0]
            if len(pts) > 2:
                curves.add(VMobject(color=col(n, w), stroke_width=4, stroke_opacity=0.85).set_points_smoothly(pts))
        self.play(LaggedStart(*[Create(c) for c in curves], lag_ratio=0.15), run_time=3.0)
        Rt = ValueTracker(0.35)
        vl = always_redraw(lambda: DashedLine(self.P(Rt.get_value(), 0), self.P(Rt.get_value(), 7.0), color=INK))
        vd = always_redraw(lambda: VGroup(*[Dot(self.P(Rt.get_value(), E(n, w, Rt.get_value())), radius=0.1, color=col(n, w)) for n, w in MODES if E(n, w, Rt.get_value()) <= 7.0]))
        self.add(vl, vd)
        self.play(Rt.animate.set_value(2.8), run_time=5.0, rate_func=smooth)
        self.play(Rt.animate.set_value(0.5), run_time=2.0)
        self.play(FadeIn(fitw(T("vàng: sóng · xanh: quấn · tím: cả hai", 26, INK), 8.2).move_to([0, -4.3, 0])), run_time=0.6)
        self.hold(e)

        # ---------- dual ----------
        e = self.beat("dual")
        self.cap("Đường dọc tại R và tại 1/R")
        vl2 = always_redraw(lambda: DashedLine(self.P(1 / Rt.get_value(), 0), self.P(1 / Rt.get_value(), 7.0), color=RED))
        vd2 = always_redraw(lambda: VGroup(*[Dot(self.P(1 / Rt.get_value(), E(n, w, 1 / Rt.get_value())), radius=0.1, color=col(n, w)).set_stroke(RED, 2) for n, w in MODES if E(n, w, 1 / Rt.get_value()) <= 7.0]))
        hl = always_redraw(lambda: VGroup(*[DashedLine(self.P(Rt.get_value(), E(n, w, Rt.get_value())), self.P(1 / Rt.get_value(), E(n, w, Rt.get_value())), color=SOFT, stroke_width=1.5) for n, w in MODES if E(n, w, Rt.get_value()) <= 7.0]))
        self.add(vl2, vd2, hl)
        self.play(Rt.animate.set_value(0.4), run_time=2.5)
        self.play(Rt.animate.set_value(0.7), run_time=2.5)
        ff = fitw(T("phổ tại R = phổ tại 1/R   (n ↔ w)", 34, GOLD), 8.0).move_to([0, -5.3, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Đối ngẫu T"))
        self.hold(e)

        # ---------- selfdual ----------
        e = self.beat("selfdual")
        self.cap("R = 1: bán kính tự đối ngẫu")
        self.play(Rt.animate.set_value(1.0), run_time=2.5)
        self.play(Flash(self.P(1.0, 2.0), color=GOLD, line_length=0.4), run_time=0.8)
        self.play(FadeIn(fitw(T("hình vẽ đối xứng qua R = 1", 30, MINT), 8.2).move_to([0, -6.3, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- syz ----------
        e = self.beat("syz")
        self.cap("SYZ: gương = đối ngẫu T trên thớ")
        bl = Line([-3.6, 0.6, 0], [3.6, 0.6, 0], color=DIM, stroke_width=3)
        self.play(Create(bl), run_time=0.6)
        fib = VGroup(*[Ellipse(width=0.55, height=0.5 + 0.9 * (1 + 0.6 * np.sin(1.3 * x)), color=GOLD, stroke_width=3).move_to([x, 2.2, 0]) for x in np.linspace(-3.3, 3.3, 9)])
        self.play(LaggedStart(*[Create(f_) for f_ in fib], lag_ratio=0.1), run_time=1.6)
        fib2 = VGroup(*[Ellipse(width=0.55, height=0.5 + 0.9 / (1 + 0.6 * np.sin(1.3 * x)), color=MINT, stroke_width=3).move_to([x, -1.2, 0]) for x in np.linspace(-3.3, 3.3, 9)])
        self.play(TransformFromCopy(fib, fib2), run_time=2.0)
        self.play(FadeIn(T("xuyến bán kính R", 26, GOLD).move_to([0, 4.0, 0])), FadeIn(T("xuyến bán kính 1/R", 26, MINT).move_to([0, -2.9, 0])), run_time=0.6)
        ff = fitw(T("cùng vật lý, hình học khác hẳn", 34, GOLD), 8.0).move_to([0, -4.3, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Đối xứng gương"))
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("E = n²/R² + w²R²", GOLD), ("R ↔ 1/R, n ↔ w: phổ không đổi", MINT), ("R = 1: tự đối ngẫu", C2), ("SYZ: gương = đối ngẫu T trên thớ", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Đối ngẫu T"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("R = 2", 44, GOLD, y=1.0, w=8.0), para("mức năng lượng khác 0 thấp nhất?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
