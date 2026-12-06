"""Reel subset-sum-verify (chương 6, bài 06_07 Độ phức tạp).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching subset_sum_verify.py SubsetSumVerify
Tổng tập con: A = 14 9 23 7 31 18 5 26, mục tiêu 90 (nghiệm duy nhất: 14+9+23+18+26).
Kiểm tra ≈ n phép cộng; vét cạn 2^n; chia đôi 2·2^(n/2); quy hoạch động n·T ô.   Lời dẫn: vo_scripts_subset_sum_verify.py.
"""
from itertools import combinations
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_subset_sum_verify import BEATS

A = [14, 9, 23, 7, 31, 18, 5, 26]
TARGET = 90
SOLS = [m for m in range(256) if sum(A[i] for i in range(8) if m >> i & 1) == TARGET]
assert len(SOLS) == 1
SOL = SOLS[0]
SOLSET = [i for i in range(8) if SOL >> i & 1]
assert [A[i] for i in SOLSET] == [14, 9, 23, 18, 26] and sum(A[i] for i in SOLSET) == 90
assert [2 ** n for n in (8, 16)] == [256, 65536] and 2 ** 30 == 1073741824
SEC = lambda n: 2 ** n / 1e9
assert round(SEC(30), 2) == 1.07 and round(SEC(40) / 60, 1) == 18.3
assert round(SEC(50) / 86400, 1) == 13.0 and round(SEC(60) / (365.25 * 86400), 1) == 36.5
LEFT, RIGHT = A[:4], A[4:]
LS = sorted(sum(LEFT[i] for i in range(4) if m >> i & 1) for m in range(16))
RS = sorted(sum(RIGHT[i] for i in range(4) if m >> i & 1) for m in range(16))
PAIRS = [(l, r) for l in LS for r in RS if l + r == TARGET]
assert PAIRS == [(46, 44)] and 2 * 16 < 256
assert 2 * 2 ** 30 == 2 ** 31 == 2147483648
reach = {0}
ROWS = [sorted(reach)]
for a in A:
    reach = reach | {s + a for s in reach if s + a <= TARGET}
    ROWS.append(sorted(reach))
assert TARGET in reach and len(A) * (TARGET + 1) == 728


def vn(v, d=1):
    return ("%.*f" % (d, v)).replace(".", ",")


