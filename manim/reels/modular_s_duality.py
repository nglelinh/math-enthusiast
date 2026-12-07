"""Reel modular-sl2z-s-duality (chương 6, bài 06_15 Langlands hình học và đối ngẫu S).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching modular_s_duality.py ModularSDuality
SL(2,Z) sinh bởi S: τ→−1/τ, T: τ→τ+1; thuật toán đưa về miền cơ bản; lát nửa mặt phẳng; đối ngẫu S g ↔ 4π/g, điện ↔ từ.
Lời dẫn: vo_scripts_modular_s_duality.py.
"""
import numpy as np
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_modular_s_duality import BEATS

S_M = np.array([[0, -1], [1, 0]]); T_M = np.array([[1, 1], [0, 1]])
assert (S_M @ S_M == -np.eye(2, dtype=int)).all()
assert (np.linalg.matrix_power(S_M @ T_M, 3) == -np.eye(2, dtype=int)).all()


def mob(M, z):
    return (M[0, 0] * z + M[0, 1]) / (M[1, 0] * z + M[1, 1])


def reduce_steps(z):
    steps = [("start", z)]
    for _ in range(50):
        k = -int(np.floor(z.real + 0.5))
        if k != 0:
            z = z + k; steps.append(("T%+d" % k, z))
        if abs(z) < 1 - 1e-12:
            z = -1 / z; steps.append(("S", z))
        else:
            break
    return steps


Z0 = 1.42 + 0.45j
ST = reduce_steps(Z0)
zf = ST[-1][1]
assert abs(zf.real) <= 0.5 + 1e-9 and abs(zf) >= 1 - 1e-9
PZ = reduce_steps(0.3 + 0.2j)
assert sum(1 for s, _ in PZ if s == "S") == 1
OX, OY, SC = 0.0, -1.2, 2.6


def H(z):
    return np.array([OX + SC * z.real, OY + SC * z.imag, 0])


def fd_boundary(top=3.0, n=60):
    pts = [complex(-0.5, top), complex(-0.5, np.sqrt(3) / 2)]
    for a in np.linspace(2 * np.pi / 3, np.pi / 3, n):
        pts.append(np.exp(1j * a))
    pts += [complex(0.5, top)]
    for x in np.linspace(0.5, -0.5, 12):
        pts.append(complex(x, top))
    return pts


def words(maxlen=6):
    gens = [S_M, T_M, np.array([[1, -1], [0, 1]])]
    seen = {}; front = [np.eye(2, dtype=int)]
    def key(M):
        M2 = M if (M[1, 0] > 0 or (M[1, 0] == 0 and M[1, 1] > 0)) else -M
        return tuple(M2.flatten())
    seen[key(front[0])] = front[0]
    for _ in range(maxlen):
        nf = []
        for M in front:
            for g in gens:
                N = M @ g
                if key(N) not in seen:
                    seen[key(N)] = N; nf.append(N)
        front = nf
    return list(seen.values())


