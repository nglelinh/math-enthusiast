"""Reel high-dim-concentration (chương 6, bài 06_08 Hình học cao chiều).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching high_dim_concentration.py HighDimConcentration
Các phép biến đổi: V(r)=c_n r^n -> phần vỏ 1 − 0,95^n;  ‖x‖²/n → 1;  Var(cos) = E[⟨x,y⟩²]/(‖x‖²‖y‖²) ≈ n/n² = 1/n.
Các mô phỏng dùng seed cố định và có assert.  Lời dẫn: vo_scripts_high_dim_concentration.py.
"""
import numpy as np
from math import log, sqrt, pi
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_high_dim_concentration import BEATS

SH = {n: 1 - 0.95 ** n for n in (2, 10, 50, 100)}
assert [round(100 * SH[n], 1) for n in (2, 10, 50, 100)] == [9.8, 40.1, 92.3, 99.4]
assert 1 - 0.95 ** 90 > 0.99 and 1 - 0.95 ** 89 < 0.99
assert abs((1 - 0.98 ** 100) - 0.8674) < 1e-3

NS = [2, 10, 100, 1000]
rng = np.random.default_rng(12345)
M = 3000
NORM, ANG = {}, {}
for n in NS:
    X_ = rng.standard_normal((M, n)); Y_ = rng.standard_normal((M, n))
    NORM[n] = np.linalg.norm(X_, axis=1) / sqrt(n)
    cs = (X_ * Y_).sum(1) / (np.linalg.norm(X_, axis=1) * np.linalg.norm(Y_, axis=1))
    ANG[n] = np.degrees(np.arccos(cs))
    assert abs(np.std(NORM[n]) - 1 / sqrt(2 * n)) < 0.25 / sqrt(n) + 0.02 or n == 2, (n, np.std(NORM[n]))
    assert abs(np.std(np.cos(np.radians(ANG[n]))) - 1 / sqrt(n)) < 0.05 * (1 if n > 2 else 3), (n, np.std(np.cos(np.radians(ANG[n]))))
assert abs(np.mean(ANG[1000]) - 90) < 0.5 and np.std(ANG[1000]) < 2.5
assert abs(np.mean(NORM[1000]) - 1) < 0.01 and np.std(NORM[1000]) < 0.03
RATIO = {}
for n in NS:
    P = rng.standard_normal((100, n))
    D = np.linalg.norm(P[:, None, :] - P[None, :, :], axis=2)
    D = D[np.triu_indices(100, 1)]
    RATIO[n] = D.max() / D.min()
assert RATIO[2] > 50 and RATIO[1000] < 1.25 and RATIO[10] > RATIO[100] > RATIO[1000], RATIO


KS = [2, 10, 100, 500]
PJ = rng.standard_normal((60, 1000))
iu = np.triu_indices(60, 1)
D0 = np.linalg.norm(PJ[:, None, :] - PJ[None, :, :], axis=2)[iu]
JLR = {}
for k in KS:
    R_ = rng.standard_normal((k, 1000)) / sqrt(k)
    Q_ = PJ @ R_.T
    D1 = np.linalg.norm(Q_[:, None, :] - Q_[None, :, :], axis=2)[iu]
    JLR[k] = D1 / D0
    assert abs(np.mean(JLR[k]) - 1) < 0.08 + 0.3 / k
    assert abs(np.std(JLR[k]) - 1 / sqrt(2 * k)) < 0.35 / sqrt(k), (k, np.std(JLR[k]))
assert np.std(JLR[500]) < 0.05 and np.std(JLR[2]) > 0.4


def vn(v, d=2):
    return ("%.*f" % (d, v)).replace(".", ",")


