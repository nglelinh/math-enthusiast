"""Reel expander-random-walk-mixing (chương 9, bài 09_13 Wigderson).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching expander_walk.py ExpanderWalk
Bước đi lười trên C20 và trên C20 + 10 dây cung (3-chính quy): λ₂ ≈ 0,976 so với 0,870; khoảng cách biến phân.
Lời dẫn: vo_scripts_expander_walk.py.
"""
from math import log, ceil, pi
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_expander_walk import BEATS

N = 20
CYC = [(i, (i + 1) % N) for i in range(N)]
CH = [(10, 15), (4, 19), (9, 16), (0, 14), (1, 13), (7, 18), (2, 17), (6, 11), (5, 12), (3, 8)]


def walkmat(edges, d):
    A = np.zeros((N, N))
    for a, b in edges:
        A[a, b] = A[b, a] = 1
    assert (A.sum(axis=1) == d).all()
    return (np.eye(N) + A / d) / 2


WC = walkmat(CYC, 2); WE = walkmat(CYC + CH, 3)
lam = lambda W: sorted(np.abs(np.linalg.eigvalsh(W)))[::-1][1]
LC, LE = lam(WC), lam(WE)
assert abs(LC - 0.9755) < 1e-3 and abs(LE - 0.8703) < 1e-3


def dists(W, T):
    p = np.zeros(N); p[0] = 1; out = [p.copy()]
    for _ in range(T):
        p = p @ W; out.append(p.copy())
    return out


TMAX = 200
DC, DE = dists(WC, TMAX), dists(WE, TMAX)
tv = lambda p: 0.5 * np.abs(p - 1 / N).sum()
TVC = [tv(p) for p in DC]; TVE = [tv(p) for p in DE]
tc = next(t for t, v in enumerate(TVC) if v < 0.05); te = next(t for t, v in enumerate(TVE) if v < 0.05)
assert te <= 25 and tc > 100, (te, tc)
PUZ = ceil(log(100) / -log(0.87))
assert PUZ == 34


