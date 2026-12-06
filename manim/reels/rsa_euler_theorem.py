"""Reel rsa-euler-theorem (chương 9, bài 09_06 Mật mã khoá công khai).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching rsa_euler_theorem.py RsaEulerTheorem
Các phép biến đổi: 3ᵏ mod 7 có chu kỳ 6; {1..6}·3 là hoán vị -> 3⁶·6! ≡ 6! -> 3⁶ ≡ 1; φ(15) = 8, a^φ(n) ≡ 1;
RSA p = 5, q = 11, n = 55, φ = 40, e = 3, 40 = 13·3 + 1 -> d = 27; c = 7³ ≡ 13; 13²⁷ bằng bình phương liên tiếp ≡ 7;
m^{ed} = m^{1 + kφ} = m·(m^φ)^k ≡ m.
Lời dẫn và mốc giây: vo_scripts_rsa_euler_theorem.py.
"""
from math import gcd, factorial
from me_kit import *
from vo_scripts_rsa_euler_theorem import BEATS

assert [pow(3, k, 7) for k in range(1, 7)] == [3, 2, 6, 4, 5, 1]
assert sorted(3 * x % 7 for x in range(1, 7)) == list(range(1, 7))
assert pow(3, 6, 7) * factorial(6) % 7 == factorial(6) % 7
assert all(pow(a, 6, 7) == 1 for a in range(1, 7))
U15 = [x for x in range(1, 15) if gcd(x, 15) == 1]
assert U15 == [1, 2, 4, 7, 8, 11, 13, 14] and len(U15) == (3 - 1) * (5 - 1)
assert all(pow(a, 8, 15) == 1 for a in U15)
P, Q, E = 5, 11, 3
N, PHI = P * Q, (P - 1) * (Q - 1)
D = pow(E, -1, PHI)
assert (N, PHI, D) == (55, 40, 27) and 40 == 13 * 3 + 1 and (-13) % 40 == 27
C = pow(7, E, N)
assert C == 13 and pow(C, D, N) == 7
SQ = [pow(13, 2 ** i, 55) for i in range(5)]
assert SQ == [13, 4, 16, 36, 31] and bin(27) == "0b11011" and 31 * 36 * 4 * 13 % 55 == 7
assert all(pow(pow(m, E, N), D, N) == m for m in range(N))     # đúng với mọi m, kể cả bội của 5, 11
assert pow(3, -1, 20) == 7

EQ1, EQ2, EQ3, EQ4 = -1.2, -2.5, -3.8, -5.1
CC = np.array([0, 3.0, 0])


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


def clock_pt(k, n, r=2.0, c=CC):
    t = PI / 2 - TAU * k / n
    return c + r * np.array([np.cos(t), np.sin(t), 0])


