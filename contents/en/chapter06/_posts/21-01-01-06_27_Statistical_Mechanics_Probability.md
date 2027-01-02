---
layout: post
title: "Statistical Mechanics and Probability"
chapter: '06'
order: 27
lang: en
categories:
- chapter06
---

On a finite lattice $$\Lambda \subset \mathbb{Z}^d$$, assign each vertex $$i$$ a spin $$\sigma_i \in \{-1, +1\}$$ with energy $$H(\sigma) = -\sum_{i\sim j}\sigma_i\sigma_j$$ and partition function $$Z(\beta) = \sum_{\sigma} e^{-\beta H(\sigma)}$$. For finite $$\lvert\Lambda\rvert$$, $$\frac{1}{\lvert\Lambda\rvert}\ln Z(\beta)$$ is analytic in inverse temperature $$\beta$$; in the thermodynamic limit $$\lvert\Lambda\rvert \to \infty$$ for $$d \ge 2$$, non-analyticity emerges at a critical $$\beta_c$$—the mathematical signature of a **phase transition**.

## 1. Micro to macro in one formula

For a finite system with configurations $$s$$ and energy $$E(s)$$,

$$
Z(\beta)=\sum_s e^{-\beta E(s)},\qquad
\langle O\rangle = \frac{1}{Z}\sum_s O(s)\,e^{-\beta E(s)}.
$$

Free energy $$F=-\beta^{-1}\log Z$$ generates all of equilibrium thermodynamics: differentiating $$\log Z$$ with respect to $$\beta$$ gives $$\langle E\rangle = -\partial_\beta \log Z$$ and $$\operatorname{Var}(E) = \partial_\beta^2 \log Z$$ (proportional to heat capacity.). Probabilities $$p(s)\propto e^{-\beta E(s)}$$ are the **Boltzmann–Gibbs** weights.

### Explanation: Solving the 2-Spin Ising Model Completely by Hand

To see how $$Z(\beta)$$ generates every macroscopic observable, solve a tiny 2-spin magnet $$\sigma_1, \sigma_2 \in \{+1, -1\}$$ with ferromagnetic energy $$E(\sigma_1, \sigma_2) = -J\sigma_1\sigma_2$$ ($$J > 0$$):

1. **List all four configurations and their Boltzmann weights:**
   - Aligned states $$(+1, +1)$$ and $$(-1, -1)$$: energy $$E = -J$$, weight $$e^{+\beta J}$$ each.
   - Anti-aligned states $$(+1, -1)$$ and $$(-1, +1)$$: energy $$E = +J$$, weight $$e^{-\beta J}$$ each.
2. **Sum to obtain the partition function $$Z(\beta)$$:**
   $$
   Z(\beta) = 2e^{\beta J} + 2e^{-\beta J} = 4\cosh(\beta J).
   $$
3. **Read off average energy and spin correlation by differentiating $$\log Z$$:**
   $$
   \langle E \rangle = -\frac{\partial}{\partial\beta}\log\bigl(4\cosh(\beta J)\bigr) = -J\tanh(\beta J),
   $$
   and since $$E = -J\sigma_1\sigma_2$$, the **two-spin correlation** is immediately
   $$
   \langle \sigma_1\sigma_2 \rangle = \frac{2e^{\beta J} - 2e^{-\beta J}}{4\cosh(\beta J)} = \tanh(\beta J).
   $$
4. **Test two concrete temperatures:**
   - **High temperature ($$\beta J = 0.1$$):** $$\langle \sigma_1\sigma_2 \rangle = \tanh(0.1) \approx 0.10$$—the two spins barely notice each other.
   - **Low temperature ($$\beta J = 3$$):** $$\langle \sigma_1\sigma_2 \rangle = \tanh(3) \approx 0.995$$—over $$99.7\%$$ probability that both spins lock together.
   - Yet notice that $$\tanh(\beta J)$$ is infinitely smooth everywhere—showing visually why only the $$N \to \infty$$ limit can create a sharp phase transition.

