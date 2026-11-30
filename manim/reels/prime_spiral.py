"""Reel: số nguyên tố trong toạ độ cực (r, θ) = (p, p): 6 cánh, 44 cánh, 280 tia (ý tưởng "prime spirals" của 3Blue1Brown).
Render: REEL_LANG=vi manim -qh prime_spiral.py PrimeSpiral   (lời đọc: prime_spiral_vo.py, kịch bản + mốc: vo_scripts_prime_spiral.py)
Đám điểm (tới 620 000 số nguyên) được vẽ bằng numpy thành ảnh ở mỗi khung hình, nên chạy nhanh dù có rất nhiều điểm.
Nền đen như reel mẫu của matheorems. Chỉ có bản tiếng Việt. Không cần LaTeX (Text Unicode)."""
from common import *
import common
import json, os, re
from math import gcd
import numpy as np

config.background_color = "#000000"
FONT = common.FONT = "Arial"   # DejaVu Sans không có trên máy này; Arial có đủ dấu tiếng Việt và không làm chậm render
YEL = "#ffd166"
WORDS_PS = 3.0
VO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vo", "prime_spiral")

# ---------------- dữ liệu + kiểm tra số liệu ----------------
NMAX = 620000
_sv = np.ones(NMAX + 1, bool); _sv[:2] = False
for _i in range(2, int(NMAX ** 0.5) + 1):
    if _sv[_i]:
        _sv[_i * _i::_i] = False
NS = np.arange(1, NMAX + 1)
ISP = _sv[1:]
COS, SIN = np.cos(NS.astype(np.float64)), np.sin(NS.astype(np.float64))
PRIMES = NS[ISP]
assert len(PRIMES) == 50612 and PRIMES[49999] == 611953
assert list(PRIMES[:12]) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
COP44 = [a for a in range(44) if gcd(a, 44) == 1]
COP710 = [a for a in range(710) if gcd(a, 710) == 1]
assert len(COP44) == 20 and len(COP710) == 280
assert len([a for a in range(710) if a % 2]) == 355
assert len([a for a in range(710) if a % 2 and a % 5]) == 284
_used710 = set(np.unique(PRIMES % 710)) - {2, 5, 71}
assert _used710 == set(COP710)                       # mọi lớp nguyên tố cùng nhau đều đã có số nguyên tố
assert set(np.unique(PRIMES % 44)) - {2, 11} == set(COP44)
assert abs(44 / 7 - 2 * np.pi) < 0.0026 and abs(710 / 113 - 2 * np.pi) < 6e-7
assert f"{44 - 14 * np.pi:.4f}" == "0.0177"


def hsv(h, s=0.8, v=1.0):
    i = int(h * 6) % 6; f = h * 6 - int(h * 6)
    p, q, t = v * (1 - s), v * (1 - s * f), v * (1 - s * (1 - f))
    return [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)][i]


def palette(m):
    """màu cho từng số dư; xếp các lớp theo góc rồi rải màu theo tỉ lệ vàng để hai cánh kề nhau khác màu."""
    order = sorted(range(m), key=lambda a: a % (2 * np.pi))
    pal = np.zeros((m, 3))
    for rank, a in enumerate(order):
        pal[a] = hsv((rank * 0.6180339) % 1.0, 0.75, 1.0)
    return pal


PAL = {6: np.array([hsv(h) for h in [0.0, 0.08, 0.16, 0.33, 0.55, 0.78]]), 44: palette(44), 710: palette(710)}
ORDER710 = sorted(COP710, key=lambda a: a % (2 * np.pi))

SZ = 1040                 # ảnh vuông SZ x SZ px
DISK_R = 4.3              # bán kính đĩa trên màn hình (đơn vị manim)
CEN = np.array([0, 0.55, 0])


def fmt(n):
    return f"{int(n):,}".replace(",", ".")


def M(s, size=40, color=WHITE):
    """Công thức một dòng bằng Text Unicode: _{dưới}, ^{trên}."""
    toks = re.findall(r"_\{([^}]*)\}|\^\{([^}]*)\}|([^_^]+)", s)
    g = VGroup(); x = 0.0

    def piece(txt, sz, dy, x0):
        m = Text("|" + txt, font=FONT, font_size=sz, color=color)
        bar = m[0]
        m.shift(np.array([x0 - bar.get_right()[0], dy - bar.get_center()[1], 0]))
        m.remove(bar)
        return m
    for sub, sup, norm in toks:
        if norm:
            m = piece(norm, size, 0, x); x = m.get_right()[0] + 0.03
        else:
            t, dy = (sub, -size * 0.0055) if sub else (sup, size * 0.0065)
            m = piece(t, size * 0.6, dy, x - 0.05); x = m.get_right()[0] + 0.05
        g.add(m)
    return g.move_to(ORIGIN)


