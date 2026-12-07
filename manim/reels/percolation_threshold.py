"""Reel percolation-threshold (chương 6, bài 06_27 Cơ học thống kê và xác suất).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching percolation_threshold.py PercolationThreshold
Percolation ô trên lưới vuông: cụm theo p, xác suất vượt qua với L = 16, 32, 64 cắt nhau gần p_c ≈ 0,593;
tỉ lệ cụm lớn nhất; đối ngẫu cạnh (Kesten p_c = 1/2); Smirnov–Cardy.   Lời dẫn: vo_scripts_percolation_threshold.py.
"""
import numpy as np
from scipy.ndimage import label
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_percolation_threshold import BEATS

rng = np.random.default_rng(11)


def crosses(open_):
    lab, n = label(open_)
    return len((set(lab[:, 0]) & set(lab[:, -1])) - {0}) > 0


PS = np.linspace(0.45, 0.75, 16)
CROSS = {}
for L in (16, 32, 64):
    CROSS[L] = [np.mean([crosses(rng.random((L, L)) < p) for _ in range(90)]) for p in PS]
assert CROSS[64][0] < 0.1 and CROSS[64][-1] > 0.95
assert CROSS[64][3] < CROSS[16][3] and CROSS[64][-5] > CROSS[16][-5]
U = np.random.default_rng(5).random((90, 90))


def giant_frac(p, u=U):
    lab, n = label(u < p)
    if n == 0: return 0.0
    return np.bincount(lab.ravel())[1:].max() / u.size


GF = [(p, giant_frac(p, np.random.default_rng(9).random((200, 200)))) for p in np.linspace(0.3, 0.9, 25)]
assert GF[5][1] < 0.02 and GF[-1][1] > 0.8
assert abs(0.7 ** 4 - 0.2401) < 1e-12
PAL = np.array([[245, 197, 66], [141, 255, 189], [120, 160, 255], [255, 107, 107], [200, 140, 255], [80, 220, 230], [255, 160, 90]], np.uint8)


def cluster_img(p, u=U):
    lab, n = label(u < p)
    rgb = np.full(u.shape + (3,), (14, 16, 40), np.uint8)
    if n:
        sizes = np.bincount(lab.ravel()); sizes[0] = 0
        big = sizes.argmax()
        rgb[lab > 0] = PAL[(lab[lab > 0] * 7) % len(PAL)] // 2 + 30
        rgb[lab == big] = (255, 255, 255) if crosses(u < p) else PAL[0]
    return ImageMobject(rgb, scale_to_resolution=1080).set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])


def fire_dist(open_):
    from collections import deque
    n = open_.shape[0]; d = np.full(open_.shape, -1)
    q = deque()
    for i in range(n):
        if open_[i, 0]: d[i, 0] = 0; q.append((i, 0))
    while q:
        i, j = q.popleft()
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < n and 0 <= b < n and open_[a, b] and d[a, b] < 0:
                d[a, b] = d[i, j] + 1; q.append((a, b))
    return d


UF = np.random.default_rng(13).random((90, 90))
FD_HI = fire_dist(UF < 0.64); FD_LO = fire_dist(UF < 0.54)
assert (FD_HI[:, -1] >= 0).any() and not (FD_LO[:, -1] >= 0).any()


def fire_img(open_, d, t):
    rgb = np.full(open_.shape + (3,), (14, 16, 40), np.uint8)
    rgb[open_] = (40, 120, 70)
    burnt = (d >= 0) & (d <= t - 4); front = (d >= 0) & (d > t - 4) & (d <= t)
    rgb[burnt] = (70, 70, 80); rgb[front] = (255, 150, 60)
    return ImageMobject(rgb, scale_to_resolution=1080).set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])


