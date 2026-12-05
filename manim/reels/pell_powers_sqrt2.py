"""Reel pell-powers-sqrt2 (chương 4, bài 04_13 Archimedes và phương trình Pell).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching pell_powers_sqrt2.py PellPowersSqrt2
Các phép biến đổi được làm nổi bật: x² − 2y² = (x + y√2)(x − y√2); (3 + 2√2)² = 9 + 12√2 + 8 = 17 + 12√2;
17² − 2·12² = 289 − 288 = 1; tích liên hợp = (…)² = 1; đồng nhất thức Brahmagupta; (x, y) → (3x + 4y, 2x + 3y);
số chữ số tăng tuyến tính; d = 60 → 61; bài đàn bò (d = 4 729 494, 206 545 chữ số).
Lời dẫn và mốc giây: vo_scripts_pell_powers_sqrt2.py.
"""
from me_kit import *
from vo_scripts_pell_powers_sqrt2 import BEATS
from math import isqrt, log10, sqrt

SOL = [(1, 0)]
for _ in range(7):
    x, y = SOL[-1]
    SOL.append((3 * x + 4 * y, 2 * x + 3 * y))
assert SOL[:5] == [(1, 0), (3, 2), (17, 12), (99, 70), (577, 408)]
assert all(x * x - 2 * y * y == 1 for x, y in SOL)
assert [y for y in range(1, 80) if isqrt(2 * y * y + 1) ** 2 == 2 * y * y + 1] == [2, 12, 70]
assert 31 ** 2 - 60 * 4 ** 2 == 1 and all(isqrt(60 * y * y + 1) ** 2 != 60 * y * y + 1 for y in range(1, 4))
X61, Y61 = 1766319049, 226153980
assert X61 ** 2 - 61 * Y61 ** 2 == 1 and len(str(X61)) == 10 and len(str(Y61)) == 9
assert 410286423278424 == 4729494 * (2 * 4657) ** 2
assert (99 * 3 + 2 * 70 * 2, 99 * 2 + 70 * 3) == (577, 408)
LAM = 3 + 2 * sqrt(2)
assert abs(LAM - 5.83) < 0.01 and abs(4 * log10(LAM) - 3.06) < 0.01

VIS_Y = 1.7
EQ_Y = -3.3
TAG_Y = -4.45
COL = {"x": C1, "y": C6, "r": GOLD, "s": C3}


