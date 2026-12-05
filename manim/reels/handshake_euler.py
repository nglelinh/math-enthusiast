"""Reel handshake-euler (chương 3, bài 03_06 Lý thuyết đồ thị).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching handshake_euler.py HandshakeEuler
Các phép biến đổi: đếm hai lần (mỗi cạnh = 2 nửa) -> ∑deg = 2E; số đỉnh bậc lẻ chẵn; 7 người × 3 = 21 lẻ;
V − E + F = 2: xoá cạnh trên chu trình (E−1, F−1), xoá lá (V−1, E−1); 3F ≤ 2E -> 3(2 − V + E) ≤ 2E -> E ≤ 3V − 6;
K₅: 10 > 9; K₃,₃: 4F ≤ 2E -> E ≤ 2V − 4 = 8 < 9; khối đa diện đều.
Lời dẫn và mốc giây: vo_scripts_handshake_euler.py.
"""
import itertools
from me_kit import *
from vo_scripts_handshake_euler import BEATS

# ---- đồ thị bắt tay: lăng trụ tam giác + 1 cạnh ----
HC = np.array([0, 2.3, 0])
HP = [HC + 2.2 * np.array([np.cos(t), np.sin(t), 0]) for t in np.pi / 2 + 2 * np.pi * np.arange(6) / 6]
HE = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 4), (2, 5), (3, 4), (4, 5), (3, 5), (0, 4)]
DEG = [sum(v in e for e in HE) for v in range(6)]
assert sum(DEG) == 2 * len(HE) == 20 and sum(d % 2 for d in DEG) % 2 == 0
assert (7 * 3) % 2 == 1

# ---- đồ thị phẳng cho Euler ----
EP = {0: (-2.0, 0.4), 1: (2.0, 0.4), 2: (2.0, 3.2), 3: (-2.0, 3.2), 4: (0.0, 4.7), 5: (0.0, 1.8)}
EE = [(0, 1), (1, 2), (2, 3), (3, 0), (3, 4), (2, 4), (0, 5), (1, 5), (2, 5), (3, 5)]
FACES = {"b": (0, 1, 5), "r": (1, 2, 5), "t": (2, 3, 5), "l": (3, 0, 5), "roof": (3, 2, 4)}
assert 6 - 10 + (len(FACES) + 1) == 2
CYC = [((0, 1), ["b"], None), ((1, 2), ["r"], None), ((2, 3), ["t"], "roof"), ((3, 0), ["l"], None), ((2, 4), ["roof", "t"], None)]
LEAVES = [(4, (3, 4)), (0, (0, 5)), (1, (1, 5)), (2, (2, 5)), (3, (3, 5))]
v_, e_, f_ = 6, 10, 6
for _ in CYC:
    e_ -= 1; f_ -= 1
    assert v_ - e_ + f_ == 2
for _ in LEAVES:
    v_ -= 1; e_ -= 1
    assert v_ - e_ + f_ == 2
assert (v_, e_, f_) == (1, 0, 1)
# K5, K3,3
assert 10 > 3 * 5 - 6 and 9 > 2 * 6 - 4
SOLIDS = [("tứ diện", 4, 6, 4), ("lập phương", 8, 12, 6), ("bát diện", 6, 12, 8), ("thập nhị diện", 20, 30, 12), ("nhị thập diện", 12, 30, 20)]
assert all(v - e + f == 2 for _, v, e, f in SOLIDS)
assert 3 * 10 - 6 == 24

EQ1, EQ2, EQ3, EQ4 = -1.6, -2.8, -4.0, -5.2


def EPt(i):
    x, y = EP[i]
    return np.array([x, y, 0])


def stmt_box(m, label="Định lý", color=GOLD):
    r = SurroundingRectangle(m, color=color, buff=0.34, corner_radius=0.12, stroke_width=3)
    r.set_fill(color, opacity=0.07)
    g = SurroundingRectangle(m, color=color, buff=0.40, corner_radius=0.14, stroke_width=11).set_stroke(opacity=0.2)
    tag = T(label, 22, BLACK, weight=BOLD)
    bg = RoundedRectangle(width=tag.width + 0.3, height=0.42, corner_radius=0.1, stroke_width=0, fill_color=color, fill_opacity=1)
    bg.move_to(r.get_corner(UL) + np.array([bg.width / 2 + 0.2, 0.1, 0]))
    tag.move_to(bg)
    return VGroup(g, r, bg, tag)


