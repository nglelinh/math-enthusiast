"""Reel dft-roots-of-unity (chương 6, bài 06_16 Đối ngẫu Pontryagin–Fourier).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching dft_roots_of_unity.py DftRootsOfUnity
Các phép biến đổi: ω = e^{2πi/8}, ω⁸ = 1; đặc trưng χⱼ(k) = ω^{jk}, ω^{j(a+b)} = ω^{ja}ω^{jb};
∑ω^{jk} = (1 − ω^{jN})/(1 − ω^{j}) = 0 (j ≢ 0), = N (j ≡ 0); F(j) = ∑ f(k)ω^{−jk}; công thức ngược bằng đổi thứ tự tổng;
tích chập: k = m + n, ω^{−j(m+n)} = ω^{−jm}ω^{−jn} -> F·G; 12 × 13 = [1,2]*[1,3] = [1,5,6]; N² vs N log N.
Lời dẫn và mốc giây: vo_scripts_dft_roots_of_unity.py.
"""
from me_kit import *
from vo_scripts_dft_roots_of_unity import BEATS

N = 8
W = np.exp(2j * np.pi / N)
for j in range(N):
    s = sum(W ** (j * k) for k in range(N))
    assert abs(s - (N if j == 0 else 0)) < 1e-9
SIG = np.array([np.cos(2 * np.pi * k / N) + 0.8 * np.cos(2 * np.pi * 2 * k / N) + 0.6 for k in range(N)])
SPEC = np.array([sum(SIG[k] * W ** (-j * k) for k in range(N)) for j in range(N)])
assert np.allclose(np.abs(SPEC), [4.8, 4, 3.2, 0, 0, 0, 3.2, 4], atol=1e-9)
assert np.allclose(np.fft.fft(SIG), SPEC)
assert np.allclose([sum(SPEC[j] * W ** (j * k) for j in range(N)) / N for k in range(N)], SIG)
f_, g_ = np.random.RandomState(1).rand(N), np.random.RandomState(2).rand(N)
cv = np.array([sum(f_[m] * g_[(k - m) % N] for m in range(N)) for k in range(N)])
assert np.allclose(np.fft.fft(cv), np.fft.fft(f_) * np.fft.fft(g_))
assert list(np.convolve([2, 1], [3, 1])) == [6, 5, 1] and 12 * 13 == 156
assert 1024 ** 2 == 1048576 and 1024 * 10 == 10240
assert abs(sum(np.exp(2j * np.pi * 2 * k / 6) for k in range(6))) < 1e-9 and abs(sum(np.exp(2j * np.pi * 6 * k / 6) for k in range(6)) - 6) < 1e-9

CC = np.array([0, 3.0, 0])
R = 2.2
EQ1, EQ2, EQ3, EQ4 = -1.2, -2.5, -3.8, -5.1


def cp(z, c=CC, r=R):
    return c + r * np.array([z.real, z.imag, 0])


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


def vec_chain(zs, start, scale, color_fn, width=4):
    """vectơ nối đuôi: trả về VGroup các Arrow và điểm cuối."""
    p = np.array(start, float)
    arrs = VGroup()
    for i, z in enumerate(zs):
        q = p + scale * np.array([z.real, z.imag, 0])
        if np.linalg.norm(q - p) > 1e-6:
            arrs.add(Arrow(p, q, buff=0, stroke_width=width, color=color_fn(i), max_tip_length_to_length_ratio=0.18, max_stroke_width_to_length_ratio=12))
        p = q
    return arrs, p


