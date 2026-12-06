"""Reel ml-union-bound-overfit (chương 6, bài 06_10 Lý thuyết học máy).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching ml_union_bound.py MlUnionBound
n=40 mẫu, mọi bộ phân loại đoán bừa (sai số thật 0,5).  Hoeffding 2e^{-2nε²}; cận hợp ε=√(ln(2|H|/δ)/(2n)); n ≥ ln(2|H|/δ)/(2ε²).
Lời dẫn: vo_scripts_ml_union_bound.py.
"""
import numpy as np
from math import log, sqrt, exp, ceil
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_ml_union_bound import BEATS

N = 40
DELTA = 0.05
rng = np.random.default_rng(2024)
ONE = rng.binomial(N, 0.5, size=4000) / N
assert abs(np.mean(ONE) - 0.5) < 0.01 and abs(np.std(ONE) - sqrt(0.25 / N)) < 0.006 and round(sqrt(0.25 / N), 2) == 0.08
HS = [1, 10, 1000, 100000]
BEST = {h: rng.binomial(N, 0.5, size=(600, h)).min(axis=1) / N for h in HS}
GAP = {h: 0.5 - float(np.mean(BEST[h])) for h in HS}
eps = lambda h, n=N, d=DELTA: sqrt(log(2 * h / d) / (2 * n))
BOUND = {h: eps(h) for h in HS}
assert [round(BOUND[h], 2) for h in HS] == [0.21, 0.27, 0.36, 0.44]
assert all(GAP[h] < BOUND[h] for h in HS) and GAP[1] < 0.03 and GAP[100000] > 0.18
assert GAP[1] < GAP[10] < GAP[1000] < GAP[100000]
HB = lambda n, e: 2 * exp(-2 * n * e * e)
assert [round(HB(n, 0.1), 4) for n in (40, 200)] == [0.8987, 0.0366] and HB(1000, 0.1) < 5e-9
nmin = lambda h, e=0.1, d=DELTA: ceil(log(2 * h / d) / (2 * e * e))
assert [nmin(h) for h in (10 ** 3, 10 ** 6, 10 ** 9)] == [530, 876, 1221]


def vn(v, d=2):
    return ("%.*f" % (d, v)).replace(".", ",")


