---
layout: post
title: "Ngô Bảo Châu and the Fundamental Lemma (Fields Medal 2010)"
chapter: '02'
order: 4
lang: en
categories:
- chapter02
---

Test the congruence $$x^2 + 1 \equiv 0 \pmod p$$ for small primes: it has no solution for $$p = 3, 7$$, whereas for $$p = 5$$ ($$2^2 + 1 = 5$$) and $$p = 13$$ ($$5^2 + 1 = 26$$) it does—precisely when $$p \equiv 1 \pmod 4$$. That elementary rule is the $$\mathrm{GL}_1$$ case of the **Langlands program**, which links solution counts of polynomial equations modulo $$p$$ to harmonic analysis on matrix groups. **Ngô Bảo Châu** received the 2010 Fields Medal for proving the **Fundamental Lemma**, a core identity needed for the trace formula comparing both sides.

## 1. The Langlands Program in One Page — Through Two Worked Examples

In the 1960s–70s, **Robert Langlands** proposed a vast dictionary connecting:
- **automorphic representations** of reductive groups $$G(\mathbb{A})$$ (the analytic side), and
- **Galois representations** encoding symmetries of polynomial roots (the arithmetic side),

matched via compatible **$$L$$-functions**.

![Langlands bridge]({{ site.baseurl }}/img/chapter_img/ngo_langlands_bridge.svg)

*Figure. Schematic Langlands correspondence mediated by $$L$$-functions.*

### Two hands-on examples of the Langlands correspondence

1. **Rank 1 ($$\mathrm{GL}_1$$ — Quadratic Reciprocity):** Take the simple equation $$x^2 + 1 = 0$$ and test it modulo odd primes $$p$$:
   - $$p = 3$$: $$0^2+1=1,\ 1^2+1=2,\ 2^2+1=5\equiv 2 \pmod 3$$ → **no solution**.
   - $$p = 5$$: $$2^2 + 1 = 5 \equiv 0 \pmod 5$$ → **solutions** ($$x = 2, 3$$).
   - $$p = 7$$: testing $$0..6$$ gives no root → **no solution**.
   - $$p = 13$$: $$5^2 + 1 = 26 \equiv 0 \pmod{13}$$ → **solutions** ($$x = 5, 8$$).

   The rule is startlingly clean: $$x^2 + 1 \equiv 0 \pmod p$$ has a solution if and only if $$p \equiv 1 \pmod 4$$ A purely **arithmetic** question is governed completely by a simple **periodic function** modulo 4 ($$+1$$ if $$p\equiv 1\pmod 4$$, $$-1$$ if $$p\equiv 3\pmod 4$$).

