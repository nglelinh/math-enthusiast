---
layout: post
title: "10-06: Landmark Formalizations in Modern Mathematics"
chapter: '10'
order: 7
lang: en
categories: [chapter10]
---
## 1. Motivation: Can Lean Handle Frontier Research Mathematics?

For decades, many pure mathematicians were skeptical of formal verification. A common view held that proof assistants could handle textbook theorems or computation-heavy combinatorial checks, but would buckle under the towering layers of abstraction found in modern algebraic geometry, functional analysis, and number theory.

In the 2020s, the Lean community overturned that skepticism through a sequence of landmark formalizations — not merely digitizing classic theorems, but **verifying freshly announced research results** and collaborating directly with Fields Medalists in real time.

---

## 2. Historical Precursors: The Four Color Theorem and the Kepler Conjecture

Before Lean existed, two monumental projects paved the way for computer-verified mathematics:

- **The Four Color Theorem (2005 — Coq):** Georges Gonthier and collaborators formalized the entire proof (following Appel–Haken and Robertson–Sanders–Seymour–Thomas) in Coq, settling a 30-year debate over whether the computer code checking hundreds of reducible graph configurations might contain subtle bugs.
- **The Kepler Conjecture (Flyspeck Project, 2014 — HOL Light & Isabelle):** Thomas Hales led an international decade-long effort to formally verify his proof of optimal sphere packing in $$\mathbb{R}^3$$, after referees at *Annals of Mathematics* famously reported they were only "99% certain" about the hundreds of pages of text and gigabytes of computer calculations.

Both milestones proved that proof assistants could verify computation-heavy proofs. The remaining question was whether they could handle **concept-heavy, deeply abstract modern mathematics**.

---

## 3. The Liquid Tensor Experiment (2020–2022)

In December 2020, **Peter Scholze** (2018 Fields Medalist) issued a public challenge on Kevin Buzzard's *Xena* blog. Together with Dustin Clausen, Scholze had developed *Condensed Mathematics* to unify algebra and topology, but one foundational result — the **Main Theorem on Liquid Vector Spaces** — relied on a delicate, highly technical argument that even Scholze worried might hide a subtle flaw.

Scholze challenged the Lean community to formalize the theorem. Led by Johan Commelin, the **Liquid Tensor Experiment (LTE)** mobilized mathematicians worldwide:
- Within **6 months** (June 2021), the most critical half of the theorem was completely verified in Lean.
- By **July 2022**, the entire theorem compiled with zero `sorry`s.
- Most remarkably, during the formalization process, contributors **discovered a cleaner, simpler proof** than the original Clausen–Scholze manuscript.

Writing in *Nature* afterward, Scholze concluded that proof assistants had reached the maturity required to verify frontier mathematical research.

---

## 4. The PFR Conjecture and Collaborative Blueprints (2023)

In November 2023, **Timothy Gowers, Ben Green, Freddie Manners, and Terence Tao** posted a breakthrough proof of the **Polynomial Freiman–Ruzsa (PFR) Conjecture** over characteristic 2 — a major open problem in additive combinatorics:

> If $$A \subset \mathbb{F}_2^n$$ satisfies $$\lvert A + A \rvert \le K \lvert A \rvert$$, then $$A$$ can be covered by at most $$2 K^{12}$$ cosets of a subgroup $$H \le \mathbb{F}_2^n$$ with $$\lvert H \rvert \le \lvert A \rvert$$.

Immediately upon posting the paper to arXiv, **Terence Tao** (2006 Fields Medalist) launched a Lean 4 formalization powered by **Lean Blueprint** (created by Patrick Massot):

1. **Drafting the Blueprint:** The proof is decomposed into a dependency graph of dozens of LaTeX lemmas, each linked directly to a corresponding `lemma` declaration in Lean 4.
2. **Massive Parallelization:** Dozens of contributors worldwide claim independent "leaf" nodes on the dependency graph and prove them concurrently — without needing to understand the entire paper.
3. **Trustless Integration:** Because Lean 4's kernel checks every proof term, Tao did not have to manually audit every contributor's proof code; if Lean accepted a lemma without `sorry`, it was logically airtight.

The result stunned the mathematical world: **in just three weeks**, the entire PFR proof was completely formalized in Lean 4 — and the process even caught and tightened a few minor constant discrepancies in the original preprint.

---

## 5. Sphere Eversion and Fermat's Last Theorem (FLT)

Two other flagship projects demonstrate the breadth of modern formalization in Lean:

### 5.1. Sphere Eversion (2022)
Smale's theorem (1958) states that a sphere $$S^2$$ in $$\mathbb{R}^3$$ can be smoothly turned inside out (allowing self-intersections, but forbidding creases or punctures). Patrick Massot, Oliver Nash, and Floris van Doorn formalized Gromov's **$$h$$-principle** — a pillar of modern differential topology — and derived Sphere Eversion as a corollary in Lean.

