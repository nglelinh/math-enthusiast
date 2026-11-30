---
layout: post
title: "Studio: Prime Spirals in Polar Coordinates"
chapter: '07'
order: 14
owner: Nguyen Le Linh
lang: en
categories:
- chapter07
---

> **Path: primes and residue classes**  
> **1.** [Are primes predictable?]({{ site.baseurl }}/contents/en/chapter07/07_04_Explore_Prime_Predictability/)  
> **2. You are here:** plot primes in polar coordinates and explain the 6 arms, the 44 arms and the 280 rays  
> **3.** [The Riemann Hypothesis]({{ site.baseurl }}/contents/en/chapter01/01_02_Riemann_Hypothesis/)  
> *Time:* about 45–90 minutes; Python (numpy, matplotlib) and pen and paper.

Put each prime $$p$$ at the polar point with distance $$p$$ and angle $$p$$ radians. The first few dozen look random. A few thousand curl into spiral arms. Around fifty thousand primes, they straighten into exactly 280 rays.

The explanation needs only two ingredients: a fraction close to $$2\pi$$, and the question of which residue classes contain primes. The idea is widely known from the 3Blue1Brown video "Why do prime numbers make these spirals?".

---

## Learning goals

- Plot $$(r,\theta)=(n,n)$$ and explain why numbers that differ by $$q$$ point in nearly the same direction when $$q$$ is close to a multiple of $$2\pi$$.
- Explain why 6 arms, 44 arms and 710 rays appear at different zoom levels.
- Compute Euler's totient $$\varphi(44)=20$$ and $$\varphi(710)=280$$, and explain why only those classes keep primes.
- State Dirichlet's theorem on primes in arithmetic progressions, and describe the link to the generalized Riemann hypothesis accurately.

---

## 1. Integers in polar coordinates

The point for $$n$$ is $$P(n)=(n\cos n,\; n\sin n)$$. One turn is $$2\pi\approx 6.2832$$ radians, so each new number turns almost one full turn more.

**Illustration 1.** Plotting all integers up to a few hundred gives **6 spiral arms**, because $$6-2\pi\approx -0.2832$$: the numbers $$n, n+6, n+12,\dots$$ point almost the same way and drift slowly. Each arm is one residue class mod 6. Keeping only primes leaves **2 arms**, $$n\equiv 1$$ and $$n\equiv 5 \pmod 6$$, plus the lone points 2 and 3.

## 2. Zooming out: 44 arms

Around $$20\,000$$, a new pattern appears: **44 arms**, because

$$
\frac{44}{7}\approx 6.2857,\qquad 44-7\cdot 2\pi\approx 0.0177 \text{ radians}.
$$

Keeping only primes leaves the classes $$a$$ with $$\gcd(a,44)=1$$, that is **20 arms**.

<div class="textbook-definition" markdown="1">
**Definition (Euler's totient).** $$\varphi(m)$$ is the number of integers $$1\le a\le m$$ with $$\gcd(a,m)=1$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem (product formula).** If $$m=p_1^{k_1}\cdots p_r^{k_r}$$, then $$\varphi(m)=m\prod_i (1-1/p_i)$$.
</div>

<div class="textbook-proof" markdown="1">
**Proof (sketch).** By the Chinese remainder theorem, choosing $$a \bmod m$$ is the same as choosing $$a \bmod p_i^{k_i}$$ independently for each $$i$$. Avoiding multiples of $$p_i$$ leaves $$p_i^{k_i}(1-1/p_i)$$ choices for each factor; multiply.
</div>

So $$\varphi(44)=44\cdot\tfrac12\cdot\tfrac{10}{11}=20$$ and $$\varphi(6)=2$$.

## 3. Zooming out further: 280 straight rays

Up to about $$620\,000$$ (over $$50\,000$$ primes), the spirals become **nearly straight rays**, because of Zu Chongzhi's fraction:

$$
\frac{710}{113}=2\cdot\frac{355}{113}\approx 6.28318584,\qquad 710-113\cdot 2\pi\approx 0.00006 \text{ radians}.
$$

All integers give 710 rays. Since $$710=2\cdot5\cdot71$$: removing even classes leaves 355, removing multiples of 5 leaves 284, removing multiples of 71 leaves **280** $$=\varphi(710)$$. Up to $$620\,000$$, each ray holds between 163 and 196 primes.

## 4. Dirichlet's theorem

<div class="textbook-theorem" markdown="1">
**Theorem (Dirichlet, 1837).** If $$\gcd(a,m)=1$$, there are infinitely many primes $$p\equiv a \pmod m$$. Moreover (de la Vallée Poussin), $$\pi(x;m,a)\sim \dfrac{1}{\varphi(m)}\dfrac{x}{\ln x}$$.
</div>

**Illustration 2.** Among the primes up to $$620\,000$$, the 20 classes mod 44 hold between 2506 and 2557 primes each, all close to $$50\,612/20\approx 2531$$.

## 5. An indirect link to the generalized Riemann hypothesis

Dirichlet's theorem says the classes even out in the long run, but not how fast. The **generalized Riemann hypothesis (GRH)** states that all nontrivial zeros of the Dirichlet $$L$$-functions lie on $$\operatorname{Re}s=\tfrac12$$. If it holds, then $$\pi(x;m,a)=\operatorname{Li}(x)/\varphi(m)+O(\sqrt{x}\ln x)$$. The spirals neither prove nor refute GRH: the arms and rays come only from $$44/7$$, $$710/113$$ and $$\varphi$$.

---

## Short video: prime spirals, from 6 arms to 280 rays

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#000;" src="{{ site.baseurl }}/public/videos/reels/prime-spirals-polar_vi.mp4"></video>
</div>

About 3 min 47 s, with background music; the narration is in Vietnamese and will be added later (thuyết minh sẽ được thêm sau). It goes from the first 12 primes to 6 arms, 44 arms (20 with primes), 710 rays of all integers and 280 rays of primes, then counts primes per arm.

<small>Music: "Healing" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. <a href="http://creativecommons.org/licenses/by/4.0/">http://creativecommons.org/licenses/by/4.0/</a></small>

---

## Experiments

**A.** Reproduce the picture with numpy/matplotlib at $$R=400$$, $$20\,000$$ and $$620\,000$$, coloured by $$p \bmod 44$$.  
**B.** The continued-fraction convergents of $$2\pi$$ are $$6, \tfrac{19}{3}, \tfrac{25}{4}, \tfrac{44}{7}, \tfrac{333}{53}, \tfrac{710}{113},\dots$$ Which zoom level would show structure mod 25 or mod 333?  
**C.** Count $$\pi(x;44,a)$$ for $$x=10^4,10^5,6\cdot10^5$$ and watch the max/min ratio shrink.

## References

1. 3Blue1Brown, *Why do prime numbers make these spirals?*, 2019: [https://www.youtube.com/watch?v=EK32jo7i5LQ](https://www.youtube.com/watch?v=EK32jo7i5LQ).
2. matheorems, "Prime Numbers in Polar Coordinates" (Facebook reel), the prompt for this lesson.
3. T. M. Apostol, *Introduction to Analytic Number Theory*, Springer, ch. 6–7.
4. H. Davenport, *Multiplicative Number Theory*, ch. 1–4 and 20.
