"""Reel kauffman-bracket-trefoil (chương 6, bài 06_17 Witten: vật lý và toán).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching kauffman_trefoil.py KauffmanTrefoil
Ngoặc Kauffman của nút ba lá qua 8 trạng thái: <K> = −A⁵ − A⁻³ + A⁻⁷; đa thức Jones V = t + t³ − t⁴; ảnh gương t ↔ 1/t;
Witten–Chern–Simons.   Lời dẫn: vo_scripts_kauffman_trefoil.py.
"""
import itertools
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_kauffman_trefoil import BEATS

PD = [(1, 5, 2, 4), (3, 1, 4, 6), (5, 3, 6, 2)]


def loops(state):
    par = list(range(7))
    def f(a):
        while par[a] != a: a = par[a]
        return a
    for (i, j, k, l), s in zip(PD, state):
        if s == "A": par[f(i)] = f(j); par[f(k)] = f(l)
        else: par[f(i)] = f(l); par[f(j)] = f(k)
    return len({f(a) for a in range(1, 7)})


def pmul(p, q):
    r = {}
    for a, x in p.items():
        for b, y in q.items():
            r[a + b] = r.get(a + b, 0) + x * y
    return {k: v for k, v in r.items() if v}


def padd(p, q):
    r = dict(p)
    for k, v in q.items(): r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}


D = {2: -1, -2: -1}
STATES = ["".join(s) for s in itertools.product("AB", repeat=3)]
LOOPS = {s: loops(s) for s in STATES}
TERMS = {}
BR = {}
for s in STATES:
    t = {s.count("A") - s.count("B"): 1}
    for _ in range(LOOPS[s] - 1): t = pmul(t, D)
    TERMS[s] = t; BR = padd(BR, t)
