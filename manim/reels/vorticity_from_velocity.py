"""Reel vorticity-from-velocity (chương 1, bài 01_05 Navier–Stokes).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching vorticity_from_velocity.py VorticityFromVelocity
Các phép biến đổi: ω = ∂v/∂x − ∂u/∂y; quay tròn (−y, x): ω = 2; trượt (y, 0): ω = −1; xoáy điểm (−y, x)/r²: ω = 0 (r > 0);
div u = 0 (diện tích bảo toàn); năng lượng: nhân NS với u, ∫u·(u·∇)u = 0, ∫u·∇p = 0 -> d/dt ½∫|u|² = −ν∫|∇u|²;
Taylor–Green: ω = 2 sin x sin y e^{−2νt}, E ∝ e^{−4νt}; 2D: Dω/Dt = νΔω; 3D: + (ω·∇)u (kéo giãn), ω·A = hằng.
Lời dẫn và mốc giây: vo_scripts_vorticity_from_velocity.py.
"""
from me_kit import *
from vo_scripts_vorticity_from_velocity import BEATS


def curl_num(F, x, y, h=1e-5):
    dv_dx = (F(x + h, y)[1] - F(x - h, y)[1]) / (2 * h)
    du_dy = (F(x, y + h)[0] - F(x, y - h)[0]) / (2 * h)
    return dv_dx - du_dy


def div_num(F, x, y, h=1e-5):
    return (F(x + h, y)[0] - F(x - h, y)[0]) / (2 * h) + (F(x, y + h)[1] - F(x, y - h)[1]) / (2 * h)


ROT = lambda x, y: (-y, x)
SHEAR = lambda x, y: (y, 0.0)
VORT = lambda x, y: (-y / (x * x + y * y), x / (x * x + y * y))
NU = 0.05
TG = lambda x, y, t=0.0: (np.sin(x) * np.cos(y) * np.exp(-2 * NU * t), -np.cos(x) * np.sin(y) * np.exp(-2 * NU * t))
STRAIN = lambda x, y: (x, -y)
for (x, y) in [(0.3, 0.7), (-1.2, 0.4), (2.0, -1.5)]:
    assert abs(curl_num(ROT, x, y) - 2) < 1e-6 and abs(curl_num(SHEAR, x, y) + 1) < 1e-6 and abs(curl_num(VORT, x, y)) < 1e-5
    for F in (ROT, SHEAR, VORT, TG, STRAIN):
        assert abs(div_num(F, x, y)) < 1e-5
    assert abs(curl_num(TG, x, y) - 2 * np.sin(x) * np.sin(y)) < 1e-6
    assert abs(curl_num(STRAIN, x, y)) < 1e-6
# lưu số quanh xoáy điểm = 2π (ω tập trung ở tâm)
th = np.linspace(0, 2 * np.pi, 2001)
circ_ = np.trapezoid([np.dot(VORT(np.cos(t), np.sin(t)), (-np.sin(t), np.cos(t))) for t in th], th)
assert abs(circ_ - 2 * np.pi) < 1e-6
# năng lượng Taylor–Green giảm theo e^{-4νt}
g = np.linspace(0, 2 * np.pi, 81)
Xg, Yg = np.meshgrid(g, g)


def E_tg(t):
    u, v = TG(Xg, Yg, t)
    return 0.5 * np.trapezoid(np.trapezoid(u * u + v * v, g), g)


assert abs(E_tg(3.0) / E_tg(0.0) - np.exp(-4 * NU * 3.0)) < 1e-9

EQ1, EQ2, EQ3, EQ4 = -1.2, -2.5, -3.8, -5.1
FC = np.array([0, 2.6, 0])     # tâm khung dòng chảy
FS = 0.9                        # đơn vị -> màn hình


def fp(x, y):
    return FC + FS * np.array([x, y, 0])


