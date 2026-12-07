"""Reel sat-to-3color-gadget (chương 9, bài 09_04 Cook–Karp).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching sat_to_3color.py SatTo3Color
Quy dẫn 3SAT → 3-tô màu: tam giác bảng màu, cặp biến, cổng OR bằng tam giác; mệnh đề (x1 ∨ ¬x2 ∨ x3)
tô được iff thỏa (kiểm tra vét cạn cả 8 phép gán).   Lời dẫn: vo_scripts_sat_to_3color.py.
"""
import itertools
from math import pi
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_sat_to_3color import BEATS

Tc, Fc, Bc = 0, 1, 2
# K4 không 3-tô được, tam giác thì được
k4 = list(itertools.combinations(range(4), 2))
assert not any(all(c[a] != c[b] for a, b in k4) for c in itertools.product(range(3), repeat=4))
# cổng OR: p–a, q–b, p–q–r tam giác; mọi tô hợp lệ: a=b=F ⇒ r=F; ngược lại r có thể = T
def or_outs(a, b):
    outs = set()
    for p, q, r in itertools.product(range(3), repeat=3):
        if p != a and q != b and len({p, q, r}) == 3 and p != Bc and q != Bc or False:
            pass
    for p, q, r in itertools.product(range(3), repeat=3):
        if p != a and q != b and len({p, q, r}) == 3:
            outs.add(r)
    return outs
assert Tc not in or_outs(Fc, Fc) and Tc in or_outs(Tc, Fc) and Tc in or_outs(Fc, Tc) and Tc in or_outs(Tc, Tc)
GN = ["p", "q", "r", "s", "t", "u"]
GE = [("p", "a"), ("q", "b"), ("p", "q"), ("q", "r"), ("p", "r"), ("s", "r"), ("t", "c"), ("s", "t"), ("t", "u"), ("s", "u"), ("u", "F"), ("u", "B")]


def gadget(a, b, c):
    fix = {"a": a, "b": b, "c": c, "T": Tc, "F": Fc, "B": Bc}
    for cols in itertools.product(range(3), repeat=6):
        col = dict(fix); col.update(zip(GN, cols))
        if all(col[x] != col[y] for x, y in GE):
            return col
    return None


ASG = list(itertools.product([True, False], repeat=3))
RES = {}
for x1, x2, x3 in ASG:
    lit = lambda v: Tc if v else Fc
    g = gadget(lit(x1), lit(not x2), lit(x3))
    RES[(x1, x2, x3)] = g
    assert (g is not None) == (x1 or (not x2) or x3)
assert sum(1 for v in RES.values() if v is None) == 1
assert 3 + 2 * 10 + 6 * 20 == 143

COL = {Tc: MINT, Fc: RED, Bc: C1}
POS = {"B": (0, 4.8), "T": (-1.5, 3.7), "F": (1.5, 3.7),
       "x1": (-3.7, 1.8), "n1": (-2.5, 1.8), "x2": (-0.6, 1.8), "n2": (0.6, 1.8), "x3": (2.5, 1.8), "n3": (3.7, 1.8),
       "p": (-3.1, 0.0), "q": (-1.0, 0.0), "r": (-2.05, -1.2), "s": (-1.0, -2.5), "t": (1.6, -2.5), "u": (0.3, -3.7)}
LBL = {"B": "Nền", "T": "Đúng", "F": "Sai", "x1": "x₁", "n1": "¬x₁", "x2": "x₂", "n2": "¬x₂", "x3": "x₃", "n3": "¬x₃",
       "p": "", "q": "", "r": "", "s": "", "t": "", "u": "ra"}
ALIAS = {"a": "x1", "b": "n2", "c": "x3"}


