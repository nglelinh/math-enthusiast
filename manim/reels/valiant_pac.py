"""Reel pac-learning-threshold (chương 9, bài 09_09 Valiant).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching valiant_pac.py ValiantPac
Học ngưỡng t* = 0,6 trên [0,1]: giả thuyết = điểm dương nhỏ nhất; P(sai số > ε) = (1−ε)^m ≤ e^{−εm}; m ≥ ln(1/δ)/ε.
Lời dẫn: vo_scripts_valiant_pac.py.
"""
import numpy as np
from math import log, exp, ceil
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_valiant_pac import BEATS

TS = 0.6
EPS = 0.05
rng = np.random.default_rng(31)


def learn(x, mass=lambda t: t):
    pos = x[x >= TS]
    if len(pos) == 0:
        return None, mass(1.0) - mass(TS)
    th = pos.min()
    return th, mass(th) - mass(TS)


MS = [5, 20, 60, 200]
FAIL = {}
for m in MS:
    x = rng.random((4000, m))
    pos = np.where(x >= TS, x, 2.0).min(1)
    err = np.where(pos == 2.0, 1 - TS, pos - TS)
    FAIL[m] = float(np.mean(err > EPS))
    assert abs(FAIL[m] - (1 - EPS) ** m) < 0.03, (m, FAIL[m])
assert round((1 - EPS) ** 5, 3) == 0.774 and round((1 - EPS) ** 20, 3) == 0.358 and round((1 - EPS) ** 60, 3) == 0.046
assert (1 - EPS) ** 200 < 1e-4
NEED = lambda e, d: ceil(log(1 / d) / e)
assert [NEED(e, d) for e, d in ((0.1, 0.05), (0.05, 0.05), (0.01, 0.05), (0.05, 0.001), (0.1, 0.01))] == [30, 60, 300, 139, 47]
assert (1 - EPS) ** 60 < 0.05 and (1 - EPS) ** 59 > 0.04 and exp(-EPS * 60) < 0.05
x3 = rng.random((4000, 60)) ** (1 / 3)
pos3 = np.where(x3 >= TS, x3, 2.0).min(1)
err3 = np.where(pos3 == 2.0, 1 - TS ** 3, pos3 ** 3 - TS ** 3)
F3 = float(np.mean(err3 > EPS))
assert abs(F3 - (1 - EPS) ** 60) < 0.02, F3


def vn(v, d=3):
    return ("%.*f" % (d, v)).replace(".", ",")


