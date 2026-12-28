---
layout: post
title: "04-16: Quadratic Residue Patterns and Hidden Elliptic Curves"
chapter: '04'
order: 16
lang: en
categories: [chapter04]
---

<div class="textbook-objectives" markdown="1">
**Learning Objectives**

- Encode quadratic residues modulo an odd prime $$p$$ as a binary word $$W_p \in \{R, N\}^{p-1}$$ and formulate the pattern-counting problem $$n_p(S)$$ for words of length $$l$$.
- Understand the algebraic-geometric bridge turning character sums of Legendre symbols into point counts on curves $$y^2 = f(x)$$ over $$\mathbb{F}_p$$ and the **Frobenius trace** $$a_p$$.
- See how, for length $$l = 4$$, the governing genus-$$5$$ curve splits its Jacobian completely into five elliptic curves $$E_0, E_1, E_2, E_3, E_4$$ in the 2026 work of **Abdulkadyr Buchaev** and **Michael Tsfasman**.
- Distinguish the roles of elliptic curves ($$l \le 4$$), genus-$$2$$ hyperelliptic curves ($$l = 5$$), and the **generalized Sato–Tate conjecture** for the limiting error distributions.
</div>

## 1. Opening Problem

Pick an odd prime $$p$$ and inspect each integer $$x \in \{1, \dots, p-1\}$$. Label $$x$$ with $$R$$ if it is a **quadratic residue** modulo $$p$$ (i.e., $$y^2 \equiv x \pmod p$$ has an integer solution) and with $$N$$ otherwise. This produces a word of length $$p - 1$$:

$$
W_p = \bigl(w_p(1), w_p(2), \dots, w_p(p-1)\bigr) \in \{R, N\}^{p-1}.
$$

For $$p = 13$$, the nonzero squares modulo $$13$$ are $$1, 3, 4, 9, 10, 12$$, giving

$$
W_{13} = \text{R N R R N N N N R R N R}.
$$

At first glance, the letters $$R$$ and $$N$$ look as erratic as $$p - 1$$ fair coin flips. If they truly behaved like independent coin tosses, any fixed pattern $$S$$ of length $$l$$ — such as four consecutive quadratic residues $$\text{RRRR}$$ — would occur roughly $$p / 2^l$$ times, with purely random fluctuations around that average.

**Question:** Are the fluctuations of $$n_p(S)$$ around $$p / 2^l$$ truly unstructured noise, or is a rigid algebraic-geometric mechanism governing every oscillation?

---

## 2. Intuition, Explainer Video, and Historical Arc

### Explainer Video (3:17, Full HD 1080p, Vietnamese narration)

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:860px;height:auto;aspect-ratio:16/9;border-radius:12px;background:#0b1020;" src="{{ site.baseurl }}/public/videos/reels/quadratic-residues-elliptic-curves_vi.mp4"></video>
</div>

This 3-minute-17-second Full HD 1080p explainer (narrated in Vietnamese) walks through the transition from coin-flip-like Legendre sequences to point counting on algebraic curves, the milestones of Aladov, Gauss, and Jacobsthal, the splitting of the genus-$$5$$ Jacobian into elliptic curves in Buchaev and Tsfasman (2026), the extension to length $$5$$, and the role of the generalized Sato–Tate conjecture.

### From Coin Flips to Curves: Key Milestones

Counting occurrences $$n_p(S)$$ of a pattern $$S \in \{R, N\}^l$$ has unfolded over more than two centuries, with each step in $$l$$ revealing deeper arithmetic geometry:

- **Length $$l = 1$$ (Fermat):** Among $$1, \dots, p-1$$, there are equally many residues and nonresidues, $$(p-1)/2$$ each.
- **Length $$l = 2$$ (Aladov, 1896):** Every pair count has an elementary closed form depending only on $$p \bmod 4$$:

$$
n_p(\text{RR}) = \frac{p - 4 - \left(\frac{-1}{p}\right)}{4}, \qquad n_p(\text{RN}) = \frac{p - \left(\frac{-1}{p}\right)}{4}, \qquad n_p(\text{NN}) = n_p(\text{NR}) = \frac{p - 2 + \left(\frac{-1}{p}\right)}{4}.
$$

