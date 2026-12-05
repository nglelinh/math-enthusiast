"""Reel projectile-eliminate-t (chương 3, bài 03_02 Giải tích trong vật lý và kỹ thuật).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching projectile_eliminate_t.py ProjectileEliminateT
Các phép biến đổi: x'' = 0, y'' = −g → tích phân: x' = v₀cosθ, y' = v₀sinθ − gt → x = v₀cosθ·t, y = v₀sinθ·t − ½gt²;
khử t: t = x/(v₀cosθ) → y = x·tanθ − gx²/(2v₀²cos²θ) (parabol); y = 0 → R = 2v₀²sinθcosθ/g = v₀²sin2θ/g;
đỉnh: y' = 0 → y_max = v₀²sin²θ/(2g); đường bao: u = tanθ, biệt thức ≥ 0 → y ≤ v₀²/(2g) − gx²/(2v₀²);
năng lượng v² = v₀² − 2gy; sức cản bậc hai giải số (RK4). Lời dẫn và mốc giây: vo_scripts_projectile_eliminate_t.py.
"""
from me_kit import *
from vo_scripts_projectile_eliminate_t import BEATS

G, V0 = 10.0, 20.0
CD = 0.03                     # sức cản: a = −g ĵ − CD |v| v  (1/m)
S = 0.18                      # 1 m = 0.18 đơn vị màn hình
O = np.array([-3.6, 1.0, 0])  # điểm ném
EQ1, EQ2, TAG_Y = -4.3, -5.3, -6.5


def P(x, y):
    return O + np.array([x * S, y * S, 0])


def traj(th, t):
    return V0 * np.cos(th) * t, V0 * np.sin(th) * t - 0.5 * G * t * t


def tflight(th):
    return 2 * V0 * np.sin(th) / G


def R(th):
    return V0 ** 2 * np.sin(2 * th) / G


def drag_path(th, dt=0.002):
    s = np.array([0.0, 0.0, V0 * np.cos(th), V0 * np.sin(th)])

    def f(u):
        sp = np.hypot(u[2], u[3])
        return np.array([u[2], u[3], -CD * sp * u[2], -G - CD * sp * u[3]])
    pts = [s[:2].copy()]
    while True:
        k1 = f(s); k2 = f(s + dt / 2 * k1); k3 = f(s + dt / 2 * k2); k4 = f(s + dt * k3)
        n = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if n[1] < 0:
            a = s[1] / (s[1] - n[1])
            pts.append(s[:2] + a * (n[:2] - s[:2]))
            return np.array(pts)
        s = n
        pts.append(s[:2].copy())


D = np.radians
# kiểm tra số liệu dùng trong lời dẫn
assert abs(R(D(60)) - 34.64) < 0.01 and abs(R(D(45)) - 40) < 1e-9 and abs(R(D(30)) - R(D(60))) < 1e-9
assert abs(V0 ** 2 * np.sin(D(60)) ** 2 / (2 * G) - 15) < 1e-9 and abs(V0 * np.sin(D(60)) / G - 1.732) < 0.001
for th in (D(20), D(50), D(75)):            # khử t đúng
    for t in (0.4, 1.3):
        x, y = traj(th, t)
        assert abs(y - (x * np.tan(th) - G * x * x / (2 * V0 ** 2 * np.cos(th) ** 2))) < 1e-9
        assert y <= V0 ** 2 / (2 * G) - G * x * x / (2 * V0 ** 2) + 1e-9          # dưới đường bao
DR = {a: drag_path(D(a))[-1, 0] for a in np.arange(30, 61, 0.5)}
A_BEST = max(DR, key=DR.get)
assert 39.5 <= A_BEST <= 41.5 and 21.5 < DR[A_BEST] < 22.6 and DR[30.0] > DR[60.0]


