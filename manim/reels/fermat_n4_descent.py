"""Reel fermat-n4-descent (chương 5, bài 05_08 Định lý lớn Fermat).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching fermat_n4_descent.py FermatN4Descent
Các phép biến đổi: x⁴+y⁴=z² -> (x²)²+(y²)²=z² -> tham số hoá Pitago (m,n) -> x²+n²=m² -> tham số hoá (r,s)
-> (y/2)² = rs(r²+s²) -> r=a², s=b² -> a⁴+b⁴=c² với c < z (lùi vô hạn).
Lời dẫn và mốc giây: vo_scripts_fermat_n4_descent.py.
"""
from math import gcd, isqrt
import random
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_fermat_n4_descent import BEATS


def issq(v):
    return v >= 0 and isqrt(v) ** 2 == v


assert not any(issq(x ** 4 + y ** 4) for x in range(1, 200) for y in range(1, 200))
TRI = []
for m in range(2, 31):
    for n in range(1, m):
        if gcd(m, n) == 1 and (m - n) % 2 == 1:
            a, b = m * m - n * n, 2 * m * n
            assert a * a + b * b == (m * m + n * n) ** 2
            TRI.append((m, n, a, b))
assert len(TRI) > 100 and not any(issq(a) and issq(b) for _, _, a, b in TRI)
ONE = [(m, n) for m, n, a, b in TRI if issq(a) or issq(b)]
assert len(ONE) > 5
random.seed(1)
for _ in range(200):                       # đồng nhất thức và chuỗi bất đẳng thức của bước lùi
    r, s = random.randint(1, 50), random.randint(1, 50)
    m, n = r * r + s * s, 2 * r * s
    assert 2 * m * n == 4 * r * s * (r * r + s * s)
    c2 = r * r + s * s
    assert c2 <= m * m < m * m + n * n
assert (3 ** 2 + 4 ** 2 == 5 ** 2) and (2 * 5 * 4, 25 - 16, 25 + 16) == (40, 9, 41)

EQ = [4.6, 3.1, 1.6]


