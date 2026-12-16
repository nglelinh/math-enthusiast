---
layout: post
title: "The Kakeya Conjecture"
chapter: '01'
order: 8
lang: en
categories:
- chapter01
---

> **Learning path A — Kakeya (3 steps)**  
> **1. You are here:** Ch.1 problem map (this page)  
> **2. Next:** [Ch.2 Wang lecture (Fields 2026)]({{ site.baseurl }}/contents/en/chapter02/02_15_Wang_Harmonic_Analysis/) — full theory  
> **3. Then:** [Ch.7 Kakeya studio]({{ site.baseurl }}/contents/en/chapter07/07_02_Explore_Kakeya/) — draw / code / write  
> *Time guide:* ~45 min map → ~2–3 h lecture → ~1–2 h studio.

Pick up a pencil—or imagine an idealized needle of length $$1$$ and thickness $$0$$—resting flat on a tabletop. Suppose you want to turn it completely around through **every direction**, while sweeping out **as little area as possible**. Spinning it around its midpoint sweeps a disk of area $$\pi/4 \approx 0.785$$. Sliding and rotating it like a three-point turn in a tight alleyway shrinks the region to a three-cusped **deltoid** of half that area, $$\pi/8 \approx 0.393$$. Around **1917**, **Sōichi Kakeya** asked how low the area can go.

A few years later, **Abram Besicovitch** shattered geometric intuition: you can pack a unit segment in **every single direction** inside a planar set of **arbitrarily small area**—in fact, of **Lebesgue measure zero**! A shape that occupies zero area can still point everywhere at once.

That paradox forced mathematicians to reach for finer rulers than area and volume: **Minkowski** and **Hausdorff dimension**. Even when volume vanishes, the **Kakeya set conjecture** asserts that any set in $$\mathbb{R}^n$$ containing a unit segment in every direction must still be **full-dimensional**: $$\dim_H(K) = \dim_M(K) = n$$. Roy Davies settled the plane ($$n=2$$) in 1971. Then, in **2025**, **Hong Wang** and **Joshua Zahl** proved the conjecture in **three dimensions**—a landmark triumph in geometric measure theory and harmonic analysis, and a central main part of the work recognized by Wang’s **2026 Fields Medal** (see the [Ch.2 Wang lecture]({{ site.baseurl }}/contents/en/chapter02/02_15_Wang_Harmonic_Analysis/)). Dimensions $$n \ge 4$$ remain wide open.

**Early distinction (do not skip).** Continuously *turning* one needle inside a region (a Kakeya needle set) and statically *hosting* a unit segment in every direction (a **Besicovitch / Kakeya set**) are closely related but not identical. Both probe the same deep question: how “thick” must a full set of directions be?

---

## Learning objectives

After this lecture you should be able to:

- Define a **Kakeya (Besicovitch) set** in $$\mathbb{R}^n$$ and distinguish it from continuous needle motion.
- Explain how a set can have **Lebesgue measure zero** yet positive (or even full) **Hausdorff dimension**, verifying this on the Cantor set and Koch curve.
- State the Kakeya set conjecture and its current status across dimensions ($$n = 1, 2, 3, \ge 4$$).
- Explain the **$$\delta$$-tube** reformulation and why heavy tube overlap in 3D is so hard to rule out.
- Credit **Wang–Zahl (2025)** jointly for $$n=3$$ and connect Kakeya to the **harmonic analysis tower** (Fourier restriction, Bochner–Riesz, local smoothing).

**Prerequisites.** Euclidean geometry, area/volume intuition, and logarithms. No graduate measure theory course is required—Hausdorff dimension and $$\delta$$-tubes are built from concrete examples below.

**Related lessons.** Continue to the [Ch.2 Wang lecture]({{ site.baseurl }}/contents/en/chapter02/02_15_Wang_Harmonic_Analysis/) and [Ch.7 Kakeya studio]({{ site.baseurl }}/contents/en/chapter07/07_02_Explore_Kakeya/). Compare solved vs. open research culture with the [Four Color Theorem]({{ site.baseurl }}/contents/en/chapter01/01_09_Four_Color_Theorem/).

---

## Key ideas: What Fields Sit Behind Kakeya?

Why did a playful 1917 needle-turning puzzle turn into the foundation of a Fields Medal a century later? Three intertwined areas of modern analysis live inside Kakeya.

### 1. Geometric Measure Theory (GMT)
Classical calculus measures smooth curves, surfaces, and solids. **Geometric measure theory** studies rough, fractured, and fractal sets where ordinary length, area, and volume break down—using **Hausdorff measure** and **Hausdorff dimension** to detect fine-scale complexity even when Lebesgue volume is zero.
- **Core questions:** How small can sets with prescribed geometric projections or directional segments be? When does zero volume still force full dimension?
- **Real-world reach:** Fractal antenna design, rough-surface physics, porous media, and multiscale image segmentation.

### 2. Harmonic Analysis and Wave Packets
**Harmonic analysis** decomposes signals and waves into frequencies via the Fourier transform. A localized high-frequency wave packet travels along a thin directional beam—mathematically, a **$$\delta$$-tube**! Asking how intensely waves propagating in all directions can interfere constructively at a single point translates directly into asking how tightly $$\delta$$-tubes can overlap in a Kakeya set.
- **Core questions:** How does the Fourier transform behave when restricted to curved surfaces like spheres (*Fourier restriction*)? How smoothly do solutions of the wave equation evolve (*local smoothing*)?
- **Real-world reach:** Medical MRI reconstruction, radar/sonar beamforming, seismic wave imaging, and wireless communications.

### 3. Incidence Geometry and Multiscale Induction
When you discretize Kakeya into a finite family of $$\delta$$-tubes pointing in separated directions, the problem becomes an **incidence geometry** question: how many tubes can pile onto the same tiny region (“grains”)? Modern proofs (Guth, Wang–Zahl) analyze overlap across a ladder of scales—a technique called **induction on scales**.
- **Core questions:** What structural patterns (stickiness, planiness, graininess) must appear whenever tubes overlap abnormally heavily?
- **Real-world reach:** Computational geometry, computer graphics ray-tracing, and combinatorial bounds in theoretical computer science.

