"""Reel five-color-kempe (chương 1, bài 01_09 Định lý bốn màu).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching five_color_kempe.py FiveColorKempe
Các phép biến đổi: ∑deg = 2E ≤ 2(3V − 6) = 6V − 12 -> deg trung bình < 6 -> có đỉnh bậc ≤ 5; quy nạp: bỏ v, tô, đặt lại;
chuỗi Kempe 1–3: không chạm n₃ -> đảo 1↔3; chạm n₃ -> vòng v–chuỗi tách n₂ khỏi n₄ -> đảo 2↔4 trên chuỗi của n₂.
Lời dẫn và mốc giây: vo_scripts_five_color_kempe.py.
"""
from me_kit import *
from vo_scripts_five_color_kempe import BEATS

COL = {1: "#ff6b6b", 2: "#f5c542", 3: "#8dffbd", 4: "#6fb8ff", 5: "#c792ff"}
GC = np.array([0, 2.4, 0])


def polar(deg, r):
    t = np.radians(deg)
    return GC + r * np.array([np.cos(t), np.sin(t), 0])


NB_ANG = {1: 162, 2: 90, 3: 18, 4: -54, 5: -126}
BASE_POS = {"n%d" % i: polar(a, 1.6) for i, a in NB_ANG.items()}
BASE_COL = {"n%d" % i: i for i in range(1, 6)}
BASE_E = [("n1", "n2"), ("n2", "n3"), ("n3", "n4"), ("n4", "n5"), ("n5", "n1")]
# trường hợp A: chuỗi 1–3 của n1 = {n1, a, b}, không chạm n3
A_POS = dict(BASE_POS, a=polar(-160, 2.75), b=polar(-100, 2.9))
A_COL = dict(BASE_COL, a=3, b=1)
A_E = BASE_E + [("n1", "a"), ("n5", "a"), ("a", "b"), ("b", "n4")]
# trường hợp B: chuỗi n1–c–d–n3 (màu 1,3,1,3), e (màu 4) kề n2 bên trong vòng
B_POS = dict(BASE_POS, c=polar(145, 2.9), d=polar(35, 2.9), e=polar(90, 2.35))
B_COL = dict(BASE_COL, c=3, d=1, e=4)
B_E = BASE_E + [("n1", "c"), ("c", "d"), ("d", "n3"), ("n2", "e"), ("e", "c"), ("e", "d")]


def proper(col, E):
    return all(col[a] != col[b] for a, b in E)


def comp(col, E, start, pair):
    seen, st = {start}, [start]
    adj = {}
    for a, b in E:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    while st:
        x = st.pop()
        for y in adj.get(x, []):
            if y not in seen and col[y] in pair:
                seen.add(y)
                st.append(y)
    return seen


def swap(col, S, pair):
    p, q = pair
    return {k: (q if (k in S and c == p) else p if (k in S and c == q) else c) for k, c in col.items()}


assert proper(A_COL, A_E) and proper(B_COL, B_E)
SA = comp(A_COL, A_E, "n1", (1, 3))
assert SA == {"n1", "a", "b"} and "n3" not in SA
A2 = swap(A_COL, SA, (1, 3))
assert proper(A2, A_E) and 1 not in [A2["n%d" % i] for i in range(1, 6)]
SB = comp(B_COL, B_E, "n1", (1, 3))
assert "n3" in SB
SB2 = comp(B_COL, B_E, "n2", (2, 4))
assert SB2 == {"n2", "e"} and "n4" not in SB2
B2 = swap(B_COL, SB2, (2, 4))
assert proper(B2, B_E) and 2 not in [B2["n%d" % i] for i in range(1, 6)]
# bậc trung bình < 6; khối 20 mặt: 12 đỉnh bậc 5, 30 cạnh = 3·12 − 6
assert 12 * 5 == 2 * 30 and 30 == 3 * 12 - 6

EQ1, EQ2, EQ3, EQ4 = -1.4, -2.7, -4.0, -5.3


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


