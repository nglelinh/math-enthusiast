"""Reel elliptic-chord-tangent (chương 1, bài 01_04 Giả thuyết Birch và Swinnerton-Dyer).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching elliptic_chord_tangent.py EllipticChordTangent
Các phép biến đổi: y = x + 5 thế vào y² = x³ + 17 → x³ − x² − 10x − 8 = 0; Viète x₃ = m² − x₁ − x₂ = 4;
phân tích (x + 2)(x + 1)(x − 4); tiếp tuyến trên y² = x³ − 2 tại (3, 5): 2yy' = 3x², m = 27/10, x = m² − 6 = 129/100,
2P = (129/100, −383/1000); số chữ số của nP; đếm điểm modulo 23; tích ∏ N_p/p cho hạng 1 (x³ − 2) và hạng 0 (x³ + 1).
Lời dẫn và mốc giây: vo_scripts_elliptic_chord_tangent.py.
"""
from me_kit import *
from vo_scripts_elliptic_chord_tangent import BEATS
from fractions import Fraction as F
from math import log


def ec_add(P, Q, a=0):
    (x1, y1), (x2, y2) = P, Q
    m = (3 * x1 * x1 + a) / (2 * y1) if P == Q else (y2 - y1) / (x2 - x1)
    x3 = m * m - x1 - x2
    return x3, -(m * (x3 - x1) + y1)


assert ec_add((F(-2), F(3)), (F(-1), F(4))) == (4, -9)
assert ec_add((F(2), F(5)), (F(4), F(9))) == (-2, 3)
P3 = (F(3), F(5))
P2 = ec_add(P3, P3)
assert P2 == (F(129, 100), F(-383, 1000)) and P2[0] ** 3 - 2 == P2[1] ** 2
MULT = [P3, P2]
for _ in range(4):
    MULT.append(ec_add(MULT[-1], P3))
DIG = [len(str(p[0].denominator)) for p in MULT]
assert DIG == [1, 3, 5, 8, 15, 21]
for x, y in ((-2, 3), (-1, 4), (2, 5), (4, 9), (8, 23)):
    assert y * y == x ** 3 + 17
# x³ − x² − 10x − 8 = (x + 2)(x + 1)(x − 4)
assert all(x ** 3 - x * x - 10 * x - 8 == (x + 2) * (x + 1) * (x - 4) for x in range(-5, 6))


def primes(n):
    return [p for p in range(2, n + 1) if all(p % k for k in range(2, int(p ** 0.5) + 1))]


def count(p, b):
    sq = {}
    for y in range(p):
        sq[y * y % p] = sq.get(y * y % p, 0) + 1
    return 1 + sum(sq.get((x ** 3 + b) % p, 0) for x in range(p))


PR = [p for p in primes(1500) if p > 3]
assert count(5, -2) == 6 and count(7, -2) == 7          # khớp ví dụ trong bài (p = 5, 7)
RUN = {}
for b in (-2, 1):
    acc, out = 0.0, []
    for p in PR:
        acc += log(count(p, b) / p)
        out.append((p, acc))
    RUN[b] = out
assert RUN[-2][-1][1] > RUN[1][-1][1] + 1.0                 # hạng 1 lớn dần nhanh hơn hạng 0
PTS23 = [(x, y) for x in range(23) for y in range(23) if (y * y - x ** 3 + 2) % 23 == 0]
assert len(PTS23) + 1 == count(23, -2)

VIS_Y = 1.6
EQ_Y = -3.35
TAG_Y = -4.45


