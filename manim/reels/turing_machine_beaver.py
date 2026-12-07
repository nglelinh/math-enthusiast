"""Reel turing-machine-busy-beaver (chương 9, bài 09_02 Giải Turing là gì).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching turing_machine_beaver.py TuringBeaver
Máy Turing: cộng 1 nhị phân (1011 → 1100), hải ly bận rộn 2 trạng thái (6 bước, 4 số 1),
3 trạng thái (14 bước, 6 số 1); S(n) = 1, 6, 21, 107, 47 176 870.   Lời dẫn: vo_scripts_turing_machine_beaver.py.
"""
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_turing_machine_beaver import BEATS


def run(T, tape, pos, s, maxs=1000):
    tape = dict(tape); hist = [(dict(tape), pos, s)]; n = 0
    while s != "H" and n < maxs:
        w, d, ns = T[(s, tape.get(pos, 0))]
        tape[pos] = w; pos += 1 if d == "R" else -1; s = ns; n += 1
        hist.append((dict(tape), pos, s))
    return hist


# cộng 1: trạng thái R (đi phải), C (nhớ); ô trống = 2
INC = {("R", 0): (0, "R", "R"), ("R", 1): (1, "R", "R"), ("R", 2): (2, "L", "C"),
       ("C", 1): (0, "L", "C"), ("C", 0): (1, "L", "H"), ("C", 2): (1, "L", "H")}


def run_inc(bits):
    tape = {i: b for i, b in enumerate(bits)}
    full = lambda tp: {k: tp.get(k, 2) for k in range(-2, len(bits) + 2)}
    T2 = {}
    tp = full(tape); pos = 0; s = "R"; hist = [(dict(tp), pos, s)]; n = 0
    while s != "H":
        w, d, ns = INC[(s, tp.get(pos, 2))]
        tp[pos] = w; pos += 1 if d == "R" else -1; s = ns; n += 1
        hist.append((dict(tp), pos, s))
    return hist


H_INC = run_inc([1, 0, 1, 1])
res = "".join(str(H_INC[-1][0][k]) for k in range(-2, 6) if H_INC[-1][0][k] != 2)
assert res == "1100" and int("1011", 2) + 1 == int(res, 2)
H_P = run_inc([1, 1, 1])
resp = "".join(str(H_P[-1][0][k]) for k in range(-2, 5) if H_P[-1][0][k] != 2)
assert resp == "1000"
B2 = {("A", 0): (1, "R", "B"), ("A", 1): (1, "L", "B"), ("B", 0): (1, "L", "A"), ("B", 1): (1, "R", "H")}
B3 = {("A", 0): (1, "R", "B"), ("A", 1): (1, "R", "H"), ("B", 0): (0, "R", "C"), ("B", 1): (1, "R", "B"), ("C", 0): (1, "L", "C"), ("C", 1): (1, "L", "A")}
H2 = run(B2, {}, 0, "A"); H3 = run(B3, {}, 0, "A")
assert len(H2) - 1 == 6 and sum(H2[-1][0].values()) == 4
assert len(H3) - 1 == 14 and sum(H3[-1][0].values()) == 6
SN = [1, 6, 21, 107, 47176870]

CW = 0.72
SCOL = {"R": C2, "C": RED, "A": C2, "B": MINT, "C3": GOLD, "H": SOFT}


