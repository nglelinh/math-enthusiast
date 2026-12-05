---
layout: post
title: "The Riemann Hypothesis: from Euler's product to a Lean proof (Nov 2026)"
chapter: '01'
order: 11
owner: Nguyen Le Linh
lang: en
categories:
- chapter01
---

This lesson follows one short thread: **Euler's product** links primes to the zeta function, **analytic continuation** extends it, the **zeros** sit (conjecturally) on the line $$\operatorname{Re} s = \tfrac12$$, and those zeros control the **error in counting primes**. It ends with the news of November 2026: a proof of the Riemann Hypothesis written in **Lean** has been machine-checked.

It complements, not replaces, two existing lessons:

- [The Riemann Hypothesis]({{ site.baseurl }}/contents/en/chapter01/01_02_Riemann_Hypothesis/): history, the zeta function, the explicit formula, consequences.
- [Exploring prime spirals]({{ site.baseurl }}/contents/en/chapter07/07_14_Explore_Prime_Spirals/): Dirichlet's theorem and the indirect link to the Generalized Riemann Hypothesis.

## Learning goals

After this lesson you can:

- Explain why $$\sum 1/n^s = \prod_p 1/(1-p^{-s})$$ is the sieve of Eratosthenes written as a series.
- Say what analytic continuation does, and why $$-2, -4, -6, \dots$$ are the "trivial" zeros.
- State the Riemann Hypothesis and connect it to the error between $$\pi(x)$$ and $$\operatorname{li}(x)$$.
- Summarize accurately what has been verified about the Lean proof (November 2026), and what has not.

---

## 1. Euler's product: the sieve written as a series

For real $$s > 1$$ let

$$\zeta(s) = 1 + \frac{1}{2^s} + \frac{1}{3^s} + \frac{1}{4^s} + \cdots = \sum_{n \ge 1} \frac{1}{n^s}.$$

Multiplying by $$1/2^s$$ gives $$\frac{1}{2^s} + \frac{1}{4^s} + \frac{1}{6^s} + \cdots$$, exactly the terms with even denominators. Subtract:

$$\Bigl(1 - \frac{1}{2^s}\Bigr)\zeta(s) = 1 + \frac{1}{3^s} + \frac{1}{5^s} + \frac{1}{7^s} + \cdots$$

Repeat with $$3$$: multiplying by $$1 - 3^{-s}$$ removes the odd multiples of 3. Then $$5$$, then $$7$$… After each step the surviving $$n$$ are those not divisible by any prime used so far — precisely the sieve of Eratosthenes. Sieve by every prime and only $$1$$ is left:

<div class="textbook-theorem" markdown="1">
**Theorem (Euler, 1737).** For $$s > 1$$,

$$\zeta(s) = \sum_{n \ge 1} \frac{1}{n^s} = \prod_{p \text{ prime}} \frac{1}{1 - p^{-s}}.$$
</div>

<div class="textbook-proof" markdown="1">
**Proof idea.** Each factor is a geometric series: $$\frac{1}{1-p^{-s}} = 1 + p^{-s} + p^{-2s} + \cdots$$. Multiplying them out, every term has the form $$(p_1^{a_1} \cdots p_k^{a_k})^{-s}$$. By the fundamental theorem of arithmetic each $$n \ge 1$$ factors **in exactly one way**, so each $$1/n^s$$ appears exactly once. For $$s > 1$$ everything converges absolutely, so the rearrangement is allowed.
</div>

**Illustration 1.** At $$s = 2$$ Euler knew $$\zeta(2) = \pi^2/6 \approx 1.6449$$. Partial products:

| Primes $$p \le$$ | 2 | 3 | 5 | 7 | 11 |
|---|---|---|---|---|---|
| $$\prod 1/(1-p^{-2})$$ | 1.3333 | 1.5000 | 1.5625 | 1.5951 | 1.6083 |

The product climbs towards $$1.6449$$. The left side involves every integer, the right side only primes.

**A small corollary.** As $$s \to 1^+$$ the left side diverges (harmonic series), so the product must be infinite: **there are infinitely many primes**.

---

## 2. Analytic continuation and the trivial zeros

Riemann (1859) let $$s = \sigma + it$$ be complex. The series $$\sum n^{-s}$$ converges only for $$\operatorname{Re} s > 1$$, but there is **exactly one** analytic function on $$\mathbb{C} \setminus \{1\}$$ that agrees with it there; it is still called $$\zeta(s)$$. This unique extension is **analytic continuation**. At $$s = 1$$, $$\zeta$$ has a simple pole.