**Core mechanism.** Equilibrium macroscopic observables are **expectations under an energy-biased probability measure**, not single trajectories.

---

## 2. Thermodynamic limit and phases

Interesting singularities (first-order jumps, critical points) typically appear only after $$N\to\infty$$. Finite systems have smooth $$Z$$; non-analytic free energy density is a limit phenomenon—hence mathematical care with existence and non-uniqueness of infinite-volume Gibbs measures (Dobrushin–Lanford–Ruelle equations).

**Ising model.** Spins $$\pm 1$$ on a lattice $$\mathbb{Z}^d$$ with neighbor coupling $$E(\sigma) = -J\sum_{i\sim j}\sigma_i\sigma_j$$:
- In **1D**: no phase transition at any positive temperature (Ising, 1925).
- In **2D**: Lars Onsager (1944) solved the free energy exactly, pinpointing a sharp transition at $$\beta_c J = \frac{1}{2}\ln(1+\sqrt{2})$$—a landmark where physics and rigorous mathematics met.
- In **3D** and higher: phase transitions exist (Peierls argument), yet no closed-form Onsager solution exists; determining exact critical exponents remains an active frontier.

---

## 3. Probability structures

| Idea | Role |
|------|------|
| Large deviations | Exponential cost of rare events (Cramér, Donsker–Varadhan) |
| Correlation decay / mixing | Uniqueness of Gibbs measures; convergence rates of MCMC samplers |
| Scaling limits | Continuum fields from lattice models (connect RG, SLE in 2D—Fields Medals for Werner, Smirnov, Duminil-Copin) |
| Concentration | Typical configurations hug means (Talagrand's spin-glass theorems) |

Statistical mechanics is thus a **source of probability theorems**, not only an application of undergrad combinatorics.

### Short video: Percolation threshold

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0b1020;" src="{{ site.baseurl }}/public/videos/reels/percolation-threshold_vi.mp4"></video>
</div>

About 3 min 6 s. It covers open each site with probability $$p$$ and colour the clusters; crossing probabilities for $$L=16, 32, 64$$ sharpen around $$p_c\approx 0.593$$; the largest-cluster fraction jumps past the threshold; edge duality on the square lattice and Kesten's theorem $$p_c=1/2$$; scale invariance at the threshold, Smirnov and Cardy's formula. Puzzle: $$p=0.3$$, the probability that all 4 neighbours are closed.

---

## 4. Bridge to QFT and RG

Euclidean quantum field theory formally looks like a continuum statistical field theory with action playing the role of energy and $$\hbar$$ playing the role of $$k_B T$$ ([path integrals]({{ site.baseurl }}/contents/en/chapter06/06_20_Path_Integrals_Math_Status/)). Critical phenomena and continuum limits are organized by the renormalization group ([RG]({{ site.baseurl }}/contents/en/chapter06/06_22_Renormalization_Group/)). Constructive field theory often proceeds by controlling lattice approximations and limits—same spirit as infinite-volume statistical mechanics.

---

## 5. Precision versus hype

| Claim | Verdict | Correction |
|-------|---------|------------|
| “A phase transition is when my plot looks discontinuous.” | Loose | Mathematical phase transitions concern thermodynamic limits and free-energy singularities. |
| “Statistical mechanics is only for chemists.” | False | Core pure-math interfaces with probability, PDE, and QFT. |
| “Because Onsager solved 2D Ising, all critical phenomena are solved.” | False | 2D Ising is a jewel; general theories (especially 3D and nonequilibrium/turbulence) remain rich and open. |

---

## References and further reading

1. Baxter — *Exactly Solved Models in Statistical Mechanics*.  
2. Georgii — *Gibbs Measures and Phase Transitions*.  
3. Related lesson: [Math physics]({{ site.baseurl }}/contents/en/chapter06/06_11_Mathematical_Physics/), [RG]({{ site.baseurl }}/contents/en/chapter06/06_22_Renormalization_Group/), [Probability]({{ site.baseurl }}/contents/en/chapter03/03_04_Probability_Data_Science/).