def stmt_box(m, label="Định lý", color=GOLD):
    r = SurroundingRectangle(m, color=color, buff=0.32, corner_radius=0.12, stroke_width=3)
    r.set_fill(color, opacity=0.07)
    g_ = SurroundingRectangle(m, color=color, buff=0.38, corner_radius=0.14, stroke_width=11).set_stroke(opacity=0.2)
    tag = T(label, 22, BLACK, weight=BOLD)
    bg = RoundedRectangle(width=tag.width + 0.3, height=0.42, corner_radius=0.1, stroke_width=0, fill_color=color, fill_opacity=1)
    bg.move_to(r.get_corner(UL) + np.array([bg.width / 2 + 0.2, 0.1, 0]))
    tag.move_to(bg)
    return VGroup(g_, r, bg, tag)


def show_box(scene, sb, rt=0.7):
    scene.play(Create(sb[0]), Create(sb[1]), FadeIn(sb[2]), FadeIn(sb[3]), run_time=rt)


def field(F, xr=(-4, 4), yr=(-2.4, 2.4), step=0.8, scale=0.28, cap=0.6, color_fn=None):
    arrs = VGroup()
    for x in np.arange(xr[0], xr[1] + 1e-9, step):
        for y in np.arange(yr[0], yr[1] + 1e-9, step):
            if x * x + y * y < 0.05:
                continue
            u, v = F(x, y)
            n = np.hypot(u, v)
            if n < 1e-9:
                continue
            L = min(scale * n, cap)
            d = np.array([u, v, 0]) / n * L
            p = fp(x, y)
            col = color_fn(n) if color_fn else spectral(min(n / 3, 1))
            arrs.add(Arrow(p - d / 2, p + d / 2, buff=0, stroke_width=2.5, color=col, max_tip_length_to_length_ratio=0.35).set_opacity(0.7))
    return arrs


def paddle(c, color=GOLD, r=0.32):
    l1 = Line(c + LEFT * r, c + RIGHT * r, stroke_width=4, color=color)
    l2 = Line(c + DOWN * r, c + UP * r, stroke_width=4, color=color)
    tip = Dot(c + RIGHT * r, radius=0.06, color=RED)
    return VGroup(l1, l2, tip, Dot(c, radius=0.05, color=WHITE))


