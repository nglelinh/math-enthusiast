"""Số liệu cho reel zeta_landscape.py (Minh hoạ "Cảnh quan zeta: các thung lũng không điểm").
Mọi số đều tính bằng mpmath/numpy rồi kiểm tra (assert) trước khi vẽ. Kết quả lưu đệm ở vo/zeta_landscape/cache.npz
(thư mục vo/ không commit). Xoá file đệm để tính lại."""
import os
import numpy as np
import mpmath as mp

mp.mp.dps = 20
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE_DIR = os.path.join(HERE, "vo", "zeta_landscape")
CACHE = os.path.join(CACHE_DIR, "cache.npz")

# lưới mặt cong: σ ∈ [-0.5, 1.5], t ∈ [0, 45]
SIG = np.round(np.arange(-0.5, 1.5001, 0.05), 4)
TG = np.round(np.arange(0.0, 45.0001, 0.05), 4)
HCLIP = 3.5          # |ζ| bị cắt ở 3,5 để cột cực s = 1 không che hết
NZ = 200             # số không điểm dùng cho công thức tường minh
XPSI = np.linspace(1.5, 40.0, 1600)
NS = [1, 3, 10, 30, 100, 200]

# các mốc kiểm tra bằng máy (nguồn: Gourdon 2004; Platt & Trudgian, Bull. LMS 53 (2021), arXiv:2004.09765)
GOURDON_ZEROS = 10 ** 13
PT_HEIGHT = 3_000_175_332_800
PT_ZEROS = 12_363_153_437_138
LEAN_LINES = 17_374_215     # math.mit.edu/~drew/grh (Sutherland), bản công bố 20/11/2026


def _compute():
    S, Tm = np.meshgrid(SIG, TG, indexing="ij")
    absz = np.zeros(S.shape)
    logxi = np.zeros(S.shape)
    for i, s in enumerate(SIG):
        for j, t in enumerate(TG):
            z = mp.mpc(s, t)
            if abs(s - 1) < 1e-9 and t == 0:
                absz[i, j] = 1e9; logxi[i, j] = float(mp.log(0.5)); continue
            zz = mp.zeta(z)
            absz[i, j] = float(abs(zz))
            if zz == 0:
                logxi[i, j] = -60.0; continue
            lx = mp.log(abs(0.5 * z * (z - 1))) - (s / 2) * mp.log(mp.pi) + mp.re(mp.loggamma(z / 2)) + mp.log(abs(zz)) \
                if not (s == 0 and t == 0) else mp.log(0.5)
            logxi[i, j] = float(lx)
    gam = np.array([float(mp.zetazero(k).imag) for k in range(1, NZ + 1)])
    tl = np.arange(0.0, 45.0001, 0.02)
    crit = np.array([float(abs(mp.zeta(mp.mpc(0.5, t)))) for t in tl])
    xr = np.concatenate([np.linspace(-9.6, 0.93, 700), np.linspace(1.07, 6.0, 300)])
    zr = np.array([float(mp.zeta(x)) for x in xr])
    return dict(absz=absz, logxi=logxi, gam=gam, tl=tl, crit=crit, xr=xr, zr=zr)


def load():
    if os.path.exists(CACHE):
        d = dict(np.load(CACHE))
    else:
        os.makedirs(CACHE_DIR, exist_ok=True)
        d = _compute()
        np.savez_compressed(CACHE, **d)
    return d


D = load()
GAM = D["gam"]
assert f"{GAM[0]:.2f}" == "14.13" and f"{GAM[1]:.2f}" == "21.02" and f"{GAM[2]:.2f}" == "25.01"
assert f"{GAM[3]:.2f}" == "30.42" and f"{GAM[4]:.2f}" == "32.94"
ZEROS45 = [g for g in GAM if g < 45]
assert len(ZEROS45) == 8

# chiều cao ζ: |ζ| cắt ở HCLIP, chia về [0,1]
HZ = np.minimum(D["absz"], HCLIP) / HCLIP
# chiều cao ξ: |ξ(σ+it)| chuẩn hoá theo giá trị lớn nhất của từng hàng t (vì |ξ| giảm rất nhanh khi t tăng)
LX = D["logxi"]
_rel = LX - LX.max(axis=0, keepdims=True)          # log|ξ| so với giá trị lớn nhất của hàng (≤ 0)
_lo = np.maximum(_rel.min(axis=0, keepdims=True), -3.0)
_stretch = np.clip((_rel - _lo) / np.maximum(-_lo, 1e-9), 0, 1)
# thang log, chuẩn hoá theo từng hàng t: 3/4 là log|ξ| (cắt ở −3), 1/4 kéo giãn để thấy rãnh dọc đường tới hạn
HX = 0.75 * np.clip(1 + _rel / 3.0, 0, 1) + 0.25 * _stretch
I_HALF = int(np.argmin(abs(SIG - 0.5)))
# đối xứng gương |ξ(σ+it)| = |ξ(1-σ+it)|: so cột σ với cột 1-σ
for i, s in enumerate(SIG):
    k = int(np.argmin(abs(SIG - (1 - s))))
    if abs(SIG[k] - (1 - s)) < 1e-6:
        assert np.allclose(LX[i, 20:], LX[k, 20:], atol=1e-6), ("xi không đối xứng", s)
        assert np.allclose(HX[i, 20:], HX[k, 20:], atol=1e-6)
