"""Reel quicksort-average-comparisons (chương 9, bài 09_05 Knuth).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching quicksort_average.py QuicksortAverage
C_n = (n−1) + (2/n) Σ_{k<n} C_k  ->  nC_n = (n+1)C_{n−1} + 2(n−1)  ->  D_n = C_n/(n+1),
D_n − D_{n−1} = 4/(n+1) − 2/n  ->  C_n = 2(n+1)H_n − 4n.   Lời dẫn: vo_scripts_quicksort_average.py.
"""
from fractions import Fraction as Fr
from math import log
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_quicksort_average import BEATS

# ---- kiểm chứng ----
C = [Fr(0), Fr(0)]
for n in range(2, 60):
    C.append((n - 1) + Fr(2, n) * sum(C[:n]))
H = lambda n: sum(Fr(1, k) for k in range(1, n + 1))
assert C[2] == 1 and C[3] == Fr(8, 3) and C[4] == Fr(29, 6) and C[5] == Fr(37, 5) and C[6] == Fr(103, 10)
assert all(C[n] == 2 * (n + 1) * H(n) - 4 * n for n in range(1, 60))
assert all(n * C[n] == (n + 1) * C[n - 1] + 2 * (n - 1) for n in range(2, 60))
D = lambda n: C[n] / (n + 1)
assert all(D(n) - D(n - 1) == Fr(4, n + 1) - Fr(2, n) for n in range(2, 60))
assert all(Fr(2 * (n - 1), n * (n + 1)) == Fr(4, n + 1) - Fr(2, n) for n in range(2, 60))
assert all(D(n) == 2 * H(n) + Fr(4, n + 1) - 4 for n in range(1, 60))
assert 2 * 5 * H(4) - 16 == Fr(29, 6) and H(4) == Fr(25, 12) and H(5) == Fr(137, 60)
assert 2 * 6 * H(5) - 20 == Fr(37, 5) == Fr(74, 10)

def qs_count(a):
    a = list(a)
    stack = [a]
    cnt = 0
    while stack:
        s = stack.pop()
        if len(s) < 2:
            continue
        p = s[0]
        cnt += len(s) - 1
        stack.append([x for x in s[1:] if x < p])
        stack.append([x for x in s[1:] if x > p])
    return cnt

rng = np.random.default_rng(99)
SIM = {}
for n, tr in ((10, 4000), (100, 2000), (1000, 300)):
    SIM[n] = float(np.mean([qs_count(rng.permutation(n)) for _ in range(tr)]))
EXACT = {n: float(2 * (n + 1) * sum(1.0 / k for k in range(1, n + 1)) - 4 * n) for n in (10, 100, 1000)}
for n in SIM:
    assert abs(SIM[n] / EXACT[n] - 1) < 0.02, (n, SIM[n], EXACT[n])
RATIO = {n: EXACT[n] / (n * np.log2(n)) for n in (10, 100, 1000)}
assert RATIO[1000] < 1.386 * 1.0 + 0.0 or RATIO[1000] < 1.3
# lần chạy trình diễn
PERM = [int(x) for x in np.random.default_rng(5).permutation(10) + 1]
DEMO_TOTAL = qs_count(PERM)

def vn(v, d=1):
    return ("%.*f" % (d, v)).replace(".", ",")


