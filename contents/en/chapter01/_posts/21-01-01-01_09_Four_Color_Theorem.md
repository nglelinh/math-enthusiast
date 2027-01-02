---
layout: post
title: "The Four Color Theorem"
chapter: '01'
order: 9
lang: en
categories:
- chapter01
---

For any connected planar graph with $$V$$ vertices, $$E$$ edges, and $$F$$ faces, Euler's formula $$V - E + F = 2$$ forces $$E \le 3V - 6$$, so some vertex has degree at most $$5$$. That single inequality yields a six-color proof immediately, and a Kempe-chain argument brings it down to five colors. The **Four Color Theorem** states that four colors always suffice—yet crossing from five to four required machine-checked analysis of hundreds of reducible configurations (Appel–Haken 1976, Robertson–Sanders–Seymour–Thomas 1997, and Gonthier's 2005 formal proof in Coq).

## 1. The mapmakers’ question

Since the mid-nineteenth century—Guthrie, De Morgan, Cayley, Kempe, and Heawood—mathematicians asked how many colors suffice for any political map so that neighboring countries differ in color.

Two ground rules keep the question sharp:
- **Positive-length borders:** Two regions count as neighbors only if they share a border segment, not merely a single corner point (otherwise a pie sliced into 100 wedges meeting at the center would artificially require 100 colors).
- **Connected countries:** Each region must be a single connected piece (no disconnected exclaves forced to share one color; allowing disconnected countries lets you force arbitrarily many colors).

Quick color checks:
- **2 colors** fail as soon as three countries touch pairwise (an odd cycle).
- **3 colors** fail on four mutually adjacent countries (a central country surrounded by a ring of three mutually touching neighbors).
- **5 colors** were proved to suffice in 1890 by Percy Heawood.
- **4 colors** always suffice—but proving that final step from 5 down to 4 took another 86 years.

![Regions needing many colors]({{ site.baseurl }}/img/chapter_img/fourcolor_map_k4.svg)

*Figure. Cartoon of mutually adjacent regions—motivating the need for multiple colors.*

---

## 2. From maps to planar graphs

Graph theory converts geography into combinatorics via the **dual graph**: place one **vertex** inside each country and draw an **edge** crossing each shared border. Because the map lies on the plane, the dual graph can be drawn without any edges crossing—it is a **planar graph**. Coloring countries is now identical to **vertex coloring**, and the minimum number of colors needed is the **chromatic number** $$\chi(G)$$.

![Map dual graph]({{ site.baseurl }}/img/chapter_img/fourcolor_graph_dual.svg)

*Figure. Dual graph: vertices = regions; edges = shared borders.*

<div class="textbook-theorem" markdown="1">
**Theorem (4CT, graph form).** Every finite planar graph $$G$$ satisfies $$\chi(G)\le 4$$.
</div>

This dual viewpoint unlocks **Euler’s formula**: for any connected simple planar graph with $$v$$ vertices, $$e$$ edges, and $$f$$ faces,

$$
v - e + f = 2.
$$

Because every face of a simple planar graph (with $$v \ge 3$$) is bounded by at least $$3$$ edges and each edge borders at most $$2$$ faces, we have $$3f \le 2e$$, i.e., $$f \le \frac{2}{3}e$$. Substituting into Euler’s formula yields the **planar sparsity inequality**:

$$
e \le 3v - 6.
$$

---

### Worked Example 1: Why $$K_4$$ Fits on the Plane, $$K_5$$ Breaks, and $$K_7$$ Fits on a Donut

Why can’t five countries all touch one another on a flat map (which would immediately force 5 colors)? Let’s check the exact numbers using Euler’s sparsity bound.

1. **Test $$K_4$$ (4 mutually adjacent countries):**
   - Vertices $$v = 4$$, edges $$e = \binom{4}{2} = 6$$.
   - Planar ceiling: $$3v - 6 = 3(4) - 6 = 6$$.
   - Check: $$6 \le 6$$ Tight, and indeed $$K_4$$ draws cleanly in the plane (a triangle with one vertex inside), so 4 colors are *sometimes necessary*.
