"""Reel conway-skein-slice (chương 6, bài 06_28 Piccirillo và nút Conway).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching conway_skein.py ConwaySkein
Quy tắc skein ∇(L+) − ∇(L−) = z∇(L0): ∇(Hopf) = z, ∇(ba lá) = 1 + z²; Alexander Δ(t) = ∇(t^½ − t^−½);
Fox–Milnor; nút Conway ∇ = 1; đột biến; vết 0 và s(K') = 2 (Piccirillo 2018).   Lời dẫn: vo_scripts_conway_skein.py.
"""
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_conway_skein import BEATS


def padd(p, q, s=1):
    r = dict(p)
    for k, v in q.items(): r[k] = r.get(k, 0) + s * v
    return {k: v for k, v in r.items() if v}


def pmul(p, q):
    r = {}
    for a, x in p.items():
        for b, y in q.items(): r[a + b] = r.get(a + b, 0) + x * y
    return {k: v for k, v in r.items() if v}


UNKNOT = {0: 1}; UNLINK = {}; Z = {1: 1}
HOPF = padd(UNLINK, pmul(Z, UNKNOT))
TREF = padd(UNKNOT, pmul(Z, HOPF))
assert HOPF == {1: 1} and TREF == {0: 1, 2: 1}


def alex(conway):
    # z² = t − 2 + t⁻¹ ; chỉ dùng lũy thừa chẵn của z
    out = {}
    z2 = {1: 1, 0: -2, -1: 1}
    for k, c in conway.items():
        assert k % 2 == 0
        term = {0: 1}
        for _ in range(k // 2): term = pmul(term, z2)
        out = padd(out, {e: c * v for e, v in term.items()})
    return out


assert alex(TREF) == {1: 1, 0: -1, -1: 1}
assert alex({0: 1, 2: -1}) == {1: -1, 0: 3, -1: -1}
assert abs(sum(c * (-1) ** e for e, c in alex(TREF).items())) == 3


def tref(t, s=0.45, c=np.zeros(3)):
    return c + s * np.array([np.sin(t) + 2 * np.sin(2 * t), np.cos(t) - 2 * np.cos(2 * t), 0])


class ConwaySkein(BeatScene):
    TITLE = "Nút Conway và quy tắc skein"
    VO = {n: s for _, n, s in BEATS}

    def trefoil(self, c, s=0.45, col=GOLD):
        return ParametricFunction(lambda t: tref(t, s, c), t_range=[0, 2 * np.pi], color=col, stroke_width=5)

    def hopf(self, c, r=0.5, col=MINT):
        return VGroup(Circle(radius=r, color=col, stroke_width=5).move_to(c + LEFT * r * 0.6), Circle(radius=r, color=col, stroke_width=5).move_to(c + RIGHT * r * 0.6))

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Nút Conway: 11 chỗ bắt chéo, slice hay không?")
        tt = ValueTracker(0.0)
        f = lambda t: np.array([1.6 * np.sin(2 * t) + 0.9 * np.sin(5 * t), 2.2 + 1.7 * np.cos(3 * t) + 0.5 * np.cos(4 * t), 0])
        dot = always_redraw(lambda: Dot(f(tt.get_value()), radius=0.12, color=MINT))
        trc = TracedPath(lambda: f(tt.get_value()), stroke_color=GOLD, stroke_width=5)
        self.add(trc, dot)
        self.play(tt.animate.set_value(2 * np.pi), run_time=6.0, rate_func=linear)
        self.play(FadeOut(dot), run_time=0.3)
        self.play(FadeIn(T("(minh hoạ một nút nhiều chỗ bắt chéo)", 22, SOFT).move_to([0, -0.05, 0])), run_time=0.3)
        ff = fitw(T("slice: bao một đĩa trơn trong 4 chiều", 32, GOLD), 8.0).move_to([0, -1.8, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Câu hỏi 50 năm"))
        self.hold(e)
        self.clear_stage()

        # ---------- skein ----------
        e = self.beat("skein")
        self.cap("Quy tắc skein của Conway")
        def xp(c, over=1):
            g = VGroup(Arrow(c + np.array([-0.6, -0.6, 0]), c + np.array([0.6, 0.6, 0]), buff=0, color=GOLD, stroke_width=6, max_tip_length_to_length_ratio=0.15))
            g.add(Line(c + np.array([0.6, -0.6, 0]), c + np.array([0.15, -0.15, 0]), color=GOLD, stroke_width=6), Arrow(c + np.array([-0.15, 0.15, 0]), c + np.array([-0.6, 0.6, 0]), buff=0, color=GOLD, stroke_width=6, max_tip_length_to_length_ratio=0.3))
            if over < 0: g.rotate(PI / 2, about_point=c).flip(UP, about_point=c)
            return g
        def x0(c):
            return VGroup(ArcBetweenPoints(c + np.array([-0.6, -0.6, 0]), c + np.array([-0.6, 0.6, 0]), angle=-PI / 1.6, color=MINT, stroke_width=6), ArcBetweenPoints(c + np.array([0.6, -0.6, 0]), c + np.array([0.6, 0.6, 0]), angle=PI / 1.6, color=MINT, stroke_width=6))
        cs = [np.array([-2.8, 3.2, 0]), np.array([0, 3.2, 0]), np.array([2.8, 3.2, 0])]
        pics = [xp(cs[0]), xp(cs[1], -1), x0(cs[2])]
        for p, lab, c in zip(pics, ("L₊", "L₋", "L₀"), cs):
            self.play(Create(p), FadeIn(T(lab, 28, INK).move_to(c + DOWN * 1.0)), run_time=0.8)
        ff = fitw(T("∇(L₊) − ∇(L₋) = z · ∇(L₀)", 38, GOLD), 7.6).move_to([0, 0.6, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Skein"))
        r1 = VGroup(Circle(radius=0.45, color=MINT, stroke_width=5), T("∇ = 1", 30, MINT)).arrange(RIGHT, buff=0.4).move_to([-2.0, -1.4, 0])
        r2 = VGroup(VGroup(Circle(radius=0.35, color=C2, stroke_width=5), Circle(radius=0.35, color=C2, stroke_width=5)).arrange(RIGHT, buff=0.15), T("∇ = 0", 30, C2)).arrange(RIGHT, buff=0.4).move_to([2.0, -1.4, 0])
        self.play(FadeIn(r1), run_time=0.5); self.play(FadeIn(r2), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tree ----------
        e = self.beat("tree")
        self.cap("Cây skein của nút ba lá")
        top = np.array([0, 3.6, 0])
        nT = self.trefoil(top, 0.35)
        self.play(Create(nT), FadeIn(T("ba lá", 24, GOLD).move_to(top + RIGHT * 1.6)), run_time=1.0)
        l1 = np.array([-2.2, 1.0, 0]); r1p = np.array([2.2, 1.0, 0])
        self.play(Create(Line(top + DOWN * 1.1, l1 + UP * 0.7, color=DIM)), Create(Line(top + DOWN * 1.1, r1p + UP * 0.7, color=DIM)), run_time=0.5)
        self.play(Create(Circle(radius=0.5, color=MINT, stroke_width=5).move_to(l1)), FadeIn(T("đổi: vòng tròn, ∇ = 1", 24, MINT).move_to(l1 + DOWN * 0.9)), run_time=0.8)
        self.play(Create(self.hopf(r1p)), FadeIn(T("tách: Hopf, nhân z", 24, C2).move_to(r1p + DOWN * 0.9)), run_time=0.8)
        l2 = np.array([0.9, -1.8, 0]); r2p = np.array([3.4, -1.8, 0])
        self.play(Create(Line(r1p + DOWN * 1.2, l2 + UP * 0.6, color=DIM)), Create(Line(r1p + DOWN * 1.2, r2p + UP * 0.6, color=DIM)), run_time=0.5)
        self.play(FadeIn(VGroup(Circle(radius=0.3, color=SOFT, stroke_width=4).move_to(l2 + LEFT * 0.4), Circle(radius=0.3, color=SOFT, stroke_width=4).move_to(l2 + RIGHT * 0.4))), FadeIn(T("hai vòng rời: 0", 22, SOFT).move_to(l2 + DOWN * 0.7)), run_time=0.7)
        self.play(Create(Circle(radius=0.35, color=MINT, stroke_width=4).move_to(r2p)), FadeIn(T("vòng tròn: 1", 22, MINT).move_to(r2p + DOWN * 0.7)), run_time=0.7)
        a = fitw(T("∇(Hopf) = 0 + z · 1 = z", 30, C2), 8.0).move_to([0, -3.4, 0])
        self.play(FadeIn(a), run_time=0.5)
        ff = fitw(T("∇(ba lá) = 1 + z · z = 1 + z²", 34, GOLD), 8.0).move_to([0, -4.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Kết quả"))
        self.hold(e)
        self.clear_stage()

        # ---------- alexander ----------
        e = self.beat("alexander")
        self.cap("Alexander và Fox–Milnor")
        a = fitw(T("z = t^½ − t^−½  ⇒  Δ(ba lá) = t − 1 + t⁻¹".replace("t^½", "√t").replace("t^−½", "1/√t"), 30, INK), 8.0).move_to([0, 4.0, 0])
        self.play(FadeIn(a), run_time=0.6)
        ff = fitw(T("slice ⇒ Δ(t) = f(t) · f(1/t)", 34, GOLD), 7.6).move_to([0, 2.6, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Fox–Milnor"))
        rows = [("ba lá", "Δ(−1) = 3, không là bình phương ⇒ không slice", RED), ("nút Conway", "∇ = 1, giống vòng tròn ⇒ không loại được", MINT)]
        for k, (n, t, c) in enumerate(rows):
            self.play(FadeIn(fitw(T(n + ":  " + t, 26, c), 8.2).move_to([0, 0.8 - 1.0 * k, 0])), run_time=0.7)
            self.wait(0.4)
        f2 = fitw(T("Freedman: ∇ = 1 ⇒ slice tôpô (chưa chắc trơn)", 28, GOLD), 8.0).move_to([0, -1.8, 0])
        self.play(FadeIn(f2), run_time=0.5)
        show_box(self, stmt_box(f2, "Tôpô ≠ trơn"))
        self.hold(e)
        self.clear_stage()

        # ---------- mutant ----------
        e = self.beat("mutant")
        self.cap("Đột biến: xoay một mẩu bốn đầu dây")
        cen = np.array([0, 2.0, 0])
        outer = VMobject(color=GOLD, stroke_width=5).set_points_smoothly([cen + np.array([3.0 * np.cos(a) + 0.4 * np.cos(3 * a), 1.8 * np.sin(a), 0]) for a in np.linspace(0, 2 * np.pi, 80)])
        disk = Circle(radius=0.9, color=WHITE, stroke_width=3, fill_color=BLACK, fill_opacity=1).move_to(cen + RIGHT * 1.2)
        tangle = VGroup(ArcBetweenPoints(disk.get_center() + np.array([-0.64, 0.64, 0]), disk.get_center() + np.array([0.64, -0.64, 0]), angle=-PI / 3, color=MINT, stroke_width=5), ArcBetweenPoints(disk.get_center() + np.array([-0.64, -0.64, 0]), disk.get_center() + np.array([0.3, 0.2, 0]), angle=PI / 2, color=MINT, stroke_width=5), Dot(disk.get_center() + np.array([0.2, -0.3, 0]), radius=0.08, color=RED))
        self.play(Create(outer), run_time=1.2)
        self.play(FadeIn(disk), Create(tangle), run_time=0.8)
        self.play(Rotate(tangle, PI, axis=UP, about_point=disk.get_center()), run_time=2.0)
        self.play(FadeIn(T("Kinoshita–Terasaka  →  Conway", 28, INK).move_to([0, -0.6, 0])), run_time=0.5)
        ff = fitw(T("KT slice; nhiều bất biến không phân biệt hai nút", 28, GOLD), 8.2).move_to([0, -2.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Đột biến"))
        self.hold(e)
        self.clear_stage()

        # ---------- piccirillo ----------
        e = self.beat("piccirillo")
        self.cap("Piccirillo 2018: nút sinh đôi K'")
        kc = Circle(radius=0.6, color=GOLD, stroke_width=5).move_to([-2.4, 3.6, 0]); kp = Circle(radius=0.6, color=MINT, stroke_width=5).move_to([2.4, 3.6, 0])
        self.play(Create(kc), Create(kp), FadeIn(T("Conway", 26, GOLD).move_to([-2.4, 2.7, 0])), FadeIn(T("K'", 26, MINT).move_to([2.4, 2.7, 0])), run_time=0.8)
        tr = VGroup(Ellipse(width=3.2, height=1.6, color=C2, fill_opacity=0.15, stroke_width=3), T("vết X₀", 26, C2)).move_to([0, 1.0, 0])
        self.play(GrowArrow(Arrow([-2.0, 3.0, 0], [-0.8, 1.6, 0], color=DIM)), GrowArrow(Arrow([2.0, 3.0, 0], [0.8, 1.6, 0], color=DIM)), FadeIn(tr), run_time=0.8)
        ff = fitw(T("cùng vết ⇒ cùng slice hoặc cùng không", 30, GOLD), 8.0).move_to([0, -0.5, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Bổ đề chuyển"))
        # đồng hồ đo s
        cen = np.array([0, -2.9, 0])
        arc = Arc(radius=1.4, start_angle=PI, angle=-PI, arc_center=cen, color=DIM, stroke_width=6)
        ticks = VGroup(*[T(str(v), 22, SOFT).move_to(cen + 1.75 * np.array([np.cos(PI - PI * (v + 4) / 8), np.sin(PI - PI * (v + 4) / 8), 0])) for v in (-4, -2, 0, 2, 4)])
        sv = ValueTracker(0.0)
        nd = always_redraw(lambda: Line(cen, cen + 1.3 * np.array([np.cos(PI - PI * (sv.get_value() + 4) / 8), np.sin(PI - PI * (sv.get_value() + 4) / 8), 0]), color=RED, stroke_width=6))
        self.play(Create(arc), FadeIn(ticks), run_time=0.6)
        self.add(nd)
        self.play(sv.animate.set_value(2.0), run_time=1.5)
        self.play(FadeIn(fitw(T("s(K') = 2 ≠ 0 ⇒ K' không slice ⇒ Conway không slice", 26, GOLD), 8.2).move_to([0, -4.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("skein: ∇(ba lá) = 1 + z²", SOFT), ("Fox–Milnor loại nút không slice", MINT), ("nút Conway: ∇ = 1, lọt lưới", GOLD), ("Piccirillo: cùng vết, s(K') = 2", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for rr in grp:
            self.play(FadeIn(rr, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[3], "Piccirillo"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("∇(hình số tám) = 1 − z²", 40, GOLD, y=1.0, w=8.0), para("Δ(t) = ?", 40, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
