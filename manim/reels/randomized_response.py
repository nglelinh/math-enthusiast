"""Reel randomized-response-privacy (chương 9, bài 09_14 chủ đề hiện đại).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching randomized_response.py RandomizedResponse
Cơ chế tung xu: P(Có|Có)=3/4, P(Có|Không)=1/4 ⇒ ε = ln 3; ước lượng p̂ = 2·ŷ − 1/2; sai số ~ 1/√n.
Lời dẫn: vo_scripts_randomized_response.py.
"""
from fractions import Fraction as Fr
from math import log, sqrt, pi
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_randomized_response import BEATS

pyes = lambda truth, q=Fr(1, 2): q * (1 if truth else 0) + (1 - q) * Fr(1, 2)
assert pyes(True) == Fr(3, 4) and pyes(False) == Fr(1, 4) and pyes(True) / pyes(False) == 3
assert pyes(True, Fr(3, 4)) / pyes(False, Fr(3, 4)) == 7
rng = np.random.default_rng(14)
NP = 400
TRUTH = np.zeros(NP, dtype=bool); TRUTH[rng.choice(NP, 80, replace=False)] = True
C1F = rng.random(NP) < 0.5; C2F = rng.random(NP) < 0.5
ANS = np.where(C1F, TRUTH, C2F)
YES = int(ANS.sum())
EST = 2 * YES / NP - 0.5
assert abs(EST - 0.2) < 0.06, EST
REP = {}
for n in (100, 1000, 10000):
    ests = []
    for _ in range(30):
        tr = rng.random(n) < 0.2
        a = np.where(rng.random(n) < 0.5, tr, rng.random(n) < 0.5)
        ests.append(2 * a.mean() - 0.5)
    REP[n] = np.array(ests)
assert REP[100].std() > REP[1000].std() > REP[10000].std()


