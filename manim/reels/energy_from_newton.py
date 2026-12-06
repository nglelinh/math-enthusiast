"""Reel energy-from-newton (chương 3, bài 03_02 Giải tích).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching energy_from_newton.py EnergyFromNewton
Các phép biến đổi: m x'' = −kx -> nhân với v = x' -> (½mv²)' = −(½kx²)' -> ½mv² + ½kx² = hằng;
ma sát: E' = −c v²; thế năng tổng quát ½mv² + U(x) = hằng.
Lời dẫn và mốc giây: vo_scripts_energy_from_newton.py.
"""
import math
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_energy_from_newton import BEATS

_T0 = T


def T(s, size=32, color=INK, **kw):
    return fitw(_T0(s, size, color, **kw), 8.3)

M, K, A0 = 1.0, 4.0, 1.0
W = math.sqrt(K / M)
E0 = 0.5 * K * A0 ** 2
assert abs(E0 - 2) < 1e-12 and abs(A0 * W - 2) < 1e-12
xs = lambda t: A0 * math.cos(W * t)
vs = lambda t: -A0 * W * math.sin(W * t)
assert all(abs(0.5 * M * vs(t) ** 2 + 0.5 * K * xs(t) ** 2 - E0) < 1e-9 for t in [i * 0.05 for i in range(200)])
# x'' = −kx / m
hh = 1e-4
assert all(abs((xs(t + hh) - 2 * xs(t) + xs(t - hh)) / hh ** 2 + K / M * xs(t)) < 1e-3 for t in (0.3, 1.1, 2.5))


def rk4(f, s, t, h):
    k1 = f(t, s); k2 = f(t + h / 2, [a + h / 2 * b for a, b in zip(s, k1)])
    k3 = f(t + h / 2, [a + h / 2 * b for a, b in zip(s, k2)]); k4 = f(t + h, [a + h * b for a, b in zip(s, k3)])
    return [a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(s, k1, k2, k3, k4)]


# có ma sát
CD = 0.5
def fdamp(t, s): return [s[1], -K / M * s[0] - CD / M * s[1]]
DAMP = [[1.0, 0.0]]
for i in range(1200):
    DAMP.append(rk4(fdamp, DAMP[-1], 0, 0.01))
ED = [0.5 * M * v * v + 0.5 * K * x * x for x, v in DAMP]
assert all(ED[i + 1] <= ED[i] + 1e-12 for i in range(len(ED) - 1)) and ED[-1] < 0.01 * ED[0] + 1e-9
# E' = −c v² (kiểm tra sai phân)
assert all(abs((ED[i + 1] - ED[i]) / 0.01 + CD * DAMP[i][1] ** 2) < 0.05 for i in range(0, 1000, 50))
# giếng thế đôi
U = lambda x: x ** 4 / 4 - x ** 2 / 2
dU = lambda x: x ** 3 - x
EW = -0.1
def fwell(t, s): return [s[1], -dU(s[0])]
x0 = 1.0 + 0.0
# chọn x đầu là điểm quay phải: U(x) = EW
lo, hi = 1.0, 2.0
for _ in range(60):
    mid = (lo + hi) / 2
    if U(mid) < EW: lo = mid
    else: hi = mid
XR = lo
WELL = [[XR, 0.0]]
for i in range(1500):
    WELL.append(rk4(fwell, WELL[-1], 0, 0.01))
EWL = [0.5 * v * v + U(x) for x, v in WELL]
assert max(abs(e - EW) for e in EWL) < 1e-7 and min(x for x, v in WELL) > 0 and abs(U(XR) - EW) < 1e-9
XL = 0.0
lo, hi = 0.0, 1.0
for _ in range(60):
    mid = (lo + hi) / 2
    if U(mid) > EW: lo = mid
    else: hi = mid
XL = lo
assert abs(U(XL) - EW) < 1e-9 and XL < 1 < XR
assert abs(0.5 * 2 * 2 ** 2 - 0.5 * 8 * 1 ** 2) < 1e-12   # câu đố: m=2,k=8,A=1 -> v_max = 2

X0 = 0.6          # tâm vị trí cân bằng (toạ độ x của khung)


