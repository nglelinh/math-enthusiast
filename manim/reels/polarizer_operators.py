"""Reel polarizer-noncommuting-observables (chương 6, bài 06_24 Đại số toán tử và cơ học lượng tử).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching polarizer_operators.py PolarizerOperators
Ba kính lọc phân cực (½ · cos²θ sin²θ, cực đại 1/8); phép chiếu không giao hoán; vết giao hoán tử = 0;
ma trận đồng hồ và dịch ZX = ωXZ; đẳng thức C*.   Lời dẫn: vo_scripts_polarizer_operators.py.
"""
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_polarizer_operators import BEATS

I3 = lambda th: 0.5 * np.cos(th) ** 2 * np.sin(th) ** 2
assert abs(I3(np.pi / 4) - 1 / 8) < 1e-12 and I3(0) == 0
PH = np.array([[1.0, 0], [0, 0]]); PD = 0.5 * np.array([[1.0, 1], [1, 1]])
assert not np.allclose(PH @ PD, PD @ PH)
NN = 7
W = np.exp(2j * np.pi / NN)
Z = np.diag(W ** np.arange(NN)); X = np.roll(np.eye(NN), 1, axis=0)
assert np.allclose(Z @ X, W * X @ Z)
assert np.allclose(np.sort(np.angle(np.linalg.eigvals(X)) % (2 * np.pi)), np.sort(np.angle(W ** np.arange(NN)) % (2 * np.pi)))
rng = np.random.default_rng(2)
A = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
nA = np.linalg.norm(A, 2); nAA = np.linalg.norm(A.conj().T @ A, 2)
assert abs(nAA - nA ** 2) < 1e-9
PZ = 0.5 * np.cos(np.pi / 6) ** 2 * np.cos(np.pi / 3) ** 2
assert abs(PZ - 3 / 32) < 1e-12


