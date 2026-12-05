"""Reel gradient-descent-quadratic (chương 3, bài 03_07 Tối ưu).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching gradient_descent_quadratic.py GradientDescentQuadratic
Các phép biến đổi: xₖ₊₁ = xₖ − η f'(xₖ) = xₖ − 2ηxₖ = (1 − 2η)xₖ -> xₖ = (1 − 2η)ᵏx₀; hội tụ ⇔ 0 < η < 1;
f = ½(x² + 10y²): cập nhật tách (1 − η)x, (1 − 10η)y; η < 2/10; η* = 2/(a + b) -> (κ − 1)/(κ + 1) ≈ 0,818 (80 bước);
xoay theo vectơ riêng; quả cầu nặng: (√κ − 1)/(√κ + 1) ≈ 0,52 (29 bước).
Lời dẫn và mốc giây: vo_scripts_gradient_descent_quadratic.py.
"""
from me_kit import *
from vo_scripts_gradient_descent_quadratic import BEATS

A_, B_ = 1.0, 10.0
KAP = B_ / A_
P0 = (8.0, 2.0)


def gd_path(eta, p=P0, n=200, tol=1e-6):
    p = np.array(p, float)
    out = [p.copy()]
    while np.linalg.norm(p) > tol and len(out) <= n:
        p = p - eta * np.array([A_, B_]) * p
        out.append(p.copy())
    return out


def hb_path(p=P0, n=200, tol=1e-6):
    al = 4 / (np.sqrt(B_) + np.sqrt(A_)) ** 2
    be = ((np.sqrt(KAP) - 1) / (np.sqrt(KAP) + 1)) ** 2
    p = np.array(p, float)
    q = p.copy()
    out = [p.copy()]
    while np.linalg.norm(p) > tol and len(out) <= n:
        p, q = p - al * np.array([A_, B_]) * p + be * (p - q), p
        out.append(p.copy())
    return out


ETA_OPT = 2 / (A_ + B_)
RATE = (KAP - 1) / (KAP + 1)
RATE_HB = (np.sqrt(KAP) - 1) / (np.sqrt(KAP) + 1)
N_GD, N_HB = len(gd_path(ETA_OPT)) - 1, len(hb_path()) - 1
assert abs(abs(1 - ETA_OPT * A_) - RATE) < 1e-12 and abs(abs(1 - ETA_OPT * B_) - RATE) < 1e-12
assert N_GD == 80 and N_HB == 29 and abs(RATE - 0.818) < 1e-3 and abs(RATE_HB - 0.519) < 1e-3
for eta, f in [(0.1, 0.8), (0.4, 0.2), (0.5, 0.0), (0.9, -0.8), (1.1, -1.2)]:
    assert abs((1 - 2 * eta) - f) < 1e-12
assert abs(2 / 8 - 0.25) < 1e-12 and abs(2 / (2 + 8) - 0.2) < 1e-12

EQ1, EQ2, EQ3, EQ4 = -1.4, -2.6, -3.8, -5.0
PC = np.array([0, 2.4, 0])   # gốc toạ độ hình
SX = 0.42


def m2(p):
    return PC + np.array([SX * p[0], SX * p[1], 0])


def stmt_box(m, label="Định lý", color=GOLD):
    r = SurroundingRectangle(m, color=color, buff=0.28, corner_radius=0.12, stroke_width=3)
    r.set_fill(color, opacity=0.07)
    g = SurroundingRectangle(m, color=color, buff=0.34, corner_radius=0.14, stroke_width=11).set_stroke(opacity=0.2)
    tag = T(label, 22, BLACK, weight=BOLD)
    bg = RoundedRectangle(width=tag.width + 0.3, height=0.42, corner_radius=0.1, stroke_width=0, fill_color=color, fill_opacity=1)
    bg.move_to(r.get_corner(UL) + np.array([bg.width / 2 + 0.2, 0, 0]))
    tag.move_to(bg)
    return VGroup(g, r, bg, tag)


