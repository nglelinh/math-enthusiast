"""Reel weyl-algebra-bernstein-sato (chương 8, bài 08_10 Kashiwara).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching weyl_bernstein_sato.py WeylBS
[∂,x]=1 trên đơn thức; ∂^k x^{k(s+1)} = k^k ∏(s+j/k) x^{ks}  ⇒ nghiệm −j/k.   Lời dẫn: vo_scripts_weyl_bernstein_sato.py.
"""
from fractions import Fraction as Fr
from math import pi
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_weyl_bernstein_sato import BEATS

# [∂,x]=1 trên x^n:  ∂(x·x^n) = (n+1) x^n ; x·∂(x^n) = n x^n
for n in range(0, 8):
    assert (n + 1) - n == 1


def dpow_coef(k, alpha):  # ∂^k x^alpha = alpha(alpha-1)...(alpha-k+1) x^(alpha-k)
    c = Fr(1)
    for j in range(k):
        c *= alpha - j
    return c


def bpoly(k, s):  # k^k ∏_{j=1..k} (s + j/k)
    c = Fr(k) ** k
    for j in range(1, k + 1):
        c *= s + Fr(j, k)
    return c


for k in range(1, 7):
    for s in (Fr(0), Fr(1, 3), Fr(-5, 7), Fr(2), Fr(7, 2)):
        assert dpow_coef(k, k * (s + 1)) == bpoly(k, s)
assert dpow_coef(2, 2 * (Fr(3) + 1)) == (2 * 3 + 2) * (2 * 3 + 1)
ROOTS = {k: [Fr(-j, k) for j in range(1, k + 1)] for k in range(1, 6)}
assert all(bpoly(k, r) == 0 for k in ROOTS for r in ROOTS[k])
# x∂ − k triệt tiêu x^k ; ∂ − λ triệt tiêu e^{λx} (đạo hàm số)
for k in range(5):
    assert k * 1 - k == 0
h = 1e-6
for lam in (2.0, -1.5):
    x0 = 0.7
    f = lambda x: np.exp(lam * x)
    assert abs((f(x0 + h) - f(x0 - h)) / (2 * h) - lam * f(x0)) < 1e-6


SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