class QuicksortAverage(BeatScene):
    TITLE = "Quicksort: số phép so sánh trung bình"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Mỗi lần chia đoạn n phần tử: n − 1 phép so sánh")
        X0, ST = -3.4, 0.76
        pos = lambda i: X0 + ST * i
        bars = {}
        for i, v in enumerate(PERM):
            r = Rectangle(width=0.58, height=0.32 * v, stroke_width=0, fill_color=SOFT, fill_opacity=0.7)
            r.move_to([pos(i), 0.6 + 0.16 * v, 0])
            t = T(str(v), 22, INK).move_to([pos(i), 0.15, 0])
            bars[v] = VGroup(r, t)
        self.play(LaggedStart(*[FadeIn(b, shift=0.2 * UP) for b in bars.values()], lag_ratio=0.1), run_time=1.2)
        cnt = {"n": 0}
        cl = T("số phép so sánh: 0", 34, GOLD).move_to([0, 4.3, 0])
        self.play(FadeIn(cl), run_time=0.4)
        arr = list(PERM)
        order = []
        stk = [(0, len(arr) - 1)]
        def run(lo, hi):
            if hi <= lo:
                return
            seg = arr[lo:hi + 1]
            p = seg[0]
            left = [x for x in seg[1:] if x < p]
            right = [x for x in seg[1:] if x > p]
            order.append((lo, hi, p, left, right))
            new = left + [p] + right
            arr[lo:hi + 1] = new
            run(lo, lo + len(left) - 1)
            run(lo + len(left) + 1, hi)
        run(0, len(arr) - 1)
        arr0 = list(PERM)
        cur = list(PERM)
        for k, (lo, hi, p, left, right) in enumerate(order):
            seg = cur[lo:hi + 1]
            self.play(*[bars[x][0].animate.set_fill(GOLD if x == p else (C2 if x in left else C5), 0.85) for x in seg], run_time=0.5)
            cnt["n"] += len(seg) - 1
            nl = T("số phép so sánh: %d" % cnt["n"], 34, GOLD).move_to([0, 4.3, 0])
            new = left + [p] + right
            mv = []
            for idx, x in enumerate(new):
                mv.append(bars[x].animate.set_x(pos(lo + idx)))
            self.play(*mv, Transform(cl, nl), run_time=0.9)
            cur[lo:hi + 1] = new
            if not left and not right:
                pass
            if len(left) <= 1:
                for x in left:
                    self.play(bars[x][0].animate.set_fill(MINT, 0.8), run_time=0.1)
            if len(right) <= 1:
                for x in right:
                    self.play(bars[x][0].animate.set_fill(MINT, 0.8), run_time=0.1)
            self.play(bars[p][0].animate.set_fill(MINT, 0.8), run_time=0.2)
        assert cnt["n"] == DEMO_TOTAL and cur == sorted(PERM)
        self.play(FadeIn(fitw(T("tổng cộng %d phép so sánh với chốt này" % DEMO_TOTAL, 30, MINT), 8.2).move_to([0, -1.4, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("trung bình trên mọi thứ tự thì sao?", 34, GOLD), 8.2).move_to([0, -2.8, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- truy hồi ----------
        e = self.beat("recurrence")
        self.cap("Chốt ở thứ hạng k với xác suất 1/n")
        R0 = X("{a|Cₙ} {eq|=} {b|(n − 1)} {p|+} {c|(1/n) Σₖ (Cₖ + Cₙ₋₁₋ₖ)}", 40, cols={"b": C2, "c": C4}).move_to([0, 4.3, 0])
        fitw(R0, 8.4).move_to([0, 4.3, 0])
        self.play(FadeIn(R0), run_time=1.0)
        pic = VGroup()
        # minh hoạ chốt chia mảng
        bar = Rectangle(width=7.0, height=0.5, stroke_color=SOFT, stroke_width=2, fill_color=SOFT, fill_opacity=0.1).move_to([0, 2.4, 0])
        sp_ = Rectangle(width=0.5, height=0.5, stroke_width=0, fill_color=GOLD, fill_opacity=0.8).move_to([-1.2, 2.4, 0])
        lh = Rectangle(width=3.0, height=0.5, stroke_width=0, fill_color=C2, fill_opacity=0.5).move_to([-3.5 + 1.5, 2.4, 0]).align_to(bar, LEFT)
        rh = Rectangle(width=7.0 - 3.0 - 0.5, height=0.5, stroke_width=0, fill_color=C5, fill_opacity=0.5).align_to(bar, RIGHT).move_to([0, 2.4, 0]).align_to(bar, RIGHT)
        sp_.move_to([lh.get_right()[0] + 0.25, 2.4, 0])
        self.play(FadeIn(bar), FadeIn(lh), FadeIn(sp_), FadeIn(rh), run_time=0.8)
        self.play(FadeIn(T("k phần tử", 24, C2).move_to([lh.get_center()[0], 1.8, 0])), FadeIn(T("chốt", 24, GOLD).move_to([sp_.get_center()[0], 3.0, 0])), FadeIn(T("n − 1 − k phần tử", 24, C5).move_to([rh.get_center()[0], 1.8, 0])), run_time=0.7)
        R1 = X("{a|Cₙ} {eq|=} {b|(n − 1)} {p|+} {c|(2/n) Σₖ Cₖ}", 52, cols={"c": GOLD}).move_to([0, -0.2, 0])
        R0b = R0.copy(); self.add(R0b)
        self.play(FadeIn(step_tag("hai tổng giống hệt nhau (k ↔ n − 1 − k)", 0.9, SOFT, 26)), run_time=0.3)
        morph(self, R0b, R1, hl=["c"], rt=1.4)
        show_box(self, stmt_box(R1, "Truy hồi"))
        self.play(FadeIn(fitw(T("C₀ = C₁ = 0", 30, SOFT), 8.0).move_to([0, -2.4, 0])), run_time=0.5)
        self.play(FadeIn(fitw(T("cần công thức đóng cho Cₙ", 30, MINT), 8.0).move_to([0, -3.4, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- giá trị nhỏ ----------
        e = self.beat("small")
        self.cap("Thử tay các giá trị nhỏ")
        S2 = X("{a|C₂} {eq|=} {b|1 + (2/2)(0 + 0)} {eq2|=} {c|1}", 44, cols={"c": GOLD}).move_to([0, 4.2, 0])
        S3 = X("{a|C₃} {eq|=} {b|2 + (2/3)(0 + 0 + 1)} {eq2|=} {c|8//3}", 44, cols={"c": GOLD}).move_to([0, 2.7, 0])
        S4 = X("{a|C₄} {eq|=} {b|3 + (2/4)(0 + 0 + 1 + 8/3)} {eq2|=} {c|29//6}", 40, cols={"c": GOLD}).move_to([0, 0.9, 0])
        fitw(S4, 8.4).move_to([0, 0.9, 0])
        for s in (S2, S3, S4):
            self.play(FadeIn(s, shift=0.15 * UP), run_time=0.9)
        self.play(FadeIn(fitw(T("1,  2,667,  4,833, …", 36, GOLD), 8.0).move_to([0, -1.4, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("mỗi giá trị cần cả dãy giá trị trước", 30, SOFT), 8.0).move_to([0, -2.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("⇒ cần công thức đóng", 34, MINT), 8.0).move_to([0, -3.8, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- mẹo ----------
        e = self.beat("trick")
        self.cap("Nhân với n, rồi trừ hai đẳng thức liên tiếp")
        T0 = X("{a|nCₙ} {eq|=} {b|n(n − 1)} {p|+} {c|2 Σ_{k<n} Cₖ}", 44, cols={"c": C2}).move_to([0, 4.7, 0])
        self.play(FadeIn(T0), run_time=0.8)
        T1 = X("{a|(n − 1)Cₙ₋₁} {eq|=} {b|(n − 1)(n − 2)} {p|+} {c|2 Σ_{k<n−1} Cₖ}", 38, cols={"c": C4}).move_to([0, 3.5, 0])
        fitw(T1, 8.4).move_to([0, 3.5, 0])
        self.play(FadeIn(step_tag("viết lại cho n − 1", 4.2, SOFT, 24)), FadeIn(T1), run_time=0.9)
        T2 = X("{a|nCₙ − (n − 1)Cₙ₋₁} {eq|=} {b|2(n − 1)} {p|+} {c|2Cₙ₋₁}", 40, cols={"b": GOLD, "c": GOLD}).move_to([0, 1.5, 0])
        fitw(T2, 8.4).move_to([0, 1.5, 0])
        T0b = T0.copy(); self.add(T0b)
        self.play(FadeIn(step_tag("trừ vế theo vế: tổng gần như triệt tiêu", 2.5, SOFT, 26)), run_time=0.3)
        morph(self, T0b, T2, hl=["c"], rt=1.5)
        T3 = X("{a|nCₙ} {eq|=} {b|(n + 1)Cₙ₋₁} {p|+} {c|2(n − 1)}", 52, cols={"b": MINT, "c": GOLD}).move_to([0, -1.2, 0])
        T2b = T2.copy(); self.add(T2b)
        self.play(FadeIn(step_tag("chuyển vế và gộp: (n − 1)Cₙ₋₁ + 2Cₙ₋₁ = (n + 1)Cₙ₋₁", 0.2, SOFT, 24)), run_time=0.3)
        morph(self, T2b, T3, hl=["b"], rt=1.4)
        show_box(self, stmt_box(T3, "Hệ thức gọn"))
        self.play(FadeIn(fitw(T("không còn dấu tổng", 30, MINT), 8.0).move_to([0, -3.2, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- chia ----------
        e = self.beat("divide")
        self.cap("Chia cho n(n + 1): hiệu liên tiếp")
        V0 = X("{a|Cₙ//n + 1} {eq|=} {b|Cₙ₋₁//n} {p|+} {c|2(n − 1)//n(n + 1)}", 44, cols={"c": GOLD}).move_to([0, 4.2, 0])
        fitw(V0, 8.4).move_to([0, 4.2, 0])
        self.play(FadeIn(V0), run_time=1.0)
        V1 = X("{a|Dₙ} {eq|=} {b|Dₙ₋₁} {p|+} {c|2(n − 1)//n(n + 1)}", 48, cols={"c": GOLD}).move_to([0, 1.8, 0])
        V0b = V0.copy(); self.add(V0b)
        self.play(FadeIn(step_tag("đặt Dₙ = Cₙ / (n + 1)", 3.15, SOFT, 26)), run_time=0.3)
        morph(self, V0b, V1, hl=["a", "b"], rt=1.4)
        V2 = X("{a|Dₙ − Dₙ₋₁} {eq|=} {b|4//n + 1} {m|−} {c|2//n}", 50, cols={"b": GOLD, "c": RED}).move_to([0, -1.0, 0])
        V1b = V1.copy(); self.add(V1b)
        self.play(FadeIn(step_tag("tách phân thức đơn giản", 0.6, SOFT, 26)), run_time=0.3)
        morph(self, V1b, V2, hl=["b", "c"], rt=1.4)
        show_box(self, stmt_box(V2, "Hiệu liên tiếp"))
        self.play(FadeIn(fitw(T("kiểm tra: n = 3: 2·2/(3·4) = 1/3 = 4/4 − 2/3", 28, DIM), 8.2).move_to([0, -3.2, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- cộng dồn ----------
        e = self.beat("telescope")
        self.cap("Cộng dồn từ k = 2 đến n")
        W0 = X("{a|Dₙ} {eq|=} {b|Σ_{k=2..n} (4/(k + 1) − 2/k)}", 44, cols={"b": C2}).move_to([0, 4.5, 0])
        self.play(FadeIn(W0), run_time=0.9)
        W1 = X("{a|Dₙ} {eq|=} {b|4(Hₙ₊₁ − 3/2)} {m|−} {c|2(Hₙ − 1)}", 46, cols={"b": C4, "c": C5}).move_to([0, 2.7, 0])
        W0b = W0.copy(); self.add(W0b)
        self.play(FadeIn(step_tag("Σ 1/(k+1) = Hₙ₊₁ − 1 − 1/2,  Σ 1/k = Hₙ − 1", 3.6, SOFT, 24)), run_time=0.3)
        morph(self, W0b, W1, hl=["b", "c"], rt=1.4)
        W2 = X("{a|Dₙ} {eq|=} {b|2Hₙ} {p|+} {c|4/(n + 1)} {m|−} {d|4}", 50, cols={"b": GOLD, "c": SOFT}).move_to([0, 0.3, 0])
        W1b = W1.copy(); self.add(W1b)
        self.play(FadeIn(step_tag("Hₙ₊₁ = Hₙ + 1/(n + 1), gọn lại", 1.5, SOFT, 26)), run_time=0.3)
        morph(self, W1b, W2, hl=["b"], rt=1.4)
        W3 = X("{a|Cₙ} {eq|=} {b|2(n + 1)Hₙ} {m|−} {c|4n}", 62, cols={"b": GOLD, "c": GOLD}).move_to([0, -2.4, 0])
        W2b = W2.copy(); self.add(W2b)
        self.play(FadeIn(step_tag("nhân với n + 1", -1.2, SOFT, 26)), run_time=0.3)
        morph(self, W2b, W3, hl=["b", "c"], rt=1.4)
        show_box(self, stmt_box(W3, "Công thức Knuth"))
        self.hold(e)
        self.clear_stage()

        # ---------- kiểm tra ----------
        e = self.beat("check")
        self.cap("Kiểm tra bằng tay và bằng mô phỏng")
        K1 = X("{a|C₄} {eq|=} {b|2·5·25//12} {m|−} {c|16} {eq2|=} {d|125//6} {m2|−} {f|16} {eq3|=} {g|29//6}", 36, cols={"g": GOLD}).move_to([0, 4.4, 0])
        fitw(K1, 8.4).move_to([0, 4.4, 0])
        self.play(FadeIn(K1), run_time=1.0)
        self.play(Create(hl_box(K1["g"])), run_time=0.4)
        self.play(FadeIn(fitw(T("khớp với giá trị tính tay 29/6", 30, MINT), 8.0).move_to([0, 3.0, 0])), run_time=0.5)
        XS = [-3.0, -0.5, 2.6]
        def trow(cells, y, cols, size=30):
            return VGroup(*[fitw(T(c, size, col), 2.4).move_to([x, y, 0]) for c, x, col in zip(cells, XS, cols)])
        hdr = trow(["n", "công thức", "mô phỏng"], 1.6, [SOFT, GOLD, MINT], 26)
        self.play(FadeIn(hdr), run_time=0.4)
        for i, (n, tr) in enumerate(((10, 4000), (100, 2000), (1000, 300))):
            r = trow([str(n), vn(EXACT[n], 1), vn(SIM[n], 1)], 0.5 - 1.0 * i, [INK, GOLD, MINT], 34)
            self.play(FadeIn(r, shift=0.1 * UP), run_time=0.8)
        self.play(FadeIn(fitw(T("mô phỏng: 4000, 2000 và 300 hoán vị ngẫu nhiên", 26, DIM), 8.2).move_to([0, -2.6, 0])), run_time=0.5)
        self.play(FadeIn(fitw(T("sai khác dưới 2%", 30, MINT), 8.2).move_to([0, -3.6, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tiệm cận ----------
        e = self.beat("asymptotic")
        self.cap("Tiệm cận: Cₙ ≈ 2n ln n")
        A0 = X("{a|Hₙ} {eq|≈} {b|ln n}", 54, cols={"b": C2}).move_to([0, 4.4, 0])
        self.play(FadeIn(A0), run_time=0.6)
        A1 = X("{a|Cₙ} {eq|≈} {b|2n ln n} {eq2|≈} {c|1,39 n log₂ n}", 44, cols={"b": C4, "c": GOLD}); fitw(A1, 8.0).move_to([0, 2.4, 0])
        A0b = A0.copy(); self.add(A0b)
        self.play(FadeIn(step_tag("2 ln n = 2 ln 2 · log₂ n ≈ 1,386 log₂ n", 3.5, SOFT, 24)), run_time=0.3)
        morph(self, A0b, A1, hl=["b", "c"], rt=1.4)
        show_box(self, stmt_box(A1, "Gần tối ưu"))
        XS2 = [-3.0, -0.4, 2.7]
        def trow2(cells, y, cols, size=30):
            return VGroup(*[fitw(T(c, size, col), 2.6).move_to([x, y, 0]) for c, x, col in zip(cells, XS2, cols)])
        hdr = trow2(["n", "Cₙ", "Cₙ / (n log₂ n)"], 0.1, [SOFT, GOLD, MINT], 24)
        self.play(FadeIn(hdr), run_time=0.4)
        for i, n in enumerate((10, 100, 1000)):
            r = trow2([str(n), vn(EXACT[n], 1), vn(RATIO[n], 2)], -0.9 - 0.9 * i, [INK, GOLD, MINT], 32)
            self.play(FadeIn(r, shift=0.1 * UP), run_time=0.8)
        self.play(FadeIn(fitw(T("hơn tối ưu lý thuyết (log₂ n!) khoảng 39%", 28, SOFT), 8.2).move_to([0, -4.2, 0])), run_time=0.5)
        self.play(FadeIn(fitw(T("trường hợp xấu nhất vẫn là n²: vì thế chốt ngẫu nhiên", 26, RED), 8.2).move_to([0, -5.1, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("Cₙ = (n − 1) + (2/n) Σ Cₖ", SOFT), ("nCₙ = (n + 1)Cₙ₋₁ + 2(n − 1)", GOLD),
               ("Dₙ − Dₙ₋₁ = 4/(n + 1) − 2/n", MINT), ("Cₙ = 2(n + 1)Hₙ − 4n", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.4, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Triệt tiêu tổng"), 0.5)
        show_box(self, stmt_box(grp[3], "Kết quả"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("C₅ = 2 · 6 · H₅ − 20, H₅ = 137/60", 34, GOLD, y=-3.0), para("C₅ = ?", 36, INK, y=-4.2))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
