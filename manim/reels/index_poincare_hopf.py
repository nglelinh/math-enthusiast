"""Reel poincare-hopf-index (chương 8, bài 08_11 Atiyah–Singer).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching index_poincare_hopf.py PoincareHopfIndex
Chỉ số điểm không = số vòng quay của trường; Σ chỉ số = χ; V−E+F; ind A = n−m; Gauss–Bonnet (1/2π)∫K dA = 2 trên mặt cầu.
Lời dẫn: vo_scripts_index_poincare_hopf.py.
"""
import colorsys
import numpy as np
from math import pi, cos, sin
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_index_poincare_hopf import BEATS

FIELDS = {"z": lambda z: z, "iz": lambda z: 1j * z, "-z": lambda z: -z, "zbar": lambda z: np.conj(z), "z2": lambda z: z * z}


def winding(f, r=1.0, n=2000):
    th = np.linspace(0, 2 * pi, n + 1)
    ang = np.unwrap(np.angle(f(r * np.exp(1j * th))))
    return int(round((ang[-1] - ang[0]) / (2 * pi)))


IDX = {k: winding(f) for k, f in FIELDS.items()}
assert IDX == {"z": 1, "iz": 1, "-z": 1, "zbar": -1, "z2": 2}
assert winding(FIELDS["zbar"], 0.3) == -1 and winding(lambda z: z * (1 + 0.3 * np.conj(z))) == 1
assert 8 - 12 + 6 == 2 and 16 - 32 + 16 == 0 and 2 - 2 * 2 == -2
from numpy.linalg import matrix_rank
rng = np.random.default_rng(3)
def mat(m, n, r):
    return rng.standard_normal((m, r)) @ rng.standard_normal((r, n))
MATS = [(3, 5, 3), (3, 5, 2), (3, 5, 1)]
KER = []
for m, n, r in MATS:
    A_ = mat(m, n, r)
    rk = matrix_rank(A_)
    assert rk == r
    KER.append((n - rk, m - rk))
assert KER == [(2, 0), (3, 1), (4, 2)] and all(k - c == 2 for k, c in KER)
for R in (1.0, 2.0, 3.0):
    K = 1 / R ** 2; area = 4 * pi * R ** 2
    assert abs(K * area / (2 * pi) - 2) < 1e-12


def hue(a):
    r, g, b = colorsys.hsv_to_rgb((a / (2 * pi)) % 1.0, 0.55, 1.0)
    return rgb_to_color([r, g, b])


