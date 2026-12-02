"""Reel demo hiệu ứng: 14 đa giác đều (n = 3..16) chung một cạnh đáy, mỗi bút chạy hết chu vi trong 8 giây, 3 vòng.
Render: REEL_LANG=vi manim -qh --frame_rate 30 polygon_race.py PolygonRace      (nén + nhạc: xem dòng polygon_race trong README.md)
Xem trước một khung: FX_T=3.5 manim -s -qh polygon_race.py PolygonRace
Dùng fx_glow.py (chấm phát sáng, vệt sao chổi, chớp đồng bộ, màu phổ). Không cần LaTeX (chỉ Text Unicode).
Số liệu được kiểm tra khi dựng: mọi đa giác có cạnh đáy = s, và đỉnh cuối trùng đỉnh đầu."""
import os
import numpy as np
from common import *
import common
from fx_glow import (spectral_n, PathFollower, glow_dot, comet_trail, lit_path, TimedPulse, typewriter, smooth)

BG = "#0b0e16"
config.background_color = BG
SERIF = "Times New Roman"
common.FONT = FONT = "Arial"

NS = list(range(3, 17))
NAMES = {3: "Tam giác", 4: "Tứ giác", 5: "Ngũ giác", 6: "Lục giác", 7: "Thất giác", 8: "Bát giác", 9: "Cửu giác",
         10: "Thập giác", 11: "Thập nhất giác", 12: "Thập nhị giác", 13: "Thập tam giác", 14: "Thập tứ giác",
         15: "Thập ngũ giác", 16: "Thập lục giác"}
TITLE = "14 đa giác chạy đua quanh một góc"
LAP, LAPS = 8.0, 3
TOTAL = LAP * LAPS
S = 1.62                     # cạnh chung (đơn vị khung; 1 đơn vị = 120 px)
Y0 = -2.95                   # độ cao cạnh đáy
A = np.array([-S / 2, Y0, 0.0])
FADE = 0.5                   # thời gian vệt sáng của vòng trước tắt dần sau mỗi lần gặp lại
DIM_OPACITY, LIT_WIDTH, DIM_WIDTH = 0.4, 3.0, 1.8


def polygon_points(n):
    """Đỉnh đa giác đều n cạnh, cạnh đáy A->B nằm ngang; đi từ A lên bên trái (theo chiều kim đồng hồ), cuối cùng quay về A."""
    R = S / (2 * np.sin(np.pi / n))
    C = np.array([0.0, Y0 + S / (2 * np.tan(np.pi / n)), 0.0])
    th0 = -np.pi / 2 - np.pi / n
    pts = [C + R * np.array([np.cos(th0 - 2 * np.pi * k / n), np.sin(th0 - 2 * np.pi * k / n), 0]) for k in range(n + 1)]
    assert np.allclose(pts[0], A, atol=1e-9) and np.allclose(pts[-1], A, atol=1e-9)
    assert np.allclose(pts[n - 1], [S / 2, Y0, 0], atol=1e-9), "đỉnh B phải ở cuối cạnh đáy"
    assert all(abs(np.linalg.norm(pts[k + 1] - pts[k]) - S) < 1e-9 for k in range(n))
    return pts


