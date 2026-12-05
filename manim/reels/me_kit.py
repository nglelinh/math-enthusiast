"""me_kit.py - bộ công cụ chung cho reel "biến đổi" của Math Enthusiast (1080x1920, nền navy, phong cách bút sáng).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching <file>.py <Scene>

Không cần LaTeX: mọi công thức là Text Unicode, dựng bằng X().
  X("{a|x^{2}} + {b|2x} = {c|0}", cols={"a": GOLD})
    - {khoá|chữ}: một "mảnh" có khoá; cùng khoá ở hai bước thì mảnh đó biến hình sang nhau (giữ màu).
    - chữ ngoài ngoặc: mỗi cụm không có dấu cách là một mảnh, khoá = chính nó (+ số thứ tự nếu lặp).
    - ^{...} / _{...}: số mũ / chỉ số; {khoá|tử//mẫu}: phân số xếp chồng.
  morph(scene, A, B, hl=[...], src={...})  biến hình A -> B: mảnh trùng khoá trượt (theo cung), mảnh mới
    bay ra từ mảnh nguồn src[mới] = cũ, mảnh bị bỏ mờ đi; các mảnh trong hl được khoanh sáng trước và sau.
Nhịp lời: BeatScene.beat(tên) ghi "BEAT tên giây" vào log và trả về mốc tối thiểu theo số chữ của lời đọc
(VO trong vo_scripts_<tên>.py), hold(mốc) chờ tới mốc đó, nên hình không bao giờ chạy nhanh hơn lời.
"""
import os
import re
import numpy as np
from manim import *
from fx_glow import SPECTRAL_STOPS, spectral, spectral_n, glow_dot, comet_trail, flash, smooth, PathFollower, lit_path, TimedPulse

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.background_color = "#0b1020"

FONT = os.environ.get("REEL_FONT", "Liberation Sans")
TITLE_FONT = "Liberation Serif"
GOLD = "#f5c542"
SOFT = "#9fb4ff"
RED = "#ff6b6b"
DIM = "#8a90a6"
INK = "#e8ecf8"
MINT = "#8dffbd"
C1, C2, C3, C4, C5, C6, C7 = SPECTRAL_STOPS
WORDS_PS = 3.0          # tốc độ đọc ước lượng (âm tiết/giây, theo các reel đã lồng tiếng Gemini)
TITLE_Y, CAP_Y = 7.05, 6.15

# ---------------- nền ----------------
_BG = {}


def bg_array(w=1080, h=1920, band_opacity=0.07):
    if (w, h) in _BG:
        return _BG[(w, h)]
    y, x = np.mgrid[0:h, 0:w].astype(float)
    u = (x - w / 2) / (h / 2)
    v = (y - h * 0.42) / (h / 2)
    r = np.sqrt(u ** 2 + v ** 2)
    centre = np.array([0x16, 0x1e, 0x3d], float)
    edge = np.array([0x03, 0x04, 0x0a], float)
    a = np.clip(r / 1.15, 0, 1) ** 1.3
    img = centre[None, None, :] * (1 - a[..., None]) + edge[None, None, :] * a[..., None]
    cols = [np.array(ManimColor(c).to_rgb()) * 255 for c in SPECTRAL_STOPS]
    s = (x / w) * 0.55 + (y / h) + 0.035 * np.sin(2 * np.pi * x / w * 1.3)
    for i, c in enumerate(cols):
        for base in (0.06, 0.84):
            g = np.exp(-((s - (base + i * 0.028)) / 0.012) ** 2) * band_opacity
            img = img * (1 - g[..., None]) + c[None, None, :] * g[..., None]
    vig = 1 - 0.55 * np.clip((r - 0.55) / 0.9, 0, 1) ** 2
    img = np.clip(img * vig[..., None], 0, 255).astype(np.uint8)
    _BG[(w, h)] = np.dstack([img, np.full((h, w), 255, np.uint8)])
    return _BG[(w, h)]


def add_bg(scene):
    im = ImageMobject(bg_array())
    im.height, im.width = config.frame_height, config.frame_width
    im.set_z_index(-100)
    scene.add(im)
    return im


# ---------------- chữ ----------------
def T(s, size=32, color=INK, **kw):
    return Text(s, font=FONT, font_size=size, color=color, **kw)


def fitw(m, w=8.0):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def para(s, size=30, color=INK, y=0.0, w=8.0, x=0.0):
    lines = [T(p, size, color) for p in s.split("\n")]
    g = VGroup(*lines).arrange(DOWN, buff=0.16) if len(lines) > 1 else lines[0]
    return fitw(g, w).move_to([x, y, 0])