It satisfies the **functional equation**

$$\zeta(s) = 2^s \pi^{s-1} \sin\Bigl(\frac{\pi s}{2}\Bigr) \Gamma(1-s)\, \zeta(1-s),$$

relating $$s$$ and $$1-s$$. The factor $$\sin(\pi s/2)$$ vanishes at $$s = -2, -4, -6, \dots$$, so $$\zeta(-2) = \zeta(-4) = \cdots = 0$$: the **trivial zeros**.

All other zeros (the **nontrivial zeros**) lie in the **critical strip** $$0 < \operatorname{Re} s < 1$$, symmetric about the line $$\operatorname{Re} s = \tfrac12$$.

<div class="textbook-statement" markdown="1">
**Riemann Hypothesis (RH).** Every nontrivial zero of $$\zeta(s)$$ has real part $$\tfrac12$$.
</div>

**Illustration 2.** Imaginary parts of the first ten zeros on $$\operatorname{Re} s = \tfrac12$$:

$$14.13,\ 21.02,\ 25.01,\ 30.42,\ 32.94,\ 37.59,\ 40.92,\ 43.33,\ 48.01,\ 49.77.$$

Plotting $$\zeta(\tfrac12 + it)$$ as $$t$$ grows traces a looping curve; every pass through the origin is a zero (see the video below).

---

## 3. Zeros and counting primes

Let $$\pi(x)$$ be the number of primes $$\le x$$.

<div class="textbook-theorem" markdown="1">
**Prime Number Theorem (Hadamard, de la Vallée Poussin, 1896).**

$$\pi(x) \sim \frac{x}{\ln x}, \qquad \text{and better,} \qquad \pi(x) \sim \operatorname{li}(x) = \int_0^x \frac{dt}{\ln t}.$$
</div>

**Illustration 3.** At $$x = 10^6$$:

| | value |
|---|---|
| $$\pi(10^6)$$ | 78,498 |
| $$10^6 / \ln 10^6$$ | ≈ 72,382 |
| $$\operatorname{li}(10^6)$$ | ≈ 78,628 |

$$\operatorname{li}(x)$$ is off by less than 0.2%, $$x/\ln x$$ by about 8%.

The real question is **how large is $$\pi(x) - \operatorname{li}(x)$$?** Riemann's explicit formula expresses the error as a sum of "waves" $$x^\rho$$, one for each zero $$\rho$$. A wave has size $$x^{\operatorname{Re}\rho}$$, so zeros further from the line $$\tfrac12$$ would mean larger errors.

<div class="textbook-theorem" markdown="1">
**Theorem (von Koch, 1901).** RH is equivalent to

$$\pi(x) = \operatorname{li}(x) + O\bigl(\sqrt{x}\,\ln x\bigr).$$

Schoenfeld (1976) made it explicit: if RH holds then $$\vert \pi(x) - \operatorname{li}(x)\vert  < \frac{\sqrt{x}\,\ln x}{8\pi}$$ for all $$x \ge 2657$$.
</div>

In short: RH says the primes are "as random as possible" — the error is no worse than square-root size.

---

## 4. Checking by computer

For over a century people computed zeros and checked that they lie on the line $$\tfrac12$$. In 2004 X. Gourdon checked the **first $$10^{13}$$ (ten trillion) zeros**: all on $$\operatorname{Re} s = \tfrac12$$. But a finite check is not a proof — there are infinitely many zeros.

---

## 5. November 2026: a proof in Lean

This section states only what the sources below confirm.

**20 November 2026.** Levent Alpöge, a mathematician at Anthropic, released a proof of the Riemann Hypothesis as a **Lean** library of about **17 million lines**. He told Scientific American: *"I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis."*

**Who checked what.**

- The Lean FRO and the Mathlib Initiative wrote on the Lean community blog (21 Nov 2026) that they have full confidence that **both the statement and the proof are correct**; the proof was checked by Lean's kernel and independent checkers (con-leche, con-ron…), and the statement was compared using `comparator`. The statement is Mathlib's existing definition `RiemannHypothesis`:

