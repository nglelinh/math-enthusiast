"""Reel path-sum-heat-kernel (chương 6, bài 06_20 Tích phân đường: tình trạng toán học).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching path_sum_heat.py PathSumHeat
Đếm đường đi ±1 → nhị thức → nhân nhiệt; chuyển động Brown gồ ghề; pha dừng (xoắn Cornu); thể tích cầu đơn vị → 0;
Feynman–Kac bằng Monte Carlo.   Lời dẫn: vo_scripts_path_sum_heat.py.
"""
from math import comb, gamma, pi, sqrt, exp
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_path_sum_heat import BEATS

assert comb(10, 5) == 252
for n in (40, 160):
    err = max(abs(comb(n, (n + k) // 2) / 2 ** n / 2 - exp(-k * k / (2 * n)) / sqrt(2 * pi * n)) for k in range(-n, n + 1, 2))
    assert err < 0.02 / sqrt(n)
VOL = [pi ** (d / 2) / gamma(d / 2 + 1) for d in range(1, 21)]
assert int(np.argmax(VOL)) + 1 == 5 and VOL[-1] < 0.03
rng = np.random.default_rng(7)
WALK = rng.choice([-1, 1], size=(1500, 4000)).cumsum(axis=1)
FK_x0 = 0.0
f0 = lambda x: (np.abs(x) < 0.5).astype(float)
U_MC = f0(FK_x0 + WALK[:, 399] * 0.03).mean()
from math import erf
U_EX = erf(0.5 / sqrt(2 * 400 * 0.03 ** 2))
assert abs(U_MC - U_EX) < 0.05


class PathSumHeat(BeatScene):
    TITLE = "Tổng trên mọi đường đi"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Mỗi bước: trái hoặc phải")
        n = 30
        X0, Y0, DX, DY = 0.0, 4.4, 0.14, 0.17
        P = lambda step, pos: np.array([X0 + DX * pos, Y0 - DY * step, 0])
        hist = {}
        paths = VGroup()
        bars = VGroup()
        for batch in range(6):
            grp = VGroup()
            for _ in range(12 if batch < 2 else 30):
                s = np.concatenate([[0], rng.choice([-1, 1], n).cumsum()])
                col = interpolate_color(ManimColor(GOLD), ManimColor(MINT), rng.uniform())
                grp.add(VMobject(color=col, stroke_width=2, stroke_opacity=0.55).set_points_as_corners([P(k, s[k]) for k in range(n + 1)]))
                hist[s[-1]] = hist.get(s[-1], 0) + 1
            self.play(LaggedStart(*[Create(g) for g in grp], lag_ratio=0.05), run_time=1.6 if batch < 2 else 1.0)
            paths.add(grp)
            nb = VGroup(*[Rectangle(width=DX * 1.8, height=0.06 * c, stroke_width=0, fill_color=C2, fill_opacity=0.8).move_to([X0 + DX * k, -1.2 + 0.03 * c, 0]) for k, c in hist.items()])
            self.play(Transform(bars, nb) if len(bars) else FadeIn(nb), run_time=0.4)
            if not len(bars): bars = nb
        ff = fitw(T("điểm cuối dồn về giữa: hình chuông", 30, GOLD), 8.0).move_to([0, -2.4, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Quan sát"))
        self.hold(e)
        self.clear_stage()

        # ---------- count ----------
        e = self.beat("count")
        self.cap("Số đường đi = hệ số nhị thức")
        rows = 9
        nums = VGroup()
        for r in range(rows):
            for k in range(r + 1):
                v = comb(r, k)
                nums.add(T(str(v), 26, GOLD if r == rows - 1 else INK).move_to([(k - r / 2) * 0.9, 4.0 - 0.75 * r, 0]))
        self.play(LaggedStart(*[FadeIn(m, scale=1.4) for m in nums], lag_ratio=0.02), run_time=3.0)
        # một đường sáng qua tam giác
        pth = [0, 1, 1, 2, 3, 3, 4, 4, 5]
        pts = [np.array([(pth[r] - r / 2) * 0.9, 4.0 - 0.75 * r, 0]) for r in range(rows)]
        self.play(Create(VMobject(color=MINT, stroke_width=6).set_points_as_corners(pts)), run_time=2.0)
        ff = fitw(T("số đường n bước tới k = C(n, (n + k)/2)", 30, GOLD), 8.0).move_to([0, -3.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Đếm đường"))
        self.hold(e)
        self.clear_stage()

        # ---------- limit ----------
        e = self.beat("limit")
        self.cap("Giới hạn: nhân nhiệt")
        ox, oy, W, Hh = 0.0, -1.0, 4.0, 18.0
        ax = Line([-4.2, oy, 0], [4.2, oy, 0], color=DIM)
        self.play(FadeIn(ax), run_time=0.3)
        heat = VMobject(color=GOLD, stroke_width=6).set_points_smoothly([np.array([W * x, oy + 5.0 * exp(-9 * x * x / 2) / sqrt(2 * pi), 0]) for x in np.linspace(-1.05, 1.05, 120)])
        prev = None
        for nn, c in ((10, C2), (40, MINT), (160, C3)):
            bs = VGroup()
            for k in range(-nn, nn + 1, 2):
                x = k / sqrt(nn) / 3.0
                if abs(x) > 1.05: continue
                h = comb(nn, (nn + k) // 2) / 2 ** nn / 2 * sqrt(nn) * 5.0
                bs.add(Rectangle(width=max(W * 2 / sqrt(nn) / 3.0 * 0.85, 0.02), height=h, stroke_width=0, fill_color=c, fill_opacity=0.7).move_to([W * x, oy + h / 2, 0]))
            lab = T("n = %d" % nn, 28, c).move_to([0, 3.4, 0])
            if prev is None:
                self.play(FadeIn(bs), FadeIn(lab), run_time=1.0); prev = (bs, lab)
            else:
                self.play(ReplacementTransform(prev[0], bs), ReplacementTransform(prev[1], lab), run_time=1.4); prev = (bs, lab)
            self.wait(0.5)
        self.play(Create(heat), run_time=1.5)
        ff = fitw(T("p(t, x) = exp(−x²/4t) / √(4πt)", 32, GOLD), 8.0).move_to([0, -2.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Nhân nhiệt"))
        self.hold(e)
        self.clear_stage()

        # ---------- wiener ----------
        e = self.beat("wiener")
        self.cap("Chuyển động Brown: phóng to vẫn gồ ghề")
        path = WALK[0]
        def seg(a, b, y0, h, col):
            s = path[a:b]; xs = np.linspace(-4.0, 4.0, len(s))
            s = (s - s.min()) / max(1, s.max() - s.min())
            idx = np.linspace(0, len(s) - 1, min(len(s), 600)).astype(int)
            return VMobject(color=col, stroke_width=2.5).set_points_as_corners([np.array([xs[i], y0 + h * s[i], 0]) for i in idx])
        s1 = seg(0, 4000, 2.6, 1.8, MINT); self.play(Create(s1), run_time=2.0)
        box1 = Rectangle(width=1.6, height=1.9, color=GOLD).move_to([-0.8, 3.5, 0])
        self.play(Create(box1), run_time=0.4)
        s2 = seg(1600, 2400, -0.4, 1.8, GOLD); self.play(TransformFromCopy(box1, s2), run_time=1.4)
        box2 = Rectangle(width=1.6, height=1.9, color=RED).move_to([0.4, 0.5, 0])
        self.play(Create(box2), run_time=0.4)
        s3 = seg(1960, 2120, -3.4, 1.8, RED); self.play(TransformFromCopy(box2, s3), run_time=1.4)
        ff = fitw(T("liên tục nhưng không khả vi ở đâu cả", 30, GOLD), 8.0).move_to([0, -4.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Độ đo Wiener"))
        self.hold(e)
        self.clear_stage()

        # ---------- phase ----------
        e = self.beat("phase")
        self.cap("Cộng các pha: nguyên lý pha dừng")
        xs = np.linspace(-3.2, 3.2, 260)
        dx = xs[1] - xs[0]
        z = np.concatenate([[0], np.cumsum(np.exp(1j * xs ** 2) * dx)])
        z = z - z.mean() if False else z
        sc = 2.4; c0 = np.array([0, 1.2, 0]) - sc * np.array([z[-1].real / 2, z[-1].imag / 2, 0])
        pts = [c0 + sc * np.array([w.real, w.imag, 0]) for w in z]
        kt = ValueTracker(1)
        def chain():
            k = int(kt.get_value())
            g = VGroup(VMobject(stroke_width=3).set_points_as_corners(pts[:k + 1]).set_color_by_gradient(C2, MINT, GOLD, MINT, C2))
            g.add(Dot(pts[k], radius=0.08, color=GOLD))
            return g
        Cc = always_redraw(chain); self.add(Cc)
        self.play(kt.animate.set_value(len(pts) - 1), run_time=7.0, rate_func=linear)
        self.play(FadeIn(T("xa điểm dừng: cuộn tròn, triệt tiêu", 26, C2).move_to([0, 4.2, 0])), FadeIn(T("gần điểm dừng: cộng dồn", 26, GOLD).move_to([0, -1.6, 0])), run_time=0.6)
        ff = fitw(T("Σ exp(iS/ħ): đường cổ điển δS = 0 chiếm ưu thế", 30, GOLD), 8.0).move_to([0, -3.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Pha dừng"))
        self.hold(e)
        self.clear_stage()

        # ---------- measure ----------
        e = self.beat("measure")
        self.cap("Thể tích cầu đơn vị theo số chiều")
        ox, oy = -3.8, -1.6
        bs = VGroup()
        for d, v in enumerate(VOL, start=1):
            bs.add(Rectangle(width=0.3, height=0.85 * v, stroke_width=0, fill_color=interpolate_color(ManimColor(MINT), ManimColor(RED), d / 20), fill_opacity=0.85).move_to([ox + 0.38 * d, oy + 0.425 * v, 0]))
        self.play(FadeIn(Line([ox, oy, 0], [ox + 8.0, oy, 0], color=DIM)), run_time=0.3)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bs], lag_ratio=0.12), run_time=4.0)
        self.play(FadeIn(T("d = 5", 24, GOLD).move_to([ox + 0.38 * 5, oy + 0.85 * VOL[4] + 0.35, 0])), FadeIn(T("d = 20", 24, RED).move_to([ox + 0.38 * 20, oy + 0.45, 0])), run_time=0.5)
        ff = fitw(T("vô hạn chiều: không có độ đo Lebesgue", 32, GOLD), 8.0).move_to([0, -3.2, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Vấn đề độ đo"))
        self.hold(e)
        self.clear_stage()

        # ---------- footholds ----------
        e = self.beat("footholds")
        self.cap("Thời gian ảo: Feynman–Kac")
        ff = fitw(T("u(t, x) = E[ f(x + Bₜ) ]", 36, GOLD), 7.0).move_to([0, 4.0, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Feynman–Kac"))
        ys = np.linspace(2.6, -1.6, 60)
        walkers = VGroup()
        for i in range(60):
            s = WALK[i, :400:8] * 0.03 * 4.0
            walkers.add(VMobject(color=MINT if abs(WALK[i, 399] * 0.03) < 0.5 else C2, stroke_width=1.5, stroke_opacity=0.6).set_points_as_corners([np.array([s[k], 2.8 - 4.4 * k / len(s), 0]) for k in range(len(s))]))
        self.play(FadeIn(Rectangle(width=4.0, height=0.25, color=GOLD, fill_opacity=0.3).move_to([0, -1.75, 0])), run_time=0.3)
        self.play(LaggedStart(*[Create(w) for w in walkers], lag_ratio=0.04), run_time=4.0)
        r = fitw(T(("trung bình 1500 đường: %.3f    chính xác: %.3f" % (U_MC, U_EX)).replace(".", ","), 28, INK), 8.2).move_to([0, -2.6, 0])
        self.play(FadeIn(r), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("đếm đường trên lưới: nhị thức", SOFT), ("giới hạn: nhân nhiệt, độ đo Wiener", MINT), ("Feynman: cộng pha, pha dừng", GOLD), ("thời gian thực: vẫn còn mở", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for rr in grp:
            self.play(FadeIn(rr, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Chặt chẽ"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("10 bước ±1, từ 0 về 0", 40, GOLD, y=1.0, w=8.0), para("có bao nhiêu đường?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