class SatTo3Color(BeatScene):
    TITLE = "3SAT → tô 3 màu: quy dẫn của Karp"
    VO = {n: s for _, n, s in BEATS}

    def P(self, k):
        x, y = POS[k]; return np.array([x, y, 0])

    def node(self, k, col=SOFT):
        d = Circle(radius=0.3, stroke_color=INK, stroke_width=3, fill_color=col, fill_opacity=0.9 if col != SOFT else 0.15).move_to(self.P(k))
        lb = T(LBL[k], 22, INK)
        lb.move_to(self.P(k) + (0.62 * UP if k in ("B",) else 0.6 * DOWN if k.startswith(("x", "n")) else 0.0 * UP))
        if k == "u":
            lb.move_to(self.P(k) + 0.6 * DOWN)
        if k in ("T", "F"):
            lb.move_to(self.P(k) + (0.9 * LEFT if k == "T" else 0.8 * RIGHT))
        return VGroup(d, lb)

    def edge(self, a, b, col=DIM, arc=0.0):
        a = ALIAS.get(a, a); b = ALIAS.get(b, b)
        if arc:
            return ArcBetweenPoints(self.P(a), self.P(b), angle=arc, color=col, stroke_width=3)
        return Line(self.P(a), self.P(b), color=col, stroke_width=3, buff=0.3)

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Tô 3 màu: hai đỉnh kề phải khác màu")
        tri = [np.array([-2.6 + 1.1 * np.cos(a), 2.6 + 1.1 * np.sin(a), 0]) for a in (pi / 2, pi / 2 + 2 * pi / 3, pi / 2 + 4 * pi / 3)]
        te = VGroup(*[Line(tri[i], tri[j], color=DIM, stroke_width=3) for i, j in ((0, 1), (1, 2), (0, 2))])
        td = VGroup(*[Circle(radius=0.3, stroke_color=INK, fill_color=c, fill_opacity=0.9).move_to(p) for p, c in zip(tri, (MINT, RED, C1))])
        self.play(Create(te), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(d, scale=1.5) for d in td], lag_ratio=0.4), run_time=1.2)
        self.play(FadeIn(T("tô được ✓", 28, MINT).move_to([-2.6, 0.8, 0])), run_time=0.4)
        k4p = [np.array([2.6 + x, 2.6 + y, 0]) for x, y in ((-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0))]
        ke = VGroup(*[Line(k4p[i], k4p[j], color=DIM, stroke_width=3) for i, j in k4])
        kd = [Circle(radius=0.3, stroke_color=INK, fill_color=SOFT, fill_opacity=0.15).move_to(p) for p in k4p]
        self.play(Create(ke), *[FadeIn(d) for d in kd], run_time=0.8)
        for d, c in zip(kd[:3], (MINT, RED, C1)):
            self.play(d.animate.set_fill(c, opacity=0.9), run_time=0.4)
        for c in (MINT, RED, C1):
            self.play(kd[3].animate.set_fill(c, opacity=0.9), run_time=0.35)
            self.play(Flash(kd[3], color=RED, line_length=0.25), run_time=0.35)
        self.play(kd[3].animate.set_fill(BLACK, opacity=0.5).set_stroke(RED, 5), FadeIn(T("hết màu ✗", 28, RED).move_to([2.6, 0.8, 0])), run_time=0.5)
        ff = fitw(T("Karp 1972: tô 3 màu khó ngang SAT", 34, GOLD), 8.0).move_to([0, -1.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Mục tiêu"))
        self.hold(e)
        self.clear_stage()

        # ---------- palette ----------
        e = self.beat("palette")
        self.cap("Bảng màu và các cặp biến")
        nodes = {}
        pe = VGroup(self.edge("B", "T"), self.edge("B", "F"), self.edge("T", "F"))
        self.play(Create(pe), run_time=0.6)
        for k, c in (("T", Tc), ("F", Fc), ("B", Bc)):
            nodes[k] = self.node(k, COL[c]); self.play(FadeIn(nodes[k], scale=1.4), run_time=0.4)
        ve = VGroup()
        for i in (1, 2, 3):
            ve.add(self.edge("x%d" % i, "n%d" % i), self.edge("x%d" % i, "B"), self.edge("n%d" % i, "B"))
        self.play(Create(ve), run_time=1.2)
        for i in (1, 2, 3):
            for k in ("x%d" % i, "n%d" % i):
                nodes[k] = self.node(k); self.add(nodes[k])
        self.play(*[FadeIn(nodes[k]) for k in nodes if k[0] in "xn"], run_time=0.6)
        for i, v in zip((1, 2, 3), (True, False, True)):
            self.play(nodes["x%d" % i][0].animate.set_fill(COL[Tc if v else Fc], opacity=0.9), nodes["n%d" % i][0].animate.set_fill(COL[Fc if v else Tc], opacity=0.9), run_time=0.6)
        ff = fitw(T("mỗi cặp: một Đúng, một Sai = một phép gán", 30, GOLD), 8.2).move_to([0, -1.2, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Cặp biến"))
        self.hold(e)
        self.clear_stage(keep=(pe, ve, *nodes.values()))
        self.nodes, self.pe, self.ve = nodes, pe, ve

        # ---------- OR gate ----------
        e = self.beat("orgate")
        self.cap("Cổng HOẶC bằng một tam giác")
        self.play(*[n.animate.set_opacity(0.06) for n in nodes.values()], pe.animate.set_opacity(0.06), ve.animate.set_opacity(0.06), run_time=0.5)
        ox, oy = 0.0, -1.0
        gp = {"a": (-2.4, 1.2), "b": (2.4, 1.2), "p": (-1.2, 0.0), "q": (1.2, 0.0), "r": (0.0, -1.4)}
        GP = {k: np.array([ox + x, oy + y, 0]) for k, (x, y) in gp.items()}
        ge = VGroup(*[Line(GP[x], GP[y], color=INK, stroke_width=3, buff=0.3) for x, y in (("p", "a"), ("q", "b"), ("p", "q"), ("q", "r"), ("p", "r"))])
        gd = {k: Circle(radius=0.3, stroke_color=INK, fill_color=SOFT, fill_opacity=0.15).move_to(GP[k]) for k in gp}
        gl = VGroup(T("a", 26, INK).next_to(gd["a"], UP, 0.15), T("b", 26, INK).next_to(gd["b"], UP, 0.15), T("ra", 26, GOLD).next_to(gd["r"], DOWN, 0.15))
        self.play(Create(ge), *[FadeIn(d) for d in gd.values()], FadeIn(gl), run_time=1.0)
        rt = T("", 28, INK).move_to([0, -4.2, 0]); self.add(rt)
        for a, b in ((Fc, Fc), (Tc, Fc), (Fc, Tc), (Tc, Tc)):
            sol = None
            for p, q, r in itertools.product((Tc, Bc, Fc), repeat=3):
                if p != a and q != b and len({p, q, r}) == 3 and (r == Tc or (a, b) == (Fc, Fc)):
                    sol = (p, q, r); break
            anims = [gd["a"].animate.set_fill(COL[a], opacity=0.9), gd["b"].animate.set_fill(COL[b], opacity=0.9),
                     gd["p"].animate.set_fill(COL[sol[0]], opacity=0.9), gd["q"].animate.set_fill(COL[sol[1]], opacity=0.9), gd["r"].animate.set_fill(COL[sol[2]], opacity=0.9)]
            nm = {Tc: "Đúng", Fc: "Sai"}
            nt = fitw(T("a = %s, b = %s  ⇒  ra = %s" % (nm[a], nm[b], "Sai (bị ép)" if sol[2] == Fc else "Đúng được"), 30, MINT if sol[2] == Tc else RED), 8.2).move_to([0, -4.2, 0])
            self.play(*anims, Transform(rt, nt), run_time=0.9)
            self.wait(1.2)
        ff = fitw(T("ra = a HOẶC b", 40, GOLD), 6.0).move_to([0, -5.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Cổng HOẶC"))
        self.hold(e)
        self.clear_stage(keep=(pe, ve, *nodes.values()))

        # ---------- full ----------
        e = self.beat("full")
        self.cap("Mệnh đề (x₁ ∨ ¬x₂ ∨ x₃): thử cả 8 phép gán")
        self.play(*[n.animate.set_opacity(1) for n in nodes.values()], pe.animate.set_opacity(1), ve.animate.set_opacity(1), run_time=0.4)
        for k in nodes:
            if k[0] in "xn":
                nodes[k][0].set_fill(SOFT, opacity=0.15)
        ce = VGroup(*[self.edge(x, y, INK, arc=(-1.2 if (x, y) == ("u", "F") else (-1.0 if (x, y) == ("u", "B") else 0))) for x, y in GE])
        for k in GN:
            nodes[k] = self.node(k)
        self.play(Create(ce), *[FadeIn(nodes[k]) for k in GN], run_time=1.6)
        st = T("", 28, INK).move_to([0, -5.2, 0]); self.add(st)
        for x1, x2, x3 in ASG:
            g = RES[(x1, x2, x3)]
            vals = {"x1": x1, "x2": x2, "x3": x3}
            anims = []
            for i in (1, 2, 3):
                v = vals["x%d" % i]
                anims += [nodes["x%d" % i][0].animate.set_fill(COL[Tc if v else Fc], opacity=0.9), nodes["n%d" % i][0].animate.set_fill(COL[Fc if v else Tc], opacity=0.9)]
            if g is not None:
                anims += [nodes[k][0].animate.set_fill(COL[g[k]], opacity=0.9).set_stroke(INK, 3) for k in GN]
                txt, col = "x = (%s)  ⇒  tô được ✓" % ", ".join("Đ" if v else "S" for v in (x1, x2, x3)), MINT
            else:
                # vẫn tô cổng 1 & 2 theo ép buộc: đầu ra phải Sai nhưng kề Sai
                anims += [nodes[k][0].animate.set_fill(BLACK, opacity=0.5) for k in GN]
                anims.append(nodes["u"][0].animate.set_fill(RED, opacity=0.9).set_stroke(RED, 7))
                txt, col = "x = (%s)  ⇒  ra bị ép Sai, nhưng kề Sai ✗" % ", ".join("Đ" if v else "S" for v in (x1, x2, x3)), RED
            self.play(*anims, Transform(st, fitw(T(txt, 28, col), 8.4).move_to([0, -5.2, 0])), run_time=0.8)
            if g is None:
                self.play(Flash(nodes["u"][0], color=RED, line_length=0.35), run_time=0.6)
            self.wait(1.0)
        self.hold(e)
        self.clear_stage()

        # ---------- theorem ----------
        e = self.beat("theorem")
        self.cap("Thỏa được ⇔ tô được 3 màu")
        ff = fitw(T("công thức thỏa được  ⇔  đồ thị tô được 3 màu", 32, GOLD), 8.0).move_to([0, 3.6, 0])
        self.play(FadeIn(ff), run_time=0.7)
        show_box(self, stmt_box(ff, "Quy dẫn"))
        self.play(FadeIn(fitw(T("số đỉnh = 3 + 2n + 6m  (đa thức)", 34, MINT), 8.0).move_to([0, 1.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("thuật toán nhanh cho 3 màu ⇒ thuật toán nhanh cho SAT", 28, INK), 8.2).move_to([0, 0.2, 0])), run_time=0.6)
        f2 = fitw(T("tô 3 màu là NP-đầy đủ", 40, GOLD), 7.4).move_to([0, -1.6, 0])
        self.play(FadeIn(f2), run_time=0.5)
        show_box(self, stmt_box(f2, "Định lý"))
        self.hold(e)
        self.clear_stage()

        # ---------- karp ----------
        e = self.beat("karp")
        self.cap("Cây quy dẫn của Karp")
        kp = {"SAT": (0, 4.2), "3SAT": (0, 2.6), "3 màu": (-3.0, 0.8), "Clique": (0, 0.8), "Tổng tập con": (2.9, 0.8), "Phủ đỉnh": (0.8, -0.9), "Hamilton": (-2.8, -0.9)}
        kc = {"SAT": GOLD, "3SAT": GOLD, "3 màu": MINT, "Clique": C2, "Tổng tập con": C5, "Phủ đỉnh": C2, "Hamilton": C3}
        kn = {k: VGroup(RoundedRectangle(width=max(2.0, 0.17 * len(k) + 1.0), height=0.8, corner_radius=0.2, stroke_color=kc[k], fill_color=kc[k], fill_opacity=0.2), T(k, 26, INK)).move_to([x, y, 0]) for k, (x, y) in kp.items()}
        for k in kn:
            kn[k][1].move_to(kn[k][0])
        self.play(FadeIn(kn["SAT"]), run_time=0.5)
        for a, b in (("SAT", "3SAT"), ("3SAT", "3 màu"), ("3SAT", "Clique"), ("3SAT", "Tổng tập con"), ("Clique", "Phủ đỉnh"), ("Phủ đỉnh", "Hamilton")):
            ar = Arrow(kn[a].get_center(), kn[b].get_center(), buff=0.5, color=SOFT, stroke_width=4)
            self.play(GrowArrow(ar), FadeIn(kn[b]), run_time=0.7)
        self.play(FadeIn(fitw(T("Cook–Levin: SAT là NP-đầy đủ", 30, GOLD), 8.2).move_to([0, -2.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("Karp: 21 bài, cùng khó như nhau", 32, MINT), 8.2).move_to([0, -3.8, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("tam giác bảng màu: Đúng, Sai, Nền", SOFT), ("cặp đỉnh biến = phép gán", MINT), ("cổng HOẶC = tam giác", C2), ("thỏa được ⇔ tô được 3 màu", GOLD)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[3], "Quy dẫn"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("10 biến, 20 mệnh đề", 40, GOLD, y=1.0, w=8.0), para("đồ thị có bao nhiêu đỉnh?", 38, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
