"""Reel rg-block-spin-flow (chương 6, bài 06_22 Nhóm tái chuẩn hoá).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching rg_block_spin.py RGBlockSpin
Gộp khối luật số đông trên ảnh Ising 2D ở T thấp / Tc / cao; decimation 1D K' = ½ ln cosh 2K (trôi về 0);
Migdal–Kadanoff K' = ½ ln cosh 4K với điểm bất động K* ≈ 0,305; ν = ln 2 / ln λ.   Lời dẫn: vo_scripts_rg_block_spin.py.
"""
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_rg_block_spin import BEATS

R1 = lambda K: 0.5 * np.log(np.cosh(2 * K))
R2 = lambda K: 0.5 * np.log(np.cosh(4 * K))
for K in (0.3, 1.0, 2.0):
    for s1 in (1, -1):
        for s3 in (1, -1):
            lhs = sum(np.exp(K * s2 * (s1 + s3)) for s2 in (1, -1))
            A = 2 * np.sqrt(np.cosh(2 * K))
            assert abs(lhs - A * np.exp(R1(K) * s1 * s3)) < 1e-9
lo, hi = 0.1, 1.0
for _ in range(80):
    m = (lo + hi) / 2
    if R2(m) < m: lo = m
    else: hi = m
KS = (lo + hi) / 2
assert abs(KS - 0.3047) < 0.002
LAM = 2 * np.tanh(4 * KS)
NU = np.log(2) / np.log(LAM)
assert 1.2 < NU < 1.45
assert abs(R1(1.0) - 0.6625) < 1e-3


def ising(T, N=96, sweeps=400, seed=1):
    rng = np.random.default_rng(seed)
    s = np.ones((N, N)) if T < 2.27 else rng.choice([-1, 1], (N, N))
    if abs(T - 2.27) < 0.01: s = rng.choice([-1, 1], (N, N))
    ii, jj = np.indices((N, N))
    for _ in range(sweeps):
        for par in (0, 1):
            nb = np.roll(s, 1, 0) + np.roll(s, -1, 0) + np.roll(s, 1, 1) + np.roll(s, -1, 1)
            dE = 2 * s * nb
            acc = (rng.random((N, N)) < np.exp(-dE / T)) & ((ii + jj) % 2 == par)
            s = np.where(acc, -s, s)
    return s


def block(s, rng):
    b = s.reshape(s.shape[0] // 2, 2, s.shape[1] // 2, 2).sum(axis=(1, 3))
    tie = rng.choice([-1, 1], b.shape)
    return np.where(b == 0, tie, np.sign(b))


TEMPS = [(1.9, "T thấp"), (2.27, "T tới hạn"), (3.2, "T cao")]
CONF = [ising(T) for T, _ in TEMPS]
_r = np.random.default_rng(3)
LEVELS = []
for c in CONF:
    lv = [c]
    for _ in range(3): lv.append(block(lv[-1], _r))
    LEVELS.append(lv)
assert abs(LEVELS[0][3].mean()) > 0.9


def img(s, col):
    up = np.array(col, float); dn = np.array([14, 16, 40], float)
    rgb = np.where(s[..., None] > 0, up, dn).astype(np.uint8)
    return ImageMobject(rgb, scale_to_resolution=1080).set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])