def to_screen(n, R):
    return CEN + DISK_R * (n / R) * np.array([np.cos(n), np.sin(n), 0])


class PrimeSpiral(Scene):
    def setup(self):
        self.durs = {}
        p = os.path.join(VO_DIR, "durations.json")
        if LANG == "vi" and os.path.exists(p):
            self.durs = json.load(open(p))
        self.starts = {}
        import prime_spiral_vo
        self.vo_text = prime_spiral_vo.VO
        # trạng thái của đám điểm
        V = lambda v: ValueTracker(v)
        self.st = dict(logR=V(np.log(40)), gi=V(0.0), gp=V(1.0), ps=V(9.0), gain=V(2.5),
                       tc=V(0.0), fp=V(0.0), f2=V(0.0), f5=V(0.0), f71=V(0.0), hl=V(-1.0), dim=V(1.0))
        self.mod = 6
        self.one = None          # chỉ sáng một lớp (lớp dư `one` theo self.mod)

    # ---------- vẽ đám điểm thành ảnh ----------
    def raster(self):
        g = {k: v.get_value() for k, v in self.st.items()}
        R = float(np.exp(g["logR"]))
        k = int(min(NMAX, R))
        n, isp = NS[:k], ISP[:k]
        rr = n / R
        a = np.where(isp, g["gp"], g["gi"] * (1 - g["fp"]))
        if g["f2"] > 0:
            a = a * np.where(n % 2 == 0, 1 - g["f2"], 1)
        if g["f5"] > 0:
            a = a * np.where(n % 5 == 0, 1 - g["f5"], 1)
        if g["f71"] > 0:
            a = a * np.where(n % 71 == 0, 1 - g["f71"], 1)
        m = self.mod
        res = n % m
        col = (1 - g["tc"]) * np.ones((k, 3)) + g["tc"] * PAL[m][res]
        col = np.where(isp[:, None], col, col * 0.75)
        if g["hl"] >= 0:                       # đếm tia: sáng dần theo thứ tự góc
            lit = np.zeros(710, bool); lit[ORDER710[:int(round(g["hl"]))]] = True
            a = a * np.where(lit[n % 710], 1.0, g["dim"])
        if self.one is not None:
            a = a * np.where(res == self.one, 1.0, g["dim"])
        px = np.round((COS[:k] * rr + 1) / 2 * (SZ - 1)).astype(np.int64)
        py = np.round((1 - SIN[:k] * rr) / 2 * (SZ - 1)).astype(np.int64)
        ok = (rr <= 1.0) & (a > 0.003)
        px, py, a, col = px[ok], py[ok], a[ok], col[ok]
        r = max(0, int(round(g["ps"])))
        offs = [(dx, dy) for dx in range(-r, r + 1) for dy in range(-r, r + 1) if dx * dx + dy * dy <= r * r + 0.5]
        X = (px[None, :] + np.array([o[0] for o in offs])[:, None]).ravel()
        Y = (py[None, :] + np.array([o[1] for o in offs])[:, None]).ravel()
        good = (X >= 0) & (X < SZ) & (Y >= 0) & (Y < SZ)
        idx = (Y * SZ + X)[good]
        w = np.tile(a, len(offs))[good]
        cw = np.tile(col, (len(offs), 1))[good]
        acc = np.stack([np.bincount(idx, weights=w * cw[:, c], minlength=SZ * SZ) for c in range(3)])
        img = 1 - np.exp(-g["gain"] * acc)
        rgb = (img.reshape(3, SZ, SZ).transpose(1, 2, 0) * 255).astype(np.uint8)
        alpha = rgb.max(axis=2, keepdims=True)
        return np.concatenate([rgb, alpha], axis=2)

    def beat(self, key):
        self.starts[key] = float(self.time)
        d = self.durs.get(key) or len(self.vo_text[key].split()) / WORDS_PS
        return self.time + d + 0.6

    def hold(self, until):
        if until > self.time:
            self.wait(until - self.time)

    def cap(self, s, color=WHITE, size=32, y=-4.55):
        return fit(T(s, size, color), 8.3).move_to([0, y, 0])

    def swap(self, old, new, rt=0.5):
        if old is None:
            self.play(FadeIn(new), run_time=rt)
        else:
            self.play(FadeOut(old), FadeIn(new), run_time=rt)
        return new

    def zoom(self, R1, rt, **anims):
        extra = [self.st[k].animate.set_value(v) for k, v in anims.items()]
        self.play(self.st["logR"].animate.set_value(np.log(R1)), *extra, run_time=rt, rate_func=smooth)

    def to(self, rt=1.0, *others, **kv):
        self.play(*[self.st[k].animate.set_value(v) for k, v in kv.items()], *others, run_time=rt)

    def construct(self):
        st = self.st
        title = T("Số nguyên tố trong toạ độ cực", 40, YEL).move_to([0, 6.8, 0])
        rule = M("(r, θ) = (p, p)", 34, WHITE).move_to([0, 6.1, 0])
        rim = Circle(radius=DISK_R, color=GREY, stroke_width=1.5, stroke_opacity=0.5).move_to(CEN)
        self.add(title, rule, rim)
        memo = {}

        def counter():
            x = min(NMAX, np.exp(st["logR"].get_value()))
            s = f"n ≤ {fmt(x)}   ·   {fmt(np.searchsorted(PRIMES, x, side='right'))} số nguyên tố"
            if s not in memo:
                memo.clear(); memo[s] = T(s, 26, GREY_A).move_to([0, 5.3, 0])
            return memo[s].copy()
        cnt = always_redraw(counter)

        # ============ 1. từng số nguyên tố một ============
        until = self.beat("intro")
        R0 = 40.0
        rings = VGroup(*[Circle(radius=DISK_R * r / R0, color=GREY, stroke_width=1, stroke_opacity=0.35).move_to(CEN)
                         for r in (10, 20, 30)])
        ax0 = Line(CEN, CEN + RIGHT * DISK_R, color=GREY, stroke_width=1, stroke_opacity=0.5)
        self.play(Create(rings), Create(ax0), run_time=1.0)
        c = self.cap("p = 2: đi ra xa 2, quay 2 radian")
        self.play(FadeIn(c), run_time=0.4)
        dots, labels = VGroup(), VGroup()
        for i, p in enumerate(PRIMES[:12]):
            p = int(p)
            ang = ValueTracker(0.0)
            ray = always_redraw(lambda: Line(CEN, CEN + DISK_R * (p / R0) * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0]),
                                             color=YEL, stroke_width=2))
            self.add(ray)
            rt = 1.4 if i < 4 else 0.55
            self.play(ang.animate.set_value(float(p)), run_time=rt, rate_func=smooth)
            d = Dot(to_screen(p, R0), radius=0.075, color=WHITE)
            lb = T(str(p), 20, GREY_A).next_to(d, normalize(to_screen(p, R0) - CEN) * 0.6 + UP * 0.001, buff=0.08)
            self.play(FadeIn(d, scale=2), FadeIn(lb), FadeOut(ray), run_time=0.35 if i >= 4 else 0.5)
            self.remove(ray)
            dots.add(d); labels.add(lb)
            if i == 0:
                c = self.swap(c, self.cap("p = 3: đi ra xa 3, quay 3 radian"))
            elif i == 1:
                c = self.swap(c, self.cap("rồi 5, 7, 11, 13, …"))
        c = self.swap(c, self.cap("12 số nguyên tố đầu tiên: trông lộn xộn"))
        self.hold(until)

        # ============ 2. mọi số nguyên: 6 cánh ============
        until = self.beat("ints")
        img = ImageMobject(self.raster()).set_height(2 * DISK_R).move_to(CEN)
        img.add_updater(lambda m: setattr(m, "pixel_array", self.raster()))
        self.add(img, cnt)
        self.play(FadeOut(dots), FadeOut(labels), FadeOut(rings), FadeOut(ax0), run_time=0.6)
        c = self.swap(c, self.cap("thêm mọi số nguyên (màu xám)"))
        self.to(1.2, gi=0.55)
        self.zoom(200, 6, ps=6.0, gain=2.0)
        c = self.swap(c, self.cap("6 cánh xoắn ốc: 6 radian ≈ 1 vòng (2π ≈ 6,28)"))
        self.wait(1.5)
        c = self.swap(c, self.cap("tô màu theo n mod 6"))
        leg = VGroup(*[VGroup(Dot(radius=0.09, color=rgb_to_color(PAL[6][r])), T(str(r), 24, WHITE)).arrange(RIGHT, buff=0.1)
                       for r in range(6)]).arrange(RIGHT, buff=0.45).move_to([0, -5.35, 0])
        self.to(1.5, FadeIn(leg), tc=1.0)
        self.zoom(240, 4)
        self.hold(until)

        # ============ 3. chỉ giữ số nguyên tố ============
        until = self.beat("primes6")
        c = self.swap(c, self.cap("bỏ hợp số, chỉ giữ số nguyên tố"))
        self.to(2.5, fp=1.0, gp=1.0)
        X = VGroup(*[Line(leg[r][0].get_corner(UL), leg[r][0].get_corner(DR), color=RED, stroke_width=4) for r in (0, 2, 3, 4)])
        self.play(Create(X), run_time=0.8)
        c = self.swap(c, self.cap("còn 2 trong 6 cánh: dư 1 và dư 5 (cộng thêm 2 và 3)"))
        self.hold(until)

        # ============ 4. thu nhỏ: 44 cánh ============
        until = self.beat("zoom44")
        c = self.swap(c, self.cap("lại vẽ mọi số nguyên, thu nhỏ tiếp"))
        self.play(FadeOut(leg), FadeOut(X), run_time=0.4)
        self.to(1.0, fp=0.0, tc=0.0)
        self.zoom(20000, 9, ps=2.0, gain=1.2, gi=0.5)
        c = self.swap(c, self.cap("44 cánh: 44 radian ≈ 7 vòng (44/7 ≈ 6,2857)"))
        self.wait(2.0)
        self.mod = 44
        c = self.swap(c, self.cap("tô màu theo n mod 44"))
        self.to(1.5, tc=1.0)
        self.wait(1.5)
        c = self.swap(c, self.cap("chỉ giữ số nguyên tố"))
        self.to(2.5, fp=1.0)
        n20 = T("20 cánh", 44, YEL).move_to([0, -5.5, 0])
        c = self.swap(c, self.cap("số dư không có ước chung với 44"))
        self.play(FadeIn(n20, scale=1.3), run_time=0.6)
        self.hold(until)

        # ============ 5. một cánh trôi dần ============
        until = self.beat("drift")
        self.play(FadeOut(n20), run_time=0.3)
        c = self.swap(c, self.cap("chỉ xem các số chia 44 dư 1"))
        self.one = 1
        st["dim"].set_value(1.0)
        self.to(1.2, dim=0.08, fp=0.0, gi=0.9)
        # các điểm đầu của lớp 1 mod 44 + góc lệch mỗi bước
        drift = T("mỗi bước +44: góc lệch thêm 44 − 14π ≈ 0,0177 rad", 28, YEL).move_to([0, -5.4, 0])
        self.play(FadeIn(drift), run_time=0.6)
        self.wait(2.0)
        c = self.swap(c, self.cap("lệch rất ít, cộng dồn lại thành xoắn ốc"))
        self.zoom(30000, 4)
        self.hold(until)

        # ============ 6. thu nhỏ: tia thẳng ============
        until = self.beat("zoom710")
        self.play(FadeOut(drift), run_time=0.3)
        self.one = None
        c = self.swap(c, self.cap("số nguyên tố tới hơn 600 nghìn"))
        self.to(1.0, dim=1.0, fp=1.0, tc=0.0)
        self.zoom(NMAX, 10, ps=1.0, gain=0.9)
        c = self.swap(c, self.cap("xoắn ốc duỗi thành tia: 710/113 ≈ 6,2831858 ≈ 2π"))
        self.mod = 710
        self.to(1.5, tc=1.0)
        self.hold(until)

        # ============ 7. đếm tia ============
        until = self.beat("count")
        c = self.swap(c, self.cap("đếm các tia, đi một vòng quanh tâm"))
        st["hl"].set_value(0.0)
        self.to(0.8, dim=0.12)
        rays = always_redraw(lambda: T(f"{int(round(st['hl'].get_value()))} tia", 46, YEL).move_to([0, -5.5, 0]))
        self.add(rays)
        self.play(st["hl"].animate.set_value(280), run_time=9, rate_func=linear)
        self.to(0.8, dim=1.0)
        self.hold(until)

        # ============ 8. vì sao 280 ============
        until = self.beat("why280")
        self.remove(rays)
        st["hl"].set_value(-1.0)
        rc = T("710 tia", 46, YEL).move_to([0, -5.5, 0])
        c = self.swap(c, self.cap("vẽ lại mọi số nguyên: mỗi số dư mod 710 là một tia"))
        self.to(1.5, FadeIn(rc), fp=0.0, gi=0.45)
        self.wait(1.5)
        for key, txt, num in [("f2", "bỏ số chẵn", 355), ("f5", "bỏ bội của 5", 284), ("f71", "bỏ bội của 71", 280)]:
            c = self.swap(c, self.cap(txt))
            new = T(f"{num} tia", 46, YEL).move_to([0, -5.5, 0])
            self.to(2.2, Transform(rc, new), **{key: 1.0})
            self.wait(1.0)
        c = self.swap(c, self.cap("số dư nguyên tố cùng nhau với 710 = 2 · 5 · 71"))
        self.wait(1.0)
        c = self.swap(c, self.cap("chỉ giữ số nguyên tố: vẫn đúng 280 tia"))
        self.to(2.0, fp=1.0, f2=0.0, f5=0.0, f71=0.0)
        self.hold(until)

        # ============ 9. Dirichlet: các cánh chia đều ============
        until = self.beat("dirichlet")
        self.play(FadeOut(rc), FadeOut(c), run_time=0.4)
        img.clear_updaters()
        self.play(FadeOut(img), FadeOut(rim), FadeOut(cnt), run_time=0.8)
        self.remove(img, cnt)
        hd = T("số nguyên tố trong từng cánh mod 44", 30, WHITE).move_to([0, 4.9, 0])
        X = ValueTracker(1.0)
        pal44 = PAL[44]
        W, H, base = 7.6, 6.5, -2.6

        def bars():
            k = int(np.searchsorted(PRIMES, X.get_value(), side="right"))
            cnts = np.bincount(PRIMES[:k] % 44, minlength=44)[COP44]
            top = max(1, cnts.max()) if X.get_value() > 2000 else 200
            g = VGroup()
            bw = W / 20
            for i, (a, v) in enumerate(zip(COP44, cnts)):
                h = max(0.01, H * v / (top * 1.08))
                g.add(Rectangle(width=bw * 0.78, height=h, stroke_width=0, fill_color=rgb_to_color(pal44[a]), fill_opacity=0.9)
                      .move_to([-W / 2 + bw * (i + 0.5), base + h / 2, 0]))
            g.add(T(f"p ≤ {fmt(X.get_value())}:   ít nhất {fmt(cnts.min())}, nhiều nhất {fmt(cnts.max())}", 26, GREY_A)
                  .move_to([0, base - 1.05, 0]))
            return g
        labs = VGroup(*[T(str(a), 16, GREY_A).move_to([-W / 2 + W / 20 * (i + 0.5), base - 0.3, 0]) for i, a in enumerate(COP44)])
        bg = always_redraw(bars)
        self.play(FadeIn(hd), FadeIn(labs), run_time=0.6)
        self.add(bg)
        self.play(X.animate.set_value(float(NMAX)), run_time=10, rate_func=lambda t: t ** 2)
        c = self.cap("Dirichlet: mỗi cánh có vô hạn số nguyên tố, và chia đều", YEL, 28, y=-5.25)
        self.play(FadeIn(c), run_time=0.6)
        c2 = self.cap("GRH (nếu đúng) chặn độ lệch giữa các cột; chỉ là liên hệ gián tiếp", GREY_A, 24, y=-5.95)
        self.play(FadeIn(c2), run_time=0.6)
        self.hold(until)
        self.play(FadeOut(VGroup(hd, labs, c, c2)), FadeOut(bg), run_time=0.6)
        self.remove(bg)

        # ============ 10. tóm tắt (công thức ngắn ở cuối) ============
        until = self.beat("outro")
        L = VGroup(M("44 / 7 ≈ 6,2857 ≈ 2π", 40, WHITE),
                   M("710 / 113 ≈ 6,2831858 ≈ 2π", 40, WHITE),
                   M("φ(44) = 20 cánh,   φ(710) = 280 tia", 40, YEL),
                   M("φ(m) = số a < m có gcd(a, m) = 1", 32, GREY_A),
                   T("Dirichlet: gcd(a, m) = 1 ⇒ vô hạn p ≡ a (mod m)", 32, SKY)).arrange(DOWN, buff=0.6).move_to([0, 2.6, 0])
        for x in L:
            fit(x, 8.3)
        for x in L:
            self.play(FadeIn(x, shift=UP * 0.2), run_time=0.6)
            self.wait(0.8)
        # thu nhỏ lại hình tia ở dưới
        st["logR"].set_value(np.log(NMAX)); st["fp"].set_value(1.0); st["tc"].set_value(1.0); self.mod = 710
        st["ps"].set_value(1.0); st["gain"].set_value(1.1)
        small = ImageMobject(self.raster()).set_height(5.2).move_to([0, -3.6, 0])
        self.play(FadeIn(small), run_time=1.2)
        self.hold(until)
        self.wait(1.0)
        os.makedirs(VO_DIR, exist_ok=True)
        json.dump(self.starts, open(os.path.join(VO_DIR, "starts_%s.json" % LANG), "w"))
