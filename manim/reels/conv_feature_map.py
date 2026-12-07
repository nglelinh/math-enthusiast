"""Reel conv-filter-feature-map (chương 9, bài 09_12 bộ ba học sâu).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching conv_feature_map.py ConvFeatureMap
Ảnh 10×10 chữ L, nhân Sobel dọc/ngang → bản đồ 8×8, ReLU + max-pool 2×2 → 4×4; 9 trọng số so với 6400;
đồng biến với phép dịch.   Lời dẫn: vo_scripts_conv_feature_map.py.
"""
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_conv_feature_map import BEATS

IMG = np.zeros((10, 10))
IMG[2:8, 3:5] = 1.0
IMG[6:8, 3:8] = 1.0
KV = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=float)
KH = KV.T.copy()


def conv(img, k):
    n = img.shape[0] - 2
    return np.array([[float((img[i:i + 3, j:j + 3] * k).sum()) for j in range(n)] for i in range(n)])


OV = conv(IMG, KV); OH = conv(IMG, KH)
RL = np.maximum(OV, 0)
PL = RL.reshape(4, 2, 4, 2).max(axis=(1, 3))
assert OV.shape == (8, 8) and PL.shape == (4, 4)
assert OV.max() == 4 and OV.min() == -4 and OH.max() == 4
SH = np.roll(IMG, 1, axis=1); SH[:, 0] = 0
assert np.allclose(conv(SH, KV)[:, 1:], OV[:, :-1])
assert 100 * 64 == 6400 and 28 - 5 + 1 == 24


def gcol(v, vmax=4.0):
    if v >= 0:
        return interpolate_color(ManimColor(BLACK), ManimColor(MINT), min(v / vmax, 1.0))
    return interpolate_color(ManimColor(BLACK), ManimColor(RED), min(-v / vmax, 1.0))


