"""Reel logistic-separation (chương 3, bài 03_09 Phương trình vi phân).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching logistic_separation.py LogisticSeparation
Các phép biến đổi: dP/dt = rP(1−P) -> dP/(P(1−P)) = r dt -> (1/P + 1/(1−P)) dP = r dt -> ln P − ln(1−P) = rt + C
-> P/(1−P) = Ce^{rt} -> P = 1/(1 + A e^{−rt}), A = (1−P0)/P0; sigmoid σ' = σ(1−σ).
Lời dẫn và mốc giây: vo_scripts_logistic_separation.py.
"""
import math
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_logistic_separation import BEATS


def sol(t, P0, r=1.0):
    A = (1 - P0) / P0
    return 1 / (1 + A * math.exp(-r * t))


h = 1e-6
for P0 in (0.05, 0.1, 0.3, 0.6, 1.4):
    for r in (1.0, 2.0):
        assert abs(sol(0, P0, r) - P0) < 1e-12
        for t in [i * 0.25 for i in range(40)]:
            d = (sol(t + h, P0, r) - sol(t - h, P0, r)) / (2 * h)
            assert abs(d - r * sol(t, P0, r) * (1 - sol(t, P0, r))) < 1e-6
assert abs(1 / (0.25 * 0.75) - (1 / 0.25 + 1 / 0.75)) < 1e-12 and abs((1 / 0.25 + 1 / 0.75) - 16 / 3) < 1e-12
A9 = (1 - 0.1) / 0.1
assert abs(A9 - 9) < 1e-12 and abs(sol(2, 0.1) - 0.4509) < 1e-3
SL2 = sol(2, 0.1) * (1 - sol(2, 0.1))
assert abs(SL2 - 0.2477) < 1e-3
TSTAR = math.log(9)
assert abs(TSTAR - 2.197) < 1e-3 and abs(sol(TSTAR, 0.1) - 0.5) < 1e-12
assert max(sol(t, 0.1) * (1 - sol(t, 0.1)) for t in [i * 0.01 for i in range(1000)]) <= 0.25 + 1e-12
sig = lambda z: 1 / (1 + math.exp(-z))
assert all(abs((sig(z + h) - sig(z - h)) / (2 * h) - sig(z) * (1 - sig(z))) < 1e-8 for z in (-3, -1, 0, 0.5, 2))
assert abs(sol(2, 0.5, 2.0) - sig(4)) < 1e-12 and abs(sig(0) - 0.5) < 1e-12
# xấp xỉ mũ lúc đầu: P ≈ P0 e^{rt} khi P0 nhỏ
assert abs(sol(1, 0.01) - 0.01 * math.e) / (0.01 * math.e) < 0.03


