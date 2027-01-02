---
layout: post
title: "Viazovska and Sphere Packing (Fields Medal 2022)"
chapter: '02'
order: 10
lang: en
categories:
- chapter02
---
Walk past any fruit stand and you already know the most efficient way to stack oranges in three dimensions: nest each layer into the triangular hollows of the layer below. Johannes Kepler guessed in 1611 that no tighter arrangement exists, yet proving that humble grocer’s intuition took nearly four centuries and a massive computer-assisted proof by Thomas Hales in 1998.

So when mathematicians asked the same question in **eight dimensions**—a space no human eye can picture—everyone expected the proof to be unimaginably harder, if not impossible.

Then, in March 2016, Ukrainian mathematician **Maryna Viazovska** posted a quiet, 23-page preprint on arXiv. Using no brute-force casework and no supercomputer search, she constructed an explicit "magic function" out of **modular forms** and proved in one breathtaking stroke that the symmetric **$$E_8$$ lattice** is the densest possible sphere packing in $$\mathbb{R}^8$$. Within a single week, she and four collaborators—Henry Cohn, Abhinav Kumar, Stephen D. Miller, and Danylo Radchenko—adapted the same idea to settle **dimension 24** for the **Leech lattice**. For these breakthroughs and their wider impact on Fourier interpolation and energy minimization, Viazovska received the **Fields Medal in 2022**, becoming the second woman in history to win the prize (after Maryam Mirzakhani in 2014).

This essay follows the arc from oranges to modular forms:

**Packing density → 2D and 8D hand calculations → exceptional lattices ($$E_8$$ and Leech) → Cohn–Elkies Fourier bounds → Viazovska’s magic function → Fields Medal 2022.**

---

## 1. The sphere packing problem (and a 2D hand calculation)

Fix dimension $$n$$ and pack non-overlapping closed balls of equal radius in $$\mathbb{R}^n$$. The **density** of a packing is

$$
\delta = \limsup_{R\to\infty}\frac{\text{volume of balls inside }B(0,R)}{\operatorname{Vol} B(0,R)}.
$$

For a lattice packing centered at points of $$\Lambda \subset \mathbb{R}^n$$ with minimal nonzero vector length $$d$$, each ball has radius $$r = d/2$$, and one ball sits inside each fundamental cell of volume $$\operatorname{Vol}(\mathbb{R}^n/\Lambda)$$, so

$$
\delta(\Lambda) = \frac{\operatorname{Vol}(B_n(r))}{\operatorname{Vol}(\mathbb{R}^n/\Lambda)}.
$$

### Hand-Verifiable Example 1: Square Grid vs. Hexagonal Packing in 2D
Place unit-radius discs ($$r=1$$, area $$\pi$$) in the plane $$\mathbb{R}^2$$:

1. **Square lattice ($$\Lambda_{\text{sq}} = 2\mathbb{Z}^2$$):** Each disc sits inside a $$2 \times 2$$ square of area $$4$$. Its packing density is
   $$
   \delta_{\text{sq}} = \frac{\pi \cdot 1^2}{4} = \frac{\pi}{4} \approx 78.54\%.
   $$
2. **Hexagonal (honeycomb) lattice:** The centers of three mutually tangent discs form an equilateral triangle of side $$2$$. A fundamental parallelogram consists of two such triangles, with area $$2 \times \frac{\sqrt{3}}{4}(2^2) = 2\sqrt{3}$$, and holds exactly one disc’s worth of area. Its density is
   $$
   \delta_{\text{hex}} = \frac{\pi}{2\sqrt{3}} \approx 90.69\%.
   $$

That simple shift—sliding alternating rows into the pockets between discs—gains over $$12\%$$ in covered area, and Thue (1892) / Fejes Tóth (1940) proved that $$\pi/(2\sqrt{3})$$ is the absolute optimum in 2D.

![Hexagonal packing]({{ site.baseurl }}/img/chapter_img/viazovska_packing_2d.svg)

*Figure. Hexagonal packing in the plane—the classical optimum in dimension 2.*

---

