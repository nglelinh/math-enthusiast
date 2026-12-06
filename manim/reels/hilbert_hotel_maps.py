"""Reel hilbert-hotel-maps (chương 4, bài 04_02 Vô hạn).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching hilbert_hotel_maps.py HilbertHotelMaps
Các phép biến đổi: n -> n+1 (nhường 1 phòng), n -> 2n (nhường vô hạn phòng, k -> 2k-1),
(i,j) -> (i+j)(i+j+1)/2 + j + 1 (vô hạn xe buýt), và ℚ⁺ đếm được bằng cách bỏ phân số chưa tối giản.
Lời dẫn và mốc giây: vo_scripts_hilbert_hotel_maps.py.
"""
import numpy as np
from math import gcd
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_hilbert_hotel_maps import BEATS


def room(i, j):
    return (i + j) * (i + j + 1) // 2 + j + 1


# ---- kiểm chứng ----
N = 60
rooms = {room(i, j) for i in range(N) for j in range(N)}
assert len(rooms) == N * N                       # đơn ánh
assert set(range(1, 1000)) <= rooms              # phủ 1..999
inv = {}
for i in range(N):
    for j in range(N):
        inv[room(i, j)] = (i, j)
for r in range(1, 1000):                         # song ánh: tìm lại được (i, j)
    i, j = inv[r]
    assert room(i, j) == r
assert room(2, 1) == 8 and room(2, 3) == 19
assert [[room(i, j) for j in range(5)] for i in range(5)] == [[1, 3, 6, 10, 15], [2, 5, 9, 14, 20], [4, 8, 13, 19, 26], [7, 12, 18, 25, 33], [11, 17, 24, 32, 41]]
# n -> n+1 và n -> 2n, k -> 2k-1
assert {n + 1 for n in range(1, 500)} == set(range(2, 501))
assert {2 * n for n in range(1, 500)} | {2 * k - 1 for k in range(1, 500)} >= set(range(1, 999))
assert not ({2 * n for n in range(1, 500)} & {2 * k - 1 for k in range(1, 500)})
# ℚ⁺
ORDER = []
for s in range(2, 40):
    for q in range(1, s):
        p = s - q
        if gcd(p, q) == 1:
            ORDER.append((p, q))
assert len(set(ORDER)) == len(ORDER)
assert ORDER[:9] == [(1, 1), (2, 1), (1, 2), (3, 1), (1, 3), (4, 1), (3, 2), (2, 3), (1, 4)]
assert all((p, q) in set(ORDER) for p in range(1, 20) for q in range(1, 20) if gcd(p, q) == 1 and p + q < 40)


