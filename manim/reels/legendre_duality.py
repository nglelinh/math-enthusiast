"""Reel legendre-transform-duality (chương 6, bài 06_12 Đối ngẫu).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching legendre_duality.py LegendreDuality
f = cosh, f*(p) = p·asinh p − √(1+p²); f** = f; Fenchel–Young; giếng đôi → bao lồi; L ↔ H.
Lời dẫn: vo_scripts_legendre_duality.py.
"""
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_legendre_duality import BEATS

f = np.cosh
fs = lambda p: p * np.arcsinh(p) - np.sqrt(1 + p * p)
XS = np.linspace(-4, 4, 4001)
PS = np.linspace(-3.6, 3.6, 73)


def leg(g, xs, ps):
    return np.array([np.max(p * xs - g(xs)) for p in ps])


assert np.max(np.abs(leg(f, XS, PS) - fs(PS))) < 1e-4
P2 = np.linspace(-12, 12, 6001)
XT = np.linspace(-2, 2, 41)
assert np.max(np.abs(leg(fs, P2, XT) - f(XT))) < 1e-3
for x in np.linspace(-2, 2, 9):
    for p in np.linspace(-3, 3, 9):
        assert f(x) + fs(p) >= p * x - 1e-9
dw = lambda x: x ** 4 / 4 - x ** 2
XW = np.linspace(-3, 3, 6001); PW = np.linspace(-15, 15, 6001)
dws = lambda p: np.array([np.max(q * XW - dw(XW)) for q in np.atleast_1d(p)])
XC = np.linspace(-2.2, 2.2, 23)
DWSS = np.array([np.max(x * PW - dws(PW)) for x in XC])
hull = np.where(np.abs(XC) <= np.sqrt(2), -1.0, dw(XC))
assert np.max(np.abs(DWSS - hull)) < 2e-2
assert abs(dw(np.sqrt(2)) + 1) < 1e-12