class ModularSDuality(BeatScene):
    TITLE = "Nhóm modular và đối ngẫu S"
    VO = {n: s for _, n, s in BEATS}

    def axes(self):
        return VGroup(Line(H(complex(-1.7, 0)), H(complex(1.7, 0)), color=DIM), *[T(s, 20, SOFT).move_to(H(complex(x, 0)) + DOWN * 0.3) for x, s in ((-1, "−1"), (0, "0"), (1, "1"))],
                      DashedArc(radius=SC, start_angle=0, angle=np.pi, arc_center=H(0j), color=DIM, stroke_width=2) if False else Arc(radius=SC, start_angle=0, angle=np.pi, arc_center=H(0j), color=DIM, stroke_width=2))

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Lưới sinh bởi 1 và τ")
        tz = ValueTracker(0.0)
        tau = lambda: complex(0.3 + 0.25 * np.sin(tz.get_value()), 1.1 + 0.2 * np.cos(tz.get_value()))
        def lat():
            t = tau(); g = VGroup()
            for m in range(-4, 5):
                for n in range(-3, 4):
                    z = m + n * t
                    p = np.array([1.0 * z.real, 2.4 + 1.0 * z.imag, 0])
                    if abs(p[0]) < 4.3 and 0.0 < p[1] < 4.9:
                        g.add(Dot(p, radius=0.07, color=C2))
            o = np.array([0, 2.4, 0]); g.add(Arrow(o, o + RIGHT, buff=0, color=GOLD, stroke_width=5), Arrow(o, o + np.array([t.real, t.imag, 0]), buff=0, color=MINT, stroke_width=5))
            g.add(Polygon(o, o + RIGHT, o + RIGHT + np.array([t.real, t.imag, 0]), o + np.array([t.real, t.imag, 0]), color=GOLD, fill_opacity=0.15, stroke_width=2))
            return g
        L = always_redraw(lat)
        self.add(L)
        self.play(tz.animate.set_value(2 * np.pi), run_time=5.0, rate_func=linear)
        self.play(FadeIn(fitw(T("dán cạnh ô lưới → hình xuyến", 30, INK), 8.2).move_to([0, -1.0, 0])), run_time=0.6)
        ff = fitw(T("nhiều τ khác nhau → cùng một lưới", 32, GOLD), 8.0).move_to([0, -2.6, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Câu hỏi"))
        self.hold(e)
        self.clear_stage()

        # ---------- moves ----------
        e = self.beat("moves")
        self.cap("T: τ → τ + 1     S: τ → −1/τ")
        self.play(FadeIn(self.axes()), run_time=0.5)
        rng = np.random.default_rng(3)
        pts = [complex(rng.uniform(-1.2, 0.2), rng.uniform(0.25, 1.6)) for _ in range(14)]
        ds = VGroup(*[Dot(H(z), radius=0.09, color=interpolate_color(ManimColor(GOLD), ManimColor(MINT), k / 13)) for k, z in enumerate(pts)])
        self.play(LaggedStart(*[FadeIn(d, scale=2) for d in ds], lag_ratio=0.05), run_time=1.0)
        lt = T("T: dịch sang phải 1", 30, GOLD).move_to([0, -2.4, 0])
        self.play(FadeIn(lt), run_time=0.4)
        self.play(*[d.animate.move_to(H(z + 1)) for d, z in zip(ds, pts)], run_time=2.0)
        pts = [z + 1 for z in pts]
        self.play(*[d.animate.move_to(H(z - 1)) for d, z in zip(ds, pts)], run_time=1.2)
        pts = [z - 1 for z in pts]
        lt2 = T("S: nhảy qua đường tròn đơn vị", 30, MINT).move_to([0, -2.4, 0])
        self.play(ReplacementTransform(lt, lt2), run_time=0.4)
        def path_S(z):
            return lambda a: H(-1 / z if a >= 1 else z * (1 - a) + (-1 / z) * a + 0.4j * np.sin(np.pi * a))
        self.play(*[MoveAlongPath(d, ParametricFunction(path_S(z), t_range=[0, 1])) for d, z in zip(ds, pts)], run_time=3.0)
        ff = fitw(T("S và T giữ nguyên lưới, chỉ đổi cơ sở", 30, GOLD), 8.0).move_to([0, -3.7, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Phép biến đổi modular"))
        self.hold(e)
        self.clear_stage()

        # ---------- group ----------
        e = self.beat("group")
        self.cap("Nhóm SL(2, Z)")
        ff = fitw(T("τ ↦ (aτ + b)/(cτ + d),   ad − bc = 1", 34, GOLD), 8.0).move_to([0, 4.0, 0])
        self.play(FadeIn(ff), run_time=0.8)
        show_box(self, stmt_box(ff, "a, b, c, d nguyên"))
        def mat(M, c):
            return VGroup(T("[ %d  %d ]" % (M[0, 0], M[0, 1]), 34, c), T("[ %d  %d ]" % (M[1, 0], M[1, 1]), 34, c)).arrange(DOWN, buff=0.2)
        rows = [("S =", S_M, MINT), ("T =", T_M, GOLD), ("S² =", S_M @ S_M, RED), ("(ST)³ =", np.linalg.matrix_power(S_M @ T_M, 3), RED)]
        for k, (lab, M, c) in enumerate(rows):
            x = -2.2 if k % 2 == 0 else 2.2; y = 1.6 if k < 2 else -0.8
            self.play(FadeIn(VGroup(T(lab, 32, c), mat(M, c).scale(1.0)).arrange(RIGHT, buff=0.3).move_to([x, y, 0])), run_time=0.8)
            self.wait(0.6)
        self.play(FadeIn(fitw(T("−I tác động như phép đồng nhất", 30, INK), 8.2).move_to([0, -2.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- reduce ----------
        e = self.beat("reduce")
        self.cap("Đưa về miền cơ bản")
        self.play(FadeIn(self.axes()), run_time=0.4)
        F = Polygon(*[H(z) for z in fd_boundary(top=2.0)], color=GOLD, fill_opacity=0.18, stroke_width=3)
        self.play(FadeIn(F), run_time=0.6)
        self.play(FadeIn(fitw(T("|Re τ| ≤ ½,  |τ| ≥ 1", 30, GOLD), 6.0).move_to(H(complex(0, 1.85)))), run_time=0.4)
        d = Dot(H(Z0), radius=0.12, color=MINT); self.play(FadeIn(d, scale=3), run_time=0.4)
        trace = VGroup()
        lab = T("bắt đầu: τ = 1,42 + 0,45i", 28, INK).move_to([0, -2.6, 0]); self.play(FadeIn(lab), run_time=0.3)
        prev = Z0
        for s, z in ST[1:]:
            txt = ("%s:  τ = %.3f + %.3fi" % (s, z.real, z.imag)).replace(".", ",")
            nl = T(txt, 28, MINT if s == "S" else GOLD).move_to([0, -2.6, 0])
            seg = Line(H(prev), H(z), color=MINT if s == "S" else GOLD, stroke_width=3)
            self.play(d.animate.move_to(H(z)), Create(seg), ReplacementTransform(lab, nl), run_time=1.3)
            lab = nl; prev = z
            self.wait(0.4)
        ff = fitw(T("mỗi lần S, phần ảo tăng ⇒ thuật toán dừng", 30, GOLD), 8.0).move_to([0, -3.8, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Rút gọn"))
        self.hold(e)
        self.clear_stage()

        # ---------- tiles ----------
        e = self.beat("tiles")
        self.cap("Các bản sao lát kín nửa mặt phẳng")
        self.play(FadeIn(Line(H(complex(-1.7, 0)), H(complex(1.7, 0)), color=DIM)), run_time=0.3)
        base = fd_boundary(top=6.0)
        tiles = []
        for M in words(6):
            img = [mob(M, z) for z in base]
            c = np.mean(img)
            xs = [w.real for w in img]
            if min(w.imag for w in img) < 0.012 and max(w.imag for w in img) < 0.05: continue
            if max(abs(x) for x in xs) > 1.75: continue
            tiles.append((max(w.imag for w in img), img))
        tiles.sort(key=lambda t: -t[0])
        grp = VGroup()
        for k, (_, img) in enumerate(tiles[:60]):
            pts = [H(complex(w.real, min(w.imag, 2.3))) for w in img]
            grp.add(Polygon(*pts, color=[C1, C2, C3, C4, C5, C6, C7][k % 7], stroke_width=1.5, fill_opacity=0.18 if k else 0.4))
        self.play(LaggedStart(*[FadeIn(t) for t in grp], lag_ratio=0.08), run_time=7.0)
        ff = fitw(T("mỗi điểm nằm trong đúng một bản sao (trừ cạnh)", 28, GOLD), 8.0).move_to([0, -2.8, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Miền cơ bản"))
        self.hold(e)
        self.clear_stage()

        # ---------- sduality ----------
        e = self.beat("sduality")
        self.cap("Đối ngẫu S: g ↔ 4π/g, điện ↔ từ")
        gt = ValueTracker(0.6)
        def bars():
            g = gt.get_value(); gd = 4 * np.pi / g
            b1 = Rectangle(width=0.9, height=0.35 * g, color=GOLD, fill_opacity=0.7).move_to([-2.0, 1.4 + 0.175 * g, 0])
            b2 = Rectangle(width=0.9, height=0.35 * gd, color=MINT, fill_opacity=0.7).move_to([2.0, 1.4 + 0.175 * gd, 0])
            return VGroup(b1, b2, T(("g = %.1f" % g).replace(".", ","), 26, GOLD).move_to([-2.0, 1.0, 0]), T(("4π/g = %.1f" % gd).replace(".", ","), 26, MINT).move_to([2.0, 1.0, 0]))
        B = always_redraw(bars); self.add(B)
        self.play(gt.animate.set_value(10.0), run_time=4.0)
        self.play(FadeIn(T("ghép mạnh  ↔  ghép yếu", 30, INK).move_to([0, 0.4, 0])), run_time=0.5)
        lat = VGroup(*[Dot([0.5 * a, -2.3 + 0.45 * b, 0], radius=0.08, color=GOLD if b == 0 else (MINT if a == 0 else C2)) for a in range(-3, 4) for b in range(-2, 3)])
        self.play(FadeIn(lat), FadeIn(T("điện →", 22, GOLD).move_to([2.4, -2.3, 0])), FadeIn(T("từ ↑", 22, MINT).move_to([1.7, -1.0, 0])), run_time=0.6)
        self.play(Rotate(lat, np.pi / 2, about_point=np.array([0, -2.3, 0])), run_time=2.5)
        ff = fitw(T("lượng tử hoá Dirac: e · m ∈ 2πℤ", 30, GOLD), 8.0).move_to([0, -4.7, 0])
        self.play(FadeIn(ff), run_time=0.5)
        show_box(self, stmt_box(ff, "Montonen–Olive"))
        self.hold(e)
        self.clear_stage()

        # ---------- langlands ----------
        e = self.beat("langlands")
        self.cap("Kapustin–Witten")
        a = fitw(T("gauge 4 chiều, nhóm G", 32, GOLD), 6.0).move_to([0, 4.2, 0])
        b = fitw(T("gauge 4 chiều, nhóm đối ngẫu ᴸG", 32, MINT), 7.0).move_to([0, 2.6, 0])
        self.play(FadeIn(a), run_time=0.5)
        self.play(GrowArrow(Arrow([0, 3.85, 0], [0, 2.95, 0], buff=0, color=INK)), FadeIn(T("S", 28, INK).move_to([0.4, 3.4, 0])), FadeIn(b), run_time=0.8)
        cen = np.array([0, -0.3, 0])
        def roots(longs, shorts):
            g = VGroup()
            for v in longs: g.add(Arrow(cen, cen + 0.75 * np.array([v[0], v[1], 0]), buff=0, color=GOLD, stroke_width=5))
            for v in shorts: g.add(Arrow(cen, cen + 0.75 * np.array([v[0], v[1], 0]), buff=0, color=MINT, stroke_width=5))
            return g
        B2 = roots([(1, 1), (1, -1), (-1, 1), (-1, -1)], [(1, 0), (-1, 0), (0, 1), (0, -1)])
        RC2 = roots([(2, 0), (-2, 0), (0, 2), (0, -2)], [(1, 1), (1, -1), (-1, 1), (-1, -1)])
        lb = T("SO(5): rễ B₂", 28, INK).move_to([0, -2.3, 0])
        self.play(GrowFromCenter(B2), FadeIn(lb), run_time=1.0)
        self.wait(0.6)
        lc = T("Sp(4): rễ C₂  (dài ↔ ngắn)", 28, INK).move_to([0, -2.3, 0])
        self.play(Transform(B2, RC2), ReplacementTransform(lb, lc), run_time=2.0)
        self.play(Rotate(B2, PI / 4, about_point=cen), run_time=1.5)
        ff = fitw(T("đối ngẫu S ⇒ Langlands hình học", 34, GOLD), 8.0).move_to([0, -3.8, 0])
        self.play(FadeIn(ff), run_time=0.6)
        show_box(self, stmt_box(ff, "Cầu nối"))
        self.hold(e)
        self.clear_stage()

        # ---------- summary ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("τ và ảnh dưới SL(2, Z): cùng lưới", SOFT), ("T: τ+1    S: −1/τ", MINT), ("mọi τ về được miền cơ bản", GOLD), ("S: ghép mạnh ↔ yếu, điện ↔ từ", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.4) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.6, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[3], "Đối ngẫu S"), 0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- puzzle ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("τ = 0,3 + 0,2i", 40, GOLD, y=1.0, w=8.0), para("cần mấy lần S để về miền cơ bản?", 34, INK, y=-1.0))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