class PolarizerOperators(BeatScene):
    TITLE = "Kính lọc phân cực và toán tử"
    VO = {n: s for _, n, s in BEATS}

    def filt(self, x, ang, col):
        g = VGroup(RoundedRectangle(width=0.5, height=2.2, corner_radius=0.1, color=col, stroke_width=3, fill_opacity=0.12).move_to([x, 2.4, 0]))
        for k in range(-3, 4):
            c = np.array([x, 2.4 + 0.28 * k, 0])
            g.add(Line(c - 0.22 * np.array([np.cos(ang), np.sin(ang), 0]) * 0.8, c + 0.22 * np.array([np.cos(ang), np.sin(ang), 0]) * 0.8, color=col, stroke_width=2))
        return g

    def beam(self, x0, x1, I, col=GOLD):
        return VGroup(*[Line([x0, 2.4, 0], [x1, 2.4, 0], color=col, stroke_width=w * I * 2, stroke_opacity=o) for w, o in ((30, 0.15), (16, 0.35), (6, 1.0))]) if I > 1e-6 else VGroup()

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Ngang rồi dọc: tối.  Chèn chéo: sáng lại")
        fH = self.filt(-2.0, 0, MINT); fV = self.filt(2.0, PI / 2, RED)
        self.play(FadeIn(fH), FadeIn(fV), run_time=0.6)
        b0 = self.beam(-4.4, -2.0, 1.0); b1 = self.beam(-2.0, 2.0, 0.5); b2 = self.beam(2.0, 4.4, 0.0)
        self.play(Create(b0), run_time=0.8); self.play(Create(b1), run_time=1.0)
        lab = VGroup(T("1", 26, INK).move_to([-3.2, 3.2, 0]), T("1/2", 26, INK).move_to([0, 3.2, 0]), T("0", 30, RED).move_to([3.2, 3.2, 0]))
        self.play(FadeIn(lab), run_time=0.5)
        self.wait(1.0)
        fD = self.filt(0.0, PI / 4, GOLD)
        self.play(FadeIn(fD, shift=DOWN), FadeOut(b1), FadeOut(lab[1:]), run_time=1.0)
        bb = VGroup(self.beam(-2.0, 0.0, 0.5), self.beam(0.0, 2.0, 0.25), self.beam(2.0, 4.4, 0.125))
        for b in bb: self.play(Create(b), run_time=0.7)
        lab2 = VGroup(T("1/2", 24, INK).move_to([-1.0, 3.2, 0]), T("1/4", 24, INK).move_to([1.0, 3.2, 0]), T("1/8", 30, GOLD).move_to([3.2, 3.2, 0]))
        self.play(FadeIn(lab2), run_time=0.5)
        ff = fitw(T("thêm một kính lọc ⇒ ánh sáng xuất hiện lại", 30, GOLD), 8.0).move_to([0, -0.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Nghịch lý"))
        self.hold(e)
        self.clear_stage()

        # ---------- malus ----------
        e = self.beat("malus")
        self.cap("Định luật Malus: giữ lại cos²θ")
        th = ValueTracker(0.0)
        fH = self.filt(-2.0, 0, MINT); fV = self.filt(2.0, PI / 2, RED)
        fM = always_redraw(lambda: self.filt(0.0, th.get_value(), GOLD))
        out = always_redraw(lambda: VGroup(self.beam(-4.4, -2.0, 1.0), self.beam(-2.0, 0.0, 0.5), self.beam(0.0, 2.0, 0.5 * np.cos(th.get_value()) ** 2), self.beam(2.0, 4.4, I3(th.get_value()))))
        self.add(out, fH, fV, fM)
        ox, oy = -3.4, -3.6
        gx = lambda t: ox + 6.8 * t / (PI / 2); gy = lambda v: oy + 18.0 * v
        self.add(Line([ox, oy, 0], [ox + 7.0, oy, 0], color=DIM), Line([ox, oy, 0], [ox, oy + 2.6, 0], color=DIM), T("0°", 22, SOFT).move_to([ox, oy - 0.35, 0]), T("90°", 22, SOFT).move_to([ox + 6.8, oy - 0.35, 0]), T("45°", 22, SOFT).move_to([ox + 3.4, oy - 0.35, 0]))
        cv = always_redraw(lambda: VMobject(color=GOLD, stroke_width=5).set_points_smoothly([np.array([gx(t), gy(I3(t)), 0]) for t in np.linspace(0, max(th.get_value(), 0.02), 60)]))
        dt = always_redraw(lambda: Dot([gx(th.get_value()), gy(I3(th.get_value())), 0], radius=0.11, color=MINT))
        rd = always_redraw(lambda: T(("θ = %d°   cường độ = %.3f" % (round(np.degrees(th.get_value())), I3(th.get_value()))).replace(".", ","), 28, INK).move_to([0, 0.4, 0]))
        self.add(cv, dt, rd)
        self.play(th.animate.set_value(PI / 2), run_time=7.0, rate_func=linear)
        ff = fitw(T("I = ½ cos²θ sin²θ ≤ 1/8", 34, GOLD), 7.0).move_to([0, -0.8, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Malus"))
        self.hold(e)
        self.clear_stage()

        # ---------- projection ----------
        e = self.beat("projection")
        self.cap("Kính lọc = phép chiếu, không giao hoán")
        def mat(M, c, fmt="%.1f"):
            rows = [("[ " + "  ".join((fmt % v).replace(".", ",") for v in r) + " ]") for r in M]
            return VGroup(*[T(r, 30, c) for r in rows]).arrange(DOWN, buff=0.15)
        r1 = VGroup(T("P_ngang =".replace("_", " "), 28, MINT), mat(PH, MINT, "%.0f"), T("P_chéo =".replace("_", " "), 28, GOLD), mat(PD, GOLD)).arrange(RIGHT, buff=0.3).move_to([0, 3.6, 0])
        self.play(FadeIn(r1), run_time=0.8)
        r2 = VGroup(T("ngang · chéo =", 28, INK), mat(PH @ PD, INK)).arrange(RIGHT, buff=0.3).move_to([0, 1.6, 0])
        r3 = VGroup(T("chéo · ngang =", 28, INK), mat(PD @ PH, INK)).arrange(RIGHT, buff=0.3).move_to([0, -0.2, 0])
        self.play(FadeIn(r2, shift=RIGHT * 0.3), run_time=0.8)
        self.play(FadeIn(r3, shift=RIGHT * 0.3), run_time=0.8)
        self.play(FadeIn(T("≠", 50, RED).move_to([3.4, 0.7, 0])), run_time=0.4)
        ff = fitw(T("thứ tự đo quan trọng", 34, GOLD), 8.0).move_to([0, -2.2, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Không giao hoán"))
        self.hold(e)
        self.clear_stage()

        # ---------- trace ----------
        e = self.beat("trace")
        self.cap("xp − px = iħ: không thể với ma trận")
        a = fitw(T("tr(xp − px) = tr(xp) − tr(px) = 0", 32, MINT), 8.0).move_to([0, 3.4, 0])
        b = fitw(T("tr(iħ · I) = iħ · n ≠ 0", 32, RED), 8.0).move_to([0, 2.0, 0])
        self.play(FadeIn(a), run_time=0.7)
        self.play(FadeIn(b), run_time=0.7)
        # minh hoạ vết: đường chéo sáng lên
        grid = VGroup(*[Square(side_length=0.5, stroke_width=1.5, color=DIM).move_to([-1.0 + 0.5 * j, 0.0 - 0.5 * i, 0]) for i in range(5) for j in range(5)])
        self.play(FadeIn(grid), run_time=0.5)
        diag = VGroup(*[grid[6 * k].copy().set_fill(GOLD, 0.6) for k in range(5)])
        self.play(LaggedStart(*[FadeIn(d) for d in diag], lag_ratio=0.2), run_time=1.2)
        ff = fitw(T("hệ thức Heisenberg cần vô hạn chiều", 32, GOLD), 8.0).move_to([0, -3.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Hệ quả"))
        self.hold(e)
        self.clear_stage()

        # ---------- weyl ----------
        e = self.beat("weyl")
        self.cap("Đồng hồ và dịch: ZX = ωXZ")
        vt = ValueTracker(0.0)
        base = np.array([0.2, 0.5, 1.0, 0.7, 0.35, 0.15, 0.05])
        def bars():
            s = vt.get_value(); g = VGroup()
            for k in range(NN):
                h = base[int(np.floor(k - s)) % NN] * (1 - (s % 1)) + base[int(np.floor(k - s + 1)) % NN] * (s % 1) if False else np.interp((k - s) % NN, np.arange(NN + 1), np.append(base, base[0]))
                col = interpolate_color(ManimColor(C2), ManimColor(GOLD), k / (NN - 1))
                g.add(Rectangle(width=0.7, height=2.2 * h + 0.02, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([-3.0 + k * 1.0, 2.0 + 1.1 * h, 0]))
            return g
        Bb = always_redraw(bars); self.add(Bb)
        self.play(FadeIn(T("X: dịch vòng", 28, MINT).move_to([0, 4.6, 0])), run_time=0.3)
        for k in range(1, 4):
            self.play(vt.animate.set_value(k), run_time=0.8)
        cen = np.array([0, -1.4, 0])
        ring = Circle(radius=1.5, color=DIM).move_to(cen)
        self.play(Create(ring), run_time=0.5)
        dts = VGroup(*[Dot(cen + 1.5 * np.array([np.cos(2 * PI * k / NN), np.sin(2 * PI * k / NN), 0]), radius=0.12, color=interpolate_color(ManimColor(C2), ManimColor(GOLD), k / (NN - 1))) for k in range(NN)])
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dts], lag_ratio=0.1), run_time=1.2)
        self.play(Rotate(dts, 2 * PI / NN, about_point=cen), run_time=1.0)
        ff = fitw(T("trị riêng: ωᵏ, ω = e^(2πi/7)".replace("e^(2πi/7)", "căn bậc 7 của 1"), 30, GOLD), 8.0).move_to([0, -3.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Weyl"))
        self.hold(e)
        self.clear_stage()

        # ---------- cstar ----------
        e = self.beat("cstar")
        self.cap("C*-đại số và phép dựng GNS")
        ff = fitw(T("‖A*A‖ = ‖A‖²", 46, GOLD), 6.0).move_to([0, 3.8, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Đẳng thức C*"))
        chk = fitw(T(("ma trận ngẫu nhiên 4×4:  %.4f  =  %.4f" % (nAA, nA ** 2)).replace(".", ","), 28, MINT), 8.2).move_to([0, 2.0, 0])
        self.play(FadeIn(chk), run_time=0.6)
        st = VGroup(T("đại số A", 30, C2), T("+ trạng thái ω", 30, MINT)).arrange(RIGHT, buff=0.4).move_to([0, 0.3, 0])
        arr = Arrow([0, -0.1, 0], [0, -1.1, 0], buff=0, color=INK)
        hs = T("không gian Hilbert + biểu diễn", 30, GOLD).move_to([0, -1.5, 0])
        self.play(FadeIn(st), run_time=0.5)
        self.play(GrowArrow(arr), FadeIn(hs), run_time=0.8)
        self.play(FadeIn(fitw(T("đại số đi trước, không gian đi sau", 30, RED), 8.0).move_to([0, -3.0, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("ba kính lọc: phép đo không giao hoán", SOFT), ("đại lượng quan sát = toán tử", MINT), ("Heisenberg ⇒ vô hạn chiều", GOLD), ("đại số toán tử: ngôn ngữ chính xác", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for rr in grp:
            self.play(FadeIn(rr, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Lượng tử"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("kính lọc 0°, 30°, 90°", 40, GOLD, y=1.0, w=8.0), para("còn lại bao nhiêu phần?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