class ValiantPac(BeatScene):
    TITLE = "PAC: học đúng xấp xỉ với xác suất cao"
    VO = {n: s for _, n, s in BEATS}

    def line(self, y=3.2):
        self.x0, self.x1 = -3.8, 3.8
        self.px = lambda v: self.x0 + (self.x1 - self.x0) * v
        ln = Line([self.px(0), y, 0], [self.px(1), y, 0]).set_color(DIM).set_stroke(width=4)
        lab = VGroup(T("0", 22, DIM).move_to([self.px(0), y - 0.4, 0]), T("1", 22, DIM).move_to([self.px(1), y - 0.4, 0]))
        return ln, lab

    def draw_trial(self, x, y, mass_label=None):
        g = VGroup()
        for v in x:
            col = GOLD if v >= TS else C2
            g.add(Dot([self.px(v), y, 0], radius=0.09, color=col))
        return g

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Học một ngưỡng bí mật từ các điểm có nhãn")
        y = 3.4
        ln, lab = self.line(y)
        self.play(Create(ln), FadeIn(lab), run_time=0.7)
        ts = Line([self.px(TS), y - 0.6, 0], [self.px(TS), y + 0.6, 0], color=MINT, stroke_width=6)
        self.play(Create(ts), FadeIn(T("t* (bí mật)", 24, MINT).move_to([self.px(TS), y + 0.95, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("xanh: nhãn âm      vàng: nhãn dương", 24, SOFT), 8.0).move_to([0, y - 0.9, 0])), run_time=0.4)
        rr = np.random.default_rng(5)
        rows = []
        for k in range(3):
            x = rr.random(10)
            th, er = learn(x)
            rows.append((x, th, er))
            yy = 1.5 - 1.9 * k
            ln2 = Line([self.px(0), yy, 0], [self.px(1), yy, 0]).set_color(DIM).set_stroke(width=3)
            ts2 = Line([self.px(TS), yy - 0.4, 0], [self.px(TS), yy + 0.4, 0], color=MINT, stroke_width=4)
            dots = self.draw_trial(x, yy)
            self.play(FadeIn(ln2), FadeIn(ts2), FadeIn(dots, lag_ratio=0.15), run_time=1.2)
            if th is not None:
                gap = Rectangle(width=(self.px(th) - self.px(TS)), height=0.5, stroke_width=0, fill_color=RED, fill_opacity=0.45).move_to([(self.px(TS) + self.px(th)) / 2, yy, 0])
                hm = Line([self.px(th), yy - 0.4, 0], [self.px(th), yy + 0.4, 0], color=RED, stroke_width=5)
                self.play(FadeIn(gap), Create(hm), run_time=0.7)
                self.play(FadeIn(T("sai số = %s" % vn(er), 26, RED).move_to([0, yy - 0.7, 0])), run_time=0.4)
            self.wait(0.9)
        for x, th, er in rows:
            assert th is not None and abs(er - (th - TS)) < 1e-12 and th >= TS
        self.play(FadeIn(fitw(T("ngưỡng ước lượng = điểm dương nhỏ nhất", 30, GOLD), 8.2).move_to([0, -4.3, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- PAC ----------
        e = self.beat("pac")
        self.cap("Valiant (1984): học PAC")
        d1 = para("P( sai số ≤ ε ) ≥ 1 − δ", 54, GOLD, y=3.6, w=8.0)
        self.play(FadeIn(d1), run_time=0.8)
        show_box(self, stmt_box(d1, "Định nghĩa (PAC)"))
        self.play(FadeIn(fitw(T("ε: sai số cho phép  (xấp xỉ)", 32, MINT), 8.2).move_to([0, 1.4, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("δ: xác suất thất bại cho phép  (đúng với xác suất cao)", 30, C2), 8.2).move_to([0, 0.2, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("số mẫu và thời gian: đa thức theo 1/ε, 1/δ, kích thước bài toán", 28, SOFT), 8.2).move_to([0, -1.2, 0])), run_time=0.6)
        d2 = para("Probably Approximately Correct", 36, GOLD, y=-3.0, w=8.0)
        self.play(FadeIn(d2), run_time=0.7)
        self.hold(e)
        self.clear_stage()

        # ---------- tính ----------
        e = self.beat("calc")
        self.cap("Số mẫu cho bài toán ngưỡng")
        y = 4.7
        ln, lab = self.line(y)
        self.play(Create(ln), FadeIn(lab), run_time=0.5)
        gap = Rectangle(width=EPS * (self.x1 - self.x0), height=0.5, stroke_width=0, fill_color=RED, fill_opacity=0.5).move_to([(self.px(TS) + self.px(TS + EPS)) / 2, y, 0])
        self.play(FadeIn(gap), Create(Line([self.px(TS), y - 0.4, 0], [self.px(TS), y + 0.4, 0], color=MINT, stroke_width=5)), run_time=0.6)
        self.play(FadeIn(fitw(T("sai số > ε  ⇔  không mẫu nào rơi vào đoạn dài ε sau t*", 26, RED), 8.3).move_to([0, 3.5, 0])), run_time=0.7)
        C0 = X("{a|P(sai số > ε)} {eq|=} {b|(1 − ε)^m}", 46, cols={"b": GOLD}).move_to([0, 2.2, 0])
        self.play(FadeIn(C0), run_time=0.8)
        C1 = X("{a|P(sai số > ε)} {le|≤} {b|e^{−εm}} {le2|≤} {c|δ}", 46, cols={"b": GOLD, "c": MINT}).move_to([0, 0.5, 0])
        fitw(C1, 8.4).move_to([0, 0.5, 0])
        C0b = C0.copy(); self.add(C0b)
        self.play(FadeIn(step_tag("1 − ε ≤ e^(−ε); đặt nhỏ hơn δ", 1.4, SOFT, 24)), run_time=0.3)
        morph(self, C0b, C1, hl=["b", "c"], rt=1.4)
        C2_ = X("{a|m} {ge|≥} {b|(1/ε) · ln(1/δ)}", 52, cols={"b": GOLD}).move_to([0, -1.6, 0])
        fitw(C2_, 8.2).move_to([0, -1.6, 0])
        C1b = C1.copy(); self.add(C1b)
        self.play(FadeIn(step_tag("lấy logarit hai vế", -0.5, SOFT, 26)), run_time=0.3)
        morph(self, C1b, C2_, hl=["b"], rt=1.4)
        show_box(self, stmt_box(C2_, "Số mẫu cho học ngưỡng"))
        self.play(FadeIn(fitw(T("ε = δ = 0,05:  m ≥ 60", 34, MINT), 8.2).move_to([0, -4.1, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- mô phỏng ----------
        e = self.beat("sim")
        self.cap("Mô phỏng: xác suất thất bại với ε = 0,05")
        self.play(FadeIn(fitw(T("đo trên 4000 lần thử", 26, SOFT), 8.0).move_to([0, 4.7, 0])), run_time=0.4)
        for k, m in enumerate(MS):
            y = 3.5 - 1.55 * k
            wf = 6.0 * FAIL[m]; wt = 6.0 * (1 - EPS) ** m
            b1 = Rectangle(width=max(wf, 0.03), height=0.42, stroke_width=0, fill_color=MINT, fill_opacity=0.75).move_to([-3.2 + max(wf, 0.03) / 2, y - 0.28, 0])
            b2 = Rectangle(width=max(wt, 0.03), height=0.42, stroke_width=0, fill_color=GOLD, fill_opacity=0.6).move_to([-3.2 + max(wt, 0.03) / 2, y + 0.28, 0])
            lh = T("m = %d" % m, 26, INK).move_to([-3.6, y + 0.85, 0]).align_to([-3.8, 0, 0], LEFT)
            t1 = T("%s%%" % vn(100 * FAIL[m], 1), 22, MINT).move_to([-3.2 + max(wf, 0.03) + 0.7, y - 0.28, 0])
            t2 = T("%s%%" % vn(100 * (1 - EPS) ** m, 1), 22, GOLD).move_to([-3.2 + max(wt, 0.03) + 0.7, y + 0.28, 0])
            self.play(FadeIn(lh), GrowFromEdge(b1, LEFT), GrowFromEdge(b2, LEFT), FadeIn(t1), FadeIn(t2), run_time=1.1)
            self.wait(1.2)
        self.play(FadeIn(T("vàng: (1 − ε)^m      xanh: đo được", 24, SOFT).move_to([0, -2.9, 0])), run_time=0.4)
        self.play(FadeIn(fitw(T("m = 60 đã đủ để thất bại dưới 5%", 32, MINT), 8.2).move_to([0, -4.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- bảng ----------
        e = self.beat("table")
        self.cap("m ≥ (1/ε) · ln(1/δ)")
        XS = [-3.2, -0.6, 2.4]
        hd = VGroup(*[fitw(T(c, 26, col), 2.6).move_to([x, 4.5, 0]) for c, x, col in zip(["ε", "δ", "m tối thiểu"], XS, [SOFT, SOFT, GOLD])])
        self.play(FadeIn(hd), run_time=0.4)
        for k, (e_, d_) in enumerate(((0.1, 0.05), (0.05, 0.05), (0.01, 0.05), (0.05, 0.001))):
            y = 3.4 - 1.15 * k
            r = VGroup(T(vn(e_, 2).replace(",00", ""), 32, INK).move_to([XS[0], y, 0]), T(("0,001" if d_ == 0.001 else vn(d_, 2)), 32, INK).move_to([XS[1], y, 0]), T(str(NEED(e_, d_)), 36, GOLD).move_to([XS[2], y, 0]))
            self.play(FadeIn(r, shift=0.1 * UP), run_time=0.7)
            self.wait(0.8)
        self.play(FadeIn(fitw(T("ε nhỏ 5 lần  ⇒  m gấp 5 lần", 30, RED), 8.2).move_to([0, -1.5, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("δ nhỏ 50 lần  ⇒  m chỉ gấp 2,3 lần", 30, MINT), 8.2).move_to([0, -2.6, 0])), run_time=0.6)
        ff = fitw(T("tuyến tính theo 1/ε, logarit theo 1/δ", 34, GOLD), 7.8).move_to([0, -4.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Nhận xét"))
        self.hold(e)
        self.clear_stage()

        # ---------- mọi phân phối ----------
        e = self.beat("free")
        self.cap("Đúng với mọi phân phối của dữ liệu")
        ax = Axes(x_range=[0, 1, 0.5], y_range=[0, 3.2, 1], x_length=7.2, y_length=3.0,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, 3.0, 0])
        self.play(Create(ax), run_time=0.6)
        curve = ax.plot(lambda t: 3 * t * t, x_range=[0, 1], color=C2, stroke_width=4)
        self.play(Create(curve), run_time=1.0)
        self.play(FadeIn(fitw(T("mật độ 3x²: điểm dồn về bên phải", 28, C2), 8.2).move_to([0, 0.9, 0])), run_time=0.5)
        sh = ax.get_area(curve, x_range=[TS, TS + 0.06], color=RED, opacity=0.6)
        self.play(FadeIn(sh), run_time=0.6)
        self.play(FadeIn(fitw(T("sai số = khối lượng xác suất của vùng lệch", 30, RED), 8.2).move_to([0, -0.2, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("m = 60:  thất bại đo được %s%%  (công thức: 4,6%%)" % vn(100 * F3, 1), 30, MINT), 8.3).move_to([0, -1.5, 0])), run_time=0.7)
        d2 = para("kết quả không phụ thuộc phân phối", 34, GOLD, y=-3.2, w=7.0)
        self.play(FadeIn(d2), run_time=0.7)
        self.play(FadeIn(fitw(T("miễn là huấn luyện và kiểm tra cùng phân phối", 26, SOFT), 8.2).move_to([0, -4.7, 0])), run_time=0.6)
        show_box(self, stmt_box(d2, "Tự do phân phối"), 0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- Valiant ----------
        e = self.beat("valiant")
        self.cap("Học là một bài toán độ phức tạp")
        d1 = para("số mẫu đa thức  +  thời gian đa thức", 36, INK, y=3.5, w=8.0)
        self.play(FadeIn(d1), run_time=0.7)
        show_box(self, stmt_box(d1, "Học được (Valiant)"))
        self.play(FadeIn(fitw(T("học được: ngưỡng, hội của các biến Boolean", 30, MINT), 8.2).move_to([0, 1.2, 0])), run_time=0.7)
        self.play(FadeIn(fitw(T("tin là khó: học được thì phá được mật mã", 30, RED), 8.2).move_to([0, -0.2, 0])), run_time=0.7)
        self.play(FadeIn(fitw(T("thống kê trả lời: cần bao nhiêu mẫu", 30, GOLD), 8.2).move_to([0, -1.8, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("độ phức tạp trả lời: có tính được nhanh không", 30, C2), 8.2).move_to([0, -3.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("PAC: xấp xỉ đúng với xác suất cao", SOFT), ("ngưỡng: m ≥ (1/ε) ln(1/δ)", GOLD),
               ("đúng với mọi phân phối dữ liệu", MINT), ("học là bài toán độ phức tạp", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.0) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Số mẫu"), 0.5)
        show_box(self, stmt_box(grp[2], "Tự do phân phối"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("ε = 0,1,  δ = 0,01", 40, GOLD, y=-3.2), para("m tối thiểu = ?", 36, INK, y=-4.4))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