class HilbertHotelMaps(BeatScene):
    TITLE = "Khách sạn Hilbert và các phép đánh số"
    VO = {n: s for _, n, s in BEATS}

    def hotel(self, n, y, side, x0, step, color=SOFT):
        rs = VGroup()
        for k in range(1, n + 1):
            sq = Square(side, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.08).move_to([x0 + step * (k - 1), y, 0])
            rs.add(sq)
        nums = VGroup(*[T(str(k), 22, DIM).move_to([x0 + step * (k - 1), y - side / 2 - 0.3, 0]) for k in range(1, n + 1)])
        return rs, nums

    def guest(self, label, pos, color, r=0.24):
        c = VGroup(Circle(radius=r, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.45), T(label, 22, INK))
        c[1].move_to(c[0])
        c.move_to(pos)
        return c

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Khách sạn có vô hạn phòng và đã kín")
        X0, ST, SIDE = -3.85, 1.1, 0.9
        rs, nums = self.hotel(8, 2.4, SIDE, X0, ST)
        self.play(LaggedStart(*[Create(r) for r in rs], lag_ratio=0.1), FadeIn(nums), run_time=1.3)
        dots = T("…", 44, SOFT).move_to([X0 + ST * 8 - 0.1, 2.4, 0])
        self.play(FadeIn(dots), run_time=0.3)
        gs = VGroup(*[self.guest(str(k), [X0 + ST * (k - 1), 2.4, 0], C2 if k % 2 else C4) for k in range(1, 9)])
        self.play(LaggedStart(*[FadeIn(g, scale=0.4) for g in gs], lag_ratio=0.1), run_time=1.0)
        self.play(FadeIn(T("kín: phòng nào cũng có khách", 30, RED).move_to([0, 0.4, 0])), run_time=0.6)
        newg = self.guest("mới", [-3.85, 5.0 - 0.0, 0], GOLD, r=0.32)
        newg[1].scale(0.8)
        self.play(FadeIn(newg, shift=0.3 * DOWN), run_time=0.7)
        self.play(FadeIn(T("khách mới xin một phòng: làm sao?", 32, GOLD).move_to([0, -1.2, 0])), run_time=0.7)
        self.hold(e)
        self.hs = (rs, nums, dots, gs, newg)
        # ---------- shift ----------
        e = self.beat("shift")
        self.cap("Biến đổi: n → n + 1")
        rs, nums, dots, gs, newg = self.hs
        self.clear_stage(keep=[rs, nums, dots, gs, newg], rt=0.5)
        anims = []
        for k, g in enumerate(gs):
            anims.append(g.animate.shift([ST, 0, 0]))
        anims.append(dots.animate.shift([0.5, 0, 0]).set_opacity(0))
        self.play(LaggedStart(*reversed(anims), lag_ratio=0.12), run_time=2.2)
        self.play(newg.animate.move_to([X0, 2.4, 0]).scale(0.75), run_time=0.9)
        self.play(flash(np.array([X0, 2.4, 0]), GOLD), run_time=0.5)
        F1 = X("{a|n} {m|→} {b|n + 1}", 64, cols={"a": C2, "b": GOLD}).move_to([0, 0.0, 0])
        self.play(FadeIn(F1), run_time=0.7)
        F2 = X("{a|ℕ} {m|≅} {b|ℕ ∖ {1}}", 60, cols={"b": MINT}).move_to([0, -1.9, 0])
        F1b = F1.copy(); self.add(F1b)
        self.play(FadeIn(step_tag("mọi n đều có phòng n + 1", -0.7, SOFT, 26)), run_time=0.3)
        morph(self, F1b, F2, hl=["b"], rt=1.2)
        show_box(self, stmt_box(F2, "Song ánh"))
        self.play(FadeIn(T("không ai mất phòng, phòng 1 trống", 30, MINT).move_to([0, -4.0, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- xe buýt ----------
        e = self.beat("bus")
        self.cap("Biến đổi: n → 2n")
        X0, ST, SIDE = -4.0, 0.73, 0.6
        rs, nums = self.hotel(12, 2.6, SIDE, X0, ST)
        self.play(LaggedStart(*[Create(r) for r in rs], lag_ratio=0.05), FadeIn(nums), run_time=1.0)
        gs = VGroup(*[self.guest(str(k), [X0 + ST * (k - 1), 2.6, 0], C2, r=0.2) for k in range(1, 13)])
        for g in gs:
            g[1].scale(0.8)
        self.play(FadeIn(gs), run_time=0.7)
        F1 = X("{a|n} {m|→} {b|2n}", 60, cols={"a": C2, "b": GOLD}).move_to([0, 0.5, 0])
        self.play(FadeIn(F1), run_time=0.6)
        moves = []
        for k in range(1, 13):
            tgt = 2 * k
            if tgt <= 12:
                moves.append(gs[k - 1].animate.move_to([X0 + ST * (tgt - 1), 2.6, 0]))
            else:
                moves.append(gs[k - 1].animate.shift([3.0, 0, 0]).set_opacity(0))
        self.play(LaggedStart(*reversed(moves), lag_ratio=0.1), run_time=2.6)
        for k in range(1, 7):
            self.play(Indicate(rs[2 * k - 1], color=C2, scale_factor=1.0), run_time=0.1)
        # hành khách k -> phòng 2k-1
        ps = VGroup(*[self.guest(str(k), [X0 + ST * (2 * k - 2), 5.0, 0], GOLD, r=0.2) for k in range(1, 7)])
        for p in ps:
            p[1].scale(0.8)
        self.play(LaggedStart(*[FadeIn(p, shift=0.3 * DOWN) for p in ps], lag_ratio=0.15), run_time=1.2)
        self.play(*[p.animate.shift([0, 5.0 - 2.6, 0] if False else [0, 2.6 - 5.0, 0]) for p in ps], run_time=1.0)
        F2 = X("{a|hành khách k} {m|→} {b|phòng 2k − 1}", 46, cols={"a": GOLD, "b": GOLD}).move_to([0, -1.6, 0])
        F1b = F1.copy(); self.add(F1b)
        self.play(FadeIn(step_tag("phòng lẻ là các phòng 2k − 1", -0.6, SOFT, 26)), run_time=0.3)
        morph(self, F1b, F2, hl=["b"], rt=1.2)
        show_box(self, stmt_box(F2, "Chia chỗ"))
        self.play(FadeIn(T("chẵn dành cho khách cũ, lẻ cho khách mới", 28, MINT).move_to([0, -3.8, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- bảng ----------
        e = self.beat("grid")
        self.cap("Vô hạn xe buýt: đi theo đường chéo")
        CX = lambda j: -2.9 + 1.45 * j
        CY = lambda i: 3.8 - 1.0 * i
        hdr = VGroup(*[T("ghế %d" % j, 24, SOFT).move_to([CX(j), 4.8, 0]) for j in range(5)],
                     *[T("xe %d" % i, 24, SOFT).move_to([-4.3 + 0.0, CY(i), 0]) for i in range(5)])
        for h in hdr[5:]:
            h.move_to([-4.15, h.get_center()[1], 0])
        self.play(FadeIn(hdr), run_time=0.6)
        cells = {}
        for i in range(5):
            for j in range(5):
                sq = Rectangle(width=1.35, height=0.9, stroke_color=DIM, stroke_width=2, fill_color=DIM, fill_opacity=0.06).move_to([CX(j), CY(i), 0])
                cells[(i, j)] = sq
        self.play(FadeIn(VGroup(*cells.values())), run_time=0.7)
        labels = {}
        order = sorted(cells.keys(), key=lambda p: room(*p))
        path_pts = []
        col = [C2, C3, C4, C5, C6, C7, C1, C2, C3]
        for s in range(0, 5):
            diag = [p for p in order if p[0] + p[1] == s]
            anims = []
            for (i, j) in diag:
                lab = T(str(room(i, j)), 32, col[s]).move_to([CX(j), CY(i), 0])
                labels[(i, j)] = lab
                anims.append(FadeIn(lab, scale=0.5))
                anims.append(cells[(i, j)].animate.set_stroke(col[s], width=3))
            pts = [np.array([CX(j), CY(i), 0]) for (i, j) in diag]
            if path_pts:
                segs = [Line(path_pts[-1], pts[0], color=GOLD, stroke_width=3)]
            else:
                segs = []
            for a, b in zip(pts[:-1], pts[1:]):
                segs.append(Line(a, b, color=GOLD, stroke_width=3))
            path_pts.append(pts[-1])
            self.play(*anims, *[Create(sg) for sg in segs], run_time=0.9 if s < 3 else 1.1)
        rest = []
        for (i, j) in order:
            if (i, j) not in labels:
                lab = T(str(room(i, j)), 28, DIM).move_to([CX(j), CY(i), 0])
                labels[(i, j)] = lab
                rest.append(FadeIn(lab))
        self.play(*rest, run_time=0.8)
        self.play(FadeIn(T("mỗi đường chéo hữu hạn: rồi sẽ đi hết", 28, MINT).move_to([0, -1.2, 0])), run_time=0.6)
        self.hold(e)
        self.gridbits = (cells, labels)

        # ---------- công thức ----------
        e = self.beat("formula")
        self.cap("Biến đổi: (i, j) → số phòng")
        cells, labels = self.gridbits
        R0 = X("{a|phòng(i, j)} {eq|=} {b|(i + j)(i + j + 1)/2} {p|+} {c|j} {p2|+} {d|1}", 38, cols={"a": GOLD}).move_to([0, -2.3, 0])
        fitw(R0, 8.4).move_to([0, -2.3, 0])
        self.play(FadeIn(R0), run_time=0.9)
        self.play(cells[(2, 1)].animate.set_stroke(GOLD, width=6).set_fill(GOLD, 0.25), run_time=0.6)
        R1 = X("{a|phòng(2, 1)} {eq|=} {b|(3)(4)/2} {p|+} {c|1} {p2|+} {d|1}", 38).move_to([0, -3.5, 0])
        R0b = R0.copy(); self.add(R0b)
        self.play(FadeIn(step_tag("thay i = 2, j = 1", -2.9, SOFT, 26)), run_time=0.3)
        morph(self, R0b, R1, hl=["b"], rt=1.2)
        R2 = X("{a|phòng(2, 1)} {eq|=} {b|8}", 52, cols={"b": GOLD}).move_to([0, -5.0, 0])
        R1b = R1.copy(); self.add(R1b)
        morph(self, R1b, R2, hl=["b"], rt=1.0)
        show_box(self, stmt_box(R2, "Ô (2, 1) là phòng 8"))
        self.play(FadeIn(T("song ánh: biết số phòng thì tìm lại (i, j)", 28, MINT).move_to([0, -6.1, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- Dedekind ----------
        e = self.beat("dedekind")
        self.cap("Một tập vô hạn ghép được với một phần của nó")
        XS = [-3.2 + 0.75 * k for k in range(10)]
        top = VGroup(*[T(str(k + 1), 30, C2).move_to([XS[k], 3.8, 0]) for k in range(10)])
        bot = VGroup(*[T(str(2 * (k + 1)), 30, C4).move_to([XS[k], 1.6, 0]) for k in range(10)])
        self.play(FadeIn(T("ℕ", 34, C2).move_to([-4.1, 3.8, 0])), FadeIn(top), run_time=0.7)
        self.play(FadeIn(T("chẵn", 28, C4).move_to([-4.1, 1.6, 0])), FadeIn(bot), run_time=0.7)
        lines = VGroup(*[Line(top[k].get_bottom() + 0.1 * DOWN, bot[k].get_top() + 0.1 * UP, color=GOLD, stroke_width=3) for k in range(10)])
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.12), run_time=2.0)
        self.play(FadeIn(T("…", 40, SOFT).move_to([XS[9] + 0.55, 3.8, 0])), FadeIn(T("…", 40, SOFT).move_to([XS[9] + 0.55, 1.6, 0])), run_time=0.4)
        D1 = X("{a|n} {m|↔} {b|2n}", 56, cols={"b": GOLD}).move_to([0, -0.2, 0])
        self.play(FadeIn(D1), run_time=0.6)
        D2 = T("Tập vô hạn ⇔ song ánh với một tập con thực sự", 30, INK)
        D2 = fitw(D2, 7.8).move_to([0, -2.4, 0])
        self.play(FadeIn(D2), run_time=0.7)
        show_box(self, stmt_box(D2, "Định nghĩa (Dedekind)"))
        self.hold(e)
        self.clear_stage()

        # ---------- số hữu tỷ ----------
        e = self.beat("rational")
        self.cap("Số hữu tỷ cũng đếm được")
        CX = lambda q: -2.6 + 1.3 * (q - 1)
        CY = lambda p: 4.0 - 0.95 * (p - 1)
        hdr = VGroup(*[T("mẫu %d" % q, 22, SOFT).move_to([CX(q), 4.95, 0]) for q in range(1, 6)],
                     *[T("tử %d" % p, 22, SOFT).move_to([-4.2, CY(p), 0]) for p in range(1, 6)])
        self.play(FadeIn(hdr), run_time=0.5)
        fr = {}
        for p in range(1, 6):
            for q in range(1, 6):
                red = gcd(p, q) == 1
                t_ = T("%d/%d" % (p, q), 28, INK if red else DIM).move_to([CX(q), CY(p), 0])
                fr[(p, q)] = t_
        self.play(FadeIn(VGroup(*fr.values())), run_time=0.8)
        k = 0
        for s in range(2, 7):
            anims = []
            for q in range(1, s):
                p = s - q
                if p > 5 or q > 5:
                    continue
                if gcd(p, q) == 1:
                    k += 1
                    anims.append(Create(Rectangle(width=1.1, height=0.7, stroke_color=GOLD, stroke_width=3).move_to([CX(q), CY(p), 0])))
                    anims.append(FadeIn(T(str(k), 20, GOLD).move_to([CX(q) + 0.45, CY(p) + 0.3, 0])))
                else:
                    anims.append(Create(Cross(fr[(p, q)], stroke_color=RED, stroke_width=3).scale(0.9)))
            self.play(*anims, run_time=1.0)
        seq = T("1/1, 2/1, 1/2, 3/1, 1/3, 4/1, 3/2, 2/3, 1/4, …", 30, MINT)
        seq = fitw(seq, 8.0).move_to([0, -1.2, 0])
        self.play(FadeIn(seq), run_time=0.7)
        self.play(FadeIn(para("bỏ phân số chưa tối giản:\nmỗi số có đúng một số thứ tự", 26, SOFT, y=-2.6, w=8.2)), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("n → n + 1: thêm một khách", SOFT), ("n → 2n: thêm vô hạn khách", MINT),
               ("đường chéo: thêm vô hạn xe buýt", GOLD), ("tập vô hạn ≅ một phần thực sự của nó", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.4, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[2], "Đường chéo"), 0.5)
        show_box(self, stmt_box(grp[3], "Dedekind"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("xe 2, ghế 3", 38, GOLD, y=-3.0), para("phòng số mấy?", 34, INK, y=-4.2))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