class PellPowersSqrt2(BeatScene):
    TITLE = "Phương trình Pell: luỹ thừa của 3 + 2√2"
    VO = {n: s for _, n, s in BEATS}

    def plane(self, s):
        """mặt phẳng toạ độ: x ∈ [0, s], y ∈ [0, s/√2·…]; trả về hàm P và nhóm hình."""
        ox, oy, W = -3.6, VIS_Y - 3.0, 7.2
        k = W / s

        def P(x, y):
            return np.array([ox + x * k, oy + y * k, 0])
        return P

    def construct(self):
        # ---------- hook: hyperbol và lưới điểm nguyên ----------
        e = self.beat("hook")
        self.cap("x² − 2y² = 1 có những điểm nguyên nào?")
        sc = ValueTracker(20.0)
        ox, oy, W = -3.6, VIS_Y - 3.0, 7.2

        def P(x, y, s=None):
            s = sc.get_value() if s is None else s
            return np.array([ox + x * W / s, oy + y * W / s, 0])

        def hyp():
            s = sc.get_value()
            ys = np.linspace(0, s / sqrt(2), 240)
            pts = [P(sqrt(1 + 2 * y * y), y) for y in ys if sqrt(1 + 2 * y * y) <= s]
            return VMobject().set_points_smoothly(pts).set_stroke(SOFT, 3)

        def grid():
            s = sc.get_value()
            g = VGroup()
            step = 1 if s <= 25 else (10 if s <= 250 else 100)
            for i in range(0, int(s) + 1, step):
                g.add(Line(P(i, 0), P(i, min(s / sqrt(2) + 0.5, s * 0.75)), stroke_width=0.8, color=DIM).set_opacity(0.25))
            for j in range(0, int(s * 0.75) + 1, step):
                g.add(Line(P(0, j), P(s, j), stroke_width=0.8, color=DIM).set_opacity(0.25))
            return g
        G = always_redraw(grid)
        H = always_redraw(hyp)
        axes = VGroup(Line(P(0, 0, 20), P(20, 0, 20), color=DIM), Line(P(0, 0, 20), P(0, 15, 20), color=DIM))
        xl = T("x", 26, C1).next_to(axes[0], RIGHT, buff=0.1)
        yl = T("y", 26, C6).next_to(axes[1], UP, buff=0.1)
        self.play(FadeIn(G), Create(axes), FadeIn(xl), FadeIn(yl), run_time=1.2)
        t = ValueTracker(0.0)
        D = 5.0

        def hp(u):
            y = 13.6 * u
            return P(sqrt(1 + 2 * y * y), y)
        pen = glow_dot(hp(0), GOLD, radius=0.05, halo=0.22)
        pen.add_updater(lambda m: m.move_to(hp(min(t.get_value() / D, 1))))
        trail = comet_trail(lambda s_: hp(min(max(s_, 0) / D, 1)), t, color=GOLD, length=0.9, width=(5, 0.4))
        self.add(H, trail, pen)
        self.play(t.animate.set_value(D), run_time=D, rate_func=linear)
        pen.clear_updaters()
        trail.clear_updaters()
        self.play(FadeOut(pen), FadeOut(trail), run_time=0.4)
        Eq = X("{x|x}^{2} {mi|−} {two|2}{y|y}^{2} {eq|=} {one|1}", 56, cols={"x": C1, "y": C6}).move_to([0, EQ_Y, 0])
        self.play(FadeIn(Eq), run_time=0.8)
        self.hold(e)

        # ---------- dò từng y ----------
        e = self.beat("search")
        self.cap("Dò từng y: 2y² + 1 có là số chính phương?")
        bars = VGroup()
        bx0, by0 = -3.6, -5.7
        for y in range(1, 13):
            v = 2 * y * y + 1
            ok = isqrt(v) ** 2 == v
            h = 0.25 + 1.3 * v / 289
            b = Rectangle(width=0.42, height=h, stroke_width=0, fill_color=MINT if ok else DIM, fill_opacity=0.85 if ok else 0.35)
            b.move_to([bx0 + (y - 1) * 0.62 + 0.21, by0 + h / 2, 0])
            lab = T(str(v), 16, MINT if ok else DIM).next_to(b, UP, buff=0.06)
            yl_ = T(str(y), 16, C6).next_to(b, DOWN, buff=0.06)
            bars.add(VGroup(b, lab, yl_))
        self.play(FadeOut(Eq), run_time=0.3)
        found = {2: (3, 2), 12: (17, 12)}
        for y, bar in enumerate(bars, start=1):
            self.play(FadeIn(bar, shift=0.15 * UP), run_time=0.45 if y not in found else 0.7)
            if y in found:
                x_, y_ = found[y]
                d = glow_dot(P(x_, y_), MINT, radius=0.08, halo=0.3)
                lab = T("(%d, %d)" % (x_, y_), 24, MINT).next_to(P(x_, y_), RIGHT, buff=0.15)
                txt = X("{v|%d} {eq|=} {x|%d}^{2}" % (2 * y * y + 1, x_), 44, cols={"v": MINT, "x": C1}).move_to([0, EQ_Y + 0.15, 0])
                self.play(FadeIn(d, scale=2), FadeIn(lab), flash(P(x_, y_), MINT), FadeIn(txt), run_time=1.0)
                self.wait(0.8)
                self.play(FadeOut(txt), run_time=0.3)
                setattr(self, "pt%d" % y, VGroup(d, lab))
        self.hold(e)
        self.play(FadeOut(bars), run_time=0.5)

        # ---------- x/y → √2 ----------
        e = self.beat("approx")
        self.cap("x / y tiến rất nhanh về √2")
        nl_y = -4.1
        L0, L1 = 1.40, 1.52

        def NL(v):
            return np.array([-3.6 + (v - L0) / (L1 - L0) * 7.2, nl_y, 0])
        nline = Line(NL(L0), NL(L1), color=DIM)
        tk = VGroup(*[VGroup(Line(NL(v) + 0.06 * DOWN, NL(v) + 0.06 * UP, color=DIM), T(f"{v:.2f}".replace(".", ","), 16, DIM).next_to(NL(v), DOWN, buff=0.12))
                      for v in (1.40, 1.44, 1.48, 1.52)])
        s2 = VGroup(Line(NL(sqrt(2)) + 0.35 * DOWN, NL(sqrt(2)) + 0.35 * UP, color=GOLD, stroke_width=3),
                    T("√2 = 1,41421…", 22, GOLD).next_to(NL(sqrt(2)) + 0.35 * UP, UP, buff=0.08))
        self.play(Create(nline), FadeIn(tk), FadeIn(s2), run_time=1.0)
        prev = None
        for (x_, y_), c in zip(SOL[1:4], (C2, C4, C6)):
            r = x_ / y_
            mark = glow_dot(NL(r), c, radius=0.06, halo=0.25)
            fr = X("{x|%d//%d} {eq|=} {v|%s}" % (x_, y_, f"{r:.5f}".replace(".", ",")), 46, cols={"x": c, "v": c}).move_to([0, EQ_Y + 0.9, 0])
            self.play(FadeIn(mark, scale=2), FadeIn(fr) if prev is None else ReplacementTransform(prev, fr), run_time=1.0)
            prev = fr
            self.wait(1.2)
        self.hold(e)
        self.play(FadeOut(VGroup(nline, tk, s2, prev)), *[FadeOut(m) for m in self.mobjects if isinstance(m, VGroup) and m.get_center()[1] < -3.8 and m not in (self._cap,)], run_time=0.5)

        # ---------- phân tích thành tích ----------
        e = self.beat("factor")
        self.cap("Biến đổi 1: tách thành tích hai số liên hợp")
        cols = {"x": C1, "x2": C1, "y": C6, "y2": C6, "r": GOLD, "r2": GOLD}
        F1 = X("{x|x}^{2} {mi|−} {two|2}{y|y}^{2}", 56, cols=cols).move_to([0, EQ_Y, 0])
        self.play(FadeIn(F1), run_time=0.6)
        F2 = X("{lp|(} {x|x} {pl|+} {y|y}{r|√2} {rp|)} {lp2|(} {x2|x} {mi|−} {y2|y}{r2|√2} {rp2|)}", 52, cols=cols).move_to([0, EQ_Y, 0])
        morph(self, F1, F2, hl=["x", "y", "two"], src={"x2": "x", "y2": "y", "r": "two", "r2": "two", "pl": "mi"}, rt=1.6)
        tag = step_tag("vì (a + b)(a − b) = a² − b², với a = x, b = y√2", TAG_Y)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.play(FadeOut(F2), FadeOut(tag), run_time=0.5)

        # ---------- bình phương 3 + 2√2 ----------
        e = self.beat("square")
        self.cap("Biến đổi 2: bình phương 3 + 2√2")
        c2 = {"a": C1, "b": C6, "a2": C1, "ab": C4, "b2": C6, "s": C4, "n": C1}
        S1 = X("{lp|(} {a|3} {pl|+} {b|2√2} {rp|)}^{2}", 58, cols=c2).move_to([0, EQ_Y, 0])
        self.play(FadeIn(S1), run_time=0.6)
        # hình vuông cạnh (3 + 2√2): bốn mảnh
        u = 0.62
        a_, b_ = 3 * u, 2 * sqrt(2) * u
        o = np.array([-(a_ + b_) / 2, VIS_Y - 1.2 - (a_ + b_) / 2 + 0.6, 0])
        sq = VGroup(
            Rectangle(width=a_, height=a_, stroke_color=C1, fill_color=C1, fill_opacity=0.3).move_to(o + np.array([a_ / 2, a_ / 2, 0])),
            Rectangle(width=b_, height=a_, stroke_color=C4, fill_color=C4, fill_opacity=0.3).move_to(o + np.array([a_ + b_ / 2, a_ / 2, 0])),
            Rectangle(width=a_, height=b_, stroke_color=C4, fill_color=C4, fill_opacity=0.3).move_to(o + np.array([a_ / 2, a_ + b_ / 2, 0])),
            Rectangle(width=b_, height=b_, stroke_color=C6, fill_color=C6, fill_opacity=0.3).move_to(o + np.array([a_ + b_ / 2, a_ + b_ / 2, 0])))
        self.play(FadeOut(self.pt2), FadeOut(self.pt12), FadeOut(G), FadeOut(H), FadeOut(axes), FadeOut(xl), FadeOut(yl), run_time=0.6)
        sl = VGroup(T("9", 30, C1).move_to(sq[0]), T("6√2", 26, C4).move_to(sq[1]), T("6√2", 26, C4).move_to(sq[2]), T("8", 30, C6).move_to(sq[3]))
        self.play(LaggedStart(*[DrawBorderThenFill(r) for r in sq], lag_ratio=0.3), run_time=2.0)
        S2 = X("{a2|9} {pl|+} {ab|12√2} {pl2|+} {b2|8}", 58, cols=c2).move_to([0, EQ_Y, 0])
        self.play(FadeIn(sl[0]), run_time=0.4)
        morph(self, S1, S2, hl=["a", "b"], src={"a2": "a", "ab": "a", "b2": "b"}, rt=1.6)
        self.play(FadeIn(sl[1:]), run_time=0.6)
        self.play(Indicate(sl[1], color=C4), Indicate(sl[2], color=C4), run_time=1.0)
        S3 = X("{n|17} {pl2|+} {ab|12√2}", 62, cols=c2).move_to([0, EQ_Y, 0])
        morph(self, S2, S3, hl=["a2", "b2"], src={"n": "a2"}, rt=1.4)
        self.play(sq[0].animate.set_fill(GOLD, 0.45), sq[3].animate.set_fill(GOLD, 0.45), run_time=0.6)
        tag = step_tag("phần nguyên 9 + 8 = 17, phần √2: 6√2 + 6√2 = 12√2", TAG_Y)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.play(FadeOut(tag), run_time=0.3)

        # ---------- kiểm tra ----------
        e = self.beat("check")
        self.cap("Kiểm tra: 17² − 2·12²")
        K1 = X("{x|17}^{2} {mi|−} {two|2}·{y|12}^{2}", 58, cols={"x": C1, "y": C6}).move_to([0, EQ_Y, 0])
        morph(self, S3, K1, hl=["n", "ab"], src={"x": "n", "y": "ab"}, rt=1.3)
        K2 = X("{x|289} {mi|−} {y|288}", 60, cols={"x": C1, "y": C6}).move_to([0, EQ_Y, 0])
        morph(self, K1, K2, hl=["x", "y", "two"], rt=1.2)
        K3 = X("{one|1}", 72, cols={"one": MINT}).move_to([0, EQ_Y, 0])
        morph(self, K2, K3, hl=["x", "y", "mi"], src={"one": "mi"}, rt=1.1)
        self.hold(e)
        self.play(FadeOut(K3), FadeOut(sq), FadeOut(sl), run_time=0.5)

        # ---------- vì sao luôn ra 1 ----------
        e = self.beat("why")
        self.cap("Vì sao? Liên hợp cũng được bình phương")
        cw = {"p": C1, "m": C6, "p2": C1, "m2": C6, "one": MINT}
        W1 = X("{p|(17 + 12√2)} {m|(17 − 12√2)}", 48, cols=cw).move_to([0, VIS_Y + 1.6, 0])
        W2 = X("{p|(3 + 2√2)^{2}} {m|(3 − 2√2)^{2}}", 48, cols=cw).move_to([0, VIS_Y + 0.4, 0])
        W3 = X("{lb|[} {p|(3 + 2√2)} {m|(3 − 2√2)} {rb|]}^{2}", 48, cols=cw).move_to([0, VIS_Y - 0.8, 0])
        W4 = X("{lb|[} {one|9 − 8} {rb|]}^{2} {eq|=} {o2|1}^{2} {eq2|=} {f|1}", 48, cols={**cw, "f": MINT, "o2": MINT}).move_to([0, VIS_Y - 2.0, 0])
        self.play(FadeIn(W1), run_time=0.8)
        self.wait(0.8)
        self.play(TransformFromCopy(W1, W2), run_time=1.3)
        self.add(W2)
        self.wait(0.8)
        self.play(TransformFromCopy(W2, W3), run_time=1.3)
        self.add(W3)
        self.play(*[Create(hl_box(W3[k], c)) for k, c in (("p", C1), ("m", C6))], run_time=0.6)
        self.play(TransformFromCopy(W3, W4), run_time=1.3)
        self.add(W4)
        self.play(flash(W4["f"].get_center(), MINT), run_time=0.8)
        tag = step_tag("(a + b√2)(a − b√2) = a² − 2b²: “chuẩn” của tích = tích các chuẩn", TAG_Y)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- Brahmagupta ----------
        e = self.beat("compose")
        self.cap("Đồng nhất thức Brahmagupta (năm 628)")
        cb = {"a": C1, "b": C6, "c": C2, "d": C5}
        B1 = X("{l|(x_{1}^{2} − 2y_{1}^{2})} {r|(x_{2}^{2} − 2y_{2}^{2})}", 44, cols={"l": C1, "r": C6}).move_to([0, VIS_Y + 2.0, 0])
        B2 = X("{eq|=} {u|(x_{1}x_{2} + 2y_{1}y_{2})}^{2} {mi|−} {two|2}{v|(x_{1}y_{2} + x_{2}y_{1})}^{2}", 40, cols={"u": GOLD, "v": C3}).move_to([0, VIS_Y + 1.0, 0])
        fitw(B2, 8.4)
        self.play(FadeIn(B1), run_time=0.8)
        self.play(TransformFromCopy(B1, B2), run_time=1.6)
        self.add(B2)
        self.wait(1.0)
        ex = [((3, 2), (3, 2)), ((17, 12), (3, 2))]
        cur = None
        for i, ((x1, y1), (x2, y2)) in enumerate(ex):
            u_, v_ = x1 * x2 + 2 * y1 * y2, x1 * y2 + x2 * y1
            row1 = X("{a|(%d, %d)} {st|∗} {b|(%d, %d)}" % (x1, y1, x2, y2), 46, cols={"a": C1, "b": C6}).move_to([0, -0.9, 0])
            row2 = X("{eq|=} {u|(%d·%d + 2·%d·%d} {cm|,} {v|%d·%d + %d·%d)}" % (x1, x2, y1, y2, x1, y2, x2, y1), 40, cols={"u": GOLD, "v": C3}).move_to([0, -2.0, 0])
            row3 = X("{eq|=} {u|(%d} {cm|,} {v|%d)}" % (u_, v_), 52, cols={"u": GOLD, "v": C3}).move_to([0, -3.2, 0])
            fitw(row2, 8.2)
            if cur is not None:
                self.play(FadeOut(cur), run_time=0.4)
            self.play(FadeIn(row1), run_time=0.6)
            self.play(TransformFromCopy(row1, row2), run_time=1.2)
            self.add(row2)
            self.play(TransformFromCopy(row2, row3), run_time=1.2)
            self.add(row3)
            self.play(flash(row3.get_center(), GOLD), run_time=0.7)
            cur = VGroup(row1, row2, row3)
            self.wait(1.2)
        self.hold(e)
        self.clear_stage()

        # ---------- bước nhảy tuyến tính trên hyperbol ----------
        e = self.beat("hop")
        self.cap("Mỗi bước: (x, y) → (3x + 4y, 2x + 3y)")
        R1 = X("{x|x'} {eq|=} {a|3x + 4y} {c|,} {y|y'} {eq2|=} {b|2x + 3y}", 46, cols={"x": C1, "y": C6, "a": C1, "b": C6}).move_to([0, EQ_Y, 0])
        self.play(FadeIn(R1), run_time=0.8)
        sc.set_value(20.0)
        H2 = always_redraw(hyp)
        G2 = always_redraw(grid)
        self.play(FadeIn(G2), FadeIn(H2), run_time=0.8)
        ptd = glow_dot(P(1, 0), GOLD, radius=0.07, halo=0.28)
        self.add(ptd)
        labels = VGroup()
        for i in range(1, 5):
            x0, y0 = SOL[i - 1]
            x1, y1 = SOL[i]
            if x1 > 0.9 * sc.get_value():
                self.play(sc.animate.set_value(x1 * 1.2), labels.animate.set_opacity(0.0), run_time=1.6)
                labels = VGroup()
            path = VMobject().set_points_smoothly([P(sqrt(1 + 2 * yy * yy), yy) for yy in np.linspace(y0, y1, 40)])
            ln = path.copy().set_stroke(spectral_n(i, 5), 4, 0.9)
            self.play(MoveAlongPath(ptd, path), Create(ln), run_time=1.5)
            lab = T("(%d, %d)" % (x1, y1), 24, spectral_n(i, 5)).next_to(P(x1, y1), LEFT + UP * 0.3, buff=0.15)
            self.play(FadeIn(lab), flash(P(x1, y1), spectral_n(i, 5), run_time=0.7), run_time=0.7)
            labels.add(lab, ln)
            self.wait(0.8)
        lamb = step_tag("mỗi bước xa hơn khoảng 3 + 2√2 ≈ 5,83 lần", TAG_Y)
        self.play(FadeIn(lamb), run_time=0.5)
        self.hold(e)
        self.remove(H2, G2)
        self.clear_stage()

        # ---------- số chữ số tăng tuyến tính ----------
        e = self.beat("growth")
        self.cap("Số chữ số của x tăng đều theo n")
        gx0, gy0, gw, gh = -3.4, -2.4, 6.8, 6.0
        n_max = 30
        ax = VGroup(Line([gx0, gy0, 0], [gx0 + gw, gy0, 0], color=DIM), Line([gx0, gy0, 0], [gx0, gy0 + gh, 0], color=DIM))
        xt = VGroup(*[T(str(v), 18, DIM).next_to([gx0 + v / n_max * gw, gy0, 0], DOWN, buff=0.1) for v in (0, 10, 20, 30)])
        yt = VGroup(*[T(str(v), 18, DIM).next_to([gx0, gy0 + v / 24 * gh, 0], LEFT, buff=0.1) for v in (0, 8, 16, 24)])
        self.play(Create(ax), FadeIn(xt), FadeIn(yt), run_time=0.8)
        xs = [1]
        x_, y_ = 1, 0
        pts = VGroup()
        for n in range(0, n_max + 1):
            dg = len(str(x_))
            pts.add(Dot([gx0 + n / n_max * gw, gy0 + dg / 24 * gh, 0], radius=0.06, color=spectral(n / n_max)))
            x_, y_ = 3 * x_ + 4 * y_, 2 * x_ + 3 * y_
        assert len(str(x_)) == 24          # n = 31: x có 24 chữ số
        self.play(LaggedStart(*[GrowFromCenter(d) for d in pts], lag_ratio=0.08), run_time=3.5)
        fitl = Line([gx0, gy0 + 1 / 24 * gh, 0], [gx0 + gw, gy0 + (1 + 0.7656 * n_max) / 24 * gh, 0], color=GOLD, stroke_width=2.5).set_opacity(0.7)
        self.play(Create(fitl), run_time=1.2)
        lg = X("{d|số chữ số} {ap|≈} {k|0,7656} · {n|n}", 44, cols={"k": GOLD}).move_to([0, EQ_Y - 0.4, 0])
        self.play(FadeIn(lg), run_time=0.6)
        tag = step_tag("0,7656 = log₁₀(3 + 2√2); n = 30: x có 23 chữ số", TAG_Y - 0.4)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- d = 60 và d = 61 ----------
        e = self.beat("d61")
        self.cap("Đổi d một chút, nghiệm nhỏ nhất có thể vọt lên")
        D1 = X("{x|31}^{2} {mi|−} {d|60}·{y|4}^{2} {eq|=} {one|1}", 54, cols={"x": C1, "y": C6, "d": GOLD}).move_to([0, VIS_Y + 1.5, 0])
        self.play(FadeIn(D1), run_time=0.8)
        self.wait(1.5)
        D2 = X("{x|1766319049}^{2} {mi|−} {d|61}·{y|226153980}^{2} {eq|=} {one|1}", 38, cols={"x": C1, "y": C6, "d": RED}).move_to([0, VIS_Y - 0.3, 0])
        fitw(D2, 8.4)
        self.play(TransformFromCopy(D1, D2), run_time=1.6)
        self.add(D2)
        self.play(flash(D2["d"].get_center(), RED), run_time=0.8)
        cnt = VGroup(T("10 chữ số", 26, C1).next_to(D2["x"], DOWN, buff=0.25), T("9 chữ số", 26, C6).next_to(D2["y"], DOWN, buff=0.25))
        self.play(FadeIn(cnt), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- bài toán đàn bò ----------
        e = self.beat("cattle")
        self.cap("Bài toán đàn bò của Archimedes")
        C1e = X("{u|u}^{2} {mi|−} {d|4729494}·{v|v}^{2} {eq|=} {one|1}", 50, cols={"u": C1, "v": C6, "d": GOLD}).move_to([0, VIS_Y + 2.4, 0])
        self.play(FadeIn(C1e), run_time=0.8)
        # dải chữ số chạy: 206 545 chữ số, mỗi chấm = 1000 chữ số
        cols_n = 18
        dots = VGroup(*[Dot([-3.6 + (k % cols_n) * 0.42, VIS_Y + 1.2 - (k // cols_n) * 0.42, 0], radius=0.07,
                            color=spectral((k % cols_n) / cols_n)) for k in range(207)])
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.02), run_time=5.0)
        lb = para("mỗi chấm = 1000 chữ số; 207 chấm ≈ 206 545 chữ số", 24, SOFT, y=TAG_Y + 0.2)
        self.play(FadeIn(lb), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt", GOLD)
        lines = [X("{a|x² − dy²} {eq|=} {b|(x + y√d)(x − y√d)}", 44, cols={"b": C3}),
                 X("{a|nghiệm} {m|×} {b|nghiệm} {eq|=} {c|nghiệm}", 44, cols={"c": GOLD}),
                 X("{a|x + y√2} {eq|=} {b|(3 + 2√2)}^{n}", 48, cols={"b": GOLD})]
        for ln in lines:
            fitw(ln, 8.0)
        lg = VGroup(*lines).arrange(DOWN, buff=0.8).move_to([0, VIS_Y, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=0.2 * UP) for l in lg], lag_ratio=0.6), run_time=3.0)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn", GOLD)
        pz = X("{a|(99 + 70√2)} {m|·} {b|(3 + 2√2)} {eq|=} {q|?}", 48, cols={"a": C1, "b": C6, "q": GOLD}).move_to([0, EQ_Y, 0])
        self.play(FadeIn(pz, shift=0.2 * UP), run_time=1.0)
        self.play(Indicate(pz["q"], color=GOLD), run_time=1.0)
        self.hold(e)
        self.beat("end")
        self.wait(1.0)
