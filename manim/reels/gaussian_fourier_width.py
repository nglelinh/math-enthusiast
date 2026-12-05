"""Reel gaussian-fourier-width (chương 6, bài 06_29 Các nguyên lý bất định).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching gaussian_fourier_width.py GaussianFourierWidth
Các phép biến đổi: f̂(ξ) = ∫ e^{−πx²} e^{−2πixξ} dx; hoàn thành bình phương x² + 2ixξ = (x + iξ)² + ξ² → f̂ = e^{−πξ²};
co giãn u = ax: f(ax) ↔ (1/a) f̂(ξ/a); σₓ = 1/(2a√π), σ_{ξ} = a/(2√π) → σₓσ_{ξ} = 1/(4π); e^{−|x|}: tích = 1/(2√2π);
chứng minh: tích phân từng phần + Cauchy–Schwarz + Plancherel; p = hξ → σₓσ_{p} ≥ ħ/2.
Lời dẫn và mốc giây: vo_scripts_gaussian_fourier_width.py.
"""
from me_kit import *
from vo_scripts_gaussian_fourier_width import BEATS

PI = np.pi
# kiểm tra số
_x = np.linspace(-12, 12, 240001)


def sd(y, x):
    w = np.abs(y) ** 2
    m = (x * w).sum() / w.sum()
    return np.sqrt(((x - m) ** 2 * w).sum() / w.sum())


for a in (0.5, 1.0, 2.5):
    sx = sd(np.exp(-PI * a * a * _x ** 2), _x)
    sxi = sd(np.exp(-PI * _x ** 2 / a ** 2) / a, _x * 1.0)
    assert abs(sx - 1 / (2 * a * PI ** 0.5)) < 1e-4 and abs(sxi - a / (2 * PI ** 0.5)) < 1e-4
    assert abs(sx * sxi - 1 / (4 * PI)) < 1e-4
# biến đổi Fourier rời rạc của e^{−πx²} trùng với chính nó
_xi = np.linspace(-2, 2, 9)
_ft = [np.trapezoid(np.exp(-PI * _x ** 2) * np.exp(-2j * PI * _x * q), _x).real for q in _xi]
assert np.allclose(_ft, np.exp(-PI * _xi ** 2), atol=1e-6)
_xe = np.linspace(-40, 40, 400001)
_qe = np.linspace(-60, 60, 600001)
SX_E = sd(np.exp(-np.abs(_xe)), _xe)
SQ_E = sd(2 / (1 + 4 * PI ** 2 * _qe ** 2), _qe)
assert abs(SX_E * SQ_E - 1 / (2 * 2 ** 0.5 * PI)) < 2e-3 and abs(SX_E * SQ_E / (1 / (4 * PI)) - 2 ** 0.5) < 0.03

def TS(s, size=32, color=INK):
    return fitw(X(s, size, color), 8.2)


TOP = (3.3, 2.0)      # (đáy, chiều cao) đồ thị trên
BOT = (0.2, 2.0)      # đồ thị dưới
GX0, GW = -3.8, 7.6
EQ1, EQ2, EQ3, TAG_Y = -2.0, -3.3, -4.6, -5.8


def curve(fn, lo, hi, base, h, ymax, color, width=3.5, n=240):
    pts = []
    for s in np.linspace(lo, hi, n):
        y = min(fn(s) / ymax, 1.12)
        pts.append([GX0 + GW * (s - lo) / (hi - lo), base + h * y, 0])
    return VMobject().set_points_as_corners(pts).set_stroke(color, width)


