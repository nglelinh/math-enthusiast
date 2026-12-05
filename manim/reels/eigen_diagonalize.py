"""Reel eigen-diagonalize (chương 3, bài 03_03 Đại số tuyến tính trong AI).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching eigen_diagonalize.py EigenDiagonalize
Các phép biến đổi: Av = λv → (A − λI)v = 0 → det(A − λI) = 0 → (2−λ)² − 1 = (1−λ)(3−λ) → λ = 3, 1;
v₁ = (1, 1), v₂ = (−1, 1); AP = PD → A = PDP⁻¹ (xoay −45°, giãn ×3, xoay 45°); A² = PD(P⁻¹P)DP⁻¹ = PD²P⁻¹;
phương pháp luỹ thừa; Fibonacci: λ² − λ − 1 = 0 → Binet; RNN: bán kính phổ > 1 nổ, < 1 tắt.
Lời dẫn và mốc giây: vo_scripts_eigen_diagonalize.py.
"""
from me_kit import *
from vo_scripts_eigen_diagonalize import BEATS

A = np.array([[2.0, 1.0], [1.0, 2.0]])
C = np.array([0.0, 2.3, 0.0])
U = 1.0
EQ1, EQ2, EQ3, TAG_Y = -2.6, -3.8, -5.0, -6.3


def rot(deg):
    a = np.radians(deg)
    return np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])


Pm = np.array([[1.0, -1.0], [1.0, 1.0]])
Dm = np.diag([3.0, 1.0])
assert np.allclose(Pm @ Dm @ np.linalg.inv(Pm), A)
assert np.allclose(rot(45) @ Dm @ rot(-45), A)
assert np.allclose(A @ [1, 1], [3, 3]) and np.allclose(A @ [-1, 1], [-1, 1])
assert np.allclose(np.linalg.matrix_power(A, 10), Pm @ np.diag([3.0 ** 10, 1]) @ np.linalg.inv(Pm)) and 3 ** 10 == 59049
PHI, PSI = (1 + 5 ** 0.5) / 2, (1 - 5 ** 0.5) / 2
FIB = [0, 1]
while len(FIB) < 30:
    FIB.append(FIB[-1] + FIB[-2])
assert all(round((PHI ** n - PSI ** n) / 5 ** 0.5) == FIB[n] for n in range(30))
assert sorted(np.linalg.eigvals([[4, 1], [2, 3]]).round(9)) == [2, 5]


def S(v):
    return C + U * np.array([v[0], v[1], 0.0])


def lin(M):
    Mi = np.array(M, dtype=float)

    def f(p):
        q = (p - C) / U
        r = Mi @ q[:2]
        return C + U * np.array([r[0], r[1], 0.0])
    return f


def mat(rows, size=40, color=INK, colw=0.9, rowh=0.62):
    g = VGroup()
    for i, row in enumerate(rows):
        for j, s in enumerate(row):
            g.add(T(s, size, color).move_to([j * colw, -i * rowh, 0]))
    g.move_to(ORIGIN)
    h = g.height + 0.3
    w = g.width + 0.35
    lb = VMobject().set_points_as_corners([[-w / 2 + 0.12, h / 2, 0], [-w / 2, h / 2, 0], [-w / 2, -h / 2, 0], [-w / 2 + 0.12, -h / 2, 0]])
    rb = VMobject().set_points_as_corners([[w / 2 - 0.12, h / 2, 0], [w / 2, h / 2, 0], [w / 2, -h / 2, 0], [w / 2 - 0.12, -h / 2, 0]])
    return VGroup(g, lb.set_stroke(color, 2.5), rb.set_stroke(color, 2.5))