2. **Rank 2 ($$\mathrm{GL}_2$$ — Elliptic Curves and Modular Forms):** Consider the cubic curve $$E:\ y^2 + y = x^3 - x^2$$. For each prime $$p$$, let $$N_p$$ be the number of pairs $$(x, y) \in \mathbb{F}_p^2$$ on $$E$$ and set $$a_p = p - N_p$$. Computing for $$p = 2, 3, 5, 7, 11, \dots$$ yields the erratic-looking sequence $$-2, -1, 1, -2, 1, \dots$$ Now expand a purely analytic function (a weight-2 **modular form**):

   $$
   f(q) = q \prod_{n=1}^{\infty} (1 - q^n)^2 (1 - q^{11n})^2 = q - 2q^2 - q^3 + 2q^4 + q^5 + 2q^6 - 2q^7 - 2q^9 - 2q^{10} + q^{11} + \cdots
   $$

   Look at the coefficients of $$q^p$$: at $$q^2$$ it is $$-2$$, at $$q^3$$ it is $$-1$$, at $$q^5$$ it is $$+1$$, at $$q^7$$ it is $$-2$$, at $$q^{11}$$ it is $$+1$$—**matching $$a_p$$ digit for digit.** (This is the Modularity Theorem that Andrew Wiles and collaborators proved to settle Fermat's Last Theorem.)

A vivid metaphor to keep in mind: **Langlands** drew the highway map between arithmetic and analysis; **endoscopy** is the rulebook for changing lanes between matrix groups; and the **Fundamental Lemma** was the missing overpass without which huge stretches of highway stayed "conditional."

---

### Short video 1: Ngô Bảo Châu & the Fundamental Lemma (Overview)

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/langlands-fundamental-lemma_en.mp4"></video>
</div>

86-second silent overview: Langlands program bridging automorphic forms and Galois representations, the endoscopy bottleneck in the Arthur–Selberg trace formula, and translating the problem to algebraic geometry.

## 2. The Trace Formula and Endoscopy (A Concrete $$2\times 2$$ Matrix Example)

How can you prove two matrix groups $$G$$ and $$H$$ share compatible automorphic waves when you cannot list them all? Mathematicians generalize a trick from first-year linear algebra: **computing the trace of a matrix in two ways**—as the sum of its diagonal entries (geometric side) or the sum of its eigenvalues (spectral side). The **Arthur–Selberg trace formula** lifts this identity to infinite dimensions:

$$
\underbrace{\sum_{\pi} m(\pi)\,\operatorname{tr}\pi(f)}_{\text{Spectral side (automorphic forms)}}
\;=\;
\underbrace{\sum_{\gamma} \operatorname{vol}(G_\gamma)\, O_\gamma(f)}_{\text{Geometric side (orbital integrals)}}.
$$

Here the **orbital integral** $$O_\gamma(f)$$ averages a test function $$f$$ over the **conjugacy class** $$\{g^{-1}\gamma g : g \in G\}$$ (all matrices similar to $$\gamma$$).

![Trace formula bottleneck]({{ site.baseurl }}/img/chapter_img/ngo_trace_formula_bottleneck.svg)

*Figure. Without matching orbital integrals, endoscopic transfer remains conditional.*

### Why does "endoscopy" appear? Check this $$2\times 2$$ example by hand.

In $$\mathrm{GL}_2(\mathbb{R})$$, two matrices with the same characteristic polynomial (and distinct roots) are always similar. Drop down slightly to $$\mathrm{SL}_2(\mathbb{R})$$ (real $$2\times 2$$ matrices of determinant $$1$$) and look at two $$90^\circ$$ rotations in opposite directions:

$$
\gamma_1 = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad \gamma_2 = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}.
$$

Both have determinant $$1$$, trace $$0$$, and characteristic polynomial $$\lambda^2 + 1 = 0$$ (eigenvalues $$\pm i$$). Over $$\mathrm{SL}_2(\mathbb{C})$$ they are conjugate—called **stably conjugate**. Yet if you try to solve $$g\gamma_1 = \gamma_2 g$$ with a *real* matrix $$g = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in \mathrm{SL}_2(\mathbb{R})$$, you immediately get $$a = -d$$ and $$b = c$$, forcing:

$$
\det(g) = ad - bc = -(a^2 + b^2) \le 0!
$$

You can **never** achieve $$\det(g) = +1$$ One stable conjugacy class over $$\mathbb{C}$$ splits into **two disjoint conjugacy classes** over $$\mathbb{R}$$ (and similarly over $$\mathbb{Q}_p$$). Summing their orbital integrals gives the smooth **stable orbital integral** $$SO_\gamma(f) = O_{\gamma_1}(f) + O_{\gamma_2}(f)$$, while their **difference** $$O_{\gamma_1}(f) - O_{\gamma_2}(f)$$ (a $$\kappa$$-orbital integral) looks like interference noise.

Langlands and Shelstad discovered that this interference term on $$G$$ equals a stable orbital integral on a smaller **endoscopic group** $$H$$ (here $$H = \mathrm{SO}(2)$$), multiplied by a normalizing **transfer factor** $$\Delta(\gamma_H, \gamma)$$. For the global trace formulas of $$G$$ and $$H$$ to match, this must hold locally at almost every prime $$p$$ for the unit Hecke function:

$$
O_\gamma^{\kappa}(\mathbf{1}_{G(\mathbb{Z}_p)}) \;=\; \Delta(\gamma_H, \gamma)\, SO_{\gamma_H}(\mathbf{1}_{H(\mathbb{Z}_p)}).
$$

That local identity is the **Fundamental Lemma**—an equality at individual primes $$p$$ that held up global theorems of the Langlands program for nearly 30 years.

---

## 3. A Thirty-Year Relay Race

