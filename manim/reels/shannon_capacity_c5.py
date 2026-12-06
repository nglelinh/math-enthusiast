"""Reel shannon-capacity-c5 (chương 8, bài 08_06 Lovász – Wigderson).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching shannon_capacity_c5.py ShannonCapacityC5
α(C5) = 2;  α(C5⊠C5) = 5 với tập {(i, 2i mod 5)};  ϑ(C5) = 5cos(π/5)/(1+cos(π/5)) = √5.
Lovász 1979: Θ(C5) = √5.   Lời dẫn và mốc giây: vo_scripts_shannon_capacity_c5.py.
"""
import itertools
from math import pi, cos, sqrt, log2
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_shannon_capacity_c5 import BEATS

# ---- kiểm chứng ----
def adj(a, b, n=5):
    return (a - b) % n in (0, 1, n - 1)

def confus(u, v):
    return u != v and all(adj(x, y) for x, y in zip(u, v))

def alpha(k, n=5):
    V = list(itertools.product(range(n), repeat=k))
    N = len(V)
    nb = [0] * N
    for i, u in enumerate(V):
        for j, v in enumerate(V):
            if confus(u, v):
                nb[i] |= 1 << j
    best = [0]
    def rec(c, s):
        if s + bin(c).count("1") <= best[0]:
            return
        if c == 0:
            best[0] = max(best[0], s)
            return
        i = (c & -c).bit_length() - 1
        rec(c & ~nb[i] & ~(1 << i), s + 1)
        rec(c & ~(1 << i), s)
    rec((1 << N) - 1, 0)
    return best[0]

assert alpha(1) == 2 and alpha(2) == 5
SET5 = [(i, (2 * i) % 5) for i in range(5)]
assert all(not confus(u, v) for u, v in itertools.combinations(SET5, 2)) and len(set(SET5)) == 5
assert abs(sqrt(5) - 2.2360679) < 1e-6 and sqrt(5) > 2
assert abs(log2(5) / 2 - 1.16096) < 1e-4 and abs(log2(5) - 2.32193) < 1e-4
c36 = cos(pi / 5)
assert abs(c36 - (1 + sqrt(5)) / 4) < 1e-12
assert abs(5 * c36 / (1 + c36) - sqrt(5)) < 1e-12
assert abs(5 * (1 + sqrt(5)) / (5 + sqrt(5)) - sqrt(5)) < 1e-12
theta = lambda n: n * cos(pi / n) / (1 + cos(pi / n))
TH = {n: theta(n) for n in (3, 5, 7, 9)}
assert [round(TH[n], 3) for n in (3, 5, 7, 9)] == [1.0, 2.236, 3.318, 4.360], TH
assert all(TH[n] >= (n - 1) / 2 for n in TH) and all(TH[n] > (n - 1) / 2 for n in (5, 7, 9))
assert abs(3 * cos(pi / 3) / (1 + cos(pi / 3)) - 1) < 1e-12


