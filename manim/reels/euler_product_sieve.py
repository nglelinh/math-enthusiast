"""Reel euler-product-sieve (chương 1, bài 01_02 Giả thuyết Riemann): chứng minh tích Euler bằng cái sàng.

    export PATH=~/teaching/.venv-manim/bin:$PATH REEL_FONT="Arial" REEL_TITLE_FONT="Georgia"
    manim -qh --fps 30 --disable_caching euler_product_sieve.py EulerProductSieve
Mọi số trong hình đều tính thật và được assert bên dưới: (1 − p⁻²) nhân dần vào ζ(2) -> 1,2337 / 1,0966 / 1,0528 / 1,0313,
tích riêng phần ∏ 1/(1 − p⁻²) -> π²/6, ∏_{p≤P} p/(p−1) ≈ e^γ ln P (Mertens), tỉ lệ cặp nguyên tố cùng nhau -> 6/π².
Lời dẫn và mốc giây: vo_scripts_euler_product_sieve.py.
"""
import math
import os
from math import gcd

import me_kit
from me_kit import *
from vo_scripts_euler_product_sieve import BEATS

me_kit.TITLE_FONT = os.environ.get("REEL_TITLE_FONT", me_kit.TITLE_FONT)

# ====================== số liệu thật + assert ======================
Z2 = math.pi ** 2 / 6


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


PR = primes_upto(100000)
assert PR[:6] == [2, 3, 5, 7, 11, 13] and len(PR) == 9592 and PR[-1] == 99991

NG = 60
GRID_PR = [p for p in PR if p <= NG]
assert len(GRID_PR) == 17

# chuỗi riêng phần
NMAX = 100
H = np.cumsum([1 / n for n in range(1, NMAX + 1)])
S2 = np.cumsum([1 / n ** 2 for n in range(1, NMAX + 1)])
S3 = np.cumsum([1 / n ** 3 for n in range(1, NMAX + 1)])
assert abs(sum(1 / n ** 2 for n in range(1, 2000001)) - Z2) < 1e-6
Z3 = 1.2020569031595942
assert abs(S3[-1] - Z3) < 6e-5 and abs(H[-1] - 5.18737751763962) < 1e-9
assert round(float(S2[59]), 4) == 1.6284  # tổng 1..60 của 1/n²

# sàng ở s = 2
V = [Z2]
for p in (2, 3, 5, 7):
    V.append(V[-1] * (1 - 1 / p ** 2))
assert [round(v, 4) for v in V] == [1.6449, 1.2337, 1.0966, 1.0528, 1.0313], [round(v, 4) for v in V]
direct = sum(1 / n ** 2 for n in range(1, 2000001) if gcd(n, 210) == 1)
assert abs(direct - V[-1]) < 1e-5

# những ô còn sống trong lưới 1..60 sau khi sàng 2,3,5,7
ALIVE = {1}
for n in range(2, NG + 1):
    if all(n % p for p in (2, 3, 5, 7)):
        ALIVE.add(n)
assert sorted(ALIVE) == [1, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]
assert abs((1 / 2) * (2 / 3) * (4 / 5) * (6 / 7) - 8 / 35) < 1e-12

# phần thừa sau khi sàng p <= P
def excess(P):
    v = Z2
    for p in PR:
        if p > P:
            break
        v *= 1 - 1 / p ** 2
    return v - 1


EXC = [(P, excess(P)) for P in (7, 31, 101, 997)]
for P, e in EXC:
    assert 0 < e < 1 / P, (P, e)
assert EXC[0][1] > EXC[1][1] > EXC[2][1] > EXC[3][1]

# tích riêng phần ∏ 1/(1-p^-2)
PP = []
v = 1.0
for p in PR:
    v *= 1 / (1 - 1 / p ** 2)
    PP.append(v)
assert [round(PP[i], 4) for i in range(4)] == [1.3333, 1.5, 1.5625, 1.5951]
assert abs(PP[-1] - Z2) < 1e-4 and PP[-1] < Z2

# s = 1: ∏ p/(p-1) ~ e^γ ln P
EG = math.exp(0.5772156649015329)
MT = []
v = 1.0
for p in PR:
    v *= p / (p - 1)
    MT.append(v)
assert [MT[i] for i in range(4)] == [2.0, 3.0, 3.75, 4.375]
assert abs(MT[-1] - EG * math.log(PR[-1])) / MT[-1] < 1e-3 and MT[-1] > 20
for N in (50, 100, 1000):
    assert H[min(N, NMAX) - 1] <= MT[[i for i, p in enumerate(PR) if p <= N][-1]] if N <= NMAX else True
HH = np.cumsum(1.0 / np.arange(1, 100001))
assert all(HH[PR[i] - 1] <= MT[i] for i in range(0, len(PR), 7))
assert sum(1 / n for n in range(1, 1001)) <= MT[[i for i, p in enumerate(PR) if p <= 1000][-1]]

assert abs(Z2 - V[1] - Z2 / 4) < 1e-12 and round(Z2 / 4, 4) == 0.4112
assert 4 * 3 * 1 * 7 == 84 and 2 * 9 * 5 * 1 == 90 and gcd(12, 18) == 6 and gcd(8, 15) == 1
assert round(float(HH[6]), 4) == 2.5929 and MT[3] == 4.375 and 2 * 1.5 * 1.25 * (7 / 6) == 4.375
ZEROS = [14.134725, 21.022040, 25.010858]
assert abs(1 / 4 + 1 / 9 - 13 / 36) < 1e-12 and (1 - 1 / 4) * (1 - 1 / 9) == 2 / 3
# cặp nguyên tố cùng nhau trong bảng 40x40
G = 40
COP = np.array([[1 if gcd(a, b) == 1 else 0 for b in range(1, G + 1)] for a in range(1, G + 1)])
ROWFRAC = [COP[:r + 1].sum() / ((r + 1) * G) for r in range(G)]
assert ROWFRAC[0] == 1.0 and abs(ROWFRAC[-1] - 6 / math.pi ** 2) < 0.012, ROWFRAC[-1]
assert gcd(8, 12) == 4 and gcd(35, 12) == 1
# ví dụ: ước nguyên tố nhỏ nhất
EXS = [(84, "2²·3·7"), (45, "3²·5"), (35, "5·7"), (77, "7·11"), (121, "11²")]
EXP = [2, 3, 5, 7, 11]
for n, _ in EXS:
    assert min(p for p in PR if n % p == 0) in EXP