```lean
def RiemannHypothesis : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1),
    s.re = 1 / 2
```

  In words: every $$s$$ with $$\zeta(s) = 0$$ that is not $$-2, -4, -6, \dots$$ and is not $$1$$ has real part $$\tfrac12$$ — exactly the definition in section 2.
- Andrew Sutherland (MIT) independently compiled the result in Lean. His overview page reports 175,187 files and 17,374,215 lines (15,531,759 lines of code), using only Lean's three standard axioms (`propext`, `Classical.choice`, `Quot.sound`), accepted by Lean's kernel and by independent checkers such as nanoda and con-leche.
- The library also proves the **Generalized Riemann Hypothesis for Dirichlet L-functions** — the same functions behind the [prime spirals lesson]({{ site.baseurl }}/contents/en/chapter07/07_14_Explore_Prime_Spirals/).

**25 November 2026: a short proof.** Luke Sernau released a much shorter version (repository `lsernau/grh-lean`): the compact edition has 794 files and 112,827 lines, of which **76,149 are code**, proving the same five headline theorems. Both editions pass `lake comparator --paranoid`. Sutherland's page is explicit that this version is **machine-checked only**: no mathematician has read it through, and no paper accompanies it.

**What does machine-checked mean?** Lean is a proof assistant: every inference must be accepted by Lean's kernel. If the statement really is RH (compared against Mathlib's definition) and independent checkers accept the proof, there is no room for an overlooked logical error. What the machine does **not** do is explain *why* the proof works; reading it, understanding it and extracting new ideas is still the mathematicians' job.

---

## Short video: from Euler's product to the Lean proof

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#000;" src="{{ site.baseurl }}/public/videos/reels/rh-euler-zeta-lean_vi.mp4"></video>
</div>

The video (about 3 min 45 s, music bed; on-screen text is in Vietnamese, narration will be added later) walks through the Euler sieve, partial products converging to $$\pi^2/6$$, analytic continuation, zeros on $$\operatorname{Re} s = 1/2$$, $$\pi(x)$$ against $$x/\ln x$$ and $$\operatorname{li}(x)$$, the $10^{13}$ checked zeros, and the scrolling Lean proof.

<small>Music: "Healing" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. <a href="http://creativecommons.org/licenses/by/4.0/">http://creativecommons.org/licenses/by/4.0/</a></small>

---

## Exercises

1. Compute $$\prod_{p \le 5} \frac{1}{1 - p^{-2}}$$ by hand and check that it equals $$25/16$$.
2. Write $$\bigl(1 - 2^{-s}\bigr)\bigl(1 - 3^{-s}\bigr)\zeta(s)$$ as a series. Which $$n$$ survive?
3. Using $$\pi(10^6) = 78{,}498$$ and $$\operatorname{li}(10^6) \approx 78{,}628$$, check that the error is below $$\sqrt{x}\ln x/(8\pi)$$ at $$x = 10^6$$.
4. Read the Lean definition `RiemannHypothesis` in section 5 and explain the role of each hypothesis `riemannZeta s = 0`, `¬∃ n, s = -2 * (n + 1)`, `s ≠ 1`.

## Common misconceptions

- *"Checking $$10^{13}$$ zeros is enough."* No: there are infinitely many zeros; finite checks are evidence only.
- *"A machine-checked proof needs no human reader."* The machine guarantees correctness; understanding the proof, and learning from it, still needs people.
- *"RH gives a simple formula for primes."* RH bounds the counting error by about $$\sqrt{x}\ln x$$; it gives no formula for the $$n$$-th prime.

## References

- Lean FRO and Mathlib Initiative, *The Riemann Hypothesis*, Lean community blog (21 Nov 2026): [leanprover-community.github.io/blog/posts/riemann-hypothesis/](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
- Scientific American, *Anthropic mathematician claims to prove Riemann hypothesis, most famous problem in all of math* (20 Nov 2026): [scientificamerican.com](https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/)
- A. Sutherland, proof overview: [math.mit.edu/~drew/grh/](https://math.mit.edu/~drew/grh/) and short proof: [math.mit.edu/~drew/shortgrh/](https://math.mit.edu/~drew/shortgrh/)
- Mathlib, `Mathlib/NumberTheory/LSeries/RiemannZeta.lean` (definition `RiemannHypothesis`).
- X. Gourdon, *The $$10^{13}$$ first zeros of the Riemann Zeta function, and zeros computation at very large height* (2004).
- L. Schoenfeld, *Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II*, Math. Comp. 30 (1976).