2. **Test $$K_5$$ (5 mutually adjacent countries):**
   - Vertices $$v = 5$$, edges $$e = \binom{5}{2} = 10$$.
   - Planar ceiling: $$3v - 6 = 3(5) - 6 = 9$$.
   - Check: $$10 > 9$$ **Impossible.** Five countries can never all share borders on a flat map.
3. **Now move to a torus (donut, genus $$g = 1$$):**
   - On a torus, Euler’s formula changes from $$2$$ to $$0$$: $$v - e + f = 0$$.
   - Combining with $$3f \le 2e$$ gives a relaxed bound: $$e \le 3v$$ (we gained 6 extra edges.).
   - Test **$$K_7$$** (7 mutually adjacent countries): $$v = 7$$, edges $$e = \binom{7}{2} = 21$$, and $$3v = 3(7) = 21$$ Indeed, $$K_7$$ embeds cleanly on a torus—so toroidal maps genuinely require **7 colors**.

<div class="textbook-statement" markdown="1">
**Takeaway:** A single arithmetic constant—the $$2$$ in $$v - e + f = 2$$—explains why $$K_5$$ cannot exist on a plane while $$K_7$$ thrives on a donut. (Note: forbidding $$K_5$$ alone does *not* prove 4CT, because planar graphs without $$K_5$$ could still theoretically have chromatic number 5—that is why 4CT was so much harder.)
</div>

---

## 3. Why five colors is easier

The **Five Color Theorem** fits cleanly on half a page:

1. From $$e \le 3v - 6$$, the average vertex degree is $$\frac{2e}{v} \le 6 - \frac{12}{v} < 6$$, so every simple planar graph has a vertex $$u$$ of degree at most $$5$$.
2. Delete $$u$$ and inductively 5-color the smaller graph $$G - u$$.
3. If $$u$$’s neighbors use at most 4 colors, pick the leftover color for $$u$$.
4. If $$u$$ has degree $$5$$ and its five neighbors $$v_1, v_2, v_3, v_4, v_5$$ (in cyclic order) use all five colors (say Red, Blue, Green, Yellow, Purple), consider the **Kempe chain** of Red–Green vertices starting at $$v_1$$. Either it fails to reach $$v_3$$ (swap Red/Green in that component to free Red for $$u$$), or it forms a closed Red–Green barrier separating $$v_2$$ (Blue) from $$v_4$$ (Yellow)—in which case the Blue–Yellow chain from $$v_2$$ *cannot* cross that barrier (by planarity.), so swapping Blue/Yellow frees Blue for $$u$$

In 1879, Alfred Kempe tried the exact same trick for **four** colors—and the mathematical world celebrated for eleven years until Percy Heawood (1890) found a fatal flaw: when you try to swap *two* Kempe chains simultaneously in a degree-5 neighborhood with only 4 colors, the chains can tangle and interfere with each other. Heawood salvaged the Five Color Theorem, leaving the Four Color Conjecture wide open for another 86 years.

### Short video: The five color theorem and Kempe chains

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0b1020;" src="{{ site.baseurl }}/public/videos/reels/five-color-kempe_vi.mp4"></video>
</div>

About 3 min 27 s. It covers a map becomes a planar graph; lemma: $$\sum\deg=2E\le 2(3V-6)=6V-12$$, so the average degree is below $$6$$ and some vertex has degree $$\le 5$$; induction: remove $$v$$, color the rest, put it back; the hard case: five neighbors using all five colors; if the 1–3 Kempe chain misses the color-3 neighbor, swap colors along it; if it reaches it, the chain and $$v$$ form a cycle separating the color-2 neighbor from the color-4 neighbor, so swap 2–4 on the chain of the color-2 neighbor; why the idea fails for four colors (Kempe 1879, Heawood 1890). Closing puzzle: which planar graph has every vertex of degree exactly $$5$$?

