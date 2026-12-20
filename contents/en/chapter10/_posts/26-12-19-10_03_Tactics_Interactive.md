---
layout: post
title: "10-03 The Art of Tactics: Interactive Proof Construction in Lean 4"
chapter: '10'
order: 4
lang: en
categories:
- chapter10
---

<div class="textbook-objectives" markdown="1">
**Learning Objectives**

- Understand the **tactic state (Infoview)** in Lean 4 and how interactive proofs work backward from the goal toward the hypotheses.
- Master the core tactic toolkit: `intro`, `exact`, `apply`, `rw`, `constructor`, `rcases`, `have`, and `calc`.
- Combine Mathlib's automation tactics (`simp`, `ring`, `linarith`, `omega`, `nlinarith`) to delegate mechanical algebra while preserving mathematical clarity.
</div>

## 1. Opening Problem

In Lessons 10-01 and 10-02, we wrote direct functional proof terms like `fun hpq hqr hp => hqr (hpq hp)`. That is elegant for two-line logical tautologies, yet writing a giant raw lambda term by hand for a 20-step algebra or inequality proof—such as $$a^2 + b^2 \ge 2ab$$ or a trigonometric identity—would be excruciating.

**Question:** How can a mathematician build a formal proof step by step like playing chess—seeing at every move *what hypotheses are available* and *what goals remain*—while still generating a kernel-checked proof term?

## 2. Intuition and Exploration

Typing `:= by` enters **tactic mode**. Lean's live **Infoview** displays the current **goal state**:

```text
a b c : ℝ
h1 : a ≤ b
h2 : b ≤ c
⊢ a ≤ c
```

Above the turnstile `⊢` sits your **local context** (variables and hypotheses); right after `⊢` sits the **active goal**. Each tactic is a verified move that transforms the goal state—splitting a goal into subgoals, rewriting expressions, or closing the goal completely.

Once no goals remain (`No goals`), Lean 4 automatically compiles the tactic script into a complete **proof term** and submits it to the **trusted kernel** for full verification.

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">
**Definition 10.4 (Tactic).**
In Lean 4, a *tactic* is a metaprogram operating on a list of open proof goals (metavariables), progressively reducing them until none remain and synthesizing a valid proof term for the kernel.
</div>

<div class="textbook-statement" markdown="1">
**Essential Lean 4 & Mathlib Tactic Reference:**

| Category | Tactic | Core Role |
| :--- | :--- | :--- |
| Logic | `intro x h` | Moves a $$\forall$$-bound variable or $$\to$$ hypothesis into the context |
| | `exact h` | Closes the goal immediately with an exact witness `h` |
| | `apply thm` | Applies `A → B` when the goal is `B`, reducing the goal to `A` |
| Structure | `constructor` / `rcases` | Splits $$\land, \leftrightarrow$$ goals or destructs $$\land, \lor, \exists$$ hypotheses |
| | `have h : P := ...` | Introduces an intermediate lemma inside a proof |
| Rewriting | `rw [h]` / `rw [← h]` | Rewrites along an equality left-to-right (or right-to-left via `←`) |
| | `calc` | Writes readable multi-step equality/inequality chains |
| Automation | `ring` | Proves arbitrary commutative-ring identities automatically |
| | `linarith` / `nlinarith` | Proves linear (or quadratic) arithmetic inequalities |
| | `omega` | Decision procedure for linear arithmetic on `Nat` and `Int` |
| | `simp` | Simplifies goals using Mathlib's curated `@[simp]` lemma library |
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
**Example 10.4 (Proving $$2ab \le a^2 + b^2$$ with `calc` and `linarith`).**
For all real numbers $$a, b \in \mathbb{R}$$, we prove $$2ab \le a^2 + b^2$$:

