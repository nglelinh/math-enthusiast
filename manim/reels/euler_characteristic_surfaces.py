"""Reel euler-characteristic-surfaces (chương 5, bài 05_09 Chứng minh Poincaré).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching euler_characteristic_surfaces.py EulerCharacteristicSurfaces
Các phép biến đổi: χ = V − E + F; lập phương 8 − 12 + 6 = 2; ba phép chia nhỏ (V+1,E+1), (E+1,F+1), (V+1,E+4,F+3) giữ χ;
xuyến từ hình vuông dán cạnh: lưới 3×3: 16 → 9 đỉnh, 24 → 18 cạnh, 9 mặt, χ = 0; thêm quai: χ − 2, χ = 2 − 2g;
Gauss–Bonnet ∫K dA = 2πχ (cầu: (1/R²)(4πR²) = 4π); dòng rút ngắn đường cong làm tròn (mô hình 1 chiều của dòng Ricci).
Lời dẫn và mốc giây: vo_scripts_euler_characteristic_surfaces.py.
"""
from me_kit import *
from vo_scripts_euler_characteristic_surfaces import BEATS

assert 8 - 12 + 6 == 2
for dv, de, df in [(1, 1, 0), (0, 1, 1), (1, 4, 3)]:
    assert dv - de + df == 0
n = 3
assert (n * n, 2 * n * n, n * n) == (9, 18, 9) and (n + 1) ** 2 == 16 and 2 * n * (n + 1) == 24
assert all(2 - 2 * g == c for g, c in [(0, 2), (1, 0), (2, -2)])
R_ = 1.7
assert abs((1 / R_ ** 2) * 4 * np.pi * R_ ** 2 - 2 * np.pi * 2) < 1e-12
# xuyến: ∫K dA = 0 (tham số hoá chuẩn, R = 2, r = 1)
th = np.linspace(0, 2 * np.pi, 4001)
Kd = np.cos(th) / (1 * (2 + np.cos(th))) * (1 * (2 + np.cos(th)))   # K·dA theo θ (đã nhân 2π φ sau)
assert abs(np.trapezoid(Kd, th)) < 1e-9
# khối lập phương khoan hầm vuông (bề mặt đa diện): V = 16, E = 32, F = 16 -> χ = 0
assert 16 - 32 + 16 == 0


def csf(pts, steps, dt=0.2):
    """dòng rút ngắn rời rạc: Laplace trên đa giác kín + tái chuẩn hoá kích thước."""
    P = pts.copy()
    out = [P.copy()]
    c0 = P.mean(axis=0)
    s0 = np.sqrt(((P - c0) ** 2).sum(axis=1).mean())
    for _ in range(steps):
        lap = np.roll(P, 1, axis=0) + np.roll(P, -1, axis=0) - 2 * P
        P = P + dt * lap
        c = P.mean(axis=0)
        s = np.sqrt(((P - c) ** 2).sum(axis=1).mean())
        P = c0 + (P - c) * s0 / s
        out.append(P.copy())
    return out


tt = np.linspace(0, 2 * np.pi, 160, endpoint=False)
r0 = 1.6 + 0.55 * np.sin(3 * tt) + 0.3 * np.cos(5 * tt)
CURVE0 = np.stack([r0 * np.cos(tt), r0 * np.sin(tt)], axis=1)
FLOW = csf(CURVE0, 2400)
rr = np.hypot(*(FLOW[-1] - FLOW[-1].mean(axis=0)).T)
assert rr.std() / rr.mean() < 0.02          # gần tròn

EQ1, EQ2, EQ3, EQ4 = -1.2, -2.5, -3.8, -5.1


def stmt_box(m, label="Định lý", color=GOLD):
    r = SurroundingRectangle(m, color=color, buff=0.32, corner_radius=0.12, stroke_width=3)
    r.set_fill(color, opacity=0.07)
    g = SurroundingRectangle(m, color=color, buff=0.38, corner_radius=0.14, stroke_width=11).set_stroke(opacity=0.2)
    tag = T(label, 22, BLACK, weight=BOLD)
    bg = RoundedRectangle(width=tag.width + 0.3, height=0.42, corner_radius=0.1, stroke_width=0, fill_color=color, fill_opacity=1)
    bg.move_to(r.get_corner(UL) + np.array([bg.width / 2 + 0.2, 0.1, 0]))
    tag.move_to(bg)
    return VGroup(g, r, bg, tag)