class WeylBS(BeatScene):
    TITLE = "Đại số Weyl và hàm b Bernstein–Sato"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Hai phép toán: nhân với x và lấy đạo hàm")
        hdr = X("{a|∂(x · x^{n})} {eq|=} {b|(n+1) x^{n}}", 40, cols={"b": GOLD}).move_to([0, 4.2, 0])
        hdr2 = X("{a|x · ∂(x^{n})} {eq|=} {b|n x^{n}}", 40, cols={"b": C2}).move_to([0, 3.0, 0])
        fitw(hdr, 7.4).move_to([0, 4.2, 0]); fitw(hdr2, 7.4).move_to([0, 3.0, 0])
        self.play(FadeIn(hdr), run_time=0.8)
        self.play(FadeIn(hdr2), run_time=0.8)
        rows = VGroup()
        for n in range(0, 5):
            y = 1.4 - 0.95 * n
            rows.add(T("n = %d :   %d·x%s  −  %d·x%s  =  x%s" % (n, n + 1, str(n).translate(SUP), n, str(n).translate(SUP), str(n).translate(SUP)), 30, INK).move_to([0, y, 0]))
        self.play(FadeIn(rows, lag_ratio=0.35), run_time=2.5)
        ff = fitw(T("∂x − x∂ = 1", 52, GOLD), 6.0).move_to([0, -3.7, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Quan hệ Weyl"))
        self.play(FadeIn(fitw(T("thứ tự không đổi chỗ được", 30, MINT), 8.2).move_to([0, -5.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- weyl ----------
        e = self.beat("weyl")
        self.cap("Phương trình vi phân = phần tử đại số Weyl")
        tbl = [("e²ˣ", "∂ − 2", C2), ("x³", "x∂ − 3", MINT), ("1", "∂", GOLD)]
        for k, (f, op, col) in enumerate(tbl):
            y = 3.6 - 1.7 * k
            a = T(f, 40, INK).move_to([-3.0, y, 0])
            ar = Arrow([-2.2, y, 0], [-1.3, y, 0], buff=0, color=SOFT, stroke_width=4)
            b = fitw(T("bị triệt tiêu bởi  " + op, 30, col), 5.2)
            b.move_to([-1.0 + b.width / 2, y, 0])
            self.play(FadeIn(a), run_time=0.6)
            self.play(FadeIn(ar), FadeIn(b), run_time=0.8)
            self.wait(0.6)
        ff = fitw(T("hàm = mô-đun trên đại số Weyl (D-module)", 34, GOLD), 8.0).move_to([0, -2.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "D-module"))
        self.play(FadeIn(fitw(T("Kashiwara: nghiên cứu hàm qua phương trình triệt tiêu nó", 28, SOFT), 8.2).move_to([0, -3.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- b-function x² ----------
        e = self.beat("bs")
        self.cap("Hàm b của f = x²")
        s0 = X("{a|(x²)^{s+1}} {eq|=} {b|x^{2s+2}}", 44, cols={"b": INK}).move_to([0, 4.2, 0])
        fitw(s0, 7.0).move_to([0, 4.2, 0])
        self.play(FadeIn(s0), run_time=0.8)
        s1 = fitw(X("{a|∂ :} {b|(2s+2) · x^{2s+1}}", 40, cols={"b": C2}), 7.4).move_to([0, 2.7, 0])
        s2 = fitw(X("{a|∂ :} {b|(2s+2)(2s+1) · x^{2s}}", 40, cols={"b": MINT}), 7.4).move_to([0, 1.2, 0])
        self.play(FadeIn(s1), run_time=0.8)
        self.play(FadeIn(s2), run_time=0.8)
        eq = fitw(X("{a|∂² f^{s+1}} {eq|=} {b|b(s) · f^{s}}", 44, cols={"a": GOLD, "b": GOLD}), 7.4).move_to([0, -0.8, 0])
        self.play(FadeIn(eq), run_time=0.6)
        show_box(self, stmt_box(eq, "Bernstein–Sato"))
        self.play(FadeIn(fitw(T("b(s) = (s + 1)(s + ½)", 40, GOLD), 7.4).move_to([0, -2.8, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("nghiệm: s = −1 và s = −1/2", 32, MINT), 8.2).move_to([0, -4.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- general ----------
        e = self.beat("general")
        self.cap("f = xᵏ : nghiệm −j/k")
        fm = fitw(T("b(s) = ∏ (s + j/k),  j = 1 … k", 36, GOLD), 8.0).move_to([0, 4.3, 0])
        self.play(FadeIn(fm), run_time=0.8)
        for k in range(1, 6):
            y = 2.6 - 1.15 * (k - 1)
            ln = Line([-4.0, y, 0], [4.0, y, 0], color=DIM, stroke_width=2)
            # trục: s từ −1.15 đến 0.15 → x từ −4 đến 4
            mp = lambda r: -4.0 + 8.0 * (float(r) + 1.15) / 1.3
            lbl = T("k = %d" % k, 22, INK).move_to([-3.9 + 0.5, y + 0.4, 0])
            self.add(ln); self.add(lbl)
            ds = VGroup(*[Dot([mp(r), y, 0], radius=0.13, color=MINT) for r in ROOTS[k]])
            self.play(FadeIn(ds, lag_ratio=0.2), run_time=0.7 + 0.15 * k)
        ax = VGroup(*[T(t, 20, SOFT).move_to([-4.0 + 8.0 * (v + 1.15) / 1.3, -3.1, 0]) for t, v in (("−1", -1.0), ("−½", -0.5), ("0", 0.0))])
        self.play(FadeIn(ax), run_time=0.5)
        self.play(FadeIn(fitw(T("nghiệm: các số hữu tỉ âm −j/k", 34, MINT), 8.2).move_to([0, -4.4, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- Kashiwara ----------
        e = self.beat("kashiwara")
        self.cap("Kashiwara: nghiệm luôn là số hữu tỉ âm")
        t1 = para("với đa thức f bất kỳ: tìm toán tử P và đa thức b sao cho", 30, INK, y=3.8, w=7.6)
        self.play(FadeIn(t1), run_time=0.7)
        t2 = fitw(X("{a|P · f^{s+1}} {eq|=} {b|b(s) · f^{s}}", 44, cols={"a": GOLD, "b": GOLD}), 7.4).move_to([0, 2.2, 0])
        self.play(FadeIn(t2), run_time=0.7)
        t3 = para("hàm b: đa thức bậc thấp nhất như vậy", 30, MINT, y=0.5, w=7.6)
        self.play(FadeIn(t3), run_time=0.7)
        t4 = fitw(T("mọi nghiệm của b là số hữu tỉ âm", 36, GOLD), 8.0).move_to([0, -1.4, 0])
        self.play(FadeIn(t4), run_time=0.5)
        show_box(self, stmt_box(t4, "Định lý Kashiwara"))
        self.play(FadeIn(fitw(T("nghiệm cho biết cực điểm của fˢ", 30, SOFT), 8.2).move_to([0, -3.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("∂x − x∂ = 1", GOLD), ("phương trình vi phân ∈ đại số Weyl", MINT), ("f = xᵏ: nghiệm −j/k", C2), ("tổng quát: nghiệm hữu tỉ âm", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.2) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[0], "Quan hệ Weyl"), 0.5)
        show_box(self, stmt_box(grp[3], "Kashiwara"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("f = x⁴", 44, GOLD, y=1.0, w=8.0), para("các nghiệm của hàm b là gì?", 38, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
