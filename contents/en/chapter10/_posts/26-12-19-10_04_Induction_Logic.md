---
layout: post
title: "10-04 Structural Induction, Classical vs. Constructive Logic & Number Theory Proofs"
chapter: '10'
order: 5
lang: en
categories:
- chapter10
---

<div class="textbook-objectives" markdown="1">
**Learning Objectives**

- Understand how **inductive types** in Lean 4 simultaneously define data (`Nat`, `List`, binary trees) and automatically generate their **structural induction** principles.
- Master the `induction` tactic for proving summation formulas, arithmetic properties, and classic number theory results.
- Distinguish clearly between **constructive proofs** and **classical proofs by contradiction** (`by_contra`, `Classical.em`) in Lean 4.
</div>

## 1. Opening Problem

Every student learns mathematical induction on $$\mathbb{N}$$: check the base case $$n = 0$$, assume the claim for $$n$$, and prove it for $$n + 1$$. In traditional textbooks, induction is posited as a separate axiom.

In Lean 4, the natural numbers `Nat` are defined in just **two lines** in the spirit of Peano: either `zero` or `succ n`. The remarkable payoff is that the moment you declare any inductive type, Lean 4 **automatically synthesizes its induction principle**—not just for `Nat`, but for lists, binary trees, syntax trees, and algebraic expressions alike.

**Question:** How does structural induction operate inside Lean 4, and how do we combine constructive induction with classical contradiction to verify classic number theory theorems?

## 2. Intuition and Exploration

Here is the core definition of natural numbers in Lean 4:

```lean
inductive MyNat where
  | zero : MyNat
  | succ : MyNat → MyNat
```

Every natural number is built finitely from `zero` by repeated applications of `succ`. Therefore, if a property $$P$$ satisfies `P zero` and `∀ n, P n → P (succ n)`, chaining the step $$k$$ times automatically yields `P k`.

Similarly, for a list `List α` (either empty `[]` or `x :: xs`), `induction l` splits the goal into the base case `[]` and the inductive step `x :: xs` with the induction hypothesis for the tail `xs`.

