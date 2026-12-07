# Short Manim reels (1080x1920, dark background, no music)

Source for the `### Video ngắn` / `### Short video` clips in the lessons.
Render both languages: `REEL_LANG=vi|en manim -qh <file>.py <Scene>`
(9x16 frame, 1 unit = 120 px, background #10121a). Captions live in the `TX` dict of each scene; numbers are asserted inside each scene.
Compress: ffmpeg -i in.mp4 -c:v libx264 -crf 26 -preset slow -pix_fmt yuv420p -movflags +faststart -an out.mp4
Output: public/videos/reels/<slug>_<lang>.mp4

| scene file | class | slug |
|---|---|---|
| collatz.py | Collatz | collatz-orbit-97 |
| cantor.py | Cantor | cantor-diagonal |
| sqrt2.py | Sqrt2 | sqrt2-irrational-squares |
| logistic.py | Logistic | logistic-two-orbits |
| chaosgame.py | ChaosGame | chaos-game-sierpinski |
| fourier.py | Fourier | square-wave-fourier |
| packing.py | Packing | disc-packing-2d |
| konigsberg.py | Konigsberg | konigsberg-bridges |

## Batch 2 (needs `common_b.py`; same render/compress recipe)

| scene file | class | slug |
|---|---|---|
| euler.py | Euler | zeta-euler-product |
| twins.py | Twins | twin-primes-count |
| kakeya.py | Kakeya | kakeya-deltoid-needle |
| clt.py | CLT | clt-dice-bell |
| dh.py | DH | diffie-hellman-mod23 |
| hilbert.py | Hilbert | hilbert-curve |
| ball.py | Ball | ball-volume-dimensions |
| life.py | Life | life-r-pentomino |
| catenoid.py | Catenoid | soap-film-catenoid |
| sir.py | SIR | sir-r0-epidemic |
| ot.py | OT | optimal-transport-1d |
| chsh.py | CHSH | chsh-bell-game |

Every scene asserts its numbers before drawing (e.g. twin counts 8/35/205/1224/8169, deltoid area = pi/8 and chords inside the curve, 5 is a primitive root mod 23, R-pentomino has 116 cells at generation 1103, catenoid limits 0.6627 and Goldschmidt 0.528, CHSH = 2 sqrt 2 via the Phi+ state).

## Batch 3 (uses `common_b.py`; same render/compress recipe)

| scene file | class | slug |
|---|---|---|
| pagerank.py | PageRank | pagerank-markov |
| fourcolor.py | FourColor | four-color-kempe |
| zkp.py | ZKP | zkp-3color |
| tarjan.py | TarjanSCC | tarjan-scc |

## Batch 4 (uses `common_b.py` + `vo_gemini.py`)

| scene file | class | slug |
|---|---|---|
| wiles.py | WilesFermat | wiles-fermat |
| halting.py | HaltingProblem | turing-halting |
| godel.py | GodelIncompleteness | godel-incompleteness |
| langlands.py | LanglandsFundamentalLemma | langlands-fundamental-lemma |
| langlands_hitchin.py | LanglandsHitchinFibration | langlands-hitchin-geometry |
| langlands_variants.py | LanglandsVariants | langlands-arithmetic-vs-geometric |
| perelman.py | PerelmanPoincare | perelman-poincare |
| perelman_ricci.py | PerelmanRicciFlow | perelman-ricci-surgery |
| perelman_entropy.py | PerelmanEntropyTools | perelman-entropy-kappa |
| `greentao.py` | `GreenTaoTheorem` | `greentao-theorem_{vi,en}.mp4` | `02_04_Green_Tao` |
| `greentao_gowers.py` | `GreenTaoTransference` | `greentao-majorant-gowers_{vi,en}.mp4` | `02_04_Green_Tao` |
| `greentao_cs.py` | `TaoCompressedSensing` | `tao-compressed-sensing_{vi,en}.mp4` | `02_04_Green_Tao` |

## Batch 5: Fourier epicycles (vi has Gemini TTS voiceover, en silent)

| scene file | class | slug | lesson |
|---|---|---|---|
| koch_fourier.py (math: koch_math.py, voice: koch_vo.py) | KochFourier | koch-fourier-epicycles | chapter03 03_08 Fourier Signal Processing (section 4) |

Pipeline: `source ~/.config/gemini/tts.env && python koch_vo.py synth` -> `REEL_LANG=vi manim -qh koch_fourier.py KochFourier` (writes `vo/koch/starts_vi.json`) -> compress as above -> `python koch_vo.py mux <compressed.mp4> ../../public/videos/reels/koch-fourier-epicycles_vi.mp4`. English: `REEL_LANG=en`, compress only. No LaTeX needed (Unicode Text). `vo/` and `media/` are not to be committed.
| `mirzakhani.py` | `MirzakhaniModuli` | `mirzakhani-moduli-geodesics_{vi,en}.mp4` | `02_05_Mirzakhani_Moduli` |
| `mirzakhani_wp.py` | `MirzakhaniWPVolume` | `mirzakhani-wp-volume_{vi,en}.mp4` | `02_05_Mirzakhani_Moduli` |
| `mirzakhani_magicwand.py` | `MirzakhaniMagicWand` | `mirzakhani-billiards-magicwand_{vi,en}.mp4` | `02_05_Mirzakhani_Moduli` |
| `scholze.py` | `ScholzePerfectoid` | `scholze-perfectoid-overview_{vi,en}.mp4` | `02_06_Scholze_Perfectoid` |
| `scholze_tilting.py` | `ScholzeTilting` | `scholze-tilting-bridge_{vi,en}.mp4` | `02_06_Scholze_Perfectoid` |
| `scholze_impact.py` | `ScholzeImpact` | `scholze-weight-monodromy_{vi,en}.mp4` | `02_06_Scholze_Perfectoid` |

## Batch 4: Gamma function (vi has Gemini TTS voiceover, en silent)

| scene file | class | slug | lesson |
|---|---|---|---|
| gamma_reel.py (math: gamma_math.py, voice: gamma_vo.py) | GammaReel | gamma-function-factorial | chapter01 01_02 Riemann Hypothesis (end of section 3) |

Same pipeline as Batch 3 (`python gamma_vo.py synth`, `REEL_LANG=vi manim -qh gamma_reel.py GammaReel`, compress, `python gamma_vo.py mux ...`). `gamma_math.py` needs `mpmath` and `scipy` (`pip install mpmath` in the manim venv) and asserts every number (Euler integral, recurrence, residues, Bohr–Mollerup counter-example, reflection formula, xi symmetry and trivial zeros, V5 = 8pi^2/15). Unicode text only, no LaTeX.

## Chapter 2 Batch (02_07 – 02_09, vi has Gemini TTS `Algenib` voiceover, en silent)

| scene file | class | slug | lesson |
|---|---|---|---|
| `venkatesh.py` | `VenkateshOverview` | `venkatesh-dynamics-overview_{vi,en}.mp4` | `02_07_Venkatesh_Number_Theory` |
| `venkatesh_subconvexity.py` | `VenkateshSubconvexity` | `venkatesh-subconvexity-mixing_{vi,en}.mp4` | `02_07_Venkatesh_Number_Theory` |
| `venkatesh_topology.py` | `VenkateshTopology` | `venkatesh-torsion-topology_{vi,en}.mp4` | `02_07_Venkatesh_Number_Theory` |
| `viazovska_e8.py` | `ViazovskaE8Magic` | `viazovska-e8-magic-function_{vi,en}.mp4` | `02_08_Viazovska_Sphere_Packing` |
| `viazovska_leech.py` | `ViazovskaLeech24D` | `viazovska-leech-24d_{vi,en}.mp4` | `02_08_Viazovska_Sphere_Packing` |
| `maynard.py` | `MaynardOverview` | `maynard-bounded-gaps_{vi,en}.mp4` | `02_09_Maynard_Primes` |
| `maynard_sieve.py` | `MaynardSieve` | `maynard-multidim-sieve_{vi,en}.mp4` | `02_09_Maynard_Primes` |
| `maynard_digits.py` | `MaynardDigits` | `maynard-missing-digits_{vi,en}.mp4` | `02_09_Maynard_Primes` |
| `birkar_mmp.py` | `BirkarMMP` | `birkar-fano-mmp_{vi,en}.mp4` | `02_10_Birkar_Algebraic_Geometry` |
| `birkar_bab.py` | `BirkarBAB` | `birkar-bab-complements_{vi,en}.mp4` | `02_10_Birkar_Algebraic_Geometry` |
| `huh_chromatic.py` | `HuhChromatic` | `huh-chromatic-logconcave_{vi,en}.mp4` | `02_11_Modern_Combinatorics_Geometry` |
| `huh_lorentzian.py` | `HuhLorentzian` | `huh-lorentzian-bridges_{vi,en}.mp4` | `02_11_Modern_Combinatorics_Geometry` |
| `deng_hilbert6.py` | `DengHilbert6` | `deng-hilbert6-boltzmann_{vi,en}.mp4` | `02_12_Deng_PDE` |
| `deng_wave_kinetic.py` | `DengWaveKinetic` | `deng-wave-kinetic_vi.mp4` | `02_12_Deng_PDE` |
| `pardon_symplectic.py` | `PardonSymplectic` | `pardon-symplectic-vfc_vi.mp4` | `02_13_Pardon_Symplectic` |
| `pardon_fukaya.py` | `PardonFukaya` | `pardon-fukaya-logderived_vi.mp4` | `02_13_Pardon_Symplectic` |
| `tsimerman_o_minimal.py` | `TsimermanOMinimal` | `tsimerman-o-minimal_vi.mp4` | `02_14_Tsimerman_Arithmetic` |
| `tsimerman_andre_oort.py` | `TsimermanAndreOort` | `tsimerman-andre-oort_vi.mp4` | `02_14_Tsimerman_Arithmetic` |
| `wang_kakeya.py` | `WangKakeya` | `wang-kakeya-3d_vi.mp4` | `02_15_Wang_Harmonic_Analysis` |
| `wang_restriction.py` | `WangRestriction` | `wang-fourier-restriction_vi.mp4` | `02_15_Wang_Harmonic_Analysis` |
| `avila_renormalization.py` | `AvilaRenormalization` | `avila-renormalization-dynamics_vi.mp4` | `02_16_Avila_Dynamics` |
| `avila_cocycles.py` | `AvilaCocycles` | `avila-cocycles-martini_vi.mp4` | `02_16_Avila_Dynamics` |
| `bhargava_cubes.py` | `BhargavaCubes` | `bhargava-cubes-composition_vi.mp4` | `02_17_Bhargava_Composition` |
| `bhargava_elliptic.py` | `BhargavaElliptic` | `bhargava-elliptic-rank_vi.mp4` | `02_17_Bhargava_Composition` |
| `deligne_weil.py` | `DeligneWeil` | `deligne-weil-conjectures_vi.mp4` | `02_18_Deligne_Weil` |
| `deligne_etale.py` | `DeligneEtale` | `deligne-etale-weil2_vi.mp4` | `02_18_Deligne_Weil` |
| `duminil_ising.py` | `DuminilIsing` | `duminil-ising-3d-4d_vi.mp4` | `02_19_Duminil_Copin_Phase_Transitions` |
| `duminil_percolation.py` | `DuminilPercolation` | `duminil-percolation-saw_vi.mp4` | `02_19_Duminil_Copin_Phase_Transitions` |
| `figalli_monge_ampere.py` | `FigalliMongeAmpere` | `figalli-monge-ampere_vi.mp4` | `02_20_Figalli_Optimal_Transport` |
| `figalli_applications.py` | `FigalliApplications` | `figalli-applications-transport_vi.mp4` | `02_20_Figalli_Optimal_Transport` |
| `hairer_spde.py` | `HairerSPDE` | `hairer-regularity-structures_vi.mp4` | `02_21_Hairer_Regularity_Structures` |
| `hairer_paracontrol.py` | `HairerParacontrol` | `hairer-paracontrol-subcritical_vi.mp4` | `02_21_Hairer_Regularity_Structures` |
| `kontsevich_witten.py` | `KontsevichWitten` | `kontsevich-witten-knots_vi.mp4` | `02_22_Kontsevich_Quantization` |
| `kontsevich_formality.py` | `KontsevichFormality` | `kontsevich-formality-quantization_vi.mp4` | `02_22_Kontsevich_Quantization` |
| `lindenstrauss_rigidity.py` | `LindenstraussRigidity` | `lindenstrauss-measure-rigidity_vi.mp4` | `02_23_Lindenstrauss_Measure_Rigidity` |
| `lindenstrauss_que.py` | `LindenstraussQUE` | `lindenstrauss-arithmetic-que_vi.mp4` | `02_23_Lindenstrauss_Measure_Rigidity` |
| `lions_viscosity.py` | `LionsViscosity` | `lions-viscosity-solutions_vi.mp4` | `02_24_Lions_Viscosity` |
| `lions_boltzmann.py` | `LionsBoltzmann` | `lions-boltzmann-mfg_vi.mp4` | `02_24_Lions_Viscosity` |
| `mcmullen_dynamics.py` | `McMullenDynamics` | `mcmullen-mandelbrot-renorm_vi.mp4` | `02_25_McMullen_Dynamics` |
| `mcmullen_teichmuller.py` | `McMullenTeichmuller` | `mcmullen-bers-kra-cusp_vi.mp4` | `02_25_McMullen_Dynamics` |
| `mori_hartshorne.py` | `MoriHartshorne` | `mori-hartshorne-bend-break_vi.mp4` | `02_26_Mori_MMP` |
| `mori_mmp.py` | `MoriMMP` | `mori-3d-mmp-flip_vi.mp4` | `02_26_Mori_MMP` |
| `okounkov_plancherel.py` | `OkounkovPlancherel` | `okounkov-plancherel-young_vi.mp4` | `02_27_Okounkov_Representation` |
| `okounkov_bridges.py` | `OkounkovBridges` | `okounkov-fock-gw-instanton_vi.mp4` | `02_27_Okounkov_Representation` |
| `smirnov_percolation.py` | `SmirnovPercolation` | `smirnov-cardy-percolation_vi.mp4` | `02_28_Smirnov_Percolation` |
| `smirnov_ising.py` | `SmirnovIsing` | `smirnov-ising-fermion-sle_vi.mp4` | `02_28_Smirnov_Percolation` |
| `villani_landau.py` | `VillaniLandau` | `villani-landau-damping_vi.mp4` | `02_29_Villani_Landau_Boltzmann` |
| `villani_boltzmann.py` | `VillaniBoltzmann` | `villani-boltzmann-hypocoercivity_vi.mp4` | `02_29_Villani_Landau_Boltzmann` |
| `werner_sle.py` | `WernerSLE` | `werner-loewner-sle_vi.mp4` | `02_30_Werner_SLE` |
| `werner_brownian.py` | `WernerBrownian` | `werner-brownian-4-3_vi.mp4` | `02_30_Werner_SLE` |
| `zelmanov_burnside.py` | `ZelmanovBurnside` | `zelmanov-three-burnside-problems_vi.mp4` | `02_31_Zelmanov_Burnside` |
| `zelmanov_jordan.py` | `ZelmanovJordan` | `zelmanov-lie-jordan-proof_vi.mp4` | `02_31_Zelmanov_Burnside` |
| `donaldson_intersection.py` | `DonaldsonIntersection` | `donaldson-intersection-form-e8_vi.mp4` | `02_32_Donaldson_Four_Manifolds` |
| `donaldson_instanton.py` | `DonaldsonInstanton` | `donaldson-yang-mills-exotic-r4_vi.mp4` | `02_32_Donaldson_Four_Manifolds` |

## Batch 6: Stokes theorem (vi only; music bed; Gemini TTS voiceover)

| scene file | class | slug | lesson |
|---|---|---|---|
| stokes_reel.py (voice + music: stokes_vo.py, script: vo_scripts_stokes.py) | StokesReel | stokes-theorem-circulation-curl | chapter06 06_11 Mathematical Physics (Từ Stokes đến Maxwell) |

Black background in the style of the Mathswithmuza Stokes reel (grey flow field, magenta curve C, orange surface S, rotating curl arrows). Formulas are Unicode `Text` (no LaTeX on this Mac). Numbers asserted in the scene (circulation = 2·area, 2π three ways).
Pipeline: `REEL_LANG=vi manim -qh stokes_reel.py StokesReel` (writes `vo/stokes/starts_vi.json`) -> compress as above -> music only: `python stokes_vo.py music <compressed.mp4> ../../public/videos/reels/stokes-theorem-circulation-curl_vi.mp4`; with voice: `source ~/.config/gemini/tts.env && python stokes_vo.py synth`, re-render (scene waits for real durations), compress, `python stokes_vo.py mux <compressed.mp4> <out>`.
Music: "Healing" by Kevin MacLeod, CC BY 4.0, see `music/MUSIC_CREDITS.md` (the mp3 itself is not committed).

## Batch 7: Prime spirals in polar coordinates (vi only; music bed; Gemini TTS voiceover later)

| scene file | class | slug | lesson |
|---|---|---|---|
| prime_spiral.py (voice + music: prime_spiral_vo.py, script: vo_scripts_prime_spiral.py) | PrimeSpiral | prime-spirals-polar | chapter07 07_14 Explore Prime Spirals (vi + en) |

Points (r, θ) = (p, p) up to 620 000 are rasterised with numpy into an ImageMobject every frame (fast even for 50 612 primes). The scene asserts the numbers (φ(44) = 20, φ(710) = 280, 355 and 284 after removing evens and multiples of 5, every coprime class mod 710 has primes, 2506–2557 primes per class mod 44).
Same pipeline as Batch 6, at 30 fps: `REEL_LANG=vi manim -qh --frame_rate 30 prime_spiral.py PrimeSpiral` -> compress -> `python prime_spiral_vo.py music <compressed.mp4> ../../public/videos/reels/prime-spirals-polar_vi.mp4`; later `synth`, re-render, compress, `mux`.

## Batch 8: Riemann Hypothesis, from Euler's product to the Lean proof (vi only; music bed; Gemini TTS voiceover later)

| scene file | class | slug | lesson |
|---|---|---|---|
| rh_lean.py (voice + music: rh_lean_vo.py, script: vo_scripts_rh_lean.py) | RHLean | rh-euler-zeta-lean | chapter01 01_11 Riemann Euler Zeta Lean (vi + en) |

8 beats: Euler sieve, partial products at s = 2 -> π²/6, analytic continuation + trivial zeros, ζ(1/2+it) path and the first 10 zeros (mpmath),
π(x) vs x/ln x vs li(x) and the Schoenfeld band, 10^13 zeros (Gourdon 2004), scrolling Lean lines (17,374,215 -> 76,149 code lines), recap.
The scene asserts its numbers (π(10^6) = 78 498, li(10^6) ≈ 78 628, partial products, zeros, |π − li| inside the band up to 10^6).
`REEL_LANG=vi manim -qh --frame_rate 30 rh_lean.py RHLean` -> compress -> `python rh_lean_vo.py music <compressed.mp4> ../../public/videos/reels/rh-euler-zeta-lean_vi.mp4`; later `synth`, re-render, compress, `mux`.

## Batch 9: Zeta landscape, the valleys of the zeros (vi only; silent first, Gemini TTS / ElevenLabs voiceover later)

| scene file | class | slug | lesson |
|---|---|---|---|
| zeta_landscape.py (data: zeta_landscape_math.py, voice: zeta_landscape_vo.py, script: vo_scripts_zeta_landscape.py) | ZetaLandscape | zeta-landscape-valleys | chapter01 01_02 Riemann Hypothesis (vi + en) |

11 beats (about 5 min 19 s): prime gaps, Euler sum vs product -> π²/6, ζ on the real axis (pole, trivial zeros), 3D terrain of |ζ(σ+it)| for −0,5 ≤ σ ≤ 1,5, 0 ≤ t ≤ 45
(custom numpy projection, rotating camera), flyover along σ = 1/2 with a comet pen and a mini |ζ(1/2+it)| plot, morph to |ξ| with the mirror line and the cut at σ = 1/2,
explicit formula ψ(x) with 1…200 zero waves, the x^β error (β slider, π − li inside the Schoenfeld band, von Koch 1901), numerics on a log ruler (Gourdon 2004 not refereed; Platt–Trudgian 2021:
T = 3 000 175 332 800, 12 363 153 437 138 zeros), status timeline as of 04/12/2026 (Lean 20/11, Lean FRO & Mathlib 21/11, Clay 04/12: prize not awarded), symmetry puzzle.
`zeta_landscape_math.py` computes the grid with mpmath (cached in `vo/zeta_landscape/cache.npz`, ~30 s to rebuild) and asserts its numbers (8 zeros below t = 45, ξ mirror symmetry, Euler sums, π(10^6), band, N(T)).
Test one beat: `ZL_ONLY=flyover REEL_LANG=vi manim -ql zeta_landscape.py ZetaLandscape`.
`REEL_LANG=vi manim -qh --frame_rate 30 zeta_landscape.py ZetaLandscape` -> compress (crf 24) -> `../../public/videos/reels/zeta-landscape-valleys_vi.mp4`; later `python zeta_landscape_vo.py synth`, re-render, compress, `mux`.

## Hiệu ứng phát sáng (fx_glow.py)

`fx_glow.py` gom các hiệu ứng dùng lại: `glow_dot` (chấm + quầng), `comet_trail` (vệt mờ dần), `lit_path` (đường được vẽ sáng),
`PathFollower` (đi đều theo độ dài cung), `TimedPulse`/`flash` (chớp đồng bộ), `spectral` (màu phổ), `typewriter` (gõ chữ).
Mọi thứ điều khiển bằng một `ValueTracker` t (giây): `self.play(t.animate.set_value(T), run_time=T, rate_func=linear)`.

| scene file | class | slug |
|---|---|---|
| polygon_race.py | PolygonRace | polygon-race-glow |

Render: `REEL_LANG=vi manim -qh --frame_rate 30 polygon_race.py PolygonRace` (24 s, 720 khung; xem trước một khung: `FX_T=3.5 manim -s -qh polygon_race.py PolygonRace`).
Nén: `ffmpeg -i media/videos/polygon_race/1920p30/PolygonRace.mp4 -c:v libx264 -crf 24 -preset slow -pix_fmt yuv420p -movflags +faststart -an silent.mp4`
(crf 24 thay vì 26 vì quầng sáng dễ bị vỡ bậc), rồi ghép nhạc nền 24 s (loudnorm -24 LUFS, fade 1,5 s vào / 2,5 s ra, bản "Healing" như các reel khác):
`ffmpeg -i silent.mp4 -i music/stokes_bed.mp3 -filter_complex "[1:a]atrim=0:24,asetpts=N/SR/TB,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-24:TP=-3:LRA=7,afade=t=in:st=0:d=1.5,afade=t=out:st=21.5:d=2.5[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 128k -movflags +faststart -shortest ../../public/videos/reels/polygon-race-glow_vi.mp4`
Nhạc: "Healing" - Kevin MacLeod (incompetech.com), CC BY 4.0, xem `music/MUSIC_CREDITS.md` (không commit file mp3).

## Batch 6: reel "phép biến đổi" ≥ 3 phút (kit `me_kit.py`, bản tiếng Việt câm, lời đọc chờ lồng tiếng)

`me_kit.py`: nền navy + dải phổ, `X()` công thức nhiều mảnh có khoá (Text Unicode, không cần LaTeX), `morph()` biến hình từng bước (mảnh trùng khoá trượt theo cung, mảnh mới bay ra từ mảnh nguồn, khoanh sáng phần thay đổi), `BeatScene` (nhịp theo lời, in `BEAT <tên> <giây>`).
Dựng: `REEL_FONT="Liberation Sans" manim -qh --frame_rate 30 --disable_caching <file>.py <Scene>`; nén: `ffmpeg -vf "format=gbrp,split[a][b];[b]gblur=sigma=14[bl];[a][bl]blend=all_mode=screen:all_opacity=0.35" -c:v libx264 -crf 24 -preset medium -pix_fmt yuv420p -movflags +faststart -an`.
Lời dẫn kèm mốc giây: `vo_scripts_<file>.py`.

| scene file | class | slug | lesson |
|---|---|---|---|
| euclid_product_plus_one.py | EuclidProductPlusOne | euclid-product-plus-one_vi.mp4 (5:17) | 05_02 Euclid |
| pell_powers_sqrt2.py | PellPowersSqrt2 | pell-powers-sqrt2_vi.mp4 (4:01) | 04_13 Archimedes Pell |
| pythagorean_triples_slope.py | PythagoreanTriplesSlope | pythagorean-triples-slope_vi.mp4 (4:05) | 05_08 Fermat |
| elliptic_chord_tangent.py | EllipticChordTangent | elliptic-chord-tangent_vi.mp4 (4:00) | 01_04 BSD |
| damped_spring_characteristic.py | DampedSpringCharacteristic | damped-spring-characteristic_vi.mp4 (3:47) | 03_09 ODE |
| projectile_eliminate_t.py | ProjectileEliminateT | projectile-eliminate-t_vi.mp4 (4:54) | 03_02 Calculus physics |
| eigen_diagonalize.py | EigenDiagonalize | eigen-diagonalize_vi.mp4 (4:04) | 03_03 Linear algebra AI |
| geometric_series_shift.py | GeometricSeriesShift | geometric-series-shift_vi.mp4 (4:11) | 04_02 Infinity |
| gaussian_fourier_width.py | GaussianFourierWidth | gaussian-fourier-width_vi.mp4 (3:54) | 06_29 Uncertainty Principles |
| dirac_delta_limit.py | DiracDeltaLimit | dirac-delta-limit_vi.mp4 (3:47) | 03_12 Distributions Dirac |
| dirac_square_root.py | DiracSquareRoot | dirac-square-root_vi.mp4 (4:12) | 06_26 Spinors Clifford Dirac |
| sat_to_clique.py | SatToClique | sat-to-clique_vi.mp4 (3:54) | 01_03 P vs NP |
| gradient_descent_quadratic.py | GradientDescentQuadratic | gradient-descent-quadratic_vi.mp4 (3:40) | 03_07 Optimization |
| handshake_euler.py | HandshakeEuler | handshake-euler_vi.mp4 (3:56) | 03_06 Graph Theory Networks |
| dft_roots_of_unity.py | DftRootsOfUnity | dft-roots-of-unity_vi.mp4 (3:37) | 06_16 Pontryagin Fourier Duality |
| paradox_broken_steps.py | ParadoxBrokenSteps | paradox-broken-steps_vi.mp4 (3:46) | 04_07 Paradoxes |
| vorticity_from_velocity.py | VorticityFromVelocity | vorticity-from-velocity_vi.mp4 (3:38) | 01_05 Navier Stokes |
| five_color_kempe.py | FiveColorKempe | five-color-kempe_vi.mp4 (3:27) | 01_09 Four Color Theorem |
| euler_characteristic_surfaces.py | EulerCharacteristicSurfaces | euler-characteristic-surfaces_vi.mp4 (3:18) | 05_09 Poincare Proof |
| rsa_euler_theorem.py | RsaEulerTheorem | rsa-euler-theorem_vi.mp4 (3:10) | 09_06 Public Key Crypto |
| prime_gaps_factorial.py | PrimeGapsFactorial | prime-gaps-factorial_vi.mp4 (3:08) | 05_02 Euclid Infinite Primes |
| fermat_n4_descent.py | FermatN4Descent | fermat-n4-descent_vi.mp4 (3:41) | 05_08 Fermat Last Theorem |
| pell_continued_fraction_7.py | PellContinuedFraction7 | pell-continued-fraction-7_vi.mp4 (3:49) | 04_13 Archimedes Pell |
| congruent_number_curve.py | CongruentNumberCurve | congruent-number-curve_vi.mp4 (4:05) | 01_04 Birch Swinnerton-Dyer |
| hilbert_hotel_maps.py | HilbertHotelMaps | hilbert-hotel-maps_vi.mp4 (3:03) | 04_02 Infinity |
| energy_from_newton.py | EnergyFromNewton | energy-from-newton_vi.mp4 (3:13) | 03_02 Calculus Physics Engineering |
| least_squares_normal_eq.py | LeastSquaresNormalEq | least-squares-normal-eq_vi.mp4 (3:30) | 03_03 Linear Algebra AI |
| logistic_separation.py | LogisticSeparation | logistic-separation_vi.mp4 (3:25) | 03_09 Differential Equations Applications |
| backprop_chain_rule.py | BackpropChainRule | backprop-chain-rule_vi.mp4 (3:54) | 06_02 Mathematics of AI |
| high_dim_concentration.py | HighDimConcentration | high-dim-concentration_vi.mp4 (3:28) | Reel high-dim-concentration (06_08, 3:28, silent vi): lớp vỏ 1−0,95^n, tập trung độ dài và góc, Johnson–Lindenstrauss |
| lwe_noise_toy.py | LweNoiseToy | lwe-noise-toy_vi.mp4 (3:44) | Reel lwe-noise-toy (06_06, 3:44, silent vi): nhiễu làm khử Gauss sụp đổ, mã hoá LWE nhỏ mod 17, lưới CVP |
| shannon_capacity_c5.py | ShannonCapacityC5 | shannon-capacity-c5_vi.mp4 (3:23) | Reel shannon-capacity-c5 (08_06, 3:23, silent vi): α(C5⊠C5)=5, ϑ(C5)=√5, chu trình lẻ |
| pearl_backdoor.py | PearlBackdoor | pearl-backdoor-simpson_vi.mp4 (3:53) | Reel pearl-backdoor-simpson (09_11, 3:53, silent vi): nghịch lý Simpson, do(x), back-door 83,3% vs 77,9% |
| quicksort_average.py | QuicksortAverage | quicksort-average-comparisons_vi.mp4 (3:59) | Reel quicksort-average-comparisons (09_05, 3:59, silent vi): C_n=2(n+1)H_n−4n, kiểm tra tay và mô phỏng |
| subset_sum_verify.py | SubsetSumVerify | subset-sum-verify_vi.mp4 (3:15) | Reel subset-sum-verify (06_07, 3:15, silent vi): kiểm tra nhanh, vét cạn 2^n, chia đôi, quy hoạch động, NP |
| ml_union_bound.py | MlUnionBound | ml-union-bound-overfit_vi.mp4 (3:14) | Reel ml-union-bound-overfit (06_10, 3:14, silent vi): Hoeffding, cận hợp, cỡ mẫu theo ln|H| |
| talagrand_lipschitz.py | TalagrandLipschitz | lipschitz-concentration-gauss_vi.mp4 (3:10) | Reel lipschitz-concentration-gauss (08_09, 3:10, silent vi): tập trung Gauss cho hàm Lipschitz |
| ergodic_rotation.py | ErgodicRotation | birkhoff-rotation-equidistribution_vi.mp4 (3:12) | Reel birkhoff-rotation-equidistribution (08_05, 3:12, silent vi): phép quay vô tỉ, Birkhoff, phân bố đều, Szemerédi |
| valiant_pac.py | ValiantPac | pac-learning-threshold_vi.mp4 (3:09) | Reel pac-learning-threshold (09_09, 3:09, silent vi): học PAC một ngưỡng, m ≥ (1/ε)ln(1/δ) |
| index_poincare_hopf.py | PoincareHopfIndex | poincare-hopf-index_vi.mp4 (3:13) | Reel poincare-hopf-index (08_11, 3:13, silent vi): chỉ số điểm không, Poincaré–Hopf, V−E+F, ind A = n−m, Gauss–Bonnet |
| gauge_plaquette.py | GaugePlaquette | gauge-plaquette-invariance_vi.mp4 (3:05) | Reel gauge-plaquette-invariance (08_04, 3:05, silent vi): trường U(1) trên lưới, plaquette bất biến chuẩn, Stokes rời rạc, năng lượng Yang–Mills, Uhlenbeck |
| rp2_betti.py | RP2Betti | rational-betti-rp2_vi.mp4 (3:08) | Reel rational-betti-rp2 (08_07, 3:08, silent vi): RP² 6 đỉnh, Betti trên Q (1,0,0) và F₂ (1,1,1), xoắn Z/2, đồng luân hữu tỉ Sullivan |
| equality_fingerprint.py | EqualityFingerprint | equality-fingerprint-yao_vi.mp4 (3:09) | Reel equality-fingerprint-yao (09_08, 3:09, silent vi): bài EQ, ma trận đơn vị, vân tay x mod p (28 bit), sai ≤ 21/1229, minimax Yao |
| obstacle_free_boundary.py | ObstacleFreeBoundary | obstacle-free-boundary_vi.mp4 (3:05) | Reel obstacle-free-boundary (08_08, 3:05, silent vi): bài toán chướng ngại 1D, Gauss–Seidel có chiếu, biên tự do x = 1/(2√2), u ∈ C^{1,1}, Caffarelli |
| weyl_bernstein_sato.py | WeylBS | weyl-algebra-bernstein-sato_vi.mp4 (3:22) | Reel weyl-algebra-bernstein-sato (08_10, 3:22, silent vi): ∂x − x∂ = 1, D-module, hàm b của x² và x^k, định lý Kashiwara |
| elliptic_ap_hasse.py | EllipticAp | elliptic-ap-hasse_vi.mp4 (3:09) | Reel elliptic-ap-hasse (08_12, 3:09, silent vi): đếm điểm y² = x³ + x + 1 trên F_p, a_p, định lý Hasse, Sato–Tate, #E(F_p²), Weil–Serre |
| turing_machine_beaver.py | TuringBeaver | turing-machine-busy-beaver_vi.mp4 (3:12) | Reel turing-machine-busy-beaver (09_02, 3:12, silent vi): máy Turing cộng 1, hải ly bận rộn 2 và 3 trạng thái, S(n), Church–Turing |
| sat_to_3color.py | SatTo3Color | sat-to-3color-gadget_vi.mp4 (3:10) | Reel sat-to-3color-gadget (09_04, 3:10, silent vi): quy dẫn 3SAT → tô 3 màu, bảng màu, cổng HOẶC, 8 phép gán, cây Karp |
| conv_feature_map.py | ConvFeatureMap | conv-filter-feature-map_vi.mp4 (3:07) | Reel conv-filter-feature-map (09_12, 3:07, silent vi): bộ lọc 3×3 trượt trên ảnh, cạnh dọc/ngang, ReLU, max-pool, 9 vs 6400 trọng số, đồng biến dịch |
| expander_walk.py | ExpanderWalk | expander-random-walk-mixing_vi.mp4 (3:06) | Reel expander-random-walk-mixing (09_13, 3:06, silent vi): bước đi ngẫu nhiên trên vòng và đồ thị giãn, λ₂, khe phổ, tiết kiệm bit, zig-zag |
| randomized_response.py | RandomizedResponse | randomized-response-privacy_vi.mp4 (3:10) | Reel randomized-response-privacy (09_14, 3:10, silent vi): tung xu, ε = ln 3, mô phỏng 400 sinh viên, sai số 1/√n, Dwork et al. 2006 |
| legendre_duality.py | LegendreDuality | legendre-transform-duality_vi.mp4 (3:12) | Reel legendre-transform-duality (06_12, 3:12, silent vi): quét hệ số góc, f* của cosh, f** = f, Fenchel–Young, bao lồi, L ↔ H |
| t_duality_spectrum.py | TDualitySpectrum | t-duality-circle-spectrum_vi.mp4 (3:15) | Reel t-duality-circle-spectrum (06_13, 3:15, silent vi): E = n²/R² + w²R², phổ tại R = phổ tại 1/R, R = 1 tự đối ngẫu, SYZ |
| poincare_disk_holography.py | PoincareDiskHolography | poincare-disk-holography_vi.mp4 (3:06) | Reel poincare-disk-holography (06_14, 3:06, silent vi): đĩa Poincaré, hình tròn cùng bán kính hyperbolic, trắc địa, Ryu–Takayanagi, S = (c/3) ln(ℓ/ε) |
| sphere_holonomy.py | SphereHolonomy | sphere-holonomy-curvature_vi.mp4 (3:11) | Reel sphere-holonomy-curvature (06_19, 3:11, silent vi): vận chuyển song song trên mặt cầu, góc lệch = diện tích chỏm, Aharonov–Bohm, F = dA + A∧A |
| kauffman_trefoil.py | KauffmanTrefoil | kauffman-bracket-trefoil_vi.mp4 (3:18) | Reel kauffman-bracket-trefoil (06_17, 3:18, silent vi): quy tắc tách A/B, 8 trạng thái, ngoặc Kauffman, đa thức Jones, ảnh gương, Witten–Chern–Simons |
| particle_box_spectrum.py | ParticleBoxSpectrum | particle-box-spectrum_vi.mp4 (3:12) | Reel particle-box-spectrum (06_18, 3:12, silent vi): sóng dừng sin(nπx), trị riêng n²π², ma trận sai phân, chồng chập, tấm thảm lượng tử, hồi sinh tại t = 2π |
| winding_instanton.py | WindingInstanton | winding-number-instanton_vi.mp4 (3:14) | Reel winding-number-instanton (06_21, 3:14, silent vi): số quấn, xoáy, kink, instanton chui hầm, số Chern, dòng phổ và định lý chỉ số |
| modular_s_duality.py | ModularSDuality | modular-sl2z-s-duality_vi.mp4 (3:29) | Reel modular-sl2z-s-duality (06_15, 3:29, silent vi): lưới và τ, S/T sinh SL(2, Z), đưa về miền cơ bản, lát nửa mặt phẳng, đối ngẫu S điện ↔ từ, Langlands B₂ ↔ C₂ |
| path_sum_heat.py | PathSumHeat | path-sum-heat-kernel_vi.mp4 (3:08) | Reel path-sum-heat-kernel (06_20, 3:08, silent vi): bước ngẫu nhiên, nhị thức, nhân nhiệt, Brown, pha dừng, Feynman–Kac |
| rg_block_spin.py | RGBlockSpin | rg-block-spin-flow_vi.mp4 (3:10) | Reel rg-block-spin-flow (06_22, 3:10, silent vi): gộp khối Ising, dòng RG 1D, Migdal–Kadanoff K* ≈ 0,305, số mũ ν, tính phổ quát |
| seiberg_witten_uplane.py | SeibergWittenUPlane | seiberg-witten-u-plane_vi.mp4 (3:07) | Reel seiberg-witten-u-plane (06_23, 3:07, silent vi): u = 0 tách thành ±1, điểm rẽ nhánh, khối lượng monopole, đơn đạo, phương trình SW, giả thuyết Thom |
| polarizer_operators.py | PolarizerOperators | polarizer-noncommuting-observables_vi.mp4 (3:09) | Reel polarizer-noncommuting-observables (06_24, 3:09, silent vi): ba kính lọc, định luật Malus, phép chiếu không giao hoán, vết ⇒ vô hạn chiều, đồng hồ và dịch, C*-đại số và GNS |
| hofstadter_butterfly.py | HofstadterButterfly | hofstadter-butterfly_vi.mp4 (3:13) | Reel hofstadter-butterfly (06_25, 3:13, silent vi): pha Aharonov–Bohm trên lưới, UV = exp(2πiθ) VU, q dải khi θ = p/q, con bướm Hofstadter, nhãn khe và số Chern, khoảng cách Connes |
| percolation_threshold.py | PercolationThreshold | percolation-threshold_vi.mp4 (3:06) | Reel percolation-threshold (06_27, 3:06, silent vi): cụm theo p, xác suất vượt qua L = 16/32/64, cụm lớn nhất, cháy rừng, đối ngẫu Kesten pᶜ = 1/2, Smirnov–Cardy |
| conway_skein.py | ConwaySkein | conway-skein-slice_vi.mp4 (3:11) | Reel conway-skein-slice (06_28, 3:11, silent vi): quy tắc skein, cây skein nút ba lá ∇ = 1 + z², Fox–Milnor, đột biến Kinoshita–Terasaka, nút sinh đôi K' và s = 2 |
| fractal_uncertainty.py | FractalUncertainty | fractal-uncertainty-cantor_vi.mp4 (3:41) | Reel fractal-uncertainty-cantor (06_30, 3:41, silent vi): tập Cantor và tính xốp, Heisenberg, ví dụ N = 9 (≈ 62% trên X), chuẩn 1ₓF1ₓ giảm như N⁻ᵝ, bi-a ba đĩa, Dyatlov–Jin, Cohen |
| euler_product_sieve.py | EulerProductSieve | euler-product-sieve_vi.mp4 (4:26) | 01_02 Riemann Hypothesis |