```lean
import Mathlib.Tactic

theorem two_mul_le_add_sq (a b : ℝ) : 2 * a * b ≤ a ^ 2 + b ^ 2 := by
  have h : 0 ≤ (a - b) ^ 2 := sq_nonneg (a - b)
  linarith

-- Explicit textbook-style calculation using calc:
theorem two_mul_le_add_sq_calc (a b : ℝ) : 2 * a * b ≤ a ^ 2 + b ^ 2 := by
  have h : 0 ≤ (a - b) ^ 2 := sq_nonneg (a - b)
  calc
    2 * a * b = a ^ 2 + b ^ 2 - (a - b) ^ 2 := by ring
    _ ≤ a ^ 2 + b ^ 2 - 0 := by linarith
    _ = a ^ 2 + b ^ 2 := by ring
```

**Analysis:**
- The `calc` block reads like a textbook derivation, yet every `=` and `≤` is machine-checked on the spot.
- Mistyping `+ (a - b) ^ 2` instead of `- (a - b) ^ 2` immediately triggers a red error on `by ring`, catching sign errors the instant they are typed.
</div>

## 5. Applications

- **Real-time proof feedback:** The Infoview turns proving into an interactive dialogue—catching missing non-zero hypotheses, domain errors, or sign slips immediately.
- **Automating algebraic drudgery:** Tactics like `ring`, `field_simp`, `linarith`, and `positivity` eliminate 70–80% of repetitive algebraic manipulation, freeing mathematicians to focus on conceptual structure.

## 6. Exercises and Extensions

### Tier 1: Computational

**Exercise 1.** Given `a b : ℝ, h1 : a + b = 10, h2 : a - b = 4 ⊢ a = 7`, which single Mathlib tactic closes the goal in one line?

<details markdown="1">
<summary>Solution</summary>

`linarith` closes the goal immediately because `a = 7` is a linear consequence of `h1` and `h2` (`(h1 + h2) / 2`).
</details>

### Tier 2: Conceptual

**Exercise 2.** Contrast `exact h` and `apply h`. When should you choose `apply h` over `exact h`?

<details markdown="1">
<summary>Solution</summary>

`exact h` requires `h` to match the goal type identically and closes it outright. `apply h` is used when `h` has implication type `A₁ → ... → B` whose conclusion `B` matches the goal, spawning new subgoals `A₁, ...`.
</details>

### Tier 3: Analytical & Proofs

**Exercise 3.** Write a Lean 4 tactic proof showing that for all $$a, b, c \in \mathbb{R}$$, $$ab + bc + ca \le a^2 + b^2 + c^2$$.

<details markdown="1">
<summary>Solution</summary>

```lean
theorem sum_pair_le_sum_sq (a b c : ℝ) :
    a * b + b * c + c * a ≤ a ^ 2 + b ^ 2 + c ^ 2 := by
  have h1 : 0 ≤ (a - b) ^ 2 := sq_nonneg (a - b)
  have h2 : 0 ≤ (b - c) ^ 2 := sq_nonneg (b - c)
  have h3 : 0 ≤ (c - a) ^ 2 := sq_nonneg (c - a)
  linarith
```
Since $$2(a^2 + b^2 + c^2 - ab - bc - ca) = (a-b)^2 + (b-c)^2 + (c-a)^2 \ge 0$$, `linarith` (or `nlinarith`) closes the goal immediately.
</details>

### Tier 4: Comparative & Critical Thinking

**Exercise 4.** Compare writing an explicit `calc` chain with invoking a single heavy automation tactic like `nlinarith` or `aesop`. When is each style preferable?

<details markdown="1">
<summary>Solution</summary>

`calc` chains maximize readability, maintainability, and pedagogical value for key conceptual steps. Automation tactics shine for closing routine auxiliary lemmas quickly—provided they remain fast and do not obscure the main mathematical idea.
</details>

### Tier 5: Exploratory

**Exercise 5.** Lean 4 is its own metaprogramming language: users can write custom domain-specific tactics directly in Lean 4. Pick a recurring class of algebra or combinatorics problems and sketch the algorithm for a custom tactic that would automate it.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Tactic mode (`:= by`) and the live **Infoview** let mathematicians construct proofs interactively while tracking hypotheses and open goals `⊢`.
- Combining structural tactics (`intro`, `apply`, `exact`, `rw`, `rcases`, `have`, `calc`) with automation (`ring`, `linarith`, `omega`, `simp`) yields proofs that are both human-readable and 100% kernel-verified.
</div>
