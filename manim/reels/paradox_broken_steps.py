"""Reel paradox-broken-steps (chương 4, bài 04_07 Nghịch lý).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching paradox_broken_steps.py ParadoxBrokenSteps
Các phép biến đổi: a = b -> a² = ab -> a² − b² = ab − b² -> (a + b)(a − b) = b(a − b) -> [chia cho a − b = 0] -> 2 = 1;
Russell R = {x : x ∉ x}, R ∈ R ⇔ R ∉ R, đường chéo đảo màu; Vitali: quay góc vô tỉ, V + q rời nhau, ∑ m = 2π vô lý;
nhóm tự do F₂ = W(a) ∪ a·W(a⁻¹) = W(b) ∪ b·W(b⁻¹) (lõi Banach–Tarski).
Lời dẫn và mốc giây: vo_scripts_paradox_broken_steps.py.
"""
from me_kit import *
from vo_scripts_paradox_broken_steps import BEATS

# kiểm tra số học
a = b = 1
assert a * a == a * b and a * a - b * b == a * b - b * b and (a + b) * (a - b) == b * (a - b) == 0 and a + b != b
# đường chéo
M = np.array([[1, 0, 1, 1, 0], [0, 0, 1, 0, 1], [1, 1, 1, 0, 0], [0, 1, 0, 0, 1], [1, 0, 0, 1, 1]])
D = 1 - np.diag(M)
assert all(any(D[j] != M[i, j] for j in range(5)) for i in range(5))
# quỹ đạo góc vô tỉ không lặp
ang = np.sqrt(2)
pts = np.mod(ang * np.arange(400), 2 * np.pi)
assert len(np.unique(np.round(pts, 9))) == 400
# nhóm tự do: kiểm tra a·W(a⁻¹) = W(a⁻¹) ∪ W(b) ∪ W(b⁻¹) ∪ {e} trên từ độ dài ≤ 5
INV = {"a": "A", "A": "a", "b": "B", "B": "b"}


def words(n):
    out = [""]
    frontier = [""]
    for _ in range(n):
        nf = []
        for w in frontier:
            for c in "aAbB":
                if not w or INV[w[-1]] != c:
                    nf.append(w + c)
        out += nf
        frontier = nf
    return out


def red(w):
    st = []
    for c in w:
        if st and INV[st[-1]] == c:
            st.pop()
        else:
            st.append(c)
    return "".join(st)


WS = set(words(5))
img = {red("a" + w) for w in WS if w.startswith("A")}
target = {w for w in words(4) if not w.startswith("a")}
assert target <= img and all(not w.startswith("a") for w in img)
assert ((-1) * (-1)) == 1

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


DIRS = {"a": RIGHT, "A": LEFT, "b": UP, "B": DOWN}
BR_COL = {"a": C1, "A": C3, "b": C5, "B": C7}


def tree(center, L, depth, first=None, prefix="", skip=None):
    """cây Cayley của F₂: trả về VGroup (cạnh + nút), mỗi phần tử có .first = chữ cái đầu."""
    g = VGroup()

    def rec(p, l, w, d):
        if d == 0:
            return
        for c in "aAbB":
            if w and INV[w[-1]] == c:
                continue
            if not w and skip and c in skip:
                continue
            if not w and first and c != first:
                continue
            q = p + l * DIRS[c]
            col = BR_COL[(w + c)[0]]
            ln = Line(p, q, stroke_width=max(1.0, 3.2 * l / L), color=col)
            g.add(ln)
            g.add(Dot(q, radius=max(0.018, 0.05 * l / L), color=col))
            rec(q, l / 2, w + c, d - 1)

    rec(np.array(center, float), L, prefix, depth)
    return g