def show_box(scene, sb, rt=0.7):
    scene.play(Create(sb[0]), Create(sb[1]), FadeIn(sb[2]), FadeIn(sb[3]), run_time=rt)


def num(v, d=2):
    return ("%.*f" % (d, v)).replace(".", ",").replace("-", "−")


class GradientDescentQuadratic(BeatScene):
    TITLE = "Gradient trên hàm bậc hai: mỗi bước là một phép nhân"
    VO = {n: s for _, n, s in BEATS}

    # parabol 1D: x ∈ [−3, 3], y = x²
    def par_pt(self, x):
        return np.array([1.25 * x, 0.5 * x * x + 0.3, 0])

    def parabola(self):
        c = ParametricFunction(lambda t: self.par_pt(t), t_range=[-2.6, 2.6], stroke_width=4).set_color(color=[C6, C4, C2, C4, C6])
        return c

    def run_ball(self, eta, x0, steps, color, rt=0.45, trail=True):
        x = x0
        ball = glow_dot(self.par_pt(x), color, radius=0.09, halo=0.35)
        self.play(FadeIn(ball, scale=0.5), run_time=0.3)
        marks = VGroup()
        for _ in range(steps):
            xn = x - eta * 2 * x
            if abs(xn) > 2.6:
                xn = np.sign(xn) * 2.6
                arc = ArcBetweenPoints(self.par_pt(x), self.par_pt(xn), angle=-0.6 * np.sign(xn - x) if xn != x else 0.1)
                self.play(MoveAlongPath(ball, arc), run_time=rt)
                self.play(flash(self.par_pt(xn), RED), run_time=0.4)
                break
            if abs(xn - x) > 1e-6:
                arc = ArcBetweenPoints(self.par_pt(x), self.par_pt(xn), angle=-0.6 * np.sign(xn - x))
                marks.add(Dot(self.par_pt(x), radius=0.04, color=color).set_opacity(0.6))
                self.add(marks[-1])
                self.play(MoveAlongPath(ball, arc), run_time=rt)
            x = xn
        return ball, marks

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Bước ngược hướng dốc")
        par = self.parabola().shift(UP * 1.4)
        self.par_pt_shift = UP * 1.4
        _pp = self.par_pt
        self.par_pt = lambda x: _pp(x) + UP * 1.4
        self.play(Create(par), run_time=1.0)
        self.play(FadeIn(T("f(x) = x²", 30, INK).move_to([2.9, 4.6, 0])), run_time=0.4)
        x = 2.4
        ball = glow_dot(self.par_pt(x), GOLD, radius=0.09, halo=0.35)
        self.play(FadeIn(ball, scale=0.5), run_time=0.3)
        for k in range(6):
            sl = 2 * x
            p = self.par_pt(x)
            d = np.array([1.25, 0.5 * 2 * x, 0])
            d = d / np.linalg.norm(d)
            tan = Line(p - 1.0 * d, p + 1.0 * d, color=SOFT, stroke_width=3)
            ar = Arrow(p, p + np.array([-0.5 * sl, 0, 0]) * 0.35, buff=0, color=GOLD, stroke_width=5, max_tip_length_to_length_ratio=0.3)
            self.play(Create(tan), GrowArrow(ar), run_time=0.45)
            xn = x - 0.3 * 2 * x
            arc = ArcBetweenPoints(p, self.par_pt(xn), angle=0.6)
            self.play(MoveAlongPath(ball, arc), FadeOut(tan), FadeOut(ar), run_time=0.55)
            x = xn
        self.play(flash(self.par_pt(0), GOLD), run_time=0.6)
        H = X("{a|dốc lớn} {ar|⇒} {b|bước dài}", 38, cols={"b": GOLD}).move_to([0, EQ1, 0])
        self.play(FadeIn(H), run_time=0.5)
        self.hold(e)
        self.play(FadeOut(H), FadeOut(ball), run_time=0.4)

        # ---------- công thức cập nhật ----------
        e = self.beat("update")
        self.cap("Biến đổi 1: thay đạo hàm, đặt thừa số chung")
        U1 = X("{n|x_{mới}} {eq|=} {x|x} {m|−} {eta|η}{d|f′(x)}", 50, cols={"d": GOLD}).move_to([0, -0.6, 0])
        self.play(FadeIn(U1), run_time=0.6)
        U2 = X("{n|x_{mới}} {eq|=} {x|x} {m|−} {eta|η}{d|·2x}", 50, cols={"d": GOLD}).move_to([0, -2.1, 0])
        U1b = U1.copy(); self.add(U1b)
        self.play(FadeIn(step_tag("f′(x) = 2x", -1.38)), run_time=0.3)
        morph(self, U1b, U2, hl=["d"], rt=1.2)
        U3 = X("{n|x_{mới}} {eq|=} {f|(1 − 2η)} {x|x}", 54, cols={"f": GOLD}).move_to([0, -4.0, 0])
        U2b = U2.copy(); self.add(U2b)
        self.play(FadeIn(step_tag("đặt x làm thừa số chung", -2.95)), run_time=0.3)
        morph(self, U2b, U3, hl=["m", "eta", "d"], src={"f": "d"}, rt=1.4)
        show_box(self, stmt_box(U3, "Mấu chốt"))
        self.hold(e)
        self.clear_stage(keep=[par])

        # ---------- luỹ thừa ----------
        e = self.beat("power")
        self.cap("Lặp k bước: một luỹ thừa")
        steps = VGroup(*[X(s, 38) for s in ["x_{1} = (1 − 2η)x_{0}", "x_{2} = (1 − 2η)^{2}x_{0}", "x_{3} = (1 − 2η)^{3}x_{0}"]]).arrange(DOWN, buff=0.35).move_to([0, -0.4, 0])
        for s in steps:
            self.play(FadeIn(s, shift=0.2 * UP), run_time=0.5)
        P1 = X("{x|x_{k}} {eq|=} {f|(1 − 2η)}^{k} {z|x_{0}}", 54, cols={"f": GOLD}).move_to([0, EQ3 + 0.1, 0])
        self.play(TransformFromCopy(steps, P1), run_time=1.2)
        C1 = X("{a|x_{k} → 0} {iff|⇔} {b||1 − 2η| < 1} {iff2|⇔} {c|0 < η < 1}", 38, cols={"c": GOLD}).move_to([0, EQ4 - 0.2, 0])
        fitw(C1, 8.2).move_to([0, EQ4 - 0.2, 0])
        self.play(FadeIn(C1), run_time=0.7)
        show_box(self, stmt_box(C1, "Định lý"))
        self.hold(e)
        self.clear_stage(keep=[par])

        # ---------- các chế độ ----------
        e = self.beat("regimes")
        self.cap("Năm giá trị η, năm kiểu chuyển động")
        rowsY = [0.0, -0.9, -1.8, -2.7, -3.6]
        cases = [(0.1, "lăn chậm", C4), (0.4, "nhanh", C3), (0.5, "một bước tới đáy", GOLD), (0.9, "nhảy qua lại, vẫn hội tụ", C5), (1.1, "văng ra xa", RED)]
        for (eta, desc, col), y in zip(cases, rowsY):
            lab = X("{e|η = %s}{c|:} {f|1 − 2η = %s}" % (num(eta, 1), num(1 - 2 * eta, 1)), 32, cols={"f": col}).move_to([-0.2, y, 0])
            lab.align_to([-3.9, 0, 0], LEFT)
            d = T(desc, 22, col).move_to([2.6, y, 0])
            self.play(FadeIn(lab), run_time=0.4)
            ball, marks = self.run_ball(eta, 2.4, 8 if eta < 0.3 else 6, col, rt=0.42 if eta != 0.1 else 0.32)
            self.play(FadeIn(d), run_time=0.3)
            self.play(FadeOut(ball), FadeOut(marks), run_time=0.3)
        # biểu đồ |xₖ| 
        self.hold(e)
        self.clear_stage()

        # ---------- 2D ----------
        e = self.beat("twod")
        self.cap("Hai chiều: f = ½(x² + 10y²)")
        lv = [0.5, 2, 4.5, 8, 12.5, 18, 24.5, 32]
        ells = VGroup(*[Ellipse(width=2 * SX * np.sqrt(2 * c / A_), height=2 * SX * np.sqrt(2 * c / B_), stroke_width=2).set_color(spectral(i / 8)).move_to(PC) for i, c in enumerate(lv)])
        self.play(LaggedStart(*[Create(el) for el in ells], lag_ratio=0.12), run_time=2.0)
        self.add(ells)
        G1 = X("{g|∇f} {eq|=} {lp|(}{a|x}{c|,} {b|10y}{rp|)}", 44, cols={"a": C4, "b": C6}).move_to([0, EQ1, 0])
        self.play(FadeIn(G1), run_time=0.6)
        G2 = VGroup(X("{x|x_{mới}} {eq|=} {f|(1 − η)} {z|x}", 42, cols={"f": C4}),
                    X("{y|y_{mới}} {eq|=} {f|(1 − 10η)} {z|y}", 42, cols={"f": C6})).arrange(DOWN, buff=0.4).move_to([0, EQ3 + 0.3, 0])
        self.play(TransformFromCopy(G1["a"], G2[0]["f"]), TransformFromCopy(G1["b"], G2[1]["f"]),
                  FadeIn(G2[0]["x"]), FadeIn(G2[0]["eq"]), FadeIn(G2[0]["z"]), FadeIn(G2[1]["y"]), FadeIn(G2[1]["eq"]), FadeIn(G2[1]["z"]), run_time=1.4)
        self.play(Create(hl_box(G2[0]["f"], C4)), Create(hl_box(G2[1]["f"], C6)), run_time=0.6)
        self.play(FadeIn(step_tag("hai hướng độc lập, mỗi hướng một thừa số", EQ4 - 0.2)), run_time=0.4)
        # mũi tên gradient tại vài điểm
        for p in [(6, 1.5), (-5, -1.2), (2, -2.2)]:
            g = np.array([A_ * p[0], B_ * p[1]])
            g = g / np.linalg.norm(g)
            ar = Arrow(m2(p), m2(p) - 0.9 * np.array([g[0], g[1], 0]), buff=0, color=GOLD, stroke_width=5)
            self.play(GrowArrow(ar), flash(m2(p), GOLD, r_max=0.3), run_time=0.5)
        self.hold(e)
        self.clear_stage(keep=[ells])

        # ---------- zigzag ----------
        e = self.beat("zigzag")
        self.cap("η gần 2/10: zigzag dọc thung lũng")
        Z1 = X("{a||1 − 10η| < 1} {ar|⇒} {b|η < 2/10}", 44, cols={"b": GOLD}).move_to([0, EQ1, 0])
        self.play(FadeIn(Z1), run_time=0.6)
        show_box(self, stmt_box(Z1, "Điều kiện"))
        path = gd_path(0.18, n=40)
        pts = [m2(p) for p in path]
        trail = VMobject().set_points_as_corners([pts[0], pts[0]]).set_stroke(GOLD, 3)
        self.add(trail)
        ball = glow_dot(pts[0], GOLD, radius=0.09, halo=0.35)
        self.play(FadeIn(ball), run_time=0.3)
        info = None
        for k in range(1, 26):
            nt = VMobject().set_points_as_corners(pts[:k + 1]).set_stroke(GOLD, 3)
            self.play(ball.animate.move_to(pts[k]), Transform(trail, nt), run_time=0.32 if k < 10 else 0.2)
        fx = X("{a|theo x: ×0,82 mỗi bước} {s|·} {b|theo y: ×(−0,8)}", 30, cols={"a": C4, "b": C6}).move_to([0, EQ2, 0])
        fitw(fx, 8.4).move_to([0, EQ2, 0])
        self.play(FadeIn(fx), run_time=0.5)
        self.play(FadeIn(step_tag("thừa số theo x gần 1 ⇒ tiến chậm", EQ3, SOFT, 26)), run_time=0.4)
        self.hold(e)
        self.clear_stage(keep=[ells])

        # ---------- tốc độ ----------
        e = self.beat("rate")
        self.cap("η tốt nhất: hai thừa số bằng nhau về độ lớn")
        R1 = X("{e|η*} {eq|=} {f|2//λ_{min} + λ_{max}} {eq2|=} {v|2//11}", 40, cols={"v": GOLD}).move_to([0, -0.7, 0])
        self.play(FadeIn(R1), run_time=0.6)
        R2 = X("{a||1 − η*·1|} {eq|=} {b||1 − η*·10|} {eq2|=} {r|9//11}", 40, cols={"r": GOLD}).move_to([0, -2.2, 0])
        self.play(FadeIn(R2), run_time=0.6)
        R3 = X("{r|thừa số} {eq|=} {k|κ − 1//κ + 1} {eq2|≈} {v|0,818}", 46, cols={"k": GOLD, "v": GOLD}).move_to([0, -3.9, 0])
        R2b = R2.copy(); self.add(R2b)
        morph(self, R2b, R3, hl=["r"], src={"k": "r", "v": "r"}, rt=1.3)
        show_box(self, stmt_box(R3, "Định lý"))
        self.play(FadeIn(step_tag("κ = λmax / λmin = 10 (số điều kiện)", -5.2, SOFT, 26)), run_time=0.4)
        path = gd_path(ETA_OPT)
        pts = [m2(p) for p in path]
        tr = VMobject().set_points_as_corners(pts[:40]).set_stroke(MINT, 3)
        self.play(Create(tr), run_time=2.0)
        cnt = T("%d bước để sai số giảm 10⁶ lần" % N_GD, 28, MINT).move_to([0, -6.3, 0])
        self.play(FadeIn(cnt), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- xoay ----------
        e = self.beat("rotate")
        self.cap("Hàm bậc hai bất kỳ: xoay về trục vectơ riêng")
        th = 0.6
        rot = VGroup(*[Ellipse(width=2 * SX * np.sqrt(2 * c / A_), height=2 * SX * np.sqrt(2 * c / B_), stroke_width=2).set_color(spectral(i / 8)).move_to(PC) for i, c in enumerate(lv)])
        rot.rotate(th, about_point=PC)
        self.play(LaggedStart(*[Create(el) for el in rot], lag_ratio=0.1), run_time=1.6)
        v1 = Arrow(PC, PC + 2.6 * np.array([np.cos(th), np.sin(th), 0]), buff=0, color=C4, stroke_width=5)
        v2 = Arrow(PC, PC + 1.4 * np.array([-np.sin(th), np.cos(th), 0]), buff=0, color=C6, stroke_width=5)
        self.play(GrowArrow(v1), GrowArrow(v2), run_time=0.7)
        self.play(FadeIn(T("v₁ (λ nhỏ)", 22, C4).next_to(v1.get_end(), RIGHT, buff=0.1)), FadeIn(T("v₂ (λ lớn)", 22, C6).next_to(v2.get_end(), UP, buff=0.1)), run_time=0.4)
        Q1 = X("{f|f} {eq|=} {h|½ xᵀAx}", 44).move_to([0, EQ1, 0])
        self.play(FadeIn(Q1), run_time=0.5)
        self.play(Rotate(VGroup(rot, v1, v2), -th, about_point=PC), run_time=2.0)
        Q2 = X("{x|x} {eq|=} {a|c₁v₁} {p|+} {b|c₂v₂} {ar|⇒} {c|cᵢ ← (1 − ηλᵢ)cᵢ}", 36, cols={"c": GOLD}).move_to([0, EQ2, 0])
        fitw(Q2, 8.4).move_to([0, EQ2, 0])
        self.play(FadeIn(Q2), run_time=0.6)
        show_box(self, stmt_box(Q2, "Định lý"))
        self.play(FadeIn(step_tag("hội tụ ⇔ 0 < η < 2/λmax", EQ3 - 0.2, GOLD, 30)), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- quán tính ----------
        e = self.beat("momentum")
        self.cap("Quả cầu nặng: thêm quán tính")
        self.play(FadeIn(ells), run_time=0.6)
        M1 = X("{n|x_{k+1}} {eq|=} {x|x_{k} − α∇f} {p|+} {m|β(x_{k} − x_{k−1})}", 34, cols={"m": MINT}).move_to([0, EQ1, 0])
        fitw(M1, 8.4).move_to([0, EQ1, 0])
        self.play(FadeIn(M1), run_time=0.6)
        self.play(Create(hl_box(M1["m"], MINT)), run_time=0.4)
        pg = [m2(p) for p in gd_path(ETA_OPT)]
        ph = [m2(p) for p in hb_path()]
        bg_ = glow_dot(pg[0], C6, radius=0.08, halo=0.3)
        bh = glow_dot(ph[0], MINT, radius=0.08, halo=0.3)
        tg = VMobject().set_points_as_corners([pg[0], pg[0]]).set_stroke(C6, 3)
        th_ = VMobject().set_points_as_corners([ph[0], ph[0]]).set_stroke(MINT, 3)
        self.add(tg, th_)
        self.play(FadeIn(bg_), FadeIn(bh), run_time=0.3)
        cg = T("gradient: 0", 26, C6).move_to([-2.0, EQ2, 0])
        ch = T("quán tính: 0", 26, MINT).move_to([2.0, EQ2, 0])
        self.add(cg, ch)
        for k in range(1, 31):
            kg, kh = min(k, len(pg) - 1), min(k, len(ph) - 1)
            ncg = T("gradient: %d" % k, 26, C6).move_to(cg)
            nch = T("quán tính: %d" % kh, 26, MINT).move_to(ch)
            self.play(bg_.animate.move_to(pg[kg]), bh.animate.move_to(ph[kh]),
                      Transform(tg, VMobject().set_points_as_corners(pg[:kg + 1]).set_stroke(C6, 3)),
                      Transform(th_, VMobject().set_points_as_corners(ph[:kh + 1]).set_stroke(MINT, 3)),
                      Transform(cg, ncg), Transform(ch, nch), run_time=0.22)
        self.play(flash(PC, MINT), run_time=0.5)
        M2 = X("{k|√κ − 1//√κ + 1} {eq|≈} {v|0,52}", 44, cols={"v": MINT}).move_to([0, EQ3 - 0.2, 0])
        self.play(FadeIn(M2), run_time=0.6)
        show_box(self, stmt_box(M2, "Tốc độ", MINT))
        M3 = X("{a|%d bước} {vs|thay vì} {b|%d bước}" % (N_HB, N_GD), 36, cols={"a": MINT, "b": C6}).move_to([0, EQ4 - 0.6, 0])
        self.play(FadeIn(M3), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rows = [("x ← (1 − ηλ)x theo từng hướng riêng", INK), ("hội tụ ⇔ 0 < η < 2/λmax", GOLD),
                ("thừa số tốt nhất (κ − 1)/(κ + 1)", SOFT), ("quán tính: (√κ − 1)/(√κ + 1)", MINT), ("κ lớn ⇒ zigzag, chậm", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.6) for s, c in rows]).arrange(DOWN, buff=0.65).move_to([0, 1.8, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Định lý"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("f = x² + 4y²", 40, GOLD, y=-3.6), para("η lớn nhất còn hội tụ? η tốt nhất?", 30, INK, y=-4.6))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