def show_box(scene, sb, rt=0.7):
    scene.play(Create(sb[0]), Create(sb[1]), FadeIn(sb[2]), FadeIn(sb[3]), run_time=rt)


def vef(v, e, f, chi=None, size=42):
    chi = v - e + f if chi is None else chi
    return X("{v|%d} {m|−} {e|%d} {p|+} {f|%d} {eq|=} {z|%d}" % (v, e, f, chi), size, cols={"v": C2, "e": C4, "f": C6, "z": GOLD})


def sphere_icon(c, r, col=C4):
    s = Circle(r, stroke_color=col, stroke_width=3, fill_color=col, fill_opacity=0.12).move_to(c)
    eq = Ellipse(width=2 * r, height=0.5 * r, stroke_color=col, stroke_width=1.5).set_stroke(opacity=0.5).move_to(c)
    return VGroup(s, eq)


def torus_icon(c, w, col=C6):
    outer = Ellipse(width=w, height=0.55 * w, stroke_color=col, stroke_width=3, fill_color=col, fill_opacity=0.12).move_to(c)
    hole_t = Arc(radius=w * 0.22, start_angle=PI + 0.35, angle=PI - 0.7, color=col, stroke_width=3).move_to(c + UP * 0.02 * w)
    hole_b = Arc(radius=w * 0.18, start_angle=0.5, angle=PI - 1.0, color=col, stroke_width=3).move_to(c + DOWN * 0.05 * w)
    return VGroup(outer, hole_t, hole_b)


