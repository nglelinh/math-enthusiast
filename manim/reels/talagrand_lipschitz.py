"""Reel lipschitz-concentration-gauss (chương 8, bài 08_09 Talagrand).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching talagrand_lipschitz.py TalagrandLipschitz
P(|f(X) − Med| > t) ≤ 2 exp(−t²/(2L²)) cho X ~ N(0, I_n), f L-Lipschitz; mô phỏng ‖X‖, Σx/√n, max x, ‖X‖².
Lời dẫn: vo_scripts_talagrand_lipschitz.py.
"""
import numpy as np
from math import exp, sqrt, pi
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_talagrand_lipschitz import BEATS

NS = [1, 10, 100, 1000]
M = 3000
rng = np.random.default_rng(777)
NORM, SUM, MAX, SQ = {}, {}, {}, {}
for n in NS:
    X_ = rng.standard_normal((M, n))
    NORM[n] = np.linalg.norm(X_, axis=1)
    SUM[n] = X_.sum(1) / sqrt(n)
    MAX[n] = X_.max(1)
    SQ[n] = NORM[n] ** 2
    del X_
assert abs(np.std(NORM[1]) - sqrt(1 - 2 / pi)) < 0.03
assert all(np.std(NORM[n]) < 0.75 for n in NS) and abs(np.std(NORM[1000]) - 1 / sqrt(2)) < 0.03
assert all(abs(np.std(SUM[n]) - 1) < 0.05 for n in NS)
assert np.std(MAX[1000]) < 0.45 and np.std(MAX[1000]) < np.std(MAX[10]) < np.std(MAX[1]) + 0.01
assert abs(np.std(SQ[1000]) - sqrt(2000)) < 3 and abs(np.std(SQ[100]) - sqrt(200)) < 1.0
assert abs(np.mean(NORM[1000]) - sqrt(1000)) < 0.7
BD = lambda t, L=1.0: 2 * exp(-t * t / (2 * L * L))
TV = [(1, BD(1)), (2, BD(2)), (3, BD(3))]
assert [round(v, 4) for _, v in TV] == [1.2131, 0.2707, 0.0222]
EMP = {t: float(np.mean(np.abs(NORM[1000] - np.median(NORM[1000])) > t)) for t in (1, 2, 3)}
assert all(EMP[t] <= BD(t) for t in (1, 2, 3)) and EMP[2] < 0.02 and EMP[3] < 0.002
assert round(BD(4, 2.0), 4) == 0.2707


def vn(v, d=2):
    return ("%.*f" % (d, v)).replace(".", ",")