- **1980s:** Robert Langlands and Diana Shelstad formulated transfer factors and the full Fundamental Lemma; Robert Kottwitz linked orbital integrals to point counts on algebraic varieties.
- **1990s:** Thomas Hales proved $$\mathrm{Sp}_4$$ by heroic direct calculation; importantly, **Jean-Loup Waldspurger** proved a transfer theorem showing that if the Lie-algebra Fundamental Lemma holds over **characteristic-$$p$$ function fields** $$\mathbb{F}_q((t))$$ (where algebraic geometry thrives), it automatically implies the characteristic-$$0$$ ($$\mathbb{Q}_p$$) and group versions.
- **Laumon–Ngô (2004):** Gérard Laumon and Ngô Bảo Châu proved the Fundamental Lemma for **unitary groups** $$U(n)$$ by introducing the **Hitchin fibration**, proving that geometry could conquer arbitrary rank $$n$$.
- **Ngô Bảo Châu (2008 / *Publ. Math. IHÉS* 2010):** In *Le lemme fondamental pour les algèbres de Lie*, Ngô proved a general **Support Theorem** for the Hitchin fibration, settling the Fundamental Lemma for all reductive Lie algebras.

---

## 4. Explanation: How Geometry "Knows" the Value of a $$p$$-adic Integral

How can algebraic geometry prove two $$p$$-adic integrals are equal without ever evaluating them? Follow these four steps slowly:

![Geometry enters]({{ site.baseurl }}/img/chapter_img/ngo_geometry_hitchin.svg)

*Figure. From $$p$$-adic orbital integrals to geometric fibers and back to the Fundamental Lemma.*

#### Step 1: Turn the integral into counting points over a finite field $$\mathbb{F}_q$$
By Waldspurger's theorem, replace $$\mathbb{Q}_p$$ with formal Laurent series $$\mathbb{F}_q((t))$$. The orbital integral $$O_\gamma(\mathbf{1})$$ becomes the **number of $$\mathbb{F}_q$$-points** of an algebraic space called an **affine Springer fiber**.

#### Step 2: Turn point counting into Frobenius traces (Grothendieck–Lefschetz)
Over $$\mathbb{F}_q$$, the **Frobenius map** $$x \mapsto x^q$$ fixes precisely the elements of $$\mathbb{F}_q$$. The **Grothendieck–Lefschetz trace formula** expresses the point count of a variety $$X$$ as an alternating sum of Frobenius traces on $$\ell$$-adic cohomology:

$$
\#X(\mathbb{F}_q) \;=\; \sum_{i \ge 0} (-1)^i \operatorname{Tr}\bigl(\mathrm{Frob}_q \;\big\vert\; H^i(X, \mathbb{Q}_\ell)\bigr).
$$

**Verify it by hand on two tiny shapes:**
- Projective line $$\mathbb{P}^1$$ (the finite-field sphere): $$p$$ finite points $$\{0,\dots,p-1\}$$ plus $$1$$ point at infinity gives $$p + 1$$ points; cohomology lives in degree $$0$$ (trace $$1$$) and degree $$2$$ (trace $$p$$), summing to $$1 + p$$
- Elliptic curve $$E$$ (a 1-hole torus): degree-1 cohomology has dimension $$2$$ with Frobenius trace $$a_p$$, giving $$\#E(\mathbb{F}_p) = 1 - a_p + p$$

So to prove two integrals match, it suffices to prove the two geometric spaces carry the **same cohomology package**.

#### Step 3: Why one fiber isn't enough — and what the Hitchin fibration is
An isolated affine Springer fiber is infinite-dimensional and badly singular. To understand the **Hitchin map** using first-year linear algebra, take all traceless $$2\times 2$$ matrices:

$$
A = \begin{pmatrix} a & b \\ c & -a \end{pmatrix} \;\longmapsto\; h(A) = -\det(A) = a^2 + bc \in \mathbb{C}.
$$

Above each base point $$t = a^2 + bc$$ sits a **fiber**:
- For $$t \neq 0$$ (**smooth locus**): $$a^2 + bc = t$$ is a **smooth, regular surface**.
- For $$t = 0$$ (**singular point**): $$a^2 + bc = 0$$ collapses into a **sharp cone** with a singularity at $$(0,0,0)$$.

Ngô's **Hitchin fibration** is the global version of "matrix $$\mapsto$$ characteristic polynomial" for Higgs bundles on an algebraic curve $$C$$. Instead of staring at one ugly singular fiber alone, Ngô embeds it into the **entire family** of fibers over the Hitchin base $$\mathcal{A}$$—where fibers over the open smooth locus are clean abelian varieties (high-dimensional tori).