assert 84 == 2 ** 2 * 3 * 7 and 45 == 3 ** 2 * 5 and 121 == 11 ** 2
assert abs(15 / math.pi ** 2 - Z2 / (math.pi ** 4 / 90)) < 1e-12 and round(15 / math.pi ** 2, 4) == 1.5198

ROSE = C7
CYAN = C2


def nf(v, d=4):
    return f"{v:.{d}f}".replace(".", ",")


# ====================== hình ======================
def tpos(n):
    r, c = divmod(n - 1, 10)
    return np.array([-3.33 + c * 0.74, 4.3 - r * 0.68, 0])


def make_tile(n, color=DIM):
    rect = RoundedRectangle(width=0.66, height=0.56, corner_radius=0.1, stroke_color=color, stroke_width=2,
                            fill_color=color, fill_opacity=0.10)
    lab = T(str(n), 22, INK)
    return VGroup(rect, lab).move_to(tpos(n))


def light(tile, color=GOLD):
    return AnimationGroup(tile[0].animate.set_stroke(color).set_fill(color, 0.35), tile[1].animate.set_color(color))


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


class Chart:
    """khung toạ độ tự vẽ (không LaTeX)."""

    def __init__(self, x0, x1, y0, y1, cx, cy, w, h, xt, yt, xfmt=str, yfmt=str):
        self.x0, self.x1, self.y0, self.y1, self.cx, self.cy, self.w, self.h = x0, x1, y0, y1, cx, cy, w, h
        self.frame = VGroup()
        L, B = cx - w / 2, cy - h / 2
        self.frame.add(Line([L, B, 0], [L + w, B, 0], stroke_width=2, color=DIM), Line([L, B, 0], [L, B + h, 0], stroke_width=2, color=DIM))
        for x in xt:
            p = self.c2p(x, y0)
            self.frame.add(Line(p, p + DOWN * 0.08, stroke_width=2, color=DIM), T(xfmt(x), 20, DIM).move_to(p + DOWN * 0.3))
        for y in yt:
            p = self.c2p(x0, y)
            self.frame.add(Line(p, p + RIGHT * 0.1, stroke_width=2, color=DIM), T(yfmt(y), 20, DIM).move_to(p + LEFT * 0.34))
            self.frame.add(Line(p, self.c2p(x1, y), stroke_width=1, color=DIM).set_opacity(0.18))

    def c2p(self, x, y):
        return np.array([self.cx - self.w / 2 + (x - self.x0) / (self.x1 - self.x0) * self.w,
                         self.cy - self.h / 2 + (y - self.y0) / (self.y1 - self.y0) * self.h, 0])

    def line(self, pts, color, width=4):
        m = VMobject().set_stroke(color, width)
        m.set_points_as_corners([self.c2p(*p) for p in pts] if len(pts) > 1 else [self.c2p(*pts[0]), self.c2p(*pts[0]) + RIGHT * 0.001])
        return m


class Meter:
    """thanh đo giá trị 0..1,8 với vạch 1 và π²/6; val là ValueTracker."""

    def __init__(self, scene, y, v0=Z2, x0=-3.6, w=7.2, vmax=1.8):
        self.scene, self.y, self.x0, self.k = scene, y, x0, w / vmax
        self.val = ValueTracker(v0)
        self.track = RoundedRectangle(width=w, height=0.34, corner_radius=0.1, stroke_width=1.5, stroke_color=DIM,
                                      fill_color=DIM, fill_opacity=0.12).move_to([x0 + w / 2, y, 0])
        self.bar = always_redraw(lambda: Rectangle(width=max(self.val.get_value() * self.k, 0.02), height=0.3, stroke_width=0,
                                                   fill_color=GOLD, fill_opacity=0.85).move_to(
            [x0 + max(self.val.get_value() * self.k, 0.02) / 2, y, 0]))
        self.read = always_redraw(lambda: T(nf(self.val.get_value()), 34, GOLD).move_to(
            [min(max(x0 + self.val.get_value() * self.k, x0 + 0.6), x0 + w - 0.6), y + 0.55, 0]))
        t1 = Line([x0 + 1 * self.k, y - 0.28, 0], [x0 + 1 * self.k, y + 0.28, 0], stroke_width=3, color=MINT)
        t1l = T("1", 24, MINT).move_to([x0 + 1 * self.k, y - 0.55, 0])
        t2 = Line([x0 + Z2 * self.k, y - 0.28, 0], [x0 + Z2 * self.k, y + 0.28, 0], stroke_width=3, color=CYAN)
        t2l = T("π²/6", 24, CYAN).move_to([x0 + Z2 * self.k, y - 0.55, 0])
        self.static = VGroup(self.track, t1, t1l, t2, t2l)

    def show(self, rt=0.6):
        self.scene.play(FadeIn(self.static), FadeIn(self.bar), FadeIn(self.read), run_time=rt)

    def to(self, v, rt=1.2):
        return self.val.animate.set_value(v)