class ProjectileEliminateT(BeatScene):
    TITLE = "Ném xiên: khử t để thấy parabol"
    VO = {n: s for _, n, s in BEATS}

    def ground(self):
        gl = Line(P(-1.5, 0), P(43, 0), color=DIM, stroke_width=2)
        ticks = VGroup()
        for m in (10, 20, 30, 40):
            ticks.add(Line(P(m, 0) + DOWN * 0.06, P(m, 0) + UP * 0.06, color=DIM, stroke_width=2),
                      T(f"{m} m", 18, DIM).next_to(P(m, 0), DOWN, buff=0.1))
        return VGroup(gl, ticks)

    def curve(self, th, color, width=3, t1=None):
        t1 = tflight(th) if t1 is None else t1
        return VMobject().set_points_smoothly([P(*traj(th, s)) for s in np.linspace(0, max(t1, 1e-3), 90)]).set_stroke(color, width)

    def construct(self):
        cv = {"c": C3, "s": C6, "g": RED, "t": GOLD}

        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Cùng vận tốc 20 m/s, bảy góc ném khác nhau")
        gr = self.ground()
        self.play(Create(gr), run_time=0.8)
        angs = [15, 25, 35, 45, 55, 65, 75]
        cols = [spectral_n(i, 7) for i in range(7)]
        t = ValueTracker(0.0)
        dots, trails = VGroup(), VGroup()
        for a, c in zip(angs, cols):
            th = D(a)
            pos = (lambda s, th=th: P(*traj(th, min(s, tflight(th)))))
            d = glow_dot(P(0, 0), c, radius=0.05, halo=0.2)
            d.add_updater(lambda m, pos=pos: m.move_to(pos(t.get_value())))
            tr = always_redraw(lambda th=th, c=c: self.curve(th, c, 2.5, min(t.get_value(), tflight(th))))
            dots.add(d)
            trails.add(tr)
        self.add(trails, dots)
        self.play(t.animate.set_value(tflight(D(75)) + 0.2), run_time=6.5, rate_func=linear)
        for m in (*dots, *trails):
            m.clear_updaters()
        labs = VGroup(*[T(f"{a}°", 18, c).next_to(P(R(D(a)), 0), UP, buff=0.12) for a, c in zip(angs, cols)])
        self.play(*[flash(P(R(D(a)), 0), c, r_max=0.4) for a, c in zip(angs, cols)], FadeIn(labs), run_time=0.9)
        q = VGroup(para("Đường bay là hình gì?", 34, GOLD, y=-2.6), para("Góc nào bay xa nhất?", 34, GOLD, y=-3.5))
        self.play(FadeIn(q), run_time=0.6)
        self.hold(e)
        self.clear_stage(keep=[gr])

        # ---------- Newton ----------
        TH = D(60)
        e = self.beat("newton")
        self.cap("Biến đổi 1: Newton cho gia tốc")
        path = self.curve(TH, DIM, 1.5).set_stroke(opacity=0.5)
        self.play(Create(path), run_time=0.8)
        ball = glow_dot(P(0, 0), GOLD, radius=0.06, halo=0.22)
        self.add(ball)
        v = Arrow(P(0, 0), P(0, 0) + 2.0 * np.array([np.cos(TH), np.sin(TH), 0]), buff=0, color=GOLD, stroke_width=5)
        vx = Arrow(P(0, 0), P(0, 0) + 2.0 * np.array([np.cos(TH), 0, 0]), buff=0, color=C3, stroke_width=4)
        vy = Arrow(P(0, 0), P(0, 0) + 2.0 * np.array([0, np.sin(TH), 0]), buff=0, color=C6, stroke_width=4)
        arc = Arc(radius=0.5, start_angle=0, angle=TH, arc_center=P(0, 0), color=INK, stroke_width=2)
        lth = T("θ = 60°", 20, INK).next_to(arc, RIGHT, buff=0.08).shift(UP * 0.15)
        self.play(GrowArrow(v), Create(arc), FadeIn(lth), run_time=0.8)
        self.play(TransformFromCopy(v, vx), TransformFromCopy(v, vy), run_time=1.0)
        lvx = T("v₀cosθ", 22, C3).next_to(vx, DOWN, buff=0.1)
        lvy = T("v₀sinθ", 22, C6).next_to(vy, LEFT, buff=0.1)
        self.play(FadeIn(lvx), FadeIn(lvy), run_time=0.5)
        top = P(*traj(TH, 0.9))
        gb = glow_dot(top, INK, radius=0.05, halo=0.18)
        ga = Arrow(top, top + DOWN * 1.1, buff=0, color=RED, stroke_width=5)
        gl = T("g", 26, RED).next_to(ga, RIGHT, buff=0.1)
        self.play(FadeIn(gb), GrowArrow(ga), FadeIn(gl), run_time=0.8)
        A1 = X("{x|x''} {eq|=} {r|0}", 50, cols=cv).move_to([0, EQ1, 0])
        B1 = X("{y|y''} {eq|=} {r|−g}", 50, cols={"r": RED}).move_to([0, EQ2, 0])
        self.play(FadeIn(A1, shift=UP * 0.2), run_time=0.6)
        self.play(FadeIn(B1, shift=UP * 0.2), run_time=0.6)
        tg = step_tag("chỉ có trọng lực, hướng thẳng xuống", TAG_Y)
        self.play(FadeIn(tg), run_time=0.5)
        self.hold(e)
        self.play(FadeOut(VGroup(gb, ga, gl, tg)), run_time=0.4)

        # ---------- tích phân lần 1 ----------
        e = self.beat("integ1")
        self.cap("Biến đổi 2: tích phân một lần")
        A2 = X("{x|x'} {eq|=} {r|v₀cosθ}", 50, cols={"r": C3}).move_to([0, EQ1, 0])
        B2 = X("{y|y'} {eq|=} {s|v₀sinθ} {r|− gt}", 50, cols={"s": C6, "r": RED}).move_to([0, EQ2, 0])
        morph(self, A1, A2, hl=["x", "r"], rt=1.2)
        morph(self, B1, B2, hl=["y", "r"], src={"s": "eq"}, rt=1.2)
        tg = step_tag("∫ 0 dt = hằng số,   ∫ (−g) dt = −gt + hằng số", TAG_Y)
        self.play(FadeIn(tg), run_time=0.5)
        # đồ thị vy(t) bên dưới quỹ đạo
        gx0, gy0, gw, gsc = -3.4, -2.2, 6.8, 0.06
        T1 = tflight(TH)
        ax = VGroup(Line([gx0, gy0, 0], [gx0 + gw, gy0, 0], color=DIM, stroke_width=2),
                    Line([gx0, gy0 - 1.15, 0], [gx0, gy0 + 1.15, 0], color=DIM, stroke_width=2))
        axl = VGroup(T("t", 20, DIM).next_to(ax[0], RIGHT, buff=0.08), T("vᵧ", 20, C6).next_to(ax[1], UP, buff=0.05))

        def gpt(s):
            return np.array([gx0 + gw * s / T1, gy0 + gsc * (V0 * np.sin(TH) - G * s), 0])
        self.play(FadeOut(VGroup(v, vx, vy, lvx, lvy)), FadeIn(ax), FadeIn(axl), run_time=0.6)
        tt = ValueTracker(0.0)

        def vel():
            s = tt.get_value()
            p = P(*traj(TH, s))
            vxv, vyv = V0 * np.cos(TH), V0 * np.sin(TH) - G * s
            k = 0.1
            return VGroup(Arrow(p, p + k * np.array([vxv, vyv, 0]), buff=0, color=GOLD, stroke_width=4, max_tip_length_to_length_ratio=0.2),
                          Arrow(p, p + k * np.array([vxv, 0, 0]), buff=0, color=C3, stroke_width=3, max_tip_length_to_length_ratio=0.2),
                          Arrow(p, p + k * np.array([0, vyv, 0]), buff=0, color=C6, stroke_width=3, max_tip_length_to_length_ratio=0.2) if abs(vyv) > 0.3 else VMobject())
        ball.add_updater(lambda m: m.move_to(P(*traj(TH, tt.get_value()))))
        va = always_redraw(vel)
        gline = always_redraw(lambda: Line(gpt(0), gpt(max(tt.get_value(), 1e-3)), color=C6, stroke_width=3))
        gdot = always_redraw(lambda: glow_dot(gpt(tt.get_value()), C6, radius=0.04, halo=0.15))
        self.add(va, gline, gdot)
        self.play(tt.animate.set_value(T1 / 2), run_time=3.0, rate_func=linear)
        zero = T("vᵧ = 0 ở đỉnh", 22, GOLD).next_to(gpt(T1 / 2), UP, buff=0.25)
        self.play(FadeIn(zero), flash(P(*traj(TH, T1 / 2)), GOLD), run_time=0.7)
        self.play(tt.animate.set_value(T1), run_time=3.0, rate_func=linear)
        for m in (ball, va, gline, gdot):
            m.clear_updaters()
        self.hold(e)
        self.play(FadeOut(VGroup(va, gdot, zero, tg)), run_time=0.4)

        # ---------- tích phân lần 2 ----------
        e = self.beat("integ2")
        self.cap("Biến đổi 3: tích phân lần nữa (diện tích)")
        tt2 = ValueTracker(0.0)

        def area():
            s = max(tt2.get_value(), 1e-3)
            pts = [gpt(0) * np.array([1, 0, 1]) + np.array([0, gy0, 0])] + [gpt(u) for u in np.linspace(0, s, 40)] + \
                  [np.array([gpt(s)[0], gy0, 0])]
            return Polygon(*pts, stroke_width=0, fill_color=C6, fill_opacity=0.35)
        ar = always_redraw(area)
        ball.add_updater(lambda m: m.move_to(P(*traj(TH, tt2.get_value()))))
        hbar = always_redraw(lambda: Line(P(traj(TH, tt2.get_value())[0], 0), P(*traj(TH, tt2.get_value())), color=C6, stroke_width=5))
        self.add(ar, hbar)
        self.play(tt2.animate.set_value(T1 / 2), run_time=3.0, rate_func=linear)
        self.play(tt2.animate.set_value(T1), run_time=3.0, rate_func=linear)
        for m in (ball, ar, hbar):
            m.clear_updaters()
        tg = step_tag("diện tích dưới đồ thị vận tốc = độ dời", TAG_Y)
        self.play(FadeIn(tg), run_time=0.4)
        A3 = X("{x|x} {eq|=} {r|v₀cosθ} {t|·t}", 50, cols={"r": C3, "t": GOLD}).move_to([0, EQ1, 0])
        B3 = X("{y|y} {eq|=} {s|v₀sinθ} {t|·t} {r|− ½g} {t2|t²}", 50, cols={"s": C6, "r": RED, "t": GOLD, "t2": GOLD}).move_to([0, EQ2, 0])
        morph(self, A2, A3, hl=["x"], src={"t": "r"}, rt=1.2)
        morph(self, B2, B3, hl=["y", "r"], src={"t": "s", "t2": "r"}, rt=1.4)
        self.hold(e)
        self.play(FadeOut(VGroup(ar, hbar, ax, axl, gline, tg)), run_time=0.5)

        # ---------- khử t ----------
        e = self.beat("elim")
        self.cap("Biến đổi 4: khử t")
        A4 = X("{t|t} {eq|=} {x|x} {d|/ (v₀cosθ)}", 50, cols={"t": GOLD, "d": C3}).move_to([0, -2.4, 0])
        self.play(TransformFromCopy(A3, A4), run_time=1.2)
        bx = hl_box(A4["t"])
        self.play(Create(bx), run_time=0.4)
        B4 = X("{y|y} {eq|=} {s|v₀sinθ}{t|·x/(v₀cosθ)} {r|− ½g}{t2|·x²/(v₀cosθ)²}", 42,
               cols={"s": C6, "r": RED, "t": GOLD, "t2": GOLD})
        fitw(B4, 8.4).move_to([0, EQ2, 0])
        morph(self, B3, B4, hl=["t", "t2"], rt=1.6)
        B5 = X("{y|y} {eq|=} {s|x·tanθ} {r|−} {f|gx²//2v₀²cos²θ}", 50, cols={"s": C6, "r": RED, "f": RED}).move_to([0, EQ2, 0])
        morph(self, B4, B5, hl=["s", "t", "t2"], src={"f": "t2"}, rt=1.6)
        self.play(FadeOut(bx), run_time=0.3)
        B6 = X("{y|y} {eq|=} {s|a·x} {r|−} {f|b·x²}", 54, cols={"s": C6, "r": RED, "f": RED}).move_to([0, -6.4, 0])
        self.play(TransformFromCopy(B5, B6), run_time=1.0)
        par = self.curve(TH, GOLD, 5)
        self.play(ShowPassingFlash(par.copy().set_stroke(GOLD, 9), time_width=0.5), Create(par), run_time=1.8)
        pl = T("parabol!", 34, GOLD).move_to(P(*traj(TH, T1 / 2)) + UP * 0.55)
        self.play(FadeIn(pl, scale=1.2), run_time=0.6)
        self.hold(e)
        self.play(FadeOut(VGroup(A4, B6, pl, A3)), run_time=0.5)

        # ---------- chạm đất ----------
        e = self.beat("land")
        self.cap("Biến đổi 5: chạm đất khi y = 0")
        L1 = X("{x|x} {p|·(tanθ} {r|−} {f|gx//2v₀²cos²θ} {q|)} {eq|=} {z|0}", 46, cols={"x": GOLD, "f": RED}).move_to([0, -3.5, 0])
        morph(self, B5, L1, hl=["s", "f"], src={"x": "s", "p": "s"}, rt=1.5)
        L2 = X("{x|x} {eq|=} {n|2v₀²sinθcosθ//g}", 50, cols={"x": GOLD, "n": C5}).move_to([0, -5.3, 0])
        self.play(TransformFromCopy(L1, L2), run_time=1.3)
        b2 = hl_box(L2["n"])
        self.play(Create(b2), run_time=0.5)
        tg = step_tag("2 sinθ cosθ = sin 2θ", -6.7, GOLD, 28)
        self.play(FadeIn(tg), run_time=0.5)
        self.wait(0.8)
        self.play(FadeOut(b2), run_time=0.3)
        L3 = X("{x|R} {eq|=} {n|v₀² sin2θ//g}", 56, cols={"x": GOLD, "n": C5}).move_to([0, -5.3, 0])
        morph(self, L2, L3, hl=["n", "x"], rt=1.4)
        lp = P(R(TH), 0)
        rl = T("R = 400·sin120°/10 ≈ 34,6 m", 24, GOLD).move_to([0, -2.4, 0])
        self.play(flash(lp, GOLD, r_max=0.7), FadeIn(rl), run_time=0.9)
        self.hold(e)
        self.play(FadeOut(VGroup(L1, tg, rl, par, path, ball)), run_time=0.5)
        self.play(L3.animate.move_to([2.2, 4.9, 0]).scale(0.62), run_time=0.6)

        # ---------- quét góc ----------
        e = self.beat("sweep")
        self.cap("Cho góc ném chạy từ 10° đến 80°")
        ang = ValueTracker(10.0)
        live = always_redraw(lambda: self.curve(D(ang.get_value()), GOLD, 4))
        rx0, ry0, rw, rh = -3.4, -5.6, 6.8, 3.2
        rax = VGroup(Line([rx0, ry0, 0], [rx0 + rw, ry0, 0], color=DIM, stroke_width=2),
                     Line([rx0, ry0, 0], [rx0, ry0 + rh + 0.2, 0], color=DIM, stroke_width=2))
        rlab = VGroup(T("θ", 22, DIM).next_to(rax[0], RIGHT, buff=0.08), T("R (m)", 20, DIM).next_to(rax[1], UP, buff=0.05))
        for a in (15, 30, 45, 60, 75):
            rlab.add(T(f"{a}°", 18, DIM).move_to([rx0 + rw * a / 90, ry0 - 0.25, 0]))
        rlab.add(T("40", 18, DIM).move_to([rx0 - 0.3, ry0 + rh, 0]))

        def rp(a):
            return np.array([rx0 + rw * a / 90, ry0 + rh * R(D(a)) / 40, 0])
        rc = always_redraw(lambda: VMobject().set_points_smoothly([rp(a) for a in np.linspace(10, max(ang.get_value(), 10.2), 60)]).set_stroke(C5, 3))
        rd = always_redraw(lambda: glow_dot(rp(ang.get_value()), C5, radius=0.045, halo=0.17))
        land = always_redraw(lambda: glow_dot(P(R(D(ang.get_value())), 0), C5, radius=0.05, halo=0.2))
        al = always_redraw(lambda: T(f"θ = {ang.get_value():.0f}°   R = {R(D(ang.get_value())):.1f} m".replace(".", ","), 24, INK).move_to([0, -1.6, 0]))
        self.play(FadeIn(rax), FadeIn(rlab), run_time=0.5)
        self.add(live, rc, rd, land, al)
        self.play(ang.animate.set_value(45), run_time=4.0, rate_func=linear)
        mx = DashedLine(rp(45), [rp(45)[0], ry0, 0], color=GOLD)
        self.play(Create(mx), flash(rp(45), GOLD), flash(P(40, 0), GOLD), run_time=0.8)
        self.wait(0.6)
        self.play(ang.animate.set_value(80), run_time=4.0, rate_func=linear)
        for m in (live, rc, rd, land, al):
            m.clear_updaters()
        self.play(FadeOut(VGroup(live, land, al)), run_time=0.4)
        c30, c60 = self.curve(D(30), C2, 3), self.curve(D(60), C6, 3)
        self.play(Create(c30), Create(c60), run_time=1.6)
        self.play(flash(P(R(D(30)), 0), INK, r_max=0.8), FadeIn(T("30° và 60°: cùng 34,6 m", 26, INK).move_to([0, -1.6, 0]).set_z_index(2)),
                  Create(DashedLine(rp(30), rp(60), color=INK)), run_time=0.9)
        self.hold(e)
        self.clear_stage(keep=[gr, L3])

        # ---------- độ cao cực đại ----------
        e = self.beat("height")
        self.cap("Đỉnh: vận tốc đứng bằng 0")
        path = self.curve(TH, C6, 3)
        self.play(Create(path), run_time=1.0)
        H1 = X("{s|v₀sinθ} {r|− gt} {eq|=} {z|0}", 50, cols={"s": C6, "r": RED}).move_to([0, -2.4, 0])
        self.play(FadeIn(H1), run_time=0.6)
        H2 = X("{t|t} {eq|=} {s|v₀sinθ//g}", 50, cols={"t": GOLD, "s": C6}).move_to([0, -2.4, 0])
        morph(self, H1, H2, hl=["r", "s"], src={"t": "r"}, rt=1.3)
        H3 = X("{y|yₘₐₓ} {eq|=} {s|v₀²sin²θ//2g}", 54, cols={"y": GOLD, "s": C6}).move_to([0, EQ1, 0])
        self.play(TransformFromCopy(H2, H3), run_time=1.3)
        self.play(Create(hl_box(H3["s"])), run_time=0.5)
        tp = P(*traj(TH, T1 / 2))
        dl = DashedLine(P(R(TH) / 2, 0), tp, color=GOLD)
        self.play(Create(dl), FadeIn(glow_dot(tp, GOLD, radius=0.06, halo=0.24)), flash(tp, GOLD), run_time=0.9)
        hv = T("15 m, sau ≈ 1,73 s", 24, GOLD).next_to(tp, UP, buff=0.25)
        self.play(FadeIn(hv), run_time=0.5)
        self.hold(e)
        self.clear_stage(keep=[gr])

        # ---------- đường bao ----------
        e = self.beat("envelope")
        self.cap("Những điểm nào ném tới được?")
        fan = VGroup(*[self.curve(D(a), spectral(a / 90), 1.6).set_stroke(opacity=0.55) for a in range(5, 90, 5)])
        self.play(LaggedStart(*[Create(c) for c in fan], lag_ratio=0.12), run_time=3.0)
        E1 = X("{y|Y} {eq|=} {a|X·u} {r|−} {f|gX²(1 + u²)//2v₀²}", 46, cols={"a": C6, "f": RED}).move_to([0, -2.4, 0])
        tg = step_tag("u = tanθ,   1/cos²θ = 1 + u²", -1.6, GOLD, 26)
        self.play(FadeIn(tg), FadeIn(E1), run_time=0.8)
        E2 = X("{q|gX²}{u2|u²} {m|− 2v₀²X}{u|u} {p|+ (gX² + 2v₀²Y)} {eq|=} {z|0}", 38, cols={"u2": GOLD, "u": GOLD}).move_to([0, -3.95, 0])
        self.play(TransformFromCopy(E1, E2), run_time=1.4)
        self.play(Create(hl_box(E2["u2"])), Create(hl_box(E2["u"])), run_time=0.5)
        E3 = X("{d|Δ' ≥ 0} {ar|⇔} {y|Y ≤} {f|v₀²//2g} {r|−} {g|gX²//2v₀²}", 46, cols={"y": GOLD, "f": GOLD, "g": GOLD}).move_to([0, EQ2, 0])
        self.play(TransformFromCopy(E2, E3), run_time=1.4)
        env = VMobject().set_points_smoothly([P(x, 20 - x * x / 80) for x in np.linspace(0, 40, 80)]).set_stroke(GOLD, 6)
        self.play(ShowPassingFlash(env.copy().set_stroke(WHITE, 10), time_width=0.4), Create(env), run_time=2.0)
        reg = Polygon(*[P(x, 20 - x * x / 80) for x in np.linspace(0, 40, 50)], P(0, 0), stroke_width=0, fill_color=GOLD, fill_opacity=0.12)
        self.play(FadeIn(reg), run_time=0.6)
        E4 = T("v₀ = 20, g = 10:   Y ≤ 20 − X²/80", 28, GOLD).move_to([0, -6.4, 0])
        self.play(FadeIn(E4), run_time=0.6)
        self.hold(e)
        self.clear_stage(keep=[gr])

        # ---------- năng lượng ----------
        e = self.beat("energy")
        self.cap("Kiểm tra: năng lượng không đổi")
        en1 = X("{v|v²} {eq|=} {a|(v₀cosθ)²} {p|+} {b|(v₀sinθ − gt)²}", 42, cols={"a": C3, "b": C6}).move_to([0, -2.8, 0])
        self.play(FadeIn(en1), run_time=0.6)
        en2 = X("{v|v²} {eq|=} {a|v₀²} {b|− 2g(v₀sinθ·t − ½gt²)}", 42, cols={"a": GOLD, "b": C6}).move_to([0, -2.8, 0])
        morph(self, en1, en2, hl=["a", "b"], rt=1.4)
        en3 = X("{v|v²} {eq|=} {a|v₀²} {b|− 2g}{y|y}", 50, cols={"a": GOLD, "b": C6, "y": C6}).move_to([0, -2.8, 0])
        morph(self, en2, en3, hl=["b"], src={"y": "b"}, rt=1.3)
        path = self.curve(TH, DIM, 1.5)
        self.add(path)
        te = ValueTracker(0.0)
        ball = glow_dot(P(0, 0), GOLD, radius=0.06, halo=0.22)
        ball.add_updater(lambda m: m.move_to(P(*traj(TH, te.get_value()))))
        bx0, by0, bh = -2.2, -6.6, 2.4

        def bars():
            x, y = traj(TH, te.get_value())
            pe = G * y / (0.5 * V0 ** 2)
            ke = 1 - pe
            g = VGroup(Rectangle(width=0.7, height=max(bh * ke, 0.01), stroke_width=0, fill_color=C3, fill_opacity=0.8).move_to([bx0, by0 + bh * ke / 2, 0]),
                       Rectangle(width=0.7, height=max(bh * pe, 0.01), stroke_width=0, fill_color=C6, fill_opacity=0.8).move_to([bx0 + 2.2, by0 + bh * pe / 2, 0]),
                       Rectangle(width=0.7, height=bh * ke, stroke_width=0, fill_color=C3, fill_opacity=0.8).move_to([bx0 + 4.4, by0 + bh * ke / 2, 0]),
                       Rectangle(width=0.7, height=max(bh * pe, 0.01), stroke_width=0, fill_color=C6, fill_opacity=0.8).move_to([bx0 + 4.4, by0 + bh * ke + bh * pe / 2, 0]))
            return g
        bl = VGroup(T("động năng", 20, C3).move_to([bx0, by0 - 0.3, 0]), T("thế năng", 20, C6).move_to([bx0 + 2.2, by0 - 0.3, 0]),
                    T("tổng", 20, GOLD).move_to([bx0 + 4.4, by0 - 0.3, 0]),
                    DashedLine([bx0 + 3.9, by0 + bh, 0], [bx0 + 4.9, by0 + bh, 0], color=GOLD))
        br = always_redraw(bars)
        self.add(ball, br, bl)
        self.play(te.animate.set_value(T1), run_time=5.0, rate_func=linear)
        self.play(te.animate.set_value(0), run_time=0.01)
        self.play(te.animate.set_value(T1), run_time=4.0, rate_func=linear)
        ball.clear_updaters()
        br.clear_updaters()
        self.hold(e)
        self.clear_stage(keep=[gr])

        # ---------- sức cản ----------
        e = self.beat("drag")
        self.cap("Có sức cản không khí: giải số từng bước nhỏ")
        vac = self.curve(D(45), DIM, 2).set_stroke(opacity=0.7)
        self.add(vac)
        self.play(FadeIn(T("chân không, 45°: 40 m", 22, DIM).move_to([0, -0.7, 0])), run_time=0.4)
        dp = {a: drag_path(D(a)) for a in (30, 45, 60, float(A_BEST))}
        dcol = {30: C2, 45: GOLD, 60: C6, float(A_BEST): MINT}

        def dcurve(a, u):
            pts = dp[a]
            n = max(2, int(len(pts) * u))
            sel = pts[:n:max(1, n // 120)]
            return VMobject().set_points_as_corners([P(*q) for q in sel] + [P(*pts[n - 1])]).set_stroke(dcol[a], 3.5)
        u = ValueTracker(0.0)
        d45 = always_redraw(lambda: dcurve(45, u.get_value()))
        self.add(d45)
        self.play(u.animate.set_value(1.0), run_time=3.0, rate_func=linear)
        d45.clear_updaters()
        self.play(flash(P(DR[45.0], 0), GOLD), FadeIn(T(f"có cản, 45°: {DR[45.0]:.1f} m".replace(".", ","), 22, GOLD).move_to([0, -1.25, 0])), run_time=0.8)
        acc = X("{a|a⃗} {eq|=} {g|−g ĵ} {r|− c·|v|·v⃗}", 46, cols={"g": RED, "r": C5}).move_to([0, -2.2, 0])
        self.play(FadeIn(acc), run_time=0.6)
        # tầm xa theo góc, có cản và không cản
        rx0, ry0, rw, rh = -3.4, -6.4, 6.8, 3.0
        rax = VGroup(Line([rx0, ry0, 0], [rx0 + rw, ry0, 0], color=DIM, stroke_width=2),
                     Line([rx0, ry0, 0], [rx0, ry0 + rh + 0.2, 0], color=DIM, stroke_width=2))
        lbl = VGroup(*[T(f"{a}°", 18, DIM).move_to([rx0 + rw * (a - 20) / 50, ry0 - 0.25, 0]) for a in (20, 30, 40, 50, 60, 70)])

        def rq(a, r):
            return np.array([rx0 + rw * (a - 20) / 50, ry0 + rh * r / 40, 0])
        cvac = VMobject().set_points_smoothly([rq(a, R(D(a))) for a in np.linspace(20, 70, 50)]).set_stroke(DIM, 2.5)
        sa = np.arange(30, 60.01, 1.0)
        cdr = VMobject().set_points_smoothly([rq(a, DR[float(a)]) for a in sa]).set_stroke(MINT, 3.5)
        self.play(FadeIn(rax), FadeIn(lbl), Create(cvac), run_time=0.8)
        self.play(Create(cdr), run_time=1.6)
        bp = rq(A_BEST, DR[A_BEST])
        self.play(flash(bp, MINT), Create(DashedLine(bp, [bp[0], ry0, 0], color=MINT)),
                  FadeIn(T(f"tốt nhất ≈ {A_BEST:.1f}°".replace(".", ","), 22, MINT).next_to(bp, UP, buff=0.2)), run_time=0.9)
        u2 = ValueTracker(0.0)
        d30 = always_redraw(lambda: dcurve(30, u2.get_value()))
        d60 = always_redraw(lambda: dcurve(60, u2.get_value()))
        self.add(d30, d60)
        self.play(u2.animate.set_value(1.0), run_time=3.0, rate_func=linear)
        d30.clear_updaters(); d60.clear_updaters()
        cmp_ = T(f"30°: {DR[30.0]:.1f} m   >   60°: {DR[60.0]:.1f} m".replace(".", ","), 24, INK).move_to([0, -3.0, 0])
        self.play(FadeIn(cmp_), flash(P(DR[30.0], 0), C2), flash(P(DR[60.0], 0), C6), run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rows = [("x'' = 0,  y'' = −g", INK), ("∫∫ → x = v₀cosθ·t,  y = v₀sinθ·t − ½gt²", SOFT),
                ("khử t → y = x·tanθ − gx²/(2v₀²cos²θ)", GOLD), ("y = 0 → R = v₀² sin2θ / g,  lớn nhất ở 45°", C5),
                ("Δ ≥ 0 → đường bao y ≤ v₀²/(2g) − gx²/(2v₀²)", MINT)]
        grp = VGroup(*[fitw(T(s, 30, c), 8.2) for s, c in rows]).arrange(DOWN, buff=0.55).move_to([0, 1.6, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.4)
        box = hl_box(grp[2])
        self.play(Create(box), run_time=0.6)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("v₀ = 20 m/s,  g = 10", 32, INK, y=-3.4), para("muốn R = 20 m thì θ = ?", 36, GOLD, y=-4.4),
                    para("(có hai đáp án)", 26, DIM, y=-5.3))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
