---
layout: post
title: "Birkar’s Work in Algebraic Geometry (Fields Medal 2018)"
chapter: '02'
order: 6
lang: en
categories:
- chapter02
---

Smooth projective curves (dimension $$1$$) split cleanly by genus $$g$$ into positive curvature ($$g=0$$, $$\mathbb{P}^1$$), zero curvature ($$g=1$$, elliptic curves), and negative curvature ($$g \ge 2$$). In dimension $$3$$ and higher, the Minimal Model Program decomposes algebraic varieties into three analogous building blocks, with the positively curved family given by **Fano varieties**. **Caucher Birkar** (2018 Fields Medal) proved the boundedness of Fano varieties with controlled singularities (the BAB conjecture), resolving a central finiteness question in birational geometry.

## 1. Why higher dimensions feel different

In complex dimension one, compact Riemann surfaces fall into three crisp buckets by genus $$g$$: the sphere ($$g=0$$, positive curvature), elliptic curves ($$g=1$$, flat), and higher-genus curves ($$g\ge 2$$, negative curvature). In dimension two, the **Enriques–Kodaira classification** organizes smooth surfaces by contracting redundant $$(-1)$$-curves until you hit a clean minimal surface.

From dimension three upward, two dramatic shocks occur:
1. Even if you start with a **completely smooth** 3-fold, simplifying it inevitably creates **mild singularities**—so you must widen your category to include controlled singularities (such as **klt**, *Kawamata log terminal* singularities).
2. Ordinary contractions sometimes get stuck on tiny codimension-$$\ge 2$$ loci, forcing a subtle surgical move called a **flip**.

The modern answer is therefore not a giant list—it is an algorithm called the **Minimal Model Program (MMP)**.

---

## 2. Birational geometry: two hand-verifiable surgeries

Two irreducible varieties $$X$$ and $$Y$$ are **birational** if they share isomorphic dense open sets $$U \simeq V$$ (equivalently, the same field of rational functions).

### Hand-Verifiable Example 1: Why a Circle and a Line Are Birational
Consider the unit circle $$C: x^2 + y^2 = 1$$ and the straight line $$\mathbb{R}$$ with coordinate $$t$$. Project every point $$(x,y)$$ on the circle from the left pole $$(-1,0)$$ onto the vertical axis $$t$$:

$$
t = \frac{y}{1+x}
\qquad \Longleftrightarrow \qquad
x = \frac{1-t^2}{1+t^2}, \quad y = \frac{2t}{1+t^2}.
$$

Check by hand: $$x^2 + y^2 = \frac{(1-t^2)^2 + 4t^2}{(1+t^2)^2} = \frac{(1+t^2)^2}{(1+t^2)^2} = 1$$
Notice the subtlety: the formula is undefined at the single point $$(-1,0)$$ on the circle, so the circle and the line are **not** isomorphic as affine curves—yet delete that one point, and they match one-to-one via rational functions. They are **birational**.

### Hand-Verifiable Example 2: Healing a Singularity with a Blow-Up
Now take the nodal cubic curve $$C: y^2 = x^2(x+1)$$ in the plane. At the origin $$(0,0)$$, the curve crosses itself like an "X" (with slopes $$+1$$ and $$-1$$)—a **singularity**.

How do algebraic geometers untangle it? **Blow up the origin** by introducing the slope coordinate $$t = y/x$$ (so $$y = tx$$) and substituting into the equation:

$$
(tx)^2 = x^2(x+1) \;\Longrightarrow\; x^2\bigl(t^2 - (x+1)\bigr) = 0.
$$

Factoring out the vertical exceptional line $$x=0$$ (the set of all slopes through the origin) leaves the **strict transform**

$$
\widetilde{C}: t^2 = x + 1,
$$

a completely **smooth parabola**. The two branches that collided at $$(0,0)$$ had different slopes ($$t=+1$$ and $$t=-1$$), so lifting the curve into $$(x,t)$$-space cleanly separates them at $$(0,1)$$ and $$(0,-1)$$.

Birational equivalence preserves the function field and the **Kodaira dimension**