class MlUnionBound(BeatScene):
    TITLE = "Chọn tốt nhất trên mẫu luôn lạc quan"
    VO = {n: s for _, n, s in BEATS}

    def hist(self, ax, vals, lo, hi, color, nb):
        cnt, edges = np.histogram(vals, bins=nb, range=(lo, hi))
        hmax = cnt.max()
        g = VGroup()
        for c, a, b in zip(cnt, edges[:-1], edges[1:]):
            h = max(c / hmax * 3.0, 0.02)
            p0 = ax.c2p(a, 0); p1 = ax.c2p(b, 0)
            r = Rectangle(width=(p1[0] - p0[0]) * 0.92, height=h, stroke_width=0, fill_color=color, fill_opacity=0.75)
            r.move_to([(p0[0] + p1[0]) / 2, p0[1] + h / 2, 0])
            g.add(r)
        return g

    def axes(self, y, lo=0.1, hi=0.9, ticks=((0.1, "0,1"), (0.5, "0,5"), (0.9, "0,9"))):
        ax = Axes(x_range=[lo, hi, (hi - lo) / 4], y_range=[0, 4, 1], x_length=7.2, y_length=3.4,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, y, 0])
        tk = VGroup(*[T(s, 22, DIM).move_to(ax.c2p(v, 0) + 0.3 * DOWN) for v, s in ticks])
        return ax, tk

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Một bộ phân loại đoán bừa, 40 mẫu")
        ax, tk = self.axes(2.8, 0.0, 1.0, ((0, "0"), (0.5, "0,5"), (1, "1")))
        self.play(Create(ax), FadeIn(tk), run_time=0.8)
        self.play(FadeIn(fitw(T("sai số đo được trên mẫu", 26, SOFT), 8.0).move_to([0, 5.0, 0])), run_time=0.4)
        first = ONE[:25]
        h = self.hist(ax, first, -0.0125, 1.0125, C2, 41)
        self.play(FadeIn(h), run_time=0.6)
        cur = h
        for m in (100, 500, 4000):
            nh = self.hist(ax, ONE[:m], -0.0125, 1.0125, C2, 41)
            self.play(Transform(cur, nh), run_time=1.2)
            self.wait(0.8)
        ln = DashedLine(ax.c2p(0.5, 0), ax.c2p(0.5, 4), color=GOLD, stroke_width=3)
        self.play(Create(ln), run_time=0.5)
        self.play(FadeIn(fitw(T("sai số thật = 0,5", 34, GOLD), 8.2).move_to([0, 0.1, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("độ lệch chuẩn √(0,25/40) ≈ 0,08", 32, MINT), 8.2).move_to([0, -1.1, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("mẫu càng nhỏ, số đo càng nhiễu", 30, RED), 8.2).move_to([0, -2.4, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- Hoeffding ----------
        e = self.beat("hoeffding")
        self.cap("Hoeffding: cận cho một hàm")
        F = X("{a|P(|R̂ − R| > ε)} {le|≤} {b|2e^{−2nε²}}", 50, cols={"b": GOLD}).move_to([0, 4.3, 0])
        fitw(F, 8.3).move_to([0, 4.3, 0])
        self.play(FadeIn(F), run_time=0.9)
        show_box(self, stmt_box(F, "Bất đẳng thức Hoeffding"))
        self.play(FadeIn(fitw(T("R̂: sai số trên mẫu     R: sai số thật", 26, SOFT), 8.2).move_to([0, 2.3, 0])), run_time=0.5)
        self.play(FadeIn(fitw(T("ε = 0,1", 32, MINT), 8.2).move_to([0, 1.4, 0])), run_time=0.4)
        rows = [(40, HB(40, .1), "0,90", "rất yếu"), (200, HB(200, .1), "0,037", "3,7%"), (1000, HB(1000, .1), "4·10⁻⁹", "gần như chắc chắn")]
        XS = [-3.0, -0.6, 2.6]
        for k, (n, v, s, cm) in enumerate(rows):
            y = 0.3 - 1.1 * k
            r = VGroup(T("n = %d" % n, 30, INK).move_to([XS[0], y, 0]), T("≤ " + s, 32, GOLD).move_to([XS[1], y, 0]), fitw(T(cm, 26, SOFT), 2.8).move_to([XS[2], y, 0]))
            self.play(FadeIn(r, shift=0.1 * UP), run_time=0.7)
            self.wait(0.6)
        pw = T("cận giảm rất nhanh theo n", 30, MINT).move_to([0, -3.4, 0])
        self.play(FadeIn(pw), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- chọn tốt nhất ----------
        e = self.beat("select")
        self.cap("Chọn tốt nhất trong H bộ phân loại bừa")
        ax, tk = self.axes(2.9)
        self.play(Create(ax), FadeIn(tk), run_time=0.7)
        self.play(FadeIn(fitw(T("sai số đo được của bộ tốt nhất", 26, SOFT), 8.0).move_to([0, 5.0, 0])), run_time=0.4)
        cur = None; lab = None
        ln = DashedLine(ax.c2p(0.5, 0), ax.c2p(0.5, 4), color=GOLD, stroke_width=3)
        self.play(Create(ln), run_time=0.4)
        for hh in HS:
            hg = self.hist(ax, BEST[hh], 0.1, 0.9, MINT, 32)
            hl = T("H = %s" % ("{:,}".format(hh).replace(",", " ")), 36, GOLD).move_to([0, 0.2, 0])
            ml = fitw(T("trung bình %s,  sai số thật vẫn 0,5" % vn(float(np.mean(BEST[hh]))), 28, MINT), 8.2).move_to([0, -0.9, 0])
            if cur is None:
                self.play(FadeIn(hg), FadeIn(hl), FadeIn(ml), run_time=0.9); cur = hg
            else:
                self.play(Transform(cur, hg), FadeOut(lab[0]), FadeOut(lab[1]), FadeIn(hl), FadeIn(ml), run_time=1.5)
            lab = (hl, ml)
            self.wait(2.0)
        self.play(FadeIn(fitw(T("tưởng đã học được, thật ra chỉ chọn may mắn", 32, RED), 8.2).move_to([0, -2.4, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- cận hợp ----------
        e = self.beat("union")
        self.cap("Cận hợp trên cả lớp H")
        U0 = X("{a|P(∃h: |R̂ − R| > ε)} {le|≤} {b|Σ_{h} P(|R̂_{h} − R_{h}| > ε)}", 40, cols={"b": C2}).move_to([0, 4.4, 0])
        fitw(U0, 8.4).move_to([0, 4.4, 0])
        self.play(FadeIn(U0), run_time=0.9)
        U1 = X("{a|P(∃h: …)} {le|≤} {b||H| · 2e^{−2nε²}} {eq|=} {c|δ}", 44, cols={"b": GOLD, "c": MINT}).move_to([0, 2.5, 0])
        fitw(U1, 8.4).move_to([0, 2.5, 0])
        U0b = U0.copy(); self.add(U0b)
        self.play(FadeIn(step_tag("mỗi hàm cho 2e^(−2nε²); đặt tổng bằng δ", 3.5, SOFT, 24)), run_time=0.3)
        morph(self, U0b, U1, hl=["b", "c"], rt=1.4)
        U2 = X("{a|ε} {eq|=} {b|√(ln(2|H|/δ) / (2n))}", 52, cols={"b": GOLD}).move_to([0, 0.2, 0])
        fitw(U2, 8.0).move_to([0, 0.2, 0])
        U1b = U1.copy(); self.add(U1b)
        self.play(FadeIn(step_tag("giải theo ε", 1.75, SOFT, 26)), run_time=0.3)
        morph(self, U1b, U2, hl=["b"], rt=1.4)
        show_box(self, stmt_box(U2, "Cận cho cả lớp hữu hạn"))
        self.play(FadeIn(fitw(T("cái giá của việc chọn: ln|H| nằm trong căn", 30, RED), 8.2).move_to([0, -2.0, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("với xác suất ≥ 1 − δ, mọi h đều có |R̂ − R| ≤ ε", 28, MINT), 8.2).move_to([0, -3.2, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- so sánh cận và thực nghiệm ----------
        e = self.beat("gap")
        self.cap("n = 40, δ = 0,05: cận so với thực nghiệm")
        self.play(FadeIn(T("khoảng cách R − R̂ của bộ tốt nhất", 26, SOFT).move_to([0, 5.0, 0])), run_time=0.4)
        for k, hh in enumerate(HS):
            y = 3.2 - 1.5 * k
            wb = 6.0 * BOUND[hh] / 0.5; wg = 6.0 * GAP[hh] / 0.5
            b1 = Rectangle(width=wb, height=0.42, stroke_width=0, fill_color=GOLD, fill_opacity=0.65).move_to([-3.2 + wb / 2, y + 0.28, 0])
            b2 = Rectangle(width=wg, height=0.42, stroke_width=0, fill_color=MINT, fill_opacity=0.75).move_to([-3.2 + wg / 2, y - 0.28, 0])
            lh = T("H = %s" % ("{:,}".format(hh).replace(",", " ")), 24, INK); lh.move_to([-3.2 + lh.width / 2, y + 0.95, 0])
            t1 = T(vn(BOUND[hh]), 22, GOLD).move_to([-3.2 + wb + 0.5, y + 0.28, 0])
            t2 = T(vn(GAP[hh]), 22, MINT).move_to([-3.2 + wg + 0.5, y - 0.28, 0])
            self.play(FadeIn(lh), GrowFromEdge(b1, LEFT), GrowFromEdge(b2, LEFT), FadeIn(t1), FadeIn(t2), run_time=1.1)
            self.wait(1.2)
        self.play(FadeIn(T("vàng: cận      xanh: đo được", 24, SOFT).move_to([0, -2.9, 0])), run_time=0.4)
        self.play(FadeIn(fitw(T("thực nghiệm luôn nằm dưới cận", 32, MINT), 8.2).move_to([0, -4.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- số mẫu ----------
        e = self.beat("samples")
        self.cap("Cần bao nhiêu mẫu?")
        S0 = X("{a|n} {ge|≥} {b|ln(2|H|/δ) // 2ε²}", 52, cols={"b": GOLD}).move_to([0, 3.9, 0])
        self.play(FadeIn(S0), run_time=0.9)
        show_box(self, stmt_box(S0, "Cỡ mẫu cho lớp hữu hạn"))
        self.play(FadeIn(fitw(T("ε = 0,1,  δ = 0,05", 32, SOFT), 8.2).move_to([0, 1.8, 0])), run_time=0.4)
        for k, (hh, lbl) in enumerate(((10 ** 3, "10³"), (10 ** 6, "10⁶"), (10 ** 9, "10⁹"))):
            y = 0.7 - 1.3 * k
            n_ = nmin(hh)
            w = 5.5 * n_ / 1300
            b = Rectangle(width=w, height=0.55, stroke_width=0, fill_color=C2, fill_opacity=0.75).move_to([-3.0 + w / 2, y, 0])
            lb_ = T("|H| = " + lbl, 28, INK); lb_.move_to([-3.0 + lb_.width / 2, y + 0.65, 0])
            self.play(FadeIn(lb_), GrowFromEdge(b, LEFT), FadeIn(T("n ≥ %d" % n_, 28, GOLD).move_to([-3.0 + w + 1.0, y, 0])), run_time=1.0)
            self.wait(1.0)
        self.play(FadeIn(fitw(T("nhân |H| lên 10³ lần: chỉ thêm khoảng 350 mẫu", 30, MINT), 8.2).move_to([0, -3.4, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("số mẫu tăng theo logarit của |H|", 32, GOLD), 8.2).move_to([0, -4.5, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- sức chứa ----------
        e = self.beat("capacity")
        self.cap("Vì sao phải hạn chế lớp hàm")
        d1 = para("ln|H| = số bit để mô tả một hàm trong lớp", 32, INK, y=3.5, w=8.0)
        self.play(FadeIn(d1), run_time=0.7)
        d2 = para("lớp càng lớn, mẫu càng nhiều", 34, GOLD, y=1.6, w=8.0)
        self.play(FadeIn(d2), run_time=0.7)
        show_box(self, stmt_box(d2, "Đánh đổi"))
        d3 = para("lớp vô hạn: |H| = ∞, cận vô nghĩa", 32, RED, y=-0.6, w=8.0)
        self.play(FadeIn(d3), run_time=0.7)
        d4 = para("cần thước đo sức chứa khác:", 30, SOFT, y=-2.2, w=8.0)
        self.play(FadeIn(d4), run_time=0.5)
        self.play(FadeIn(fitw(T("số chiều VC, độ phức tạp Rademacher", 32, MINT), 8.2).move_to([0, -3.4, 0])), run_time=0.7)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("sai số trên mẫu là ước lượng nhiễu", SOFT), ("Hoeffding: 2e^(−2nε²) cho từng hàm", GOLD),
               ("cận hợp: thêm ln|H| cho cả lớp", MINT), ("chọn tốt nhất trên mẫu luôn lạc quan", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[2], "Cận hợp"), 0.5)
        show_box(self, stmt_box(grp[3], "Cảnh báo"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("|H| = 10⁶,  ε = 0,1,  δ = 0,05", 36, GOLD, y=-3.2), para("n tối thiểu = ?", 36, INK, y=-4.4))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