class RGBlockSpin(BeatScene):
    TITLE = "Nhóm tái chuẩn hoá: gộp khối"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        cols = [(141, 255, 189), (245, 197, 66), (255, 107, 107)]
        xs = [-2.9, 0.0, 2.9]
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Mô hình Ising 2D ở ba nhiệt độ")
        ims = []
        for k in range(3):
            im = img(LEVELS[k][0], cols[k]).set_width(2.6).move_to([xs[k], 2.6, 0])
            ims.append(im)
            self.play(FadeIn(im), FadeIn(T(TEMPS[k][1], 26, INK).move_to([xs[k], 1.0, 0])), run_time=0.8)
        ff = fitw(T("gộp khối 2×2 theo số đông, rồi lặp lại", 30, GOLD), 8.0).move_to([0, -0.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Phép gộp khối"))
        # minh hoạ một khối
        sq = Square(side_length=0.6, color=WHITE).move_to([xs[1] - 1.0, 3.6, 0])
        self.play(Create(sq), run_time=0.4)
        self.play(sq.animate.scale(0.5).set_fill(WHITE, 0.6), run_time=0.8)
        self.play(FadeOut(sq), run_time=0.3)
        self.hold(e)

        # ---------- block ----------
        e = self.beat("block")
        self.cap("Lặp lại: trật tự, tới hạn, nhiễu")
        for lv in (1, 2, 3):
            new = [img(LEVELS[k][lv], cols[k]).set_width(2.6).move_to([xs[k], 2.6, 0]) for k in range(3)]
            self.play(*[FadeTransform(ims[k], new[k]) for k in range(3)], run_time=1.4)
            ims = new
            self.play(FadeIn(T("bước %d" % lv, 22, SOFT).move_to([xs[0] - 1.0, 4.1 - 0.0, 0]).shift(RIGHT * 0.0)) if False else Wait(0.0), run_time=0.01)
            self.wait(0.8)
        self.play(FadeIn(T("trật tự", 24, MINT).move_to([xs[0], -2.2, 0])), FadeIn(T("giống nhau mọi thang", 22, GOLD).move_to([xs[1], -2.2, 0])), FadeIn(T("nhiễu", 24, RED).move_to([xs[2], -2.2, 0])), run_time=0.6)
        ff2 = fitw(T("điểm tới hạn = điểm bất động của dòng RG", 30, GOLD), 8.0).move_to([0, -3.6, 0])
        self.play(FadeIn(ff2), run_time=0.5)
        show_box(self, stmt_box(ff2, "Wilson"))
        self.hold(e)
        for im in ims: self.remove(im)
        self.clear_stage()

        # ---------- decimate ----------
        e = self.beat("decimate")
        self.cap("Một chiều: lấy tổng theo spin chẵn")
        rng = np.random.default_rng(5)
        sp = rng.choice([-1, 1], 9)
        arrows = VGroup()
        for i, s in enumerate(sp):
            x = -4.0 + i * 1.0
            arrows.add(Arrow([x, 3.0 - 0.45 * s, 0], [x, 3.0 + 0.45 * s, 0], buff=0, color=GOLD if i % 2 == 0 else C2, stroke_width=6))
        bonds = VGroup(*[Line([-4.0 + i, 3.0, 0], [-3.0 + i, 3.0, 0], color=DIM, stroke_width=2) for i in range(8)])
        self.play(Create(bonds), LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.1), run_time=1.5)
        self.play(FadeIn(T("K", 26, SOFT).move_to([-3.5, 3.5, 0])), run_time=0.3)
        odd = VGroup(*[arrows[i] for i in range(1, 9, 2)])
        self.play(odd.animate.set_opacity(0.15), run_time=1.0)
        nb = VGroup(*[ArcBetweenPoints([-4.0 + 2 * i, 2.2, 0], [-2.0 + 2 * i, 2.2, 0], angle=PI / 3, color=MINT, stroke_width=4) for i in range(4)])
        self.play(Create(nb), FadeIn(T("K'", 26, MINT).move_to([-3.0, 1.5, 0])), run_time=1.0)
        ff = fitw(T("K' = ½ ln cosh 2K", 40, GOLD), 7.0).move_to([0, -0.3, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Decimation"))
        self.play(FadeIn(fitw(T("Σ(s₂ = ±1) exp(K s₂ (s₁ + s₃)) = A · exp(K' s₁ s₃)", 28, INK), 8.2).move_to([0, -2.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- flow1d ----------
        e = self.beat("flow1d")
        self.cap("Dòng chảy 1D: mọi K trôi về 0")
        ox, W = -4.0, 8.0
        kx = lambda K: ox + W * K / 2.5
        self.play(FadeIn(Line([ox, 1.5, 0], [ox + W, 1.5, 0], color=DIM)), *[FadeIn(T(str(v), 22, SOFT).move_to([kx(v), 1.1, 0])) for v in (0, 1, 2)], FadeIn(T("K", 24, SOFT).move_to([ox + W + 0.2, 1.5, 0])), run_time=0.5)
        for K0, c, y in ((2.0, GOLD, 2.2), (1.2, MINT, 2.8), (0.5, C2, 3.4)):
            K = K0; d = Dot([kx(K), y, 0], radius=0.12, color=c); self.play(FadeIn(d, scale=2), run_time=0.3)
            for _ in range(5):
                K2 = R1(K)
                self.play(d.animate.move_to([kx(K2), y, 0]), run_time=0.5)
                self.add(Dot([kx(K2), y, 0], radius=0.05, color=c))
                K = K2
        ff = fitw(T("1D: không có điểm bất động K > 0 ⇒ không chuyển pha", 30, GOLD), 8.0).move_to([0, -0.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Ising 1D"))
        self.hold(e)
        self.clear_stage()

        # ---------- flow2d ----------
        e = self.beat("flow2d")
        self.cap("Hai chiều (Migdal–Kadanoff): K' = ½ ln cosh 4K")
        ox, oy, S = -3.6, -3.2, 9.0
        P = lambda a, b: np.array([ox + S * a, oy + S * b, 0])
        self.play(FadeIn(VGroup(Line(P(0, 0), P(0.8, 0), color=DIM), Line(P(0, 0), P(0, 0.8), color=DIM), Line(P(0, 0), P(0.8, 0.8), color=SOFT, stroke_width=2))), FadeIn(T("K", 22, SOFT).move_to(P(0.82, -0.03))), FadeIn(T("K'", 22, SOFT).move_to(P(-0.04, 0.8))), run_time=0.5)
        cv = VMobject(color=GOLD, stroke_width=5).set_points_smoothly([P(k, R2(k)) for k in np.linspace(0, 0.62, 80)])
        self.play(Create(cv), run_time=1.0)
        fp = Dot(P(KS, KS), radius=0.12, color=RED)
        self.play(FadeIn(fp, scale=3), FadeIn(T("K* ≈ 0,305", 26, RED).move_to(P(KS, KS) + np.array([1.4, -0.3, 0]))), run_time=0.6)
        for K0, c in ((0.28, C2), (0.33, MINT)):
            K = K0; pts = [P(K, 0)]
            for _ in range(5):
                K2 = R2(K)
                if K2 > 0.62: break
                pts += [P(K, K2), P(K2, K2)]
                K = K2
            self.play(Create(VMobject(color=c, stroke_width=3).set_points_as_corners(pts)), run_time=2.5)
        self.play(FadeIn(T("← mất trật tự", 24, C2).move_to(P(0.12, 0.62))), FadeIn(T("trật tự →", 24, MINT).move_to(P(0.58, 0.32))), run_time=0.5)
        ff = fitw(T("điểm bất động không ổn định = chuyển pha", 30, GOLD), 8.0).move_to([0, -4.2, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Điểm tới hạn"))
        self.hold(e)
        self.clear_stage()

        # ---------- exponent ----------
        e = self.beat("exponent")
        self.cap("Số mũ tới hạn từ độ dốc")
        ff = fitw(T("ν = ln 2 / ln λ,   λ = dK'/dK tại K*", 34, GOLD), 8.0).move_to([0, 3.8, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Tuyến tính hoá"))
        dk = ValueTracker(0.01)
        bar = always_redraw(lambda: VGroup(Rectangle(width=max(0.02, 60 * dk.get_value()), height=0.5, stroke_width=0, fill_color=MINT, fill_opacity=0.8).move_to([-4.0 + 30 * dk.get_value(), 1.6, 0]), T(("|K − K*| = %.3f" % dk.get_value()).replace(".", ","), 26, INK).move_to([0, 0.8, 0])))
        self.add(bar)
        for _ in range(3):
            self.play(dk.animate.set_value(dk.get_value() * LAM), run_time=1.0)
            self.wait(0.3)
        r = fitw(T(("λ ≈ %.3f  ⇒  ν ≈ %.2f   (Onsager: ν = 1)" % (LAM, NU)).replace(".", ","), 30, MINT), 8.2).move_to([0, -0.6, 0])
        self.play(FadeIn(r), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- universal ----------
        e = self.beat("universal")
        self.cap("Tính phổ quát")
        tgt = np.array([0, -1.6, 0])
        fpd = Dot(tgt, radius=0.18, color=RED); self.play(FadeIn(fpd, scale=3), run_time=0.4)
        srcs = [("nam châm", [-3.0, 3.6, 0], GOLD), ("chất lỏng tới hạn", [0, 4.0, 0], MINT), ("hợp kim", [3.0, 3.6, 0], C2)]
        for name, p, c in srcs:
            lb = T(name, 26, c).move_to(p)
            self.play(FadeIn(lb), run_time=0.3)
            path = CubicBezier(np.array(p) + DOWN * 0.4, np.array(p) + DOWN * 2.0, tgt + UP * 2.0 + RIGHT * (p[0] * 0.3), tgt + UP * 0.2)
            dd = Dot(np.array(p) + DOWN * 0.4, radius=0.1, color=c)
            self.play(Create(path.set_color(c)), MoveAlongPath(dd, path), run_time=1.4)
        ff = fitw(T("cùng điểm bất động ⇒ cùng số mũ tới hạn", 30, GOLD), 8.0).move_to([0, -3.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Phổ quát"))
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("gộp khối = đổi thang đo", SOFT), ("1D: K' = ½ ln cosh 2K → 0", MINT), ("2D: điểm bất động K* = điểm tới hạn", GOLD), ("độ dốc tại K* ⇒ số mũ ν", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for rr in grp:
            self.play(FadeIn(rr, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[2], "Dòng RG"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("Ising 1D, K = 1", 40, GOLD, y=1.0, w=8.0), para("sau một bước: K' = ?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
