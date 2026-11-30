"""Reel: định lý Stokes (lưu số, rota, Green, Stokes, mặt khác nhau cùng biên, ví dụ F = (−y, x, 0)).
Render: REEL_LANG=vi manim -qh stokes_reel.py StokesReel   (lời đọc + nhạc: stokes_vo.py)
Khung 1080x1920 như các reel khác, nhưng nền đen, trường vectơ xám mờ, đường C hồng, mặt S cam
(theo mẫu reel Stokes của Mathswithmuza). Công thức viết bằng Text Unicode (không cần LaTeX). Chỉ có bản tiếng Việt."""
from common import *
import json, os, re
import numpy as np

config.background_color = "#000000"
YEL = "#ffe066"
MAG = "#ff4fd8"
ORG = "#ffa630"
GREY = "#8a8f99"
WORDS_PS = 3.0
VO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vo", "stokes")

# ---------------- toán: kiểm tra mọi con số trước khi vẽ ----------------
TT = np.linspace(0, 2 * np.pi, 20001)


def blob_r(t):
    return 1 + 0.17 * np.cos(3 * t + 0.5) + 0.07 * np.sin(2 * t)


def circ_cumulative(scale):
    """lưu số tích luỹ của F = (−y, x) dọc đường cong blob (toạ độ địa phương, nhân scale)."""
    r = blob_r(TT) * scale
    x, y = r * np.cos(TT), r * np.sin(TT)
    dx, dy = np.gradient(x, TT), np.gradient(y, TT)
    integrand = -y * dx + x * dy
    cum = np.concatenate([[0], np.cumsum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(TT))])
    area = 0.5 * np.trapezoid(blob_r(TT) ** 2 * scale ** 2, TT)
    return cum, area


_cum, _area = circ_cumulative(1.0)
assert abs(_cum[-1] - 2 * _area) < 1e-6          # Green: lưu số = 2 · diện tích
# ví dụ: đường tròn đơn vị, đĩa, nửa mặt cầu
_t = TT
_line = np.trapezoid(np.sin(_t) ** 2 + np.cos(_t) ** 2, _t)
assert abs(_line - 2 * np.pi) < 1e-9
_disk = 2 * np.pi * 1 ** 2
th, ph = np.meshgrid(np.linspace(0, np.pi / 2, 801), np.linspace(0, 2 * np.pi, 801), indexing="ij")
_hemi = np.trapezoid(np.trapezoid(2 * np.cos(th) * np.sin(th), ph[0], axis=1), th[:, 0])  # (0,0,2)·n dS, n = vị trí
assert abs(_disk - 2 * np.pi) < 1e-12 and abs(_hemi - 2 * np.pi) < 1e-4
assert f"{2 * np.pi:.2f}" == "6.28"


def M(s, size=40, color=WHITE):
    """Công thức một dòng bằng Text Unicode (máy không có LaTeX đầy đủ).
    Cú pháp: _{chỉ số dưới}, ^{số mũ}, _^{dưới}{trên} (xếp chồng, cho cận tích phân)."""
    toks = re.findall(r"_\^\{([^}]*)\}\{([^}]*)\}|_\{([^}]*)\}|\^\{([^}]*)\}|([^_^]+)", s)
    g = VGroup()
    x = 0.0

    def piece(txt, sz, dy, x0):
        m = Text("|" + txt, font=FONT, font_size=sz, color=color)
        bar = m[0]
        m.shift(np.array([x0 - bar.get_right()[0], dy - bar.get_center()[1], 0]))
        m.remove(bar)
        return m
    for lo_hi_lo, lo_hi_hi, sub, sup, norm in toks:
        if norm:
            for part in re.split(r"([∮∬∫])", norm):
                if not part:
                    continue
                big = part in "∮∬∫"
                m = piece(part, size * (1.45 if big else 1), -size * 0.0012 if big else 0, x)
                x = m.get_right()[0] + (0.06 if big else 0.03)
                g.add(m)
        elif sub or sup:
            t, dy = (sub, -size * 0.0055) if sub else (sup, size * 0.0065)
            m = piece(t, size * 0.6, dy, x - 0.05)
            x = m.get_right()[0] + 0.05
            g.add(m)
        else:
            a = piece(lo_hi_lo, size * 0.55, -size * 0.0075, x - 0.08)
            b = piece(lo_hi_hi, size * 0.55, size * 0.0085, x - 0.02)
            x = max(a.get_right()[0], b.get_right()[0]) + 0.06
            g.add(a, b)
    return g.move_to(ORIGIN)


