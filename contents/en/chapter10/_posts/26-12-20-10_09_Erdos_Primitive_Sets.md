---
layout: post
title: "10-09: Paul Erdős's Problems on Primitive Sets"
chapter: '10'
order: 10
lang: en
categories: [chapter10]
---
A [prime number]({{ site.baseurl }}/contents/en/chapter05/05_02_Euclid_Infinite_Primes/) is not divisible by any other prime. Extending this property from a single number to a set gives the notion of a **primitive set**: a set of integers in which no element divides another. Paul Erdős studied such sets from 1935 and posed several questions about their size. Two representative questions are the primitive set conjecture, [proved by Jared Duker Lichtman in 2022](https://arxiv.org/abs/2202.02384), and [Erdős problem 1196](https://www.erdosproblems.com/1196) on primitive sets of large numbers, solved in April 2026 and mentioned in [2026, the Year Mathematics Changed]({{ site.baseurl }}/contents/en/chapter10/10_08_Year_Mathematics_Changed/). This article presents the definition, the classical results, and these two problems together with the ideas of their proofs.

---

## 1. Primitive sets

<div class="textbook-definition" markdown="1">
**Definition (Primitive set).** A set $$A$$ of integers greater than $$1$$ is **primitive** if for all distinct $$a, b \in A$$, $$a$$ does not divide $$b$$ and $$b$$ does not divide $$a$$.
</div>

In the language of orders, divisibility is a partial order on the positive integers, and a primitive set is an **antichain** of this order: a set in which no two elements are comparable.

<div class="textbook-example" markdown="1">
**Examples.**

- The set $$\mathcal{P}$$ of primes is primitive.
- For each $$k \ge 1$$, the set $$\mathbb{N}_k$$ of integers with exactly $$k$$ prime factors (counted with multiplicity) is primitive, because if $$a$$ divides $$b$$ and $$a \ne b$$, then $$b$$ has more prime factors than $$a$$.
- For every $$x \ge 1$$, the integers in the interval $$(x, 2x]$$ form a primitive set, because if $$a < b$$ and $$a$$ divides $$b$$, then $$b \ge 2a > 2x$$.
- The set of even perfect numbers is primitive (every even perfect number has the form $$2^{p-1}(2^p - 1)$$ with $$2^p - 1$$ prime, so none divides another; whether odd perfect numbers exist remains open).
- The set $$\{4, 6, 9, 10, 15, 25\}$$ is primitive, whereas $$\{4, 6, 12, 18\}$$ is not, since $$4 \mid 12$$ and $$6 \mid 12$$.
</div>

![Divisibility diagram: a primitive set and a non-primitive set]({{ site.baseurl }}/img/chapter_img/primitive_hasse_en.svg)

*Figure 1. Part of the divisibility order. (a) The set $$A = \{4, 6, 9, 10, 15, 25\}$$ is primitive. (b) The set $$B = \{4, 6, 12, 18\}$$ is not primitive, since it contains the pairs $$4 \mid 12$$, $$6 \mid 12$$ and $$6 \mid 18$$.*

The notion grew out of the study of abundant numbers. Davenport proved that the set of abundant numbers has positive asymptotic density; Erdős later found an elementary proof using primitive abundant numbers, that is, abundant numbers with no proper divisor that is abundant. These arguments led to the definition of primitive sets and to their study as objects in their own right.

---

## 2. Density of primitive sets

<div class="textbook-definition" markdown="1">
**Asymptotic density.** For $$S \subset \mathbb{N}$$, the upper and lower asymptotic densities of $$S$$ are

$$
\overline{d}(S) = \limsup_{x \to \infty} \frac{|S \cap [1, x]|}{x}, \qquad \underline{d}(S) = \liminf_{x \to \infty} \frac{|S \cap [1, x]|}{x}.
$$
</div>

The intervals $$(x, 2x]$$ show that a finite primitive set can occupy half of the integers in $$[1, 2x]$$. In 1934, [Besicovitch](https://doi.org/10.1007/BF01448032) proved that there are infinite primitive sets whose upper asymptotic density is arbitrarily close to $$1/2$$. Conversely, in 1935, [Behrend](https://doi.org/10.1112/jlms/s1-10.37.42) and [Erdős](https://www.renyi.hu/~p_erdos/1935-04.pdf) proved that the lower asymptotic density of every primitive set is $$0$$. Thus the density of a primitive set can oscillate between values close to $$1/2$$ and values close to $$0$$.

<div class="textbook-theorem" markdown="1">
**Theorem (Erdős, 1935).** For every primitive set $$A$$ the following series converges, and its sum is bounded uniformly in $$A$$:

$$
f(A) := \sum_{a \in A} \frac{1}{a \log a} \;<\; \infty.
$$
</div>

Since $$\sum_n \frac{1}{n \log n}$$ diverges, the convergence of $$f(A)$$ shows that a primitive set is sparse in a logarithmically averaged sense. The quantity $$f(A)$$ measures the size of a primitive set more suitably than asymptotic density: it assigns smaller weights to larger numbers and is finite for every primitive set.

---

## 3. The Erdős primitive set conjecture

Once $$f(A)$$ is known to be uniformly bounded, it is natural to ask for the largest value and for the set where it is attained. Erdős conjectured that the primes form the largest primitive set in this sense.

<div class="textbook-statement" markdown="1">
**Erdős primitive set conjecture ([Erdős problem 164](https://www.erdosproblems.com/164)).** For every primitive set $$A$$,

$$
f(A) \;\le\; f(\mathcal{P}) = \sum_{p} \frac{1}{p \log p} \approx 1.6366.
$$
</div>

The value $$f(\mathcal{P})$$ was computed by Cohen; its leading digits are recorded in [OEIS A137245](https://oeis.org/A137245). Partial results before the conjecture was proved:

- In 1993, Erdős and Zhang proved $$f(A) < 1.84$$ for every primitive set $$A$$.
- In 2019, Lichtman and Pomerance improved this to $$f(A) < e^{\gamma} \approx 1.781$$, where $$\gamma$$ is the Euler–Mascheroni constant.

One approach splits $$A$$ according to the least prime factor. For each prime $$p$$, let $$A_p$$ be the set of elements of $$A$$ whose least prime factor is $$p$$. A prime $$p$$ is called **Erdős strong** if $$f(A_p) \le f(\{p\})$$ for every primitive set $$A$$. If every prime is Erdős strong, the conjecture follows. The sufficient condition

$$
e^{\gamma} \prod_{q < p} \left(1 - \frac{1}{q}\right) \le \frac{1}{\log p}
$$

holds for each of the first $$10^8$$ odd primes, but fails for $$p = 2$$ because $$\log 2 > e^{-\gamma}$$. The case $$p = 2$$ therefore requires a different argument.

<div class="textbook-theorem" markdown="1">
**Theorem (Lichtman, 2022).** For every primitive set $$A$$, $$f(A) \le f(\mathcal{P})$$. Moreover, every odd prime is Erdős strong.
</div>

The proof was posted on arXiv on [February 4, 2022](https://arxiv.org/abs/2202.02384) and published in [*Forum of Mathematics, Pi*](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/proof-of-the-erdos-primitive-set-conjecture/7D838547DEF207B0442E6DCB8BBAA657) in 2023. Its main ideas are as follows.

**Step 1. Mertens' theorem.** For $$a \in A$$, let $$P(a)$$ be the largest prime factor of $$a$$. Since $$P(a) \le a$$,

$$
f(A) = \sum_{a \in A} \frac{1}{a \log a} \;\le\; \sum_{a \in A} \frac{1}{a \log P(a)} \;\approx\; e^{\gamma} \sum_{a \in A} \frac{1}{a} \prod_{p < P(a)} \left(1 - \frac{1}{p}\right).
$$

**Step 2. Rough multiples.** For each $$a$$, consider the set $$L_a$$ of multiples $$ba$$ such that every prime factor of $$b$$ is at least $$P(a)$$. The natural density of $$L_a$$ equals $$a^{-1} \prod_{p < P(a)} (1 - p^{-1})$$. Primitivity of $$A$$ implies that the sets $$L_a$$ are pairwise disjoint, so the sum of these densities is at most $$1$$. Combined with step 1, this gives the bound $$e^{\gamma}$$ of Lichtman and Pomerance; the argument goes back to Erdős's 1935 proof.

**Step 3. The loss.** Replacing $$\log a$$ by $$\log P(a)$$ loses a factor $$\log P(a)/\log a$$. The loss is small when $$a$$ is close to a prime, that is, when $$P(a)$$ is close to $$a$$, and large when $$a$$ has many small prime factors. Lichtman proved that a primitive set cannot contain too many elements $$a$$ with $$P(a)$$ only slightly smaller than $$a$$: if $$P(a)^{1+v} > a$$ for all $$a \in A$$, then the sum of the densities in step 2 is bounded by $$\sqrt{v}$$ instead of $$1$$, for $$0 < v < 1$$.

**Step 4. The factor $$\pi/4$$.** Balancing the saving $$1/(1+v)$$ against the bound $$\sqrt{v}$$ yields a saving factor $$\int_0^1 \frac{dv}{2\sqrt{v}\,(1+v)} = \pi/4$$ for the contribution of the composite elements. Since $$e^{\gamma} \pi/4 < f(\mathcal{P})$$, the sum $$f(A)$$ is largest when all elements are prime. Small numbers are handled separately by explicit bounds.

Whether $$2$$ is Erdős strong remained open in Lichtman's paper; in 2026 the question was answered affirmatively (see Section 5).

![Comparison of the value of f for the primes with known upper bounds]({{ site.baseurl }}/img/chapter_img/primitive_f_bounds_en.svg)

*Figure 2. The value $$f(\mathcal{P})$$ and upper bounds for $$f(A)$$: the bounds $$1.84$$ (1993) and $$e^{\gamma}$$ (2019) for arbitrary primitive sets; the bounds $$e^{\gamma}\pi/4 + o(1)$$ and $$1 + o(1)$$ for primitive sets contained in $$[x, \infty)$$ as $$x \to \infty$$.*

---

## 4. Primitive sets of large numbers

In 1966, Erdős, Sárközy and Szemerédi asked about primitive sets containing no small numbers.

<div class="textbook-statement" markdown="1">
**Erdős–Sárközy–Szemerédi conjecture (1966), [Erdős problem 1196](https://www.erdosproblems.com/1196).**

$$
\lim_{x \to \infty} \sup_{\substack{A \subset [x, \infty) \\ A \text{ primitive}}} f(A) \;=\; 1.
$$

Specifically, the problem page asks whether $$f(A) < 1 + o(1)$$ as $$x \to \infty$$ for every primitive set $$A \subset [x, \infty)$$.
</div>

The lower bound for this limit comes from the sets $$\mathbb{N}_k$$. Since $$\mathbb{N}_k \subset [2^k, \infty)$$, we have $$\sup f(A) \ge f(\mathbb{N}_k)$$ for $$x = 2^k$$. Lichtman and Pomerance proved $$f(\mathbb{N}_k) \gg 1$$, and Lichtman later proved $$f(\mathbb{N}_k) \sim 1$$ as $$k \to \infty$$. Hence if the limit in the conjecture exists and is finite, it cannot be smaller than $$1$$. Gorodetsky, Lichtman and Wong (2024) proved the more precise result

$$
f(\mathbb{N}_k) = 1 - (c + o(1))\, k^2 2^{-k}, \qquad c \approx 0.0656.
$$

For the upper bound, Lichtman (2022) proved

$$
\lim_{x \to \infty} \sup_{\substack{A \subset [x, \infty) \\ A \text{ primitive}}} f(A) \;\le\; e^{\gamma} \frac{\pi}{4} \approx 1.399,
$$

by the method of Section 3. The gap between $$1.399$$ and $$1$$ remained until 2026.

---

## 5. The solution of Erdős problem 1196 in 2026

In April 2026, Liam Price gave problem 1196 to GPT-5.4 Pro and received a proof, which was posted in the discussion thread of the problem page on [April 13, 2026](https://erdosproblems.ai/wiki/problems/divisors/E1196/claims/2026_04_13_price) (see [Scientific American, April 24, 2026](https://www.scientificamerican.com/article/amateur-armed-with-chatgpt-vibe-maths-a-60-year-old-problem/)). On [May 1, 2026](https://arxiv.org/abs/2605.00301), Boris Alexeev, Kevin Barreto, Yanyang Li, Jared Duker Lichtman, Liam Price, Jibran Iqbal Shah, Quanyu Tang and Terence Tao released a paper presenting the method and its consequences.

<div class="textbook-theorem" markdown="1">
**Theorem (Alexeev–Barreto–Li–Lichtman–Price–Shah–Tang–Tao, 2026).** If $$A$$ is a primitive set contained in $$[x, \infty)$$ for some $$x \ge 2$$, then

$$
f(A) \;\le\; 1 + O\!\left(\frac{1}{\log x}\right).
$$
</div>

Nat Sothanaphan subsequently determined the secondary term: the supremum of $$f(A)$$ over such sets is at most $$1 + \gamma/\log x + O(1/\log^2 x)$$. By the result of Gorodetsky, Lichtman and Wong in Section 4, the bound $$1$$ is best possible up to a lower-order term.

**Markov chains on the divisibility order.** The new method relies on downward Markov chains on the divisibility order. Each step of the chain replaces $$n$$ by $$n/q$$, where $$q > 1$$ is a divisor of $$n$$, until the absorbing state $$1$$ is reached. A primitive set meets each such chain at most once. Therefore, if an initial mass is distributed over the integers, the total mass passing through the elements of $$A$$ does not exceed the total initial mass.

The chain used in the proof is the **von Mangoldt chain**, with transition probabilities

$$
P(n \searrow n/q) = \frac{\Lambda(q)}{\log n},
$$

where $$\Lambda$$ is the von Mangoldt function: $$\Lambda(q) = \log p$$ if $$q = p^k$$ is a power of a prime $$p$$, and $$\Lambda(q) = 0$$ otherwise. The identity $$\sum_{q \mid n} \Lambda(q) = \log n$$ ensures that these probabilities sum to $$1$$. The deterministic chain that divides $$n$$ by its largest prime factor corresponds to the argument using Mertens' theorem in Section 3; moving to the von Mangoldt chain avoids a loss that arises for $$L$$-primitive sets.

![Downward divisibility chains crossing the threshold x]({{ site.baseurl }}/img/chapter_img/primitive_chains_1196_en.svg)

*Figure 3. Schematic downward divisibility chains. Each chain meets the primitive set $$A$$ at most once, and, moving downward, each chain leaves the interval $$[x, \infty)$$ exactly once.*

**Sketch of the proof.** One may assume $$A \subset [x, X]$$. Assign to each $$n$$ the mass $$\nu_0(n) = 1/(n \log n)$$ and choose the initial mass on $$[x, X]$$ so that the mass passing through each $$n \in [x, X]$$ equals $$\nu_0(n)$$. Then $$f(A)$$ does not exceed the total initial mass, and this total equals the total mass of the transitions from a number $$r \ge x$$ down to a number smaller than $$x$$. These transitions are counted according to $$n = r/q < x$$, and Mertens' theorem gives the estimate $$1/\log x + O(1/\log^2 x)$$ for the sum over $$q$$ for each $$n$$. Summing over $$n < x$$ and using $$\sum_{n < x} 1/n = \log x + O(1)$$ gives the bound $$1 + O(1/\log x)$$.

The same method gives a shorter proof of the primitive set conjecture, proves that $$2$$ is Erdős strong, and settles a revised form of the Banks–Martin conjecture. A version of the proof of problem 1196 has been [formalized in Lean by Math Inc.](https://github.com/math-inc/Erdos1196) (see [landmark formalizations]({{ site.baseurl }}/contents/en/chapter10/10_06_Landmark_Formalizations/)).

---

## References

- A. S. Besicovitch, *On the density of certain sequences of integers*, Math. Ann. 110 (1934): [doi.org/10.1007/BF01448032](https://doi.org/10.1007/BF01448032).
- F. Behrend, *On sequences of numbers not divisible one by another*, J. London Math. Soc. 10 (1935): [doi.org/10.1112/jlms/s1-10.37.42](https://doi.org/10.1112/jlms/s1-10.37.42).
- P. Erdős, *Note on sequences of integers no one of which is divisible by any other*, J. London Math. Soc. 10 (1935): [renyi.hu](https://www.renyi.hu/~p_erdos/1935-04.pdf).
- P. Erdős, A. Sárközy, E. Szemerédi, *On divisibility properties of sequences of integers*, Studia Sci. Math. Hungar. 1 (1966).
- P. Erdős, Z. Zhang, *Upper bound of $$\sum 1/(a_i \log a_i)$$ for primitive sequences*, Proc. Amer. Math. Soc. 117 (1993).
- J. D. Lichtman, *A proof of the Erdős primitive set conjecture*, Forum Math. Pi 11 (2023), e18: [arXiv:2202.02384](https://arxiv.org/abs/2202.02384).
- O. Gorodetsky, J. D. Lichtman, M. D. Wong, *On Erdős sums of almost primes*, C. R. Math. 362 (2024).
- B. Alexeev, K. Barreto, Y. Li, J. D. Lichtman, L. Price, J. I. Shah, Q. Tang, T. Tao, *Primitive sets and von Mangoldt chains: Erdős Problem #1196 and beyond* (2026): [arXiv:2605.00301](https://arxiv.org/abs/2605.00301).
- T. F. Bloom, *Erdős Problem #164*: [erdosproblems.com/164](https://www.erdosproblems.com/164); *Erdős Problem #1196*: [erdosproblems.com/1196](https://www.erdosproblems.com/1196).
- Math Inc., *Lean formalization of Erdős Problem #1196*: [github.com/math-inc/Erdos1196](https://github.com/math-inc/Erdos1196).
- J. Howlett, *Amateur armed with ChatGPT 'vibe maths' a 60-year-old problem*, Scientific American (April 24, 2026): [scientificamerican.com](https://www.scientificamerican.com/article/amateur-armed-with-chatgpt-vibe-maths-a-60-year-old-problem/).

### Related articles

- [10-08: 2026, the Year Mathematics Changed]({{ site.baseurl }}/contents/en/chapter10/10_08_Year_Mathematics_Changed/)
- [Euclid and Cantor: Two Ideas of Proof]({{ site.baseurl }}/contents/en/chapter05/05_02_Euclid_Infinite_Primes/)
- [How predictable are prime numbers?]({{ site.baseurl }}/contents/en/chapter07/07_04_Explore_Prime_Predictability/)
- [Studio: Prime Spirals in Polar Coordinates]({{ site.baseurl }}/contents/en/chapter07/07_14_Explore_Prime_Spirals/)
- [The Twin Prime Conjecture]({{ site.baseurl }}/contents/en/chapter01/01_06_Twin_Prime_Conjecture/)
- [Maynard's Work on Prime Numbers (Fields Medal 2022)]({{ site.baseurl }}/contents/en/chapter02/02_09_Maynard_Primes/)
- [The Riemann Hypothesis]({{ site.baseurl }}/contents/en/chapter01/01_02_Riemann_Hypothesis/)
- [10-06: Landmark Formalizations in Modern Mathematics]({{ site.baseurl }}/contents/en/chapter10/10_06_Landmark_Formalizations/)
