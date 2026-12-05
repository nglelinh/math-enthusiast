"""Minh hoạ: Cảnh quan zeta, các thung lũng không điểm (slug zeta-landscape-valleys), bài 01_02 Giả thuyết Riemann.
Render: REEL_LANG=vi manim -qh --frame_rate 30 zeta_landscape.py ZetaLandscape
Xem một khung: ZL_ONLY=flyover manim -s -qh zeta_landscape.py ZetaLandscape   (chỉ dựng một cảnh)
Lời đọc: zeta_landscape_vo.py; kịch bản kèm mốc thời gian: vo_scripts_zeta_landscape.py. Số liệu: zeta_landscape_math.py.

Phong cách bút phát sáng trên nền navy tối: mặt lưới |ζ(σ+it)| dựng từ số liệu thật (mpmath), camera quay quanh,
bay dọc đường tới hạn, biến hình sang |ξ| (thang log, chuẩn hoá theo hàng), cắt đôi theo Re s = 1/2,
công thức tường minh von Mangoldt cho ψ(x) với 1 → 200 không điểm, sai số π − li và x^β, các mốc kiểm tra
(Gourdon 2004; Platt & Trudgian 2021), tình trạng Lean / Clay đến 04/12/2026, câu đố. Chỉ Text Unicode, không LaTeX."""
from common import *
import common
from common_b import mkaxes
import json, os, re
import numpy as np
from fx_glow import glow_dot, comet_trail, spectral, smooth
import zeta_landscape_math as Z
import zeta_landscape_vo

BG = "#0b1020"
config.background_color = BG
FONT = common.FONT = "Arial"
SERIF = "Georgia"
GOLD, CYAN, ROSE, LIME, LAV, RED = "#ffc94d", "#4cc9f0", "#ff7eb6", "#80ed99", "#b8a1ff", "#ff5a5f"
WORDS_PS = 3.0
VO_DIR = Z.CACHE_DIR
KEYS = list(zeta_landscape_vo.VO)
NAMES = ["Số nguyên tố trông như ngẫu nhiên", "Euler: tổng bằng tích", "Trục thực và các không điểm tầm thường",
         "Cảnh quan |ζ(σ + it)|", "Bay dọc đường tới hạn", "Hàm ξ: đối xứng gương",
         "Không điểm thành sóng: ψ(x)", "Không điểm lệch thì sai số lớn", "Kiểm tra bằng máy tính",
         "Tình trạng đến 04/12/2026", "Câu đố"]
ONLY = os.environ.get("ZL_ONLY")
smooth_rate = rate_functions.smooth


def fmt(n):
    return f"{int(round(n)):,}".replace(",", ".")


def dec(x, k=2):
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


def background():
    h, w = 480, 270
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h * 0.45) / (h / 2)) ** 2)
    c0, c1 = np.array([22, 32, 64]), np.array([5, 7, 15])
    k = np.clip(r / 1.25, 0, 1)[..., None] ** 1.4
    img = (c0 * (1 - k) + c1 * k).astype(np.uint8)
    im = ImageMobject(np.dstack([img, np.full((h, w), 255, np.uint8)]))
    im.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
    im.stretch_to_fit_height(16).stretch_to_fit_width(9)
    return im


def glow_poly(color, width=2.4, halo=7.0, ho=0.16, op=0.95):
    """Đường phát sáng: quầng rộng mờ + lõi mảnh. Trả về VGroup(halo, core)."""
    g = VGroup(VMobject().set_stroke(color, halo, ho), VMobject().set_stroke(color, width, op))
    g.base_ops = [ho, op]
    return g


def set_poly(g, pts, color=None, width=None, op=None, ho=None):
    if len(pts) < 2:
        for m in g:
            m.set_stroke(opacity=0)
        g.hidden = True
        return
    if getattr(g, "hidden", False) and hasattr(g, "base_ops"):
        for m, o in zip(g, g.base_ops):
            m.set_stroke(opacity=o)
        g.hidden = False
    for j, m in enumerate(g):
        m.set_points_as_corners(pts)
    if color is not None:
        g[0].set_stroke(color=color); g[1].set_stroke(color=color)
    if width is not None:
        g[1].set_stroke(width=width); g[0].set_stroke(width=width * 2.9)
    if op is not None:
        g[1].set_stroke(opacity=op)
    if ho is not None:
        g[0].set_stroke(opacity=ho)


