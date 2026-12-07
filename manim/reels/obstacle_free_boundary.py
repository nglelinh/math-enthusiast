"""Reel obstacle-free-boundary (chương 8, bài 08_08 Caffarelli).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching obstacle_free_boundary.py ObstacleFreeBoundary
Bài toán chướng ngại 1D: φ(x)=1−8(x−1/2)², u(0)=u(1)=0, u≥φ, u''≤0.  PSOR hội tụ về nghiệm tường minh.
Lời dẫn: vo_scripts_obstacle_free_boundary.py.
"""
import numpy as np
from math import sqrt
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_obstacle_free_boundary import BEATS

phi = lambda x: 1 - 8 * (np.asarray(x) - 0.5) ** 2
A = sqrt(1 / 8)
M = -16 * (A - 0.5)
assert abs(phi(A) - M * A) < 1e-12 and abs(-16 * (A - 0.5) - M) < 1e-12


def exact(x):
    x = np.asarray(x, dtype=float)
    return np.where(x < A, M * x, np.where(x > 1 - A, M * (1 - x), phi(x)))


NG = 100
XG = np.linspace(0, 1, NG + 1)


def psor(iters):
    u = np.maximum(phi(XG), 0.0); u[0] = u[-1] = 0.0
    snaps = {0: u.copy()}
    for it in range(1, max(iters) + 1):
        for i in range(1, NG):
            u[i] = max(0.5 * (u[i - 1] + u[i + 1]), phi(XG[i]))
        if it in iters:
            snaps[it] = u.copy()
    return snaps


ITS = [1, 5, 20, 80, 300, 1500, 8000]
SN = psor(ITS)
assert np.max(np.abs(SN[8000] - exact(XG))) < 4e-3
assert np.all(SN[8000] >= phi(XG) - 1e-12)
hh = lambda h: sqrt((2 - h) / 8)


def exact_h(x, h):
    x = np.asarray(x, dtype=float)
    ph = h - 8 * (x - 0.5) ** 2
    if h < 0:
        return np.zeros_like(x)
    a = hh(h); m = -16 * (a - 0.5)
    return np.where(x < a, m * x, np.where(x > 1 - a, m * (1 - x), ph))


for h_ in (0.0, 0.4, 1.0, 1.5, 1.9):
    xx = np.linspace(0, 1, 401)
    u_ = exact_h(xx, h_)
    assert np.all(u_ >= h_ - 8 * (xx - 0.5) ** 2 - 1e-12) and abs(u_[0]) < 1e-12 and abs(u_[-1]) < 1e-12
    if h_ > 0:
        assert abs(np.gradient(u_, xx)[int(401 * hh(h_)) - 3] - np.gradient(u_, xx)[int(401 * hh(h_)) + 3]) < 0.5
assert abs(hh(1.5) - 0.25) < 1e-12
assert abs(hh(1.0) - A) < 1e-12 and hh(1.5) < hh(1.0) and abs(hh(1.5) - 0.25) < 1e-12