def show_box(scene, sb, rt=0.7):
    scene.play(Create(sb[0]), Create(sb[1]), FadeIn(sb[2]), FadeIn(sb[3]), run_time=rt)


def vef(v, e, f, size=46):
    return X("{v|%d} {m|−} {e|%d} {p|+} {f|%d} {eq|=} {z|2}" % (v, e, f), size, cols={"v": C2, "e": C4, "f": C6, "z": GOLD})


class HandshakeEuler(BeatScene):
    TITLE = "Bắt tay và công thức Euler"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Tổng số cái bắt tay của mọi người = ?")
        dots = VGroup(*[Circle(0.3, stroke_color=spectral_n(i, 6), stroke_width=3, fill_color="#0b1020", fill_opacity=1).move_to(HP[i]) for i in range(6)])
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.15), run_time=1.2)
        edges = VGroup(*[Line(HP[a], HP[b], buff=0.3, stroke_width=3, color=SOFT) for a, b in HE])
        for l in edges:
            self.play(Create(l), flash(l.get_center(), SOFT, r_max=0.4), run_time=0.45)
        self.bring_to_front(dots)
        defn = para("bậc của đỉnh = số cạnh chạm vào nó", 28, SOFT, y=EQ2)
        self.play(FadeIn(defn), run_time=0.5)
        q = X("{a|deg(1) + deg(2) + … + deg(6)} {eq|=} {q|?}", 38, cols={"q": RED}).move_to([0, EQ3, 0])
        self.play(FadeIn(fitw(q, 8.4)), run_time=0.6)
        self.hold(e)
        self.play(FadeOut(defn), FadeOut(q), run_time=0.4)

        # ---------- đếm hai lần ----------
        e = self.beat("count")
        self.cap("Cắt mỗi cạnh làm đôi, gửi mỗi nửa về đỉnh của nó")
        cnt = [0] * 6
        labs = [T("0", 26, GOLD).move_to(HP[i]) for i in range(6)]
        self.play(*[FadeIn(l) for l in labs], run_time=0.4)
        tot = X("{a|tổng bậc} {eq|=} {n|0}", 40, cols={"n": GOLD}).move_to([0, EQ2, 0])
        self.play(FadeIn(tot), run_time=0.4)
        for k, ((a, b), l) in enumerate(zip(HE, edges)):
            m = l.get_center()
            da = glow_dot(m, GOLD, radius=0.05, halo=0.25)
            db = glow_dot(m, GOLD, radius=0.05, halo=0.25)
            cnt[a] += 1; cnt[b] += 1
            na = T(str(cnt[a]), 26, GOLD).move_to(HP[a])
            nb = T(str(cnt[b]), 26, GOLD).move_to(HP[b])
            nt = X("{a|tổng bậc} {eq|=} {n|%d}" % (2 * (k + 1)), 40, cols={"n": GOLD}).move_to([0, EQ2, 0])
            rt = 0.9 if k < 3 else 0.5
            self.play(MoveAlongPath(da, Line(m, HP[a]), remover=True), MoveAlongPath(db, Line(m, HP[b]), remover=True),
                      l.animate.set_stroke(DIM, 2), run_time=rt)
            self.play(ReplacementTransform(labs[a], na), ReplacementTransform(labs[b], nb), ReplacementTransform(tot["n"], nt["n"]), run_time=0.3)
            self.remove(tot); self.add(nt)
            labs[a], labs[b], tot = na, nb, nt
        assert cnt == DEG
        S1 = X("{d|3 + 4 + 3 + 3 + 4 + 3} {eq|=} {s|20} {eq2|=} {two|2} {x|×} {e|10}", 38, cols={"s": GOLD, "e": C4}).move_to([0, EQ3, 0])
        fitw(S1, 8.4).move_to([0, EQ3, 0])
        self.play(FadeIn(S1), run_time=0.6)
        tg = step_tag("mỗi cạnh góp đúng 2 vào tổng", EQ4)
        self.play(FadeIn(tg), Create(hl_box(S1["two"])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- bổ đề ----------
        e = self.beat("lemma")
        self.cap("Bổ đề bắt tay")
        L1 = X("{s|∑ deg(v)} {eq|=} {two|2}{e|E}", 54, cols={"two": GOLD, "e": C4})
        blk = VGroup(L1).move_to([0, 3.6, 0])
        sb = stmt_box(blk, "Bổ đề")
        self.play(FadeIn(L1), run_time=0.6)
        show_box(self, sb)
        A = X("{ev|∑ bậc chẵn} {p|+} {od|∑ bậc lẻ} {eq|=} {z|số chẵn}", 34, cols={"ev": SOFT, "od": RED, "z": GOLD}).move_to([0, 1.2, 0])
        fitw(A, 8.4).move_to([0, 1.2, 0])
        self.play(FadeIn(A), run_time=0.6)
        B = X("{od|∑ bậc lẻ} {eq|=} {z|số chẵn} {m|−} {ev|số chẵn}", 34, cols={"ev": SOFT, "od": RED, "z": GOLD}).move_to([0, 0.0, 0])
        fitw(B, 8.4).move_to([0, 0.0, 0])
        A2 = A.copy()
        self.add(A2)
        morph(self, A2, B, hl=["ev"], rt=1.4)
        tg = step_tag("tổng của m số lẻ chẵn ⇔ m chẵn", -1.1)
        self.play(FadeIn(tg), run_time=0.4)
        # minh hoạ: lẻ + lẻ = chẵn
        row = VGroup(X("{a|3 + 5} {eq|=} {b|8} {n|(2 số lẻ: chẵn)}", 30, cols={"a": RED, "b": GOLD, "n": DIM}),
                     X("{a|3 + 5 + 7} {eq|=} {b|15} {n|(3 số lẻ: lẻ)}", 30, cols={"a": RED, "b": RED, "n": DIM})).arrange(DOWN, buff=0.3).move_to([0, -2.4, 0])
        self.play(LaggedStart(*[FadeIn(m) for m in row], lag_ratio=0.1), run_time=1.2)
        C = X("{a|số đỉnh bậc lẻ} {is|là} {z|số chẵn}", 40, cols={"z": GOLD}).move_to([0, -4.0, 0])
        self.play(FadeIn(C), run_time=0.5)
        show_box(self, stmt_box(C, "Hệ quả"))
        self.hold(e)
        self.clear_stage()

        # ---------- 7 người ----------
        e = self.beat("seven")
        self.cap("7 người, mỗi người bắt tay đúng 3 người?")
        c7 = np.array([0, 2.6, 0])
        p7 = [c7 + 2.0 * np.array([np.cos(t), np.sin(t), 0]) for t in np.pi / 2 + 2 * np.pi * np.arange(7) / 7]
        d7 = VGroup(*[Circle(0.26, stroke_color=spectral_n(i, 7), stroke_width=3, fill_color="#0b1020", fill_opacity=1).move_to(p7[i]) for i in range(7)])
        self.play(FadeIn(d7), run_time=0.5)
        tries = [(0, 1), (0, 3), (0, 5), (1, 2), (1, 4), (2, 3), (2, 6), (3, 4), (4, 5), (5, 6)]
        tl = VGroup()
        for a, b in tries:
            l = Line(p7[a], p7[b], buff=0.26, stroke_width=3, color=SOFT)
            tl.add(l)
            self.play(Create(l), run_time=0.25)
        dg = [sum(v in t for t in tries) for v in range(7)]
        bad = [i for i in range(7) if dg[i] != 3]
        self.bring_to_front(d7)
        self.play(*[Indicate(d7[i], color=RED, scale_factor=1.4) for i in bad], run_time=0.8)
        self.play(FadeIn(T("còn thiếu!", 26, RED).move_to(c7)), run_time=0.4)
        M1 = X("{s|∑ deg} {eq|=} {a|7} {x|×} {b|3} {eq2|=} {r|21}", 46, cols={"r": RED}).move_to([0, EQ2, 0])
        self.play(FadeIn(M1), run_time=0.6)
        self.play(Create(hl_box(M1["r"], RED)), run_time=0.4)
        M2 = X("{s|∑ deg} {eq|=} {two|2}{e|E} {is|là số chẵn}", 40, cols={"two": GOLD}).move_to([0, EQ3, 0])
        self.play(FadeIn(M2), run_time=0.5)
        M3 = X("{r|21 lẻ} {ne|≠} {z|số chẵn} {ar|⇒} {k|không thể}", 40, cols={"r": RED, "k": RED}).move_to([0, EQ4, 0])
        fitw(M3, 8.4).move_to([0, EQ4, 0])
        self.play(FadeIn(M3), flash(M3["k"].get_center(), RED), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- Euler ----------
        e = self.beat("euler")
        self.cap("Đồ thị phẳng: đỉnh V, cạnh E, miền F")
        fpoly = {}
        for i, (k, vs) in enumerate(FACES.items()):
            fpoly[k] = Polygon(*[EPt(v) for v in vs], stroke_width=0, fill_color=spectral(i / 5), fill_opacity=0.32)
        eln = {}
        for a, b in EE:
            eln[(a, b)] = Line(EPt(a), EPt(b), stroke_width=4, color=INK)
        vd = {i: glow_dot(EPt(i), C2, radius=0.09, halo=0.3) for i in EP}
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in vd.values()], lag_ratio=0.1), run_time=0.8)
        self.play(LaggedStart(*[Create(l) for l in eln.values()], lag_ratio=0.1), run_time=1.6)
        self.bring_to_front(*vd.values())
        self.play(LaggedStart(*[FadeIn(p) for p in fpoly.values()], lag_ratio=0.2), run_time=1.2)
        outer = T("miền ngoài", 24, C6).move_to([3.2, -0.3, 0])
        self.play(FadeIn(outer), run_time=0.4)
        hdr = X("{v|V} {m|−} {e|E} {p|+} {f|F} {eq|=} {z|2}", 46, cols={"v": C2, "e": C4, "f": C6, "z": GOLD}).move_to([0, EQ1 - 0.2, 0])
        cur = vef(6, 10, 6).move_to([0, EQ2 - 0.2, 0])
        self.play(FadeIn(hdr), run_time=0.5)
        self.play(FadeIn(cur), run_time=0.6)
        blk = VGroup(hdr)
        sbe = stmt_box(hdr, "Định lý Euler")
        show_box(self, sbe)
        note = step_tag("mọi đồ thị phẳng liên thông", EQ3 - 0.4)
        self.play(FadeIn(note), run_time=0.4)
        self.hold(e)
        self.play(FadeOut(note), FadeOut(outer), run_time=0.4)

        # ---------- xoá cạnh trên chu trình ----------
        e = self.beat("cycle")
        self.cap("Bước 1: xoá cạnh trên chu trình, hai miền nhập một")
        v, ee, f = 6, 10, 6
        tg = step_tag("E − 1, F − 1: hiệu không đổi", EQ3 - 0.4, MINT, 26)
        self.play(FadeIn(tg), run_time=0.4)
        for (a, b), gone, merge_into in CYC:
            l = eln.pop((a, b))
            self.play(l.animate.set_color(RED).set_stroke(width=7), run_time=0.35)
            anims = [FadeOut(l)]
            if merge_into is None:
                anims += [FadeOut(fpoly.pop(g)) for g in gone]
            else:
                for g in gone:
                    anims.append(fpoly[g].animate.set_fill(fpoly[merge_into].get_fill_color(), opacity=0.32))
            ee -= 1; f -= 1
            nw = vef(v, ee, f).move_to(cur)
            self.play(*anims, flash(l.get_center(), RED, r_max=0.6), run_time=0.6)
            morph(self, cur, nw, hl=["e", "f"], rt=0.8, pre=0.4)
            cur = nw
            self.wait(0.3)
        self.hold(e)

        # ---------- xoá lá ----------
        e = self.beat("tree")
        self.cap("Bước 2: cây, xoá từng lá")
        self.play(FadeOut(tg), run_time=0.3)
        tg = step_tag("V − 1, E − 1: hiệu không đổi", EQ3 - 0.4, MINT, 26)
        self.play(FadeIn(tg), run_time=0.4)
        for leaf, ed in LEAVES:
            l = eln.pop(ed)
            self.play(Indicate(vd[leaf], color=RED, scale_factor=1.5), l.animate.set_color(RED), run_time=0.4)
            v -= 1; ee -= 1
            nw = vef(v, ee, f).move_to(cur)
            self.play(FadeOut(l), FadeOut(vd.pop(leaf), scale=0.3), run_time=0.5)
            morph(self, cur, nw, hl=["v", "e"], rt=0.8, pre=0.4)
            cur = nw
            self.wait(0.2)
        self.play(flash(EPt(5), GOLD, r_max=1.0), Indicate(cur, color=GOLD), run_time=1.0)
        fin = step_tag("mọi bước giữ nguyên giá trị ⇒ ban đầu cũng bằng 2", EQ4 - 0.3, GOLD, 26)
        self.play(FadeIn(fin), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- E ≤ 3V − 6 ----------
        e = self.beat("bound")
        self.cap("Giới hạn số cạnh: biến đổi từng bước")
        # minh hoạ: mỗi miền ≥ 3 cạnh, mỗi cạnh giáp 2 miền
        tri = Polygon([-1.2, 3.3, 0], [1.2, 3.3, 0], [0, 5.0, 0], stroke_color=INK, stroke_width=3, fill_color=C5, fill_opacity=0.3)
        self.play(Create(tri), run_time=0.6)
        for s in [Line([-1.2, 3.3, 0], [1.2, 3.3, 0]), Line([1.2, 3.3, 0], [0, 5.0, 0]), Line([0, 5.0, 0], [-1.2, 3.3, 0])]:
            self.play(ShowPassingFlash(s.copy().set_stroke(GOLD, 8), time_width=0.6), run_time=0.4)
        lab = T("miền ≥ 3 cạnh, cạnh giáp 2 miền", 24, SOFT).move_to([0, 2.75, 0])
        self.play(FadeIn(lab), run_time=0.4)
        R1 = X("{t|3}{f|F} {le|≤} {two|2}{e|E}", 46, cols={"f": C6, "e": C4}).move_to([0, 1.9, 0])
        self.play(FadeIn(R1), run_time=0.6)
        R1b = X("{t|3}{f|F} {le|≤} {two|2}{e|E}", 46, cols={"f": C6, "e": C4}).move_to([0, 1.9, 0])
        R2 = X("{t|3}{lp|(}{f|2 − V + E}{rp|)} {le|≤} {two|2}{e|E}", 46, cols={"f": C6, "e": C4}).move_to([0, 0.5, 0])
        self.add(R1b)
        self.play(FadeIn(step_tag("thay F = 2 − V + E (Euler)", 1.2, SOFT, 22)), run_time=0.3)
        morph(self, R1b, R2, hl=["f"], rt=1.2)
        R3 = X("{f|6 − 3V + 3E} {le|≤} {two|2}{e|E}", 46, cols={"f": C6, "e": C4}).move_to([0, -0.9, 0])
        R2b = R2.copy()
        self.add(R2b)
        self.play(FadeIn(step_tag("khai triển", -0.2, SOFT, 22)), run_time=0.3)
        morph(self, R2b, R3, hl=["t", "f"], src={"f": "f"}, rt=1.2)
        R4 = X("{e|E} {le|≤} {r|3V − 6}", 56, cols={"r": GOLD, "e": C4}).move_to([0, -2.9, 0])
        R3b = R3.copy()
        self.add(R3b)
        self.play(FadeIn(step_tag("chuyển vế: 3E − 2E ≤ 3V − 6", -1.6, SOFT, 22)), run_time=0.3)
        morph(self, R3b, R4, hl=["f", "e"], src={"r": "f"}, rt=1.4)
        show_box(self, stmt_box(R4, "Hệ quả"))
        self.play(FadeIn(step_tag("đồ thị phẳng đơn, V ≥ 3", -4.3, DIM, 22)), run_time=0.3)
        self.hold(e)
        self.clear_stage()

        # ---------- K5 ----------
        e = self.beat("k5")
        self.cap("K₅ không phẳng")
        c5 = np.array([0, 2.6, 0])
        p5 = [c5 + 2.1 * np.array([np.cos(t), np.sin(t), 0]) for t in np.pi / 2 + 2 * np.pi * np.arange(5) / 5]
        d5 = VGroup(*[glow_dot(p, spectral_n(i, 5), radius=0.09, halo=0.3) for i, p in enumerate(p5)])
        self.play(FadeIn(d5), run_time=0.4)
        k5e = VGroup(*[Line(p5[a], p5[b], stroke_width=3, color=SOFT) for a, b in itertools.combinations(range(5), 2)])
        self.play(LaggedStart(*[Create(l) for l in k5e], lag_ratio=0.15), run_time=2.0)
        cross = [Line(p5[0], p5[2]).get_center()]
        for a, b, c, d in [(0, 2, 1, 3), (1, 3, 2, 4), (2, 4, 3, 0), (3, 0, 4, 1), (4, 1, 0, 2)]:
            P1, P2, P3, P4 = p5[a], p5[b], p5[c], p5[d]
            A_ = np.array([[P2[0] - P1[0], P3[0] - P4[0]], [P2[1] - P1[1], P3[1] - P4[1]]])
            st = np.linalg.solve(A_, np.array([P3[0] - P1[0], P3[1] - P1[1]]))
            pt = P1 + st[0] * (P2 - P1)
            self.play(flash(pt, RED, r_max=0.4), run_time=0.35)
        K1 = X("{v|V = 5}{c|,} {e|E = 10}", 44, cols={"e": C4}).move_to([0, EQ1, 0])
        K2 = X("{a|3V − 6} {eq|=} {b|3·5 − 6} {eq2|=} {n|9}", 44, cols={"n": GOLD}).move_to([0, EQ2, 0])
        K3 = X("{e|10} {gt|>} {n|9} {ar|⇒} {k|không phẳng}", 46, cols={"e": RED, "k": RED, "n": GOLD}).move_to([0, EQ3 - 0.2, 0])
        self.play(FadeIn(K1), run_time=0.5)
        self.play(FadeIn(K2), run_time=0.6)
        self.play(TransformFromCopy(K1["e"], K3["e"]), TransformFromCopy(K2["n"], K3["n"]), FadeIn(K3["gt"]), FadeIn(K3["ar"]), FadeIn(K3["k"]), run_time=1.0)
        show_box(self, stmt_box(K3, "Hệ quả", RED))
        self.hold(e)
        self.clear_stage()

        # ---------- K3,3 ----------
        e = self.beat("k33")
        self.cap("Ba nhà, ba nguồn: K₃,₃")
        top = [np.array([x, 4.4, 0]) for x in (-2.4, 0, 2.4)]
        bot = [np.array([x, 1.2, 0]) for x in (-2.4, 0, 2.4)]
        houses = VGroup(*[Square(0.5, stroke_color=INK, fill_color=C5, fill_opacity=0.4).move_to(p) for p in top])
        utils = VGroup(*[Circle(0.28, stroke_color=c, fill_color=c, fill_opacity=0.45).move_to(p) for p, c in zip(bot, [C1, C4, C6])])
        ul = VGroup(*[T(s, 20, INK).next_to(p, DOWN, buff=0.35) for s, p in zip(["điện", "nước", "ga"], bot)])
        self.play(FadeIn(houses), FadeIn(utils), FadeIn(ul), run_time=0.6)
        k33 = VGroup(*[Line(a, b, buff=0.3, stroke_width=3, color=[C1, C4, C6][j]) for a in top for j, b in enumerate(bot)])
        self.play(LaggedStart(*[Create(l) for l in k33], lag_ratio=0.2), run_time=2.2)
        J1 = X("{t|4}{f|F} {le|≤} {two|2}{e|E}", 44, cols={"f": C6, "e": C4}).move_to([0, 0.1, 0])
        self.play(FadeIn(J1), FadeIn(step_tag("không có tam giác ⇒ mỗi miền ≥ 4 cạnh", -0.6, SOFT, 22)), run_time=0.6)
        J2 = X("{e|E} {le|≤} {r|2V − 4} {eq|=} {n|8}", 48, cols={"r": GOLD, "n": GOLD, "e": C4}).move_to([0, -1.6, 0])
        J1b = J1.copy()
        self.add(J1b)
        self.play(FadeIn(step_tag("thay F = 2 − V + E, chuyển vế", -2.3, SOFT, 22)), run_time=0.3)
        morph(self, J1b, J2, hl=["t", "f"], src={"r": "f", "n": "t"}, rt=1.4)
        J3 = X("{e|9} {gt|>} {n|8} {ar|⇒} {k|không phẳng}", 46, cols={"e": RED, "k": RED, "n": GOLD}).move_to([0, -3.4, 0])
        self.play(FadeIn(J3), run_time=0.6)
        show_box(self, stmt_box(J3, "Hệ quả", RED))
        self.hold(e)
        self.clear_stage()

        # ---------- khối đa diện ----------
        e = self.beat("solids")
        self.cap("Khối đa diện lồi: V − E + F = 2")
        cube_o = [np.array(p) for p in [(-1.3, 1.6, 0), (1.3, 1.6, 0), (1.3, 4.2, 0), (-1.3, 4.2, 0)]]
        cube_i = [p * 0.45 + np.array([0, 2.9 * 0.55, 0]) for p in cube_o]
        ce = VGroup(*[Line(cube_o[i], cube_o[(i + 1) % 4]) for i in range(4)], *[Line(cube_i[i], cube_i[(i + 1) % 4]) for i in range(4)],
                    *[Line(cube_o[i], cube_i[i]) for i in range(4)]).set_stroke(C4, 3)
        self.play(Create(ce), run_time=1.2)
        self.play(FadeIn(T("lập phương phẳng hoá", 22, DIM).move_to([0, 0.9, 0])), run_time=0.3)
        hdr = VGroup(*[T(s, 24, c) for s, c in [("khối", INK), ("V", C2), ("E", C4), ("F", C6), ("V − E + F", GOLD)]])
        xs = [-2.6, -0.6, 0.4, 1.4, 2.9]
        for m, x in zip(hdr, xs):
            m.move_to([x, -0.2, 0])
        self.play(FadeIn(hdr), run_time=0.4)
        for i, (nm, V_, E_, F_) in enumerate(SOLIDS):
            y = -0.9 - 0.75 * i
            row = VGroup(*[T(str(s), 26, c).move_to([x, y, 0]) for s, c, x in zip([nm, V_, E_, F_, V_ - E_ + F_], [INK, C2, C4, C6, GOLD], xs)])
            self.play(FadeIn(row, shift=0.2 * UP), run_time=0.5)
            self.play(flash(row[4].get_center(), GOLD, r_max=0.4), run_time=0.35)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rows = [("∑ deg(v) = 2E  (đếm hai lần)", GOLD), ("số đỉnh bậc lẻ là số chẵn", SOFT),
                ("V − E + F = 2  (xoá cạnh, xoá lá)", GOLD), ("E ≤ 3V − 6  (3F ≤ 2E)", MINT), ("K₅, K₃,₃ không phẳng", RED)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.6) for s, c in rows]).arrange(DOWN, buff=0.65).move_to([0, 1.8, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[0], "Bổ đề"), 0.5)
        show_box(self, stmt_box(grp[2], "Định lý"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("đồ thị phẳng đơn, 10 đỉnh: tối đa mấy cạnh?", 30, GOLD, y=-3.6), para("mọi đỉnh bậc ≥ 6 có được không?", 28, INK, y=-4.6))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