class PolygonRace(Scene):
    def construct(self):
        t = ValueTracker(0.0)
        T = lambda: t.get_value()
        def u_now():
            x = T()
            if x >= TOTAL:
                return 1.0
            return (x % LAP) / LAP

        # ---- tiêu đề (gõ chữ) + chú thích ----
        title = Text(TITLE, font=SERIF, font_size=36, color="#d8dbe6").move_to([0, 6.3, 0])
        cursor = typewriter(title, t, t0=0.15, dur=1.6)
        hint = Text("mỗi bút chạy một vòng trong 8 giây", font=FONT, font_size=20, color="#7b8294").move_to([0, 5.78, 0])
        hint.add_updater(lambda m: m.set_opacity(smooth((T() - 1.8) / 0.8)))
        hint.set_opacity(0)

        # ---- đa giác ----
        dims, ghosts, lits, verts, trails, pens, labels = (VGroup() for _ in range(7))
        followers = {}
        for n in NS:
            col = spectral_n(n - 3, len(NS))
            pts = polygon_points(n)
            fo = followers[n] = PathFollower(pts, closed=True)
            dims.add(VMobject().set_points_as_corners(pts).set_stroke(col, DIM_WIDTH, DIM_OPACITY))
            # vệt sáng của vòng trước, tắt dần sau mỗi lần gặp lại
            gh = VMobject().set_points_as_corners(pts).set_stroke(col, LIT_WIDTH, 0)
            gh.add_updater(lambda m, c=col: m.set_stroke(c, LIT_WIDTH, self._ghost(T())))
            ghosts.add(gh)
            lits.add(lit_path(fo, u_now, col, LIT_WIDTH, 1.0))
            # chấm đỉnh vừa đi qua
            vd = glow_dot(A, col, radius=0.05, halo=0.14, layers=5, peak=0.45, core_color=col)

            def vupd(m, fo=fo):
                if T() >= TOTAL:
                    return
                k = fo.vertex_index(u_now())
                m.move_to(fo.P[k % (len(fo.P) - 1)])
            vd.add_updater(vupd)
            verts.add(vd)
            # vệt sao chổi + chấm bút (độ dài vệt theo thời gian nên đuôi dài ra khi bút nhanh)
            pos_at = (lambda x, fo=fo: fo.point_at(min(x, TOTAL) / LAP))
            trails.add(comet_trail(pos_at, t, color=interpolate_color(ManimColor(col), WHITE, 0.55),
                                   length=0.55, n=16, width=(4.2, 0.4), opacity=(0.95, 0.0), t_min=0.0))
            pen = glow_dot(A, interpolate_color(ManimColor(col), WHITE, 0.45), radius=0.034, halo=0.12, layers=12, peak=0.42)
            pen.add_updater(lambda m, fo=fo: m.move_to(fo.point_at(min(T(), TOTAL) / LAP)))
            pens.add(pen)
            # số n dọc trục giữa
            top = max(p[1] for p in pts)
            lab = Text(str(n), font=FONT, font_size=16, color=col).move_to([0, top - 0.14, 0])
            labels.add(lab)

        # ---- chú giải 2 cột, công thức ----
        legend = VGroup()
        for i, n in enumerate(NS):
            col = spectral_n(n - 3, len(NS))
            c, r = (0, i) if n <= 10 else (1, i - 8)
            x_num, x_name = (-3.1, -2.55) if c == 0 else (0.45, 0.88)
            y = -3.5 - 0.285 * r
            num = Text(str(n), font=FONT, font_size=19, color=col).move_to([x_num, y, 0])
            nm = Text(NAMES[n], font=FONT, font_size=19, color="#d8dbe6").move_to([x_name, y, 0], aligned_edge=LEFT)
            nm.set_y(y)
            legend.add(num, nm)
        assert legend.get_right()[0] < 4.2 and legend.get_left()[0] > -4.2, "chú giải tràn khung"

        th = Text("θ", font=SERIF, font_size=44, color="#e8eaf2")
        sub = Text("n", font=SERIF, font_size=28, color="#e8eaf2", slant=ITALIC)
        eq = Text("=", font=SERIF, font_size=40, color="#e8eaf2")
        num_ = Text("(n − 2) · 180°", font=SERIF, font_size=38, color="#e8eaf2", t2s={"n": ITALIC})
        den = Text("n", font=SERIF, font_size=38, color="#e8eaf2", slant=ITALIC)
        bar = Line(LEFT * (num_.width / 2 + 0.1), RIGHT * (num_.width / 2 + 0.1), stroke_width=1.6, color="#e8eaf2")
        frac = VGroup(num_, bar, den).arrange(DOWN, buff=0.09)
        left = VGroup(th, sub, eq).arrange(RIGHT, buff=0.06)
        sub.shift(DOWN * 0.1 + LEFT * 0.03)
        eq.shift(RIGHT * 0.08)
        formula = VGroup(left, frac).arrange(RIGHT, buff=0.18).move_to([0, -6.15, 0])

        pulse = TimedPulse(t, [0.0, 8.0, 16.0, 24.0], point=A, color=WHITE, r_max=0.95, r_core=0.3)

        self.add(dims, ghosts, lits, verts, labels, trails, pens, pulse, title, cursor, hint, legend, formula)

        pt = os.environ.get("FX_T")
        if pt is not None:                      # xem trước một khung
            t.set_value(float(pt))
            for m in self.mobjects:
                m.update(0)
            return
        self.play(t.animate.set_value(TOTAL), run_time=TOTAL, rate_func=linear)

    @staticmethod
    def _ghost(x):
        """Độ đục của vệt vòng trước: sáng hẳn lúc gặp lại, tắt dần trong FADE giây (không áp dụng trước 8 s)."""
        for k in range(1, LAPS):
            d = x - k * LAP
            if 0 <= d < FADE:
                return 1.0 - smooth(d / FADE)
        return 0.0