- **Length $$l = 3$$ (Gauss 1814 & Jacobsthal 1906):** For $$p \equiv 3 \pmod 4$$, length-$$3$$ counts still depend only on $$p \bmod 8$$. For $$p \equiv 1 \pmod 4$$, however, a $$\sqrt{p}$$-scale oscillation appears — expressed by Jacobsthal (1906) via $$p = a^2 + b^2$$ (with $$a$$ odd), echoing the famous final entry of Gauss's 1814 mathematical diary. In modern terms, that oscillation is the **Frobenius trace** of the elliptic curve $$E_0: y^2 = x(x+1)(x+2)$$.
- **Length $$l = 4$$ for $$\text{RRRR}$$ (Kiritchenko–Tsfasman–Vlăduţ–Zakharevich):** The authors showed that $$\text{RRRR}$$ is controlled by a genus-$$5$$ curve whose symmetries force its Jacobian to split into elliptic curves.
- **All 16 patterns of length $$4$$ and 32 patterns of length $$5$$ (Buchaev & Tsfasman, 2026):** In an arXiv preprint ([arXiv:2607.17418](https://arxiv.org/abs/2607.17418), revised December 2026, not yet peer-reviewed), Abdulkadyr Buchaev and Michael Tsfasman (MIPT, Moscow) generalize this geometric method to obtain explicit formulas for **all 16 length-4 patterns** and **all 32 length-5 patterns**, and describe the limiting distributions of normalized error terms for $$l = 4$$ via the generalized Sato–Tate conjecture.

---

## 3. Formal Definitions and Main Results

### 3.1. Legendre Symbols, Indicator Functions, and Frobenius Traces

<div class="textbook-definition" markdown="1">
**Definition (Legendre symbol and pattern count).** For an odd prime $$p$$ and an integer $$a$$, the **Legendre symbol** $$\left(\frac{a}{p}\right)$$ equals $$+1$$ if $$a \not\equiv 0 \pmod p$$ is a quadratic residue modulo $$p$$, $$-1$$ if $$a$$ is a nonresidue, and $$0$$ if $$p \mid a$$.

For a pattern $$S = s_1 s_2 \cdots s_l \in \{R, N\}^l$$, define

$$
n_p(S) = \#\bigl\{1 \le x \le p - l : \bigl(w_p(x), w_p(x+1), \dots, w_p(x+l-1)\bigr) = S\bigr\}.
$$
</div>

Assign signs $$\sigma_i = +1$$ if $$s_i = R$$ and $$\sigma_i = -1$$ if $$s_i = N$$. For $$1 \le x \le p - l$$, the indicator function

$$
I_S(x) = \prod_{i=1}^{l} \frac{1}{2}\left(1 + \sigma_i \left(\frac{x + i - 1}{p}\right)\right)
$$

equals $$1$$ precisely when the length-$$l$$ window starting at $$x$$ matches $$S$$, and $$0$$ otherwise. Expanding this product over all nonempty subsets $$T \subseteq \{1, \dots, l\}$$ separates the main term $$p/2^l$$ from a linear combination of character sums

$$
\sum_{x \in \mathbb{F}_p} \left(\frac{\prod_{i \in T} (x + i - 1)}{p}\right).
$$

Each sum measures the point count (minus $$p$$) of the affine curve

$$
C_{S,T}^a : y^2 = f_{S,T}(x) = \prod_{i \in T} \varepsilon_i (x + i - 1)
$$

over $$\mathbb{F}_p$$, where $$\varepsilon_i$$ is a fixed residue or nonresidue matching $$s_i$$.

<div class="textbook-definition" markdown="1">
**Definition (Genus and Frobenius trace).** Let $$C_{S,T}$$ be the smooth projective closure of $$C_{S,T}^a$$ and let $$t = \lvert T \rvert$$. Its genus is

$$
g(C_{S,T}) = \left\lfloor \frac{t - 1}{2} \right\rfloor.
$$

The **Frobenius trace** of a smooth projective curve $$C$$ over $$\mathbb{F}_p$$ is

$$
a_p(C) = p + 1 - \#C(\mathbb{F}_p).
$$
</div>

The genus formula immediately explains three distinct arithmetic regimes:

- For $$t \le 2$$: $$g = 0$$ (rational curve), so $$a_p(C_{S,T}) = 0$$ — explaining why Aladov's length-$$2$$ formulas have no $$\sqrt{p}$$ error term.
- For $$t = 3$$ or $$t = 4$$: $$g = 1$$ (**elliptic** curve), producing $$\sqrt{p}$$-scale fluctuations bounded by Hasse's theorem $$\lvert a_p(E) \rvert \le 2\sqrt{p}$$.
- For $$t \ge 5$$: $$g \ge 2$$ (**hyperelliptic** curve), appearing for the first time at length $$l = 5$$.

### 3.2. Buchaev–Tsfasman Theorem (2026) for $$l = 4$$

For $$l = 4$$, the subsets $$T \subseteq \{1, 2, 3, 4\}$$ of size $$t \ge 3$$ yield exactly **five elliptic curves** defined over $$\mathbb{Q}$$:

$$
\begin{aligned}
E_0 &: y^2 = x(x+1)(x+2), & E_1 &: y^2 = x(x+1)(x+3), \\
E_2 &: y^2 = x(x+2)(x+3), & E_3 &: y^2 = (x+1)(x+2)(x+3), \\
E_4 &: y^2 = x(x+1)(x+2)(x+3).
\end{aligned}
$$

Geometric symmetries collapse these five traces down to at most **three Frobenius traces** $$a_0(p), a_1(p), a_4(p)$$:

1. $$E_0 \cong E_3$$ over $$\mathbb{Q}$$ (via $$x \mapsto x + 1$$), so $$a_0(p) = a_3(p)$$ for all $$p$$.
2. When $$p \equiv 3 \pmod 4$$, $$E_0$$ is isomorphic to its own quadratic twist, forcing $$a_0(p) = 0$$.
3. Via $$x \mapsto -x - 3$$, $$E_1 \cong E_2$$ over $$\mathbb{F}_p$$ when $$p \equiv 1 \pmod 4$$ (so $$a_1(p) = a_2(p)$$), whereas $$E_1$$ and $$E_2$$ are quadratic twists of each other when $$p \equiv 3 \pmod 4$$ (so $$a_2(p) = -a_1(p)$$).

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Buchaev & Tsfasman, 2026).** For every prime $$p \ge 5$$ and every pattern $$S \in \{R, N\}^4$$, the count $$n_p(S)$$ is controlled by a genus-$$5$$ curve $$C_S$$ whose Jacobian splits into the elliptic curves $$E_0, E_1, E_2, E_3, E_4$$. Specifically, there exist an integer linear combination $$A_{S,r}(p)$$ of $$a_0(p), a_1(p), a_4(p)$$ (depending on $$r \in \{1, 3\}$$ with $$p \equiv r \pmod 4$$) and a bounded boundary term $$c_{p,S}(4)$$ (depending only on $$p \bmod 24$$) such that

$$
n_p(S) = \frac{p}{16} - \frac{A_{S,r}(p)}{16} + c_{p,S}(4).
$$

Moreover, letting $$\kappa_{S,r}$$ denote the sum of the absolute values of the coefficients in $$A_{S,r}(p)$$, the Hasse–Weil bound gives

$$
\left\lvert n_p(S) - \frac{p}{16} \right\rvert \le \frac{\kappa_{S,r}}{8}\sqrt{p} + \frac{39}{16} \le \frac{5}{8}\sqrt{p} + \frac{39}{16}.
$$
</div>

Selected entries from Theorem 1 of Buchaev & Tsfasman (2026):

| Pattern $$S$$ | $$A_{S,1}(p)$$ for $$p \equiv 1 \pmod 4$$ | $$A_{S,3}(p)$$ for $$p \equiv 3 \pmod 4$$ |
| :--- | :--- | :--- |
| $$\text{RRRR}$$ | $$2a_0 + 2a_1 + a_4$$ | $$a_4$$ |
| $$\text{NNNN}$$ | $$-2a_0 - 2a_1 + a_4$$ | $$a_4$$ |
| $$\text{NRRR}, \text{RRRN}$$ | $$-2a_1 - a_4$$ | $$-a_4$$ |
| $$\text{RNNR}$$ | $$2a_0 - 2a_1 + a_4$$ | $$a_4$$ |
| $$\text{RNRN}$$ | $$a_4$$ | $$2a_1 + a_4$$ |
| $$\text{NNRR}$$ | $$a_4$$ | $$2a_1 + a_4$$ |
| $$\text{RRNN}$$ | $$a_4$$ | $$-2a_1 + a_4$$ |

### 3.3. Length $$l = 5$$ and the Generalized Sato–Tate Conjecture

At length $$l = 5$$ (all 32 patterns in $$\{R, N\}^5$$), in addition to new cubic and quartic elliptic curves (such as $$E_5: y^2 = x(x+1)(x+4)$$ and $$E_6: y^2 = x(x+2)(x+4)$$), the full subset $$T = \{1, 2, 3, 4, 5\}$$ introduces a **genus-$$2$$ hyperelliptic curve**:

$$
H : y^2 = x(x+1)(x+2)(x+3)(x+4),
$$

equivalently $$y^2 = (x-2)(x-1)x(x+1)(x+2)$$. Its Frobenius trace enters all 32 length-$$5$$ formulas explicitly.

Statistically, for $$l = 4$$, normalizing the error term as

$$
\Delta_p(S) = \frac{n_p(S) - p/16}{\sqrt{p}}
$$

leads Buchaev and Tsfasman to determine the limiting distributions as $$p \to \infty$$ using the **generalized Sato–Tate conjecture (GST)**. Because $$E_0$$ has complex multiplication (CM) while $$E_1$$ and $$E_4$$ are non-CM, the limiting distribution depends sensitively on both $$S$$ and $$p \bmod 4$$: single-curve cases follow unconditionally from the Sato–Tate theorem, whereas **four length-4 cases** remain conditional on the generalized Sato–Tate conjecture.

---

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 1 (Direct verification for $$p = 13$$ and $$p = 19$$).**

1. **For $$p = 13 \equiv 1 \pmod 4$$:**
   - $$W_{13} = \text{R N R R N N N N R R N R}$$, giving $$n_{13}(\text{RRRR}) = 0$$ and $$n_{13}(\text{NNNN}) = 1$$.
   - Direct point counting over $$\mathbb{F}_{13}$$ yields
     $$a_0(13) = a_3(13) = 6, \qquad a_1(13) = a_2(13) = -2, \qquad a_4(13) = -2.$$
   - Hence $$A_{\text{RRRR}, 1}(13) = 2(6) + 2(-2) + (-2) = 6$$, and with $$c_{13,\text{RRRR}}(4) = -\frac{7}{16}$$:
     $$n_{13}(\text{RRRR}) = \frac{13 - 6}{16} - \frac{7}{16} = 0.$$

2. **For $$p = 19 \equiv 3 \pmod 4$$:**
   - $$W_{19} = \text{R N N R R R R N R N R N N N N R R N}$$, giving $$n_{19}(\text{RRRR}) = 1$$ and $$n_{19}(\text{RNRN}) = 2$$.
   - The Frobenius traces are
     $$a_0(19) = a_3(19) = 0, \qquad a_1(19) = -4, \qquad a_2(19) = +4, \qquad a_4(19) = -4.$$
   - As predicted for $$p \equiv 3 \pmod 4$$, $$a_0 = 0$$ and $$a_2 = -a_1$$. Moreover $$A_{\text{RRRR}, 3}(19) = a_4(19) = -4$$, so
     $$n_{19}(\text{RRRR}) = \frac{19 - (-4)}{16} - \frac{7}{16} = \frac{16}{16} = 1.$$
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Exact accounting of the deviation at $$p = 101$$).**