---

## 4. Minimal counterexamples, reducibility, and unavoidable sets

Modern proofs of 4CT do **not** “check every map on Earth.” Instead, they argue by contradiction around a hypothetical **minimal counterexample** $$G$$ (a planar triangulation with the smallest possible number of vertices that cannot be 4-colored).

Two concepts lock together like jaws of a vise:

- **Reducible configuration:** A local subgraph $$C$$ that *cannot* appear inside a minimal counterexample (because if $$C$$ appeared in $$G$$, you could delete or simplify $$C$$, 4-color the smaller graph by minimality, and extend the 4-coloring back across $$C$$).
- **Unavoidable set:** A finite list $$\mathcal{U}$$ of local configurations such that **every** planar triangulation (with minimum degree $$\ge 5$$) *must* contain at least one configuration from $$\mathcal{U}$$.

If you construct an unavoidable set $$\mathcal{U}$$ and verify that **every single configuration in $$\mathcal{U}$$ is reducible**, then no minimal counterexample can exist—so every planar graph is 4-colorable.

![Proof pipeline]({{ site.baseurl }}/img/chapter_img/fourcolor_proof_pipeline.svg)

*Figure. Unavoidable set + reducibility checks ⇒ no minimal counterexample.*

---

### Worked Example 2: Watching the Discharging Method Work by Hand

How do mathematicians ever prove a finite list of shapes is **unavoidable** across *all* infinitely many planar triangulations? By turning Euler’s formula into a **bank-account conservation law** called **discharging**.

In any planar triangulation (where every face is a triangle, so $$3f = 2e$$), Euler’s formula $$v - e + f = 2$$ multiplies by $$6$$ and rearranges (using $$2e = \sum_{u} \deg(u)$$) into the **master charge identity**:

$$
\sum_{u \in V} \bigl(6 - \deg(u)\bigr) = 12.
$$

Think of each vertex $$u$$ as starting with a bank balance of $$c(u) = 6 - \deg(u)$$ dollars:
- A degree-5 vertex starts **rich**: $$+1$$ dollar.
- A degree-6 vertex starts **break-even**: $$0$$ dollars.
- A degree-7 vertex starts in **debt**: $$-1$$ dollar; a degree-8 vertex at $$-2$$ dollars, and so on.
- **Conservation law:** No matter how huge the map is—even a billion countries—the sum of all bank balances across the entire map is **always exactly $$+12$$ dollars**.

Let’s test this by hand on two concrete examples:
1. **The regular icosahedron** (12 vertices, all of degree $$5$$): every vertex has charge $$6 - 5 = +1$$, so the total charge is $$12 \times (+1) = +12$$. Exact match.
2. **A mini-discharging rule:** Suppose a minimal counterexample has minimum degree $$5$$ and we want to prove it *must* contain either two adjacent degree-5 vertices, or a degree-5 vertex adjacent to a degree-6 vertex.
   - **Rule:** Every degree-5 vertex ($$+1$$) sends $$\frac{1}{5}$$ dollar to each of its 5 neighbors.
   - After redistribution, every degree-5 vertex ends with $$1 - 5\cdot\frac{1}{5} = 0$$ (unless it *received* money from an adjacent degree-5 neighbor.).
   - A degree-7 vertex (starting at $$-1$$) has 7 neighbors; even if all 7 were degree-5, it could reach $$-1 + 7/5 = +2/5 > 0$$—showing that a degree-7 vertex surrounded by many degree-5 neighbors is a configuration that stays positive and must be added to our unavoidable list (or refined by smarter rules).
   - Because total money stays $$+12 > 0$$, **some** vertex must finish with a strictly positive balance—guaranteeing that at least one configuration in our finite list $$\mathcal{U}$$ *must* appear in the graph.

---

### Explanation: How the Four Color Theorem Proof Actually Works

To see why 4CT is neither “magic” nor “guessing with a supercomputer,” walk through the four-stage architecture of the Appel–Haken / RSST / Gonthier proof slowly.

