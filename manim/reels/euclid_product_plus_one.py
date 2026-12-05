"""Reel euclid-product-plus-one (chương 5, bài 05_02 Euclid): vì sao số nguyên tố không bao giờ hết.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching euclid_product_plus_one.py EuclidProductPlusOne
Trọng tâm là các phép biến đổi: 2·3·5 → 30 → 30 + 1; 31 = 2·15 + 1; N = p₁p₂⋯pₙ + 1 → N = p₂·(…) + 1;
d = a·b → a | N, a < d; 30031 = 59·509; dãy Euclid–Mullin; biến thể 4k + 3 (923 = 13·71); π(x) so với x/ln x.
Lời dẫn và mốc giây: vo_scripts_euclid_product_plus_one.py (dòng "BEAT <tên> <giây>" khi dựng).
"""
from me_kit import *
from vo_scripts_euclid_product_plus_one import BEATS
from math import prod, log


def is_prime(n):
    return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))


def spf(n):
    return next(k for k in range(2, n + 1) if n % k == 0)


PR100 = [n for n in range(2, 101) if is_prime(n)]
assert len(PR100) == 25 and sum(is_prime(n) for n in range(2, 1001)) == 168
TOWER = [2, 3, 5, 7, 11, 13]
PRIMORIAL = [prod(TOWER[:k]) for k in range(1, 7)]
assert PRIMORIAL == [2, 6, 30, 210, 2310, 30030]
assert all(is_prime(p + 1) for p in PRIMORIAL[:5]) and 30031 == 59 * 509 and is_prime(59) and is_prime(509)
MULLIN = [2]
for _ in range(6):
    MULLIN.append(spf(prod(MULLIN) + 1))
assert MULLIN == [2, 3, 7, 43, 13, 53, 5]
assert 4 * 3 * 7 * 11 - 1 == 923 == 13 * 71 and 71 % 4 == 3 and 13 % 4 == 1 and is_prime(71) and is_prime(13)
assert 2 * 3 * 5 * 7 * 11 * 13 * 17 + 1 == 510511 == 19 * 97 * 277
assert 91 == 7 * 13 and spf(91) == 7

VIS_Y = 1.6          # tâm vùng hình
EQ_Y = -3.35         # dòng công thức
TAG_Y = -4.45        # nhãn "vì sao"


def chip(n, color, size=30, w=None):
    t = T(str(n), size, color)
    box = RoundedRectangle(corner_radius=0.12, width=w or max(0.72, t.width + 0.34), height=0.62,
                           stroke_color=color, stroke_width=2.4, fill_color=color, fill_opacity=0.12)
    return VGroup(box, t.move_to(box))


