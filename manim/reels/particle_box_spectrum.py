"""Reel particle-box-spectrum (chương 6, bài 06_18 Không gian Hilbert và lý thuyết phổ).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching particle_box_spectrum.py ParticleBoxSpectrum
Hạt trong hộp: −d²/dx², ψ(0)=ψ(1)=0, trị riêng (nπ)²; ma trận sai phân hội tụ; chồng chập dao động;
thảm lượng tử và hồi sinh (đơn vị E_n = n², chu kỳ 2π).   Lời dẫn: vo_scripts_particle_box_spectrum.py.
"""
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_particle_box_spectrum import BEATS


def fd_eigs(N):
    h = 1.0 / (N + 1)
    M = (np.diag(2 * np.ones(N)) - np.diag(np.ones(N - 1), 1) - np.diag(np.ones(N - 1), -1)) / h ** 2
    return np.sort(np.linalg.eigvalsh(M))


EV = {N: fd_eigs(N)[:4] / np.pi ** 2 for N in (10, 20, 200)}
assert all(abs(EV[200][n - 1] - n * n) / (n * n) < 1e-3 for n in range(1, 5))
assert EV[10][3] < 16 * 0.97
XS = np.linspace(0, 1, 301)
NM = 40
x0, sg, k0 = 0.3, 0.07, 0.0
g0 = np.exp(-((XS - x0) / sg) ** 2 / 2) * np.exp(1j * k0 * XS)
BASIS = np.array([np.sqrt(2) * np.sin(n * np.pi * XS) for n in range(1, NM + 1)])
CN = BASIS @ g0 * (XS[1] - XS[0])
CN /= np.linalg.norm(CN)
EN = np.arange(1, NM + 1) ** 2


def psi(t):
    return (CN * np.exp(-1j * EN * t)) @ BASIS


assert np.allclose(np.abs(psi(2 * np.pi)), np.abs(psi(0)), atol=1e-9)
assert np.allclose(np.abs(psi(np.pi)), np.abs(psi(0))[::-1], atol=1e-9)
assert abs(2 * np.pi / (9 - 1) - np.pi / 4) < 1e-12
BX0, BX1, BY = -3.8, 3.8, 0.0


def sx(x):
    return BX0 + (BX1 - BX0) * x


