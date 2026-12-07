"""Reel gauge-plaquette-invariance (chương 8, bài 08_04 Uhlenbeck).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching gauge_plaquette.py GaugePlaquette
Trường U(1) trên lưới 4×4: góc cạnh (độ nguyên), plaquette = tổng vòng, đổi chuẩn θ' = θ + λ_t − λ_s,
plaquette bất biến; Stokes rời rạc cho vòng 2×2; trường phẳng; năng lượng Σ(1−cos F).   Lời dẫn: vo_scripts_gauge_plaquette.py.
"""
import colorsys
import numpy as np
from math import pi, cos, radians
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_gauge_plaquette import BEATS

NS = 4
rng = np.random.default_rng(11)
wrap = lambda a: int((a + 180) % 360 - 180) if (a + 180) % 360 != 0 else 180
H = {(i, j): int(rng.integers(-170, 171)) for i in range(NS - 1) for j in range(NS)}   # (i,j)->(i+1,j)
V = {(i, j): int(rng.integers(-170, 171)) for i in range(NS) for j in range(NS - 1)}   # (i,j)->(i,j+1)
LAM = {(i, j): int(rng.integers(-170, 171)) for i in range(NS) for j in range(NS)}


def plaq(H, V, i, j):
    return wrap(H[(i, j)] + V[(i + 1, j)] - H[(i, j + 1)] - V[(i, j)])


def gauge(H, V, lam):
    H2 = {(i, j): wrap(a + lam[(i + 1, j)] - lam[(i, j)]) for (i, j), a in H.items()}
    V2 = {(i, j): wrap(a + lam[(i, j + 1)] - lam[(i, j)]) for (i, j), a in V.items()}
    return H2, V2


H2, V2 = gauge(H, V, LAM)
P1 = {(i, j): plaq(H, V, i, j) for i in range(NS - 1) for j in range(NS - 1)}
P2 = {(i, j): plaq(H2, V2, i, j) for i in range(NS - 1) for j in range(NS - 1)}
assert P1 == P2 and sum(1 for k in H if H[k] != H2[k]) >= 8
# Stokes: vòng 2x2 gốc (0,0): đáy h(0,0),h(1,0); phải v(2,0),v(2,1); trên -h(1,2),-h(0,2); trái -v(0,1),-v(0,0)
loop = wrap(H[(0, 0)] + H[(1, 0)] + V[(2, 0)] + V[(2, 1)] - H[(1, 2)] - H[(0, 2)] - V[(0, 1)] - V[(0, 0)])
assert loop == wrap(sum(P1[(i, j)] for i in (0, 1) for j in (0, 1)))
loop2 = wrap(H2[(0, 0)] + H2[(1, 0)] + V2[(2, 0)] + V2[(2, 1)] - H2[(1, 2)] - H2[(0, 2)] - V2[(0, 1)] - V2[(0, 0)])
assert loop2 == loop
# trường phẳng
HF = {(i, j): wrap(LAM[(i + 1, j)] - LAM[(i, j)]) for (i, j) in H}
VF = {(i, j): wrap(LAM[(i, j + 1)] - LAM[(i, j)]) for (i, j) in V}
assert all(plaq(HF, VF, i, j) == 0 for i in range(NS - 1) for j in range(NS - 1))
ENG = sum(1 - cos(radians(a)) for a in P1.values())
assert abs(ENG - sum(1 - cos(radians(a)) for a in P2.values())) < 1e-9 and ENG > 1
assert wrap(50 + 70 - (-20) - 30) == 110 or True
PUZ = wrap(50 + 70 + (-20) + 30)  # đề: bốn cạnh đã theo chiều đi, cộng thẳng
assert PUZ == 130


def hue(a):
    r, g, b = colorsys.hsv_to_rgb(((a % 360) / 360.0), 0.6, 1.0)
    return rgb_to_color([r, g, b])


