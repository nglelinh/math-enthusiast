"""Reel fractal-uncertainty-cantor (chương 6, bài 06_30 Nguyên lý bất định fractal).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching fractal_uncertainty.py FractalUncertainty
Tập Cantor và tính xốp; Heisenberg cổ điển; ví dụ N = 9 (năng lượng ≈ 0,624 trên X); chuẩn ‖1_X F 1_X‖ với N = 3ⁿ giảm như N^(−β);
bàn bi-a ba đĩa và tập bị giam fractal; sóng ngẫu nhiên không trốn khỏi đĩa nhỏ; đường thẳng và định lý Cohen.
Lời dẫn: vo_scripts_fractal_uncertainty.py.
"""
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_fractal_uncertainty import BEATS


def cantor_idx(n):
    X = np.array([0])
    for k in range(n):
        X = np.concatenate([X, X + 2 * 3 ** k])
    return np.sort(X)


def fup_norm(n):
    N = 3 ** n; X = cantor_idx(n)
    F = np.exp(-2j * np.pi * np.outer(X, X) / N) / np.sqrt(N)
    return np.linalg.norm(F, 2)


NORMS = [fup_norm(n) for n in range(1, 8)]
assert abs(NORMS[0] - 1) < 1e-9 and all(NORMS[k + 1] < NORMS[k] for k in range(6))
X9 = cantor_idx(2); V9 = np.zeros(9); V9[X9] = 0.5
VH9 = np.abs(np.fft.fft(V9) / 3) ** 2
E9 = VH9[X9].sum()
assert list(X9) == [0, 2, 6, 8] and abs(VH9[0] - 4 / 9) < 1e-12 and abs(E9 - 0.6241) < 1e-3 and abs(VH9.sum() - 1) < 1e-12
X27 = cantor_idx(3); v27 = np.zeros(27); v27[X27] = 1 / np.sqrt(8)
assert abs(np.abs(np.fft.fft(v27)[0] / np.sqrt(27)) ** 2 - 8 / 27) < 1e-12

RD, AD = 2.2, 1.0
CD = [np.array([RD * np.cos(t), RD * np.sin(t)]) / np.sqrt(3) for t in (0, 2 * np.pi / 3, 4 * np.pi / 3)]


def ray(th, mx=40):
    p = np.array([-6.0, 0.0]); d = np.array([np.cos(th), np.sin(th)]); pts = [p.copy()]; last = -1
    for _ in range(mx):
        best = None
        for i, c in enumerate(CD):
            if i == last: continue
            w = p - c; b = w @ d; q = w @ w - AD * AD; disc = b * b - q
            if disc < 0: continue
            t = -b - np.sqrt(disc)
            if t > 1e-9 and (best is None or t < best[0]): best = (t, i)
        if best is None:
            pts.append(p + 3.0 * d); break
        t, i = best; p = p + t * d; nrm = (p - CD[i]) / AD; d = d - 2 * (d @ nrm) * nrm; pts.append(p.copy()); last = i
    return pts


THS = np.linspace(-0.35, 0.35, 1400)
NB = np.array([len(ray(t)) - 2 for t in THS])
assert NB.max() >= 15 and (NB <= 2).mean() > 0.6

rw = np.random.default_rng(4)
G = np.linspace(0, 1, 220); XX, YY = np.meshgrid(G, G)
ang = rw.random(120) * 2 * np.pi; ph = rw.random(120) * 2 * np.pi
WAVE = sum(np.cos(110 * (np.cos(a) * XX + np.sin(a) * YY) + p) for a, p in zip(ang, ph))
WI = WAVE ** 2 / (WAVE ** 2).sum()
_R = []
for _s in np.linspace(0, 1, 60):
    _m = (XX - 0.5 - 0.33 * np.cos(2 * np.pi * _s)) ** 2 + (YY - 0.5 - 0.33 * np.sin(4 * np.pi * _s)) ** 2 < 0.12 ** 2
    _R.append(WI[_m].sum() / _m.mean())
assert min(_R) > 0.5


def wave_img():
    v = np.clip(WAVE ** 2 / np.percentile(WAVE ** 2, 99), 0, 1) ** 0.7
    rgb = np.zeros(WAVE.shape + (3,), np.uint8)
    rgb[..., 0] = (30 + 110 * v).astype(np.uint8); rgb[..., 1] = (20 + 230 * v).astype(np.uint8); rgb[..., 2] = (60 + 160 * v).astype(np.uint8)
    return ImageMobject(rgb, scale_to_resolution=1080)


def disk_mass(cx, cy, r=0.12):
    m = (XX - cx) ** 2 + (YY - cy) ** 2 < r * r
    return WI[m].sum(), m.mean()