class RandomizedResponse(BeatScene):
    TITLE = "Tung đồng xu để bảo vệ riêng tư"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Hỏi một câu nhạy cảm")
        q = fitw(T("“Bạn đã từng gian lận khi thi?”", 40, GOLD), 8.0).move_to([0, 3.6, 0])
        self.play(FadeIn(q), run_time=0.8)
        ppl = VGroup(*[Circle(radius=0.22, stroke_color=INK, fill_color=C1, fill_opacity=0.6) for _ in range(12)]).arrange_in_grid(2, 6, buff=0.45).move_to([0, 1.2, 0])
        self.play(FadeIn(ppl, lag_ratio=0.1), run_time=1.0)
        self.play(FadeIn(fitw(T("hỏi thẳng: ít ai dám nói thật", 32, RED), 8.2).move_to([0, -0.8, 0])), run_time=0.6)
        ff = fitw(T("vừa có số liệu đúng, vừa không ai bị lộ?", 32, MINT), 8.2).move_to([0, -2.2, 0])
        self.play(FadeIn(ff), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- coin ----------
        e = self.beat("coin")
        self.cap("Quy tắc hai đồng xu")
        c1 = VGroup(Circle(radius=0.6, stroke_color=GOLD, fill_color=GOLD, fill_opacity=0.3), T("xu 1", 24, INK)).move_to([0, 4.0, 0])
        self.play(FadeIn(c1), run_time=0.6)
        self.play(Rotate(c1, angle=4 * pi, axis=UP), run_time=1.0)
        l1 = Arrow([0, 3.3, 0], [-2.3, 1.9, 0], color=MINT, buff=0.1); l2 = Arrow([0, 3.3, 0], [2.3, 1.9, 0], color=C2, buff=0.1)
        self.play(GrowArrow(l1), GrowArrow(l2), FadeIn(T("ngửa ½", 24, MINT).move_to([-1.9, 3.0, 0])), FadeIn(T("sấp ½", 24, C2).move_to([1.9, 3.0, 0])), run_time=0.8)
        b1 = fitw(T("trả lời THẬT", 32, MINT), 3.8).move_to([-2.3, 1.4, 0])
        c2 = VGroup(Circle(radius=0.5, stroke_color=C2, fill_color=C2, fill_opacity=0.3), T("xu 2", 22, INK)).move_to([2.3, 1.2, 0])
        self.play(FadeIn(b1), FadeIn(c2), run_time=0.6)
        self.play(Rotate(c2, angle=4 * pi, axis=UP), run_time=0.9)
        l3 = Arrow([2.3, 0.6, 0], [1.1, -0.6, 0], color=RED, buff=0.1); l4 = Arrow([2.3, 0.6, 0], [3.5, -0.6, 0], color=C1, buff=0.1)
        self.play(GrowArrow(l3), GrowArrow(l4), FadeIn(T("Có", 30, RED).move_to([1.0, -1.0, 0])), FadeIn(T("Không", 30, C1).move_to([3.6, -1.0, 0])), run_time=0.8)
        ff = fitw(T("nghe “Có”: không biết là thật hay do đồng xu", 30, GOLD), 8.2).move_to([0, -2.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Che câu trả lời"))
        self.hold(e)
        self.clear_stage()

        # ---------- crowd ----------
        e = self.beat("crowd")
        self.cap("400 sinh viên, 20% thật sự gian lận")
        dots = VGroup(*[Dot([-3.8 + 0.4 * (k % 20), 4.6 - 0.4 * (k // 20), 0], radius=0.13, color=GOLD if TRUTH[k] else DIM) for k in range(NP)])
        self.play(FadeIn(dots, lag_ratio=0.002), run_time=1.5)
        self.play(FadeIn(T("vàng = thật sự gian lận (80 người)", 26, GOLD).move_to([0, -3.7, 0])), run_time=0.5)
        self.wait(1.0)
        grp_anims = [dots[k].animate.set_color(RED if ANS[k] else C1) for k in range(NP)]
        for s in range(0, NP, 100):
            self.play(*grp_anims[s:s + 100], run_time=0.8)
        self.play(FadeIn(fitw(T("đỏ = trả lời Có:  %d người" % YES, 30, RED), 8.2).move_to([0, -4.6, 0])), run_time=0.6)
        ff = fitw(T("tỉ lệ Có = ¼ + ½ · p   ⇒   p ≈ 2 · %d/400 − ½ = %s" % (YES, ("%.3f" % EST).replace(".", ",")), 28, GOLD), 8.4).move_to([0, -5.6, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Ước lượng"))
        self.hold(e)
        self.clear_stage()

        # ---------- ratio ----------
        e = self.beat("ratio")
        self.cap("Riêng tư đến mức nào?")
        for k, (nm, v, col) in enumerate((("thật sự gian lận: P(Có) = ¾", 0.75, RED), ("không gian lận: P(Có) = ¼", 0.25, C1))):
            y = 3.8 - 1.6 * k
            lb = T(nm, 28, INK); lb.move_to([-4.0 + lb.width / 2, y + 0.55, 0])
            b = Rectangle(width=7.6 * v, height=0.5, stroke_width=0, fill_color=col, fill_opacity=0.8).move_to([-4.0 + 3.8 * v, y, 0])
            self.play(FadeIn(lb), GrowFromEdge(b, LEFT), run_time=1.0)
            self.wait(0.4)
        self.play(FadeIn(fitw(T("tỉ số  ¾ : ¼  =  3", 36, GOLD), 8.0).move_to([0, 0.2, 0])), run_time=0.6)
        ff = fitw(T("P(Có | thật) ≤ e^ε · P(Có | không),  ε = ln 3 ≈ 1,1", 28, GOLD), 8.4).move_to([0, -1.4, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Riêng tư vi phân"))
        self.play(FadeIn(fitw(T("ε càng nhỏ, càng ít tiết lộ về từng người", 28, MINT), 8.2).move_to([0, -3.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- accuracy ----------
        e = self.beat("accuracy")
        self.cap("Cái giá: độ chính xác")
        mp = lambda v: -3.6 + 7.2 * (v - 0.0) / 0.4
        tr = DashedLine([mp(0.2), 4.6, 0], [mp(0.2), -2.4, 0], color=GOLD)
        self.play(Create(tr), FadeIn(T("20%", 24, GOLD).move_to([mp(0.2), 4.9, 0])), run_time=0.6)
        for k, n in enumerate((100, 1000, 10000)):
            y = 3.4 - 2.4 * k
            self.play(FadeIn(Line([mp(0.0), y, 0], [mp(0.4), y, 0], color=DIM)), FadeIn(T("n = %d" % n, 24, INK).move_to([-3.2, y + 0.55, 0])), run_time=0.4)
            ds = VGroup(*[Dot([mp(float(np.clip(v, 0, 0.4))), y, 0], radius=0.09, color=[C2, MINT, GOLD][k], fill_opacity=0.8) for v in REP[n]])
            self.play(LaggedStart(*[FadeIn(d, scale=2) for d in ds], lag_ratio=0.06), run_time=2.0)
            self.wait(0.4)
        ff = fitw(T("sai số giảm theo 1/√n", 38, GOLD), 7.4).move_to([0, -3.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Độ chính xác"))
        self.hold(e)
        self.clear_stage()

        # ---------- dwork ----------
        e = self.beat("dwork")
        self.cap("Từ định nghĩa đến tiêu chuẩn")
        t1 = para("2006: Dwork, McSherry, Nissim, Smith", 32, INK, y=3.7, w=7.6)
        self.play(FadeIn(t1), run_time=0.7)
        t2 = para("định nghĩa riêng tư vi phân + cơ chế nhiễu Laplace", 30, GOLD, y=2.1, w=7.6)
        self.play(FadeIn(t2), run_time=0.7)
        show_box(self, stmt_box(t2, "Định nghĩa"))
        self.play(FadeIn(fitw(T("Apple, Google, điều tra dân số Hoa Kỳ 2020", 30, MINT), 8.2).move_to([0, -0.2, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("tung xu che câu trả lời từng người", SOFT), ("tỉ số ≤ 3  ⇒  ε = ln 3", GOLD), ("đảo công thức: ước lượng đúng cả nhóm", MINT), ("sai số ~ 1/√n", C2)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Riêng tư vi phân"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("xu 1: nói thật với xác suất ¾", 38, GOLD, y=1.0, w=8.0), para("ε = ?", 44, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