class ParticleBoxSpectrum(BeatScene):
    TITLE = "Hạt trong hộp: phổ và hồi sinh"
    VO = {n: s for _, n, s in BEATS}

    def box(self, y0, h):
        return VGroup(Line([sx(0), y0, 0], [sx(0), y0 + h, 0], color=SOFT, stroke_width=6), Line([sx(1), y0, 0], [sx(1), y0 + h, 0], color=SOFT, stroke_width=6), Line([sx(0), y0, 0], [sx(1), y0, 0], color=DIM, stroke_width=2))

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Sóng dừng trong hộp")
        tt = ValueTracker(0.0)
        cols = [GOLD, MINT, C2, RED]
        ys = [-2.6, -0.6, 1.4, 3.4]
        self.play(*[FadeIn(self.box(y - 0.8, 1.6)) for y in ys], run_time=0.6)
        waves = VGroup()
        for n in range(1, 5):
            y = ys[n - 1]
            w = always_redraw(lambda n=n, y=y: VMobject(color=cols[n - 1], stroke_width=6).set_points_smoothly([np.array([sx(x), y + 0.7 * np.sin(n * np.pi * x) * np.cos(0.25 * n * n * tt.get_value()), 0]) for x in np.linspace(0, 1, 80)]))
            waves.add(w)
            self.add(w)
            self.play(FadeIn(T("n = %d" % n, 24, cols[n - 1]).move_to([sx(1) + 0.45, y + 0.9, 0])), run_time=0.3)
        self.play(tt.animate.set_value(14.0), run_time=7.0, rate_func=linear)
        ff = fitw(T("ψₙ(x) = √2 sin(nπx),  ψ(0) = ψ(1) = 0", 30, GOLD), 8.0).move_to([0, -4.7, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Hàm riêng"))
        self.hold(e)
        self.clear_stage()

        # ---------- ladder ----------
        e = self.beat("ladder")
        self.cap("Trị riêng tăng như n²")
        ff = fitw(T("H = −d²/dx² tự liên hợp ⇒ cơ sở trực chuẩn", 30, GOLD), 8.0).move_to([0, 4.2, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Định lý phổ"))
        base = -4.2
        lv = VGroup()
        for n in range(1, 5):
            y = base + 0.4 * n * n
            ln = Line([-3.0, y, 0], [3.0, y, 0], color=cols[n - 1], stroke_width=5)
            lb = T("E = %d·π²" % (n * n), 24, cols[n - 1]).next_to(ln, RIGHT, buff=0.2)
            wv = VMobject(color=cols[n - 1], stroke_width=3).set_points_smoothly([np.array([-3.0 + 6 * x, y + 0.3 * np.sin(n * np.pi * x), 0]) for x in np.linspace(0, 1, 60)])
            self.play(Create(ln), FadeIn(lb), Create(wv), run_time=1.0)
            lv.add(ln, lb, wv)
        self.play(Indicate(lv, color=WHITE, scale_factor=1.03), run_time=1.0)
        self.hold(e)
        self.clear_stage()

        # ---------- matrix ----------
        e = self.beat("matrix")
        self.cap("Ma trận sai phân xấp xỉ phổ")
        mt = VGroup(*[T(r, 26, INK) for r in ("[  2  −1   0   0 ]", "[ −1   2  −1   0 ]", "[  0  −1   2  −1 ]", "[  0   0  −1   2 ]")]).arrange(DOWN, buff=0.15).move_to([0, 3.4, 0])
        self.play(FadeIn(mt), FadeIn(T("× (N+1)²", 26, SOFT).next_to(mt, RIGHT, buff=0.3)), run_time=0.8)
        ox, oy = -3.4, -4.2
        sy = lambda v: oy + 0.27 * v
        tg = VGroup(*[DashedLine([ox, sy(n * n), 0], [ox + 7.0, sy(n * n), 0], color=DIM) for n in range(1, 5)])
        tl = VGroup(*[T("%d" % (n * n), 22, SOFT).move_to([ox - 0.35, sy(n * n), 0]) for n in range(1, 5)])
        self.play(Create(tg), FadeIn(tl), run_time=0.6)
        for k, N in enumerate((10, 20, 200)):
            x = ox + 1.0 + 2.3 * k
            bars = VGroup(*[Line([x - 0.5, sy(v), 0], [x + 0.5, sy(v), 0], color=cols[i], stroke_width=8) for i, v in enumerate(EV[N])])
            self.play(LaggedStart(*[GrowFromCenter(b) for b in bars], lag_ratio=0.2), FadeIn(T("N = %d" % N, 24, INK).move_to([x, oy - 0.4, 0])), run_time=1.2)
            self.wait(0.4)
        ff = fitw(T("trị riêng / π² → 1, 4, 9, 16", 30, GOLD), 8.0).move_to([0, 1.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Hội tụ"))
        self.hold(e)
        self.clear_stage()

        # ---------- superpose ----------
        e = self.beat("superpose")
        self.cap("Chồng chập: (ψ₁ + ψ₂)/√2")
        self.play(FadeIn(self.box(-0.5, 3.6)), run_time=0.4)
        st = ValueTracker(0.0)
        def dens():
            t = st.get_value()
            p = (np.sqrt(2) * np.sin(np.pi * XS) * np.exp(-1j * t) + np.sqrt(2) * np.sin(2 * np.pi * XS) * np.exp(-4j * t)) / np.sqrt(2)
            d = np.abs(p) ** 2
            pts = [np.array([sx(x), -0.5 + 0.9 * v, 0]) for x, v in zip(XS[::3], d[::3])]
            area = VMobject(stroke_width=0, fill_color=MINT, fill_opacity=0.35).set_points_as_corners([np.array([sx(0), -0.5, 0])] + pts + [np.array([sx(1), -0.5, 0])])
            mx = (XS * d).sum() * (XS[1] - XS[0])
            return VGroup(area, VMobject(color=MINT, stroke_width=5).set_points_smoothly(pts), Dot([sx(mx), -0.8, 0], radius=0.12, color=GOLD))
        Dn = always_redraw(dens); self.add(Dn)
        nt = always_redraw(lambda: T(("t = %.2f    ∫|ψ|² = 1,000" % st.get_value()).replace(".", ","), 26, INK).move_to([0, -1.6, 0]))
        self.add(nt)
        self.play(st.animate.set_value(4 * np.pi / 3 * 2), run_time=8.0, rate_func=linear)
        ff = fitw(T("chu kỳ = 2π / (E₂ − E₁)", 32, GOLD), 8.0).move_to([0, -3.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Dao động"))
        self.play(FadeIn(fitw(T("tiến hoá unita: tổng xác suất luôn bằng 1", 28, MINT), 8.2).move_to([0, -4.4, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- carpet ----------
        e = self.beat("carpet")
        self.cap("Tấm thảm lượng tử")
        ct = ValueTracker(0.0)
        def pk():
            d = np.abs(psi(ct.get_value())) ** 2
            d = d / 8.0
            pts = [np.array([sx(x), 2.6 + min(v, 1.6), 0]) for x, v in zip(XS[::2], d[::2])]
            return VMobject(color=GOLD, stroke_width=4).set_points_smoothly(pts)
        self.play(FadeIn(self.box(2.6, 1.8)), run_time=0.3)
        P = always_redraw(pk); self.add(P)
        # thảm: ảnh x theo t
        TT = np.linspace(0, 2 * np.pi, 900)
        img = np.array([np.abs(psi(t)) ** 2 for t in TT])
        img = np.clip(img / np.percentile(img, 99.5), 0, 1) ** 0.85
        cmap = np.array([[10, 12, 40], [60, 30, 140], [40, 170, 200], [141, 255, 189], [245, 197, 66]], float)
        idx = img * (len(cmap) - 1); lo = np.floor(idx).astype(int).clip(0, len(cmap) - 2); fr = (idx - lo)[..., None]
        rgb = (cmap[lo] * (1 - fr) + cmap[lo + 1] * fr).astype(np.uint8)
        im = ImageMobject(rgb).stretch_to_fit_width(7.6).stretch_to_fit_height(5.6).move_to([0, -1.6, 0])
        self.play(ct.animate.set_value(0.3), run_time=3.0, rate_func=linear)
        self.play(FadeIn(im), ct.animate.set_value(0.8), run_time=2.0, rate_func=linear)
        tl = always_redraw(lambda: Line([-3.8, 1.2 - 5.6 * ct.get_value() / (2 * np.pi), 0], [3.8, 1.2 - 5.6 * ct.get_value() / (2 * np.pi), 0], color=WHITE, stroke_width=2))
        self.add(tl)
        self.play(ct.animate.set_value(2 * np.pi), run_time=9.0, rate_func=linear)
        self.play(FadeIn(T("x →", 22, SOFT).move_to([3.4, 1.5, 0])), FadeIn(T("t ↓", 22, SOFT).move_to([-4.2, 1.0, 0])), run_time=0.4)
        self.hold(e)
        self.remove(P, tl)
        self.play(FadeOut(im), run_time=0.4)
        self.clear_stage()

        # ---------- revival ----------
        e = self.beat("revival")
        self.cap("Hồi sinh sau một chu kỳ")
        rows = [(0.0, "t = 0", GOLD), (np.pi, "t = π: đối xứng", MINT), (2 * np.pi, "t = 2π: như cũ", RED)]
        for k, (t, lab, c) in enumerate(rows):
            y = 3.0 - 2.2 * k
            d = np.abs(psi(t)) ** 2 / 8.0
            self.play(FadeIn(self.box(y, 1.5)), run_time=0.3)
            cv = VMobject(color=c, stroke_width=5).set_points_smoothly([np.array([sx(x), y + min(v, 1.4), 0]) for x, v in zip(XS[::2], d[::2])])
            self.play(Create(cv), FadeIn(T(lab, 24, c).move_to([0, y - 0.35, 0])), run_time=1.2)
            self.wait(0.4)
        ff = fitw(T("Eₙ = n² ⇒ mọi pha exp(−in²t) về 1 khi t = 2π", 30, GOLD), 8.0).move_to([0, -4.0, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Hồi sinh lượng tử"))
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("H tự liên hợp, trị riêng (nπ)²", SOFT), ("hàm riêng: cơ sở trực chuẩn", MINT), ("ma trận hữu hạn xấp xỉ phổ", GOLD), ("phổ số nguyên ⇒ hồi sinh", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[0], "Định lý phổ"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("(ψ₁ + ψ₃)/√2,   Eₙ = n²", 38, GOLD, y=1.0, w=8.0), para("chu kỳ dao động = ?", 36, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