#### Step 1: Assume a smallest counterexample $$G$$ and normalize it
Suppose planar graphs that cannot be 4-colored exist. Pick one with the fewest vertices. Add edges until every face is a triangle (adding edges only makes coloring harder). By Euler’s formula and simple Kempe checks, $$G$$ cannot have any vertex of degree $$\le 4$$, nor any small separating cycles—so every vertex in $$G$$ has degree $$\ge 5$$.

#### Step 2: Design human discharging rules to build a finite unavoidable set $$\mathcal{U}$$
Assign initial charge $$6 - \deg(u)$$ to every vertex (total charge $$+12$$). Mathematicians craft a finite set of local charge-transfer rules (RSST uses just 32 rules.) and prove—purely by local case accounting—that if a planar triangulation avoids every configuration in their list $$\mathcal{U}$$ (633 configurations in RSST; ~1,936 originally in Appel–Haken), then every vertex ends up with charge $$\le 0$$. That contradicts total charge $$+12$$ Hence $$\mathcal{U}$$ is **unavoidable**.

#### Step 3: Let the computer verify that every configuration in $$\mathcal{U}$$ is reducible
For each of the 633 configurations $$C \in \mathcal{U}$$, surround $$C$$ with its boundary ring (say 10 to 14 vertices). The computer enumerates all valid 4-colorings of that boundary ring and systematically tests Kempe-chain swaps to prove that *every* coloring of the exterior can be modified to extend across $$C$$. This is finite, exact, deterministic discrete math—not random sampling—just too large (tens of thousands of ring colorings per configuration) for error-free human bookkeeping.

#### Step 4: Close the contradiction—and formalize the entire chain in Coq
Because $$G$$ must contain some $$C \in \mathcal{U}$$ (Step 2) yet cannot contain any reducible $$C$$ (Step 3), no minimal counterexample can exist. In 2005, Georges Gonthier went one step further: he encoded the *entire* discharging proof, the reducibility checker, and even the topological Jordan-curve planar-graph foundations inside the **Coq proof assistant**, so a tiny, independently audited logical kernel verified every single deduction from first principles.

---

## 5. Simplification, still machine-checked

Later breakthroughs dramatically cleaned up Appel and Haken’s 1976 proof without finding a short pencil-and-paper replacement:
- **Robertson, Sanders, Seymour, and Thomas (1997)** slashed the unavoidable set to **633 configurations** with a clean 32-rule discharging procedure and a quadratic-time 4-coloring algorithm.
- **Georges Gonthier (2005)** formally verified the entire proof inside the **Coq** proof assistant.

The theorem’s truth is completely settled: **4CT is a theorem**. What stays open is a philosophical and aesthetic wish: *does a short, human-surveyable conceptual proof exist?*

---

## 6. What “computer-assisted” means here

Never confuse the Four Color proof with Monte Carlo testing or checking millions of random maps.

- A **human mathematical argument** reduces infinitely many planar graphs to a **finite** checklist of 633 local configurations.
- The **computer** performs an exact, exhaustive logical verification of finite reducibility cases.
- **Formalization (Coq)** removes the worry of programmer bugs by verifying the proof inside a minimal logical kernel.

Philosophical questions remain lively in seminars: Must a proof be surveyable by one human mind? Does a formal proof assistant give *higher* certainty than a 300-page human-refereed paper? Either way, 4CT pioneered modern computer-verified mathematics.

---

## 7. Beyond the plane: Heawood’s map color theorem

The plane is special. On a surface with $$g \ge 1$$ handles (like a donut or a multi-hole pretzel), more colors are required. **Heawood’s number**

$$
H(g)=\left\lfloor\frac{7+\sqrt{1+48g}}{2}\right\rfloor
$$

