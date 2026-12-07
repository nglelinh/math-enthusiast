"""Reel sphere-holonomy-curvature (chương 6, bài 06_19 Hình học gauge và Yang–Mills).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching sphere_holonomy.py SphereHolonomy
Vận chuyển song song trên mặt cầu: tam giác một phần tám → lệch π/2; vĩ tuyến góc cực θ → 2π(1 − cos θ);
Aharonov–Bohm; phép quay không giao hoán (Yang–Mills).   Lời dẫn: vo_scripts_sphere_holonomy.py.
"""
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_sphere_holonomy import BEATS


def transport(path, v):
    vs = [v]
    for p in path[1:]:
        v = v - np.dot(v, p) * p
        v = v / np.linalg.norm(v)
        vs.append(v)
    return vs


def gc(a, b, n):
    om = np.arccos(np.clip(np.dot(a, b), -1, 1))
    return [(np.sin((1 - s) * om) * a + np.sin(s * om) * b) / np.sin(om) for s in np.linspace(0, 1, n)]


N_, E1, E2 = np.array([0, 0, 1.0]), np.array([1.0, 0, 0]), np.array([0, 1.0, 0])
PATH = gc(N_, E1, 1500) + gc(E1, E2, 1500)[1:] + gc(E2, N_, 1500)[1:]
VS = transport(PATH, np.array([1.0, 0, 0]))
assert np.linalg.norm(VS[-1] - np.array([0, 1.0, 0])) < 1e-2


def lat_path(th, n=4000):
    return [np.array([np.sin(th) * np.cos(f), np.sin(th) * np.sin(f), np.cos(th)]) for f in np.linspace(0, 2 * np.pi, n)]


def lat_hol(th):
    P = lat_path(th)
    e_th = np.array([np.cos(th), 0, -np.sin(th)])
    v = transport(P, e_th)[-1]
    e_ph = np.array([0, 1.0, 0])
    return np.arctan2(np.dot(v, e_ph), np.dot(v, e_th)) % (2 * np.pi)


for th in (0.5, 1.0, np.pi / 3):
    a = lat_hol(th); b = (2 * np.pi * (1 - np.cos(th))) % (2 * np.pi)
    assert min(abs(a - b), 2 * np.pi - abs(a - b)) < 1e-2, (th, a, b)
PZ = np.degrees(2 * np.pi * (1 - np.cos(np.pi / 6)))
assert abs(PZ - 48.2) < 0.1


def Rx(a):
    return np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])


def Ry(a):
    return np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])


assert not np.allclose(Ry(np.pi / 2) @ Rx(np.pi / 2), Rx(np.pi / 2) @ Ry(np.pi / 2))
BETA, ALPHA = -3 * np.pi / 4, 0.5
RZ = np.array([[np.cos(BETA), -np.sin(BETA), 0], [np.sin(BETA), np.cos(BETA), 0], [0, 0, 1]])
DV = np.array([0, -np.cos(ALPHA), np.sin(ALPHA)]); UV = np.array([0, np.sin(ALPHA), np.cos(ALPHA)])
SR, SC = 2.7, np.array([0, 1.4, 0])


def proj(v, c=SC, r=SR):
    w = RZ @ v
    return c + r * np.array([w[0], np.dot(w, UV), 0])


def depth(v):
    return np.dot(RZ @ v, DV)


