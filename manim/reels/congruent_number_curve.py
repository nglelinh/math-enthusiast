"""Reel congruent-number-curve (chương 1, bài 01_04 BSD).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching congruent_number_curve.py CongruentNumberCurve
Các phép biến đổi: tam giác (a,b,c) diện tích n -> (x,y) = (n(a+c)/b, 2n²(a+c)/b²) trên y² = x³ − n²x; phép ngược
(a,b,c) = ((x²−n²)/y, 2nx/y, (x²+n²)/y); n = 5: (3/2, 20/3, 41/6) -> (25/4, 75/8); nhân đôi 2P cho tam giác mới.
Lời dẫn và mốc giây: vo_scripts_congruent_number_curve.py.
"""
from fractions import Fraction as Fr
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_congruent_number_curve import BEATS


def to_point(a, b, c, n):
    return n * (a + c) / b, 2 * n * n * (a + c) / (b * b)


def to_tri(P, n):
    x, y = P
    return (x * x - n * n) / y, 2 * n * x / y, (x * x + n * n) / y


def add(P, Q, n):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2 and y1 == -y2: return None
    lam = (3 * x1 * x1 - n * n) / (2 * y1) if P == Q else (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return x3, lam * (x1 - x3) - y1


def on_curve(P, n):
    return P[1] ** 2 == P[0] ** 3 - n * n * P[0]


def tri_ok(t, n):
    a, b, c = (abs(v) for v in t)
    return a * a + b * b == c * c and a * b / 2 == n


T345 = (Fr(3), Fr(4), Fr(5))
P6 = to_point(*T345, 6)
assert P6 == (12, 36) and on_curve(P6, 6) and to_tri(P6, 6) == T345
assert 36 ** 2 == 1296 and 12 ** 3 - 36 * 12 == 1296 and 144 - 36 == 108 and 2 * 6 * 12 == 144 and 144 + 36 == 180
T5 = (Fr(3, 2), Fr(20, 3), Fr(41, 6))
assert tri_ok(T5, 5)
P5 = to_point(*T5, 5)
assert P5 == (Fr(25, 4), Fr(75, 8)) and on_curve(P5, 5) and to_tri(P5, 5) == T5
assert Fr(25, 4) ** 3 - 25 * Fr(25, 4) == Fr(5625, 64) == Fr(75, 8) ** 2
T7 = (Fr(35, 12), Fr(24, 5), Fr(337, 60))
assert tri_ok(T7, 7)
lam = (3 * 12 ** 2 - 36) / Fr(2 * 36)
assert lam == Fr(11, 2)
P2 = add(P6, P6, 6)
assert P2 == (Fr(25, 4), Fr(-35, 8)) and on_curve(P2, 6)
Pm2 = (P2[0], -P2[1])
assert Pm2 == (Fr(25, 4), Fr(35, 8))
assert 36 + lam * (Fr(25, 4) - 12) == Fr(35, 8)           # tiếp tuyến cắt lại tại -2P
T2 = tuple(abs(v) for v in to_tri(Pm2, 6))
assert T2 == (Fr(7, 10), Fr(120, 7), Fr(1201, 70)) and tri_ok(T2, 6)
MULT = [P6]
Q = P6
for k in range(2, 5):
    Q = add(Q, P6, 6)
    assert on_curve(Q, 6)
    MULT.append(Q)
TRI = [tuple(abs(v) for v in to_tri(Q, 6)) for Q in MULT]
assert all(tri_ok(t, 6) for t in TRI) and len(set(TRI)) == 4
assert [len(str(TRI[k][2].numerator)) for k in (2, 3)] == [7, 13]


def f2s(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else "%d/%d" % (v.numerator, v.denominator)


NN = 6


def curve_axes(n, xr, yr, size=(7.6, 7.0), center=(0, 1.0)):
    ax = Axes(x_range=list(xr), y_range=list(yr), x_length=size[0], y_length=size[1],
              axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([center[0], center[1], 0])
    return ax


def curve_graph(ax, n, color=SOFT):
    import math
    g = VGroup()
    def f(x): return math.sqrt(max(x ** 3 - n * n * x, 0.0))
    xm = ax.x_range[1]
    for lo, hi in ((-n, 0.0), (n, xm)):
        for sgn in (1, -1):
            g.add(ax.plot(lambda x, s=sgn: s * f(x), x_range=[lo, hi, (hi - lo) / 200], color=color, stroke_width=4, use_smoothing=False))
    # nối hai nửa của vòng kín
    return g


class CongruentNumberCurve(BeatScene):
    TITLE = "Số đồng dư và đường cong elliptic"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Diện tích của tam giác vuông có cạnh hữu tỉ")
        tri = Polygon([-1.2, 2.2, 0], [1.2, 2.2, 0], [-1.2, 5.0, 0], stroke_color=SOFT, stroke_width=4, fill_color=SOFT, fill_opacity=0.15)
        ra = Square(0.22, color=SOFT, stroke_width=2).move_to([-1.09, 2.31, 0])
        self.play(Create(tri), Create(ra), run_time=0.8)
        sd = VGroup(T("4", 30, C4).move_to([-1.65, 3.6, 0]), T("3", 30, C2).move_to([0, 1.85, 0]), T("5", 30, C6).move_to([0.45, 3.9, 0]))
        self.play(FadeIn(sd), run_time=0.5)
        H1 = X("{a|diện tích} {eq|=} {b|3·4//2} {eq2|=} {c|6}", 40, cols={"c": GOLD}).move_to([0, 1.2, 0])
        self.play(FadeIn(H1), run_time=0.6)
        self.play(Create(hl_box(H1["c"])), run_time=0.4)
        rows = VGroup()
        data = [("5", "(3/2, 20/3, 41/6)", True), ("6", "(3, 4, 5)", True), ("7", "(35/12, 24/5, 337/60)", True),
                ("1, 2, 3", "không có tam giác nào", False)]
        for i, (n, t, ok) in enumerate(data):
            r = X("{a|n = %s} {ar|→} {b|%s}" % (n, t), 32, cols={"a": GOLD if ok else RED, "b": MINT if ok else RED}).move_to([0, -1.0 - 0.95 * i, 0])
            fitw(r, 8.3).move_to([0, -1.0 - 0.95 * i, 0])
            rows.add(r)
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.8)
        self.play(FadeIn(T("làm sao biết một số có phải số đồng dư?", 30, SOFT).move_to([0, -5.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- từ điển ----------
        e = self.beat("dictionary")
        self.cap("Biến đổi: tam giác → điểm trên đường cong")
        D1 = X("{a|(a, b, c)} {ar|→} {b|(x, y)}", 46, cols={"b": GOLD}).move_to([0, 5.1, 0])
        self.play(FadeIn(D1), run_time=0.6)
        D2 = X("{x|x} {eq|=} {a|n(a + c)//b}", 54, cols={"a": C2}).move_to([0, 3.0, 0])
        D3 = X("{y|y} {eq|=} {a|2n^{2}(a + c)//b^{2}}", 54, cols={"a": C4}).move_to([0, 1.2, 0])
        self.play(FadeIn(D2, shift=0.15 * UP), run_time=0.8)
        self.play(FadeIn(D3, shift=0.15 * UP), run_time=0.8)
        show_box(self, stmt_box(VGroup(D2, D3), "Phép biến đổi"), 0.7)
        E1 = X("{a|(a, b, c) = (3, 4, 5)} {c|, n = 6}", 38).move_to([0, -1.5, 0])
        self.play(FadeIn(E1), run_time=0.6)
        E2 = X("{x|x} {eq|=} {a|6·(3 + 5)//4} {eq2|=} {z|12}", 42, cols={"z": GOLD}).move_to([0, -2.8, 0])
        E3 = X("{y|y} {eq|=} {a|2·36·(3 + 5)//16} {eq2|=} {z|36}", 42, cols={"z": GOLD}).move_to([0, -4.2, 0])
        self.play(FadeIn(E2, shift=0.15 * UP), run_time=0.8)
        self.play(FadeIn(E3, shift=0.15 * UP), run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- đường cong ----------
        e = self.beat("curve")
        self.cap("Điểm (12, 36) nằm trên y² = x³ − 36x")
        K1 = X("{a|36^{2}} {eq|=} {b|1296}", 40, cols={"b": GOLD}).move_to([-2.2, 4.8, 0])
        K2 = X("{a|12^{3} − 36·12} {eq|=} {b|1728 − 432} {eq2|=} {c|1296}", 38, cols={"c": GOLD}).move_to([0, 3.7, 0])
        fitw(K2, 8.3).move_to([0, 3.7, 0])
        self.play(FadeIn(K1), run_time=0.5)
        self.play(FadeIn(K2), run_time=0.8)
        self.play(Create(hl_box(K1["b"])), Create(hl_box(K2["c"])), run_time=0.5)
        ax = curve_axes(6, (-8, 14, 2), (-40, 40, 10), size=(7.6, 6.2), center=(0, -0.6))
        self.play(Create(ax), run_time=0.6)
        cg = curve_graph(ax, 6)
        self.play(Create(cg), run_time=1.8)
        pts = VGroup(*[glow_dot(ax.c2p(x, 0), MINT, radius=0.08, halo=0.25) for x in (-6, 0, 6)])
        self.play(FadeIn(pts), run_time=0.5)
        P = glow_dot(ax.c2p(12, 36), GOLD, radius=0.12, halo=0.4)
        self.play(FadeIn(P, scale=0.3), flash(ax.c2p(12, 36), GOLD), run_time=0.7)
        self.play(FadeIn(T("(12, 36)", 26, GOLD).move_to(ax.c2p(12, 36) + np.array([-0.9, 0.1, 0]))), run_time=0.4)
        self.play(FadeIn(T("(−6, 0)  (0, 0)  (6, 0): y = 0", 22, MINT).move_to([0, -4.1, 0])), run_time=0.5)
        self.play(FadeIn(T("hai nhánh: vòng kín và nhánh vô hạn", 24, SOFT).move_to([0, -4.8, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- ngược ----------
        e = self.beat("inverse")
        self.cap("Phép ngược: điểm → tam giác")
        I1 = X("{a|a} {eq|=} {b|(x^{2} − n^{2})//y}", 46, cols={"b": C2}).move_to([0, 4.6, 0])
        I2 = X("{a|b} {eq|=} {b|2nx//y}", 46, cols={"b": C4}).move_to([0, 3.0, 0])
        I3 = X("{a|c} {eq|=} {b|(x^{2} + n^{2})//y}", 46, cols={"b": C6}).move_to([0, 1.4, 0])
        for r in (I1, I2, I3):
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.7)
        show_box(self, stmt_box(VGroup(I1, I2, I3), "Phép ngược"), 0.7)
        J = X("{a|(x, y) = (12, 36), n = 6}", 36).move_to([0, -0.7, 0])
        self.play(FadeIn(J), run_time=0.5)
        J1 = X("{a|a} {eq|=} {b|(144 − 36)//36} {eq2|=} {z|3}", 38, cols={"z": C2}).move_to([0, -2.0, 0])
        J2 = X("{a|b} {eq|=} {b|2·6·12//36} {eq2|=} {z|4}", 38, cols={"z": C4}).move_to([0, -3.45, 0])
        J3 = X("{a|c} {eq|=} {b|(144 + 36)//36} {eq2|=} {z|5}", 38, cols={"z": C6}).move_to([0, -4.9, 0])
        for r in (J1, J2, J3):
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.7)
            self.play(Create(hl_box(r["z"])), run_time=0.3)
        self.hold(e)
        self.clear_stage()

        # ---------- n = 5 ----------
        e = self.beat("five")
        self.cap("n = 5: tam giác (3/2, 20/3, 41/6)")
        F1 = X("{a|n = 5} {c|,} {b|(a, b, c) = (3/2, 20/3, 41/6)}", 34, cols={"a": GOLD}).move_to([0, 4.7, 0])
        fitw(F1, 8.3).move_to([0, 4.7, 0])
        self.play(FadeIn(F1), run_time=0.6)
        F2 = X("{x|x} {eq|=} {a|5·(3/2 + 41/6)//20/3} {eq2|=} {z|25//4}", 40, cols={"z": GOLD}).move_to([0, 3.2, 0])
        fitw(F2, 8.3).move_to([0, 3.2, 0])
        F3 = X("{y|y} {eq|=} {a|2·25·(3/2 + 41/6)//(20/3)^{2}} {eq2|=} {z|75//8}", 40, cols={"z": GOLD}).move_to([0, 1.5, 0])
        fitw(F3, 8.3).move_to([0, 1.5, 0])
        self.play(FadeIn(F2, shift=0.15 * UP), run_time=0.9)
        self.play(FadeIn(F3, shift=0.15 * UP), run_time=0.9)
        F4 = X("{a|(75/8)^{2}} {eq|=} {b|5625//64}", 42, cols={"b": GOLD}).move_to([0, -0.5, 0])
        F5 = X("{a|(25/4)^{3} − 25·(25/4)} {eq|=} {c|5625//64}", 40, cols={"c": GOLD}).move_to([0, -2.3, 0])
        fitw(F5, 8.4).move_to([0, -2.3, 0])
        self.play(FadeIn(F4), run_time=0.7)
        self.play(FadeIn(F5), run_time=0.9)
        self.play(Create(hl_box(F4["b"])), Create(hl_box(F5["c"])), run_time=0.5)
        self.play(FadeIn(T("(25/4, 75/8) nằm trên y² = x³ − 25x", 34, MINT).move_to([0, -4.2, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tiêu chuẩn ----------
        e = self.beat("criterion")
        self.cap("Số đồng dư ⇔ điểm hữu tỉ có y ≠ 0")
        C1_ = X("{a|tam giác hữu tỉ} {ar|⇄} {b|điểm hữu tỉ, y ≠ 0}", 36, cols={"b": GOLD}).move_to([0, 4.6, 0])
        self.play(FadeIn(C1_), run_time=0.7)
        C2_ = X("{a|y = 0:} {b|(0, 0), (n, 0), (−n, 0)}", 38, cols={"b": MINT}).move_to([0, 3.1, 0])
        self.play(FadeIn(C2_), FadeIn(step_tag("ba điểm này ứng với tam giác suy biến", 2.3, SOFT, 24)), run_time=0.7)
        C3_ = X("{a|y^{2} = x^{3} − n^{2}x}", 56, cols={"a": GOLD}).move_to([0, 0.6, 0])
        self.play(FadeIn(C3_), run_time=0.6)
        C4_ = X("{a|n đồng dư} {eq|⇔} {b|còn điểm hữu tỉ khác}", 38, cols={"a": GOLD}).move_to([0, -1.1, 0])
        fitw(C4_, 8.3).move_to([0, -1.1, 0])
        self.play(FadeIn(C4_), run_time=0.6)
        show_box(self, stmt_box(VGroup(C3_, C4_), "Định lý"), 0.7)
        self.play(FadeIn(X("{a|n = 1:} {b|không có}", 38, cols={"b": RED}).move_to([0, -3.4, 0])), run_time=0.6)
        self.play(FadeIn(T("(chính là định lý Fermat về x⁴ − y⁴ = z²)", 26, SOFT).move_to([0, -4.3, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- nhân đôi ----------
        e = self.beat("doubling")
        self.cap("Tiếp tuyến tại P sinh điểm mới")
        ax = curve_axes(6, (-8, 14, 2), (-40, 40, 10), size=(7.6, 6.0), center=(0, 1.6))
        cg = curve_graph(ax, 6)
        self.play(Create(ax), Create(cg), run_time=1.2)
        Pd = glow_dot(ax.c2p(12, 36), GOLD, radius=0.12, halo=0.4)
        Pl = T("P = (12, 36)", 24, GOLD).move_to(ax.c2p(12, 36) + np.array([-1.2, 0.35, 0]))
        self.play(FadeIn(Pd, scale=0.3), FadeIn(Pl), run_time=0.6)
        slope = 5.5
        line = ax.plot(lambda x: 36 + slope * (x - 12), x_range=[3.5, 13, 0.1], color=RED, stroke_width=3)
        self.play(Create(line), run_time=1.0)
        Qd = glow_dot(ax.c2p(6.25, 4.375), RED, radius=0.1, halo=0.3)
        self.play(FadeIn(Qd, scale=0.3), flash(ax.c2p(6.25, 4.375), RED), run_time=0.7)
        slabel = X("{a|hệ số góc} {eq|=} {b|(3x^{2} − n^{2})//2y} {eq2|=} {c|11//2}", 30, cols={"c": GOLD}).move_to([0, -2.4, 0])
        fitw(slabel, 8.3).move_to([0, -2.4, 0])
        self.play(FadeIn(slabel), run_time=0.7)
        Q3 = X("{a|điểm mới} {eq|=} {b|(25/4, 35/8)}", 38, cols={"b": RED}).move_to([0, -3.6, 0])
        self.play(FadeIn(Q3), run_time=0.6)
        T2s = X("{a|tam giác mới:} {b|(7/10, 120/7, 1201/70)}", 32, cols={"b": MINT}).move_to([0, -4.6, 0])
        fitw(T2s, 8.3).move_to([0, -4.6, 0])
        self.play(FadeIn(T2s), run_time=0.7)
        self.hold(e)
        self.clear_stage()

        # ---------- vô hạn ----------
        e = self.beat("many")
        self.cap("Một tam giác sinh vô hạn tam giác cùng diện tích 6")
        names = ["P", "2P", "3P", "4P"]
        rows = VGroup()
        for k in range(4):
            a, b, c = TRI[k]
            if k < 2:
                desc = "(%s, %s, %s)" % (f2s(a), f2s(b), f2s(c))
            else:
                desc = "c = %s / %s" % ("%d chữ số" % len(str(c.numerator)), "%d chữ số" % len(str(c.denominator)))
            r = X("{a|%s} {ar|→} {b|%s}" % (names[k], desc), 34, cols={"a": spectral_n(k, 4), "b": INK}).move_to([0, 4.2 - 1.15 * k, 0])
            fitw(r, 8.3).move_to([0, 4.2 - 1.15 * k, 0])
            rows.add(r)
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.9)
            self.play(Create(hl_box(r["a"], spectral_n(k, 4))), run_time=0.3)
        # biểu đồ số chữ số
        bars = VGroup()
        digs = [len(str(TRI[k][2].denominator)) + len(str(TRI[k][2].numerator)) for k in range(4)]
        for k, dg in enumerate(digs):
            h = 0.09 * dg
            b = Rectangle(width=1.0, height=h, stroke_width=0, fill_color=spectral_n(k, 4), fill_opacity=0.9).move_to([-2.4 + 1.6 * k, -3.3 + h / 2, 0])
            bars.add(VGroup(b, T(names[k], 24, INK).next_to(b, DOWN, buff=0.12), T(str(dg), 22, INK).next_to(b, UP, buff=0.08)))
        self.play(LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.25), run_time=1.6)
        self.play(FadeIn(T("tổng số chữ số tử + mẫu của cạnh huyền", 24, DIM).move_to([0, -4.3, 0])), run_time=0.4)
        self.play(FadeIn(T("diện tích luôn bằng 6", 36, GOLD).move_to([0, -5.1, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("tam giác hữu tỉ diện tích n ⇄ điểm hữu tỉ, y ≠ 0", GOLD), ("trên y² = x³ − n²x", SOFT),
               ("luật cộng điểm: 1 tam giác ⇒ vô hạn tam giác", MINT), ("n đồng dư ⇔ hạng đường cong > 0", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.4, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[0], "Định lý"), 0.5)
        show_box(self, stmt_box(grp[3], "Hệ quả"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("(3/2, 20/3, 41/6), n = 5", 36, GOLD, y=-2.8), para("điểm trên y² = x³ − 25x?", 32, INK, y=-4.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
