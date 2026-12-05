"""Reel damped-spring-characteristic (chương 3, bài 03_09 Phương trình vi phân và ứng dụng).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching damped_spring_characteristic.py DampedSpringCharacteristic
Các phép biến đổi: m x'' = −kx − cx' → x'' + 2γx' + ω²x = 0; đoán x = e^{rt}: x' = r e^{rt}, x'' = r² e^{rt};
đặt e^{rt} ra ngoài → r² + 2γr + ω² = 0 → r = −γ ± √(γ² − ω²); quỹ đạo nghiệm khi γ tăng (ω = 2);
Euler e^{iωt} = cos + i sin → x = A e^{−γt} cos(ω_d t + φ); nghiệm kép t e^{−ωt}; năng lượng dE/dt = −2γ v².
Chuyển động lò xo dùng nghiệm đúng (không xấp xỉ). Lời dẫn và mốc giây: vo_scripts_damped_spring_characteristic.py.
"""
from me_kit import *
from vo_scripts_damped_spring_characteristic import BEATS

W0 = 2.0
X0 = 1.0          # kéo xuống 1 đơn vị rồi thả (v0 = 0)


def sol(g, t, w=W0, x0=X0):
    """nghiệm đúng của x'' + 2g x' + w² x = 0, x(0) = x0, x'(0) = 0."""
    if abs(g - w) < 1e-9:
        return x0 * (1 + w * t) * np.exp(-w * t)
    if g < w:
        wd = np.sqrt(w * w - g * g)
        return x0 * np.exp(-g * t) * (np.cos(wd * t) + g / wd * np.sin(wd * t))
    s = np.sqrt(g * g - w * w)
    r1, r2 = -g + s, -g - s
    A = x0 * r2 / (r2 - r1)
    return A * np.exp(r1 * t) + (x0 - A) * np.exp(r2 * t)


for g in (0.3, 2.0, 3.5):
    h = 1e-4
    for t in (0.3, 1.1, 2.7):
        d1 = (sol(g, t + h) - sol(g, t - h)) / (2 * h)
        d2 = (sol(g, t + h) - 2 * sol(g, t) + sol(g, t - h)) / h ** 2
        assert abs(d2 + 2 * g * d1 + W0 ** 2 * sol(g, t)) < 1e-3
    assert abs(sol(g, 0) - X0) < 1e-12 and abs((sol(g, h) - sol(g, -h)) / (2 * h)) < 1e-6
ts = np.linspace(0, 12, 12001)


def settle(g):
    bad = np.where(np.abs(sol(g, ts)) >= 0.02)[0]
    return ts[bad[-1]] if len(bad) else 0.0


assert settle(2.0) < settle(0.5) and settle(2.0) < settle(3.5) and np.all(sol(2.0, ts) >= 0) and np.all(sol(3.5, ts) >= 0)
assert all(settle(g) > settle(2.0) for g in np.linspace(2.05, 4, 20))      # không vượt quá: tới hạn về nhanh nhất
assert abs(-3.5 + np.sqrt(3.5 ** 2 - 4) + 0.628) < 0.01 and abs(-3.5 - np.sqrt(3.5 ** 2 - 4) + 6.372) < 0.01

VIS_Y = 2.4
EQ_Y = -3.2
TAG_Y = -4.45
SX, SY0 = -3.0, VIS_Y
GX0, GW, GH = -1.6, 5.4, 1.6
T_WIN = 8.0


