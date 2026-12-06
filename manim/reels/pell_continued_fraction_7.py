"""Reel pell-continued-fraction-7 (chương 4, bài 04_13 Archimedes và phương trình Pell).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching pell_continued_fraction_7.py PellContinuedFraction7
Các phép biến đổi: (x−y√7)(x+y√7)=1 -> x/y−√7 = 1/(y(x+y√7)); khai triển √7 = [2;1,1,1,4] bằng nghịch đảo + nhân liên hợp;
p²−7q² = (−1)^{n+1}·(mẫu số của bước thuật toán) ; (8+3√7)² = 127+48√7; chu kỳ liên phân số và độ lớn nghiệm.
Lời dẫn và mốc giây: vo_scripts_pell_continued_fraction_7.py.
"""
from math import isqrt
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_pell_continued_fraction_7 import BEATS


def cf_alg(d, n):
    a0 = isqrt(d); m, dd, a = 0, 1, a0
    A, D = [a0], [1]
    for _ in range(n):
        m = dd * a - m; dd = (d - m * m) // dd; a = (a0 + m) // dd
        A.append(a); D.append(dd)
    return A, D


def convergents(a):
    h0, h1, k0, k1 = 1, a[0], 0, 1
    res = [(h1, k1)]
    for x in a[1:]:
        h0, h1 = h1, x * h1 + h0; k0, k1 = k1, x * k1 + k0
        res.append((h1, k1))
    return res


def pell(d):
    a0 = isqrt(d); m, dd, a = 0, 1, a0; h0, h1, k0, k1 = 1, a0, 0, 1
    while h1 * h1 - d * k1 * k1 != 1:
        m = dd * a - m; dd = (d - m * m) // dd; a = (a0 + m) // dd
        h0, h1 = h1, a * h1 + h0; k0, k1 = k1, a * k1 + k0
    return h1, k1


def period(d):
    a0 = isqrt(d); m, dd, a = 0, 1, a0; n = 0
    while True:
        m = dd * a - m; dd = (d - m * m) // dd; a = (a0 + m) // dd; n += 1
        if a == 2 * a0:
            return n


A7, D7 = cf_alg(7, 12)
assert A7 == [2, 1, 1, 1, 4, 1, 1, 1, 4, 1, 1, 1, 4] and D7[:5] == [1, 3, 2, 3, 1]
CV7 = convergents(A7)
assert CV7[:4] == [(2, 1), (3, 1), (5, 2), (8, 3)] and CV7[7] == (127, 48)
assert [p * p - 7 * q * q for p, q in CV7[:4]] == [-3, 2, -3, 1]
assert all(p * p - 7 * q * q == (-1) ** (n + 1) * D7[n + 1] for n, (p, q) in enumerate(CV7[:12]))
assert [y for y in (1, 2, 3) if isqrt(7 * y * y + 1) ** 2 == 7 * y * y + 1] == [3]
assert (8 + 3 * 7 ** .5) ** 2 - (127 + 48 * 7 ** .5) < 1e-9 and 8 * 8 + 7 * 3 * 3 == 127 and 2 * 8 * 3 == 48
assert 127 ** 2 - 7 * 48 ** 2 == 1 and 2024 ** 2 - 7 * 765 ** 2 == 1 and (127 * 8 + 7 * 48 * 3, 127 * 3 + 48 * 8) == (2024, 765)
assert abs(8 / 3 - 7 ** .5 - 1 / (3 * (8 + 3 * 7 ** .5))) < 1e-12
assert pell(13) == (649, 180) and pell(61) == (1766319049, 226153980) and pell(3) == (2, 1)
assert [period(d) for d in (2, 3, 7, 13, 61)] == [1, 2, 4, 5, 11]
assert len(str(pell(61)[0])) == 10

S7 = 7 ** .5


def trow(cells, xs, y, size=38, cols=None):
    """một hàng bảng: mỗi ô là một X đặt giữa tại cột xs[i]."""
    cols = cols or [INK] * len(cells)
    g = VGroup(*[X("{a|%s}" % c, size, cols={"a": col}).move_to([x, y, 0]) for c, x, col in zip(cells, xs, cols)])
    return g