class SubsetSumVerify(BeatScene):
    TITLE = "Kiểm tra thì nhanh, tìm thì chậm"
    VO = {n: s for _, n, s in BEATS}

    def tiles(self, y, xs=None, size=30, w=0.88):
        g = VGroup()
        for i, a in enumerate(A):
            x = -3.5 + i * 1.0
            r = RoundedRectangle(width=w, height=0.8, corner_radius=0.12, stroke_color=DIM, stroke_width=2,
                                 fill_color=DIM, fill_opacity=0.12).move_to([x, y, 0])
            t = T(str(a), size, INK).move_to([x, y, 0])
            g.add(VGroup(r, t))
        return g

    def set_on(self, tiles, mask, col=GOLD):
        anims = []
        for i, tl in enumerate(tiles):
            on = bool(mask >> i & 1)
            anims.append(tl[0].animate.set_fill(col if on else DIM, opacity=0.55 if on else 0.12).set_stroke(col if on else DIM))
        return anims

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Có tập con nào có tổng đúng 90?")
        tl = self.tiles(3.4)
        self.play(FadeIn(tl, lag_ratio=0.1), run_time=1.2)
        self.play(FadeIn(T("mục tiêu: 90", 36, GOLD).move_to([0, 2.1, 0])), run_time=0.5)
        self.play(FadeIn(fitw(T("ai đó đưa đáp án: 14, 9, 23, 18, 26", 30, MINT), 8.2).move_to([0, 1.0, 0])), run_time=0.6)
        self.play(*self.set_on(tl, SOL, MINT), run_time=0.8)
        ans = [A[i] for i in SOLSET]
        s = ans[0]
        cur = T("%d" % s, 36, INK).move_to([0, -0.3, 0])
        self.play(FadeIn(cur), run_time=0.4)
        for a in ans[1:]:
            nxt = T("%d + %d = %d" % (s, a, s + a), 36, INK).move_to([0, -0.3, 0])
            s += a
            self.play(Transform(cur, nxt), run_time=0.5)
            self.wait(0.5)
        assert s == 90
        self.play(Create(hl_box(cur)), run_time=0.5)
        self.play(FadeIn(fitw(T("5 số, 4 phép cộng: kiểm tra nhanh", 34, GOLD), 8.2).move_to([0, -1.7, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("nhưng tự tìm ra đáp án thì sao?", 34, RED), 8.2).move_to([0, -3.1, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- vét cạn ----------
        e = self.beat("brute")
        self.cap("Vét cạn: thử mọi tập con, 2⁸ = 256")
        tl = self.tiles(3.6)
        self.play(FadeIn(tl), run_time=0.6)
        bits = T("", 30, SOFT)
        counter = T("tập số 0 / 255", 32, GOLD).move_to([0, 1.8, 0])
        self.play(FadeIn(counter), run_time=0.4)
        step = max(1, (SOL - 14) // 40)
        idxs = list(range(14)) + list(range(14, SOL, step)) + [SOL]
        sumtxt = T("tổng = 0", 40, INK).move_to([0, 0.5, 0])
        self.add(sumtxt)
        bt = T("00000000", 32, SOFT).move_to([0, 2.6, 0])
        self.add(bt)
        for k, m in enumerate(idxs):
            tot = sum(A[i] for i in range(8) if m >> i & 1)
            ok = tot == TARGET
            col = MINT if ok else GOLD
            ns = T("tổng = %d" % tot, 40, MINT if ok else (RED if tot > TARGET else INK)).move_to([0, 0.5, 0])
            nc = T("tập số %d / 255" % m, 32, GOLD).move_to([0, 1.8, 0])
            nb = T("".join("1" if m >> (7 - j) & 1 else "0" for j in range(8))[::-1], 32, SOFT).move_to([0, 2.6, 0])
            self.remove(sumtxt, counter, bt)
            sumtxt, counter, bt = ns, nc, nb
            self.add(sumtxt, counter, bt)
            self.set_on(tl, m, col)
            for i, t_ in enumerate(tl):
                on = bool(m >> i & 1)
                t_[0].set_fill(col if on else DIM, opacity=0.55 if on else 0.12).set_stroke(col if on else DIM)
            self.wait(0.38 if k < 14 else 0.14)
        assert sum(A[i] for i in range(8) if SOL >> i & 1) == TARGET
        self.play(Create(hl_box(sumtxt, MINT)), run_time=0.5)
        self.play(FadeIn(fitw(T("tìm thấy ở tập số %d" % SOL, 32, MINT), 8.2).move_to([0, -0.8, 0])), run_time=0.5)
        self.play(FadeIn(fitw(T("mỗi số thêm vào: số tập con nhân đôi", 30, RED), 8.2).move_to([0, -2.2, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("n số  ⇒  2ⁿ tập con", 40, GOLD), 8.2).move_to([0, -3.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tăng trưởng ----------
        e = self.beat("growth")
        self.cap("Thêm số: thời gian tìm tăng gấp đôi")
        rows = [(8, "256", "tức thì"), (16, "65 536", "0,07 ms"), (30, "1,07·10⁹", "1,1 giây"),
                (40, "1,10·10¹²", "18 phút"), (50, "1,13·10¹⁵", "13 ngày"), (60, "1,15·10¹⁸", "36,5 năm")]
        XS = [-3.2, -0.5, 2.6]
        hd = VGroup(*[fitw(T(c, 26, col), 2.6).move_to([x, 4.5, 0]) for c, x, col in zip(["n số", "2ⁿ tập con", "thời gian"], XS, [SOFT, GOLD, MINT])])
        self.play(FadeIn(hd), run_time=0.4)
        import math
        for k, (n, c2, tm) in enumerate(rows):
            y = 3.5 - 0.95 * k
            col = INK if n < 40 else RED
            r = VGroup(*[fitw(T(c, 30, col2), 2.6).move_to([x, y, 0]) for c, x, col2 in zip([str(n), c2, tm], XS, [INK, GOLD, col])])
            self.play(FadeIn(r, shift=0.1 * UP), run_time=0.7)
            self.wait(0.8)
        assert [round(SEC(n), 8) for n in (16,)] == [round(65536 / 1e9, 8)]
        self.play(FadeIn(fitw(T("kiểm tra một đáp án: chỉ khoảng n phép cộng", 30, MINT), 8.2).move_to([0, -2.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("n = 60:  60 phép cộng so với 10¹⁸ phép thử", 30, GOLD), 8.2).move_to([0, -3.7, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- chia đôi ----------
        e = self.beat("meet")
        self.cap("Chia đôi: gặp nhau ở giữa")
        tl = self.tiles(4.4, size=26, w=0.8)
        self.play(FadeIn(tl), run_time=0.6)
        bl = Brace(VGroup(*[tl[i] for i in range(4)]), DOWN, color=C2, buff=0.1)
        br = Brace(VGroup(*[tl[i] for i in range(4, 8)]), DOWN, color=C5, buff=0.1)
        self.play(GrowFromCenter(bl), GrowFromCenter(br), run_time=0.6)
        self.play(FadeIn(T("trái: 16 tổng", 24, C2).move_to([-2.0, 3.0, 0])), FadeIn(T("phải: 16 tổng", 24, C5).move_to([2.0, 3.0, 0])), run_time=0.5)

        def grid(vals, y0, col):
            g = VGroup()
            for k, v in enumerate(vals):
                x = -3.5 + (k % 8) * 1.0
                y = y0 - 0.65 * (k // 8)
                g.add(T(str(v), 26, col).move_to([x, y, 0]))
            return g
        gl = grid(LS, 2.3, C2)
        self.play(FadeIn(T("tổng trái (đã sắp xếp)", 24, C2).move_to([0, 2.9 - 0.0, 0])) if False else FadeIn(gl), run_time=0.8)
        RNEED = [TARGET - r for r in RS[::-1]]
        gr = grid(RS, 0.2, C5)
        self.play(FadeIn(gr), run_time=0.8)
        self.play(FadeIn(fitw(T("tìm tổng trái + tổng phải = 90", 30, GOLD), 8.2).move_to([0, -1.7, 0])), run_time=0.6)
        li = LS.index(46); ri = RS.index(44)
        b1 = hl_box(gl[li], MINT); b2 = hl_box(gr[ri], MINT)
        self.play(Create(b1), Create(b2), run_time=0.7)
        self.play(FadeIn(fitw(T("14 + 9 + 23 = 46     18 + 26 = 44", 30, INK), 8.2).move_to([0, -2.7, 0])), run_time=0.6)
        ff = fitw(T("46 + 44 = 90", 44, MINT), 8.0).move_to([0, -3.8, 0])
        self.play(FadeIn(ff), run_time=0.5)
        self.play(FadeIn(fitw(T("32 tổng thay vì 256;  n = 60: khoảng 2³¹ phép, nhớ 2³⁰ tổng", 24, SOFT), 8.4).move_to([0, -5.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- quy hoạch động ----------
        e = self.beat("dp")
        self.cap("Số nhỏ: quy hoạch động theo tổng đạt được")
        x0, x1 = -4.0, 4.0
        px = lambda v: x0 + (x1 - x0) * v / TARGET
        self.play(FadeIn(T("0", 22, DIM).move_to([px(0), 4.9, 0])), FadeIn(T("90", 22, GOLD).move_to([px(90), 4.9, 0])), run_time=0.4)
        shown = []
        for k, row in enumerate(ROWS):
            y = 4.4 - 0.55 * k
            dots = VGroup(*[Dot([px(v), y, 0], radius=0.045, color=(GOLD if v == TARGET else C2)) for v in row])
            lab = T(("thêm số %d" % A[k - 1]) if k else "chỉ có tổng 0", 28, SOFT).move_to([0, -0.7, 0])
            if k == 0:
                self.play(FadeIn(dots), FadeIn(lab), run_time=0.6)
                prev = lab
                shown.append(dots)
                self.wait(0.5)
                continue
            self.play(FadeIn(dots), Transform(prev, lab), run_time=0.6)
            shown.append(dots)
            self.wait(0.5)
        self.play(FadeIn(fitw(T("tổng 90 đạt được ở hàng cuối", 30, GOLD), 8.2).move_to([0, -1.7, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("8 số × 91 ô = 728 ô", 36, MINT), 8.2).move_to([0, -2.7, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("số có 60 chữ số: bảng có 10⁶⁰ ô", 32, RED), 8.2).move_to([0, -3.7, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("thước đo là độ dài đầu vào, không phải độ lớn của số", 26, SOFT), 8.2).move_to([0, -4.7, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- NP ----------
        e = self.beat("np")
        self.cap("Lớp NP")
        d1 = para("đáp án đúng có chứng chỉ kiểm tra được nhanh", 34, INK, y=3.2, w=8.0)
        self.play(FadeIn(d1), run_time=0.7)
        show_box(self, stmt_box(d1, "Định nghĩa (NP)"))
        d2 = para("Tổng tập con ∈ NP", 40, MINT, y=1.2, w=8.0)
        self.play(FadeIn(d2), run_time=0.7)
        d3 = para("P = NP ?", 60, GOLD, y=-0.8, w=8.0)
        self.play(FadeIn(d3), run_time=0.7)
        self.play(FadeIn(fitw(T("kiểm tra nhanh ⇒ tìm được nhanh?", 32, SOFT), 8.2).move_to([0, -2.4, 0])), run_time=0.6)
        d4 = para("chưa ai chứng minh được", 36, RED, y=-3.6, w=8.0)
        self.play(FadeIn(d4), run_time=0.6)
        show_box(self, stmt_box(d3, "Bài toán mở"), 0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("kiểm tra một đáp án: khoảng n phép", MINT), ("vét cạn: 2ⁿ phép", RED), ("chia đôi: 2·2ⁿ/² phép, vẫn là hàm mũ", GOLD), ("chưa biết có thuật toán đa thức hay không", SOFT)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Vét cạn"), 0.5)
        show_box(self, stmt_box(grp[0], "Chứng chỉ"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("n = 40 số, 10⁹ phép thử mỗi giây", 36, GOLD, y=-3.2), para("vét cạn mất bao lâu?", 36, INK, y=-4.4))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
