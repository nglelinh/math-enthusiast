"""Reel pearl-backdoor-simpson (chương 9, bài 09_11 Pearl).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching pearl_backdoor.py PearlBackdoor
Bảng 700 bệnh nhân của bài (sỏi nhỏ/lớn, A/B):  gộp thô A 78,0% < B 82,6%;  từng tầng A > B;
p(Y|do(x)) = Σ_{z} p(Y|x,z) p(z):  do(A) = 83,3%,  do(B) = 77,9%.   Lời dẫn: vo_scripts_pearl_backdoor.py.
"""
from fractions import Fraction as Fr
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_pearl_backdoor import BEATS

# ---- kiểm chứng ----
cA = {0: (81, 87), 1: (192, 263)}
cB = {0: (234, 270), 1: (55, 80)}
rate = lambda t: Fr(t[0], t[1])
assert sum(t[1] for t in cA.values()) == 350 and sum(t[1] for t in cB.values()) == 350
sA = sum(t[0] for t in cA.values()); sB = sum(t[0] for t in cB.values())
assert (sA, sB) == (273, 289) and Fr(sA, 350) < Fr(sB, 350)
assert all(rate(cA[z]) > rate(cB[z]) for z in (0, 1))
assert [round(float(rate(cA[z])) * 100, 1) for z in (0, 1)] == [93.1, 73.0]
assert [round(float(rate(cB[z])) * 100, 1) for z in (0, 1)] == [86.7, 68.8]
pz = {0: Fr(357, 700), 1: Fr(343, 700)}
assert pz[0] == Fr(51, 100) and pz[1] == Fr(49, 100)
assert pz[0] == Fr(cA[0][1] + cB[0][1], 700)
doA = sum(rate(cA[z]) * pz[z] for z in (0, 1)); doB = sum(rate(cB[z]) * pz[z] for z in (0, 1))
assert round(float(doA) * 100, 1) == 83.3 and round(float(doB) * 100, 1) == 77.9 and doA > doB
obsA = sum(rate(cA[z]) * Fr(cA[z][1], 350) for z in (0, 1)); obsB = sum(rate(cB[z]) * Fr(cB[z][1], 350) for z in (0, 1))
assert obsA == Fr(sA, 350) and obsB == Fr(sB, 350)
assert [round(float(Fr(cA[1][1], 350)) * 100, 1), round(float(Fr(cB[1][1], 350)) * 100, 1)] == [75.1, 22.9]
assert round(float(Fr(8, 10) * rate(cA[0]) + Fr(2, 10) * rate(cA[1])) * 100, 1) == 89.1
assert round(float(Fr(3, 10) * rate(cB[0]) + Fr(7, 10) * rate(cB[1])) * 100, 1) == 74.1


def vn(v, d=1):
    return ("%.*f" % (d, v)).replace(".", ",")