class EulerCharacteristicSurfaces(BeatScene):
    TITLE = "Đặc trưng Euler: mặt cầu, mặt xuyến, Poincaré"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Dây chun trên quả cầu và trên bánh donut")
        sc = np.array([-2.1, 3.0, 0])
        sp = sphere_icon(sc, 1.6)
        tc = np.array([2.2, 3.0, 0])
        tr = torus_icon(tc, 3.8)
        self.play(FadeIn(sp), FadeIn(tr), run_time=0.8)
        loop = Ellipse(width=3.2, height=0.8, stroke_color=GOLD, stroke_width=4).move_to(sc)
        self.play(Create(loop), run_time=0.5)
        for k in range(1, 9):
            y = 1.6 * k / 8
            w = 2 * np.sqrt(max(1.6 ** 2 - y ** 2, 0.0004))
            self.play(Transform(loop, Ellipse(width=max(w, 0.04), height=max(0.25 * w, 0.02), stroke_color=GOLD, stroke_width=4).move_to(sc + UP * y)), run_time=0.35)
        self.play(flash(sc + UP * 1.6, MINT), FadeIn(T("co được", 26, MINT).move_to(sc + DOWN * 2.1)), run_time=0.6)
        tl = Ellipse(width=2.6, height=1.25, stroke_color=GOLD, stroke_width=4).move_to(tc)
        self.play(Create(tl), run_time=0.5)
        for s in [0.85, 0.7, 0.62, 0.6]:
            self.play(Transform(tl, Ellipse(width=2.6 * s, height=1.25 * s, stroke_color=GOLD, stroke_width=4).move_to(tc)), run_time=0.4)
        self.play(tl.animate.set_color(RED), flash(tc, RED), FadeIn(T("kẹt quanh lỗ", 26, RED).move_to(tc + DOWN * 2.1)), run_time=0.7)
        self.play(FadeIn(T("một con số phân biệt?", 34, GOLD).move_to([0, EQ1, 0])), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- đếm ----------
        e = self.beat("count")
        self.cap("Phủ mặt cầu bằng đa giác: lập phương")
        c = np.array([0, 3.0, 0])
        out = [c + np.array(p) for p in [(-2.0, -2.0, 0), (2.0, -2.0, 0), (2.0, 2.0, 0), (-2.0, 2.0, 0)]]
        inn = [c + np.array(p) for p in [(-0.8, -0.8, 0), (0.8, -0.8, 0), (0.8, 0.8, 0), (-0.8, 0.8, 0)]]
        faces = [Polygon(out[i], out[(i + 1) % 4], inn[(i + 1) % 4], inn[i], stroke_width=0, fill_color=spectral_n(i, 6), fill_opacity=0.3) for i in range(4)]
        faces.append(Polygon(*inn, stroke_width=0, fill_color=spectral_n(4, 6), fill_opacity=0.3))
        E_ = [Line(out[i], out[(i + 1) % 4]) for i in range(4)] + [Line(inn[i], inn[(i + 1) % 4]) for i in range(4)] + [Line(out[i], inn[i]) for i in range(4)]
        edges = VGroup(*E_).set_stroke(INK, 3)
        verts = VGroup(*[glow_dot(p, C2, radius=0.08, halo=0.25) for p in out + inn])
        self.play(LaggedStart(*[FadeIn(v, scale=0.5) for v in verts], lag_ratio=0.1), run_time=0.9)
        self.play(LaggedStart(*[Create(l) for l in edges], lag_ratio=0.08), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(f) for f in faces], lag_ratio=0.15), run_time=0.9)
        self.play(FadeIn(T("+ 1 mặt ngoài (mặt đáy)", 22, C6).move_to(c + DOWN * 2.45)), run_time=0.4)
        cnt = vef(8, 12, 6).move_to([0, EQ1, 0])
        hdr = X("{c|χ} {eq|=} {v|V} {m|−} {e|E} {p|+} {f|F}", 46, cols={"c": GOLD, "v": C2, "e": C4, "f": C6}).move_to([0, EQ2 - 0.2, 0])
        self.play(FadeIn(cnt), run_time=0.6)
        self.play(FadeIn(hdr), run_time=0.5)
        hb = stmt_box(hdr, "Định nghĩa")
        show_box(self, hb)
        self.hold(e)
        self.play(FadeOut(hdr), *[FadeOut(p_) for p_ in hb], run_time=0.4)

        # ---------- phép chia nhỏ ----------
        e = self.beat("moves")
        self.cap("Biến đổi: chia nhỏ mà χ không đổi")
        v, ee, f = 8, 12, 6
        # 1) điểm giữa cạnh
        mid = (out[2] + out[3]) / 2
        nd = glow_dot(mid, GOLD, radius=0.1, halo=0.3)
        tg = step_tag("thêm điểm giữa cạnh: V + 1, E + 1", EQ2, SOFT, 26)
        self.play(FadeIn(nd, scale=0.4), flash(mid, GOLD), FadeIn(tg), run_time=0.6)
        v += 1; ee += 1
        nw = vef(v, ee, f).move_to(cnt)
        morph(self, cnt, nw, hl=["v", "e"], rt=0.8, pre=0.4)
        cnt = nw
        # 2) đường chéo trong mặt giữa
        dg = Line(inn[0], inn[2], color=GOLD, stroke_width=4)
        tg2 = step_tag("thêm đường chéo: E + 1, F + 1", EQ2, SOFT, 26)
        self.play(Create(dg), FadeOut(tg), FadeIn(tg2), run_time=0.6)
        ee += 1; f += 1
        nw = vef(v, ee, f).move_to(cnt)
        morph(self, cnt, nw, hl=["e", "f"], rt=0.8, pre=0.4)
        cnt = nw
        # 3) đỉnh giữa mặt trái nối 4 góc
        fc = (out[3] + out[0] + inn[0] + inn[3]) / 4
        star = VGroup(*[Line(fc, p, color=GOLD, stroke_width=3) for p in (out[3], out[0], inn[0], inn[3])])
        sd = glow_dot(fc, GOLD, radius=0.1, halo=0.3)
        tg3 = step_tag("đỉnh giữa mặt nối 4 góc: V + 1, E + 4, F + 3", EQ2, SOFT, 26)
        self.play(FadeIn(sd), LaggedStart(*[Create(l) for l in star], lag_ratio=0.2), FadeOut(tg2), FadeIn(tg3), run_time=0.9)
        v += 1; ee += 4; f += 3
        nw = vef(v, ee, f).move_to(cnt)
        morph(self, cnt, nw, hl=["v", "e", "f"], rt=0.8, pre=0.4)
        cnt = nw
        self.play(Indicate(cnt["z"], color=GOLD, scale_factor=1.4), run_time=0.6)
        I1 = X("{c|χ} {b|không phụ thuộc cách chia}", 38, cols={"c": GOLD}).move_to([0, EQ3 - 0.3, 0])
        self.play(FadeIn(I1), run_time=0.5)
        show_box(self, stmt_box(I1, "Định lý"))
        self.hold(e)
        self.clear_stage()

        # ---------- xuyến ----------
        e = self.beat("torus")
        self.cap("Xuyến: hình vuông dán cạnh đối")
        c = np.array([0, 3.2, 0])
        S = 3.6
        sq = Square(S, stroke_color=INK, stroke_width=3, fill_color=C6, fill_opacity=0.12).move_to(c)
        self.play(DrawBorderThenFill(sq), run_time=0.7)
        arrs = VGroup(
            Arrow(c + np.array([-0.4, S / 2, 0]), c + np.array([0.4, S / 2, 0]), buff=0, color=C4, stroke_width=6),
            Arrow(c + np.array([-0.4, -S / 2, 0]), c + np.array([0.4, -S / 2, 0]), buff=0, color=C4, stroke_width=6),
            Arrow(c + np.array([-S / 2, -0.4, 0]), c + np.array([-S / 2, 0.4, 0]), buff=0, color=C5, stroke_width=6),
            Arrow(c + np.array([S / 2, -0.4, 0]), c + np.array([S / 2, 0.4, 0]), buff=0, color=C5, stroke_width=6))
        self.play(LaggedStart(*[GrowArrow(a) for a in arrs], lag_ratio=0.2), run_time=0.8)
        grid = VGroup(*[Line(c + np.array([-S / 2 + S * i / 3, -S / 2, 0]), c + np.array([-S / 2 + S * i / 3, S / 2, 0])) for i in (1, 2)],
                      *[Line(c + np.array([-S / 2, -S / 2 + S * i / 3, 0]), c + np.array([S / 2, -S / 2 + S * i / 3, 0])) for i in (1, 2)]).set_stroke(INK, 2)
        self.play(Create(grid), run_time=0.6)
        pts = VGroup(*[Dot(c + np.array([-S / 2 + S * i / 3, -S / 2 + S * j / 3, 0]), radius=0.08, color=C2) for i in range(4) for j in range(4)])
        self.play(LaggedStart(*[FadeIn(p, scale=1.5) for p in pts], lag_ratio=0.04), run_time=0.8)
        # các điểm trên biên được dán: đổi màu cùng lớp
        same = [pts[i * 4 + j] for i in range(4) for j in range(4) if i in (0, 3) or j in (0, 3)]
        corners = [pts[0], pts[3], pts[12], pts[15]]
        self.play(*[p.animate.set_color(RED) for p in corners], run_time=0.5)
        self.play(*[Indicate(p, color=RED, scale_factor=1.6) for p in corners], run_time=0.6)
        rows = VGroup(X("{a|16 điểm} {ar|→} {b|9 đỉnh}", 34, cols={"b": C2}), X("{a|24 cạnh} {ar|→} {b|18 cạnh}", 34, cols={"b": C4}),
                      X("{a|9 ô} {ar|→} {b|9 mặt}", 34, cols={"b": C6})).arrange(DOWN, buff=0.25).move_to([0, -0.3, 0])
        for r_ in rows:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.5)
        tc = vef(9, 18, 9).move_to([0, EQ3 + 0.3, 0])
        self.play(FadeIn(tc), run_time=0.5)
        self.play(Create(hl_box(tc["z"])), run_time=0.4)
        # cuộn: vuông -> trụ -> xuyến
        cyl = VGroup(Ellipse(width=0.9, height=3.0, stroke_color=C6, stroke_width=3).move_to([-2.6, -5.6, 0]), Ellipse(width=0.9, height=3.0, stroke_color=C6, stroke_width=3).move_to([-0.6, -5.6, 0]),
                     Line([-2.6, -4.1, 0], [-0.6, -4.1, 0], color=C6), Line([-2.6, -7.1, 0], [-0.6, -7.1, 0], color=C6))
        mini = sq.copy().scale(0.35).move_to([-3.6, -5.6, 0])
        self.play(TransformFromCopy(sq, mini), run_time=0.6)
        self.play(ReplacementTransform(mini, cyl), run_time=1.0)
        tor = torus_icon(np.array([2.3, -5.6, 0]), 2.8)
        self.play(TransformFromCopy(cyl, tor), run_time=1.0)
        self.hold(e)
        self.clear_stage()

        # ---------- quai ----------
        e = self.beat("handles")
        self.cap("Mỗi quai làm χ giảm 2")
        H1 = X("{c|χ_{mới}} {eq|=} {a|χ} {m|−} {b|2 mặt (hai lỗ)} {p|+} {t|0 (ống trụ)}", 32, cols={"b": RED, "t": DIM}).move_to([0, 4.8, 0])
        fitw(H1, 8.4).move_to([0, 4.8, 0])
        self.play(FadeIn(H1), run_time=0.6)
        H2 = X("{c|χ_{mới}} {eq|=} {a|χ} {m|− 2}", 46, cols={"m": RED}).move_to([0, 3.85, 0])
        H1b = H1.copy(); self.add(H1b)
        morph(self, H1b, H2, hl=["b", "t"], src={"m": "b"}, rt=1.2)
        H3 = X("{c|χ} {eq|=} {r|2 − 2g}", 56, cols={"r": GOLD}).move_to([0, 2.15, 0])
        self.play(FadeIn(H3), run_time=0.6)
        show_box(self, stmt_box(H3, "Định lý"))
        icons = [sphere_icon(np.array([-2.8, -0.6, 0]), 0.9), torus_icon(np.array([0, -0.6, 0]), 2.2)]
        dt = VGroup(Ellipse(width=2.6, height=1.3, stroke_color=C5, stroke_width=3, fill_color=C5, fill_opacity=0.12),
                    Circle(0.22, color=C5, stroke_width=3).shift(LEFT * 0.6), Circle(0.22, color=C5, stroke_width=3).shift(RIGHT * 0.6)).move_to([2.9, -0.6, 0])
        icons.append(dt)
        labs = [("g = 0: χ = 2", C4), ("g = 1: χ = 0", C6), ("g = 2: χ = −2", C5)]
        for ic, (s, col), x in zip(icons, labs, [-2.8, 0, 2.9]):
            self.play(FadeIn(ic, scale=0.8), FadeIn(T(s, 24, col).move_to([x, -1.9, 0])), run_time=0.6)
        # khoét lỗ + nối ống trên mặt cầu (sơ đồ)
        h1 = Circle(0.25, color=RED, stroke_width=3).move_to([-1.3, -4.4, 0])
        h2 = Circle(0.25, color=RED, stroke_width=3).move_to([1.3, -4.4, 0])
        base = Ellipse(width=5.0, height=1.8, stroke_color=C4, stroke_width=3, fill_color=C4, fill_opacity=0.1).move_to([0, -4.6, 0])
        self.play(FadeIn(base), run_time=0.4)
        self.play(Create(h1), Create(h2), run_time=0.5)
        tube = ArcBetweenPoints(np.array([-1.3, -4.2, 0]), np.array([1.3, -4.2, 0]), angle=-2.2).set_stroke(GOLD, 10)
        self.play(Create(tube), run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- Gauss–Bonnet ----------
        e = self.beat("gauss")
        self.cap("Gauss–Bonnet: tổng độ cong = 2πχ")
        GB = X("{i|∫ K dA} {eq|=} {r|2π}{c|χ}", 56, cols={"r": GOLD, "c": GOLD}).move_to([0, 4.6, 0])
        self.play(FadeIn(GB), run_time=0.6)
        show_box(self, stmt_box(GB, "Định lý Gauss–Bonnet"))
        sp = sphere_icon(np.array([-2.3, 1.8, 0]), 1.3)
        self.play(FadeIn(sp), run_time=0.4)
        S1 = X("{k|1/R²} {x|·} {a|4πR²} {eq|=} {z|4π}", 38, cols={"z": GOLD}).move_to([1.5, 2.4, 0])
        S2 = X("{z|4π} {eq|=} {r|2π · 2}", 38, cols={"r": GOLD}).move_to([1.5, 1.3, 0])
        self.play(FadeIn(S1), run_time=0.6)
        self.play(TransformFromCopy(S1["z"], S2["z"]), FadeIn(S2["eq"]), FadeIn(S2["r"]), run_time=0.8)
        tor = torus_icon(np.array([-2.0, -1.6, 0]), 3.0)
        self.play(FadeIn(tor), run_time=0.4)
        pos = Arc(radius=1.55, start_angle=-0.6, angle=1.2, color=C6, stroke_width=8).move_to([-0.55, -1.6, 0])
        neg = Arc(radius=0.55, start_angle=PI - 0.7, angle=1.4, color=C2, stroke_width=8).move_to([-2.0, -1.55, 0])
        self.play(Create(pos), FadeIn(T("K > 0", 24, C6).move_to([0.7, -0.9, 0])), run_time=0.6)
        self.play(Create(neg), FadeIn(T("K < 0", 24, C2).move_to([-2.0, -0.5, 0])), run_time=0.6)
        S3 = X("{a|(+)} {p|+} {b|(−)} {eq|=} {z|0} {eq2|=} {r|2π · 0}", 38, cols={"a": C6, "b": C2, "z": GOLD}).move_to([0, -3.6, 0])
        self.play(FadeIn(S3), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- phân loại ----------
        e = self.beat("classify")
        self.cap("Hai chiều: χ phân loại mọi mặt đóng")
        rows = VGroup(*[T(s, 30, c) for s, c in [("χ = 2  ⇔  mặt cầu", C4), ("χ = 0  ⇔  xuyến", C6), ("χ = −2  ⇔  xuyến hai lỗ", C5), ("…  (mặt định hướng được)", DIM)]]).arrange(DOWN, buff=0.35).move_to([0, 3.6, 0])
        for r_ in rows:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.5)
        P1 = X("{a|mọi vòng co được} {iff|⇔} {b|mặt cầu}", 38, cols={"b": GOLD}).move_to([0, 1.0, 0])
        self.play(FadeIn(P1), run_time=0.6)
        P2 = X("{a|đa tạp 3 chiều đóng, mọi vòng co được} {ar|⇒} {b|S³}", 30, cols={"b": GOLD})
        fitw(P2, 8.0).move_to([0, -0.8, 0])
        self.play(FadeIn(P2), run_time=0.6)
        show_box(self, stmt_box(P2, "Giả thuyết Poincaré (định lý 2003)"))
        P3 = X("{a|3 chiều:} {b|χ = 0 với mọi đa tạp đóng}", 32, cols={"b": RED}).move_to([0, -2.8, 0])
        fitw(P3, 8.4).move_to([0, -2.8, 0])
        self.play(FadeIn(P3), run_time=0.6)
        self.play(FadeIn(step_tag("⇒ con số này không phân biệt được gì", -3.7, RED, 26)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- dòng chảy ----------
        e = self.beat("flow")
        self.cap("Dòng chảy làm đều độ cong (mô hình một chiều)")
        cc = np.array([0, 2.4, 0])

        def poly(P, col):
            return VMobject().set_points_as_corners([cc + np.array([x, y, 0]) for x, y in np.vstack([P, P[:1]])]).set_stroke(col, 4)
        cur = poly(FLOW[0], C6)
        self.play(Create(cur), run_time=1.0)
        frames = [0, 20, 60, 140, 300, 600, 1100, 1700, 2400]
        for i, k in enumerate(frames[1:]):
            self.play(Transform(cur, poly(FLOW[k], spectral((i + 1) / len(frames)))), run_time=0.8, rate_func=linear)
        self.play(flash(cc, GOLD, r_max=1.2), run_time=0.6)
        F1 = X("{a|∂ₜ γ} {eq|=} {b|κ N}", 44, cols={"b": GOLD}).move_to([0, EQ1, 0])
        F2 = X("{a|∂ₜ g} {eq|=} {b|−2 Ric}", 44, cols={"b": GOLD}).move_to([0, EQ2, 0])
        self.play(FadeIn(F1), FadeIn(step_tag("đường cong: chảy theo độ cong", EQ1 - 0.6, SOFT, 22)), run_time=0.6)
        self.play(FadeIn(F2), FadeIn(step_tag("dòng Ricci (Hamilton, Perelman)", EQ2 - 0.6, SOFT, 22)), run_time=0.6)
        self.play(FadeIn(step_tag("cổ chai → phẫu thuật → các mảnh tròn dần", EQ3 - 0.3, MINT, 26)), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rows = [("χ = V − E + F, không đổi khi chia nhỏ", GOLD), ("cầu 2, xuyến 0, mỗi quai − 2: χ = 2 − 2g", SOFT),
                ("∫K dA = 2πχ  (Gauss–Bonnet)", MINT), ("3 chiều: χ = 0, cần dòng Ricci", C4)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.6) for s, c in rows]).arrange(DOWN, buff=0.7).move_to([0, 2.0, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[0], "Định lý"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("lập phương khoan một hầm vuông xuyên qua", 30, GOLD, y=-3.6), para("V, E, F = ?  χ = ?", 32, INK, y=-4.6))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
