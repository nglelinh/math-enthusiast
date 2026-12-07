"""Reel winding-number-instanton (chương 6, bài 06_21 Instanton và dị thường).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching winding_instanton.py WindingInstanton
Số quấn của đường cong quanh gốc; bất biến khi biến dạng; trường xoáy n = 1, 2, −1; kink 4 arctan eˣ;
instanton chui hầm; số Chern; dòng phổ (định lý chỉ số).   Lời dẫn: vo_scripts_winding_instanton.py.
"""
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_winding_instanton import BEATS

CEN = np.array([0, 1.8, 0])


def curveA(t, s=0.0):
    r = 2.0 + 0.6 * np.cos(3 * t) * (1 - s) + 0.4 * np.sin(2 * t) * s
    return CEN + np.array([r * np.cos(2 * t) * 0.5 + (1 - 0.5) * r * np.cos(2 * t), r * np.sin(2 * t), 0]) * 0.9


def wind(f, n=4000):
    ts = np.linspace(0, 2 * np.pi, n)
    z = np.array([complex(*(f(t) - CEN)[:2]) for t in ts])
    return np.sum(np.diff(np.unwrap(np.angle(z)))) / (2 * np.pi)


assert round(wind(curveA)) == 2 and abs(wind(curveA) - 2) < 1e-6
assert round(wind(lambda t: curveA(t, 1.0))) == 2
kink = lambda x: 4 * np.arctan(np.exp(x))
assert abs(kink(-20)) < 1e-6 and abs(kink(20) - 2 * np.pi) < 1e-6
assert 2 + (-3) == -1


