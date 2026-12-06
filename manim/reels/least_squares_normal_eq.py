"""Reel least-squares-normal-eq (chương 3, bài 03_03 Đại số tuyến tính).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching least_squares_normal_eq.py LeastSquaresNormalEq
Các phép biến đổi: ‖Ax−b‖² = (Ax−b)ᵀ(Ax−b) = xᵀAᵀAx − 2bᵀAx + bᵀb -> gradient 2AᵀAx − 2Aᵀb = 0 -> AᵀAx = Aᵀb;
ví dụ 4 điểm: [[4,6],[6,14]]·(c,m) = (9,18) -> c = m = 0,9; phần dư r ⟂ cột của A.
Lời dẫn và mốc giây: vo_scripts_least_squares_normal_eq.py.
"""
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_least_squares_normal_eq import BEATS

PX = np.array([0.0, 1.0, 2.0, 3.0])
PY = np.array([1.0, 2.0, 2.0, 4.0])
AM = np.vstack([np.ones(4), PX]).T
ATA, ATB = AM.T @ AM, AM.T @ PY
assert (ATA == [[4, 6], [6, 14]]).all() and (ATB == [9, 18]).all()
SOL = np.linalg.solve(ATA, ATB)
assert np.allclose(SOL, [0.9, 0.9])
FIT = AM @ SOL
RES = PY - FIT
assert np.allclose(FIT, [0.9, 1.8, 2.7, 3.6]) and np.allclose(RES, [0.1, 0.2, -0.7, 0.4])
assert np.allclose(AM.T @ RES, 0) and abs((RES ** 2).sum() - 0.7) < 1e-12
assert np.allclose(4 * 0.9 + 6 * 0.9, 9) and np.allclose(6 * 0.9 + 14 * 0.9, 18)
rng = np.random.default_rng(7)
x0 = SOL
f = lambda x: ((AM @ x - PY) ** 2).sum()
for _ in range(500):        # SOL là cực tiểu
    d = rng.normal(size=2)
    assert f(x0 + 0.05 * d) >= f(x0) - 1e-12
# gradient 2AᵀAx − 2Aᵀb bằng 0 tại SOL; kiểm tra bằng sai phân
g = lambda x: np.array([(f(x + 1e-6 * e) - f(x - 1e-6 * e)) / 2e-6 for e in np.eye(2)])
assert np.allclose(g(SOL), 0, atol=1e-6) and np.allclose(g(np.array([0.5, 0.2])), 2 * ATA @ [0.5, 0.2] - 2 * ATB, atol=1e-5)
A3 = np.vstack([PX ** 0, PX, PX ** 2]).T
C3 = np.linalg.solve(A3.T @ A3, A3.T @ PY)
assert np.allclose(C3, [1.15, 0.15, 0.25]) and abs(((A3 @ C3 - PY) ** 2).sum() - 0.45) < 1e-9
# câu đố
PZX = np.array([0.0, 1.0, 2.0]); PZY = np.array([1.0, 1.0, 4.0])
AZ = np.vstack([np.ones(3), PZX]).T
SZ = np.linalg.solve(AZ.T @ AZ, AZ.T @ PZY)
assert np.allclose(SZ, [0.5, 1.5])

SQ_Y = 3.0     # (không dùng)


def stats(c, m):
    r = PY - (c + m * PX)
    return float((r ** 2).sum())