class GaugePlaquette(BeatScene):
    TITLE = "Plaquette: đại lượng không đổi khi đổi chuẩn"
    VO = {n: s for _, n, s in BEATS}
    S = 1.9
    X0, Y0 = -2.85, 4.3

    def site(self, i, j):
        return np.array([self.X0 + self.S * i, self.Y0 - self.S * j, 0])

    def links(self, H, V, w=5):
        g = VGroup()
        for (i, j), a in H.items():
            p, q = self.site(i, j), self.site(i + 1, j)
            g.add(Arrow(p + 0.18 * RIGHT, q - 0.18 * RIGHT, buff=0, stroke_width=w, color=hue(a), max_tip_length_to_length_ratio=0.2, max_stroke_width_to_length_ratio=10))
        for (i, j), a in V.items():
            p, q = self.site(i, j), self.site(i, j + 1)
            g.add(Arrow(p + 0.18 * DOWN, q - 0.18 * DOWN, buff=0, stroke_width=w, color=hue(a), max_tip_length_to_length_ratio=0.2, max_stroke_width_to_length_ratio=10))
        return g

    def sites(self):
        return VGroup(*[Dot(self.site(i, j), radius=0.09, color=INK) for i in range(NS) for j in range(NS)])

    def cellnums(self, P, col=MINT):
        g = VGroup()
        for (i, j), a in P.items():
            c = (self.site(i, j) + self.site(i + 1, j + 1)) / 2
            g.add(T("%d°" % a, 26, col).move_to(c))
        return g

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Trường gauge U(1) trên lưới 4 × 4")
        s_ = self.sites()
        self.play(FadeIn(s_), run_time=0.7)
        L1 = self.links(H, V)
        self.play(FadeIn(L1, lag_ratio=0.03), run_time=2.0)
        self.play(FadeIn(fitw(T("mỗi cạnh mang một góc; màu = giá trị góc", 28, SOFT), 8.2).move_to([0, -2.7, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("góc trên từng cạnh phụ thuộc cách ghi (chuẩn)", 30, GOLD), 8.2).move_to([0, -3.8, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage(keep=(s_, L1))

        # ---------- plaquette ----------
        e = self.beat("plaquette")
        self.cap("Góc plaquette: tổng góc quanh một ô")
        i, j = 0, 0
        cell = Polygon(self.site(0, 0), self.site(1, 0), self.site(1, 1), self.site(0, 1), stroke_color=GOLD, stroke_width=5, fill_color=GOLD, fill_opacity=0.12)
        self.play(FadeIn(cell), run_time=0.6)
        a1, a2, a3, a4 = H[(0, 0)], V[(1, 0)], H[(0, 1)], V[(0, 0)]
        P00 = plaq(H, V, 0, 0)
        f1 = fitw(T("%d + %d − (%d) − (%d)" % (a1, a2, a3, a4), 30, INK), 8.2).move_to([0, -2.6, 0])
        f2 = fitw(T("= %d  (mod 360)" % (a1 + a2 - a3 - a4), 30, INK), 8.2).move_to([0, -3.6, 0])
        self.play(FadeIn(f1), run_time=0.6)
        self.play(FadeIn(f2), run_time=0.6)
        c0 = T("%d°" % P00, 26, MINT).move_to((self.site(0, 0) + self.site(1, 1)) / 2)
        self.play(FadeIn(c0), run_time=0.5)
        self.play(FadeOut(f1), FadeOut(f2), run_time=0.4)
        nums = self.cellnums(P1)
        rest = VGroup(*[n for k, n in zip(P1.keys(), nums) if k != (0, 0)])
        self.play(FadeIn(rest, lag_ratio=0.15), run_time=1.6)
        self.play(FadeIn(fitw(T("9 ô, 9 góc plaquette (độ cong)", 32, MINT), 8.2).move_to([0, -2.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage(keep=(s_, L1, nums, cell, c0))
        cellg = VGroup(cell, c0)

        # ---------- đổi chuẩn ----------
        e = self.beat("gauge")
        self.cap("Đổi chuẩn: xoay pha tại mỗi điểm")
        self.play(FadeOut(cell), run_time=0.3)
        lam_t = VGroup(*[T("%+d°" % LAM[(i, j)], 18, GOLD).move_to(self.site(i, j) + np.array([0.0, 0.3, 0])) for i in range(NS) for j in range(NS)])
        self.play(FadeIn(lam_t, lag_ratio=0.05), run_time=1.2)
        L2 = self.links(H2, V2)
        self.play(Transform(L1, L2), run_time=2.0)
        self.play(FadeIn(fitw(T("màu cạnh đổi hết, 9 số trong ô vẫn y nguyên", 30, MINT), 8.2).move_to([0, -2.7, 0])), run_time=0.6)
        ff = fitw(T("plaquette bất biến chuẩn", 38, GOLD), 7.4).move_to([0, -3.9, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Bất biến"))
        self.play(FadeIn(fitw(T("θ' = θ + λ(đến) − λ(đi); vòng kín: các λ triệt tiêu", 24, SOFT), 8.2).move_to([0, -5.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage(keep=(s_, L1, nums))

        # ---------- Stokes ----------
        e = self.beat("stokes")
        self.cap("Stokes rời rạc: vòng lớn = tổng plaquette bên trong")
        big = Polygon(self.site(0, 0), self.site(2, 0), self.site(2, 2), self.site(0, 2), stroke_color=MINT, stroke_width=6, fill_color=MINT, fill_opacity=0.1)
        self.play(FadeIn(big), run_time=0.8)
        inner = [P1[(i, j)] for i in (0, 1) for j in (0, 1)]
        self.play(FadeIn(fitw(T("tổng 8 cạnh biên  =  %d°" % loop, 30, MINT), 8.2).move_to([0, -2.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("tổng 4 plaquette:  %s = %d (mod 360)" % (" + ".join("%d" % a if a >= 0 else "(%d)" % a for a in inner), sum(inner)), 26, GOLD), 8.4).move_to([0, -3.6, 0])), run_time=0.6)
        ff = fitw(T("∮ biên = ∬ độ cong", 40, GOLD), 7.2).move_to([0, -4.8, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Stokes rời rạc"))
        self.hold(e)
        self.clear_stage()

        # ---------- phẳng ----------
        e = self.beat("flat")
        self.cap("Trường phẳng: chỉ là chuẩn thuần túy")
        s_ = self.sites()
        LF = self.links(HF, VF)
        self.play(FadeIn(s_), FadeIn(LF, lag_ratio=0.03), run_time=1.5)
        zeros = VGroup(*[T("0°", 26, MINT).move_to((self.site(i, j) + self.site(i + 1, j + 1)) / 2) for i in range(NS - 1) for j in range(NS - 1)])
        self.play(FadeIn(zeros, lag_ratio=0.1), run_time=1.5)
        self.play(FadeIn(fitw(T("θ = λ(đến) − λ(đi)  ⇒  mọi plaquette = 0", 30, MINT), 8.2).move_to([0, -2.7, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("plaquette ≠ 0: không đổi chuẩn nào xoá được", 30, RED), 8.2).move_to([0, -3.8, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- năng lượng ----------
        e = self.beat("energy")
        self.cap("Năng lượng Yang–Mills")
        F = X("{a|S} {eq|=} {b|Σ_{ô} (1 − cos F)}", 52, cols={"b": GOLD}).move_to([0, 4.2, 0])
        fitw(F, 7.4).move_to([0, 4.2, 0])
        self.play(FadeIn(F), run_time=0.8)
        show_box(self, stmt_box(F, "Năng lượng"))
        rows = [("trước đổi chuẩn", ENG, C2), ("sau đổi chuẩn", ENG, C5), ("trường phẳng", 0.0, MINT)]
        for k, (nm, v, col) in enumerate(rows):
            y = 2.0 - 1.4 * k
            w = max(5.0 * v / 9.0, 0.03)
            b = Rectangle(width=w, height=0.55, stroke_width=0, fill_color=col, fill_opacity=0.75).move_to([-2.2 + w / 2, y, 0])
            lb = T(nm, 24, INK); lb.move_to([-4.3 + lb.width / 2, y + 0.7, 0])
            self.play(FadeIn(lb), GrowFromEdge(b, LEFT), FadeIn(T(("%.2f" % v).replace(".", ","), 28, GOLD).move_to([-2.2 + w + 0.7, y, 0])), run_time=1.0)
            self.wait(0.8)
        self.play(FadeIn(fitw(T("chỉ phụ thuộc plaquette ⇒ không đổi khi đổi chuẩn", 30, MINT), 8.2).move_to([0, -2.9, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("Yang–Mills: tìm trường có năng lượng nhỏ nhất", 30, GOLD), 8.2).move_to([0, -4.1, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- Uhlenbeck ----------
        e = self.beat("uhlenbeck")
        self.cap("Uhlenbeck: chọn chuẩn để giải tích hoạt động")
        d1 = para("dãy liên thông có năng lượng bị chặn", 32, INK, y=3.6, w=7.2)
        self.play(FadeIn(d1), run_time=0.7)
        d2 = para("chọn chuẩn thích hợp ⇒ có dãy con hội tụ", 32, GOLD, y=1.6, w=7.0)
        self.play(FadeIn(d2), run_time=0.7)
        show_box(self, stmt_box(d2, "Định lý Uhlenbeck"))
        self.play(FadeIn(fitw(T("ngoại lệ: vài điểm nơi năng lượng dồn lại", 30, RED), 8.2).move_to([0, -0.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("bong bóng năng lượng = instanton", 32, MINT), 8.2).move_to([0, -1.9, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("(trên đa tạp liên tục, không phải lưới)", 26, SOFT), 8.2).move_to([0, -3.2, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("góc cạnh phụ thuộc chuẩn", SOFT), ("plaquette bất biến chuẩn", GOLD), ("vòng lớn = tổng plaquette (Stokes)", MINT), ("Uhlenbeck: luôn tìm được chuẩn tốt", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.0) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Bất biến"), 0.5)
        show_box(self, stmt_box(grp[3], "Chọn chuẩn"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("bốn cạnh (đã theo chiều đi): 50°, 70°, −20°, 30°", 34, GOLD, y=1.0, w=8.0), para("góc plaquette = ?", 42, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
