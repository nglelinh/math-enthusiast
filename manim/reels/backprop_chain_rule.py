"""Reel backprop-chain-rule (chương 6, bài 06_02 Toán học của AI).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching backprop_chain_rule.py BackpropChainRule
Mạng nhỏ: a = w1·x + b1, h = a², y = w2·h, L = (y − t)².  Lượt chạy tiến rồi lượt chạy ngược:
∂L/∂w1 = 1,6·0,8·3·2 = 7,68;  kiểm tra bằng sai phân; chi phí n+1 lượt so với ~3 lượt.
Lời dẫn và mốc giây: vo_scripts_backprop_chain_rule.py.
"""
from fractions import Fraction as Fr
from me_kit import *
from me_boxes import stmt_box, show_box
from vo_scripts_backprop_chain_rule import BEATS

# ---- kiểm chứng bằng phân số ----
def net(x, w1, b1, w2, t):
    a = w1 * x + b1
    h = a * a
    y = w2 * h
    L = (y - t) ** 2
    return a, h, y, L

def grads(x, w1, b1, w2, t):
    a, h, y, L = net(x, w1, b1, w2, t)
    dy = 2 * (y - t)
    dw2 = dy * h
    dh = dy * w2
    da = dh * 2 * a
    return dy, dh, da, da * x, da, dw2

X0, W1, B1, W2, TT = Fr(2), Fr(1), Fr(-1, 2), Fr(4, 5), Fr(1)
A_, H_, Y_, L_ = net(X0, W1, B1, W2, TT)
assert (A_, H_, Y_, L_) == (Fr(3, 2), Fr(9, 4), Fr(9, 5), Fr(16, 25))
DY, DH, DA, DW1, DB1, DW2 = grads(X0, W1, B1, W2, TT)
assert (DY, DH, DA, DW1, DB1, DW2) == (Fr(8, 5), Fr(32, 25), Fr(96, 25), Fr(192, 25), Fr(96, 25), Fr(18, 5))
assert float(DW1) == 7.68 and float(DA) == 3.84 and float(DW2) == 3.6
eps = 1e-6
fd = lambda i: (net(2.0, *[(1.0, -0.5, 0.8)[k] + (eps if k == i else 0) for k in range(3)], 1.0)[3] - float(L_)) / eps
assert abs(fd(0) - 7.68) < 1e-4 and abs(fd(1) - 3.84) < 1e-4 and abs(fd(2) - 3.6) < 1e-4
eps3 = 0.001
def _L(v):
    return net(2.0, *v, 1.0)[3]
def _cd(i):
    up = [1.0, -0.5, 0.8]; dn = [1.0, -0.5, 0.8]
    up[i] += eps3; dn[i] -= eps3
    return (_L(up) - _L(dn)) / (2 * eps3)
fd3 = [_cd(i) for i in range(3)]
assert [round(v, 2) for v in fd3] == [7.68, 3.84, 3.6], fd3
# gradient descent
ETA = Fr(1, 100)
th = [W1, B1, W2]
LS = [float(L_)]
for _ in range(6):
    g = grads(X0, *th, TT)
    th = [th[0] - ETA * g[3], th[1] - ETA * g[4], th[2] - ETA * g[5]]
    LS.append(float(net(X0, *th, TT)[3]))
assert all(LS[i + 1] < LS[i] for i in range(6)) and LS[-1] < 0.01, LS
# câu đố
Z = grads(X0, W1, B1, Fr(1, 2), TT)
assert Z[3] == Fr(3, 4) and Z[4] == Fr(3, 8)

def vn(v):
    return ("%g" % v).replace(".", ",").replace("-", "−")

YS = {"x": 4.4, "a": 2.9, "h": 1.4, "y": -0.1, "L": -1.6}
NX = -1.0


