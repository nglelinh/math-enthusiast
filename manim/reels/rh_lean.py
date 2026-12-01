"""Reel: từ tích Euler đến giả thuyết Riemann và chứng minh bằng Lean (11/2026).
Render: REEL_LANG=vi manim -qh --frame_rate 30 rh_lean.py RHLean   (lời đọc: rh_lean_vo.py, kịch bản + mốc: vo_scripts_rh_lean.py)
Sàng Euler -> tích riêng phần hội tụ về π²/6 -> thác triển giải tích -> không điểm trên Re s = 1/2
-> π(x), x/ln x, li(x) -> 10^13 không điểm -> các dòng Lean chạy.
Nền tối, bố cục cố định: tiêu đề trên cùng, tên cảnh, vùng hình, phụ đề, dải 8 chấm tiến độ. Chỉ có bản tiếng Việt, không cần LaTeX."""
from common import *
import common
import json, os, re
import numpy as np
import mpmath as mp

BG = "#0b1020"
config.background_color = BG
FONT = common.FONT = "Arial"
GOLD, CYAN, ROSE, LIME, LAV = "#ffc94d", "#4cc9f0", "#ff7eb6", "#80ed99", "#b8a1ff"
WORDS_PS = 3.0
VO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vo", "rh_lean")
KEYS = ["sieve", "product", "continuation", "zeros", "primes", "numerics", "lean", "outro"]
NAMES = ["Sàng Euler", "Tích Euler", "Thác triển giải tích", "Không điểm trên Re s = 1/2",
         "Đếm số nguyên tố", "Kiểm tra bằng máy tính", "Chứng minh bằng Lean", "Tóm lại"]

# ---------------- số liệu (kiểm tra khi render) ----------------
XMAX = 1_000_000
_sv = np.ones(XMAX + 1, bool); _sv[:2] = False
for _i in range(2, 1001):
    if _sv[_i]:
        _sv[_i * _i::_i] = False
PI_CUM = np.cumsum(_sv)                       # PI_CUM[x] = π(x)
assert PI_CUM[100] == 25 and PI_CUM[XMAX] == 78498
PR = [int(p) for p in np.nonzero(_sv)[0][:15]]
PART = list(np.cumprod([1 / (1 - p ** -2.0) for p in PR]))
assert f"{PART[0]:.4f}" == "1.3333" and f"{PART[1]:.4f}" == "1.5000" and f"{PART[2]:.4f}" == "1.5625"
TARGET = np.pi ** 2 / 6
LI = lambda x: float(mp.li(x))
assert round(LI(1e6)) == 78628 and round(1e6 / np.log(1e6)) == 72382
ZEROS = [float(mp.zetazero(k).imag) for k in range(1, 11)]
assert f"{ZEROS[0]:.2f}" == "14.13" and f"{ZEROS[1]:.2f}" == "21.02" and f"{ZEROS[2]:.2f}" == "25.01"
TMAX = 51.0
TS = np.linspace(0.0, TMAX, 2400)
ZV = np.array([complex(mp.zeta(mp.mpc(0.5, t))) for t in TS])
LEAN_LINES, LEAN_CODE, SHORT_CODE = 17_374_215, 15_531_759, 76_149


def fmt(n):
    return f"{int(round(n)):,}".replace(",", ".")


def dec(x, k=4):
    return f"{x:.{k}f}".replace(".", ",")


def M(s, size=40, color=WHITE):
    """Công thức một dòng bằng Text Unicode: _{dưới}, ^{trên}."""
    toks = re.findall(r"_\{([^}]*)\}|\^\{([^}]*)\}|([^_^]+)", s)
    g = VGroup(); x = 0.0

    def piece(txt, sz, dy, x0):
        m = Text("|" + txt, font=FONT, font_size=sz, color=color)
        bar = m[0]
        m.shift(np.array([x0 - bar.get_right()[0], dy - bar.get_center()[1], 0]))
        m.remove(bar)
        return m
    for sub, sup, norm in toks:
        if norm:
            m = piece(norm, size, 0, x); x = m.get_right()[0] + 0.03
        else:
            t, dy = (sub, -size * 0.0055) if sub else (sup, size * 0.0065)
            m = piece(t, size * 0.6, dy, x - 0.05); x = m.get_right()[0] + 0.05
        g.add(m)
    return g.move_to(ORIGIN)