class WindingInstanton(BeatScene):
    TITLE = "Số quấn và instanton"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Số quấn: mũi tên quay mấy vòng?")
        tt = ValueTracker(0.0)
        cv = ParametricFunction(curveA, t_range=[0, 2 * np.pi], color=C2, stroke_width=4)
        o = Dot(CEN, radius=0.1, color=RED)
        self.play(Create(cv), FadeIn(o), run_time=1.2)
        ar = always_redraw(lambda: Arrow(CEN, curveA(tt.get_value()), buff=0, color=GOLD, stroke_width=5))
        dt = always_redraw(lambda: Dot(curveA(tt.get_value()), radius=0.12, color=MINT))
        trc = TracedPath(lambda: curveA(tt.get_value()), stroke_color=MINT, stroke_width=6, dissipating_time=1.0)
        def cnt():
            t = tt.get_value()
            w = wind(curveA, 600) * t / (2 * np.pi) if t > 0 else 0
            ts = np.linspace(0, max(t, 1e-6), 400)
            z = np.array([complex(*(curveA(u) - CEN)[:2]) for u in ts])
            a = np.sum(np.diff(np.unwrap(np.angle(z))))
            return T(("góc / 2π = %.2f" % (a / 2 / np.pi)).replace(".", ","), 32, INK).move_to([0, -1.8, 0])
        ct = always_redraw(cnt)
        self.add(trc, ar, dt, ct)
        self.play(tt.animate.set_value(2 * np.pi), run_time=8.0, rate_func=linear)
        ff = fitw(T("n = (1/2π) ∮ dθ ∈ ℤ", 36, GOLD), 7.0).move_to([0, -3.2, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Số quấn"))
        self.hold(e)
        self.clear_stage()

        # ---------- deform ----------
        e = self.beat("deform")
        self.cap("Biến dạng liên tục: số quấn không đổi")
        sv = ValueTracker(0.0)
        o = Dot(CEN, radius=0.1, color=RED); self.add(o)
        cv = always_redraw(lambda: ParametricFunction(lambda t: curveA(t, sv.get_value()), t_range=[0, 2 * np.pi], color=C2, stroke_width=5))
        lab = always_redraw(lambda: T("n = %d" % round(wind(lambda t: curveA(t, sv.get_value()), 800)), 36, GOLD).move_to([0, -1.8, 0]))
        self.add(cv, lab)
        self.play(sv.animate.set_value(1.0), run_time=3.0)
        self.play(sv.animate.set_value(0.0), run_time=3.0)
        ff = fitw(T("số nguyên không đổi liên tục ⇒ bất biến tôpô", 30, GOLD), 8.0).move_to([0, -3.2, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Bất biến"))
        self.play(FadeIn(fitw(T("muốn đổi n, đường cong phải đi qua gốc", 28, MINT), 8.2).move_to([0, -4.6, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- vortex ----------
        e = self.beat("vortex")
        self.cap("Trường xoáy: n = 1, 2, −1")
        def field(n, c, s=0.42):
            g = VGroup()
            for x in np.linspace(-1.2, 1.2, 5):
                for y in np.linspace(-1.2, 1.2, 5):
                    if abs(x) < 1e-6 and abs(y) < 1e-6: continue
                    a = n * np.arctan2(y, x)
                    p = c + np.array([x, y, 0])
                    g.add(Arrow(p - 0.5 * s * np.array([np.cos(a), np.sin(a), 0]), p + 0.5 * s * np.array([np.cos(a), np.sin(a), 0]), buff=0, color=interpolate_color(ManimColor(C2), ManimColor(GOLD), (a % (2 * np.pi)) / (2 * np.pi)), stroke_width=4, max_tip_length_to_length_ratio=0.35))
            return g
        cs = [np.array([-2.9, 2.6, 0]), np.array([0, 2.6, 0]), np.array([2.9, 2.6, 0])]
        for n, c in zip((1, 2, -1), cs):
            self.play(LaggedStart(*[GrowArrow(a) for a in field(n, c)], lag_ratio=0.02), run_time=1.4)
            self.play(FadeIn(T("n = %d" % n, 30, GOLD).move_to(c + np.array([0, -1.8, 0]))), run_time=0.3)
        # đi vòng quanh xoáy n = 2
        pt = ValueTracker(0.0)
        cc = np.array([0, -1.6, 0])
        self.play(Create(Circle(radius=1.3, color=DIM).move_to(cc)), run_time=0.5)
        rot = always_redraw(lambda: VGroup(Dot(cc + 1.3 * np.array([np.cos(pt.get_value()), np.sin(pt.get_value()), 0]), radius=0.1, color=MINT), Arrow(cc + 1.3 * np.array([np.cos(pt.get_value()), np.sin(pt.get_value()), 0]), cc + 1.3 * np.array([np.cos(pt.get_value()), np.sin(pt.get_value()), 0]) + 0.6 * np.array([np.cos(2 * pt.get_value()), np.sin(2 * pt.get_value()), 0]), buff=0, color=GOLD, stroke_width=6)))
        self.add(rot)
        self.play(pt.animate.set_value(2 * np.pi), run_time=4.0, rate_func=linear)
        ff = fitw(T("số quấn = điện tích tôpô", 32, GOLD), 8.0).move_to([0, -3.9, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Xoáy"))
        self.hold(e)
        self.clear_stage()

        # ---------- kink ----------
        e = self.beat("kink")
        self.cap("Kink: θ(x) = 4 arctan eˣ")
        sh = ValueTracker(-6.0)
        def needles():
            g = VGroup()
            for x in np.linspace(-4.0, 4.0, 21):
                a = kink((x - sh.get_value()) * 1.3) + PI / 2
                p = np.array([x, 2.8, 0])
                g.add(Line(p - 0.35 * np.array([np.cos(a), np.sin(a), 0]), p + 0.35 * np.array([np.cos(a), np.sin(a), 0]), color=GOLD, stroke_width=5), Dot(p + 0.35 * np.array([np.cos(a), np.sin(a), 0]), radius=0.06, color=RED))
            return g
        Nd = always_redraw(needles); self.add(Nd)
        gr = always_redraw(lambda: VMobject(color=MINT, stroke_width=5).set_points_smoothly([np.array([x, -1.6 + 0.45 * kink((x - sh.get_value()) * 1.3), 0]) for x in np.linspace(-4.0, 4.0, 120)]))
        self.add(Line([-4.2, -1.6, 0], [4.2, -1.6, 0], color=DIM), DashedLine([-4.2, -1.6 + 0.9 * PI, 0], [4.2, -1.6 + 0.9 * PI, 0], color=DIM), T("2π", 24, SOFT).move_to([-3.8, -1.3 + 0.9 * PI, 0]), gr)
        self.play(sh.animate.set_value(0.0), run_time=4.0)
        ff = fitw(T("năng lượng hữu hạn, không duỗi thẳng được", 30, GOLD), 8.0).move_to([0, -3.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Soliton tôpô"))
        self.hold(e)
        self.clear_stage()

        # ---------- instanton ----------
        e = self.beat("instanton")
        self.cap("Instanton: chui hầm giữa hai chân không")
        V = lambda th: 1 - np.cos(th)
        pot = VMobject(color=C2, stroke_width=5).set_points_smoothly([np.array([x, 2.4 + 0.8 * V(x * PI / 2), 0]) for x in np.linspace(-4.2, 4.2, 200)])
        self.play(Create(pot), run_time=1.0)
        self.play(FadeIn(T("θ = 0", 24, SOFT).move_to([0, 2.0, 0])), FadeIn(T("θ = 2π", 24, SOFT).move_to([4.0, 2.0, 0])), run_time=0.3)
        bt = ValueTracker(-6.0)
        ball = always_redraw(lambda: Dot([kink(bt.get_value()) / PI * 2, 2.4 + 0.8 * V(kink(bt.get_value())) + 0.15, 0], radius=0.16, color=GOLD))
        tau_curve = always_redraw(lambda: VMobject(color=GOLD, stroke_width=5).set_points_smoothly([np.array([0.55 * u, -2.6 + 0.4 * kink(u), 0]) for u in np.linspace(-6.0, max(bt.get_value(), -5.99), 80)]))
        self.add(Line([-3.6, -2.6, 0], [3.6, -2.6, 0], color=DIM), T("thời gian ảo τ →", 22, SOFT).move_to([2.6, -2.95, 0]), ball, tau_curve)
        self.play(bt.animate.set_value(6.0), run_time=5.0, rate_func=linear)
        ff = fitw(T("biên độ ∝ exp(−S/ħ): ngoài tầm nhiễu loạn", 30, GOLD), 8.0).move_to([0, -4.3, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Chui hầm"))
        self.hold(e)
        self.clear_stage()

        # ---------- chern ----------
        e = self.beat("chern")
        self.cap("Số instanton trong Yang–Mills")
        ff = fitw(T("k = (1/8π²) ∫ tr(F ∧ F) ∈ ℤ", 40, GOLD), 7.6).move_to([0, 3.2, 0])
        self.play(FadeIn(ff), run_time=0.8)
        show_box(self, stmt_box(ff, "Số Chern"))
        bars = VGroup()
        for k in range(-2, 3):
            b = Circle(radius=0.55, color=[C2, MINT, SOFT, GOLD, RED][k + 2], stroke_width=5).move_to([1.8 * k, 0.2, 0])
            bars.add(b, T("k = %d" % k, 26, INK).move_to([1.8 * k, -0.8, 0]))
        self.play(LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.1), run_time=1.5)
        self.play(FadeIn(fitw(T("các ngăn tôpô rời nhau, không đi qua lại liên tục được", 26, MINT), 8.2).move_to([0, -2.0, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- anomaly ----------
        e = self.beat("anomaly")
        self.cap("Dòng phổ: một mức đi qua 0")
        sf = ValueTracker(0.0)
        ox, oy, W = -3.4, -0.2, 6.8
        self.add(Line([ox, oy, 0], [ox + W, oy, 0], color=RED, stroke_width=3), T("E = 0", 24, RED).move_to([ox + W + 0.5, oy, 0]))
        self.add(Line([ox, oy - 3.6, 0], [ox, oy + 3.6, 0], color=DIM))
        def levels():
            s = sf.get_value(); g = VGroup()
            for k in range(-4, 5):
                pts = [np.array([ox + W * u, oy + 0.8 * (k - 0.5 + u), 0]) for u in np.linspace(0, s, 30)] if s > 0.01 else []
                if pts:
                    crosses = (k - 0.5) < 0 <= (k - 0.5 + s)
                    g.add(VMobject(color=GOLD if crosses else MINT, stroke_width=6 if crosses else 3).set_points_as_corners(pts))
            return g
        Lv = always_redraw(levels); self.add(Lv)
        self.play(sf.animate.set_value(1.0), run_time=5.0, rate_func=linear)
        self.play(FadeIn(T("tham số gauge: chân không 0 → chân không 1", 22, SOFT).move_to([0, oy - 4.15, 0])), run_time=0.4)
        ff = fitw(T("số mức đi qua 0 = số quấn (Atiyah–Singer)", 30, GOLD), 8.0).move_to([0, -5.5, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Định lý chỉ số"))
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("số quấn: bất biến khi biến dạng", SOFT), ("kink, xoáy, instanton mang số quấn", MINT), ("instanton: chui hầm, exp(−S/ħ)", GOLD), ("chỉ số: số mức đi qua 0", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[0], "Tôpô"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("vòng n = 2, rồi vòng n = −3", 40, GOLD, y=1.0, w=8.0), para("số quấn cả hành trình = ?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