$$
\kappa(X)=\operatorname{trdeg}\Bigl(\bigoplus_{m\ge 0} H^0(X,mK_X)\Bigr)-1,
$$

while freeing geometers to reshape singular or bloated compactifications into canonical building blocks.

---

## 3. Fano, Calabi–Yau, and General Type: Reading Curvature by Hand

How do you tell whether a smooth variety $$X$$ has positive, zero, or negative curvature?

### Hand-Verifiable Example 3: Hypersurfaces of Degree $$d$$ in Projective Space $$\mathbb{P}^n$$
Take a smooth hypersurface $$X \subset \mathbb{P}^n$$ cut out by a single homogeneous polynomial of degree $$d$$. By the classical **adjunction formula**, its canonical class is simply

$$
K_X = (d - n - 1) H,
$$

where $$H$$ is the positive hyperplane class. Now test $$n = 3$$ (smooth surfaces in $$\mathbb{P}^3$$):

- **$$d = 1, 2, 3$$ (planes, quadrics, cubic surfaces):** $$d - 4 < 0 \implies -K_X = (4-d)H > 0$$. These are **Fano varieties** (positive curvature—the higher-dimensional cousins of the sphere $$\mathbb{P}^1$$). For $$d=3$$, a smooth cubic surface famously contains exactly 27 straight lines.
- **$$d = 4$$ (quartic surfaces, like $$x_0^4 + x_1^4 + x_2^4 + x_3^4 = 0$$):** $$d - 4 = 0 \implies K_X = 0$$. These are **Calabi–Yau varieties** (specifically K3 surfaces, flat curvature—cousins of the torus).
- **$$d \ge 5$$ (quintics and higher):** $$d - 4 > 0 \implies K_X > 0$$. These are varieties of **general type** (negative curvature—cousins of genus $$\ge 2$$ surfaces).

In every dimension, **Fano varieties** ($$-K_X$$ ample) are the positively curved atoms: they appear as the fibers of Mori fiber spaces and serve as the flexible building blocks of birational geometry.

---

### Short Video 1: The Periodic Table of Varieties & the Minimal Model Program

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/birkar-fano-mmp_en.mp4"></video>
</div>

Short visual overview (37 sec): birational equivalence, blow-ups, the three building blocks (Fano, Calabi–Yau, General Type) via K_X, flips, and BCHM.

## 4. The Minimal Model Program: Contractions and Flips

Start with a projective variety $$X$$ (more generally, a klt pair $$(X,\Delta)$$). The MMP runs a directed simplification:

1. If $$K_X$$ is already **nef** ($$K_X \cdot C \ge 0$$ for every curve $$C \subset X$$), stop: you have reached a **minimal model**.
2. Otherwise, Mori’s Cone Theorem finds an extremal curve $$C$$ with $$K_X \cdot C < 0$$. You simplify $$X$$ along that ray using one of two surgeries:
   - **Divisorial contraction:** Collapse an entire codimension-1 wall (a divisor) to a smaller locus.
   - **Flip:** When the negative locus is too thin (codimension $$\ge 2$$), you cannot simply collapse it without destroying the canonical class. Instead, you surgically cut out the bad curve and glue in a different curve $$X^+ \to Z$$ on which $$K_{X^+}$$ becomes **positive**.
3. After finitely many steps, you expect to land on either a **minimal model** ($$K_X$$ nef) or a **Mori fiber space** $$X \to Z$$ whose general fiber is a **Fano variety**.

In 2010, **Birkar, Cascini, Hacon, and McKernan (BCHM)** proved a landmark theorem establishing the **existence of flips** and the **finite generation of canonical rings** in broad generality—completing a central engine of the MMP that had stalled for decades.

---

### Explanation: How Birkar Proved Boundedness of Fano Varieties

In dimension 1, there is only one Fano curve ($$\mathbb{P}^1$$). In dimension 2, there are 10 deformation families of smooth Fano (del Pezzo) surfaces. In dimension 3, Mori–Mukai classified smooth Fanos into 105 families. What about dimension $$n$$ when mild ($$\varepsilon$$-klt) singularities are allowed? Could wilder and wilder Fano varieties keep popping up with arbitrarily huge degrees and complexity?

