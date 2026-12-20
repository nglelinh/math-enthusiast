---
layout: post
title: "10-01 The Curry–Howard Correspondence: Propositions as Types, Proofs as Programs"
chapter: '10'
order: 2
lang: en
categories:
- chapter10
---

<div class="textbook-objectives" markdown="1">
**Learning Objectives**

- Understand the **Curry–Howard correspondence** (*Propositions as Types, Proofs as Programs*), the bridge uniting mathematical logic and computer science.
- Translate propositional connectives ($$\to$$, $$\land$$, $$\lor$$, $$\neg$$, $$\bot$$, $$\top$$) directly into **Lean 4** type constructors (functions, products, disjoint unions, `False`, and `True`).
- Write valid propositional proofs directly as **functional proof terms** in Lean 4 before invoking tactics.
</div>

## 1. Opening Problem

In software engineering, you write a function taking an `Int` and returning a `String`, with signature `f : Int → String`. In mathematics, you prove an implication "if $$P$$ then $$Q$$," written $$P \to Q$$. On the surface these belong to separate worlds: one executes on a CPU, the other lives on a chalkboard.

Yet in the mid-twentieth century, logicians **Haskell Curry** (1934) and **William Alvin Howard** (1969) uncovered a profound structural identity: those two arrows `→` are not a notational coincidence—they are **the exact same mathematical object**.

**Question:** How can a compiler's *type checker* act as a completely rigorous *mathematical proof verifier*?

## 2. Intuition and Exploration

To prove $$P \to Q$$, you supply a method that transforms *any* proof of $$P$$ into a proof of $$Q$$. That is literally the definition of a **function** from type $$P$$ to type $$Q$$.

Once you adopt this lens, the entire dictionary of propositional logic becomes familiar programming types:

- A **proposition $$P$$** is a **type `P : Prop`**.
- A **proof `h` of $$P$$** is a **value (program) `h : P`** inhabiting that type.
- **Implication $$P \to Q$$** is the **function type `P → Q`**. *Modus Ponens* (from $$P \to Q$$ and $$P$$, deduce $$Q$$) is simply **function application `f x`**.
- **Conjunction $$P \land Q$$** is a **pair type `P ∧ Q`**: proving $$P \land Q$$ means delivering *both* a proof of $$P$$ and a proof of $$Q$$, written `⟨hp, hq⟩`.
- **Disjunction $$P \lor Q$$** is a **tagged union `P ∨ Q`**: you deliver *either* `Or.inl hp` or `Or.inr hq`.
- **Contradiction $$\bot$$ (`False`)** is the **empty type** with no constructors. Negation $$\neg P$$ is defined as `P → False`: a procedure turning any supposed proof of $$P$$ into a contradiction.

Checking whether `proof` genuinely proves `Theorem` therefore reduces to a classic compiler task: checking whether `proof` has type `Theorem`.

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 10.2 (Curry–Howard Correspondence).**
The *Curry–Howard correspondence* is a structural isomorphism between **intuitionistic natural deduction** and the **simply typed lambda calculus**:

| Mathematical Logic | Type Theory / Lean 4 | Proof Meaning |
| :--- | :--- | :--- |
| Proposition $$P$$ | Type `P : Prop` | Specification of the claim |
| Proof of $$P$$ | Term `h : P` | Witness inhabiting `P` |
| $$P \to Q$$ | Function `P → Q` | Transforms a proof of $$P$$ into one of $$Q$$ |
| $$P \land Q$$ | Pair `P ∧ Q` (`And P Q`) | Pair `⟨hp, hq⟩` |
| $$P \lor Q$$ | Sum `P ∨ Q` (`Or P Q`) | `Or.inl hp` or `Or.inr hq` |
| $$\top$$ (Truth) | `True` (unit type) | `True.intro` |
| $$\bot$$ (Falsity) | `False` (empty type) | No constructor |
| $$\neg P$$ | `P → False` | Derives contradiction from $$P$$ |
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 10.1 (Modus Ponens and Transitivity of Implication).**
For all propositions $$P, Q, R$$:
1. Given $$h_1 : P \to Q$$ and $$h_2 : P$$, the application $$h_1(h_2)$$ has type $$Q$$.
2. Given $$f : P \to Q$$ and $$g : Q \to R$$, the composite function $$x \mapsto g(f(x))$$ is a valid proof of $$P \to R$$.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 10.2 (Pure Proof Terms in Lean 4).**
Here are three foundational logical theorems proved directly as lambda terms—with zero tactics:

```lean
-- Transitivity: (P -> Q) -> (Q -> R) -> (P -> R)
theorem imp_trans (P Q R : Prop) : (P → Q) → (Q → R) → P → R :=
  fun hpq hqr hp => hqr (hpq hp)

-- Commutativity of conjunction: P ∧ Q -> Q ∧ P
theorem and_comm_demo (P Q : Prop) : P ∧ Q → Q ∧ P :=
  fun h => ⟨h.right, h.left⟩

-- Contrapositive: (P -> Q) -> (¬Q -> ¬P)
theorem contrapositive (P Q : Prop) : (P → Q) → (¬Q → ¬P) :=
  fun hpq hnq hp => hnq (hpq hp)
```

**Line-by-line check:**
- In `imp_trans`, `fun hpq hqr hp => ...` binds `hpq : P → Q`, `hqr : Q → R`, and `hp : P`. Applying `hpq hp` yields a witness of `Q`, and applying `hqr` produces a witness of `R`.
- In `contrapositive`, unfolding `¬Q` as `Q → False` and `¬P` as `P → False` shows that `hnq (hpq hp)` has type `False` whenever `hp : P`.
</div>

## 5. Applications

The Curry–Howard correspondence powers both verified software and modern formal mathematics:

- **Type-safe programming:** Languages like Rust, Haskell, OCaml, and Lean 4 use algebraic data types (`Option`, `Result`) to eliminate null-pointer and state-machine bugs at compile time.
- **Unified code and proof:** In Lean 4, you can write an executable algorithm (such as Merge Sort) and prove its mathematical correctness inside the **same language**, verified by the same type checker.

## 6. Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Determine the type (proposition) of `fun (hp : P) (_hq : Q) => hp` and identify the logical principle it proves.

<details markdown="1">
<summary>Solution</summary>

It takes `hp : P` and `_hq : Q` and returns `hp : P`, so its type is `P → Q → P`. This is the classical weakening principle: if $$P$$ holds, then $$P$$ still holds under any extra assumption $$Q$$.
</details>

### Tier 2: Conceptual

**Exercise 2.** Why does the empty type `False` represent contradiction under Curry–Howard, and why is *Ex Falso Quodlibet* ($$\bot \to P$$) valid?

<details markdown="1">
<summary>Solution</summary>

A proposition is true precisely when its type is inhabited. Because `False` has no constructors, no closed proof of `False` exists in a consistent system. `False → P` (`False.elim`) is valid because defining a function by pattern-matching on all constructors of `False` requires handling zero cases—making it vacuously complete.
</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Write a pure Lean 4 proof term for commutativity of disjunction `P ∨ Q → Q ∨ P` using `match`.

<details markdown="1">
<summary>Solution</summary>

```lean
theorem or_comm_demo (P Q : Prop) : P ∨ Q → Q ∨ P :=
  fun h => match h with
  | Or.inl hp => Or.inr hp
  | Or.inr hq => Or.inl hq
```
Each branch swaps the left/right injection tags cleanly.
</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Explain why $$P \to \neg\neg P$$ has a one-line constructive proof `fun hp hnp => hnp hp`, whereas double-negation elimination $$\neg\neg P \to P$$ cannot be proved in pure lambda calculus without classical axioms.

<details markdown="1">
<summary>Solution</summary>

Proving $$P \to (P \to \bot) \to \bot$$ only requires applying `hnp` to `hp`. Conversely, from `((P → False) → False)` there is no constructive way to extract an explicit witness of `P` without invoking the Law of Excluded Middle (`Classical.em`) or `Classical.byContradiction`.
</details>

### Tier 5: Exploratory

**Exercise 5.** In functional programming, *currying* states that `(A × B) → C` is isomorphic to `A → (B → C)`. Translate this isomorphism into propositional logic and verify in Lean 4 that $$(P \land Q) \to R$$ and $$P \to (Q \to R)$$ are logically equivalent.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The **Curry–Howard correspondence** identifies **propositions with types** and **proofs with well-typed programs**.
- Propositional connectives ($$\to, \land, \lor, \top, \bot, \neg$$) map cleanly to functions, pairs, disjoint unions, unit, empty types, and functions into `False`.
- Checking a proof in Lean 4 is literally type-checking its underlying proof term in the kernel.
</div>