# ---------------------------------------------------------------- mặt lưới 3D (tự chiếu bằng numpy)
class Terrain(VGroup):
    SX, SY, SZ, W = 3.3, 0.34, 2.3, 16.0

    def __init__(self, cam, **kw):
        super().__init__(**kw)
        self.cam = cam          # dict các ValueTracker: az, el, tc, morph, cut, reveal, zoom, cy, glow
        self.sig_idx = list(range(0, len(Z.SIG), 2))            # σ mỗi 0,1
        self.slines = [glow_poly(spectral((Z.SIG[i] + 0.5) / 2.0), 1.6, 5.0, 0.10, 0.62) for i in self.sig_idx]
        self.nt = 34
        self.tlines = [glow_poly(LAV, 1.0, 3.0, 0.05, 0.30) for _ in range(self.nt)]
        self.crit = glow_poly(GOLD, 3.4, 11.0, 0.22, 1.0)
        self.add(*self.tlines, *self.slines, self.crit)
        self.labs = VGroup(Text("σ = 0", font=FONT, font_size=18, color=DIM),
                           Text("σ = 1", font=FONT, font_size=18, color=DIM),
                           Text("t", font=FONT, font_size=22, color=GOLD))
        self.add(self.labs)
        self.add_updater(lambda m: m.refresh())
        self.refresh()

    def v(self, k):
        return self.cam[k].get_value()

    def height(self, i_rows, cols_t):
        """chiều cao tại các hàng σ (chỉ số) và các t (mảng), nội suy theo t; trộn ζ ↔ ξ theo morph."""
        m = self.v("morph")
        out = []
        for i in i_rows:
            hz = np.interp(cols_t, Z.TG, Z.HZ[i])
            if m > 1e-4:
                hx = np.interp(cols_t, Z.TG, Z.HX[i])
                hz = (1 - m) * hz + m * hx
            out.append(hz)
        return np.array(out)

    def proj(self, sig, t, h):
        sig, t, h = np.broadcast_arrays(np.asarray(sig, float), np.asarray(t, float), np.asarray(h, float))
        X = (sig - 0.5) * self.SX
        Y = (t - self.v("tc")) * self.SY
        Zh = h * self.SZ
        a, e = np.radians(self.v("az")), np.radians(self.v("el"))
        x1 = X * np.cos(a) - Y * np.sin(a)
        y1 = X * np.sin(a) + Y * np.cos(a)
        sy = Zh * np.cos(e) + y1 * np.sin(e)
        depth = y1 * np.cos(e) - Zh * np.sin(e)
        f = 16.0 / (16.0 + depth)
        z = self.v("zoom")
        return np.stack([x1 * f * z, sy * f * z + self.v("cy"), np.zeros_like(x1)], axis=-1)

    def window(self):
        tc = self.v("tc")
        t0 = max(0.0, tc - self.W / 2); t1 = min(45.0, tc + self.W / 2)
        t1 = t0 + (t1 - t0) * self.v("reveal")
        return t0, t1

    def refresh(self):
        t0, t1 = self.window()
        cut = self.v("cut"); g = self.v("glow")
        ts = np.arange(t0, t1 + 1e-9, 0.1) if t1 > t0 + 0.1 else np.array([t0, t0 + 1e-3])
        H = self.height(self.sig_idx, ts)
        for k, (i, ln) in enumerate(zip(self.sig_idx, self.slines)):
            s = Z.SIG[i]
            if s > cut + 1e-6 or abs(s - 0.5) < 1e-6:
                set_poly(ln, []); continue
            set_poly(ln, self.proj(s, ts, H[k]), op=0.62 * g, ho=0.10 * g)
        Hc = self.height([Z.I_HALF], ts)[0]
        set_poly(self.crit, self.proj(0.5, ts, Hc), op=1.0 * g, ho=0.22 * g)
        base = np.ceil(t0 / 0.5) * 0.5
        sig_cols = [i for i in range(len(Z.SIG)) if Z.SIG[i] <= cut + 1e-6]
        for k, ln in enumerate(self.tlines):
            tt = base + 0.5 * k
            if tt > t1 or len(sig_cols) < 2:
                set_poly(ln, []); continue
            hh = self.height(sig_cols, np.array([tt]))[:, 0]
            set_poly(ln, self.proj(Z.SIG[sig_cols], tt, hh), op=0.30 * g, ho=0.05 * g)
        l0, l1, lt = self.labs
        l0.move_to(self.proj(0.0, t0, -0.12).reshape(3)).set_opacity(g)
        l1.move_to(self.proj(1.0, t0, -0.12).reshape(3)).set_opacity(g if cut >= 1.0 else 0)
        lt.move_to(self.proj(0.5, t1, 1.1).reshape(3)).set_opacity(g)

    def point(self, sig, t):
        i = int(np.argmin(abs(Z.SIG - sig)))
        h = self.height([i], np.array([t]))[0, 0]
        return self.proj(sig, t, h).reshape(3)