class EllipticChordTangent(BeatScene):
    TITLE = "Cộng điểm trên đường cong elliptic"
    VO = {n: s for _, n, s in BEATS}

    def frame_for(self, b, xr, yr):
        x0, x1 = xr
        y0, y1 = yr
        W, H = 7.4, 6.6
        cx, cy = 0.0, VIS_Y + 0.2

        def P(x, y):
            return np.array([cx - W / 2 + (x - x0) / (x1 - x0) * W, cy - H / 2 + (y - y0) / (y1 - y0) * H, 0])
        xs0 = -abs(b) ** (1 / 3) * np.sign(b)
        xs = np.concatenate([xs0 + (x1 - xs0) * (np.linspace(0, 1, 300) ** 2)])
        up = [P(x, np.sqrt(max(x ** 3 + b, 0))) for x in xs if np.sqrt(max(x ** 3 + b, 0)) <= y1]
        dn = [P(x, -np.sqrt(max(x ** 3 + b, 0))) for x in xs if np.sqrt(max(x ** 3 + b, 0)) <= y1]
        curve = VMobject().set_points_smoothly(dn[::-1] + up[1:]).set_stroke(SOFT, 3.5)
        axes = VGroup(Line(P(x0, 0), P(x1, 0), color=DIM, stroke_width=1.5), Line(P(0, y0), P(0, y1), color=DIM, stroke_width=1.5))
        return P, curve, axes

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("y² = x³ + 17 và các điểm nguyên của nó")
        P, curve, axes = self.frame_for(17, (-3.2, 9.0), (-26, 26))
        self.play(Create(axes), run_time=0.6)
        t = ValueTracker(0)
        pts = curve.get_all_points()
        fol = PathFollower(list(pts[::4]))
        pen = glow_dot(fol.point_at(0), GOLD, radius=0.05, halo=0.22)
        pen.add_updater(lambda m: m.move_to(fol.point_at(t.get_value())))
        self.add(pen)
        self.play(Create(curve), t.animate.set_value(1), run_time=4.0, rate_func=linear)
        pen.clear_updaters()
        self.play(FadeOut(pen), run_time=0.3)
        ipts = [(-2, 3), (-1, 4), (2, 5), (4, 9), (8, 23)]
        dots = VGroup()
        for i, (x, y) in enumerate(ipts):
            for s in (1, -1):
                d = glow_dot(P(x, s * y), spectral_n(i, 5), radius=0.06, halo=0.22)
                dots.add(d)
        labs = VGroup(*[T("(%d, %d)" % (x, y), 20, spectral_n(i, 5)).next_to(P(x, y), UL if x < 0 else RIGHT, buff=0.08) for i, (x, y) in enumerate(ipts)])
        self.play(LaggedStart(*[FadeIn(d, scale=2) for d in dots], lag_ratio=0.12), LaggedStart(*[FadeIn(l) for l in labs], lag_ratio=0.25), run_time=3.0)
        self.hold(e)

        # ---------- dây cung ----------
        e = self.beat("chord")
        self.cap("Đường thẳng qua P và Q cắt thêm điểm thứ ba")
        self.play(labs[2:].animate.set_opacity(0.2), *[d.animate.set_opacity(0.25) for k, d in enumerate(dots) if k >= 4], run_time=0.5)
        Pp, Qp = P(-2, 3), P(-1, 4)
        pl = VGroup(T("P", 28, C1).next_to(Pp, DL, buff=0.08), T("Q", 28, C3).next_to(Qp, UL, buff=0.08))
        self.play(FadeIn(pl), run_time=0.5)
        line = Line(P(-3.2, 1.8), P(9.0, 14.0), color=CT if False else C2, stroke_width=3)
        lt = ValueTracker(0.0)
        lpen = glow_dot(P(-3.2, 1.8), C2, radius=0.05, halo=0.22)
        lpen.add_updater(lambda m: m.move_to(P(-3.2 + 12.2 * lt.get_value(), 1.8 + 12.2 * lt.get_value())))
        self.add(lpen)
        self.play(Create(line), lt.animate.set_value(1), run_time=2.5, rate_func=linear)
        lpen.clear_updaters()
        self.remove(lpen)
        R = P(4, 9)
        Rd = glow_dot(R, GOLD, radius=0.08, halo=0.3)
        self.play(FadeIn(Rd, scale=2.5), flash(R, GOLD), run_time=0.9)
        Rm = P(4, -9)
        refl = DashedLine(R, Rm, color=GOLD, stroke_width=2.5)
        Rmd = glow_dot(Rm, RED, radius=0.08, halo=0.3)
        self.play(Create(refl), run_time=0.8)
        self.play(FadeIn(Rmd, scale=2.5), flash(Rm, RED), run_time=0.8)
        pq = T("P + Q = (4, −9)", 28, RED).next_to(Rm, RIGHT, buff=0.15)
        self.play(FadeIn(pq), run_time=0.5)
        self.hold(e)
        self.play(FadeOut(VGroup(labs, dots[4:])), run_time=0.4)

        # ---------- thế đường thẳng ----------
        e = self.beat("subst")
        self.cap("Biến đổi: thế y = x + 5 vào đường cong")
        cs = {"m": C2, "y": C2, "c3": SOFT}
        S0 = X("{m|m = (4 − 3)/(−1 + 2) = 1} {c|,} {y|y = x + 5}", 36, cols=cs).move_to([0, EQ_Y + 0.9, 0])
        self.play(FadeIn(S0), run_time=0.8)
        S1 = X("{y|(x + 5)}^{2} {eq|=} {c3|x^{3} + 17}", 52, cols=cs).move_to([0, EQ_Y - 0.2, 0])
        self.play(TransformFromCopy(S0["y"], S1["y"]), FadeIn(S1["eq"]), FadeIn(S1["c3"]), run_time=1.3)
        self.add(S1)
        self.wait(0.8)
        S2 = X("{y|x^{2} + 10x + 25} {eq|=} {c3|x^{3} + 17}", 50, cols=cs).move_to([0, EQ_Y - 0.2, 0])
        morph(self, S1, S2, hl=["y"], rt=1.3)
        S3 = X("{a|x^{3}} {b|− x^{2}} {c|− 10x} {d|− 8} {eq|=} {z|0}", 54, cols={"a": SOFT, "b": C2, "c": C2, "d": GOLD}).move_to([0, EQ_Y - 0.2, 0])
        morph(self, S2, S3, hl=["y", "c3"], src={"a": "c3", "b": "y", "c": "y", "d": "y", "z": "eq"}, rt=1.6)
        tag = step_tag("chuyển vế: x³ + 17 − x² − 10x − 25 = 0", TAG_Y)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.play(FadeOut(tag), FadeOut(S0), run_time=0.4)

        # ---------- Viète ----------
        e = self.beat("vieta")
        self.cap("Viète: tổng ba nghiệm = m²")
        V1 = X("{x1|(−2)} {p|+} {x2|(−1)} {p2|+} {x3|x_{3}} {eq|=} {m|m^{2} = 1}", 48, cols={"x1": C1, "x2": C3, "x3": GOLD, "m": C2}).move_to([0, EQ_Y + 1.0, 0])
        self.play(TransformFromCopy(S3["b"], V1["m"]), FadeIn(VGroup(*[V1[k] for k in ("x1", "p", "x2", "p2", "x3", "eq")])), run_time=1.3)
        self.add(V1)
        self.wait(0.8)
        V2 = X("{x3|x_{3}} {eq|=} {m|1} {mi|+} {x1|2} {mi2|+} {x2|1} {eq2|=} {r|4}", 52, cols={"x1": C1, "x2": C3, "x3": GOLD, "m": C2, "r": GOLD}).move_to([0, EQ_Y + 1.0, 0])
        morph(self, V1, V2, hl=["x1", "x2", "m"], rt=1.5)
        self.play(flash(R, GOLD), Indicate(Rd, color=GOLD), run_time=0.9)
        V3 = X("{x3|x_{3}} {eq|=} {m|m^{2}} {mi|−} {x1|x_{1}} {mi2|−} {x2|x_{2}}", 54, cols={"x1": C1, "x2": C3, "x3": GOLD, "m": C2}).move_to([0, TAG_Y, 0])
        self.play(TransformFromCopy(V2, V3), run_time=1.3)
        self.add(V3)
        self.hold(e)
        self.play(FadeOut(V2), FadeOut(V3), run_time=0.4)

        # ---------- phân tích ----------
        e = self.beat("factor")
        self.cap("Kiểm tra: ba nghiệm là ba giao điểm")
        Fq = X("{a|(x + 2)} {b|(x + 1)} {c|(x − 4)} {eq|=} {z|0}", 56, cols={"a": C1, "b": C3, "c": GOLD}).move_to([0, EQ_Y - 0.2, 0])
        morph(self, S3, Fq, hl=["a", "b", "c", "d"], src={"a": "b", "b": "c", "c": "d"}, rt=1.6)
        for k, pnt, col in (("a", Pp, C1), ("b", Qp, C3), ("c", R, GOLD)):
            ar = Arrow(Fq[k].get_top(), pnt, buff=0.15, color=col, stroke_width=2.5, max_tip_length_to_length_ratio=0.06)
            self.play(GrowArrow(ar), flash(pnt, col, run_time=0.7), run_time=0.8)
            self.play(FadeOut(ar), run_time=0.3)
        self.hold(e)
        self.clear_stage()

        # ---------- đường cong y² = x³ − 2 ----------
        e = self.beat("curve2")
        self.cap("Đường cong trong bài: y² = x³ − 2, P = (3, 5)")
        P2f, curve2, axes2 = self.frame_for(-2, (-0.5, 4.5), (-9, 9))
        self.play(Create(axes2), Create(curve2), run_time=2.0)
        p3 = P2f(3, 5)
        d3 = glow_dot(p3, C1, radius=0.08, halo=0.3)
        l3 = T("P = (3, 5)", 26, C1).next_to(p3, LEFT, buff=0.15)
        self.play(FadeIn(d3, scale=2), FadeIn(l3), run_time=0.8)
        q = para("chỉ có một điểm: kẻ đường thẳng nào?", 30, GOLD, y=EQ_Y)
        self.play(FadeIn(q), run_time=0.6)
        self.hold(e)
        self.play(FadeOut(q), run_time=0.3)

        # ---------- tiếp tuyến ----------
        e = self.beat("tangent")
        self.cap("Biến đổi: tiếp tuyến tại P, nghiệm kép x = 3")
        m = 27 / 10
        tl = Line(P2f(-0.5, 5 + m * (-3.5)), P2f(4.5, 5 + m * 1.5), color=C2, stroke_width=3)
        # tiếp tuyến xoay dần vào đúng chỗ
        ang = ValueTracker(0.2)

        def tline():
            mm = ang.get_value()
            return Line(P2f(-0.5, 5 + mm * (-3.5)), P2f(4.5, 5 + mm * 1.5), color=C2, stroke_width=3)
        TL = always_redraw(tline)
        self.add(TL)
        self.play(ang.animate.set_value(m), run_time=2.0, rate_func=smooth)
        T1 = X("{a|2y} {b|y'} {eq|=} {c|3x^{2}}", 52, cols={"a": C6, "c": SOFT, "b": C2}).move_to([0, EQ_Y + 0.6, 0])
        self.play(FadeIn(T1), run_time=0.7)
        T2 = X("{b|m} {eq|=} {c|3·3^{2}//2·5} {eq2|=} {r|27//10}", 52, cols={"c": SOFT, "b": C2, "r": C2}).move_to([0, EQ_Y + 0.6, 0])
        morph(self, T1, T2, hl=["a", "c"], src={"r": "c"}, rt=1.4)
        T3 = X("{x|x} {eq|=} {m|m^{2}} {mi|−} {two|2·3} {eq2|=} {f|729//100} {mi2|−} {s|6} {eq3|=} {r|129//100}", 44, cols={"m": C2, "two": C1, "r": GOLD, "f": C2}).move_to([0, TAG_Y - 0.1, 0])
        fitw(T3, 8.4)
        self.play(FadeIn(T3, shift=0.2 * UP), run_time=1.0)
        self.hold(e)

        # ---------- 2P ----------
        e = self.beat("double")
        self.cap("2P = (129/100, −383/1000)")
        x2, y2 = 1.29, 0.383
        tp = P2f(x2, y2)
        tpd = glow_dot(tp, GOLD, radius=0.07, halo=0.26)
        self.play(FadeIn(tpd, scale=2), flash(tp, GOLD), run_time=0.8)
        bp = P2f(x2, -y2)
        self.play(Create(DashedLine(tp, bp, color=GOLD)), run_time=0.6)
        bpd = glow_dot(bp, RED, radius=0.08, halo=0.3)
        self.play(FadeIn(bpd, scale=2), flash(bp, RED), run_time=0.8)
        self.play(FadeOut(T2), FadeOut(T3), run_time=0.4)
        C1q = X("{x|(129/100)}^{3} {mi|−} {two|2} {eq|=} {f|2146689 − 2000000//1000000}", 40, cols={"x": GOLD}).move_to([0, EQ_Y + 0.6, 0])
        fitw(C1q, 8.4)
        self.play(FadeIn(C1q), run_time=0.8)
        C2q = X("{eq|=} {f|146689//1000000} {eq2|=} {y|(383/1000)}^{2}", 44, cols={"y": RED}).move_to([0, TAG_Y - 0.2, 0])
        self.play(TransformFromCopy(C1q["f"], C2q["f"]), FadeIn(VGroup(C2q["eq"], C2q["eq2"], C2q["y"])), run_time=1.3)
        self.add(C2q)
        self.play(flash(C2q["y"].get_center(), MINT), run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- độ cao tăng ----------
        e = self.beat("heights")
        self.cap("Số chữ số ở mẫu của x(nP)")
        bars = VGroup()
        for i, dg in enumerate(DIG):
            h = 0.25 * dg
            b = Rectangle(width=0.8, height=h, stroke_width=0, fill_color=spectral_n(i, 6), fill_opacity=0.85)
            b.move_to([-3.0 + i * 1.2, -2.0 + h / 2, 0])
            lab = VGroup(T("%dP" % (i + 1) if i else "P", 24, spectral_n(i, 6)).next_to(b, DOWN, buff=0.12),
                         T(str(dg), 24, INK).next_to(b, UP, buff=0.1))
            bars.add(VGroup(b, lab))
        for b in bars:
            self.play(GrowFromEdge(b[0], DOWN), FadeIn(b[1]), run_time=0.8)
        ex = para("mẫu của x(4P) = 58675600", 26, SOFT, y=EQ_Y - 0.6)
        self.play(FadeIn(ex), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- Mordell ----------
        e = self.beat("mordell")
        self.cap("Mordell (1922): hữu hạn điểm sinh ra tất cả")
        P2f, curve2, axes2 = self.frame_for(-2, (-0.5, 4.5), (-9, 9))
        self.play(FadeIn(axes2), FadeIn(curve2), run_time=0.8)
        visible = [(k + 1, p) for k, p in enumerate(MULT) if -0.5 < float(p[0]) < 4.5 and abs(float(p[1])) < 9]
        for k, (x_, y_) in visible:
            pp = P2f(float(x_), float(y_))
            self.play(FadeIn(glow_dot(pp, spectral_n(k - 1, 6), radius=0.07, halo=0.26), scale=2),
                      FadeIn(T("%dP" % k if k > 1 else "P", 22, spectral_n(k - 1, 6)).next_to(pp, RIGHT, buff=0.1)), run_time=0.8)
        Mw = X("{E|E(ℚ)} {eq|=} {z|{ nP : n ∈ ℤ }}", 52, cols={"z": GOLD}).move_to([0, EQ_Y, 0])
        self.play(FadeIn(Mw), run_time=0.8)
        tag = step_tag("hạng r = 1: chỉ cần một điểm sinh là P = (3, 5)", TAG_Y)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- modulo 23 ----------
        e = self.beat("modp")
        self.cap("Đếm điểm của y² = x³ − 2 modulo 23")
        s = 0.3
        o = np.array([-3.3, VIS_Y - 3.0, 0])
        grid = VGroup(*[Dot(o + np.array([i * s, j * s, 0]), radius=0.018, color=DIM) for i in range(23) for j in range(23)])
        self.play(FadeIn(grid), run_time=1.0)
        gd = VGroup(*[glow_dot(o + np.array([x * s, y * s, 0]), spectral(x / 22), radius=0.05, halo=0.15) for x, y in PTS23])
        self.play(LaggedStart(*[FadeIn(d, scale=2) for d in gd], lag_ratio=0.08), run_time=3.5)
        n23 = X("{N|N_{23}} {eq|=} {v|%d} {p|+ 1 (điểm vô cùng)} {eq2|=} {t|%d}" % (len(PTS23), len(PTS23) + 1), 40, cols={"t": GOLD}).move_to([0, EQ_Y - 0.4, 0])
        self.play(FadeIn(n23), run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- BSD ----------
        e = self.beat("bsd")
        self.cap("Tích các tỉ số N(p)/p, với p ≤ 1500")
        gx0, gy0, gw, gh = -3.4, -2.6, 6.8, 6.6
        ymax = max(v for _, v in RUN[-2]) * 1.15
        ymin = min(min(v for _, v in RUN[1]), 0) - 0.3

        def G(p, v):
            return np.array([gx0 + log(p) / log(1500) * gw, gy0 + (v - ymin) / (ymax - ymin) * gh, 0])
        ax = VGroup(Line(G(5, ymin), G(1500, ymin), color=DIM), Line(G(5, ymin), G(5, ymax), color=DIM))
        xl = VGroup(*[T(str(v), 18, DIM).next_to(G(v, ymin), DOWN, buff=0.1) for v in (5, 50, 500, 1500)])
        zero = DashedLine(G(5, 0), G(1500, 0), color=DIM, stroke_width=1.2).set_opacity(0.6)
        self.play(Create(ax), FadeIn(xl), Create(zero), run_time=0.8)
        c1 = VMobject().set_points_as_corners([G(p, v) for p, v in RUN[-2]]).set_stroke(GOLD, 3)
        c0 = VMobject().set_points_as_corners([G(p, v) for p, v in RUN[1]]).set_stroke(C2, 3)
        pen = glow_dot(c1.get_start(), GOLD, radius=0.05, halo=0.2)
        self.add(pen)
        self.play(Create(c1), MoveAlongPath(pen, c1), run_time=4.0, rate_func=linear)
        l1 = T("y² = x³ − 2 (hạng 1)", 24, GOLD).next_to(c1.get_end(), UL, buff=0.15)
        self.play(FadeIn(l1), FadeOut(pen), run_time=0.5)
        self.play(Create(c0), run_time=3.0, rate_func=linear)
        l0 = T("y² = x³ + 1 (hạng 0)", 24, C2).next_to(c0.get_end(), DL, buff=0.15)
        self.play(FadeIn(l0), run_time=0.5)
        yl = T("ln ∏ N(p)/p", 20, DIM).next_to(ax[1], UP, buff=0.1)
        self.play(FadeIn(yl), run_time=0.4)
        bs = X("{p|∏ N_{p}/p} {ap|≈} {c|C (log x)^{r}}", 48, cols={"p": GOLD, "c": GOLD}).move_to([0, EQ_Y - 0.7, 0])
        self.play(FadeIn(bs), run_time=0.8)
        tag = step_tag("dạng ban đầu của giả thuyết BSD (thập niên 1960), r = hạng", TAG_Y - 0.6)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt", GOLD)
        lines = [X("{a|dây cung qua P, Q} {ar|→} {b|điểm thứ ba hữu tỉ}", 40, cols={"b": GOLD}),
                 X("{a|x_{3}} {eq|=} {b|m^{2}} {mi|−} {c|x_{1}} {mi2|−} {d|x_{2}}", 48, cols={"a": GOLD, "b": C2, "c": C1, "d": C3}),
                 X("{a|P = Q} {ar|→} {b|tiếp tuyến, m = 3x²/(2y)}", 40, cols={"b": C2}),
                 X("{a|đếm điểm mod p} {ar|→} {b|đoán hạng (BSD)}", 40, cols={"b": GOLD})]
        for l in lines:
            fitw(l, 8.2)
        g = VGroup(*lines).arrange(DOWN, buff=0.7).move_to([0, VIS_Y, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=0.2 * UP) for l in g], lag_ratio=0.6), run_time=3.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn: trên y² = x³ + 17", GOLD)
        pz = X("{a|(2, 5)} {p|+} {b|(4, 9)} {eq|=} {q|?}", 56, cols={"a": C1, "b": C3, "q": GOLD}).move_to([0, EQ_Y, 0])
        self.play(FadeIn(pz, shift=0.2 * UP), run_time=1.0)
        hint = para("gợi ý: m = (9 − 5)/(4 − 2) = 2", 28, SOFT, y=TAG_Y)
        self.play(FadeIn(hint), Indicate(pz["q"], color=GOLD), run_time=1.0)
        self.hold(e)
        self.beat("end")
        self.wait(1.0)
