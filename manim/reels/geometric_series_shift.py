"""Reel geometric-series-shift (chương 4, bài 04_02 Vô hạn).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching geometric_series_shift.py GeometricSeriesShift
Các phép biến đổi: Sₙ = 1 + r + … + rⁿ, rSₙ dịch một ô, trừ: Sₙ − rSₙ = 1 − rⁿ⁺¹ → Sₙ = (1 − rⁿ⁺¹)/(1 − r)
→ |r| < 1: S = 1/(1 − r); bẫy r = 2 (S = −1); 1 + 2 + … + 512 = 2¹⁰ − 1; 0,999… = 1; Zeno;
chuỗi điều hoà phân kỳ (gom nhóm); 1/n² < 1/(n−1) − 1/n → tổng ≤ 2, = π²/6.
Lời dẫn và mốc giây: vo_scripts_geometric_series_shift.py.
"""
from me_kit import *
from vo_scripts_geometric_series_shift import BEATS


def partial(r, n):
    return sum(r ** k for k in range(n + 1))


assert abs(partial(0.5, 60) - 2) < 1e-12 and abs(partial(-0.5, 60) - 2 / 3) < 1e-12 and abs(partial(0.9, 400) - 10) < 1e-9
assert sum(2 ** k for k in range(10)) == 1023 == 2 ** 10 - 1
assert all(abs(partial(0.7, n) - (1 - 0.7 ** (n + 1)) / 0.3) < 1e-12 for n in range(20))
H = np.cumsum(1 / np.arange(1, 5001))
assert 1 / 3 + 1 / 4 > 0.5 and sum(1 / k for k in range(5, 9)) > 0.5
B = np.cumsum(1 / np.arange(1, 20001) ** 2)
assert B[-1] < 2 and abs(B[-1] - np.pi ** 2 / 6) < 1e-4
assert abs(sum(12 / 100 ** k for k in range(1, 30)) - 4 / 33) < 1e-15

EQ1, EQ2, EQ3, TAG_Y = -2.8, -4.0, -5.2, -6.4


