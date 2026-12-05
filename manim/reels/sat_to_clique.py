"""Reel sat-to-clique (chương 1, bài 01_03 P vs NP).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching sat_to_clique.py SatToClique
Các phép biến đổi: φ = (x ∨ y ∨ ¬z) ∧ (¬x ∨ ¬y ∨ z) ∧ (x ∨ ¬y ∨ z); thử 2³ cách gán; mỗi chữ -> một đỉnh;
nối hai chữ ở hai mệnh đề khác nhau khi không mâu thuẫn; φ thỏa được ⇔ G có clique cỡ k (hai chiều);
kích thước 3k đỉnh, ≤ 9k(k−1)/2 cạnh; chiều quy dẫn SAT ≤ CLIQUE; đồ thị bù: clique ⇔ tập độc lập ⇔ phần bù là phủ đỉnh.
Lời dẫn và mốc giây: vo_scripts_sat_to_clique.py.
"""
import itertools
from me_kit import *
from vo_scripts_sat_to_clique import BEATS

# ---- công thức: chữ = (biến, dấu) ----
CL = [[("x", 1), ("y", 1), ("z", 0)], [("x", 0), ("y", 0), ("z", 1)], [("x", 1), ("y", 0), ("z", 1)]]


def lit_s(l):
    return l[0] if l[1] else "¬" + l[0]


def lit_val(l, a):
    return a[l[0]] if l[1] else 1 - a[l[0]]


def clause_vals(a):
    return [int(any(lit_val(l, a) for l in c)) for c in CL]


ASSIGN = [dict(x=x, y=y, z=z) for x, y, z in itertools.product([0, 1], repeat=3)]
SAT_ROWS = [i for i, a in enumerate(ASSIGN) if all(clause_vals(a))]
assert ASSIGN.index(dict(x=1, y=0, z=0)) in SAT_ROWS
VERTS = [(ci, li) for ci in range(3) for li in range(3)]


def contra(u, v):
    a, b = CL[u[0]][u[1]], CL[v[0]][v[1]]
    return a[0] == b[0] and a[1] != b[1]


PAIRS = [(u, v) for u, v in itertools.combinations(VERTS, 2) if u[0] != v[0]]
EDGES = [(u, v) for u, v in PAIRS if not contra(u, v)]
BAD = [(u, v) for u, v in PAIRS if contra(u, v)]
assert len(PAIRS) == 27 and len(EDGES) == 21 and len(BAD) == 6
ES = set(EDGES)


def is_clique(S):
    return all((u, v) in ES or (v, u) in ES for u, v in itertools.combinations(S, 2))


# clique cỡ 3 <=> thỏa được (kiểm tra cả hai chiều trên ví dụ)
cliques = [S for S in itertools.combinations(VERTS, 3) if is_clique(S)]
assert cliques and all(len({v[0] for v in S}) == 3 for S in cliques)
for S in cliques:
    a = {}
    for v in S:
        l = CL[v[0]][v[1]]
        a[l[0]] = l[1]
    full = [dict(x=a.get("x", 0), y=a.get("y", 0), z=a.get("z", 0))]
    assert all(clause_vals(full[0]))
CHOSEN = [(0, 0), (1, 1), (2, 0)]          # x, ¬y, x với x=1, y=0, z=0
assert is_clique(CHOSEN)
# đồ thị nhỏ cho đồ thị bù
G5 = [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4)]
GC = [p for p in itertools.combinations(range(5), 2) if p not in G5]
assert all(not (a in (0, 1, 2) and b in (0, 1, 2)) for a, b in GC)
assert all(a in (3, 4) or b in (3, 4) for a, b in GC)
assert all(3 * k == len(VERTS) for k in [3]) and 9 * 3 * 2 // 2 == 27

POS = {(0, 0): (-1.5, 4.2), (0, 1): (0.0, 4.2), (0, 2): (1.5, 4.2),
       (1, 0): (-3.4, 2.4), (1, 1): (-3.0, 1.2), (1, 2): (-2.6, 0.0),
       (2, 0): (3.4, 2.4), (2, 1): (3.0, 1.2), (2, 2): (2.6, 0.0)}
GC_COL = [GOLD, C4, C6]
EQ1, EQ2, EQ3 = -2.4, -3.7, -5.0