class TuringBeaver(BeatScene):
    TITLE = "Máy Turing và hải ly bận rộn"
    VO = {n: s for _, n, s in BEATS}

    def tape(self, tp, lo, hi, y, blank=2):
        g = VGroup()
        for k in range(lo, hi + 1):
            v = tp.get(k, blank)
            sq = Square(CW * 0.94, stroke_width=2, stroke_color=SOFT, fill_color=GOLD if v == 1 else BLACK, fill_opacity=0.55 if v == 1 else 0.25)
            sq.move_to([(k - (lo + hi) / 2) * CW, y, 0])
            lab = T("" if v == 2 else str(v), 28, INK).move_to(sq)
            g.add(VGroup(sq, lab))
        return g

    def head(self, pos, s, lo, hi, y, col):
        x = (pos - (lo + hi) / 2) * CW
        tri = Triangle(color=col, fill_color=col, fill_opacity=0.9).scale(0.18).rotate(0).move_to([x, y - 0.75, 0])
        lab = T(s, 26, col).move_to([x, y - 1.25, 0])
        return VGroup(tri, lab)

    def animate_run(self, hist, lo, hi, y, colf, rt=0.5, blank=2, counter=None):
        tp, pos, s = hist[0]
        tg = self.tape(tp, lo, hi, y, blank); hd = self.head(pos, s, lo, hi, y, colf(s))
        self.play(FadeIn(tg), FadeIn(hd), run_time=0.6)
        for i, (tp, pos, s) in enumerate(hist[1:], 1):
            ntg = self.tape(tp, lo, hi, y, blank); nhd = self.head(pos, s, lo, hi, y, colf(s))
            anims = [Transform(tg, ntg), Transform(hd, nhd)]
            if counter is not None:
                anims.append(Transform(counter, T("bước %d" % i, 30, GOLD).move_to(counter)))
            self.play(*anims, run_time=rt)
        return tg, hd

    def rules(self, rows, y0, size=24):
        g = VGroup()
        for k, (a, b) in enumerate(rows):
            g.add(VGroup(T(a, size, SOFT), T("→", size, DIM), T(b, size, INK)).arrange(RIGHT, buff=0.3))
        g.arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([0, y0, 0])
        return g

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Băng, đầu đọc, bảng quy tắc")
        tp = {k: [0, 1, 1, 0, 1, 0, 0, 1, 0][k + 4] for k in range(-4, 5)}
        tg = self.tape(tp, -4, 4, 2.6, 0)
        self.play(FadeIn(tg, lag_ratio=0.1), run_time=1.2)
        hd = self.head(0, "A", -4, 4, 2.6, C2)
        self.play(FadeIn(hd), run_time=0.5)
        for p in (1, 2, 1, 0):
            self.play(hd.animate.move_to([p * CW, hd.get_y(), 0]), run_time=0.5)
        r = self.rules([("đọc ô + trạng thái", "ghi, dịch trái/phải, trạng thái mới")], -0.2, 28)
        fitw(r, 8.2).move_to([0, -0.2, 0])
        self.play(FadeIn(r), run_time=0.7)
        ff = fitw(T("máy Turing = băng + đầu đọc + bảng quy tắc", 32, GOLD), 8.0).move_to([0, -2.2, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Định nghĩa"))
        self.hold(e)
        self.clear_stage()

        # ---------- inc ----------
        e = self.beat("inc")
        self.cap("Cộng 1 vào số nhị phân 1011")
        rl = self.rules([("R, 0/1", "giữ nguyên, sang phải"), ("R, trống", "sang trái, chuyển C"), ("C, 1", "ghi 0, sang trái (nhớ 1)"), ("C, 0/trống", "ghi 1, dừng")], -1.6, 26)
        fitw(rl, 8.0).move_to([0, -1.8, 0])
        self.play(FadeIn(rl), run_time=0.8)
        ctr = T("bước 0", 30, GOLD).move_to([0, 4.4, 0]); self.add(ctr)
        self.animate_run(H_INC, -2, 5, 2.6, lambda s: SCOL.get(s, SOFT), 0.8, 2, ctr)
        ff = fitw(T("1011 + 1 = 1100   (11 + 1 = 12)", 36, GOLD), 7.8).move_to([0, -4.3, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Kết quả"))
        self.hold(e)
        self.clear_stage()

        # ---------- bb2 ----------
        e = self.beat("bb2")
        self.cap("Hải ly bận rộn 2 trạng thái")
        rl = self.rules([("A, 0", "1, phải, B"), ("A, 1", "1, trái, B"), ("B, 0", "1, trái, A"), ("B, 1", "1, phải, DỪNG")], -1.8, 26)
        self.play(FadeIn(rl), run_time=0.8)
        ctr = T("bước 0", 30, GOLD).move_to([0, 4.4, 0]); self.add(ctr)
        c2 = {"A": C2, "B": MINT, "H": SOFT}
        self.animate_run(H2, -4, 4, 2.6, lambda s: c2[s], 1.0, 0, ctr)
        ff = fitw(T("6 bước, để lại 4 số 1", 38, GOLD), 7.4).move_to([0, -4.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Vô địch 2 trạng thái"))
        self.hold(e)
        self.clear_stage()

        # ---------- bb3 ----------
        e = self.beat("bb3")
        self.cap("3 trạng thái: 6 số 1 sau 14 bước")
        rl = self.rules([("A, 0", "1, phải, B"), ("A, 1", "1, phải, DỪNG"), ("B, 0", "0, phải, C"), ("B, 1", "1, phải, B"), ("C, 0", "1, trái, C"), ("C, 1", "1, trái, A")], -1.9, 24)
        self.play(FadeIn(rl), run_time=0.8)
        ctr = T("bước 0", 30, GOLD).move_to([0, 4.4, 0]); self.add(ctr)
        c3 = {"A": C2, "B": MINT, "C": GOLD, "H": SOFT}
        self.animate_run(H3, -3, 5, 2.6, lambda s: c3[s], 0.6, 0, ctr)
        self.play(FadeIn(fitw(T("máy chạy lâu nhất 3 trạng thái: 21 bước", 30, MINT), 8.2).move_to([0, -4.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- growth ----------
        e = self.beat("growth")
        self.cap("Số bước tối đa S(n) tăng rất nhanh")
        vals = ["1", "6", "21", "107", "47 176 870", "> 10↑↑15"]
        for k, v in enumerate(vals):
            y = 3.8 - 1.1 * k
            n = T("S(%d)" % (k + 1), 32, SOFT).move_to([-2.6, y, 0])
            w = min(0.5 + [0, 0.78, 1.32, 2.03, 7.67, 9][k] * 0.6, 5.2)
            b = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=[C2, C2, MINT, MINT, GOLD, RED][k], fill_opacity=0.75).move_to([-1.6 + w / 2, y, 0])
            vt = T(v, 28, INK); vt.move_to([-1.6 + w + 0.2 + vt.width / 2, y, 0])
            if vt.get_right()[0] > 4.4:
                vt.move_to([4.3 - vt.width / 2, y + 0.5, 0])
            self.play(FadeIn(n), GrowFromEdge(b, LEFT), FadeIn(vt), run_time=0.9)
            self.wait(0.4)
        self.play(FadeIn(fitw(T("S(5) chứng minh năm 2024 (kiểm chứng bằng máy)", 26, SOFT), 8.2).move_to([0, -3.0, 0])), run_time=0.6)
        ff = fitw(T("S(n) tăng nhanh hơn mọi hàm tính được", 34, GOLD), 7.8).move_to([0, -4.3, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Không tính được"))
        self.hold(e)
        self.clear_stage()

        # ---------- church ----------
        e = self.beat("church")
        self.cap("Luận đề Church–Turing")
        t1 = para("mọi quy trình máy móc", 34, INK, y=3.6, w=7.4)
        t2 = para("đều chạy được trên máy Turing", 36, GOLD, y=2.2, w=7.4)
        self.play(FadeIn(t1), run_time=0.6); self.play(FadeIn(t2), run_time=0.6)
        show_box(self, stmt_box(VGroup(t1, t2), "Church–Turing"))
        self.play(FadeIn(fitw(T("định nghĩa chính xác của “thuật toán”", 30, MINT), 8.2).move_to([0, -0.2, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("và giới hạn: có câu hỏi không máy nào trả lời được", 28, RED), 8.2).move_to([0, -1.5, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("băng + đầu đọc + bảng quy tắc", SOFT), ("cộng 1, và mọi thuật toán", MINT), ("S(n): 1, 6, 21, 107, 47 176 870, …", GOLD), ("S(n) không tính được", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[3], "Hải ly bận rộn"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("máy cộng 1 trên băng 111", 40, GOLD, y=1.0, w=8.0), para("kết quả? đổi bao nhiêu ô?", 38, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