class GaussianFourierWidth(BeatScene):
    TITLE = "Hàm Gauss, Fourier và độ rộng"
    VO = {n: s for _, n, s in BEATS}

    def axes(self, base, lab, col):
        ax = VGroup(Line([GX0, base, 0], [GX0 + GW, base, 0], color=DIM, stroke_width=2),
                    Line([0, base - 0.05, 0], [0, base + 2.2, 0], color=DIM, stroke_width=1.5).set_opacity(0.6))
        ax.add(T(lab, 22, col).move_to([GX0 + 0.5, base + 2.0, 0]))
        return ax

    def dual(self, ftop, fbot, rt=(-3, 3), rb=(-4, 4), ymt=1.0, ymb=2.6, ct=GOLD, cb=C4):
        return (always_redraw(lambda: curve(ftop(), rt[0], rt[1], TOP[0], TOP[1], ymt, ct)),
                always_redraw(lambda: curve(fbot(), rb[0], rb[1], BOT[0], BOT[1], ymb, cb)))

    def sbar(self, s, lo, hi, base, col):
        x0 = GX0 + GW * (-s - lo) / (hi - lo)
        x1 = GX0 + GW * (s - lo) / (hi - lo)
        return VGroup(Line([x0, base - 0.18, 0], [x1, base - 0.18, 0], color=col, stroke_width=6),
                      Line([x0, base - 0.3, 0], [x0, base - 0.06, 0], color=col, stroke_width=3),
                      Line([x1, base - 0.3, 0], [x1, base - 0.06, 0], color=col, stroke_width=3))

    def construct(self):
        a = ValueTracker(1.0)

        def ft():
            av = a.get_value()
            return lambda x: np.exp(-PI * av * av * x * x)

        def fb():
            av = a.get_value()
            return lambda q: np.exp(-PI * q * q / (av * av)) / av

        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Bóp xung hẹp lại, phổ phình ra")
        axt, axb = self.axes(TOP[0], "f(x): thời gian", GOLD), self.axes(BOT[0], "f̂(ξ): tần số", C4)
        self.play(FadeIn(axt), FadeIn(axb), run_time=0.6)
        top, bot = self.dual(ft, fb)
        bt = always_redraw(lambda: self.sbar(1 / (2 * a.get_value() * PI ** 0.5), -3, 3, TOP[0], GOLD))
        bb = always_redraw(lambda: self.sbar(a.get_value() / (2 * PI ** 0.5), -4, 4, BOT[0], C4))
        rd = always_redraw(lambda: VGroup(
            T(("σₓ = %.3f" % (1 / (2 * a.get_value() * PI ** 0.5))).replace(".", ","), 28, GOLD),
            TS(("σ_{ξ} = %.3f" % (a.get_value() / (2 * PI ** 0.5))).replace(".", ","), 28, C4),
            TS(("σₓ·σ_{ξ} = %.4f" % (1 / (4 * PI))).replace(".", ","), 30, INK)).arrange(DOWN, buff=0.18).move_to([0, -1.6, 0]))
        self.play(Create(top), Create(bot), run_time=1.2)
        self.add(bt, bb, rd)
        for target, rt in ((3.0, 3.0), (0.45, 4.0), (1.0, 2.5)):
            self.play(a.animate.set_value(target), run_time=rt)
        box = hl_box(rd[2])
        self.play(Create(box), run_time=0.5)
        self.hold(e)
        for m in (top, bot, bt, bb, rd):
            m.clear_updaters()
        self.clear_stage()

        # ---------- hoàn thành bình phương ----------
        e = self.beat("square")
        self.cap("Biến đổi 1: gộp số mũ, hoàn thành bình phương")
        cc = {"g": GOLD, "k": C5, "c": C4}
        S1 = X("{F|f̂(ξ)} {eq|=} {i|∫} {g|e^{−πx²}} {k|e^{−2πixξ}} {d|dx}", 50, cols=cc).move_to([0, EQ1, 0])
        self.play(FadeIn(S1), run_time=0.8)
        S2 = X("{F|f̂(ξ)} {eq|=} {i|∫} {g|e^{−π(x² + 2ixξ)}} {d|dx}", 50, cols=cc).move_to([0, EQ1, 0])
        morph(self, S1, S2, hl=["g", "k"], src={}, rt=1.4)
        # hình học: x² + 2bx là hình vuông thiếu một góc
        u, b = 2.2, 0.9
        o = np.array([-1.6, 1.0, 0])
        sq = Square(u, stroke_color=GOLD, fill_color=GOLD, fill_opacity=0.35).move_to(o + np.array([u / 2, u / 2, 0]))
        r1 = Rectangle(width=b, height=u, stroke_color=C5, fill_color=C5, fill_opacity=0.35).move_to(o + np.array([u + b / 2, u / 2, 0]))
        r2 = Rectangle(width=u, height=b, stroke_color=C5, fill_color=C5, fill_opacity=0.35).move_to(o + np.array([u / 2, u + b / 2, 0]))
        lx = T("x²", 30, GOLD).move_to(sq)
        self.play(FadeIn(sq), FadeIn(lx), run_time=0.6)
        lb = T("2bx: hai dải", 22, C5).next_to(r1, RIGHT, buff=0.15)
        self.play(FadeIn(r1), FadeIn(r2), FadeIn(lb), run_time=0.8)
        cn = Square(b, stroke_color=C4, fill_color=C4, fill_opacity=0.0).move_to(o + np.array([u + b / 2, u + b / 2, 0]))
        self.play(Create(cn), run_time=0.5)
        self.play(cn.animate.set_fill(C4, 0.5), flash(cn.get_center(), C4), run_time=0.7)
        lb2 = T("thêm b² thì thành hình vuông (x + b)²", 24, INK).move_to([0, -0.5, 0])
        self.play(FadeIn(lb2), run_time=0.5)
        tg = step_tag("x² + 2ixξ = (x + iξ)² + ξ²   (ở đây b = iξ)", EQ2, GOLD, 28)
        self.play(FadeIn(tg), run_time=0.5)
        S3 = X("{F|f̂(ξ)} {eq|=} {i|∫} {g|e^{−π(x + iξ)²}} {c|e^{−πξ²}} {d|dx}", 50, cols=cc).move_to([0, EQ3, 0])
        self.play(TransformFromCopy(S2, S3), run_time=1.4)
        self.play(Create(hl_box(S3["g"])), Create(hl_box(S3["c"], C4)), run_time=0.5)
        self.hold(e)
        self.clear_stage(keep=[S3])
        self.play(S3.animate.move_to([0, EQ1, 0]), run_time=0.6)

        # ---------- Gauss là ảnh của chính nó ----------
        e = self.beat("self")
        self.cap("Biến đổi 2: tách thừa số, phần còn lại bằng 1")
        S4 = X("{F|f̂(ξ)} {eq|=} {c|e^{−πξ²}} {i|∫} {g|e^{−π(x + iξ)²}} {d|dx}", 50, cols=cc).move_to([0, EQ1, 0])
        morph(self, S3, S4, hl=["c"], rt=1.4)
        axt = self.axes(TOP[0], "∫ e^{−πx²} dx = 1", GOLD)
        g0 = curve(lambda x: np.exp(-PI * x * x), -3, 3, TOP[0], TOP[1], 1.0, GOLD)
        area = Polygon(*[[GX0 + GW * (s + 3) / 6, TOP[0] + TOP[1] * np.exp(-PI * s * s), 0] for s in np.linspace(-3, 3, 120)],
                       [GX0 + GW, TOP[0], 0], [GX0, TOP[0], 0], stroke_width=0, fill_color=GOLD, fill_opacity=0.3)
        self.play(FadeIn(axt), Create(g0), run_time=0.8)
        self.play(FadeIn(area), run_time=0.8)
        sh = ValueTracker(0.0)
        gs = always_redraw(lambda: curve(lambda x: np.exp(-PI * (x - sh.get_value()) ** 2), -3, 3, TOP[0], TOP[1], 1.0, C5, 2.5))
        self.add(gs)
        self.play(sh.animate.set_value(1.2), run_time=1.5)
        self.play(sh.animate.set_value(-1.2), run_time=2.0)
        self.play(sh.animate.set_value(0.0), run_time=1.0)
        gs.clear_updaters()
        self.play(FadeOut(gs), run_time=0.3)
        tg = step_tag("dịch biến không đổi tích phân → phần ∫ bằng 1", EQ2)
        self.play(FadeIn(tg), run_time=0.4)
        S5 = X("{F|f̂(ξ)} {eq|=} {c|e^{−πξ²}}", 60, cols=cc).move_to([0, EQ3, 0])
        self.play(TransformFromCopy(S4, S5), run_time=1.2)
        b5 = hl_box(S5, GOLD, 0.2)
        self.play(Create(b5), run_time=0.5)
        axb = self.axes(BOT[0], "f̂(ξ) = e^{−πξ²}", C4)
        g1 = curve(lambda q: np.exp(-PI * q * q), -3, 3, BOT[0], BOT[1], 1.0, C4)
        self.play(FadeIn(axb), TransformFromCopy(g0, g1), run_time=1.5)
        self.play(flash(g1.get_center() + UP * 0.9, C4), flash(g0.get_center() + UP * 0.9, GOLD), run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- co giãn ----------
        e = self.beat("scale")
        self.cap("Biến đổi 3: đổi biến u = ax")
        K1 = X("{L|f(ax) ↦} {i|∫} {f|f(ax)} {k|e^{−2πixξ}} {d|dx}", 46, cols={"f": GOLD, "k": C5}).move_to([0, EQ1, 0])
        self.play(FadeIn(K1), run_time=0.7)
        tg = step_tag("u = ax,   dx = du / a", EQ1 - 0.8, GOLD, 28)
        self.play(FadeIn(tg), run_time=0.4)
        K2 = X("{L|f(ax) ↦} {a|1/a} {i|∫} {f|f(u)} {k|e^{−2πiu(ξ/a)}} {d|du}", 46, cols={"f": GOLD, "k": C5, "a": RED}).move_to([0, EQ2 - 0.3, 0])
        self.play(TransformFromCopy(K1, K2), run_time=1.4)
        self.play(Create(hl_box(K2["a"], RED)), Create(hl_box(K2["k"], C5)), run_time=0.5)
        K3 = X("{L|f(ax) ↦} {a|(1/a)}{F|f̂(ξ/a)}", 56, cols={"a": RED, "F": C4}).move_to([0, EQ3 - 0.5, 0])
        self.play(TransformFromCopy(K2, K3), run_time=1.2)
        self.play(Create(hl_box(K3, C4, 0.18)), run_time=0.5)
        axt, axb = self.axes(TOP[0], "f(ax)", GOLD), self.axes(BOT[0], "(1/a) f̂(ξ/a)", C4)
        a.set_value(1.0)
        top, bot = self.dual(ft, fb)
        al = always_redraw(lambda: T(("a = %.1f" % a.get_value()).replace(".", ","), 30, INK).move_to([2.8, 5.0, 0]))
        self.play(FadeIn(axt), FadeIn(axb), Create(top), Create(bot), FadeIn(al), run_time=1.0)
        for target in (2.0, 3.0, 1.0):
            self.play(a.animate.set_value(target), run_time=1.8)
            self.wait(0.4)
        for m in (top, bot, al):
            m.clear_updaters()
        self.hold(e)
        self.clear_stage()

        # ---------- độ rộng ----------
        e = self.beat("widths")
        self.cap("Biến đổi 4: nhân hai độ rộng, a triệt tiêu")
        W1 = X("{s|σₓ} {eq|=} {f|1//2a√π}", 50, cols={"f": GOLD}).move_to([-2.0, EQ1, 0])
        W2 = X("{s|σ_{ξ}} {eq|=} {f|a//2√π}", 50, cols={"f": C4}).move_to([2.0, EQ1, 0])
        self.play(FadeIn(W1), FadeIn(W2), run_time=0.8)
        W3 = X("{s|σₓ·σ_{ξ}} {eq|=} {f|1//2a√π} {m|·} {g|a//2√π}", 50, cols={"f": GOLD, "g": C4}).move_to([0, EQ2 - 0.3, 0])
        self.play(TransformFromCopy(VGroup(W1, W2), W3), run_time=1.4)
        crossA = VGroup(Line(W3["f"][2].get_corner(DL), W3["f"][2].get_corner(UR), color=RED, stroke_width=4),
                        Line(W3["g"][0].get_corner(DL), W3["g"][0].get_corner(UR), color=RED, stroke_width=4))
        self.play(Create(crossA), flash(W3["f"][2].get_center(), RED), flash(W3["g"][0].get_center(), RED), run_time=0.8)
        W4 = X("{s|σₓ·σ_{ξ}} {eq|=} {f|1//4π} {ap|≈ 0,0796}", 58, cols={"f": GOLD}).move_to([0, EQ3 - 0.6, 0])
        self.play(TransformFromCopy(W3, W4), run_time=1.2)
        self.play(Create(hl_box(W4, GOLD, 0.18)), run_time=0.5)
        axt, axb = self.axes(TOP[0], "|f|²", GOLD), self.axes(BOT[0], "|f̂|²", C4)
        a.set_value(1.0)
        top = always_redraw(lambda: curve(lambda x: np.exp(-2 * PI * a.get_value() ** 2 * x * x), -3, 3, TOP[0], TOP[1], 1.0, GOLD))
        bot = always_redraw(lambda: curve(lambda q: np.exp(-2 * PI * q * q / a.get_value() ** 2) / a.get_value() ** 2, -4, 4, BOT[0], BOT[1], 4.0, C4))
        bt = always_redraw(lambda: self.sbar(1 / (2 * a.get_value() * PI ** 0.5), -3, 3, TOP[0], GOLD))
        bb = always_redraw(lambda: self.sbar(a.get_value() / (2 * PI ** 0.5), -4, 4, BOT[0], C4))
        self.play(FadeIn(axt), FadeIn(axb), Create(top), Create(bot), run_time=0.8)
        self.add(bt, bb)
        self.play(a.animate.set_value(2.2), run_time=2.0)
        self.play(a.animate.set_value(0.6), run_time=2.4)
        self.play(a.animate.set_value(1.0), run_time=1.2)
        for m in (top, bot, bt, bb):
            m.clear_updaters()
        self.hold(e)
        self.clear_stage()

        # ---------- hình dạng khác ----------
        e = self.beat("other")
        self.cap("Hình dạng khác: e^(−|x|) có đỉnh nhọn")
        axt, axb = self.axes(TOP[0], "e^{−|x|}", C6), self.axes(BOT[0], "2/(1 + 4π²ξ²)", C6)
        ce = curve(lambda x: np.exp(-abs(x)), -4, 4, TOP[0], TOP[1], 1.0, C6, n=401)
        cf = curve(lambda q: 2 / (1 + 4 * PI ** 2 * q * q), -1.5, 1.5, BOT[0], BOT[1], 2.0, C6, n=301)
        gg = curve(lambda x: np.exp(-PI * x * x / 2.0), -4, 4, TOP[0], TOP[1], 1.0, GOLD, 2).set_stroke(opacity=0.5)
        self.play(FadeIn(axt), FadeIn(axb), run_time=0.5)
        self.play(Create(ce), run_time=1.2)
        self.play(Create(gg), run_time=0.8)
        self.play(Create(cf), run_time=1.2)
        tails = VGroup(Arrow([2.4, BOT[0] + 0.6, 0], [3.6, BOT[0] + 0.15, 0], color=C6, buff=0, stroke_width=3),
                       T("đuôi dài", 22, C6).move_to([3.0, BOT[0] + 0.85, 0]))
        self.play(FadeIn(tails), run_time=0.5)
        prod = SX_E * SQ_E
        bars = VGroup()
        for i, (v, c, lab) in enumerate(((1 / (4 * PI), GOLD, "Gauss"), (prod, C6, "e^(−|x|)"))):
            h = 2.4 * v / 0.12
            r = Rectangle(width=1.2, height=h, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to([-1.2 + 2.4 * i, -5.6 + h / 2, 0])
            bars.add(VGroup(r, T(lab, 22, c).next_to(r, DOWN, buff=0.12), T(("%.4f" % v).replace(".", ","), 24, c).next_to(r, UP, buff=0.1)))
        self.play(LaggedStart(*[GrowFromEdge(b[0], DOWN) for b in bars], lag_ratio=0.3), *[FadeIn(b[1:]) for b in bars], run_time=1.6)
        rt_ = TS(("tích σₓσ_{ξ}: lớn hơn ≈ %.2f lần (√2)" % (prod * 4 * PI)).replace(".", ","), 26, INK).move_to([0, -1.6, 0])
        self.play(FadeIn(rt_), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- âm nhạc ----------
        e = self.beat("music")
        self.cap("Nốt ngắn: phổ loe rộng; nốt dài: vạch nhọn")
        tau = ValueTracker(0.25)
        F0 = 6.0
        axt = self.axes(TOP[0], "sóng theo thời gian", GOLD)
        axb = VGroup(Line([GX0, BOT[0], 0], [GX0 + GW, BOT[0], 0], color=DIM, stroke_width=2), T("phổ quanh 6 Hz", 22, C4).move_to([GX0 + 1.0, BOT[0] + 2.0, 0]))
        wave = always_redraw(lambda: VMobject().set_points_as_corners(
            [[GX0 + GW * (t + 1.5) / 3, TOP[0] + 1.0 + 0.95 * np.exp(-PI * (t / tau.get_value()) ** 2) * np.cos(2 * PI * F0 * t), 0]
             for t in np.linspace(-1.5, 1.5, 700)]).set_stroke(GOLD, 2.5))
        spec = always_redraw(lambda: curve(lambda q: tau.get_value() * np.exp(-PI * tau.get_value() ** 2 * (q - F0) ** 2), 0, 12, BOT[0], BOT[1], 1.6, C4))
        tl = always_redraw(lambda: T(("độ dài nốt τ = %.2f s" % tau.get_value()).replace(".", ","), 28, INK).move_to([0, -1.2, 0]))
        self.play(FadeIn(axt), FadeIn(axb), Create(wave), Create(spec), FadeIn(tl), run_time=1.0)
        self.play(tau.animate.set_value(1.6), run_time=5.0)
        self.wait(0.5)
        self.play(tau.animate.set_value(0.2), run_time=3.5)
        self.play(tau.animate.set_value(0.6), run_time=1.5)
        for m in (wave, spec, tl):
            m.clear_updaters()
        tg = step_tag("độ rộng phổ ≈ tỉ lệ nghịch với độ dài nốt", -2.3, SOFT, 26)
        self.play(FadeIn(tg), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- chứng minh ----------
        e = self.beat("proof")
        self.cap("Ý chứng minh: ba bước")
        rows = [("‖f‖² = −2 Re⟨xf, f′⟩", "tích phân từng phần", INK),
                ("≤ 2 ‖xf‖ · ‖f′‖", "Cauchy–Schwarz", C5),
                ("= 2 ‖xf‖ · 2π ‖ξ f̂‖", "Plancherel: f′ ↔ 2πiξ f̂", C4)]
        ys = [4.6, 3.2, 1.8]
        prev = None
        for (s, why, c), y in zip(rows, ys):
            r_ = T(s, 40, c).move_to([0, y, 0])
            w_ = T(why, 22, SOFT, slant=ITALIC).next_to(r_, DOWN, buff=0.12)
            self.play(FadeIn(r_, shift=0.2 * UP) if prev is None else TransformFromCopy(prev, r_), FadeIn(w_), run_time=1.0)
            prev = r_
            self.wait(0.6)
        # Cauchy–Schwarz bằng hình: |⟨u,v⟩| = |u||v||cos θ|
        th = ValueTracker(70.0)
        oc = np.array([-2.4, -2.4, 0])

        def cs():
            t_ = np.radians(th.get_value())
            u = oc + 1.8 * RIGHT
            v = oc + 1.5 * np.array([np.cos(t_), np.sin(t_), 0])
            hb = 1.8 * 1.5 * abs(np.cos(t_)) / (2.7) * 2.0
            return VGroup(Arrow(oc, u, buff=0, color=C5, stroke_width=4), Arrow(oc, v, buff=0, color=GOLD, stroke_width=4),
                          Rectangle(width=0.5, height=max(hb, 0.01), stroke_width=0, fill_color=C5, fill_opacity=0.85).move_to([1.6, -3.4 + hb / 2, 0]))
        lim = VGroup(Rectangle(width=0.5, height=2.0, stroke_color=GOLD, stroke_width=2.5).move_to([2.6, -2.4, 0]),
                     T("|⟨u,v⟩|", 20, C5).move_to([1.6, -3.7, 0]), T("‖u‖‖v‖", 20, GOLD).move_to([2.6, -3.7, 0]))
        csg = always_redraw(cs)
        self.add(csg)
        self.play(FadeIn(lim), run_time=0.4)
        self.play(th.animate.set_value(0.0), run_time=2.5)
        self.play(th.animate.set_value(120.0), run_time=2.0)
        csg.clear_updaters()
        R4 = X("{a|‖xf‖ · ‖ξf̂‖} {g|≥} {b|‖f‖²//4π}", 52, cols={"b": GOLD}).move_to([0, -5.4, 0])
        self.play(TransformFromCopy(prev, R4), run_time=1.2)
        self.play(Create(hl_box(R4, GOLD, 0.18)), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- lượng tử ----------
        e = self.beat("quantum")
        self.cap("Lượng tử: động lượng = h × tần số")
        Q1 = X("{s|σₓ·σ_{ξ}} {g|≥} {b|1//4π}", 54, cols={"b": GOLD}).move_to([0, EQ1, 0])
        self.play(FadeIn(Q1), run_time=0.6)
        tg = TS("p = hξ   ⇒   σ_{p} = h·σ_{ξ}", 30, GOLD).move_to([0, EQ1 - 1.3, 0])
        self.play(FadeIn(tg), run_time=0.5)
        Q2 = X("{s|σₓ·σ_{p}} {g|≥} {b|h//4π} {e2|=} {c|ħ//2}", 58, cols={"b": GOLD, "c": C4}).move_to([0, EQ3 - 0.3, 0])
        self.play(TransformFromCopy(Q1, Q2), run_time=1.4)
        self.play(Create(hl_box(Q2["c"], C4)), run_time=0.5)
        w = ValueTracker(0.35)
        axt = self.axes(TOP[0], "Re ψ(x)", GOLD)
        axb = VGroup(Line([GX0, BOT[0], 0], [GX0 + GW, BOT[0], 0], color=DIM, stroke_width=2), T("|φ(p)|²", 22, C4).move_to([GX0 + 0.6, BOT[0] + 2.0, 0]))
        pk = always_redraw(lambda: VMobject().set_points_as_corners(
            [[GX0 + GW * (t + 3) / 6, TOP[0] + 1.0 + 0.95 * np.exp(-PI * (t / w.get_value()) ** 2) * np.cos(2 * PI * 2.0 * t), 0]
             for t in np.linspace(-3, 3, 600)]).set_stroke(GOLD, 2.5))
        pp = always_redraw(lambda: curve(lambda q: w.get_value() ** 2 * np.exp(-2 * PI * w.get_value() ** 2 * (q - 2.0) ** 2), -1, 5, BOT[0], BOT[1], 4.0, C4))
        self.play(FadeIn(axt), FadeIn(axb), Create(pk), Create(pp), run_time=1.0)
        self.play(w.animate.set_value(1.8), run_time=4.0)
        self.play(w.animate.set_value(0.5), run_time=3.0)
        pk.clear_updaters(); pp.clear_updaters()
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rows = [("x² + 2ixξ = (x + iξ)² + ξ²  ⇒  e^(−πx²) ↦ e^(−πξ²)", GOLD), ("u = ax:  f(ax) ↦ (1/a) f̂(ξ/a)", SOFT),
                ("σₓ · σ_{ξ} ≥ 1/(4π),  dấu bằng chỉ với hàm Gauss", C4), ("p = hξ:  σₓ · σ_{p} ≥ ħ/2", MINT)]
        grp = VGroup(*[TS(s, 32, c) for s, c in rows]).arrange(DOWN, buff=0.65).move_to([0, 1.8, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.4)
        self.play(Create(hl_box(grp[2])), run_time=0.6)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        q = VGroup(para("xung Gauss bị bóp hẹp 3 lần", 34, INK, y=-3.6), TS("độ rộng phổ = ?   tích σₓσ_{ξ} = ?", 34, GOLD).move_to([0, -4.6, 0]))
        self.play(FadeIn(q), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