class EigenDiagonalize(BeatScene):
    TITLE = "Vectơ riêng và chéo hoá ma trận"
    VO = {n: s for _, n, s in BEATS}

    def grid(self, r=1.0, step=0.25, color=SOFT, op=0.35):
        g = VGroup()
        for k in np.arange(-r, r + 1e-9, step):
            w = 2.2 if abs(k) < 1e-9 else 1.2
            o = 0.8 if abs(k) < 1e-9 else op
            g.add(Line(S((k, -r)), S((k, r)), stroke_width=w, color=color).set_stroke(opacity=o))
            g.add(Line(S((-r, k)), S((r, k)), stroke_width=w, color=color).set_stroke(opacity=o))
        return g

    def arrow(self, v, color, w=5):
        return Arrow(S((0, 0)), S(v), buff=0, color=color, stroke_width=w, max_tip_length_to_length_ratio=0.18)

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Nhân A với mọi vectơ trên đường tròn đơn vị")
        Am = mat([["2", "1"], ["1", "2"]], 40, GOLD).move_to([0, EQ2, 0])
        al = T("A =", 44, GOLD).next_to(Am, LEFT, buff=0.2)
        self.play(FadeIn(al), FadeIn(Am), run_time=0.6)
        gr = self.grid()
        circ = Circle(radius=U, color=INK, stroke_width=2.5).move_to(C)
        arrs = VGroup(*[self.arrow((np.cos(np.radians(a)), np.sin(np.radians(a))), spectral(a / 360), 3) for a in range(0, 360, 15)])
        self.play(Create(gr), Create(circ), run_time=1.0)
        self.play(LaggedStart(*[GrowArrow(a) for a in arrs], lag_ratio=0.04), run_time=1.4)
        self.play(VGroup(gr, circ, arrs).animate.apply_function(lin(A)), run_time=3.0)
        dl = VGroup(DashedLine(S((-2.2, -2.2)), S((2.2, 2.2)), color=GOLD, stroke_width=3),
                    DashedLine(S((2.2, -2.2)), S((-2.2, 2.2)), color=C4, stroke_width=3))
        self.play(Create(dl), run_time=0.8)
        self.play(flash(S((3 / 2 ** 0.5, 3 / 2 ** 0.5)), GOLD), flash(S((-1 / 2 ** 0.5, 1 / 2 ** 0.5)), C4), run_time=0.8)
        self.play(VGroup(gr, circ, arrs).animate.apply_function(lin(np.linalg.inv(A))), run_time=2.0)
        self.play(FadeOut(arrs), FadeOut(circ), run_time=0.4)
        # một vectơ quay quanh, ảnh Av chạy theo
        th = ValueTracker(0.0)

        def pair():
            a = np.radians(th.get_value())
            v = np.array([np.cos(a), np.sin(a)])
            w = A @ v
            return VGroup(self.arrow(v, INK, 4), self.arrow(w, RED, 4))
        pr = always_redraw(pair)
        def angtxt():
            a = np.radians(th.get_value())
            w = A @ np.array([np.cos(a), np.sin(a)])
            d = (np.arctan2(w[1], w[0]) - a + np.pi) % (2 * np.pi) - np.pi
            return T("góc giữa v và Av: %d°" % round(abs(np.degrees(d))), 26, INK).move_to([0, -0.4, 0])
        ang = always_redraw(angtxt)
        lv = VGroup(T("v", 26, INK), T("Av", 26, RED)).arrange(RIGHT, buff=0.5).move_to([2.8, 4.9, 0])
        self.add(pr, ang, lv)
        self.play(th.animate.set_value(45), run_time=2.5, rate_func=linear)
        self.play(flash(S((3 / 2 ** 0.5, 3 / 2 ** 0.5)), GOLD), run_time=0.6)
        self.play(th.animate.set_value(135), run_time=3.0, rate_func=linear)
        self.play(flash(S((-1 / 2 ** 0.5, 1 / 2 ** 0.5)), C4), run_time=0.6)
        self.play(th.animate.set_value(180), run_time=1.5, rate_func=linear)
        pr.clear_updaters(); ang.clear_updaters()
        self.hold(e)
        self.play(FadeOut(VGroup(pr, ang, lv)), run_time=0.4)

        # ---------- phương trình ----------
        e = self.beat("eq")
        self.cap("Biến đổi 1: từ Av = λv đến định thức")
        self.play(VGroup(al, Am).animate.scale(0.7).move_to([2.6, 0.0, 0]), run_time=0.6)
        E1 = X("{A|A}{v|v} {eq|=} {l|λ}{v2|v}", 56, cols={"l": GOLD}).move_to([0, EQ1, 0])
        self.play(FadeIn(E1), run_time=0.6)
        E2 = X("{A|(A − λI)}{v|v} {eq|=} {z|0}", 56, cols={"A": GOLD}).move_to([0, EQ1, 0])
        morph(self, E1, E2, hl=["l", "v2"], src={"A": "l"}, rt=1.4)
        tg = step_tag("có v ≠ 0 nghiệm đúng ⇔ A − λI suy biến", EQ2)
        self.play(FadeIn(tg), run_time=0.5)
        E3 = X("{d|det}{A|(A − λI)} {eq|=} {z|0}", 56, cols={"A": GOLD, "d": C5}).move_to([0, EQ3, 0])
        self.play(TransformFromCopy(E2, E3), run_time=1.2)
        self.play(Create(hl_box(E3["d"], C5)), run_time=0.5)
        # λ = 3: A − 3I ép mặt phẳng thành một đường thẳng
        sq = Polygon(S((0, 0)), S((1, 0)), S((1, 1)), S((0, 1)), stroke_color=GOLD, fill_color=GOLD, fill_opacity=0.3)
        self.play(FadeIn(sq), run_time=0.4)
        g2 = VGroup(gr.copy(), sq)
        self.remove(gr)
        self.add(g2)
        self.play(g2.animate.apply_function(lin(A - 3 * np.eye(2))), run_time=3.0)
        tx = T("λ = 3: A − 3I ép mặt phẳng thành một đường, diện tích = 0", 22, GOLD).move_to([0, -0.9, 0])
        self.play(FadeIn(fitw(tx, 8.2)), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- đa thức đặc trưng ----------
        e = self.beat("charpoly")
        self.cap("Biến đổi 2: tính định thức, tách nhân tử")
        M2 = mat([["2 − λ", "1"], ["1", "2 − λ"]], 40, INK, colw=1.5).move_to([0.6, 4.6, 0])
        dt = T("det", 40, C5).next_to(M2, LEFT, buff=0.2)
        self.play(FadeIn(dt), FadeIn(M2), run_time=0.6)
        d1 = Line(M2[0][0].get_center(), M2[0][3].get_center(), color=GOLD, stroke_width=3).set_opacity(0.7)
        d2 = Line(M2[0][1].get_center(), M2[0][2].get_center(), color=RED, stroke_width=3).set_opacity(0.7)
        self.play(Create(d1), run_time=0.5)
        self.play(Create(d2), run_time=0.5)
        P1 = X("{a|(2−λ)²} {m|−} {b|1} {eq|=} {z|0}", 54, cols={"a": GOLD, "b": RED}).move_to([0, EQ1, 0])
        self.play(TransformFromCopy(M2, P1), run_time=1.2)
        P2 = X("{a|(2−λ−1)} {b|(2−λ+1)} {eq|=} {z|0}", 54, cols={"a": GOLD, "b": GOLD}).move_to([0, EQ2, 0])
        tg = step_tag("hiệu hai bình phương: a² − b² = (a − b)(a + b)", EQ2 + 0.75)
        self.play(FadeIn(tg), run_time=0.4)
        self.play(TransformFromCopy(P1, P2), run_time=1.3)
        P3 = X("{a|(1 − λ)} {b|(3 − λ)} {eq|=} {z|0}", 54, cols={"a": C4, "b": GOLD}).move_to([0, EQ2, 0])
        morph(self, P2, P3, hl=["a", "b"], rt=1.2)
        P4 = X("{l1|λ₁ = 3}   {l2|λ₂ = 1}", 56, cols={"l1": GOLD, "l2": C4}).move_to([0, EQ3, 0])
        self.play(TransformFromCopy(P3, P4), run_time=1.0)
        # đồ thị p(λ)
        ox, oy, sx, sy = -2.6, 1.2, 1.1, 0.55

        def pp(l):
            return np.array([ox + sx * l, oy + sy * ((2 - l) ** 2 - 1), 0])
        ax = VGroup(Line([ox - 0.3, oy, 0], [ox + sx * 4.6, oy, 0], color=DIM), Line([ox, oy - 0.8, 0], [ox, oy + 2.1, 0], color=DIM))
        pc = VMobject().set_points_smoothly([pp(l) for l in np.linspace(-0.05, 4.05, 60)]).set_stroke(C5, 3)
        self.play(FadeOut(VGroup(d1, d2)), FadeIn(ax), Create(pc), run_time=1.2)
        self.play(FadeIn(glow_dot(pp(1), C4, radius=0.06, halo=0.22)), FadeIn(glow_dot(pp(3), GOLD, radius=0.06, halo=0.22)),
                  flash(pp(1), C4), flash(pp(3), GOLD), run_time=0.8)
        self.play(FadeIn(T("1", 22, C4).next_to(pp(1), DOWN, buff=0.15)), FadeIn(T("3", 22, GOLD).next_to(pp(3), DOWN, buff=0.15)),
                  FadeIn(T("λ", 22, DIM).next_to(ax[0], RIGHT, buff=0.08)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- vectơ riêng ----------
        e = self.beat("vectors")
        self.cap("Biến đổi 3: giải (A − λI)v = 0")
        V1 = X("{l|λ = 3:} {e|−x + y = 0} {ar|⇒} {v|v₁ = (1, 1)}", 44, cols={"l": GOLD, "v": GOLD}).move_to([0, EQ1, 0])
        V2 = X("{l|λ = 1:} {e|x + y = 0} {ar|⇒} {v|v₂ = (−1, 1)}", 44, cols={"l": C4, "v": C4}).move_to([0, EQ2, 0])
        self.play(FadeIn(V1), run_time=0.7)
        self.play(Create(hl_box(V1["v"])), run_time=0.4)
        self.play(FadeIn(V2), run_time=0.7)
        self.play(Create(hl_box(V2["v"], C4)), run_time=0.4)
        gr = self.grid()
        a1, a2, a3 = self.arrow((1, 1), GOLD), self.arrow((-1, 1), C4), self.arrow((1, -0.2), RED)
        self.play(FadeIn(gr), GrowArrow(a1), GrowArrow(a2), GrowArrow(a3), run_time=0.8)
        grp = VGroup(gr, a1, a2, a3)
        for _ in range(2):
            self.play(grp.animate.apply_function(lin(A)), run_time=2.4)
            self.play(flash(a1.get_end(), GOLD), flash(a2.get_end(), C4), run_time=0.6)
            self.wait(0.5)
            self.play(grp.animate.apply_function(lin(np.linalg.inv(A))), run_time=1.6)
        tg = step_tag("vàng ×3, xanh ×1, đỏ thì bị xoay", EQ3)
        self.play(FadeIn(tg), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- chéo hoá ----------
        e = self.beat("diag")
        self.cap("Biến đổi 4: ghép lại thành A = PDP⁻¹")
        Pd = mat([["1", "−1"], ["1", "1"]], 40, SOFT).move_to([-1.6, 4.4, 0])
        Dd = mat([["3", "0"], ["0", "1"]], 40, GOLD).move_to([2.4, 4.4, 0])
        self.play(FadeIn(T("P =", 40, SOFT).next_to(Pd, LEFT, buff=0.2)), FadeIn(Pd),
                  FadeIn(T("D =", 40, GOLD).next_to(Dd, LEFT, buff=0.2)), FadeIn(Dd), run_time=0.8)
        self.play(Indicate(VGroup(Pd[0][0], Pd[0][2]), color=GOLD), Indicate(VGroup(Pd[0][1], Pd[0][3]), color=C4), run_time=1.0)
        cap1 = T("cột của P là v₁, v₂", 22, SOFT).next_to(Pd, DOWN, buff=0.2)
        self.play(FadeIn(cap1), run_time=0.4)
        Q1 = X("{a|Av₁ = 3v₁} {c|,} {b|Av₂ = 1·v₂}", 46, cols={"a": GOLD, "b": C4}).move_to([0, 1.6, 0])
        self.play(FadeIn(Q1), run_time=0.6)
        Q2 = X("{A|A}{p|[v₁ v₂]} {eq|=} {p2|[v₁ v₂]}{d|diag(3, 1)}", 46, cols={"p": SOFT, "p2": SOFT, "d": GOLD}).move_to([0, EQ1, 0])
        self.play(TransformFromCopy(Q1, Q2), run_time=1.4)
        Q3 = X("{A|A}{p|P} {eq|=} {p2|P}{d|D}", 60, cols={"p": SOFT, "p2": SOFT, "d": GOLD}).move_to([0, EQ2, 0])
        self.play(TransformFromCopy(Q2, Q3), run_time=1.2)
        self.play(Create(hl_box(Q3["p"])), run_time=0.4)
        tg = step_tag("nhân bên phải với P⁻¹", EQ2 - 0.7)
        self.play(FadeIn(tg), run_time=0.4)
        Q4 = X("{A|A} {eq|=} {p2|P}{d|D}{pi|P⁻¹}", 64, cols={"p2": SOFT, "d": GOLD, "pi": SOFT}).move_to([0, EQ3 - 0.3, 0])
        self.play(TransformFromCopy(Q3, Q4), run_time=1.3)
        bq = hl_box(Q4, GOLD, 0.2)
        self.play(Create(bq), flash(Q4.get_center(), GOLD, r_max=1.2), run_time=0.8)
        self.hold(e)
        self.clear_stage(keep=[Q4, bq])
        self.play(VGroup(Q4, bq).animate.scale(0.7).move_to([0, -1.2, 0]), run_time=0.6)

        # ---------- hình học ----------
        e = self.beat("geom")
        self.cap("Đọc từ phải sang trái: xoay, giãn, xoay lại")
        gr = self.grid()
        a1, a2 = self.arrow((1, 1), GOLD), self.arrow((-1, 1), C4)
        sqr = Polygon(S((0, 0)), S((1, 0)), S((1, 1)), S((0, 1)), stroke_color=RED, fill_color=RED, fill_opacity=0.25)
        grp = VGroup(gr, sqr, a1, a2)
        self.play(FadeIn(grp), run_time=0.6)
        steps = [("P⁻¹: xoay −45°", rot(-45), "pi", SOFT), ("D: giãn ×3 theo trục ngang", Dm, "d", GOLD), ("P: xoay +45°", rot(45), "p2", SOFT)]
        lab = None
        for s, M, k, c in steps:
            nl = T(s, 30, c).move_to([0, -2.6, 0])
            b = hl_box(Q4[k], c)
            self.play(FadeIn(nl) if lab is None else ReplacementTransform(lab, nl), Create(b), run_time=0.5)
            lab = nl
            self.play(grp.animate.apply_function(lin(M)), run_time=2.4)
            self.play(FadeOut(b), run_time=0.3)
            self.wait(0.5)
        nl = T("= đúng phép biến đổi A", 30, INK).move_to([0, -2.6, 0])
        self.play(ReplacementTransform(lab, nl), run_time=0.5)
        ghost = VGroup(self.grid(color=GOLD, op=0.2), Polygon(S((0, 0)), S((1, 0)), S((1, 1)), S((0, 1)), stroke_color=GOLD)).apply_function(lin(A))
        self.play(FadeIn(ghost), run_time=0.8)
        tg = step_tag("chuẩn hoá các cột thì P là phép xoay 45°", TAG_Y + 0.6)
        self.play(FadeIn(tg), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- luỹ thừa ----------
        e = self.beat("power")
        self.cap("Biến đổi 5: luỹ thừa, P⁻¹P triệt tiêu")
        cc = {"p1": SOFT, "q1": RED, "p2": RED, "q2": SOFT, "d1": GOLD, "d2": GOLD, "i": RED}
        W1 = X("{A|A²} {eq|=} {p1|P}{d1|D}{q1|P⁻¹}{p2|P}{d2|D}{q2|P⁻¹}", 56, cols=cc).move_to([0, 3.6, 0])
        self.play(FadeIn(W1), run_time=0.8)
        W2 = X("{A|A²} {eq|=} {p1|P}{d1|D}{i|I}{d2|D}{q2|P⁻¹}", 56, cols=cc).move_to([0, 3.6, 0])
        morph(self, W1, W2, hl=["q1", "p2"], src={"i": "q1"}, rt=1.4)
        W3 = X("{A|A²} {eq|=} {p1|P}{d1|D²}{q2|P⁻¹}", 56, cols=cc).move_to([0, 3.6, 0])
        morph(self, W2, W3, hl=["i", "d1", "d2"], rt=1.2)
        W4 = X("{A|Aⁿ} {eq|=} {p1|P}{d1|Dⁿ}{q2|P⁻¹}", 64, cols=cc).move_to([0, 2.0, 0])
        self.play(TransformFromCopy(W3, W4), run_time=1.2)
        self.play(Create(hl_box(W4, GOLD, 0.15)), run_time=0.5)
        Dn = mat([["3ⁿ", "0"], ["0", "1ⁿ"]], 44, GOLD).move_to([0.9, 0.0, 0])
        self.play(FadeIn(T("Dⁿ =", 44, GOLD).next_to(Dn, LEFT, buff=0.2)), FadeIn(Dn), run_time=0.7)
        # cột 3ⁿ lớn dần
        bars = VGroup()
        for n in range(1, 11):
            h = 3.2 * np.log10(3 ** n) / np.log10(3 ** 10)
            b = Rectangle(width=0.5, height=h, stroke_width=0, fill_color=spectral(n / 11), fill_opacity=0.85)
            b.move_to([-3.3 + 0.7 * (n - 1), -6.6 + h / 2, 0])
            bars.add(b)
        bl = T("số chữ số của 3ⁿ, n = 1…10", 22, DIM).move_to([0, -7.0, 0])
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.15), FadeIn(bl), run_time=2.4)
        t10 = T("3¹⁰ = 59 049: chỉ cần một phép luỹ thừa số", 26, INK).move_to([0, -2.4, 0])
        self.play(FadeIn(t10), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- phương pháp luỹ thừa ----------
        e = self.beat("iterate")
        self.cap("Nhân A liên tục: vectơ quay về hướng v₁")
        gr = self.grid()
        dl = DashedLine(S((-2.0, -2.0)), S((2.0, 2.0)), color=GOLD, stroke_width=2.5)
        self.play(FadeIn(gr), Create(dl), run_time=0.6)
        v = np.array([1.0, -0.6])
        cur = self.arrow(v / np.linalg.norm(v) * 1.8, RED)
        rd = T("x₀ = (1; −0,6)", 28, RED).move_to([0, -1.0, 0])
        self.play(GrowArrow(cur), FadeIn(rd), run_time=0.6)
        hist = VGroup()
        for n in range(1, 8):
            v = A @ v
            u = v / np.linalg.norm(v) * 1.8
            nxt = self.arrow(u, spectral(n / 8))
            ang_ = abs(np.degrees(np.arctan2(v[1], v[0])) - 45)
            nr = T(("x%s = (%s; %s)   lệch %.1f°" % ("₀₁₂₃₄₅₆₇"[n], f"{v[0]:.4g}", f"{v[1]:.4g}", ang_)).replace(".", ","), 28, spectral(n / 8)).move_to([0, -1.0, 0])
            hist.add(cur.copy().set_opacity(0.25))
            self.add(hist[-1])
            self.play(ReplacementTransform(cur, nxt), ReplacementTransform(rd, nr), run_time=1.0)
            self.wait(0.6)
            cur, rd = nxt, nr
        self.play(flash(cur.get_end(), GOLD), run_time=0.6)
        I1 = X("{x|xₙ} {eq|=} {a|c₁·3ⁿ v₁} {p|+} {b|c₂·1ⁿ v₂}", 50, cols={"a": GOLD, "b": C4}).move_to([0, EQ2, 0])
        self.play(FadeIn(I1), run_time=0.6)
        self.play(Create(hl_box(I1["a"])), run_time=0.4)
        tg = step_tag("thành phần theo v₁ lớn gấp 3 mỗi bước, thành phần theo v₂ đứng yên", EQ3)
        self.play(FadeIn(tg), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- Fibonacci ----------
        e = self.beat("fib")
        self.cap("Fibonacci: cùng một phép chéo hoá")
        Mf = mat([["1", "1"], ["1", "0"]], 40, GOLD)
        F0 = VGroup(T("(Fₙ₊₁, Fₙ) = ", 38, INK), Mf, T(" · (Fₙ, Fₙ₋₁)", 38, INK)).arrange(RIGHT, buff=0.12).move_to([0, 4.7, 0])
        self.play(FadeIn(F0), run_time=0.8)
        F1 = X("{l|λ²} {m|− λ} {n|− 1} {eq|=} {z|0}", 52, cols={"l": GOLD}).move_to([0, 3.4, 0])
        self.play(TransformFromCopy(Mf, F1), run_time=1.2)
        F2 = X("{l|λ} {eq|=} {r|1 ± √5//2}", 52, cols={"l": GOLD, "r": GOLD}).move_to([0, 3.4, 0])
        morph(self, F1, F2, hl=["l", "m", "n"], src={"r": "n"}, rt=1.3)
        F3 = X("{a|φ ≈ 1,618}   {b|ψ ≈ −0,618}", 44, cols={"a": GOLD, "b": C4}).move_to([0, 2.15, 0])
        self.play(TransformFromCopy(F2, F3), run_time=1.0)
        F4 = X("{f|Fₙ} {eq|=} {r|φⁿ − ψⁿ//√5}", 60, cols={"r": GOLD}).move_to([0, 0.55, 0])
        self.play(TransformFromCopy(F3, F4), run_time=1.2)
        self.play(Create(hl_box(F4, GOLD, 0.15)), run_time=0.5)
        # tỉ số Fₙ₊₁/Fₙ → φ
        gx0, gy0, gw = -3.4, -6.0, 6.8

        def gp(n, r):
            return np.array([gx0 + gw * (n - 1) / 13, gy0 + 2.4 * (r - 1.0), 0])
        ax = VGroup(Line(gp(1, 1.0), gp(14.3, 1.0), color=DIM), Line(gp(1, 1.0), gp(1, 2.1), color=DIM))
        ph = DashedLine(gp(1, PHI), gp(14.3, PHI), color=GOLD)
        axl = VGroup(T("Fₙ₊₁ / Fₙ", 22, DIM).next_to(ax[1], UP, buff=0.08), T("φ", 26, GOLD).next_to(ph, RIGHT, buff=0.1),
                     T("n", 22, DIM).next_to(ax[0], RIGHT, buff=0.08), T("1", 18, DIM).next_to(gp(1, 1.0), LEFT, buff=0.1),
                     T("2", 18, DIM).next_to(gp(1, 2.0), LEFT, buff=0.1))
        self.play(FadeIn(ax), Create(ph), FadeIn(axl), run_time=0.7)
        prev = None
        for n in range(1, 15):
            r = FIB[n + 1] / FIB[n]
            d = glow_dot(gp(n, r), spectral(n / 15), radius=0.05, halo=0.18)
            seg = [] if prev is None else [Create(Line(prev, gp(n, r), color=C5, stroke_width=2))]
            self.play(FadeIn(d), *seg, run_time=0.32)
            prev = gp(n, r)
        rl = T("%d/%d = %.6f" % (FIB[15], FIB[14], FIB[15] / FIB[14]), 24, INK).move_to([0, -2.6, 0])
        self.play(FadeIn(T(rl.text.replace(".", ","), 24, INK).move_to([0, -2.4, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- RNN ----------
        e = self.beat("rnn")
        self.cap("Nhân lặp một ma trận: nổ hay tắt?")
        R1 = X("{h|hₜ} {eq|=} {w|Wᵗ}{h0|h₀}", 56, cols={"w": GOLD}).move_to([0, 4.6, 0])
        self.play(FadeIn(R1), run_time=0.6)
        gx0, gy0, gw, gh = -3.3, -0.4, 6.6, 3.8
        ax = VGroup(Line([gx0, gy0, 0], [gx0 + gw, gy0, 0], color=DIM), Line([gx0, gy0 - 0.2, 0], [gx0, gy0 + gh, 0], color=DIM))
        axl = VGroup(T("log |hₜ|", 22, DIM).next_to(ax[1], UP, buff=0.08), T("t", 22, DIM).next_to(ax[0], RIGHT, buff=0.08))
        self.play(FadeIn(ax), FadeIn(axl), run_time=0.5)
        h0 = np.array([0.3, -1.0])
        cases = [(1.12, RED, "ρ = 1,12: bùng nổ"), (1.0, INK, "ρ = 1: giữ nguyên"), (0.88, C4, "ρ = 0,88: tắt dần")]
        mid = gy0 + gh / 2
        curves = VGroup()
        labs = VGroup()
        for s, c, lbt in cases:
            W = s * A / 3
            hs = [h0]
            for _ in range(40):
                hs.append(W @ hs[-1])
            ys = [np.log10(np.linalg.norm(h)) for h in hs]
            pts = [[gx0 + gw * t / 40, mid + 0.9 * y, 0] for t, y in enumerate(ys)]
            cv_ = VMobject().set_points_as_corners(pts).set_stroke(c, 3.5)
            curves.add(cv_)
            labs.add(T(lbt, 24, c))
        labs.arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([0, -1.6, 0])
        for cv_, lb in zip(curves, labs):
            self.play(Create(cv_), FadeIn(lb), run_time=2.0, rate_func=linear)
        R2 = X("{h|log|hₜ|} {ap|≈} {t|t·log ρ} {p|+ hằng số}", 46, cols={"t": GOLD}).move_to([0, -3.6, 0])
        self.play(FadeIn(R2), run_time=0.6)
        self.play(Create(hl_box(R2["t"])), run_time=0.4)
        tg = step_tag("ρ = giá trị riêng lớn nhất (bán kính phổ) của W", -4.7)
        self.play(FadeIn(tg), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rows = [("Av = λv", INK), ("det(A − λI) = 0  →  λ", GOLD), ("P = [v₁ v₂]:  A = PDP⁻¹", SOFT),
                ("Aⁿ = PDⁿP⁻¹  (P⁻¹P = I triệt tiêu)", C5), ("giá trị riêng lớn nhất quyết định dáng điệu lâu dài", MINT)]
        grp = VGroup(*[fitw(T(s, 32, c), 8.2) for s, c in rows]).arrange(DOWN, buff=0.6).move_to([0, 1.8, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.4)
        self.play(Create(hl_box(grp[2])), run_time=0.6)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        Mq = mat([["4", "1"], ["2", "3"]], 44, GOLD)
        q = VGroup(T("giá trị riêng của", 32, INK), Mq, T("= ?", 36, GOLD)).arrange(RIGHT, buff=0.2).move_to([0, -3.8, 0])
        hint = para("gợi ý: tổng = vết, tích = định thức", 26, DIM, y=-5.2)
        self.play(FadeIn(q), FadeIn(hint), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