def _glyphs(txt, size, color, x0, dy):
    """Text đặt theo đường chuẩn: thêm '|' làm mốc dọc rồi bỏ đi, nên mọi mảnh cùng đường chuẩn."""
    m = Text("|" + txt, font=FONT, font_size=size, color=color)
    bar = m[0]
    m.shift(np.array([x0 - bar.get_right()[0] - 0.02 * size / 40, dy - bar.get_center()[1], 0]))
    m.remove(bar)
    return m


def _run(s, size, color, x):
    """chữ có ^{..} _{..}; trả về (VGroup, x mới)."""
    g = VGroup()
    for sup, sub, norm in re.findall(r"\^\{([^}]*)\}|_\{([^}]*)\}|([^_^]+|[_^])", s):
        if norm:
            big = norm in ("∑", "∫", "∏")
            m = _glyphs(norm, size * (1.35 if big else 1), color, x, 0)
            x = m.get_right()[0] + 0.02
        else:
            t, dy = (sup, size * 0.0056) if sup else (sub, -size * 0.0050)
            m = _glyphs(t, size * 0.62, color, x - 0.045 * size / 44, dy)
            x = m.get_right()[0] + 0.03
        g.add(m)
    return g, x


class X(VGroup):
    """Biểu thức nhiều mảnh có khoá (xem docstring đầu file). X["khoá"] -> mảnh."""

    def __init__(self, spec, size=44, color=INK, cols=None, gap=None):
        super().__init__()
        cols = cols or {}
        gap = size / 40 * 0.16 if gap is None else gap
        self.keys, seen = [], {}
        x = 0.0
        prev_end = None
        pat = r"\{([\w.]+)\|((?:[^{}]|\{[^{}]*\})*)\}((?:[\^_]\{[^{}]*\})*)|((?:[^\s{]|(?<=[\^_])\{[^{}|]*\})+)"
        for mt in re.finditer(pat, spec):
            key, body, suf, plain = mt.groups()
            body = (body or "") + (suf or "")
            if prev_end is not None and mt.start() == prev_end:
                x -= gap                     # dính liền: không chèn khoảng
            prev_end = mt.end()
            if plain:
                key, body = plain, plain
                seen[key] = seen.get(key, 0) + 1
                if seen[key] > 1:
                    key = f"{key}#{seen[key]}"
            c = cols.get(key, cols.get(key.split("#")[0], color))
            if "//" in body:
                num, den = body.split("//")
                a, xa = _run(num, size * 0.8, c, 0)
                b, xb = _run(den, size * 0.8, c, 0)
                w = max(a.width, b.width) + 0.12
                a.move_to([x + w / 2, size * 0.0105, 0])
                b.move_to([x + w / 2, -size * 0.0112, 0])
                bar = Line([x, 0.0, 0], [x + w, 0.0, 0], stroke_width=2.4 * size / 44, color=c)
                piece = VGroup(a, bar, b)
                x += w
            else:
                piece, x = _run(body, size, c, x)
            piece.key = key
            self.add(piece)
            self.keys.append(key)
            x += gap
        self.move_to(ORIGIN)

    def __getitem__(self, k):
        if isinstance(k, str):
            return self.submobjects[self.keys.index(k)]
        return super().__getitem__(k)

    def has(self, k):
        return k in self.keys


def hl_box(m, color=GOLD, buff=0.09):
    r = SurroundingRectangle(m, color=color, buff=buff, corner_radius=0.08, stroke_width=3)
    glow = SurroundingRectangle(m, color=color, buff=buff + 0.04, corner_radius=0.1, stroke_width=10).set_stroke(opacity=0.22)
    return VGroup(glow, r)


