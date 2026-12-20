---
layout: post
title: "10-02 Dependent Type Theory & the Lean 4 Trusted Kernel"
chapter: '10'
order: 3
lang: en
categories:
- chapter10
---

<div class="textbook-objectives" markdown="1">
**Learning Objectives**

- Understand why simply typed logic cannot express full mathematics, and how **Dependent Type Theory** extends Curry–Howard to quantifiers $$\forall$$ ($$\Pi$$-types) and $$\exists$$ ($$\Sigma$$-types).
- Understand the universe hierarchy (`Prop`, `Type 0`, `Type 1`, ...) that prevents Russell-style paradoxes, along with **proof irrelevance** in `Prop`.
- Know the architecture of Lean 4's **Trusted Kernel** and the exact three standard axioms (`propext`, `Quot.sound`, `Classical.choice`) underpinning all of Mathlib.
</div>

## 1. Opening Problem

With the Curry–Howard correspondence from Lesson 10-01, we can encode $$P \to Q$$ and $$P \land Q$$. Real mathematics, however, is built on quantifiers such as *"every prime $$p > 2$$ is odd"* ($$\forall p \in \mathbb{N},\; \text{Prime}(p) \land p > 2 \to \text{Odd}(p)$$) or *"there exist infinitely many primes"* ($$\forall n, \exists p > n, \text{Prime}(p)$$).

In ordinary typed languages (like Java or C), a function's return type **cannot depend on the value** of its input. How can we express a predicate $$P(n)$$ whose very **type** changes with each value of $$n$$?

**Question:** How must a type system be upgraded so it can express quantifiers, equality, algebra, and analysis—while keeping its verification kernel small and paradox-free?

## 2. Intuition and Exploration

The answer is **Dependent Type Theory**—specifically the **Calculus of Inductive Constructions (CIC)** at the heart of Lean 4:

- **Dependent function ($$\Pi$$-type) for $$\forall$$:** A proof of $$\forall x : A,\; P(x)$$ is a function taking any `x : A` and returning a proof of type `P x`—notice that the **output type `P x` depends directly on the input value `x`**. When `P` does not depend on `x`, a $$\Pi$$-type reduces to an ordinary function `A → P`.
- **Dependent pair ($$\Sigma$$-type) for $$\exists$$:** A proof of $$\exists x : A,\; P(x)$$ is a pair `⟨a, h⟩` consisting of a **concrete witness `a : A`** together with a **proof `h : P a`** that `a` satisfies $$P$$.
- **Dependent types for data:** Beyond logic, dependent types allow types like `Vector α n` (arrays of exact length $$n$$), giving concatenation the exact signature `append : Vector α m → Vector α n → Vector α (m + n)` and ruling out out-of-bounds errors at compile time.

To prevent Russell's paradox (in type theory, `Type : Type` leads to Girard's paradox, making every proposition provable), Lean 4 stratifies types into a **universe hierarchy**:

$$\texttt{Prop} : \texttt{Type 0} : \texttt{Type 1} : \texttt{Type 2} : \cdots$$

The lowest universe `Prop` (`Sort 0`) is reserved for mathematical propositions and satisfies **proof irrelevance**: if `h1 h2 : P` are any two proofs of the same `P : Prop`, then `h1 = h2` definitionally—only the *truth* of $$P$$ matters, not which proof was used.

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 10.3 (Dependent $$\Pi$$-Types and $$\Sigma$$-Types in Lean 4).**
Given a type $$A$$ and a type family $$B : A \to \texttt{Sort } u$$:
1. **Dependent Function Type ($$\Pi$$-type):** `(x : A) → B x` (written `∀ x : A, B x` when `B x : Prop`) is the type of functions sending each `x : A` to a term of type `B x`.
2. **Dependent Pair Type ($$\Sigma$$-type):** `Σ x : A, B x` (written `∃ x : A, B x` when `B x : Prop`) is the type of pairs `⟨a, b⟩` with `a : A` and `b : B a`.
</div>

<div class="textbook-statement" markdown="1">
**The Only Three Standard Axioms of Lean 4:**
Beyond the core rules of CIC, all of **Mathlib** relies on just **three standard axioms**:
1. **`propext` (Propositional Extensionality):** If $$P \leftrightarrow Q$$, then $$P = Q$$.
2. **`Quot.sound` (Quotient Soundness):** Enables quotient types $$A / \!\sim$$ (constructing $$\mathbb{Z}$$, $$\mathbb{Q}$$, $$\mathbb{R}$$, and quotient groups $$G/N$$).
3. **`Classical.choice` (Axiom of Choice):** Equivalent to the Axiom of Choice in ZFC and implies the Law of Excluded Middle (`Classical.em : ∀ P, P ∨ ¬P`).