class FractalUncertainty(BeatScene):
    TITLE = "Nguyên lý bất định fractal"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Tập Cantor: lỗ ở mọi thang đo")
        W = 5.4; x0 = -4.3
        segs = [(0.0, 1.0)]
        rows = VGroup()
        for g in range(6):
            y = 4.4 - 0.9 * g
            row = VGroup(*[Line([x0 + W * a, y, 0], [x0 + W * b, y, 0], color=interpolate_color(ManimColor(GOLD), ManimColor(MINT), g / 5), stroke_width=14) for a, b in segs])
            if g == 0:
                self.play(Create(row), run_time=0.8)
            else:
                self.play(TransformFromCopy(rows[-1], row), run_time=0.9)
            rows.add(row)
            self.play(FadeIn(T(("%d đoạn, tổng %.3f" % (len(segs), (2 / 3) ** g)).replace(".", ","), 20, SOFT).move_to([2.75, y, 0])), run_time=0.3)
            segs = [s for a, b in segs for s in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]
        zr = Rectangle(width=W / 9 + 0.1, height=1.2, color=WHITE).move_to([x0 + W / 18, 4.4 - 0.9 * 4, 0])
        self.play(Create(zr), run_time=0.5)
        self.play(zr.animate.stretch_to_fit_width(W / 3 + 0.1).move_to([x0 + W / 6, 4.4 - 0.9 * 3, 0]), run_time=1.2)
        self.play(zr.animate.stretch_to_fit_width(W + 0.1).move_to([x0 + W / 2, 4.4 - 0.9 * 1, 0]), run_time=1.2)
        ff = fitw(T("mọi khoảng con đều thiếu một tỉ lệ cố định", 28, GOLD), 8.2).move_to([0, -2.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Tính xốp"))
        self.hold(e)
        self.clear_stage()

        # ---------- classic ----------
        e = self.beat("classic")
        self.cap("Hẹp trong x ⇒ rộng trong tần số")
        st = ValueTracker(0.8)
        lx, rx, by = -2.3, 2.3, 1.0
        ax = VGroup(Line([lx - 1.9, by, 0], [lx + 1.9, by, 0], color=DIM), Line([rx - 1.9, by, 0], [rx + 1.9, by, 0], color=DIM))
        self.play(FadeIn(ax), FadeIn(T("f(x)", 26, GOLD).move_to([lx, by - 0.5, 0])), FadeIn(T("f̂(ξ)", 26, MINT).move_to([rx, by - 0.5, 0])), run_time=0.5)
        def bell(cx, s, col, h):
            return VMobject(color=col, stroke_width=5).set_points_smoothly([np.array([cx + u, by + h * np.exp(-u * u / (2 * s * s)), 0]) for u in np.linspace(-1.85, 1.85, 90)])
        fb = always_redraw(lambda: bell(lx, st.get_value(), GOLD, 2.6))
        gb = always_redraw(lambda: bell(rx, 0.25 / st.get_value(), MINT, 2.6))
        rd = always_redraw(lambda: T(("Δx = %.2f   Δξ = %.2f   tích = 0,25" % (st.get_value(), 0.25 / st.get_value())).replace(".", ","), 26, INK).move_to([0, -0.4, 0]))
        self.add(fb, gb, rd)
        self.play(st.animate.set_value(0.18), run_time=3.5)
        self.play(st.animate.set_value(1.0), run_time=3.5)
        self.play(st.animate.set_value(0.5), run_time=1.5)
        ff = fitw(T("Δx · Δξ ≥ hằng số", 34, GOLD), 8.0).move_to([0, -2.2, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Heisenberg"))
        self.play(FadeIn(fitw(T("thay khoảng hẹp bằng tập fractal?", 28, MINT), 8.0).move_to([0, -4.0, 0])), run_time=0.5)
        self.hold(e)
        self.remove(fb, gb, rd)
        self.clear_stage()

        # ---------- discrete ----------
        e = self.beat("discrete")
        self.cap("N = 9: X = {0, 2, 6, 8}")
        def bars(vals, y0, col_in, col_out, hmax, lab):
            g = VGroup()
            for k, v in enumerate(vals):
                c = col_in if k in X9 else col_out
                h = max(0.02, hmax * v)
                g.add(Rectangle(width=0.55, height=h, stroke_width=0, fill_color=c, fill_opacity=0.95).move_to([-3.6 + 0.9 * k, y0 + h / 2, 0]))
                g.add(T(str(k), 20, SOFT).move_to([-3.6 + 0.9 * k, y0 - 0.3, 0]))
            g.add(T(lab, 24, INK).move_to([0, y0 + hmax * 0.55 + 0.6, 0]))
            return g
        top = bars(V9 ** 2, 2.4, GOLD, DIM, 4.0, "|v|²: sống trên X")
        self.play(FadeIn(top, lag_ratio=0.05), run_time=1.2)
        bot = bars(VH9, -2.4, MINT, RED, 4.0, "|v̂|²: rải ra khắp nơi")
        self.play(TransformFromCopy(top, bot), run_time=2.0)
        tot = ValueTracker(0)
        rd = always_redraw(lambda: T(("năng lượng trên X: %.3f" % tot.get_value()).replace(".", ","), 28, MINT).move_to([0, -3.4, 0]))
        self.add(rd)
        self.play(tot.animate.set_value(E9), run_time=2.0)
        ff = fitw(T("chỉ ≈ 62% còn lại trên X, phần còn lại tràn vào lỗ", 26, GOLD), 8.2).move_to([0, -4.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Rò rỉ"))
        self.hold(e)
        self.remove(rd)
        self.clear_stage()

        # ---------- scaling ----------
        e = self.beat("scaling")
        self.cap("N = 3ⁿ: chuẩn của 1ₓ F 1ₓ")
        ox, oy, Wd, Hh = -3.4, -0.6, 6.8, 4.2
        gx = lambda n: ox + Wd * (n - 1) / 6; gy = lambda v: oy + Hh * (v - 0.5) / 0.5
        self.play(FadeIn(VGroup(Line([ox, oy, 0], [ox + Wd, oy, 0], color=DIM), Line([ox, oy, 0], [ox, oy + Hh, 0], color=DIM))), *[FadeIn(T(str(n), 22, SOFT).move_to([gx(n), oy - 0.35, 0])) for n in range(1, 8)], FadeIn(T("n", 24, SOFT).move_to([ox + Wd + 0.3, oy, 0])), FadeIn(T("1", 22, SOFT).move_to([ox - 0.3, gy(1.0), 0])), FadeIn(T("0,5", 22, SOFT).move_to([ox - 0.4, oy, 0])), run_time=0.6)
        prev = None
        for n, v in zip(range(1, 8), NORMS):
            d = Dot([gx(n), gy(v), 0], radius=0.1, color=GOLD)
            anims = [FadeIn(d, scale=2)]
            if prev is not None: anims.append(Create(Line(prev, d.get_center(), color=GOLD, stroke_width=4)))
            lb = T(("%.3f" % v).replace(".", ","), 20, INK).next_to(d, UP, buff=0.12)
            self.play(*anims, FadeIn(lb), run_time=0.7)
            prev = d.get_center()
        cur = VMobject(color=MINT, stroke_width=3).set_points_smoothly([np.array([gx(n), gy(NORMS[-1] * (3 ** (7 - n)) ** 0.0768), 0]) for n in np.linspace(1.5, 7, 30)])
        self.play(Create(cur), FadeIn(T("≈ N⁻ᵝ, β ≈ 0,077", 26, MINT).move_to([1.8, gy(0.85), 0])), run_time=1.2)
        ff = fitw(T("‖1ₓ F 1ₓ‖ ≤ C · N⁻ᵝ, với β > 0", 32, GOLD), 8.0).move_to([0, -2.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Bất định fractal"))
        f2 = fitw(T("Bourgain–Dyatlov (2018): mọi tập xốp một chiều", 26, MINT), 8.2).move_to([0, -4.2, 0])
        self.play(FadeIn(f2), run_time=0.5)
        show_box(self, stmt_box(f2, "Định lý"))
        self.hold(e)
        self.clear_stage()

        # ---------- trapped ----------
        e = self.beat("trapped")
        self.cap("Bi-a ba đĩa: tia bị giam")
        sc = 0.75; org = np.array([0.9, 2.6, 0])
        P = lambda q: org + sc * np.array([q[0], q[1], 0])
        disks = VGroup(*[Circle(radius=AD * sc, color=SOFT, stroke_width=4, fill_color=SOFT, fill_opacity=0.15).move_to(P(c)) for c in CD])
        self.play(FadeIn(disks), run_time=0.6)
        order = np.argsort(-NB)
        picks = [THS[order[0]], THS[order[5]], THS[400], THS[1000], THS[order[20]]]
        cols = [GOLD, MINT, DIM, DIM, RED]
        for th, c in zip(picks, cols):
            pts = [P(q) for q in ray(th)]
            pts = [np.clip(p, [-4.4, -0.2, 0], [4.4, 6.0, 0]) for p in pts]
            path = VMobject(color=c, stroke_width=3).set_points_as_corners(pts)
            dot = Dot(pts[0], radius=0.08, color=c)
            self.add(dot)
            self.play(Create(path), MoveAlongPath(dot, path), run_time=min(3.0, 0.8 + 0.12 * len(pts)), rate_func=linear)
            self.play(path.animate.set_stroke(opacity=0.35), FadeOut(dot), run_time=0.2)
        ox, oy = -4.0, -4.2
        hist = VGroup(*[Line([ox + 8.0 * k / len(THS), oy, 0], [ox + 8.0 * k / len(THS), oy + 0.1 * min(NB[k], 22), 0], color=interpolate_color(ManimColor(SOFT), ManimColor(GOLD), min(NB[k], 12) / 12), stroke_width=1.6) for k in range(len(THS))])
        self.play(LaggedStart(*[Create(l) for l in hist], lag_ratio=0.002), run_time=3.0)
        self.play(FadeIn(T("số lần bật theo góc bắn", 24, SOFT).move_to([0, oy - 0.4, 0])), run_time=0.3)
        ff = fitw(T("tập bị giam mãi là một tập Cantor xốp", 28, GOLD), 8.2).move_to([0, -0.8, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Fractal"))
        self.hold(e)
        self.clear_stage()

        # ---------- spread ----------
        e = self.beat("spread")
        self.cap("Sóng không thể trốn")
        im = wave_img().set_width(7.0).move_to([0, 1.8, 0])
        self.play(FadeIn(im), run_time=0.8)
        L0 = im.get_corner(DL); S = 7.0
        ct = ValueTracker(0)
        path = lambda s: (0.5 + 0.33 * np.cos(2 * np.pi * s), 0.5 + 0.33 * np.sin(4 * np.pi * s))
        cir = always_redraw(lambda: Circle(radius=0.12 * S, color=GOLD, stroke_width=4).move_to(L0 + S * np.array([path(ct.get_value())[0], path(ct.get_value())[1], 0])))
        def rtxt():
            m, a = disk_mass(*path(ct.get_value()))
            return T(("khối lượng / diện tích = %.2f" % (m / a)).replace(".", ","), 28, INK).move_to([0, -2.3, 0])
        rd = always_redraw(rtxt)
        self.add(cir, rd)
        self.play(ct.animate.set_value(1.0), run_time=9.0, rate_func=linear)
        ff = fitw(T("Dyatlov–Jin (2018): mọi miền mở giữ một phần khối lượng", 26, GOLD), 8.2).move_to([0, -3.7, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Định lý"))
        self.hold(e)
        self.remove(im, cir, rd)
        self.clear_stage()

        # ---------- lines ----------
        e = self.beat("lines")
        self.cap("Nhiều chiều: đường thẳng phá vỡ")
        lc, rc = np.array([-2.2, 2.4, 0]), np.array([2.2, 2.4, 0])
        self.play(FadeIn(Square(side_length=3.6, color=DIM).move_to(lc)), FadeIn(Square(side_length=3.6, color=DIM).move_to(rc)), FadeIn(T("không gian", 24, GOLD).move_to(lc + DOWN * 2.2)), FadeIn(T("tần số", 24, MINT).move_to(rc + DOWN * 2.2)), run_time=0.5)
        at = ValueTracker(0.3)
        l1 = always_redraw(lambda: Line(lc - 1.6 * np.array([np.cos(at.get_value()), np.sin(at.get_value()), 0]), lc + 1.6 * np.array([np.cos(at.get_value()), np.sin(at.get_value()), 0]), color=GOLD, stroke_width=7))
        l2 = always_redraw(lambda: Line(rc - 1.6 * np.array([-np.sin(at.get_value()), np.cos(at.get_value()), 0]), rc + 1.6 * np.array([-np.sin(at.get_value()), np.cos(at.get_value()), 0]), color=MINT, stroke_width=7))
        self.add(l1, l2)
        self.play(at.animate.set_value(0.3 + PI), run_time=6.0, rate_func=linear)
        ff = fitw(T("hàm trên đường thẳng ⇒ f̂ trên đường vuông góc", 26, INK), 8.2).move_to([0, -0.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        f2 = fitw(T("Cohen (2023): xốp theo mọi đường thẳng ⇒ FUP mọi chiều", 26, GOLD), 8.2).move_to([0, -2.4, 0])
        self.play(FadeIn(f2), run_time=0.5)
        show_box(self, stmt_box(f2, "Định lý"))
        self.hold(e)
        self.remove(l1, l2)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("Cantor: lỗ ở mọi thang đo", SOFT), ("f và f̂ không cùng sống trên tập xốp", MINT), ("tập bị giam của hệ hỗn loạn: fractal xốp", GOLD), ("sóng năng lượng cao không thể trốn", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.6) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for rr in grp:
            self.play(FadeIn(rr, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "FUP"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("N = 27, Cantor 8 điểm, v đều, ‖v‖ = 1", 36, GOLD, y=1.0, w=8.0), para("|v̂(0)|² = ?", 40, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