#### Step 4: Ngô's Support Theorem — forcing the singular to obey the smooth
Could extra "hidden" cohomology pieces appear strictly over the singular locus, invisible from the smooth open set? Combining the symmetry action on Hitchin fibers with the Beilinson–Bernstein–Deligne–Gabber decomposition theorem, Ngô proved his **Support Theorem**: *no hidden cohomology pieces can escape the smooth locus.* Every cohomological piece—even over the most singular fibers—is completely determined by the smooth open set, where comparing $$G$$ and its endoscopic group $$H$$ becomes transparent. Frobenius traces match, and the **Fundamental Lemma** follows.

$$
\text{$$p$$-adic orbital integral}
\;\longleftrightarrow\;
\text{point count / Frobenius trace}
\;\longleftrightarrow\;
\text{Hitchin fibration cohomology}
\;\longleftrightarrow\;
\text{Support Theorem (Ngô)}.
$$

---

### Short video 2: Hitchin Fibration & Point Counting

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/langlands-hitchin-geometry_en.mp4"></video>
</div>

62-second silent overview: turning p-adic orbital integrals into point counts via Frobenius traces, Ngô’s support theorem on the Hitchin fibration, and the progression from Laumon–Ngô (2004) to Ngô (2010).

## 5. What the Lemma Unlocked & Historical Context

Once proved, the Fundamental Lemma immediately turned decades of conditional results into unconditional theorems: the **stabilization of the Arthur–Selberg trace formula**, **James Arthur's endoscopic classification** of automorphic representations for classical orthogonal and symplectic groups, and major new cases of Langlands functoriality.

Ngô received the **2010 Fields Medal** at ICM Hyderabad (while affiliated with Université Paris-Sud and IAS Princeton; later University of Chicago and Scientific Director of VIASM in Vietnam). **Robert Langlands** received the **2018 Abel Prize** for the overarching program.

| Bridge in Chapter 2 | Essay |
|--------|--------|
| Analysis ↔ topology | [Perelman]({{ site.baseurl }}/contents/en/chapter02/02_03_Perelman_Poincare/) |
| Combinatorics ↔ primes | [Green–Tao]({{ site.baseurl }}/contents/en/chapter02/02_04_Green_Tao/) |
| **Algebraic geometry ↔ automorphic analysis** | **Ngô Bảo Châu** |
| Dynamics ↔ moduli | [Mirzakhani]({{ site.baseurl }}/contents/en/chapter02/02_05_Mirzakhani_Moduli/) |
| $$p$$-adic foundations | [Scholze]({{ site.baseurl }}/contents/en/chapter02/02_06_Scholze_Perfectoid/) |
| Multiscale harmonic analysis | [Wang]({{ site.baseurl }}/contents/en/chapter02/02_15_Wang_Harmonic_Analysis/) |

---

## 6. Arithmetic vs. Geometric Langlands: Keeping Them Distinct

*Deep dive: [Geometric Langlands & S-duality]({{ site.baseurl }}/contents/en/chapter06/06_15_Geometric_Langlands_SDuality/).*

| Criterion | **Arithmetic Langlands** (this essay) | **Geometric Langlands** |
|--|-----------------------------------------------|-------------------------|
| Base | Number fields ($$\mathbb{Q}$$) / adeles $$\mathbb{A}$$ | Algebraic curves $$C$$ (often over $$\mathbb{C}$$) |
| "Automorphic" side | Automorphic representations of $$G(\mathbb{A})$$ | Sheaves / $$D$$-modules on $$\mathrm{Bun}_G(C)$$ |
| "Galois / spectral" side | Galois representations / motives | Local systems for the dual group $$G^\vee$$ |
| Dual group | $$G^\vee$$ | $$G^\vee$$ |
| Role of Ngô's lemma | Engine for **endoscopy / trace formula** | Not the same theorem (though Hitchin geometry appears in both) |

Kapustin and Witten (2007) interpreted geometric Langlands through **S-duality** of 4d $$\mathcal{N}=4$$ super Yang–Mills theory (see [Witten mini-profile]({{ site.baseurl }}/contents/en/chapter06/06_17_Witten_Physics_Math/))—a rich dictionary and inspiration, distinct from pure mathematical proof.

---