def morph(scene, A, B, hl=(), hl_new=None, src=None, rt=1.6, arc=-0.9, color=GOLD, pre=0.8, keep_box=False):
    """Biến hình A thành B (B đã đặt sẵn vị trí, chưa có trên màn hình).
    hl: khoá trong A sẽ đổi (khoanh sáng trước); hl_new: khoá trong B được khoanh sau (mặc định = khoá mới + hl có trong B).
    src: {khoá mới trong B: khoá trong A} - mảnh mới bay ra từ đó (TransformFromCopy) kèm chấm sáng."""
    src = src or {}
    boxes = [hl_box(A[k], color) for k in hl if A.has(k)]
    if boxes and pre > 0:
        scene.play(*[Create(b) for b in boxes], run_time=pre * 0.6)
        scene.wait(pre * 0.4)
    anims, used = [], set()
    for k in B.keys:
        if A.has(k):
            anims.append(ReplacementTransform(A[k], B[k], path_arc=arc if k in hl else 0))
            used.add(k)
        elif k in src and A.has(src[k]):
            anims.append(TransformFromCopy(A[src[k]], B[k], path_arc=arc))
            d = glow_dot(A[src[k]].get_center(), color, radius=0.05, halo=0.22)
            anims.append(MoveAlongPath(d, ArcBetweenPoints(A[src[k]].get_center(), B[k].get_center(), angle=arc), remover=True))
        else:
            anims.append(FadeIn(B[k], shift=0.25 * UP))
    for k in A.keys:
        if k not in used:
            tgt = None
            for nk, ok in src.items():
                if ok == k and B.has(nk):
                    tgt = B[nk]
            if tgt is not None:
                anims.append(FadeOut(A[k], target_position=tgt.get_center(), path_arc=arc))
            else:
                anims.append(FadeOut(A[k], shift=0.25 * DOWN))
    anims += [FadeOut(b) for b in boxes]
    scene.play(*anims, run_time=rt)
    for m in list(scene.mobjects):           # xoá phần thừa của A (nếu còn)
        if m is A:
            scene.remove(A)
    scene.add(B)
    if hl_new is None:
        hl_new = [k for k in B.keys if not A.has(k)] + [k for k in hl if B.has(k)]
    nb = [hl_box(B[k], color) for k in hl_new]
    if nb:
        scene.play(*[Create(b) for b in nb], *[flash(B[k].get_center(), color, r_max=0.6, run_time=0.8) for k in hl_new[:2]], run_time=0.8)
        if keep_box:
            return VGroup(*nb)
        scene.play(*[FadeOut(b) for b in nb], run_time=0.5)
    return None


def step_tag(s, y, color=SOFT, size=24):
    """nhãn nhỏ "vì sao" cho mỗi bước biến đổi."""
    return fitw(T(s, size, color, slant=ITALIC), 8.0).move_to([0, y, 0])


class BeatScene(Scene):
    """Scene có tiêu đề cố định, dòng chú thích, và nhịp theo lời đọc (VO = {tên: lời})."""
    VO = {}
    TITLE = ""

    def setup(self):
        add_bg(self)
        self._cap = None
        if self.TITLE:
            self.title = fitw(Text(self.TITLE, font=TITLE_FONT, font_size=46, color=GOLD), 8.2).move_to([0, TITLE_Y, 0])
            under = Line([-2.2, TITLE_Y - 0.42, 0], [2.2, TITLE_Y - 0.42, 0], stroke_width=2).set_color(color=[C1, C3, C5, C7])
            self.under = under
            self.add(self.title, under)

    def beat(self, name):
        t = float(self.renderer.time)
        print(f"BEAT {name} {t:.2f}", flush=True)
        words = len(self.VO.get(name, "").split())
        return t + words / WORDS_PS + 0.6

    def hold(self, until):
        now = float(self.renderer.time)
        if until > now + 0.02:
            self.wait(until - now)

    def cap(self, s, color=INK, size=30, rt=0.5):
        new = para(s, size, color, y=CAP_Y, w=8.2)
        if self._cap is None:
            self.play(FadeIn(new, shift=0.15 * DOWN), run_time=rt)
        else:
            self.play(FadeOut(self._cap, shift=0.15 * UP), FadeIn(new, shift=0.15 * UP), run_time=rt)
        self._cap = new
        return new

    def clear_stage(self, keep=(), rt=0.6):
        """mờ hết mọi thứ trừ nền, tiêu đề, gạch dưới, chú thích và `keep`."""
        keep = set(map(id, keep)) | {id(m) for m in self._persist()}
        mobs = [m for m in self.mobjects if id(m) not in keep]
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=rt)

    def _persist(self):
        p = [m for m in self.mobjects if isinstance(m, ImageMobject)]
        p += [getattr(self, "title", None), getattr(self, "under", None), self._cap]
        return [m for m in p if m is not None]


def load_vo(modname):
    """VO từ vo_scripts_<x>.py: BEATS = [(giây, "tên", "lời"), ...] -> {tên: lời}."""
    import importlib
    mod = importlib.import_module(modname)
    return {n: s for _, n, s in mod.BEATS}