class ShannonCapacityC5(BeatScene):
    TITLE = "Dung lượng Shannon của chu trình 5 đỉnh"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Chữ kề nhau có thể bị nhận nhầm")
        cen = np.array([0.0, 2.3, 0.0])
        R = 1.9
        pos = [cen + R * np.array([np.cos(pi / 2 + 2 * pi * k / 5), np.sin(pi / 2 + 2 * pi * k / 5), 0.0]) for k in range(5)]
        edges = VGroup(*[Line(pos[k], pos[(k + 1) % 5], color=SOFT, stroke_width=3) for k in range(5)])
        self.play(Create(edges), run_time=0.8)
        nodes = [VGroup(Circle(radius=0.3, stroke_color=SOFT, stroke_width=3, fill_color=SOFT, fill_opacity=0.15).move_to(p), T(str(k), 28, INK).move_to(p)) for k, p in enumerate(pos)]
        self.play(LaggedStart(*[FadeIn(n, scale=0.5) for n in nodes], lag_ratio=0.15), run_time=1.0)
        self.play(FadeIn(fitw(T("mỗi cạnh = hai chữ có thể nhầm nhau", 28, SOFT), 8.0).move_to([0, -0.8, 0])), run_time=0.5)
        for k in (0, 2):
            self.play(nodes[k][0].animate.set_stroke(MINT, width=5).set_fill(MINT, 0.4), flash(pos[k], MINT), run_time=0.6)
        self.play(FadeIn(fitw(T("chọn chữ 0 và 2: an toàn", 30, MINT), 8.0).move_to([0, -1.8, 0])), run_time=0.5)
        # thử thêm chữ 3 hoặc 4 hoặc 1
        for k in (1, 3, 4):
            ln = [Line(pos[k], pos[j], color=RED, stroke_width=6) for j in (0, 2) if adj(k, j)]
            self.play(nodes[k][0].animate.set_stroke(RED, width=5), *[Create(l) for l in ln], run_time=0.5)
            self.play(*[FadeOut(l) for l in ln], nodes[k][0].animate.set_stroke(SOFT, width=3), run_time=0.3)
        al = X("{a|α(C₅)} {eq|=} {b|2}", 56, cols={"b": GOLD}).move_to([0, -3.4, 0])
        self.play(FadeIn(al), run_time=0.6)
        show_box(self, stmt_box(al, "Số độc lập"))
        self.hold(e)
        self.clear_stage()

        # ---------- cặp ----------
        e = self.beat("pairs")
        self.cap("Hai lần dùng kênh: 25 từ mã (i, j)")
        cs = 0.8
        org = np.array([-1.6, 3.9, 0.0])
        cp = lambda i, j: org + np.array([cs * j, -cs * i, 0.0])
        cells = VGroup(*[Square(cs, stroke_color=DIM, stroke_width=1.5, fill_color=DIM, fill_opacity=0.05).move_to(cp(i, j)) for i in range(5) for j in range(5)])
        hdrs = VGroup(*[T(str(j), 22, SOFT).move_to(cp(-1, j)) for j in range(5)], *[T(str(i), 22, SOFT).move_to(cp(i, -1)) for i in range(5)])
        self.play(FadeIn(cells), FadeIn(hdrs), run_time=0.8)
        self.play(FadeIn(fitw(T("từ mã (i, j): chữ thứ nhất i, chữ thứ hai j", 24, SOFT), 8.0).move_to([0, 5.4, 0])), run_time=0.4)
        shade = []
        def block(i, j, color=RED, op=0.18):
            g = VGroup()
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    g.add(Square(cs, stroke_width=0, fill_color=color, fill_opacity=op).move_to(cp((i + di) % 5, (j + dj) % 5)))
            return g
        marks = []
        for k, (i, j) in enumerate(SET5):
            b = block(i, j)
            dot = glow_dot(cp(i, j), GOLD, radius=0.17, halo=0.4)
            self.play(FadeIn(b), FadeIn(dot, scale=0.3), flash(cp(i, j), GOLD), run_time=0.9)
            marks.append((b, dot))
        self.play(FadeIn(fitw(T("mỗi từ mã che khối 3×3 quanh nó (quấn vòng)", 26, RED), 8.0).move_to([0, -0.7, 0])), run_time=0.5)
        S = X("{a|{(i, 2i mod 5)}} {eq|=} {b|(0,0), (1,2), (2,4), (3,1), (4,3)}", 34, cols={"b": GOLD}).move_to([0, -1.9, 0])
        fitw(S, 8.4).move_to([0, -1.9, 0])
        self.play(FadeIn(S), run_time=0.8)
        P5 = X("{a|α(C₅ ⊠ C₅)} {eq|≥} {b|5} {m|>} {c|2 · 2 = 4}", 46, cols={"b": GOLD}).move_to([0, -3.4, 0])
        self.play(FadeIn(P5), run_time=0.8)
        show_box(self, stmt_box(P5, "Cặp từ mã"))
        self.hold(e)
        self.clear_stage()

        # ---------- bảng ----------
        e = self.beat("table")
        self.cap("Kiểm tra mọi tập con: không có tập 6 từ mã")
        XS = [-3.0, -0.3, 2.9]
        def trow(cells, y, cols, size=34):
            return VGroup(*[fitw(T(c, size, col), 2.6).move_to([x, y, 0]) for c, x, col in zip(cells, XS, cols)])
        hdr = trow(["số lần dùng k", "α(C₅ᵏ)", "căn bậc k"], 4.4, [SOFT, GOLD, MINT], 26)
        self.play(FadeIn(hdr), run_time=0.5)
        rws = [trow(["k = 1", "2", "2"], 3.2, [INK, GOLD, MINT]), trow(["k = 2", "5", "√5 ≈ 2,236"], 2.0, [INK, GOLD, MINT])]
        for r in rws:
            self.play(FadeIn(r, shift=0.1 * UP), run_time=0.7)
        self.play(Create(hl_box(rws[1][2])), run_time=0.5)
        T1 = X("{a|α(C₅ᵏ)^{1/k}} {m|:} {b|2} {ar|→} {c|2,236}", 44, cols={"b": SOFT, "c": GOLD}).move_to([0, 0.2, 0])
        self.play(FadeIn(T1), run_time=0.7)
        self.play(FadeIn(fitw(T("ghép hai lần dùng kênh thắng gửi riêng từng lần", 30, MINT), 8.2).move_to([0, -1.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("(đã duyệt hết các tập con của 25 từ mã bằng máy)", 26, DIM), 8.2).move_to([0, -2.6, 0])), run_time=0.5)
        bx = fitw(T("α(C₅ ⊠ C₅) = 5 chính xác", 34, INK), 7.6).move_to([0, -4.0, 0])
        self.play(FadeIn(bx), run_time=0.5)
        show_box(self, stmt_box(bx, "Kết quả"))
        self.hold(e)
        self.clear_stage()

        # ---------- bit ----------
        e = self.beat("bits")
        self.cap("Tính theo bit mỗi lần dùng kênh")
        B1 = X("{a|1 lần} {m|:} {b|log₂ 2} {eq|=} {c|1 bit}", 48, cols={"c": SOFT}).move_to([0, 4.4, 0])
        self.play(FadeIn(B1), run_time=0.8)
        B2 = X("{a|2 lần} {m|:} {b|log₂ 5} {eq|≈} {c|2,32 bit}", 48, cols={"c": GOLD}).move_to([0, 2.8, 0])
        self.play(FadeIn(B2), run_time=0.8)
        B3 = X("{a|mỗi lần} {m|:} {b|log₂ 5 / 2} {eq|≈} {c|1,161 bit}", 40, cols={"c": MINT}); fitw(B3, 7.6).move_to([0, 0.8, 0])
        B2b = B2.copy(); self.add(B2b)
        self.play(FadeIn(step_tag("chia cho 2 lần dùng", 2.0, SOFT, 26)), run_time=0.3)
        morph(self, B2b, B3, hl=["c"], rt=1.2)
        show_box(self, stmt_box(B3, "Lợi do ghép"))
        for k, (w, c) in enumerate([(1.0, SOFT), (1.161, MINT)]):
            y = -1.4 - 1.2 * k
            bar = Rectangle(width=4.0 * w, height=0.6, stroke_width=0, fill_color=c, fill_opacity=0.75).move_to([-3.3 + 2.0 * w, y, 0])
            self.play(GrowFromEdge(bar, LEFT), FadeIn(T(["1 bit", "1,161 bit"][k], 26, GOLD).move_to([-3.3 + 4.0 * w + 0.9, y, 0])), run_time=0.8)
        self.play(FadeIn(fitw(T("mỗi lần dùng kênh gửi được nhiều hơn 1 bit", 28, MINT), 8.2).move_to([0, -4.2, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- theta ----------
        e = self.beat("theta")
        self.cap("Cận trên: hàm theta của Lovász")
        Q0 = X("{a|ϑ(C₅)} {eq|=} {b|5cos(π/5)//1 + cos(π/5)}", 52, cols={"b": C2}).move_to([0, 4.4, 0])
        self.play(FadeIn(Q0), run_time=0.9)
        Q1 = X("{a|ϑ(C₅)} {eq|=} {b|5(1 + √5)//5 + √5}", 52, cols={"b": C4}).move_to([0, 1.8, 0])
        Q0b = Q0.copy(); self.add(Q0b)
        self.play(FadeIn(step_tag("cos 36° = (1 + √5)/4, nhân tử và mẫu với 4", 3.2, SOFT, 24)), run_time=0.3)
        morph(self, Q0b, Q1, hl=["b"], rt=1.4)
        Q2 = X("{a|ϑ(C₅)} {eq|=} {b|5(1 + √5)//√5(√5 + 1)}", 50, cols={"b": C5}).move_to([0, -0.6, 0])
        Q1b = Q1.copy(); self.add(Q1b)
        self.play(FadeIn(step_tag("5 + √5 = √5(√5 + 1)", 0.6, SOFT, 26)), run_time=0.3)
        morph(self, Q1b, Q2, hl=["b"], rt=1.3)
        Q3 = X("{a|ϑ(C₅)} {eq|=} {b|5//√5} {eq2|=} {c|√5}", 56, cols={"c": GOLD}).move_to([0, -3.7, 0])
        Q2b = Q2.copy(); self.add(Q2b)
        self.play(FadeIn(step_tag("rút gọn (1 + √5)", -2.0, SOFT, 26)), run_time=0.3)
        morph(self, Q2b, Q3, hl=["c"], rt=1.3)
        show_box(self, stmt_box(Q3, "Hàm theta"))
        self.hold(e)
        self.clear_stage()

        # ---------- sandwich ----------
        e = self.beat("sandwich")
        self.cap("Hai cận gặp nhau")
        x0, x1 = 1.9, 2.6
        px = lambda v: -3.4 + 6.8 * (v - x0) / (x1 - x0)
        line = Line([px(x0), 3.2, 0], [px(x1), 3.2, 0], color=DIM, stroke_width=3)
        self.play(Create(line), run_time=0.5)
        for v, s in [(2.0, "2"), (2.2, "2,2"), (2.4, "2,4")]:
            self.play(FadeIn(T(s, 22, DIM).move_to([px(v), 2.7, 0])), run_time=0.15)
        m1 = glow_dot(np.array([px(2.0), 3.2, 0]), SOFT, radius=0.12, halo=0.3)
        self.play(FadeIn(m1, scale=0.3), FadeIn(T("1 lần: 2", 26, SOFT).move_to([px(2.0), 3.9, 0])), run_time=0.6)
        m2 = glow_dot(np.array([px(sqrt(5)), 3.2, 0]), MINT, radius=0.14, halo=0.4)
        a2 = Arrow(np.array([px(sqrt(5)) - 1.2, 4.6, 0]), np.array([px(sqrt(5)) - 0.05, 3.45, 0]), buff=0, color=MINT, stroke_width=4)
        self.play(FadeIn(m2, scale=0.3), GrowArrow(a2), FadeIn(fitw(T("cận dưới: α(C₅²)^(1/2) = √5", 26, MINT), 4.2).move_to([px(sqrt(5)) - 1.0, 5.0, 0])), run_time=0.9)
        a3 = Arrow(np.array([px(sqrt(5)) + 1.2, 1.8, 0]), np.array([px(sqrt(5)) + 0.05, 2.95, 0]), buff=0, color=RED, stroke_width=4)
        self.play(GrowArrow(a3), FadeIn(fitw(T("cận trên: ϑ(C₅) = √5", 26, RED), 3.6).move_to([px(sqrt(5)) + 1.0, 1.4, 0])), flash(np.array([px(sqrt(5)), 3.2, 0]), GOLD), run_time=0.9)
        Z0 = X("{a|√5} {m1|≤} {b|Θ(C₅)} {m2|≤} {c|√5}", 60, cols={"a": MINT, "c": RED}).move_to([0, -0.6, 0])
        self.play(FadeIn(Z0), run_time=0.8)
        Z1 = X("{a|Θ(C₅)} {eq|=} {b|√5}", 66, cols={"b": GOLD}).move_to([0, -2.8, 0])
        Z0b = Z0.copy(); self.add(Z0b)
        self.play(FadeIn(step_tag("hai cận trùng nhau", -1.6, SOFT, 26)), run_time=0.3)
        morph(self, Z0b, Z1, hl=["b"], rt=1.2)
        show_box(self, stmt_box(Z1, "Định lý (Lovász, 1979)"))
        self.hold(e)
        self.clear_stage()

        # ---------- chu trình lẻ ----------
        e = self.beat("odd")
        self.cap("Chu trình lẻ C_n: ϑ lớn hơn α")
        ax_y0 = -1.0
        for i, n in enumerate((3, 5, 7, 9)):
            x = -2.7 + 1.8 * i
            a_ = (n - 1) / 2
            ba = Rectangle(width=0.6, height=0.55 * a_, stroke_width=0, fill_color=SOFT, fill_opacity=0.7).move_to([x - 0.35, ax_y0 + 0.55 * a_ / 2, 0])
            bt = Rectangle(width=0.6, height=0.55 * TH[n], stroke_width=0, fill_color=GOLD, fill_opacity=0.7).move_to([x + 0.35, ax_y0 + 0.55 * TH[n] / 2, 0])
            self.play(FadeIn(T("C%s" % "₃₅₇₉"[i], 30, INK).move_to([x, ax_y0 - 0.5, 0])), GrowFromEdge(ba, DOWN), GrowFromEdge(bt, DOWN), run_time=0.9)
            self.play(FadeIn(T(("%.3f" % TH[n]).replace(".", ",") if n > 3 else "1", 22, GOLD).move_to([x + 0.35, ax_y0 + 0.55 * TH[n] + 0.3, 0])), FadeIn(T(str(int(a_)), 22, SOFT).move_to([x - 0.35, ax_y0 + 0.55 * a_ + 0.3, 0])), run_time=0.4)
        self.play(FadeIn(T("α = (n − 1)/2", 26, SOFT).move_to([-2.3, 3.7, 0])), FadeIn(T("ϑ(Cₙ) = n·cos(π/n) / (1 + cos(π/n))", 24, GOLD).move_to([0.5, 4.5, 0])), run_time=0.6)
        gm = fitw(T("ϑ(Cₙ) > (n − 1)/2 với n = 5, 7, 9", 30, INK), 7.6).move_to([0, -2.6, 0])
        self.play(FadeIn(gm), run_time=0.6)
        show_box(self, stmt_box(gm, "Lợi do ghép lần dùng"))
        self.play(FadeIn(fitw(T("n = 3: ϑ = 1 = α, không có lợi", 26, SOFT), 8.0).move_to([0, -4.0, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("1 lần dùng: tối đa 2 từ mã", SOFT), ("2 lần dùng: 5 từ mã, √5 mỗi lần", GOLD),
               ("cận trên ϑ(C₅) = √5", RED), ("Θ(C₅) = √5 (Lovász 1979)", MINT)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.4, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[2], "Cận trên"), 0.5)
        show_box(self, stmt_box(grp[3], "Định lý"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("ϑ(C₃) = 3cos 60° / (1 + cos 60°)", 34, GOLD, y=-3.0), para("= ?", 36, INK, y=-4.2))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