class FermatN4Descent(BeatScene):
    TITLE = "Fermat: x⁴ + y⁴ = z² vô nghiệm"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Có x, y, z nguyên dương nào không?")
        H0 = X("{a|x^{4}} {p|+} {b|y^{4}} {eq|=} {c|z^{2}}", 60).move_to([0, 4.7, 0])
        self.play(FadeIn(H0), run_time=0.7)
        rows = VGroup()
        for i, (x, y) in enumerate(((1, 1), (1, 2), (2, 3), (1, 3))):
            v = x ** 4 + y ** 4
            r = X("{a|%d^{4} + %d^{4}} {eq|=} {b|%d} {q|không phải bình phương}" % (x, y, v), 34, cols={"b": GOLD, "q": RED}).move_to([0, 3.0 - 1.0 * i, 0])
            fitw(r, 8.3).move_to([0, 3.0 - 1.0 * i, 0])
            rows.add(r)
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.7)
        claim = X("{a|không có nghiệm nguyên dương}", 40, cols={"a": GOLD}).move_to([0, -1.5, 0])
        self.play(FadeIn(claim), run_time=0.6)
        show_box(self, stmt_box(claim, "Định lý Fermat"))
        self.play(FadeIn(T("⇒ x⁴ + y⁴ = z⁴ cũng vô nghiệm", 34, SOFT).move_to([0, -3.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- dò ----------
        e = self.beat("scan")
        self.cap("Bộ ba Pitago nào có hai cạnh đều chính phương?")
        ax = Axes(x_range=[0, 31, 5], y_range=[0, 31, 5], x_length=6.6, y_length=6.6,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, 1.6, 0])
        labs = VGroup(*[T(str(v), 20, DIM).move_to(ax.c2p(v, 0) + 0.3 * DOWN) for v in (5, 10, 15, 20, 25, 30)],
                      *[T(str(v), 20, DIM).move_to(ax.c2p(0, v) + 0.3 * LEFT) for v in (5, 10, 15, 20, 25, 30)],
                      T("m", 24, SOFT).move_to(ax.c2p(31, 0) + 0.3 * DOWN), T("n", 24, SOFT).move_to(ax.c2p(0, 31) + 0.3 * UP))
        self.play(Create(ax), FadeIn(labs), run_time=0.8)
        dots = VGroup(*[Dot(ax.c2p(m, n), radius=0.06, color=SOFT) for m, n, a, b in TRI])
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in dots], lag_ratio=0.01), run_time=2.5)
        gold = VGroup(*[glow_dot(ax.c2p(m, n), GOLD, radius=0.09, halo=0.28) for m, n in ONE])
        self.play(LaggedStart(*[FadeIn(g, scale=0.3) for g in gold], lag_ratio=0.08), run_time=1.6)
        self.play(FadeIn(fitw(T("xanh: không cạnh nào chính phương   vàng: một cạnh chính phương", 22, INK), 8.2).move_to([0, -2.5, 0])), run_time=0.5)
        self.play(FadeIn(T("cả hai cạnh: không có chấm nào", 36, RED).move_to([0, -3.6, 0])), run_time=0.7)
        self.hold(e)
        self.clear_stage()

        # ---------- dựng ----------
        e = self.beat("setup")
        self.cap("Lùi vô hạn: lấy nghiệm có z nhỏ nhất")
        S0 = X("{a|x^{4} + y^{4}} {eq|=} {b|z^{2}}", 50).move_to([0, 4.8, 0])
        self.play(FadeIn(S0), run_time=0.5)
        S1 = X("{a|(x^{2})^{2} + (y^{2})^{2}} {eq|=} {b|z^{2}}", 46).move_to([0, 3.4, 0])
        S0b = S0.copy(); self.add(S0b)
        self.play(FadeIn(step_tag("(x, y) nguyên tố cùng nhau", 4.1, SOFT, 24)), run_time=0.3)
        morph(self, S0b, S1, hl=["a"], rt=1.3)
        S2 = X("{a|(x², y², z)} {c|là bộ ba Pitago nguyên thủy}", 36, cols={"a": GOLD}).move_to([0, 1.9, 0])
        fitw(S2, 8.3).move_to([0, 1.9, 0])
        self.play(FadeIn(S2), run_time=0.7)
        R1 = X("{a|x^{2}} {eq|=} {b|m^{2} − n^{2}}", 44, cols={"b": C2}).move_to([0, 0.2, 0])
        R2 = X("{a|y^{2}} {eq|=} {b|2mn}", 44, cols={"b": C4}).move_to([0, -1.1, 0])
        R3 = X("{a|z} {eq|=} {b|m^{2} + n^{2}}", 44, cols={"b": C6}).move_to([0, -2.4, 0])
        for r in (R1, R2, R3):
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.7)
        self.play(FadeIn(T("(y chẵn, gcd(m, n) = 1, m và n khác tính chẵn lẻ)", 24, SOFT).move_to([0, -3.4, 0])), run_time=0.5)
        show_box(self, stmt_box(VGroup(R1, R2, R3), "Tham số hoá"), 0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- lần hai ----------
        e = self.beat("second")
        self.cap("Dòng đầu lại là một bộ ba Pitago")
        T1 = X("{a|x^{2}} {eq|=} {b|m^{2} − n^{2}}", 48, cols={"b": C2}).move_to([0, 4.7, 0])
        self.play(FadeIn(T1), run_time=0.6)
        T2 = X("{a|x^{2} + n^{2}} {eq|=} {b|m^{2}}", 48, cols={"b": C2}).move_to([0, 3.1, 0])
        T1b = T1.copy(); self.add(T1b)
        self.play(FadeIn(step_tag("chuyển n² sang vế trái", 2.0, SOFT, 24)), run_time=0.3)
        morph(self, T1b, T2, hl=["a"], rt=1.3)
        show_box(self, stmt_box(T2, "Bộ ba mới"))
        T3 = X("{a|x} {eq|=} {b|r^{2} − s^{2}}", 46, cols={"b": C3}).move_to([0, 0.3, 0])
        T4 = X("{a|n} {eq|=} {b|2rs}", 46, cols={"b": C4}).move_to([0, -1.0, 0])
        T5 = X("{a|m} {eq|=} {b|r^{2} + s^{2}}", 46, cols={"b": C5}).move_to([0, -2.3, 0])
        self.play(FadeIn(step_tag("x lẻ nên n chẵn", 1.2, SOFT, 24)), run_time=0.3)
        for r in (T3, T4, T5):
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.7)
        self.play(FadeIn(T("(gcd(r, s) = 1, r và s khác tính chẵn lẻ)", 24, SOFT).move_to([0, -3.4, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- kết hợp ----------
        e = self.beat("combine")
        self.cap("Thế vào y² = 2mn: tách thành ba thừa số chính phương")
        C0 = X("{a|y^{2}} {eq|=} {b|2mn} {eq2|=} {c|2(r^{2}+s^{2})(2rs)}", 44).move_to([0, 4.7, 0])
        fitw(C0, 8.3).move_to([0, 4.7, 0])
        self.play(FadeIn(C0), run_time=0.7)
        C1_ = X("{a|y^{2}} {eq|=} {c|4rs(r^{2}+s^{2})}", 48, cols={"c": GOLD}).move_to([0, 3.2, 0])
        C0b = C0.copy(); self.add(C0b)
        morph(self, C0b, C1_, hl=["b"], rt=1.2)
        C2_ = X("{a|(y/2)^{2}} {eq|=} {r|r} {x|·} {s|s} {x2|·} {q|(r^{2}+s^{2})}", 46, cols={"r": C2, "s": C4, "q": C6}).move_to([0, 1.6, 0])
        C1b = C1_.copy(); self.add(C1b)
        self.play(FadeIn(step_tag("chia 4", 2.4, SOFT, 24)), run_time=0.3)
        morph(self, C1b, C2_, hl=["a"], src={"r": "c", "s": "c", "q": "c"}, rt=1.3)
        self.play(FadeIn(step_tag("ba thừa số đôi một nguyên tố cùng nhau, tích là chính phương", 0.5, SOFT, 24)), run_time=0.4)
        D1 = X("{r|r} {eq|=} {a|a^{2}}", 44, cols={"a": C2}).move_to([-2.5, -1.0, 0])
        D2 = X("{s|s} {eq|=} {b|b^{2}}", 44, cols={"b": C4}).move_to([2.2, -1.0, 0])
        D3 = X("{q|r^{2} + s^{2}} {eq|=} {c|c^{2}}", 44, cols={"c": C6}).move_to([0, -2.4, 0])
        self.play(FadeIn(D1), FadeIn(D2), run_time=0.8)
        self.play(FadeIn(D3), run_time=0.7)
        self.play(FadeIn(T("mỗi thừa số là một số chính phương", 30, GOLD).move_to([0, -3.7, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- nhỏ hơn ----------
        e = self.beat("smaller")
        self.cap("Thay r = a², s = b²: một nghiệm mới, nhỏ hơn")
        N1 = X("{a|r^{2} + s^{2}} {eq|=} {b|c^{2}}", 48).move_to([0, 4.7, 0])
        self.play(FadeIn(N1), run_time=0.5)
        N2 = X("{a|a^{4} + b^{4}} {eq|=} {b|c^{2}}", 56, cols={"a": GOLD}).move_to([0, 3.2, 0])
        N1b = N1.copy(); self.add(N1b)
        self.play(FadeIn(step_tag("r = a², s = b²", 2.05, SOFT, 24)), run_time=0.3)
        morph(self, N1b, N2, hl=["a"], rt=1.3)
        show_box(self, stmt_box(N2, "Nghiệm mới"))
        ch = X("{c|c} {l1|≤} {c2|c^{2}} {e1|=} {m|m} {l2|≤} {m2|m^{2}} {l3|<} {z|m^{2} + n^{2}} {e2|=} {zz|z}", 36, cols={"c": C2, "zz": GOLD}).move_to([0, 0.4, 0])
        fitw(ch, 8.4).move_to([0, 0.4, 0])
        ch_parts = [ch[k] for k in ch.keys]
        self.play(LaggedStart(*[FadeIn(p) for p in ch_parts], lag_ratio=0.12), run_time=2.2)
        self.play(FadeIn(step_tag("c² = r² + s² = m", -0.5, SOFT, 24)), run_time=0.4)
        fin = X("{a|c} {l|<} {b|z}", 70, cols={"a": C2, "b": GOLD}).move_to([0, -2.4, 0])
        self.play(FadeIn(fin), flash(fin.get_center(), GOLD), run_time=0.7)
        show_box(self, stmt_box(fin, "Nhỏ hơn"))
        self.hold(e)
        self.clear_stage()

        # ---------- lùi vô hạn ----------
        e = self.beat("descent")
        self.cap("Dãy z giảm mãi: không thể")
        vals = [9.0, 6.4, 4.4, 3.0, 1.9, 1.1, 0.55]
        bars = VGroup()
        for i, h in enumerate(vals):
            b = Rectangle(width=0.8, height=h * 0.62, stroke_width=0, fill_color=spectral_n(i, len(vals)), fill_opacity=0.9)
            b.move_to([-3.2 + 1.05 * i, 3.4 - 0.1 + (h * 0.62) / 2 - 4.5, 0])
            bars.add(b)
        base = Line([-3.8, -1.1, 0], [3.9, -1.1, 0], color=DIM, stroke_width=3)
        self.play(Create(base), run_time=0.4)
        labels = ["z", "c", "c'", "c''", "…", "…", "…"]
        for i, b in enumerate(bars):
            b.move_to([-3.2 + 1.05 * i, -1.1 + b.height / 2, 0])
            self.play(GrowFromEdge(b, DOWN), FadeIn(T(labels[i], 26, INK).move_to([-3.2 + 1.05 * i, -1.5, 0])), run_time=0.7)
        Z = X("{a|z} {l|>} {b|c} {l2|>} {c|c'} {l3|>} {d|c''} {l4|>} {e|…}", 40, cols={"a": GOLD}).move_to([0, 3.4, 0])
        self.play(FadeIn(Z), run_time=0.7)
        self.play(FadeIn(T("số nguyên dương không thể giảm mãi", 32, RED).move_to([0, -2.6, 0])), run_time=0.6)
        fin2 = X("{a|giả sử sai:} {b|không có nghiệm}", 44, cols={"b": GOLD}).move_to([0, -4.0, 0])
        self.play(FadeIn(fin2), run_time=0.6)
        show_box(self, stmt_box(fin2, "Kết luận"))
        self.hold(e)
        self.clear_stage()

        # ---------- hệ quả ----------
        e = self.beat("consequence")
        self.cap("Hai hệ quả")
        K1 = X("{a|x^{4} + y^{4}} {eq|=} {b|z^{4}} {eq2|=} {c|(z^{2})^{2}}", 46, cols={"c": GOLD}).move_to([0, 4.7, 0])
        self.play(FadeIn(K1), run_time=0.7)
        K2 = X("{a|x^{4} + y^{4} = z^{4}:} {b|vô nghiệm}", 44, cols={"b": RED}).move_to([0, 3.2, 0])
        fitw(K2, 8.3).move_to([0, 3.2, 0])
        self.play(FadeIn(K2), run_time=0.6)
        show_box(self, stmt_box(K2, "Fermat, n = 4"))
        # tam giác vuông
        tri = Polygon([-1.5, -0.3, 0], [1.5, -0.3, 0], [-1.5, -3.1, 0], stroke_color=SOFT, stroke_width=4, fill_color=SOFT, fill_opacity=0.15)
        ra = Square(0.25, color=SOFT, stroke_width=2).move_to([-1.375, -0.425, 0])
        self.play(Create(tri), Create(ra), run_time=0.9)
        self.play(FadeIn(T("a", 28, C2).move_to([0, 0.05, 0])), FadeIn(T("b", 28, C4).move_to([-1.85, -1.7, 0])), FadeIn(T("c", 28, C6).move_to([0.35, -1.6, 0])), run_time=0.5)
        self.play(FadeIn(X("{a|diện tích} {eq|=} {b|ab//2} {ne|≠} {c|k^{2}}", 38, cols={"c": RED}).move_to([0, -3.9, 0])), run_time=0.7)
        self.play(FadeIn(T("cạnh nguyên ⇒ diện tích không bao giờ là số chính phương", 24, SOFT).move_to([0, -4.8, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("giả sử có nghiệm với z nhỏ nhất", SOFT), ("Pitago hai lần: (m, n) rồi (r, s)", MINT),
               ("r = a², s = b² ⇒ a⁴ + b⁴ = c²", GOLD), ("c < z: lùi vô hạn, mâu thuẫn", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.4, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[2], "Bước then chốt"), 0.5)
        show_box(self, stmt_box(grp[3], "Định lý"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("x⁴ + y⁴ = z⁴ có nghiệm", 36, GOLD, y=-2.8), para("⇒ x⁴ + y⁴ = w² có nghiệm. w = ?", 32, INK, y=-4.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