# |ζ| thì KHÔNG đối xứng (ví dụ σ = 0 và σ = 1 tại t = 20)
j20 = int(np.argmin(abs(TG - 20)))
iz0, iz1 = int(np.argmin(abs(SIG - 0.0))), int(np.argmin(abs(SIG - 1.0)))
assert D["absz"][iz0, j20] > 1.5 * D["absz"][iz1, j20]

# |ζ(1/2+it)| gần không tại các không điểm
TL, CRIT = D["tl"], D["crit"]
for g in ZEROS45:
    assert CRIT[int(round(g / 0.02))] < 0.05, g

# trục thực: không điểm tầm thường
XR, ZR = D["xr"], D["zr"]
for n in (2, 4, 6, 8):
    assert abs(float(mp.zeta(-n))) < 1e-15
assert abs(float(mp.zeta(-1)) + 1 / 12) < 1e-12 and abs(float(mp.zeta(0)) + 0.5) < 1e-12

# Euler tại s = 2
NE = 30
PRIMES30 = [p for p in range(2, NE + 1) if all(p % q for q in range(2, int(p ** .5) + 1))]
PSUM = np.cumsum([1 / n ** 2 for n in range(1, NE + 1)])
PPROD = []
acc = 1.0
for n in range(1, NE + 1):
    if n in PRIMES30:
        acc *= 1 / (1 - n ** -2.0)
    PPROD.append(acc)
PPROD = np.array(PPROD)
PI2_6 = np.pi ** 2 / 6
assert abs(PSUM[-1] - PI2_6) < 0.04 and abs(PPROD[-1] - PI2_6) < 0.04 and f"{PPROD[1]:.4f}" == "1.3333"

# sàng tới 10^6
XMAX = 1_000_000
_sv = np.ones(XMAX + 1, bool); _sv[:2] = False
for _i in range(2, 1001):
    if _sv[_i]:
        _sv[_i * _i::_i] = False
PI_CUM = np.cumsum(_sv)
assert PI_CUM[100] == 25 and PI_CUM[XMAX] == 78498
PRIMES60 = [int(p) for p in np.nonzero(_sv[:61])[0]]

# hàm Chebyshev ψ(x) và công thức tường minh von Mangoldt:
# ψ0(x) = x − Σ_ρ x^ρ/ρ − log 2π − ½ log(1 − x^−2)
def psi_exact(x):
    s = 0.0
    for p in PRIMES60:
        pk = p
        while pk <= x:
            s += np.log(p); pk *= p
    return s


PSI = np.array([psi_exact(x) for x in XPSI])
RHO = 0.5 + 1j * GAM


def psi_n(n):
    x = XPSI.astype(complex)
    terms = np.zeros_like(XPSI)
    for r in RHO[:n]:
        terms += 2 * np.real(x ** r / r)      # ρ và ρ̄ gộp thành 2 Re
    return XPSI - terms - np.log(2 * np.pi) - 0.5 * np.log(1 - XPSI ** -2.0)


PSIN = {n: psi_n(n) for n in NS}
# với 200 không điểm, giữa hai bước nhảy sai lệch trung bình nhỏ
mask = np.ones_like(XPSI, bool)
for p in PRIMES60:
    pk = p
    while pk <= 40:
        mask &= abs(XPSI - pk) > 0.35; pk *= p
assert np.mean(abs(PSIN[200] - PSI)[mask]) < 0.6, np.mean(abs(PSIN[200] - PSI)[mask])
assert np.mean(abs(PSIN[200] - PSI)[mask]) < np.mean(abs(PSIN[3] - PSI)[mask])

# sai số π(x) − li(x) tới 10^6 và dải Schoenfeld (đúng nếu RH đúng, x ≥ 2657): |π − li| < √x ln x / (8π)
XE = np.unique(np.geomspace(2657, XMAX, 900).astype(int))
ERR = np.array([PI_CUM[x] - float(mp.li(x)) for x in XE])
BAND = np.sqrt(XE) * np.log(XE) / (8 * np.pi)
assert np.all(abs(ERR) < BAND)
assert round(float(mp.li(1e6))) == 78628

# x^0.5 và x^0.9 tại 10^10
assert round(1e10 ** 0.5) == 10 ** 5 and round(1e10 ** 0.9) == 10 ** 9


# công thức Riemann–von Mangoldt cho số không điểm N(T)
def NT(T):
    return T / (2 * np.pi) * np.log(T / (2 * np.pi * np.e)) + 7 / 8


assert abs(NT(PT_HEIGHT) / PT_ZEROS - 1) < 1e-4
assert len([g for g in GAM if g <= 100]) == 29 and abs(NT(100) - 29) < 1.5
