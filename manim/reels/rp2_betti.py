"""Reel rational-betti-rp2 (chương 8, bài 08_07 Sullivan).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching rp2_betti.py RP2Betti
Tam giác hoá RP² 6 đỉnh; số Betti trên Q (1,0,0) và trên F2 (1,1,1) tính bằng hạng ma trận biên.   Lời dẫn: vo_scripts_rp2_betti.py.
"""
import itertools
from math import pi, cos, sin
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_rp2_betti import BEATS

TRI = [(1, 2, 3), (1, 3, 4), (1, 4, 5), (1, 5, 6), (1, 6, 2), (2, 3, 5), (3, 4, 6), (4, 5, 2), (5, 6, 3), (6, 2, 4)]
TRI = [tuple(sorted(t)) for t in TRI]
EDG = sorted({e for t in TRI for e in itertools.combinations(t, 2)})
assert len(EDG) == 15 and len(set(TRI)) == 10
for e in EDG:
    assert sum(1 for t in TRI if set(e) <= set(t)) == 2
assert 6 - len(EDG) + len(TRI) == 1
D1 = np.zeros((6, 15), dtype=int)
for k, (a, b) in enumerate(EDG):
    D1[a - 1, k] = -1; D1[b - 1, k] = 1
D2 = np.zeros((15, 10), dtype=int)
for k, (a, b, c) in enumerate(TRI):
    for sgn, e in ((1, (b, c)), (-1, (a, c)), (1, (a, b))):
        D2[EDG.index(e), k] = sgn
assert not (D1 @ D2).any()


def rank2(M):
    M = (np.array(M) % 2).astype(np.uint8); r = 0
    for c in range(M.shape[1]):
        p = [i for i in range(r, M.shape[0]) if M[i, c]]
        if not p: continue
        M[[r, p[0]]] = M[[p[0], r]]
        for i in range(M.shape[0]):
            if i != r and M[i, c]: M[i] ^= M[r]
        r += 1
    return r


rQ1, rQ2 = np.linalg.matrix_rank(D1), np.linalg.matrix_rank(D2)
rF1, rF2 = rank2(D1), rank2(D2)
BQ = (6 - rQ1, 15 - rQ1 - rQ2, 10 - rQ2)
BF = (6 - rF1, 15 - rF1 - rF2, 10 - rF2)
assert BQ == (1, 0, 0) and BF == (1, 1, 1), (BQ, BF)
# tổng 10 tam giác có biên 0 mod 2 nhưng không có tổ hợp ±1 nào có biên 0
assert not ((D2.sum(axis=1)) % 2).any()
assert all(((D2 @ np.array(s)) != 0).any() for s in itertools.product([1, -1], repeat=10))