---

### Short video: A needle turning inside a deltoid

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/kakeya-deltoid-needle_en.mp4"></video>
</div>

A needle of length 1 can turn through 180° inside a deltoid (a three-cusped curve) of area $$\pi/8 \approx 0.39$$, half the $$\pi/4 \approx 0.79$$ of the disc swept by spinning the needle about its centre. Besicovitch later showed that the area can be made as small as you like.


### Try it yourself: Turn the needle inside the deltoid

<div class="mex-explainer" data-mex="kakeya" data-lang="en"></div>


## 1. From a spinning needle to a set of directions

Around **1917**, **Sōichi Kakeya** asked—now in formal language—how small a planar region can be if a unit needle can be reversed continuously inside it: the precise form of the pencil thought experiment above.

**First improvements before the paradox:**
- Fix the needle’s midpoint: it sweeps a disk of radius $$1/2$$ with area $$\pi/4 \approx 0.785$$.  
- Allow **rotate-and-slide**: a **deltoid** region already halves that cost to area $$\pi/8 \approx 0.393$$.

![Disk vs deltoid needle regions]({{ site.baseurl }}/img/chapter_img/kakeya_deltoid_besicovitch_pmt.jpg)

*Figure. Two ways to turn a unit needle: fixed center (disk) vs rotate-and-slide (deltoid, area $$\pi/8$$). Portrait context: Abram Besicovitch (source: popular explainer, Pham Manh Tuyen).*

**Abram Besicovitch** then showed that related configurations can have **arbitrarily small area**—and that **static** sets containing a unit segment in every direction can have **measure zero**. A standard constructive picture is the **Perron tree**: repeatedly split triangles and slide pieces so directional “fans” heavily overlap; in the limit the covered area can tend to zero while every direction still appears.

![Perron-tree cut-and-slide]({{ site.baseurl }}/img/chapter_img/kakeya_perron_tree_pmt.jpg)

*Figure. Step in a Perron-tree rearrangement: overlapping directional clusters to shrink the covering region (source: same popular explainer).*

A modern **Kakeya set** (also **Besicovitch set**) in $$\mathbb{R}^n$$ is any set containing a unit segment in **every** direction. The segments need **not** be successive positions of one continuous motion: for each direction, some unit segment in that direction must lie in the set.

![Directions]({{ site.baseurl }}/img/chapter_img/kakeya_needle_directions.svg)

*Figure. Every direction appears as a unit segment; the containing set need not look solid.*

![Kakeya set as a star of directions]({{ site.baseurl }}/img/chapter_img/kakeya_set_directions_pmt.jpg)

*Figure. Intuition graphic: many unit segments in distinct directions sharing a common region (source: popular explainer).*

**Distinction (important):**
- **Needle motion:** continuous turning of one segment (Kakeya needle sets).  
- **Besicovitch set:** a static set hosting all directions at once.  

Both feed the same geometric theme: directional thickness.

### Continuous motion: the “squeegee” ladder (Mathologer)

A vivid continuous-motion story (unit segment = zero-width **squeegee**) runs:

1. **Parallel transfer warmup.** Between two *parallel* positions, slide along the line (zero area) then wipe with a far-away apex: the wiped area can be made smaller than any given $$\varepsilon>0$$, but not zero (you must angle at some moment).  
2. **Classical regions for a 180° turn.** Fixed midpoint → disk of radius $$1/2$$, area $$\pi/4\approx 0.785$$. Equilateral triangle of height 1 → area $$\approx 0.577$$. A **deltoid** (needle always touching three arcs) is smaller still.  
3. **Perron trees.** Cut the triangle into many thin triangles and **overlap** them into a tree of arbitrarily small area while keeping the directional tips.  
4. **Magic transfer + three trees.** When stuck inside a tree, reuse the parallel-transfer swipe between nearly parallel edges (wedges negligible if the corridor is long). One tree supports about $$60^\circ$$; **three trees** chained by transfers give a continuous **180°** turn—the iconic **Kakeya fish**. Finer branching + longer corridors ⇒ total swept area $$<\varepsilon$$ for any $$\varepsilon>0$$.  
5. **Limit.** A limiting sequence produces a **measure-zero** set that still contains a unit segment in every direction—the static Besicovitch object that feeds the modern dimension conjecture (Ch.2 Wang–Zahl for $$n=3$$).

![Parallel transfer wipe]({{ site.baseurl }}/img/chapter_img/kakeya_squeegee_parallel_transfer_mathologer.jpg)

*Figure. Parallel transfer: two thin triangular wipes connecting green and blue positions (Mathologer squeegee warmup).*

![Disk, triangle, deltoid areas]({{ site.baseurl }}/img/chapter_img/kakeya_disk_triangle_deltoid_mathologer.jpg)

*Figure. Continuous-motion regions: disk $$\approx 0.785$$, equilateral triangle $$\approx 0.577$$, deltoid smaller (Mathologer, squeegee approach).*

![Perron tree from subdivided triangle]({{ site.baseurl }}/img/chapter_img/kakeya_perron_tree_mathologer.jpg)

*Figure. Overlap thin triangles into a Perron tree of much smaller area (Mathologer).*

![Magic parallel transfer on a tree]({{ site.baseurl }}/img/chapter_img/kakeya_magic_transfer_mathologer.jpg)

