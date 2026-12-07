"""Reel equality-fingerprint-yao (chương 9, bài 09_08 Yao).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching equality_fingerprint.py EqualityFingerprint
Độ phức tạp giao tiếp của EQ: tất định cần n bit (ma trận đơn vị hạng đủ); ngẫu nhiên: gửi (p, x mod p),
p nguyên tố < 10⁴ (1229 số), sai ≤ 21/1229.   Lời dẫn: vo_scripts_equality_fingerprint.py.
"""
import random
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_equality_fingerprint import BEATS


def primes_below(N):
    s = bytearray([1]) * N; s[0] = s[1] = 0
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(N) if s[i]]


PS = primes_below(10000)
assert len(PS) == 1229 and max(PS).bit_length() == 14
prod, K = 1, 0
for q in PS:
    if prod * q < 2 ** 100: prod *= q; K += 1
    else: break
assert K == 21  # tích 22 số nguyên tố đầu ≥ 2^100
# cận tệ nhất đạt được: x − y = tích 21 số nguyên tố đầu
rnd = random.Random(7)
X = rnd.getrandbits(99) | (1 << 98)
Yw = X + prod
assert Yw < 2 ** 100 and sum(1 for q in PS if (Yw - X) % q == 0) == K
ERR = K / len(PS)
assert 0.017 < ERR < 0.0172 and ERR ** 3 < 5e-6
Y1 = X ^ (1 << 37)  # khác đúng 1 bit
TR = []
for t in range(12):
    q = rnd.choice(PS)
    TR.append((q, X % q, Y1 % q))
assert all(a != b for _, a, b in TR)
assert np.linalg.matrix_rank(np.eye(8)) == 8
P6 = primes_below(1000000)
assert len(P6) == 78498 and max(P6).bit_length() == 20