class RHLean(Scene):
    def setup(self):
        self.durs = {}
        p = os.path.join(VO_DIR, "durations.json")
        if LANG == "vi" and os.path.exists(p):
            self.durs = json.load(open(p))
        self.starts = {}
        import rh_lean_vo
        self.vo_text = rh_lean_vo.VO
        self.memo = {}

    def beat(self, key):
        self.starts[key] = float(self.time)
        d = self.durs.get(key) or len(self.vo_text[key].split()) / WORDS_PS
        i = KEYS.index(key)
        hd = fit(T(NAMES[i], 30, CYAN), 8.3).move_to([0, 6.05, 0])
        dots = VGroup(*[Dot(radius=0.07 if j != i else 0.11, color=GOLD if j == i else GREY_D) for j in range(8)])
        dots.arrange(RIGHT, buff=0.32).move_to([0, -6.95, 0])
        anims = [FadeIn(hd, shift=DOWN * 0.15)]
        if getattr(self, "hd", None) is not None:
            anims.append(FadeOut(self.hd))
        self.play(*anims, Transform(self.dots, dots) if getattr(self, "dots", None) else FadeIn(dots), run_time=0.5)
        if getattr(self, "dots", None) is None:
            self.dots = dots
        self.hd = hd
        return self.time + d + 0.6 - 0.5

    def hold(self, until):
        if until > self.time:
            self.wait(until - self.time)

    def cap(self, s, color=WHITE, size=30, y=-4.75):
        return fit(T(s, size, color), 8.4).move_to([0, y, 0])

    def say(self, old, s, color=WHITE, size=30, y=-4.75, rt=0.5):
        new = self.cap(s, color, size, y)
        if old is None:
            self.play(FadeIn(new), run_time=rt)
        else:
            self.play(FadeOut(old), FadeIn(new), run_time=rt)
        return new

    def txt(self, s, size, color):
        k = (s, size, color)
        if k not in self.memo:
            self.memo[k] = Text(s, font=FONT, font_size=size, color=color)
        return self.memo[k].copy()

    def clear_mid(self, *keep):
        keep = set(keep) | {self.hd, self.dots, self.title}
        mobs = [m for m in self.mobjects if m not in keep]
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=0.6)
        for m in mobs:
            self.remove(m)

    def construct(self):
        self.hd = None; self.dots = None
        self.title = fit(T("Giả thuyết Riemann: từ Euler đến Lean", 38, GOLD), 8.4).move_to([0, 6.8, 0])
        self.add(self.title)

        # ============ 1. sàng Euler ============
        until = self.beat("sieve")
        f0 = M("ζ(s) = 1 + 1/2^{s} + 1/3^{s} + 1/4^{s} + …", 38).move_to([0, 4.9, 0])
        self.play(Write(f0), run_time=1.6)
        N = 30
        tiles = VGroup()
        for n in range(1, N + 1):
            r, c = divmod(n - 1, 5)
            sq = RoundedRectangle(width=1.45, height=1.0, corner_radius=0.12, stroke_color=CYAN, stroke_width=2,
                                  fill_color=CYAN, fill_opacity=0.12)
            lab = M(f"1/{n}^{{s}}", 30)
            tiles.add(VGroup(sq, lab.move_to(sq)).move_to([(c - 2) * 1.62, 3.25 - r * 1.16, 0]))
        self.play(LaggedStart(*[FadeIn(t, scale=0.6) for t in tiles], lag_ratio=0.04), run_time=2.2)
        c = self.say(None, "Mỗi ô là một số hạng 1/nˢ")
        mult = VGroup()
        alive = set(range(1, N + 1))
        for k, p in enumerate([2, 3, 5, 7]):
            fac = M(f"(1 − {p}^{{−s}})", 34, ROSE)
            mult.add(fac)
            mult.arrange(RIGHT, buff=0.12).move_to([0, 4.25, 0])
            kill = [n for n in sorted(alive) if n % p == 0]
            hl = [tiles[n - 1] for n in kill]
            c2 = self.cap(f"× (1 − {p}⁻ˢ): xoá mọi số hạng chia hết cho {p}", ROSE)
            self.play(FadeIn(fac, shift=DOWN * 0.2), FadeOut(c), FadeIn(c2),
                      *[t[0].animate.set_stroke(ROSE).set_fill(ROSE, 0.35) for t in hl], run_time=0.8)
            c = c2
            self.play(*[t.animate.scale(0.3).set_opacity(0) for t in hl], run_time=1.4 if k < 2 else 1.0)
            alive -= set(kill)
            self.wait(2.2 if k < 2 else 1.4)
        c = self.say(c, "Còn lại: 1 và các số có ước nguyên tố > 7", GOLD)
        self.play(*[tiles[n - 1][0].animate.set_stroke(GOLD) for n in alive], run_time=0.5)
        self.wait(1.0)
        c = self.say(c, "Sàng hết mọi p: ζ(s) · ∏ (1 − p⁻ˢ) = 1", GOLD)
        self.play(*[tiles[n - 1].animate.scale(0.3).set_opacity(0) for n in alive if n > 1],
                  tiles[0].animate.scale(1.6).move_to([0, 1.2, 0]), run_time=1.2)
        self.hold(until)
        self.clear_mid()

        # ============ 2. tích Euler, s = 2 ============
        until = self.beat("product")
        ep = M("ζ(s) = ∏_{p} 1/(1 − p^{−s})", 46, GOLD).move_to([0, 4.9, 0])
        self.play(Write(ep), run_time=1.4)
        s2 = M("s = 2:   1 + 1/4 + 1/9 + … = π^{2}/6 ≈ 1,6449", 32).move_to([0, 4.0, 0])
        fit(s2, 8.4)
        self.play(FadeIn(s2), run_time=0.7)
        ax = Axes(x_range=[0, 15.5, 1], y_range=[1.0, 1.75, 0.25], x_length=7.6, y_length=6.2,
                  axis_config=dict(color=GREY_B, include_tip=False, stroke_width=2),
                  y_axis_config=dict(numbers_to_include=[]), x_axis_config=dict(numbers_to_include=[])).move_to([0.25, -0.15, 0])
        ylabs = VGroup(*[self.txt(dec(v, 2), 22, GREY_B).next_to(ax.c2p(0, v), LEFT, 0.12) for v in [1.0, 1.25, 1.5]])
        tl = DashedLine(ax.c2p(0, TARGET), ax.c2p(15.5, TARGET), color=LIME, stroke_width=3)
        tlab = M("π^{2}/6", 26, LIME).next_to(ax.c2p(0, TARGET), LEFT, 0.12)
        self.play(Create(ax), FadeIn(ylabs), Create(tl), FadeIn(tlab), run_time=1.0)
        val = None; prev = None
        pts = VGroup(); segs = VGroup()
        for i, (p, v) in enumerate(zip(PR, PART)):
            d = Dot(ax.c2p(i + 1, v), radius=0.08, color=GOLD)
            plab = self.txt(str(p), 20, GREY_A).next_to(ax.c2p(i + 1, 1.0), DOWN, 0.15)
            nv = VGroup(M(f"∏_{{p ≤ {p}}} =", 34, WHITE), self.txt(dec(v), 40, GOLD)).arrange(RIGHT, buff=0.25).move_to([0, -4.0, 0])
            an = [FadeIn(d, scale=0.5), FadeIn(plab)]
            if prev is not None:
                ln = Line(prev.get_center(), d.get_center(), color=GOLD, stroke_width=3)
                segs.add(ln); an.append(Create(ln))
            an.append(FadeIn(nv) if val is None else Transform(val, nv))
            self.play(*an, run_time=0.9 if i < 3 else 0.35)
            if val is None:
                val = nv
            if i < 3:
                self.wait(1.2)
            pts.add(d); prev = d
        c = self.say(None, "Vế trái: mọi số nguyên n.  Vế phải: chỉ số nguyên tố p.", CYAN, 28, y=-5.0)
        self.hold(until)
        self.clear_mid()

        # ============ 3. thác triển giải tích ============
        until = self.beat("continuation")
        pl = ComplexPlane(x_range=[-8, 3, 1], y_range=[-4, 4, 1], x_length=8.4, y_length=6.1,
                          background_line_style=dict(stroke_color=GREY_D, stroke_width=1, stroke_opacity=0.5),
                          axis_config=dict(stroke_color=GREY_B)).move_to([0.0, 1.0, 0])
        sx = pl.x_length / 11.0
        reglab = M("Re s > 1: chuỗi hội tụ", 28, CYAN).move_to([0, 4.85, 0])
        reg = Rectangle(width=2 * sx, height=pl.y_length, stroke_width=0, fill_color=CYAN, fill_opacity=0.28)
        reg.move_to(pl.n2p(complex(2, 0)))
        xl = VGroup(*[self.txt(str(k), 20, GREY_B).next_to(pl.n2p(k), DOWN, 0.1) for k in [-6, -4, -2, 0, 1, 2]])
        self.play(Create(pl), FadeIn(xl), run_time=1.2)
        self.play(FadeIn(reg), FadeIn(reglab), run_time=1.0)
        c = self.say(None, "Riemann: cho s là số phức, s = σ + it", WHITE)
        self.wait(2.5)
        pole = VGroup(Circle(radius=0.16, color=ROSE, stroke_width=4), self.txt("cực s = 1", 22, ROSE))
        pole[0].move_to(pl.n2p(1)); pole[1].next_to(pole[0], UP + RIGHT, 0.05)
        self.play(Create(pole), run_time=0.7)
        big = Rectangle(width=pl.x_length, height=pl.y_length, stroke_width=0, fill_color=CYAN, fill_opacity=0.16).move_to(pl)
        c = self.say(c, "Thác triển giải tích: một cách mở rộng duy nhất ra cả mặt phẳng (trừ s = 1)", CYAN, 26)
        self.play(Transform(reg, big), run_time=3.5, rate_func=smooth)
        self.play(FadeOut(reglab), run_time=0.4)
        triv = VGroup(*[Dot(pl.n2p(-2 * k), radius=0.12, color=GOLD) for k in [1, 2, 3]])
        tl = VGroup(*[self.txt(f"ζ({-2 * k}) = 0", 22, GOLD).next_to(pl.n2p(-2 * k), UP, 0.25) for k in [1, 2, 3]])
        self.wait(1.0)
        for d, l in zip(triv, tl):
            self.play(FadeIn(d, scale=2), FadeIn(l), run_time=0.6)
        c = self.say(c, "Không điểm tầm thường: −2, −4, −6, …", GOLD)
        self.hold(until)
        self.clear_mid()

        # ============ 4. không điểm trên đường 1/2 ============
        until = self.beat("zeros")
        H0, H1 = -3.8, 5.0
        ty = lambda t: H0 + (H1 - H0) * t / TMAX
        X0 = -3.2
        strip = Rectangle(width=1.6, height=H1 - H0, stroke_width=0, fill_color=LAV, fill_opacity=0.18).move_to([X0, (H0 + H1) / 2, 0])
        sl = VGroup(Line([X0 - 0.8, H0, 0], [X0 - 0.8, H1, 0], color=GREY_B, stroke_width=2),
                    Line([X0 + 0.8, H0, 0], [X0 + 0.8, H1, 0], color=GREY_C, stroke_width=1.5))
        crit = DashedLine([X0, H0, 0], [X0, H1, 0], color=GOLD, stroke_width=3)
        lab01 = VGroup(self.txt("0", 22, GREY_B).move_to([X0 - 0.8, H0 - 0.3, 0]), self.txt("1/2", 22, GOLD).move_to([X0, H0 - 0.3, 0]),
                       self.txt("1", 22, GREY_B).move_to([X0 + 0.8, H0 - 0.3, 0]))
        tlabs = VGroup(*[self.txt(f"t={t}", 18, GREY_C).move_to([X0 - 1.35, ty(t), 0]) for t in [10, 20, 30, 40, 50]])
        self.play(FadeIn(strip), Create(sl), FadeIn(lab01), FadeIn(tlabs), run_time=1.0)
        c = self.say(None, "Dải tới hạn 0 < Re s < 1", LAV)
        self.wait(1.5)
        c = self.say(c, "RH: mọi không điểm không tầm thường có Re s = 1/2", GOLD)
        self.play(Create(crit), run_time=1.2)
        self.wait(1.2)
        # mặt phẳng giá trị ζ(1/2 + it)
        re_lo, re_hi = ZV.real.min(), ZV.real.max(); im_lo, im_hi = ZV.imag.min(), ZV.imag.max()
        sc = min(5.0 / (re_hi - re_lo + 0.4), 8.0 / (im_hi - im_lo + 0.4))
        C0 = np.array([1.55 - sc * (re_lo + re_hi) / 2, 0.6 - sc * (im_lo + im_hi) / 2, 0])
        z2p = lambda z: C0 + sc * np.array([z.real, z.imag, 0])
        axz = VGroup(Line(z2p(complex(re_lo - 0.2, 0)), z2p(complex(re_hi + 0.2, 0)), color=GREY_B, stroke_width=1.5),
                     Line(z2p(complex(0, im_lo - 0.2)), z2p(complex(0, im_hi + 0.2)), color=GREY_B, stroke_width=1.5))
        zlab = M("ζ(1/2 + it)", 28, CYAN).move_to(z2p(complex(re_hi, im_hi)) + np.array([-0.6, 0.35, 0]))
        o = Circle(radius=0.12, color=WHITE, stroke_width=2).move_to(z2p(0))
        self.play(Create(axz), FadeIn(zlab), Create(o), run_time=0.8)
        Tt = ValueTracker(0.0)

        def path():
            k = max(2, int(np.searchsorted(TS, Tt.get_value())))
            pts = [z2p(z) for z in ZV[:k]]
            return VMobject(stroke_color=CYAN, stroke_width=3).set_points_as_corners(pts)
        pth = always_redraw(path)
        mover = always_redraw(lambda: Dot([X0, ty(Tt.get_value()), 0], radius=0.09, color=CYAN))
        head = always_redraw(lambda: Dot(z2p(ZV[min(len(TS) - 1, int(np.searchsorted(TS, Tt.get_value())))]), radius=0.08, color=WHITE))
        self.add(pth, mover, head)
        c = self.say(c, "s chạy lên trên đường Re s = 1/2", CYAN)
        tprev = 0.0
        found = VGroup()
        for k, z in enumerate(ZEROS):
            rt = (z - tprev) * (0.42 if k < 3 else 0.17)
            self.play(Tt.animate.set_value(z), run_time=rt, rate_func=linear)
            d = Dot([X0, ty(z), 0], radius=0.1, color=GOLD)
            lz = self.txt(dec(z, 2), 20, GOLD).next_to(d, RIGHT, 0.15)
            found.add(d, lz)
            self.play(FadeIn(d, scale=2.5), FadeIn(lz), Flash(o, color=GOLD, line_length=0.18, flash_radius=0.25), run_time=0.45)
            if k == 2:
                c = self.say(c, "Mỗi lần đường cong qua gốc: một không điểm ζ(ρ) = 0", GOLD, 28)
            tprev = z
        self.play(Tt.animate.set_value(TMAX), run_time=0.6, rate_func=linear)
        self.hold(until)
        self.remove(pth, mover, head)
        self.clear_mid()

        # ============ 5. π(x), x/ln x, li(x) ============
        until = self.beat("primes")
        leg = VGroup(M("π(x): số số nguyên tố ≤ x", 28, WHITE), M("x / ln x", 28, ROSE), M("li(x) = ∫_{0}^{x} dt / ln t", 28, LIME))
        leg.arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([0, 4.55, 0])
        self.play(FadeIn(leg[0]), run_time=0.6)

        def plot(xm, ym, y0=0.0):
            a = Axes(x_range=[0, xm, xm / 4], y_range=[y0, ym, (ym - y0) / 4], x_length=7.5, y_length=5.6,
                     axis_config=dict(color=GREY_B, include_tip=False, stroke_width=2)).move_to([0.3, -0.05, 0])
            return a
        a1 = plot(100, 30)
        l1 = VGroup(self.txt("100", 20, GREY_B).next_to(a1.c2p(100, 0), DOWN, 0.12), self.txt("25", 20, GREY_B).next_to(a1.c2p(0, 25), LEFT, 0.1))
        xs = np.arange(2, 101)
        step = VMobject(stroke_color=WHITE, stroke_width=3)
        sp = [a1.c2p(2, 0)]
        for x in range(2, 101):
            sp += [a1.c2p(x, PI_CUM[x - 1]), a1.c2p(x, PI_CUM[x])]
        sp.append(a1.c2p(100, 25))
        step.set_points_as_corners(sp)
        xl1 = VMobject(stroke_color=ROSE, stroke_width=3).set_points_smoothly([a1.c2p(x, x / np.log(x)) for x in np.linspace(3, 100, 60)])
        li1 = VMobject(stroke_color=LIME, stroke_width=3).set_points_smoothly([a1.c2p(x, LI(x)) for x in np.linspace(2, 100, 60)])
        self.play(Create(a1), FadeIn(l1), run_time=0.8)
        self.play(Create(step), run_time=3.0, rate_func=linear)
        c = self.say(None, "π(100) = 25", WHITE)
        self.wait(0.6)
        self.play(FadeIn(leg[1]), Create(xl1), run_time=1.6)
        c = self.say(c, "Định lý số nguyên tố: π(x) ~ x / ln x", ROSE)
        self.wait(0.8)
        self.play(FadeIn(leg[2]), Create(li1), run_time=1.6)
        c = self.say(c, "li(x) bám sát hơn", LIME)
        self.wait(0.6)
        # phóng tới 10^6
        a2 = plot(XMAX, 80000)
        l2 = VGroup(self.txt("10⁶", 20, GREY_B).next_to(a2.c2p(XMAX, 0), DOWN, 0.12), self.txt("80.000", 20, GREY_B).next_to(a2.c2p(0, 80000), LEFT, 0.1))
        gx = np.linspace(2, XMAX, 400)
        st2 = VMobject(stroke_color=WHITE, stroke_width=3).set_points_as_corners([a2.c2p(x, PI_CUM[int(x)]) for x in gx])
        xl2 = VMobject(stroke_color=ROSE, stroke_width=3).set_points_as_corners([a2.c2p(x, x / np.log(x)) for x in gx[1:]])
        li2 = VMobject(stroke_color=LIME, stroke_width=3).set_points_as_corners([a2.c2p(x, LI(x)) for x in gx])
        self.play(FadeOut(VGroup(a1, l1, step, xl1, li1)), FadeIn(VGroup(a2, l2)), run_time=0.8)
        self.play(Create(st2), Create(xl2), Create(li2), run_time=3.0, rate_func=linear)
        tab = VGroup(VGroup(M("π(10^{6})", 28), self.txt("= 78.498", 30, WHITE)).arrange(RIGHT, buff=0.15),
                     VGroup(M("10^{6}/ln 10^{6}", 28, ROSE), self.txt("≈ 72.382", 30, ROSE)).arrange(RIGHT, buff=0.15),
                     VGroup(M("li(10^{6})", 28, LIME), self.txt("≈ 78.628", 30, LIME)).arrange(RIGHT, buff=0.15))
        tab.arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(a2.c2p(XMAX * 0.68, 22000))
        bgt = BackgroundRectangle(tab, color=BG, fill_opacity=0.85, buff=0.15)
        self.play(FadeIn(bgt), LaggedStart(*[FadeIn(t) for t in tab], lag_ratio=0.4), run_time=1.6)
        c = self.say(c, "RH ⇔ π(x) = li(x) + O(√x · ln x)", GOLD)
        self.wait(1.0)
        # sai số π(x) − li(x) và dải Schoenfeld
        self.play(FadeOut(VGroup(a2, l2, st2, xl2, li2, tab, bgt)), run_time=0.6)
        gx = np.linspace(3000, XMAX, 500)
        bnd = np.sqrt(gx) * np.log(gx) / (8 * np.pi)
        err = np.array([PI_CUM[int(x)] for x in gx]) - np.array([LI(x) for x in gx])
        assert np.all(np.abs(err) < bnd)
        a3 = Axes(x_range=[0, XMAX, XMAX / 4], y_range=[-600, 600, 300], x_length=7.5, y_length=5.0,
                  axis_config=dict(color=GREY_B, include_tip=False, stroke_width=2)).move_to([0.3, -0.3, 0])
        l3 = VGroup(*[self.txt(s, 20, GREY_B).next_to(a3.c2p(0, v), LEFT, 0.1) for s, v in [("600", 600), ("0", 0), ("−600", -600)]],
                    self.txt("10⁶", 20, GREY_B).next_to(a3.c2p(XMAX, -600), DOWN, 0.12))
        band = Polygon(*[a3.c2p(x, b) for x, b in zip(gx, bnd)], *[a3.c2p(x, -b) for x, b in zip(gx[::-1], bnd[::-1])],
                       stroke_width=1.5, stroke_color=GOLD, fill_color=GOLD, fill_opacity=0.18)
        ecur = VMobject(stroke_color=WHITE, stroke_width=2.5).set_points_as_corners([a3.c2p(x, e) for x, e in zip(gx, err)])
        el = M("π(x) − li(x)", 28, WHITE).move_to(a3.c2p(XMAX * 0.55, -420))
        bl = M("± √x · ln x / (8π)", 28, GOLD).move_to(a3.c2p(XMAX * 0.35, 520))
        self.play(Create(a3), FadeIn(l3), run_time=0.6)
        self.play(FadeIn(band), FadeIn(bl), run_time=0.8)
        self.play(Create(ecur), FadeIn(el), run_time=2.0, rate_func=linear)
        c = self.say(c, "Nếu RH đúng, sai số nằm trong dải vàng (Schoenfeld 1976)", GOLD, 26)
        self.hold(until)
        self.clear_mid()

        # ============ 6. 10^13 không điểm ============
        until = self.beat("numerics")
        line = DashedLine([0, -3.9, 0], [0, 5.2, 0], color=GOLD, stroke_width=3)
        rng = np.random.default_rng(7)
        zs = np.cumsum(rng.uniform(0.25, 0.75, 60)) - 3.9
        Sh = ValueTracker(0.0)

        def col():
            g = VGroup()
            off = Sh.get_value()
            for z in zs:
                y = (z - off) % 9.1 - 3.9
                g.add(Dot([0, y, 0], radius=0.07, color=GOLD).set_opacity(0.9))
            return g
        zd = always_redraw(col)
        Lg = ValueTracker(1.0)

        def cnt():
            v = 10 ** Lg.get_value()
            return VGroup(self.txt(fmt(v), 46, WHITE), self.txt("không điểm đã kiểm tra", 26, GREY_A)).arrange(DOWN, buff=0.15).move_to([0, -3.5, 0]).set_z_index(3)
        cn = always_redraw(cnt)
        cbg = Rectangle(width=9, height=1.6, stroke_width=0, fill_color=BG, fill_opacity=0.9).move_to([0, -3.5, 0]).set_z_index(2)
        self.play(Create(line), run_time=0.7)
        self.add(zd, cbg, cn)
        self.play(Sh.animate.set_value(60.0), Lg.animate.set_value(13.0), run_time=9.0, rate_func=lambda t: smooth(t))
        c = self.say(None, "Gourdon (2004): 10¹³ không điểm đầu tiên", GOLD, 30)
        cg = self.cap("đều nằm trên Re s = 1/2", GOLD, 30, y=-5.35)
        self.play(FadeIn(cg), run_time=0.5)
        self.wait(1.5)
        c2 = self.cap("Nhưng kiểm tra nhiều đến đâu cũng chưa phải là chứng minh", ROSE, 28, y=-5.95)
        self.play(FadeIn(c2), run_time=0.6)
        self.hold(until)
        self.remove(zd, cn)
        self.clear_mid()

        # ============ 7. Lean ============
        until = self.beat("lean")
        news = VGroup(self.txt("20/11/2026 · Levent Alpöge (Anthropic), cùng Claude", 28, GOLD),
                      self.txt("chứng minh RH bằng Lean", 28, WHITE)).arrange(DOWN, buff=0.12).move_to([0, 4.85, 0])
        for x in news:
            fit(x, 8.4)
        self.play(FadeIn(news, shift=DOWN * 0.2), run_time=0.8)
        panel = RoundedRectangle(width=8.4, height=6.4, corner_radius=0.25, stroke_color=GREY_C, stroke_width=2,
                                 fill_color="#121a30", fill_opacity=1).move_to([0, 0.55, 0])
        code = VGroup(self.txt("def RiemannHypothesis : Prop :=", 22, CYAN),
                      self.txt("  ∀ (s : ℂ) (_ : riemannZeta s = 0)", 22, WHITE),
                      self.txt("    (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1),", 22, WHITE),
                      self.txt("    s.re = 1 / 2", 22, GOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        fit(code, 7.8).move_to([0, 2.85, 0]).align_to(panel, LEFT).shift(RIGHT * 0.3)
        src = self.txt("Mathlib · RiemannZeta.lean", 18, GREY_B).next_to(code, DOWN, 0.15).align_to(code, LEFT)
        self.play(FadeIn(panel), run_time=0.4)
        self.play(AddTextLetterByLetter(code[0]), run_time=0.8)
        self.play(*[FadeIn(x, shift=RIGHT * 0.2) for x in code[1:]], FadeIn(src), run_time=1.0)
        self.wait(1.0)
        # các dòng mã trừu tượng chạy lên
        win_top, win_bot = 1.45, -2.4
        lr = np.random.default_rng(3)
        L = 70
        widths = lr.uniform(1.0, 7.0, L); indents = lr.integers(0, 4, L) * 0.35
        cols = lr.choice([CYAN, WHITE, LAV, LIME, GREY_B], L)
        S = ValueTracker(0.0)
        dy = 0.24

        def bars():
            g = VGroup()
            off = S.get_value()
            for i in range(L):
                y = win_top - ((i * dy - off) % (L * dy))
                if win_bot <= y <= win_top:
                    x0 = -3.85 + indents[i]
                    w = min(widths[i], 3.85 - x0)
                    g.add(Line([x0, y, 0], [x0 + w, y, 0], stroke_width=6, color=cols[i]).set_opacity(0.75))
            return g
        Nl = ValueTracker(0.0)
        bb = always_redraw(bars)
        cnt2 = always_redraw(lambda: VGroup(self.txt(fmt(Nl.get_value()), 44, WHITE), self.txt("dòng Lean", 26, GREY_A)).arrange(RIGHT, buff=0.25).move_to([0, -3.1, 0]))
        self.add(bb, cnt2)
        self.play(S.animate.set_value(140.0), Nl.animate.set_value(LEAN_LINES), run_time=7.0, rate_func=smooth)
        c = self.say(None, "175.187 tệp · 17.374.215 dòng · chỉ dùng 3 tiên đề chuẩn", WHITE, 26)
        # các bộ kiểm tra
        checks = VGroup(*[VGroup(self.txt("✓", 28, LIME), self.txt(n, 24, WHITE)).arrange(RIGHT, buff=0.15)
                          for n in ["Lean kernel", "nanoda", "con-leche", "con-ron", "comparator"]])
        checks.arrange_in_grid(rows=2, buff=(0.45, 0.2)).move_to([0, -4.0, 0])
        self.remove(cnt2)
        cnt_static = cnt2.copy(); self.add(cnt_static)
        self.play(cnt_static.animate.scale(0.75).move_to([0, -2.85, 0]), run_time=0.4)
        c = self.say(c, "Lean FRO / Mathlib và Andrew Sutherland (MIT): đề và chứng minh đều đúng", LIME, 24, y=-5.25)
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.15) for x in checks], lag_ratio=0.35), S.animate.set_value(200.0), run_time=3.0, rate_func=linear)
        self.wait(1.5)
        c = self.say(c, "Gồm cả GRH cho các hàm L Dirichlet", CYAN, 28, y=-5.25)
        self.play(S.animate.set_value(260.0), run_time=4.0, rate_func=linear)
        # bản rút gọn 25/11
        news2 = VGroup(self.txt("25/11/2026 · Luke Sernau: bản rút gọn", 28, GOLD),
                       self.txt("76.149 dòng mã (112.827 dòng)", 28, WHITE)).arrange(DOWN, buff=0.12).move_to([0, 4.85, 0])
        self.play(FadeOut(news), FadeIn(news2), FadeOut(checks), run_time=0.6)
        Nl.set_value(LEAN_CODE)
        cnt3 = always_redraw(lambda: VGroup(self.txt(fmt(Nl.get_value()), 44, GOLD), self.txt("dòng mã", 26, GREY_A)).arrange(RIGHT, buff=0.25).move_to([0, -3.1, 0]))
        self.remove(cnt_static); self.add(cnt3)
        self.play(Nl.animate.set_value(SHORT_CODE), S.animate.set_value(300.0), run_time=3.0,
                  rate_func=lambda t: 1 - (1 - t) ** 3)
        c = self.say(c, "Đã qua kiểm tra máy (lake comparator --paranoid)", LIME, 26, y=-5.25)
        self.play(S.animate.set_value(340.0), run_time=max(1.0, until - self.time - 0.2), rate_func=linear)
        self.hold(until)
        self.remove(bb, cnt3)
        self.clear_mid()

        # ============ 8. tóm tắt ============
        until = self.beat("outro")
        Ls = VGroup(M("ζ(s) = Σ 1/n^{s} = ∏_{p} 1/(1 − p^{−s})", 36, GOLD),
                    M("ζ(ρ) = 0,  0 < Re ρ < 1  ⇒  Re ρ = 1/2", 34, WHITE),
                    M("π(x) = li(x) + O(√x · ln x)", 34, LIME),
                    M("10^{13} không điểm đã kiểm tra (2004)", 30, GREY_A),
                    T("20/11/2026: Lean, 17 triệu dòng · 25/11: 76 nghìn dòng mã", 28, CYAN),
                    T("Riemann 1859 → máy kiểm chứng 2026", 32, ROSE)).arrange(DOWN, buff=0.55).move_to([0, 1.0, 0])
        for x in Ls:
            fit(x, 8.4)
        for x in Ls:
            self.play(FadeIn(x, shift=UP * 0.2), run_time=0.6)
            self.wait(1.4)
        c = self.say(None, "Việc tiếp theo: các nhà toán học đọc và hiểu chứng minh", WHITE, 28)
        self.hold(until)
        self.wait(1.0)
        os.makedirs(VO_DIR, exist_ok=True)
        json.dump(self.starts, open(os.path.join(VO_DIR, "starts_%s.json" % LANG), "w"))