class DftRootsOfUnity(BeatScene):
    TITLE = "Căn của đơn vị và biến đổi Fourier rời rạc"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Tám căn bậc tám của 1: ω = e^(2πi/8)")
        circ = Circle(R, stroke_color=DIM, stroke_width=2).move_to(CC)
        axes = VGroup(Line(CC + LEFT * 2.7, CC + RIGHT * 2.7, color=DIM, stroke_width=1), Line(CC + DOWN * 2.7, CC + UP * 2.7, color=DIM, stroke_width=1))
        self.play(Create(circ), FadeIn(axes), run_time=0.8)
        roots = VGroup(*[glow_dot(cp(W ** k), spectral_n(k, N), radius=0.07, halo=0.25) for k in range(N)])
        labs = VGroup(*[X("ω^{%d}" % k if k > 1 else ("1" if k == 0 else "ω"), 26, spectral_n(k, N)).move_to(cp(W ** k, r=R + 0.45)) for k in range(N)])
        for k in range(N):
            self.play(FadeIn(roots[k], scale=0.5), FadeIn(labs[k]), run_time=0.3)
        mover = glow_dot(cp(1), GOLD, radius=0.1, halo=0.4)
        self.play(FadeIn(mover), run_time=0.3)
        H1 = X("{a|z} {ar|↦} {b|ω}{c|·z} {s|=} {d|quay 45°}", 40, cols={"d": GOLD}).move_to([0, EQ1, 0])
        self.play(FadeIn(H1), run_time=0.5)
        for k in range(1, N + 1):
            self.play(Rotate(mover, 2 * np.pi / N, about_point=CC), run_time=0.45)
            self.play(flash(cp(W ** k), spectral_n(k % N, N), r_max=0.4), run_time=0.2)
        H2 = X("{a|ω}^{8} {eq|=} {b|1}", 48, cols={"b": GOLD}).move_to([0, EQ2 - 0.2, 0])
        self.play(FadeIn(H2), run_time=0.5)
        show_box(self, stmt_box(H2, "Tính chất"))
        self.play(FadeIn(step_tag("nhóm ℤ/8 viết bằng phép quay", EQ3 - 0.2)), run_time=0.4)
        self.hold(e)
        self.clear_stage(keep=[circ, axes, roots, labs])
        self.remove(mover)

        # ---------- đặc trưng ----------
        e = self.beat("chars")
        self.cap("Đặc trưng: χⱼ(k) = ω^(jk), một đồng hồ cho mỗi j")
        self.play(VGroup(circ, axes, roots, labs).animate.scale(0.55).move_to([0, 4.4, 0]), run_time=0.7)
        clocks = VGroup()
        js = [1, 2, 3, 4]
        cxs = [-3.2, -1.07, 1.07, 3.2]
        hands = []
        for j, x in zip(js, cxs):
            c = np.array([x, 1.0, 0])
            cl = Circle(0.85, stroke_color=spectral_n(j - 1, 4), stroke_width=2.5).move_to(c)
            ticks = VGroup(*[Dot(c + 0.85 * np.array([np.cos(2 * np.pi * k / N), np.sin(2 * np.pi * k / N), 0]), radius=0.03, color=DIM) for k in range(N)])
            hd = Line(c, c + RIGHT * 0.8, stroke_width=4, color=spectral_n(j - 1, 4))
            lb = T("j = %d" % j, 24, spectral_n(j - 1, 4)).move_to(c + DOWN * 1.15)
            clocks.add(VGroup(cl, ticks, hd, lb))
            hands.append((hd, c, j))
        self.play(FadeIn(clocks), run_time=0.6)
        kt = T("k = 0", 30, INK).move_to([0, -0.6, 0])
        self.add(kt)
        for k in range(1, 9):
            self.play(*[Rotate(hd, 2 * np.pi * j / N, about_point=c) for hd, c, j in hands],
                      Transform(kt, T("k = %d" % k, 30, INK).move_to([0, -0.6, 0])), run_time=0.55)
        C1 = X("{l|ω^{j(a + b)}} {eq|=} {a|ω^{ja}} {dot|·} {b|ω^{jb}}", 46, cols={"a": GOLD, "b": GOLD}).move_to([0, EQ3 + 0.3, 0])
        self.play(FadeIn(C1), run_time=0.6)
        show_box(self, stmt_box(C1, "Tính chất then chốt"))
        self.play(FadeIn(step_tag("cộng thời gian ⇒ nhân trên đường tròn", EQ4 - 0.2)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- trực giao ----------
        e = self.beat("orth")
        self.cap("Cộng mọi giá trị của một đồng hồ")
        for j, scale, ctr in [(1, 0.9, np.array([0, 1.6, 0])), (2, 1.3, np.array([0, 1.6, 0])), (0, 0.55, np.array([-2.2, 1.6, 0]))]:
            zs = [W ** (j * k) for k in range(N)]
            arrs, end = vec_chain(zs, ctr, scale, lambda i: spectral_n(i, N))
            lab = X("{a|j = %d:} {s|∑ ω^{%dk}} {eq|=} {v|%d}" % (j, j, N if j == 0 else 0), 38, cols={"v": GOLD if j == 0 else MINT}).move_to([0, -2.2, 0])
            self.play(FadeIn(lab), run_time=0.4)
            self.play(LaggedStart(*[GrowArrow(a) for a in arrs], lag_ratio=0.4), run_time=2.6 if j else 2.0)
            self.play(flash(end, GOLD if j == 0 else MINT, r_max=0.6), run_time=0.6)
            if j == 0:
                tot = Arrow(ctr, end, buff=0, color=GOLD, stroke_width=7)
                self.play(GrowArrow(tot), run_time=0.5)
                self.wait(0.8)
                self.play(FadeOut(arrs), FadeOut(tot), FadeOut(lab), run_time=0.4)
            else:
                self.wait(0.8)
                self.play(FadeOut(arrs), FadeOut(lab), run_time=0.4)
        O1 = X("{s|∑_{k} ω^{jk}} {eq|=} {v|N nếu N chia hết j, 0 nếu không}", 34, cols={"v": GOLD})
        fitw(O1, 8.0).move_to([0, -3.4, 0])
        self.play(FadeIn(O1), run_time=0.6)
        show_box(self, stmt_box(O1, "Định lý"))
        self.hold(e)
        self.clear_stage(keep=[O1])
        self.play(FadeOut(O1), run_time=0.3)

        # ---------- chứng minh bằng cấp số nhân ----------
        e = self.beat("geom")
        self.cap("Biến đổi 1: tổng cấp số nhân, công bội ω^j")
        G1 = X("{s|∑ ω^{jk}} {eq|=} {f|1 − ω^{jN}//1 − ω^{j}}", 50, cols={"f": INK}).move_to([0, 3.8, 0])
        self.play(FadeIn(G1), run_time=0.7)
        G2 = X("{s|∑ ω^{jk}} {eq|=} {f|1 − 1//1 − ω^{j}}", 50).move_to([0, 1.4, 0])
        G1b = G1.copy(); self.add(G1b)
        self.play(FadeIn(step_tag("ω^N = 1 ⇒ ω^(jN) = 1", 2.6, SOFT, 26)), run_time=0.3)
        morph(self, G1b, G2, hl=["f"], rt=1.3)
        G3 = X("{s|∑ ω^{jk}} {eq|=} {z|0}", 54, cols={"z": GOLD}).move_to([0, -0.6, 0])
        G2b = G2.copy(); self.add(G2b)
        self.play(FadeIn(step_tag("tử số bằng 0, mẫu khác 0 khi N không chia hết j", 0.3, SOFT, 24)), run_time=0.3)
        morph(self, G2b, G3, hl=["f"], src={"z": "f"}, rt=1.2)
        warn = step_tag("N chia hết j ⇒ mẫu = 0: mọi số hạng bằng 1, tổng = N", -1.8, RED, 24)
        self.play(FadeIn(warn), run_time=0.4)
        # minh hoạ: đa giác khép kín j = 3 (sao 8 cánh)
        zs = [W ** (3 * k) for k in range(N)]
        arrs, end = vec_chain(zs, np.array([-1.2, -5.0, 0]), 1.2, lambda i: spectral_n(i, N), width=3)
        self.play(LaggedStart(*[GrowArrow(a) for a in arrs], lag_ratio=0.3), run_time=2.0)
        self.play(flash(end, MINT, r_max=0.5), FadeIn(T("j = 3: khép kín", 24, MINT).move_to([2.8, -4.6, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- DFT ----------
        e = self.beat("dft")
        self.cap("Biến đổi Fourier: quấn tín hiệu quanh đường tròn")
        D1 = X("{F|F(j)} {eq|=} {s|∑_{k} f(k)} {w|ω^{−jk}}", 46, cols={"w": GOLD}).move_to([0, 5.2, 0])
        self.play(FadeIn(D1), run_time=0.6)
        bx0, by0 = -3.6, 2.4
        bars = VGroup(*[Rectangle(width=0.5, height=max(0.02, 0.6 * SIG[k]), stroke_width=0, fill_color=C4, fill_opacity=0.85).move_to([bx0 + 0.6 * k + 0.25, by0, 0], aligned_edge=DOWN if SIG[k] >= 0 else UP) for k in range(N)])
        base = Line([bx0 - 0.1, by0, 0], [bx0 + 4.9, by0, 0], color=DIM)
        self.play(FadeIn(base), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.1), run_time=1.0)
        self.play(FadeIn(T("f(k)", 24, C4).move_to([bx0 + 2.4, by0 + 2.0, 0])), run_time=0.3)
        wc = np.array([2.6, 3.0, 0])
        wcirc = Circle(0.9, stroke_color=DIM, stroke_width=1.5).move_to(wc)
        self.play(Create(wcirc), run_time=0.4)
        sx0, sy0 = -3.6, -4.4
        sbase = Line([sx0 - 0.1, sy0, 0], [sx0 + 7.4, sy0, 0], color=DIM)
        self.play(FadeIn(sbase), FadeIn(T("|F(j)|", 24, GOLD).move_to([sx0 + 0.3, sy0 + 2.6, 0])), run_time=0.4)
        sbars = VGroup()
        for j in range(N):
            zs = [SIG[k] * W ** (-j * k) for k in range(N)]
            arrs, end = vec_chain(zs, np.array([0, -1.2, 0]), 0.32, lambda i: spectral_n(i, N), width=3)
            jl = T("j = %d" % j, 26, GOLD).move_to([-3.2, -0.6, 0])
            spokes = VGroup(*[Line(wc, wc + 0.9 * min(SIG[k], 2) / 2 * np.array([np.cos(-2 * np.pi * j * k / N), np.sin(-2 * np.pi * j * k / N), 0]), color=spectral_n(k, N), stroke_width=3) for k in range(N)])
            rt = 1.2 if j < 3 else 0.6
            self.play(FadeIn(jl), FadeIn(spokes), LaggedStart(*[GrowArrow(a) for a in arrs], lag_ratio=0.25), run_time=rt)
            tot = Arrow(np.array([0, -1.2, 0]), end, buff=0, color=GOLD, stroke_width=6) if abs(SPEC[j]) > 1e-6 else None
            h = 0.5 * abs(SPEC[j])
            sb_ = Rectangle(width=0.6, height=max(h, 0.02), stroke_width=0, fill_color=GOLD if h > 0.1 else DIM, fill_opacity=0.9).move_to([sx0 + 0.9 * j + 0.35, sy0, 0], aligned_edge=DOWN)
            sl = T(str(j), 22, DIM).move_to([sx0 + 0.9 * j + 0.35, sy0 - 0.3, 0])
            anims = [GrowFromEdge(sb_, DOWN), FadeIn(sl)]
            if tot is not None:
                anims.append(GrowArrow(tot))
            self.play(*anims, run_time=0.5)
            sbars.add(sb_)
            self.wait(0.3 if j < 3 else 0.1)
            self.play(FadeOut(arrs), FadeOut(jl), FadeOut(spokes), *([FadeOut(tot)] if tot is not None else []), run_time=0.3)
        self.play(*[Indicate(sbars[j], color=GOLD) for j in (1, 2, 6, 7)], run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- công thức ngược ----------
        e = self.beat("inverse")
        self.cap("Biến đổi 2: đổi thứ tự tổng, dùng tính trực giao")
        I1 = X("{a|∑_{j} F(j)ω^{jk}} {eq|=} {b|∑_{j} ∑_{m} f(m)ω^{−jm}ω^{jk}}", 34).move_to([0, 4.2, 0])
        fitw(I1, 8.4).move_to([0, 4.2, 0])
        self.play(FadeIn(I1), run_time=0.7)
        I2 = X("{a|∑_{j} F(j)ω^{jk}} {eq|=} {f|∑_{m} f(m)} {in|∑_{j} ω^{j(k − m)}}", 34, cols={"in": GOLD}).move_to([0, 2.6, 0])
        fitw(I2, 8.4).move_to([0, 2.6, 0])
        I1b = I1.copy(); self.add(I1b)
        self.play(FadeIn(step_tag("đổi thứ tự hai tổng", 3.4, SOFT, 24)), run_time=0.3)
        morph(self, I1b, I2, hl=["b"], src={"f": "b", "in": "b"}, rt=1.4)
        I3 = X("{a|∑_{j} F(j)ω^{jk}} {eq|=} {f|f(k)} {in|·N}", 40, cols={"in": GOLD}).move_to([0, 0.8, 0])
        I2b = I2.copy(); self.add(I2b)
        self.play(FadeIn(step_tag("tổng trong = N khi m = k, = 0 khi m ≠ k", 1.75, SOFT, 24)), run_time=0.3)
        morph(self, I2b, I3, hl=["in", "f"], rt=1.4)
        I4 = X("{f|f(k)} {eq|=} {n|1//N} {s|∑_{j} F(j)ω^{jk}}", 48, cols={"n": GOLD}).move_to([0, -1.4, 0])
        self.play(TransformFromCopy(I3, I4), run_time=1.2)
        show_box(self, stmt_box(I4, "Công thức ngược"))
        # minh hoạ tái dựng tín hiệu bằng 3 sóng
        bx0, by0 = -3.6, -5.6
        base = Line([bx0 - 0.1, by0, 0], [bx0 + 7.4, by0, 0], color=DIM)
        self.play(FadeIn(base), run_time=0.3)
        xs = np.linspace(0, N, 200)
        part = np.zeros_like(xs) + 0.6
        cur = None
        for comp, col in [(np.cos(2 * np.pi * xs / N), C4), (0.8 * np.cos(2 * np.pi * 2 * xs / N), C6)]:
            part = part + comp
            g = VMobject().set_points_smoothly([[bx0 + 7.2 * x / N, by0 + 0.45 * y, 0] for x, y in zip(xs, part)]).set_stroke(col, 3)
            self.play(Create(g) if cur is None else Transform(cur, g), run_time=1.0)
            if cur is None:
                cur = g
        dots = VGroup(*[Dot([bx0 + 7.2 * k / N, by0 + 0.45 * SIG[k], 0], radius=0.07, color=GOLD) for k in range(N)])
        self.play(LaggedStart(*[FadeIn(d, scale=1.5) for d in dots], lag_ratio=0.1), run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ---------- tích chập ----------
        e = self.beat("conv")
        self.cap("Biến đổi 3: đặt k = m + n, tách luỹ thừa")
        K0 = X("{c|(f ∗ g)(k)} {eq|=} {s|∑_{m} f(m) g(k − m)}", 38).move_to([0, 5.1, 0])
        self.play(FadeIn(K0), run_time=0.6)
        K1 = X("{F|∑_{k} (f ∗ g)(k)ω^{−jk}} {eq|=} {s|∑_{m,n} f(m)g(n)} {w|ω^{−j(m + n)}}", 32, cols={"w": GOLD}).move_to([0, 3.6, 0])
        fitw(K1, 8.4).move_to([0, 3.6, 0])
        self.play(FadeIn(K1), FadeIn(step_tag("đặt k = m + n", 4.35, SOFT, 22)), run_time=0.7)
        K2 = X("{F|∑_{k} (f ∗ g)(k)ω^{−jk}} {eq|=} {s|∑_{m,n} f(m)g(n)} {w1|ω^{−jm}} {w2|ω^{−jn}}", 32, cols={"w1": GOLD, "w2": GOLD}).move_to([0, 2.0, 0])
        fitw(K2, 8.4).move_to([0, 2.0, 0])
        K1b = K1.copy(); self.add(K1b)
        self.play(FadeIn(step_tag("đặc trưng: tổng ⇒ tích", 2.8, SOFT, 22)), run_time=0.3)
        morph(self, K1b, K2, hl=["w"], src={"w1": "w", "w2": "w"}, rt=1.4)
        K3 = X("{F|(f ∗ g)^} {eq|=} {a|∑_{m} f(m)ω^{−jm}} {d|·} {b|∑_{n} g(n)ω^{−jn}}", 32, cols={"a": C4, "b": C6}).move_to([0, 0.4, 0])
        fitw(K3, 8.4).move_to([0, 0.4, 0])
        K2b = K2.copy(); self.add(K2b)
        self.play(FadeIn(step_tag("hai tổng tách rời", 1.2, SOFT, 22)), run_time=0.3)
        morph(self, K2b, K3, hl=["s", "w1", "w2"], src={"a": "w1", "b": "w2"}, rt=1.4)
        K4 = X("{F|(f ∗ g)^(j)} {eq|=} {a|F(j)} {d|·} {b|G(j)}", 50, cols={"a": C4, "b": C6}).move_to([0, -1.6, 0])
        self.play(TransformFromCopy(K3, K4), run_time=1.2)
        show_box(self, stmt_box(K4, "Định lý tích chập"))
        self.play(FadeIn(step_tag("tích chập ⇒ phép nhân từng điểm", -3.0, MINT, 28)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- nhân số ----------
        e = self.beat("multiply")
        self.cap("Nhân số = tích chập các chữ số")
        M1 = X("{a|12} {x|×} {b|13} {eq|=} {c|?}", 50).move_to([0, 4.8, 0])
        self.play(FadeIn(M1), run_time=0.5)
        top = VGroup(*[T(s, 40, C4) for s in ["1", "2"]]).arrange(RIGHT, buff=0.6).move_to([0, 3.4, 0])
        bot = VGroup(*[T(s, 40, C6) for s in ["3", "1"]]).arrange(RIGHT, buff=0.6).move_to([0, 2.3, 0])
        self.play(TransformFromCopy(M1["a"], top), run_time=0.6)
        # trượt dãy đảo ngược của 13 qua 12
        res_vals = [1, 5, 6]
        res = VGroup(*[T(str(v), 44, GOLD) for v in res_vals]).arrange(RIGHT, buff=0.6).move_to([0, 0.6, 0])
        self.play(FadeIn(bot), FadeIn(T("13 đảo ngược", 20, DIM).move_to([-3.2, 2.3, 0])), run_time=0.5)
        shifts = [-1.25, 0.0, 1.25]
        for i, s in enumerate(shifts):
            self.play(bot.animate.move_to([s * 0.85, 2.3, 0]), run_time=0.6)
            self.play(FadeIn(res[i], shift=0.2 * DOWN), flash(res[i].get_center(), GOLD, r_max=0.4), run_time=0.5)
        cvl = step_tag("1·1 = 1,  1·3 + 2·1 = 5,  2·3 = 6", -0.4, SOFT, 26)
        self.play(FadeIn(cvl), run_time=0.4)
        M2 = X("{a|12} {x|×} {b|13} {eq|=} {c|156}", 50, cols={"c": GOLD}).move_to([0, 4.8, 0])
        morph(self, M1, M2, hl=["c"], rt=0.9)
        # N² vs N log N
        C1 = X("{a|trực tiếp: N²} {eq|≈} {b|1 048 576}", 34, cols={"b": RED}).move_to([0, -2.0, 0])
        C2 = X("{a|FFT: N log₂ N} {eq|≈} {b|10 240}", 34, cols={"b": MINT}).move_to([0, -2.9, 0])
        self.play(FadeIn(C1), FadeIn(C2), FadeIn(step_tag("N = 1024", -1.3, DIM, 24)), run_time=0.6)
        b1 = Rectangle(width=7.0, height=0.4, stroke_width=0, fill_color=RED, fill_opacity=0.8).move_to([0, -4.2, 0])
        b2 = Rectangle(width=7.0 * 10240 / 1048576, height=0.4, stroke_width=0, fill_color=MINT, fill_opacity=0.9).move_to([-3.5, -4.9, 0], aligned_edge=LEFT)
        b1.align_to(b2, LEFT)
        self.play(GrowFromEdge(b1, LEFT), run_time=1.2)
        self.play(GrowFromEdge(b2, LEFT), flash(b2.get_right(), MINT, r_max=0.4), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rows = [("χⱼ(k) = ω^(jk): đặc trưng của ℤ/N", INK), ("∑ ω^(jk) = 0 khi N không chia hết j", GOLD),
                ("f(k) = (1/N) ∑ F(j) ω^(jk)", SOFT), ("(f ∗ g)^ = F · G", MINT), ("FFT: N log N thay vì N²", C4)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.6) for s, c in rows]).arrange(DOWN, buff=0.65).move_to([0, 1.8, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Định lý"), 0.5)
        show_box(self, stmt_box(grp[3], "Định lý"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("N = 6:  ∑ ω^(2k) = ?", 36, GOLD, y=-3.6), para("∑ ω^(6k) = ?", 34, INK, y=-4.6))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