class ZetaLandscape(Scene):
    def setup(self):
        self.durs = {}
        p = os.path.join(VO_DIR, "durations.json")
        if LANG == "vi" and os.path.exists(p):
            self.durs = json.load(open(p))
        self.starts = {}
        self.memo = {}

    # ------------------------------------------------ khung cố định
    def beat(self, key):
        self.starts[key] = float(self.time)
        d = self.durs.get(key) or len(zeta_landscape_vo.VO[key].split()) / WORDS_PS
        i = KEYS.index(key)
        hd = fit(T(NAMES[i], 30, CYAN), 8.3).move_to([0, 6.05, 0])
        dots = VGroup(*[Dot(radius=0.06 if j != i else 0.1, color=GOLD if j == i else GREY_D) for j in range(len(KEYS))])
        dots.arrange(RIGHT, buff=0.3).move_to([0, -6.95, 0])
        anims = [FadeIn(hd, shift=DOWN * 0.15)]
        if self.hd is not None:
            anims.append(FadeOut(self.hd))
        anims.append(Transform(self.dots, dots) if self.dots is not None else FadeIn(dots))
        self.play(*anims, run_time=0.5)
        if self.dots is None:
            self.dots = dots
        self.hd = hd
        return self.time + d + 0.6 - 0.5

    def hold(self, until):
        if until > self.time + 1e-3:
            self.wait(until - self.time)

    def cap(self, s, color=WHITE, size=29, y=-4.75):
        return fit(T(s, size, color), 7.9).move_to([0, y, 0])

    def say(self, s, color=WHITE, size=29, y=-4.75, rt=0.45):
        new = self.cap(s, color, size, y)
        old = getattr(self, "c", None)
        if old is None:
            self.play(FadeIn(new), run_time=rt)
        else:
            self.play(FadeOut(old), FadeIn(new), run_time=rt)
        self.c = new
        return new

    def txt(self, s, size, color, font=None):
        k = (s, size, color, font)
        if k in self.memo:
            return self.memo[k].copy()
        m = Text(s, font=font or FONT, font_size=size, color=color)
        if len(self.memo) < 300:
            self.memo[k] = m
            return m.copy()
        return m

    def clear_mid(self, *keep):
        keep = set(keep) | {self.hd, self.dots, self.title, self.bg}
        mobs = [m for m in self.mobjects if m not in keep]
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=0.6)
        for m in mobs:
            m.clear_updaters()
            self.remove(m)
        self.c = None

    def run(self, tr, to, dur, rf=linear):
        self.play(tr.animate.set_value(to), run_time=max(dur, 0.1), rate_func=rf)

    def left(self, until, n=1):
        return max((until - self.time) / n, 0.3)

    # ------------------------------------------------ cảnh
    def construct(self):
        self.hd = None; self.dots = None; self.c = None; self.ter = None
        self.bg = background(); self.add(self.bg)
        self.title = fit(Text("Cảnh quan zeta: thung lũng không điểm", font=SERIF, font_size=40, color=GOLD), 8.4).move_to([0, 6.8, 0])
        self.add(self.title)
        for k in KEYS:
            if ONLY and k != ONLY:
                continue
            getattr(self, "s_" + k)()
        if not ONLY:
            self.wait(1.0)
            os.makedirs(VO_DIR, exist_ok=True)
            json.dump(self.starts, open(os.path.join(VO_DIR, "starts_%s.json" % LANG), "w"), indent=1)

    # 1 ------------------------------------------------------------
    def s_hook(self):
        until = self.beat("hook")
        x0, x1, N = -3.9, 3.9, 60
        X = lambda n: x0 + (x1 - x0) * n / N
        axis = Line([x0, 1.6, 0], [x1, 1.6, 0], stroke_width=2, color=DIM)
        ticks = VGroup(*[T(str(n), 18, DIM).move_to([X(n), 1.25, 0]) for n in (0, 10, 20, 30, 40, 50, 60)])
        self.play(Create(axis), FadeIn(ticks), run_time=0.8)
        t = ValueTracker(0.0)
        dur = self.left(until) * 0.62
        pen = glow_dot(color=GOLD).move_to([X(0), 1.6, 0])
        pen.add_updater(lambda m: m.move_to([X(t.get_value()), 1.6, 0]))
        trail = comet_trail(lambda v: np.array([X(v), 1.6, 0]), t, GOLD, length=5.0, n=14, width=(6, 0.4))
        lit = VGroup()
        bars = VGroup()
        P = Z.PRIMES60
        gaps = [b - a for a, b in zip(P, P[1:])]
        done = set()

        def upd(m):
            v = t.get_value()
            for k, p in enumerate(P):
                if p <= v and p not in done:
                    done.add(p)
                    lit.add(glow_dot([X(p), 1.6, 0], spectral(k / len(P)), radius=0.045, halo=0.2))
                    lab = T(str(p), 20, spectral(k / len(P))).move_to([X(p), 2.05 + 0.32 * (k % 2), 0])
                    lit.add(lab)
                    if k > 0:
                        g = gaps[k - 1]
                        b = Rectangle(width=(x1 - x0) / N * 0.8, height=0.22 * g, stroke_width=0,
                                      fill_color=spectral(k / len(P)), fill_opacity=0.75)
                        b.move_to([(X(P[k - 1]) + X(p)) / 2, -1.2 + 0.11 * g, 0])
                        bars.add(b)
        holder = Mobject(); holder.add_updater(upd)
        glab = T("khoảng cách giữa hai số nguyên tố liên tiếp", 22, DIM).move_to([0, -1.6, 0])
        self.add(lit, bars, holder, trail, pen)
        self.say("2, 3, 5, 7, 11, 13, …", GOLD)
        self.play(FadeIn(glab), t.animate.set_value(N), run_time=dur, rate_func=linear)
        holder.clear_updaters(); trail.clear_updaters(); self.remove(trail)
        self.say("Khoảng cách lúc gần, lúc xa: có quy luật không?", WHITE)
        self.play(*[Indicate(b, scale_factor=1.15, color=WHITE) for b in bars[::3]], run_time=1.2)
        self.say("Riemann: nhịp điệu nằm trong một mặt cong trơn", CYAN)
        self.hold(until)
        self.clear_mid()

    # 2 ------------------------------------------------------------
    def s_euler(self):
        until = self.beat("euler")
        ax, lab = mkaxes([0, 30, 5], [1, 1.75, 0.25], 7.4, 5.2, [0.2, 1.6, 0], xt=(0, 10, 20, 30),
                         yt=[(1, "1"), (1.25, "1,25"), (1.5, "1,5"), (1.75, "1,75")])
        tgt = DashedLine(ax.c2p(0, Z.PI2_6), ax.c2p(30, Z.PI2_6), color=GOLD, stroke_width=2.5)
        tl = T("π²/6 ≈ 1,6449", 24, GOLD).next_to(ax.c2p(30, Z.PI2_6), UP, buff=0.12).shift(LEFT * 1.0)
        self.play(Create(ax), FadeIn(lab), run_time=0.8)
        self.play(Create(tgt), FadeIn(tl), run_time=0.6)
        n = ValueTracker(1.0)
        ptsS = [ax.c2p(k + 1, v) for k, v in enumerate(Z.PSUM)]
        ptsP = []
        for k, v in enumerate(Z.PPROD):
            if k:
                ptsP.append(ax.c2p(k + 1, Z.PPROD[k - 1]))
            ptsP.append(ax.c2p(k + 1, v))

        def partial(pts, step):
            def f():
                v = n.get_value()
                if step:
                    m = [p for p in pts if ax.p2c(p)[0] <= v + 1e-6]
                else:
                    m = pts[:max(int(v), 1)]
                return m
            return f
        fS, fP = partial(ptsS, False), partial(ptsP, True)
        lS, lP = glow_poly(CYAN, 2.6), glow_poly(ROSE, 2.6)
        lS.add_updater(lambda g: set_poly(g, fS())); lP.add_updater(lambda g: set_poly(g, fP()))
        dS = glow_dot(color=CYAN); dP = glow_dot(color=ROSE)
        dS.add_updater(lambda m: m.move_to(fS()[-1])); dP.add_updater(lambda m: m.move_to(fP()[-1]))
        rd = always_redraw(lambda: VGroup(
            self.txt("Σ 1/n²  =  " + dec(Z.PSUM[max(int(n.get_value()), 1) - 1], 4), 28, CYAN),
            self.txt("∏ 1/(1 − p⁻²)  =  " + dec(Z.PPROD[max(int(n.get_value()), 1) - 1], 4), 28, ROSE),
            self.txt("n ≤ " + str(int(n.get_value())), 24, DIM)).arrange(DOWN, buff=0.2).move_to([0, -2.6, 0]))
        self.add(lS, lP, dS, dP, rd)
        self.say("Xanh: cộng trên mọi số nguyên · Hồng: nhân trên số nguyên tố", WHITE, 25)
        self.run(n, 30, self.left(until) * 0.6, rf=lambda x: x ** 0.8)
        for m in (lS, lP, dS, dP):
            m.clear_updaters()
        self.remove(rd); self.add(rd.copy().clear_updaters())
        f = fit(M("ζ(s) = Σ 1/n^{s} = ∏_{p} 1/(1 − p^{−s}),   Re s > 1", 34, GOLD), 8.2).move_to([0, 4.7, 0])
        self.play(FadeIn(f, shift=DOWN * 0.2), run_time=0.6)
        self.say("Đẳng thức tổng = tích chỉ đúng khi Re s > 1", GOLD)
        self.hold(until)
        self.clear_mid()

    # 3 ------------------------------------------------------------
    def s_continuation(self):
        until = self.beat("continuation")
        sq = lambda y: np.arcsinh(30 * y) / np.arcsinh(30)
        ax = Axes(x_range=[-10, 6, 2], y_range=[-1.6, 1.6, 0.8], x_length=8.0, y_length=6.0, tips=False,
                  axis_config={"color": DIM, "stroke_width": 2.5, "tick_size": 0.05}).move_to([0, 1.2, 0])
        xl = VGroup(*[T(str(v), 18, DIM).next_to(ax.c2p(v, 0), DOWN, buff=0.12) for v in (-8, -6, -4, -2, 2, 4, 6)])
        note = T("trục dọc co giãn: asinh(30·ζ)", 20, DIM).move_to([2.2, 4.5, 0])
        pole = DashedLine(ax.c2p(1, -1.6), ax.c2p(1, 1.6), color=RED, stroke_width=2)
        self.play(Create(ax), FadeIn(xl), FadeIn(note), run_time=0.8)
        XR, ZRs = Z.XR, sq(np.clip(Z.ZR, -60, 60))
        right = [ax.c2p(x, y) for x, y in zip(XR, ZRs) if x > 1][::-1]
        leftp = [ax.c2p(x, y) for x, y in zip(XR, ZRs) if x < 1][::-1]
        u = ValueTracker(0.0)
        L1, L2 = glow_poly(CYAN, 2.8), glow_poly(LIME, 2.8)
        L1.add_updater(lambda g: set_poly(g, right[:max(2, int(min(u.get_value(), 1) * len(right)))]))
        L2.add_updater(lambda g: set_poly(g, leftp[:max(2, int(np.clip(u.get_value() - 1, 0, 1) * len(leftp)))] if u.get_value() > 1 else []))
        pen = glow_dot(color=WHITE)
        pen.add_updater(lambda m: m.move_to(right[min(int(min(u.get_value(), 1) * len(right)), len(right) - 1)] if u.get_value() <= 1
                                            else leftp[min(int((u.get_value() - 1) * len(leftp)), len(leftp) - 1)]))
        self.add(L1, L2, pen)
        D = self.left(until)
        self.say("x lớn: ζ(x) → 1 · x → 1: vọt lên vô cùng", CYAN)
        self.run(u, 1.0, D * 0.2)
        self.play(Create(pole), FadeIn(T("cực s = 1", 22, RED).next_to(ax.c2p(1, 1.5), RIGHT, buff=0.1)), run_time=0.6)
        self.say("Thác triển giải tích: giá trị bên trái x = 1", LIME)
        zs = [-2, -4, -6, -8]
        seg = (D * 0.4) / 5
        rings = VGroup()
        for k, zx in enumerate(zs):
            target = 1 + np.searchsorted(-XR[XR < 1][::-1], -zx) / len(leftp)
            self.run(u, target, seg)
            p = ax.c2p(zx, 0)
            self.play(Flash(p, color=GOLD, line_length=0.25, num_lines=12, flash_radius=0.3, run_time=0.5))
            rings.add(glow_dot(p, GOLD, radius=0.05, halo=0.22))
            self.add(rings)
            if k == 0:
                self.say("ζ(−2) = ζ(−4) = ζ(−6) = … = 0: không điểm tầm thường", GOLD, 26)
        self.run(u, 2.0, seg)
        for m in (L1, L2, pen):
            m.clear_updaters()
        strip = Rectangle(width=ax.c2p(1, 0)[0] - ax.c2p(0, 0)[0], height=6.0, stroke_width=0,
                          fill_color=GOLD, fill_opacity=0.14).move_to([(ax.c2p(0, 0)[0] + ax.c2p(1, 0)[0]) / 2, 1.2, 0])
        self.play(FadeIn(strip), run_time=0.6)
        self.say("Không điểm khác nằm ngoài trục thực, trong dải 0 < Re s < 1", WHITE, 26)
        self.hold(until)
        self.clear_mid()

    # ---------------------------------------------- 3D helpers
    def make_terrain(self, **init):
        vals = dict(az=-28.0, el=58.0, tc=8.0, morph=0.0, cut=1.5, reveal=1.0, zoom=1.0, cy=0.6, glow=1.0)
        vals.update(init)
        self.cam = {k: ValueTracker(v) for k, v in vals.items()}
        self.ter = Terrain(self.cam)
        return self.ter

    def cam_to(self, dur, rf=smooth_rate, **targets):
        self.play(*[self.cam[k].animate.set_value(v) for k, v in targets.items()], run_time=max(dur, 0.1),
                  rate_func=rf)

    # 4 ------------------------------------------------------------
    def s_landscape(self):
        until = self.beat("landscape")
        ter = self.make_terrain(reveal=0.0, az=-35.0, el=62.0)
        self.add(ter)
        D = self.left(until)
        hud = always_redraw(lambda: self.txt("t từ %s đến %s" % (dec(ter.window()[0], 1), dec(ter.window()[1], 1)), 22, DIM).move_to([0, -3.7, 0]))
        self.add(hud)
        self.say("Chiều cao = |ζ(σ + it)| (cắt ở 3,5)", WHITE)
        self.cam_to(D * 0.3, rf=linear, reveal=1.0, az=-20.0)
        legend = VGroup(*[Dot(radius=0.07, color=spectral(x)) for x in np.linspace(0, 1, 7)]).arrange(RIGHT, buff=0.12)
        lg = VGroup(T("σ = −0,5", 20, DIM), legend, T("σ = 1,5", 20, DIM)).arrange(RIGHT, buff=0.2).move_to([0, 4.85, 0])
        self.play(FadeIn(lg), run_time=0.5)
        self.say("Mỗi màu là một giá trị σ, chạy dọc theo t", WHITE)
        self.cam_to(D * 0.22, az=-5.0, el=55.0)
        self.say("Đường vàng: σ = 1/2, đường tới hạn", GOLD)
        self.cam_to(D * 0.2, az=10.0, el=50.0)
        pp = self.ter.point(1.0, 0.0)
        pl = T("cực s = 1", 22, RED).move_to(pp + np.array([0.9, 0.3, 0]))
        self.play(Flash(pp, color=RED, flash_radius=0.4), FadeIn(pl), run_time=0.7)
        self.say("Cột cao ở σ = 1, t = 0: chính là cực", RED)
        self.cam_to(max(until - self.time, 0.3), rf=linear, az=18.0)
        self.remove(hud, pl)
        self.lg = lg

    # 5 ------------------------------------------------------------
    def ensure_terrain(self, **kw):
        if getattr(self, "ter", None) is None:
            self.add(self.make_terrain(**kw)); self.lg = VGroup()

    def s_flyover(self):
        until = self.beat("flyover")
        self.ensure_terrain(az=18.0, el=50.0)
        ter, cam = self.ter, self.cam
        D = self.left(until)
        T0, T1 = 0.5, 44.5
        fly = D - 2.0
        pen_t = ValueTracker(T0)
        self.cam_to(1.2, az=0.0, el=48.0, tc=8.0, zoom=1.08)
        pen = glow_dot(color=GOLD, radius=0.05, halo=0.25)
        pen.add_updater(lambda m: m.move_to(ter.point(0.5, pen_t.get_value())))
        tr = comet_trail(lambda s: ter.point(0.5, s), pen_t, GOLD, length=2.5, n=16, width=(6, 0.4), t_min=T0)
        # biểu đồ |ζ(1/2+it)| phía dưới
        ax = Axes(x_range=[0, 45, 5], y_range=[0, 3, 1], x_length=7.6, y_length=1.25, tips=False,
                  axis_config={"color": DIM, "stroke_width": 2, "tick_size": 0.04}).move_to([0, -3.35, 0])
        axl = T("|ζ(1/2 + it)|", 20, GOLD).next_to(ax, UP, buff=0.05).align_to(ax, LEFT)
        pts = [ax.c2p(t, min(v, 3)) for t, v in zip(Z.TL, Z.CRIT)]
        mini = glow_poly(GOLD, 2.0)
        mini.add_updater(lambda g: set_poly(g, pts[:max(2, int(pen_t.get_value() / 0.02))]))
        hud = always_redraw(lambda: self.txt("σ = 0,500    t = " + dec(pen_t.get_value(), 2) + "    không điểm: "
                                             + str(sum(1 for g in Z.ZEROS45 if g <= pen_t.get_value())), 19, CYAN)
                             .align_to(ax, RIGHT).set_y(axl.get_y()))
        cam["tc"].add_updater(lambda m: m.set_value(min(max(pen_t.get_value() + 5.5, 8.0), 37.0)))
        self.add(tr, pen, ax, axl, mini, hud)
        marks = VGroup()
        zl = VGroup()

        def zupd(m):
            for g in Z.ZEROS45:
                if g <= pen_t.get_value() and g not in self._seen:
                    self._seen.add(g)
                    marks.add(glow_dot(ax.c2p(g, 0), ROSE, radius=0.04, halo=0.16))
                    zl.add(T(dec(g, 2), 16, ROSE).next_to(ax.c2p(g, 0), DOWN, buff=0.06))
                    ring = Circle(radius=0.08, color=ROSE, stroke_width=4)
                    ring.g = g
                    ring.t0 = self.time
                    self._rings.add(ring)
            for r in list(self._rings):
                age = self.time - r.t0
                if age > 1.2:
                    self._rings.remove(r); continue
                r.become(Circle(radius=0.08 + 0.55 * age, color=ROSE, stroke_width=5 * (1 - age / 1.2))
                         .set_stroke(opacity=1 - age / 1.2).move_to(ter.point(0.5, r.g)))
        self._seen = set(); self._rings = VGroup()
        zh = Mobject(); zh.add_updater(zupd)
        self.add(marks, zl, self._rings, zh)
        self.say("Bút vàng đi trên σ = 1/2", GOLD)
        g = Z.ZEROS45
        segs = [(g[0] + 0.4, "t = 14,13: chạm đáy, không điểm đầu tiên", ROSE),
                (g[2] + 0.4, "21,02 · 25,01: mỗi hố nằm trên đường vàng", ROSE),
                (g[4] + 0.4, "30,42 · 32,94 · …", ROSE),
                (T1, "Biểu đồ dưới: độ cao trên đường vàng chạm 0", GOLD)]
        rate = (T1 - T0) / fly
        for tt, s, col in segs:
            self.run(pen_t, tt, (tt - pen_t.get_value()) / rate)
            self.say(s, col, 26, rt=0.3)
        cam["tc"].clear_updaters()
        zh.clear_updaters()
        self.remove(self._rings)
        self.hold(until - 0.6)
        self.play(FadeOut(VGroup(tr, pen, ax, axl, mini, hud, marks, zl)), run_time=0.6)
        for m in (tr, pen, mini, hud):
            m.clear_updaters()
        self.remove(tr, pen, mini, hud)

    # 6 ------------------------------------------------------------
    def s_xi(self):
        until = self.beat("xi")
        self.ensure_terrain(az=0.0, el=48.0, tc=37.0, zoom=1.08)
        ter, cam = self.ter, self.cam
        D = self.left(until)
        self.cam_to(D * 0.14, tc=20.0, az=0.0, el=30.0, zoom=1.05, cy=0.2)
        self.say("|ζ|: bên trái (σ < 1/2) cao hơn bên phải", WHITE)
        self.cam_to(D * 0.12, rf=there_and_back, az=-8.0)
        fz = fit(M("ξ(s) = ½ s(s − 1) π^{−s/2} Γ(s/2) ζ(s)", 32, CYAN), 8.2).move_to([0, 4.85, 0])
        self.play(FadeOut(self.lg), FadeIn(fz, shift=DOWN * 0.2), run_time=0.6)
        self.say("Nhân với thừa số Gamma: hàm ξ", CYAN)
        self.cam_to(D * 0.16, morph=1.0)
        f2 = fit(M("ξ(s) = ξ(1 − s)", 36, GOLD), 8.0).move_to([0, 4.85, 0])
        self.play(ReplacementTransform(fz, f2), run_time=0.5)
        mirror = always_redraw(lambda: DashedLine(ter.point(0.5, 20.0 - 7.8) + UP * 1.2, ter.point(0.5, 20.0 + 7.8) + UP * 1.2,
                                                  color=WHITE, stroke_width=2, dash_length=0.12).set_opacity(0.6))
        self.add(mirror)
        self.say("Thang log, chuẩn hoá từng hàng t: đối xứng gương qua σ = 1/2", GOLD, 24)
        self.cam_to(D * 0.12, rf=there_and_back, az=6.0)
        # cặp ρ, 1 − ρ (minh hoạ giả định)
        a, b = ter.point(0.9, 25.01), ter.point(0.1, 25.01)
        da, db = glow_dot(a, RED, radius=0.05), glow_dot(b, RED, radius=0.05)
        la = T("ρ (giả sử)", 20, RED).next_to(da, UP, buff=0.12)
        lb = T("1 − ρ", 20, RED).next_to(db, UP, buff=0.12)
        self.play(FadeIn(da), FadeIn(la), run_time=0.5)
        self.play(TransformFromCopy(da, db), FadeIn(lb), run_time=0.8)
        self.say("Đối xứng s ↔ 1 − s: không điểm đi theo cặp ρ, 1 − ρ", WHITE, 26)
        self.wait(max(D * 0.08, 0.5))
        self.play(FadeOut(VGroup(da, db, la, lb)), run_time=0.4)
        self.remove(mirror)
        self.say("Cắt đôi theo σ = 1/2: các miệng hố chạm sàn", ROSE)
        self.cam_to(max(until - self.time - 0.7, 0.5), cut=0.5, az=-62.0, el=22.0, zoom=1.1)
        self.play(FadeOut(f2), FadeOut(ter), run_time=0.6)
        ter.clear_updaters(); self.remove(ter)
        self.c = self.c

    # 7 ------------------------------------------------------------
    def s_waves(self):
        until = self.beat("waves")
        self.clear_mid()
        D = self.left(until)
        ax, lab = mkaxes([0, 40, 10], [0, 45, 15], 7.6, 6.2, [0.15, 1.2, 0], xt=(0, 10, 20, 30, 40),
                         yt=[(0, "0"), (15, "15"), (30, "30"), (45, "45")])
        self.play(Create(ax), FadeIn(lab), run_time=0.7)
        # bậc thang ψ(x)
        st = []
        X = Z.XPSI
        for k in range(len(X)):
            if k and Z.PSI[k] != Z.PSI[k - 1]:
                st.append(ax.c2p(X[k], Z.PSI[k - 1]))
            st.append(ax.c2p(X[k], Z.PSI[k]))
        stair = glow_poly(GOLD, 2.6)
        u = ValueTracker(0.0)
        stair.add_updater(lambda g: set_poly(g, st[:max(2, int(u.get_value() * len(st)))]))
        self.add(stair)
        f1 = fit(M("ψ(x) = Σ_{p^{k} ≤ x} ln p", 34, GOLD), 8).move_to([0, 4.85, 0])
        self.play(FadeIn(f1), run_time=0.5)
        self.say("ψ(x): nhảy ln p tại mỗi lũy thừa của số nguyên tố p", GOLD, 26)
        self.run(u, 1.0, D * 0.12)
        stair.clear_updaters()
        f2 = fit(M("ψ(x) = x − Σ_{ρ} x^{ρ}/ρ − ln 2π − ½ ln(1 − x^{−2})", 30, CYAN), 8.3).move_to([0, 4.85, 0])
        self.play(ReplacementTransform(f1, f2), run_time=0.6)
        self.say("von Mangoldt (1895): công thức tường minh, đúng chính xác", CYAN, 26)
        self.wait(D * 0.06)
        wave = glow_poly(CYAN, 2.4)
        set_poly(wave, [ax.c2p(x, y) for x, y in zip(X, np.clip(Z.PSIN[1], -1, 45))])
        cnt = T("1 không điểm (cặp ρ, ρ̄)", 26, CYAN).move_to([0, -2.9, 0])
        self.play(Create(wave), FadeIn(cnt), run_time=1.2)
        self.say("Một không điểm: một con sóng quanh đường y = x", WHITE, 26)
        self.wait(D * 0.05)
        for nz, msg in [(3, None), (10, "10 không điểm: bắt đầu thấy bậc"), (30, None), (100, None),
                        (200, "200 không điểm: bám sát cầu thang")]:
            w2 = glow_poly(CYAN, 2.4)
            set_poly(w2, [ax.c2p(x, y) for x, y in zip(X, np.clip(Z.PSIN[nz], -1, 45))])
            c2 = T("%d không điểm" % nz, 26, CYAN).move_to([0, -2.9, 0])
            self.play(Transform(wave, w2), Transform(cnt, c2), run_time=1.0)
            if msg:
                self.say(msg, WHITE, 26)
            self.wait(D * 0.045)
        f3 = fit(M("π(x) ≈ Li(x) − Σ_{ρ} Li(x^{ρ})   (chỉ là dạng viết gọn)", 28, LAV), 8.3).move_to([0, -3.7, 0])
        f4 = fit(T("Đẳng thức của Riemann là cho J(x); π(x) lấy lại bằng nghịch đảo Möbius", 22, DIM), 8.3).move_to([0, -4.15, 0])
        self.play(FadeIn(f3), run_time=0.5)
        self.say("Riemann: công thức tương tự cho J(x)", LAV)
        self.play(FadeIn(f4), run_time=0.5)
        self.hold(until)
        self.clear_mid()

    # 8 ------------------------------------------------------------
    def s_error(self):
        until = self.beat("error")
        D = self.left(until)
        f = fit(M("x^{ρ} = x^{β} · e^{iγ ln x},   biên độ x^{β}", 32, GOLD), 8.2).move_to([0, 4.85, 0])
        self.play(FadeIn(f), run_time=0.5)
        # mini dải tới hạn có không điểm kéo được
        strip = Rectangle(width=1.6, height=2.0, stroke_color=DIM, stroke_width=2, fill_color=GOLD, fill_opacity=0.08).move_to([-3.0, 2.6, 0])
        cl = DashedLine(strip.get_top(), strip.get_bottom(), color=GOLD, stroke_width=2)
        beta = ValueTracker(0.5)
        bx = lambda b: strip.get_left()[0] + 1.6 * b
        zd = glow_dot(color=ROSE, radius=0.05); zd.add_updater(lambda m: m.move_to([bx(beta.get_value()), 3.0, 0]))
        zm = glow_dot(color=ROSE, radius=0.05); zm.add_updater(lambda m: m.move_to([bx(1 - beta.get_value()), 3.0, 0]))
        bl = always_redraw(lambda: self.txt("β = " + dec(beta.get_value(), 2), 24, ROSE).next_to(strip, DOWN, buff=0.12))
        sl = T("0       1/2      1", 16, DIM).next_to(strip, UP, buff=0.06)
        # sai số thật π − li tới 10^6 và dải Schoenfeld
        lx = np.log10(Z.XE)
        ax1 = Axes(x_range=[3.4, 6, 1], y_range=[-600, 600, 300], x_length=4.6, y_length=2.6, tips=False,
                   axis_config={"color": DIM, "stroke_width": 2, "tick_size": 0.04}).move_to([1.6, 2.6, 0])
        a1l = VGroup(T("π(x) − li(x), x ≤ 10⁶", 18, LIME).next_to(ax1, UP, buff=0.05),
                     T("10⁴", 16, DIM).next_to(ax1.c2p(4, -600), DOWN, buff=0.05),
                     T("10⁶", 16, DIM).next_to(ax1.c2p(6, -600), DOWN, buff=0.05))
        band = VGroup(VMobject().set_points_as_corners([ax1.c2p(a, b) for a, b in zip(lx, Z.BAND)]).set_stroke(GOLD, 1.6, 0.8),
                      VMobject().set_points_as_corners([ax1.c2p(a, -b) for a, b in zip(lx, Z.BAND)]).set_stroke(GOLD, 1.6, 0.8))
        err = glow_poly(LIME, 2.0); set_poly(err, [ax1.c2p(a, b) for a, b in zip(lx, Z.ERR)])
        self.play(FadeIn(strip), Create(cl), FadeIn(sl), FadeIn(zd), FadeIn(bl), run_time=0.6)
        self.say("Trên đường tới hạn: β = 1/2, biên độ cỡ √x", GOLD)
        self.play(Create(ax1), FadeIn(a1l), Create(band), run_time=0.8)
        self.play(Create(err), run_time=D * 0.1)
        self.say("Sai số thật tới 10⁶ nằm gọn trong dải √x·ln x/(8π)", LIME, 25)
        self.wait(D * 0.08)
        # log-log: √x và x^β
        ax2 = Axes(x_range=[2, 10, 2], y_range=[0, 10, 2], x_length=7.2, y_length=4.4, tips=False,
                   axis_config={"color": DIM, "stroke_width": 2, "tick_size": 0.04}).move_to([0.2, -1.65, 0])
        a2l = VGroup(*[T("10^%d" % v, 16, DIM).next_to(ax2.c2p(v, 0), DOWN, buff=0.06) for v in (2, 4, 6, 8, 10)],
                     *[T("10^%d" % v, 16, DIM).next_to(ax2.c2p(2, v), LEFT, buff=0.06) for v in (2, 4, 6, 8, 10)])
        lxs = np.linspace(2, 10, 120)
        half = glow_poly(GOLD, 2.4); set_poly(half, [ax2.c2p(a, 0.5 * a) for a in lxs])
        hl = T("√x", 22, GOLD).next_to(ax2.c2p(10, 5), RIGHT, buff=0.08)
        bet = glow_poly(RED, 2.6)
        bet.add_updater(lambda g: set_poly(g, [ax2.c2p(a, beta.get_value() * a) for a in lxs]))
        self.play(Create(ax2), FadeIn(a2l), Create(half), FadeIn(hl), run_time=0.8)
        self.add(bet, zm)
        self.say("Giả sử có không điểm lệch: kéo β tới 0,9", RED)
        self.run(beta, 0.9, D * 0.12, rf=smooth_rate)
        p5, p9 = ax2.c2p(10, 5), ax2.c2p(10, 9)
        v5 = T("10⁵", 24, GOLD).next_to(p5, LEFT, buff=0.15)
        v9 = T("10⁹", 24, RED).next_to(p9, LEFT, buff=0.15)
        arr = DoubleArrow(p5, p9, color=WHITE, buff=0.05, stroke_width=3)
        self.play(Flash(p9, color=RED), FadeIn(v5), FadeIn(v9), GrowFromCenter(arr), run_time=0.8)
        self.say("x = 10¹⁰: √x = 100 000, x^0,9 = 10⁹, gấp 10 000 lần", WHITE, 25)
        self.wait(D * 0.1)
        self.say("Không hỗn loạn: mật độ vẫn ~ 1/ln x, chỉ sai số lớn hơn", WHITE, 25)
        self.wait(D * 0.1)
        f2 = fit(M("RH ⇔ π(x) = li(x) + O(√x · ln x)   (von Koch 1901)", 30, GOLD), 8.3).move_to([0, 4.85, 0])
        self.play(ReplacementTransform(f, f2), run_time=0.6)
        self.say("Tương đương von Koch (1901)", GOLD)
        self.run(beta, 0.5, max(until - self.time, 0.4), rf=smooth_rate)
        for m in (zd, zm, bet):
            m.clear_updaters()
        self.clear_mid()

    # 9 ------------------------------------------------------------
    def s_numerics(self):
        until = self.beat("numerics")
        D = self.left(until)
        # thước đo độ cao T theo thang log
        y0, y1 = -3.4, 4.4
        Y = lambda lt: y0 + (y1 - y0) * (lt - 1) / 12.0
        ruler = Line([-2.6, y0, 0], [-2.6, y1, 0], color=GOLD, stroke_width=3)
        tk = VGroup(*[VGroup(Line([-2.75, Y(v), 0], [-2.45, Y(v), 0], color=DIM, stroke_width=2),
                             T("10^%d" % v, 18, DIM).move_to([-3.4, Y(v), 0])) for v in range(1, 14, 2)])
        lab = T("độ cao T trên đường tới hạn", 20, DIM).rotate(PI / 2).move_to([-4.0, 0.5, 0])
        self.play(Create(ruler), FadeIn(tk), FadeIn(lab), run_time=0.8)
        lt = ValueTracker(1.0)
        pen = glow_dot(color=GOLD, radius=0.05, halo=0.24); pen.add_updater(lambda m: m.move_to([-2.6, Y(lt.get_value()), 0]))
        tr = comet_trail(lambda v: np.array([-2.6, Y(v), 0]), lt, GOLD, length=1.2, n=14, width=(6, 0.4), t_min=1.0)
        cnt = always_redraw(lambda: VGroup(
            self.txt("T = " + fmt(10 ** lt.get_value()), 26, WHITE),
            self.txt("N(T) ≈ " + fmt(max(Z.NT(10 ** lt.get_value()), 0)) + " không điểm", 26, CYAN)).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([1.3, -1.3, 0]))
        nf = fit(M("N(T) ≈ (T/2π) ln(T/2πe) + 7/8", 28, CYAN), 8).move_to([0, 4.85, 0])
        self.add(tr, pen, cnt); self.play(FadeIn(nf), run_time=0.5)
        self.say("Số không điểm có phần ảo đến T: công thức Riemann–von Mangoldt", CYAN, 24)
        tg = np.log10(2.4458e12)
        self.run(lt, tg, D * 0.25, rf=smooth_rate)
        m1 = VGroup(Dot([-2.6, Y(tg), 0], color=LAV, radius=0.07),
                    T("2004 · Gourdon: 10¹³ không điểm đầu", 22, LAV).move_to([1.2, Y(tg) - 0.75, 0]),
                    T("(không đăng tạp chí có phản biện)", 18, DIM).move_to([1.2, Y(tg) - 1.12, 0]))
        self.play(FadeIn(m1), Flash([-2.6, Y(tg), 0], color=LAV), run_time=0.7)
        self.say("Gourdon 2004: 10 nghìn tỷ, chưa qua phản biện", LAV, 26)
        self.wait(D * 0.12)
        tp = np.log10(Z.PT_HEIGHT)
        self.run(lt, tp, D * 0.1, rf=smooth_rate)
        pen.clear_updaters(); tr.clear_updaters(); self.remove(cnt, tr)
        m2 = VGroup(T("2021 · Platt & Trudgian (Bull. LMS)", 24, GOLD),
                    T("số học khoảng, chặt chẽ", 20, DIM),
                    T("T = " + fmt(Z.PT_HEIGHT), 24, WHITE),
                    T(fmt(Z.PT_ZEROS) + " không điểm", 28, CYAN),
                    T("đều có Re ρ = 1/2", 24, LIME)).arrange(DOWN, buff=0.16).move_to([1.3, Y(tp) - 2.2, 0])
        self.play(Flash([-2.6, Y(tp), 0], color=GOLD, flash_radius=0.5), FadeIn(m2, shift=DOWN * 0.2), FadeOut(m1), run_time=0.9)
        self.say("Platt–Trudgian 2021: hơn 12 nghìn tỷ, tất cả trên đường 1/2", GOLD, 25)
        self.wait(D * 0.15)
        inf = T("… ∞", 30, DIM).move_to([-2.6, y1 + 0.35, 0])
        self.play(FadeIn(inf, shift=UP * 0.2), run_time=0.5)
        self.say("Kiểm tra hữu hạn chưa phải là chứng minh", WHITE)
        self.hold(until)
        self.clear_mid()

    # 10 -----------------------------------------------------------
    def s_status(self):
        until = self.beat("status")
        D = self.left(until)
        ys = [3.6, 1.0, -1.6]
        line = Line([-3.4, 4.3, 0], [-3.4, -2.6, 0], color=DIM, stroke_width=2)
        self.play(Create(line), run_time=0.5)
        items = [("20/11/2026", "Levent Alpöge: chứng minh viết bằng Lean", "17 374 215 dòng (cả RH mở rộng cho hàm L Dirichlet)", CYAN),
                 ("21/11/2026", "Lean FRO & Mathlib Initiative xác nhận", "phát biểu đúng RiemannHypothesis; nhiều kernel độc lập chấp nhận", LIME),
                 ("04/12/2026", "Viện Clay: đang theo dõi", "chờ các nhà toán học hiểu được chứng minh; chưa trao giải", GOLD)]
        y = ValueTracker(4.3)
        pen = glow_dot(color=WHITE); pen.add_updater(lambda m: m.move_to([-3.4, y.get_value(), 0]))
        self.add(pen)
        for k, (d, a, b, col) in enumerate(items):
            self.run(y, ys[k], 0.9, rf=smooth_rate)
            node = glow_dot([-3.4, ys[k], 0], col, radius=0.06, halo=0.24)
            g = VGroup(T(d, 26, col), fit(T(a, 25, WHITE), 6.8), fit(T(b, 19, DIM), 6.8)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            g.next_to([-3.1, ys[k], 0], RIGHT, buff=0.1)
            self.play(Flash([-3.4, ys[k], 0], color=col, flash_radius=0.35), FadeIn(node), FadeIn(g, shift=RIGHT * 0.2), run_time=0.8)
            if k == 0:
                self.say("Chứng minh bằng Lean, khoảng 17,4 triệu dòng", CYAN, 26)
                lc = ValueTracker(0)
                ctr = always_redraw(lambda: self.txt(fmt(lc.get_value()) + " dòng", 22, CYAN).move_to([1.8, ys[0] - 1.15, 0]))
                self.add(ctr)
                self.run(lc, Z.LEAN_LINES, D * 0.12, rf=lambda x: 1 - (1 - x) ** 3)
                ctr.clear_updaters()
            elif k == 1:
                self.say("Máy kiểm tra: phát biểu và chứng minh đều được chấp nhận", LIME, 25)
                self.wait(D * 0.12)
            else:
                self.say("Clay: giải 1 triệu USD chưa được trao", GOLD)
        pen.clear_updaters()
        self.hold(until)
        self.clear_mid()

    # 11 -----------------------------------------------------------
    def s_puzzle(self):
        until = self.beat("puzzle")
        ax = Axes(x_range=[-0.5, 1.5, 0.5], y_range=[-20, 20, 10], x_length=5.0, y_length=7.0, tips=False,
                  axis_config={"color": DIM, "stroke_width": 2, "tick_size": 0.04}).move_to([0, 0.9, 0])
        strip = Rectangle(width=ax.c2p(1, 0)[0] - ax.c2p(0, 0)[0], height=7.0, stroke_width=0, fill_color=GOLD,
                          fill_opacity=0.1).move_to([(ax.c2p(0, 0)[0] + ax.c2p(1, 0)[0]) / 2, 0.9, 0])
        cl = DashedLine(ax.c2p(0.5, -20), ax.c2p(0.5, 20), color=GOLD, stroke_width=2)
        lbl = VGroup(T("Re s = 1/2", 18, GOLD).next_to(ax.c2p(0.5, 20), UP, buff=0.08),
                     T("Re s", 18, DIM).next_to(ax.c2p(1.5, 0), DOWN, buff=0.08),
                     T("Im s", 18, DIM).next_to(ax.c2p(-0.5, 20), UP, buff=0.08))
        self.play(FadeIn(strip), Create(ax), Create(cl), FadeIn(lbl), run_time=0.8)
        p = ax.c2p(0.9, 14.13)
        d = glow_dot(p, RED, radius=0.06, halo=0.26)
        dl = T("0,9 + 14,13 i ?", 24, RED).next_to(d, RIGHT, buff=0.15)
        self.play(FadeIn(d, scale=0.5), FadeIn(dl), Flash(p, color=RED), run_time=0.8)
        self.say("Giả sử có không điểm tại 0,9 + 14,13 i", RED)
        self.wait(self.left(until) * 0.3)
        self.play(Indicate(cl, color=WHITE), run_time=0.8)
        self.play(Indicate(ax.x_axis, color=WHITE), run_time=0.8)
        self.say("Dùng hai phép đối xứng: còn mấy không điểm nữa, ở đâu?", WHITE, 26)
        self.wait(self.left(until) * 0.5)
        self.say("Viết đáp án ở phần bình luận nhé!", GOLD)
        self.hold(until)