Lean 4 also seamlessly supports both logical paradigms:
- **Constructive proofs:** Proving $$\exists x, P(x)$$ by explicitly constructing the witness $$x$$.
- **Classical proofs:** Using `by_contra h` (powered by `Classical.em`) whenever proof by contradiction—such as the irrationality of $$\sqrt{2}$$—is most natural.

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 10.5 (Structural Induction Principle).**
For every inductive type $$T$$ with constructors $$c_1, \dots, c_k$$, Lean 4 automatically generates a recursor `T.rec`: to prove $$\forall x : T, P(x)$$, it suffices to show $$P$$ is preserved by each constructor $$c_i$$ assuming $$P$$ holds on all recursive arguments of type $$T$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 10.2 (Gauss's Sum & Infinitude of Primes).**
1. For every $$n \in \mathbb{N}$$:
$$2 \sum_{k=0}^{n} k = n(n + 1).$$
2. *(Euclid)* For every $$n \in \mathbb{N}$$, there exists a prime $$p \ge n$$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 10.5 (Proving Gauss's Formula by `induction` in Lean 4).**
Define $$S(n) = 0 + 1 + \dots + n$$ structurally and prove $$2 S(n) = n(n + 1)$$:

```lean
import Mathlib.Tactic

def sumTo : Nat → Nat
  | 0 => 0
  | n + 1 => sumTo n + (n + 1)

theorem two_mul_sumTo (n : Nat) : 2 * sumTo n = n * (n + 1) := by
  induction n with
  | zero =>
    rfl
  | succ k ih =>
    simp [sumTo]
    linarith
```

**Step-by-step analysis:**
- In the `zero` branch, both sides reduce to `0`, closed immediately by `rfl`.
- In the `succ k ih` branch, `ih : 2 * sumTo k = k * (k + 1)` is in context; `simp [sumTo]` unfolds `sumTo (k + 1)` and `linarith` closes the linear combination $$k(k + 1) + 2(k + 1) = (k + 1)(k + 2)$$.
</div>

<div class="textbook-example" markdown="1">
**Example 10.6 (Classical Contradiction: If $$n^2$$ is Even, Then $$n$$ is Even).**

```lean
import Mathlib.Tactic

theorem even_of_sq_even (n : ℤ) (h : Even (n ^ 2)) : Even n := by
  by_contra hodd
  rw [Int.not_even_iff_odd] at hodd
  rcases hodd with ⟨k, rfl⟩
  rcases h with ⟨m, hm⟩
  omega
```

`by_contra hodd` assumes $$n$$ is odd (`n = 2 * k + 1`), reducing the goal to a parity contradiction $$(2k + 1)^2 = 2m$$ that `omega` closes instantly.
</div>

## 5. Applications

- **Verified recursive algorithms:** Structural induction proves both termination and mathematical correctness of Euclid's `gcd`, Merge Sort, and compiler parsers.
- **Formal number theory:** All of elementary number theory in Mathlib—the Fundamental Theorem of Arithmetic, Fermat's Little Theorem, and quadratic reciprocity—grows cleanly from inductive `Nat`.

## 6. Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Using `sumTo` from Example 10.5, trace `sumTo 4` step by step and verify $$2 \cdot \text{sumTo}(4) = 4 \cdot 5$$.

<details markdown="1">
<summary>Solution</summary>

`sumTo 4 = sumTo 3 + 4 = sumTo 2 + 3 + 4 = sumTo 1 + 2 + 3 + 4 = 0 + 1 + 2 + 3 + 4 = 10`, and $$2 \cdot 10 = 20 = 4 \cdot 5$$.
</details>

### Tier 2: Conceptual

**Exercise 2.** Why did Example 10.5 state `2 * sumTo n = n * (n + 1)` instead of `sumTo n = n * (n + 1) / 2` over `Nat`?

<details markdown="1">
<summary>Solution</summary>

Division `/` on `Nat` is truncated integer division, which complicates algebraic rewriting. Multiplying through by `2` keeps the entire identity in pure addition and multiplication, allowing `linarith` and `ring` to close it effortlessly.
</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Define `sumOdd : Nat → Nat` for the sum of the first $$n$$ odd numbers ($$1 + 3 + \dots + (2n - 1)$$) and prove `sumOdd n = n * n` in Lean 4 using `induction`.

<details markdown="1">
<summary>Solution</summary>

```lean
def sumOdd : Nat → Nat
  | 0 => 0
  | n + 1 => sumOdd n + (2 * n + 1)

theorem sumOdd_eq_sq (n : Nat) : sumOdd n = n * n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp [sumOdd, ih]
    ring
```
</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** In Euclid's proof of infinitely many primes, one sets $$N = n! + 1$$ and takes the least prime factor $$p$$ of $$N$$. Is this argument fundamentally *constructive* (yielding an algorithm to find $$p > n$$) or inherently classical?

<details markdown="1">
<summary>Solution</summary>

Although often framed as a proof by contradiction in schoolbooks, it is genuinely **constructive**: `p = Nat.minFac (n! + 1)` is explicitly computable for every $$n$$, and $$p > n$$ follows directly without invoking the Axiom of Choice.
</details>

### Tier 5: Exploratory

**Exercise 5.** Define an inductive binary tree type `inductive BinTree (α : Type)` with constructors `leaf` and `node`, write a `mirror` function, and state and prove `mirror (mirror t) = t` by structural induction in Lean 4.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Every inductive type in Lean 4 (`Nat`, `List`, trees) automatically generates its own **structural induction** principle via `induction`.
- Lean 4 supports both **constructive** proofs (extracting explicit witnesses and algorithms) and **classical** proofs (`by_contra`, `Classical.em`), bridging computer science and mainstream mathematics.
</div>