class EuclidProductPlusOne(BeatScene):
    TITLE = "Vì sao số nguyên tố không bao giờ hết"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook: bút sáng đi dọc trục số ----------
        e = self.beat("hook")
        self.cap("Số nguyên tố trên trục số: càng xa càng thưa")
        N0, N1 = 1, 60
        X0, X1, Y = -3.9, 3.9, VIS_Y + 0.6

        def px(n):
            return np.array([X0 + (n - N0) / (N1 - N0) * (X1 - X0), Y, 0])
        axis = Line(px(N0), px(N1), stroke_width=2, color=DIM).set_opacity(0.6)
        ticks = VGroup(*[Line(px(n) + 0.05 * DOWN, px(n) + 0.05 * UP, stroke_width=1.5, color=DIM) for n in range(N0, N1 + 1)])
        labs = VGroup(*[T(str(n), 16, DIM).next_to(px(n), DOWN, buff=0.14) for n in (1, 10, 20, 30, 40, 50, 60)])
        self.play(Create(axis), FadeIn(ticks), FadeIn(labs), run_time=1.2)
        t = ValueTracker(0.0)
        D = 14.0
        pen = glow_dot(px(N0), WHITE, radius=0.045, halo=0.2)
        pen.add_updater(lambda m: m.move_to(px(N0 + (N1 - N0) * min(t.get_value() / D, 1))))
        trail = comet_trail(lambda s: px(N0 + (N1 - N0) * min(max(s, 0) / D, 1)), t, color=GOLD, length=1.2, width=(5, 0.4))
        primes = [n for n in range(N0, N1 + 1) if is_prime(n)]
        pdots = VGroup()
        for i, p in enumerate(primes):
            g = glow_dot(px(p), spectral(i / len(primes)), radius=0.05, halo=0.2)
            lab = T(str(p), 20, spectral(i / len(primes)))
            lab.next_to(px(p), UP if i % 2 == 0 else DOWN, buff=0.22 + 0.3 * ((i // 2) % 2))
            grp = VGroup(g, lab).set_opacity(0)
            tp = (p - N0) / (N1 - N0) * D

            def upd(m, tp=tp):
                m.set_opacity(1.0 if t.get_value() >= tp else 0.0)
            grp.add_updater(upd)
            pdots.add(grp)
        gaps = VGroup()
        self.add(trail, pen, pdots)
        self.play(t.animate.set_value(D), run_time=D, rate_func=linear)
        for m in (pen, trail, *pdots):
            m.clear_updaters()
        for a, b in zip(primes, primes[1:]):
            gaps.add(ArcBetweenPoints(px(a) + 0.12 * DOWN, px(b) + 0.12 * DOWN, angle=PI * 0.6,
                                      color=spectral((b - a) / 6), stroke_width=2).set_opacity(0.8))
        self.play(FadeOut(pen), FadeOut(trail), LaggedStart(*[Create(g) for g in gaps], lag_ratio=0.15), run_time=2.5)
        gl = para("khoảng cách giữa hai số nguyên tố liên tiếp: 1, 2, 2, 4, 2, 4, 2, 4, 6, 2, …", 22, SOFT, y=Y - 1.3)
        self.play(FadeIn(gl), run_time=0.6)
        q = para("Có lúc nào chúng hết hẳn không?", 40, GOLD, y=EQ_Y)
        self.play(FadeIn(q, scale=0.9), run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- sàng Eratosthenes ----------
        e = self.beat("sieve")
        self.cap("Sàng Eratosthenes từ 1 đến 100")
        cells = VGroup()
        for n in range(1, 101):
            r, c = divmod(n - 1, 10)
            cells.add(T(str(n), 24, INK).move_to([-3.5 + c * 0.78, VIS_Y + 3.2 - r * 0.68, 0]))
        self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.01), run_time=1.5)
        self.play(cells[0].animate.set_opacity(0.25), run_time=0.4)
        crossed = set()
        for i, p in enumerate((2, 3, 5, 7)):
            col = spectral_n(i, 4)
            self.play(cells[p - 1].animate.set_color(col).scale(1.25), flash(cells[p - 1].get_center(), col, run_time=0.7), run_time=0.7)
            mult = [m for m in range(p * p, 101, p) if m not in crossed]
            crossed |= set(mult)
            self.play(LaggedStart(*[cells[m - 1].animate.set_color(col).set_opacity(0.22) for m in mult], lag_ratio=0.04),
                      run_time=1.8)
        rest = [cells[p - 1] for p in PR100 if p > 7]
        self.play(LaggedStart(*[m.animate.set_color(GOLD).scale(1.15) for m in rest], lag_ratio=0.05), run_time=2.0)
        cnt = para("còn lại 25 số nguyên tố", 34, GOLD, y=EQ_Y)
        self.play(FadeIn(cnt), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- giả sử danh sách đầy đủ ----------
        e = self.beat("assume")
        self.cap("Giả sử danh sách đã đầy đủ")
        lst = VGroup(chip(2, C1), chip(3, C3), chip(5, C6)).arrange(RIGHT, buff=0.4).move_to([0, VIS_Y + 3.4, 0])
        brace = para("“mọi số nguyên tố”", 26, DIM, y=VIS_Y + 2.6)
        self.play(LaggedStart(*[FadeIn(c, shift=0.3 * DOWN) for c in lst], lag_ratio=0.3), FadeIn(brace), run_time=1.5)
        self.hold(e)

        # ---------- nhân lại, thêm 1 ----------
        e = self.beat("build")
        self.cap("Nhân hết lại, rồi cộng 1")
        A = X("{p2|2} {m1|·} {p3|3} {m2|·} {p5|5}", 56, cols={"p2": C1, "p3": C3, "p5": C6}).move_to([0, EQ_Y, 0])
        self.play(*[TransformFromCopy(lst[i][1], A[k]) for i, k in enumerate(("p2", "p3", "p5"))], FadeIn(A["m1"]), FadeIn(A["m2"]),
                  run_time=1.2)
        self.add(A)
        dots = VGroup(*[Dot([-2.5 + c * 1.0, VIS_Y + 1.5 - r * 0.8, 0], radius=0.13, color=spectral(c / 5)) for r in range(5) for c in range(6)])
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.03), run_time=2.0)
        B = X("{v|30}", 60, cols={"v": GOLD}).move_to([0, EQ_Y, 0])
        morph(self, A, B, hl=["p2", "p3", "p5"], src={"v": "p3"}, rt=1.3)
        rect = SurroundingRectangle(dots, buff=0.22, corner_radius=0.15, color=GOLD, stroke_width=2.5)
        sz = para("6 cột × 5 hàng = 30: xếp vừa khít", 24, SOFT, y=VIS_Y - 2.65)
        self.play(Create(rect), FadeIn(sz), run_time=1.0)
        extra = glow_dot([2.5 + 1.0, VIS_Y + 1.5 - 4 * 0.8, 0], RED, radius=0.13, halo=0.32)
        C = X("{v|30} {pl|+} {one|1}", 60, cols={"v": GOLD, "one": RED}).move_to([0, EQ_Y, 0])
        self.play(FadeIn(extra, scale=2.5), run_time=0.8)
        morph(self, B, C, hl=[], hl_new=["one"], rt=0.9)
        Dd = X("{v|30} {pl|+} {one|1} {eq|=} {n|31}", 60, cols={"v": GOLD, "one": RED, "n": INK}).move_to([0, EQ_Y, 0])
        morph(self, C, Dd, hl=[], hl_new=["n"], rt=0.9)
        self.hold(e)
        self.play(FadeOut(rect), FadeOut(sz), run_time=0.5)

        # ---------- chia nhóm: luôn dư 1 ----------
        e = self.beat("remainder")
        self.cap("Chia cho 2, 3, 5: lần nào cũng dư 1")
        alld = VGroup(*dots, extra)
        cur = Dd
        for i, (d, col) in enumerate(((2, C1), (3, C3), (5, C6))):
            q = 31 // d
            tgt = []
            for k in range(30):
                g, j = divmod(k, d)                 # nhóm g, vị trí j
                gr, gc = divmod(g, 5 if d == 2 else (5 if d == 3 else 3))
                ncol = 5 if d == 2 else (5 if d == 3 else 3)
                gx = -3.6 + gc * (7.2 / ncol) + 0.2
                gy = VIS_Y + 2.2 - gr * (0.95 if d == 2 else (1.25 if d == 3 else 1.6))
                tgt.append(np.array([gx + j * 0.32, gy, 0]))
            boxes = VGroup()
            for g in range(q):
                pts = tgt[g * d:(g + 1) * d]
                boxes.add(RoundedRectangle(corner_radius=0.1, width=0.32 * d + 0.06, height=0.42, stroke_color=col,
                                           stroke_width=2, fill_opacity=0).move_to((pts[0] + pts[-1]) / 2))
            self.play(*[dots[k].animate.move_to(tgt[k]).set_color(col) for k in range(30)],
                      extra.animate.move_to([3.4, VIS_Y - 2.4, 0]), run_time=1.6)
            self.play(LaggedStart(*[Create(b) for b in boxes], lag_ratio=0.05), run_time=1.0)
            self.play(flash(extra.get_center(), RED, run_time=0.8))
            nxt = X("{n|31} {eq|=} {d|%d} {m|·} {q|%d} {pl|+} {one|1}" % (d, q), 60,
                    cols={"d": col, "q": GOLD, "one": RED}).move_to([0, EQ_Y, 0])
            morph(self, cur, nxt, hl=[k for k in ("v", "d", "q") if cur.has(k)], src={"d": "v", "q": "v"} if i == 0 else {}, rt=1.2)
            cur = nxt
            self.wait(0.6)
            self.play(FadeOut(boxes), run_time=0.4)
        why = step_tag("30 chia hết cho 2, 3 và 5, nên 30 + 1 chia cho số nào trong danh sách cũng dư 1", TAG_Y)
        self.play(FadeIn(why), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tổng quát ----------
        e = self.beat("general")
        self.cap("Tổng quát: danh sách p₁, p₂, …, pₙ")
        cols = {"p1": C1, "p2": C3, "pn": C6, "one": RED}
        G1 = X("{N|N} {eq|=} {p1|p_{1}} {m1|·} {p2|p_{2}} {m2|·} {dt|⋯} {m3|·} {pn|p_{n}} {pl|+} {one|1}", 54, cols=cols).move_to([0, VIS_Y + 1.6, 0])
        self.play(Write(G1), run_time=1.6)
        self.wait(1.0)
        G2 = X("{N|N} {eq|=} {p2|p_{2}} {m2|·} {lp|(} {p1|p_{1}} {m1|·} {dt|⋯} {m3|·} {pn|p_{n}} {rp|)} {pl|+} {one|1}", 54, cols=cols).move_to([0, VIS_Y + 1.6, 0])
        morph(self, G1, G2, hl=["p2"], rt=1.6)
        br = Brace(VGroup(G2["lp"], G2["rp"]), DOWN, color=SOFT)
        brl = T("một số nguyên K", 26, SOFT).next_to(br, DOWN, buff=0.12)
        self.play(GrowFromCenter(br), FadeIn(brl), run_time=0.9)
        self.wait(1.0)
        G3 = X("{N|N} {eq|=} {p2|p_{2}} {m2|·} {K|K} {pl|+} {one|1}", 58, cols={**cols, "K": SOFT}).move_to([0, VIS_Y + 1.6, 0])
        self.play(FadeOut(br), FadeOut(brl), run_time=0.4)
        morph(self, G2, G3, hl=["lp", "p1", "m1", "dt", "m3", "pn", "rp"], src={"K": "dt"}, rt=1.5)
        G4 = X("{N|N} {ch|chia} {p2|p_{2}} {du|dư} {one|1}", 58, cols=cols).move_to([0, EQ_Y, 0])
        self.play(TransformFromCopy(G3, G4), run_time=1.4)
        self.add(G4)
        chips = VGroup(*[chip(s, c, 26) for s, c in (("p₁", C1), ("p₂", C3), ("p₃", C4), ("…", DIM), ("pₙ", C6))]).arrange(RIGHT, buff=0.3).move_to([0, VIS_Y - 0.6, 0])
        ticks = VGroup(*[T("dư 1", 20, RED).next_to(c, DOWN, buff=0.12) for c in chips])
        self.play(FadeIn(chips), run_time=0.6)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(tk, shift=0.15 * UP), flash(c.get_center(), RED, r_max=0.5, run_time=0.6))
                                for tk, c in zip(ticks, chips)], lag_ratio=0.4), run_time=2.6)
        self.hold(e)
        self.clear_stage()

        # ---------- số nguyên tố mới ----------
        e = self.beat("newprime")
        self.cap("N > 1 nên N có một ước nguyên tố q")
        chips2 = VGroup(*[chip(s, c, 28) for s, c in (("p₁", C1), ("p₂", C3), ("…", DIM), ("pₙ", C6))]).arrange(RIGHT, buff=0.35).move_to([-0.9, VIS_Y + 2.6, 0])
        self.play(FadeIn(chips2), run_time=0.6)
        nball = glow_dot([0, VIS_Y, 0], GOLD, radius=0.32, halo=0.8)
        nlab = T("N", 40, "#10121a").move_to(nball)
        self.play(FadeIn(nball, scale=0.4), FadeIn(nlab), run_time=0.8)
        qd = chip("q", C3, 30)
        qd.move_to([0, VIS_Y - 1.6, 0])
        arr = Arrow(nball.get_bottom(), qd.get_top(), buff=0.12, color=SOFT, stroke_width=3)
        self.play(GrowArrow(arr), FadeIn(qd, shift=0.3 * DOWN), run_time=1.0)
        H1 = X("{q|q} {in|∈} {L|danh sách} {imp|⇒} {N|N} {ch|chia} {q2|q} {du|dư} {one|1}", 46,
               cols={"q": C3, "q2": C3, "one": RED}).move_to([0, EQ_Y, 0])
        self.play(FadeIn(H1), run_time=0.8)
        self.wait(1.5)
        H2 = X("{q|q} {in|∉} {L|danh sách}", 54, cols={"q": MINT if False else C3, "in": RED}).move_to([0, EQ_Y, 0])
        cross = Cross(H1, stroke_color=RED, stroke_width=4).set_opacity(0.8)
        self.play(Create(cross), run_time=0.6)
        self.play(FadeOut(cross), run_time=0.3)
        morph(self, H1, H2, hl=["in"], rt=1.2)
        newc = chip("q", C3, 28).next_to(chips2, RIGHT, buff=0.35)
        self.play(TransformFromCopy(qd, newc, path_arc=-1.0), flash(newc.get_center(), C3, run_time=0.9), run_time=1.2)
        tag = step_tag("danh sách “đầy đủ” thiếu ít nhất một số: q", TAG_Y)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- ước nhỏ nhất là nguyên tố ----------
        e = self.beat("smallest")
        self.cap("Ước nhỏ nhất (lớn hơn 1) luôn là số nguyên tố")
        S1 = X("{d|d} {eq|=} {a|a} {m|·} {b|b} {c1|,} {a1|1 < a < d}", 50, cols={"d": GOLD, "a": C2, "a1": C2}).move_to([0, VIS_Y + 2.6, 0])
        self.play(FadeIn(S1), run_time=0.8)
        S2 = X("{a|a} {dv|chia hết} {d|d} {c|,} {d2|d} {dv2|chia hết} {N|N}", 50, cols={"d": GOLD, "d2": GOLD, "a": C2}).move_to([0, VIS_Y + 1.5, 0])
        self.play(TransformFromCopy(S1["a"], S2["a"]), TransformFromCopy(S1["d"], S2["d"]), FadeIn(VGroup(*[S2[k] for k in ("dv", "c", "d2", "dv2", "N")])), run_time=1.4)
        self.add(S2)
        S3 = X("{imp|⇒} {a|a} {dv|chia hết} {N|N} {c|,} {a2|a < d}", 50, cols={"a": C2, "a2": RED}).move_to([0, VIS_Y + 0.4, 0])
        self.play(TransformFromCopy(S2, S3), run_time=1.4)
        self.add(S3)
        bad = T("trái với “d nhỏ nhất”", 28, RED).next_to(S3, DOWN, buff=0.3)
        self.play(FadeIn(bad), run_time=0.6)
        self.wait(1.0)
        # ví dụ 91: bút thử từng ước
        row = VGroup(*[chip(k, DIM, 26, w=0.8) for k in range(2, 8)]).arrange(RIGHT, buff=0.22).move_to([0, -1.75, 0])
        n91 = X("{n|91} {ch|chia} {k|k}", 52, cols={"n": GOLD}).move_to([0, EQ_Y, 0])
        self.play(FadeIn(row), FadeIn(n91), run_time=0.7)
        for k, c in zip(range(2, 8), row):
            ok = 91 % k == 0
            res = X("{n|91} {ch|chia} {k|%d} {r|%s}" % (k, "= 7 · 13" if ok else "dư %d" % (91 % k)), 52,
                    cols={"n": GOLD, "k": MINT if ok else RED, "r": MINT if ok else RED}).move_to([0, EQ_Y, 0])
            self.play(c[0].animate.set_stroke(MINT if ok else RED), c[1].animate.set_color(MINT if ok else RED),
                      ReplacementTransform(n91, res), run_time=0.6)
            n91 = res
            if ok:
                self.play(flash(c.get_center(), MINT, run_time=0.8))
        tag = step_tag("ước nhỏ nhất của 91 là 7, và 7 là số nguyên tố", TAG_Y)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tháp tích + 1 ----------
        e = self.beat("tower")
        self.cap("Tích cộng 1 có luôn là số nguyên tố?")
        rows = VGroup()
        for k in range(6):
            pr = " · ".join(str(p) for p in TOWER[:k + 1])
            v = PRIMORIAL[k] + 1
            ok = is_prime(v)
            r = VGroup(T(pr + " + 1", 26, INK), T("= %d" % v, 26, GOLD), T("nguyên tố" if ok else "= 59 · 509", 24, MINT if ok else RED))
            r[0].move_to([-1.9, 0, 0], aligned_edge=RIGHT).shift(RIGHT * 1.2)
            r[1].next_to(r[0], RIGHT, buff=0.2)
            r[2].next_to(r[1], RIGHT, buff=0.3)
            fitw(r, 8.2).move_to([0, VIS_Y + 3.3 - k * 0.92, 0])
            rows.add(r)
        for k, r in enumerate(rows):
            self.play(FadeIn(r[0], shift=0.2 * RIGHT), run_time=0.6)
            self.play(FadeIn(r[1]), run_time=0.4)
            self.play(FadeIn(r[2], scale=1.2), flash(r[2].get_center(), MINT if k < 5 else RED, run_time=0.7), run_time=0.7)
        self.play(Indicate(rows[5], color=RED, scale_factor=1.06), run_time=1.2)
        self.hold(e)

        # ---------- cây ước 30031 ----------
        e = self.beat("tree")
        self.cap("30031 không nguyên tố, nhưng ước của nó là số mới")
        self.play(*[r.animate.set_opacity(0.25) for r in rows[:5]], run_time=0.5)
        root = chip(30031, GOLD, 32).move_to([0, -1.6, 0])
        l1 = chip(59, MINT, 30).move_to([-1.6, EQ_Y - 0.3, 0])
        l2 = chip(509, MINT, 30).move_to([1.6, EQ_Y - 0.3, 0])
        self.play(TransformFromCopy(rows[5][1], root), run_time=1.0)
        self.play(Create(Line(root.get_bottom(), l1.get_top(), color=DIM)), Create(Line(root.get_bottom(), l2.get_top(), color=DIM)),
                  FadeIn(l1, shift=0.2 * DOWN), FadeIn(l2, shift=0.2 * DOWN), run_time=1.0)
        old = VGroup(*[chip(p, DIM, 22, w=0.62) for p in TOWER]).arrange(RIGHT, buff=0.14).move_to([0, TAG_Y - 0.55, 0])
        self.play(FadeIn(old), run_time=0.5)
        self.play(flash(l1.get_center(), MINT), flash(l2.get_center(), MINT), run_time=0.9)
        tag = step_tag("59 và 509 không có trong {2, 3, 5, 7, 11, 13}", TAG_Y + 0.25, MINT)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- dãy Euclid–Mullin ----------
        e = self.beat("mullin")
        self.cap("Dãy Euclid–Mullin: luôn lấy ước nguyên tố nhỏ nhất")
        pos = [np.array([-3.2 + 1.07 * i, VIS_Y + 2.7 - (0.9 if i % 2 else 0), 0]) for i in range(7)]
        seq = VGroup(*[chip(m, spectral_n(i, 7), 28) for i, m in enumerate(MULLIN)])
        for c, p in zip(seq, pos):
            c.move_to(p)
        self.play(FadeIn(seq[0], scale=0.7), run_time=0.6)
        info = None
        for i in range(1, 7):
            P = prod(MULLIN[:i])
            v = P + 1
            f = spf(v)
            fac = "nguyên tố" if f == v else "= %d · %d" % (f, v // f)
            nl = para("tích = %d,  %d + 1 = %d  %s" % (P, P, v, fac), 26, INK, y=EQ_Y + 0.4)
            d = glow_dot(seq[i - 1].get_center(), spectral_n(i, 7), radius=0.05, halo=0.22)
            path = ArcBetweenPoints(seq[i - 1].get_center(), pos[i], angle=-0.8)
            ln = path.copy().set_stroke(spectral_n(i, 7), 2.5, 0.7)
            anims = [MoveAlongPath(d, path), Create(ln), FadeIn(seq[i], scale=0.6)]
            anims.append(FadeIn(nl) if info is None else ReplacementTransform(info, nl))
            self.play(*anims, run_time=1.4)
            self.remove(d)
            self.play(flash(pos[i], spectral_n(i, 7), run_time=0.7))
            info = nl
            self.wait(0.6)
        graph = VGroup(*[Dot([-3.2 + 1.07 * i, -1.6 + 1.3 * log(m) / log(53), 0], radius=0.07, color=spectral_n(i, 7)) for i, m in enumerate(MULLIN)])
        gl = VMobject().set_points_as_corners([d.get_center() for d in graph]).set_stroke(SOFT, 2, 0.6)
        self.play(Create(gl), LaggedStart(*[GrowFromCenter(d) for d in graph], lag_ratio=0.1), run_time=1.6)
        tag = step_tag("chưa ai biết dãy này có chứa mọi số nguyên tố hay không", TAG_Y)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- biến thể mod 4 ----------
        e = self.beat("mod4")
        self.cap("Đồng hồ 4 vị trí: số dư khi chia cho 4")
        cc = np.array([0, VIS_Y + 0.8, 0])
        R = 2.0
        ring = Circle(radius=R, color=DIM, stroke_width=2).move_to(cc)
        spots = {}
        marks = VGroup()
        for r in range(4):
            ang = PI / 2 - r * PI / 2
            p = cc + R * np.array([np.cos(ang), np.sin(ang), 0])
            spots[r] = p
            col = C1 if r == 1 else (C6 if r == 3 else DIM)
            marks.add(Dot(p, radius=0.12, color=col), T(str(r), 30, col).move_to(cc + (R + 0.5) * np.array([np.cos(ang), np.sin(ang), 0])))
        self.play(Create(ring), FadeIn(marks), run_time=1.0)
        hop = glow_dot(spots[0], WHITE, radius=0.05, halo=0.22)
        self.add(hop)
        for nval in (5, 13, 65):
            path = Arc(radius=R, start_angle=PI / 2, angle=-(nval % 4) * PI / 2 - 2 * PI * (1 if nval > 20 else 0), arc_center=cc)
            self.play(MoveAlongPath(hop, path), run_time=1.0 + 0.4 * (nval > 20))
            lab = T(str(nval), 26, C1).move_to(spots[1] + np.array([1.25, 0.45 - 0.42 * [5, 13, 65].index(nval), 0]))
            self.play(FadeIn(lab), flash(spots[1], C1, run_time=0.6), run_time=0.6)
        M1 = X("{a|5} {m|·} {b|13} {eq|=} {c|65} {eq2|=} {q|4·16} {pl|+} {one|1}", 46, cols={"a": C1, "b": C1, "one": C1}).move_to([0, EQ_Y, 0])
        self.play(FadeIn(M1), run_time=0.7)
        tag = step_tag("(4k + 1)(4m + 1) = 4(4km + k + m) + 1: vẫn ở vị trí 1", TAG_Y)
        self.play(FadeIn(tag), run_time=0.6)
        self.hold(e)
        self.play(FadeOut(M1), FadeOut(tag), FadeOut(hop), run_time=0.5)

        e = self.beat("mod4b")
        self.cap("Có vô hạn số nguyên tố dạng 4k + 3")
        K1 = X("{f|4} {m|·} {lp|(} {a|3} {m2|·} {b|7} {m3|·} {c|11} {rp|)} {mi|−} {one|1}", 52, cols={"a": C6, "b": C6, "c": C6}).move_to([0, EQ_Y, 0])
        self.play(FadeIn(K1), run_time=0.8)
        K2 = X("{f|4} {m|·} {v|231} {mi|−} {one|1}", 56, cols={"v": GOLD}).move_to([0, EQ_Y, 0])
        morph(self, K1, K2, hl=["a", "b", "c"], src={"v": "b"}, rt=1.3)
        K3 = X("{n|923} {eq|≡} {r|3} {md|(mod 4)}", 56, cols={"n": GOLD, "r": C6}).move_to([0, EQ_Y, 0])
        morph(self, K2, K3, hl=["f", "m", "v", "mi", "one"], src={"n": "v", "r": "one"}, rt=1.3)
        p923 = glow_dot(spots[3], GOLD, radius=0.14, halo=0.4)
        l923 = T("923", 28, GOLD).next_to(spots[3], UP, buff=0.35)
        self.play(FadeIn(p923, scale=2), FadeIn(l923), run_time=0.8)
        self.wait(1.5)
        K4 = X("{n|923} {eq|=} {a|13} {m|·} {b|71}", 58, cols={"n": GOLD, "a": C1, "b": C6}).move_to([0, EQ_Y, 0])
        morph(self, K3, K4, hl=["r", "md"], src={"a": "r", "b": "r"}, rt=1.3)
        d13 = T("13", 26, C1).next_to(spots[1], RIGHT, buff=0.3).shift(0.9 * DOWN)
        d71 = T("71", 30, C6).next_to(spots[3], DOWN, buff=0.35)
        self.play(TransformFromCopy(K4["a"], d13), TransformFromCopy(K4["b"], d71), run_time=1.2)
        self.play(flash(spots[3], C6, r_max=0.9), Indicate(d71, color=C6), run_time=1.0)
        tag = step_tag("71 = 4·17 + 3 là số nguyên tố mới, không có trong {3, 7, 11}", TAG_Y, C6)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- mật độ: π(x) và x/ln x ----------
        e = self.beat("density")
        self.cap("Thưa đến mức nào? Đếm số nguyên tố π(x)")
        XM, YM = 1000, 180
        GX0, GY0, GW, GH = -3.5, -2.6, 7.2, 6.8

        def G(x, y):
            return np.array([GX0 + x / XM * GW, GY0 + y / YM * GH, 0])
        axes = VGroup(Line(G(0, 0), G(XM, 0), color=DIM, stroke_width=2), Line(G(0, 0), G(0, YM), color=DIM, stroke_width=2))
        xl = VGroup(*[T(str(v), 18, DIM).next_to(G(v, 0), DOWN, buff=0.1) for v in (0, 250, 500, 750, 1000)])
        yl = VGroup(*[T(str(v), 18, DIM).next_to(G(0, v), LEFT, buff=0.1) for v in (0, 50, 100, 150)])
        self.play(Create(axes), FadeIn(xl), FadeIn(yl), run_time=1.0)
        pts, c = [G(0, 0)], 0
        for x in range(2, XM + 1):
            if is_prime(x):
                pts += [G(x, c), G(x, c + 1)]
                c += 1
        pts.append(G(XM, c))
        stair = VMobject().set_points_as_corners(pts).set_stroke(GOLD, 3)
        cur = VMobject().set_points_smoothly([G(x, x / log(x)) for x in np.linspace(3, XM, 200)]).set_stroke(C2, 2.2, 0.9)
        pen = glow_dot(pts[0], GOLD, radius=0.05, halo=0.2)
        self.add(pen)
        self.play(Create(stair), MoveAlongPath(pen, stair), run_time=6.0, rate_func=linear)
        self.play(FadeOut(pen), run_time=0.3)
        m100 = VGroup(Dot(G(100, 25), color=GOLD, radius=0.07), T("π(100) = 25", 22, GOLD).next_to(G(100, 25), UP + RIGHT, buff=0.1))
        m1000 = VGroup(Dot(G(1000, 168), color=GOLD, radius=0.07), T("π(1000) = 168", 22, GOLD).next_to(G(1000, 168), LEFT, buff=0.25).shift(0.35 * UP))
        self.play(FadeIn(m100), FadeIn(m1000), run_time=0.8)
        self.play(Create(cur), run_time=3.0)
        lab = T("x / ln x", 26, C2).move_to(G(780, 85))
        self.play(FadeIn(lab), run_time=0.5)
        F1 = X("{p|π(x)} {ap|≈} {f|x//ln x}", 54, cols={"p": GOLD, "f": C2}).move_to([0, EQ_Y - 0.6, 0])
        self.play(FadeIn(F1), run_time=0.8)
        tag = step_tag("định lý số nguyên tố (Hadamard, de la Vallée Poussin, 1896)", TAG_Y - 0.55)
        self.play(FadeIn(tag), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt", GOLD)
        lines = VGroup(
            X("{a|1.} {N|N} {eq|=} {p|p_{1} p_{2} ⋯ p_{n}} {pl|+} {one|1}", 44, cols={"p": C1, "one": RED}),
            X("{a|2.} {N|N} {ch|chia mỗi} {p|p_{i}} {du|dư} {one|1}", 44, cols={"p": C3, "one": RED}),
            X("{a|3.} {q|ước nguyên tố nhỏ nhất của N} {imp|⇒} {n|số mới}", 40, cols={"q": C6, "n": MINT}),
        )
        for ln in lines:
            fitw(ln, 8.0)
        lines.arrange(DOWN, buff=0.75, aligned_edge=LEFT).move_to([0, VIS_Y, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=0.2 * UP) for l in lines], lag_ratio=0.6), run_time=3.0)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn", GOLD)
        Pz = X("{p|2·3·5·7·11·13·17} {pl|+} {one|1} {eq|=} {n|510511}", 42, cols={"p": C2, "one": RED, "n": GOLD}).move_to([0, EQ_Y, 0])
        fitw(Pz, 8.2)
        self.play(FadeIn(Pz, shift=0.2 * UP), run_time=1.0)
        qq = para("Số nguyên tố? Nếu không, ước nguyên tố nhỏ nhất là bao nhiêu?", 28, INK, y=TAG_Y)
        self.play(FadeIn(qq), run_time=0.6)
        self.play(Indicate(Pz["n"], color=GOLD), run_time=1.2)
        self.hold(e)
        self.beat("end")
        self.wait(1.0)