The **Borisov–Alexeev–Borisov (BAB) conjecture** predicted **no**: for each fixed dimension $$n$$ and singularity threshold $$\varepsilon > 0$$, all $$\varepsilon$$-klt Fano varieties of dimension $$n$$ form a **bounded family**. Follow the four-step logic of Birkar’s 2016 proof slowly:

#### Step 1: Why Fano boundedness boils down to bounding volume and creating "complements"
To show a class of Fano varieties fits into finitely many polynomial families, you need two uniform controls: (a) an upper bound on the anticanonical volume $$\operatorname{vol}(-K_X)$$, and (b) a uniform integer $$m$$ (depending *only* on $$n$$ and $$\varepsilon$$) such that the linear system $$\lvert -mK_X \rvert$$ embeds $$X$$ into projective space. Equivalently, you want to find a well-behaved boundary divisor $$B$$ (an **$$N$$-complement**) such that $$N(K_X + B) \sim 0$$ with controlled singularities.

#### Step 2: Use MMP induction on dimension
Birkar attacked the problem by induction on dimension $$n$$. If you can cut a high-dimensional Fano variety $$X$$ by a carefully chosen hypersurface $$S \subset X$$ with controlled singularities, then $$S$$ is a lower-dimensional variety whose behavior is already controlled by the inductive hypothesis.

#### Step 3: Turn local singularity bounds into global finiteness (ACC for log canonical thresholds)
How do you stop singularities from secretly blowing up while you slice $$X$$? Earlier breakthrough work (Hacon–McKernan–Xu) proved the **Ascending Chain Condition (ACC) for log canonical thresholds**—meaning singularity sharpness cannot creep upward in an infinite sneaky staircase. Birkar fused this local rigidity with the existence of **bounded complements** to keep every inductive slice uniformly tame.

#### Step 4: Seal the BAB conjecture and unlock Fano moduli
Combining bounded complements, ACC for thresholds, and delicate birational surgeries (running specialized MMPs on pairs $$(X, B)$$), Birkar proved that **every $$\varepsilon$$-klt Fano variety of dimension $$n$$ lies in a bounded family**. Overnight, the "positive curvature" main part of higher-dimensional algebraic geometry was locked inside a finite-type architectural frame—laying the foundation for modern K-stability and moduli spaces of Fano varieties.

In one schematic line:

$$
\text{MMP flips (BCHM)}
\;+\;
\text{Bounded complements}
\;+\;
\text{ACC for thresholds}
\;\Longrightarrow\;
\text{BAB boundedness of Fano varieties}.
$$

---

### Short Video 2: The BAB Conjecture & Boundedness of Fano Varieties

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/birkar-bab-complements_en.mp4"></video>
</div>

Short visual walkthrough (34 sec): ε-lc singularity bounds, volume control, bounded n-complements, and ACC for log canonical thresholds.

## 5. Classification architecture—not a finished encyclopedia

It is easy to misread “MMP + Fano boundedness” as “algebraic geometry is finished.” The real picture is architectural:

| Ingredient | Role |
|------------|------|
| Kodaira dimension $$\kappa$$ | Coarse birational invariant splitting varieties into regimes |
| Minimal models / Mori fiber spaces | Targets of the MMP reduction process |
| Flips and divisorial contractions | Elementary birational surgery steps |
| Fano boundedness (BAB) | Global finiteness control over the positively curved building blocks |
| Canonical rings / finite generation | Algebraic engine powering existence of flips and models |
| Singularities (klt, lc, …) | The precise language telling us which surgeries are legal |

Major open frontiers remain: **termination of flips** in full generality, effective explicit bounds for BAB, characteristic-$$p$$ analogues of the MMP, and explicit classification of special Fano manifolds. Birkar’s theorems redraw the **global map**; they do not list every street address.

---

## 6. Why a Fields Medal

Three interlocking reasons explain the 2018 medal:

1. **Difficulty.** Higher-dimensional flips and Fano boundedness resisted decades of effort; the proofs blend singularity theory, multiplier ideals, discrepancies, and deep inductive birational geometry.
2. **Centrality.** The MMP is the backbone of higher-dimensional algebraic geometry. Proving BAB boundedness reorganized the entire field—much like building the central bridge of a city changes every route across it.
3. **Clarity of slogan with depth of method.** “$$\varepsilon$$-klt Fano varieties of fixed dimension form a bounded family” is a sentence any graduate student can remember; its proof is a monument of twenty-first-century geometry.

---

## Common confusions

| Claim | Correction |
|-------|------------|
| “All algebraic varieties are Fano.” | Fano means $$-K_X$$ is ample (positive curvature); most varieties are Calabi–Yau or general type. |
| “Birational means isomorphic.” | Birational is weaker; blow-ups, contractions, and flips change lower-dimensional loci. |
| “Birkar classified all varieties.” | He proved foundational boundedness and MMP theorems; classification remains an active program. |
| “Flips are the same as blow-downs.” | Flips surgically replace codimension-$$\ge 2$$ loci when no divisorial contraction exists. |
| “Boundedness means only finitely many varieties.” | It means a family of finite type (continuous parameters allowed), not a finite discrete set. |
| “The 2018 medal is only solo work.” | Birkar’s solo BAB proof sits alongside a rich collaborative MMP network (BCHM and many others). |

---

## References

### Complete URL list (audit)

1. https://www.youtube.com/watch?v=1EpMF16ShY0  
2. https://www.youtube.com/watch?v=CwMvjWL-gos  
3. https://www.simonsfoundation.org/2018/08/01/field-medals-video-caucher-birkar/  
4. https://arxiv.org/search/?query=Birkar+Fano+boundedness&searchtype=all  
5. https://www.quantamagazine.org/caucher-birkar-who-fled-war-and-found-asylum-wins-fields-medal-20180801/  
6. https://www.maths.cam.ac.uk/features/professor-caucher-birkar-wins-2018-fields-medal  
7. https://en.wikipedia.org/wiki/Caucher_Birkar  
8. https://www.mathunion.org/imu-awards/fields-medal/fields-medals-2018  
9. https://arxiv.org/search/math?query=Birkar+boundedness+Fano&searchtype=all&source=header  
10. https://en.wikipedia.org/wiki/Minimal_model_program  
11. https://en.wikipedia.org/wiki/Fano_variety  
12. https://arxiv.org/search/?query=Birkar+Fano&searchtype=all  

### Research pack

1. IMU Fields Medal 2018 citation — Caucher Birkar (mathunion.org).
2. **C. Birkar**, papers on boundedness of Fano varieties (BAB-type theorems); see also surveys announcing the 2016–2018 results.
3. **C. Birkar, P. Cascini, C. Hacon, J. McKernan (BCHM)** — existence of flips / finite generation of canonical rings in broad settings.
4. **J. Kollár and S. Mori**, *Birational Geometry of Algebraic Varieties*, Cambridge University Press — standard graduate background.
5. Surveys of the MMP (various authors; ICM proceedings and AMS notices expositions).
6. Related lesson: context: Chapter 2 overview and other “program-level” portraits such as [Scholze]({{ site.baseurl }}/contents/en/chapter02/02_06_Scholze_Perfectoid/).

---

## Reference videos

- **xem trước** — [Caucher Birkar: An Innovator Who Brings Order to an Infinitude of Equations](https://www.youtube.com/watch?v=1EpMF16ShY0) — Quanta Magazine, English. Watch first. “Caucher Birkar: An Innovator Who Brings Order to an Infinitude of Equations” orients the lesson’s aim: State the goal of the minimal model program in one careful paragraph (reduce birationally toward a minimal model or a Mori fiber space).
- [2018 Fields Medal Recipient Caucher Birkar - Professor, University of Cambridge](https://www.youtube.com/watch?v=CwMvjWL-gos) — WebsEdgeScience, English. A second pass once the main claim is in view: State the goal of the minimal model program in one careful paragraph (reduce birationally toward a minimal model or a Mori fiber space).