def L_(s, size=34, color=WHITE):
    return T(s, size, color, slant=ITALIC)


def bg_field():
    """trường nền trang trí: dòng chảy gợn sóng, xám mờ."""
    g = VGroup()
    for x in np.arange(-4.2, 4.3, 0.55):
        for y in np.arange(-7.6, 7.7, 0.55):
            d = np.array([1.0, 0.45 * np.sin(1.1 * x + 0.6 * y), 0])
            d = 0.32 * d / np.linalg.norm(d)
            p = np.array([x, y, 0])
            g.add(Arrow(p - d / 2, p + d / 2, buff=0, stroke_width=1.6, max_tip_length_to_length_ratio=0.35,
                        color=GREY).set_opacity(0.28))
    return g


def blob(center, scale, color=MAG, w=4):
    c = np.array(center)
    return ParametricFunction(lambda t: c + scale * blob_r(t) * np.array([np.cos(t), np.sin(t), 0]),
                              t_range=[0, 2 * np.pi], color=color, stroke_width=w)


def blob_fill(center, scale):
    c = np.array(center)
    pts = [c + scale * blob_r(t) * np.array([np.cos(t), np.sin(t), 0]) for t in np.linspace(0, 2 * np.pi, 200)]
    return Polygon(*pts, stroke_color=ORG, stroke_width=3, fill_color=ORG, fill_opacity=0.28)


def spinner(p, r=0.17, speed=1.6, color=ORG):
    a = Arc(radius=r, start_angle=0.3, angle=1.65 * PI, color=color, stroke_width=2.6).move_arc_center_to(p)
    a.add_tip(tip_length=0.1, tip_width=0.1)
    a.add_updater(lambda m, dt: m.rotate(speed * dt, about_point=p))
    return a