*Figure. “Magic” parallel transfer between branches—deep-link [t≈10:32](https://www.youtube.com/watch?v=IM-n9c-ARHU&t=632s) (Mathologer).*

![Kakeya fish for 180°]({{ site.baseurl }}/img/chapter_img/kakeya_fish_180_mathologer.jpg)

*Figure. Three-tree “Kakeya fish” arrangement for a continuous 180° turn of arbitrarily small area (Mathologer).*

---

## 2. Measure zero is possible; full dimension may still be forced

Besicovitch constructed planar Kakeya sets of Lebesgue measure zero by iterated cutting-and-sliding (Venetian-blind / Perron-tree rearrangements). Higher dimensions also admit measure-zero Kakeya sets.

**Why dimension, not only area?** A point and a line both have area zero, yet they are not the same size. **Minkowski (box-counting) dimension** tracks how the number of $$\varepsilon$$-boxes needed to cover a set grows as $$\varepsilon\to 0$$: roughly $$N(\varepsilon)\asymp \varepsilon^{-d}$$. Familiar values: segment $$d=1$$, square $$d=2$$; fractals can have non-integer $$d$$ (e.g. Koch curve $$\approx 1.26$$, Sierpiński gasket $$\approx 1.58$$).

**Hausdorff dimension** is a more flexible cover-based size (unequal pieces allowed). For many “nice” sets the two dimensions agree; for wild sets they can differ. The Kakeya conjecture asks for **full** dimension of the ambient space.

![Minkowski vs Hausdorff covers]({{ site.baseurl }}/img/chapter_img/kakeya_minkowski_vs_hausdorff_pmt.jpg)

*Figure. Uniform grid covers (Minkowski) vs adaptive multi-scale covers (Hausdorff) — different rulers for “how big is a zero-area set?” (source: popular explainer).*

![Measure vs dimension]({{ site.baseurl }}/img/chapter_img/measure_vs_dimension.svg)

*Figure. Volume and dimension measure different kinds of size.*

---

### Worked Example 1: Zero Length, Positive Dimension — The Middle-Third Cantor Set by Hand

How can a set have **Lebesgue measure zero** yet still be “rich” enough to have positive Hausdorff dimension? Let’s compute the classic **middle-third Cantor set** $$C \subset [0,1]$$ by hand:

Start with $$C_0 = [0,1]$$ (length $$1$$). At each step $$k$$, remove the open middle third of every remaining interval:
- Step 1: $$2$$ intervals of length $$1/3$$ → total length $$= 2/3$$.
- Step 2: $$4$$ intervals of length $$1/9$$ → total length $$= 4/9$$.
- Step $$k$$: $$N_k = 2^k$$ intervals of length $$\delta_k = 3^{-k}$$ → total length $$= (2/3)^k$$.

Now measure $$C = \bigcap_{k=0}^{\infty} C_k$$ with two different rulers:

1. **Lebesgue measure (1D length):**
   $$
   |C| = \lim_{k\to\infty} \left(\frac{2}{3}\right)^k = 0.
   $$
   Its total length vanishes completely!
2. **Hausdorff / box-counting dimension:**
   At scale $$\delta_k = 3^{-k}$$, we cover $$C$$ by $$N_k = 2^k$$ intervals. Compute the $$s$$-dimensional cover sum:
   $$
   \sum_{i=1}^{N_k} (\mathrm{diam}\, C_i)^s = 2^k \cdot (3^{-k})^s = \left(\frac{2}{3^s}\right)^k.
   $$
   - If $$s < \dfrac{\log 2}{\log 3}$$, then $$2/3^s > 1$$, so the sum blows up to $$\infty$$.
   - If $$s > \dfrac{\log 2}{\log 3}$$, then $$2/3^s < 1$$, so the sum collapses to $$0$$.
   - At the exact jump $$s = \dfrac{\log 2}{\log 3} \approx 0.6309$$, the sum equals $$1$$ for every $$k$$!

**Moral:** Zero length does **not** mean zero dimension. A Besicovitch set in $$\mathbb{R}^3$$ is the three-dimensional cousin of this miracle: its 3D volume can be $$0$$, yet Wang–Zahl (2025) proved its Hausdorff dimension is still **all the way up at $$3$$**.

---

### What “dimension” means (before Hausdorff)

**Number of dimensions** is a way to count how many **independent directions** of motion a space allows.

- On a flat sheet of paper (**2D**), you can move left–right and forward–back—two independent directions.  
- Inside a room (**3D**), you also move up–down—three independent directions.

Each dimension is one independent way to move. In the Kakeya story, the ambient dimension controls how hard “hosting every direction” becomes: the plane already admits Besicovitch’s area-zero surprises; **3D** opened a deeper world of ideas that eventually led to the deep tube-and-multiscale proofs of **Wang–Zahl (2025)**.

**Everyday sizes, then fractals.**

- A thin wire: move along one path and you meet every point of the wire—**1-dimensional** intuition.  
- A sheet of paper: you need two directions (horizontal and vertical) to reach every point—**2-dimensional**.  
- A solid cube: add up–down—**3-dimensional**.  

Now look at a coastline or a snowflake curve. From far away it may look like a simple curve (near 1D); zoom in and wiggles appear at every scale. **Hausdorff dimension** captures that by allowing **non-integer** values. The classical **Koch snowflake curve** has Hausdorff dimension about $$1.26$$: rougher than a line, yet not filling a whole plane.

**Kakeya in 3D, in one sentence of intuition.** A Kakeya set in $$\mathbb{R}^3$$ may still have **volume zero**, but the conjecture (now a theorem of Wang–Zahl) says its Hausdorff dimension must still equal **3**. In other words: you cannot “thin it out” into something only as complex as a surface or a curve; geometrically it must remain **fully 3-dimensional** in the Hausdorff sense—even if Lebesgue volume vanishes.

### Covering by small balls: the main idea behind “fractional” dimension

Instead of asking only “how many integer dimensions does this object have?”, ask:

> How many small balls of radius $$r$$ do I need to cover the set as $$r\to 0$$?

Rough scaling (Minkowski / box-counting flavor):

| Object | Cover scale $$r$$ | Number of pieces needed (order of) |
|--------|-------------------|--------------------------------------|
| Unit segment | length $$r$$ | $$\sim 1/r = 1/r^{1}$$ |
| Unit square | side $$r$$ | $$\sim 1/r^{2}$$ |
| Unit cube | side $$r$$ | $$\sim 1/r^{3}$$ |

If a set needs about $$1/r^{d}$$ balls of radius $$r$$, then $$d$$ is its dimension. The miracle of fractal geometry is that $$d$$ need **not** be an integer: it can be $$1.26$$ or $$2.58$$.

**Hausdorff measure** makes this precise (formal ladder in the next subsection). Roughly: sum the diameters of covering balls raised to a power $$s$$, take a limit as the covers get fine, and look for a **critical** $$s$$:

- if $$s$$ is too small, that “$$s$$-content” is typically **infinite**;  
- if $$s$$ is too large, it collapses to **0**.  

The jump value is the **Hausdorff dimension**. In Kakeya, one therefore asks not only “is the set large in volume?” but “**at every fine scale**, how complex is it?” That multiscale question is why a theorem about full dimension 3 is deep—and why Wang–Zahl’s result is so striking.

### Worked fractal: Koch curve (self-similar warm-up)

The **Koch curve** is the classic classroom fractal. Start with a unit segment. At each step: divide every segment into three equal parts, remove the middle third, and replace it by the other two sides of an equilateral triangle. After step 1 you have **4** segments of length $$1/3$$; after step 2, **16** of length $$1/9$$; after step 3, **64** of length $$1/27$$; and so on.

For a self-similar set made of $$N$$ copies scaled by factor $$r$$, the similarity dimension solves

$$
N = \Bigl(\frac{1}{r}\Bigr)^{d} \qquad\text{i.e.}\qquad d = \frac{\log N}{\log(1/r)}.
$$

Koch: $$N=4$$, $$r=1/3$$, so

$$
d = \frac{\log 4}{\log 3} \approx 1.26186.
$$

In plain language: rougher than a straight line, not filling the plane. For **Kakeya sets**, self-similarity of this clean type is usually unavailable—so one needs the general Hausdorff covering definition above, not only the log-ratio formula. That is one reason Kakeya is much harder than computing the dimension of a classical fractal.

### Hausdorff dimension more carefully (gauge functions)

A short formal ladder (reconstructed from the CHALK lecture [What is Hausdorff Dimension?](https://www.youtube.com/watch?v=LJcWhcM4okQ); deep-link [`&t=19s`](https://www.youtube.com/watch?v=LJcWhcM4okQ&t=19s)):

**1. Scaling intuition.** Stretch a set by factor $$2$$: a segment becomes $$2=2^1$$ copies (dim $$1$$); a filled square becomes $$4=2^2$$ copies (dim $$2$$); a Sierpiński gasket becomes $$3$$ copies, so dim $$=\log_2 3$$. Dimension is “how stuff scales.” (Same idea as the covering table and Koch formula above, now in laboratory form.)

![Scaling intuition]({{ site.baseurl }}/img/chapter_img/hausdorff_scaling_intuition_chalk.jpg)

*Figure. Scaling examples on the board: line, square, Sierpiński (source: CHALK).*

**2. Wrong measure sandwich.** Measure a filled square with **length** ($$s=1$$): need infinitely many segments ($$\infty$$). With **area** ($$s=2$$): finite positive. With **volume** ($$s=3$$): $$0$$. Dimension is the critical scale parameter where the “measure” drops from $$\infty$$ to $$0$$.

![Wrong measure on a square]({{ site.baseurl }}/img/chapter_img/hausdorff_wrong_measure_square_chalk.jpg)

*Figure. Length / area / volume applied to a square (source: CHALK).*

**3. Gauge functions.** A **gauge** $$\varphi\colon[0,\infty)\to[0,\infty)$$ satisfies $$\varphi(0)=0$$, is nondecreasing, positive on $$(0,\infty)$$, and continuous at $$0$$. Length corresponds (up to constants) to $$\varphi(t)=t$$; area to $$\varphi(t)=t^2$$.

![Gauge function definition]({{ site.baseurl }}/img/chapter_img/hausdorff_gauge_function_def_chalk.jpg)

*Figure. Gauge function axioms (source: CHALK).*

**4. Outer content and Hausdorff measure.** A **$$\delta$$-cover** of $$A$$ is a countable cover by sets of diameter $$\le\delta$$. Define

$$
\mathcal{H}^\delta_\varphi(A)=\inf\Bigl\{\sum_i \varphi\bigl(\mathrm{diam}(C_i)\bigr): \{C_i\}\ \text{is a }\delta\text{-cover of }A\Bigr\},
$$

then $$\mathcal{H}_\varphi(A)=\lim_{\delta\to 0}\mathcal{H}^\delta_\varphi(A)$$ (Hausdorff measure induced by $$\varphi$$). For $$\varphi(t)=t^s$$ one writes $$\mathcal{H}^s$$ for the **$$s$$-dimensional Hausdorff measure**.

![Hausdorff outer measure]({{ site.baseurl }}/img/chapter_img/hausdorff_outer_measure_def_chalk.jpg)

*Figure. $$\mathcal{H}^\delta_\varphi$$ as an infimum over $$\delta$$-covers (source: CHALK).*

**5. Critical $$s$$ is the dimension.** If $$\mathcal{H}^{s_0}(A)<\infty$$, then typically $$\mathcal{H}^s(A)=0$$ for all $$s>s_0$$ (and $$\mathcal{H}^s(A)=\infty$$ for small $$s$$). The **Hausdorff dimension** is that jump:

$$
\dim_H(A)=\inf\{s\ge 0:\ \mathcal{H}^s(A)=0\}=\sup\{s\ge 0:\ \mathcal{H}^s(A)=\infty\}.
$$

![Critical s for Hausdorff dimension]({{ site.baseurl }}/img/chapter_img/hausdorff_dimension_critical_s_chalk.jpg)

*Figure. From gauge to $$\mathcal{H}^s$$ and the critical-$$s$$ picture (source: CHALK).*

**Kakeya link.** A Besicovitch set can have **Lebesgue measure zero** while still having large Hausdorff dimension. The Kakeya set conjecture says a set with a unit segment in every direction in $$\mathbb{R}^n$$ must satisfy $$\dim_H=\dim_M=n$$—exactly “full dimension despite possible zero volume.”

**Roy Davies (1971)** proved that every planar Kakeya set nonetheless has **Hausdorff dimension 2**. Paradox:

$$
|E|=0 \quad\text{possible, yet}\quad \dim_H(E)=2.
$$

### Estimating $$\dim_H$$: upper bounds and the Mass Distribution Principle

Directly computing $$\mathcal{H}^s$$ is hard (variable-size covers + nested lim/inf). In practice one **estimates** dimension. Companion lecture: [CHALK — Methods for Estimating Hausdorff Dimension](https://www.youtube.com/watch?v=FQXbRGmAbUY) (~9.4 min).

**Upper bound (covering counts).** Suppose $$A$$ can be covered by $$N_k$$ sets of diameter at most $$\delta_k$$, with $$\delta_k\to 0$$. Then

$$
\dim_H(A)\ \le\ \liminf_{k\to\infty}\frac{\log N_k}{-\log \delta_k}.
$$

*Sketch.* That cover is a $$\delta_k$$-cover, so $$\mathcal{H}^{\delta_k}_s(A)\le N_k\,\delta_k^s$$. If $$s$$ exceeds the liminf, then $$N_k\delta_k^s\to 0$$, hence $$\mathcal{H}^s(A)=0$$, so $$\dim_H(A)\le s$$.

![Upper bound via covers]({{ site.baseurl }}/img/chapter_img/hausdorff_upper_bound_cover_chalk.jpg)

*Figure. Covering-number upper bound for $$\dim_H$$ (source: CHALK, estimating-dimension lecture).*

**Lower bound (Mass Distribution Principle).** Let $$\mu$$ be a measure supported on $$A$$ with $$0<\mu(A)<\infty$$. Suppose for some $$s$$ there exist $$C,\varepsilon>0$$ such that

$$
\mu(U)\ \le\ C\,(\mathrm{diam}\,U)^s
\quad\text{for all }U\text{ with }\mathrm{diam}\,U<\varepsilon.
$$

Then $$\mathcal{H}^s(A)\ge \mu(A)/C>0$$, and therefore $$\dim_H(A)\ge s$$.

*Sketch.* For any cover $$\{U_i\}$$ of $$A$$ by small sets: $$0<\mu(A)\le\sum\mu(U_i)\le C\sum(\mathrm{diam}\,U_i)^s$$. Divide by $$C$$ and take the infimum over covers, then let the diameter cap tend to $$0$$.

![Mass Distribution Principle statement]({{ site.baseurl }}/img/chapter_img/hausdorff_mdp_statement_chalk.jpg)

*Figure. MDP hypotheses (source: CHALK).*

![Mass Distribution Principle proof]({{ site.baseurl }}/img/chapter_img/hausdorff_mdp_proof_chalk.jpg)

*Figure. MDP conclusion $$\mathcal{H}^s(A)\ge\mu(A)/C$$ and $$\dim_H(A)\ge s$$ (source: CHALK).*

**Kakeya theory uses both sides.** Ambient space always gives the cheap upper bound $$\dim_H\le n$$. The hard work historically was **lower** bounds (Wolff, Bourgain, …; sticky case; Wang–Zahl full equality in $$3$$D). Mass-distribution / Frostman-type measures are standard GMT tools for forcing dimension up.

---

## 3. The Kakeya set conjecture

<div class="textbook-statement" markdown="1">
**Conjecture.** Every Kakeya set $$K\subset\mathbb{R}^n$$ satisfies $$\dim_H(K)=\dim_M(K)=n$$.
</div>

| $$n$$ | Status |
|-------|--------|
| 1 | Trivial |
| 2 | Proved (Davies, 1971) |
| 3 | Proved (**Wang–Zahl**, 2025) |
| $$\ge 4$$ | Open (partial lower bounds) |

<div class="textbook-theorem" markdown="1">
**Theorem (Wang–Zahl, 2025).** Every Kakeya set in $$\mathbb{R}^3$$ has Hausdorff and Minkowski dimension 3.  
Source: [arXiv:2502.17655](https://arxiv.org/abs/2502.17655) (*Volume estimates for unions of convex sets…*).
</div>

![Wang–Zahl 2025 statement]({{ site.baseurl }}/img/chapter_img/kakeya_wang_zahl_2025_pmt.jpg)

*Figure. Popular-video card of the 2025 breakthrough: $$\dim_H(K)=\dim_M(K)=3$$ in $$\mathbb{R}^3$$ (source: Pham Manh Tuyen explainer; primary source is the arXiv paper).*

They do **not** claim positive volume. Measure zero remains compatible with dimension 3.

---

## 4. Why three dimensions is hard: δ-tubes

Thicken each zero-width segment to a thin cylinder (**$$\delta$$-tube**) of length $$1$$ and radius $$\delta$$. The Kakeya conjecture becomes a concrete volume question: *how small can the union of many $$\delta$$-tubes pointing in $$\delta$$-separated directions be?*

![δ-tubes]({{ site.baseurl }}/img/chapter_img/kakeya_delta_tubes.svg)

*Figure. Heavy overlap is the analytic difficulty.*

---

### Worked Example 2: Counting 3D $$\delta$$-Tube Volume at $$\delta = 0.01$$

Let’s put real numbers on the 3D $$\delta$$-tube problem so it feels tangible instead of abstract. Set $$\delta = 0.01 = 10^{-2}$$:

1. **How many $$\delta$$-separated directions exist in 3D?**
   Directions live on the unit sphere $$S^2$$ (surface area $$4\pi$$). Each directional cap of radius $$\delta$$ has area $$\sim \delta^2 = 10^{-4}$$, so there are roughly
   $$
   M \sim \delta^{-2} = 10{,}000 \text{ separated directions.}
   $$
2. **Volume of one $$\delta$$-tube:**
   A cylinder of length $$1$$ and radius $$\delta = 0.01$$ has volume
   $$
   \operatorname{Vol}(T) = \pi \delta^2 \cdot 1 \approx 3.14 \times 10^{-4}.
   $$
3. **Total raw volume if no tubes overlapped:**
   $$
   M \cdot \operatorname{Vol}(T) \approx 10{,}000 \times 3.14 \times 10^{-4} \approx 3.14 \quad (\text{order } \delta^0 = 1).
   $$
4. **What does full dimension 3 mean for the union $$U = \bigcup_{i=1}^M T_i$$?**
   If tubes overlapped heavily enough to crush $$\operatorname{Vol}(U)$$ down to $$\delta^{0.5} = 0.1$$ (meaning an average point is hit by $$\sim 30$$ tubes), that would correspond to dimension $$3 - 0.5 = 2.5$$. Proving **dimension 3** means proving that for every tiny $$\varepsilon > 0$$, no matter how cleverly you slide those $$10{,}000$$ tubes around, their union still satisfies
   $$
   \operatorname{Vol}\Bigl(\bigcup_{i=1}^M T_i\Bigr) \ge c_\varepsilon\, \delta^{\varepsilon}.
   $$
   You *can* lose a tiny logarithmic factor (that’s how Besicovitch gets measure zero in the limit!), but you can **never** lose a power of $$\delta$$!

---

If tubes barely overlap, volume is automatically large. Massive overlap is possible only when tubes organize into rigid geometric patterns; multiscale arguments turn that forced structure into better volume bounds (self-improvement). The Wang–Zahl paper is ~127 pages of that geometry.

Sticky Kakeya (Wang–Zahl, *J. Amer. Math. Soc.* 2026) was a major intermediate case.

---

## 5. Why harmonic analysis cares

Kakeya is not a puzzle in isolation. Directional tube configurations control:

- **Fourier restriction** and wave packets;  
- **local smoothing** for the wave equation;  
- distance and Furstenberg-type problems in geometric measure theory.

Wang’s Fields citation explicitly lists multiscale/decoupling work on planar local smoothing, restriction, Falconer, Furstenberg, and Kakeya 3D ([IMU citation PDF](https://www.mathunion.org/fileadmin/documents/2026-07/Hong_Wang_Citations.pdf)).

![Kakeya to HA]({{ site.baseurl }}/img/chapter_img/kakeya_to_harmonic_analysis.svg)

*Figure. From tube geometry to Fourier/PDE themes.*

### The “tower” of conjectures (popular map)

A clear public narrative (Quanta Magazine, with interviews of **Terence Tao**, **Jonathan Hickman**, **Hong Wang**, **Joshua Zahl**) presents Kakeya as the **base of a hierarchy** in modern harmonic analysis:

1. **Kakeya set conjecture** (geometry of directions / tubes).  
2. **Fourier restriction** — how the Fourier transform behaves when restricted to a curved surface (e.g. a sphere).  
3. **Bochner–Riesz** — “clean up” edges of a signal via Fourier methods without introducing distortion.  
4. **Local smoothing** — quantitative control of **wave propagation** (PDE).

If Kakeya were false in a dimension, large parts of the tower would fail with it. If Kakeya methods work, they may help **climb** the tower. The Wang–Zahl 3D theorem is therefore bigger than a single geometric curiosity: it is widely described as a once-in-a-generation development in harmonic analysis (see Quanta’s phrasing and Tao’s comments in the video).

**Historical hinge (Fefferman).** In the 1970s, **Charles Fefferman** made Kakeya central to analysis by using Kakeya-type geometry in surprising ways related to multipoint Fourier reconstruction in higher dimensions—an early hard link between needle sets and the Fourier transform.

![Restriction level of the tower]({{ site.baseurl }}/img/chapter_img/kakeya_tower_restriction_quanta.jpg)

*Figure. Restriction conjecture as a higher level of the analysis tower (source: Quanta Magazine Kakeya video).*

![Bochner–Riesz level]({{ site.baseurl }}/img/chapter_img/kakeya_tower_bochner_riesz_quanta.jpg)

*Figure. Bochner–Riesz conjecture in the same tower narrative (source: Quanta).*

![Local smoothing level]({{ site.baseurl }}/img/chapter_img/kakeya_tower_local_smoothing_quanta.jpg)

*Figure. Local smoothing (wave equation) near the top of the popular hierarchy (source: Quanta).*

---

### Explanation: From a Turning Needle to the 2025 Wang–Zahl Proof

How do you get from a 1917 geometry riddle to a 127-page breakthrough in 3D? Follow these four steps slowly.

#### Step 1: Why 2D fell in 1971, while 3D stayed open for 54 years
In the plane ($$\mathbb{R}^2$$), two non-parallel lines **always** intersect at a point! That rigid fact lets you bound tube overlap in 2D by simple double-counting of pairwise intersections (Davies, 1971). In $$\mathbb{R}^3$$, two random lines almost always **miss** each other completely—they are skew. Because 3D tubes have so much extra room to dodge or brush past one another inside thin planes or curved surfaces, pairwise intersection counting stalls far below dimension $$3$$ (Wolff’s famous “hairbrush” argument only reached dimension $$5/2 = 2.5$$).

#### Step 2: Why extreme overlap forces geometric structure ("stickiness" and "grains")
Suppose someone handed you a hypothetical 3D Kakeya set of dimension $$< 3$$—meaning its $$\delta$$-tubes pack abnormally tightly. Wang and Zahl’s strategy (building on Katz, Tao, and Guth) exploits a dichotomy: tubes can only overlap heavily if they organize into special multiscale structures—either **sticky** (bundles of thin $$\delta$$-tubes clustering inside thicker $$\rho$$-tubes across scales) or **grainy** (tubes piling up inside tiny flat rectangular slabs called *grains*).

#### Step 3: Climbing via induction on scales without losing the signal
Once you classify how tubes cluster at an intermediate scale $$\rho \in (\delta, 1)$$, you apply an inductive volume bound at the coarse scale (bundles of size $$\rho$$) and another at the fine scale (thin tubes inside each bundle), then multiply the two gains together! The legendary headache—nicknamed the “Chinese whispers” problem—was that tiny efficiency losses at each scale snowballed across many scales. Wang and Zahl’s 2025 breakthrough introduced a cleaner, stronger statement about unions of **convex sets** that closes the induction with zero fatal loss.

#### Step 4: What Wang–Zahl proved—and what remains open
Their theorem proves $$\dim_H(K) = \dim_M(K) = 3$$ for every Kakeya set in $$\mathbb{R}^3$$. Importantly, it does **not** prove positive 3D volume (Besicovitch sets of volume $$0$$ still exist!), and it does **not** yet settle the Kakeya conjecture in dimensions $$n \ge 4$$, where even higher-dimensional curved algebraic traps (like thin neighborhoods of 3D hypersurfaces) await new ideas.

---

### 2025 proof ideas (slogan level)

From the same Quanta reconstruction (details in Ch.2 Wang + arXiv:2502.17655):

- **3D tubes** behave differently from 2D rectangles (they “miss” more often).  
- **Sticky Kakeya** (Wang–Zahl, 2022 / JAMS 2026) was a structured intermediate case.  
- **Graininess** (after ideas of Guth): extreme compression forces small “grains” where many tubes cluster.  
- **Induction on scales** raises the lower bound on dimension step by step; controlling **loss** at each scale (the “Chinese whispers” failure mode) is the technical heart.  
- Outcome: every Kakeya set in $$\mathbb{R}^3$$ has Hausdorff and Minkowski dimension **3**. Dimensions $$\ge 4$$ remain open.

![Grains and multiscale tubes]({{ site.baseurl }}/img/chapter_img/kakeya_grains_induction_quanta.jpg)

*Figure. Popular graphic of multiscale tube/grain structure (source: Quanta).*

---

## 6. How this problem page relates to the rest of the collection

| Location | Role |
|----------|------|
| **Ch.1 (this page)** | Problem map: statement, status, why hard, links |
| **Ch.2 Wang essay** | Full lecture: history, tubes, strategy outline, portfolio |
| **Ch.7 Kakeya exploration** | Hands-on prompts: draw, code, redefine “small” |
| **Ch.2 survey (combinatorics)** | Incidence geometry cousins |

Read order suggestion: this map → Wang flagship → exploration studio.

---

## Common misconceptions

| Claim | Verdict | Correction |
|-------|---------|------------|
| “Kakeya sets must have positive volume.” | Fail | Measure zero is possible; conjecture is about dimension. |
| “Wang alone solved 3D Kakeya.” | Fail | Joint with Joshua Zahl. |
| “The conjecture is settled in all dimensions.” | Fail | $$n\ge 4$$ open. |
| “Needle continuous motion = Besicovitch set.” | Fail | Related, not identical. |

---

## Popular video sources

Use for **intuition only**; theorems live in Ch.2 Wang + arXiv.

### ★ 2025 story (English — Quanta Magazine) — recommended first overview

- **Source video:** [A Once-in-a-Century Proof: The Kakeya Conjecture — Quanta Magazine](https://www.youtube.com/watch?v=5J3tYU_-IZI) (~15 min; accessed 2026-08-03).  
  Needle → Besicovitch → Davies → **Fefferman/Fourier hinge** → **tower** (restriction / Bochner–Riesz / local smoothing) → sticky + grains + induction on scales → Wang–Zahl 3D.  
  Features interviews with Tao, Hickman, Wang, Zahl.  
  Companion article: [Quanta written piece (2025-03-14)](https://www.quantamagazine.org/once-in-a-century-proof-settles-maths-kakeya-conjecture-20250314/).  
  *Note:* Quanta’s video description corrects some on-screen Hausdorff-box graphics; prefer formal CHALK lessons for definitions of $$\dim_H$$.

### A. Hausdorff dimension formal intro (English — CHALK, part 1)

- **Source video:** [What is Hausdorff Dimension? Intuition, Gauge Functions, and Hausdorff Measures — CHALK](https://www.youtube.com/watch?v=LJcWhcM4okQ) (~13.3 min; accessed 2026-08-03).  
  Scaling → wrong-measure sandwich → gauge functions → $$\mathcal{H}^\delta_\varphi$$ → $$\mathcal{H}^s$$ → critical $$s=\dim_H$$.  
  Deep-link **[t≈0:19](https://www.youtube.com/watch?v=LJcWhcM4okQ&t=19s)** (`&t=19s`) into the lecture proper (after intro).  
  Best companion for §2 “Hausdorff more carefully” above.

### A′. Estimating Hausdorff dimension (English — CHALK, part 2)

- **Source video:** [Methods for Estimating Hausdorff Dimension: Bounds and The Mass Distribution Principle — CHALK](https://www.youtube.com/watch?v=FQXbRGmAbUY) (~9.4 min; accessed 2026-08-03).  
  Why direct computation is hard → covering upper bound $$\liminf\log N_k/(-\log\delta_k)$$ → **Mass Distribution Principle** for lower bounds.  
  Companion to part 1; pairs with §2 “Estimating $$\dim_H$$” above.

### B. Continuous needle construction (English — Mathologer)

- **Source video:** [The Kakeya needle problem (the squeegee approach) — Mathologer](https://www.youtube.com/watch?v=IM-n9c-ARHU) (~16.8 min; accessed 2026-08-03).  
  Best for **continuous motion**: parallel transfer → disk/triangle/deltoid → Perron trees → three-tree fish → limit measure-zero set with all directions.  
  Deep-link **[t≈10:32](https://www.youtube.com/watch?v=IM-n9c-ARHU&t=632s)** (`&t=632s`) — magic parallel transfer on a tree; then continue through 60° and the fish.  
  Description also points to Terry Tao surveys for the deep end (harmonic analysis / GMT).

### C. Geometry-first Vietnamese explainer (Minkowski/Hausdorff)

- **Source video:** [Giả Thuyết Kakeya… (Pham Manh Tuyen)](https://www.youtube.com/watch?v=XUkfpgFakMQ) (~15 min; accessed 2026-08-03).  
  Chapter marks: Fields 2026; disk/deltoid; Perron tree; Kakeya-set definition; box-counting → Hausdorff; Davies + 3D tubes; Wang–Zahl + open $$n\ge 4$$.

### D. Shorter race-history Vietnamese explainer

- **Source video:** [Phỏng Đoán Kakeya… (TOÁN PRO)](https://www.youtube.com/watch?v=pxVMKoZsVc8) (~8.7 min; accessed 2026-08-03).  
  Start around **t=3:38** (`&t=218s`) for Besicovitch, then Wolff/Bourgain → sticky → 2025.

![Area can approach zero]({{ site.baseurl }}/img/chapter_img/kakeya_area_to_zero_toanpro.jpg)

*Figure. Popular-video graphic $$A\to 0$$ while all directions remain (source: TOÁN PRO).*

![Besicovitch: 2D area solved]({{ site.baseurl }}/img/chapter_img/kakeya_besicovitch_solved_toanpro.jpg)

*Figure. Checkpoint slide: Besicovitch settles the 2D area problem (TOÁN PRO, ~t=3:38).*

![Bourgain and the lower-bound race]({{ site.baseurl }}/img/chapter_img/kakeya_bourgain_toanpro.jpg)

*Figure. Popular-video card on Bourgain’s improvements in the Kakeya dimension race (TOÁN PRO).*

**Caution (especially VI auto-captions).** Names/years often mangled (e.g. “Kakja”, “1977” for Kakeya 1917, “Hous Dof”, “Minsky”, “Josu”, “Furier”, “caca needle”). Prefer standard names: **Kakeya (1917)**, **Besicovitch**, **Perron tree**, **Hausdorff**, **Minkowski**, **Davies**, **Wolff**, **Bourgain**, **Joshua Zahl**, **Hong Wang**, **Fourier**, **Terry Tao**.

---

## Video sources (math-video-researcher pack)

The section above already ranks orientation videos. Canonical pack (all URLs, Mode B status table, learning path): `research/video-research/Kakeya_Conjecture/`.

**Status reminder (as of 2026):** 3D Kakeya *set* conjecture **proved** (Wang–Zahl 2025); dimensions $$n\ge 4$$ and stronger maximal-function forms largely **open**. Videos are for intuition and culture—not a substitute for Ch.2 / arXiv.

---


### Transcript & frames (flagship extract)

Caption transcripts and time-chunk units for pack videos: `research/video-research/Kakeya_Conjecture/transcripts/` · status: `research/video-research/Kakeya_Conjecture/TRANSCRIPT_STATUS.md` · master list: `research/video-research/FLAGSHIP_TRANSCRIPTS.md`.

Captions are auto-downloaded (yt-dlp); treat as navigation aids, not as a substitute for the lesson text.


![Flagship video sample frame]({{ site.baseurl }}/img/video_research/flagships/kakeya_quanta_frame01.jpg)

*Figure. Sample still from a primary flagship video (see pack for timestamps).*

## References

Full bibliography: `research/video-research/Kakeya_Conjecture/references.md`.

### Papers and author writing

1. H. Wang & J. Zahl — [arXiv:2502.17655](https://arxiv.org/abs/2502.17655) (2025, 3D set conjecture).  
2. H. Wang & J. Zahl — Sticky Kakeya, *JAMS* / [arXiv:2210.09581](https://arxiv.org/abs/2210.09581).  
3. T. Tao — [blog: 3D Kakeya after Wang–Zahl](https://terrytao.wordpress.com/2025/02/25/the-three-dimensional-kakeya-conjecture-after-wang-and-zahl/); [2014 stickiness notes](https://terrytao.wordpress.com/2014/05/07/stickiness-graininess-planiness-and-a-sum-product-approach-to-the-kakeya-problem/).  
4. R. O. Davies (1971); I. Łaba surveys; IMU Fields 2026 — Hong Wang citation.  

### Videos and news

5. Quanta video: https://www.youtube.com/watch?v=5J3tYU_-IZI · [article](https://www.quantamagazine.org/once-in-a-century-proof-settles-maths-kakeya-conjecture-20250314/)  
6. Mathologer: https://www.youtube.com/watch?v=IM-n9c-ARHU  
7. CHALK Hausdorff: https://www.youtube.com/watch?v=LJcWhcM4okQ · MDP: https://www.youtube.com/watch?v=FQXbRGmAbUY  
8. VI: https://www.youtube.com/watch?v=XUkfpgFakMQ · https://www.youtube.com/watch?v=pxVMKoZsVc8  
9. IAS Ideas: https://www.ias.edu/ideas/three-dimensional-breakthrough  
10. Wikipedia — [Kakeya set](https://en.wikipedia.org/wiki/Kakeya_set)  

### In this collection

11. [Wang Ch.2]({{ site.baseurl }}/contents/en/chapter02/02_15_Wang_Harmonic_Analysis/); [Explore Kakeya]({{ site.baseurl }}/contents/en/chapter07/07_02_Explore_Kakeya/). Pack: `research/video-research/Kakeya_Conjecture/`.

---

## Further directions

**Continue Learning path A**

1. Done: Ch.1 map (this page).  
2. **Next →** [Wang Ch.2 full lecture]({{ site.baseurl }}/contents/en/chapter02/02_15_Wang_Harmonic_Analysis/).  
3. **Then →** [Ch.7 Kakeya studio]({{ site.baseurl }}/contents/en/chapter07/07_02_Explore_Kakeya/).  

Optional media: start with [Quanta Kakeya 2025 story](https://www.youtube.com/watch?v=5J3tYU_-IZI); then [CHALK Hausdorff](https://www.youtube.com/watch?v=LJcWhcM4okQ&t=19s) + [MDP](https://www.youtube.com/watch?v=FQXbRGmAbUY); [Mathologer squeegee](https://www.youtube.com/watch?v=IM-n9c-ARHU&t=632s); VI: [Pham Manh Tuyen](https://www.youtube.com/watch?v=XUkfpgFakMQ) / [TOÁN PRO](https://www.youtube.com/watch?v=pxVMKoZsVc8).  
- Compare culture: Kakeya (analytic, still open in high D) vs [Four Color path B]({{ site.baseurl }}/contents/en/chapter01/01_09_Four_Color_Theorem/).

## Video tham khảo

- **xem trước** — [The Kakeya needle problem (the squeegee approach)](https://www.youtube.com/watch?v=IM-n9c-ARHU) — Mathologer, English. Watch first. “The Kakeya needle problem (the squeegee approach)” orients the lesson’s aim: Define a Kakeya (Besicovitch) set in $$\mathbb{R}^n$$.
- [What is Hausdorff Dimension? Intuition, Gauge Functions, and Hausdorff Measures](https://www.youtube.com/watch?v=LJcWhcM4okQ) — CHALK, English. A second pass once the main claim is in view: Define a Kakeya (Besicovitch) set in $$\mathbb{R}^n$$.
- [Methods for Estimating Hausdorff Dimension: Bounds and The Mass Distribution Principle](https://www.youtube.com/watch?v=FQXbRGmAbUY) — CHALK, English. Further depth after the first two, still tied to this lesson: Define a Kakeya (Besicovitch) set in $$\mathbb{R}^n$$.