class LegendreDuality(BeatScene):
    TITLE = "Biến đổi Legendre: điểm ↔ tiếp tuyến"
    VO = {n: s for _, n, s in BEATS}

    def top(self, x, y):
        return np.array([1.8 * x, 1.4 + 0.65 * y, 0])

    def bot(self, p, y):
        return np.array([1.05 * p, -4.2 + 0.6 * y, 0])

    def curve(self, F, a, b, col, w=6):
        return VMobject(color=col, stroke_width=w).set_points_smoothly([F(t) for t in np.linspace(a, b, 160)])

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Hai cách mô tả một đường cong lồi")
        ax = VGroup(Line(self.top(-2.3, 0), self.top(2.3, 0), color=DIM, stroke_width=2), Line(self.top(0, -2.2), self.top(0, 4.0), color=DIM, stroke_width=2))
        g = self.curve(lambda t: self.top(t, f(t)), -2.05, 2.05, GOLD)
        self.play(FadeIn(ax), Create(g), run_time=1.4)
        dots = VGroup(*[Dot(self.top(t, f(t)), radius=0.08, color=INK) for t in np.linspace(-2, 2, 11)])
        self.play(FadeIn(dots, lag_ratio=0.1), FadeIn(T("cách 1: các điểm (x, y)", 28, INK).move_to([0, -1.6, 0])), run_time=1.2)
        tans = VGroup(*[Line(self.top(t - 0.7, f(t) - 0.7 * np.sinh(t)), self.top(t + 0.7, f(t) + 0.7 * np.sinh(t)), color=MINT, stroke_width=3) for t in np.linspace(-1.8, 1.8, 9)])
        self.play(FadeOut(dots), Create(tans, lag_ratio=0.15), FadeIn(T("cách 2: các tiếp tuyến (hệ số góc, giao trục tung)", 26, MINT).move_to([0, -2.4, 0])), run_time=1.8)
        ff = fitw(T("Legendre: từ điểm sang tiếp tuyến", 36, GOLD), 8.0).move_to([0, -3.8, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Đối ngẫu"))
        self.hold(e)
        self.clear_stage()

        # ---------- sweep ----------
        e = self.beat("sweep")
        self.cap("Tiếp tuyến hệ số góc p cắt trục tung tại −f*(p)")
        ax = VGroup(Line(self.top(-2.3, 0), self.top(2.3, 0), color=DIM, stroke_width=2), Line(self.top(0, -2.2), self.top(0, 4.0), color=DIM, stroke_width=2))
        ax2 = VGroup(Line(self.bot(-3.9, 0), self.bot(3.9, 0), color=DIM, stroke_width=2), Line(self.bot(0, -1.4), self.bot(0, 3.8), color=DIM, stroke_width=2))
        g = self.curve(lambda t: self.top(t, f(t)), -2.05, 2.05, GOLD)
        self.play(FadeIn(ax), FadeIn(ax2), Create(g), FadeIn(T("f(x) = cosh x", 26, GOLD).move_to(self.top(1.4, 3.6))), FadeIn(T("f*(p)", 26, MINT).move_to(self.bot(2.9, 3.6))), run_time=1.2)
        pt = ValueTracker(-3.6)

        def tl():
            p = pt.get_value(); x = np.arcsinh(p); c = -fs(p)
            xl, xr = min(0.0, x) - 0.4, max(0.0, x) + 0.4

            def clamp(xe):
                ye = c + p * xe
                if ye < -2.2 and abs(p) > 1e-6:
                    xe = (-2.2 - c) / p
                if c + p * xe > 4.0 and abs(p) > 1e-6:
                    xe = (4.0 - c) / p
                return xe
            xl, xr = clamp(xl), clamp(xr)
            return Line(self.top(xl, c + p * xl), self.top(xr, c + p * xr), color=MINT, stroke_width=4)
        tline = always_redraw(tl)
        tdot = always_redraw(lambda: Dot(self.top(np.arcsinh(pt.get_value()), f(np.arcsinh(pt.get_value()))), radius=0.11, color=INK))
        idot = always_redraw(lambda: Dot(self.top(0, max(-fs(pt.get_value()), -2.2)), radius=0.11, color=RED))
        trace = TracedPath(lambda: self.bot(pt.get_value(), fs(pt.get_value())), stroke_color=MINT, stroke_width=6)
        bdot = always_redraw(lambda: Dot(self.bot(pt.get_value(), fs(pt.get_value())), radius=0.11, color=MINT))
        self.add(tline, tdot, idot, trace, bdot)
        self.play(pt.animate.set_value(3.6), run_time=9.0, rate_func=linear)
        self.play(pt.animate.set_value(1.0), run_time=2.0)
        ff = fitw(T("f*(p) = max ( p·x − f(x) )", 36, GOLD), 7.6).move_to([0, -6.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Biến đổi Legendre"))
        self.hold(e)
        self.clear_stage()

        # ---------- involution ----------
        e = self.beat("involution")
        self.cap("Biến đổi hai lần: trở về f")
        ax = VGroup(Line(self.top(-2.3, 0), self.top(2.3, 0), color=DIM, stroke_width=2), Line(self.top(0, -2.2), self.top(0, 4.0), color=DIM, stroke_width=2))
        g = self.curve(lambda t: self.top(t, f(t)), -2.05, 2.05, GOLD, 10)
        self.play(FadeIn(ax), Create(g), run_time=1.0)
        ds = VGroup(*[Dot(self.top(x, y), radius=0.09, color=MINT) for x, y in zip(XT, leg(fs, P2, XT))])
        self.play(LaggedStart(*[FadeIn(d, scale=2) for d in ds], lag_ratio=0.05), run_time=2.4)
        self.play(FadeIn(fitw(T("chấm xanh: f** tính số trên lưới, nằm đúng trên f", 26, MINT), 8.2).move_to([0, -1.4, 0])), run_time=0.6)
        ff = fitw(T("f** = f   (với f lồi)", 40, GOLD), 7.4).move_to([0, -2.8, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Đối hợp"))
        self.play(FadeIn(fitw(T("giống (Aᵀ)ᵀ = A,  V** = V", 30, SOFT), 8.2).move_to([0, -4.2, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- fenchel ----------
        e = self.beat("fenchel")
        self.cap("Bất đẳng thức Fenchel–Young")
        ff = fitw(T("f(x) + f*(p) ≥ p · x", 46, GOLD), 7.4).move_to([0, 4.2, 0])
        self.play(FadeIn(ff), run_time=0.7)
        show_box(self, stmt_box(ff, "Fenchel–Young"))
        # bản đồ nhiệt của f(x)+f*(p)-px trên lưới
        n = 12; c = 0.55
        cells = VGroup()
        for i, p in enumerate(np.linspace(-2.5, 2.5, n)):
            for j, x in enumerate(np.linspace(-2, 2, n)):
                v = f(x) + fs(p) - p * x
                cells.add(Square(c, stroke_width=0, fill_color=interpolate_color(ManimColor(MINT), ManimColor(BLACK), min(v / 2.0, 1.0)), fill_opacity=1).move_to([-3.0 + c * j, 1.9 - c * i, 0]))
        self.play(FadeIn(cells, lag_ratio=0.004), run_time=2.0)
        diag = VMobject(color=RED, stroke_width=6).set_points_smoothly([np.array([-3.0 + c * (x + 2) / 4 * (n - 1), 1.9 - c * (np.sinh(x) + 2.5) / 5 * (n - 1), 0]) for x in np.linspace(-1.65, 1.65, 50)])
        self.play(Create(diag), run_time=1.2)
        self.play(FadeIn(T("x →", 22, SOFT).move_to([3.4, 2.4, 0])), FadeIn(T("p ↓", 22, SOFT).move_to([-3.9, 2.4, 0])), run_time=0.3)
        self.play(FadeIn(fitw(T("đỏ: dấu bằng khi p = f′(x)", 28, RED), 8.2).move_to([0, -4.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("f = x²/2:  x² + p² ≥ 2px", 30, MINT), 8.2).move_to([0, -5.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- nonconvex ----------
        e = self.beat("nonconvex")
        self.cap("Hàm không lồi: biến đổi hai lần cho bao lồi")
        W = lambda x, y: np.array([1.7 * x, 0.5 + 1.4 * y, 0])
        ax = Line(W(-2.5, 0), W(2.5, 0), color=DIM, stroke_width=2)
        g = VMobject(color=GOLD, stroke_width=6).set_points_smoothly([W(t, dw(t)) for t in np.linspace(-2.25, 2.25, 160)])
        self.play(FadeIn(ax), Create(g), FadeIn(T("x⁴/4 − x²", 28, GOLD).move_to(W(1.6, 2.4))), run_time=1.2)
        ds = VGroup(*[Dot(W(x, y), radius=0.1, color=MINT) for x, y in zip(XC, DWSS)])
        self.play(LaggedStart(*[FadeIn(d, scale=2) for d in ds], lag_ratio=0.06), run_time=2.0)
        flat = Line(W(-np.sqrt(2), -1), W(np.sqrt(2), -1), color=MINT, stroke_width=7)
        self.play(Create(flat), run_time=1.0)
        ff = fitw(T("f** = bao lồi của f", 40, GOLD), 7.4).move_to([0, -2.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Bao lồi"))
        self.play(FadeIn(fitw(T("phần lõm giữa −√2 và √2 thay bằng y = −1", 28, MINT), 8.2).move_to([0, -4.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- physics ----------
        e = self.beat("physics")
        self.cap("Lagrangian ↔ Hamiltonian")
        r1 = fitw(X("{a|L(v)} {eq|=} {b|m v²/2}", 46, cols={"a": C2, "b": C2}), 7.0).move_to([0, 4.0, 0])
        r2 = fitw(T("p = ∂L/∂v = m v", 36, INK), 7.0).move_to([0, 2.6, 0])
        r3 = fitw(X("{a|H(p)} {eq|=} {b|p v − L} {eq2|=} {c|p²/(2m)}", 44, cols={"a": MINT, "c": MINT}), 8.0).move_to([0, 1.2, 0])
        self.play(FadeIn(r1), run_time=0.7)
        self.play(FadeIn(r2), run_time=0.7)
        self.play(FadeIn(r3), run_time=0.7)
        show_box(self, stmt_box(r3, "Hamiltonian"))
        self.play(FadeIn(fitw(T("nhiệt động: nội năng ↔ năng lượng tự do", 30, GOLD), 8.2).move_to([0, -1.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("hàm lồi ↔ họ tiếp tuyến", SOFT), ("f** = f", GOLD), ("f(x) + f*(p) ≥ px", MINT), ("không lồi: f** = bao lồi", C2), ("L(v) ↔ H(p)", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=0.85).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Đối hợp"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("f(x) = eˣ", 44, GOLD, y=1.0, w=8.0), para("f*(p) = ? và p nào được phép?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