gives the exact maximum chromatic number for graphs embeddable on an orientable surface of genus $$g \ge 1$$ (completed by Ringel and Youngs in 1968). Plugging in $$g = 1$$ (the torus) gives $$H(1) = \lfloor(7+7)/2\rfloor = 7$$—matching our Worked Example 1 showing $$K_7$$ embeds on a torus. Remarkably, plugging $$g = 0$$ into the formula gives $$4$$, yet the planar case resisted far longer than every higher-genus surface.

![Heawood formula]({{ site.baseurl }}/img/chapter_img/fourcolor_heawood.svg)

*Figure. Color needs grow with genus.*

**Disconnected regions.** Remember: if a “country” is allowed to split into disconnected pieces that must share one color, no finite color bound works. Standard 4CT strictly assumes connected regions.

---

## 8. Why it mattered for mathematics

Beyond answering Guthrie’s 1852 puzzle, the Four Color Theorem:
- launched the **discharging method** as a staple tool across structural graph theory;
- reshaped mathematical standards around **computer-assisted** and **formally verified** proofs;
- inspired deep open generalizations like **Hadwiger’s conjecture**; and
- stands as a vivid contrast to open analytic problems like RH and high-dimensional Kakeya.

---

## From videos: what “computer-assisted” actually means

Numberphile and Quanta’s map-coloring films, together with Gonthier’s Notices essay and Robin Thomas’s page, highlight four essentials:

1. The proof is **not** “try many maps and hope.” It is a **discharging / unavoidable set** argument reducing all planar maps to a **finite** list of configurations.  
2. The machine checks **reducibility** for those configurations—Appel–Haken (1976), streamlined by Robertson–Sanders–Seymour–Thomas (633 configurations).  
3. **Gonthier’s Coq formalization (2005)** machine-checks the full proof inside a trusted logical kernel.  
4. **Five colors** needs no computer; **Heawood** numbers govern higher-genus surfaces (torus needs up to 7).

**Status (as of 2026):** **proved**. Solved ≠ trivial.

---

## References

### Classical and formal

1. K. Appel & W. Haken (1976/77) — computer-assisted landmark.  
2. N. Robertson, D. Sanders, P. Seymour, R. Thomas — simplified proof; [Thomas FC page](https://thomas.math.gatech.edu/FC/fourcolor.html).  
3. G. Gonthier — [Formal Proof—The Four-Color Theorem](https://www.ams.org/notices/200811/tx081101382p.pdf) (Notices AMS).  
4. Heawood — five colors; map coloring on surfaces.  
5. Wikipedia — [Four color theorem](https://en.wikipedia.org/wiki/Four_color_theorem); [MathWorld](https://mathworld.wolfram.com/Four-ColorTheorem.html).  
6. Illinois museum: https://distributedmuseum.illinois.edu/exhibit/four-color-theorem/  

### Videos and news

7. Numberphile: https://www.youtube.com/watch?v=NgbK43jB4rQ · extra: https://www.youtube.com/watch?v=laMkuPrad3s  
8. Quanta video: https://www.youtube.com/watch?v=h7kqlYUV1l8 · [article](https://www.quantamagazine.org/only-computers-can-solve-this-map-coloring-problem-from-the-1800s-20230329/)  
9. Conway (Simons): https://www.youtube.com/watch?v=fPVXBurxfU8  

### In this collection

---

## Reference videos

- **xem trước** — [The Four Color Map Theorem - Numberphile](https://www.youtube.com/watch?v=NgbK43jB4rQ) — Numberphile, English. Watch first. “The Four Color Map Theorem - Numberphile” orients the lesson’s aim: State 4CT in map language and graph language, and explain the dual-graph translation.
- [The Map Coloring Puzzle That Changed Mathematics](https://www.youtube.com/watch?v=h7kqlYUV1l8) — Quanta Magazine, English. A second pass once the main claim is in view: State 4CT in map language and graph language, and explain the dual-graph translation.
- [John Conway - Four Color Theorem and Computer Proofs](https://www.youtube.com/watch?v=fPVXBurxfU8) — Simons Foundation, English. Further depth after the first two, still tied to this lesson: State 4CT in map language and graph language, and explain the dual-graph translation.
