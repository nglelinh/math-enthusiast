---
layout: post
title: "10-08: 2026, the Year Mathematics Changed"
chapter: '10'
order: 9
lang: en
categories: [chapter10]
---

On December 19, 2026, [Quanta Magazine released the 28-minute video *The Year Mathematics Changed Forever*](https://youtu.be/PFJg8_-cTds), a review of the results produced by artificial intelligence (AI) systems during 2026. The video starts with a problem of Paul Erdős on primitive sets, continues through the disproof of the unit distance conjecture, the race around the Navier–Stokes equations and the release of hundreds of manuscripts on October 6, and ends with the proof of the [Riemann hypothesis]({{ site.baseurl }}/contents/en/chapter01/01_02_Riemann_Hypothesis/) announced on November 20, 2026. This article presents the mathematics of each result, checked against the primary sources, and records the reaction of the mathematical community.

![Main dates of mathematics and AI in 2026]({{ site.baseurl }}/img/chapter_img/ai_math_2026_timeline_en.svg)

*Figure 1. The main dates mentioned in the video, together with two later verification dates.*

---

## 1. April 2026: Erdős problem 1196 on primitive sets

<div class="textbook-definition" markdown="1">
**Definition (Primitive set).** A set $$A$$ of positive integers is **primitive** if no two distinct elements of $$A$$ divide one another.
</div>

Every set consisting only of [primes]({{ site.baseurl }}/contents/en/chapter05/05_02_Euclid_Infinite_Primes/) is primitive, so the notion extends the property of "not dividing one another" from a single number to a set. For a primitive set $$A$$ one studies the sum

$$
\sum_{a \in A} \frac{1}{a \log a}.
$$

[Erdős problem 1196](https://www.erdosproblems.com/1196), posed by Erdős, Sárközy and Szemerédi, asks whether this sum is bounded by $$1 + o(1)$$ as $$x \to \infty$$ whenever $$A \subset [x, \infty)$$ is primitive. [Jared Duker Lichtman](https://arxiv.org/abs/2202.02384) had proved the bound $$e^{\gamma}\,\pi/4 + o(1) \approx 1.399 + o(1)$$, but the bound $$1$$ remained out of reach.

[In April 2026](https://www.scientificamerican.com/article/amateur-armed-with-chatgpt-vibe-maths-a-60-year-old-problem/), Liam Price, who has no advanced mathematical training, gave the problem to GPT-5.4 Pro and received a solution a little more than an hour later. Kevin Barreto, an occasional collaborator of Price, passed the result to experts. Lichtman went through it line by line and found that the solution was not only correct but contained an approach that could be reused: instead of a detailed analysis of the prime factorizations of the elements, it reformulated the problem from the start.

<div class="textbook-theorem" markdown="1">
**[Theorem (GPT-5.4 Pro, 2026)](https://arxiv.org/abs/2605.00301).** For every primitive set $$A \subset \mathbb{N}$$ and every $$x > 1$$,

$$
\sum_{\substack{a \in A \\ a > x}} \frac{1}{a \log a} \;\le\; 1 + O\!\left(\frac{1}{\log x}\right).
$$
</div>

According to Terence Tao, everyone who had worked on the problem before began with the same sequence of moves, and "the humans that looked at it just collectively made a slight wrong turn at move one." The mathematics of the problem, from the definition of primitive sets and Erdős's 1935 theorem to the primitive set conjecture and problem 1196, is presented in [Paul Erdős's Problems on Primitive Sets]({{ site.baseurl }}/contents/en/chapter10/10_09_Erdos_Primitive_Sets/).

---

## 2. May 2026: the unit distance conjecture is disproved

[On May 20, 2026, OpenAI announced](https://openai.com/index/model-disproves-discrete-geometry-conjecture/) that an internal model had disproved the planar unit distance conjecture, a problem posed by Erdős in 1946. The problem belongs to [combinatorial geometry]({{ site.baseurl }}/contents/en/chapter02/02_11_Modern_Combinatorics_Geometry/), which studies discrete configurations with geometric and combinatorial tools.

<div class="textbook-definition" markdown="1">
**The unit distance problem.** Let $$u(n)$$ be the largest number of pairs of points at distance exactly one in a set of $$n$$ points in the plane. The problem asks how fast $$u(n)$$ grows with $$n$$.
</div>

Three collinear points give 2 pairs, and an equilateral triangle gives 3 pairs. Placing $$n$$ points on a line gives $$n - 1$$ pairs. Erdős considered suitably rescaled square grids and obtained

$$
u(n) \;\ge\; n^{\,1 + C/\log\log n}
$$

for a constant $$C > 0$$. Since $$\log\log n \to \infty$$, the exponent exceeds $$1$$ only by a quantity tending to $$0$$. Erdős predicted that no configuration could do substantially better.

<div class="textbook-statement" markdown="1">
**Unit distance conjecture (Erdős).** $$u(n) = n^{1 + o(1)}$$, that is, $$u(n)/n^{1+\varepsilon} \to 0$$ for every $$\varepsilon > 0$$.
</div>

The best known upper bound, $$u(n) = O(n^{4/3})$$, was proved by Spencer, Szemerédi and Trotter in 1984 and has remained essentially unchanged since then.

![Three collinear points, an equilateral triangle and a square grid, with pairs at distance one]({{ site.baseurl }}/img/chapter_img/unit_distance_configs_en.svg)

*Figure 2. Simple configurations in the unit distance problem. Red segments join pairs at distance exactly one.*

<div class="textbook-theorem" markdown="1">
**[Theorem (internal OpenAI model, 2026)](https://openai.com/index/model-disproves-discrete-geometry-conjecture/).** There exists $$\delta > 0$$ such that $$u(n) \ge n^{1+\delta}$$ for infinitely many $$n$$. Hence the unit distance conjecture is false.
</div>

The original proof does not give an explicit $$\delta$$; [Will Sawin](https://arxiv.org/abs/2605.20579) (Princeton) subsequently showed that $$\delta = 0.014$$ is admissible.

**Tools from algebraic number theory.** Erdős's construction can be understood through the Gaussian integers $$\mathbb{Z}[i] = \{a + bi : a, b \in \mathbb{Z}\}$$. The new proof replaces $$\mathbb{Z}[i]$$ by algebraic number fields with richer symmetries, which produce more differences of unit length. To guarantee that the required number fields exist, the argument uses **class field towers** and **Golod–Shafarevich theory**; in 1964, Golod and Shafarevich proved that some class field towers are infinite. The points are constructed in higher-dimensional spaces and projected back to the plane, and the number of unit distance pairs exceeds the bound predicted by Erdős. A group of external mathematicians checked the proof and [wrote a companion paper](https://arxiv.org/abs/2605.20695) explaining the argument.

Noga Alon remarked that it is surprising that the correct answer is not $$n^{1+o(1)}$$. [Tim Gowers](https://arxiv.org/abs/2605.20695) called the result "a milestone in AI mathematics."

---

## 3. September 2026: the Euler and Navier–Stokes equations

The [Navier–Stokes equations]({{ site.baseurl }}/contents/en/chapter01/01_05_Navier_Stokes/) describe the motion of an incompressible fluid. With velocity $$u(x,t)$$ and pressure $$p(x,t)$$,

$$
\partial_t u + (u \cdot \nabla) u = -\nabla p + \nu \Delta u + f, \qquad \nabla \cdot u = 0,
$$

where $$\nu > 0$$ is the viscosity and $$f$$ is an external force. Setting $$\nu = 0$$ gives the Euler equations for an ideal fluid without internal friction.

<div class="textbook-statement" markdown="1">
**Navier–Stokes Millennium Prize Problem (Clay Mathematics Institute, 2000).** For smooth, divergence-free initial data, the question is whether solutions of the three-dimensional Navier–Stokes equations always exist and remain smooth for all time, or whether some data lead to a singularity (for instance, a velocity that becomes unbounded) in finite time.
</div>

Starting in 2023, Diego Córdoba and Luis Martínez-Zoroa developed a program for producing singularities in fluid equations. The strategy builds the flow in stages: each stage is a higher-frequency perturbation amplified by the previous one, forming a **cascade** of infinitely many layers leading up to the blowup time; the external force is chosen so that the interaction of the layers stays under control and the force itself remains smooth.

In the spring of 2026, Tristan Buckmaster (New York University) and Levent Alpöge (Anthropic) used many AI agents to develop this strategy. According to the video, the AI modified the external force to steer the flow, so that the cascade continued through a smooth fluid until it produced a singularity. [On September 7, 2026, the two authors announced](https://terrytao.wordpress.com/2026/09/07/finite-time-blowup-with-smooth-forcing-term-for-the-incompressible-porous-medium-boussinesq-and-incompressible-euler-equations/) finite-time blowup with a smooth forcing term for the incompressible porous medium equation, the two-dimensional Boussinesq equation and the three-dimensional incompressible Euler equations. On the same day [Terence Tao wrote on his blog](https://terrytao.wordpress.com/2026/09/07/finite-time-blowup-with-smooth-forcing-term-for-the-incompressible-porous-medium-boussinesq-and-incompressible-euler-equations/) that the authors had to rewrite the manuscripts from what they called "the worst writeup we had ever seen in the history of mathematics."

[On September 8, 2026, OpenAI released a proof](https://openai.com/index/navier-stokes-solution/), together with a Lean formalization, that an initially smooth fluid at rest, subject to a smooth external force, can develop a singularity in finite time, with the energy remaining finite throughout. According to OpenAI, the result settles statements (C) and (D) in the [official formulation of the Millennium Prize Problem](https://www.claymath.org/millennium/navier-stokes-equation/), and the system used roughly 10,000 AI agents. The video describes the proof as constructing a swirling flow that spirals inward while stretching; as the central region shrinks, the speed increases and becomes unbounded in finite time.

<div class="textbook-statement" markdown="1">
**The priority dispute.** About 12 hours before OpenAI's announcement, Buckmaster said that progress made by him and Alpöge may have leaked to OpenAI. OpenAI stated that its work began on September 1 after a rumor, and that its result was not influenced by user data. On September 11, 28 Fields medalists signed the declaration [*A Severe Misalignment of AI in Mathematics*](https://mathandai.org/). The [Clay Mathematics Institute (September 11, 2026)](https://www.claymath.org/news/navier-stokes-announcement/) said that it was following the announcements and would evaluate them through its deliberately unhurried prize process.
</div>

[On November 20, 2026, Quanta reported](https://www.quantamagazine.org/updates/transformation/a-claimed-proof-of-the-riemann-hypothesis/) that Alpöge and Buckmaster had also announced a Navier–Stokes result in which a singularity arises even without an external force.

---

## 4. October 6, 2026: 722 manuscripts and the quasi-Riemann hypothesis

[On October 6, 2026, OpenAI posted 722 manuscripts](https://github.com/openai/math), organized into 372 topics, on GitHub, claiming solutions to many open problems in algebra, number theory, theoretical computer science, logic, probability and topology. [Within a day, 3 papers were retracted and 14 were revised](https://en.wikipedia.org/wiki/OpenAI_bulk_release_of_mathematical_papers). About half of the manuscripts came with proofs checked by [Lean]({{ site.baseurl }}/contents/en/chapter10/10_00_Overview/); checking that the statement in the Lean code matches the statement in the paper still has to be done by hand.

The video mentions a doctoral student at Caltech who had built her dissertation around the conjecture $$p_c < p_u$$ from [percolation theory]({{ site.baseurl }}/contents/en/chapter02/02_28_Smirnov_Percolation/), and who found among these manuscripts a claimed proof of that conjecture.

### The quasi-Riemann hypothesis

The non-trivial zeros of the [Riemann zeta function]({{ site.baseurl }}/contents/en/chapter01/01_11_Riemann_Euler_Zeta_Lean/) $$\zeta(s)$$ lie in the critical strip $$0 < \operatorname{Re}(s) < 1$$. The Riemann hypothesis asserts that all of them lie on the line $$\operatorname{Re}(s) = 1/2$$.

<div class="textbook-statement" markdown="1">
**Quasi-Riemann hypothesis (result released on October 6, 2026).** The function $$\zeta(s)$$ and every Dirichlet $$L$$-function have no zeros in the half-plane $$\operatorname{Re}(s) > 7/8$$. Since the non-trivial zeros are symmetric about the line $$\operatorname{Re}(s) = 1/2$$, they all lie in the strip $$1/8 \le \operatorname{Re}(s) \le 7/8$$.
</div>

According to the video, the argument builds on a strategy proposed by Henrik Iwaniec in 2002 and uses the Möbius function $$\mu(n)$$: $$\mu(n) = 0$$ if $$n$$ is divisible by the square of a prime, and otherwise $$\mu(n) = (-1)^k$$ if $$n$$ is a product of $$k$$ distinct primes. If the plus and minus signs cancel sufficiently strongly, zeros of $$\zeta$$ can be ruled out in certain regions. Mathematicians noted that the proof introduces no new techniques, but combines known steps in a way that nobody had assembled before.

![Critical strip with the strip from 1/8 to 7/8 of the quasi-Riemann hypothesis and the line 1/2 of the Riemann hypothesis]({{ site.baseurl }}/img/chapter_img/quasi_rh_strip_en.svg)

*Figure 3. The critical strip. The quasi-Riemann result narrows the region that can contain zeros to the strip $$1/8 \le \operatorname{Re}(s) \le 7/8$$; the Riemann hypothesis places all of them on the line $$\operatorname{Re}(s) = 1/2$$.*

---

## 5. November 20, 2026: the Riemann hypothesis

[On the morning of November 20, 2026, Levent Alpöge posted a four-page note on his personal website](https://alpo.ge/remark.pdf), beginning: *"I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis."* It was accompanied by about 17 million lines of Lean code, proving the Riemann hypothesis and its extension, the generalized Riemann hypothesis (GRH) for Dirichlet $$L$$-functions.

<div class="textbook-statement" markdown="1">
**Riemann hypothesis (Riemann, 1859).** Every non-trivial zero of $$\zeta(s)$$ has real part $$1/2$$.
</div>

**Verification.** [On November 21, 2026, the Lean FRO and the Mathlib Initiative stated](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) that they have full confidence that the proof is correct: the statement proved matches the definition `RiemannHypothesis` already present in [Mathlib]({{ site.baseurl }}/contents/en/chapter10/10_05_Mathlib_Ecosystem/), the library compiles, and the exported proof is accepted by several independent checkers, using only Lean's three standard axioms (see [the Lean 4 trusted kernel]({{ site.baseurl }}/contents/en/chapter10/10_02_Dependent_Types/)). [Andrew Sutherland (MIT)](https://math.mit.edu/~drew/grh/) was the first to recompile the library. On November 25, Luke Sernau and colleagues released a much shorter version, about 76,000 lines in the compact edition, proving the same theorems. [On December 4, 2026, the Clay Mathematics Institute wrote](https://www.claymath.org/news/millennium-prize-problems-update/) that the announcement is "a moment of enormous historic significance" and that reaching rigorous human understanding will undoubtedly be arduous; the prize has not been awarded.

On the same day, November 20, [Ravi Vakil](https://math216.wordpress.com/2026/11/20/hurried-announcement-alessandro-masullo-grh/), president of the American Mathematical Society, posted a 940-page manuscript by Alessandro Masullo (Stanford) proposing a human-written proof of GRH without AI. That manuscript is still under review.

### The ideas of the proof

According to the account in the video, the first surprise was the direction: instead of starting from the zeros of $$\zeta(s)$$, the proof starts by counting primes (see also [How predictable are prime numbers?]({{ site.baseurl }}/contents/en/chapter07/07_04_Explore_Prime_Predictability/)).

- **Gauss and Chebyshev.** In the 1790s, Gauss noticed that the number of primes up to $$x$$ is roughly $$x/\log x$$. About half a century later, Chebyshev used prime factorization to prove that $$\pi(x)$$ lies within an interval around that estimate, with a relative error of about 10%.
- **Error terms and zeros.** The prime number theorem gives the main term; the Riemann hypothesis is equivalent to the error being small enough that $$\pi(x) = \operatorname{li}(x) + O\!\left(\sqrt{x}\,\log x\right)$$.
- **Theta functions of lattices.** A theta function of a lattice has coefficients that count the lattice points on spheres. The proof exploits symmetries of certain lattices to construct numbers some of whose prime factors are known before the numbers are computed.
- **Theta lifting.** Theta lifting converts one family of lattices into another family in higher dimensions; each lift forces certain primes to appear as factors, amplifying their contribution.

According to the video, Chebyshev's idea combined with theta functions and theta lifts gives bounds on the prime count precise enough to imply the Riemann hypothesis. The community is still working out how these bounds are proved in detail.

---

## 6. Reactions in the community

The video records both excitement and loss. Many mathematicians say they did not expect to see these problems solved in their lifetimes. At the same time, AI-written manuscripts are often hard to read; some mathematicians describe them as closer to experimental data than to proofs written for human readers. Maksym Radziwill observed that the object of mathematics is the question "why?", and that a proof consisting only of Lean code does not answer it.

[Jacob Tsimerman]({{ site.baseurl }}/contents/en/chapter02/02_14_Tsimerman_Arithmetic/), one of the four 2026 Fields medalists, said afterwards that he was moving into AI safety. Some doctoral students and young researchers are considering leaving the field. The video ends with the view that mathematics has been utterly transformed but has a very vibrant future, and that humans and machines together can accomplish more than either alone.

---

## References

- Quanta Magazine, *The Year Mathematics Changed Forever* (video, December 19, 2026): [youtu.be/PFJg8_-cTds](https://youtu.be/PFJg8_-cTds).
- T. F. Bloom, *Erdős Problem #1196*: [erdosproblems.com/1196](https://www.erdosproblems.com/1196).
- J. Howlett, *Amateur armed with ChatGPT 'vibe maths' a 60-year-old problem*, Scientific American (April 24, 2026): [scientificamerican.com](https://www.scientificamerican.com/article/amateur-armed-with-chatgpt-vibe-maths-a-60-year-old-problem/).
- OpenAI, *An OpenAI model has disproved a central conjecture in discrete geometry* (May 20, 2026): [openai.com](https://openai.com/index/model-disproves-discrete-geometry-conjecture/).
- T. Tao, *Finite time blowup with smooth forcing term for the incompressible porous medium, Boussinesq, and incompressible Euler equations* (September 7, 2026): [terrytao.wordpress.com](https://terrytao.wordpress.com/2026/09/07/finite-time-blowup-with-smooth-forcing-term-for-the-incompressible-porous-medium-boussinesq-and-incompressible-euler-equations/).
- OpenAI, *On the Navier–Stokes Millennium Prize Problem* (September 8, 2026): [openai.com](https://openai.com/index/navier-stokes-solution/).
- Clay Mathematics Institute, *Navier-Stokes Announcement* (September 11, 2026): [claymath.org](https://www.claymath.org/news/navier-stokes-announcement/).
- *OpenAI bulk release of mathematical papers*, Wikipedia: [en.wikipedia.org](https://en.wikipedia.org/wiki/OpenAI_bulk_release_of_mathematical_papers).
- Quanta Magazine, *A claimed proof of the Riemann hypothesis* (November 20, 2026): [quantamagazine.org](https://www.quantamagazine.org/updates/transformation/a-claimed-proof-of-the-riemann-hypothesis/).
- Quanta Magazine, *As mathematicians race to verify AI Riemann proof, a human proof emerges* (November 20, 2026): [quantamagazine.org](https://www.quantamagazine.org/updates/transformation/as-mathematicians-race-to-verify-ai-riemann-proof-a-human-proof-emerges/).
- Lean FRO and Mathlib Initiative, *Lean verification of the Riemann Hypothesis* (November 21, 2026): [leanprover-community.github.io](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).
- C. Moskowitz, *The AI Riemann hypothesis proof is true, independent mathematicians confirm*, Scientific American (November 20, 2026): [scientificamerican.com](https://www.scientificamerican.com/article/the-ai-riemann-hypothesis-proof-is-almost-certainly-true-independent-mathematicians-attest/).
- Clay Mathematics Institute, *Millennium Prize Problems Update* (December 4, 2026): [claymath.org](https://www.claymath.org/news/millennium-prize-problems-update/).

### Related articles

- [Overview: Great Problems in Mathematics]({{ site.baseurl }}/contents/en/chapter01/01_00_Overview/)
- [The Riemann Hypothesis]({{ site.baseurl }}/contents/en/chapter01/01_02_Riemann_Hypothesis/)
- [The Riemann Hypothesis: from Euler's product to a Lean proof (Nov 2026)]({{ site.baseurl }}/contents/en/chapter01/01_11_Riemann_Euler_Zeta_Lean/)
- [The Navier–Stokes Problem]({{ site.baseurl }}/contents/en/chapter01/01_05_Navier_Stokes/)
- [Euclid and Cantor: Two Ideas of Proof]({{ site.baseurl }}/contents/en/chapter05/05_02_Euclid_Infinite_Primes/)
- [How predictable are prime numbers?]({{ site.baseurl }}/contents/en/chapter07/07_04_Explore_Prime_Predictability/)
- [June Huh and Modern Combinatorics–Geometry (Fields Medal 2022)]({{ site.baseurl }}/contents/en/chapter02/02_11_Modern_Combinatorics_Geometry/)
- [Smirnov's Percolation and the Planar Ising Model (Fields Medal 2010)]({{ site.baseurl }}/contents/en/chapter02/02_28_Smirnov_Percolation/)
- [Jacob Tsimerman: O-Minimality and Arithmetic Geometry (Fields Medal 2026)]({{ site.baseurl }}/contents/en/chapter02/02_14_Tsimerman_Arithmetic/)
- [Mathematics of AI]({{ site.baseurl }}/contents/en/chapter06/06_02_Mathematics_of_AI/)
- [Overview: Lean 4 and the Era of Machine-Checked Mathematics]({{ site.baseurl }}/contents/en/chapter10/10_00_Overview/)
- [10-02 Dependent Type Theory & the Lean 4 Trusted Kernel]({{ site.baseurl }}/contents/en/chapter10/10_02_Dependent_Types/)
- [10-05: Mathlib and the Typeclass Algebraic Hierarchy]({{ site.baseurl }}/contents/en/chapter10/10_05_Mathlib_Ecosystem/)
- [10-06: Landmark Formalizations in Modern Mathematics]({{ site.baseurl }}/contents/en/chapter10/10_06_Landmark_Formalizations/)
- [10-07: Lean 4, Artificial Intelligence, and the Future of Mathematical Proof]({{ site.baseurl }}/contents/en/chapter10/10_07_AI_And_Future/)
- [10-09: Paul Erdős's Problems on Primitive Sets]({{ site.baseurl }}/contents/en/chapter10/10_09_Erdos_Primitive_Sets/)
