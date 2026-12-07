---
layout: post
title: "Luis Caffarelli: Free Boundaries and Nonlinear PDE (Abel 2023)"
chapter: '08'
order: 8
owner: Nguyen Le Linh
lang: en
categories:
- chapter08
lesson_type: required
---

Drop an ice cube into a glass of warm water and watch closely: the boundary between solid ice and liquid water does not sit still—it moves, bends, and shrinks in response to the heat flowing through it. Or stretch an elastic membrane over a smooth pebble: where does the membrane hug the pebble, and where does it lift off into the air? The dividing curve between those two regions is not drawn in advance—it is an **unknown geometric shape** determined by the balance of forces itself. Must that interface stay smooth, or can it suddenly develop sharp corners and cusps?

For more than four decades, **Luis A. Caffarelli** (University of Texas at Austin) turned those deceptively physical questions into some of the deepest regularity theorems in modern analysis. In **2023**, he received the **Abel Prize**:

> “for his seminal contributions to regularity theory for nonlinear partial differential equations including free-boundary problems and the Monge–Ampère equation.”  
> — [Abel Prize Committee citation](https://abelprize.no/abel-prize-laureates/2023)

From free-boundary problems like melting ice and elastic membranes, to the fully nonlinear Monge–Ampère equation at the heart of optimal transport, to the landmark **Caffarelli–Kohn–Nirenberg (CKN)** partial regularity theorem for Navier–Stokes fluid flow, Caffarelli taught the entire field how to place a microscope on the exact spots where nonlinear equations threaten to break down. Official materials: [abelprize.no](https://abelprize.no/).

**Lesson arc:** Key ideas (nonlinear PDEs, regularity theory, free boundaries) → Free boundaries and the obstacle problem → Explanation: solving the 1D obstacle problem by hand and watching the second derivative jump → The Monge–Ampère equation → CKN partial regularity for Navier–Stokes.

---

## Learning objectives

After this lecture you should be able to define a free-boundary problem and give a physical example; explain regularity theory’s goal (when solutions and interfaces are smooth); locate Monge–Ampère among fully nonlinear equations; state what CKN partial regularity does and does **not** claim about Navier–Stokes; and distinguish derivation of fluid equations (e.g. kinetic bridges) from regularity of continuum NS.

**Prerequisites.** Multivariable calculus; the idea of a PDE such as Laplace’s equation $$\Delta u = 0$$. Cross-links: [Navier–Stokes Millennium]({{ site.baseurl }}/contents/en/chapter01/01_05_Navier_Stokes/), [Deng PDE]({{ site.baseurl }}/contents/en/chapter02/02_12_Deng_PDE/), [DE applications]({{ site.baseurl }}/contents/en/chapter03/03_09_Differential_Equations_Applications/).

---

## Key ideas: What Are Nonlinear PDEs, Regularity Theory, and Free-Boundary Problems, and What Do They Study?

Most undergraduates meet **linear PDEs** like the heat equation, wave equation, or Laplace’s equation $$\Delta u = u_{xx} + u_{yy} = 0$$. In the linear world, solutions are polite: sums of solutions remain solutions, and smooth data usually produce smooth answers. Nature, however, is rarely linear, and three pillars open the door to Caffarelli’s world:

### 1. Nonlinear and Fully Nonlinear PDEs
A PDE is nonlinear when the unknown $$u$$ or its derivatives multiply each other or enter nonlinearly (like $$u \cdot \nabla u$$ in Navier–Stokes, or the determinant of the second-derivative matrix $$\det D^2 u = f$$ in Monge–Ampère). You can no longer superpose solutions, and even perfectly smooth initial data can spontaneously form **singularities**—kinks, shock waves, or blowing-up curvature.

### 2. Regularity Theory
Using calculus of variations, it is often relatively easy to prove that a **"weak solution"** exists—a rough function that may not even have classical derivatives. **Regularity theory** asks the hard follow-up: *is that weak solution actually smooth ($$C^1, C^{1,1}, C^\infty$$)? And if singular points do appear, how small (in Hausdorff dimension) must the bad set be?*

### 3. Free-Boundary Problems
In a fixed-boundary problem, the domain $$\Omega$$ is handed to you up front (e.g., find the temperature inside a fixed circular plate). In a **free-boundary problem**, the boundary separating two states—ice vs. water, contact vs. non-contact on an obstacle, or hold vs. exercise in an American financial option—is **part of the unknown**, to be solved simultaneously with $$u$$!

---

## 1. Regularity theory

For linear elliptic equations with smooth coefficients, solutions are often smooth: elliptic regularity is a classical triumph. For **nonlinear** PDE, smooth data need not yield obviously smooth solutions. Singularities can form; free interfaces can develop cusps; weak solutions may exist without classical derivatives.

**Regularity theory** provides estimates and structure theorems: when solutions are $$C^\infty$$ or analytic; when free boundaries are smooth hypersurfaces; when singular sets have controlled dimension; when blow-up limits fall into a classified list of models.

Caffarelli’s career is a masterclass in that worldview applied to free boundaries, fully nonlinear equations, and fluid equations.

---

## 2. Free boundaries

### What is free?

In a fixed-boundary problem, the domain is given (solve $$\Delta u = 0$$ on a disk with boundary data). In a **free-boundary problem**, the region where a PDE holds is **unknown a priori**. The interface is part of the unknown.

Classical examples:

- **Obstacle problem:** an elastic membrane above an obstacle; the contact set’s boundary is free.  
- **Stefan problem:** melting ice; the solid–liquid interface moves and is free.  
- **American options in finance:** the moving threshold separating "keep holding" from "exercise immediately" is a free boundary.

Mathematically one often studies a function $$u$$ satisfying different equations in $$\{u>0\}$$ and $$\{u=0\}$$, with transmission conditions on the free boundary $$\partial\{u>0\}$$.

### Caffarelli’s transformation of the field

Caffarelli developed **blow-up methods**, **monotonicity formulas**, and **classification techniques** that transformed free-boundary theory into a mature field with geometric conclusions. Questions shift from “does a weak solution exist?” to “how smooth is the free boundary, and what do singularities look like?”

Almost-optimal smoothness statements and classification of blow-up profiles became model cases for free-boundary programs broadly—including nonlocal and fully nonlinear variants pursued by later schools.

---

## 3. The obstacle problem as a model

The classical obstacle problem seeks the equilibrium of a membrane constrained to stay above an obstacle $$\varphi$$. Variationally, one minimizes Dirichlet energy among functions $$v\ge \varphi$$. The solution $$u$$ is harmonic (or solves a related elliptic equation) where it does not touch the obstacle, and the **coincidence set** $$\{u=\varphi\}$$ has a free boundary.

### Explanation: Solving the 1D Obstacle Problem by Hand and Seeing the $$C^{1,1}$$ Jump

To see concretely what "an unknown free boundary" means—and why optimal regularity stops at $$C^{1,1}$$ rather than $$C^2$$—let us solve a 1D obstacle problem completely by hand!

**Problem:** Stretch an elastic string $$u(x)$$ over the interval $$[-2, 2]$$ pinned to the ground at both ends, $$u(-2) = u(2) = 0$$, constrained to stay above the parabolic bump $$\varphi(x) = 1 - x^2$$ (so $$u(x) \ge 1 - x^2$$), minimizing the elastic energy $$\int_{-2}^2 (u'(x))^2\,dx$$.

1. **Split into two regions by symmetry:** Near the peak ($$\lvert x\rvert \le a$$), the string hugs the parabola: $$u(x) = 1 - x^2$$. Farther out ($$a < \lvert x\rvert \le 2$$), it lifts off and pulls into a straight line ($$u''(x) = 0$$). The lift-off points $$x = \pm a$$ are the **unknown free boundary**!
2. **Locate $$a$$ by smooth tangency:** If the string left the parabola with a corner, shaving that corner off would lower the energy. Hence at $$x = a$$, the straight segment joining $$(a, 1-a^2)$$ to $$(2, 0)$$ must be **tangent** to the parabola ($$u'(a) = \varphi'(a) = -2a$$):
   $$
   \frac{0 - (1 - a^2)}{2 - a} = -2a \iff a^2 - 1 = -4a + 2a^2 \iff a^2 - 4a + 1 = 0.
   $$
   Solving this quadratic for $$0 < a < 2$$ pins down the exact free boundary:
   $$
   a = 2 - \sqrt{3} \approx 0.268!
   $$
3. **Check smoothness right at $$x = a \approx 0.268$$:**
   - The height $$u$$ is continuous: $$u(a^-) = u(a^+) = 1 - a^2 \approx 0.928$$.
   - The slope $$u'$$ is continuous: $$u'(a^-) = u'(a^+) = -2a \approx -0.536$$ (so $$u \in C^1$$).
   - **The second derivative $$u''$$ jumps abruptly:** just left of $$a$$, $$u''(a^-) = \varphi''(a) = \mathbf{-2}$$; just right of $$a$$, the string is straight so $$u''(a^+) = \mathbf{0}$$!

That exact $$-2 \to 0$$ jump explains why the sharpest possible regularity for the obstacle problem is **$$C^{1,1}$$** (Lipschitz first derivative, bounded but discontinuous second derivative)! In higher dimensions ($$n \ge 2$$), Caffarelli’s textbook template takes over: center at a free-boundary point $$x_0$$, zoom in via rescaling, classify the simple homogeneous limit profiles (half-spaces or paraboloids), and feed flatness back to the original scale.

### Short video: The obstacle problem and its free boundary

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0b1020;" src="{{ site.baseurl }}/public/videos/reels/obstacle-free-boundary_vi.mp4"></video>
</div>

About 3 min 5 s, silent for now (on-screen text is in Vietnamese; Vietnamese narration will be added later). It covers a string stretched over the obstacle $$\varphi(x)=1-8(x-\tfrac12)^2$$: projected Gauss–Seidel converges to two line segments plus a contact arc; the free boundary is at $$x=\tfrac{1}{2\sqrt2}$$; $$u'$$ is continuous while $$u''$$ jumps, so $$u\in C^{1,1}$$; raising the obstacle moves the boundary to $$x=\sqrt{(2-h)/8}$$; Caffarelli's free-boundary regularity. Puzzle: $$h=1.5$$.

---

## 4. Fully nonlinear equations and Monge–Ampère

### Fully nonlinear elliptic equations

An equation is fully nonlinear when it depends nonlinearly on the Hessian $$D^2u$$, not only on $$u$$ and $$\nabla u$$. Linear elliptic theory does not apply off the shelf; one needs viscosity solutions, estimates of Krylov–Safonov type, and structural conditions (uniform ellipticity, convexity hypotheses).

### Monge–Ampère

The **Monge–Ampère equation**

$$
\det D^2 u = f(x,u,\nabla u)
$$

(in suitable form) is central in affine geometry, prescribed Gauss curvature problems, and **optimal transport** (where by Brenier’s theorem, the optimal map moving a sandpile $$\mu$$ into a hole $$\nu$$ is $$T(x) = \nabla u(x)$$ for a convex potential $$u$$ solving $$\det D^2 u(x) = \mu(x)/\nu(\nabla u(x))$$). Caffarelli’s regularity theory for Monge–Ampère and related equations is a pillar of modern geometric analysis and transport.

The Abel citation names Monge–Ampère explicitly: not as a side project, but as a flagship of the nonlinear regularity program.

---

## 5. Navier–Stokes partial regularity (CKN)

With **Robert Kohn** and **Louis Nirenberg**, Caffarelli proved **partial regularity** results for suitable weak solutions of the Navier–Stokes equations: the singular set, if nonempty, is tightly constrained in space-time measure (its 1-dimensional parabolic Hausdorff measure is $$0$$, so singularities cannot even form a continuous curve in 4D space-time).

This is among the deepest partial results on NS regularity—and still **short of** global smoothness for all smooth initial data in 3D, which remains a [Clay Millennium Problem]({{ site.baseurl }}/contents/en/chapter01/01_05_Navier_Stokes/).

### Three-axis comparison (seminar gold)

| Axis | Question | Status |
|------|----------|--------|
| Derivation / kinetic bridges | How continuum fluids relate to particle models | Active research (see [Deng]({{ site.baseurl }}/contents/en/chapter02/02_12_Deng_PDE/)) |
| CKN partial regularity | How large can singular sets of weak solutions be? | Major theorems; singular set controlled |
| Millennium openness | Are smooth 3D solutions always global and smooth? | Open |

Never collapse these three into one slogan.

---

## 6. Why Abel 2023

Nonlinear PDE regularity is infrastructure for geometry, physics, and applied analysis. Free boundaries appear in materials science and finance; Monge–Ampère in transport and geometry; NS in fluid dynamics. Caffarelli’s estimates and methods became the **language** in which much of that research speaks.

Abel honors the long program: not one equation’s lucky estimate, but a career that taught free boundaries to be smooth—or classified when they cannot.

### Blow-ups as a method (one paragraph you can reuse)

Across free-boundary theory, a standard move is: at a free-boundary point $$x_0$$, rescale

$$
u_r(x) = \frac{u(x_0 + r x)}{\text{normalization}(r)}
$$

and pass to limits as $$r\to 0$$. Limits are often homogeneous solutions of a model problem; classifying them yields information about the original free boundary’s regularity. Monotonicity formulas control the rescaling and prevent energy from oscillating wildly. Mastering this philosophy is more valuable for a first course than memorizing every theorem number—and it is exactly the philosophy Caffarelli’s school made standard.

---

## 7. Confusions

| Claim | Correction |
|-------|------------|
| “CKN solved Millennium NS.” | Partial regularity ≠ full regularity for all smooth data. |
| “Free boundary means boundary of the domain is free to choose for convenience.” | The interface is an **unknown** determined by the problem. |
| “Nonlinear PDE cannot have smooth solutions.” | Many do; regularity theory says when and how. |
| “Monge–Ampère is only optimal transport.” | OT is a major home; geometric PDE and affine geometry are others. |
| “Abel 2023 is only fluids.” | Free boundaries and Monge–Ampère are co-equal in the citation. |

---

## Video sources (math-video-researcher pack)

Use videos for **orientation and research culture**, not as proof substitutes. Full ranking and notes: `research/video-research/caffarelli-pde/`.

**From the research pack (must-know slogans)**

- Abel 2023: regularity for nonlinear PDE — free boundaries, Monge–Ampère.
- **Caffarelli–Kohn–Nirenberg** partial regularity for Navier–Stokes ≠ Clay Millennium solution.
- Obstacle problem as flagship free-boundary model.

**Recommended order**

1. **Core** — Caffarelli Abel lecture — non-linear surface structure: [https://www.youtube.com/watch?v=dVGX6QhO8rU](https://www.youtube.com/watch?v=dVGX6QhO8rU).  
2. **History** — Abel interview Caffarelli 2023: [https://www.youtube.com/watch?v=rz3uPOIL9AA](https://www.youtube.com/watch?v=rz3uPOIL9AA).  
3. **Orientation** — Caffarelli short film: [https://www.youtube.com/watch?v=tdUBLu4fHbw](https://www.youtube.com/watch?v=tdUBLu4fHbw).  
4. **Orientation** — Reaction to Abel Prize call: [https://www.youtube.com/watch?v=ze4SKx5yBFw](https://www.youtube.com/watch?v=ze4SKx5yBFw).  

**Official / primary written hubs**

- Abel 2023 Caffarelli: https://abelprize.no/abel-prize-laureates/2023  

Complete URL bibliography: `research/video-research/caffarelli-pde/references.md`.


### Transcript & frames (batch extract)

Caption transcripts and time-chunk units for pack videos: `research/video-research/caffarelli-pde/transcripts/` · status: `research/video-research/caffarelli-pde/TRANSCRIPT_STATUS.md` · master: `research/video-research/NONFLAGSHIP_TRANSCRIPTS.md`.

![Sample video frame]({{ site.baseurl }}/img/video_research/nonflagships/caffarelli-pde_dVGX6QhO8rU_thumb.jpg)

*Figure. Sample still from a pack primary video (see pack for timestamps).*

## References


### Video research pack (all URLs)

Complete list: `research/video-research/caffarelli-pde/references.md`.

1. Abel 2023 Caffarelli — https://abelprize.no/abel-prize-laureates/2023  
2. Caffarelli Abel lecture — non-linear surface structure — https://www.youtube.com/watch?v=dVGX6QhO8rU  
3. Abel interview Caffarelli 2023 — https://www.youtube.com/watch?v=rz3uPOIL9AA  
4. Caffarelli short film — https://www.youtube.com/watch?v=tdUBLu4fHbw  
5. Reaction to Abel Prize call — https://www.youtube.com/watch?v=ze4SKx5yBFw  
6. Wikipedia — Luis Caffarelli — https://en.wikipedia.org/wiki/Luis_Caffarelli  
7. Wikipedia — Free boundary problem — https://en.wikipedia.org/wiki/Free_boundary_problem  
8. Wikipedia — Obstacle problem — https://en.wikipedia.org/wiki/Obstacle_problem  
9. Clay — Navier–Stokes (contrast partial regularity) — https://www.claymath.org/millennium/navier-stokes-equation/  
10. Abel popular PDFs (pde/obstacle/freeBoundary) — https://abelprize.no/abel-prize-laureates/2023  
11. Research pack folder: `research/video-research/caffarelli-pde/`.

1. Abel Prize 2023 — [abelprize.no/abel-prize-laureates/2023](https://abelprize.no/abel-prize-laureates/2023).  
2. Free-boundary surveys and Caffarelli’s papers on the obstacle problem; Monge–Ampère regularity literature.  
3. Caffarelli–Kohn–Nirenberg, partial regularity of suitable weak solutions of Navier–Stokes.  
4. C. Fefferman, Clay Millennium description of NS; course NS and Deng lectures.

---


## Blow-ups and universal profiles

A recurring method in free-boundary and singularity theory: **zoom in** at a candidate bad point until the picture stabilizes to a homogeneous limit problem. Classification of those limits yields regularity or identifies possible singular shapes. Caffarelli’s school made this philosophy algorithmic for free boundaries—parallel in spirit (not identical in equation) to geometric blow-ups elsewhere in geometric analysis.

## Seminar prompt

Explain, without formulas, why zooming in might turn a curved free boundary into a cone or half-space problem that is easier to classify.

## Further directions

- Engineering analogy: phase-change simulation vs theorem.  
- Seminar table: Millennium NS / CKN / free-boundary regularity.  
- Compare with a related [Fields essay]({{ site.baseurl }}/contents/en/chapter02/02_00_Overview/).  
- Note the open Millennium NS problem as a precise neighbor of CKN.  
- Next: [Michel Talagrand]({{ site.baseurl }}/contents/en/chapter08/08_09_Talagrand_Probability/).


## Free boundaries as unknown interfaces

In the classical obstacle problem, a membrane is stretched above an obstacle; the **coincidence set** where the membrane touches the obstacle has a free boundary whose regularity is not given a priori. Caffarelli’s work established fine structure theorems: free boundaries are smooth outside controlled singular sets under natural assumptions. The method mix—monotonicity formulas, blow-ups, classification of homogeneous solutions—became a template far beyond the obstacle problem.

## Partial regularity and Navier–Stokes neighbors

The Clay Millennium problem on 3D Navier–Stokes asks for global regularity (or a blow-up example) for smooth finite-energy data. Caffarelli–Kohn–Nirenberg proved **partial regularity** for suitable weak solutions: the singular set, if nonempty, has parabolic Hausdorff dimension small enough to be “rare.” That is not a solution of the Millennium problem; it is a sharp constraint on how bad singularities could be. Seminar essays should never collapse “partial regularity” into “NS is solved.”

## Monge–Ampère and fully nonlinear regularity

Caffarelli also transformed regularity theory for **Monge–Ampère** equations and related fully nonlinear elliptic equations, linking convex analysis, optimal transport geometry, and PDE estimates. When Chapter 06 discusses optimal transport, remember that regularity of transport maps often reduces to Monge–Ampère-type equations—another bridge from Abel-cited analysis to applied geometry.

## Undergrad-accessible takeaways

1. **Free boundary** = interface unknown in advance, coupled to a PDE.
2. **Blow-up** = zoom until a limiting homogeneous problem appears.
3. **Partial regularity** = smooth almost everywhere, with dimension bounds on the bad set.
4. **Prize-level analysis** often improves the *map of possible singularities*, not only existence of classical solutions.

## Seminar table (fill in class)

| Theme | Toy model | Hard cousin | What “regularity” means |
| --- | --- | --- | --- |
| Obstacle | 1D string over a bump | Higher-D free boundary | Interface smoothness |
| NS | Stokes linearization | Millennium NS | No blow-up / controlled singular set |
| MA | convex potential in 2D | Optimal transport maps | $$C^{1,\alpha}$$ / higher estimates |

## LO6 caution

Applied CFD codes “solve NS” daily with discretization and modeling. Mathematical open problems concern *exact continuum equations* under precise function-space claims. Keep engineering success and Millennium status in different columns of your essay.


## Video tham khảo

- **xem trước** — [Luis Caffarelli: Non-linear and non-local surface structure problems and some of its applications](https://www.youtube.com/watch?v=dVGX6QhO8rU) — The Abel Prize, English. Watch first. “Luis Caffarelli: Non-linear and non-local surface structure problems and some of its ap…” orients the lesson’s aim: After this lecture you should be able to define a free-boundary problem and give a physical example; explain regularity theory’s goal (when solutions and interfaces are smooth); lo…
- [Luis A. Caffarelli - The Abel Prize Interview 2023](https://www.youtube.com/watch?v=rz3uPOIL9AA) — The Abel Prize, English. A second pass once the main claim is in view: After this lecture you should be able to define a free-boundary problem and give a physical example; explain regularity theory’s goal (when solutions and interfaces are smooth); lo…
- [Luis A. Caffarelli - the 2023 Abel Prize Laureate](https://www.youtube.com/watch?v=tdUBLu4fHbw) — The Abel Prize, English. Further depth after the first two, still tied to this lesson: After this lecture you should be able to define a free-boundary problem and give a physical example; explain regularity theory’s goal (when solutions and interfaces are smooth); lo…