class RsaEulerTheorem(BeatScene):
    TITLE = "RSA: vì sao giải mã luôn đúng"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Nhân với 3, lấy dư cho 7")
        ring = Circle(2.0, stroke_color=DIM, stroke_width=2).move_to(CC)
        self.play(Create(ring), run_time=0.6)
        nums = VGroup(*[T(str(k), 30, spectral_n(k, 7)).move_to(clock_pt(k, 7, 2.45)) for k in range(7)])
        ticks = VGroup(*[Dot(clock_pt(k, 7), radius=0.06, color=spectral_n(k, 7)) for k in range(7)])
        self.play(FadeIn(nums), FadeIn(ticks), run_time=0.6)
        x = 1
        dot = glow_dot(clock_pt(1, 7), GOLD, radius=0.1, halo=0.4)
        self.play(FadeIn(dot), run_time=0.3)
        seq = VGroup()
        for k in range(1, 7):
            nx = 3 * x % 7
            arc = ArcBetweenPoints(clock_pt(x, 7), clock_pt(nx, 7), angle=-0.8)
            trail = arc.copy().set_stroke(GOLD, 3, opacity=0.6)
            self.play(MoveAlongPath(dot, arc), Create(trail), run_time=0.6)
            self.play(flash(clock_pt(nx, 7), GOLD, r_max=0.4), run_time=0.25)
            s = X("{a|3}^{%d} {eq|≡} {b|%d}" % (k, nx), 30, cols={"b": GOLD})
            seq.add(s)
            x = nx
        seq.arrange_in_grid(rows=2, buff=(0.5, 0.25)).move_to([0, EQ1, 0])
        self.play(LaggedStart(*[FadeIn(s) for s in seq], lag_ratio=0.15), run_time=1.0)
        self.play(Create(hl_box(seq[-1])), run_time=0.5)
        self.play(FadeIn(step_tag("sau 6 bước về 1 (mod 7)", EQ2 - 0.2, SOFT, 26)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- Fermat ----------
        e = self.beat("fermat")
        self.cap("Biến đổi 1: nhân với 3 là một hoán vị")
        top = VGroup(*[T(str(k), 36, INK) for k in range(1, 7)]).arrange(RIGHT, buff=0.7).move_to([0, 4.6, 0])
        bot_vals = [3 * k % 7 for k in range(1, 7)]
        bot = VGroup(*[T(str(v), 36, GOLD) for v in bot_vals]).arrange(RIGHT, buff=0.7).move_to([0, 2.6, 0])
        self.play(FadeIn(top), run_time=0.5)
        arrows = VGroup()
        for i in range(6):
            a = Arrow(top[i].get_bottom(), bot[i].get_top(), buff=0.1, color=SOFT, stroke_width=3)
            arrows.add(a)
            self.play(GrowArrow(a), FadeIn(bot[i], shift=0.2 * DOWN), run_time=0.4)
        lbl = T("× 3 (mod 7)", 24, SOFT).move_to([3.4, 3.6, 0])
        self.play(FadeIn(lbl), run_time=0.3)
        # nối mỗi số dưới với vị trí cũ của nó ở dòng trên: hoán vị
        for i, v in enumerate(bot_vals):
            self.play(Indicate(top[v - 1], color=GOLD, scale_factor=1.3), Indicate(bot[i], color=GOLD, scale_factor=1.3), run_time=0.25)
        F1 = X("{a|(3·1)(3·2)…(3·6)} {eq|≡} {b|1·2·…·6}", 36).move_to([0, 1.0, 0])
        fitw(F1, 8.4).move_to([0, 1.0, 0])
        self.play(FadeIn(F1), run_time=0.6)
        F2 = X("{p|3^{6}} {x|·} {f|6!} {eq|≡} {g|6!}", 46, cols={"p": GOLD}).move_to([0, -0.4, 0])
        F1b = F1.copy(); self.add(F1b)
        self.play(FadeIn(step_tag("gom sáu thừa số 3", 0.3, SOFT, 22)), run_time=0.3)
        morph(self, F1b, F2, hl=["a", "b"], src={"p": "a", "f": "a", "g": "b"}, rt=1.4)
        F3 = X("{p|3^{6}} {eq|≡} {one|1} {m|(mod 7)}", 50, cols={"p": GOLD, "one": GOLD}).move_to([0, -1.9, 0])
        F2b = F2.copy(); self.add(F2b)
        self.play(FadeIn(step_tag("giản ước 6! (nguyên tố cùng nhau với 7)", -1.15, SOFT, 22)), run_time=0.3)
        morph(self, F2b, F3, hl=["f", "g"], src={"one": "g"}, rt=1.3)
        F4 = X("{a|a^{p − 1}} {eq|≡} {b|1} {m|(mod p)}", 46, cols={"a": GOLD}).move_to([0, -3.6, 0])
        self.play(FadeIn(F4), run_time=0.6)
        show_box(self, stmt_box(F4, "Định lý Fermat nhỏ"))
        self.hold(e)
        self.clear_stage()

        # ---------- Euler ----------
        e = self.beat("euler")
        self.cap("Định lý Euler: chỉ giữ số nguyên tố cùng nhau với n")
        grid = VGroup()
        for k in range(1, 15):
            ok = gcd(k, 15) == 1
            sq = Square(0.8, stroke_width=2, stroke_color=MINT if ok else DIM, fill_color=MINT if ok else "#1a2038", fill_opacity=0.25 if ok else 0.6)
            grid.add(VGroup(sq, T(str(k), 28, INK if ok else DIM)))
        grid.arrange_in_grid(rows=2, buff=0.12).move_to([0, 4.0, 0])
        self.play(LaggedStart(*[FadeIn(g) for g in grid], lag_ratio=0.05), run_time=1.0)
        for k in range(1, 15):
            if gcd(k, 15) != 1:
                self.play(grid[k - 1].animate.set_opacity(0.25), run_time=0.15)
        E1 = X("{f|φ(15)} {eq|=} {n|8} {eq2|=} {a|(3 − 1)(5 − 1)}", 42, cols={"n": GOLD}).move_to([0, 2.0, 0])
        self.play(FadeIn(E1), run_time=0.6)
        # 2 × đơn vị: hoán vị
        perm = [2 * u % 15 for u in U15]
        row1 = VGroup(*[T(str(u), 28, MINT) for u in U15]).arrange(RIGHT, buff=0.42).move_to([0, 0.7, 0])
        row2 = VGroup(*[T(str(v), 28, GOLD) for v in perm]).arrange(RIGHT, buff=0.42).move_to([0, -0.4, 0])
        self.play(FadeIn(row1), run_time=0.4)
        self.play(LaggedStart(*[TransformFromCopy(a, b) for a, b in zip(row1, row2)], lag_ratio=0.1), run_time=1.4)
        self.play(FadeIn(T("× 2 (mod 15): vẫn là 8 số đó", 24, SOFT).move_to([0, -1.1, 0])), run_time=0.4)
        E2 = X("{a|a^{φ(n)}} {eq|≡} {b|1} {m|(mod n)}", 50, cols={"a": GOLD}).move_to([0, -2.6, 0])
        self.play(FadeIn(E2), run_time=0.6)
        show_box(self, stmt_box(E2, "Định lý Euler"))
        self.play(FadeIn(step_tag("với mọi a nguyên tố cùng nhau với n", -3.8, SOFT, 24)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- khoá ----------
        e = self.beat("keys")
        self.cap("Dựng khoá RSA với số nhỏ")
        K1 = X("{p|p = 5}{c|,} {q|q = 11}", 42, cols={"p": C4, "q": C6}).move_to([0, 4.8, 0])
        self.play(FadeIn(K1), run_time=0.5)
        K2 = X("{n|n = 55}{c|,} {f|φ = 4·10 = 40}", 40, cols={"n": GOLD}).move_to([0, 3.8, 0])
        self.play(TransformFromCopy(K1, K2), run_time=0.8)
        K3 = X("{e|e = 3}{c|,} {d|ed ≡ 1 (mod 40)}", 40, cols={"e": MINT}).move_to([0, 2.8, 0])
        self.play(FadeIn(K3), run_time=0.5)
        # Euclid mở rộng
        U1 = X("{a|40} {eq|=} {b|13}{x|·}{c|3} {p|+} {one|1}", 44, cols={"one": GOLD}).move_to([0, 1.4, 0])
        self.play(FadeIn(U1), run_time=0.6)
        U2 = X("{one|1} {eq|=} {a|40} {m|−} {b|13}{x|·}{c|3}", 44, cols={"one": GOLD}).move_to([0, 0.2, 0])
        U1b = U1.copy(); self.add(U1b)
        self.play(FadeIn(step_tag("chuyển vế", 0.8, SOFT, 22)), run_time=0.3)
        morph(self, U1b, U2, hl=["one", "b"], rt=1.2)
        U3 = X("{c|3}{x|·}{b|(−13)} {eq|≡} {one|1} {m|(mod 40)}", 44, cols={"one": GOLD}).move_to([0, -1.0, 0])
        U2b = U2.copy(); self.add(U2b)
        morph(self, U2b, U3, hl=["a", "b"], rt=1.2)
        U4 = X("{d|d} {eq|=} {v|−13 + 40} {eq2|=} {z|27}", 46, cols={"z": GOLD}).move_to([0, -2.3, 0])
        self.play(FadeIn(U4), run_time=0.6)
        pub = X("{a|công khai:} {b|(55, 3)}", 36, cols={"b": MINT}).move_to([-1.9, -4.0, 0])
        sec = X("{a|bí mật:} {b|27}", 36, cols={"b": RED}).move_to([2.3, -4.0, 0])
        self.play(FadeIn(pub), FadeIn(sec), run_time=0.6)
        self.play(Create(hl_box(pub)), Create(hl_box(sec, RED)), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- mã hoá / giải mã ----------
        e = self.beat("encrypt")
        self.cap("Mã hoá m = 7, giải mã bằng bình phương liên tiếp")
        M1 = X("{c|c} {eq|=} {a|7^{3}} {md|mod 55} {eq2|=} {r|343 − 330} {eq3|=} {z|13}", 34, cols={"z": GOLD}).move_to([0, 4.9, 0])
        fitw(M1, 8.4).move_to([0, 4.9, 0])
        self.play(FadeIn(M1), run_time=0.7)
        B1 = X("{a|27} {eq|=} {b|11011₂} {eq2|=} {c|16 + 8 + 2 + 1}", 36, cols={"b": C4}).move_to([0, 3.8, 0])
        self.play(FadeIn(B1), run_time=0.6)
        bits = [1, 1, 0, 1, 1]       # 13^1, 13^2, 13^4, 13^8, 13^16 dùng? (27 = 1 + 2 + 8 + 16)
        use = [True, True, False, True, True]
        rows = VGroup()
        for i, (v, u) in enumerate(zip(SQ, use)):
            r_ = X("{a|13^{%d}} {eq|≡} {b|%d}" % (2 ** i, v), 34, cols={"b": GOLD if u else DIM}).move_to([-1.6, 2.6 - 0.75 * i, 0])
            rows.add(r_)
            if i == 0:
                self.play(FadeIn(r_), run_time=0.45)
            else:
                sqtag = T("bình phương", 18, DIM).next_to(r_, RIGHT, buff=0.3)
                self.play(TransformFromCopy(rows[i - 1]["b"], r_["b"]), FadeIn(r_["a"]), FadeIn(r_["eq"]), FadeIn(sqtag), run_time=0.6)
                self.play(FadeOut(sqtag), run_time=0.15)
        for i, u in enumerate(use):
            if u:
                self.play(Create(hl_box(rows[i]["b"])), run_time=0.25)
        M2 = X("{a|31·36·4·13} {md|mod 55} {eq|=} {z|7}", 42, cols={"z": GOLD}).move_to([0, -1.6, 0])
        self.play(*[Indicate(rows[i]["b"], color=GOLD, scale_factor=1.4) for i in (4, 3, 1, 0)], run_time=0.8)
        self.play(FadeIn(M2["a"], shift=0.3 * DOWN), FadeIn(M2["md"]), FadeIn(M2["eq"]), run_time=1.0)
        self.play(FadeIn(M2["z"]), flash(M2["z"].get_center(), GOLD), run_time=0.6)
        ok = X("{a|13^{27}} {eq|≡} {z|7} {ok|= m}", 44, cols={"z": GOLD, "ok": MINT}).move_to([0, -3.0, 0])
        self.play(FadeIn(ok), run_time=0.5)
        self.play(FadeIn(step_tag("5 phép bình phương thay vì 26 phép nhân", -4.0, SOFT, 26)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- vì sao ----------
        e = self.beat("why")
        self.cap("Biến đổi 2: tách luỹ thừa, thay một khối bằng 1")
        W1 = X("{a|m^{ed}} {eq|=} {b|m^{1 + kφ}}", 50).move_to([0, 4.6, 0])
        self.play(FadeIn(W1), run_time=0.6)
        self.play(FadeIn(step_tag("ed ≡ 1 (mod φ): ed = 1 + kφ", 3.85, SOFT, 24)), run_time=0.3)
        W2 = X("{a|m^{ed}} {eq|=} {m|m} {x|·} {b|(m^{φ})^{k}}", 50, cols={"b": GOLD}).move_to([0, 3.0, 0])
        W1b = W1.copy(); self.add(W1b)
        morph(self, W1b, W2, hl=["b"], src={"m": "b"}, rt=1.3)
        W3 = X("{a|m^{ed}} {eq|≡} {m|m} {x|·} {b|1^{k}}", 50, cols={"b": GOLD}).move_to([0, 1.4, 0])
        W2b = W2.copy(); self.add(W2b)
        self.play(FadeIn(step_tag("Euler: m^φ ≡ 1", 2.2, SOFT, 24)), run_time=0.3)
        morph(self, W2b, W3, hl=["b"], rt=1.3)
        W4 = X("{a|m^{ed}} {eq|≡} {m|m} {md|(mod n)}", 54, cols={"m": GOLD}).move_to([0, -0.4, 0])
        W3b = W3.copy(); self.add(W3b)
        morph(self, W3b, W4, hl=["x", "b"], rt=1.2)
        show_box(self, stmt_box(W4, "Định lý"))
        self.play(FadeIn(step_tag("vẫn đúng khi m chia hết cho p hoặc q (số dư Trung Hoa)", -1.9, DIM, 22)), run_time=0.4)
        # vòng tròn: m -> c -> m
        c0 = np.array([0, -4.4, 0])
        bm = VGroup(Circle(0.5, color=MINT, fill_opacity=0.15).move_to(c0 + LEFT * 2.3), T("m = 7", 24, MINT).move_to(c0 + LEFT * 2.3))
        bc = VGroup(Circle(0.5, color=GOLD, fill_opacity=0.15).move_to(c0 + RIGHT * 2.3), T("c = 13", 24, GOLD).move_to(c0 + RIGHT * 2.3))
        a1 = CurvedArrow(bm.get_top() + UP * 0.05, bc.get_top() + UP * 0.05, angle=-1.0, color=MINT)
        a2 = CurvedArrow(bc.get_bottom() + DOWN * 0.05, bm.get_bottom() + DOWN * 0.05, angle=-1.0, color=RED)
        self.play(FadeIn(bm), FadeIn(bc), run_time=0.4)
        self.play(Create(a1), FadeIn(T("^3", 22, MINT).next_to(a1, UP, buff=0.05)), run_time=0.6)
        self.play(Create(a2), FadeIn(T("^27", 22, RED).next_to(a2, DOWN, buff=0.05)), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- an toàn ----------
        e = self.beat("security")
        self.cap("Cửa sập: nhân thì dễ, tách thì khó")
        S1 = X("{a|5 × 11} {ar|→} {b|55}", 46, cols={"b": GOLD}).move_to([0, 4.6, 0])
        S2 = X("{b|55} {ar|→} {a|5 × 11 ?}", 46, cols={"b": GOLD}).move_to([0, 3.4, 0])
        self.play(FadeIn(S1), FadeIn(T("dễ", 26, MINT).next_to(S1, RIGHT, buff=0.4)), run_time=0.5)
        self.play(FadeIn(S2), FadeIn(T("khó?", 26, RED).next_to(S2, RIGHT, buff=0.4)), run_time=0.5)
        rng = np.random.default_rng(55)
        big = "".join(str(d_) for d_ in rng.integers(0, 10, 180))
        lines = VGroup(*[T(big[i:i + 36], 22, DIM) for i in range(0, 180, 36)]).arrange(DOWN, buff=0.08).move_to([0, 0.8, 0])
        self.play(LaggedStart(*[FadeIn(l) for l in lines], lag_ratio=0.15), run_time=1.2)
        self.play(FadeIn(T("n có ~600 chữ số", 28, SOFT).move_to([0, -0.9, 0])), run_time=0.4)
        S3 = X("{a|biết n, e} {ar|→} {b|cần φ(n)} {ar2|→} {c|cần p, q}", 34, cols={"c": RED}).move_to([0, -2.2, 0])
        fitw(S3, 8.4).move_to([0, -2.2, 0])
        self.play(FadeIn(S3), run_time=0.6)
        S4 = X("{a|phân tích số lớn:} {b|chưa có thuật toán nhanh}", 32, cols={"b": GOLD}).move_to([0, -3.6, 0])
        fitw(S4, 8.0).move_to([0, -3.6, 0])
        self.play(FadeIn(S4), run_time=0.5)
        show_box(self, stmt_box(S4, "Giả định độ khó"))
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rows = [("× a hoán vị các số dư ⇒ a^φ(n) ≡ 1", GOLD), ("ed ≡ 1 (mod φ), d tìm bằng Euclid", SOFT),
                ("m^(ed) = m·(m^φ)^k ≡ m", MINT), ("luỹ thừa nhanh: bình phương liên tiếp", C4), ("an toàn: phân tích n rất khó", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.6) for s, c in rows]).arrange(DOWN, buff=0.65).move_to([0, 1.8, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[0], "Định lý Euler"), 0.5)
        show_box(self, stmt_box(grp[2], "RSA"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("p = 3, q = 11, e = 3", 38, GOLD, y=-3.6), para("d = ?", 34, INK, y=-4.6))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