class SphereHolonomy(BeatScene):
    TITLE = "Vận chuyển song song và độ cong"
    VO = {n: s for _, n, s in BEATS}

    def sphere(self, c=SC, r=SR):
        g = VGroup(Circle(radius=r, color=C2, stroke_width=3).move_to(c), Circle(radius=r, stroke_width=0, fill_color=C1, fill_opacity=0.1).move_to(c))
        for th in np.linspace(np.pi / 6, 5 * np.pi / 6, 5):
            P = lat_path(th, 120)
            for k in range(len(P) - 1):
                if depth(P[k]) > 0:
                    g.add(Line(proj(P[k], c, r), proj(P[k + 1], c, r), color=DIM, stroke_width=1.5))
        for f in np.linspace(0, np.pi, 6, endpoint=False):
            P = [np.array([np.sin(t) * np.cos(f), np.sin(t) * np.sin(f), np.cos(t)]) for t in np.linspace(0, 2 * np.pi, 160)]
            for k in range(len(P) - 1):
                if depth(P[k]) > 0:
                    g.add(Line(proj(P[k], c, r), proj(P[k + 1], c, r), color=DIM, stroke_width=1.5))
        return g

    def arrow_at(self, p, v, col=GOLD, L=0.32):
        return Arrow(proj(p), proj(p + L * v), buff=0, color=col, stroke_width=6, max_tip_length_to_length_ratio=0.35)

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Đi một vòng, không xoay mũi tên")
        S = self.sphere(); self.play(FadeIn(S), run_time=0.8)
        it = ValueTracker(0)
        idx = lambda: int(np.clip(it.get_value(), 0, len(PATH) - 1))
        tr = always_redraw(lambda: VMobject(color=MINT, stroke_width=5).set_points_as_corners([proj(p) for p in PATH[:idx() + 1:15]] + [proj(PATH[idx()])]))
        ar = always_redraw(lambda: self.arrow_at(PATH[idx()], VS[idx()]))
        a0 = self.arrow_at(PATH[0], VS[0], col=SOFT)
        self.add(a0, tr, ar)
        for k in (1, 2, 3):
            self.play(it.animate.set_value(1499 * k), run_time=3.0, rate_func=smooth)
            self.wait(0.3)
        ff = fitw(T("về chỗ cũ: mũi tên lệch 90°", 32, GOLD), 8.0).move_to([0, -2.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Holonomy"))
        self.hold(e)
        self.clear_stage()

        # ---------- transport ----------
        e = self.beat("transport")
        self.cap("Vận chuyển song song: phẳng và cong")
        sq = [np.array([-3.4, 2.0, 0]), np.array([-0.6, 2.0, 0]), np.array([-0.6, 4.4, 0]), np.array([-3.4, 4.4, 0]), np.array([-3.4, 2.0, 0])]
        self.play(Create(VMobject(color=MINT, stroke_width=4).set_points_as_corners(sq)), run_time=0.8)
        st = ValueTracker(0.0)
        def pos_flat():
            s = st.get_value() * 4; k = min(int(s), 3); f = s - k
            return sq[k] * (1 - f) + sq[k + 1] * f
        fa = always_redraw(lambda: Arrow(pos_flat(), pos_flat() + np.array([0.6, 0.0, 0]), buff=0, color=GOLD, stroke_width=6))
        self.add(fa)
        self.play(st.animate.set_value(1.0), run_time=3.0, rate_func=linear)
        self.play(FadeIn(T("phẳng: về như cũ", 26, MINT).move_to([-2.0, 1.4, 0])), run_time=0.4)
        S2 = self.sphere(c=np.array([2.2, 3.0, 0]), r=1.5)
        self.play(FadeIn(S2), run_time=0.5)
        P2 = [proj(p, np.array([2.2, 3.0, 0]), 1.5) for p in PATH[::20]]
        self.play(Create(VMobject(color=MINT, stroke_width=4).set_points_as_corners(P2)), run_time=1.5)
        self.play(FadeIn(T("cong: lệch đi", 26, RED).move_to([2.2, 1.0, 0])), run_time=0.4)
        ff = fitw(T("giữ mũi tên trên mặt tiếp xúc, không xoay", 30, GOLD), 8.0).move_to([0, -0.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Vận chuyển song song"))
        self.play(FadeIn(fitw(T("góc lệch sau vòng kín = holonomy", 30, MINT), 8.2).move_to([0, -2.2, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- area ----------
        e = self.beat("area")
        self.cap("Góc lệch = diện tích bị bao")
        S = self.sphere(); self.play(FadeIn(S), run_time=0.5)
        tt = ValueTracker(0.35)
        circ = always_redraw(lambda: VMobject(color=GOLD, stroke_width=5).set_points_as_corners([proj(p) for p in lat_path(tt.get_value(), 160) if depth(p) > -0.05]))
        self.add(circ)
        ox, oy = -3.4, -5.4
        ax = VGroup(Line([ox, oy, 0], [ox + 7.0, oy, 0], color=DIM), Line([ox, oy, 0], [ox, oy + 2.3, 0], color=DIM))
        self.play(FadeIn(ax), FadeIn(T("diện tích chỏm →", 22, SOFT).move_to([ox + 5.6, oy - 0.35, 0])), FadeIn(T("góc lệch", 22, SOFT).move_to([ox + 0.6, oy + 2.6, 0])), run_time=0.5)
        line = Line([ox, oy, 0], [ox + 6.8, oy + 2.2, 0], color=GOLD, stroke_width=3)
        self.play(Create(line), run_time=0.6)
        ths = np.linspace(0.35, 1.45, 7)
        dts = VGroup()
        for th in ths:
            A = 2 * np.pi * (1 - np.cos(th))
            h = lat_hol(th)
            self.play(tt.animate.set_value(th), run_time=0.7)
            d = Dot([ox + 6.8 * A / 2 / np.pi * (1 / (1 - np.cos(1.45))) * (1 - np.cos(1.45)) * 1.0 if False else ox + 6.8 * A / (2 * np.pi * (1 - np.cos(1.45))), oy + 2.2 * h / (2 * np.pi * (1 - np.cos(1.45))), 0], radius=0.09, color=MINT)
            self.play(FadeIn(d, scale=2), run_time=0.3)
        ff = fitw(T("góc lệch = 2π(1 − cos θ) = diện tích chỏm", 30, GOLD), 8.0).move_to([0, -2.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Gauss–Bonnet"))
        self.hold(e)
        self.clear_stage()

        # ---------- flip ----------
        e = self.beat("flip")
        self.cap("Góc cực 60°: mũi tên quay ngược")
        S = self.sphere(); self.play(FadeIn(S), run_time=0.5)
        th = np.pi / 3
        LP = lat_path(th, 2400)
        LV = transport(LP, np.array([np.cos(th), 0, -np.sin(th)]))
        jt = ValueTracker(0)
        jj = lambda: int(np.clip(jt.get_value(), 0, len(LP) - 1))
        self.add(self.arrow_at(LP[0], LV[0], col=SOFT))
        trl = always_redraw(lambda: VMobject(color=MINT, stroke_width=5).set_points_as_corners([proj(p) for p in LP[:jj() + 1:12]] + [proj(LP[jj()])]))
        ar = always_redraw(lambda: self.arrow_at(LP[jj()], LV[jj()]))
        self.add(trl, ar)
        self.play(jt.animate.set_value(len(LP) - 1), run_time=6.0, rate_func=linear)
        ff = fitw(T("diện tích = π ⇒ lệch 180°", 32, GOLD), 8.0).move_to([0, -2.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Độ cong"))
        self.play(FadeIn(fitw(T("độ cong = holonomy / diện tích = 1", 28, MINT), 8.2).move_to([0, -3.8, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- gauge ----------
        e = self.beat("gauge")
        self.cap("Aharonov–Bohm: pha = từ thông")
        sol = Circle(radius=0.6, color=C3, fill_opacity=0.35).move_to([0, 2.0, 0])
        self.play(FadeIn(sol), FadeIn(T("B", 30, C3).move_to([0, 2.0, 0])), run_time=0.5)
        ph = ValueTracker(0.0)
        loop = Circle(radius=2.2, color=MINT, stroke_width=4).move_to([0, 2.0, 0])
        self.play(Create(loop), run_time=0.8)
        def clock():
            a = ph.get_value()
            p = np.array([0, 2.0, 0]) + 2.2 * np.array([np.cos(a), np.sin(a), 0])
            return VGroup(Circle(radius=0.38, color=GOLD, stroke_width=3).move_to(p), Line(p, p + 0.34 * np.array([np.cos(0.5 * a + PI / 2), np.sin(0.5 * a + PI / 2), 0]), color=GOLD, stroke_width=5))
        ck = always_redraw(clock); self.add(ck)
        self.play(ph.animate.set_value(2 * np.pi), run_time=4.0, rate_func=linear)
        ff = fitw(T("pha thay đổi = (e/ħ) · từ thông Φ", 30, GOLD), 8.0).move_to([0, -1.2, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Aharonov–Bohm"))
        self.play(FadeIn(fitw(T("trường điện từ = độ cong của liên thông", 28, MINT), 8.2).move_to([0, -2.7, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- nonabelian ----------
        e = self.beat("nonabelian")
        self.cap("Phép quay không giao hoán")
        def triad(M, c):
            cols = [RED, MINT, C2]
            g = VGroup()
            for k in range(3):
                v = M @ np.eye(3)[k]
                g.add(Arrow(proj(np.zeros(3), c, 1.3), proj(v, c, 1.3), buff=0, color=cols[k], stroke_width=6))
            return g
        cL, cR = np.array([-2.2, 2.0, 0]), np.array([2.2, 2.0, 0])
        qa, qb = ValueTracker(0), ValueTracker(0)
        def ML():
            a, b = qa.get_value(), qb.get_value()
            return Ry(b * PI / 2) @ Rx(a * PI / 2)
        def MR():
            a, b = qa.get_value(), qb.get_value()
            return Rx(b * PI / 2) @ Ry(a * PI / 2)
        TL = always_redraw(lambda: triad(ML(), cL)); TR = always_redraw(lambda: triad(MR(), cR))
        self.add(TL, TR)
        self.play(FadeIn(T("x rồi y", 28, INK).move_to([-2.2, 4.4, 0])), FadeIn(T("y rồi x", 28, INK).move_to([2.2, 4.4, 0])), run_time=0.4)
        self.play(qa.animate.set_value(1), run_time=2.0)
        self.play(qb.animate.set_value(1), run_time=2.0)
        self.play(FadeIn(T("≠", 60, RED).move_to([0, 2.0, 0])), run_time=0.4)
        ff = fitw(T("F = dA + A ∧ A", 40, GOLD), 6.0).move_to([0, -1.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Độ cong Yang–Mills"))
        self.play(FadeIn(fitw(T("số hạng A ∧ A ⇒ phương trình phi tuyến", 28, MINT), 8.2).move_to([0, -2.6, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- dictionary ----------
        e = self.beat("dictionary")
        self.cap("Từ điển hình học ↔ vật lý")
        rows = [("liên thông", "thế gauge A", MINT), ("độ cong", "cường độ trường F", GOLD), ("holonomy", "vòng Wilson", RED), ("đổi hệ quy chiếu", "phép đổi gauge", C2)]
        for k, (a, b, c) in enumerate(rows):
            self.play(FadeIn(fitw(T(a + "   ↔   " + b, 32, c), 8.2).move_to([0, 3.8 - 1.4 * k, 0])), run_time=0.7)
            self.wait(0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("vận chuyển song song quanh vòng kín", SOFT), ("góc lệch = độ cong × diện tích", GOLD), ("vật lý: pha Aharonov–Bohm", MINT), ("nhóm không giao hoán: Yang–Mills", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Holonomy"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("vĩ tuyến 60° Bắc (góc cực 30°)", 38, GOLD, y=1.0, w=8.0), para("mũi tên lệch bao nhiêu độ?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