class FiveColorKempe(BeatScene):
    TITLE = "Định lý năm màu và chuỗi Kempe"
    VO = {n: s for _, n, s in BEATS}

    def node(self, p, c, r=0.27, label=None):
        circ = Circle(r, stroke_color=WHITE, stroke_width=2, fill_color=COL[c] if c else "#0b1020", fill_opacity=0.9 if c else 1).move_to(p)
        g = VGroup(circ)
        if label is not None:
            g.add(T(label, 20, BLACK if c else INK).move_to(p))
        return g

    def build(self, POS, COLS, E, with_v=True, v_col=None):
        nodes = {k: self.node(POS[k], COLS[k], label=str(COLS[k])) for k in POS}
        edges = {(a, b): Line(POS[a], POS[b], stroke_width=3, color=DIM) for a, b in E}
        vn = self.node(GC, v_col, r=0.32, label="v") if with_v else None
        spokes = {i: Line(GC, POS["n%d" % i], stroke_width=3, color=SOFT) for i in range(1, 6)} if with_v else {}
        return nodes, edges, vn, spokes

    def show_graph(self, nodes, edges, vn, spokes, rt=1.2):
        self.play(*[Create(l) for l in edges.values()], *[Create(l) for l in spokes.values()], run_time=rt * 0.5)
        self.play(*[GrowFromCenter(n) for n in nodes.values()], *([GrowFromCenter(vn)] if vn else []), run_time=rt * 0.5)

    def recolor(self, nodes, k, c):
        n = nodes[k]
        new = self.node(n[0].get_center(), c, label=str(c))
        return Transform(n, new)

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Bản đồ → đồ thị phẳng")
        regions = [
            Polygon([-3.6, 5.0, 0], [-0.6, 5.0, 0], [-0.9, 3.2, 0], [-3.6, 3.0, 0]),
            Polygon([-0.6, 5.0, 0], [3.6, 5.0, 0], [3.6, 3.6, 0], [0.8, 3.0, 0], [-0.9, 3.2, 0]),
            Polygon([-3.6, 3.0, 0], [-0.9, 3.2, 0], [0.8, 3.0, 0], [0.4, 1.0, 0], [-3.6, 0.6, 0]),
            Polygon([0.8, 3.0, 0], [3.6, 3.6, 0], [3.6, 0.4, 0], [0.4, 1.0, 0]),
            Polygon([-3.6, 0.6, 0], [0.4, 1.0, 0], [3.6, 0.4, 0], [3.6, -0.4, 0], [-3.6, -0.4, 0]),
        ]
        mc = [1, 2, 3, 4, 2]
        for rg, c in zip(regions, mc):
            rg.set_stroke(WHITE, 2).set_fill(COL[c], 0.45)
        self.play(LaggedStart(*[DrawBorderThenFill(r) for r in regions], lag_ratio=0.2), run_time=2.0)
        cents = [r.get_center_of_mass() for r in regions]
        adj = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (2, 4), (3, 4)]
        dd = VGroup(*[glow_dot(c, WHITE, radius=0.08, halo=0.25) for c in cents])
        de = VGroup(*[Line(cents[a], cents[b], stroke_width=3, color=WHITE) for a, b in adj])
        self.play(FadeIn(dd), run_time=0.5)
        self.play(LaggedStart(*[Create(l) for l in de], lag_ratio=0.15), run_time=1.4)
        self.play(*[r.animate.set_fill(opacity=0.15) for r in regions], run_time=0.6)
        H = X("{a|4 màu: cần máy tính} {s|·} {b|5 màu: một trang}", 32, cols={"a": DIM, "b": GOLD}).move_to([0, EQ1, 0])
        fitw(H, 8.4).move_to([0, EQ1, 0])
        self.play(FadeIn(H), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- bậc ----------
        e = self.beat("degree")
        self.cap("Bước 1: luôn có đỉnh bậc ≤ 5")
        D1 = X("{s|∑ deg} {eq|=} {e|2E}", 50, cols={"e": C4}).move_to([0, 4.6, 0])
        self.play(FadeIn(D1), run_time=0.6)
        D2 = X("{s|∑ deg} {eq|=} {e|2E} {le|≤} {r|2(3V − 6)}", 50, cols={"e": C4, "r": GOLD}).move_to([0, 3.2, 0])
        D1b = D1.copy(); self.add(D1b)
        self.play(FadeIn(step_tag("phẳng: E ≤ 3V − 6", 3.95, SOFT, 24)), run_time=0.3)
        morph(self, D1b, D2, hl=["e"], src={"r": "e"}, rt=1.2)
        D3 = X("{s|∑ deg} {le|≤} {r|6V − 12}", 50, cols={"r": GOLD}).move_to([0, 1.8, 0])
        D2b = D2.copy(); self.add(D2b)
        morph(self, D2b, D3, hl=["r"], rt=1.1)
        D4 = X("{s|deg trung bình} {le|≤} {r|6 − 12/V} {lt|<} {z|6}", 46, cols={"z": GOLD}).move_to([0, 0.4, 0])
        D3b = D3.copy(); self.add(D3b)
        self.play(FadeIn(step_tag("chia cho V", 1.1, SOFT, 24)), run_time=0.3)
        morph(self, D3b, D4, hl=["s", "r"], src={"z": "r"}, rt=1.2)
        D5 = X("{a|có đỉnh} {b|bậc ≤ 5}", 50, cols={"b": GOLD}).move_to([0, -1.4, 0])
        self.play(FadeIn(D5), run_time=0.6)
        show_box(self, stmt_box(D5, "Bổ đề"))
        # thanh bậc minh hoạ
        degs = [3, 4, 5, 6, 7, 5, 4, 6, 3, 5]
        bars = VGroup(*[Rectangle(width=0.5, height=0.3 * d, stroke_width=0, fill_color=MINT if d <= 5 else RED, fill_opacity=0.8).move_to([-2.7 + 0.6 * i, -5.6, 0], aligned_edge=DOWN) for i, d in enumerate(degs)])
        six = DashedLine([-3.2, -5.6 + 1.8, 0], [3.2, -5.6 + 1.8, 0], color=GOLD)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.08), Create(six), run_time=1.2)
        self.play(FadeIn(T("6", 22, GOLD).next_to(six, RIGHT, buff=0.1)), run_time=0.3)
        self.hold(e)
        self.clear_stage()

        # ---------- quy nạp ----------
        e = self.beat("induct")
        self.cap("Bước 2: bỏ v, tô phần còn lại, đặt v lại")
        nodes, edges, vn, spokes = self.build(A_POS, {k: None for k in A_POS}, A_E)
        for k in nodes:
            nodes[k] = self.node(A_POS[k], None)
        self.show_graph(nodes, edges, vn, spokes)
        self.play(Indicate(vn, color=GOLD, scale_factor=1.3), run_time=0.6)
        self.play(FadeOut(vn), *[FadeOut(s) for s in spokes.values()], run_time=0.6)
        # tô 5 màu cho phần còn lại (tô với chỉ 4 màu ở hàng xóm để minh hoạ trường hợp dễ)
        easy = dict(A_COL, n5=2, a=3, b=1)
        easy["n5"] = 3
        easy["a"] = 2
        assert proper(easy, A_E)
        for k in nodes:
            self.play(Transform(nodes[k], self.node(A_POS[k], easy[k], label=str(easy[k]))), run_time=0.25)
        self.play(FadeIn(vn), *[FadeIn(s) for s in spokes.values()], run_time=0.6)
        used = sorted({easy["n%d" % i] for i in range(1, 6)})
        free = [c for c in range(1, 6) if c not in used][0]
        self.play(FadeIn(T("hàng xóm dùng màu %s" % ", ".join(map(str, used)), 28, SOFT).move_to([0, EQ1, 0])), run_time=0.5)
        newv = self.node(GC, free, r=0.32, label="v")
        self.play(Transform(vn, newv), flash(GC, COL[free]), run_time=0.7)
        I1 = X("{a|≤ 4 màu quanh v} {ar|⇒} {b|còn màu trống}", 38, cols={"b": MINT}).move_to([0, EQ2, 0])
        self.play(FadeIn(I1), run_time=0.5)
        self.hold(e)
        self.clear_stage()

        # ---------- trường hợp khó ----------
        e = self.beat("hard")
        self.cap("Trường hợp khó: năm hàng xóm, đủ năm màu")
        nodes, edges, vn, spokes = self.build(A_POS, A_COL, A_E)
        self.show_graph(nodes, edges, vn, spokes)
        for i in range(1, 6):
            self.play(Indicate(nodes["n%d" % i], color=COL[i], scale_factor=1.3), run_time=0.35)
        q = T("v = ?", 34, RED).move_to([0, EQ1, 0])
        self.play(FadeIn(q), run_time=0.4)
        self.play(FadeIn(step_tag("phải đổi màu vài đỉnh mà vẫn hợp lệ", EQ2, SOFT, 26)), run_time=0.4)
        self.hold(e)
        self.play(FadeOut(q), run_time=0.3)
        self.clear_stage(keep=list(nodes.values()) + list(edges.values()) + [vn] + list(spokes.values()))

        # ---------- chuỗi A ----------
        e = self.beat("chainA")
        self.cap("Chuỗi Kempe màu 1–3 từ hàng xóm màu 1")
        chain_e = [k for k in A_E if k[0] in SA and k[1] in SA]
        for k in chain_e:
            self.play(edges[k].animate.set_stroke(GOLD, 7), run_time=0.4)
        halo = VGroup(*[Circle(0.42, stroke_color=GOLD, stroke_width=4).move_to(A_POS[k]) for k in SA])
        self.play(Create(halo), run_time=0.6)
        self.play(Indicate(nodes["n3"], color=RED, scale_factor=1.3), run_time=0.6)
        self.play(FadeIn(T("không chạm hàng xóm màu 3", 26, MINT).move_to([0, EQ1, 0])), run_time=0.4)
        K1 = X("{a|đảo 1 ↔ 3} {b|trên cả chuỗi}", 40, cols={"a": GOLD}).move_to([0, EQ2, 0])
        self.play(FadeIn(K1), run_time=0.5)
        self.play(*[self.recolor(nodes, k, A2[k]) for k in SA], run_time=1.0)
        self.play(*[flash(A_POS[k], GOLD, r_max=0.5) for k in SA], run_time=0.6)
        self.play(FadeIn(step_tag("vẫn hợp lệ: ngoài chuỗi không có đỉnh màu 1, 3 kề chuỗi", EQ3, SOFT, 24)), run_time=0.4)
        self.play(Transform(vn, self.node(GC, 1, r=0.32, label="v")), flash(GC, COL[1], r_max=0.8), run_time=0.8)
        self.play(FadeIn(T("v nhận màu 1", 30, COL[1]).move_to([0, EQ4, 0])), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- chuỗi B ----------
        e = self.beat("chainB")
        self.cap("Chuỗi 1–3 chạm tới màu 3: một vòng khép kín")
        nodes, edges, vn, spokes = self.build(B_POS, B_COL, B_E)
        self.show_graph(nodes, edges, vn, spokes, rt=1.0)
        path = ["n1", "c", "d", "n3"]
        for a_, b_ in zip(path, path[1:]):
            k = (a_, b_) if (a_, b_) in edges else (b_, a_)
            self.play(edges[k].animate.set_stroke(GOLD, 7), run_time=0.4)
        cyc = Polygon(GC, B_POS["n1"], B_POS["c"], B_POS["d"], B_POS["n3"], stroke_width=0, fill_color=GOLD, fill_opacity=0.15)
        self.play(FadeIn(cyc), spokes[1].animate.set_stroke(GOLD, 7), spokes[3].animate.set_stroke(GOLD, 7), run_time=0.8)
        self.bring_to_front(*nodes.values(), vn)
        self.play(FadeIn(T("trong vòng: màu 2", 24, COL[2]).move_to([-2.6, 5.4, 0])), FadeIn(T("ngoài vòng: màu 4", 24, COL[4]).move_to([2.6, -0.8, 0])), run_time=0.5)
        self.play(Indicate(nodes["n2"], color=COL[2], scale_factor=1.3), Indicate(nodes["n4"], color=COL[4], scale_factor=1.3), run_time=0.8)
        # chuỗi 2–4 của n2 = {n2, e}
        self.play(edges[("n2", "e")].animate.set_stroke(COL[4], 7), run_time=0.5)
        K2 = X("{a|chuỗi 2–4 của n₂} {b|không thoát khỏi vòng}", 32, cols={"b": MINT}).move_to([0, EQ1, 0])
        fitw(K2, 8.4).move_to([0, EQ1, 0])
        self.play(FadeIn(K2), run_time=0.5)
        self.play(*[self.recolor(nodes, k, B2[k]) for k in SB2], run_time=1.0)
        self.play(*[flash(B_POS[k], COL[4], r_max=0.5) for k in SB2], run_time=0.6)
        self.play(Transform(vn, self.node(GC, 2, r=0.32, label="v")), flash(GC, COL[2], r_max=0.8), run_time=0.8)
        K3 = X("{a|đảo 2 ↔ 4} {ar|⇒} {b|v nhận màu 2}", 38, cols={"b": COL[2]}).move_to([0, EQ2, 0])
        self.play(FadeIn(K3), run_time=0.5)
        self.play(FadeIn(step_tag("đồ thị phẳng: hai chuỗi không thể cắt nhau", EQ3, SOFT, 26)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- định lý ----------
        e = self.beat("theorem")
        self.cap("Kết luận")
        Th = X("{a|mọi đồ thị phẳng} {b|tô được bằng 5 màu}", 40, cols={"b": GOLD}).move_to([0, 3.2, 0])
        fitw(Th, 8.0).move_to([0, 3.2, 0])
        self.play(FadeIn(Th), run_time=0.6)
        show_box(self, stmt_box(Th, "Định lý năm màu"))
        k1 = step_tag("1. Euler ⇒ có đỉnh bậc ≤ 5", 1.4, SOFT, 30)
        k2 = step_tag("2. chuỗi Kempe không cắt nhau trong mặt phẳng", 0.4, SOFT, 30)
        self.play(FadeIn(k1), run_time=0.5)
        self.play(FadeIn(k2), run_time=0.5)
        # ngôi sao 5 màu xoay
        star = VGroup(*[Dot(np.array([0, -2.6, 0]) + 1.4 * np.array([np.cos(TAU * i / 5 + PI / 2), np.sin(TAU * i / 5 + PI / 2), 0]), radius=0.18, color=COL[i + 1]) for i in range(5)])
        self.play(LaggedStart(*[GrowFromCenter(d) for d in star], lag_ratio=0.2), run_time=1.0)
        self.play(Rotate(star, TAU / 5, about_point=np.array([0, -2.6, 0])), run_time=1.2)
        self.hold(e)
        self.clear_stage()

        # ---------- lỗi của Kempe ----------
        e = self.beat("kempe")
        self.cap("Kempe (1879) và lỗ hổng Heawood chỉ ra (1890)")
        c0 = np.array([0, 2.6, 0])
        ang = [162, 90, 18, -54, -126]
        cols4 = [1, 2, 3, 4, 2]
        nb = VGroup(*[self.node(c0 + 1.7 * np.array([np.cos(np.radians(a)), np.sin(np.radians(a)), 0]), c, label=str(c)) for a, c in zip(ang, cols4)])
        vv = self.node(c0, None, r=0.32, label="v")
        sp = VGroup(*[Line(c0, n[0].get_center(), stroke_width=3, color=SOFT) for n in nb])
        self.play(Create(sp), GrowFromCenter(vv), *[GrowFromCenter(n) for n in nb], run_time=1.0)
        self.play(FadeIn(T("4 màu: màu 2 lặp lại", 26, COL[2]).move_to([0, 0.2, 0])), run_time=0.4)
        ch1 = ArcBetweenPoints(nb[0][0].get_center(), nb[2][0].get_center(), angle=-2.2).set_stroke(COL[3], 5)
        ch2 = ArcBetweenPoints(nb[0][0].get_center(), nb[3][0].get_center(), angle=1.6).set_stroke(COL[4], 5)
        self.play(Create(ch1), run_time=0.8)
        self.play(Create(ch2), run_time=0.8)
        x = flash(c0 + np.array([-1.6, 0.4, 0]), RED, r_max=0.8)
        self.play(x, run_time=0.6)
        KF = X("{a|đảo hai chuỗi cùng lúc} {b|có thể xung đột}", 32, cols={"b": RED}).move_to([0, EQ1, 0])
        fitw(KF, 8.4).move_to([0, EQ1, 0])
        self.play(FadeIn(KF), run_time=0.5)
        show_box(self, stmt_box(KF, "Lỗ hổng", RED))
        tl = VGroup(*[T(s, 26, c) for s, c in [("1879 Kempe", SOFT), ("1890 Heawood", RED), ("1976 Appel–Haken", GOLD)]]).arrange(RIGHT, buff=0.5)
        fitw(tl, 8.4).move_to([0, EQ3, 0])
        self.play(LaggedStart(*[FadeIn(t_, shift=0.2 * RIGHT) for t_ in tl], lag_ratio=0.4), run_time=1.2)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rows = [("∑deg = 2E ≤ 6V − 12 ⇒ có đỉnh bậc ≤ 5", GOLD), ("bỏ v, tô phần còn lại, đặt v lại", SOFT),
                ("chuỗi Kempe 1–3: đảo màu nếu không chạm", MINT), ("chạm ⇒ vòng tách 2 và 4 ⇒ đảo 2–4", C4), ("năm màu luôn đủ", GOLD)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.6) for s, c in rows]).arrange(DOWN, buff=0.65).move_to([0, 1.8, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[4], "Định lý"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("đồ thị phẳng mà mọi đỉnh bậc đúng 5?", 32, GOLD, y=-3.6), para("gợi ý: một khối đa diện đều", 28, INK, y=-4.6))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