class PercolationThreshold(BeatScene):
    TITLE = "Percolation: ngưỡng thấm"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Mở mỗi ô với xác suất p")
        pt = ValueTracker(0.30)
        im = always_redraw(lambda: cluster_img(pt.get_value()).set_width(7.2).move_to([0, 1.6, 0]))
        rd = always_redraw(lambda: T(("p = %.3f" % pt.get_value()).replace(".", ","), 32, INK).move_to([0, -2.4, 0]))
        self.add(im, rd)
        self.play(pt.animate.set_value(0.55), run_time=4.0, rate_func=linear)
        self.play(pt.animate.set_value(0.62), run_time=4.0, rate_func=linear)
        self.play(pt.animate.set_value(0.70), run_time=2.0, rate_func=linear)
        ff = fitw(T("vượt ngưỡng: cụm trắng nối hai mép", 30, GOLD), 8.0).move_to([0, -3.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Cụm khổng lồ"))
        self.hold(e)
        self.remove(im, rd)
        self.clear_stage()

        # ---------- crossing ----------
        e = self.beat("crossing")
        self.cap("Xác suất vượt qua trái → phải")
        ox, oy, Wd, Hh = -3.6, -1.6, 7.2, 4.6
        gx = lambda p: ox + Wd * (p - 0.45) / 0.30; gy = lambda v: oy + Hh * v
        self.play(FadeIn(VGroup(Line([ox, oy, 0], [ox + Wd, oy, 0], color=DIM), Line([ox, oy, 0], [ox, oy + Hh, 0], color=DIM))), *[FadeIn(T(s, 22, SOFT).move_to([gx(v), oy - 0.35, 0])) for v, s in ((0.45, "0,45"), (0.6, "0,60"), (0.75, "0,75"))], FadeIn(T("1", 22, SOFT).move_to([ox - 0.3, oy + Hh, 0])), run_time=0.5)
        for L, c in ((16, C2), (32, MINT), (64, GOLD)):
            cv = VMobject(color=c, stroke_width=5).set_points_smoothly([np.array([gx(p), gy(v), 0]) for p, v in zip(PS, CROSS[L])])
            self.play(Create(cv), FadeIn(T("L = %d" % L, 24, c).move_to([ox + 1.0, oy + Hh - 0.4 - 0.45 * [16, 32, 64].index(L), 0])), run_time=1.5)
        pc = DashedLine([gx(0.5927), oy, 0], [gx(0.5927), oy + Hh, 0], color=RED)
        self.play(Create(pc), FadeIn(T("p_c ≈ 0,593".replace("p_c", "pᶜ"), 26, RED).move_to([gx(0.5927) + 1.1, oy + 0.4, 0])), run_time=0.8)
        ff = fitw(T("L → ∞: xác suất vượt qua thành bước nhảy", 30, GOLD), 8.0).move_to([0, -3.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Ngưỡng sắc nét"))
        self.hold(e)
        self.clear_stage()

        # ---------- giant ----------
        e = self.beat("giant")
        self.cap("Tỉ lệ ô thuộc cụm lớn nhất")
        ox, oy, Wd, Hh = -3.6, -0.8, 7.2, 4.0
        gx = lambda p: ox + Wd * (p - 0.3) / 0.6; gy = lambda v: oy + Hh * v
        self.play(FadeIn(VGroup(Line([ox, oy, 0], [ox + Wd, oy, 0], color=DIM), Line([ox, oy, 0], [ox, oy + Hh, 0], color=DIM))), *[FadeIn(T(s, 22, SOFT).move_to([gx(v), oy - 0.35, 0])) for v, s in ((0.3, "0,3"), (0.6, "0,6"), (0.9, "0,9"))], run_time=0.5)
        kt = ValueTracker(1)
        cv = always_redraw(lambda: VMobject(color=MINT, stroke_width=6).set_points_smoothly([np.array([gx(p), gy(v), 0]) for p, v in GF[:max(2, int(kt.get_value()))]]))
        self.add(cv)
        self.play(kt.animate.set_value(len(GF)), run_time=5.0, rate_func=linear)
        ff = fitw(T("chuyển pha từ những đồng xu độc lập", 30, GOLD), 8.0).move_to([0, -2.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Chuyển pha"))
        self.hold(e)
        self.clear_stage()

        # ---------- fire ----------
        e = self.beat("fire")
        self.cap("Cháy rừng: lửa lan qua ô mở")
        for k, (pp, D, col) in enumerate(((0.54, FD_LO, C2), (0.64, FD_HI, GOLD))):
            op = UF < pp
            ft = ValueTracker(0)
            fm = always_redraw(lambda op=op, D=D, ft=ft: fire_img(op, D, ft.get_value()).set_width(7.2).move_to([0, 1.6, 0]))
            lb = T(("p = %.2f" % pp).replace(".", ","), 32, col).move_to([0, -2.4, 0])
            self.add(fm); self.play(FadeIn(lb), run_time=0.3)
            tmax = D.max() + 5
            self.play(ft.animate.set_value(tmax), run_time=7.0 if k else 5.0, rate_func=linear)
            msg = "lửa tắt trước khi sang mép phải" if k == 0 else "lửa cháy sang tận mép phải"
            m = T(msg, 28, col).move_to([0, -3.3, 0])
            self.play(FadeIn(m), run_time=0.4)
            self.wait(1.0)
            self.remove(fm); self.play(FadeOut(lb), FadeOut(m), run_time=0.3)
        ff = fitw(T("dưới ngưỡng: lửa tắt; trên ngưỡng: rừng cháy hết", 28, GOLD), 8.2).move_to([0, 0.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Ngưỡng"))
        self.hold(e)
        self.clear_stage()

        # ---------- kesten ----------
        e = self.beat("kesten")
        self.cap("Cạnh trên lưới vuông: đối ngẫu ⇒ p_c = 1/2".replace("p_c", "pᶜ"))
        n = 7; s = 0.75; x0 = -2.25; y0 = 0.0
        r2 = np.random.default_rng(21)
        prim = VGroup(); dual = VGroup()
        for i in range(n):
            for j in range(n):
                p0 = np.array([x0 + i * s, y0 + j * s, 0])
                for d in (RIGHT, UP):
                    q = p0 + d * s
                    if (d is RIGHT and i == n - 1) or (d is UP and j == n - 1): continue
                    op = r2.random() < 0.5
                    mid = (p0 + q) / 2; perp = np.array([-d[1], d[0], 0]) * s / 2
                    prim.add(Line(p0, q, color=GOLD if op else DIM, stroke_width=6 if op else 1.5))
                    dual.add(Line(mid - perp, mid + perp, color=C2 if not op else BLACK, stroke_width=5 if not op else 0))
        self.play(LaggedStart(*[Create(l) for l in prim], lag_ratio=0.01), run_time=2.5)
        self.play(FadeIn(T("cạnh mở", 24, GOLD).move_to([-3.2, 5.0, 0])), run_time=0.3)
        self.play(LaggedStart(*[Create(l) for l in dual], lag_ratio=0.01), run_time=2.5)
        self.play(FadeIn(T("cạnh đóng của lưới đối ngẫu", 24, C2).move_to([1.4, 5.0, 0])), run_time=0.3)
        ff = fitw(T("nối trái–phải ⇔ không có đường đối ngẫu trên–dưới", 28, GOLD), 8.2).move_to([0, -1.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Đối ngẫu"))
        f2 = fitw(T("Kesten (1980): pᶜ = 1/2", 32, MINT), 8.0).move_to([0, -3.0, 0])
        self.play(FadeIn(f2), run_time=0.5)
        show_box(self, stmt_box(f2, "Định lý"))
        self.hold(e)
        self.clear_stage()

        # ---------- smirnov ----------
        e = self.beat("smirnov")
        self.cap("Tại ngưỡng: bất biến theo thang đo")
        big = np.random.default_rng(31).random((240, 240))
        im1 = cluster_img(0.5927, big).set_width(4.0).move_to([-2.1, 2.2, 0])
        self.play(FadeIn(im1), run_time=0.8)
        im2 = cluster_img(0.5927, big[:120, :120]).set_width(4.0).move_to([2.1, 2.2, 0])
        zr = Rectangle(width=2.0, height=2.0, color=WHITE).move_to(im1.get_corner(UL) + np.array([1.0, -1.0, 0]))
        self.play(Create(zr), run_time=0.5)
        self.play(FadeIn(im2, scale=0.5), Create(Line(zr.get_corner(UR), im2.get_corner(UL), color=WHITE, stroke_width=2)), Create(Line(zr.get_corner(DR), im2.get_corner(DL), color=WHITE, stroke_width=2)), run_time=1.4)
        self.play(FadeIn(T("phóng to ×2: thống kê như cũ", 26, INK).move_to([0, -0.2, 0])), run_time=0.5)
        ff = fitw(T("Smirnov (2001): bất biến bảo giác, công thức Cardy", 28, GOLD), 8.2).move_to([0, -1.8, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Fields 2010"))
        self.hold(e)
        self.remove(im1, im2)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("mở mỗi ô với xác suất p", SOFT), ("ngưỡng sắc nét: cụm vô hạn xuất hiện", MINT), ("cạnh lưới vuông: pᶜ = 1/2 (đối ngẫu)", GOLD), ("tại ngưỡng: bất biến thang đo", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for rr in grp:
            self.play(FadeIn(rr, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Percolation"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("p = 0,3, một ô đang mở", 40, GOLD, y=1.0, w=8.0), para("P(cả 4 ô kề đều đóng) = ?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