class ExpanderWalk(BeatScene):
    TITLE = "Đồ thị giãn: thưa mà trộn nhanh"
    VO = {n: s for _, n, s in BEATS}
    R = 1.75

    def layout(self, cy):
        return [np.array([self.R * np.cos(pi / 2 - 2 * pi * k / N), cy + self.R * np.sin(pi / 2 - 2 * pi * k / N), 0]) for k in range(N)]

    def graph(self, edges, cy, col):
        P = self.layout(cy)
        es = VGroup(*[Line(P[a], P[b], color=col, stroke_width=2.5, stroke_opacity=0.7) for a, b in edges])
        ds = VGroup(*[Dot(P[k], radius=0.12, color=DIM) for k in range(N)])
        return es, ds

    def paint(self, ds, p, col):
        return [d.animate.set_color(interpolate_color(ManimColor(DIM), ManimColor(col), min(1.0, float(v) * N / 3))).scale_to_fit_width(0.2 + 0.5 * min(1.0, float(v) * N / 3)) for d, v in zip(ds, p)]

    def construct(self):
        cy1, cy2 = 3.4, -1.6
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Hai đồ thị, cùng 20 đỉnh")
        e1, d1 = self.graph(CYC, cy1, C2)
        e2, d2 = self.graph(CYC + CH, cy2, MINT)
        self.play(Create(e1), FadeIn(d1), run_time=1.2)
        self.play(FadeIn(T("vòng tròn: bậc 2", 28, C2).move_to([0, cy1 + 2.35, 0])), run_time=0.4)
        self.play(Create(e2[:N]), FadeIn(d2), run_time=1.0)
        self.play(Create(e2[N:], lag_ratio=0.2), run_time=1.6)
        self.play(FadeIn(T("+ 10 dây cung: bậc 3", 28, MINT).move_to([0, cy2 + 2.35, 0])), run_time=0.4)
        self.play(FadeIn(fitw(T("cả hai đều rất thưa", 30, GOLD), 8.2).move_to([0, -4.3, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage(keep=(e1, d1, e2, d2))
        keep = (e1, d1, e2, d2)

        # ---------- walk ----------
        e = self.beat("walk")
        self.cap("Bước đi ngẫu nhiên từ đỉnh 0")
        ctr = T("bước 0", 30, GOLD).move_to([0, -4.3, 0]); self.add(ctr)
        self.play(*self.paint(d1, DC[0], GOLD), *self.paint(d2, DE[0], GOLD), run_time=0.6)
        for t in list(range(1, 13)) + [16, 20, 25]:
            self.play(*self.paint(d1, DC[t], GOLD), *self.paint(d2, DE[t], GOLD), Transform(ctr, T("bước %d" % t, 30, GOLD).move_to([0, -4.3, 0])), run_time=0.7)
            self.wait(0.2)
        self.play(FadeIn(fitw(T("độ sáng = xác suất đang ở đỉnh đó", 26, SOFT), 8.2).move_to([0, -5.2, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tv ----------
        e = self.beat("tv")
        self.cap("Khoảng cách tới phân bố đều")
        ox, oy, W, H = -3.8, -1.0, 7.6, 5.0
        ax = VGroup(Line([ox, oy, 0], [ox + W, oy, 0], color=DIM), Line([ox, oy, 0], [ox, oy + H, 0], color=DIM))
        self.play(FadeIn(ax), run_time=0.5)
        mk = lambda tvs: VMobject(stroke_width=5).set_points_as_corners([np.array([ox + W * t / 150, oy + H * v, 0]) for t, v in enumerate(tvs[:151])])
        cc = mk(TVC).set_color(C2); ce = mk(TVE).set_color(MINT)
        self.play(Create(ce), Create(cc), run_time=3.0)
        thr = DashedLine([ox, oy + H * 0.05, 0], [ox + W, oy + H * 0.05, 0], color=GOLD)
        self.play(Create(thr), FadeIn(T("5%", 22, GOLD).move_to([ox + W + 0.3, oy + H * 0.05, 0])), run_time=0.6)
        self.play(FadeIn(Dot([ox + W * te / 150, oy + H * 0.05, 0], color=MINT, radius=0.12)), FadeIn(Dot([ox + W * tc / 150, oy + H * 0.05, 0], color=C2, radius=0.12)), run_time=0.5)
        self.play(FadeIn(T("đồ thị giãn: %d bước" % te, 28, MINT).move_to([0, 4.6, 0])), FadeIn(T("vòng tròn: %d bước" % tc, 28, C2).move_to([0, 4.0, 0])), run_time=0.6)
        self.play(FadeIn(T("bước →", 22, SOFT).move_to([ox + W - 0.4, oy - 0.35, 0])), run_time=0.3)
        ff = fitw(T("thưa nhưng trộn nhanh = đồ thị giãn", 34, GOLD), 8.0).move_to([0, -3.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Đồ thị giãn"))
        self.hold(e)
        self.clear_stage()

        # ---------- gap ----------
        e = self.beat("gap")
        self.cap("Khe phổ quyết định tốc độ trộn")
        f1 = fitw(T("khoảng cách sau t bước ≈ λ₂ᵗ", 40, GOLD), 7.6).move_to([0, 4.2, 0])
        self.play(FadeIn(f1), run_time=0.7)
        ln = Line([-4, 1.6, 0], [4, 1.6, 0], color=DIM, stroke_width=3)
        mp = lambda v: -4 + 8 * (v - 0.8) / 0.2
        self.play(Create(ln), FadeIn(T("0,8", 22, SOFT).move_to([mp(0.8), 1.15, 0])), FadeIn(T("1", 22, SOFT).move_to([mp(1.0), 1.15, 0])), run_time=0.6)
        for v, col, nm in ((LC, C2, "vòng tròn"), (LE, MINT, "đồ thị giãn")):
            d = Dot([mp(v), 1.6, 0], radius=0.16, color=col)
            lb = T("%s: %s" % (nm, ("%.3f" % v).replace(".", ",")), 26, col).move_to([mp(v), 2.3 if col == C2 else 0.6, 0])
            if lb.get_right()[0] > 4.4: lb.shift((4.4 - lb.get_right()[0]) * RIGHT)
            self.play(FadeIn(d, scale=2), FadeIn(lb), run_time=0.8)
        br = BraceBetweenPoints([mp(LE), 0.0, 0], [mp(1.0), 0.0, 0], DOWN, color=GOLD)
        self.play(FadeIn(br), FadeIn(T("khe phổ", 26, GOLD).next_to(br, DOWN, 0.15)), run_time=0.7)
        ff = fitw(T("khe phổ 1 − λ₂ càng lớn, trộn càng nhanh", 32, GOLD), 8.0).move_to([0, -2.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Khe phổ"))
        self.hold(e)
        self.clear_stage()

        # ---------- bits ----------
        e = self.beat("bits")
        self.cap("Tiết kiệm bit ngẫu nhiên")
        r1 = fitw(T("k mẫu độc lập từ 2ⁿ phần tử: k · n bit", 32, RED), 8.2).move_to([0, 4.0, 0])
        r2 = fitw(T("đi bộ trên đồ thị giãn: n + k · log₂d bit", 32, MINT), 8.2).move_to([0, 2.8, 0])
        self.play(FadeIn(r1), run_time=0.7); self.play(FadeIn(r2), run_time=0.7)
        for k, (nm, v, col) in enumerate((("độc lập (n = 100, k = 20)", 2000, RED), ("đi bộ (d = 4)", 100 + 20 * 2, MINT))):
            y = 1.0 - 1.4 * k
            w = 7.6 * v / 2000
            lb = T(nm, 24, INK); lb.move_to([-4.0 + lb.width / 2, y + 0.5, 0])
            b = Rectangle(width=w, height=0.45, stroke_width=0, fill_color=col, fill_opacity=0.8).move_to([-4.0 + w / 2, y, 0])
            vt = T("%d bit" % v, 24, col); vt.move_to([min(-4.0 + w + 0.2 + vt.width / 2, 4.3 - vt.width / 2), y - (0.55 if v > 1500 else 0), 0])
            self.play(FadeIn(lb), GrowFromEdge(b, LEFT), FadeIn(vt), run_time=1.0)
        ff = fitw(T("các điểm đi qua gần như mẫu độc lập", 32, GOLD), 8.0).move_to([0, -2.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Đi bộ trên đồ thị giãn"))
        self.hold(e)
        self.clear_stage()

        # ---------- wigderson ----------
        e = self.beat("wigderson")
        self.cap("Dựng đồ thị giãn tường minh")
        t1 = para("tích zig-zag (Reingold–Vadhan–Wigderson, 2000)", 30, INK, y=3.7, w=7.8)
        self.play(FadeIn(t1), run_time=0.7)
        t2 = para("ghép đồ thị giãn nhỏ thành lớn, bậc không đổi", 32, GOLD, y=2.0, w=7.6)
        self.play(FadeIn(t2), run_time=0.7)
        show_box(self, stmt_box(t2, "Tích zig-zag"))
        self.play(FadeIn(fitw(T("Reingold 2005: tìm đường đi với bộ nhớ lôga", 28, MINT), 8.2).move_to([0, -0.4, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("Wigderson: Abel 2021, Turing 2023", 32, C2), 8.2).move_to([0, -1.7, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("đồ thị giãn: thưa mà trộn nhanh", MINT), ("tốc độ trộn = khe phổ 1 − λ₂", GOLD), ("đi bộ: mẫu gần độc lập, ít bit", C2), ("zig-zag: dựng tường minh", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Khe phổ"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("mỗi bước nhân với 0,87", 40, GOLD, y=1.0, w=8.0), para("bao nhiêu bước để giảm 100 lần?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
