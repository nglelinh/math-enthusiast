"""Reel dirac-delta-limit (chương 3, bài 03_12 Phân bố và hàm Dirac).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching dirac_delta_limit.py DiracDeltaLimit
Các phép biến đổi: ∫ g_ε φ dx, đổi biến x = εu → ∫ g₁(u) φ(εu) du → φ(0); ⟨δ, φ⟩ = φ(0);
tích phân từng phần ∫ f′φ = −∫ fφ′ → ⟨T′, φ⟩ = −⟨T, φ′⟩; H′ = δ; |x|′ = sgn, |x|″ = 2δ; G = −½|x|, u = G * f;
ĝ_ε(ξ) = e^{−2π²ε²ξ²} → 1; ∫ g_ε² = 1/(2√π ε) → ∞. Lời dẫn và mốc giây: vo_scripts_dirac_delta_limit.py.
"""
from me_kit import *


def TS(s, size=32, color=INK):
    return fitw(X(s, size, color), 8.2)

from vo_scripts_dirac_delta_limit import BEATS

PI = np.pi
SQ2PI = np.sqrt(2 * PI)


def g(eps, x):
    return np.exp(-x * x / (2 * eps * eps)) / (SQ2PI * eps)


def phi(x):
    return np.exp(-x * x / 6) * (1 + 0.5 * np.sin(1.3 * x + 0.4))


PHI0 = phi(0.0)
_x = np.linspace(-12, 12, 480001)
_dx = _x[1] - _x[0]
for eps in (1.0, 0.3, 0.05):
    assert abs(g(eps, _x).sum() * _dx - 1) < 1e-6
assert abs((g(0.01, _x) * phi(_x)).sum() * _dx - PHI0) < 1e-3
assert abs((g(0.2, _x) ** 2).sum() * _dx - 1 / (2 * np.sqrt(PI) * 0.2)) < 1e-6
# Green: u = G * f với G = −|x|/2 thoả −u'' = f
_s = np.linspace(-6, 6, 2401)
_ds = _s[1] - _s[0]


def src(x):
    return 1.2 * np.exp(-(x + 1.2) ** 2 / 0.3) + 0.8 * np.exp(-(x - 1.4) ** 2 / 0.5)


U = np.array([(-0.5 * np.abs(xx - _s) * src(_s)).sum() * _ds for xx in _s])
_upp = (U[2:] - 2 * U[1:-1] + U[:-2]) / _ds ** 2
assert np.max(np.abs(-_upp - src(_s[1:-1]))) < 2e-2

GX0, GW = -3.8, 7.6
EQ1, EQ2, EQ3, TAG_Y = -2.0, -3.3, -4.6, -5.9


def X2S(x, lo=-4, hi=4):
    return GX0 + GW * (x - lo) / (hi - lo)


def plot(fn, base, sy, color, lo=-4, hi=4, width=3.5, n=400, cap=None):
    pts = []
    for x in np.linspace(lo, hi, n):
        y = fn(x)
        if cap is not None:
            y = min(y, cap)
        pts.append([X2S(x, lo, hi), base + sy * y, 0])
    return VMobject().set_points_as_corners(pts).set_stroke(color, width)


def area(fn, base, sy, color, lo=-4, hi=4, op=0.3, n=300, cap=None):
    xs = np.linspace(lo, hi, n)
    ys = [min(fn(x), cap) if cap is not None else fn(x) for x in xs]
    pts = [[X2S(x, lo, hi), base + sy * y, 0] for x, y in zip(xs, ys)]
    return Polygon(*pts, [X2S(hi, lo, hi), base, 0], [X2S(lo, lo, hi), base, 0], stroke_width=0, fill_color=color, fill_opacity=op)