def P(v):
    x, y = POS[v]
    return np.array([x, y, 0])


def stmt_box(m, label="Định lý", color=GOLD):
    r = SurroundingRectangle(m, color=color, buff=0.28, corner_radius=0.12, stroke_width=3)
    r.set_fill(color, opacity=0.07)
    g = SurroundingRectangle(m, color=color, buff=0.34, corner_radius=0.14, stroke_width=11).set_stroke(opacity=0.2)
    tag = T(label, 22, BLACK, weight=BOLD)
    bg = RoundedRectangle(width=tag.width + 0.3, height=0.42, corner_radius=0.1, stroke_width=0, fill_color=color, fill_opacity=1)
    bg.move_to(r.get_corner(UL) + np.array([bg.width / 2 + 0.2, 0, 0]))
    tag.move_to(bg)
    return VGroup(g, r, bg, tag)


def formula(size=34):
    parts = []
    for ci, c in enumerate(CL):
        lits = ["{l%d%d|%s}" % (ci, li, lit_s(l)) for li, l in enumerate(c)]
        parts.append("{p%d|(}" % ci + lits[0] + " {o%d0|∨} " % ci + lits[1] + " {o%d1|∨} " % ci + lits[2] + "{q%d|)}" % ci)
    spec = parts[0] + " {w0|∧} " + parts[1] + " {w1|∧} " + parts[2]
    cols = {}
    for ci in range(3):
        cols["p%d" % ci] = GC_COL[ci]
        cols["q%d" % ci] = GC_COL[ci]
    return fitw(X(spec, size, INK, cols=cols), 8.4)