class DampedSpringCharacteristic(BeatScene):
    TITLE = "Lò xo tắt dần: đoán nghiệm e^(rt)"
    VO = {n: s for _, n, s in BEATS}

    def spring(self, top, bot, n=12, w=0.28, color=SOFT):
        pts = [top]
        for i in range(1, 2 * n):
            f = i / (2 * n)
            pts.append(top + (bot - top) * f + np.array([w * (1 if i % 2 else -1), 0, 0]))
        pts.append(bot)
        return VMobject().set_points_as_corners(pts).set_stroke(color, 2.5)

    def panel(self, gammas, cols, dur, labels=None, envelope=None):
        gy = VIS_Y
        t = ValueTracker(0.0)
        k = len(gammas)
        sxs = [SX + (i - (k - 1) / 2) * 0.75 for i in range(k)]
        ceil = Line([sxs[0] - 0.45, SY0 + 2.3, 0], [sxs[-1] + 0.45, SY0 + 2.3, 0], color=DIM, stroke_width=4)
        eq_line = DashedLine([sxs[0] - 0.5, SY0, 0], [GX0 + GW, SY0, 0], color=DIM, stroke_width=1.2).set_opacity(0.5)
        ax = VGroup(Line([GX0, gy - GH - 0.2, 0], [GX0, gy + GH + 0.2, 0], color=DIM, stroke_width=2),
                    Line([GX0, gy, 0], [GX0 + GW, gy, 0], color=DIM, stroke_width=2))
        tl = T("t", 22, DIM).next_to(ax[1], RIGHT, buff=0.08)
        xl = T("x", 22, DIM).next_to(ax[0], UP, buff=0.08)
        grp = VGroup(ceil, eq_line, ax, tl, xl)
        self.play(FadeIn(grp), run_time=0.6)

        def ypos(g, tt):
            return SY0 - 1.15 * sol(g, tt)
        for i, (g, c) in enumerate(zip(gammas, cols)):
            sx = sxs[i]
            mass = Square(0.38, stroke_color=c, fill_color=c, fill_opacity=0.6)
            mass.add_updater(lambda m, g=g, sx=sx: m.move_to([sx, ypos(g, t.get_value()), 0]))
            sp = always_redraw(lambda g=g, sx=sx, c=c: self.spring(np.array([sx, SY0 + 2.3, 0]),
                                                                    np.array([sx, ypos(g, t.get_value()) + 0.19, 0]), color=c, w=0.22))
            pen = glow_dot([GX0, gy - GH * sol(g, 0), 0], c, radius=0.045, halo=0.18)
            pen.add_updater(lambda m, g=g: m.move_to([GX0 + GW * min(t.get_value(), T_WIN) / T_WIN, gy - GH * sol(g, min(t.get_value(), T_WIN)), 0]))
            tr = always_redraw(lambda g=g, c=c: VMobject().set_points_as_corners(
                [[GX0 + GW * s / T_WIN, gy - GH * sol(g, s), 0] for s in np.linspace(0, max(min(t.get_value(), T_WIN), 0.02), 160)]).set_stroke(c, 3))
            grp.add(sp, mass, tr, pen)
            self.add(sp, mass, tr, pen)
        if labels:
            lg = VGroup(*[T(s, 22, c) for s, c in zip(labels, cols)]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            lg.move_to([GX0 + GW - 1.2, gy + GH + 0.35, 0])
            grp.add(lg)
            self.add(lg)
        if envelope is not None:
            g = envelope
            env = VGroup(*[VMobject().set_points_smoothly([[GX0 + GW * s / T_WIN, gy + sgn * GH * np.exp(-g * s), 0] for s in np.linspace(0, T_WIN, 80)])
                         .set_stroke(GOLD, 2, 0.6) for sgn in (1, -1)])
            grp.add(env)
            self.play(Create(env), run_time=0.8)
        self.play(t.animate.set_value(dur), run_time=dur, rate_func=linear)
        for m in grp.get_family():
            m.clear_updaters()
        return grp

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Kéo xuống rồi thả: dao động nhỏ dần")
        g1 = self.panel([0.3], [C2], 8.0)
        q = para("Phương trình nào mô tả chuyển động này?", 32, GOLD, y=EQ_Y)
        self.play(FadeIn(q), run_time=0.6)
        self.hold(e)
        self.play(FadeOut(q), run_time=0.3)

        # ---------- Newton ----------
        e = self.beat("newton")
        self.cap("Biến đổi 1: từ định luật Newton")
        cn = {"m": GOLD, "k": C1, "c": C6}
        N1 = X("{m|m}{a|x''} {eq|=} {k|−kx} {c|− cx'}", 54, cols=cn).move_to([0, EQ_Y, 0])
        self.play(FadeIn(N1), run_time=0.8)
        lab = VGroup(T("lực lò xo", 22, C1).next_to(N1["k"], DOWN, buff=0.2), T("ma sát", 22, C6).next_to(N1["c"], DOWN, buff=0.2))
        self.play(FadeIn(lab), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(lab), run_time=0.3)
        N2 = X("{a|x''} {c|+ (c/m)x'} {k|+ (k/m)x} {eq|=} {z|0}", 54, cols=cn).move_to([0, EQ_Y, 0])
        morph(self, N1, N2, hl=["m", "k", "c"], src={"z": "eq"}, rt=1.5)
        N3 = X("{a|x''} {c|+ 2γx'} {k|+ ω^{2}x} {eq|=} {z|0}", 58, cols=cn).move_to([0, EQ_Y, 0])
        morph(self, N2, N3, hl=["c", "k"], rt=1.4)
        tag = step_tag("2γ = c/m (ma sát),  ω² = k/m (độ cứng)", TAG_Y)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.play(FadeOut(tag), FadeOut(g1), run_time=0.6)

        # ---------- đoán e^{rt} ----------
        e = self.beat("ansatz")
        self.cap("Biến đổi 2: đoán x = e^(rt)")
        self.play(N3.animate.scale(0.8).move_to([0, VIS_Y + 2.75, 0]), run_time=0.7)
        ce = {"e": GOLD, "r": C3}
        rows = [X("{x|x} {eq|=} {e|e^{rt}}", 50, cols=ce), X("{x|x'} {eq|=} {r|r} {e|e^{rt}}", 50, cols=ce),
                X("{x|x''} {eq|=} {r|r^{2}} {e|e^{rt}}", 50, cols=ce)]
        for i, r in enumerate(rows):
            r.move_to([-2.2, VIS_Y + 1.65 - i * 0.95, 0])
        self.play(FadeIn(rows[0]), run_time=0.7)
        self.play(TransformFromCopy(rows[0], rows[1]), run_time=1.0)
        self.add(rows[1])
        self.play(TransformFromCopy(rows[1], rows[2]), run_time=1.0)
        self.add(rows[2])
        r_ = -0.6
        o = np.array([0.6, VIS_Y - 0.1, 0])
        curve = VMobject().set_points_smoothly([o + np.array([s * 0.55, 1.6 * np.exp(r_ * s), 0]) for s in np.linspace(0, 6, 60)]).set_stroke(GOLD, 3)
        axg = VGroup(Line(o, o + RIGHT * 3.5, color=DIM), Line(o, o + UP * 1.9, color=DIM))
        self.play(Create(axg), Create(curve), run_time=1.2)
        tt = ValueTracker(0.5)

        def tang():
            s = tt.get_value()
            p = o + np.array([s * 0.55, 1.6 * np.exp(r_ * s), 0])
            slope = 1.6 * r_ * np.exp(r_ * s) / 0.55
            d = np.array([1, slope, 0]) / np.sqrt(1 + slope ** 2)
            return VGroup(Line(p - 0.7 * d, p + 0.7 * d, color=C3, stroke_width=3), glow_dot(p, C3, radius=0.045, halo=0.16))
        tg = always_redraw(tang)
        self.add(tg)
        self.play(tt.animate.set_value(5.5), run_time=3.5, rate_func=linear)
        tg.clear_updaters()
        lb = para("độ dốc = r × độ cao, ở mọi điểm", 24, C3, y=VIS_Y - 0.9, x=0.0)
        self.play(FadeIn(lb), run_time=0.5)
        self.hold(e)
        self.play(FadeOut(VGroup(axg, curve, tg, lb)), run_time=0.5)

        # ---------- đặt e^{rt} ra ngoài ----------
        e = self.beat("factor")
        self.cap("Biến đổi 3: đặt e^(rt) ra ngoài")
        F1 = X("{a|r^{2}e^{rt}} {b|+ 2γ r e^{rt}} {c|+ ω^{2}e^{rt}} {eq|=} {z|0}", 48, cols={"a": C3, "b": C6, "c": C1}).move_to([0, EQ_Y, 0])
        self.play(FadeOut(N3), ReplacementTransform(VGroup(*rows), F1), run_time=1.4)
        self.add(F1)
        self.wait(0.8)
        F2 = X("{e|e^{rt}} {lp|(} {a|r^{2}} {b|+ 2γr} {c|+ ω^{2}} {rp|)} {eq|=} {z|0}", 50, cols={"a": C3, "b": C6, "c": C1, "e": GOLD}).move_to([0, EQ_Y, 0])
        morph(self, F1, F2, hl=["a", "b", "c"], src={"e": "b"}, rt=1.6)
        nz = para("e^(rt) > 0  ⇒  phần trong ngoặc = 0", 28, GOLD, y=EQ_Y + 1.3)
        self.play(FadeIn(nz), run_time=0.6)
        F3 = X("{a|r^{2}} {b|+ 2γr} {c|+ ω^{2}} {eq|=} {z|0}", 60, cols={"a": C3, "b": C6, "c": C1}).move_to([0, EQ_Y, 0])
        morph(self, F2, F3, hl=["e", "lp", "rp"], rt=1.4)
        tag = step_tag("phương trình vi phân → phương trình bậc hai (phương trình đặc trưng)", TAG_Y)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.play(FadeOut(nz), FadeOut(tag), run_time=0.4)

        # ---------- nghiệm ----------
        e = self.beat("roots")
        self.cap("Biến đổi 4: công thức nghiệm")
        R1 = X("{r|r} {eq|=} {g|−γ} {pm|±} {s|√(γ^{2} − ω^{2})}", 60, cols={"g": C6, "s": GOLD}).move_to([0, EQ_Y, 0])
        morph(self, F3, R1, hl=["a", "b", "c"], src={"g": "b", "s": "c", "r": "a"}, rt=1.6)
        signs = VGroup(T("γ < ω: hai nghiệm phức", 28, C2), T("γ = ω: nghiệm kép", 28, GOLD), T("γ > ω: hai nghiệm thực âm", 28, C6)).arrange(DOWN, buff=0.35).move_to([0, VIS_Y + 0.5, 0])
        self.play(LaggedStart(*[FadeIn(s, shift=0.2 * RIGHT) for s in signs], lag_ratio=0.5), run_time=2.2)
        self.hold(e)
        self.play(FadeOut(signs), run_time=0.4)

        # ---------- quỹ đạo nghiệm ----------
        e = self.beat("locus")
        self.cap("ω = 2, tăng dần γ: hai nghiệm di chuyển")
        o = np.array([1.6, VIS_Y + 0.2, 0])
        s = 0.62
        re_ax = Line(o + LEFT * 5.2, o + RIGHT * 1.2, color=DIM)
        im_ax = Line(o + DOWN * 1.8, o + UP * 1.8, color=DIM)
        circ = Circle(radius=2 * s, color=DIM, stroke_width=1.5).move_to(o).set_opacity(0.6)
        labs = VGroup(T("Re", 20, DIM).next_to(re_ax, RIGHT, buff=0.08), T("Im", 20, DIM).next_to(im_ax, UP, buff=0.08),
                      T("−2", 20, DIM).next_to(o + LEFT * 2 * s, DOWN, buff=0.15))
        self.play(Create(re_ax), Create(im_ax), Create(circ), FadeIn(labs), run_time=1.0)
        gv = ValueTracker(0.0)

        def roots():
            g = gv.get_value()
            d = g * g - 4
            if d < 0:
                return [complex(-g, np.sqrt(-d)), complex(-g, -np.sqrt(-d))]
            return [complex(-g + np.sqrt(d), 0), complex(-g - np.sqrt(d), 0)]

        def rp(z):
            return o + s * np.array([max(z.real, -8.2), z.imag, 0])
        d1 = glow_dot(rp(roots()[0]), C2, radius=0.07, halo=0.26)
        d2 = glow_dot(rp(roots()[1]), C6, radius=0.07, halo=0.26)
        d1.add_updater(lambda m: m.move_to(rp(roots()[0])))
        d2.add_updater(lambda m: m.move_to(rp(roots()[1])))
        tr1 = TracedPath(d1.get_center, stroke_color=C2, stroke_width=3)
        tr2 = TracedPath(d2.get_center, stroke_color=C6, stroke_width=3)
        gl = always_redraw(lambda: T(("γ = %.2f" % gv.get_value()).replace(".", ","), 30,
                                     C2 if gv.get_value() < 1.99 else (GOLD if gv.get_value() < 2.01 else C6)).move_to([-2.6, VIS_Y + 2.6, 0]))
        self.add(tr1, tr2, d1, d2, gl)
        self.play(gv.animate.set_value(2.0), run_time=5.0, rate_func=linear)
        self.play(flash(rp(complex(-2, 0)), GOLD), run_time=0.8)
        self.play(gv.animate.set_value(3.4), run_time=4.0, rate_func=linear)
        for m in (d1, d2, tr1, tr2, gl):
            m.clear_updaters()
        self.hold(e)
        self.clear_stage(keep=[R1])

        # ---------- dao động tắt dần ----------
        e = self.beat("under")
        self.cap("γ < ω: dao động trong hai đường bao")
        U1 = X("{e|e^{(−γ + iω_{d})t}} {eq|=} {a|e^{−γt}} {b|(cos ω_{d}t + i sin ω_{d}t)}", 40, cols={"e": GOLD, "a": C6, "b": C2}).move_to([0, EQ_Y, 0])
        fitw(U1, 8.4)
        morph(self, R1, U1, hl=["g", "s"], src={"e": "s", "a": "g", "b": "s"}, rt=1.5)
        U2 = X("{x|x} {eq|=} {A|A} {a|e^{−γt}} {b|cos(ω_{d}t + φ)}", 54, cols={"a": C6, "b": C2, "A": GOLD}).move_to([0, EQ_Y, 0])
        morph(self, U1, U2, hl=["e", "b"], src={"A": "e"}, rt=1.4)
        gu = self.panel([0.35], [C2], 8.0, envelope=0.35)
        self.hold(e)
        self.play(FadeOut(gu), run_time=0.5)

        # ---------- tới hạn ----------
        e = self.beat("critical")
        self.cap("γ = ω: nghiệm kép, về nhanh mà không vượt")
        K1 = X("{x|x} {eq|=} {a|(A + Bt)} {b|e^{−ωt}}", 58, cols={"a": GOLD, "b": C6}).move_to([0, EQ_Y, 0])
        morph(self, U2, K1, hl=["A", "a", "b"], src={"a": "A"}, rt=1.4)
        gk = self.panel([2.0], [GOLD], 6.0)
        self.hold(e)
        self.play(FadeOut(gk), run_time=0.5)

        # ---------- quá mức ----------
        e = self.beat("over")
        self.cap("γ > ω: hai hàm mũ tắt dần, bò về chậm")
        O1 = X("{x|x} {eq|=} {a|A}{ea|e}^{r₁t} {p|+} {b|B}{eb|e}^{r₂t}", 56, cols={"a": C6, "ea": C6, "b": C5, "eb": C5}).move_to([0, EQ_Y, 0])
        morph(self, K1, O1, hl=["a", "ea", "b", "eb"], rt=1.4)
        rr = para("γ = 3,5:  r₁ ≈ −0,63,  r₂ ≈ −6,37", 26, SOFT, y=TAG_Y)
        self.play(FadeIn(rr), run_time=0.5)
        go = self.panel([3.5], [C6], 7.0)
        self.hold(e)
        self.play(FadeOut(go), FadeOut(rr), run_time=0.5)

        # ---------- so sánh ----------
        e = self.beat("compare")
        self.cap("Ba chế độ cạnh nhau (ω = 2)")
        self.play(FadeOut(O1), run_time=0.3)
        gc = self.panel([0.5, 2.0, 3.5], [C2, GOLD, C6], 8.0, labels=["γ = 0,5", "γ = 2 (tới hạn)", "γ = 3,5"])
        st = para(("thời gian đến khi |x| < 2%%:  %.1f s,  %.1f s,  %.1f s" % (settle(0.5), settle(2.0), settle(3.5))).replace(".", ","), 26, INK, y=EQ_Y)
        self.play(FadeIn(st), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- năng lượng ----------
        e = self.beat("energy")
        self.cap("Biến đổi 5: nhân hai vế với x'")
        E1 = X("{v|x'} {a|x''} {b|+ 2γ x'^{2}} {c|+ ω^{2}x x'} {eq|=} {z|0}", 50, cols={"v": GOLD, "b": C6}).move_to([0, VIS_Y + 2.6, 0])
        self.play(FadeIn(E1), run_time=0.8)
        E2 = X("{d|d/dt} {lb|[} {a|½x'^{2}} {c|+ ½ω^{2}x^{2}} {rb|]} {eq|=} {b|−2γ x'^{2}}", 48, cols={"d": GOLD, "b": C6, "a": C2, "c": C1}).move_to([0, VIS_Y + 1.4, 0])
        self.play(TransformFromCopy(E1, E2), run_time=1.6)
        self.add(E2)
        self.play(*[Create(hl_box(E2[k], c)) for k, c in (("a", C2), ("c", C1))], run_time=0.6)
        g = 0.35
        t = ValueTracker(0.0)

        def pe(tt):
            return 0.5 * W0 ** 2 * sol(g, tt) ** 2

        def energy(tt):
            h = 1e-4
            v = (sol(g, tt + h) - sol(g, tt - h)) / (2 * h)
            return 0.5 * v * v + pe(tt)
        E0 = energy(0.0)
        base = np.array([-3.0, -2.3, 0])

        def bars_f():
            a = max(3.0 * pe(t.get_value()) / E0, 0.001)
            b = max(3.0 * (energy(t.get_value()) - pe(t.get_value())) / E0, 0.001)
            r1 = Rectangle(width=1.1, height=a, stroke_width=0, fill_color=C1, fill_opacity=0.8).move_to(base, aligned_edge=DOWN)
            r2 = Rectangle(width=1.1, height=b, stroke_width=0, fill_color=C2, fill_opacity=0.8).move_to(base + UP * a, aligned_edge=DOWN)
            return VGroup(r1, r2)
        bars = always_redraw(bars_f)
        frame = Rectangle(width=1.1, height=3.0, stroke_color=DIM).move_to(base, aligned_edge=DOWN)
        bl = VGroup(T("thế năng", 20, C1), T("động năng", 20, C2)).arrange(DOWN, aligned_edge=LEFT).next_to(frame, RIGHT, buff=0.15).shift(UP * 1.0)
        curveE = always_redraw(lambda: VMobject().set_points_as_corners(
            [[0.4 + 3.4 * s / 8, -2.3 + 3.0 * energy(s) / E0, 0] for s in np.linspace(0, max(t.get_value(), 0.02), 100)]).set_stroke(GOLD, 3))
        axE = VGroup(Line([0.4, -2.3, 0], [3.9, -2.3, 0], color=DIM), Line([0.4, -2.3, 0], [0.4, 0.9, 0], color=DIM))
        el = T("E(t)", 22, GOLD).next_to(axE[1], UP, buff=0.08)
        self.play(FadeIn(frame), FadeIn(bl), FadeIn(axE), FadeIn(el), run_time=0.6)
        self.add(bars, curveE)
        self.play(t.animate.set_value(8.0), run_time=8.0, rate_func=linear)
        bars.clear_updaters()
        curveE.clear_updaters()
        self.hold(e)
        self.clear_stage()

        # ---------- chồng chất ----------
        e = self.beat("superpose")
        self.cap("Tuyến tính: cộng hai nghiệm vẫn là nghiệm")
        o = np.array([-3.5, 0, 0])
        W_, H_ = 7.0, 0.9
        f1 = lambda s: np.exp(-0.3 * s) * np.cos(1.98 * s)
        f2 = lambda s: 0.6 * np.exp(-0.3 * s) * np.sin(1.98 * s)
        rows_y = (VIS_Y + 2.2, VIS_Y + 0.4, VIS_Y - 1.6)
        cur = []
        for y, f, c, lab in ((rows_y[0], f1, C2, "x₁"), (rows_y[1], f2, C4, "x₂"), (rows_y[2], lambda s: f1(s) + f2(s), GOLD, "x₁ + x₂")):
            g_ = VMobject().set_points_smoothly([[o[0] + W_ * s / 10, y + H_ * f(s), 0] for s in np.linspace(0, 10, 200)]).set_stroke(c, 3)
            cur.append(g_)
            self.play(Create(g_), FadeIn(T(lab, 24, c).move_to([o[0] + 0.4, y + 1.0, 0])), run_time=1.6)
        self.play(flash(cur[2].get_start(), GOLD), run_time=0.7)
        SP = X("{a|x_{1}} {p|+} {b|x_{2}} {ar|⇒} {c|cũng thoả x'' + 2γx' + ω²x = 0}", 34, cols={"a": C2, "b": C4, "c": GOLD}).move_to([0, EQ_Y, 0])
        fitw(SP, 8.2)
        self.play(FadeIn(SP), run_time=0.7)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt", GOLD)
        lines = [X("{a|x = e^{rt}} {ar|⇒} {b|đạo hàm = nhân với r}", 42, cols={"a": GOLD, "b": C3}),
                 X("{a|x'' + 2γx' + ω²x = 0} {ar|⇒} {b|r² + 2γr + ω² = 0}", 36, cols={"b": C3}),
                 X("{a|γ < ω} {s|/} {b|γ = ω} {s2|/} {c|γ > ω}", 44, cols={"a": C2, "b": GOLD, "c": C6})]
        for l in lines:
            fitw(l, 8.2)
        g = VGroup(*lines).arrange(DOWN, buff=0.8).move_to([0, VIS_Y - 0.6, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=0.2 * UP) for l in g], lag_ratio=0.6), run_time=3.0)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn", GOLD)
        pz = X("{a|x'' + 6x' + 9x = 0} {ar|→} {q|chế độ nào?}", 46, cols={"q": GOLD}).move_to([0, EQ_Y, 0])
        fitw(pz, 8.2)
        self.play(FadeIn(pz, shift=0.2 * UP), run_time=1.0)
        self.play(Indicate(pz["q"], color=GOLD), run_time=1.0)
        self.hold(e)
        self.beat("end")
        self.wait(1.0)
