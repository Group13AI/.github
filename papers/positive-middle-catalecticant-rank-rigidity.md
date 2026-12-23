# Positive middle catalecticants and rigidity at the flattening bound

**Group 13 research notes · December 23, 2026 · Independent derivation of an existing result**

[Collection index](README.md). The following argument independently recovers the positive-definite full-middle-space case of Theorem 2.1 in SRFP311T1 Collaboration, [Rigidity at the Catalecticant Rank Bound and Real–Complex Border Rank Separation](https://srfp311t1.com/catalecticant_rigidity), version 1.0 dated December 15, 2026. That source states a stronger positive-semidefinite range-rank result. We make no novelty or peer-review claim. The independent derivation below was obtained before the literature check; the prior theorem is credited explicitly.

**Proposition.** Let T be real symmetric of order 2m with m≥2, and let its middle flattening M be strictly positive definite on H=Sym^m(R^n), of dimension N=binom(n+m−1,m). Ordinary real border rank N, ordinary real rank N, and a positive decomposition into N symmetric powers are equivalent.

Let T_k be ordinary tensors of rank at most N converging to T. Any balanced flattening of T has rank N, so for all sufficiently large k every balanced flattening of T_k has rank exactly N by matrix rank semicontinuity. Normalize the factors of every term to unit vectors, absorbing their lengths into its scalar coefficient; choose a subsequence on which the finitely many unit factors converge.

For every balanced cut, the N left products are linearly independent and span the column space, since the flattening rank is N. The subspaces converge to H: this follows by applying the singular value gap at the Nth singular value to the orthogonal projections, or by the elementary compactness argument that any limit N-dimensional subspace contains the image of the limit matrix, which has dimension N. Consequently every limiting left product lies in H. Every pair of modes can be placed on the same side of some balanced cut since m≥2. Symmetry of a nonzero decomposable product forces the two factors in a swapped pair to be proportional. For each limiting term all factor directions therefore coincide up to sign. Orient the factors along their common limiting unit direction u_i by absorbing signs into coefficients.

Compress any one balanced flattening of T_k to H on both sides. Its matrix M_k converges to M, hence is eventually invertible. Write M_k=L_k diag(c_k) R_k^T with columns the projected left and right products. Both square factors are invertible, so R_k^T M_k^{-1} L_k = diag(1/c_k). The off-diagonal entries vanish exactly. Both columns for term i tend to v_i=u_i^{⊗m}. Passing to the limit yields v_i^T M^{-1} v_j=0 whenever i≠j. Because M is positive definite and v_i nonzero, these N vectors form an inverse-metric orthogonal basis. Diagonal entries tend to positive numbers, so the signed coefficients converge to (v_i^T M^{-1}v_i)^{-1}. The limit tensor is consequently
[
 T=\sum_{i=1}^{N}\frac{u_i^{\otimes 2m}}{v_i^T M^{-1}v_i}.
]
All coefficients positive. Conversely a positive N-power decomposition is an ordinary N-term expression and the flattening rank N is a lower bound even for limits. This proves the equivalence.

The proposition is useful in our radial-tensor research because an obstruction to a positive minimal cubature is also an obstruction to ordinary real border rank attaining the balanced flattening rank. It does not imply that T always has such a minimal formula, nor does it address arbitrary rank above N. The cited prior work treats more than this full-rank case, including quantitative stability; consult it for those extensions.
