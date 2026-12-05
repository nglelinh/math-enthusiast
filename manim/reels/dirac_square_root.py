"""Reel dirac-square-root (chương 6, bài 06_26 Spinor, đại số Clifford và phương trình Dirac).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching dirac_square_root.py DiracSquareRoot
Các phép biến đổi: (ax + by)² = a²x² + (ab + ba)xy + b²y² → a² = b² = 1, ab + ba = 0; σ₁σ₂ = iσ₃, σ₂σ₁ = −iσ₃;
σ₁σ₃ = −σ₃σ₁ (hai phép quay ngược chiều); D = σ₁∂x + σ₂∂y + σ₃∂z → D² = Δ; E² = p² + m² → E = αp + βm;
U_z(θ) = diag(e^{−iθ/2}, e^{iθ/2}), U(2π) = −I; E = ±√(p² + m²). Lời dẫn và mốc giây: vo_scripts_dirac_square_root.py.
"""
from me_kit import *
from vo_scripts_dirac_square_root import BEATS

S1 = np.array([[0, 1], [1, 0]], dtype=complex)
S2 = np.array([[0, -1j], [1j, 0]])
S3 = np.array([[1, 0], [0, -1]], dtype=complex)
I2 = np.eye(2)
assert np.allclose(S1 @ S2, 1j * S3) and np.allclose(S2 @ S1, -1j * S3) and np.allclose(S1 @ S2 + S2 @ S1, 0)
assert all(np.allclose(s @ s, I2) for s in (S1, S2, S3))
assert np.allclose(S1 @ S3 + S3 @ S1, 0)
R1, R3 = S1.real, S3.real
assert np.allclose(R3 @ R1, [[0, 1], [-1, 0]]) and np.allclose(R1 @ R3, [[0, -1], [1, 0]])
EQ1, EQ2, EQ3, TAG_Y = -2.0, -3.3, -4.6, -5.9


def TS(s, size=32, color=INK):
    return fitw(X(s, size, color), 8.2)


def mat(rows, size=40, color=INK, colw=0.9, rowh=0.62, colors=None):
    g = VGroup()
    for i, row in enumerate(rows):
        for j, s in enumerate(row):
            c = colors[i][j] if colors else color
            g.add(T(s, size, c).move_to([j * colw, -i * rowh, 0]))
    g.move_to(ORIGIN)
    h = g.height + 0.3
    w = g.width + 0.35
    lb = VMobject().set_points_as_corners([[-w / 2 + 0.12, h / 2, 0], [-w / 2, h / 2, 0], [-w / 2, -h / 2, 0], [-w / 2 + 0.12, -h / 2, 0]])
    rb = VMobject().set_points_as_corners([[w / 2 - 0.12, h / 2, 0], [w / 2, h / 2, 0], [w / 2, -h / 2, 0], [w / 2 - 0.12, -h / 2, 0]])
    return VGroup(g, lb.set_stroke(color, 2.5), rb.set_stroke(color, 2.5))


def f2(v):
    return ("%.2f" % (0.0 if abs(v) < 0.005 else v)).replace(".", ",")