class VorticityFromVelocity(BeatScene):
    TITLE = "Độ xoáy: từ vận tốc đến Navier–Stokes"
    VO = {n: s for _, n, s in BEATS}

    def flow_demo(self, F, kind, dur, label):
        fld = field(F)
        lab = T(label, 28, SOFT).move_to([0, 5.4, 0])
        self.play(FadeIn(fld), FadeIn(lab), run_time=0.6)
        t = ValueTracker(0.0)
        if kind == "rot":
            p0 = np.array([1.8, 0.0])
            pos = lambda tt: np.array([p0[0] * np.cos(tt), p0[0] * np.sin(tt)])
            ang = lambda tt: tt          # ω/2 = 1
        else:
            p0 = np.array([-3.4, 1.2])
            pos = lambda tt: np.array([p0[0] + p0[1] * tt, p0[1]])
            ang = lambda tt: -0.5 * tt   # ω/2 = −1/2
        pd = paddle(fp(*p0))
        base = pd.copy()

        def upd(m):
            tt = t.get_value()
            m.become(base.copy().rotate(ang(tt), about_point=fp(*p0)).move_to(fp(*pos(tt))))
        pd.add_updater(upd)
        # hạt nền
        seeds = [(x, y) for x in np.linspace(-3.6, 3.6, 7) for y in np.linspace(-2.0, 2.0, 5)]
        parts = VGroup(*[Dot(fp(*s), radius=0.04, color=SOFT) for s in seeds])

        def pupd(m):
            tt = t.get_value()
            for d, (x, y) in zip(m, seeds):
                if kind == "rot":
                    q = (x * np.cos(tt) - y * np.sin(tt), x * np.sin(tt) + y * np.cos(tt))
                else:
                    q = ((x + y * tt + 4) % 8 - 4, y)
                d.move_to(fp(*q))
        parts.add_updater(pupd)
        self.add(parts, pd)
        self.play(t.animate.set_value(dur), run_time=dur * (1.3 if kind == "rot" else 1.0), rate_func=linear)
        pd.clear_updaters(); parts.clear_updaters()
        return VGroup(fld, lab, parts, pd)

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Bánh xe cánh quạt: có tự quay không?")
        g1 = self.flow_demo(ROT, "rot", 2 * np.pi, "dòng quay tròn")
        self.play(FadeIn(T("có tự quay", 28, MINT).move_to([0, -0.4, 0])), run_time=0.4)
        self.wait(0.4)
        self.clear_stage()
        g2 = self.flow_demo(SHEAR, "shear", 6.0, "dòng trượt: đường dòng thẳng")
        self.play(FadeIn(T("vẫn tự quay!", 30, GOLD).move_to([0, -0.4, 0])), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- curl ----------
        e = self.beat("curl")
        self.cap("Biến đổi 1: tính ω = ∂v/∂x − ∂u/∂y")
        W0 = X("{w|ω} {eq|=} {a|∂v/∂x} {m|−} {b|∂u/∂y}", 50, cols={"w": GOLD}).move_to([0, 4.8, 0])
        self.play(FadeIn(W0), run_time=0.6)
        show_box(self, stmt_box(W0, "Định nghĩa"))
        R1 = X("{u|(u, v) = (−y, x):} {w|ω} {eq|=} {a|1} {m|−} {b|(−1)} {eq2|=} {z|2}", 38, cols={"z": GOLD}).move_to([0, 3.0, 0])
        fitw(R1, 8.4).move_to([0, 3.0, 0])
        self.play(TransformFromCopy(W0["a"], R1["a"]), TransformFromCopy(W0["b"], R1["b"]), FadeIn(R1["u"]), FadeIn(R1["w"]), FadeIn(R1["eq"]), FadeIn(R1["m"]), run_time=1.2)
        self.play(FadeIn(R1["eq2"]), FadeIn(R1["z"]), flash(R1["z"].get_center(), GOLD, r_max=0.4), run_time=0.6)
        S1 = X("{u|(u, v) = (y, 0):} {w|ω} {eq|=} {a|0} {m|−} {b|1} {eq2|=} {z|−1}", 38, cols={"z": GOLD}).move_to([0, 1.8, 0])
        fitw(S1, 8.4).move_to([0, 1.8, 0])
        self.play(TransformFromCopy(W0["a"], S1["a"]), TransformFromCopy(W0["b"], S1["b"]), FadeIn(S1["u"]), FadeIn(S1["w"]), FadeIn(S1["eq"]), FadeIn(S1["m"]), run_time=1.2)
        self.play(FadeIn(S1["eq2"]), FadeIn(S1["z"]), flash(S1["z"].get_center(), GOLD, r_max=0.4), run_time=0.6)
        # hình vuông nhỏ trong dòng trượt: cạnh trên đi nhanh hơn
        c = np.array([0, -1.0, 0])
        sq = Square(1.4, stroke_color=SOFT, stroke_width=3).move_to(c)
        topA = Arrow(c + UP * 0.7 + LEFT * 0.5, c + UP * 0.7 + RIGHT * 0.9, buff=0, color=C6, stroke_width=5)
        botA = Arrow(c + DOWN * 0.7 + LEFT * 0.1, c + DOWN * 0.7 + RIGHT * 0.2, buff=0, color=C4, stroke_width=5)
        self.play(Create(sq), GrowArrow(topA), GrowArrow(botA), run_time=0.8)
        rot = CurvedArrow(c + RIGHT * 1.2 + UP * 0.4, c + RIGHT * 1.2 + DOWN * 0.4, angle=-1.5, color=GOLD)
        self.play(Create(rot), run_time=0.5)
        P1 = X("{a|tốc độ tự quay} {eq|=} {b|ω/2}", 40, cols={"b": GOLD}).move_to([0, -3.4, 0])
        self.play(FadeIn(P1), run_time=0.5)
        show_box(self, stmt_box(P1, "Ý nghĩa"))
        self.hold(e)
        self.clear_stage()

        # ---------- xoáy điểm ----------
        e = self.beat("vortex")
        self.cap("Xoáy điểm: đi vòng tròn nhưng ω = 0")
        fld = field(VORT, scale=0.55, cap=0.55)
        self.play(FadeIn(fld), run_time=0.6)
        t = ValueTracker(0.0)
        r0 = 1.6
        base = paddle(fp(r0, 0))

        def vupd(m):
            tt = t.get_value()
            m.become(base.copy().move_to(fp(r0 * np.cos(tt), r0 * np.sin(tt))))   # không tự quay
        pd = base.copy()
        pd.add_updater(vupd)
        trail = TracedPath(lambda: pd[3].get_center(), stroke_color=GOLD, stroke_width=2, stroke_opacity=0.6)
        self.add(trail, pd)
        self.play(t.animate.set_value(2 * np.pi), run_time=5.0, rate_func=linear)
        pd.clear_updaters()
        self.play(flash(pd.get_center(), MINT, r_max=0.5), run_time=0.5)
        V1 = X("{u|u = (−y, x)/r²} {ar|⇒} {w|ω = 0} {r|(r > 0)}", 38, cols={"w": GOLD}).move_to([0, EQ1, 0])
        fitw(V1, 8.4).move_to([0, EQ1, 0])
        self.play(FadeIn(V1), run_time=0.6)
        V2 = X("{a|∂v/∂x} {eq|=} {b|(y² − x²)/r⁴} {eq2|=} {c|∂u/∂y}", 36).move_to([0, EQ2, 0])
        fitw(V2, 8.4).move_to([0, EQ2, 0])
        self.play(FadeIn(V2), run_time=0.6)
        self.play(Create(hl_box(V2["b"])), run_time=0.4)
        V3 = X("{a|đi vòng tròn} {ne|≠} {b|có độ xoáy}", 40, cols={"b": GOLD}).move_to([0, EQ3 - 0.2, 0])
        self.play(FadeIn(V3), run_time=0.5)
        show_box(self, stmt_box(V3, "Chú ý"))
        self.play(FadeIn(step_tag("lưu số quanh tâm = 2π: độ xoáy dồn cả vào tâm", EQ4 - 0.5, SOFT, 24)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- div ----------
        e = self.beat("div")
        self.cap("Không nén: div u = 0, diện tích không đổi")
        D0 = X("{d|div u} {eq|=} {a|∂u/∂x} {p|+} {b|∂v/∂y} {eq2|=} {z|0}", 46, cols={"z": GOLD}).move_to([0, 4.8, 0])
        self.play(FadeIn(D0), run_time=0.6)
        show_box(self, stmt_box(D0, "Không nén"))
        rows = [("(−y, x):  0 + 0 = 0", C4), ("(y, 0):  0 + 0 = 0", C6), ("(−y, x)/r²:  2xy/r⁴ − 2xy/r⁴ = 0", C5)]
        grp = VGroup(*[T(s, 30, c) for s, c in rows]).arrange(DOWN, buff=0.3).move_to([0, 2.6, 0])
        self.play(LaggedStart(*[FadeIn(r) for r in grp], lag_ratio=0.4), run_time=1.4)
        c = np.array([0, -0.6, 0])
        sq = Polygon(c + np.array([-0.8, -0.8, 0]), c + np.array([0.8, -0.8, 0]), c + np.array([0.8, 0.8, 0]), c + np.array([-0.8, 0.8, 0]),
                     stroke_color=SOFT, stroke_width=3, fill_color=C4, fill_opacity=0.35)
        self.play(DrawBorderThenFill(sq), run_time=0.6)
        area = T("diện tích = 2,56", 28, GOLD).move_to([0, -2.2, 0])
        self.play(FadeIn(area), run_time=0.3)
        for s in [0.5, 1.0, 1.5]:
            tgt = Polygon(c + np.array([-0.8 - 0.8 * s, -0.8, 0]), c + np.array([0.8 - 0.8 * s, -0.8, 0]), c + np.array([0.8 + 0.8 * s, 0.8, 0]), c + np.array([-0.8 + 0.8 * s, 0.8, 0]),
                          stroke_color=SOFT, stroke_width=3, fill_color=C4, fill_opacity=0.35)
            self.play(Transform(sq, tgt), run_time=1.0)
            self.play(Indicate(area, color=GOLD), run_time=0.4)
        self.play(FadeIn(step_tag("đáy 1,6 × cao 1,6: không đổi khi trượt", -3.0, SOFT, 26)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- năng lượng ----------
        e = self.beat("energy")
        self.cap("Biến đổi 2: nhân Navier–Stokes với u, tích phân")
        N0 = X("{t|∂ₜu} {p|+} {n|(u·∇)u} {eq|=} {g|−∇p} {p2|+} {v|νΔu}", 40, cols={"n": C6, "g": C4, "v": MINT}).move_to([0, 5.0, 0])
        self.play(FadeIn(N0), run_time=0.6)
        N1 = X("{t|d/dt ½∫|u|²} {p|+} {n|∫u·(u·∇)u} {eq|=} {g|−∫u·∇p} {p2|+} {v|ν∫u·Δu}", 32, cols={"n": C6, "g": C4, "v": MINT}).move_to([0, 3.6, 0])
        fitw(N1, 8.4).move_to([0, 3.6, 0])
        N0b = N0.copy(); self.add(N0b)
        self.play(FadeIn(step_tag("nhân với u, lấy tích phân", 4.3, SOFT, 22)), run_time=0.3)
        morph(self, N0b, N1, hl=["t", "n", "g", "v"], rt=1.4)
        z1 = X("{n|∫u·(u·∇)u} {eq|=} {z|0}", 34, cols={"n": C6, "z": GOLD}).move_to([-2.0, 2.2, 0])
        z2 = X("{g|∫u·∇p} {eq|=} {a|−∫p div u} {eq2|=} {z|0}", 34, cols={"g": C4, "z": GOLD}).move_to([1.4, 1.4, 0])
        z3 = X("{v|ν∫u·Δu} {eq|=} {a|−ν∫|∇u|²}", 34, cols={"v": MINT}).move_to([0, 0.5, 0])
        self.play(FadeIn(z1), run_time=0.5)
        self.play(Create(hl_box(N1["n"], RED)), run_time=0.4)
        self.play(FadeIn(z2), run_time=0.5)
        self.play(Create(hl_box(N1["g"], RED)), run_time=0.4)
        self.play(FadeIn(step_tag("cả hai nhờ div u = 0 (tích phân từng phần)", -0.2, SOFT, 22)), run_time=0.3)
        self.play(FadeIn(z3), run_time=0.5)
        N2 = X("{t|d/dt ½∫|u|²} {eq|=} {v|−ν∫|∇u|²} {le|≤} {z|0}", 42, cols={"v": MINT, "z": GOLD}).move_to([0, -1.6, 0])
        self.play(TransformFromCopy(VGroup(N1["t"], z3["a"]), N2), run_time=1.2)
        show_box(self, stmt_box(N2, "Đẳng thức năng lượng"))
        # thanh năng lượng giảm
        bar = Rectangle(width=6.0, height=0.4, stroke_width=0, fill_color=GOLD, fill_opacity=0.85).move_to([0, -3.4, 0])
        self.play(GrowFromEdge(bar, LEFT), FadeIn(T("năng lượng", 22, DIM).next_to(bar, UP, buff=0.1)), run_time=0.6)
        self.play(bar.animate.stretch_to_fit_width(1.2, about_edge=LEFT), run_time=2.5, rate_func=smooth)
        self.hold(e)
        self.clear_stage()

        # ---------- Taylor–Green ----------
        e = self.beat("taylor")
        self.cap("Xoáy Taylor–Green: nghiệm chính xác, tắt dần")
        tt = ValueTracker(0.0)
        FS2 = 0.62
        heat = VGroup()
        nn = 14
        for i in range(nn):
            for j in range(nn):
                x = -np.pi + (i + 0.5) * 2 * np.pi / nn
                y = -np.pi + (j + 0.5) * 2 * np.pi / nn
                sqr = Square(2 * np.pi / nn * FS2, stroke_width=0).move_to(FC + FS2 * np.array([x, y, 0]))
                sqr.xy = (x, y)
                heat.add(sqr)

        def hupd(m):
            t_ = tt.get_value()
            for s in m:
                w = 2 * np.sin(s.xy[0]) * np.sin(s.xy[1]) * np.exp(-2 * NU * t_)
                s.set_fill(C6 if w > 0 else C2, opacity=min(abs(w) / 2, 1) * 0.75)
        heat.add_updater(hupd)
        hupd(heat)
        self.play(FadeIn(heat), run_time=0.6)
        arrs = VGroup()
        for x in np.linspace(-np.pi + 0.4, np.pi - 0.4, 7):
            for y in np.linspace(-np.pi + 0.4, np.pi - 0.4, 7):
                arrs.add(Arrow(ORIGIN, RIGHT, buff=0, stroke_width=2.5, color=WHITE, max_tip_length_to_length_ratio=0.35))
                arrs[-1].xy = (x, y)

        def aupd(m):
            t_ = tt.get_value()
            for a_ in m:
                u, v = TG(a_.xy[0], a_.xy[1], t_)
                p = FC + FS2 * np.array([a_.xy[0], a_.xy[1], 0])
                d = 0.45 * np.array([u, v, 0])
                if np.linalg.norm(d) < 1e-3:
                    d = np.array([1e-3, 0, 0])
                a_.put_start_and_end_on(p - d / 2, p + d / 2)
        arrs.add_updater(aupd)
        aupd(arrs)
        self.play(FadeIn(arrs), run_time=0.5)
        TG1 = X("{w|ω} {eq|=} {a|2 sin x sin y} {e|e^{−2νt}}", 42, cols={"e": GOLD}).move_to([0, EQ1 - 0.2, 0])
        self.play(FadeIn(TG1), run_time=0.5)
        ebar = Rectangle(width=6.0, height=0.36, stroke_width=0, fill_color=GOLD, fill_opacity=0.85).move_to([0, EQ3, 0])
        ebar.add_updater(lambda m: m.stretch_to_fit_width(max(6.0 * np.exp(-4 * NU * tt.get_value()), 0.02), about_edge=LEFT))
        self.add(ebar)
        self.play(FadeIn(T("E(t) = E(0) e^(−4νt)", 26, GOLD).move_to([0, EQ3 + 0.55, 0])), run_time=0.4)
        self.play(tt.animate.set_value(12.0), run_time=6.0, rate_func=linear)
        heat.clear_updaters(); arrs.clear_updaters(); ebar.clear_updaters()
        self.play(FadeIn(step_tag("khớp với đẳng thức năng lượng", EQ4 - 0.2, MINT, 26)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- 2D ----------
        e = self.beat("twod")
        self.cap("Hai chiều: độ xoáy chỉ bị mang đi và khuếch tán")
        Q1 = X("{d|Dω/Dt} {eq|=} {v|νΔω}", 54, cols={"v": MINT}).move_to([0, 4.4, 0])
        self.play(FadeIn(Q1), run_time=0.6)
        show_box(self, stmt_box(Q1, "2 chiều"))
        # đỉnh độ xoáy bị khuếch tán: đường cong Gauss phẳng dần
        xs = np.linspace(-3.5, 3.5, 200)
        cur = None
        for k, s in enumerate([0.3, 0.5, 0.8, 1.2]):
            ys = np.exp(-xs ** 2 / (2 * s * s)) * 0.3 / s
            g_ = VMobject().set_points_smoothly([[x, 0.4 + 2.2 * y, 0] for x, y in zip(xs, ys)]).set_stroke(spectral(k / 4), 4)
            if cur is None:
                self.play(Create(g_), run_time=0.8)
                cur = g_
            else:
                self.play(Transform(cur, g_), run_time=0.9)
        self.play(FadeIn(T("max |ω| không tăng", 30, GOLD).move_to([0, -1.0, 0])), run_time=0.4)
        self.play(FadeIn(step_tag("⇒ nghiệm trơn tồn tại mãi mãi (2D đã giải xong)", -2.0, MINT, 26)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- kéo giãn xoáy ----------
        e = self.beat("stretch")
        self.cap("Ba chiều: thêm số hạng kéo giãn xoáy")
        Q2 = X("{d|Dω/Dt} {eq|=} {s|(ω·∇)u} {p|+} {v|νΔω}", 50, cols={"s": RED, "v": MINT}).move_to([0, 5.0, 0])
        self.play(FadeIn(Q2), run_time=0.6)
        self.play(Create(hl_box(Q2["s"], RED)), run_time=0.4)
        tube = Ellipse(width=1.6, height=0.5, stroke_color=C4, stroke_width=3).move_to([0, 3.4, 0])
        tube_b = Ellipse(width=1.6, height=0.5, stroke_color=C4, stroke_width=3).move_to([0, 1.2, 0])
        sides = VGroup(Line(tube.get_left(), tube_b.get_left(), color=C4), Line(tube.get_right(), tube_b.get_right(), color=C4))
        tub = VGroup(tube, tube_b, sides)
        self.play(Create(tub), run_time=0.6)
        spin = T("ω = 1", 30, GOLD).move_to([2.4, 2.3, 0])
        self.add(spin)
        vals = [(1.6, 1), (1.0, 2.56), (0.7, 5.2), (0.5, 10.2)]
        dots = VGroup(*[Dot(radius=0.05, color=GOLD) for _ in range(3)])
        for i, (w, om) in enumerate(vals[1:]):
            h = [3.0, 3.8, 4.5][i]
            top_y, bot_y = 2.3 + h / 2, 2.3 - h / 2
            nt = Ellipse(width=w, height=0.5 * w / 1.6, stroke_color=C4, stroke_width=3).move_to([0, top_y, 0])
            nb = Ellipse(width=w, height=0.5 * w / 1.6, stroke_color=C4, stroke_width=3).move_to([0, bot_y, 0])
            ns = VGroup(Line(nt.get_left(), nb.get_left(), color=C4), Line(nt.get_right(), nb.get_right(), color=C4))
            self.play(Transform(tub, VGroup(nt, nb, ns)), Transform(spin, T(("ω ≈ %.1f" % om).replace(".", ","), 30, GOLD).move_to([2.4, 2.3, 0])), run_time=1.0)
            arc = Arc(radius=w / 2 + 0.15, start_angle=0, angle=TAU * 0.8, color=GOLD, stroke_width=3).move_to([0, 2.3, 0])
            self.play(Rotate(arc, TAU * om / 4, about_point=np.array([0, 2.3, 0])), run_time=0.6)
            self.remove(arc)
        S2 = X("{a|ω · A} {eq|=} {b|hằng số}", 44, cols={"b": GOLD}).move_to([0, EQ1 - 0.6, 0])
        self.play(FadeIn(S2), run_time=0.5)
        self.play(FadeIn(step_tag("A giảm 10 lần ⇒ ω tăng 10 lần", EQ2 - 0.6, SOFT, 26)), run_time=0.4)
        S3 = X("{q|ω có thể bùng nổ trong thời gian hữu hạn?}", 32, cols={"q": RED}).move_to([0, EQ3 - 0.6, 0])
        fitw(S3, 8.0).move_to([0, EQ3 - 0.6, 0])
        self.play(FadeIn(S3), run_time=0.5)
        show_box(self, stmt_box(S3, "Câu hỏi mở", RED))
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rows = [("ω = ∂v/∂x − ∂u/∂y  (= 2 × tốc độ tự quay)", GOLD), ("div u = 0: diện tích, thể tích bảo toàn", SOFT),
                ("d/dt ½∫|u|² = −ν∫|∇u|² ≤ 0", MINT), ("2D: Dω/Dt = νΔω, đã giải xong", C4), ("3D: kéo giãn (ω·∇)u, còn mở", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.6) for s, c in rows]).arrange(DOWN, buff=0.65).move_to([0, 1.8, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[2], "Định lý"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("u = (x, −y):  div u = ?  ω = ?", 34, GOLD, y=-3.6), para("hình vuông nhỏ biến thành gì?", 30, INK, y=-4.6))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