## 2. What is known across dimensions

| Dimension | Optimal packing (status) |
|-----------|---------------------------|
| $$n=1$$ | Trivial (intervals on a line, density $$100\%$$) |
| $$n=2$$ | Hexagonal lattice ($$\pi/(2\sqrt{3}) \approx 90.69\%$$) — classical |
| $$n=3$$ | FCC / HCP density ($$\pi/(3\sqrt{2}) \approx 74.05\%$$) — Kepler’s conjecture, proved by Hales (computer-assisted; formally verified) |
| $$n=8$$ | $$E_8$$ lattice ($$\pi^4/384 \approx 25.37\%$$) — **Viazovska (2016)** |
| $$n=24$$ | Leech lattice ($$\pi^{12}/12! \approx 0.193\%$$) — **Cohn–Kumar–Miller–Radchenko–Viazovska (2016)** |
| generic $$n$$ | Mostly open; asymptotic upper and lower bounds still have an exponential gap |

Most dimensions remain completely unsolved—even dimension 4. Dimensions 8 and 24 are miracles of symmetry.

### From cannonballs to bit-strings (after Tao)

Terence Tao, in a [Big Think conversation](https://www.youtube.com/watch?v=OOMx2BHHWtE) for the forthcoming *Six Math Essentials*, retells the packing story as a curiosity-to-technology pipeline. A sailor wants the most cannonballs in a hold; wasted space around spheres is the cost. Kepler proposes the grocer’s hexagonal stacking—about 74% in three dimensions—and cannot prove it is best. That **Kepler conjecture** becomes a centuries-long geometry problem. The plane (discs) is settled around 1900; three dimensions wait for Hales’s computer-assisted proof (published 1998) and, later, a formal verification that removes the lingering referee doubt Tao recalls. Mathematicians then ask the “useless” questions: four dimensions? a *discrete* space of bit-strings?

Once cell phones send digital signals, each message is a string of bits. You want distinct signals far apart in that high-dimensional cube so interference does not confuse one for another. Tao’s slogan is that this is still sphere packing—high-dimensional and discrete—and that packing mathematics supplies both constructions and **theoretical limits** on bits per second through a slice of spectrum (hence, in the economic layer, how one might price that spectrum). The wireless industry, in that telling, is in the business of packing oranges in very high dimensions.

Two literacy guards. First, Viazovska’s Fields work is about **continuous** Euclidean packing in dimensions 8 and 24, not a theorem that she designed 5G. Second, the historical compression in a popular talk (dates, “British sailor,” exact efficiencies) should be checked against the dedicated packing literature when you need a citation. The collection hub is [Six Math Essentials]({{ site.baseurl }}/contents/en/chapter04/04_01_Six_Math_Essentials/); the studio is [Explore sphere packing]({{ site.baseurl }}/contents/en/chapter07/07_03_Explore_Sphere_Packing/).

---

### Short video: Packing discs in the plane

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/disc-packing-2d_en.mp4"></video>
</div>

In the plane a square grid covers about 78.5 percent and the honeycomb arrangement about 90.7 percent, the optimal density in two dimensions.

## 3. Lattices, especially $$E_8$$ and Leech

A **lattice** $$\Lambda\subset\mathbb{R}^n$$ is a discrete subgroup spanning $$\mathbb{R}^n$$. What makes $$E_8$$ in dimension 8 so extraordinary that you can actually **count its nearest neighbors by hand**?

### Hand-Verifiable Example 2: Counting the 240 Shortest Vectors and Density of $$E_8$$
The $$E_8$$ lattice has a remarkably explicit definition: it consists of all vectors $$(x_1, \dots, x_8) \in \mathbb{R}^8$$ such that
- either all $$x_i$$ are integers ($$\mathbb{Z}^8$$), **or** all $$x_i$$ are half-integers ($$(\mathbb{Z}+\tfrac{1}{2})^8$$),
- **and** the coordinate sum $$x_1 + x_2 + \dots + x_8$$ is an **even integer**.

Let us find the shortest nonzero vectors (squared length $$2$$, so length $$\sqrt{2}$$) by hand:

1. **Integer type:** To get $$\sum x_i^2 = 2$$ with integers, pick **2 coordinates** out of 8 to be $$\pm 1$$ and set the remaining 6 to $$0$$ (the sum is automatically even: $$-2, 0,$$ or $$2$$). How many such vectors?
   $$
   \binom{8}{2} \times 2^2 = 28 \times 4 = 112.
   $$
2. **Half-integer type:** Every coordinate is $$\pm \frac{1}{2}$$, so the squared length is automatically $$8 \times (\frac{1}{2})^2 = 2$$ For the sum of the 8 coordinates to be an even integer, the number of minus signs must be **even** (0, 2, 4, 6, or 8), which is exactly half of all $$2^8 = 256$$ sign choices:
   $$
   \frac{2^8}{2} = 128.
   $$

Adding both families gives the exact kissing number of $$E_8$$:

$$
112 + 128 = 240 \text{ nearest neighbors touching every single sphere!}
$$

Now compute the packing density of $$E_8$$ Because $$E_8$$ is unimodular ($$\operatorname{Vol}(\mathbb{R}^8/E_8) = 1$$) and its minimal vector length is $$\sqrt{2}$$, the sphere radius is $$r = \frac{\sqrt{2}}{2}$$. In dimension $$n=2k$$, the volume of a ball of radius $$r$$ is $$\frac{\pi^k}{k!}r^{2k}$$. Setting $$k=4$$ and $$r^2 = \frac{1}{2}$$:

$$
\delta(E_8) = \frac{\pi^4}{4!}\left(\frac{1}{2}\right)^4 = \frac{\pi^4}{24 \times 16} = \frac{\pi^4}{384} \approx 0.25367 \;(25.37\%).
$$

### The Leech lattice $$\Lambda_{24}$$

In dimension 24, the **Leech lattice** is the unique even unimodular lattice with no roots (no vectors of squared length $$2$$; its shortest vectors have squared length $$4$$, giving $$196{,}560$$ nearest neighbors.). It is deeply tied to sporadic finite simple groups and was likewise conjectured to give the densest packing in $$\mathbb{R}^{24}$$.

![E8 and Leech]({{ site.baseurl }}/img/chapter_img/viazovska_e8_leech.svg)

*Figure. Two exceptional lattices settled by Viazovska and collaborators.*

---

## 4. Cohn–Elkies: packing meets Fourier analysis

How can you ever prove that **no** packing—not even a bizarre, non-periodic, irregular cluster of spheres—can beat $$E_8$$’s $$\pi^4/384$$?

In 2003, Henry Cohn and Noam Elkies discovered a stunningly clean upper bound using **Poisson summation**.

### Hand-Verifiable Example 3: The 4-Line Poisson Summation Proof of the Cohn–Elkies Bound
Suppose $$\Lambda \subset \mathbb{R}^n$$ is a lattice with shortest nonzero vector length $$\ge r$$ (we sketch the lattice case; Cohn–Elkies proved the exact same bound holds for *all* periodic and non-lattice packings too). Choose a radial Schwartz function $$f: \mathbb{R}^n \to \mathbb{R}$$ satisfying:
1. $$f(0) = \hat{f}(0) = 1$$ (normalized);
2. $$f(x) \le 0$$ whenever $$\|x\| \ge r$$;
3. $$\hat{f}(\xi) \ge 0$$ for **all** $$\xi \in \mathbb{R}^n$$.

Now watch Poisson summation do all the work in four lines:

$$
\begin{aligned}
1 = f(0)
&\ge \sum_{x \in \Lambda} f(x) && \text{(every nonzero }x\in\Lambda\text{ has }\|x\|\ge r\text{, so }f(x)\le 0\text{)}\\
&= \frac{1}{\operatorname{Vol}(\mathbb{R}^n/\Lambda)} \sum_{\xi \in \Lambda^*} \hat{f}(\xi) && \text{(Poisson summation formula)}\\
&\ge \frac{\hat{f}(0)}{\operatorname{Vol}(\mathbb{R}^n/\Lambda)} = \frac{1}{\operatorname{Vol}(\mathbb{R}^n/\Lambda)} && \text{(every }\hat{f}(\xi)\ge 0\text{, so drop }\xi\ne 0\text{)}.
\end{aligned}
$$

Rearranging gives $$\operatorname{Vol}(\mathbb{R}^n/\Lambda) \ge 1$$, which immediately caps the packing density at $$\delta(\Lambda) \le \operatorname{Vol}(B_n(r/2))$$

![Cohn–Elkies idea]({{ site.baseurl }}/img/chapter_img/viazovska_cohn_elkies.svg)

*Figure. Sign conditions on $$f$$ and $$\hat f$$ produce packing upper bounds.*

### The equality miracle (and the magic function)
Look closely at the two inequalities above. When can equality hold for a self-dual lattice $$\Lambda = \Lambda^*$$ like $$E_8$$ (where $$r = \sqrt{2}$$)? **Only if every single dropped term is literally zero:**
- $$f(x) = 0$$ at every nonzero lattice length $$\|x\| = \sqrt{2}, \sqrt{4}, \sqrt{6}, \dots$$ (double zeros so $$f$$ stays $$\le 0$$),
- $$\hat{f}(\xi) = 0$$ at every nonzero dual length $$\|\xi\| = \sqrt{2}, \sqrt{4}, \sqrt{6}, \dots$$ (double zeros so $$\hat{f}$$ stays $$\ge 0$$).

Cohn and Elkies ran numerical experiments in 2003 and saw that their linear program approached $$\pi^4/384$$ in 8D and $$\pi^{12}/12!$$ in 24D to dozens of decimal places. The **magic function** almost certainly existed—yet for 13 years, nobody knew how to write down an exact formula for it.

---

### Explanation: How Viazovska Built the Magic Function

How do you engineer a radial function $$f$$ in $$\mathbb{R}^8$$ that has double zeros at $$\sqrt{2}, \sqrt{4}, \sqrt{6}, \dots$$ and whose Fourier transform $$\hat{f}$$ has the exact same double zeros? Follow Viazovska’s four-step masterpiece:

#### Step 1: Split $$f$$ into Fourier eigenfunctions ($$+1$$ and $$-1$$)
Instead of building $$f$$ directly, write $$f = a + b$$, where $$\hat{a} = +a$$ (a $$+1$$ Fourier eigenfunction) and $$\hat{b} = -b$$ (a $$-1$$ Fourier eigenfunction). Then $$\hat{f} = a - b$$, so requiring $$f$$ and $$\hat{f}$$ to vanish at $$\sqrt{2k}$$ splits into two clean, separate design problems for $$a$$ and $$b$$.

#### Step 2: Force double zeros with a sine-squared factor
Notice that $$\sin^2\!\left(\frac{\pi \|x\|^2}{2}\right)$$ automatically has **double zeros** at $$\|x\|^2 = 2, 4, 6, \dots$$ So Viazovska wrote her eigenfunctions as a **Laplace transform** multiplied by $$\sin^2(\pi \|x\|^2 / 2)$$:

$$
a(x) = \sin^2\!\left(\frac{\pi \|x\|^2}{2}\right) \int_0^{i\infty} \phi(\tau)\, e^{i\pi \|x\|^2 \tau}\, d\tau.
$$

Because $$e^{i\pi \|x\|^2 \tau}$$ is a complex Gaussian, taking its 8-dimensional Fourier transform simply replaces $$\tau$$ by $$-1/\tau$$ and multiplies by $$\tau^{-4}$$

#### Step 3: Turn Fourier symmetry into a modular-form transformation law
For $$a(x)$$ to satisfy $$\hat{a} = +a$$ (and similarly $$\hat{b} = -b$$), the mystery weight function $$\phi(\tau)$$ inside the integral must obey an exact transformation law under $$\tau \mapsto -1/\tau$$ and $$\tau \mapsto \tau + 1$$. In other words, **$$\phi(\tau)$$ has to be a weakly holomorphic quasimodular form.**

#### Step 4: Write $$\phi(\tau)$$ explicitly out of classical Eisenstein series
Because the space of modular forms of a given weight is tiny and finite-dimensional, Viazovska wrote $$\phi(\tau)$$ explicitly as a rational combination of classical Eisenstein series $$E_2, E_4, E_6$$ and the Ramanujan discriminant $$\Delta$$. With explicit formulas in hand, verifying the sign conditions $$f(x)\le 0$$ and $$\hat{f}(\xi)\ge 0$$ became a completely rigorous, 23-page analytic proof—zero computer brute force, zero doubt.

In one schematic line:

$$
\text{Packing in }\mathbb{R}^8
\;\xrightarrow{\;\text{Cohn–Elkies}\;}\;
\text{Radial }f,\hat{f}\text{ zeros at }\sqrt{2k}
\;\xrightarrow{\;\text{Laplace transform}\;}\;
\text{Quasimodular }\phi(\tau)
\;\xrightarrow{\;\text{Poisson summation}\;}\;
\delta_8 = \frac{\pi^4}{384}.
$$

---

## 5. Viazovska’s theorem in dimension 8

<div class="textbook-theorem" markdown="1">
**Theorem (Viazovska, 2016/2017).**  
The $$E_8$$ lattice packing achieves the maximal density $$\pi^4/384$$ among all sphere packings in $$\mathbb{R}^8$$.
</div>

The proof is analytic and exact—not a numerical optimization that almost matches. That is why the result is a theorem of *Annals of Mathematics* depth rather than a high-precision conjecture check.

---

### Short Video 2: The E₈ Lattice and Viazovska's Modular Magic Function

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/viazovska-e8-magic-function_en.mp4"></video>
</div>

Short visual walkthrough (1 min 15 sec): the 240 shortest vectors of E₈, the Cohn–Elkies linear programming bound, double zeros, and Viazovska's ±1 Fourier eigenfunction construction via modular forms.

## 6. Dimension 24: collaboration

Just one week after Viazovska’s 8D preprint appeared, **Henry Cohn, Abhinav Kumar, Stephen D. Miller, Danylo Radchenko, and Maryna Viazovska** adapted the modular-form construction to dimension 24, proving that the Leech lattice $$\Lambda_{24}$$ achieves the unique optimal sphere packing density $$\pi^{12}/12!$$ in $$\mathbb{R}^{24}$$.

**Credit literacy.**
- Dimension 8: **Viazovska solo**.
- Dimension 24: **collaborative (Cohn–Kumar–Miller–Radchenko–Viazovska)**.
Popular accounts sometimes blur this distinction; careful teaching keeps it sharp.

---

## 7. Beyond a single density number

The Cohn–Elkies / Viazovska circle of ideas quickly blossomed far beyond hard spheres:

- **Universal optimality:** Cohn, Kumar, Miller, Radchenko, and Viazovska (2019/2022) proved that $$E_8$$ and the Leech lattice minimize **every** completely monotonic potential energy (such as inverse power laws and Gaussians), not just hard-sphere repulsion.
- **Fourier interpolation:** Radchenko and Viazovska discovered astonishing exact formulas recovering a radial function purely from the values of $$f$$ and $$\hat{f}$$ at $$\sqrt{n}$$.
- **Exact discrete geometry via harmonic analysis:** A new bridge showing modular forms can solve global geometric optimization problems.

---

### Short Video 3: The 24D Leech Lattice & Universal Optimality

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/viazovska-leech-24d_en.mp4"></video>
</div>

Short visual walkthrough (54 sec): the Leech lattice Λ₂₄ with 196,560 kissing neighbors, optimal density π¹²/12., universal optimality, and the map of solved dimensions (1, 2, 3, 8, 24).

## 8. Why it matters

- Settles two of the most famous exact packing problems in mathematics.
- Demonstrates modular forms as tools of **geometric optimization**, not only of number-theoretic $$L$$-functions.
- Complements computer-assisted 3D (Hales) with a pure-analysis miracle in exceptional dimensions.
- Gives Chapter 2 another unforgettable bridge: **harmonic analysis & modular forms ↔ discrete geometry**.

---

## 9. The paradox, restated

In most dimensions we cannot even guess the densest packing. In dimensions 8 and 24, exceptional lattices not only exist—they are **provably best possible**, because a single Fourier-designed function seals every competing arrangement.

$$
\text{symmetry of }E_8/\Lambda_{24}
\quad+\quad
\text{magic }f
\quad=\quad
\text{global packing optimum}.
$$

---

## Common misconceptions (fact-check)

| Claim | Verdict | Correction |
|-------|---------|------------|
| “Sphere packing is solved in all dimensions.” | **Fail** | Exact optima are known only in dimensions 1, 2, 3, 8, and 24. |
| “$$E_8$$ optimality is numerical.” | **Fail** | It is an exact analytic theorem. |
| “Viazovska alone proved Leech optimality.” | **Fail** | Dimension 24 is collaborative (Cohn–Kumar–Miller–Radchenko–Viazovska). |
| “Lattice optimum automatically means global optimum.” | **Fail** | In general, non-lattice packings might win; the theorems rule that out in 8 and 24. |
| “This is only about root systems, not analysis.” | **Fail** | Fourier sign conditions and modular forms are the engine of the upper bound. |

---

## References and further reading

### Complete URL list (audit)

1. https://www.youtube.com/watch?v=fH6KNlUJux0  
2. https://www.youtube.com/watch?v=VCZeVsTb7DU  
3. https://www.youtube.com/watch?v=qr6ZbYancMY  
4. https://arxiv.org/abs/1603.04246  
5. https://arxiv.org/pdf/1603.04246  
6. https://www.mathunion.org/fileadmin/IMU/Prizes/Fields/2022/laudatio-mv.pdf  
7. https://www.quantamagazine.org/sphere-packing-solved-in-higher-dimensions-20160330/  
8. https://en.wikipedia.org/wiki/Sphere_packing  
9. https://en.wikipedia.org/wiki/Maryna_Viazovska  
10. https://www.mathunion.org/imu-awards/fields-medal/fields-medals-2022  
11. https://www.math.inc/sphere-packing  
12. https://en.wikipedia.org/wiki/E8_lattice  
13. https://en.wikipedia.org/wiki/Leech_lattice  
14. https://www.youtube.com/watch?v=OOMx2BHHWtE  

### Research pack

1. **M. Viazovska** (2017). The sphere packing problem in dimension 8. *Annals of Mathematics*.  
2. **H. Cohn, A. Kumar, S. D. Miller, D. Radchenko, M. Viazovska.** The sphere packing problem in dimension 24. *Annals of Mathematics*.  
3. **H. Cohn & N. Elkies.** New upper bounds on sphere packings I. *Annals of Mathematics*.  
4. Surveys / Quanta expositions on Viazovska’s work (for intuition).  
5. IMU Fields Medal 2022 — Maryna Viazovska.  
6. Background: Conway–Sloane, *Sphere Packings, Lattices and Groups* (classical lattice lore).

*Research note.* Optimality statements follow the published Annals papers. Figures are pedagogical schematics, not lattice renderings in 8D.

---

## Reference videos

- **xem trước** — [Einstein Lectures: Maryna Viazovska - The sphere packing problem](https://www.youtube.com/watch?v=fH6KNlUJux0) — Universität Bern, English. Watch first. “Einstein Lectures: Maryna Viazovska - The sphere packing problem” orients the lesson’s aim: Define packing density carefully (limit of covered volume fraction).
- [Maryna Viazovska: 2018 Breakthrough Prize Symposium](https://www.youtube.com/watch?v=VCZeVsTb7DU) — Breakthrough, English. A second pass once the main claim is in view: Define packing density carefully (limit of covered volume fraction).
- [What is...sphere packing?](https://www.youtube.com/watch?v=qr6ZbYancMY) — VisualMath, English. Further depth after the first two, still tied to this lesson: Define packing density carefully (limit of covered volume fraction).
