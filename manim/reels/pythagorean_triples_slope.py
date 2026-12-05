"""Reel pythagorean-triples-slope (chương 5, bài 05_08 Định lý lớn Fermat).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching pythagorean_triples_slope.py PythagoreanTriplesSlope
Các phép biến đổi: a² + b² = c² → (a/c)² + (b/c)² = 1; thế y = t(x + 1) vào x² + y² = 1 →
(1 + t²)x² + 2t²x + t² − 1 = 0; Viète: x₁x₂ = (t² − 1)/(1 + t²), x₁ = −1 → x = (1 − t²)/(1 + t²), y = 2t/(1 + t²);
t = n/m → (m² − n², 2mn, m² + n²); đường xⁿ + yⁿ = 1; 6³ + 8³ = 9³ − 1; 1782¹² + 1841¹² ≠ 1922¹² (chẵn lẻ);
a⁶ = (a²)³. Lời dẫn và mốc giây: vo_scripts_pythagorean_triples_slope.py.
"""
from me_kit import *
from vo_scripts_pythagorean_triples_slope import BEATS
from fractions import Fraction as Fr
from math import gcd
from decimal import Decimal, getcontext


def pt(t):
    t = Fr(t)
    return (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)


assert pt(Fr(1, 2)) == (Fr(3, 5), Fr(4, 5)) and pt(Fr(2, 3)) == (Fr(5, 13), Fr(12, 13))
assert pt(Fr(3, 5)) == (Fr(8, 17), Fr(15, 17)) and pt(Fr(3, 4)) == (Fr(7, 25), Fr(24, 25))
for t in (Fr(1, 2), Fr(2, 7), Fr(5, 3)):
    x, y = pt(t)
    assert x * x + y * y == 1 and y == t * (x + 1)
    assert -1 * x == (t * t - 1) / (1 + t * t)          # Viète: tích hai nghiệm
for m, n in ((2, 1), (3, 2), (4, 1)):
    assert (m * m - n * n) ** 2 + (2 * m * n) ** 2 == (m * m + n * n) ** 2
assert 6 ** 3 + 8 ** 3 == 728 == 9 ** 3 - 1
getcontext().prec = 40
ROOT12 = Decimal(1782 ** 12 + 1841 ** 12) ** (Decimal(1) / Decimal(12))
assert str(ROOT12).startswith("1921.99999995")
assert (1782 ** 12 + 1841 ** 12) % 2 == 1 and 1922 ** 12 % 2 == 0

VIS_Y = 1.7
EQ_Y = -3.35
TAG_Y = -4.45
CA, CB, CC, CT = C1, C6, GOLD, C3