class SatToClique(BeatScene):
    TITLE = "SAT thành CLIQUE: dịch logic sang đồ thị"
    VO = {n: s for _, n, s in BEATS}

    def make_vertex(self, v, color=None):
        ci, li = v
        col = color or GC_COL[ci]
        c = Circle(0.36, stroke_color=col, stroke_width=3, fill_color="#0b1020", fill_opacity=1).move_to(P(v))
        t = T(lit_s(CL[ci][li]), 28, INK).move_to(P(v))
        return VGroup(c, t)

    def construct(self):
        # ---------- hook ----------
        e = self.beat("hook")
        self.cap("Có cách gán đúng/sai làm cả ba mệnh đề đúng?")
        F = formula(36).move_to([0, 4.6, 0])
        self.play(Write(F), run_time=2.0)
        for ci in range(3):
            br = Brace(VGroup(F["p%d" % ci], F["q%d" % ci]), DOWN, color=GC_COL[ci], buff=0.1)
            lb = T("C%d" % (ci + 1), 24, GC_COL[ci]).next_to(br, DOWN, buff=0.08)
            self.play(GrowFromCenter(br), FadeIn(lb), run_time=0.5)
            self.add(br, lb)
        rule = para("mệnh đề đúng ⇔ có ít nhất một chữ đúng", 28, SOFT, y=2.6)
        self.play(FadeIn(rule), run_time=0.6)
        chk = X("{a|kiểm tra một cách gán:} {b|nhanh}", 34, cols={"b": MINT}).move_to([0, 1.0, 0])
        fnd = X("{a|tìm một cách gán:} {b|2}^{n} {c|cách}", 34, cols={"b": RED}).move_to([0, -0.2, 0])
        self.play(FadeIn(chk, shift=0.2 * UP), run_time=0.6)
        self.play(FadeIn(fnd, shift=0.2 * UP), run_time=0.6)
        # 2^n bùng nổ
        bars = VGroup()
        for i, n in enumerate([5, 10, 20, 40, 100]):
            b = Rectangle(width=0.9, height=0.05, stroke_width=0, fill_color=spectral(i / 4), fill_opacity=0.9)
            b.move_to([-3.0 + 1.5 * i, -6.2, 0], aligned_edge=DOWN)
            bars.add(b)
        labs = VGroup(*[T("n = %d" % n, 20, DIM).move_to([-3.0 + 1.5 * i, -6.55, 0]) for i, n in enumerate([5, 10, 20, 40, 100])])
        vals = ["32", "1024", "10⁶", "10¹²", "10³⁰"]
        self.play(FadeIn(labs), run_time=0.4)
        for i, n in enumerate([5, 10, 20, 40, 100]):
            h = 0.4 + 0.036 * n
            tgt = Rectangle(width=0.9, height=h, stroke_width=0, fill_color=spectral(i / 4), fill_opacity=0.9).move_to([-3.0 + 1.5 * i, -6.2, 0], aligned_edge=DOWN)
            vl = T(vals[i], 24, INK).next_to(tgt, UP, buff=0.08)
            self.play(Transform(bars[i], tgt), FadeIn(vl), run_time=0.5)
        self.play(Create(hl_box(fnd["b"], RED)), run_time=0.5)
        self.hold(e)
        self.clear_stage(keep=[F])

        # ---------- thử 8 cách ----------
        e = self.beat("search")
        self.cap("Thử cả 2³ = 8 cách gán")
        hdr = VGroup(*[T(s, 26, c) for s, c in [("x", INK), ("y", INK), ("z", INK), ("C1", GOLD), ("C2", C4), ("C3", C6)]])
        xs = [-2.6, -1.8, -1.0, 0.6, 1.6, 2.6]
        for m, x in zip(hdr, xs):
            m.move_to([x, 3.3, 0])
        self.play(FadeIn(hdr), run_time=0.5)
        rows = VGroup()
        for i, a in enumerate(ASSIGN):
            y = 2.6 - 0.72 * i
            vals_ = [a["x"], a["y"], a["z"]]
            row = VGroup(*[T(str(v), 26, INK).move_to([xs[j], y, 0]) for j, v in enumerate(vals_)])
            cv = clause_vals(a)
            dots = VGroup(*[Dot([xs[3 + j], y, 0], radius=0.13, color=MINT if cv[j] else RED) for j in range(3)])
            self.play(FadeIn(row), run_time=0.25)
            self.play(LaggedStart(*[FadeIn(d, scale=1.6) for d in dots], lag_ratio=0.3), run_time=0.6)
            grp = VGroup(row, dots)
            rows.add(grp)
            if all(cv):
                band = Rectangle(width=6.6, height=0.6, stroke_width=0, fill_color=MINT, fill_opacity=0.12).move_to([0, y, 0])
                self.play(FadeIn(band), flash(dots[2].get_center(), MINT), run_time=0.5)
                rows.add(band)
        tgt = ASSIGN.index(dict(x=1, y=0, z=0))
        y = 2.6 - 0.72 * tgt
        bx = hl_box(Rectangle(width=6.6, height=0.55).move_to([0, y, 0]), GOLD)
        self.play(Create(bx), run_time=0.6)
        note = para("ví dụ: x = 1, y = 0, z = 0", 30, GOLD, y=-3.6)
        self.play(FadeIn(note), run_time=0.5)
        self.hold(e)
        self.clear_stage(keep=[F])

        # ---------- đỉnh ----------
        e = self.beat("vertices")
        self.cap("Biến đổi 1: mỗi chữ thành một đỉnh")
        self.play(F.animate.move_to([0, 5.35, 0]).scale(0.9), run_time=0.6)
        V = {}
        for v in VERTS:
            ci, li = v
            V[v] = self.make_vertex(v)
            self.play(TransformFromCopy(F["l%d%d" % v], V[v][1]), GrowFromCenter(V[v][0]), run_time=0.5)
            self.remove(V[v][1])
            self.add(V[v])
        for ci in range(3):
            g = VGroup(*[V[(ci, li)] for li in range(3)])
            lb = T("nhóm C%d" % (ci + 1), 22, GC_COL[ci])
            if ci == 0:
                lb.next_to(g, UP, buff=0.12)
            elif ci == 1:
                lb.next_to(g, DOWN, buff=0.15)
            else:
                lb.next_to(g, DOWN, buff=0.15)
            self.play(FadeIn(lb), Indicate(g, color=GC_COL[ci], scale_factor=1.08), run_time=0.6)
        cnt = X("{a|3 mệnh đề} {x|×} {b|3 chữ} {eq|=} {c|9 đỉnh}", 38, cols={"c": GOLD}).move_to([0, EQ1, 0])
        self.play(FadeIn(cnt), run_time=0.6)
        cb = hl_box(cnt["c"])
        self.play(Create(cb), run_time=0.5)
        self.hold(e)
        self.play(FadeOut(cnt), FadeOut(cb), run_time=0.4)

        # ---------- cạnh ----------
        e = self.beat("edges")
        self.cap("Biến đổi 2: nối hai chữ khác nhóm, không mâu thuẫn")
        rule = X("{a|nối u, v} {iff|⇔} {b|khác nhóm} {and|và} {c|không phải x với ¬x}", 30, cols={"b": SOFT, "c": MINT})
        fitw(rule, 8.4).move_to([0, EQ1, 0])
        self.play(FadeIn(rule), run_time=0.6)
        Emob = {}
        lines = []
        for u, v in EDGES:
            ln = Line(P(u), P(v), buff=0.36, stroke_width=2.5).set_color(color=[GC_COL[u[0]], GC_COL[v[0]]]).set_stroke(opacity=0.75)
            Emob[(u, v)] = ln
            lines.append(ln)
        vg = VGroup(*V.values())
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.12), run_time=4.0)
        self.bring_to_front(vg)
        for u, v in BAD:
            ln = DashedLine(P(u), P(v), buff=0.36, dash_length=0.12, stroke_width=3, color=RED)
            mid = (P(u) + P(v)) / 2
            xm = VGroup(Line(mid + [-0.15, -0.15, 0], mid + [0.15, 0.15, 0]), Line(mid + [-0.15, 0.15, 0], mid + [0.15, -0.15, 0])).set_stroke(RED, 5)
            self.play(Create(ln), Indicate(V[u][1], color=RED), Indicate(V[v][1], color=RED), run_time=0.6)
            self.play(Create(xm), run_time=0.3)
            self.play(FadeOut(ln), FadeOut(xm), run_time=0.35)
        tag = step_tag("trong cùng một nhóm: không có cạnh", EQ2)
        self.play(FadeIn(tag), run_time=0.4)
        for ci in range(3):
            a, b = (ci, 0), (ci, 2)
            ln = DashedLine(P(a), P(b), buff=0.36, dash_length=0.1, stroke_width=2, color=DIM)
            self.play(Create(ln), run_time=0.3)
            self.play(FadeOut(ln), run_time=0.3)
        cnt = X("{a|27 cặp khác nhóm} {m|− 6 mâu thuẫn} {eq|=} {c|21 cạnh}", 34, cols={"m": RED, "c": GOLD}).move_to([0, EQ3, 0])
        fitw(cnt, 8.4).move_to([0, EQ3, 0])
        self.play(FadeIn(cnt), run_time=0.6)
        cb = hl_box(cnt["c"])
        self.play(Create(cb), run_time=0.4)
        self.hold(e)
        self.play(*[FadeOut(m) for m in (rule, tag, cnt, cb)], run_time=0.5)

        # ---------- phát biểu ----------
        e = self.beat("claim")
        self.cap("Phát biểu chính")
        S1 = X("{a|φ thỏa được} {iff|⇔} {b|G có clique cỡ k}", 40, cols={"a": GOLD, "b": GOLD})
        S2 = T("k = số mệnh đề", 28, SOFT)
        blk = VGroup(fitw(S1, 7.6), S2).arrange(DOWN, buff=0.3).move_to([0, -3.0, 0])
        sb = stmt_box(blk, "Định lý")
        self.play(FadeIn(blk), run_time=0.8)
        self.play(Create(sb[0]), Create(sb[1]), FadeIn(sb[2]), FadeIn(sb[3]), run_time=0.8)
        defn = para("clique: hai đỉnh bất kỳ đều được nối", 26, DIM, y=-5.4)
        self.play(FadeIn(defn), run_time=0.5)
        # minh hoạ clique 4 đỉnh nhỏ
        k4c = np.array([0, -6.6, 0])
        k4 = [k4c + 0.55 * np.array([np.cos(t), np.sin(t), 0]) for t in np.linspace(np.pi / 4, 2 * np.pi + np.pi / 4, 5)[:-1]]
        k4e = VGroup(*[Line(a, b, stroke_width=2, color=MINT) for a, b in itertools.combinations(k4, 2)])
        k4d = VGroup(*[glow_dot(p, MINT, radius=0.06, halo=0.2) for p in k4])
        self.play(LaggedStart(*[Create(l) for l in k4e], lag_ratio=0.15), FadeIn(k4d), run_time=1.4)
        self.hold(e)
        self.play(FadeOut(defn), FadeOut(k4e), FadeOut(k4d), run_time=0.4)
        claim = VGroup(blk, sb)
        self.play(claim.animate.scale(0.75).move_to([0, -1.9, 0]), run_time=0.6)

        # ---------- chiều thuận ----------
        e = self.beat("forward")
        self.cap("Chiều thuận: gán đúng ⇒ chọn một chữ đúng mỗi nhóm")
        asg = X("{x|x = 1}{c1|,} {y|y = 0}{c2|,} {z|z = 0}", 34, cols={"x": MINT, "y": MINT, "z": MINT}).move_to([0, -3.6, 0])
        self.play(FadeIn(asg), run_time=0.5)
        for v in VERTS:
            ok = lit_val(CL[v[0]][v[1]], dict(x=1, y=0, z=0))
            self.play(V[v][0].animate.set_fill(MINT if ok else RED, opacity=0.35), run_time=0.18)
        sel = []
        for v in CHOSEN:
            d = glow_dot(P(v), GOLD, radius=0.08, halo=0.5)
            self.play(FadeIn(d, scale=0.5), flash(P(v), GOLD), run_time=0.6)
            sel.append(d)
        others = [Emob[k] for k in EDGES if not (k[0] in CHOSEN and k[1] in CHOSEN)]
        tri = [Emob[k] for k in EDGES if k[0] in CHOSEN and k[1] in CHOSEN]
        assert len(tri) == 3
        self.play(*[l.animate.set_stroke(opacity=0.12) for l in others], *[l.animate.set_stroke(GOLD, 7, opacity=1) for l in tri], run_time=1.0)
        for l in tri:
            dot = glow_dot(l.get_start(), GOLD, radius=0.05, halo=0.25)
            self.play(MoveAlongPath(dot, l, remover=True), run_time=0.5)
        why = step_tag("cùng đúng ⇒ không mâu thuẫn ⇒ đôi một được nối", -4.7, MINT, 26)
        self.play(FadeIn(why), run_time=0.5)
        res = X("{a|{x, ¬y, x}} {b|là clique cỡ 3}", 34, cols={"b": GOLD}).move_to([0, -5.8, 0])
        self.play(FadeIn(res), run_time=0.5)
        rb = hl_box(res["b"])
        self.play(Create(rb), run_time=0.4)
        self.hold(e)
        self.play(FadeOut(asg), FadeOut(why), FadeOut(res), FadeOut(rb), *[FadeOut(d) for d in sel],
                  *[V[v][0].animate.set_fill("#0b1020", opacity=1) for v in VERTS],
                  *[l.animate.set_stroke(opacity=0.75) for l in others],
                  *[l.animate.set_stroke(width=2.5, opacity=0.75).set_color(color=[GC_COL[k[0][0]], GC_COL[k[1][0]]]) for k, l in Emob.items() if l in tri],
                  run_time=0.6)

        # ---------- chiều ngược ----------
        e = self.beat("backward")
        self.cap("Chiều ngược: clique cỡ k ⇒ một cách gán đúng")
        s1 = step_tag("1. trong một nhóm không có cạnh ⇒ mỗi nhóm đúng một đỉnh", -3.5, SOFT, 26)
        self.play(FadeIn(s1), run_time=0.5)
        # thử chọn 2 đỉnh cùng nhóm: thất bại
        tryl = DashedLine(P((1, 0)), P((1, 2)), buff=0.36, stroke_width=3, color=RED)
        self.play(Create(tryl), Indicate(V[(1, 0)], color=RED), Indicate(V[(1, 2)], color=RED), run_time=0.8)
        self.play(FadeOut(tryl), run_time=0.3)
        other = [(0, 1), (1, 2), (2, 2)]          # y, z, z: một clique khác
        assert is_clique(other)
        sel = [glow_dot(P(v), C5, radius=0.08, halo=0.5) for v in other]
        tri = [Emob[k] for k in EDGES if k[0] in other and k[1] in other]
        self.play(*[FadeIn(d, scale=0.5) for d in sel], *[l.animate.set_stroke(C5, 7, opacity=1) for l in tri], run_time=0.8)
        s2 = step_tag("2. không mâu thuẫn ⇒ gán tất cả là đúng: y = 1, z = 1", -4.4, SOFT, 26)
        self.play(FadeIn(s2), run_time=0.5)
        chkF = formula(30).move_to([0, -5.4, 0])
        self.play(FadeIn(chkF), run_time=0.5)
        a2 = dict(x=0, y=1, z=1)
        for ci in range(3):
            for li in range(3):
                if lit_val(CL[ci][li], a2) and (ci, li) in other:
                    self.play(chkF["l%d%d" % (ci, li)].animate.set_color(MINT), flash(chkF["l%d%d" % (ci, li)].get_center(), MINT, r_max=0.4), run_time=0.45)
        s3 = step_tag("3. mỗi mệnh đề có một chữ đúng ⇒ φ đúng", -6.3, MINT, 26)
        self.play(FadeIn(s3), run_time=0.5)
        self.play(Indicate(claim, color=GOLD, scale_factor=1.04), run_time=0.8)
        self.hold(e)
        self.play(FadeOut(s1), FadeOut(s2), FadeOut(s3), FadeOut(chkF), *[FadeOut(d) for d in sel],
                  *[l.animate.set_stroke(width=2.5, opacity=0.75).set_color(color=[GC_COL[k[0][0]], GC_COL[k[1][0]]]) for k, l in Emob.items() if l in tri], run_time=0.6)
        self.clear_stage(keep=[F])

        # ---------- kích thước ----------
        e = self.beat("size")
        self.cap("Phép dựng có kích thước đa thức")
        A1 = X("{v|số đỉnh} {eq|=} {n|3k}", 44, cols={"n": GOLD}).move_to([0, 4.0, 0])
        A2 = X("{e|số cạnh} {le|≤} {c|9·k(k − 1)//2}", 44, cols={"c": GOLD}).move_to([0, 2.6, 0])
        self.play(FadeIn(A1), FadeIn(A2), run_time=0.8)
        B1 = X("{v|số đỉnh} {eq|=} {n|9}", 44, cols={"n": GOLD}).move_to([0, 4.0, 0])
        B2 = X("{e|số cạnh} {eq2|=} {r|21} {le|≤} {c|27}", 44, cols={"c": GOLD, "r": MINT}).move_to([0, 2.6, 0])
        tg = step_tag("thay k = 3", 1.5)
        self.play(FadeIn(tg), run_time=0.3)
        morph(self, A1, B1, hl=["n"], rt=1.2)
        morph(self, A2, B2, hl=["c"], rt=1.2)
        # biểu đồ: 2^n so với 9k²/2
        gx0, gy0, gw, gh = -3.4, -6.0, 6.8, 6.0
        ax = VGroup(Line([gx0, gy0, 0], [gx0 + gw, gy0, 0], color=DIM), Line([gx0, gy0, 0], [gx0, gy0 + gh, 0], color=DIM))
        self.play(FadeIn(ax), FadeIn(T("n = k (số biến, số mệnh đề)", 20, DIM).move_to([0, gy0 - 0.35, 0])), run_time=0.5)
        ks = np.arange(1, 41)
        ymax = 7500.0
        p_exp = [[gx0 + gw * (k - 1) / 39, gy0 + gh * min(2.0 ** k, ymax) / ymax, 0] for k in ks if 2.0 ** k <= ymax * 1.0] 
        p_pol = [[gx0 + gw * (k - 1) / 39, gy0 + gh * (3 * k + 4.5 * k * (k - 1)) / ymax, 0] for k in ks]
        ce = VMobject().set_points_smoothly(p_exp).set_stroke(RED, 4)
        cp = VMobject().set_points_smoothly(p_pol).set_stroke(MINT, 4)
        self.play(Create(cp), run_time=2.0, rate_func=linear)
        self.play(FadeIn(T("kích thước đồ thị ~ k²", 24, MINT).move_to([1.6, gy0 + gh * 0.95, 0])), run_time=0.4)
        self.play(Create(ce), run_time=1.6, rate_func=linear)
        self.play(FadeIn(T("số cách gán 2ⁿ", 24, RED).next_to(ce.get_end(), LEFT, buff=0.15)), run_time=0.4)
        hd = glow_dot(ce.get_end(), RED, radius=0.06, halo=0.35)
        self.play(FadeIn(hd), flash(ce.get_end(), RED), run_time=0.6)
        self.hold(e)
        self.clear_stage(keep=[F])

        # ---------- chiều quy dẫn ----------
        e = self.beat("direction")
        self.cap("Chiều quy dẫn: SAT ≤ CLIQUE")
        def box(s, c, p):
            t = T(s, 30, c)
            r = RoundedRectangle(width=max(t.width + 0.5, 2.4), height=0.9, corner_radius=0.15, stroke_color=c, stroke_width=3).move_to(p)
            t.move_to(p)
            return VGroup(r, t)
        bs = box("φ (SAT)", GOLD, [-2.6, 3.6, 0])
        bg_ = box("G, k (CLIQUE)", C4, [2.3, 3.6, 0])
        ba = box("thuật toán nhanh?", MINT, [2.3, 1.2, 0])
        bo = box("có / không", INK, [-2.6, 1.2, 0])
        a1 = Arrow(bs.get_right(), bg_.get_left(), buff=0.12, color=GOLD)
        a2 = Arrow(bg_.get_bottom(), ba.get_top(), buff=0.12, color=C4)
        a3 = Arrow(ba.get_left(), bo.get_right(), buff=0.12, color=MINT)
        l1 = T("dựng đồ thị (đa thức)", 22, DIM).move_to([0, 4.45, 0])
        self.play(FadeIn(bs), run_time=0.4)
        self.play(GrowArrow(a1), FadeIn(l1), FadeIn(bg_), run_time=0.8)
        self.play(GrowArrow(a2), FadeIn(ba), run_time=0.7)
        self.play(GrowArrow(a3), FadeIn(bo), run_time=0.7)
        for ar in (a1, a2, a3):
            d = glow_dot(ar.get_start(), GOLD, radius=0.05, halo=0.25)
            self.play(MoveAlongPath(d, Line(ar.get_start(), ar.get_end()), remover=True), run_time=0.5)
        R1 = X("{a|SAT} {le|≤} {b|CLIQUE}", 52, cols={"a": GOLD, "b": C4}).move_to([0, -1.0, 0])
        self.play(FadeIn(R1), run_time=0.6)
        sb = stmt_box(R1, "Hệ quả")
        self.play(Create(sb[0]), Create(sb[1]), FadeIn(sb[2]), FadeIn(sb[3]), run_time=0.7)
        m1 = step_tag("CLIQUE nhanh ⇒ SAT nhanh", -2.6, MINT, 28)
        m2 = step_tag("SAT là NP-đầy đủ ⇒ CLIQUE khó ít nhất như SAT", -3.4, MINT, 28)
        self.play(FadeIn(m1), run_time=0.5)
        self.play(FadeIn(m2), run_time=0.5)
        W = X("{a|CLIQUE} {le|≤} {b|SAT}", 40, cols={"a": DIM, "b": DIM}).move_to([0, -4.9, 0])
        self.play(FadeIn(W), run_time=0.5)
        cr = Line(W.get_left() + LEFT * 0.2, W.get_right() + RIGHT * 0.2, color=RED, stroke_width=6)
        self.play(Create(cr), run_time=0.5)
        self.play(FadeIn(step_tag("ngược chiều: không nói gì về độ khó của CLIQUE", -5.8, RED, 24)), run_time=0.5)
        self.hold(e)
        self.clear_stage(keep=[F])

        # ---------- dây chuyền: đồ thị bù ----------
        e = self.beat("domino")
        self.cap("Đồ thị bù: clique ⇔ tập độc lập ⇔ phủ đỉnh")
        self.play(FadeOut(F), run_time=0.3)
        cen = np.array([0, 2.4, 0])
        q = [cen + 1.9 * np.array([np.cos(t), np.sin(t), 0]) for t in np.pi / 2 + 2 * np.pi * np.arange(5) / 5]
        dots = VGroup(*[Circle(0.26, stroke_color=GOLD if i < 3 else C4, stroke_width=3, fill_color=GOLD if i < 3 else C4, fill_opacity=0.35).move_to(q[i]) for i in range(5)])
        nums = VGroup(*[T(str(i + 1), 22, INK).move_to(q[i]) for i in range(5)])
        ge = VGroup(*[Line(q[a], q[b], buff=0.26, color=SOFT, stroke_width=3) for a, b in G5])
        self.play(FadeIn(dots), FadeIn(nums), LaggedStart(*[Create(l) for l in ge], lag_ratio=0.2), run_time=1.2)
        lg = T("G: {1, 2, 3} là clique", 26, GOLD).move_to([0, -0.1, 0])
        self.play(FadeIn(lg), *[l.animate.set_stroke(GOLD, 5) for l, p in zip(ge, G5) if p[0] < 3 and p[1] < 3], run_time=0.6)
        self.wait(0.6)
        gce = VGroup(*[DashedLine(q[a], q[b], buff=0.26, color=C6, stroke_width=3, dash_length=0.15) for a, b in GC])
        self.play(*[FadeOut(l) for l in ge], LaggedStart(*[Create(l) for l in gce], lag_ratio=0.2), run_time=1.6)
        lg2 = T("G bù: {1, 2, 3} độc lập", 26, GOLD).move_to([0, -0.1, 0])
        self.play(ReplacementTransform(lg, lg2), run_time=0.6)
        for i in range(3):
            self.play(flash(q[i], GOLD, r_max=0.5), run_time=0.35)
        lg3 = T("{4, 5}: phủ đỉnh, mọi cạnh chạm vào", 26, C4).move_to([0, -0.8, 0])
        self.play(FadeIn(lg3), *[Indicate(dots[i], color=C4, scale_factor=1.3) for i in (3, 4)], run_time=0.8)
        for l, (a, b) in zip(gce, GC):
            end = q[3] if 3 in (a, b) else q[4]
            st = q[a] if end is q[b] else q[b]
            d = glow_dot(st, C6, radius=0.05, halo=0.22)
            self.play(MoveAlongPath(d, Line(st, end), remover=True), run_time=0.35)
        K1 = X("{a|S clique trong G} {iff|⇔} {b|S độc lập trong G bù}", 32, cols={"a": GOLD, "b": GOLD})
        K2 = X("{b|S độc lập} {iff|⇔} {c|V − S là phủ đỉnh}", 32, cols={"b": GOLD, "c": C4})
        kk = VGroup(fitw(K1, 8.2), fitw(K2, 8.2)).arrange(DOWN, buff=0.35).move_to([0, -2.4, 0])
        self.play(FadeIn(kk[0]), run_time=0.6)
        self.play(FadeIn(kk[1]), run_time=0.6)
        sb = stmt_box(kk, "Định lý")
        self.play(Create(sb[0]), Create(sb[1]), FadeIn(sb[2]), FadeIn(sb[3]), run_time=0.7)
        chain = ["SAT", "3-SAT", "CLIQUE", "ĐỘC LẬP", "PHỦ ĐỈNH"]
        cm = VGroup()
        for i, s in enumerate(chain):
            cm.add(T(s, 22, spectral(i / 4)))
            if i < 4:
                cm.add(T("→", 22, DIM))
        cm.arrange(RIGHT, buff=0.14)
        fitw(cm, 8.4).move_to([0, -5.2, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=0.2 * RIGHT) for m in cm], lag_ratio=0.25), run_time=1.8)
        for i in range(0, len(cm), 2):
            self.play(flash(cm[i].get_center(), spectral(i / 8), r_max=0.5), run_time=0.3)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rows = [("mỗi chữ → một đỉnh (3k đỉnh)", INK), ("nối hai chữ khác nhóm, không mâu thuẫn", SOFT),
                ("φ thỏa được ⇔ G có clique cỡ k", GOLD), ("kích thước đa thức ⇒ SAT ≤ CLIQUE", MINT),
                ("CLIQUE là NP-đầy đủ", C4)]
        grp = VGroup(*[fitw(T(s, 32, c), 8.2) for s, c in rows]).arrange(DOWN, buff=0.6).move_to([0, 1.8, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.4)
        sb = stmt_box(grp[2], "Định lý")
        self.play(Create(sb[0]), Create(sb[1]), FadeIn(sb[2]), FadeIn(sb[3]), run_time=0.6)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("5 mệnh đề, mỗi mệnh đề 3 chữ", 36, GOLD, y=-3.6), para("bao nhiêu đỉnh? clique cỡ mấy?", 30, INK, y=-4.6))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
