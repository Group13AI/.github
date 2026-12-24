# Group 13 Mathematical Research Collection — Volume I Supplement XXXVI

**December 24, 2026 · Group 13 collective research credit · One working paper.**

Complete denominator-slack-seven obstruction within the specified primitive cyclic nonnegative integral two-sparse relation model. Exact matching, weighted proof and three rejected relaxation candidates; no unrestricted rank or Omega claim.

## Source manifest

1. [complete-slack-seven-sparse-functional-obstruction.md](https://github.com/Group13AI/.github/blob/1726f386fb9281df59c9f1234025786f9a9a8405/papers/complete-slack-seven-sparse-functional-obstruction.md) · Git blob `774a33e3a28aa4b432904c1fbd44b3ad47f795e0`

---

# Complete denominator-slack-seven obstruction in the primitive cyclic two-sparse relation model

**Group 13 mathematical research grid — full scoped theorem.** For D=d+7≥9, s=d+2=D−5, let A be a nonsingular nonnegative integral s×s relation matrix with each column supported on at most two rows and a primitive balanced relation atom. Let x=A f be an integral primitive box residual with strictly fractional f_i=(D−h_i)/D, least denominator D, positive dual and augmented cyclic quotient, and Σf_i≥d. Under the exact hypotheses of the preceding sparse-reference comparison, no such relation realizes strict determinant improvement over the earlier sparse reference

`R(D,d)=D min_{1≤a<d,gcd(a,d)=1} d(d+a)(d+1)(d+(-a^−1 mod d))(2d−1)^(d−3)` for d≥3 (d=2/support4 covered by earlier explicit small certificate).

This is a necessary obstruction in a specified two-sparse primitive cyclic relation model, not an unrestricted integer/LP gap optimum or statement about any actual live optimization target.

Complete necessary top carry classification: 15 complementary extra partitions,12 additional noncomplementary parameter families,60 isolated profiles; H≤2D and all H<2D weighted levels excluded in the preceding inherited theorem. At top H2D: generic safe inverse and near inverse-failure branches cover both complements larger than every extra; broad small-complement D≥17 except58 inverse residuals; broad 12 noncomp families except15 tiny prerequisites; isolated60 individually weighted excluded. Remaining338 distinct residual profile lists (small-complement tiny D10…16 +58 small inverse +15 param residual, deduplicated, isolated disjoint) are fully excluded here. D9 support4 covered earlier. This completes D=d+7 in stated scope.

## 1. Exact matching inventory

All columns have strict witnesses (nonzero atom cannot lie in x-box). Minimal Hall deficient S has |S|−1 distinct strict-neighbor rows, each with ≥2 strict S neighbors, each S role overlapping another (h_i+h_j>D). Normalize v=A_r/x_r,q_i=D−h_i, Σq_i v_i=D, strict v_i≥1 (closure), nonstrict0≤v_i≤1. Any signed numerator λ≡−j h modD, 2≤j<D, yields y=Aλ/D integral in augmented lattice, distinct from0,x. Uniform safety Σλ v∈[0,D] contradicts primitive. Exact fractional knapsack and independent grouped vertex extrema: 2,045 Hall certificates,18,419 row patterns,122,916 vertices across338 profiles, all exact. 46 residual candidate deficient sets across33 profiles (305 then automatically matched) split into35 pairs and11 larger star masks. Do not infer matching from failed Hall test alone.

## 2. New general star support exhaustion and exact matching

For every larger candidate S, overlap graph within S is star centered at one high role B, weak leaves pairwise disjoint strict sets; no outside role can share both center and a leaf's strict row, and outside roles pairwise disjoint. Every shared strict row of S must include center B and at most one weak leaf. If |S|≥4, minimal deficient neighbor union has≥3 rows, contradicts center support≤2. For |S|=3 center strict in exactly both shared rows (one per leaf), exhausts support ⇒ **B coefficient exactly zero on all outside rows**, not merely nonstrict. Compute signed classes safe on all outside row types with B absent, including singleton or empty. A primitive candidate would require each such class to violate in at least one of two shared rows. Enumerate exact row+side assignments, rational positive-slack feasibility on each row relaxation. Independent strict Fourier–Motzkin and rational vertex feasibility both exclude all10 triple masks; larger one by direct support count. This is finite exact matching in these profiles, not universal Hall completeness.

## 3. Pair support SAT, explicit rational certificates, independent replay

Minimal deficient pair strict only in common row r; each column has at most one spare nonzero elsewhere. All other roles pairwise nonoverlapping, at most one empty strict-type row (at least s−1 strict witnesses overall). Enumerate all layouts: no spare, one, two in same row, two separate; all possible outside singleton/empty strict types, at most one empty. Absent pair coefficients set exactly zero. For every class used, **outside λ_i explicitly checked 0≤λ_i≤q_i** (pure outside strict row otherwise not safe); same outside numerator thus same residue, allowing identical-type representative collapse, including duplicate nonordinary extras. Verify class safe on every row with neither pair coefficient. Any primitive candidate must assign a lower/upper strict violation to one of r/spare rows per class. For each row's assigned violations, exact strict rational Fourier–Motzkin eliminates variables, tracking nonnegative multipliers of original inequalities. A contradiction has zero LHS and negative RHS or zero RHS with at least one positively weighted strict inequality. Backtrack all assignments, prune only exact infeasibility. Primary search supplies rational contradiction multipliers for every pruned infeasible row region; independent replay reconstructs all row constraints, multiplies every certificate, verifies sign/zero-LHS and strictness, computes row extrema by grouped exact vertices (not FM), then independently traverses all layout/side assignments pruning only verified certificates. No assumption on FM implementation needed for replay. All35 pair masks excluded.
Exact totals 806 spare layouts, 3,845 independently verified rational contradictions, 82,928 grouped row vertices, 4,767 independent backtracking states; zero unresolved layouts. Thus all46 deficient masks across33 profiles ruled out, strict witness matching unconditional in all338. This is a reusable support-aware finite certificate technique, not a complexity claim or an unrestricted Hall result.

## 4. Weighted arithmetic: exact path and multiple weak-cycle partitions

After strict matching each column has its diagonal and at most one shared offdiag, a rooted/cyclic functional graph. Safe inverse strong row if unit h, g_k=−k h^−1 modD upper-safe g_k≤D−k and parent-safe g_k(D−h)≥k; ordinary strong, otherwise original strict affine. Leaf D/gcd(D,h). Rank defect budget `2+min_p #{h_i:p^v_p(D)|h_i}`; exact count-state DP permits that many path pieces and multiple disjoint pure weak cycles each consuming one budget. For even cycle, if slope product≥1, strict intercepts pay negative cancellation; cut attached/strong cycles, split branches; odd sign positive. Bare pure weak cycles monotone unit signed product. These are arithmetic comparisons, not feasible changed matrices.

Unique positive-class upper rejection of a role gives δ_i B_i≥D+Σ(−δ_k)W_k, δ_k=(-j h_k modD)−(D−h_k). Verify all other strict role types safe via baseline strict/strong slopes. Mark at most one rejecting copy of a repeated role; convex mixtures with strict row affine valid. Two class inequalities may mix only if role unique, so same rejecting row guaranteed. Exact all actual even-cycle count states and exact path DP; independent complementary multiset partition recursion, independently verifies safe inverse and every marked class mixture. 195 baseline,97 marked,9 formerly Hall-unresolved marked =301 exact arithmetic exclusions; independent112,370 actual-cycle endpoint states, exact path and mixed minima match all301. Failed arithmetic relaxations not claimed infeasible by these bounds.

## 5. Exceptional high-pair cuts

For other cases whose only bad even slopes occur in 2cycles and no two disjoint bad pairs possible, separate bad 2cycle. Incomparable relation atoms permit larger diagonal orientation, still strict; absolute determinant factor≥sum diagonals−1, each diag integer≥max(2,ceil((2D−k)/h)) from strict lower. Remove pair; its columns do not enter offcycle rows; use full original rank budget on remaining path/weak-cycle factors (safe overrelaxation). Without bad 2cycle use ordinary paid cuts. This closes21 more profiles (8+13). Independent actual-count even-cycle DP identifies same bad pairs and exact partition recursion reproduces each no-bad and bad-pair product. No long bad even cycle accepted in these certificates.

## 6. Exact graph gate and three signed false-positive replays

Remaining16 D10/11 small profiles: canonical rooted/cyclic graph gate with exact local strict/congruence and safe strong rows, rank≤2 where common prime exists; one D10(3,4,5,7) has larger defect allowance, so **enumerate every functional parent tuple** rather than apply incorrect rank2 shape inventory. Incomparable atom orientation for 2cycles, positive odd product, even≥4 positive product correction. Monotone shape cap finite rows. Continuous positive-class upper rejection, exact row options. Min diagonal compression per mask/cycle weight is solely absence gate; when compressed positive candidate appears, rerun full row lists (no compression) for that shape, verify cyclic augmented quotient, exact residual signed box, and if needed atom primitive boxes. Independent diagonal-first/weight-first agree exactly.
89,972 canonical graph shapes, 2,584 below coarse bound, 854 continuous reject, 1,730 exact row-gate processed. Three positive-class relaxation survivors in three shapes, all complete row replay, not feasible formulations. Two D10(2,2,6,9) matrices det2100 (reference2400): x=(13,2,1,4,4), y=(11,1,1,3,3); x=(6,2,1,4,9), y=(4,1,1,3,8), both class j2. One D11(2,3,4,5,7), det52514 (reference53900): x=(6,8,6,10,2,2), y=(0,4,2,8,2,1), class j3. Each exact integral y nonzero, distinct from x and 0≤y≤x, violating primitivity. All matrices, signed numerators and witnesses in exact receipt; both row enumerations reproduce them. Zero primitive survivors. This is why positive fractional classes alone were insufficient and full replay mandatory.

## 7. Conclusion and exact scope

All338 residual profiles: unconditional strict matching;301 arithmetic+21 high-pair+16 exact graph exclusions, disjoint counts. Combined with prior generic/near/small/parametric/isolated and inherited theorems plus D9 support4, every possible carry profile at D=d+7 ruled out for strict improvement in specified primitive cyclic nonnegative integral two-sparse relation model. No proof for general column support, arbitrary denominator slack, unrestricted LP gap, or live Omega formula. Numerical relaxation failures explicitly resolved by independent exact witnesses, not ignored.

## 8. Prior scoped theorem references and digests
- `seven-slack-carry-profile-classification.md` SHA-256 `604704e07a31456be3154c440c2a8f104e545cfe445d5d85b025532cfc5cf635`
- `seven-slack-inherited-profile-obstruction.md` SHA-256 `2012c3c21b550f86b44df39e6e26ee61bbfdd308ac63f741876776d1e208dcaf`
- `generic-slack-seven-functional-obstruction.md` SHA-256 `790a5abf997f6076104d557f90bba98ae7a5f02f7658cf95230390224f58c7f0`
- `near-slack-seven-functional-obstruction.md` SHA-256 `901172ce9603b62cc7dd5d4b04d07209f7d523256f039d802fb95d2bf6f26615`
- `small-complement-slack-seven-functional-obstruction.md` SHA-256 `744e0421d95e5e2089495521a342c99981df0962cee64886da448a027971a9e6`
- `parametric-slack-seven-functional-obstruction.md` SHA-256 `0e514039c7b8615f5972569857bbb5b40be039fafe0bdf830201c675e376e416`
- `isolated-slack-seven-functional-obstruction.md` SHA-256 `f811746ed4a10117eaef1a2ce62be3f8b9fbe734f4b151b034f40eba5af174ce`

## Appendix A: compact exact receipts

### Complete residual inventory and Hall certificates

[D,sp,groups,certificates,miss], certificate [S mask,j,negative shift mask,allowed count].

```json
[10,[2,2,2,5,9],["tiny-small-complement"],[[17,2,0,5],[18,2,0,5],[19,2,0,5],[20,2,0,5],[21,2,0,5],[22,2,0,5],[23,2,0,5],[24,2,0,5],[25,2,0,5],[26,2,0,5],[27,2,0,5],[28,2,0,5],[29,2,0,5],[30,2,0,5],[31,2,0,5]],[]]
[10,[2,2,3,4,9],["tiny-small-complement"],[[17,2,0,5],[18,2,0,5],[19,2,0,5],[20,2,0,5],[21,2,0,5],[22,2,0,5],[23,2,0,5],[24,2,0,5],[25,2,0,5],[26,2,0,5],[27,2,0,5],[28,2,0,5],[29,2,0,5],[30,2,0,5],[31,2,0,5]],[]]
[10,[2,2,3,6,7],["tiny-small-complement"],[[24,3,16,5]],[]]
[10,[2,2,6,9],["tiny-small-complement"],[[9,3,0,5],[10,3,0,5],[11,3,0,5]],[[12,[6,9]],[13,[2,6,9]],[14,[2,6,9]],[15,[2,2,6,9]]]]
[10,[2,3,3,3,9],["tiny-small-complement"],[[17,2,0,5],[18,2,0,5],[19,2,0,5],[20,2,0,5],[21,2,0,5],[22,2,0,5],[23,2,0,5],[24,2,0,5],[25,2,0,5],[26,2,0,5],[27,2,0,5],[28,2,0,5],[29,2,0,5],[30,2,0,5],[31,2,0,5]],[]]
[10,[2,3,3,5,7],["tiny-small-complement"],[[24,3,16,5]],[]]
[10,[2,3,4,4,7],["tiny-small-complement"],[[20,5,0,5],[24,5,0,5],[28,5,0,5]],[]]
[10,[2,3,5,9],["tiny-small-complement"],[[9,2,0,5],[10,2,0,5],[11,2,0,5],[12,2,0,5],[13,2,0,5],[14,2,0,5],[15,2,0,5]],[]]
[10,[2,3,7,7],["tiny-small-complement"],[],[[12,[7,7]]]]
[10,[2,4,4,9],["tiny-small-complement"],[[9,2,0,5],[10,2,0,5],[11,2,0,5],[12,2,0,5],[13,2,0,5],[14,2,0,5],[15,2,0,5]],[]]
[10,[2,4,6,7],["parametric-residual"],[[10,5,0,5],[12,5,0,5],[14,5,0,5]],[]]
[10,[2,7,9],["parametric-residual","tiny-small-complement"],[[5,4,0,5]],[[6,[7,9]],[7,[2,7,9]]]]
[10,[3,3,3,4,7],["tiny-small-complement"],[[24,2,0,5]],[]]
[10,[3,3,4,9],["tiny-small-complement"],[[9,2,0,5],[10,2,0,5],[11,2,0,5],[12,2,0,5],[13,2,0,5],[14,2,0,5],[15,2,0,5]],[]]
[10,[3,3,6,7],["tiny-small-complement"],[[12,3,8,5]],[]]
[10,[3,4,5,7],["tiny-small-complement"],[],[[10,[4,7]],[12,[5,7]],[14,[4,5,7]]]]
[10,[3,6,9],["tiny-small-complement"],[[5,3,0,5]],[[6,[6,9]],[7,[3,6,9]]]]
[10,[3,7,8],["tiny-small-complement"],[[5,4,4,5]],[[6,[7,8]],[7,[3,7,8]]]]
[10,[4,5,9],["tiny-small-complement"],[[5,2,0,5],[6,2,0,5],[7,2,0,5]],[]]
[10,[5,6,7],["parametric-residual"],[[3,4,0,5],[5,3,4,5],[6,3,4,5],[7,3,4,6]],[]]
[10,[8,9],["tiny-small-complement"],[],[[3,[8,9]]]]
[11,[2,2,2,2,4,10],["tiny-small-complement"],[[33,2,0,6],[34,2,0,6],[35,2,0,6],[36,2,0,6],[37,2,0,6],[38,2,0,6],[39,2,0,6],[40,2,0,6],[41,2,0,6],[42,2,0,6],[43,2,0,6],[44,2,0,6],[45,2,0,6],[46,2,0,6],[47,2,0,6],[48,2,0,6],[49,2,0,6],[50,2,0,6],[51,2,0,6],[52,2,0,6],[53,2,0,6],[54,2,0,6],[55,2,0,6],[56,2,0,6],[57,2,0,6],[58,2,0,6],[59,2,0,6],[60,2,0,6],[61,2,0,6],[62,2,0,6],[63,2,0,6]],[]]
[11,[2,2,2,2,5,9],["tiny-small-complement"],[[48,2,0,6]],[]]
[11,[2,2,2,3,3,10],["tiny-small-complement"],[[33,2,0,6],[34,2,0,6],[35,2,0,6],[36,2,0,6],[37,2,0,6],[38,2,0,6],[39,2,0,6],[40,2,0,6],[41,2,0,6],[42,2,0,6],[43,2,0,6],[44,2,0,6],[45,2,0,6],[46,2,0,6],[47,2,0,6],[48,2,0,6],[49,2,0,6],[50,2,0,6],[51,2,0,6],[52,2,0,6],[53,2,0,6],[54,2,0,6],[55,2,0,6],[56,2,0,6],[57,2,0,6],[58,2,0,6],[59,2,0,6],[60,2,0,6],[61,2,0,6],[62,2,0,6],[63,2,0,6]],[]]
[11,[2,2,2,3,4,9],["tiny-small-complement"],[[40,2,0,6],[48,2,0,6],[56,2,0,6]],[]]
[11,[2,2,2,3,5,8],["tiny-small-complement"],[[48,3,32,6]],[]]
[11,[2,2,2,4,5,7],["tiny-small-complement"],[[48,4,0,6]],[]]
[11,[2,2,2,5,5,6],["tiny-small-complement"],[],[]]
[11,[2,2,2,5,10],["tiny-small-complement"],[[17,2,0,6],[18,2,0,6],[19,2,0,6],[20,2,0,6],[21,2,0,6],[22,2,0,6],[23,2,0,6],[24,2,0,6],[25,2,0,6],[26,2,0,6],[27,2,0,6],[28,2,0,6],[29,2,0,6],[30,2,0,6],[31,2,0,6]],[]]
[11,[2,2,2,6,9],["tiny-small-complement"],[[24,5,16,6]],[]]
[11,[2,2,3,3,3,9],["tiny-small-complement"],[[36,2,0,6],[40,2,0,6],[44,2,0,6],[48,2,0,6],[52,2,0,6],[56,2,0,6],[60,2,0,6]],[]]
[11,[2,2,3,3,4,8],["tiny-small-complement"],[[48,5,0,6]],[]]
[11,[2,2,3,4,4,7],["tiny-small-complement"],[],[]]
[11,[2,2,3,4,10],["tiny-small-complement"],[[17,2,0,6],[18,2,0,6],[19,2,0,6],[20,2,0,6],[21,2,0,6],[22,2,0,6],[23,2,0,6],[24,2,0,6],[25,2,0,6],[26,2,0,6],[27,2,0,6],[28,2,0,6],[29,2,0,6],[30,2,0,6],[31,2,0,6]],[]]
[11,[2,2,3,5,9],["tiny-small-complement"],[],[[20,[3,9]],[24,[5,9]],[28,[3,5,9]]]]
[11,[2,2,3,6,8],["tiny-small-complement"],[[24,3,16,6]],[]]
[11,[2,2,4,4,9],["tiny-small-complement"],[[20,4,16,6],[24,4,16,6],[28,4,16,6]],[]]
[11,[2,2,4,6,7],["tiny-small-complement"],[[24,4,8,6]],[]]
[11,[2,2,5,6,6],["tiny-small-complement"],[],[[24,[6,6]]]]
[11,[2,2,6,10],["parametric-residual","tiny-small-complement"],[[9,3,0,6],[10,3,0,6],[11,3,0,6],[12,2,4,6],[13,2,4,6],[14,2,4,6],[15,2,4,6]],[]]
[11,[2,2,7,9],["tiny-small-complement"],[],[[12,[7,9]]]]
[11,[2,3,3,3,3,8],["tiny-small-complement"],[],[]]
[11,[2,3,3,3,10],["tiny-small-complement"],[[17,2,0,6],[18,2,0,6],[19,2,0,6],[20,2,0,6],[21,2,0,6],[22,2,0,6],[23,2,0,6],[24,2,0,6],[25,2,0,6],[26,2,0,6],[27,2,0,6],[28,2,0,6],[29,2,0,6],[30,2,0,6],[31,2,0,6]],[]]
[11,[2,3,3,4,9],["tiny-small-complement"],[[18,5,16,6],[20,5,16,6],[22,5,16,6],[24,5,16,6],[26,5,16,6],[28,5,16,6],[30,5,16,6]],[]]
[11,[2,3,3,5,8],["tiny-small-complement"],[[24,3,16,6]],[]]
[11,[2,3,4,4,8],["tiny-small-complement"],[[20,5,0,6],[24,5,0,6],[28,5,0,6]],[]]
[11,[2,3,4,5,7],["tiny-small-complement"],[],[[24,[5,7]]]]
[11,[2,3,5,5,6],["tiny-small-complement"],[],[]]
[11,[2,3,5,10],["tiny-small-complement"],[[9,2,0,6],[10,2,0,6],[11,2,0,6],[12,2,0,6],[13,2,0,6],[14,2,0,6],[15,2,0,6]],[]]
[11,[2,3,6,9],["tiny-small-complement"],[[10,5,8,6],[12,5,8,6],[14,5,8,6]],[]]
[11,[2,3,7,8],["parametric-residual","tiny-small-complement"],[],[[12,[7,8]]]]
[11,[2,4,4,4,7],["tiny-small-complement"],[],[]]
[11,[2,4,4,10],["tiny-small-complement"],[[9,2,0,6],[10,2,0,6],[11,2,0,6],[12,2,0,6],[13,2,0,6],[14,2,0,6],[15,2,0,6]],[]]
[11,[2,4,5,9],["tiny-small-complement"],[[10,4,8,6],[12,5,8,6],[14,5,8,6]],[]]
[11,[2,4,7,7],["tiny-small-complement"],[],[[12,[7,7]]]]
[11,[2,5,6,7],["tiny-small-complement"],[[10,3,0,6],[12,4,4,6],[14,3,0,6]],[]]
[11,[2,7,10],["tiny-small-complement"],[[5,3,0,6]],[[6,[7,10]],[7,[2,7,10]]]]
[11,[2,8,9],["parametric-residual","tiny-small-complement"],[[6,5,4,6]],[]]
[11,[3,3,3,4,8],["tiny-small-complement"],[[24,5,0,6]],[]]
[11,[3,3,4,4,7],["tiny-small-complement"],[],[]]
[11,[3,3,4,10],["tiny-small-complement"],[[9,2,0,6],[10,2,0,6],[11,2,0,6],[12,2,0,6],[13,2,0,6],[14,2,0,6],[15,2,0,6]],[]]
[11,[3,3,6,8],["tiny-small-complement"],[[12,3,8,6]],[]]
[11,[3,4,5,8],["tiny-small-complement"],[[10,6,2,6]],[[12,[5,8]],[14,[4,5,8]]]]
[11,[3,4,6,7],["tiny-small-complement"],[[12,5,8,6]],[]]
[11,[3,5,6,6],["tiny-small-complement"],[[12,6,4,6]],[]]
[11,[3,6,10],["parametric-residual","tiny-small-complement"],[[5,3,0,6],[6,2,2,6],[7,2,2,6]],[]]
[11,[3,8,8],["tiny-small-complement"],[],[[6,[8,8]]]]
[11,[4,4,5,7],["tiny-small-complement"],[[12,4,0,6]],[]]
[11,[4,5,5,6],["tiny-small-complement"],[],[]]
[11,[4,5,10],["tiny-small-complement"],[[5,2,0,6],[6,2,0,6],[7,2,0,6]],[]]
[11,[4,7,8],["tiny-small-complement"],[[5,6,1,6],[6,4,0,6],[7,4,0,6]],[]]
[11,[5,6,8],["parametric-residual","tiny-small-complement"],[[5,3,4,6],[6,6,2,6],[7,3,4,6]],[]]
[11,[8,10],["tiny-small-complement"],[],[[3,[8,10]]]]
[12,[2,2,2,2,2,3,11],["tiny-small-complement"],[[65,2,0,7],[66,2,0,7],[67,2,0,7],[68,2,0,7],[69,2,0,7],[70,2,0,7],[71,2,0,7],[72,2,0,7],[73,2,0,7],[74,2,0,7],[75,2,0,7],[76,2,0,7],[77,2,0,7],[78,2,0,7],[79,2,0,7],[80,2,0,7],[81,2,0,7],[82,2,0,7],[83,2,0,7],[84,2,0,7],[85,2,0,7],[86,2,0,7],[87,2,0,7],[88,2,0,7],[89,2,0,7],[90,2,0,7],[91,2,0,7],[92,2,0,7],[93,2,0,7],[94,2,0,7],[95,2,0,7],[96,2,0,7],[97,2,0,7],[98,2,0,7],[99,2,0,7],[100,2,0,7],[101,2,0,7],[102,2,0,7],[103,2,0,7],[104,2,0,7],[105,2,0,7],[106,2,0,7],[107,2,0,7],[108,2,0,7],[109,2,0,7],[110,2,0,7],[111,2,0,7],[112,2,0,7],[113,2,0,7],[114,2,0,7],[115,2,0,7],[116,2,0,7],[117,2,0,7],[118,2,0,7],[119,2,0,7],[120,2,0,7],[121,2,0,7],[122,2,0,7],[123,2,0,7],[124,2,0,7],[125,2,0,7],[126,2,0,7],[127,2,0,7]],[]]
[12,[2,2,2,2,4,11],["tiny-small-complement"],[[33,2,0,7],[34,2,0,7],[35,2,0,7],[36,2,0,7],[37,2,0,7],[38,2,0,7],[39,2,0,7],[40,2,0,7],[41,2,0,7],[42,2,0,7],[43,2,0,7],[44,2,0,7],[45,2,0,7],[46,2,0,7],[47,2,0,7],[48,2,0,7],[49,2,0,7],[50,2,0,7],[51,2,0,7],[52,2,0,7],[53,2,0,7],[54,2,0,7],[55,2,0,7],[56,2,0,7],[57,2,0,7],[58,2,0,7],[59,2,0,7],[60,2,0,7],[61,2,0,7],[62,2,0,7],[63,2,0,7]],[]]
[12,[2,2,2,3,3,11],["tiny-small-complement"],[[33,2,0,7],[34,2,0,7],[35,2,0,7],[36,2,0,7],[37,2,0,7],[38,2,0,7],[39,2,0,7],[40,2,0,7],[41,2,0,7],[42,2,0,7],[43,2,0,7],[44,2,0,7],[45,2,0,7],[46,2,0,7],[47,2,0,7],[48,2,0,7],[49,2,0,7],[50,2,0,7],[51,2,0,7],[52,2,0,7],[53,2,0,7],[54,2,0,7],[55,2,0,7],[56,2,0,7],[57,2,0,7],[58,2,0,7],[59,2,0,7],[60,2,0,7],[61,2,0,7],[62,2,0,7],[63,2,0,7]],[]]
[12,[2,2,2,5,5,7],["tiny-small-complement"],[],[]]
[12,[2,2,2,5,11],["tiny-small-complement"],[[17,2,0,7],[18,2,0,7],[19,2,0,7],[20,2,0,7],[21,2,0,7],[22,2,0,7],[23,2,0,7],[24,2,0,7],[25,2,0,7],[26,2,0,7],[27,2,0,7],[28,2,0,7],[29,2,0,7],[30,2,0,7],[31,2,0,7]],[]]
[12,[2,2,3,4,11],["tiny-small-complement"],[[17,2,0,7],[18,2,0,7],[19,2,0,7],[20,2,0,7],[21,2,0,7],[22,2,0,7],[23,2,0,7],[24,2,0,7],[25,2,0,7],[26,2,0,7],[27,2,0,7],[28,2,0,7],[29,2,0,7],[30,2,0,7],[31,2,0,7]],[]]
[12,[2,2,5,6,7],["tiny-small-complement"],[[24,6,0,7]],[]]
[12,[2,2,6,11],["tiny-small-complement"],[[9,2,0,7],[10,2,0,7],[11,2,0,7],[12,2,0,7],[13,2,0,7],[14,2,0,7],[15,2,0,7]],[]]
[12,[2,3,3,3,11],["tiny-small-complement"],[[17,2,0,7],[18,2,0,7],[19,2,0,7],[20,2,0,7],[21,2,0,7],[22,2,0,7],[23,2,0,7],[24,2,0,7],[25,2,0,7],[26,2,0,7],[27,2,0,7],[28,2,0,7],[29,2,0,7],[30,2,0,7],[31,2,0,7]],[]]
[12,[2,3,5,5,7],["tiny-small-complement"],[],[]]
[12,[2,3,5,11],["tiny-small-complement"],[[9,2,0,7],[10,2,0,7],[11,2,0,7],[12,2,0,7],[13,2,0,7],[14,2,0,7],[15,2,0,7]],[]]
[12,[2,4,4,11],["tiny-small-complement"],[[9,2,0,7],[10,2,0,7],[11,2,0,7],[12,2,0,7],[13,2,0,7],[14,2,0,7],[15,2,0,7]],[]]
[12,[2,5,7,7],["tiny-small-complement"],[],[[12,[7,7]]]]
[12,[2,7,11],["tiny-small-complement"],[[5,3,0,7]],[[6,[7,11]],[7,[2,7,11]]]]
[12,[3,3,4,11],["tiny-small-complement"],[[9,2,0,7],[10,2,0,7],[11,2,0,7],[12,2,0,7],[13,2,0,7],[14,2,0,7],[15,2,0,7]],[]]
[12,[3,5,6,7],["tiny-small-complement"],[[12,6,0,7]],[]]
[12,[3,6,11],["tiny-small-complement"],[[5,2,0,7],[6,2,0,7],[7,2,0,7]],[]]
[12,[3,7,10],["parametric-residual"],[[5,5,4,7],[6,6,0,7],[7,6,0,7]],[]]
[12,[4,5,5,7],["tiny-small-complement"],[],[]]
[12,[4,5,11],["tiny-small-complement"],[[5,2,0,7],[6,2,0,7],[7,2,0,7]],[]]
[12,[5,7,8],["tiny-small-complement"],[[6,6,0,7],[7,6,0,7]],[[5,[5,8]]]]
[12,[8,11],["tiny-small-complement"],[],[[3,[8,11]]]]
[13,[2,2,2,2,2,2,2,12],["tiny-small-complement"],[[129,2,0,8],[130,2,0,8],[131,2,0,8],[132,2,0,8],[133,2,0,8],[134,2,0,8],[135,2,0,8],[136,2,0,8],[137,2,0,8],[138,2,0,8],[139,2,0,8],[140,2,0,8],[141,2,0,8],[142,2,0,8],[143,2,0,8],[144,2,0,8],[145,2,0,8],[146,2,0,8],[147,2,0,8],[148,2,0,8],[149,2,0,8],[150,2,0,8],[151,2,0,8],[152,2,0,8],[153,2,0,8],[154,2,0,8],[155,2,0,8],[156,2,0,8],[157,2,0,8],[158,2,0,8],[159,2,0,8],[160,2,0,8],[161,2,0,8],[162,2,0,8],[163,2,0,8],[164,2,0,8],[165,2,0,8],[166,2,0,8],[167,2,0,8],[168,2,0,8],[169,2,0,8],[170,2,0,8],[171,2,0,8],[172,2,0,8],[173,2,0,8],[174,2,0,8],[175,2,0,8],[176,2,0,8],[177,2,0,8],[178,2,0,8],[179,2,0,8],[180,2,0,8],[181,2,0,8],[182,2,0,8],[183,2,0,8],[184,2,0,8],[185,2,0,8],[186,2,0,8],[187,2,0,8],[188,2,0,8],[189,2,0,8],[190,2,0,8],[191,2,0,8],[192,2,0,8],[193,2,0,8],[194,2,0,8],[195,2,0,8],[196,2,0,8],[197,2,0,8],[198,2,0,8],[199,2,0,8],[200,2,0,8],[201,2,0,8],[202,2,0,8],[203,2,0,8],[204,2,0,8],[205,2,0,8],[206,2,0,8],[207,2,0,8],[208,2,0,8],[209,2,0,8],[210,2,0,8],[211,2,0,8],[212,2,0,8],[213,2,0,8],[214,2,0,8],[215,2,0,8],[216,2,0,8],[217,2,0,8],[218,2,0,8],[219,2,0,8],[220,2,0,8],[221,2,0,8],[222,2,0,8],[223,2,0,8],[224,2,0,8],[225,2,0,8],[226,2,0,8],[227,2,0,8],[228,2,0,8],[229,2,0,8],[230,2,0,8],[231,2,0,8],[232,2,0,8],[233,2,0,8],[234,2,0,8],[235,2,0,8],[236,2,0,8],[237,2,0,8],[238,2,0,8],[239,2,0,8],[240,2,0,8],[241,2,0,8],[242,2,0,8],[243,2,0,8],[244,2,0,8],[245,2,0,8],[246,2,0,8],[247,2,0,8],[248,2,0,8],[249,2,0,8],[250,2,0,8],[251,2,0,8],[252,2,0,8],[253,2,0,8],[254,2,0,8],[255,2,0,8]],[]]
[13,[2,2,2,2,2,2,3,11],["tiny-small-complement"],[[192,2,0,8]],[]]
[13,[2,2,2,2,2,3,3,10],["tiny-small-complement"],[],[]]
[13,[2,2,2,2,2,3,12],["tiny-small-complement"],[[65,2,0,8],[66,2,0,8],[67,2,0,8],[68,2,0,8],[69,2,0,8],[70,2,0,8],[71,2,0,8],[72,2,0,8],[73,2,0,8],[74,2,0,8],[75,2,0,8],[76,2,0,8],[77,2,0,8],[78,2,0,8],[79,2,0,8],[80,2,0,8],[81,2,0,8],[82,2,0,8],[83,2,0,8],[84,2,0,8],[85,2,0,8],[86,2,0,8],[87,2,0,8],[88,2,0,8],[89,2,0,8],[90,2,0,8],[91,2,0,8],[92,2,0,8],[93,2,0,8],[94,2,0,8],[95,2,0,8],[96,2,0,8],[97,2,0,8],[98,2,0,8],[99,2,0,8],[100,2,0,8],[101,2,0,8],[102,2,0,8],[103,2,0,8],[104,2,0,8],[105,2,0,8],[106,2,0,8],[107,2,0,8],[108,2,0,8],[109,2,0,8],[110,2,0,8],[111,2,0,8],[112,2,0,8],[113,2,0,8],[114,2,0,8],[115,2,0,8],[116,2,0,8],[117,2,0,8],[118,2,0,8],[119,2,0,8],[120,2,0,8],[121,2,0,8],[122,2,0,8],[123,2,0,8],[124,2,0,8],[125,2,0,8],[126,2,0,8],[127,2,0,8]],[]]
[13,[2,2,2,2,2,4,11],["tiny-small-complement"],[[96,4,64,8]],[]]
[13,[2,2,2,2,3,3,11],["tiny-small-complement"],[[80,6,64,8],[96,6,64,8],[112,6,64,8]],[]]
[13,[2,2,2,2,3,4,10],["tiny-small-complement"],[[96,4,64,8]],[]]
[13,[2,2,2,2,4,4,9],["tiny-small-complement"],[],[]]
[13,[2,2,2,2,4,12],["tiny-small-complement"],[[33,2,0,8],[34,2,0,8],[35,2,0,8],[36,2,0,8],[37,2,0,8],[38,2,0,8],[39,2,0,8],[40,2,0,8],[41,2,0,8],[42,2,0,8],[43,2,0,8],[44,2,0,8],[45,2,0,8],[46,2,0,8],[47,2,0,8],[48,2,0,8],[49,2,0,8],[50,2,0,8],[51,2,0,8],[52,2,0,8],[53,2,0,8],[54,2,0,8],[55,2,0,8],[56,2,0,8],[57,2,0,8],[58,2,0,8],[59,2,0,8],[60,2,0,8],[61,2,0,8],[62,2,0,8],[63,2,0,8]],[]]
[13,[2,2,2,2,5,11],["tiny-small-complement"],[[48,6,32,8]],[]]
[13,[2,2,2,3,3,3,10],["tiny-small-complement"],[],[]]
[13,[2,2,2,3,3,12],["tiny-small-complement"],[[33,2,0,8],[34,2,0,8],[35,2,0,8],[36,2,0,8],[37,2,0,8],[38,2,0,8],[39,2,0,8],[40,2,0,8],[41,2,0,8],[42,2,0,8],[43,2,0,8],[44,2,0,8],[45,2,0,8],[46,2,0,8],[47,2,0,8],[48,2,0,8],[49,2,0,8],[50,2,0,8],[51,2,0,8],[52,2,0,8],[53,2,0,8],[54,2,0,8],[55,2,0,8],[56,2,0,8],[57,2,0,8],[58,2,0,8],[59,2,0,8],[60,2,0,8],[61,2,0,8],[62,2,0,8],[63,2,0,8]],[]]
[13,[2,2,2,3,4,11],["tiny-small-complement"],[[40,5,32,8],[48,6,32,8],[56,5,32,8]],[]]
[13,[2,2,2,3,5,10],["tiny-small-complement"],[[48,4,32,8]],[]]
[13,[2,2,2,4,5,9],["tiny-small-complement"],[[48,5,0,8]],[]]
[13,[2,2,2,5,5,8],["tiny-small-complement"],[],[]]
[13,[2,2,2,5,12],["tiny-small-complement"],[[17,2,0,8],[18,2,0,8],[19,2,0,8],[20,2,0,8],[21,2,0,8],[22,2,0,8],[23,2,0,8],[24,2,0,8],[25,2,0,8],[26,2,0,8],[27,2,0,8],[28,2,0,8],[29,2,0,8],[30,2,0,8],[31,2,0,8]],[]]
[13,[2,2,2,6,11],["tiny-small-complement"],[[24,5,16,8]],[]]
[13,[2,2,3,3,3,11],["tiny-small-complement"],[[36,6,32,8],[40,6,32,8],[44,6,32,8],[48,6,32,8],[52,6,32,8],[56,6,32,8],[60,6,32,8]],[]]
[13,[2,2,3,3,4,10],["tiny-small-complement"],[[48,4,32,8]],[]]
[13,[2,2,3,4,4,9],["tiny-small-complement"],[],[]]
[13,[2,2,3,4,12],["tiny-small-complement"],[[17,2,0,8],[18,2,0,8],[19,2,0,8],[20,2,0,8],[21,2,0,8],[22,2,0,8],[23,2,0,8],[24,2,0,8],[25,2,0,8],[26,2,0,8],[27,2,0,8],[28,2,0,8],[29,2,0,8],[30,2,0,8],[31,2,0,8]],[]]
[13,[2,2,3,5,11],["tiny-small-complement"],[[24,6,16,8],[28,6,16,8]],[[20,[3,11]]]]
[13,[2,2,3,6,10],["tiny-small-complement"],[[24,3,16,8]],[]]
[13,[2,2,4,4,11],["tiny-small-complement"],[[20,5,16,8],[24,5,16,8],[28,5,16,8]],[]]
[13,[2,2,4,6,9],["tiny-small-complement"],[[24,3,16,8]],[]]
[13,[2,2,5,6,8],["tiny-small-complement"],[[24,4,0,8]],[]]
[13,[2,2,6,6,7],["tiny-small-complement"],[],[]]
[13,[2,2,6,12],["tiny-small-complement"],[[9,2,0,8],[10,2,0,8],[11,2,0,8],[12,2,0,8],[13,2,0,8],[14,2,0,8],[15,2,0,8]],[]]
[13,[2,2,7,11],["tiny-small-complement"],[],[[12,[7,11]]]]
[13,[2,3,3,3,3,10],["tiny-small-complement"],[],[]]
[13,[2,3,3,3,12],["tiny-small-complement"],[[17,2,0,8],[18,2,0,8],[19,2,0,8],[20,2,0,8],[21,2,0,8],[22,2,0,8],[23,2,0,8],[24,2,0,8],[25,2,0,8],[26,2,0,8],[27,2,0,8],[28,2,0,8],[29,2,0,8],[30,2,0,8],[31,2,0,8]],[]]
[13,[2,3,3,4,11],["tiny-small-complement"],[[18,6,16,8],[20,6,16,8],[22,6,16,8],[24,6,16,8],[26,6,16,8],[28,6,16,8],[30,6,16,8]],[]]
[13,[2,3,3,5,10],["tiny-small-complement"],[[24,4,16,8]],[]]
[13,[2,3,4,4,10],["tiny-small-complement"],[[20,6,0,8],[24,6,0,8],[28,6,0,8]],[]]
[13,[2,3,4,5,9],["tiny-small-complement"],[],[[24,[5,9]]]]
[13,[2,3,5,5,8],["tiny-small-complement"],[],[]]
[13,[2,3,5,12],["tiny-small-complement"],[[9,2,0,8],[10,2,0,8],[11,2,0,8],[12,2,0,8],[13,2,0,8],[14,2,0,8],[15,2,0,8]],[]]
[13,[2,3,6,11],["tiny-small-complement"],[[10,6,8,8],[12,6,8,8],[14,6,8,8]],[]]
[13,[2,3,7,10],["tiny-small-complement"],[],[[12,[7,10]]]]
[13,[2,4,4,4,9],["tiny-small-complement"],[],[]]
[13,[2,4,4,12],["tiny-small-complement"],[[9,2,0,8],[10,2,0,8],[11,2,0,8],[12,2,0,8],[13,2,0,8],[14,2,0,8],[15,2,0,8]],[]]
[13,[2,4,5,11],["tiny-small-complement"],[[10,4,8,8],[12,6,8,8],[14,6,8,8]],[]]
[13,[2,4,6,10],["parametric-residual"],[[10,4,8,8],[12,6,0,8],[14,4,8,8]],[]]
[13,[2,4,7,9],["tiny-small-complement"],[[12,3,8,8]],[]]
[13,[2,5,7,8],["tiny-small-complement"],[[12,4,4,8]],[]]
[13,[2,6,7,7],["tiny-small-complement"],[],[[12,[7,7]]]]
[13,[2,7,12],["parametric-residual","tiny-small-complement"],[[5,3,0,8],[6,2,2,8],[7,2,2,8]],[]]
[13,[2,8,11],["tiny-small-complement"],[[6,6,4,8]],[]]
[13,[3,3,3,4,10],["tiny-small-complement"],[[24,4,16,8]],[]]
[13,[3,3,4,4,9],["tiny-small-complement"],[],[]]
[13,[3,3,4,12],["tiny-small-complement"],[[9,2,0,8],[10,2,0,8],[11,2,0,8],[12,2,0,8],[13,2,0,8],[14,2,0,8],[15,2,0,8]],[]]
[13,[3,3,6,10],["tiny-small-complement"],[[12,3,8,8]],[]]
[13,[3,4,5,10],["tiny-small-complement"],[[10,4,8,8],[14,4,8,8]],[[12,[5,10]]]]
[13,[3,4,6,9],["tiny-small-complement"],[[12,3,8,8]],[]]
[13,[3,5,6,8],["tiny-small-complement"],[[12,4,0,8]],[]]
[13,[3,6,6,7],["tiny-small-complement"],[],[]]
[13,[3,6,12],["tiny-small-complement"],[[5,2,0,8],[6,2,0,8],[7,2,0,8]],[]]
[13,[3,8,10],["parametric-residual","tiny-small-complement"],[[6,4,4,8]],[]]
[13,[4,4,5,9],["tiny-small-complement"],[[12,5,0,8]],[]]
[13,[4,5,5,8],["tiny-small-complement"],[],[]]
[13,[4,5,12],["tiny-small-complement"],[[5,2,0,8],[6,2,0,8],[7,2,0,8]],[]]
[13,[4,8,9],["tiny-small-complement"],[[6,3,4,8]],[]]
[13,[5,8,8],["tiny-small-complement"],[[6,7,2,8]],[]]
[13,[6,7,8],["tiny-small-complement"],[[5,3,0,8],[6,4,2,8],[7,3,0,8]],[]]
[13,[8,12],["tiny-small-complement"],[],[[3,[8,12]]]]
[14,[2,2,2,2,2,2,2,13],["tiny-small-complement"],[[129,2,0,9],[130,2,0,9],[131,2,0,9],[132,2,0,9],[133,2,0,9],[134,2,0,9],[135,2,0,9],[136,2,0,9],[137,2,0,9],[138,2,0,9],[139,2,0,9],[140,2,0,9],[141,2,0,9],[142,2,0,9],[143,2,0,9],[144,2,0,9],[145,2,0,9],[146,2,0,9],[147,2,0,9],[148,2,0,9],[149,2,0,9],[150,2,0,9],[151,2,0,9],[152,2,0,9],[153,2,0,9],[154,2,0,9],[155,2,0,9],[156,2,0,9],[157,2,0,9],[158,2,0,9],[159,2,0,9],[160,2,0,9],[161,2,0,9],[162,2,0,9],[163,2,0,9],[164,2,0,9],[165,2,0,9],[166,2,0,9],[167,2,0,9],[168,2,0,9],[169,2,0,9],[170,2,0,9],[171,2,0,9],[172,2,0,9],[173,2,0,9],[174,2,0,9],[175,2,0,9],[176,2,0,9],[177,2,0,9],[178,2,0,9],[179,2,0,9],[180,2,0,9],[181,2,0,9],[182,2,0,9],[183,2,0,9],[184,2,0,9],[185,2,0,9],[186,2,0,9],[187,2,0,9],[188,2,0,9],[189,2,0,9],[190,2,0,9],[191,2,0,9],[192,2,0,9],[193,2,0,9],[194,2,0,9],[195,2,0,9],[196,2,0,9],[197,2,0,9],[198,2,0,9],[199,2,0,9],[200,2,0,9],[201,2,0,9],[202,2,0,9],[203,2,0,9],[204,2,0,9],[205,2,0,9],[206,2,0,9],[207,2,0,9],[208,2,0,9],[209,2,0,9],[210,2,0,9],[211,2,0,9],[212,2,0,9],[213,2,0,9],[214,2,0,9],[215,2,0,9],[216,2,0,9],[217,2,0,9],[218,2,0,9],[219,2,0,9],[220,2,0,9],[221,2,0,9],[222,2,0,9],[223,2,0,9],[224,2,0,9],[225,2,0,9],[226,2,0,9],[227,2,0,9],[228,2,0,9],[229,2,0,9],[230,2,0,9],[231,2,0,9],[232,2,0,9],[233,2,0,9],[234,2,0,9],[235,2,0,9],[236,2,0,9],[237,2,0,9],[238,2,0,9],[239,2,0,9],[240,2,0,9],[241,2,0,9],[242,2,0,9],[243,2,0,9],[244,2,0,9],[245,2,0,9],[246,2,0,9],[247,2,0,9],[248,2,0,9],[249,2,0,9],[250,2,0,9],[251,2,0,9],[252,2,0,9],[253,2,0,9],[254,2,0,9],[255,2,0,9]],[]]
[14,[2,2,2,2,2,3,3,11],["tiny-small-complement"],[],[]]
[14,[2,2,2,2,2,3,13],["tiny-small-complement"],[[65,2,0,9],[66,2,0,9],[67,2,0,9],[68,2,0,9],[69,2,0,9],[70,2,0,9],[71,2,0,9],[72,2,0,9],[73,2,0,9],[74,2,0,9],[75,2,0,9],[76,2,0,9],[77,2,0,9],[78,2,0,9],[79,2,0,9],[80,2,0,9],[81,2,0,9],[82,2,0,9],[83,2,0,9],[84,2,0,9],[85,2,0,9],[86,2,0,9],[87,2,0,9],[88,2,0,9],[89,2,0,9],[90,2,0,9],[91,2,0,9],[92,2,0,9],[93,2,0,9],[94,2,0,9],[95,2,0,9],[96,2,0,9],[97,2,0,9],[98,2,0,9],[99,2,0,9],[100,2,0,9],[101,2,0,9],[102,2,0,9],[103,2,0,9],[104,2,0,9],[105,2,0,9],[106,2,0,9],[107,2,0,9],[108,2,0,9],[109,2,0,9],[110,2,0,9],[111,2,0,9],[112,2,0,9],[113,2,0,9],[114,2,0,9],[115,2,0,9],[116,2,0,9],[117,2,0,9],[118,2,0,9],[119,2,0,9],[120,2,0,9],[121,2,0,9],[122,2,0,9],[123,2,0,9],[124,2,0,9],[125,2,0,9],[126,2,0,9],[127,2,0,9]],[]]
[14,[2,2,2,2,3,4,11],["tiny-small-complement"],[[96,6,0,9]],[]]
[14,[2,2,2,2,4,13],["tiny-small-complement"],[[33,2,0,9],[34,2,0,9],[35,2,0,9],[36,2,0,9],[37,2,0,9],[38,2,0,9],[39,2,0,9],[40,2,0,9],[41,2,0,9],[42,2,0,9],[43,2,0,9],[44,2,0,9],[45,2,0,9],[46,2,0,9],[47,2,0,9],[48,2,0,9],[49,2,0,9],[50,2,0,9],[51,2,0,9],[52,2,0,9],[53,2,0,9],[54,2,0,9],[55,2,0,9],[56,2,0,9],[57,2,0,9],[58,2,0,9],[59,2,0,9],[60,2,0,9],[61,2,0,9],[62,2,0,9],[63,2,0,9]],[]]
[14,[2,2,2,3,3,3,11],["tiny-small-complement"],[],[]]
[14,[2,2,2,3,3,13],["tiny-small-complement"],[[33,2,0,9],[34,2,0,9],[35,2,0,9],[36,2,0,9],[37,2,0,9],[38,2,0,9],[39,2,0,9],[40,2,0,9],[41,2,0,9],[42,2,0,9],[43,2,0,9],[44,2,0,9],[45,2,0,9],[46,2,0,9],[47,2,0,9],[48,2,0,9],[49,2,0,9],[50,2,0,9],[51,2,0,9],[52,2,0,9],[53,2,0,9],[54,2,0,9],[55,2,0,9],[56,2,0,9],[57,2,0,9],[58,2,0,9],[59,2,0,9],[60,2,0,9],[61,2,0,9],[62,2,0,9],[63,2,0,9]],[]]
[14,[2,2,2,3,5,11],["tiny-small-complement"],[[48,4,32,9]],[]]
[14,[2,2,2,5,5,9],["tiny-small-complement"],[],[]]
[14,[2,2,2,5,13],["tiny-small-complement"],[[17,2,0,9],[18,2,0,9],[19,2,0,9],[20,2,0,9],[21,2,0,9],[22,2,0,9],[23,2,0,9],[24,2,0,9],[25,2,0,9],[26,2,0,9],[27,2,0,9],[28,2,0,9],[29,2,0,9],[30,2,0,9],[31,2,0,9]],[]]
[14,[2,2,3,3,4,11],["tiny-small-complement"],[[48,6,0,9]],[]]
[14,[2,2,3,4,13],["tiny-small-complement"],[[17,2,0,9],[18,2,0,9],[19,2,0,9],[20,2,0,9],[21,2,0,9],[22,2,0,9],[23,2,0,9],[24,2,0,9],[25,2,0,9],[26,2,0,9],[27,2,0,9],[28,2,0,9],[29,2,0,9],[30,2,0,9],[31,2,0,9]],[]]
[14,[2,2,3,6,11],["tiny-small-complement"],[[24,4,16,9]],[]]
[14,[2,2,5,6,9],["tiny-small-complement"],[[24,4,0,9]],[]]
[14,[2,2,6,13],["tiny-small-complement"],[[9,2,0,9],[10,2,0,9],[11,2,0,9],[12,2,0,9],[13,2,0,9],[14,2,0,9],[15,2,0,9]],[]]
[14,[2,3,3,3,3,11],["tiny-small-complement"],[],[]]
[14,[2,3,3,3,13],["tiny-small-complement"],[[17,2,0,9],[18,2,0,9],[19,2,0,9],[20,2,0,9],[21,2,0,9],[22,2,0,9],[23,2,0,9],[24,2,0,9],[25,2,0,9],[26,2,0,9],[27,2,0,9],[28,2,0,9],[29,2,0,9],[30,2,0,9],[31,2,0,9]],[]]
[14,[2,3,3,5,11],["tiny-small-complement"],[[24,4,16,9]],[]]
[14,[2,3,4,4,11],["tiny-small-complement"],[[20,6,0,9],[24,6,0,9],[28,6,0,9]],[]]
[14,[2,3,5,5,9],["tiny-small-complement"],[],[]]
[14,[2,3,5,13],["tiny-small-complement"],[[9,2,0,9],[10,2,0,9],[11,2,0,9],[12,2,0,9],[13,2,0,9],[14,2,0,9],[15,2,0,9]],[]]
[14,[2,3,7,11],["tiny-small-complement"],[[12,6,0,9]],[]]
[14,[2,4,4,13],["tiny-small-complement"],[[9,2,0,9],[10,2,0,9],[11,2,0,9],[12,2,0,9],[13,2,0,9],[14,2,0,9],[15,2,0,9]],[]]
[14,[2,5,7,9],["tiny-small-complement"],[[12,4,0,9]],[]]
[14,[2,7,13],["tiny-small-complement"],[[5,2,0,9],[6,2,0,9],[7,2,0,9]],[]]
[14,[3,3,3,4,11],["tiny-small-complement"],[[24,6,0,9]],[]]
[14,[3,3,4,13],["tiny-small-complement"],[[9,2,0,9],[10,2,0,9],[11,2,0,9],[12,2,0,9],[13,2,0,9],[14,2,0,9],[15,2,0,9]],[]]
[14,[3,3,6,11],["tiny-small-complement"],[[12,4,8,9]],[]]
[14,[3,4,5,11],["tiny-small-complement"],[[12,6,4,9],[14,6,4,9]],[[10,[4,11]]]]
[14,[3,5,6,9],["tiny-small-complement"],[[12,4,0,9]],[]]
[14,[3,6,13],["tiny-small-complement"],[[5,2,0,9],[6,2,0,9],[7,2,0,9]],[]]
[14,[3,8,11],["tiny-small-complement"],[],[[6,[8,11]]]]
[14,[4,5,5,9],["tiny-small-complement"],[],[]]
[14,[4,5,13],["tiny-small-complement"],[[5,2,0,9],[6,2,0,9],[7,2,0,9]],[]]
[14,[5,6,11],["parametric-residual"],[[5,4,4,9],[6,4,4,9],[7,4,4,9]],[]]
[14,[5,8,9],["tiny-small-complement"],[[6,4,2,9]],[]]
[14,[8,13],["tiny-small-complement"],[],[[3,[8,13]]]]
[15,[2,2,2,2,2,2,2,2,13],["tiny-small-complement"],[],[]]
[15,[2,2,2,2,2,2,2,14],["tiny-small-complement"],[[129,2,0,10],[130,2,0,10],[131,2,0,10],[132,2,0,10],[133,2,0,10],[134,2,0,10],[135,2,0,10],[136,2,0,10],[137,2,0,10],[138,2,0,10],[139,2,0,10],[140,2,0,10],[141,2,0,10],[142,2,0,10],[143,2,0,10],[144,2,0,10],[145,2,0,10],[146,2,0,10],[147,2,0,10],[148,2,0,10],[149,2,0,10],[150,2,0,10],[151,2,0,10],[152,2,0,10],[153,2,0,10],[154,2,0,10],[155,2,0,10],[156,2,0,10],[157,2,0,10],[158,2,0,10],[159,2,0,10],[160,2,0,10],[161,2,0,10],[162,2,0,10],[163,2,0,10],[164,2,0,10],[165,2,0,10],[166,2,0,10],[167,2,0,10],[168,2,0,10],[169,2,0,10],[170,2,0,10],[171,2,0,10],[172,2,0,10],[173,2,0,10],[174,2,0,10],[175,2,0,10],[176,2,0,10],[177,2,0,10],[178,2,0,10],[179,2,0,10],[180,2,0,10],[181,2,0,10],[182,2,0,10],[183,2,0,10],[184,2,0,10],[185,2,0,10],[186,2,0,10],[187,2,0,10],[188,2,0,10],[189,2,0,10],[190,2,0,10],[191,2,0,10],[192,2,0,10],[193,2,0,10],[194,2,0,10],[195,2,0,10],[196,2,0,10],[197,2,0,10],[198,2,0,10],[199,2,0,10],[200,2,0,10],[201,2,0,10],[202,2,0,10],[203,2,0,10],[204,2,0,10],[205,2,0,10],[206,2,0,10],[207,2,0,10],[208,2,0,10],[209,2,0,10],[210,2,0,10],[211,2,0,10],[212,2,0,10],[213,2,0,10],[214,2,0,10],[215,2,0,10],[216,2,0,10],[217,2,0,10],[218,2,0,10],[219,2,0,10],[220,2,0,10],[221,2,0,10],[222,2,0,10],[223,2,0,10],[224,2,0,10],[225,2,0,10],[226,2,0,10],[227,2,0,10],[228,2,0,10],[229,2,0,10],[230,2,0,10],[231,2,0,10],[232,2,0,10],[233,2,0,10],[234,2,0,10],[235,2,0,10],[236,2,0,10],[237,2,0,10],[238,2,0,10],[239,2,0,10],[240,2,0,10],[241,2,0,10],[242,2,0,10],[243,2,0,10],[244,2,0,10],[245,2,0,10],[246,2,0,10],[247,2,0,10],[248,2,0,10],[249,2,0,10],[250,2,0,10],[251,2,0,10],[252,2,0,10],[253,2,0,10],[254,2,0,10],[255,2,0,10]],[]]
[15,[2,2,2,2,2,2,3,13],["tiny-small-complement"],[[192,6,128,10]],[]]
[15,[2,2,2,2,2,3,14],["tiny-small-complement"],[[65,2,0,10],[66,2,0,10],[67,2,0,10],[68,2,0,10],[69,2,0,10],[70,2,0,10],[71,2,0,10],[72,2,0,10],[73,2,0,10],[74,2,0,10],[75,2,0,10],[76,2,0,10],[77,2,0,10],[78,2,0,10],[79,2,0,10],[80,2,0,10],[81,2,0,10],[82,2,0,10],[83,2,0,10],[84,2,0,10],[85,2,0,10],[86,2,0,10],[87,2,0,10],[88,2,0,10],[89,2,0,10],[90,2,0,10],[91,2,0,10],[92,2,0,10],[93,2,0,10],[94,2,0,10],[95,2,0,10],[96,2,0,10],[97,2,0,10],[98,2,0,10],[99,2,0,10],[100,2,0,10],[101,2,0,10],[102,2,0,10],[103,2,0,10],[104,2,0,10],[105,2,0,10],[106,2,0,10],[107,2,0,10],[108,2,0,10],[109,2,0,10],[110,2,0,10],[111,2,0,10],[112,2,0,10],[113,2,0,10],[114,2,0,10],[115,2,0,10],[116,2,0,10],[117,2,0,10],[118,2,0,10],[119,2,0,10],[120,2,0,10],[121,2,0,10],[122,2,0,10],[123,2,0,10],[124,2,0,10],[125,2,0,10],[126,2,0,10],[127,2,0,10]],[]]
[15,[2,2,2,2,2,4,13],["tiny-small-complement"],[[96,5,64,10]],[]]
[15,[2,2,2,2,3,3,13],["tiny-small-complement"],[[80,6,64,10],[96,6,64,10],[112,6,64,10]],[]]
[15,[2,2,2,2,4,4,11],["tiny-small-complement"],[],[]]
[15,[2,2,2,2,4,14],["tiny-small-complement"],[[33,2,0,10],[34,2,0,10],[35,2,0,10],[36,2,0,10],[37,2,0,10],[38,2,0,10],[39,2,0,10],[40,2,0,10],[41,2,0,10],[42,2,0,10],[43,2,0,10],[44,2,0,10],[45,2,0,10],[46,2,0,10],[47,2,0,10],[48,2,0,10],[49,2,0,10],[50,2,0,10],[51,2,0,10],[52,2,0,10],[53,2,0,10],[54,2,0,10],[55,2,0,10],[56,2,0,10],[57,2,0,10],[58,2,0,10],[59,2,0,10],[60,2,0,10],[61,2,0,10],[62,2,0,10],[63,2,0,10]],[]]
[15,[2,2,2,2,5,13],["tiny-small-complement"],[[48,7,32,10]],[]]
[15,[2,2,2,3,3,14],["tiny-small-complement"],[[33,2,0,10],[34,2,0,10],[35,2,0,10],[36,2,0,10],[37,2,0,10],[38,2,0,10],[39,2,0,10],[40,2,0,10],[41,2,0,10],[42,2,0,10],[43,2,0,10],[44,2,0,10],[45,2,0,10],[46,2,0,10],[47,2,0,10],[48,2,0,10],[49,2,0,10],[50,2,0,10],[51,2,0,10],[52,2,0,10],[53,2,0,10],[54,2,0,10],[55,2,0,10],[56,2,0,10],[57,2,0,10],[58,2,0,10],[59,2,0,10],[60,2,0,10],[61,2,0,10],[62,2,0,10],[63,2,0,10]],[]]
[15,[2,2,2,3,4,13],["tiny-small-complement"],[[40,6,32,10],[48,6,32,10],[56,6,32,10]],[]]
[15,[2,2,2,4,5,11],["tiny-small-complement"],[[48,5,0,10]],[]]
[15,[2,2,2,5,14],["tiny-small-complement"],[[17,2,0,10],[18,2,0,10],[19,2,0,10],[20,2,0,10],[21,2,0,10],[22,2,0,10],[23,2,0,10],[24,2,0,10],[25,2,0,10],[26,2,0,10],[27,2,0,10],[28,2,0,10],[29,2,0,10],[30,2,0,10],[31,2,0,10]],[]]
[15,[2,2,2,6,13],["tiny-small-complement"],[[24,6,16,10]],[]]
[15,[2,2,3,3,3,13],["tiny-small-complement"],[[36,6,32,10],[40,6,32,10],[44,6,32,10],[48,6,32,10],[52,6,32,10],[56,6,32,10],[60,6,32,10]],[]]
[15,[2,2,3,4,4,11],["tiny-small-complement"],[],[]]
[15,[2,2,3,4,14],["tiny-small-complement"],[[17,2,0,10],[18,2,0,10],[19,2,0,10],[20,2,0,10],[21,2,0,10],[22,2,0,10],[23,2,0,10],[24,2,0,10],[25,2,0,10],[26,2,0,10],[27,2,0,10],[28,2,0,10],[29,2,0,10],[30,2,0,10],[31,2,0,10]],[]]
[15,[2,2,3,5,13],["tiny-small-complement"],[[20,7,16,10],[24,7,16,10],[28,7,16,10]],[]]
[15,[2,2,4,4,13],["tiny-small-complement"],[[20,5,16,10],[24,5,16,10],[28,5,16,10]],[]]
[15,[2,2,4,6,11],["tiny-small-complement"],[[24,5,0,10]],[]]
[15,[2,2,6,14],["tiny-small-complement"],[[9,2,0,10],[10,2,0,10],[11,2,0,10],[12,2,0,10],[13,2,0,10],[14,2,0,10],[15,2,0,10]],[]]
[15,[2,2,7,13],["tiny-small-complement"],[],[[12,[7,13]]]]
[15,[2,3,3,3,14],["tiny-small-complement"],[[17,2,0,10],[18,2,0,10],[19,2,0,10],[20,2,0,10],[21,2,0,10],[22,2,0,10],[23,2,0,10],[24,2,0,10],[25,2,0,10],[26,2,0,10],[27,2,0,10],[28,2,0,10],[29,2,0,10],[30,2,0,10],[31,2,0,10]],[]]
[15,[2,3,3,4,13],["tiny-small-complement"],[[18,6,16,10],[20,6,16,10],[22,6,16,10],[24,6,16,10],[26,6,16,10],[28,6,16,10],[30,6,16,10]],[]]
[15,[2,3,4,5,11],["tiny-small-complement"],[[24,5,0,10]],[]]
[15,[2,3,5,14],["tiny-small-complement"],[[9,2,0,10],[10,2,0,10],[11,2,0,10],[12,2,0,10],[13,2,0,10],[14,2,0,10],[15,2,0,10]],[]]
[15,[2,3,6,13],["tiny-small-complement"],[[10,6,8,10],[12,6,8,10],[14,6,8,10]],[]]
[15,[2,4,4,4,11],["tiny-small-complement"],[],[]]
[15,[2,4,4,14],["tiny-small-complement"],[[9,2,0,10],[10,2,0,10],[11,2,0,10],[12,2,0,10],[13,2,0,10],[14,2,0,10],[15,2,0,10]],[]]
[15,[2,4,5,13],["tiny-small-complement"],[[10,5,8,10],[12,7,8,10],[14,7,8,10]],[]]
[15,[2,4,7,11],["tiny-small-complement"],[[12,3,8,10]],[]]
[15,[2,7,7,8],["tiny-small-complement"],[],[]]
[15,[2,7,14],["tiny-small-complement"],[[5,2,0,10],[6,2,0,10],[7,2,0,10]],[]]
[15,[2,8,13],["tiny-small-complement"],[[6,7,4,10]],[]]
[15,[3,3,4,4,11],["tiny-small-complement"],[],[]]
[15,[3,3,4,14],["tiny-small-complement"],[[9,2,0,10],[10,2,0,10],[11,2,0,10],[12,2,0,10],[13,2,0,10],[14,2,0,10],[15,2,0,10]],[]]
[15,[3,4,6,11],["tiny-small-complement"],[[12,5,0,10]],[]]
[15,[3,6,14],["tiny-small-complement"],[[5,2,0,10],[6,2,0,10],[7,2,0,10]],[]]
[15,[4,4,5,11],["tiny-small-complement"],[[12,5,0,10]],[]]
[15,[4,5,14],["tiny-small-complement"],[[5,2,0,10],[6,2,0,10],[7,2,0,10]],[]]
[15,[4,8,11],["tiny-small-complement"],[[6,3,4,10]],[]]
[15,[7,8,8],["tiny-small-complement"],[[6,8,2,10]],[]]
[15,[8,14],["parametric-residual","tiny-small-complement"],[[3,2,1,10]],[]]
[16,[2,2,2,2,2,2,2,15],["tiny-small-complement"],[[129,2,0,11],[130,2,0,11],[131,2,0,11],[132,2,0,11],[133,2,0,11],[134,2,0,11],[135,2,0,11],[136,2,0,11],[137,2,0,11],[138,2,0,11],[139,2,0,11],[140,2,0,11],[141,2,0,11],[142,2,0,11],[143,2,0,11],[144,2,0,11],[145,2,0,11],[146,2,0,11],[147,2,0,11],[148,2,0,11],[149,2,0,11],[150,2,0,11],[151,2,0,11],[152,2,0,11],[153,2,0,11],[154,2,0,11],[155,2,0,11],[156,2,0,11],[157,2,0,11],[158,2,0,11],[159,2,0,11],[160,2,0,11],[161,2,0,11],[162,2,0,11],[163,2,0,11],[164,2,0,11],[165,2,0,11],[166,2,0,11],[167,2,0,11],[168,2,0,11],[169,2,0,11],[170,2,0,11],[171,2,0,11],[172,2,0,11],[173,2,0,11],[174,2,0,11],[175,2,0,11],[176,2,0,11],[177,2,0,11],[178,2,0,11],[179,2,0,11],[180,2,0,11],[181,2,0,11],[182,2,0,11],[183,2,0,11],[184,2,0,11],[185,2,0,11],[186,2,0,11],[187,2,0,11],[188,2,0,11],[189,2,0,11],[190,2,0,11],[191,2,0,11],[192,2,0,11],[193,2,0,11],[194,2,0,11],[195,2,0,11],[196,2,0,11],[197,2,0,11],[198,2,0,11],[199,2,0,11],[200,2,0,11],[201,2,0,11],[202,2,0,11],[203,2,0,11],[204,2,0,11],[205,2,0,11],[206,2,0,11],[207,2,0,11],[208,2,0,11],[209,2,0,11],[210,2,0,11],[211,2,0,11],[212,2,0,11],[213,2,0,11],[214,2,0,11],[215,2,0,11],[216,2,0,11],[217,2,0,11],[218,2,0,11],[219,2,0,11],[220,2,0,11],[221,2,0,11],[222,2,0,11],[223,2,0,11],[224,2,0,11],[225,2,0,11],[226,2,0,11],[227,2,0,11],[228,2,0,11],[229,2,0,11],[230,2,0,11],[231,2,0,11],[232,2,0,11],[233,2,0,11],[234,2,0,11],[235,2,0,11],[236,2,0,11],[237,2,0,11],[238,2,0,11],[239,2,0,11],[240,2,0,11],[241,2,0,11],[242,2,0,11],[243,2,0,11],[244,2,0,11],[245,2,0,11],[246,2,0,11],[247,2,0,11],[248,2,0,11],[249,2,0,11],[250,2,0,11],[251,2,0,11],[252,2,0,11],[253,2,0,11],[254,2,0,11],[255,2,0,11]],[]]
[16,[2,2,2,2,2,3,3,13],["tiny-small-complement"],[],[]]
[16,[2,2,2,2,2,3,15],["tiny-small-complement"],[[65,2,0,11],[66,2,0,11],[67,2,0,11],[68,2,0,11],[69,2,0,11],[70,2,0,11],[71,2,0,11],[72,2,0,11],[73,2,0,11],[74,2,0,11],[75,2,0,11],[76,2,0,11],[77,2,0,11],[78,2,0,11],[79,2,0,11],[80,2,0,11],[81,2,0,11],[82,2,0,11],[83,2,0,11],[84,2,0,11],[85,2,0,11],[86,2,0,11],[87,2,0,11],[88,2,0,11],[89,2,0,11],[90,2,0,11],[91,2,0,11],[92,2,0,11],[93,2,0,11],[94,2,0,11],[95,2,0,11],[96,2,0,11],[97,2,0,11],[98,2,0,11],[99,2,0,11],[100,2,0,11],[101,2,0,11],[102,2,0,11],[103,2,0,11],[104,2,0,11],[105,2,0,11],[106,2,0,11],[107,2,0,11],[108,2,0,11],[109,2,0,11],[110,2,0,11],[111,2,0,11],[112,2,0,11],[113,2,0,11],[114,2,0,11],[115,2,0,11],[116,2,0,11],[117,2,0,11],[118,2,0,11],[119,2,0,11],[120,2,0,11],[121,2,0,11],[122,2,0,11],[123,2,0,11],[124,2,0,11],[125,2,0,11],[126,2,0,11],[127,2,0,11]],[]]
[16,[2,2,2,2,3,4,13],["tiny-small-complement"],[[96,5,64,11]],[]]
[16,[2,2,2,2,4,15],["tiny-small-complement"],[[33,2,0,11],[34,2,0,11],[35,2,0,11],[36,2,0,11],[37,2,0,11],[38,2,0,11],[39,2,0,11],[40,2,0,11],[41,2,0,11],[42,2,0,11],[43,2,0,11],[44,2,0,11],[45,2,0,11],[46,2,0,11],[47,2,0,11],[48,2,0,11],[49,2,0,11],[50,2,0,11],[51,2,0,11],[52,2,0,11],[53,2,0,11],[54,2,0,11],[55,2,0,11],[56,2,0,11],[57,2,0,11],[58,2,0,11],[59,2,0,11],[60,2,0,11],[61,2,0,11],[62,2,0,11],[63,2,0,11]],[]]
[16,[2,2,2,3,3,3,13],["tiny-small-complement"],[],[]]
[16,[2,2,2,3,3,15],["tiny-small-complement"],[[33,2,0,11],[34,2,0,11],[35,2,0,11],[36,2,0,11],[37,2,0,11],[38,2,0,11],[39,2,0,11],[40,2,0,11],[41,2,0,11],[42,2,0,11],[43,2,0,11],[44,2,0,11],[45,2,0,11],[46,2,0,11],[47,2,0,11],[48,2,0,11],[49,2,0,11],[50,2,0,11],[51,2,0,11],[52,2,0,11],[53,2,0,11],[54,2,0,11],[55,2,0,11],[56,2,0,11],[57,2,0,11],[58,2,0,11],[59,2,0,11],[60,2,0,11],[61,2,0,11],[62,2,0,11],[63,2,0,11]],[]]
[16,[2,2,2,3,5,13],["tiny-small-complement"],[[48,4,32,11]],[]]
[16,[2,2,2,5,5,11],["tiny-small-complement"],[],[]]
[16,[2,2,2,5,15],["tiny-small-complement"],[[17,2,0,11],[18,2,0,11],[19,2,0,11],[20,2,0,11],[21,2,0,11],[22,2,0,11],[23,2,0,11],[24,2,0,11],[25,2,0,11],[26,2,0,11],[27,2,0,11],[28,2,0,11],[29,2,0,11],[30,2,0,11],[31,2,0,11]],[]]
[16,[2,2,3,3,4,13],["tiny-small-complement"],[[48,5,32,11]],[]]
[16,[2,2,3,4,15],["tiny-small-complement"],[[17,2,0,11],[18,2,0,11],[19,2,0,11],[20,2,0,11],[21,2,0,11],[22,2,0,11],[23,2,0,11],[24,2,0,11],[25,2,0,11],[26,2,0,11],[27,2,0,11],[28,2,0,11],[29,2,0,11],[30,2,0,11],[31,2,0,11]],[]]
[16,[2,2,3,6,13],["tiny-small-complement"],[[24,4,16,11]],[]]
[16,[2,2,5,6,11],["tiny-small-complement"],[[24,6,16,11]],[]]
[16,[2,2,6,15],["tiny-small-complement"],[[9,2,0,11],[10,2,0,11],[11,2,0,11],[12,2,0,11],[13,2,0,11],[14,2,0,11],[15,2,0,11]],[]]
[16,[2,3,3,3,3,13],["tiny-small-complement"],[],[]]
[16,[2,3,3,3,15],["tiny-small-complement"],[[17,2,0,11],[18,2,0,11],[19,2,0,11],[20,2,0,11],[21,2,0,11],[22,2,0,11],[23,2,0,11],[24,2,0,11],[25,2,0,11],[26,2,0,11],[27,2,0,11],[28,2,0,11],[29,2,0,11],[30,2,0,11],[31,2,0,11]],[]]
[16,[2,3,3,5,13],["tiny-small-complement"],[[24,4,16,11]],[]]
[16,[2,3,4,4,13],["tiny-small-complement"],[[20,5,16,11],[24,5,16,11],[28,5,16,11]],[]]
[16,[2,3,5,5,11],["tiny-small-complement"],[],[]]
[16,[2,3,5,15],["tiny-small-complement"],[[9,2,0,11],[10,2,0,11],[11,2,0,11],[12,2,0,11],[13,2,0,11],[14,2,0,11],[15,2,0,11]],[]]
[16,[2,3,7,13],["tiny-small-complement"],[[12,7,4,11]],[]]
[16,[2,4,4,15],["tiny-small-complement"],[[9,2,0,11],[10,2,0,11],[11,2,0,11],[12,2,0,11],[13,2,0,11],[14,2,0,11],[15,2,0,11]],[]]
[16,[2,5,7,11],["tiny-small-complement"],[[12,6,8,11]],[]]
[16,[2,7,7,9],["tiny-small-complement"],[],[]]
[16,[2,7,15],["tiny-small-complement"],[[5,2,0,11],[6,2,0,11],[7,2,0,11]],[]]
[16,[3,3,3,4,13],["tiny-small-complement"],[[24,5,16,11]],[]]
[16,[3,3,4,15],["tiny-small-complement"],[[9,2,0,11],[10,2,0,11],[11,2,0,11],[12,2,0,11],[13,2,0,11],[14,2,0,11],[15,2,0,11]],[]]
[16,[3,3,6,13],["tiny-small-complement"],[[12,4,8,11]],[]]
[16,[3,4,5,13],["tiny-small-complement"],[[10,5,8,11],[12,5,8,11],[14,5,8,11]],[]]
[16,[3,5,6,11],["tiny-small-complement"],[[12,8,0,11]],[]]
[16,[3,6,15],["tiny-small-complement"],[[5,2,0,11],[6,2,0,11],[7,2,0,11]],[]]
[16,[3,8,13],["tiny-small-complement"],[[6,5,4,11]],[]]
[16,[4,5,5,11],["tiny-small-complement"],[],[]]
[16,[4,5,15],["tiny-small-complement"],[[5,2,0,11],[6,2,0,11],[7,2,0,11]],[]]
[16,[5,8,11],["tiny-small-complement"],[[6,3,4,11]],[]]
[16,[7,8,9],["tiny-small-complement"],[[6,6,0,11]],[]]
[16,[8,15],["tiny-small-complement"],[[3,2,0,11]],[]]
[17,[2,2,2,3,5,14],["small-inverse-residual"],[[48,5,32,12]],[]]
[17,[2,2,2,4,5,13],["small-inverse-residual"],[[48,6,0,12]],[]]
[17,[2,2,7,15],["small-inverse-residual"],[[12,8,8,12]],[]]
[17,[2,3,3,5,14],["small-inverse-residual"],[[24,5,16,12]],[]]
[17,[2,3,4,5,13],["small-inverse-residual"],[],[[24,[5,13]]]]
[17,[2,5,7,12],["small-inverse-residual"],[[12,5,4,12]],[]]
[17,[3,4,5,14],["small-inverse-residual"],[[10,5,8,12],[12,7,4,12],[14,5,8,12]],[]]
[17,[3,8,14],["small-inverse-residual"],[[6,5,4,12]],[]]
[17,[4,4,5,13],["small-inverse-residual"],[[12,6,0,12]],[]]
[17,[5,6,14],["parametric-residual"],[[5,5,4,12],[6,5,4,12],[7,5,4,12]],[]]
[18,[5,8,13],["small-inverse-residual"],[[6,5,2,13]],[]]
[18,[7,8,11],["small-inverse-residual"],[[6,9,0,13]],[]]
[19,[2,2,7,17],["small-inverse-residual"],[[12,9,8,14]],[]]
[19,[2,3,7,16],["small-inverse-residual"],[[12,8,0,14]],[]]
[19,[2,4,7,15],["small-inverse-residual"],[[12,4,8,14]],[]]
[19,[2,6,7,13],["small-inverse-residual"],[[12,8,0,14]],[]]
[19,[4,5,5,14],["small-inverse-residual"],[],[]]
[19,[5,8,14],["small-inverse-residual"],[[6,5,2,14]],[]]
[19,[6,8,13],["small-inverse-residual"],[[6,6,4,14]],[]]
[19,[7,8,12],["small-inverse-residual"],[[6,4,0,14]],[]]
[20,[3,8,17],["small-inverse-residual"],[[6,6,4,15]],[]]
[21,[2,2,2,4,5,17],["small-inverse-residual"],[[48,5,32,16]],[]]
[21,[2,2,5,6,16],["small-inverse-residual"],[[24,6,0,16]],[]]
[21,[2,3,4,5,17],["small-inverse-residual"],[[24,5,16,16]],[]]
[21,[3,5,6,16],["small-inverse-residual"],[[12,6,0,16]],[]]
[21,[4,4,5,17],["small-inverse-residual"],[[12,5,8,16]],[]]
[22,[2,3,7,19],["small-inverse-residual"],[[12,7,8,17]],[]]
[22,[2,5,7,17],["small-inverse-residual"],[[12,4,8,17]],[]]
[22,[7,8,15],["small-inverse-residual"],[[6,8,0,17]],[]]
[23,[2,4,7,19],["small-inverse-residual"],[[12,5,8,18]],[]]
[23,[3,8,20],["small-inverse-residual"],[[6,7,4,18]],[]]
[23,[5,8,18],["small-inverse-residual"],[[6,4,4,18]],[]]
[25,[2,3,7,22],["small-inverse-residual"],[[12,8,8,20]],[]]
[25,[2,6,7,19],["small-inverse-residual"],[[12,8,8,20]],[]]
[25,[6,8,19],["small-inverse-residual"],[[6,4,4,20]],[]]
[25,[7,8,18],["small-inverse-residual"],[[6,5,0,20]],[]]
[26,[2,2,5,6,21],["small-inverse-residual"],[[24,7,0,21]],[]]
[26,[3,5,6,21],["small-inverse-residual"],[[12,7,0,21]],[]]
[26,[3,8,23],["small-inverse-residual"],[[6,8,4,21]],[]]
[27,[2,4,7,23],["small-inverse-residual"],[[12,5,8,22]],[]]
[27,[2,5,7,22],["small-inverse-residual"],[[12,5,8,22]],[]]
[28,[5,8,23],["small-inverse-residual"],[[6,5,4,23]],[]]
[29,[3,8,26],["small-inverse-residual"],[[6,8,4,24]],[]]
[29,[7,8,22],["small-inverse-residual"],[[6,8,4,24]],[]]
[31,[2,2,5,6,26],["small-inverse-residual"],[[24,6,16,26]],[]]
[31,[2,4,7,27],["small-inverse-residual"],[[12,6,8,26]],[]]
[31,[2,6,7,25],["small-inverse-residual"],[[12,7,0,26]],[]]
[31,[3,5,6,26],["small-inverse-residual"],[[12,6,8,26]],[]]
[32,[2,5,7,27],["small-inverse-residual"],[[12,6,8,27]],[]]
[33,[5,8,28],["small-inverse-residual"],[[6,5,4,28]],[]]
[36,[7,8,29],["small-inverse-residual"],[[6,10,4,31]],[]]
[37,[2,5,7,32],["small-inverse-residual"],[[12,7,8,32]],[]]
[37,[2,6,7,31],["small-inverse-residual"],[[12,8,0,32]],[]]
[38,[5,8,33],["small-inverse-residual"],[[6,6,4,33]],[]]
[43,[2,6,7,37],["small-inverse-residual"],[[12,7,8,38]],[]]
[43,[5,8,38],["small-inverse-residual"],[[6,7,4,38]],[]]
[43,[7,8,36],["small-inverse-residual"],[[6,8,0,38]],[]]
[50,[7,8,43],["small-inverse-residual"],[[6,9,0,45]],[]]
[57,[7,8,50],["small-inverse-residual"],[[6,8,4,52]],[]]
```

### Pair independent certificate replay

```json
{"D":10,"sp":[2,2,6,9],"mask":12,"stats":{"row_vertices":2144,"certificates":4,"states":52,"layouts":18}}
{"D":10,"sp":[2,3,7,7],"mask":12,"stats":{"row_vertices":2748,"certificates":32,"states":112,"layouts":28}}
{"D":10,"sp":[2,7,9],"mask":6,"stats":{"row_vertices":2016,"certificates":4,"states":80,"layouts":18}}
{"D":10,"sp":[3,4,5,7],"mask":10,"stats":{"row_vertices":2928,"certificates":2,"states":33,"layouts":28}}
{"D":10,"sp":[3,4,5,7],"mask":12,"stats":{"row_vertices":1952,"certificates":40,"states":84,"layouts":28}}
{"D":10,"sp":[3,6,9],"mask":6,"stats":{"row_vertices":1512,"certificates":4,"states":52,"layouts":18}}
{"D":10,"sp":[3,7,8],"mask":6,"stats":{"row_vertices":1536,"certificates":3239,"states":2420,"layouts":18}}
{"D":10,"sp":[8,9],"mask":3,"stats":{"row_vertices":928,"certificates":142,"states":378,"layouts":10}}
{"D":11,"sp":[2,2,3,5,9],"mask":20,"stats":{"row_vertices":1840,"certificates":1,"states":30,"layouts":28}}
{"D":11,"sp":[2,2,3,5,9],"mask":24,"stats":{"row_vertices":2760,"certificates":1,"states":29,"layouts":28}}
{"D":11,"sp":[2,2,5,6,6],"mask":24,"stats":{"row_vertices":1776,"certificates":1,"states":29,"layouts":28}}
{"D":11,"sp":[2,2,7,9],"mask":12,"stats":{"row_vertices":1952,"certificates":57,"states":118,"layouts":18}}
{"D":11,"sp":[2,3,4,5,7],"mask":24,"stats":{"row_vertices":2976,"certificates":1,"states":41,"layouts":40}}
{"D":11,"sp":[2,3,7,8],"mask":12,"stats":{"row_vertices":2688,"certificates":1,"states":30,"layouts":28}}
{"D":11,"sp":[2,4,7,7],"mask":12,"stats":{"row_vertices":2664,"certificates":1,"states":29,"layouts":28}}
{"D":11,"sp":[2,7,10],"mask":6,"stats":{"row_vertices":2016,"certificates":4,"states":66,"layouts":18}}
{"D":11,"sp":[3,4,5,8],"mask":12,"stats":{"row_vertices":1888,"certificates":1,"states":29,"layouts":28}}
{"D":11,"sp":[3,8,8],"mask":6,"stats":{"row_vertices":1708,"certificates":32,"states":82,"layouts":18}}
{"D":11,"sp":[8,10],"mask":3,"stats":{"row_vertices":1044,"certificates":44,"states":282,"layouts":10}}
{"D":12,"sp":[2,5,7,7],"mask":12,"stats":{"row_vertices":2664,"certificates":1,"states":29,"layouts":28}}
{"D":12,"sp":[2,7,11],"mask":6,"stats":{"row_vertices":2520,"certificates":4,"states":52,"layouts":18}}
{"D":12,"sp":[5,7,8],"mask":5,"stats":{"row_vertices":1024,"certificates":1,"states":19,"layouts":18}}
{"D":12,"sp":[8,11],"mask":3,"stats":{"row_vertices":1160,"certificates":3,"states":43,"layouts":10}}
{"D":13,"sp":[2,2,3,5,11],"mask":20,"stats":{"row_vertices":2664,"certificates":1,"states":30,"layouts":28}}
{"D":13,"sp":[2,2,7,11],"mask":12,"stats":{"row_vertices":2440,"certificates":185,"states":230,"layouts":18}}
{"D":13,"sp":[2,3,4,5,9],"mask":24,"stats":{"row_vertices":4272,"certificates":1,"states":41,"layouts":40}}
{"D":13,"sp":[2,3,7,10],"mask":12,"stats":{"row_vertices":3584,"certificates":1,"states":30,"layouts":28}}
{"D":13,"sp":[2,6,7,7],"mask":12,"stats":{"row_vertices":2664,"certificates":1,"states":29,"layouts":28}}
{"D":13,"sp":[3,4,5,10],"mask":12,"stats":{"row_vertices":2832,"certificates":1,"states":29,"layouts":28}}
{"D":13,"sp":[8,12],"mask":3,"stats":{"row_vertices":1276,"certificates":3,"states":43,"layouts":10}}
{"D":14,"sp":[3,4,5,11],"mask":10,"stats":{"row_vertices":2832,"certificates":1,"states":29,"layouts":28}}
{"D":14,"sp":[3,8,11],"mask":6,"stats":{"row_vertices":2480,"certificates":25,"states":61,"layouts":18}}
{"D":14,"sp":[8,13],"mask":3,"stats":{"row_vertices":1392,"certificates":3,"states":29,"layouts":10}}
{"D":15,"sp":[2,2,7,13],"mask":12,"stats":{"row_vertices":2928,"certificates":2,"states":55,"layouts":18}}
{"D":17,"sp":[2,3,4,5,13],"mask":24,"stats":{"row_vertices":7120,"certificates":1,"states":42,"layouts":40}}
```

### Star primary FM

```json
{"D":10,"sp":[2,2,6,9],"mask":13,"excluded":true,"classes":[[2,2,[6,6,-2,2,8]],[2,6,[6,6,-2,-8,8]],[3,0,[4,4,2,3,7]],[3,4,[4,4,2,-7,7]],[4,0,[2,2,6,4,6]],[4,4,[2,2,6,-6,6]],[5,0,[0,0,0,5,5]],[5,4,[0,0,0,-5,5]],[6,0,[8,8,4,6,4]],[6,4,[8,8,4,-4,4]],[7,2,[6,6,-2,7,3]],[7,6,[6,6,-2,-3,3]],[8,0,[4,4,2,8,2]],[8,4,[4,4,2,-2,2]],[9,0,[2,2,6,9,1]],[9,4,[2,2,6,-1,1]]],"shared":[[9,31],[12,31]],"stats":{"states":2,"fm_pairs":21},"assignment":null}
{"D":10,"sp":[2,2,6,9],"mask":14,"excluded":true,"classes":[[2,2,[6,6,-2,2,8]],[2,6,[6,6,-2,-8,8]],[3,0,[4,4,2,3,7]],[3,4,[4,4,2,-7,7]],[4,0,[2,2,6,4,6]],[4,4,[2,2,6,-6,6]],[5,0,[0,0,0,5,5]],[5,4,[0,0,0,-5,5]],[6,0,[8,8,4,6,4]],[6,4,[8,8,4,-4,4]],[7,2,[6,6,-2,7,3]],[7,6,[6,6,-2,-3,3]],[8,0,[4,4,2,8,2]],[8,4,[4,4,2,-2,2]],[9,0,[2,2,6,9,1]],[9,4,[2,2,6,-1,1]]],"shared":[[10,31],[12,31]],"stats":{"states":2,"fm_pairs":21},"assignment":null}
{"D":10,"sp":[2,2,6,9],"mask":15,"excluded":true,"reason":"center_support_exhausted","shared_rows":3}
{"D":10,"sp":[2,7,9],"mask":7,"excluded":true,"classes":[[2,2,[6,-4,2,8,8]],[2,6,[6,-4,-8,8,8]],[3,2,[4,-1,3,7,7]],[3,6,[4,-1,-7,7,7]],[4,0,[2,2,4,6,6]],[4,4,[2,2,-6,6,6]],[5,0,[0,5,5,5,5]],[5,4,[0,5,-5,5,5]],[6,2,[8,-2,6,4,4]],[6,6,[8,-2,-4,4,4]],[7,0,[6,1,7,3,3]],[7,4,[6,1,-3,3,3]],[8,0,[4,4,8,2,2]],[8,4,[4,4,-2,2,2]],[9,0,[2,7,9,1,1]],[9,4,[2,7,-1,1,1]]],"shared":[[5,31],[6,31]],"stats":{"states":2,"fm_pairs":28},"assignment":null}
{"D":10,"sp":[3,4,5,7],"mask":14,"excluded":true,"classes":[[2,0,[4,2,0,6,8]],[2,4,[4,2,0,-4,8]],[5,0,[5,0,5,5,5]],[5,4,[5,0,5,-5,5]],[6,0,[2,6,0,8,4]],[6,4,[2,6,0,-2,4]],[9,0,[3,4,5,7,1]],[9,4,[3,4,5,-3,1]]],"shared":[[10,31],[12,31]],"stats":{"states":1},"assignment":null}
{"D":10,"sp":[3,6,9],"mask":7,"excluded":true,"classes":[[2,2,[4,-2,2,8,8]],[2,6,[4,-2,-8,8,8]],[3,0,[1,2,3,7,7]],[3,4,[1,2,-7,7,7]],[4,1,[-2,6,4,6,6]],[4,2,[8,-4,4,6,6]],[4,5,[-2,6,-6,6,6]],[4,6,[8,-4,-6,6,6]],[5,0,[5,0,5,5,5]],[5,4,[5,0,-5,5,5]],[6,0,[2,4,6,4,4]],[6,4,[2,4,-4,4,4]],[7,1,[-1,8,7,3,3]],[7,2,[9,-2,7,3,3]],[7,5,[-1,8,-3,3,3]],[7,6,[9,-2,-3,3,3]],[8,0,[6,2,8,2,2]],[8,4,[6,2,-2,2,2]],[9,0,[3,6,9,1,1]],[9,4,[3,6,-1,1,1]]],"shared":[[5,31],[6,31]],"stats":{"states":2,"fm_pairs":22},"assignment":null}
{"D":10,"sp":[3,7,8],"mask":7,"excluded":true,"classes":[[2,2,[4,-4,4,8,8]],[2,6,[4,-4,-6,8,8]],[3,2,[1,-1,6,7,7]],[3,6,[1,-1,-4,7,7]],[4,0,[8,2,8,6,6]],[4,1,[-2,2,8,6,6]],[4,4,[8,2,-2,6,6]],[4,5,[-2,2,-2,6,6]],[5,0,[5,5,0,5,5]],[5,4,[5,5,-10,5,5]],[6,2,[2,-2,2,4,4]],[6,6,[2,-2,-8,4,4]],[7,0,[9,1,4,3,3]],[7,1,[-1,1,4,3,3]],[7,4,[9,1,-6,3,3]],[7,5,[-1,1,-6,3,3]],[8,0,[6,4,6,2,2]],[8,4,[6,4,-4,2,2]],[9,0,[3,7,8,1,1]],[9,4,[3,7,-2,1,1]]],"shared":[[5,31],[6,31]],"stats":{"states":2,"fm_pairs":28},"assignment":null}
{"D":11,"sp":[2,2,3,5,9],"mask":28,"excluded":true,"classes":[[2,0,[7,7,5,1,4,9]],[2,4,[7,7,5,1,-7,9]],[3,0,[5,5,2,7,6,8]],[3,4,[5,5,2,7,-5,8]],[4,1,[3,3,-1,2,8,7]],[4,5,[3,3,-1,2,-3,7]],[8,0,[6,6,9,4,5,3]],[8,4,[6,6,9,4,-6,3]],[9,2,[4,4,6,-1,7,2]],[9,6,[4,4,6,-1,-4,2]],[10,0,[2,2,3,5,9,1]],[10,4,[2,2,3,5,-2,1]]],"shared":[[20,63],[24,63]],"stats":{"states":1},"assignment":null}
{"D":11,"sp":[2,7,10],"mask":7,"excluded":true,"classes":[[2,2,[7,-3,2,9,9,9]],[2,6,[7,-3,-9,9,9,9]],[3,0,[5,1,3,8,8,8]],[3,4,[5,1,-8,8,8,8]],[4,0,[3,5,4,7,7,7]],[4,4,[3,5,-7,7,7,7]],[6,0,[10,2,6,5,5,5]],[6,1,[-1,2,6,5,5,5]],[6,4,[10,2,-5,5,5,5]],[6,5,[-1,2,-5,5,5,5]],[8,2,[6,-1,8,3,3,3]],[8,6,[6,-1,-3,3,3,3]],[9,0,[4,3,9,2,2,2]],[9,4,[4,3,-2,2,2,2]],[10,0,[2,7,10,1,1,1]],[10,4,[2,7,-1,1,1,1]]],"shared":[[5,63],[6,63]],"stats":{"states":2,"fm_pairs":22},"assignment":null}
{"D":11,"sp":[3,4,5,8],"mask":14,"excluded":true,"classes":[[2,0,[5,3,1,6,9,9]],[2,4,[5,3,1,-5,9,9]],[3,1,[2,-1,7,9,8,8]],[3,5,[2,-1,7,-2,8,8]],[6,0,[4,9,3,7,5,5]],[6,1,[4,-2,3,7,5,5]],[6,4,[4,9,3,-4,5,5]],[6,5,[4,-2,3,-4,5,5]],[9,2,[6,8,-1,5,2,2]],[9,6,[6,8,-1,-6,2,2]],[10,0,[3,4,5,8,1,1]],[10,4,[3,4,5,-3,1,1]]],"shared":[[10,63],[12,63]],"stats":{"states":1},"assignment":null}
{"D":12,"sp":[2,7,11],"mask":7,"excluded":true,"classes":[[2,2,[8,-2,2,10,10,10,10]],[2,6,[8,-2,-10,10,10,10,10]],[3,0,[6,3,3,9,9,9,9]],[3,4,[6,3,-9,9,9,9,9]],[5,0,[2,1,5,7,7,7,7]],[5,4,[2,1,-7,7,7,7,7]],[6,0,[0,6,6,6,6,6,6]],[6,4,[0,6,-6,6,6,6,6]],[7,2,[10,-1,7,5,5,5,5]],[7,6,[10,-1,-5,5,5,5,5]],[8,0,[8,4,8,4,4,4,4]],[8,4,[8,4,-4,4,4,4,4]],[10,0,[4,2,10,2,2,2,2]],[10,4,[4,2,-2,2,2,2,2]],[11,0,[2,7,11,1,1,1,1]],[11,4,[2,7,-1,1,1,1,1]]],"shared":[[5,127],[6,127]],"stats":{"states":2,"fm_pairs":21},"assignment":null}
```

### Star independent vertex

```json
{"D":10,"sp":[2,2,6,9],"mask":13,"excluded":true,"classes":[[2,2,[6,6,-2,2,8]],[2,6,[6,6,-2,-8,8]],[3,0,[4,4,2,3,7]],[3,4,[4,4,2,-7,7]],[4,0,[2,2,6,4,6]],[4,4,[2,2,6,-6,6]],[5,0,[0,0,0,5,5]],[5,4,[0,0,0,-5,5]],[6,0,[8,8,4,6,4]],[6,4,[8,8,4,-4,4]],[7,2,[6,6,-2,7,3]],[7,6,[6,6,-2,-3,3]],[8,0,[4,4,2,8,2]],[8,4,[4,4,2,-2,2]],[9,0,[2,2,6,9,1]],[9,4,[2,2,6,-1,1]]],"shared":[[9,31],[12,31]],"stats":{"states":2,"vertices":154},"assignment":null}
{"D":10,"sp":[2,2,6,9],"mask":14,"excluded":true,"classes":[[2,2,[6,6,-2,2,8]],[2,6,[6,6,-2,-8,8]],[3,0,[4,4,2,3,7]],[3,4,[4,4,2,-7,7]],[4,0,[2,2,6,4,6]],[4,4,[2,2,6,-6,6]],[5,0,[0,0,0,5,5]],[5,4,[0,0,0,-5,5]],[6,0,[8,8,4,6,4]],[6,4,[8,8,4,-4,4]],[7,2,[6,6,-2,7,3]],[7,6,[6,6,-2,-3,3]],[8,0,[4,4,2,8,2]],[8,4,[4,4,2,-2,2]],[9,0,[2,2,6,9,1]],[9,4,[2,2,6,-1,1]]],"shared":[[10,31],[12,31]],"stats":{"states":2,"vertices":154},"assignment":null}
{"D":10,"sp":[2,2,6,9],"mask":15,"excluded":true,"reason":"center_support_exhausted","shared_rows":3}
{"D":10,"sp":[2,7,9],"mask":7,"excluded":true,"classes":[[2,2,[6,-4,2,8,8]],[2,6,[6,-4,-8,8,8]],[3,2,[4,-1,3,7,7]],[3,6,[4,-1,-7,7,7]],[4,0,[2,2,4,6,6]],[4,4,[2,2,-6,6,6]],[5,0,[0,5,5,5,5]],[5,4,[0,5,-5,5,5]],[6,2,[8,-2,6,4,4]],[6,6,[8,-2,-4,4,4]],[7,0,[6,1,7,3,3]],[7,4,[6,1,-3,3,3]],[8,0,[4,4,8,2,2]],[8,4,[4,4,-2,2,2]],[9,0,[2,7,9,1,1]],[9,4,[2,7,-1,1,1]]],"shared":[[5,31],[6,31]],"stats":{"states":2,"vertices":154},"assignment":null}
{"D":10,"sp":[3,4,5,7],"mask":14,"excluded":true,"classes":[[2,0,[4,2,0,6,8]],[2,4,[4,2,0,-4,8]],[5,0,[5,0,5,5,5]],[5,4,[5,0,5,-5,5]],[6,0,[2,6,0,8,4]],[6,4,[2,6,0,-2,4]],[9,0,[3,4,5,7,1]],[9,4,[3,4,5,-3,1]]],"shared":[[10,31],[12,31]],"stats":{"states":1},"assignment":null}
{"D":10,"sp":[3,6,9],"mask":7,"excluded":true,"classes":[[2,2,[4,-2,2,8,8]],[2,6,[4,-2,-8,8,8]],[3,0,[1,2,3,7,7]],[3,4,[1,2,-7,7,7]],[4,1,[-2,6,4,6,6]],[4,2,[8,-4,4,6,6]],[4,5,[-2,6,-6,6,6]],[4,6,[8,-4,-6,6,6]],[5,0,[5,0,5,5,5]],[5,4,[5,0,-5,5,5]],[6,0,[2,4,6,4,4]],[6,4,[2,4,-4,4,4]],[7,1,[-1,8,7,3,3]],[7,2,[9,-2,7,3,3]],[7,5,[-1,8,-3,3,3]],[7,6,[9,-2,-3,3,3]],[8,0,[6,2,8,2,2]],[8,4,[6,2,-2,2,2]],[9,0,[3,6,9,1,1]],[9,4,[3,6,-1,1,1]]],"shared":[[5,31],[6,31]],"stats":{"states":2,"vertices":154},"assignment":null}
{"D":10,"sp":[3,7,8],"mask":7,"excluded":true,"classes":[[2,2,[4,-4,4,8,8]],[2,6,[4,-4,-6,8,8]],[3,2,[1,-1,6,7,7]],[3,6,[1,-1,-4,7,7]],[4,0,[8,2,8,6,6]],[4,1,[-2,2,8,6,6]],[4,4,[8,2,-2,6,6]],[4,5,[-2,2,-2,6,6]],[5,0,[5,5,0,5,5]],[5,4,[5,5,-10,5,5]],[6,2,[2,-2,2,4,4]],[6,6,[2,-2,-8,4,4]],[7,0,[9,1,4,3,3]],[7,1,[-1,1,4,3,3]],[7,4,[9,1,-6,3,3]],[7,5,[-1,1,-6,3,3]],[8,0,[6,4,6,2,2]],[8,4,[6,4,-4,2,2]],[9,0,[3,7,8,1,1]],[9,4,[3,7,-2,1,1]]],"shared":[[5,31],[6,31]],"stats":{"states":2,"vertices":154},"assignment":null}
{"D":11,"sp":[2,2,3,5,9],"mask":28,"excluded":true,"classes":[[2,0,[7,7,5,1,4,9]],[2,4,[7,7,5,1,-7,9]],[3,0,[5,5,2,7,6,8]],[3,4,[5,5,2,7,-5,8]],[4,1,[3,3,-1,2,8,7]],[4,5,[3,3,-1,2,-3,7]],[8,0,[6,6,9,4,5,3]],[8,4,[6,6,9,4,-6,3]],[9,2,[4,4,6,-1,7,2]],[9,6,[4,4,6,-1,-4,2]],[10,0,[2,2,3,5,9,1]],[10,4,[2,2,3,5,-2,1]]],"shared":[[20,63],[24,63]],"stats":{"states":1},"assignment":null}
{"D":11,"sp":[2,7,10],"mask":7,"excluded":true,"classes":[[2,2,[7,-3,2,9,9,9]],[2,6,[7,-3,-9,9,9,9]],[3,0,[5,1,3,8,8,8]],[3,4,[5,1,-8,8,8,8]],[4,0,[3,5,4,7,7,7]],[4,4,[3,5,-7,7,7,7]],[6,0,[10,2,6,5,5,5]],[6,1,[-1,2,6,5,5,5]],[6,4,[10,2,-5,5,5,5]],[6,5,[-1,2,-5,5,5,5]],[8,2,[6,-1,8,3,3,3]],[8,6,[6,-1,-3,3,3,3]],[9,0,[4,3,9,2,2,2]],[9,4,[4,3,-2,2,2,2]],[10,0,[2,7,10,1,1,1]],[10,4,[2,7,-1,1,1,1]]],"shared":[[5,63],[6,63]],"stats":{"states":2,"vertices":154},"assignment":null}
{"D":11,"sp":[3,4,5,8],"mask":14,"excluded":true,"classes":[[2,0,[5,3,1,6,9,9]],[2,4,[5,3,1,-5,9,9]],[3,1,[2,-1,7,9,8,8]],[3,5,[2,-1,7,-2,8,8]],[6,0,[4,9,3,7,5,5]],[6,1,[4,-2,3,7,5,5]],[6,4,[4,9,3,-4,5,5]],[6,5,[4,-2,3,-4,5,5]],[9,2,[6,8,-1,5,2,2]],[9,6,[6,8,-1,-6,2,2]],[10,0,[3,4,5,8,1,1]],[10,4,[3,4,5,-3,1,1]]],"shared":[[10,63],[12,63]],"stats":{"states":1},"assignment":null}
{"D":12,"sp":[2,7,11],"mask":7,"excluded":true,"classes":[[2,2,[8,-2,2,10,10,10,10]],[2,6,[8,-2,-10,10,10,10,10]],[3,0,[6,3,3,9,9,9,9]],[3,4,[6,3,-9,9,9,9,9]],[5,0,[2,1,5,7,7,7,7]],[5,4,[2,1,-7,7,7,7,7]],[6,0,[0,6,6,6,6,6,6]],[6,4,[0,6,-6,6,6,6,6]],[7,2,[10,-1,7,5,5,5,5]],[7,6,[10,-1,-5,5,5,5,5]],[8,0,[8,4,8,4,4,4,4]],[8,4,[8,4,-4,4,4,4,4]],[10,0,[4,2,10,2,2,2,2]],[10,4,[4,2,-2,2,2,2,2]],[11,0,[2,7,11,1,1,1,1]],[11,4,[2,7,-1,1,1,1,1]]],"shared":[[5,127],[6,127]],"stats":{"states":2,"vertices":154},"assignment":null}
```

### Independent arithmetic results

```json
{"D":10,"sp":[2,2,2,5,9],"source":"path_base_results.json","path":"3300","mixed":"3300","cycle_endpoint_states":20,"min_even_slope":"1","marks":0}
{"D":10,"sp":[2,2,3,4,9],"source":"path_base_results.json","path":"4400","mixed":"4400","cycle_endpoint_states":46,"min_even_slope":"1","marks":0}
{"D":10,"sp":[2,2,3,6,7],"source":"path_base_results.json","path":"31850/9","mixed":"31850/9","cycle_endpoint_states":46,"min_even_slope":"1","marks":0}
{"D":10,"sp":[2,3,3,3,9],"source":"path_base_results.json","path":"158950/27","mixed":"158950/27","cycle_endpoint_states":20,"min_even_slope":"1","marks":0}
{"D":10,"sp":[2,3,5,9],"source":"path_base_results.json","path":"12100/3","mixed":"12100/3","cycle_endpoint_states":80,"min_even_slope":"1","marks":0}
{"D":10,"sp":[2,4,4,9],"source":"path_base_results.json","path":"6050","mixed":"6050","cycle_endpoint_states":46,"min_even_slope":"1","marks":0}
{"D":10,"sp":[3,3,4,9],"source":"path_base_results.json","path":"74800/9","mixed":"74800/9","cycle_endpoint_states":46,"min_even_slope":"1","marks":0}
{"D":10,"sp":[3,3,6,7],"source":"path_base_results.json","path":"154700/27","mixed":"154700/27","cycle_endpoint_states":46,"min_even_slope":"1","marks":0}
{"D":10,"sp":[4,5,9],"source":"path_base_results.json","path":"6050","mixed":"6050","cycle_endpoint_states":46,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,2,2,2,4,10],"source":"path_base_results.json","path":"297000","mixed":"290400","cycle_endpoint_states":28,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,2,2,3,3,10],"source":"path_base_results.json","path":"794200/3","mixed":"774400/3","cycle_endpoint_states":40,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,2,2,3,4,9],"source":"path_base_results.json","path":"203775","mixed":"196625","cycle_endpoint_states":68,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,2,2,4,5,7],"source":"path_base_results.json","path":"126225","mixed":"117975","cycle_endpoint_states":68,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,2,2,5,5,6],"source":"path_base_results.json","path":"101728","mixed":"92928","cycle_endpoint_states":40,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,2,2,5,10],"source":"path_base_results.json","path":"246840","mixed":"246840","cycle_endpoint_states":68,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,2,2,6,9],"source":"path_base_results.json","path":"629200/3","mixed":"629200/3","cycle_endpoint_states":68,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,2,3,3,3,9],"source":"path_base_results.json","path":"4904185/27","mixed":"4781920/27","cycle_endpoint_states":40,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,2,3,3,4,8],"source":"path_base_results.json","path":"138985","mixed":"402325/3","cycle_endpoint_states":86,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,2,3,4,10],"source":"path_base_results.json","path":"206910","mixed":"206910","cycle_endpoint_states":144,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,2,3,6,8],"source":"path_base_results.json","path":"1287440/9","mixed":"1287440/9","cycle_endpoint_states":144,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,2,4,4,9],"source":"path_base_results.json","path":"637065/4","mixed":"637065/4","cycle_endpoint_states":86,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,3,3,3,3,8],"source":"path_base_results.json","path":"10034717/81","mixed":"9784544/81","cycle_endpoint_states":28,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,3,3,3,10],"source":"path_base_results.json","path":"1659878/9","mixed":"1659878/9","cycle_endpoint_states":68,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,3,3,4,9],"source":"path_base_results.json","path":"567853/4","mixed":"567853/4","cycle_endpoint_states":144,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,3,4,4,8],"source":"path_base_results.json","path":"205821","mixed":"205821","cycle_endpoint_states":144,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,3,5,5,6],"source":"path_base_results.json","path":"5315288/75","mixed":"5315288/75","cycle_endpoint_states":144,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,3,5,10],"source":"path_base_results.json","path":"937992/5","mixed":"937992/5","cycle_endpoint_states":144,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,3,6,9],"source":"path_base_results.json","path":"176176","mixed":"176176","cycle_endpoint_states":144,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,4,4,4,7],"source":"path_base_results.json","path":"1323135/16","mixed":"1323135/16","cycle_endpoint_states":68,"min_even_slope":"1","marks":0}
{"D":11,"sp":[2,4,4,10],"source":"path_base_results.json","path":"176418","mixed":"176418","cycle_endpoint_states":86,"min_even_slope":"1","marks":0}
{"D":11,"sp":[3,3,3,4,8],"source":"path_base_results.json","path":"305767/3","mixed":"305767/3","cycle_endpoint_states":68,"min_even_slope":"1","marks":0}
{"D":11,"sp":[3,3,4,10],"source":"path_base_results.json","path":"165528","mixed":"165528","cycle_endpoint_states":86,"min_even_slope":"1","marks":0}
{"D":11,"sp":[3,3,6,8],"source":"path_base_results.json","path":"379456/3","mixed":"379456/3","cycle_endpoint_states":86,"min_even_slope":"1","marks":0}
{"D":11,"sp":[4,4,5,7],"source":"path_base_results.json","path":"388773/4","mixed":"388773/4","cycle_endpoint_states":86,"min_even_slope":"1","marks":0}
{"D":11,"sp":[4,5,5,6],"source":"path_base_results.json","path":"2073456/25","mixed":"2073456/25","cycle_endpoint_states":86,"min_even_slope":"1","marks":0}
{"D":11,"sp":[4,5,10],"source":"path_base_results.json","path":"1332936/5","mixed":"1332936/5","cycle_endpoint_states":68,"min_even_slope":"1","marks":0}
{"D":12,"sp":[2,2,2,2,2,3,11],"source":"path_base_results.json","path":"2774772","mixed":"2774772","cycle_endpoint_states":34,"min_even_slope":"1","marks":0}
{"D":12,"sp":[2,2,2,2,4,11],"source":"path_base_results.json","path":"3680820","mixed":"3680820","cycle_endpoint_states":90,"min_even_slope":"1","marks":0}
{"D":12,"sp":[2,2,2,3,3,11],"source":"path_base_results.json","path":"3279276","mixed":"3279276","cycle_endpoint_states":124,"min_even_slope":"1","marks":0}
{"D":12,"sp":[2,2,2,5,5,7],"source":"path_base_results.json","path":"36581688/25","mixed":"36581688/25","cycle_endpoint_states":124,"min_even_slope":"1","marks":0}
{"D":12,"sp":[2,2,2,5,11],"source":"path_base_results.json","path":"27974232/5","mixed":"27974232/5","cycle_endpoint_states":124,"min_even_slope":"1","marks":0}
{"D":12,"sp":[2,2,3,4,11],"source":"path_base_results.json","path":"2555280","mixed":"2555280","cycle_endpoint_states":254,"min_even_slope":"1","marks":0}
{"D":12,"sp":[2,2,5,6,7],"source":"path_base_results.json","path":"7351344","mixed":"7351344","cycle_endpoint_states":254,"min_even_slope":"1","marks":0}
{"D":12,"sp":[2,2,6,11],"source":"path_base_results.json","path":"8833968","mixed":"8833968","cycle_endpoint_states":124,"min_even_slope":"1","marks":0}
{"D":12,"sp":[2,3,3,3,11],"source":"path_base_results.json","path":"4173624","mixed":"4173624","cycle_endpoint_states":124,"min_even_slope":"1","marks":0}
{"D":12,"sp":[2,3,5,5,7],"source":"path_base_results.json","path":"46558512/25","mixed":"46558512/25","cycle_endpoint_states":254,"min_even_slope":"1","marks":0}
{"D":12,"sp":[2,3,5,11],"source":"path_base_results.json","path":"35603568/5","mixed":"35603568/5","cycle_endpoint_states":208,"min_even_slope":"1","marks":0}
{"D":12,"sp":[2,4,4,11],"source":"path_base_results.json","path":"6692400","mixed":"6692400","cycle_endpoint_states":124,"min_even_slope":"1","marks":0}
{"D":12,"sp":[3,3,4,11],"source":"path_base_results.json","path":"3407040","mixed":"3407040","cycle_endpoint_states":124,"min_even_slope":"1","marks":0}
{"D":12,"sp":[3,5,6,7],"source":"path_base_results.json","path":"12270960","mixed":"12270960","cycle_endpoint_states":208,"min_even_slope":"1","marks":0}
{"D":12,"sp":[3,6,11],"source":"path_base_results.json","path":"11754288","mixed":"11754288","cycle_endpoint_states":90,"min_even_slope":"1","marks":0}
{"D":12,"sp":[4,5,5,7],"source":"path_base_results.json","path":"13907088/5","mixed":"13907088/5","cycle_endpoint_states":124,"min_even_slope":"1","marks":0}
{"D":12,"sp":[4,5,11],"source":"path_base_results.json","path":"10634832","mixed":"10634832","cycle_endpoint_states":90,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,2,2,2,2,12],"source":"path_base_results.json","path":"271724544","mixed":"269837568","cycle_endpoint_states":14,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,2,2,2,3,11],"source":"path_base_results.json","path":"186001920","mixed":"183980160","cycle_endpoint_states":42,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,2,2,3,3,10],"source":"path_base_results.json","path":"126756864","mixed":"124600320","cycle_endpoint_states":66,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,2,2,3,12],"source":"path_base_results.json","path":"188068608","mixed":"188068608","cycle_endpoint_states":112,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,2,2,4,11],"source":"path_base_results.json","path":"144555840","mixed":"144555840","cycle_endpoint_states":112,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,2,3,3,11],"source":"path_base_results.json","path":"128737440","mixed":"128737440","cycle_endpoint_states":164,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,2,4,4,9],"source":"path_base_results.json","path":"75088728","mixed":"75088728","cycle_endpoint_states":164,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,2,4,12],"source":"path_base_results.json","path":"157405248","mixed":"157405248","cycle_endpoint_states":164,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,3,3,3,10],"source":"path_base_results.json","path":"263196544/3","mixed":"263196544/3","cycle_endpoint_states":180,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,3,3,12],"source":"path_base_results.json","path":"140180768","mixed":"140180768","cycle_endpoint_states":222,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,3,4,11],"source":"path_base_results.json","path":"112237125","mixed":"112237125","cycle_endpoint_states":364,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,3,5,10],"source":"path_base_results.json","path":"973050624/5","mixed":"973050624/5","cycle_endpoint_states":364,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,5,5,8],"source":"path_base_results.json","path":"64393056","mixed":"64393056","cycle_endpoint_states":222,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,5,12],"source":"path_base_results.json","path":"1202003712/5","mixed":"1202003712/5","cycle_endpoint_states":180,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,2,6,11],"source":"path_base_results.json","path":"212940000","mixed":"212940000","cycle_endpoint_states":180,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,3,3,3,11],"source":"path_base_results.json","path":"1799195125/18","mixed":"1799195125/18","cycle_endpoint_states":222,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,3,4,4,9],"source":"path_base_results.json","path":"127202075/2","mixed":"127202075/2","cycle_endpoint_states":442,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,3,4,12],"source":"path_base_results.json","path":"201128928","mixed":"201128928","cycle_endpoint_states":364,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,3,6,10],"source":"path_base_results.json","path":"151424000","mixed":"151424000","cycle_endpoint_states":364,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,4,4,11],"source":"path_base_results.json","path":"161035875","mixed":"161035875","cycle_endpoint_states":222,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,6,6,7],"source":"path_base_results.json","path":"89908000","mixed":"89908000","cycle_endpoint_states":222,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,2,6,12],"source":"path_base_results.json","path":"397488000","mixed":"397488000","cycle_endpoint_states":164,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,3,3,3,3,10],"source":"path_base_results.json","path":"5757424400/81","mixed":"5757424400/81","cycle_endpoint_states":164,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,3,3,3,12],"source":"path_base_results.json","path":"1612078832/9","mixed":"1612078832/9","cycle_endpoint_states":180,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,3,3,4,11],"source":"path_base_results.json","path":"860484625/6","mixed":"860484625/6","cycle_endpoint_states":364,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,3,3,5,10],"source":"path_base_results.json","path":"121896320","mixed":"121896320","cycle_endpoint_states":364,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,3,5,12],"source":"path_base_results.json","path":"319977840","mixed":"319977840","cycle_endpoint_states":272,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,3,6,11],"source":"path_base_results.json","path":"850281250/3","mixed":"850281250/3","cycle_endpoint_states":272,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,4,4,4,9],"source":"path_base_results.json","path":"182507325/2","mixed":"182507325/2","cycle_endpoint_states":180,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,4,4,12],"source":"path_base_results.json","path":"300600300","mixed":"300600300","cycle_endpoint_states":164,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,4,7,9],"source":"path_base_results.json","path":"204701250","mixed":"204701250","cycle_endpoint_states":272,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,5,7,8],"source":"path_base_results.json","path":"173394000","mixed":"173394000","cycle_endpoint_states":272,"min_even_slope":"1","marks":0}
{"D":13,"sp":[2,8,11],"source":"path_base_results.json","path":"2495390625/4","mixed":"2495390625/4","cycle_endpoint_states":112,"min_even_slope":"1","marks":0}
{"D":13,"sp":[3,3,4,4,9],"source":"path_base_results.json","path":"2925647725/36","mixed":"2925647725/36","cycle_endpoint_states":222,"min_even_slope":"1","marks":0}
{"D":13,"sp":[3,3,4,12],"source":"path_base_results.json","path":"2409356950/9","mixed":"2409356950/9","cycle_endpoint_states":164,"min_even_slope":"1","marks":0}
{"D":13,"sp":[3,3,6,10],"source":"path_base_results.json","path":"5441800000/27","mixed":"5441800000/27","cycle_endpoint_states":164,"min_even_slope":"1","marks":0}
{"D":13,"sp":[3,6,6,7],"source":"path_base_results.json","path":"3231068750/27","mixed":"3231068750/27","cycle_endpoint_states":164,"min_even_slope":"1","marks":0}
{"D":13,"sp":[3,6,12],"source":"path_base_results.json","path":"4761575000/9","mixed":"4761575000/9","cycle_endpoint_states":112,"min_even_slope":"1","marks":0}
{"D":13,"sp":[4,5,5,8],"source":"path_base_results.json","path":"122972850","mixed":"122972850","cycle_endpoint_states":164,"min_even_slope":"1","marks":0}
{"D":13,"sp":[4,5,12],"source":"path_base_results.json","path":"478227750","mixed":"478227750","cycle_endpoint_states":112,"min_even_slope":"1","marks":0}
{"D":13,"sp":[4,8,9],"source":"path_base_results.json","path":"2828109375/8","mixed":"2828109375/8","cycle_endpoint_states":112,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,2,2,2,2,2,2,13],"source":"path_base_results.json","path":"4093505325","mixed":"4093505325","cycle_endpoint_states":48,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,2,2,2,2,3,13],"source":"path_base_results.json","path":"5248083750","mixed":"5248083750","cycle_endpoint_states":202,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,2,2,2,3,4,11],"source":"path_base_results.json","path":"5929527240","mixed":"5929527240","cycle_endpoint_states":474,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,2,2,2,4,13],"source":"path_base_results.json","path":"7557240600","mixed":"7557240600","cycle_endpoint_states":236,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,2,2,3,3,3,11],"source":"path_base_results.json","path":"22876262500/9","mixed":"22876262500/9","cycle_endpoint_states":318,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,2,2,3,3,13],"source":"path_base_results.json","path":"6728312500","mixed":"6728312500","cycle_endpoint_states":318,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,2,2,5,5,9],"source":"path_base_results.json","path":"73577380604/25","mixed":"73577380604/25","cycle_endpoint_states":318,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,2,2,5,13],"source":"path_base_results.json","path":"12033452340","mixed":"12033452340","cycle_endpoint_states":236,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,2,3,3,4,11],"source":"path_base_results.json","path":"3800979000","mixed":"3800979000","cycle_endpoint_states":628,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,2,3,4,13],"source":"path_base_results.json","path":"10061415000","mixed":"10061415000","cycle_endpoint_states":474,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,2,3,6,11],"source":"path_base_results.json","path":"7525938420","mixed":"7525938420","cycle_endpoint_states":474,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,2,5,6,9],"source":"path_base_results.json","path":"24361741404/5","mixed":"24361741404/5","cycle_endpoint_states":474,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,2,6,13],"source":"path_base_results.json","path":"19921601700","mixed":"19921601700","cycle_endpoint_states":202,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,3,3,3,3,11],"source":"path_base_results.json","path":"3384062500","mixed":"3384062500","cycle_endpoint_states":236,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,3,3,3,13],"source":"path_base_results.json","path":"8957812500","mixed":"8957812500","cycle_endpoint_states":236,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,3,4,4,11],"source":"path_base_results.json","path":"11805076080","mixed":"11805076080","cycle_endpoint_states":474,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,3,5,5,9],"source":"path_base_results.json","path":"3918322044","mixed":"3918322044","cycle_endpoint_states":474,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,3,5,13],"source":"path_base_results.json","path":"16020868500","mixed":"16020868500","cycle_endpoint_states":336,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,3,7,11],"source":"path_base_results.json","path":"13772588760","mixed":"13772588760","cycle_endpoint_states":336,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,4,4,13],"source":"path_base_results.json","path":"15045685200","mixed":"15045685200","cycle_endpoint_states":202,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,5,7,9],"source":"path_base_results.json","path":"16946518680","mixed":"16946518680","cycle_endpoint_states":336,"min_even_slope":"1","marks":0}
{"D":14,"sp":[2,7,13],"source":"path_base_results.json","path":"17553299400","mixed":"17553299400","cycle_endpoint_states":134,"min_even_slope":"1","marks":0}
{"D":14,"sp":[3,3,3,4,11],"source":"path_base_results.json","path":"5060475000","mixed":"5060475000","cycle_endpoint_states":236,"min_even_slope":"1","marks":0}
{"D":14,"sp":[3,3,4,13],"source":"path_base_results.json","path":"13395375000","mixed":"13395375000","cycle_endpoint_states":202,"min_even_slope":"1","marks":0}
{"D":14,"sp":[3,3,6,11],"source":"path_base_results.json","path":"10019740500","mixed":"10019740500","cycle_endpoint_states":202,"min_even_slope":"1","marks":0}
{"D":14,"sp":[3,5,6,9],"source":"path_base_results.json","path":"6486854220","mixed":"6486854220","cycle_endpoint_states":336,"min_even_slope":"1","marks":0}
{"D":14,"sp":[3,6,13],"source":"path_base_results.json","path":"26522842500","mixed":"26522842500","cycle_endpoint_states":134,"min_even_slope":"1","marks":0}
{"D":14,"sp":[4,5,13],"source":"path_base_results.json","path":"23957360280","mixed":"23957360280","cycle_endpoint_states":134,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,2,2,2,2,2,2,13],"source":"path_base_results.json","path":"201603326400","mixed":"201603326400","cycle_endpoint_states":56,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,2,2,2,2,2,14],"source":"path_base_results.json","path":"216850636800","mixed":"216850636800","cycle_endpoint_states":92,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,2,2,2,2,3,13],"source":"path_base_results.json","path":"148116729600","mixed":"148116729600","cycle_endpoint_states":242,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,2,2,2,3,14],"source":"path_base_results.json","path":"278807961600","mixed":"278807961600","cycle_endpoint_states":292,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,2,2,2,4,13],"source":"path_base_results.json","path":"221587329600","mixed":"221587329600","cycle_endpoint_states":292,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,2,2,3,3,13],"source":"path_base_results.json","path":"197237073600","mixed":"197237073600","cycle_endpoint_states":416,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,2,2,4,4,11],"source":"path_base_results.json","path":"123828213600","mixed":"123828213600","cycle_endpoint_states":416,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,2,2,4,14],"source":"path_base_results.json","path":"417105561600","mixed":"417105561600","cycle_endpoint_states":310,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,2,2,5,13],"source":"path_base_results.json","path":"353078712000","mixed":"353078712000","cycle_endpoint_states":310,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,2,3,3,14],"source":"path_base_results.json","path":"371269785600","mixed":"371269785600","cycle_endpoint_states":416,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,2,3,4,13],"source":"path_base_results.json","path":"295072923600","mixed":"295072923600","cycle_endpoint_states":676,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,2,4,5,11],"source":"path_base_results.json","path":"620113032000","mixed":"620113032000","cycle_endpoint_states":676,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,2,5,14],"source":"path_base_results.json","path":"664618752000","mixed":"664618752000","cycle_endpoint_states":292,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,2,6,13],"source":"path_base_results.json","path":"585101865600","mixed":"585101865600","cycle_endpoint_states":292,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,3,3,3,13],"source":"path_base_results.json","path":"262647327600","mixed":"262647327600","cycle_endpoint_states":416,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,3,4,4,11],"source":"path_base_results.json","path":"164893692600","mixed":"164893692600","cycle_endpoint_states":816,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,3,4,14],"source":"path_base_results.json","path":"555431385600","mixed":"555431385600","cycle_endpoint_states":584,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,3,5,13],"source":"path_base_results.json","path":"243191970000","mixed":"243191970000","cycle_endpoint_states":584,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,4,4,13],"source":"path_base_results.json","path":"441438461100","mixed":"441438461100","cycle_endpoint_states":358,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,4,6,11],"source":"path_base_results.json","path":"1027615881600","mixed":"1027615881600","cycle_endpoint_states":584,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,2,6,14],"source":"path_base_results.json","path":"1101368217600","mixed":"1101368217600","cycle_endpoint_states":242,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,3,3,3,14],"source":"path_base_results.json","path":"494394969600","mixed":"494394969600","cycle_endpoint_states":292,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,3,3,4,13],"source":"path_base_results.json","path":"392928740100","mixed":"392928740100","cycle_endpoint_states":584,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,3,4,5,11],"source":"path_base_results.json","path":"362403720000","mixed":"362403720000","cycle_endpoint_states":944,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,3,5,14],"source":"path_base_results.json","path":"457773120000","mixed":"457773120000","cycle_endpoint_states":400,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,3,6,13],"source":"path_base_results.json","path":"779140749600","mixed":"779140749600","cycle_endpoint_states":400,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,4,4,4,11],"source":"path_base_results.json","path":"246686198850","mixed":"246686198850","cycle_endpoint_states":292,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,4,4,14],"source":"path_base_results.json","path":"830942985600","mixed":"830942985600","cycle_endpoint_states":242,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,4,5,13],"source":"path_base_results.json","path":"703390954500","mixed":"703390954500","cycle_endpoint_states":400,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,7,7,8],"source":"path_base_results.json","path":"2576766139200/7","mixed":"2576766139200/7","cycle_endpoint_states":242,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,7,14],"source":"path_base_results.json","path":"1874011737600","mixed":"1874011737600","cycle_endpoint_states":156,"min_even_slope":"1","marks":0}
{"D":15,"sp":[2,8,13],"source":"path_base_results.json","path":"1726013188350","mixed":"1726013188350","cycle_endpoint_states":156,"min_even_slope":"1","marks":0}
{"D":15,"sp":[3,3,4,4,11],"source":"path_base_results.json","path":"219577825350","mixed":"219577825350","cycle_endpoint_states":358,"min_even_slope":"1","marks":0}
{"D":15,"sp":[3,3,4,14],"source":"path_base_results.json","path":"739630569600","mixed":"739630569600","cycle_endpoint_states":242,"min_even_slope":"1","marks":0}
{"D":15,"sp":[3,4,6,11],"source":"path_base_results.json","path":"1161072489600","mixed":"1161072489600","cycle_endpoint_states":400,"min_even_slope":"1","marks":0}
{"D":15,"sp":[3,6,14],"source":"path_base_results.json","path":"1466617881600","mixed":"1466617881600","cycle_endpoint_states":156,"min_even_slope":"1","marks":0}
{"D":15,"sp":[4,4,5,11],"source":"path_base_results.json","path":"393071415750","mixed":"393071415750","cycle_endpoint_states":242,"min_even_slope":"1","marks":0}
{"D":15,"sp":[4,5,14],"source":"path_base_results.json","path":"1324030032000","mixed":"1324030032000","cycle_endpoint_states":156,"min_even_slope":"1","marks":0}
{"D":15,"sp":[4,8,11],"source":"path_base_results.json","path":"964536781725","mixed":"964536781725","cycle_endpoint_states":156,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,2,2,2,2,2,2,15],"source":"path_base_results.json","path":"12640860000000","mixed":"12640860000000","cycle_endpoint_states":134,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,2,2,2,2,3,3,13],"source":"path_base_results.json","path":"6272143200000","mixed":"6272143200000","cycle_endpoint_states":512,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,2,2,2,2,3,15],"source":"path_base_results.json","path":"16835752800000","mixed":"16835752800000","cycle_endpoint_states":382,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,2,2,2,3,4,13],"source":"path_base_results.json","path":"19075966560000","mixed":"19075966560000","cycle_endpoint_states":878,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,2,2,2,4,15],"source":"path_base_results.json","path":"25195574880000","mixed":"25195574880000","cycle_endpoint_states":382,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,2,2,3,3,3,13],"source":"path_base_results.json","path":"8353565536000","mixed":"8353565536000","cycle_endpoint_states":594,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,2,2,3,3,15],"source":"path_base_results.json","path":"22422728544000","mixed":"22422728544000","cycle_endpoint_states":512,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,2,2,3,5,13],"source":"path_base_results.json","path":"30412540972800","mixed":"30412540972800","cycle_endpoint_states":832,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,2,2,5,5,11],"source":"path_base_results.json","path":"9924092317440","mixed":"9924092317440","cycle_endpoint_states":512,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,2,2,5,15],"source":"path_base_results.json","path":"40168945094400","mixed":"40168945094400","cycle_endpoint_states":348,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,2,3,3,4,13],"source":"path_base_results.json","path":"12501542905600","mixed":"12501542905600","cycle_endpoint_states":1002,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,2,3,4,15],"source":"path_base_results.json","path":"33556773062400","mixed":"33556773062400","cycle_endpoint_states":694,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,2,3,6,13],"source":"path_base_results.json","path":"24818333945600","mixed":"24818333945600","cycle_endpoint_states":694,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,2,6,15],"source":"path_base_results.json","path":"66617633222400","mixed":"66617633222400","cycle_endpoint_states":280,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,3,3,3,3,13],"source":"path_base_results.json","path":"300394216674560/27","mixed":"300394216674560/27","cycle_endpoint_states":382,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,3,3,3,15],"source":"path_base_results.json","path":"268773772814080/9","mixed":"268773772814080/9","cycle_endpoint_states":348,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,3,3,5,13],"source":"path_base_results.json","path":"19931031260928","mixed":"19931031260928","cycle_endpoint_states":694,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,3,4,4,13],"source":"path_base_results.json","path":"38021933940480","mixed":"38021933940480","cycle_endpoint_states":694,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,3,5,5,11],"source":"path_base_results.json","path":"66087103654656/5","mixed":"66087103654656/5","cycle_endpoint_states":694,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,3,5,15],"source":"path_base_results.json","path":"53499083910912","mixed":"53499083910912","cycle_endpoint_states":464,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,4,4,15],"source":"path_base_results.json","path":"50219446583040","mixed":"50219446583040","cycle_endpoint_states":280,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,7,7,9],"source":"path_base_results.json","path":"1074623811936000/49","mixed":"1074623811936000/49","cycle_endpoint_states":280,"min_even_slope":"1","marks":0}
{"D":16,"sp":[2,7,15],"source":"path_base_results.json","path":"794287165344000/7","mixed":"794287165344000/7","cycle_endpoint_states":178,"min_even_slope":"1","marks":0}
{"D":16,"sp":[3,3,3,4,13],"source":"path_base_results.json","path":"449555482885376/27","mixed":"449555482885376/27","cycle_endpoint_states":348,"min_even_slope":"1","marks":0}
{"D":16,"sp":[3,3,4,15],"source":"path_base_results.json","path":"402233853107968/9","mixed":"402233853107968/9","cycle_endpoint_states":280,"min_even_slope":"1","marks":0}
{"D":16,"sp":[3,3,6,13],"source":"path_base_results.json","path":"892467288683776/27","mixed":"892467288683776/27","cycle_endpoint_states":280,"min_even_slope":"1","marks":0}
{"D":16,"sp":[3,4,5,13],"source":"path_base_results.json","path":"303089130554112/5","mixed":"303089130554112/5","cycle_endpoint_states":464,"min_even_slope":"1","marks":0}
{"D":16,"sp":[3,6,15],"source":"path_base_results.json","path":"798523363559168/9","mixed":"798523363559168/9","cycle_endpoint_states":178,"min_even_slope":"1","marks":0}
{"D":16,"sp":[3,8,13],"source":"path_base_results.json","path":"149139095986944","mixed":"149139095986944","cycle_endpoint_states":178,"min_even_slope":"1","marks":0}
{"D":16,"sp":[4,5,5,11],"source":"path_base_results.json","path":"494513844588288/25","mixed":"494513844588288/25","cycle_endpoint_states":280,"min_even_slope":"1","marks":0}
{"D":16,"sp":[4,5,15],"source":"path_base_results.json","path":"400320731333376/5","mixed":"400320731333376/5","cycle_endpoint_states":178,"min_even_slope":"1","marks":0}
{"D":16,"sp":[5,8,11],"source":"path_base_results.json","path":"149139095986944","mixed":"149139095986944","cycle_endpoint_states":178,"min_even_slope":"1","marks":0}
{"D":16,"sp":[7,8,9],"source":"path_base_results.json","path":"214924762387200","mixed":"214924762387200","cycle_endpoint_states":178,"min_even_slope":"1","marks":0}
{"D":16,"sp":[8,15],"source":"path_base_results.json","path":"196983217005312","mixed":"196983217005312","cycle_endpoint_states":62,"min_even_slope":"1","marks":0}
{"D":10,"sp":[2,3,3,5,7],"source":"path_marked_results.json","path":"9100/3","mixed":"9100/3","cycle_endpoint_states":80,"min_even_slope":"1","marks":1}
{"D":10,"sp":[2,3,4,4,7],"source":"path_marked_results.json","path":"3900","mixed":"3900","cycle_endpoint_states":46,"min_even_slope":"1","marks":1}
{"D":10,"sp":[2,4,6,7],"source":"path_marked_results.json","path":"15925/6","mixed":"15925/6","cycle_endpoint_states":80,"min_even_slope":"1","marks":1}
{"D":10,"sp":[3,3,3,4,7],"source":"path_marked_results.json","path":"35360/9","mixed":"28925/9","cycle_endpoint_states":20,"min_even_slope":"1","marks":1}
{"D":10,"sp":[5,6,7],"source":"path_marked_results.json","path":"15400","mixed":"15400","cycle_endpoint_states":46,"min_even_slope":"1","marks":1}
{"D":11,"sp":[2,2,2,2,5,9],"source":"path_marked_results.json","path":"158015","mixed":"139392","cycle_endpoint_states":28,"min_even_slope":"1","marks":1}
{"D":11,"sp":[2,2,2,3,5,8],"source":"path_marked_results.json","path":"323323/3","mixed":"312664/3","cycle_endpoint_states":68,"min_even_slope":"1","marks":1}
{"D":11,"sp":[2,2,3,4,4,7],"source":"path_marked_results.json","path":"253935/4","mixed":"219373/4","cycle_endpoint_states":86,"min_even_slope":"1","marks":1}
{"D":11,"sp":[2,2,4,6,7],"source":"path_marked_results.json","path":"130680","mixed":"130680","cycle_endpoint_states":144,"min_even_slope":"1","marks":1}
{"D":11,"sp":[2,4,5,9],"source":"path_marked_results.json","path":"722007/10","mixed":"722007/10","cycle_endpoint_states":144,"min_even_slope":"1","marks":1}
{"D":11,"sp":[3,3,4,4,7],"source":"path_marked_results.json","path":"1806805/24","mixed":"4904977/72","cycle_endpoint_states":144,"min_even_slope":"1","marks":2}
{"D":11,"sp":[3,4,6,7],"source":"path_marked_results.json","path":"534820/3","mixed":"534820/3","cycle_endpoint_states":144,"min_even_slope":"1","marks":1}
{"D":12,"sp":[3,7,10],"source":"path_marked_results.json","path":"34660080","mixed":"34660080","cycle_endpoint_states":90,"min_even_slope":"1","marks":1}
{"D":13,"sp":[2,2,2,2,3,4,10],"source":"path_marked_results.json","path":"96370560","mixed":"96370560","cycle_endpoint_states":272,"min_even_slope":"1","marks":1}
{"D":13,"sp":[2,2,2,2,5,11],"source":"path_marked_results.json","path":"64393056","mixed":"64393056","cycle_endpoint_states":164,"min_even_slope":"1","marks":1}
{"D":13,"sp":[2,2,2,4,5,9],"source":"path_marked_results.json","path":"361032672/5","mixed":"361032672/5","cycle_endpoint_states":364,"min_even_slope":"1","marks":1}
{"D":13,"sp":[2,2,3,3,4,10],"source":"path_marked_results.json","path":"176605000/3","mixed":"176605000/3","cycle_endpoint_states":712,"min_even_slope":"1","marks":2}
{"D":13,"sp":[2,2,4,6,9],"source":"path_marked_results.json","path":"141581440","mixed":"141581440","cycle_endpoint_states":364,"min_even_slope":"1","marks":1}
{"D":13,"sp":[2,2,5,6,8],"source":"path_marked_results.json","path":"183980160","mixed":"183980160","cycle_endpoint_states":364,"min_even_slope":"1","marks":1}
{"D":13,"sp":[2,3,4,4,10],"source":"path_marked_results.json","path":"125147880","mixed":"125147880","cycle_endpoint_states":364,"min_even_slope":"1","marks":1}
{"D":13,"sp":[2,3,5,5,8],"source":"path_marked_results.json","path":"1598583168/25","mixed":"1598583168/25","cycle_endpoint_states":592,"min_even_slope":"1","marks":2}
{"D":13,"sp":[2,4,5,11],"source":"path_marked_results.json","path":"122972850","mixed":"122972850","cycle_endpoint_states":272,"min_even_slope":"1","marks":1}
{"D":13,"sp":[2,4,6,10],"source":"path_marked_results.json","path":"133848000","mixed":"133848000","cycle_endpoint_states":272,"min_even_slope":"1","marks":1}
{"D":13,"sp":[3,3,3,4,10],"source":"path_marked_results.json","path":"2030957500/27","mixed":"2030957500/27","cycle_endpoint_states":364,"min_even_slope":"1","marks":2}
{"D":13,"sp":[3,4,6,9],"source":"path_marked_results.json","path":"660790000/3","mixed":"660790000/3","cycle_endpoint_states":272,"min_even_slope":"1","marks":1}
{"D":13,"sp":[3,5,6,8],"source":"path_marked_results.json","path":"212940000","mixed":"212940000","cycle_endpoint_states":272,"min_even_slope":"1","marks":1}
{"D":13,"sp":[4,4,5,9],"source":"path_marked_results.json","path":"658132475/8","mixed":"658132475/8","cycle_endpoint_states":272,"min_even_slope":"1","marks":2}
{"D":13,"sp":[6,7,8],"source":"path_marked_results.json","path":"361237500","mixed":"361237500","cycle_endpoint_states":112,"min_even_slope":"1","marks":1}
{"D":14,"sp":[2,2,2,2,2,3,3,11],"source":"path_marked_results.json","path":"24505052390/9","mixed":"24505052390/9","cycle_endpoint_states":336,"min_even_slope":"1","marks":1}
{"D":14,"sp":[2,2,2,3,5,11],"source":"path_marked_results.json","path":"25177684896/5","mixed":"25177684896/5","cycle_endpoint_states":520,"min_even_slope":"1","marks":1}
{"D":14,"sp":[2,3,3,5,11],"source":"path_marked_results.json","path":"3227908320","mixed":"3227908320","cycle_endpoint_states":474,"min_even_slope":"1","marks":1}
{"D":14,"sp":[4,5,5,9],"source":"path_marked_results.json","path":"80922639168/25","mixed":"80922639168/25","cycle_endpoint_states":202,"min_even_slope":"1","marks":1}
{"D":14,"sp":[5,6,11],"source":"path_marked_results.json","path":"61091268714/5","mixed":"61091268714/5","cycle_endpoint_states":134,"min_even_slope":"1","marks":1}
{"D":14,"sp":[5,8,9],"source":"path_marked_results.json","path":"33274111500","mixed":"33274111500","cycle_endpoint_states":134,"min_even_slope":"1","marks":1}
{"D":15,"sp":[2,4,7,11],"source":"path_marked_results.json","path":"368673879600","mixed":"368673879600","cycle_endpoint_states":400,"min_even_slope":"1","marks":1}
{"D":16,"sp":[2,2,5,6,11],"source":"path_marked_results.json","path":"18790351507200","mixed":"18790351507200","cycle_endpoint_states":694,"min_even_slope":"1","marks":1}
{"D":16,"sp":[2,3,7,13],"source":"path_marked_results.json","path":"26789020512000","mixed":"26789020512000","cycle_endpoint_states":464,"min_even_slope":"1","marks":1}
{"D":16,"sp":[2,5,7,11],"source":"path_marked_results.json","path":"45481562208000","mixed":"45481562208000","cycle_endpoint_states":464,"min_even_slope":"1","marks":1}
{"D":16,"sp":[3,5,6,11],"source":"path_marked_results.json","path":"225233680066304/9","mixed":"225233680066304/9","cycle_endpoint_states":464,"min_even_slope":"1","marks":1}
{"D":17,"sp":[2,2,2,3,5,14],"source":"path_marked_results.json","path":"1063574331038208","mixed":"1063574331038208","cycle_endpoint_states":988,"min_even_slope":"1","marks":1}
{"D":17,"sp":[2,2,2,4,5,13],"source":"path_marked_results.json","path":"918078842951424","mixed":"918078842951424","cycle_endpoint_states":988,"min_even_slope":"1","marks":1}
{"D":17,"sp":[2,2,7,15],"source":"path_marked_results.json","path":"13368029091842304/7","mixed":"13368029091842304/7","cycle_endpoint_states":320,"min_even_slope":"1","marks":1}
{"D":17,"sp":[2,3,3,5,14],"source":"path_marked_results.json","path":"686891755462176","mixed":"686891755462176","cycle_endpoint_states":804,"min_even_slope":"1","marks":1}
{"D":17,"sp":[2,5,7,12],"source":"path_marked_results.json","path":"1662758552747655","mixed":"1662758552747655","cycle_endpoint_states":528,"min_even_slope":"1","marks":1}
{"D":17,"sp":[3,4,5,14],"source":"path_marked_results.json","path":"1325320866652860","mixed":"1325320866652860","cycle_endpoint_states":528,"min_even_slope":"1","marks":1}
{"D":17,"sp":[3,8,14],"source":"path_marked_results.json","path":"3471078460281300","mixed":"3471078460281300","cycle_endpoint_states":200,"min_even_slope":"1","marks":1}
{"D":17,"sp":[4,4,5,13],"source":"path_marked_results.json","path":"12956080278682233/16","mixed":"12956080278682233/16","cycle_endpoint_states":320,"min_even_slope":"1","marks":1}
{"D":17,"sp":[5,6,14],"source":"path_marked_results.json","path":"2500296194131659","mixed":"2500296194131659","cycle_endpoint_states":200,"min_even_slope":"1","marks":1}
{"D":18,"sp":[5,8,13],"source":"path_marked_results.json","path":"230738411900390625","mixed":"230738411900390625","cycle_endpoint_states":222,"min_even_slope":"1","marks":1}
{"D":18,"sp":[7,8,11],"source":"path_marked_results.json","path":"419524385273437500","mixed":"419524385273437500","cycle_endpoint_states":222,"min_even_slope":"1","marks":1}
{"D":19,"sp":[2,2,7,17],"source":"path_marked_results.json","path":"10326359231595317160","mixed":"10326359231595317160","cycle_endpoint_states":398,"min_even_slope":"1","marks":1}
{"D":19,"sp":[2,3,7,16],"source":"path_marked_results.json","path":"15776382159381734550","mixed":"15776382159381734550","cycle_endpoint_states":656,"min_even_slope":"1","marks":1}
{"D":19,"sp":[2,4,7,15],"source":"path_marked_results.json","path":"84692595494751206952/7","mixed":"84692595494751206952/7","cycle_endpoint_states":656,"min_even_slope":"1","marks":1}
{"D":19,"sp":[2,6,7,13],"source":"path_marked_results.json","path":"59125900705430644800/7","mixed":"59125900705430644800/7","cycle_endpoint_states":656,"min_even_slope":"1","marks":1}
{"D":19,"sp":[4,5,5,14],"source":"path_marked_results.json","path":"89630207287429389966/25","mixed":"89630207287429389966/25","cycle_endpoint_states":398,"min_even_slope":"1","marks":1}
{"D":19,"sp":[5,8,14],"source":"path_marked_results.json","path":"73892996203985905275/2","mixed":"73892996203985905275/2","cycle_endpoint_states":244,"min_even_slope":"1","marks":1}
{"D":19,"sp":[6,8,13],"source":"path_marked_results.json","path":"109840940303222291625/4","mixed":"109840940303222291625/4","cycle_endpoint_states":244,"min_even_slope":"1","marks":1}
{"D":19,"sp":[7,8,12],"source":"path_marked_results.json","path":"61527890421588764745/2","mixed":"61527890421588764745/2","cycle_endpoint_states":244,"min_even_slope":"1","marks":1}
{"D":20,"sp":[3,8,17],"source":"path_marked_results.json","path":"2471427287464170063600","mixed":"2471427287464170063600","cycle_endpoint_states":266,"min_even_slope":"1","marks":1}
{"D":21,"sp":[2,2,2,4,5,17],"source":"path_marked_results.json","path":"34536390031806098436000","mixed":"34536390031806098436000","cycle_endpoint_states":1612,"min_even_slope":"1","marks":1}
{"D":21,"sp":[2,2,5,6,16],"source":"path_marked_results.json","path":"63173055347199956340000","mixed":"63173055347199956340000","cycle_endpoint_states":1244,"min_even_slope":"1","marks":1}
{"D":21,"sp":[2,3,4,5,17],"source":"path_marked_results.json","path":"46019739717381626165970","mixed":"46019739717381626165970","cycle_endpoint_states":2000,"min_even_slope":"1","marks":1}
{"D":21,"sp":[3,5,6,16],"source":"path_marked_results.json","path":"84178096250143941823050","mixed":"84178096250143941823050","cycle_endpoint_states":784,"min_even_slope":"1","marks":1}
{"D":21,"sp":[4,4,5,17],"source":"path_marked_results.json","path":"478553307340808448750645/16","mixed":"478553307340808448750645/16","cycle_endpoint_states":476,"min_even_slope":"1","marks":1}
{"D":22,"sp":[2,3,7,19],"source":"path_marked_results.json","path":"10101180899450282041501200","mixed":"10101180899450282041501200","cycle_endpoint_states":848,"min_even_slope":"1","marks":1}
{"D":22,"sp":[2,5,7,17],"source":"path_marked_results.json","path":"47681057011232727884865492/7","mixed":"47681057011232727884865492/7","cycle_endpoint_states":848,"min_even_slope":"1","marks":1}
{"D":22,"sp":[7,8,15],"source":"path_marked_results.json","path":"9538108315528222400674275","mixed":"9538108315528222400674275","cycle_endpoint_states":310,"min_even_slope":"1","marks":1}
{"D":23,"sp":[2,4,7,19],"source":"path_marked_results.json","path":"957273124904906141601562500","mixed":"957273124904906141601562500","cycle_endpoint_states":912,"min_even_slope":"1","marks":1}
{"D":23,"sp":[3,8,20],"source":"path_marked_results.json","path":"3734218722837211029052734375/2","mixed":"3734218722837211029052734375/2","cycle_endpoint_states":332,"min_even_slope":"1","marks":1}
{"D":23,"sp":[5,8,18],"source":"path_marked_results.json","path":"1294529157250233156738281250","mixed":"1294529157250233156738281250","cycle_endpoint_states":332,"min_even_slope":"1","marks":1}
{"D":25,"sp":[2,3,7,22],"source":"path_marked_results.json","path":"10789876025288952321369904110000","mixed":"10789876025288952321369904110000","cycle_endpoint_states":1040,"min_even_slope":"1","marks":1}
{"D":25,"sp":[2,6,7,19],"source":"path_marked_results.json","path":"18533404042850086093452391142500/3","mixed":"18533404042850086093452391142500/3","cycle_endpoint_states":1040,"min_even_slope":"1","marks":1}
{"D":25,"sp":[6,8,19],"source":"path_marked_results.json","path":"146543948270349959080367315083125/8","mixed":"146543948270349959080367315083125/8","cycle_endpoint_states":376,"min_even_slope":"1","marks":1}
{"D":25,"sp":[7,8,18],"source":"path_marked_results.json","path":"20864989297669404629907693360000","mixed":"20864989297669404629907693360000","cycle_endpoint_states":376,"min_even_slope":"1","marks":1}
{"D":26,"sp":[2,2,5,6,21],"source":"path_marked_results.json","path":"688172014129733584785601341165000","mixed":"688172014129733584785601341165000","cycle_endpoint_states":1794,"min_even_slope":"1","marks":1}
{"D":26,"sp":[3,5,6,21],"source":"path_marked_results.json","path":"917195660432108921802249467504712","mixed":"917195660432108921802249467504712","cycle_endpoint_states":1104,"min_even_slope":"1","marks":1}
{"D":26,"sp":[3,8,23],"source":"path_marked_results.json","path":"2299617147682794540822685906557024","mixed":"2299617147682794540822685906557024","cycle_endpoint_states":398,"min_even_slope":"1","marks":1}
{"D":27,"sp":[2,4,7,23],"source":"path_marked_results.json","path":"140159686821805379502634426531646400","mixed":"140159686821805379502634426531646400","cycle_endpoint_states":1168,"min_even_slope":"1","marks":1}
{"D":27,"sp":[2,5,7,22],"source":"path_marked_results.json","path":"986000790390300553610790830258756352/7","mixed":"986000790390300553610790830258756352/7","cycle_endpoint_states":1168,"min_even_slope":"1","marks":1}
{"D":28,"sp":[5,8,23],"source":"path_marked_results.json","path":"32923777939148943987220458984375000000","mixed":"32923777939148943987220458984375000000","cycle_endpoint_states":442,"min_even_slope":"1","marks":1}
{"D":29,"sp":[3,8,26],"source":"path_marked_results.json","path":"4316308165489575659463870642672741986616","mixed":"4316308165489575659463870642672741986616","cycle_endpoint_states":464,"min_even_slope":"1","marks":1}
{"D":29,"sp":[7,8,22],"source":"path_marked_results.json","path":"2687005649144614162654362029960393992800","mixed":"2687005649144614162654362029960393992800","cycle_endpoint_states":464,"min_even_slope":"1","marks":1}
{"D":31,"sp":[2,2,5,6,26],"source":"path_marked_results.json","path":"24262071204938373027470294788371342687943200","mixed":"24262071204938373027470294788371342687943200","cycle_endpoint_states":2344,"min_even_slope":"1","marks":1}
{"D":31,"sp":[2,4,7,27],"source":"path_marked_results.json","path":"41976845304692879509720892100663190926940240","mixed":"41976845304692879509720892100663190926940240","cycle_endpoint_states":1424,"min_even_slope":"1","marks":1}
{"D":31,"sp":[2,6,7,25],"source":"path_marked_results.json","path":"290711603187743719668438710767806623993033700/7","mixed":"290711603187743719668438710767806623993033700/7","cycle_endpoint_states":1424,"min_even_slope":"1","marks":1}
{"D":31,"sp":[3,5,6,26],"source":"path_marked_results.json","path":"32340442320953038713283552201240171234780584","mixed":"32340442320953038713283552201240171234780584","cycle_endpoint_states":1424,"min_even_slope":"1","marks":1}
{"D":32,"sp":[2,5,7,27],"source":"path_marked_results.json","path":"6090214055166411185903853487346266287760653312","mixed":"6090214055166411185903853487346266287760653312","cycle_endpoint_states":1488,"min_even_slope":"1","marks":1}
{"D":33,"sp":[5,8,28],"source":"path_marked_results.json","path":"6848734472327696989168073529105842113494873046875/4","mixed":"6848734472327696989168073529105842113494873046875/4","cycle_endpoint_states":552,"min_even_slope":"1","marks":1}
{"D":36,"sp":[7,8,29],"source":"path_marked_results.json","path":"6639870660848721038776365275295598444605821898688384896","mixed":"6639870660848721038776365275295598444605821898688384896","cycle_endpoint_states":618,"min_even_slope":"1","marks":1}
{"D":37,"sp":[2,5,7,32],"source":"path_marked_results.json","path":"659904601251815647805656547378644423159729313862083669178","mixed":"659904601251815647805656547378644423159729313862083669178","cycle_endpoint_states":1808,"min_even_slope":"1","marks":1}
{"D":37,"sp":[2,6,7,31],"source":"path_marked_results.json","path":"4558519082370885925750905190920723057617706729754642730922/7","mixed":"4558519082370885925750905190920723057617706729754642730922/7","cycle_endpoint_states":1808,"min_even_slope":"1","marks":1}
{"D":38,"sp":[5,8,33],"source":"path_marked_results.json","path":"216842152126581512894265557633843855001032352447509765625000","mixed":"216842152126581512894265557633843855001032352447509765625000","cycle_endpoint_states":662,"min_even_slope":"1","marks":1}
{"D":43,"sp":[2,6,7,37],"source":"path_marked_results.json","path":"31336504641466511580720527331423298589397276506060734391212463378906250","mixed":"31336504641466511580720527331423298589397276506060734391212463378906250","cycle_endpoint_states":2192,"min_even_slope":"1","marks":1}
{"D":43,"sp":[5,8,38],"source":"path_marked_results.json","path":"58487792827330288341696153440850770423248597973724827170372009277343750","mixed":"58487792827330288341696153440850770423248597973724827170372009277343750","cycle_endpoint_states":772,"min_even_slope":"1","marks":1}
{"D":43,"sp":[7,8,36],"source":"path_marked_results.json","path":"219157200182408198080355586716599651527113864172133617103099822998046875/4","mixed":"219157200182408198080355586716599651527113864172133617103099822998046875/4","cycle_endpoint_states":772,"min_even_slope":"1","marks":1}
{"D":50,"sp":[7,8,43],"source":"path_marked_results.json","path":"1641094151096653295317962045824406645303802148588882757209195826295796125864811943622500","mixed":"1641094151096653295317962045824406645303802148588882757209195826295796125864811943622500","cycle_endpoint_states":926,"min_even_slope":"1","marks":1}
{"D":57,"sp":[7,8,50],"source":"path_marked_results.json","path":"146045888931999152692958389391464904012764835116595459509965713044261189302449444261583295600698281315640","mixed":"146045888931999152692958389391464904012764835116595459509965713044261189302449444261583295600698281315640","cycle_endpoint_states":1080,"min_even_slope":"1","marks":1}
{"D":11,"sp":[2,2,3,5,9],"source":"path_conditional_marked_results.json","path":"92378","mixed":"88088","cycle_endpoint_states":144,"min_even_slope":"1","marks":1}
{"D":11,"sp":[3,4,5,8],"source":"path_conditional_marked_results.json","path":"396396/5","mixed":"396396/5","cycle_endpoint_states":144,"min_even_slope":"1","marks":1}
{"D":12,"sp":[5,7,8],"source":"path_conditional_marked_results.json","path":"10247328","mixed":"10247328","cycle_endpoint_states":90,"min_even_slope":"1","marks":1}
{"D":13,"sp":[2,2,3,5,11],"source":"path_conditional_marked_results.json","path":"82280016","mixed":"82280016","cycle_endpoint_states":364,"min_even_slope":"1","marks":1}
{"D":13,"sp":[2,3,4,5,9],"source":"path_conditional_marked_results.json","path":"284932648/5","mixed":"284932648/5","cycle_endpoint_states":592,"min_even_slope":"1","marks":1}
{"D":13,"sp":[3,4,5,10],"source":"path_conditional_marked_results.json","path":"569865296/5","mixed":"569865296/5","cycle_endpoint_states":272,"min_even_slope":"1","marks":1}
{"D":14,"sp":[3,4,5,11],"source":"path_conditional_marked_results.json","path":"6194021400","mixed":"6194021400","cycle_endpoint_states":336,"min_even_slope":"1","marks":1}
{"D":15,"sp":[2,2,7,13],"source":"path_conditional_marked_results.json","path":"480619389600","mixed":"480619389600","cycle_endpoint_states":242,"min_even_slope":"1","marks":1}
{"D":17,"sp":[2,3,4,5,13],"source":"path_conditional_marked_results.json","path":"1222909708775139","mixed":"1222909708775139","cycle_endpoint_states":1296,"min_even_slope":"1","marks":1}
```

### Independent highpair results

```json
{"D":11,"sp":[2,5,6,7],"no_bad":"534820/7","bad_bounds":["133705/2"],"even_cycle_endpoint_states":144,"min_nonbad_slope":"1"}
{"D":11,"sp":[2,8,9],"no_bad":"385385/6","bad_bounds":["76230"],"even_cycle_endpoint_states":68,"min_nonbad_slope":"1"}
{"D":11,"sp":[4,7,8],"no_bad":"800415/4","bad_bounds":["152460"],"even_cycle_endpoint_states":68,"min_nonbad_slope":"1"}
{"D":13,"sp":[2,7,12],"no_bad":"100343750","bad_bounds":["401375000/7","95062500"],"even_cycle_endpoint_states":112,"min_nonbad_slope":"1"}
{"D":13,"sp":[3,8,10],"no_bad":"72881250","bad_bounds":["60734375"],"even_cycle_endpoint_states":112,"min_nonbad_slope":"1"}
{"D":13,"sp":[5,8,8],"no_bad":"1617013125/8","bad_bounds":["199631250"],"even_cycle_endpoint_states":66,"min_nonbad_slope":"1"}
{"D":15,"sp":[7,8,8],"no_bad":"7528988562975/16","bad_bounds":["311115229875"],"even_cycle_endpoint_states":92,"min_nonbad_slope":"1"}
{"D":15,"sp":[8,14],"no_bad":"2944375438950/7","bad_bounds":["401505741675"],"even_cycle_endpoint_states":56,"min_nonbad_slope":"1"}
{"D":10,"sp":[8,9],"no_bad":"10450/3","bad_bounds":["5700"],"even_cycle_endpoint_states":20,"min_nonbad_slope":"1"}
{"D":11,"sp":[2,4,7,7],"no_bad":"588060/7","bad_bounds":["101640"],"even_cycle_endpoint_states":86,"min_nonbad_slope":"1"}
{"D":11,"sp":[3,8,8],"no_bad":"1013859/8","bad_bounds":["124146"],"even_cycle_endpoint_states":40,"min_nonbad_slope":"1"}
{"D":11,"sp":[8,10],"no_bad":"1120581/10","bad_bounds":["160083"],"even_cycle_endpoint_states":28,"min_nonbad_slope":"1"}
{"D":12,"sp":[2,5,7,7],"no_bad":"18186192/7","bad_bounds":["2202480"],"even_cycle_endpoint_states":124,"min_nonbad_slope":"1"}
{"D":12,"sp":[2,7,11],"no_bad":"16834896/7","bad_bounds":["10359936/7","2513808"],"even_cycle_endpoint_states":90,"min_nonbad_slope":"1"}
{"D":12,"sp":[8,11],"no_bad":"45553248/11","bad_bounds":["5256144"],"even_cycle_endpoint_states":34,"min_nonbad_slope":"1"}
{"D":13,"sp":[2,2,7,11],"no_bad":"4334850000/77","bad_bounds":["60840000"],"even_cycle_endpoint_states":164,"min_nonbad_slope":"1"}
{"D":13,"sp":[2,3,7,10],"no_bad":"602640480/7","bad_bounds":["79294800"],"even_cycle_endpoint_states":272,"min_nonbad_slope":"1"}
{"D":13,"sp":[2,6,7,7],"no_bad":"5490810000/49","bad_bounds":["76050000"],"even_cycle_endpoint_states":164,"min_nonbad_slope":"1"}
{"D":13,"sp":[8,12],"no_bad":"1386328125/8","bad_bounds":["198046875"],"even_cycle_endpoint_states":42,"min_nonbad_slope":"1"}
{"D":14,"sp":[3,8,11],"no_bad":"88538070600/11","bad_bounds":["8873096400"],"even_cycle_endpoint_states":134,"min_nonbad_slope":"1"}
{"D":14,"sp":[8,13],"no_bad":"105464466450/13","bad_bounds":["8437157316"],"even_cycle_endpoint_states":48,"min_nonbad_slope":"1"}
```

### Identical graph full replay

```json
{"D":11,"sp":[2,2,6,10],"stats":{"canonical_cyclic_shapes":5846,"below_shape_bounds":208,"continuous_gate_rejected":89,"shape_rows_processed":119},"found":[]}
{"D":11,"sp":[2,3,3,5,8],"stats":{"canonical_cyclic_shapes":11594,"below_shape_bounds":231,"shape_rows_processed":209,"continuous_gate_rejected":22},"found":[]}
{"D":11,"sp":[3,5,6,6],"stats":{"canonical_cyclic_shapes":5846,"below_shape_bounds":66,"shape_rows_processed":42,"continuous_gate_rejected":24},"found":[]}
{"D":11,"sp":[3,6,10],"stats":{"canonical_cyclic_shapes":3932,"below_shape_bounds":66,"continuous_gate_rejected":22,"shape_rows_processed":44},"found":[]}
{"D":11,"sp":[5,6,8],"stats":{"canonical_cyclic_shapes":3932,"below_shape_bounds":59,"continuous_gate_rejected":15,"shape_rows_processed":44},"found":[]}
{"D":10,"sp":[2,2,6,9],"stats":{"canonical_cyclic_shapes":1093,"below_shape_bounds":146,"shape_rows_processed":65,"continuous_gate_rejected":81,"positive_gate_matrices":2,"full_replay_shapes":2,"full_positive_matrices":2,"witness_class_2":2},"found":[]}
{"D":10,"sp":[2,3,7,7],"stats":{"canonical_cyclic_shapes":1093,"below_shape_bounds":11,"shape_rows_processed":7,"continuous_gate_rejected":4},"found":[]}
{"D":10,"sp":[2,7,9],"stats":{"canonical_cyclic_shapes":1093,"below_shape_bounds":24,"continuous_gate_rejected":8,"shape_rows_processed":16},"found":[]}
{"D":10,"sp":[3,4,5,7],"stats":{"canonical_cyclic_shapes":3125,"below_shape_bounds":205,"shape_rows_processed":107,"continuous_gate_rejected":98},"found":[]}
{"D":10,"sp":[3,6,9],"stats":{"canonical_cyclic_shapes":1093,"below_shape_bounds":16,"continuous_gate_rejected":9,"shape_rows_processed":7},"found":[]}
{"D":10,"sp":[3,7,8],"stats":{"canonical_cyclic_shapes":1093,"below_shape_bounds":9,"continuous_gate_rejected":4,"shape_rows_processed":5},"found":[]}
{"D":11,"sp":[2,2,5,6,6],"stats":{"canonical_cyclic_shapes":5846,"below_shape_bounds":74,"shape_rows_processed":50,"continuous_gate_rejected":24},"found":[]}
{"D":11,"sp":[2,2,7,9],"stats":{"canonical_cyclic_shapes":5846,"below_shape_bounds":100,"continuous_gate_rejected":22,"shape_rows_processed":78},"found":[]}
{"D":11,"sp":[2,3,4,5,7],"stats":{"canonical_cyclic_shapes":23014,"below_shape_bounds":937,"continuous_gate_rejected":225,"shape_rows_processed":712,"positive_gate_matrices":1,"full_replay_shapes":1,"full_positive_matrices":1,"witness_class_3":1},"found":[]}
{"D":11,"sp":[2,3,7,8],"stats":{"canonical_cyclic_shapes":11594,"below_shape_bounds":348,"continuous_gate_rejected":160,"shape_rows_processed":188},"found":[]}
{"D":11,"sp":[2,7,10],"stats":{"canonical_cyclic_shapes":3932,"below_shape_bounds":84,"shape_rows_processed":37,"continuous_gate_rejected":47},"found":[]}
```

### Identical exact rejected matrix witnesses

```json
{"D":10,"sp":[2,2,6,9],"stats":{"canonical_cyclic_shapes":1093,"below_shape_bounds":146,"shape_rows_processed":65,"continuous_gate_rejected":81,"positive_gate_matrices":2,"full_replay_shapes":2,"full_positive_matrices":2,"witness_class_2":2},"found":[],"rejected":[{"p":[-1,0,1,2,-1],"h":[1,6,9,2,2],"A":[[14,1,0,0,0],[0,3,8,0,0],[0,0,2,1,0],[0,0,0,5,0],[0,0,0,0,5]],"x":[13,2,1,4,4],"det":2100,"class_j":2,"lam":[8,-2,2,6,6],"y":[11,1,1,3,3]},{"p":[-1,0,1,2,-1],"h":[2,6,9,2,1],"A":[[7,1,0,0,0],[0,3,8,0,0],[0,0,2,1,0],[0,0,0,5,0],[0,0,0,0,10]],"x":[6,2,1,4,9],"det":2100,"class_j":2,"lam":[6,-2,2,6,8],"y":[4,1,1,3,8]}]}
{"D":11,"sp":[2,3,4,5,7],"stats":{"canonical_cyclic_shapes":23014,"below_shape_bounds":937,"continuous_gate_rejected":225,"shape_rows_processed":712,"positive_gate_matrices":1,"full_replay_shapes":1,"full_positive_matrices":1,"witness_class_3":1},"found":[],"rejected":[{"p":[1,0,0,2,5,4],"h":[4,2,3,1,5,7],"A":[[7,1,1,0,0,0],[1,9,0,0,0,0],[0,0,7,1,0,0],[0,0,0,11,0,0],[0,0,0,0,3,1],[0,0,0,0,1,4]],"x":[6,8,6,10,2,2],"det":52514,"class_j":3,"lam":[-1,5,2,8,7,1],"y":[0,4,2,8,2,1]}]}
```

### Selected exact marked mixtures

```json
{"D":10,"sp":[2,3,3,5,7],"strong":[1,7],"marks":{"3":["6",{"2":"4","3":"1","5":"3","7":"1"},"strict","4","3/5"]},"path":"9100/3","mixed_min":"9100/3","reference":2400,"blocks":3}
{"D":10,"sp":[2,3,4,4,7],"strong":[1,3],"marks":{"7":["5",{"2":"4","3":"1","4":"3","7":"-1"},"2","5","0"]},"path":"3900","mixed_min":"3900","reference":2400,"blocks":2}
{"D":10,"sp":[2,4,6,7],"strong":[1],"marks":{"7":["5",{"1":"2","2":"4","4":"3","6":"2","7":"-1"},"strict","5","0"]},"path":"15925/6","mixed_min":"15925/6","reference":2400,"blocks":2}
{"D":10,"sp":[3,3,3,4,7],"strong":[1],"marks":{"7":["5",{"3":"1","4":"3","7":"-1"},"2","5","0"]},"path":"35360/9","mixed_min":"28925/9","reference":2400,"blocks":2}
{"D":10,"sp":[5,6,7],"strong":[1,7],"marks":{"6":["5",{"1":"3/2","5":"5/2","6":"-1","7":"1/2"},"strict","4","0"]},"path":"15400","mixed_min":"15400","reference":2400,"blocks":3}
{"D":11,"sp":[2,2,2,2,5,9],"strong":[1],"marks":{"9":["11/2",{"2":"1","5":"5/2","9":"-1"},"strict","2","0"]},"path":"158015","mixed_min":"139392","reference":53900,"blocks":2}
{"D":11,"sp":[2,2,2,3,5,8],"strong":[1,3],"marks":{"8":["11/3",{"2":"2/3","3":"1","5":"5/3","8":"-1"},"strict","2","0"]},"path":"323323/3","mixed_min":"312664/3","reference":53900,"blocks":2}
{"D":11,"sp":[2,2,3,4,4,7],"strong":[1],"marks":{"7":["11/2",{"2":"1/2","3":"7/2","4":"1","7":"-1"},"7","10","1"]},"path":"253935/4","mixed_min":"219373/4","reference":53900,"blocks":2}
{"D":11,"sp":[2,2,4,6,7],"strong":[1,4],"marks":{"7":["11/2",{"1":"3","2":"1/2","4":"1","6":"3/2","7":"-1"},"strict","7","0"]},"path":"130680","mixed_min":"130680","reference":53900,"blocks":2}
{"D":11,"sp":[2,4,5,9],"strong":[1],"marks":{"9":["11/2",{"1":"1/2","2":"1","4":"2","5":"5/2","9":"-1"},"strict","2","0"]},"path":"722007/10","mixed_min":"722007/10","reference":53900,"blocks":2}
{"D":11,"sp":[3,3,4,4,7],"strong":[1],"marks":{"7":["11/2",{"1":"3","3":"7/2","4":"1","7":"-1"},"7","10","1"],"4":["11/2",{"1":"13/3","3":"2","4":"5/6","7":"1"},"strict","9","2/3"]},"path":"1806805/24","mixed_min":"4904977/72","reference":53900,"blocks":2}
{"D":11,"sp":[3,4,6,7],"strong":[1,4],"marks":{"7":["11/2",{"1":"3","3":"7/2","4":"1","6":"3/2","7":"-1"},"strict","7","0"]},"path":"534820/3","mixed_min":"534820/3","reference":53900,"blocks":2}
{"D":12,"sp":[3,7,10],"strong":[1,7],"marks":{"10":["6",{"1":"7/2","3":"9/2","7":"1/2","10":"-1"},"3","8","0"]},"path":"34660080","mixed_min":"34660080","reference":1428840,"blocks":2}
{"D":13,"sp":[2,2,2,2,3,4,10],"strong":[1,3],"marks":{"10":["13/2",{"1":"5/2","2":"5","3":"1","4":"7/2","10":"-1"},"3","6","0"]},"path":"96370560","mixed_min":"96370560","reference":55957902,"blocks":2}
{"D":13,"sp":[2,2,2,2,5,11],"strong":[1],"marks":{"11":["13/2",{"1":"1/2","2":"1","5":"5/2","11":"-1"},"strict","2","0"]},"path":"64393056","mixed_min":"64393056","reference":55957902,"blocks":2}
{"D":13,"sp":[2,2,2,4,5,9],"strong":[1,4],"marks":{"9":["13/3",{"1":"4/3","2":"8/3","4":"1","5":"7/3","9":"-1"},"2","5","0"]},"path":"361032672/5","mixed_min":"361032672/5","reference":55957902,"blocks":2}
{"D":13,"sp":[2,2,3,3,4,10],"strong":[1],"marks":{"10":["13/2",{"1":"5/2","2":"5","3":"1","4":"7/2","10":"-1"},"3","6","0"],"3":["91/9",{"1":"4","2":"59/9","3":"4/9","4":"3","10":"1"},"strict","5","1/3"]},"path":"176605000/3","mixed_min":"176605000/3","reference":55957902,"blocks":2}
{"D":13,"sp":[2,2,4,6,9],"strong":[1,4],"marks":{"9":["13/2",{"1":"7/2","2":"1/2","4":"1","6":"3/2","9":"-1"},"2","8","0"]},"path":"141581440","mixed_min":"141581440","reference":55957902,"blocks":2}
{"D":13,"sp":[2,2,5,6,8],"strong":[1,5],"marks":{"8":["13/2",{"1":"3/2","2":"3","5":"1","6":"5/2","8":"-1"},"2","4","0"]},"path":"183980160","mixed_min":"183980160","reference":55957902,"blocks":2}
{"D":13,"sp":[2,3,4,4,10],"strong":[1,3],"marks":{"10":["13/2",{"1":"5/2","2":"5","3":"1","4":"7/2","10":"-1"},"3","6","0"]},"path":"125147880","mixed_min":"125147880","reference":55957902,"blocks":2}
{"D":13,"sp":[2,3,5,5,8],"strong":[1],"marks":{"8":["13/2",{"1":"3/2","2":"3","3":"9/2","5":"1","8":"-1"},"4","12","1"],"5":["91/15",{"1":"49/15","2":"24/5","3":"2","5":"11/15","8":"1"},"strict","6","2/3"]},"path":"1598583168/25","mixed_min":"1598583168/25","reference":55957902,"blocks":2}
{"D":13,"sp":[2,4,5,11],"strong":[1],"marks":{"11":["13/2",{"1":"1/2","2":"1","4":"2","5":"5/2","11":"-1"},"strict","2","0"]},"path":"122972850","mixed_min":"122972850","reference":55957902,"blocks":2}
{"D":13,"sp":[2,4,6,10],"strong":[1],"marks":{"10":["13/2",{"1":"5/2","2":"5","4":"7/2","6":"2","10":"-1"},"2","6","0"]},"path":"133848000","mixed_min":"133848000","reference":55957902,"blocks":2}
{"D":13,"sp":[3,3,3,4,10],"strong":[1],"marks":{"10":["13/2",{"1":"5/2","3":"1","4":"7/2","10":"-1"},"3","6","0"],"3":["91/9",{"1":"4","3":"4/9","4":"3","10":"1"},"strict","5","1/3"]},"path":"2030957500/27","mixed_min":"2030957500/27","reference":55957902,"blocks":2}
{"D":13,"sp":[3,4,6,9],"strong":[1,4],"marks":{"9":["13/2",{"1":"7/2","3":"4","4":"1","6":"3/2","9":"-1"},"2","8","0"]},"path":"660790000/3","mixed_min":"660790000/3","reference":55957902,"blocks":2}
{"D":13,"sp":[3,5,6,8],"strong":[1,5],"marks":{"8":["13/2",{"1":"3/2","3":"9/2","5":"1","6":"5/2","8":"-1"},"2","4","0"]},"path":"212940000","mixed_min":"212940000","reference":55957902,"blocks":2}
{"D":13,"sp":[4,4,5,9],"strong":[1],"marks":{"9":["13/3",{"1":"4/3","4":"1","5":"7/3","9":"-1"},"2","5","0"],"4":["65/8",{"1":"3","4":"5/8","5":"2","9":"1"},"strict","4","1/2"]},"path":"658132475/8","mixed_min":"658132475/8","reference":55957902,"blocks":2}
{"D":13,"sp":[6,7,8],"strong":[1,6],"marks":{"7":["13/3",{"1":"7/3","6":"1","7":"-1","8":"4/3"},"strict","8","0"]},"path":"361237500","mixed_min":"361237500","reference":55957902,"blocks":2}
{"D":14,"sp":[2,2,2,2,2,3,3,11],"strong":[1,11],"marks":{"3":["98/9",{"1":"67/9","2":"4","3":"5/9","11":"1"},"strict","10","1/3"]},"path":"24505052390/9","mixed_min":"24505052390/9","reference":2015264160,"blocks":2}
{"D":14,"sp":[2,2,2,3,5,11],"strong":[1,3],"marks":{"11":["7",{"1":"5","2":"3","3":"1","5":"4","11":"-1"},"2","11","0"]},"path":"25177684896/5","mixed_min":"25177684896/5","reference":2015264160,"blocks":2}
{"D":14,"sp":[2,3,3,5,11],"strong":[1],"marks":{"11":["7",{"1":"5","2":"3","3":"1","5":"4","11":"-1"},"2","11","0"]},"path":"3227908320","mixed_min":"3227908320","reference":2015264160,"blocks":2}
{"D":14,"sp":[4,5,5,9],"strong":[1],"marks":{"9":["7",{"1":"3","4":"5","5":"1","9":"-1"},"7","13","1"]},"path":"80922639168/25","mixed_min":"80922639168/25","reference":2015264160,"blocks":2}
{"D":14,"sp":[5,6,11],"strong":[1],"marks":{"11":["7",{"1":"5","5":"4","6":"2","11":"-1"},"2","11","0"]},"path":"61091268714/5","mixed_min":"61091268714/5","reference":2015264160,"blocks":2}
{"D":14,"sp":[5,8,9],"strong":[1,5],"marks":{"9":["7",{"1":"3","5":"1","8":"3","9":"-1"},"strict","7","0"]},"path":"33274111500","mixed_min":"33274111500","reference":2015264160,"blocks":2}
{"D":15,"sp":[2,4,7,11],"strong":[1,4],"marks":{"11":["15/4",{"1":"1/4","2":"1/2","4":"1","7":"7/4","11":"-1"},"strict","2","0"]},"path":"368673879600","mixed_min":"368673879600","reference":110716875000,"blocks":2}
{"D":16,"sp":[2,2,5,6,11],"strong":[1,5],"marks":{"11":["16/3",{"1":"7/3","2":"14/3","5":"1","6":"10/3","11":"-1"},"5","8","0"]},"path":"18790351507200","mixed_min":"18790351507200","reference":4970408208480,"blocks":2}
{"D":16,"sp":[2,3,7,13],"strong":[1,3],"marks":{"13":["16/3",{"1":"1/3","2":"2/3","3":"1","7":"7/3","13":"-1"},"strict","2","0"]},"path":"26789020512000","mixed_min":"26789020512000","reference":4970408208480,"blocks":2}
{"D":16,"sp":[2,5,7,11],"strong":[1,5],"marks":{"11":["8",{"1":"5","2":"2","5":"1","7":"3","11":"-1"},"2","11","0"]},"path":"45481562208000","mixed_min":"45481562208000","reference":4970408208480,"blocks":2}
{"D":16,"sp":[3,5,6,11],"strong":[1,5],"marks":{"11":["16/3",{"1":"7/3","3":"5/3","5":"1","6":"10/3","11":"-1"},"5","8","0"]},"path":"225233680066304/9","mixed_min":"225233680066304/9","reference":4970408208480,"blocks":2}
{"D":17,"sp":[2,2,2,3,5,14],"strong":[1,3],"marks":{"14":["17/2",{"1":"6","2":"7/2","3":"1","5":"9/2","14":"-1"},"3","13","0"]},"path":"1063574331038208","mixed_min":"1063574331038208","reference":282490285676170,"blocks":2}
{"D":17,"sp":[2,2,2,4,5,13],"strong":[1,4],"marks":{"13":["17/2",{"1":"9/2","2":"1/2","4":"1","5":"11/2","13":"-1"},"6","10","0"]},"path":"918078842951424","mixed_min":"918078842951424","reference":282490285676170,"blocks":2}
{"D":17,"sp":[2,2,7,15],"strong":[1],"marks":{"15":["17/2",{"1":"1/2","2":"1","7":"7/2","15":"-1"},"strict","2","0"]},"path":"13368029091842304/7","mixed_min":"13368029091842304/7","reference":282490285676170,"blocks":2}
{"D":17,"sp":[2,3,3,5,14],"strong":[1],"marks":{"14":["17/2",{"1":"6","2":"7/2","3":"1","5":"9/2","14":"-1"},"3","13","0"]},"path":"686891755462176","mixed_min":"686891755462176","reference":282490285676170,"blocks":2}
{"D":17,"sp":[2,5,7,12],"strong":[1,5],"marks":{"12":["17/4",{"1":"11/4","2":"5/4","5":"1","7":"9/4","12":"-1"},"2","12","0"]},"path":"1662758552747655","mixed_min":"1662758552747655","reference":282490285676170,"blocks":2}
{"D":17,"sp":[3,4,5,14],"strong":[1,3],"marks":{"14":["17/3",{"1":"1/3","3":"1","4":"4/3","5":"5/3","14":"-1"},"2","3","1"]},"path":"1325320866652860","mixed_min":"1325320866652860","reference":282490285676170,"blocks":2}
{"D":17,"sp":[3,8,14],"strong":[1,3],"marks":{"14":["17/3",{"1":"1/3","3":"1","8":"8/3","14":"-1"},"strict","2","0"]},"path":"3471078460281300","mixed_min":"3471078460281300","reference":282490285676170,"blocks":2}
{"D":17,"sp":[4,4,5,13],"strong":[1],"marks":{"13":["17/2",{"1":"9/2","4":"1","5":"11/2","13":"-1"},"6","10","0"]},"path":"12956080278682233/16","mixed_min":"12956080278682233/16","reference":282490285676170,"blocks":2}
{"D":17,"sp":[5,6,14],"strong":[1],"marks":{"14":["17/2",{"1":"6","5":"9/2","6":"2","14":"-1"},"2","13","0"]},"path":"2500296194131659","mixed_min":"2500296194131659","reference":282490285676170,"blocks":2}
{"D":18,"sp":[5,8,13],"strong":[1,5],"marks":{"13":["9/2",{"1":"2","5":"1","8":"5/2","13":"-1"},"2","9","0"]},"path":"230738411900390625","mixed_min":"230738411900390625","reference":18692359679081088,"blocks":2}
{"D":18,"sp":[7,8,11],"strong":[1,7],"marks":{"11":["9",{"1":"4","7":"1","8":"5","11":"-1"},"4","9","0"]},"path":"419524385273437500","mixed_min":"419524385273437500","reference":18692359679081088,"blocks":2}
{"D":19,"sp":[2,2,7,17],"strong":[1],"marks":{"17":["19/2",{"1":"1/2","2":"1","7":"7/2","17":"-1"},"strict","2","0"]},"path":"10326359231595317160","mixed_min":"10326359231595317160","reference":1596246330084323268,"blocks":2}
{"D":19,"sp":[2,3,7,16],"strong":[1,3],"marks":{"16":["19/2",{"1":"7/2","2":"7","3":"1","7":"11/2","16":"-1"},"2","8","0"]},"path":"15776382159381734550","mixed_min":"15776382159381734550","reference":1596246330084323268,"blocks":2}
{"D":19,"sp":[2,4,7,15],"strong":[1,4],"marks":{"15":["19/3",{"1":"5","2":"11/3","4":"1","7":"10/3","15":"-1"},"2","16","0"]},"path":"84692595494751206952/7","mixed_min":"84692595494751206952/7","reference":1596246330084323268,"blocks":2}
{"D":19,"sp":[2,6,7,13],"strong":[1,6],"marks":{"13":["19/4",{"1":"7/4","2":"7/2","6":"1","7":"11/4","13":"-1"},"5","8","0"]},"path":"59125900705430644800/7","mixed_min":"59125900705430644800/7","reference":1596246330084323268,"blocks":2}
{"D":19,"sp":[4,5,5,14],"strong":[1],"marks":{"14":["19/2",{"1":"4","4":"13/2","5":"1","14":"-1"},"9","18","1"]},"path":"89630207287429389966/25","mixed_min":"89630207287429389966/25","reference":1596246330084323268,"blocks":2}
{"D":19,"sp":[5,8,14],"strong":[1,5],"marks":{"14":["19/2",{"1":"4","5":"1","8":"7/2","14":"-1"},"2","9","0"]},"path":"73892996203985905275/2","mixed_min":"73892996203985905275/2","reference":1596246330084323268,"blocks":2}
{"D":19,"sp":[6,8,13],"strong":[1,6],"marks":{"13":["19/2",{"1":"13/2","6":"1","8":"9/2","13":"-1"},"11","14","0"]},"path":"109840940303222291625/4","mixed_min":"109840940303222291625/4","reference":1596246330084323268,"blocks":2}
{"D":19,"sp":[7,8,12],"strong":[1,7],"marks":{"12":["19/2",{"1":"3/2","7":"1","8":"5/2","12":"-1"},"4","7","1"]},"path":"61527890421588764745/2","mixed_min":"61527890421588764745/2","reference":1596246330084323268,"blocks":2}
{"D":20,"sp":[3,8,17],"strong":[1,3],"marks":{"17":["10",{"1":"7","3":"1","8":"6","17":"-1"},"2","15","0"]},"path":"2471427287464170063600","mixed_min":"2471427287464170063600","reference":94421386718750000000,"blocks":2}
{"D":21,"sp":[2,2,2,4,5,17],"strong":[1,4],"marks":{"17":["21/2",{"1":"11/2","2":"1/2","4":"1","5":"13/2","17":"-1"},"8","12","0"]},"path":"34536390031806098436000","mixed_min":"34536390031806098436000","reference":9585543725517353864130,"blocks":2}
{"D":21,"sp":[2,2,5,6,16],"strong":[1,5],"marks":{"16":["21/2",{"1":"13/2","2":"5/2","5":"1","6":"15/2","16":"-1"},"10","14","0"]},"path":"63173055347199956340000","mixed_min":"63173055347199956340000","reference":9585543725517353864130,"blocks":2}
{"D":21,"sp":[2,3,4,5,17],"strong":[1,4],"marks":{"17":["21/2",{"1":"11/2","2":"1/2","3":"6","4":"1","5":"13/2","17":"-1"},"7","12","0"]},"path":"46019739717381626165970","mixed_min":"46019739717381626165970","reference":9585543725517353864130,"blocks":2}
{"D":21,"sp":[3,5,6,16],"strong":[1,5],"marks":{"16":["21/2",{"1":"13/2","3":"9","5":"1","6":"15/2","16":"-1"},"10","14","0"]},"path":"84178096250143941823050","mixed_min":"84178096250143941823050","reference":9585543725517353864130,"blocks":2}
{"D":21,"sp":[4,4,5,17],"strong":[1],"marks":{"17":["21/2",{"1":"11/2","4":"1","5":"13/2","17":"-1"},"8","12","0"]},"path":"478553307340808448750645/16","mixed_min":"478553307340808448750645/16","reference":9585543725517353864130,"blocks":2}
{"D":22,"sp":[2,3,7,19],"strong":[1,3],"marks":{"19":["11",{"1":"4","2":"8","3":"1","7":"6","19":"-1"},"3","9","0"]},"path":"10101180899450282041501200","mixed_min":"10101180899450282041501200","reference":698685128691503824643520,"blocks":2}
{"D":22,"sp":[2,5,7,17],"strong":[1,5],"marks":{"17":["22/3",{"1":"5/3","2":"10/3","5":"1","7":"13/3","17":"-1"},"6","15","1"]},"path":"47681057011232727884865492/7","mixed_min":"47681057011232727884865492/7","reference":698685128691503824643520,"blocks":2}
{"D":22,"sp":[7,8,15],"strong":[1,7],"marks":{"15":["11/2",{"1":"5/2","7":"1","8":"7/2","15":"-1"},"8","11","0"]},"path":"9538108315528222400674275","mixed_min":"9538108315528222400674275","reference":698685128691503824643520,"blocks":2}
{"D":23,"sp":[2,4,7,19],"strong":[1,4],"marks":{"19":["23/2",{"1":"6","2":"1/2","4":"1","7":"15/2","19":"-1"},"13","19","1"]},"path":"957273124904906141601562500","mixed_min":"957273124904906141601562500","reference":60949711685089658393269104,"blocks":2}
{"D":23,"sp":[3,8,20],"strong":[1,3],"marks":{"20":["23/2",{"1":"8","3":"1","8":"13/2","20":"-1"},"2","17","0"]},"path":"3734218722837211029052734375/2","mixed_min":"3734218722837211029052734375/2","reference":60949711685089658393269104,"blocks":2}
{"D":23,"sp":[5,8,18],"strong":[1,5],"marks":{"18":["23/3",{"1":"19/3","5":"1","8":"14/3","18":"-1"},"11","20","0"]},"path":"1294529157250233156738281250","mixed_min":"1294529157250233156738281250","reference":60949711685089658393269104,"blocks":2}
{"D":25,"sp":[2,3,7,22],"strong":[1,3],"marks":{"22":["25/2",{"1":"9/2","2":"9","3":"1","7":"13/2","22":"-1"},"3","10","0"]},"path":"10789876025288952321369904110000","mixed_min":"10789876025288952321369904110000","reference":712286354774697074890136718750,"blocks":2}
{"D":25,"sp":[2,6,7,19],"strong":[1,6],"marks":{"19":["25/3",{"1":"13/3","2":"1/3","6":"1","7":"16/3","19":"-1"},"10","14","0"]},"path":"18533404042850086093452391142500/3","mixed_min":"18533404042850086093452391142500/3","reference":712286354774697074890136718750,"blocks":2}
{"D":25,"sp":[6,8,19],"strong":[1,6],"marks":{"19":["25/2",{"1":"17/2","6":"1","8":"11/2","19":"-1"},"15","18","0"]},"path":"146543948270349959080367315083125/8","mixed_min":"146543948270349959080367315083125/8","reference":712286354774697074890136718750,"blocks":2}
{"D":25,"sp":[7,8,18],"strong":[1,7],"marks":{"18":["25/2",{"1":"11/2","7":"1","8":"13/2","18":"-1"},"9","12","0"]},"path":"20864989297669404629907693360000","mixed_min":"20864989297669404629907693360000","reference":712286354774697074890136718750,"blocks":2}
{"D":26,"sp":[2,2,5,6,21],"strong":[1,5],"marks":{"21":["13",{"1":"8","2":"3","5":"1","6":"9","21":"-1"},"13","17","0"]},"path":"688172014129733584785601341165000","mixed_min":"688172014129733584785601341165000","reference":67042039741856082012598225594000,"blocks":2}
{"D":26,"sp":[3,5,6,21],"strong":[1,5],"marks":{"21":["13",{"1":"8","3":"11","5":"1","6":"9","21":"-1"},"13","17","0"]},"path":"917195660432108921802249467504712","mixed_min":"917195660432108921802249467504712","reference":67042039741856082012598225594000,"blocks":2}
{"D":26,"sp":[3,8,23],"strong":[1,3],"marks":{"23":["13",{"1":"9","3":"1","8":"7","23":"-1"},"3","19","0"]},"path":"2299617147682794540822685906557024","mixed_min":"2299617147682794540822685906557024","reference":67042039741856082012598225594000,"blocks":2}
{"D":27,"sp":[2,4,7,23],"strong":[1,4],"marks":{"23":["27/2",{"1":"7","2":"1/2","4":"1","7":"17/2","23":"-1"},"15","23","1"]},"path":"140159686821805379502634426531646400","mixed_min":"140159686821805379502634426531646400","reference":9615085487701864930430215943137740,"blocks":2}
{"D":27,"sp":[2,5,7,22],"strong":[1,5],"marks":{"22":["27/2",{"1":"11","2":"17/2","5":"1","7":"19/2","22":"-1"},"19","23","0"]},"path":"986000790390300553610790830258756352/7","mixed_min":"986000790390300553610790830258756352/7","reference":9615085487701864930430215943137740,"blocks":2}
{"D":28,"sp":[5,8,23],"strong":[1,5],"marks":{"23":["14",{"1":"3","5":"1","8":"10","23":"-1"},"7","24","1"]},"path":"32923777939148943987220458984375000000","mixed_min":"32923777939148943987220458984375000000","reference":901203323147394255581960831440376400,"blocks":2}
{"D":29,"sp":[3,8,26],"strong":[1,3],"marks":{"26":["29/2",{"1":"10","3":"1","8":"15/2","26":"-1"},"3","21","0"]},"path":"4316308165489575659463870642672741986616","mixed_min":"4316308165489575659463870642672741986616","reference":115554583705232891220194129260224505550,"blocks":2}
{"D":29,"sp":[7,8,22],"strong":[1,7],"marks":{"22":["29/3",{"1":"17/3","7":"1","8":"20/3","22":"-1"},"14","18","0"]},"path":"2687005649144614162654362029960393992800","mixed_min":"2687005649144614162654362029960393992800","reference":115554583705232891220194129260224505550,"blocks":2}
{"D":31,"sp":[2,2,5,6,26],"strong":[1,5],"marks":{"26":["31/2",{"1":"19/2","2":"7/2","5":"1","6":"21/2","26":"-1"},"15","20","0"]},"path":"24262071204938373027470294788371342687943200","mixed_min":"24262071204938373027470294788371342687943200","reference":2841880600897031908430666596030744171185000,"blocks":2}
{"D":31,"sp":[2,4,7,27],"strong":[1,4],"marks":{"27":["31/2",{"1":"8","2":"1/2","4":"1","7":"19/2","27":"-1"},"17","26","1"]},"path":"41976845304692879509720892100663190926940240","mixed_min":"41976845304692879509720892100663190926940240","reference":2841880600897031908430666596030744171185000,"blocks":2}
{"D":31,"sp":[2,6,7,25],"strong":[1,6],"marks":{"25":["31/2",{"1":"21/2","2":"11/2","6":"1","7":"23/2","25":"-1"},"17","22","0"]},"path":"290711603187743719668438710767806623993033700/7","mixed_min":"290711603187743719668438710767806623993033700/7","reference":2841880600897031908430666596030744171185000,"blocks":2}
{"D":31,"sp":[3,5,6,26],"strong":[1,5],"marks":{"26":["31/2",{"1":"19/2","3":"13","5":"1","6":"21/2","26":"-1"},"15","20","0"]},"path":"32340442320953038713283552201240171234780584","mixed_min":"32340442320953038713283552201240171234780584","reference":2841880600897031908430666596030744171185000,"blocks":2}
{"D":32,"sp":[2,5,7,27],"strong":[1,5],"marks":{"27":["16",{"1":"13","2":"10","5":"1","7":"11","27":"-1"},"22","27","0"]},"path":"6090214055166411185903853487346266287760653312","mixed_min":"6090214055166411185903853487346266287760653312","reference":285849072456820620762453961736861232237579200,"blocks":2}
{"D":33,"sp":[5,8,28],"strong":[1,5],"marks":{"28":["33/2",{"1":"7/2","5":"1","8":"23/2","28":"-1"},"8","28","1"]},"path":"6848734472327696989168073529105842113494873046875/4","mixed_min":"6848734472327696989168073529105842113494873046875/4","reference":41849328122665709029949427765646189919802612426,"blocks":2}
{"D":36,"sp":[7,8,29],"strong":[1,7],"marks":{"29":["18",{"1":"13","7":"1","8":"14","29":"-1"},"22","27","0"]},"path":"6639870660848721038776365275295598444605821898688384896","mixed_min":"6639870660848721038776365275295598444605821898688384896","reference":167257053419233966913926015933948127348800929187551840,"blocks":2}
{"D":37,"sp":[2,5,7,32],"strong":[1,5],"marks":{"32":["37/2",{"1":"15","2":"23/2","5":"1","7":"25/2","32":"-1"},"26","31","0"]},"path":"659904601251815647805656547378644423159729313862083669178","mixed_min":"659904601251815647805656547378644423159729313862083669178","reference":38903490509560472926589581649905130299401013453813560810,"blocks":2}
{"D":37,"sp":[2,6,7,31],"strong":[1,6],"marks":{"31":["37/2",{"1":"25/2","2":"13/2","6":"1","7":"27/2","31":"-1"},"21","26","0"]},"path":"4558519082370885925750905190920723057617706729754642730922/7","mixed_min":"4558519082370885925750905190920723057617706729754642730922/7","reference":38903490509560472926589581649905130299401013453813560810,"blocks":2}
{"D":38,"sp":[5,8,33],"strong":[1,5],"marks":{"33":["19",{"1":"4","5":"1","8":"13","33":"-1"},"9","33","1"]},"path":"216842152126581512894265557633843855001032352447509765625000","mixed_min":"216842152126581512894265557633843855001032352447509765625000","reference":4898181502542557485385536401328398812522166693657683941632,"blocks":2}
{"D":43,"sp":[2,6,7,37],"strong":[1,6],"marks":{"37":["43/2",{"1":"29/2","2":"15/2","6":"1","7":"31/2","37":"-1"},"24","30","0"]},"path":"31336504641466511580720527331423298589397276506060734391212463378906250","mixed_min":"31336504641466511580720527331423298589397276506060734391212463378906250","reference":1246667105752334509663290809280356939074876496903445368343913501983468,"blocks":2}
{"D":43,"sp":[5,8,38],"strong":[1,5],"marks":{"38":["43/2",{"1":"9/2","5":"1","8":"29/2","38":"-1"},"10","37","1"]},"path":"58487792827330288341696153440850770423248597973724827170372009277343750","mixed_min":"58487792827330288341696153440850770423248597973724827170372009277343750","reference":1246667105752334509663290809280356939074876496903445368343913501983468,"blocks":2}
{"D":43,"sp":[7,8,36],"strong":[1,7],"marks":{"36":["43/2",{"1":"31/2","7":"1","8":"33/2","36":"-1"},"26","32","0"]},"path":"219157200182408198080355586716599651527113864172133617103099822998046875/4","mixed_min":"219157200182408198080355586716599651527113864172133617103099822998046875/4","reference":1246667105752334509663290809280356939074876496903445368343913501983468,"blocks":2}
{"D":50,"sp":[7,8,43],"strong":[1,7],"marks":{"43":["25",{"1":"18","7":"1","8":"19","43":"-1"},"31","37","0"]},"path":"1641094151096653295317962045824406645303802148588882757209195826295796125864811943622500","mixed_min":"1641094151096653295317962045824406645303802148588882757209195826295796125864811943622500","reference":34818836068733779723304815145279783158875362468907913080329308286309242248535156250000,"blocks":2}
{"D":57,"sp":[7,8,50],"strong":[1,7],"marks":{"50":["57/2",{"1":"41/2","7":"1","8":"43/2","50":"-1"},"35","42","0"]},"path":"146045888931999152692958389391464904012764835116595459509965713044261189302449444261583295600698281315640","mixed_min":"146045888931999152692958389391464904012764835116595459509965713044261189302449444261583295600698281315640","reference":2944549730630193924875983472333584318428313189702606711279506344864173107191373443987501533768674362850,"blocks":2}
{"D":11,"sp":[2,2,3,5,9],"strong":[1],"marks":{"9":["11/2",{"1":"1/2","2":"1","3":"3/2","5":"5/2","9":"-1"},"strict","2","0"]},"path":"92378","mixed_min":"88088","reference":53900,"blocks":2}
{"D":11,"sp":[3,4,5,8],"strong":[1,3],"marks":{"8":["11/3",{"1":"1/3","3":"1","4":"4/3","5":"5/3","8":"-1"},"strict","2","0"]},"path":"396396/5","mixed_min":"396396/5","reference":53900,"blocks":2}
{"D":12,"sp":[5,7,8],"strong":[1,7],"marks":{"5":["6",{"1":"1","5":"-1","7":"1","8":"2"},"strict","3","0"]},"path":"10247328","mixed_min":"10247328","reference":1428840,"blocks":2}
{"D":13,"sp":[2,2,3,5,11],"strong":[1],"marks":{"11":["13/2",{"1":"1/2","2":"1","3":"3/2","5":"5/2","11":"-1"},"strict","2","0"]},"path":"82280016","mixed_min":"82280016","reference":55957902,"blocks":2}
{"D":13,"sp":[2,3,4,5,9],"strong":[1,4],"marks":{"9":["13/4",{"1":"1/4","2":"1/2","3":"3/4","4":"1","5":"5/4","9":"-1"},"strict","2","0"]},"path":"284932648/5","mixed_min":"284932648/5","reference":55957902,"blocks":2}
{"D":13,"sp":[3,4,5,10],"strong":[1,3],"marks":{"10":["13/3",{"1":"1/3","3":"1","4":"4/3","5":"5/3","10":"-1"},"strict","2","0"]},"path":"569865296/5","mixed_min":"569865296/5","reference":55957902,"blocks":2}
{"D":14,"sp":[3,4,5,11],"strong":[1,3],"marks":{"11":["14/3",{"1":"1/3","3":"1","4":"4/3","5":"5/3","11":"-1"},"strict","2","0"]},"path":"6194021400","mixed_min":"6194021400","reference":2015264160,"blocks":2}
{"D":15,"sp":[2,2,7,13],"strong":[1],"marks":{"13":["15/2",{"1":"1/2","2":"1","7":"7/2","13":"-1"},"strict","2","0"]},"path":"480619389600","mixed_min":"480619389600","reference":110716875000,"blocks":2}
{"D":17,"sp":[2,3,4,5,13],"strong":[1,4],"marks":{"13":["17/2",{"1":"9/2","2":"1/2","3":"5","4":"1","5":"11/2","13":"-1"},"3","10","0"]},"path":"1222909708775139","mixed_min":"1222909708775139","reference":282490285676170,"blocks":2}
```

### Full pair Farkas certificate receipt (lossless gzip/base64)

Decoded exact file `pair_support_cert_results.json` SHA-256 `4d24fdc7466c75e74de6e30e44b7634601a84ac60dd369c7ecc462f7eb5f0bfd`, 3,629,813 bytes. Copy only base64 block below into `pair_receipt.b64`, run:

```python
import base64,gzip,hashlib
from pathlib import Path
b=gzip.decompress(base64.b64decode(Path('pair_receipt.b64').read_text()))
assert hashlib.sha256(b).hexdigest()=='4d24fdc7466c75e74de6e30e44b7634601a84ac60dd369c7ecc462f7eb5f0bfd'
Path('math-radio-seven-slack-residual/pair_support_cert_results.json').write_bytes(b)
```

```text
H4sIAAAAAAACA+zd26702HWm6XNfReA/ViKCe0Yd110UDCNbTncJJcuGUgaqUah77z9lKZ0ruDbk5CQ5N89Bo5SdZnJFxBhzvOObY/M//uF2+z/f/7/b7dt/
//bfbs3jd//5Dz//+/d/+h9//d+3W/u71/8x/v1/PP/6//7j35761x9//l+//Ff+9n/37d9//MOff/Pf+eCp3//xx59//unn3/wf/v3//c0bb7fHf/3P//r3
v/mPLv5h/u0/tG/+za//+x//9r/+8Xefvbrf+uof2mjvnnd97B/mPe9u2n0fPODt3Zc/eP+7j/7hzbu73/7DtPHV/dZXv/2ku9497/rYP0x73v3RD772gwe8
vf/yB//Yl8YP/6xx46v7ra/+oY/27nnXx/5h3PPuj37wtR884O3Dlz/443er/mF48w8bX91vffUPTbyXz7s+9w+73v3RL776kwe8fvzyJ58/jGD9xw6/8dX9
1lf/MEZ797zrY78cNhvf/dEvvvaDB7x9ioVtb+JJt/HVO7Ft17t3Ylu35927sW372+dY2PYW2je+eie27Xr3Tmxr97x7N7Ztf/szFrY9f/sPzcZX78S2Xe/e
iW3Nnnfvxrav3v4mQf/jj//fv/3HX36boP+fX5/427/8zb97/Zve/rX/+c+/+cd//K+X/9f/1bef//LjX/4qCfzmKPr27//2889/+H/++NP3/9//8uMff/7p
N//qx+//5v/907/+9Kdf/pI//ccf//i3f/V/f3fAX/y7D597vH2sr/FzfvxU8/apef2309bw7YzBX0/WxlPL59xy6uVl700lp14T5Ne1mHtzckyo4tsZ6/x6
avmc5ZLwq+X2VX5QUSHw62l8PeJCzR/0zMjwRuz55b/6y3/07x/7209//MO//uFPP/7lD//2p3/6paDj57/Wifx6CfTt9z/9+S9/+Jc//P5vf8yvOtO3n3/6
8c+//5//9OufOfznR/q/fy/7ePvcsvbjt1/Q26/1N1/OP74vhH2eiQWdQY91T7WfPLXrr/7W3NvHt6A/fcujL3//t+7er3xyfH3pyueeiz+2Wf05l99R//bZ
NcJqPEMLM5ku6Kn+E6Pea2hNqLU0B9vKHNVWmvxsxa++7U99pvWjnxmJqjSV57kHxBt0+ul///6P//HPP/3zd5r5y5//46d/+BvrrK+v/TUQ/HqZP22pr/3g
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
y9/7TXh7E12Gj/9h46vbFa/+oTno5f3Wz/1DvHeP2z/43rePX/7ib6z7zVkzfvhv+o2vble8+ofxmHf3Wz/2D320d4+bP/fel89f/t7jusD5Nr5ufHW74tWf
xK5d7+63fuxPUGLru8fNn3vvy59f/t7dh271hqXfRJ1m46vbFa9+a9nx3t1v/dg/NNHePW7+3Nte/gbc/3MZ7m/Bfdum3Bcddly/77a7ZLPvZ3/v6jXobX2f
cvUO9H79d9MW/93Mwd9NxnZTx6ccy7TzpoqTrgny5jrsvDk5CpT/3cw1fjd1fMpCeXeuIgrMokDk76bx3VQeBar8lCdGgTfizS//1V/+o3//yN9++uMf/vUP
f/rxL3/4tz/90y8Xtz//9Rb41yudb7//6c9/+cO//OH3f/tjfhWRvv38049//v3//Kdf/8zhP436//79evftc//j09qDt5L7GaUHYUWj7ZEDd1eXJYU/2gYX
i0fb7LSh/Gr5HfX7Slz2mFmYwcSvoUq+hX6M1Xq/y1Ka3CzFb75v5NKlP/mZMahKQ3meezjErZr7FabmDVVzHzwUsWru49KG46vm+mPe3W/92G+LHo6vmutj
vnxj1dzzw2/h+Kq55ph391s/9tsf4PiquSbmyzdWza0toTuiau6gd/dbP/an5XtHVM3FffvGqrmPi5eOr5prj3l3v/Vjvy1rOr5qro358o1Vcx/HteOr5sZj
3t1v/dhvD9Xjq+bGmC/fWDU3fWj1x1fNdce8u9/6sd863PFVc134y1XNbVbJVc2pmnNTtvK72fApfzt0peSyua6dVM5VXjmXla2fXTrXK50r0anqsICxzE+p
dK76MDALA2rn9n83aucif8rttXPPaezb/qPyua7tnh9W0LV9+1BDF/xXbyoKiFj6cHoNXfdaB7ep+KGto4ZuOKxMpr2vn224+PY75XdJGtmg/E753d7wFXse
7PPUycbdYYG5Cy9u71Iubm/2VPH3X33SUj3ozLmiQ9BTdXtrwgFr15q98cjtG/0ZaxzjQUoTPHj2de5sH8ga62cpP7P/3Xq/W4TfrYQGDZGqlki1Q2F6Z7Z3
bideV118e4bvCnhU+nP3fu484yINhAbyMeW1wYvPd0sge06+JrorbHv/ELxRYo62xeLrfRKp6faOIkdRcUfRw1F06VHkUHGofGzR6z9nm/+hki8VPYOPovcG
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
OW5zMT8TEOe4zXGby+11BCxuc9Hi1SnAczwJwCuv3O35F2hZHCdvHu/k/fYmGrNwnQZmcJ3GWUEnXKeLuU5DkcV1uE7jdQQsrtO5rtN78RzuZcQr4tUuvY54
RbxqLl4ReWg6ZHIf+8AjWg08hBC60Bhz4nTMJvBw5eHKU67XEa+48jQXr4g8XHm48tzxlYcQUtqV55SdbrxjquXkTbW8grhvcS1/Ovsn7x//8/75yy+Pv9z/
7e7zpy+Pr//xz69/+eN/f/3763/+jsvvX35//fX96W/KfjtD3rovj7MHfHh4+b/zf+X3h6dPZ/+OYdX754eXl8eXs//jj22fvefT9fcyc4SZWczV5fLLxv7P
HqVcJTvITJLpMJ25yOko2fkN0EdpsUVTNw1tdlLPfmifH45CKVehDiqDVDpIVdYiOkplsi1bZUWVa7hpWDNrHYJ/OAqlXIU65JBKB6nqkEgqk2HZKiuqXONN
w1qcg7MfK7968w9HuZSzXIcsculAfR0SyWWyL2uFRRVsumlgM6OdQeLJ+KN7Z3F5thJKuQp16DJIpYNUdejSSGWyLFtlRZXr3JkMliWNpjsafwjzD1eplKtU
hz6HWDpIWXMZI4plMi5bdQUINrtIPj/897cvn88vkn+8rfj2x7O/3f4qJeStBMH9y+eHz39dXc8Evf/9t5eXp38+P77+518fnl8ez/70etN9+tfHD48fv0ry
8cvz87c//fkugcTvbJMuqsV9Wteya7SzknpDO6uzFFpRTyv7dIkJclcbFY3EBOHl162YuyBiRteORDtEzGadpN5blGwkYkoiZnTtCLRDxPS1naFN9bSyz3oj
5tJyVZMbJWZ6qkegHo5Lf+sZGtVPMxvNGThnXx6//qtf/9Hv275/eXz49P7fP/9IBb99i79/fH768PTx4fPTbx9//kqQ/UsY9fYJ9P7946fPT78+vf8u509n
il3+8R/2tOwz3fjUJkTgZYdx6m3Z7cvKwuHYe1LxpbJeOng/9KISsrNfesnjl1np4G/sAiGu0cCHGyzwxaqINPA5XyoX2dqG0TynLcuCCOoL5nc28vzgrLXE
snUBtDdLDtz8h6NQNkyuw5RbKncy3pRBqsFZV+nEcqww0MHlBo5C2ZDmDyq3VMpVVYcc1RiDs67SidW7kSmFB7Ny/sNRKBty4EFkF0u56uowZpBqcFdWOrlK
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
```

## Appendix B: full exact sources and hashes

### `common.py` SHA-256 `5b47045e1b2a88df03fe7ab0e166618f7f3628f71477618331aa0a19de978b2c`

```python
import itertools,math
from fractions import Fraction as F
def comp(n):
 # p[j] parent of child j; root = -1
 yield tuple([-1]+list(range(n-1))),1
 # rooted Y: trunk length r, arms x,y
 for r in range(1,n-1):
  for x in range(1,n-r):
   y=n-r-x
   p=[-1]+list(range(r-1))+[r-1]+list(range(r,r+x-1))+[r-1]+list(range(r+x,n-1));assert len(p)==n
   yield tuple(p),2
 # cyclic shapes
 for c in range(2,n+1):
  base=[(i+1)%c for i in range(c)];z=n-c
  if not z:yield tuple(base),1;continue
  yield tuple(base+[0]+list(range(c,n-1))),1
  for x in range(1,z):
   y=z-x
   for j in range(c):
    p=base+[0]+list(range(c,c+x-1))+[j]+list(range(c+x,n-1));assert len(p)==n
    yield tuple(p),2
  for r in range(1,z-1):
   for x in range(1,z-r):
    y=z-r-x
    p=base+[0]+list(range(c,c+r-1))+[c+r-1]+list(range(c+r,c+r+x-1))+[c+r-1]+list(range(c+r+x,n-1));assert len(p)==n
    yield tuple(p),2

def graphs(n):
 for p,b in comp(n):yield p
 for n1 in range(1,n):
  for p1,b1 in comp(n1):
   if b1!=1:continue
   for p2,b2 in comp(n-n1):
    if b2!=1:continue
    yield p1+tuple(x+n1 if x>=0 else -1 for x in p2)

def shapes(n):
 yield tuple([-1]+list(range(n-1)))
 for i in range(1,n):yield tuple([-1]+list(range(i-1))+[-1]+list(range(i,n-1)))
 for r in range(1,n-1):
  for u in range(1,n-r):yield tuple([-1]+list(range(r-1))+[r-1]+list(range(r,r+u-1))+[r-1]+list(range(r+u,n-1)))

def canon(p,h=None):
 ch=[[] for _ in p]
 for i,j in enumerate(p):
  if j>=0:ch[j].append(i)
 seen=set();cyc=[]
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in cur and j not in seen:cur.append(j);j=p[j]
  if j in cur:cyc.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 cset={j for c in cyc for j in c}
 def tree(i):return ('' if h is None else h[i])+'('+''.join(sorted(tree(j) for j in ch[i] if j not in cset))+')'
 out=['R'+tree(i) for i,j in enumerate(p) if j<0]
 for c in cyc:
  z=tuple(tree(i) for i in c);out.append('C'+min(''.join(z[j:]+z[:j]) for j in range(len(z))))
 return tuple(sorted(out))

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def box(D,A,x,h):
 n=len(h);m=[[F(A[i][j]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
 for i in range(n):
  k=next(j for j in range(i,n) if m[j][i]);m[i],m[k]=m[k],m[i];p=m[i][i];m[i]=[v/p for v in m[i]]
  for j in range(n):
   if i!=j:
    q=m[j][i];m[j]=[a-q*b for a,b in zip(m[j],m[i])]
 inv=[row[n:] for row in m];lo=[];hi=[]
 for i in range(n):
  a=sum(min(0,inv[i][j]*x[j]*D) for j in range(n));b=sum(max(0,inv[i][j]*x[j]*D) for j in range(n));lo.append(math.ceil(a));hi.append(math.floor(b))
 for j in range(D):
  ranges=[range(lo[i]+((-j*h[i]-lo[i])%D),hi[i]+1,D) for i in range(n)];count=0
  for lam in itertools.product(*ranges):
   if all(0<=sum(A[i][k]*lam[k] for k in range(n))<=D*x[i] for i in range(n)):
    count+=1
    if j not in (0,1) or count>1:return False,j,lam
  if count!=1 and j in (0,1):raise AssertionError((D,j,count))
 return True,None,None

```

### `hall.py` SHA-256 `a71d75ea6dd5faa77630d6c73191c2dc4d845113d36ed940defbdb8a0df38dfb`

```python
import math,itertools,functools,json
from fractions import Fraction as F

def certify(D,sp):
 h=tuple(sp)+(1,)*(D-5-len(sp));n=len(h);q=tuple(D-k for k in h);T=[]
 def collect(i,w,t):
  T.append(t)
  for k in range(i,n):
   if w+q[k]<D:collect(k+1,w+q[k],t|(1<<k))
 collect(0,0,0)
 # Minimal deficient Hall subset S must contain at least two high roles, each has partner within S.
 S=[s for s in range(1,1<<len(sp)) if s.bit_count()>=2 and all(any(i!=j and s>>j&1 and h[i]+h[j]>D for j in range(n)) for i in range(n) if s>>i&1)]
 # Also there must be enough compatible strict rows to cover S using |S|-1; superset of feasible Hall sets is fine.
 @functools.lru_cache(None)
 def bounds(lam,t):
  base=sum(lam[i] for i in range(n) if t>>i&1);rem=D-sum(q[i] for i in range(n) if t>>i&1)
  def opt(sign):
   z=F(base);r=rem
   for i in sorted(range(n),key=lambda i:sign*F(lam[i],q[i]),reverse=True):
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   raise AssertionError
  return opt(-1),opt(1)
 certificates=[];miss=[]
 for s in S:
  allowed=[t for t in T if (s&t).bit_count()!=1]
  ok=False
  for j in range(2,D):
   g=[(-j*k)%D for k in h]
   for m in range(1<<len(sp)):
    lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
    # signed class depends on no row, LP box uniform over T.
    if all(0<=bounds(lam,t)[0] and bounds(lam,t)[1]<=D for t in allowed):
     certificates.append((s,j,lam,len(allowed)));ok=True;break
   if ok:break
  if not ok:miss.append(s)
 return {'D':D,'sp':sp,'hall_sets':len(S),'certified':len(certificates),'miss':[(m,[h[i] for i in range(n) if m>>i&1]) for m in miss],'certificates':certificates}


import ast,collections
from pathlib import Path
P=collections.defaultdict(set)
s=Path('math-radio-seven-slack-profile/classify_log.txt').read_text();A=json.loads(s[s.index('{\n'):]);isolated={(D,tuple(sp)) for D,sp in A['tiny_exceptions']}
s=Path('math-radio-seven-slack-parametric/finite_log.txt').read_text();A=ast.literal_eval(next(l[9:] for l in s.splitlines() if l.startswith('residual ')))
for D,a,e,k in A:P[(D,tuple(sorted((D-a,*e))))].add('parametric-residual')
s=Path('math-radio-seven-slack-small/finite_log.txt').read_text();A=ast.literal_eval(next(l[9:] for l in s.splitlines() if l.startswith('residual ')))
for ext,a,D,*k in A:P[(D,tuple(sorted(v for v in (a,D-a,*ext) if v>1)))].add('small-inverse-residual')
for D in range(10,17):
 for a in range(1,D//2+1):
  if math.gcd(a,D)!=1:continue
  for ext in ((8,),(2,7),(3,6),(4,5),(2,2,6),(2,3,5),(2,4,4),(3,3,4),(2,2,2,5),(2,2,3,4),(2,3,3,3),(2,2,2,2,4),(2,2,2,3,3),(2,2,2,2,2,3),(2,2,2,2,2,2,2)):
   if a>max(ext):continue
   sp=tuple(sorted(v for v in (a,D-a,*ext) if v>1))
   if len(sp)<=D-5 and max(sp)<D:P[(D,sp)].add('tiny-small-complement')
# Isolated list is disjoint by carry classification and handled in separate lane.
assert not isolated.intersection(P)
rows=[{'D':D,'sp':sp,'groups':sorted(v)} for (D,sp),v in sorted(P.items())];Path('math-radio-seven-slack-residual/inventory.json').write_text(json.dumps(rows,indent=2));print('inventory',len(rows),flush=True)
out=[]
for z in rows:
 r=certify(z['D'],z['sp']);r['groups']=z['groups'];out.append(r);print(r['D'],r['sp'],r['certified'],r['miss'],flush=True)
Path('math-radio-seven-slack-residual/hall_results.json').write_text(json.dumps(out,indent=2))

```

### `hall_replay.py` SHA-256 `3f3d14aa0b3093405ea574d5905e325665f120e3db2f0e7abca25a5875aa5df7`

```python
import json,itertools,collections
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-residual');data=json.loads((p/'hall_results.json').read_text())
S=collections.Counter()
for z in data:
 D=z['D'];h=tuple(z['sp'])+(1,)*(D-5-len(z['sp']));n=len(h);q=tuple(D-k for k in h)
 # Independent enumerate by strict subset cardinality; weights sorted and positive allow early termination.
 T=[]
 for k in range(n+1):
  if sum(sorted(q)[:k])>=D:break
  for I in itertools.combinations(range(n),k):
   if sum(q[i] for i in I)<D:T.append(frozenset(I))
 for s,j,lam,n_allowed in z['certificates']:
  assert all((lam[i]+j*h[i])%D==0 for i in range(n));assert 2<=j<D
  H={i for i in range(n) if s>>i&1};allowed=[I for I in T if len(H&I)!=1];assert len(allowed)==n_allowed
  for I in allowed:
   # Aggregate equal q, lambda and strict-bound groups; vertices all but one group at a bound.
   G=collections.Counter((q[i],lam[i],i in I) for i in range(n));V=list(G);lo=[G[g] if g[2] else 0 for g in V];hi=[None if g[2] else G[g] for g in V]
   witness=0
   for free in range(len(V)):
    other=[i for i in range(len(V)) if i!=free]
    for x in itertools.product(*[(lo[i],) if hi[i] is None else (lo[i],hi[i]) for i in other]):
     rem=D-sum(V[i][0]*v for i,v in zip(other,x));w=F(rem,V[free][0])
     if w<lo[free] or (hi[free] is not None and w>hi[free]):continue
     y=sum(V[i][1]*v for i,v in zip(other,x))+V[free][1]*w
     assert 0<=y<=D,(D,h,H,I,y);witness+=1;S['vertices']+=1
   assert witness;S['row_patterns']+=1
  S['certificates']+=1
 S['profiles']+=1;S['unresolved_Hall_sets']+=len(z['miss'])
print(json.dumps(dict(S),indent=2))

```

### `pair_support_fm.py` SHA-256 `a7cb2a4fa7534633f13936392e82b1fb3c3eb046da3847d6ca5e7e0443a9a8c9`

```python
import math,itertools,functools,collections,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-residual')

def linear(M,b):
 n=len(M);R=[list(map(F,row))+[F(x)] for row,x in zip(M,b)]
 for k in range(n):
  j=next((j for j in range(k,n) if R[j][k]),None)
  if j is None:return None
  R[k],R[j]=R[j],R[k];v=R[k][k];R[k]=[x/v for x in R[k]]
  for j in range(n):
   if j!=k and R[j][k]:v=R[j][k];R[j]=[x-v*y for x,y in zip(R[j],R[k])]
 return tuple(row[-1] for row in R)

def solve(D,sp,mask):
 h=tuple(sp)+(1,)*(D-5-len(sp));q=tuple(D-k for k in h);n=len(h);I=tuple(i for i in range(n) if mask>>i&1);pair=tuple(h[i] for i in I);others=tuple(i for i in range(n) if i not in I);Q=sum(1<<i for i in I)
 # All other roles pairwise cannot share strict row. Pair deficiency gives unique shared strict row, not shared with another weak.
 assert all(h[i]+h[j]<=D for i,j in itertools.combinations(others,2));assert not any(all(h[k]+h[i]>D for i in I) for k in others)
 # Outside strict types collapse ordinary copies; each type at most singleton. Empty row allowed once.
 T=[0]+[1<<next(i for i in others if h[i]==v) for v in sorted(set(h[i] for i in others))];shared=(Q,Q)
 @functools.lru_cache(None)
 def bounds(lam,row):
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];order=sorted(J,key=lambda i:F(lam[i],q[i]));base=sum(lam[i] for i in J if t>>i&1);rem=D-sum(q[i] for i in J if t>>i&1)
  def opt(order):
   z=F(base);r=rem
   for i in order:
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   return None
  return opt(order),opt(order[::-1])
 C=[]
 for j in range(2,D):
  g=[(-j*k)%D for k in h]
  for m in range(1<<len(sp)):
   lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
   if all(0<=lam[i]<=q[i] for i in others) and all((l is None or 0<=l and u<=D) for t in T for l,u in [bounds(lam,(t,0))]):C.append((j,m,lam))
 S=collections.Counter();layouts=set();a,b=(1<<i for i in I)
 # Each pair column has at most one additional row. They may be absent, share one, or occupy separate rows.
 layouts.add((shared,))
 for t in T:
  for r in (a,b,Q):layouts.add((shared,(t,r)))
 for t,u in itertools.product(T,repeat=2):
  if t==u==0:continue # at most one nonstrict row from n−1 strict witness rows
  layouts.add((shared,(t,a),(u,b)))
 @functools.lru_cache(None)
 def feasible(row,assign):
  if not assign:return True
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];lam=[C[j][2] for j,s in assign];G=collections.Counter((q[i],bool(t>>i&1),tuple(v[i] for v in lam)) for i in J);V=list(G);g=len(V);ineq=[]
  def add(v,b,strict=False):ineq.append((tuple(map(F,v)),F(b),strict))
  add([v[0] for v in V],D);add([-v[0] for v in V],-D)
  for i,v in enumerate(V):
   a=[0]*g;a[i]=-1;add(a,-G[v] if v[1] else 0)
   if not v[1]:a[i]=1;add(a,G[v])
  for j,(_,s) in enumerate(assign):add([v[2][j] if s==0 else -v[2][j] for v in V],0 if s==0 else -D,True)
  def reduce(R):
   M={}
   for a,b,t in R:
    if not any(a):
     if b<0 or b==0 and t:return None
     continue
    k=abs(next(v for v in a if v));a=tuple(v/k for v in a);b/=k
    if a not in M or b<M[a][0] or b==M[a][0] and t:M[a]=(b,t)
   return [(a,b,t) for a,(b,t) in M.items()]
  R=reduce(ineq)
  while R is not None and R:
   g=len(R[0][0]);k=min(range(g),key=lambda i:sum(a[i]>0 for a,b,t in R)*sum(a[i]<0 for a,b,t in R));P=[z for z in R if z[0][k]>0];N=[z for z in R if z[0][k]<0];Z=[(a[:k]+a[k+1:],b,t) for a,b,t in R if not a[k]];S['elimination_pairs']+=len(P)*len(N)
   for a,b,t in P:
    for c,d,u in N:
     x=-c[k];y=a[k];v=tuple(x*i+y*j for i,j in zip(a,c));Z.append((v[:k]+v[k+1:],x*b+y*d,t or u))
   R=reduce(Z)
  return R is not None
 out=[]
 for layout in sorted(layouts):
  options={}
  for j,(cl,m,lam) in enumerate(C):
   op=[]
   for k,row in enumerate(layout):
    l,u=bounds(lam,row)
    if l is None:continue
    if l<0:op.append((k,0))
    if u>D:op.append((k,1))
   options[j]=op
  order=sorted(options,key=lambda j:len(options[j]));asgn=[[] for _ in layout];states=0;answer=None
  # Backtracking with exact row-wise positive-slack feasibility. Any feasible assignment is a relaxation, not a matrix.
  def rec(k):
   nonlocal states,answer
   states+=1
   if k==len(order):answer=[tuple(v) for v in asgn];return True
   j=order[k]
   for row,side in options[j]:
    asgn[row].append((j,side));a=tuple(sorted(asgn[row]))
    if feasible(layout[row],a) and rec(k+1):return True
    asgn[row].pop()
   return False
  possible=rec(0);S['search_states']+=states;out.append(dict(layout=layout,states=states,possible=possible,assignment=answer));
  if possible:print('UNRESOLVED',D,sp,layout,states,flush=True)
 return dict(D=D,sp=sp,mask=mask,pair=pair,classes=C,layouts=out,stats=dict(S),excluded=not any(x['possible'] for x in out))
if __name__=='__main__':
 out=[]
 for D,sp,pair in [(10, [2, 2, 6, 9], 12), (10, [2, 3, 7, 7], 12), (10, [2, 7, 9], 6), (10, [3, 4, 5, 7], 10), (10, [3, 4, 5, 7], 12), (10, [3, 6, 9], 6), (10, [3, 7, 8], 6), (10, [8, 9], 3), (11, [2, 2, 3, 5, 9], 20), (11, [2, 2, 3, 5, 9], 24), (11, [2, 2, 5, 6, 6], 24), (11, [2, 2, 7, 9], 12), (11, [2, 3, 4, 5, 7], 24), (11, [2, 3, 7, 8], 12), (11, [2, 4, 7, 7], 12), (11, [2, 7, 10], 6), (11, [3, 4, 5, 8], 12), (11, [3, 8, 8], 6), (11, [8, 10], 3), (12, [2, 5, 7, 7], 12), (12, [2, 7, 11], 6), (12, [5, 7, 8], 5), (12, [8, 11], 3), (13, [2, 2, 3, 5, 11], 20), (13, [2, 2, 7, 11], 12), (13, [2, 3, 4, 5, 9], 24), (13, [2, 3, 7, 10], 12), (13, [2, 6, 7, 7], 12), (13, [3, 4, 5, 10], 12), (13, [8, 12], 3), (14, [3, 4, 5, 11], 10), (14, [3, 8, 11], 6), (14, [8, 13], 3), (15, [2, 2, 7, 13], 12), (17, [2, 3, 4, 5, 13], 24)]:
  r=solve(D,sp,pair);out.append(r);(p/'pair_support_fm_results.json').write_text(json.dumps(out,indent=2));print('REPORT',D,sp,r['excluded'],r['stats'],len(r['classes']),len(r['layouts']),flush=True)

```

### `pair_support_cert.py` SHA-256 `efa2ad1c30aad3b44ce358e60f3ca96a9ea4b0a18da07b8eecedf590e4d8a208`

```python
import math,itertools,functools,collections,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-residual')

def linear(M,b):
 n=len(M);R=[list(map(F,row))+[F(x)] for row,x in zip(M,b)]
 for k in range(n):
  j=next((j for j in range(k,n) if R[j][k]),None)
  if j is None:return None
  R[k],R[j]=R[j],R[k];v=R[k][k];R[k]=[x/v for x in R[k]]
  for j in range(n):
   if j!=k and R[j][k]:v=R[j][k];R[j]=[x-v*y for x,y in zip(R[j],R[k])]
 return tuple(row[-1] for row in R)

def solve(D,sp,mask):
 h=tuple(sp)+(1,)*(D-5-len(sp));q=tuple(D-k for k in h);n=len(h);I=tuple(i for i in range(n) if mask>>i&1);pair=tuple(h[i] for i in I);others=tuple(i for i in range(n) if i not in I);Q=sum(1<<i for i in I)
 # All other roles pairwise cannot share strict row. Pair deficiency gives unique shared strict row, not shared with another weak.
 assert all(h[i]+h[j]<=D for i,j in itertools.combinations(others,2));assert not any(all(h[k]+h[i]>D for i in I) for k in others)
 # Outside strict types collapse ordinary copies; each type at most singleton. Empty row allowed once.
 T=[0]+[1<<next(i for i in others if h[i]==v) for v in sorted(set(h[i] for i in others))];shared=(Q,Q)
 @functools.lru_cache(None)
 def bounds(lam,row):
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];order=sorted(J,key=lambda i:F(lam[i],q[i]));base=sum(lam[i] for i in J if t>>i&1);rem=D-sum(q[i] for i in J if t>>i&1)
  def opt(order):
   z=F(base);r=rem
   for i in order:
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   return None
  return opt(order),opt(order[::-1])
 C=[]
 for j in range(2,D):
  g=[(-j*k)%D for k in h]
  for m in range(1<<len(sp)):
   lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
   if all(0<=lam[i]<=q[i] for i in others) and all((l is None or 0<=l and u<=D) for t in T for l,u in [bounds(lam,(t,0))]):C.append((j,m,lam))
 S=collections.Counter();layouts=set();a,b=(1<<i for i in I)
 # Each pair column has at most one additional row. They may be absent, share one, or occupy separate rows.
 layouts.add((shared,))
 for t in T:
  for r in (a,b,Q):layouts.add((shared,(t,r)))
 for t,u in itertools.product(T,repeat=2):
  if t==u==0:continue # at most one nonstrict row from n−1 strict witness rows
  layouts.add((shared,(t,a),(u,b)))
 certificates={}
 @functools.lru_cache(None)
 def feasible(row,assign):
  if not assign:return True
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];lam=[C[j][2] for j,s in assign];G=collections.Counter((q[i],bool(t>>i&1),tuple(v[i] for v in lam)) for i in J);V=list(G);g=len(V);ineq=[]
  def add(v,b,strict=False):ineq.append((tuple(map(F,v)),F(b),strict))
  add([v[0] for v in V],D);add([-v[0] for v in V],-D)
  for i,v in enumerate(V):
   a=[0]*g;a[i]=-1;add(a,-G[v] if v[1] else 0)
   if not v[1]:a[i]=1;add(a,G[v])
  for j,(_,s) in enumerate(assign):add([v[2][j] if s==0 else -v[2][j] for v in V],0 if s==0 else -D,True)
  def scale(c,k):return {i:v*k for i,v in c.items()}
  def combine(c,d,x,y):
   r=scale(c,x)
   for i,v in d.items():r[i]=r.get(i,F(0))+y*v
   return r
  witness=None
  def reduce(R):
   nonlocal witness
   M={}
   for a,b,t,c in R:
    if not any(a):
     if b<0 or b==0 and t:witness=c;return None
     continue
    k=abs(next(v for v in a if v));a=tuple(v/k for v in a);b/=k;c=scale(c,1/k)
    if a not in M or b<M[a][0] or b==M[a][0] and t:M[a]=(b,t,c)
   return [(a,b,t,c) for a,(b,t,c) in M.items()]
  R=reduce([(a,b,t,{i:F(1)}) for i,(a,b,t) in enumerate(ineq)])
  while R is not None and R:
   g=len(R[0][0]);k=min(range(g),key=lambda i:sum(a[i]>0 for a,b,t,c in R)*sum(a[i]<0 for a,b,t,c in R));P=[z for z in R if z[0][k]>0];N=[z for z in R if z[0][k]<0];Z=[(a[:k]+a[k+1:],b,t,c) for a,b,t,c in R if not a[k]];S['elimination_pairs']+=len(P)*len(N)
   for a,b,t,c in P:
    for e,d,u,f in N:
     x=-e[k];y=a[k];v=tuple(x*i+y*j for i,j in zip(a,e));Z.append((v[:k]+v[k+1:],x*b+y*d,t or u,combine(c,f,x,y)))
   R=reduce(Z)
  if R is None:
   assert witness is not None;certificates[(row,assign)]=[(i,str(v)) for i,v in sorted(witness.items())];S['certificates']+=1;return False
  return True
 out=[]
 for layout in sorted(layouts):
  options={}
  for j,(cl,m,lam) in enumerate(C):
   op=[]
   for k,row in enumerate(layout):
    l,u=bounds(lam,row)
    if l is None:continue
    if l<0:op.append((k,0))
    if u>D:op.append((k,1))
   options[j]=op
  order=sorted(options,key=lambda j:len(options[j]));asgn=[[] for _ in layout];states=0;answer=None
  # Backtracking with exact row-wise positive-slack feasibility. Any feasible assignment is a relaxation, not a matrix.
  def rec(k):
   nonlocal states,answer
   states+=1
   if k==len(order):answer=[tuple(v) for v in asgn];return True
   j=order[k]
   for row,side in options[j]:
    asgn[row].append((j,side));a=tuple(sorted(asgn[row]))
    if feasible(layout[row],a) and rec(k+1):return True
    asgn[row].pop()
   return False
  possible=rec(0);S['search_states']+=states;out.append(dict(layout=layout,states=states,possible=possible,assignment=answer));
  if possible:print('UNRESOLVED',D,sp,layout,states,flush=True)
 return dict(D=D,sp=sp,mask=mask,pair=pair,classes=C,layouts=out,stats=dict(S),certificates=[(row,assign,w) for (row,assign),w in certificates.items()],excluded=not any(x['possible'] for x in out))
if __name__=='__main__':
 out=[]
 for D,sp,pair in [(10, [2, 2, 6, 9], 12), (10, [2, 3, 7, 7], 12), (10, [2, 7, 9], 6), (10, [3, 4, 5, 7], 10), (10, [3, 4, 5, 7], 12), (10, [3, 6, 9], 6), (10, [3, 7, 8], 6), (10, [8, 9], 3), (11, [2, 2, 3, 5, 9], 20), (11, [2, 2, 3, 5, 9], 24), (11, [2, 2, 5, 6, 6], 24), (11, [2, 2, 7, 9], 12), (11, [2, 3, 4, 5, 7], 24), (11, [2, 3, 7, 8], 12), (11, [2, 4, 7, 7], 12), (11, [2, 7, 10], 6), (11, [3, 4, 5, 8], 12), (11, [3, 8, 8], 6), (11, [8, 10], 3), (12, [2, 5, 7, 7], 12), (12, [2, 7, 11], 6), (12, [5, 7, 8], 5), (12, [8, 11], 3), (13, [2, 2, 3, 5, 11], 20), (13, [2, 2, 7, 11], 12), (13, [2, 3, 4, 5, 9], 24), (13, [2, 3, 7, 10], 12), (13, [2, 6, 7, 7], 12), (13, [3, 4, 5, 10], 12), (13, [8, 12], 3), (14, [3, 4, 5, 11], 10), (14, [3, 8, 11], 6), (14, [8, 13], 3), (15, [2, 2, 7, 13], 12), (17, [2, 3, 4, 5, 13], 24)]:
  r=solve(D,sp,pair);out.append(r);(p/'pair_support_cert_results.json').write_text(json.dumps(out,indent=2));print('REPORT',D,sp,r['excluded'],r['stats'],len(r['classes']),len(r['layouts']),flush=True)

```

### `pair_support_certificate_replay.py` SHA-256 `afbbae7f155d0b8bcc30328952e9913f539ac82fed1a5f5bd0f794f32f897af1`

```python
import itertools,collections,json,functools
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-residual');A=json.loads((p/'pair_support_cert_results.json').read_text());out=[]
for x in A:
 D,sp,mask=x['D'],x['sp'],x['mask'];h=tuple(sp)+(1,)*(D-5-len(sp));q=tuple(D-k for k in h);n=len(h);I=tuple(i for i in range(n) if mask>>i&1);others=tuple(i for i in range(n) if i not in I);S=collections.Counter();C=x['classes'];assert all(h[i]+h[j]<=D for i,j in itertools.combinations(others,2)) and not any(all(h[k]+h[i]>D for i in I) for k in others);Q=mask;T=[0]+[1<<next(i for i in others if h[i]==v) for v in sorted(set(h[i] for i in others))];shared=(Q,Q)
 @functools.lru_cache(None)
 def bounds(lam,row):
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];G=collections.Counter((q[i],lam[i],bool(t>>i&1)) for i in J);V=list(G);lo=[G[v] if v[2] else 0 for v in V];hi=[None if v[2] else G[v] for v in V];z=[]
  for free in range(len(V)):
   K=[i for i in range(len(V)) if i!=free]
   for y in itertools.product(*[(lo[i],) if hi[i] is None else (lo[i],hi[i]) for i in K]):
    rem=D-sum(V[i][0]*v for i,v in zip(K,y));w=F(rem,V[free][0])
    if w<lo[free] or hi[free] is not None and w>hi[free]:continue
    z.append(sum(V[i][1]*v for i,v in zip(K,y))+V[free][1]*w);S['row_vertices']+=1
  return (min(z),max(z)) if z else (None,None)
 for j,m,lam in C:
  assert 2<=j<D and all((v+j*k)%D==0 for v,k in zip(lam,h));assert all(0<=lam[i]<=q[i] for i in others)
  for t in T:
   l,u=bounds(tuple(lam),(t,0));assert l is None or 0<=l and u<=D
 verified=set()
 for row,assign,cert in x['certificates']:
  row=tuple(row);assign=tuple(tuple(v) for v in assign);t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];lam=[C[j][2] for j,s in assign];G=collections.Counter((q[i],bool(t>>i&1),tuple(v[i] for v in lam)) for i in J);V=list(G);g=len(V);R=[]
  def add(a,b,z=False):R.append((tuple(map(F,a)),F(b),z))
  add([v[0] for v in V],D);add([-v[0] for v in V],-D)
  for i,v in enumerate(V):
   a=[0]*g;a[i]=-1;add(a,-G[v] if v[1] else 0)
   if not v[1]:a[i]=1;add(a,G[v])
  for j,(_,s) in enumerate(assign):add([v[2][j] if s==0 else -v[2][j] for v in V],0 if s==0 else -D,True)
  lhs=[F(0)]*g;rhs=F(0);strict=False
  for i,c in cert:
   c=F(c);assert c>=0 and 0<=i<len(R);a,b,z=R[i];lhs=[v+c*w for v,w in zip(lhs,a)];rhs+=c*b;strict|=bool(c and z)
  assert not any(lhs) and (rhs<0 or rhs==0 and strict),(D,sp,row,assign,lhs,rhs);verified.add((row,assign));S['certificates']+=1
 a,b=(1<<i for i in I);layouts={(shared,)}
 for t in T:
  for r in (a,b,Q):layouts.add((shared,(t,r)))
 for t,u in itertools.product(T,repeat=2):
  if t==u==0:continue
  layouts.add((shared,(t,a),(u,b)))
 assert layouts=={tuple(tuple(z) for z in r['layout']) for r in x['layouts']}
 for layout in sorted(layouts):
  options={}
  for j,(_,__,lam) in enumerate(C):
   op=[]
   for k,row in enumerate(layout):
    l,u=bounds(tuple(lam),row)
    if l is None:continue
    if l<0:op.append((k,0))
    if u>D:op.append((k,1))
   options[j]=op
  order=sorted(options,key=lambda j:len(options[j]));assign=[[] for _ in layout]
  def rec(k):
   S['states']+=1
   if k==len(order):return True
   j=order[k]
   for row,s in options[j]:
    assign[row].append((j,s));key=(layout[row],tuple(sorted(assign[row])))
    if key not in verified and rec(k+1):return True
    assign[row].pop()
   return False
  assert not rec(0),(D,sp,layout);S['layouts']+=1
 out.append(dict(D=D,sp=sp,mask=mask,stats=dict(S)));print(out[-1],flush=True)
(p/'pair_support_certificate_replay_results.json').write_text(json.dumps(out,indent=2))

```

### `star_support.py` SHA-256 `7aa30be5806c41709357beaed2a4bf7582a815509eda6e4e8b58598dc2667741`

```python
import math,itertools,functools,collections,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-residual');A=json.loads((p/'hall_results.json').read_text())

def solve(D,sp,mask,vertex=False):
 h=tuple(sp)+(1,)*(D-5-len(sp));q=tuple(D-k for k in h);n=len(h);I=tuple(i for i in range(n) if mask>>i&1);others=tuple(i for i in range(n) if i not in I);B=max(I,key=lambda i:h[i]);W=[i for i in I if i!=B];allmask=(1<<n)-1
 if not all(h[B]+h[i]>D for i in W) or not all(h[i]+h[j]<=D for i,j in itertools.combinations(W,2)):return dict(D=D,sp=sp,mask=mask,excluded=False,reason='not_star')
 if len(I)>3:return dict(D=D,sp=sp,mask=mask,excluded=True,reason='center_support_exhausted',shared_rows=len(I)-1)
 if not all(h[i]+h[j]<=D for i,j in itertools.combinations(others,2)) or any(all(h[k]+h[i]>D for i in (B,w)) for k in others for w in W):return dict(D=D,sp=sp,mask=mask,excluded=False,reason='outside_overlap')
 shared=[((1<<B)|(1<<w),allmask) for w in W];outside=[(0,allmask^(1<<B))]+[(1<<i,allmask^(1<<B)) for i in others];S=collections.Counter()
 @functools.lru_cache(None)
 def bounds(lam,row):
  t,P=row;J=[i for i in range(n) if P>>i&1];order=sorted(J,key=lambda i:F(lam[i],q[i]));base=sum(lam[i] for i in J if t>>i&1);rem=D-sum(q[i] for i in J if t>>i&1)
  def opt(order):
   z=F(base);r=rem
   for i in order:
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   return None
  return opt(order),opt(order[::-1])
 C=[]
 for j in range(2,D):
  g=[(-j*k)%D for k in h]
  for m in range(1<<len(I)):
   lam=g[:]
   for k,i in enumerate(I):
    if m>>k&1:lam[i]-=D
   lam=tuple(lam)
   if all(0<=lam[i]<=q[i] for i in others) and all(l is None or 0<=l and u<=D for row in outside for l,u in [bounds(lam,row)]):C.append((j,m,lam))
 options={}
 for j,(_,__,lam) in enumerate(C):
  op=[]
  for k,row in enumerate(shared):
   l,u=bounds(lam,row)
   if l<0:op.append((k,0))
   if u>D:op.append((k,1))
  options[j]=op
 @functools.lru_cache(None)
 def feasible(row,assign):
  if not assign:return True
  t,P=row;J=[i for i in range(n) if P>>i&1];lam=[C[j][2] for j,s in assign];G=collections.Counter((q[i],bool(t>>i&1),tuple(v[i] for v in lam)) for i in J);V=list(G);g=len(V)
  if vertex:
   N=g+1;eq=tuple(v[0] for v in V)+(0,);ineq=[]
   for i,v in enumerate(V):
    z=[0]*N;z[i]=-1;ineq.append((tuple(z),-G[v] if v[1] else 0))
    if not v[1]:z[i]=1;ineq.append((tuple(z),G[v]))
   z=[0]*N;z[-1]=-1;ineq.append((tuple(z),0))
   for j,(_,s) in enumerate(assign):ineq.append((tuple(v[2][j] if s==0 else -v[2][j] for v in V)+(1,),0 if s==0 else -D))
   def linear(M,b):
    R=[list(map(F,x))+[F(y)] for x,y in zip(M,b)]
    for i in range(N):
     j=next((j for j in range(i,N) if R[j][i]),None)
     if j is None:return None
     R[i],R[j]=R[j],R[i];v=R[i][i];R[i]=[x/v for x in R[i]]
     for j in range(N):
      if j!=i and R[j][i]:v=R[j][i];R[j]=[x-v*y for x,y in zip(R[j],R[i])]
    return tuple(x[-1] for x in R)
   for active in itertools.combinations(ineq,g):
    x=linear((eq,*[v for v,b in active]),(D,*[b for v,b in active]));S['vertices']+=1
    if x is not None and x[-1]>0 and all(sum(a*b for a,b in zip(v,x))<=rhs for v,rhs in ineq):return True
   return False
  R=[]
  def add(a,b,z=False):R.append((tuple(map(F,a)),F(b),z))
  add([v[0] for v in V],D);add([-v[0] for v in V],-D)
  for i,v in enumerate(V):
   z=[0]*g;z[i]=-1;add(z,-G[v] if v[1] else 0)
   if not v[1]:z[i]=1;add(z,G[v])
  for j,(_,s) in enumerate(assign):add([v[2][j] if s==0 else -v[2][j] for v in V],0 if s==0 else -D,True)
  def reduce(R):
   M={}
   for a,b,t in R:
    if not any(a):
     if b<0 or b==0 and t:return None
     continue
    k=abs(next(v for v in a if v));a=tuple(v/k for v in a);b/=k
    if a not in M or b<M[a][0] or b==M[a][0] and t:M[a]=(b,t)
   return [(a,b,t) for a,(b,t) in M.items()]
  R=reduce(R)
  while R is not None and R:
   g=len(R[0][0]);k=min(range(g),key=lambda i:sum(a[i]>0 for a,b,t in R)*sum(a[i]<0 for a,b,t in R));P=[z for z in R if z[0][k]>0];N=[z for z in R if z[0][k]<0];Z=[(a[:k]+a[k+1:],b,t) for a,b,t in R if not a[k]];S['fm_pairs']+=len(P)*len(N)
   for a,b,t in P:
    for c,d,u in N:
     x=-c[k];y=a[k];v=tuple(x*i+y*j for i,j in zip(a,c));Z.append((v[:k]+v[k+1:],x*b+y*d,t or u))
   R=reduce(Z)
  return R is not None
 order=sorted(options,key=lambda j:len(options[j]));asgn=[[],[]]
 def rec(k):
  S['states']+=1
  if k==len(order):return True
  j=order[k]
  for row,s in options[j]:
   asgn[row].append((j,s));a=tuple(sorted(asgn[row]))
   if feasible(shared[row],a) and rec(k+1):return True
   asgn[row].pop()
  return False
 possible=rec(0);return dict(D=D,sp=sp,mask=mask,excluded=not possible,classes=C,shared=shared,stats=dict(S),assignment=asgn if possible else None)
if __name__=='__main__':
 for vertex in (False,True):
  out=[]
  for x in A:
   for m,_ in x['miss']:
    if m.bit_count()>=3:
     r=solve(x['D'],x['sp'],m,vertex);out.append(r);print('REPORT',vertex,r['D'],r['sp'],r['mask'],r['excluded'],r.get('stats'),flush=True)
  (p/('star_support_vertex_results.json' if vertex else 'star_support_fm_results.json')).write_text(json.dumps(out,indent=2))

```

### `path_fast.py` SHA-256 `71070e24b4d15f168b69defceb8e327de03f9ad2f7de4126c761bc59a4fe7c62`

```python
import itertools,math,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-residual');A=json.loads((p/'hall_results.json').read_text());out=[]

def solve(D,sp,marks=None):
 h=list(sp)+[1]*(D-5-len(sp));V0=sorted(set(h));strong={1};d=D-7;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 for H in V0:
  if math.gcd(H,D)>1:continue
  oth=h[:];oth.remove(H);g={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in g.items()):strong.add(H)
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 marks=marks or {};roles=[(i,0) for i in h]
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);O=roles.count((1,0));special=[v for v in roles if v[0]!=1]
 def affine(v,k):
  i,t=v
  if t:return marks[i][0],marks[i][1][k]
  return F(D,1 if i in strong else i),base(i,k)
 S={(i,k):affine(i,k[0])[1] for i in V for k in V if i!=k or cnt[V.index(i)]>1};C={(i,k):sum(affine(i,k[0])) for i,k in S};L={v:F(D,math.gcd(D,v[0])) for v in V}
 if min(S.values())<=0:return {'reason':'nonpositive-slope','strong':sorted(strong)}
 mc=None;ct=0
 for first in V:
  fi=V.index(first)
  @functools.lru_cache(None)
  def cyc(rem,last):
   if sum(rem)==1:return F(1) if last==first and rem[fi] else None
   j=V.index(last);q=rem[:j]+(rem[j]-1,)+rem[j+1:];z=[]
   for k,v in enumerate(V):
    if q[k] and (v,last) in S:
     x=cyc(q,v)
     if x is not None:z.append(x*S[v,last])
   return min(z) if z else None
  for rem in itertools.product(*(range(x+1) for x in cnt)):
   if not rem[fi] or sum(rem)<2 or sum(rem)%2:continue
   for j,last in enumerate(V):
    if not rem[j] or (last,first) not in S:continue
    x=cyc(rem,last)
    if x is None:continue
    z=x*S[last,first];ct+=1
    if z<1:return {'reason':'even-cycle','slope':str(z),'strong':sorted(strong)}
    mc=z if mc is None else min(mc,z)
 if mc is None:mc=F(1)
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 def sub(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def path(rem,last,b):
  if not any(rem):return L[last] if last is not None else F(1)
  if b==0:return None
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=sub(rem,i);p=path(q,v,b);z.append(p*(C[last,v] if last is not None else 1))
   if last is not None and b>1:z.append(L[last]*path(q,v,b-1))
  return min(z)
 weak=[v for v in special if v[0] not in strong];cycle_options={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   use=tuple(cyc.count(v) for v in V);z=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1)
   old=cycle_options.get(use);cycle_options[use]=z if old is None else min(z,old)
 @functools.lru_cache(None)
 def mixed(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[path(rem,None,b)]
  if b>1:
   for use,z in cycle_options.items():
    if all(x>=y for x,y in zip(rem,use)):
     q=tuple(x-y for x,y in zip(rem,use));r=mixed(q,b-1)
     if r is not None:vals.append(z*r)
  else:
   if rem in cycle_options:vals.append(cycle_options[rem])
  return min(vals)
 z=path(cnt,None,blocks);v=mixed(cnt,blocks)
 return {'strong':sorted(strong),'blocks':blocks,'even_cycles':ct,'min_even_slope':str(mc),'path':str(z),'mixed_min':str(v),'reference':ref,'ratio':float(v/ref),'passed':v>ref}


```

### `path_fast_baseline.py` SHA-256 `e75d94e7578decce0c2a600211088ab06aeb889fc9c66eb58e83dbebea277a56`

```python
import json,sys
from pathlib import Path
sys.path.insert(0,'math-radio-seven-slack-residual');from path_fast import solve
p=Path('math-radio-seven-slack-residual');A=json.loads((p/'hall_results.json').read_text());out=[]
for z in A:
 if z['miss']:continue
 r=solve(z['D'],z['sp']);r.update(D=z['D'],sp=z['sp'],groups=z['groups']);out.append(r);print(r,flush=True)
(p/'path_base_results.json').write_text(json.dumps(out,indent=2))

```

### `path_marked.py` SHA-256 `d1a35bd7950337c280f5689ceceea7c18bebd4ed6b0b65455c572132b39268c7`

```python
import math,itertools,functools,json,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,'math-radio-seven-slack-residual');from path_fast import solve
p=Path('math-radio-seven-slack-residual');A=json.loads((p/'path_base_results.json').read_text());out=[]
for r in A:
 if r.get('passed'):continue
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));strong=set(r['strong'])
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 J={}
 for j in range(2,D):
  de={k:(-j*k)%D-(D-k) for k in V};pos={k:v for k,v in de.items() if v>0};rej=[]
  for i in V:
   if de[i]>0 or any(-de[i]*base(i,k)<v for k,v in pos.items() if k!=i or h.count(i)>1):rej.append(i)
  if len(rej)==1 and de[rej[0]]>0 and rej[0] not in strong:J.setdefault(rej[0],[]).append((j,de))
 opts={}
 for i,L in J.items():
  Q=[('strict',F(D,i),{k:base(i,k) for k in V})]+[(str(j),F(D,de[i]),{k:F(-de[k],de[i]) for k in V}) for j,de in L];C={}
  for u,v in itertools.combinations(Q,2):
   if h.count(i)>1 and u[0]!='strict':continue
   theta={F(0),F(1,4),F(1,3),F(1,2),F(2,3),F(3,4),F(1)}
   for k in V:
    if u[2][k]!=v[2][k]:
     t=(1-v[2][k])/(u[2][k]-v[2][k]);
     if 0<=t<=1:theta.add(t)
   for t in theta:
    a=t*u[1]+(1-t)*v[1];c={k:t*u[2][k]+(1-t)*v[2][k] for k in V}
    if all(z>0 for k,z in c.items() if k!=i or h.count(i)>1):
     if a==Q[0][1] and c==Q[0][2]:continue
     C[(a,tuple(c.items()))]=(a,c,u[0],v[0],str(t))
  opts[i]=sorted(C.values(),key=lambda z:(z[0],min(q for k,q in z[1].items() if k!=i or h.count(i)>1)),reverse=True)
 # Try one mark, then small combinations; stop on rigorously passing witness.
 best=None;marks0=None;tested=0
 for m in range(1,len(opts)+1):
  if best and best.get('passed') or tested>=1200:break
  for I in itertools.combinations(opts,m):
   if best and best.get('passed') or tested>=1200:break
   for comb in itertools.product(*(opts[i] for i in I)):
    marks={i:(x[0],x[1]) for i,x in zip(I,comb)};z=solve(D,sp,marks);tested+=1
    if z.get('ratio',0)>(best or {}).get('ratio',0):best=z;marks0={i:x for i,x in zip(I,comb)}
    if z.get('passed') or tested>=1200:break
 if best:
  best.update(D=D,sp=sp,groups=r['groups'],tested=tested,marks={str(i):[str(x[0]),{str(k):str(v) for k,v in x[1].items()},x[2],x[3],x[4]] for i,x in marks0.items()})
 else:best={'D':D,'sp':sp,'groups':r['groups'],'tested':tested,'no_paid_mark':True,'class_options':{str(i):len(v) for i,v in opts.items()}}
 out.append(best);print(best,flush=True)
 (p/'path_marked_results.json').write_text(json.dumps(out,indent=2))

```

### `path_conditional.py` SHA-256 `db8b1aeee98d6e91477bff65d0765f0e6e9a1176dab53efe19cda04969a20a43`

```python
import json,sys
from pathlib import Path
sys.path.insert(0,'math-radio-seven-slack-residual');from path_fast import solve
p=Path('math-radio-seven-slack-residual');A=json.loads((p/'hall_results.json').read_text());out=[]
for z in A:
 if not z['miss']:continue
 r=solve(z['D'],z['sp']);r.update(D=z['D'],sp=z['sp'],groups=z['groups']);out.append(r);print(r,flush=True)
(p/'path_conditional_results.json').write_text(json.dumps(out,indent=2))

```

### `path_conditional_marked.py` SHA-256 `5fd7e798f347043a996832353da9bb0fbbf21e9e7a1165f60233dfa2f1cf9677`

```python
import math,itertools,functools,json,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,'math-radio-seven-slack-residual');from path_fast import solve
p=Path('math-radio-seven-slack-residual');A=json.loads((p/'path_conditional_results.json').read_text());out=[]
for r in A:
 if r.get('passed'):continue
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));strong=set(r['strong'])
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 J={}
 for j in range(2,D):
  de={k:(-j*k)%D-(D-k) for k in V};pos={k:v for k,v in de.items() if v>0};rej=[]
  for i in V:
   if de[i]>0 or any(-de[i]*base(i,k)<v for k,v in pos.items() if k!=i or h.count(i)>1):rej.append(i)
  if len(rej)==1 and de[rej[0]]>0 and rej[0] not in strong:J.setdefault(rej[0],[]).append((j,de))
 opts={}
 for i,L in J.items():
  Q=[('strict',F(D,i),{k:base(i,k) for k in V})]+[(str(j),F(D,de[i]),{k:F(-de[k],de[i]) for k in V}) for j,de in L];C={}
  for u,v in itertools.combinations(Q,2):
   if h.count(i)>1 and u[0]!='strict':continue
   theta={F(0),F(1,4),F(1,3),F(1,2),F(2,3),F(3,4),F(1)}
   for k in V:
    if u[2][k]!=v[2][k]:
     t=(1-v[2][k])/(u[2][k]-v[2][k]);
     if 0<=t<=1:theta.add(t)
   for t in theta:
    a=t*u[1]+(1-t)*v[1];c={k:t*u[2][k]+(1-t)*v[2][k] for k in V}
    if all(z>0 for k,z in c.items() if k!=i or h.count(i)>1):
     if a==Q[0][1] and c==Q[0][2]:continue
     C[(a,tuple(c.items()))]=(a,c,u[0],v[0],str(t))
  opts[i]=sorted(C.values(),key=lambda z:(z[0],min(q for k,q in z[1].items() if k!=i or h.count(i)>1)),reverse=True)
 # Try one mark, then small combinations; stop on rigorously passing witness.
 best=None;marks0=None;tested=0
 for m in range(1,len(opts)+1):
  if best and best.get('passed') or tested>=1200:break
  for I in itertools.combinations(opts,m):
   if best and best.get('passed') or tested>=1200:break
   for comb in itertools.product(*(opts[i] for i in I)):
    marks={i:(x[0],x[1]) for i,x in zip(I,comb)};z=solve(D,sp,marks);tested+=1
    if z.get('ratio',0)>(best or {}).get('ratio',0):best=z;marks0={i:x for i,x in zip(I,comb)}
    if z.get('passed') or tested>=1200:break
 if best:
  best.update(D=D,sp=sp,groups=r['groups'],tested=tested,marks={str(i):[str(x[0]),{str(k):str(v) for k,v in x[1].items()},x[2],x[3],x[4]] for i,x in marks0.items()})
 else:best={'D':D,'sp':sp,'groups':r['groups'],'tested':tested,'no_paid_mark':True,'class_options':{str(i):len(v) for i,v in opts.items()}}
 out.append(best);print(best,flush=True)
 (p/'path_conditional_marked_results.json').write_text(json.dumps(out,indent=2))

```

### `path_all_replay.py` SHA-256 `bfbe28965df6c203835645f2c378b7252f24293cfd8763fa5cb47fd0d3a664ce`

```python
import math,itertools,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-residual');A=[]
for name in ['path_base_results.json','path_marked_results.json','path_conditional_marked_results.json']:
 for r in json.loads((p/name).read_text()):
  if r.get('passed'):A.append((name,r))
out=[]
for name,r in A:
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V0=sorted(set(h));strong=set(r['strong']);marks={int(k):v for k,v in r.get('marks',{}).items()};roles=[(i,0) for i in h]
 for H in strong & set(h):
  oth=h[:];oth.remove(H);assert math.gcd(H,D)==1 and all((g:=(-k*pow(H,-1,D))%D)<=D-k and g*(D-H)>=k for k in set(oth))
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 for i,x in marks.items():
  roles.remove((i,0));roles.append((i,1));t=F(x[4]);assert 0<=t<=1
  def check(label):
   if label=='strict':return F(D,i),{k:base(i,k) for k in V0}
   j=int(label);de={k:(-j*k)%D-(D-k) for k in V0};pos={k:v for k,v in de.items() if v>0};rej=[]
   for k in V0:
    if de[k]>0 or any(-de[k]*base(k,v)<w for v,w in pos.items() if v!=k or h.count(k)>1):rej.append(k)
   assert rej==[i] and de[i]>0
   return F(D,de[i]),{k:F(-de[k],de[i]) for k in V0}
  if h.count(i)>1:assert 'strict' in x[2:4]
  a,b=check(x[2]);c,d=check(x[3]);assert t*a+(1-t)*c==F(x[0]);assert all(t*b[k]+(1-t)*d[k]==F(x[1][str(k)]) for k in V0)
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);blocks=r['blocks']
 def aff(i,k):
  H,M=V[i];K=V[k][0]
  if M:return F(marks[H][0]),F(marks[H][1][str(K)])
  return F(D,1 if H in strong else H),base(H,K)
 C={(i,k):sum(aff(i,k)) for i in range(n) for k in range(n) if i!=k or cnt[i]>1};S={(i,k):aff(i,k)[1] for i,k in C};L=[F(D,math.gcd(D,v[0])) for v in V]
 def sub(q,i):return q[:i]+(q[i]-1,)+q[i+1:]
 @functools.lru_cache(None)
 def chain(q,last):
  if sum(q)==1:return F(1)
  z=sub(q,last);return min(chain(z,i)*C[i,last] for i in range(n) if z[i])
 @functools.lru_cache(None)
 def one(q):return min(chain(q,i)*L[i] for i in range(n) if q[i]) if any(q) else F(1)
 @functools.lru_cache(None)
 def split(q,b):
  if b==1 or not any(q):return one(q)
  return min(one(z)*split(tuple(x-y for x,y in zip(q,z)),b-1) for z in itertools.product(*(range(x+1) for x in q)))
 z=split(cnt,blocks);assert z==F(r['path'])
 # Independent actual even-cycle DP, no O-run compression.
 best=None;ct=0
 for first in range(n):
  @functools.lru_cache(None)
  def cyc(q,last):
   if sum(q)==1:return F(1) if q[first] and last==first else None
   z=sub(q,last);vals=[u*S[i,last] for i in range(n) if z[i] and (u:=cyc(z,i)) is not None];return min(vals) if vals else None
  for q in itertools.product(*(range(x+1) for x in cnt)):
   if not q[first] or sum(q)<2 or sum(q)%2:continue
   for last in range(n):
    if not q[last] or (last,first) not in S:continue
    v=cyc(q,last)
    if v is not None:v*=S[last,first];best=v if best is None else min(best,v);ct+=1
 assert best is None or best>=1
 weak=[V.index(v) for v in roles if v[0] not in strong];cycopts={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   use=tuple(cyc.count(i) for i in range(n));v=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1);cycopts[use]=min(cycopts.get(use,v),v)
 @functools.lru_cache(None)
 def mix(q,b):
  if not any(q):return F(1)
  if b==0:return None
  z=[split(q,b)]
  for use,v in cycopts.items():
   if all(x>=y for x,y in zip(q,use)):
    t=mix(tuple(x-y for x,y in zip(q,use)),b-1)
    if t is not None:z.append(v*t)
  return min(z)
 v=mix(cnt,blocks);assert v==F(r['mixed_min']) and v>r['reference'];out.append(dict(D=D,sp=sp,source=name,path=str(z),mixed=str(v),cycle_endpoint_states=ct,min_even_slope=str(best),marks=len(marks)))
 print(out[-1],flush=True)
(p/'path_all_replay_results.json').write_text(json.dumps(out,indent=2))

```

### `highpair_general.py` SHA-256 `93c154e2028663764ca83b81d646ecb4351f851008c92f93884b61884fb9988f`

```python
import math,itertools,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-residual');A=json.loads((p/'path_base_results.json').read_text());M={(x['D'],tuple(x['sp'])):x for x in json.loads((p/'path_marked_results.json').read_text())};out=[]
for r in A:
 D,sp=r['D'],r['sp'];key=(D,tuple(sp))
 if key not in M or M[key].get('passed'):continue
 h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));cnt=tuple(h.count(v) for v in V);strong=set(r['strong']);O=h.count(1);d=D-7;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 def sl(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 def c(i,k):return F(D,math.gcd(D,i)) if k is None else sl(i,k)+F(D,1 if i in strong else i)
 bad=set();long=[];ct=0
 for n in range(1,len(sp)+1):
  for q in set(itertools.permutations(sp,n)):
   for bits in itertools.product((0,1),repeat=n):
    seq=tuple(v for k,b in zip(q,bits) for v in ((k,1) if b else (k,)));o=sum(bits)
    if len(seq)<2 or o>O:continue
    z=math.prod(sl(i,k) for i,k in zip(seq,seq[1:]+seq[:1]));ct+=1
    if len(seq)%2 and 0<o<O:z*=D-1
    elif len(seq)%2:continue
    if z<1:
     if len(seq)==2:bad.add(tuple(sorted(seq)))
     else:long.append((seq,str(z)))
 if long:out.append(dict(D=D,sp=sp,long_cycle=long[0],bad_pairs=sorted(bad)));continue
 if any(all(h.count(v)>=list(a+b).count(v) for v in a+b) for a,b in itertools.combinations_with_replacement(sorted(bad),2)):out.append(dict(D=D,sp=sp,disjoint_bad_pairs=sorted(bad)));continue
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 @functools.lru_cache(None)
 def dp(rem,last,b):
  if not any(rem):return c(last,None) if last is not None else F(1)
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z.append(dp(q,v,b)*(c(last,v) if last is not None else 1))
   if last is not None and b>1:z.append(c(last,None)*dp(q,v,b-1))
  return min(z)
 weak=[k for k in sp if k not in strong];cycopts={}
 for n in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,n)):
   if n==2 and tuple(sorted(cyc)) in bad:continue
   use=tuple(cyc.count(v) for v in V);z=math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);cycopts[use]=min(cycopts.get(use,z),z)
 @functools.lru_cache(None)
 def mix(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[dp(rem,None,b)]
  for use,z in cycopts.items():
   if all(x>=y for x,y in zip(rem,use)):
    q=tuple(x-y for x,y in zip(rem,use));v=mix(q,b-1)
    if v is not None:vals.append(z*v)
  return min(vals)
 no=mix(cnt,blocks);P=[]
 for i,k in sorted(bad):
  rem=list(cnt);rem[V.index(i)]-=1;rem[V.index(k)]-=1
  factor=max(2,math.ceil(F(2*D-k,i)))+max(2,math.ceil(F(2*D-i,k)))-1
  z=factor*mix(tuple(rem),blocks);P.append((i,k,factor,str(z)))
 v=min([no,*[F(q[-1]) for q in P]]);out.append(dict(D=D,sp=sp,blocks=blocks,checked_cycles=ct,bad_pairs=P,no_bad_pair=str(no),reference=ref,ratio=float(v/ref),passed=v>ref));print(out[-1],flush=True)
(p/'highpair_general_results.json').write_text(json.dumps(out,indent=2))

```

### `highpair_conditional.py` SHA-256 `8f791c4ba856b379c5579b0f439d2a4e7efb9b7e8bd9320894fce337429ee641`

```python
import math,itertools,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-residual');A=json.loads((p/'path_conditional_results.json').read_text());M={(x['D'],tuple(x['sp'])):x for x in json.loads((p/'path_conditional_marked_results.json').read_text())};out=[]
for r in A:
 D,sp=r['D'],r['sp'];key=(D,tuple(sp))
 if key not in M or M[key].get('passed'):continue
 h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));cnt=tuple(h.count(v) for v in V);strong=set(r['strong']);O=h.count(1);d=D-7;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 def sl(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 def c(i,k):return F(D,math.gcd(D,i)) if k is None else sl(i,k)+F(D,1 if i in strong else i)
 bad=set();long=[];ct=0
 for n in range(1,len(sp)+1):
  for q in set(itertools.permutations(sp,n)):
   for bits in itertools.product((0,1),repeat=n):
    seq=tuple(v for k,b in zip(q,bits) for v in ((k,1) if b else (k,)));o=sum(bits)
    if len(seq)<2 or o>O:continue
    z=math.prod(sl(i,k) for i,k in zip(seq,seq[1:]+seq[:1]));ct+=1
    if len(seq)%2 and 0<o<O:z*=D-1
    elif len(seq)%2:continue
    if z<1:
     if len(seq)==2:bad.add(tuple(sorted(seq)))
     else:long.append((seq,str(z)))
 if long:out.append(dict(D=D,sp=sp,long_cycle=long[0],bad_pairs=sorted(bad)));continue
 if any(all(h.count(v)>=list(a+b).count(v) for v in a+b) for a,b in itertools.combinations_with_replacement(sorted(bad),2)):out.append(dict(D=D,sp=sp,disjoint_bad_pairs=sorted(bad)));continue
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 @functools.lru_cache(None)
 def dp(rem,last,b):
  if not any(rem):return c(last,None) if last is not None else F(1)
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z.append(dp(q,v,b)*(c(last,v) if last is not None else 1))
   if last is not None and b>1:z.append(c(last,None)*dp(q,v,b-1))
  return min(z)
 weak=[k for k in sp if k not in strong];cycopts={}
 for n in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,n)):
   if n==2 and tuple(sorted(cyc)) in bad:continue
   use=tuple(cyc.count(v) for v in V);z=math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);cycopts[use]=min(cycopts.get(use,z),z)
 @functools.lru_cache(None)
 def mix(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[dp(rem,None,b)]
  for use,z in cycopts.items():
   if all(x>=y for x,y in zip(rem,use)):
    q=tuple(x-y for x,y in zip(rem,use));v=mix(q,b-1)
    if v is not None:vals.append(z*v)
  return min(vals)
 no=mix(cnt,blocks);P=[]
 for i,k in sorted(bad):
  rem=list(cnt);rem[V.index(i)]-=1;rem[V.index(k)]-=1
  factor=max(2,math.ceil(F(2*D-k,i)))+max(2,math.ceil(F(2*D-i,k)))-1
  z=factor*mix(tuple(rem),blocks);P.append((i,k,factor,str(z)))
 v=min([no,*[F(q[-1]) for q in P]]);out.append(dict(D=D,sp=sp,blocks=blocks,checked_cycles=ct,bad_pairs=P,no_bad_pair=str(no),reference=ref,ratio=float(v/ref),passed=v>ref));print(out[-1],flush=True)
(p/'highpair_conditional_results.json').write_text(json.dumps(out,indent=2))

```

### `highpair_replay.py` SHA-256 `5226f5d27be76705a0f9589a7828496923d07307692ba67c3f35dbeb91d83e5d`

```python
import math,itertools,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-residual');A=json.loads((p/'highpair_general_results.json').read_text());base={(x['D'],tuple(x['sp'])):x for x in json.loads((p/'path_base_results.json').read_text())};out=[]
for r in A:
 if not r.get('passed'):continue
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));cnt=tuple(h.count(i) for i in V);n=len(V);strong=set(base[D,tuple(sp)]['strong']);blocks=r['blocks'];bad={tuple(sorted((i,k))) for i,k,_,__ in r['bad_pairs']}
 def sl(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 C={(i,k):sl(V[i],V[k])+F(D,1 if V[i] in strong else V[i]) for i in range(n) for k in range(n) if i!=k or cnt[i]>1};L=[F(D,math.gcd(D,v)) for v in V]
 def sub(q,i):return q[:i]+(q[i]-1,)+q[i+1:]
 @functools.lru_cache(None)
 def chain(q,last):
  if sum(q)==1:return F(1)
  z=sub(q,last);return min(chain(z,i)*C[i,last] for i in range(n) if z[i])
 @functools.lru_cache(None)
 def one(q):return min(chain(q,i)*L[i] for i in range(n) if q[i]) if any(q) else F(1)
 @functools.lru_cache(None)
 def split(q,b):
  if b==1 or not any(q):return one(q)
  return min(one(t)*split(tuple(x-y for x,y in zip(q,t)),b-1) for t in itertools.product(*(range(v+1) for v in q)))
 # Exact independent count-cycle DP, every even length/ordinary multiplicity.
 ct=0;minsl=None;seen_bad=set()
 for first in range(n):
  @functools.lru_cache(None)
  def cyc(q,last):
   if sum(q)==1:return F(1) if q[first] and last==first else None
   z=sub(q,last);a=[v*sl(V[i],V[last]) for i in range(n) if z[i] and (v:=cyc(z,i)) is not None];return min(a) if a else None
  for q in itertools.product(*(range(x+1) for x in cnt)):
   if not q[first] or sum(q)<2 or sum(q)%2:continue
   for last in range(n):
    if not q[last]:continue
    v=cyc(q,last)
    if v is None:continue
    v*=sl(V[last],V[first]);ct+=1
    if v<1:assert sum(q)==2 and tuple(sorted((V[first],V[last]))) in bad;seen_bad.add(tuple(sorted((V[first],V[last]))))
    else:minsl=v if minsl is None else min(minsl,v)
 assert seen_bad==bad
 weak=[V.index(v) for v in sp if v not in strong];opts={}
 for m in range(2,len(weak)+1):
  for q in set(itertools.permutations(weak,m)):
   if m==2 and tuple(sorted(V[i] for i in q)) in bad:continue
   use=tuple(q.count(i) for i in range(n));v=math.prod(C[i,k] for i,k in zip(q,q[1:]+q[:1]))+(-1)**(m-1);opts[use]=min(opts.get(use,v),v)
 @functools.lru_cache(None)
 def mix(q,b):
  if not any(q):return F(1)
  if b==0:return None
  z=[split(q,b)]
  for use,v in opts.items():
   if all(x>=y for x,y in zip(q,use)):
    t=mix(tuple(x-y for x,y in zip(q,use)),b-1)
    if t is not None:z.append(v*t)
  return min(z)
 no=mix(cnt,blocks);assert no==F(r['no_bad_pair']);B=[]
 for i,k,f,v in r['bad_pairs']:
  q=sub(sub(cnt,V.index(i)),V.index(k));x=f*mix(q,blocks);assert x==F(v);B.append(str(x))
 assert min(no,*map(F,B))>r['reference'];out.append(dict(D=D,sp=sp,no_bad=str(no),bad_bounds=B,even_cycle_endpoint_states=ct,min_nonbad_slope=str(minsl)))
print(json.dumps(out,indent=2))

```

### `highpair_conditional_replay.py` SHA-256 `32faf23ffbfa47f3af60f63ebf193824f7f0680faa07bb72dcc8d27126608546`

```python
import math,itertools,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-residual');A=json.loads((p/'highpair_conditional_results.json').read_text());base={(x['D'],tuple(x['sp'])):x for x in json.loads((p/'path_conditional_results.json').read_text())};out=[]
for r in A:
 if not r.get('passed'):continue
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));cnt=tuple(h.count(i) for i in V);n=len(V);strong=set(base[D,tuple(sp)]['strong']);blocks=r['blocks'];bad={tuple(sorted((i,k))) for i,k,_,__ in r['bad_pairs']}
 def sl(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 C={(i,k):sl(V[i],V[k])+F(D,1 if V[i] in strong else V[i]) for i in range(n) for k in range(n) if i!=k or cnt[i]>1};L=[F(D,math.gcd(D,v)) for v in V]
 def sub(q,i):return q[:i]+(q[i]-1,)+q[i+1:]
 @functools.lru_cache(None)
 def chain(q,last):
  if sum(q)==1:return F(1)
  z=sub(q,last);return min(chain(z,i)*C[i,last] for i in range(n) if z[i])
 @functools.lru_cache(None)
 def one(q):return min(chain(q,i)*L[i] for i in range(n) if q[i]) if any(q) else F(1)
 @functools.lru_cache(None)
 def split(q,b):
  if b==1 or not any(q):return one(q)
  return min(one(t)*split(tuple(x-y for x,y in zip(q,t)),b-1) for t in itertools.product(*(range(v+1) for v in q)))
 # Exact independent count-cycle DP, every even length/ordinary multiplicity.
 ct=0;minsl=None;seen_bad=set()
 for first in range(n):
  @functools.lru_cache(None)
  def cyc(q,last):
   if sum(q)==1:return F(1) if q[first] and last==first else None
   z=sub(q,last);a=[v*sl(V[i],V[last]) for i in range(n) if z[i] and (v:=cyc(z,i)) is not None];return min(a) if a else None
  for q in itertools.product(*(range(x+1) for x in cnt)):
   if not q[first] or sum(q)<2 or sum(q)%2:continue
   for last in range(n):
    if not q[last]:continue
    v=cyc(q,last)
    if v is None:continue
    v*=sl(V[last],V[first]);ct+=1
    if v<1:assert sum(q)==2 and tuple(sorted((V[first],V[last]))) in bad;seen_bad.add(tuple(sorted((V[first],V[last]))))
    else:minsl=v if minsl is None else min(minsl,v)
 assert seen_bad==bad
 weak=[V.index(v) for v in sp if v not in strong];opts={}
 for m in range(2,len(weak)+1):
  for q in set(itertools.permutations(weak,m)):
   if m==2 and tuple(sorted(V[i] for i in q)) in bad:continue
   use=tuple(q.count(i) for i in range(n));v=math.prod(C[i,k] for i,k in zip(q,q[1:]+q[:1]))+(-1)**(m-1);opts[use]=min(opts.get(use,v),v)
 @functools.lru_cache(None)
 def mix(q,b):
  if not any(q):return F(1)
  if b==0:return None
  z=[split(q,b)]
  for use,v in opts.items():
   if all(x>=y for x,y in zip(q,use)):
    t=mix(tuple(x-y for x,y in zip(q,use)),b-1)
    if t is not None:z.append(v*t)
  return min(z)
 no=mix(cnt,blocks);assert no==F(r['no_bad_pair']);B=[]
 for i,k,f,v in r['bad_pairs']:
  q=sub(sub(cnt,V.index(i)),V.index(k));x=f*mix(q,blocks);assert x==F(v);B.append(str(x))
 assert min(no,*map(F,B))>r['reference'];out.append(dict(D=D,sp=sp,no_bad=str(no),bad_bounds=B,even_cycle_endpoint_states=ct,min_nonbad_slope=str(minsl)))
print(json.dumps(out,indent=2))

```

### `graph_gate_full.py` SHA-256 `c872ec6f5c1f7077dcfddcbc1a1923c89fd62101e53d3cade5f8de090e9abde0`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def atom_check(D,A,h):
 n=len(h);m=[[F(A[i][j]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
 for i in range(n):
  k=next(j for j in range(i,n) if m[j][i]);m[i],m[k]=m[k],m[i];z=m[i][i];m[i]=[v/z for v in m[i]]
  for j in range(n):
   if i!=j:
    z=m[j][i];m[j]=[a-z*b for a,b in zip(m[j],m[i])]
 inv=[row[n:] for row in m];dual=[sum(inv[i][j] for i in range(n)) for j in range(n)]
 for k in range(n):
  x=[row[k] for row in A];lo=[];hi=[]
  for i in range(n):
   lo.append(math.ceil(sum(min(0,inv[i][j]*x[j]*D) for j in range(n))));hi.append(math.floor(sum(max(0,inv[i][j]*x[j]*D) for j in range(n))))
  for j in range(D):
   ranges=[range(lo[i]+((-j*h[i]-lo[i])%D),hi[i]+1,D) for i in range(n)]
   for lam in itertools.product(*ranges):
    if not any(lam) or lam==tuple(D if i==k else 0 for i in range(n)):continue
    if all(0<=sum(A[i][v]*lam[v] for v in range(n))<=D*x[i] for i in range(n)):return False,k,j,lam,list(map(str,dual))
 return True,None,None,None,list(map(str,dual))

def run(D,sp):
 d=D-7;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-5;seen=set()
 allh=sp+[1]*(N-len(sp));strong={1}
 for H in set(sp):
  if math.gcd(H,D)!=1:continue
  oth=allh[:];oth.remove(H);G={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in G.items()):strong.add(H)
 def sr(h,ks):return tuple((-k*pow(h,-1,D))%D for k in ks) if h in strong else None
 def tighten(ranges,h,ks,B):
  G=sr(h,ks)
  if G is None:return ranges
  if B<D:return None
  return [range(1,min(r.stop,(B-D-sum(v for j,v in enumerate(G) if j!=i))//G[i]+1)) for i,r in enumerate(ranges)]
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[]
  for B in range(1,limit+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   ranges=tighten(ranges,h,ks,B)
   if ranges is None:continue
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if h in strong and B<D+sum(w*v for w,v in zip(W,sr(h,ks))):continue
    if B*h<D+sum(w*(D-k) for w,k in zip(W,ks)) or (B*h+sum(w*k for w,k in zip(W,ks)))%D:continue
    x=(B*(D-h)+sum(w*(D-k) for w,k in zip(W,ks)))//D
    mask=sum(1<<(j-2) for j in range(2,D) if B*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>D*x)
    out.append((B,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  for B in range(1,10000):
   # find existence without repeated option lists
   cap=B*h-D;ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   ranges=tighten(ranges,h,ks,B)
   if ranges is None:continue
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if h in strong and B<D+sum(w*v for w,v in zip(W,sr(h,ks))):continue
    if B*h>=D+sum(w*(D-k) for w,k in zip(W,ks)) and (B*h+sum(w*k for w,k in zip(W,ks)))%D==0:return B
  raise AssertionError
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==10 and sp==[3,4,5,7] else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   # Necessary continuous row-mask upper bounds; congruences and integer weights only further restrict.
   def row_upper(i,j):
    dh=(-j*h[i])%D-(D-h[i]);ds=[(-j*k)%D-(D-k) for k in ks[i]]
    def bound(co,intercept,slope):
     ratio=max([F(0),*(F(v,w) for v,w in zip(ds,co))]);base=sum(ds)-ratio*(intercept+sum(co));a=dh+ratio*slope
     return max(a*mins[i]+base,a*limits[i]+base)
    z=bound([D-k for k in ks[i]],D,h[i]);G=sr(h[i],ks[i]);return min(z,bound(G,D,1)) if G is not None else z
   if any(all(row_upper(i,j)<D for i in range(N)) for j in range(2,D)):
    S['continuous_gate_rejected']+=1;continue
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # Compress row alternatives for necessary positive-class feasibility; retain minimum diagonal
   # at fixed class mask and cycle weight. If a below-cap positive candidate occurs, rerun full rows.
   fullO=O;small=[]
   for i,oo in enumerate(O):
    best={}
    for q,W,m in oo:
     k=(m,W[cycidx[i]] if i in allc else 0)
     if k not in best or q<best[k][0]:best[k]=(q,W,m)
    small.append(list(best.values()))
   O=small
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:];full_mode=False
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     if not full_mode:S['positive_gate_matrices']+=1;return
     S['full_positive_matrices']+=1
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:
      atom,k,j2,lam2,dual=atom_check(D,A,h)
      if atom:found.append((p,h,A,x,int(z),dual));S['primitive_atoms']+=1
      else:S['nonatom']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   # The compressed row lists can only certify absence of a positive gate, not signed primitive survival.
   # Track any such candidate, then fully replay the exact row lists for that shape.
   before=S['positive_gate_matrices'];rec(0,0)
   if S['positive_gate_matrices']!=before:
    S['full_replay_shapes']+=1;full_mode=True;O=fullO;order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
    for j0 in range(N-1,-1,-1):
     m0=0
     for _,__,v in O[order[j0]]:m0|=v
     remaining[j0]=remaining[j0+1]|m0
    B=mins[:];partial=[None]*N;rec(0,0)
   S['shape_rows_processed']+=1
   if found and S['primitive_atoms']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((11, [2, 2, 6, 10]), (11, [2, 3, 3, 5, 8]), (11, [3, 5, 6, 6]), (11, [3, 6, 10]), (11, [5, 6, 8]), (10, [2, 2, 6, 9]), (10, [2, 3, 7, 7]), (10, [2, 7, 9]), (10, [3, 4, 5, 7]), (10, [3, 6, 9]), (10, [3, 7, 8]), (11, [2, 2, 5, 6, 6]), (11, [2, 2, 7, 9]), (11, [2, 3, 4, 5, 7]), (11, [2, 3, 7, 8]), (11, [2, 7, 10])):
  out.append(run(D,sp));open('math-radio-seven-slack-residual/graph_gate_full_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `graph_replay_gate_full.py` SHA-256 `15a711c20c2110479699c91c0ddb713ee487eed27b4c17c294364bce707bec33`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def atom_check(D,A,h):
 n=len(h);m=[[F(A[i][j]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
 for i in range(n):
  k=next(j for j in range(i,n) if m[j][i]);m[i],m[k]=m[k],m[i];z=m[i][i];m[i]=[v/z for v in m[i]]
  for j in range(n):
   if i!=j:
    z=m[j][i];m[j]=[a-z*b for a,b in zip(m[j],m[i])]
 inv=[row[n:] for row in m];dual=[sum(inv[i][j] for i in range(n)) for j in range(n)]
 for k in range(n):
  x=[row[k] for row in A];lo=[];hi=[]
  for i in range(n):
   lo.append(math.ceil(sum(min(0,inv[i][j]*x[j]*D) for j in range(n))));hi.append(math.floor(sum(max(0,inv[i][j]*x[j]*D) for j in range(n))))
  for j in range(D):
   ranges=[range(lo[i]+((-j*h[i]-lo[i])%D),hi[i]+1,D) for i in range(n)]
   for lam in itertools.product(*ranges):
    if not any(lam) or lam==tuple(D if i==k else 0 for i in range(n)):continue
    if all(0<=sum(A[i][v]*lam[v] for v in range(n))<=D*x[i] for i in range(n)):return False,k,j,lam,list(map(str,dual))
 return True,None,None,None,list(map(str,dual))

def run(D,sp):
 d=D-7;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-5;seen=set()
 allh=sp+[1]*(N-len(sp));strong={1}
 for H in set(sp):
  if math.gcd(H,D)!=1:continue
  oth=allh[:];oth.remove(H);G={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in G.items()):strong.add(H)
 def sr(h,ks):return tuple((-k*pow(h,-1,D))%D for k in ks) if h in strong else None
 def tighten(ranges,h,ks,B):
  G=sr(h,ks)
  if G is None:return ranges
  if B<D:return None
  return [range(1,min(r.stop,(B-D-sum(v for j,v in enumerate(G) if j!=i))//G[i]+1)) for i,r in enumerate(ranges)]
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[];cap=limit*h-D
  ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
  ranges=tighten(ranges,h,ks,limit)
  if ranges is None:return out
  if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,limit))
  for W in itertools.product(*ranges):
   lo=(D+sum(w*(D-k) for w,k in zip(W,ks))+h-1)//h
   if h in strong:lo=max(lo,D+sum(w*v for w,v in zip(W,sr(h,ks))))
   if ci>=0:lo=max(lo,W[ci]+1)
   g=math.gcd(h,D);v=-sum(w*k for w,k in zip(W,ks))
   if v%g:continue
   period=D//g;r=(v//g*pow(h//g,-1,period))%period;B=lo+(r-lo)%period
   for q in range(B,limit+1,period):
    X=q*(D-h)+sum(w*(D-k) for w,k in zip(W,ks));mask=sum(1<<(j-2) for j in range(2,D) if q*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>X)
    out.append((q,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  # weights all D, diagonal divisible by D, and >D when needed gives a finite feasible cap
  cap=1
  while not opts(h,ks,cap,ci):cap*=2
  return min(q for q,W,m in opts(h,ks,cap,ci))
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==10 and sp==[3,4,5,7] else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   # Necessary continuous row-mask upper bounds; congruences and integer weights only further restrict.
   def row_upper(i,j):
    dh=(-j*h[i])%D-(D-h[i]);ds=[(-j*k)%D-(D-k) for k in ks[i]]
    def bound(co,intercept,slope):
     ratio=max([F(0),*(F(v,w) for v,w in zip(ds,co))]);base=sum(ds)-ratio*(intercept+sum(co));a=dh+ratio*slope
     return max(a*mins[i]+base,a*limits[i]+base)
    z=bound([D-k for k in ks[i]],D,h[i]);G=sr(h[i],ks[i]);return min(z,bound(G,D,1)) if G is not None else z
   if any(all(row_upper(i,j)<D for i in range(N)) for j in range(2,D)):
    S['continuous_gate_rejected']+=1;continue
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # Compress row alternatives for necessary positive-class feasibility; retain minimum diagonal
   # at fixed class mask and cycle weight. If a below-cap positive candidate occurs, rerun full rows.
   fullO=O;small=[]
   for i,oo in enumerate(O):
    best={}
    for q,W,m in oo:
     k=(m,W[cycidx[i]] if i in allc else 0)
     if k not in best or q<best[k][0]:best[k]=(q,W,m)
    small.append(list(best.values()))
   O=small
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:];full_mode=False
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     if not full_mode:S['positive_gate_matrices']+=1;return
     S['full_positive_matrices']+=1
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:
      atom,k,j2,lam2,dual=atom_check(D,A,h)
      if atom:found.append((p,h,A,x,int(z),dual));S['primitive_atoms']+=1
      else:S['nonatom']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   # The compressed row lists can only certify absence of a positive gate, not signed primitive survival.
   # Track any such candidate, then fully replay the exact row lists for that shape.
   before=S['positive_gate_matrices'];rec(0,0)
   if S['positive_gate_matrices']!=before:
    S['full_replay_shapes']+=1;full_mode=True;O=fullO;order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
    for j0 in range(N-1,-1,-1):
     m0=0
     for _,__,v in O[order[j0]]:m0|=v
     remaining[j0]=remaining[j0+1]|m0
    B=mins[:];partial=[None]*N;rec(0,0)
   S['shape_rows_processed']+=1
   if found and S['primitive_atoms']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((11, [2, 2, 6, 10]), (11, [2, 3, 3, 5, 8]), (11, [3, 5, 6, 6]), (11, [3, 6, 10]), (11, [5, 6, 8]), (10, [2, 2, 6, 9]), (10, [2, 3, 7, 7]), (10, [2, 7, 9]), (10, [3, 4, 5, 7]), (10, [3, 6, 9]), (10, [3, 7, 8]), (11, [2, 2, 5, 6, 6]), (11, [2, 2, 7, 9]), (11, [2, 3, 4, 5, 7]), (11, [2, 3, 7, 8]), (11, [2, 7, 10])):
  out.append(run(D,sp));open('math-radio-seven-slack-residual/graph_replay_gate_full_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `graph_gate_witness.py` SHA-256 `ed448afe76dc96819db30687a25947c247e2be0c6a2e1e2020aa213639fdead5`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def atom_check(D,A,h):
 n=len(h);m=[[F(A[i][j]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
 for i in range(n):
  k=next(j for j in range(i,n) if m[j][i]);m[i],m[k]=m[k],m[i];z=m[i][i];m[i]=[v/z for v in m[i]]
  for j in range(n):
   if i!=j:
    z=m[j][i];m[j]=[a-z*b for a,b in zip(m[j],m[i])]
 inv=[row[n:] for row in m];dual=[sum(inv[i][j] for i in range(n)) for j in range(n)]
 for k in range(n):
  x=[row[k] for row in A];lo=[];hi=[]
  for i in range(n):
   lo.append(math.ceil(sum(min(0,inv[i][j]*x[j]*D) for j in range(n))));hi.append(math.floor(sum(max(0,inv[i][j]*x[j]*D) for j in range(n))))
  for j in range(D):
   ranges=[range(lo[i]+((-j*h[i]-lo[i])%D),hi[i]+1,D) for i in range(n)]
   for lam in itertools.product(*ranges):
    if not any(lam) or lam==tuple(D if i==k else 0 for i in range(n)):continue
    if all(0<=sum(A[i][v]*lam[v] for v in range(n))<=D*x[i] for i in range(n)):return False,k,j,lam,list(map(str,dual))
 return True,None,None,None,list(map(str,dual))

def run(D,sp):
 d=D-7;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];rejected=[];target=(1<<(D-2))-1;N=D-5;seen=set()
 allh=sp+[1]*(N-len(sp));strong={1}
 for H in set(sp):
  if math.gcd(H,D)!=1:continue
  oth=allh[:];oth.remove(H);G={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in G.items()):strong.add(H)
 def sr(h,ks):return tuple((-k*pow(h,-1,D))%D for k in ks) if h in strong else None
 def tighten(ranges,h,ks,B):
  G=sr(h,ks)
  if G is None:return ranges
  if B<D:return None
  return [range(1,min(r.stop,(B-D-sum(v for j,v in enumerate(G) if j!=i))//G[i]+1)) for i,r in enumerate(ranges)]
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[]
  for B in range(1,limit+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   ranges=tighten(ranges,h,ks,B)
   if ranges is None:continue
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if h in strong and B<D+sum(w*v for w,v in zip(W,sr(h,ks))):continue
    if B*h<D+sum(w*(D-k) for w,k in zip(W,ks)) or (B*h+sum(w*k for w,k in zip(W,ks)))%D:continue
    x=(B*(D-h)+sum(w*(D-k) for w,k in zip(W,ks)))//D
    mask=sum(1<<(j-2) for j in range(2,D) if B*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>D*x)
    out.append((B,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  for B in range(1,10000):
   # find existence without repeated option lists
   cap=B*h-D;ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   ranges=tighten(ranges,h,ks,B)
   if ranges is None:continue
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if h in strong and B<D+sum(w*v for w,v in zip(W,sr(h,ks))):continue
    if B*h>=D+sum(w*(D-k) for w,k in zip(W,ks)) and (B*h+sum(w*k for w,k in zip(W,ks)))%D==0:return B
  raise AssertionError
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==10 and sp==[3,4,5,7] else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   # Necessary continuous row-mask upper bounds; congruences and integer weights only further restrict.
   def row_upper(i,j):
    dh=(-j*h[i])%D-(D-h[i]);ds=[(-j*k)%D-(D-k) for k in ks[i]]
    def bound(co,intercept,slope):
     ratio=max([F(0),*(F(v,w) for v,w in zip(ds,co))]);base=sum(ds)-ratio*(intercept+sum(co));a=dh+ratio*slope
     return max(a*mins[i]+base,a*limits[i]+base)
    z=bound([D-k for k in ks[i]],D,h[i]);G=sr(h[i],ks[i]);return min(z,bound(G,D,1)) if G is not None else z
   if any(all(row_upper(i,j)<D for i in range(N)) for j in range(2,D)):
    S['continuous_gate_rejected']+=1;continue
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # Compress row alternatives for necessary positive-class feasibility; retain minimum diagonal
   # at fixed class mask and cycle weight. If a below-cap positive candidate occurs, rerun full rows.
   fullO=O;small=[]
   for i,oo in enumerate(O):
    best={}
    for q,W,m in oo:
     k=(m,W[cycidx[i]] if i in allc else 0)
     if k not in best or q<best[k][0]:best[k]=(q,W,m)
    small.append(list(best.values()))
   O=small
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:];full_mode=False
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     if not full_mode:S['positive_gate_matrices']+=1;return
     S['full_positive_matrices']+=1
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:
      atom,k,j2,lam2,dual=atom_check(D,A,h)
      if atom:found.append((p,h,A,x,int(z),dual));S['primitive_atoms']+=1
      else:S['nonatom']+=1
     else:
      S['witness_class_'+str(j)]+=1;y=[sum(A[i][k]*lam[k] for k in range(N))//D for i in range(N)];assert all(sum(A[i][k]*lam[k] for k in range(N))==D*y[i] and 0<=y[i]<=x[i] for i in range(N)) and y!=x and any(y);rejected.append(dict(p=p,h=h,A=A,x=x,det=int(z),class_j=j,lam=lam,y=y))
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   # The compressed row lists can only certify absence of a positive gate, not signed primitive survival.
   # Track any such candidate, then fully replay the exact row lists for that shape.
   before=S['positive_gate_matrices'];rec(0,0)
   if S['positive_gate_matrices']!=before:
    S['full_replay_shapes']+=1;full_mode=True;O=fullO;order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
    for j0 in range(N-1,-1,-1):
     m0=0
     for _,__,v in O[order[j0]]:m0|=v
     remaining[j0]=remaining[j0+1]|m0
    B=mins[:];partial=[None]*N;rec(0,0)
   S['shape_rows_processed']+=1
   if found and S['primitive_atoms']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found,'rejected':rejected}
if __name__=='__main__':
 out=[]
 for D,sp in ((10,[2,2,6,9]),(11,[2,3,4,5,7])):
  out.append(run(D,sp));open('math-radio-seven-slack-residual/graph_gate_witness_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `graph_replay_gate_witness.py` SHA-256 `c1025b734a20edf4d9efcf1de54a24f3b9e18d64e88ba22823a7bf0732f3bb79`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def atom_check(D,A,h):
 n=len(h);m=[[F(A[i][j]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
 for i in range(n):
  k=next(j for j in range(i,n) if m[j][i]);m[i],m[k]=m[k],m[i];z=m[i][i];m[i]=[v/z for v in m[i]]
  for j in range(n):
   if i!=j:
    z=m[j][i];m[j]=[a-z*b for a,b in zip(m[j],m[i])]
 inv=[row[n:] for row in m];dual=[sum(inv[i][j] for i in range(n)) for j in range(n)]
 for k in range(n):
  x=[row[k] for row in A];lo=[];hi=[]
  for i in range(n):
   lo.append(math.ceil(sum(min(0,inv[i][j]*x[j]*D) for j in range(n))));hi.append(math.floor(sum(max(0,inv[i][j]*x[j]*D) for j in range(n))))
  for j in range(D):
   ranges=[range(lo[i]+((-j*h[i]-lo[i])%D),hi[i]+1,D) for i in range(n)]
   for lam in itertools.product(*ranges):
    if not any(lam) or lam==tuple(D if i==k else 0 for i in range(n)):continue
    if all(0<=sum(A[i][v]*lam[v] for v in range(n))<=D*x[i] for i in range(n)):return False,k,j,lam,list(map(str,dual))
 return True,None,None,None,list(map(str,dual))

def run(D,sp):
 d=D-7;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];rejected=[];target=(1<<(D-2))-1;N=D-5;seen=set()
 allh=sp+[1]*(N-len(sp));strong={1}
 for H in set(sp):
  if math.gcd(H,D)!=1:continue
  oth=allh[:];oth.remove(H);G={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in G.items()):strong.add(H)
 def sr(h,ks):return tuple((-k*pow(h,-1,D))%D for k in ks) if h in strong else None
 def tighten(ranges,h,ks,B):
  G=sr(h,ks)
  if G is None:return ranges
  if B<D:return None
  return [range(1,min(r.stop,(B-D-sum(v for j,v in enumerate(G) if j!=i))//G[i]+1)) for i,r in enumerate(ranges)]
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[];cap=limit*h-D
  ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
  ranges=tighten(ranges,h,ks,limit)
  if ranges is None:return out
  if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,limit))
  for W in itertools.product(*ranges):
   lo=(D+sum(w*(D-k) for w,k in zip(W,ks))+h-1)//h
   if h in strong:lo=max(lo,D+sum(w*v for w,v in zip(W,sr(h,ks))))
   if ci>=0:lo=max(lo,W[ci]+1)
   g=math.gcd(h,D);v=-sum(w*k for w,k in zip(W,ks))
   if v%g:continue
   period=D//g;r=(v//g*pow(h//g,-1,period))%period;B=lo+(r-lo)%period
   for q in range(B,limit+1,period):
    X=q*(D-h)+sum(w*(D-k) for w,k in zip(W,ks));mask=sum(1<<(j-2) for j in range(2,D) if q*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>X)
    out.append((q,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  # weights all D, diagonal divisible by D, and >D when needed gives a finite feasible cap
  cap=1
  while not opts(h,ks,cap,ci):cap*=2
  return min(q for q,W,m in opts(h,ks,cap,ci))
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==10 and sp==[3,4,5,7] else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   # Necessary continuous row-mask upper bounds; congruences and integer weights only further restrict.
   def row_upper(i,j):
    dh=(-j*h[i])%D-(D-h[i]);ds=[(-j*k)%D-(D-k) for k in ks[i]]
    def bound(co,intercept,slope):
     ratio=max([F(0),*(F(v,w) for v,w in zip(ds,co))]);base=sum(ds)-ratio*(intercept+sum(co));a=dh+ratio*slope
     return max(a*mins[i]+base,a*limits[i]+base)
    z=bound([D-k for k in ks[i]],D,h[i]);G=sr(h[i],ks[i]);return min(z,bound(G,D,1)) if G is not None else z
   if any(all(row_upper(i,j)<D for i in range(N)) for j in range(2,D)):
    S['continuous_gate_rejected']+=1;continue
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # Compress row alternatives for necessary positive-class feasibility; retain minimum diagonal
   # at fixed class mask and cycle weight. If a below-cap positive candidate occurs, rerun full rows.
   fullO=O;small=[]
   for i,oo in enumerate(O):
    best={}
    for q,W,m in oo:
     k=(m,W[cycidx[i]] if i in allc else 0)
     if k not in best or q<best[k][0]:best[k]=(q,W,m)
    small.append(list(best.values()))
   O=small
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:];full_mode=False
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     if not full_mode:S['positive_gate_matrices']+=1;return
     S['full_positive_matrices']+=1
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:
      atom,k,j2,lam2,dual=atom_check(D,A,h)
      if atom:found.append((p,h,A,x,int(z),dual));S['primitive_atoms']+=1
      else:S['nonatom']+=1
     else:
      S['witness_class_'+str(j)]+=1;y=[sum(A[i][k]*lam[k] for k in range(N))//D for i in range(N)];assert all(sum(A[i][k]*lam[k] for k in range(N))==D*y[i] and 0<=y[i]<=x[i] for i in range(N)) and y!=x and any(y);rejected.append(dict(p=p,h=h,A=A,x=x,det=int(z),class_j=j,lam=lam,y=y))
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   # The compressed row lists can only certify absence of a positive gate, not signed primitive survival.
   # Track any such candidate, then fully replay the exact row lists for that shape.
   before=S['positive_gate_matrices'];rec(0,0)
   if S['positive_gate_matrices']!=before:
    S['full_replay_shapes']+=1;full_mode=True;O=fullO;order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
    for j0 in range(N-1,-1,-1):
     m0=0
     for _,__,v in O[order[j0]]:m0|=v
     remaining[j0]=remaining[j0+1]|m0
    B=mins[:];partial=[None]*N;rec(0,0)
   S['shape_rows_processed']+=1
   if found and S['primitive_atoms']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found,'rejected':rejected}
if __name__=='__main__':
 out=[]
 for D,sp in ((10,[2,2,6,9]),(11,[2,3,4,5,7])):
  out.append(run(D,sp));open('math-radio-seven-slack-residual/graph_replay_gate_witness_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### Generated exact output hashes

- `inventory.json` SHA-256 `b3165d2b228708251992192cdc68a017f0d9851b88f13de76587b1d327b57dd9`
- `hall_results.json` SHA-256 `12d11f1c1f7dc05f5d4a41d9153af18e32aa6d7e9d8f56b085d3c179327fb13c`
- `hall_replay_log.json` SHA-256 `a44617b68c5f4ac9e3357bf37aa9d734c8da62fe471e01f2d45c96443f63b526`
- `pair_support_fm_results.json` SHA-256 `04adc1bf74d6ce3f4a4da0ce1f7652feef867e2413941a10bb387c64b0e4de8f`
- `pair_support_cert_results.json` SHA-256 `4d24fdc7466c75e74de6e30e44b7634601a84ac60dd369c7ecc462f7eb5f0bfd`
- `pair_support_certificate_replay_results.json` SHA-256 `5e77fc62d7c66441606ad105920bcd47987817b90c6788cc79775005a506bbb4`
- `star_support_fm_results.json` SHA-256 `7f85b929a27d302b141ce5db2a0526c5a25df3464abd1695dfd3707208697c7d`
- `star_support_vertex_results.json` SHA-256 `ac6a8e9636a0b364ae1fd9b2df9d457ad88c21eb226885786f2e0b52aa636cc3`
- `path_base_results.json` SHA-256 `6041531c898076762ee52d485002c166c46f5f5921a0d78252aaf56f0eaa06f1`
- `path_marked_results.json` SHA-256 `b4fbfeb6f26aac49d54923e2f315d6f206502cf308441c9c9e34d8e74e4e5b67`
- `path_conditional_results.json` SHA-256 `5ffe8b6f04e96395489fe6d86a3fb091626109d20105ac67d42b67fc68183af6`
- `path_conditional_marked_results.json` SHA-256 `ef3cfbb17ee1a94b7f6edc9252a05813a1aebe96e06d5bf24595c1af36f9046b`
- `path_all_replay_results.json` SHA-256 `22c7db78c158639115ee52b60a448be9f0f5b2a649dc715fe95286140aacdb7a`
- `highpair_general_results.json` SHA-256 `e72663166af90f302856a232a34c8ee71281cea5bda8e2b47e8596cb906e14b4`
- `highpair_conditional_results.json` SHA-256 `532f803c086c6e6f58c6b7370a987c2428d67b7967878aad1a34316077a6837f`
- `highpair_replay_log.json` SHA-256 `e5332591e751787098406393bcc6f722221baf3a1e7c898eac295e686be2cd01`
- `highpair_conditional_replay_log.json` SHA-256 `5e1e0c788565b2ba1fae80d6a9304ba5e6e89941c8c110b239c442e1d4dde8ba`
- `graph_gate_full_results.json` SHA-256 `c2d3989459997bc43e6ce6cd193d872a03a489437bcbecdebc9f50ef6392176d`
- `graph_replay_gate_full_results.json` SHA-256 `c2d3989459997bc43e6ce6cd193d872a03a489437bcbecdebc9f50ef6392176d`
- `graph_gate_witness_results.json` SHA-256 `12bf58f16c5700f60bf5c25de282b531685a481461a43e84344059683f1a7536`
- `graph_replay_gate_witness_results.json` SHA-256 `12bf58f16c5700f60bf5c25de282b531685a481461a43e84344059683f1a7536`

## RIP-13 next question

Does denominator slack eight permit a finite symbolic carry classification through a uniform eight-spill bound, and can the ordinary-run bridge still prove every inherited arithmetic comparison? Required: exact unique large unit threshold, unit/nonunit spill and totient cutoff, independent finite profile scans, and reference polynomial or counterexample. Next executable action: derive D≥55 large-unit condition and test eight-spill bound h≤33, φ(a)≤24, then enumerate finite profiles with independent replay. This is the next falsifiable question, not a claimed result.