### 5.2. Fermat's Last Theorem Project (2024–ongoing)
In 2024, **Kevin Buzzard** (Imperial College London) received major funding to lead a multi-year effort to formalize a complete proof of **Fermat's Last Theorem** in Lean 4:

$$\forall n \ge 3, \quad \nexists\, a, b, c \in \mathbb{Z}_{>0} \text{ such that } a^n + b^n = c^n$$

The goal is not to doubt Wiles and Taylor's landmark result, but to **build 20th- and 21st-century number theory infrastructure in Mathlib**: modular forms, Galois representations, schemes in algebraic geometry, and modularity lifting theorems. Once built, this infrastructure becomes a permanent springboard for future research.

---

## 6. Summary of Landmark Formalizations

| Project | Year | System | Core Field | Historical Significance |
| :--- | :--- | :--- | :--- | :--- |
| Four Color Theorem | 2005 | Coq | Graph Theory | Eliminated doubts over combinatorial check code |
| Kepler Conjecture | 2014 | HOL Light / Isabelle | Discrete Geometry | 100% verification of a computation-heavy proof |
| Liquid Tensor Experiment | 2022 | Lean 3 | Condensed Math / Homological Algebra | Conquered abstract frontier research math |
| Sphere Eversion | 2022 | Lean 3 | Differential Topology ($$h$$-principle) | Brought modern differential geometry into Lean |
| PFR Conjecture | 2023 | Lean 4 | Additive Combinatorics / Entropy | Crowd-sourced formalization in 3 weeks |
| Fermat's Last Theorem | 2024– | Lean 4 | Algebraic Number Theory | Building 21st-century number theory infrastructure |

---

## 7. A New Paradigm: Verified Collaborative Mathematics

These milestones signal a structural shift in how mathematics can be produced. Traditionally, research papers rarely had more than three to five co-authors because cross-checking long arguments across a large team was prohibitively expensive. With Lean 4 and Blueprints:
- A deep theorem can be factored into a dependency graph of hundreds of modular lemmas.
- Contributors across time zones and career stages — from undergraduates to Fields Medalists — can collaborate simultaneously on GitHub.
- Lean's kernel acts as an impartial referee, guaranteeing that every piece fits together with mathematical certainty.

---

## 8. Five-Tier Exercise Set

### Tier 1 — Recognition and Context
1. What is the fundamental difference between the style of mathematics formalized in the Four Color Theorem / Kepler Conjecture and that of the Liquid Tensor Experiment?
2. In Terence Tao's PFR formalization, what role did **Lean Blueprint** play in enabling completion within three weeks?

### Tier 2 — Analyzing Collaborative Verification
3. Explain why a Lean project lead does not need to manually read every line of a contributor's proof body, yet **must** carefully audit the **theorem statements** and **definitions**.
4. If a contributor accidentally defines "prime number" as any integer greater than $$1$$, will Lean's kernel reject the file? What does this reveal about the boundary of formal verification?

### Tier 3 — Designing a Mini-Blueprint
5. Design a small "Blueprint" consisting of 4–5 interdependent lemmas (with a dependency arrow diagram $$A \to B$$) to prove either **the infinitude of primes** or **the irrationality of $$\sqrt{2}$$**. Indicate which lemmas could be assigned to two contributors working in parallel.

### Tier 4 — Practicing the Blueprint Workflow in Lean 4
6. A standard Blueprint technique in Lean 4 is using `sorry` as a placeholder for unfinished lemmas so the main theorem can be assembled top-down first. Write a Lean 4 skeleton with two helper lemmas (`helper1`, `helper2` initially using `sorry`) and a `main_thm` combining them to prove: *"For every integer $$n$$, $$n^2 + n$$ is even."* Then replace both `sorry` placeholders with complete proofs.

### Tier 5 — Critical Thinking and Perspective
7. Reflecting on the Liquid Tensor Experiment, Peter Scholze noted that the greatest benefit was not merely a binary "verified" stamp, but the deeper conceptual clarity gained during formalization. Explain what mechanisms in formal proof writing often lead mathematicians to discover simpler arguments.
8. Compare the goal of the modern **Fermat's Last Theorem** formalization project with a literal line-by-line translation of Andrew Wiles's 1995 paper. Why did Kevin Buzzard's team choose more modern frameworks (such as later developments by Taylor, Wiles, and Kisin) rather than reproducing the 1995 route verbatim?

## References

- J. Avigad, L. de Moura, S. Kong, S. Ullrich, [*Theorem Proving in Lean 4*](https://lean-lang.org/theorem_proving_in_lean4/).
- J. Avigad, P. Massot, [*Mathematics in Lean*](https://leanprover-community.github.io/mathematics_in_lean/).
- Lean Community, [*Mathlib4 Documentation*](https://leanprover-community.github.io/mathlib4_docs/) and [Lean 4 homepage](https://lean-lang.org/).