class RP2Betti(BeatScene):
    TITLE = "Betti trên Q và trên F₂: phần xoắn biến mất"
    VO = {n: s for _, n, s in BEATS}
    CX, CY, R = 0.0, 1.6, 2.5

    def vp(self, k):  # đỉnh k=1..6 : 1 ở giữa, 2..6 ngũ giác
        if k == 1:
            return np.array([self.CX, self.CY, 0])
        a = pi / 2 + 2 * pi * (k - 2) / 5
        return np.array([self.CX + self.R * cos(a), self.CY + self.R * sin(a), 0])

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Mặt phẳng xạ ảnh từ một cái đĩa")
        disc = Circle(radius=2.3, stroke_color=SOFT, stroke_width=4, fill_color=C1, fill_opacity=0.12).move_to([0, 1.8, 0])
        self.play(FadeIn(disc), run_time=0.8)
        arcs = VGroup(*[Arc(radius=2.3, start_angle=s, angle=pi, color=col, stroke_width=8, arc_center=[0, 1.8, 0]) for s, col in ((0, GOLD), (pi, GOLD))])
        for arc in arcs:
            arc.add_tip(tip_length=0.3, tip_width=0.3)
        self.play(Create(arcs), run_time=1.8)
        la = VGroup(T("a", 40, GOLD).move_to([0, 4.5, 0]), T("a", 40, GOLD).move_to([0, -0.9, 0]))
        self.play(FadeIn(la), run_time=0.5)
        self.play(FadeIn(fitw(T("điểm đối xứng trên biên được dán lại", 28, SOFT), 8.2).move_to([0, -2.1, 0])), run_time=0.6)
        ff = fitw(T("biên của đĩa = a + a  ⇒  2a = 0", 38, GOLD), 7.4).move_to([0, -3.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Xoắn"))
        self.play(FadeIn(fitw(T("a ≠ 0 nhưng 2a = 0: phần tử xoắn bậc 2", 30, MINT), 8.2).move_to([0, -4.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- mesh ----------
        e = self.beat("mesh")
        self.cap("Chia RP² thành 10 tam giác trên 6 đỉnh")
        vs = {k: self.vp(k) for k in range(1, 7)}
        inner = VGroup(*[Polygon(vs[a], vs[b], vs[c], stroke_color=C1, stroke_width=3, fill_color=C1, fill_opacity=0.25) for (a, b, c) in TRI[:5]])
        self.play(FadeIn(inner, lag_ratio=0.2), run_time=2.0)
        dots = VGroup(*[Dot(vs[k], radius=0.1, color=INK) for k in vs])
        lbs = VGroup(*[T(str(k), 26, GOLD).move_to(vs[k] + (0.4 * UP if k == 1 else 0.42 * (vs[k] - vs[1]) / np.linalg.norm(vs[k] - vs[1]))) for k in vs])
        self.play(FadeIn(dots), FadeIn(lbs), run_time=0.8)
        diag = VGroup()
        for (a, b) in ((2, 4), (3, 5), (4, 6), (5, 2), (6, 3)):
            diag.add(ArcBetweenPoints(vs[a], vs[b], angle=-1.1, color=MINT, stroke_width=4))
        self.play(Create(diag), run_time=2.0)
        self.play(FadeIn(fitw(T("5 tam giác trong (xanh) + 5 tam giác dán qua mép", 26, SOFT), 8.2).move_to([0, -2.1, 0])), run_time=0.6)
        ff = fitw(T("6 đỉnh − 15 cạnh + 10 mặt = 1", 38, GOLD), 7.4).move_to([0, -3.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Euler"))
        self.hold(e)
        self.clear_stage()

        # ---------- edges ----------
        e = self.beat("edges")
        self.cap("Mỗi cạnh nằm trong đúng 2 tam giác")
        g = VGroup(*[T("%d–%d" % ed, 22, INK) for ed in EDG]).arrange_in_grid(rows=5, cols=3, buff=(0.7, 0.35)).move_to([-1.5, 2.3, 0])
        cnt = VGroup(*[T("× %d" % sum(1 for t in TRI if set(ed) <= set(t)), 22, MINT) for ed in EDG])
        for c, gg in zip(cnt, g):
            c.next_to(gg, RIGHT, buff=0.15)
        allg = VGroup(g, cnt).move_to([0, 2.3, 0])
        fitw(allg, 8.2).move_to([0, 2.3, 0])
        self.play(FadeIn(g, lag_ratio=0.04), run_time=1.5)
        self.play(FadeIn(cnt, lag_ratio=0.04), run_time=1.5)
        self.play(FadeIn(fitw(T("15 cạnh, mỗi cạnh đúng 2 tam giác", 30, MINT), 8.2).move_to([0, -1.2, 0])), run_time=0.6)
        ff = fitw(T("không chọn được chiều nhất quán ⇒ không định hướng", 30, GOLD), 8.0).move_to([0, -2.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Không định hướng"))
        self.play(FadeIn(fitw(T("kiểm tra: mọi cách chọn dấu ±1 cho 10 tam giác đều có biên ≠ 0", 24, SOFT), 8.2).move_to([0, -4.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- betti ----------
        e = self.beat("betti")
        self.cap("Hạng ma trận biên: Q và F₂ cho kết quả khác nhau")
        hdr = fitw(T("hạng ∂₂:  Q = %d ,  F₂ = %d  (trong 10)" % (rQ2, rF2), 30, INK), 8.0).move_to([0, 4.3, 0])
        self.play(FadeIn(hdr), run_time=0.7)
        for k, (nm, B, col) in enumerate((("trên Q", BQ, C2), ("trên F₂", BF, MINT))):
            y0 = 2.2 - 3.3 * k
            self.play(FadeIn(T(nm, 30, col).move_to([-3.5, y0, 0])), run_time=0.4)
            for d, val in enumerate(B):
                x = -0.5 + 1.8 * d
                bar = Rectangle(width=0.9, height=max(0.9 * val, 0.04), stroke_width=0, fill_color=col, fill_opacity=0.8)
                bar.move_to([x, y0 - 0.5 + 0.45 * max(val, 0.04 / 0.9), 0])
                bar.align_to([0, y0 - 0.5, 0], DOWN)
                self.play(GrowFromEdge(bar, DOWN), FadeIn(T("b%d = %d" % (d, val), 24, INK).move_to([x, y0 - 0.9, 0])), run_time=0.7)
            self.wait(0.5)
        ff = fitw(T("Betti phụ thuộc trường hệ số", 36, GOLD), 7.4).move_to([0, -3.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Hệ số"))
        self.play(FadeIn(fitw(T("mod 2: tổng 10 tam giác có biên 0 (mỗi cạnh tính 2 lần)", 26, SOFT), 8.2).move_to([0, -4.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- xoắn ----------
        e = self.beat("torsion")
        self.cap("Phần xoắn Z/2 giải thích mọi thứ")
        r1 = fitw(T("H₁(RP²; Z) = Z/2", 44, GOLD), 7.4).move_to([0, 3.8, 0])
        self.play(FadeIn(r1), run_time=0.7)
        show_box(self, stmt_box(r1, "Đồng điều"))
        r2 = fitw(T("⊗ Q :  Z/2 → 0   ⇒  b₁ = 0", 34, C2), 7.6).move_to([0, 1.6, 0])
        self.play(FadeIn(r2), run_time=0.8)
        r3 = fitw(T("⊗ F₂ :  Z/2 giữ nguyên  ⇒  b₁ = 1", 34, MINT), 7.8).move_to([0, 0.0, 0])
        self.play(FadeIn(r3), run_time=0.8)
        r4 = fitw(T("và kéo theo một lớp ở bậc 2  ⇒  b₂ = 1", 32, MINT), 7.8).move_to([0, -1.5, 0])
        self.play(FadeIn(r4), run_time=0.8)
        self.play(FadeIn(fitw(T("Q xoá toàn bộ phần xoắn", 34, RED), 7.4).move_to([0, -3.2, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- Sullivan ----------
        e = self.beat("sullivan")
        self.cap("Sullivan: đồng luân hữu tỉ")
        t1 = para("cho phép chia cho mọi số nguyên", 34, INK, y=3.4, w=7.4)
        self.play(FadeIn(t1), run_time=0.7)
        t2 = para("⇒ bỏ qua phần xoắn", 36, GOLD, y=1.8, w=7.0)
        self.play(FadeIn(t2), run_time=0.7)
        t3 = para("phần còn lại hoá thành đại số", 34, MINT, y=0.2, w=7.4)
        self.play(FadeIn(t3), run_time=0.7)
        t4 = para("mô hình tối thiểu Sullivan: đại số vi phân phân bậc", 30, GOLD, y=-1.6, w=8.0)
        self.play(FadeIn(t4), run_time=0.7)
        show_box(self, stmt_box(t4, "Sullivan"))
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("6 đỉnh, 15 cạnh, 10 mặt, χ = 1", SOFT), ("Q: Betti = (1, 0, 0)", C2), ("F₂: Betti = (1, 1, 1)", MINT), ("chênh lệch do phần xoắn Z/2", GOLD)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.2) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.4, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[3], "Kết luận"), 0.5)
        self.hold(e)

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("mặt xuyến: χ = 0", 36, GOLD, y=-3.0), para("Betti trên Q và F₂ có khác nhau không?", 34, INK, y=-4.4))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