def plot_axes(center, size, xr, yr):
    ax = Axes(x_range=list(xr), y_range=list(yr), x_length=size[0], y_length=size[1],
              axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([center[0], center[1], 0])
    return ax


class LogisticSeparation(BeatScene):
    TITLE = "Phương trình logistic: tách biến"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Tăng trưởng bị chặn bởi sức chứa")
        Q0 = X("{a|dP//dt} {eq|=} {b|rP(1 − P)}", 56, cols={"b": GOLD}).move_to([0, 4.7, 0])
        self.play(FadeIn(Q0), run_time=0.7)
        ax = plot_axes((0, 0.3), (7.6, 6.0), (0, 8, 2), (0, 1.5, 0.5))
        lb = VGroup(T("t", 26, SOFT).move_to(ax.c2p(8, 0) + 0.35 * DOWN), T("P", 26, SOFT).move_to(ax.c2p(0, 1.5) + 0.3 * UP),
                    T("1", 22, DIM).move_to(ax.c2p(0, 1) + 0.3 * LEFT), T("0", 22, DIM).move_to(ax.c2p(0, 0) + 0.3 * LEFT))
        cap = DashedLine(ax.c2p(0, 1), ax.c2p(8, 1), color=MINT, stroke_width=2)
        self.play(Create(ax), FadeIn(lb), Create(cap), run_time=0.9)
        curves = VGroup()
        for i, P0 in enumerate((0.03, 0.1, 0.3, 0.6, 1.4)):
            g = ax.plot(lambda t, P0=P0: sol(t, P0), x_range=[0, 8, 0.05], color=spectral_n(i, 5), stroke_width=5)
            curves.add(g)
            self.play(Create(g), run_time=0.8)
        self.play(FadeIn(T("mọi đường nghiệm → 1: hình chữ S", 30, MINT).move_to([0, -3.6, 0])), run_time=0.6)
        self.play(FadeIn(T("giải bằng ba phép biến đổi", 28, SOFT).move_to([0, -4.4, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tách biến ----------
        e = self.beat("separate")
        self.cap("Biến đổi 1: tách biến")
        S0 = X("{a|dP//dt} {eq|=} {b|rP(1 − P)}", 56, cols={"b": GOLD}).move_to([0, 4.8, 0])
        self.play(FadeIn(S0), run_time=0.6)
        S1 = X("{a|dP//P(1 − P)} {eq|=} {b|r dt}", 56, cols={"a": C2, "b": C6}).move_to([0, 1.8, 0])
        S0b = S0.copy(); self.add(S0b)
        self.play(FadeIn(step_tag("P sang một vế, dt sang vế kia", 3.5, SOFT, 26)), run_time=0.4)
        morph(self, S0b, S1, hl=["b"], rt=1.6)
        show_box(self, stmt_box(S1, "Tách biến"))
        lt = T("chỉ chứa P", 30, C2).move_to([-2.0, -1.8, 0])
        rt_ = T("chỉ chứa t", 30, C6).move_to([2.0, -1.8, 0])
        self.play(FadeIn(lt, shift=0.2 * UP), FadeIn(rt_, shift=0.2 * UP), run_time=0.7)
        self.play(FadeIn(T("lấy tích phân từng vế", 30, GOLD).move_to([0, -3.8, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tách phân số ----------
        e = self.beat("partial")
        self.cap("Biến đổi 2: tách phân số")
        P1 = X("{a|1//P(1 − P)}", 60, cols={"a": C2}).move_to([0, 4.7, 0])
        self.play(FadeIn(P1), run_time=0.6)
        P2 = X("{a|1//P} {p|+} {b|1//1 − P}", 60, cols={"a": C2, "b": C6}).move_to([0, 1.9, 0])
        P1b = P1.copy(); self.add(P1b)
        morph(self, P1b, P2, hl=["a"], rt=1.6)
        show_box(self, stmt_box(P2, "Đồng nhất thức"))
        self.play(FadeIn(step_tag("kiểm tra với P = 1/4", -0.2, SOFT, 26)), run_time=0.4)
        V1 = X("{a|1//¼·¾} {eq|=} {b|16//3}", 44, cols={"b": GOLD}).move_to([-2.0, -1.6, 0])
        V2 = X("{a|1//¼} {p|+} {b|1//¾} {eq|=} {c|4 + 4//3} {eq2|=} {d|16//3}", 44, cols={"d": GOLD}).move_to([0, -3.3, 0])
        fitw(V2, 8.3).move_to([0, -3.3, 0])
        self.play(FadeIn(V1), run_time=0.7)
        self.play(FadeIn(V2), run_time=0.9)
        self.play(Create(hl_box(V1["b"])), Create(hl_box(V2["d"])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tích phân ----------
        e = self.beat("integrate")
        self.cap("Tích phân hai vế, rồi lấy mũ")
        I0 = X("{a|(1/P + 1/(1 − P)) dP} {eq|=} {b|r dt}", 44).move_to([0, 4.6, 0])
        self.play(FadeIn(I0), run_time=0.6)
        I1 = X("{a|ln P − ln(1 − P)} {eq|=} {b|rt + C}", 52, cols={"a": C2, "b": C6}).move_to([0, 2.7, 0])
        I0b = I0.copy(); self.add(I0b)
        self.play(FadeIn(step_tag("∫ dP/P = ln P;  ∫ dP/(1−P) = −ln(1−P)", 3.6, SOFT, 24)), run_time=0.4)
        morph(self, I0b, I1, hl=["a"], rt=1.6)
        I2 = X("{a|ln P//1 − P} {eq|=} {b|rt + C}", 52, cols={"a": C2, "b": C6}).move_to([0, 0.5, 0])
        I1b = I1.copy(); self.add(I1b)
        self.play(FadeIn(step_tag("gộp lôgarit", 1.6, SOFT, 24)), run_time=0.3)
        morph(self, I1b, I2, hl=["a"], rt=1.4)
        I3 = X("{a|P//1 − P} {eq|=} {b|Ce^{rt}}", 56, cols={"a": C2, "b": GOLD}).move_to([0, -2.0, 0])
        I2b = I2.copy(); self.add(I2b)
        self.play(FadeIn(step_tag("lấy mũ hai vế", -0.9, SOFT, 24)), run_time=0.3)
        morph(self, I2b, I3, hl=["a", "b"], rt=1.5)
        self.play(FadeIn(T("(C = e^C′ > 0 khi 0 < P < 1)", 24, DIM).move_to([0, -3.4, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- giải ra P ----------
        e = self.beat("solve")
        self.cap("Biến đổi 3: giải ra P")
        Z0 = X("{a|P//1 − P} {eq|=} {b|Ce^{rt}}", 52, cols={"b": GOLD}).move_to([0, 5.0, 0])
        self.play(FadeIn(Z0), run_time=0.5)
        Z1 = X("{a|P} {eq|=} {b|Ce^{rt}(1 − P)}", 50, cols={"b": GOLD}).move_to([0, 3.1, 0])
        Z0b = Z0.copy(); self.add(Z0b)
        self.play(FadeIn(step_tag("nhân chéo", 3.85, SOFT, 24)), run_time=0.3)
        morph(self, Z0b, Z1, hl=["a"], rt=1.2)
        Z2 = X("{a|P(1 + Ce^{rt})} {eq|=} {b|Ce^{rt}}", 50, cols={"b": GOLD}).move_to([0, 1.6, 0])
        Z1b = Z1.copy(); self.add(Z1b)
        self.play(FadeIn(step_tag("chuyển P sang trái", 2.35, SOFT, 24)), run_time=0.3)
        morph(self, Z1b, Z2, hl=["a"], rt=1.2)
        Z3 = X("{a|P} {eq|=} {b|Ce^{rt}//1 + Ce^{rt}}", 54, cols={"b": GOLD}).move_to([0, -0.4, 0])
        Z2b = Z2.copy(); self.add(Z2b)
        self.play(FadeIn(step_tag("chia hai vế cho 1 + C·e^(rt)", 0.8, SOFT, 24)), run_time=0.3)
        morph(self, Z2b, Z3, hl=["a"], rt=1.2)
        Z4 = X("{a|P} {eq|=} {b|1//1 + Ae^{−rt}}", 56, cols={"b": GOLD}).move_to([0, -3.8, 0])
        Z3b = Z3.copy(); self.add(Z3b)
        self.play(FadeIn(step_tag("chia tử và mẫu cho C·e^(rt), A = 1/C", -1.8, SOFT, 24)), run_time=0.3)
        morph(self, Z3b, Z4, hl=["b"], rt=1.4)
        show_box(self, stmt_box(Z4, "Nghiệm logistic"))
        Z5 = X("{a|A} {eq|=} {b|1 − P_{0}//P_{0}}", 44, cols={"b": C6}).move_to([0, -6.0, 0])
        self.play(FadeIn(Z5), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- kiểm tra ----------
        e = self.beat("check")
        self.cap("Thử: r = 1, P₀ = 0,1, A = 9")
        K0 = X("{a|P(t)} {eq|=} {b|1//1 + 9e^{−t}}", 46, cols={"b": GOLD}).move_to([0, 4.7, 0])
        self.play(FadeIn(K0), run_time=0.6)
        ax = plot_axes((0, 1.0), (7.6, 5.4), (0, 8, 2), (0, 1.2, 0.5))
        cap = DashedLine(ax.c2p(0, 1), ax.c2p(8, 1), color=MINT, stroke_width=2)
        self.play(Create(ax), Create(cap), run_time=0.7)
        gr = ax.plot(lambda t: sol(t, 0.1), x_range=[0, 8, 0.05], color=GOLD, stroke_width=5)
        self.play(Create(gr), run_time=1.6)
        for t0, lab, dy in ((0.0, "t = 0: P = 0,1", 0.0), (2.0, "t = 2: P ≈ 0,451", 0.0)):
            pt = ax.c2p(t0, sol(t0, 0.1))
            self.play(FadeIn(glow_dot(pt, GOLD, radius=0.1, halo=0.3), scale=0.3), run_time=0.4)
        # tiếp tuyến tại t = 2
        P2v = sol(2, 0.1)
        slope = SL2
        p0 = ax.c2p(2, P2v)
        dx = 1.2
        tan = Line(ax.c2p(2 - dx, P2v - slope * dx), ax.c2p(2 + dx, P2v + slope * dx), color=RED, stroke_width=4)
        self.play(Create(tan), flash(p0, RED), run_time=0.8)
        self.play(FadeIn(T("t = 2: P ≈ 0,451", 26, GOLD).move_to(ax.c2p(2.3, 0.18) + RIGHT * 0.6)), run_time=0.4)
        C1_ = X("{a|độ dốc} {ap|≈} {b|0,248}", 38, cols={"b": RED}).move_to([0, -2.6, 0])
        C2_ = X("{a|rP(1 − P)} {ap|≈} {b|0,451·0,549} {eq|≈} {c|0,248}", 38, cols={"c": RED}).move_to([0, -3.7, 0])
        fitw(C2_, 8.3).move_to([0, -3.7, 0])
        self.play(FadeIn(C1_), run_time=0.5)
        self.play(FadeIn(C2_), run_time=0.7)
        self.play(Create(hl_box(C1_["b"], RED)), Create(hl_box(C2_["c"], RED)), run_time=0.5)
        self.play(FadeIn(T("công thức thoả phương trình", 30, MINT).move_to([0, -4.8, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- hình dạng ----------
        e = self.beat("shape")
        self.cap("Ba giai đoạn của đường cong chữ S")
        ax = plot_axes((0, 1.6), (7.6, 5.4), (0, 8, 2), (0, 1.2, 0.5))
        cap = DashedLine(ax.c2p(0, 1), ax.c2p(8, 1), color=MINT, stroke_width=2)
        self.play(Create(ax), Create(cap), run_time=0.6)
        gr = ax.plot(lambda t: sol(t, 0.1), x_range=[0, 8, 0.05], color=GOLD, stroke_width=5)
        ex = ax.plot(lambda t: min(0.1 * math.exp(t), 1.15), x_range=[0, math.log(11.5), 0.02], color=RED, stroke_width=3)
        self.play(Create(gr), run_time=1.2)
        self.play(Create(ex), FadeIn(T("0,1·eᵗ", 24, RED).move_to(ax.c2p(2.4, 0.95))), run_time=0.9)
        mid = ax.c2p(TSTAR, 0.5)
        self.play(FadeIn(glow_dot(mid, MINT, radius=0.12, halo=0.4), scale=0.3), flash(mid, MINT), run_time=0.7)
        self.play(FadeIn(T("P = ½", 24, MINT).move_to(mid + np.array([-0.9, 0.0, 0]))), run_time=0.4)
        S_a = X("{a|đầu:} {b|P ≈ P_{0}e^{rt}}", 34, cols={"b": RED}).move_to([0, -1.9, 0])
        S_b = X("{a|giữa:} {b|P = 1/2, P′ = r/4 (lớn nhất)}", 34, cols={"b": MINT}).move_to([0, -2.9, 0])
        S_c = X("{a|cuối:} {b|1 − P ≈ Ae^{−rt}}", 34, cols={"b": SOFT}).move_to([0, -3.9, 0])
        fitw(S_b, 8.3).move_to([0, -2.9, 0])
        for r in (S_a, S_b, S_c):
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.8)
        self.play(FadeIn(T("t* = ln A / r", 30, GOLD).move_to([0, -4.9, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- sigmoid ----------
        e = self.beat("sigmoid")
        self.cap("Đây chính là hàm sigmoid")
        G0 = X("{a|z} {eq|=} {b|r(t − t*)}", 48, cols={"b": C4}).move_to([0, 5.2, 0])
        self.play(FadeIn(G0), run_time=0.5)
        G1 = X("{a|P} {eq|=} {b|1//1 + e^{−z}} {eq2|=} {c|σ(z)}", 56, cols={"c": GOLD}).move_to([0, 3.2, 0])
        self.play(FadeIn(G1, shift=0.15 * UP), run_time=0.8)
        show_box(self, stmt_box(G1, "Sigmoid"))
        ax = plot_axes((0, -0.4), (7.0, 3.6), (-6, 6, 2), (0, 1.2, 0.5))
        self.play(Create(ax), run_time=0.5)
        sg = ax.plot(lambda z: sig(z), x_range=[-6, 6, 0.05], color=GOLD, stroke_width=5)
        ds = ax.plot(lambda z: sig(z) * (1 - sig(z)) * 4, x_range=[-6, 6, 0.05], color=RED, stroke_width=3)
        self.play(Create(sg), run_time=1.2)
        self.play(Create(ds), FadeIn(T("σ′ (nhân 4)", 22, RED).move_to(ax.c2p(3.8, 0.55))), run_time=1.0)
        G2 = X("{a|σ′} {eq|=} {b|σ(1 − σ)}", 52, cols={"b": GOLD}).move_to([0, -3.5, 0])
        self.play(FadeIn(G2), run_time=0.6)
        show_box(self, stmt_box(G2, "Cùng phương trình"))
        self.play(FadeIn(T("hồi quy logistic, mạng nơ ron", 26, SOFT).move_to([0, -5.0, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("dP/dt = rP(1 − P): tách biến", SOFT), ("1/P(1 − P) = 1/P + 1/(1 − P)", MINT),
               ("P = 1/(1 + Ae^{−rt}), A = (1 − P₀)/P₀", GOLD), ("tăng nhanh nhất tại P = ½", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.4, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[2], "Nghiệm"), 0.5)
        show_box(self, stmt_box(grp[3], "Tính chất"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("r = 2, P₀ = 1/2", 38, GOLD, y=-3.0), para("P(t) = ?", 34, INK, y=-4.2))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