### Short video 3: Arithmetic vs Geometric Langlands & Common Myths

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/langlands-arithmetic-vs-geometric_en.mp4"></video>
</div>

44-second silent overview: distinguishing arithmetic vs geometric Langlands, the Kapustin–Witten S-duality dictionary, and four common misconceptions about the 2010 Fields Medal.

## Common misconceptions (fact-check)

| Claim | Verdict | Correction |
|-------|---------|------------|
| “Ngô founded the Langlands program.” | **Fail** | Langlands formulated the program (1967); Ngô proved a central lemma inside it. |
| “The Fundamental Lemma is a minor bookkeeping step.” | **Fail** | Its name is historical; it blocked major applications for nearly 30 years. |
| “The proof is pure formal manipulation of $$p$$-adic integrals.” | **Fail** | Algebraic geometry (Hitchin fibration, cohomology, Support Theorem) is the engine. |
| “Laumon–Ngô already finished the general case in 2004.” | **Fail** | 2004 proved unitary groups; Ngô's general Lie-algebra theorem came in 2008/2010. |
| “Langlands won a Fields Medal for this.” | **Fail** | Langlands: Abel Prize 2018; Ngô: Fields Medal 2010. |
| “Ngô proved geometric Langlands / all of Langlands.” | **Fail** | He proved the Fundamental Lemma for endoscopy; the broader program remains open. |
| “Arithmetic and geometric Langlands are the same theorem.” | **Fail** | They share the dual group $$G^\vee$$, but have different objects and settings. |

---

## References and further reading

### Complete URL list (audit)

1. https://www.youtube.com/watch?v=74aq5gIDrFQ  
2. https://www.youtube.com/watch?v=4dyytPboqvE  
3. https://arxiv.org/abs/0801.0446  
4. https://arxiv.org/pdf/0801.0446  
5. https://arxiv.org/abs/1103.4066  
6. https://www.claymath.org/library/cw/arthur/pdf/icm-ngo.pdf  
7. https://math.uchicago.edu/~ngo/survey.pdf  
8. https://www.ias.edu/ideas/2010/fundamental-lemma  
9. https://en.wikipedia.org/wiki/Fundamental_lemma_(Langlands_program)  
10. https://en.wikipedia.org/wiki/Langlands_program  
11. https://en.wikipedia.org/wiki/Ng%C3%B4_B%E1%BA%A3o_Ch%C3%A2u  
12. https://www.mathunion.org/imu-awards/fields-medal/fields-medals-2010  
13. https://www.youtube.com/watch?v=_bJeKUosqoY  
14. https://www.youtube.com/watch?v=b8e_HMEwKIY  
15. https://www.youtube.com/watch?v=ZFOPxZtlkig  
16. https://www.numberphile.com/videos/the-langlands-program  

### Research pack

1. **IMU Fields Medals 2010** materials on Ngô Bảo Châu.  
2. **B. C. Ngô** (2010). *Le lemme fondamental pour les algèbres de Lie*. *Publ. Math. IHÉS*.  
3. **G. Laumon & B. C. Ngô** — work on the Fundamental Lemma for unitary groups (2004 era).  
4. Surveys of endoscopy and the Fundamental Lemma (Arthur; Bourbaki / ICM expositions).  
5. Background: Knapp / Bump style introductions to automorphic forms (gentle); more advanced: Arthur’s endoscopic classification volumes.  
6. Popular and institutional profiles (Clay, university features)—for biography only.

*Research note.* Historical scaffolding follows standard IMU/laudation accounts and the published Ngô IHÉS paper tradition. Figures are conceptual cartoons.

---

## Reference videos

- **xem trước** — [The Biggest Project in Modern Mathematics](https://www.youtube.com/watch?v=_bJeKUosqoY) — Quanta Magazine, English. Watch first. Accessible overview of the Langlands program before diving into the lesson.
- [The Langlands Program - Numberphile](https://www.youtube.com/watch?v=4dyytPboqvE) — Numberphile, English. Edward Frenkel explains the core ideas of the Langlands program once the main claim is in view.
- [Bao Chau Ngo - 1/3 Orbital integrals, moduli spaces and invariant theory](https://www.youtube.com/watch?v=74aq5gIDrFQ) — Institut des Hautes Etudes Scientifiques (IHES), English. Ngô Bảo Châu's own lecture on orbital integrals and moduli spaces.