class PellContinuedFraction7(BeatScene):
    TITLE = "Pell: x² − 7y² = 1 và phân số liên tục"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Thử y = 1, 2, 3 …")
        H0 = X("{a|x^{2}} {m|−} {b|7y^{2}} {eq|=} {c|1}", 56, cols={"c": GOLD}).move_to([0, 4.6, 0])
        self.play(FadeIn(H0), run_time=0.7)
        rows = VGroup()
        for i, y in enumerate((1, 2, 3)):
            v = 7 * y * y + 1
            ok = isqrt(v) ** 2 == v
            r = X("{a|y = %d} {ar|→} {b|7·%d + 1 = %d} {q|%s}" % (y, y * y, v, ("= 8²  ✓" if ok else "không phải bình phương")), 36,
                  cols={"q": MINT if ok else RED, "b": INK}).move_to([0, 3.0 - 1.3 * i, 0])
            fitw(r, 8.2).move_to([0, 3.0 - 1.3 * i, 0])
            rows.add(r)
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.8)
            if ok:
                self.play(Create(hl_box(r["q"])), flash(r["q"].get_center(), MINT), run_time=0.6)
        sol = X("{a|(x, y)} {eq|=} {b|(8, 3)}", 60, cols={"b": GOLD}).move_to([0, -1.6, 0])
        self.play(FadeIn(sol), run_time=0.6)
        show_box(self, stmt_box(sol, "Nghiệm nhỏ nhất"))
        self.play(FadeIn(fitw(T("thử từng số: may mới thấy. Có cách có hệ thống không?", 28, SOFT), 8.2).move_to([0, -3.6, 0])), run_time=0.7)
        self.hold(e)
        self.clear_stage()

        # ---------- vì sao ----------
        e = self.beat("why")
        self.cap("Biến đổi: nghiệm Pell cho phân số rất gần √7")
        W1 = X("{a|x^{2} − 7y^{2}} {eq|=} {b|1}", 48).move_to([0, 4.7, 0])
        self.play(FadeIn(W1), run_time=0.6)
        W2 = X("{a|(x − y√7)(x + y√7)} {eq|=} {b|1}", 46).move_to([0, 3.2, 0])
        W1b = W1.copy(); self.add(W1b)
        self.play(FadeIn(step_tag("hiệu hai bình phương", 3.95, SOFT, 24)), run_time=0.3)
        morph(self, W1b, W2, hl=["a"], rt=1.3)
        W3 = X("{a|x − y√7} {eq|=} {b|1//x + y√7}", 46).move_to([0, 1.3, 0])
        W2b = W2.copy(); self.add(W2b)
        self.play(FadeIn(step_tag("chia hai vế cho x + y√7", 2.3, SOFT, 24)), run_time=0.3)
        morph(self, W2b, W3, hl=["a"], rt=1.3)
        W4 = X("{a|x//y} {m|−} {s|√7} {eq|=} {b|1//y(x + y√7)}", 46).move_to([0, -0.7, 0])
        W3b = W3.copy(); self.add(W3b)
        self.play(FadeIn(step_tag("chia hai vế cho y", 0.4, SOFT, 24)), run_time=0.3)
        morph(self, W3b, W4, hl=["a"], rt=1.3)
        show_box(self, stmt_box(W4, "Hệ quả"))
        ex = X("{a|(8, 3):} {b|8/3 − √7 ≈ 0,021}", 38, cols={"b": GOLD}).move_to([0, -3.0, 0])
        self.play(FadeIn(ex), run_time=0.6)
        self.play(FadeIn(T("vế phải rất bé: x/y xấp xỉ √7 rất tốt", 28, MINT).move_to([0, -4.1, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- khai triển ----------
        e = self.beat("cf")
        self.cap("Khai triển √7: nghịch đảo, nhân liên hợp, tách phần nguyên")
        steps = [
            ("{a|√7} {eq|=} {b|2} {p|+} {c|(√7 − 2)}", None, None),
            ("{a|1//√7 − 2} {eq|=} {b|(√7 + 2)//3} {eq2|=} {c|1} {p|+} {d|(√7 − 1)//3}", 1, "a₁ = 1"),
            ("{a|3//√7 − 1} {eq|=} {b|(√7 + 1)//2} {eq2|=} {c|1} {p|+} {d|(√7 − 1)//2}", 1, "a₂ = 1"),
            ("{a|2//√7 − 1} {eq|=} {b|(√7 + 1)//3} {eq2|=} {c|1} {p|+} {d|(√7 − 2)//3}", 1, "a₃ = 1"),
            ("{a|3//√7 − 2} {eq|=} {b|√7 + 2} {eq2|=} {c|4} {p|+} {d|(√7 − 2)}", 4, "a₄ = 4"),
        ]
        ys = [4.6, 3.1, 1.5, -0.1, -1.7]
        grp = VGroup()
        for (sp, a, lab), y in zip(steps, ys):
            r = X(sp, 36, cols={"c": GOLD}).move_to([0, y, 0])
            fitw(r, 8.3).move_to([0, y, 0])
            grp.add(r)
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.9)
            if lab:
                self.play(Create(hl_box(r["c"])), flash(r["c"].get_center(), GOLD, r_max=0.5), run_time=0.6)
            self.wait(0.3)
        self.play(FadeIn(step_tag("phần dư (√7 − 2) quay lại như bước đầu: dãy lặp", -2.9, RED, 26)), run_time=0.5)
        CF = X("{a|√7} {eq|=} {b|[2; 1, 1, 1, 4, 1, 1, 1, 4, …]}", 38, cols={"b": GOLD}).move_to([0, -4.3, 0])
        fitw(CF, 8.3).move_to([0, -4.3, 0])
        self.play(FadeIn(CF), run_time=0.7)
        self.hold(e)
        self.clear_stage()

        # ---------- bảng ----------
        e = self.beat("table")
        self.cap("Các phân số xấp xỉ: p = a·p' + p''")
        XS = [-3.0, -0.2, 2.9]
        hdr = trow(["aₙ", "pₙ/qₙ", "pₙ² − 7qₙ²"], XS, 4.7, 30, [SOFT] * 3)
        self.play(FadeIn(hdr), run_time=0.5)
        rows = VGroup()
        for n in range(4):
            p, q = CV7[n]
            val = p * p - 7 * q * q
            sgn = "+" if val > 0 else "−"
            r = trow([str(A7[n]), "%d/%d" % (p, q), "%d − %d = %s%d" % (p * p, 7 * q * q, sgn, abs(val))], XS, 3.5 - 1.2 * n, 38,
                     [INK, MINT if val == 1 else INK, GOLD if val == 1 else INK])
            rows.add(r)
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.8)
        rc = X("{a|8} {eq|=} {b|1·5 + 3}{c|,}   {d|3} {eq2|=} {f|1·2 + 1}", 36).move_to([0, -1.6, 0])
        self.play(FadeIn(step_tag("ví dụ truy hồi cho 8/3", -0.85, SOFT, 24)), FadeIn(rc), run_time=0.7)
        self.play(Create(hl_box(rows[3])), flash(rows[3].get_center(), GOLD, r_max=0.9), run_time=0.8)
        self.play(FadeIn(T("8² − 7·3² = 1: nghiệm!", 34, GOLD).move_to([0, -3.4, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- trục số ----------
        e = self.beat("zigzag")
        self.cap("Các phân số xấp xỉ nhảy hai bên √7")
        x0, x1 = 1.9, 3.1
        sx = 7.4 / (x1 - x0)
        X0 = -3.7
        px = lambda v: np.array([X0 + (v - x0) * sx, 1.5, 0])
        nl = Line(px(x0), px(x1), color=DIM, stroke_width=3)
        self.play(Create(nl), run_time=0.6)
        marks = VGroup(*[VGroup(Line(px(v) + 0.12 * DOWN, px(v) + 0.12 * UP, color=DIM, stroke_width=2),
                                T("%g" % v, 22, DIM).move_to(px(v) + 0.45 * DOWN)) for v in (2.0, 2.5, 3.0)])
        self.play(FadeIn(marks), run_time=0.5)
        sline = Line(px(S7) + 1.0 * DOWN, px(S7) + 2.2 * UP, color=GOLD, stroke_width=3)
        slab = T("√7 ≈ 2,6458", 26, GOLD).move_to(px(S7) + 2.7 * UP)
        self.play(Create(sline), FadeIn(slab), run_time=0.7)
        pts = [(2, 1), (3, 1), (5, 2), (8, 3)]
        cols = [C1, C3, C5, C7]
        prev = None
        info = VGroup()
        for i, (p, q) in enumerate(pts):
            v = p / q
            d = glow_dot(px(v), cols[i], radius=0.1, halo=0.3)
            lab = T("%d/%d" % (p, q) if q > 1 else "%d" % p, 28, cols[i]).move_to(px(v) + (1.0 * UP if i % 2 == 0 else 1.0 * DOWN) + (0.0 if i != 3 else 0.35) * RIGHT)
            if prev is None:
                self.play(FadeIn(d, scale=0.4), FadeIn(lab), run_time=0.7)
            else:
                arc = ArcBetweenPoints(prev, px(v), angle=-1.1 if i % 2 else 1.1)
                self.play(Create(arc.set_stroke(cols[i], 3, opacity=0.7)), FadeIn(d, scale=0.4), FadeIn(lab), run_time=0.9)
            self.play(flash(px(v), cols[i], r_max=0.5), run_time=0.4)
            err = abs(v - S7)
            info.add(X("{a|%d%s} {ar|:} {b|sai số %s}" % (p, ("/%d" % q if q > 1 else ""), ("%.3f" % err).replace(".", ",")), 28, cols={"a": cols[i]}))
            prev = px(v)
        info.arrange(DOWN, buff=0.3).move_to([0, -2.2, 0])
        self.play(LaggedStart(*[FadeIn(t, shift=0.1 * UP) for t in info], lag_ratio=0.3), run_time=1.4)
        self.play(FadeIn(T("sai số giảm nhanh, hai bên xen kẽ", 28, MINT).move_to([0, -4.3, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- quy luật ----------
        e = self.beat("pattern")
        self.cap("Quy luật: hiệu = ± mẫu số của thuật toán")
        XS = [-3.2, -0.5, 2.7]
        hdr = trow(["n", "pₙ² − 7qₙ²", "mẫu số bước n+1"], XS, 4.7, 28, [SOFT] * 3)
        self.play(FadeIn(hdr), run_time=0.5)
        for n in range(4):
            p, q = CV7[n]
            val = p * p - 7 * q * q
            r = trow([str(n), "%s%d" % ("−" if val < 0 else "+", abs(val)), str(D7[n + 1])], XS, 3.5 - 1.2 * n, 44, [INK, GOLD, MINT])
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.8)
            self.play(Create(hl_box(VGroup(r[1], r[2]), GOLD, 0.15)), run_time=0.4)
        P1 = X("{a|pₙ² − 7qₙ²} {eq|=} {b|(−1)^{n+1}} {x|·} {c|dₙ₊₁}", 44, cols={"b": RED, "c": MINT}).move_to([0, -1.7, 0])
        self.play(FadeIn(P1), run_time=0.7)
        show_box(self, stmt_box(P1, "Quy luật"))
        self.play(FadeIn(T("khi dₙ₊₁ = 1 và dấu +: được nghiệm", 30, GOLD).move_to([0, -3.6, 0])), run_time=0.6)
        self.play(FadeIn(T("(n = 3, cuối chu kỳ đầu tiên)", 24, DIM).move_to([0, -4.4, 0])), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- luỹ thừa ----------
        e = self.beat("power")
        self.cap("Từ nghiệm đầu tiên sinh ra mọi nghiệm")
        Q1 = X("{a|(8 + 3√7)^{2}} {eq|=} {b|64 + 48√7 + 63}", 44).move_to([0, 4.7, 0])
        self.play(FadeIn(Q1), run_time=0.7)
        Q2 = X("{a|(8 + 3√7)^{2}} {eq|=} {b|127 + 48√7}", 48, cols={"b": GOLD}).move_to([0, 3.1, 0])
        Q1b = Q1.copy(); self.add(Q1b)
        morph(self, Q1b, Q2, hl=["b"], rt=1.3)
        Q3 = X("{a|127^{2} − 7·48^{2}} {eq|=} {b|16129 − 16128} {eq2|=} {c|1}", 40, cols={"c": GOLD}).move_to([0, 1.5, 0])
        self.play(FadeIn(Q3), run_time=0.7)
        self.play(Create(hl_box(Q3["c"])), run_time=0.4)
        sols = VGroup()
        for i, (x, y) in enumerate(((8, 3), (127, 48), (2024, 765), (32257, 12192))):
            assert x * x - 7 * y * y == 1
            sols.add(X("{a|(8 + 3√7)^{%d}} {ar|→} {b|(%d, %d)}" % (i + 1, x, y), 38, cols={"b": spectral_n(i, 4)}))
        sols.arrange(DOWN, buff=0.45).move_to([0, -1.3, 0])
        self.play(LaggedStart(*[FadeIn(s, shift=0.15 * UP) for s in sols], lag_ratio=0.35), run_time=2.0)
        self.play(FadeIn(fitw(T("127/48 là phân số xấp xỉ thứ 7 của √7: cuối chu kỳ thứ hai", 26, SOFT), 8.2).move_to([0, -3.9, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- nghiệm lớn ----------
        e = self.beat("big")
        self.cap("Chu kỳ càng dài, nghiệm nhỏ nhất càng có thể lớn")
        XS = [-3.5, -2.1, 1.4]
        hdr = trow(["d", "chu kỳ", "nghiệm nhỏ nhất (x, y)"], XS, 4.7, 26, [SOFT] * 3)
        self.play(FadeIn(hdr), run_time=0.5)
        for i, d in enumerate((2, 3, 7, 13, 61)):
            x, y = pell(d)
            r = trow([str(d), str(period(d)), "(%d, %d)" % (x, y)], XS, 3.6 - 1.0 * i, 34, [INK, INK, GOLD if d == 61 else INK])
            fitw(r[2], 5.6).move_to([XS[2] if d != 61 else 1.1, 3.6 - 1.0 * i, 0])
            self.play(FadeIn(r, shift=0.15 * UP), run_time=0.7)
        bars = VGroup()
        for i, (d, col) in enumerate(((2, C2), (3, C3), (7, C4), (13, C5), (61, C7))):
            h = 0.2 + 0.13 * period(d)
            b = Rectangle(width=0.9, height=h, stroke_width=0, fill_color=col, fill_opacity=0.9).move_to([-3.2 + 1.6 * i, -4.3 + h / 2, 0])
            lab = T("d=%d" % d, 22, INK).next_to(b, DOWN, buff=0.1)
            bars.add(VGroup(b, lab))
        self.play(LaggedStart(*[GrowFromEdge(b[0], DOWN) for b in bars], lag_ratio=0.2), FadeIn(VGroup(*[b[1] for b in bars])), run_time=1.6)
        self.play(FadeIn(T("độ cao cột = độ dài chu kỳ", 24, DIM).move_to([0, -5.3, 0])), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("x² − dy² = 1 ⇒ x/y − √d rất bé", SOFT), ("√d có phân số liên tục tuần hoàn", MINT),
               ("cuối chu kỳ đầu: nghiệm nhỏ nhất (x₁, y₁)", GOLD), ("mọi nghiệm: (x₁ + y₁√d)ⁿ", GOLD)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.4, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[2], "Định lý"), 0.5)
        show_box(self, stmt_box(grp[3], "Định lý"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("√3 = [1; …]", 38, GOLD, y=-3.0), para("x² − 3y² = 1: (x, y) nhỏ nhất?", 32, INK, y=-4.2))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