class DiracSquareRoot(BeatScene):
    TITLE = "Căn bậc hai của x² + y²: từ Pauli đến Dirac"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Tìm a, b để (ax + by)² = x² + y²")
        H1 = X("{l|(ax + by)²} {eq|=} {r|x² + y²} {q|?}", 60, cols={"l": GOLD, "r": C4, "q": RED}).move_to([0, 3.6, 0])
        self.play(FadeIn(H1, scale=1.1), run_time=0.8)
        # thử vài cặp số (a, b): đồ thị của (ax+by)² và x²+y² theo góc
        ox, oy = 0.0, 0.4
        circ = Circle(radius=1.6, color=C4, stroke_width=3).move_to([ox, oy, 0])
        self.play(Create(circ), run_time=0.8)
        lab = T("x² + y² = 1 trên đường tròn", 22, C4).move_to([0, -1.6, 0])
        self.play(FadeIn(lab), run_time=0.4)
        ab = ValueTracker(0.0)

        def shape():
            t = ab.get_value()
            a, b = np.cos(t), np.sin(t)
            pts = []
            for th in np.linspace(0, 2 * PI, 200):
                r = 1.6 * (a * np.cos(th) + b * np.sin(th)) ** 2
                pts.append([ox + r * np.cos(th), oy + r * np.sin(th), 0])
            return VMobject().set_points_as_corners(pts).set_stroke(GOLD, 3)
        sh = always_redraw(shape)
        rd = always_redraw(lambda: T("a = %s,  b = %s" % (f2(np.cos(ab.get_value())), f2(np.sin(ab.get_value()))), 26, GOLD).move_to([0, -2.3, 0]))
        self.add(sh, rd)
        self.play(ab.animate.set_value(2 * PI), run_time=7.0, rate_func=linear)
        sh.clear_updaters(); rd.clear_updaters()
        no = T("số thực: (ax + by)² luôn là hình số 8, không bao giờ là đường tròn", 24, RED).move_to([0, -3.2, 0])
        self.play(FadeIn(fitw(no, 8.3)), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- khai triển ----------
        e = self.beat("expand")
        self.cap("Biến đổi 1: khai triển, đòi hỏi ab + ba = 0")
        o = np.array([-1.7, 1.0, 0])
        A, B = 2.0, 1.4
        sqa = Square(A, stroke_color=GOLD, fill_color=GOLD, fill_opacity=0.35).move_to(o + np.array([A / 2, B + A / 2, 0]))
        sqb = Square(B, stroke_color=C4, fill_color=C4, fill_opacity=0.35).move_to(o + np.array([A + B / 2, B / 2, 0]))
        r1 = Rectangle(width=B, height=A, stroke_color=RED, fill_color=RED, fill_opacity=0.3).move_to(o + np.array([A + B / 2, B + A / 2, 0]))
        r2 = Rectangle(width=A, height=B, stroke_color=RED, fill_color=RED, fill_opacity=0.3).move_to(o + np.array([A / 2, B / 2, 0]))
        tl = VGroup(T("a²x²", 28, GOLD).move_to(sqa), T("b²y²", 26, C4).move_to(sqb), T("ab·xy", 22, RED).move_to(r1), T("ba·xy", 22, RED).move_to(r2))
        self.play(LaggedStart(FadeIn(sqa), FadeIn(r1), FadeIn(r2), FadeIn(sqb), lag_ratio=0.3), run_time=1.6)
        self.play(FadeIn(tl), run_time=0.6)
        X1 = X("{l|(ax + by)²} {eq|=} {a|a²x²} {p|+} {c|(ab + ba)xy} {p2|+} {b|b²y²}", 44, cols={"a": GOLD, "b": C4, "c": RED}).move_to([0, EQ1, 0])
        fitw(X1, 8.4).move_to([0, EQ1, 0])
        self.play(TransformFromCopy(tl, X1), run_time=1.4)
        self.play(Create(hl_box(X1["c"], RED)), run_time=0.5)
        X2 = X("{a|a² = 1} {s|,} {b|b² = 1} {s2|,} {c|ab + ba = 0}", 46, cols={"a": GOLD, "b": C4, "c": RED}).move_to([0, EQ2, 0])
        self.play(TransformFromCopy(X1, X2), run_time=1.3)
        self.play(r1.animate.set_opacity(0.05), r2.animate.set_opacity(0.05), run_time=0.8)
        X3 = X("{n|số thực:} {c|ab + ba = 2ab = 0} {ar|⇒} {z|a = 0 hoặc b = 0}", 38, cols={"c": RED, "z": RED}).move_to([0, EQ3, 0])
        fitw(X3, 8.4).move_to([0, EQ3, 0])
        self.play(FadeIn(X3), run_time=0.7)
        self.hold(e)
        self.clear_stage()

        # ---------- Pauli ----------
        e = self.beat("pauli")
        self.cap("Biến đổi 2: dùng ma trận, phép nhân không giao hoán")
        m1 = mat([["0", "1"], ["1", "0"]], 40, GOLD)
        m2 = mat([["0", "−i"], ["i", "0"]], 40, C4)
        m3 = mat([["i", "0"], ["0", "−i"]], 40, MINT)
        row = VGroup(T("σ₁σ₂ =", 40, INK), m1, m2, T("=", 40, INK), m3).arrange(RIGHT, buff=0.25).move_to([0, 4.0, 0])
        self.play(FadeIn(row[0]), FadeIn(m1), FadeIn(m2), FadeIn(row[3]), run_time=0.8)
        res_entries = m3[0]
        self.play(FadeIn(m3[1:]), run_time=0.3)
        for i in range(2):
            for j in range(2):
                rr = SurroundingRectangle(VGroup(m1[0][2 * i], m1[0][2 * i + 1]), color=GOLD, buff=0.08)
                cc_ = SurroundingRectangle(VGroup(m2[0][j], m2[0][2 + j]), color=C4, buff=0.08)
                self.play(Create(rr), Create(cc_), run_time=0.35)
                self.play(FadeIn(res_entries[2 * i + j], scale=1.4), flash(res_entries[2 * i + j].get_center(), MINT, r_max=0.4), run_time=0.45)
                self.play(FadeOut(rr), FadeOut(cc_), run_time=0.2)
        n1 = mat([["0", "−i"], ["i", "0"]], 40, C4)
        n2 = mat([["0", "1"], ["1", "0"]], 40, GOLD)
        n3 = mat([["−i", "0"], ["0", "i"]], 40, RED)
        row2 = VGroup(T("σ₂σ₁ =", 40, INK), n1, n2, T("=", 40, INK), n3).arrange(RIGHT, buff=0.25).move_to([0, 2.1, 0])
        self.play(FadeIn(row2), run_time=1.0)
        self.play(Indicate(m3, color=MINT), Indicate(n3, color=RED), run_time=1.0)
        P1 = X("{a|σ₁σ₂} {p|+} {b|σ₂σ₁} {eq|=} {z|0}", 58, cols={"a": MINT, "b": RED, "z": GOLD}).move_to([0, EQ1, 0])
        self.play(TransformFromCopy(VGroup(m3, n3), P1), run_time=1.3)
        self.play(Create(hl_box(P1, GOLD, 0.2)), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- bình phương ----------
        e = self.beat("square")
        self.cap("Kiểm tra: σ₁² = σ₂² = σ₃² = I")
        sq = VGroup()
        for k, (M, nm, c) in enumerate([((["0", "1"], ["1", "0"]), "σ₁", GOLD), ((["0", "−i"], ["i", "0"]), "σ₂", C4), ((["1", "0"], ["0", "−1"]), "σ₃", C6)]):
            mm = mat([M[0], M[1]], 34, c)
            rowk = VGroup(T(nm + "² =", 34, c), mm, T("²", 30, c), T("=", 34, INK), mat([["1", "0"], ["0", "1"]], 34, INK)).arrange(RIGHT, buff=0.2)
            rowk[2].next_to(mm, UR, buff=0.0).shift(DOWN * 0.15)
            rowk.move_to([0, 4.4 - 1.6 * k, 0])
            sq.add(rowk)
        for r_ in sq:
            self.play(FadeIn(r_[:3]), run_time=0.5)
            self.play(FadeIn(r_[3:]), flash(r_[4].get_center(), r_[0].get_color(), r_max=0.6), run_time=0.6)
        Q1 = X("{l|(σ₁x + σ₂y)²} {eq|=} {r|(x² + y²)·I}", 52, cols={"l": GOLD, "r": C4}).move_to([0, EQ2, 0])
        self.play(FadeIn(Q1), run_time=0.8)
        self.play(Create(hl_box(Q1, GOLD, 0.2)), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- hình ảnh ----------
        e = self.beat("picture")
        self.cap("Phản giao hoán bằng hình: thứ tự đổi, kết quả đổi dấu")
        U = 0.85

        def fshape(c0, color):
            pts = [[-0.4, -0.8], [-0.4, 0.8], [0.5, 0.8]]
            arm = [[-0.4, 0.1], [0.3, 0.1]]
            mk = lambda P: VMobject().set_points_as_corners([c0 + U * np.array([p[0], p[1], 0]) for p in P]).set_stroke(color, 6)
            return VGroup(mk(pts), mk(arm))

        def lin(M, c0):
            def f(p):
                q = (p - c0) / U
                r = M @ q[:2]
                return c0 + U * np.array([r[0], r[1], 0])
            return f
        cL, cR = np.array([-2.1, 2.3, 0]), np.array([2.1, 2.3, 0])
        axes = VGroup(*[VGroup(Line(c + LEFT * 1.4, c + RIGHT * 1.4, color=DIM, stroke_width=1.5),
                               Line(c + DOWN * 1.4, c + UP * 1.4, color=DIM, stroke_width=1.5),
                               DashedLine(c + 1.2 * DL, c + 1.2 * UR, color=DIM, stroke_width=1.2).set_opacity(0.5)) for c in (cL, cR)])
        fL, fR = fshape(cL, GOLD), fshape(cR, C4)
        ghost = VGroup(fshape(cL, DIM).set_stroke(opacity=0.35), fshape(cR, DIM).set_stroke(opacity=0.35))
        self.play(FadeIn(axes), FadeIn(ghost), Create(fL), Create(fR), run_time=1.0)
        tL = T("σ₁ trước, rồi σ₃", 24, GOLD).move_to(cL + DOWN * 1.8)
        tR = T("σ₃ trước, rồi σ₁", 24, C4).move_to(cR + DOWN * 1.8)
        self.play(FadeIn(tL), FadeIn(tR), run_time=0.4)
        self.play(fL.animate.apply_function(lin(R1, cL)), fR.animate.apply_function(lin(R3, cR)), run_time=2.0)
        self.wait(0.4)
        self.play(fL.animate.apply_function(lin(R3, cL)), fR.animate.apply_function(lin(R1, cR)), run_time=2.0)
        arcs = VGroup(CurvedArrow(cL + np.array([0.9, 0.9, 0]), cL + np.array([0.9, -0.9, 0]), angle=-PI / 2, color=GOLD),
                      CurvedArrow(cR + np.array([0.9, -0.9, 0]), cR + np.array([0.9, 0.9, 0]), angle=PI / 2, color=C4))
        self.play(Create(arcs), run_time=0.8)
        rl = VGroup(T("quay −90°", 24, GOLD).move_to(cL + DOWN * 2.4), T("quay +90°", 24, C4).move_to(cR + DOWN * 2.4))
        self.play(FadeIn(rl), run_time=0.4)
        P2 = X("{a|σ₃σ₁} {eq|=} {m|−} {b|σ₁σ₃}", 58, cols={"a": GOLD, "b": C4, "m": RED}).move_to([0, EQ2, 0])
        self.play(FadeIn(P2), run_time=0.7)
        self.play(Create(hl_box(P2, GOLD, 0.2)), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- Laplace ----------
        e = self.beat("laplace")
        self.cap("Biến đổi 3: D² = Δ, các số hạng chéo triệt tiêu")
        cc = {"a": GOLD, "b": C4, "c": C6}
        L1 = X("{D|D} {eq|=} {a|σ₁∂_{x}} {p|+} {b|σ₂∂_{y}} {p2|+} {c|σ₃∂_{z}}", 50, cols=cc).move_to([0, 4.6, 0])
        self.play(FadeIn(L1), run_time=0.8)
        L2 = X("{D|D²} {eq|=} {a|σ₁²∂_{x}²} {p|+} {b|σ₂²∂_{y}²} {p2|+} {c|σ₃²∂_{z}²}", 46, cols=cc).move_to([0, 3.3, 0])
        self.play(TransformFromCopy(L1, L2), run_time=1.3)
        cross = VGroup(*[TS(s, 32, RED) for s in ("+ (σ₁σ₂ + σ₂σ₁) ∂_{x}∂_{y}", "+ (σ₂σ₃ + σ₃σ₂) ∂_{y}∂_{z}", "+ (σ₃σ₁ + σ₁σ₃) ∂_{z}∂_{x}")]).arrange(DOWN, buff=0.25).move_to([0, 1.5, 0])
        self.play(LaggedStart(*[FadeIn(c_) for c_ in cross], lag_ratio=0.3), run_time=1.2)
        zs = VGroup(*[T("= 0", 30, GOLD).next_to(c_, RIGHT, buff=0.15) for c_ in cross])
        strikes = VGroup(*[Line(c_.get_left(), c_.get_right(), color=RED, stroke_width=4) for c_ in cross])
        for c_, z_, s_ in zip(cross, zs, strikes):
            self.play(Create(s_), flash(c_.get_center(), RED, r_max=0.6), run_time=0.5)
        self.play(cross.animate.set_opacity(0.25), strikes.animate.set_opacity(0.4), run_time=0.4)
        L3 = X("{D|D²} {eq|=} {a|∂_{x}²} {p|+} {b|∂_{y}²} {p2|+} {c|∂_{z}²} {e2|=} {L|Δ}", 54, cols=dict(cc, L=MINT)).move_to([0, EQ1, 0])
        self.play(TransformFromCopy(L2, L3), run_time=1.3)
        self.play(Create(hl_box(L3, MINT, 0.2)), run_time=0.5)
        Dm = mat([["∂z", "∂x − i∂y"], ["∂x + i∂y", "−∂z"]], 32, SOFT, colw=2.0)
        Dl = VGroup(T("D =", 34, SOFT), Dm).arrange(RIGHT, buff=0.2).move_to([0, -3.7, 0])
        self.play(FadeIn(Dl), run_time=0.7)
        tg = step_tag("D là “căn bậc hai” của toán tử Laplace", TAG_Y)
        self.play(FadeIn(tg), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- Dirac ----------
        e = self.beat("dirac")
        self.cap("Biến đổi 4: Dirac lấy căn của E² = p² + m²")
        E1 = X("{E|E²} {eq|=} {a|p²} {p|+} {b|m²}", 58, cols={"a": GOLD, "b": C4}).move_to([0, 4.4, 0])
        self.play(FadeIn(E1), run_time=0.6)
        E2 = X("{E|E} {eq|=} {a|αp} {p|+} {b|βm}", 58, cols={"a": GOLD, "b": C4}).move_to([0, 3.1, 0])
        self.play(TransformFromCopy(E1, E2), run_time=1.2)
        E3 = X("{E|E²} {eq|=} {a|α²p²} {p|+} {c|(αβ + βα)pm} {p2|+} {b|β²m²}", 46, cols={"a": GOLD, "b": C4, "c": RED}).move_to([0, 1.8, 0])
        fitw(E3, 8.4).move_to([0, 1.8, 0])
        self.play(TransformFromCopy(E2, E3), run_time=1.3)
        self.play(Create(hl_box(E3["c"], RED)), run_time=0.5)
        E4 = X("{a|α² = β² = 1} {s|,} {c|αβ + βα = 0}", 48, cols={"a": GOLD, "c": RED}).move_to([0, 0.5, 0])
        self.play(TransformFromCopy(E3, E4), run_time=1.2)
        tg = step_tag("3 chiều không gian: cần 4 ma trận (α₁, α₂, α₃, β) ⇒ nhỏ nhất 4 × 4", -0.6, SOFT, 24)
        self.play(FadeIn(tg), run_time=0.5)
        cells = VGroup()
        for i in range(4):
            for j in range(4):
                sqc = Square(0.62, stroke_color=spectral((i * 4 + j) / 16), stroke_width=2, fill_color=spectral((i * 4 + j) / 16), fill_opacity=0.25)
                sqc.move_to([-2.6 + 0.7 * j, -2.4 - 0.7 * i, 0])
                cells.add(sqc)
        self.play(LaggedStart(*[FadeIn(c_, scale=0.6) for c_ in cells], lag_ratio=0.04), run_time=1.6)
        psi = VGroup(*[T(s, 30, spectral(k / 4)) for k, s in enumerate(["ψ₁", "ψ₂", "ψ₃", "ψ₄"])]).arrange(DOWN, buff=0.28).move_to([1.6, -3.45, 0])
        brk = VGroup(T("ψ =", 32, INK).next_to(psi, LEFT, buff=0.3))
        self.play(FadeIn(psi), FadeIn(brk), run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- spin 720° ----------
        e = self.beat("spin")
        self.cap("Quay 360°: spinor đổi dấu; quay 720° mới trở lại")
        th = ValueTracker(0.0)
        cA, cB = np.array([-2.1, 2.6, 0]), np.array([2.1, 2.6, 0])
        rA = 1.3
        ringA = Circle(radius=rA, color=DIM, stroke_width=2).move_to(cA)
        ringB = Circle(radius=rA, color=DIM, stroke_width=2).move_to(cB)
        axB = VGroup(Line(cB + LEFT * 1.6, cB + RIGHT * 1.6, color=DIM, stroke_width=1.2), Line(cB + DOWN * 1.6, cB + UP * 1.6, color=DIM, stroke_width=1.2))
        lA, lB = T("vật quay góc θ", 24, GOLD).move_to(cA + DOWN * 1.9), T("pha e^(−iθ/2) của spinor", 24, C4).move_to(cB + DOWN * 1.9)
        self.play(FadeIn(VGroup(ringA, ringB, axB, lA, lB)), run_time=0.6)
        arr = always_redraw(lambda: Arrow(cA, cA + rA * np.array([np.cos(th.get_value()), np.sin(th.get_value()), 0]), buff=0, color=GOLD, stroke_width=5))
        ph = always_redraw(lambda: glow_dot(cB + rA * np.array([np.cos(-th.get_value() / 2), np.sin(-th.get_value() / 2), 0]), C4, radius=0.07, halo=0.25))
        trB = always_redraw(lambda: Arc(radius=rA, start_angle=0, angle=-th.get_value() / 2 if th.get_value() > 1e-3 else -1e-3, arc_center=cB, color=C4, stroke_width=4))
        rd = always_redraw(lambda: T("θ = %d°" % round(np.degrees(th.get_value())), 30, INK).move_to([0, -0.2, 0]))
        self.add(arr, trB, ph, rd)
        self.play(th.animate.set_value(2 * PI), run_time=4.0, rate_func=linear)
        m1_ = T("360°: vật về chỗ cũ, spinor = −1", 28, RED).move_to([0, -1.0, 0])
        self.play(FadeIn(m1_), flash(cB + LEFT * rA, RED), run_time=0.7)
        self.wait(0.6)
        self.play(th.animate.set_value(4 * PI), run_time=4.0, rate_func=linear)
        m2_ = T("720°: spinor = +1", 28, MINT).move_to([0, -1.6, 0])
        self.play(FadeIn(m2_), flash(cB + RIGHT * rA, MINT), run_time=0.7)
        for m in (arr, trB, ph, rd):
            m.clear_updaters()
        U1 = X("{U|U_{z}(θ)} {eq|=} {d|diag(e^{−iθ/2}, e^{iθ/2})}", 44, cols={"d": C4}).move_to([0, EQ2, 0])
        self.play(FadeIn(U1), run_time=0.6)
        U2 = X("{U|U_{z}(2π)} {eq|=} {d|−I}", 52, cols={"d": RED}).move_to([0, EQ3, 0])
        self.play(TransformFromCopy(U1, U2), run_time=1.0)
        self.play(Create(hl_box(U2["d"], RED)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- positron ----------
        e = self.beat("positron")
        self.cap("Hai nhánh năng lượng: E = ±√(p² + m²)")
        o = np.array([0, 2.0, 0])
        sx, sy = 1.1, 0.9
        ax = VGroup(Line(o + LEFT * 3.8, o + RIGHT * 3.8, color=DIM), Line(o + DOWN * 3.3, o + UP * 3.3, color=DIM),
                    T("p", 22, DIM).move_to(o + RIGHT * 3.95), T("E", 22, DIM).move_to(o + UP * 3.45))
        up = VMobject().set_points_smoothly([o + np.array([sx * p, sy * np.sqrt(p * p + 1), 0]) for p in np.linspace(-3.3, 3.3, 80)]).set_stroke(GOLD, 4)
        dn = VMobject().set_points_smoothly([o + np.array([sx * p, -sy * np.sqrt(p * p + 1), 0]) for p in np.linspace(-3.3, 3.3, 80)]).set_stroke(C4, 4)
        self.play(FadeIn(ax), Create(up), run_time=1.0)
        self.play(Create(dn), run_time=1.0)
        gap = DoubleArrow(o + DOWN * sy, o + UP * sy, buff=0, color=INK, stroke_width=3)
        gl = T("khe 2m", 24, INK).next_to(gap, RIGHT, buff=0.15)
        self.play(GrowFromCenter(gap), FadeIn(gl), run_time=0.6)
        pt = ValueTracker(-2.5)
        e1 = always_redraw(lambda: glow_dot(o + np.array([sx * pt.get_value(), sy * np.sqrt(pt.get_value() ** 2 + 1), 0]), GOLD, radius=0.07, halo=0.25))
        e2 = always_redraw(lambda: glow_dot(o + np.array([-sx * pt.get_value(), -sy * np.sqrt(pt.get_value() ** 2 + 1), 0]), C4, radius=0.07, halo=0.25))
        self.add(e1, e2)
        self.play(pt.animate.set_value(2.5), run_time=4.0)
        e1.clear_updaters(); e2.clear_updaters()
        lab = VGroup(T("electron (E > 0)", 24, GOLD).move_to(o + np.array([-2.2, 2.9, 0])), T("nhánh E < 0 → positron", 24, C4).move_to(o + np.array([-1.9, -2.9, 0])))
        self.play(FadeIn(lab), run_time=0.6)
        yr = T("1932: Anderson thấy positron trong tia vũ trụ", 26, INK).move_to([0, -2.4, 0])
        self.play(FadeIn(yr), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rows = [("(ax + by)² = x² + y²  ⇔  a² = b² = 1,  ab + ba = 0", GOLD), ("σ₁σ₂ + σ₂σ₁ = 0,  σⱼ² = I", C4),
                ("D = σ₁∂_{x} + σ₂∂_{y} + σ₃∂_{z}:  D² = Δ", MINT), ("E = αp + βm:  ma trận 4 × 4, spin 1/2", SOFT), ("E = ±√(p² + m²):  phản vật chất", C6)]
        grp = VGroup(*[fitw(TS(s, 32, c), 7.6) for s, c in rows]).arrange(DOWN, buff=0.6).move_to([0, 1.8, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.4)
        self.play(Create(hl_box(grp[0])), run_time=0.6)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        q = VGroup(para("hai ma trận thực 2 × 2:  a² = b² = I", 32, INK, y=-3.6), para("ab + ba = 0   →   a = ?  b = ?", 34, GOLD, y=-4.6))
        self.play(FadeIn(q), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