def spring(x_left, x_right, y, n=12, amp=0.2):
    pts = [np.array([x_left, y, 0])]
    seg = (x_right - x_left) / (n + 1)
    for i in range(1, n + 1):
        pts.append(np.array([x_left + seg * i, y + (amp if i % 2 else -amp), 0]))
    pts.append(np.array([x_right, y, 0]))
    return VMobject(stroke_color=SOFT, stroke_width=4).set_points_as_corners(pts)


class EnergyFromNewton(BeatScene):
    TITLE = "Năng lượng từ định luật Newton"
    VO = {n: s for _, n, s in BEATS}

    def build_oscillator(self, y, tracker, with_bars=False):
        wall = Rectangle(width=0.25, height=1.4, stroke_width=0, fill_color=DIM, fill_opacity=1).move_to([-3.9, y, 0])
        def mass_pos(): return X0 + 1.4 * xs(tracker.get_value())
        sp = always_redraw(lambda: spring(-3.78, mass_pos() - 0.4, y))
        blk = always_redraw(lambda: RoundedRectangle(width=0.8, height=0.8, corner_radius=0.1, stroke_color=GOLD, stroke_width=3,
                                                      fill_color=GOLD, fill_opacity=0.25).move_to([mass_pos(), y, 0]))
        eq = Line([X0, y - 0.7, 0], [X0, y + 0.7, 0], color=DIM, stroke_width=2)
        return VGroup(wall, eq), sp, blk

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Lò xo và định luật Newton")
        tr = ValueTracker(0.0)
        static, sp, blk = self.build_oscillator(2.2, tr)
        self.play(FadeIn(static), FadeIn(sp), FadeIn(blk), run_time=0.7)
        N0 = X("{a|m x″} {eq|=} {b|−kx}", 62, cols={"b": GOLD}).move_to([0, 4.7, 0])
        self.play(FadeIn(N0), run_time=0.6)
        self.play(tr.animate.set_value(2 * math.pi / W * 1.5), run_time=6.0, rate_func=linear)
        self.play(FadeIn(T("m: khối lượng,  k: độ cứng,  x: li độ", 28, SOFT).move_to([0, 0.5, 0])), run_time=0.5)
        self.play(FadeIn(T("tìm một đại lượng không đổi theo thời gian", 32, GOLD).move_to([0, -1.5, 0])), run_time=0.7)
        self.play(FadeIn(T("chỉ cần: một phép nhân + nhận ra đạo hàm", 28, MINT).move_to([0, -2.7, 0])), run_time=0.6)
        self.play(tr.animate.set_value(tr.get_value() + 3.0), run_time=3.0, rate_func=linear)
        self.hold(e)
        self.clear_stage()

        # ---------- nhân với v ----------
        e = self.beat("multiply")
        self.cap("Biến đổi 1: nhân hai vế với v = x′")
        M0 = X("{a|m x″} {eq|=} {b|−kx}", 62, cols={"b": GOLD}).move_to([0, 4.4, 0])
        self.play(FadeIn(M0), run_time=0.6)
        M1 = X("{a|m x″ x′} {eq|=} {b|−kx x′}", 62, cols={"a": C2, "b": GOLD}).move_to([0, 2.2, 0])
        M0b = M0.copy(); self.add(M0b)
        self.play(FadeIn(step_tag("× x′ cả hai vế", 3.3, SOFT, 26)), run_time=0.4)
        morph(self, M0b, M1, hl=["a", "b"], rt=1.6)
        show_box(self, stmt_box(M1, "Phép biến đổi"))
        self.play(FadeIn(T("x′ = v: vận tốc", 30, SOFT).move_to([0, -0.7, 0])), run_time=0.5)
        self.play(FadeIn(fitw(T("hai vế đều có dạng (đại lượng) × (đạo hàm của nó)", 26, DIM), 8.2).move_to([0, -1.8, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- nhận ra đạo hàm ----------
        e = self.beat("recognize")
        self.cap("Biến đổi 2: nhận ra đạo hàm")
        R1 = X("{a|(½x′²)′} {eq|=} {b|x′x″}", 50, cols={"b": C2}).move_to([-2.2, 4.8, 0])
        R2 = X("{a|(½x²)′} {eq|=} {b|x x′}", 50, cols={"b": C4}).move_to([2.3, 4.8, 0])
        self.play(FadeIn(R1), FadeIn(R2), run_time=0.8)
        self.play(FadeIn(step_tag("quy tắc dây chuyền", 4.0, SOFT, 24)), run_time=0.3)
        R3 = X("{a|m x″ x′} {eq|=} {b|−kx x′}", 52, cols={"a": C2, "b": C4}).move_to([0, 2.8, 0])
        self.play(FadeIn(R3), run_time=0.6)
        R4 = X("{a|m (½x′²)′} {eq|=} {b|−k (½x²)′}", 52, cols={"a": C2, "b": C4}).move_to([0, 1.2, 0])
        R3b = R3.copy(); self.add(R3b)
        morph(self, R3b, R4, hl=["a", "b"], rt=1.6)
        R5 = X("{a|(½mx′²)′} {p|+} {b|(½kx²)′} {eq|=} {c|0}", 52, cols={"a": C2, "b": C4, "c": GOLD}).move_to([0, -0.8, 0])
        R4b = R4.copy(); self.add(R4b)
        self.play(FadeIn(step_tag("chuyển vế", 0.2, SOFT, 24)), run_time=0.3)
        morph(self, R4b, R5, hl=["b"], rt=1.5)
        R6 = X("{a|(½mx′² + ½kx²)′} {eq|=} {c|0}", 56, cols={"a": GOLD}).move_to([0, -2.8, 0])
        R5b = R5.copy(); self.add(R5b)
        morph(self, R5b, R6, hl=["a", "b"], rt=1.4)
        show_box(self, stmt_box(R6, "Kết quả"))
        self.hold(e)
        self.clear_stage()

        # ---------- bảo toàn ----------
        e = self.beat("conserve")
        self.cap("Năng lượng không đổi: E = ½mv² + ½kx²")
        C0 = X("{a|½mv²} {p|+} {b|½kx²} {eq|=} {c|E}", 54, cols={"a": C6, "b": C2, "c": GOLD}).move_to([0, 4.9, 0])
        self.play(FadeIn(C0), run_time=0.6)
        show_box(self, stmt_box(C0, "Bảo toàn năng lượng"), 0.6)
        tr = ValueTracker(0.0)
        static, sp, blk = self.build_oscillator(2.7, tr)
        self.play(FadeIn(static), FadeIn(sp), FadeIn(blk), run_time=0.6)
        by = 0.0
        SC = 0.8
        def ke(): return 0.5 * M * vs(tr.get_value()) ** 2
        def pe(): return 0.5 * K * xs(tr.get_value()) ** 2
        def bar(xc, fn, col, off=lambda: 0.0):
            return always_redraw(lambda: Rectangle(width=1.1, height=max(fn() * SC, 0.01), stroke_width=0, fill_color=col, fill_opacity=0.9).move_to([xc, by + off() + max(fn() * SC, 0.01) / 2 - 2.0, 0]))
        base = Line([-3.8, by - 2.0, 0], [3.8, by - 2.0, 0], color=DIM, stroke_width=2)
        bke = bar(-2.5, ke, C6)
        bpe = bar(-0.7, pe, C2)
        tk = always_redraw(lambda: Rectangle(width=1.1, height=max(ke() * SC, 0.01), stroke_width=0, fill_color=C6, fill_opacity=0.9).move_to([2.0, by - 2.0 + max(ke() * SC, 0.01) / 2, 0]))
        tp = always_redraw(lambda: Rectangle(width=1.1, height=max(pe() * SC, 0.01), stroke_width=0, fill_color=C2, fill_opacity=0.9).move_to([2.0, by - 2.0 + ke() * SC + max(pe() * SC, 0.01) / 2, 0]))
        top = DashedLine([1.1, by - 2.0 + E0 * SC, 0], [2.9, by - 2.0 + E0 * SC, 0], color=GOLD, stroke_width=3)
        labs = VGroup(T("động năng", 22, C6).move_to([-2.5, by - 2.45, 0]), T("thế năng", 22, C2).move_to([-0.7, by - 2.45, 0]),
                      T("tổng = E", 22, GOLD).move_to([2.0, by - 2.45, 0]))
        self.play(Create(base), FadeIn(bke), FadeIn(bpe), FadeIn(tk), FadeIn(tp), Create(top), FadeIn(labs), run_time=0.8)
        self.play(tr.animate.set_value(tr.get_value() + 2 * math.pi / W * 2), run_time=9.0, rate_func=linear)
        self.play(FadeIn(T("qua vị trí cân bằng: toàn động năng;  ở hai đầu: toàn thế năng", 24, SOFT).move_to([0, -4.0, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- mặt phẳng pha ----------
        e = self.beat("phase")
        self.cap("Mặt phẳng pha (x, v): điểm chạy trên elip")
        ax = Axes(x_range=[-1.6, 1.6, 0.5], y_range=[-3.4, 3.4, 1], x_length=6.4, y_length=6.6,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, 1.4, 0])
        self.play(Create(ax), FadeIn(T("x", 26, SOFT).move_to(ax.c2p(1.6, 0) + 0.35 * DOWN)), FadeIn(T("v", 26, SOFT).move_to(ax.c2p(0, 3.4) + 0.3 * UP)), run_time=0.8)
        ells = []
        for i, a_ in enumerate((0.5, 1.0, 1.4)):
            el = ParametricFunction(lambda u, a_=a_: ax.c2p(a_ * math.cos(u), -a_ * W * math.sin(u)), t_range=[0, TAU], color=spectral_n(i, 3), stroke_width=4)
            ells.append(el)
        self.play(*[Create(el) for el in ells], run_time=1.6)
        dot = glow_dot(ax.c2p(1.0, 0), GOLD, radius=0.12, halo=0.4)
        self.add(dot)
        path = ParametricFunction(lambda u: ax.c2p(math.cos(u), -W * math.sin(u)), t_range=[0, TAU * 2], color=GOLD)
        self.play(MoveAlongPath(dot, path), run_time=7.0, rate_func=linear)
        P1 = X("{a|x²//2E/k} {p|+} {b|v²//2E/m} {eq|=} {c|1}", 40, cols={"c": GOLD}).move_to([0, -3.1, 0])
        self.play(FadeIn(P1), run_time=0.7)
        self.play(FadeIn(T("E lớn hơn ⇒ elip lớn hơn", 28, MINT).move_to([0, -4.3, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- dùng ----------
        e = self.beat("use")
        self.cap("Tính tốc độ lớn nhất mà không giải phương trình")
        U0 = X("{a|m = 1,  k = 4,  A = 1}", 44, cols={"a": GOLD}).move_to([0, 4.7, 0])
        self.play(FadeIn(U0), run_time=0.6)
        U1 = X("{a|E} {eq|=} {b|½·4·1²} {eq2|=} {c|2}", 52, cols={"c": GOLD}).move_to([0, 3.0, 0])
        self.play(FadeIn(U1), run_time=0.7)
        self.play(FadeIn(step_tag("lúc thả: v = 0, x = A", 3.9, SOFT, 24)), run_time=0.3)
        U2 = X("{a|½·1·v²} {eq|=} {b|2}", 52, cols={"b": GOLD}).move_to([0, 0.9, 0])
        self.play(FadeIn(step_tag("tại x = 0: toàn động năng", 1.8, SOFT, 24)), FadeIn(U2), run_time=0.8)
        U3 = X("{a|v_{max}} {eq|=} {b|2}", 62, cols={"b": GOLD}).move_to([0, -1.3, 0])
        U2b = U2.copy(); self.add(U2b)
        morph(self, U2b, U3, hl=["b"], rt=1.2)
        show_box(self, stmt_box(U3, "Kết quả"))
        self.play(FadeIn(T("kiểm tra: v = −Aω sin ωt, ω = 2: max = 2 ✓", 28, MINT).move_to([0, -3.5, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- ma sát ----------
        e = self.beat("damping")
        self.cap("Có ma sát: E′ = −c·v² ≤ 0")
        D0 = X("{a|m x″} {eq|=} {b|−kx − cx′}", 54, cols={"b": GOLD}).move_to([0, 4.7, 0])
        self.play(FadeIn(D0), run_time=0.6)
        D1 = X("{a|E′} {eq|=} {b|−c v²} {l|≤} {z|0}", 56, cols={"b": RED}).move_to([0, 3.2, 0])
        D0b = D0.copy(); self.add(D0b)
        self.play(FadeIn(step_tag("nhân với v, làm như trước", 3.95, SOFT, 24)), run_time=0.3)
        morph(self, D0b, D1, hl=["b"], rt=1.4)
        show_box(self, stmt_box(D1, "Năng lượng giảm"))
        ax = Axes(x_range=[-1.3, 1.3, 0.5], y_range=[-2.6, 2.6, 1], x_length=5.2, y_length=5.2,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, -1.4, 0])
        self.play(Create(ax), run_time=0.5)
        spiral = VMobject(stroke_color=C5, stroke_width=4).set_points_as_corners([ax.c2p(x, v) for x, v in DAMP[::4]])
        spiral.set_stroke(color=[C2, C4, C6])
        d2 = glow_dot(ax.c2p(1, 0), GOLD, radius=0.1, halo=0.35)
        self.add(d2)
        self.play(Create(spiral, rate_func=linear), MoveAlongPath(d2, spiral, rate_func=linear), run_time=6.0)
        self.play(FadeIn(T("điểm (x, v) xoắn vào gốc: năng lượng giảm dần", 26, MINT).move_to([0, -4.5, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- giếng thế ----------
        e = self.beat("well")
        self.cap("Mọi lực có thế năng U: ½mv² + U(x) = E")
        W0 = X("{a|m x″} {eq|=} {b|−U′(x)}", 50, cols={"b": GOLD}).move_to([0, 4.8, 0])
        W1 = X("{a|½mv² + U(x)} {eq|=} {b|E}", 54, cols={"a": GOLD}).move_to([0, 3.4, 0])
        self.play(FadeIn(W0), run_time=0.5)
        W0b = W0.copy(); self.add(W0b)
        self.play(FadeIn(step_tag("nhân với v, nhận ra đạo hàm", 2.4, SOFT, 24)), run_time=0.3)
        morph(self, W0b, W1, hl=["b"], rt=1.4)
        show_box(self, stmt_box(W1, "Tổng quát"))
        ax = Axes(x_range=[-1.8, 1.8, 0.5], y_range=[-0.5, 0.6, 0.25], x_length=7.2, y_length=4.2,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, -1.0, 0])
        self.play(Create(ax), run_time=0.5)
        ug = ax.plot(U, x_range=[-1.8, 1.8, 0.02], color=C4, stroke_width=5)
        self.play(Create(ug), FadeIn(T("U(x)", 26, C4).move_to(ax.c2p(1.6, 0.5) + 0.3 * RIGHT)), run_time=1.0)
        el = DashedLine(ax.c2p(-1.8, EW), ax.c2p(1.8, EW), color=GOLD, stroke_width=3)
        self.play(Create(el), FadeIn(T("E", 26, GOLD).move_to(ax.c2p(-1.8, EW) + 0.3 * LEFT)), run_time=0.7)
        reg = ax.plot(lambda x: EW, x_range=[XL, XR, 0.02], color=MINT, stroke_width=8)
        self.play(Create(reg), run_time=0.7)
        ball = glow_dot(ax.c2p(XR, U(XR)), RED, radius=0.12, halo=0.35)
        self.add(ball)
        pts = [ax.c2p(x, U(x)) for x, v in WELL[::3]]
        trace = VMobject(stroke_color=RED, stroke_width=0).set_points_as_corners(pts)
        self.play(MoveAlongPath(ball, trace, rate_func=linear), run_time=6.0)
        self.play(FadeIn(T("vật chỉ đi được nơi U ≤ E; dừng ở điểm quay", 26, MINT).move_to([0, -4.0, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("m x″ = −kx, nhân với v = x′", SOFT), ("nhận ra đạo hàm hai vế", MINT),
               ("½mv² + ½kx² = hằng số", GOLD), ("có ma sát: E′ = −c v² ≤ 0", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.4, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[2], "Bảo toàn"), 0.5)
        show_box(self, stmt_box(grp[3], "Tiêu tán"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("m = 2, k = 8, A = 1", 38, GOLD, y=-3.0), para("v_max = ?", 34, INK, y=-4.2))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