class ConvFeatureMap(BeatScene):
    TITLE = "Tích chập: bộ lọc trượt trên ảnh"
    VO = {n: s for _, n, s in BEATS}

    def grid(self, M, cx, cy, c, colf, nums=False, size=18):
        n, m = M.shape
        g = VGroup()
        for i in range(n):
            for j in range(m):
                sq = Square(c, stroke_width=1, stroke_color=DIM, fill_color=colf(M[i, j]), fill_opacity=1.0).move_to([cx + c * (j - (m - 1) / 2), cy - c * (i - (n - 1) / 2), 0])
                if nums:
                    g.add(VGroup(sq, T("%d" % M[i, j], size, INK).move_to(sq)))
                else:
                    g.add(sq)
        return g

    def cellpos(self, i, j, n, cx, cy, c):
        return np.array([cx + c * (j - (n - 1) / 2), cy - c * (i - (n - 1) / 2), 0])

    def construct(self):
        c = 0.42
        icx, icy = 0.0, 3.0
        ocx, ocy = 0.0, -2.0
        imgcol = lambda v: interpolate_color(ManimColor(BLACK), ManimColor(GOLD), v)
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Ảnh 10 × 10: một chữ L")
        G = self.grid(IMG, icx, icy, c, imgcol)
        self.play(FadeIn(G, lag_ratio=0.01), run_time=1.6)
        Gn = self.grid(IMG, icx, -1.8, c, imgcol, nums=True, size=16)
        self.play(FadeIn(Gn, lag_ratio=0.01), run_time=1.6)
        self.play(FadeIn(fitw(T("máy chỉ thấy bảng số: 1 = sáng, 0 = tối", 30, INK), 8.2).move_to([0, -4.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("tìm cạnh của hình bằng cách nào?", 32, GOLD), 8.2).move_to([0, -5.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage(keep=(G,))

        # ---------- slide ----------
        e = self.beat("slide")
        self.cap("Bộ lọc 3 × 3 trượt khắp ảnh")
        kg = self.grid(KV, 3.3, 5.0, 0.38, lambda v: gcol(v, 2), nums=True, size=16)
        self.play(FadeIn(kg), FadeIn(T("bộ lọc", 22, SOFT).move_to([3.3, 5.8, 0])), run_time=0.6)
        win = Square(3 * c, stroke_color=C2, stroke_width=6).move_to(self.cellpos(1, 1, 10, icx, icy, c))
        self.play(FadeIn(win), run_time=0.4)
        out = VGroup()
        for i in range(8):
            for j in range(8):
                win.move_to(self.cellpos(i + 1, j + 1, 10, icx, icy, c))
                sq = Square(c, stroke_width=1, stroke_color=DIM, fill_color=gcol(OV[i, j]), fill_opacity=1.0).move_to(self.cellpos(i, j, 8, ocx, ocy, c))
                out.add(sq)
                if i < 1:
                    self.play(FadeIn(sq), run_time=0.35)
                else:
                    self.add(sq); self.wait(1 / 15 if i < 7 else 1 / 15)
        self.play(FadeOut(win), run_time=0.3)
        self.play(FadeIn(T("xanh: tối → sáng   ·   đỏ: sáng → tối", 26, INK).move_to([0, -4.2, 0])), run_time=0.6)
        ff = fitw(T("bản đồ đặc trưng 8 × 8: sáng ở cạnh dọc", 32, GOLD), 8.0).move_to([0, -5.3, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Tích chập"))
        self.hold(e)
        self.clear_stage(keep=(G,))

        # ---------- horiz ----------
        e = self.beat("horiz")
        self.cap("Bộ lọc ngang: cạnh ngang sáng lên")
        kg = self.grid(KH, 3.3, 5.0, 0.38, lambda v: gcol(v, 2), nums=True, size=16)
        self.play(FadeIn(kg), FadeIn(T("bộ lọc", 22, SOFT).move_to([3.3, 5.8, 0])), run_time=0.6)
        oh = self.grid(OH, ocx, ocy, c, gcol)
        self.play(LaggedStart(*[FadeIn(s) for s in oh], lag_ratio=0.03), run_time=3.0)
        self.play(FadeIn(fitw(T("mỗi bộ lọc hỏi: chỗ này có kiểu cạnh này không?", 28, INK), 8.2).move_to([0, -4.3, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("một lớp tích chập = nhiều bộ lọc cùng lúc", 30, MINT), 8.2).move_to([0, -5.4, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- pool ----------
        e = self.beat("pool")
        self.cap("ReLU rồi gộp cực đại 2 × 2")
        A = self.grid(OV, 0.0, 3.6, c, gcol)
        self.play(FadeIn(A), FadeIn(T("bản đồ dọc", 24, SOFT).move_to([0, 5.6, 0])), run_time=0.8)
        B = self.grid(RL, 0.0, 3.6, c, gcol)
        self.play(Transform(A, B), FadeIn(T("ReLU: âm → 0", 28, RED).move_to([0, 1.3, 0])), run_time=1.2)
        boxes = VGroup(*[Square(2 * c, stroke_color=GOLD, stroke_width=3).move_to(self.cellpos(2 * a + 0.5, 2 * b + 0.5, 8, 0.0, 3.6, c)) for a in range(4) for b in range(4)])
        self.play(Create(boxes, lag_ratio=0.05), run_time=1.2)
        P = self.grid(PL, 0.0, -1.8, 2 * c * 0.8, gcol)
        self.play(TransformFromCopy(A, P), run_time=1.6)
        ff = fitw(T("8 × 8 → 4 × 4, vẫn biết cạnh ở vùng nào", 30, GOLD), 8.0).move_to([0, -4.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Gộp cực đại"))
        self.hold(e)
        self.clear_stage()

        # ---------- share ----------
        e = self.beat("share")
        self.cap("Chia sẻ trọng số và đồng biến với phép dịch")
        rows = [("nối đầy đủ 100 → 64", 6400, RED), ("tích chập 3 × 3", 9, MINT)]
        for k, (nm, v, col) in enumerate(rows):
            y = 4.4 - 1.5 * k
            w = max(7.6 * v / 6400, 0.08)
            lb = T(nm, 26, INK); lb.move_to([-4.0 + lb.width / 2, y + 0.55, 0])
            b = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=col, fill_opacity=0.8).move_to([-4.0 + w / 2, y, 0])
            vt = T("%d trọng số" % v, 26, col)
            vt.move_to([min(-4.0 + w + 0.3 + vt.width / 2, 4.3 - vt.width / 2), y - (0.55 if v > 1000 else 0), 0])
            self.play(FadeIn(lb), GrowFromEdge(b, LEFT), FadeIn(vt), run_time=1.0)
            self.wait(0.4)
        ff = fitw(T("9 trọng số dùng chung cho mọi vị trí", 32, GOLD), 8.0).move_to([0, 0.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Chia sẻ trọng số"))
        c2 = 0.3
        g1 = self.grid(IMG, -2.2, -2.3, c2, imgcol); g2 = self.grid(OV, 2.2, -2.3, c2 * 1.25, gcol)
        self.play(FadeIn(g1), FadeIn(g2), run_time=0.8)
        g1s = self.grid(SH, -2.2, -2.3, c2, imgcol)
        OS = conv(SH, KV)
        g2s = self.grid(OS, 2.2, -2.3, c2 * 1.25, gcol)
        for _ in range(2):
            self.play(Transform(g1, g1s), Transform(g2, g2s), run_time=1.0)
            self.wait(0.4)
            self.play(Transform(g1, self.grid(IMG, -2.2, -2.3, c2, imgcol)), Transform(g2, self.grid(OV, 2.2, -2.3, c2 * 1.25, gcol)), run_time=1.0)
            self.wait(0.3)
        self.play(FadeIn(fitw(T("dịch ảnh 1 ô ⇒ bản đồ dịch 1 ô", 30, MINT), 8.2).move_to([0, -4.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- trio ----------
        e = self.beat("trio")
        self.cap("Giải Turing 2018")
        ppl = [("LeCun", "mạng tích chập, đọc chữ số viết tay", C2), ("Hinton", "lan truyền ngược, mạng sâu", MINT), ("Bengio", "biểu diễn, mô hình ngôn ngữ", GOLD)]
        for k, (nm, d, col) in enumerate(ppl):
            y = 3.6 - 1.8 * k
            a = T(nm, 38, col).move_to([0, y + 0.35, 0])
            b = fitw(T(d, 28, INK), 8.0).move_to([0, y - 0.4, 0])
            self.play(FadeIn(a), FadeIn(b), run_time=0.8)
            self.wait(0.5)
        ff = fitw(T("ghép nhiều lớp đơn giản + học trọng số từ dữ liệu", 30, GOLD), 8.2).move_to([0, -2.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Ý tưởng chung"))
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("bộ lọc trượt ⇒ bản đồ đặc trưng", SOFT), ("mỗi bộ lọc: một kiểu chi tiết", MINT), ("ReLU + gộp cực đại: làm gọn", C2), ("9 trọng số thay vì 6400, đồng biến dịch", GOLD)]
        grp = VGroup(*[fitw(T(s, 32, c_), 7.4) for s, c_ in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[3], "Chia sẻ trọng số"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("ảnh 28 × 28, bộ lọc 5 × 5, không đệm", 36, GOLD, y=1.0, w=8.0), para("bản đồ đặc trưng cỡ bao nhiêu?", 38, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