class ParadoxBrokenSteps(BeatScene):
    TITLE = "Nghịch lý: tìm bước bị gãy"
    VO = {n: s for _, n, s in BEATS}

    def construct(self):
        # ---------- hook: 2 = 1 ----------
        e = self.beat("hook")
        self.cap("“Chứng minh” 2 = 1")
        specs = ["{l|a} {eq|=} {r|b}",
                 "{l|a²} {eq|=} {r|ab}",
                 "{l|a² − b²} {eq|=} {r|ab − b²}",
                 "{l|(a + b)}{d1|(a − b)} {eq|=} {r|b}{d2|(a − b)}",
                 "{l|a + b} {eq|=} {r|b}",
                 "{l|2b} {eq|=} {r|b}",
                 "{l|2} {eq|=} {r|1}"]
        tags = ["cho", "nhân với a", "trừ b²", "phân tích", "chia cho (a − b)", "a = b", "chia cho b"]
        ys = [5.0, 4.0, 3.0, 2.0, 1.0, 0.0, -1.0]
        rows = []
        for i, (s, tg, y) in enumerate(zip(specs, tags, ys)):
            row = X(s, 40, cols={"l": INK, "r": INK}).move_to([0.6, y, 0])
            tl = T(tg, 22, SOFT, slant=ITALIC).move_to([-3.2, y, 0])
            if i == 0:
                self.play(FadeIn(row), FadeIn(tl), run_time=0.6)
            else:
                prev = rows[-1][0]
                self.play(TransformFromCopy(prev, row), FadeIn(tl), run_time=0.9)
            rows.append((row, tl))
            self.wait(0.25)
        self.play(rows[-1][0].animate.set_color(RED), flash(rows[-1][0].get_center(), RED), run_time=0.7)
        q = T("sai ở đâu?", 40, RED).move_to([0, -2.6, 0])
        self.play(FadeIn(q, scale=1.2), run_time=0.5)
        self.hold(e)
        self.play(FadeOut(q), run_time=0.3)

        # ---------- bug ----------
        e = self.beat("bug")
        self.cap("Thử a = b = 1")
        r3 = rows[3][0]
        num = X("{l|(1 + 1)}{d1|(1 − 1)} {eq|=} {r|1}{d2|(1 − 1)}", 40).move_to([0.6, -2.4, 0])
        self.play(TransformFromCopy(r3, num), run_time=1.0)
        num2 = X("{l|2}{x|·}{d1|0} {eq|=} {r|1}{x2|·}{d2|0}", 46, cols={"d1": RED, "d2": RED}).move_to([0.6, -3.5, 0])
        self.play(TransformFromCopy(num, num2), run_time=0.9)
        ok = T("đúng: 0 = 0", 28, MINT).move_to([0.6, -4.4, 0])
        self.play(FadeIn(ok), run_time=0.4)
        b1 = hl_box(rows[4][1], RED)
        self.play(Create(b1), Create(hl_box(r3["d1"], RED)), Create(hl_box(r3["d2"], RED)), run_time=0.7)
        cross = Line(rows[4][0].get_left() + LEFT * 0.2, rows[4][0].get_right() + RIGHT * 0.2, color=RED, stroke_width=6)
        self.play(Create(cross), run_time=0.5)
        for rr, _ in rows[5:]:
            self.play(rr.animate.set_opacity(0.25), run_time=0.25)
        S = X("{a|chỉ chia được cho số} {b|khác 0}", 38, cols={"b": GOLD}).move_to([0, -5.7, 0])
        self.play(FadeIn(S), run_time=0.5)
        show_box(self, stmt_box(S, "Quy tắc"))
        self.hold(e)
        self.clear_stage()

        # ---------- Russell ----------
        e = self.beat("russell")
        self.cap("Russell: R = tập mọi tập không chứa chính nó")
        R0 = X("{R|R} {eq|=} {s|{ x : x ∉ x }}", 50, cols={"R": GOLD}).move_to([0, 4.6, 0])
        self.play(FadeIn(R0), run_time=0.7)
        Q = X("{R|R ∈ R} {q|?}", 46, cols={"q": RED}).move_to([0, 3.2, 0])
        self.play(FadeIn(Q), run_time=0.5)
        # vòng lặp hai trạng thái
        yes = X("{a|R ∈ R} {ar|⇒} {b|R ∉ R}", 42, cols={"b": RED}).move_to([0, 1.6, 0])
        no = X("{a|R ∉ R} {ar|⇒} {b|R ∈ R}", 42, cols={"b": RED}).move_to([0, 0.2, 0])
        self.play(FadeIn(yes), FadeIn(step_tag("theo định nghĩa của R", 1.0, SOFT, 22)), run_time=0.7)
        self.play(FadeIn(no), FadeIn(step_tag("R thỏa điều kiện x ∉ x", -0.4, SOFT, 22)), run_time=0.7)
        loop = CurvedArrow(yes.get_right() + RIGHT * 0.3, no.get_right() + RIGHT * 0.3, angle=-1.6, color=RED)
        loop2 = CurvedArrow(no.get_left() + LEFT * 0.3, yes.get_left() + LEFT * 0.3, angle=-1.6, color=RED)
        self.play(Create(loop), Create(loop2), run_time=0.8)
        dot = glow_dot(yes.get_right() + RIGHT * 0.3, RED, radius=0.07, halo=0.3)
        for _ in range(2):
            self.play(MoveAlongPath(dot, loop), run_time=0.7)
            self.play(MoveAlongPath(dot, loop2), run_time=0.7)
        self.remove(dot)
        C = X("{a|R ∈ R} {iff|⇔} {b|R ∉ R}", 50, cols={"a": RED, "b": RED}).move_to([0, -2.4, 0])
        self.play(FadeIn(C), run_time=0.5)
        show_box(self, stmt_box(C, "Mâu thuẫn", RED))
        self.hold(e)
        self.clear_stage()

        # ---------- đường chéo ----------
        e = self.beat("diagonal")
        self.cap("Đảo đường chéo: dòng mới khác mọi dòng")
        cs = 0.8
        x0, y0 = -2.0, 4.4
        cells = VGroup()
        for i in range(5):
            for j in range(5):
                sq = Square(cs * 0.92, stroke_width=0, fill_color=MINT if M[i, j] else "#2a3050", fill_opacity=0.85).move_to([x0 + j * cs, y0 - i * cs, 0])
                cells.add(sq)
        rl = VGroup(*[T("A%d" % (i + 1), 24, SOFT).move_to([x0 - 0.8, y0 - i * cs, 0]) for i in range(5)])
        cl = VGroup(*[T("A%d" % (j + 1), 22, DIM).move_to([x0 + j * cs, y0 + 0.65, 0]) for j in range(5)])
        self.play(FadeIn(rl), FadeIn(cl), LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.03), run_time=1.4)
        self.play(FadeIn(T("xanh: dòng chứa cột", 22, MINT).move_to([0, y0 - 4.6, 0])), run_time=0.4)
        diag = [cells[i * 5 + i] for i in range(5)]
        self.play(*[Create(hl_box(d, GOLD, buff=0.03)) for d in diag], run_time=0.8)
        ny = y0 - 5 * cs - 1.3
        newrow = VGroup()
        for j in range(5):
            src = cells[j * 5 + j].copy()
            tgt = Square(cs * 0.92, stroke_width=0, fill_color=MINT if D[j] else "#2a3050", fill_opacity=0.85).move_to([x0 + j * cs, ny, 0])
            self.play(Transform(src, tgt), run_time=0.45)
            newrow.add(src)
        self.play(FadeIn(T("R", 30, GOLD).move_to([x0 - 0.8, ny, 0])), run_time=0.3)
        for i in range(5):
            bi = hl_box(VGroup(cells[i * 5 + i], newrow[i]), RED, buff=0.04)
            self.play(Create(bi), run_time=0.35)
            self.play(FadeOut(bi), run_time=0.2)
        Z1 = X("{a|R khác dòng A_{i}} {at|tại ô} {b|(i, i)}", 34, cols={"b": GOLD}).move_to([0, ny - 1.1, 0])
        self.play(FadeIn(Z1), run_time=0.5)
        Z2 = X("{a|không có tập của mọi tập}", 36, cols={"a": GOLD}).move_to([0, ny - 2.3, 0])
        self.play(FadeIn(Z2), run_time=0.5)
        show_box(self, stmt_box(Z2, "Định lý"))
        self.play(FadeIn(step_tag("tiên đề tách: chỉ lọc từ một tập đã có", ny - 3.3, SOFT, 24)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- Vitali ----------
        e = self.beat("vitali")
        self.cap("Quay mãi một góc vô tỉ: không bao giờ trùng")
        cc = np.array([0, 2.6, 0])
        rr = 2.3
        circ = Circle(rr, stroke_color=DIM, stroke_width=2).move_to(cc)
        self.play(Create(circ), run_time=0.6)
        orbit = VGroup()
        for k in range(60):
            t = pts[k]
            p = cc + rr * np.array([np.cos(t), np.sin(t), 0])
            d = Dot(p, radius=0.05, color=spectral(k / 60))
            orbit.add(d)
            if k < 12:
                self.play(FadeIn(d, scale=2), flash(p, spectral(k / 60), r_max=0.3), run_time=0.35)
        self.play(LaggedStart(*[FadeIn(d, scale=2) for d in orbit[12:]], lag_ratio=0.05), run_time=2.0)
        dense = VGroup(*[Dot(cc + rr * np.array([np.cos(t), np.sin(t), 0]), radius=0.025, color=SOFT) for t in pts[60:400]])
        self.play(FadeIn(dense), run_time=0.8)
        V1 = X("{a|x ∼ y} {iff|⇔} {b|x − y hữu tỉ}", 40, cols={"b": GOLD}).move_to([0, EQ1, 0])
        self.play(FadeIn(V1), run_time=0.5)
        V2 = X("{a|chọn một điểm mỗi lớp} {ar|→} {b|tập V}", 36, cols={"b": GOLD}).move_to([0, EQ2, 0])
        self.play(FadeIn(V2), FadeIn(step_tag("cần tiên đề chọn", EQ3, RED, 24)), run_time=0.6)
        self.hold(e)
        self.clear_stage(keep=[circ])

        # ---------- Vitali 2 ----------
        e = self.beat("vitali2")
        self.cap("Đếm được bản sao rời nhau phủ kín đường tròn")
        rng = np.random.RandomState(3)
        vt = np.sort(rng.rand(14) * 2 * np.pi / 7)
        copies = VGroup()
        for q in range(7):
            g = VGroup(*[Dot(cc + rr * np.array([np.cos(t + 2 * np.pi * q / 7), np.sin(t + 2 * np.pi * q / 7), 0]), radius=0.06, color=spectral_n(q, 7)) for t in vt])
            copies.add(g)
            self.play(FadeIn(g, scale=1.5), run_time=0.45)
        self.play(FadeIn(T("V, V + q₁, V + q₂, …", 26, SOFT).move_to(cc)), run_time=0.4)
        W1 = X("{s|m + m + m + …} {eq|=} {c|2π}", 44, cols={"c": GOLD}).move_to([0, EQ1, 0])
        self.play(FadeIn(W1), run_time=0.6)
        W2 = X("{a|m = 0} {ar|⇒} {s|tổng = 0}", 38, cols={"s": RED}).move_to([0, EQ2, 0])
        W3 = X("{a|m > 0} {ar|⇒} {s|tổng = ∞}", 38, cols={"s": RED}).move_to([0, EQ3, 0])
        self.play(FadeIn(W2), run_time=0.5)
        self.play(FadeIn(W3), run_time=0.5)
        W4 = X("{a|V không có độ dài}", 40, cols={"a": GOLD}).move_to([0, EQ4 - 0.2, 0])
        self.play(FadeIn(W4), run_time=0.5)
        show_box(self, stmt_box(W4, "Định lý Vitali"))
        self.hold(e)
        self.clear_stage()

        # ---------- nhóm tự do ----------
        e = self.beat("free")
        self.cap("Cây của nhóm tự do: bốn nhánh theo chữ đầu")
        c0 = np.array([0, 2.4, 0])
        L = 1.6
        full = tree(c0, L, 5)
        root = glow_dot(c0, WHITE, radius=0.07, halo=0.25)
        self.play(FadeIn(root), Create(full), run_time=2.4)
        labs = VGroup(*[T(s, 26, BR_COL[k]).move_to(c0 + 2.9 * DIRS[k] + (0.3 * UP if k in "aA" else 0.45 * RIGHT)) for k, s in [("a", "W(a)"), ("A", "W(a⁻¹)"), ("b", "W(b)"), ("B", "W(b⁻¹)")]])
        self.play(FadeIn(labs), run_time=0.5)
        self.wait(0.6)
        self.play(FadeOut(full), FadeOut(labs), run_time=0.4)
        Wa = tree(c0, L, 5, first="a")
        WA = tree(c0, L, 5, first="A")
        self.play(Create(Wa), Create(WA), run_time=1.0)
        self.play(FadeIn(T("W(a)", 26, BR_COL["a"]).move_to(c0 + 2.6 * RIGHT + 0.5 * UP)), FadeIn(T("W(a⁻¹)", 26, BR_COL["A"]).move_to(c0 + 2.6 * LEFT + 0.5 * UP)), run_time=0.4)
        # a · W(a⁻¹): chữ đầu a⁻¹ bị triệt tiêu -> phình thành mọi thứ trừ W(a)
        F1 = X("{a|a}{dot|·}{A|a^{−1}w} {eq|=} {w|w}", 44, cols={"a": BR_COL["a"], "A": BR_COL["A"]}).move_to([0, EQ1 + 0.2, 0])
        self.play(FadeIn(F1), run_time=0.5)
        self.play(Create(hl_box(F1["A"], RED)), run_time=0.4)
        self.play(WA.animate.shift(RIGHT * L).scale(2, about_point=c0), Wa.animate.set_opacity(0.25), run_time=2.2)
        F2 = X("{a|a·W(a^{−1})} {eq|=} {r|mọi từ không bắt đầu bằng a}", 32, cols={"a": BR_COL["A"]}).move_to([0, EQ2 + 0.1, 0])
        fitw(F2, 8.4).move_to([0, EQ2 + 0.1, 0])
        self.play(FadeIn(F2), run_time=0.5)
        self.play(Wa.animate.set_opacity(1), run_time=0.6)
        F3 = X("{F|F₂} {eq|=} {a|W(a)} {u|∪} {b|a·W(a^{−1})}", 42, cols={"a": BR_COL["a"], "b": BR_COL["A"]}).move_to([0, EQ3, 0])
        self.play(FadeIn(F3), run_time=0.5)
        F4 = X("{F|F₂} {eq|=} {a|W(b)} {u|∪} {b|b·W(b^{−1})}", 42, cols={"a": BR_COL["b"], "b": BR_COL["B"]}).move_to([0, EQ4 - 0.1, 0])
        self.play(FadeIn(F4), run_time=0.5)
        show_box(self, stmt_box(VGroup(F3, F4), "Phân đôi"))
        self.hold(e)
        self.clear_stage()

        # ---------- Banach–Tarski ----------
        e = self.beat("bt")
        self.cap("Banach–Tarski: một quả cầu thành hai")
        ball = Circle(1.5, stroke_color=SOFT, stroke_width=3, fill_color=C4, fill_opacity=0.25).move_to([0, 3.0, 0])
        self.play(DrawBorderThenFill(ball), run_time=0.9)
        pieces = VGroup(*[AnnularSector(inner_radius=0, outer_radius=1.5, angle=PI / 2.5, start_angle=k * TAU / 5, fill_color=spectral_n(k, 5), fill_opacity=0.55, stroke_width=1, stroke_color=BLACK).move_arc_center_to([0, 3.0, 0]) for k in range(5)])
        self.play(FadeIn(pieces), FadeOut(ball), run_time=0.6)
        self.play(*[p.animate.shift(0.4 * np.array([np.cos((k + 0.5) * TAU / 5), np.sin((k + 0.5) * TAU / 5), 0])) for k, p in enumerate(pieces)], run_time=0.7)
        b1 = Circle(1.2, stroke_color=SOFT, stroke_width=3, fill_color=C4, fill_opacity=0.25).move_to([-2.0, -0.6, 0])
        b2 = b1.copy().move_to([2.0, -0.6, 0])
        self.play(Rotate(pieces[0], PI / 3), Rotate(pieces[3], -PI / 4), run_time=0.8)
        self.play(ReplacementTransform(VGroup(pieces[0], pieces[1]), b1), ReplacementTransform(VGroup(pieces[2], pieces[3], pieces[4]), b2), run_time=1.6)
        self.play(flash(b1.get_center(), GOLD), flash(b2.get_center(), GOLD), run_time=0.6)
        B1 = X("{a|chỉ dùng phép quay và tịnh tiến}", 32, cols={"a": SOFT}).move_to([0, EQ2 - 0.4, 0])
        B2 = X("{a|các mảnh không đo được thể tích}", 36, cols={"a": GOLD}).move_to([0, EQ3 - 0.4, 0])
        self.play(FadeIn(B1), run_time=0.5)
        self.play(FadeIn(B2), run_time=0.5)
        show_box(self, stmt_box(B2, "Chú ý"))
        self.play(FadeIn(step_tag("cần tiên đề chọn; không mâu thuẫn logic", EQ4 - 0.6, DIM, 24)), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt: mỗi nghịch lý, một bước bị gãy")
        rows_ = [("2 = 1: chia cho a − b = 0", RED), ("Russell: mọi tính chất đều tạo tập?", SOFT),
                 ("Vitali: mọi tập đều có độ dài?", C4), ("Banach–Tarski: mọi tập đều có thể tích?", MINT),
                 ("bước “hiển nhiên” cần được kiểm tra", GOLD)]
        grp = VGroup(*[fitw(T(s, 32, c), 7.6) for s, c in rows_]).arrange(DOWN, buff=0.65).move_to([0, 1.8, 0])
        for r_ in grp:
            self.play(FadeIn(r_, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[4], "Bài học"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn: bước nào sai?")
        qz = fitw(T("−1 = (√−1)² = √((−1)(−1)) = √1 = 1", 34, GOLD), 8.2).move_to([0, -4.0, 0])
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(1.0)