You can audit the exact axioms used by any Lean 4 theorem instantly via `#print axioms my_theorem`.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 10.3 (Proving $$\forall$$ and $$\exists$$ and Auditing Axioms in Lean 4).**
Prove *"for every natural number $$n$$, there exists $$m > n$$"* and inspect its axiom footprint:

```lean
theorem exists_gt_nat : ∀ n : Nat, ∃ m : Nat, m > n :=
  fun n => ⟨n + 1, Nat.lt_succ_self n⟩

#print axioms exists_gt_nat
-- Output: 'exists_gt_nat' does not depend on any axioms
```

**Analysis:**
- `fun n => ...` introduces the universally quantified variable `n : Nat`.
- `⟨n + 1, Nat.lt_succ_self n⟩` supplies the concrete witness `m = n + 1` paired with the built-in proof that `n < n + 1`.
- `#print axioms` confirms the proof is purely constructive, uses none of the three classical axioms, and contains no `sorryAx`.
</div>

## 5. Applications

- **Instant proof auditing:** With a single `#print axioms` command, any mathematician can verify in seconds that a 50,000-line Lean proof hides no `sorry` and relies only on standard foundations.
- **Correct-by-construction software:** Dependent types enforce mathematical invariants directly in data structures—such as dimension-checked matrix multiplication (`Matrix m n` × `Matrix n k`) and height-balanced trees.

## 6. Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Write a direct proof term in Lean 4 (without tactics) for `∃ n : Nat, n * n = 49`.

<details markdown="1">
<summary>Solution</summary>

```lean
theorem exists_sq_49 : ∃ n : Nat, n * n = 49 :=
  ⟨7, rfl⟩
```
The kernel reduces `7 * 7` to `49` by computation, so `rfl` closes `49 = 49`.
</details>

### Tier 2: Conceptual

**Exercise 2.** Why is `Type : Type` inconsistent in type theory, and how does the universe hierarchy `Type 0 : Type 1 : Type 2 : ...` fix it?

<details markdown="1">
<summary>Solution</summary>

By **Girard's paradox** (the type-theoretic analogue of Russell's paradox), `Type : Type` allows constructing an inhabitant of `False`, collapsing logical consistency. Stratifying types into cumulative levels ensures no universe contains itself: every `Type u` lives strictly inside `Type (u + 1)`.
</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Prove directly via a Lean 4 proof term that if $$(\exists x : A, P(x))$$ and $$(\forall x : A, P(x) \to Q)$$ (where $$Q$$ does not depend on $$x$$), then $$Q$$ holds.

<details markdown="1">
<summary>Solution</summary>

```lean
theorem exists_elim_demo {A : Type} {P : A → Prop} {Q : Prop}
    (hex : ∃ x : A, P x) (h : ∀ x : A, P x → Q) : Q :=
  let ⟨x, hx⟩ := hex
  h x hx
```
Destructuring `hex` yields a witness `x : A` and proof `hx : P x`; applying `h x hx` produces `Q`.
</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare traditional **ZFC Set Theory** with Lean 4's **Dependent Type Theory**. Why is a nonsensical question like *"is $$2 \in \pi$$?"* syntactically valid in ZFC yet rejected immediately as a type error in Lean 4?

<details markdown="1">
<summary>Solution</summary>

In ZFC, every mathematical object (numbers, pairs, functions) is encoded as a set, so $$2 \in \pi$$ is a well-formed formula even though it is mathematically meaningless. In Lean 4, every object carries an explicit type (`2 : ℕ`, `π : ℝ`, `S : Set ℝ`), and membership `∈` requires an element of type `α` and a set of type `Set α`. Category mistakes are caught instantly before any proof begins.
</details>

### Tier 5: Exploratory

**Exercise 5.** Look up independent external kernel checkers for Lean 4 such as `lean4checker` or `nanoda_lib`. Why does the formalization community build independent checkers in Rust or C++ to re-verify compiled Lean proofs?

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Dependent Type Theory** generalizes Curry–Howard to full mathematics: $$\forall$$ is a dependent function ($$\Pi$$-type) and $$\exists$$ is a dependent pair ($$\Sigma$$-type).
- The universe hierarchy `Prop : Type 0 : Type 1 : ...` prevents self-referential paradoxes, while `Prop` enforces proof irrelevance.
- All of Mathlib rests on Lean 4's compact trusted kernel plus just **three standard axioms** (`propext`, `Quot.sound`, `Classical.choice`), auditable anytime via `#print axioms`.
</div>
