"""Reel seiberg-witten-u-plane (chương 6, bài 06_23 Donaldson và Seiberg–Witten).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching seiberg_witten_uplane.py SeibergWittenUPlane
Mặt phẳng u: điểm u = 0 cổ điển tách thành ±1; điểm rẽ nhánh ±√(u ± 1) chạm nhau; khối lượng monopole |a_D(u)| → 0;
đơn đạo M₁ M₋₁ = M∞; giả thuyết Thom g = (d−1)(d−2)/2.   Lời dẫn: vo_scripts_seiberg_witten_uplane.py.
"""
import numpy as np
from scipy.integrate import quad
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_seiberg_witten_uplane import BEATS


def mono_mass(u):
    if u <= 1: return 0.0
    v, _ = quad(lambda x: np.sqrt(u - x) / np.sqrt(x * x - 1), 1, u, limit=200)
    return np.sqrt(2) / np.pi * v


MU = [(u, mono_mass(u)) for u in np.linspace(1.0, 4.0, 61)]
assert MU[0][1] == 0 and all(MU[i][1] < MU[i + 1][1] for i in range(len(MU) - 1))
assert mono_mass(1.01) < 0.02
M1 = np.array([[1, 0], [-2, 1]]); Mm1 = np.array([[-1, 2], [-2, 3]]); Minf = np.array([[-1, 2], [0, -1]])
assert (M1 @ Mm1 == Minf).all()
G = [(d - 1) * (d - 2) // 2 for d in range(1, 7)]
assert G == [0, 0, 1, 3, 6, 10]


def bpts(u):
    r = [np.sqrt(complex(u + 1)), np.sqrt(complex(u - 1))]
    return [r[0], -r[0], r[1], -r[1]]


class SeibergWittenUPlane(BeatScene):
    TITLE = "Seiberg–Witten: mặt phẳng u"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Cổ điển: một điểm   Lượng tử: hai điểm")
        C0 = np.array([0, 2.2, 0]); S = 1.6
        pl = VGroup(Line(C0 + LEFT * 4, C0 + RIGHT * 4, color=DIM), Line(C0 + DOWN * 2.4, C0 + UP * 2.4, color=DIM), T("u", 26, SOFT).move_to(C0 + np.array([3.8, 0.3, 0])))
        self.play(FadeIn(pl), run_time=0.5)
        d0 = Dot(C0, radius=0.16, color=GOLD)
        w0 = T("u = 0: W không khối lượng", 24, GOLD).move_to(C0 + np.array([0, -0.7, 0]))
        self.play(FadeIn(d0, scale=3), FadeIn(w0), run_time=0.6)
        self.wait(1.0)
        dA = Dot(C0, radius=0.16, color=MINT); dB = Dot(C0, radius=0.16, color=RED)
        self.add(dA, dB); self.remove(d0)
        self.play(dA.animate.move_to(C0 + RIGHT * S), dB.animate.move_to(C0 + LEFT * S), FadeOut(w0), run_time=2.0)
        glow = VGroup(*[Circle(radius=0.3 + 0.12 * k, color=c, stroke_width=3, stroke_opacity=0.6 - 0.15 * k).move_to(p) for k in range(3) for p, c in ((C0 + RIGHT * S, MINT), (C0 + LEFT * S, RED))])
        self.play(FadeIn(glow), FadeIn(T("u = 1: monopole", 24, MINT).move_to(C0 + np.array([S, 0.7, 0]))), FadeIn(T("u = −1: dyon", 24, RED).move_to(C0 + np.array([-S, 0.7, 0]))), run_time=0.8)
        ff = fitw(T("lượng tử tách u = 0 thành u = ±1", 32, GOLD), 8.0).move_to([0, -1.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Seiberg–Witten 1994"))
        self.hold(e)
        self.clear_stage()

        # ---------- branch ----------
        e = self.beat("branch")
        self.cap("Điểm rẽ nhánh ±√(u + 1), ±√(u − 1)")
        C1 = np.array([0, 2.0, 0]); SX = 1.5
        self.play(FadeIn(VGroup(Line(C1 + LEFT * 4, C1 + RIGHT * 4, color=DIM), Line(C1 + DOWN * 2.2, C1 + UP * 2.2, color=DIM), T("x", 26, SOFT).move_to(C1 + np.array([3.8, 0.3, 0])))), run_time=0.4)
        ut = ValueTracker(3.0)
        def dots():
            g = VGroup()
            for k, z in enumerate(bpts(ut.get_value() + 0.0j if False else ut.get_value())):
                g.add(Dot(C1 + SX * np.array([z.real, z.imag, 0]), radius=0.14, color=[C2, C2, GOLD, GOLD][k]))
            r = np.sqrt(complex(ut.get_value() - 1))
            p1 = C1 + SX * np.array([r.real, r.imag, 0]); p2 = C1 - SX * np.array([r.real, r.imag, 0])
            if np.linalg.norm(p1 - p2) > 0.05:
                g.add(Ellipse(width=max(np.linalg.norm(p1 - p2) + 0.6, 0.3), height=0.7, color=MINT, stroke_width=3).move_to(C1).rotate(np.angle(r)))
            return g
        Dd = always_redraw(dots); self.add(Dd)
        ul = always_redraw(lambda: T(("u = %.2f" % ut.get_value()).replace(".", ","), 30, INK).move_to([0, -0.8, 0]))
        self.add(ul)
        self.play(ut.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        ff = fitw(T("u → 1: hai điểm chạm nhau, chu trình co lại", 30, GOLD), 8.0).move_to([0, -2.2, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Suy biến"))
        self.hold(e)
        self.clear_stage()

        # ---------- mass ----------
        e = self.beat("mass")
        self.cap("Khối lượng monopole → 0 khi u → 1")
        ox, oy = -3.6, -0.6
        sx_ = lambda u: ox + 7.0 * (u - 1) / 3.0
        sy_ = lambda m: oy + 3.0 * m / MU[-1][1]
        self.play(FadeIn(VGroup(Line([ox, oy, 0], [ox + 7.2, oy, 0], color=DIM), Line([ox, oy, 0], [ox, oy + 3.4, 0], color=DIM))), FadeIn(T("u", 24, SOFT).move_to([ox + 7.4, oy, 0])), FadeIn(T("khối lượng", 24, SOFT).move_to([ox + 0.7, oy + 3.7, 0])), FadeIn(T("1", 22, SOFT).move_to([ox, oy - 0.35, 0])), FadeIn(T("4", 22, SOFT).move_to([ox + 7.0, oy - 0.35, 0])), run_time=0.5)
        mt = ValueTracker(4.0)
        cv = always_redraw(lambda: VMobject(color=MINT, stroke_width=5).set_points_smoothly([np.array([sx_(u), sy_(m), 0]) for u, m in MU if u >= mt.get_value() - 1e-9] or [np.array([sx_(4), sy_(MU[-1][1]), 0])] * 2))
        dt = always_redraw(lambda: Dot([sx_(mt.get_value()), sy_(mono_mass(mt.get_value())), 0], radius=0.13, color=GOLD))
        self.add(cv, dt)
        self.play(mt.animate.set_value(1.0), run_time=5.0, rate_func=linear)
        ff = fitw(T("u = 1: monopole không khối lượng", 32, GOLD), 8.0).move_to([0, -2.2, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Điểm đặc biệt"))
        self.hold(e)
        self.clear_stage()

        # ---------- monodromy ----------
        e = self.beat("monodromy")
        self.cap("Đơn đạo: M₁ · M₋₁ = M∞")
        C0 = np.array([0, 2.6, 0]); S = 1.4
        self.play(FadeIn(VGroup(Dot(C0 + RIGHT * S, radius=0.12, color=MINT), Dot(C0 + LEFT * S, radius=0.12, color=RED))), run_time=0.3)
        lt = ValueTracker(0)
        for cen, col, r in ((C0 + RIGHT * S, MINT, 0.6), (C0 + LEFT * S, RED, 0.6), (C0, GOLD, 2.4)):
            lp = Circle(radius=r, color=col, stroke_width=4).move_to(cen)
            dot = Dot(cen + RIGHT * r, radius=0.1, color=col)
            self.play(Create(lp), MoveAlongPath(dot, lp), run_time=1.6)
        def mat(M, c):
            return VGroup(T("[ %d  %d ]" % (M[0, 0], M[0, 1]), 30, c), T("[ %d  %d ]" % (M[1, 0], M[1, 1]), 30, c)).arrange(DOWN, buff=0.15)
        eq = VGroup(mat(M1, MINT), T("·", 36, INK), mat(Mm1, RED), T("=", 36, INK), mat(Minf, GOLD)).arrange(RIGHT, buff=0.3).move_to([0, -1.2, 0])
        for m in eq:
            self.play(FadeIn(m), run_time=0.45)
        self.play(Indicate(eq[4], color=WHITE), run_time=0.8)
        ff = fitw(T("vòng lớn quanh ∞ = vòng quanh 1 rồi quanh −1", 28, GOLD), 8.0).move_to([0, -3.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Kiểm tra"))
        self.hold(e)
        self.clear_stage()

        # ---------- sw ----------
        e = self.beat("sw")
        self.cap("Phương trình Seiberg–Witten")
        eqs = VGroup(T("D(A) ψ = 0", 40, GOLD), T("F⁺(A) = σ(ψ)", 40, GOLD)).arrange(DOWN, buff=0.4).move_to([0, 3.6, 0])
        self.play(FadeIn(eqs), run_time=0.8)
        show_box(self, stmt_box(eqs, "Spinor ψ, liên thông U(1)"))
        # mô phỏng: điểm nghiệm trong không gian moduli compact
        cen = np.array([0, 0.3, 0])
        blob = Ellipse(width=5.0, height=2.6, color=C2, fill_opacity=0.12, stroke_width=3).move_to(cen)
        self.play(Create(blob), run_time=0.8)
        rng = np.random.default_rng(4)
        pts = VGroup(*[Dot(cen + np.array([2.0 * np.cos(a) * r, 1.0 * np.sin(a) * r, 0]), radius=0.1, color=[MINT, RED][k % 2]) for k, (a, r) in enumerate(zip(rng.uniform(0, 2 * np.pi, 7), rng.uniform(0.2, 0.9, 7)))])
        self.play(LaggedStart(*[FadeIn(p, scale=3) for p in pts], lag_ratio=0.2), run_time=1.6)
        self.play(FadeIn(T("đếm nghiệm có dấu ⇒ bất biến SW", 28, INK).move_to([0, -1.6, 0])), run_time=0.5)
        ff = fitw(T("không gian nghiệm compact: dễ hơn Donaldson", 30, GOLD), 8.0).move_to([0, -3.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Witten 1994"))
        self.hold(e)
        self.clear_stage()

        # ---------- thom ----------
        e = self.beat("thom")
        self.cap("Giả thuyết Thom (Kronheimer–Mrowka)")
        ff = fitw(T("giống tối thiểu = (d − 1)(d − 2)/2", 34, GOLD), 8.0).move_to([0, 4.2, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Định lý"))
        for d in range(1, 7):
            y = 2.6 - 1.1 * (d - 1)
            g = G[d - 1]
            wb = max(1.2, 0.36 * g + 0.8)
            body = RoundedRectangle(width=wb, height=0.8, corner_radius=0.4, color=MINT, stroke_width=3).move_to([-0.5 + wb / 2, y, 0])
            holes = VGroup(*[Ellipse(width=0.26, height=0.14, color=GOLD, stroke_width=3).move_to([-0.5 + 0.55 + 0.36 * k, y, 0]) for k in range(g)])
            self.play(FadeIn(T("d = %d" % d, 28, INK).move_to([-3.4, y, 0])), FadeIn(T("g = %d" % g, 28, GOLD).move_to([-1.6, y, 0])), Create(body), LaggedStart(*[GrowFromCenter(h) for h in holes], lag_ratio=0.1) if g else Wait(0.01), run_time=0.9)
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("u = ±1: monopole, dyon không khối lượng", SOFT), ("hai điểm rẽ nhánh chạm nhau", MINT), ("M₁ · M₋₁ = M∞", GOLD), ("phương trình SW: công cụ tôpô 4 chiều", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for rr in grp:
            self.play(FadeIn(rr, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[3], "Seiberg–Witten"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("mặt trơn bậc 8 trong CP²", 40, GOLD, y=1.0, w=8.0), para("giống tối thiểu = ?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