class GeometricSeriesShift(BeatScene):
    TITLE = "Chuỗi cấp số nhân: dịch một ô rồi trừ"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Tô một nửa, rồi một nửa phần còn lại, mãi mãi")
        side = 4.6
        c0 = np.array([0, 2.9, 0])
        sq = Square(side, stroke_color=INK, stroke_width=2.5).move_to(c0)
        self.play(Create(sq), run_time=0.7)
        x0, y0 = c0[0] - side / 2, c0[1] - side / 2
        w, h = side, side
        pieces = VGroup()
        labs = VGroup()
        total = 0.0
        sums = None
        for k in range(1, 11):
            if k % 2:
                rect = Rectangle(width=w / 2, height=h, stroke_width=1.5, stroke_color=BLACK, fill_color=spectral(k / 11), fill_opacity=0.85)
                rect.move_to([x0 + w / 4, y0 + h / 2, 0])
                x0 += w / 2
                w /= 2
            else:
                rect = Rectangle(width=w, height=h / 2, stroke_width=1.5, stroke_color=BLACK, fill_color=spectral(k / 11), fill_opacity=0.85)
                rect.move_to([x0 + w / 2, y0 + h / 4, 0])
                y0 += h / 2
                h /= 2
            pieces.add(rect)
            total += 0.5 ** k
            anims = [FadeIn(rect, scale=0.9)]
            if k <= 5:
                lb = T("1/%d" % 2 ** k, max(14, 34 - 4 * k), BLACK).move_to(rect)
                labs.add(lb)
                anims.append(FadeIn(lb))
            ns = T(("tổng = %.6f" % total).replace(".", ","), 32, GOLD).move_to([0, -0.2, 0])
            anims.append(FadeIn(ns) if sums is None else ReplacementTransform(sums, ns))
            sums = ns
            self.play(*anims, run_time=0.9 if k < 6 else 0.45)
        H1 = X("{a|1/2} {p|+} {b|1/4} {p2|+} {c|1/8} {p3|+ …} {eq|=} {z|1}", 50, cols={"z": GOLD}).move_to([0, EQ1, 0])
        self.play(FadeIn(H1), flash(pieces[-1].get_center(), GOLD), run_time=0.8)
        self.play(Create(hl_box(H1["z"])), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- dịch một ô ----------
        e = self.beat("shift")
        self.cap("Biến đổi 1: nhân với r, mọi số hạng dịch một ô")
        colx = [-1.9 + 1.0 * i for i in range(6)]
        terms1 = ["1", "r", "r²", "r³", "…", "rⁿ"]
        terms2 = ["r", "r²", "r³", "…", "rⁿ", "rⁿ⁺¹"]
        y1, y2 = 3.6, 2.4
        L1 = T("Sₙ =", 40, INK).move_to([-3.5, y1, 0])
        row1 = VGroup(*[T(s, 34, GOLD if i == 0 else INK).move_to([colx[i], y1, 0]) for i, s in enumerate(terms1)])
        plus1 = VGroup(*[T("+", 28, DIM).move_to([(colx[i] + colx[i + 1]) / 2, y1, 0]) for i in range(5)])
        self.play(FadeIn(L1), LaggedStart(*[FadeIn(m) for m in row1], lag_ratio=0.15), FadeIn(plus1), run_time=1.4)
        L2 = T("rSₙ =", 40, INK).move_to([-3.5, y2, 0])
        row2 = VGroup(*[T(s, 34, C5 if i == 5 else INK).move_to([colx[i], y1, 0]) for i, s in enumerate(terms2)])
        plus2 = VGroup(*[T("+", 28, DIM).move_to([(colx[i] + colx[i + 1]) / 2, y2, 0]) for i in range(5)])
        self.play(TransformFromCopy(L1, L2), *[TransformFromCopy(row1[i], row2[i]) for i in range(6)], run_time=1.0)
        # dịch sang phải một ô và xuống dòng
        self.play(*[row2[i].animate.move_to([colx[i] + 1.0, y2, 0]) for i in range(6)], run_time=1.4)
        plus2 = VGroup(*[T("+", 28, DIM).move_to([(colx[i] + colx[i + 1]) / 2 + 1.0, y2, 0]) for i in range(5)])
        self.play(FadeIn(plus2), run_time=0.4)
        arrows = VGroup(*[Arrow(row1[i].get_bottom(), row2[i - 1].get_top(), buff=0.08, color=DIM, stroke_width=2) for i in range(1, 6)])
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.1), run_time=0.8)
        self.play(FadeOut(arrows), run_time=0.3)
        line = Line([-4.0, (y2 - 0.55), 0], [4.2, (y2 - 0.55), 0], color=DIM)
        mn = T("−", 44, INK).move_to([-4.2, (y1 + y2) / 2, 0])
        self.play(Create(line), FadeIn(mn), run_time=0.5)
        for i in range(1, 6):
            pair = VGroup(row1[i], row2[i - 1])
            strike = VGroup(*[Line(m.get_corner(DL) + 0.05 * DL, m.get_corner(UR) + 0.05 * UR, color=RED, stroke_width=3) for m in pair])
            self.play(Create(strike), flash(pair.get_center(), RED, r_max=0.5), run_time=0.45)
            self.play(pair.animate.set_opacity(0.25), strike.animate.set_opacity(0.4), run_time=0.25)
        res = X("{l|Sₙ − rSₙ} {eq|=} {a|1} {b|− rⁿ⁺¹}", 50, cols={"a": GOLD, "b": C5}).move_to([0, 0.9, 0])
        self.play(TransformFromCopy(row1[0], res["a"]), TransformFromCopy(row2[5], res["b"]), FadeIn(res["l"]), FadeIn(res["eq"]), run_time=1.3)
        self.play(Create(hl_box(res)), run_time=0.5)
        self.hold(e)
        self.clear_stage(keep=[res])

        # ---------- công thức ----------
        e = self.beat("formula")
        self.cap("Biến đổi 2: đặt nhân tử, chia, cho n → ∞")
        self.play(res.animate.move_to([0, 4.4, 0]), run_time=0.6)
        F1 = X("{s|Sₙ}{f|(1 − r)} {eq|=} {a|1} {b|− rⁿ⁺¹}", 50, cols={"f": SOFT, "a": GOLD, "b": C5}).move_to([0, 3.0, 0])
        self.play(TransformFromCopy(res, F1), run_time=1.2)
        self.play(Create(hl_box(F1["f"], SOFT)), run_time=0.4)
        F2 = X("{s|Sₙ} {eq|=} {fr|1 − rⁿ⁺¹//1 − r}", 54, cols={"fr": GOLD}).move_to([0, 1.5, 0])
        self.play(TransformFromCopy(F1, F2), run_time=1.3)
        # rⁿ → 0 khi |r| < 1: cột co lại
        bars = VGroup()
        for n in range(12):
            hgt = 2.2 * 0.6 ** n
            b = Rectangle(width=0.42, height=max(hgt, 0.01), stroke_width=0, fill_color=C5, fill_opacity=0.85)
            b.move_to([-3.0 + 0.55 * n, -1.9 + hgt / 2, 0])
            bars.add(b)
        bl = T("rⁿ với r = 0,6: co về 0", 22, C5).move_to([0, -2.4, 0])
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.1), FadeIn(bl), run_time=1.6)
        F3 = X("{c||r| < 1:} {s|S} {eq|=} {fr|1//1 − r}", 60, cols={"fr": GOLD, "c": SOFT}).move_to([0, EQ2, 0])
        self.play(TransformFromCopy(F2, F3), run_time=1.3)
        bf = hl_box(F3, GOLD, 0.2)
        self.play(Create(bf), flash(F3["fr"].get_center(), GOLD, r_max=1.0), run_time=0.8)
        ex = T("r = 1/2:  S = 1/(1 − 1/2) = 2", 30, INK).move_to([0, EQ3 - 0.4, 0])
        self.play(FadeIn(ex), run_time=0.5)
        self.hold(e)
        self.clear_stage(keep=[F3, bf])
        self.play(VGroup(F3, bf).animate.scale(0.6).move_to([2.6, 5.0, 0]), run_time=0.6)

        # ---------- tổng riêng ----------
        e = self.beat("partial")
        self.cap("Tổng riêng Sₙ theo n")
        gx0, gw = -3.4, 6.8
        cases = [(0.5, GOLD, 2.0, 0.0, 30), (-0.5, C4, 2 / 3, 0.0, 30), (0.9, C6, 10.0, 0.0, 60), (1.1, RED, None, 0.0, 30)]
        panels = [(-3.6, 1.6), (-3.6, 1.6)]
        # hai đồ thị: trên (r = 1/2, −1/2), dưới (0,9 và 1,1)
        top_y, bot_y, gh = 1.2, -4.8, 3.2

        def axes(y0, ymax, lab):
            ax = VGroup(Line([gx0, y0, 0], [gx0 + gw, y0, 0], color=DIM), Line([gx0, y0, 0], [gx0, y0 + gh + 0.2, 0], color=DIM))
            ax.add(T(lab, 18, DIM).next_to([gx0, y0 + gh, 0], LEFT, buff=0.1), T("n", 20, DIM).next_to(ax[0], RIGHT, buff=0.08))
            return ax
        ax1 = axes(top_y, 2.4, "2,4")
        ax2 = axes(bot_y, 12, "12")
        self.play(FadeIn(ax1), FadeIn(ax2), run_time=0.5)

        def run_case(r, col, lim, y0, ymax, nmax):
            pts = [[gx0 + gw * n / nmax, y0 + gh * min(partial(r, n), ymax * 1.03) / ymax, 0] for n in range(nmax + 1)]
            anims = []
            if lim is not None:
                ly = y0 + gh * lim / ymax
                dl = DashedLine([gx0, ly, 0], [gx0 + gw, ly, 0], color=col, stroke_width=2).set_opacity(0.7)
                self.play(Create(dl), FadeIn(T(("%.3g" % lim).replace(".", ","), 20, col).next_to(dl, RIGHT, buff=0.08)), run_time=0.4)
            dots = VGroup(*[Dot(p, radius=0.045, color=col) for p in pts])
            path = VMobject().set_points_as_corners(pts).set_stroke(col, 2.5)
            lab = T(("r = %g" % r).replace(".", ","), 24, col)
            return dots, path, lab
        for (r, col, lim, _, nmax), (y0, ymax), lpos in zip(cases, [(top_y, 2.4), (top_y, 2.4), (bot_y, 12), (bot_y, 12)],
                                                           [[2.2, top_y + 0.6, 0], [2.2, top_y + 0.25, 0], [2.2, bot_y + 2.0, 0], [-1.2, bot_y + 3.0, 0]]):
            dots, path, lab = run_case(r, col, lim, y0, ymax, nmax)
            lab.move_to(lpos)
            self.play(Create(path), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.03), FadeIn(lab), run_time=2.2, rate_func=linear)
        self.hold(e)
        self.clear_stage(keep=[F3, bf])

        # ---------- cái bẫy ----------
        e = self.beat("trap")
        self.cap("Cái bẫy: r = 2")
        T1 = X("{s|S} {eq|=} {a|1 + 2 + 4 + 8 + …}", 50).move_to([0, 4.0, 0])
        self.play(FadeIn(T1), run_time=0.6)
        T2 = X("{s|2S} {eq|=} {a|2 + 4 + 8 + …}", 50).move_to([0, 2.9, 0])
        self.play(TransformFromCopy(T1, T2), run_time=1.0)
        T3 = X("{s|2S − S} {eq|=} {a|−1}", 56, cols={"a": RED}).move_to([0, 1.6, 0])
        self.play(TransformFromCopy(VGroup(T1, T2), T3), run_time=1.2)
        cross = Cross(T3, stroke_color=RED, stroke_width=6)
        self.play(Create(cross), flash(T3.get_center(), RED, r_max=1.2), run_time=0.8)
        tg = step_tag("S = ∞ không phải một số: không được trừ", 0.5, RED, 26)
        self.play(FadeIn(tg), run_time=0.5)
        # tổng hữu hạn thì đúng: cột 1, 2, 4, …, 512
        bars = VGroup()
        for k in range(10):
            hgt = 3.2 * 2 ** k / 512
            b = Rectangle(width=0.5, height=max(hgt, 0.02), stroke_width=0, fill_color=spectral(k / 10), fill_opacity=0.85)
            b.move_to([-3.2 + 0.68 * k, -5.9 + hgt / 2, 0])
            bars.add(b)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.15), run_time=2.0)
        T4 = X("{a|1 + 2 + … + 512} {eq|=} {f|2¹⁰ − 1//2 − 1} {e2|=} {v|1023}", 44, cols={"f": GOLD, "v": GOLD}).move_to([0, -1.0, 0])
        fitw(T4, 8.4).move_to([0, -1.0, 0])
        self.play(FadeIn(T4), run_time=0.8)
        self.play(Create(hl_box(T4["v"])), run_time=0.4)
        tg2 = step_tag("thua 10 ván liền khi cược gấp đôi: mất 1023 đồng", -2.0, SOFT, 24)
        self.play(FadeIn(tg2), run_time=0.5)
        self.hold(e)
        self.clear_stage(keep=[F3, bf])

        # ---------- 0,999… ----------
        e = self.beat("decimal")
        self.cap("0,999… = 1")
        D1 = X("{x|0,999…} {eq|=} {a|9/10} {p|+} {b|9/100} {p2|+} {c|9/1000} {d|+ …}", 44).move_to([0, 3.6, 0])
        fitw(D1, 8.4).move_to([0, 3.6, 0])
        self.play(FadeIn(D1), run_time=0.8)
        D2 = X("{x|0,999…} {eq|=} {a|9/10}{m|·} {f|1//1 − 1/10}", 52, cols={"f": GOLD}).move_to([0, 2.2, 0])
        self.play(TransformFromCopy(D1, D2), run_time=1.3)
        self.play(Create(hl_box(D2["f"])), run_time=0.4)
        D3 = X("{x|0,999…} {eq|=} {f|9/10//9/10} {e2|=} {z|1}", 56, cols={"z": GOLD}).move_to([0, 0.7, 0])
        self.play(TransformFromCopy(D2, D3), run_time=1.3)
        self.play(Create(hl_box(D3["z"])), flash(D3["z"].get_center(), GOLD), run_time=0.6)
        # thước số: khoảng cách tới 1 chia 10 mỗi bước
        nl = NumberLine(x_range=[0.9, 1.0, 0.01], length=7.0, include_ticks=True, color=DIM).move_to([0, -2.6, 0])
        nl_l = VGroup(T("0,9", 20, DIM).next_to(nl.n2p(0.9), DOWN, buff=0.15), T("1", 22, GOLD).next_to(nl.n2p(1.0), DOWN, buff=0.15))
        self.play(Create(nl), FadeIn(nl_l), run_time=0.6)
        val = 0.0
        dot = None
        for k in range(1, 7):
            val += 9 / 10 ** k
            p = nl.n2p(max(val, 0.9))
            nd = glow_dot(p, spectral(k / 7), radius=0.05, halo=0.2)
            txt = T("0," + "9" * k, 26, spectral(k / 7)).move_to([0, -3.6, 0])
            if dot is None:
                self.play(FadeIn(nd), FadeIn(txt), run_time=0.6)
            else:
                self.play(ReplacementTransform(dot, nd), ReplacementTransform(lt, txt), run_time=0.6)
            dot, lt = nd, txt
        gap = T("khoảng cách tới 1: 10⁻ⁿ → 0", 26, INK).move_to([0, -4.6, 0])
        self.play(FadeIn(gap), run_time=0.5)
        self.hold(e)
        self.clear_stage(keep=[F3, bf])

        # ---------- Zeno ----------
        e = self.beat("zeno")
        self.cap("Zeno: vô hạn bước, thời gian hữu hạn")
        trk = Line([-3.6, 2.8, 0], [3.6, 2.8, 0], color=DIM, stroke_width=3)
        flag = VGroup(Line([3.6, 2.8, 0], [3.6, 3.6, 0], color=GOLD, stroke_width=3),
                      Polygon([3.6, 3.6, 0], [3.6, 3.3, 0], [3.15, 3.45, 0], stroke_width=0, fill_color=GOLD, fill_opacity=0.9))
        self.play(Create(trk), FadeIn(flag), run_time=0.6)
        tt = ValueTracker(0.0)
        runner = glow_dot([-3.6, 2.8, 0], RED, radius=0.08, halo=0.28)
        runner.add_updater(lambda m: m.move_to([-3.6 + 7.2 * min(tt.get_value(), 1.0), 2.8, 0]))
        tr = comet_trail(lambda s: np.array([-3.6 + 7.2 * min(s, 1.0), 2.8, 0]), tt, RED, length=0.15)
        self.add(tr, runner)
        clock = always_redraw(lambda: T(("t = %.4f s" % min(tt.get_value(), 1.0)).replace(".", ","), 30, INK).move_to([0, 1.7, 0]))
        self.add(clock)
        segs = VGroup()
        pos = 0.0
        for k in range(1, 9):
            nxt = 1 - 0.5 ** k
            self.play(tt.animate.set_value(nxt), run_time=1.6 * 0.72 ** k + 0.25, rate_func=linear)
            segs.add(Line([-3.6 + 7.2 * pos, 2.5, 0], [-3.6 + 7.2 * nxt, 2.5, 0], color=spectral(k / 9), stroke_width=6))
            if k <= 4:
                segs.add(T("1/%d" % 2 ** k, 20, spectral(k / 9)).move_to([-3.6 + 7.2 * (pos + nxt) / 2, 2.2, 0]))
            self.add(segs)
            pos = nxt
        self.play(tt.animate.set_value(1.0), run_time=0.4, rate_func=linear)
        runner.clear_updaters(); tr.clear_updaters(); clock.clear_updaters()
        self.play(flash([3.6, 2.8, 0], GOLD, r_max=0.8), run_time=0.7)
        Z1 = X("{a|1/2 + 1/4 + 1/8 + …} {eq|=} {f|1/2//1 − 1/2} {e2|=} {z|1 giây}", 42, cols={"f": GOLD, "z": GOLD}).move_to([0, EQ1, 0])
        fitw(Z1, 8.4).move_to([0, EQ1, 0])
        self.play(FadeIn(Z1), run_time=0.8)
        self.play(Create(hl_box(Z1["z"])), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- chuỗi điều hoà ----------
        e = self.beat("harmonic")
        self.cap("Số hạng → 0 chưa đủ: chuỗi điều hoà")
        H0 = X("{a|1} {p|+} {b|1/2} {p2|+} {c|1/3 + 1/4} {p3|+} {d|1/5 + … + 1/8} {q|+ …}", 38,
               cols={"c": C3, "d": C5}).move_to([0, 4.6, 0])
        fitw(H0, 8.4).move_to([0, 4.6, 0])
        self.play(FadeIn(H0), run_time=0.8)
        G1 = X("{c|1/3 + 1/4} {g|>} {h|1/4 + 1/4} {e2|=} {z|1/2}", 42, cols={"c": C3, "z": GOLD}).move_to([0, 3.5, 0])
        fitw(G1, 8.4).move_to([0, 3.5, 0])
        self.play(TransformFromCopy(H0["c"], G1["c"]), FadeIn(VGroup(G1["g"], G1["h"], G1["e2"], G1["z"])), run_time=1.2)
        G2 = X("{d|1/5 + … + 1/8} {g|>} {h|4 · 1/8} {e2|=} {z|1/2}", 42, cols={"d": C5, "z": GOLD}).move_to([0, 2.6, 0])
        fitw(G2, 8.4).move_to([0, 2.6, 0])
        self.play(TransformFromCopy(H0["d"], G2["d"]), FadeIn(VGroup(G2["g"], G2["h"], G2["e2"], G2["z"])), run_time=1.2)
        # cột 1/n gom nhóm theo luỹ thừa 2
        bx0, by0, bw = -3.6, -0.2, 0.22
        bars = VGroup()
        for n in range(1, 33):
            k = int(np.floor(np.log2(n))) if n > 1 else 0
            hgt = 1.6 / n
            col = spectral((k + 0.5) / 6)
            b = Rectangle(width=bw * 0.85, height=hgt, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([bx0 + bw * (n - 0.5), by0 + hgt / 2, 0])
            bars.add(b)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.05), run_time=2.0)
        # tổng riêng Hₙ so với ln n (thang log của n)
        gx0, gy0, gw, gh = -3.4, -6.4, 6.8, 4.2
        ax = VGroup(Line([gx0, gy0, 0], [gx0 + gw, gy0, 0], color=DIM), Line([gx0, gy0, 0], [gx0, gy0 + gh, 0], color=DIM))
        axl = VGroup(T("n (thang log, đến 5000)", 18, DIM).next_to(ax[0], DOWN, buff=0.12), T("Hₙ", 22, C5).next_to(ax[1], UP, buff=0.05))
        self.play(FadeIn(ax), FadeIn(axl), run_time=0.5)
        ns = np.unique(np.round(np.logspace(0, np.log10(5000), 120)).astype(int))
        pts = [[gx0 + gw * np.log(n) / np.log(5000), gy0 + gh * H[n - 1] / 10, 0] for n in ns]
        hp = VMobject().set_points_as_corners(pts).set_stroke(C5, 3.5)
        lp = VMobject().set_points_as_corners([[gx0 + gw * np.log(n) / np.log(5000), gy0 + gh * (np.log(n) + 0.5772) / 10, 0] for n in ns]).set_stroke(DIM, 2)
        self.play(Create(hp), run_time=2.0, rate_func=linear)
        self.play(Create(lp), FadeIn(T("ln n + 0,577", 20, DIM).move_to([1.6, gy0 + 1.0, 0])), run_time=1.0)
        self.play(FadeIn(T(("H₅₀₀₀ ≈ %.2f" % H[-1]).replace(".", ","), 24, C5).move_to([1.6, gy0 + gh - 0.2, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- 1/n² ----------
        e = self.beat("basel")
        self.cap("Nghịch đảo bình phương: hội tụ")
        K1 = X("{a|1/n²} {l|<} {b|1//(n − 1)n} {e2|=} {c|1/(n − 1)} {d|− 1/n}", 44, cols={"c": GOLD, "d": GOLD}).move_to([0, 4.4, 0])
        fitw(K1, 8.4).move_to([0, 4.4, 0])
        self.play(FadeIn(K1), run_time=0.8)
        self.play(Create(hl_box(K1["c"])), Create(hl_box(K1["d"])), run_time=0.5)
        tel = VGroup(*[T(s, 30, c) for s, c in [("(1 − 1/2)", INK), ("+ (1/2 − 1/3)", INK), ("+ (1/3 − 1/4)", INK), ("+ …", INK)]]).arrange(RIGHT, buff=0.12)
        fitw(tel, 8.2).move_to([0, 3.0, 0])
        self.play(FadeIn(tel), run_time=0.7)
        self.play(Indicate(tel[0], color=RED), Indicate(tel[1], color=RED), run_time=0.8)
        K2 = X("{s|∑ 1/n²} {l|≤} {a|1 + 1} {e2|=} {z|2}", 48, cols={"z": GOLD}).move_to([0, 1.8, 0])
        self.play(TransformFromCopy(tel, K2), run_time=1.2)
        gx0, gy0, gw, gh = -3.4, -5.6, 6.8, 5.0
        ax = VGroup(Line([gx0, gy0, 0], [gx0 + gw, gy0, 0], color=DIM), Line([gx0, gy0, 0], [gx0, gy0 + gh, 0], color=DIM))
        two = DashedLine([gx0, gy0 + gh * 2 / 2.1, 0], [gx0 + gw, gy0 + gh * 2 / 2.1, 0], color=DIM)
        pi6 = DashedLine([gx0, gy0 + gh * (np.pi ** 2 / 6) / 2.1, 0], [gx0 + gw, gy0 + gh * (np.pi ** 2 / 6) / 2.1, 0], color=GOLD)
        self.play(FadeIn(ax), Create(two), Create(pi6), FadeIn(T("2", 20, DIM).next_to(two, LEFT, buff=0.08)),
                  FadeIn(T("π²/6", 22, GOLD).next_to(pi6, RIGHT, buff=0.05).shift(LEFT * 0.6 + DOWN * 0.3)), run_time=0.7)
        dots = VGroup(*[Dot([gx0 + gw * (n - 1) / 40, gy0 + gh * B[n - 1] / 2.1, 0], radius=0.05, color=spectral(n / 41)) for n in range(1, 41)])
        self.play(LaggedStart(*[FadeIn(d, scale=1.5) for d in dots], lag_ratio=0.08), run_time=3.0)
        self.play(FadeIn(T(("∑ 1/n² = π²/6 ≈ %.4f" % (np.pi ** 2 / 6)).replace(".", ","), 30, GOLD).move_to([0, -0.4, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rows = [("Sₙ − rSₙ = 1 − rⁿ⁺¹  (dịch một ô rồi trừ)", INK), ("Sₙ = (1 − rⁿ⁺¹)/(1 − r)", SOFT),
                ("|r| < 1:  1 + r + r² + … = 1/(1 − r)", GOLD), ("chỉ biến đổi tổng vô hạn khi nó hội tụ", RED),
                ("∑ 1/n phân kỳ,  ∑ 1/n² = π²/6", MINT)]
        grp = VGroup(*[fitw(T(s, 32, c), 8.2) for s, c in rows]).arrange(DOWN, buff=0.6).move_to([0, 1.8, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.4)
        self.play(Create(hl_box(grp[2])), run_time=0.6)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        q = VGroup(para("0,121212… = ?", 44, GOLD, y=-3.8), para("gợi ý: công bội 1/100", 26, DIM, y=-5.0))
        self.play(FadeIn(q), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