class BackpropChainRule(BeatScene):
    TITLE = "Backpropagation = quy tắc chuỗi"
    VO = {n: s for _, n, s in BEATS}

    def node(self, key, label, color):
        c = Circle(radius=0.38, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.15).move_to([NX, YS[key], 0])
        t = T(label, 30, INK).move_to(c)
        return VGroup(c, t)

    def param(self, label, y, color):
        r = RoundedRectangle(corner_radius=0.08, width=1.9, height=0.55, stroke_color=color, stroke_width=2, fill_color=color, fill_opacity=0.12).move_to([-3.3, y, 0])
        t = T(label, 24, INK).move_to(r)
        return VGroup(r, t)

    def build_graph(self):
        nodes = {"x": self.node("x", "x", C2), "a": self.node("a", "a", C3), "h": self.node("h", "h", C4),
                 "y": self.node("y", "y", C5), "L": self.node("L", "L", RED)}
        edges = VGroup()
        keys = ["x", "a", "h", "y", "L"]
        arrs = {}
        for k1, k2 in zip(keys[:-1], keys[1:]):
            ar = Arrow([NX, YS[k1] - 0.4, 0], [NX, YS[k2] + 0.4, 0], buff=0, stroke_width=3, color=DIM, max_tip_length_to_length_ratio=0.35)
            arrs[(k1, k2)] = ar
            edges.add(ar)
        w1 = self.param("w₁ = 1", YS["a"] + 0.35, C6)
        b1 = self.param("b₁ = −0,5", YS["a"] - 0.35, C6)
        w2 = self.param("w₂ = 0,8", YS["y"], C6)
        tt = self.param("t = 1", YS["L"], GOLD)
        pe = VGroup(*[Arrow(p[0].get_right(), [NX - 0.4, yy, 0], buff=0.05, stroke_width=2.5, color=DIM, max_tip_length_to_length_ratio=0.3)
                      for p, yy in [(w1, YS["a"] + 0.2), (b1, YS["a"] - 0.2), (w2, YS["y"]), (tt, YS["L"])]])
        return nodes, edges, arrs, (w1, b1, w2, tt), pe

    def construct(self):
        # ---------- hook: đi xuống dốc ----------
        e = self.beat("hook")
        self.cap("Đi xuống dốc cần gradient")
        ax = Axes(x_range=[-0.2, 4.4, 1], y_range=[-0.3, 4.3, 1], x_length=7.2, y_length=5.0,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, 2.2, 0])
        self.play(Create(ax), run_time=0.7)
        f = lambda x: 0.5 * (x - 2.2) ** 2 + 0.3
        curve = ax.plot(f, x_range=[0.0, 4.2, 0.05], color=SOFT, stroke_width=5)
        self.play(Create(curve), run_time=1.0)
        self.play(FadeIn(T("L(θ)", 30, SOFT).move_to(ax.c2p(3.9, 3.7))), FadeIn(T("θ", 28, SOFT).move_to(ax.c2p(4.3, -0.05) + 0.3 * DOWN)), run_time=0.4)
        th_ = 0.5
        dot = glow_dot(ax.c2p(th_, f(th_)), GOLD, radius=0.13, halo=0.4)
        self.play(FadeIn(dot, scale=0.3), run_time=0.5)
        pos = th_
        for k in range(4):
            g = (pos - 2.2)
            new = pos - 0.8 * g
            tg = Line(ax.c2p(pos - 0.6, f(pos) - 0.6 * g), ax.c2p(pos + 0.6, f(pos) + 0.6 * g), color=RED, stroke_width=3)
            self.play(Create(tg), run_time=0.4)
            self.play(dot.animate.move_to(ax.c2p(new, f(new))), FadeOut(tg), run_time=0.7)
            pos = new
        U1 = X("{a|θ} {m|←} {b|θ − η·∇L(θ)}", 54, cols={"b": GOLD}).move_to([0, -1.6, 0])
        self.play(FadeIn(U1), run_time=0.7)
        self.play(FadeIn(T("mô hình lớn: 10⁹ tham số ⇒ 10⁹ đạo hàm riêng", 28, RED).move_to([0, -3.0, 0])), run_time=0.6)
        self.play(FadeIn(T("làm sao tính nhanh?", 34, GOLD).move_to([0, -4.2, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- chạy tiến ----------
        e = self.beat("forward")
        self.cap("Lượt chạy tiến: tính giá trị")
        nodes, edges, arrs, params, pe = self.build_graph()
        self.play(FadeIn(nodes["x"], scale=0.5), run_time=0.4)
        self.play(FadeIn(VGroup(*params)), FadeIn(pe), run_time=0.8)
        vals = {}
        fv = [("x", "x = 2", C2), ("a", "a = w₁x + b₁ = 1,5", C3), ("h", "h = a² = 2,25", C4), ("y", "y = w₂h = 1,8", C5), ("L", "L = (y − t)² = 0,64", RED)]
        keys = ["x", "a", "h", "y", "L"]
        for i, (k, s, c) in enumerate(fv):
            if i > 0:
                self.play(Create(arrs[(keys[i - 1], k)]), FadeIn(nodes[k], scale=0.5), run_time=0.5)
            tx = fitw(T(s, 28, c), 3.7).move_to([2.4, YS[k] + 0.2, 0])
            self.play(FadeIn(tx, shift=0.15 * RIGHT), flash(np.array([NX, YS[k], 0]), c), run_time=0.7)
            vals[k] = tx
        self.hold(e)
        self.fw = (nodes, edges, arrs, params, pe, vals)

        # ---------- đạo hàm cục bộ ----------
        e = self.beat("local")
        self.cap("Đạo hàm cục bộ trên từng mũi tên")
        nodes, edges, arrs, params, pe, vals = self.fw
        loc = {}
        specs = [(("y", "L"), "∂L/∂y = 2(y − t) = 1,6", RED), (("h", "y"), "∂y/∂h = w₂ = 0,8", C5), (("a", "h"), "∂h/∂a = 2a = 3", C4)]
        for (k1, k2), s, c in specs:
            ym = (YS[k1] + YS[k2]) / 2
            lb = fitw(T(s, 24, GOLD), 3.5).move_to([2.4, ym + 0.0, 0])
            self.play(FadeIn(lb, shift=0.1 * UP), Indicate(arrs[(k1, k2)], color=GOLD, scale_factor=1.0), run_time=0.8)
            loc[(k1, k2)] = lb
        for k, s in [("a", "∂a/∂w₁ = x = 2,  ∂a/∂b₁ = 1"), ("y", "∂y/∂w₂ = h = 2,25")]:
            pass
        self.play(FadeIn(fitw(T("mỗi cái chỉ dính 2 nút kề nhau", 28, MINT), 8.0).move_to([0, -3.2, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("∂a/∂w₁ = x = 2,  ∂a/∂b₁ = 1,  ∂y/∂w₂ = h = 2,25", 24, SOFT), 8.3).move_to([0, -4.2, 0])), run_time=0.6)
        self.hold(e)
        self.fw = (nodes, edges, arrs, params, pe, vals, loc)

        # ---------- chạy ngược ----------
        e = self.beat("backward")
        self.cap("Lượt chạy ngược: nhân dần các đạo hàm")
        nodes, edges, arrs, params, pe, vals, loc = self.fw
        self.play(*[FadeOut(m) for m in self.fw[6].values()], FadeOut(self.mobjects[-1]) if False else FadeOut(Mobject()), run_time=0.3)
        self.clear_stage(keep=[*nodes.values(), edges, *params, pe, *vals.values()], rt=0.4)
        gr = {}
        gspec = [("L", "∂L/∂L = 1", RED), ("y", "∂L/∂y = 1,6", C5), ("h", "∂L/∂h = 1,6 · 0,8 = 1,28", C4), ("a", "∂L/∂a = 1,28 · 3 = 3,84", C3)]
        for k, s, c in gspec:
            tx = fitw(T(s, 26, RED), 3.7).move_to([2.4, YS[k] - 0.35, 0])
            gr[k] = tx
        self.play(FadeIn(gr["L"]), run_time=0.4)
        for (k1, k2) in [("y", "L"), ("h", "y"), ("a", "h")]:
            arr = Arrow([NX + 0.25, YS[k2] + 0.4, 0], [NX + 0.25, YS[k1] - 0.4, 0], buff=0, stroke_width=4, color=RED, max_tip_length_to_length_ratio=0.35)
            self.play(Create(arr), FadeIn(gr[k1], shift=0.15 * DOWN), flash(np.array([NX, YS[k1], 0]), RED), run_time=0.9)
        pg = [("∂L/∂w₁ = 3,84 · 2 = 7,68", YS["a"] + 0.35, GOLD), ("∂L/∂b₁ = 3,84 · 1 = 3,84", YS["a"] - 0.35, GOLD), ("∂L/∂w₂ = 1,6 · 2,25 = 3,6", YS["y"], GOLD)]
        self.play(FadeIn(fitw(T("(w₁: 7,68   b₁: 3,84   w₂: 3,6)", 28, GOLD), 8.0).move_to([0, -3.3, 0])), run_time=0.6)
        for s, yy, c in pg:
            pass
        G1 = X("{a|∂L/∂w₁} {eq|=} {b|7,68}", 46, cols={"a": GOLD, "b": GOLD}).move_to([0, -4.4, 0])
        self.play(FadeIn(G1), run_time=0.6)
        self.hold(e)
        self.bk = (nodes, edges, arrs, params, pe, vals, gr)
        self.clear_stage()

        # ---------- quy tắc chuỗi ----------
        e = self.beat("chain")
        self.cap("Quy tắc chuỗi: nhân dọc đường đi")
        C0 = X("{a|∂L/∂w₁} {eq|=} {b|∂L/∂y} {m1|·} {c|∂y/∂h} {m2|·} {d|∂h/∂a} {m3|·} {f|∂a/∂w₁}", 36, cols={"b": RED, "c": C5, "d": C4, "f": C3}).move_to([0, 4.0, 0])
        fitw(C0, 8.4).move_to([0, 4.0, 0])
        self.play(FadeIn(C0), run_time=1.0)
        C1_ = X("{a|∂L/∂w₁} {eq|=} {b|1,6} {m1|·} {c|0,8} {m2|·} {d|3} {m3|·} {f|2}", 52, cols={"b": RED, "c": C5, "d": C4, "f": C3}).move_to([0, 1.8, 0])
        C0b = C0.copy(); self.add(C0b)
        self.play(FadeIn(step_tag("thay đạo hàm cục bộ bằng số", 3.0, SOFT, 26)), run_time=0.3)
        morph(self, C0b, C1_, hl=["b", "c", "d", "f"], rt=1.4)
        C2_ = X("{a|∂L/∂w₁} {eq|=} {b|7,68}", 62, cols={"b": GOLD}).move_to([0, -0.6, 0])
        C1b = C1_.copy(); self.add(C1b)
        self.play(FadeIn(step_tag("nhân lại", 0.7, SOFT, 26)), run_time=0.3)
        morph(self, C1b, C2_, hl=["b"], rt=1.2)
        show_box(self, stmt_box(C2_, "Quy tắc chuỗi"))
        self.play(FadeIn(fitw(T("tích dở dang 1,6·0,8 và 1,6·0,8·3 được dùng lại", 28, MINT), 8.2).move_to([0, -2.6, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("cho w₁ và b₁: không tính lại từ đầu", 28, MINT), 8.2).move_to([0, -3.5, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- kiểm tra ----------
        e = self.beat("check")
        self.cap("Kiểm tra bằng cách nhích thử")
        XS = [-2.6, 0.2, 3.0]
        def trow(cells, y, cols, size=30):
            return VGroup(*[fitw(T(c, size, col), 2.7).move_to([x, y, 0]) for c, x, col in zip(cells, XS, cols)])
        hdr = trow(["tham số", "backprop", "nhích ±0,001"], 4.2, [SOFT, GOLD, MINT], 28)
        self.play(FadeIn(hdr), run_time=0.5)
        rows = [("w₁", "7,68", ("%.2f" % fd3[0]).replace(".", ",")), ("b₁", "3,84", ("%.2f" % fd3[1]).replace(".", ",")), ("w₂", "3,6", ("%.2f" % fd3[2]).replace(".", ","))]
        for i, (p, a, b) in enumerate(rows):
            r = trow([p, a, b], 3.0 - 1.1 * i, [INK, GOLD, MINT], 34)
            self.play(FadeIn(r, shift=0.1 * UP), run_time=0.6)
        CH = X("{a|L(w₁ + 0,001) − L(w₁ − 0,001)}{b|/}{c|0,002} {eq|≈} {d|7,68}", 38, cols={"d": MINT}).move_to([0, -0.8, 0])
        fitw(CH, 8.3).move_to([0, -0.8, 0])
        self.play(FadeIn(CH), run_time=0.8)
        self.play(FadeIn(fitw(T("khớp tới 2 chữ số thập phân: quy tắc chuỗi là chính xác", 30, MINT), 8.3).move_to([0, -2.4, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("(sai khác rất nhỏ chỉ do bước nhích hữu hạn)", 26, DIM), 8.3).move_to([0, -3.3, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- chi phí ----------
        e = self.beat("cost")
        self.cap("Chi phí: n + 1 lượt hay khoảng 3 lượt?")
        def passes(n, y, color, label):
            g = VGroup(*[Square(0.34, stroke_color=color, stroke_width=2, fill_color=color, fill_opacity=0.35).move_to([-3.6 + 0.42 * k, y, 0]) for k in range(n)])
            return g
        T1 = T("nhích từng tham số", 30, RED).move_to([0, 4.4, 0])
        self.play(FadeIn(T1), run_time=0.4)
        nv = passes(10, 3.5, RED, "")
        self.play(LaggedStart(*[FadeIn(s, scale=0.4) for s in nv], lag_ratio=0.1), run_time=1.2)
        dd = T("… (n + 1 lượt chạy tiến)", 28, RED).move_to([0.0, 2.8, 0])
        self.play(FadeIn(dd), run_time=0.4)
        T2 = T("backprop", 30, MINT).move_to([0, 1.4, 0])
        self.play(FadeIn(T2), run_time=0.4)
        fwb = passes(1, 0.5, C2, "")
        bwb = VGroup(*[Square(0.34, stroke_color=RED, stroke_width=2, fill_color=RED, fill_opacity=0.35).move_to([-3.6 + 0.42 * (k + 1), 0.5, 0]) for k in range(2)])
        self.play(FadeIn(fwb), FadeIn(bwb), run_time=0.7)
        self.play(FadeIn(T("1 tiến + 1 ngược ≈ 3 lượt", 28, MINT).move_to([0, -0.2, 0])), run_time=0.5)
        TB = []
        for n, a, b in [(10, "11", "≈ 3"), (1000, "1001", "≈ 3"), (10 ** 9, "10⁹ + 1", "≈ 3")]:
            pass
        tab = VGroup()
        ys_ = [-1.6, -2.7, -3.8]
        for (nn, a, b), yy in zip([("n = 10", "11", "≈ 3"), ("n = 1000", "1001", "≈ 3"), ("n = 10⁹", "10⁹ + 1", "≈ 3")], ys_):
            tab.add(VGroup(T(nn, 30, SOFT).move_to([-3.0, yy, 0]), T(a, 30, RED).move_to([0.0, yy, 0]), T(b, 30, MINT).move_to([3.0, yy, 0])))
        self.play(LaggedStart(*[FadeIn(t) for t in tab], lag_ratio=0.3), run_time=1.5)
        self.play(FadeIn(VGroup(T("số tham số", 24, DIM).move_to([-3.0, -1.0, 0]), T("nhích", 24, RED).move_to([0.0, -1.0, 0]), T("backprop", 24, MINT).move_to([3.0, -1.0, 0]))), run_time=0.4)
        self.hold(e)
        self.clear_stage()

        # ---------- đi xuống ----------
        e = self.beat("descent")
        self.cap("Dùng gradient để đi xuống")
        U2 = X("{a|w₁} {m|←} {b|w₁ − η·∂L/∂w₁} {eq|=} {c|1 − 0,01·7,68} {eq2|=} {d|0,9232}", 38, cols={"d": GOLD}).move_to([0, 4.3, 0])
        fitw(U2, 8.4).move_to([0, 4.3, 0])
        self.play(FadeIn(U2), run_time=0.9)
        ax = Axes(x_range=[-0.3, 6.6, 1], y_range=[-0.05, 0.75, 0.25], x_length=7.0, y_length=4.2,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False, "include_numbers": False}).move_to([0, 1.2, 0])
        self.play(Create(ax), FadeIn(T("lần lặp", 24, SOFT).move_to(ax.c2p(6.2, 0) + 0.4 * DOWN)), FadeIn(T("L", 28, SOFT).move_to(ax.c2p(0, 0.72) + 0.4 * LEFT)), run_time=0.6)
        prev = None
        dots = VGroup()
        for i, v in enumerate(LS):
            d = glow_dot(ax.c2p(i, v), GOLD, radius=0.1, halo=0.3)
            lab = T(("%.2f" % v).replace(".", ","), 22, GOLD).move_to(ax.c2p(i, v) + 0.35 * UP + 0.0 * RIGHT)
            an = [FadeIn(d, scale=0.3), FadeIn(lab)]
            if prev is not None:
                an.append(Create(Line(prev, ax.c2p(i, v), color=SOFT, stroke_width=3)))
            self.play(*an, run_time=0.55)
            prev = ax.c2p(i, v)
        self.play(FadeIn(fitw(T("mỗi vòng: 1 lượt tiến + 1 lượt ngược", 30, MINT), 8.2).move_to([0, -2.4, 0])), run_time=0.6)
        self.play(FadeIn(fitw(T("L: 0,64 → 0,00 sau 6 bước (η = 0,01)", 30, SOFT), 8.2).move_to([0, -3.4, 0])), run_time=0.6)
        self.hold(e)
        self.clear_stage()

        # ---------- tóm tắt ----------
        e = self.beat("summary")
        self.cap("Tóm tắt")
        rws = [("L là hàm hợp của nhiều hàm đơn giản", SOFT), ("tích các đạo hàm cục bộ dọc đồ thị", GOLD),
               ("1 lượt ngược cho mọi đạo hàm riêng", MINT), ("gradient descent: θ ← θ − η∇L", RED)]
        grp = VGroup(*[fitw(T(s, 30, c), 7.8) for s, c in rws]).arrange(DOWN, buff=1.0).move_to([0, 1.4, 0])
        for r in grp:
            self.play(FadeIn(r, shift=0.2 * UP), run_time=0.6)
            self.wait(0.3)
        show_box(self, stmt_box(grp[1], "Quy tắc chuỗi"), 0.5)
        show_box(self, stmt_box(grp[2], "Backprop"), 0.5)
        self.hold(e)

        # ---------- câu đố ----------
        e = self.beat("puzzle")
        self.cap("Đố bạn")
        qz = VGroup(para("w₂ = 0,5 (còn lại giữ nguyên)", 36, GOLD, y=-3.0), para("∂L/∂w₁ = ?", 34, INK, y=-4.2))
        self.play(FadeIn(qz), run_time=0.8)
        self.hold(e)
        e = self.beat("end")
        self.wait(3.0)