For $$p = 101 \equiv 1 \pmod 4$$, the naive coin-flip expectation is $$101/16 = 6.3125$$, yet actual counts give $$n_{101}(\text{RRRR}) = 8$$ and $$n_{101}(\text{NNNN}) = 6$$. Computing the three Frobenius traces over $$\mathbb{F}_{101}$$ gives

$$
a_0(101) = -2, \qquad a_1(101) = -6, \qquad a_4(101) = -18.
$$

With $$c_{101}(4) = -\frac{7}{16}$$:

- For $$\text{RRRR}$$: $$A_{\text{RRRR}, 1}(101) = 2(-2) + 2(-6) + (-18) = -34$$, so $$n_{101}(\text{RRRR}) = \frac{101 + 34 - 7}{16} = 8$$.
- For $$\text{NNNN}$$: $$A_{\text{NNNN}, 1}(101) = -2(-2) - 2(-6) + (-18) = -2$$, so $$n_{101}(\text{NNNN}) = \frac{101 + 2 - 7}{16} = 6$$.
</div>

---

## 5. Applications and Broader Significance

- **Arithmetic–geometry unity:** Quadratic residue patterns provide an elementary gateway to the guiding philosophy behind the Weil conjectures and the [Langlands Program]({{ site.baseurl }}/contents/en/chapter02/02_02_Langlands_Program/): combinatorial patterns among primes are governed by cohomology and Frobenius traces of algebraic varieties.
- **Pseudorandomness and cryptography:** Legendre sequences form the basis of the Legendre pseudorandom function (Legendre PRF) used in modern symmetric cryptography and coding theory. Explicit Hasse–Weil bounds like Corollary 1 of Buchaev–Tsfasman certify quantitative uniformity for length-$$4$$ and length-$$5$$ bit blocks.
- **Concrete testbed for generalized Sato–Tate:** Length-$$4$$ residue patterns offer an easily computable laboratory for studying joint Frobenius trace distributions across products of elliptic curves.