class EqualityFingerprint(BeatScene):
    TITLE = "Hai chuỗi có bằng nhau? Đếm từng bit"
    VO = {n: s for _, n, s in BEATS}

    def bits(self, v, cx, cy, col):
        g = VGroup()
        for k in range(100):
            b = (v >> (99 - k)) & 1
            r, c = divmod(k, 10)
            g.add(Square(0.22, stroke_width=1, stroke_color=DIM, fill_color=col if b else BLACK, fill_opacity=0.9 if b else 0.3).move_to([cx - 1.08 + 0.24 * c, cy + 1.08 - 0.24 * r, 0]))
        return g

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Alice và Bob, mỗi người 100 bit")
        A = self.bits(X, -2.4, 2.6, C2); B = self.bits(Y1, 2.4, 2.6, C5)
        la = T("Alice: x", 30, C2).move_to([-2.4, 4.4, 0]); lb = T("Bob: y", 30, C5).move_to([2.4, 4.4, 0])
        self.play(FadeIn(A, lag_ratio=0.01), FadeIn(B, lag_ratio=0.01), FadeIn(la), FadeIn(lb), run_time=1.6)
        self.play(FadeIn(fitw(T("x = y ?", 44, GOLD), 6.0).move_to([0, 0.2, 0])), run_time=0.6)
        cnt = T("đã gửi 0 bit", 32, MINT).move_to([0, -1.2, 0]); self.add(cnt)
        for k in range(0, 100, 10):
            pkt = VGroup(*[A[j].copy() for j in range(k, k + 10)])
            self.play(pkt.animate.shift(4.8 * RIGHT).set_opacity(0), Transform(cnt, T("đã gửi %d bit" % (k + 10), 32, MINT).move_to([0, -1.2, 0])), run_time=0.45)
            self.remove(pkt)
        ff = fitw(T("cách đơn giản: gửi cả 100 bit", 34, GOLD), 8.0).move_to([0, -2.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        self.play(FadeIn(fitw(T("tài nguyên = số bit truyền đi", 30, SOFT), 8.2).move_to([0, -3.8, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- det ----------
        e = self.beat("det")
        self.cap("Tất định: không tránh được n bit")
        c = 0.7; x0, y0 = -2.45, 4.2
        cells = VGroup()
        for i in range(8):
            for j in range(8):
                cells.add(Square(c * 0.92, stroke_width=1, stroke_color=DIM, fill_color=GOLD if i == j else BLACK, fill_opacity=0.0 if i != j else 0.0).move_to([x0 + c * j, y0 - c * i, 0]))
        self.play(FadeIn(cells, lag_ratio=0.01), run_time=1.0)
        hdr = VGroup(*[T(format(j, "03b"), 16, SOFT).move_to([x0 + c * j, y0 + 0.55, 0]) for j in range(8)], *[T(format(i, "03b"), 16, SOFT).move_to([x0 - 0.7, y0 - c * i, 0]) for i in range(8)])
        self.play(FadeIn(hdr), run_time=0.6)
        for i in range(8):
            self.play(cells[9 * i].animate.set_fill(GOLD, opacity=0.85), run_time=0.3)
        self.play(FadeIn(fitw(T("bảng EQ (n = 3) = ma trận đơn vị 8 × 8, hạng 8", 28, INK), 8.2).move_to([0, -1.6, 0])), run_time=0.6)
        ff = fitw(T("giao thức tất định cần ≥ n bit", 38, GOLD), 7.6).move_to([0, -3.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Cận dưới hạng"))
        self.hold(e)
        self.clear_stage()

        # ---------- fingerprint ----------
        e = self.beat("finger")
        self.cap("Ngẫu nhiên: gửi dấu vân tay x mod p")
        q0, ax, by = TR[0]
        al = RoundedRectangle(width=3.2, height=1.6, corner_radius=0.2, stroke_color=C2).move_to([-2.5, 3.6, 0])
        bo = RoundedRectangle(width=3.2, height=1.6, corner_radius=0.2, stroke_color=C5).move_to([2.5, 3.6, 0])
        self.play(FadeIn(al), FadeIn(bo), FadeIn(T("Alice", 30, C2).move_to(al)), FadeIn(T("Bob", 30, C5).move_to(bo)), run_time=0.8)
        s1 = fitw(T("1. chọn ngẫu nhiên p nguyên tố < 10 000:  p = %d" % q0, 28, INK), 8.2).move_to([0, 2.0, 0])
        self.play(FadeIn(s1), run_time=0.7)
        s2 = fitw(T("2. gửi (p, x mod p) = (%d, %d)" % (q0, ax), 30, C2), 8.2).move_to([0, 0.9, 0])
        self.play(FadeIn(s2), run_time=0.7)
        pk = RoundedRectangle(width=1.4, height=0.6, corner_radius=0.15, stroke_color=GOLD, fill_color=GOLD, fill_opacity=0.35).move_to(al.get_right() + 0.5 * RIGHT)
        self.play(FadeIn(pk), run_time=0.3)
        self.play(pk.animate.move_to(bo.get_left() + 0.5 * LEFT), run_time=1.2)
        s3 = fitw(T("3. Bob tính y mod p = %d  ≠ %d  ⇒  khác nhau" % (by, ax), 30, C5), 8.2).move_to([0, -0.2, 0])
        self.play(FadeIn(s3), run_time=0.7)
        ff = fitw(T("14 + 14 = 28 bit thay vì 100", 38, GOLD), 7.6).move_to([0, -1.8, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Dấu vân tay"))
        self.play(FadeIn(fitw(T("vân tay khác ⇒ chắc chắn x ≠ y", 30, MINT), 8.2).move_to([0, -3.3, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- trials ----------
        e = self.beat("trials")
        self.cap("x và y khác nhau đúng 1 bit: 12 lần thử")
        hd = VGroup(T("p", 26, SOFT).move_to([-2.6, 4.3, 0]), T("x mod p", 26, C2).move_to([-0.4, 4.3, 0]), T("y mod p", 26, C5).move_to([1.8, 4.3, 0]))
        self.play(FadeIn(hd), run_time=0.5)
        for k, (q, a, b) in enumerate(TR):
            y = 3.6 - 0.62 * k
            row = VGroup(T(str(q), 24, INK).move_to([-2.6, y, 0]), T(str(a), 24, C2).move_to([-0.4, y, 0]), T(str(b), 24, C5).move_to([1.8, y, 0]), T("✓", 26, MINT).move_to([3.5, y, 0]))
            self.play(FadeIn(row, shift=0.1 * UP), run_time=0.45)
        self.play(FadeIn(fitw(T("12 / 12 lần phát hiện x ≠ y", 34, MINT), 8.0).move_to([0, -4.2, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- error ----------
        e = self.beat("error")
        self.cap("Khi nào sai? Khi p chia hết x − y")
        cols, sz = 36, 0.2
        dots = VGroup()
        bad = set(PS[:K])
        for k, q in enumerate(PS):
            r, cc = divmod(k, cols)
            dots.add(Dot([-3.5 + sz * cc, 4.3 - sz * r, 0], radius=0.06, color=DIM))
        self.play(FadeIn(dots, lag_ratio=0.0005), run_time=1.5)
        self.play(FadeIn(fitw(T("1229 số nguyên tố < 10 000", 28, INK), 8.2).move_to([0, -2.9 + 0.0, 0])), run_time=0.5)
        reds = [dots[k] for k, q in enumerate(PS) if q in bad]
        self.play(*[d.animate.set_color(RED).scale(1.8) for d in reds], run_time=1.2)
        self.play(FadeIn(fitw(T("x − y < 2¹⁰⁰ có ≤ 21 ước nguyên tố (tệ nhất: 21 đỏ)", 26, RED), 8.2).move_to([0, -3.7, 0])), run_time=0.6)
        ff = fitw(T("P(sai) ≤ 21/1229 ≈ 1,7%", 40, GOLD), 7.4).move_to([0, -4.8, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Xác suất sai"))
        self.play(FadeIn(fitw(T("lặp 3 lần: < 5 phần triệu", 26, MINT), 8.2).move_to([0, -5.9, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- yao ----------
        e = self.beat("yao")
        self.cap("Nguyên lý minimax của Yao")
        t1 = para("thuật toán ngẫu nhiên tốt nhất, đầu vào tệ nhất", 30, C2, y=3.7, w=7.6)
        t2 = fitw(T("=", 48, GOLD), 2).move_to([0, 2.5, 0])
        t3 = para("thuật toán tất định tốt nhất, phân phối tệ nhất", 30, C5, y=1.3, w=7.6)
        self.play(FadeIn(t1), run_time=0.7); self.play(FadeIn(t2), run_time=0.4); self.play(FadeIn(t3), run_time=0.7)
        show_box(self, stmt_box(VGroup(t1, t2, t3), "Nguyên lý Yao"))
        self.play(FadeIn(fitw(T("cận dưới cho ngẫu nhiên: tìm một phân phối khó", 30, MINT), 8.2).move_to([0, -1.2, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("tất định: cần n bit", SOFT), ("vân tay mod p: 28 bit cho 100 bit", GOLD), ("sai ≤ 1,7%, lặp lại để giảm", MINT), ("minimax Yao: công cụ chứng minh cận dưới", C2)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Dấu vân tay"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("p nguyên tố < 1 000 000", 40, GOLD, y=1.0, w=8.0), para("gửi bao nhiêu bit? sai bao nhiêu?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