class TalagrandLipschitz(BeatScene):
    TITLE = "Hàm Lipschitz của vectơ Gauss tập trung"
    VO = {n: s for _, n, s in BEATS}

    def hist(self, ax, vals, lo, hi, color, nb=36):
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

    def axes(self, y, lo, hi, ticks):
        ax = Axes(x_range=[lo, hi, (hi - lo) / 4], y_range=[0, 4, 1], x_length=7.2, y_length=3.4,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, y, 0])
        tk = VGroup(*[T(s, 22, DIM).move_to(ax.c2p(v, 0) + 0.3 * DOWN) for v, s in ticks])
        return ax, tk

    def hist_scene(self, data, color, caption_fn, lo=-4, hi=4, center=True, keys=NS, y=2.9, ticks=None):
        ticks = ticks or [(-4, "−4"), (0, "0"), (4, "4")]
        ax, tk = self.axes(y, lo, hi, ticks)
        self.play(Create(ax), FadeIn(tk), run_time=0.7)
        cur = None; lab = None
        for n in keys:
            vals = data[n] - np.median(data[n]) if center else data[n]
            hg = self.hist(ax, vals, lo, hi, color)
            l1 = T("n = %d" % n, 36, GOLD).move_to([0, 0.2, 0])
            l2 = fitw(T(caption_fn(n), 28, MINT), 8.2).move_to([0, -0.9, 0])
            if cur is None:
                self.play(FadeIn(hg), FadeIn(l1), FadeIn(l2), run_time=0.9); cur = hg
            else:
                self.play(Transform(cur, hg), FadeOut(lab[0]), FadeOut(lab[1]), FadeIn(l1), FadeIn(l2), run_time=1.4)
            lab = (l1, l2)
            self.wait(2.0)
        return ax

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Độ dài của vectơ Gauss: ‖X‖ − trung vị")
        self.hist_scene(NORM, C2, lambda n: "trung vị ≈ %s,  độ lệch chuẩn %s" % (vn(float(np.median(NORM[n])), 1), vn(float(np.std(NORM[n])))))
        self.play(FadeIn(fitw(T("n tăng 1000 lần, độ nhòe không tăng", 32, GOLD), 8.2).move_to([0, -2.2, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("độ lệch chuẩn luôn dưới 1", 32, MINT), 8.2).move_to([0, -3.3, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- định lý ----------
        e = self.beat("theorem")
        self.cap("Tập trung Gauss cho hàm Lipschitz")
        D = X("{a|f L-Lipschitz:}  {b||f(x) − f(y)| ≤ L‖x − y‖}", 40, cols={"b": C2}).move_to([0, 4.4, 0])
        fitw(D, 8.4).move_to([0, 4.4, 0])
        self.play(FadeIn(D), run_time=0.9)
        F = X("{a|P(|f(X) − Med| > t)} {le|≤} {b|2e^{−t²/(2L²)}}", 46, cols={"b": GOLD}).move_to([0, 2.2, 0])
        fitw(F, 7.6).move_to([0, 2.2, 0])
        self.play(FadeIn(F), run_time=0.9)
        show_box(self, stmt_box(F, "Định lý (tập trung Gauss)"))
        self.play(FadeIn(fitw(T("X ~ N(0, Iₙ) trong n chiều", 30, SOFT), 8.2).move_to([0, 0.2, 0])), run_time=0.5)
        self.play(FadeIn(fitw(T("số chiều n không có mặt ở vế phải", 34, MINT), 8.2).move_to([0, -1.3, 0])), run_time=0.7)
        ln = Line([-3.6, 0, 0], [3.6, 0, 0]).set_color(DIM).set_stroke(width=2)
        xs = np.linspace(-3.4, 3.4, 200)
        curve = VMobject(color=GOLD, stroke_width=4).set_points_smoothly([np.array([x, -3.9 + 2.2 * exp(-x * x / 2.0), 0]) for x in xs])
        self.play(Create(curve), run_time=1.2)
        self.play(FadeIn(fitw(T("đuôi giảm như đường cong chuông, ở mọi n", 28, GOLD), 8.2).move_to([0, -4.9, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- đuôi ----------
        e = self.beat("tails")
        self.cap("‖X‖ có L = 1: cận so với thực tế (n = 1000)")
        XS = [-3.2, -0.7, 2.2]
        hd = VGroup(*[fitw(T(c, 26, col), 2.4).move_to([x, 4.5, 0]) for c, x, col in zip(["t", "cận 2e^(−t²/2)", "đo được"], XS, [SOFT, GOLD, MINT])])
        self.play(FadeIn(hd), run_time=0.4)
        em = {1: "15,6%", 2: "0,5%", 3: "< 0,1%"}
        for k, (t, v) in enumerate(TV):
            y = 3.3 - 1.4 * k
            bs = ("%s%%" % vn(v * 100, 1)) if v < 1 else "> 100%"
            r = VGroup(T(str(t), 36, INK).move_to([XS[0], y, 0]), T(bs, 34, GOLD).move_to([XS[1], y, 0]), T(em[t], 34, MINT).move_to([XS[2], y, 0]))
            self.play(FadeIn(r, shift=0.1 * UP), run_time=0.7)
            self.wait(0.8)
        self.play(FadeIn(fitw(T("t = 1: cận lớn hơn 1, không cho thông tin", 28, SOFT), 8.2).move_to([0, -1.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("t = 2, 3: cận Gauss giảm rất nhanh", 30, GOLD), 8.2).move_to([0, -2.7, 0])), run_time=0.6)
        ff = fitw(T("cận luôn đúng, dù không sắc", 36, MINT), 7.8).move_to([0, -4.2, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Nhận xét"))
        self.hold(e)
        self.clear_stage()

        # ---------- hàm khác ----------
        e = self.beat("others")
        self.cap("Tổng chuẩn hoá: Σxᵢ/√n (L = 1)")
        self.hist_scene(SUM, C5, lambda n: "độ lệch chuẩn %s" % vn(float(np.std(SUM[n]))))
        self.clear_stage()
        self.cap("Giá trị lớn nhất: max xᵢ (L = 1)")
        self.hist_scene(MAX, C4, lambda n: "độ lệch chuẩn %s" % vn(float(np.std(MAX[n]))), lo=-3, hi=3, ticks=[(-3, "−3"), (0, "0"), (3, "3")])
        self.play(FadeIn(fitw(T("mọi hàm L = 1 đều bị giữ chặt", 34, GOLD), 8.2).move_to([0, -2.3, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- L quan trọng ----------
        e = self.beat("lmatters")
        self.cap("Hằng số Lipschitz quyết định độ nhòe")
        XS = [-3.4, -0.5, 2.5]
        hd = VGroup(*[fitw(T(c, 24, col), 2.7).move_to([x, 4.6, 0]) for c, x, col in zip(["hàm", "hằng số L", "độ lệch chuẩn"], XS, [SOFT, GOLD, MINT])])
        self.play(FadeIn(hd), run_time=0.4)
        rws = [("‖X‖", "1", "≤ 0,71"), ("Σxᵢ/√n", "1", "1"), ("‖X‖²", "≈ 2√n", "√(2n)"), ("Σxᵢ", "√n", "√n")]
        for k, (f, L, s) in enumerate(rws):
            y = 3.5 - 1.1 * k
            col = INK if k < 2 else RED
            r = VGroup(T(f, 30, col).move_to([XS[0], y, 0]), T(L, 30, GOLD).move_to([XS[1], y, 0]), T(s, 30, MINT).move_to([XS[2], y, 0]))
            self.play(FadeIn(r, shift=0.1 * UP), run_time=0.7)
            self.wait(0.6)
        ax, tk = self.axes(-2.4, 0, 1, [(0, ""), (1, "")])
        self.play(FadeIn(fitw(T("độ lệch chuẩn của ‖X‖²", 26, SOFT), 8.0).move_to([0, -0.6, 0])), run_time=0.4)
        for k, n in enumerate((10, 100, 1000)):
            y = -1.5 - 0.9 * k
            w = 6.0 * np.std(SQ[n]) / 50.0
            b = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=RED, fill_opacity=0.7).move_to([-3.4 + w / 2, y, 0])
            self.play(FadeIn(T("n=%d" % n, 24, INK).move_to([-3.9, y, 0]).align_to([-4.4, 0, 0], LEFT)), GrowFromEdge(b, LEFT), FadeIn(T(vn(float(np.std(SQ[n])), 1), 24, GOLD).move_to([-3.4 + w + 0.7, y, 0])), run_time=0.9)
            self.wait(0.5)
        ff = fitw(T("độ lệch chuẩn vẫn cỡ L", 36, MINT), 7.8).move_to([0, -5.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- vì sao ----------
        e = self.beat("why")
        self.cap("Vì sao đáng kinh ngạc")
        d1 = para("2 chiều: hàm có thể dao động tự do", 32, INK, y=3.4, w=8.0)
        self.play(FadeIn(d1), run_time=0.7)
        d2 = para("1000 chiều: hàm trơn gần như hằng số", 32, GOLD, y=1.3, w=7.0)
        self.play(FadeIn(d2), run_time=0.7)
        show_box(self, stmt_box(d2, "Hiện tượng tập trung"))
        d3 = para("hầu hết dữ liệu mới cho kết quả gần trung vị", 30, MINT, y=-1.2, w=8.0)
        self.play(FadeIn(d3), run_time=0.7)
        d4 = para("nền cho xác suất nhiều chiều (Talagrand)", 30, SOFT, y=-2.8, w=8.0)
        self.play(FadeIn(d4), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("hàm L-Lipschitz của vectơ Gauss", SOFT), ("đuôi Gauss quanh trung vị, không phụ thuộc n", GOLD),
               ("độ nhòe chỉ phụ thuộc hằng số L", MINT), ("so sánh: chuẩn hoá để L = 1", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.0) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Tập trung Gauss"), 0.5)
        show_box(self, stmt_box(grp[2], "Hằng số quyết định"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("L = 2,  t = 4", 40, GOLD, y=-3.2), para("P(|f − Med| > 4) ≤ ?", 36, INK, y=-4.4))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