class LeastSquaresNormalEq(BeatScene):
    TITLE = "Bình phương tối thiểu và phương trình chuẩn"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Đường thẳng gần bốn điểm nhất")
        ax = Axes(x_range=[-0.5, 3.8, 1], y_range=[-0.5, 5.2, 1], x_length=7.0, y_length=6.2,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, 1.8, 0])
        self.play(Create(ax), run_time=0.7)
        pts = VGroup(*[glow_dot(ax.c2p(x, y), GOLD, radius=0.12, halo=0.35) for x, y in zip(PX, PY)])
        self.play(LaggedStart(*[FadeIn(p, scale=0.3) for p in pts], lag_ratio=0.2), run_time=1.0)
        cm = ValueTracker(0.0)
        mm = ValueTracker(1.0)
        # c = tung độ gốc, m = hệ số góc
        def line_mob():
            c, m = cm.get_value(), mm.get_value()
            return Line(ax.c2p(-0.5, c - 0.5 * m), ax.c2p(3.8, c + 3.8 * m), color=SOFT, stroke_width=5)
        def squares():
            c, m = cm.get_value(), mm.get_value()
            g = VGroup()
            for x, y in zip(PX, PY):
                yy = c + m * x
                d = y - yy
                p0 = ax.c2p(x, yy); p1 = ax.c2p(x, y)
                side = abs(p1[1] - p0[1])
                if side < 1e-3:
                    continue
                sq = Rectangle(width=side, height=side, stroke_width=2, stroke_color=RED, fill_color=RED, fill_opacity=0.25)
                sq.move_to(np.array([p0[0] + side / 2, (p0[1] + p1[1]) / 2, 0]))
                g.add(sq, Line(p0, p1, color=RED, stroke_width=3))
            return g
        ln = always_redraw(line_mob)
        sqs = always_redraw(squares)
        self.play(FadeIn(ln), FadeIn(sqs), run_time=0.6)
        S0 = T("Σ sai lệch² = %s" % ("%.2f" % stats(0.0, 1.0)).replace(".", ","), 32, RED).move_to([0, -2.2, 0])
        self.play(FadeIn(S0), run_time=0.4)
        self.play(cm.animate.set_value(0.5), mm.animate.set_value(0.5), run_time=2.0)
        S1 = T("Σ sai lệch² = %s" % ("%.2f" % stats(0.5, 0.5)).replace(".", ","), 32, RED).move_to([0, -2.2, 0])
        self.play(FadeOut(S0), FadeIn(S1), run_time=0.4)
        self.play(cm.animate.set_value(1.4), mm.animate.set_value(0.6), run_time=2.0)
        S2 = T("Σ sai lệch² = %s" % ("%.2f" % stats(1.4, 0.6)).replace(".", ","), 32, RED).move_to([0, -2.2, 0])
        self.play(FadeOut(S1), FadeIn(S2), run_time=0.4)
        self.play(cm.animate.set_value(0.9), mm.animate.set_value(0.9), run_time=2.5)
        S3 = T("Σ sai lệch² = 0,70  (nhỏ nhất)", 32, MINT).move_to([0, -2.2, 0])
        self.play(FadeOut(S2), FadeIn(S3), run_time=0.4)
        self.play(FadeIn(T("làm sao tìm đường này mà không dò?", 30, GOLD).move_to([0, -3.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- ma trận ----------
        e = self.beat("matrix")
        self.cap("Mỗi điểm cho một phương trình: c + m·x = y")
        for k, (txt, yy) in enumerate([("c + m·0 = 1", 4.7), ("c + m·1 = 2", 3.9), ("c + m·2 = 2", 3.1), ("c + m·3 = 4", 2.3)]):
            r = X("{a|%s}" % txt, 36).move_to([0, yy, 0])
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.5)
        RY = [0.4 - 0.9 * i for i in range(4)]
        def bracket(x, side):
            top, bot = RY[0] + 0.5, RY[3] - 0.5
            d = 0.18 * side
            return VMobject(stroke_color=DIM, stroke_width=5).set_points_as_corners([[x + d, top, 0], [x, top, 0], [x, bot, 0], [x + d, bot, 0]])
        def col(vals, x, color, rows):
            return VGroup(*[T(v, 38, color).move_to([x, RY[r], 0]) for v, r in zip(vals, rows)])
        cA1 = col(["1", "1", "1", "1"], -2.9, C2, range(4))
        cA2 = col(["0", "1", "2", "3"], -1.7, C4, range(4))
        cx = col(["c", "m"], 0.2, GOLD, [1, 2])
        cb = col(["1", "2", "2", "4"], 2.7, C6, range(4))
        lab = VGroup(T("A", 34, SOFT).move_to([-2.3, 1.45, 0]), T("x", 34, GOLD).move_to([0.2, 1.45, 0]), T("b", 34, C6).move_to([2.7, 1.45, 0]))
        eqm = T("=", 40, INK).move_to([1.5, (RY[0] + RY[3]) / 2, 0])
        brs = VGroup(bracket(-3.5, 1), bracket(-1.1, -1), bracket(-0.4, 1), bracket(0.8, -1), bracket(2.2, 1), bracket(3.2, -1))
        self.play(FadeIn(cA1), FadeIn(cA2), FadeIn(brs[:2]), run_time=0.6)
        self.play(FadeIn(cx), FadeIn(brs[2:4]), FadeIn(eqm), FadeIn(cb), FadeIn(brs[4:]), FadeIn(lab), run_time=0.8)
        AX = X("{a|Ax} {eq|=} {b|b}", 56, cols={"a": GOLD, "b": C6}).move_to([0, -3.9, 0])
        self.play(FadeIn(AX), run_time=0.6)
        self.play(FadeIn(T("4 phương trình, 2 ẩn: vô nghiệm", 30, RED).move_to([0, -5.0, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- khai triển ----------
        e = self.beat("expand")
        self.cap("Biến đổi 1: bình phương độ dài = tích vô hướng")
        E0 = X("{a|‖Ax − b‖²}", 56, cols={"a": GOLD}).move_to([0, 4.7, 0])
        self.play(FadeIn(E0), run_time=0.6)
        E1 = X("{a|(Ax − b)ᵀ(Ax − b)}", 52).move_to([0, 3.2, 0])
        E0b = E0.copy(); self.add(E0b)
        self.play(FadeIn(step_tag("‖v‖² = vᵀv", 4.05, SOFT, 26)), run_time=0.3)
        morph(self, E0b, E1, hl=["a"], rt=1.4)
        E2 = X("{a|xᵀAᵀAx} {m1|−} {b|2bᵀAx} {p|+} {c|bᵀb}", 50, cols={"a": C2, "b": C4, "c": DIM}).move_to([0, 0.9, 0])
        E1b = E1.copy(); self.add(E1b)
        self.play(FadeIn(step_tag("khai triển, (Ax)ᵀb = bᵀAx", 2.2, SOFT, 26)), run_time=0.3)
        morph(self, E1b, E2, hl=["a"], rt=1.6)
        show_box(self, stmt_box(E2, "Khai triển"))
        self.play(FadeIn(T("hàm bậc hai theo x", 30, MINT).move_to([0, -1.3, 0])), run_time=0.5)
        self.play(FadeIn(T("(giống ax² − 2bx + c, nhưng với vectơ)", 26, DIM).move_to([0, -2.2, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- gradient ----------
        e = self.beat("gradient")
        self.cap("Biến đổi 2: gradient bằng 0")
        G0 = X("{a|∇(xᵀAᵀAx)} {eq|=} {b|2AᵀAx}", 46, cols={"b": C2}).move_to([0, 4.7, 0])
        G1 = X("{a|∇(−2bᵀAx)} {eq|=} {b|−2Aᵀb}", 46, cols={"b": C4}).move_to([0, 3.3, 0])
        G2 = X("{a|∇(bᵀb)} {eq|=} {b|0}", 46, cols={"b": DIM}).move_to([0, 1.9, 0])
        for r in (G0, G1, G2):
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.8)
        G3 = X("{a|2AᵀAx} {m|−} {b|2Aᵀb} {eq|=} {z|0}", 52, cols={"a": C2, "b": C4, "z": GOLD}).move_to([0, 0.5, 0])
        self.play(FadeIn(G3), run_time=0.8)
        G4 = X("{a|AᵀAx} {eq|=} {b|Aᵀb}", 62, cols={"a": GOLD, "b": GOLD}).move_to([0, -2.1, 0])
        G3b = G3.copy(); self.add(G3b)
        self.play(FadeIn(step_tag("chuyển vế, chia 2", -0.3, SOFT, 26)), run_time=0.3)
        morph(self, G3b, G4, hl=["m"], rt=1.4)
        show_box(self, stmt_box(G4, "Phương trình chuẩn"))
        self.play(FadeIn(T("hệ 2×2 cho bài toán 4 phương trình", 28, MINT).move_to([0, -4.1, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- giải ----------
        e = self.beat("solve")
        self.cap("Áp dụng: AᵀA và Aᵀb")
        V1 = X("{a|AᵀA} {eq|=} {b|[[4, 6], [6, 14]]}", 44, cols={"b": C2}).move_to([0, 4.7, 0])
        V2 = X("{a|Aᵀb} {eq|=} {b|(9, 18)}", 44, cols={"b": C4}).move_to([0, 3.5, 0])
        self.play(FadeIn(V1), run_time=0.7)
        self.play(FadeIn(V2), run_time=0.7)
        W1 = X("{a|4c + 6m} {eq|=} {b|9}", 52).move_to([0, 1.9, 0])
        W2 = X("{a|6c + 14m} {eq|=} {b|18}", 52).move_to([0, 0.7, 0])
        self.play(FadeIn(W1), FadeIn(W2), run_time=0.8)
        W3 = X("{a|m} {eq|=} {b|0,9}{c|,} {d|c} {eq2|=} {f|0,9}", 56, cols={"b": GOLD, "f": GOLD}).move_to([0, -1.1, 0])
        self.play(FadeIn(step_tag("khử c: 5m = 4,5", -0.2, SOFT, 26)), run_time=0.3)
        self.play(FadeIn(W3), run_time=0.8)
        self.play(Create(hl_box(W3["b"])), Create(hl_box(W3["f"])), run_time=0.5)
        Y1 = X("{a|y} {eq|=} {b|0,9} {p|+} {c|0,9x}", 60, cols={"b": GOLD, "c": GOLD}).move_to([0, -3.0, 0])
        self.play(FadeIn(Y1), run_time=0.7)
        show_box(self, stmt_box(Y1, "Đường tốt nhất"))
        self.hold(e)
        self.clear_stage()

        # ---------- hình học ----------
        e = self.beat("geometry")
        self.cap("Hình học: hình chiếu vuông góc")
        plane = Polygon([-3.8, 0.5, 0], [3.8, 0.5, 0], [4.4, -1.5, 0], [-3.2, -1.5, 0], stroke_color=SOFT, stroke_width=3, fill_color=SOFT, fill_opacity=0.12)
        self.play(Create(plane), FadeIn(T("không gian cột của A", 26, SOFT).move_to([-1.0, -2.1, 0])), run_time=0.9)
        o = np.array([-1.0, -0.5, 0])
        p = np.array([2.3, -0.5, 0])
        b = np.array([2.3, 3.2, 0])
        origin = glow_dot(o, INK, radius=0.07, halo=0.2)
        vb = Arrow(o, b, buff=0, color=C6, stroke_width=6)
        vp = Arrow(o, p, buff=0, color=GOLD, stroke_width=6)
        vr = Arrow(p, b, buff=0, color=RED, stroke_width=6)
        self.play(FadeIn(origin), GrowArrow(vb), FadeIn(T("b", 34, C6).move_to(b + 0.4 * UP + 0.3 * LEFT)), run_time=0.9)
        self.play(GrowArrow(vp), FadeIn(T("Ax̂", 30, GOLD).move_to(p + 0.55 * DOWN)), run_time=0.9)
        self.play(GrowArrow(vr), FadeIn(T("r = b − Ax̂", 26, RED).move_to(p + np.array([1.05, 1.8, 0]))), run_time=0.9)
        sqm = Square(0.35, color=INK, stroke_width=2).move_to(p + np.array([-0.175, 0.175, 0]))
        self.play(Create(sqm), flash(p, GOLD), run_time=0.6)
        R1 = X("{a|Aᵀ} {x|(b − Ax̂)} {eq|=} {z|0}", 48, cols={"z": GOLD}).move_to([0, -3.5, 0])
        self.play(FadeIn(R1), run_time=0.7)
        R2 = X("{a|AᵀAx̂} {eq|=} {b|Aᵀb}", 48, cols={"a": GOLD, "b": GOLD}).move_to([0, -4.8, 0])
        R1b = R1.copy(); self.add(R1b)
        morph(self, R1b, R2, hl=["x"], rt=1.2)
        self.hold(e)
        self.clear_stage()

        # ---------- kiểm tra ----------
        e = self.beat("verify")
        self.cap("Kiểm tra: phần dư vuông góc với các cột")
        ax = Axes(x_range=[-0.5, 3.8, 1], y_range=[-0.5, 5.2, 1], x_length=7.0, y_length=4.8, axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, 2.6, 0])
        self.play(Create(ax), run_time=0.5)
        lnf = Line(ax.c2p(-0.5, 0.9 - 0.45), ax.c2p(3.8, 0.9 + 3.8 * 0.9), color=SOFT, stroke_width=5)
        pts = VGroup(*[glow_dot(ax.c2p(x, y), GOLD, radius=0.11, halo=0.3) for x, y in zip(PX, PY)])
        self.play(Create(lnf), FadeIn(pts), run_time=0.8)
        rs = VGroup(*[Line(ax.c2p(x, f_), ax.c2p(x, y), color=RED, stroke_width=4) for x, y, f_ in zip(PX, PY, FIT)])
        self.play(LaggedStart(*[Create(r) for r in rs], lag_ratio=0.2), run_time=1.2)
        tb = VGroup()
        hdr = X("{a|x} {b|ŷ} {c|y} {d|r}", 30, cols={"a": SOFT, "b": SOFT, "c": SOFT, "d": RED}).move_to([0, -0.3, 0])
        XS = [-3.0, -1.0, 1.0, 3.0]
        def trow(cells, y, cols):
            return VGroup(*[T(c, 32, col).move_to([x, y, 0]) for c, x, col in zip(cells, XS, cols)])
        hdr = trow(["x", "ŷ", "y", "r"], -0.3, [SOFT, SOFT, SOFT, RED])
        self.play(FadeIn(hdr), run_time=0.4)
        for i in range(4):
            r_ = trow([str(int(PX[i])), ("%.1f" % FIT[i]).replace(".", ","), str(int(PY[i])), ("%.1f" % RES[i]).replace(".", ",").replace("-", "−")], -1.1 - 0.8 * i, [INK, INK, INK, RED])
            self.play(FadeIn(r_, shift=0.1 * UP), run_time=0.45)
        S1 = X("{a|Σ r} {eq|=} {b|0}{c|,}   {d|Σ x·r} {eq2|=} {f|0}", 40, cols={"b": GOLD, "f": GOLD}).move_to([0, -4.6, 0])
        self.play(FadeIn(S1), run_time=0.7)
        self.play(FadeIn(T("Σ r² = 0,70", 34, MINT).move_to([0, -5.5, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- đa thức ----------
        e = self.beat("poly")
        self.cap("Thêm cột x²: khớp parabol")
        ax = Axes(x_range=[-0.5, 3.8, 1], y_range=[-0.5, 5.2, 1], x_length=7.0, y_length=5.4, axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, 2.2, 0])
        self.play(Create(ax), run_time=0.5)
        pts = VGroup(*[glow_dot(ax.c2p(x, y), GOLD, radius=0.11, halo=0.3) for x, y in zip(PX, PY)])
        l1 = ax.plot(lambda x: 0.9 + 0.9 * x, x_range=[-0.5, 3.8, 0.05], color=SOFT, stroke_width=4)
        self.play(FadeIn(pts), Create(l1), run_time=0.8)
        l2 = ax.plot(lambda x: 1.15 + 0.15 * x + 0.25 * x * x, x_range=[-0.5, 3.8, 0.05], color=MINT, stroke_width=5)
        self.play(Create(l2), run_time=1.2)
        self.play(FadeIn(T("đường thẳng: 0,70", 26, SOFT).move_to(ax.c2p(2.9, 1.0))), FadeIn(T("parabol: 0,45", 26, MINT).move_to(ax.c2p(1.0, 4.3))), run_time=0.6)
        Q1 = X("{a|y} {eq|=} {b|1,15} {p|+} {c|0,15x} {p2|+} {d|0,25x²}", 44, cols={"d": MINT}).move_to([0, -2.1, 0])
        fitw(Q1, 8.2).move_to([0, -2.1, 0])
        self.play(FadeIn(Q1), run_time=0.7)
        Q2 = X("{a|AᵀAx} {eq|=} {b|Aᵀb}", 50, cols={"a": GOLD, "b": GOLD}).move_to([0, -3.5, 0])
        self.play(FadeIn(Q2), run_time=0.6)
        show_box(self, stmt_box(Q2, "Cùng phương trình"))
        self.play(FadeIn(T("thêm cột: sai lệch không bao giờ tăng", 28, SOFT).move_to([0, -5.0, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("‖Ax − b‖² = xᵀAᵀAx − 2bᵀAx + bᵀb", SOFT), ("gradient = 0 ⇒ AᵀAx = Aᵀb", GOLD),
               ("hình học: Ax̂ là hình chiếu của b", MINT), ("nền tảng của hồi quy tuyến tính", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.4, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Phương trình chuẩn"), 0.5)
        show_box(self, stmt_box(grp[2], "Hình học"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("(0, 1), (1, 1), (2, 4)", 38, GOLD, y=-3.0), para("đường y = c + mx tốt nhất?", 32, INK, y=-4.2))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
