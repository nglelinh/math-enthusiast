"""Reel prime-gaps-factorial (chương 5, bài 05_02 Euclid và vô hạn số nguyên tố).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching prime_gaps_factorial.py PrimeGapsFactorial
Các phép biến đổi: n! + k = k·(n!/k + 1) với 2 ≤ k ≤ n  ->  n − 1 hợp số liên tiếp; 7!+k cụ thể; khoảng cách thật
giữa các số nguyên tố (kỷ lục 6, 8, 14); thay n! bằng tích các nguyên tố ≤ n (7# = 210).
Lời dẫn và mốc giây: vo_scripts_prime_gaps_factorial.py.
"""
from math import factorial, gcd
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_prime_gaps_factorial import BEATS


def isp(n):
    return n > 1 and all(n % i for i in range(2, int(n ** 0.5) + 1))


F7 = factorial(7)
assert F7 == 5040
RUN7 = [F7 + k for k in range(2, 8)]
assert RUN7 == [5042, 5043, 5044, 5045, 5046, 5047] and not any(isp(x) for x in RUN7)
assert all((F7 + k) == k * (F7 // k + 1) and F7 % k == 0 for k in range(2, 8))
assert [(F7 + k) // k for k in range(2, 8)] == [2521, 1681, 1261, 1009, 841, 721]
for n in range(2, 12):
    assert all(not isp(factorial(n) + k) for k in range(2, n + 1))
PR = [p for p in range(2, 140) if isp(p)]
GAPS = [(p, q - p) for p, q in zip(PR, PR[1:])]
REC, mx = [], 0
for p, g in GAPS:
    if g > mx:
        mx = g; REC.append((p, g))
assert REC == [(2, 1), (3, 2), (7, 4), (23, 6), (89, 8), (113, 14)]
assert all(not isp(x) for x in range(24, 29)) and isp(23) and isp(29)


def first_run(c):
    n = 2
    while not all(not isp(n + i) for i in range(c)):
        n += 1
    return n


assert first_run(6) == 90 and first_run(10) == 114
assert factorial(11) + 2 == 39916802
PRIM7 = 2 * 3 * 5 * 7
assert PRIM7 == 210 and all(gcd(PRIM7 + k, PRIM7) > 1 for k in range(2, 8)) and not any(isp(PRIM7 + k) for k in range(2, 8))
F5 = factorial(5)
assert [(F5 + k, k, (F5 + k) // k) for k in range(2, 6)] == [(122, 2, 61), (123, 3, 41), (124, 4, 31), (125, 5, 25)]

EQ1, EQ2, EQ3 = 1.4, 0.3, -0.8


def cell(n, prime):
    col = (n - 1) % 10
    row = (n - 1) // 10
    pos = np.array([-3.6 + 0.8 * col, 4.5 - 0.78 * row, 0])
    sq = RoundedRectangle(width=0.7, height=0.66, corner_radius=0.08, stroke_width=2,
                          stroke_color=MINT if prime else DIM, fill_color=MINT if prime else "#1a2038",
                          fill_opacity=0.28 if prime else 0.55).move_to(pos)
    t = T(str(n), 26, INK if prime else DIM).move_to(pos)
    return VGroup(sq, t)


class PrimeGapsFactorial(BeatScene):
    TITLE = "Khoảng trống giữa các số nguyên tố"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Hai số nguyên tố liền nhau cách xa bao nhiêu?")
        cells = VGroup(*[cell(n, isp(n)) for n in range(1, 61)])
        self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in cells], lag_ratio=0.02), run_time=1.6)
        for p in [x for x in PR if x <= 60]:
            self.play(cells[p - 1][0].animate.set_stroke(MINT, 4), run_time=0.07)
        run = VGroup(*[cells[n - 1] for n in range(24, 29)])
        self.play(Create(hl_box(run, GOLD, 0.12)), run_time=0.6)
        self.play(FadeIn(step_tag("24, 25, 26, 27, 28: năm hợp số liên tiếp", -0.4, GOLD, 26)), run_time=0.5)
        self.play(FadeIn(T("khoảng trống có thể dài tuỳ ý không?", 34, INK).move_to([0, -1.7, 0])), run_time=0.7)
        self.hold(e)
        self.clear_stage()

        # ---------- biến đổi chính ----------
        e = self.beat("factor")
        self.cap("Biến đổi: đặt k làm thừa số chung")
        A0 = X("{a|7!} {eq|=} {b|5040}", 44, cols={"b": GOLD}).move_to([0, 4.9, 0])
        self.play(FadeIn(A0), run_time=0.6)
        A1 = X("{a|7! + k} {rg|với k = 2, …, 7}", 40, cols={"a": GOLD}).move_to([0, 3.6, 0])
        self.play(TransformFromCopy(A0, A1), run_time=0.8)
        self.play(FadeIn(step_tag("vì k chia hết 7!", 2.8, SOFT, 24)), run_time=0.3)
        B1 = X("{a|7! + k} {eq|=} {k|k} {x|·} {p|(} {d|7!//k} {s|+} {o|1} {q|)}", 46).move_to([0, 1.7, 0])
        B1 = X("{a|7! + k} {eq|=} {k|k} {x|·} {r|(7!/k + 1)}", 48, cols={"r": GOLD}).move_to([0, 1.7, 0])
        A1b = A1.copy(); self.add(A1b)
        morph(self, A1b, B1, hl=["a"], src={"k": "a", "r": "a"}, rt=1.4)
        show_box(self, stmt_box(B1, "Biến đổi"))
        # ví dụ k = 3
        C0 = X("{a|5040 + 3} {eq|=} {b|3} {x|·} {c|(1680 + 1)}", 44).move_to([0, -0.9, 0])
        self.play(FadeIn(step_tag("ví dụ k = 3", -0.1, SOFT, 24)), FadeIn(C0), run_time=0.7)
        C1_ = X("{a|5043} {eq|=} {b|3} {x|·} {c|1681}", 50, cols={"c": GOLD}).move_to([0, -2.6, 0])
        C0b = C0.copy(); self.add(C0b)
        morph(self, C0b, C1_, hl=["a", "c"], rt=1.2)
        self.play(FadeIn(T("hai thừa số đều lớn hơn 1: hợp số", 28, RED).move_to([0, -4.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- sáu số ----------
        e = self.beat("row")
        self.cap("Sáu hợp số liên tiếp: 5042 … 5047")
        rows = VGroup()
        for i, k in enumerate(range(2, 8)):
            y = 4.4 - 1.05 * i
            r = X("{n|%d} {eq|=} {k|%d} {x|·} {q|%d}" % (F7 + k, k, (F7 + k) // k), 40, cols={"k": spectral_n(i, 6), "q": INK}).move_to([0, y, 0])
            rows.add(r)
            self.play(FadeIn(r, shift=0.2 * UP), flash(r["k"].get_center(), spectral_n(i, 6), r_max=0.5), run_time=0.7)
        line = Line([-4, -2.4, 0], [4, -2.4, 0], color=DIM, stroke_width=3)
        dots = VGroup(*[glow_dot([-3.0 + 1.2 * i, -2.4, 0], spectral_n(i, 6), radius=0.09, halo=0.3) for i in range(6)])
        labs = VGroup(*[T(str(F7 + 2 + i), 20, INK).move_to([-3.0 + 1.2 * i, -2.85, 0]) for i in range(6)])
        self.play(Create(line), LaggedStart(*[FadeIn(d, scale=0.4) for d in dots], lag_ratio=0.12), FadeIn(labs), run_time=1.2)
        self.play(FadeIn(T("không có số nguyên tố nào trong đoạn này", 30, GOLD).move_to([0, -4.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tổng quát ----------
        e = self.beat("general")
        self.cap("Với mọi n: n − 1 hợp số liên tiếp")
        G1 = X("{a|n! + 2}{c|,} {b|n! + 3}{c2|,} {d|…}{c3|,} {z|n! + n}", 42, cols={"a": C2, "b": C4, "z": C6}).move_to([0, 4.4, 0])
        self.play(FadeIn(G1), run_time=0.8)
        G2 = X("{k|k} {x|∣} {n|n! + k}", 46, cols={"k": GOLD}).move_to([0, 2.8, 0])
        self.play(FadeIn(G2), FadeIn(step_tag("k chia hết n! và chia hết k, nên chia hết tổng", 2.0, SOFT, 24)), run_time=0.7)
        G3 = X("{a|n! + k} {eq|=} {k} {x|·} {q|(…)}", 46)
        tabs = VGroup()
        for i, n in enumerate((5, 7, 10, 12)):
            tabs.add(X("{a|n = %d} {ar|→} {b|%d hợp số liên tiếp}" % (n, n - 1), 34, cols={"b": GOLD}))
        tabs.arrange(DOWN, buff=0.4).move_to([0, -0.5, 0])
        self.play(LaggedStart(*[FadeIn(t, shift=0.2 * UP) for t in tabs], lag_ratio=0.3), run_time=1.6)
        T1 = X("{a|n} {ar|→} {b|∞} {c|⇒} {d|khoảng trống dài tuỳ ý}", 38, cols={"d": GOLD}).move_to([0, -3.1, 0])
        self.play(FadeIn(T1), run_time=0.6)
        show_box(self, stmt_box(T1, "Hệ quả"))
        self.hold(e)
        self.clear_stage()

        # ---------- thực tế ----------
        e = self.beat("real")
        self.cap("Khoảng cách thật: từ mỗi số nguyên tố tới số kế tiếp")
        ax = Axes(x_range=[0, 140, 20], y_range=[0, 16, 4], x_length=7.6, y_length=7.0,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False,
                               "include_numbers": False}).move_to([0.2, 1.4, 0])
        nums = VGroup(*[T(str(v), 20, DIM).move_to(ax.c2p(v, 0) + 0.3 * DOWN) for v in range(0, 141, 20)],
                      *[T(str(v), 20, DIM).move_to(ax.c2p(0, v) + 0.35 * LEFT) for v in range(4, 17, 4)])
        self.play(Create(ax), FadeIn(nums), run_time=0.8)
        bars = VGroup()
        for p, g in GAPS:
            col = GOLD if (p, g) in REC else SOFT
            b = Rectangle(width=0.1, height=max(ax.c2p(0, g)[1] - ax.c2p(0, 0)[1], 0.02), stroke_width=0, fill_color=col, fill_opacity=0.9)
            b.move_to(ax.c2p(p, 0), aligned_edge=DOWN)
            bars.add(b)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.04), run_time=3.0)
        for p, g in REC[3:]:
            pt = ax.c2p(p, g)
            self.play(flash(pt, GOLD, r_max=0.6), FadeIn(T("%d → %d" % (p, g), 22, GOLD).move_to(pt + np.array([0.0, 0.45, 0]))), run_time=0.7)
        self.play(FadeIn(T("kỷ lục: 6 (sau 23), 8 (sau 89), 14 (sau 113)", 28, INK).move_to([0, -3.2, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- lãng phí ----------
        e = self.beat("waste")
        self.cap("Giai thừa chứng minh được, nhưng rất lãng phí")
        hdr = X("{a|số hợp liên tiếp} {b|giai thừa cho} {c|thực tế}", 28, cols={"a": SOFT, "b": RED, "c": MINT}).move_to([0, 4.5, 0])
        self.play(FadeIn(hdr), run_time=0.5)
        rws = VGroup()
        data = [(6, "7! + 2 = 5042", "từ 90"), (10, "11! + 2 ≈ 4·10⁷", "từ 114")]
        for i, (c, a, b) in enumerate(data):
            r = X("{a|%d} {b|%s} {c|%s}" % (c, a, b), 34, cols={"b": RED, "c": MINT}).move_to([0, 3.4 - 1.2 * i, 0])
            rws.add(r)
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.7)
        # thanh so sánh theo thang log
        import math
        base = np.array([-3.4, -0.4, 0])
        L = 6.8
        ranges = [(math.log10(90), math.log10(5042)), (math.log10(114), math.log10(39916802))]
        mxl = math.log10(39916802)
        for i, (a, b) in enumerate(ranges):
            y = base[1] - 1.4 * i
            self.add(Line([base[0], y, 0], [base[0] + L, y, 0], color="#2a3050", stroke_width=10))
            thin = Line([base[0], y, 0], [base[0] + L * a / mxl, y, 0], color=MINT, stroke_width=10)
            wide = Line([base[0] + L * a / mxl, y, 0], [base[0] + L * b / mxl, y, 0], color=RED, stroke_width=10)
            self.play(Create(thin), run_time=0.5)
            self.play(Create(wide), run_time=0.8)
        self.play(FadeIn(T("thang lôgarit", 20, DIM).move_to([0, -3.4, 0])), run_time=0.4)
        W1 = X("{a|giai thừa:} {b|đủ để chứng minh tồn tại}", 32, cols={"b": GOLD}).move_to([0, -4.4, 0])
        self.play(FadeIn(W1), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tích các số nguyên tố ----------
        e = self.beat("primorial")
        self.cap("Tiết kiệm hơn: thay n! bằng tích các số nguyên tố ≤ n")
        P1 = X("{a|7#} {eq|=} {b|2·3·5·7} {eq2|=} {c|210}", 44, cols={"c": GOLD}).move_to([0, 4.5, 0])
        self.play(FadeIn(P1), run_time=0.7)
        P2 = X("{a|210 + k}{c|,} {b|k = 2, …, 7}", 40).move_to([0, 3.3, 0])
        self.play(FadeIn(P2), run_time=0.5)
        rows2 = VGroup()
        for i, k in enumerate(range(2, 8)):
            g = gcd(PRIM7 + k, PRIM7)
            pf = [p for p in (2, 3, 5, 7) if (PRIM7 + k) % p == 0 and k % p == 0][0]
            r = X("{n|%d} {eq|=} {p|%d} {x|·} {q|%d}" % (PRIM7 + k, pf, (PRIM7 + k) // pf), 38, cols={"p": spectral_n(i, 6)}).move_to([0, 2.0 - 0.95 * i, 0])
            rows2.add(r)
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.55)
        self.play(FadeIn(step_tag("mỗi số chia hết cho một nguyên tố ≤ 7", -3.9, SOFT, 26)), run_time=0.5)
        Q1 = X("{a|212 … 217} {ar|:} {b|6 hợp số liên tiếp}", 38, cols={"b": GOLD}).move_to([0, -4.8, 0])
        self.play(FadeIn(Q1), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- Bertrand ----------
        e = self.beat("bertrand")
        self.cap("Nhưng khoảng trống không thể lớn quá nhanh")
        B1_ = X("{a|n} {lt|<} {b|p} {lt2|<} {c|2n}", 56, cols={"b": GOLD}).move_to([0, 4.2, 0])
        self.play(FadeIn(B1_), run_time=0.6)
        show_box(self, stmt_box(B1_, "Định lý Bertrand"))
        ex = VGroup(*[X("{a|n = %d} {ar|→} {b|p = %d}" % (n, p), 34, cols={"b": GOLD}) for n, p in ((10, 11), (20, 23), (50, 53), (100, 101))])
        for n_, p_ in ((10, 11), (20, 23), (50, 53), (100, 101)):
            assert isp(p_) and n_ < p_ < 2 * n_
        ex.arrange(DOWN, buff=0.35).move_to([0, 1.0, 0])
        self.play(LaggedStart(*[FadeIn(r, shift=0.15 * UP) for r in ex], lag_ratio=0.3), run_time=1.6)
        B2 = X("{a|khoảng cách trung bình} {ap|≈} {b|ln n}", 38, cols={"b": GOLD}).move_to([0, -1.8, 0])
        self.play(FadeIn(B2), run_time=0.6)
        B3 = X("{a|khoảng cách 2 (số nguyên tố sinh đôi):} {b|vô hạn lần?}", 30, cols={"b": RED}).move_to([0, -3.4, 0])
        fitw(B3, 8.2).move_to([0, -3.4, 0])
        self.play(FadeIn(B3), FadeIn(T("bài toán mở", 24, DIM).move_to([0, -4.2, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("n! + k = k·(n!/k + 1), 2 ≤ k ≤ n", GOLD), ("⇒ n − 1 hợp số liên tiếp", SOFT),
               ("khoảng trống giữa các nguyên tố lớn tuỳ ý", MINT), ("chỉ chứng minh tồn tại, rất lãng phí", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.8) for s, c in rws]).arrange(DOWN, buff=0.7).move_to([0, 1.8, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[0], "Biến đổi"), 0.5)
        show_box(self, stmt_box(grp[2], "Hệ quả"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("5! + 2, 5! + 3, 5! + 4, 5! + 5", 36, GOLD, y=-3.0), para("phân tích từng số thành tích", 30, INK, y=-4.2))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