class StokesReel(Scene):
    def setup(self):
        self.durs = {}
        p = os.path.join(VO_DIR, "durations.json")
        if LANG == "vi" and os.path.exists(p):
            self.durs = json.load(open(p))
        self.starts = {}
        import stokes_vo
        self.vo_text = stokes_vo.VO

    def beat(self, key):
        self.starts[key] = float(self.time)
        d = self.durs.get(key) or len(self.vo_text[key].split()) / WORDS_PS
        return self.time + d + 0.6

    def hold(self, until):
        if until > self.time:
            self.wait(until - self.time)

    def sub(self, s, color=WHITE, size=34):
        return fit(T(s, size, color), 8.2).move_to([0, 5.75, 0])

    def mover(self, curve, center, k=0.55, label=True):
        """điểm chạy trên curve, kèm mũi tên F (trắng) và dr (xanh nhạt)."""
        s = ValueTracker(0.0)
        c = np.array(center)

        def build():
            u = s.get_value() % 1
            p = curve.point_from_proportion(u)
            q = curve.point_from_proportion((u + 0.004) % 1)
            tan = (q - p) / (np.linalg.norm(q - p) + 1e-9)
            rel = p - c
            F = k * np.array([-rel[1], rel[0], 0])
            g = VGroup(Arrow(p, p + F, buff=0, color=WHITE, stroke_width=3, max_tip_length_to_length_ratio=0.25),
                       Arrow(p, p + 0.5 * tan, buff=0, color=SKY, stroke_width=3, max_tip_length_to_length_ratio=0.35),
                       Dot(p, radius=0.07, color=WHITE))
            if label:
                g.add(L_("F", 26).next_to(p + F, normalize(F) * 0.3 + UP * 0.05, buff=0.06),
                      L_("dr", 24, SKY).next_to(p + 0.5 * tan, normalize(tan) * 0.3, buff=0.06))
            return g
        return s, always_redraw(build)

    def construct(self):
        self.add(bg_field())
        title = T("Định lý Stokes", 52, YEL).move_to([0, 6.75, 0])
        self.add(title)

        # ============ 1. mở đầu: giống khung mẫu ============
        until = self.beat("intro")
        cC = [0, 3.0, 0]
        C = blob(cC, 1.75)
        lC = L_("C", 34, MAG).move_to([0, 3.0 + 1.75 * 1.2 + 0.1, 0])
        formula = M("∮_{C} F · dr", 46, MAG)
        rhs = M(" = ∬_{S} (∇ × F) · dS", 46, ORG)
        fg = VGroup(formula, rhs).arrange(RIGHT, buff=0.15).move_to([0, 0.35, 0])
        cS = [0, -3.2, 0]
        S = blob_fill(cS, 1.75)
        lS = L_("S", 34, ORG).move_to([2.55, -3.2, 0])
        spins = VGroup(*[spinner(np.array(cS) + np.array([x, y, 0]))
                         for x in np.arange(-1.6, 1.7, 0.55) for y in np.arange(-1.6, 1.7, 0.55)
                         if (x * x + y * y) ** 0.5 < 1.75 * blob_r(np.arctan2(y, x)) - 0.3])
        self.play(Create(C), FadeIn(lC), run_time=1.5)
        s, mv = self.mover(C, cC)
        self.add(mv)
        self.play(s.animate.set_value(0.5), Write(formula), run_time=3, rate_func=linear)
        self.play(s.animate.set_value(1.0), FadeIn(S), FadeIn(lS), Write(rhs), run_time=3, rate_func=linear)
        self.add(spins)
        self.play(s.animate.set_value(2.0), run_time=6, rate_func=linear)
        self.hold(until - 0.6)
        self.play(FadeOut(VGroup(mv, S, lS, spins, fg, lC)), run_time=0.6)
        for sp in spins:
            sp.clear_updaters()
        self.remove(mv)

        # ============ 2. lưu số ============
        until = self.beat("circ")
        st = self.sub("1. Lưu số: cộng F · dr dọc theo C")
        cC = [0, 1.7, 0]
        C2 = blob(cC, 1.75 * 1.25)
        self.play(FadeIn(st), Transform(C, C2), run_time=1.0)
        self.remove(C); C = C2; self.add(C)
        cum, area = circ_cumulative(1.0)
        s, mv = self.mover(C, cC, k=0.42)
        lab = T("Lưu số ≈", 38, WHITE)
        cur = lambda: float(np.interp(s.get_value() * 2 * np.pi, TT, cum))
        # đơn vị: lấy đường cong chuẩn (scale 1) để con số không phụ thuộc kích thước hình
        val = always_redraw(lambda: T(f"{cur():.2f}".replace(".", ","), 44, MAG)
                            .next_to(lab, RIGHT, buff=0.25))
        row = VGroup(lab, val)
        lab.move_to([-0.6, -3.3, 0])
        sign = T("F · dr > 0: trường đẩy cùng chiều đi", 28, GREY).move_to([0, -4.4, 0])
        self.add(mv)
        self.play(FadeIn(row), FadeIn(sign), run_time=0.6)
        self.play(s.animate.set_value(1.0), run_time=9, rate_func=linear)
        assert f"{cum[-1]:.2f}" == f"{2 * area:.2f}"
        done = T("đi hết một vòng: lưu số > 0", 30, MAG).next_to(row, DOWN, buff=1.6)
        self.play(FadeIn(done), run_time=0.6)
        self.hold(until - 0.6)
        self.play(FadeOut(VGroup(mv, row, sign, done, st, C)), run_time=0.6)
        self.remove(mv)

        # ============ 3. rota = lưu số trên ô nhỏ / diện tích ============
        until = self.beat("curl")
        st = self.sub("2. Rota: độ xoáy tại một điểm")
        h = 1.6
        sq = Square(h, color=MAG, stroke_width=4).move_to([0, 2.6, 0])
        corners = [sq.get_corner(DL), sq.get_corner(DR), sq.get_corner(UR), sq.get_corner(UL)]
        edges = VGroup(*[Arrow(corners[i] + (corners[(i + 1) % 4] - corners[i]) * 0.2,
                               corners[i] + (corners[(i + 1) % 4] - corners[i]) * 0.8, buff=0,
                               color=MAG, stroke_width=4) for i in range(4)])
        sp0 = spinner(sq.get_center(), r=0.35, speed=1.4)
        f1 = M("(∇ × F) · k = lim_{A → 0} (1/A) ∮ F · dr", 40, WHITE)
        f2 = M("= ∂Q/∂x − ∂P/∂y", 44, WHITE)
        f3 = M("F = (P, Q) = (−y, x)", 42, MAG)
        f4 = M("∂Q/∂x − ∂P/∂y = 1 − (−1) = 2", 44, ORG)
        fs = VGroup(f1, f2, f3, f4).arrange(DOWN, buff=0.45).move_to([0, -1.4, 0])
        for f in fs:
            fit(f, 8.2)
        self.play(FadeIn(st), Create(sq), run_time=0.8)
        self.play(LaggedStart(*[GrowArrow(e) for e in edges], lag_ratio=0.3), run_time=1.6)
        self.add(sp0)
        self.play(Write(f1), run_time=2.0)
        self.play(sq.animate.scale(0.45), edges.animate.scale(0.45, about_point=sq.get_center()), run_time=1.5)
        self.play(Write(f2), run_time=1.5)
        self.play(FadeIn(f3), run_time=1.0)
        self.play(Write(f4), run_time=1.5)
        grid = VGroup(*[spinner(np.array([x, y, 0]), r=0.16) for x in np.arange(-3.6, 3.7, 0.9)
                        for y in [-5.0, -5.9]])
        self.play(FadeIn(grid), run_time=0.8)
        same = T("độ xoáy bằng 2 ở mọi điểm", 28, ORG).move_to([0, -6.75, 0])
        self.play(FadeIn(same), run_time=0.5)
        self.hold(until - 0.6)
        self.play(FadeOut(VGroup(st, sq, edges, sp0, fs, grid, same)), run_time=0.6)
        for m in [sp0, *grid]:
            m.clear_updaters()

        # ============ 4. chia ô: cạnh trong triệt tiêu ============
        until = self.beat("cancel")
        st = self.sub("3. Chia nhỏ miền: cạnh chung triệt tiêu")
        n, a = 4, 1.5
        org = np.array([-n * a / 2, 2.3 - n * a / 2, 0])
        cells, inner, outer = VGroup(), VGroup(), VGroup()
        d_in = 0.1
        for i in range(n):
            for j in range(n):
                p0 = org + np.array([i * a, j * a, 0])
                cells.add(Square(a, stroke_color=ORG, stroke_width=2, fill_color=ORG, fill_opacity=0.18)
                          .move_to(p0 + np.array([a / 2, a / 2, 0])))
                cs = [p0, p0 + RIGHT * a, p0 + RIGHT * a + UP * a, p0 + UP * a]
                ctr = p0 + np.array([a / 2, a / 2, 0])
                for k in range(4):
                    A_, B_ = cs[k], cs[(k + 1) % 4]
                    shift = (ctr - (A_ + B_) / 2) / (a / 2) * d_in
                    arr = Arrow(A_ + (B_ - A_) * 0.25 + shift, A_ + (B_ - A_) * 0.75 + shift, buff=0,
                                color=MAG, stroke_width=3, max_tip_length_to_length_ratio=0.3)
                    on_edge = (k == 0 and j == 0) or (k == 1 and i == n - 1) or (k == 2 and j == n - 1) or (k == 3 and i == 0)
                    (outer if on_edge else inner).add(arr)
                    arr.cell = (i, j, k)
        self.play(FadeIn(st), FadeIn(cells), run_time=0.8)
        self.play(LaggedStart(*[GrowArrow(x) for x in [*inner, *outer]], lag_ratio=0.01), run_time=2.5)
        # hai ô kề nhau (1,1) và (2,1): cạnh chung x = org + 2a
        pair = [x for x in inner if x.cell in [(1, 1, 1), (2, 1, 3)]]
        hl = VGroup(cells[1 * n + 1].copy().set_fill(YEL, 0.25), cells[2 * n + 1].copy().set_fill(YEL, 0.25))
        up_t = T("trái: đi lên", 26, WHITE).move_to([-2.1, -4.0, 0])
        dn_t = T("phải: đi xuống", 26, WHITE).move_to([2.1, -4.0, 0])
        self.play(FadeIn(hl), *[x.animate.set_color(YEL).set_stroke(width=6) for x in pair], FadeIn(up_t), FadeIn(dn_t),
                  run_time=1.2)
        cancel_t = M("(+)  +  (−)  =  0", 44, YEL).move_to([0, -4.9, 0])
        self.play(Write(cancel_t), run_time=1.0)
        self.wait(1.5)
        self.play(*[FadeOut(x) for x in pair], FadeOut(hl), run_time=1.0)
        rest = VGroup(*[x for x in inner if x not in pair])
        self.play(FadeOut(rest), run_time=2.0)
        only = T("chỉ còn biên ngoài", 30, MAG).move_to([0, -4.0, 0])
        self.play(FadeOut(up_t), FadeOut(dn_t), FadeOut(cancel_t), FadeIn(only), run_time=0.8)
        box = Square(n * a, color=MAG, stroke_width=5).move_to(org + np.array([n * a / 2, n * a / 2, 0]))
        self.play(Create(box), run_time=1.2)
        eq = M("Σ ∮_{ô} F · dr  =  ∮_{C} F · dr", 44, WHITE)
        eq.move_to([0, -5.3, 0])
        self.play(Write(eq), run_time=1.2)
        self.hold(until - 0.6)
        self.play(FadeOut(VGroup(st, cells, outer, box, only, eq)), run_time=0.6)

        # ============ 5. Green ============
        until = self.beat("green")
        st = self.sub("4. Miền phẳng: định lý Green")
        cD = [0, 2.6, 0]
        D = blob_fill(cD, 1.9)
        Cg = blob(cD, 1.9)
        lD = L_("D", 40, ORG).move_to(cD)
        lCg = L_("C", 34, MAG).move_to([2.55, 2.6 + 1.6, 0])
        sp = VGroup(*[spinner(np.array(cD) + np.array([x, y, 0]), r=0.14)
                      for x in np.arange(-1.5, 1.6, 0.6) for y in np.arange(-1.5, 1.6, 0.6)
                      if (x * x + y * y) ** 0.5 < 1.9 * blob_r(np.arctan2(y, x)) - 0.35 and (abs(x) > 0.5 or abs(y) > 0.5)])
        g1 = M("∮_{C} P dx + Q dy", 48, MAG)
        g2 = M("= ∬_{D} (∂Q/∂x − ∂P/∂y) dA", 48, ORG)
        gg = VGroup(g1, g2).arrange(DOWN, buff=0.35).move_to([0, -1.5, 0])
        lt = T("biên: chỉ cần F trên C", 28, MAG).move_to([0, -3.6, 0])
        rt = T("miền: cộng độ xoáy bên trong", 28, ORG).move_to([0, -4.25, 0])
        ex = M("F = (−y, x):   ∮_{C} F · dr = 2 · diện tích(D)", 38, WHITE).move_to([0, -5.3, 0])
        self.play(FadeIn(st), FadeIn(D), Create(Cg), FadeIn(lD), FadeIn(lCg), run_time=1.2)
        self.add(sp)
        self.play(Write(g1), run_time=1.5)
        self.play(Write(g2), run_time=2.0)
        self.play(FadeIn(lt), run_time=0.6)
        self.play(FadeIn(rt), run_time=0.6)
        self.wait(2)
        self.play(Write(ex), run_time=1.5)
        self.hold(until - 0.6)
        self.play(FadeOut(VGroup(st, D, Cg, lD, lCg, sp, gg, lt, rt, ex)), run_time=0.6)
        for m in sp:
            m.clear_updaters()

        # ============ 6. Stokes trên mặt cong ============
        until = self.beat("stokes")
        st = self.sub("5. Mặt cong trong không gian: định lý Stokes")
        dome = self.dome([0, 1.2, 0], 2.7, 0.85, 2.5)
        ctr = np.array([0, 1.2, 0])
        ell = ParametricFunction(lambda t: ctr + np.array([2.7 * np.cos(t), 0.85 * np.sin(t), 0]),
                                 t_range=[0, 2 * np.pi], color=MAG, stroke_width=5)
        lC3 = L_("C", 34, MAG).move_to(ctr + np.array([2.95, -0.55, 0]))
        lS3 = L_("S", 34, ORG).move_to(ctr + np.array([1.9, 2.1, 0]))
        normals = VGroup()
        for phi, thd in [(0.45, -1.2), (0.45, -2.2), (0.9, -1.6), (0.25, -0.5), (0.25, -2.7), (1.3, -1.57)]:
            p, nv = self.sphere_pt(ctr, 2.7, 0.85, 2.5, phi, thd)
            normals.add(Arrow(p, p + 0.75 * nv, buff=0, color=WHITE, stroke_width=3, max_tip_length_to_length_ratio=0.3))
        ln = L_("n", 32, WHITE).next_to(normals[5], UP, buff=0.05)
        s3 = ValueTracker(0.0)

        def mv3():
            t = s3.get_value() * 2 * PI
            p = ctr + np.array([2.7 * np.cos(t), 0.85 * np.sin(t), 0])
            F = 0.55 * np.array([-2.7 * np.sin(t), 0.85 * np.cos(t), 0]) / 2.7 * 1.6
            return VGroup(Arrow(p, p + F, buff=0, color=WHITE, stroke_width=3, max_tip_length_to_length_ratio=0.3),
                          Dot(p, radius=0.08, color=WHITE))
        m3 = always_redraw(mv3)
        sf = M("∮_{C} F · dr = ∬_{S} (∇ × F) · n dS", 46, WHITE)
        sf.move_to([0, -2.6, 0]); fit(sf, 8.3)
        n_t = T("(∇×F)·n: phần độ xoáy vuông góc với mặt", 28, ORG).move_to([0, -3.9, 0])
        rh = T("chiều đi trên C và chiều n: quy tắc bàn tay phải", 28, GREY).move_to([0, -4.6, 0])
        self.play(FadeIn(st), FadeIn(dome), Create(ell), FadeIn(lC3), FadeIn(lS3), run_time=1.5)
        self.add(m3)
        self.play(s3.animate.set_value(1), LaggedStart(*[GrowArrow(x) for x in normals], lag_ratio=0.2), FadeIn(ln),
                  run_time=4, rate_func=linear)
        self.play(Write(sf), s3.animate.set_value(2), run_time=4, rate_func=linear)
        self.play(FadeIn(n_t), s3.animate.set_value(2.5), run_time=2, rate_func=linear)
        self.play(FadeIn(rh), s3.animate.set_value(3), run_time=2, rate_func=linear)
        self.hold(until - 0.6)
        self.play(FadeOut(VGroup(st, dome, ell, lC3, lS3, normals, ln, m3, sf, n_t, rh)), run_time=0.6)
        self.remove(m3)

        # ============ 7. hai mặt, cùng biên ============
        until = self.beat("indep")
        st = self.sub("6. Hai mặt khác nhau, cùng biên C")
        cl, cr = np.array([-2.15, 2.0, 0]), np.array([2.15, 2.0, 0])
        disk = Ellipse(width=3.6, height=1.1, color=ORG, fill_color=ORG, fill_opacity=0.3, stroke_width=3).move_to(cl)
        e1 = Ellipse(width=3.6, height=1.1, color=MAG, stroke_width=5).move_to(cl)
        dome2 = self.dome(cr, 1.8, 0.55, 1.8)
        e2 = Ellipse(width=3.6, height=1.1, color=MAG, stroke_width=5).move_to(cr)
        t1 = T("S1: đĩa phẳng", 28, ORG).move_to(cl + DOWN * 1.2)
        t2 = T("S2: nửa mặt cầu", 28, ORG).move_to(cr + DOWN * 1.2)
        eqs = M("∬_{S1} (∇ × F) · dS = ∬_{S2} (∇ × F) · dS", 40, WHITE)
        eqs.move_to([0, -1.2, 0]); fit(eqs, 8.3)
        why = M("= ∮_{C} F · dr", 44, MAG).move_to([0, -2.4, 0])
        pick = T("→ chọn mặt nào dễ tính nhất", 32, YEL).move_to([0, -3.8, 0])
        self.play(FadeIn(st), FadeIn(disk), Create(e1), run_time=1.0)
        self.play(FadeIn(t1), run_time=0.5)
        self.play(FadeIn(dome2), Create(e2), FadeIn(t2), run_time=1.0)
        self.play(Indicate(e1, color=YEL), Indicate(e2, color=YEL), run_time=1.2)
        self.play(Write(eqs), run_time=2)
        self.play(Write(why), run_time=1.2)
        self.play(FadeIn(pick), run_time=0.6)
        self.hold(until - 0.6)
        self.play(FadeOut(VGroup(st, disk, e1, dome2, e2, t1, t2, eqs, why, pick)), run_time=0.6)

        # ============ 8. ví dụ có số ============
        until = self.beat("example")
        st = self.sub("7. Ví dụ: F = (−y, x, 0), C: đường tròn đơn vị")
        cc = np.array([0, 3.55, 0])
        circ = Circle(radius=1.25, color=MAG, stroke_width=4).move_to(cc)
        ax = VGroup(Line(cc + LEFT * 1.7, cc + RIGHT * 1.7, color=GREY, stroke_width=1.5),
                    Line(cc + DOWN * 1.6, cc + UP * 1.6, color=GREY, stroke_width=1.5))
        s8 = ValueTracker(0.0)

        def mv8():
            t = s8.get_value() * 2 * PI
            p = cc + 1.25 * np.array([np.cos(t), np.sin(t), 0])
            F = 0.75 * np.array([-np.sin(t), np.cos(t), 0])
            return VGroup(Arrow(p, p + F, buff=0, color=WHITE, stroke_width=3, max_tip_length_to_length_ratio=0.3),
                          Dot(p, radius=0.07, color=WHITE))
        m8 = always_redraw(mv8)
        L = [M("r(t) = (cos t, sin t, 0),   0 ≤ t ≤ 2π", 38, WHITE),
             M("F · r′(t) = sin²t + cos²t = 1", 38, WHITE),
             M("∮_{C} F · dr = ∫_^{0}{2π} 1 dt = 2π", 40, MAG),
             M("∇ × F = (0, 0, 2)", 38, WHITE),
             M("S_{1}:   ∬ 2 dA = 2 · π · 1² = 2π", 40, ORG),
             M("S_{2}:   ∬ (0, 0, 2) · n dS = 2π", 40, ORG),
             M("2π ≈ 6,28", 48, YEL)]
        Lg = VGroup(*L).arrange(DOWN, buff=0.38).move_to([0, -2.5, 0])
        for x in L:
            fit(x, 8.3)
        self.play(FadeIn(st), FadeIn(ax), Create(circ), run_time=1.0)
        self.add(m8)
        gaps = [2.2, 2.2, 2.4, 2.2, 2.6, 2.4, 1.5]
        for x, gp in zip(L, gaps):
            self.play(Write(x), s8.animate.increment_value(0.35), run_time=1.3, rate_func=linear)
            self.play(s8.animate.increment_value(0.35 * gp / 1.3), run_time=gp, rate_func=linear)
        box = SurroundingRectangle(L[-1], color=YEL, buff=0.15)
        self.play(Create(box), run_time=0.6)
        while self.time < until - 0.6 - 0.1:
            dt = min(2.0, until - 0.6 - self.time)
            self.play(s8.animate.increment_value(dt / 6), run_time=dt, rate_func=linear)
        self.play(FadeOut(VGroup(st, ax, circ, m8, Lg, box)), run_time=0.6)
        self.remove(m8)

        # ============ 9. tóm tắt ============
        until = self.beat("outro")
        big = VGroup(M("∮_{∂S} F · dr", 54, MAG),
                     M(" = ∬_{S} (∇ × F) · dS", 54, ORG)).arrange(RIGHT, buff=0.12)
        fit(big, 8.4).move_to([0, 4.2, 0])
        lines = VGroup(T("Lưu số quanh biên = tổng độ xoáy trên mặt", 30, WHITE),
                       T("Green: trường hợp phẳng", 30, MAG),
                       T("Stokes: mặt cong trong không gian", 30, ORG),
                       T("Mọi mặt cùng biên → cùng kết quả", 30, YEL),
                       T("Tích phân đường khó? Thử tích phân mặt", 30, SKY)).arrange(DOWN, buff=0.55).move_to([0, -0.6, 0])
        for x in lines:
            fit(x, 8.2)
        S9 = blob_fill([0, -5.2, 0], 1.0)
        C9 = blob([0, -5.2, 0], 1.0)
        self.play(Write(big), run_time=2.0)
        for x in lines:
            self.play(FadeIn(x, shift=UP * 0.2), run_time=0.6)
            self.wait(0.9)
        self.play(FadeIn(S9), Create(C9), run_time=1.0)
        self.hold(until)
        self.wait(1.0)
        os.makedirs(VO_DIR, exist_ok=True)
        json.dump(self.starts, open(os.path.join(VO_DIR, "starts_%s.json" % LANG), "w"))

    # ---------- nửa mặt cầu vẽ phối cảnh ----------
    @staticmethod
    def sphere_pt(ctr, a, b, h, phi, th):
        """phi: vĩ độ (0 = xích đạo), th: kinh độ. Trả về (điểm trên màn hình, hướng pháp tuyến trên màn hình)."""
        p = ctr + np.array([a * np.cos(phi) * np.cos(th), b * np.cos(phi) * np.sin(th) + h * np.sin(phi), 0])
        nv = np.array([np.cos(phi) * np.cos(th), 0.32 * np.cos(phi) * np.sin(th) + np.sin(phi), 0])
        return p, nv / np.linalg.norm(nv)

    def dome(self, ctr, a, b, h):
        ctr = np.array(ctr)
        top = [ctr + np.array([a * np.cos(t), h * np.sin(t), 0]) for t in np.linspace(0, PI, 120)]
        front = [ctr + np.array([a * np.cos(t), b * np.sin(t), 0]) for t in np.linspace(PI, 2 * PI, 120)]
        body = Polygon(*top, *front, stroke_width=0, fill_color=ORG, fill_opacity=0.3)
        rim = VMobject(stroke_color=ORG, stroke_width=3).set_points_smoothly(top)
        lat = VGroup()
        for phi in [0.45, 0.9, 1.25]:
            pts = [ctr + np.array([a * np.cos(phi) * np.cos(t), b * np.cos(phi) * np.sin(t) + h * np.sin(phi), 0])
                   for t in np.linspace(PI, 2 * PI, 80)]
            lat.add(VMobject(stroke_color=ORG, stroke_width=1.6, stroke_opacity=0.7).set_points_smoothly(pts))
        lon = VGroup()
        for th in [-0.6, -1.2, -1.57, -1.95, -2.55]:
            pts = [ctr + np.array([a * np.cos(ph) * np.cos(th), b * np.cos(ph) * np.sin(th) + h * np.sin(ph), 0])
                   for ph in np.linspace(0, PI / 2, 60)]
            lon.add(VMobject(stroke_color=ORG, stroke_width=1.6, stroke_opacity=0.7).set_points_smoothly(pts))
        return VGroup(body, lat, lon, rim)