---

## 6. Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Write out $$W_{17}$$ for $$p = 17$$ and count $$n_{17}(\text{RR})$$, $$n_{17}(\text{RN})$$, $$n_{17}(\text{NR})$$, and $$n_{17}(\text{NN})$$ directly. Verify your counts against Aladov's formulas.

<details markdown="1">
<summary>Solution</summary>

The nonzero squares modulo $$17$$ are $$1, 2, 4, 8, 9, 13, 15, 16$$, so $$W_{17} = \text{R R N R N N N R R N N N R N R R}$$. Direct counting gives $$n_{17}(\text{RR}) = 3$$ and $$n_{17}(\text{RN}) = n_{17}(\text{NR}) = n_{17}(\text{NN}) = 4$$, matching Aladov's formulas with $$\left(\frac{-1}{17}\right) = +1$$.
</details>

### Tier 2: Conceptual

**Exercise 2.** Using the genus formula $$g = \lfloor (t-1)/2 \rfloor$$ for $$y^2 = \prod_{i \in T}(x + i - 1)$$ with $$t = \lvert T \rvert$$, explain why (a) Aladov's formulas for $$l = 2$$ have no $$\sqrt{p}$$ fluctuation term, and (b) hyperelliptic curves of genus $$g \ge 2$$ first enter at $$l = 5$$.