class HighDimConcentration(BeatScene):
    TITLE = "Tập trung độ đo trong không gian nhiều chiều"
    VO = {n: s for _, n, s in BEATS}

    def hist(self, ax, vals, lo, hi, color, nb=30):
        cnt, edges = np.histogram(vals, bins=nb, range=(lo, hi))
        hmax = cnt.max()
        g = VGroup()
        for c, a, b in zip(cnt, edges[:-1], edges[1:]):
            h = max(c / hmax * 3.2, 0.02)
            p0 = ax.c2p(a, 0); p1 = ax.c2p(b, 0)
            r = Rectangle(width=(p1[0] - p0[0]) * 0.95, height=h, stroke_width=0, fill_color=color, fill_opacity=0.75)
            r.move_to([(p0[0] + p1[0]) / 2, p0[1] + h / 2, 0])
            g.add(r)
        return g

    def hist_scene(self, data, lo, hi, ticks, color, tag, unit_fn, keys=None, name="n"):
        ax = Axes(x_range=[lo, hi, (hi - lo) / 4], y_range=[0, 4, 1], x_length=7.2, y_length=3.6,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, 2.4, 0])
        self.play(Create(ax), run_time=0.6)
        tk = VGroup(*[T(s, 22, DIM).move_to(ax.c2p(v, 0) + 0.3 * DOWN) for v, s in ticks])
        self.play(FadeIn(tk), run_time=0.3)
        cur = None
        lab = None
        for n in (keys or NS):
            h = self.hist(ax, data[n], lo, hi, color)
            nl = T("%s = %d" % (name, n), 36, GOLD).move_to([0, -0.9, 0])
            nl2 = fitw(T(unit_fn(n), 28, MINT), 8.0).move_to([0, -1.9, 0])
            if cur is None:
                self.play(FadeIn(h), FadeIn(nl), FadeIn(nl2), run_time=0.9)
            else:
                self.play(Transform(cur, h), FadeOut(lab[0]), FadeOut(lab[1]), FadeIn(nl), FadeIn(nl2), run_time=1.6)
            if cur is None:
                cur = h
            lab = (nl, nl2)
            self.wait(2.2)
        return ax, cur, lab

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Lớp vỏ dày 5% bán kính chiếm bao nhiêu thể tích?")
        cx = [-2.9, -1.0, 0.9, 2.8]
        rr = 0.82
        circs = VGroup()
        for n, x in zip((2, 10, 50, 100), cx):
            outer = Circle(radius=rr, stroke_color=SOFT, stroke_width=3, fill_color=RED, fill_opacity=0.55).move_to([x, 3.0, 0])
            inner = Circle(radius=rr * 0.95, stroke_color=DIM, stroke_width=2, fill_color=C2, fill_opacity=0.85 * (1 - SH[n])).move_to([x, 3.0, 0])
            circs.add(VGroup(outer, inner))
        self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in circs], lag_ratio=0.2), run_time=1.2)
        self.play(*[FadeIn(T("n = %d" % n, 26, SOFT).move_to([x, 4.2, 0])) for n, x in zip((2, 10, 50, 100), cx)], run_time=0.5)
        bars = VGroup(); lbls = VGroup()
        for n, x in zip((2, 10, 50, 100), cx):
            h = 3.0 * SH[n]
            b = Rectangle(width=0.7, height=h, stroke_color=RED, stroke_width=2, fill_color=RED, fill_opacity=0.5).move_to([x, -3.0 + h / 2 + 0.0, 0])
            bars.add(b)
            lbls.add(T("%s%%" % vn(100 * SH[n], 1), 26, GOLD).move_to([x, -3.0 + h + 0.35, 0]))
        base = Line([-3.8, -3.0, 0], [3.7, -3.0, 0], color=DIM, stroke_width=2)
        self.play(Create(base), run_time=0.3)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.25), run_time=2.0)
        self.play(FadeIn(lbls), run_time=0.6)
        self.play(FadeIn(fitw(T("phần thể tích nằm trong lớp vỏ 5%", 28, SOFT), 8.0).move_to([0, -4.2, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- lớp vỏ ----------
        e = self.beat("shell")
        self.cap("Biến đổi: thể tích tỉ lệ với r^n")
        S0 = X("{a|V(r)} {eq|=} {b|c_{n} r^{n}}", 56, cols={"b": C2}).move_to([0, 4.5, 0])
        self.play(FadeIn(S0), run_time=0.7)
        S1 = X("{a|V(0,95)//V(1)} {eq|=} {b|0,95^{n}}", 54, cols={"b": GOLD}).move_to([0, 2.2, 0])
        S0b = S0.copy(); self.add(S0b)
        self.play(FadeIn(step_tag("lập tỉ số hai quả cầu", 3.5, SOFT, 26)), run_time=0.3)
        morph(self, S0b, S1, hl=["b"], rt=1.3)
        S2 = X("{a|phần vỏ} {eq|=} {b|1 − 0,95^{n}}", 56, cols={"b": RED}).move_to([0, -0.4, 0])
        S1b = S1.copy(); self.add(S1b)
        self.play(FadeIn(step_tag("phần còn lại là vỏ", 0.9, SOFT, 26)), run_time=0.3)
        morph(self, S1b, S2, hl=["b"], rt=1.3)
        show_box(self, stmt_box(S2, "Lớp vỏ"))
        S3 = X("{a|1 − 0,95^{n}} {eq|≥} {b|0,99} {m|⇔} {c|n ≥ 90}", 50, cols={"c": GOLD}).move_to([0, -2.8, 0])
        self.play(FadeIn(step_tag("muốn 99% thể tích", -1.9, SOFT, 26)), run_time=0.3)
        self.play(FadeIn(S3), run_time=0.8)
        self.play(FadeIn(fitw(T("0,95⁹⁰ ≈ 0,0099;  0,95⁸⁹ ≈ 0,0104", 28, DIM), 8.0).move_to([0, -4.0, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- chuẩn ----------
        e = self.beat("norm")
        self.cap("Độ dài vectơ ngẫu nhiên: ‖x‖/√n tụ về 1")
        ax, cur, lab = self.hist_scene(NORM, 0.0, 2.0, [(0.0, "0"), (1.0, "1"), (2.0, "2")], C2, "norm",
                                       lambda n: "độ lệch chuẩn ≈ %s" % vn(float(np.std(NORM[n])), 3))
        self.play(FadeIn(fitw(T("‖x‖² = x₁² + … + xₙ²  ≈  n", 30, GOLD), 8.0).move_to([0, -3.1, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("độ lệch chuẩn ≈ 1/√(2n)", 28, SOFT), 8.0).move_to([0, -4.1, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- góc ----------
        e = self.beat("angle")
        self.cap("Góc giữa hai vectơ ngẫu nhiên → 90°")
        ax, cur, lab = self.hist_scene(ANG, 0.0, 180.0, [(0.0, "0°"), (90.0, "90°"), (180.0, "180°")], C4, "ang",
                                       lambda n: "độ lệch chuẩn ≈ %s°" % vn(float(np.std(ANG[n])), 1))
        self.play(FadeIn(fitw(T("n = 1000: hầu như luôn vuông góc", 30, GOLD), 8.0).move_to([0, -3.1, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- vì sao ----------
        e = self.beat("why")
        self.cap("Vì sao: phương sai của tích vô hướng")
        W0 = X("{a|⟨x, y⟩} {eq|=} {b|x₁y₁ + x₂y₂ + … + xₙyₙ}", 42, cols={"b": C2}).move_to([0, 4.5, 0])
        fitw(W0, 8.4).move_to([0, 4.5, 0])
        self.play(FadeIn(W0), run_time=0.8)
        W1 = X("{a|Var ⟨x, y⟩} {eq|=} {b|n·1} {eq2|=} {c|n}", 52, cols={"c": GOLD}).move_to([0, 2.4, 0])
        W0b = W0.copy(); self.add(W0b)
        self.play(FadeIn(step_tag("n tích độc lập, mỗi tích có phương sai 1", 3.55, SOFT, 26)), run_time=0.3)
        morph(self, W0b, W1, hl=["c"], rt=1.3)
        W2 = X("{a|Var cos θ} {eq|≈} {b|n//n²} {eq2|=} {c|1//n}", 52, cols={"c": GOLD}).move_to([0, -0.3, 0])
        W1b = W1.copy(); self.add(W1b)
        self.play(FadeIn(step_tag("chia cho ‖x‖²‖y‖² ≈ n²", 1.05, SOFT, 26)), run_time=0.3)
        morph(self, W1b, W2, hl=["c"], rt=1.3)
        show_box(self, stmt_box(W2, "Độ lệch của cos"))
        self.play(FadeIn(fitw(T("độ lệch chuẩn của cos θ ≈ 1/√n", 32, MINT), 8.0).move_to([0, -2.8, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("n = 1000: ≈ 0,032  ⇒  góc lệch vài độ", 28, SOFT), 8.0).move_to([0, -3.8, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- khoảng cách ----------
        e = self.beat("dist")
        self.cap("100 điểm Gauss: xa nhất / gần nhất")
        XS = [-2.4, 2.4]
        hdr = VGroup(T("số chiều n", 28, SOFT).move_to([-3.1, 4.4, 0]), T("xa nhất / gần nhất", 28, SOFT).move_to([1.2, 4.4, 0]))
        self.play(FadeIn(hdr), run_time=0.4)
        mx = max(RATIO.values())
        for i, n in enumerate(NS):
            y = 3.2 - 1.3 * i
            w = max(0.3, 3.2 * (np.log(RATIO[n]) / np.log(mx)))
            bar = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=[C2, C3, C5, RED][i], fill_opacity=0.7).move_to([-0.9 + w / 2, y - 0.05, 0])
            nl = T("n = %d" % n, 32, INK).move_to([-3.1, y, 0])
            vl = fitw(T("≈ %s" % vn(RATIO[n], 1), 28, GOLD), 1.6).move_to([3.6, y, 0])
            self.play(FadeIn(nl), GrowFromEdge(bar, LEFT), FadeIn(vl), run_time=1.0)
        self.play(FadeIn(fitw(T("khoảng cách giữa hai điểm ≈ √2·√n", 30, GOLD), 8.0).move_to([0, -2.7, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("mọi điểm gần như cách đều nhau", 30, MINT), 8.0).move_to([0, -3.7, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- JL ----------
        e = self.beat("jl")
        self.cap("Chiếu ngẫu nhiên giữ khoảng cách (Johnson–Lindenstrauss)")
        ax, cur, lab = self.hist_scene(JLR, 0.0, 2.0, [(0.0, "0"), (1.0, "1"), (2.0, "2")], C5, "jl",
                                       lambda k: "độ lệch chuẩn ≈ %s" % vn(float(np.std(JLR[k])), 3), keys=KS, name="k")
        self.play(FadeIn(fitw(T("tỉ số ‖Rx − Ry‖ / ‖x − y‖ cho mọi cặp (1000 → k chiều)", 26, GOLD), 8.2).move_to([0, -3.1, 0])), run_time=0.6)
        jl = fitw(T("k ≈ log N / ε² chiều đủ giữ N điểm", 30, INK), 7.8).move_to([0, -4.5, 0])
        self.play(FadeIn(jl), run_time=0.5)
        show_box(self, stmt_box(jl, "Johnson–Lindenstrauss"))
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("thể tích dồn ra lớp vỏ: 1 − (1 − ε)ⁿ", SOFT), ("‖x‖/√n tụ quanh 1", GOLD),
               ("góc giữa hai vectơ → 90°", MINT), ("khoảng cách gần như bằng nhau", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.4, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Tập trung độ đo"), 0.5)
        show_box(self, stmt_box(grp[2], "Hệ quả"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("n = 100, vỏ dày 2% bán kính", 36, GOLD, y=-3.0), para("phần thể tích trong vỏ = ?", 34, INK, y=-4.2))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