class PearlBackdoor(BeatScene):
    TITLE = "Nghịch lý Simpson và hiệu chỉnh back-door"
    VO = {n: s for _, n, s in BEATS}

    def hbar(self, x0, y, val, color, label, w=4.6, h=0.55, size=26):
        wd = max(0.05, w * val / 100.0)
        b = Rectangle(width=wd, height=h, stroke_width=0, fill_color=color, fill_opacity=0.75).move_to([x0 + wd / 2, y, 0])
        t = T("%s%%" % vn(val), size, GOLD).move_to([x0 + wd + 0.7, y, 0])
        return VGroup(b, t), b

    def graph(self, y0=2.4, med=False):
        Zp = np.array([-1.7, y0 + 0.9, 0]); Xp = np.array([-2.4, y0 - 1.0, 0]); Yp = np.array([2.2, y0 - 1.0, 0])
        if med:
            Zp = np.array([0.0, y0 - 1.0, 0])
        nd = {}
        for k, p, c in (("Z", Zp, GOLD), ("X", Xp, C2), ("Y", Yp, C5)):
            nd[k] = VGroup(Circle(radius=0.42, stroke_color=c, stroke_width=3, fill_color=c, fill_opacity=0.18).move_to(p), T(k, 34, INK).move_to(p))
        return nd, Zp, Xp, Yp

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Hai phương pháp điều trị, 350 bệnh nhân mỗi bên")
        self.play(FadeIn(fitw(T("tỉ lệ khỏi bệnh, gộp tất cả", 30, SOFT), 8.0).move_to([0, 4.6, 0])), run_time=0.5)
        ga, ba = self.hbar(-3.4, 3.6, 78.0, C2, "A")
        gb, bb = self.hbar(-3.4, 2.6, 82.57, C5, "B")
        self.play(FadeIn(T("A", 32, C2).move_to([-3.9, 3.6, 0])), FadeIn(T("B", 32, C5).move_to([-3.9, 2.6, 0])), run_time=0.4)
        self.play(GrowFromEdge(ba, LEFT), FadeIn(ga[1]), run_time=1.0)
        self.play(GrowFromEdge(bb, LEFT), FadeIn(gb[1]), run_time=1.0)
        self.play(FadeIn(fitw(T("gộp: B hơn A  (82,6% > 78,0%)", 32, RED), 8.2).move_to([0, 1.4, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("chia theo kích thước sỏi:", 30, SOFT), 8.0).move_to([0, 0.3, 0])), run_time=0.5)
        rows = [("sỏi nhỏ", 93.1, 86.7, -1.0), ("sỏi lớn", 73.0, 68.8, -3.0)]
        for nm, a, b, y in rows:
            self.play(FadeIn(T(nm, 26, SOFT).move_to([-3.6, y, 0])), run_time=0.3)
            g1, bar1 = self.hbar(-2.4, y + 0.35, a, C2, "A", w=3.6, h=0.45, size=22)
            g2, bar2 = self.hbar(-2.4, y - 0.35, b, C5, "B", w=3.6, h=0.45, size=22)
            self.play(GrowFromEdge(bar1, LEFT), FadeIn(g1[1]), GrowFromEdge(bar2, LEFT), FadeIn(g2[1]), run_time=1.0)
            self.play(FadeIn(T("A hơn", 24, MINT).move_to([3.7, y, 0])), run_time=0.3)
        self.play(FadeIn(fitw(T("A thắng ở cả hai nhóm, mà thua khi gộp?", 32, GOLD), 8.2).move_to([0, -4.4, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- bảng ----------
        e = self.beat("table")
        self.cap("Vấn đề nằm ở mẫu số")
        XS = [-3.1, -0.4, 2.7]
        def trow(cells, y, cols, size=30):
            return VGroup(*[fitw(T(c, size, col), 2.7).move_to([x, y, 0]) for c, x, col in zip(cells, XS, cols)])
        hdr = trow(["", "A", "B"], 4.6, [SOFT, C2, C5], 32)
        self.play(FadeIn(hdr), run_time=0.4)
        tb = [trow(["sỏi nhỏ", "81/87", "234/270"], 3.5, [INK, INK, INK]), trow(["sỏi lớn", "192/263", "55/80"], 2.4, [INK, INK, INK]),
              trow(["gộp", "273/350", "289/350"], 1.3, [INK, RED, RED])]
        for r in tb:
            self.play(FadeIn(r, shift=0.1 * UP), run_time=0.7)
        self.play(Create(hl_box(tb[0][2])), Create(hl_box(tb[1][1])), run_time=0.6)
        self.play(FadeIn(fitw(T("A nhận 263/350 = 75,1% ca sỏi lớn (khó chữa)", 28, C2), 8.2).move_to([0, -0.4, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("B nhận 270/350 = 77,1% ca sỏi nhỏ (dễ chữa)", 28, C5), 8.2).move_to([0, -1.4, 0])), run_time=0.6)
        # thanh thành phần
        for k, (nm, big, col, y) in enumerate((("A", 263, C2, -2.9), ("B", 80, C5, -4.2))):
            small = 350 - big
            w = 6.0
            b1 = Rectangle(width=w * small / 350, height=0.55, stroke_width=0, fill_color=MINT, fill_opacity=0.6).move_to([-3.0 + w * small / 700, y, 0])
            b2 = Rectangle(width=w * big / 350, height=0.55, stroke_width=0, fill_color=RED, fill_opacity=0.6).move_to([-3.0 + w * small / 350 + w * big / 700, y, 0])
            self.play(FadeIn(T(nm, 28, col).move_to([-3.6, y, 0])), GrowFromEdge(b1, LEFT), GrowFromEdge(b2, LEFT), run_time=0.9)
        self.play(FadeIn(fitw(T("xanh: sỏi nhỏ    đỏ: sỏi lớn", 24, SOFT), 8.0).move_to([0, -5.2, 0])), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- đồ thị ----------
        e = self.beat("graph")
        self.cap("Đồ thị nhân quả: Z gây nhiễu")
        nd, Zp, Xp, Yp = self.graph(3.0)
        self.play(*[FadeIn(v, scale=0.5) for v in nd.values()], run_time=0.8)
        self.play(FadeIn(T("kích thước sỏi", 24, GOLD).move_to(Zp + np.array([0, 0.75, 0]))), FadeIn(T("phương pháp", 24, C2).move_to(Xp + np.array([0, -0.75, 0]))), FadeIn(T("kết quả", 24, C5).move_to(Yp + np.array([0, -0.75, 0]))), run_time=0.5)
        a1 = Arrow(Zp + np.array([-0.15, -0.45, 0]), Xp + np.array([0.2, 0.45, 0]), buff=0.0, color=GOLD, stroke_width=4)
        a2 = Arrow(Zp + np.array([0.45, -0.1, 0]), Yp + np.array([-0.3, 0.38, 0]), buff=0.0, color=GOLD, stroke_width=4)
        a3 = Arrow(Xp + np.array([0.45, 0, 0]), Yp + np.array([-0.45, 0, 0]), buff=0.0, color=C2, stroke_width=4)
        self.play(GrowArrow(a1), GrowArrow(a2), GrowArrow(a3), run_time=1.2)
        self.play(FadeIn(fitw(T("quan sát X = A: chọn nhóm sỏi lớn", 28, RED), 8.2).move_to([0, 0.2, 0])), flash(Xp, RED), run_time=0.6)
        self.play(FadeIn(fitw(T("can thiệp do(X = A): cắt mũi tên Z → X", 28, MINT), 8.2).move_to([0, -0.8, 0])), run_time=0.6)
        cut = Cross(a1, stroke_color=RED, stroke_width=6).scale(1.2)
        self.play(Create(cut), a1.animate.set_opacity(0.15), run_time=0.8)
        pz_ = VGroup(T("p(Z = nhỏ) = 51%", 30, MINT).move_to([-1.6, -2.4, 0]), T("p(Z = lớn) = 49%", 30, GOLD).move_to([-1.6, -3.3, 0]))
        self.play(FadeIn(pz_), run_time=0.6)
        self.play(FadeIn(fitw(T("Z trở lại phân bố tự nhiên của toàn dân", 28, SOFT), 8.2).move_to([0, -4.5, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- công thức ----------
        e = self.beat("formula")
        self.cap("Back-door: thay trọng số p(z | x) bằng p(z)")
        F0 = X("{a|p(Y | x)} {eq|=} {b|Σ_{z} p(Y | x, z) p(z | x)}", 44, cols={"b": RED}).move_to([0, 4.4, 0])
        fitw(F0, 7.6).move_to([0, 4.4, 0])
        self.play(FadeIn(F0), run_time=0.9)
        self.play(FadeIn(fitw(T("quan sát: trọng số lệch theo x", 26, RED), 8.0).move_to([0, 3.4, 0])), run_time=0.4)
        F1 = X("{a|p(Y | do(x))} {eq|=} {b|Σ_{z} p(Y | x, z) p(z)}", 44, cols={"b": MINT}).move_to([0, 0.7, 0])
        fitw(F1, 7.6).move_to([0, 0.7, 0])
        F0b = F0.copy(); self.add(F0b)
        self.play(FadeIn(step_tag("cắt Z → X: z độc lập với x", 2.4, SOFT, 26)), run_time=0.3)
        morph(self, F0b, F1, hl=["b"], rt=1.5)
        show_box(self, stmt_box(F1, "Công thức back-door"))
        self.play(FadeIn(fitw(T("p(Y | x, z): cơ chế sinh học, không đổi", 28, GOLD), 8.2).move_to([0, -1.3, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("p(z): quần thể thật", 28, MINT), 8.2).move_to([0, -2.3, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("điều kiện: Z chặn mọi đường back-door, không là hậu duệ của X", 24, DIM), 8.3).move_to([0, -3.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tính ----------
        e = self.beat("compute")
        self.cap("Tính với trọng số của toàn dân")
        K1 = X("{a|p(khỏi | do(A))} {eq|=} {b|0,51·0,931} {p|+} {c|0,49·0,730}", 40, cols={"a": C2}).move_to([0, 4.4, 0])
        fitw(K1, 8.4).move_to([0, 4.4, 0])
        self.play(FadeIn(K1), run_time=0.9)
        K2 = X("{a|p(khỏi | do(A))} {eq|≈} {b|0,475} {p|+} {c|0,358} {eq2|=} {d|83,3%}", 40, cols={"a": C2, "d": GOLD}).move_to([0, 2.7, 0])
        fitw(K2, 8.4).move_to([0, 2.7, 0])
        K1b = K1.copy(); self.add(K1b)
        morph(self, K1b, K2, hl=["d"], rt=1.3)
        L1 = X("{a|p(khỏi | do(B))} {eq|=} {b|0,51·0,867} {p|+} {c|0,49·0,688}", 40, cols={"a": C5}).move_to([0, 0.7, 0])
        fitw(L1, 8.4).move_to([0, 0.7, 0])
        self.play(FadeIn(L1), run_time=0.9)
        L2 = X("{a|p(khỏi | do(B))} {eq|≈} {b|0,442} {p|+} {c|0,337} {eq2|=} {d|77,9%}", 40, cols={"a": C5, "d": GOLD}).move_to([0, -1.0, 0])
        fitw(L2, 8.4).move_to([0, -1.0, 0])
        L1b = L1.copy(); self.add(L1b)
        morph(self, L1b, L2, hl=["d"], rt=1.3)
        gA, bA = self.hbar(-3.4, -2.9, 83.26, C2, "A")
        gB, bB = self.hbar(-3.4, -3.9, 77.89, C5, "B")
        self.play(FadeIn(T("A", 30, C2).move_to([-3.9, -2.9, 0])), FadeIn(T("B", 30, C5).move_to([-3.9, -3.9, 0])), GrowFromEdge(bA, LEFT), FadeIn(gA[1]), GrowFromEdge(bB, LEFT), FadeIn(gB[1]), run_time=1.2)
        ff = fitw(T("A thực sự hiệu quả hơn B", 32, MINT), 7.6).move_to([0, -5.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Kết luận nhân quả"))
        self.hold(e)
        self.clear_stage()

        # ---------- trọng số ----------
        e = self.beat("weights")
        self.cap("Trọng số quan sát lệch, trọng số do(·) thì không")
        hdr2 = T("tỉ lệ ca sỏi lớn", 30, SOFT).move_to([0, 4.6, 0])
        self.play(FadeIn(hdr2), run_time=0.4)
        items = [("dùng A", 75.1, C2), ("toàn dân", 49.0, GOLD), ("dùng B", 22.9, C5)]
        for i, (nm, v, c) in enumerate(items):
            y = 3.4 - 1.2 * i
            g, b = self.hbar(-2.4, y, v, c, nm, w=4.6)
            self.play(FadeIn(fitw(T(nm, 28, INK), 1.8).move_to([-3.6, y, 0])), GrowFromEdge(b, LEFT), FadeIn(g[1]), run_time=1.0)
        self.play(FadeIn(fitw(T("A bị dồn vào ca khó, B vào ca dễ", 30, RED), 8.2).move_to([0, -0.5, 0])), run_time=0.6)
        W0 = X("{a|p(Z = lớn | X)} {m|≠} {b|p(Z = lớn)}", 44, cols={"b": GOLD}).move_to([0, -1.9, 0])
        self.play(FadeIn(W0), run_time=0.7)
        W1 = X("{a|dùng p(Z) cho cả A và B}", 40, cols={"a": MINT}).move_to([0, -3.4, 0])
        self.play(FadeIn(W1), run_time=0.6)
        show_box(self, stmt_box(W1, "So sánh công bằng"))
        self.hold(e)
        self.clear_stage()

        # ---------- quần thể ----------
        e = self.beat("population")
        self.cap("Tác động can thiệp phụ thuộc quần thể")
        P0 = X("{a|p(Z = nhỏ)} {eq|=} {b|80%}{c|,} {d|p(Z = lớn)} {eq2|=} {f|20%}", 40, cols={"b": MINT, "f": GOLD}).move_to([0, 4.5, 0])
        fitw(P0, 8.4).move_to([0, 4.5, 0])
        self.play(FadeIn(P0), run_time=0.8)
        P1 = X("{a|p(khỏi | do(A))} {eq|=} {b|0,8·93,1%} {p|+} {c|0,2·73,0%}", 40, cols={"a": C2}).move_to([0, 2.8, 0])
        fitw(P1, 8.4).move_to([0, 2.8, 0])
        self.play(FadeIn(P1), run_time=0.8)
        P2 = X("{a|p(khỏi | do(A))} {eq|=} {b|74,5%} {p|+} {c|14,6%} {eq2|=} {d|89,1%}", 40, cols={"a": C2, "d": GOLD}).move_to([0, 1.0, 0])
        fitw(P2, 8.4).move_to([0, 1.0, 0])
        P1b = P1.copy(); self.add(P1b)
        morph(self, P1b, P2, hl=["d"], rt=1.3)
        show_box(self, stmt_box(P2, "Quần thể khác, kết quả khác"))
        cmp_ = VGroup(T("51% / 49%  ⇒  83,3%", 32, SOFT).move_to([0, -1.6, 0]), T("80% / 20%  ⇒  89,1%", 32, GOLD).move_to([0, -2.7, 0]))
        self.play(FadeIn(cmp_), run_time=0.7)
        self.play(FadeIn(fitw(T("hiệu quả từng tầng p(Y | x, z) giữ nguyên", 28, MINT), 8.2).move_to([0, -4.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- biến trung gian ----------
        e = self.beat("mediator")
        self.cap("Cùng bảng số, đồ thị khác, quyết định khác")
        nd, Zp, Xp, Yp = self.graph(3.0, med=True)
        Xp2 = np.array([-2.4, 2.0, 0]); Yp2 = np.array([2.4, 2.0, 0]); Zp2 = np.array([0.0, 2.0, 0])
        nd2 = {}
        for k, p, c in (("X", Xp2, C2), ("Z", Zp2, GOLD), ("Y", Yp2, C5)):
            nd2[k] = VGroup(Circle(radius=0.42, stroke_color=c, stroke_width=3, fill_color=c, fill_opacity=0.18).move_to(p), T(k, 34, INK).move_to(p))
        self.play(*[FadeIn(v, scale=0.5) for v in nd2.values()], run_time=0.8)
        self.play(FadeIn(T("thuốc", 24, C2).move_to(Xp2 + np.array([0, -0.75, 0]))), FadeIn(T("huyết áp sau thuốc", 22, GOLD).move_to(Zp2 + np.array([0, -0.75, 0]))), FadeIn(T("kết quả", 24, C5).move_to(Yp2 + np.array([0, -0.75, 0]))), run_time=0.5)
        b1 = Arrow(Xp2 + np.array([0.45, 0, 0]), Zp2 + np.array([-0.45, 0, 0]), buff=0, color=C2, stroke_width=4)
        b2 = Arrow(Zp2 + np.array([0.45, 0, 0]), Yp2 + np.array([-0.45, 0, 0]), buff=0, color=GOLD, stroke_width=4)
        self.play(GrowArrow(b1), GrowArrow(b2), run_time=0.9)
        self.play(FadeIn(fitw(T("X → Z → Y: Z nằm trên đường tác động", 30, INK), 8.2).move_to([0, 0.2, 0])), run_time=0.6)
        self.play(Create(SurroundingRectangle(nd2["Z"], color=RED, buff=0.12, stroke_width=4)), run_time=0.5)
        bl = fitw(T("điều chỉnh theo Z chặn mất tác dụng của thuốc", 30, RED), 8.2).move_to([0, -1.2, 0])
        self.play(FadeIn(bl), run_time=0.6)
        self.play(FadeIn(fitw(T("đồ thị cũ: Z → X, Z → Y ⇒ cần điều chỉnh Z", 28, MINT), 8.2).move_to([0, -2.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("đồ thị mới: X → Z → Y ⇒ không điều chỉnh Z", 28, RED), 8.2).move_to([0, -3.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("gộp thô có thể đảo ngược so với từng tầng", SOFT), ("do(X): cắt mũi tên Z → X", GOLD),
               ("Σ p(Y | x, z) p(z) theo z: trọng số toàn dân", MINT), ("điều chỉnh sai biến cũng gây hại", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.4, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[2], "Back-door"), 0.5)
        show_box(self, stmt_box(grp[3], "Cảnh báo"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("p(nhỏ) = 30%, p(lớn) = 70%", 36, GOLD, y=-3.0), para("p(khỏi | do(B)) = ?", 34, INK, y=-4.2))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