<details markdown="1">
<summary>Solution</summary>

(a) For $$l = 2$$, every subset $$T \subseteq \{1, 2\}$$ has $$t \le 2$$, giving $$g = 0$$ (rational curves) and $$a_p = 0$$. (b) Genus $$g \ge 2$$ requires $$\lfloor (t-1)/2 \rfloor \ge 2 \iff t \ge 5$$, which first occurs when $$l = 5$$ with $$T = \{1, 2, 3, 4, 5\}$$.
</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove that for every odd prime $$p$$, the elliptic curves $$E_0: y^2 = x(x+1)(x+2)$$ and $$E_3: y^2 = (x+1)(x+2)(x+3)$$ have identical Frobenius traces $$a_0(p) = a_3(p)$$, and that $$a_0(p) = 0$$ whenever $$p \equiv 3 \pmod 4$$.

<details markdown="1">
<summary>Solution</summary>

The translation $$u = x + 1$$ gives an isomorphism $$E_3 \xrightarrow{\sim} E_0$$ over $$\mathbb{Q}$$ (hence over every $$\mathbb{F}_p$$), so $$a_0(p) = a_3(p)$$. Setting $$x = t - 1$$ rewrites $$E_0$$ as $$y^2 = t(t^2 - 1)$$, where $$f(t) = t(t^2 - 1)$$ is odd. For $$p \equiv 3 \pmod 4$$, $$\left(\frac{-1}{p}\right) = -1$$, so the Legendre symbols at $$t$$ and $$-t$$ cancel pairwise, giving $$a_0(p) = -\sum_{t \in \mathbb{F}_p} \left(\frac{f(t)}{p}\right) = 0$$.
</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Why do $$n_p(\text{RRRR})$$ and $$n_p(\text{NNNN})$$ depend only on $$a_4(p)$$ when $$p \equiv 3 \pmod 4$$, yet depend on all three traces $$a_0(p), a_1(p), a_4(p)$$ when $$p \equiv 1 \pmod 4$$? How does this affect the worst-case bound on $$\lvert n_p(\text{RRRR}) - p/16 \rvert$$?