class PoincareHopfIndex(BeatScene):
    TITLE = "Chỉ số: đếm số vòng quay của trường"
    VO = {n: s for _, n, s in BEATS}

    def arrow(self, p, ang, L=0.32, col=C2, w=3):
        d = np.array([cos(ang), sin(ang), 0])
        return Arrow(p - d * L / 2, p + d * L / 2, buff=0, stroke_width=w, color=col, max_tip_length_to_length_ratio=0.45, max_stroke_width_to_length_ratio=12)

    def panel(self, f, c, half=1.5, n=7):
        g = VGroup()
        for i in range(n):
            for j in range(n):
                x = -1 + 2 * i / (n - 1); y = -1 + 2 * j / (n - 1)
                z = complex(x, y)
                if abs(z) < 1e-9:
                    g.add(Dot([c[0], c[1], 0], radius=0.07, color=GOLD))
                    continue
                a = float(np.angle(f(z)))
                g.add(self.arrow(np.array([c[0] + x * half, c[1] + y * half, 0]), a, 0.34, hue(a), 3))
        return g

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Đi một vòng: mũi tên quay mấy vòng?")
        cx, cy, R = 0.0, 2.6, 1.5
        names = [("z", "f(z) = z", 1, C2), ("z2", "f(z) = z²", 2, C5), ("zbar", "f(z) = z̄  (liên hợp)", -1, C4)]
        stage = None
        for key, label, k, col in names:
            f = FIELDS[key]
            loop = Circle(radius=R, stroke_color=DIM, stroke_width=3).move_to([cx, cy, 0])
            arrs = VGroup()
            for i in range(16):
                th = 2 * pi * i / 16
                a = float(np.angle(f(np.exp(1j * th))))
                arrs.add(self.arrow(np.array([cx + R * cos(th), cy + R * sin(th), 0]), a, 0.5, hue(a), 4))
            cc = Dot([cx, cy, 0], radius=0.08, color=GOLD)
            lb = fitw(T(label, 34, col), 8.0).move_to([0, 0.3, 0])
            comp_c = np.array([0.0, -1.7, 0.0])
            comp = Circle(radius=0.9, stroke_color=DIM, stroke_width=3).move_to(comp_c)
            pt = Dot(comp_c + np.array([0.9, 0, 0]), radius=0.1, color=col)
            grp = VGroup(loop, arrs, cc, lb, comp, pt)
            self.play(FadeIn(loop), FadeIn(cc), FadeIn(lb), FadeIn(comp), run_time=0.7)
            self.play(FadeIn(arrs, lag_ratio=0.1), FadeIn(pt), run_time=1.5)
            note = T("hướng của mũi tên", 22, SOFT).move_to([0, -2.9, 0])
            self.add(note)
            self.play(UpdateFromAlphaFunc(pt, lambda m, a, k=k, c=comp_c: m.move_to(c + 0.9 * np.array([cos(2 * pi * k * a), sin(2 * pi * k * a), 0]))), run_time=2.5, rate_func=linear)
            res = T("số vòng quay = %s" % ("+1" if k == 1 else ("+2" if k == 2 else "−1")), 36, GOLD).move_to([0, -4.0, 0])
            self.play(FadeIn(res), run_time=0.5)
            self.wait(1.0)
            self.play(FadeOut(grp), FadeOut(note), FadeOut(res), run_time=0.6)
        self.play(FadeIn(fitw(T("số vòng quay = chỉ số của điểm không", 36, GOLD), 8.2).move_to([0, 2.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- các trường ----------
        e = self.beat("fields")
        self.cap("Chỉ số của một điểm không")
        centers = [(-2.1, 3.0), (2.1, 3.0), (-2.1, -1.1), (2.1, -1.1)]
        info = [("z", "nguồn", "+1", MINT), ("iz", "tâm", "+1", MINT), ("zbar", "yên ngựa", "−1", RED), ("z2", "f = z²", "+2", GOLD)]
        for (key, nm, ix, col), c in zip(info, centers):
            pnl = self.panel(FIELDS[key], c, 1.5)
            lb = T("%s: chỉ số %s" % (nm, ix), 26, col).move_to([c[0], c[1] - 2.0, 0])
            self.play(FadeIn(pnl), FadeIn(lb), run_time=1.0)
            self.wait(1.0)
        ff = fitw(T("chỉ số là số nguyên, không đổi khi uốn nhẹ trường", 32, MINT), 7.0).move_to([0, -4.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Tính bất biến"))
        self.hold(e)
        self.clear_stage()

        # ---------- Poincaré–Hopf ----------
        e = self.beat("ph")
        self.cap("Poincaré–Hopf: Σ chỉ số = χ")
        F = X("{a|Σ chỉ số các điểm không} {eq|=} {b|χ(M)}", 44, cols={"b": GOLD}).move_to([0, 4.4, 0])
        fitw(F, 7.6).move_to([0, 4.4, 0])
        self.play(FadeIn(F), run_time=0.8)
        show_box(self, stmt_box(F, "Định lý Poincaré–Hopf"))
        sc = np.array([-2.0, 1.4, 0]); tc = np.array([2.2, 1.4, 0])
        sph = Circle(radius=1.3, stroke_color=C2, stroke_width=4).move_to(sc)
        self.play(Create(sph), run_time=0.6)
        for s in (0.5, -0.5):
            pass
        arcs = VGroup()
        for off in (-0.9, -0.45, 0.45, 0.9):
            pts = [sc + np.array([off * np.sin(pi * t), 1.3 * np.cos(pi * t), 0]) for t in np.linspace(0, 1, 30)]
            arcs.add(VMobject(color=C2, stroke_width=3).set_points_smoothly(pts))
        arcs.add(Line(sc + np.array([0, 1.3, 0]), sc + np.array([0, -1.3, 0]), color=C2, stroke_width=3))
        nd = Dot(sc + np.array([0, 1.3, 0]), radius=0.11, color=GOLD); sd = Dot(sc + np.array([0, -1.3, 0]), radius=0.11, color=GOLD)
        self.play(Create(arcs), FadeIn(nd), FadeIn(sd), run_time=1.2)
        self.play(FadeIn(T("nguồn +1", 22, MINT).move_to(sc + np.array([1.2, 1.5, 0]))), FadeIn(T("hố +1", 22, MINT).move_to(sc + np.array([1.0, -1.6, 0]))), run_time=0.5)
        self.play(FadeIn(fitw(T("mặt cầu: χ = 2 = 1 + 1", 28, GOLD), 4.0).move_to(sc + np.array([0, -2.4, 0]))), run_time=0.5)
        outer = Ellipse(width=3.4, height=2.2, stroke_color=C5, stroke_width=4).move_to(tc)
        inner = Ellipse(width=1.3, height=0.7, stroke_color=C5, stroke_width=4).move_to(tc)
        self.play(Create(outer), Create(inner), run_time=0.8)
        rings = VGroup()
        for w_, h_ in ((2.4, 1.45), (2.1, 1.2), (1.8, 1.0)):
            rings.add(Ellipse(width=w_, height=h_, stroke_color=C5, stroke_width=2.5).move_to(tc))
        self.play(Create(rings), run_time=1.0)
        self.play(FadeIn(T("không có điểm không", 22, MINT).move_to(tc + np.array([0, 1.5, 0]))), run_time=0.4)
        self.play(FadeIn(fitw(T("mặt xuyến: χ = 0", 28, GOLD), 4.0).move_to(tc + np.array([0, -2.4, 0]))), run_time=0.5)
        self.play(FadeIn(fitw(T("mọi trường trên mặt cầu đều có điểm không", 30, RED), 8.2).move_to([0, -2.4, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("quả bóng có lông không chải phẳng được", 30, MINT), 8.2).move_to([0, -3.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- Euler ----------
        e = self.beat("euler")
        self.cap("Đặc trưng Euler: χ = V − E + F")
        XS = [-3.1, -0.9, 1.4]
        hd = VGroup(*[fitw(T(c, 26, col), 2.4).move_to([x, 4.5, 0]) for c, x, col in zip(["hình", "V − E + F", "χ"], [-3.3, -0.4, 2.6], [SOFT, GOLD, MINT])])
        self.play(FadeIn(hd), run_time=0.4)
        rows = [("lập phương", "8 − 12 + 6", "2"), ("lưới 4×4 (xuyến)", "16 − 32 + 16", "0"), ("mặt hai lỗ", "χ = 2 − 2g", "−2")]
        for k, (nm, ex, ch) in enumerate(rows):
            y = 3.4 - 1.3 * k
            r = VGroup(fitw(T(nm, 26, INK), 2.6).move_to([-3.0, y, 0]), fitw(T(ex, 30, GOLD), 3.0).move_to([0.2, y, 0]), T(ch, 40, MINT).move_to([3.0, y, 0]))
            self.play(FadeIn(r, shift=0.1 * UP), run_time=0.8)
            self.wait(0.9)
        # lập phương: vẽ khung đơn giản
        sq1 = Square(side_length=1.3, stroke_color=C2, stroke_width=3).move_to([-1.2, -1.6, 0])
        sq2 = Square(side_length=1.3, stroke_color=C2, stroke_width=3).move_to([-0.7, -1.1, 0])
        edges = VGroup(*[Line(sq1.get_corner(c_), sq2.get_corner(c_), color=C2, stroke_width=3) for c_ in (UL, UR, DL, DR)])
        vs = VGroup(*[Dot(p, radius=0.06, color=GOLD) for p in [sq1.get_corner(c_) for c_ in (UL, UR, DL, DR)] + [sq2.get_corner(c_) for c_ in (UL, UR, DL, DR)]])
        self.play(Create(sq1), Create(sq2), Create(edges), FadeIn(vs), run_time=1.2)
        grid = VGroup(*[Line([1.0 + i * 0.5, -2.4, 0], [1.0 + i * 0.5, -0.8, 0], color=C5, stroke_width=2) for i in range(5)], *[Line([1.0, -2.4 + j * 0.4, 0], [3.0, -2.4 + j * 0.4, 0], color=C5, stroke_width=2) for j in range(5)])
        self.play(Create(grid), run_time=1.0)
        ff = fitw(T("kết quả không phụ thuộc cách chia: bất biến tôpô", 30, MINT), 7.4).move_to([0, -3.7, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Bất biến"))
        self.hold(e)
        self.clear_stage()

        # ---------- hữu hạn chiều ----------
        e = self.beat("finite")
        self.cap("Chỉ số của ma trận A: Rⁿ → Rᵐ  (n = 5, m = 3)")
        F = X("{a|chỉ số A} {eq|=} {b|dim ker A − dim coker A}", 44, cols={"b": GOLD}).move_to([0, 4.4, 0])
        fitw(F, 7.6).move_to([0, 4.4, 0])
        self.play(FadeIn(F), run_time=0.8)
        show_box(self, stmt_box(F, "Chỉ số (hữu hạn chiều)"))
        XS = [-3.2, -1.0, 1.0, 3.0]
        hd = VGroup(*[fitw(T(c, 24, col), 1.9).move_to([x, 2.4, 0]) for c, x, col in zip(["hạng", "dim ker", "dim coker", "chỉ số"], XS, [SOFT, C2, C5, MINT])])
        self.play(FadeIn(hd), run_time=0.4)
        for k, ((m, n, r), (kk, cc)) in enumerate(zip(MATS, KER)):
            y = 1.3 - 1.05 * k
            row = VGroup(T(str(r), 34, INK).move_to([XS[0], y, 0]), T(str(kk), 34, C2).move_to([XS[1], y, 0]), T(str(cc), 34, C5).move_to([XS[2], y, 0]), T(str(kk - cc), 38, MINT).move_to([XS[3], y, 0]))
            self.play(FadeIn(row, shift=0.1 * UP), run_time=0.8)
            self.wait(0.8)
        self.play(FadeIn(fitw(T("hạng đổi, nhân và đối nhân đổi, hiệu không đổi", 30, GOLD), 8.2).move_to([0, -2.2, 0])), run_time=0.6)
        ff = fitw(T("chỉ số = n − m = 2", 44, MINT), 7.4).move_to([0, -3.7, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Bất biến"))
        self.hold(e)
        self.clear_stage()

        # ---------- Atiyah–Singer ----------
        e = self.beat("as")
        self.cap("Atiyah–Singer: lên không gian vô hạn chiều")
        d1 = para("D: toán tử elliptic trên đa tạp M", 34, INK, y=3.8, w=7.4)
        self.play(FadeIn(d1), run_time=0.7)
        d2 = para("chỉ số giải tích = số tôpô", 40, GOLD, y=1.8, w=7.4)
        self.play(FadeIn(d2), run_time=0.7)
        show_box(self, stmt_box(d2, "Định lý chỉ số"))
        self.play(FadeIn(fitw(T("dim ker D − dim coker D   =   số tính từ hình học của M", 28, MINT), 8.2).move_to([0, -0.2, 0])), run_time=0.7)
        self.play(FadeIn(fitw(T("vế trái: giải tích (nghiệm của phương trình)", 28, C2), 8.2).move_to([0, -1.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("vế phải: tôpô (lớp đặc trưng)", 28, C5), 8.2).move_to([0, -2.8, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("ví dụ đơn giản nhất: Gauss–Bonnet", 32, GOLD), 8.2).move_to([0, -4.2, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- Gauss–Bonnet ----------
        e = self.beat("gb")
        self.cap("Gauss–Bonnet trên mặt cầu bán kính R")
        F = X("{a|(1/2π) ∫ K dA} {eq|=} {b|χ(M)}", 48, cols={"b": GOLD}).move_to([0, 4.3, 0])
        fitw(F, 7.6).move_to([0, 4.3, 0])
        self.play(FadeIn(F), run_time=0.8)
        show_box(self, stmt_box(F, "Gauss–Bonnet"))
        self.play(FadeIn(fitw(T("mặt cầu: K = 1/R²,  diện tích 4πR²", 32, INK), 8.2).move_to([0, 2.2, 0])), run_time=0.6)
        XS = [-3.2, -0.5, 2.5]
        hd = VGroup(*[fitw(T(c, 24, col), 2.4).move_to([x, 1.2, 0]) for c, x, col in zip(["R", "K · diện tích / 2π", "kết quả"], XS, [SOFT, GOLD, MINT])])
        self.play(FadeIn(hd), run_time=0.4)
        for k, R in enumerate((1, 2, 3)):
            y = 0.1 - 1.0 * k
            ex = "(1/%d)·4π·%d / 2π" % (R * R, R * R) if R > 1 else "1·4π / 2π"
            row = VGroup(T(str(R), 34, INK).move_to([XS[0], y, 0]), fitw(T(ex, 26, GOLD), 2.8).move_to([XS[1], y, 0]), T("2", 40, MINT).move_to([XS[2], y, 0]))
            self.play(FadeIn(row, shift=0.1 * UP), run_time=0.8)
            self.wait(0.8)
        self.play(FadeIn(fitw(T("độ cong: thông tin cục bộ; tích phân: số nguyên tôpô", 30, MINT), 8.2).move_to([0, -3.5, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("mặt xuyến: ∫K dA = 0, χ = 0", 30, GOLD), 8.2).move_to([0, -4.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("chỉ số điểm không = số vòng quay của trường", SOFT), ("Σ chỉ số = χ(M)", GOLD),
               ("ma trận: chỉ số = n − m", MINT), ("Atiyah–Singer: giải tích = tôpô", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.0) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Poincaré–Hopf"), 0.5)
        show_box(self, stmt_box(grp[3], "Định lý chỉ số"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("mặt hai lỗ: χ = −2", 40, GOLD, y=-3.2), para("Σ chỉ số các điểm không = ?", 34, INK, y=-4.4))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