class EulerProductSieve(BeatScene):
    TITLE = "Tích Euler: chiếc sàng trên chuỗi zeta"
    VO = {n: s for _, n, s in BEATS}

    def hold(self, until):
        now = float(self.renderer.time)
        print(f"SLACK {until - now:.1f}", flush=True)
        super().hold(until)

    def build_grid(self, lag=0.012, rt=1.4):
        tiles = {n: make_tile(n) for n in range(1, NG + 1)}
        self.play(LaggedStart(*[FadeIn(t, scale=0.7) for t in tiles.values()], lag_ratio=lag), run_time=rt)
        return tiles

    def sieve_step(self, p, alive, tiles, meter, vnew, rt_fly=2.0, flashes=4, color=ROSE):
        """nhân với p^-s: bản sao của mỗi ô sống n bay đến ô p·n; rồi hai bên triệt tiêu."""
        srcs = [n for n in sorted(alive) if n * p <= NG]
        dots = VGroup(*[glow_dot(tpos(n), color, radius=0.06, halo=0.24) for n in srcs])
        self.play(FadeIn(dots, scale=1.4), run_time=0.5)
        anims = [MoveAlongPath(d, ArcBetweenPoints(tpos(n), tpos(n * p), angle=-0.7)) for d, n in zip(dots, srcs)]
        self.play(LaggedStart(*anims, lag_ratio=0.07), run_time=rt_fly)
        kill = [n * p for n in srcs]
        self.play(*[tiles[k][0].animate.set_stroke(color).set_fill(color, 0.45) for k in kill], run_time=0.5)
        self.play(*[flash(tpos(k), color, r_max=0.55, run_time=0.8) for k in kill[:flashes]],
                  *[FadeOut(tiles[k], scale=0.3) for k in kill], FadeOut(dots, scale=0.3), meter.to(vnew), run_time=1.3)
        for k in kill:
            self.remove(tiles[k])
        return alive - set(kill)

    def construct(self):
        # ============ 1. hook ============
        e = self.beat("hook")
        self.cap("Tổng trên mọi số hay tích trên số nguyên tố?")
        tiles = self.build_grid()
        pr_tiles = [tiles[p] for p in GRID_PR]
        for i, t in enumerate(pr_tiles):
            self.play(light(t), *([flash(t.get_center(), GOLD, r_max=0.5, run_time=0.7)] if i % 3 == 0 else []), run_time=0.45)
        # thanh cộng 1/n² nối đuôi
        x0, K0, yb = -3.6, 4.2, -0.9
        kt = ValueTracker(0)

        def bar():
            k = int(kt.get_value())
            g = VGroup()
            x = x0
            for n in range(1, k + 1):
                w = K0 / n ** 2
                g.add(Rectangle(width=max(w, 0.012), height=0.42, stroke_width=0, fill_color=spectral_n(n - 1, NG), fill_opacity=0.9).move_to([x + max(w, 0.012) / 2, yb, 0]))
                x += w
            return g

        bar_m = always_redraw(bar)
        read = always_redraw(lambda: T("n ≤ %d:  Σ 1/n² = %s" % (max(int(kt.get_value()), 1), nf(float(S2[max(int(kt.get_value()), 1) - 1]))), 30, GOLD).move_to([0, yb + 0.85, 0]))
        lim = Line([x0 + K0 * Z2, yb - 0.38, 0], [x0 + K0 * Z2, yb + 0.38, 0], stroke_width=3, color=CYAN)
        limt = T("π²/6 ≈ 1,6449", 26, CYAN).move_to([x0 + K0 * Z2 - 0.3, yb - 0.7, 0])
        self.add(bar_m, read)
        self.play(kt.animate.set_value(NG), run_time=10.0, rate_func=linear)
        self.play(Create(lim), FadeIn(limt), flash(lim.get_center(), CYAN, r_max=0.7), run_time=0.9)
        q = para("Tổng trên MỌI số tự nhiên\n= tích chỉ trên SỐ NGUYÊN TỐ ?", 36, GOLD, y=-3.4, w=8.0)
        self.play(FadeIn(q, shift=0.2 * UP), run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ============ 2. zeta, chỉ khi s > 1 ============
        e = self.beat("zeta")
        self.cap("Hàm zeta và điều kiện hội tụ", GOLD)
        f0 = X("{a|ζ(s)} = 1 + {b|1//2^{s}} + {c|1//3^{s}} + {d|1//4^{s}} + …", 40, cols={"a": GOLD}).move_to([0, 4.7, 0])
        fitw(f0, 8.2)
        self.play(FadeIn(f0, shift=0.2 * DOWN), run_time=0.8)
        ch = Chart(0, NMAX, 0, 5.5, 0.15, 0.6, 7.0, 6.0, [0, 25, 50, 75, 100], [1, 2, 3, 4, 5])
        self.play(FadeIn(ch.frame), run_time=0.7)
        k2 = ValueTracker(2)
        K = lambda: max(2, int(k2.get_value()))
        curves = []
        for arr, col in ((H, RED), (S2, GOLD), (S3, MINT)):
            ln = always_redraw(lambda arr=arr, col=col: ch.line([(i, float(arr[i - 1])) for i in range(1, K() + 1)], col, 4))
            dt = always_redraw(lambda arr=arr, col=col: glow_dot(ch.c2p(K(), float(arr[K() - 1])), col, radius=0.07, halo=0.26))
            curves += [ln, dt]
        rd = always_redraw(lambda: T("N = %d" % K(), 26, INK).move_to(ch.c2p(50, 5.05)))
        self.add(*curves, rd)
        self.play(k2.animate.set_value(NMAX), run_time=12.0, rate_func=linear)
        l2 = DashedLine(ch.c2p(0, Z2), ch.c2p(NMAX, Z2), color=GOLD, stroke_width=2.5).set_opacity(0.8)
        l3 = DashedLine(ch.c2p(0, Z3), ch.c2p(NMAX, Z3), color=MINT, stroke_width=2.5).set_opacity(0.8)
        t2 = T("s = 2 → 1,6449", 22, GOLD).next_to(ch.c2p(NMAX, Z2), UP, buff=0.08).shift(LEFT * 1.1)
        t3 = T("s = 3 → 1,2021", 22, MINT).next_to(ch.c2p(NMAX, Z3), DOWN, buff=0.08).shift(LEFT * 1.1)
        t1 = T("s = 1: tăng mãi, không có giới hạn", 22, RED).move_to(ch.c2p(42, 3.0))
        self.play(Create(l2), Create(l3), FadeIn(t2), FadeIn(t3), run_time=1.0)
        self.play(FadeIn(t1), flash(ch.c2p(NMAX, float(H[-1])), RED, r_max=0.7), run_time=0.9)
        lnc = VMobject().set_stroke(RED, 2.5, 0.7).set_fill(opacity=0)
        lnc.set_points_as_corners([ch.c2p(x, math.log(x) + 0.5772) for x in range(2, NMAX + 1)])
        lnt = T("1 + 1/2 + … + 1/N  ≈  ln N + 0,577", 22, RED).move_to(ch.c2p(62, 3.95))
        self.play(Create(lnc), FadeIn(lnt), run_time=3.0)
        self.cap("Chỉ khi s > 1 tổng mới hữu hạn", GOLD)
        self.hold(e)
        self.clear_stage()

        # ============ 3. sàng 2 ============
        e = self.beat("sieve2")
        self.cap("Sàng số 2: nhân rồi trừ, số chẵn biến mất", ROSE)
        tiles = self.build_grid()
        meter = Meter(self, -0.9)
        meter.show()
        lab = X("ζ(s)  (s = 2)", 34, GOLD).move_to([0, -2.3, 0])
        self.play(FadeIn(lab), run_time=0.5)
        alive = set(range(1, NG + 1))
        lab2 = X("(1 − 1/2^{s}) · ζ(s)", 34, ROSE).move_to([0, -2.3, 0])
        # hai cặp cụ thể: ô n nhân 1/2^s thành ô 2n
        for n0 in (5, 9):
            pe = X("(1/%d^{s}) · (1/2^{s}) = 1/%d^{s}" % (n0, 2 * n0), 32, ROSE).move_to([0, -3.4, 0])
            self.play(tiles[n0][0].animate.set_stroke(ROSE, 4), tiles[2 * n0][0].animate.set_stroke(CYAN, 4), run_time=0.6)
            d5 = glow_dot(tpos(n0), ROSE, radius=0.07, halo=0.28)
            self.add(d5)
            self.play(FadeIn(pe, shift=0.2 * UP), MoveAlongPath(d5, ArcBetweenPoints(tpos(n0), tpos(2 * n0), angle=-0.7)), run_time=2.0)
            self.play(flash(tpos(2 * n0), ROSE, r_max=0.7), tiles[2 * n0][0].animate.set_stroke(DIM, 2), tiles[n0][0].animate.set_stroke(DIM, 2), FadeOut(d5), run_time=1.0)
            self.play(FadeOut(pe), run_time=0.4)
        alive = self.sieve_step(2, alive, tiles, meter, V[1], rt_fly=5.0, flashes=6)
        self.play(ReplacementTransform(lab, lab2), run_time=0.6)
        kx = meter.k
        rm = Rectangle(width=(Z2 - V[1]) * kx, height=0.3, stroke_width=0, fill_color=ROSE, fill_opacity=0.75).move_to(
            [meter.x0 + (V[1] + Z2) / 2 * kx, meter.y, 0])
        rmt = para("phần bị xoá = ζ(2)/4 = 0,4112", 26, ROSE, y=-3.4, w=8.0)
        self.play(FadeIn(rm), FadeIn(rmt), run_time=0.8)
        gl = para("Mỗi ô chẵn 2n bị bản sao của ô n triệt tiêu", 26, SOFT, y=-4.1, w=8.0)
        self.play(FadeIn(gl), run_time=0.5)
        self.hold(e)
        self.play(FadeOut(gl), FadeOut(rm), FadeOut(rmt), run_time=0.4)

        # ============ 4. sàng 3, 5, 7 ============
        e = self.beat("sieve357")
        self.cap("Sàng tiếp 3, 5, 7: chỉ ô còn sống mới nhân", ROSE)
        ghost = RoundedRectangle(width=0.66, height=0.56, corner_radius=0.1, stroke_color=RED, stroke_width=2.5).move_to(tpos(6))
        ghost_t = T("6 đã bị xoá ở bước 2", 20, RED).move_to(tpos(6) + UP * 0.55)
        self.play(Create(ghost), FadeIn(ghost_t), run_time=0.7)
        chips = X("(1 − 1/2^{s})(1 − 1/3^{s})", 34, ROSE).move_to([0, -2.3, 0])
        alive = self.sieve_step(3, alive, tiles, meter, V[2], rt_fly=4.2, flashes=5)
        self.play(FadeOut(ghost), FadeOut(ghost_t), ReplacementTransform(lab2, chips), run_time=0.7)
        chips2 = X("(1 − 1/2^{s})(1 − 1/3^{s})(1 − 1/5^{s}) ζ(s)", 30, ROSE)
        fitw(chips2, 8.2).move_to([0, -2.3, 0])
        alive = self.sieve_step(5, alive, tiles, meter, V[3], rt_fly=3.5, flashes=4)
        self.play(ReplacementTransform(chips, chips2), run_time=0.6)
        chips3 = X("(1 − 1/2^{s})(1 − 1/3^{s})(1 − 1/5^{s})(1 − 1/7^{s}) ζ(s)", 26, ROSE)
        fitw(chips3, 8.2).move_to([0, -2.3, 0])
        alive = self.sieve_step(7, alive, tiles, meter, V[4], rt_fly=3.0, flashes=3)
        self.play(ReplacementTransform(chips2, chips3), run_time=0.6)
        assert alive == ALIVE, sorted(alive)
        self.play(*[light(tiles[n]) for n in sorted(alive)], run_time=0.8)
        self.play(*[flash(tpos(n), GOLD, r_max=0.5, run_time=0.8) for n in (1, 11, 13, 59)], run_time=0.9)
        gl = para("Còn sống: số 1 và các số không có ước nguyên tố ≤ 7\n(8/35 ≈ 22,9% số nguyên)", 26, GOLD, y=-3.5, w=8.0)
        self.play(FadeIn(gl), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ============ 5. mỗi số bị xoá đúng một lần ============
        e = self.beat("once")
        self.cap("Mỗi số bị xoá ở ước nguyên tố nhỏ nhất của nó", GOLD)
        cols_x = [-0.5 + 1.05 * k for k in range(5)]
        y_head = 4.7
        heads = VGroup(*[T("p = %d" % p, 24, SOFT).move_to([x, y_head, 0]) for p, x in zip(EXP, cols_x)])
        self.play(FadeIn(heads), run_time=0.6)
        rows = []
        for r, (n, fac) in enumerate(EXS):
            y = 3.55 - 1.0 * r
            card = VGroup(T(str(n), 34, GOLD), T("= " + fac, 24, INK)).arrange(RIGHT, buff=0.18).move_to([-2.6, y, 0])
            card.align_to([-3.9, 0, 0], LEFT)
            cells = VGroup(*[RoundedRectangle(width=0.82, height=0.62, corner_radius=0.1, stroke_color=DIM, stroke_width=1.8,
                                              fill_color=DIM, fill_opacity=0.08).move_to([x, y, 0]) for x in cols_x])
            rows.append((n, card, cells, y))
            self.play(FadeIn(card), FadeIn(cells), run_time=0.45)
        for n, card, cells, y in rows:
            first = min(p for p in PR if n % p == 0)
            fi = EXP.index(first)
            dot = glow_dot([cols_x[0] - 0.85, y, 0], GOLD, radius=0.07, halo=0.28)
            self.add(dot)
            for j, p in enumerate(EXP[:fi + 1]):
                self.play(dot.animate.move_to([cols_x[j], y, 0]), run_time=0.5 if j < fi else 0.55)
                if n % p:
                    cells[j].set_stroke(DIM)
                    self.add(T("–", 26, DIM).move_to([cols_x[j], y, 0]))
            cells[fi].set_stroke(ROSE).set_fill(ROSE, 0.4)
            burn = T("xoá", 24, ROSE, weight=BOLD).move_to([cols_x[fi], y, 0])
            self.play(FadeIn(burn), flash([cols_x[fi], y, 0], ROSE, r_max=0.7, run_time=0.8), dot.animate.set_opacity(0), run_time=0.7)
            self.remove(dot)
            for j in range(fi + 1, len(EXP)):
                self.add(T("·", 26, DIM).move_to([cols_x[j], y, 0]))
            self.add(burn)
        note = para("Ở các bước p sau đó, số này không còn nữa", 24, SOFT, y=-1.7, w=8.0)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
        self.clear_stage()
        # phần thừa co về 0
        self.cap("Sàng xong p ≤ P: còn 1 + phần thừa nhỏ hơn 1/P", GOLD)
        base_x, kx = -3.3, 4.0
        items = VGroup()
        for i, (P, ex) in enumerate(EXC):
            y = 3.6 - i * 1.5
            lbP = T("P = %d" % P, 28, SOFT).move_to([-3.3 + 0.6, y + 0.55, 0]).align_to([-3.8, 0, 0], LEFT)
            one = Rectangle(width=kx, height=0.34, stroke_width=0, fill_color=GOLD, fill_opacity=0.85).move_to([base_x + kx / 2, y - 0.1, 0])
            wid = max(ex / 0.04 * 2.0, 0.015)
            exr = Rectangle(width=wid, height=0.34, stroke_width=0, fill_color=ROSE, fill_opacity=0.95).move_to([base_x + kx + wid / 2, y - 0.1, 0])
            val = T("phần thừa = %s   (< 1/P = %s)" % (nf(ex, 4), nf(1 / P, 4)), 22, ROSE).move_to([0.5, y - 0.65, 0])
            fitw(val, 7.6)
            items.add(VGroup(lbP, one, exr, val))
            self.play(FadeIn(lbP), FadeIn(one, shift=0.2 * RIGHT), run_time=0.7)
            self.play(GrowFromEdge(exr, LEFT), FadeIn(val), run_time=1.5)
        tailf = para("Phần thừa → 0 khi P → ∞, nên vế phải chỉ còn 1", 28, GOLD, y=-2.8, w=8.0)
        self.play(FadeIn(tailf), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ============ 6. cột cấp số nhân, tích Euler ============
        e = self.beat("product")
        self.cap("Chia hai vế: tích Euler. Mỗi nhân tử là một cột", GOLD)
        colp = [2, 3, 5, 7]
        cx = [-2.7, -0.9, 0.9, 2.7]
        cols = []
        for p, x in zip(colp, cx):
            title = X("{h|1//1 − %d^{−s}}" % p, 30, SOFT).move_to([x, 4.75, 0])
            blocks = VGroup()
            for lv in range(4):
                txt = "1" if lv == 0 else "%d^{−s}" % (p ** lv)
                if lv:
                    txt = "%d^{−s}" % (p ** lv)
                bk = RoundedRectangle(width=1.5, height=0.62, corner_radius=0.1, stroke_color=spectral_n(colp.index(p), 4), stroke_width=2,
                                      fill_color=spectral_n(colp.index(p), 4), fill_opacity=0.14)
                lb = X(txt, 28, INK)
                blocks.add(VGroup(bk, lb.move_to(bk)).move_to([x, 3.7 - lv * 0.8, 0]))
            dots = T("⋮", 30, DIM).move_to([x, 0.55, 0])
            cols.append((title, blocks, dots))
        self.play(LaggedStart(*[FadeIn(c[0], shift=0.2 * DOWN) for c in cols], lag_ratio=0.2), run_time=1.4)
        self.play(LaggedStart(*[FadeIn(b, shift=0.15 * DOWN) for c in cols for b in c[1]], lag_ratio=0.06), FadeIn(VGroup(*[c[2] for c in cols])), run_time=2.4)
        prev = None
        for lvls, rmath, note in (([2, 1, 0, 1], "4^{−s} · 3^{−s} · 1 · 7^{−s} = 84^{−s}", "84 = 2²·3·7: chỉ có đúng một cách chọn"),
                                  ([1, 2, 1, 0], "2^{−s} · 9^{−s} · 5^{−s} · 1 = 90^{−s}", "90 = 2·3²·5: lại đúng một cách")):
            if prev is not None:
                self.play(*[cols[i][1][l][0].animate.set_stroke(spectral_n(i, 4), 2).set_fill(spectral_n(i, 4), 0.14)
                            for i, l in enumerate(prev[0])], FadeOut(prev[1]), FadeOut(prev[2]), FadeOut(prev[3]), FadeOut(prev[4]), run_time=0.8)
            pts = [cols[i][1][l].get_center() for i, l in enumerate(lvls)]
            for i, l in enumerate(lvls):
                self.play(cols[i][1][l][0].animate.set_stroke(GOLD, 4).set_fill(GOLD, 0.35), run_time=0.5)
            path = VMobject().set_stroke(GOLD, 3)
            path.set_points_as_corners(pts)
            pd = glow_dot(pts[0], GOLD, radius=0.08, halo=0.3)
            self.add(pd)
            self.play(Create(path), MoveAlongPath(pd, path), run_time=1.8, rate_func=linear)
            res = X(rmath, 36, GOLD).move_to([0, -0.35, 0])
            fitw(res, 8.0)
            self.play(FadeIn(res, shift=0.2 * UP), flash(pts[-1], GOLD, r_max=0.7), run_time=0.9)
            res2 = para(note, 26, SOFT, y=-1.2, w=8.0)
            self.play(FadeIn(res2), run_time=0.6)
            self.wait(1.4)
            prev = (lvls, path, pd, res, res2)
        self.clear_stage()
        # tích riêng phần
        self.cap("Nhân dần các cột (s = 2)", GOLD)
        meter = Meter(self, 3.2, v0=1.0)
        meter.show()
        kp = ValueTracker(0)
        KP = lambda: min(int(kp.get_value()), 25)
        rd = always_redraw(lambda: T("p ≤ %d:   ∏ 1/(1 − 1/p²) = %s" % (PR[max(KP(), 1) - 1], nf(PP[max(KP(), 1) - 1])), 30, INK).move_to([0, 1.8, 0]))
        dd = always_redraw(lambda: glow_dot([meter.x0 + PP[max(KP(), 1) - 1] * meter.k, meter.y, 0], WHITE, radius=0.07, halo=0.3))
        self.add(rd, dd)
        meter.val.add_updater(lambda m: m.set_value(PP[max(KP(), 1) - 1]))
        self.play(kp.animate.set_value(25), run_time=10.0, rate_func=linear)
        meter.val.clear_updaters()
        self.play(flash([meter.x0 + Z2 * meter.k, meter.y, 0], CYAN, r_max=0.8), run_time=0.9)
        thm = X("{a|ζ(s)} = {b|∑_{n=1}^{∞}} {c|1//n^{s}} = {d|∏_{p}} {e|1//1 − p^{−s}}", 38, cols={"a": GOLD}).move_to([0, -1.0, 0])
        fitw(thm, 7.0)
        sbox = stmt_box(thm, "Định lý (Tích Euler)")
        show_box(self, sbox)
        cond = para("với s > 1 (hoặc Re s > 1)", 28, MINT, y=-2.3, w=8.0)
        self.play(FadeIn(thm), FadeIn(cond), run_time=0.8)
        self.hold(e)
        self.clear_stage()

        # ============ 7. vô hạn số nguyên tố ============
        e = self.beat("primes")
        self.cap("s = 1: tích p/(p−1) tăng mãi ⇒ vô hạn số nguyên tố", RED)
        ineq = para("1 + 1/2 + … + 1/N  ≤  ∏ p/(p − 1)   (p ≤ N)", 30, INK, y=4.8, w=8.2)
        self.play(FadeIn(ineq), run_time=0.7)
        ex7 = para("Ví dụ N = 7:\n1 + 1/2 + … + 1/7 = 2,5929\n≤  2 · 3/2 · 5/4 · 7/6 = 4,375", 28, GOLD, y=3.5, w=8.2)
        self.play(FadeIn(ex7, shift=0.2 * UP), run_time=1.0)
        self.wait(3.0)
        self.play(FadeOut(ex7), run_time=0.5)
        LN = math.log(PR[-1])
        sample = list(range(0, 40)) + list(range(40, len(PR), 30)) + [len(PR) - 1]
        ch = Chart(0, 11.6, 0, 22, 0.1, 0.8, 6.9, 7.0, [0, 2, 4, 6, 8, 10], [5, 10, 15, 20], xfmt=lambda x: str(x), yfmt=str)
        axl = T("ln P", 22, DIM).move_to(ch.c2p(11.2, 0) + DOWN * 0.65)
        self.play(FadeIn(ch.frame), FadeIn(axl), run_time=0.6)
        ref = DashedLine(ch.c2p(0.2, EG * 0.2), ch.c2p(11.6, EG * 11.6), color=CYAN, stroke_width=2.5).set_opacity(0.85)
        refl = T("e^γ · ln P", 24, CYAN).move_to(ch.c2p(8.0, 12.2))
        self.play(Create(ref), FadeIn(refl), run_time=0.9)
        km = ValueTracker(0)
        KM = lambda: min(int(km.get_value()), len(sample) - 1)
        hl = always_redraw(lambda: ch.line([(math.log(PR[sample[i]]), float(HH[PR[sample[i]] - 1])) for i in range(0, KM() + 1)], RED, 4))
        hlt = T("1 + 1/2 + … + 1/N", 22, RED).move_to(ch.c2p(9.2, 5.2))
        self.add(hl)
        self.play(FadeIn(hlt), run_time=0.4)
        KM = lambda: min(int(km.get_value()), len(sample) - 1)
        curve = always_redraw(lambda: ch.line([(math.log(PR[sample[i]]), MT[sample[i]]) for i in range(0, KM() + 1)], GOLD, 5))
        head = always_redraw(lambda: glow_dot(ch.c2p(math.log(PR[sample[KM()]]), MT[sample[KM()]]), GOLD, radius=0.08, halo=0.3))
        rdm = always_redraw(lambda: T("p ≤ %d:  ∏ p/(p−1) = %s" % (PR[sample[KM()]], nf(MT[sample[KM()]], 3)), 28, GOLD).move_to([0, 4.0, 0]))
        self.add(curve, head, rdm)
        self.play(km.animate.set_value(len(sample) - 1), run_time=13.0, rate_func=linear)
        self.play(flash(ch.c2p(LN, MT[-1]), GOLD, r_max=0.8), run_time=0.9)
        why = para("Nếu chỉ có hữu hạn số nguyên tố,\ntích này là một số cố định: vô lý", 28, ROSE, y=-4.6, w=8.0)
        self.play(FadeIn(why), run_time=0.7)
        self.hold(e)
        self.clear_stage()

        # ============ 8. xác suất nguyên tố cùng nhau ============
        e = self.beat("coprime")
        self.cap("Hai số a, b ngẫu nhiên: nguyên tố cùng nhau?", GOLD)
        eq = X("∏_{p} (1 − 1//p^{2}) = 1//ζ(2) = 6//π^{2} ≈ 0,6079", 34, GOLD)
        fitw(eq, 8.2).move_to([0, 4.8, 0])
        self.play(FadeIn(eq), run_time=0.8)
        d1 = VGroup(T("12 = 2²·3", 28, INK), T("18 = 2·3²", 28, INK), T("chung 2 và 3 → gcd = 6", 24, ROSE)).arrange(DOWN, buff=0.15)
        d2 = VGroup(T("8 = 2³", 28, INK), T("15 = 3·5", 28, INK), T("không chung ước → gcd = 1", 24, CYAN)).arrange(DOWN, buff=0.15)
        fitw(d1, 3.5).move_to([-2.15, 2.9, 0])
        fitw(d2, 3.5).move_to([2.15, 2.9, 0])
        bb1 = SurroundingRectangle(d1, color=ROSE, buff=0.22, corner_radius=0.12, stroke_width=2.5)
        bb2 = SurroundingRectangle(d2, color=CYAN, buff=0.22, corner_radius=0.12, stroke_width=2.5)
        self.play(FadeIn(d1), Create(bb1), run_time=1.0)
        self.play(FadeIn(d2), Create(bb2), run_time=1.0)
        self.play(flash(bb1.get_center(), ROSE, r_max=1.0), flash(bb2.get_center(), CYAN, r_max=1.0), run_time=1.0)
        px1 = para("p = 2 chia hết cả a và b với xác suất 1/2 · 1/2 = 1/4", 26, GOLD, y=0.9, w=8.2)
        px2 = para("không bị p = 2 chặn: 1 − 1/4 = 3/4;  p = 3: 1 − 1/9 = 8/9, …", 26, GOLD, y=0.2, w=8.2)
        self.play(FadeIn(px1, shift=0.2 * UP), run_time=1.0)
        self.wait(1.2)
        self.play(FadeIn(px2, shift=0.2 * UP), run_time=1.0)
        self.wait(1.8)
        self.play(FadeOut(d1), FadeOut(d2), FadeOut(bb1), FadeOut(bb2), FadeOut(px1), FadeOut(px2), run_time=0.6)
        cell = 0.11
        gy = 2.0
        rows_img = []
        for r in range(G):
            arr = np.zeros((1, G, 4), dtype=np.uint8)
            for c in range(G):
                col = np.array(ManimColor(CYAN).to_rgb()) * 255 if COP[r, c] else np.array(ManimColor(ROSE).to_rgb()) * 255
                arr[0, c, :3] = col.astype(np.uint8)
                arr[0, c, 3] = 235
            im = ImageMobject(arr).set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
            im.height = cell
            im.width = cell * G
            im.move_to([0, gy + (G / 2 - r - 0.5) * cell, 0])
            rows_img.append(im)
        frame = Rectangle(width=cell * G, height=cell * G, stroke_width=2, stroke_color=DIM).move_to([0, gy, 0])
        la = T("a", 22, DIM).move_to([-cell * G / 2 - 0.3, gy + cell * G / 2 - 0.1, 0])
        lb = T("b", 22, DIM).move_to([-cell * G / 2 + 0.1, gy + cell * G / 2 + 0.3, 0])
        lg1 = T("gcd = 1", 22, CYAN).move_to([-1.5, gy - cell * G / 2 - 0.4, 0])
        lg2 = T("gcd > 1", 22, ROSE).move_to([1.5, gy - cell * G / 2 - 0.4, 0])
        self.play(Create(frame), FadeIn(la), FadeIn(lb), FadeIn(lg1), FadeIn(lg2), run_time=0.7)
        ch = Chart(0, G * G, 0.5, 1.0, 0.1, -2.9, 6.9, 3.0, [0, 400, 800, 1200, 1600], [0.5, 0.6, 0.7, 0.8, 0.9, 1.0],
                   yfmt=lambda y: nf(y, 1))
        self.play(FadeIn(ch.frame), run_time=0.5)
        l6 = DashedLine(ch.c2p(0, 6 / math.pi ** 2), ch.c2p(G * G, 6 / math.pi ** 2), color=GOLD, stroke_width=2.5)
        l6t = T("6/π² ≈ 0,6079", 22, GOLD).move_to(ch.c2p(1250, 0.66))
        self.play(Create(l6), FadeIn(l6t), run_time=0.6)
        kr = ValueTracker(0)
        KR = lambda: int(kr.get_value())
        pts_f = [(0, 1.0)] + [((r + 1) * G, ROWFRAC[r]) for r in range(G)]
        curve = always_redraw(lambda: ch.line(pts_f[:KR() + 2], GOLD if True else GOLD, 4))
        self.add(curve)
        rdr = always_redraw(lambda: T("tỉ lệ ô xanh: %s" % nf(pts_f[KR() + 1][1] if KR() < G else ROWFRAC[-1], 4), 26, CYAN).move_to([0, -1.1, 0]))
        self.add(rdr)
        for r in range(G):
            self.play(FadeIn(rows_img[r]), kr.animate.set_value(r + 1), run_time=0.22 if r < 20 else 0.17)
        self.play(flash(ch.c2p(G * G, ROWFRAC[-1]), CYAN, r_max=0.7), run_time=0.9)
        self.hold(e)
        self.clear_stage()
        for im in rows_img:
            self.remove(im)

        # ============ 9. tóm tắt + lịch sử + câu đố ============
        e = self.beat("summary")
        self.cap("Tóm tắt", GOLD)
        steps = ["1 · Nhân với 1/p^{s}", "2 · Trừ: p và bội của p biến mất", "3 · Sàng mọi p: chỉ còn 1", "4 · Chia: ζ(s) = ∏ 1/(1 − p^{−s})"]
        chips = VGroup()
        for i, s in enumerate(steps):
            if "^" in s or "−" in s:
                head, rest = s.split(" ", 2)[0:2], s
            tx = X(s.replace(" ", " "), 30, INK) if "^" in s else T(s, 30, INK)
            bx = RoundedRectangle(width=8.0, height=0.8, corner_radius=0.14, stroke_color=spectral_n(i, 4), stroke_width=2.5,
                                  fill_color=spectral_n(i, 4), fill_opacity=0.10).move_to([0, 4.4 - i * 1.05, 0])
            fitw(tx, 7.4).move_to(bx)
            chips.add(VGroup(bx, tx))
        self.play(LaggedStart(*[FadeIn(c, shift=0.2 * RIGHT) for c in chips], lag_ratio=0.35), run_time=2.8)
        pen = glow_dot(chips[0].get_left() + RIGHT * 0.25, GOLD, radius=0.08, halo=0.3)
        self.add(pen)
        for i, c in enumerate(chips):
            self.play(pen.animate.move_to(c.get_left() + RIGHT * 0.25), c[0].animate.set_stroke(GOLD, 4).set_fill(GOLD, 0.2), run_time=0.9)
            self.play(flash(c.get_left() + RIGHT * 0.25, GOLD, r_max=0.5, run_time=0.8), run_time=0.8)
        self.play(FadeOut(pen), run_time=0.3)
        # mặt phẳng phức: Euler (Re s > 1) và Riemann (thác triển)
        self.play(FadeOut(chips), run_time=0.7)
        ox, oy, kre, kim = -2.9, -1.9, 3.0, 0.13
        P = lambda re, im: np.array([ox + kre * re, oy + kim * im, 0])
        halfp = Rectangle(width=kre * 1.0, height=kim * 28, stroke_width=0, fill_color=GOLD, fill_opacity=0.14).move_to(
            (P(1, 0) + P(2, 28)) / 2)
        strip = Rectangle(width=kre * 1.0, height=kim * 28, stroke_width=0, fill_color=CYAN, fill_opacity=0.10).move_to(
            (P(0, 0) + P(1, 28)) / 2)
        axr = Line(P(-0.3, 0), P(2.0, 0), stroke_width=2, color=DIM)
        axi = Line(P(0, 0), P(0, 28), stroke_width=2, color=DIM)
        l1 = Line(P(1, 0), P(1, 28), stroke_width=2, color=GOLD)
        crit = DashedLine(P(0.5, 0), P(0.5, 28), color=CYAN, stroke_width=2.5)
        e_t = T("Euler 1737", 26, GOLD, weight=BOLD).move_to(P(1.5, 32.4))
        e_t2 = T("Re s > 1: tích hội tụ", 22, GOLD).move_to(P(1.5, 30.0))
        fitw(e_t2, 2.6)
        r_t = T("Riemann 1859", 26, CYAN, weight=BOLD).move_to(P(0.5, 32.4))
        r_t2 = T("mở rộng ζ ra mặt phẳng", 22, CYAN).move_to(P(0.5, 30.0))
        fitw(r_t2, 2.6)
        self.play(FadeIn(axr), FadeIn(axi), run_time=0.6)
        self.play(FadeIn(halfp), Create(l1), FadeIn(e_t), FadeIn(e_t2), run_time=1.4)
        pole = glow_dot(P(1, 0), RED, radius=0.07, halo=0.25)
        self.play(FadeIn(pole), run_time=0.5)
        self.play(FadeIn(strip), FadeIn(r_t), FadeIn(r_t2), run_time=1.4)
        self.play(Create(crit), run_time=0.9)
        zs = VGroup()
        for z in ZEROS:
            zs.add(glow_dot(P(0.5, z), WHITE, radius=0.06, halo=0.3))
        self.play(LaggedStart(*[FadeIn(z, scale=2.0) for z in zs], lag_ratio=0.5), run_time=1.6)
        self.play(*[flash(P(0.5, z), CYAN, r_max=0.5, run_time=0.9) for z in ZEROS], run_time=1.0)
        zt = T("ba không điểm đầu: 1/2 + 14,13i;  1/2 + 21,02i;  1/2 + 25,01i", 22, CYAN)
        fitw(zt, 8.2).move_to([0, oy - 0.65, 0])
        self.play(FadeIn(zt), run_time=0.6)
        self.wait(1.0)
        pz = para("Câu đố", 34, GOLD, y=-3.0, w=8.0)
        pq = X("∏_{p} (1 + 1//p^{2}) = ?", 44, INK)
        fitw(pq, 7.6).move_to([0, -4.0, 0])
        ph = para("Gợi ý: 1 + x = (1 − x²)/(1 − x)", 26, SOFT, y=-5.0, w=8.0)
        self.play(FadeIn(pz), FadeIn(pq, shift=0.2 * UP), run_time=0.9)
        self.play(FadeIn(ph), run_time=0.6)
        self.hold(e)
        self.wait(2.0)