class PythagoreanTriplesSlope(BeatScene):
    TITLE = "Bộ ba Pythagore từ một đường thẳng"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook: 9 + 16 = 25 ô ----------
        e = self.beat("hook")
        self.cap("3² + 4² = 5²: xếp lại các ô vuông")
        u = 0.34
        o = np.array([-1.2, VIS_Y - 1.0, 0])
        A, B, Cc = o, o + np.array([4 * u, 0, 0]), o + np.array([0, 3 * u, 0])
        tri = Polygon(A, B, Cc, stroke_color=INK, stroke_width=3, fill_opacity=0)

        def cells(p0, ex, ey, k, col):
            g = VGroup()
            for i in range(k):
                for j in range(k):
                    c = p0 + (i + 0.5) * ex * u + (j + 0.5) * ey * u
                    g.add(Square(side_length=u * 0.92, stroke_width=1, stroke_color=col, fill_color=col, fill_opacity=0.55)
                          .rotate(np.arctan2(ex[1], ex[0])).move_to(c))
            return g
        sqa = cells(A, np.array([-1, 0, 0]), np.array([0, 1, 0]), 3, CA)          # trên cạnh 3 (trái)
        sqb = cells(A, np.array([1, 0, 0]), np.array([0, -1, 0]), 4, CB)          # dưới cạnh 4
        hyp = (B - Cc) / 5 / u
        nrm = np.array([hyp[1], -hyp[0], 0]) * -1
        sqc_pos = [Cc + (i + 0.5) * hyp * u + (j + 0.5) * nrm * u for i in range(5) for j in range(5)]
        self.play(Create(tri), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(c, scale=0.5) for c in sqa], lag_ratio=0.05), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(c, scale=0.5) for c in sqb], lag_ratio=0.04), run_time=1.4)
        outline = Polygon(Cc, B, B + 5 * nrm * u, Cc + 5 * nrm * u, stroke_color=CC, stroke_width=2.5, fill_opacity=0)
        self.play(Create(outline), run_time=0.8)
        ang = np.arctan2(hyp[1], hyp[0])
        allc = VGroup(*sqa, *sqb)
        self.play(*[c.animate.rotate(ang - 0).move_to(sqc_pos[k]).set_color(CC) for k, c in enumerate(allc)], run_time=2.4,
                  lag_ratio=0.02)
        labs = VGroup(T("3", 28, CA).next_to(Line(A, Cc), LEFT, buff=0.1), T("4", 28, CB).next_to(Line(A, B), DOWN, buff=0.1))
        self.play(FadeIn(labs), flash(outline.get_center(), CC), run_time=0.8)
        E0 = X("{a|3}^{2} {p|+} {b|4}^{2} {eq|=} {c|5}^{2}", 60, cols={"a": CA, "b": CB, "c": CC}).move_to([0, EQ_Y, 0])
        self.play(FadeIn(E0), run_time=0.6)
        self.hold(e)
        self.clear_stage(keep=[E0])

        # ---------- chia cho c² ----------
        e = self.beat("divide")
        self.cap("Biến đổi 1: chia hai vế cho c²")
        E1 = X("{a|a}^{2} {p|+} {b|b}^{2} {eq|=} {c|c}^{2}", 60, cols={"a": CA, "b": CB, "c": CC}).move_to([0, EQ_Y, 0])
        morph(self, E0, E1, hl=["a", "b", "c"], rt=1.0)
        E2 = X("{la|(} {a|a//c} {ra|)}^{2} {p|+} {lb|(} {b|b//c} {rb|)}^{2} {eq|=} {one|1}", 56, cols={"a": CA, "b": CB, "one": CC}).move_to([0, EQ_Y, 0])
        morph(self, E1, E2, hl=["c"], src={"one": "c"}, rt=1.5)
        R = 2.4
        cen = np.array([0, VIS_Y + 0.2, 0])
        circ = Circle(radius=R, color=SOFT, stroke_width=3).move_to(cen)
        axx = Line(cen + LEFT * (R + 0.5), cen + RIGHT * (R + 0.5), color=DIM, stroke_width=1.5)
        axy = Line(cen + DOWN * (R + 0.5), cen + UP * (R + 0.5), color=DIM, stroke_width=1.5)
        self.play(Create(axx), Create(axy), Create(circ), run_time=1.2)
        p35 = cen + R * np.array([0.6, 0.8, 0])
        d35 = glow_dot(p35, GOLD, radius=0.07, halo=0.28)
        l35 = T("(3/5, 4/5)", 26, GOLD).next_to(p35, UR, buff=0.08)
        self.play(FadeIn(d35, scale=2), FadeIn(l35), flash(p35, GOLD), run_time=0.9)
        self.hold(e)

        # ---------- đường thẳng hệ số góc t ----------
        e = self.beat("line")
        self.cap("Kẻ đường thẳng hệ số góc t qua (−1, 0)")
        self.play(FadeOut(E2), FadeOut(l35), FadeOut(d35), run_time=0.5)
        P0 = cen + LEFT * R
        tv = ValueTracker(0.5)

        def other(t):
            x, y = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
            return cen + R * np.array([x, y, 0])

        def ln():
            t = tv.get_value()
            d = np.array([1, t, 0]) / np.sqrt(1 + t * t)
            return Line(P0 - 0.4 * d, P0 + (2 * R + 0.8) * d, color=CT, stroke_width=3)
        L = always_redraw(ln)
        base = glow_dot(P0, WHITE, radius=0.06, halo=0.22)
        q = glow_dot(other(0.5), GOLD, radius=0.07, halo=0.28)
        q.add_updater(lambda m: m.move_to(other(tv.get_value())))
        tlab = always_redraw(lambda: T(("t = %.2f" % tv.get_value()).replace(".", ","), 26, CT).move_to([2.6, VIS_Y + 3.0, 0]))
        t_trail = ValueTracker(0.0)
        self.play(FadeIn(base), Create(L), FadeIn(q), FadeIn(tlab), run_time=1.0)
        trace = TracedPath(q.get_center, stroke_color=GOLD, stroke_width=3, dissipating_time=1.2)
        self.add(trace)
        self.play(tv.animate.set_value(2.5), run_time=4.0, rate_func=smooth)
        self.play(tv.animate.set_value(0.15), run_time=4.0, rate_func=smooth)
        self.play(tv.animate.set_value(0.5), run_time=1.5)
        self.hold(e)
        self.remove(trace)

        # ---------- thế vào ----------
        e = self.beat("subst")
        self.cap("Biến đổi 2: thế y = t(x + 1) vào x² + y² = 1")
        cs = {"x": CA, "y": CB, "t": CT, "A": CT, "B": CT, "Cq": CT, "ty": CB}
        S1 = X("{x|x}^{2} {p|+} {y|y}^{2} {eq|=} {one|1}", 54, cols=cs).move_to([0, EQ_Y + 0.5, 0])
        self.play(FadeIn(S1), run_time=0.6)
        sub = X("{ty|y} {eq|=} {t|t(x + 1)}", 40, cols=cs).move_to([0, EQ_Y - 0.6, 0])
        self.play(FadeIn(sub), run_time=0.6)
        S2 = X("{x|x}^{2} {p|+} {y|t}^{2}{xx|(x + 1)}^{2} {eq|=} {one|1}", 54, cols={**cs, "xx": CB}).move_to([0, EQ_Y + 0.5, 0])
        morph(self, S1, S2, hl=["y"], src={"xx": "y"}, rt=1.4)
        self.play(FadeOut(sub), run_time=0.3)
        S3 = X("{A|(1 + t^{2})}{x|x}^{2} {p|+} {B|2t^{2}}{x1|x} {p2|+} {Cq|(t^{2} − 1)} {eq|=} {z|0}", 50, cols={**cs, "x1": CA}).move_to([0, EQ_Y + 0.5, 0])
        fitw(S3, 8.4)
        morph(self, S2, S3, hl=["y", "xx", "one"], src={"A": "y", "B": "xx", "x1": "xx", "Cq": "one", "z": "one"}, rt=1.7)
        tag = step_tag("khai triển t²(x + 1)² = t²x² + 2t²x + t², rồi gom theo x", TAG_Y)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.play(FadeOut(tag), run_time=0.3)

        # ---------- Viète ----------
        e = self.beat("vieta")
        self.cap("Biến đổi 3: Viète, biết sẵn nghiệm x = −1")
        V1 = X("{r1|(−1)} {m|·} {x|x} {eq|=} {f|t^{2} − 1//1 + t^{2}}", 52, cols={"r1": WHITE, "x": CA, "f": CT}).move_to([0, EQ_Y - 0.8, 0])
        self.play(TransformFromCopy(S3["Cq"], V1["f"]), FadeIn(VGroup(V1["r1"], V1["m"], V1["x"], V1["eq"])), run_time=1.4)
        self.add(V1)
        self.play(Indicate(base, color=WHITE), run_time=0.8)
        V2 = X("{x|x} {eq|=} {f|1 − t^{2}//1 + t^{2}}", 56, cols={"x": CA, "f": CA}).move_to([0, EQ_Y - 0.8, 0])
        morph(self, V1, V2, hl=["r1", "f"], src={}, rt=1.4)
        self.play(FadeOut(S3), V2.animate.move_to([-2.1, EQ_Y + 0.4, 0]), run_time=0.8)
        Y1 = X("{y|y} {eq|=} {f|2t//1 + t^{2}}", 56, cols={"y": CB, "f": CB}).move_to([2.1, EQ_Y + 0.4, 0])
        self.play(FadeIn(Y1, shift=0.2 * LEFT), run_time=0.9)
        self.play(flash(q.get_center(), GOLD), run_time=0.8)
        self.hold(e)

        # ---------- ví dụ ----------
        e = self.beat("examples")
        self.cap("t hữu tỉ ⇒ điểm hữu tỉ")
        marks = VGroup()
        info = None
        for (tt, lab_s, trip), col in zip(((Fr(1, 2), "(3/5, 4/5)", "3, 4, 5"), (Fr(2, 3), "(5/13, 12/13)", "5, 12, 13"),
                                           (Fr(3, 5), "(8/17, 15/17)", "8, 15, 17")), (C2, C4, C6)):
            self.play(tv.animate.set_value(float(tt)), run_time=1.3)
            p = other(float(tt))
            mk = glow_dot(p, col, radius=0.07, halo=0.26)
            ml = T(lab_s, 22, col).next_to(p, UR if tt < 0.6 else UP, buff=0.06)
            row = X("{t|t = %d/%d} {ar|→} {p|%s} {ar2|→} {tr|%s}" % (tt.numerator, tt.denominator, lab_s, trip), 40,
                    cols={"t": CT, "p": col, "tr": GOLD}).move_to([0, TAG_Y - 0.25, 0])
            self.play(FadeIn(mk, scale=2), FadeIn(ml), flash(p, col), FadeIn(row) if info is None else ReplacementTransform(info, row), run_time=1.0)
            info = row
            marks.add(mk, ml)
            self.wait(1.6)
        self.hold(e)

        # ---------- dày đặc ----------
        e = self.beat("dense")
        self.cap("Các điểm hữu tỉ phủ kín đường tròn")
        self.play(FadeOut(info), *[FadeOut(m) for m in marks if isinstance(m, Text)], run_time=0.4)
        fr = sorted({Fr(n, m) for m in range(1, 13) for n in range(-3 * m, 3 * m + 1) if gcd(n, m) == 1})
        dots = VGroup(*[Dot(other(float(f)), radius=0.035, color=spectral((float(f) + 3) / 6)) for f in fr])
        self.play(tv.animate.set_value(-3.0), run_time=1.2)
        self.play(tv.animate.set_value(3.0), LaggedStart(*[FadeIn(d, scale=2) for d in dots], lag_ratio=0.004), run_time=6.0, rate_func=linear)
        cnt = para("%d giá trị t = n/m (m ≤ 12) → %d điểm hữu tỉ" % (len(fr), len(fr)), 24, SOFT, y=TAG_Y)
        self.play(FadeIn(cnt), run_time=0.5)
        self.hold(e)
        self.play(FadeOut(cnt), FadeOut(dots), FadeOut(marks), tv.animate.set_value(0.5), run_time=0.8)

        # ---------- t = n/m ----------
        e = self.beat("formula")
        self.cap("Biến đổi 4: đặt t = n/m, nhân tử và mẫu với m²")
        F1 = X("{x|1 − t^{2}//1 + t^{2}} {c|,} {y|2t//1 + t^{2}}", 52, cols={"x": CA, "y": CB}).move_to([0, EQ_Y, 0])
        self.play(ReplacementTransform(VGroup(V2, Y1), F1), run_time=1.2)
        F2 = X("{x|1 − n^{2}/m^{2}//1 + n^{2}/m^{2}} {c|,} {y|2n/m//1 + n^{2}/m^{2}}", 48, cols={"x": CA, "y": CB}).move_to([0, EQ_Y, 0])
        morph(self, F1, F2, hl=["x", "y"], rt=1.4)
        F3 = X("{x|m^{2} − n^{2}//m^{2} + n^{2}} {c|,} {y|2mn//m^{2} + n^{2}}", 54, cols={"x": CA, "y": CB}).move_to([0, EQ_Y + 0.35, 0])
        F2.generate_target()
        morph(self, F2, F3, hl=["x", "y"], rt=1.4)
        F4 = X("{a|a = m^{2} − n^{2}} {c|,} {b|b = 2mn} {c2|,} {cc|c = m^{2} + n^{2}}", 44, cols={"a": CA, "b": CB, "cc": CC}).move_to([0, TAG_Y - 0.5, 0])
        fitw(F4, 8.2)
        self.play(TransformFromCopy(F3, F4), run_time=1.4)
        self.add(F4)
        self.hold(e)
        self.clear_stage(keep=[F4])

        # ---------- bảng tam giác ----------
        e = self.beat("table")
        self.cap("Mỗi cặp (m, n) cho một tam giác vuông")
        self.play(F4.animate.move_to([0, VIS_Y + 3.4, 0]), run_time=0.6)
        tris = VGroup()
        for i, (m, n) in enumerate(((2, 1), (3, 2), (4, 1))):
            a, b, c = m * m - n * n, 2 * m * n, m * m + n * n
            s = 2.2 / max(a, b)
            o = np.array([-3.4 + i * 2.55, VIS_Y - 1.6, 0])
            tr = Polygon(o, o + RIGHT * a * s, o + UP * b * s, stroke_color=spectral_n(i, 3), stroke_width=3,
                         fill_color=spectral_n(i, 3), fill_opacity=0.18)
            lab = VGroup(T("(m, n) = (%d, %d)" % (m, n), 20, DIM).move_to(o + np.array([1.05, -0.45, 0])),
                         T("%d, %d, %d" % (a, b, c), 26, spectral_n(i, 3)).move_to(o + np.array([1.05, -0.95, 0])))
            tris.add(VGroup(tr, lab))
        for tr in tris:
            self.play(DrawBorderThenFill(tr[0]), FadeIn(tr[1], shift=0.2 * UP), run_time=1.2)
            self.play(flash(tr[0].get_center(), GOLD, run_time=0.6))
            self.wait(1.2)
        tag = step_tag("m > n, khác tính chẵn lẻ, không có ước chung ⇒ bộ ba nguyên thuỷ", TAG_Y)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- xⁿ + yⁿ = 1 ----------
        e = self.beat("curves")
        self.cap("Đổi số mũ: xⁿ + yⁿ = 1")
        R2 = 3.4
        o2 = np.array([-1.7, VIS_Y - 2.0, 0])
        ax = VGroup(Line(o2, o2 + RIGHT * (R2 + 0.3), color=DIM), Line(o2, o2 + UP * (R2 + 0.3), color=DIM))
        nv = ValueTracker(2.0)

        def curve():
            n = nv.get_value()
            xs = np.linspace(0, 1, 160)
            pts = [o2 + R2 * np.array([x, (1 - x ** n) ** (1 / n), 0]) for x in xs]
            return VMobject().set_points_smoothly(pts).set_stroke(spectral(min((n - 2) / 6, 1)), 3.5)
        cv = always_redraw(curve)
        nl = always_redraw(lambda: T(("n = %.1f" % nv.get_value()).replace(".", ","), 30, spectral(min((nv.get_value() - 2) / 6, 1))).move_to([2.6, VIS_Y + 2.6, 0]))
        self.play(Create(ax), Create(cv), FadeIn(nl), run_time=1.0)
        rat = VGroup(*[Dot(o2 + R2 * np.array([float(pt(Fr(k, m))[0]), float(pt(Fr(k, m))[1]), 0]), radius=0.04, color=GOLD)
                       for m in range(1, 10) for k in range(1, m) if gcd(k, m) == 1])
        self.play(LaggedStart(*[FadeIn(d, scale=2) for d in rat], lag_ratio=0.03), run_time=2.0)
        self.play(FadeOut(rat), nv.animate.set_value(8.0), run_time=5.0, rate_func=smooth)
        self.play(nv.animate.set_value(3.0), run_time=2.5)
        ends = VGroup(glow_dot(o2 + R2 * RIGHT, MINT, radius=0.07, halo=0.26), glow_dot(o2 + R2 * UP, MINT, radius=0.07, halo=0.26))
        self.play(FadeIn(ends, scale=2), run_time=0.7)
        tag = step_tag("n ≥ 3: chỉ còn (1, 0) và (0, 1) (Wiles, 1994)", TAG_Y, MINT)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- 6³ + 8³ = 9³ − 1 ----------
        e = self.beat("cubes")
        self.cap("Suýt trúng ở bậc ba: 6³ + 8³ = 9³ − 1")

        def cube(n, c, s):
            sq = Square(side_length=n * s, stroke_color=c, fill_color=c, fill_opacity=0.35, stroke_width=2)
            top = Polygon(sq.get_corner(UL), sq.get_corner(UR), sq.get_corner(UR) + np.array([0.45, 0.3, 0]) * n * s,
                          sq.get_corner(UL) + np.array([0.45, 0.3, 0]) * n * s, stroke_color=c, fill_color=c, fill_opacity=0.55, stroke_width=2)
            side = Polygon(sq.get_corner(UR), sq.get_corner(DR), sq.get_corner(DR) + np.array([0.45, 0.3, 0]) * n * s,
                           sq.get_corner(UR) + np.array([0.45, 0.3, 0]) * n * s, stroke_color=c, fill_color=c, fill_opacity=0.2, stroke_width=2)
            return VGroup(sq, top, side)
        s = 0.2
        c6 = cube(6, CA, s).move_to([-2.9, VIS_Y + 0.5, 0])
        c8 = cube(8, CB, s).move_to([-0.6, VIS_Y + 0.8, 0])
        c9 = cube(9, CC, s).move_to([2.3, VIS_Y + 0.9, 0])
        self.play(FadeIn(c6, shift=0.3 * UP), run_time=0.8)
        self.play(FadeIn(c8, shift=0.3 * UP), run_time=0.8)
        self.play(FadeIn(c9, shift=0.3 * UP), run_time=0.8)
        Q1 = X("{a|6}^{3} {p|+} {b|8}^{3} {eq|=} {s|216 + 512}", 52, cols={"a": CA, "b": CB}).move_to([0, EQ_Y, 0])
        self.play(FadeIn(Q1), run_time=0.6)
        Q2 = X("{s|728} {eq|=} {c|729} {mi|−} {one|1} {eq2|=} {c9|9}^{3} {mi2|−} {one2|1}", 52, cols={"c": CC, "c9": CC, "one": RED, "one2": RED}).move_to([0, EQ_Y, 0])
        morph(self, Q1, Q2, hl=["a", "b", "s"], src={"c": "s"}, rt=1.4)
        miss = Cube(side_length=0.2, fill_color=RED, fill_opacity=0.9, stroke_width=0) if False else Square(0.2, fill_color=RED, fill_opacity=1, stroke_width=0)
        miss.move_to(c9[0].get_corner(UR) + np.array([-0.1, -0.1, 0]))
        self.play(FadeIn(miss, scale=3), flash(miss.get_center(), RED), run_time=0.9)
        self.hold(e)
        self.clear_stage()

        # ---------- The Simpsons ----------
        e = self.beat("simpsons")
        self.cap("1782¹² + 1841¹² = 1922¹² ?")
        P1 = X("{a|1782}^{12} {p|+} {b|1841}^{12} {eq|≟} {c|1922}^{12}", 50, cols={"a": CA, "b": CB, "c": CC}).move_to([0, VIS_Y + 2.2, 0])
        self.play(FadeIn(P1), run_time=0.8)
        calc = VGroup(T("máy tính 10 chữ số:", 24, DIM), T("căn bậc 12 của vế trái = 1922,000000", 30, INK)).arrange(DOWN, buff=0.15).move_to([0, VIS_Y + 0.7, 0])
        self.play(FadeIn(calc), run_time=0.8)
        self.wait(1.0)
        real = T("thật ra = 1921,99999995586…", 30, RED).move_to([0, VIS_Y - 0.4, 0])
        self.play(FadeIn(real, shift=0.2 * DOWN), run_time=0.8)
        P2 = X("{a|chẵn} {p|+} {b|lẻ} {eq|=} {o|lẻ} {ne|≠} {c|chẵn}", 56, cols={"a": CA, "b": CB, "c": CC, "o": GOLD, "ne": RED}).move_to([0, EQ_Y, 0])
        self.play(TransformFromCopy(P1, P2), run_time=1.6)
        self.add(P2)
        self.play(flash(P2["ne"].get_center(), RED), run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- quy về số mũ nhỏ ----------
        e = self.beat("reduce")
        self.cap("Biến đổi 5: a⁶ = (a²)³")
        Rr1 = X("{a|a^{6}} {p|+} {b|b^{6}} {eq|=} {c|c^{6}}", 58, cols={"a": CA, "b": CB, "c": CC}).move_to([0, VIS_Y + 1.6, 0])
        self.play(FadeIn(Rr1), run_time=0.8)
        Rr2 = X("{a|(a^{2})^{3}} {p|+} {b|(b^{2})^{3}} {eq|=} {c|(c^{2})^{3}}", 58, cols={"a": CA, "b": CB, "c": CC}).move_to([0, VIS_Y + 1.6, 0])
        morph(self, Rr1, Rr2, hl=["a", "b", "c"], rt=1.5)
        arrow = para("nghiệm với n = 6 ⇒ nghiệm với n = 3", 30, SOFT, y=VIS_Y + 0.3)
        self.play(FadeIn(arrow), run_time=0.6)
        chips = VGroup()
        for i, (txt, col) in enumerate((("n = 4: Fermat", C2), ("n = 3: Euler", C3), ("n = 5: Dirichlet, Legendre", C4), ("mọi n: Wiles, 1994", GOLD))):
            chips.add(T(txt, 28, col))
        chips.arrange(DOWN, buff=0.35).move_to([0, -1.9, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=0.2 * RIGHT) for c in chips], lag_ratio=0.5), run_time=2.6)
        self.play(flash(chips[-1].get_center(), GOLD), run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt", GOLD)
        lines = [X("{a|a² + b² = c²} {ar|⇒} {b|(a/c)² + (b/c)² = 1}", 40, cols={"b": SOFT}),
                 X("{a|y = t(x + 1)} {ar|⇒} {b|x = (1 − t²)/(1 + t²)} {c|,} {d|y = 2t/(1 + t²)}", 34, cols={"a": CT, "b": CA, "d": CB}),
                 X("{a|t = n/m} {ar|⇒} {b|(m² − n², 2mn, m² + n²)}", 40, cols={"a": CT, "b": GOLD})]
        for l in lines:
            fitw(l, 8.2)
        g = VGroup(*lines).arrange(DOWN, buff=0.8).move_to([0, VIS_Y, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=0.2 * UP) for l in g], lag_ratio=0.6), run_time=3.0)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn", GOLD)
        pz = X("{t|t = 3/4} {ar|→} {q|( ? , ? , ? )}", 56, cols={"t": CT, "q": GOLD}).move_to([0, EQ_Y, 0])
        self.play(FadeIn(pz, shift=0.2 * UP), run_time=1.0)
        self.play(Indicate(pz["q"], color=GOLD), run_time=1.0)
        self.hold(e)
        self.beat("end")
        self.wait(1.0)