assert BR == {5: -1, -3: -1, -7: 1}
# V(t) = (−A³)^(−w) <K>, w = 3, A = t^(−1/4)
VA = pmul({-9: -1}, BR)
V = {-k // 4: c for k, c in VA.items()}
assert all(k % 4 == 0 for k in VA) and V == {1: 1, 3: 1, 4: -1}
assert pmul({3: -1}, {0: 1}) == {3: -1}  # câu đố: vòng một chỗ xoắn → −A³ (hoặc −A⁻³)
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def pstr(p, var="A", asc=False):
    out = ""
    for k in sorted(p, reverse=not asc):
        c = p[k]
        sgn = " − " if c < 0 else (" + " if out else "")
        if c < 0 and not out: sgn = "−"
        mag = "" if abs(c) == 1 and k != 0 else str(abs(c))
        mon = "" if k == 0 else var + ("" if k == 1 else str(k).translate(SUP))
        out += sgn + mag + mon
    return out or "0"


def tref(t, s=1.05):
    return np.array([s * (np.sin(t) + 2 * np.sin(2 * t)), 1.9 + s * (np.cos(t) - 2 * np.cos(2 * t)), 0])


def crossings():
    ts = np.linspace(0, 2 * np.pi, 1500, endpoint=False)
    P = np.array([tref(t) for t in ts])
    found = []
    for i in range(len(ts)):
        d = np.linalg.norm(P - P[i], axis=1)
        idx = np.argsort(d)
        for j in idx[1:40]:
            if abs(i - j) > 100 and abs(i - j) < 1400 and d[j] < 0.02:
                a, b = sorted((ts[i], ts[j]))
                if not any(abs(a - x) < 0.1 and abs(b - y) < 0.1 for x, y in found):
                    found.append((a, b))
                break
    return found


CR = crossings()
assert len(CR) == 3


class KauffmanTrefoil(BeatScene):
    TITLE = "Ngoặc Kauffman của nút ba lá"
    VO = {n: s for _, n, s in BEATS}

    def knot(self, col=GOLD, mirror=False):
        g = VGroup(ParametricFunction(tref, t_range=[0, 2 * np.pi], color=col, stroke_width=8))
        for k, (a, b) in enumerate(CR):
            over = b if (k % 2 == 0) != mirror else a
            g.add(ParametricFunction(tref, t_range=[over - 0.12, over + 0.12], color=BLACK, stroke_width=26))
            g.add(ParametricFunction(tref, t_range=[over - 0.14, over + 0.14], color=col, stroke_width=8))
        return g

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Nút ba lá: 3 chỗ bắt chéo")
        K = self.knot()
        tt = ValueTracker(0.0)
        dot = always_redraw(lambda: Dot(tref(tt.get_value()), radius=0.14, color=MINT).set_glow_factor(1.0) if hasattr(Dot, "set_glow_factor") else Dot(tref(tt.get_value()), radius=0.14, color=MINT))
        tr = TracedPath(lambda: tref(tt.get_value()), stroke_color=MINT, stroke_width=6, dissipating_time=0.8)
        self.add(tr, dot)
        self.play(tt.animate.set_value(2 * np.pi), run_time=4.0, rate_func=linear)
        self.play(FadeIn(K), FadeOut(dot), run_time=0.8)
        self.remove(tr)
        rings = VGroup(*[Circle(radius=0.35, color=RED, stroke_width=4).move_to(tref(a)) for a, b in CR])
        self.play(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.3), run_time=1.5)
        ff = fitw(T("có gỡ thành vòng tròn được không?", 32, GOLD), 8.0).move_to([0, -2.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Câu hỏi"))
        self.hold(e)
        self.clear_stage()

        # ---------- crossing ----------
        e = self.beat("crossing")
        self.cap("Tách mỗi chỗ bắt chéo theo hai cách")
        def xpic(c):
            return VGroup(Line([-0.6, -0.6, 0], [0.6, 0.6, 0], color=GOLD, stroke_width=7), Line([-0.6, 0.6, 0], [-0.12, 0.12, 0], color=GOLD, stroke_width=7), Line([0.12, -0.12, 0], [0.6, -0.6, 0], color=GOLD, stroke_width=7)).move_to(c)
        def apic(c):
            return VGroup(ArcBetweenPoints([-0.6, 0.6, 0], [-0.6, -0.6, 0], angle=PI / 1.6, color=MINT, stroke_width=7), ArcBetweenPoints([0.6, -0.6, 0], [0.6, 0.6, 0], angle=PI / 1.6, color=MINT, stroke_width=7)).move_to(c)
        def bpic(c):
            return VGroup(ArcBetweenPoints([0.6, 0.6, 0], [-0.6, 0.6, 0], angle=PI / 1.6, color=C2, stroke_width=7), ArcBetweenPoints([-0.6, -0.6, 0], [0.6, -0.6, 0], angle=PI / 1.6, color=C2, stroke_width=7)).move_to(c)
        X0 = xpic([0, 3.4, 0]); self.play(Create(X0), run_time=0.8)
        A0 = apic([-2.2, 1.2, 0]); B0 = bpic([2.2, 1.2, 0])
        self.play(TransformFromCopy(X0, A0), run_time=1.2)
        self.play(FadeIn(T("cách A", 28, MINT).move_to([-2.2, 0.0, 0])), run_time=0.3)
        self.play(TransformFromCopy(X0, B0), run_time=1.2)
        self.play(FadeIn(T("cách B", 28, C2).move_to([2.2, 0.0, 0])), run_time=0.3)
        r1 = fitw(T("⟨ ✕ ⟩ = A · ⟨ cách A ⟩ + A⁻¹ · ⟨ cách B ⟩", 32, GOLD), 8.0).move_to([0, -1.6, 0])
        self.play(FadeIn(r1), run_time=0.6)
        show_box(self, stmt_box(r1, "Quy tắc tách"))
        r2 = fitw(T("thêm một vòng rời: nhân d = −A² − A⁻²", 30, MINT), 8.0).move_to([0, -3.4, 0])
        self.play(FadeIn(r2), run_time=0.6)
        show_box(self, stmt_box(r2, "Quy tắc vòng"))
        self.hold(e)
        self.clear_stage()

        # ---------- states ----------
        e = self.beat("states")
        self.cap("2³ = 8 trạng thái")
        cards = VGroup()
        for k, s in enumerate(STATES):
            x = -2.2 if k % 2 == 0 else 2.2; y = 4.0 - 1.45 * (k // 2)
            box = RoundedRectangle(width=4.0, height=1.2, corner_radius=0.15, color=SOFT, stroke_width=2).move_to([x, y, 0])
            lab = T(s, 30, INK).move_to([x - 1.2, y, 0])
            cs = VGroup(*[Circle(radius=0.22, color=[MINT, GOLD, RED][j], stroke_width=4) for j in range(LOOPS[s])]).arrange(RIGHT, buff=0.15).move_to([x + 0.9, y, 0])
            cards.add(VGroup(box, lab, cs))
        for c in cards:
            self.play(FadeIn(c[0]), FadeIn(c[1]), run_time=0.35)
            self.play(LaggedStart(*[GrowFromCenter(o) for o in c[2]], lag_ratio=0.3), run_time=0.6)
        ff = fitw(T("AAA: 2 vòng    BBB: 3 vòng", 30, GOLD), 8.0).move_to([0, -2.2, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Đếm vòng"))
        self.hold(e)
        self.clear_stage()

        # ---------- sum ----------
        e = self.beat("sum")
        self.cap("Cộng có trọng số")
        ff = fitw(T("a chữ A, b chữ B, ℓ vòng  →  Aᵃ⁻ᵇ · dˡ⁻¹", 30, GOLD), 8.0).move_to([0, 4.2, 0])
        self.play(FadeIn(ff), run_time=0.6)
        acc = {}
        rows = VGroup()
        tot = T("tổng: 0", 30, MINT).move_to([0, -3.2, 0]); self.add(tot)
        for k, s in enumerate(STATES):
            y = 3.0 - 0.62 * k
            r = fitw(T("%s:  %s" % (s, pstr(TERMS[s])), 26, INK), 8.0).move_to([0, y, 0])
            acc = padd(acc, TERMS[s])
            nt = fitw(T("tổng: " + pstr(acc), 30, MINT), 8.2).move_to([0, -3.2, 0])
            self.play(FadeIn(r, shift=0.2 * RIGHT), ReplacementTransform(tot, nt), run_time=0.7)
            tot = nt
            self.wait(0.3)
        fin = fitw(T("⟨ ba lá ⟩ = " + pstr(BR), 36, GOLD), 8.0).move_to([0, -4.6, 0])
        self.play(FadeIn(fin), run_time=0.6)
        show_box(self, stmt_box(fin, "Ngoặc Kauffman"))
        self.hold(e)
        self.clear_stage()

        # ---------- jones ----------
        e = self.beat("jones")
        self.cap("Đa thức Jones")
        a = fitw(T("V(t) = (−A³)⁻ʷ ⟨K⟩,   A⁴ = t⁻¹,   w = 3", 30, INK), 8.0).move_to([0, 4.0, 0])
        self.play(FadeIn(a), run_time=0.6)
        K = self.knot().scale(0.6).move_to([-2.2, 1.4, 0]); U = Circle(radius=1.0, color=MINT, stroke_width=8).move_to([2.2, 1.4, 0])
        self.play(Create(K), Create(U), run_time=1.6)
        vk = fitw(T("V = " + pstr(V, "t", True), 32, GOLD), 4.2).move_to([-2.2, -0.6, 0])
        vu = T("V = 1", 32, MINT).move_to([2.2, -0.6, 0])
        self.play(FadeIn(vk), FadeIn(vu), run_time=0.6)
        self.play(FadeIn(T("≠", 60, RED).move_to([0, -0.6, 0])), run_time=0.4)
        ff = fitw(T("nút ba lá không gỡ được thành vòng tròn", 30, GOLD), 8.0).move_to([0, -2.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Kết luận"))
        self.hold(e)
        self.clear_stage()

        # ---------- mirror ----------
        e = self.beat("mirror")
        self.cap("Ảnh gương: t ↔ 1/t")
        K1 = self.knot(GOLD).scale(0.7).move_to([-2.2, 2.0, 0])
        self.play(Create(K1), run_time=1.0)
        K2 = self.knot(C2, mirror=True).scale(0.7).move_to([-2.2, 2.0, 0])
        mirror_line = DashedLine([0, 4.3, 0], [0, -0.3, 0], color=SOFT)
        self.play(Create(mirror_line), run_time=0.4)
        self.play(K2.animate.move_to([2.2, 2.0, 0]), run_time=1.6)
        Vm = {-k: c for k, c in V.items()}
        self.play(FadeIn(fitw(T(pstr(V, "t", True), 30, GOLD), 4.0).move_to([-2.2, -0.8, 0])), FadeIn(fitw(T(pstr(Vm, "t"), 30, C2), 4.0).move_to([2.2, -0.8, 0])), run_time=0.6)
        ff = fitw(T("ba lá trái ≠ ba lá phải", 34, GOLD), 8.0).move_to([0, -2.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Tính không đối xứng gương"))
        self.hold(e)
        self.clear_stage()

        # ---------- witten ----------
        e = self.beat("witten")
        self.cap("Witten 1989: Chern–Simons")
        K = self.knot(GOLD).scale(0.75).move_to([0, 2.2, 0])
        self.play(FadeIn(K), run_time=0.6)
        field = VGroup(*[Arrow([x, y, 0], [x + 0.35 * np.cos(x * 1.3 + y), y + 0.35 * np.sin(x - y * 1.1), 0], buff=0, color=C3, stroke_width=2, max_tip_length_to_length_ratio=0.3).set_opacity(0.5) for x in np.arange(-4, 4.1, 0.8) for y in np.arange(-0.4, 4.8, 0.8)])
        self.play(FadeIn(field), run_time=1.0)
        self.play(*[Rotate(a, PI / 2, about_point=a.get_start()) for a in field], run_time=2.5)
        ff = fitw(T("⟨ vòng Wilson dọc nút ⟩ = đa thức Jones", 32, GOLD), 8.0).move_to([0, -1.6, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Witten"))
        self.play(FadeIn(fitw(T("không phụ thuộc metric ⇒ bất biến tôpô", 28, MINT), 8.2).move_to([0, -3.2, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("tách A/B ở mỗi chỗ bắt chéo", SOFT), ("8 trạng thái, đếm số vòng", MINT), ("V(ba lá) = " + pstr(V, "t", True), GOLD), ("khác vòng tròn, khác ảnh gương", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[2], "Đa thức Jones"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("vòng tròn có một chỗ xoắn", 38, GOLD, y=1.0, w=8.0), para("ngoặc Kauffman = ?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