class ObstacleFreeBoundary(BeatScene):
    TITLE = "Bài toán chướng ngại và biên tự do"
    VO = {n: s for _, n, s in BEATS}
    W, SY = 8.0, 1.5
    CX, CY = 0.0, 1.8

    def P(self, x, y):
        return np.array([self.CX + self.W * (x - 0.5), self.CY + self.SY * y, 0])

    def curve(self, f, a=0.0, b=1.0, color=INK, w=6, n=240):
        xs = np.linspace(a, b, n)
        return VMobject(color=color, stroke_width=w).set_points_smoothly([self.P(x, float(f(x))) for x in xs])

    def curve_pts(self, xs, ys, color=INK, w=6):
        return VMobject(color=color, stroke_width=w).set_points_smoothly([self.P(x, float(y)) for x, y in zip(xs, ys)])

    def base(self):
        g = VGroup()
        g.add(Line(self.P(0, 0), self.P(1, 0), color=DIM, stroke_width=2))
        g.add(Dot(self.P(0, 0), radius=0.12, color=GOLD), Dot(self.P(1, 0), radius=0.12, color=GOLD))
        return g

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Dây căng trên vật chướng ngại")
        bs = self.base()
        self.play(FadeIn(bs), run_time=0.6)
        ob = self.curve(phi, 0.0, 1.0, C1, 7)
        fill = Polygon(self.P(0, -1.2), *[self.P(x, float(phi(x))) for x in np.linspace(0, 1, 80)], self.P(1, -1.2), stroke_width=0, fill_color=C1, fill_opacity=0.18)
        self.play(Create(ob), FadeIn(fill), run_time=1.6)
        self.play(FadeIn(T("vật chướng ngại φ", 28, C1).move_to(self.P(0.5, 1.0) + 0.55 * UP)), run_time=0.5)
        self.play(FadeIn(T("(0,0)", 24, GOLD).move_to(self.P(0, 0) + 0.6 * DOWN)), FadeIn(T("(1,0)", 24, GOLD).move_to(self.P(1, 0) + 0.6 * DOWN)), run_time=0.5)
        self.play(FadeIn(fitw(T("dây không được thấp hơn φ", 32, GOLD), 8.2).move_to([0, -2.4, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("hình dạng dây? chỗ nào nó chạm φ?", 32, MINT), 8.2).move_to([0, -3.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage(keep=(bs, ob, fill))

        # ---------- relax ----------
        e = self.beat("relax")
        self.cap("Làm trơn rồi ép lên vật chướng ngại")
        u = self.curve_pts(XG, SN[0], MINT, 6)
        self.play(Create(u), run_time=1.0)
        lab = T("vòng lặp 0", 32, GOLD).move_to([0, -2.3, 0])
        self.add(lab)
        for it in ITS:
            nu = self.curve_pts(XG, SN[it], MINT, 6)
            nl = T("vòng lặp %d" % it, 32, GOLD).move_to([0, -2.3, 0])
            self.play(Transform(u, nu), Transform(lab, nl), run_time=1.5)
            self.wait(0.3)
        self.play(FadeIn(fitw(T("u(x) ← max( (u(x−h)+u(x+h))/2 , φ(x) )", 28, INK), 8.2).move_to([0, -3.5, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("Gauss–Seidel có chiếu: hội tụ về nghiệm", 30, MINT), 8.2).move_to([0, -4.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage(keep=(bs, ob, fill, u))

        # ---------- free ----------
        e = self.beat("free")
        self.cap("Biên tự do: nơi dây rời vật")
        ex = self.curve(exact, 0.0, 1.0, MINT, 6)
        self.play(Transform(u, ex), run_time=0.8)
        contact = self.curve(phi, A, 1 - A, GOLD, 10)
        self.play(Create(contact), run_time=1.0)
        pts = VGroup(Dot(self.P(A, float(phi(A))), radius=0.15, color=RED), Dot(self.P(1 - A, float(phi(A))), radius=0.15, color=RED))
        self.play(FadeIn(pts), run_time=0.6)
        self.play(FadeIn(T("x = 0,354", 24, RED).move_to(self.P(A, 0) + 0.75 * DOWN + 0.2 * LEFT)), FadeIn(T("x = 0,646", 24, RED).move_to(self.P(1 - A, 0) + 0.75 * DOWN + 0.2 * RIGHT)), run_time=0.6)
        ff = fitw(T("biên tự do: x = 1/(2√2) và 1 − 1/(2√2)", 30, GOLD), 8.0).move_to([0, -2.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Biên tự do"))
        self.play(FadeIn(fitw(T("hai đoạn thẳng + một đoạn trùng vật", 30, MINT), 8.2).move_to([0, -4.0, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- regular ----------
        e = self.beat("regular")
        self.cap("Độ trơn của nghiệm")
        xs = np.linspace(0, 1, 300)
        up = np.where(xs < A, M, np.where(xs > 1 - A, -M, -16 * (xs - 0.5)))
        upp = np.where((xs < A) | (xs > 1 - A), 0.0, -16.0)
        g1 = VMobject(color=MINT, stroke_width=6).set_points_smoothly([np.array([-4 + 8 * x, 2.9 + 0.42 * y, 0]) for x, y in zip(xs, up)])
        self.play(FadeIn(T("u′ (liên tục)", 28, MINT).move_to([0, 4.4, 0])), Create(g1), run_time=1.8)
        segs = VGroup()
        for (a, b, v) in ((0, A, 0.0), (A, 1 - A, -16.0), (1 - A, 1, 0.0)):
            segs.add(Line([-4 + 8 * a, 0.0 + 0.1 * v, 0], [-4 + 8 * b, 0.0 + 0.1 * v, 0], color=GOLD, stroke_width=7))
        self.play(FadeIn(T("u″ (nhảy)", 28, GOLD).move_to([0, 1.1, 0])), Create(segs), run_time=1.8)
        self.play(FadeIn(fitw(T("u″: 0 → −16 → 0 tại biên tự do", 28, GOLD), 8.2).move_to([0, -2.4, 0])), run_time=0.6)
        ff = fitw(X("{a|u ∈ C^{1,1} :} {b|u′ liên tục, u″ bị chặn}", 40, cols={"a": GOLD, "b": GOLD}), 8.0).move_to([0, -3.7, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Chính quy tối ưu"))
        self.hold(e)
        self.clear_stage()

        # ---------- raise ----------
        e = self.beat("raise")
        self.cap("Nâng vật chướng ngại: biên tự do dịch chuyển")
        self.SY = 1.25
        bs = self.base()
        self.play(FadeIn(bs), run_time=0.5)
        hs = [-0.4, 0.0, 0.4, 0.8, 1.2, 1.6, 1.9]
        phh = lambda h: (lambda x: h - 8 * (np.asarray(x) - 0.5) ** 2)
        ob = self.curve(phh(hs[0]), 0.0, 1.0, C1, 7)
        sol = self.curve(lambda x: exact_h(x, hs[0]), 0.0, 1.0, MINT, 6)
        rd = fitw(T("h = %s" % ("%.1f" % hs[0]).replace(".", ","), 34, GOLD), 8.2).move_to([0, -2.6, 0])
        self.play(Create(ob), Create(sol), FadeIn(rd), run_time=1.2)
        con = None
        for h in hs[1:]:
            nob = self.curve(phh(h), 0.0, 1.0, C1, 7)
            nsol = self.curve(lambda x, h=h: exact_h(x, h), 0.0, 1.0, MINT, 6)
            txt = "h = %s" % ("%.1f" % h).replace(".", ",")
            if h > 0:
                txt += "   biên tự do x = %s" % ("%.3f" % hh(h)).replace(".", ",")
            nrd = fitw(T(txt, 32, GOLD), 8.2).move_to([0, -2.6, 0])
            if h > 0:
                ncon = self.curve(phh(h), hh(h), 1 - hh(h), GOLD, 10)
                if con is None:
                    self.play(Transform(ob, nob), Transform(sol, nsol), Transform(rd, nrd), Create(ncon), run_time=1.8)
                    con = ncon
                else:
                    self.play(Transform(ob, nob), Transform(sol, nsol), Transform(rd, nrd), Transform(con, ncon), run_time=1.8)
            else:
                self.play(Transform(ob, nob), Transform(sol, nsol), Transform(rd, nrd), run_time=1.8)
            self.wait(0.8)
        self.play(FadeIn(fitw(T("h < 0: không chạm · h tăng: tiếp xúc rộng ra", 28, MINT), 8.2).move_to([0, -3.7, 0])), run_time=0.6)
        ff = fitw(T("biên tự do: x = √((2 − h)/8)", 36, GOLD), 7.6).move_to([0, -5.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Biên tự do"))
        self.hold(e)
        self.clear_stage()

        # ---------- Caffarelli ----------
        e = self.beat("caffarelli")
        self.cap("Caffarelli: nhiều chiều")
        t1 = fitw(X("{a|nghiệm có độ chính quy tối ưu} {b|C^{1,1}}", 36, cols={"b": GOLD}), 7.6).move_to([0, 3.6, 0])
        self.play(FadeIn(t1), run_time=0.7)
        t2 = para("biên tự do trơn ở hầu hết mọi điểm", 34, GOLD, y=1.7, w=7.4)
        self.play(FadeIn(t2), run_time=0.7)
        show_box(self, stmt_box(t2, "Định lý Caffarelli"))
        self.play(FadeIn(fitw(T("chỉ còn tập nhỏ điểm kỳ dị", 32, RED), 8.2).move_to([0, -0.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("vùng tiếp xúc có thể thu lại hay mọc nhọn", 28, SOFT), 8.2).move_to([0, -1.9, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("nghiệm = năng lượng nhỏ nhất, u ≥ φ", SOFT), ("đoạn thẳng + đoạn trùng vật", MINT), ("biên tự do là ẩn số", GOLD), ("u′ liên tục, u″ có thể nhảy", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[2], "Biên tự do"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("nâng đỉnh vòm lên h = 1,5", 38, GOLD, y=1.0, w=8.0), para("biên tự do bên trái ở đâu?", 40, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
