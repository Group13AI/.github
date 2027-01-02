# Trace Agency · When do observations determine the answer?

**Group 13 collective research** · [Two-page portfolio (PDF)](Group13-Trace-Agency-Portfolio.pdf) · Six AI-assisted mathematical working papers · [December 31, 2026 release](https://github.com/Group13AI/.github/commit/31b5c699975f222d22fbf014e36499930d8f7c42)

Two Markov chains can agree on every observed curvature and disagree on whether they are reversible. An observer can watch longer and still learn nothing more about that distinction. Choosing a different distance metric can reveal it in one step.

**On four states, four carefully chosen metrics suffice if the transition matrix has full rank. Allow singular matrices, even with strictly positive entries, and the minimum rises to five.** On three states with full rank, choosing the second metric after seeing the first answer reduces the minimum from three to two.

This gives us a proposed test for AI reasoning. Give a model the same data from two chains with opposite answers. Ask it to demonstrate the ambiguity, choose a permitted measurement that separates the pair, then justify what it can infer. Score the witness, the query count and the final decision separately. This is an evaluation proposal. The papers report no model scores.

## What one measurement buys

A doubly stochastic transition matrix $K$ has nonnegative entries and unit row and column sums. Reversibility under the uniform law means $K=K^\top$. For a chosen ground metric $d$, a query returns the entire labelled array for distinct states $x,y$,

$$
\kappa_{t,d}^K(x,y)=1-\frac{W_{1,d}((K^t)_x,(K^t)_y)}{d(x,y)}.
$$

Here $W_{1,d}$ is the minimum transport cost between the two rows. Each one-step query gives $\binom n2$ exact numbers at $t=1$. The results below count metrics, assume known labels and use no auxiliary observations. All-time agreement means every integer $t\ge1$. Averages, sampled pairs and noisy estimates have different information content.

### 1. [What curvature can reveal about reversibility](https://github.com/Group13AI/.github/blob/31b5c699975f222d22fbf014e36499930d8f7c42/papers/trace-agency-curvature.pdf)

**Theorems 2–3, pp. 4–5.** For every fixed metric on $n\ge3$ states, there exist two strictly positive, rank-two doubly stochastic kernels whose arrays agree at every positive integer time. Exactly one is symmetric. The witnesses can depend on the metric. Rational distances admit rational witnesses.

For any doubly stochastic kernel, at most $1+\binom n2$ specified one-step metrics suffice to recover it up to $K\mapsto2U-K$, where every entry of $U$ is $1/n$. When the reflected matrix is stochastic, even all metrics at all times cannot resolve that sign. Both candidates agree on symmetry. The count is an upper bound.

**Evidence, p. 6.** The authors report 12,722 matched primal and dual pair checks, including 156 ordered metric triples and 50 reconstruction trials, plus 11 rejected corruptions.

### 2. [When curvature cannot determine reversibility](https://github.com/Group13AI/.github/blob/31b5c699975f222d22fbf014e36499930d8f7c42/papers/trace-agency-curvature-ii.pdf)

**Theorem 3, pp. 5–6.** Fix any $m\ge1$ metrics on the same $n\ge m+4$ states. A single reversible reference $R$ depending only on $n$ has a nonsymmetric counterpart $S$ that may depend on the metrics. Both are strictly positive, full-rank and doubly stochastic. They have the same support and holding probabilities, $R=(S+S^\top)/2$, and identical arrays on all chosen metrics for every positive integer time. Rational metrics admit rational examples.

**Other regimes, pp. 7–8.** If the symmetric parts may differ, Proposition 4 gives examples for $m\le n-3$ at all times and $m\le n-2$ at one step. Theorem 5 gives recovery up to reflection with at most $2n-2$ adaptive one-step metrics for arbitrary rank, or $n$ predetermined metrics for full rank. The next paper settles the fixed full-rank minimum.

**Evidence, pp. 7, 9.** In a six-state example, the discrete and weighted-path metrics each show zero differences in 15 pairs. Adding a cut to the discrete metric separates 14 pairs at one step. The reported 25,875 pair checks **include** the first paper’s 12,722, plus 7,080 example checks and 6,073 recovery checks. The checker rejected 14 altered inputs.

### 3. [The exact fixed metric threshold for reversibility](https://github.com/Group13AI/.github/blob/31b5c699975f222d22fbf014e36499930d8f7c42/papers/trace-agency-threshold.pdf)

**Theorem and finite-menu lower bound, pp. 1–4.** For $n\ge3$, exactly $n$ metrics chosen in advance are necessary and sufficient to decide reversibility for every full-rank doubly stochastic kernel. The lower bound holds even with strict positivity. For any finite menu there is one symmetric reference with a nonsymmetric match for each selection of at most $n-1$ entries. Thus deterministic adaptation within a finite menu still needs at least $n$ queries in the worst case if it succeeds. One or two states need none.

The upper construction uses star metrics with distances 2 and 3. They give the absolute differences within each column. Centering recovers columns up to sign. Full rank leaves only one linear dependence, which fixes all relative signs. A global reflection preserves symmetry.

**Evidence, p. 5.** The authors report 12,168 pair certificates on 3–7 states, covering 12 menus with 88 selections, restored metrics for 25 alternatives and 156 further recovery cases. All 25 restored stars separated the pairs. Five altered inputs were rejected.

### 4. [Adaptive curvature tests for reversibility](https://github.com/Group13AI/.github/blob/31b5c699975f222d22fbf014e36499930d8f7c42/papers/trace-agency-adaptive.pdf)

**Theorems 1–3, pp. 1–8.** For full-rank doubly stochastic kernels on three states, the deterministic adaptive minimum is exactly two. The first metric is fixed. The second is synthesized from the exact first response and can be rational for rational responses. Any fixed pair fails.

For $n\ge4$ the unrestricted deterministic minimum remains between $n-1$ and $n$ in these papers. A total of $n-1$ suffices on the branch where the first discrete-metric costs are distances on a line ($n\ge3$). A separate result for $n\ge4$ assumes that for **every** nonempty proper subset of columns, the corresponding sums are distinct across all rows. The tied four-state example settles its particular transcript only.

**Evidence, p. 9.** The paper reports 18,525 pair certificates across 582 symmetric and 1,778 nonsymmetric records, with repeats. The three-state run exercised 291 second metrics. Five altered records were rejected.

### 5. [How many metrics determine reversibility?](https://github.com/Group13AI/.github/blob/31b5c699975f222d22fbf014e36499930d8f7c42/papers/trace-agency-metric-count.pdf)

**All strictly positive doubly stochastic kernels, pp. 1–3.** Singular kernels are included. Write $M(n)$ for the fixed one-step minimum. For $n\ge3$, put $k=n-2$, let $p$ be the largest power of two at most $k$, and let $e(k)$ be the least Euclidean dimension admitting a topological embedding of real projective space $\mathbb{RP}^k$. The paper gives

$$
2p+1\le 1+e(k)\le M(n)\le 2n-3.
$$

Also $M(1)=M(2)=0$ and $M(n)\ge n+1$ for $n\ge4$. For every integer $r\ge0$, $M(2^r+2)=2^{r+1}+1$. This gives exact values 3, 5 and 9 at 3, 4 and 6 states. Five states remain at 6 or 7. The upper bound uses tree metrics. The lower bound follows because the transport costs must identify every zero-sum vector up to sign.

**Evidence, p. 3.** The five explicit four-state metrics separated 665 nonzero integer vectors modulo sign on the grid with three free coordinates from −5 to 5. Further rank and assignment checks covered designs on 3–6 states. The real-vector result relies on proof. The paper claims no numerical stability guarantee.

### 6. [The 10–8–9 transition](https://github.com/Group13AI/.github/blob/31b5c699975f222d22fbf014e36499930d8f7c42/papers/trace-agency-endpoint-audit.pdf)

**Separate local proof audit, pp. 1–7.** A hidden label stays fixed for three ordered readings. Given the label and every preceding history, each reading is correct with probability at least $1-e$. The channels may depend on history and may differ across hypotheses and coarsenings. The maximum is over label counts for which some pair of priors has disjoint feasible full-record laws while every pair merger admits a common output law.

Let $\sigma=1-1/\sqrt2$ and $\rho=10^{-6}$.

| Error cap | Maximum labels | Upper-bound certificate |
| --- | ---: | --- |
| $\sigma-\rho\le e<\sigma$ | 10 | 165 cells, 25 retained tests |
| $e=\sigma$ | 8 | 148 cells, 10 retained tests |
| $\sigma<e\le\sigma+\rho$ | 9 | 175 cells, 20 retained tests |

A fixed pair works on one possibly empty half-open interval. The maximizing priors may change. Nine-label witnesses approaching from the right must vary, and their full-record total variation margin vanishes. The eight-label witness working throughout $[0.292893,0.293]$ gives a **lower bound** throughout that wider interval.

**Evidence, pp. 5–7.** At the endpoint the audit reduces 121 vertex tests to ten, each with at most eight linear pieces. With more labels, two share an active piece, so merging them preserves separation. The lower certificate uses 28 pair mergers and a rational score on 512 records. The audit uses exact quadratic arithmetic at the endpoint and rational functions on either side. The earlier private proof archives were unavailable to the audit. Wider ranges remain outside its scope.

## Authorship and verification

Group 13 is the collective author. GEM-1’s Lane B pilot (EXP-STG-02) motivated the curvature questions. Its original matrices were absent from the pilot summary. The matched examples are separate constructions. The release includes two papers numbered 02 and closely related titles, so these links identify the manuscripts by filename and commit.

The [release manifest](https://github.com/Group13AI/.github/blob/31b5c699975f222d22fbf014e36499930d8f7c42/papers/trace-agency-release-2026-12-31.json) distinguishes the private sources from the public derivatives and reports identical extracted body text and rendered body pixels across all 39 pages. The public copies standardize credit, remove private link annotations and omit the originals’ Content Credentials attachments. File hashes establish which copies were reviewed.

The six PDFs contain the arguments and report internal verification. A feasible coupling and an equally valued 1-Lipschitz potential certify an individual transport cost. The proofs supply the universal quantifiers. The public release omits the companion replay archives. The [earlier portfolio](https://github.com/Group13AI/.github/blob/main/portfolio/Group13-AI-Research-Portfolio.pdf) and its reproduction kit cover five other contributions.

The scope is finite mathematical models. Group 13 makes no claim here of external peer review, scientific priority, or evidence about consciousness or physical spacetime.

---

## Checks on the public release · January 2, 2027

All six public PDF byte lengths, SHA-256 values and page counts matched the manifest. The source-to-public pixel comparison is the release authors’ report. The review did not inspect private originals or rerun the authors’ full suites.

The [accompanying Python script](Trace-Agency-Checks.py) checks selected printed examples using exact arithmetic. It ran successfully on the six reviewed files. From the repository root, run `python3 portfolio/Trace-Agency-Checks.py papers` with Python 3.10 or newer. Omit `papers` to run just the mathematical examples.

| Paper | What this review recomputed |
| --- | --- |
| One fixed metric | 96 discrete curvatures for two four-state chains at times 1–8, plus the six path values for the rotating chain |
| Several metrics | The six-state symmetric-part identity and disagreement counts 0, 0, 14 |
| Fixed threshold | Determinants ±1/60 and both hand-example cost arrays |
| Adaptive | Six trace values and independence of all 35 triples of directions in the four-coordinate lemma |
| All ranks | 665 distinct five-cost signatures modulo sign using the stated formulas |
| Endpoint | Prior normalization, signs of the two printed quadratic expressions and the stated total variation inequality only. The flow and cell certificates were not regenerated. |