class DiracDeltaLimit(BeatScene):
    TITLE = "Xung Dirac: giới hạn của hình chuông"
    VO = {n: s for _, n, s in BEATS}

    def axis(self, base, lo=-4, hi=4, label=None, col=DIM):
        g_ = VGroup(Line([GX0, base, 0], [GX0 + GW, base, 0], color=DIM, stroke_width=2),
                    Line([X2S(0, lo, hi), base - 0.1, 0], [X2S(0, lo, hi), base + 0.15, 0], color=DIM, stroke_width=2))
        if label:
            g_.add(TS(label, 22, col).next_to([GX0, base + 0.35, 0], RIGHT, buff=0.0))
        return g_

    def construct(self):
        ep = ValueTracker(1.0)
        BASE, SY, CAP = 0.6, 1.25, 3.7

        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Chuông diện tích 1, hẹp dần")
        ax = self.axis(BASE)
        self.play(FadeIn(ax), run_time=0.4)
        bell = always_redraw(lambda: plot(lambda x: g(ep.get_value(), x), BASE, SY, GOLD, cap=CAP, n=600))
        fill = always_redraw(lambda: area(lambda x: g(ep.get_value(), x), BASE, SY, GOLD, cap=CAP, n=600))
        rd = always_redraw(lambda: VGroup(T(("ε = %.3f" % ep.get_value()).replace(".", ","), 28, INK),
                                          T("diện tích = 1", 28, GOLD),
                                          T(("đỉnh = %.1f" % (1 / (SQ2PI * ep.get_value()))).replace(".", ","), 28, INK)).arrange(DOWN, buff=0.15).move_to([0, -1.5, 0]))
        self.play(Create(bell), FadeIn(fill), FadeIn(rd), run_time=1.0)
        self.play(ep.animate.set_value(0.25), run_time=3.0)
        self.play(ep.animate.set_value(0.04), run_time=3.0)
        up = Arrow([X2S(0), BASE + SY * CAP - 0.2, 0], [X2S(0), BASE + SY * CAP + 0.5, 0], color=GOLD, buff=0, stroke_width=4)
        self.play(GrowArrow(up), flash([X2S(0), BASE + SY * CAP, 0], GOLD), run_time=0.7)
        for m in (bell, fill, rd):
            m.clear_updaters()
        q = para("giới hạn không phải là một hàm số", 30, RED, y=-3.6)
        self.play(FadeIn(q), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tác động lên hàm thử ----------
        e = self.beat("sift")
        self.cap("Đo tác động lên hàm thử φ")
        ep.set_value(1.0)
        ax = self.axis(BASE)
        ph = plot(phi, BASE, SY, C4)
        pl = T("φ(x)", 26, C4).move_to([X2S(2.8), BASE + SY * phi(2.8) + 0.4, 0])
        self.play(FadeIn(ax), Create(ph), FadeIn(pl), run_time=0.9)
        bell = always_redraw(lambda: plot(lambda x: g(ep.get_value(), x), BASE, SY, GOLD, cap=CAP, n=600, width=2.5))
        prod = always_redraw(lambda: area(lambda x: g(ep.get_value(), x) * phi(x), BASE, SY, MINT, cap=CAP, n=600, op=0.45))
        val = lambda: (g(ep.get_value(), _x) * phi(_x)).sum() * _dx
        rd = always_redraw(lambda: VGroup(TS(("∫ g_{ε} φ dx = %.4f" % val()).replace(".", ","), 30, MINT),
                                          T(("φ(0) = %.4f" % PHI0).replace(".", ","), 30, C4)).arrange(DOWN, buff=0.18).move_to([0, -1.5, 0]))
        self.play(Create(bell), FadeIn(prod), FadeIn(rd), run_time=1.0)
        self.play(ep.animate.set_value(0.3), run_time=3.0)
        self.play(ep.animate.set_value(0.02), run_time=3.0)
        for m in (bell, prod, rd):
            m.clear_updaters()
        dot = glow_dot([X2S(0), BASE + SY * PHI0, 0], C4, radius=0.07, halo=0.25)
        self.play(FadeIn(dot), flash(dot.get_center(), C4), run_time=0.7)
        self.hold(e)
        self.clear_stage()

        # ---------- đổi biến ----------
        e = self.beat("subst")
        self.cap("Biến đổi 1: đổi biến x = εu")
        cc = {"g": GOLD, "p": C4}
        S1 = X("{i|∫} {g|g_{ε}(x)} {p|φ(x)} {d|dx}", 54, cols=cc).move_to([0, EQ1, 0])
        self.play(FadeIn(S1), run_time=0.6)
        tg = TS("x = εu,   dx = ε du,   ε·g_{ε}(εu) = g₁(u)", 26, GOLD).move_to([0, EQ1 - 0.85, 0])
        self.play(FadeIn(tg), run_time=0.5)
        S2 = X("{i|∫} {g|g₁(u)} {p|φ(εu)} {d|du}", 54, cols=cc).move_to([0, EQ2 - 0.3, 0])
        self.play(TransformFromCopy(S1, S2), run_time=1.4)
        self.play(Create(hl_box(S2["g"])), Create(hl_box(S2["p"], C4)), run_time=0.5)
        # hình: trên trục u, chuông cố định, φ(εu) phẳng dần
        ax = self.axis(BASE, label="trục u")
        ep.set_value(1.0)
        g1 = plot(lambda u: g(1.0, u), BASE, SY * 2.0, GOLD)
        pe = always_redraw(lambda: plot(lambda u: phi(ep.get_value() * u), BASE, SY, C4))
        el = always_redraw(lambda: T(("ε = %.2f" % ep.get_value()).replace(".", ","), 28, INK).move_to([2.8, 5.0, 0]))
        self.play(FadeIn(ax), Create(g1), Create(pe), FadeIn(el), run_time=1.0)
        self.play(ep.animate.set_value(0.05), run_time=4.0)
        pe.clear_updaters(); el.clear_updaters()
        S3 = X("{p|φ(0)} {i|∫} {g|g₁(u)} {d|du}", 54, cols=cc).move_to([0, EQ3 - 0.4, 0])
        self.play(TransformFromCopy(S2, S3), run_time=1.3)
        S4 = X("{p|φ(0)} {m|· 1}", 60, cols=cc).move_to([0, EQ3 - 0.4, 0])
        morph(self, S3, S4, hl=["i", "g", "d"], src={"m": "g"}, rt=1.2)
        self.play(Create(hl_box(S4, C4, 0.18)), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- định nghĩa ----------
        e = self.beat("define")
        self.cap("Định nghĩa: δ là một quy tắc")
        D1 = X("{l|⟨δ, φ⟩} {eq|=} {r|φ(0)}", 64, cols={"r": C4, "l": GOLD}).move_to([0, -2.2, 0])
        self.play(FadeIn(D1, scale=1.1), run_time=0.8)
        bd = hl_box(D1, GOLD, 0.22)
        self.play(Create(bd), flash(D1.get_center(), GOLD, r_max=1.2), run_time=0.8)
        D2 = X("{l|⟨f, φ⟩} {eq|=} {r|∫ f(x) φ(x) dx}", 44, cols={"l": SOFT}).move_to([0, -3.7, 0])
        self.play(FadeIn(D2), run_time=0.6)
        ax = self.axis(BASE)
        needle = DashedLine([X2S(0), BASE, 0], [X2S(0), BASE + 4.2, 0], color=GOLD, stroke_width=3)
        self.play(FadeIn(ax), Create(needle), run_time=0.6)
        tests = [phi, lambda x: 0.4 + 0.9 * np.exp(-(x - 1.0) ** 2), lambda x: 1.6 * np.exp(-(x + 0.5) ** 2 / 2) * np.cos(x)]
        cols = [C4, C5, C6]
        cur = None
        for fn, c in zip(tests, cols):
            cv = plot(fn, BASE, SY, c)
            d_ = glow_dot([X2S(0), BASE + SY * fn(0.0), 0], c, radius=0.07, halo=0.25)
            tx = T(("φ(0) = %.3f" % fn(0.0)).replace(".", ","), 30, c).move_to([0, -0.6, 0])
            grp = VGroup(cv, d_, tx)
            if cur is None:
                self.play(Create(cv), run_time=1.0)
                self.play(FadeIn(d_), FadeIn(tx), flash(d_.get_center(), c), run_time=0.6)
            else:
                self.play(ReplacementTransform(cur[0], cv), ReplacementTransform(cur[1], d_), ReplacementTransform(cur[2], tx), run_time=1.2)
                self.play(flash(d_.get_center(), c), run_time=0.5)
            cur = grp
            self.wait(0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tích phân từng phần ----------
        e = self.beat("parts")
        self.cap("Biến đổi 2: tích phân từng phần")
        P1 = X("{a|∫ f′φ dx} {eq|=} {b|[fφ]} {m|− ∫ fφ′ dx}", 50, cols={"b": RED, "m": C4}).move_to([0, EQ1, 0])
        self.play(FadeIn(P1), run_time=0.8)
        ax = self.axis(BASE)

        def bump(x):
            return np.where(np.abs(x) < 3, np.exp(-1 / np.maximum(1 - (x / 3) ** 2, 1e-9)) * np.e * 1.8, 0.0)
        bp = plot(lambda x: float(bump(np.array(x))), BASE, SY, C4, n=500)
        self.play(FadeIn(ax), Create(bp), run_time=1.0)
        self.play(flash([X2S(-3), BASE, 0], RED), flash([X2S(3), BASE, 0], RED), run_time=0.8)
        z = T("φ = 0 ở ngoài một đoạn  ⇒  [fφ] = 0", 26, RED).move_to([0, -0.6, 0])
        self.play(FadeIn(z), Create(hl_box(P1["b"], RED)), run_time=0.6)
        P2 = X("{a|∫ f′φ dx} {eq|=} {m|− ∫ fφ′ dx}", 50, cols={"m": C4}).move_to([0, EQ2 - 0.2, 0])
        self.play(TransformFromCopy(P1, P2), run_time=1.2)
        P3 = X("{a|⟨T′, φ⟩} {eq|=} {m|−⟨T, φ′⟩}", 60, cols={"a": GOLD, "m": C4}).move_to([0, EQ3 - 0.5, 0])
        self.play(TransformFromCopy(P2, P3), run_time=1.3)
        self.play(Create(hl_box(P3, GOLD, 0.2)), run_time=0.5)
        tg = step_tag("vế phải luôn có nghĩa ⇒ mọi phân bố đều có đạo hàm", TAG_Y - 0.5)
        self.play(FadeIn(tg), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- Heaviside ----------
        e = self.beat("heaviside")
        self.cap("Biến đổi 3: H′ = δ")
        from math import erf
        H1 = X("{a|⟨H′, φ⟩} {eq|=} {b|− ∫₀^{∞} φ′ dx}", 46, cols={"a": GOLD}).move_to([0, EQ1, 0])
        self.play(FadeIn(H1), run_time=0.6)
        H2 = X("{a|⟨H′, φ⟩} {eq|=} {b|−[φ(∞) − φ(0)]}", 46, cols={"a": GOLD, "b": C5}).move_to([0, EQ2 - 0.1, 0])
        self.play(TransformFromCopy(H1, H2), run_time=1.2)
        H3 = X("{a|⟨H′, φ⟩} {eq|=} {b|φ(0)} {ar|⇒} {c|H′ = δ}", 50, cols={"a": GOLD, "b": C4, "c": GOLD}).move_to([0, EQ3 - 0.2, 0])
        self.play(TransformFromCopy(H2, H3), run_time=1.2)
        self.play(Create(hl_box(H3["c"])), run_time=0.5)
        ep.set_value(0.6)
        a1, a2 = self.axis(3.2, label="H_{ε} (bậc thang làm trơn)", col=SOFT), self.axis(0.2, label="H_{ε}′", col=GOLD)
        stp = always_redraw(lambda: plot(lambda x: 0.5 * (1 + erf(x / (np.sqrt(2) * ep.get_value()))), 3.2, 1.6, SOFT, n=500))
        der = always_redraw(lambda: plot(lambda x: g(ep.get_value(), x), 0.2, 0.9, GOLD, cap=2.6, n=600))
        self.play(FadeIn(a1), FadeIn(a2), Create(stp), Create(der), run_time=1.0)
        self.play(ep.animate.set_value(0.05), run_time=4.0)
        self.play(ep.animate.set_value(0.3), run_time=1.5)
        self.play(ep.animate.set_value(0.03), run_time=2.0)
        stp.clear_updaters(); der.clear_updaters()
        self.hold(e)
        self.clear_stage()

        # ---------- |x| ----------
        e = self.beat("absx")
        self.cap("|x|′ = sgn,  |x|″ = 2δ")
        ep.set_value(0.8)
        bases = [4.0, 2.0, 0.0]
        labs = [("|x|", INK), ("|x|′ = sgn x", C5), ("|x|″ = 2δ", GOLD)]
        axs = VGroup(*[self.axis(b_, label=l, col=c) for b_, (l, c) in zip(bases, labs)])
        f0 = always_redraw(lambda: plot(lambda x: ep.get_value() * np.log(2 * np.cosh(x / ep.get_value())), bases[0], 0.38, INK, n=500))
        f1 = always_redraw(lambda: plot(lambda x: np.tanh(x / ep.get_value()), bases[1] + 0.7, 0.6, C5, n=500))
        f2 = always_redraw(lambda: plot(lambda x: 1 / (ep.get_value() * np.cosh(x / ep.get_value()) ** 2), bases[2], 0.55, GOLD, cap=3.0, n=600))
        self.play(FadeIn(axs), Create(f0), Create(f1), Create(f2), run_time=1.2)
        self.play(ep.animate.set_value(0.04), run_time=5.0)
        for m in (f0, f1, f2):
            m.clear_updaters()
        jl = VGroup(DoubleArrow([X2S(0) + 0.35, bases[1] + 0.1, 0], [X2S(0) + 0.35, bases[1] + 1.3, 0], color=C5, buff=0, stroke_width=3),
                    T("bước nhảy 2", 22, C5).move_to([X2S(0) + 1.4, bases[1] + 0.7, 0]))
        self.play(FadeIn(jl), run_time=0.5)
        A1 = X("{a|(|x|)″} {eq|=} {b|(2H − 1)′} {e2|=} {c|2δ}", 52, cols={"c": GOLD}).move_to([0, EQ2, 0])
        self.play(FadeIn(A1), run_time=0.7)
        self.play(Create(hl_box(A1["c"])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- hàm Green ----------
        e = self.beat("green")
        self.cap("Hàm Green G = −|x|/2: chồng các bản sao")
        G1 = X("{a|−G″} {eq|=} {b|δ}   {c|⇒}   {d|u = G * f} {e3|giải} {f|−u″ = f}", 40, cols={"b": GOLD, "d": GOLD, "f": C4}).move_to([0, EQ2, 0])
        fitw(G1, 8.4).move_to([0, EQ2, 0])
        self.play(FadeIn(G1), run_time=0.8)
        a1 = self.axis(4.2, -4, 4, label="nguồn f", col=C4)
        fc = plot(src, 4.2, 0.9, C4, lo=-4, hi=4)
        self.play(FadeIn(a1), Create(fc), run_time=0.8)
        base2 = 3.0
        a2 = self.axis(base2, -4, 4, label="u = G * f", col=GOLD)
        self.play(FadeIn(a2), run_time=0.4)
        SC = 0.4
        tents = VGroup()
        ss = np.linspace(-2.4, 2.8, 14)
        for s0 in ss:
            w_ = src(s0) * (ss[1] - ss[0])
            t_ = plot(lambda x, s0=s0, w_=w_: -0.5 * abs(x - s0) * w_, base2, SC, SOFT, lo=-4, hi=4, width=1.6, n=60).set_stroke(opacity=0.6)
            d_ = glow_dot([X2S(s0, -4, 4), 4.2 + 0.9 * src(s0), 0], C4, radius=0.04, halo=0.14)
            tents.add(t_)
            self.play(FadeIn(d_), Create(t_), run_time=0.32)
            self.remove(d_)
        uc = plot(lambda x: float(np.interp(x, _s, U)), base2, SC, GOLD, lo=-4, hi=4, width=4)
        self.play(Create(uc), tents.animate.set_stroke(opacity=0.2), run_time=1.5)
        self.play(flash(uc.get_center(), GOLD, r_max=1.0), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- Fourier ----------
        e = self.beat("fourier")
        self.cap("Fourier: chuông hẹp → phổ phẳng → δ̂ = 1")
        ep.set_value(0.6)
        a1, a2 = self.axis(3.2, label="g_{ε}(x)", col=GOLD), self.axis(0.2, label="ĝ_{ε}(ξ)", col=C4)
        top = always_redraw(lambda: plot(lambda x: g(ep.get_value(), x), 3.2, 0.9, GOLD, cap=2.2, n=600))
        bot = always_redraw(lambda: plot(lambda q: np.exp(-2 * PI ** 2 * ep.get_value() ** 2 * q * q), 0.2, 1.8, C4, n=400))
        one = DashedLine([GX0, 2.0, 0], [GX0 + GW, 2.0, 0], color=C4, stroke_width=2).set_opacity(0.5)
        self.play(FadeIn(a1), FadeIn(a2), Create(top), Create(bot), Create(one), run_time=1.0)
        self.play(ep.animate.set_value(0.03), run_time=5.0)
        top.clear_updaters(); bot.clear_updaters()
        F1 = X("{a|ĝ_{ε}(ξ)} {eq|=} {b|e^{−2π²ε²ξ²}} {ar|→} {c|1}", 50, cols={"c": C4}).move_to([0, EQ2, 0])
        self.play(FadeIn(F1), run_time=0.7)
        self.play(Create(hl_box(F1["c"], C4)), run_time=0.4)
        tg = step_tag("xung tức thời chứa đều mọi tần số", EQ3)
        self.play(FadeIn(tg), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- vùng cấm ----------
        e = self.beat("danger")
        self.cap("Vùng cấm: δ² không có nghĩa")
        Z1 = X("{a|∫ g_{ε}² dx} {eq|=} {b|1//2√π ε} {ar|→} {c|∞}", 54, cols={"c": RED}).move_to([0, EQ2, 0])
        self.play(FadeIn(Z1), run_time=0.8)
        eps_l = [1.0, 0.5, 0.25, 0.1, 0.05, 0.01]
        bars = VGroup()
        for i, ev in enumerate(eps_l):
            v = 1 / (2 * np.sqrt(PI) * ev)
            h = min(0.75 * v, 4.6)
            r = Rectangle(width=0.8, height=h, stroke_width=0, fill_color=RED if h >= 4.6 else spectral(i / 6), fill_opacity=0.85)
            r.move_to([-3.25 + 1.3 * i, 0.2 + h / 2, 0])
            bars.add(VGroup(r, T(("ε=%g" % ev).replace(".", ","), 20, DIM).next_to(r, DOWN, buff=0.1),
                            T(("%.1f" % v).replace(".", ","), 22, INK).next_to(r, UP, buff=0.08)))
        self.play(LaggedStart(*[GrowFromEdge(b[0], DOWN) for b in bars], lag_ratio=0.3), *[FadeIn(b[1:]) for b in bars], run_time=2.5)
        self.play(Create(hl_box(Z1["c"], RED)), run_time=0.4)
        tg = step_tag("phép toán tuyến tính: an toàn;  nhân hai phân bố kỳ dị: không", EQ3, SOFT, 24)
        self.play(FadeIn(tg), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rows = [("∫ g_{ε} φ dx → φ(0)   (đổi biến x = εu)", MINT), ("⟨δ, φ⟩ = φ(0)", GOLD), ("⟨T′, φ⟩ = −⟨T, φ′⟩", SOFT),
                ("H′ = δ,   |x|″ = 2δ", C5), ("G = −|x|/2:  −u″ = f  ⇔  u = G * f", C4)]
        grp = VGroup(*[TS(s, 34, c) for s, c in rows]).arrange(DOWN, buff=0.6).move_to([0, 1.8, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.4)
        self.play(Create(hl_box(grp[1])), run_time=0.6)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        q = VGroup(para("x · δ = ?", 48, GOLD, y=-3.8), para("gợi ý: tính ⟨x·δ, φ⟩", 28, DIM, y=-5.0))
        self.play(FadeIn(q), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