<details markdown="1">
<summary>Solution</summary>

When $$p \equiv 3 \pmod 4$$, both $$a_0(p) = a_3(p) = 0$$ and $$a_1(p) + a_2(p) = 0$$ (since $$E_1$$ and $$E_2$$ are quadratic twists), leaving only $$a_4(p)$$. Consequently $$\kappa_{\text{RRRR}, 3} = 1$$ (leading error bound $$\frac{1}{8}\sqrt{p}$$), five times tighter than $$\kappa_{\text{RRRR}, 1} = 5$$ (leading bound $$\frac{5}{8}\sqrt{p}$$) for $$p \equiv 1 \pmod 4$$.
</details>

### Tier 5: Exploratory

**Exercise 5.** Write a short Python script to compute $$\Delta_p(\text{RRRR}) = \bigl(n_p(\text{RRRR}) - p/16\bigr)/\sqrt{p}$$ over all primes $$5 \le p \le 20\,000$$ and plot separate histograms for $$p \equiv 1 \pmod 4$$ and $$p \equiv 3 \pmod 4$$. Compare the widths of the two histograms with Exercise 4 and examine whether the $$p \equiv 3 \pmod 4$$ histogram matches a Sato–Tate semicircular law.

---

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Although the Legendre word $$W_p \in \{R, N\}^{p-1}$$ resembles random coin flips, pattern counts $$n_p(S)$$ translate directly into **point counts on algebraic curves** over $$\mathbb{F}_p$$.
- Rational curves ($$g = 0$$) yield elementary formulas at $$l = 2$$ (Aladov); elliptic curves ($$g = 1$$) first enter at $$l = 3$$ (Gauss 1814, Jacobsthal 1906).
- **Abdulkadyr Buchaev** and **Michael Tsfasman** (2026, [arXiv:2607.17418](https://arxiv.org/abs/2607.17418), preprint not yet peer-reviewed) derive explicit formulas for **all 16 length-4 patterns** (via a genus-$$5$$ curve whose Jacobian splits into five elliptic curves $$E_0, \dots, E_4$$) and **all 32 length-5 patterns** (introducing a genus-$$2$$ hyperelliptic curve).
- The limiting error distributions for $$l = 4$$ are described through the **generalized Sato–Tate conjecture**, with four length-$$4$$ cases remaining conditional on it.
</div>

---

## References

- A. Buchaev, M. Tsfasman, *Quadratic residue patterns of length 4 and 5*, arXiv preprint (2026, not yet peer-reviewed): [arXiv:2607.17418](https://arxiv.org/abs/2607.17418).
- The Primary, *Hidden geometric curves dictate how squares align along prime number lines* (December 27, 2026): [theprimary.com](https://theprimary.com/science/2026-12-27/elliptic-curves-quadratic-residues-primes).
- V. Kiritchenko, M. Tsfasman, S. Vlăduţ, I. Zakharevich, *Quadratic residue patterns, algebraic curves and a K3 surface*, Indagationes Mathematicae.
- E. Jacobsthal, *Über die Darstellung der Primzahlen der Form $$4n + 1$$ als Summe zweier Quadrate*, Journal für die reine und angewandte Mathematik 132 (1907), 238–245.

### Related Articles

- [04-15: The Arctic Circle Theorem]({{ site.baseurl }}/contents/en/chapter04/04_15_Arctic_Circle/)
- [01-04: Birch and Swinnerton-Dyer Conjecture]({{ site.baseurl }}/contents/en/chapter01/01_04_Birch_Swinnerton_Dyer/)
- [02-18: Deligne and the Weil Conjectures]({{ site.baseurl }}/contents/en/chapter02/02_18_Deligne_Weil/)
- [07-05: Randomness and Order]({{ site.baseurl }}/contents/en/chapter07/07_05_Explore_Randomness_Order/)
