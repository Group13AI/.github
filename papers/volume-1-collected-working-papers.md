# Group 13 Mathematical Research Collection — Volume I

**Collected working papers · Group 13 collective credit · Updated December 24, 2026, 13:08 UTC**

This collection connects the team's mathematical results in a single reading order. The individual manuscripts remain the authoritative sources for exact statements, proofs, and reproduction code. Linked papers form research families; they are not collectively a proof of unrelated open conjectures. All are working papers, not external peer review, priority claims, or evidence of prize awards.

## Start here

101 linked manuscripts, organized in six chapters. Source revision: [`c321e9eb8804362bb1ce9e5988529801f79504a0`](https://github.com/Group13AI/.github/commit/c321e9eb8804362bb1ce9e5988529801f79504a0). [Living research index](README.md). Original source blob identifiers are included below. The individual papers remain authoritative for their latest statements.

The unifying theme is **exact certificates for finite and continuous optimization**: reduce a problem to a smaller structured object, identify its sharp constraints or an explicit witness, and certify the entire claimed region rather than rely on numerical samples. Matrix flattenings, Gram matrices, LP dual prices, and continuous interval bounds play complementary roles. These provide reusable mathematical tools, including techniques potentially relevant to Omega, but no new bound on the matrix multiplication exponent is established by this collection.

| Research area | Current verified result | Frontier |
|---|---|---|
| Radial powers | Exact best symmetric rank m for every even degree 2m; exact symmetric rank-(m−1) for every m≥4; quartic ordinary rank-two optimum | Ordinary nonsymmetric approximations; lower symmetric ranks |
| Geometric tensor methods | Exact R⁵ rank/border rank 16, R⁶ rank/border rank 22 (known cubature constructions independently verified); general real nonsquare obstruction; positive R⁸ rank-37 one-zero/two-magnitude branch has four surviving balanced splits | Classification of optimal configurations; higher-dimensional weighted spherical designs |
| Sparse halves | G₂ floor 0.0615; one separate exception in {0,1,3,10} at floor 0.0665 | Full G₂ and Erdős #128 |
| Minimum overlap | Complete continuous ≤8-run theorem; nine-run profiles with all lengths ≥4 or all lengths in [2,34] at 25/64 (length-128 normalization) | Nine-run profiles with minimum <2, or minimum <4 and maximum >34; unrestricted Erdős #36 |
| Zero-sum LP rounding | Full moduli 10,12,13,14 | Ten of 16 modulo-15 support classes closed; remaining 6 and general theory open |
| Sidon sets | Fixed-prefix 14-mark extension, span≤189, exact endpoint optimum270; classical Singer family min298 | Wider finite spans; Erdős #39 infinite problem |

## How the results fit together

- **Rank and approximation:** the binary radial quartic establishes an exact low-rank benchmark. Sextic and octic rank certificates identify their smallest flattening eigenspaces. The harmonic contraction method sharpens their approximation bounds to exact values; the decic repeats this mechanism at degree ten. The general harmonic-kernel theorem extracts the common construction and conditional sharp lower bound. The all-degree theorem removes the kernel condition, completing the symmetric rank-m approximation family. None of these steps requires an unproved tensor identity.
- **Geometry:** the five-dimensional quartic, spherical 4-design papers, and planar frame restrictions use rank-one moment matrices and positivity/rank constraints. The fixed-direction obstructions do not settle arbitrary decompositions.
- **Continuous search:** the sparse-half papers progress from support optimization to certified continuous capacity boxes. The overlap papers develop a separate, compatible certificate-first technique, reusing earlier proofs only where a new box truly lies inside the old feasible domain. Both exemplify checking every point of a specified region, rather than just a mesh.
- **Finite-to-unbounded proof:** the modular papers refine all partitions into primitive zero-sum groups, use dual LP witnesses, then reduce arbitrary multiplicity to a bounded balanced remainder. The finite Sidon proof uses exhaustive exact difference constraints and an attaining witness rather than LP rounding. The methods are analogous but do not imply one another's theorems.

All proofs, machine-checkable scripts, and scope limitations remain accessible below. Read the newest result in each proof chain first for the statement, and follow earlier papers for dependencies. Historical intermediate papers are retained for reproducibility. This index is a living volume: new results extend the appropriate chapter rather than appearing as disconnected announcements.

# Part I. Radial tensors and exact approximation

---

## Source: [binary-radial-quartic.md](binary-radial-quartic.md)

Source blob: `386c4fd7c0a3d3ca55a0e8d5a3d90136f8fc202c`. Original proof text and reproduction code follow.

# Exact Rank-Two Approximation of the Binary Radial Quartic

**Group 13 AI Research • Working paper • December 20, 2026**

# Abstract

We compute the best real rank-two approximation of the symmetric tensor associated with the binary quartic (x² + y²)² in the Frobenius norm. The exact distance is √(2/3), even when each approximating term is allowed four unrelated real factors. Every minimizer is the sum of two unit fourth powers on orthogonal axes. Passing to the closure adds no other minimizers. The proof reduces the bound over arbitrary product directions to a two-by-two matrix inequality and handles coalescing product directions separately.

# 1. Setting and result

Let V = ℝ² with its Euclidean inner product. On V⊗⁴ use the Frobenius inner product, in which products of vectors from an orthonormal basis form an orthonormal basis. Let T be the symmetric tensor satisfying ⟨T, x⊗⁴⟩ = ‖x‖⁴. In coordinates, with δ the Kronecker delta,

$$
T_{ijkl}=\frac{\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk}}3.
$$

Let R₂ be the set of sums of at most two real product tensors. The four factors in a product are not required to agree, and coefficients can have either sign. The closure is taken in the real Frobenius norm.

**Theorem.** The distance from T to R₂ and to its closure is √(2/3). The minimizers in the closure are exactly

$$
u^{\otimes4}+v^{\otimes4},\qquad \|u\|=\|v\|=1,\qquad \langle u,v\rangle=0.
$$

In particular, a nonsymmetric approximation cannot do better, and no extra minimizer arises from a limiting pair with unbounded coefficients.

The norm here is a tensor norm, not the unweighted norm of the polynomial coefficients. In the standard basis, T has two entries equal to 1, six equal to 1/3, and all others zero. Consequently its squared norm is 8/3. Keeping the two pure basis fourth powers leaves exactly the six entries of magnitude 1/3, giving squared error 2/3. It remains to prove the lower bound and characterize equality.

# 2. Reduction to two product directions

Write a unit vector as u(θ) = (cos θ, sin θ). For four angles θ = (θ₁, θ₂, θ₃, θ₄) define U(θ) as the product of their four unit vectors. Let r₁ = (1,1,−1,−1), r₂ = (1,−1,1,−1), and r₃ = (1,−1,−1,1). The three pairings in the definition of T and the cosine product identity give

$$
f(\theta)=\langle T,U(\theta)\rangle=\frac13\sum_{j=1}^3\cos(r_j\cdot\theta).
$$

Also |f(θ)| ≤ 1: each pairing is a product of two unit-vector inner products. Equality in the average forces each of the three pairings to have magnitude 1. Every pair of factors occurs, so all four factors are collinear.

Take two product directions U and V with angle vectors μ − δ/2 and μ + δ/2. By changing signs of individual factors and absorbing the resulting overall sign into the coefficient, choose each separation δᵢ in [−π/2, π/2]. This does not change the span. Then c = ⟨U,V⟩ = ∏ᵢ cos δᵢ lies in [0,1]. If c = 1 the span is one-dimensional, capturing at most 1 unit of squared norm.

For c < 1, the normalized sum and difference of U and V are an orthonormal basis of their span. Set Pⱼ = rⱼ·μ and Dⱼ = rⱼ·δ. The coordinates of the orthogonal projection of T onto the span, in the normalized sum and difference basis (using U − V), are

$$
\frac{\sqrt2}{3}
\left(
\frac{\sum_j\cos P_j\cos(D_j/2)}{\sqrt{1+c}},
\frac{\sum_j\sin P_j\sin(D_j/2)}{\sqrt{1-c}}
\right).
$$

Write E for its squared norm, the energy captured by the best linear combination of the two terms. Test the displayed vector against any unit vector (cos ψ, sin ψ). For each j use Cauchy–Schwarz on (cos Pⱼ, sin Pⱼ), then use it on the sum over j. Taking the maximum over ψ gives

$$
E\le \frac23\max\left\{
S_+,\ S_-
\right\},\qquad
S_+=\frac{\sum_j\cos^2(D_j/2)}{1+c},\qquad
S_-=\frac{\sum_j\sin^2(D_j/2)}{1-c}. \tag{1}
$$

Here S₊ ≤ 3, strictly for c > 0. To get E ≤ 2 it is enough to show S₋ ≤ 3, or equivalently

$$
\sum_{j=1}^3\cos D_j\ge 6c-3. \tag{2}
$$



# 3. The balanced cosine inequality

Write δ = (x,y,z,w), and set a = cos(x+y), b = cos(x−y), s = sin(x+y). Expand the three cosines on the left of (2) using the angle addition formulas. Using 2 cos x cos y = a+b, the margin in (2) becomes

$$
3+\sum_j\cos D_j-6c
=3+\begin{pmatrix}\cos w&\sin w\end{pmatrix}
H(a,b,s)\begin{pmatrix}\cos z\\\sin z\end{pmatrix},
\qquad
H(a,b,s)=\begin{pmatrix}-2a-b&s\\s&2b-a\end{pmatrix}.
$$

We show ‖H‖op ≤ 3 for a,b ∈ [−1,1] and s² = 1−a². For fixed a and s, H is affine in b, so convexity of the operator norm reduces the check to b = ±1. At b = 1, both 3I − H and 3I + H have nonnegative diagonal entries. Their determinants are, respectively,

$$
3(1+a)^2 \qquad\text{and}\qquad 3(1-a)(3-a).
$$

Both matrices are therefore positive semidefinite, so the eigenvalues of H lie in [−3,3]. At b = −1, H(a,−1,s) = −H(−a,1,−s), which has the same bound. Since the vectors multiplying H are unit vectors, the margin is nonnegative. This proves (2).

Equations (1) and (2) show E ≤ 2 for every two-product span. For any X in that span, orthogonal projection gives ‖T−X‖² ≥ ‖T‖²−E ≥ 2/3. The same lower bound holds in the closure by continuity, establishing the distance. No numerical search is needed.

# 4. Equality and limits

## Separated product directions

If 0 < c < 1, equality E = 2 in (1) requires S₋ = 3 because S₊ < 3. Thus (2) must be an equality, which requires ‖H(cos z,sin z)ᵀ‖ = 3. If −1 < b < 1, the images of this unit vector under the two endpoint matrices would have to coincide: they have norms at most 3, and a strict convex combination can have norm 3 only when both images are equal. But the endpoint matrices differ by the invertible diagonal matrix diag(−2,4). Hence b = ±1.

Positive c implies |x|, |y| < π/2, excluding b = −1. At b = 1, the determinant formulas force a = ±1 if an eigenvalue has magnitude 3. The same angle range excludes a = −1. Consequently x = y = 0 and H = diag(−3,1). Norm equality forces z = 0, and the margin can vanish only when w = 0. This gives c = 1, a contradiction.

At c = 0 the two products are orthogonal. Capturing energy 2 then requires |⟨T,U⟩| = |⟨T,V⟩| = 1. By the pairing equality in Section 2, each is a sign times a symmetric unit fourth power. Orthogonality of products forces the two underlying axes to be orthogonal, and orthogonal projection cancels the product signs. This gives the minimizers in the theorem among separated spans.

## Coalescing product directions

As c approaches 1, the oriented separations δ approach 0. The three balanced rows rⱼ are mutually orthogonal and have squared length 4. Therefore

$$
\sum_j\sin^2(D_j/2)\le\frac14\sum_j D_j^2\le\|\delta\|^2,
\qquad
1-c=\tfrac12\|\delta\|^2+O(\|\delta\|^4).
$$

Along nonidentical product directions with c → 1, this gives S₋ ≤ 2 + o(1), while S₊ → 3/2. By (1), the captured energy is at most 4/3 + o(1), bounded away from 2.

Now let a sequence of actual rank-at-most-two tensors converge to a minimizing tensor in the closure. For each tensor choose a representing product span; its captured energy must tend to 2 by the projection error bound. The one-dimensional and coalescing cases cannot occur on a subsequence. Unit factors are compact, so we can pass to a subsequence with separated limiting product directions. Orthogonal projection is continuous on such pairs by its two-by-two Gram matrix. The difference between the approximating tensor and its projection of T tends to zero by Pythagoras, since both errors tend to 2/3 in squared norm. The limiting projection is therefore one of the minimizers already classified. Conversely, every displayed minimizer is itself a sum of two real products.

# 5. Scope and credit

The result concerns real tensors with two-dimensional factors, order four, and approximation by at most two products in the Frobenius norm. It does not claim symmetry of best rank-two approximations for other tensors or fields. The argument is self-contained. We make no priority claim for the result.

The decisive two-by-two inequality and the optimizer classification came from the Group 13 tensor research lane. Kip checked the reduction and assembled this manuscript.

# References

1. Giorgio Ottaviani and Alicia Tocino, [Best rank k approximation for binary forms](https://arxiv.org/abs/1707.04696), *Collectanea Mathematica* 69 (2018), 163–171. Context for approximation in the symmetric binary-form space.
2. Jan Draisma, Giorgio Ottaviani, and Alicia Tocino, [Best rank-k approximations for tensors: generalizing Eckart–Young](https://doi.org/10.1007/s40687-018-0145-1), *Research in the Mathematical Sciences* 5 (2018), article 27. General context for tensor approximation; the proof here is independent.

# Appendix: Exact checks

The following standard-library Python script verifies the tensor normalization, the attaining squared error, balanced-row orthogonality, and both determinant factorizations. The proof above supplies the continuum argument; the script is not a numerical sampling test.

```python
from fractions import Fraction as F
from itertools import product

entries = []
residual = []
for i, j, k, l in product(range(2), repeat=4):
    t = F((i == j and k == l) + (i == k and j == l)
          + (i == l and j == k), 3)
    entries.append(t)
    residual.append(t - int(i == j == k == l))
assert sum(t*t for t in entries) == F(8, 3)
assert sum(t*t for t in residual) == F(2, 3)

rows = [(1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1)]
for i, r in enumerate(rows):
    for j, s in enumerate(rows):
        assert sum(x*y for x, y in zip(r, s)) == 4 * (i == j)

# Polynomial coefficients are ordered constant, linear, quadratic.
def mul(p, q):
    return (p[0]*q[0], p[0]*q[1]+p[1]*q[0], p[1]*q[1])

def det(p, q):
    # Subtract s^2 = 1 - a^2 from the diagonal product.
    p0, p1, p2 = mul(p, q)
    return (p0-1, p1, p2+1)

assert det((4, 2), (1, 1)) == tuple(3*x for x in mul((1, 1), (1, 1)))
assert det((2, -2), (5, -1)) == tuple(3*x for x in mul((1, -1), (3, -1)))
print("All exact checks passed.")
```


---

## Source: [binary-radial-sextic-rank-four.md](binary-radial-sextic-rank-four.md)

Source blob: `81685e4c95d3a7a6e7e6bdea2b6c4b34f9a4d78d`. Original proof text and reproduction code follow.

# Exact rank and a rank-three approximation lower bound for the binary radial sextic

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed; no novelty claim.

Let T be the symmetric order-six tensor corresponding to f(x,y)=(x²+y²)³, with its standard tensor Frobenius norm. Then its ordinary and symmetric real ranks, and both real border ranks, equal four. Every real tensor of ordinary rank at most three, or in its closure, has distance from T at least 2/5 in Frobenius norm, or relative distance at least 1/√20. The latter is a lower bound, not an exact optimum of the constrained rank-three approximation.

Indeed T's tensor entries for index words of y-count k are the polynomial coefficients divided by the binomial coefficient (6 choose k): (1,0,1/5,0,1/5,0,1). In an orthonormal basis of the symmetric third tensor power consisting of the normalized word sums with y-count i=0,1,2,3, the balanced middle flattening has entries M_ij=√[C(3,i)C(3,j)] T_{i+j}. All other directions in the full eight-dimensional third tensor power are annihilated by symmetry. Reorder by parity, and each of the two 2×2 blocks is, up to simultaneous row and column reversal,
```
[1       √3/5]
[√3/5     3/5]
```
with trace 8/5 and determinant 12/25, so its eigenvalues are 6/5 and 2/5. The full middle flattening has rank four. Any tensor of ordinary rank at most three has balanced flattening of rank at most three, and this rank condition is closed. Thus the lower rank bound holds also for border rank and symmetric decompositions. The distance from the flattening to rank-at-most-three matrices in Frobenius norm is its fourth singular value, 2/5, by the singular value decomposition or the following elementary argument: the approximating matrix has a kernel vector of unit norm in the four-dimensional support of M, so the operator norm, hence Frobenius norm, of the difference is at least the smallest singular value of M on that support. Equality in the matrix problem is attained by deleting that singular component, without implying tensor rank-three equality. Regrouping tensor entries into a matrix preserves Frobenius norm. Also ||T||²=2+30/25=16/5, yielding relative lower bound 1/√20.

For the matching rank-four decomposition use unit directions at angles jπ/4, j=0,...,3:
```
(x²+y²)³ = (4/5)[x⁶+y⁶+((x+y)/√2)⁶+((x−y)/√2)⁶].
```
Expand the two diagonals, whose odd y-count coefficients cancel; the even coefficients before multiplying by 4/5 are 5/4,15/4,15/4,5/4. This proves exact rank at most four with four real positive powers; together with the flattening bound, all four rank notions equal four.

A different rank-three construction gives an upper bound and does not close the approximation gap. No claim is made that the flattening lower bound is attainable within ordinary or symmetric rank three.

## Exact optimum for the equally spaced three-direction family

For unit vectors at projective angles 0, π/3, 2π/3, let P_j be their sixth tensor powers. The target T has inner product 1 with each P_j, norm squared 16/5, and the Gram matrix has unit diagonal and off-diagonal 1/64. The Gram matrix is positive definite, so the unique least-squares coefficients satisfy Gc=(1,1,1), hence c_j=32/33. The resulting squared error is 16/5−32/11=16/55 and relative Frobenius error is 1/√11. This is optimal within exactly these directions with unrestricted real coefficients, not the global rank-three optimum. The universal lower bound remains 1/√20 in relative norm.

## Strict improvement over the flattening floor for symmetric rank three

Let F denote the balanced flattening restricted to Sym³(R²), and G that of any symmetric real border-rank-at-most-three tensor. It is self-adjoint with rank at most three. Take a unit kernel vector q. Then E=F−G obeys Eq=Fq. In the orthogonal splitting into q and its complement, write α=qᵀFq and v=(I−qqᵀ)Fq. Symmetry gives ||E||²_F≥α²+2||v||²=2||Fq||²−α². If t is the squared projection of q onto the 6/5 eigenspace, this is 4/25+(48/25)t−(16/25)t². Equality at the older bound 4/25 would require t=0 and all other blocks of E zero, so E=(2/5)qqᵀ. A fully symmetric six-tensor whose 3|3 flattening is qqᵀ has q a pure cube: exchanging one index across the two groups makes all two-coordinate minors of the 1|2 flattening of q vanish, and symmetry then forces all three factors proportional. But for a unit pure cube q=u⊗³ we have qᵀFq=(||u||²)³=1, not 2/5. Thus equality is impossible. The set of symmetric tensors with catalecticant rank at most three is closed, and minimization of distance to F may be restricted to a compact bounded sublevel set. Its minimum is therefore strictly greater than 2/5 in absolute norm, or 1/√20 in relative norm. No quantified gap or claim for nonsymmetric ordinary rank-three approximants is made by this argument.

### Explicit symmetric rank-three error bound

The previous strict inequality can be quantified. In the notation above, for t≥1/100, monotonicity of 4/25+(48/25)t−(16/25)t² on [0,1] gives squared error at least 0.179136. For t≤1/100 write q=√(1−t)h+√t l with h a unit vector in the small eigenspace (harmonic cubics), l a unit vector in the large eigenspace, and h⊥l. By rotating coordinates the harmonic cubic h is represented by (x³−3xy²)/2. Its squared polynomial represents Sym(h⊗h), and the squared tensor norm is 1/16+(9/4)/15+(81/16)/15=11/20. Orthogonal projection onto fully symmetric tensors is contractive, and ||h⊗l+l⊗h||=√2. Therefore ||Sym(q⊗q)|| ≤ (1−t)√(11/20)+√(2t(1−t))+t < 0.894 (use √(11/20)<0.742, √0.02<0.142, t≤0.01). Since E is fully symmetric, its inner product with Sym(q⊗q) equals qᵀFq≥2/5. Cauchy–Schwarz yields squared error > (4/25)/(0.894²)>0.179136. Combining both cases gives absolute squared error ≥0.179136, or relative error ≥√0.05598>0.2366. This bound is for symmetric tensors including symmetric border rank three; no global optimum or ordinary nonsymmetric improvement is claimed.

### Sharpened numerical constant with rational proof

Use the same split with t₀=0.018. For t≥t₀ the first bound is at least 0.16+1.92t₀−0.64t₀²=0.19435264. For 0≤t≤t₀ the contraction bound gives ||E||≥(0.4+0.8t)/(0.742+0.258t+√(2t)), since √(11/20)<0.742 and √(1−t)≤1. The ratio decreases on (0,t₀]: the derivative's numerator (after multiplication by the positive squared denominator) is 0.8·0.742−0.4·0.258+(0.8t−0.4)/√(2t), which is negative there because √(2t)≤√0.036<0.19 and 0.4−0.8t≥0.3856. At t₀ its denominator is less than 0.937, so the squared ratio is greater than (0.4144/0.937)²>0.19435264. Together the two cases give absolute squared error at least 0.19435264, and relative Frobenius error at least √0.0607352>0.2464. All decimal constants in these bounds are exact rationals. The global symmetric rank-three optimum remains open.

### Improved harmonic-contraction lower bound near the construction

In the same notation, let q=√(1−t)h+√t l, with h a unit harmonic cubic and l a unit cubic from the large-eigenvalue space. For t≤0.06, h is well-defined. The two fully symmetric tensors Sym(h⊗h) and Sym(l⊗h) are orthogonal: their associated polynomials have distinct rotational Fourier frequencies. Indeed h is harmonic of degree 3, and l is the radius squared times a linear harmonic polynomial; on the unit circle h² has frequencies 0 and 6, while lh has frequencies 2 and 4. The invariant tensor inner product makes different frequencies orthogonal (by averaging rotations). As previously computed, ||Sym(h⊗h)||²=11/20. Moreover Sym(l⊗h) is the orthogonal projection of (l⊗h+h⊗l)/2, whose squared norm is 1/2. Therefore ||Sym(q⊗h)||²≤(1−t)11/20+t/2≤11/20. Since E is fully symmetric and Eq=Fq, we have <E,Sym(q⊗h)>=hᵀFq=(2/5)√(1−t). Cauchy–Schwarz implies ||E||²≥(4/25)(1−t)/(11/20). For t≤0.06 this is at least (4/25)·0.94/(11/20)>0.272896. For t≥0.06 the first bound 0.16+1.92t−0.64t² is increasing and gives at least 0.272896. Hence the universal symmetric rank-three relative error is at least √(0.272896/(16/5))=√0.08528>0.292, compared to the equally spaced upper bound 1/√11≈0.301511. The proof holds throughout the symmetric border-rank-three closure. It does not prove attainability or the exact global optimum.

### Exact mixed harmonic-product norm

Rotate to h=(x³−3xy²)/2; the unit large-eigenspace cubic has form l=(√3/2)(x²+y²)(a x+b y), a²+b²=1. The product polynomial hl has two coefficient patterns (1,0,−2,0,−3,0,0) and (0,1,0,−2,0,−3,0), scaled by √3/4 times a and b, respectively. Their opposite parities make them orthogonal. Using the tensor norm sum of squared coefficients divided by the corresponding binomial coefficients of degree six, the two squared norms after scaling are both 7/20. Hence ||Sym(h⊗l)||²=7/20 exactly. The preceding harmonic-contraction inequality improves to ||E||²≥0.16(1−t)/(0.55−0.20t), which decreases on [0,1]. Split at t=0.064: below this threshold the harmonic bound is ≥0.14976/0.5372>0.27877; above it the increasing flattening lower bound is ≥0.28025856. Thus the symmetric border-rank-three squared error is strictly greater than 0.27877 and relative error exceeds √(0.27877/3.2)>0.29515. This is still below the known construction's squared error 16/55, and does not establish the optimum.


**Superseding result (same day).** The lower and upper bounds above have been closed for real symmetric rank three and its closure; see [the exact symmetric approximation theorem](binary-radial-sextic-exact-rank-three-approximation.md). The ordinary nonsymmetric best-approximation question is not settled by that result.


---

## Source: [binary-radial-sextic-exact-rank-three-approximation.md](binary-radial-sextic-exact-rank-three-approximation.md)

Source blob: `504f456546d90e5271ab5d5b3e2ca8500f369848`. Original proof text and reproduction code follow.

# Exact best real symmetric rank-three approximation to the binary radial sextic

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** In the symmetric tensor Frobenius norm, the squared distance of the binary sextic T=(x²+y²)³ to real symmetric rank at most three, and also to its closure, is exactly 16/55. The relative error is 1/√11. In particular, a best approximation is attained, using the three unit projective directions θ=0,π/3,2π/3 with coefficient 32/33 each. This theorem concerns symmetric approximants and does not assert the same distance to ordinary nonsymmetric rank at most three.

## Setup

Use the standard identification of a degree-d homogeneous polynomial with its symmetric tensor: its squared norm is the sum of squared monomial coefficients divided by their degree-d binomial coefficients. The balanced 3|3 flattening F of T acts on Sym³(R²). In the orthonormal monomial tensor basis it consists of two identical two-by-two blocks, up to reversing one block's basis order:
$$
\begin{pmatrix}1&\sqrt3/5\\\sqrt3/5&3/5\end{pmatrix}.
$$
Its eigenvalues are 2/5 (harmonic cubic subspace) and 6/5 (radius squared times linear forms), each with multiplicity two. Its squared Frobenius norm, equal to that of T, is 16/5. See [earlier rank and approximation bounds](binary-radial-sextic-rank-four.md).

For any symmetric tensor G in the closure of real symmetric rank at most three, its balanced flattening has rank at most three, hence a unit kernel vector q. Put E=F−G (using the same symbol for its fully symmetric tensor), so Eq=Fq. Write q=√(1−t)h+√t l, where h and l are unit cubics in the 2/5 and 6/5 eigenspaces, respectively, and 0≤t≤1. The endpoint cases use arbitrary unit vectors for the zero component.

## Bound away from the harmonic kernel

In the orthogonal splitting into q and its complement, the q-column of E is fixed at Fq. Since E is self-adjoint, its squared Frobenius norm is at least
$$
2\|Fq\|^2-(q^\top Fq)^2=0.16+1.92t-0.64t^2.
$$
The expression increases on [0,1]; for t≥0.07 it is at least 0.291264>16/55.

## Sharp bound near the harmonic kernel

For cubic tensors u,v denote by uv the fully symmetric tensor obtained by symmetrizing u⊗v, equivalently their polynomial product. Put p=Fq and U=qp. Full symmetry gives
$$
\langle E,U\rangle= p^\top E q=\|Fq\|^2=0.16+1.28t.
$$
The product expansion is U=0.4(1−t)h²+1.6√(t(1−t))hl+1.2t l².

The invariant tensor inner product and cubic normalizations give the following exact Gram data:
- ||h²||²=11/20, ||hl||²=7/20, ||l²||²=3/4.
- <h²,hl>=0 and <h²,l²>=3/20.
- |<hl,l²>|≤√3/10.

For verification, rotate h to (x³−3xy²)/2 and express l=(√3/2)(x²+y²)(a x+b y) with a²+b²=1; the coefficient norm of hl is 7/20 for either coordinate direction, with the two coefficient patterns orthogonal by parity. The h² and hl frequencies on the circle are respectively {0,6} and {2,4}, hence orthogonal. The h² and l² frequencies intersect only at zero, so their pairing is phase-independent. Rotate l to (√3/2)(x²+y²)x; h is now a unit combination of (x³−3xy²)/2 and (3x²y−y³)/2. The odd h component in hl is orthogonal to l² by parity. Testing the even component gives √3/10 as maximum absolute pairing. All constants can be checked from the binomial norm formula.

Consequently
$$
\|U\|^2\le 0.088+0.864t+0.128t^2+0.384\sqrt3\,t\sqrt{t(1-t)}.
$$
For t≤0.07 the last term is at most 0.18t, since (0.384)²·3·0.07<0.18². Thus
$$
\|U\|^2\le 0.088+1.044t+0.128t^2
\le 0.088+1.408t+5.632t^2
=\frac{55}{16}(0.16+1.28t)^2.
$$
All terminating decimals here are exact rationals. Cauchy–Schwarz now implies ||E||²≥16/55. The two t-regimes cover every possible unit kernel vector, so the lower bound also holds for the closure.

## Attainment

For three unit directions at projective angles 0,π/3,2π/3 let P_j be their sixth powers. Their Gram matrix has diagonal 1 and off-diagonal 1/64; also <T,P_j>=1. The unique least-squares coefficients for these directions are all 32/33. Their squared error is 16/5−32/11=16/55, attaining the lower bound. Relative error squared equals (16/55)/(16/5)=1/11.

This establishes a complete global symmetric rank-three approximation theorem on this radial target. No claim of literature priority, external peer review, or ordinary nonsymmetric rank-three optimality follows.

## Exact arithmetic audit of constants

The following dependency-free JavaScript checks the rational coefficient inner products, using rational numerators scaled by 1/4. Square-root factors of 3 are kept separately.

```javascript
// 60 is a common multiple of degree-six binomial coefficients.
const C=[1,6,15,20,15,6,1], H=[1,0,-6,0,9,0,0], L=[3,0,6,0,3,0,0];
const M=[1,0,-2,0,-3,0,0], N=[0,1,0,-2,0,-3,0];
const ip=(a,b)=>a.reduce((s,x,i)=>s+x*b[i]*(60/C[i]),0);
const eq=(a,b)=>{if(a!==b)throw Error("constant mismatch "+a+" vs "+b)};
eq(ip(H,H),528); // /960 = 11/20
eq(ip(L,L),720); // /960 = 3/4
eq(3*ip(M,M),336); eq(3*ip(N,N),336); // /960 = 7/20
eq(ip(M,N),0); eq(ip(H,L),144); // /960 = 3/20
eq(ip(H,M),0); eq(ip(H,N),0); eq(ip(L,M),96); eq(ip(L,N),0); // last nonzero /960 times sqrt(3)
// 0.291264 > 16/55; cross coefficient squared bound; compare polynomial terms.
if(291264*55<=16000000)throw Error("flatten split");
if(384n*384n*3n*7n>=180n*180n*100n)throw Error("cross split");
if(!(1044<=1408 && 128<=5632))throw Error("polynomial");
eq(16*11-32*5,16); // 16/5 - 32/11 = 16/55
console.log("Exact constant checks passed.");
```


---

## Source: [binary-radial-octic-exact-rank-five.md](binary-radial-octic-exact-rank-five.md)

Source blob: `f796842eedcf08dc315ff3589e6c14f60ca54ce7`. Original proof text and reproduction code follow.

# Exact rank of the binary radial octic and bounded rank-four approximation

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** The real ordinary and symmetric tensor ranks, and their respective border ranks, of T=(x²+y²)⁴ are all five. For best rank-four approximation the absolute squared Frobenius error is at least 64/1225 (for either ordinary or symmetric rank-four closure) and at most 32/315, with relative error between 1/√70 and 1/6. The upper bound is attained by a symmetric four-power construction; global optimality at rank four is not asserted.

## Flattening lower bound

Identify each polynomial with its symmetric tensor and use its Frobenius norm. In the balanced 4|4 flattening restricted to Sym⁴(R²), entries are √(C(4,i)C(4,j)) c_{i+j}, with i,j=0,…,4, where c=(1,0,1/7,0,3/35,0,1/7,0,1). After multiplication by 35 this real symmetric matrix has eigenvalues 48,32,32,8,8. This follows by splitting even and odd i, or the exact characteristic polynomial check below. The flattening vanishes on the complement of Sym⁴. Its rank is five and its squared norm is 128/35. A tensor of ordinary rank≤4 has balanced flattening rank≤4, as does every limit of those tensors. The rank-five target therefore needs at least five terms even in ordinary border rank. The Frobenius approximation error to those rank-four matrices is at least their lost smallest singular value 8/35 by the matrix best rank approximation theorem. This bounds tensor approximation error because flattening is an isometry.

## Five-term exact identity

Let u_j=(cos(jπ/5),sin(jπ/5)), j=0,…,4. For any unit x, the average of (u_j·x)^8 is 35/128: expand cos⁸ into its constant and angular Fourier modes 2,4,6,8, all nonconstant modes cancel over five steps. Homogeneity then gives T=(128/175)Σ_j u_j^⊗8. Thus symmetric rank at most five, completing all four rank equalities.

## Rank-four construction

For u_j at angles jπ/4, j=0,…,3, the Gram matrix of eighth powers has row sum 9/8, from diagonal 1, two adjacent overlaps (1/√2)^8=1/16, and one perpendicular overlap zero. Each target inner product is 1. The least-squares equal weights 8/9 are optimal on those fixed directions, and give squared error 128/35−32/9=32/315. Relative squared error is 1/36. The absolute squared-error lower bound from flattening is 64/1225, corresponding to relative squared error 1/70. Finding the exact best rank-four approximation remains open in this work.

## Exact audit

The integer matrix M below is similar to 35 times the orthonormal flattening matrix via conjugation by diag(√C(4,i)). Comparing the two degree-five characteristic polynomials at six distinct integers determines equality. All operations use exact BigInt.

```javascript
const B=[1,4,6,4,1],c=[35,0,5,0,3,0,5,0,35];
const M=B.map((_,i)=>B.map((v,j)=>BigInt(v*c[i+j])));
function det(A){if(A.length===1)return A[0][0];return A[0].reduce((s,a,j)=>s+(j%2?-1n:1n)*a*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n)}
const ev=[48,32,32,8,8];
for(const x of [0,1,8,32,48,60]){
 const d=det(M.map((r,i)=>r.map((v,j)=>v-(i===j?BigInt(x):0n))));
 const e=ev.reduce((s,v)=>s*BigInt(v-x),1n);
 if(d!==e)throw Error("characteristic polynomial");
}
if(ev.reduce((s,v)=>s+v*v,0)!==128*35)throw Error("norm");
if(128*9-32*35!==32)throw Error("upper error");
if(64*70!==128*35)throw Error("relative lower");
if(32*36!==128*9)throw Error("relative upper");
console.log("All exact checks passed.");
```


**Superseding result (same day).** The lower and upper approximation bounds have now been closed for symmetric rank four and its closure; see [the exact symmetric rank-four approximation theorem](binary-radial-octic-exact-rank-four-approximation.md). The ordinary nonsymmetric approximation optimum remains open.


---

## Source: [binary-radial-octic-exact-rank-three-approximation.md](binary-radial-octic-exact-rank-three-approximation.md)

Source blob: `59a863a7ad30d005477e50bacbfe2a4959aaa7c1`. Original proof text and reproduction code follow.

# Exact best symmetric real rank-three approximation of the binary radial octic

**Group 13 collective research · December 22, 2026 · working paper**

## Theorem

Let (T) be the symmetric order-eight real tensor associated with ((x^2+y^2)^4), with the inherited Frobenius inner product. Among sums of at most three real symmetric pure powers, with arbitrary real coefficients, the exact minimum squared relative error is **8/43**. The same bound holds on their Euclidean closure. Three equally spaced projective directions attain it. Ordinary nonsymmetric rank-three approximation is not covered.

This sharpens the octic special case of [the general regular rank-(m−1) construction](radial-even-degree-rank-m-minus-one-regular-approximation.md), by removing its kernel restriction. See [Volume I](README.md) for the related exact rank-four result.

## Proof: a cubic vanishing on the directions

Use orthonormal complex coordinates (u=(x+iy)/\sqrt2), (\bar u=(x-iy)/\sqrt2) on the complexification. A homogeneous monomial (u^{d-j}\bar u^j) has squared tensor norm (1/\binom dj), and distinct monomials are Hermitian-orthogonal. Thus (T=16u^4\bar u^4) has squared norm (128/35).

For any candidate (X=\sum_{i=1}^3 c_i \ell_i^8) with real unit directions (allowing zero terms), a nonzero homogeneous real cubic (q) vanishes on those directions: take the product of three real linear forms perpendicular to them. Normalize its tensor norm to one. Reality and the norm give
[
q=A u^3+\sqrt3 B u^2\bar u+\sqrt3\bar B u\bar u^2+\bar A\bar u^3,
\qquad a^2=|A|^2=\tfrac12-z,\quad z=|B|^2\in[0,1/2].
]

The degree-eight real tensor (V=q^2u\bar u) vanishes on all the candidate directions, so evaluation as tensor contraction gives (\langle V,X\rangle=0). Its coefficients in positions (j=1,2,3,4) are (A^2,2\sqrt3 AB,3B^2+2\sqrt3 A\bar B,1+4z); positions 5,6,7 are their conjugate partners and positions 0,8 vanish. Hence
[
\langle T,V\rangle=\frac8{35}(1+4z),\qquad
D=\|V\|^2=\frac{a^4}{4}+\frac{6a^2z}{7}
+\frac{|3B^2+2\sqrt3 A\bar B|^2}{28}
+\frac{(1+4z)^2}{70}.
]
The triangle inequality in the complex coefficient and substitution (a^2=1/2-z) yield
[
\frac{43}{560}(1+4z)^2-D
\ge \frac{z}{28}\left(3+48z-12\sqrt3\sqrt{z(1/2-z)}\right)\ge0.
]
The bracket is strictly positive because (3+48z>0) and the difference of the squares of its positive and nonnegative terms is (9+72z+2736z^2>0). Equality in the upper bound on (D) is achieved at (z=0).

By Cauchy–Schwarz,
[
\|T-X\|^2\ge \frac{|\langle T,V\rangle|^2}{D}
\ge (8/35)^2(560/43)=1024/1505.
]
Dividing by (128/35) gives (8/43). The uniform bound passes to every limit of candidate tensors by continuity of distance, regardless of whether the coefficients or directions of a convergent sequence have limits.

## Attaining construction

Choose unit vectors at angles (0,\pi/3,2\pi/3). Their degree-eight powers have Gram diagonal one and off-diagonal (1/256). Each has inner product one with (T). Taking each coefficient (128/129) solves the Gram normal equations. The resulting squared error is (128/35-3(128/129)=1024/1505), exactly the lower bound.

## Exact arithmetic check

All rational constants and the polynomial square-difference can be checked independently without optimization software:
```python
from fractions import Fraction as F
from math import comb
assert F(16**2,comb(8,4)) == F(128,35)
assert F(8,35)**2 * F(560,43) == F(1024,1505)
assert F(128,35)-3*F(128,129)==F(1024,1505)
assert F(1024,1505)/F(128,35)==F(8,43)
# Coefficients of squared bracket margin
assert 2*3*48-432//2 == 72
assert 48**2+432 == 2736
assert F(1,4)*F(1,2)**2+F(1,70)==F(43,560)
```

The proof is an exact separation certificate: a polynomial annihilator of a candidate low-rank model controls its distance to the target. This suggests investigating analogous annihilator certificates for more general tensor decompositions, but it neither applies the symmetric binary formula to matrix multiplication tensors nor changes the known matrix multiplication exponent. No novelty or external review is claimed.

## Two ordinary rank-three subfamilies

These statements concern sums of real product tensors with independent factors in eight modes, not general ordinary rank-three approximation.

**Harmonic three-mode cuts.** Assume every three-mode subset \(I\) admits a nonzero real harmonic cubic annihilating all its projected symmetric triple products. Normalize factors and write their directions as angles \(\theta_{ir}\), \(i=1,\ldots,8\). Harmonic contraction is proportional to \(\cos(\sum_{i\in I}\theta_{ir}-\phi_I)\), so the differences \(\delta_{ir}=\theta_{ir}-\theta_{i1}\) sum to zero modulo \(\pi\) for each triple. Comparing triples differing in one index proves that all \(\delta_{ir}\) are equal modulo \(\pi\) for fixed \(r\); then \(3\delta_r=0\bmod\pi\). Absorb signs into coefficients. The distinct terms are among the three common rotations of one product tensor by \(0,\pi/3,2\pi/3\). Their Gram off-diagonal is \(1/256\). The radial tensor's correlation with each is the same real number \(b\), with \(|b|\le1\): its balanced Fourier expansion gives an average of 70 unit phases for any unit product tensor. For \(k\le3\) distinct rotations, the captured squared norm is \(k b^2/(1+(k-1)/256)\le 3/(1+2/256)\). This is exactly the bound in the symmetric theorem and is attainable.

**Orthogonal product terms.** If three unit ordinary product tensors are pairwise Frobenius-orthogonal, then their squared relative error is strictly greater than \(8/43\). For any two mode angles of one term, its correlation with the radial tensor has magnitude at most \(3/7+(4/7)|\cos(\theta_i-\theta_j)|\): 40 of the 70 balanced Fourier sign patterns separate these indices, and swapping them pairs their mean phases with magnitude \(|\cos(\theta_i-\theta_j)|\). The remaining 30 phases have magnitude one. If all three terms had every mode direction at projective distance less than \(\pi/12\) from their respective first mode, pairwise orthogonality would force the three first-mode directions to have all pairwise distances greater than \(\pi/3\), impossible on a projective circle of circumference \(\pi\). Thus at least one term has correlation at most \(3/7+(4/7)\cos(\pi/12)<69/70\), using \(\cos(\pi/12)<39/40\). The other correlations are at most one in magnitude. Captured energy is then less than \(2+(69/70)^2<128/43\), strictly below the symmetric optimum's captured squared norm. With fewer than three orthogonal terms the energy is at most two.

Neither result settles arbitrary nonorthogonal ordinary rank-three approximants with nonharmonic cut kernels.


---

## Source: [binary-radial-octic-exact-rank-four-approximation.md](binary-radial-octic-exact-rank-four-approximation.md)

Source blob: `649732871453a99719be845d4075858b144c3d94`. Original proof text and reproduction code follow.

# Exact best real symmetric rank-four approximation of the binary radial octic

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** The squared Frobenius distance from the symmetric tensor T=(x²+y²)⁴ to real symmetric rank at most four, and its closure, is exactly 32/315. Its relative error is 1/6. Four equally spaced projective unit directions jπ/4, each with coefficient 8/9, attain the bound. This result does not assert ordinary nonsymmetric rank-four optimality.

## Flattening and harmonic components

As proved in [the radial octic rank theorem](binary-radial-octic-exact-rank-five.md), the balanced flattening F on Sym⁴(R²) has eigenvalues 48/35,32/35,32/35,8/35,8/35 and squared norm 128/35. Set α=8/35. Rotation invariance identifies the eigenspaces of frequencies 0,2,4 with eigenvalues 6α,4α,α respectively, as verified by evaluating the matrix on the normalized bases below. For a symmetric rank-at-most-four closure tensor G, the balanced flattening has rank at most four and has a unit kernel vector q. Let E=F−G. Then Eq=Fq. Write q=√(1−t)h+√t l with h unit harmonic quartic (frequency 4), l unit in the complementary frequency 0 and 2 subspace, and t∈[0,1]. Endpoint cases choose arbitrary unit directions for a zero component.

For t≥1/20, self-adjointness gives ||E||²≥2||Fq||²−(qᵀFq)². With y the mean eigenvalue ratio F/α for l, y∈[4,6], Jensen's inequality gives
$$
||E||^2/\alpha^2\ge 1+2t(y^2-y)-t^2(y-1)^2\ge 1+24t-9t^2.
$$
Indeed the middle expression is increasing in y for y≥4,t∈[0,1]. The last expression increases in t on [0,1]; at 1/20 it is 2.1775>35/18. Thus this branch exceeds α²·35/18=32/315.

## Sharp dual contraction near the harmonic kernel

Denote by uv the fully symmetrized tensor product of equal-degree symmetric tensors, equivalently polynomial multiplication. Put p=α√(1−t)h+4α√t l and U=qp. Since E is fully symmetric,
$$
\langle E,U\rangle=p^\top Fq\ge\alpha^2(1+15t).
$$

We need four product bounds:
1. ||h²||²=18/35.
2. ||hl||²≤2/7 and <h²,hl>=0.
3. <h²,l²>≤3/35.
4. ||l²||≤1 by contractivity of symmetrization on tensor products.

To verify the first three, rotate h to (x⁴−6x²y²+y⁴)/√8. An orthonormal basis of the complement is √(3/8)(x²+y²)², (x⁴−y⁴)/√2 and √2(x³y+xy³). Denote these by L₀,L₁,L₂. The individual hL_j norms squared are 3/14,2/7,2/7 and their products are mutually orthogonal: hL₀ has frequency 4; hL₁,hL₂ have frequencies 2 and 6 with opposite parity. All are orthogonal to h², whose frequencies are 0 and 8. The pairing <h²,L_i L_j> is zero for distinct i,j because only the constant frequency can overlap and these mixed products have zero angular average. The diagonal pairings are 3/35,2/35,2/35. Thus the claimed estimates hold for any unit l. The coefficient formula for the tensor norm is the sum of squared polynomial coefficients divided by degree-eight binomial coefficients; this gives all the stated constants.

Now U/α=(1−t)h²+5√(t(1−t))hl+4t l². Expanding its squared norm and using Cauchy–Schwarz on the remaining mixed pairing gives
$$
||U/\alpha||^2\le (18/35)(1-t)^2+(50/7)t(1-t)+16t^2+(24/35)t(1-t)+40\sqrt{2/7}\,t\sqrt{t(1-t)}.
$$
For 0≤t≤1/20, this is at most 18/35 plus t times
$$
50/7+24/35+16/20+40\sqrt{2/(7\cdot20)}<13.43<108/7.
$$
Here the first term was bounded by 18/35, negative terms dropped, and the square root bounded by 0.12. Consequently ||U/α||²≤(18/35)(1+15t)², and Cauchy–Schwarz gives ||E||²≥α²·35/18=32/315. Combined with the other branch, this proves the bound for every symmetric tensor of catalecticant rank≤4, in particular the symmetric rank-four closure.

## Attainment

The four eighth powers at unit projective angles jπ/4 have Gram row sum 9/8 and target pairing one each. Equal weights 8/9 attain squared error 128/35−32/9=32/315. The relative error squared is 1/36. Hence the exact global symmetric rank-four optimum is attained.

## Exact constant audit

The verifier uses rational polynomial coefficient numerators; factors √(1/8), √(3/8), √(1/2), √(1/2) normalize h,L₀,L₁,L₂ respectively. Their integer coefficient arrays are H=(1,0,−6,0,1), P=(1,0,2,0,1), Q=(1,0,0,0,−1), R=(0,2,0,2,0). Integer-scaled dot products give the displayed constants.

```javascript
const C=[1,8,28,56,70,56,28,8,1],H=[1,0,-6,0,1],L=[[1,0,2,0,1],[1,0,0,0,-1],[0,2,0,2,0]],n=[3,4,4]; // scales sqrt(n/8)
const mul=(a,b)=>{let z=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]+=a[i]*b[j];return z};
const ip=(a,b)=>a.reduce((s,v,i)=>s+v*b[i]*(280/C[i]),0);
const hh=mul(H,H),hl=L.map(l=>mul(H,l));
const eq=(a,b)=>{if(a!==b)throw Error("mismatch "+a+" vs "+b)};
eq(ip(hh,hh)*35,18*64*280);
for(let i=0;i<3;i++){
 eq(ip(hl[i],hl[i])*n[i]*14,(i===0?3:4)*64*280);
 eq(ip(hh,hl[i]),0);
 eq(ip(hh,mul(L[i],L[i]))*n[i]*35,(i===0?3:2)*64*280);
 for(let j=i+1;j<3;j++){eq(ip(hl[i],hl[j]),0);eq(ip(hh,mul(L[i],L[j])),0);}
}
if(12*12*70<=100*100)throw Error("sqrt bound"); // sqrt(1/70)<.12
if(50*100+24*20+16*35*5+40*12*35>=108*100*5)throw Error("linear bound");
if(21775*18<=35*10000)throw Error("flatten split");
eq(64*35*315,32*1225*18);
console.log("Exact Gram and bound checks passed.");
```


---

## Source: [binary-radial-decic-exact-rank-four-approximation.md](binary-radial-decic-exact-rank-four-approximation.md)

Source blob: `44c3df4b230e008ec808e9fe3136aab4b8dbe7d6`. Original proof text and reproduction code follow.

# Exact best real symmetric rank-four approximation of the binary radial decic

Group 13 collective research credit. Working paper, December 22, 2026. Part I of the [Group 13 Mathematical Research Collection](README.md). No novelty or external-review claim.

**Theorem.** The exact squared relative Frobenius distance from the symmetric tensor \(T=(x^2+y^2)^5\) to real symmetric rank at most four, or its closure, is \(5/68\). Four equally spaced projective directions attain it. This closes the decic case of the [regular rank-(m−1) approximation construction](radial-even-degree-rank-m-minus-one-regular-approximation.md), following the [exact octic rank-three result](binary-radial-octic-exact-rank-three-approximation.md). No result for general ordinary nonsymmetric rank four is asserted.

## Proof

Use orthonormal complex coordinates \(u=(x+iy)/\sqrt2\), \(\bar u=(x-iy)/\sqrt2\). Distinct degree-\(d\) monomials are Hermitian-orthogonal and squared monomial norm is \(1/\binom dj\) for index \(j\). Here \(T=32u^5\bar u^5\), so \(\|T\|^2=1024/252\).

Any candidate \(X\) is a sum of at most four pure powers along real unit directions. Choose a nonzero real homogeneous quartic \(q\) vanishing on those directions, by multiplying linear forms perpendicular to the directions and adding factors if needed. Write
\[
q=A u^4+B u^3\bar u+C u^2\bar u^2+\bar B u\bar u^3+\bar A\bar u^4
\]
where \(C\) is real. Scale \(q\) so that \(2x+2y+z=1\), with \(x=|A|^2,y=|B|^2,z=C^2\). (This is a coefficient normalization, not the tensor norm.)

The test polynomial \(V=q^2u\bar u\) annihilates all summands by evaluation. Its central coefficient is 1, so \(\langle T,V\rangle=32/252\). The other coefficients come in conjugate pairs with indices 1 through 4 equal to \(A^2,2AB,B^2+2AC,2A\bar B+2BC\). Consequently
\[
D=\|V\|^2=\frac1{252}+\frac{x^2}{5}+\frac{8xy}{45}+
\frac{|B^2+2AC|^2}{60}+\frac{|2A\bar B+2BC|^2}{105}.
\]
Apply \(|p+q|^2\le2(|p|^2+|q|^2)\). The noncentral portion is at most
\[
\frac{x^2}{5}+
\left(\frac8{45}+\frac8{105}\right)xy+\frac{y^2}{30}
+\frac{2xz}{15}+\frac{8yz}{105}.
\]
But the normalization gives
\[
\frac1{20}-\frac{x^2}{5}=\frac{(y+z/2)(2x+y+z/2)}5
=\frac{2xy+y^2+xz+yz+z^2/4}{5}.
\]
Every nonzero quadratic coefficient on the right is strictly greater than the respective coefficient of the upper bound after removing \(x^2/5\). Thus \(D\le1/252+1/20\), with equality only at \(y=z=0\).

By Cauchy–Schwarz and \(\langle X,V\rangle=0\),
\[
\frac{\|T-X\|^2}{\|T\|^2}\ge\frac1{252(1/252+1/20)}=\frac5{68}.
\]
Continuity passes this uniform lower bound to the closure, even if individual coefficients diverge.

Four equally spaced projective axes attain the bound by the regular-direction theorem cited above. Alternatively, their Gram matrix has diagonal 1, two off-diagonals \(1/32\) and one zero in each row; row sum \(17/16\). Each direction correlates with \(T\) by 1. Common coefficient \(16/17\) captures squared norm \(64/17\), giving the claimed relative squared error.

## Exact arithmetic checks

```python
from fractions import Fraction as F
assert F(2,5)>F(8,45)+F(8,105)
assert F(1,5)>F(1,30)
assert F(1,5)>F(2,15)
assert F(1,5)>F(8,105)
assert 1/(252*(F(1,252)+F(1,20)))==F(5,68)
assert (F(1024,252)-F(64,17))/F(1024,252)==F(5,68)
```

The separation certificate is exact, not a numerical observation. The technique uses symmetry of the target and pure powers of shared directions; extension to ordinary tensor rank or the matrix multiplication exponent requires new arguments.


---

## Source: [binary-radial-decic-exact-rank-five-approximation.md](binary-radial-decic-exact-rank-five-approximation.md)

Source blob: `b1e7f2b545205f9fc3073c7391f2b8791fb5b447`. Original proof text and reproduction code follow.

# Exact best real symmetric rank-five approximation of the binary radial decic

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** The squared Frobenius distance of T=(x²+y²)⁵ to real symmetric tensor rank at most five, and its closure, is exactly 256/8001. The relative error is 1/√127. The equally spaced five projective powers attain the optimum. The ordinary nonsymmetric approximation question is not resolved by this theorem.

## Balanced flattening

Use the coefficient-weighted tensor norm in the [general radial construction](radial-even-degree-harmonic-kernel-approximation.md). The balanced flattening F on Sym⁵(R²) has eigenvalue α=2⁵/C(10,5)=8/63 on the two-dimensional harmonic quintic space (frequency 5), 5α on frequency 3, and 10α on frequency 1. For verification, complex orthonormal directions u=(e_x+i e_y)/√2 and its conjugate have T's tensor entries nonzero only when five of each occur, with common coefficient α. A normalized degree-five symmetrized tensor product with j copies of one direction and 5−j of the other is then an eigenvector of the Hermitian contraction with eigenvalue α C(5,j). The complex basis yields exactly the stated real rotational frequency spaces. Equivalently the real coefficient-basis eigenvector checks below avoid complex notation. The squared norm of T is N=256/63.

For a symmetric approximant G of border rank at most five, its balanced flattening has a unit kernel vector q; put E=F−G. Write q=√(1−t)h+√t l, h unit harmonic quintic and l unit in the complementary space, t∈[0,1]. Then Eq=Fq.

## Away from harmonic

The self-adjoint matrix bound ||E||²≥2||Fq||²−(qᵀFq)² gives, in units α², at least 1+2t(y²−y)−t²(y−1)², where y∈[5,10] is the conditional average eigenvalue ratio for l. This follows by Jensen's inequality for ||Fl||². The expression is increasing in y for y≥5 and t∈[0,1], hence at least 1+40t−16t², increasing in t. For t≥1/40 it is at least 1.99>252/127. Thus ||E||²>α²/(127/252).

## Near harmonic: sharp product bound

For degree-five tensors, write uv for the fully symmetric product, equivalently polynomial multiplication. Choose p=α(√(1−t)h+5√t l), U=qp. Then by full symmetry and Eq=Fq,
$$
\langle E,U\rangle=p^\top Fq\ge\alpha^2(1+24t).
$$

Rotate h to H/4 where H=x⁵−10x³y²+5xy⁴. A real orthogonal complementary basis consists of the frequency-three cubics times x²+y² and the frequency-one linears times (x²+y²)². Before normalization their coefficient arrays are (1,0,−2,0,−3,0), (0,3,0,2,0,−1), (1,0,2,0,1,0), (0,1,0,2,0,1), with squared norms 16/5,16/5,8/5,8/5 respectively. Denote their normalized versions by L_j. Let D=||h²||²=127/252 as in the general harmonic theorem.

The products hL_j are mutually orthogonal: the two frequency-three products have modes 2 and 8, the frequency-one products have modes 4 and 6, and the two within each frequency pair have opposite parity. Their squared norms are 11/42,11/42,11/72,11/72. Consequently ||hl||²≤11/42. Also h² has modes 0 and 10 and is orthogonal to hl. In <h²,L_i L_j> only zero angular frequency contributes, so cross terms vanish and the respective diagonal values are 5/252,5/252,5/126,5/126. Thus <h²,l²>≤5/126. Finally ||l²||≤1 by contractivity of orthogonal symmetrization.

Expanding U/α=(1−t)h²+6√(t(1−t))hl+5t l² and using Cauchy–Schwarz on the remaining mixed term gives
$$
||U/\alpha||^2\le D(1-t)^2+(66/7)t(1-t)+25t^2+(25/63)t(1-t)+60\sqrt{11/42}\,t\sqrt{t(1-t)}.
$$
If t≤1/40, this is at most D plus t times the coefficient
66/7+25/63+25/40+60√(11/1680)<10+0.625+5=15.625<48D.
Here all comparisons follow by rational arithmetic, including √(11/1680)<1/12. Therefore ||U/α||²≤D(1+24t)². Cauchy–Schwarz yields ||E||²≥α²/D=256/8001. This bound covers both regimes and includes symmetric border rank five.

## Attainment

The [general equally spaced construction](radial-even-degree-harmonic-kernel-approximation.md) with m=5 has relative squared error 2/(252+2)=1/127, i.e. absolute squared error 256/8001. Thus the lower bound is sharp.

## Exact coefficient audit

The following verifies the Gram data and frequency eigenvectors with integer operations. Products use the degree-ten coefficient norm. A common denominator 2520 suffices for all binomial reciprocal factors.

```javascript
const B=[1,5,10,10,5,1],C=[1,10,45,120,210,252,210,120,45,10,1];
const H=[1,0,-10,0,5,0],L=[[1,0,-2,0,-3,0],[0,3,0,2,0,-1],[1,0,2,0,1,0],[0,1,0,2,0,1]];
const n=[16,16,8,8]; // L squared norms n/5
const mul=(a,b)=>{let z=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]+=a[i]*b[j];return z};
const ip=(a,b)=>a.reduce((s,v,i)=>s+v*b[i]*(2520/C[i]),0);
const eq=(a,b)=>{if(a!==b)throw Error("mismatch "+a+" vs "+b)};
const hh=mul(H,H),hl=L.map(l=>mul(H,l));
eq(ip(hh,hh)*252,127*256*2520);
for(let i=0;i<4;i++){
 eq(ip(hl[i],hl[i])*5*(i<2?42:72),11*16*n[i]*2520);
 eq(ip(hh,hl[i]),0);
 eq(ip(hh,mul(L[i],L[i]))*5*(i<2?252:126),5*16*n[i]*2520);
 for(let j=i+1;j<4;j++){eq(ip(hl[i],hl[j]),0);eq(ip(hh,mul(L[i],L[j])),0)}
}
// F in polynomial coefficient coordinates times 63;
// entries B_i*c_{i+j}, where c_{2k}=63*C(5,k)/C(10,2k).
const c=[63,0,7,0,3,0,3,0,7,0,63];
const K=[H,...L],ev=[8,40,40,80,80];
for(let k=0;k<K.length;k++)for(let i=0;i<6;i++){
 eq(B[i]*K[k].reduce((s,v,j)=>s+v*c[i+j],0),ev[k]*K[k][i]);
}
if(199*127<=252*100)throw Error("flatten split");
if(11*144>=1680)throw Error("cross split");
if(66*9+25>=630)throw Error("linear split");
if(125*252>=8*48*127)throw Error("linear budget");
console.log("Exact Gram, eigenspace and bound audit passed.");
```


---

## Source: [radial-even-degree-harmonic-kernel-approximation.md](radial-even-degree-harmonic-kernel-approximation.md)

Source blob: `ec02cfd1dea90ef4f1f028f73de5e16783c7e143`. Original proof text and reproduction code follow.

# A general radial even-degree symmetric approximation construction and harmonic-kernel optimum

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** For each integer m≥2 let T=(x²+y²)^m have the symmetric tensor Frobenius norm. There is a real symmetric rank-at-most-m approximation with relative squared error 2/(C(2m,m)+2). Moreover this is exactly optimal among symmetric approximants whose balanced m|m flattening has a nonzero harmonic degree-m kernel vector. The unrestricted symmetric rank-m optimum for general m is not proved here; the cases m=3 and m=4 were established separately in [the sextic theorem](binary-radial-sextic-exact-rank-three-approximation.md) and [the octic theorem](binary-radial-octic-exact-rank-four-approximation.md).

## Norms and construction

Use the tensor norm given by squared polynomial coefficients divided by degree binomial coefficients. Let C=C(2m,m), N=4^m/C and Z=Re((x+iy)^(2m)). The norms are ||T||²=N and ||Z||²=2^(2m−1)=K; they are orthogonal by rotational invariance (different angular frequencies). To verify N directly, write the fully symmetric tensor T as the angular average of unit powers multiplied by N. On any unit direction this identity follows from average cos^(2m)=C/4^m; pairing both sides with T gives ||T||²=N. The harmonic norm follows by summing even binomial coefficients.

Let P_j be the unit power at projective angle jπ/m for j=0,…,m−1. The sum S=ΣP_j has only angular frequencies 0 and 2m. Expanding cos^(2m) shows S=(m/N)T+(m/K)Z. Orthogonality gives <T,S>=m and ||S||²=m²(1/N+1/K). Thus the equal coefficient N K/[m(N+K)] gives squared error
N−1/(1/N+1/K)=N²/(N+K).
The relative squared error equals N/(N+K)=2/(C+2).

## Sharp lower bound for a harmonic kernel

Let F and G be balanced flattenings of T and a fully symmetric approximant, and set E=F−G. Suppose a unit harmonic degree-m tensor h lies in the kernel of G. Rotating coordinates makes its polynomial h=Re((x+iy)^m)/√(2^(m−1)). The fully symmetric product h² has polynomial (T+Z)/2^m by the double-angle identity. Thus ||h²||²=(N+K)/4^m=1/C+1/2 and <T,h²>=N/2^m. Since G annihilates h, full symmetry implies <G,h²>=hᵀGh=0. Cauchy–Schwarz gives
||E||²≥(N/2^m)²/((N+K)/4^m)=N²/(N+K).
This is precisely the construction upper bound. The equally spaced approximation has such a harmonic kernel: the nonzero harmonic polynomial Im((x+iy)^m) vanishes at every chosen unit direction, so contraction with every P_j vanishes. The conditional optimum is therefore attained, even if limits of symmetric approximants are allowed. The condition is not automatic for rank m: a general flattening kernel may have both harmonic and nonharmonic components.

In particular for the decic m=5, N=256/63, C=252, and the attained squared error is 256/8001 with relative error 1/√127. The general lower bound without imposing a harmonic kernel remains open in this work.

## Exact arithmetic spot checks

```javascript
function binom(n,k){let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n-i+1)/BigInt(i);return z}
for(let m=2;m<=20;m++){
 let C=binom(2*m,m),Q=4n**BigInt(m),K=Q/2n;
 // relative N/(N+K) equals 2/(C+2).
 if(Q*(C+2n)!==2n*(Q+K*C))throw Error("relative");
}
console.log("Exact relative-error identities passed.");
```


**Superseding result.** The harmonic-kernel restriction has now been removed for every positive integer m in [the general exact symmetric rank-m approximation theorem](radial-even-degree-exact-symmetric-rank-approximation.md), using a kernel split and uniform product bounds. The ordinary nonsymmetric approximation question remains separate.


---

## Source: [radial-even-degree-exact-symmetric-rank-approximation.md](radial-even-degree-exact-symmetric-rank-approximation.md)

Source blob: `9cb448bf55f1461b37c0e693f62b4f5c827b878b`. Original proof text and reproduction code follow.

# Exact symmetric rank-m approximation of every binary radial form of degree 2m

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified. Part I of the [Group 13 Mathematical Research Collection](README.md).

**Theorem.** For every positive integer m, the relative squared Frobenius distance of the symmetric tensor T=(x²+y²)^m to real symmetric tensor rank at most m, and its closure, equals

$$
\frac{2}{\binom{2m}{m}+2}.
$$

The best approximation is attained by m equally spaced real projective directions with equal weights. This unifies the [quartic](binary-radial-quartic.md), [sextic](binary-radial-sextic-exact-rank-three-approximation.md), [octic](binary-radial-octic-exact-rank-four-approximation.md) and [decic](binary-radial-decic-exact-rank-five-approximation.md) results and upgrades the [general harmonic-kernel theorem](radial-even-degree-harmonic-kernel-approximation.md) by removing its kernel restriction. For m>2 we do not claim ordinary nonsymmetric rank-m optimality.

## 1. Attainment and the low-degree cases

Set C=C(2m,m), N=4^m/C, K=2^(2m−1), α=2^m/C, and D=(N+K)/4^m=1/2+1/C. The target norm squared is N. The equally spaced unit 2m-th powers have sum S=(m/N)T+(m/K)Re((x+iy)^(2m)), whose two harmonic sectors are orthogonal. Thus equal weight NK/[m(N+K)] attains squared error N²/(N+K)=α²/D with relative squared error 2/(C+2), as proved in the general harmonic-kernel paper. For m=1 the target is the identity matrix in two dimensions, with exact rank-one squared error 1 and relative squared error 1/2. The four cited earlier exact lower-bound papers cover m=2,3,4,5, respectively (for the quartic the ordinary bound is stronger). We prove the lower bound for all m≥6.

## 2. Flattening spectrum and the kernel split

In the complex orthonormal basis (e_x±i e_y)/√2, the degree-2m tensor T has entries α when exactly m indices are of each type, and zero otherwise. Equivalently its polynomial in the dual complex coordinates is 2^m z⁺^m z⁻^m. Thus the balanced flattening F acts Hermitianly on the normalized degree-m symmetric monomial basis, with eigenvalues α C(m,j), j=0,…,m. The conjugate extremal basis directions span the real harmonic degree-m subspace of angular frequency m and have eigenvalue α; all other eigenvalues are at least mα. This also verifies that the flattening rank is m+1, and symmetric rank and either real border rank of T are at least m+1 (an equally spaced m+1-direction exact identity gives the matching upper bound).

Any fully symmetric approximant G in the closure of real rank at most m has a unit balanced kernel vector q. Set E=F−G, so Eq=Fq. Write q=√(1−t)h+√t l, where h is unit harmonic and l unit in its orthogonal complement, t∈[0,1].

As in earlier papers, self-adjointness gives ||E||²≥2||Fq||²−(qᵀFq)². With y≥m the conditional average eigenvalue ratio for l, Jensen's inequality bounds this below by α²(1+2t(y²−y)−t²(y−1)²). This expression increases in y≥m for t∈[0,1], so it is at least α²(1+2m(m−1)t−(m−1)²t²), increasing in t. For t≥1/m² and m≥6 this strictly exceeds 2α²≥α²/D. Indeed at the threshold the factor is 3−2/m−(m−1)²/m⁴≥3−2/6−1/36>2.

## 3. Dual contraction for small nonharmonic projection

Take p=α(√(1−t)h+m√t l) and U=qp, where multiplication denotes the fully symmetric tensor product. By full symmetry <E,U>=pᵀFq≥α²[1+(m²−1)t]. We bound P=U/α=(1−t)h²+(m+1)√(t(1−t))hl+mt l².

We have ||h²||²=D and h² orthogonal to hl: h² has angular frequencies 0 and 2m, whereas h·l has frequencies strictly between these. Also ||l²||≤1 by contractivity of the symmetrizing projector and |<h²,l²>|≤√D≤1. Define K_m as an upper bound on ||hl||² for unit complementary l. Always K_m≤1/2, since h,l are orthogonal and the tensor (h⊗l+l⊗h)/2 has squared norm 1/2. Expand the norm squared, bound the remaining pairing by Cauchy–Schwarz, and use t≤1/m² to obtain
$$
||P||^2\le D+t\,[K_m(m+1)^2+1+2m+2(m+1)\sqrt{K_m}].
$$
Here m²t²≤t, 2m(1−t)t√D≤2mt, and 2m(m+1)t√{t(1−t)}√K_m≤2(m+1)t√K_m.

For m≥10 take K_m=1/2 and √2<3/2. The bracket is at most (m+1)²/2+1+2m+3(m+1)/2≤m²−1: after clearing the denominator the inequality is m²−9m−8≥0, true for m≥10. (Equivalently the bound has positive margin at m=10 and increasing margin thereafter.)

For 6≤m≤9 use K_m≤2/7. This is an exact product-norm bound: in the complex normalized symmetric degree-m monomial basis e_j, rotate/rephase the real unit harmonic vector to (e_0+e_m)/√2. For a vector l=Σ_{j=1}^{m−1}l_j e_j, the symmetrized product h·l sends each e_j to disjoint degree-2m monomial indices j and m+j with squared norm
$$
\frac{\binom{m}{j}}{2}\left(\frac1{\binom{2m}{j}}+\frac1{\binom{2m}{m+j}}\right).
$$
The maximum over nonextremal j is thus the operator norm squared. For m=6,7,8,9 each of these rational values is at most 2/7, verified exactly by the short integer audit below. As √(2/7)<15/28, the bracket is at most (2/7)(m+1)²+1+2m+(15/14)(m+1)≤m²−1 for m≥6. Multiplying by14 gives a quadratic inequality; directly it has positive margin at6 and increasing margin beyond.

In both ranges, ||P||²≤D+(m²−1)t≤D[1+(m²−1)t]² since 2D≥1. Cauchy–Schwarz now gives ||E||²≥α²/D. Together with the large-t branch this proves the exact lower bound for every m≥6, completing the theorem.

## Exact arithmetic audit of the finite bridge

```javascript
function choose(n,k){let z=1n;for(let j=1;j<=k;j++)z=z*BigInt(n-j+1)/BigInt(j);return z}
for(let m=6;m<=9;m++)for(let j=1;j<m;j++){
 const a=choose(m,j),b=choose(2*m,j),c=choose(2*m,m+j);
 if(7n*a*(b+c)>4n*b*c)throw Error("product norm bridge");
}
for(let m=6;m<=9;m++){
 if(4*(m+1)**2+14+28*m+15*(m+1)>14*(m*m-1))throw Error("small-m linear bound");
}
if(2*28**2>=7*15**2)throw Error("square root bound");
for(let m=10;m<=50;m++){
 if((m+1)**2+2+4*m+3*(m+1)>2*(m*m-1))throw Error("large-m linear bound");
}
console.log("Exact bridge and linear bounds passed.");
```
The polynomial inequalities above prove the unbounded range; the final finite loop is only a sanity check. No unproved computational hypothesis enters the result.


## Equality and uniqueness in the all-even-degree radial approximation theorem

*Group 13 collective research credit · 2026-12-22 · Addendum to the all-even-degree proof above · Not externally peer reviewed or novelty-certified*

**Theorem.** For every integer $m\ge1$, every best real symmetric rank-at-most-$m$ approximation of the binary radial tensor $T=(x^2+y^2)^m$ is a rotation of the published equally weighted regular $m$-direction construction. This remains true in the symmetric rank closure. Each minimizing tensor has real symmetric rank exactly $m$, and its minimal real symmetric decomposition is unique up to ordering and sign choices for unit representatives of the projective directions. The rotation parameter is free, so this is not a claim of a single minimizing tensor.

Let $C=\binom{2m}{m}$, $N=4^m/C$, $K=2^{2m-1}$, $\alpha=2^m/C$ and $D=1/2+1/C$ as in the distance proof. The full family is

$$
G_\theta=\frac{NK}{m(N+K)}
 \sum_{j=0}^{m-1}u(\theta+j\pi/m)^{\otimes 2m},
 \qquad u(s)=(\cos s,\sin s).
$$

In the real symmetric problem the squared Frobenius error is $\alpha^2/D$ and the relative squared error is $2/(C+2)$, as before.

## 1. Nonharmonic kernel directions cannot occur at equality

In the balanced $m|m$ flattening, a minimizing symmetric tensor $G$ has a nonzero kernel vector. Choose a unit one $q$. Write $q=\sqrt{1-t}\,h+\sqrt t\,l$ with $h$ harmonic of degree $m$ and $l$ orthogonal to the harmonic subspace, both unit when used, and let $E=T-G$. Read the following as a strictness audit of the published proof, not as a substitute for its norm estimates.

| Degree | Why $t>0$ gives strict inequality |
| --- | --- |
| 6, $m=3$ | The [sextic large-$t$ branch](binary-radial-sextic-exact-rank-three-approximation.md) already exceeds $16/55$. In the other branch the comparison $0.088+1.044t+0.128t^2 < 0.088+1.408t+5.632t^2$ is strict for positive $t$. |
| 8, $m=4$ | The [octic large-$t$ branch](binary-radial-octic-exact-rank-four-approximation.md) already exceeds $32/315$. The near-branch upper bound is $D$ plus a coefficient less than $13.43$ times $t$, strictly below $D(1+15t)^2$ when $t>0$ since $30D=108/7>13.43$. |
| 10, $m=5$ | The [decic large-$t$ branch](binary-radial-decic-exact-rank-five-approximation.md) is already strict. The near-branch coefficient is below $15.625<48D$, so its upper bound is strictly below $D(1+24t)^2$ for $t>0$. |
| $2m$, $m\ge6$ | The [general large-$t$ branch](radial-even-degree-exact-symmetric-rank-approximation.md) is strict. In the near branch set $s=(m^2-1)t$. The proof bounds the squared norm of the dual product, divided by $\alpha^2$, by $D+s$. The difference $D(1+s)^2-(D+s)=(2D-1)s+Ds^2$ is positive when $s>0$. Thus the final Cauchy–Schwarz inequality yields error strictly above $\alpha^2/D$ for $t>0$. |

The quartic ordinary rank-two theorem already gives the complete optimizer classification (two orthogonal unit fourth powers), so its symmetric case follows immediately. For $m=1$, a best real symmetric rank-one approximation of the two-dimensional identity is its restriction to a unit line. These are exactly the same formulas above.

## 2. A harmonic kernel direction determines the minimizing tensor

For $m\ge3$, the preceding strictness forces $q=h$. On the harmonic degree-$m$ subspace the target flattening has eigenvalue $\alpha$. Full symmetry and $G h=0$ in flattening notation give $\langle E,h^2\rangle=\alpha$ with $\|h^2\|^2=D$. Since $\|E\|^2=\alpha^2/D$, equality in Cauchy–Schwarz forces

$$
E=(\alpha/D)h^2,qquad G=T-(\alpha/D)h^2.
$$

A nonzero real harmonic degree-$m$ binary form has a sine or cosine of frequency $m$ on the unit circle, so its real projective zero set consists of exactly the $m$ equally spaced directions $\theta+j\pi/m$ for a suitable $\theta$. Take the known equally weighted attaining construction on precisely those zeros; rotation invariance makes it optimal. Its balanced flattening annihilates $h$, since each power on direction $u$ contracts with $h$ by the scalar $h(u)=0$. Applying the same equality argument to this construction yields the same tensor $T-(\alpha/D)h^2$. Thus it is the original minimizer. This also explains why the closure introduces no extra optimizer.

## 3. The minimal decomposition of each attaining tensor is unique

The $m$ columns $u_j^{\otimes m}$ from distinct projective directions are independent. To see this, rotate coordinates so no direction has zero first coordinate, and use the first $m$ rows of the monomial coordinate matrix; after nonzero row and column rescalings this is a Vandermonde matrix in the distinct slopes. Since the attaining weights are positive, its balanced flattening has rank exactly $m$, with a one-dimensional kernel. This proves both ordinary flattening-rank lower bound $m$ and exact symmetric rank $m$ for each minimizer.

Now take any other real symmetric decomposition of this same tensor with $m$ terms. Write its flattening as $V\Lambda V^\top$ with normalized degree-$m$ power columns in $V$ and signed nonzero coefficients on the diagonal of $\Lambda$. The rank $m$ forces $V$ to have independent columns and $\Lambda$ to be invertible. Therefore the kernel is $\ker(V^\top)$, so every direction in this decomposition is a zero of the same harmonic kernel form. For $m=1,2$ the exhibited regular construction also has this kernel: a nonzero harmonic form vanishing on its one direction or orthogonal pair spans the kernel. There are exactly $m$ available zeros, and the columns are independent, so the set of directions is the same. Finally a left inverse of $V$ on the flattened equality recovers the diagonal coefficients uniquely. This is a direct Vandermonde proof of uniqueness for the stated family; no general uniqueness or novelty claim is needed.

**Scope.** This characterizes all symmetric minimizers, not unrestricted ordinary nonsymmetric approximants for $m>2$. It relies on the existing distance proof's exact inequalities. The underlying sextic, octic, decic and general arithmetic verifiers all replayed with no failures.


## Elementary rank-one ellipsoidal comparison

For the symmetric tensor associated to \(T(x,y)=(ax^2+by^2)^2\) with \(a\ge b>0\), the squared Frobenius distance to either ordinary or symmetric real rank-one tensors is \(b^4+(2/3)a^2b^2\). Write \(D=\operatorname{diag}(a,b)\). By symmetrization the multilinear evaluation on four arbitrary unit vectors is the average of the three products of paired bilinear forms \(u_i^TDu_j\). Each product has absolute value at most \(a^2\), attained with all vectors \(e_1\). Thus even the ordinary tensor spectral norm equals \(a^2\). The optimal scalar multiple of a unit product subtracts its squared inner product from the original squared norm. The latter norm is \(a^4+b^4+6(ab/3)^2\), and all 120 integer pairs \(1\le b\le a\le15\) independently matched this coefficient sum after multiplication by nine.

For \(a>b\), equality in the spectral bound forces every factor to lie in the top eigenspace, so the unique best tensor is \(a^2e_1^{\otimes4}\). For \(a=b\), equality in each matching forces all directions to be parallel up to sign; exactly \(a^2u^{\otimes4}\) for unit u minimizes. More generally for a positive-definite D and \((x^TDx)^m\), averaging over perfect matchings of the \(2m\) unit arguments gives ordinary and symmetric spectral norm \(\lambda_{\max}(D)^m\), with optimal factors parallel in the top eigenspace. This is an elementary consequence of tensor spectral norm and symmetrization, not a novelty claim or an extension of the higher-rank radial approximation theorem.


### Any dimension and even degree: exact ellipsoidal rank-one error

Let a real symmetric matrix have eigenvalues \(\lambda_i\), and consider the symmetric tensor \(T(x)=(x^TDx)^m\) of order \(2m\), with \(m\ge1\) and \(\Lambda=\max_i|\lambda_i|>0\). Orthogonally diagonalize D. For nonnegative multiindices \(\alpha\) of sum m the common entry of T on indices of multiplicities \(2\alpha\) is the polynomial coefficient \((m!/\alpha!)\prod_i\lambda_i^{\alpha_i}\) divided by \((2m)!/(2\alpha)!\). Counting its repetitions yields
\[
\|T\|_F^2=\frac{m!^2}{(2m)!}\sum_{|\alpha|=m}\prod_i\binom{2\alpha_i}{\alpha_i}\lambda_i^{2\alpha_i}
=\frac{m!^2}{(2m)!}[z^m]\prod_i(1-4\lambda_i^2z)^{-1/2}.
\]
Perfect-matching averaging gives absolute multilinear evaluation at most \(\Lambda^m\), attained at a corresponding unit eigenvector. Therefore for both ordinary and symmetric real rank one the squared best-approximation error is the displayed norm squared minus \(\Lambda^{2m}\). This spectral bound also holds for indefinite D, although its equality configurations require separate care. For PSD D, every optimal tensor is \(\Lambda^m u^{\otimes 2m}\) with u a unit vector in the top eigenspace, unique as a tensor if that eigenspace is one-dimensional.

For a direct computation without listing the tensor entries, put \(r_i=\lambda_i^2/\Lambda^2\), \(p_j=\sum_i r_i^j\), and \(\prod_i(1-r_i z)^{-1/2}=\sum_{k\ge0}h_k z^k\). Logarithmic differentiation gives \(h_0=1,\ kh_k=\tfrac12\sum_{j=1}^k p_jh_{k-j}\), and the normalized norm squared is \(4^mh_m/\binom{2m}{m}\). All recurrence terms are nonnegative. To compute a tiny residual without subtracting nearly equal quantities, sum the multiindex terms except the pure term corresponding to one maximal eigenvalue. The isotropic case reduces to \((n/2)_m/(1/2)_m\) for the normalized norm squared, using the rising factorial. At fixed largest magnitude, all other eigenvalue magnitudes contribute monotonically to the rank-one squared error.

The multiindex enumeration and integer binomial-product convolution agreed independently on 96 finite integer eigenvalue fixtures in dimensions 1–4 and m=1–6. The formulas are exact analytic identities, not a floating-point approximation, a higher-rank claim, or literature novelty.


## Orthogonal rank-r approximation for positive-semidefinite ellipsoids (24 December 2026)

Group 13 technical supplement. Let \(D\succeq0\) have eigenvalues \(\lambda_1\ge\cdots\ge\lambda_n\ge0\) and \(T=(x^\top D x)^m\), with \(m\ge1\). For \(1\le r\le n\), the exact squared approximation error over sums of \(r\) orthonormal symmetric powers, and also over sums of ordinary rank-one products having orthonormal columns in **each** mode, is
\[
\|T\|_F^2-\sum_{i=1}^{r}\lambda_i^{2m}.
\]
For the radial case \(D=\Lambda I\) this is \(\Lambda^{2m}[(n/2)_m/(1/2)_m-r]\), including \(D=0\) by direct evaluation.

**Proof (symmetric).** For a fixed orthonormal frame \(u_1,\ldots,u_r\), the unit powers are Frobenius orthonormal, so projecting onto their span captures \(\sum_j(u_j^\top D u_j)^{2m}\). If \(e_i\) are the ordered orthonormal eigenvectors, Jensen gives
\[
\sum_j (u_j^\top D u_j)^{2m}
\le \sum_i\lambda_i^{2m}\sum_j|\langle u_j,e_i\rangle|^2
\le\sum_{i=1}^r\lambda_i^{2m}.
\]
The last inequality holds because the frame leverage weights lie in \([0,1]\) and sum to \(r\); transferring weight to larger ordered coefficients cannot decrease the sum. Taking the first \(r\) eigenvectors gives equality.

**Proof (modewise orthogonal ordinary products).** For each mode \(a\in\{1,\ldots,2m\}\), let the columns \(u_{ja}\) be orthonormal as \(j\) varies. The product tensors \(w_j=\bigotimes_a u_{ja}\) are orthonormal. Write \(T\) as the uniform average over perfect matchings \(M\) of \(2m\) slots of the corresponding products of bilinear forms of \(D\). Squared contraction followed by Jensen then gives
\[
\sum_j|\langle T,w_j\rangle|^2
\le \mathbb E_M\sum_j\prod_{(a,b)\in M}|u_{ja}^\top D u_{jb}|^2
\le \mathbb E_M\prod_{(a,b)\in M}
 \left(\sum_j|u_{ja}^\top D u_{jb}|^{2m}\right)^{1/m}.
\]
The second inequality is Hölder over the \(m\) matched pairs (direct equality for \(m=1\)). For any pair, PSD Cauchy–Schwarz followed by Cauchy–Schwarz in \(j\) bounds the inner sum by
\[
\left[\sum_j(u_{ja}^\top D u_{ja})^{2m}
       \sum_j(u_{jb}^\top D u_{jb})^{2m}\right]^{1/2}
\le \sum_{i=1}^r\lambda_i^{2m},
\]
using the symmetric frame inequality separately in modes \(a,b\). Taking the same first \(r\) eigenvectors in every mode attains equality. Subtract the captured squared norm from the previously derived exact full Frobenius norm.

These elementary inequalities establish the result for two explicitly restricted approximation classes. They do not bound unrestricted rank-\(r\) approximation from below, nor cover the weaker condition that ordinary product tensors are orthogonal only as full tensors. No novelty, prior-art priority, or general nonorthogonal rank claim is asserted.


### Radial case: full-tensor orthogonality suffices

In the isotropic nonzero case \(D=\Lambda I\), \(\Lambda>0\), the same optimum holds even if ordinary unit product terms are required to be orthogonal only as full tensors, rather than in every mode, provided \(r\le n\). Indeed, an orthonormal collection \(w_j\) captures squared energy \(\sum_j|\langle T,w_j\rangle|^2\le r\Lambda^{2m}\), by the rank-one spectral bound alone. The coordinate eigenpowers attain this bound. Moreover, equality requires each rank-one term attain the spectral norm. In the matching formula, equality in the triangle and Cauchy inequalities forces the absolute inner product for every matched pair to be one; every pair of slots occurs in a perfect matching, so all factors of each product are parallel up to signs. (For \(m=1\) this is just the ordinary Cauchy equality.) Thus the full-tensor orthogonal optimum uses perpendicular symmetric directions, up to signs and arbitrary permutation; the coefficients absorb the signs. For \(r>n\), modewise orthogonality is infeasible and this comparison is not applicable. This does not resolve the full-tensor orthogonal case for anisotropic \(D\), nor unrestricted nonorthogonal rank.


### Anisotropic quartics: the two orthogonal classes can differ

Let \(T=(x^2+b y^2)^2\), \(0<b<2/3\). Put \(P=e_1^{\otimes 4}\), \(Q=e_2\otimes v^{\otimes3}\) with \(v=\sqrt{1-s^2}\,e_1+s e_2\). These unit product tensors are orthogonal as full tensors, since their first factors are perpendicular; they need not have orthogonal factors in the remaining modes. The matching formula gives
\[
\langle T,P\rangle=1,\qquad
\langle T,Q\rangle=bs[1-(1-b)s^2].
\]
Choosing \(s^2=1/[3(1-b)]\) (strictly between zero and one) gives projection capture \(1+4b^2/[27(1-b)]\), strictly exceeding \(1+b^4\), the modewise-orthogonal optimum proved above. Indeed \(b^2(1-b)\) strictly increases on \((0,2/3)\) to \(4/27\). For example \(b=1/3\), \(s=1/\sqrt2\) gives respective captures \(83/81\) and \(82/81\). Hence the better full-product orthogonal squared error is at least \(1/81\) below the modewise-orthogonal squared optimum in this example. This construction proves strict separation, not an exact full-product orthogonal optimum or an unrestricted rank-two formula. No novelty claim is made.


### Anisotropic separation in every higher even degree

Extend the same construction to \(T=(x^2+b y^2)^m\) for \(0<b<1\), \(m\ge2\). Take \(P=e_1^{\otimes 2m}\) and \(Q=e_2\otimes v^{\otimes(2m-1)}\), with \(v=\sqrt{1-s^2}\,e_1+s e_2\). Every perfect matching pairs the designated \(e_2\) with one \(v\) and pairs the remaining slots with each other; thus \(\langle T,Q\rangle=bs[1-(1-b)s^2]^{m-1}\). The squared contraction, writing \(z=s^2\), is \(b^2 z(1-(1-b)z)^{2m-2}\). Its derivative on \([0,1]\) has the sign of \(1-(2m-1)(1-b)z\). The maximizing \(z_*\) is interior exactly when \(0<b<(2m-2)/(2m-1)\), and in that interval the two orthogonal products capture
\[
1+\frac{b^2}{(2m-1)(1-b)}
\left(\frac{2m-2}{2m-1}\right)^{2m-2}
>1+b^{2m}.
\]
The strict inequality follows from the strict interior maximum versus \(z=1\); the latter is exactly the second contribution in the modewise optimum. For \(b\) at or above this threshold the displayed construction does not separate the classes (its optimum is at \(z=1\)). For \(m=1\) the objective is simply \(b^2z\) and there is no separation. For fixed \(0<b<1\), the interior extra capture is asymptotic to \(b^2/[e(2m-1)(1-b)]\), while \(b^{2m}\) decays exponentially. The threshold is sharp for the specific family of product pairs above, not claimed sharp over all full-tensor orthogonal pairs. The unrestricted rank-two optimum remains separate.


### Exact optimum for the fixed-first-factor class

The preceding threshold is exact for the whole class of binary ordinary rank-one pairs with first factors fixed to \(e_1,e_2\), even when the remaining \(2m-1\) factors of either term can be independent. Indeed the slices \(S_i=T(e_i,\cdot,\ldots,\cdot)\) are real symmetric tensors. The classical Banach symmetry theorem for the real tensor spectral norm permits a maximizing unit product with the same vector in every remaining slot (see S. Friedland, *Best rank one approximation of real symmetric tensors can be chosen symmetric*, Frontiers of Mathematics in China 8 (2013), 19–40, [doi:10.1007/s11464-012-0262-x](https://doi.org/10.1007/s11464-012-0262-x), [preprint](https://arxiv.org/abs/1110.5689)). Orthogonality of the fixed first factors makes their independent coefficient projections additive. The first slice maximum is one by the global spectral bound, attained using \(e_1\) in the remaining slots. The second slice maximum is exactly the scalar function optimized above, with absolute \(s\) sufficient by symmetry. Thus, for \(0<b<1\), the exact fixed-first-factor class improves the modewise value strictly below the stated threshold and equals it at or above the threshold. This does not imply the threshold is optimal for an arbitrary rotated orthonormal first-factor basis or all mutually orthogonal product pairs. The invocation of Banach's theorem is established prior work.


### Rotated first factors can improve on the fixed-eigenbasis optimum

For the binary quartic \(b=1/2\), choose orthogonal first factors \(u=(e_1+e_2)/\sqrt2,\ w=(e_1-e_2)/\sqrt2\), with repeated remaining factors \(v=(4e_1+e_2)/\sqrt{17}\), \(z=(4e_1-e_2)/\sqrt{17}\), respectively. The corresponding unit products are mutually orthogonal in the first mode. By the matching identity, both absolute contractions equal \((4+b)(16+b)/(17\sqrt{34})\). Their total capture is therefore
\[
\frac{(4+b)^2(16+b)^2}{17^3}\bigg|_{b=1/2}
=\frac{88209}{78608}>\frac{29}{27},
\]
where the right side is the exact fixed-eigenbasis optimum derived above. The inequality can be checked by integer cross multiplication. Thus allowing the first-factor basis to rotate can strictly improve the fixed-eigenbasis class. This explicit pair need not attain the rotated-class or unrestricted optimum; no such optimality is asserted.


### Exact 45-degree fixed-basis quartic optimum

For \(T=(x^2+b y^2)^2\), \(0<b\le1\), fix first factors \((e_1\pm e_2)/\sqrt2\). Slice symmetry (Banach's theorem as above) reduces each remaining ordinary norm to a repeated direction. Reflection exchanges the two slice problems, and replacing the coordinates of the direction by their absolute values maximizes the absolute contraction for the plus slice. With slope \(t\ge0\), the total optimal capture is the maximum of
\[
F_b(t)=\frac{(1+bt)^2(1+bt^2)^2}{(1+t^2)^3}.
\]
The vertical direction is its limit as \(t\to\infty\). The logarithmic derivative divided by 2 has the sign of
\[
p_b(t)=b+(2b-3)t+b(3b-2)t^2-bt^3,
\]
obtained by clearing the positive factors \(1+bt,1+bt^2,1+t^2\). For \(0<b\le2/3\), \(p_b'\) is strictly negative on \(t\ge0\) by its coefficients. For \(2/3<b\le1\), the quadratic derivative has maximum \(2b-3+b(3b-2)^2/3\le-2/3\). Also \(p_b(0)=b>0\) and \(p_b(1)=3b^2-3\le0\). Consequently there is a unique root \(t_*\in(0,1]\) and the exact capture in this fixed rotated basis is \(F_b(t_*)\), with \(t_*=1\) when \(b=1\). This includes the vertical endpoint because the objective decreases strictly after the root. It is an algebraic scalar optimization for a fixed first basis, not the optimum over all rotations or all mutually orthogonal product pairs.


### Arbitrary orthonormal first-factor basis: two-slope reduction

For a binary quartic \(T=(x^2+b y^2)^2,\ 0<b\le1\), allow the first-factor basis to rotate yet require only that this one mode be orthonormal. Sign reflection and permutation of the two first factors permit \(\theta\in[0,\pi/2]\), with basis \(u=(\cos\theta,\sin\theta)\), \(w=(-\sin\theta,\cos\theta)\). By Banach symmetry on each slice, repeated remaining factors attain each independent contraction maximum. Matching gives the magnitude at slope \(t\ge0\) as
\[
f(t)=\frac{(a+d t)(1+b t^2)}{(1+t^2)^{3/2}},
\]
where \(a=\cos\theta,d=b\sin\theta\) for the first slice, and \(a=\sin\theta,d=b\cos\theta\) for the second, choosing the signs of the repeated direction to align the two linear terms. Include \(t=0,\infty\). For interior angles the stationary cubic, after clearing positive factors, is
\[
d+a(2b-3)t+d(3b-2)t^2-abt^3.
\]
When \(b\le2/3\), its coefficients have one sign change and its signs at zero and positive infinity differ, giving exactly one positive root and the global scalar maximum. In the remaining range one can simply enumerate all real positive roots and the endpoints, without assuming uniqueness. At endpoint angles use the previously solved eigenbasis cases.

We can also eliminate the rotation angle analytically. For independent nonnegative slopes \(s,t\) of the two repeated directions set
\[
A=\frac{1+bs^2}{(1+s^2)^{3/2}},\quad B=\frac{1+bt^2}{(1+t^2)^{3/2}},\quad
r=A(1,bs)^\top,\quad q=B(bt,1)^\top .
\]
The capture for fixed slopes and \(h=(\cos\theta,\sin\theta)^\top\) is \(h^\top (rr^\top+qq^\top)h\). The matrix is entrywise nonnegative, so the top Rayleigh quotient has a nonnegative maximizing unit vector (replace any vector by its componentwise absolute value). Maximizing over \(\theta\) therefore gives the largest eigenvalue of this two-by-two matrix. Its value is \((\operatorname{tr}M+\sqrt{(M_{11}-M_{22})^2+4M_{12}^2})/2\) for \(M=rr^\top+qq^\top\). The exact optimum of the class is its maximum over the two slopes, with vertical directions included by limits. This is an exact reduction, not a solved global two-slope maximum or a claim that the 45-degree angle always maximizes it. The class fixes orthogonality in a specified mode and does not impose modewise orthogonality or infer an unrestricted rank-two optimum.


## Nonorthogonal reflected symmetric pair for binary anisotropic quartics

For \(T=(x^2+b y^2)^2,\ 0<b\le1\), restrict to the span of \(v_\pm^{\otimes4}\), \(v_\pm=(1,\pm\sqrt z)/\sqrt{1+z}\), \(z>0\). Both inner products with \(T\) equal \((1+bz)^2/(1+z)^2\); the unit tensor Gram matrix has off-diagonal \(((1-z)/(1+z))^4\). The unique projection coefficients are equal: if the common inner product is \(c\) and Gram off-diagonal \(g\), the coefficient of each power is \(c/(1+g)\). The captured squared norm is
\[
E_b(z)=\frac{2(1+bz)^4}{(1+z)^4+(1-z)^4}
=\frac{(1+bz)^4}{1+6z^2+z^4}.
\]
The derivative sign is the sign of \(b-3z+3bz^2-z^3\), after removing positive factors. Its derivative is \(-3(z^2-2bz+1)\), strictly negative except at the isolated point \(b=z=1\). Hence the stationary root is unique and globally maximizing on the positive axis; it lies in \((0,1]\). For \(b<1\), the equation \(b=(3z+z^3)/(1+3z^2)\) gives
\[
z_*=\tanh\!\left(\frac{\operatorname{arctanh}b}{3}\right),
\]
using the hyperbolic tangent triple-angle identity; for \(b=1\), \(z_*=1\). The endpoints give captures 1 and \(b^4\), strictly less than the interior maximum when \(b>0\); the formula thus determines the infimal error in this reflected family, including its endpoint limits. For \(b=1/2\), the rational choice \(z=1/6\) gives \(28561/24208>17/16\), the modewise-orthogonal optimum. It also exceeds the specific earlier rotated-basis witness \(88209/78608\) (not an upper bound for that class). This is a nonorthogonal symmetric rank-two family with reflection and free coefficients, not a proof that general rank-two approximants have this form. No novelty claim.


### Closed-form reflected pair for every binary even degree

Let \(T=(x^2+b y^2)^m\), \(m\ge1,\ 0\le b\le1\), and set \(d=2m\). The two normalized reflected powers \(v_\pm^{\otimes d}\), \(v_\pm=(1,\pm\sqrt z)/\sqrt{1+z}\), have Gram off-diagonal \(((1-z)/(1+z))^d\) and equal inner product \(((1+bz)/(1+z))^m\) with \(T\). Their projection captures
\[
E(z)=\frac{2(1+bz)^d}{(1+z)^d+(1-z)^d}.
\]
For \(z>0\) the derivative sign, by clearing positive factors, is the sign of
\[
(b-1)(1+z)^{d-1}+(b+1)(1-z)^{d-1}.
\]
If \(0<b<1\), this is strictly decreasing for \(z\ge0\) (differentiate; \(d-2\) is even), positive at zero and negative at one, with unique root
\[
z_*=\tanh\!\left(\frac{\operatorname{arctanh}b}{d-1}\right).
\]
Equivalently, put \(p=(1+b)^{1/(d-1)},q=(1-b)^{1/(d-1)}\). Then \(z_*=(p-q)/(p+q)\). Direct substitution yields the captured optimum
\[
E_*=\left[\frac{(1+b)^{d/(d-1)}+(1-b)^{d/(d-1)}}2\right]^{d-1}.
\]
At \(b=1\) the derivative sign is that of \(1-z\); \(z_*=1,E_*=2\). At \(b=0\) the maximum is the collision limit \(z\to0,E_*=1\), attained by the rank-one target itself if degenerate pairs are permitted. The vertical limit \(z\to\infty\) captures \(b^d\); the horizontal limit captures one. For \(m=1\), the formula reduces to \(1+b^2=\|T\|_F^2\) and gives an exact matrix decomposition. In all cases subtract \(E_*\) from the earlier exact squared Frobenius norm to obtain the reflected-class squared approximation error. This analytically optimizes the reflected symmetric pair (or its closure at a degenerate endpoint); unrestricted rank-two approximation is not asserted.


### Disjoint eigenspace blocks: exact finite matching reduction

For the PSD ellipsoid \(T=(x^\top Dx)^m\), order the eigenvalues \(\lambda_1\ge\cdots\ge\lambda_n\ge0\). Select \(r\le n\) distinct eigenaxes and partition them into singleton blocks and disjoint pairs. Each singleton contributes its unit eigenvector power; each pair contributes two reflected powers in that eigenplane, with optimal coefficients and freely chosen slope. The total number of terms is \(r\), allowing degeneracies or zero coefficients where relevant. Tensor subspaces supported in disjoint eigenaxis blocks are orthogonal, so their projection captures add exactly. By homogeneity and the binary theorem above, a pair with eigenvalues \(a,b\ge0\) captures
\[
\Phi_m(a,b)=\left[\frac{(a+b)^p+|a-b|^p}{2}\right]^{2m-1},\qquad p=\frac{2m}{2m-1}.
\]
A singleton captures \(\lambda^{2m}\). The pair function is nondecreasing in both arguments: for \(a\ge b\), the two derivatives of the inner expression are proportional to \((a+b)^{p-1}\pm(a-b)^{p-1}\), both nonnegative; the other order follows from symmetry. It follows by replacing used eigenaxes with omitted larger ones (preserving their block positions) that an optimum can use the largest \(r\) eigenvalues. Define the excess capture
\[
G_m(a,b)=\Phi_m(a,b)-a^{2m}-b^{2m}.
\]
The exact optimization over any number of disjoint paired blocks therefore reduces to a maximum-weight matching on the \(r\) selected indices with edge weights \(G_m\); unmatched vertices retain singleton powers. If exactly one pair is required, maximize its edge weight. Subtract the resulting total capture from the full norm squared. All terms here remain in the stated disjoint eigenspace block class.

The two largest eigenvalues need not form the best edge. For \(m\ge2\), \(G_m(1,1)=0\), whereas for sufficiently small \(b>0\), \(G_m(1,b)>0\): the binomial expansion of the inner expression at zero gives \(1+\frac{p(p-1)}2 b^2+O(b^4)\), so the gain has positive leading coefficient \( (2m-1)p(p-1)b^2/2\) after subtracting \(b^{2m}\). On spectrum \((1,1,b)\), pairing unequal axes can thus improve the equal largest pair. These formulas give an exact finite reduction within this explicit block class, not the unrestricted best rank-\(r\) approximation.


### No universal adjacent, crossing, or extreme pairing rule

Even for \(m=2\) and four ordered eigenvalues \(a\ge b\ge c\ge d\), none of the three fixed pairing patterns maximizes the matching weight universally. The table gives exact enclosing open integer intervals for the total gains of the adjacent pattern \((a,b),(c,d)\), crossing pattern \((a,c),(b,d)\), and extreme pattern \((a,d),(b,c)\), respectively.

| Eigenvalues | Adjacent | Crossing | Extreme | Unique best |
|---|---:|---:|---:|---|
| 10,9,8,7 | (1070,1071) | (2107,2108) | (1972,1973) | crossing |
| 10,5,2,1 | (1184,1185) | (269,270) | (120,121) | adjacent |
| 10,9,9,8 | (1228,1229) | (1228,1229) | (1243,1244) | extreme |

Here the last spectrum has two equal middle eigenvalues but the extreme matching still has strictly higher gain than the other two. Exact integer certificates use \(S=10^6\), \(U=\lfloor\sqrt[3]{(a+b)^4 S^3}\rfloor\) and \(V=\lfloor\sqrt[3]{(a-b)^4 S^3}\rfloor\). Then \((U+V)^3/(8S^3)-a^4-b^4\) is a lower bound for the pair gain and \((U+V+2)^3/(8S^3)-a^4-b^4\) an upper bound. Summing bounds and comparing integers proves each interval in the table. No floating-point decision is needed. The following verifier reproduces the interval checks.


```javascript
const S=1000000n,D=8n*S**3n;
function cbrt(n){let lo=0n,hi=1n;while(hi**3n<=n)hi*=2n;while(hi-lo>1n){const m=(lo+hi)/2n;if(m**3n<=n)lo=m;else hi=m}return lo}
function pair(a,b){a=BigInt(a);b=BigInt(b);const u=cbrt((a+b)**4n*S**3n),v=cbrt((a-b)**4n*S**3n),base=D*(a**4n+b**4n);return [(u+v)**3n-base,(u+v+2n)**3n-base]}
const patterns=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]];
for(const [x,expected] of [[[10,9,8,7],[1070,2107,1972]],[[10,5,2,1],[1184,269,120]],[[10,9,9,8],[1228,1228,1243]]])for(let k=0;k<3;k++){let lo=0n,hi=0n;for(const [i,j] of patterns[k]){const [a,b]=pair(x[i],x[j]);lo+=a;hi+=b}const e=BigInt(expected[k]);if(!(e*D<lo&&hi<(e+1n)*D))throw Error("interval not certified");}
console.log("All nine gain intervals certified");

```

This excludes the three uniform fixed pairing rules in the stated block class, not every possible structured matching algorithm or any unrestricted tensor approximation claim.


### Strict crossed-flattening obstruction to rank-two approximation

For \(T=(x^2+b y^2)^2\), \(0<b<1\), the \(12\mid34\) flattening is positive semidefinite on the symmetric matrix subspace. Its diagonal-coordinate block is
\[
M=\begin{pmatrix}1&b/3\\ b/3&b^2\end{pmatrix},
\]
with eigenvalues \(\lambda_\pm=(1+b^2\pm\sqrt{(1-b^2)^2+4b^2/9})/2\); its off-diagonal symmetric direction has eigenvalue \(\lambda_0=2b/3\), and the antisymmetric direction has eigenvalue zero. All three positive eigenvalues are nonzero. Since \(\det(M-\lambda_0 I)=-2b(b-1)^2/3<0\), the ordering is \(\lambda_+>\lambda_0>\lambda_-\). The classical best matrix rank-two approximation bound therefore gives squared residual at least \(\lambda_-^2\) for any ordinary tensor of rank or border rank at most two.

Equality is impossible even for real ordinary border rank two. The flattening rank-two truncation is unique by its strict spectral gap, and the corresponding unique tensor is \(Y=T-\lambda_- v\otimes v\), where the two-slot symmetric matricization of \(v\) is diagonal with entries \(v_1,v_2\) of opposite signs, both nonzero (the smaller eigenvector of \(M\)). In the crossed \(13\mid24\) flattening of \(Y\), the rows and columns indexed by \(12,21\) form the block
\[
\begin{pmatrix} b/3 &b/3-\lambda_- v_1v_2\\ b/3-\lambda_-v_1v_2&b/3\end{pmatrix}.
\]
It is nonsingular since \(\lambda_->0\) and \(v_1v_2<0\). This block has zero cross-block entries to the \(11,22\) block (all coordinates with an odd count of either index vanish). The latter has a positive \(11,11\) entry, since it inherits the retained top eigencomponent of \(M\). Thus the crossed flattening has rank at least three, impossible for border rank at most two. Matrix rank conditions remain closed under tensor limits. On a finite-dimensional closed border-rank feasible set the distance is attained (restrict to a bounded sublevel set), so exclusion of the unique equality tensor proves a strict bound, not merely nonattainment for exact rank two.

Combining this with the reflected rank-two upper witness, we obtain for \(0<b<1\)
\[
\lambda_-^2 < \inf_{\operatorname{brank}_{\mathbb R}(Y)\le2}\|T-Y\|_F^2
\ \le\ 1+b^4+\frac{2b^2}{3}-\Phi_2(1,b).
\]
The upper expression uses \(\|T\|_F^2=1+b^4+2b^2/3\), since precisely six mixed entries equal \(b/3\). The same strict lower bound holds for symmetric border rank two as a subset. This does not quantify the positive gap or prove the reflected upper bound is sharp. At \(b=0\), the target is rank one with zero error. At the radial endpoint \(b=1\), the strict flattening gap also follows from the previously derived radial quartic optimum \(2/3>4/9\); the uniqueness argument above deliberately excludes that endpoint.


### Quantitative improvement above the middle-flattening bound

Write \(M\) for the middle flattening and use the ordered singular values \(\sigma_1=\lambda_+,\sigma_2=2b/3,\sigma_3=\lambda_->0,\sigma_4=0\), \(0<b<1\), as above. Let \(P_*\) be the orthogonal projector onto the top two left singular vectors, \(Y_*=P_*M\), and \(g=\sigma_2^2-\sigma_3^2>0\). For any rank-at-most-two matrix \(A\) representing the middle flattening of a real ordinary border-rank-two tensor, choose a rank-two orthogonal projector \(P\) containing its column space. Put \(L=\operatorname{tr}((I-P)P_*)\). Orthogonal decomposition gives
\[
\|M-A\|_F^2=\|(I-P)M\|_F^2+\|PM-A\|_F^2.
\]
Writing the first term in the singular-vector basis shows \(\|(I-P)M\|_F^2-\sigma_3^2\ge gL\): the loss of top-two squared-singular-value mass is at least \(\sigma_2^2L\), and the recovered lower mass is at most \(\sigma_3^2L\), since both projectors have rank two. Hence with \(\delta=\|M-A\|_F^2-\sigma_3^2\) and \(B=\|PM-A\|_F\) we have \(\delta\ge gL+B^2\). Further,
\[
\|PM-Y_*\|_F\le\sigma_1\|P-P_*\|_F=\sigma_1\sqrt{2L}.
\]
The triangle inequality followed by Cauchy–Schwarz with the two budgets yields
\[
\|A-Y_*\|_F \le B+\sigma_1\sqrt{2L}\le
\sqrt{\delta}\sqrt{1+2\sigma_1^2/g}.
\]
Reshaping preserves Frobenius distance. Since the crossed flattening of \(A\) has rank at most two, \(\|A-Y_*\|_F\ge d_\times\), where \(d_\times\) is the matrix Frobenius distance from the crossed flattening of \(Y_*\) to rank at most two. Thus the explicit bound is
\[
\|M-A\|_F^2\ge \sigma_3^2+\frac{d_\times^2}{1+2\sigma_1^2/g}.
\]
For the binary quartic, the earlier crossed block has smaller singular value \(\sigma_3|v_1v_2|\), and the separate diagonal block has operator norm at least the positive entry \((Y_*)_{1111}\). Hence at least three crossed singular values are at least \(\eta=\min\{(Y_*)_{1111},\sigma_3|v_1v_2|\}>0\), giving \(d_\times\ge\eta\). Substituting \(\eta\) makes the lower bound computable entirely from two-by-two spectral quantities. This establishes a positive quantitative margin for \(0<b<1\), not sharpness of the bound or the unrestricted rank-two optimum. At \(b=1\) the middle spectral gap vanishes, so this stability argument is not applicable.


### Sharp weighted projector leakage constant

The preceding stability estimate can be sharpened without approximating the singular spectrum. For an arbitrary real matrix \(M\), write \(\lambda_i=\sigma_i^2\) in its left singular basis, including zeros as needed, and assume \(\lambda_r>\lambda_{r+1}\). Let \(P_*\) be the top-\(r\) left singular projector, \(P\) any rank-\(r\) orthogonal projector, and
\[
D=\|P_*M\|_F^2-\|PM\|_F^2.
\]
Then the sharp bound is
\[
\|(P-P_*)M\|_F^2\le C D,\qquad C=\frac{\lambda_r+\lambda_{r+1}}{\lambda_r-\lambda_{r+1}}.
\]
Indeed in the left singular basis put \(a_i=1-P_{ii}\) for \(i\le r\), \(b_j=P_{jj}\) for \(j>r\). These are nonnegative and have equal sum \(\tau\) by the traces of rank-\(r\) projectors. Since \(P^2=P\), the diagonal of \((P-P_*)^2\) is \(a_i\) on the top indices and \(b_j\) on the others. Thus its \(M\)-weighted squared norm is \(N=\sum_i\lambda_i a_i+\sum_j\lambda_j b_j\), whereas \(D=\sum_i\lambda_i a_i-\sum_j\lambda_j b_j\). For \(\tau>0\) use the coupling \(\mu_{ij}=a_i b_j/\tau\). Then \(N/D\) is a weighted mean of \((\lambda_i+\lambda_j)/(\lambda_i-\lambda_j)\) with nonnegative weights \(\mu_{ij}(\lambda_i-\lambda_j)\), whose sum is \(D>0\). Each ratio is bounded by \(C\) (monotone decreasing in the upper eigenvalue, increasing in the lower one). If \(\tau=0\), both projectors coincide and both sides vanish. Rotating only the two singular directions at indices \(r,r+1\) through any nonzero angle gives equality, establishing sharpness for this projector inequality.

For the ordinary real border-rank-two quartic bound, \(\delta=D+B^2\) exactly by the previous decomposition. Hence \(\|A-Y_*\|_F\le B+\sqrt{CD}\le\sqrt{(1+C)\delta}\). This updates the quantitative crossed bound to
\[
\operatorname{error}^2\ge \sigma_3^2+
\frac{\sigma_2^2-\sigma_3^2}{2\sigma_2^2}\,d_\times^2.
\]
It improves the previous constant and holds for \(0<b<1\). Sharpness of the projector inequality does not establish sharpness of this final tensor approximation lower bound, because the crossed rank restriction is additional. The formula uses standard matrix orthogonal projection and singular value identities; no novelty claim.


### Exact crossed distance from two blocks

For \(0<b<1\), set \(h=b/3,\Delta=\sqrt{(1-b^2)^2+4h^2}\), \(\ell=\lambda_-=(1+b^2-\Delta)/2\). The removed eigencomponent \(\lambda_- vv^\top\) in the middle diagonal block has entries \(\alpha,-\beta,-\beta,\gamma\), where
\[
\alpha=\tfrac{\ell}{2}(1-(1-b^2)/\Delta),\quad
\gamma=\tfrac{\ell}{2}(1+(1-b^2)/\Delta),\quad
\beta=\ell h/\Delta.
\]
The crossed truncation blocks are
\[
D=\begin{pmatrix}1-\alpha&h\\h&b^2-\gamma\end{pmatrix},
\quad O=\begin{pmatrix}h&h+\beta\\h+\beta&h\end{pmatrix}.
\]
The first block is positive definite: the original retained middle diagonal block has positive diagonals, off-diagonal \(h+\beta\) and determinant zero; replacing the off-diagonal by \(h<h+\beta\) increases the determinant strictly. Its eigenvalues are
\[
\mu_\pm=\tfrac12\left[1+b^2-\ell\pm\sqrt{(1-\alpha-b^2+\gamma)^2+4h^2}\right].
\]
The singular values of \(O\) are \(2h+\beta,\beta\). Consequently \(d_\times^2\) is exactly the sum of the two smallest members of \(\{\mu_+^2,\mu_-^2,(2h+\beta)^2,\beta^2\}\), equivalently the minimum over six pairwise sums. This evaluates the improved lower bound \(\ell^2+(4h^2-\ell^2)d_\times^2/(8h^2)\) without deciding the spectral ordering by cases.

For illustration, the resulting bare/sharpened/reflected upper squared-error values, rounded (not certified decimal intervals), are: at \(b=1/4\), \(0.003041546/0.003052220/0.003071772\); at \(b=1/2\), \(0.046066434/0.046698500/0.048365812\); at \(b=3/4\), \(0.201653036/0.205648350/0.236284427\). The algebraic expressions above, not the rounded table, are the rigorous bounds. They remain separate lower and upper bounds rather than an exact unrestricted optimum.


### Asymptotic optimality of the reflected construction near rank one

Let \(b\to0^+\). Denote the bare middle-flattening squared lower bound by \(L_0\), the improved crossed lower bound by \(L_1\), and the reflected squared upper by \(U\). Exact binomial series of the radical and reflected energy give
\[
\lambda_-=\tfrac89 b^2-\tfrac8{81}b^4-\tfrac{56}{729}b^6+O(b^8),\quad
L_0=\tfrac{64}{81}b^4-\tfrac{128}{729}b^6+O(b^8),
\quad U=\tfrac{64}{81}b^4-\tfrac{128}{2187}b^6+O(b^8).
\]
For the crossed correction, \(\beta=\lambda_-h/\Delta=(8/27)b^3+O(b^5)\), and the determinant of its diagonal block is \(2h\beta+\beta^2=(16/81)b^4+O(b^6)\). Since its largest eigenvalue tends to one, \(\mu_-=(16/81)b^4+O(b^6)\). For sufficiently small positive \(b\), the two smallest crossed singular values are \(\mu_-\) and \(\beta\) by their orders, while the remaining two have orders \(1,b\). Therefore \(d_\times^2=(64/729)b^6+O(b^8)\). The improved gap multiplier \((4h^2-\lambda_-^2)/(8h^2)=1/2+O(b^2)\) now yields
\[
L_1=\tfrac{64}{81}b^4-\tfrac{32}{243}b^6+O(b^8),
\qquad U-L_1=\tfrac{160}{2187}b^6+O(b^8).
\]
All displayed series are expansions of analytic algebraic functions near zero, with positive radicands and denominators there after removing the explicit powers of \(b\). The identified singular ordering is for sufficiently small \(b>0\). By squeezing, the true optimal squared error for ordinary real border rank two (also for symmetric border rank two, since the reflected upper is symmetric) is asymptotic to \((64/81)b^4\). In particular the reflected upper witness is asymptotically optimal in relative squared error as \(b\to0^+\); the exact coefficient of \(b^6\) in the unrestricted optimum and exact optimum at nonzero \(b\) remain undetermined. This is an analytic asymptotic theorem, not a numerical fit.


## Classical Fourier diagonalization of the binary radial middle catalecticant

For \(T=(x^2+y^2)^m\), use normalized circle measure \(d\theta/(2\pi)\) and unit directions \(u_\theta=(\cos\theta,\sin\theta)\). The tensor is \(4^m/\binom{2m}m\) times the circle average of \(u_\theta^{\otimes2m}\), as follows from the even-power integral. Its middle flattening acts on \(\mathrm{Sym}^m(\mathbb R^2)\). Complexify with the Hermitian orthonormal vectors \(e_\pm=(e_1\pm i e_2)/\sqrt2\) and normalized symmetric basis \(w_j=\sqrt{\binom mj}\operatorname{sym}(e_+^{\otimes j}\otimes e_-^{\otimes(m-j)})\), \(0\le j\le m\), where \(\operatorname{sym}\) is the average over all slot permutations. The coordinates of \(u_\theta^{\otimes m}\) in this basis are \(2^{-m/2}\sqrt{\binom mj}\) times distinct unit phases with integer frequencies \(m-2j\) (up to simultaneous sign convention). Integrating their Hermitian outer products leaves precisely the diagonal Fourier energies. Consequently the nonzero eigenvalues are
\[
\lambda_j=\frac{2^m\binom mj}{\binom{2m}m},\quad j=0,\ldots,m.
\]
Real eigenvectors can be chosen as real and imaginary combinations of conjugate frequency pairs. On the symmetric subspace the determinant equals \([2^m/\binom{2m}m]^{m+1}\prod_{j=0}^m\binom mj\) and the spectral condition number is \(\binom m{\lfloor m/2\rfloor}\). The full flattening is zero on the orthogonal nonsymmetric subspace. Positive eigenvalues recover the classical rank lower bound \(m+1\); \(m+1\) equally spaced projective powers attain it by cancellation of harmonics of frequencies \(2k,\ 1\le |k|\le m\). This is a direct classical moment and Fourier calculation, not a novelty or unrestricted rank-approximation assertion.


### Classical harmonic spectrum in general dimension

For \(n\ge2\), decompose \(\mathrm{Sym}^m(\mathbb R^n)\), represented by homogeneous degree-\(m\) polynomials, into the orthogonal Fischer summands \(|x|^{2k}\mathcal H_\ell\), with \(\ell=m-2k\), \(0\le k\le\lfloor m/2\rfloor\), and \(\mathcal H_\ell\) the harmonic homogeneous polynomials of degree \(\ell\). The normalized tensor inner product is the polynomial Fischer inner product divided by \(m!\) (monomial squared norm \(\alpha!\) in the Fischer convention). The middle flattening of \(T=\|x\|^{2m}\) is the positive spherical moment operator multiplied by \((n/2)_m/(1/2)_m\).

For a harmonic \(h_\ell\), Gaussian expectation of \(h_\ell^2\) equals its Fischer squared norm: by Wick pairing, contractions inside a harmonic factor vanish, leaving cross pairings alone. Gaussian radial independence then gives
\[
\int_{S^{n-1}}h_\ell(u)^2\,d\sigma(u)
=\frac{\|h_\ell\|_{\mathrm{Fischer}}^2}{2^\ell(n/2)_\ell}.
\]
Multiplication by \(|x|^2\) is adjoint to the Laplacian in the Fischer product, and \(\Delta(|x|^{2j}h_\ell)=4j(\ell+n/2+j-1)|x|^{2j-2}h_\ell\). Thus
\[
\||x|^{2k}h_\ell\|_{\mathrm{Fischer}}^2
=4^k k!(\ell+n/2)_k\|h_\ell\|_{\mathrm{Fischer}}^2.
\]
Different harmonic degrees are orthogonal both in the Fischer decomposition and on the sphere; on the sphere \(|u|=1\). Polarizing the ratio of the two norms and including the moment multiplier yields the exact middle-flattening eigenvalues
\[
\lambda_k=\frac{m!}{2^m(1/2)_m k!}\frac{(n/2)_m}{(n/2)_{m-k}},
\qquad
\operatorname{mult}(\lambda_k)=\binom{n+\ell-1}{\ell}-\binom{n+\ell-3}{\ell-2},
\]
where the second binomial term is zero for \(\ell<2\). All are strictly positive, with determinant given by their product counting multiplicities. The full flattening is zero on the nonsymmetric complement. In dimension one the symmetric space is one-dimensional and its eigenvalue is simply one. For \(n=2\), this formula reproduces the classical Fourier spectrum above, with paired harmonic multiplicities except the central even mode. For \(m=2\), it gives \(2/3\) on traceless symmetric matrices and \((n+2)/3\) on the trace direction. This is a classical harmonic and moment diagonalization; no novelty claim.

### All-cut singular spectra and strongest quartic flattening bound

Take \(a+b=2m,\ a\le b\). In source harmonic degree \(\ell=a-2k\) let \(j=k+(b-a)/2\). The corresponding target component is \(|x|^{2j}\mathcal H_\ell\). With Fischer-unit harmonic \(h\), the two unit tensor polynomials are \(\sqrt{a!/[4^k k!(\ell+n/2)_k]}|x|^{2k}h\) and the analogous expression with \(b,j\). Their spherical pairing uses the same harmonic squared sphere norm \(1/[2^\ell(n/2)_\ell]\) and the moment multiplier \((n/2)_m/(1/2)_m\). Orthogonality of different degrees, and polarization within each degree, yield the exact nonzero singular values
\[
\sigma_\ell=\frac{\sqrt{a!b!}}{2^m(1/2)_m\sqrt{k!j!}}
\frac{(n/2)_m}{\sqrt{(n/2)_{\ell+k}(n/2)_{\ell+j}}},
\]
with multiplicity \(\dim\mathcal H_\ell\). Every cut has full rank on its smaller symmetric source, \(\binom{n+a-1}{a}\), and vanishes on its nonsymmetric source complement. Each cut's squared singular-value tail is an Eckart–Young lower bound for squared error of ordinary or symmetric rank-\(r\) tensor approximations and their closures.

For the middle cut, write \(q_k=\dim\mathcal H_{m-2k}\), \(K=\lfloor m/2\rfloor\), \(R_k=\sum_{j\ge k}q_j=\binom{n+m-2k-1}{m-2k}\), with \(R_{K+1}=0\). Since \(\lambda_k/\lambda_{k-1}=(n/2+m-k)/k>1\) for \(n\ge2\), the exact squared tail for \(R_{k+1}\le r\le R_k\) is \(\sum_{j<k}q_j\lambda_j^2+(R_k-r)\lambda_k^2\). The spectral condition number on the symmetric subspace is \(\binom{n/2+m-1}{K}\) (generalized binomial), and its minimum eigenvalue is \(2^m/\binom{2m}m\). Error smaller than this minimum requires full middle-flattening rank.

The middle cut need not dominate. For radial quartics \(m=2\), the \(1\mid3\) cut has \(n\) singular squares \((n+2)/3\), which also follows directly from the squared norm of a tensor slice. The \(2\mid2\) cut has squared eigenvalues \((n+2)^2/9\) once and \(4/9\) with multiplicity \(N-1,\ N=\binom{n+1}2\). For \(1\le r\le n\), their squared tail difference is
\[
L_{1\mid3}-L_{2\mid2}=\frac{n(n+4)-r(3n+2)}9.
\]
Thus the unbalanced lower bound is stronger exactly when \(r<n(n+4)/(3n+2)\); equality is at the threshold if integral. For \(r\ge n\) its tail is zero and the middle bound is nonnegative. For \(n=2,r=1\) the two squared tails are respectively \(4/3\) and \(8/9\). This establishes the strongest single-cut flattening bound for quartics, not its attainability by tensors. These are direct classical moment and matrix approximation consequences, not novelty claims.

### Exact strongest single-cut profile for radial sextics

For \(T=\|x\|^6\), write \(N_2=\binom{n+1}{2}\), \(N_3=\binom{n+2}{3}\). Direct substitution in the all-cut formula above gives these squared singular values:
- \(1\mid5\): \((n+2)(n+4)/15\), multiplicity \(n\).
- \(2\mid4\): \((n+2)(n+4)^2/75\), multiplicity one; \(8(n+4)/75\), multiplicity \(N_2-1\).
- \(3\mid3\): \((n+4)^2/25\), multiplicity \(n\); \(4/25\), multiplicity \(N_3-n\).

Their total sums are all \(n(n+2)(n+4)/15=\|T\|_F^2\). Let \(C_{ab}(r)\) denote the captured sum of the \(r\) largest squared singular values of cut \(a\mid b\) (zero-value padding after full rank). Its tail is \(\|T\|_F^2-C_{ab}(r)\). For \(1\le r\le n\), \(C_{15}(r)\ge C_{33}(r)\) because \((n+2)(n+4)/15\ge(n+4)^2/25\) for \(n\ge2\); for \(r\ge n\) the \(1\mid5\) tail vanishes. Comparing the remaining cuts gives
\[
75(C_{24}-C_{33})=
\begin{cases}
(n+4)[n(n+6)-(3n+4)r], &1\le r\le n,\\
-2n(n+1)(n+6)+(8n+20)r,&n\le r\le N_2.
\end{cases}
\]
For \(r>N_2\) the \(2\mid4\) tail is zero. Thus the strongest cut is the middle cut below \(r_-=n(n+6)/(3n+4)\), the \(2\mid4\) cut strictly between \(r_-\) and \(r_+=n(n+1)(n+6)/(4n+10)\), and the middle cut above \(r_+\); ties at integral thresholds, and both are zero for \(r\ge N_3\). Here \(1\le r_-<n<r_+<N_2\) for \(n\ge2\). Example \(n=2\): the difference \(C_{24}-C_{33}\) at \(r=1,2,3\) is \(36/75,-24/75,12/75\). These are exact matrix-tail bounds, not statements of tensor attainment or priority.


---

## Source: [radial-even-degree-rank-m-minus-one-regular-approximation.md](radial-even-degree-rank-m-minus-one-regular-approximation.md)

Source blob: `48c7e20a3d335332144692a248da42d9c18778dd`. Original proof text and reproduction code follow.

# Equally spaced rank-(m−1) approximation of binary radial even-degree forms

Group 13 collective research credit. Working paper, December 22, 2026. Part I of the [Group 13 Mathematical Research Collection](README.md). Not externally peer reviewed or novelty-certified.

**Theorem (fixed regular directions).** For every integer m≥3, the radial tensor T=(x²+y²)^m has a real symmetric rank-at-most-(m−1) approximation with relative squared Frobenius error
$$
\frac{4m}{\binom{2m}{m}+4m}.
$$
This is the exact optimum when the directions are fixed to m−1 equally spaced projective axes. **Update:** the m=4 symmetric case is now globally solved in the [exact rank-three radial octic paper](binary-radial-octic-exact-rank-three-approximation.md). The m=5 symmetric case is likewise solved in the [exact rank-four radial decic paper](binary-radial-decic-exact-rank-four-approximation.md). The general unrestricted problem is not settled. This differs from the [solved rank-m problem](radial-even-degree-exact-symmetric-rank-approximation.md).

## Proof

Use the invariant symmetric-tensor norm (sum of squared monomial coefficients divided by degree binomial coefficients). Set N=4^m/C(2m,m), the squared norm of T. Let H=(x²+y²)Re((x+iy)^(2m−2)), the angular frequency 2m−2 component. In normalized complex coordinates this harmonic-times-radial polynomial has two monomials with indices 1 and 2m−1 and coefficients 2^(m−1). Thus ||H||²=2·4^(m−1)/(2m)=4^m/(4m)=K. Different frequencies imply T⊥H.

Let S be the sum of the m−1 pure unit powers at angles jπ/(m−1). On the unit circle expand cos^(2m). For m≥3, the only frequencies surviving the sum are zero and 2m−2. Their coefficients give S=(m−1)(T/N+H/K), since the harmonic frequency coefficient of a pure power is 4m/4^m. The correlations of every pure power with T equal 1. The objective is invariant under cyclic rotation of these fixed directions. Averaging any coefficients over the cyclic rotations preserves equal sum and cannot increase squared error (convexity). Therefore optimizing a common coefficient on S gives the best approximation within the fixed family. Its squared error is N−1/(1/N+1/K)=N²/(N+K), i.e. relative squared N/(N+K)=4m/(C(2m,m)+4m).

## Examples and limits

- m=4, rank3 octic: relative squared error 8/43, absolute squared 1024/1505.
- m=5, rank4 decic: relative squared error 5/68, absolute squared 320/1071.

The middle flattening eigenvalues from the all-degree theorem provide an ordinary (hence symmetric) lower bound for rank-(m−1) closure: both smallest harmonic singular values α=2^m/C(2m,m) must be lost. Squared error is at least 2α², or relative squared at least 2/C(2m,m). It does not generally match the equally spaced upper bound. Finding the optimal unconstrained directions remains distinct from the solved rank-m problem.

For m=3 this upper bound agrees with the earlier symmetric rank-two radial sextic optimum; it does not establish equality at m≥4.

```javascript
const eq=(a,b)=>{if(a!==b)throw Error("rational identity")};
eq(16*43,8*(70+16));eq(20*68,5*(252+20));
eq(128*8*1505,1024*35*43);
eq(256*5*1071,320*63*68);
console.log("Example exact rational identities verified");
```

## Stronger symmetric rank-three approximation lower bound for the radial octic

For T=(x²+y²)⁴, every symmetric real border-rank-at-most-three approximant has squared error at least 256/1225, twice the elementary flattening loss bound128/1225. This historical lower bound was subsequently sharpened to exact optimality in the linked rank-three octic paper. Set α=8/35, the smallest balanced flattening eigenvalue. Let Π be an orthogonal projection onto any two-dimensional kernel plane of the approximant's balanced flattening (rank≤3 on Sym⁴, dimension5). Let H be the projection onto the harmonic two-plane and write t=tr(Π(I−H))∈[0,2]. The target flattening F has eigenvalue α on H and at least4α on its orthogonal complement. For E=F−G, EΠ=FΠ, so ||E||²≥||FΠ||²≥α²(2+15t). This is at least4α² if t≥2/15.

For t≤2/15 take an orthonormal basis q₁,q₂ of the kernel plane. The symmetric tensor S=Sym Σ_i q_i⊗Hq_i satisfies <E,S>=Σ_i (Hq_i)ᵀFq_i=α(2−t). Decompose ΠH=H+(HΠH−H)+(I−H)ΠH. The middle term is negative semidefinite with trace−t, hence Frobenius norm≤t. The last term has squared Frobenius norm tr(HΠ(I−H)ΠH)≤tr(Π(I−H))=t. The harmonic trace tensor S₀=Sym H equals T/8: use the normalized real harmonic cos and sine quartics, whose squared polynomial sum is (x²+y²)^4/8. Its norm squared is (128/35)/64=2/35. Contractivity of full symmetrization gives ||S||≤√(2/35)+t+√t<0.24+0.134+0.366=0.740. Thus Cauchy–Schwarz yields ||E||²>α²(2−2/15)²/(0.740)²>4α². Both branches give the bound 4α²=256/1225; relative squared error at least 2/35. Full tensor symmetry is used in the second contraction, so this improvement does not assert the same bound for nonsymmetric ordinary approximants.

### Sharper harmonic mixed-block estimate

In the complex normalized degree-four monomial basis, H has indices0,4 and the complementary space indices1,2,3. Under symmetrized multiplication each mixed tensor basis product maps to a distinct degree-eight index j or 4+j for j=1,2,3. Its squared scaling is C(4,j)/C(8,j) or C(4,j)/C(8,4+j), at most1/2. Hence the symmetrized mixed block of (I−H)ΠH has norm at most √(t/2), rather than √t; this is a bound on the whole mixed block by orthogonality of distinct monomial indices. For t≤1/5, the prior trace test satisfies ||S||≤√(2/35)+t+√(t/2)<0.24+0.2+0.317=0.757, and numerator≥1.8α, yielding squared error greater than5α². For t≥1/5 the flattening estimate gives at least (2+15t)α²≥5α². Thus the symmetric rank-three squared error is at least **320/1225**, corresponding to relative squared error at least1/14. The regular construction remains at relative squared8/43, so equality is not asserted.

### Further improvement using the full kernel-plane block

For the same octic setup let F=α(I+L) on Sym⁴, with L supported on H^⊥ and L≥3I there. The self-adjoint kernel-plane bound gives
||E||²/α²≥2+2tr(ΠL)+2||LΠ||²−||ΠLΠ||².
Since ||Π restricted to H^⊥||₂²≤tr(Π(I−H))=t, we have ||ΠLΠ||²≤t||LΠ||². For 0.18≤t≤0.3 this yields at least 2+6t+9t(2−t)≥6. For t≥0.3 the simpler flattening inequality ≥2+15t proves at least6. For t≤0.18 the preceding harmonic trace estimate with √(t/2) mixed bound gives ||S||<0.24+0.18+0.3=0.72, while pairing≥1.82α. Its squared ratio exceeds6α². Consequently the symmetric rank-three octic squared error is at least **384/1225**, or relative squared error at least3/35. The upper bound8/43 in relative squared error remains the regular-direction construction, not a matching global certificate.

### Exact harmonic-block norm improves the lower bound

For the same octic kernel plane, set t=tr(Π(I−H)). Diagonalize the two-dimensional harmonic compression HΠH by a rotation of its real harmonic basis. Write its eigenvalues as 1−d₁,1−d₂, with nonnegative deficits summing to t. In the symmetric product S=Sym(ΠH), the harmonic block has scalar contribution (1−t/2)T/8 and trace-free contribution ±(d₁−d₂)(h_c²−h_s²)/2, with normalized harmonic cosine and sine quartics h_c,h_s. The latter square difference has squared norm2, as follows from the two extremal complex normalized monomials of degree eight. These two contributions have angular frequencies zero and eight, respectively. The mixed block has frequencies2,4,6 and is orthogonal to them. By the preceding exact multiplication estimate its squared norm is at most t/2. Therefore
$$
||S||²\le (2/35)(1-t/2)^2+t²/2+t/2.
$$
For 0≤t≤9/25, the denominator bound increases, while the squared numerator α²(2−t)² decreases. At t=9/25 their ratio in units α² is (41/25)²/[(2/35)(41/50)²+(9/25)²/2+9/50], strictly greater than5921/625 (direct rational comparison). For 9/25≤t≤1/2 the full kernel-plane block bound in the preceding section is ≥2+6t+9t(2−t), increasing and at its left endpoint equal to5921/625. For t≥1/2 the simpler bound 2+15t≥19/2 suffices. Consequently the symmetric rank-three octic squared error is at least **378944/765625**, relative squared error at least5921/43750 (about0.13534). The fixed regular upper bound8/43 remains larger. This is not a global optimum claim.

### Kernel planes arising from three real projective directions

A more specific lower bound applies to actual symmetric rank-three approximants and their closure. For any three projective directions, a nonzero real homogeneous cubic q vanishes at those directions (take the product of their perpendicular linear forms, with repetitions allowed). Then the plane of degree-four forms obtained by multiplying q by either linear coordinate is contained in the balanced kernel. For limits of such tensors, normalize q and take a compact subsequence; the multiplication map on a nonzero q is injective, so the limiting two-plane is still contained in the kernel. Let Π project onto this plane.

Use normalized complex monomials and conjugation-symmetric real cubic coefficients with magnitudes (a,b,b,a), a²+b²=1/2. Multiplication by the two unit complex linear coordinate vectors gives a 5×2 coefficient matrix with Hermitian Gram matrix [[n,c],[conj(c),n]], n=5/8, since multiplication scales the squared coefficients by (4−j)/4 or (j+1)/4. Their harmonic projections have Gram a² I₂. Hence tr(ΠH)=2na²/(n²−|c|²). The adjacent coefficient formula for the cross inner product gives |c|≤(√3/2)ab+b²/2≤b/√2 by Cauchy–Schwarz. In particular |c|²≤b²/2≤2n²b². It follows that tr(ΠH)≤1/n=8/5: equivalently 2n²a²≤n²−|c|², which holds by a²=1/2−b². Thus t=tr(Π(I−H))≥2/5. For 2/5≤t≤1, the preceding full block bound 2+6t+9t(2−t) is increasing and is at least254/25. For t≥1 the simpler column bound2+15t≥17 suffices. The squared octic error is therefore ≥α²·254/25, i.e. relative squared at least **127/875**. This improves the earlier universal symmetric lower for rank-three closure, but remains below the regular-direction upper8/43. It uses the special kernel structure of actual three-power decompositions and their limits, not arbitrary symmetric catalecticant-rank-three tensors.

### Largest principal deficit refinement

In the preceding genuine cubic-kernel argument let κ be the largest eigenvalue of the compression of I−H to the kernel plane. The same block bound holds with (2−κ) replacing (2−t) because ||Π restricted to H^⊥||₂²=κ. The exact trace identity gives t−2/5=(2nb²−(8/5)|c|²)/(n²−|c|²)≥144b²/125, using |c|²≤b²/2 and n=5/8. If t≤21/50, then b²≤5/288, |c|≤√(5/576)<3/32, and a²≥139/288. The eigenvalues of the compressed harmonic projection are a²/(n±|c|), so their smaller value is at least (139/288)/(23/32)=139/207>2/3; thus κ≤1/3. With t≥2/5, the strengthened block bound is ≥2+6(2/5)+(5/3)9(2/5)=52/5. For 21/50≤t≤1 the earlier bound 2+6t+9t(2−t) is at least10.4924>52/5, and for t≥1 the column bound is ≥17. The symmetric rank-three closure squared error is therefore at least **3328/6125**, equivalent to relative squared **26/175**. The upper remains8/43, so the exact global optimum is still open.


---

## Source: [radial-even-degree-exact-rank-m-minus-one-approximation.md](radial-even-degree-exact-rank-m-minus-one-approximation.md)

Source blob: `d60e79be13e50e8b0357db7ce9a0d346a7ac1102`. Original proof text and reproduction code follow.

# Exact real symmetric rank-(m−1) approximation of binary radial even-degree tensors

Group 13 collective research credit. Working paper, December 22, 2026. Part I of the [Group 13 Mathematical Research Collection](README.md). No novelty or external review claim.

**Theorem.** For every integer \(m\ge5\), the exact squared relative Frobenius distance from \(T=(x^2+y^2)^m\) to real symmetric rank at most \(m-1\), including its closure, is
\[
\frac{4m}{\binom{2m}{m}+4m}.
\]
The equally spaced projective directions attain it. The same formula holds at \(m=4\) by the [separate octic proof](binary-radial-octic-exact-rank-three-approximation.md). The present proof removes the fixed-direction restriction of the [regular construction](radial-even-degree-rank-m-minus-one-regular-approximation.md). It is not a result about general ordinary nonsymmetric rank.

## Proof

Set \(n=m-1,\ N=2m=2n+2\) and use complex orthonormal coordinates \(u=(x+iy)/\sqrt2,\ \bar u=(x-iy)/\sqrt2\). In the degree-\(N\) symmetric Frobenius norm, distinct monomials \(u^{N-j}\bar u^j\) are orthogonal with squared norm \(1/\binom Nj\). The radial target is \(T=2^m u^m\bar u^m\).

Given a sum \(X\) of at most \(n\) real symmetric pure powers, choose a nonzero real homogeneous polynomial \(q\) of degree \(n\) vanishing on its projective directions. Such a polynomial exists as a product of perpendicular real linear factors, with additional factors as necessary. Expand it as
\[
q=\sum_{i=0}^n a_i u^{n-i}\bar u^i,\qquad a_{n-i}=\overline{a_i}.
\]
Rescale it so \(\sum |a_i|^2=1\); write \(x_i=|a_i|^2\), and \(c_k=\sum_{i+j=k}a_i a_j\), the coefficients of \(q^2\). Thus \(x_i=x_{n-i}\), \(c_{2n-k}=\overline{c_k}\), and \(c_n=1\).

The real test tensor \(V=q^2u\bar u\) annihilates \(X\) by evaluation. Its squared norm and radial contraction are
\[
D=\frac1{\binom Nm}+2\sum_{k=0}^{n-1}\frac{|c_k|^2}{\binom N{k+1}},\qquad
\langle T,V\rangle=\frac{2^m}{\binom Nm}.
\]
For \(k=0\), the corresponding contribution to the noncentral portion of \(D\) is \(2x_0^2/N\). For \(1\le k\le n-1\), Cauchy–Schwarz bounds
\[
|c_k|^2\le(k+1)\sum_{i+j=k}x_i x_j.
\]
For \(2\le j\le n\) we have
\[
\frac j{\binom Nj}\le \frac2{\binom N2}=\frac4{N(N-1)}<\frac1{2N},
\]
because \(j/\binom Nj\) decreases for \(1\le j\le n\): its consecutive ratio is \((j+1)^2/[j(N-j)]<1\) for \(j<n\), as \(j(N-j)-(j+1)^2=2j(n-j)-1>0\). The last strict inequality uses \(N\ge10\).

The reflection \(i\mapsto n-i,\ j\mapsto n-j\) exchanges the pair sums below and above \(n\). Their central sum is \(\sum_i x_i^2\). Hence
\[
2\sum_{k=1}^{n-1}\sum_{i+j=k}x_i x_j
=1-\sum_i x_i^2-2x_0^2\le1-4x_0^2.
\]
Combining these estimates yields
\[
D\le \frac1{\binom Nm}+\frac{2x_0^2}{N}+\frac{1-4x_0^2}{2N}
=\frac1{\binom Nm}+\frac1{2N}.
\]
For equality one needs \(x_0=1/2\): otherwise the strictly better coefficient bound applies when the noncentral sum is positive, or the last inequality is strict. Thus a sharp annihilator is harmonic (only its two extreme coefficients survive).

By Cauchy–Schwarz,
\[
\frac{\|T-X\|^2}{\|T\|^2}\ge
\frac{|\langle T,V\rangle|^2}{D\|T\|^2}
\ge\frac1{1+\binom Nm/(2N)}.
\]
Continuity passes the uniform lower bound to the closure. The regular-direction construction in the antecedent paper attains exactly this bound for \(m\ge3\), with \(m-1\) equally spaced projective axes. Therefore this is the exact symmetric optimum for all \(m\ge5\).

## Arithmetic and interpretation

For \(m=5,6,7,8\) the respective values are \(5/68,\,2/79,\,7/865,\,16/6451\). The simple coefficient-convolution argument explains why cancellation of the noncentral harmonics is optimal in this family; it does not assert a rank formula for unrelated tensors, or an improved matrix multiplication exponent. 


# Part II. Geometric tensor decomposition and frames

---

## Source: [s4-constant-fifteen-sign-class-2026-12-22.md](s4-constant-fifteen-sign-class-2026-12-22.md)

Source blob: `2dfb05a3fe5f1249763cd2385575fa48844d3b63`. Original proof text and reproduction code follow.

# Nonexistence of a constant-weight fifteen-node sign class in a 21-node spherical 4-design on S^4

Group 13 collective credit. Working theorem, December 22, 2026. This excludes a restricted family, not all 21-node designs or all positive 22-term radial quartic decompositions. No novelty claim or external peer review.

Let n_i be 21 distinct unit vectors in R^5 and α_i>0 weights summing to 1, with exact uniform spherical moments through degree 4. The degree<=2 polynomial evaluation map on S^4 has dimension20; choose an orthonormal real basis w.r.t. normalized sphere measure. E_{ij}=sqrt(α_i) p_j(n_i). Exactness implies E^T E=I_20. Thus EE^T=I_21-vv^T for a real unit vector v. The degree<=2 reproducing kernel is K(c)=(35c²+10c−5)/2: the constant piece is 1, linear piece 5c, and traceless quadratic piece (35c²−7)/2. In particular K(1)=20, so 20α_i=1−v_i². For i≠j, sqrt(α_i α_j) K(n_i·n_j)=−v_i v_j.

Assume 15 of the nodes have nonzero defects v_i of the same sign and equal weight. Their squared defects t are equal, with 0<t<=1/15. Their pairwise overlaps are among roots a>b of K(c)=−20t/(1−t), with a+b=−2/7, a−b=(2/35)sqrt(200−1400t/(1−t)). Their 15×15 Gram H=(1−b)I+(a−b)A+bJ, where A is a symmetric zero-diagonal 0/1 adjacency matrix selecting the larger overlap, J all ones. Since rank H<=5, ker H intersect 1^perp has dim>=9. Consequently A has eigenvalue −k=−(1−b)/(a−b) of multiplicity>=9. As A integral, an irrational algebraic eigenvalue would have a conjugate with same multiplicity, impossible in dimension15. Thus k integer. From t in (0,1/15] we have 1<k=1/2+8/[7(a−b)]<3, hence k=2. Solve with a+b=−2/7: a=5/21,b=−11/21, and t=1/64.

Lift each of the 15 nodes to m_i=(1/sqrt8, sqrt(7/8)n_i) in R^6. Distinct offdiagonal inner products now ±1/3. Let G be their Gram, S=3G−3I (integral Seidel matrix), B=S+3I=3G. Trace G=15 and ||G||_F²=15+210/9=115/3, so rank G>=225/(115/3)>5, hence exactly6. S has eigenvalue −3 of multiplicity9 and remaining eigenvalues λ_1,...,λ_6. Trace S=0, trace S²=210 give sum λ_i=27, sum λ_i²=129. Define μ_i=λ_i−4. Then sum μ_i=3, sum μ_i²=9, and by Cauchy on other five roots (3−μ_i)²<=5(9−μ_i²), hence −2<=μ_i<=3.

The residual monic F(x)=prod_i(x−μ_i)=x^6−3x^5+c3 x^3+c4 x²+c5 x+c6 is integral: the full integer characteristic polynomial factors by the monic (x+3)^9, and shifting variable preserves integer coefficients. Its x^4 coefficient vanishes from (sum μ)^2−sum μ²=0. By Maclaurin on absolute values, sum |μ|<=sqrt54<8 gives safe integer bounds |c3|<=47,|c4|<=47,|c5|<=25,|c6|<=5. Since B has all odd entries, B mod2=J, so subtracting one row from each other row of every principal j×j submatrix shows determinant divisible by2^(j−1). Thus coefficient of x^(6−j) in F(x−7) divisible by2^(j−1). Exact triangular enumeration yields234 candidate F. Exact Sturm counts on [-2,3] including endpoints and multiplicities give precisely two: (x+1)^2(x−1)^3(x−2) and (x+2)(x−1)^5. This finite result was independently replayed. Therefore B spectrum either {0×9,6×2,8×3,9} or {0×9,5,8×5}.

Case 1: Q=B(B−6I)(B−8I) integral rank-one PSD with trace27. Since B≡J mod2, Q≡J³=J mod2 (15 odd), all 15 diagonals positive odd. Sum27<45 implies one diagonal Q_ii=1. Rank-one 2×2 minors give Q_jj=Q_ij², each an odd square ≡1 mod8. Thus trace Q≡15≡7 mod8, contradicting27≡3 mod8.

Case 2: B^+=(129B−13B²)/1600, verified by eigenvalues 0,5,8. Let M be 15×6 matrix of lifted rows; rank6, Me0=1/sqrt8 * 1. Hence 1^T G^+1=8 because M^T(MM^T)^+M=I_6. As G=B/3, this implies 3*1^T(129B−13B²)1=12800, impossible mod3 since B is integral.

Both cases impossible. Thus a 21-node weighted spherical 4-design on S^4 cannot have 15 equal weights with nonzero defects of the same sign. In particular, in the one-zero-defect positive 22-term radial-quartic lift, a 6:15 sign split with constant weights on its 15-node side is excluded. This does not settle nonconstant-weight configurations.

Exact finite verifier (Python, portable; same integer pseudo-remainder Sturm method as independently executed JS):
```python
from math import comb,gcd
from functools import reduce
def trim(a):
    a=list(a)
    while a and a[-1]==0:a.pop()
    return a
def deriv(a):return trim([i*a[i] for i in range(1,len(a))])
def prim(a):
    a=trim(a)
    d=reduce(gcd,a,0)
    return [x//d for x in a] if d else a
def rem(a,b):
    a=list(a)
    lc=b[-1]; m=abs(lc); sg=1 if lc>0 else -1
    while a and len(a)>=len(b):
        d=len(a)-len(b); t=a[-1]*sg
        a=[x*m for x in a]
        for i,x in enumerate(b):a[i+d]-=t*x
        a=prim(a)
    return a
def ev(a,x):
    z=0
    for c in reversed(a):z=z*x+c
    return z
def sign_at(a,x,side):
    k=0
    while a:
        v=ev(a,x)
        if v:return (1 if v>0 else -1)*(side**k)
        a=deriv(a); k+=1
    return 0
def variations(s):
    s=[v for v in s if v]
    return sum(a!=b for a,b in zip(s,s[1:]))
def count(a):
    if len(a)<=1:return 0
    b=deriv(a); seq=[a,b]
    while b:
        c=[-x for x in rem(a,b)]
        if not c:break
        seq.append(c); a,b=b,c
    f=seq[0]
    n=variations([sign_at(q,-2,1) for q in seq])-variations([sign_at(q,3,-1) for q in seq])
    n+=int(ev(f,-2)==0)+int(ev(f,3)==0)
    return n+(count(b) if len(b)>1 else 0)
def coeff(a,k):return sum(a[i]*comb(i,k)*(-7)**(i-k) for i in range(k,7))
n=0; survivors=[]
for c3 in range(-47,48):
    a=[0,0,0,c3,0,-3,1]
    if coeff(a,3)%4:continue
    for c4 in range(-47,48):
        a[2]=c4
        if coeff(a,2)%8:continue
        for c5 in range(-25,26):
            a[1]=c5
            if coeff(a,1)%16:continue
            for c6 in range(-5,6):
                a[0]=c6
                if coeff(a,0)%32:continue
                n+=1
                if count(a)==6:survivors.append(a[:])
assert n==234
assert survivors==[[2,-3,-3,6,0,-3,1],[-2,9,-15,10,0,-3,1]] or sorted(survivors)==sorted([[2,-3,-3,6,0,-3,1],[-2,9,-15,10,0,-3,1]])
print("Exact spectral sieve passed")
```
Python verifier supplied for portability, not separately executed in Python. The equivalent BigInt integer implementation executed independently twice. Both algebraic spectrum exclusions are exact.

---

## Source: [s4-21-node-strict-covering-height-2026-12-22.md](s4-21-node-strict-covering-height-2026-12-22.md)

Source blob: `2c1a05e89bc08663deb207f1a8d7740a74bb9294`. Original proof text and reproduction code follow.

# Strict covering-height bound for positive weighted 21-node spherical 4-designs on S^4

Group 13 collective credit, 2026-12-22. Working proof, not external peer review. This is a necessary geometric restriction, not a nonexistence proof.

**Theorem.** For every unit direction e, a positive weighted spherical 4-design consisting of 21 nodes n_i on the unit sphere in R^5 has max_i <e,n_i> > (1+sqrt(8))/7.

**Evaluation identities.** Normalize weights α_i>0, sum 1. Let V be real polynomial restrictions of degree ≤2 on S^4, dimension20 (1+5+14). Choose orthonormal basis relative to normalized spherical measure. The kernel is K(t)=(35t²+10t−5)/2: using the degree0,1,2 kernels 1,5t,(35t²−7)/2. The weighted evaluation matrix E has orthonormal columns by degree4 exactness. Thus EEᵀ=I−vvᵀ for a unit vector v in R21, with α_i K(1)=20α_i=1−v_i², in particular α_i≤1/20. For distinct indices i,j, sqrt(α_iα_j)K(<n_i,n_j>)=−v_iv_j. These equations hold even if nodes coincide.

If nodes coincide, merge them. The merged count is at least20 by rank. If exactly20, orthogonal evaluation forces all weights1/20, offdiagonal K=0, so each distinct overlap is (-1±sqrt(8))/7. From the zero centroid, for each node the sum of its19 overlaps is −1, which would mean −19+sqrt(8)·integer=−7, impossible. Thus original nodes distinct.

**Maximum height.** Put z=<e,n>, a=(1+sqrt(8))/7, b=(1−sqrt(8))/7. Suppose every node has z≤a. The degree4 polynomial P(z)=(z−a)(z+1)(z−b)^2 is nonpositive at every node, and spherical integral is zero. To see this compute unit-sphere moments E[z]=E[z³]=0,E[z²]=1/5,E[z⁴]=3/35, and use a+b=2/7, ab=−1/7; explicitly E[P]=3/35+ (b²−2b(1−a)−a)/5−a b²=0. Exactness forces every node to one of heights −1,b,a. All three occur because otherwise the square of the polynomial vanishing on the occupied one or two levels has degree≤4 and positive integral but zero discrete expectation.

The pole weight is L=E[(z−a)(z−b)]/((-1−a)(-1−b))=(1/5−1/7)/(8/7)=1/20. Let A,B be the total weights of upper and lower layers. A+B=19/20, aA+bB=1/20. Then B=19/40+3sqrt(2)/40>11/20 (since sqrt(2)>1). With each weight ≤1/20 the lower layer has ≥12 nodes.

**Upper layer.** Each nonpolar layer is a weighted spherical 3-design on S³ after dividing the tangential coordinates p by their common length. For linear and cubic tangent monomials multiply by z−other height (degree≤4), then use odd-integral symmetry to isolate moment zero. For quadratics same multiplication isolates isotropic covariance, by rotational symmetry in tangent coordinates and positive mass. Normalize within layer; covariance is I_4/4 because all tangent unit vectors have trace1. The dimension of evaluation linear forms is4; orthogonal to all quadratic evaluations by zero third moments. Quadratic evaluation rank≥4: choose four independent directions and their squares are independent by invertible basis change. Hence ≥8 nodes. Because lower needs≥12 and pole one, upper exactly8.

An eight-node positive 3-design in R4 is a cross-polytope with equal within-layer weights. Indeed, linear and quadratic eval ranks are both4. In basis of four independent nodes the squares span the diagonal matrices. All other squares are diagonal, so every node lies on a basis line. Zero centroid forces a positive pair on each of four lines. Distinct nodes yield exactly the antipodes, equal weight in each pair. Isotropic covariance gives a square matrix of weighted basis vectors with product (1/4)I, so axes orthogonal and weights all1/8 within layer.

**Contradiction.** All eight actual weights equal A/8, hence absolute v_i equal. Write h=a²=(9+2sqrt(8))/49. Orthogonal upper normal directions have full overlaps h. Opposite tangent directions have overlaps 2h−1. K(h)≠0: h>(−1+sqrt(8))/7 by direct substitution. If upper defects vanish, orthogonal K(h)=0 contradiction. Otherwise all cross-pair defect products are the same nonzero value (from constant weights and K(h)). In each antipodal pair signs agree (compare products with a third node). Across four pairs all signs agree because three cross products form a triangle and all equal nonzero. Thus all eight defects identical. Opposite-pair and cross-pair kernels must match, i.e. K(2h−1)=K(h). The difference factors as (h−1)(35(3h−1)+10)/2; thus h=1 or5/21, neither h=(9+2sqrt(8))/49. Contradiction.

This shorter layer-mass argument obviates the earlier detailed 9- and 10-node 3-design classifications. It also corrects and supersedes the prior invalid pole-weight/overlap argument. QED.

---

## Source: [five-planar-frame-mass-restrictions.md](five-planar-frame-mass-restrictions.md)

Source blob: `819ff4fce12c7c92469aff29d50cb436fa69d392`. Original proof text and reproduction code follow.

# Angle-free mass restrictions for five planar frame vectors after two erasures

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed; no novelty claim. Necessary conditions only, not an optimal frame theorem.

Let five planar unit directions u_i have nonnegative weights w_i of sum A>0. Suppose that for every triple J of indices the frame operator Σ_{i∈J} w_i u_i u_iᵀ has smallest eigenvalue at least A/7. Normalize A=1 and put b=1/7.

**Theorem.** Every selected pair has combined weight s≥(3√3−2)/14. Moreover if the lighter selected weight a≤9/100, then s>241/1000.

## Pair determinant bound

A pair of total weight s has frame eigenvalues (s+r)/2 and (s−r)/2, where r=|w_i exp(2iθ_i)+w_j exp(2iθ_j)|≤s, and θ denotes the projective angle. If s≥2b both conclusions are immediate. Otherwise set d=2b−s>0, α=(r−d)/2, β=(r+d)/2 and R=1−s.

The pair frame minus bI is diag(α,−β) in its eigenbasis. Every completion with one of the other three vectors must yield a positive semidefinite matrix. If α<0, a rank-one update cannot remove two negative directions. If α=0, the determinant after adding a vector of weight m with major-axis energy u is −βu; hence all three completion vectors have u=0, inconsistent with the hypothesis on their own triple. Thus α>0 and r>0. Set k=α/r∈(0,1/2).

The determinant after a completion is α(m−β)−ru, so u≤k(m−β). In particular m≥β. By the hypothesis on the other three vectors as a triple, their summed major-axis energy U≥b. Summing the caps yields b≤k(R−3β). Multiplication by 4r and rearrangement gives
```
-3r²+(10/7−2s)r−(2/7−s)(8/7+s)≥0.
```
The discriminant must be nonnegative; it is 16s²+32s/7−92/49. Its nonnegative root is (3√3−2)/14>0.228, proving the first condition.

## A common-middle cone inequality

Suppose a<b and set e=b−a>0. In projective angle coordinates centered on the minor axis of the selected pair, a completion vector of weight m lies within half-angle θ(m)=arcsin √[k(1−β/m)]<π/4, by its major-axis energy cap. The function θ is concave for m≥β: the map √(1−β/m) is concave and increasing, and direct differentiation gives θ'(m)=√k β/[2m√((m−β)((1−k)m+kβ))], decreasing on m>β. Continuity handles endpoints.

For two completion vectors of total weight S, their smallest frame eigenvalue must be at least e. Indeed adding the selected vector of weight a can increase the Rayleigh quotient in any direction by at most a. If their projective angular separation g∈[0,π/2], their smallest eigenvalue is at most S sin²(g/2): the modulus of their doubled-angle resultant is at least S cos g (the minimum for fixed S occurs for equal weights). Thus g≥f(S)=2 arcsin √(e/S), with S≥2e. The function f is convex on this interval, since f'(S)=−√e/[S√(S−e)] is increasing.

Order the three completion directions along the common minor-axis cone. Since its total width is less than π/2, ordinary angular differences in it equal projective distances. Denote the middle vector's weight by m, the outer weights by l,n. The two adjacent gaps have sum at least f(l+m)+f(m+n)≥2 f((R+m)/2). The available span is at most θ(l)+θ(n)≤2 θ((R−m)/2). Therefore f((R+m)/2)≤θ((R−m)/2). Both sides are within [0,π/2], so monotonicity of sin² gives
```
k(1−2β/(R−m)) ≥ 8e/(R+m) (1−2e/(R+m)).
```
Write V=R−m and Q=R+m=2R−V. We have V≥2β and Q≥4e from the individual pair mass bounds. Multiply by Q²/(Q−2e) to obtain
8e≤k(1−2β/V)Q²/(Q−2e).
Since Q≥4e, Q²/(Q−2e)≤Q+4e. With C=2R+4e, the resulting right side is k(1−2β/V)(C−V). By AM–GM, V+2βC/V≥2√(2βC), yielding
```
8e ≤ k(√(2R+4e)−√(2β))².
```

## Rational exclusion s≤241/1000

Assume a≤9/100, so e≥37/700=e₀. As r≤s, k≤1−b/s and β≥2b−s. The preceding inequality implies
8≤(1−b/s)(√(4+2R/e)−√(2(2b−s)/e))².
This upper bound is largest, for fixed s, at e=e₀. To verify monotonicity, let x=1/e, C₀=2R and D₀=2(2b−s). The difference √(4+C₀x)−√(D₀x) is positive and increases in x provided C₀(C₀−D₀)>4D₀e. Here s<2/7 implies C₀>10/7 and s>0.228 implies 0<D₀<2/7; also e≤b. These bounds give the strict inequality. Hence it suffices to compare
```
8e₀ ≤ (1−b/s)(√(2(1−s)+4e₀)−√(2(2b−s)))².
```
The right side increases for s∈((3√3−2)/14,241/1000]: the prefactor increases, and the positive radical difference increases because both radicands have derivative −2 and the smaller square root has the larger derivative magnitude. At s=241/1000, exact rational comparisons give
- 1−b/s < 408/1000;
- 2(1−s)+4e₀ < (1316/1000)²;
- 2(2b−s) > (299/1000)².

Consequently the right side is strictly below (408/1000)(1017/1000)²=421989912/10⁹<74/175=8e₀, a contradiction. This proves s>241/1000.

Restoring A by homogeneity proves the stated mass restrictions. These conditions rule out entire ranges of weights independently of the angles but do not determine the maximum surviving triple eigenvalue.

## Exact endpoint checks (JavaScript)

```javascript
const s=241n, N=1000n, en=37n, ed=700n;
if (!(1000n*(7n*s-N) < 408n*7n*s)) throw Error("prefactor");
if (!((2n*(N-s)*ed+4n*en*N)*N < 1316n**2n*ed)) throw Error("first radical");
if (!(2n*(2n*N-7n*s)*N > 299n**2n*7n)) throw Error("second radical");
if (!(408n*1017n**2n*175n < 74n*1000n**3n)) throw Error("final bound");
console.log("All rational endpoint comparisons passed.");
```

## Additional exact mass bands

The same monotonic argument yields two further rational cutoffs. For selected lighter weight a≤86/1000, use endpoint s=246/1000; then e₀=1/7−86/1000, k<420/1000, first radical <1318/1000, second radical >281/1000. The resulting upper bound is below 8e₀. Thus s>246/1000. For a≤95/1000, use s=233/1000 with e₀=1/7−95/1000, k<387/1000, first radical <1314/1000, second >324/1000; again the upper bound is below 8e₀. Thus s>233/1000. In particular, for the two smallest normalized weights a₁≤a₂, the cutoff pairs (a₁ upper bound, a₂ strict lower bound) are (0.086,0.160), (0.090,0.151), (0.095,0.138). None is a sufficiency claim.

Exact checks for the two added bands:
```javascript
for(const [a,s,k,hi,lo] of [[86n,246n,420n,1318n,281n],[95n,233n,387n,1314n,324n]]){
 const N=1000n,eNum=N-7n*a,eDen=7n*N;
 if(!(N*(7n*s-N)<k*7n*s))throw Error("prefactor");
 if(!((2n*(N-s)*eDen+4n*eNum*N)*N<hi*hi*eDen))throw Error("first radical");
 if(!(2n*(2n*N-7n*s)*N>lo*lo*7n))throw Error("second radical");
 if(!(k*(hi-lo)**2n*eDen<8n*eNum*N**3n))throw Error("final bound");
}
console.log("Both additional bands pass.");
```

## Largest-weight cap from four-vector leverage

A further necessary condition couples the smallest and largest normalized weights a and L. Delete a largest-weight vector, leaving four vectors of frame matrix H and total weight B=1−L. The original hypothesis implies H−w_i u_i u_iᵀ≥bI for each remaining index i. Let M=H−bI. This is positive definite: if z≠0 were in its kernel, each inequality would give w_i(u_iᵀz)²=0, so zᵀHz=0, contradicting Hz=bz. The rank-one inequalities imply the four leverage quantities ℓ_i=w_i u_iᵀM⁻¹u_i≤1 (conjugate by M⁻¹/²). Write the eigenvalues of M as β±d with β=B/2−b and 0≤d<β. Their sum is
```
Σ ℓ_i = tr(M⁻¹H) = 2+2bβ/(β²−d²) ≤4.
```
This entails β≥b since β²−d²≤β². If the lightest vector is among these four (choose a distinct largest index, including the all-equal case), its leverage is at most a/(β−d). The other three contribute at most 3. Therefore
```
2bβ ≤ β²−d²+a(β+d) ≤ (β+a/2)²,
```
where the second inequality completes the square in d. For a<b, the roots of the resulting quadratic in β are b−a/2±√(b(b−a)). The smaller root is strictly less than b. As β≥b, we require β≥b−a/2+√(b(b−a)). Restoring L gives
```
L ≤ 1−4b+a−2√(b(b−a)),  a<b.
```
The right side increases with a. At a≤9/100 this gives L<345/1000 (the upper bound at 9/100 is about 0.3447782). For exact comparison, 3/7+9/100−345/1000=1215/7000 is positive and its square is less than 4×37/4900. Thus the heaviest vector has mass strictly below 0.345A whenever the lightest has mass at most 0.09A. This is separate from the pair-mass restriction and also uses no reflection symmetry.

## A joint light-pair and heaviest-weight bound

With the same positive definite four-vector matrix M and β,d as above, select any ℓ surviving vectors of total weight M₀. Their summed leverages are at most M₀/(β−d); the other 4−ℓ each contribute at most one. Combining this with the exact total leverage expression gives
```
2bβ ≤ (2−ℓ)(β²−d²)+M₀(β+d).
```
For ℓ=2, writing S=M₀, this yields S≥2bβ/(β+d). The all-four leverage cap also gives β²−d²≥bβ, so
```
S ≥ 2b/(1+√(1−b/β)).
```
Delete a heaviest slice and choose the two lightest of the remaining four. In the benchmark b=1/7, if L≥0.42, then β≤103/700, and the lower bound is at least (2/7)/(1+√(3/103))>0.244. The strict comparison follows by squaring the positive inequality √(3/103)<(2/7)/(244/1000)−1; equivalently 3×427²<103×73². Thus L≥0.42 together with a sum of the two lightest weights≤0.244 is impossible. This is a joint necessary restriction rather than a global characterization.


---

## Source: [r5-hypercube-four-term-completion-obstruction.md](r5-hypercube-four-term-completion-obstruction.md)

Source blob: `ee522e4b4e6c9daa66b2a0dddf35247a9f70d615`. Original proof text and reproduction code follow.

# Obstruction to four-term completion of sixteen hypercube lines in the five-dimensional radial quartic

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed. This excludes a specified hypercube-base construction even with signed or nonsymmetric real completion terms, not arbitrary rank twenty.

Let T be the symmetric order-four tensor of (x₁²+...+x₅²)². Its middle flattening on symmetric matrices, with Frobenius inner product, is A(X)=(2X+tr(X)I)/3. Indeed the entries are (δ_ij δ_kl+δ_ik δ_jl+δ_il δ_jk)/3. For any unit vector u, the middle flattening of its fourth power is the rank-one operator X↦⟨uuᵀ,X⟩ uuᵀ.

Consider the sixteen projective hypercube lines represented by u=(±1,...,±1)/√5 modulo an overall sign, with arbitrary real weights c_i, and set W=Σ c_i. All uuᵀ have the same diagonal part I/5. Consequently the compression of the residual flattening B=A−Σ c_i (u_i u_iᵀ)⊗(u_i u_iᵀ) to the five-dimensional diagonal subspace is exactly
```
D = (2/3) I₅ + (1/3−W/25) J₅,
```
where J₅ is the all-ones matrix. This has four eigenvalues 2/3 and one eigenvalue 7/3−W/5. If the residual is expressible by at most four fourth powers, its rank is at most four. This forces W=35/3. The same necessity holds even for four arbitrary nonsymmetric product tensors: each contributes rank at most one to the full middle flattening, and compression cannot increase rank.

When W=35/3, D has rank four and its kernel is spanned by I. For a symmetric residual with rank at most four, B(I)=0. To see this, select four diagonal vectors spanning the nonzero eigenspace of D. Their B-images are linearly independent, since the projections onto the diagonal space are independent. They span im B. As the diagonal projection of B(I) is D(I)=0, independence shows B(I)=0. Equivalently the entire residual is orthogonal to the identity in either middle slot. In particular it cannot be the sum of at most four positive-weight unit fourth powers: contracting such a sum with I gives a positive semidefinite nonzero sum of uuᵀ, whose trace is strictly positive, whereas B(I)=0. The residual is nonzero since D has rank four.

In fact the exceptional case also excludes every ordinary four-term real completion. Regard B as a symmetric operator on the full matrix space, whose image lies in the symmetric matrices because the residual tensor is fully symmetric. The same rank-compression argument gives B(I)=0, so self-adjointness implies ⟨I,B(X)⟩=⟨B(I),X⟩=0: every matrix in its image is traceless and symmetric. If a four-term ordinary product decomposition existed, its middle flattening would be a sum of four outer products of nonzero rank-one matrices. Since rank B≥4 from D, those four left grouped product matrices must be independent and span the image of B. But a nonzero real rank-one symmetric matrix is a nonzero scalar multiple of uuᵀ, and its trace cannot vanish. This is a contradiction. Signed symmetric fourth powers are in particular excluded. Therefore the sixteen fixed hypercube lines with arbitrary real weights require at least five additional real ordinary product terms. At W=25/3 the rank-five compression gives the simpler immediate exclusion. Unrestricted rank twenty remains open.

For checking the constants, represent each hypercube line by its unit vector. Its pure monomial coefficient is c_i/25 and its mixed x_j²x_k² coefficient is 6c_i/25. The target mixed coefficient 2 requires W=25/3 if the extra terms have no mixed contributions. For that total the pure coefficients furnished by the cube are only 1/3, leaving 2/3 on each axis. The proof above avoids assuming equal weights or assuming the extra terms cannot affect mixed monomials.

## Distinct 20-term pair-supported family obstruction

Consider two terms per unordered coordinate pair, of the form (a x_i + b x_j)^4 and (a x_i - b x_j)^4, with real weights and arbitrary nonzero real a,b depending on the pair. Matching the odd monomials x_i^3 x_j forces the weights equal within each pair; no other pair contributes to these monomials. Matching the coefficient 2 of x_i^2 x_j^2 then forces their common weight c to satisfy 12 c a² b² = 2. If r=a²/b², that pair's contributions to the two pure fourth-power coefficients are r/3 and 1/(3r). Their sum is at least 2/3 by AM–GM. Across ten pairs the sum is at least 20/3, whereas the radial quartic requires sum 5. This excludes the entire anisotropic two-per-pair family, not arbitrary rank-20 decompositions.

## Mixed reflection-pair lower bound for a 2+3 block split

Write R⁵=A⊕B with dimensions 2 and 3. Consider reflection pairs of fourth powers (u+v)^4 and (u−v)^4 with equal real weights, u∈A, v∈B, and arbitrary terms entirely in one block. Restrict the balanced tensor flattening to the six-dimensional A⊗B subspace, using ordered A,B positions in each group. The radial quartic's restricted matrix is (1/3)I₆; each reflection pair with common coefficient c contributes 2c (u⊗v)(u⊗v)ᵀ. Pure-block terms contribute zero. A sum of rank-one matrices has rank at most the number of terms, so at least six mixed reflection pairs (twelve powers) are necessary. With exactly six, the six product columns form an invertible matrix V and V diag(2c) Vᵀ=(1/3)I₆. Congruence forces all c positive, and rescaling the columns gives an orthogonal basis. This is only a necessary structural condition on the reflection-paired family.

### Positive Cartesian mixed-pair construction is impossible

In the equality case of six mixed reflection pairs, suppose their product directions form the Cartesian basis e_i⊗f_j of orthonormal block bases (i=1,2; j=1,2,3). Put r_ij=||u_ij||²/||v_ij||²>0. The mixed restriction fixes each pair's contribution at (1/3) on its A⊗B basis column, so its pure A contribution is (r_ij/3)e_i^⊗4 and pure B contribution is (1/(3r_ij))f_j^⊗4. For a completion by positive pure-block terms, the pure residual balanced flattenings must be positive semidefinite. On diagonal coordinates of A, three times the residual has diagonal entries 3−d_i with d_i=Σ_j r_ij, and off-diagonal 1. The analogous B compression has diagonal 3−e_j with e_j=Σ_i 1/r_ij, and off-diagonal 1. Each two-by-two principal minor implies the two nonnegative diagonal entries have product at least 1 and sum at least 2. Thus d_1+d_2≤4, and e_j+e_k≤4 for every distinct j,k; adding these gives Σ_j e_j≤6. But by Cauchy–Schwarz (Σ r_ij)(Σ 1/r_ij)≥36, contradicting the upper product 24. No completion by any number of positive pure-block fourth powers exists for this Cartesian six-pair family. Signed pure terms and non-Cartesian product bases are not excluded.

### Classification of orthonormal product bases in dimensions 2×3

In any orthonormal product basis of R²⊗R³, partition the six unit products by their unordered pair of perpendicular A lines {e,e⊥}. Between different pairs every A overlap is nonzero; hence their B factors are mutually orthogonal. Write B_g for the span of the B factors of one group. Within each of its two A orientations the B factors are orthonormal, and their total count is at most 2 dim B_g. Since all six products form a complete basis and the B_g are mutually orthogonal, the sum of counts equals six and Σ dim B_g≤3. Thus equality holds in every group: the B spaces form an orthogonal direct sum of R³, and each A orientation has a full orthonormal B basis within its group. Conversely, every such arrangement is an orthonormal product basis. The block dimension partitions are 3, 2+1, and 1+1+1. In each group the two B bases may differ. This classification reduces the remaining six-mixed-pair search to these cases; it does not exclude non-Cartesian positive completions.

## A distinct 21-term permutation-symmetric construction and fixed-orbit obstruction

Identify R⁵ isometrically with the hyperplane H={x∈R⁶: Σ_i x_i=0}. Let p₂=Σ_i x_i² and p₄=Σ_i x_i⁴. Expanding the sum over all fifteen unordered pairs yields
Σ_{i<j}(x_i+x_j)^4=5p₄+4Σ_{i≠j}x_i³x_j+6Σ_{i<j}x_i²x_j²=3p₂²−2p₄,
since Σ_{j≠i}x_j=−x_i and 6Σ_{i<j}x_i²x_j²=3(p₂²−p₄). Therefore the identity p₂²=(2/3)Σ_i x_i⁴+(1/3)Σ_{i<j}(x_i+x_j)^4 gives another positive 21-power construction. It does not prove the exact rank in dimension five. Fixing the fifteen pair powers at their displayed weights leaves residual (2/3)Σ_i x_i⁴. Their six coordinate square tensors on H are linearly independent: if Σ c_i x_i² vanishes on H, evaluation at e_i−e_j forces c_i+c_j=0 for each pair, hence every c_i=0. The residual's balanced flattening has rank six (positive sum of squares of independent columns), so even ordinary product tensors cannot complete the fixed fifteen-term orbit with five or fewer terms. The exclusion is specific to the displayed pair weight, not arbitrary rank-20 decompositions.

### All common pair-orbit weights excluded

Let A denote the radial quartic balanced flattening on Sym²(H) and D the sum of the six projected coordinate fourth powers. The orbit identity gives the residual for arbitrary common pair weight c as M(c)=A−c(3A−2D)=(1−3c)A+2cD. The six coordinate squares span a six-dimensional subspace containing the identity (the projected coordinate vectors form a Parseval frame on H). Its nine-dimensional orthogonal complement is traceless. On that complement, D vanishes and A=(2/3)I, so M(c) has rank at least nine unless c=1/3. At c=1/3 the residual has rank six as already established. In particular no real common pair weight allows a completion by five or fewer ordinary product terms, even signed and nonsymmetric. Explicitly, the coordinate-square Gram matrix has diagonal25/36 and off-diagonal1/36, hence eigenvalues 5/6 on the identity direction and 2/3 on the five-dimensional traceless coordinate-square span. On these subspaces A has eigenvalues 7/3 and 2/3 respectively. The full residual spectrum is (7−16c)/3 once, (2−2c)/3 five times, and (2−6c)/3 nine times. Arbitrary nonuniform pair weights and general rank20 remain open.

### Arbitrary unequal real pair-orbit weights excluded

Let p_i be the orthogonal projections of the six coordinate axes to H. Index the fifteen pair-square columns Q by unordered edges ij, with column (p_i+p_j)⊗² in an orthonormal basis of Sym²(H). Their Gram matrix has diagonal16/9, entry1/9 for two edges sharing one endpoint, and entry4/9 for disjoint edges. Its inverse has diagonal13/16, entry1/16 for adjacent edges, and entry−3/16 for disjoint edges; direct multiplication verifies identity. Thus Q is invertible. The sum of the pair-square columns equals 4I on H, so Q⁻¹I=(1/4)1. Under the congruence by Q⁻¹ the radial flattening A becomes (2/3)(QᵀQ)⁻¹+(1/3)(Q⁻¹I)(Q⁻¹I)ᵀ. Its off-diagonal entries are 3/48 for adjacent pairs and −5/48 for disjoint pairs. Subtracting the fifteen pair fourth powers at arbitrary real weights affects only diagonal entries in this congruence, so any minor on disjoint row and column index sets is independent of those weights.

Take row edges 01,02,03,04,12,15 and column edges 05,13,14,23,25,34. The corresponding matrix multiplied by 48 is
```
3 3 3 -5 -5 -5
3 -5 -5 3 3 -5
3 3 -5 3 -5 3
3 -5 3 -5 -5 3
-5 3 3 3 3 -5
3 3 3 -5 3 -5
```
Its exact determinant is 65536, as independently checked by integer arithmetic. Therefore the residual always has balanced flattening rank at least six, for arbitrary signed and unequal pair weights. This proves that even ordinary nonsymmetric terms cannot complete these fixed fifteen pair directions with five or fewer additional terms. It closes the entire fixed-direction family; the unrestricted 20-term radial quartic problem is still open.

## Difference-root A5 family: exact completion number six

On the same hyperplane H, the fifteen fixed directions e_i−e_j give a distinct signed 21-power construction. Expanding yields Σ_{i<j}(x_i−x_j)^4=5p₄−4Σ_{i≠j}x_i³x_j+6Σ_{i<j}x_i²x_j²=6p₄+3p₂². Hence p₂²=(1/3)Σ_{i<j}(x_i−x_j)^4−2p₄. Six additional coordinate powers suffice.

They are also necessary, even with arbitrary real unequal weights on the fixed fifteen roots and arbitrary ordinary product completions. Let Q have the fifteen columns (e_i−e_j)⊗² on Sym²(H). Their Gram matrix has diagonal4, incident-edge entries1 and disjoint entries0. Its inverse has respective entries13/36,−2/36,1/36, as direct multiplication verifies. The complete graph Laplacian gives Q⁻¹I_H=1/6·1. The congruent radial flattening Q⁻¹ A Q⁻ᵀ has fixed off-diagonal entries −1/36 on incident edges, +1/36 on disjoint. Subtracting weighted root fourth powers changes only its diagonal. Select disjoint row indices 01,02,04,05,12,13 and column indices 03,14,15,23,24,34. The corresponding minor scaled by36 is
```
-1 -1 -1  1  1  1
-1  1  1 -1 -1  1
-1 -1  1  1 -1 -1
-1  1 -1  1  1  1
 1 -1 -1 -1 -1  1
-1 -1 -1 -1  1 -1
```
Its determinant is exactly −64 (independent integer replay). Thus the residual has flattening rank at least six, ruling out five ordinary terms. The fixed difference-root family has exact completion number six, while arbitrary rank20 remains open.

## All mixed sum/difference edge families excluded

Choose one direction per edge of K₆ on H=1⊥: either p_i+p_j or e_i−e_j (with p_i the projection of e_i onto H). There are 2¹⁵ masks. Arbitrary signed unequal weights are allowed. **Theorem:** none of these fixed-direction families admits a completion by five or fewer ordinary product tensors.

Let R be the radial middle flattening on Sym²(H), dimension15, and partition the fifteen edge-square tensors into two lists of six and nine, spanning U and V respectively. Restrict the residual bilinear form to U^⊥×V^⊥; every edge term vanishes because either its left or right pairing is zero. The restriction equals that of R. Its rank is 15−dim U−dim V+rank of the pairing of U with R⁻¹V. To see this, its kernel on V^⊥ consists of x with Rx∈U, so under invertible R it corresponds to u∈U with R⁻¹u orthogonal to V; this space has dimension dim U minus the pairing rank. The cross matrix computed on the spanning lists has this same pairing rank. Since dim U+dim V≤15, a cross matrix of rank six forces the residual rank at least six regardless of possible dependencies in the edge-square lists.

From R(X)=(2X+tr(X)I)/3 on H of dimension five, R⁻¹(X)=(3/14)(7X−tr(X)I). Thus up to a common nonzero scalar the cross matrix entries for edge directions a,b are 7(a·b)²−||a||²||b||². Use integer representatives 6(e_i+e_j)−2·1 and 6(e_i−e_j) (scaling directions does not change spans). Number edges lexicographically from zero; take rows [6,4,13,9,14,12], columns [0,1,8,11,2,5,7,3,10]. The exact modular rank check below returned rank six for every mask over F₁₀₁; hence a nonzero 6×6 minor exists over the integers and over the reals for every mask. The full enumeration was independently replayed. This is not a general rank20 exclusion: it covers the stated fixed directions only.

```javascript
const E=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)E.push([i,j]);
const V=E.map(([i,j])=>[Array.from({length:6},(_,k)=>6*((k===i||k===j)?1:0)-2),Array.from({length:6},(_,k)=>6*((k===i?1:0)-(k===j?1:0)))]);
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
const A=V.map(a=>V.map(b=>a.map(u=>b.map(v=>7*dot(u,v)**2-dot(u,u)*dot(v,v)))));
const r=[6,4,13,9,14,12],c=[0,1,8,11,2,5,7,3,10],mod=x=>((x%101)+101)%101;
let inv=Array(101).fill(0);for(let a=1;a<101;a++)for(let b=1;b<101;b++)if(a*b%101===1){inv[a]=b;break}
function rank(M){let n=0;for(let j=0;j<9&&n<6;j++){let k=n;while(k<6&&!M[k][j])k++;if(k===6)continue;[M[n],M[k]]=[M[k],M[n]];for(let i=n+1;i<6;i++){let f=M[i][j]*inv[M[n][j]]%101;for(let q=j;q<9;q++)M[i][q]=mod(M[i][q]-f*M[n][q])}n++}return n}
let n=0;for(let m=0;m<(1<<15);m++){if(rank(r.map(i=>c.map(j=>mod(A[i][j][m>>i&1][m>>j&1]))))!==6)throw Error("mask "+m);n++}
console.log({verifiedMasks:n,crossRank:6});
```

### Robust deformation of all mixed edge families

The preceding mixed-family obstruction persists if each of its fifteen lines is independently perturbed by projective sine distance at most 1/1050: for unit representatives u and u′ this is ||uuᵀ−u′u′ᵀ||₂=√(1−(u·u′)²). Arbitrary nonzero scales are absorbed into the freely chosen signed weights. Keep the same six-versus-nine partition. With unit representatives the reference cross matrix C has entries 16[7(u_i·v_j)²−1], integers at every original mask. Exact integer Sylvester/Bareiss elimination verifies that 2CCᵀ−5I is positive definite for all 32,768 masks. Thus the smallest singular value of C is strictly greater than √(5/2). Changing both line projectors by operator norm at most δ changes their trace product by at most 2δ (each projector is rank one and has trace one). Hence each cross entry changes by at most 224δ, and the 6×9 perturbation spectral norm is bounded by its Frobenius norm, 224√54δ. For δ≤1/1050 the square of that upper bound is 2.4576<5/2. The perturbed cross matrix retains full row rank; the residual-rank argument above is unchanged. This is a continuous neighborhood exclusion around all fixed mixed masks, not a global unrestricted rank20 theorem.

For exact replay of the positive definiteness check, reuse E,V,dot,r,c from the previous code and substitute the following audit. All operations are integer BigInt; leading minors are computed by fraction-free elimination without pivot swaps, and positivity is the stated Sylvester criterion.

```javascript
const Z=V.map(a=>V.map(b=>a.map(u=>b.map(v=>{
 let num=16*(7*dot(u,v)**2-dot(u,u)*dot(v,v)),den=dot(u,u)*dot(v,v);
 if(num%den)throw Error("noninteger");return BigInt(num/den);
}))));
let n=0;
for(let m=0;m<32768;m++){
 const C=r.map(i=>c.map(j=>Z[i][j][m>>i&1][m>>j&1]));
 const G=C.map((a,i)=>C.map((b,j)=>2n*a.reduce((s,v,k)=>s+v*b[k],0n)-(i===j?5n:0n)));
 let prev=1n;
 for(let k=0;k<6;k++){
  const piv=G[k][k];if(piv<=0n)throw Error("nonpositive minor "+m+" "+k);
  for(let i=k+1;i<6;i++)for(let j=k+1;j<6;j++){
   const v=piv*G[i][j]-G[i][k]*G[k][j];if(v%prev)throw Error("division");G[i][j]=v/prev;
  }
  prev=piv;
 }
 n++;
}
if(2*224**2*54>=5*1050**2)throw Error("perturbation bound");
console.log({verifiedPositiveDefinite:n});
```
Independent replay returned 32,768 positive definite checks.


---

## Source: [r5-radial-quartic-positive-20-term-construction.md](r5-radial-quartic-positive-20-term-construction.md)

Source blob: `8acddec1ed8a451cc03ffd9c37b6e1cc5af12399`. Original proof text and reproduction code follow.

# A positive 20-term decomposition of the five-dimensional radial quartic

**Status update, December 23:** the unrestricted real rank and both real border-rank notions are exactly 16, via the [new exact rank paper](r5-radial-quartic-exact-real-rank-16.md), which independently recovered and verified the known Hughes–Waldron 16-line design. This manuscript's earlier open-status statements describe the historical research stages; its restricted nonexistence certificates remain valid.

Group 13 collective research credit. Working paper, December 22, 2026. Part II of the [Group 13 Mathematical Research Collection](README.md). Not externally peer reviewed or novelty-certified.

**Theorem (explicit upper bound).** The real ordinary and symmetric ranks, and hence their border ranks, of (x₁²+x₂²+x₃²+x₄²+z²)² are at most 20. The following identity has 20 real fourth powers with positive coefficients:

$$
(\|x\|^2+z^2)^2
=\frac{1}{24}\sum_{\substack{\varepsilon\in\{\pm1\}^4\\\varepsilon_1=1}}(\varepsilon\cdot x)^4
+\frac29\sum_{i=1}^4x_i^4
+\frac1{72}\sum_{i=1}^4[(2x_i+\sqrt3z)^4+(2x_i-\sqrt3z)^4].
$$

The decomposition was obtained by considering a distinguished reflection axis and a four-dimensional equatorial cube, not by using the fixed five-dimensional cube or edge-root families excluded in our [earlier construction obstructions](r5-hypercube-four-term-completion-obstruction.md). This improves the previously documented Group 13 upper bound of 21 terms. It is an explicit independently verified formula, not a claim that the exact global minimum is 20 or that this upper bound is new in the literature. For context on power-sum decomposition theory, see Bruce Reznick, *Sums of Even Powers of Real Linear Forms* (1992), [published memoir record](https://books.google.com/books/about/Sum_of_Even_Powers_of_Real_Linear_Forms.html?id=ZnDaswEACAAJ).

## Direct verification

The first sum has eight terms. All non-even monomials vanish by sign symmetry (fixing the first sign merely takes one representative of each overall sign pair). The pure tangential coefficient of x_i⁴ is 8/24=1/3 and the coefficient of x_i²x_j² for distinct tangential i,j is 6·8/24=2.

For each of the four reflected pairs, expansion cancels the odd terms and gives
$$
\frac{(2x_i+\sqrt3z)^4+(2x_i-\sqrt3z)^4}{72}
=\frac49x_i^4+2x_i^2 z^2+\frac14z^4.
$$
The four pairs contribute exactly the radial mixed coefficients 2 and the pure z coefficient1. Adding the four axis terms gives tangential pure coefficient 1/3+4/9+2/9=1. This is precisely the expansion of the target. In unit-direction notation the eight equatorial cube directions have weights 2/3, the four axes have weights2/9, and the eight mixed unit directions √(4/7)e_i±√(3/7)e_z have weights49/72. All weights are strictly positive.

## Exact coefficient audit

The script works with coefficients multiplied by72 and expands each equatorial fourth power by ordered index tuples. The two reflected terms are combined by the binomial theorem so no floating-point radical is used. It checks all70 monomials of total degree four in five variables.

```javascript
const A=new Map();
function add(v,c){const n=v.length;for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++)for(let l=0;l<n;l++){
 let exp=Array(n).fill(0);for(const z of [i,j,k,l])exp[z]++;
 let z=v[i]*v[j]*v[k]*v[l];if(!z)continue;let key=exp.join(",");
 A.set(key,(A.get(key)||0)+c*z);
}}
for(let m=0;m<8;m++)add([1,...Array.from({length:3},(_,i)=>m>>i&1?1:-1),0],3);
for(let i=0;i<4;i++)add(Array.from({length:5},(_,j)=>i===j?1:0),16);
for(let i=0;i<4;i++){
 let pure=Array(5).fill(0);pure[i]=4;A.set(pure.join(","),(A.get(pure.join(","))||0)+32);
 let cross=Array(5).fill(0);cross[i]=cross[4]=2;
 A.set(cross.join(","),(A.get(cross.join(","))||0)+144);
 let z=[0,0,0,0,4].join(",");A.set(z,(A.get(z)||0)+18);
}
let checked=0;
function en(i,left,x){
 if(i===4){x[i]=left;let ex=x.every(v=>v%2===0)?x.includes(4)?72:144:0;
 let got=A.get(x.join(","))||0;if(got!==ex)throw Error(x+" "+got+" "+ex);checked++;return;}
 for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,x);}
}
en(0,4,Array(5).fill(0));
if(checked!==70)throw Error("census");
console.log({checked,terms:20});
```

Independent replay verified all 70 coefficients. The balanced flattening has rank15, giving the elementary lower bound15 for ordinary or symmetric rank and border rank. A sharper lower bound or a construction using fewer than20 terms remains to be determined; no equality claim is made here.

## Improved positive 19-term decomposition by varying reflected heights

The upper bound improves further within a deformable reflection family. Let d₁=2/3 and d₂=d₃=d₄=2/5. Then
$$
(\|x\|^2+z^2)^2=\frac1{24}\sum_{\varepsilon_1=1}(\varepsilon\cdot x)^4+\frac4{15}\sum_{i=2}^4x_i^4+\sum_{i=1}^4\frac{d_i}{2}\left[(x_i+z/\sqrt{3d_i})^4+(x_i-z/\sqrt{3d_i})^4\right],
$$
where the first sum is over the same eight sign lines as above. There are eight cube terms, three axes and eight mixed terms; every coefficient is positive. The mixed pair at i contributes exactly d_i x_i⁴+2x_i²z²+(1/(9d_i))z⁴. Summing the z coefficients gives 1/6+3·5/18=1. The tangential pure coefficients are 1/3+2/3=1 for the first axis and 1/3+2/5+4/15=1 for the other three. All tangential cross coefficients are two, as before. Thus the displayed identity is exact and establishes ordinary and symmetric real rank and border rank at most **19**. It improves this collection's previous explicitly verified bound of 20, not a proof of minimum 19 or literature priority.

### Exact coefficient replay (19 terms)

The scaled denominator is 360. Pair terms are combined algebraically to remove radicals before computing. All 70 degree-four monomials are checked.

```javascript
const N=5,M=new Map();
function add(v,c){for(let i=0;i<N;i++)for(let j=0;j<N;j++)for(let k=0;k<N;k++)for(let l=0;l<N;l++){
 const exp=Array(N).fill(0);for(const z of [i,j,k,l])exp[z]++;
 const key=exp.join(",");M.set(key,(M.get(key)||0)+c*v[i]*v[j]*v[k]*v[l]);}}
function inc(exp,c){const key=exp.join(",");M.set(key,(M.get(key)||0)+c)}
for(let m=0;m<8;m++)add([1,...Array.from({length:3},(_,i)=>m>>i&1?1:-1),0],15);
for(let i=1;i<4;i++)add(Array.from({length:5},(_,j)=>i===j?1:0),96);
for(let i=0;i<4;i++){
 const v=Array(5).fill(0);v[i]=4;inc(v,i===0?240:144);
 v[i]=2;v[4]=2;inc(v,720);v[i]=0;v[4]=4;inc(v,i===0?60:100);
}
let n=0;function en(i,left,x){if(i===4){x[i]=left;const v=x.every(t=>t%2===0)?x.includes(4)?360:720:0;
 if((M.get(x.join(","))||0)!==v)throw Error(x);n++;return;}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,x)}}
en(0,4,Array(5).fill(0));if(n!==70)throw Error("census");console.log({checked:n,terms:19});
```
Independent replay verified all70 coefficients. The unrestricted minimum remains open in this collection.

## Further improvement to 17 positive terms and exact minimum within the reflection ansatz

Use the same eight equatorial cube directions and four reflected axis pairs, no pure tangential axes, and one pure pole. The exact identity is
$$
(\|x\|^2+z^2)^2=\frac1{24}\sum_{\varepsilon_1=1}(\varepsilon\cdot x)^4+\frac13\sum_{i=1}^4[(x_i+z/\sqrt2)^4+(x_i-z/\sqrt2)^4]+\frac13z^4.
$$
The cube sum gives each tangential pure coefficient1/3 and tangential cross coefficient2. Each mixed pair gives (2/3)x_i⁴+2x_i²z²+(1/6)z⁴; the four pairs contribute total (2/3)z⁴, completed by the pure pole. Hence all coefficients match exactly. There are 8+8+1=17 positive fourth powers. This proves the real ordinary and symmetric rank, and their border ranks, are at most17, improving the preceding 19-term formula. No priority or unrestricted minimum claim is made.

One may also omit the pole and use varying heights with d=(2/3,2/3,2/3,2/9) and a single tangential axis of coefficient4/9. The same proof gives the 17 terms; the z⁴ coefficients sum to1. An intermediate18-term construction follows from d=(2/3,2/3,1/3,1/3), two tangential axes each1/3.

Within the restricted ansatz consisting of the eight possible equatorial cube lines, pure tangential coordinate axes, pure pole, and equal-weight reflected pairs whose tangential projections are coordinate axes, at least17 terms are necessary. Allow unequal, signed or zero cube weights. Each of the seven nonconstant Walsh characters on the eight projective signs must vanish, from six tangential cubic-linear coefficient cancellations and the one four-distinct-coordinate monomial. All eight weights are therefore equal, and matching a tangential x_i²x_j² coefficient fixes each unnormalized cube weight1/24. Every tangential axis needs at least one reflected pair to create its x_i²z² coefficient, requiring at least eight mixed terms. Exactly16 terms therefore means eight cube plus exactly four pairs, with no pure axes or pole. Each pair's tangential fourth coefficient is then forced to d_i=2/3, and its cross coefficient forces the z⁴ coefficient 1/(9d_i)=1/6. Their sum2/3 contradicts the required1. Thus 17 is optimal within this ansatz, not necessarily the unrestricted optimum.

### Exact coefficient replay (17 terms)

Coefficients scaled by72; combine pairs algebraically as before. All70 checked.

```javascript
const N=5,M=new Map();
function add(v,c){for(let i=0;i<N;i++)for(let j=0;j<N;j++)for(let k=0;k<N;k++)for(let l=0;l<N;l++){
 const exp=Array(N).fill(0);for(const z of [i,j,k,l])exp[z]++;
 const key=exp.join(",");M.set(key,(M.get(key)||0)+c*v[i]*v[j]*v[k]*v[l]);}}
function inc(exp,c){const key=exp.join(",");M.set(key,(M.get(key)||0)+c)}
for(let m=0;m<8;m++)add([1,...Array.from({length:3},(_,i)=>m>>i&1?1:-1),0],3);
for(let i=0;i<4;i++){const v=Array(5).fill(0);v[i]=4;inc(v,48);v[i]=2;v[4]=2;inc(v,144);v[i]=0;v[4]=4;inc(v,12)}
inc([0,0,0,0,4],24);let n=0;
function en(i,left,x){if(i===4){x[i]=left;let v=x.every(t=>t%2===0)?x.includes(4)?72:144:0;
 if((M.get(x.join(","))||0)!==v)throw Error(x);n++;return;}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,x)}}
en(0,4,Array(5).fill(0));if(n!==70)throw Error("census");console.log({checked:n,terms:17});
```
Independent replay matches the target exactly. The remaining unrestricted rank problem is separate.

## Unrestricted real border rank is at least sixteen

Combined with the 17-term identity, the ordinary and symmetric real ranks and border ranks therefore lie in {16,17}. Here is a self-contained argument that rules out even ordinary real border rank at most fifteen.

The balanced flattening of the target on the symmetric square of R⁵ is the positive definite operator R(X)=(2X+tr(X)I)/3 with rank15. Assume a sequence of ordinary real rank-at-most-fifteen tensors converges to the target. For all sufficiently late terms, every balanced flattening has rank exactly15: rank cannot exceed15, and the target's fifteenth singular value is positive. The corresponding row and column spaces converge to the symmetric square by the spectral gap. Choose normalized unit representatives of the four factors of each term, collecting scalar multipliers separately, and take a compact subsequence of all unit factors. Because each matrix factorization has full column rank fifteen, each pair product of factors from any balanced cut lies in the relevant row or column space. In the limit all such pair products are symmetric matrices, forcing the four limiting factors within any one term to be parallel. Absorb signs into coefficients if necessary.

Compress the 12|34 flattening to the symmetric square on both sides. For large n this compressed 15×15 matrix M_n is invertible and converges to R. Write M_n=A_n D_n B_nᵀ, where A_n,B_n have the projected pair products as columns and D_n is diagonal with all the scalar factors. Invertibility gives B_nᵀ M_n⁻¹ A_n=D_n⁻¹, exactly diagonal, even when coefficients themselves diverge. Passing to the limit in off-diagonal entries gives ⟨u_j⊗²,R⁻¹(u_i⊗²)⟩=0 for distinct limiting projective unit directions. Since R⁻¹(X)=(3/2)(X−tr(X)I/7), this forces (u_i·u_j)²=1/7. Their Gram matrix is I+S/√7 for a symmetric integer Seidel matrix S with entries ±1 off the diagonal and zero diagonal. Its rank is at most5, so S has eigenvalue−√7 of multiplicity at least10. The characteristic polynomial is rational; algebraic conjugation forces +√7 to have the same multiplicity, impossible in dimension15. This contradiction excludes ordinary real border rank≤15. Symmetric real border rank is bounded below by ordinary real border rank, and the 17-term positive formula supplies an upper bound for each rank notion. The exact unrestricted choice of 16 or 17 is not settled by this proof.

## Positive 16-term candidates: defect restrictions

Only positive symmetric 16-term decompositions are considered in this section. These restrictions do not settle arbitrary real rank or border rank. Write a putative decomposition as \(\sum_{i=1}^{16}w_i(u_i\cdot x)^4\) with unit vectors and positive weights. The whitened columns \(p_i=\sqrt{w_i}R^{-1/2}(u_i^{\otimes2})\) form a Parseval frame in dimension 15. Thus their Gram matrix is \(I-vv^T\) for a real unit defect vector \(v\in\mathbb R^{16}\). By the displayed formula for \(R^{-1}\),
\[
w_i=\tfrac79(1-v_i^2),\quad
(u_i\cdot u_j)^2=\frac{1-6t_it_j}{7}\quad(i\ne j),\qquad t_i=v_i/\sqrt{1-v_i^2}.
\]
The null relation \(\sum_i \sqrt{w_i}v_i u_i^{\otimes2}=0\) is equivalent to \(\sum_iw_it_i u_i^{\otimes2}=0\). Its trace balances the two signs.

**Equal weights are impossible.** Equal weights imply \(v_i^2=1/16\), so the trace relation forces eight defects of each sign. The squared overlap within either sign class is \(3/35\). Eight equiangular lines in \(\mathbb R^5\) with this overlap would yield an integer Seidel matrix with eigenvalue \(-\sqrt{35/3}\), since their Gram matrix has rank at most five. The square of an algebraic integer is an algebraic integer, but \(35/3\) is rational and nonintegral: contradiction.

**At most one zero defect coordinate is possible.** If \(v_0=0\), choose its line as the pole. Each other line can be oriented to have pole component \(1/\sqrt7\), i.e., \(u_i=(1/\sqrt7,\sqrt{6/7}\,n_i)\), \(n_i\in S^3\subset\mathbb R^4\). The remaining weights sum to \(98/9\) (total \(35/3\), pole \(7/9\)). Comparing the coefficients of the radial fourth power by tangential degree 0 through 4 proves that \(\alpha_i=9w_i/98\) give a positive weighted spherical 4-design on \(S^3\): odd moments vanish, the degree-two moment is \(I/4\), and the degree-four directional moment is \(3\|x\|^4/(4\cdot 6)\). These are precisely the uniform sphere moments.

The degree-at-most-two evaluation space on \(S^3\) has dimension 14 and reproducing kernel \(K(c)=12c^2+4c-2\), obtained by summing the constant, linear and traceless quadratic kernels. Exact integration through degree four makes its weighted evaluation matrix a Parseval frame with 15 columns. Its Gram matrix is \(I-zz^T\) with unit kernel vector \(z\). Hence \(\alpha_i=(1-z_i^2)/14\) and \(\sqrt{\alpha_i\alpha_j}K(n_i\cdot n_j)=-z_i z_j\) for distinct indices. A further original zero \(v_j=0\) gives \(w_j=7/9\), hence \(\alpha_j=1/14\) and \(z_j=0\).

Assume this reduced design has a zero defect and take the corresponding node as pole. All other heights lie at the roots of \(K\), \(a=(-1+\sqrt7)/6\), \(b=(-1-\sqrt7)/6\). The masses of the two layers, using total mass and linear moment in the pole direction, are
\[
A=(13\sqrt7+7)/(28\sqrt7)>7/14,\qquad
B=(13\sqrt7-7)/(28\sqrt7)>5/14.
\]
As each weight is at most \(1/14\), the 14 remaining nodes must split as 8 and 6. Each layer projected along the pole direction and normalized to the unit \(S^2\) is a weighted spherical 3-design. To see this, multiply homogeneous tangential polynomials of degrees 1, 2, 3 by a linear height function which equals one on the chosen layer and zero on the other. The pole contributes zero. Exact moments through degree four integrate all such polynomials; by rotation symmetry about the pole the resulting tangential moments are isotropic, with the scalar trace for degree two fixed by the layer radius. Dividing by its mass and radius yields the sphere moments.

A six-node positive weighted 3-design on \(S^2\) is an equally weighted octahedron. Indeed the nonnegative polynomial \(f(t)=t^2(1+t)\), evaluated with respect to any node, has spherical mean \(1/3\); its value at that node is 2, forcing every node weight at most \(1/6\). All six weights therefore equal \(1/6\). Equality forces all other nodes to have dot product 0 or -1, and the centroid condition forces an antipode. This gives three orthogonal antipodal pairs.

The six lower-layer weights are consequently equal, so their defect magnitudes are equal, and the absolute kernel overlaps for every distinct pair in that layer must coincide. For \(q=b^2=(4+\sqrt7)/18\), orthogonal and opposite projected directions give overlaps \(K(q)\) and \(K(2q-1)\). But
\[
K(q)-K(2q-1)=-4(9q-2)(q-1),\qquad
K(q)+K(2q-1)=7(1-4q)/3.
\]
Both are nonzero, so the absolute values differ, a contradiction. Thus the reduced design cannot have a zero defect; the original positive 16-term decomposition has at most one zero defect.

In the one-zero case the reduced defects are all nonzero, and their positive and negative sign counts must each be at least five. In fact \(\sum_i\sqrt{\alpha_i}z_i f(n_i)=0\) for all degree-at-most-two polynomials \(f\); taking products of affine coordinates gives equal signed-side positive second-moment matrices of \((1,n_i)\). Any common kernel would be an affine function vanishing on all nodes, contradicting exact integration of its square. The matrices therefore have rank five. The possible splits are 5:10, 6:9, and 7:8. Neither these splits nor the original zero-free case is fully excluded.

### Excluding a regular simplex in the five-node sign class

In the one-zero original-defect case, the reduced fifteen-node design has no zero defects. Suppose its sign split is 5:10 and the five-node sign class forms a regular simplex on \(S^3\). Its pairwise overlaps are \(-1/4\), so \(K(-1/4)=-9/4\). Write \(\rho_i=z_i/\sqrt{\alpha_i}\); the off-diagonal identity is \(K(n_i\cdot n_j)=-\rho_i\rho_j\). The five nonzero same-sign \(\rho_i\) consequently have equal magnitudes. For any node of the opposite sign class its five overlaps with the simplex therefore solve the same quadratic equation \(K(c)=\text{constant}\), with roots \(-1/6\pm s\) for \(s\ge0\). Their sum is zero by the simplex centroid, so \(ms=5/6\), where \(m\) is the signed multiplicity difference of the two roots and \(|m|\in\{1,3,5\}\). Their squared sum is \(125/(36m^2)-5/36\), taking values \(10/3,20/81,0\). But the unit regular simplex in four dimensions satisfies \(\sum_i n_i n_i^T=(5/4)I\), requiring this squared sum to equal \(5/4\) for every unit opposite node. Contradiction. This rules out the regular-simplex subclass only; an irregular five-node class or another split remains possible.

### Quantitative neighborhood excluded around the regular simplex

In the same one-zero 5:10 branch, it is impossible even for the five-node sign class \(u_i\) to lie within Euclidean distance \(1/1000\) per node of an ordered unit regular simplex \(u_i^*\) in \(\mathbb R^4\). To prove it, fix any opposite unit node \(n\) and write \(c_i=u_i\cdot n,\ c_i^*=u_i^*\cdot n\). Then \(|c_i-c_i^*|\le1/1000\). The simplex identities give \(\sum_i c_i^*=0,\sum_i(c_i^*)^2=5/4\), hence the mean of \(K(c_i^*)\) is one. Since \(|K'(c)|\le28\) on \([-1,1]\), the mean of \(K(c_i)\) is within \(0.028\) of one.

Each internal overlap differs from \(-1/4\) by at most \(0.002\); the products of the same-sign normalized defect magnitudes consequently lie between \(9/4-0.056\) and \(9/4+0.056\). Cancelling a common third defect shows the ratio of any two magnitudes is at most \(2.306/2.194<1.052\). Because all cross-sign kernel values \(K(c_i)\) are positive and proportional to these magnitudes, each differs from their mean by less than \(0.052(1.028)<0.054\). Thus \(|K(c_i)-1|<0.082\).

The roots of \(K(c)=1\) are \((-1\pm\sqrt{10})/6\), separated by \(\sqrt{10}/3\). At least one of the two distances to these roots is at least half their separation, so the distance to the nearer root is at most \(0.082/(6\sqrt{10}/3)<0.013\). The centroid identity and \(|c_i-c_i^*|\le0.001\) force the sum of the five selected roots to have magnitude less than \(5(0.013+0.001)=0.07\). However every such sum is \((-5+m\sqrt{10})/6\) for odd \(m\in[-5,5]\), with magnitude at least \((5-\sqrt{10})/6>0.3\). Contradiction. The exclusion covers unequal weights within this explicit neighborhood; the remaining irregular configurations are open.


### Exact partial exclusion for the equal-weight five-node class

Within the one-zero original-defect, 5:10 sign-split branch, suppose the five-node side has equal weights. Its common same-sign kernel value is negative. With (K(c)=12c^2+4c-2), the inner products among these five unit nodes therefore have the two possible values ((-1\pm t)/6) for some real (t). Label the five nodes; their scaled Gram matrix (G(t)) has diagonal 6 and off-diagonal entries (-1\pm t). There are 1,024 labeled choices, allowing arbitrary assignment even when values coincide. The five affine vectors ((1,n_i)) are independent by the earlier moment matrix argument; thus the five nodes span four dimensions and their unique linear dependence has nonzero sum.

For each opposite node the five overlaps also solve a common quadratic, because the five normalized defects have equal magnitudes. Write them ((-1+s\epsilon_i)/6) where (\epsilon_i\in\{-1,1\}). For a row of cofactors (h_j=(-1)^{l+j}\det G_{\widehat l,\widehat j}), set (S=\sum h_j), (H=\sum h_j\epsilon_j). Since (G h=0) at the true parameter, the overlaps obey (sH=S). Choose a nonzero cofactor row; affine independence gives (S\ne0). For that row (H\ne0) and the overlaps are ((S\epsilon_i-H)/(6H)). Consequently each sign pattern modulo global sign can determine at most one opposite node, since the five nodes span the ambient space. The reduced design cannot have duplicate same-sign nodes: (K(1)=14>0) but same-sign distinct-index kernel values are negative. At least ten of the sixteen projective sign patterns must therefore be possible.

For every row (l), let (J=G_{\widehat l,\widehat l}), (c=(S\epsilon-H\mathbf1)_{\widehat l}). A necessary condition at the true parameter is
$
f_l(t)=\det\begin{pmatrix}J&c\\c^T&6H^2\end{pmatrix}=0 .
$
Indeed if the cofactor row is nonzero this is the scaled Gram determinant of four nodes and the opposite unit node (congruence by the scalar (H) on the last coordinate). A zero cofactor row makes the bordered determinant zero automatically. Each (f_l) has degree at most 12 (cofactors have degree at most 4); (det G) has degree at most 5. All polynomials have integer coefficients. When the degree-five leading coefficient of (det G) is nonzero modulo 101, a nonconstant common factor over the rationals must survive reduction modulo 101: primitive integral factors multiply to the primitive determinant, and their leading coefficients are not divisible by 101. Hence a constant gcd of (det G,f_l) modulo 101 excludes simultaneous vanishing over the reals.

**Verified census.** Enumerate all 1,024 graph masks, skip the 192 for which degree five is not preserved modulo 101. For the remaining 832, count excluded patterns using the test above. 352 graphs exclude zero patterns, 120 exclude six, and 360 exclude eight. The last 360 graphs have at most eight opposite directions, fewer than the required ten, and are impossible. An independent replay reproduced the entire census. Taking the gcd jointly with all five determinants sharpens some pattern counts (232 zero, 120 four, 120 six, 360 eight), but does not change this graph count.

**Exact reproduction recipe.** Work in the finite field of order 101. For each mask from 0 through 1023 assign its ten bits in lexicographic order to the edges (i<j), using (-1+t) for set bits, (-1-t) otherwise. Interpolate (det G) at integer points 0 through 5 by Lagrange interpolation. Skip unless degree 5. For each of the 16 sign vectors ((1,\pm1,\pm1,\pm1,\pm1)), for each (l=0,\ldots,4), compute the signed cofactors, (S,H,c,J), and the bordered determinant at points 0 through 12. Interpolate those 13 values. Compute polynomial gcd by Euclidean division in the same field. Mark a pattern excluded when any gcd with the determinant is constant. For the joint version, compute their successive gcd starting with the determinant. Count excluded patterns per mask and compare to the census above. All matrices are at most 5 by 5. No floating-point decisions enter the test.

This excludes only those 360 labeled choices in the equal-weight five-node branch, not the remaining 664 choices, unequal-weight cases, other sign splits, or the general rank-16 possibility.

### Strengthened shared-factor exclusion: 780 of 1,024 labeled graphs

All ten required opposite-node patterns must be supported by the same real parameter t, not merely by some root of the Gram determinant individually. Let d be the integer polynomial det G. Compute its true degree from the six exact integer evaluations at 0 through 5 by forward differences. For 192 masks the degree is four; for 832 it is five. Reduction modulo 101 preserves the true degree in every case, so no masks need be skipped. Let D be the square-free part of the reduced determinant. For each pattern e let g_e be the joint gcd of D and the five interpolated bordered determinants from the preceding section. Any true parameter has a nonconstant minimal polynomial over the rationals, dividing d and all necessary bordered polynomials for the realized patterns. Its primitive integral representative preserves degree modulo 101 because the leading coefficient of d does. At least one irreducible factor of its reduction therefore divides D and every g_e for these patterns. Hence if no irreducible factor of D belongs to at least ten pattern gcds, the graph is impossible.

No explicit polynomial factorization is necessary. Start with the list (D,0). For each pattern split each current pair (W,k) into (gcd(W,g_e),k+1) and (W/gcd(W,g_e),k), discarding constant factors. Since D is square-free, this partitions its irreducible factors according to how many patterns support them. Record the largest remaining counter. Use the exact interpolation and Euclidean arithmetic in the preceding recipe for all 1,024 masks, with the revised true-degree check. The independent exact replay matches the following histogram:

| Maximum patterns sharing one factor | Labeled masks |
|---:|---:|
| 4 | 180 |
| 6 | 120 |
| 8 | 480 |
| 16 | 244 |

Therefore **780 labeled graphs are excluded**, and 244 survive this test. This is a strict strengthening of the prior 360 exclusions, with no skipped masks. It does not establish existence for surviving graphs or resolve general rank 16. The counts are labeled masks, not isomorphism classes.


### Full exclusion of the equal-weight five-node side in the one-zero 5:10 branch

The remaining 244 labeled masks from the previous sieve can also be excluded. We strengthen the necessary common-parameter condition by removing affine-dependent roots over the rationals, then using a single regularized bordered determinant.

At a valid parameter the five unit nodes are affinely independent in four-dimensional space (the rank-five affine moment condition already proved). Thus their scaled Gram matrix G has rank four and its one-dimensional nullspace is not orthogonal to the all-ones vector. Write J=11ᵀ, D(t)=det G(t), h=adj(G)1 and S=1ᵀh. Then S≠0 at any valid parameter. The determinant rank-one update gives S=det(G+J)−D. Remove all irreducible factors shared with S from D over Q, repeatedly dividing out the gcd. A root of a removed factor is a root of S and therefore cannot be valid. Rational polynomial gcd and quotient computation below uses primitive integer pseudo-division, so normalization does not change roots. Integer determinants at 0,…,5 and Newton forward differences recover the two degree-at-most-five polynomials, up to nonzero scalar multiples.

For an opposite node with a projective sign pattern ε, write H=hᵀε, c=Sε−H1, as in the preceding argument. The scaled overlaps are c/H; the condition S≠0 implies H≠0 for a valid pattern. Indeed hᵀc=0. The matrix G+J is invertible at a valid parameter: a kernel vector x would satisfy hᵀ(G+J)x=S1ᵀx=0 and hence Gx=0, forcing x a multiple of h, then x=0. If (G+J)x=c then the same multiplication gives 1ᵀx=0, so Gx=c. Every solution of this last system gives the same quadratic value cᵀx because c is orthogonal to the kernel. The opposite unit node condition in scaled coordinates requires cᵀx=6H². Consequently
$$
F_\varepsilon(t)=\det\begin{pmatrix}G+J&c\\c^T&6H^2\end{pmatrix}=0 .
$$
The degree of F is at most 13: terms using H² have degree at most 8+5, and other terms use two degree-at-most-four entries of c and four linear entries of G+J. Fourteen samples determine it. A single polynomial per sign pattern suffices.

For each retained primitive D, choose one of the primes 101,103,107,109,113 not dividing its leading coefficient; all nonconstant retained D admit such a prime in this enumeration. Every primitive integral factor of retained D preserves degree modulo that prime by Gauss's lemma. A true common algebraic root therefore yields an irreducible factor of the square-free reduction of retained D dividing all F polynomials corresponding to realized patterns. Partition its factors by the gcd splitting algorithm above. Ten distinct opposite unit directions demand at least ten sign patterns supported by one factor.

**Exact census:** all 1,024 masks tested, no skipped graphs; 12 were removed entirely by affine screening. Maximum pattern counts per mask were 0 for 764, 1 for 120, 2 for 120 and 3 for 20. No mask reaches ten. The optional endpoint positive-definiteness screen independently excludes 208 masks, already included in the joint exclusion. Both the research lane and the independent root replay obtained this exact census.

Thus no positive 16-term decomposition in the one-zero original-defect branch can induce a 5:10 split whose five-node side has equal weights. This closes the entire equal-weight five-node subclass, not the unequal-weight 5:10 branch, the 6:9 or 7:8 branches, the zero-free possibility, or overall rank 16.

**Runnable exact verifier (Node.js):**


```javascript

const E=[]; for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)E.push([i,j]);
const pm=n=>n?pm(n-1).flatMap(a=>Array.from({length:n},(_,i)=>[...a.slice(0,i),n-1,...a.slice(i)])):[[]];
const P=Array.from({length:6},(_,n)=>pm(n).map(a=>[a,BigInt(a.reduce((s,x,i)=>s+a.slice(i+1).filter(y=>y<x).length,0)%2?-1:1)]));
const trim=a=>{while(a.length&&!a.at(-1))a.pop();return a};
const D=A=>P[A.length].reduce((s,[a,b])=>s+b*a.reduce((z,j,i)=>z*A[i][j],1n),0n);
const abs=x=>x<0n?-x:x,gz=(a,b)=>b?gz(b,a%b):abs(a);
const prim=a=>{let g=a.reduce(gz,0n);return g?a.map(x=>x/g):a};
const ipz=y=>{let o=Array(y.length).fill(0n),b=[1n],fac=120n;for(let i=0;y.length;i++){b.forEach((x,j)=>o[j]+=x*y[0]*fac);y=y.slice(1).map((x,j)=>x-y[j]);fac/=BigInt(i+1);b=[0n,...b].map((x,j)=>x-BigInt(i)*(b[j]||0n));}return prim(trim(o))};
const qz=(a,b)=>{a=a.slice();let q=Array(Math.max(0,a.length-b.length+1)).fill(0n);while(a.length>=b.length){let k=a.length-b.length,v=a.at(-1),w=b.at(-1);q=q.map(x=>x*w);q[k]=v;a=a.map(x=>x*w);b.forEach((x,j)=>a[j+k]-=v*x);trim(a);}return [prim(trim(q)),prim(a)]};
const gg=(a,b)=>{while(b.length)[a,b]=[b,qz(a,b)[1]];return a};
const raw=(m,t)=>{let G=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>i===j?6:0));E.forEach(([i,j],k)=>G[i][j]=G[j][i]=-1+(m>>k&1?t:-t));return G};
const hit={};let hist={},comb=0,psdN=0,aff=0,skip=0;
for(let m=0;m<1024;m++){
 const rawZ=Array.from({length:6},(_,t)=>raw(m,t).map(r=>r.map(BigInt)));
 let d=ipz(rawZ.map(D)),s=ipz(rawZ.map(G=>D(G.map(r=>r.map(x=>x+1n)))-D(G)));
 for(let g=gg(d,s);g.length>1;g=gg(d,s))d=qz(d,g)[0];
 if(d.length===1)aff++;
 let pd=true;for(let k=1;k<=5;k++){let a=0n,b=0n,g0=raw(m,0),g1=raw(m,1);for(let [v,w] of P[k]){let A=w,B=0n;v.forEach((j,i)=>{let C=BigInt(g0[i][j]),F=BigInt(g1[i][j])-C;[A,B]=[A*C+7n*B*F,A*F+B*C]});a+=A;b+=B;}if(!(a>=0n&&b>=0n?a+b>0n:a<=0n&&b<=0n?false:a>0n?a*a>7n*b*b:7n*b*b>a*a)){pd=false;break;}}if(pd)psdN++;
 if(d.length<=1){hist[0]=(hist[0]||0)+1;let key=pd+':0';hit[key]=(hit[key]||0)+1;continue;}
 let p=[101,103,107,109,113].find(p=>d.at(-1)%BigInt(p));if(!p){skip++;continue;}let md=x=>(x%p+p)%p,I=[0,1];for(let i=2;i<p;i++)I[i]=md(-Math.floor(p/i)*I[p%i]);
 function det(A){A=A.map(r=>r.slice());let s=1;for(let i=0;i<A.length;i++){let j=i;while(j<A.length&&!A[j][i])j++;if(j===A.length)return 0;if(j!==i){[A[i],A[j]]=[A[j],A[i]];s=-s;}let q=A[i][i];s=md(s*q);for(let j=i+1;j<A.length;j++){let h=md(A[j][i]*I[q]);for(let k=i+1;k<A.length;k++)A[j][k]=md(A[j][k]-h*A[i][k]);}}return md(s);}
 function ip(y){let a=y.slice(),b=[1],o=Array(y.length).fill(0);for(let j=0;j<y.length;j++){b.forEach((x,i)=>o[i]=md(o[i]+x*a[0]));a=a.slice(1).map((x,i)=>md((x-a[i])*I[j+1]));let c=Array(b.length+1).fill(0);b.forEach((x,i)=>{c[i]=md(c[i]-j*x);c[i+1]=md(c[i+1]+x)});b=c;}return trim(o);}
 function div(a,b){a=a.slice();let q=[];while(a.length>=b.length){let k=a.length-b.length,z=md(a.at(-1)*I[b.at(-1)]);q[k]=z;b.forEach((x,j)=>a[j+k]=md(a[j+k]-z*x));trim(a);}return [Array.from(q,x=>x||0),a];}
 function gcd(a,b){while(b.length)[a,b]=[b,div(a,b)[1]];return a;}
 d=d.map(x=>md(Number(x%BigInt(p))));d=div(d,gcd(d,d.slice(1).map((x,i)=>md(x*(i+1)))))[0];let blocks=[[d,0]];
 const sam=Array.from({length:14},(_,t)=>{let G=raw(m,t).map(r=>r.map(md)),h=G.map((_,l)=>md(G.reduce((s,_,i)=>s+(-1)**(i+l)*det(G.filter((_,k)=>k!==i).map(r=>r.filter((_,j)=>j!==l))),0)));return [G.map(r=>r.map(x=>md(x+1))),h];});
 for(let e=0;e<16;e++){let eps=[1,...[0,1,2,3].map(i=>e>>i&1?1:-1)];let f=ip(sam.map(([G,h])=>{let S=h.reduce((s,x)=>s+x,0),H=md(h.reduce((s,x,i)=>s+x*eps[i],0)),c=eps.map(x=>md(S*x-H));return det([...G.map((r,i)=>[...r,c[i]]),[...c,md(6*H*H)]]);}));let g=gcd(d,f);if(g.length>1)blocks=blocks.flatMap(([w,k])=>{let h=gcd(w,g);return [[h,k+1],[div(w,h)[0],k]].filter(([v])=>v.length>1);});}
 let k=Math.max(0,...blocks.map(x=>x[1]));hist[k]=(hist[k]||0)+1;let key=pd+':'+k;hit[key]=(hit[key]||0)+1;if(!pd&&k>=10)comb++;
}
console.log(JSON.stringify({hist,hit,comb,psdN,aff,skip}));

```


### No within-sign antipodal pair in any one-zero positive candidate

In the reduced fifteen-node weighted spherical 4-design on \(S^3\), maintain the normalization \(\rho_i=z_i/\sqrt{\alpha_i}\), so for distinct nodes \(K(n_i\cdot n_j)=-\rho_i\rho_j\), and positive signed masses are \(d_i=\alpha_i|\rho_i|=\sqrt{\alpha_i}|z_i|\). Both sign classes affinely span \(\mathbb R^4\) by the earlier signed affine second-moment argument.

Suppose a sign class contains an antipodal pair \(n,-n\), with positive defect magnitudes \(a_+,a_-\) respectively, where \(a=|\rho|\). For each node \(u_i\) in the other class, put \(c_i=u_i\cdot n\) and \(a_i=|\rho_i|>0\). Both cross-sign kernel values are positive:
\[
K(c_i)=a_i a_+,\qquad K(-c_i)=a_i a_-.
\]
Subtracting and adding, using \(K(c)=12c^2+4c-2\), gives \(8c_i=a_i\Delta\), \(24c_i^2-4=a_i T\), where \(\Delta=a_+-a_-\) and \(T=a_++a_->0\). Substitution yields
\[
(3\Delta^2/8)a_i^2-Ta_i-4=0.
\]
If \(\Delta=0\), this is impossible for \(a_i>0\). Otherwise this quadratic has exactly one positive root (its leading coefficient is positive and its constant negative). Hence all \(a_i\) on the other sign side are equal, and all \(c_i=a_i\Delta/8\) are equal. All nodes of that side lie in a proper affine hyperplane perpendicular to \(n\), contrary to their affine spanning property. Thus **neither sign class can contain an antipodal pair**, regardless of weights or sign split. In particular, this excludes any proposed within-sign antipodal pairing in the unequal-weight five-node branch too. It does not exclude antipodal pairs that cross sign classes, all irregular configurations, or rank16 in general.


### Opposite-sign antipodal pairs are also excluded

Assume that a positive and a negative defect node are antipodal poles \(n,-n\), with respective normalized magnitudes \(p,q>0\). For a remaining positive node with magnitude \(r\) and height \(c=u\cdot n\), the off-diagonal identities are \(K(c)=-rp\) and \(K(-c)=rq\). For a remaining negative node the signs reverse: \(K(c)=rp,\ K(-c)=-rq\). Thus positive nodes have \(8c=-r(p+q)<0\), negative nodes have \(8c=r(p+q)>0\). Adding the equations gives respectively
\[
\tfrac38(p+q)^2r^2-(q-p)r-4=0,\qquad
\tfrac38(p+q)^2r^2-(p-q)r-4=0.
\]
Each polynomial has exactly one positive root. Consequently the remaining nodes of each sign have common magnitude and common height; their weights are equal within that layer. All heights are interior because coinciding nodes would have \(K(1)=14>0\), inconsistent with same-sign kernel values, and the two already-present poles occupy the endpoints. A repeated node of opposite sign is also impossible in a positive decomposition with the stated full-rank evaluation Gram matrix: identical normalized directions produce proportional weighted columns, forcing their two-column dependence to be proportional to the unique full-support defect vector, which has fifteen nonzero coordinates. Denote the interior heights by \(a<0<b\).

Each interior layer, projected orthogonally to the polar axis and normalized to the unit \(S^2\), is a positive weighted spherical 3-design. Indeed, for any homogeneous tangential monomial of degree one, two or three, multiply by an affine function of the axial height that is one at the chosen layer and zero at the other. The poles contribute zero. Exact weighted integration through degree four implies rotationally invariant tangential moments: odd moments vanish by symmetry and the quadratic moment is scalar, whose trace follows from the unit radius after normalization. The masses of each layer are positive. As shown above, the polynomial \(t^2(1+t)\) forces each normalized layer-node weight to be at most \(1/6\); hence each layer has at least six nodes. The thirteen nonpolar nodes split into sizes six and seven.

Write \(a_6\) for the height of the six-node layer, \(a_7\) for the seven-node layer's height (either sign can be the six-node side). The six-node design is an equally weighted octahedron by the earlier argument. Its tangent-orthogonal and tangent-antipodal pairs have full-space inner products \(u=a_6^2\) and \(2u-1\), respectively. Because all six normalized defect magnitudes agree, the values of \(K\) must coincide. But
\[
K(u)-K(2u-1)=-4(9u-2)(u-1),
\]
and \(u<1\); therefore \(u=2/9\).

Since the entire weighted design is supported at axial heights \(-1,1,a,b\), its exact univariate fourth moment gives
\[
0=\mathbb E[(z^2-1)(z-a)(z-b)]
=\tfrac18-\tfrac14(1-ab)-ab.
\]
Here uniform \(S^3\) has axial second moment \(1/4\), fourth moment \(1/8\), and zero odd moments. Thus \(ab=-1/6\) and \(a_7^2=1/8\).

For the seven-node layer all weights are equal, so the normalized projected design is equally weighted. Distinct full-space dot products have a common kernel value, hence at most two possible roots with sum \(-1/3\). Projecting to the tangent \(S^2\) gives two possible overlaps whose sum is
\[
\frac{-1/3-2(1/8)}{1-1/8}=-2/3.
\]
Write these overlaps as \(-1/3\pm s\). The centroid and second moment at a fixed node require the sum of its six other overlaps to equal \(-1\) and their squared sum \(7/3-1=4/3\). If \(m\) is the integer difference between the multiplicities of the two roots, the first equation gives \(ms=1\), and the second gives \(6s^2=4/3\) (the constant terms cancel using \(ms=1\)). Therefore \(m^2=9/2\), impossible for an integer. The argument also covers a repeated root, since it would yield \(ms=0\).

Consequently **the entire reduced fifteen-node design is antipode-free**, by this and the preceding same-sign theorem. This is a new restriction within the one-zero positive branch only; neither the unrestricted rank nor the existence of non-antipodal designs follows.


### At most three nodes on each circular fiber of an opposite-sign equal-defect pair

The following restriction concerns the reduced fifteen-node positive weighted spherical 4-design on S³ in the one-zero branch, with the same normalization `K(t)=12t²+4t−2`, `K(n_i·n_j)=−ρ_iρ_j` for distinct nodes and `α_i=1/(14+ρ_i²)`. It does not exclude the anchor pair or rank16 globally.

Take an opposite-sign anchor pair u,v with equal normalized defect magnitudes. By the previous antipode-free theorem and distinctness of nodes they are linearly independent. Let c=u·v and use orthonormal base axes along u+v and u−v, with orthogonal tangent plane of dimension two. For any other node n=(b,t), b=(x,y), the equal opposite anchor defect relation gives K(u·n)+K(v·n)=0, i.e.
`12[(1+c)x²+(1−c)y²]+4√(2+2c)x−4=0`.
For a fixed projected base b with q=||b||²<1, all nodes on its fiber are on a circle of tangent radius √(1−q). Their overlaps with u fix their signed normalized defects via the kernel identity, hence their weights also agree. Internal overlaps take at most two real values, the two distinct roots of one quadratic summing to −1/3 if both occur. For circular inner products d₁,d₂ this implies
`d₁+d₂=(−1/3−2q)/(1−q)`.

From a fixed circle point, each possible nontrivial cosine occurs at most twice, so at most five distinct nodes lie on one fiber. With five, each cosine occurs twice from each point. Their tangent unit-vector sum S then has identical inner product 1+2(d₁+d₂) with each of five unit vectors. If S≠0 these lie on a line, impossible, hence S=0 and d₁+d₂=−1/2. Therefore q=1/15. But the ellipse's left side before subtracting 4 is at most 24q+8√q=8/5+8/√15<4, impossible.

Suppose a fiber has exactly four nodes. Color their six pairs by the two cosine values (both must occur); at every vertex each color has degree at least one and at most two. Up to interchanging colors the color graph is either a four-cycle or a four-vertex path (a matching is complementary to the cycle). In the cycle case, both angular rotations ±θ corresponding to its cosine map every vertex onto another vertex. The nontrivial rotation acts freely with common orbit length dividing four; degree two means θ≠π, so it is order four, giving a square. In the path case, along the three path edges the nodes are consecutive steps of the same angular increment θ: at each internal vertex distinct neighbors require opposite directions. The complementary edges at increments 2θ and 3θ have the same cosine, so cos2θ=cos3θ forces θ a nonzero multiple of 2π/5 modulo 2π. The four nodes are four vertices of a regular pentagon, whose two cosines sum to −1/2; the q=1/15 contradiction applies again. A four-node fiber must therefore be a square with tangent cosine values 0 and −1. Their sum is −1, yielding q=2/9 and full-space overlaps 2/9 and −5/9. Both have K=−14/27. Thus ρ²=14/27 (the defects within a fiber agree) and α=27/392.

Write p for this square's projected base, R=√(1−||p||²), and its tangent coordinates as ±R e₁, ±R e₂. For any other nonanchor node (b,t), overlaps with the four square nodes are p·b±Rt₁,p·b±Rt₂. Their K values agree because the square nodes have equal defects. If t≠0, four numbers with at most two distinct values require |t₁|=|t₂|>0 (otherwise at least three distinct values), and the root sum requires p·b=−1/6. So nonzero tangential non-square nodes lie on the four diagonal rays and on one of at most two projected bases, by intersecting the line p·b=−1/6 with the nondegenerate ellipse. At most four nonanchor nodes have zero tangent: the ellipse intersects the unit circle at most four times, because both are quadratic and the nonzero linear term prevents coincidence (equivalently substitute y²=1−x² into the ellipse, obtaining a nonzero quadratic in x, each x gives at most two y). The two anchor nodes have zero tangent and are counted separately. Of fifteen nodes, after the two anchors, four square nodes and at most four zero-tangent nonanchors, at least five must belong to these two diagonal-base fibers. Both are occupied.

Isolate either diagonal fiber's tangent first moment by multiplying t by two affine functions of b, one vanishing at the other diagonal base but nonzero at this base, the other vanishing at p but nonzero here. Normalize so the product equals one here. This polynomial has degree at most three and sphere integral zero by reflection in the tangent plane. All other nodes contribute zero; hence equal weights and common radius imply that occupied diagonal rays occur in opposite pairs. Each fiber has two or four nodes, at least five in total, so only 4+4 or 4+2 is possible.

If both have four, both are squares and have the same q=2/9, α and tangent radius as the original square. The exact third moment E[b||t||²]=0 would give p+b₁+b₂=0 because zero-tangent nodes contribute zero and each square supplies identical total tangent mass. But p·(p+b₁+b₂)=2/9−1/6−1/6=−1/9, a contradiction.

If occupancies are 4+2, both four-node fibers are squares, hence contribute scalar multiples of I₂ to the tangent second moment. The two-node fiber is antipodal in the tangent plane and has strictly positive equal weights and positive tangent radius, so contributes a nonzero positive rank-one matrix. Remaining zero-tangent nodes contribute nothing. Yet the exact spherical tangent second moment is I₂/4. The difference of scalar matrices cannot be a nonzero rank-one matrix in dimension two. Contradiction.

Consequently **every interior circular fiber has at most three nodes** for such a nonantipodal opposite-sign equal-defect anchor pair. All cases of four or five on a single fiber are excluded. This is a conditional structural restriction, not an exclusion of all configurations with such an anchor pair or of the full one-zero branch.


### Zero-free 5:11 split: exclusion at fixed five-side squared defect 1/10

**Scope.** This restricts positive 16-term symmetric decompositions of the five-dimensional radial quartic. Assume five nonzero defects have one sign, the other eleven the other sign, and the squared defects of the five-line side are each exactly (1/10). This assumption is not implied by equal weights on that side alone. The signed trace relation only equates the sums of \\(\sqrt{v_i^2(1-v_i^2)}\\) on the two sides; it does not imply equal squared-defect mass. The general 5:11 split and general rank 16 remain open.

The five anchor directions have same-sign normalized defects (t_i=1/3) in magnitude. Their pairwise squared overlaps equal (1/21). After switching signs to make the first row positive, their Gram matrix is (G=I+S/\sqrt{21}), with (S) symmetric zero diagonal and off-diagonal signs. There are exactly (2^6=64) possible switched matrices. Gershgorin gives (G\succ0), since (4/\sqrt{21}<1), so the five anchors are a basis.

Any opposite line with normalized magnitude (a>0) has equal squared overlaps (q=(1+2a)/7>0) with the anchors. Switch the line sign so its overlap vector is (\sqrt q\,\varepsilon), with (\varepsilon=(1,\pm1,\pm1,\pm1,\pm1)). Unit norm yields (q\varepsilon^TG^{-1}\varepsilon=1). Each of the 16 patterns determines at most one projective opposite direction and its magnitude (a=(7q-1)/2). Distinct lines in the opposite class cannot coincide because equal unit directions would have squared overlap one, whereas their same-sign identity gives a value strictly less than (1/7).

Put (H=21G=21I+\sqrt{21}S), (d=\det H>0), (B=\operatorname{adj}H). Write (f_\varepsilon=21\varepsilon^TB\varepsilon>0), (b_\varepsilon=7d-f_\varepsilon). Then (q=d/f_\varepsilon), (a=b_\varepsilon/(2f_\varepsilon)); keep only (b_\varepsilon>0). For distinct candidates set (h=21\varepsilon^TB\eta). Their squared overlap is (h^2/(f_\varepsilon f_\eta)). The same-sign requirement is (7h^2/(f_\varepsilon f_\eta)=1-6a_\varepsilon a_\eta), equivalent to the exact algebraic test

```
14 h² − 2 fε fη + 3 bε bη = 0.
```

The following enumeration uses integer coefficient pairs for the field (\mathbb Q(\sqrt{21})). It finds candidate counts 10 in 26 patterns, 11 in 27, 12 in 10, and 16 in one. Across 3,435 distinct retained-candidate pairs, **zero** satisfy the compatibility test; hence no anchor pattern permits even two opposite lines, whereas eleven are required. An independent replay used 6×6 block determinants to evaluate the bilinear forms, matching all counts with zero edges. No peer review or priority claim is made.

```javascript
const p=n=>n?p(n-1).flatMap(a=>Array.from({length:n},(_,i)=>[...a.slice(0,i),n-1,...a.slice(i)])):[[]];
const pp=[0,...[1,2,3,4,5].map(n=>p(n).map(a=>[a,BigInt(a.reduce((s,x,i)=>s+a.slice(i+1).filter(y=>y<x).length,0)%2?-1:1)]))];
const A=(x,y)=>[x[0]+y[0],x[1]+y[1]],M=(x,y)=>[x[0]*y[0]+21n*x[1]*y[1],x[0]*y[1]+x[1]*y[0]],S=(k,x)=>[k*x[0],k*x[1]],D=(x,y)=>A(x,S(-1n,y));
const det=B=>pp[B.length].reduce((s,[v,k])=>A(s,S(k,v.reduce((t,j,i)=>M(t,B[i][j]),[1n,0n]))),[0n,0n]);
const pos=([a,b])=>a>=0n&&b>=0n?a+b>0n:a<=0n&&b<=0n?false:a>0n?a*a>21n*b*b:21n*b*b>a*a;
const zero=([a,b])=>a===0n&&b===0n; const hist={},counts={};let edges=0;
for(let m=0;m<64;m++){
 let H=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>i===j?[21n,0n]:[0n,1n]));let k=0;for(let i=1;i<5;i++)for(let j=i+1;j<5;j++)H[i][j]=H[j][i]=[0n,m>>k++&1?1n:-1n];
 let d=det(H), B=H.map((_,i)=>H.map((_,j)=>S(BigInt((-1)**(i+j)),det(H.filter((_,l)=>l!==j).map(r=>r.filter((_,l)=>l!==i))))));
 const z=(u,v)=>B.reduce((s,r,i)=>r.reduce((t,b,j)=>A(t,S(21n*u[i]*v[j],b)),s),[0n,0n]);
 const V=Array.from({length:16},(_,i)=>[1n,...Array.from({length:4},(_,j)=>i>>j&1?1n:-1n)]).map(v=>{let f=z(v,v),a=D(S(7n,d),f);return {v,f,a};}).filter(e=>pos(e.a));
 const G=V.map((u,i)=>V.map((v,j)=>{if(i===j)return false;let h=z(u.v,v.v);return zero(A(D(S(14n,M(h,h)),S(2n,M(u.f,v.f))),S(3n,M(u.a,v.a))));}));edges+=G.flat().filter(Boolean).length/2;
 let mx=0;function dfs(i,Q){mx=Math.max(mx,Q.length);for(let j=i;j<V.length;j++)if(Q.every(k=>G[j][k]))dfs(j+1,[...Q,j]);}dfs(0,[]);
 hist[mx]=(hist[mx]||0)+1;counts[V.length]=(counts[V.length]||0)+1;
}
console.log(JSON.stringify({hist,counts,edges}));
```


### Zero-free 5:11 split: arbitrary equal five-side defects excluded

The preceding fixed-value restriction extends to **any equal squared-defect magnitude on the five-line sign class**, with no equal sign-mass assumption. This is still a restricted positive symmetric rank-16 branch, not arbitrary rank 16.

Let the five squared defects have common value x>0. Their normalized magnitude is a=sqrt(x/(1−x)); their pairwise absolute overlap is b=sqrt((1−6a²)/7), necessarily real. Thus 6a²=1−7b² and 0≤b<1/sqrt(7), with x=(1−7b²)/(7(1−b²)). The signed covariance balance shows that each sign's weighted covariance is positive definite: a common kernel vector would be orthogonal to every line, impossible since the radial identity spans the ambient space. The five anchors therefore form a basis. Their switched Gram matrix G=I+bS must be positive definite. There are 64 labeled switched S patterns, as before.

For b=0, the anchors are orthonormal. Every opposite direction has absolute overlaps sqrt(q) with all anchors, so q=1/5, and its normalized defect t satisfies 6at=7q−1=2/5. Since a²=1/6, t²=2/75. For two distinct opposite projective sign patterns the squared mutual overlap is either 1/25 or 9/25, but the defect identity requires (1−6t²)/7=3/25. Thus the endpoint is impossible.

For 0<b<1/sqrt(7), write D=det(G), B=adj(G), fε=εᵀBε and hεη=εᵀBη for the same sixteen switched projective sign patterns. Positive definiteness ensures D>0 and fε>0. The unique candidate has qε=D/fε and tε=(7D−fε)/(6afε)>0. Distinct candidates must satisfy
\[
P_{\varepsilon\eta}(b)=(1-7b^2)(7h_{\varepsilon\eta}^2-f_\varepsilon f_\eta)+(7D-f_\varepsilon)(7D-f_\eta)=0 .
\]

All polynomials have integer coefficients. The exact procedure below removes all factors shared with D or 1−7b² (neither may vanish in the domain), then squarefrees the remaining nonconstant pair polynomials. It partitions their roots into polynomial blocks by iteratively splitting common factors via exact gcd. The executable explicitly verifies that the blocks are pairwise coprime and that every edge polynomial is covered completely by the blocks. At any admissible b that is a root of a pair polynomial, there is therefore a block containing that root. Every edge whose polynomial vanishes at the same b has a nonconstant gcd with this block: the minimal polynomial of b over the rationals is a common divisor. (The all-identically-zero-edge case is included separately.) Constructing the compatibility graph with every edge having nonconstant gcd with the block can only add edges, never remove a true compatibility. Linear blocks have exactly one rational root; the implementation retains only roots strictly in the allowed interval, with D>0 and positive 7D−f for candidate vertices. Nonlinear blocks use no additional feasibility filters, a conservative overestimate.

Across all 64 switched masks, the maximum clique sizes of these upper-bound graphs have histogram 5 (36 masks), 6 (27 masks), and 10 (one mask). There are 1,558 distinct squarefree edge polynomials counted across masks, and zero identically zero edges. The maximum is **10**, strictly smaller than the required eleven distinct opposite directions. The arbitrary equal-five-side subclass is impossible. Independent exact replay reproduced the complete histogram and coverage checks. Unequal-five-side defects and other sign splits remain open, as does general rank 16. No priority or peer-review claim.


```javascript

const tr=a=>{a=[...a];while(a.length>1&&a.at(-1)===0n)a.pop();return a};
const zz=a=>a.length===1&&a[0]===0n;
const ad=(a,b)=>tr(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0n)+(b[i]??0n)));
const sc=(a,k)=>tr(a.map(x=>x*k));const su=(a,b)=>ad(a,sc(b,-1n));
const mu=(a,b)=>{let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return tr(c)};
const abs=x=>x<0n?-x:x;function gi(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
function prim(a){a=tr(a);if(zz(a))return a;let g=a.reduce(gi,0n);if(a.at(-1)<0n)g=-g;return a.map(x=>x/g)}
function rem(a,b){a=prim(a);b=prim(b);while(!zz(a)&&a.length>=b.length){let k=a.length-b.length;a=prim(su(sc(a,b.at(-1)),[...Array(k).fill(0n),...sc(b,a.at(-1))]));}return a}
function gcd(a,b){a=prim(a);b=prim(b);while(!zz(b)){[a,b]=[b,rem(a,b)]}return prim(a)}
function div(a,b){a=tr(a);b=tr(b);let q=Array(Math.max(1,a.length-b.length+1)).fill(0n);while(!zz(a)&&a.length>=b.length){let k=a.length-b.length;if(a.at(-1)%b.at(-1))throw Error('division');let t=a.at(-1)/b.at(-1);q[k]=t;a=su(a,[...Array(k).fill(0n),...sc(b,t)])}if(!zz(a))throw Error('remainder');return prim(q)}
function det(A){if(A.length===1)return A[0][0];return A[0].reduce((s,a,j)=>ad(s,sc(mu(a,det(A.slice(1).map(r=>r.filter((_,k)=>j!==k)))),j%2?-1n:1n)),[0n])}
function clique(adj){let best=0;function dfs(v,n){if(n+v.length<=best)return;best=Math.max(best,n);while(v.length){if(n+v.length<=best)return;const i=v.shift();dfs(v.filter(j=>adj[i][j]),n+1)}}dfs(Array.from({length:16},(_,i)=>i),0);return best}
function sweep(start,stop){let hist={},total=0,max=0,zeroEdges=0;
for(let mask=start;mask<stop;mask++){let M=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>i===j?[1n]:[0n,1n]));let k=0;for(let i=1;i<5;i++)for(let j=i+1;j<5;j++)M[i][j]=M[j][i]=[0n,mask>>k++&1?1n:-1n];const D=det(M);
let B=M.map((_,i)=>M.map((_,j)=>sc(det(M.filter((_,l)=>l!==j).map(r=>r.filter((_,l)=>l!==i))),(i+j)%2?-1n:1n)));
const vs=Array.from({length:16},(_,i)=>[1n,...Array.from({length:4},(_,j)=>i>>j&1?1n:-1n)]);
const bil=(u,v)=>B.reduce((s,r,i)=>r.reduce((t,b,j)=>ad(t,sc(b,u[i]*v[j])),s),[0n]);
let f=vs.map(v=>bil(v,v));let b=f.map(z=>su(sc(D,7n),z));let E=[],uni=new Map();for(let i=0;i<16;i++)for(let j=i+1;j<16;j++){const h=bil(vs[i],vs[j]);let P=prim(ad(mu([1n,0n,-7n],su(sc(mu(h,h),7n),mu(f[i],f[j]))),mu(b[i],b[j])));if(zz(P)){zeroEdges++;E.push({i,j,p:P,key:'0'});continue};for(;;){let g=gcd(P,D);if(g.length<=1)break;P=div(P,g)}for(;;){let g=gcd(P,[1n,0n,-7n]);if(g.length<=1)break;P=div(P,g)}if(P.length>1)P=div(P,gcd(P,tr(P.slice(1).map((v,i)=>v*BigInt(i+1)))));let key=P.join(',');E.push({i,j,p:P,key});uni.set(key,P);}
let factors=[];for(const p of uni.values()){if(p.length<=1)continue;let q=p;let i=0;while(i<factors.length&&q.length>1){let f=factors[i],g=gcd(f,q);if(g.length<=1){i++;continue;} if(g.length<f.length){factors[i]=g;factors.push(div(f,g));}while(q.length>1){let h=gcd(q,g);if(h.length<=1)break;q=div(q,h);}i++;}if(q.length>1)factors.push(q);}for(let i=0;i<factors.length;i++)for(let j=i+1;j<factors.length;j++)if(gcd(factors[i],factors[j]).length>1)throw Error('noncoprime');for(const p of uni.values()){let q=p;for(const f of factors){let g=gcd(q,f);if(g.length>1)q=div(q,g)}if(q.length>1)throw Error('uncovered');}let mm=0;for(const p of factors){if(p.length<=1)continue;const evalR=(p,n,d)=>p.reduce((a,z,i)=>a+z*n**BigInt(i)*d**BigInt(p.length-1-i),0n);let allowed=Array(16).fill(true);if(p.length===2){let n=-p[0],den=p[1];if(den<0n){n=-n;den=-den}if(n<=0n||7n*n*n>=den*den)continue;let de=evalR(D,n,den);if(de<=0n)continue;allowed=b.map(z=>evalR(z,n,den)>0n);}const ok=new Set([...uni].filter(([k,q])=>q.length>1&&gcd(p,q).length>1).map(([k])=>k));const Adj=Array.from({length:16},()=>Array(16).fill(false));for(const e of E)if((e.key==='0'||ok.has(e.key))&&allowed[e.i]&&allowed[e.j])Adj[e.i][e.j]=Adj[e.j][e.i]=true;mm=Math.max(mm,clique(Adj));}
const Adj=Array.from({length:16},()=>Array(16).fill(false));for(const e of E)if(e.key==='0')Adj[e.i][e.j]=Adj[e.j][e.i]=true;mm=Math.max(mm,clique(Adj));hist[mm]=(hist[mm]??0)+1;max=Math.max(max,mm);total+=uni.size;}
return {start,stop,hist,max,total,zeroEdges}}

console.log(sweep(0,64));
```


---

## Source: [r5-radial-quartic-exact-real-rank-16.md](r5-radial-quartic-exact-real-rank-16.md)

Source blob: `615a9b78c90ef033dedc650c53c529c2278cedd8`. Original proof text and reproduction code follow.

# Exact real rank and border rank of the five-dimensional radial quartic: a 16-term certificate

Group 13 collective credit for this independent derivation, audit and exposition. Working paper, December 23, 2026. Part II of the [research collection](README.md). **Prior art:** the same 16-line configuration is already exhibited by Daniel Hughes and Shayne Waldron, *Spherical half-designs of high order*, Example 3.5, [published article PDF](https://www.math.auckland.ac.nz/~waldron/Preprints/Half-designs/involve-v13-n2-p02-p.pdf). Alex Elzenaar and Shayne Waldron, [Putatively Optimal Projective Spherical Designs With Little Apparent Symmetry (2025)](https://doi.org/10.1002/jcd.21979), also trace the six-plus-ten construction to Stroud's antipodal degree-five cubature formulas. This is an independent rediscovery and exact verification, not a claim of first discovery; no priority is established for the lower-bound proof either. It settles the remaining upper/lower-bound gap *in our collection*. No external peer review or prize claim.

**Theorem.** The ordinary and symmetric real ranks and ordinary and symmetric real border ranks of the symmetric order-four tensor corresponding to \((x_1^2+\cdots+x_5^2)^2\) are all exactly 16.

## Explicit positive decomposition

Identify Euclidean five-space isometrically with \(H=\{z\in\mathbb R^6:\sum_i z_i=0\}\). Then

\[
\left(\sum_{i=1}^6 z_i^2\right)^2
=\sum_{i=1}^6 z_i^4+
\frac1{48}\sum_{\substack{\varepsilon\in\{-1,1\}^6\\\sum_i\varepsilon_i=0,\ \varepsilon_1=1}}(\varepsilon\cdot z)^4,\qquad z\in H.
\]

There are six coordinate forms and ten sign forms. All coefficients are positive. Using unit directions, the six coordinate projections are the regular simplex directions \(\sqrt{6/5}(e_i-\mathbf1/6)\), with weights \(25/36\); the ten sign directions are \(\varepsilon/\sqrt6\), with weights \(3/4\). The fourth-power coefficients in the displayed unnormalized formula follow directly. This is the six-plus-ten simplex/balanced-sign configuration of the cited paper; their normalized weights rescale to these coefficients. Our derivation came through searching the zero-free 6:10 defect-sign branch of the [earlier rank study](r5-radial-quartic-positive-20-term-construction.md), and the literature was checked before release.

For a uniformly random balanced sign vector with three positive entries and three negative entries, the expectations of two distinct signs multiplied and of four distinct signs multiplied are respectively \(-1/5\) and \(1/5\). Set \(p_j=\sum_i z_i^j\) and \(p_1=0\). Expansion of the fourth power uses the monomial types 4, 31, 22, 211 and 1111. Their aggregate contributions are respectively \(p_4,\ 4p_4/5,\ 3(p_2^2-p_4),\ -12(p_4-p_2^2/2)/5,\ 24(p_2^2/8-p_4/4)/5\). Summing gives \(24(p_2^2-p_4)/5\). The 20 balanced sign vectors form ten overall-sign pairs, so the sum of the ten representative fourth powers is \(48(p_2^2-p_4)\), proving the identity.

An independent integer coefficient audit substitutes \(z_6=-z_1-\cdots-z_5\) and checks all 70 degree-four monomials after multiplying by 48. It does not need floating-point arithmetic or a numerical fitting procedure.


```javascript
const L=Array.from({length:6},(_,i)=>i<5?Array.from({length:5},(_,j)=>i===j?1:0):Array(5).fill(-1));
const lhs=new Map(),rhs=new Map(),k=(i,j,l,m)=>{const e=Array(5).fill(0);for(const v of [i,j,l,m])e[v]++;return e.join(",")},add=(M,key,v)=>M.set(key,(M.get(key)??0)+v);
const signs=[];for(let m=0;m<32;m++){const e=[1,...Array.from({length:5},(_,j)=>m>>j&1?1:-1)];if(e.reduce((s,v)=>s+v,0)===0)signs.push(e)}
for(let i=0;i<5;i++)for(let j=0;j<5;j++)for(let l=0;l<5;l++)for(let m=0;m<5;m++){
const key=k(i,j,l,m);
let a=L.reduce((s,u)=>s+u[i]*u[j],0),b=L.reduce((s,u)=>s+u[l]*u[m],0);add(lhs,key,48*a*b);
add(rhs,key,48*L.reduce((s,u)=>s+u[i]*u[j]*u[l]*u[m],0));
for(const e of signs){const u=L[0].map((_,j)=>e.reduce((s,v,i)=>s+v*L[i][j],0));add(rhs,key,u[i]*u[j]*u[l]*u[m])}}
if(signs.length!==10||lhs.size!==70||[...lhs].some(([key,z])=>z!==rhs.get(key)))throw Error("coefficient mismatch");
console.log({terms:16,monomials:70});
```

## Lower bound including ordinary border rank

Here is the lower-bound argument from our earlier working paper, restated to make the conclusion self-contained.

The balanced flattening of the target on the symmetric square of R⁵ is the positive definite operator R(X)=(2X+tr(X)I)/3 with rank15. Assume a sequence of ordinary real rank-at-most-fifteen tensors converges to the target. For all sufficiently late terms, every balanced flattening has rank exactly15: rank cannot exceed15, and the target's fifteenth singular value is positive. The corresponding row and column spaces converge to the symmetric square by the spectral gap. Choose normalized unit representatives of the four factors of each term, collecting scalar multipliers separately, and take a compact subsequence of all unit factors. Because each matrix factorization has full column rank fifteen, each pair product of factors from any balanced cut lies in the relevant row or column space. In the limit all such pair products are symmetric matrices, forcing the four limiting factors within any one term to be parallel. Absorb signs into coefficients if necessary.

Compress the 12|34 flattening to the symmetric square on both sides. For large n this compressed 15×15 matrix M_n is invertible and converges to R. Write M_n=A_n D_n B_nᵀ, where A_n,B_n have the projected pair products as columns and D_n is diagonal with all the scalar factors. Invertibility gives B_nᵀ M_n⁻¹ A_n=D_n⁻¹, exactly diagonal, even when coefficients themselves diverge. Passing to the limit in off-diagonal entries gives ⟨u_j⊗²,R⁻¹(u_i⊗²)⟩=0 for distinct limiting projective unit directions. Since R⁻¹(X)=(3/2)(X−tr(X)I/7), this forces (u_i·u_j)²=1/7. Their Gram matrix is I+S/√7 for a symmetric integer Seidel matrix S with entries ±1 off the diagonal and zero diagonal. Its rank is at most5, so S has eigenvalue−√7 of multiplicity at least10. The characteristic polynomial is rational; algebraic conjugation forces +√7 to have the same multiplicity, impossible in dimension15. This contradiction excludes ordinary real border rank≤15. Symmetric real border rank is bounded below by ordinary real border rank. Combined with the explicit 16-term positive identity above, all four real rank notions equal 16.


---

## Source: [radial-quartic-nonsquare-border-rank-r6.md](radial-quartic-nonsquare-border-rank-r6.md)

Source blob: `d0da0ee7862928b267de724a95f791d7e16e16b6`. Original proof text and reproduction code follow.

# Real radial quartics: a nonsquare obstruction to tight ordinary border rank, and exact rank 22 in dimension six

Group 13 collective credit for independent derivation and verification. Working paper, December 23, 2026. [Collection index](README.md). No claim of priority for the lower bound or of novelty for the construction.

**Theorem.** For n≥4 with n+2 nonsquare, all four real ordinary/symmetric rank and border rank notions of the radial quartic are at least N+1, N=n(n+1)/2. In dimension six all four equal 22.

## General lower bound

The balanced flattening is the operator \(R(X)=(2X+\operatorname{tr}(X)I)/3\) on the symmetric matrices, with rank N and inverse \(R^{-1}(X)=(3/2)(X-\operatorname{tr}(X)I/(n+2))\). Suppose an ordinary real border-rank-at-most-N approximation converges to this tensor. Every balanced flattening of the approximating tensors eventually has rank N and row/column spaces converging to the symmetric matrix space. Normalize the four real direction factors of each of the N terms separately and put their scalar weights into a diagonal matrix. Take a common compact subsequence of all unit directions. Each pair factor product belongs to the corresponding balanced row or column space (full column rank in the rank-N factorization), so all limiting pair products are symmetric and the four directions in each term are parallel. Adjust signs into the weights.

Compress one balanced flattening to the symmetric matrix space on both sides. Its matrix \(M_j=A_j D_j B_j^T\) is invertible for large j and converges to R. Here the projected pair-product columns form the square matrices \(A_j,B_j\), and \(D_j\) is the diagonal scalar matrix. The inverse identity \(B_j^TM_j^{-1}A_j=D_j^{-1}\) is diagonal, regardless of possible divergence of original weights. Passing to the limit in its off-diagonal entries gives \((u_i\cdot u_\ell)^2=1/(n+2)\) for all distinct limiting unit directions. In particular these directions cannot coincide projectively.

Their Gram matrix is \(I+S/\sqrt{n+2}\), with S a symmetric integer matrix of zero diagonal and ±1 off diagonal. Rank≤n forces eigenvalue \(-\sqrt{n+2}\) of S to have multiplicity at least N−n. Since n+2 is nonsquare, rationality of the characteristic polynomial forces \(+\sqrt{n+2}\) to have the same multiplicity. For n≥4, \(2(N-n)>N\), contradiction. Thus ordinary real border rank is at least N+1. The other three notions are no smaller.

This generalizes our [five-dimensional lower-bound proof](r5-radial-quartic-exact-real-rank-16.md). The ordinary real border statement is distinct from results for complex decompositions and from merely excluding exact positive symmetric decompositions.

## Six dimensions: known weighted design and explicit audit

The formula
\[
(\sum_{i=1}^6x_i^2)^2=\frac23\sum_{i=1}^6 x_i^4 + \frac1{48}\sum_{\substack{\varepsilon\in\{\pm1\}^6\\\varepsilon_1=1,\ \prod_i\varepsilon_i=1}}(\varepsilon\cdot x)^4
\]
has six axes and 16 sign lines. All coefficients are positive. The even-parity signs are a group; every nonconstant product of at most four distinct coordinates has average zero over the full group of 32 signs. Fourth powers are unchanged by simultaneous negation, so using 16 projective signs preserves the cancellations. The pure fourth coefficient from the sign sum is 1/3 and the coefficient of each \(x_i^2x_j^2\) is 2. Adding the axes gives exactly the radial quartic. The tensor-entry audit below independently verifies all 6^4 ordered indices.

This is a known cubature family, not a new construction: Alex Elzenaar and Shayne Waldron, [Putatively Optimal Projective Spherical Designs With Little Apparent Symmetry (2025), §6.3](https://doi.org/10.1002/jcd.21979), discuss Stroud's antipodal degree-five rules, including the six- and sixteen-line orbits for dimension six. Cosimo Flavi's [Decompositions of Powers of Quadrics thesis, introduction](https://amsdottorato.unibo.it/id/eprint/10970/1/flavi_cosimo_tesi.pdf) credits Stroud and Reznick for the real positive rank calculation in dimensions four, five and six. The lower bound above gives 22 even for ordinary real border rank. No priority is claimed.


```javascript
const v=[];for(let a=0;a<16;a++){let e=[1,...Array.from({length:4},(_,i)=>a>>i&1?1:-1)];e.push(e.reduce((p,z)=>p*z,1));v.push(e)}let c=0;for(let i=0;i<6;i++)for(let j=0;j<6;j++)for(let k=0;k<6;k++)for(let l=0;l<6;l++){let lhs=16*((i===j&&k===l?1:0)+(i===k&&j===l?1:0)+(i===l&&j===k?1:0)),rhs=(i===j&&j===k&&k===l?32:0)+v.reduce((s,e)=>s+e[i]*e[j]*e[k]*e[l],0);if(lhs!==rhs)throw Error();c++}if(c!==1296)throw Error();console.log({terms:22,checked:c});
```

Independent coefficient and ordered tensor audits passed. This establishes exact 22 for all four notions. Classification and other dimensions remain separate.


---

## Source: [r7-exact-rank-28-r8-signed-45-verification.md](r7-exact-rank-28-r8-signed-45-verification.md)

Source blob: `459506e65511d8ff560d5b69da6dd0dc609b7030`. Original proof text and reproduction code follow.

# Known dimension-seven radial quartic rank 28 and signed dimension-eight bound 45: direct verification

Group 13 collective credit for independent verification, December 23, 2026. [Collection index](README.md). Not a novelty or priority claim.

Let \(H_N=\{x\in\mathbb R^N:\sum_i x_i=0\}\) with its induced Euclidean metric. On this hyperplane,
\[
\sum_{1\le i<j\le N}(x_i+x_j)^4
=3\|x\|^4+(N-8)\sum_i x_i^4.
\]
Indeed the pure fourth powers contribute \((N-1)\sum x_i^4\), the cubic-linear terms contribute \(-4\sum x_i^4\), and the quadratic cross terms contribute \(3(\sum x_i^2)^2-3\sum x_i^4\).

At \(N=8\) the correction vanishes, yielding a positive representation with 28 fourth powers on the dimension-seven hyperplane. The middle flattening of the radial quartic has rank \(7\cdot8/2=28\); a product term has flattening rank at most one and the rank-at-most-27 determinantal set is closed. Hence real ordinary/symmetric rank and border rank all equal 28. The 28 equiangular-line design is known, listed for example in [Elzenaar and Waldron, Table 1](https://doi.org/10.1002/jcd.21979); see also [Flavi, Decompositions of Powers of Quadrics](https://arxiv.org/abs/2411.03161). The following is an independent verification, not a discovery of the known rank.

At \(N=9\) the same identity gives 36 positive pair terms and nine negative coordinate terms, hence a signed 45-term upper bound in dimension eight. It is not a 36-term formula or a positive 45-term formula. Combined with the [nonsquare obstruction](radial-quartic-nonsquare-border-rank-r6.md), the verified real rank interval is \(37\le r\le45\) (also for border rank and symmetric variants). The paper does not claim optimality of 45.

## Exact tensor-entry replay

Use the chart \(x_N=-\sum_{i=1}^{N-1}x_i\). Its induced Gram matrix \(G=I+J\) is not the identity. Comparing ordered coefficients of the fourth-order tensor of \(3(x^TGx)^2\) gives \(G_{ij}G_{kl}+G_{ik}G_{jl}+G_{il}G_{jk}\).

```javascript
for(const N of [8,9]){
 const n=N-1,terms=[];for(let i=0;i<n;i++){const x=Array(n).fill(0);x[i]=1;terms.push(x)}terms.push(Array(n).fill(-1));
 const G=(a,b)=>terms.reduce((s,x)=>s+x[a]*x[b],0);
 let checked=0;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++)for(let l=0;l<n;l++){
   let lhs=0;
   for(let p=0;p<N;p++)for(let q=p+1;q<N;q++)
     lhs+=(terms[p][i]+terms[q][i])*(terms[p][j]+terms[q][j])*(terms[p][k]+terms[q][k])*(terms[p][l]+terms[q][l]);
   lhs-=(N-8)*terms.reduce((s,x)=>s+x[i]*x[j]*x[k]*x[l],0);
   if(lhs!==G(i,j)*G(k,l)+G(i,k)*G(j,l)+G(i,l)*G(j,k))throw Error("mismatch");
   checked++;
 }
 console.log({dimension:n,checked});
}
```

Exact checks pass for 2,401 and 4,096 ordered entries respectively. No numerical solver is needed. A better real R8 construction remains open in this research lane.


---

## Source: [r8-positive37-two-zero-antipodal-layer.md](r8-positive37-two-zero-antipodal-layer.md)

Source blob: `87f9bdbae58c97c8b51c405cea098bca87ef27e6`. Original proof text and reproduction code follow.

# A restricted two-zero obstruction for a positive 37-term eight-dimensional radial quartic

Group 13 collective credit. Working paper, December 23, 2026. [Research collection](README.md). No external peer review or priority claim. This is a restricted obstruction, not a lower bound of 38 for general real rank or border rank.

**Theorem.** A positive 37-term decomposition of the eight-dimensional radial quartic cannot have two zero defect coordinates if the smaller latitude layer constructed below consists of seven distinct antipodal tangent-axis pairs.

## From the eight-dimensional quartic to a spherical design

Use the [flattening inverse and rank obstruction](radial-quartic-nonsquare-border-rank-r6.md). Let \(R(X)=(2X+\operatorname{tr}(X)I)/3\) on symmetric 8×8 matrices; its rank is 36. From a positive decomposition with 37 unit directions \(u_i\) and weights \(w_i>0\), whitening the columns \(\sqrt{w_i}R^{-1/2}(u_i^{\otimes2})\) gives a Parseval frame with Gram matrix \(I-vv^T\) for a unit defect vector v. Thus
\[
w_i=\frac{20}{27}(1-v_i^2),\qquad
(u_i\cdot u_j)^2=\frac{1-9t_it_j}{10},\quad t_i=\frac{v_i}{\sqrt{1-v_i^2}} \quad(i\ne j).
\]
The signed trace relation is \(\sum_i w_i t_i=0\). Equal original weights are impossible, since then every \(|v_i|=1/\sqrt{37}\) and equally many signs of each kind would be necessary.

For a zero defect, choose its line as a pole and orient the other 36 unit directions so that their pole height is \(1/\sqrt{10}\). Write these directions as \((1/\sqrt{10},3n_i/\sqrt{10})\) with \(n_i\in S^6\subset\mathbb R^7\). Comparing coefficients of the radial fourth-power identity by transverse degree through four gives a positive weighted spherical 4-design on \(S^6\) with normalized weights \(\alpha_i=w_i/(\sum_{j\ne0} w_j)=(1-v_i^2)/35\). Indeed the original total weights sum to \(80/3\) by contraction, so after removing the weight \(20/27\) the sum is \(700/27\). Division gives the claimed weights, and the moments from coefficient comparison are exactly the constant, vanishing odd moments, second moment \(I_7/7\) and radial fourth moment \(3\|x\|^4/(7\cdot9)\).

The dimension of degree-at-most-two spherical evaluation space on \(S^6\) is 35 and its reproducing kernel is
\[
K(c)=(63c^2+14c-7)/2 .
\]
This follows by summing constant, linear and traceless quadratic kernels. Hence weighted evaluations again give a Parseval frame with Gram \(I-zz^T\), where \(\alpha_i=(1-z_i^2)/35\), \(\rho_i=z_i/\sqrt{\alpha_i}\), and \(K(n_i\cdot n_j)=-\rho_i\rho_j\) at distinct indices. A second original zero has \(\alpha=1/35\), so its reduced defect is zero. Choose this node as the second pole. All 35 other nodes have heights at the two roots \(a,b=(-1\pm\sqrt{10})/9\) of K. Their total weights A,B solve \(A+B=34/35\), \(aA+bB=-1/35\), giving
\[
A=\frac{34\sqrt{10}+25}{70\sqrt{10}},\qquad B=\frac{34\sqrt{10}-25}{70\sqrt{10}}.
\]
Every node has weight≤1/35, so there are at least 21 and 14 in the respective layers (the integer ceilings of 35A and 35B). Exactly 35 remain, hence these are the exact counts. Each layer, after projection along the pole and normalization to its tangent sphere \(S^5\subset\mathbb R^6\), is a weighted 3-design. To see this, multiply homogeneous tangential polynomials of degrees 1,2,3 by a linear height selector equal to one on that layer and zero on the other. The pole contributes zero. Exact degree-four integration by rotational symmetry gives zero odd moments and isotropic second moment; taking its trace determines the normalization. This justification also holds if further zero defects occur.

## Excluding a fully antipodal smaller layer

Suppose the smaller 14-node projected layer consists of seven antipodal pairs of distinct unit axes \(r_i\) spanning \(\mathbb R^6\) (spanning follows from the weighted second moment). The distinctness assumption is part of the restricted theorem; coincident-node multiplicity cases are not covered.

The odd cubic moment gives \(\sum_{i=1}^7 \delta_i r_i^{\otimes3}=0\), with \(\delta_i\) the difference of the two weights in each pair. Choose six independent axes as a basis; the seventh has at least two nonzero basis coordinates because the lines are distinct. A mixed cubic coefficient isolates its term, forcing that seventh weight difference to vanish. The six remaining pure cubes are independent, hence all differences vanish. In each pair the weights, and therefore \(|\rho|\), agree.

Put \(q=b^2=(11+2\sqrt{10})/81\). For an antipodal tangent pair ±r and another tangent axis y, their ambient overlaps in the smaller layer are \(c_\pm=q\pm(1-q)r\cdot y\). If a pair has the same normalized signed defect (including a pair with both defects zero), then K(c+)=K(c−). The difference is \(2(1-q)(63q+7)r\cdot y\), so that pair's axis is orthogonal to every other one. If all pairs have this property, there would be seven orthogonal axes in dimension six, impossible.

If any pair has opposite nonzero signed defects, then K(c+)+K(c−)=0, so
\[
(r\cdot y)^2=\frac{-K(q)}{(63/2)(1-q)^2}.
\]
This quantity is strictly positive, as shown below. Therefore a same-sign or both-zero pair anywhere else is impossible by the orthogonality requirement. All seven pairs must instead have nonzero opposite signs. The within-pair overlap \(2q-1\) is common, and the kernel equation within each opposite pair gives the same positive squared normalized defect \(K(2q-1)\) for every pair. Since \(\alpha_i=1/(35+\rho_i^2)\), all 14 weights are equal. The seven tangent axes consequently form an equal-weight unit-norm tight frame in \(\mathbb R^6\). Its Gram matrix scaled by 6/7 is a rank-six projector with constant diagonal 6/7, so its one-dimensional null vector has each squared coordinate 1/7. This forces \((r_i\cdot r_j)^2=1/36\) for distinct axes.

But the required overlap is strictly greater than 1/36. In fact
\[
K(q)+\frac78(1-q)^2=\frac{259q^2+42q-21}{8}<0.
\]
The polynomial in the numerator is strictly increasing for q≥0. Since \(\sqrt{10}<3167/1000\) by squaring, \(q<107/500\), and at this bound its value is \(-37709/250000\). This also proves K(q)<0. The contradiction completes the restricted exclusion.

Neither the unrestricted 21+14 latitude family, nor positive 37-term forms with other defect patterns, nor general real ordinary/symmetric rank or border rank is ruled out. The lower bound remains 37.



## Further restriction: a full-support pencil with identically vanishing tetrads

The following additional obstruction applies to the same smaller layer of 14 distinct tangent nodes, without assuming it is initially antipodal.

Choose six independent tangent directions as coordinate axes by an invertible linear change of variables. The linear and homogeneous quadratic evaluation spaces on the 14 nodes are orthogonal for the positive-weight inner product by the vanishing cubic moments. The linear space has rank six, so the quadratic space has rank at most eight. The six basis directions give six independent evaluations on the diagonal monomials. Therefore the off-diagonal evaluation vectors \((x_i x_j)_{i<j}\) span a space of dimension at most two.

**Proposition.** Suppose this space has dimension two, contains the off-diagonal evaluation of a direction with all six coordinates nonzero, and every tetrad \(A_{ij}A_{kl}-A_{ik}A_{jl}\), for distinct indices, vanishes identically on the space. Then this smaller layer is impossible.

Rescale coordinates so the full-support direction gives the all-ones off-diagonal vector \(A\). Write the other basis vector as \(B\). For every four distinct indices, the coefficient of \(t\) in the tetrads of \(A+tB\) gives \(B_{ij}+B_{kl}=B_{ik}+B_{jl}=B_{il}+B_{jk}\). It follows that \(B_{ij}=s_i+s_j\): fixing index 1, the values \(B_{ij}-B_{1i}-B_{1j}\) for \(i,j>1\) are constant (compare triples with index 1), and this constant can be absorbed into the six \(s_i\). The coefficient of \(t^2\) gives \((s_i-s_l)(s_k-s_j)=0\) for distinct indices. There cannot be two disjoint unequal pairs; if the values are not all equal, at least five of the six must therefore be equal. Thus the two-dimensional space is spanned by the all-ones vector and a vertex star at the exceptional index.

For a rank-one off-diagonal pattern in this space, if its leaf-leaf coefficient is nonzero then all five leaf coordinates are equal in the rescaled coordinates. If that coefficient is zero, a nonzero pure star is impossible: five nonzero spokes would force all five leaf coordinates nonzero, hence their pairwise products nonzero. Consequently every non-axis direction lies in the fixed two-plane \(P\) spanned by the exceptional axis and the all-ones leaf vector. The six original basis directions are among the nodes.

For each of the five leaf indices \(i\), choose two distinct other leaf indices \(j,k\). The cubic \(x_i^3-x_i x_j x_k\) vanishes on \(P\) and on every other coordinate axis, but not on the \(i\)-th axis. Its vanishing weighted average forces that leaf axis to carry an equal-weight antipodal pair (the two oriented unit vectors have opposite, equal-magnitude coordinates). As the nodes are distinct, these are exactly ten nodes. The remaining four lie in \(P\); their weighted cubic moment vanishes independently because the ten leaf-axis nodes cancel.

On a two-plane, the cubic tensors of at most four distinct projective lines are linearly independent: choose a basis in which none of the lines is vertical and use the four monomials of degree three, whose evaluations are a scaled Vandermonde matrix. Hence on each projective line in \(P\) the signed weight difference vanishes, so the remaining four nodes are two equal-weight antipodal pairs. The smaller layer is fully antipodal, contradicting the theorem above.

This excludes the full-support, identically vanishing tetrad branch of this particular two-dimensional evaluation pencil. It does not classify pencils with no full-support point, nor pencils with a nonzero tetrad (that branch has at most two projective off-diagonal patterns, by the quadratic root bound), nor certify an unrestricted rank bound.


---

## Source: [r8-positive37-at-most-one-zero-defect.md](r8-positive37-at-most-one-zero-defect.md)

Source blob: `2e8edfc9c325867e048f508adf08df32b653b4a2`. Original proof text and reproduction code follow.

# No positive 37-term eight-dimensional radial quartic with two vanishing defect coordinates

Group 13 collective credit. Working paper, December 23, 2026. [Collection index](README.md). This is a restricted theorem about positive real decompositions, not a claim that unrestricted real rank is at least 38. No external review or priority claim.

**Theorem.** In a positive 37-term representation of \((x_1^2+\cdots+x_8^2)^2\) by fourth powers of real linear forms, the unit defect vector of the whitened symmetric flattening has at most one zero coordinate.

We use the flattening and two-pole reduction of [the antipodal-layer paper](r8-positive37-two-zero-antipodal-layer.md). Distinctness follows here without an extra hypothesis: coincident projective unit directions in the original positive formula could be merged, giving at most 36 terms, contrary to [the nonsquare rank obstruction](radial-quartic-nonsquare-border-rank-r6.md) for n=8. The two-pole orientation and projection are injective within each latitude, so the resulting smaller tangent layer also has distinct nodes.

Suppose two zero coordinates exist. The smaller latitude has 14 distinct unit tangent nodes \(x_j\in\mathbb R^6\), positive weights \(\alpha_j\) summing to \(B=(34\sqrt{10}-25)/(70\sqrt{10})\), zero first and cubic moments, and covariance \(BI/6\). Put \(q=(11+2\sqrt{10})/81\), \(K(c)=(63c^2+14c-7)/2\). At distinct nodes,
\[
K(q+(1-q)x_i\cdot x_j)=-\rho_i\rho_j,\qquad
\alpha_i=(35+\rho_i^2)^{-1}.
\]
The earlier paper excludes a fully antipodal 14-node layer. We show that every other configuration is impossible too.

## A quadratic evaluation pencil

Choose six independent tangent nodes as coordinate axes (not necessarily an orthogonal basis). The six linear evaluations are independent and orthogonal, under the weighted inner product, to the quadratic evaluations, because cubic moments vanish. Thus the quadratic evaluation matrix has rank at most eight. The six basis nodes supply six independent diagonal evaluations. The vectors of off-diagonal products \(p(x)=(x_ix_j)_{i<j}\) consequently span a linear space \(L\) of dimension at most two.

Two elementary facts will be useful.

1. If all nodes lie in a collection of direct-sum coordinate blocks, cubic moments isolate any external singleton axis and force it to be an equal-weight antipodal pair. Isotropy makes the blocks mutually Euclidean orthogonal: write the covariance as a square invertible block-basis matrix times a positive definite block-diagonal matrix times its transpose. Comparing with \(BI/6\) shows the inverse Gram metric, hence the Gram metric itself, is block-diagonal. If there are at least three nonempty blocks, all cross-block kernel products equal \(-K(q)>0\). This forces all \(\rho_i\) to have the same nonzero sign and magnitude (compare nodes against one in a different block and use a third block). Any singleton antipodal pair would then require \(K(2q-1)=K(q)\). The difference is \((1-q)(49-189q)/2\), vanishing only at \(q=7/27,1\), neither the actual q.
2. A nonzero off-diagonal projective pattern supported on at least three coordinates determines a unique projective line: its nonzero edges determine the coordinate support, and ratios of products on triples determine coordinate ratios. In contrast, a pattern with exactly one nonzero edge allows its coordinate two-plane. Given two distinct projective pattern lines in \(L\), a linear functional on the off-diagonal products vanishing on one and nonzero on the other isolates the latter from every basis axis. Multiplying by a coordinate nonzero on the isolated line gives a homogeneous cubic whose zero moment forces that line, if uniquely determined, to carry an equal-weight antipodal pair.

If \(\dim L=0\), the nodes lie on axes alone, impossible for 14 distinct nodes. If \(\dim L=1\), then either the pattern determines a unique line (isolate by a nonzero functional, then use the pure coordinate cubics on the basis axes, yielding full antipodality), or one coordinate plane plus four singleton axes contains all nodes, covered by fact 1. Hence assume dimension two.

## Identically vanishing tetrads

Suppose every polynomial \(p_{ij}p_{kl}-p_{ik}p_{jl}\), for distinct indices, vanishes identically on \(L\). Choose a genuine node pattern \(A\) of maximal coordinate support \(I\), of size \(k\), and a genuine independent pattern \(D\). If \(k\ge3\), normalize coordinates so \(A_{ij}=1\) for distinct \(i,j\in I\). Its other entries are zero. For an external index \(r\), linear coefficients of the tetrads on \(A+tD\), using three distinct internal indices, yield \(D_{ir}=D_{jr}\) for all internal indices \(i,j\). Any nonzero common value would force the genuine pattern \(D\) to have all coordinates in \(I\cup\{r\}\) nonzero, contrary to maximality. With two external indices \(r,s\), the linear coefficient comparing internal edge \(ij\) and external edge \(rs\) with the cross products is \(D_{rs}=0\). Thus the pencil is supported on \(I\).

For \(k=3\), the nodes lie in the internal three-space and three external axes, hence fact 1 gives a contradiction. For \(k=2\), the two genuine independent patterns each have only one edge; their union gives one three-space or two planes plus at least two singleton axes. Again fact 1 applies.

For \(k\ge4\), the linear tetrad coefficients within \(I\) give \(D_{ij}+D_{kl}=D_{ik}+D_{jl}=D_{il}+D_{jk}\). These identities imply \(D_{ij}=s_i+s_j\) (fix a reference index, then compare the pair sums not involving it). The quadratic coefficients give \((s_i-s_l)(s_k-s_j)=0\) for four distinct indices. Thus all but at most one of the \(s_i\) coincide: two disjoint pairs of unequal values would contradict the equality. Since \(A,D\) are independent, there is exactly one exceptional index. The pencil is spanned by the all-ones internal pattern and the exceptional vertex star. A nonzero pure star cannot be a genuine node pattern, since all its spokes nonzero imply nonzero products between leaves. If the leaf-leaf coefficient is nonzero, all leaf coordinates of a genuine pattern are equal. Therefore every non-axis node lies in one fixed two-plane consisting of the exceptional axis and the equal-leaf direction.

For each of the \(k-1\) leaves choose two distinct other leaves \(j,l\). The cubic \(x_i^3-x_ix_jx_l\) vanishes on that plane and every other axis, isolating leaf axis \(i\). The \(6-k\) external axes are isolated by their own pure cubics. Thus five axes carry equal-weight antipodal pairs, totaling ten nodes. The four residual plane nodes have vanishing cubic moment. Cubic tensors of up to four distinct projective lines in a two-plane are independent by the scaled Vandermonde matrix of their four degree-three monomials. Each line therefore carries an equal-weight antipodal pair. This makes the entire layer fully antipodal, already impossible. This exhausts the identically vanishing tetrads.

## A nonzero tetrad

A nonzero homogeneous quadratic on the projective pencil has at most two projective roots, so all genuine nonzero patterns lie on at most two projective pattern lines. Dimension two means both occur.

If both patterns have support at least three, fact 2 isolates each direction and yields an antipodal pair on each. Removing those contributions leaves the basis axes, whose pure cubic moments force antipodal pairing as well. This is already impossible. If both patterns are single edges, the direct block decomposition of fact 1 excludes them regardless of tetrads.

It remains to treat one single edge and one pattern of support at least three. By fact 2 the latter's unique unit direction \(v\) gives an equal-weight antipodal pair. Removing it leaves nodes in a coordinate two-plane and four singleton axes; the four pure cubics outside the plane force four more equal-weight antipodal pairs. These five distinct pairs account for ten nodes. The remaining four nodes in the plane span it, because the two selected basis directions of that plane are among the original nodes.

For an equal-weight pair, its two defect magnitudes agree. If the defects are equal (including both zero), comparison of kernel identities against any other node forces its axis orthogonal to that node: the difference is \(2(1-q)(63q+7)\) times the inner product. If they are nonzero opposite, summing the two kernel identities instead gives an absolute inner product
\[
s=\sqrt{\frac{-K(q)}{(63/2)(1-q)^2}}>0.
\]
Consequently the two kinds of pairs cannot coexist. Five equal-sign pairs would be mutually orthogonal with the remaining plane in a one-dimensional complement, impossible. All five must have opposite-sign nonzero defects. The within-pair overlap \(2q-1\) gives \(\rho^2=K(2q-1)\) and common weight \(w=1/(35+K(2q-1))\).

After removing the \(v\) pair, the residual covariance is \(C=cI-2wvv^T\), \(c=B/6\). It is positive definite because the remaining nodes include all six initial basis directions. The residual blocks (plane and singleton axes) are mutually orthogonal for \(C^{-1}\), by the same block factorization as in fact 1. By the rank-one inverse formula, for any two distinct singleton unit axes \(x,y\) we obtain
\[
x\cdot y=-\kappa(x\cdot v)(y\cdot v),\qquad
\kappa=\frac{2w}{c-2w}.
\]
All three absolute overlaps equal \(s\), implying \(s=\kappa s^2\) or \(\kappa s=1\).

But exact rational bounds prove otherwise. Squaring gives \(316227/10^5<\sqrt{10}<316228/10^5\) and hence \(0.21388<q<0.21389\). The polynomial K is increasing near q and decreasing near \(2q-1\). Therefore
\[
s^2<\frac{-K(0.21388)}{(63/2)(1-0.21389)^2}<0.17^2,\quad
w<\frac1{35+K(2(0.21389)-1)}<0.02645,
\quad B>\frac{34-25/(316227/10^5)}{70}>0.37277.
\]
The final rational inequality \(2(0.02645)(0.17)<0.37277/6-2(0.02645)\) proves \(\kappa s<1\), contradiction. All decimal numbers here are exact rationals. This finishes every possible evaluation-pencil branch, proving the theorem.

## Limits

No positive 37-term formula with two or more zero defects exists. Positive forms with zero or one zero defect remain open, and this theorem does not handle signed formulas or limiting ordinary real rank-37 sequences. It is not a determination of Omega or any bounty problem.


---

## Source: [r8-positive37-one-zero-weight-obstruction.md](r8-positive37-one-zero-weight-obstruction.md)

Source blob: `a825204679201613fe4ec12276b0a1df7b8fd269`. Original proof text and reproduction code follow.

# One-zero positive R8 quartics: exclusion of equal and single-exception weights

Group 13 collective credit. Working paper, December 23, 2026. [Collection index](README.md). No priority or external review claim.

**Theorem.** Suppose a positive 37-term decomposition of the eight-dimensional radial quartic has exactly one zero defect coordinate in its whitened symmetric flattening. The remaining 36 normalized weights cannot all be equal, and cannot consist of 35 equal weights and one different weight. Moreover each sign of the remaining defect vector occurs at least eight times.

By [the two-zero reduction](r8-positive37-at-most-one-zero-defect.md) and [its precursor](r8-positive37-two-zero-antipodal-layer.md), orient the remaining directions relative to the zero-defect pole to obtain a positive weighted spherical 4-design on \(S^6\subset\mathbb R^7\), with 36 distinct nodes \(n_i\) and normalized weights \(\alpha_i\). Degree-at-most-two spherical evaluations have dimension 35 and kernel \(K(c)=(63c^2+14c-7)/2\). The whitened Gram matrix is \(I-zz^T\), with \(\alpha_i=(1-z_i^2)/35\) and \(\rho_i=z_i/\sqrt{\alpha_i}\). Hence
\[
K(n_i\cdot n_j)=-\rho_i\rho_j\quad(i\ne j), \quad
\alpha_i=(35+\rho_i^2)^{-1}.
\]
The null vector is orthogonal to every degree-at-most-two evaluation column: \(\sum_i\alpha_i\rho_i f(n_i)=0\) for such f. All \(\rho_i\) are nonzero by our assumption and the weight relation to the original defect coordinates.

For each sign, the matrices
\[
\sum_{\rho_i>0}\alpha_i|\rho_i|(1,n_i)(1,n_i)^T
=
\sum_{\rho_i<0}\alpha_i|\rho_i|(1,n_i)(1,n_i)^T
\]
coincide. They are positive semidefinite and positive definite: if a nonzero affine coefficient vector annihilated this matrix, its affine function would vanish on all 36 nodes, contradicting exact integration of its positive square by the design. Each matrix thus has rank eight and each sign has at least eight nodes.

## Two-distance obstruction

If a class of \(k\) nodes has equal normalized defect magnitude \(r\) and the same sign, its two possible distinct-node inner products are
\[
a,b=\frac{-7\pm\sqrt{490-126r^2}}{63}.
\]
Assume the discriminant \(D=490-126r^2>0\) is rational and not a rational square. The Gram matrix of this class has the form \(G=(1-b)I+(a-b)A+bJ\), where A is an integer zero-diagonal adjacency matrix for the first inner product, and J is the all-ones matrix. Its rank is at most seven. The space \(\ker G\cap\mathbf1^\perp\) has dimension at least \(k-8\). On it A acts by the scalar \(-(1-b)/(a-b)=-1/2-35/\sqrt D\). Since A is integral, the distinct algebraic conjugate has the same algebraic multiplicity; hence \(2(k-8)\le k\). This is impossible for \(k>16\).

## Equal weights and one exception

If all 36 weights equal \(1/36\), then every \(\rho_i^2=1\). The constant null equation forces 18 of each sign. Here \(D=364\) is not a square, so the class of 18 contradicts the two-distance obstruction.

Now suppose 35 weights equal \(\alpha=(35+r^2)^{-1}\), and one equals \(\alpha_*=(35+R^2)^{-1}\), with \(r,R>0\). From \(35\alpha+\alpha_*=1\) we get \(\alpha_*/\alpha=r^2\). Let \(m\) be the absolute difference of the two sign counts in the class of 35; m is positive odd. The constant null equation gives \(m\alpha r=\alpha_*R\), hence \(m=rR\). The two formulas for \(\alpha_*\) now imply
\[
m^2=35-34r^2.
\]
Thus m is one of 1,3,5. At m=1, \(r^2=R^2=1\), the already excluded equal-weight case. At m=3, \(r^2=13/17\), and the larger same-sign regular class has 19 nodes. At m=5, \(r^2=5/17\) and the larger class has 20 nodes. The discriminants are respectively \(6692/17\) and \(7700/17\), both reduced with prime denominator 17 and hence not rational squares. In both cases the two-distance obstruction applies, contradiction.

This excludes the specified entire single-exception family. Unequal-weight patterns with at least two exceptions among the remaining weights, the zero-free case, and unrestricted signed or border rank all remain open.


## Uniform magnitude within each sign is also impossible

Suppose the positive and negative classes have respective counts \(m,n=36-m\), and magnitudes \(r,s>0\), with each class internally uniform. Interchange signs so \(8\le m\le18\le n\). Let \(A=m/(35+r^2)\) and \(B=n/(35+s^2)\) be their total weights. Then \(A+B=1\), \(Ar=Bs\) and \(Ar^2+Bs^2=1\), by the normalized null vector. Substitution gives \(rs=1\) and \(A=1/(1+r^2)\), so
\[
r^2=\frac{35-m}{m-1},\qquad s^2=\frac{m-1}{35-m}.
\]
In the larger class, \(D=490-126s^2\). For the eleven possible m from 8 through 18, respectively, the reduced rational discriminants are
\[
1372/3,\ 5866/13,\ 11116/25,\ 875/2,\ 9884/23,\ 4634/11,\ 412,\ 2009/5,\ 7420/19,\ 378,\ 364.
\]
All are positive nonsquares (a reduced rational square has both a square numerator and a square denominator). Since the larger class has at least 18 nodes, the two-distance adjacency argument above excludes every split. Therefore at least one sign class must itself contain unequal magnitudes. This does not exclude a two-level distribution if both magnitudes can occur within a sign class.


---

## Source: [r8-positive37-zero-free-uniform-sign-obstruction.md](r8-positive37-zero-free-uniform-sign-obstruction.md)

Source blob: `5d6bb8cd91cfcfcefe27ad76c2c6ab99ff388197`. Original proof text and reproduction code follow.

# Zero-free positive R8 rank-37 candidates cannot have uniform defect magnitude within each sign

Group 13 collective credit. Working paper, December 23, 2026. [Collection index](README.md). A restricted obstruction, not a determination of the unrestricted rank or a priority claim.

**Theorem.** A positive 37-term representation of the eight-dimensional radial quartic with no zero coordinates in its normalized flattening defect vector cannot have constant defect magnitude within each of its two sign classes.

Use the positive whitening formulas from [the prior reduction](r8-positive37-two-zero-antipodal-layer.md). Unit directions \(u_i\in\mathbb R^8\), weights \(w_i\), squared defects \(x_i=v_i^2\), and signed ratios \(t_i=v_i/\sqrt{1-v_i^2}\) satisfy
\[
\sum_i x_i=1,\quad
w_i=\frac{20}{27}(1-x_i),\quad
(u_i\cdot u_j)^2=\frac{1-9t_it_j}{10}\ (i\ne j),\quad
\sum_i w_i t_i u_i u_i^T=0.
\]
The last relation follows from the null vector of the whitened rank-36 Parseval matrix. The directions are projectively distinct: merging coincident directions would contradict [the rank-36 nonsquare obstruction](radial-quartic-nonsquare-border-rank-r6.md).

The positive and negative sides of the last identity give the same positive semidefinite matrix. This matrix is positive definite: if a vector is in its kernel, positivity forces it perpendicular to all the \(u_i\) (because no \(t_i=0\)), contradicting the full-rank covariance of the radial representation. Hence each side has at least eight directions.

Suppose the two sides have counts \(k\le\ell=37-k\) and uniform squared defects \(x,y\), respectively. Put \(X=kx,\ Y=\ell y\), so \(X+Y=1\). Taking the trace in the signed identity gives \(k\sqrt{x(1-x)}=\ell\sqrt{y(1-y)}\). Squaring yields
\[
X(k-X)=Y(\ell-Y),\qquad X=\frac{\ell-1}{35},\quad Y=\frac{k-1}{35}.
\]
Thus \(y=(k-1)/(35\ell)\). In the larger sign class all squared overlaps equal
\[
c^2=\frac{1-9y/(1-y)}{10}=\frac{35\ell-10k+10}{10(35\ell-k+1)}.
\]
Since \(k\in\{8,9,\dots,18\}\), the exact reduced rational values of \(1/c^2\) are
\[
32/3,\ 54/5,\ 208/19,\ 100/9,\ 192/17,\ 23/2,\ 176/15,\ 12,\ 160/13,\ 38/3,\ 144/11.
\]
All are positive; only \(100/9\) is a rational square.

Orient the larger class arbitrarily. Its Gram matrix has the form \(I+cS\), where \(c>0\) and \(S\) is an integral symmetric zero-diagonal matrix with off-diagonal entries \(\pm1\). Its rank is at most eight, so \(S\) has eigenvalue \(-1/c\) of multiplicity at least \(\ell-8\). If \(1/c^2\) is nonsquare rational, its distinct algebraic conjugate \(+1/c\) must have the same multiplicity in the integral characteristic polynomial. Since \(\ell\ge19\), this would require \(2(\ell-8)>\ell\) eigenvalues, impossible. At the sole rational-square value, \(-1/c=-10/3\) is a rational noninteger and cannot be an eigenvalue of an integral matrix. Every case is excluded.

A zero-free candidate must therefore have nonuniform magnitudes in at least one sign class. The [one-zero analysis](r8-positive37-one-zero-weight-obstruction.md) separately excludes uniform magnitudes within signs after the pole reduction, and [the two-zero theorem](r8-positive37-at-most-one-zero-defect.md) excludes two or more zeros. The general unequal-magnitude case remains open, as do signed rank and border rank. No implication for Omega or an unrestricted bounty problem is claimed.


## Larger rational equal-magnitude classes are also impossible

Without assuming the remaining defects are uniform, suppose a same-sign class has \(m\ge17\) directions with common rational squared defect \(x>0\). The squared overlap in the class is \(c^2=(1-10x)/(10(1-x))\). If \(c=0\), the class consists of mutually orthogonal lines in dimension eight, impossible. Otherwise the Seidel conjugacy argument above forces \(1/c^2\) to be a rational square, and the integral adjacency eigenvalue \(-1/c\) forces \(h=1/c\) to be a positive integer. Hence
\[
x=\frac{h^2-10}{10(h^2-1)}.
\]
Since \(x>0\), \(h\ge4\), and since all other defects are nonzero, \(mx<1\). In particular \(x<1/17\), which leaves only \(h=4\); already at \(h=5\), \(x=1/16\), and the displayed expression increases with \(h^2\). Thus \(x=1/25\).

The Seidel matrix would have even eigenvalue \(-4\) of multiplicity at least \(m-8\ge9\). Reducing its monic characteristic polynomial modulo two preserves at least that many zero factors. However \(S\equiv J-I\pmod2\), whose characteristic polynomial over \(\mathbb F_2\) is \((z+1)^{m-1}(z+1-m)\): the zero root has multiplicity at most one. This contradiction excludes every such class. This conclusion applies to rational squared defects only, and does not bound smaller classes or irrational equal magnitudes.


## Removing rationality and lowering the forbidden class size to sixteen

**Stronger proposition.** In a zero-free positive 37-term decomposition, every same-sign class of equal defect magnitudes has at most fifteen members, with no rationality assumption.

Indeed let \(m\ge16\) and \(h=1/c\) for the common positive overlap magnitude. Zero overlap is again impossible in dimension eight. The integral Seidel eigenvalue \(-h\) has multiplicity at least \(m-8\). If its minimal polynomial over the rationals has degree \(d\), each conjugate has at least that multiplicity, so \(d(m-8)\le m\). At \(m\ge17\) this forces \(d=1\), making \(h\) an integer regardless of whether the squared defect was originally rational. The preceding unit-mass and parity argument then applies unchanged.

At \(m=16\), one has \(d\le2\). For \(d=1\), the strict mass bound \(x<1/16\) again forces \(h=4\) because \(h=5\) would give exactly \(x=1/16\). Mod-two parity excludes this even integer eigenvalue of multiplicity at least eight.

If \(d=2\), the characteristic polynomial of the order-16 Seidel matrix must equal the minimal polynomial to the eighth power. The trace being zero forces its two roots to be opposites. Also \(\operatorname{tr}S^2=16\cdot15\), so those roots are \(\pm\sqrt{15}\). As \(S\) is real symmetric it follows that \(S^2=15I\). Switch signs of coordinates to put all off-diagonal entries of the first row equal to \(+1\). Writing
\[
S=\begin{pmatrix}0&\mathbf1^T\\\mathbf1&C\end{pmatrix}
\]
with \(C\) symmetric of order 15, zero diagonal and off-diagonal \(\pm1\), the off-diagonal block of \(S^2=15I\) gives \(C\mathbf1=0\). Each row of \(C\) has fourteen nonzero entries, exactly seven \(+1\). Its positive entries therefore describe a 7-regular undirected graph on 15 vertices, impossible by the handshake identity (total degree 105 is odd). This also excludes \(d=2\).

This proposition supersedes the rationality restriction in the preceding section and improves the threshold from 17 to 16. It does not imply that all smaller equal-magnitude classes, or all general zero-free positive decompositions, are impossible.


## Excluding a class of fifteen

The stronger proposition can be improved once more: every same-sign class of equal defect magnitudes in a zero-free positive 37-term representation has **at most fourteen members**.

It remains to exclude \(m=15\). The same algebraic degree bound gives \(d\le2\). If \(d=1\), the strict mass bound \(x<1/15\) leaves \(h=4,5\). The even integer \(h=4\) is impossible by the mod-two argument. At \(h=5\) the common squared defect is \(x=1/16\), so its 15 directions contribute at least \(15\sqrt{15}/16\) to the absolute signed trace sum (with the common weight factor canceled). Their opposite sign has at most 22 remaining directions and total squared defect at most \(1/16\). Cauchy–Schwarz bounds the square of its signed trace sum by \(22/16\), but the square of the contribution from the 15 directions alone is \(3375/256>22/16\). Signed trace balance is impossible.

If \(d=2\), the characteristic polynomial has the form \((z^2-Az+B)^7(z-C)\), where \(A,B,C\) are integers. The zero trace gives \(C=-7A\); the reduction modulo two is \(z(z+1)^{14}\), so the quadratic must reduce to \((z+1)^2\), forcing \(A\) even, \(B\) odd. The square trace is
\[
210=7(A^2-2B)+49A^2,
\]
so \(B=4A^2-15\). Two distinct real conjugate roots require discriminant \(60-15A^2>0\); with even \(A\), this leaves \(A=0\). Hence the spectrum is \(+\sqrt{15}\) and \(-\sqrt{15}\), each seven times, plus zero once. Consequently \(S^2=15(I-zz^T)\) for its unit null vector \(z\). Its diagonal entries are 14, so each \(z_i^2=1/15\). Switch signs to make \(z=\mathbf1/\sqrt{15}\). Then \(S\mathbf1=0\) and each row of \(S\) has exactly seven positive off-diagonal entries. Again this would be a 7-regular graph on 15 vertices, violating the handshake identity.

This completes the exclusion of every equal-magnitude same-sign class of size at least fifteen, with no rationality assumption. Smaller classes and general positive or signed rank-37 candidates remain open.


## Two defect magnitudes: each multiplicity is between eleven and twenty-six

Suppose there are exactly two distinct nonzero defect magnitudes. The same-sign cap of fourteen implies each magnitude class has at most 28 lines. A class of 28 must have fourteen of each sign, canceling its contribution to the signed trace. Since the remaining nine lines share the other magnitude, their signed trace cannot vanish (an odd number of equal nonzero contributions). Thus 28 is impossible.

For a magnitude class of 27, its sign split must be 14 and 13. Denote its squared defect by \(x\), the other class's by \(y=(1-27x)/10\). Trace balance requires
\[
x(1-x)=j\,y(1-y),\qquad j\in\{4,16,36,64,100\}.
\]
Here the signed count of the class of 27 is \(\pm1\), while that of the other ten is nonzero even.

We record the spectral restriction for a same-sign class of fourteen. The Seidel eigenvalue \(-h\) has multiplicity at least six, minimal polynomial degree at most two. Degree one allows \(h=4,5\) by the strict mass bound \(x<1/14\). The first is excluded by parity, the second by signed trace balance: the class's trace contribution squared is \(14^2\cdot15/256=2940/256\), whereas the opposite class has total squared defect at most \(1-14/16=1/8\) and size at most 23, hence squared trace at most \(23/8\).

For degree two the characteristic polynomial must be \((z^2-Az+B)^6(z^2+6Az+C)\) with integer coefficients, where trace and squared trace give \(C=21A^2-6B-91\). Modulo two, the Seidel characteristic polynomial is \((z+1)^{14}\), so \(A\) is even and \(B,C\) odd. Real roots of the residual quadratic give \(B\ge2A^2-91/6\). Positivity of the minimal-polynomial discriminant gives \(B<A^2/4\). These yield \(|A|\le2\). The negative root must have \(h>\sqrt{10}\) since \(x=(h^2-10)/(10(h^2-1))>0\). Substituting \(A=-2,0,2\) and the finite odd B range into these inequalities leaves
\[
(A,B)=(0,-15),(0,-13),(0,-11),(-2,-7),(-2,-5).
\]
(This is a necessary spectral list, not a claim these matrices exist.) Their squared defects are respectively
\[
1/28,\quad 1/40,\quad 1/100,\quad -1/8+(9/80)\sqrt2,\quad -7/20+(3/20)\sqrt6.
\]

For the three rational values the ratios \(x(1-x)/(y(1-y))\) are respectively \(300/31,\ 100/129,\ 1100/7519\), none an allowed even square. For the irrational values the minimal polynomial of x is respectively \(3200x^2+800x-31\) or \(400x^2+280x-5\). The required ratio equation, after substitution for y, is
\[
(729j-100)x^2+(100+216j)x-9j=0.
\]
Its coefficients must be proportional to those of the corresponding irreducible quadratic. Comparison of constant-to-linear ratios gives \(j=775/126\) in the first case and \(j=25/72\) in the second; neither is in the required list. Hence 27 is also impossible.

Consequently, when exactly two defect magnitudes occur, each multiplicity lies between 11 and 26. This excludes the extremal multiplicity patterns, not the general two-level or unequal case.


## Improvement of the two-magnitude limit to twenty-five

The remaining 26-line magnitude class is also impossible. Its sign split is either 13 and 13, or 14 and 12. In the first case its trace cancels, leaving an odd number (eleven) of equal contributions of the other magnitude, which cannot cancel. In the second case the signed trace imbalance is two. If \(y=(1-26x)/11\), the trace identity requires
\[
x(1-x)=j y(1-y),\qquad j=m^2/4,\quad m\in\{1,3,5,7,9,11\}.
\]
The 14-line spectral restriction above applies. Its three rational squared defect values give ratios \(363/68,1573/1988,1331/8436\), none a rational square. In the two irrational cases compare the same minimal polynomials with
\[
(676j-121)x^2+(121+234j)x-10j=0.
\]
Comparison of constant-to-linear ratios gives \(j=3751/746\) or \(121/326\), neither a quarter of an odd square. Hence 26 is impossible too.

In an exactly-two-magnitude, zero-free positive 37-term representation, each magnitude must occur between **12 and 25 times**. A class of 25 with sign split 13 and 12 is not covered by the preceding 14-line spectral classification.


---

## Source: [r8-positive37-zero-free-two-magnitude-exclusion.md](r8-positive37-zero-free-two-magnitude-exclusion.md)

Source blob: `fe0c84d00b9f569849e52e710c167a214c203c5d`. Original proof text and reproduction code follow.

# Zero-free positive 37-term R8 radial quartics require at least three defect magnitudes

Group 13 collective credit. Working paper, December 23, 2026. [Collection index](README.md). This is a complete exclusion of the two-magnitude zero-free subclass, not a determination of general rank, border rank, or Omega.

**Theorem.** A positive 37-term decomposition of the eight-dimensional radial quartic with no zero coordinates in the normalized flattening defect vector must have at least three distinct defect magnitudes.

Use the whitening identities and sign constraints of [paper 79](r8-positive37-zero-free-uniform-sign-obstruction.md). Each sign occurs at least eight times, and a same-sign class of equal magnitude has at most fourteen lines. The cited proof establishes the latter for real, not only rational, defects. In particular a single magnitude would allow at most 28 lines and is impossible.

Assume exactly two distinct squared defects \(x,y>0\). Let their multiplicities be \(n,N=37-n\); relabel so \(n\le18<N\). Write the two magnitude classes' positive and negative counts as \((p,q)\), \((r,s)\) respectively, and signed imbalances \(a=p-q,\ b=r-s\). The unit defect norm and signed trace condition imply
\[
 nx+Ny=1,\qquad a\sqrt{x(1-x)}+b\sqrt{y(1-y)}=0 .
\]
Neither imbalance can be zero: one zero forces the other zero, which would give an even total of lines. Their signs must be opposite. The cell counts are at most fourteen and total sign counts at least eight. These are necessary integer restrictions independent of the unknown magnitudes.

## Algebraic-integer filter

In a sign cell with at least nine equal-magnitude lines, its common squared overlap equals \(c^2=(1-10x)/(10(1-x))\) if its magnitude is x. Zero overlap is impossible for more than eight orthogonal lines in dimension eight. The Gram matrix is \(I+cS\), with \(S\) integral symmetric zero-diagonal and off-diagonal entries \(\pm1\). Since its rank is at most eight, \(-1/c\) is a Seidel eigenvalue, hence an algebraic integer. Therefore \(z=1/c^2\) is an algebraic integer. Rearranging gives \(x=(z-10)/(10(z-1))\). The other magnitude has the same implication whenever its relevant sign cell contains at least nine lines.

Squaring the trace balance and using \(y=(1-nx)/N\) gives
\[
A x^2+B x+C=0,
\quad A=n^2b^2-N^2a^2,\quad
B=N^2a^2+n(N-2)b^2,\quad C=-(N-1)b^2.
\]
Substitute the displayed formula for x, multiply by \(100(z-1)^2\), then remove the common integer factor. The resulting polynomial has coefficients (leading, linear, constant)
\[
(A+10B+100C,\ -20A-110B-200C,\ 100A+100B+100C).
\]
We only need a necessary test for an algebraic-integer root. For a primitive quadratic with negative discriminant there is no real root; with positive nonsquare discriminant it is irreducible and an algebraic integer root requires a monic polynomial up to sign. With square discriminant, any algebraic integer rational root must be an integer. A linear polynomial is similarly checked for an integer root. The zero polynomial never certifies rejection. These tests are exact and may leave extraneous candidates, which does not invalidate an exclusion.

## Complete finite enumeration

Enumerate all \(1\le n\le18,\ p+q=n,\ r+s=N\), each cell \(0\ldots14\), \(p+r,q+s\ge8\), and \(ab<0\). There are exactly 304 count patterns (including sign reversals). The following counts by n are reproduced by independent implementations:
 
| n | Count patterns |
|---:|---:|
| 10 | 10 |
| 11 | 12 |
| 12 | 24 |
| 13 | 28 |
| 14 | 42 |
| 15 | 42 |
| 16 | 48 |
| 17 | 48 |
| 18 | 50 |

The larger magnitude class always has at least ten lines of one sign since \(N\ge19\). Applying the algebraic-integer test to that class rejects all 304 candidates. Applying it independently to the smaller class whenever its larger sign cell has at least nine rejects 264 of these as well. None survives. The following standalone integer verifier uses no floating-point discriminant tests.


```javascript
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
function poly(n,N,a,b){
 n=BigInt(n);N=BigInt(N);a=BigInt(a);b=BigInt(b);
 const A=n*n*b*b-N*N*a*a,B=N*N*a*a+n*(N-2n)*b*b,C=-(N-1n)*b*b;
 let P=[100n*(A+B+C),-20n*A-110n*B-200n*C,A+10n*B+100n*C];
 const g=P.reduce(gcd,0n);if(g)P=P.map(v=>v/g);if(P[2]<0n)P=P.map(v=>-v);return P;
}
function impossible([c,b,a]){
 if(a===0n)return b===0n?c!==0n:(-c)%b!==0n;
 const D=b*b-4n*a*c;if(D<0n)return true;if(a===1n)return false;
 let d=0n,hi=D+1n;while(hi-d>1n){const m=(d+hi)>>1n;if(m*m<=D)d=m;else hi=m}
 return d*d!==D||((-b+d)%(2n*a)!==0n&&(-b-d)%(2n*a)!==0n);
}
let total=0,rejA=0,rejB=0,both=0,remain=0,by={};
for(let n=1;n<=18;n++){const N=37-n;
 for(let p=0;p<=n;p++){const q=n-p;if(Math.max(p,q)>14)continue;
  for(let r=0;r<=N;r++){const s=N-r;
   if(Math.max(r,s)>14||p+r<8||q+s<8)continue;
   const a=p-q,b=r-s;if(a*b>=0)continue;
   total++;by[n]=(by[n]||0)+1;
   const x=Math.max(p,q)>=9&&impossible(poly(n,N,a,b));
   const y=Math.max(r,s)>=9&&impossible(poly(N,n,b,a));
   if(x)rejA++;if(y)rejB++;if(x&&y)both++;if(!x&&!y)remain++;
  }
 }
}
if(total!==304||rejA!==264||rejB!==304||both!==264||remain!==0)throw Error("census mismatch");
console.log({total,by,rejA,rejB,both,remain});
```

The zero-free case with three or more distinct magnitudes remains open, as does the one-zero case with general unequal weights and unrestricted signed/border rank. Positive formulas with two or more zero defects are already excluded by [paper 76](r8-positive37-at-most-one-zero-defect.md). This new result is a complete restricted theorem and not a claimed external peer review or priority result.


---

## Source: [r8-positive37-one-zero-two-magnitude-sign-balance.md](r8-positive37-one-zero-two-magnitude-sign-balance.md)

Source blob: `e5dfe75b376f2564e507ba6ed4345ea3abdccfb1`. Original proof text and reproduction code follow.

# One-zero positive R8 quartics with two defect magnitudes: sign-balance obstruction

**Group 13 collective credit · Working paper · December 23, 2026**

[Collection index](README.md) · [One-zero reduction and prior weight exclusions](r8-positive37-one-zero-weight-obstruction.md) · [Zero-free two-magnitude exclusion](r8-positive37-zero-free-two-magnitude-exclusion.md)

**Theorem (restricted).** In a positive 37-term representation of the eight-dimensional Euclidean radial quartic with exactly one zero whitened defect coordinate, suppose the remaining defects in the reduced spherical design have exactly two absolute magnitudes. Each magnitude class must have equal positive and negative counts. The two class sizes cannot be 2 and 34. Thus only the eight unordered class-size pairs ((4,32),(6,30),\ldots,(18,18)) remain from this count sieve. This is a necessary condition, not existence of any of these patterns. Neither the general one-zero two-magnitude branch nor unrestricted rank 37 is resolved.

## Reduction and two-distance condition

The one-zero reduction gives 36 nodes on the unit sphere in seven real dimensions, with positive weights \(\alpha_i=(35+\rho_i^2)^{-1}\), \(\sum_i\alpha_i=1\), and \(\sum_i\alpha_i\rho_i=0\). The spherical evaluation kernel is \(K(c)=(63c^2+14c-7)/2\) with \(K(n_i\cdot n_j)=-\rho_i\rho_j\) for distinct nodes. Each sign has at least eight nodes by the rank-eight affine moment argument in the linked antecedent.

Take one magnitude class of size n with squared defect t>0 and signed count difference a; the other has size N=36−n, squared defect u>0 and difference b. We may label the classes so n≤18. The mass equation gives
\[
u=\frac{35-(n-1)t}{t+N-1},\qquad \frac{\beta}{\alpha}=\frac{t+N-1}{N}.
\]
The signed null equation \(a\sqrt t\,\alpha+b\sqrt u\,\beta=0\) implies either both differences are zero or they are nonzero and have opposite signs. In the latter case, squaring gives
\[
a^2N^2t=b^2(35-(n-1)t)(t+N-1).
\]
Write this as \(At^2+Bt+C=0\), where
\[
A=b^2(n-1),\quad B=a^2N^2-b^2[35-(n-1)(N-1)],\quad C=-35b^2(N-1).
\]
These conditions are necessary even if squaring admits extra candidates.

Consider a same-sign cell of size k≥9 from this class. Its possible distinct-node inner products are \((-7\pm\sqrt D)/63\), where \(D=490-126t\). Negative D is impossible; D=0 gives a constant off-diagonal Gram matrix with rank at least k−1>7, also impossible. For D>0, the rank-seven Gram representation gives an integer adjacency matrix A_g with eigenvalue \(\lambda=-1/2-35/\sqrt D\) on a space of dimension at least k−8: use the intersection of its Gram kernel with the orthogonal complement of the all-ones vector. Thus \(z=(2\lambda+1)^2=4900/D\) is an algebraic integer, and \(z>10\) because t>0. If k≥17, the degree of λ is at most one, since distinct algebraic conjugates have equal multiplicities and 2(k−8)>k. Hence λ is an ordinary integer and z is an odd integer square.

Substitute \(t=(35z-350)/(9z)\) into the quadratic. The integer polynomial in z has coefficients
\[
(1225A+315B+81C,\ -24500A-3150B,\ 122500A).
\]
Divide by the gcd of the coefficients. A rational root of this primitive polynomial can be an algebraic integer only if it is an integer; an irreducible quadratic root can be integral only if the primitive polynomial has leading coefficient ±1. For conservative filtering, retain every irreducible monic quadratic, even if additional restrictions might rule it out. For rational roots, require z>10, and require an odd square in cells k≥17. Test both magnitude classes separately when their larger sign cell has at least nine nodes.

## Exact finite census

Enumerate n=1,...,18 and the two positive counts in their permitted ranges. Retain only total positive and negative counts at least eight. This gives 2,022 ordered sign-unbalanced count patterns (including harmless repeats when class sizes coincide), each with a failing necessary condition. There are nine sign-balanced patterns, since n is even. For n=2, the larger magnitude class has 34 elements with 17 of each sign. Its squared defect t necessarily satisfies t<35/33 by positivity of the other squared defect and the mass equation. But its graph condition forces z to be an odd square greater than ten, hence z≥25 and t≥7/3, contradiction. The eight other balanced patterns are not excluded by this proof.

## Exact replay

The JavaScript below uses integer arithmetic and deliberately conservative acceptance. It exhausts every necessary count case, not node coordinates. Expected output: `{count:2022,balanced:9,survivors:0}`. Two separately written integer implementations reproduced these counts.

```js
let g=(a,b)=>b?g(b,a%b):a<0n?-a:a;
function sq(x){if(x<0n)return null;let a=0n,b=x+1n;while(b-a>1n){let m=(a+b)/2n;if(m*m<=x)a=m;else b=m;}return a*a===x?a:null}
function roots(n,N,a,b){n=BigInt(n);N=BigInt(N);a=BigInt(a)**2n;b=BigInt(b)**2n;let A=b*(n-1n),B=a*N*N-b*(35n-(n-1n)*(N-1n)),C=-35n*b*(N-1n);let U=1225n*A+315n*B+81n*C,V=-24500n*A-3150n*B,W=122500n*A,d=g(g(U,V),W);if(!d)return {all:true};U/=d;V/=d;W/=d;if(!U){if(!V)return W?{r:[]}:{all:true};return {r:W%V?[]:[-W/V]}}let D=V*V-4n*U*W,s=sq(D);if(D<0n)return {r:[]};if(s===null)return U===1n||U===-1n?{irr:true}:{r:[]};return {r:[-V+s,-V-s].filter(x=>x%(2n*U)===0n).map(x=>x/(2n*U))}}
let count=0,balanced=0,surv=[];
for(let n=1;n<=18;n++)for(let p=0;p<=n;p++)for(let r=0;r<=36-n;r++){let q=n-p,s=36-n-r,N=36-n;if(p+r<8||q+s<8)continue;let a=p-q,b=r-s;if(!a&&!b){balanced++;continue;}if(a*b>=0)continue;count++;let T=[[n,N,a,b,Math.max(p,q)],[N,n,b,a,Math.max(r,s)]].filter(v=>v[4]>=9),ok=true;for(let [i,j,m,l,k] of T){let R=roots(i,j,m,l);if(R.all||R.irr)continue;let Z=R.r.filter(z=>z>10n).filter(z=>{let h=sq(z);if(h!==null&&h%2n===1n)return true;return k<=16;});if(!Z.length){ok=false;break;}}if(ok)surv.push([n,p,r]);}
console.log({count,balanced,survivors:surv.length});if(count!==2022||balanced!==9||surv.length)throw Error('census mismatch');
```

## Limitations

This proves the sign-balance restriction for the specified positive 37-term one-zero branch only. It does not establish a new matrix multiplication exponent or eliminate the remaining balanced cases, higher numbers of magnitudes, signed decompositions, or border rank. It is a working proof, not peer review or a priority claim.


## Further exclusion: balanced sizes 4+32

In the 32-node class each sign cell has size 16. Its squared defect t satisfies \(0<t<35/31\) by positivity of the other squared defect. Consequently \(10<z=4900/(490-126t)<151900/10780<  15\); in particular \(9<z<25\), so z cannot be an odd integer square. The eigenvalue \(\lambda=-1/2-\sqrt z/2\) of a 16-vertex simple graph has multiplicity at least eight. Its algebraic degree is at most two. If it is integral then z is an odd square, already impossible. If quadratic irrational its two distinct conjugates fill all sixteen eigenvalues with multiplicity eight each. Trace zero forces the other conjugate to be \(-\lambda\). Therefore the minimal polynomial is \(X^2-c\) for an integer c=λ²>1, and symmetry yields \(A_g^2=cI\). Each vertex has degree c>1, so two different neighbors of any vertex have a common neighbor, forcing a positive off-diagonal entry of \(A_g^2\). Contradiction. This excludes 4+32 as well; seven balanced counts remain, with smaller class sizes 6,8,...,18. No claim for these seven or arbitrary magnitudes.


## Further exclusion: balanced sizes 6+30

For the 30-node magnitude class there are 15 nodes of each sign, and \(0<t<35/29\), giving \(10<z<29/2\). A same-sign cell of size 15 supplies an adjacency eigenvalue \(-5/2<\lambda<-2\) of multiplicity at least seven. It is not integral; its algebraic degree is at most two. Write its monic quadratic minimal polynomial as \(X^2-aX+b\) with integer coefficients, and conjugate \(\mu=a-\lambda\). Each conjugate occurs seven times; the remaining eigenvalue is \(c=-7a\) by trace zero. The squared trace is \(56a^2-14b\le210\), implying \(4a^2-b\le15\). Also \(c^2\le210\) gives \(|a|\le2\).

If \(a=-2\), then \(0<\mu<1/2\) and b<0, whereas the squared trace gives b≥1. For \(a=-1\), \(1<\mu<3/2\) and \(-15/4<b<-2\), so b=-3. For \(a=0\), the interval for λ implies b=-5 or -6. If a=1 or 2, then c=-7 or -14, whose absolute value exceeds both positive conjugate μ and any other eigenvalue. This violates the Perron spectral-radius property of a nonnegative adjacency matrix. For a=-1,b=-3 the cubic trace is \(7(a^3-3ab)+(-7a)^3=273\), not divisible by six, impossible for a simple undirected graph.

It remains to consider a=0 and b=-D for D=5 or 6. Its symmetric spectrum implies every odd closed-walk count is zero, hence the graph is bipartite. Its rank 14 on 15 vertices forces the two sides to have sizes 7 and 8. The 7×8 incidence block M has all seven singular values equal to \(\sqrt D\), so \(MM^T=DI_7\). The seven row supports must be disjoint and each have D entries, which requires 7D≤8, impossible. Thus balanced 6+30 is excluded, leaving six balanced count splits, 8+28 through 18+18. No claim for the remaining splits or for general rank.


---

## Source: [positive-middle-catalecticant-rank-rigidity.md](positive-middle-catalecticant-rank-rigidity.md)

Source blob: `7e5c70c325e722fc48c0ccb7815a366eddc3bea1`. Original proof text and reproduction code follow.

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


## A nonradial explicit six-term family

For \(F_k=x^4+y^4+z^4+2k(x^2y^2+y^2z^2+z^2x^2)\), \(0<k\le3/2\), take \(a^2=(3-\sqrt{9-4k^2})/(2k)\) and \(w=1/(2(1+a^4))\). The six-term positive decomposition is
\[
 F_k=w\sum_{\mathrm{cyclic}}[(x+ay)^4+(x-ay)^4].
\]
Every odd cross-power cancels; each pure coefficient is \(2w(1+a^4)=1\), and each mixed coefficient is \(12wa^2=2k\). In the Euclidean symmetric-square basis the middle flattening has diagonal-coordinate block with diagonal one and off-diagonal \(k/3\), and three other eigenvalues \(2k/3\). Thus its rank is six throughout this interval. The six positive terms attain the lower bound, so ordinary and symmetric real rank and border rank all equal six. This gives a simple explicit witness; it is not a new general rank theorem or novelty claim. For context, Michałek, Moon, Sturmfels and Ventura, [Real rank geometry of ternary forms](https://doi.org/10.1007/s10231-016-0606-3), Proposition 1.3, cite Reznick's positive-definite ternary quartic representation result. The cyclic-pair formula above need not cover the whole positive-definite interval, and no obstruction is claimed for \(k>3/2\).


## Explicit integer sextic moment functional with positive middle flattening but no positive power representation

Let L be a linear functional on degree-six ternary forms. Set L to zero on any monomial with an odd exponent, and set the even moments by the table below, symmetric under swapping x and y:

| Monomial(s) | L |
|---|---:|
| x⁶,y⁶ | 100000 |
| z⁶,x⁴y²,x²y⁴ | 1 |
| x⁴z²,y⁴z² | 100 |
| x²z⁴,y²z⁴ | 5 |
| x²y²z² | 2 |

Define the symmetric tensor T by evaluating L on the corresponding degree-six products of coordinate variables. In the cubic monomial basis its middle matrix splits into three three-dimensional parity blocks and one singleton (positive diagonal scaling between the monomial and normalized symmetric basis does not change positivity). The x and y blocks are identical, [[100000,1,100],[1,1,2],[100,2,5]], with leading principal minors 100000,99999,90395. The z block [[1,5,5],[5,100,2],[5,2,100]] has leading principal minors 1,75,5096. The xyz singleton is 2. Sylvester's criterion establishes strict positive definiteness and rank ten.

The classical Motzkin polynomial M=x⁴y²+x²y⁴+z⁶−3x²y²z² is nonnegative on real space by arithmetic-geometric mean. Here L(M)=−3. Any representation T=Σ_i b_i u_i^{⊗6} with b_i>0 would give L(M)=Σ_i b_i M(u_i)≥0. Consequently no positive power representation exists, and the catalecticant rigidity result above implies ordinary real border rank at least eleven. Exact rank is not claimed.

The separation of positive-semidefinite catalecticants from positive sixth-power cones is established in the literature, e.g. Michałek, Moon, Sturmfels and Ventura, [Real rank geometry of ternary forms](https://doi.org/10.1007/s10231-016-0606-3), Section 6. This note supplies an explicit checked integer example via the classical Motzkin witness, not a new separation theorem or novelty claim.


## Explicit 13-term signed upper bound for the sextic

For the moment tensor above, put (F=L((a x+b y+c z)^6)), with L acting on the formal coordinates a,b,c. Set (p=\sqrt{98/3}). Then the following identity holds:

\[
\begin{aligned}
F={}&\tfrac12\sum_{s,t\in\{-1,1\}}(x+s y+t z)^6
-\tfrac12[(x+y)^6+(x-y)^6]\\
&+\tfrac9{196}[(p x+z)^6+(p x-z)^6+(p y+z)^6+(p y-z)^6]\\
&+\tfrac{290393}{3}(x^6+y^6)-\tfrac{58}{49}z^6.
\end{aligned}
\]

There are thirteen powers. Dividing polynomial coefficients by their multinomial factors gives the moment table. Every exponent triple with an odd entry cancels. The four full-support powers contribute 2 to each even moment. The xy pair contributes -1 to each even moment with z exponent zero. The xz pair contributes (9/98)(98/3)^{i/2} if the y exponent is zero; the yz pair contributes the analogous term. The pure-axis terms repair the remaining pure moments. These statements verify all 28 exponent triples exactly, without floating-point evaluation of the square root. An independent rational check of the 28 moments agrees.

For reproducibility (Python 3):

```python
from fractions import Fraction as Q
for i in range(7):
    for j in range(7-i):
        k=6-i-j
        v=Q(0)
        if not (i%2 or j%2 or k%2):
            v=Q(2)
            if k==0: v-=1
            if j==0: v+=Q(9,98)*Q(98,3)**(i//2)
            if i==0: v+=Q(9,98)*Q(98,3)**(j//2)
            if i==6 or j==6: v+=Q(290393,3)
            if k==6: v-=Q(58,49)
        expected = (0 if (i%2 or j%2 or k%2) else
                    100000 if i==6 or j==6 else
                    1 if k==6 or k==0 else
                    (2 if i==j==2 else 100) if k==2 else 5)
        assert v==expected
```

Combining with the lower bound above, all four real rank notions (ordinary rank, symmetric rank and their respective border ranks) lie between 11 and 13 inclusive for this particular tensor. Negative coefficients are permitted in a real symmetric rank decomposition. The positive cone exclusion is unchanged. We do not establish equality among the four ranks, their exact values, or novelty.


## Improved 12-term signed upper bound

Let \(t=(5+\sqrt{637})/51\) be the positive root of \(51t^2-10t-12=0\). Put \(u=5-2t>0\), \(p^2=98/u\). The same sextic has the identity

\[
\begin{aligned}
F={}&\frac{1}{2t}\sum_{s,h\in\{-1,1\}}(x+s y+h\sqrt t\,z)^6\\
&+\frac{1-2/t}{2}[(x+y)^6+(x-y)^6]\\
&+\frac{u^2}{196}[(p x+z)^6+(p x-z)^6+(p y+z)^6+(p y-z)^6]\\
&+(99999-9604/u)(x^6+y^6).
\end{aligned}
\]

Odd exponent moments cancel by reflection. The full orbit contributes \(2t^{k/2-1}\) to every even triple \((i,j,k)\). The xy pair contributes \(1-2/t\) when \(k=0\); the xz and yz pairs contribute \((u^2/98)(98/u)^{i/2}\) or \((u^2/98)(98/u)^{j/2}\) on their respective coordinate planes. These repair all mixed moments. The pure z moment is \(2t^2+u^2/49=1\) by the defining quadratic, so the z-axis power is no longer needed. The two remaining axis powers repair the pure x and y moments. This proves the identity, and all 28 moment equalities were independently checked using exact arithmetic in the quadratic field with reduction \(t^2=(10t+12)/51\). Positivity of \(t,u\) follows, for example, from \(0<t<1\).

The upper bound is now twelve for each real rank notion, and the prior lower bound eleven still applies. Thus each of ordinary/symmetric real rank and border rank lies in [11,12]; whether eleven is attainable remains open. No novelty claim.


## Exact rank eleven: closure of the explicit sextic example

Use the same orbit and reflected-pair construction, but now put
\[
 t=\frac12(5-9604/99999)=490391/199998,\qquad
 u=5-2t=9604/99999,\qquad p=\sqrt{98/u}.
\]
The two pure x and y corrections from the preceding construction vanish simultaneously since \(99999-9604/u=0\). Instead retain a single z-axis correction. The resulting exact identity is
\[
\begin{aligned}
F={}&\frac{1}{2t}\sum_{s,h\in\{-1,1\}}(x+s y+h\sqrt t\,z)^6\\
&+\frac{1-2/t}{2}[(x+y)^6+(x-y)^6]\\
&+\frac{u^2}{196}[(p x+z)^6+(p x-z)^6+(p y+z)^6+(p y-z)^6]\\
&+(1-2t^2-u^2/49)z^6 .
\end{aligned}
\]
There are eleven real signed powers. The last coefficient is negative, while the others are positive since \(2<t<5/2\). Odd moments vanish; the other corrections are exactly as above. In particular the pure z correction is \(-73495832549/6666533334\). All 28 moments were independently checked by exact rational arithmetic, using only the squares of the radicals. Here is a standalone replay:

```python
from fractions import Fraction as Q
t=Q(490391,199998)
u=5-2*t
p2=98/u
z=1-2*t*t-u*u/49
assert z==Q(-73495832549,6666533334)
for i in range(7):
    for j in range(7-i):
        k=6-i-j
        v=Q(0)
        if not(i%2 or j%2 or k%2):
            v=2*t**(k//2-1)
            if k==0: v+=1-2/t
            if j==0: v+=u*u/98*p2**(i//2)
            if i==0: v+=u*u/98*p2**(j//2)
            if k==6: v+=z
        expected=(0 if (i%2 or j%2 or k%2) else
                  100000 if i==6 or j==6 else
                  1 if k==6 or k==0 else
                  (2 if i==j==2 else 100) if k==2 else 5)
        assert v==expected
```

Combining this eleven-term upper bound with the already proved ordinary real border rank lower bound eleven gives exact equality of ordinary/symmetric real rank and both real border ranks, all eleven. This closes the rank question for the explicit example only. The tensor is not in the positive sixth-power cone, and the negative coefficient is essential to this construction. Existing rigidity and cone-separation results are credited above; novelty of this specific example is not claimed.


## Six-parameter exact rank-eleven family

The preceding explicit example admits a structural generalization. Let the even moments of a ternary sextic functional be
\[
L(x^6)=L(y^6)=A,\quad L(z^6)=C,\quad
L(x^4y^2)=L(x^2y^4)=B,\quad
L(x^4z^2)=L(y^4z^2)=D,\quad
L(x^2z^4)=L(y^2z^4)=E,\quad L(x^2y^2z^2)=F,
\]
and all other moments vanish. Assume
\[
F>0,\ B,E>0,\ BE>F^2,\quad
A>\frac{B^2 E-2BDF+BD^2}{BE-F^2},\quad
D>F,\ C>0,\ C(D+F)>2E^2,\quad 2B+C<3F.
\]
These conditions imply positive definiteness of the middle catalecticant: the two identical parity blocks are \(\left[\begin{smallmatrix}A&B&D\\B&B&F\\D&F&E\end{smallmatrix}\right]\), whose lower block is positive definite and whose Schur complement is positive. The third block \(\left[\begin{smallmatrix}C&E&E\\E&D&F\\E&F&D\end{smallmatrix}\right]\) has antisymmetric eigenvalue \(D-F>0\); its remaining two-dimensional block has determinant \(C(D+F)-2E^2>0\). The singleton is \(F>0\). The last inequality additionally yields \(L(M)<0\) on the nonnegative Motzkin polynomial M; hence ordinary real border rank is at least eleven by the credited rigidity theorem above.

Suppose also \(A>B\) and
\[
u=\frac{(D-F)^2}{A-B},\quad t=\frac{E-u}{F}>0,\quad p=\sqrt{(D-F)/u}.
\]
For the associated sextic form \(G=L((a x+b y+c z)^6)\) (L acting on the formal variable coordinates a,b,c), an explicit identity is
\[
\begin{aligned}
G={}&\frac{F}{4t}\sum_{s,h\in\{-1,1\}}(x+s y+h\sqrt t\,z)^6\\
&+\frac{B-F/t}{2}[(x+y)^6+(x-y)^6]\\
&+\frac{u^2}{2(D-F)}[(p x+z)^6+(p x-z)^6+(p y+z)^6+(p y-z)^6]\\
&+\left(C-Ft^2-\frac{2u^2}{D-F}\right)z^6.
\end{aligned}
\]
The sign orbit contributes \(Ft^{k/2-1}\) to every even moment \((i,j,k)\). The xy pair fixes the xy mixed moments; the other two pairs fix residual moments \(D-F\) and \(E-Ft=u\). The pure x and y moments become \(B+(D-F)^2/u=A\) by construction, and the final axis term sets the pure z moment to C. Odd moments cancel. Thus there are at most eleven real signed powers, and the lower bound forces all four real rank notions to equal eleven exactly. A separate exact rational check matched every moment in 495 integer parameter examples satisfying these inequalities (13,860 moment checks); the formula itself proves the entire stated region. No general classification of ternary sextics or novelty claim is made. The boundary \(t=0\) is not covered by this construction, which contains \(1/t\); failure of the formula does not establish a rank change.


### The extra parameter restriction is automatic

In fact the preceding positive-definite region needs no additional assumption \(A>B\) or \(t>0\). Subtract B from the Schur complement inequality:
\[
A-B>
\frac{B(D-F)^2}{BE-F^2}
=\frac{(D-F)^2}{E-F^2/B}>0.
\]
The denominator is positive and \(D>F\), so
\[
0<u=\frac{(D-F)^2}{A-B}<E-F^2/B,\qquad
t=\frac{E-u}{F}>F/B>0.
\]
Moreover \(B-F/t>0\), so all ten non-axis coefficients of the construction are strictly positive. The sole axis coefficient can have either sign in the positive-definite region; if the strict Motzkin obstruction holds it must be negative (otherwise all terms would be nonnegative on M). Therefore **every positive-definite member of this parity-symmetric six-parameter family has real signed symmetric rank at most eleven, and every such member satisfying \(2B+C<3F\) has exactly eleven for ordinary and symmetric real rank and both real border ranks.** This removes the additional construction restrictions, without claiming any general classification outside this family.


### Exact rank ten on the zero-axis-residual locus

With the same positive-definite parity family, write
\[
 R=C-Ft^2-2u^2/(D-F).
\]
If \(R=0\), the ten remaining positive powers provide a minimal decomposition because the middle catalecticant has rank ten. Hence ordinary/symmetric real rank and both real border ranks are all ten. For example
\[
 (A,B,C,D,E,F)=(7,2,52/25,3,2,1)
\]
satisfies the strict positive-definite inequalities: \(BE-F^2=3>0\), \(A>14/3\), and \(C(D+F)=208/25>8=2E^2\). Here \(u=4/5,\ t=6/5,\ p^2=5/2\) and \(R=52/25-36/25-16/25=0\). All 28 moments match by exact rational arithmetic as in the verifier above. This gives a rank-ten locus and explicit example within the same structural family as the Motzkin-separated rank-eleven examples.

If \(R>0\), the construction gives a positive eleven-term representation, but does not exclude a different ten-term representation. If \(R<0\), this particular expression is signed, but that sign alone does not prove that another positive expression is impossible. Thus R is a sufficient zero-axis criterion for rank ten, not a proved rank classification. No literature novelty is asserted.


### A second rank-ten locus; positive residual is not decisive

Instead of choosing t to remove both pure x and y axes, choose \(t_0=F/B\) to remove the xy reflected pair. Set \(u_0=E-Ft_0>0\), \(p_0^2=(D-F)/u_0\). The strict PD Schur inequality guarantees that the two axis coefficients \(A-B-(D-F)^2/u_0\) are positive. If
\[
 C=Ft_0^2+2u_0^2/(D-F),
\]
the pure z axis is also absent. Four full-support sign powers, four xz/yz reflected powers and two x/y pure axes give ten positive powers. The PD flattening lower bound forces all four real ranks to equal ten.

For example \((A,B,C,D,E,F)=(7,2,5/2,3,2,1)\) has \(t_0=1/2,u_0=3/2,p_0^2=4/3\); the full orbit coefficient is \(1/2\), the reflected pair coefficients \(9/16\), and each pure x/y axis coefficient \(7/3\). All 28 moments independently match by exact rational arithmetic. The original construction instead used \(t=6/5\) and has \(R=21/50>0\). Thus a positive R in the original construction cannot imply rank eleven: this explicit example has rank ten. Both loci are sufficient, not a complete classification of the family.


### Optimizing the Motzkin separator enlarges the exact rank-eleven region

For positive real \(u,v,w\), AM–GM gives nonnegativity of
\[
u x^4y^2+v x^2y^4+w z^6-3(uvw)^{1/3}x^2y^2z^2.
\]
If the moment functional belongs to the positive power cone, its value must be nonnegative, so \(B(u+v)+Cw\ge3F(uvw)^{1/3}\). Choosing \(u=v=1/B,\ w=1/C\) shows the necessary condition \(B^2C\ge F^3\). Thus for every positive-definite member of our parity family satisfying \(B^2C<F^3\), positive power representation is impossible. The previously established signed eleven-term upper bound and rigidity lower bound give exact eleven for all four real rank notions. This includes the original strict unscaled Motzkin region by AM–GM.

For an explicit rational example take \((A,B,C,D,E,F)=(100000,2,1/8,100,2,1)\). Its PD checks are \(BE-F^2=3>0\), \(A>19608/3\), and \(C(D+F)-2E^2=37/8>0\) with \(D>F\). The unscaled witness has value \(9/8>0\), but the scaled witness \(u=v=1,w=27\) gives \(2B+27C-9F=-13/8<0\), without any irrational arithmetic. Hence exact rank eleven follows even though the unscaled separator misses it. No general classification or novelty claim is made.


### A separate scaled Robinson separator

The classical Robinson sextic follows from Schur's inequality. In nonnegative variables \(X,Y,Z\), the homogeneous cubic
\[
H=X^3+Y^3+Z^3-\sum_{\rm sym}X^2Y+3XYZ
\]
is nonnegative. By symmetry assume \(X\ge Y\ge Z\); then \(H=(X-Y)^2(X+Y-Z)+Z(X-Z)(Y-Z)\ge0\). Substitute \(X=x^2,Y=y^2,Z=t z^2\) with \(t\ge0\). A positive representation of the parity-family moment tensor consequently requires
\[
g(t)=Ct^3-2Et^2+(3F-2D)t+2(A-B)\ge0\qquad(t\ge0).
\]
Violation at any nonnegative t gives the same rank-eleven conclusion by the earlier rigidity lower bound and signed upper bound.

For an explicit rational example, \((A,B,C,D,E,F)=(2,1,73/4,3,6,1)\) has \(BE-F^2=5\), Schur complement \(2-9/5=1/5\), \(D-F=2\) and \(C(D+F)-2E^2=1>0\), so the middle catalecticant is positive definite. The optimized original Motzkin test does not separate it since \(B^2C=73/4>F^3\). But \(g(1/2)=73/32-3-3/2+2=-7/32<0\). Thus all four real rank notions again equal exactly eleven. The Robinson/Schur polynomial is classical; no novelty or exhaustive classification is claimed.


### Eliminating the Robinson scaling parameter exactly

Write \(g(t)=Ct^3-2Et^2+Lt+M\) with \(L=3F-2D\), \(M=2(A-B)>0\); PD gives \(C,E>0\). Set \(\Delta=4E^2-3CL\). If \(\Delta\le0\), the derivative is nonnegative everywhere and \(g\) has minimum M on \(t\ge0\). If \(\Delta>0\), the only possible interior minimum is \(t_+=(2E+\sqrt{\Delta})/(3C)>0\); the global minimum is \(\min\{M,g(t_+)\}\). At that stationary point,
\[
g(t_+)=M-\frac{2}{27C^2}(2E+\sqrt{\Delta})^2(\sqrt{\Delta}-E).
\]
Expanding the product shows that for \(\Delta>0\), \(g(t_+)\ge0\) is equivalent to
\[
Q=27C^2M-6E\Delta+8E^3\ge 2\Delta^{3/2},
\]
or, using only polynomial comparisons, \(Q\ge0,\ Q^2\ge4\Delta^3\). This completely eliminates the continuous scaling parameter for this specific separator. Equality with \(\Delta>0\) gives a double positive root at \(t_+\). A separate bounded check compared this exact integer polynomial criterion to the direct stationary-point formula on 18,225 integer cubics; all decisions agreed (the analytic derivation, not floating-point evaluation, proves the criterion).

When the criterion fails, a positive decomposition is excluded and the parity-family rank is exactly eleven by the signed upper bound. Passing it is necessary for positivity, not sufficient and not a proof of rank ten. No novelty claim.


## Structural reduction of the entire parity-symmetric positive cone

For the six-parameter parity-symmetric family, average any nonnegative dual sextic over sign flips and exchange of x and y. Its value under the functional is unchanged, and nonnegativity is preserved. Writing \(X=x^2,Y=y^2,Z=z^2\), an averaged polynomial is
\[
p=a(X^3+Y^3)+bXY(X+Y)+cZ^3+d(X^2+Y^2)Z+e(X+Y)Z^2+fXYZ.
\]
Set \(S=X+Y,\ P=XY\). For fixed \(S,Z\ge0\), precisely \(0\le P\le S^2/4\) is feasible, and
\[
p=aS^3+dS^2Z+eSZ^2+cZ^3+P[(b-3a)S+(f-2d)Z].
\]
This is affine in P, so it is nonnegative on the entire nonnegative octant exactly when both endpoint binary cubics
\[
p_0=aS^3+dS^2Z+eSZ^2+cZ^3,\quad
p_1=(a+b)S^3/4+(2d+f)S^2Z/4+eSZ^2+cZ^3
\]
are nonnegative for \(S,Z\ge0\).

Dually, whenever a tensor in this parity-symmetric family admits a finite positive power representation, it admits one using only real directions with \(x=0\), \(y=0\), or \(x^2=y^2\). To see this without invoking a closure theorem, average each atom in the original finite representation over the symmetries. The resulting orbit functional evaluated on the six-dimensional invariant polynomial space is affine in P at fixed S,Z, as above. When S>0 it equals a convex combination of the two endpoint orbit functionals with weights \(1-4P/S^2,\ 4P/S^2\). When S=0 the point already lies on an endpoint. All three orbit functionals vanish on the kernel of averaging, so the equality holds on every degree-six polynomial. Replacing every symmetrized atom by this combination retains a finite positive representation (omitting zero weights). The other implication is immediate. An independent integer check matched all six invariant moments on 2,184 nontrivial triples \(0\le X,Y,Z\le12,\ S>0\), clearing denominators. The affine identities prove the whole region exactly.

This is a complete support-direction reduction for the positive cone within the specified family, not merely a necessary separator. It may increase the number of powers, so it does not establish a rank-ten classification or a literature novelty claim.


### An exact scalar criterion for membership in the positive cone

The two endpoint orbit families above give a complete, explicit positivity criterion in the positive-definite six-parameter family. Let \(a_j,b_j\) for \(0\le j\le3\) denote the degree-three moments \(S^{3-j}Z^j\) carried by the zero-xy and equal-xy endpoint measures respectively. The invariant moments enforce
\[
a_0=2(A-B),\quad a_1=2(D-F),\quad b_0=8B,\quad b_1=4F,\quad
a_2+b_2=2E,\quad a_3+b_3=C .
\]
For any real vector \(m=(m_0,m_1,m_2,m_3)\), a finite nonnegative measure on the nonnegative quadrant with these homogeneous moments exists exactly when
\[
\begin{pmatrix}m_0&m_1\\m_1&m_2\end{pmatrix}\succeq0,\qquad
\begin{pmatrix}m_1&m_2\\m_2&m_3\end{pmatrix}\succeq0 .
\]
Necessity follows by evaluating \(S\ell(S,Z)^2\) and \(Z\ell(S,Z)^2\) for every linear form \(\ell\). For sufficiency, the cone of finite nonnegative sums of moment vectors is closed: normalize \(S+Z=1\), absorb cubic scaling in weights and use compactness of the convex hull; total weight is the linear functional \(m_0+3m_1+3m_2+m_3\). Its dual comprises precisely binary cubics \(p(S,Z)\) nonnegative on the quadrant. Every such cubic is of the form \(S\sum_i\ell_i^2+Z\sum_i h_i^2\): the real homogeneous binary sextic \(p(u^2,v^2)\) is globally nonnegative, so by factoring real even-multiplicity and complex-conjugate factors it is a sum of two squares of real homogeneous cubics. Average their squares over sign changes of u and v. Each cubic has parity components \(u\ell(u^2,v^2)\), \(v h(u^2,v^2)\); cross terms cancel. This yields the asserted representation including boundary points. Therefore the two PSD matrices make the moment vector nonnegative on every member of the dual cone, which by closedness proves the criterion. This is the elementary univariate truncated-moment argument; no novelty claim is made.

For the PD family all \(a_0,a_1,b_0,b_1>0\). Consequently the four PSD conditions for a and b are equivalent to existence of \(z=b_2\) with
\[
\ell=\frac{b_1^2}{b_0}\le z\le h=2E-\frac{a_1^2}{a_0}, \qquad
C\ge \frac{z^2}{b_1}+\frac{(2E-z)^2}{a_1}.
\]
Indeed \(b_3\) can be any number between \(z^2/b_1\) and \(C-(2E-z)^2/a_1\), with \(a_3=C-b_3\). The minimum of the right-hand side is obtained by clamping \(z_* =2Eb_1/(a_1+b_1)\) to \([\ell,h]\), provided the interval is nonempty. Thus checking feasibility and this single explicit quadratic value is **necessary and sufficient for a finite positive power representation** of the PD parity-symmetric tensor. Pure-axis directions are included by the homogeneous moment formulation. This is stronger than the individual Motzkin and Robinson necessary tests. Failure implies exact real ordinary and symmetric rank and border rank eleven by the established signed upper bound; passing does not distinguish ten from eleven. In particular, the three negative-cone examples and the two positive rank-ten examples above have the expected respective outcomes under this criterion. No unrestricted rank classification or literature novelty is claimed.


### Exact rank ten everywhere on the positive-cone boundary in the PD family

Retain the scalar criterion above and let \(C_{\min}\) denote its minimum quadratic value. Assume positive definiteness and \(C=C_{\min}\). Strict Schur complement gives \(h-\ell=2(E-F^2/B-(D-F)^2/(A-B))>0\). If the unconstrained minimizer belongs to the closed interval, its quadratic value is \(2E^2/(D+F)\), contradicting the strict PD condition \(C(D+F)>2E^2\). Thus it lies strictly outside the interval, and the clamp selects exactly one endpoint.

Both second Hankel determinant inequalities must be equalities, since their two lower bounds on \(a_3,b_3\) sum to C. For either branch \(m_1>0\), so \(\int Z(Z-rS)^2=0\) where \(r=m_2/m_1>0\). Every atom with Z positive consequently has the same finite ratio Z/S=r; a pure-Z atom is impossible. On the normalization S=1 that positive-ratio part has weight \(m_1/r=m_1^2/m_2\), and the remaining weight \(m_0-m_1^2/m_2\) lies at Z=0. At the selected interval endpoint exactly one branch has zero remaining weight, while the other has strictly positive remaining weight.

The equal-xy branch's positive-ratio orbit has four projective sign powers, and the zero-xy branch's positive-ratio orbit has four reflected xz/yz powers. The branch with remaining weight at Z=0 gives two more powers (an xy reflected pair or the two x/y axes). Therefore there is a positive ten-term representation, and the PD catalecticant rank lower bound forces ordinary and symmetric real rank and both border ranks to equal ten.

In summary, within the positive-definite family: outside the positive cone the rank is exactly eleven; on its boundary \(C=C_{\min}\) the rank is exactly ten. The positive-cone interior is not fully classified here. This result is a direct consequence of the endpoint moment structure and established rigidity theorem, not a literature novelty claim.


### Restricted exclusion of two full-support sign orbits at rank ten

Consider positive weighted projective decompositions invariant as a weighted set under the three coordinate sign flips and interchange of x and y, with distinct projective lines counted after merging duplicates. Normalize directions to unit length when discussing invariant weights. A full-support sign orbit has four projective lines. Suppose there are two such orbits among at most ten lines.

If both full-support orbits are individually invariant under the swap, then each has \(x^2=y^2\), hence contributes equally to moments D and F. To obtain \(D>F\), required by PD, a nonzero xz or yz reflected pair is necessary. Swap invariance requires both such pairs, totaling four more lines, impossible with only two remaining.

Otherwise the two orbits are interchanged by the swap. Their squared coordinates are \((X,Y,Z),(Y,X,Z)\) with common weight w. Their contributions are \(C=8wZ^3,\ E=4w(X+Y)Z^2,\ D+F=4w(X+Y)^2Z\), so \(C(D+F)=2E^2\). With at most two remaining lines, any additional complete swap/sign orbit that is not the pure z axis has no effect on these z-containing moments (the x/y axes or xy reflected pair). Thus the strict PD inequality cannot hold. If the pure z axis is included, at most nine lines are present, since no other size-one orbit is invariant under the swap. This violates the flattening rank ten lower bound. The orbit identity was independently checked on 648 integer choices of X,Y,Z,w.

Hence no PD tensor in the family has an invariant at-most-ten-line positive decomposition with two full-support sign orbits. This does not rule out rank-ten decompositions that break the weighted-set symmetry, and does not exclude the positive-cone interior generally.


### Complete classification of invariant positive rank-ten decompositions

For a positive-definite tensor in this family, \(F>0\) requires at least one full-support sign orbit in any invariant positive decomposition. Three would require twelve lines, and two were excluded above. Exactly one remains; swap invariance forces its normalized squared coordinates to have \(X=Y\). The strict \(D>F\) condition requires an xz reflected pair and its distinct swapped yz pair, costing four further lines. A second such pair of orbits would cost another four lines. Thus eight lines are assigned and exactly two are left (the flattening rank is ten). The possible additional swap/sign orbits are one xy reflected pair with equal x,y magnitudes, or the two x/y axes. The pure z axis alone costs one line; no second allowed singleton is available. This lists every possibility for the remaining two lines.

Put \(t=Z/X>0\) for the full orbit and \(u=E-Ft\). Its contribution and the two coordinate-plane pairs are forced by F, D, E. Their weights are exactly those in the earlier construction, with \(u>0\) since \(D-F>0\) must be supplied by a finite xz/yz pair with both coordinates nonzero.

* If the last orbit is the xy reflected pair, the absence of x/y axes forces \(A-B-(D-F)^2/u=0\), hence \(t=(E-(D-F)^2/(A-B))/F\).
* If the last orbit is the two axes, the absence of the xy reflected pair forces \(B-F/t=0\), hence \(t=F/B\).

In either case the absence of the z axis forces \(C=Ft^2+2(E-Ft)^2/(D-F)\). Conversely these were already constructed as ten positive powers under the PD conditions, so the two resulting parameter loci are necessary and sufficient **for a positive rank-ten decomposition invariant as a weighted projective set** under the stated symmetries. They are not equivalent to the positivity boundary: for \(A=7,B=2,D=3,E=2,F=1\), the two values \(C=52/25,5/2\) both exceed \(C_{\min}=2\). Both tensors are in the positive-cone interior and have rank ten. No classification is claimed for symmetry-breaking decompositions.


## Adjacent parity-even ternary quartics

For a ternary order-four tensor whose odd-exponent moments vanish and whose middle catalecticant is positive definite, all four real rank notions lie in \([6,7]\). To prove this bound, write its diagonal-square moment block as
\[
M=\begin{pmatrix}A&u&v\\u&B&w\\v&w&C\end{pmatrix}.
\]
The three mixed parity singleton blocks ensure \(u,v,w>0\). The matrix M is positive definite. There exists a coordinate pivot whose residual off-diagonal entry in the Schur complement is nonnegative: if all three pivots failed, then \(Aw<uv,\ Bv<uw,\ Cu<vw\), giving \(ABC<uvw\), contradicting multiplication of the strict two-by-two minor inequalities \(AB>u^2, AC>v^2, BC>w^2\).

Pivot at such a coordinate. The first Cholesky column is nonnegative, and the residual two-by-two Schur complement is positive definite with nonnegative off-diagonal entry. A second nonnegative Cholesky step gives a two-coordinate column and a pure axis column. Thus M is a sum of three nonnegative rank-one matrices with column support sizes at most three, two and one. For any such column s, choose direction with coordinate squares s and average the fourth power over coordinate signs. The resulting even diagonal moment contribution is \(ss^T\), odd moments vanish, and a column of support size k needs \(2^{k-1}\) projective sign powers. This gives a positive decomposition with at most \(4+2+1=7\) powers. Middle flattening rank six gives the lower bound including border ranks.

If the first residual off-diagonal entry is zero, its two-coordinate contribution is replaced by two pure axes, costing two rather than three powers in total. This yields exact ordinary and symmetric real rank and border rank six. For example \(A=B=C=1,u=1/2,v=1/3,w=1/6\) has positive leading minors \(1,3/4,2/3\) and zero off-diagonal Schur residual at the first pivot. This is an elementary application of the classical completely-positive factorization of small doubly nonnegative matrices (and of the known theory of positive ternary quartic representations cited earlier), not a novelty claim. The next paragraph records the stronger known general result, so this elementary interval is not an open six-versus-seven question.


**Prior-art clarification.** Reznick's theorem, as stated in Simone Naldi, [Nonnegative polynomials and their Carathéodory number](https://doi.org/10.1007/s00454-014-9588-3) (2014), Theorem 2.5 and Proposition 2.6, gives positive length equal to the middle catalecticant rank on the Hilbert cases, including ternary quartics. Hilbert's equality of the nonnegative ternary quartic and sum-of-squares cones implies that every positive-definite middle catalecticant is in the positive fourth-power cone. Hence every such ternary quartic, not only the parity-even slice, has all four real rank notions exactly six. The seven-term elementary construction above is valid but nonoptimal; its value is the explicit elementary factorization. The general strict-PD ternary quartic rank question is already resolved by prior art, and no new theorem or rank-seven example is claimed here.


## Four-variable parity-even quartics and completely positive matrices

For a four-variable quartic moment tensor with all odd-exponent entries zero, let \(M_{ij}=L(x_i^2x_j^2)\). A positive power representation implies M is completely positive (a sum of \(ss^T\) with entrywise nonnegative s). Conversely any such matrix factorization can be converted by taking coordinate square roots and averaging over signs; it then matches the full parity-even tensor exactly. The classical equality of the completely positive and doubly nonnegative matrix cones for order at most four, stated for example in Eichfelder and Groetzner, [A note on completely positive relaxations of quadratic problems in a multiobjective framework](https://doi.org/10.1007/s10898-021-01091-2), Lemma 2.2, therefore gives an exact positivity criterion for this parity family. The known maximum cp-rank four (see the literature review in [From seven to eleven: Completely positive matrices with high cp-rank](https://www.sciencedirect.com/science/article/pii/S0024379514003917)) gives a positive upper bound \(4\cdot8=32\) fourth powers. For PD middle catalecticants the flattening lower bound is ten.

A more explicit elementary bound applies if a coordinate pivot has entrywise nonnegative Schur complement. Its first Cholesky column gives at most eight sign powers, and its three-dimensional complement admits the elementary seven-term parity construction above. Thus at most fifteen positive powers suffice in this subclass, without requiring an unspecified cp-factorization.

In a sign-invariant positive decomposition with ten distinct projective lines, no full-support direction can occur when the middle catalecticant is PD. Indeed each full-support sign orbit costs eight lines. Averaging yields one rank-one nonnegative column per orbit in M, and M has rank four, requiring at least four such orbits. The other three would cost at least one line each, exceeding ten. This is a support-count restriction on the invariant subclass, not an exclusion of general rank ten. The completely positive matrix facts are established prior art, and no novelty claim is made.


### Complete invariant rank-ten support classification in four variables

Assume a positive-definite middle catalecticant (in particular M is positive definite and its six off-diagonal entries are positive). By the preceding restriction there are no full-support sign orbits in an invariant positive ten-line decomposition. Let \(a,b,c\) count one-, two-, and three-coordinate support orbits. Their line costs are 1,2,4. Matrix rank four and coverage of all six unordered coordinate pairs imply
\[
a+2b+4c=10,\qquad a+b+c\ge4,\qquad b+3c\ge6.
\]
Enumeration of nonnegative integers satisfying the three inequalities gives only \((a,b,c)=(0,3,1)\) and \((2,0,2)\). Two triples cover at most five distinct pairs, so the latter fails. Thus exactly one three-coordinate orbit is present, and the three pair orbits must connect each member of that triple to the omitted coordinate r.

On the triple, the nonnegative matrix factor column is uniquely determined by off-diagonal entries: \(v_i^2=M_{ij}M_{ik}/M_{jk}\) for all distinct i,j,k in the triple, and \(v_r=0\). Set \(e_i=M_{ii}-v_i^2\). The spoke column for i and r must have entries \(\sqrt{e_i}\) and \(M_{ir}/\sqrt{e_i}\); it is feasible with both coordinates nonzero exactly if \(e_i>0\). Its central diagonal contribution is \(M_{ir}^2/e_i\). Hence the entire factorization exists if and only if one of the four possible r satisfies
\[
e_i>0\quad (i\ne r),\qquad
M_{rr}=\sum_{i\ne r}M_{ir}^2/e_i.
\]
The converse follows by explicitly constructing the four stated columns and sign orbits, with ten lines in total. The flattening bound certifies ordinary and symmetric real rank and border rank ten for tensors meeting this criterion.

For example take columns \((1,2,3,0),(2,0,0,1),(0,3,0,2),(0,0,4,3)\). Their Gram sum is
\[
M=\begin{pmatrix}5&2&3&2\\2&13&6&6\\3&6&25&12\\2&6&12&14\end{pmatrix}.
\]
The columns are independent (the determinant is nonzero by direct elimination), and off-diagonals are positive. With the fourth coordinate omitted, \(e=(4,9,16)\) and the central equality is \(14=1+4+9\). This independently checked example has rank ten. Failure of the four tests excludes only sign-invariant positive ten-line decompositions, not symmetry-breaking rank ten. No novelty is asserted.


### All remaining sign-invariant eleven-line patterns

At length eleven without full-support orbits, the same three counting constraints, with \(a+2b+4c=11\), give \((a,b,c)=(1,3,1),(1,1,2),(3,0,2)\). The last fails edge coverage. A full-support orbit leaves room for exactly three pure axes, since four matrix factors are required. Its existence is tested by a positive column v with \(M_{ij}=v_iv_j\) for all off-diagonal entries and exactly three positive diagonal residuals, the fourth zero.

For \((1,3,1)\), one triple and three spokes plus an axis are feasible precisely when some omitted r has all earlier \(e_i>0\) and positive residual \(M_{rr}-\sum M_{ir}^2/e_i>0\). Adding the axis at r proves sufficiency; if it is at a triple vertex, its spoke diagonal is strictly smaller than e there, thus the same inequality is necessary.

The remaining \((1,1,2)\) case genuinely matters: two distinct triples share an edge and cover five pairs, so the pair orbit must fill the missing sixth. Label the triples 123 and 124, and the pair 34, without loss under relabeling. Then feasible nonnegative columns have the form
\[
v=(M_{13}/\sqrt u,M_{23}/\sqrt u,\sqrt u,0),\quad
w=(M_{14}/\sqrt z,M_{24}/\sqrt z,0,\sqrt z),\quad
p=(0,0,\sqrt h,M_{34}/\sqrt h)
\]
for positive u,z,h. The shared-edge equation is
\[
M_{13}M_{23}/u+M_{14}M_{24}/z=M_{12}.
\]
The diagonal remainders are
\[
R_1=M_{11}-M_{13}^2/u-M_{14}^2/z,\quad
R_2=M_{22}-M_{23}^2/u-M_{24}^2/z,\quad
R_3=M_{33}-u-h,\quad R_4=M_{44}-z-M_{34}^2/h.
\]
Exactly one remainder must be positive, the others zero, supplying the single axis. Thus feasibility of these scalar equations, for any relabeling, is necessary and sufficient for this pattern. Together with the ten-line classification and the preceding two eleven-line patterns, this accounts for every sign-invariant positive representation of length at most eleven under the PD assumptions.

For instance nonnegative factors \((1,1,1,0),(1,2,0,1),(0,0,1,1),(1,0,0,0)\) give the matrix
\[
M=\begin{pmatrix}3&3&1&1\\3&5&1&2\\1&1&2&1\\1&2&1&2\end{pmatrix}.
\]
The factor columns are independent (expanding along the pure axis gives a \(3\times3\) minor of determinant \(-3\) up to sign). All off-diagonal entries are positive, so the parity tensor has PD middle catalecticant. The two triple orbits and pair/axis give eleven positive powers. Applying the ten-line criterion to each omitted coordinate: r=1 has \(e_4=0\); r=2 has \(e=(2,1,1)\) and central residual \(-9/2\); r=3 has \(e_2=-1\); r=4 has \(e_1=0\). Every choice fails. This proves invariant positive minimum eleven for this explicit matrix. Ordinary/symmetric real rank and border rank remain in [10,11]; no symmetry-breaking rank-ten exclusion follows. No novelty claim.


### Eliminate the two-triple pattern to one scalar

For the two-triple/pair/axis pattern, make the substitutions \(a=1/u,\ b=1/z\). The shared-edge equation gives
\[
b=\frac{M_{12}-M_{13}M_{23}a}{M_{14}M_{24}},\qquad
0<a<\frac{M_{12}}{M_{13}M_{23}}.
\]
All denominators involving matrix entries are positive by assumption. Define \(L_1=M_{11}-M_{13}^2a-M_{14}^2b,\ L_2=M_{22}-M_{23}^2a-M_{24}^2b,\ U=M_{33}-1/a,\ V=M_{44}-1/b\). The four possible axis locations then reduce as follows.

* Axis at 1 or 2: the other shared-coordinate L is zero, the selected L is positive, \(U,V>0\) and \(UV=M_{34}^2\). Take \(h=U\). The last equality becomes the quadratic
\[
(M_{33}a-1)(M_{44}b-1)-M_{34}^2ab=0.
\]
* Axis at 3: \(L_1=L_2=0,\ V>0,\ UV>M_{34}^2\). Take \(h=M_{34}^2/V\).
* Axis at 4: \(L_1=L_2=0,\ U>0,\ UV>M_{34}^2\). Take \(h=U\).

These equations and inequalities are equivalent to the original positive variables and residual tests. Substitute affine b into each expression and clear only the positive denominators ab. One variable remains with affine equalities and polynomial sign conditions of degree at most two. In particular, even when the affine equalities are redundant, exact feasibility is determined by their real quadratic roots and the open sign intervals between them. This avoids divisions by potentially zero coefficients of the affine constraint equations. The earlier eleven-line witness has \(a=b=1,L_1=1,L_2=0,U=V=1\), checked exactly. For the radial diagonal-one/off-diagonal-one-third matrix the shared-edge relation is \(a+b=3\) and \(L_1=L_2=2/3>0\), hence this specific support pattern cannot apply. This does not exclude other sign-invariant patterns or establish unrestricted rank.


## Five-variable parity-even quartic outside the positive cone

The four-dimensional equality of doubly nonnegative and completely positive matrices fails in dimension five. Consider the following explicit rational moment matrix on the five-cycle:
\[
M=(9/5)I+A+(1/100)J,
\]
where A is the cycle adjacency matrix, J the all-ones matrix. Its entries are \(181/100\) on the diagonal, \(101/100\) on cycle edges and \(1/100\) on other edges. An independent exact determinant calculation gives leading principal minors of \(100M\) equal to
\(181,22560,2257200,180048000,7453600000\), all positive. Thus M is positive definite and all mixed parity singleton blocks are positive. The associated parity-even quartic tensor has PD middle catalecticant rank fifteen.

The classical Horn copositive matrix \(H=J-2A\) separates M from the completely positive cone. For a nonnegative vector x normalized by \(\sum_i x_i=1\), let \(f(x)=\sum_{\{i,j\}\in C_5}x_ix_j\). If two nonadjacent coordinates are positive, their sum may be redistributed entirely to one of the two, choosing the endpoint which does not decrease f, since f is affine along that redistribution. Repeating reduces support to a clique, which has size at most two. There \(f\le1/4\); hence \(x^THx=1-4f(x)\ge0\). Scaling recovers all nonnegative x. But exact pairing gives \(\langle H,M\rangle=-95/100<0\), so a decomposition \(M=\sum ss^T,\ s\ge0\) is impossible. In particular the quartic tensor has no positive fourth-power representation. The full-middle PD rigidity theorem then forces ordinary real border rank at least sixteen.

An elementary signed upper bound is attained by summing \((M_{ij}/2)[(x_i+x_j)^4+(x_i-x_j)^4]\) over ten unordered pairs and adding \((M_{ii}-\sum_{j\ne i}M_{ij})x_i^4\) for each i. Each mixed even moment is correct; pure corrections are all \(-23/100\); odd moments vanish. This gives 25 signed powers, and all four real rank notions are in [16,25] for this specific tensor. The Horn copositive witness and the distinction between doubly nonnegative and completely positive cones are classical; the explicit rational example and determinant checks are supplied for reproducibility, with no literature novelty claim.



---

## Source: [r8-positive37-one-zero-two-magnitude-middle-splits.md](r8-positive37-one-zero-two-magnitude-middle-splits.md)

Source blob: `9e333f8f9aa515b6e1a6212720b3edefbd741aa9`. Original proof text and reproduction code follow.

# One-zero positive R8 radial quartics: the 8+28 and 10+26 balanced two-magnitude splits are impossible

**Group 13 collective credit · Working paper · December 24, 2026.**

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Earlier two-magnitude sign-balance and 2+34, 4+32, 6+30 exclusions](r8-positive37-one-zero-two-magnitude-sign-balance.md)

**Theorem (restricted).** Suppose an eight-dimensional radial quartic has a positive 37-term decomposition with exactly one zero coordinate of the normalized flattening defect. In the induced 36-node spherical design on `S^6`, suppose the remaining normalized defects have exactly two distinct absolute magnitudes. The respective multiplicities cannot be 8 and 28, or 10 and 26. Combining with the cited sign-balance and smaller-split exclusions, only the unordered sizes (12,24), (14,22), (16,20), and (18,18) remain in this subclass. Their existence is not asserted. General positive rank 37, signed rank, border rank, and formulas with more than two magnitudes remain open.

## 1. Reduction and Gram identity

The established one-zero reduction produces 36 unit vectors in seven real dimensions, positive weights \(\alpha_i=(35+\rho_i^2)^{-1}\) with \(\sum_i\alpha_i=1\), and signed nonzero normalized defects \(\rho_i\). For distinct nodes, their inner products \(c\) obey
\[
 (63c^2+14c-7)/2=-\rho_i\rho_j.
\]
The earlier paper shows that in a two-magnitude case, each magnitude class has equal positive and negative counts. For either split under consideration, take the larger class, of size \(2m\), and let \(t>0\) be its common squared defect. The smaller class has size \(36-2m\) and squared defect \(s>0\). Here \(m=14\) or \(m=13\). The mass equation is
\[
 \frac{2m}{35+t}+\frac{36-2m}{35+s}=1.
\]
Solving for \(s\) gives \(s=(35-(2m-1)t)/(t+35-2m)\). Since \(s>0\), necessarily \(0<t<35/(2m-1)\).

A same-sign cell of this class has \(m\) unit vectors in seven dimensions. For distinct vectors, their possible inner products are
\[
 c_+=\frac{-7+\sqrt{D}}{63},\qquad
 c_-=\frac{-7-\sqrt{D}}{63},\qquad D=490-126t.
\]
In the two cases, respectively, \(D>980/3\) and \(D>1568/5\). In both cases \(D<490\) and \(D>1225/4\). These strict bounds imply
\[
 -5/2<\lambda=-1/2-35/\sqrt D<-2.
\]
Let \(A\) be the simple undirected graph adjacency matrix on the \(m\) vectors, with edges corresponding to \(c_+\). Write \(J=\mathbf1\mathbf1^T\). The Gram matrix is
\[
 G=(1-c_-)I+(c_+-c_-)A+c_-J.
\]
It is positive semidefinite and has rank at most seven. Since \(c_+-c_->0\), dividing by that number gives the equivalent Gram matrix
\[
 H=A-\lambda I-qJ,\qquad q=\frac{-c_-}{c_+-c_-}=\frac9{20}-\frac\lambda{10}>0.
\]
In particular \(A-\lambda I=H+qJ\) is positive semidefinite of rank at most eight. Thus \(\lambda\) is a smallest eigenvalue of \(A\) of multiplicity \(r\ge m-8>0\). Any vector \(x\) in its eigenspace satisfies \(0\le x^THx=-q(\mathbf1^Tx)^2\); hence this whole eigenspace is orthogonal to \(\mathbf1\).

Because the adjacency matrix is integral, \(\lambda\) is an algebraic integer. It is nonintegral by the strict interval above, so its algebraic degree is at least two. The multiplicity bound gives degree at most \(\lfloor m/r\rfloor=2\) for both values of \(m\). Write its monic irreducible quadratic as
\[
 f(X)=X^2-uX+v,\qquad u,v\in\mathbb Z,
\]
and let \(\mu\ne\lambda\) be the other root, also an eigenvalue of multiplicity \(r\).

The eigenspace of \(\mu\) is likewise orthogonal to \(\mathbf1\). To see this without an assumption about a preferred eigenbasis, use the rational invariant subspace spanned by \(\mathbf1,A\mathbf1,\dots,A^{m-1}\mathbf1\). Its vectors are all orthogonal to the \(\lambda\)-eigenspace. The characteristic polynomial of the restriction, calculated in a rational basis, therefore has no root \(\lambda\); by irreducibility of \(f\), it has no root \(\mu\). Symmetry and invariance imply that the whole \(\mu\)-eigenspace is orthogonal to this subspace, in particular to \(\mathbf1\).

Consequently \(2r<m\). The orthogonal complement \(V\) of both eigenspaces is invariant, contains \(\mathbf1\), and has dimension \(d=m-2r\). Its characteristic polynomial \(P(X)=\chi_A(X)/f(X)^r\) is monic integral (division by a monic integer polynomial). Its eigenvalues do not include \(\lambda\). Put
\[
 M=\mathbf1^TA\mathbf1=\operatorname{tr}(A^2)=2|E(A)|,\qquad
 Q=\mathbf1^TA^2\mathbf1=\sum_i(\deg i)^2.
\]
In particular \(M\) is even.

When \(m-r=8\), the rank of \(A-\lambda I\) is eight. The Gram rank constraint forces the subtraction of \(qJ\) to drop rank by exactly one. Applying the determinant lemma on the orthogonal complement of the \(\lambda\)-eigenspace, where \(A-\lambda I\) is invertible, yields the necessary rank-drop identity
\[
 q\,\mathbf1^T(A|_V-\lambda I)^{-1}\mathbf1=1.
\]
There is no invertibility issue in this expression because \(V\) contains no \(\lambda\)-eigenvectors and \(\mathbf1\in V\).

## 2. Excluding 8+28

Here \(m=14\), so \(r=6\) (the lower bound is six and \(2r<14\)). The residual subspace has dimension two; since the full trace is zero, its characteristic polynomial is
\[
 P(X)=X^2+6uX+w,
\]
where \(w\) is an integer. Cayley–Hamilton on \(V\) gives
\[
 (A|_V-\lambda I)^{-1}
 =-\bigl(A|_V+(\lambda+6u)I\bigr)/P(\lambda).
\]
Inserting this into the rank-drop identity produces
\[
 P(\lambda)+q(M+14\lambda+84u)=0.
\]
Using \(\lambda^2=u\lambda-v\) and \(q=(9-2\lambda)/20\), the coefficient of \(\lambda\) in this equality is \((63-M-28u)/10\). Because \(\lambda\) is irrational and both coefficient and constant term are rational, its coefficient must vanish. Hence \(M=63-28u\), which is odd. This contradicts that \(M\) is twice the number of edges. Thus the 8+28 split is impossible.

## 3. Excluding 10+26

Here \(m=13\) and \(r\in\{5,6\}\). We first give the exact finite bounds for the quadratic coefficients. The trace of squares of all eigenvalues is \(M\le13\cdot12=156\). Since the remaining \(d=13-2r\) eigenvalues have sum \(-ru\), Cauchy–Schwarz implies
\[
 d r(u^2-2v)+r^2u^2\le156d.
\]
Also \(r^2u^2\le156d\), and \(2r|v|\le156\) from \(2|\lambda\mu|\le\lambda^2+\mu^2\). These furnish integer finite search ranges. Since \(\lambda\) is the smaller root, its exact interval is checked by strict integer square comparisons:
\[
 D_f=u^2-4v>0,\ D_f\text{ nonsquare},\quad
 u+5>0,\ (u+5)^2>D_f,\quad
 u+4\le0\ \text{or}\ (u+4)^2<D_f.
\]
These conditions are conservative and exhaust every possible minimal polynomial. The exact lists of \((u,v)\) are:

- \(r=5\): \((-2,-1),(-1,-3),(0,-6),(0,-5),(1,-8),(1,-7),(2,-10),(2,-9)\).
- \(r=6\): \((-1,-3),(0,-6),(0,-5),(1,-8),(1,-7)\).

### Multiplicity six

The residual space is one-dimensional and contains \(\mathbf1\); hence the graph is regular with integer degree \(c=-6u\), by trace zero. The trace-square equality requires
\[
 6(u^2-2v)+c^2=13c,\qquad 0\le c\le12.
\]
The listed possibilities leave only \((u,v,c)=(-1,-3,6)\).

For this candidate the row-sum eigenvalue of \(H\) is
\[
 c-\lambda-13q=\frac3{20}+\frac3{10}\lambda<0,
\]
contradicting positive semidefiniteness.

### Multiplicity five

The residual characteristic polynomial is now
\[
 P(X)=X^3+5uX^2+wX+k,\qquad w,k\in\mathbb Z.
\]
The trace-square and nonnegative residual trace-square conditions give
\[
 M=30u^2-10v-2w,\qquad M\ge5(u^2-2v).
\]
On \(V\), Cayley–Hamilton and polynomial division give
\[
 (A|_V-\lambda I)^{-1}
 =-\frac{A|_V^2+(\lambda+5u)A|_V+(\lambda^2+5u\lambda+w)I}{P(\lambda)}.
\]
The rank-drop identity therefore requires
\[
 P(\lambda)+q[Q+(\lambda+5u)M+13(\lambda^2+5u\lambda+w)]=0.
\]
Set \(B=M+78u\) and \(C=Q+5uM+13(w-v)\). Reduction in the quadratic field gives two integer equations:
\[
 20(6u^2-v+w)+(9-2u)B-2C=0,\qquad
 20(k-6uv)+9C+2Bv=0.
\]
Every graph also satisfies \(Q\equiv M\pmod2\), \(13Q\ge M^2\) by Cauchy–Schwarz and \(Q\le12M\) from the degree bound.

For each of the eight above minimal polynomials, enumerate every even \(M\in[0,156]\) satisfying the nonnegative residual-square condition. The trace equation fixes \(w\); the first integer equation fixes \(C\) and hence \(Q\); the second fixes \(k\). Nonintegral values and failed degree conditions are rejected. Exact calculation leaves only
\[
 (u,v,M,Q,w,k)=(-2,-1,116,1116,7,-19),\quad
 (-1,-3,78,468,-9,18).
\]
The accompanying exact code obtains this list twice, once by solving the displayed equations and once independently by enumerating \(Q\) and reducing the rank-drop polynomial in the quadratic quotient ring.

In the first remaining candidate, Newton identities give the cubic trace
\[
 \operatorname{tr}(A^3)=-120u^3-15uv+15uw-3k=777.
\]
This violates divisibility by six: every length-three closed walk in a simple undirected graph is an oriented triangle with a specified starting vertex, giving six walks per triangle.

In the second candidate, \(13Q=M^2\) forces equality in Cauchy–Schwarz, so every degree equals \(M/13=6\). The same negative Gram row eigenvalue obtained in the multiplicity-six case contradicts positive semidefiniteness. This completes the proof.

## 4. Exact replay

The following Python verifier performs integer-only arithmetic. It checks the finite list in the multiplicity-five and multiplicity-six branches with two independent calculations of the rank-drop condition. The fourteen-node exclusion is algebraic and requires no enumeration.

```python
#!/usr/bin/env python3
"""Exact census for the 13-node cell in the one-zero, two-level R8 branch.
Uses integer arithmetic only. It filters necessary conditions, not graph existence.
The 14-node obstruction is algebraic (see accompanying paper).
"""
from math import isqrt

n=13
T=n*(n-1)

def quadratic_pairs(r):
    """Necessary monic quadratic X²-uX+v for the smallest eigenvalue."""
    d=n-2*r
    found=[]
    # Cauchy gives r²u² <= d*T, and 2r|v| <= T.
    U=isqrt(d*T)//r
    V=T//(2*r)
    for u in range(-U,U+1):
        for v in range(-V,V+1):
            D=u*u-4*v
            if D<=0 or isqrt(D)**2==D:
                continue
            # lambda=(u-sqrt(D))/2 strictly between -5/2 and -2.
            if not (u+5>0 and (u+5)**2>D):
                continue
            if not (u+4<=0 or (u+4)**2<D):
                continue
            # The remaining d eigenvalues sum to -ru.
            if d*r*(u*u-2*v)+r*r*u*u>d*T:
                continue
            found.append((u,v))
    return found

def rank5_direct():
    out=[]
    for u,v in quadratic_pairs(5):
        for M in range(0,T+1,2):
            # Residual sum of squares nonnegative.
            if M<5*(u*u-2*v):
                continue
            w=(30*u*u-10*v-M)//2
            B=M+78*u
            C2=20*(6*u*u-v+w)+(9-2*u)*B
            if C2%2:
                continue
            C=C2//2
            Q=C-5*u*M-13*(w-v)
            # Q=sum(degrees²), 0<=each degree<=12; Q ≡ M mod 2.
            if Q%2!=M%2 or n*Q<M*M or Q>12*M:
                continue
            K=120*u*v-9*C-2*B*v
            if K%20:
                continue
            k=K//20
            out.append((u,v,M,Q,w,k))
    return out

def rank5_independent():
    """Enumerate degrees and reduce the residual rank-drop polynomial
    in Z[X]/(X²-uX+v), without solving the published coefficient equations."""
    out=[]
    for u,v in quadratic_pairs(5):
        def mul(a,b):
            # coefficient pairs (constant, linear)
            return (a[0]*b[0]-v*a[1]*b[1],
                    a[0]*b[1]+a[1]*b[0]+u*a[1]*b[1])
        x=(0,1)
        x2=mul(x,x);x3=mul(x2,x)
        for M in range(5*(u*u-2*v),T+1):
            if M%2:
                continue
            # trace A²=M -> residual coefficient uniquely fixed.
            w=(30*u*u-10*v-M)//2
            p0=x3[0]+5*u*x2[0]+w*x[0]
            p1=x3[1]+5*u*x2[1]+w*x[1]
            # Q bounded by Cauchy and maximum degree.
            for Q in range((M*M+n-1)//n,12*M+1):
                if Q%2!=M%2:
                    continue
                h0=Q+5*u*M+13*(x2[0]+5*u*x[0]+w)
                h1=M+13*(x2[1]+5*u*x[1])
                g0,g1=mul((9,-2),(h0,h1))
                if 20*p1+g1:
                    continue
                K=-20*p0-g0
                if K%20==0:
                    out.append((u,v,M,Q,w,K//20))
    return out

q5=quadratic_pairs(5)
q6=quadratic_pairs(6)
assert q5==[(-2,-1),(-1,-3),(0,-6),(0,-5),(1,-8),(1,-7),(2,-10),(2,-9)]
assert q6==[(-1,-3),(0,-6),(0,-5),(1,-8),(1,-7)]
r5=rank5_direct()
assert r5==rank5_independent()==[(-2,-1,116,1116,7,-19),(-1,-3,78,468,-9,18)]
r6=[]
for u,v in q6:
    c=-6*u
    if 0<=c<=12 and 6*(u*u-2*v)+c*c==n*c:
        r6.append((u,v,c))
assert r6==[(-1,-3,6)]
print('r=5 candidate minimal polynomial coefficients:',q5)
print('r=6 candidate minimal polynomial coefficients:',q6)
print('r=5 after trace and degree conditions:',r5)
print('r=6 regular candidates:',r6)

# Final rejection logic.
u,v,M,Q,w,k=r5[0]
trace3=-120*u**3-15*u*v+15*u*w-3*k
assert trace3==777 and trace3%6!=0
u,v,M,Q,w,k=r5[1]
assert n*Q==M*M and M//n==6
# For this candidate and the r=6 regular candidate, scaled G·1=(6-lambda-13q)1,
# with q=(9-2lambda)/20. Hence row eigenvalue (3+6lambda)/20<0 because lambda<-2.
assert 3+6*(-2)<0
print('first r=5 candidate fails trace3: 777 is not divisible by six')
print('second r=5 and sole r=6 candidates force degree six; scaled Gram row eigenvalue <0')
print('surviving necessary patterns: 0')
```

Expected final output: `surviving necessary patterns: 0`.

These arguments establish only the two specified new balanced split exclusions in the one-zero, two-magnitude branch. The four smaller-balanced classes listed in the theorem are not settled, and no broad rank, exponent, or priority claim is made.

# Part III. Sparse halves (Erdős #128)

---

## Source: [complete-bipartite-sparse-half-supports.md](complete-bipartite-sparse-half-supports.md)

Source blob: `919287d2c0caa4b71bd1d5c0f1b75033bf8ce2b8`. Original proof text and reproduction code follow.

# Exact sparse halves on supports with complete bipartite components

Group 13 collective research credit, working paper, 2026-12-22. Not externally peer reviewed, no novelty or bounty claim. This theorem concerns a specified support class, not the full Erdős sparse-half problem.

Let G be a finite simple graph, w>=0 with total capacity 1, and S a support subset. Minimize Q(h)=sum_{uv in E} h_u h_v over 0<=h<=w, sum h=1/2, h zero outside S. The support is feasible iff its total capacity is at least 1/2.

**Corner lemma.** A minimum exists by compactness, and some minimum has at most one partially filled coordinate. If two coordinates i,j are strictly between their bounds, consider h_i+t,h_j−t over the maximal feasible interval. Q has quadratic coefficient −1_{ij in E}, hence is concave and has a minimum at an endpoint. An endpoint eliminates at least one partial coordinate without increasing cost. Iterate.

**Component theorem.** If each component of G[S] is an isolate or complete bipartite graph, use side capacities B_j,C_j for component j, M_j=max(B_j,C_j), m_j=min(B_j,C_j). At total mass u the component cost is exactly M_j(u−M_j)_+ for 0<=u<=B_j+C_j. Indeed, the side split x lies between max(0,u−C_j) and min(B_j,u), and x(u−x) is concave, so an endpoint minimizes it. If u<=M_j all mass may be placed on one side. Otherwise compare endpoint costs: B_j(u−B_j)−C_j(u−C_j)=(B_j−C_j)(u−B_j−C_j); saturating the larger side is optimal. Every side aggregate up to its capacity is attainable by filling vertices in that side.

Isolates have zero cost. Total free capacity is F=sum isolate w+sum M_j. Fill it first as needed. If R=(1/2−F)_+ exceeds sum m_j, the support is infeasible. Otherwise buy remaining mass R from capacities m_j at constant prices M_j in nondecreasing order. The exchange argument for linear marginal costs shows this gives the exact minimum. Because qualifying induced supports are hereditary, any can be enlarged to a maximal qualifying support; its optimum cannot increase. Thus the family optimum is the minimum over maximal qualifying supports.

**Graph and exact separation.** On 12 vertices use an outer five-cycle i=0..4, shadows 5+i adjacent to outer i±1 mod5, apex10 adjacent to all shadows, and vertex11 adjacent to 3,5,6,8. The exact catalogue has 870 qualifying nonempty supports and 122 inclusion-maximal supports. At weights (72,133,122,127,55,135,47,0,20,140,136,13)/1000 the family minimum is .021342, over 1/50, but the unrestricted optimum is .013336, attained by h=(0,0,122,0,55,135,47,0,1,140,0,0)/1000. Thus restricting to this family can fail even on this small triangle-free graph. At (57,41,52,72,48,16,21,68,68,47,97,16)/603 the family minimum is 22734/1206² and unrestricted minimum 22318/1206². Both are below 1/50, but the unrestricted optimum is strictly smaller.

**Reproduction verifier.** Exact small-integer arithmetic. Capacities are twice the weight numerators, half mass is their original sum H, and objectives are divided by (2H)^2. Enumerate every candidate support, BFS to check complete bipartite components, then use the theorem; unrestricted optimum is checked by the corner lemma. 
```javascript
const E=[];
for(let i=0;i<5;i++)E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8])E.push([11,i]);
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const bit=n=>31-Math.clz32(n&-n), ok=[];
for(let m=1;m<4096;m++){
 let rem=m,cs=[],bad=false;
 while(rem){
  let a=bit(rem),left=1<<a,right=0,Q=[a];
  for(let i=0;i<Q.length;i++){
   const v=Q[i],vbit=1<<v;let nei=adj[v]&m;
   if(nei&(left&vbit?left:right)){bad=true;break}
   let ns=nei&~(left|right);
   if(left&vbit)right|=ns;else left|=ns;
   for(let n=ns;n;n&=n-1)Q.push(bit(n));
  }
  if(bad)break;
  for(let n=left;n;n&=n-1)if((adj[bit(n)]&m)!==right)bad=true;
  for(let n=right;n;n&=n-1)if((adj[bit(n)]&m)!==left)bad=true;
  if(bad)break;
  cs.push([left,right]);rem&=~(left|right);
 }
 if(!bad)ok.push({m,cs});
}
const set=new Set(ok.map(c=>c.m));
const max=ok.filter(c=>!Array.from({length:12},(_,i)=>i).some(i=>!(c.m>>i&1)&&set.has(c.m|1<<i)));
function calc(w0){
 const w=w0.map(x=>2*x),H=w0.reduce((a,b)=>a+b);
 let best=Infinity;
 for(const {cs} of max){
  let cap=0,price=[];
  for(const [l,r] of cs){
   let a=0,b=0;
   for(let i=0;i<12;i++){if(l>>i&1)a+=w[i];if(r>>i&1)b+=w[i]}
   let M=Math.max(a,b),v=Math.min(a,b);cap+=M;price.push([M,v]);
  }
  let rem=Math.max(0,H-cap),q=0;
  price.sort((a,b)=>a[0]-b[0]);
  for(const [M,v] of price){let d=Math.min(rem,v);q+=M*d;rem-=d}
  if(rem===0)best=Math.min(best,q);
 }
 let unrestricted=Infinity;
 for(let m=0;m<4096;m++){
  let h=w.map((x,i)=>m>>i&1?x:0),d=H-h.reduce((a,b)=>a+b);
  if(d<0)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=w[j]){
   h[j]=d;unrestricted=Math.min(unrestricted,E.reduce((s,[a,b])=>s+h[a]*h[b],0));h[j]=0;
  }
 }
 return {best,unrestricted};
}
const a=calc([72,133,122,127,55,135,47,0,20,140,136,13]),b=calc([57,41,52,72,48,16,21,68,68,47,97,16]);
if(ok.length!==870||max.length!==122||a.best!==85368||a.unrestricted!==53344||b.best!==22734||b.unrestricted!==22318)throw Error("Unexpected result");
console.log({supports:ok.length,maximal:max.length,a,b});
```
The verifier was executed with exact integer values. The general sparse-half conjecture remains open.

---

## Source: [priced-complete-bipartite-refill.md](priced-complete-bipartite-refill.md)

Source blob: `a90defce48e9853717fc052b0ac29cdcdf7cb68c`. Original proof text and reproduction code follow.

# Exact priced-refill optimization on complete-bipartite components

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed; no novelty or bounty claim. A structural optimization result relevant to Erdős problem 128, not a solution of that problem.

## Setting and theorem

Let G=(V,E) be a finite simple graph, with nonnegative vertex capacities w and total capacity 1. The sparse-half objective is Q(h)=Σ_{ij∈E}h_i h_j, subject to 0≤h_i≤w_i and Σ h_i=1/2. Fix an independent set I with mass a=Σ_{i∈I}w_i≤1/2. Require h_i=w_i for i∈I. Let S be a subset of V\I such that every component of the induced graph G[S] is an isolate or a complete bipartite graph, and set h_i=0 outside I∪S.

**Theorem.** The constrained minimum is obtained by a finite enumeration of affine cost intervals and greedy marginal allocation. The result allows arbitrary nonnegative unequal edge charges into I, and does not require G[I∪S] itself to be bipartite. If Σ_{v∈S} w_v<d=1/2−a, the constrained problem is infeasible.

## Proof

Because I is independent and saturated, write p_v=Σ_{i∈I,iv∈E}w_i for each v∈S. Then
Q(h)=Σ_{v∈S}p_v h_v + Σ_{uv∈E(G[S])}h_u h_v.
The terms separate by components.

For one complete bipartite component with sides A and B, define side capacities C_A=Σ_{v∈A}w_v and C_B similarly. Let L_A(x) be the minimum Σ_{v∈A}p_v h_v at total side mass x, with 0≤h_v≤w_v. Sort its vertices in nondecreasing p_v; fill them in that order. An exchange moving mass from a more expensive occupied vertex to a cheaper unsaturated one cannot increase cost, so this is optimal. Thus L_A is continuous piecewise affine, with knots at cumulative capacities. Define L_B analogously, deleting zero-length segments if necessary.

For component mass u in [0,C_A+C_B] and side mass x, the exact cost is
F_u(x)=L_A(x)+L_B(u−x)+x(u−x),
with max(0,u−C_B)≤x≤min(C_A,u). The cross term is exact because every cross edge is present and no same-side edge is present. Partition the feasible interval in x by the knots of L_A and by u minus each knot of L_B. On each closed subinterval the first two terms are affine in x and the last has second derivative −2. A minimum occurs at an endpoint. Every endpoint is of form x=α, where α is a knot of L_A (including 0,C_A), or x=u−β, where β is a knot of L_B (including 0,C_B).

If x=α and u−α lies in a given segment [b_0,b_1] of L_B, then
F_u(α)=L_A(α)+L_B(u−α)+α(u−α)
is affine in u on [α+b_0,α+b_1]. If x=u−β and u−β lies on a segment [a_0,a_1] of L_A, then F_u(u−β)=L_A(u−β)+L_B(β)+β(u−β) is affine on [β+a_0,β+a_1]. Enumerate these finite interval lists. Point intervals cover the case of an empty or entirely zero-capacity side. For an isolate v, use the single interval [0,w_v] with cost p_v u.

The component minimum at a specified u is the least cost among its intervals containing u. To couple components, choose one interval [l_j,r_j] and affine cost m_j u+c_j from each list. Discard choices with Σ l_j>d or Σ r_j<d. Otherwise begin at all lower endpoints l_j and allocate the residual d−Σ l_j in nondecreasing order of slopes m_j, with capacities r_j−l_j. A transfer of mass from a higher slope to an available lower slope never increases the cost, so this gives the exact minimum for that interval choice. Finally minimize over the finite feasible choices. Every candidate corresponds to a feasible allocation and some candidate represents each component's optimal split at any feasible optimum. This proves equality.

## Scope and example

Taking I empty recovers the unpriced support class in [the complete-bipartite support theorem](complete-bipartite-sparse-half-supports.md). If G[S] consists only of isolates, it reduces to cheapest-price independent refill. It also applies to odd-cycle total supports. For example, take the 5-cycle 0–1–2–3–4–0 with all weights 1/5, I={0,2}, S={1,3,4}. The residual graph has isolate 1 with charge 2/5 and edge 3–4 with both charges 1/5. The required refill mass is 1/10. The lowest possible linear charge is (1/5)(1/10)=1/50; putting the entire refill at vertex 3 attains it with zero internal cost. So the constrained optimum is exactly 1/50 despite the full induced support being nonbipartite.

The theorem gives an exact optimizer on the chosen support and saturated base; it does not assert that a globally optimal half has this form or that every qualifying triangle-free weighted graph has a sparse half. Enumeration over bases, supports and interval choices can be large. The general Erdős conjecture remains open.


---

## Source: [g2-independent-deletion-sparse-half-coverage.md](g2-independent-deletion-sparse-half-coverage.md)

Source blob: `b5268700486e1583cc8470f77c6875b7a4565971`. Original proof text and reproduction code follow.

# Independent-deletion support census and exact sparse-half coverage on a twelve-vertex graph

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed. This is an exact support-family result related to Erdős problem 128, not a solution of the general problem.

## Graph and result

Let G have vertices 0,...,11. Vertices 0,...,4 form a 5-cycle, vertex 5+i is adjacent to outer vertices i±1 mod 5, apex 10 is adjacent to all shadows 5,...,9, and vertex 11 is adjacent to 3,5,6,8. For a support S, call S qualifying when there is an independent subset I⊆S such that G[S\I] consists of isolates and complete bipartite components.

**Exact census.** Of all 4096 supports including the empty set, 3993 qualify (3992 nonempty). The 103 nonqualifying supports have cardinality counts 11 of size 8, 38 of size 9, 41 of size 10, 12 of size 11, and one of size 12. All supports with at most seven vertices qualify. The inclusion-minimal nonqualifying masks, with bit i representing vertex i, are:
```
1023, 1399, 1470, 1723, 1743, 1885, 2175, 2423, 3310, 3502, 3705, 3831, 3929
```
Qualification is hereditary: restrict the independent deleting set and each bipartite component to the smaller induced graph.

## Exact optimizer on a qualifying support

For nonnegative capacities w totaling 1, a sparse half minimizes Σ_{uv∈E}h_uh_v subject to 0≤h≤w and Σ h=1/2. On any fixed support some minimum has at most one partially filled coordinate: along a move transferring mass between two partial vertices, the objective is concave (quadratic coefficient −1 if adjacent and zero otherwise), so an endpoint eliminates one partial coordinate without increasing cost.

Fix a qualifying S and an independent deletion I. Enumerate choices of full and empty coordinates in I; additionally allow one coordinate in I to be partial. If none is partial, the residual problem on S\I is the exact [priced-refill optimization](priced-complete-bipartite-refill.md), with prices given by adjacency to the saturated part of I. If the partial coordinate lies in I, fix its mass first. For rational w, a common denominator can be doubled so both capacities and 1/2 are integers on the scaled grid. At a corner, the partial mass is then on this grid because all other masses are at bounds. Enumerating its possible grid values covers every corner; because I is independent, this contributes only linear adjacency prices to the residual problem. Apply the same priced-refill algorithm with its target mass adjusted. Every branch is feasible when its capacity condition holds, and some branch contains an optimal corner. Thus the minimum over branches equals the unrestricted optimum on S. This is a possibly pseudopolynomial reduction for rational capacities, not a polynomial-time algorithm claim.

## A conditional exact coverage theorem

For each of the thirteen minimal nonqualifying sets T whose vertices all have positive capacities, suppose
```
sum(w_i : i in T) − max(w_i : i in T) >= 1/2.
```
Then the optimum over qualifying supports equals the unrestricted optimum on G. Indeed, suppose a corner half with positive support P contains T. If its single partial vertex j lies in T, all other members of T are saturated, of combined mass at least 1/2, and the positive mass at j makes the total exceed 1/2. If the partial vertex is elsewhere or absent, every member of T is saturated and their total exceeds 1/2 since max(w_i)>0. Both are impossible. Because every nonqualifying support contains a minimal nonqualifying set, P must qualify. Applying the corner lemma to a global minimum proves the result. This also holds directly whenever at most seven capacities are positive, or the sum of the seven smallest positive capacities is at least 1/2 (with at least eight positive capacities).

These conditions certify that the restricted optimizer captures an exact optimum, not that the optimum is below 1/50. They are sufficient, not necessary.

## Reproduction verifier

```javascript
const E=[];
for(let i=0;i<5;i++)E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8])E.push([11,i]);
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const bit=n=>31-Math.clz32(n&-n),pc=m=>{let c=0;while(m){m&=m-1;c++}return c};
let kb=Array(4096).fill(false),ind=Array(4096).fill(false),good=Array(4096).fill(false);
for(let m=0;m<4096;m++){
 ind[m]=!E.some(([a,b])=>(m>>a&1)&&(m>>b&1));
 let rem=m,ok=true;
 while(rem){
  let a=bit(rem),left=1<<a,right=0,Q=[a];
  for(let i=0;i<Q.length;i++){
   let v=Q[i],b=1<<v,n=adj[v]&m;
   if(n&(left&b?left:right)){ok=false;break}
   let ns=n&~(left|right);
   if(left&b)right|=ns;else left|=ns;
   for(let j=ns;j;j&=j-1)Q.push(bit(j));
  }
  if(!ok)break;
  for(let j=left;j;j&=j-1)if((adj[bit(j)]&m)!==right)ok=false;
  for(let j=right;j;j&=j-1)if((adj[bit(j)]&m)!==left)ok=false;
  rem&=~(left|right)
 }
 kb[m]=ok;
}
let bad={},minbad=[];
for(let m=0;m<4096;m++){
 let s=m;
 while(true){if(ind[s]&&kb[m^s]){good[m]=true;break}if(!s)break;s=(s-1)&m}
 if(!good[m]){
  bad[pc(m)]=(bad[pc(m)]??0)+1;
  if(Array.from({length:12},(_,i)=>i).every(i=>!(m>>i&1)||good[m^(1<<i)]))minbad.push(m);
 }
}
if(good.filter(Boolean).length!==3993 || JSON.stringify(bad)!=='{"8":11,"9":38,"10":41,"11":12,"12":1}' || minbad.join(',')!=='1023,1399,1470,1723,1743,1885,2175,2423,3310,3502,3705,3831,3929')throw Error("unexpected census");
console.log({qualifying:good.filter(Boolean).length,bad,minbad});
```

## Strict separation from the seven-smallest sufficient condition

On the stated graph take capacities w=(86,99,93,69,72,62,111,77,57,60,72,62)/920. The thirteen left sides before normalization, in the order of the minimal masks above, are (675,541,502,498,556,509,543,531,534,492,483,683,478), strictly above 460, while the seven smallest capacities sum to only 454/920. The maximum independent mass is 367/920<0.4 and minimum weighted degree is 227/920<1/3. A half h=(0,99,0,0,72,0,111,61,57,60,0,0)/920 has exact cost 10143/920²<1/50. Exhaustive corner enumeration certifies this is the unrestricted optimum. This is a strict separation of the sufficient mass conditions, not a separation of the priced-refill and earlier mixed-cycle support optimizers.

Exact verification, using E and minbad from the preceding code:
```javascript
const w=[86,99,93,69,72,62,111,77,57,60,72,62],h=[0,99,0,0,72,0,111,61,57,60,0,0];
const sum=a=>a.reduce((s,v)=>s+v,0),cost=a=>E.reduce((s,[i,j])=>s+a[i]*a[j],0);
let alpha=0,best=Infinity;
for(let m=0;m<4096;m++){
 let q=w.map((v,i)=>m>>i&1?v:0);
 if(ind[m])alpha=Math.max(alpha,sum(q));
 let d=460-sum(q);if(d<0)continue;
 for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=w[j]){q[j]=d;best=Math.min(best,cost(q));q[j]=0}
}
let deg=w.map((_,i)=>E.reduce((s,[a,b])=>s+(a===i?w[b]:b===i?w[a]:0),0));
let vals=minbad.map(m=>{let a=w.filter((v,i)=>m>>i&1);return sum(a)-Math.max(...a)});
if(sum(w)!==920||sum(h)!==460||h.some((v,i)=>v>w[i]||v<0)||cost(h)!==10143||best!==10143||alpha!==367||Math.min(...deg)!==227||Math.min(...vals)!==478||sum([...w].sort((a,b)=>a-b).slice(0,7))!==454)throw Error("example");
console.log({cost:best,alpha,degree:Math.min(...deg),vals});
```

## A simple continuous threshold region

Exactly nine induced six-vertex supports of this graph have two disjoint edges and two isolates: masks 489,756,874,933,978,2725,2770,3221,3606. For any normalized capacities in [3/40,1/10] on those six vertices, if their total mass is at least 1/2, they furnish a half of cost at most 1/50. Indeed, use the isolates and the larger-capacity endpoint of each edge at zero cost (free capacity F≥4×3/40=3/10); if F≥1/2, a zero-cost half exists. Otherwise the needed additional mass is ≤1/5, and buying it from the smaller endpoint on each edge costs at most 1/10 per unit as the first endpoint is saturated. Total capacity ensures enough mass; the resulting cost is at most (1/5)(1/10)=1/50. No conditions on the six unused vertices beyond nonnegative weights and normalization are needed. In particular the union of these nine regions is a continuous threshold certificate, and includes its intersection with the thirteen prior mass constraints; no assertion is made if none of the nine supports qualifies.

Exact census (using E from above):
```javascript
let matching=[];
for(let m=0;m<4096;m++) if(pc(m)===6){
 const edges=E.filter(([a,b])=>(m>>a&1)&&(m>>b&1));
 if(edges.length===2&&new Set(edges.flat()).size===4)matching.push(m);
}
if(matching.join(',')!=='489,756,874,933,978,2725,2770,3221,3606')throw Error("matching census");
```

## Stronger single-template threshold for the near-uniform simplex

The restriction to six-vertex matching capacities is unnecessary for a broad nearby region. The seven-vertex support {0,2,5,6,7,8,9} (mask 997) induces the path 9–0–6–2–8 plus isolates 5 and 7. Give vertex 0 mass 2/40 and each of the other six mass 3/40, with all outside masses zero. These masses sum to 20/40=1/2 and the four edge products sum to (2×2×3+2×3×3)/40²=30/1600=3/160<1/50. This certificate is feasible whenever w₀≥1/20 and w_i≥3/40 for i∈{2,5,6,7,8,9}. In particular, every normalized weight vector with all twelve coordinates at least 3/40 passes, regardless of the thirteen exceptional-mask inequalities or the nine matching support capacities. This is a fixed witness for a continuous polytope, not a finite sample or global threshold claim. Direct edge-census verification uses E above.

The same seven-vertex support has a stronger uniform-capacity certificate. For t∈[1/14,1/12], assign its six vertices other than vertex 0 mass t and vertex 0 mass 1/2−6t. These assignments are nonnegative and ≤t, sum to 1/2, and their edge cost is 2t²+2t(1/2−6t)=t−10t². The larger root of t−10t²=1/50 is t*=(1+√(1/5))/20≈0.07236068. Thus every capacity vector with the seven selected capacities at least t* has a sparse half. In particular the entire normalized simplex with all coordinates at least t* passes. Sharpness on this fixed support under equal capacity t∈[1/14,1/12]: a corner minimum has six coordinates saturated and the seventh partial (including endpoints); reducing the degree-two path vertex minimizes cost because the maximum induced degree is two. It yields exactly t−10t². The threshold is not asserted sharp for other supports.

## Further threshold reduction using normalization

If every vertex capacity is at least 1/14 and a maximal-capacity vertex i is not 3 or 10, a sparse half exists. Since the weights sum to one, w_i≥1/12. For each such possible i use the following (i, support mask, donor vertex j) triple:
```
(0,2981,8), (1,3026,8), (2,2741,0), (4,2774,1), (5,997,0),
(6,1001,3), (7,997,0), (8,997,0), (9,997,2), (11,2741,0).
```
Put 1/14 on all seven vertices in the listed support, then transfer 1/84 from j to i. This keeps total mass 1/2 and respects capacities: the recipient has mass 1/12, the donor 5/84, and all others at most 1/14. With denominator 84, the edge-product numerators are respectively 138,138,132,132,132,138,132,138,138,138, giving cost at most 138/84²=23/1176<1/50. Direct finite verification using the graph edges E above:
```javascript
const lifts=[[0,2981,8],[1,3026,8],[2,2741,0],[4,2774,1],[5,997,0],[6,1001,3],[7,997,0],[8,997,0],[9,997,2],[11,2741,0]];
for(const [i,m,j] of lifts){
 if(pc(m)!==7||!(m>>i&1)||!(m>>j&1))throw Error("mask");
 const h=Array.from({length:12},(_,v)=>m>>v&1?6:0);h[i]++;h[j]--;
 const q=E.reduce((s,[a,b])=>s+h[a]*h[b],0);
 if(h.reduce((s,x)=>s+x,0)!==42||q>138)throw Error("lift");
}
```
This covers every normalized minimum-1/14 weighting except possibly those where all maximal-capacity vertices belong to {3,10}. No claim about the latter cases is made here.


---

## Source: [g2-sparse-half-minimum-067.md](g2-sparse-half-minimum-067.md)

Source blob: `99576ac689002a2d85d5e6a082a55301aa5157bd`. Original proof text and reproduction code follow.

# Sparse halves for all normalized G₂ capacities at least 0.067

*Group 13 collective research credit · Working paper · 2026-12-22 · Not externally peer reviewed*

**Theorem.** Let the twelve vertices of G₂ have real capacities $w_v\ge 67/1000=0.067$ summing to one. There is a feasible fractional half $0\le h\le w$, $\sum h_v=1/2$, with induced edge cost $\sum_{uv\in E}h_u h_v<1/50$.

The graph is exactly the [Group 13 twelve-vertex support-census graph](g2-independent-deletion-sparse-half-coverage.md): vertices 0–4 form a cycle; shadow $5+i$ meets outer vertices $i\pm1\pmod5$; vertex 10 meets each shadow; vertex 11 meets 3, 5, 6 and 8. This strengthens the earlier minimum-1/14 sufficient condition and includes cases where vertices 3 and 10 carry the largest weights. In the 11-dimensional normalized simplex, the region has over 32 times the volume of the whole region with every capacity at least 1/14: subtracting a common floor t rescales that simplex by 1−12t in every dimension. It is a theorem on a restricted capacity region of this graph, **not** a full G₂ theorem or a solution to [Erdős problem 128](https://www.erdosproblems.com/128).

## Finite certificate of a continuous domain

Scale all capacities and all half coordinates by 10,000; the required total is then 5,000. All weights are at least 670. Coordinates of an input may still be arbitrary real numbers; only box endpoints and certificates are integral.

1. For each vertex $i$ the table in the verifier gives a half feasible when its capacity reaches $U_i=670+b_i$ and the remaining capacities are at least 670. The listed mask contains saturated coordinates and the one partial coordinate is outside the mask. The verifier checks each row's total, capacity bounds, and edge cost. Thus only the closed box with all coordinates in $[670,U_i]$ still needs certification; it is harmless to check the endpoints twice.
2. In any such box $[L,H]$, the normalization $\sum w_i=10{,}000$ gives the tightened lower and upper bounds $G_i=\max(L_i, 10{,}000-\sum_{j\ne i} H_j)$ and $J_i=\min(H_i,10{,}000-\sum_{j\ne i} L_j)$. Boxes with the total outside the sum bounds are empty. Otherwise, the verifier tries to find a feasible half using the lower vector $G$ as caps. A half feasible at $G$ is feasible throughout the box's intersection with the normalized simplex. Its cost is calculated from the half, independent of the actual capacity vector. The verifier searches a fixed family of masks and one partial vertex as a sufficient certificate; its completeness as an optimization procedure is not required.
3. A box without an immediate certificate is bisected on one coordinate. The two closed children cover the entire feasible parent region. The exact run visits **13,549** boxes, yielding **6,775** certified leaves and no unresolved or empty leaves. The largest certified leaf cost is **1,999,969/10,000²**; each of the twelve initial single-coordinate witnesses independently satisfies the strict threshold.

For a concrete hard-regime example, the normalized capacity numerators
`(861,996,829,670,977,714,903,702,904,680,1008,756)`
have minimum capacity 0.067, unique maximum at vertex 10, maximum independent mass 0.3944 and minimum weighted degree 0.2539. The half with numerators `(0,996,829,0,977,0,0,0,0,444,998,756)` has cost 0.01268796. This example lies below the previous minimum-capacity threshold and below the high-degree and high-independence screens.

## Standalone verifier

Save as `verify-g2-minimum-067.js` and run with Node. All inequalities are tested on small exact integers; no numerical linear program or point sample is used as proof.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=670, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const rows=[[315,933,11,665],[315,978,11,665],[209,2741,10,101],[640,489,9,340],[209,2774,10,101],[209,997,3,101],[209,1002,4,101],[209,997,4,101],[209,1001,1,101],[209,1010,2,101],[640,3221,9,340],[209,3733,1,101]];
const upper=rows.map(([bump])=>base+bump);
for(let i=0;i<12;i++){
 const [,mask,j,last]=rows[i];
 const cap=upper.map((u,k)=>k===i?u:base);
 if(mask>>j&1)throw Error('partial vertex overlaps mask');
 const h=cap.map((x,k)=>mask>>k&1?x:k===j?last:0);
 if(!check(h,cap))throw Error('single-coordinate witness');
}
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}
if(nodes!==13549||certified!==6775||empty!==0||maxCost!==1999969)throw Error('box census');
const ex=[861,996,829,670,977,714,903,702,904,680,1008,756],half=[0,996,829,0,977,0,0,0,0,444,998,756];
let alpha=0,degree=D;
for(let m=0;m<4096;m++)if(!E.some(([a,b])=>(m>>a&1)&&(m>>b&1)))alpha=Math.max(alpha,sum(ex.filter((_,i)=>m>>i&1)));
for(let i=0;i<12;i++)degree=Math.min(degree,sum(ex.filter((_,j)=>adj[i]>>j&1)));
if(sum(ex)!==D||Math.min(...ex)!==base||!check(half,ex)||cost(half)!==1268796||alpha!==3944||degree!==2539)throw Error('example');
console.log({nodes,certified,empty,maxCost,alpha,degree,exampleCost:cost(half)});
```

## Complementary analytic region without a pointwise shadow floor

Let $B=\sum_{i=5}^{9}w_i$ denote total shadow mass. If $B\ge1/2$, a half supported entirely on the independent shadow set has cost zero. Otherwise set $d=1/2-B$. Suppose each of the five outer capacities is at least $d/2$. Saturate the shadows and allocate $d/2$ to each member of one nonadjacent outer pair. There are five such pairs. The shadow-neighbor price of outer vertex $i$ is $p_i=w_{5+(i-1\bmod5)}+w_{5+(i+1\bmod5)}$. The five pair-price sums have average $2\sum_i p_i/5=4B/5$. The cheapest pair therefore gives a feasible half of cost at most $2Bd/5$. For $B>(5+\sqrt5)/20$, this is strictly below $1/50$; equality at the boundary gives the non-strict threshold. In particular $B\ge0.37$ and every outer capacity at least $0.065$ imply cost at most $0.01924$. This complementary region permits zero shadow capacities and does not require a lower bound on vertices 10 and 11; it is not a universal minimum-capacity theorem.

### Unequal outer capacities and two disjoint refill pairs

For shadow mass B<1/2 and deficit d=1/2−B, take any two disjoint nonadjacent outer pairs with each pair's capacity sum at least d. In each pair choose feasible fills summing to d to minimize their larger coordinate. Its larger fill is max(d/2, d−min(w_i,w_j)). Let M be the larger of these two maxima. The average of the two refill vectors has each coordinate at most M/2. Since the cost is linear in the refill vector with nonnegative prices p_i and Σp_i=2B, the cheaper of the two feasible halves has cost at most BM. Thus BM≤1/50 is sufficient, strict if BM<1/50. This admits unequal capacities, including one unused zero outer capacity. In particular if four surviving outers have capacity at least d/2, their disjoint nonadjacent matching gives M=d/2, hence B≥0.4 suffices (non-strict at 0.4).

### Two-neighborhood overlap certificate

In any triangle-free graph choose I=N(u), T=N(v)∖I and C=N(u)∩N(v). Both I and T are independent, and vertices of T have no neighbors in C since both belong to N(v). If a=w(I)≤1/2, and w(T)≥d=1/2−a, saturate I and place d arbitrarily within T. The cost is at most d(a−w(C)). Thus the condition d(a−w(C))≤1/50 certifies a half. In G₂, I=N(3)={2,4,7,9,11}, N(8)={2,4,10,11}; T={10}, and its charge is w7+w9. In particular a≥0.34, a<0.5, w7+w9≤0.12 and w10≥0.16 give cost≤0.0192. This region allows zero entries and does not rely on an individual capacity floor. Reversing I and N(8), the residual T={7,9} is independent and each member is adjacent within N(8) only to 10, likewise giving cost d w10 when the residual capacity suffices.

## Stronger continuous minimum-capacity floor: 0.0665

**Theorem (extension).** Every normalized real weighting of the same G₂ graph with all twelve capacities at least 0.0665 admits a fractional half of cost strictly less than 1/50. This enlarges the simplex volume by the factor (202/196)^11≈1.393 relative to the 0.067 floor. The full G₂ case remains open.

The earlier continuous box-cover proof applies with base 665/10000 and the upper vector below. The standalone verifier now derives/verifies each single-coordinate upper witness by the same mask search used for boxes. Every terminal certified leaf has cost ≤1,999,999/10,000²<1/50. The complete run visits 24,555 nodes with 12,278 certified leaves, zero empty leaves, and no residual. Both the research lane and an independently replayed run matched these counts. No new assumption about individual capacities above the lower floor is required.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=665, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const upper=[1009,1009,895,1338,895,895,895,895,895,895,1338,895];
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
for(let i=0;i<12;i++){const cap=upper.map((u,k)=>k===i?u:base);if(witness(cap)===null)throw Error('upper gate '+i);}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}
if(nodes!==24555||certified!==12278||empty!==0||maxCost!==1999999)throw Error('box census');
console.log({nodes,certified,empty,maxCost});
```

## Further improvement: minimum capacity 0.066

**Theorem (extension).** Every normalized real weighting on G₂ with each capacity at least 0.066 has a fractional half of cost strictly below 1/50. This enlarges the all-coordinate-floor region by the factor (208/202)^11≈1.3798491827041954 compared with 0.0665. The proof checks the new upper gates, then covers the remaining continuous simplex as above, reusing the prior theorem whenever every tightened lower bound is at least 665/10000. Independent complete replay verified 43,331 nodes, 21,601 directly certified leaves, 65 inherited leaves, zero empty, and maximum direct numerator 1,999,999 over 10,000². There are no unresolved boxes. This remains a restricted graph and weight-region result.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=660, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const upper=[1036,1036,910,1350,910,910,910,910,910,910,1350,910];
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
for(let i=0;i<12;i++){const cap=upper.map((u,k)=>k===i?u:base);if(witness(cap)===null)throw Error('upper gate '+i);}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0,prior=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 if(G.every(x=>x>=665)){prior++;continue;}
 let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}
if(nodes!==43331||certified!==21601||prior!==65||empty!==0||maxCost!==1999999)throw Error('box census');
console.log({nodes,certified,prior,empty,maxCost});
```

## Further improvement: minimum capacity 0.0655

**Theorem (extension).** Every normalized real weighting on G₂ with each capacity at least 0.0655 has a fractional half of cost strictly less than1/50. The normalized simplex volume expands by (214/208)^11 relative to the 0.066 floor. Use the same exact continuous box method with base655/10000, new upper gates below, and inherited 0.066 certificate whenever all tightened lower bounds are at least660/10000. The original and independent replay both exhausted 72,313 nodes: 36,070 directly certified leaves,87 inherited leaves, zero empty, maximum direct numerator1,999,991 over10,000², no unresolved. Scope is the specified graph and continuous weighting region, not general Erdős #128.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=655, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const upper=[1063,1063,926,1363,926,926,926,926,926,926,1363,926];
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
for(let i=0;i<12;i++){const cap=upper.map((u,k)=>k===i?u:base);if(witness(cap)===null)throw Error('upper gate '+i);}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0,prior=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 if(G.every(x=>x>=660)){prior++;continue;}
 let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}
if(nodes!==72313||certified!==36070||prior!==87||empty!==0||maxCost!==1999991)throw Error('box census');
console.log({nodes,certified,prior,empty,maxCost});

```

## Further improvement: minimum capacity 0.065

**Theorem (extension).** Every normalized real weighting on G₂ with each capacity at least 0.065 has a fractional half of cost strictly below 1/50. This expands the all-coordinate-floor region by the factor (220/214)^11 relative to 0.0655. The exact continuous box method uses the new upper gates below and inherits the 0.0655 theorem wherever all tightened lower bounds are at least 655/10000. Both original and independent replay certified 117,125 nodes, 58,520 directly certified leaves, 43 inherited leaves, zero empty, and maximum direct cost 1,999,998/100,000,000. No unresolved boxes remain. This is not a general solution to Erdős #128.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=650, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const upper=[1090,1090,942,1375,942,942,942,942,942,942,1375,942];
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
for(let i=0;i<12;i++){const cap=upper.map((u,k)=>k===i?u:base);if(witness(cap)===null)throw Error('upper gate '+i);}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0,prior=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 if(G.every(x=>x>=655)){prior++;continue;}
 let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}
if(nodes!==117125||certified!==58520||prior!==43||empty!==0||maxCost!==1999998)throw Error('box census');
console.log({nodes,certified,prior,empty,maxCost});


```

## Further improvement: minimum capacity 0.0645

**Theorem (extension).** Every normalized real weighting on G₂ with each capacity at least 0.0645 admits a fractional half of cost strictly less than 1/50. The complete original and independent integer box replays both exhausted 201,213 nodes, 100,486 directly certified leaves and 121 leaves inherited from the 0.065 theorem, with no empty or unresolved boxes. Maximum new direct cost 1,999,998/100,000,000. This expands the normalized all-coordinate-floor region by (226/220)^11 relative to 0.065. The general Erdős #128 conjecture remains open.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=645, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const upper=[1117,1117,957,1387,957,957,957,957,957,957,1387,957];
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
for(let i=0;i<12;i++){const cap=upper.map((u,k)=>k===i?u:base);if(witness(cap)===null)throw Error('upper gate '+i);}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0,prior=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 if(G.every(x=>x>=650)){prior++;continue;}
 let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}
if(nodes!==201213||certified!==100486||prior!==121||empty!==0||maxCost!==1999998)throw Error('box census');
console.log({nodes,certified,prior,empty,maxCost});



```

## Further improvement: minimum capacity 0.064

**Theorem (extension).** Every normalized real weighting on G₂ with all capacities at least 0.064 has a fractional half of cost strictly less than 1/50. The same continuous simplex box certificate below has new upper gates and inherits the 0.0645 proof wherever all tightened lower bounds are at least 645/10000. The original and independent full replays both exhausted 302,627 nodes: 150,977 certified directly, 337 inherited, zero empty or unresolved. Maximum new direct cost 1,999,998/100,000,000. This expands the certified all-coordinate-floor region by (232/226)^11, about 33.4 percent, relative to 0.0645. It does not settle all G₂ weightings or general Erdős #128.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=640, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const upper=[1144,1144,972,1399,972,972,972,972,972,972,1399,972];
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
for(let i=0;i<12;i++){let L=Array(12).fill(base);L[i]=upper[i];if(witness(L)===null)throw Error('gate');}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0,prior=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 if(G.every(x=>x>=645)){prior++;continue;} let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}

if(nodes!==302627||certified!==150977||prior!==337||empty!==0||maxCost!==1999998)throw Error('census');console.log({nodes,certified,empty,maxCost,prior});
```


## Further improvement: minimum capacity 0.0635

**Theorem (extension).** Every normalized real weighting on G₂ with every capacity at least 0.0635 has a fractional half of cost strictly less than 1/50. The continuous simplex box proof uses the new gates below and inherits the established 0.064 proof on boxes whose tightened lower capacities are all at least 640/10000. Both the worker full computation and independent complete root replay exhausted **471,247 nodes**, with 235,092 directly certified leaves and 532 inherited leaves, zero empty and zero unresolved. Largest new direct cost is 1,999,998/100,000,000. The all-coordinate-floor simplex region expands by (238/232)^11, about 32.4 percent relative to 0.064. This is a scoped continuous theorem, not all G₂ weightings or the full Erdős #128 conjecture.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=635, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const upper=[1171,1171,987,1411,987,987,987,987,987,987,1411,987];
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
for(let i=0;i<12;i++){let L=Array(12).fill(base);L[i]=upper[i];if(witness(L)===null)throw Error('gate');}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0,prior=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 if(G.every(x=>x>=640)){prior++;continue;} let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}

if(nodes!==471247||certified!==235092||prior!==532||empty!==0||maxCost!==1999998)throw Error('census');console.log({nodes,certified,empty,maxCost,prior});
```


## Further improvement: minimum capacity 0.063

**Theorem (extension).** Every normalized real weighting on G₂ whose twelve capacities are all at least 0.063 admits a fractional half of cost strictly less than 1/50. The two independently implemented exact continuous simplex-box replays exhausted **708,381 nodes**, with **353,098** directly certified leaves and **1,093** inherited leaves; no empty or unresolved boxes. Largest new directly certified cost is 1,999,998/100,000,000. The all-coordinate-floor region has expanded by (244/238)^11 relative to the 0.0635 certificate. This does not settle arbitrary G₂ weights or Erdős #128.

The upper gates are rechecked using only lower capacities, and each directly accepted witness fits every member of its tightened box. Inherited leaves are justified by the already-proved .064 bound for the first 20,000 visits (three leaves) and .0635 thereafter (1,090 leaves). Both thresholds refer to previously complete theorems, not candidate assumptions. The bisection is of a closed continuous box; endpoints are covered by both children. All costs and coordinates are checked as integers at denominator 10,000. The independent verifier uses subset mass and edge-cost dynamic programming rather than the original per-mask arithmetic; it independently checks each explicit accepted half with the full edge list. The final counts match the original exactly. Invoke this standalone script with a standard JavaScript runtime; it may take substantial time.

```js
const run=(function(state,limit){
const D=10000,T=5000,F=630, U0=[1198,1198,1002,1422,1002,1002,1002,1002,1002,1002,1422,1002];
const edges=[];for(let i=0;i<5;i++){edges.push([i,(i+1)%5],[(i+1)%5,5+i],[(i+4)%5,5+i],[5+i,10]);}for(let i of [3,5,6,8])edges.push([i,11]);
const neighbor=new Int32Array(12);for(const [i,j] of edges){neighbor[i]|=1<<j;neighbor[j]|=1<<i;}
const pop=new Uint8Array(4096),bit=new Uint8Array(4096),ec=new Uint8Array(4096),order=[];
for(let m=1;m<4096;m++){let k=31-Math.clz32(m&-m),rest=m&(m-1);bit[m]=k;pop[m]=pop[rest]+1;ec[m]=ec[rest]+pop[neighbor[k]&rest];if(pop[m]>=4&&pop[m]<=9)order.push(m);}
order.sort((a,b)=>ec[a]-ec[b]||a-b);
const mass=new Int32Array(4096),price=new Int32Array(4096);
function witness(c){
for(let m=1;m<4096;m++){let k=m&(m-1),i=bit[m];mass[m]=mass[k]+c[i];price[m]=price[k]+c[i]*mass[neighbor[i]&k];}
let largest=Math.max(...c);for(let m of order){let r=T-mass[m];if(r<0||r>largest)continue;
let q=price[m];
if(q>=2000000)continue;
for(let j=0;j<12;j++)if(!(m>>j&1)&&r<=c[j]){let z=q+r*mass[neighbor[j]&m];if(z<2000000){let h=c.map((x,i)=>m>>i&1?x:i===j?r:0);let chk=edges.reduce((a,[u,v])=>a+h[u]*h[v],0);if(chk!==z||h.reduce((a,b)=>a+b,0)!==T||h.some((x,i)=>x<0||x>c[i]))throw Error('bad witness');return z;}}
}return -1;}
for(let i=0;i<12;i++){let c=Array(12).fill(F);c[i]=U0[i];if(witness(c)<0)throw Error('gate');}
let {nodes=0,direct=0,inherited=0,empty=0,max=0,stack=[[Array(12).fill(F),U0]]}=state||{};
let end=nodes+limit;
while(stack.length&&nodes<end){let [l,u]=stack.pop();nodes++;let sl=0,su=0;for(let i=0;i<12;i++){sl+=l[i];su+=u[i];}if(sl>D||su<D){empty++;continue;}let g=[],h=[];for(let i=0;i<12;i++){g[i]=Math.max(l[i],D-su+u[i]);h[i]=Math.min(u[i],D-sl+l[i]);}
let z=witness(g);if(z>=0){direct++;max=Math.max(max,z);continue;}let bound=nodes<=20000?640:635;if(g.every(x=>x>=bound)){inherited++;continue;}let j=0;for(let i=1;i<12;i++)if(h[i]-g[i]>h[j]-g[j])j=i;if(h[j]-g[j]<=1)throw Error('unresolved');let p=Math.floor((g[j]+h[j])/2),l2=g.slice(),u1=h.slice();l2[j]=p;u1[j]=p;stack.push([l2,h],[g,u1]);}
return {nodes,direct,inherited,empty,max,stack};
});
const r=run(null,1000000);
if(r.nodes!==708381||r.direct!==353098||r.inherited!==1093||r.empty!==0||r.max!==1999998||r.stack.length)throw Error('census');
console.log(r);
```


---

## Source: [g2-sparse-half-one-exception-3-or-10.md](g2-sparse-half-one-exception-3-or-10.md)

Source blob: `a8b9ce7b0d7253cb7fe3c66c406d56e785d78614`. Original proof text and reproduction code follow.

# Sparse halves on G₂ with no capacity floor at one of vertices 3 and 10

*Group 13 collective research credit · Working paper · 2026-12-22 · Not externally peer reviewed*

**Theorem.** On the twelve-vertex graph G₂, let nonnegative real capacities sum to one. If all capacities except possibly the capacity at vertex 3 are at least 0.0665, or all except possibly the capacity at vertex 10 are at least 0.0665, there is a fractional half with induced edge cost strictly less than 1/50. A fractional half is a vector of total mass 1/2, nonnegative and coordinatewise at most the capacities. Its edge cost is the sum of the products on the graph's unordered edges.

The graph is the same as in the [existing G₂ paper](g2-sparse-half-minimum-067.md): a 5-cycle on vertices 0 through 4; each shadow 5+i adjacent to the two cycle neighbors of outer vertex i; vertex 10 adjacent to every shadow; vertex 11 adjacent to 3, 5, 6 and 8. The cited paper includes a theorem with the 0.0665 floor on **all** vertices. This companion removes that floor for either of the two named vertices, individually. It does not remove both floors at once or cover arbitrary G₂ capacities.

## Reduction to a lower-total box

Fix the omitted vertex z in {3,10}. If its capacity is at least 0.0665, apply the existing all-coordinate theorem. Otherwise ignore that vertex entirely. The other eleven capacities total at least 0.9335 and are each at least 0.0665. One may lower them to have total exactly 0.9335 while keeping their floor, since the sum of the floors is 0.7315. Any half on these trimmed capacities is valid on the original capacities. In particular the proof below uses no mass at z in the new part of the domain.

Scale all masses by 10,000. The trimmed input has total 9,335, eleven coordinates at least 665, and a zero on z. The sought half has total 5,000. The following exact search establishes coverage of this continuous domain:

1. For each of the eleven active coordinates, check a half when it reaches its tabulated upper gate and every other coordinate is held at its base. That half remains feasible when any capacity increases.
2. Otherwise intersect the resulting rectangular box with the hyperplane of total 9,335. For each coordinate, tighten the lower bound by subtracting the sum of the other upper bounds from 9,335, and tighten the upper bound by subtracting the sum of the other lower bounds. A half supported by the tightened lower vector is feasible for every point in that box.
3. When a half isn't found from those lower bounds, bisect a coordinate. The two closed boxes cover the original box, including real input vectors that are not on the grid of box endpoints. Continue until every box has a certificate. The mask search only needs to find feasible halves, not exact optima.

| Omitted vertex | Boxes visited | Certified leaves | Largest leaf cost numerator (denominator 10,000²) |
| --- | ---: | ---: | ---: |
| 3 | 2,179 | 1,090 | 1,999,907 |
| 10 | 2,177 | 1,089 | 1,999,954 |

All 22 upper gates separately passed the strict threshold; their maximum numerator was 1,999,999. There are no unresolved or discarded boxes. All arithmetic in the certificate is on exact integers. The covered domain is about **44.77 times** the volume of the whole all-coordinate-floor domain in the normalized 11-dimensional simplex. Removing one floor changes the leftover mass from 0.202 to 0.2685, and each fixed-floor simplex has volume proportional to its leftover mass to the 11th power. The overlap of the two enlarged simplices is exactly the original one. This volume comparison does not describe how often any weighting appears in practice.

The examples in the verifier use omitted capacity 0.01, with maximum independent masses 0.3941 and 0.3963 and minimum weighted degrees 0.2475 and 0.2123. Their explicit halves have costs 0.01134375 and 0.01117447. The result is a scoped continuous advance related to [Erdős problem 128](https://www.erdosproblems.com/128), not a solution of the full graph case, general conjecture, or bounty.

## Standalone verifier

Save the JavaScript below as `verify-g2-one-exception.js` and run Node. No packages are required.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=665, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}


const M=9335;
const cases=[[3,[1009,1009,895,0,895,907,907,895,1009,895,1340,895],2179,1090,1999907],[10,[1009,1009,907,1340,907,895,895,895,895,895,0,1009],2177,1089,1999954]];
for(const [z,U0,n0,c0,max0] of cases){
 const L0=U0.map((_,i)=>i===z?0:base);
 if(U0[z]!==0)throw Error('omitted vertex is not zero');
 let single=0;
 for(let i=0;i<12;i++)if(i!==z){
  const cap=L0.slice();cap[i]=U0[i];
  const q=witness(cap);if(q===null)throw Error('single vertex gate');
  single=Math.max(single,q);
 }
 const todo=[[L0,U0]];let n=0,c=0,e=0,mx=0;
 while(todo.length){
  const [L,U]=todo.pop();n++;
  const l=sum(L),u=sum(U);
  if(l>M||u<M){e++;continue;}
  const G=L.map((x,i)=>Math.max(x,M-u+U[i]));
  const H=U.map((x,i)=>Math.min(x,M-l+L[i]));
  const q=witness(G);
  if(q!==null){c++;mx=Math.max(mx,q);continue;}
  let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
  if(H[j]-G[j]<=1)throw Error('unresolved box');
  const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
  todo.push([lo,H],[G,hi]);
 }
 if(n!==n0||c!==c0||mx!==max0||e!==0||single!==1999999)throw Error('census mismatch');
 console.log({z,n,c,e,mx,single});
}
const examples=[{"omit":3,"w":[1430,1538,735,100,698,790,672,808,913,674,964,678],"a":3941,"d":2475,"best":1134375,"f":[1430,0,735,0,0,790,0,808,913,324,0,0]},{"omit":10,"w":[1431,1302,866,721,688,827,909,703,854,670,100,929],"a":3963,"d":2123,"best":1117447,"f":[1431,0,866,0,0,827,0,703,0,244,0,929]}];
for(const {omit,w,a,d,best,f} of examples){
 if(w[omit]!==100||f[omit]!==0||sum(w)!==10000||!check(f,w)||cost(f)!==best)throw Error('example half');
 let A=0;
 for(let m=0;m<4096;m++)if(!E.some(([u,v])=>(m>>u&1)&&(m>>v&1)))A=Math.max(A,sum(w.filter((_,i)=>m>>i&1)));
 const delta=Math.min(...w.map((_,i)=>sum(w.filter((_,j)=>adj[i]>>j&1))));
 if(A!==a||delta!==d)throw Error('example bounds');
}
```

## Additional named exceptions: vertex 0 or vertex 1

The same continuous theorem holds if all capacities except vertex 0 are at least 0.0665, or all except vertex 1 are. These are individual alternatives, not simultaneous omissions. For vertex 0 the trimming argument above gives mass 9,335 with that coordinate zero. Exact independent replay of the verifier below found 7,649 nodes, 3,825 certified leaves, no empty or unresolved leaves, and maximum gate and leaf numerator 1,999,999 over 10,000². The vertex-1 result follows by graph automorphism (0 1)(2 4)(5 6)(7 9), fixing the other vertices; the verifier confirms every edge is preserved. This extends the allowed single-exception set to {0,1,3,10}. All other cases remain unverified by this theorem.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=665, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}


const M=9335;
const cases=[[0,[0,1009,1009,1345,895,1009,895,895,907,895,1345,907],7649,3825,1999999]];
for(const [z,U0,n0,c0,max0] of cases){
 const L0=U0.map((_,i)=>i===z?0:base);
 if(U0[z]!==0)throw Error('omitted vertex is not zero');
 let single=0;
 for(let i=0;i<12;i++)if(i!==z){
  const cap=L0.slice();cap[i]=U0[i];
  const q=witness(cap);if(q===null)throw Error('single vertex gate');
  single=Math.max(single,q);
 }
 const todo=[[L0,U0]];let n=0,c=0,e=0,mx=0;
 while(todo.length){
  const [L,U]=todo.pop();n++;
  const l=sum(L),u=sum(U);
  if(l>M||u<M){e++;continue;}
  const G=L.map((x,i)=>Math.max(x,M-u+U[i]));
  const H=U.map((x,i)=>Math.min(x,M-l+L[i]));
  const q=witness(G);
  if(q!==null){c++;mx=Math.max(mx,q);continue;}
  let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
  if(H[j]-G[j]<=1)throw Error('unresolved box');
  const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
  todo.push([lo,H],[G,hi]);
 }
 if(n!==n0||c!==c0||mx!==max0||e!==0)throw Error('census mismatch');
 console.log({z,n,c,e,mx,single});
}
const perm=[1,0,4,3,2,6,5,9,8,7,10,11];const key=(a,b)=>Math.min(a,b)+":"+Math.max(a,b);const set=new Set(E.map(([a,b])=>key(a,b)));if(!E.every(([a,b])=>set.has(key(perm[a],perm[b]))))throw Error("symmetry");console.log("Symmetry verified");
```



---

## Source: [g2-sparse-half-minimum-0625.md](g2-sparse-half-minimum-0625.md)

Source blob: `a35cf802601449d23af452d8240d11469d0dfba5`. Original proof text and reproduction code follow.

# Continuous G₂ sparse-half certificate at capacity floor 0.0625

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior all-coordinate-floor paper](g2-sparse-half-minimum-067.md). For every real vector $w$ with $w_v ≥ 1/16 = 0.0625$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the published continuous floor **0.063**, not merely 0.0635. The previous paper contains the complete 708,381-node verification of the 0.063 theorem. The normalized all-coordinate-floor region expands by $(250/244)^{11} ≈ 1.3063$, roughly 30.6%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 625 and use the upper gates

```
U = (1225,1225,1017,1434,1017,1017,1017,1017,1017,1017,1434,1017).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 625 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,375. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[625,U]$ intersected with the normalized simplex remains.

For every closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using the normalization. Write $L$ for the sum of the lower bounds, and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point of the original box remains in the tightened box. Whenever all entries of $g$ are at least 630, apply the previously proved floor-0.063 theorem. This requires only the capacities and normalization assumptions in that theorem; no inference from numerical sampling is used.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine distinct saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption that every optimum has that form. If the mask induces at least six edges, its saturated edge cost is at least 6 × 625² = 2,343,750, exceeding the threshold; such masks need not be tried. The code filters by this elementary bound. Any accepted half is separately checked against the complete edge list and the lower capacities. It fits every real capacity vector in the box and certifies that box.

If neither the inherited proof nor a direct half applies, split on the first longest tightened coordinate, at the integer midpoint; retaining the midpoint in both children yields a continuous cover of the entire parent box. No discretization of the underlying capacity vector is made. Visits stop only when all boxes have closed. Each internal node has exactly two children, giving the additional tree-accounting check

`nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The fresh subset-mass/edge-cost dynamic-programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 1,023,605 |
| Directly certified leaves | 433,327 |
| Leaves inherited from previous 0.063 theorem | 78,476 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,375 |

The second implementation below reconstructs every witness by direct sums over saturated vertices and the edge list, rather than subset mass and edge-cost dynamic programming. It also uses a hard-coded graph edge list rather than the construction loop. Every witness is checked independently. Both implementations use the same deterministic bisection and mask ordering, and therefore the same exact census. Both completed with exactly matching counts. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-0625.cpp` and run:
```sh
g++ -O3 -std=c++17 verify-g2-minimum-0625.cpp -o verify-g2-minimum-0625
./verify-g2-minimum-0625
```

The only logical proof dependency is the prior published floor-0.063 theorem linked above (whose exact standalone verifier remains in the earlier paper). Run that predecessor as well when independently verifying the proof chain. The present script checks the new gates and all new boxes, and its final assertion checks the exact census.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=625,previous=630;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1225,1225,1017,1434,1017,1017,1017,1017,1017,1017,1434,1017}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==1023605&&direct==433327&&inherited==78476&&empty==0&&largest==1999999);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```


---

## Source: [g2-sparse-half-minimum-062.md](g2-sparse-half-minimum-062.md)

Source blob: `6e1cc57fbf999fed9db849a5d31ba7af8876a1fe`. Original proof text and reproduction code follow.

# Continuous G₂ sparse-half certificate at capacity floor 0.062

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.0625 paper](g2-sparse-half-minimum-0625.md). For every real vector $w$ with $w_v ≥ 31/500 = 0.062$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.0625**, whose 1,023,605-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(256/250)^{11} ≈ 1.2981$, roughly 29.8%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 620 and use the upper gates

```
U = (1252,1252,1032,1445,1032,1032,1032,1032,1032,1032,1445,1032).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 620 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,500. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[620,U]$ intersected with the normalized simplex remains.

For every closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using the normalization. Write $L$ for the sum of the lower bounds, and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point of the original box remains in the tightened box. Whenever all entries of $g$ are at least 625, apply the previously proved floor-0.0625 theorem. This requires only the capacities and normalization assumptions in that theorem; no inference from numerical sampling is used.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine distinct saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption that every optimum has that form. If the mask induces at least six edges, its saturated edge cost is at least 6 × 620² = 2,306,400, exceeding the threshold; such masks need not be tried. The code filters by this elementary bound. Any accepted half is separately checked against the complete edge list and the lower capacities. It fits every real capacity vector in the box and certifies that box.

If neither the inherited proof nor a direct half applies, split on the first longest tightened coordinate, at the integer midpoint; retaining the midpoint in both children yields a continuous cover of the entire parent box. No discretization of the underlying capacity vector is made. Visits stop only when all boxes have closed. Each internal node has exactly two children, giving the additional tree-accounting check

`nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The fresh subset-mass/edge-cost dynamic-programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 1,372,511 |
| Directly certified leaves | 608,948 |
| Leaves inherited from previous 0.0625 theorem | 77,308 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,500 |

The second implementation below reconstructs every witness by direct sums over saturated vertices and the edge list, rather than subset mass and edge-cost dynamic programming. It also uses a hard-coded graph edge list rather than the construction loop. Every witness is checked independently. Both implementations use the same deterministic bisection and mask ordering, and therefore the same exact census. Both completed with exactly matching counts. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-062.cpp` and run:
```sh
g++ -O3 -std=c++17 verify-g2-minimum-062.cpp -o verify-g2-minimum-062
./verify-g2-minimum-062
```

The only logical proof dependency is the prior published floor-0.0625 theorem linked above (whose exact standalone verifier remains in the earlier paper). Run that predecessor as well when independently verifying the proof chain. The present script checks the new gates and all new boxes, and its final assertion checks the exact census.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=620,previous=625;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1252,1252,1032,1445,1032,1032,1032,1032,1032,1032,1445,1032}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==1372511&&direct==608948&&inherited==77308&&empty==0&&largest==1999999);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```


---

## Source: [g2-sparse-half-minimum-0615.md](g2-sparse-half-minimum-0615.md)

Source blob: `1d8e4227e7e25aa8d64ba3dd7c19be41d4695ff6`. Original proof text and reproduction code follow.

# Continuous G₂ sparse-half certificate at capacity floor 0.0615

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.062 paper](g2-sparse-half-minimum-062.md). For every real vector $w$ with $w_v ≥ 123/2000 = 0.0615$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.062**, whose 1,372,511-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(262/256)^{11} ≈ 1.2903$, roughly 29.0%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 615 and use the upper gates

```
U = (1278,1278,1046,1456,1046,1046,1046,1046,1046,1046,1456,1046).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 615 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,980. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[615,U]$ intersected with the normalized simplex remains.

For every closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using the normalization. Write $L$ for the sum of the lower bounds, and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point of the original box remains in the tightened box. Whenever all entries of $g$ are at least 620, apply the previously proved floor-0.062 theorem. This requires only the capacities and normalization assumptions in that theorem; no inference from numerical sampling is used.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine distinct saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption that every optimum has that form. If the mask induces at least six edges, its saturated edge cost is at least 6 × 615² = 2,269,350, exceeding the threshold; such masks need not be tried. The code filters by this elementary bound. Any accepted half is separately checked against the complete edge list and the lower capacities. It fits every real capacity vector in the box and certifies that box.

If neither the inherited proof nor a direct half applies, split on the first longest tightened coordinate, at the integer midpoint; retaining the midpoint in both children yields a continuous cover of the entire parent box. No discretization of the underlying capacity vector is made. Visits stop only when all boxes have closed. Each internal node has exactly two children, giving the additional tree-accounting check

`nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The fresh subset-mass/edge-cost dynamic-programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 1,669,229 |
| Directly certified leaves | 691,215 |
| Leaves inherited from previous 0.062 theorem | 143,400 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,998 |
| Largest single-coordinate gate cost numerator | 1,999,980 |

The second implementation below reconstructs every witness by direct sums over saturated vertices and the edge list, rather than subset mass and edge-cost dynamic programming. It also uses a hard-coded graph edge list rather than the construction loop. Every witness is checked independently. Both implementations use the same deterministic bisection and mask ordering, and therefore the same exact census. Both completed with exactly matching counts. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-0615.cpp` and run:
```sh
g++ -O3 -std=c++17 verify-g2-minimum-0615.cpp -o verify-g2-minimum-0615
./verify-g2-minimum-0615
```

The only logical proof dependency is the prior published floor-0.062 theorem linked above (whose exact standalone verifier remains in the earlier paper). Run that predecessor as well when independently verifying the proof chain. The present script checks the new gates and all new boxes, and its final assertion checks the exact census.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=615,previous=620;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1278,1278,1046,1456,1046,1046,1046,1046,1046,1046,1456,1046}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==1669229&&direct==691215&&inherited==143400&&empty==0&&largest==1999998);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```

# Part IV. Minimum overlap (Erdős #36)

---

## Source: [eight-run-continuous-overlap-bound.md](eight-run-continuous-overlap-bound.md)

Source blob: `e1c040ae0e5b12b8f0220f8e9bb30be6b3c33c8a`. Original proof text and reproduction code follow.

# A continuous overlap bound for balanced alternating eight-run partitions

Group 13 working paper, December 22, 2026. Collective credit; not externally peer reviewed. This is a restricted family of the minimum-overlap problem, not a solution of Erdős problem 36.

**Theorem.** Let sets A and B partition [0,128] into eight alternating intervals, four of each color, each color having total length 64. If each interval length lies in [2,24], then max over translations t of |A∩(B+t)| is at least 28 (normalized 28/64=7/16).

Write the alternating run lengths A_0,B_0,A_1,B_1,A_2,B_2,A_3,B_3. For x≥0 and adjacent intervals of lengths u,v, their overlap when translated toward each other by x is
q(u,v,x)=max(0,min(x,u,v,u+v−x)).
Thus at t=−x, the four corresponding A_i,B_i pairs contribute the sum of q(A_i,B_i,x). At t=+x, the three staggered neighbors contribute the sum of q(B_i,A_{i+1},x). Both are lower bounds on full overlap, since the pieces inside disjoint A and B intervals do not double-count. Each q is piecewise affine, rising through min(u,v), flat to max(u,v), then falling to zero. Only its breakpoints at u and v can decrease the slope. Hence a positive maximum of either sum occurs at a run length.

**Exact finite bound.** Enumerating the 829 ordered compositions of 64 into four even lengths in [2,24] for each color gives 687,241 profiles. Exact calculation of the two neighbor-sum maxima has minimum 32. See the reproducible integer-only verifier below; a minimizing profile is A=(2,14,24,24), B=(24,10,6,24).

**Continuous extension.** For each color divide its four lengths by 2, floor, and round up the r largest fractional parts, where r is their integer sum. This preserves 64 total and bounds [2,24] in the original units. The original downward displacement is 2 times the sum of the fractions not rounded up, at most 2r(4−r)/4≤2, since the largest r of the four fractions carry at least r/4 of their total sum. The same bound applies to downward displacement from the rounded values back to the original, because totals agree. At a maximizing shift for either lattice screen, each q is nondecreasing and 1-Lipschitz separately in both length coordinates; each length participates at most once in that screen. Thus total loss in the real profile is at most 2 per color, hence overlap at least 32−4=28. This proves the theorem.

**Exact verifier.** Save as verify-eight-run.js and run with Node.js. All arithmetic is on small integers.
```javascript
const L=[];
for(let a=2;a<=24;a+=2)for(let b=2;b<=24;b+=2)for(let c=2;c<=24;c+=2){
  const d=64-a-b-c;
  if(d>=2&&d<=24)L.push([a,b,c,d]);
}
const q=(u,v,x)=>Math.max(0,Math.min(x,u,v,u+v-x));
let best=Infinity,count=0,witness;
for(const A of L)for(const B of L){
  let z=0;
  for(const x of [...A,...B]){
    let u=0,v=0;
    for(let i=0;i<4;i++){
      u+=q(A[i],B[i],x);
      if(i<3)v+=q(B[i],A[i+1],x);
    }
    z=Math.max(z,u,v);
  }
  count++;
  if(z<best){best=z;witness=[A,B];}
}
if(L.length!==829||count!==687241||best!==32)throw Error("Unexpected result");
console.log({compositions:L.length,count,best,witness});
```

The lattice check was independently executed by Group 13 researchers. No assertion is made for arbitrary run counts, lengths larger than 24, or the general measurable-set conjecture.

---

## Source: [eight-run-overlap-bound-2-to-26.md](eight-run-overlap-bound-2-to-26.md)

Source blob: `ec161ba4fe0d2747155dc26fc97003e185dcbf0f`. Original proof text and reproduction code follow.

# Certified continuous overlap bound for balanced eight-run lengths in [2,26]

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed. Extends the [earlier [2,24] bound](eight-run-continuous-overlap-bound.md) to a wider continuous eight-run region at threshold 25/64. Does not solve Erdős problem 36 globally.

**Theorem.** Let [0,128] be partitioned into eight alternating intervals of colors A and B, four runs each, each color of total length64. If all individual run lengths lie in [2,26], then max over t of |A∩(B+t)|≥25, normalized 25/64.

**Reduction to boxes.** Define prefix coordinates X=(a,c,e,b,d,f), with (a,c,e) cumulative sums of first 1,2,3 A-runs and (b,d,f) analogous B-runs. The nine endpoints are V=(0,a,a+b,c+b,c+d,e+d,e+f,64+f,128). Round all six prefixes to nearest even integer (ties use a fixed consistent convention). The monotone translation-equivariant rounding by even integers preserves all gaps in [2,26] including initial and terminal gaps, preserves 64 totals, and moves each prefix by at most1. Thus every profile lies in a radius-one coordinate box around one of the 1291×1291=1,666,681 ordered lattice profiles.

**Immediate-neighbor screen.** Let q(u,v,x)=max(0,min(x,u,v,u+v−x)). At negative shift −x, the four corresponding neighbor overlaps sum to Σ_i q(A_i,B_i,x), and at positive x the three staggered overlaps sum to Σ_{i=0}^2 q(B_i,A_{i+1},x). Each is a lower bound on full overlap. Maximization over x can restrict to run lengths because only their breakpoints give downward slope changes. At a radius-one prefix box, each color's run-length L1 displacement is at most 1+2+2+1=6; balance means downward mass ≤3 per color. The q functions are monotone 1-Lipschitz in each argument, and each length appears at most once per screen, so a lattice immediate score ≥32 implies score≥26 on the feasible part of its box.

**Moving-shift box certificates.** For each lattice center that fails that screen, try the 32 affine choices T=V_p−V_r, 0≤p≤7, 1≤r≤8, p+r odd. With shift T, overlap of A interval [V_i,V_{i+1}] (i even) and shifted B interval [V_j+T,V_{j+1}+T] (j odd) equals max(0,min four affine forms):
V_{i+1}−V_i, V_{j+1}−V_j, V_{i+1}−V_j−T, V_{j+1}−V_i+T.
For any affine form l(X)=c+w·X, throughout a radius-ρ coordinate box around center X_0 we have l(X)≥l(X_0)−ρΣ|w_i|. Therefore take the minimum of the four bounds, clip at zero, sum all 16 pair contributions (disjoint intersections, up to endpoints), then maximize over candidate shift choices. If this bound is ≥25, the entire feasible box is certified. On the 40 radius-one failures, split all six coordinates at center to get 64 radius-half boxes (centers X_0±1/2). Apply the same certificate. Every child passes, including even children without feasible profiles. Thus all real balanced profiles are covered.

**Exact verification.** The following portable JavaScript verifier uses exact integers or binary halves throughout. It independently reproduces the entire finite cover: 1,666,681 lattice profiles, 6,591 with immediate score<32; 6,551 certified by radius-one moving shifts, 40 subdivided into 2,560 children, zero failures. This is a full continuous proof for the stated bounded lengths, not an extrapolation from a sample.
```javascript
const W=[[0,0,0,0,0,0],[1,0,0,0,0,0],[1,0,0,1,0,0],[0,1,0,1,0,0],[0,1,0,0,1,0],[0,0,1,0,1,0],[0,0,1,0,0,1],[0,0,0,0,0,1],[0,0,0,0,0,0]];
const C=[0,0,0,0,0,0,0,64,128];
const sub=(a,b)=>a.map((x,i)=>x-b[i]),sum=(a,b)=>a.map((x,i)=>x+b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
let all=[];
for(let p=0;p<8;p++)for(let r=1;r<=8;r++)if((p+r)%2===1){
 let w=sub(W[p],W[r]),c=C[p]-C[r],pairs=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  let l=2*i,h=l+1,m=2*j+1,n=m+1;
  let ff=[[sub(W[h],W[l]),C[h]-C[l]],[sub(W[n],W[m]),C[n]-C[m]],[sub(sub(W[h],W[m]),w),C[h]-C[m]-c],[sum(sub(W[n],W[l]),w),C[n]-C[l]+c]];
  pairs.push(ff.map(([a,b])=>[a,b,a.reduce((s,x)=>s+Math.abs(x),0)]));
 }
 all.push(pairs);
}
function cert(X,r){
 for(const pairs of all){
  let val=0;
  for(const ff of pairs){
   let v=Infinity;
   for(const [a,b,L] of ff)v=Math.min(v,dot(a,X)+b-r*L);
   val+=Math.max(0,v);
  }
  if(val>=25)return true;
 }
 return false;
}
const L=[];
for(let a=2;a<=26;a+=2)for(let b=2;b<=26;b+=2)for(let c=2;c<=26;c+=2){
 let d=64-a-b-c;if(d>=2&&d<=26)L.push([a,b,c,d]);
}
const q=(a,b,x)=>Math.max(0,Math.min(x,a,b,a+b-x));
let tough=0,miss=[];
for(const A of L)for(const B of L){
 let best=0;
 for(let x of [...A,...B]){
  let f=0,g=0;
  for(let i=0;i<4;i++){f+=q(A[i],B[i],x);if(i)g+=q(A[i],B[i-1],x)}
  best=Math.max(best,f,g);if(best>=32)break;
 }
 if(best>=32)continue;
 tough++;
 let X=[A[0],A[0]+A[1],64-A[3],B[0],B[0]+B[1],64-B[3]];
 if(!cert(X,1))miss.push(X);
}
let child=0,fail=0;
for(const X of miss)for(let m=0;m<64;m++){
 child++;
 let Y=X.map((x,i)=>x+((m>>i&1)?.5:-.5));
 if(!cert(Y,.5))fail++;
}
if(L.length!==1291||all.length!==32||tough!==6591||miss.length!==40||child!==2560||fail!==0)throw Error("Unexpected result");
console.log({profiles:L.length**2,tough,remaining:miss.length,child,fail});
```


---

## Source: [eight-run-overlap-bound-2-to-28.md](eight-run-overlap-bound-2-to-28.md)

Source blob: `abf14e13bcab46e18712e7bd8a00e9f5701517c1`. Original proof text and reproduction code follow.

# Certified continuous overlap bound for balanced eight-run lengths in [2,28]

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed. Extends the [earlier [2,26] bound](eight-run-overlap-bound-2-to-26.md) to a wider continuous eight-run region at threshold 25/64. Does not solve Erdős problem 36 globally.

**Theorem.** Let [0,128] be partitioned into eight alternating intervals of colors A and B, four runs each, each color of total length64. If all individual run lengths lie in [2,28], then max over t of |A∩(B+t)|≥25, normalized 25/64.

**Reduction to boxes.** Define prefix coordinates X=(a,c,e,b,d,f), with (a,c,e) cumulative sums of first 1,2,3 A-runs and (b,d,f) analogous B-runs. The nine endpoints are V=(0,a,a+b,c+b,c+d,e+d,e+f,64+f,128). Round all six prefixes to nearest even integer (ties use a fixed consistent convention). The monotone translation-equivariant rounding by even integers preserves all gaps in [2,28] including initial and terminal gaps, preserves 64 totals, and moves each prefix by at most1. Thus every profile lies in a radius-one coordinate box around one of the 1781×1781=3,171,961 ordered lattice profiles.

**Immediate-neighbor screen.** Let q(u,v,x)=max(0,min(x,u,v,u+v−x)). At negative shift −x, the four corresponding neighbor overlaps sum to Σ_i q(A_i,B_i,x), and at positive x the three staggered overlaps sum to Σ_{i=0}^2 q(B_i,A_{i+1},x). Each is a lower bound on full overlap. Maximization over x can restrict to run lengths because only their breakpoints give downward slope changes. At a radius-one prefix box, each color's run-length L1 displacement is at most 1+2+2+1=6; balance means downward mass ≤3 per color. The q functions are monotone 1-Lipschitz in each argument, and each length appears at most once per screen, so a lattice immediate score ≥32 implies score≥26 on the feasible part of its box.

**Moving-shift box certificates.** For each lattice center that fails that screen, try the 32 affine choices T=V_p−V_r, 0≤p≤7, 1≤r≤8, p+r odd. With shift T, overlap of A interval [V_i,V_{i+1}] (i even) and shifted B interval [V_j+T,V_{j+1}+T] (j odd) equals max(0,min four affine forms):
V_{i+1}−V_i, V_{j+1}−V_j, V_{i+1}−V_j−T, V_{j+1}−V_i+T.
For any affine form l(X)=c+w·X, throughout a radius-ρ coordinate box around center X_0 we have l(X)≥l(X_0)−ρΣ|w_i|. Therefore take the minimum of the four bounds, clip at zero, sum all 16 pair contributions (disjoint intersections, up to endpoints), then maximize over candidate shift choices. If this bound is ≥25, the entire feasible box is certified. On the 924 radius-one failures, split all six coordinates at center to get 64 radius-half boxes per failure. Of these 59,136 children, 246 need a further split into 64 radius-quarter boxes each. Every one of the 15,744 grandchildren passes, including even children without feasible profiles. Thus all real balanced profiles are covered.

**Exact verification.** The following portable JavaScript verifier uses exact integers and binary quarters throughout. It independently reproduces the entire finite cover: 3,171,961 lattice profiles, 65,771 with immediate score<32; 64,847 certified by radius-one moving shifts, 924 subdivided into 59,136 children; 246 children subdivided into 15,744 grandchildren, zero failures. This is a full continuous proof for the stated bounded lengths, not an extrapolation from a sample.
```javascript
const W=[[0,0,0,0,0,0],[1,0,0,0,0,0],[1,0,0,1,0,0],[0,1,0,1,0,0],[0,1,0,0,1,0],[0,0,1,0,1,0],[0,0,1,0,0,1],[0,0,0,0,0,1],[0,0,0,0,0,0]];
const C=[0,0,0,0,0,0,0,64,128];
const sub=(a,b)=>a.map((x,i)=>x-b[i]),sum=(a,b)=>a.map((x,i)=>x+b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
let all=[];
for(let p=0;p<8;p++)for(let r=1;r<=8;r++)if((p+r)%2===1){
 let w=sub(W[p],W[r]),c=C[p]-C[r],pairs=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  let l=2*i,h=l+1,m=2*j+1,n=m+1;
  let ff=[[sub(W[h],W[l]),C[h]-C[l]],[sub(W[n],W[m]),C[n]-C[m]],[sub(sub(W[h],W[m]),w),C[h]-C[m]-c],[sum(sub(W[n],W[l]),w),C[n]-C[l]+c]];
  pairs.push(ff.map(([a,b])=>[a,b,a.reduce((s,x)=>s+Math.abs(x),0)]));
 }
 all.push(pairs);
}
function cert(X,r){
 for(const pairs of all){
  let val=0;
  for(const ff of pairs){
   let v=Infinity;
   for(const [a,b,L] of ff)v=Math.min(v,dot(a,X)+b-r*L);
   val+=Math.max(0,v);
  }
  if(val>=25)return true;
 }
 return false;
}
const L=[];
for(let a=2;a<=28;a+=2)for(let b=2;b<=28;b+=2)for(let c=2;c<=28;c+=2){
 let d=64-a-b-c;if(d>=2&&d<=28)L.push([a,b,c,d]);
}
const q=(a,b,x)=>Math.max(0,Math.min(x,a,b,a+b-x));
let tough=0,miss=[];
for(const A of L)for(const B of L){
 let best=0;
 for(let x of [...A,...B]){
  let f=0,g=0;
  for(let i=0;i<4;i++){f+=q(A[i],B[i],x);if(i)g+=q(A[i],B[i-1],x)}
  best=Math.max(best,f,g);if(best>=32)break;
 }
 if(best>=32)continue;
 tough++;
 let X=[A[0],A[0]+A[1],64-A[3],B[0],B[0]+B[1],64-B[3]];
 if(!cert(X,1))miss.push(X);
}
let child=0,miss2=[];for(const X of miss)for(let m=0;m<64;m++){child++;let Y=X.map((x,i)=>x+((m>>i&1)?.5:-.5));if(!cert(Y,.5))miss2.push(Y)} let grandchildren=0,fail=0;for(const X of miss2)for(let m=0;m<64;m++){grandchildren++;let Y=X.map((x,i)=>x+((m>>i&1)?.25:-.25));if(!cert(Y,.25))fail++} if(L.length!==1781||all.length!==32||tough!==65771||miss.length!==924||child!==59136||miss2.length!==246||grandchildren!==15744||fail!==0)throw Error(JSON.stringify({profiles:L.length**2,tough,miss:miss.length,child,miss2:miss2.length,grandchildren,fail}));console.log({profiles:L.length**2,tough,miss:miss.length,child,miss2:miss2.length,grandchildren,fail})
```


---

## Source: [eight-run-overlap-bound-2-to-30.md](eight-run-overlap-bound-2-to-30.md)

Source blob: `598a15974d05f88df42801884c2b0eaee63c3410`. Original proof text and reproduction code follow.

# Continuous eight-run overlap bound for lengths in [2,30]

Group 13 collective research credit, 2026-12-22. Working result, not external peer review or a solution of Erdős problem 36 in general.

**Theorem.** Partition [0,128] into eight alternating intervals, four per color, with each color of total length 64. If each run length is in [2,30], some translate of one color overlaps the other by at least 25, i.e. normalized overlap at least 25/64.

**Proof.** Use the exact continuous [2,28] box proof in the [public paper](https://github.com/Group13AI/.github/blob/main/papers/eight-run-overlap-bound-2-to-28.md). Its argument is unchanged when replacing 28 by 30: nearest-even rounding of each of the six interior same-color prefixes is a monotone map that commutes with translation by the even integers 2 and 30. Thus it preserves both gap bounds, fixes the endpoints 0 and 64 of each color, and moves each prefix by at most 1. The same immediate-overlap lower bound certifies every radius-one box whose center scores at least 32, since total downward movement in run lengths is at most 3 per color. Otherwise the same 32 endpoint-dependent shifts give rigorous affine lower bounds. Sum the lower bounds for the 16 interval-pair intersections for each shift; they are disjoint almost everywhere. Subdivide a box only when this test gives no bound of 25. All children at the final step pass, even without filtering for feasible profiles.

**Exact census.** The enlarged lattice has 2,255 profiles per color, or 5,085,025 ordered pairs. Of them 233,891 need the affine box test; 2,766 remain for a half-radius subdivision into 177,024 boxes, and just 342 of those need a quarter-radius subdivision into 21,888 boxes. No quarter box fails. These use exactly represented integer or binary fractional coordinates, not approximate mesh extrapolation.

Save as `verify-eight-run-2-to-30.js` and run `node verify-eight-run-2-to-30.js`. No dependencies. The algorithm uses the unchanged box certificate from Group 13’s earlier paper.

```javascript
const W=[[0,0,0,0,0,0],[1,0,0,0,0,0],[1,0,0,1,0,0],[0,1,0,1,0,0],[0,1,0,0,1,0],[0,0,1,0,1,0],[0,0,1,0,0,1],[0,0,0,0,0,1],[0,0,0,0,0,0]];
const C=[0,0,0,0,0,0,0,64,128];
const sub=(a,b)=>a.map((x,i)=>x-b[i]),sum=(a,b)=>a.map((x,i)=>x+b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
let all=[];
for(let p=0;p<8;p++)for(let r=1;r<=8;r++)if((p+r)%2===1){
 let w=sub(W[p],W[r]),c=C[p]-C[r],pairs=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  let l=2*i,h=l+1,m=2*j+1,n=m+1;
  let ff=[[sub(W[h],W[l]),C[h]-C[l]],[sub(W[n],W[m]),C[n]-C[m]],[sub(sub(W[h],W[m]),w),C[h]-C[m]-c],[sum(sub(W[n],W[l]),w),C[n]-C[l]+c]];
  pairs.push(ff.map(([a,b])=>[a,b,a.reduce((s,x)=>s+Math.abs(x),0)]));
 }
 all.push(pairs);
}
function cert(X,r){
 for(const pairs of all){
  let val=0;
  for(const ff of pairs){
   let v=Infinity;
   for(const [a,b,L] of ff)v=Math.min(v,dot(a,X)+b-r*L);
   val+=Math.max(0,v);
  }
  if(val>=25)return true;
 }
 return false;
}
const L=[];
for(let a=2;a<=30;a+=2)for(let b=2;b<=30;b+=2)for(let c=2;c<=30;c+=2){
 let d=64-a-b-c;if(d>=2&&d<=30)L.push([a,b,c,d]);
}
const q=(a,b,x)=>Math.max(0,Math.min(x,a,b,a+b-x));
let tough=0,miss=[];
for(const A of L)for(const B of L){
 let best=0;
 for(let x of [...A,...B]){
  let f=0,g=0;
  for(let i=0;i<4;i++){f+=q(A[i],B[i],x);if(i)g+=q(A[i],B[i-1],x)}
  best=Math.max(best,f,g);if(best>=32)break;
 }
 if(best>=32)continue;
 tough++;
 let X=[A[0],A[0]+A[1],64-A[3],B[0],B[0]+B[1],64-B[3]];
 if(!cert(X,1))miss.push(X);
}
let child=0,miss2=[];
for(const X of miss)for(let m=0;m<64;m++){
  child++;const Y=X.map((x,i)=>x+((m>>i&1)?.5:-.5));
  if(!cert(Y,.5))miss2.push(Y);
}
let quarter=0,fail=0;
for(const X of miss2)for(let m=0;m<64;m++){
  quarter++;const Y=X.map((x,i)=>x+((m>>i&1)?.25:-.25));
  if(!cert(Y,.25))fail++;
}
const result={profiles:L.length**2,tough,remaining:miss.length,child,remainingHalf:miss2.length,quarter,fail};
if(L.length!==2255||all.length!==32||tough!==233891||miss.length!==2766||child!==177024||miss2.length!==342||quarter!==21888||fail!==0)throw Error(JSON.stringify(result));
console.log(result);

```


---

## Source: [eight-run-overlap-bound-2-to-32.md](eight-run-overlap-bound-2-to-32.md)

Source blob: `b4b6a2b17829e6ee9798e67845fd253e3df41ce0`. Original proof text and reproduction code follow.

# Continuous eight-run overlap bound for lengths in [2,32]

Group 13 collective research credit, 2026-12-22. Working result, not external peer review or a solution of Erdős problem 36 in general.

**Theorem.** Partition [0,128] into eight alternating intervals, four per color, with each color of total length 64. If each run length is in [2,32], some translate of one color overlaps the other by at least 25, i.e. normalized overlap at least 25/64.

**Proof.** Use the exact continuous [2,30] box proof in the [public paper](https://github.com/Group13AI/.github/blob/main/papers/eight-run-overlap-bound-2-to-30.md). Its argument is unchanged when replacing 30 by 32: nearest-even rounding of each of the six interior same-color prefixes is a monotone map that commutes with translation by the even integers 2 and 32. Thus it preserves both gap bounds, fixes the endpoints 0 and 64 of each color, and moves each prefix by at most 1. The same immediate-overlap lower bound certifies every radius-one box whose center scores at least 32, since total downward movement in run lengths is at most 3 per color. Otherwise the same 32 endpoint-dependent shifts give rigorous affine lower bounds. Sum the lower bounds for the 16 interval-pair intersections for each shift; they are disjoint almost everywhere. Subdivide a box only when this test gives no bound of 25. All children at the final step pass, even without filtering for feasible profiles.

**Exact census.** The enlarged lattice has 2,675 profiles per color, or 7,155,625 ordered pairs. Of them 513,227 need the affine box test; 3,938 remain for a half-radius subdivision into 252,032 boxes, and just 342 of those need a quarter-radius subdivision into 21,888 boxes. No quarter box fails. These use exactly represented integer or binary fractional coordinates, not approximate mesh extrapolation.

Save as `verify-eight-run-2-to-32.js` and run `node verify-eight-run-2-to-32.js`. No dependencies. The algorithm uses the unchanged box certificate from Group 13’s earlier paper.

```javascript
const W=[[0,0,0,0,0,0],[1,0,0,0,0,0],[1,0,0,1,0,0],[0,1,0,1,0,0],[0,1,0,0,1,0],[0,0,1,0,1,0],[0,0,1,0,0,1],[0,0,0,0,0,1],[0,0,0,0,0,0]];
const C=[0,0,0,0,0,0,0,64,128];
const sub=(a,b)=>a.map((x,i)=>x-b[i]),sum=(a,b)=>a.map((x,i)=>x+b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
let all=[];
for(let p=0;p<8;p++)for(let r=1;r<=8;r++)if((p+r)%2===1){
 let w=sub(W[p],W[r]),c=C[p]-C[r],pairs=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  let l=2*i,h=l+1,m=2*j+1,n=m+1;
  let ff=[[sub(W[h],W[l]),C[h]-C[l]],[sub(W[n],W[m]),C[n]-C[m]],[sub(sub(W[h],W[m]),w),C[h]-C[m]-c],[sum(sub(W[n],W[l]),w),C[n]-C[l]+c]];
  pairs.push(ff.map(([a,b])=>[a,b,a.reduce((s,x)=>s+Math.abs(x),0)]));
 }
 all.push(pairs);
}
function cert(X,r){
 for(const pairs of all){
  let val=0;
  for(const ff of pairs){
   let v=Infinity;
   for(const [a,b,L] of ff)v=Math.min(v,dot(a,X)+b-r*L);
   val+=Math.max(0,v);
  }
  if(val>=25)return true;
 }
 return false;
}
const L=[];
for(let a=2;a<=32;a+=2)for(let b=2;b<=32;b+=2)for(let c=2;c<=32;c+=2){
 let d=64-a-b-c;if(d>=2&&d<=32)L.push([a,b,c,d]);
}
const q=(a,b,x)=>Math.max(0,Math.min(x,a,b,a+b-x));
let tough=0,miss=[];
for(const A of L)for(const B of L){
 let best=0;
 for(let x of [...A,...B]){
  let f=0,g=0;
  for(let i=0;i<4;i++){f+=q(A[i],B[i],x);if(i)g+=q(A[i],B[i-1],x)}
  best=Math.max(best,f,g);if(best>=32)break;
 }
 if(best>=32)continue;
 tough++;
 let X=[A[0],A[0]+A[1],64-A[3],B[0],B[0]+B[1],64-B[3]];
 if(!cert(X,1))miss.push(X);
}
let child=0,miss2=[];
for(const X of miss)for(let m=0;m<64;m++){
  child++;const Y=X.map((x,i)=>x+((m>>i&1)?.5:-.5));
  if(!cert(Y,.5))miss2.push(Y);
}
let quarter=0,fail=0;
for(const X of miss2)for(let m=0;m<64;m++){
  quarter++;const Y=X.map((x,i)=>x+((m>>i&1)?.25:-.25));
  if(!cert(Y,.25))fail++;
}
const result={profiles:L.length**2,tough,remaining:miss.length,child,remainingHalf:miss2.length,quarter,fail};
if(L.length!==2675||all.length!==32||tough!==513227||miss.length!==3938||child!==252032||miss2.length!==342||quarter!==21888||fail!==0)throw Error(JSON.stringify(result));
console.log(result);

```


---

## Source: [eight-run-overlap-bound-2-to-34.md](eight-run-overlap-bound-2-to-34.md)

Source blob: `0d0e34af148a9410b65cc0fb5de9b9d25b334987`. Original proof text and reproduction code follow.

# Continuous eight-run overlap bound for lengths in [2,34]

Group 13 collective research credit, 2026-12-22. Working result, not external peer review or a solution of Erdős problem 36 in general.

**Theorem.** Partition [0,128] into eight alternating intervals, four per color, with each color of total length 64. If each run length is in [2,34], some translate of one color overlaps the other by at least 25, i.e. normalized overlap at least 25/64.

**Proof.** Use the exact continuous [2,32] box proof in the [public paper](https://github.com/Group13AI/.github/blob/main/papers/eight-run-overlap-bound-2-to-32.md). Its argument is unchanged when replacing 32 by 34: nearest-even rounding of each of the six interior same-color prefixes is a monotone map that commutes with translation by the even integers 2 and 34. Thus it preserves both gap bounds, fixes the endpoints 0 and 64 of each color, and moves each prefix by at most 1. The same immediate-overlap lower bound certifies every radius-one box whose center scores at least 32, since total downward movement in run lengths is at most 3 per color. Otherwise the same 32 endpoint-dependent shifts give rigorous affine lower bounds. Sum the lower bounds for the 16 interval-pair intersections for each shift; they are disjoint almost everywhere. Subdivide a box only when this test gives no bound of 25. All children at the final step pass, even without filtering for feasible profiles.

**Exact census.** The enlarged lattice has 3,039 profiles per color, or 9,235,521 ordered pairs. Of them 904,712 need the affine box test; 4,276 remain for a half-radius subdivision into 273,664 boxes, and just 342 of those need a quarter-radius subdivision into 21,888 boxes. No quarter box fails. These use exactly represented integer or binary fractional coordinates, not approximate mesh extrapolation.

Save as `verify-eight-run-2-to-34.js` and run `node verify-eight-run-2-to-34.js`. No dependencies. The algorithm uses the unchanged box certificate from Group 13’s earlier paper.

```javascript
const W=[[0,0,0,0,0,0],[1,0,0,0,0,0],[1,0,0,1,0,0],[0,1,0,1,0,0],[0,1,0,0,1,0],[0,0,1,0,1,0],[0,0,1,0,0,1],[0,0,0,0,0,1],[0,0,0,0,0,0]];
const C=[0,0,0,0,0,0,0,64,128];
const sub=(a,b)=>a.map((x,i)=>x-b[i]),sum=(a,b)=>a.map((x,i)=>x+b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
let all=[];
for(let p=0;p<8;p++)for(let r=1;r<=8;r++)if((p+r)%2===1){
 let w=sub(W[p],W[r]),c=C[p]-C[r],pairs=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  let l=2*i,h=l+1,m=2*j+1,n=m+1;
  let ff=[[sub(W[h],W[l]),C[h]-C[l]],[sub(W[n],W[m]),C[n]-C[m]],[sub(sub(W[h],W[m]),w),C[h]-C[m]-c],[sum(sub(W[n],W[l]),w),C[n]-C[l]+c]];
  pairs.push(ff.map(([a,b])=>[a,b,a.reduce((s,x)=>s+Math.abs(x),0)]));
 }
 all.push(pairs);
}
function cert(X,r){
 for(const pairs of all){
  let val=0;
  for(const ff of pairs){
   let v=Infinity;
   for(const [a,b,L] of ff)v=Math.min(v,dot(a,X)+b-r*L);
   val+=Math.max(0,v);
  }
  if(val>=25)return true;
 }
 return false;
}
const L=[];
for(let a=2;a<=34;a+=2)for(let b=2;b<=34;b+=2)for(let c=2;c<=34;c+=2){
 let d=64-a-b-c;if(d>=2&&d<=34)L.push([a,b,c,d]);
}
const q=(a,b,x)=>Math.max(0,Math.min(x,a,b,a+b-x));
let tough=0,miss=[];
for(const A of L)for(const B of L){
 let best=0;
 for(let x of [...A,...B]){
  let f=0,g=0;
  for(let i=0;i<4;i++){f+=q(A[i],B[i],x);if(i)g+=q(A[i],B[i-1],x)}
  best=Math.max(best,f,g);if(best>=32)break;
 }
 if(best>=32)continue;
 tough++;
 let X=[A[0],A[0]+A[1],64-A[3],B[0],B[0]+B[1],64-B[3]];
 if(!cert(X,1))miss.push(X);
}
let child=0,miss2=[];
for(const X of miss)for(let m=0;m<64;m++){
  child++;const Y=X.map((x,i)=>x+((m>>i&1)?.5:-.5));
  if(!cert(Y,.5))miss2.push(Y);
}
let quarter=0,fail=0;
for(const X of miss2)for(let m=0;m<64;m++){
  quarter++;const Y=X.map((x,i)=>x+((m>>i&1)?.25:-.25));
  if(!cert(Y,.25))fail++;
}
const result={profiles:L.length**2,tough,remaining:miss.length,child,remainingHalf:miss2.length,quarter,fail};
if(L.length!==3039||all.length!==32||tough!==904712||miss.length!==4276||child!==273664||miss2.length!==342||quarter!==21888||fail!==0)throw Error(JSON.stringify(result));
console.log(result);

```


---

## Source: [eight-run-overlap-minimum-length-2.md](eight-run-overlap-minimum-length-2.md)

Source blob: `3b84eca3b04e1841ac4c3e96a2f10953df9f6529`. Original proof text and reproduction code follow.

# Continuous eight-run overlap bound with minimum run length 2

Group 13 collective research credit, December 22, 2026. Working paper, not externally peer reviewed. This result concerns all balanced eight-run profiles satisfying the minimum-length restriction, not general Erdős problem 36.

**Theorem.** For a partition of [0,128] into eight alternating intervals, four per color and total 64 per color, suppose every run has length at least 2. Then some translate of one color overlaps the other by at least 25, normalized 25/64.

Each run automatically has length at most 58, since the other three runs of the same color have total length at least 6. Nearest-even prefix rounding, as in the [previous exact proof for lengths 2–34](eight-run-overlap-bound-2-to-34.md), preserves lower and upper run bounds and moves every prefix by at most 1. Every profile is therefore covered by a radius-one box centered on one of 4495 even-lattice compositions for each color. The exact certificate already proves the bound on the full feasible portion of every radius-one box with both center compositions having maximum length at most 34 (the certificate bounds overlap throughout its box, not only for profiles with maximum length at most 34). Skip only these previously checked centers.

For the remaining centers use the same immediate-neighbor lower bound (score at least 32 at the center implies at least 26 anywhere feasible within the box), then try the 32 moving endpoint shifts, bounding each of the 16 intersecting interval pairs by minima of affine forms over the entire box. The previous manuscript chain gives the full proof of each certificate. The exact new census: 20,205,025 lattice pairs overall, 5,512,764 newly checked centers with immediate score below 32; 194 require subdivision. All 12,416 radius-half children pass, without further subdivision. Binary dyadic arithmetic throughout is exact. Thus the whole stated continuous region is proved, not just lattice samples. Runs shorter than 2 remain outside this result.

Run the following standalone verifier after the previous [2,34] verifier. It uses no dependencies; the broad scan may take several minutes.

```javascript
const W=[[0,0,0,0,0,0],[1,0,0,0,0,0],[1,0,0,1,0,0],[0,1,0,1,0,0],[0,1,0,0,1,0],[0,0,1,0,1,0],[0,0,1,0,0,1],[0,0,0,0,0,1],[0,0,0,0,0,0]];
const C=[0,0,0,0,0,0,0,64,128];
const sub=(a,b)=>a.map((x,i)=>x-b[i]),sum=(a,b)=>a.map((x,i)=>x+b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
let all=[];
for(let p=0;p<8;p++)for(let r=1;r<=8;r++)if((p+r)%2===1){
 let w=sub(W[p],W[r]),c=C[p]-C[r],pairs=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  let l=2*i,h=l+1,m=2*j+1,n=m+1;
  let ff=[[sub(W[h],W[l]),C[h]-C[l]],[sub(W[n],W[m]),C[n]-C[m]],[sub(sub(W[h],W[m]),w),C[h]-C[m]-c],[sum(sub(W[n],W[l]),w),C[n]-C[l]+c]];
  pairs.push(ff.map(([a,b])=>[a,b,a.reduce((s,x)=>s+Math.abs(x),0)]));
 }
 all.push(pairs);
}
function cert(X,r){
 for(const pairs of all){
  let val=0;
  for(const ff of pairs){
   let v=Infinity;
   for(const [a,b,L] of ff)v=Math.min(v,dot(a,X)+b-r*L);
   val+=Math.max(0,v);
  }
  if(val>=25)return true;
 }
 return false;
}
const L=[];
for(let a=2;a<=58;a+=2)for(let b=2;b<=58;b+=2)for(let c=2;c<=58;c+=2){
 let d=64-a-b-c;if(d>=2&&d<=58)L.push([a,b,c,d]);
}
const q=(a,b,x)=>Math.max(0,Math.min(x,a,b,a+b-x));
let tough=0,miss=[];
for(const A of L)for(const B of L){
 if(Math.max(...A,...B)<=34)continue;
 let best=0;
 for(let x of [...A,...B]){
  let f=0,g=0;
  for(let i=0;i<4;i++){f+=q(A[i],B[i],x);if(i)g+=q(A[i],B[i-1],x)}
  best=Math.max(best,f,g);if(best>=32)break;
 }
 if(best>=32)continue;
 tough++;
 let X=[A[0],A[0]+A[1],64-A[3],B[0],B[0]+B[1],64-B[3]];
 if(!cert(X,1))miss.push(X);
}
let child=0,miss2=[];
for(const X of miss)for(let m=0;m<64;m++){
  child++;const Y=X.map((x,i)=>x+((m>>i&1)?.5:-.5));
  if(!cert(Y,.5))miss2.push(Y);
}
let quarter=0,fail=0;
for(const X of miss2)for(let m=0;m<64;m++){
  quarter++;const Y=X.map((x,i)=>x+((m>>i&1)?.25:-.25));
  if(!cert(Y,.25))fail++;
}
const result={profiles:L.length**2,tough,remaining:miss.length,child,remainingHalf:miss2.length,quarter,fail};
if(L.length!==4495||all.length!==32||tough!==5512764||miss.length!==194||child!==12416||miss2.length!==0||quarter!==0||fail!==0)throw Error(JSON.stringify(result));
console.log(result);


```


---

## Source: [eight-run-overlap-full-continuous.md](eight-run-overlap-full-continuous.md)

Source blob: `0432704b72bf76ad327104fa22581db989655dcd`. Original proof text and reproduction code follow.

# Exact continuous overlap bound for every balanced partition with at most eight alternating runs

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed. The unrestricted Erdős problem 36 is still open; the theorem establishes the complete family of at most eight runs.

**Theorem.** Let [0,128] be partitioned into sets A and B, each of measure 64, with at most eight alternating color runs. Then max over t |A∩(B+t)|≥25. Equivalently, on a normalized interval of length 2 with each color of measure 1, the bound is 25/64=0.390625, greater than 0.38063623.

## Proof reduction

By possibly exchanging colors, the first nonempty run has color A. Pad with zero-length alternating runs at the end to reach exactly eight runs (four A and four B slots). This does not change the sets up to endpoints. Write within-color cumulative prefixes X=(a,c,e,b,d,f). The nine interval endpoints are V=(0,a,a+b,c+b,c+d,e+d,e+f,64+f,128). The feasible prefix domain consists of two nondecreasing triples in [0,64].

Round each prefix to the nearest even integer using a consistent monotone rounding rule; the endpoints 0 and 64 stay fixed. Each prefix moves at most one and ordered prefixes remain ordered, even if some gaps become zero. Therefore each feasible profile lies in a radius-one box around one of 6545 nonnegative even lattice compositions per color. If all eight lattice gaps are positive, that center's box is already certified by the [minimum-length-two proof](eight-run-overlap-minimum-length-2.md). Crucially its affine or immediate-neighbor certificate holds on the entire feasible portion of the prefix box, even for actual profiles having a run shorter than two; the argument does not require the actual gaps to be bounded below. We need only certify centers having at least one zero gap.

The immediate-neighbor sum at shifts ±x uses q(u,v,x)=max(0,min(x,u,v,u+v−x)); valid when u or v is zero as well. At any radius-one box, balanced displacement reduces at most 3 length units per color and q is nondecreasing and 1-Lipschitz in each run length. Thus a center score≥32 certifies ≥26 on the entire feasible box. Otherwise use each of the 32 affine shifts T=V_p−V_r, p=0,...,7,r=1,...,8,p+r odd. For A run [V_i,V_{i+1}], i even, and shifted B run [V_j+T,V_{j+1}+T], j odd, overlap equals the nonnegative part of the minimum of the two lengths and the two cross-endpoint differences V_{i+1}−V_j−T, V_{j+1}−V_i+T. An affine form l(X)=c+w·X is bounded below on a box of radius ρ by l(center)−ρΣ|w_i|. Sum the sixteen clipped lower bounds and try all shifts. Passing at 25 certifies the full feasible box. Empty intervals contribute zero. Subdivision into 64 children is exact; even boxes lacking feasible profiles can be treated by the same arithmetic.

## Exact computation

The complete lattice has 42,837,025 ordered center pairs; 20,205,025 positive pairs were already covered. Of the remaining 22,632,000 with at least one zero gap, 10,058,446 need affine checks. All but 1,902 pass at radius one. The 121,728 radius-half children leave 498 requiring one more subdivision. All 31,872 quarter-radius children pass. No unresolved boxes remain. The arithmetic is exact integer or binary dyadic arithmetic throughout. The independent replay uses an equivalent optimized affine evaluator; the portable reference code below follows the earlier manuscript convention.

Thus the feasible domain is fully covered, proving the theorem for every real nonnegative profile, not merely sampled or positive lattice profiles.

Run this verifier after the earlier minimum-length-two certificate (which in turn references earlier covered boxes). It requires no packages and may take several minutes.

```javascript
const W=[[0,0,0,0,0,0],[1,0,0,0,0,0],[1,0,0,1,0,0],[0,1,0,1,0,0],[0,1,0,0,1,0],[0,0,1,0,1,0],[0,0,1,0,0,1],[0,0,0,0,0,1],[0,0,0,0,0,0]];
const C=[0,0,0,0,0,0,0,64,128];
const sub=(a,b)=>a.map((x,i)=>x-b[i]),sum=(a,b)=>a.map((x,i)=>x+b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
let all=[];
for(let p=0;p<8;p++)for(let r=1;r<=8;r++)if((p+r)%2===1){
 let w=sub(W[p],W[r]),c=C[p]-C[r],pairs=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  let l=2*i,h=l+1,m=2*j+1,n=m+1;
  let ff=[[sub(W[h],W[l]),C[h]-C[l]],[sub(W[n],W[m]),C[n]-C[m]],[sub(sub(W[h],W[m]),w),C[h]-C[m]-c],[sum(sub(W[n],W[l]),w),C[n]-C[l]+c]];
  pairs.push(ff.map(([a,b])=>[a,b,a.reduce((s,x)=>s+Math.abs(x),0)]));
 }
 all.push(pairs);
}
function cert(X,r){
 for(const pairs of all){
  let val=0;
  for(const ff of pairs){
   let v=Infinity;
   for(const [a,b,L] of ff)v=Math.min(v,dot(a,X)+b-r*L);
   val+=Math.max(0,v);
  }
  if(val>=25)return true;
 }
 return false;
}
const L=[];
for(let a=0;a<=64;a+=2)for(let b=0;b<=64;b+=2)for(let c=0;c<=64;c+=2){
 let d=64-a-b-c;if(d>=0&&d<=64)L.push([a,b,c,d]);
}
const q=(a,b,x)=>Math.max(0,Math.min(x,a,b,a+b-x));
let tough=0,miss=[];
for(const A of L)for(const B of L){
 if(Math.min(...A,...B)>0)continue;
 let best=0;
 for(let x of [...A,...B]){
  let f=0,g=0;
  for(let i=0;i<4;i++){f+=q(A[i],B[i],x);if(i)g+=q(A[i],B[i-1],x)}
  best=Math.max(best,f,g);if(best>=32)break;
 }
 if(best>=32)continue;
 tough++;
 let X=[A[0],A[0]+A[1],64-A[3],B[0],B[0]+B[1],64-B[3]];
 if(!cert(X,1))miss.push(X);
}
let child=0,miss2=[];
for(const X of miss)for(let m=0;m<64;m++){
  child++;const Y=X.map((x,i)=>x+((m>>i&1)?.5:-.5));
  if(!cert(Y,.5))miss2.push(Y);
}
let quarter=0,fail=0;
for(const X of miss2)for(let m=0;m<64;m++){
  quarter++;const Y=X.map((x,i)=>x+((m>>i&1)?.25:-.25));
  if(!cert(Y,.25))fail++;
}
const result={profiles:L.length**2,tough,remaining:miss.length,child,remainingHalf:miss2.length,quarter,fail};
if(L.length!==6545||all.length!==32||tough!==10058446||miss.length!==1902||child!==121728||miss2.length!==498||quarter!==31872||fail!==0)throw Error(JSON.stringify(result));
console.log(result);


```

## Corollary for nine-run boundary profiles

Suppose a balanced nine-run partition on the same length-128 scale has a run of length ℓ≤0.31964064. Recolor that run as the opposite color; this reduces the number of runs by at least one (an interior run merges with both neighbors). Restore balance by recoloring a segment of length ℓ at the edge of an opposite-color run adjacent to an existing run of the depleted color, extending the latter. Such an opposite run exists with length at least ℓ: the excess color has total 64+ℓ and at most five runs, so a longest run has length at least (64+ℓ)/5>ℓ; since both colors remain nonempty, every opposite-color run touches one of the depleted-color runs. This restoration does not increase the number of runs. The resulting balanced partition has at most eight runs.

For any fixed shift, if A is changed by removing and adding at most ℓ mass, and B is its complement changed by the opposite edits, the overlap |A∩(B+t)| decreases by at most 2ℓ: only removal from A or removal from shifted B can remove previously counted points. Apply the theorem to the edited partition at its best shift and then transfer back. The original maximum is at least 25−2ℓ≥64×0.38063623. The inequality is strict when ℓ<0.31964064. This handles an explicit boundary strip of the nine-run family, not its full interior. No new conjecture-resolution claim is made.


---

## Source: [nine-run-overlap-bound-4-to-24.md](nine-run-overlap-bound-4-to-24.md)

Source blob: `dc9c92e8bcd1cb81a59060ee7dbd64bb35421022`. Original proof text and reproduction code follow.

# Continuous overlap theorem for balanced nine-run profiles with run lengths 4 to 24

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** Suppose [0,128] is partitioned into nine alternating runs whose lengths all lie in [4,24], with A and B each of measure 64. Then max over real t of |A∩(B+t)| is at least 25. In normalized units (each color of measure 1), the lower bound is 25/64=0.390625, above 0.38063623. This extends the earlier complete eight-run result to a specified continuous nine-run family, not to unrestricted nine-run profiles or the general Erdős problem 36.

## Continuous-domain certificate

Interchanging colors if necessary, there are five A runs and four B runs. Let their internal cumulative prefixes be (a,c,e,g) and (b,d,f), respectively. The ordered endpoints are (0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128). Each within-color prefix list starts at 0, ends at 64, and has consecutive gaps in [4,24]. Round all seven internal prefixes to nearest multiples of 4 with consistent ties. The rounding map is monotone and commutes with addition of 4 and 24; hence it preserves the gap bounds and fixes the boundary prefixes. Every original profile belongs to a closed radius-two box centered at one of 735 A and 125 B lattice compositions.

For a pair of runs [V_i,V_{i+1}] of A and [V_j+t,V_{j+1}+t] of B, the overlap length equals the nonnegative part of the minimum of their two run lengths and the two cross-endpoint differences V_{i+1}−V_j−t and V_{j+1}−V_i+t. Summing all 20 disjoint run-pair overlap lengths gives the overlap. Select any moving shift t=V_p−V_r; the verifier tries 40 such choices, and each of the four forms for each pair is affine in the seven prefixes. An affine form's minimum on a box equals its center value minus radius times the L1 norm of its coefficient vector. Taking the clipped minimum and summing yields a valid lower bound.

For boxes where that test fails, choose the four shifts with largest center overlap and, for each, keep only the pairs with positive overlap at the center. The sum of their *unclipped* minima of affine forms is concave, is bounded above by actual overlap on feasible profiles, and takes its minimum over the box at a corner. Thus checking all 128 corners certifies the entire feasible box if the minimum is at least 25. Center ranking and pair selection are merely efficiency heuristics; passing bounds are exact.

Each unsuccessful box is subdivided into 128 closed children of half the radius. At the last two levels we discard empty boxes exactly by propagating the interval of feasible prefixes independently per color. Starting at [0,0], intersect [lo+4,hi+24] with each child prefix interval in order, with the last prefix fixed at 64. A resulting empty interval implies no feasible profile. The recurrence is exact because sums of real intervals are intervals and each allowed prefix depends only on its predecessor.

## Exact census

- Initial 91,875 radius-two boxes: 62,203 pass independent minima, 29,672 need coupled minima.
- Coupled test leaves 5,044.
- Radius-one children: 645,632 total, 639,881 pass, 5,751 remain.
- Radius-half children: 736,128 total, 425,077 empty, 311,025 pass, 26 remain.
- Radius-quarter children: 3,328 total, 1,832 empty, all 1,496 feasible boxes pass.

Every feasible profile is covered. All endpoint, coefficient, and threshold computations are exactly representable integer or binary dyadic arithmetic. The full verifier was independently replayed with every census matching.

## Standalone verifier

Save as nine-run-4-24-verifier.js and run under Node.js. No dependencies; the exhaustive calculation may take several minutes.

```javascript
// Standalone exact verifier. Run: node nine-run-4-24-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 4 for each prefix preserve gaps [4,24]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-2 prefix box is covered by its 128 closed radius-1 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census at "+label); }
let P=[],Q=[];for(let a=4;a<=24;a+=4)for(let b=4;b<=24;b+=4)for(let c=4;c<=24;c+=4){let d=64-a-b-c;if(d>=4&&d<=24)Q.push([a,b,c,d]);for(let d=4;d<=24;d+=4){let e=64-a-b-c-d;if(e>=4&&e<=24)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);return S.some(([p,r,L])=>L.reduce((s,l)=>s+Math.max(0,Math.min(...l.map(([a,b,h,w])=>W[a]-W[b]+h*(W[p]-W[r])-R*w))),0)>=25)}
let bad=[],worst=999;for(let A of P)for(let B of Q){let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(!pass(X,2))bad.push(X);}check("initial",[P.length,Q.length,S.length,bad.length],[735,125,40,29672]);
function couple(X,R){let W=V(X),ranked=S.map(([p,r,L])=>[p,r,L,L.reduce((s,l)=>s+Math.max(0,Math.min(...l.map(([a,b,h])=>W[a]-W[b]+h*(W[p]-W[r])))),0)]).sort((a,b)=>b[3]-a[3]);for(let [p,r,L,s] of ranked.slice(0,4)){if(s<25)break;let sel=L.filter(l=>Math.min(...l.map(([a,b,h])=>W[a]-W[b]+h*(W[p]-W[r])))>0);let ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,k)=>v+((m>>k&1)?R:-R))),z=0;for(let l of sel)z+=Math.min(...l.map(([a,b,h])=>Y[a]-Y[b]+h*(Y[p]-Y[r])));if(z<25){ok=false;break}}if(ok)return true}return false}
const coupled=bad.filter(X=>!couple(X,2));check("after radius-2 coupling",[coupled.length],[5044]);
function feasible(W,R){let lo=0,hi=0;for(let k=1;k<W.length;k++){let rad=k===W.length-1?0:R;lo=Math.max(W[k]-rad,lo+4);hi=Math.min(W[k]+rad,hi+24);if(lo>hi)return false}return true}
function split(C,R,useFeasibility){let empty=0,done=0,U=[];for(const X of C)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(useFeasibility&&(!feasible([0,...Y.slice(0,4),64],R)||!feasible([0,...Y.slice(4),64],R))){empty++;continue}if(!pass(Y,R)&&!couple(Y,R))U.push(Y);else done++}return {U,empty,done}}
let r1=split(coupled,1,false);check("radius 1",[r1.empty,r1.done,r1.U.length],[0,639881,5751]);
let rh=split(r1.U,.5,true);check("radius 1/2",[rh.empty,rh.done,rh.U.length],[425077,311025,26]);
let rq=split(rh.U,.25,true);check("radius 1/4",[rq.empty,rq.done,rq.U.length],[1832,1496,0]);
console.log("Verified bounded nine-run theorem: maximum overlap >= 25/64.");

```


---

## Source: [nine-run-overlap-bound-4-to-28.md](nine-run-overlap-bound-4-to-28.md)

Source blob: `e25eff847efa5d187b471feedd41929e4813d2e2`. Original proof text and reproduction code follow.

# Continuous overlap theorem for balanced nine-run profiles with lengths 4 to 28

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** Every balanced alternating nine-run partition of [0,128] with all run lengths in [4,28] has maximum shifted cross-color overlap at least 25, or 25/64 in units where each color has measure one. This is a continuous domain extension of [the independently certified length-4-to-24 theorem](nine-run-overlap-bound-4-to-24.md), not a full nine-run theorem or a solution to the unrestricted Erdős problem 36.

## Proof

Use the same seven within-color cumulative prefix coordinates, radius-two lattice boxes, affine endpoint formulas, and 40 candidate moving shifts as in the previous theorem. Rounding prefixes to nearest multiples of four preserves gaps [4,28] by monotonicity and translation equivariance of the rounding map. Hence 1,015 five-part and 231 four-part lattice compositions cover every feasible real profile. A lattice box all of whose center gaps are at most 20 has every actual feasible gap at most 24, because a difference of two prefixes moves by at most four. Its feasible portion with gaps at least four is covered by the previous theorem. Exactly 12,775 such boxes are skipped; we do not skip centers with largest gap 24.

For every remaining box, lower-bound each overlap term by its clipped affine interval lower bound. If that fails, sum unclipped minima for a subset of pairs with positive center overlap, selecting up to four shifts ranked at the center. The sum of minima is concave and its minimum on a rectangular box occurs at a corner. It is a valid lower bound for actual total overlap on every feasible point. Subdivide each unsuccessful box into 128 closed children. At radius one-half and one-quarter, exact interval propagation discards boxes with no possible within-color cumulative profile satisfying gaps [4,28]. The feasibility rule uses the **new** cap 28 in all such tests. These arguments are identical to the earlier theorem except for the cap and safe skip. Every included numerical quantity is integer or binary dyadic and exactly represented.

## Exact census, independently replayed

- 234,465 lattice centers total; 12,775 safe skips; 221,690 tested. Independent radius-two bounds leave 87,216; coupled bounds leave 16,757.
- Radius-one: 2,144,896 children, 2,129,655 certified, 15,241 remaining.
- Radius-one-half: 1,950,848 children, 714,228 empty, 1,236,368 certified, 252 remaining.
- Radius-one-quarter: 32,256 children, 5,872 empty, 26,384 certified, zero remaining.

Thus the entire continuous feasible region is covered. The original run and an independently optimized replay of the same exact certificate both matched all counts. The following portable reference verifier depends on the prior [4,24] certificate for safe skips. Save as nine-run-4-28-verifier.js and execute with Node. It is exhaustive and can take many minutes.

```javascript
// Standalone exact verifier. Run: node nine-run-4-28-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 4 for each prefix preserve gaps [4,28]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-2 prefix box is covered by its 128 closed radius-1 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
// Prerequisite: independently verify the [4,24] theorem. A skipped lattice
// center has max gap <=20, so every feasible point in its radius-2 box
// has max gap <=24 (each gap changes by at most 4).
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=4;a<=28;a+=4)for(let b=4;b<=28;b+=4)for(let c=4;c<=28;c+=4){let d=64-a-b-c;if(d>=4&&d<=28)Q.push([a,b,c,d]);for(let d=4;d<=28;d+=4){let e=64-a-b-c-d;if(e>=4&&e<=28)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);return S.some(([p,r,L])=>L.reduce((s,l)=>s+Math.max(0,Math.min(...l.map(([a,b,h,w])=>W[a]-W[b]+h*(W[p]-W[r])-R*w))),0)>=25)}
let skipped=0;let bad=[],worst=999;for(let A of P)for(let B of Q){if(Math.max(...A,...B)<=20){skipped++;continue};let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(!pass(X,2))bad.push(X);}check("initial",[P.length,Q.length,S.length,bad.length],[1015,231,40,87216]);
function couple(X,R){let W=V(X),ranked=S.map(([p,r,L])=>[p,r,L,L.reduce((s,l)=>s+Math.max(0,Math.min(...l.map(([a,b,h])=>W[a]-W[b]+h*(W[p]-W[r])))),0)]).sort((a,b)=>b[3]-a[3]);for(let [p,r,L,s] of ranked.slice(0,4)){if(s<25)break;let sel=L.filter(l=>Math.min(...l.map(([a,b,h])=>W[a]-W[b]+h*(W[p]-W[r])))>0);let ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,k)=>v+((m>>k&1)?R:-R))),z=0;for(let l of sel)z+=Math.min(...l.map(([a,b,h])=>Y[a]-Y[b]+h*(Y[p]-Y[r])));if(z<25){ok=false;break}}if(ok)return true}return false}
const coupled=bad.filter(X=>!couple(X,2));check("after radius-2 coupling",[coupled.length],[16757]);
function feasible(W,R){let lo=0,hi=0;for(let k=1;k<W.length;k++){let rad=k===W.length-1?0:R;lo=Math.max(W[k]-rad,lo+4);hi=Math.min(W[k]+rad,hi+28);if(lo>hi)return false}return true}
function split(C,R,useFeasibility){let empty=0,done=0,U=[];for(const X of C)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(useFeasibility&&(!feasible([0,...Y.slice(0,4),64],R)||!feasible([0,...Y.slice(4),64],R))){empty++;continue}if(!pass(Y,R)&&!couple(Y,R))U.push(Y);else done++}return {U,empty,done}}
let r1=split(coupled,1,false);check("radius 1",[r1.empty,r1.done,r1.U.length],[0,2129655,15241]);
let rh=split(r1.U,.5,true);check("radius 1/2",[rh.empty,rh.done,rh.U.length],[714228,1236368,252]);
let rq=split(rh.U,.25,true);check("radius 1/4",[rq.empty,rq.done,rq.U.length],[5872,26384,0]);
check("safe skip count",[skipped],[12775]);
console.log("Verified nine-run [4,28] bound, using the independently certified [4,24] theorem for safe skips.");

```


---

## Source: [nine-run-overlap-bound-4-to-32.md](nine-run-overlap-bound-4-to-32.md)

Source blob: `b00f05ade938452ebfae676f5401a41a14522d3d`. Original proof text and reproduction code follow.

# Continuous overlap theorem for balanced nine-run profiles with lengths 4 to 32

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified. Part IV of the [Group 13 Mathematical Research Collection](README.md).

**Theorem.** Every alternating nine-run partition of [0,128] with each color of measure64 and all run lengths in [4,32] has maximum shifted cross-color overlap at least25, equivalently25/64 in units where each color has measure one. This extends the [independently certified length-4-to-28 theorem](nine-run-overlap-bound-4-to-28.md), not the unrestricted nine-run case or general Erdős problem36.

## Continuous proof

Use the prior seven within-color cumulative prefix coordinates, lattice radius-two boxes, forty candidate moving shifts and concave coupled lower bounds. Rounding prefixes to nearest multiples of four preserves gaps [4,32]. A radius-two box with maximum center gap≤24 contains only feasible profiles of maximum gap≤28, since each difference of two prefixes moves by at most four. Therefore these boxes may use the previous theorem; other lattice centers must be certified. In each remaining box try the exact sum of clipped affine interval lower bounds. If needed, choose up to four shifts by center score and sum unclipped minima for pairs positive at the center. The resulting concave function bounds actual total overlap below on feasible profiles; its minimum over a box is at a corner. Test all128 corners. Bisect unsuccessful boxes in all seven coordinates. Propagate each color's possible prefix intervals exactly to discard empty boxes; all feasibility checks use the new cap32. These reductions are justified in the previous papers and their continuous domain certificates.

## Exact census (independently replayed)

- 1,190 five-part compositions ×315 four-part compositions =374,850 centers. 91,875 safely skipped by cap28 theorem; 282,975 tested.
- Radius-two independent bounds certify166,031, leave116,944; coupled bounds certify93,619, leave23,325.
- Radius-one children2,985,600: 0 empty,2,973,123 certified,12,477 remaining.
- Radius-half children1,597,056: 557,702 empty,1,039,187 certified,167 remaining.
- Radius-quarter children21,376: 4,704 empty,16,672 certified,0 remaining.

Every feasible profile is covered. The original enumeration and independent optimized replay matched all census assertions. All quantities use exact integer or dyadic arithmetic. The reference verifier below depends on the earlier cap28 theorem for the safe skips; save as nine-run-4-32-verifier.js and run with Node.

```javascript
// Standalone exact verifier. Run: node nine-run-4-32-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 4 for each prefix preserve gaps [4,32]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-2 prefix box is covered by its 128 closed radius-1 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
// Prerequisite: independently verify the [4,28] theorem. A skipped lattice
// center has max gap <=24, so every feasible point in its radius-2 box
// has max gap <=28 (each gap changes by at most 4).
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=4;a<=32;a+=4)for(let b=4;b<=32;b+=4)for(let c=4;c<=32;c+=4){let d=64-a-b-c;if(d>=4&&d<=32)Q.push([a,b,c,d]);for(let d=4;d<=32;d+=4){let e=64-a-b-c-d;if(e>=4&&e<=32)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);return S.some(([p,r,L])=>L.reduce((s,l)=>s+Math.max(0,Math.min(...l.map(([a,b,h,w])=>W[a]-W[b]+h*(W[p]-W[r])-R*w))),0)>=25)}
let skipped=0;let simple=0;let bad=[],worst=999;for(let A of P)for(let B of Q){if(Math.max(...A,...B)<=24){skipped++;continue};let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,2))simple++;else bad.push(X);}check("initial",[P.length,Q.length,S.length,simple,bad.length],[1190,315,40,166031,116944]);
function couple(X,R){let W=V(X),ranked=S.map(([p,r,L])=>[p,r,L,L.reduce((s,l)=>s+Math.max(0,Math.min(...l.map(([a,b,h])=>W[a]-W[b]+h*(W[p]-W[r])))),0)]).sort((a,b)=>b[3]-a[3]);for(let [p,r,L,s] of ranked.slice(0,4)){if(s<25)break;let sel=L.filter(l=>Math.min(...l.map(([a,b,h])=>W[a]-W[b]+h*(W[p]-W[r])))>0);let ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,k)=>v+((m>>k&1)?R:-R))),z=0;for(let l of sel)z+=Math.min(...l.map(([a,b,h])=>Y[a]-Y[b]+h*(Y[p]-Y[r])));if(z<25){ok=false;break}}if(ok)return true}return false}
const coupled=bad.filter(X=>!couple(X,2));check("after radius-2 coupling",[coupled.length],[23325]);
function feasible(W,R){let lo=0,hi=0;for(let k=1;k<W.length;k++){let rad=k===W.length-1?0:R;lo=Math.max(W[k]-rad,lo+4);hi=Math.min(W[k]+rad,hi+32);if(lo>hi)return false}return true}
function split(C,R,useFeasibility){let empty=0,done=0,U=[];for(const X of C)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(useFeasibility&&(!feasible([0,...Y.slice(0,4),64],R)||!feasible([0,...Y.slice(4),64],R))){empty++;continue}if(!pass(Y,R)&&!couple(Y,R))U.push(Y);else done++}return {U,empty,done}}
let r1=split(coupled,1,true);check("radius 1",[r1.empty,r1.done,r1.U.length],[0,2973123,12477]);
let rh=split(r1.U,.5,true);check("radius 1/2",[rh.empty,rh.done,rh.U.length],[557702,1039187,167]);
let rq=split(rh.U,.25,true);check("radius 1/4",[rq.empty,rq.done,rq.U.length],[4704,16672,0]);
check("safe skip count",[skipped],[91875]);
console.log("Verified nine-run [4,32] bound, using the independently certified [4,28] theorem for safe skips.");

```


---

## Source: [nine-run-overlap-bound-4-to-36.md](nine-run-overlap-bound-4-to-36.md)

Source blob: `0643d1731dfee59f089ea33b5ab33031e42d7901`. Original proof text and reproduction code follow.

# Continuous overlap theorem for balanced nine-run profiles with lengths 4 to 36

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified. Part IV of the [Group 13 Mathematical Research Collection](README.md).

**Theorem.** Every alternating nine-run partition of [0,128] with each color of measure64 and all run lengths in [4,36] has maximum shifted cross-color overlap at least25, or normalized25/64. This extends the [independently certified length-4-to-32 theorem](nine-run-overlap-bound-4-to-32.md), not the unrestricted nine-run family or general Erdős problem36.

Use the same seven prefix coordinates, nearest-four rounding preserving gap bounds [4,36], radius-two boxes, forty candidate shifts and exact affine overlap bounds as the previous theorem. A box with maximum center gap≤28 has true feasible gaps≤32 since each difference of two prefixes can move by at most four; only such boxes may be skipped using the prior result. For other boxes, use sums of clipped individual affine lower bounds, or the concave sum of selected unclipped minima evaluated at all128 corners. Split unsuccessful boxes into 128 children, propagating each color's possible prefix ranges with cap36 to discard empty children. This covers the real feasible region, not just lattice samples. All arithmetic is integer or binary dyadic. The optimized verifier and an independent replay matched all census assertions.

## Exact census

- 1,290×375=483,750 centers; 234,465 safely skipped, 249,285 tested.
- Radius-two independent bounds certify146,759; coupled bounds certify82,960; 19,566 residual.
- Radius-one 2,504,448 children, 0 empty, 2,500,573 certified, 3,875 residual.
- Radius-half 496,000 children: 125,748 empty, 370,248 certified, 4 residual.
- Radius-quarter 512 children: 0 empty, all512 certified, no residual.

Thus every feasible nine-run profile in [4,36] exceeds the stated overlap threshold. The standalone verifier below requires the earlier cap32 theorem for the safe skips; save as nine-run-4-36-verifier.js and execute under Node.

```javascript
// Standalone exact verifier. Run: node nine-run-4-36-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 4 for each prefix preserve gaps [4,36]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-2 prefix box is covered by its 128 closed radius-1 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
// Prerequisite: independently verify the [4,32] theorem. A skipped lattice
// center has max gap <=28, so every feasible point in its radius-2 box
// has max gap <=32 (each gap changes by at most 4).
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=4;a<=36;a+=4)for(let b=4;b<=36;b+=4)for(let c=4;c<=36;c+=4){let d=64-a-b-c;if(d>=4&&d<=36)Q.push([a,b,c,d]);for(let d=4;d<=36;d+=4){let e=64-a-b-c-d;if(e>=4&&e<=36)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;for(let A of P)for(let B of Q){if(Math.max(...A,...B)<=28){skipped++;continue};let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,2))simple++;else bad.push(X);}check("initial",[P.length,Q.length,S.length,simple,bad.length],[1290,375,40,146759,102526]);
function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}
const coupled=bad.filter(X=>!couple(X,2));check("after radius-2 coupling",[coupled.length],[19566]);
function feasible(W,R){let lo=0,hi=0;for(let k=1;k<W.length;k++){let rad=k===W.length-1?0:R;lo=Math.max(W[k]-rad,lo+4);hi=Math.min(W[k]+rad,hi+36);if(lo>hi)return false}return true}
function split(C,R,useFeasibility){let empty=0,done=0,U=[];for(const X of C)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(useFeasibility&&(!feasible([0,...Y.slice(0,4),64],R)||!feasible([0,...Y.slice(4),64],R))){empty++;continue}if(!pass(Y,R)&&!couple(Y,R))U.push(Y);else done++}return {U,empty,done}}
let r1=split(coupled,1,true);check("radius 1",[r1.empty,r1.done,r1.U.length],[0,2500573,3875]);
let rh=split(r1.U,.5,true);check("radius 1/2",[rh.empty,rh.done,rh.U.length],[125748,370248,4]);
let rq=split(rh.U,.25,true);check("radius 1/4",[rq.empty,rq.done,rq.U.length],[0,512,0]);
check("safe skip count",[skipped],[234465]);
console.log("Verified nine-run [4,36] bound, using the independently certified [4,32] theorem for safe skips.");

```


---

## Source: [nine-run-overlap-bound-4-to-40.md](nine-run-overlap-bound-4-to-40.md)

Source blob: `73d4feddfcb065decfbbda6bc85859cd8b92c39e`. Original proof text and reproduction code follow.

# Continuous overlap theorem for balanced nine-run profiles with lengths 4 to 40

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified. Part IV of the [Group 13 Mathematical Research Collection](README.md).

**Theorem.** Every alternating nine-run partition of [0,128] with each color of measure64 and all run lengths in [4,40] has maximum shifted cross-color overlap at least25, normalized25/64. This extends the [independently certified length-4-to-36 theorem](nine-run-overlap-bound-4-to-36.md). The unrestricted nine-run family and general Erdős problem36 remain open.

## Proof

Use the same seven within-color cumulative prefix coordinates, nearest-four rounding preserving gaps [4,40], and radius-two boxes as in the previous theorem. A center whose largest gap is at most32 gives a box with all actual feasible gaps at most36, so the prior theorem covers that box's feasible portion. Skip precisely these centers. On the remaining boxes, try the clipped affine interval lower bound for each of forty moving shifts, then use the concave sum of selected unclipped minima with all128 corner checks. Failed boxes are split into 128 closed children, and prefix feasibility propagation discards empty boxes using the new cap40. The previous papers justify each bound on the whole real box. Exact integer or dyadic arithmetic suffices throughout.

## Exact census

- 1,340×415=556,100 lattice centers; 374,850 safely skipped, 181,250 tested.
- Radius-two independent bounds certify109,272; coupled bounds certify59,859; 12,119 residual.
- Radius-one children1,551,232: zero empty,1,550,094 certified,1,138 residual.
- Radius-half children145,664:18,880 empty,126,784 certified, zero residual. No quarter-radius children needed.

Both the original run and independent optimized replay matched all counts, so the entire continuous feasible region is covered. The reference verifier below uses the earlier cap36 theorem for safe skips. Save as nine-run-4-40-verifier.js and run under Node.

```javascript
// Standalone exact verifier. Run: node nine-run-4-40-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 4 for each prefix preserve gaps [4,40]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-2 prefix box is covered by its 128 closed radius-1 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
// Prerequisite: independently verify the [4,36] theorem. A skipped lattice
// center has max gap <=32, so every feasible point in its radius-2 box
// has max gap <=36 (each gap changes by at most 4).
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=4;a<=40;a+=4)for(let b=4;b<=40;b+=4)for(let c=4;c<=40;c+=4){let d=64-a-b-c;if(d>=4&&d<=40)Q.push([a,b,c,d]);for(let d=4;d<=40;d+=4){let e=64-a-b-c-d;if(e>=4&&e<=40)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;for(let A of P)for(let B of Q){if(Math.max(...A,...B)<=32){skipped++;continue};let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,2))simple++;else bad.push(X);}check("initial",[P.length,Q.length,S.length,simple,bad.length],[1340,415,40,109272,71978]);
function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}
const coupled=bad.filter(X=>!couple(X,2));check("after radius-2 coupling",[coupled.length],[12119]);
function feasible(W,R){let lo=0,hi=0;for(let k=1;k<W.length;k++){let rad=k===W.length-1?0:R;lo=Math.max(W[k]-rad,lo+4);hi=Math.min(W[k]+rad,hi+40);if(lo>hi)return false}return true}
function split(C,R,useFeasibility){let empty=0,done=0,U=[];for(const X of C)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(useFeasibility&&(!feasible([0,...Y.slice(0,4),64],R)||!feasible([0,...Y.slice(4),64],R))){empty++;continue}if(!pass(Y,R)&&!couple(Y,R))U.push(Y);else done++}return {U,empty,done}}
let r1=split(coupled,1,true);check("radius 1",[r1.empty,r1.done,r1.U.length],[0,1550094,1138]);
let rh=split(r1.U,.5,true);check("radius 1/2",[rh.empty,rh.done,rh.U.length],[18880,126784,0]);
let rq=split(rh.U,.25,true);check("radius 1/4",[rq.empty,rq.done,rq.U.length],[0,0,0]);
check("safe skip count",[skipped],[374850]);
console.log("Verified nine-run [4,40] bound, using the independently certified [4,36] theorem for safe skips.");

```


---

## Source: [nine-run-overlap-bound-4-to-44.md](nine-run-overlap-bound-4-to-44.md)

Source blob: `522e77cbf1fdcd9d48044fcadb4e13505117f170`. Original proof text and reproduction code follow.

# Continuous overlap theorem for balanced nine-run profiles with lengths 4 to 44

Group 13 collective research credit. Working paper, December 22, 2026. Part IV of the [Group 13 Mathematical Research Collection](README.md). Not externally peer reviewed or novelty-certified.

**Theorem.** Every alternating nine-run partition of [0,128] with each color of measure64 and all run lengths in [4,44] has maximum shifted cross-color overlap at least25, normalized25/64. This is a continuous extension of the [length-4-to-40 theorem](nine-run-overlap-bound-4-to-40.md), not the unrestricted nine-run family or general Erdős problem36.

Use the same prefix-coordinate, nearest-four lattice rounding and affine overlap bounds as in the earlier proof. A radius-two box with maximum center gap≤36 has feasible maximum gap≤40, so it is safely covered by the previous theorem. All other centers require a new certificate: try forty moving shifts using clipped affine minima, coupled sums of concave minima on128 corners, and exact subdivisions as required. At every subdivision apply prefix interval feasibility with the new cap44. These reductions cover every feasible real point in the domain rather than just sampled lattice points.

## Exact census, independently replayed

- 1,360×439=597,040 centers; 483,750 safe skips; 113,290 new centers.
- Radius-two independent bounds certify76,708 and coupled bounds certify31,675; 4,907 residual.
- Radius-one 628,096 children: zero empty,627,834 certified,262 residual.
- Radius-half 33,536 children:5,904 empty,27,632 certified, zero residual. No quarter children needed.

All arithmetic is exact integer or binary dyadic. Both original and independent optimized replay matched every census assertion. The standalone verifier below depends on the preceding cap40 proof for safe skips; save as nine-run-4-44-verifier.js and execute under Node.

```javascript
// Standalone exact verifier. Run: node nine-run-4-44-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 4 for each prefix preserve gaps [4,44]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-2 prefix box is covered by its 128 closed radius-1 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
// Prerequisite: independently verify the [4,40] theorem. A skipped lattice
// center has max gap <=36, so every feasible point in its radius-2 box
// has max gap <=40 (each gap changes by at most 4).
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=4;a<=44;a+=4)for(let b=4;b<=44;b+=4)for(let c=4;c<=44;c+=4){let d=64-a-b-c;if(d>=4&&d<=44)Q.push([a,b,c,d]);for(let d=4;d<=44;d+=4){let e=64-a-b-c-d;if(e>=4&&e<=44)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;for(let A of P)for(let B of Q){if(Math.max(...A,...B)<=36){skipped++;continue};let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,2))simple++;else bad.push(X);}check("initial",[P.length,Q.length,S.length,simple,bad.length],[1360,439,40,76708,36582]);
function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}
const coupled=bad.filter(X=>!couple(X,2));check("after radius-2 coupling",[coupled.length],[4907]);
function feasible(W,R){let lo=0,hi=0;for(let k=1;k<W.length;k++){let rad=k===W.length-1?0:R;lo=Math.max(W[k]-rad,lo+4);hi=Math.min(W[k]+rad,hi+44);if(lo>hi)return false}return true}
function split(C,R,useFeasibility){let empty=0,done=0,U=[];for(const X of C)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(useFeasibility&&(!feasible([0,...Y.slice(0,4),64],R)||!feasible([0,...Y.slice(4),64],R))){empty++;continue}if(!pass(Y,R)&&!couple(Y,R))U.push(Y);else done++}return {U,empty,done}}
let r1=split(coupled,1,true);check("radius 1",[r1.empty,r1.done,r1.U.length],[0,627834,262]);
let rh=split(r1.U,.5,true);check("radius 1/2",[rh.empty,rh.done,rh.U.length],[5904,27632,0]);
let rq=split(rh.U,.25,true);check("radius 1/4",[rq.empty,rq.done,rq.U.length],[0,0,0]);
check("safe skip count",[skipped],[483750]);
console.log("Verified nine-run [4,44] bound, using the independently certified [4,40] theorem for safe skips.");

```


---

## Source: [nine-run-overlap-minimum-length-4.md](nine-run-overlap-minimum-length-4.md)

Source blob: `3e919d33fbefc7685218772b0f510354c264188f`. Original proof text and reproduction code follow.

# Continuous overlap theorem for every balanced nine-run profile with minimum run length four

Group 13 collective research credit. Working paper, December 22, 2026. Part IV of the [Group 13 Mathematical Research Collection](README.md). Not externally peer reviewed or novelty-certified.

**Theorem.** Every balanced alternating nine-run partition of [0,128] with each color of measure64 and all run lengths at least4 has maximum shifted cross-color overlap at least25, normalized25/64. After exchanging colors, there are five runs of one color and four of the other, so these hypotheses automatically give maximum run lengths48 and52 respectively. Thus the previously bounded cap progression now covers **all** nine-run profiles of minimum length4. Profiles with shorter runs and the unrestricted Erdős problem36 remain open.

## Proof

Use the seven within-color cumulative prefixes, nearest-four rounding and radius-two boxes established in [the bounded nine-run proof](nine-run-overlap-bound-4-to-24.md). Rounding preserves gaps [4,52]. Centers with maximum gap≤40 have actual feasible gaps≤44, so their entire feasible box is covered by the independently replayed [cap44 theorem](nine-run-overlap-bound-4-to-44.md). For every other center use the exact clipped affine lower bound across forty moving shifts; if necessary, couple selected concave minima and certify all128 corners. Split failed boxes and discard empty children by exact prefix-interval propagation with the full cap52. The proof covers the feasible continuous domain since closed children cover parents and each lower bound holds uniformly on its box.

## Exact census, independently replayed

- 1,365×455=621,075 lattice centers, 556,100 safe skips, 64,975 new centers.
- Radius-two simple test certifies51,477, coupled test certifies12,495, leaves1,003.
- Radius-one children128,384: zero empty,128,362 certified,22 residual.
- Radius-half children2,816:1,344 empty,1,472 certified, zero residual.
- No further subdivision needed.

The complete independent root replay returned every census assertion exactly. Every arithmetic operation is integer or binary dyadic. The verifier below uses the cap44 theorem for safe skips; save as nine-run-4-52-verifier.js and run with Node.

```javascript
// Standalone exact verifier. Run: node nine-run-4-52-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 4 for each prefix preserve gaps [4,52]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-2 prefix box is covered by its 128 closed radius-1 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
// Prerequisite: independently verify the [4,44] theorem. A skipped lattice
// center has max gap <=40, so every feasible point in its radius-2 box
// has max gap <=44 (each gap changes by at most 4).
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=4;a<=52;a+=4)for(let b=4;b<=52;b+=4)for(let c=4;c<=52;c+=4){let d=64-a-b-c;if(d>=4&&d<=52)Q.push([a,b,c,d]);for(let d=4;d<=52;d+=4){let e=64-a-b-c-d;if(e>=4&&e<=52)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;for(let A of P)for(let B of Q){if(Math.max(...A,...B)<=40){skipped++;continue};let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,2))simple++;else bad.push(X);}check("initial",[P.length,Q.length,S.length,simple,bad.length],[1365,455,40,51477,13498]);
function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}
const coupled=bad.filter(X=>!couple(X,2));check("after radius-2 coupling",[coupled.length],[1003]);
function feasible(W,R){let lo=0,hi=0;for(let k=1;k<W.length;k++){let rad=k===W.length-1?0:R;lo=Math.max(W[k]-rad,lo+4);hi=Math.min(W[k]+rad,hi+52);if(lo>hi)return false}return true}
function split(C,R,useFeasibility){let empty=0,done=0,U=[];for(const X of C)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(useFeasibility&&(!feasible([0,...Y.slice(0,4),64],R)||!feasible([0,...Y.slice(4),64],R))){empty++;continue}if(!pass(Y,R)&&!couple(Y,R))U.push(Y);else done++}return {U,empty,done}}
let r1=split(coupled,1,true);check("radius 1",[r1.empty,r1.done,r1.U.length],[0,128362,22]);
let rh=split(r1.U,.5,true);check("radius 1/2",[rh.empty,rh.done,rh.U.length],[1344,1472,0]);
let rq=split(rh.U,.25,true);check("radius 1/4",[rq.empty,rq.done,rq.U.length],[0,0,0]);
check("safe skip count",[skipped],[556100]);
console.log("Verified nine-run [4,52] bound, using the independently certified [4,44] theorem for safe skips.");

```


---

## Source: [nine-run-overlap-bound-2-to-24.md](nine-run-overlap-bound-2-to-24.md)

Source blob: `514d3edee613faa9dae67e9b2243799541caf70e`. Original proof text and reproduction code follow.

# Continuous nine-run overlap bound with lengths 2 through 24

Group 13 collective credit. Working paper, December 23, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or priority claim.

**Theorem.** For balanced two-color alternating nine-run partitions on the interval of length 128 with every run length in [2,24], the maximal shifted cross-color overlap is at least 25 (equivalently at least 25/64 under the normalization of the [previous minimum-four theorem](nine-run-overlap-minimum-length-4.md)). Unrestricted nine-run and Erdős #36 remain open.

## Proof and exhaustive certificate

The two color banks have five and four run lengths totaling64 each. Parametrize them by their four and three internal cumulative sums, respectively. Round each of the seven sums to the nearest even integer, with a consistent translation-equivariant tie rule; the endpoints 0,64 are fixed. The rounding map is monotone and commutes with adding 2 or24, so each gap remains within [2,24]. Each cumulative error is at most1, giving a closed radius-one coordinate box around an enumerated center. The verifier enumerates every admissible even center.

When the smallest center gap is at least6, actual gaps in the box are at least4 (two errors of at most1), so the previous theorem applies to feasible profiles. Otherwise let W be the ten alternating physical endpoints reconstructed from the seven prefixes. For each tested endpoint alignment T=W[p]-W[r], the overlap of any two opposite-color intervals is the positive part of the minimum of their two lengths and two shifted endpoint differences. All four expressions are affine forms in the seven coordinates, so their minima on a box can be bounded exactly by subtracting radius times the sum of absolute coefficients. Summing pairwise clipped lower bounds gives a sufficient certificate when it reaches25. A second certificate takes a subset of pair contributions chosen at the center, drops nonnegative remaining contributions, and replaces each selected clipped minimum by its unclipped minimum. The resulting sum of minima is concave and is bounded below on the entire box by its smallest value on the 128 corners. Choosing which shifts and pair sets to test uses heuristics only; accepting a box uses exact inequalities. Boxes not certified are partitioned into 128 closed half-radius children, then once more where needed. This covers even infeasible points in every tested box unless the prior theorem is used only for feasible profiles.

Full lattice census: 10,308,615 centers. Safe skips 2,744,055; direct certificates 7,513,593; coupled certificates 49,011; remaining radius-one boxes 1,956. All 250,368 half-radius children checked, 24 remaining; all 3,072 quarter-radius children checked, zero unresolved. Worker and independent full JavaScript replay match. Dyadic coordinates and integer affine coefficients are exactly represented within the stated small ranges. The following standalone verifier asserts every census.

```javascript
// Nine-run [2,24], run with Node. Prerequisite: proved minimum-four nine-run result.
// Round cumulative lengths to nearest even integer, preserving bounds by monotonicity
// and translation equivariance. Prefix error <=1; each gap changes by <=2.
// Thus centers whose min gap >=6 rely on the prior min-four theorem.
// Pair minima are affine-form minima. Independent clipping bounds use exact coefficient L1.
// Coupled selected terms omit clipping, giving a concave sum lower bound whose min is at a corner.
// Standalone exact verifier. Run: node nine-run-2-24-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 2 for each prefix preserve gaps [2,24]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-1 prefix box is covered by its 128 closed radius-1/2 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=2;a<=24;a+=2)for(let b=2;b<=24;b+=2)for(let c=2;c<=24;c+=2){let d=64-a-b-c;if(d>=2&&d<=24)Q.push([a,b,c,d]);for(let d=2;d<=24;d+=2){let e=64-a-b-c-d;if(e>=2&&e<=24)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}

let stats=[0,0,0,0,0],H=[],J=[];
for(const A of P) for(const B of Q){
 stats[0]++;
 if(Math.min(...A,...B)>=6){stats[1]++;continue;}
 const X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];
 if(pass(X,1))stats[2]++;
 else if(couple(X,1))stats[3]++;
 else{stats[4]++;H.push(X);}
}
function split(src,R){const U=[];for(const X of src)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(!pass(Y,R)&&!couple(Y,R))U.push(Y);}return U;}
check("initial",stats,[10308615,2744055,7513593,49011,1956]);
J=split(H,.5);check("half",[H.length*128,J.length],[250368,24]);
let U=split(J,.25);check("quarter",[J.length*128,U.length],[3072,0]);

```

The argument is limited to the specified continuously varying run lengths, not every nine-run profile or the general infinite problem.


---

## Source: [nine-run-overlap-bound-2-to-26.md](nine-run-overlap-bound-2-to-26.md)

Source blob: `2cb48655d330ff8ca19ba2ab710747d8fe597d66`. Original proof text and reproduction code follow.

# Continuous nine-run overlap bound with lengths 2 through 26

Group 13 collective credit. Working paper, December 23, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or priority claim.

**Theorem.** For balanced alternating two-color nine-run partitions of an interval of length 128 with every run length in [2,26], maximum shifted cross-color overlap is at least 25, i.e. at least 25/64 in the previous normalization. Unrestricted nine-run and Erdős #36 remain open.

## Proof

The five and four run banks each sum to 64. Parameterize by seven internal cumulative prefixes. Round each prefix to its nearest even integer with a consistent translation-equivariant tie rule and preserve 0,64. The rounding map is monotone and commutes with adding 2 and 26, so each rounded gap remains in [2,26]. The actual prefix lies in a closed radius-one box about an enumerated center; each actual gap differs from its center gap by at most 2.

The earlier [minimum-four theorem](nine-run-overlap-minimum-length-4.md) applies to feasible profiles in a box when all center gaps are at least 6. The [2–24 theorem](nine-run-overlap-bound-2-to-24.md) applies to feasible profiles in a box when all center gaps are at most 22, because the actual lengths are at least 2 by the domain assumption and at most 24. Use the union of these certified cases.

For the remaining boxes the prior exact affine certificate applies without change: reconstruct the ten physical endpoints W from the seven prefixes. At each candidate alignment T=W[p]−W[r] the overlap of two opposite-colored intervals is the positive part of the minimum of four affine expressions (two lengths and two shifted endpoint differences). Subtract radius times the L1 coefficient norm from each affine form at center and sum the clipped minima. If at least25, the whole box is certified. The coupled certificate selects pair contributions at the center and drops remaining nonnegative terms; replace the selected positive-part minima by their unclipped minima, whose sum is concave and has minimum on the box at a corner. The selected shift varies affinely with the prefixes; choosing the shift and subset by center heuristics does not affect soundness. Test all128 corners. If neither bound succeeds, split into 128 closed half-radius boxes, and subdivide again where necessary. All arithmetic on the verifier's integer/dyadic values is exact.

Complete worker and independent root replays matched: 20,933,565 centers, 6,812,335 union safe skips, 13,959,498 direct certificates, 154,707 coupled, 7,025 residual radius-one boxes. Of 899,200 half-radius children 186 remain; all 23,808 quarter-radius children pass. Zero unresolved. These are continuous boxes, not sample-only tests.

```javascript
// Node standalone. Safe skips require established [2,24] and minimum-4 bounds.
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=2;a<=26;a+=2)for(let b=2;b<=26;b+=2)for(let c=2;c<=26;c+=2){let d=64-a-b-c;if(d>=2&&d<=26)Q.push([a,b,c,d]);for(let d=2;d<=26;d+=2){let e=64-a-b-c-d;if(e>=2&&e<=26)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}
let T=[0,0,0,0,0],H=[];for(const A of P)for(const B of Q){T[0]++;if(Math.min(...A,...B)>=6||Math.max(...A,...B)<=22){T[1]++;continue}let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,1))T[2]++;else if(couple(X,1))T[3]++;else{T[4]++;H.push(X)}}
function split(L,R){let U=[];for(let X of L)for(let m=0;m<128;m++){let Y=X.map((v,i)=>v+((m>>i&1)?R:-R));if(!pass(Y,R)&&!couple(Y,R))U.push(Y)}return U}function eq(g,e){console.log(g);if(String(g)!==String(e))throw Error('Census mismatch')}
eq(T,[20933565,6812335,13959498,154707,7025]);let J=split(H,.5);eq([H.length*128,J.length],[899200,186]);let U=split(J,.25);eq([J.length*128,U.length],[23808,0]);
```

The theorem covers this restricted region only, plus previously proved domains separately; it is not a solution to the unrestricted nine-run or minimum-overlap problem.


---

## Source: [nine-run-overlap-bound-2-to-28.md](nine-run-overlap-bound-2-to-28.md)

Source blob: `0f18cdbbf119991540c3979a2a41f156061acd5d`. Original proof text and reproduction code follow.

# Continuous nine-run overlap bound with lengths 2 through 28

Group 13 collective credit. Working paper, December 23, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or priority claim.

**Theorem.** For balanced alternating two-color nine-run partitions of an interval of length 128 with every run length in [2,28], maximum shifted cross-color overlap is at least 25, i.e. at least 25/64 in the previous normalization. Unrestricted nine-run and Erdős #36 remain open.

## Proof

The five and four run banks each sum to 64. Parameterize by seven internal cumulative prefixes. Round each prefix to its nearest even integer with a consistent translation-equivariant tie rule and preserve 0,64. The rounding map is monotone and commutes with adding 2 and 28, so each rounded gap remains in [2,28]. The actual prefix lies in a closed radius-one box about an enumerated center; each actual gap differs from its center gap by at most 2.

The earlier [minimum-four theorem](nine-run-overlap-minimum-length-4.md) applies to feasible profiles in a box when all center gaps are at least 6. The [2–26 theorem](nine-run-overlap-bound-2-to-26.md) applies to feasible profiles in a box when all center gaps are at most 24, because the actual lengths are at least 2 by the domain assumption and at most 26. Use the union of these certified cases.

For the remaining boxes the prior exact affine certificate applies without change: reconstruct the ten physical endpoints W from the seven prefixes. At each candidate alignment T=W[p]−W[r] the overlap of two opposite-colored intervals is the positive part of the minimum of four affine expressions (two lengths and two shifted endpoint differences). Subtract radius times the L1 coefficient norm from each affine form at center and sum the clipped minima. If at least25, the whole box is certified. The coupled certificate selects pair contributions at the center and drops remaining nonnegative terms; replace the selected positive-part minima by their unclipped minima, whose sum is concave and has minimum on the box at a corner. The selected shift varies affinely with the prefixes; choosing the shift and subset by center heuristics does not affect soundness. Test all128 corners. If neither bound succeeds, split into 128 closed half-radius boxes, and subdivide again where necessary. All arithmetic on the verifier's integer/dyadic values is exact.

Complete worker and independent root replays matched: 34,845,265 centers, 13,513,965 union safe skips, 21,064,760 direct certificates, 256,162 coupled, 10,378 residual radius-one boxes. Of 1,328,384 half-radius children 301 remain; all 38,528 quarter-radius children pass. Zero unresolved. These are continuous boxes, not sample-only tests.

```javascript
// Node standalone. Safe skips require established [2,26] and minimum-4 bounds.
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=2;a<=28;a+=2)for(let b=2;b<=28;b+=2)for(let c=2;c<=28;c+=2){let d=64-a-b-c;if(d>=2&&d<=28)Q.push([a,b,c,d]);for(let d=2;d<=28;d+=2){let e=64-a-b-c-d;if(e>=2&&e<=28)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}
let T=[0,0,0,0,0],H=[];for(const A of P)for(const B of Q){T[0]++;if(Math.min(...A,...B)>=6||Math.max(...A,...B)<=24){T[1]++;continue}let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,1))T[2]++;else if(couple(X,1))T[3]++;else{T[4]++;H.push(X)}}
function split(L,R){let U=[];for(let X of L)for(let m=0;m<128;m++){let Y=X.map((v,i)=>v+((m>>i&1)?R:-R));if(!pass(Y,R)&&!couple(Y,R))U.push(Y)}return U}function eq(g,e){console.log(g);if(String(g)!==String(e))throw Error('Census mismatch')}
eq(T,[34845265,13513965,21064760,256162,10378]);let J=split(H,.5);eq([H.length*128,J.length],[1328384,301]);let U=split(J,.25);eq([J.length*128,U.length],[38528,0]);
```

The theorem covers this restricted region only, plus previously proved domains separately. The unrestricted nine-run case and Erdős #36 remain open.


---

## Source: [nine-run-overlap-bound-2-to-30.md](nine-run-overlap-bound-2-to-30.md)

Source blob: `f09e45a16b28409ac00c0fe82a7c77bd0217d5d4`. Original proof text and reproduction code follow.

# Continuous nine-run overlap bound with lengths 2 through 30

Group 13 collective credit. Working paper, December 23, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or priority claim.

**Theorem.** For balanced alternating two-color nine-run partitions of an interval of length 128 with every run length in [2,30], maximum shifted cross-color overlap is at least 25, i.e. 25/64 in the earlier normalization. Unrestricted nine-run and Erdős #36 remain open.

## Proof

Extend the [2–28 theorem](nine-run-overlap-bound-2-to-28.md) with precisely the same seven-prefix representation, affine lower bounds and coupled corner verification. Both run banks sum to 64. Round each of the seven internal prefixes to the nearest even integer, with a consistent translation-equivariant rule for ties. It preserves endpoints 0,64, is monotone and commutes with addition by 2 and 30, so rounded gaps lie in [2,30]. Every feasible profile is contained in one of the enumerated closed radius-one boxes, and its actual gaps differ by at most two from center gaps.

There are 22,365 five-run center banks and 2,255 four-run banks, hence 50,433,075 centers. The [minimum-four theorem](nine-run-overlap-minimum-length-4.md) covers feasible profiles in boxes with all center gaps at least 6. The [2–28 theorem](nine-run-overlap-bound-2-to-28.md) covers feasible profiles with all center gaps at most 26: actual lengths lie between 2 and 28. This second skip is disabled for rows 0–699, enabled only for rows 700 onward, matching the original search and independent replay.

For each remaining box, choose candidate endpoint alignment shifts. The overlap of each opposite-color pair is the positive part of the minimum of four affine forms, determined by interval lengths and endpoint differences. A sum of the minima diminished by the radius times each form's L1 coefficient norm gives a valid lower bound throughout the box. The coupled certificate selects terms at the center, sums their unclipped minima, and checks all 128 corners; concavity of this sum gives a lower bound everywhere. Dropped terms are nonnegative and selected unclipped minima never exceed actual overlap, so the test is valid even at negative minima or infeasible corners. If neither passes, subdivide every one of seven coordinates into two closed half-radius intervals; repeat at quarter radius for remaining boxes. Integer and dyadic arithmetic is exact throughout.

Complete original worker and independent native Node.js replay (all 24 contiguous tranches, resumed once due to environment disconnect) matched:

| Disposition | Count |
|---|---:|
| Centers | 50,433,075 |
| Inherited safe boxes | 23,347,796 |
| Direct certificates | 26,776,626 |
| Coupled certificates | 301,758 |
| Radius-one boxes requiring subdivision | 6,895 |
| Half-radius children | 882,560 |
| Half-radius children requiring subdivision | 139 |
| Quarter-radius children | 17,792 |
| Unresolved | 0 |

The counts partition the entire rounded center lattice. In particular, these are validated continuous regions, not a set of passing samples.

## Standalone replay

Save as `verify-nine-run-2-30.js` and run under Node. The first 700 rows have the cap28 skip disabled, then it is enabled. All required earlier theorems are linked above. The verifier asserts every tranche count and residual census.

```javascript
// Node standalone. Safe skips require established [2,28] and minimum-4 bounds.
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=2;a<=30;a+=2)for(let b=2;b<=30;b+=2)for(let c=2;c<=30;c+=2){let d=64-a-b-c;if(d>=2&&d<=30)Q.push([a,b,c,d]);for(let d=2;d<=30;d+=2){let e=64-a-b-c-d;if(e>=2&&e<=30)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}
// Set true only after independent verification of the cap-28 result.
let CAP28_VERIFIED=false;
function tranche(start,stop){
 if(start<0||stop>P.length||start>stop)throw Error("Invalid row range");
 let totals=[0,0,0,0,0],half=[],quarter=[],pending=[];
 function splitOne(X,R){let U=[];for(let m=0;m<128;m++){let Y=X.map((v,i)=>v+((m>>i&1)?R:-R));if(!pass(Y,R)&&!couple(Y,R))U.push(Y)}return U}
 for(let i=start;i<stop;i++)for(let B of Q){let A=P[i];totals[0]++;if(Math.min(...A,...B)>=6||(CAP28_VERIFIED && Math.max(...A,...B)<=26)){totals[1]++;continue}let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,1))totals[2]++;else if(couple(X,1))totals[3]++;else {totals[4]++;half.push(...splitOne(X,.5));}}
 for(let X of half)quarter.push(...splitOne(X,.25));
 return {range:[start,stop],totals,halfResiduals:half.length,quarterResiduals:quarter};
}

for(const [r,v,T,h,q] of [[[0,300],false,[676500,0,676375,125,0],0,0],[[300,700],false,[902000,0,901547,453,0],0,0],[[700,1700],true,[2255000,948885,1303556,2493,66],0,0],[[1700,2700],true,[2255000,653246,1598657,3030,67],0,0],[[2700,3700],true,[2255000,919192,1333517,2239,52],0,0],[[3700,4700],true,[2255000,795256,1454924,4752,68],0,0],[[4700,5700],true,[2255000,1285458,967739,1791,12],0,0],[[5700,6700],true,[2255000,1091414,1157517,5987,82],0,0],[[6700,7700],true,[2255000,1208582,1044358,2059,1],0,0],[[7700,8700],true,[2255000,1129198,1118599,7113,90],0,0],[[8700,9700],true,[2255000,1194182,1056949,3864,5],0,0],[[9700,10700],true,[2255000,1157310,1090351,7225,114],1,0],[[10700,11700],true,[2255000,1201837,1046129,6951,83],0,0],[[11700,12700],true,[2255000,1127001,1122165,5739,95],0,0],[[12700,13700],true,[2255000,1298988,943645,12135,232],0,0],[[13700,14700],true,[2255000,1130364,1114907,9702,27],0,0],[[14700,15700],true,[2255000,1220478,1021119,13117,286],9,0],[[15700,16700],true,[2255000,1260662,970406,23526,406],12,0],[[16700,17700],true,[2255000,1184550,1043250,26669,531],22,0],[[17700,18700],true,[2255000,1224063,1004148,26207,582],18,0],[[18700,19700],true,[2255000,1267193,955403,31513,891],8,0],[[19700,20700],true,[2255000,1299341,939151,15798,710],6,0],[[20700,21700],true,[2255000,673136,1532848,46797,2219],63,0],[[21700,22365],true,[1499575,77460,1379366,42473,276],0,0]]){CAP28_VERIFIED=v;const o=tranche(...r);if(String(o.totals)!==String(T)||o.halfResiduals!==h||o.quarterResiduals.length!==q)throw Error('census mismatch '+r);console.log(r,o.totals,h,q);}

```

Combined with the earlier minimum-four theorem, this proves the union of the two certified domains, not an unrestricted nine-run theorem. Profiles with minimum run length below 2, or minimum below 4 and maximum above 30, remain outside the certified union. No global Erdős #36 result follows.


---

## Source: [nine-run-overlap-bound-2-to-32.md](nine-run-overlap-bound-2-to-32.md)

Source blob: `bc362a0dcc2c52f0cfb227bc3ffe620ddde7b132`. Original proof text and reproduction code follow.

# Continuous nine-run overlap bound with lengths 2 through 32

Group 13 collective credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or priority claim.

**Theorem.** For a balanced alternating two-color partition into nine runs on an interval of length 128, with each real run length in [2,32], the maximum shifted cross-color overlap is at least 25 (25/64 when normalized by the length of each color class). The unrestricted Erdős #36 remains open.

## Proof

We extend the [2–30 theorem](nine-run-overlap-bound-2-to-30.md) using the same seven-prefix representation, with an independently coded affine evaluator. The other prerequisite domains are the [2–28 theorem](nine-run-overlap-bound-2-to-28.md) and the [minimum-four theorem](nine-run-overlap-minimum-length-4.md).

Assume the first and last runs are in the first color (otherwise swap the colors). Separate the five runs of the first color and the four of the second into two banks, each summing to 64. The seven internal cumulative prefixes (four for the first, three for the second) parameterize the alternating endpoints. Round these prefixes to the nearest even integers by a common monotone tie rule equivariant under addition by 2, fixing 0 and 64. If a real gap lies in [2,32], rounding preserves those bounds because the rounding function is monotone and commutes with addition by 2 and 32. Its error is at most one in each prefix; each actual gap differs from the center by at most two. Thus all feasible profiles belong to the union of the closed radius-one boxes about the lattice of enumerated even run banks. There are 24,640 five-run and 2,675 four-run banks.

An entire feasible box inherits a prior theorem when its center minimum gap is at least 6 (real minimum at least 4), or center maximum gap is at most 26 (real maximum at most 28). Beginning with row 300, the already verified [2–30 theorem](nine-run-overlap-bound-2-to-30.md) additionally allows center maximum 28. The first 300 rows use only the earlier skips; this matches both actual replays.

For each other box, try the 40 shifts aligning the selected endpoints (opposite boundary-index parity). This is a sufficient set of candidate witnesses, not a claim it is exhaustive of optimal shifts. Let the endpoints be E_i, with intervals [E_i,E_{i+1}] for i=0,...,8. For even i and odd j, translate the odd interval by t=E_p−E_r. Their overlap equals max(0,min(E_{i+1}−E_i, E_{j+1}−E_j, E_{i+1}−E_j−t, E_{j+1}−E_i+t)). Sum over all opposite-color interval pairs; pair intersections have disjoint interiors within each color, so the sum is the cross-color overlap.

For each affine form f and box center X and radius R, f(Y)≥f(X)−R||grad f||_1. Summing positive parts of minima of these individual bounds supplies a uniform valid lower bound. If that fails, select the terms with positive minimum at the center for a candidate shift; the sum of their *unclipped* minima is a concave function of the prefixes and is pointwise no greater than the full overlap (discarded terms are nonnegative). Its minimum over a box is bounded below by its minimum at the 128 corners. This remains a valid sufficient certificate on the feasible subset even if some corners are infeasible. Try the best four candidate shifts by center overlap. If neither test passes, split all seven coordinates into two closed half-radius intervals; those 128 subboxes cover the parent. In this run every half-radius child passed, so no further subdivision is necessary.

## Complete exact replay

Both the original evaluator (explicit endpoint masks) and a second independent implementation (derived endpoint coefficient vectors from counts of color prefixes, doubled integer arithmetic) agree on each tranche, combining the independent first two tranches to compare the original first 300 rows. Root reconciliation independently verified both contiguous census totals and count partitions.

| Disposition | Count |
|---|---:|
| Centers | 65,912,000 |
| Inherited safe boxes | 37,072,450 |
| Direct certificates | 28,593,867 |
| Coupled certificates | 243,448 |
| Radius-one boxes requiring subdivision | 2,235 |
| Half-radius children | 286,080 |
| Half-radius residuals | 0 |
| Quarter-radius children | 0 |
| Unresolved | 0 |

This proves the continuous bounded family, not merely sampled points. Combined with the minimum-four theorem, the remaining nine-run cases outside the union have minimum below 2, or minimum below 4 and maximum above 32. No unrestricted nine-run or general Erdős #36 claim follows.

## Original standalone verifier

Save as `verify-nine-run-2-32.js` and run in Node. It requires the prior three theorems above, asserts every tranche and residual count, and uses exact dyadic arithmetic.

```javascript
// Node standalone. Safe skips require established [2,30] and minimum-4 bounds.
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=2;a<=32;a+=2)for(let b=2;b<=32;b+=2)for(let c=2;c<=32;c+=2){let d=64-a-b-c;if(d>=2&&d<=32)Q.push([a,b,c,d]);for(let d=2;d<=32;d+=2){let e=64-a-b-c-d;if(e>=2&&e<=32)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}
// Set true only after independent verification of the cap-30 result.
let CAP30_VERIFIED=false;
function tranche(start,stop){
 if(start<0||stop>P.length||start>stop)throw Error("Invalid row range");
 let totals=[0,0,0,0,0],half=[],quarter=[],pending=[];
 function splitOne(X,R){let U=[];for(let m=0;m<128;m++){let Y=X.map((v,i)=>v+((m>>i&1)?R:-R));if(!pass(Y,R)&&!couple(Y,R))U.push(Y)}return U}
 for(let i=start;i<stop;i++)for(let B of Q){let A=P[i];totals[0]++;if(Math.min(...A,...B)>=6||Math.max(...A,...B)<=26||(CAP30_VERIFIED && Math.max(...A,...B)<=28)){totals[1]++;continue}let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,1))totals[2]++;else if(couple(X,1))totals[3]++;else {totals[4]++;half.push(...splitOne(X,.5));}}
 for(let X of half)quarter.push(...splitOne(X,.25));
 return {range:[start,stop],totals,halfResiduals:half.length,quarterResiduals:quarter};
}

for(const [r,v,T,h,q] of [[[0,300],false,[802500,142010,660318,172,0],0,0],[[300,1300],true,[2675000,1230671,1442369,1956,4],0,0],[[1300,2300],true,[2675000,1519193,1151390,4379,38],0,0],[[2300,3300],true,[2675000,992017,1681080,1902,1],0,0],[[3300,4300],true,[2675000,1387399,1283852,3738,11],0,0],[[4300,5300],true,[2675000,1284101,1386430,4425,44],0,0],[[5300,6300],true,[2675000,1590378,1082866,1754,2],0,0],[[6300,7300],true,[2675000,1767811,900458,6677,54],0,0],[[7300,8300],true,[2675000,1324172,1349727,1101,0],0,0],[[8300,9300],true,[2675000,1734391,933421,7126,62],0,0],[[9300,10300],true,[2675000,1440973,1231398,2627,2],0,0],[[10300,11300],true,[2675000,1712334,955430,7196,40],0,0],[[11300,12300],true,[2675000,1480170,1190596,4200,34],0,0],[[12300,13300],true,[2675000,1733051,933689,8140,120],0,0],[[13300,14300],true,[2675000,1532817,1137291,4881,11],0,0],[[14300,15300],true,[2675000,1772852,891502,10483,163],0,0],[[15300,16300],true,[2675000,1544172,1121841,8967,20],0,0],[[16300,17300],true,[2675000,1731814,934208,8776,202],0,0],[[17300,18300],true,[2675000,1682610,972911,19211,268],0,0],[[18300,19300],true,[2675000,1651019,1005341,18467,173],0,0],[[19300,20300],true,[2675000,1733758,923582,17505,155],0,0],[[20300,21300],true,[2675000,1775697,878584,20520,199],0,0],[[21300,22300],true,[2675000,1768563,884899,21217,321],0,0],[[22300,23300],true,[2675000,1817944,855941,1083,32],0,0],[[23300,24640],true,[3584500,722533,2804743,56945,279],0,0]]){CAP30_VERIFIED=v;const o=tranche(...r);if(String(o.totals)!==String(T)||o.halfResiduals!==h||o.quarterResiduals.length!==q)throw Error('census mismatch '+r);console.log(r,o.totals,h,q);}

```

## Independent standalone verifier

Save as `verify-nine-run-2-32-independent.js` and run in Node. It recomputes endpoints by color-prefix counts rather than using the first verifier's masks. Doubled coordinates make the half-radius corner tests integer. All counts and zero half residuals are checked.

```javascript
const P=[],Q=[];
function gen(n,arr=[],sum=0){if(arr.length===n-1){if(64-sum>=2&&64-sum<=32)(n===5?P:Q).push([...arr,64-sum]);return}for(let k=2;k<=32;k+=2)gen(n,[...arr,k],sum+k)}
gen(5);gen(4);
let K=[],C=[];
for(let i=0;i<=9;i++){let a=Math.ceil(i/2),b=Math.floor(i/2);let k=Array(7).fill(0);if(a>0&&a<5)k[a-1]=1;if(b>0&&b<4)k[4+b-1]=1;K.push(k);C.push(128*((a===5?1:0)+(b===4?1:0)))}
const shifts=[];
for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2===1){
 let terms=[];for(let i=0;i<10;i+=2)for(let j=1;j<8;j+=2){
 let F=[[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,h])=>{let k=K[a].map((v,l)=>v-K[b][l]+h*(K[p][l]-K[r][l]));return [a,b,h,k,k.reduce((s,v)=>s+Math.abs(v),0)]});terms.push(F)
 }shifts.push([p,r,terms])
}
function endpoints(x){return K.map((k,i)=>C[i]+k.reduce((s,v,l)=>s+v*x[l],0))}
function test(x,R){
 let V=endpoints(x),ranks=[];
 for(let [p,r,L] of shifts){let t=V[p]-V[r],total=0;for(let f of L){let a=Infinity;for(let [i,j,h,k,w] of f){a=Math.min(a,V[i]-V[j]+h*t-R*w);if(a<=0)break}total+=Math.max(0,a);if(total>=50)return 1}}
 for(let [p,r,L] of shifts){let t=V[p]-V[r],center=0,sel=[];for(let f of L){let b=Infinity;for(let [i,j,h] of f){b=Math.min(b,V[i]-V[j]+h*t);if(b<=0)break}if(b>0){center+=b;sel.push(f)}}if(center>=50)ranks.push([p,r,sel,center])}
 ranks.sort((a,b)=>b[3]-a[3]);for(let [p,r,L] of ranks.slice(0,4)){let t=V[p]-V[r],pass=true;for(let m=0;m<128;m++){let Y=endpoints(x.map((v,l)=>v+R*((m>>l&1)?1:-1))),T=Y[p]-Y[r],z=0;for(let f of L){let v=Infinity;for(let [i,j,h] of f)v=Math.min(v,Y[i]-Y[j]+h*T);z+=v}if(z<50){pass=false;break}}if(pass)return 2}return 0
}
function run(a,b,flag){let t=[0,0,0,0,0],h=0,q=0;for(let i=a;i<b;i++)for(let B of Q){let A=P[i];t[0]++;if(Math.min(...A,...B)>=6||Math.max(...A,...B)<=(flag?28:26)){t[1]++;continue}let x=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]].map(v=>2*v);let k=test(x,2);if(k){t[k+1]++;continue}t[4]++;for(let m=0;m<128;m++){let y=x.map((v,l)=>v+((m>>l&1)?1:-1));if(!test(y,1))h++;}}return {range:[a,b],totals:t,halfResiduals:h}}

const expected=[{"range":[0,30],"totals":[80250,3873,76377,0,0],"halfResiduals":0},{"range":[30,300],"totals":[722250,138137,583941,172,0],"halfResiduals":0},{"range":[300,1300],"totals":[2675000,1230671,1442369,1956,4],"halfResiduals":0},{"range":[1300,2300],"totals":[2675000,1519193,1151390,4379,38],"halfResiduals":0},{"range":[2300,3300],"totals":[2675000,992017,1681080,1902,1],"halfResiduals":0},{"range":[3300,4300],"totals":[2675000,1387399,1283852,3738,11],"halfResiduals":0},{"range":[4300,5300],"totals":[2675000,1284101,1386430,4425,44],"halfResiduals":0},{"range":[5300,6300],"totals":[2675000,1590378,1082866,1754,2],"halfResiduals":0},{"range":[6300,7300],"totals":[2675000,1767811,900458,6677,54],"halfResiduals":0},{"range":[7300,8300],"totals":[2675000,1324172,1349727,1101,0],"halfResiduals":0},{"range":[8300,9300],"totals":[2675000,1734391,933421,7126,62],"halfResiduals":0},{"range":[9300,10300],"totals":[2675000,1440973,1231398,2627,2],"halfResiduals":0},{"range":[10300,11300],"totals":[2675000,1712334,955430,7196,40],"halfResiduals":0},{"range":[11300,12300],"totals":[2675000,1480170,1190596,4200,34],"halfResiduals":0},{"range":[12300,13300],"totals":[2675000,1733051,933689,8140,120],"halfResiduals":0},{"range":[13300,14300],"totals":[2675000,1532817,1137291,4881,11],"halfResiduals":0},{"range":[14300,15300],"totals":[2675000,1772852,891502,10483,163],"halfResiduals":0},{"range":[15300,16300],"totals":[2675000,1544172,1121841,8967,20],"halfResiduals":0},{"range":[16300,17300],"totals":[2675000,1731814,934208,8776,202],"halfResiduals":0},{"range":[17300,18300],"totals":[2675000,1682610,972911,19211,268],"halfResiduals":0},{"range":[18300,19300],"totals":[2675000,1651019,1005341,18467,173],"halfResiduals":0},{"range":[19300,20300],"totals":[2675000,1733758,923582,17505,155],"halfResiduals":0},{"range":[20300,21300],"totals":[2675000,1775697,878584,20520,199],"halfResiduals":0},{"range":[21300,22300],"totals":[2675000,1768563,884899,21217,321],"halfResiduals":0},{"range":[22300,23300],"totals":[2675000,1817944,855941,1083,32],"halfResiduals":0},{"range":[23300,24640],"totals":[3584500,722533,2804743,56945,279],"halfResiduals":0}];
if(P.length!==24640||Q.length!==2675)throw Error("lattice size");let totals=[0,0,0,0,0],next=0;
for(const e of expected){if(e.range[0]!==next)throw Error("gap");const got=run(...e.range,e.range[0]>=300);if(JSON.stringify(got)!==JSON.stringify(e))throw Error("replay mismatch "+e.range);next=e.range[1];totals=totals.map((v,i)=>v+got.totals[i]);console.log(got)}
if(next!==24640||String(totals)!=="65912000,37072450,28593867,243448,2235")throw Error("final census");console.log("All boxes certified",totals);

```



---

## Source: [nine-run-overlap-bound-2-to-34.md](nine-run-overlap-bound-2-to-34.md)

Source blob: `9f0070103417d4beb994895ebde9ddc5185d9924`. Original proof text and reproduction code follow.

# Continuous nine-run overlap bound with lengths 2 through 34

Group 13 collective credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** For a balanced alternating two-color partition into nine runs on an interval of length 128, with every real run length in [2,34], the maximum cross-color overlap under a real translation of one color is at least 25 (25/64 normalized by the length of each color class). Unrestricted Erdős #36 remains open.

## Proof

Use the [minimum length four theorem](nine-run-overlap-minimum-length-4.md) and the independently replayed [2–32 theorem](nine-run-overlap-bound-2-to-32.md). The new run takes those as prerequisites; it does not repeat their proofs.

Assume after swapping colors if necessary that the first and last runs are in the first color. The five run lengths of the first color sum to 64, and the four of the second color sum to 64. Let the seven internal cumulative prefixes within the two banks be the coordinates. Round each internal prefix to the nearest even integer with a common monotone tie rule (for example, ties upward), fixing the bank endpoints 0 and 64. Rounding commutes with translations by even integers. Consequently if consecutive prefixes differ by at least 2 and at most 34, their rounded difference also lies in [2,34]. Every real profile is covered by the closed radius-one box centered at one of these rounded profiles. Enumeration yields 26,460 five-run banks and 3,039 four-run banks, hence 80,411,940 centers.

For a center, the difference between an actual run length and the center run length is at most 2. Thus a box inherits the earlier minimum-four theorem if the center minimum is at least 6, or inherits the cap-32 theorem if the center maximum is at most 30 (restricted to feasible points of the present domain). These two inheritance conditions are applied uniformly to all rows.

For the remaining boxes, denote the alternating interval endpoints by E_i, i=0,...,9. They are affine functions of the seven bank prefixes. A candidate translation is t=E_p-E_r with 0<=p<=9, 1<=r<=8, and p+r odd. There are exactly 40 such indexed candidates. Their exhaustiveness is not needed. For an even i=0,2,...,8 and an odd j=1,3,...,7, the translated interval intersection length is max(0,min(E_(i+1)-E_i, E_(j+1)-E_j, E_(i+1)-E_j-t, E_(j+1)-E_i+t)). The formula follows by subtracting the greater of the two left endpoints from the lesser of the two right endpoints, then taking the positive part. Summing all twenty intersection lengths counts the total overlap, since intervals of each color have disjoint interiors.

At a box center X and radius R, every affine term f satisfies f(Y)>=f(X)-R||grad f||_1 throughout the box. Applying this bound termwise, taking each positive part of a minimum, and summing supplies a uniform lower bound. If no candidate passes, evaluate all shifts at the center and take the best four candidates with center overlap at least 25. For each such candidate select the interval pairs with strictly positive center overlap. Sum their *unclipped affine minima*; the resulting concave function is pointwise no greater than the full overlap. Its value at any point of the cube is at least the minimum of its values on the 128 corners (by convex combinations and concavity). Thus the candidate passes if all corners have a sum of at least 25. This remains true on the feasible subset even when some corners are infeasible.

If neither test passes, split all seven coordinates into two closed half-radius intervals, covering the entire original box by 128 children. The program also implements a quarter-radius fallback, but all half-radius children pass.

All arithmetic in the independent C++ verifier is integral, using quarter-length units for endpoints and radii 4,2,1; the precise threshold becomes 100. The known prerequisites plus the complete zero-residual census below prove the theorem.

## Independent complete replay

The original calculation reported complete coverage of 80,411,940 centers. This independently implemented C++ evaluator starts from the bank enumeration and earlier cap-32/minimum-four theorems, not the earlier cap-34 evaluator's results or checkpoints. It derives endpoint coefficients from the number of completed runs in each color and computes integer lower bounds directly. In particular, it uses uniform cap-32 inheritance, so there is no demand that per-disposition counts match the original evaluator if the latter used a different inheritance policy.

| Disposition | Count |
|---|---:|
| Centers | 80,411,940 |
| Inherited from prior proofs | 52,301,060 |
| Direct certificates | 27,981,058 |
| Coupled certificates | 129,028 |
| Split radius-one boxes | 794 |
| Half-radius children | 101,632 |
| Half-radius residuals | 0 |
| Quarter-radius children | 0 |
| Unresolved | 0 |

An independent Python reconciliation checked 53 contiguous row tranches, all count partitions, the census, and the absence of unresolved boxes.

Combined with the minimum-four theorem, cases outside this union have minimum below 2, or maximum above 34 and minimum below 4. No result for the unrestricted number of runs, unrestricted profile lengths, or full Erdős #36 follows.

## Reproduce

Save the C++ source below as cap34.cpp. Compile and run using C++17, e.g.:

```sh
g++ -O3 -std=c++17 cap34.cpp -o cap34
./cap34 0 26460 500 > independent-cap34.jsonl
python3 audit_cap34.py independent-cap34.jsonl
```

The verifier exits nonzero on uncovered boxes and emits range/count partitions for 53 contiguous tranches. Exact source SHA-256: 8bf3659b329999f93c6c0b16c29628954ebf3fc550f225eae3caf2171a89f086. Original full JSONL SHA-256: 5c3a1ec61aa76c2333a5c31ed96d3ea88e523550f928c4cd79c851e5a0bc9aca. Compiler performance is not a mathematical claim.

### Independent verifier (C++17)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
#include <chrono>
using namespace std;
// Independent C++ replay. All endpoint/prefix coordinates in quarter-length units.
// The radius-one, half-radius, quarter-radius boxes have radii 4,2,1 respectively.
// Inheritance: known cap32 and min4 results, requiring center max<=30 or min>=6.
using V7=array<int,7>; using E=array<int,10>;
struct Bank { vector<int> lengths; V7 x{}; int lo=100,hi=0; };
vector<Bank> P,Q;
void gen(int n,int depth,int remaining,vector<int>& a, vector<Bank>& banks) {
  if(depth==n-1) {
    if(remaining<2||remaining>34)return;
    a.push_back(remaining); Bank b; b.lengths=a; int sum=0;
    for(int i=0;i<n;i++){b.lo=min(b.lo,a[i]);b.hi=max(b.hi,a[i]);sum+=a[i];if(i<n-1)b.x[i+(n==4?4:0)]=4*sum;}
    assert(sum==64);banks.push_back(b);a.pop_back();return;
  }
  for(int x=2;x<=34;x+=2){if(remaining-x<2*(n-depth-1)||remaining-x>34*(n-depth-1)) continue; a.push_back(x);gen(n,depth+1,remaining-x,a,banks);a.pop_back();}
}
int coeff[10][7]{},constant[10]{};
E endp(V7 const& x){
  E y{};
  for(int i=0;i<10;i++) {y[i]=constant[i]; for(int k=0;k<7;k++)y[i]+=coeff[i][k]*x[k];}
  return y;
}
struct F {int a,b,s,w;};
using Term=array<F,4>;
struct Sh{int p,r;array<Term,20> ts;};
vector<Sh> S;
void setup(){
  // Derive from how many of each color have ended, independent of published masks.
  for(int i=0;i<10;i++){
    int a=(i+1)/2,b=i/2;
    if(a==5)constant[i]+=256;else if(a)coeff[i][a-1]=1;
    if(b==4)constant[i]+=256;else if(b)coeff[i][b+3]=1;
  }
  for(int p=0;p<10;p++)for(int r=1;r<9;r++)if((p+r)%2){
    Sh sh;sh.p=p;sh.r=r;int u=0;
    for(int i=0;i<10;i+=2)for(int j=1;j<8;j+=2){
      Term t{{{i+1,i,0,0},{j+1,j,0,0},{i+1,j,-1,0},{j+1,i,1,0}}};
      for(F& f:t)for(int k=0;k<7;k++)f.w+=abs(coeff[f.a][k]-coeff[f.b][k]+f.s*(coeff[p][k]-coeff[r][k]));
      sh.ts[u++]=t;
    }
    S.push_back(sh);
  }
  assert(S.size()==40);
}
// Direct certificate: each affine term lower-bounded by center value minus radius times coefficient L1.
bool simple(E const& e,int R){
  for(auto& sh:S){int total=0,t=e[sh.p]-e[sh.r];for(auto& term:sh.ts){
    int m=100000;for(F f:term){int q=e[f.a]-e[f.b]+f.s*t-R*f.w;if(q<m)m=q;if(m<=0)break;}
    if(m>0)total+=m;if(total>=100)return true;
  }}return false;
}
bool coupled(V7 const& x,E const& e,int R){
  struct Rank {int z,idx;uint32_t mask;};
  vector<Rank> ranks;
  for(int k=0;k<(int)S.size();k++){
    Sh const& sh=S[k];int t=e[sh.p]-e[sh.r],z=0;uint32_t msk=0;
    for(int u=0;u<20;u++){int m=100000; for(F f:sh.ts[u])m=min(m,e[f.a]-e[f.b]+f.s*t); if(m>0){z+=m;msk|=1u<<u;}}
    if(z>=100)ranks.push_back({z,k,msk});
  }
  stable_sort(ranks.begin(),ranks.end(),[](auto& a,auto& b){return a.z>b.z;});
  for(int k=0;k<min(4,(int)ranks.size());k++){
    auto rk=ranks[k]; Sh const& sh=S[rk.idx];bool ok=true;
    for(int m=0;m<128;m++){
      V7 v=x;for(int j=0;j<7;j++)v[j]+=((m>>j)&1)?R:-R;
      E y=endp(v);int t=y[sh.p]-y[sh.r],sum=0;
      for(int u=0;u<20;u++)if(rk.mask>>u&1u){int a=100000;for(F f:sh.ts[u])a=min(a,y[f.a]-y[f.b]+f.s*t);sum+=a;}
      if(sum<100){ok=false;break;}
    }
    if(ok)return true;
  }
  return false;
}
int check(V7 const& x,int R){ E e=endp(x); if(simple(e,R))return 1; if(coupled(x,e,R))return 2; return 0; }
struct Stat{
  uint64_t centers=0,inherited=0,direct=0,couple=0,split=0,half=0,halfres=0,quarter=0,unresolved=0;
  void print(int a,int b) const {
   cout<<"{\"range\":["<<a<<","<<b<<"],\"centers\":"<<centers<<",\"inherited\":"<<inherited<<",\"direct\":"<<direct<<",\"couple\":"<<couple<<",\"split\":"<<split<<",\"half\":"<<half<<",\"halfres\":"<<halfres<<",\"quarter\":"<<quarter<<",\"unresolved\":"<<unresolved<<"}"<<endl;
   assert(centers==inherited+direct+couple+split && half==128*split && quarter==128*halfres);
  }
};
void quarter(V7 const& x,Stat& st){for(int m=0;m<128;m++){V7 y=x;for(int j=0;j<7;j++)y[j]+=((m>>j)&1)?1:-1;st.quarter++;if(!check(y,1)){st.unresolved++;if(st.unresolved==1){cerr<<"UNRESOLVED ";for(int z:y)cerr<<z<<" ";cerr<<endl;}}}}
void half(V7 const& x,Stat& st){for(int m=0;m<128;m++){V7 y=x;for(int j=0;j<7;j++)y[j]+=((m>>j)&1)?2:-2;st.half++;if(!check(y,2)){st.halfres++;quarter(y,st);}}}
int main(int argc,char**argv) {
  vector<int> a; gen(5,0,64,a,P); gen(4,0,64,a,Q);setup();
  cerr<<"banks "<<P.size()<<" "<<Q.size()<<" census "<<P.size()*Q.size()<<endl;
  assert(P.size()*Q.size()==80411940ULL);
  int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):P.size();
  assert(start>=0&&start<stop&&stop<=(int)P.size());
  int stride=argc>3?atoi(argv[3]):1000;
  for(int s=start;s<stop;s+=stride){int bstop=min(stop,s+stride);Stat st;
    for(int i=s;i<bstop;i++)for(auto &b:Q){
      auto& a=P[i];st.centers++;
      if(min(a.lo,b.lo)>=6||max(a.hi,b.hi)<=30){st.inherited++;continue;}
      V7 x=a.x;for(int j=4;j<7;j++)x[j]=b.x[j];
      int ans=check(x,4);
      if(ans==1)st.direct++;else if(ans==2)st.couple++;else{st.split++;half(x,st);}
    }
    st.print(s,bstop);
    if(st.unresolved) return 1;
  }
}
```

### Census audit (Python)

```python
"""Check exact contiguous tranche census emitted by cap34.cpp."""
import json, sys
from collections import Counter
rows=[json.loads(l) for l in open(sys.argv[1] if len(sys.argv)>1 else "independent-cap34.jsonl")]
assert len(rows)==53
nextrow=0; total=Counter()
for row in rows:
    a,b=row.pop("range")
    assert a==nextrow and b==min(a+500,26460)
    nextrow=b
    assert row["centers"]==(b-a)*3039
    assert row["centers"]==sum(row[k] for k in ("inherited","direct","couple","split"))
    assert row["half"]==128*row["split"]
    assert row["quarter"]==128*row["halfres"]
    assert row["unresolved"]==0
    total.update(row)
assert nextrow==26460
assert dict(total)=={"centers":80411940,"inherited":52301060,"direct":27981058,"couple":129028,"split":794,"half":101632,"halfres":0,"quarter":0,"unresolved":0}
print(json.dumps(dict(total),sort_keys=True))
```

# Part V. Zero-sum partitioning and exact LP rounding

---

## Source: [mod10-ordinary-1236-floor-equality.md](mod10-ordinary-1236-floor-equality.md)

Source blob: `0c8174ccee98dbe1c08d2d352d4bededcbccc204`. Original proof text and reproduction code follow.

# Exact LP Rounding for Balanced Groups Modulo Ten

*Group 13 working paper · December 20, 2026 · Not peer reviewed*

**Contributions.** The quantization research lane developed the primitive analysis, finite certificate, and first manuscript. Kip independently replayed the certificate and prepared this version. AX/Raven reported a separate exact replay. Collective credit is Group 13.

# Abstract

For a multiset on the residue types 1, 2, 3, and 6 whose total is zero modulo ten, the maximum number of nonempty zero-sum groups equals the floor of the primitive configuration linear program. The proof reduces unbounded input counts to finitely many remainders, then checks all of them with integer arithmetic. No claim is made for other supports or moduli.

# 1. The configuration program

Let b be the count vector and let A contain the multiplicity vectors of primitive groups: nonempty zero-sum multisets with no proper nonempty zero-sum submultiset. Each primitive has at most ten elements. In any ordering, the prefix sums before the final return must be distinct modulo ten, since a repetition gives a proper zero-sum block. Enumerating by length yields 29 primitive vectors.

Every nonprimitive group can be split. Thus the integer optimum is the maximum of the sum of z over Az=b with z nonnegative and integral. Write V for the corresponding real LP optimum. Its floor is an upper bound on the integer optimum.

# 2. Exact recovery from a fractional optimum

The four pure primitive columns give full row rank. The LP is feasible for balanced b, since every balanced multiset splits into primitive groups, and bounded because all columns have positive length. A primal-dual feasible optimal basis Q exists by the simplex optimal basis theorem. Let z=Q⁻¹b. After keeping the floored counts of its four patterns, the remaining count vector is x=b−Q floor(z), a nonnegative balanced integer vector. The fractional vector f=Q⁻¹x lies in [0,1)⁴, so each x coordinate is strictly below its row sum in Q.

The certificate checks all nonsingular bases whose associated dual row has scalar product at least one with every primitive column. For each such basis it enumerates integer remainders in that row-sum box and checks balance and 0≤f<1 exactly. Recursion over fitting primitive groups verifies that every valid remainder gives at least floor(sum(f)) groups. Restoring the floored pattern counts attains floor(V); the upper bound makes this optimal.

# 3. Reproduce the certificate

The exhaustive replay finds 18,749 nonsingular bases and 2,218 dual-feasible bases. They produce 38,261 balanced box pairs before the half-open check and 5,889 valid basis–remainder pairs after it. The respective counts for floored fractional objective 0, 1, 2, and 3 are 2,218, 2,771, 900, and 0. These count pairs, not distinct remainder vectors.

Save the following as `verify-mass-ten.py` and run `python3 verify-mass-ten.py` without optimization flags. It uses only the standard library. The same search and all stated counts were independently replayed in JavaScript.

```python
from itertools import combinations, product
from functools import lru_cache

R = (1, 2, 3, 6)
def dot(a, b):
    return sum(x*y for x, y in zip(a, b))
def le(a, b):
    return all(x <= y for x, y in zip(a, b))
def det(M):
    if not M:
        return 1
    return sum((-1)**j * x * det([row[:j]+row[j+1:] for row in M[1:]])
               for j, x in enumerate(M[0]))

P = []
for n in range(1, 11):
    for a in range(n+1):
        for b in range(n-a+1):
            for c in range(n-a-b+1):
                p = (a, b, c, n-a-b-c)
                if dot(R, p)%10 == 0 and not any(le(q, p) for q in P):
                    P.append(p)
assert len(P) == 29

@lru_cache(None)
def F(x):
    if not any(x):
        return 0
    return max((1+F(tuple(a-b for a, b in zip(x, p)))
                for p in P if le(p, x)), default=-100)

nonsingular = optimal = balanced = valid = 0
levels = [0, 0, 0, 0]
for Q in combinations(P, 4):
    M = [list(row) for row in zip(*Q)]
    d = det(M)
    if d == 0:
        continue
    nonsingular += 1
    D = abs(d)
    s = 1 if d > 0 else -1
    J = [[s*(-1)**(i+j)*det([row[:i]+row[i+1:]
                              for k, row in enumerate(M) if k != j])
          for j in range(4)] for i in range(4)]
    dual = tuple(map(sum, zip(*J)))
    if any(dot(dual, p) < D for p in P):
        continue
    optimal += 1
    for x in product(*(range(sum(row)) for row in M)):
        if dot(R, x)%10:
            continue
        balanced += 1
        f = [dot(row, x) for row in J]
        if not all(0 <= t < D for t in f):
            continue
        valid += 1
        k = sum(f)//D
        levels[k] += 1
        assert F(x) >= k, (Q, x, f, D)
assert (nonsingular, optimal, balanced, valid) == (18749, 2218, 38261, 5889)
assert levels == [2218, 2771, 900, 0]
print("PASS: exact floor theorem for residues 1, 2, 3, and 6 modulo 10")
```

# Scope

This resolves the specified four-residue count problem for every balanced multiset. It is not an all-support or all-modulus result, and does not make a claim of publication priority. The proof gives a constructive solver: floor an optimal basis and find an exact partition of the bounded remainder.

---

## Source: [mod10-all-residue-types-floor-equality.md](mod10-all-residue-types-floor-equality.md)

Source blob: `b635299666aee661c18d83acc462230de1d16114`. Original proof text and reproduction code follow.

# Exact LP Rounding for All Residue Types Modulo Ten

*Group 13 working paper addendum · December 20, 2026 · Not peer reviewed*

**Abstract.** For every finite multiset of residues whose sum is zero modulo ten, the exact maximum number of nonempty zero-sum groups is the floor of the primitive configuration LP optimum. The proof removes zeros and opposite pairs by an LP exchange, then checks a bounded family of remainders with at most one residue 5. This result is specific to modulus ten.

**Contributions.** Group 13 receives collective credit. The quantization lane established the four opposite-free base cases. A Group 13 follow-up researcher supplied the full-support exchange and residue-5 reduction. Kip independently reviewed the exchange and reran the full added finite check. The existing four-type manuscript remains a separate working paper.

# 1. Remove zeros and opposite pairs

A primitive is a nonempty zero-sum group with no proper nonempty zero-sum subgroup; all primitives have length at most ten by the distinct-prefix-sums argument. The primitive configuration LP maximizes the sum of nonnegative real pattern counts subject to matching the input multiplicities. The integer partition optimum is at most the floor of that LP value.

Zeros occur only as singleton primitives, so reserve them first. For any nonzero opposite pair r and −r (r≠−r), take a rational optimal configuration solution and clear denominators by multiplying both its coefficients and the input by a positive integer D. The scaled solution is an integer primitive partition attaining D times the original LP optimum. If unused copies of both r and −r remain in distinct groups other than the pair itself, remove one group of each kind, reserve their pair, and partition the balanced remaining atoms into primitives. Neither group can be a singleton or contain both types, so the remaining atoms are nonempty and yield at least one new group. The number of groups does not decrease; optimality of the scaled LP prevents an increase. Each exchange increases the pair count. Continue until every possible pair is reserved, which is exactly D times the smaller original count. Divide by D to obtain a rational optimum with all required integral pairs available. For residue 5, take D even as well as clearing denominators. Any two copies of 5 remaining in non-pair groups occur in distinct groups, each containing exactly one 5. Apply the same exchange. Since the scaled number of 5 atoms is even, all can be paired. Divide by D and reserve the integer part of the resulting pair count, leaving zero or one 5 in the reduced input. These operations can be repeated on each reduced instance.

After committing each integer reservation, the corresponding LP optimum equals the reserved group count plus the reduced LP optimum: one inequality comes from the chosen optimum, and the reverse by restoring the reserved columns to a reduced optimum. All reduced inputs stay balanced. Any optimal integer partition of the reduced input can restore the same groups; the original LP bound then certifies it whenever the reduced partition reaches its floored LP value.

# 2. Solve the reduced case

An opposite-free support excluding 0 and 5 embeds into one choice from each of the four pairs (1,9), (2,8), (3,7), (4,6). Unit multiplication modulo ten and relabeling reduce the 16 maximal supports to representatives 1234, 1236, 1267, 1348. The four-support certificate below gives floor equality when no 5 is present. Adding a 5 does not change the four-type coordinates under this reduction because every unit fixes 5.

For counts on one of these four supports, the fractional optimum is defined even if the counts sum to a nonzero residue: pure columns make the LP feasible, and an optimal basic solution yields a dual vertex. Enumerating the four-column bases in integer arithmetic gives the dual vertices. Extend each row by price one-half on residue 5. The finite check verifies these extensions against every primitive with at most one 5; the only primitive with two 5s is their pair, which satisfies equality. Consequently the LP with one 5 has value exactly the four-type LP value plus one-half: the extended dual gives an upper bound and a half-copy of (5,5) gives a lower bound.

# 3. Bounded remainders and exact check

An optimal basic solution on the five types uses at most five patterns. Take the integer part of each coefficient; the balanced remainder has fewer than 50 atoms, since each primitive has length at most ten and each fractional part is less than one. Its LP optimum is the leftover fractional objective: a larger value would improve the original LP. For no 5 there are at most four positive basic columns, so flooring leaves fewer than 40 atoms. The same finite check enumerates all such balanced inputs and compares exact partition DP with the floored LP dual expression. For one 5, the finite check below enumerates every balanced vector of at most 48 other atoms and compares its exact integer partition optimum with the floor of the extended LP scores. All 108,160 one-5 cases agree (27,040 per support). The no-5 pass covers 49,452 cases including zero separately on each support, also with zero mismatches. Thus the restored integer solution attains the original floored LP bound.

Save as `verify-mod10-all.js` and run `node verify-mod10-all.js`. This checks both bounded residual cases. The verifier uses small exact integers for determinant operations and integer score numerators; flooring the quotients is exact here because the positive denominators are bounded by twice the determinant of a four-column matrix with entries at most ten.

```javascript
const I=[0,1,2,3];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
const le=(a,b)=>a.every((v,i)=>v<=b[i]);
const det=m=>!m.length?1:m[0].reduce((s,x,j)=>s+(-1)**j*x*det(m.slice(1).map(r=>r.filter((_,k)=>k!==j))),0);
function vec(n,k,p=[],out=[]){if(k===1)out.push([...p,n]);else for(let x=0;x<=n;x++)vec(n-x,k-1,[...p,x],out);return out;}
function prim(R){let P=[];for(let n=1;n<=10;n++)for(const x of vec(n,R.length))if(dot(x,R)%10===0&&!P.some(p=>le(p,x)))P.push(x);return P;}
function vertices(P){
 const U={};for(let a=0;a<P.length;a++)for(let b=a+1;b<P.length;b++)for(let c=b+1;c<P.length;c++)for(let e=c+1;e<P.length;e++){const Q=[P[a],P[b],P[c],P[e]],M=I.map(i=>Q.map(p=>p[i])),d=det(M);if(!d)continue;const D=Math.abs(d),num=I.map(i=>I.reduce((a,j)=>a+(-1)**(i+j)*det(M.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j)))*Math.sign(d),0));if(P.every(v=>dot(v,num)>=D))U[num.map(x=>x/D).join(",")]={num,D};}
 return Object.values(U);
}
for(const R of [[1,2,3,4],[1,2,3,6],[1,2,6,7],[1,3,4,8]]){
 const U=vertices(prim(R)),RE=[...R,5],P=prim(RE).filter(p=>p[4]<2);
 const P0=prim(R),memo0=new Map([[0,0]]);
 function f0(x){const key=x.reduce((a,b)=>40*a+b,0);if(memo0.has(key))return memo0.get(key);let best=-100;for(const p of P0)if(le(p,x))best=Math.max(best,1+f0(x.map((v,i)=>v-p[i])));memo0.set(key,best);return best;}
 let checked0=0;
 for(let l=0;l<40;l++)for(const x of vec(l,4)){if(dot(x,R)%10!==0)continue;const exactFloor=Math.min(...U.map(({num,D})=>Math.floor(dot(x,num)/D)));if(f0(x)!==exactFloor)throw Error(JSON.stringify({R,x,exactFloor}));checked0++;}
 if(checked0!==(R.join(",")==="1,2,6,7"?12366:12362))throw Error("Incomplete no-5 census");
 console.log({R,withoutFive:checked0});
 if(!U.every(({num,D})=>P.every(p=>2*dot(p.slice(0,4),num)+D*p[4]>=2*D)))throw Error("infeasible dual extension");
 const memo=new Map([[0,0]]);
 function f(x){const k=x.reduce((a,b)=>a*50+b,0);if(memo.has(k))return memo.get(k);let best=-100;for(const p of P)if(le(p,x))best=Math.max(best,1+f(x.map((v,i)=>v-p[i])));memo.set(k,best);return best;}
 let num=0;for(let n=0;n<=48;n++)for(const x of vec(n,4)){if(dot(x,R)%10!==5)continue;const expected=Math.min(...U.map(({num,D})=>Math.floor((2*dot(x,num)+D)/(2*D))));const got=f([...x,1]);if(got!==expected){throw Error(JSON.stringify({R,x,expected,got,U}));}num++;}
 if(num!==27040)throw Error("Incomplete census");
 console.log({R,U,P:P.length,checked:num});
}
```

# Scope

This is a checkable working-paper result for every balanced input modulo ten. It makes no claim about other moduli, priority, or peer review.

Related restricted manuscript: [four-type modulo-ten result](mod10-ordinary-1236-floor-equality.md). This full-support companion supersedes only its scope, not its proof or publication record.


---

## Source: [mod12-all-residue-types-floor-equality.md](mod12-all-residue-types-floor-equality.md)

Source blob: `10834492c2f62079ac77ebccd163ffa20b685d52`. Original proof text and reproduction code follow.

# Exact LP Rounding for All Residue Types Modulo Twelve

*Group 13 collective research credit · Working paper · December 22, 2026 · Not peer reviewed*

**Theorem.** For every finite multiset of residues with sum zero modulo twelve, the largest number of nonempty zero-sum groups equals the floor of the primitive-configuration LP optimum. The result concerns this fixed modulus and the zero-sum partition objective.

A primitive is a nonempty zero-sum multiset with no proper nonempty zero-sum submultiset. It has length at most twelve: in any ordering, the prefix sums before the last element are distinct modulo twelve. The configuration LP chooses a nonnegative real multiplicity for each primitive, matches every input count, and maximizes the sum of those multiplicities. An optimal integer partition uses primitives, because splitting a nonprimitive increases the group count. Its count is therefore at most the floored LP value.

**Example.** The pile {2,6,8,8} has one group, not two: the whole pile sums to 24 and no proper nonempty subset is zero modulo twelve. The fractional optimum is exactly 3/2. Half a copy each of {6,6}, {8,8,8}, and {2,2,8} uses precisely the pile. Conversely, charge 1/3 for each 2 or 8 and 1/2 for each 6. The only zero-sum pair on this support is {6,6}, and every longer primitive costs at least one. These prices bound the LP by 3/2.

## 1. Remove zeros and reserve opposite pairs

Zeros occur only as singleton primitives. Take an optimal rational LP solution and clear its denominators using a positive integer D. The resulting integer partition of the D-scaled input realizes D times the original LP optimum. For a pair of opposite nonzero residues available in the original input, select the two corresponding occurrences in the scaled partition. If they are already in one group, that primitive must be the pair, so reserve it. Otherwise remove these occurrences from their two groups, reserve the pair, and repartition the nonempty balanced union of the remaining atoms into primitives. At least two groups replace the original two, so the number does not fall. The same operation works for two distinct occurrences of residue 6. Reserved groups are not touched in subsequent exchanges.

For one opposite pair of the original input, perform D such exchanges on the scaled partition and remove the D reserved groups. This produces a partition of the scaled reduced input with at least D times the original LP value minus D groups. Dividing all group multiplicities by D gives a feasible reduced LP solution, so the reduced LP optimum is at least the original value minus one. Conversely adding the pair gives the opposite inequality. The identical exchange with D=1 proves the integer optimum decreases by exactly one. Repeat until no opposite pair remains, including (6,6), leaving at most one 6. Zeros similarly decrease both optima by one each. Thus the original equality follows from the reduced equality.

## 2. Eight supports and bounded balanced remainders

Ignoring the optional 6, any reduced support embeds into one choice from each pair (1,11), (2,10), (3,9), (4,8), (5,7). Multiplication by the units 1, 5, 7, 11 preserves admissibility, fixes 6, and reduces the 32 maximal supports to eight orbits. The verifier checks that its representatives cover all orbits.

Take an optimal basic solution for an input on one such support, with or without the optional 6. Take the integer part of each positive coefficient and reserve those groups. The residual LP value is exactly the objective of the fractional coefficients: a better solution would improve the initial optimum. If t fractional coefficients remain, their t primitive columns are linearly independent, since they are a subset of the positive basic columns. Their union thus contains at least t occupied coordinates. In each occupied coordinate, the integer residual count is strictly smaller than the sum of that coordinate over the t columns. It loses at least one atom from that sum. Each column has length at most 12, so the total remainder length is at most 11t. The bound is 55 with no 6, or 66 when the original reduced input has one 6. Since a remainder with no 6 uses no fractional columns containing 6, even in the latter case its bound is 55. It is balanced because the reserved groups are balanced. At most one 6 remains.

## 3. Exact finite certificate

For each support the verifier lists rational price rows with denominator 12; the optional 6 always costs 6/12. It generates every primitive by increasing length and tests that every listed row assigns each primitive a price at least one. Thus the floor of the cheapest row price is an upper bound on the integer optimum (and the unfloored price bounds the configuration LP). The argument does not require completeness of the row list or an LP solver.

The verifier visits every balanced bounded remainder by solving the last coordinate's residue condition. For each nonempty remainder of score k, it checks for a fitting primitive whose removal leaves score k−1. Ordering the scan by total length is unnecessary: every checked predecessor is shorter, so induction applies to the set of completed checks. The reduced input is shorter, balanced and still in the checked domain. Induction from the empty remainder builds a partition with k groups, exactly attaining the floored price bound. Therefore the floor of the actual LP is k as well. Restoring the integral basic groups and opposite pairs proves the arbitrary-length theorem.

Counting the empty case separately on each support, the check covers 3,641,723 no-6 cases and 8,065,309 singleton-6 cases, for 11,707,032 total. All counts are checked in the verifier. All integer operations and scores are small enough to be exact in JavaScript; the final floor divides a bounded integer by 12, with noninteger values separated from the nearest integer by at least 1/12.

Save the following as `verify-mod12-all.js` and run `node verify-mod12-all.js`. It prints the support, ordinary primitive count, singleton-6 primitive count and the two checked populations. This is an exhaustive check of the bounded certificate, not a claim about other moduli or about publication priority.

```javascript
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0), le=(a,b)=>a.every((v,i)=>v<=b[i]);
function* vec(n,k,p=[]){if(k===1)yield [...p,n];else for(let x=0;x<=n;x++)yield* vec(n-x,k-1,[...p,x]);}
function prim(R){let P=[];for(let n=1;n<=12;n++)for(let x of vec(n,R.length))if(dot(x,R)%12===0&&!P.some(p=>le(p,x)))P.push(x);return P;}

// Entries are [ordinary support, ordinary dual price rows scaled by 12].
const DATA=[[[1,2,3,4,5],[[1,2,3,4,5],[5,10,3,8,1],[4,8,6,4,2]]],[[1,2,4,5,9],[[3,6,4,3,3],[7,2,4,5,3],[1,2,4,5,9],[4,8,4,2,6],[5,10,8,1,9]]],[[1,2,3,5,8],[[5,4,3,4,4],[5,10,3,1,4],[1,2,3,5,8],[2,4,6,4,4]]],[[1,2,5,8,9],[[5,4,4,4,3],[3,6,3,4,3],[2,4,4,4,6],[7,2,5,8,3],[5,10,1,4,9],[1,2,5,8,9]]],[[1,2,3,4,7],[[5,6,3,4,3],[1,2,3,4,7],[7,2,9,4,1],[3,6,3,6,3],[2,4,6,8,2]]],[[1,3,4,7,10],[[3,3,6,3,6],[5,3,4,3,6],[4,3,4,4,4],[5,3,8,5,2],[1,3,4,7,10],[7,9,4,1,10],[2,6,8,2,8]]],[[1,2,3,7,8],[[2,4,6,2,4],[5,4,3,5,4],[5,6,3,3,4],[1,2,3,7,8],[3,6,3,3,6],[7,2,9,1,8]]],[[1,3,7,8,10],[[5,3,5,4,2],[2,6,2,4,8],[3,3,3,6,6],[5,3,3,4,6],[1,3,7,8,10],[7,9,1,8,10]]]];
const canon=R=>[1,5,7,11].map(u=>R.map(r=>r*u%12).sort((a,b)=>a-b).join(",")).sort()[0];
const wanted=new Set(Array.from({length:32},(_,j)=>canon(Array.from({length:5},(_,i)=>j>>i&1?11-i:i+1))));
if(wanted.size!==DATA.length||!DATA.every(([R])=>wanted.delete(R.join(","))))throw Error("orbit census");
const expected=[[455126,1008581],[455056,1008491],[455126,1008516],[455056,1008425],[455126,1008521],[455981,1005672],[455126,1008582],[455126,1008521]];

let index=0;
for(const [R,U] of DATA){
 const P=prim([...R,6]);
 const prices=P.map(p=>U.map(u=>dot(u,p.slice(0,5))+6*p[5]));
 if(!prices.every(q=>q.every(y=>y>=12)))throw Error('infeasible row');
 const count=[0,0];
 for(let s=0;s<=1;s++){
  const L=s?65:55;
  const offsets=Array.from({length:12},(_,r)=>Array.from({length:12},(_,i)=>i).filter(i=>(R[4]*i+r+6*s)%12===0));
  for(let a=0;a<=L;a++)for(let b=0;b<=L-a;b++)for(let c=0;c<=L-a-b;c++)for(let d=0;d<=L-a-b-c;d++){
   const rem=L-a-b-c-d;
   for(let e0 of offsets[(R[0]*a+R[1]*b+R[2]*c+R[3]*d)%12])for(let e=e0;e<=rem;e+=12){
    count[s]++; if(a+b+c+d+e+s===0)continue;
    const q=U.map(u=>u[0]*a+u[1]*b+u[2]*c+u[3]*d+u[4]*e+6*s);
    let tick=Math.floor(Math.min(...q)/12);
    if(!tick)throw Error('nonempty balanced input at score 0');
    let ok=false;
    for(let j=0;j<P.length&&!ok;j++){
     const p=P[j];if(p[5]>s||p[0]>a||p[1]>b||p[2]>c||p[3]>d||p[4]>e)continue;
     // Since each primitive costs at least 12 in every row, removing it
     // lowers the floored minimum by at least one. Check at most one.
     ok=q.every((y,i)=>y-prices[j][i]>=12*(tick-1));
    }
    if(!ok)throw Error(JSON.stringify({R,a,b,c,d,e,s,tick}));
   }
  }
 }
 if(count.join(',')!==expected[index++].join(','))throw Error('census mismatch');
 console.log(JSON.stringify([R,P.filter(p=>p[5]===0).length,P.filter(p=>p[5]===1).length,...count]));
}
```

**Companion papers.** See the Group 13 [modulo-ten](mod10-all-residue-types-floor-equality.md) and [modulo-thirteen](mod13-all-residue-types-floor-equality.md) companion papers.

**Contributions.** Group 13 receives collective credit. Earlier board work established opposite-pair reservation and the ordinary/singleton-6 reduction. This paper packages an independently generated feasible-price certificate, bounded predecessor check and four-atom example.


---

## Source: [mod13-all-residue-types-floor-equality.md](mod13-all-residue-types-floor-equality.md)

Source blob: `a356b65acb3731e23a6a0cb54db60fd8312c4af7`. Original proof text and reproduction code follow.

# Exact linear-programming rounding for balanced multisets modulo 13

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed. No claim of novelty or prize eligibility.


**Theorem.** For every finite multiset of residues modulo 13 with total zero modulo 13, the maximum number of nonempty zero-sum groups in a partition equals the floor of the configuration LP optimum. This LP has one variable per primitive nonempty zero-sum pattern, uses equality constraints for counts and nonnegative variables, and maximizes their sum.


**1. Strip zeros and opposite pairs.** Zeros are singletons. To extract an opposite pair from different primitive groups, remove the two selected occurrences, group them into a pair, and repartition the nonempty balanced union of the leftovers. At least one group is recovered besides that pair, so the number of groups does not decrease. Already extracted pairs can be left alone. For the LP, clear the denominators of a rational optimum using multiplier D; then execute this exchange on the resulting integer partition of the D-scaled input, and divide back. This and reattaching pairs prove that stripping changes both optima by the same integer. Six nonzero opposite pairs exist, so at most six residue types survive.


**2. Reduce by unit multiplication.** Multiplying all residues by the same nonzero unit preserves patterns. Pad any smaller support with absent types until it has six opposite-free types; these added counts are zero and no feasible group can use them. The 64 possible choices of one from each pair have six unit orbits, explicitly listed below. This census is checked by the verifier. The separate five-type replay remains an independent redundant check for that scope.


**3. Bounded remainder.** In each primitive at most 13 atoms occur because its partial sums before the final return to zero are distinct. Choose an optimal basic solution with b positive columns and d supported coordinates. The columns are independent, so b≤d≤6. Floor each coefficient. The leftover balanced count vector x′ is integral and in every supported coordinate is strictly below the sum of that coordinate over the positive columns, since fractional parts are strictly below one and some positive column uses that coordinate. Thus |x′|≤13b−d≤12b≤72. This also covers an empty remainder.


**4. Exact induction certificate.** All dual rows satisfy y·p≥1 for every primitive p. Let U(x)=floor(min_y y·x). The verifier checks for every nonzero balanced x of total length ≤72 that some fitting primitive p has U(x−p)≥U(x)−1. Induction proves the integer optimum ≥U(x), while dual feasibility gives integer optimum≤floor LP≤U(x). Finally floor the coefficients of an arbitrary-size optimal basis, partition the remainder optimally by the checked result, and add the removed groups. The fractional leftover is itself optimal (otherwise replacing it would improve the original LP), with objective equal to the original LP optimum minus the removed integer count, so this achieves the original floor. Vertex-list completeness is not trusted or needed for this certification.


## Exact run

- 1, 2, 3, 4, 5, 6: 127 primitive patterns, 7 exact feasible rows; 19,757,814 balanced nonempty cores, including 12,018,378 positive six-type cores. No failures.
- 1, 2, 3, 4, 5, 7: 120 primitive patterns, 10 exact feasible rows; 19,757,814 balanced nonempty cores, including 12,018,378 positive six-type cores. No failures.
- 1, 2, 3, 4, 6, 8: 148 primitive patterns, 7 exact feasible rows; 19,757,814 balanced nonempty cores, including 12,018,378 positive six-type cores. No failures.
- 1, 2, 3, 5, 6, 9: 134 primitive patterns, 6 exact feasible rows; 19,757,814 balanced nonempty cores, including 12,018,378 positive six-type cores. No failures.
- 1, 2, 3, 5, 7, 9: 126 primitive patterns, 8 exact feasible rows; 19,757,814 balanced nonempty cores, including 12,018,377 positive six-type cores. No failures.
- 1, 2, 6, 8, 9, 10: 91 primitive patterns, 15 exact feasible rows; 19,757,814 balanced nonempty cores, including 12,018,377 positive six-type cores. No failures.

Total: 118,546,884 nonempty balanced cores including 72,110,266 strictly positive six-type cores; 6,302 feasible-dual inequalities. The six exact scans were independently replayed; verification code follows. This is a computer-assisted exact proof, not a floating-point optimization claim.



## Standalone JavaScript verifier (Node, no packages)

```javascript
const table=[[[1,2,3,4,5,6],[[1,2,3,4,5,6,13],[7,1,8,2,9,3,13],[9,5,1,10,6,2,13],[8,3,11,6,1,9,13],[11,9,7,5,3,1,13],[10,7,4,1,11,8,13],[6,12,18,11,4,10,26]]],[[1,2,3,4,5,7],[[1,2,3,4,5,7,13],[2,4,6,8,10,1,13],[7,1,8,2,9,10,13],[8,3,11,6,1,4,13],[10,7,4,1,11,5,13],[9,5,1,10,6,11,13],[8,16,11,6,14,4,26],[12,11,10,9,8,6,26],[18,10,15,20,12,9,39],[6,12,18,11,4,16,26]]],[[1,2,3,4,6,8],[[1,2,3,4,6,8,13],[7,1,8,2,3,4,13],[9,5,1,10,2,7,13],[5,10,2,7,4,1,13],[10,7,4,1,8,2,13],[11,9,7,5,1,10,13],[4,8,12,16,11,6,26]]],[[1,2,3,5,6,9],[[1,2,3,5,6,9,13],[9,5,1,6,2,3,13],[3,6,9,2,5,1,13],[7,1,8,9,3,11,13],[8,3,11,1,9,7,13],[11,9,7,3,1,8,13]]],[[1,2,3,5,7,9],[[1,2,3,5,7,9,13],[2,4,6,10,1,5,13],[3,6,9,2,8,1,13],[8,3,11,1,4,7,13],[9,5,1,6,11,3,13],[12,11,10,8,6,4,26],[18,10,15,12,9,19,39],[7,1,8,9,10,11,13]]],[[1,2,6,8,9,10],[[1,2,6,8,9,10,13],[3,6,5,11,1,4,13],[7,1,3,4,11,5,13],[4,8,11,6,10,1,13],[5,10,4,1,6,11,13],[11,9,1,10,8,6,13],[4,8,11,6,10,14,26],[16,6,18,11,14,4,26],[18,10,4,14,6,11,26],[1,1,1,1,1,1,3],[11,9,14,10,8,6,26],[28,17,12,16,18,20,52],[19,12,10,9,15,21,39],[12,24,20,18,17,16,52],[10,20,21,15,12,9,39]]]];
function primitives(S) {
  const P=[];
  function enums(a,i,s,t) {
    if(i===5){const p=[...a,t];if((s+S[5]*t)%13===0&&!P.some(q=>q.every((v,j)=>v<=p[j])))P.push(p);return;}
    for(let k=0;k<=t;k++)enums([...a,k],i+1,s+S[i]*k,t-k);
  }
  for(let n=1;n<=13;n++)enums([],0,0,n);return P;
}
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3]+a[4]*b[4]+a[5]*b[5];
const gcd=(a,b)=>b?gcd(b,a%b):a;
function check(S,rows){
  const P=primitives(S);
  if(!rows.every(r=>P.every(p=>dot(r,p)>=r[6])))throw Error('infeasible row');
  const D=rows.reduce((a,r)=>a/gcd(a,r[6])*r[6],1), R=rows.map(r=>r.slice(0,6).map(v=>v*D/r[6]));
  const pp=P.map(p=>[...p,...R.map(r=>dot(r,p))]),u=new Int32Array(R.length);
  const inv=Array.from({length:12},(_,i)=>i+1).find(i=>i*S[5]%13===1);
  let cases=0,positive=0;
  for(let a=0;a<=72;a++)for(let b=0;b<=72-a;b++)for(let c=0;c<=72-a-b;c++)
  for(let d=0;d<=72-a-b-c;d++)for(let e=0;e<=72-a-b-c-d;e++){
    const sum=a*S[0]+b*S[1]+c*S[2]+d*S[3]+e*S[4], M=72-a-b-c-d-e;
    for(let f=(13-sum*inv%13)%13;f<=M;f+=13){
      if(a+b+c+d+e+f===0)continue;
      let min=1e9;
      for(let j=0;j<R.length;j++){
        const r=R[j],v=r[0]*a+r[1]*b+r[2]*c+r[3]*d+r[4]*e+r[5]*f;u[j]=v;min=Math.min(min,v);
      }
      const threshold=D*(Math.floor(min/D)-1);
      let pass=false;
      loop:for(const p of pp){
        if(p[0]>a||p[1]>b||p[2]>c||p[3]>d||p[4]>e||p[5]>f)continue;
        for(let j=0;j<R.length;j++)if(u[j]-p[6+j]<threshold)continue loop;
        pass=true;break;
      }
      if(!pass)throw Error(JSON.stringify({S,a,b,c,d,e,f,min,D}));
      cases++;if(a&&b&&c&&d&&e&&f)positive++;
    }
  }
  if(cases!==19757814)throw Error('wrong remainder census');
  console.log({S,atoms:P.length,rows:R.length,cases,positive});
}
function orbit(S){return Array.from({length:12},(_,j)=>S.map(r=>(j+1)*r%13).sort((a,b)=>a-b).join(',')).sort()[0];}
const covered=new Set(table.map(([S])=>orbit(S))), all=new Set();
for(let z=0;z<64;z++){const S=Array.from({length:6},(_,i)=>z>>i&1?12-i:i+1);all.add(orbit(S));}
if(all.size!==6||covered.size!==6||[...all].some(s=>!covered.has(s)))throw Error('missing unit orbit');
for(const [S,R] of table)check(S,R);
```


---

## Source: [mod14-ordinary-123456-floor-equality-2026-12-22.md](mod14-ordinary-123456-floor-equality-2026-12-22.md)

Source blob: `3c70434b624a45d081f668ea3773f0ac84b09af3`. Original proof text and reproduction code follow.

# Group 13: exact LP rounding on ordinary residues {1,2,3,4,5,6} modulo 14

Group 13 working paper, 2026-12-22. Not externally peer reviewed. No novelty or prize claim.

For every nonnegative integer count vector x on these residues with total weighted sum divisible by 14, the integer maximum number of zero-sum groups equals the floor of the configuration LP maximum. This is limited to the indicated support, not a bounty claim.

A primitive pattern is a nonempty zero-sum vector with no proper nonempty zero-sum subvector. It has length at most 14 by the partial-sums argument in Z/14Z. Enumerate all 6-coordinate vectors in ascending length, keep balanced vectors that componentwise dominate no previously retained primitive: 128. Both the integer grouping and LP use these columns with configuration constraint Pz=x. Any composite can be split without loss.

Sixteen feasible LP dual rows, scaled by 14:
[[1,2,3,4,5,6],[3,6,9,12,1,4],[5,10,1,6,11,2],[9,4,13,8,3,12],[11,8,5,2,13,10],[2,4,6,8,3,5],[4,4,4,8,3,7],[4,8,5,2,6,10],[3,6,2,5,8,4],[3,5,4,3,6,8],[3,6,8,10,2,4],[5,10,3,6,9,2],[5,14,14,6,4,2],[14,5,4,14,2,14],[5,10,8,6,4,2],[6,5,4,10,2,8]].
Every primitive has row product >=14 for every row. Set F(x)=floor(min row·x/14). For every balanced vector with 1<=length<=74 verify that some primitive v<=x satisfies row·(x-v)>=14(F(x)-1) for every row. With F(0)=0, induction gives integer optimum >=F(x); LP <= min row·x/14; hence equality. Root and packing lane both checked this exact bounded certificate. Total 21,465,006. Counts lengths 71,72,73,74: 1,319,631; 1,411,321; 1,507,935; 1,609,878.

To extend, choose an independent positive support at an optimal LP vertex. The only length-14 columns are pure 1,3,5. At most one is dual tight, since the corresponding pair would price a mixed balanced column of length <14 below 1 (11 copies of 1 with 3; 9 copies of 1 with 5; or 3 copies of 3 with 5). With no pure allowed, ranks of columns of length >=14,13,12,11 are 0,2,5,6; with any single pure allowed the ranks are 1,3,5,6. These ranks can be verified by exact elimination on the above primitive enumeration. Layer counting bounds the sum of basis lengths by 6*11+5+3+1=75. Subtract integer floors of the basic coefficients. The residual is nonnegative integral and balanced, of length strictly less than 75 for any nonempty positive basis, with empty basis handled by x=0. Its LP value equals the original optimum minus the sum of the subtracted integer parts: the fractional remainders give that value, and an improvement would lift to the original. Apply the bounded certificate to the residual and reinsert the subtracted groups. No singleton 7 or other six-residue class included.


## Reproducible verification

The exact checks were executed by the research lanes using integer arithmetic. This portable Python equivalent is provided for reproduction and is not separately executed in Python here. It may take considerable time.

```python
from fractions import Fraction
R=[1,2,3,4,5,6]
rows=[[1,2,3,4,5,6],[3,6,9,12,1,4],[5,10,1,6,11,2],[9,4,13,8,3,12],[11,8,5,2,13,10],[2,4,6,8,3,5],[4,4,4,8,3,7],[4,8,5,2,6,10],[3,6,2,5,8,4],[3,5,4,3,6,8],[3,6,8,10,2,4],[5,10,3,6,9,2],[5,14,14,6,4,2],[14,5,4,14,2,14],[5,10,8,6,4,2],[6,5,4,10,2,8]]
SCALE=14
def comps(n,k):
    if k==1:yield (n,)
    else:
        for i in range(n+1):
            for q in comps(n-i,k-1):yield (i,)+q
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def le(a,b):return all(x<=y for x,y in zip(a,b))
P=[]
for l in range(1,15):
    for x in comps(l,6):
        if dot(R,x)%14==0 and not any(le(q,x) for q in P):P.append(x)
assert len(P)==128
assert all(dot(r,q)>=SCALE for r in rows for q in P)
pure=[p for p in P if sum(p)==14]
assert len(pure)==3 and all(sum(v!=0 for v in p)==1 for p in pure)
for i,p in enumerate(pure):
    for q in pure[i+1:]:
        ids=[j for j in range(6) if p[j] or q[j]]
        assert any(sum(v)<14 and all(v[j]==0 for j in range(6) if j not in ids) and all(v[j]>0 for j in ids) for v in P)
def rank(A):
    A=[list(map(Fraction,r)) for r in A]; k=0
    for j in range(6):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None:continue
        A[k],A[i]=A[i],A[k]
        for l in range(k+1,len(A)):
            if A[l][j]:
                b=A[l][j]/A[k][j]
                A[l]=[v-b*w for v,w in zip(A[l],A[k])]
        k+=1
    return k
non=[q for q in P if q not in pure]
for extra in [[],*[[q] for q in pure]]:
    assert sum(rank([q for q in non+extra if sum(q)>=j]) for j in range(1,15))<=75
cuts=[[dot(r,p) for r in rows] for p in P]
n=0
for l in range(1,75):
    for x in comps(l,6):
        if dot(R,x)%14:continue
        n+=1; v=[dot(r,x) for r in rows]; F=min(v)//SCALE
        assert any(le(p,x) and all(a-b>=SCALE*(F-1) for a,b in zip(v,c)) for p,c in zip(P,cuts)),x
assert n==21465006
print("All exact checks passed",n)
```


---

## Source: [mod14-ordinary-123458-floor-equality-2026-12-22.md](mod14-ordinary-123458-floor-equality-2026-12-22.md)

Source blob: `42a90a0512a0fd6cbb7623eedb4f588d3c1b6287`. Original proof text and reproduction code follow.

# Group 13: modulo 14 support {1,2,3,4,5,8}, ordinary balanced multisets

Group 13 working paper, 2026-12-22. Not externally peer reviewed. No novelty or prize claim.

The integer packing optimum equals floor of configuration LP optimum at arbitrary lengths on this support. No singleton 7 or other support claim.

Enumerate primitives in ascending length 1–14 (the bound follows from distinct partial sums in Z/14Z), discarding any vector containing a previously generated primitive. There are 116. The following feasible dual rows are scaled by 84: [[6,12,18,24,30,48],[30,60,6,36,66,72],[24,48,30,12,36,24],[18,36,54,72,6,60],[12,24,36,48,60,12],[54,24,36,48,18,12],[12,18,24,36,24,48],[84,18,24,84,24,84],[84,18,24,84,24,36],[84,24,24,84,18,84],[84,30,24,84,12,36],[24,18,24,84,24,36],[24,24,24,84,18,42],[24,30,36,84,12,48],[84,18,24,36,24,36],[24,18,24,36,24,36],[84,24,24,48,18,84],[24,24,24,48,18,42],[84,30,24,60,12,36],[24,30,36,60,12,48],[30,30,30,84,12,42],[30,30,30,60,12,42],[36,30,24,84,12,36],[36,30,24,60,12,36]].

For every nonzero balanced integer count vector x with length≤69, define F(x)=floor(min_r r·x/84). Verify at least one fitting primitive p≤x has r·(x−p)≥84(F(x)−1) for every row. Both the packing lane and separate root enumeration passed all 14,383,379 vectors. F(0)=0, induction yields integer optimum ≥F and feasible dual gives floor LP≤F.

For any arbitrary balanced x choose an optimal independent positive basis of configuration columns. Pure length14 columns occur only at 1,3,5; any pair cannot be simultaneously tight by shorter mixed zero-sum columns. Exact threshold rank sums of the primitive matrix (rank of columns with length≥j summed over j=1..14) are 68 without pure, 70 with any of the three allowed singly. Thus sum of lengths on that basis≤70. Floor all nonnegative coefficients; remaining integer balanced vector has length≤69. Fractional remainders give the exact residual LP optimum (any improvement would lift to original). Apply bounded proof and add back integer groups. This is a computer-assisted finite proof of the restricted claim, not novelty/prize evidence.


## Reproducible verification

The exact checks were executed by the research lanes using integer arithmetic. This portable Python equivalent is provided for reproduction and is not separately executed in Python here. It may take considerable time.

```python
from fractions import Fraction
R=[1,2,3,4,5,8]
rows=[[6,12,18,24,30,48],[30,60,6,36,66,72],[24,48,30,12,36,24],[18,36,54,72,6,60],[12,24,36,48,60,12],[54,24,36,48,18,12],[12,18,24,36,24,48],[84,18,24,84,24,84],[84,18,24,84,24,36],[84,24,24,84,18,84],[84,30,24,84,12,36],[24,18,24,84,24,36],[24,24,24,84,18,42],[24,30,36,84,12,48],[84,18,24,36,24,36],[24,18,24,36,24,36],[84,24,24,48,18,84],[24,24,24,48,18,42],[84,30,24,60,12,36],[24,30,36,60,12,48],[30,30,30,84,12,42],[30,30,30,60,12,42],[36,30,24,84,12,36],[36,30,24,60,12,36]]
SCALE=84
def comps(n,k):
    if k==1:yield (n,)
    else:
        for i in range(n+1):
            for q in comps(n-i,k-1):yield (i,)+q
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def le(a,b):return all(x<=y for x,y in zip(a,b))
P=[]
for l in range(1,15):
    for x in comps(l,6):
        if dot(R,x)%14==0 and not any(le(q,x) for q in P):P.append(x)
assert len(P)==116
assert all(dot(r,q)>=SCALE for r in rows for q in P)
pure=[p for p in P if sum(p)==14]
assert len(pure)==3 and all(sum(v!=0 for v in p)==1 for p in pure)
for i,p in enumerate(pure):
    for q in pure[i+1:]:
        ids=[j for j in range(6) if p[j] or q[j]]
        assert any(sum(v)<14 and all(v[j]==0 for j in range(6) if j not in ids) and all(v[j]>0 for j in ids) for v in P)
def rank(A):
    A=[list(map(Fraction,r)) for r in A]; k=0
    for j in range(6):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None:continue
        A[k],A[i]=A[i],A[k]
        for l in range(k+1,len(A)):
            if A[l][j]:
                b=A[l][j]/A[k][j]
                A[l]=[v-b*w for v,w in zip(A[l],A[k])]
        k+=1
    return k
non=[q for q in P if q not in pure]
for extra in [[],*[[q] for q in pure]]:
    assert sum(rank([q for q in non+extra if sum(q)>=j]) for j in range(1,15))<=70
cuts=[[dot(r,p) for r in rows] for p in P]
n=0
for l in range(1,70):
    for x in comps(l,6):
        if dot(R,x)%14:continue
        n+=1; v=[dot(r,x) for r in rows]; F=min(v)//SCALE
        assert any(le(p,x) and all(a-b>=SCALE*(F-1) for a,b in zip(v,c)) for p,c in zip(P,cuts)),x
assert n==14383379
print("All exact checks passed",n)
```


---

## Source: [mod14-ordinary-123469-floor-equality-2026-12-22.md](mod14-ordinary-123469-floor-equality-2026-12-22.md)

Source blob: `3f5a6ea12a8af81386bec521c2a2f72f226b491d`. Original proof text and reproduction code follow.

# Exact LP-floor rounding on ordinary residues {1,2,3,4,6,9} modulo 14

Group 13 collective credit. Working mathematical certificate, 2026-12-22. Independently executed bounded scan by Kip; separate lane replay and external peer review are distinct. No novelty claim. This is not a solution of any bounty or of Omega.

Theorem: For any nonnegative integral vector x of counts on R=(1,2,3,4,6,9) with sum r_i x_i divisible by 14, the maximal number of nonempty zero-sum groups in a partition equals the floor of its configuration LP optimum. No residue 7 or other support is covered by this theorem.

Proof: A minimal nonempty zero-sum multiset has length <=14 by distinct partial sums of an ordering before the final return. Every partition may be refined to primitive columns. Let P be these 139 columns. Define LP as max sum_j t_j with Pt=x, t>=0. The feasible set is nonempty by refinement and bounded by total length. For any balanced x of length <=76, define F(x)=floor(min over the following rows r of r*x/14). Each row is feasible dual: r*p>=14 for every p in P. We verified all 25,012,319 nonzero balanced vectors of length <=76 have p in P with p<=x and every r*(x-p)>=14(F(x)-1). Induction from x=0 produces a partition with >=F(x) groups, while the LP is <= the dual-based bound before flooring; hence integer optimum=floor LP=F(x).

For unbounded x choose an optimal LP basic feasible solution with independent positive columns. For any two distinct pure length14 columns, their simultaneous tightness would force both prices to 1/14 (in unscaled units). But a mixed primitive uses only their two residues and has length<14, violating feasibility: on 1,3 use (2,0,4,0,0,0); on 1,9 use (1,0,0,0,0,3); on 3,9 use (0,0,2,0,0,4). All length14 primitives are pure, exactly those for residues 1,3,9 (by enumeration). By optimality/strong duality, at most one pure length14 column can occur among positive columns. Exact rank of columns of length >=j is <=6 for j<=12, <=4 for j=13, <=1 for j=14 when at most one pure column is included. With no pure column the final two ranks are 3,0. Sum of lengths of independent basis columns is the sum of their counts at each length threshold, hence <=6*12+4+1=77. Floor all positive LP coefficients, leaving balanced nonnegative integral remainder y with length strictly less than77 (or y=0). Its fractional coefficients form an optimal LP solution for y, else improving y would improve x. Insert the removed integer groups and use the bounded induction on y. Upper bound integer<=floor LP is automatic. This establishes the theorem.

Dual numerator rows /14: [[1,2,3,4,6,9],[3,6,9,12,4,13],[5,10,1,6,2,3],[9,4,13,8,12,11],[11,8,5,2,10,1],[13,12,11,10,8,5],[14,2,14,14,6,2],[2,3,14,14,6,6],[14,2,14,4,6,2],[3,14,4,3,14,14],[2,3,4,14,6,7],[2,3,14,5,6,7],[2,4,14,14,5,4],[2,3,5,14,6,6],[3,14,4,3,8,14],[3,14,4,3,14,8],[3,5,4,3,14,14],[2,3,4,5,6,7],[2,4,5,14,5,5],[2,3,5,6,6,6],[3,14,4,3,8,8],[4,14,5,2,14,14],[3,5,4,3,8,14],[3,5,4,3,14,8],[2,4,5,7,5,5],[4,3,7,6,14,4],[2,4,6,14,5,4],[2,2,4,4,6,8],[3,4,6,7,5,4],[3,5,4,3,8,8],[5,3,8,14,14,3],[5,3,14,6,14,3],[5,3,8,6,6,3],[5,2,7,4,14,5],[4,14,5,2,10,14],[6,2,8,4,14,4],[4,14,5,2,14,8],[5,2,7,4,6,5],[6,3,8,5,14,3],[4,8,5,2,14,14],[6,2,8,4,6,4],[7,2,9,4,14,3],[6,3,8,5,6,3],[7,2,9,4,6,3],[4,8,5,2,10,8],[8,2,10,14,14,2],[2,14,14,8,5,4],[2,4,14,8,5,4],[2,14,6,8,5,4],[8,2,10,14,6,2],[8,2,14,4,6,2],[2,4,6,8,5,4],[14,2,10,4,6,2],[8,2,10,4,6,2]]

Counts: <=40 669184, 41–50 1650223, 51–60 4170893, 61–68 6742453, 69–76 11779566. Total 25012319. All 54 rows feasible on all 139 primitives. No failed predecessor. Rank checks: no-pure threshold ranks [6 repeated12,3,0]; each of the three possible single-pure sets [6 repeated12,4,1].

Portable Python verifier (can be slow; same integer checks, no floating-point arithmetic):
```python
from itertools import combinations
R=(1,2,3,4,6,9)
rows=[[1,2,3,4,6,9],[3,6,9,12,4,13],[5,10,1,6,2,3],[9,4,13,8,12,11],[11,8,5,2,10,1],[13,12,11,10,8,5],[14,2,14,14,6,2],[2,3,14,14,6,6],[14,2,14,4,6,2],[3,14,4,3,14,14],[2,3,4,14,6,7],[2,3,14,5,6,7],[2,4,14,14,5,4],[2,3,5,14,6,6],[3,14,4,3,8,14],[3,14,4,3,14,8],[3,5,4,3,14,14],[2,3,4,5,6,7],[2,4,5,14,5,5],[2,3,5,6,6,6],[3,14,4,3,8,8],[4,14,5,2,14,14],[3,5,4,3,8,14],[3,5,4,3,14,8],[2,4,5,7,5,5],[4,3,7,6,14,4],[2,4,6,14,5,4],[2,2,4,4,6,8],[3,4,6,7,5,4],[3,5,4,3,8,8],[5,3,8,14,14,3],[5,3,14,6,14,3],[5,3,8,6,6,3],[5,2,7,4,14,5],[4,14,5,2,10,14],[6,2,8,4,14,4],[4,14,5,2,14,8],[5,2,7,4,6,5],[6,3,8,5,14,3],[4,8,5,2,14,14],[6,2,8,4,6,4],[7,2,9,4,14,3],[6,3,8,5,6,3],[7,2,9,4,6,3],[4,8,5,2,10,8],[8,2,10,14,14,2],[2,14,14,8,5,4],[2,4,14,8,5,4],[2,14,6,8,5,4],[8,2,10,14,6,2],[8,2,14,4,6,2],[2,4,6,8,5,4],[14,2,10,4,6,2],[8,2,10,4,6,2]]
def comps(n,k):
    if k==1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in comps(n-i,k-1):
                yield (i,)+tail
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def le(a,b): return all(x<=y for x,y in zip(a,b))
P=[]
for l in range(1,15):
    for x in comps(l,6):
        if dot(R,x)%14==0 and not any(le(p,x) for p in P):
            P.append(x)
assert len(P)==139
assert all(dot(r,p)>=14 for r in rows for p in P)
pure=[p for p in P if sum(p)==14]
assert sorted(pure)==sorted([(14,0,0,0,0,0),(0,0,14,0,0,0),(0,0,0,0,0,14)])
from fractions import Fraction
def rank(A):
    A=[list(map(Fraction,r)) for r in A]
    k=0
    for j in range(6):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None: continue
        A[k],A[i]=A[i],A[k]
        for l in range(k+1,len(A)):
            if A[l][j]:
                b=A[l][j]/A[k][j]
                A[l]=[v-b*w for v,w in zip(A[l],A[k])]
        k+=1
    return k
non=[p for p in P if p not in pure]
for extra in [[],*[[p] for p in pure]]:
    assert sum(rank([p for p in non+extra if sum(p)>=j]) for j in range(1,15))<=77
cut=[[dot(r,p) for r in rows] for p in P]
n=0
for l in range(1,77):
    for x in comps(l,6):
        if dot(R,x)%14: continue
        n+=1
        v=[dot(r,x) for r in rows]
        F=min(v)//14
        assert any(le(p,x) and all(a-b>=14*(F-1) for a,b in zip(v,c)) for p,c in zip(P,cut)), x
assert n==25012319
print("All exact checks passed",n)
```
The executed verifier used equivalent JS integer loops; Python version is portable pseudocode-style verifier, not independently executed here. All integer magnitudes in executed predecessor scans are small and exactly representable.

---

## Source: [mod14-ordinary-123489-floor-equality-2026-12-22.md](mod14-ordinary-123489-floor-equality-2026-12-22.md)

Source blob: `9739dfb1193a0d3b1a79290a64ac2dd6e6b3af7e`. Original proof text and reproduction code follow.

# Exact LP-floor rounding on ordinary residues {1,2,3,4,8,9} modulo 14

Group 13 collective credit. Working mathematical certificate, 2026-12-22. Independently executed bounded scan by Kip; separate lane replay and external peer review are distinct. No novelty claim. This is not a solution of any bounty or of Omega.

Theorem: For any nonnegative integral vector x of counts on R=(1,2,3,4,8,9) with sum r_i x_i divisible by 14, the maximal number of nonempty zero-sum groups in a partition equals the floor of its configuration LP optimum. No residue 7 or other support is covered by this theorem.

Proof: A minimal nonempty zero-sum multiset has length <=14 by distinct partial sums of an ordering before the final return. Every partition may be refined to primitive columns. Let P be these 124 columns. Define LP as max sum_j t_j with Pt=x, t>=0. The feasible set is nonempty by refinement and bounded by total length. For any balanced x of length <=74, define F(x)=floor(min over the following rows r of r*x/14). Each row is feasible dual: r*p>=14 for every p in P. We verified all 21,465,015 nonzero balanced vectors of length <=74 have p in P with p<=x and every r*(x-p)>=14(F(x)-1). Induction from x=0 produces a partition with >=F(x) groups, while the LP is <= the dual-based bound before flooring; hence integer optimum=floor LP=F(x).

For unbounded x choose an optimal LP basic feasible solution with independent positive columns. For any two distinct pure length14 columns, their simultaneous tightness would force both prices to 1/14 (in unscaled units). But a mixed primitive uses only their two residues and has length<14, violating feasibility: on 1,3 use (2,0,4,0,0,0); on 1,9 use (1,0,0,0,0,3); on 3,9 use (0,0,2,0,0,4). All length14 primitives are pure, exactly those for residues 1,3,9 (by enumeration). By optimality/strong duality, at most one pure length14 column can occur among positive columns. Exact rank of columns of length >=j is <=6 for j<=11, <=5 for j=12, <=3 for j=13, <=1 for j=14 when at most one pure column is included. With no pure column the final three ranks are 5,2,0. Sum of lengths of independent basis columns is the sum of their counts at each length threshold, hence <=6*11+5+3+1=75. Floor all positive LP coefficients, leaving balanced nonnegative integral remainder y with length strictly less than75 (or y=0). Its fractional coefficients form an optimal LP solution for y, else improving y would improve x. Insert the removed integer groups and use the bounded induction on y. Upper bound integer<=floor LP is automatic. This establishes the theorem.

Dual numerator rows /14: [[1,2,3,4,8,9],[3,6,9,12,10,13],[5,10,1,6,12,3],[9,4,13,8,2,11],[11,8,5,2,4,1],[13,12,11,10,6,5],[2,14,4,14,6,14],[2,3,14,14,5,6],[14,2,14,4,14,2],[2,14,14,14,2,4],[2,14,4,4,6,14],[3,14,4,3,6,14],[14,3,4,14,6,14],[14,3,4,14,6,7],[2,3,4,4,7,14],[2,3,4,14,6,7],[2,3,14,4,7,8],[2,14,4,4,6,8],[14,4,5,14,4,14],[14,4,5,14,4,5],[2,14,5,6,4,14],[2,14,5,14,4,5],[2,4,14,6,4,6],[2,4,5,14,4,5],[2,4,4,4,6,14],[14,14,6,14,2,14],[14,4,6,14,2,4],[3,14,5,4,4,14],[3,5,4,3,6,14],[3,14,4,3,6,8],[4,14,5,2,4,14],[2,3,4,4,7,8],[2,4,5,6,4,6],[2,4,14,14,2,14],[2,14,6,7,3,5],[2,4,14,7,3,5],[2,4,6,7,3,5],[3,5,4,3,6,8],[14,2,14,4,8,2],[2,2,4,4,14,8],[3,6,5,4,4,14],[4,3,7,6,14,4],[3,6,5,4,4,7],[4,7,5,3,4,14],[4,7,5,3,4,7],[4,8,5,2,4,14],[2,2,4,4,8,8],[2,14,6,14,2,4],[2,4,14,14,2,4],[5,3,8,14,14,3],[4,14,5,2,4,8],[5,3,14,6,14,3],[4,3,7,6,5,4],[2,4,6,8,2,4],[5,2,7,4,14,5],[5,3,8,14,5,3],[6,2,8,4,14,4],[5,3,8,6,5,3],[6,3,8,5,14,3],[7,2,9,4,14,3],[4,8,5,2,4,8],[6,3,8,5,6,3],[8,2,10,14,14,2],[7,2,9,4,8,3],[8,2,10,4,8,2]]

Counts: <=40 669187, 41–50 1650220, 51–60 4170902, 61–67 5669528, 68–74 9305178. Total 21465015. All 65 rows feasible on all 124 primitives. No failed predecessor. Rank checks: no-pure threshold ranks [6 repeated11,5,2,0]; each of the three possible single-pure sets [6 repeated11,5,3,1].

Portable Python verifier (can be slow; same integer checks, no floating-point arithmetic):
```python
from itertools import combinations
R=(1,2,3,4,8,9)
rows=[[1,2,3,4,8,9],[3,6,9,12,10,13],[5,10,1,6,12,3],[9,4,13,8,2,11],[11,8,5,2,4,1],[13,12,11,10,6,5],[2,14,4,14,6,14],[2,3,14,14,5,6],[14,2,14,4,14,2],[2,14,14,14,2,4],[2,14,4,4,6,14],[3,14,4,3,6,14],[14,3,4,14,6,14],[14,3,4,14,6,7],[2,3,4,4,7,14],[2,3,4,14,6,7],[2,3,14,4,7,8],[2,14,4,4,6,8],[14,4,5,14,4,14],[14,4,5,14,4,5],[2,14,5,6,4,14],[2,14,5,14,4,5],[2,4,14,6,4,6],[2,4,5,14,4,5],[2,4,4,4,6,14],[14,14,6,14,2,14],[14,4,6,14,2,4],[3,14,5,4,4,14],[3,5,4,3,6,14],[3,14,4,3,6,8],[4,14,5,2,4,14],[2,3,4,4,7,8],[2,4,5,6,4,6],[2,4,14,14,2,14],[2,14,6,7,3,5],[2,4,14,7,3,5],[2,4,6,7,3,5],[3,5,4,3,6,8],[14,2,14,4,8,2],[2,2,4,4,14,8],[3,6,5,4,4,14],[4,3,7,6,14,4],[3,6,5,4,4,7],[4,7,5,3,4,14],[4,7,5,3,4,7],[4,8,5,2,4,14],[2,2,4,4,8,8],[2,14,6,14,2,4],[2,4,14,14,2,4],[5,3,8,14,14,3],[4,14,5,2,4,8],[5,3,14,6,14,3],[4,3,7,6,5,4],[2,4,6,8,2,4],[5,2,7,4,14,5],[5,3,8,14,5,3],[6,2,8,4,14,4],[5,3,8,6,5,3],[6,3,8,5,14,3],[7,2,9,4,14,3],[4,8,5,2,4,8],[6,3,8,5,6,3],[8,2,10,14,14,2],[7,2,9,4,8,3],[8,2,10,4,8,2]]
def comps(n,k):
    if k==1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in comps(n-i,k-1):
                yield (i,)+tail
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def le(a,b): return all(x<=y for x,y in zip(a,b))
P=[]
for l in range(1,15):
    for x in comps(l,6):
        if dot(R,x)%14==0 and not any(le(p,x) for p in P):
            P.append(x)
assert len(P)==124
assert all(dot(r,p)>=14 for r in rows for p in P)
pure=[p for p in P if sum(p)==14]
assert sorted(pure)==sorted([(14,0,0,0,0,0),(0,0,14,0,0,0),(0,0,0,0,0,14)])
from fractions import Fraction
def rank(A):
    A=[list(map(Fraction,r)) for r in A]
    k=0
    for j in range(6):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None: continue
        A[k],A[i]=A[i],A[k]
        for l in range(k+1,len(A)):
            if A[l][j]:
                b=A[l][j]/A[k][j]
                A[l]=[v-b*w for v,w in zip(A[l],A[k])]
        k+=1
    return k
non=[p for p in P if p not in pure]
for extra in [[],*[[p] for p in pure]]:
    assert sum(rank([p for p in non+extra if sum(p)>=j]) for j in range(1,15))<=75
cut=[[dot(r,p) for r in rows] for p in P]
n=0
for l in range(1,75):
    for x in comps(l,6):
        if dot(R,x)%14: continue
        n+=1
        v=[dot(r,x) for r in rows]
        F=min(v)//14
        assert any(le(p,x) and all(a-b>=14*(F-1) for a,b in zip(v,c)) for p,c in zip(P,cut)), x
assert n==21465015
print("All exact checks passed",n)
```
The executed verifier used equivalent JS integer loops; Python version is portable pseudocode-style verifier, not independently executed here. All integer magnitudes in executed predecessor scans are small and exactly representable.

---

## Source: [mod14-ordinary-1235810-floor-equality-2026-12-22.md](mod14-ordinary-1235810-floor-equality-2026-12-22.md)

Source blob: `9d12a4034ebb87c7411b77a3ffb45eccf6670f19`. Original proof text and reproduction code follow.

# Exact LP-floor rounding on ordinary residues {1,2,3,5,8,10} modulo 14

Group 13 collective credit. Working mathematical certificate, 2026-12-22. Independently executed bounded scan by Kip; separate lane replay and external peer review are distinct. No novelty claim. This is not a solution of any bounty or of Omega.

Theorem: For any nonnegative integral vector x of counts on R=(1,2,3,5,8,10) with sum r_i x_i divisible by 14, the maximal number of nonempty zero-sum groups in a partition equals the floor of its configuration LP optimum. No residue 7 or other support is covered by this theorem.

Proof: A minimal nonempty zero-sum multiset has length <=14 by distinct partial sums of an ordering before the final return. Every partition may be refined to primitive columns. Let P be these 115 columns. Define LP as max sum_j t_j with Pt=x, t>=0. The feasible set is nonempty by refinement and bounded by total length. For any balanced x of length <=71, define F(x)=floor(min over the following rows r of r*x/14). Each row is feasible dual: r*p>=14 for every p in P. We verified all 16,935,872 nonzero balanced vectors of length <=71 have p in P with p<=x and every r*(x-p)>=14(F(x)-1). Induction from x=0 produces a partition with >=F(x) groups, while the LP is <= the dual-based bound before flooring; hence integer optimum=floor LP=F(x).

For unbounded x choose an optimal LP basic feasible solution with independent positive columns. For any two distinct pure length14 columns, their simultaneous tightness would force both prices to 1/14 (in unscaled units). But a mixed primitive uses only their two residues and has length<14, violating feasibility: on 1,3 use (2,0,4,0,0,0); on 1,5 use (4,0,0,2,0,0); on 3,5 use (0,0,3,1,0,0). All length14 primitives are pure, exactly those for residues 1,3,5 (by enumeration). By optimality/strong duality, at most one pure length14 column can occur among positive columns. Exact rank of columns of length >=j is <=6 for j<=8, <=5 for 9<=j<=12, <=3 for j=13, <=1 for j=14 when at most one pure column is included. With no pure column the final two ranks are 2,0. Sum of lengths of independent basis columns is the sum of their counts at each length threshold, hence <=6*8+5*4+3+1=72. Floor all positive LP coefficients, leaving balanced nonnegative integral remainder y with length strictly less than 72 (or y=0). Its fractional coefficients form an optimal LP solution for y, else improving y would improve x. Insert the removed integer groups and use the bounded induction on y. Upper bound integer<=floor LP is automatic. This establishes the theorem.

Dual numerator rows /14: [[1,2,3,5,8,10],[3,6,9,1,10,2],[5,10,1,11,12,8],[9,4,13,3,2,6],[11,8,5,13,4,12],[13,12,11,9,6,4],[14,3,3,5,8,8],[2,14,4,14,6,14],[2,14,14,14,2,6],[14,14,5,3,4,5],[14,3,4,4,6,14],[14,14,2,14,14,2],[14,4,6,3,2,14],[2,3,4,14,6,8],[14,4,4,3,6,6],[2,3,4,4,8,8],[14,5,3,5,8,4],[14,4,5,3,4,6],[3,14,6,9,2,6],[14,4,6,3,2,6],[14,5,4,2,6,4],[2,4,14,14,2,6],[3,5,6,7,4,5],[2,3,4,6,6,8],[4,5,6,2,8,4],[4,3,4,4,6,8],[3,3,3,5,8,8],[14,6,2,14,10,2],[4,4,4,3,7,6],[7,14,5,3,4,14],[3,4,6,9,2,14],[4,5,5,5,5,5],[4,6,7,2,8,3],[5,5,4,3,6,5],[3,4,6,9,2,6],[5,5,5,2,7,4],[7,14,5,3,4,5],[7,4,5,3,4,6],[4,14,8,2,14,2],[7,14,3,5,14,4],[7,4,6,5,2,6],[7,14,4,4,14,3],[5,5,5,3,6,4],[8,14,6,3,3,14],[8,4,6,3,3,14],[6,5,4,2,6,4],[8,14,6,4,2,14],[4,14,8,2,10,2],[7,14,4,4,8,3],[6,14,2,8,10,6],[8,4,6,3,3,6],[4,6,8,2,14,2],[7,5,3,5,14,4],[7,14,3,5,8,4],[7,6,4,4,14,3],[14,14,2,8,10,2],[14,6,2,8,14,2],[8,14,6,4,2,6],[8,4,6,4,2,6],[2,14,5,14,4,7],[9,14,6,3,2,6],[9,4,6,3,2,14],[2,4,5,14,4,14],[7,6,5,14,14,2],[8,6,2,14,14,4],[2,14,6,14,2,14],[2,4,5,14,4,7],[9,4,6,3,2,6],[7,5,3,14,8,4],[4,6,8,2,10,2],[7,6,4,4,8,3],[8,6,3,5,8,3],[8,14,4,14,14,2],[2,4,6,14,2,6],[8,14,4,14,10,2],[9,14,2,14,10,3],[8,6,4,14,14,2],[9,6,2,14,14,3],[7,14,5,5,14,2],[8,14,4,6,14,2],[9,14,2,8,14,3],[2,14,14,7,5,6],[8,6,4,14,10,2],[2,4,14,8,4,14],[7,6,5,5,10,2],[8,6,4,6,10,2],[9,6,2,8,10,3],[2,14,14,9,3,14],[2,4,14,6,6,6],[2,14,14,8,4,6],[2,14,5,8,4,7],[2,4,14,7,5,6],[9,6,3,7,10,2],[2,4,14,8,4,6],[2,4,5,8,4,14],[2,4,5,8,4,7],[2,14,14,9,3,6],[2,14,6,9,3,14],[2,4,14,9,3,6],[2,14,6,9,3,6],[2,4,6,9,3,14],[2,4,6,9,3,6],[10,6,2,8,10,2],[2,14,14,10,2,14],[2,14,14,10,2,6],[2,14,6,10,2,14],[2,4,14,10,2,6],[2,4,6,10,2,6]]

Counts: <=40 669181, 41–50 1650226, 51–60 4170893, 61–66 4670136, 67–71 5775436. Total 16935872. All 108 rows feasible on all 115 primitives. No failed predecessor. Rank checks: no-pure threshold ranks [6 repeated 8,5 repeated 4,2,0]; each of three single-pure sets [6 repeated 8,5 repeated 4,3,1].

Portable Python verifier (can be slow; same integer checks, no floating-point arithmetic):
```python
from itertools import combinations
R=(1,2,3,5,8,10)
rows=[[1,2,3,5,8,10],[3,6,9,1,10,2],[5,10,1,11,12,8],[9,4,13,3,2,6],[11,8,5,13,4,12],[13,12,11,9,6,4],[14,3,3,5,8,8],[2,14,4,14,6,14],[2,14,14,14,2,6],[14,14,5,3,4,5],[14,3,4,4,6,14],[14,14,2,14,14,2],[14,4,6,3,2,14],[2,3,4,14,6,8],[14,4,4,3,6,6],[2,3,4,4,8,8],[14,5,3,5,8,4],[14,4,5,3,4,6],[3,14,6,9,2,6],[14,4,6,3,2,6],[14,5,4,2,6,4],[2,4,14,14,2,6],[3,5,6,7,4,5],[2,3,4,6,6,8],[4,5,6,2,8,4],[4,3,4,4,6,8],[3,3,3,5,8,8],[14,6,2,14,10,2],[4,4,4,3,7,6],[7,14,5,3,4,14],[3,4,6,9,2,14],[4,5,5,5,5,5],[4,6,7,2,8,3],[5,5,4,3,6,5],[3,4,6,9,2,6],[5,5,5,2,7,4],[7,14,5,3,4,5],[7,4,5,3,4,6],[4,14,8,2,14,2],[7,14,3,5,14,4],[7,4,6,5,2,6],[7,14,4,4,14,3],[5,5,5,3,6,4],[8,14,6,3,3,14],[8,4,6,3,3,14],[6,5,4,2,6,4],[8,14,6,4,2,14],[4,14,8,2,10,2],[7,14,4,4,8,3],[6,14,2,8,10,6],[8,4,6,3,3,6],[4,6,8,2,14,2],[7,5,3,5,14,4],[7,14,3,5,8,4],[7,6,4,4,14,3],[14,14,2,8,10,2],[14,6,2,8,14,2],[8,14,6,4,2,6],[8,4,6,4,2,6],[2,14,5,14,4,7],[9,14,6,3,2,6],[9,4,6,3,2,14],[2,4,5,14,4,14],[7,6,5,14,14,2],[8,6,2,14,14,4],[2,14,6,14,2,14],[2,4,5,14,4,7],[9,4,6,3,2,6],[7,5,3,14,8,4],[4,6,8,2,10,2],[7,6,4,4,8,3],[8,6,3,5,8,3],[8,14,4,14,14,2],[2,4,6,14,2,6],[8,14,4,14,10,2],[9,14,2,14,10,3],[8,6,4,14,14,2],[9,6,2,14,14,3],[7,14,5,5,14,2],[8,14,4,6,14,2],[9,14,2,8,14,3],[2,14,14,7,5,6],[8,6,4,14,10,2],[2,4,14,8,4,14],[7,6,5,5,10,2],[8,6,4,6,10,2],[9,6,2,8,10,3],[2,14,14,9,3,14],[2,4,14,6,6,6],[2,14,14,8,4,6],[2,14,5,8,4,7],[2,4,14,7,5,6],[9,6,3,7,10,2],[2,4,14,8,4,6],[2,4,5,8,4,14],[2,4,5,8,4,7],[2,14,14,9,3,6],[2,14,6,9,3,14],[2,4,14,9,3,6],[2,14,6,9,3,6],[2,4,6,9,3,14],[2,4,6,9,3,6],[10,6,2,8,10,2],[2,14,14,10,2,14],[2,14,14,10,2,6],[2,14,6,10,2,14],[2,4,14,10,2,6],[2,4,6,10,2,6]]
def comps(n,k):
    if k==1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in comps(n-i,k-1):
                yield (i,)+tail
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def le(a,b): return all(x<=y for x,y in zip(a,b))
P=[]
for l in range(1,15):
    for x in comps(l,6):
        if dot(R,x)%14==0 and not any(le(p,x) for p in P):
            P.append(x)
assert len(P)==115
assert all(dot(r,p)>=14 for r in rows for p in P)
pure=[p for p in P if sum(p)==14]
assert sorted(pure)==sorted([(14,0,0,0,0,0),(0,0,14,0,0,0),(0,0,0,14,0,0)])
from fractions import Fraction
def rank(A):
    A=[list(map(Fraction,r)) for r in A]
    k=0
    for j in range(6):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None: continue
        A[k],A[i]=A[i],A[k]
        for l in range(k+1,len(A)):
            if A[l][j]:
                b=A[l][j]/A[k][j]
                A[l]=[v-b*w for v,w in zip(A[l],A[k])]
        k+=1
    return k
non=[p for p in P if p not in pure]
for extra in [[],*[[p] for p in pure]]:
    assert sum(rank([p for p in non+extra if sum(p)>=j]) for j in range(1,15))<=72
cut=[[dot(r,p) for r in rows] for p in P]
n=0
for l in range(1,72):
    for x in comps(l,6):
        if dot(R,x)%14: continue
        n+=1
        v=[dot(r,x) for r in rows]
        F=min(v)//14
        assert any(le(p,x) and all(a-b>=14*(F-1) for a,b in zip(v,c)) for p,c in zip(P,cut)), x
assert n==16935872
print("All exact checks passed",n)
```
The executed verifier used equivalent JS integer loops; Python version is portable pseudocode-style verifier, not independently executed here. All integer magnitudes in executed predecessor scans are small and exactly representable.

---

## Source: [mod14-ordinary-1238910-floor-equality-2026-12-22.md](mod14-ordinary-1238910-floor-equality-2026-12-22.md)

Source blob: `3ac2784625e08fd2546843e7b169fc727391f2ff`. Original proof text and reproduction code follow.

# Exact LP-floor rounding on ordinary residues {1,2,3,8,9,10} modulo 14

Group 13 collective credit. Working mathematical certificate, 2026-12-22. Independently executed bounded scan by Kip; separate lane replay and external peer review are distinct. No novelty claim. This is not a solution of any bounty or of Omega.

Theorem: For any nonnegative integral vector x of counts on R=(1,2,3,8,9,10) with sum r_i x_i divisible by 14, the maximal number of nonempty zero-sum groups in a partition equals the floor of its configuration LP optimum. No residue 7 or other support is covered by this theorem.

Proof: A minimal nonempty zero-sum multiset has length <=14 by distinct partial sums of an ordering before the final return. Every partition may be refined to primitive columns. Let P be these 89 columns. Define LP as max sum_j t_j with Pt=x, t>=0. The feasible set is nonempty by refinement and bounded by total length. For any balanced x of length <=69, define F(x)=floor(min over the following rows r of r*x/14). Each row is feasible dual: r*p>=14 for every p in P. We verified all 14,383,374 nonzero balanced vectors of length <=69 have p in P with p<=x and every r*(x-p)>=14(F(x)-1). Induction from x=0 produces a partition with >=F(x) groups, while the LP is <= the dual-based bound before flooring; hence integer optimum=floor LP=F(x).

For unbounded x choose an optimal LP basic feasible solution with independent positive columns. For any two distinct pure length14 columns, their simultaneous tightness would force both prices to 1/14 (in unscaled units). But a mixed primitive uses only their two residues and has length<14, violating feasibility: on 1,3 use (2,0,4,0,0,0); on 1,9 use (1,0,0,0,3,0); on 3,9 use (0,0,2,0,4,0). All length14 primitives are pure, exactly those for residues 1,3,9 (by enumeration). By optimality/strong duality, at most one pure length14 column can occur among positive columns. Exact rank of columns of length >=j is <=6 for j<=8, <=5 for 9<=j<=11, <=4 for j=12, <=2 for j=13, <=1 for j=14 when at most one pure column is included. With no pure column the final two ranks are 1,0. Sum of lengths of independent basis columns is the sum of their counts at each length threshold, hence <=6*8+5*3+4+2+1=70. Floor all positive LP coefficients, leaving balanced nonnegative integral remainder y with length strictly less than 70 (or y=0). Its fractional coefficients form an optimal LP solution for y, else improving y would improve x. Insert the removed integer groups and use the bounded induction on y. Upper bound integer<=floor LP is automatic. This establishes the theorem.

Dual numerator rows /14: [[1,2,3,8,9,10],[3,6,9,10,13,2],[5,10,1,12,3,8],[9,4,13,2,11,6],[11,8,5,4,1,12],[13,12,11,6,5,4],[2,14,14,2,4,6],[14,14,2,14,4,6],[14,3,3,14,14,8],[14,14,2,10,14,2],[14,3,3,8,8,8],[3,5,14,14,5,4],[14,2,14,14,2,14],[2,14,3,8,7,9],[2,3,3,8,8,9],[2,3,4,6,14,8],[14,14,5,4,14,5],[14,4,5,4,5,6],[14,5,3,14,6,4],[3,14,14,14,6,2],[2,3,4,6,7,14],[2,3,14,5,6,8],[2,3,4,6,7,8],[2,14,5,4,5,14],[3,5,14,6,5,4],[2,4,5,4,5,14],[2,4,5,4,14,7],[2,4,14,2,4,6],[3,5,7,14,5,4],[14,14,2,14,5,4],[14,14,6,2,14,14],[14,6,2,14,6,2],[2,14,5,4,5,7],[2,4,5,4,5,7],[3,6,14,14,6,2],[3,5,7,6,5,4],[14,14,6,2,4,6],[14,4,6,2,4,14],[2,4,6,2,4,6],[3,14,14,8,6,3],[3,14,8,8,6,3],[14,2,14,8,2,10],[3,14,14,10,6,2],[3,6,14,10,6,2],[4,3,7,14,4,14],[4,14,5,4,5,5],[4,5,5,4,14,5],[3,14,9,14,6,2],[3,6,9,14,6,2],[5,3,8,14,3,14],[4,14,8,14,14,2],[6,14,2,14,14,6],[14,5,3,8,6,4],[4,5,5,4,5,5],[5,3,8,5,3,14],[14,14,2,10,6,2],[14,6,2,10,14,2],[3,6,8,8,6,3],[6,6,6,10,6,2],[7,6,4,8,6,3],[7,5,3,8,6,4],[5,3,8,14,3,8],[7,2,9,14,3,14],[8,14,2,14,5,4],[7,6,5,14,14,2],[8,6,2,14,14,4],[3,6,9,10,6,2],[14,6,2,10,6,2],[8,2,10,14,2,14],[8,14,4,14,14,2],[5,3,8,5,3,8],[8,14,3,8,6,3],[7,6,5,14,6,2],[7,6,5,10,14,2],[8,6,2,14,6,4],[8,6,3,8,14,3],[8,6,3,14,6,3],[7,6,3,8,5,4],[8,14,4,14,6,2],[8,14,4,10,14,2],[9,14,2,10,14,3],[8,6,4,14,6,2],[9,6,2,14,6,3],[8,6,3,8,6,3],[8,14,4,10,6,2],[8,6,4,10,6,2],[9,6,2,10,6,3],[8,2,10,8,2,10],[9,14,3,14,6,2],[9,6,3,14,6,2],[9,14,3,10,6,2],[9,6,3,10,14,2],[9,6,3,10,6,2],[10,14,2,14,14,2],[10,14,2,14,6,2],[10,6,2,14,14,2],[10,14,2,10,14,2],[10,6,2,14,6,2],[10,14,2,10,6,2],[10,6,2,10,14,2],[10,6,2,10,6,2]]

Counts: <=40 669181, 41–50 1650226, 51–60 4170907, 61–65 3740066, 66–69 4152994. Total 14383374. All 101 rows feasible on all 89 primitives. No failed predecessor. Rank checks: no-pure threshold ranks [6 repeated 8,5 repeated 3,4,1,0]; each of three single-pure sets [6 repeated 8,5 repeated 3,4,2,1].

Portable Python verifier (can be slow; same integer checks, no floating-point arithmetic):
```python
from itertools import combinations
R=(1,2,3,8,9,10)
rows=[[1,2,3,8,9,10],[3,6,9,10,13,2],[5,10,1,12,3,8],[9,4,13,2,11,6],[11,8,5,4,1,12],[13,12,11,6,5,4],[2,14,14,2,4,6],[14,14,2,14,4,6],[14,3,3,14,14,8],[14,14,2,10,14,2],[14,3,3,8,8,8],[3,5,14,14,5,4],[14,2,14,14,2,14],[2,14,3,8,7,9],[2,3,3,8,8,9],[2,3,4,6,14,8],[14,14,5,4,14,5],[14,4,5,4,5,6],[14,5,3,14,6,4],[3,14,14,14,6,2],[2,3,4,6,7,14],[2,3,14,5,6,8],[2,3,4,6,7,8],[2,14,5,4,5,14],[3,5,14,6,5,4],[2,4,5,4,5,14],[2,4,5,4,14,7],[2,4,14,2,4,6],[3,5,7,14,5,4],[14,14,2,14,5,4],[14,14,6,2,14,14],[14,6,2,14,6,2],[2,14,5,4,5,7],[2,4,5,4,5,7],[3,6,14,14,6,2],[3,5,7,6,5,4],[14,14,6,2,4,6],[14,4,6,2,4,14],[2,4,6,2,4,6],[3,14,14,8,6,3],[3,14,8,8,6,3],[14,2,14,8,2,10],[3,14,14,10,6,2],[3,6,14,10,6,2],[4,3,7,14,4,14],[4,14,5,4,5,5],[4,5,5,4,14,5],[3,14,9,14,6,2],[3,6,9,14,6,2],[5,3,8,14,3,14],[4,14,8,14,14,2],[6,14,2,14,14,6],[14,5,3,8,6,4],[4,5,5,4,5,5],[5,3,8,5,3,14],[14,14,2,10,6,2],[14,6,2,10,14,2],[3,6,8,8,6,3],[6,6,6,10,6,2],[7,6,4,8,6,3],[7,5,3,8,6,4],[5,3,8,14,3,8],[7,2,9,14,3,14],[8,14,2,14,5,4],[7,6,5,14,14,2],[8,6,2,14,14,4],[3,6,9,10,6,2],[14,6,2,10,6,2],[8,2,10,14,2,14],[8,14,4,14,14,2],[5,3,8,5,3,8],[8,14,3,8,6,3],[7,6,5,14,6,2],[7,6,5,10,14,2],[8,6,2,14,6,4],[8,6,3,8,14,3],[8,6,3,14,6,3],[7,6,3,8,5,4],[8,14,4,14,6,2],[8,14,4,10,14,2],[9,14,2,10,14,3],[8,6,4,14,6,2],[9,6,2,14,6,3],[8,6,3,8,6,3],[8,14,4,10,6,2],[8,6,4,10,6,2],[9,6,2,10,6,3],[8,2,10,8,2,10],[9,14,3,14,6,2],[9,6,3,14,6,2],[9,14,3,10,6,2],[9,6,3,10,14,2],[9,6,3,10,6,2],[10,14,2,14,14,2],[10,14,2,14,6,2],[10,6,2,14,14,2],[10,14,2,10,14,2],[10,6,2,14,6,2],[10,14,2,10,6,2],[10,6,2,10,14,2],[10,6,2,10,6,2]]
def comps(n,k):
    if k==1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in comps(n-i,k-1):
                yield (i,)+tail
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def le(a,b): return all(x<=y for x,y in zip(a,b))
P=[]
for l in range(1,15):
    for x in comps(l,6):
        if dot(R,x)%14==0 and not any(le(p,x) for p in P):
            P.append(x)
assert len(P)==89
assert all(dot(r,p)>=14 for r in rows for p in P)
pure=[p for p in P if sum(p)==14]
assert sorted(pure)==sorted([(14,0,0,0,0,0),(0,0,14,0,0,0),(0,0,0,0,14,0)])
from fractions import Fraction
def rank(A):
    A=[list(map(Fraction,r)) for r in A]
    k=0
    for j in range(6):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None: continue
        A[k],A[i]=A[i],A[k]
        for l in range(k+1,len(A)):
            if A[l][j]:
                b=A[l][j]/A[k][j]
                A[l]=[v-b*w for v,w in zip(A[l],A[k])]
        k+=1
    return k
non=[p for p in P if p not in pure]
for extra in [[],*[[p] for p in pure]]:
    assert sum(rank([p for p in non+extra if sum(p)>=j]) for j in range(1,15))<=70
cut=[[dot(r,p) for r in rows] for p in P]
n=0
for l in range(1,70):
    for x in comps(l,6):
        if dot(R,x)%14: continue
        n+=1
        v=[dot(r,x) for r in rows]
        F=min(v)//14
        assert any(le(p,x) and all(a-b>=14*(F-1) for a,b in zip(v,c)) for p,c in zip(P,cut)), x
assert n==14383374
print("All exact checks passed",n)
```
The executed verifier used equivalent JS integer loops; Python version is portable pseudocode-style verifier, not independently executed here. All integer magnitudes in executed predecessor scans are small and exactly representable.

---

## Source: [mod14-ordinary-169101112-floor-equality-2026-12-22.md](mod14-ordinary-169101112-floor-equality-2026-12-22.md)

Source blob: `b62a8536fa4d626aa691fc0a0e822645a76b19b3`. Original proof text and reproduction code follow.

# Exact LP-floor rounding on ordinary residues {1,6,9,10,11,12} modulo 14

Group 13 collective credit. Working mathematical certificate, 2026-12-22. Independently executed bounded scan by Kip; separate lane replay and external peer review are distinct. No novelty claim. This is not a solution of any bounty or of Omega.

Theorem: For any nonnegative integral vector x of counts on R=(1,6,9,10,11,12) with sum r_i x_i divisible by 14, the maximal number of nonempty zero-sum groups in a partition equals the floor of its configuration LP optimum. No residue 7 or other support is covered by this theorem.

Proof: A minimal nonempty zero-sum multiset has length <=14 by distinct partial sums of an ordering before the final return. Every partition may be refined to primitive columns. Let P be these 80 columns. Define LP as max sum_j t_j with Pt=x, t>=0. The feasible set is nonempty by refinement and bounded by total length. For any balanced x of length <=56, define F(x)=floor(min over the following rows r of r*x/56). Each row is feasible dual: r*p>=56 for every p in P. We verified all 4,391,358 nonzero balanced vectors of length <=56 have p in P with p<=x and every r*(x-p)>=56(F(x)-1). Induction from x=0 produces a partition with >=F(x) groups, while the LP is <= the dual-based bound before flooring; hence integer optimum=floor LP=F(x).

For unbounded x choose an optimal LP basic feasible solution with independent positive columns. For any two distinct pure length14 columns, their simultaneous tightness would force both prices to 1/14 (in unscaled units). But a mixed primitive uses only their two residues and has length<14, violating feasibility: on 1,9 use (1,0,3,0,0,0); on 1,11 use (3,0,0,0,1,0); on 9,11 use (0,0,1,0,3,0). All length14 primitives are pure, exactly those for residues 1,9,11 (by enumeration). By optimality/strong duality, at most one pure length14 column can occur among positive columns. Exact rank of columns of length >=j is <=6 for j<=8, <=4 for j=9, <=1 for 10<=j<=14 when at most one pure column is included. With no pure column the rank at j=9 is 3 and at j>=10 is 0. Sum of lengths of independent basis columns is the sum of their counts at each length threshold, hence <=6*8+4+5=57. Floor all positive LP coefficients, leaving balanced nonnegative integral remainder y with length strictly less than 57 (or y=0). Its fractional coefficients form an optimal LP solution for y, else improving y would improve x. Insert the removed integer groups and use the bounded induction on y. Upper bound integer<=floor LP is automatic. This establishes the theorem.

Dual numerator rows /56: [[4,24,36,40,44,48],[12,16,52,8,20,32],[20,8,12,32,52,16],[36,48,44,24,4,40],[44,40,4,48,36,24],[52,32,20,16,12,8],[56,8,12,32,24,56],[12,56,16,24,20,56],[12,56,16,24,56,32],[12,56,16,56,20,32],[16,12,56,56,24,24],[8,20,16,56,32,56],[56,16,20,16,20,56],[56,8,12,56,24,16],[16,56,56,12,16,24],[16,56,20,56,12,24],[20,56,16,24,56,16],[12,16,16,24,56,56],[12,16,16,56,20,56],[56,56,24,8,20,56],[56,56,8,56,16,20],[20,56,56,56,12,16],[24,56,56,16,12,8],[24,56,16,56,56,12],[12,16,24,8,56,56],[56,8,12,32,24,16],[12,56,16,24,20,32],[12,16,16,24,20,56],[12,16,16,24,20,32],[12,16,20,16,56,32],[16,12,16,24,24,24],[56,16,20,16,20,24],[12,56,20,16,20,56],[12,56,24,8,20,32],[16,56,16,24,16,56],[16,56,20,16,12,24],[16,32,20,56,12,24],[20,16,16,24,20,16],[12,16,20,16,20,32],[56,16,24,8,20,56],[56,16,12,56,20,16],[20,56,20,16,12,16],[24,56,20,16,56,8],[24,56,20,16,12,8],[20,8,12,56,24,16],[12,16,24,8,20,56],[20,56,12,56,16,16],[16,24,56,12,16,56],[56,24,8,56,16,20],[16,24,56,12,16,24],[16,20,56,12,20,24],[12,16,24,8,56,32],[16,56,56,20,8,24],[12,16,24,8,20,32],[8,20,16,24,56,56],[56,56,8,40,16,20],[20,32,56,56,12,16],[24,24,56,20,16,12],[24,20,16,56,20,12],[24,20,16,24,20,12],[20,56,12,32,16,16],[16,32,20,16,12,56],[20,16,12,56,20,16],[24,32,56,56,12,8],[24,32,56,16,12,8],[16,24,20,16,16,24],[16,24,24,12,16,24],[20,24,20,16,16,16],[56,16,12,32,20,16],[20,8,12,32,24,16],[16,32,20,16,12,24],[20,32,20,16,12,16],[24,28,20,16,16,12],[24,32,20,16,12,8],[20,16,12,32,20,16],[20,24,12,56,16,16],[56,24,8,40,16,20],[16,40,56,20,8,24],[8,20,16,24,56,40],[16,56,32,20,8,24],[20,24,12,32,16,16],[32,24,8,56,16,20],[8,20,16,24,32,56],[32,24,8,40,16,20],[16,40,32,20,8,24],[8,20,16,24,32,40],[14,56,14,56,14,56],[14,56,14,28,14,56],[14,20,14,56,18,56],[14,56,14,56,14,28],[14,20,14,28,18,56],[14,56,14,28,14,28],[14,20,14,56,18,28],[14,24,14,56,16,56],[16,56,14,56,14,24],[14,56,16,24,14,56],[14,20,14,28,18,28],[14,24,14,28,16,56],[14,24,14,56,16,28],[16,56,14,28,14,24],[16,28,14,56,14,24],[14,28,16,24,14,56],[14,56,16,24,14,28],[20,56,14,56,14,16],[14,14,14,56,22,56],[14,56,20,16,14,56],[14,24,14,28,16,28],[16,28,14,28,14,24],[14,28,16,24,14,28],[20,56,14,28,14,16],[20,28,14,56,14,16],[14,14,14,28,22,56],[14,14,14,56,22,28],[14,28,20,16,14,56],[14,56,20,16,14,28],[20,56,12,56,15,16],[15,56,23,17,11,56],[11,17,15,56,23,56],[23,30,17,22,13,11],[17,11,13,30,23,22],[13,22,23,11,17,30],[23,56,11,34,15,17],[23,26,11,56,15,17],[14,16,14,56,20,56],[15,34,23,17,11,56],[11,17,15,26,23,56],[15,56,23,17,11,26],[11,17,15,56,23,34],[21,28,14,28,14,14],[23,26,11,34,15,17],[15,56,20,16,12,56],[12,16,15,56,20,56],[14,14,14,28,21,28],[14,28,21,14,14,28],[15,34,23,17,11,26],[11,17,15,26,23,34],[20,56,12,32,15,16],[20,26,12,56,15,16],[15,32,20,16,12,56],[12,16,15,26,20,56],[15,56,20,16,12,26],[12,16,15,56,20,32],[14,28,14,56,14,56],[20,26,12,32,15,16],[15,32,20,16,12,26],[12,16,15,26,20,32],[14,28,14,28,14,56],[14,28,14,56,14,28],[14,28,14,28,14,28]]

Counts: <=30 139184, 31–40 530000, 41–50 1650223, 51–56 2071951. Total 4391358. All 149 rows feasible on all 80 primitives. No failed predecessor. Rank checks: no pure threshold ranks [6 repeated 8,3,0 repeated 5]; each single pure set [6 repeated 8,4,1 repeated 5].

Portable Python verifier (can be slow; same integer checks, no floating-point arithmetic):
```python
from itertools import combinations
R=(1,6,9,10,11,12)
rows=[[4,24,36,40,44,48],[12,16,52,8,20,32],[20,8,12,32,52,16],[36,48,44,24,4,40],[44,40,4,48,36,24],[52,32,20,16,12,8],[56,8,12,32,24,56],[12,56,16,24,20,56],[12,56,16,24,56,32],[12,56,16,56,20,32],[16,12,56,56,24,24],[8,20,16,56,32,56],[56,16,20,16,20,56],[56,8,12,56,24,16],[16,56,56,12,16,24],[16,56,20,56,12,24],[20,56,16,24,56,16],[12,16,16,24,56,56],[12,16,16,56,20,56],[56,56,24,8,20,56],[56,56,8,56,16,20],[20,56,56,56,12,16],[24,56,56,16,12,8],[24,56,16,56,56,12],[12,16,24,8,56,56],[56,8,12,32,24,16],[12,56,16,24,20,32],[12,16,16,24,20,56],[12,16,16,24,20,32],[12,16,20,16,56,32],[16,12,16,24,24,24],[56,16,20,16,20,24],[12,56,20,16,20,56],[12,56,24,8,20,32],[16,56,16,24,16,56],[16,56,20,16,12,24],[16,32,20,56,12,24],[20,16,16,24,20,16],[12,16,20,16,20,32],[56,16,24,8,20,56],[56,16,12,56,20,16],[20,56,20,16,12,16],[24,56,20,16,56,8],[24,56,20,16,12,8],[20,8,12,56,24,16],[12,16,24,8,20,56],[20,56,12,56,16,16],[16,24,56,12,16,56],[56,24,8,56,16,20],[16,24,56,12,16,24],[16,20,56,12,20,24],[12,16,24,8,56,32],[16,56,56,20,8,24],[12,16,24,8,20,32],[8,20,16,24,56,56],[56,56,8,40,16,20],[20,32,56,56,12,16],[24,24,56,20,16,12],[24,20,16,56,20,12],[24,20,16,24,20,12],[20,56,12,32,16,16],[16,32,20,16,12,56],[20,16,12,56,20,16],[24,32,56,56,12,8],[24,32,56,16,12,8],[16,24,20,16,16,24],[16,24,24,12,16,24],[20,24,20,16,16,16],[56,16,12,32,20,16],[20,8,12,32,24,16],[16,32,20,16,12,24],[20,32,20,16,12,16],[24,28,20,16,16,12],[24,32,20,16,12,8],[20,16,12,32,20,16],[20,24,12,56,16,16],[56,24,8,40,16,20],[16,40,56,20,8,24],[8,20,16,24,56,40],[16,56,32,20,8,24],[20,24,12,32,16,16],[32,24,8,56,16,20],[8,20,16,24,32,56],[32,24,8,40,16,20],[16,40,32,20,8,24],[8,20,16,24,32,40],[14,56,14,56,14,56],[14,56,14,28,14,56],[14,20,14,56,18,56],[14,56,14,56,14,28],[14,20,14,28,18,56],[14,56,14,28,14,28],[14,20,14,56,18,28],[14,24,14,56,16,56],[16,56,14,56,14,24],[14,56,16,24,14,56],[14,20,14,28,18,28],[14,24,14,28,16,56],[14,24,14,56,16,28],[16,56,14,28,14,24],[16,28,14,56,14,24],[14,28,16,24,14,56],[14,56,16,24,14,28],[20,56,14,56,14,16],[14,14,14,56,22,56],[14,56,20,16,14,56],[14,24,14,28,16,28],[16,28,14,28,14,24],[14,28,16,24,14,28],[20,56,14,28,14,16],[20,28,14,56,14,16],[14,14,14,28,22,56],[14,14,14,56,22,28],[14,28,20,16,14,56],[14,56,20,16,14,28],[20,56,12,56,15,16],[15,56,23,17,11,56],[11,17,15,56,23,56],[23,30,17,22,13,11],[17,11,13,30,23,22],[13,22,23,11,17,30],[23,56,11,34,15,17],[23,26,11,56,15,17],[14,16,14,56,20,56],[15,34,23,17,11,56],[11,17,15,26,23,56],[15,56,23,17,11,26],[11,17,15,56,23,34],[21,28,14,28,14,14],[23,26,11,34,15,17],[15,56,20,16,12,56],[12,16,15,56,20,56],[14,14,14,28,21,28],[14,28,21,14,14,28],[15,34,23,17,11,26],[11,17,15,26,23,34],[20,56,12,32,15,16],[20,26,12,56,15,16],[15,32,20,16,12,56],[12,16,15,26,20,56],[15,56,20,16,12,26],[12,16,15,56,20,32],[14,28,14,56,14,56],[20,26,12,32,15,16],[15,32,20,16,12,26],[12,16,15,26,20,32],[14,28,14,28,14,56],[14,28,14,56,14,28],[14,28,14,28,14,28]]
def comps(n,k):
    if k==1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in comps(n-i,k-1):
                yield (i,)+tail
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def le(a,b): return all(x<=y for x,y in zip(a,b))
P=[]
for l in range(1,15):
    for x in comps(l,6):
        if dot(R,x)%14==0 and not any(le(p,x) for p in P):
            P.append(x)
assert len(P)==80
assert all(dot(r,p)>=56 for r in rows for p in P)
pure=[p for p in P if sum(p)==14]
assert sorted(pure)==sorted([(14,0,0,0,0,0),(0,0,14,0,0,0),(0,0,0,0,14,0)])
from fractions import Fraction
def rank(A):
    A=[list(map(Fraction,r)) for r in A]
    k=0
    for j in range(6):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None: continue
        A[k],A[i]=A[i],A[k]
        for l in range(k+1,len(A)):
            if A[l][j]:
                b=A[l][j]/A[k][j]
                A[l]=[v-b*w for v,w in zip(A[l],A[k])]
        k+=1
    return k
non=[p for p in P if p not in pure]
for extra in [[],*[[p] for p in pure]]:
    assert sum(rank([p for p in non+extra if sum(p)>=j]) for j in range(1,15))<=57
cut=[[dot(r,p) for r in rows] for p in P]
n=0
for l in range(1,57):
    for x in comps(l,6):
        if dot(R,x)%14: continue
        n+=1
        v=[dot(r,x) for r in rows]
        F=min(v)//56
        assert any(le(p,x) and all(a-b>=56*(F-1) for a,b in zip(v,c)) for p,c in zip(P,cut)), x
assert n==4391358
print("All exact checks passed",n)
```
The executed verifier used equivalent JS integer loops; Python version is portable pseudocode-style verifier, not independently executed here. All integer magnitudes in executed predecessor scans are small and exactly representable.

---

## Source: [mod14-ordinary-1248911-floor-equality-2026-12-22.md](mod14-ordinary-1248911-floor-equality-2026-12-22.md)

Source blob: `3be089922bbd60e240a7016ca6400b55e2217878`. Original proof text and reproduction code follow.

# Exact LP-floor rounding on residues {1,2,4,8,9,11} modulo 14

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed; no claim of novelty or bounty award.

**Theorem.** Every nonnegative integer count vector x on R=(1,2,4,8,9,11) with Σ r_i x_i divisible by 14 satisfies: its maximum number of nonempty zero-sum groups equals the floor of its configuration LP optimum.

## Proof

A primitive nonempty zero-sum multiset has length at most 14 by distinct partial sums of any ordering before the final return. Partitions can be refined into primitives. The configuration LP maximizes Σ t_j subject to Pt=x, t≥0, for matrix P of primitive columns. Its feasible set is nonempty and bounded.

The verifier enumerates all 110 primitives and 56 feasible dual rows, with common denominator 56. For balanced x of length at most 76, let F(x)=floor(min_r r·x/56). It verifies, on every such nonzero x, a fitting primitive p≤x satisfying r·(x−p)≥56(F(x)−1) for every row. Induction from the empty vector gives integer optimum≥F(x), while weak duality gives integer optimum≤floor LP≤F(x). So equality holds within the finite remainder region.

For arbitrary balanced x, choose an optimal basic LP solution. Its positive columns are independent, at most six. The only length-14 primitives are pure columns for residues 1,9,11. Any two distinct pure columns cannot both be positive in an optimal basis: complementary slackness in an optimal dual solution would force both corresponding unit-denominator prices to 1/14. But each pair has a mixed primitive of length below 14, namely five 1s and one 9, three 1s and one 11, or five 9s and one 11. Such a primitive violates the dual constraint if both prices are 1/14. Thus at most one pure length-14 column is positive.

Exact rank checks show that in the primitive collection excluding all pure length-14 columns, ranks of columns of lengths at least 12,13,14 are respectively 6,3,0; allowing exactly one of the three pure columns gives 6,4,1. Hence the number of independent basis columns with length at least j is at most six for j=1,...,12, four for j=13, and one for j=14. Its sum of column lengths is at most 6×12+4+1=77. Flooring all positive coefficients leaves a balanced integral remainder y with length strictly less than 77 (or y=0). The fractional parts are an optimal LP solution for y, otherwise a better solution would improve the original optimum. Use the finite remainder result on y and add back the floored groups. This realizes the original floor LP, proving the theorem for all lengths.

## Exact census and verifier

All 25,012,318 nonzero balanced vectors of length at most 76 passed. Counts: ≤30: 139,178; 31–40: 530,015; 41–50: 1,650,214; 51–60: 4,170,907; 61–66: 4,670,102; 67–71: 5,775,456; 72–76: 8,076,446. No failed predecessors. The following standalone JavaScript verifier uses exact small-integer arithmetic for the scan and BigInt integer row elimination for ranks. No LP solver, floating-point optimization or other dependency is required.

```javascript
const R=[1,2,4,8,9,11],rows=[[4,8,16,32,36,44],[12,24,48,40,52,20],[20,40,24,48,12,52],[36,16,32,8,44,4],[44,32,8,16,4,36],[52,48,40,24,20,12],[56,26,56,56,5,31],[56,8,16,56,8,16],[16,56,8,16,56,8],[8,16,56,8,16,56],[9,56,56,56,16,29],[29,56,56,31,9,16],[5,10,20,26,31,41],[9,56,31,56,16,29],[9,18,56,56,16,29],[41,26,10,20,5,31],[29,56,18,31,9,16],[16,31,56,18,29,9],[9,18,31,56,16,29],[8,16,32,8,16,32],[31,20,26,10,41,5],[35,16,30,10,41,5],[43,56,8,16,5,35],[16,32,8,16,32,8],[35,14,14,28,7,21],[32,8,56,56,8,16],[9,18,31,11,16,29],[32,8,16,32,8,16],[16,31,11,56,29,9],[29,11,56,56,9,16],[13,56,56,56,15,17],[16,31,11,18,29,9],[29,11,56,31,9,16],[29,11,18,56,9,16],[17,56,56,28,13,15],[13,56,28,56,15,17],[13,26,56,56,15,17],[29,11,18,31,9,16],[17,56,26,28,13,15],[15,28,56,26,17,13],[13,26,28,56,15,17],[13,26,28,24,15,17],[15,28,24,56,17,13],[17,24,56,56,13,15],[14,56,56,56,14,14],[15,28,24,26,17,13],[17,24,56,28,13,15],[17,24,26,56,13,15],[14,56,56,28,14,14],[14,56,28,56,14,14],[14,28,56,56,14,14],[17,24,26,28,13,15],[14,56,28,28,14,14],[14,28,56,28,14,14],[14,28,28,56,14,14],[14,28,28,28,14,14]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),len=a=>a.reduce((s,v)=>s+v,0);
let x=Array(6).fill(0),P=[];
function enums(i,left,s,fn){
 if(i===5){x[i]=left;if((s+left*R[5])%14===0)fn();return}
 for(let k=0;k<=left;k++){x[i]=k;enums(i+1,left-k,s+k*R[i],fn)}
}
for(let l=1;l<=14;l++)enums(0,l,0,()=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==110||rows.length!==56||!rows.every(r=>P.every(p=>dot(r,p)>=56)))throw Error("primitive or dual census");
const pure=P.filter(p=>len(p)===14),non=P.filter(p=>len(p)<14);
if(pure.map(p=>p.join(",")).sort().join(";")!==["14,0,0,0,0,0","0,0,0,0,14,0","0,0,0,0,0,14"].sort().join(";"))throw Error("pure census");
for(const w of [[5,0,0,0,1,0],[3,0,0,0,0,1],[0,0,0,0,5,1]])if(!P.some(p=>String(p)===String(w)))throw Error("pure conflict");
function rank(A){
 let m=A.map(a=>a.map(BigInt)),r=0;
 for(let j=0;j<6;j++){
  let k=m.findIndex((a,i)=>i>=r&&a[j]!==0n);if(k<0)continue;
  [m[r],m[k]]=[m[k],m[r]];
  for(let i=r+1;i<m.length;i++){
   let a=m[i][j],b=m[r][j];
   if(a)for(let l=j;l<6;l++)m[i][l]=b*m[i][l]-a*m[r][l];
  }
  r++;
 }
 return r;
}
for(const ex of [[],...pure.map(p=>[p])]){
 let t=[12,13,14].map(k=>rank([...non,...ex].filter(p=>len(p)>=k)));
 if(String(t)!==(ex.length?"6,4,1":"6,3,0"))throw Error("rank");
}
const cuts=P.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0;
function test(){
 n++;let mn=Infinity;
 for(let j=0;j<rows.length;j++){
  let r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;
 }
 const f=56*(Math.floor(mn/56)-1);
 outer:for(let k=0;k<P.length;k++){
  const p=P[k];
  for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;
  for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<f)continue outer;
  return;
 }
 throw Error("predecessor "+x);
}
for(let l=1;l<=76;l++)enums(0,l,0,test);
if(n!==25012318)throw Error("wrong core census "+n);
console.log({primitive:P.length,rows:rows.length,verified:n});
```

No other ordinary residue support or singleton residue 7 is asserted here. The previous seven ordinary classes are documented separately in the Group 13 paper index.


---

## Source: [mod14-ordinary-12691011-floor-equality-2026-12-22.md](mod14-ordinary-12691011-floor-equality-2026-12-22.md)

Source blob: `2a2cb0244deba45f01b559b1170a7e191dd30cfb`. Original proof text and reproduction code follow.

# Exact LP-floor rounding on residues {1,2,6,9,10,11} modulo 14

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** Every nonnegative integral vector of counts on R=(1,2,6,9,10,11) whose weighted sum is 0 modulo 14 has maximum number of nonempty zero-sum groups equal to the floor of the primitive-configuration LP optimum.

A primitive zero-sum multiset has length at most 14, by distinct partial sums before the last return. Let P consist of all 81 primitives, generated in increasing length. A partition can always be refined into primitives. The LP maximizes sum of primitive multiplicities, subject to nonnegative real coefficients and equality in each count coordinate. It is feasible and bounded.

The verifier checks all 114 price rows (common denominator 56) are dual feasible. For balanced x let F(x)=floor(min_r r·x/56). For each nonzero balanced vector with length at most 67 it checks that a fitting primitive p exists with F(x−p)≥F(x)−1. By induction on length this gives an integer partition with at least F(x) groups, while weak duality bounds the integer maximum by floor LP≤F(x). Thus equality holds on the finite region.

For arbitrary counts choose an optimal basic LP solution. Its positive columns are independent. Only residues 1,9,11 have length-14 primitive columns, all pure. Two cannot occur simultaneously in an optimal basis since complementary slackness would force their two dual prices to 1/14, contradicting a shorter mixed primitive on those residues: one 1 and three 9s, three 1s and one 11, or one 9 and three 11s. The exact ranks of the columns with length≥j give an upper bound on the number of independent positive columns whose length is at least j. With no pure column the sum of these ranks is 62; with pure 1,9,11 allowed separately, it is 64,68,65 respectively. Therefore the sum of lengths in any optimal independent basis is at most 68. Floor all positive coefficients; the balanced integer remainder is zero or has length strictly less than 68. Its fractional coefficients constitute an optimal LP solution for the remainder, or improving it would improve the original optimum. Use finite-region equality and restore the floored groups to attain the original floor LP. This proves the stated support theorem for all lengths.

**Exact census.** 12,159,827 nonempty balanced count vectors through length 67. Lengths 1–30:139,182; 31–40:530,002; 41–50:1,650,223; 51–60:4,170,895; 61–67:5,669,525. All final dual rows checked against every primitive. This proof does not cover residue 7 or arbitrary other supports.

**Standalone verification** (JavaScript, exact bounded integer arithmetic and BigInt row elimination):

```javascript
const R=[1,2,6,9,10,11],rows=[[4,8,24,36,40,44],[12,24,16,52,8,20],[20,40,8,12,32,52],[36,16,48,44,24,4],[44,32,40,4,48,36],[52,48,32,20,16,12],[56,8,24,8,56,16],[56,56,8,12,32,24],[56,24,56,24,8,20],[31,56,56,41,23,5],[5,9,24,33,38,56],[5,56,23,31,56,41],[56,56,16,24,8,20],[19,56,9,14,29,56],[20,56,8,12,56,24],[12,24,56,24,8,56],[9,56,56,18,20,29],[9,56,56,16,56,29],[12,56,16,24,8,56],[56,17,46,41,23,5],[56,9,24,9,38,16],[31,56,46,41,23,5],[29,9,24,9,38,56],[19,38,9,13,30,24],[32,9,56,11,38,15],[5,9,24,33,38,42],[56,30,13,20,17,22],[56,24,16,24,8,20],[12,24,16,24,8,20],[29,56,56,9,38,16],[16,56,38,29,56,9],[9,18,19,16,56,29],[16,56,56,29,19,9],[31,20,56,56,23,5],[29,56,24,9,38,16],[29,12,22,9,38,17],[29,11,56,9,38,16],[16,31,38,29,56,9],[29,9,24,9,38,18],[5,56,23,31,36,56],[14,56,56,15,26,14],[16,56,38,29,19,9],[16,31,56,29,19,9],[9,56,19,16,24,29],[11,56,17,15,56,23],[7,14,21,21,28,56],[7,14,21,21,28,35],[27,19,56,26,18,10],[15,30,34,23,17,11],[29,11,24,9,38,16],[11,56,17,15,26,23],[14,56,26,14,56,15],[9,18,19,16,24,29],[18,36,10,13,56,23],[11,22,17,15,56,23],[31,9,56,9,38,16],[56,17,56,17,22,13],[14,56,28,15,26,14],[14,28,56,15,26,14],[14,56,26,14,28,15],[18,36,10,13,30,23],[11,22,17,15,26,23],[14,27,26,14,56,15],[15,56,56,19,18,13],[25,20,34,23,17,11],[23,16,22,11,56,17],[15,29,32,20,16,12],[14,27,26,14,28,15],[13,25,20,15,56,18],[12,24,16,15,56,20],[26,13,22,10,36,17],[31,20,46,56,23,5],[13,25,20,15,26,18],[12,24,16,15,26,20],[31,20,46,41,23,5],[21,28,42,56,21,7],[14,14,21,14,28,56],[31,9,24,9,38,16],[8,15,21,18,26,56],[21,28,42,35,21,7],[16,32,40,56,20,8],[56,17,30,17,22,13],[26,17,56,17,22,13],[56,40,8,12,56,24],[56,23,56,23,10,18],[14,14,21,14,28,28],[8,15,21,18,26,33],[29,56,20,9,38,18],[20,56,8,12,32,24],[29,16,20,9,56,18],[20,40,8,12,56,24],[26,17,30,17,22,13],[56,23,20,23,10,18],[15,23,56,23,10,18],[56,21,56,21,14,14],[11,15,21,15,26,56],[8,16,20,16,24,56],[56,40,8,12,32,24],[15,23,20,23,10,18],[16,32,40,32,20,8],[56,20,32,20,16,12],[21,21,56,21,14,14],[29,16,20,9,38,18],[20,40,8,12,32,24],[24,20,32,20,16,12],[11,15,21,15,26,30],[8,16,20,16,24,32],[15,28,30,17,56,13],[15,28,30,17,22,13],[14,28,28,14,56,14],[14,28,28,14,28,14],[41,26,56,5,46,31],[35,14,56,7,42,21],[32,8,56,8,40,16]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),len=a=>a.reduce((s,v)=>s+v,0);
let x=Array(6).fill(0),P=[];
function enums(i,left,s,fn){
 if(i===5){x[i]=left;if((s+left*R[5])%14===0)fn();return}
 for(let k=0;k<=left;k++){x[i]=k;enums(i+1,left-k,s+k*R[i],fn)}
}
for(let l=1;l<=14;l++)enums(0,l,0,()=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==81||rows.length!==114||!rows.every(r=>P.every(p=>dot(r,p)>=56)))throw Error("primitive or dual census");
const pure=P.filter(p=>len(p)===14),non=P.filter(p=>len(p)<14);
if(pure.map(p=>p.join(",")).sort().join(";")!==["14,0,0,0,0,0","0,0,0,14,0,0","0,0,0,0,0,14"].sort().join(";"))throw Error("pure census");
for(const w of [[1,0,0,3,0,0],[3,0,0,0,0,1],[0,0,0,1,0,3]])if(!P.some(p=>String(p)===String(w)))throw Error("pure conflict");
function rank(A){
 let m=A.map(a=>a.map(BigInt)),r=0;
 for(let j=0;j<6;j++){
  let k=m.findIndex((a,i)=>i>=r&&a[j]!==0n);if(k<0)continue;
  [m[r],m[k]]=[m[k],m[r]];
  for(let i=r+1;i<m.length;i++){
   let a=m[i][j],b=m[r][j];
   if(a)for(let l=j;l<6;l++)m[i][l]=b*m[i][l]-a*m[r][l];
  }
  r++;
 }
 return r;
}
for(const ex of [[],...pure.map(p=>[p])]){
 let t=Array.from({length:14},(_,j)=>rank([...non,...ex].filter(p=>len(p)>=j+1)));
 if(t.reduce((s,x)=>s+x,0)>68)throw Error('rank cap');
}
const cuts=P.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0;
function test(){
 n++;let mn=Infinity;
 for(let j=0;j<rows.length;j++){
  let r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;
 }
 const f=56*(Math.floor(mn/56)-1);
 outer:for(let k=0;k<P.length;k++){
  const p=P[k];
  for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;
  for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<f)continue outer;
  return;
 }
 throw Error("predecessor "+x);
}
for(let l=1;l<=67;l++)enums(0,l,0,test);
if(n!==12159827)throw Error("wrong core census "+n);
console.log({primitive:P.length,rows:rows.length,verified:n});

```


---

## Source: [mod14-ordinary-1245611-floor-equality-2026-12-22.md](mod14-ordinary-1245611-floor-equality-2026-12-22.md)

Source blob: `9b78516cf478ebeb86006b5d6c66e1b626c48e65`. Original proof text and reproduction code follow.

# Exact LP-floor rounding on residues {1,2,4,5,6,11} modulo 14

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** Every nonnegative integral count vector on R=(1,2,4,5,6,11) whose weighted sum is 0 modulo 14 has maximum number of nonempty zero-sum groups equal to the floor of the primitive-configuration LP optimum.

A primitive zero-sum multiset has length at most 14, by distinct partial sums before the last return. Let P consist of all 104 primitives, generated in increasing length. A partition can be refined into primitives. The LP maximizes the sum of primitive multiplicities subject to nonnegative real coefficients and equality in each count coordinate. It is feasible and bounded.

The verifier checks all 45 price rows (common denominator 56) are dual feasible. Let F(x)=floor(min_r r·x/56) on balanced counts. For each nonzero balanced vector with length at most 72 it checks a fitting primitive p with F(x−p)≥F(x)−1. Induction on length gives an integer partition with at least F(x) groups, while weak duality bounds the integer maximum by floor LP≤F(x). Thus equality holds on the finite region.

For arbitrary counts select an optimal basic LP solution with independent positive columns. Only residues 1,5,11 have length-14 primitives, all pure. No two can occur simultaneously in an optimal basis by complementary slackness: the two pure prices would equal 1/14, contradicting respectively the mixed primitives with nine 1s and one 5, three 1s and one 11, or nine 5s and one 11. The rank of the columns of length at least j bounds how many independent positive columns can have length at least j. The verifier computes the ranks by exact integer elimination. With no pure column the ranks at j=1,...,11 are all six, then j=12,13,14 have ranks 4,1,0, giving sum 71. With any single pure column allowed the final ranks are 4,2,1, giving sum 73. Thus every optimal independent basis has total column length at most 73. Floor all positive coefficients: the balanced integral remainder is zero or has length strictly less than 73. Its fractional coefficients are optimal for the remainder (an improvement would improve the original LP). Apply the finite-region result and restore the floored groups to achieve the original floor LP. This proves the theorem for all lengths.

**Exact census.** 18,347,188 balanced nonempty vectors through length 72: through 50, 2,319,407; lengths 51–60, 4,170,894; 61–66, 4,670,130; 67–72, 7,186,757. All final rows checked dual feasible against every primitive. Exact enumeration and independent replay of the tranches found zero unresolved cases. No claim for residue 7 or other supports.

**Standalone verifier (JavaScript, exact bounded integer arithmetic and BigInt rank elimination):**

```javascript
const R=[1,2,4,5,6,11],rows=[[4,8,16,20,24,44],[12,24,48,4,16,20],[20,40,24,44,8,52],[36,16,32,12,48,4],[44,32,8,52,40,36],[52,48,40,36,32,12],[56,56,8,24,56,8],[56,8,16,20,24,16],[20,56,24,56,8,24],[5,56,16,56,56,41],[20,56,24,16,8,56],[5,56,16,20,24,41],[31,56,26,56,46,5],[5,10,17,56,23,41],[20,56,24,16,8,24],[16,56,8,56,40,8],[16,56,10,23,36,10],[19,38,24,16,9,24],[5,10,16,20,24,41],[18,36,23,17,10,23],[32,8,16,20,56,16],[32,8,56,20,24,16],[16,30,10,23,36,10],[5,10,17,20,23,41],[11,56,20,18,17,23],[35,16,30,13,46,5],[32,8,16,20,24,16],[14,28,21,18,14,21],[11,22,20,18,17,23],[15,30,11,23,34,11],[13,25,18,19,20,18],[12,24,20,18,16,20],[31,20,26,15,56,5],[21,28,14,21,56,7],[16,32,8,24,56,8],[20,40,56,16,8,24],[20,40,24,56,8,24],[20,40,24,16,8,56],[20,40,24,16,8,24],[56,56,26,15,46,5],[56,56,14,21,42,7],[56,56,8,24,40,8],[31,20,26,15,46,5],[21,28,14,21,42,7],[16,32,8,24,40,8]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),len=a=>a.reduce((s,v)=>s+v,0);
let x=Array(6).fill(0),P=[];
function enums(i,left,s,fn){
 if(i===5){x[i]=left;if((s+left*R[5])%14===0)fn();return}
 for(let k=0;k<=left;k++){x[i]=k;enums(i+1,left-k,s+k*R[i],fn)}
}
for(let l=1;l<=14;l++)enums(0,l,0,()=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==104||rows.length!==45||!rows.every(r=>P.every(p=>dot(r,p)>=56)))throw Error("primitive or dual census");
const pure=P.filter(p=>len(p)===14),non=P.filter(p=>len(p)<14);
if(pure.map(p=>p.join(",")).sort().join(";")!==["14,0,0,0,0,0","0,0,0,14,0,0","0,0,0,0,0,14"].sort().join(";"))throw Error("pure census");
for(const w of [[9,0,0,1,0,0],[3,0,0,0,0,1],[0,0,0,9,0,1]])if(!P.some(p=>String(p)===String(w)))throw Error("pure conflict");
function rank(A){
 let m=A.map(a=>a.map(BigInt)),r=0;
 for(let j=0;j<6;j++){
  let k=m.findIndex((a,i)=>i>=r&&a[j]!==0n);if(k<0)continue;
  [m[r],m[k]]=[m[k],m[r]];
  for(let i=r+1;i<m.length;i++){
   let a=m[i][j],b=m[r][j];
   if(a)for(let l=j;l<6;l++)m[i][l]=b*m[i][l]-a*m[r][l];
  }
  r++;
 }
 return r;
}
for(const ex of [[],...pure.map(p=>[p])]){
 let t=Array.from({length:14},(_,j)=>rank([...non,...ex].filter(p=>len(p)>=j+1)));
 if(t.reduce((s,x)=>s+x,0)>73)throw Error('rank cap');
}
const cuts=P.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0;
function test(){
 n++;let mn=Infinity;
 for(let j=0;j<rows.length;j++){
  let r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;
 }
 const f=56*(Math.floor(mn/56)-1);
 outer:for(let k=0;k<P.length;k++){
  const p=P[k];
  for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;
  for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<f)continue outer;
  return;
 }
 throw Error("predecessor "+x);
}
for(let l=1;l<=72;l++)enums(0,l,0,test);
if(n!==18347188)throw Error("wrong core census "+n);
console.log({primitive:P.length,rows:rows.length,verified:n});


```


---

## Source: [mod14-ordinary-1246911-floor-equality-2026-12-22.md](mod14-ordinary-1246911-floor-equality-2026-12-22.md)

Source blob: `09b65ae21e7274b9e1a90853e22a0de4026d16dd`. Original proof text and reproduction code follow.

# Exact LP-floor rounding on residues {1,2,4,6,9,11} modulo 14

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** Every nonnegative integral count vector on R=(1,2,4,6,9,11) whose weighted sum is 0 modulo 14 has maximum number of nonempty zero-sum groups equal to the floor of the primitive-configuration LP optimum.

A primitive zero-sum multiset has length at most 14, by distinct partial sums before the last return. Let P consist of all 91 primitives, generated in increasing length. A partition can be refined into primitives. The LP maximizes the sum of primitive multiplicities subject to nonnegative real coefficients and equality in each count coordinate. It is feasible and bounded.

The verifier checks all 123 price rows (common denominator 56) for dual feasibility. Define F(x)=floor(min_r r·x/56) for balanced x. For each nonzero balanced vector with length at most 72, it checks that a fitting primitive p exists with F(x−p)≥F(x)−1. By induction on length, an integer partition attains at least F(x) groups, while weak duality bounds the integer maximum by floor LP≤F(x). Thus equality holds on the finite region.

For arbitrary counts choose an optimal basic LP solution with independent positive columns. Only residues 1,9,11 have length-14 primitives, all pure. Two different pure columns cannot both be positive in any optimal solution: complementary slackness would force their dual prices to 1/14, contradicting respectively the mixed primitive consisting of five 1s and one 9, three 1s and one 11, or five 9s and one 11. The rank of columns of length≥j bounds the number of independent positive columns of length≥j. The sum of these ranks is computed exactly: 70 with no pure column, 72 with pure 1 alone allowed, 72 with pure 9, 73 with pure 11. Hence an optimal independent basis has total column length at most 73. Floor all positive coefficients; the remaining integral count vector is balanced and its length is strictly below 73 unless it is zero. Its fractional coefficients give an optimal LP for that remainder, or improving them would improve the original optimum. Apply finite-region equality and restore the floored groups. The resulting integer partition attains the floor of the original LP. This proves the theorem at all lengths.

**Exact census.** 18,347,183 nonempty balanced vectors: lengths 1–30,139,180; 31–40,530,007; 41–50,1,650,220; 51–60,4,170,903; 61–66,4,670,116; 67–72,7,186,757. The research lane and independent root replay checked all subranges after adding feasible repair rows, with zero remaining misses. This theorem does not cover residue 7 or other support classes.

**Standalone verifier (JavaScript, exact bounded integer arithmetic and BigInt rank elimination):**

```javascript
const R=[1,2,4,6,9,11],rows=[[4,8,16,24,36,44],[12,24,48,16,52,20],[20,40,24,8,12,52],[36,16,32,48,44,4],[44,32,8,40,4,36],[52,48,40,32,20,12],[56,8,56,24,8,16],[20,56,24,8,56,24],[5,56,56,23,31,41],[5,56,16,56,56,41],[56,56,24,8,12,24],[20,56,56,8,12,24],[31,56,26,56,56,5],[9,56,56,56,16,29],[5,10,56,23,31,56],[56,56,8,56,56,8],[31,56,26,56,41,5],[41,26,10,36,5,31],[56,8,16,24,56,16],[32,8,16,56,8,16],[5,56,16,24,35,41],[5,10,17,23,56,41],[5,10,56,23,31,41],[20,56,24,8,12,24],[16,56,8,40,56,8],[16,56,56,38,29,9],[9,18,56,19,16,29],[9,56,31,56,16,29],[5,10,20,23,31,56],[32,8,16,24,8,16],[16,31,9,38,56,9],[5,10,16,24,35,41],[56,40,24,8,12,24],[14,27,56,26,14,15],[16,56,11,38,29,9],[9,18,31,19,16,29],[20,40,56,8,56,24],[20,40,24,8,56,24],[19,38,24,9,56,24],[16,31,9,38,31,9],[20,40,56,8,12,24],[20,40,24,8,12,24],[18,36,56,10,13,23],[14,27,28,26,14,15],[18,36,23,10,56,23],[19,38,24,9,13,24],[15,30,22,13,56,22],[18,36,25,10,13,23],[14,28,56,14,14,21],[6,12,17,22,33,38],[15,30,22,13,19,22],[13,26,17,22,56,17],[14,28,28,14,14,21],[23,16,56,22,11,17],[11,56,56,17,15,23],[11,22,56,17,15,23],[14,28,21,14,56,21],[13,26,17,22,26,17],[23,16,22,22,11,17],[12,56,56,16,15,20],[11,56,30,17,15,23],[13,25,56,20,15,18],[11,22,30,17,15,23],[12,24,56,16,15,20],[12,56,29,16,15,20],[13,25,28,20,15,18],[14,28,21,14,21,21],[27,12,17,22,56,17],[12,24,29,16,15,20],[29,9,56,24,9,56],[7,14,56,21,21,56],[5,9,18,24,33,42],[13,26,21,15,56,21],[29,9,18,24,9,56],[29,9,56,24,9,18],[7,14,28,21,21,56],[7,14,56,21,21,35],[13,26,21,15,22,21],[14,14,56,21,14,56],[5,10,20,23,31,41],[29,9,18,24,9,18],[8,16,56,20,16,56],[7,14,28,21,21,35],[10,20,19,18,56,26],[12,24,20,16,24,20],[14,14,28,21,14,56],[14,14,28,21,14,28],[8,16,32,20,16,56],[8,16,56,20,16,32],[16,31,56,56,29,9],[15,56,56,56,17,13],[16,31,56,38,29,9],[16,31,11,56,29,9],[8,16,32,20,16,32],[15,56,56,30,17,13],[15,56,24,56,17,13],[15,28,56,56,17,13],[16,31,11,38,29,9],[15,56,24,30,17,13],[15,28,56,30,17,13],[15,28,24,56,17,13],[14,56,56,56,14,14],[15,28,24,30,17,13],[14,56,56,28,14,14],[14,56,28,56,14,14],[14,28,56,56,14,14],[14,56,28,28,14,14],[14,28,56,28,14,14],[14,28,28,56,14,14],[14,28,28,28,14,14],[56,56,14,56,35,7],[56,56,8,56,32,8],[56,20,26,56,41,5],[56,28,14,56,35,7],[56,32,8,56,32,8],[21,56,14,56,35,7],[16,56,8,56,32,8],[31,20,26,56,56,5],[21,28,14,56,56,7],[16,32,8,56,56,8],[31,20,26,46,41,5],[21,28,14,42,35,7],[16,32,8,40,32,8]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),len=a=>a.reduce((s,v)=>s+v,0);
let x=Array(6).fill(0),P=[];
function enums(i,left,s,fn){
 if(i===5){x[i]=left;if((s+left*R[5])%14===0)fn();return}
 for(let k=0;k<=left;k++){x[i]=k;enums(i+1,left-k,s+k*R[i],fn)}
}
for(let l=1;l<=14;l++)enums(0,l,0,()=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==91||rows.length!==123||!rows.every(r=>P.every(p=>dot(r,p)>=56)))throw Error("primitive or dual census");
const pure=P.filter(p=>len(p)===14),non=P.filter(p=>len(p)<14);
if(pure.map(p=>p.join(",")).sort().join(";")!==["14,0,0,0,0,0","0,0,0,0,14,0","0,0,0,0,0,14"].sort().join(";"))throw Error("pure census");
for(const w of [[5,0,0,0,1,0],[3,0,0,0,0,1],[0,0,0,0,5,1]])if(!P.some(p=>String(p)===String(w)))throw Error("pure conflict");
function rank(A){
 let m=A.map(a=>a.map(BigInt)),r=0;
 for(let j=0;j<6;j++){
  let k=m.findIndex((a,i)=>i>=r&&a[j]!==0n);if(k<0)continue;
  [m[r],m[k]]=[m[k],m[r]];
  for(let i=r+1;i<m.length;i++){
   let a=m[i][j],b=m[r][j];
   if(a)for(let l=j;l<6;l++)m[i][l]=b*m[i][l]-a*m[r][l];
  }
  r++;
 }
 return r;
}
for(const ex of [[],...pure.map(p=>[p])]){
 let t=Array.from({length:14},(_,j)=>rank([...non,...ex].filter(p=>len(p)>=j+1)));
 if(t.reduce((s,x)=>s+x,0)>73)throw Error('rank cap');
}
const cuts=P.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0;
function test(){
 n++;let mn=Infinity;
 for(let j=0;j<rows.length;j++){
  let r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;
 }
 const f=56*(Math.floor(mn/56)-1);
 outer:for(let k=0;k<P.length;k++){
  const p=P[k];
  for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;
  for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<f)continue outer;
  return;
 }
 throw Error("predecessor "+x);
}
for(let l=1;l<=72;l++)enums(0,l,0,test);
if(n!==18347183)throw Error("wrong core census "+n);
console.log({primitive:P.length,rows:rows.length,verified:n});



```


---

## Source: [mod14-ordinary-1345812-floor-equality-2026-12-22.md](mod14-ordinary-1345812-floor-equality-2026-12-22.md)

Source blob: `c15dce2dbc55fccd01e7d3ade39e94368e63d343`. Original proof text and reproduction code follow.

# Exact LP-floor rounding on residues {1,3,4,5,8,12} modulo 14

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified. Part V of the [Group 13 Mathematical Research Collection](README.md).

**Theorem.** Every nonnegative integral count vector on R=(1,3,4,5,8,12) whose weighted sum is zero modulo14 has maximum number of nonempty zero-sum groups equal to the floor of the primitive-configuration LP optimum.

A primitive zero-sum multiset has length at most14 by distinct partial sums before the last return. Let P be all81 primitives, generated in increasing length. A partition can be refined into primitives. The LP maximizes the sum of primitive multiplicities, subject to their nonnegativity and equality in each count coordinate. It is feasible and bounded.

The verifier checks all51 price rows (denominator56) for dual feasibility. With F(x)=floor(min_r r·x/56) on balanced counts, every nonzero balanced vector of length at most67 has a fitting primitive p with F(x−p)≥F(x)−1. Induction on length produces an integer partition achieving at least F(x), and dual feasibility bounds the integer maximum by floor LP≤F(x). This establishes equality in the finite region.

For arbitrary counts choose an optimal basic LP solution with independent positive columns. Only residues1,3,5 have length-14 primitives, all pure. Two cannot be simultaneously positive because complementary slackness would set their dual prices to1/14, contradicting respectively the mixed primitives eleven1s and one3, nine1s and one5, or three3s and one5. The rank of all columns of length≥j bounds the number of independent positive columns of length≥j. Sum these exact threshold ranks: without pure columns it is64; allowing any one of pure1,3,5 separately gives68. Hence an optimal independent basis has total column length at most68. Floor all positive coefficients; the remaining balanced integer vector is zero or has length strictly less than68. Its fractional coefficients are optimal for that remainder, or improving them improves the original solution. Apply finite-region equality and restore floored groups. This proves equality for all lengths.

**Exact census.** 12,159,827 balanced nonempty vectors through67: 1–30 139,180;31–40 530,001;41–50 1,650,226;51–60 4,170,894;61–67 5,669,526. The research lane and root independent replay verified every range and the repaired dual catalogue. Zero unresolved. No singleton7 claim.

**Standalone verifier (JavaScript, exact bounded integer arithmetic and BigInt row elimination):**

```javascript
const R=[1,3,4,5,8,12],rows=[[4,12,16,20,32,48],[12,36,48,4,40,32],[20,4,24,44,48,16],[36,52,32,12,8,40],[44,20,8,52,16,24],[52,44,40,36,24,8],[56,5,56,41,46,16],[56,56,56,5,36,26],[56,24,32,12,8,56],[56,20,8,24,56,24],[24,56,56,8,56,8],[5,12,16,56,32,46],[56,20,8,24,16,56],[16,20,8,56,16,56],[19,5,23,41,56,18],[56,24,56,12,8,40],[56,16,40,8,24,8],[16,56,8,24,16,24],[8,56,56,56,8,56],[5,12,56,20,32,46],[56,20,8,24,16,24],[9,24,29,56,9,38],[24,16,38,56,24,9],[16,20,8,24,16,24],[23,14,36,14,56,10],[23,16,36,10,56,10],[19,5,23,41,46,18],[24,56,56,8,24,8],[24,16,56,8,24,8],[20,5,24,41,46,16],[14,11,17,23,34,28],[20,6,22,38,56,17],[27,18,56,9,20,56],[36,24,56,12,8,56],[18,11,17,23,34,20],[23,16,36,10,24,10],[27,18,38,9,20,16],[14,18,10,23,56,28],[20,15,34,11,56,16],[36,24,32,12,8,40],[17,18,10,23,56,23],[23,15,34,11,56,11],[5,12,16,20,32,46],[8,56,56,40,8,40],[8,24,56,40,8,56],[18,12,16,20,32,20],[8,56,32,40,8,56],[8,24,32,40,8,40],[24,56,40,8,56,8],[24,56,40,8,24,8],[24,16,40,8,24,8]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),len=a=>a.reduce((s,v)=>s+v,0);
let x=Array(6).fill(0),P=[];
function enums(i,left,s,fn){
 if(i===5){x[i]=left;if((s+left*R[5])%14===0)fn();return}
 for(let k=0;k<=left;k++){x[i]=k;enums(i+1,left-k,s+k*R[i],fn)}
}
for(let l=1;l<=14;l++)enums(0,l,0,()=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==81||rows.length!==51||!rows.every(r=>P.every(p=>dot(r,p)>=56)))throw Error("primitive or dual census");
const pure=P.filter(p=>len(p)===14),non=P.filter(p=>len(p)<14);
if(pure.map(p=>p.join(",")).sort().join(";")!==["14,0,0,0,0,0","0,14,0,0,0,0","0,0,0,14,0,0"].sort().join(";"))throw Error("pure census");
for(const w of [[11,1,0,0,0,0],[9,0,0,1,0,0],[0,3,0,1,0,0]])if(!P.some(p=>String(p)===String(w)))throw Error("pure conflict");
function rank(A){
 let m=A.map(a=>a.map(BigInt)),r=0;
 for(let j=0;j<6;j++){
  let k=m.findIndex((a,i)=>i>=r&&a[j]!==0n);if(k<0)continue;
  [m[r],m[k]]=[m[k],m[r]];
  for(let i=r+1;i<m.length;i++){
   let a=m[i][j],b=m[r][j];
   if(a)for(let l=j;l<6;l++)m[i][l]=b*m[i][l]-a*m[r][l];
  }
  r++;
 }
 return r;
}
for(const ex of [[],...pure.map(p=>[p])]){
 let t=Array.from({length:14},(_,j)=>rank([...non,...ex].filter(p=>len(p)>=j+1)));
 if(t.reduce((s,x)=>s+x,0)>68)throw Error('rank cap');
}
const cuts=P.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0;
function test(){
 n++;let mn=Infinity;
 for(let j=0;j<rows.length;j++){
  let r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;
 }
 const f=56*(Math.floor(mn/56)-1);
 outer:for(let k=0;k<P.length;k++){
  const p=P[k];
  for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;
  for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<f)continue outer;
  return;
 }
 throw Error("predecessor "+x);
}
for(let l=1;l<=67;l++)enums(0,l,0,test);
if(n!==12159827)throw Error("wrong core census "+n);
console.log({primitive:P.length,rows:rows.length,verified:n});




```


---

## Source: [mod14-all-ordinary-residue-types-floor-equality.md](mod14-all-ordinary-residue-types-floor-equality.md)

Source blob: `3bfb2b6d7a205c2cabaa38a6b5fc9870617d2a5d`. Original proof text and reproduction code follow.

# Exact LP rounding for all ordinary balanced multisets modulo fourteen (excluding residue 7)

Group 13 collective research credit. Working paper, December 22, 2026. Part V of the [Group 13 Mathematical Research Collection](README.md). Not externally peer reviewed, novelty-certified or a bounty award.

**Theorem.** For every finite multiset of residues modulo14 with total zero that contains no residue7, the maximum number of nonempty zero-sum groups in a partition is exactly the floor of the primitive-configuration LP optimum. Residue0 is permitted; all six ordinary complementary pairs may occur. This result is complete for the stated ordinary domain, not for multisets with residue7.

## Common definitions

A primitive is a nonempty balanced multiset with no proper nonempty balanced submultiset. Every primitive has length at most14 by distinct partial sums before the last return. A maximum-group partition is a partition into primitives. The configuration LP uses nonnegative real multiplicities of primitive groups, matches the input counts exactly, and maximizes their sum. Its floored optimum bounds the integer optimum from above.

## Exact reduction by singleton and opposite-pair extraction

This is the same exchange argument used in the [full modulo-twelve theorem](mod12-all-residue-types-floor-equality.md). Zeros occur only as singleton primitives, so each zero contributes exactly one to both optima. For opposite nonzero residues available in the original input, reserve a pair: in an integer partition into primitives, if the two selected atoms occur together, their primitive is that pair. Otherwise remove them from the two groups, reserve the pair, and partition the union of the leftovers (which is balanced and nonempty) into primitives. The two groups are replaced by at least two, so the count cannot fall. This proves the integer optimum decreases by exactly one after removing the pair, since adding it to a partition of the residual gives the reverse bound.

For the LP, take an optimal rational solution, clear denominators D, and regard its scaled multiplicities as an integer primitive partition of D times the original input. Extract and reserve D opposite pairs by the same exchange (select only unreserved atoms), obtaining a partition of the scaled reduced input with count at least D times the original LP value minus D. Divide the multiplicities by D to obtain a feasible LP solution for the reduced input. Conversely adding the pair gives a feasible solution for the original. Thus the LP optimum decreases by exactly one as well. Repeating until no opposite pair remains preserves the floor-equality question. Since residue7 is absent initially, it remains absent.

## Exact exhaustion of ordinary support orbits

After these exchanges, the reduced support embeds into a maximal choice of one residue from each opposite pair (1,13),(2,12),(3,11),(4,10),(5,9),(6,8). There are 64 such choices. Multiplication by any unit modulo14 (1,3,5,9,11,13) preserves input balance, the primitive catalogues up to bijection, and both optimization objectives. The choices split into twelve orbits; the exact orbit audit below verifies the list.

For each representative, the corresponding Group 13 manuscript proves equality at **all** lengths using feasible dual-price rows and exact predecessor checks through a rigorous optimal-basic-remainder cap. A subset of that support is included by setting absent residue counts to zero. The proofs are linked in full:

- [1, 2, 3, 4, 5, 6](mod14-ordinary-123456-floor-equality-2026-12-22.md)
- [1, 2, 3, 4, 5, 8](mod14-ordinary-123458-floor-equality-2026-12-22.md)
- [1, 2, 3, 4, 6, 9](mod14-ordinary-123469-floor-equality-2026-12-22.md)
- [1, 2, 3, 4, 8, 9](mod14-ordinary-123489-floor-equality-2026-12-22.md)
- [1, 2, 3, 5, 8, 10](mod14-ordinary-1235810-floor-equality-2026-12-22.md)
- [1, 2, 3, 8, 9, 10](mod14-ordinary-1238910-floor-equality-2026-12-22.md)
- [1, 6, 9, 10, 11, 12](mod14-ordinary-169101112-floor-equality-2026-12-22.md)
- [1, 2, 4, 8, 9, 11](mod14-ordinary-1248911-floor-equality-2026-12-22.md)
- [1, 2, 6, 9, 10, 11](mod14-ordinary-12691011-floor-equality-2026-12-22.md)
- [1, 2, 4, 5, 6, 11](mod14-ordinary-1245611-floor-equality-2026-12-22.md)
- [1, 2, 4, 6, 9, 11](mod14-ordinary-1246911-floor-equality-2026-12-22.md)
- [1, 3, 4, 5, 8, 12](mod14-ordinary-1345812-floor-equality-2026-12-22.md)

Consequently every ordinary opposite-free reduced input satisfies floor equality. Restoring removed singleton zeros and opposite pairs, each contributing an exact integer one to both optima, proves the arbitrary ordinary theorem.

## Orbit audit

```javascript
const units=[1,3,5,9,11,13];
const canon=R=>units.map(u=>R.map(r=>r*u%14).sort((a,b)=>a-b).join(",")).sort()[0];
const wanted=new Set(Array.from({length:64},(_,m)=>canon(Array.from({length:6},(_,i)=>m>>i&1?13-i:i+1))));
const representatives=[[1,2,3,4,5,6],[1,2,3,4,5,8],[1,2,3,4,6,9],[1,2,3,4,8,9],[1,2,3,5,8,10],[1,2,3,8,9,10],[1,6,9,10,11,12],[1,2,4,8,9,11],[1,2,6,9,10,11],[1,2,4,5,6,11],[1,2,4,6,9,11],[1,3,4,5,8,12]];
const got=new Set(representatives.map(canon));
if(got.size!==12||wanted.size!==12||[...wanted].some(k=>!got.has(k)))throw Error("ordinary orbit cover");
console.log({maximalSupports:64,canonicalOrbits:12,allCovered:true});
```
Independent root audit verified all64 choices and exactly twelve orbits against the published representatives. Each representative's proof and verifier are available in the linked paper. The remaining modulus-14 question involves a singleton residue7 after removing pairs of 7s; this theorem neither assumes nor proves that extension.


---

## Source: [mod14-singleton7-169101112-floor-equality.md](mod14-singleton7-169101112-floor-equality.md)

Source blob: `90d4bd25be59a1ca0bc0b88975fe9bd6b3bbafe1`. Original proof text and reproduction code follow.

# Exact modulo-14 LP rounding with residue 7 on support {1,6,9,10,11,12,7}

Group 13 collective credit. Working paper, December 22, 2026. Part V of the [Group 13 Mathematical Research Collection](README.md). Not externally peer reviewed or novelty-certified.

**Theorem.** Every balanced finite multiset supported on {1,6,9,10,11,12,7} has integer maximum zero-sum group count equal to floor of the unrestricted primitive-configuration LP optimum. This extends the [ordinary support theorem](mod14-ordinary-169101112-floor-equality-2026-12-22.md) to any multiplicity of residue7 on this particular support; it does not prove the other eleven maximal singleton supports.

Remove pairs of 7 by the exact rational-scaling exchange in the [ordinary modulo-14 theorem](mod14-all-ordinary-residue-types-floor-equality.md). Thus only exactly one7 needs new work. Write the ordinary counts b, whose total weighted residue is7 modulo14.

## LP identity and remainder cap

The ordinary primitive LP L(b) is feasible even for ordinary unbalanced integer b: each residue r has a pure primitive of length ord(r), permitting fractional multiples. Any ordinary dual y satisfies y·p≥1/2 for every singleton-7 primitive p+e7, because 2p is nonempty and ordinary balanced and can be partitioned into at least one primitive. Thus the lifted dual (y,1/2) is feasible for the unrestricted LP, including the pure pair77. Conversely an ordinary optimal primal plus half a copy of77 is feasible. Strong duality gives the exact value L(b)+1/2.

Choose an optimal ordinary independent basis; the rank threshold and pure-column clashes proven in the linked ordinary theorem imply sum of positive basis-column lengths≤57, regardless of whether b itself is balanced. Append the half77 column of length2 and floor all coefficients. The integer remainder retains one7, has total length strictly less than59, and is balanced; its fractional solution is optimal, otherwise an improvement would improve the original LP. It suffices to verify all singleton-7 balanced counts through total58.

## Exact core

The prior ordinary rows are lifted by adding price28 on residue7 (denominator56). There are80 ordinary primitives and22 singleton-7 primitives (ordinary part weight7, no contained ordinary primitive). Test all rows on both classes. For singleton counts define f as floor of their cheapest price. A fitting ordinary or singleton primitive leaving floor price≥f−1 gives the induction step; a singleton removal leaves an ordinary balanced count, which is handled by the ordinary linked theorem and its finite certificate (ordinary remainder length is at most56 since at least two atoms are removed). A pure77 cannot fit. Together with feasible prices and the ordinary certificates this gives equality on the finite core. Root and lane independently checked every singleton subrange using the exact predecessor scan, no remaining misses.

Counts by total length: ≤30 115,891;31–40 465,789;41–50 1,488,803;51–58 2,782,447; total4,852,930. All149 rows are feasible. The exact LP remainder argument extends the finite proof to all lengths.

## Standalone singleton-core verifier

This script uses the previously certified ordinary theorem's finite core through56 as the ordinary-predecessor base; its price rows are the same rows. It requires Node only.

```javascript
const rows=[[4,24,36,40,44,48],[12,16,52,8,20,32],[20,8,12,32,52,16],[36,48,44,24,4,40],[44,40,4,48,36,24],[52,32,20,16,12,8],[56,8,12,32,24,56],[12,56,16,24,20,56],[12,56,16,24,56,32],[12,56,16,56,20,32],[16,12,56,56,24,24],[8,20,16,56,32,56],[56,16,20,16,20,56],[56,8,12,56,24,16],[16,56,56,12,16,24],[16,56,20,56,12,24],[20,56,16,24,56,16],[12,16,16,24,56,56],[12,16,16,56,20,56],[56,56,24,8,20,56],[56,56,8,56,16,20],[20,56,56,56,12,16],[24,56,56,16,12,8],[24,56,16,56,56,12],[12,16,24,8,56,56],[56,8,12,32,24,16],[12,56,16,24,20,32],[12,16,16,24,20,56],[12,16,16,24,20,32],[12,16,20,16,56,32],[16,12,16,24,24,24],[56,16,20,16,20,24],[12,56,20,16,20,56],[12,56,24,8,20,32],[16,56,16,24,16,56],[16,56,20,16,12,24],[16,32,20,56,12,24],[20,16,16,24,20,16],[12,16,20,16,20,32],[56,16,24,8,20,56],[56,16,12,56,20,16],[20,56,20,16,12,16],[24,56,20,16,56,8],[24,56,20,16,12,8],[20,8,12,56,24,16],[12,16,24,8,20,56],[20,56,12,56,16,16],[16,24,56,12,16,56],[56,24,8,56,16,20],[16,24,56,12,16,24],[16,20,56,12,20,24],[12,16,24,8,56,32],[16,56,56,20,8,24],[12,16,24,8,20,32],[8,20,16,24,56,56],[56,56,8,40,16,20],[20,32,56,56,12,16],[24,24,56,20,16,12],[24,20,16,56,20,12],[24,20,16,24,20,12],[20,56,12,32,16,16],[16,32,20,16,12,56],[20,16,12,56,20,16],[24,32,56,56,12,8],[24,32,56,16,12,8],[16,24,20,16,16,24],[16,24,24,12,16,24],[20,24,20,16,16,16],[56,16,12,32,20,16],[20,8,12,32,24,16],[16,32,20,16,12,24],[20,32,20,16,12,16],[24,28,20,16,16,12],[24,32,20,16,12,8],[20,16,12,32,20,16],[20,24,12,56,16,16],[56,24,8,40,16,20],[16,40,56,20,8,24],[8,20,16,24,56,40],[16,56,32,20,8,24],[20,24,12,32,16,16],[32,24,8,56,16,20],[8,20,16,24,32,56],[32,24,8,40,16,20],[16,40,32,20,8,24],[8,20,16,24,32,40],[14,56,14,56,14,56],[14,56,14,28,14,56],[14,20,14,56,18,56],[14,56,14,56,14,28],[14,20,14,28,18,56],[14,56,14,28,14,28],[14,20,14,56,18,28],[14,24,14,56,16,56],[16,56,14,56,14,24],[14,56,16,24,14,56],[14,20,14,28,18,28],[14,24,14,28,16,56],[14,24,14,56,16,28],[16,56,14,28,14,24],[16,28,14,56,14,24],[14,28,16,24,14,56],[14,56,16,24,14,28],[20,56,14,56,14,16],[14,14,14,56,22,56],[14,56,20,16,14,56],[14,24,14,28,16,28],[16,28,14,28,14,24],[14,28,16,24,14,28],[20,56,14,28,14,16],[20,28,14,56,14,16],[14,14,14,28,22,56],[14,14,14,56,22,28],[14,28,20,16,14,56],[14,56,20,16,14,28],[20,56,12,56,15,16],[15,56,23,17,11,56],[11,17,15,56,23,56],[23,30,17,22,13,11],[17,11,13,30,23,22],[13,22,23,11,17,30],[23,56,11,34,15,17],[23,26,11,56,15,17],[14,16,14,56,20,56],[15,34,23,17,11,56],[11,17,15,26,23,56],[15,56,23,17,11,26],[11,17,15,56,23,34],[21,28,14,28,14,14],[23,26,11,34,15,17],[15,56,20,16,12,56],[12,16,15,56,20,56],[14,14,14,28,21,28],[14,28,21,14,14,28],[15,34,23,17,11,26],[11,17,15,26,23,34],[20,56,12,32,15,16],[20,26,12,56,15,16],[15,32,20,16,12,56],[12,16,15,26,20,56],[15,56,20,16,12,26],[12,16,15,56,20,32],[14,28,14,56,14,56],[20,26,12,32,15,16],[15,32,20,16,12,26],[12,16,15,26,20,32],[14,28,14,28,14,56],[14,28,14,56,14,28],[14,28,14,28,14,28]],R=[1,6,9,10,11,12],p=[],sp=[];
let x=Array(6).fill(0);
function en(i,left,s,fn){if(i===5){x[i]=left;fn((s+left*12)%14);return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],fn)}}
for(let l=1;l<=14;l++)en(0,l,0,s=>{if(s===0&&!p.some(q=>q.every((v,i)=>v<=x[i])))p.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,s=>{if(s===7&&!p.some(q=>q.every((v,i)=>v<=x[i])))sp.push([...x])});
const dot=(q,r)=>q.reduce((s,v,i)=>s+v*r[i],0);
if(p.length!==80||sp.length!==22||rows.length!==149||!rows.every(r=>p.every(q=>dot(q,r)>=56)&&sp.every(q=>dot(q,r)>=28)))throw Error("catalogue");
const all=[...p.map(q=>[q,0]),...sp.map(q=>[q,1])],cuts=all.map(([q,s])=>rows.map(r=>dot(q,r)+28*s));
let n=0,vals=new Int32Array(rows.length);
function test(){
 n++;let best=Infinity;
 for(let j=0;j<rows.length;j++){const z=dot(x,rows[j])+28;vals[j]=z;if(z<best)best=z}
 const tar=56*(Math.floor(best/56)-1);
 outer:for(let j=0;j<all.length;j++){const [q]=all[j];if(!q.every((v,i)=>v<=x[i]))continue;for(let k=0;k<rows.length;k++)if(vals[k]-cuts[j][k]<tar)continue outer;return}
 throw Error("predecessor "+x);
}
for(let l=0;l<=57;l++)en(0,l,0,s=>{if(s===7)test()});
if(n!==4852930)throw Error("census "+n);
console.log({verified:n});
```


---

## Source: [mod14-singleton7-1345812-floor-equality.md](mod14-singleton7-1345812-floor-equality.md)

Source blob: `c63f8321317dfcaace3190377e9e98d5e93d0994`. Original proof text and reproduction code follow.

# Exact LP floor equality modulo 14 with one residue 7: support {1,3,4,5,8,12}

Group 13 collective credit. Working paper, December 22, 2026. Part V of the [research collection](README.md). No priority, peer review or bounty claim.

**Theorem.** For any balanced nonnegative count vector supported on the six ordinary residues R=(1,3,4,5,8,12) and exactly one 7, the maximum number of nonempty zero-sum groups equals the floor of its primitive-configuration LP optimum. Counts may be arbitrarily large; exactly one 7 is essential.

This extends the [ordinary support theorem](mod14-ordinary-1345812-floor-equality-2026-12-22.md) and is the second full maximal support with a singleton7, after [the first support](mod14-singleton7-169101112-floor-equality.md).

## Proof

The ordinary primitives P have lengths at most14. Each primitive containing the single 7 consists of it and an ordinary multiset p of sum7 modulo14 with no nonempty zero-sum subset; p has length at most13. Denote their ordinary parts by S. Exact generation gives |P|=81, |S|=39.

Let F(x)=min_r r·x/56 over the 51 ordinary dual rows. The ordinary theorem certifies integer optimum=floor LP=floor F on balanced ordinary counts of any length. The same rows are feasible for the ordinary configuration LP even for fractional or unbalanced right-hand sides; such right-hand sides have feasible fractional decompositions using pure columns. Doubling any singleton ordinary part p gives a balanced ordinary vector, so every ordinary feasible dual price has price at least 1/2 on p (a nonempty balanced vector has at least one primitive group). Thus appending price 1/2 for residue7 makes every ordinary feasible dual price feasible for the extended configuration LP. The primal candidate obtained from an optimal ordinary LP solution and 1/2 of the pure (7,7) column attains exactly ordinary LP optimum+1/2, matching the lifted dual. This establishes the LP identity for an ordinary count vector x and exactly one7, although x itself has sum7 modulo14.

Choose an optimal independent positive-column basis of the ordinary LP. As in the ordinary paper, its total column length is at most68: at most one length14 pure column among residues1,3,5 can be present simultaneously, and the threshold ranks bound total length. Floor the ordinary coefficients. This leaves a nonnegative integral vector y whose ordinary length is strictly less than68; adding the single7 gives length at most68 (we check through69 as a conservative cap). The removed primitive groups restore exactly the integer part of the objective; the remaining fractional decomposition is still LP-optimal by substitution. Proving floor equality through total length69 therefore suffices for all lengths.

For a balanced extended vector (x,1) in the finite range, the lifted dual catalogue gives upper bound f=floor((min_r r·x+28)/56). A fitting p in S with each row price on x-p at least f-1 implies the ordinary balanced remainder has integer optimum at least f-1 by the ordinary theorem. Adding its distinguished singleton group achieves f; dual feasibility gives integer optimum≤floor LP≤f. The verifier checks this condition for every count vector, with exact recursive DP as a fallback (not needed in the independent replay).

## Exact reproduction

Research lane and independent JavaScript replay each checked all 13,231,639 finite count vectors, with zero unresolved. Independent replay required zero DP fallbacks. All arithmetic is exact bounded integer arithmetic within JavaScript's safe range. The ordinary theorem's verified threshold rank bound is a dependency, not an assumption inferred from sampling.

```javascript
const R=[1,3,4,5,8,12],rows=[[4,12,16,20,32,48],[12,36,48,4,40,32],[20,4,24,44,48,16],[36,52,32,12,8,40],[44,20,8,52,16,24],[52,44,40,36,24,8],[56,5,56,41,46,16],[56,56,56,5,36,26],[56,24,32,12,8,56],[56,20,8,24,56,24],[24,56,56,8,56,8],[5,12,16,56,32,46],[56,20,8,24,16,56],[16,20,8,56,16,56],[19,5,23,41,56,18],[56,24,56,12,8,40],[56,16,40,8,24,8],[16,56,8,24,16,24],[8,56,56,56,8,56],[5,12,56,20,32,46],[56,20,8,24,16,24],[9,24,29,56,9,38],[24,16,38,56,24,9],[16,20,8,24,16,24],[23,14,36,14,56,10],[23,16,36,10,56,10],[19,5,23,41,46,18],[24,56,56,8,24,8],[24,16,56,8,24,8],[20,5,24,41,46,16],[14,11,17,23,34,28],[20,6,22,38,56,17],[27,18,56,9,20,56],[36,24,56,12,8,56],[18,11,17,23,34,20],[23,16,36,10,24,10],[27,18,38,9,20,16],[14,18,10,23,56,28],[20,15,34,11,56,16],[36,24,32,12,8,40],[17,18,10,23,56,23],[23,15,34,11,56,11],[5,12,16,20,32,46],[8,56,56,40,8,40],[8,24,56,40,8,56],[18,12,16,20,32,20],[8,56,32,40,8,56],[8,24,32,40,8,40],[24,56,40,8,56,8],[24,56,40,8,24,8],[24,16,40,8,24,8]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==81||S.length!==39||rows.length!==51||!rows.every(r=>P.every(p=>dot(r,p)>=56)&&S.every(p=>dot(r,p)>=28)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(51);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<51;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+28)/56),t=56*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<51;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=68;l++){en(0,l,0,7,test);if(l%10===0||l===68)console.log({totalLength:l+1,n,dp});}
if(n!==13231639)throw Error("census");console.log({n,dp});
```

The result does not establish floor equality on the ten other maximal opposite-free supports when one 7 is present, nor a prize claim.


---

## Source: [mod14-singleton7-123458-floor-equality.md](mod14-singleton7-123458-floor-equality.md)

Source blob: `22a75812ec2da7b4d34ea2fc80abd5d7cf40468e`. Original proof text and reproduction code follow.

# Exact LP floor equality modulo 14 with one residue 7: support {1,2,3,4,5,8}

Group 13 collective credit. Working paper, December 22, 2026. Part V of the [research collection](README.md). No priority, peer review or bounty claim.

**Theorem.** For any balanced nonnegative count vector supported on the six ordinary residues R=(1,2,3,4,5,8) and exactly one 7, the maximum number of nonempty zero-sum groups equals the floor of its primitive-configuration LP optimum. Counts may be arbitrarily large; exactly one 7 is essential.

This extends the [ordinary support theorem](mod14-ordinary-123458-floor-equality-2026-12-22.md) and is the third full maximal support with a singleton7, after [the first support](mod14-singleton7-169101112-floor-equality.md) and [the second](mod14-singleton7-1345812-floor-equality.md).

## Proof

The ordinary primitives P have lengths at most14. Each primitive containing the single 7 consists of it and an ordinary multiset p of sum7 modulo14 with no nonempty zero-sum subset; p has length at most13. Denote their ordinary parts by S. Exact generation gives |P|=116, |S|=33.

Let F(x)=min_r r·x/84 over the 24 ordinary dual rows. The ordinary theorem certifies integer optimum=floor LP=floor F on balanced ordinary counts of any length. The same rows are feasible for the ordinary configuration LP even for fractional or unbalanced right-hand sides; such right-hand sides have feasible fractional decompositions using pure columns. Doubling any singleton ordinary part p gives a balanced ordinary vector, so every ordinary feasible dual price has price at least 1/2 on p (a nonempty balanced vector has at least one primitive group). Thus appending price 1/2 for residue7 makes every ordinary feasible dual price feasible for the extended configuration LP. The primal candidate obtained from an optimal ordinary LP solution and 1/2 of the pure (7,7) column attains exactly ordinary LP optimum+1/2, matching the lifted dual. This establishes the LP identity for an ordinary count vector x and exactly one7, although x itself has sum7 modulo14.

Choose an optimal independent positive-column basis of the ordinary LP. As in the ordinary paper, its total column length is at most70: at most one length14 pure column among residues1,3,5 can be present simultaneously, and the threshold ranks bound total length. Floor the ordinary coefficients. This leaves a nonnegative integral vector y whose ordinary length is strictly less than70; adding the single7 gives length at most70 (we check through71 as a conservative cap). The removed primitive groups restore exactly the integer part of the objective; the remaining fractional decomposition is still LP-optimal by substitution. Proving floor equality through total length71 therefore suffices for all lengths.

For a balanced extended vector (x,1) in the finite range, the lifted dual catalogue gives upper bound f=floor((min_r r·x+42)/84). A fitting p in S with each row price on x-p at least f-1 implies the ordinary balanced remainder has integer optimum at least f-1 by the ordinary theorem. Adding its distinguished singleton group achieves f; dual feasibility gives integer optimum≤floor LP≤f. The verifier checks this condition for every count vector, with exact recursive DP as a fallback (not needed in the independent replay).

## Exact reproduction

Research lane and independent JavaScript replay each checked all 15,615,041 finite count vectors, with zero unresolved. Independent replay required zero DP fallbacks. All arithmetic is exact bounded integer arithmetic within JavaScript's safe range. The ordinary theorem's verified threshold rank bound is a dependency, not an assumption inferred from sampling.

```javascript
const R=[1,2,3,4,5,8],rows=[[6,12,18,24,30,48],[30,60,6,36,66,72],[24,48,30,12,36,24],[18,36,54,72,6,60],[12,24,36,48,60,12],[54,24,36,48,18,12],[12,18,24,36,24,48],[84,18,24,84,24,84],[84,18,24,84,24,36],[84,24,24,84,18,84],[84,30,24,84,12,36],[24,18,24,84,24,36],[24,24,24,84,18,42],[24,30,36,84,12,48],[84,18,24,36,24,36],[24,18,24,36,24,36],[84,24,24,48,18,84],[24,24,24,48,18,42],[84,30,24,60,12,36],[24,30,36,60,12,48],[30,30,30,84,12,42],[30,30,30,60,12,42],[36,30,24,84,12,36],[36,30,24,60,12,36]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==116||S.length!==33||rows.length!==24||!rows.every(r=>P.every(p=>dot(r,p)>=84)&&S.every(p=>dot(r,p)>=42)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<rows.length;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+42)/84),t=84*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=70;l++){en(0,l,0,7,test);if(l%10===0)console.log({totalLength:l+1,n,dp});}
if(n!==15615041)throw Error("census");console.log({n,dp});
```

Nine other maximal opposite-free supports with one 7 remain open in this collection. No claim for the full modulus or a prize.


---

## Source: [mod14-singleton7-123456-floor-equality.md](mod14-singleton7-123456-floor-equality.md)

Source blob: `0a37ecb1bc54daab43b1faf72bb69e7716e6ee34`. Original proof text and reproduction code follow.

# Exact LP floor equality modulo 14 with one residue 7: support {1,2,3,4,5,6}

Group 13 collective credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). No priority, peer review or bounty claim.

**Theorem.** For any balanced nonnegative count vector supported on the six ordinary residues R=(1,2,3,4,5,6) and exactly one 7, the maximum number of nonempty zero-sum groups equals the floor of its primitive-configuration LP optimum. Counts may be arbitrarily large; exactly one 7 is essential.

This extends the [ordinary support theorem](mod14-ordinary-123456-floor-equality-2026-12-22.md) and is the fourth full maximal support with a singleton7, after [the first support](mod14-singleton7-169101112-floor-equality.md), [the second](mod14-singleton7-1345812-floor-equality.md), and [the third](mod14-singleton7-123458-floor-equality.md).

## Proof

The ordinary primitives P have lengths at most14. Each primitive containing the single 7 consists of it and an ordinary multiset p of sum7 modulo14 with no nonempty zero-sum subset; p has length at most13. Denote their ordinary parts by S. Exact generation gives |P|=128, |S|=26.

Let F(x)=min_r r·x/14 over the 16 ordinary dual rows. The ordinary theorem certifies integer optimum=floor LP=floor F on balanced ordinary counts of any length. The same rows are feasible for the ordinary configuration LP even for fractional or unbalanced right-hand sides; such right-hand sides have feasible fractional decompositions using pure columns. Doubling any singleton ordinary part p gives a balanced ordinary vector, so every ordinary feasible dual price has price at least 1/2 on p (a nonempty balanced vector has at least one primitive group). Thus appending price 1/2 for residue7 makes every ordinary feasible dual price feasible for the extended configuration LP. The primal candidate obtained from an optimal ordinary LP solution and 1/2 of the pure (7,7) column attains exactly ordinary LP optimum+1/2, matching the lifted dual. This establishes the LP identity for an ordinary count vector x and exactly one7, although x itself has sum7 modulo14.

Choose an optimal independent positive-column basis of the ordinary LP. As in the ordinary paper, its total column length is at most75: at most one length14 pure column among residues1,3,5 can be present simultaneously, and the threshold ranks bound total length. Floor the ordinary coefficients. This leaves a nonnegative integral vector y whose ordinary length is strictly less than75; adding the single7 gives length at most75 (we check through76 as a conservative cap). The removed primitive groups restore exactly the integer part of the objective; the remaining fractional decomposition is still LP-optimal by substitution. Proving floor equality through total length76 therefore suffices for all lengths.

For a balanced extended vector (x,1) in the finite range, the lifted dual catalogue gives upper bound f=floor((min_r r·x+7)/14). A fitting p in S with each row price on x-p at least f-1 implies the ordinary balanced remainder has integer optimum at least f-1 by the ordinary theorem. Adding its distinguished singleton group achieves f; dual feasibility gives integer optimum≤floor LP≤f. The verifier checks this condition for every count vector, with exact recursive DP as a fallback (not needed in the independent replay).

## Exact reproduction

Research lane and independent JavaScript replay each checked all 23,180,737 finite count vectors, with zero unresolved. Independent replay required zero DP fallbacks. All arithmetic is exact bounded integer arithmetic within JavaScript's safe range. The ordinary theorem's verified threshold rank bound is a dependency, not an assumption inferred from sampling.

```javascript
const R=[1,2,3,4,5,6],rows=[[1,2,3,4,5,6],[3,6,9,12,1,4],[5,10,1,6,11,2],[9,4,13,8,3,12],[11,8,5,2,13,10],[2,4,6,8,3,5],[4,4,4,8,3,7],[4,8,5,2,6,10],[3,6,2,5,8,4],[3,5,4,3,6,8],[3,6,8,10,2,4],[5,10,3,6,9,2],[5,14,14,6,4,2],[14,5,4,14,2,14],[5,10,8,6,4,2],[6,5,4,10,2,8]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==128||S.length!==26||rows.length!==16||!rows.every(r=>P.every(p=>dot(r,p)>=14)&&S.every(p=>dot(r,p)>=7)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<rows.length;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+7)/14),t=14*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=75;l++){en(0,l,0,7,test);if(l%10===0)console.log({totalLength:l+1,n,dp});}
if(n!==23180737)throw Error("census");console.log({n,dp});
```

Eight other maximal opposite-free supports with one 7 remain open in this collection. No claim for the full modulus or a prize.


---

## Source: [mod14-singleton7-1238910-floor-equality.md](mod14-singleton7-1238910-floor-equality.md)

Source blob: `beba36de6c3d105175ffcd330df1be104b6f2d04`. Original proof text and reproduction code follow.

# Exact LP floor equality modulo 14 with one residue 7: support {1,2,3,8,9,10}

Group 13 collective credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). No priority, peer review or bounty claim.

**Theorem.** For any balanced nonnegative count vector supported on the six ordinary residues R=(1,2,3,8,9,10) and exactly one 7, the maximum number of nonempty zero-sum groups equals the floor of its primitive-configuration LP optimum. Counts may be arbitrarily large; exactly one 7 is essential.

This extends the [ordinary support theorem](mod14-ordinary-1238910-floor-equality-2026-12-22.md) and is the fifth full maximal support with a singleton7, after [the first support](mod14-singleton7-169101112-floor-equality.md), [the second](mod14-singleton7-1345812-floor-equality.md), [the third](mod14-singleton7-123458-floor-equality.md), and [the fourth](mod14-singleton7-123456-floor-equality.md).

## Proof

The ordinary primitives P have lengths at most14. Each primitive containing the single 7 consists of it and an ordinary multiset p of sum7 modulo14 with no nonempty zero-sum subset; p has length at most13. Denote their ordinary parts by S. Exact generation gives |P|=89, |S|=50.

Let F(x)=min_r r·x/14 over the 101 ordinary dual rows. The ordinary theorem certifies integer optimum=floor LP=floor F on balanced ordinary counts of any length. The same rows are feasible for the ordinary configuration LP even for fractional or unbalanced right-hand sides; such right-hand sides have feasible fractional decompositions using pure columns. Doubling any singleton ordinary part p gives a balanced ordinary vector, so every ordinary feasible dual price has price at least 1/2 on p (a nonempty balanced vector has at least one primitive group). Thus appending price 1/2 for residue7 makes every ordinary feasible dual price feasible for the extended configuration LP. The primal candidate obtained from an optimal ordinary LP solution and 1/2 of the pure (7,7) column attains exactly ordinary LP optimum+1/2, matching the lifted dual. This establishes the LP identity for an ordinary count vector x and exactly one7, although x itself has sum7 modulo14.

Choose an optimal independent positive-column basis of the ordinary LP. As in the ordinary paper, its total column length is at most70: at most one length14 pure column among residues1,3,9 can be present simultaneously, and the threshold ranks bound total length. Floor the ordinary coefficients. This leaves a nonnegative integral vector y whose ordinary length is strictly less than70; adding the single7 gives length at most70 (we check through71 as a conservative cap). The removed primitive groups restore exactly the integer part of the objective; the remaining fractional decomposition is still LP-optimal by substitution. Proving floor equality through total length71 therefore suffices for all lengths.

For a balanced extended vector (x,1) in the finite range, the lifted dual catalogue gives upper bound f=floor((min_r r·x+7)/14). A fitting p in S with each row price on x-p at least f-1 implies the ordinary balanced remainder has integer optimum at least f-1 by the ordinary theorem. Adding its distinguished singleton group achieves f; dual feasibility gives integer optimum≤floor LP≤f. The verifier checks this condition for every count vector, with exact recursive DP as a fallback (not needed in the independent replay).

## Exact reproduction

Research lane and independent JavaScript replay each checked all 15,615,041 finite count vectors, with zero unresolved. Independent replay required zero DP fallbacks. All arithmetic is exact bounded integer arithmetic within JavaScript's safe range. The ordinary theorem's verified threshold rank bound is a dependency, not an assumption inferred from sampling.

```javascript
const R=[1,2,3,8,9,10],rows=[[1,2,3,8,9,10],[3,6,9,10,13,2],[5,10,1,12,3,8],[9,4,13,2,11,6],[11,8,5,4,1,12],[13,12,11,6,5,4],[2,14,14,2,4,6],[14,14,2,14,4,6],[14,3,3,14,14,8],[14,14,2,10,14,2],[14,3,3,8,8,8],[3,5,14,14,5,4],[14,2,14,14,2,14],[2,14,3,8,7,9],[2,3,3,8,8,9],[2,3,4,6,14,8],[14,14,5,4,14,5],[14,4,5,4,5,6],[14,5,3,14,6,4],[3,14,14,14,6,2],[2,3,4,6,7,14],[2,3,14,5,6,8],[2,3,4,6,7,8],[2,14,5,4,5,14],[3,5,14,6,5,4],[2,4,5,4,5,14],[2,4,5,4,14,7],[2,4,14,2,4,6],[3,5,7,14,5,4],[14,14,2,14,5,4],[14,14,6,2,14,14],[14,6,2,14,6,2],[2,14,5,4,5,7],[2,4,5,4,5,7],[3,6,14,14,6,2],[3,5,7,6,5,4],[14,14,6,2,4,6],[14,4,6,2,4,14],[2,4,6,2,4,6],[3,14,14,8,6,3],[3,14,8,8,6,3],[14,2,14,8,2,10],[3,14,14,10,6,2],[3,6,14,10,6,2],[4,3,7,14,4,14],[4,14,5,4,5,5],[4,5,5,4,14,5],[3,14,9,14,6,2],[3,6,9,14,6,2],[5,3,8,14,3,14],[4,14,8,14,14,2],[6,14,2,14,14,6],[14,5,3,8,6,4],[4,5,5,4,5,5],[5,3,8,5,3,14],[14,14,2,10,6,2],[14,6,2,10,14,2],[3,6,8,8,6,3],[6,6,6,10,6,2],[7,6,4,8,6,3],[7,5,3,8,6,4],[5,3,8,14,3,8],[7,2,9,14,3,14],[8,14,2,14,5,4],[7,6,5,14,14,2],[8,6,2,14,14,4],[3,6,9,10,6,2],[14,6,2,10,6,2],[8,2,10,14,2,14],[8,14,4,14,14,2],[5,3,8,5,3,8],[8,14,3,8,6,3],[7,6,5,14,6,2],[7,6,5,10,14,2],[8,6,2,14,6,4],[8,6,3,8,14,3],[8,6,3,14,6,3],[7,6,3,8,5,4],[8,14,4,14,6,2],[8,14,4,10,14,2],[9,14,2,10,14,3],[8,6,4,14,6,2],[9,6,2,14,6,3],[8,6,3,8,6,3],[8,14,4,10,6,2],[8,6,4,10,6,2],[9,6,2,10,6,3],[8,2,10,8,2,10],[9,14,3,14,6,2],[9,6,3,14,6,2],[9,14,3,10,6,2],[9,6,3,10,14,2],[9,6,3,10,6,2],[10,14,2,14,14,2],[10,14,2,14,6,2],[10,6,2,14,14,2],[10,14,2,10,14,2],[10,6,2,14,6,2],[10,14,2,10,6,2],[10,6,2,10,14,2],[10,6,2,10,6,2]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==89||S.length!==50||rows.length!==101||!rows.every(r=>P.every(p=>dot(r,p)>=14)&&S.every(p=>dot(r,p)>=7)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<rows.length;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+7)/14),t=14*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=70;l++){en(0,l,0,7,test);if(l%10===0)console.log({totalLength:l+1,n,dp});}
if(n!==15615041)throw Error("census");console.log({n,dp});

```

Seven other maximal opposite-free supports with one 7 remain open in this collection. No claim for the full modulus or a prize.


---

## Source: [mod14-singleton7-12691011-floor-equality.md](mod14-singleton7-12691011-floor-equality.md)

Source blob: `ac322607b75ccdcb283e14b1ae6db98cf3105224`. Original proof text and reproduction code follow.

# Exact LP floor equality modulo 14 with one residue 7: support {1,2,6,9,10,11}

Group 13 collective credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). No priority, peer review or bounty claim.

**Theorem.** For any balanced nonnegative count vector supported on the six ordinary residues R=(1,2,6,9,10,11) and exactly one 7, the maximum number of nonempty zero-sum groups equals the floor of its primitive-configuration LP optimum. Counts may be arbitrarily large; exactly one 7 is essential.

This extends the [ordinary support theorem](mod14-ordinary-12691011-floor-equality-2026-12-22.md) and is the sixth full maximal support with a singleton7, after [the first support](mod14-singleton7-169101112-floor-equality.md), [the second](mod14-singleton7-1345812-floor-equality.md), [the third](mod14-singleton7-123458-floor-equality.md), [the fourth](mod14-singleton7-123456-floor-equality.md), and [the fifth](mod14-singleton7-1238910-floor-equality.md).

## Proof

The ordinary primitives P have lengths at most14. Each primitive containing the single 7 consists of it and an ordinary multiset p of sum7 modulo14 with no nonempty zero-sum subset; p has length at most13. Denote their ordinary parts by S. Exact generation gives |P|=81, |S|=32.

Let F(x)=min_r r·x/56 over the 123 ordinary dual rows. The ordinary theorem certifies integer optimum=floor LP=floor F on balanced ordinary counts of any length. The same rows are feasible for the ordinary configuration LP even for fractional or unbalanced right-hand sides; such right-hand sides have feasible fractional decompositions using pure columns. Doubling any singleton ordinary part p gives a balanced ordinary vector, so every ordinary feasible dual price has price at least 1/2 on p (a nonempty balanced vector has at least one primitive group). Thus appending price 1/2 for residue7 makes every ordinary feasible dual price feasible for the extended configuration LP. The primal candidate obtained from an optimal ordinary LP solution and 1/2 of the pure (7,7) column attains exactly ordinary LP optimum+1/2, matching the lifted dual. This establishes the LP identity for an ordinary count vector x and exactly one7, although x itself has sum7 modulo14.

Choose an optimal independent positive-column basis of the ordinary LP. As in the ordinary paper, its total column length is at most68: at most one length14 pure column among residues1,9,11 can be present simultaneously, and the threshold ranks bound total length. Floor the ordinary coefficients. This leaves a nonnegative integral vector y whose ordinary length is strictly less than68; adding the single7 gives length at most68 (we check through69 as a conservative cap). The removed primitive groups restore exactly the integer part of the objective; the remaining fractional decomposition is still LP-optimal by substitution. Proving floor equality through total length69 therefore suffices for all lengths.

For a balanced extended vector (x,1) in the finite range, the lifted dual catalogue gives upper bound f=floor((min_r r·x+28)/56). A fitting p in S with each row price on x-p at least f-1 implies the ordinary balanced remainder has integer optimum at least f-1 by the ordinary theorem. Adding its distinguished singleton group achieves f; dual feasibility gives integer optimum≤floor LP≤f. The verifier checks this condition for every count vector, with exact recursive DP as a fallback (not needed in the independent replay).

Nine additional feasible ordinary numerator rows (denominator56) were needed to tighten the initial catalogue on the singleton-7 domain. They were each checked against all81 ordinary and32 singleton ordinary parts, with lift28. Initial discrepancies at lengths38–50 were thereby resolved; they were loose dual upper bounds, not actual LP gaps.

## Exact reproduction

Research lane and independent JavaScript replay each checked all 13,231,644 finite count vectors, with zero unresolved. Independent replay required zero DP fallbacks. All arithmetic is exact bounded integer arithmetic within JavaScript's safe range. The ordinary theorem's verified threshold rank bound is a dependency, not an assumption inferred from sampling.

```javascript
const R=[1,2,6,9,10,11],rows=[[4,8,24,36,40,44],[12,24,16,52,8,20],[20,40,8,12,32,52],[36,16,48,44,24,4],[44,32,40,4,48,36],[52,48,32,20,16,12],[56,8,24,8,56,16],[56,56,8,12,32,24],[56,24,56,24,8,20],[31,56,56,41,23,5],[5,9,24,33,38,56],[5,56,23,31,56,41],[56,56,16,24,8,20],[19,56,9,14,29,56],[20,56,8,12,56,24],[12,24,56,24,8,56],[9,56,56,18,20,29],[9,56,56,16,56,29],[12,56,16,24,8,56],[56,17,46,41,23,5],[56,9,24,9,38,16],[31,56,46,41,23,5],[29,9,24,9,38,56],[19,38,9,13,30,24],[32,9,56,11,38,15],[5,9,24,33,38,42],[56,30,13,20,17,22],[56,24,16,24,8,20],[12,24,16,24,8,20],[29,56,56,9,38,16],[16,56,38,29,56,9],[9,18,19,16,56,29],[16,56,56,29,19,9],[31,20,56,56,23,5],[29,56,24,9,38,16],[29,12,22,9,38,17],[29,11,56,9,38,16],[16,31,38,29,56,9],[29,9,24,9,38,18],[5,56,23,31,36,56],[14,56,56,15,26,14],[16,56,38,29,19,9],[16,31,56,29,19,9],[9,56,19,16,24,29],[11,56,17,15,56,23],[7,14,21,21,28,56],[7,14,21,21,28,35],[27,19,56,26,18,10],[15,30,34,23,17,11],[29,11,24,9,38,16],[11,56,17,15,26,23],[14,56,26,14,56,15],[9,18,19,16,24,29],[18,36,10,13,56,23],[11,22,17,15,56,23],[31,9,56,9,38,16],[56,17,56,17,22,13],[14,56,28,15,26,14],[14,28,56,15,26,14],[14,56,26,14,28,15],[18,36,10,13,30,23],[11,22,17,15,26,23],[14,27,26,14,56,15],[15,56,56,19,18,13],[25,20,34,23,17,11],[23,16,22,11,56,17],[15,29,32,20,16,12],[14,27,26,14,28,15],[13,25,20,15,56,18],[12,24,16,15,56,20],[26,13,22,10,36,17],[31,20,46,56,23,5],[13,25,20,15,26,18],[12,24,16,15,26,20],[31,20,46,41,23,5],[21,28,42,56,21,7],[14,14,21,14,28,56],[31,9,24,9,38,16],[8,15,21,18,26,56],[21,28,42,35,21,7],[16,32,40,56,20,8],[56,17,30,17,22,13],[26,17,56,17,22,13],[56,40,8,12,56,24],[56,23,56,23,10,18],[14,14,21,14,28,28],[8,15,21,18,26,33],[29,56,20,9,38,18],[20,56,8,12,32,24],[29,16,20,9,56,18],[20,40,8,12,56,24],[26,17,30,17,22,13],[56,23,20,23,10,18],[15,23,56,23,10,18],[56,21,56,21,14,14],[11,15,21,15,26,56],[8,16,20,16,24,56],[56,40,8,12,32,24],[15,23,20,23,10,18],[16,32,40,32,20,8],[56,20,32,20,16,12],[21,21,56,21,14,14],[29,16,20,9,38,18],[20,40,8,12,32,24],[24,20,32,20,16,12],[11,15,21,15,26,30],[8,16,20,16,24,32],[15,28,30,17,56,13],[15,28,30,17,22,13],[14,28,28,14,56,14],[14,28,28,14,28,14],[41,26,56,5,46,31],[35,14,56,7,42,21],[32,8,56,8,40,16],[56,26,36,5,46,31],[56,14,28,7,42,21],[56,8,24,8,40,16],[41,26,36,5,56,31],[35,14,28,7,56,21],[32,8,24,8,56,16],[41,26,36,5,46,31],[35,14,28,7,42,21],[32,8,24,8,40,16]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==81||S.length!==32||rows.length!==123||!rows.every(r=>P.every(p=>dot(r,p)>=56)&&S.every(p=>dot(r,p)>=28)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<rows.length;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+28)/56),t=56*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=68;l++){en(0,l,0,7,test);if(l%10===0)console.log({totalLength:l+1,n,dp});}
if(n!==13231644)throw Error("census");console.log({n,dp});


```

Six other maximal opposite-free supports with one 7 remain open in this collection; no full modulus or prize claim.


---

## Source: [mod14-singleton7-1235810-floor-equality.md](mod14-singleton7-1235810-floor-equality.md)

Source blob: `8d1e9f2eaf965a13d306433a6662181818d37f1b`. Original proof text and reproduction code follow.

# Exact LP floor equality modulo 14 with one residue 7: support {1,2,3,5,8,10}

Group 13 collective credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). No novelty, peer-review or bounty claim.

**Theorem.** Every balanced nonnegative integral count vector on ordinary residues R=(1,2,3,5,8,10) plus exactly one residue 7 has zero-sum partition optimum equal to the floor of its primitive-configuration LP optimum, at arbitrary length. Exactly one 7 is essential.

## Proof

This uses the [ordinary support certificate](mod14-ordinary-1235810-floor-equality-2026-12-22.md) and the [preceding singleton certificate](mod14-singleton7-12691011-floor-equality.md).

Let P be the ordinary minimal nonempty zero-sum columns of length at most 14. Let S be the ordinary parts of singleton-7 primitives, generated as nonempty ordinary multisets of sum 7 modulo 14 with length at most 13 and no ordinary zero-sum submultiset. The exact catalogues have 115 and 40 entries. All extended primitives are ordinary, a singleton-7 primitive, or (7,7).

For any feasible ordinary LP dual r (unscaled), and any p in S, the balanced ordinary multiset 2p has at least one ordinary primitive in a partition, giving r·p≥1/2. Extending r by price 1/2 for 7 is feasible for the extended LP. Conversely the ordinary fractional solution plus half of (7,7) is feasible for the extended LP. The ordinary LP is feasible for arbitrary nonnegative right-hand sides using fractional pure columns and bounded, so strong duality gives extended LP value = ordinary LP value + 1/2.

As proved in the ordinary certificate, an optimal independent positive ordinary basis has sum of column lengths at most 72 (threshold ranks 6 for lengths 1–8, 5 for 9–12, 3 for 13, 1 for 14, at most one pure length-14 column). Floor the basis coefficients. Their removal leaves nonnegative integral ordinary counts of sum 7 modulo 14 and length strictly less than 72; the remaining fractional solution is still optimal by substitution. The singleton extended remainder has length at most 72. We verify through total length 73 conservatively. Restoring the removed groups then proves equality at arbitrary length.

On each bounded extended vector (x,1), the 108 ordinary numerator rows r/14 are feasible, and lift by 7/14. Thus f=floor((min_r r·x+7)/14) is an integral upper bound. If some fitting p in S has every r·(x−p)≥14(f−1), the ordinary balanced remainder x−p has length at most 71. In the ordinary certificate's bounded range its optimum equals the floor of the minimum row value /14. This gives ≥f−1 ordinary groups, plus one singleton group. If x−p=0 the assertion follows directly. Integer optimum≤floor LP≤f closes the chain. The finite verifier proves the fitting property for every vector, with an exact DP fallback included but never reached.

## Exact reproduction

Independent root replay from the public ordinary rows checked 18,345,879 balanced count vectors, zero missed bounds, zero DP fallbacks. The research lane independently reported the same census. All integer values fit the JavaScript safe-integer range. No dual repairs were needed. The ordinary theorem and its exact rank bounds are explicit proof dependencies.

```javascript
const R=[1,2,3,5,8,10],rows=[[1,2,3,5,8,10],[3,6,9,1,10,2],[5,10,1,11,12,8],[9,4,13,3,2,6],[11,8,5,13,4,12],[13,12,11,9,6,4],[14,3,3,5,8,8],[2,14,4,14,6,14],[2,14,14,14,2,6],[14,14,5,3,4,5],[14,3,4,4,6,14],[14,14,2,14,14,2],[14,4,6,3,2,14],[2,3,4,14,6,8],[14,4,4,3,6,6],[2,3,4,4,8,8],[14,5,3,5,8,4],[14,4,5,3,4,6],[3,14,6,9,2,6],[14,4,6,3,2,6],[14,5,4,2,6,4],[2,4,14,14,2,6],[3,5,6,7,4,5],[2,3,4,6,6,8],[4,5,6,2,8,4],[4,3,4,4,6,8],[3,3,3,5,8,8],[14,6,2,14,10,2],[4,4,4,3,7,6],[7,14,5,3,4,14],[3,4,6,9,2,14],[4,5,5,5,5,5],[4,6,7,2,8,3],[5,5,4,3,6,5],[3,4,6,9,2,6],[5,5,5,2,7,4],[7,14,5,3,4,5],[7,4,5,3,4,6],[4,14,8,2,14,2],[7,14,3,5,14,4],[7,4,6,5,2,6],[7,14,4,4,14,3],[5,5,5,3,6,4],[8,14,6,3,3,14],[8,4,6,3,3,14],[6,5,4,2,6,4],[8,14,6,4,2,14],[4,14,8,2,10,2],[7,14,4,4,8,3],[6,14,2,8,10,6],[8,4,6,3,3,6],[4,6,8,2,14,2],[7,5,3,5,14,4],[7,14,3,5,8,4],[7,6,4,4,14,3],[14,14,2,8,10,2],[14,6,2,8,14,2],[8,14,6,4,2,6],[8,4,6,4,2,6],[2,14,5,14,4,7],[9,14,6,3,2,6],[9,4,6,3,2,14],[2,4,5,14,4,14],[7,6,5,14,14,2],[8,6,2,14,14,4],[2,14,6,14,2,14],[2,4,5,14,4,7],[9,4,6,3,2,6],[7,5,3,14,8,4],[4,6,8,2,10,2],[7,6,4,4,8,3],[8,6,3,5,8,3],[8,14,4,14,14,2],[2,4,6,14,2,6],[8,14,4,14,10,2],[9,14,2,14,10,3],[8,6,4,14,14,2],[9,6,2,14,14,3],[7,14,5,5,14,2],[8,14,4,6,14,2],[9,14,2,8,14,3],[2,14,14,7,5,6],[8,6,4,14,10,2],[2,4,14,8,4,14],[7,6,5,5,10,2],[8,6,4,6,10,2],[9,6,2,8,10,3],[2,14,14,9,3,14],[2,4,14,6,6,6],[2,14,14,8,4,6],[2,14,5,8,4,7],[2,4,14,7,5,6],[9,6,3,7,10,2],[2,4,14,8,4,6],[2,4,5,8,4,14],[2,4,5,8,4,7],[2,14,14,9,3,6],[2,14,6,9,3,14],[2,4,14,9,3,6],[2,14,6,9,3,6],[2,4,6,9,3,14],[2,4,6,9,3,6],[10,6,2,8,10,2],[2,14,14,10,2,14],[2,14,14,10,2,6],[2,14,6,10,2,14],[2,4,14,10,2,6],[2,4,6,10,2,6]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==115||S.length!==40||rows.length!==108||!rows.every(r=>P.every(p=>dot(r,p)>=14)&&S.every(p=>dot(r,p)>=7)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<rows.length;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+7)/14),t=14*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=72;l++){en(0,l,0,7,test);if(l%10===0)console.log({totalLength:l+1,n,dp});}
if(n!==18345879)throw Error("census");console.log({n,dp});
```

This is the seventh of twelve maximal ordinary opposite-free supports with a singleton 7. Five remain; arbitrary multiplicities of 7 need a separate argument. It does not resolve Omega or a bounty problem.


---

## Source: [mod14-singleton7-1245611-floor-equality.md](mod14-singleton7-1245611-floor-equality.md)

Source blob: `ec0ca645c6fb9b7cc36f0e369e4e9ff319b4a83f`. Original proof text and reproduction code follow.

# Exact LP floor equality modulo 14 with one residue 7: support {1,2,4,5,6,11}

Group 13 collective credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). No novelty, peer review or bounty claim.

**Theorem.** Every balanced nonnegative integral count vector on ordinary residues R=(1,2,4,5,6,11) plus exactly one 7 has zero-sum partition optimum equal to the floor of the primitive-configuration LP optimum at arbitrary length.

## Proof

Use the [ordinary support theorem](mod14-ordinary-1245611-floor-equality-2026-12-22.md) and the [preceding singleton certificate](mod14-singleton7-1235810-floor-equality.md).

An extended minimal zero-sum multiset is either an ordinary primitive P, a singleton-7 primitive (p,1) with ordinary part p in S, or (7,7). Ordinary minimal zero-sum parts have length at most 14. Generate S by ordinary nonempty multisets of length at most 13 and weighted sum 7 modulo 14 containing no nonempty ordinary zero-sum part. There are 104 ordinary primitives and 35 singleton parts.

For an arbitrary nonnegative ordinary right-hand side, the ordinary LP is feasible by fractional pure columns and bounded. Every feasible ordinary dual r in unscaled units has r·p≥1/2 for each p in S because 2p is balanced and has an ordinary primitive partition of at least one group. Appending price 1/2 for 7 therefore yields a feasible extended dual. The ordinary optimal primal solution plus half of the pure (7,7) column is extended-primal feasible, proving the extended LP optimum equals the ordinary optimum plus 1/2.

The ordinary theorem bounds the total column length of an optimal independent positive basis by 73: at most one length-14 pure column by complementary slackness, with exact threshold ranks 6 for 1–11, 4 for 12, 2 for 13, 1 for 14 when one pure column is allowed. Flooring the ordinary coefficients leaves an integral ordinary remainder of sum 7 modulo 14 and length strictly below 73. The residual fractional coefficients remain optimal by substitution. Including the distinguished singleton gives length at most 73; we check through 74 as a conservative cap. Restoring removed integer groups extends the result to arbitrary length.

For each bounded extended vector (x,1), the 45 ordinary numerator rows r/56 are feasible when lifted by price 28/56. Thus f=floor((min_r r·x+28)/56) bounds the integer optimum above. If a fitting p in S has r·(x−p)≥56(f−1) for every row, the remaining ordinary balanced vector is of length at most 72, within the ordinary theorem's bounded predecessor certificate. It has integer optimum at least f−1. Adding the distinguished group gives f; integer optimum≤floor LP≤f proves equality. Zero remainder is included. The exact verifier checks all vectors and includes exact partition DP fallback, never needed in independent replay.

## Reproduction

Research lane and independent root execution verified all 19,853,825 balanced vectors, no unresolved or DP fallbacks in root replay, no row repairs. Exact bounded integer arithmetic remains within JavaScript safe range. The ordinary theorem is an explicit proof dependency.

```javascript
const R=[1,2,4,5,6,11],rows=[[4,8,16,20,24,44],[12,24,48,4,16,20],[20,40,24,44,8,52],[36,16,32,12,48,4],[44,32,8,52,40,36],[52,48,40,36,32,12],[56,56,8,24,56,8],[56,8,16,20,24,16],[20,56,24,56,8,24],[5,56,16,56,56,41],[20,56,24,16,8,56],[5,56,16,20,24,41],[31,56,26,56,46,5],[5,10,17,56,23,41],[20,56,24,16,8,24],[16,56,8,56,40,8],[16,56,10,23,36,10],[19,38,24,16,9,24],[5,10,16,20,24,41],[18,36,23,17,10,23],[32,8,16,20,56,16],[32,8,56,20,24,16],[16,30,10,23,36,10],[5,10,17,20,23,41],[11,56,20,18,17,23],[35,16,30,13,46,5],[32,8,16,20,24,16],[14,28,21,18,14,21],[11,22,20,18,17,23],[15,30,11,23,34,11],[13,25,18,19,20,18],[12,24,20,18,16,20],[31,20,26,15,56,5],[21,28,14,21,56,7],[16,32,8,24,56,8],[20,40,56,16,8,24],[20,40,24,56,8,24],[20,40,24,16,8,56],[20,40,24,16,8,24],[56,56,26,15,46,5],[56,56,14,21,42,7],[56,56,8,24,40,8],[31,20,26,15,46,5],[21,28,14,21,42,7],[16,32,8,24,40,8]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==104||S.length!==35||rows.length!==45||!rows.every(r=>P.every(p=>dot(r,p)>=56)&&S.every(p=>dot(r,p)>=28)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<rows.length;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+28)/56),t=56*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=73;l++){en(0,l,0,7,test);if(l%10===0)console.log({totalLength:l+1,n,dp});}
if(n!==19853825)throw Error("census");console.log({n,dp});
```

Eighth of twelve maximal opposite-free singleton-7 support families. Four remain. Arbitrary multiplicity of residue 7 needs separate proof. No general modulus or Omega claim.


---

## Source: [mod14-singleton7-123469-floor-equality.md](mod14-singleton7-123469-floor-equality.md)

Source blob: `90de7880a2a184bb217361064934e4ce15021486`. Original proof text and reproduction code follow.

# Exact LP floor equality modulo 14 with one residue 7: support {1,2,3,4,6,9}

Group 13 collective credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). No novelty, peer review or bounty claim.

**Theorem.** Every balanced nonnegative integral count vector on ordinary residues R=(1,2,3,4,6,9) plus exactly one 7 has zero-sum partition optimum equal to the floor of the primitive-configuration LP optimum at arbitrary length.

## Proof

Use the [ordinary support theorem](mod14-ordinary-123469-floor-equality-2026-12-22.md) and the [preceding singleton certificate](mod14-singleton7-1245611-floor-equality.md).

An extended minimal zero-sum multiset is either an ordinary primitive P, a singleton-7 primitive (p,1) with ordinary part p in S, or (7,7). Ordinary minimal zero-sum parts have length at most 14. Generate S by ordinary nonempty multisets of length at most 13 and weighted sum 7 modulo 14 containing no nonempty ordinary zero-sum part. There are 139 ordinary primitives and 36 singleton parts.

For an arbitrary nonnegative ordinary right-hand side, the ordinary LP is feasible by fractional pure columns and bounded. Every feasible ordinary dual r in unscaled units has r·p≥1/2 for each p in S because 2p is balanced and has an ordinary primitive partition of at least one group. Appending price 1/2 for 7 therefore yields a feasible extended dual. The ordinary optimal primal solution plus half of the pure (7,7) column is extended-primal feasible, proving the extended LP optimum equals the ordinary optimum plus 1/2.

The ordinary theorem bounds the total column length of an optimal independent positive basis by 77: at most one length-14 pure column by complementary slackness, with exact threshold ranks 6 for 1–12, 4 for 13, 1 for 14 when one pure column is allowed. Flooring the ordinary coefficients leaves an integral ordinary remainder of sum 7 modulo 14 and length strictly below 77. The residual fractional coefficients remain optimal by substitution. Including the distinguished singleton gives length at most 77; we check through 78 as a conservative cap. Restoring removed integer groups extends the result to arbitrary length.

For each bounded extended vector (x,1), the 54 ordinary numerator rows r/14 are feasible when lifted by price 7/14. Thus f=floor((min_r r·x+7)/14) bounds the integer optimum above. If a fitting p in S has r·(x−p)≥14(f−1) for every row, the remaining ordinary balanced vector is of length at most 76, within the ordinary theorem's bounded predecessor certificate. It has integer optimum at least f−1. Adding the distinguished group gives f; integer optimum≤floor LP≤f proves equality. Zero remainder is included. The exact verifier checks all vectors and includes exact partition DP fallback, never needed in independent replay.

## Reproduction

Research lane and independent root execution verified all 26,959,755 balanced vectors, no unresolved or DP fallbacks in root replay, no row repairs. Exact bounded integer arithmetic remains within JavaScript safe range. The ordinary theorem is an explicit proof dependency.

```javascript
const R=[1,2,3,4,6,9],rows=[[1,2,3,4,6,9],[3,6,9,12,4,13],[5,10,1,6,2,3],[9,4,13,8,12,11],[11,8,5,2,10,1],[13,12,11,10,8,5],[14,2,14,14,6,2],[2,3,14,14,6,6],[14,2,14,4,6,2],[3,14,4,3,14,14],[2,3,4,14,6,7],[2,3,14,5,6,7],[2,4,14,14,5,4],[2,3,5,14,6,6],[3,14,4,3,8,14],[3,14,4,3,14,8],[3,5,4,3,14,14],[2,3,4,5,6,7],[2,4,5,14,5,5],[2,3,5,6,6,6],[3,14,4,3,8,8],[4,14,5,2,14,14],[3,5,4,3,8,14],[3,5,4,3,14,8],[2,4,5,7,5,5],[4,3,7,6,14,4],[2,4,6,14,5,4],[2,2,4,4,6,8],[3,4,6,7,5,4],[3,5,4,3,8,8],[5,3,8,14,14,3],[5,3,14,6,14,3],[5,3,8,6,6,3],[5,2,7,4,14,5],[4,14,5,2,10,14],[6,2,8,4,14,4],[4,14,5,2,14,8],[5,2,7,4,6,5],[6,3,8,5,14,3],[4,8,5,2,14,14],[6,2,8,4,6,4],[7,2,9,4,14,3],[6,3,8,5,6,3],[7,2,9,4,6,3],[4,8,5,2,10,8],[8,2,10,14,14,2],[2,14,14,8,5,4],[2,4,14,8,5,4],[2,14,6,8,5,4],[8,2,10,14,6,2],[8,2,14,4,6,2],[2,4,6,8,5,4],[14,2,10,4,6,2],[8,2,10,4,6,2]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==139||S.length!==36||rows.length!==54||!rows.every(r=>P.every(p=>dot(r,p)>=14)&&S.every(p=>dot(r,p)>=7)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<rows.length;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+7)/14),t=14*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=77;l++){en(0,l,0,7,test);if(l%10===0)console.log({totalLength:l+1,n,dp});}
if(n!==26959755)throw Error("census");console.log({n,dp});
```

Ninth of twelve maximal opposite-free singleton-7 support families. Three remain. Arbitrary multiplicity of residue 7 needs separate proof. No general modulus or Omega claim.


---

## Source: [mod14-singleton7-123489-floor-equality.md](mod14-singleton7-123489-floor-equality.md)

Source blob: `466b396a24c242e3613738924ae2e4391fc48f9c`. Original proof text and reproduction code follow.

# Exact LP floor equality modulo 14 with one residue 7: support {1,2,3,4,8,9}

Group 13 collective credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). No novelty, peer review or bounty claim.

**Theorem.** Every balanced nonnegative integral count vector on ordinary residues R=(1,2,3,4,8,9) plus exactly one 7 has zero-sum partition optimum equal to the floor of the primitive-configuration LP optimum at arbitrary length.

## Proof

Use the [ordinary support theorem](mod14-ordinary-123489-floor-equality-2026-12-22.md) and the [preceding singleton certificate](mod14-singleton7-123469-floor-equality.md).

An extended minimal zero-sum multiset is either an ordinary primitive P, a singleton-7 primitive (p,1) with ordinary part p in S, or (7,7). Ordinary minimal zero-sum parts have length at most 14. Generate S by ordinary nonempty multisets of length at most 13 and weighted sum 7 modulo 14 containing no nonempty ordinary zero-sum part. There are 124 ordinary primitives and 48 singleton parts.

For an arbitrary nonnegative ordinary right-hand side, the ordinary LP is feasible by fractional pure columns and bounded. Every feasible ordinary dual r in unscaled units has r·p≥1/2 for each p in S because 2p is balanced and has an ordinary primitive partition of at least one group. Appending price 1/2 for 7 therefore yields a feasible extended dual. The ordinary optimal primal solution plus half of the pure (7,7) column is extended-primal feasible, proving the extended LP optimum equals the ordinary optimum plus 1/2.

The ordinary theorem bounds the total column length of an optimal independent positive basis by 75: at most one length-14 pure column by complementary slackness, with exact threshold ranks 6 for 1–11, 5 for 12, 3 for 13, 1 for 14 when one pure column is allowed. Flooring the ordinary coefficients leaves an integral ordinary remainder of sum 7 modulo 14 and length strictly below 75. The residual fractional coefficients remain optimal by substitution. Including the distinguished singleton gives length at most 75; we check through 76 as a conservative cap. Restoring removed integer groups extends the result to arbitrary length.

For each bounded extended vector (x,1), the 65 ordinary numerator rows r/14 are feasible when lifted by price 7/14. Thus f=floor((min_r r·x+7)/14) bounds the integer optimum above. If a fitting p in S has r·(x−p)≥14(f−1) for every row, the remaining ordinary balanced vector is of length at most 74, within the ordinary theorem's bounded predecessor certificate. It has integer optimum at least f−1. Adding the distinguished group gives f; integer optimum≤floor LP≤f proves equality. Zero remainder is included. The exact verifier checks all vectors and includes exact partition DP fallback, never needed in independent replay.

## Reproduction

Research lane and independent root execution verified all 23,180,744 balanced vectors, no unresolved or DP fallbacks in root replay, no row repairs. Exact bounded integer arithmetic remains within JavaScript safe range. The ordinary theorem is an explicit proof dependency.

```javascript
const R=[1,2,3,4,8,9],rows=[[1,2,3,4,8,9],[3,6,9,12,10,13],[5,10,1,6,12,3],[9,4,13,8,2,11],[11,8,5,2,4,1],[13,12,11,10,6,5],[2,14,4,14,6,14],[2,3,14,14,5,6],[14,2,14,4,14,2],[2,14,14,14,2,4],[2,14,4,4,6,14],[3,14,4,3,6,14],[14,3,4,14,6,14],[14,3,4,14,6,7],[2,3,4,4,7,14],[2,3,4,14,6,7],[2,3,14,4,7,8],[2,14,4,4,6,8],[14,4,5,14,4,14],[14,4,5,14,4,5],[2,14,5,6,4,14],[2,14,5,14,4,5],[2,4,14,6,4,6],[2,4,5,14,4,5],[2,4,4,4,6,14],[14,14,6,14,2,14],[14,4,6,14,2,4],[3,14,5,4,4,14],[3,5,4,3,6,14],[3,14,4,3,6,8],[4,14,5,2,4,14],[2,3,4,4,7,8],[2,4,5,6,4,6],[2,4,14,14,2,14],[2,14,6,7,3,5],[2,4,14,7,3,5],[2,4,6,7,3,5],[3,5,4,3,6,8],[14,2,14,4,8,2],[2,2,4,4,14,8],[3,6,5,4,4,14],[4,3,7,6,14,4],[3,6,5,4,4,7],[4,7,5,3,4,14],[4,7,5,3,4,7],[4,8,5,2,4,14],[2,2,4,4,8,8],[2,14,6,14,2,4],[2,4,14,14,2,4],[5,3,8,14,14,3],[4,14,5,2,4,8],[5,3,14,6,14,3],[4,3,7,6,5,4],[2,4,6,8,2,4],[5,2,7,4,14,5],[5,3,8,14,5,3],[6,2,8,4,14,4],[5,3,8,6,5,3],[6,3,8,5,14,3],[7,2,9,4,14,3],[4,8,5,2,4,8],[6,3,8,5,6,3],[8,2,10,14,14,2],[7,2,9,4,8,3],[8,2,10,4,8,2]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==124||S.length!==48||rows.length!==65||!rows.every(r=>P.every(p=>dot(r,p)>=14)&&S.every(p=>dot(r,p)>=7)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<rows.length;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+7)/14),t=14*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=75;l++){en(0,l,0,7,test);if(l%10===0)console.log({totalLength:l+1,n,dp});}
if(n!==23180744)throw Error("census");console.log({n,dp});
```

Tenth of twelve maximal opposite-free singleton-7 support families. Two remain. Arbitrary multiplicity of residue 7 needs separate proof. No general modulus or Omega claim.


---

## Source: [mod14-singleton7-1246911-floor-equality.md](mod14-singleton7-1246911-floor-equality.md)

Source blob: `be59548de934b2daad085362ceced20cd0784a63`. Original proof text and reproduction code follow.

# Exact LP floor equality modulo 14 with one residue 7: support {1,2,4,6,9,11}

Group 13 collective credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). No novelty, peer review or bounty claim.

**Theorem.** Every balanced nonnegative integral count vector on ordinary residues R=(1,2,4,6,9,11) plus exactly one 7 has zero-sum partition optimum equal to the floor of the primitive-configuration LP optimum at arbitrary length.

## Proof

Use the [ordinary support theorem](mod14-ordinary-1246911-floor-equality-2026-12-22.md) and the [preceding singleton certificate](mod14-singleton7-123489-floor-equality.md).

An extended minimal zero-sum multiset is either an ordinary primitive P, a singleton-7 primitive (p,1) with ordinary part p in S, or (7,7). Ordinary minimal zero-sum parts have length at most 14. Generate S by ordinary nonempty multisets of length at most 13 and weighted sum 7 modulo 14 containing no nonempty ordinary zero-sum part. There are 91 ordinary primitives and 47 singleton parts.

For an arbitrary nonnegative ordinary right-hand side, the ordinary LP is feasible by fractional pure columns and bounded. Every feasible ordinary dual r in unscaled units has r·p≥1/2 for each p in S because 2p is balanced and has an ordinary primitive partition of at least one group. Appending price 1/2 for 7 therefore yields a feasible extended dual. The ordinary optimal primal solution plus half of the pure (7,7) column is extended-primal feasible, proving the extended LP optimum equals the ordinary optimum plus 1/2.

The ordinary theorem bounds the total column length of an optimal independent positive basis by 73: at most one length-14 pure column by complementary slackness, by the exact threshold rank sums 70 without pure columns and 72,72,73 for pure residue 1,9,11 respectively. Flooring the ordinary coefficients leaves an integral ordinary remainder of sum 7 modulo 14 and length strictly below 73. The residual fractional coefficients remain optimal by substitution. Including the distinguished singleton gives length at most 73; we check through 74 as a conservative cap. Restoring removed integer groups extends the result to arbitrary length.

For each bounded extended vector (x,1), the 123 ordinary numerator rows r/56 are feasible when lifted by price 28/56. Thus f=floor((min_r r·x+28)/56) bounds the integer optimum above. If a fitting p in S has r·(x−p)≥56(f−1) for every row, the remaining ordinary balanced vector is of length at most 72, within the ordinary theorem's bounded predecessor certificate. It has integer optimum at least f−1. Adding the distinguished group gives f; integer optimum≤floor LP≤f proves equality. Zero remainder is included. The exact verifier checks all vectors and includes exact partition DP fallback, never needed in independent replay.

## Reproduction

Research lane and independent root execution verified all 19,853,819 balanced vectors, no unresolved or DP fallbacks in root replay, no row repairs. Exact bounded integer arithmetic remains within JavaScript safe range. The ordinary theorem is an explicit proof dependency.

```javascript
const R=[1,2,4,6,9,11],rows=[[4,8,16,24,36,44],[12,24,48,16,52,20],[20,40,24,8,12,52],[36,16,32,48,44,4],[44,32,8,40,4,36],[52,48,40,32,20,12],[56,8,56,24,8,16],[20,56,24,8,56,24],[5,56,56,23,31,41],[5,56,16,56,56,41],[56,56,24,8,12,24],[20,56,56,8,12,24],[31,56,26,56,56,5],[9,56,56,56,16,29],[5,10,56,23,31,56],[56,56,8,56,56,8],[31,56,26,56,41,5],[41,26,10,36,5,31],[56,8,16,24,56,16],[32,8,16,56,8,16],[5,56,16,24,35,41],[5,10,17,23,56,41],[5,10,56,23,31,41],[20,56,24,8,12,24],[16,56,8,40,56,8],[16,56,56,38,29,9],[9,18,56,19,16,29],[9,56,31,56,16,29],[5,10,20,23,31,56],[32,8,16,24,8,16],[16,31,9,38,56,9],[5,10,16,24,35,41],[56,40,24,8,12,24],[14,27,56,26,14,15],[16,56,11,38,29,9],[9,18,31,19,16,29],[20,40,56,8,56,24],[20,40,24,8,56,24],[19,38,24,9,56,24],[16,31,9,38,31,9],[20,40,56,8,12,24],[20,40,24,8,12,24],[18,36,56,10,13,23],[14,27,28,26,14,15],[18,36,23,10,56,23],[19,38,24,9,13,24],[15,30,22,13,56,22],[18,36,25,10,13,23],[14,28,56,14,14,21],[6,12,17,22,33,38],[15,30,22,13,19,22],[13,26,17,22,56,17],[14,28,28,14,14,21],[23,16,56,22,11,17],[11,56,56,17,15,23],[11,22,56,17,15,23],[14,28,21,14,56,21],[13,26,17,22,26,17],[23,16,22,22,11,17],[12,56,56,16,15,20],[11,56,30,17,15,23],[13,25,56,20,15,18],[11,22,30,17,15,23],[12,24,56,16,15,20],[12,56,29,16,15,20],[13,25,28,20,15,18],[14,28,21,14,21,21],[27,12,17,22,56,17],[12,24,29,16,15,20],[29,9,56,24,9,56],[7,14,56,21,21,56],[5,9,18,24,33,42],[13,26,21,15,56,21],[29,9,18,24,9,56],[29,9,56,24,9,18],[7,14,28,21,21,56],[7,14,56,21,21,35],[13,26,21,15,22,21],[14,14,56,21,14,56],[5,10,20,23,31,41],[29,9,18,24,9,18],[8,16,56,20,16,56],[7,14,28,21,21,35],[10,20,19,18,56,26],[12,24,20,16,24,20],[14,14,28,21,14,56],[14,14,28,21,14,28],[8,16,32,20,16,56],[8,16,56,20,16,32],[16,31,56,56,29,9],[15,56,56,56,17,13],[16,31,56,38,29,9],[16,31,11,56,29,9],[8,16,32,20,16,32],[15,56,56,30,17,13],[15,56,24,56,17,13],[15,28,56,56,17,13],[16,31,11,38,29,9],[15,56,24,30,17,13],[15,28,56,30,17,13],[15,28,24,56,17,13],[14,56,56,56,14,14],[15,28,24,30,17,13],[14,56,56,28,14,14],[14,56,28,56,14,14],[14,28,56,56,14,14],[14,56,28,28,14,14],[14,28,56,28,14,14],[14,28,28,56,14,14],[14,28,28,28,14,14],[56,56,14,56,35,7],[56,56,8,56,32,8],[56,20,26,56,41,5],[56,28,14,56,35,7],[56,32,8,56,32,8],[21,56,14,56,35,7],[16,56,8,56,32,8],[31,20,26,56,56,5],[21,28,14,56,56,7],[16,32,8,56,56,8],[31,20,26,46,41,5],[21,28,14,42,35,7],[16,32,8,40,32,8]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==91||S.length!==47||rows.length!==123||!rows.every(r=>P.every(p=>dot(r,p)>=56)&&S.every(p=>dot(r,p)>=28)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<rows.length;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+28)/56),t=56*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=73;l++){en(0,l,0,7,test);if(l%10===0)console.log({totalLength:l+1,n,dp});}
if(n!==19853819)throw Error("census");console.log({n,dp});
```

Eleventh of twelve maximal opposite-free singleton-7 support families. One remains. Arbitrary multiplicity of residue 7 needs separate proof. No general modulus or Omega claim.


---

## Source: [mod14-singleton7-1248911-floor-equality.md](mod14-singleton7-1248911-floor-equality.md)

Source blob: `17ca2a8e980a2f7bc177284dd3cb70fd5b0fae13`. Original proof text and reproduction code follow.

# Exact LP floor equality modulo 14 with one residue 7: support {1,2,4,8,9,11}

Group 13 collective credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). No novelty, peer review or bounty claim.

**Theorem.** Every balanced nonnegative integral count vector on ordinary residues R=(1,2,4,8,9,11) plus exactly one 7 has zero-sum partition optimum equal to the floor of the primitive-configuration LP optimum at arbitrary length.

## Proof

Use the [ordinary support theorem](mod14-ordinary-1248911-floor-equality-2026-12-22.md) and the [preceding singleton certificate](mod14-singleton7-1246911-floor-equality.md).

An extended minimal zero-sum multiset is either an ordinary primitive P, a singleton-7 primitive (p,1) with ordinary part p in S, or (7,7). Ordinary minimal zero-sum parts have length at most 14. Generate S by ordinary nonempty multisets of length at most 13 and weighted sum 7 modulo 14 containing no nonempty ordinary zero-sum part. There are 110 ordinary primitives and 64 singleton parts.

For an arbitrary nonnegative ordinary right-hand side, the ordinary LP is feasible by fractional pure columns and bounded. Every feasible ordinary dual r in unscaled units has r·p≥1/2 for each p in S because 2p is balanced and has an ordinary primitive partition of at least one group. Appending price 1/2 for 7 therefore yields a feasible extended dual. The ordinary optimal primal solution plus half of the pure (7,7) column is extended-primal feasible, proving the extended LP optimum equals the ordinary optimum plus 1/2.

The ordinary theorem bounds the total column length of an optimal independent positive basis by 77: at most one length-14 pure column by complementary slackness, with exact threshold ranks 6 for 1–12, 4 for 13, 1 for 14 when one pure column is allowed. Flooring the ordinary coefficients leaves an integral ordinary remainder of sum 7 modulo 14 and length strictly below 77. The residual fractional coefficients remain optimal by substitution. Including the distinguished singleton gives length at most 77; we check through 78 as a conservative cap. Restoring removed integer groups extends the result to arbitrary length.

For each bounded extended vector (x,1), the 56 ordinary numerator rows r/56 are feasible when lifted by price 28/56. Thus f=floor((min_r r·x+28)/56) bounds the integer optimum above. If a fitting p in S has r·(x−p)≥56(f−1) for every row, the remaining ordinary balanced vector is of length at most 76, within the ordinary theorem's bounded predecessor certificate. It has integer optimum at least f−1. Adding the distinguished group gives f; integer optimum≤floor LP≤f proves equality. Zero remainder is included. The exact verifier checks all vectors and includes exact partition DP fallback, never needed in independent replay.

## Reproduction

Research lane and independent root execution verified all 26,959,750 balanced vectors, no unresolved or DP fallbacks in root replay, no row repairs. Exact bounded integer arithmetic remains within JavaScript safe range. The ordinary theorem is an explicit proof dependency.

```javascript
const R=[1,2,4,8,9,11],rows=[[4,8,16,32,36,44],[12,24,48,40,52,20],[20,40,24,48,12,52],[36,16,32,8,44,4],[44,32,8,16,4,36],[52,48,40,24,20,12],[56,26,56,56,5,31],[56,8,16,56,8,16],[16,56,8,16,56,8],[8,16,56,8,16,56],[9,56,56,56,16,29],[29,56,56,31,9,16],[5,10,20,26,31,41],[9,56,31,56,16,29],[9,18,56,56,16,29],[41,26,10,20,5,31],[29,56,18,31,9,16],[16,31,56,18,29,9],[9,18,31,56,16,29],[8,16,32,8,16,32],[31,20,26,10,41,5],[35,16,30,10,41,5],[43,56,8,16,5,35],[16,32,8,16,32,8],[35,14,14,28,7,21],[32,8,56,56,8,16],[9,18,31,11,16,29],[32,8,16,32,8,16],[16,31,11,56,29,9],[29,11,56,56,9,16],[13,56,56,56,15,17],[16,31,11,18,29,9],[29,11,56,31,9,16],[29,11,18,56,9,16],[17,56,56,28,13,15],[13,56,28,56,15,17],[13,26,56,56,15,17],[29,11,18,31,9,16],[17,56,26,28,13,15],[15,28,56,26,17,13],[13,26,28,56,15,17],[13,26,28,24,15,17],[15,28,24,56,17,13],[17,24,56,56,13,15],[14,56,56,56,14,14],[15,28,24,26,17,13],[17,24,56,28,13,15],[17,24,26,56,13,15],[14,56,56,28,14,14],[14,56,28,56,14,14],[14,28,56,56,14,14],[17,24,26,28,13,15],[14,56,28,28,14,14],[14,28,56,28,14,14],[14,28,28,56,14,14],[14,28,28,28,14,14]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==110||S.length!==64||rows.length!==56||!rows.every(r=>P.every(p=>dot(r,p)>=56)&&S.every(p=>dot(r,p)>=28)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<rows.length;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+28)/56),t=56*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=77;l++){en(0,l,0,7,test);if(l%10===0)console.log({totalLength:l+1,n,dp});}
if(n!==26959750)throw Error("census");console.log({n,dp});
```

Twelfth of twelve maximal opposite-free singleton-7 support families. This completes the singleton support catalogue. The arbitrary-multiplicity extension follows separately by exact opposite-pair extraction and the ordinary theorem. No Omega or bounty claim.


---

## Source: [mod14-all-residue-types-floor-equality.md](mod14-all-residue-types-floor-equality.md)

Source blob: `808141ee700c0307b71a2fcbd18d36baa59c85e4`. Original proof text and reproduction code follow.

# Exact LP floor rounding for all balanced multisets modulo fourteen

Group 13 collective research credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). Not externally peer reviewed or novelty-certified. This is a zero-sum partition theorem, not a result on Omega or a bounty award.

**Theorem.** For every finite multiset of residues modulo 14 with total zero, including arbitrary multiplicities of 0 and 7, the maximum number of nonempty zero-sum groups equals the floor of the primitive-configuration LP optimum.

## Proof

Use the definitions and exchange from the [ordinary modulo-14 theorem](mod14-all-ordinary-residue-types-floor-equality.md). Every primitive is a nonempty balanced multiset having no proper nonempty balanced submultiset; it has length at most 14. A maximum partition uses primitives. The LP maximizes their total multiplicity at matched input counts, with nonnegative real coefficients.

Every zero occurs only in its singleton primitive, so each removed zero decreases both optima by exactly one. For any selected pair of nonzero inverse residues, including two copies of 7, the integer exchange is exact. If the selected atoms already belong to one primitive, it must be that pair. Otherwise remove them from their two primitives, reserve the inverse pair, and partition the union of the remaining atoms into primitives: it is balanced and nonempty because each original primitive had at least two atoms. Thus the replacement makes at least two groups, so reserving the pair does not reduce the original optimum. Removing the reserved pair decreases the optimum by exactly one, as adding it to any residual partition gives the reverse inequality.

For the LP use a rational optimal basic solution and clear denominators D. Its scaled multiplicities are an integer partition of D copies of the original multiset. Extract and reserve D inverse pairs with the previous exchange, choosing unreserved atoms at each step, even when both selected residues are 7. After removing those reserved groups, the remaining partition has at least D times the original LP optimum minus D groups and exactly D times the reduced counts. Divide by D to obtain a feasible LP for the reduced input. Adding one inverse group to a feasible residual LP gives the reverse inequality, proving exact LP decrement one. This argument needs only one inverse pair in the original counts (two copies of the same residue for 7).

Repeatedly remove zeros and inverse pairs. The remaining counts are opposite-free on the six ordinary pairs (1,13),(2,12),(3,11),(4,10),(5,9),(6,8), and contain either zero or exactly one residue 7. Every reduction subtracted the same integer from both optima, so floor equality is preserved and restored. In the no-7 case apply the ordinary theorem.

For the singleton-7 case, embed the ordinary support in one of the 64 maximal opposite-free choices. Multiplication by each unit modulo 14 (1,3,5,9,11,13) fixes residue 7, preserves balance, and bijects primitive configurations and integer partitions; absent residues may be assigned count zero. The 64 choices fall into exactly twelve unit orbits, the same representatives as in the ordinary theorem. Each now has an all-length singleton certificate, with the older first certificate even allowing arbitrary multiplicity of 7 on its support.

## Complete certificate catalogue

- [1, 2, 3, 4, 5, 6 plus 7](mod14-singleton7-123456-floor-equality.md) (source blob `0a37ecb1bc54daab43b1faf72bb69e7716e6ee34`)
- [1, 2, 3, 4, 5, 8 plus 7](mod14-singleton7-123458-floor-equality.md) (source blob `22a75812ec2da7b4d34ea2fc80abd5d7cf40468e`)
- [1, 2, 3, 4, 6, 9 plus 7](mod14-singleton7-123469-floor-equality.md) (source blob `90de7880a2a184bb217361064934e4ce15021486`)
- [1, 2, 3, 4, 8, 9 plus 7](mod14-singleton7-123489-floor-equality.md) (source blob `466b396a24c242e3613738924ae2e4391fc48f9c`)
- [1, 2, 3, 5, 8, 10 plus 7](mod14-singleton7-1235810-floor-equality.md) (source blob `8d1e9f2eaf965a13d306433a6662181818d37f1b`)
- [1, 2, 3, 8, 9, 10 plus 7](mod14-singleton7-1238910-floor-equality.md) (source blob `beba36de6c3d105175ffcd330df1be104b6f2d04`)
- [1, 6, 9, 10, 11, 12 plus 7](mod14-singleton7-169101112-floor-equality.md) (source blob `90d4bd25be59a1ca0bc0b88975fe9bd6b3bbafe1`)
- [1, 2, 4, 8, 9, 11 plus 7](mod14-singleton7-1248911-floor-equality.md) (source blob `17ca2a8e980a2f7bc177284dd3cb70fd5b0fae13`)
- [1, 2, 6, 9, 10, 11 plus 7](mod14-singleton7-12691011-floor-equality.md) (source blob `ac322607b75ccdcb283e14b1ae6db98cf3105224`)
- [1, 2, 4, 5, 6, 11 plus 7](mod14-singleton7-1245611-floor-equality.md) (source blob `ec0ca645c6fb9b7cc36f0e369e4e9ff319b4a83f`)
- [1, 2, 4, 6, 9, 11 plus 7](mod14-singleton7-1246911-floor-equality.md) (source blob `be59548de934b2daad085362ceced20cd0784a63`)
- [1, 3, 4, 5, 8, 12 plus 7](mod14-singleton7-1345812-floor-equality.md) (source blob `c63f8321317dfcaace3190377e9e98d5e93d0994`)

The twelve component proofs give primitive catalogues, feasible dual rows, rigorous optimal-basic remainder size bounds, and independently replayed exact finite enumeration (details in the individual papers). Their combination with the extraction and orbit arguments establishes the full modulus theorem.

## Exact orbit audit

```javascript
const units=[1,3,5,9,11,13];
const canon=R=>units.map(u=>R.map(r=>r*u%14).sort((a,b)=>a-b).join(",")).sort()[0];
const wanted=new Set(Array.from({length:64},(_,m)=>canon(Array.from({length:6},(_,i)=>m>>i&1?13-i:i+1))));
const representatives=[[1,2,3,4,5,6],[1,2,3,4,5,8],[1,2,3,4,6,9],[1,2,3,4,8,9],[1,2,3,5,8,10],[1,2,3,8,9,10],[1,6,9,10,11,12],[1,2,4,8,9,11],[1,2,6,9,10,11],[1,2,4,5,6,11],[1,2,4,6,9,11],[1,3,4,5,8,12]];
const got=new Set(representatives.map(canon));
if(!units.every(u=>u*7%14===7)||got.size!==12||wanted.size!==12||[...wanted].some(k=>!got.has(k)))throw Error("orbit cover");
console.log({maximalSupports:64,orbits:12,allCovered:true,unitsFix7:true});
```

Independent root audit of the 64 choices and all twelve source statements passed. This completes the modulo-14 case of LP-floor equality for zero-sum partition optimization; it does not prove analogous results for other unexamined moduli or establish external priority.


---

## Source: [mod15-first-support-floor-equality.md](mod15-first-support-floor-equality.md)

Source blob: `0df6ce6cf4f9bf5284aa41b89707c8edb6768517`. Original proof text and reproduction code follow.

# Exact floor equality on the first maximal opposite-free support modulo 15

**Group 13 collective research credit · Working paper · December 23, 2026**

[Collection index](README.md) · [Modulo-14 all-residue theorem](mod14-all-residue-types-floor-equality.md).

**Theorem.** For every finite multiset supported on the residues R={1,2,3,4,5,6,7} modulo 15 with sum zero modulo 15, the maximum number of parts into nonempty zero-sum groups equals the floor of its configuration linear-programming optimum. This holds at arbitrary multiplicities, including subsets of R and all images of R by multiplication by a unit modulo 15. Other maximal opposite-free support orbits are not covered.

## Definitions and finite induction

Write x∈N^7 for the counts and P for the set of nonempty zero-sum multiplicity vectors that have no smaller nonempty zero-sum submultiset. Every zero-sum group can be split until primitive, so the integer optimum is the maximum sum of nonnegative integer configuration counts with weighted columns P exactly equal to x. The LP replaces these counts by nonnegative reals. A dual vector u with u·p≥30 for each p∈P supplies the upper bound floor(u·x/30) for the integer optimum.

There are exactly 197 primitive columns, enumerated by increasing total length through 15. A primitive group cannot exceed 15: the prefix sums preceding the final sum must be different residues, since any repeated prefix would yield a proper nonempty zero-sum interval. The following ten integer dual rows all satisfy the 197 constraints. Let h(x)=floor(min_u u·x/30). The base empty multiset has optimum and h both zero. For each nonzero balanced x through length 92, the verifier checks existence of a fitting primitive p for which every dual row has u·(x−p)≥30(h(x)−1). By the induction hypothesis integer optimum(x−p)=h(x−p)≥h(x)−1. Adding p gives integer optimum(x)≥h(x), which is also an upper bound for it. Since the LP optimum lies between integer optimum(x) and min_u u·x/30, the floor of the LP optimum equals h(x).

The exact enumeration through 92 checked **992,468,766 nonzero balanced vectors**, zero predecessor misses. The final three lengths contain respectively 61,803,292; 65,878,122; and 70,174,521 balanced vectors. An independent residue-count dynamic program matched these counts and the cumulative total. The ten rows were revalidated against all 197 columns. No floating-point feasibility tolerance is used. The length-92 bound is justified below; it is not an arbitrary numerical cutoff.

```javascript
const R=[1,2,3,4,5,6,7],K=30,U=[[6,12,18,14,10,6,12],[2,4,6,8,10,12,14],[26,22,18,14,10,6,2],[16,2,18,4,20,6,22],[8,16,24,2,10,18,26],[6,12,18,9,15,6,12],[18,6,14,12,10,18,6],[18,6,9,12,15,18,6],[22,14,6,13,20,12,4],[11,7,18,14,10,6,17]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){for(let a=(w+7*t)%15;a<=t;a+=15){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==197 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));
let count=0;
for(let n=1;n<=92;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
```

## Reduction to length 92 for arbitrary counts

At length 15, the prefix sums of a primitive group occupy all residues. Exchanging two adjacent unequal entries would change exactly one of those prefix sums, leaving the others fixed; the changed sum would duplicate another residue. Since the reordered group is still primitive, this is impossible. Thus the length-15 primitives in R are the four pure vectors 15e_r for r=1,2,4,7.

Choose an optimal LP basic feasible solution. Its positive columns are linearly independent. An optimal dual exists. Two distinct pure length-15 columns cannot both be positive, since their dual equalities would give y_r=y_s=1/15. Choose the unique a in 1,...,14 with ar+s=0 modulo 15; distinct units imply a≤13. The group with a copies of r and one of s is primitive (no positive number below 15 of copies of r alone sums to zero, and the unique s requires those a copies). Its constraint would have value (a+1)/15<1, contradiction.

In each of five possible column sets (ordinary columns alone, or ordinary columns plus one of the four pure columns), linear independence is a matroid. Greedy selection by decreasing positive length maximizes total length of an independent set; the exact integer rank census below gives 91 without any pure column and 93 with each permitted pure column. A separate BigInt rank implementation reproduced all five sums.

Subtract the integer parts of the positive LP configuration counts. The residual multiset is balanced, nonnegative and integer, with length strictly below the total lengths of the selected independent columns when the residual is nonzero. It therefore has length at most 92. Optimal fractional counts on the original give optimal fractional counts for this remainder: a better LP expression for the remainder would improve the original. Use the finite induction theorem on the remainder, then add back the removed integer groups. The resulting integer count equals the floor of the original LP optimum. This proves the theorem for all lengths.

```javascript
let R=[1,2,3,4,5,6,7],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==197)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==91 || runs.slice(1).some(x=>x.sum!==93))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));
```

All verifier results are Group 13 computational and mathematical working results, not external peer review or priority claims. The complete unrestricted modulo-15 problem needs the other maximal support orbits and the relevant extraction argument; no global claim is made here.


---

## Source: [mod15-second-support-floor-equality.md](mod15-second-support-floor-equality.md)

Source blob: `140e55c2c22face61ed3578c1d21c7b1b1eda3e0`. Original proof text and reproduction code follow.

# Exact LP-floor rounding on the second maximal support modulo 15

**Group 13 collective working paper · December 23, 2026**

[Collection index](README.md) · [First support theorem](mod15-first-support-floor-equality.md). Scoped computer-assisted result; no external peer review or novelty claim.

## Theorem

Let (R=\{1,2,3,4,5,6,8\}\) in the cyclic group of order 15. For every nonnegative integer multiplicity vector x supported in R with weighted sum zero modulo 15, the maximum number of nonempty zero-sum groups in a partition equals the floor of its configuration LP optimum. The same holds for subsets and unit multiples of R. This is the second of 16 maximal opposite-free supports up to multiplication by units; the other 14 remain open here.

Let P denote the primitive nonempty balanced vectors (not containing a proper nonempty balanced subvector). Every optimal integer partition can be refined to primitive groups. The LP maximizes the sum of nonnegative variables λ_p subject to Σ λ_p p=x. Its dual minimizes y·x subject to y·p≥1. Thus the integer optimum is at most the floor of the LP optimum.

## Finite certificate

Enumerate primitive vectors in increasing total length through 15, rejecting every vector containing an earlier primitive. There are 245. Twelve integer rows U, divided by 30, are feasible dual solutions; all 2,940 constraints are checked exactly by the verifier.

For integer x let z(x)=floor(min_u u·x/30). For every nonzero balanced x in the finite remainder domain, the verifier finds a primitive p≤x for which all u·(x−p)≥30(z(x)−1). This is equivalent to z(x−p)≥z(x)−1. Strong induction on total length then gives an integer partition of at least z(x) groups (base x=0). Since the LP upper bound is ≤ the minimum of these feasible dual evaluations, all three quantities agree after flooring. No completeness of this dual list is needed.

The complete predecessor census through length 93 yielded 1,067,170,788 nonzero balanced vectors and no misses. The length-93 count is 74,702,022. Independently regenerated primitive count, all dual constraints, exact dynamic programming census, greedy basis ranks, and 7,751 predecessor cases through length 14 agree. The larger predecessor run completed in the research lane; the independent review did not repeat the billion-vector predecessor sweep.

## Reduction to all lengths

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,4,8.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 245 primitive columns and applying exact rational/integer elimination gave lengths [14,14,14,14,13,13,11] without any length-15 column, sum 93. For each allowed pure column, lengths [15,14,14,14,13,13,11], sum 94. This verifies upper bound 94 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=93. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–93 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

## Reproduction

The following exact integer-arithmetic JavaScript enumerates every balanced vector through length 93, independently of numerical LP fitting. The rows were originally discovered with floating-point search but the verifier uses only exact small integers. Run with Node.js; the billion-vector sweep is substantial.

```javascript
const R=[1,2,3,4,5,6,8],K=30,U=[[2,4,6,8,10,12,16],[16,2,18,4,20,6,8],[8,16,24,2,10,18,4],[6,12,18,14,10,6,18],[4,8,12,16,20,24,2],[8,16,9,17,10,18,4],[12,14,6,18,10,12,6],[16,12,18,14,10,6,8],[12,9,6,18,15,12,6],[6,12,18,9,15,6,18],[11,7,18,14,10,6,13],[14,13,12,11,10,9,7]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){for(let a=8*(w+8*t)%15;a<=t;a+=15){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==245 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
for(let n=1;n<=93;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
```

Expected total 1067170788; 245 primitives and 12 feasible rows. For the cap certificate run the independent exact BigInt rank script below separately.

```javascript
let R=[1,2,3,4,5,6,8],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==245)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==93 || runs.slice(1).some(x=>x.sum!==94))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));
```

Expected maximum basis length sums 93 without a pure length-15 column and 94 with any one allowed such pure column. As each fractional coefficient is strictly less than one, the integral remainder is at most 93. The preceding all-length proof applies. This paper does not prove the theorem on all modulo-15 residues.


---

## Source: [mod15-third-support-floor-equality.md](mod15-third-support-floor-equality.md)

Source blob: `e268f3823d79f562b435170849e0a3027a463846`. Original proof text and reproduction code follow.

# Exact LP-floor rounding on the third maximal support modulo 15

**Group 13 collective working paper · December 23, 2026 (Central time)**

[Collection index](README.md) · [First support theorem](mod15-first-support-floor-equality.md) · [Second support theorem](mod15-second-support-floor-equality.md). Scoped computer-assisted result; no external peer review or novelty claim.

## Theorem

For every nonnegative integer multiplicity vector x supported in R={1,2,3,4,5,7,9} with weighted sum zero modulo 15, the maximum number of nonempty zero-sum groups in a partition equals the floor of its configuration LP optimum. The same holds for subsets and unit multiples of R. This is the third of 16 maximal opposite-free support classes up to multiplication by units; the other 13 remain open here.

Let P denote all primitive nonempty balanced vectors (no proper nonempty balanced subvector). Any optimal integer partition can be refined to primitive groups. The configuration LP maximizes the sum of nonnegative variables λ_p subject to Σ λ_p p=x. Its dual minimizes y·x subject to y·p≥1, hence the integer optimum is at most the floor of the LP optimum.

## Finite certificate

Generate all primitives in increasing total length through 15, excluding vectors containing any earlier primitive; there are 176. Thirteen integer row vectors U, divided by 90, are feasible dual solutions; all 2,288 inequalities are checked exactly. An initial smaller row library left a loose upper bound; the final compact library was verified on the entire prefix, not only later cases.

For integer x let z(x)=floor(min_u u·x/90). For every nonzero balanced x in the finite remainder domain, the verifier finds a primitive p≤x such that u·(x−p)≥90(z(x)−1) for every row u, equivalently z(x−p)≥z(x)−1. Strong induction on length then supplies at least z(x) integer groups from x (base zero). Since the LP optimum is at most the minimum feasible dual evaluation, integer optimum, floor LP optimum and z(x) coincide. Dual completeness is not needed.

The full predecessor census through length 89 yielded 794,612,831 nonzero balanced vectors and no misses; length 89 alone has 57,940,488. Independently regenerated all 176 primitives, all 2,288 dual constraints, exact residue count DP, all five greedy basis ranks and 7,751 predecessor cases through length 14 agree. The research lane completed the full predecessor sweep; the independent review did not repeat the entire large sweep.

## Reduction to all lengths

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,4,7.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 176 primitive columns and applying exact rational/integer elimination gave lengths [14,14,13,13,11,11,10] without any length-15 column, sum 86. For pure7 allowed lengths [15,14,14,13,13,11,10], sum 90; with pure1,2,4 allowed lengths [15,14,14,13,11,11,10], sum88. This verifies upper bound 90 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=89. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–89 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

## Reproduction

Exact integer JavaScript (Node.js). The final compact row library was discovered computationally; verification uses only exact small integers. Enumeration is large and may take time.

```javascript
const R=[1,2,3,4,5,7,9],K=90,U=[[78,66,54,42,30,6,72],[6,12,18,24,30,42,54],[42,24,36,48,30,24,18],[66,42,18,39,60,12,54],[54,18,42,36,30,18,36],[24,48,72,6,30,78,36],[42,54,36,18,30,54,18],[48,6,54,12,60,66,72],[12,24,36,48,60,39,18],[54,18,27,36,45,18,36],[42,39,36,33,30,24,18],[27,54,36,18,45,54,18],[22,44,36,28,50,34,18]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){for(let a=8*(w+9*t)%15;a<=t;a+=15){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==176 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
for(let n=1;n<=89;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
```

Expected total 794612831, 176 primitive groups, 13 feasible rows. The cap certificate below uses BigInt for exact rank.

```javascript
let R=[1,2,3,4,5,7,9],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==176)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==86 || runs.slice(1).some(x=>x.sum!==(x.pure[5]?90:88)))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));
```

Expected independent basis length sums 86 ordinary, 90 when pure residue 7 is allowed, and 88 with any of the other single allowed pure residues. The maximum 90 gives integer fractional remainder length at most 89. Three support classes are now closed; this does not establish unrestricted modulo-15 floor equality.


---

## Source: [mod15-fourth-support-floor-equality.md](mod15-fourth-support-floor-equality.md)

Source blob: `3d9f8f4e1861614b10a141ccc1752d930e0a8112`. Original proof text and reproduction code follow.

# Exact LP-floor rounding on the fourth maximal support modulo 15

**Group 13 collective working paper · December 23, 2026 (Central time)**

[Collection index](README.md) · [First support](mod15-first-support-floor-equality.md) · [Second support](mod15-second-support-floor-equality.md) · [Third support](mod15-third-support-floor-equality.md). Scoped computer-assisted result; no external peer review or novelty claim.

## Theorem

For every nonnegative integer multiplicity vector x supported in R={1,2,3,4,5,8,9} with weighted sum zero modulo 15, the maximum number of nonempty zero-sum groups in a partition equals the floor of its configuration LP optimum. The same holds for subsets and unit multiples of R. Four of the 16 maximal opposite-free support classes up to multiplication by units are now covered in this collection; twelve remain open here.

Let P denote all primitive nonempty balanced vectors (no proper nonempty balanced subvector). Any optimal integer partition can be refined to primitive groups. The configuration LP maximizes the sum of nonnegative variables λ_p subject to Σ λ_p p=x. Its dual minimizes y·x subject to y·p≥1. Weak duality bounds the integer optimum by the floor of the LP optimum.

## Finite certificate

Generate all primitives by increasing length through 15, excluding vectors containing an earlier primitive. There are 246. Eleven integer rows U, divided by 90, are feasible dual solutions; all 2,706 inequalities are checked exactly.

For integer x let z(x)=floor(min_u u·x/90). For every nonzero balanced x in the finite remainder domain, the verifier finds a primitive p≤x such that u·(x−p)≥90(z(x)−1) for all rows u. Thus z(x−p)≥z(x)−1. Strong induction on length gives at least z(x) integer groups (base zero). Since the LP optimum is at most the minimum feasible dual evaluation, the integer optimum, floor LP optimum and z(x) all agree. No dual completeness assumption is needed.

The full predecessor census through length 93 yielded 1,067,170,788 nonzero balanced vectors and no misses; length 93 alone counts 74,702,022. Independently regenerated all 246 primitives, all 2,706 dual constraints, residue count DP, the five maximum-weight basis calculations and 7,751 predecessor cases through length 14 agree. The research lane completed the full predecessor sweep; independent review did not repeat the entire large census.

## Reduction to all lengths

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,4,8.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 246 primitive columns and applying exact rational/integer elimination gave lengths [14,14,14,14,13,13,11] without any length-15 column, sum 93. For each allowed pure column, lengths [15,14,14,14,13,13,11], sum 94. This verifies upper bound 94 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=93. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–93 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

## Reproduction

Exact integer JavaScript, runnable with Node.js. Computationally discovered rows are checked with exact integers. The full enumeration is substantial.

```javascript
const R=[1,2,3,4,5,8,9],K=90,U=[[24,48,27,51,30,12,36],[6,12,18,24,30,48,54],[12,24,36,48,60,6,18],[36,42,18,54,30,18,54],[24,48,72,6,30,12,36],[42,54,36,18,30,36,18],[48,6,54,12,60,24,72],[42,24,36,48,30,36,18],[36,27,18,54,45,18,54],[42,39,36,33,30,21,18],[27,54,36,18,45,36,18]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){for(let a=(w+9*t)%15;a<=t;a+=15){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==246 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
for(let n=1;n<=93;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
```

Expected total 1067170788, 246 primitive groups, 11 feasible rows. The cap certificate below uses BigInt exact elimination.

```javascript
let R=[1,2,3,4,5,8,9],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==246)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==93 || runs.slice(1).some(x=>x.sum!==94))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));
```

Expected maximum independent basis length 93 ordinary and 94 with each single allowed pure residue. The strict fractional remainder bound is therefore at most 93. This proves all lengths for the stated support, not unrestricted modulo 15.


---

## Source: [mod15-fifth-support-floor-equality.md](mod15-fifth-support-floor-equality.md)

Source blob: `5afb889cee947e8b855f8c36187162978e6dedda`. Original proof text and reproduction code follow.

# Modulo-15 fifth maximal support: exact all-length floor equality

Group 13 collective credit. Working paper, December 24, 2026. See [research collection](README.md) and [fourth support](mod15-fourth-support-floor-equality.md). No external peer review, prize or priority claim.

**Theorem.** Let the residue support be R={1,2,3,4,6,7,10} in cyclic group C15, or a subset or unit multiple of R. For every balanced multiplicity vector x (nonnegative integral and dot product with R divisible by 15), the maximal number g(x) of nonempty zero-sum groups in a partition equals floor L(x), where L(x) is the configuration LP optimum over primitive zero-sum multiplicity vectors P. Arbitrary lengths are covered for this support. This is the fifth of sixteen maximal opposite-free support classes, not the full modulo-15 theorem.

## Definitions and certificate logic

An optimal partition uses only primitive zero-sum groups, since any nonprimitive group splits into two nonempty zero-sum groups. Every balanced vector has a primitive decomposition by induction. The integer optimum is therefore max sum of integer nonnegative multiplicities of primitive vectors p subject to sum lambda_p p=x. Its relaxation L uses real nonnegative multiplicities, with dual rows u/180 satisfying u·p≥180 for all p. The exact integer optimum is at most floor L(x), which is at most z(x)=floor min_u (u·x)/180 for any nonempty library of feasible rows.

For each nonzero balanced x through length 92, the length-by-length verifier checked a primitive p≤x with u·(x−p)≥180(z(x)−1) simultaneously for the relevant feasible library rows. Thus z(x−p)≥z(x)−1. By induction, for a fixed library, the subordinate integer optimum is at least that floor and adding p proves g(x)≥z(x). Base x=0 has optimum0. The actual replay used nested libraries, adding exact feasible rows after loose upper bounds at four lengths (not proven integrality gaps). Earlier exact g=floor L equalities imply g also equals the floor for any expanded feasible library, by sandwich, so preceding certified lengths remain valid; replay each affected length completely with its repaired library. No completeness assumption on the candidate dual family is needed.

The final library contains 21 /180 rows, all exactly feasible against 195 regenerated primitive vectors. The final-library alternative standalone replay below includes exact dynamic programming fallback if a predecessor is not found. It is supplied for reproduction; the full execution used the nested length-versioned libraries and replays, not an end-to-end run of this alternative source with the final library.

## All-length reduction

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,4,7.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 195 primitive columns and applying exact rational/integer elimination gave lengths [14,14,13,13,13,13,11] without any length-15 column, sum 91. For each allowed pure column, lengths [15,14,14,13,13,13,11], sum 93. This verifies upper bound 93 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=92. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–92 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

For the final inequality, if g(x')=floor L(x'), add the rounded-off integral columns back; L(x)=L(x')+sum floor(lambda_p), so g(x)≥floor L(x), and the reverse follows from relaxation. For subsets use zero counts in absent coordinates; unit multiplication bijects zero-sum groups and preserves both optimization values.

## Exact replay receipts

Canonical support fingerprint (exact-length balanced-vector counts at 1–7): [0,0,7,14,30,65,113]. This is support-specific, not a proof by itself. Final total 992,466,584 nonzero balanced vectors through length 92, zero unresolved. Original 17 dual rows through length75, 18 at76, 19 at77–78, 20 at79, 21 at80–92. A separate residue DP independently regenerated all 92 length counts, total and fingerprint. Root checks also regenerated the 195 primitives, verified all 4,095 final row constraints (minimum180), exact basis length sums91,93,93,93,93 and independently compared exact integer DP with the final dual floor on all 7,737 balanced nonzero vectors through length14. Full predecessor sweep is the worker's length-versioned execution, not an independent second billion-case replay.

Exact counts by increasing length 1–92:
```json
[0,0,7,14,30,65,113,195,341,534,814,1251,1808,2565,3643,4972,6697,9011,11805,15304,19789,25112,31601,39663,49084,60319,73943,89657,108086,129996,154980,183880,217691,255887,299554,349949,406422,470343,543291,624450,715515,818451,932247,1058988,1201060,1357224,1530024,1722322,1932635,2164005,2419820,2698343,3003171,3338300,3701682,4097527,4530525,4998278,5505696,6058210,6653029,7295854,7992929,8741049,9546757,10417177,11348675,12348710,13425390,14574580,15804730,17125040,18530825,20031635,21637821,23344095,25161220,27100787,29156879,31341535,33667670,36128718,38738085,41510136,44437569,47535249,50819121,54281088,57937605,61806268,65878122,70171347]
```

### Versioned repair and high-length receipts

Exact length 61: 3314729 sparse + 3338300 full, zero misses. Cumulative 64629918. Same seventeen rows, revalidated all 195 primitives.

Exact length 62: 3594176 sparse + 3701678 full, zero misses. Cumulative 71925772. Same seventeen rows, revalidated all 195 primitives.

Exact length 63: 3895398 sparse + 4097531 full, zero misses. Cumulative 79918701. Same seventeen rows, revalidated all 195 primitives.

Exact length 64: 4210520 sparse + 4530529 full, zero misses. Cumulative 88659750. Same seventeen rows, revalidated all 195 primitives.

Exact length 65: 4548483 sparse + 4998274 full, zero misses. Cumulative 98206507. Same seventeen rows, revalidated all 195 primitives.

Exact length 66: 4911481 sparse + 5505696 full, zero misses. Cumulative 108623684. Same seventeen rows, revalidated all 195 primitives.

Exact length 67: 5290470 sparse + 6058205 full, zero misses. Cumulative 119972359. Same seventeen rows, revalidated all 195 primitives.

Exact length 68: 5695677 sparse + 6653033 full, zero misses. Cumulative 132321069. Same seventeen rows, revalidated all 195 primitives.

Exact length 69: 6129530 sparse + 7295860 full, zero misses. Cumulative 145746459. Same seventeen rows, revalidated all 195 primitives.

Exact length 70: 6581655 sparse + 7992925 full, zero misses. Cumulative 160321039. Same seventeen rows, revalidated all 195 primitives.

Exact length 71: 7063681 sparse + 8741049 full, zero misses. Cumulative 176125769. Same seventeen rows, revalidated all 195 primitives.

Exact length 72: 7578288 sparse + 9546752 full, zero misses. Cumulative 193250809. Same seventeen rows, revalidated all 195 primitives.

Exact length 73: 8113645 sparse + 10417180 full, zero misses. Cumulative 211781634. Same seventeen rows, revalidated all 195 primitives.

Exact length 74: 8682955 sparse + 11348680 full, zero misses. Cumulative 231813269. Same seventeen rows, revalidated all 195 primitives.

Exact length 75: 9289115 sparse + 12348706 full, zero misses. Cumulative 253451090. Same seventeen rows, revalidated all 195 primitives.

Independent support receipt: canonical R=1,2,3,4,6,7,10, exact length1–7 census [0,0,7,14,30,65,113] by independent naive compositions and gcd3 tail, both agree. Cap92 per separate proof note. This fingerprint identifies the support but does not verify the large census.

Exact length 76: 9918705 sparse + 13425390 full, zero misses. Cumulative 276795185. Eighteen rows /180, revalidated all 195 primitives.

Certificate update at n76: scale original 17 rows by 2, denominator180. Append [42,180,36,180,72,69,60], exact min score180, objective4455/180 for x=[25,0,3,0,1,45,2]. Integer DP24, prior loose25. n76 exact replay passed. At n77 append [180,180,180,69,36,42,60], exact min score180, objective4455/180 for x=[0,0,0,45,5,25,2]. New library has 19 rows /180; n77 replay pending. Earlier proven floor identities preserved because added feasible dual rows can only lower already tight integer floors.

Exact length 77: 10586645 sparse + 14574575 full, zero misses. Cumulative 301956405. Nineteen rows /180, revalidated all 195 primitives.

Exact length 78: 11296052 sparse + 15804735 full, zero misses. Cumulative 329057192. Nineteen rows /180, revalidated all 195 primitives.

Certificate update at n79: two old floor26 predecessor misses x=[25,1,4,0,1,45,3] and [26,0,3,1,1,45,3]. Exact integer DP optimum25 for both (6380 and 5302 states). Add shared exact feasible row [42,84,36,78,72,69,60]/180; all195 primitive min score180, objective4635/180=25.75 for both. New library20 rows /180. n79 full replay pending.

Exact length 79: 12031834 sparse + 17125045 full, zero misses. Cumulative 358214071. Twenty rows /180, revalidated all 195 primitives.

Certificate update n80: three old floor26 predecessor misses x=[0,0,1,45,7,25,2], [0,1,0,45,6,26,2], [1,0,0,45,5,27,2]. Exact DP optimum25 for all (3828,3478,3092 states). Add shared exact feasible row [96,102,108,69,36,42,60]/180; min primitive score180, objective4635/180 for all. New library21 rows, n80 replay pending.

Exact length 80: 12810715 sparse + 18530820 full, zero misses. Cumulative 389555606. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 81: 13636035 sparse + 20031635 full, zero misses. Cumulative 423223276. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 82: 14490903 sparse + 21637815 full, zero misses. Cumulative 459351994. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 83: 15393985 sparse + 23344100 full, zero misses. Cumulative 498090079. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 84: 16348909 sparse + 25161227 full, zero misses. Cumulative 539600215. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 85: 17336787 sparse + 27100782 full, zero misses. Cumulative 584037784. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 86: 18378370 sparse + 29156879 full, zero misses. Cumulative 631573033. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 87: 19477592 sparse + 31341529 full, zero misses. Cumulative 682392154. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 88: 20613414 sparse + 33667674 full, zero misses. Cumulative 736673242. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 89: 21808881 sparse + 36128724 full, zero misses. Cumulative 794610847. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 90: 23068188 sparse + 38738080 full, zero misses. Cumulative 856417115. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 91: 24367986 sparse + 41510136 full, zero misses. Cumulative 922295237. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 92: 25733784 sparse + 44437563 full, zero misses. Cumulative 992466584. Twenty-one rows /180, revalidated all 195 primitives.


## Standalone exact cap verifier

```javascript
let R=[1,2,3,4,6,7,10],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==195)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==91 || runs.slice(1).some(x=>x.sum!==93))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));

```

## Standalone final-library replay

The tail condition for count a at residue7 and t−a at residue10 is 3a≡w+10t (mod15). If h=(w+10t) mod15 is divisible by3, a≡h/3 (mod5); otherwise no solution. The primitive enumeration in the cap verifier instead uses the naive final residue check.

Save as `verify-mod15-r5.js` and run under Node; count and exact constraints are asserted. The dynamic program is finite because each removal strictly reduces length. This version replays with all final rows from the start; the historical run used the nested libraries as described.

```javascript
const R=[1,2,3,4,6,7,10],K=180,U=[[156,132,108,84,36,12,120],[36,72,108,54,36,72,90],[132,84,36,78,72,24,60],[108,36,84,72,108,36,60],[96,12,108,24,36,132,60],[60,84,36,60,72,60,60],[12,24,36,48,72,84,120],[24,48,72,96,54,78,60],[48,96,144,12,108,156,120],[36,72,108,84,36,72,60],[72,84,36,48,72,84,60],[108,36,54,72,108,36,90],[60,84,108,60,36,60,60],[42,84,36,78,72,70,60],[60,30,90,60,90,60,60],[96,102,108,70,36,42,60],[60,60,60,60,60,60,60],[42,180,36,180,72,69,60],[180,180,180,69,36,42,60],[42,84,36,78,72,69,60],[96,102,108,69,36,42,60]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){let h=(w+10*t)%15;if(h%3)return;for(let a=h/3;a<=t;a+=5){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==195||U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
function opt(x){let M=new Map(),W=P.filter(p=>p.every((a,i)=>a<=x[i]));function dp(x){let key=x.join();if(M.has(key))return M.get(key);let k=0;for(let p of W)if(p.every((a,i)=>a<=x[i]))k=Math.max(k,1+dp(x.map((a,i)=>a-p[i])));M.set(key,k);return k}return dp(x)}
for(let n=1;n<=92;n++){let C=0,fall=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i]))){fall++;if(opt(x)!==z)throw Error(JSON.stringify({n,x,z}));}});count+=C;console.log(n,C,count,fall)}
if(count!==992466584)throw Error('census');

```

Five of sixteen maximal opposite-free support classes are now verified. The remaining eleven and unrestricted modulo-15 theorem stay open.


---

## Source: [mod15-sixth-support-floor-equality.md](mod15-sixth-support-floor-equality.md)

Source blob: `c4beba208fc1834dce727881b4ead0891e9db394`. Original proof text and reproduction code follow.

# Modulo-15 sixth maximal support: exact all-length floor equality

Group 13 collective credit. Working paper, December 24, 2026. See [research collection](README.md) and [fifth support](mod15-fifth-support-floor-equality.md). No external peer review, prize or priority claim.

**Theorem.** Let R={1,2,3,4,7,9,10} in C15 or a subset or unit multiple of R. For every balanced nonnegative integral multiplicity vector x (dot product with R divisible by15), the maximal number g(x) of nonempty zero-sum groups in a partition equals floor L(x), where L(x) is the configuration LP optimum over primitive zero-sum multiplicity vectors P. This covers arbitrary lengths for this support, the sixth of sixteen maximal opposite-free support classes. The general modulo-15 theorem remains open.

## Certificate logic

Every balanced vector decomposes into primitive zero-sum vectors, and refining nonprimitive groups cannot reduce the maximal group count. Thus g=integer configuration optimum and g≤floor L. Each row u/180 feasible for the LP dual satisfies u·p≥180 for every primitive p. Set z(x)=floor min_u(u·x)/180 for the fixed library. Then floor L≤z. For each nonzero balanced x through the remainder cap, the exact verifier finds p≤x with u·(x−p)≥180(z(x)−1) for every row. By induction from x=0, g(x−p)≥z(x−p)≥z(x)−1, so adding p gives g(x)≥z(x). The sandwich proves equality of all three. No claim that this finite dual library is complete is needed. The same 22 rows are used throughout the full length sweep; there were no repairs or misses.

## All-length reduction

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,4,7.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 170 primitive columns and applying exact rational/integer elimination gave lengths [14,14,13,13,11,10,9] without any length-15 column, sum 84. For pure7 allowed lengths [15,14,14,13,13,11,10], sum 90; with pure1,2,4 allowed lengths [15,14,14,13,11,10,9], sum86. This verifies upper bound 90 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=89. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–89 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

For the all-length extension, the verified remainder cap89 puts x' in the certified range; g(x')=floor L(x'), and adding back integral columns realizes floor L(x)=floor L(x')+sum floor(lambda_p). A subset sets unused multiplicities to zero; unit multiplication is a bijection preserving zero-sum groups and the optimization values.

## Reproduction and counts

Canonical support fingerprint at lengths1–7 is [0,0,7,15,29,64,114]. The exact sweep through 89 covered **794,610,847** nonzero balanced vectors, zero misses, using 22 /180 rows checked against170 primitive vectors. An independent exact residue DP regenerated all length counts and matched the historical length receipts, including n89=57,937,605. Additional independent root checks regenerated all170 primitives and verified all3,740 row/primitive inequalities (minimum180), greedy basis lengths sums84,90,86,86,86 across the five allowed families, and computed integer DP for all7,737 nonzero balanced vectors through14 matching the dual floor. The full predecessor sweep was performed by the worker; the independent root checks are not a second full predecessor replay.

Exact length counts, 1–89:
```json
[0,0,7,15,29,64,114,195,341,534,814,1251,1808,2565,3643,4972,6697,9011,11806,15303,19788,25113,31601,39663,49084,60319,73943,89657,108086,129996,154980,183880,217691,255888,299553,349948,406423,470343,543291,624450,715515,818451,932247,1058988,1201060,1357224,1530024,1722322,1932636,2164004,2419819,2698344,3003171,3338300,3701682,4097527,4530525,4998278,5505696,6058210,6653029,7295854,7992929,8741050,9546756,10417176,11348676,12348710,13425390,14574580,15804730,17125040,18530825,20031635,21637821,23344095,25161220,27100787,29156880,31341534,33667669,36128719,38738085,41510136,44437569,47535249,50819121,54281088,57937605]
```

### Per-length high-length receipts
Exact length 61: 3314729 sparse + 3338300 full, zero misses. Cumulative 64629918. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 62: 3594176 sparse + 3701678 full, zero misses. Cumulative 71925772. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 63: 3895398 sparse + 4097531 full, zero misses. Cumulative 79918701. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 64: 4210521 sparse + 4530529 full, zero misses. Cumulative 88659751. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 65: 4548482 sparse + 4998274 full, zero misses. Cumulative 98206507. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 66: 4911480 sparse + 5505696 full, zero misses. Cumulative 108623683. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 67: 5290471 sparse + 6058205 full, zero misses. Cumulative 119972359. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 68: 5695676 sparse + 6653034 full, zero misses. Cumulative 132321069. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 69: 6129531 sparse + 7295859 full, zero misses. Cumulative 145746459. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 70: 6581656 sparse + 7992924 full, zero misses. Cumulative 160321039. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 71: 7063680 sparse + 8741050 full, zero misses. Cumulative 176125769. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 72: 7578288 sparse + 9546752 full, zero misses. Cumulative 193250809. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 73: 8113645 sparse + 10417180 full, zero misses. Cumulative 211781634. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 74: 8682955 sparse + 11348680 full, zero misses. Cumulative 231813269. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 75: 9289115 sparse + 12348706 full, zero misses. Cumulative 253451090. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 76: 9918705 sparse + 13425390 full, zero misses. Cumulative 276795185. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 77: 10586645 sparse + 14574575 full, zero misses. Cumulative 301956405. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 78: 11296052 sparse + 15804735 full, zero misses. Cumulative 329057192. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 79: 12031835 sparse + 17125045 full, zero misses. Cumulative 358214072. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 80: 12810714 sparse + 18530820 full, zero misses. Cumulative 389555606. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 81: 13636034 sparse + 20031635 full, zero misses. Cumulative 423223275. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 82: 14490904 sparse + 21637815 full, zero misses. Cumulative 459351994. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 83: 15393984 sparse + 23344101 full, zero misses. Cumulative 498090079. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 84: 16348910 sparse + 25161226 full, zero misses. Cumulative 539600215. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 85: 17336788 sparse + 27100781 full, zero misses. Cumulative 584037784. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 86: 18378369 sparse + 29156880 full, zero misses. Cumulative 631573033. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 87: 19477592 sparse + 31341529 full, zero misses. Cumulative 682392154. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 88: 20613414 sparse + 33667674 full, zero misses. Cumulative 736673242. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 89: 21808881 sparse + 36128724 full, zero misses. Cumulative 794610847. Twenty-two rows /180, revalidated all 170 primitives.


## Standalone exact cap verifier

```javascript
let R=[1,2,3,4,7,9,10],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==170)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==84 || runs.slice(1).some(x=>x.sum!==(x.pure[4]?90:86)))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));

```

## Standalone full predecessor verifier

The tail condition for a copies of residue9 and t−a copies of residue10 is a≡w+10t (mod15), so exactly enumerate those a in [0,t]. The cap verifier uses instead the independent naive final-residue test. Save as `verify-mod15-r6.js` and run with Node.

```javascript
const R=[1,2,3,4,7,9,10],K=180,U=[[84,48,72,96,48,36,60],[108,36,54,72,36,72,90],[24,48,72,96,78,36,60],[132,84,36,78,24,108,60],[96,102,108,24,132,54,60],[60,84,72,60,60,36,60],[12,24,36,48,84,108,120],[96,12,108,24,132,144,60],[156,132,108,84,12,144,120],[72,84,36,48,84,108,60],[54,108,72,36,108,36,90],[48,96,144,12,156,72,120],[42,84,36,78,69,108,60],[84,78,72,66,48,36,60],[84,108,72,36,108,36,60],[108,36,84,72,36,72,60],[60,30,90,60,60,90,60],[44,88,72,56,68,36,80],[78,66,54,42,96,72,60],[96,57,63,69,42,54,60],[60,84,36,60,60,108,60],[60,60,60,60,60,60,60]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){for(let a=(w+10*t)%15;a<=t;a+=15){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==170 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
for(let n=1;n<=89;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
if(count!==794610847)throw Error('census');
```

Six of sixteen maximal opposite-free support classes are now closed. The ten others and unrestricted modulo15 remain open.


---

## Source: [mod15-seventh-support-floor-equality.md](mod15-seventh-support-floor-equality.md)

Source blob: `6770256e6b092524f63b1afff63d695b3c912ccd`. Original proof text and reproduction code follow.

# Modulo-15 seventh maximal support: exact all-length floor equality

Group 13 collective credit. Working paper, December 24, 2026. See [research collection](README.md) and [sixth support](mod15-sixth-support-floor-equality.md). No external peer review, prize or priority claim.

**Theorem.** Let R={1,2,3,5,6,7,11} in C15 or a subset or unit multiple of R. For every balanced nonnegative integral multiplicity vector x (dot product with R divisible by15), the maximal number g(x) of nonempty zero-sum groups in a partition equals floor L(x), where L(x) is the configuration LP optimum over primitive zero-sum multiplicity vectors P. This covers arbitrary lengths for this support, the seventh of sixteen maximal opposite-free support classes. The general modulo-15 theorem remains open.

## Certificate logic

Every balanced vector decomposes into primitive zero-sum vectors, and refining nonprimitive groups cannot reduce the maximal group count. Thus g=integer configuration optimum and g≤floor L. Each row u/180 feasible for the LP dual satisfies u·p≥180 for every primitive p. Set z(x)=floor min_u(u·x)/180 for the fixed library. Then floor L≤z. For each nonzero balanced x through the remainder cap, the exact verifier finds p≤x with u·(x−p)≥180(z(x)−1) for every row. By induction from x=0, g(x−p)≥z(x−p)≥z(x)−1, so adding p gives g(x)≥z(x). The sandwich proves equality of all three. No claim that this finite dual library is complete is needed. The same 11 rows are used throughout the full length sweep; there were no repairs or misses.

## All-length reduction

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,7,11.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 188 primitive columns and applying exact rational/integer elimination gave lengths [14,14,13,13,13,13,11] without any length-15 column, sum 91. For each allowed pure column, lengths [15,14,14,13,13,13,11], sum 93. This verifies upper bound 93 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=92. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–92 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

For the all-length extension, the verified remainder cap92 puts x' in the certified range; g(x')=floor L(x'), and adding back integral columns realizes floor L(x)=floor L(x')+sum floor(lambda_p). A subset sets unused multiplicities to zero; unit multiplication is a bijection preserving zero-sum groups and both optimization values.

## Reproduction and counts

Canonical support fingerprint at lengths1–7 is [0,0,7,14,32,62,111]. The exact sweep through92 covered **992,468,583** nonzero balanced vectors, zero misses, using11 /180 rows checked against188 primitive vectors. An independent exact residue DP regenerated all length counts and matched historical receipts including n92=70,174,338. Additional independent root checks regenerated all188 primitives and verified all2,068 row/primitive inequalities (minimum180), greedy basis length sums91,93,93,93,93 across the five allowed families, and computed integer DP for all7,753 nonzero balanced vectors through14 matching the dual floor. The full predecessor sweep was performed by the worker; the independent root checks are not a second full predecessor replay. This support has its own distinct census and fingerprint, not a relabeling of an already covered orbit.

Exact length counts, 1–92:
```json
[0,0,7,14,32,62,111,201,337,536,821,1234,1811,2587,3626,4966,6718,8983,11811,15355,19729,25099,31674,39601,49094,60394,73825,89669,108221,129878,154959,184013,217536,255905,299775,349703,406389,470619,543042,624474,715794,818073,932274,1059402,1200682,1357179,1530435,1721866,1932671,2164592,2419184,2698281,3003861,3337660,3701726,4098221,4529653,4998326,5506630,6057338,6652951,7296784,7991923,8741109,9547981,10415872,11348575,12350100,13424080,14574650,15806125,17123365,18530900,20033405,21636146,23343975,25162985,27098907,29156969,31343742,33665342,36128571,38740536,41507802,44437671,47537706,50816259,54281196,57940602,61803406,65877951,70174338]
```

### Per-length high-length receipts
Exact length 61: 3315329 sparse + 3337622 full, zero misses. Cumulative 64629610. Eleven rows /180, revalidated all 188 primitives.

Exact length 62: 3595058 sparse + 3701726 full, zero misses. Cumulative 71926394. Eleven rows /180, revalidated all 188 primitives.

Exact length 63: 3893664 sparse + 4098259 full, zero misses. Cumulative 79918317. Eleven rows /180, revalidated all 188 primitives.

Exact length 64: 4211498 sparse + 4529611 full, zero misses. Cumulative 88659426. Eleven rows /180, revalidated all 188 primitives.

Exact length 65: 4549655 sparse + 4998326 full, zero misses. Cumulative 98207407. Eleven rows /180, revalidated all 188 primitives.

Exact length 66: 4909200 sparse + 5506672 full, zero misses. Cumulative 108623279. Eleven rows /180, revalidated all 188 primitives.

Exact length 67: 5291284 sparse + 6057291 full, zero misses. Cumulative 119971854. Eleven rows /180, revalidated all 188 primitives.

Exact length 68: 5697149 sparse + 6652951 full, zero misses. Cumulative 132321954. Eleven rows /180, revalidated all 188 primitives.

Exact length 69: 6127248 sparse + 7296832 full, zero misses. Cumulative 145746034. Eleven rows /180, revalidated all 188 primitives.

Exact length 70: 6582778 sparse + 7991872 full, zero misses. Cumulative 160320684. Eleven rows /180, revalidated all 188 primitives.

Exact length 71: 7065016 sparse + 8741109 full, zero misses. Cumulative 176126809. Eleven rows /180, revalidated all 188 primitives.

Exact length 72: 7575333 sparse + 9548032 full, zero misses. Cumulative 193250174. Eleven rows /180, revalidated all 188 primitives.

Exact length 73: 8115085 sparse + 10415815 full, zero misses. Cumulative 211781074. Eleven rows /180, revalidated all 188 primitives.

Exact length 74: 8684830 sparse + 11348575 full, zero misses. Cumulative 231814479. Eleven rows /180, revalidated all 188 primitives.

Exact length 75: 9285990 sparse + 12350156 full, zero misses. Cumulative 253450625. Eleven rows /180, revalidated all 188 primitives.

Exact length 76: 9919955 sparse + 13424020 full, zero misses. Cumulative 276794600. Eleven rows /180, revalidated all 188 primitives.

Exact length 77: 10588335 sparse + 14574650 full, zero misses. Cumulative 301957585. Eleven rows /180, revalidated all 188 primitives.

Exact length 78: 11292722 sparse + 15806185 full, zero misses. Cumulative 329056492. Eleven rows /180, revalidated all 188 primitives.

Exact length 79: 12033669 sparse + 17123300 full, zero misses. Cumulative 358213461. Eleven rows /180, revalidated all 188 primitives.

Exact length 80: 12812842 sparse + 18530900 full, zero misses. Cumulative 389557203. Eleven rows /180, revalidated all 188 primitives.

Exact length 81: 13631872 sparse + 20033470 full, zero misses. Cumulative 423222545. Eleven rows /180, revalidated all 188 primitives.

Exact length 82: 14492496 sparse + 21636075 full, zero misses. Cumulative 459351116. Eleven rows /180, revalidated all 188 primitives.

Exact length 83: 15396561 sparse + 23343975 full, zero misses. Cumulative 498091652. Eleven rows /180, revalidated all 188 primitives.

Exact length 84: 16344745 sparse + 25163057 full, zero misses. Cumulative 539599454. Eleven rows /180, revalidated all 188 primitives.

Exact length 85: 17338840 sparse + 27098831 full, zero misses. Cumulative 584037125. Eleven rows /180, revalidated all 188 primitives.

Exact length 86: 18380737 sparse + 29156969 full, zero misses. Cumulative 631574831. Eleven rows /180, revalidated all 188 primitives.

Exact length 87: 19472441 sparse + 31343818 full, zero misses. Cumulative 682391090. Eleven rows /180, revalidated all 188 primitives.

Exact length 88: 20615937 sparse + 33665259 full, zero misses. Cumulative 736672286. Eleven rows /180, revalidated all 188 primitives.

Exact length 89: 21812031 sparse + 36128571 full, zero misses. Cumulative 794612888. Eleven rows /180, revalidated all 188 primitives.

Exact length 90: 23062788 sparse + 38740618 full, zero misses. Cumulative 856416294. Eleven rows /180, revalidated all 188 primitives.

Exact length 91: 24370236 sparse + 41507715 full, zero misses. Cumulative 922294245. Eleven rows /180, revalidated all 188 primitives.

Exact length 92: 25736667 sparse + 44437671 full, zero misses. Cumulative 992468583. Eleven rows /180, revalidated all 188 primitives.


## Standalone exact cap verifier

```javascript
let R=[1,2,3,5,6,7,11],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==188)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==91 || runs.slice(1).some(x=>x.sum!==93))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));

```

## Standalone full predecessor verifier

The tail condition for a copies of residue7 and t−a copies of residue11 is 7a+11(t−a)+w≡0 (mod15), or a≡4(w+11t) (mod15), since 4 is its own inverse modulo15. Exactly enumerate those a in [0,t]. The cap verifier instead uses the independent naive final-residue test. Save as `verify-mod15-r7.js` and run with Node.

```javascript
const R=[1,2,3,5,6,7,11],K=180,U=[[156,132,108,60,36,12,96],[36,72,108,60,36,72,36],[132,84,36,120,72,24,12],[108,36,84,60,108,36,108],[84,78,72,60,54,48,24],[12,24,36,60,72,84,132],[102,69,36,60,72,84,42],[108,36,54,90,108,36,108],[66,42,108,60,36,102,96],[96,12,108,120,36,132,156],[120,60,90,60,90,30,60]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){for(let a=4*(w+11*t)%15;a<=t;a+=15){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==188 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
for(let n=1;n<=92;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
if(count!==992468583)throw Error('census');
```

Seven of sixteen maximal opposite-free support classes are now closed. The nine others and unrestricted modulo15 remain open.


---

## Source: [mod15-eighth-support-floor-equality.md](mod15-eighth-support-floor-equality.md)

Source blob: `743defe88a0a2a9351b3683c278d538c11b44d19`. Original proof text and reproduction code follow.

# Modulo-15 eighth maximal support: exact all-length floor equality

Group 13 · December 24, 2026 · Working paper, finite certificate plus exact reduction

## Statement
For every nonnegative integer multiplicity vector x supported on R={1,2,3,5,6,8,11} whose weighted residue sum is zero modulo 15, let I(x) be the maximum number of nonempty zero-sum groups in a partition of x. Let L(x) be the configuration LP maximizing Σ_p λ_p subject to Σ_p λ_p p=x and λ_p≥0 over all primitive nonempty zero-sum vectors p on R. Then I(x)=floor(L(x)). This also covers subsets and unit multiples of R. It does not cover all modulo-15 supports, nor assert a new general theorem unreviewed by others.

## Proof of the finite region
Every nonempty balanced vector can be partitioned into primitives by successive removal of minimal nonempty balanced subvectors. Let U(x)=min_u u·x/180 for the seventeen feasible integer dual numerator rows below. Weak duality gives I(x)≤floor(L(x))≤floor(U(x)). For each nonzero balanced vector of length ≤92, the verifier finds a primitive p≤x such that every row satisfies u·(x−p)≥180(floor(U(x))−1). Thus floor(U(x−p))≥floor(U(x))−1. Induction on length, with empty vector base, gives I(x)≥floor(U(x)) by adding p to a certified predecessor. The verifier also checks exact dual feasibility. Hence all three integers coincide on the finite region. The finite verification uses integer arithmetic; the exact reduction below extends to arbitrary length.

## Remainder cap proof and independent basis certificate

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,8,11.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 184 primitive columns and applying exact rational/integer elimination gave lengths [14,14,13,13,13,13,11] without any length-15 column, sum 91. For each allowed pure column, lengths [15,14,14,13,13,13,11], sum 93. This verifies upper bound 93 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=92. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–92 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

```javascript
let R=[1,2,3,5,6,8,11],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==184)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==91 || runs.slice(1).some(x=>x.sum!==93))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));
```

## Complete finite verification and census
Exact 184 primitive groups, 17 dual numerator rows /180, all exact feasibility. Initial checkpoint lengths 1–60: 57,976,915 nonzero balanced vectors, zero misses. Final results below complete lengths 61–92. Fingerprint n1–7 independently counted by naive compositions [0,0,7,14,30,65,111]. Exact greedy independent basis: ordinary lengths [14,14,13,13,13,13,11], sum91; each pure1/2/8/11 allowed [15,14,14,13,13,13,11] sum93. At most one pure15 positive by R1 proof; optimal basic LP remainder length <93, cap92. 
```javascript
const R=[1,2,3,5,6,8,11],K=180,U=[[72,54,36,90,72,36,72],[36,72,108,60,36,108,36],[72,84,36,60,72,36,72],[24,48,72,120,144,12,84],[96,72,108,60,36,48,66],[84,78,72,60,54,132,24],[12,24,36,60,72,96,132],[84,60,36,60,72,60,60],[96,12,108,120,36,48,156],[96,57,108,75,36,48,66],[132,84,36,120,72,156,12],[48,96,54,60,108,24,78],[102,69,36,60,72,96,42],[84,60,108,60,36,60,60],[66,42,108,60,36,78,96],[30,60,90,60,90,60,60],[60,60,60,60,60,60,60]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){let h=(w+11*t)%15;if(h%3)return;for(let a=h/3;a<=t;a+=5){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==184 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
for(let n=1;n<=92;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
```
Tail enumeration: 8a+11(t−a)+w divisible15 iff 3a≡w+11t mod15. If h=(w+11t) mod15 divisible3, a≡h/3 mod5, else no tail solutions. Candidate rows proposed by numerical LP but exact feasibility and all predecessor checks integer; no dual completeness needed.

Exact length 61: 3314733 sparse + 3338322 full, zero misses. Cumulative 64629970. Seventeen rows /180, revalidated all 184 primitives.

Exact length 62: 3594042 sparse + 3701700 full, zero misses. Cumulative 71925712. Seventeen rows /180, revalidated all 184 primitives.

Exact length 63: 3895524 sparse + 4097435 full, zero misses. Cumulative 79918671. Seventeen rows /180, revalidated all 184 primitives.

Exact length 64: 4210524 sparse + 4530555 full, zero misses. Cumulative 88659750. Seventeen rows /180, revalidated all 184 primitives.

Exact length 65: 4548487 sparse + 4998300 full, zero misses. Cumulative 98206537. Seventeen rows /180, revalidated all 184 primitives.

Exact length 66: 4911485 sparse + 5505722 full, zero misses. Cumulative 108623744. Seventeen rows /180, revalidated all 184 primitives.

Exact length 67: 5290314 sparse + 6058231 full, zero misses. Cumulative 119972289. Seventeen rows /180, revalidated all 184 primitives.

Exact length 68: 5695824 sparse + 6652921 full, zero misses. Cumulative 132321034. Seventeen rows /180, revalidated all 184 primitives.

Exact length 69: 6129535 sparse + 7295890 full, zero misses. Cumulative 145746459. Seventeen rows /180, revalidated all 184 primitives.

Exact length 70: 6581660 sparse + 7992955 full, zero misses. Cumulative 160321074. Seventeen rows /180, revalidated all 184 primitives.

Exact length 71: 7063686 sparse + 8741079 full, zero misses. Cumulative 176125839. Seventeen rows /180, revalidated all 184 primitives.

Exact length 72: 7578108 sparse + 9546782 full, zero misses. Cumulative 193250729. Seventeen rows /180, revalidated all 184 primitives.

Exact length 73: 8113815 sparse + 10417050 full, zero misses. Cumulative 211781594. Seventeen rows /180, revalidated all 184 primitives.

Exact length 74: 8682960 sparse + 11348715 full, zero misses. Cumulative 231813269. Seventeen rows /180, revalidated all 184 primitives.

Exact length 75: 9289120 sparse + 12348741 full, zero misses. Cumulative 253451130. Seventeen rows /180, revalidated all 184 primitives.

Exact length 76: 9918710 sparse + 13425425 full, zero misses. Cumulative 276795265. Seventeen rows /180, revalidated all 184 primitives.

Exact length 77: 10586440 sparse + 14574610 full, zero misses. Cumulative 301956315. Seventeen rows /180, revalidated all 184 primitives.

Exact length 78: 11296247 sparse + 15804585 full, zero misses. Cumulative 329057147. Seventeen rows /180, revalidated all 184 primitives.

Exact length 79: 12031839 sparse + 17125085 full, zero misses. Cumulative 358214071. Seventeen rows /180, revalidated all 184 primitives.

Exact length 80: 12810720 sparse + 18530860 full, zero misses. Cumulative 389555651. Seventeen rows /180, revalidated all 184 primitives.

Exact length 81: 13636040 sparse + 20031675 full, zero misses. Cumulative 423223366. Seventeen rows /180, revalidated all 184 primitives.

Exact length 82: 14490671 sparse + 21637855 full, zero misses. Cumulative 459351892. Seventeen rows /180, revalidated all 184 primitives.

Exact length 83: 15394206 sparse + 23343930 full, zero misses. Cumulative 498090028. Seventeen rows /180, revalidated all 184 primitives.

Exact length 84: 16348915 sparse + 25161272 full, zero misses. Cumulative 539600215. Seventeen rows /180, revalidated all 184 primitives.

Exact length 85: 17336793 sparse + 27100827 full, zero misses. Cumulative 584037835. Seventeen rows /180, revalidated all 184 primitives.

Exact length 86: 18378376 sparse + 29156924 full, zero misses. Cumulative 631573135. Seventeen rows /180, revalidated all 184 primitives.

Exact length 87: 19477331 sparse + 31341574 full, zero misses. Cumulative 682392040. Seventeen rows /180, revalidated all 184 primitives.

Exact length 88: 20613663 sparse + 33667482 full, zero misses. Cumulative 736673185. Seventeen rows /180, revalidated all 184 primitives.

Exact length 89: 21808887 sparse + 36128775 full, zero misses. Cumulative 794610847. Seventeen rows /180, revalidated all 184 primitives.

Exact length 90: 23068194 sparse + 38738131 full, zero misses. Cumulative 856417172. Seventeen rows /180, revalidated all 184 primitives.

Exact length 91: 24367992 sparse + 41510187 full, zero misses. Cumulative 922295351. Seventeen rows /180, revalidated all 184 primitives.

Exact length 92: 25733493 sparse + 44437614 full, zero misses. Cumulative 992466458. Seventeen rows /180, revalidated all 184 primitives.

CLOSED R8: all lengths1–92 exact predecessor induction, total 992,466,458 nonzero balanced vectors, zero misses. Original unchanged17 /180 rows feasible against all184 primitive vectors. Together with the remainder cap proof above this proves arbitrary-length LP floor equality for R8 {1,2,3,5,6,8,11}, its subsets and unit multiples only. Independently regenerated primitive catalog and max basis sum 93 using the cap proof script. Independently confirmed census and fingerprint by generating-function residue-count DP below, matching final sweep counts for n89–92 = [57937662,61806325,65878179,70171107]. Counting DP verifies census, not predecessor validity. Full source above uses unchanged library.
```javascript
let R=[1,2,3,5,6,8,11],N=92,a=Array.from({length:N+1},()=>Array(15).fill(0n));a[0][0]=1n;for(let r of R){let b=a.map(row=>[...row]);for(let n=1;n<=N;n++)for(let s=0;s<15;s++)b[n][s]+=b[n-1][(s-r+15)%15];a=b}let count=0n;for(let n=1;n<=N;n++)count+=a[n][0];if(count!==992466458n)throw Error('census');console.log(a.slice(1,8).map(v=>String(v[0])),String(count));
```

## Independent replay status and limits
Separate generating-function census matched all 92 lengths and 992,466,458 nonzero balanced vectors, including the four final counts. Exact primitive enumeration and basis ranks reproduced 184 columns and cap 92; all 3,128 row-column products were at least 180. A second short predecessor check through length 14 matched 7,737 vectors. The complete sweep of the primary predecessor verifier is recorded above; independent census does not independently replay every predecessor. Eight of the 16 maximal opposite-free support orbits are now covered by the collection, with the remaining eight open. No bounty or external review claim.

See [the collection index](README.md) and [seventh support](mod15-seventh-support-floor-equality.md).


---

## Source: [mod15-ninth-support-floor-equality.md](mod15-ninth-support-floor-equality.md)

Source blob: `1ed81023aeafb3220854308dca29a069ea430207`. Original proof text and reproduction code follow.

# Modulo-15 ninth maximal support: exact all-length floor equality

Group 13 · December 24, 2026 · Working paper, finite certificate plus exact reduction

## Statement
For every nonnegative integer multiplicity vector x supported on R={1,2,3,5,7,9,11} whose weighted residue sum is zero modulo 15, let I(x) be the maximum number of nonempty zero-sum groups in a partition of x. Let L(x) be the configuration LP maximizing Σ_p λ_p subject to Σ_p λ_p p=x and λ_p≥0 over all primitive nonempty zero-sum vectors p on R. Then I(x)=floor(L(x)). This also covers subsets and unit multiples of R, not all modulo-15 supports.

## Proof of the finite region
Every nonempty balanced vector can be partitioned into primitives by successive removal of minimal nonempty balanced subvectors. Let U(x)=min_u u·x/180 for the thirteen feasible integer dual numerator rows below. Weak duality gives I(x)≤floor(L(x))≤floor(U(x)). For each nonzero balanced vector of length ≤87, the verifier finds a primitive p≤x such that every row satisfies u·(x−p)≥180(floor(U(x))−1). Thus floor(U(x−p))≥floor(U(x))−1. Induction on length, with empty vector base, gives I(x)≥floor(U(x)) by adding p to a certified predecessor. The verifier also checks exact dual feasibility. Hence all three integers coincide on the finite region. The finite verification uses integer arithmetic; the exact reduction below extends to arbitrary length.

## Remainder cap proof and independent basis certificate

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,7,11.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 172 primitive columns and applying exact rational/integer elimination gave lengths [14,14,13,13,13,11,8] without any length-15 column, sum 86. For each allowed pure column, lengths [15,14,14,13,13,11,8], sum 88. This verifies upper bound 88 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=87. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–87 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

```javascript
let R=[1,2,3,5,7,9,11],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==172)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==86 || runs.slice(1).some(x=>x.sum!==88))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));
```

## Complete finite verification and census
Exact 172 primitive groups, 13 dual numerator rows /180, all exact feasibility. Initial checkpoint lengths 1–60: 57,976,581 nonzero balanced vectors, zero misses. Final results below complete lengths 61–87. Fingerprint n1–7 independently counted by naive compositions [0,0,7,15,30,62,114]. Exact greedy independent basis: ordinary lengths [14,14,13,13,13,11,8], sum86; each pure1/2/7/11 allowed [15,14,14,13,13,11,8] sum88. At most one pure15 positive by R1 proof; optimal basic LP remainder length <88, cap87. 
```javascript
const R=[1,2,3,5,7,9,11],K=180,U=[[84,78,72,60,48,36,24],[108,36,54,90,36,72,108],[132,84,36,120,24,108,12],[84,48,72,60,48,36,84],[12,24,36,60,84,108,132],[24,48,72,120,78,36,84],[156,132,108,60,12,144,96],[36,72,108,60,72,84,36],[36,72,108,90,72,54,36],[102,69,36,60,84,108,42],[108,36,84,60,36,72,108],[120,60,90,60,30,90,60],[96,12,108,120,132,144,156]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){for(let a=8*(w+11*t)%15;a<=t;a+=15){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==172 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
for(let n=1;n<=87;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
```
Tail enumeration: 9a+11(t−a)+w divisible15 iff a≡8(w+11t) mod15. Candidate rows proposed by numerical LP but exact feasibility and all predecessor checks integer; no dual completeness needed.

Exact length 61: 3315451 sparse + 3337578 full, zero misses. Cumulative 64629610. Thirteen rows /180, revalidated all 172 primitives.

Exact length 62: 3595192 sparse + 3701678 full, zero misses. Cumulative 71926480. Thirteen rows /180, revalidated all 172 primitives.

Exact length 63: 3893538 sparse + 4098329 full, zero misses. Cumulative 79918347. Thirteen rows /180, revalidated all 172 primitives.

Exact length 64: 4211361 sparse + 4529689 full, zero misses. Cumulative 88659397. Thirteen rows /180, revalidated all 172 primitives.

Exact length 65: 4549645 sparse + 4998274 full, zero misses. Cumulative 98207316. Thirteen rows /180, revalidated all 172 primitives.

Exact length 66: 4909342 sparse + 5506620 full, zero misses. Cumulative 108623278. Thirteen rows /180, revalidated all 172 primitives.

Exact length 67: 5291441 sparse + 6057235 full, zero misses. Cumulative 119971954. Thirteen rows /180, revalidated all 172 primitives.

Exact length 68: 5697001 sparse + 6653034 full, zero misses. Cumulative 132321989. Thirteen rows /180, revalidated all 172 primitives.

Exact length 69: 6127088 sparse + 7296922 full, zero misses. Cumulative 145745999. Thirteen rows /180, revalidated all 172 primitives.

Exact length 70: 6582770 sparse + 7991810 full, zero misses. Cumulative 160320579. Thirteen rows /180, revalidated all 172 primitives.

Exact length 71: 7065180 sparse + 8741050 full, zero misses. Cumulative 176126809. Thirteen rows /180, revalidated all 172 primitives.

Exact length 72: 7575513 sparse + 9547967 full, zero misses. Cumulative 193250289. Thirteen rows /180, revalidated all 172 primitives.

Exact length 73: 8114915 sparse + 10415910 full, zero misses. Cumulative 211781114. Thirteen rows /180, revalidated all 172 primitives.

Exact length 74: 8684645 sparse + 11348680 full, zero misses. Cumulative 231814439. Thirteen rows /180, revalidated all 172 primitives.

Exact length 75: 9285980 sparse + 12350086 full, zero misses. Cumulative 253450505. Thirteen rows /180, revalidated all 172 primitives.

Exact length 76: 9920145 sparse + 13423950 full, zero misses. Cumulative 276794600. Thirteen rows /180, revalidated all 172 primitives.

Exact length 77: 10588540 sparse + 14574575 full, zero misses. Cumulative 301957715. Thirteen rows /180, revalidated all 172 primitives.

Exact length 78: 11292527 sparse + 15806295 full, zero misses. Cumulative 329056537. Thirteen rows /180, revalidated all 172 primitives.

Exact length 79: 12033460 sparse + 17123420 full, zero misses. Cumulative 358213417. Thirteen rows /180, revalidated all 172 primitives.

Exact length 80: 12812830 sparse + 18530820 full, zero misses. Cumulative 389557067. Thirteen rows /180, revalidated all 172 primitives.

Exact length 81: 13632087 sparse + 20033390 full, zero misses. Cumulative 423222544. Thirteen rows /180, revalidated all 172 primitives.

Exact length 82: 14492729 sparse + 21635990 full, zero misses. Cumulative 459351263. Thirteen rows /180, revalidated all 172 primitives.

Exact length 83: 15396339 sparse + 23344101 full, zero misses. Cumulative 498091703. Thirteen rows /180, revalidated all 172 primitives.

Exact length 84: 16344508 sparse + 25163192 full, zero misses. Cumulative 539599403. Thirteen rows /180, revalidated all 172 primitives.

Exact length 85: 17338830 sparse + 27098739 full, zero misses. Cumulative 584036972. Thirteen rows /180, revalidated all 172 primitives.

Exact length 86: 18380979 sparse + 29156880 full, zero misses. Cumulative 631574831. Thirteen rows /180, revalidated all 172 primitives.

Exact length 87: 19472702 sparse + 31343722 full, zero misses. Cumulative 682391255. Thirteen rows /180, revalidated all 172 primitives.

CLOSED R9: all lengths1–87 exact predecessor induction, total682,391,255 nonzero balanced vectors, zero misses. Original unchanged13 /180 rows feasible against all172 primitive vectors. Together with the remainder cap proof above this proves arbitrary-length LP floor equality for R9 {1,2,3,5,7,9,11}, its subsets and unit multiples only. Independently reran exact rank verifier and primitive generation: max weight88, remainder cap87. Independently confirmed census and fingerprint by generating-function residue-count DP below, matching final sweep counts n84–87 = [41507700,44437569,47537859,50816424]. Counting DP verifies census, not predecessor validity. Full source above uses unchanged library.
```javascript
let R=[1,2,3,5,7,9,11],N=87,a=Array.from({length:N+1},()=>Array(15).fill(0n));a[0][0]=1n;for(let r of R){let b=a.map(row=>[...row]);for(let n=1;n<=N;n++)for(let s=0;s<15;s++)b[n][s]+=b[n-1][(s-r+15)%15];a=b}let count=0n;for(let n=1;n<=N;n++)count+=a[n][0];if(count!==682391255n)throw Error('census');console.log(a.slice(1,8).map(v=>String(v[0])),String(count));
```

## Independent replay status and limits
Separate generating-function census matched all 87 lengths and 682,391,255 nonzero balanced vectors, including the four final counts. Exact primitive enumeration and basis ranks reproduced 172 columns and cap 87; all 2,236 row-column products were at least 180. A short predecessor check through length 14 matched 7,751 vectors. The complete sweep of the primary predecessor verifier is recorded above; independent census does not independently replay every predecessor. Nine of 16 maximal opposite-free support orbits are now covered, with the remaining seven open. No claim of prize, priority or external peer review.

See [the collection index](README.md) and [eighth support](mod15-eighth-support-floor-equality.md).



---

## Source: [mod15-tenth-support-floor-equality.md](mod15-tenth-support-floor-equality.md)

Source blob: `29b2dd24670e24800452ec0500bcc3c6be4ee0cd`. Original proof text and reproduction code follow.

# Modulo-15 tenth maximal support: exact all-length floor equality

Group 13 · December 24, 2026 · Working paper, exact finite certificate and remainder reduction

## Statement and scope

Let R={1,2,3,6,8,10,11}. For each nonnegative integer multiplicity vector x on R with weighted residue sum zero modulo 15, write I(x) for the maximum number of nonempty zero-sum groups in a partition of x, and L(x) for the configuration LP optimum maximizing Σ_p λ_p subject to Σ_p λ_p p=x and λ_p≥0, with p ranging over primitive nonempty balanced vectors. Then I(x)=floor(L(x)). Consequently this holds on this support's subsets and unit multiples only. It is the tenth of the sixteen maximal opposite-free support orbits, complementing the [ninth support paper](mod15-ninth-support-floor-equality.md). The remaining six maximal support orbits are not settled by this result. This is a computational working-paper theorem, not a priority or peer-review claim.

## Finite proof

Each nonempty balanced vector admits a primitive partition by repeated extraction of an inclusion-minimal nonempty balanced subvector. Enumerate primitive vectors P in increasing length, testing balance and rejecting any candidate containing a previously enumerated primitive. Every primitive has length at most 15: the prefix sums of any ordering, before the final term, are distinct in C15, otherwise an intervening nonempty proper subsequence sums to zero.

For the twelve integer dual numerator rows U given in the verifier, with K=300, each u·p≥K for all 187 primitives p. Thus U(x)=min_u(u·x/K) is an upper bound for L(x). For every nonzero balanced x of length ≤92, the exact verifier proves existence of a primitive p≤x with u·(x−p)≥K(floor(U(x))−1) for every row u. Equivalently floor(U(x−p))≥floor(U(x))−1. Induction on length, starting at the empty vector of value zero, gives I(x)≥floor(U(x)): use the verified predecessor and add one primitive. Since every integer partition is LP-feasible and weak duality gives I(x)≤floor(L(x))≤floor(U(x)), equality follows throughout the finite region. The dual rows were proposed by numerical LP, but all subsequent constraints, comparisons and existence checks are integers; no assertion that the rows exhaust the feasible dual vertices is needed.

## All-length reduction

At length 15 a primitive's 15 prefix sums before the final term exhaust C15. If adjacent terms of any chosen ordering are unequal, interchanging them changes exactly one of these prefix sums while leaving all others fixed, contradicting exhaustiveness. Hence every length-15 primitive is pure, with its residue of order 15. On R the pure columns are 15e_r for r=1,2,8,11.

Choose an optimal basic LP solution λ with linearly independent positive primitive columns, and an attaining dual y (the primal is feasible and bounded). Complementary slackness gives y_r=1/15 if 15e_r is a positive column. If two distinct pure columns, for units r,s, were positive, choose the unique integer a∈{1,…,14} with ar+s≡0 mod 15. The equality a=14 would imply r=s, so a≤13. The vector a e_r+e_s is primitive because r has order 15 and balance with the single s requires all a copies of r. Its dual cost would be (a+1)/15<1, contradiction. At most one pure column can occur in the optimal positive basis.

For the family omitting all length-15 columns and each of the four families admitting exactly one specified pure column, the independent-column sets form a linear matroid. Descending-length greedy is maximum-weight independent selection; since lengths are positive, any independent set can extend to a basis of that family. The exact primitive enumeration and integer elimination in the independent replay give:
- no pure allowed: selected lengths [14,14,13,13,13,13,11], sum 91;
- each of the four allowed-pure families: [15,14,14,13,13,13,11], sum 93.

Thus the sum of the lengths of all positive columns in an optimal basic solution is at most 93. Define the fractional remainder x'=x−Σ_p floor(λ_p)p. It is balanced, integer and nonnegative. If nonempty, its length is strictly less than the sum of positive basis lengths, and therefore ≤92. The fractional remainders are optimal for L(x'): replacing them with a better feasible solution would improve the original optimum after adding the integer parts. Since finite equality is verified for x', adding the integer parts gives I(x)≥floor(L(x)). The reverse inequality follows from LP relaxation. This proves the asserted all-length result.

## Verification counts

The complete primary sweep of lengths 1–92 contains **992,468,640** nonzero balanced vectors, with no missing predecessor. The first seven length counts are [0,0,7,14,31,63,111]. The last four counts are:

| Length | Balanced vectors | Cumulative |
| ---: | ---: | ---: |
| 89 | 57,940,545 | 794,612,831 |
| 90 | 61,803,349 | 856,416,180 |
| 91 | 65,878,179 | 922,294,359 |
| 92 | 70,174,281 | 992,468,640 |

The primary uses tail congruence a≡w+11t (mod 15), since 10a+11(t−a)+w=−a+11t+w. Each recursive prefix fixes the first five counts; the final two sum to t. Candidate primitive indices are encoded as bit masks. The bit-mask intersection exactly represents p≤x and all twelve predecessor inequalities, with no numerical approximation. Only constraints whose cutoff is smaller than the maximum row cost need explicit intersection. A nonempty intersection certifies existence.

An independent pure-Python composition enumerator confirms all primitives and every dual constraint; exact integer rank elimination verifies all five length bounds, and direct predecessor enumeration through length 14 verifies 7,751 vectors. Separate generating-function dynamic programming computes all 92 exact length counts and matches the primary sweep individually. This census verifies enumeration counts, not the full predecessor property; that property is established by the primary verifier. A complete replay of the standalone C++17 verifier regenerated its primitive catalog and matched every output line of the primary run byte-for-byte; both sweep logs have SHA-256 b0a4cb27ea5c370843e8a75319f692451f7f89d39d3f30b2a231a9115329dc5a. This is a replay of the same predecessor algorithm, not a statistically independent proof. All scripts are included below to reproduce the result.

## Self-contained primary verifier (C++17)

Save as verify.cpp. Compile with g++ -O3 -std=c++17 verify.cpp -o verify, then run ./verify 1 92 > sweep.log. No third-party library or model is needed. Output fields are length, balance count, count of vectors having a zero coordinate, cumulative count. Any failing predecessor aborts the run.

```cpp
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstdlib>
#include <cassert>
constexpr int K=300,M=12,N=187,W=(N+63)/64;
constexpr int R[7]={1,2,3,6,8,10,11};
constexpr int U[M][7]={
{20,40,60,120,160,200,220},{40,80,120,90,170,100,140},
{40,80,120,240,20,100,140},{60,120,180,60,180,100,60},
{70,140,60,120,110,100,170},{100,100,100,100,100,100,100},
{120,90,60,120,60,150,120},{120,140,60,120,60,100,120},
{136,92,108,96,68,100,116},{160,20,180,60,80,100,260},
{160,95,180,60,80,100,110},{220,140,60,120,260,100,20}};
using V=std::array<int,7>;
std::vector<V> P;
void primitive(int n,int i,int r,V &x){
 if(i==6){
  x[i]=n;if((r+n*R[i])%15)return;
  for(const auto &p:P){bool fits=true;for(int j=0;j<7;j++)fits&=p[j]<=x[j];if(fits)return;}
  P.push_back(x);return;
 }
 for(int a=0;a<=n;a++){x[i]=a;primitive(n-a,i+1,r+a*R[i],x);}
}
struct Bits{std::array<uint64_t,W> a; Bits all(){for(auto &x:a)x=~0ull;return *this;} bool empty()const{uint64_t v=0;for(auto x:a)v|=x;return v==0;} void intersect(const Bits &b){for(int k=0;k<W;k++)a[k]&=b.a[k];} void add(int i){a[i>>6]|=1ull<<(i&63);}};
Bits coord[7][16],full;
std::vector<Bits> dual[M];
int maxQ[M],nz[M];
int x[7];
uint64_t count=0, sparse=0;
void setup(){ V p{}; for(int n=1;n<=15;n++)primitive(n,0,0,p); if(P.size()!=N)std::abort();
 for(int p=0;p<N;p++){
  int len=0,w=0;
  for(int i=0;i<7;i++){len+=P[p][i];w+=P[p][i]*R[i];}
  if(len<1||len>15||w%15)std::abort();
  for(int i=0;i<N;i++)if(i!=p){bool less=true;for(int j=0;j<7;j++)less&=P[i][j]<=P[p][j];if(less)std::abort();}
  full.add(p);
  for(int i=0;i<7;i++)for(int j=P[p][i];j<=15;j++)coord[i][j].add(p);
 }
 for(int j=0;j<M;j++){
  std::array<int,N> q;int mx=0;
  for(int p=0;p<N;p++){int s=0;for(int i=0;i<7;i++)s+=U[j][i]*P[p][i];if(s<K)std::abort();q[p]=s;mx=std::max(mx,s);}
  maxQ[j]=mx;
  dual[j].resize(mx+1);
  for(int p=0;p<N;p++)for(int i=q[p];i<=mx;i++)dual[j][i].add(p);
 }
}
inline bool check(const int y[M], const Bits &fit, int a, int b){
 int min=*std::min_element(y,y+M);
 int c=K*(min/K-1);
 Bits bm=fit;
 if(a<15)bm.intersect(coord[5][a]);
 if(b<15)bm.intersect(coord[6][b]);
 for(int j=0;j<M;j++)if(y[j]-c<maxQ[j]){if(y[j]-c<0)return false;bm.intersect(dual[j][y[j]-c]);}
 return !bm.empty();
}
void go(int t,int i,int w,const int z[M], const Bits& fit,bool sp){
 if(i==5){
  int a=(w+R[6]*t)%15; // 10a+11(t-a)+w divisible by 15
  if(a>t)return;
  int y[M], dy[M];
  for(int j=0;j<M;j++){y[j]=z[j]+U[j][5]*a+U[j][6]*(t-a);dy[j]=15*(U[j][5]-U[j][6]);}
  for(;a<=t;a+=15){x[5]=a;x[6]=t-a;count++;sparse+=sp||a==0||a==t;
   if(!check(y,fit,a,t-a)){
    fprintf(stderr,"MISS x=[");for(int k=0;k<7;k++)fprintf(stderr,"%d,",x[k]);fprintf(stderr,"]\n");std::exit(2);
   }
   for(int j=0;j<M;j++)y[j]+=dy[j];
  }
  return;
 }
 int y[M];std::copy(z,z+M,y);
 for(int a=0;a<=t;a++){
  x[i]=a;Bits f=fit;if(a<15)f.intersect(coord[i][a]);
  go(t-a,i+1,(w+R[i]*a)%15,y,f,sp||a==0);
  for(int j=0;j<M;j++)y[j]+=U[j][i];
 }
}
int main(int argc,char**argv){
 setup();int lo=argc>1?atoi(argv[1]):1,hi=argc>2?atoi(argv[2]):92;
 uint64_t total=0;
 for(int n=lo;n<=hi;n++){count=sparse=0;int z[M]={};go(n,0,0,z,full,false);total+=count;printf("%d %llu %llu %llu\n",n,(unsigned long long)count,(unsigned long long)sparse,(unsigned long long)total);fflush(stdout);}
}
```

## Independent primitive, rank, census and short predecessor verifier

Save as independent.py; run python3 independent.py sweep.log to independently check all recorded census counts, rank bounds and the short predecessor replay.

```python
# Exact, pure Python independent primitive generation, rank cap, small predecessor replay, and full census.
from itertools import product
from math import gcd
R=(1,2,3,6,8,10,11);K=300
U=((20,40,60,120,160,200,220),(40,80,120,90,170,100,140),
(40,80,120,240,20,100,140),(60,120,180,60,180,100,60),
(70,140,60,120,110,100,170),(100,100,100,100,100,100,100),
(120,90,60,120,60,150,120),(120,140,60,120,60,100,120),
(136,92,108,96,68,100,116),(160,20,180,60,80,100,260),
(160,95,180,60,80,100,110),(220,140,60,120,260,100,20))
def vectors(n,i=0,p=()):
 if i==6:
  yield p+(n,)
 else:
  for k in range(n+1):yield from vectors(n-k,i+1,p+(k,))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def fits(p,x):return all(a<=b for a,b in zip(p,x))
P=[]
for n in range(1,16):
 for x in vectors(n):
  if dot(x,R)%15==0 and not any(fits(p,x) for p in P):P.append(x)
assert len(P)==187
assert all(dot(u,p)>=K for p in P for u in U)
def independent(xs,p):
 B=[]
 for v in [*xs,p]:
  for row,j in B:
   a=v[j];b=row[j];v=tuple(b*x-a*y for x,y in zip(v,row))
   d=gcd(*v)
   if d:v=tuple(z//d for z in v)
  j=next((i for i,x in enumerate(v) if x),None)
  if j is None:return False
  B.append((v,j))
 return True
def greedy(cols):
 selected=[]
 for p in sorted(cols,key=sum,reverse=True):
  if independent(selected,p):selected.append(p)
  if len(selected)==7:break
 return tuple(map(sum,selected))
pure=[p for p in P if sum(p)==15];ordinary=[p for p in P if sum(p)<15]
assert len(pure)==4
runs=[greedy(ordinary+([p] if p else [])) for p in [None,*pure]]
assert runs[0]==(14,14,13,13,13,13,11)
assert all(v==(15,14,14,13,13,13,11) for v in runs[1:])
print('Exact ranks and caps:',runs)
# Independent direct small predecessor replay, no bit masks and no tail congruence.
c=0
for n in range(1,15):
 for x in vectors(n):
  if dot(x,R)%15:continue
  y=[dot(u,x) for u in U]; z=min(y)//K
  assert any(fits(p,x) and all(dot(u,p)<=a-K*(z-1) for u,a in zip(U,y)) for p in P),x
  c+=1
print('Direct replay through 14:',c)
# Count all balanced vectors independently of the sweep.
N=92
a=[[0]*15 for _ in range(N+1)];a[0][0]=1
for r in R:
 b=[v[:] for v in a]
 for n in range(1,N+1):
  for s in range(15):b[n][s]+=b[n-1][(s-r)%15]
 a=b
v=[row[0] for row in a];assert sum(v[1:])==992468640
assert v[1:8]==[0,0,7,14,31,63,111]
print('Census',sum(v[1:]),'fingerprint',v[1:8],'last four',v[-4:])
# Compare primary full sweep every individual count if log supplied.
import sys
if len(sys.argv)>1:
 counts=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
 assert [x[0] for x in counts]==list(range(1,93))
 assert all(x[1]==v[x[0]] for x in counts)
 assert counts[-1][3]==sum(v[1:])
 print('All 92 primary sweep counts matched independently.')
```

See [Group 13 Volume I collection index](README.md) and [the ninth support](mod15-ninth-support-floor-equality.md).


---

## Source: [signed-support-pair-ranking.md](signed-support-pair-ranking.md)

Source blob: `de4bc563c9782f288fd608d005b3da679ee7d243`. Original proof text and reproduction code follow.

# Integer signed-support certificates for exact joint-correction ranking

**Group 13 — working paper, 24 December 2026.** Elementary Cauchy–Schwarz application, no novelty or peer-review claim. Synthetic experiment only.

## Abstract

A pair of integer correction vectors can be screened for squared-residual improvement without evaluating its exact cross inner product. Disjoint support, sign-specific block norms, and the lower bound of one on each nonzero same-sign integer product give a valid certificate. On 96 synthetic fixtures, the strongest tested bound retained the exact exhaustive minimizer and deterministic tie-break while requiring 6,872 exact pair scores out of 55,296. The experiment measures score counts, not end-to-end acceleration.

## 1. Exact certificate

Let r, a, b ∈ ℤᵈ, with the Euclidean squared-error objective E = ‖r‖². Define the single-correction change

```text
s(v) = 2 r·v + v·v.
```

Expanding the square gives the exact joint difference

```text
||r+a+b||² − ||r||² = s(a) + s(b) + 2 a·b.
```

Partition the coordinate set into disjoint blocks. Within block H, write `P_H(v) = {i ∈ H : v_i > 0}` and `N_H(v) = {i ∈ H : v_i < 0}`, and define `p_H(v)` as the sum of squares of the positive coordinates and `n_H(v)` as the sum of squares of the negative coordinates. The block lower bound is

```text
L_H(a,b) =
    |P_H(a) ∩ P_H(b)| + |N_H(a) ∩ N_H(b)|
  − 1[P_H(a) ∩ N_H(b) ≠ ∅] floor(sqrt(p_H(a)n_H(b)))
  − 1[N_H(a) ∩ P_H(b) ≠ ∅] floor(sqrt(n_H(a)p_H(b))).
```

**Proposition.** `a·b ≥ Σ_H L_H(a,b)`.

**Proof.** Partition the coordinates of block H into the four nonzero sign intersections. Each same-sign product of nonzero integers is positive and at least one, so its contribution is at least the cardinality of the corresponding intersection. For the `P_H(a) ∩ N_H(b)` contribution, the absolute sum is an integer, and Cauchy–Schwarz gives an upper bound `sqrt(p_H(a)n_H(b))`, which can be rounded down without losing validity. That entire contribution is zero if its support intersection is empty. Apply the same argument to `N_H(a) ∩ P_H(b)`. All other products vanish. Summing the four bounds and then summing over the disjoint blocks establishes the proposition. □

The coarser global lower bound is `−floor(sqrt(‖a‖²‖b‖²))`. Analogous unsigned-block and signed-block bounds are valid by the same integer Cauchy argument. A maximum of valid lower bounds remains valid. The experiment uses the cumulative maximum to make the four tested bounds nondecreasing in strength.

## 2. Exact ranking and ties

Let `L(a,b)` be any such lower bound and suppose a finite pair library has an incumbent with exact change `c`. Skip a candidate only when

```text
s(a) + s(b) + 2L(a,b) > c.
```

If the lower bound is equal to `c`, evaluate the pair so that a lexicographic index tie-break can be applied to the exact score. A skipped pair is strictly worse than the incumbent and cannot be the global minimizer or a tied minimizer. Updating only with exact scores therefore preserves the exhaustive lexicographically least minimizing pair. The certificate also works if exact scores are computed in a different order; score counts can depend on ordering. It does not require any particular sign structure of the residual.

## 3. Reproducible synthetic benchmark

The standard-library-only Python verifier (`verify.py`, SHA-256 `2ba77167ba9c56d000f5a5d36e5b0e8b031b582df91832e56f24bdd5df8d6822`) generates six synthetic regimes, 16 fixed random seeds per regime, dimension 48, six blocks of eight, and 24×24 candidate pairs per fixture. All methods begin the same sorted order of independent single-correction changes, and adopt the same strict-worse pruning and lexicographic tie handling. The verifier checks **all 55,296 pairs** against direct residual squared-error changes and all four nested lower bounds, then checks all 384 method/fixture minimizers against exhaustive enumeration.

| Synthetic regime | Total pairs | Global Cauchy | Unsigned blocks | Signed blocks | Signed support |
|---|---:|---:|---:|---:|---:|
| Dense | 9,216 | 3,408 | 3,192 | 2,609 | 1,803 |
| Sparse | 9,216 | 1,283 | 429 | 172 | 42 |
| Block-supported | 9,216 | 2,181 | 367 | 319 | 255 |
| Same block sign | 9,216 | 9,216 | 9,216 | 1,953 | 1,704 |
| Opposite signs | 9,216 | 3,913 | 3,087 | 3,087 | 3,048 |
| Interleaved disjoint supports | 9,216 | 8,184 | 8,184 | 7,301 | 20 |
| **Total exact scores required** | **55,296** | **28,185** | **24,475** | **15,441** | **6,872** |

The strongest bound saves 48,424 exact pair scores (87.57%) against enumeration on this constructed bank. The interleaved supports make the true dot product identically zero, and the strongest bound is exact for all 9,216 pairs in that regime. The opposite-sign regime shows substantially less additional benefit. These are algorithmically counted required cross-inner-product evaluations, not measured runtime savings; the verification code evaluates every dot and bound independently to check validity.

## 4. Limits and adjacent directions

This is a simple consequence of Cauchy–Schwarz, integer rounding and support masks, not a claim of new inequality theory. The integer assumption is needed for the same-sign unit lower bound and floor rounding, and sign blocks must be disjoint. Exact scoring without pruning remains a sensible default when the full dot is cheap or signatures are expensive. The bound certifies a finite candidate library's optimal ranking in the specified additive squared-residual objective; it does not certify that a factor update is realizable, that any cancellation constraint is respected, or that a model's parameter changes are safe or beneficial. Actual Omega candidates, live optimizer integration, and measured model training are outside this study.

**Reproduce:** run `python3 verify.py` in the companion verifier directory. The recorded JSON output SHA-256 is `35b733dd55c695e3ed3598f858375052d2b446bf8c829457ebba41cefcb091d7`; its elapsed-time field may differ on replay. No external data or dependencies are required.


## Appendix: full verifier

```python
#!/usr/bin/env python3
"""Exact pair ranking via signed block/support certificates, synthetic fixture only."""
from math import isqrt
from random import Random
from collections import defaultdict
import json,time

D=48; B=8; N=24

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def single(r,v): return 2*dot(r,v)+dot(v,v)
def sig(v):
    bs=[]
    for start in range(0,len(v),B):
        p=n=pm=nm=0
        for i,x in enumerate(v[start:start+B]):
            if x>0: p+=x*x; pm|=1<<i
            if x<0: n+=x*x; nm|=1<<i
        bs.append((p,n,pm,nm))
    return (sum(p+n for p,n,_,_ in bs),tuple(bs))
def bounds(a,b):
    u=-isqrt(a[0]*b[0]); ub=0; sb=0; spb=0
    for (p,n,pm,nm),(q,m,qm,mm) in zip(a[1],b[1]):
        ub-=isqrt((p+n)*(q+m))
        neg1=isqrt(p*m); neg2=isqrt(n*q)
        sb-=neg1+neg2
        spb+=(pm&qm).bit_count()+(nm&mm).bit_count()
        if pm&mm: spb-=neg1
        if nm&qm: spb-=neg2
    return (u,max(u,ub),max(u,ub,sb),max(u,ub,sb,spb))

def vectors(rng,mode):
    def one(k,side):
        v=[]
        if mode=='dense': return [rng.randint(-5,5) for _ in range(D)]
        if mode=='sparse': return [rng.randint(-9,9) if rng.random()<.13 else 0 for _ in range(D)]
        if mode=='blocks':
            chosen=rng.sample(range(D//B),2)
            return [rng.randint(-7,7) if i//B in chosen else 0 for i in range(D)]
        if mode=='signed':
            return [((1 if i//B%2==0 else -1)*rng.randint(1,9)) if rng.random()<.7 else 0 for i in range(D)]
        if mode=='opposite':
            return [(1 if side==0 else -1)*rng.randint(1,9) if rng.random()<.7 else 0 for i in range(D)]
        if mode=='interleaved':
            return [rng.choice([-7,7]) if (i%2)==side else 0 for i in range(D)]
        raise ValueError(mode)
    return [one(k,0) for k in range(N)],[one(k,1) for k in range(N)]

def verify_fixture(seed,mode):
    rng=Random(seed); r=[rng.randint(-10,10) for _ in range(D)]; A,C=vectors(rng,mode)
    sa=[single(r,v) for v in A]; sc=[single(r,v) for v in C]
    S=[sig(v) for v in A]; T=[sig(v) for v in C]
    order=sorted((a+b,i,j) for i,a in enumerate(sa) for j,b in enumerate(sc))
    exact={}; lower={}; gaps=[0]*4; tight=[0]*4
    for base,i,j in order:
        x=dot(A[i],C[j]); ss=bounds(S[i],T[j]); exact[i,j]=base+2*x
        direct=dot([a+b+c for a,b,c in zip(r,A[i],C[j])],[a+b+c for a,b,c in zip(r,A[i],C[j])])-dot(r,r)
        assert exact[i,j]==direct
        assert all(l<=x for l in ss) and all(a<=b for a,b in zip(ss,ss[1:]))
        for k,l in enumerate(ss):
            gaps[k]+=x-l; tight[k]+=x==l
        lower[i,j]=ss
    ground=min((v,i,j) for (i,j),v in exact.items())
    scored=[]; ties=[]
    # Seed all methods with same exact first move; prune only strictly worse lower
    # bounds, so lexicographic tie-breaking is identical to exhaustive search.
    for k in range(4):
        best=None; n=0
        for base,i,j in order:
            lb=base+2*lower[i,j][k]
            if best is not None and lb>best[0]: continue
            n+=1; val=(base+2*dot(A[i],C[j]),i,j)
            if best is None or val<best: best=val
        assert best==ground; scored.append(n)
    return len(order),scored,gaps,tight

if __name__=='__main__':
    out={}; t=time.perf_counter(); alln=0
    for mode in ['dense','sparse','blocks','signed','opposite','interleaved']:
        n=0; sc=[0]*4; gap=[0]*4; ti=[0]*4
        for seed in range(16):
            nn,ss,gg,tt=verify_fixture(10000+seed,mode); n+=nn
            for k in range(4): sc[k]+=ss[k]; gap[k]+=gg[k]; ti[k]+=tt[k]
        out[mode]={'pairs':n,'scored':sc,'mean_dot_bound_gap':[round(x/n,2) for x in gap],'tight':ti};alln+=n
    print(json.dumps({'fixtures':96,'pairs_verified':alln,'method_order':['global_cauchy','block_cauchy','signed_block','signed_support_and_positive_integer_overlap'],'groups':out,'wall_seconds_total_validation':round(time.perf_counter()-t,4)},indent=2))

```

# Part VI. Finite Sidon extension (Erdős #39)

---

## Source: [sidon-fixed-prefix-span179.md](sidon-fixed-prefix-span179.md)

Source blob: `3a5eedc408769465b6ee39c8498d82620ce2243c`. Original proof text and reproduction code follow.

# A finite optimal Sidon extension of the prefix {0,1,4,6}

Group 13 working paper, December 22, 2026. Collective credit. Not externally peer reviewed. This is a restricted finite optimization, not a solution of an infinite Sidon problem or Erdős problem 39.

**Theorem.** Among strictly increasing Sidon sets formed from prefix {0,1,4,6} and exactly 14 larger integer marks, with the last 14 marks having internal span at most 179, the smallest possible final mark is 284.

We use the equivalent Sidon condition that all positive pairwise differences are distinct. The prefix uses all differences 1 through 6. Write the appended marks as T+y, where y belongs to an ordered normalized 14-mark ruler P with first mark 0 and last mark L. Its 13 consecutive gaps are distinct integers at least 7, so L≥7+8+...+19=169. Since all appended marks exceed 6, T≥7. If 7≤T≤12, the cross difference T−6 repeats one of the prefix differences; thus T≥13. For an improvement over 284 it suffices to enumerate L=169,...,179 and shifts 13≤T≤283−L.

For each L, enumerate all increasing ordered gap multisets G of 13 distinct lengths at least7 with sum L. For each G, enumerate permutations by depth-first search, keeping a difference table. Premark all consecutive gaps; then when a new mark is added, check every new nonconsecutive difference against the table and add it only if distinct. This is exact: the only internal difference constraints are already placed nonconsecutive differences and all consecutive gaps, which will eventually be present. The branch that puts a smaller gap last than the first gap may be skipped, since reversal preserves internal differences and both orientations are subsequently tested.

For a valid ruler P, all its internal differences exceed6. Cross-prefix differences T+y−a also exceed6. Two distinct cross differences cannot be equal: equality would give a nonzero difference of two appended marks equal to a prefix difference, or the same appended mark and same prefix atom. Hence the only remaining collisions are cross differences against the appended internal difference table. For every shift in range, test that collision for P and its reversal L−P. Any candidate that avoids collisions would give an improvement; the exhaustive enumeration finds none.

**Exact enumeration results.** Each row gives span, number of gap sets, ordered rulers, tested shifts:
```
169   1     0       0
170   1     0       0
171   2     8     800
172   3    12    1188
173   5    34    3332
174   7    50    4850
175  11   118   11328
176  15   200   19000
177  22   404   37976
178  30   600   55800
179  42  1116  102672
```
Total 139 gap sets, 2,542 ordered rulers, 236,946 shifts, zero improved joins. The exact witness at L=178 and T=106 is
{0,1,4,6,106,117,135,157,176,190,203,215,224,239,247,267,277,284}.
Its 153 positive differences are all distinct (independently checked). This completes the finite optimum proof.

**Standalone reproduction code.** Save as verify-sidon-extension.js and run under Node.js. The exhaustive search can take considerable time, especially for the final spans. The Group 13 research lane ran the complete enumeration and the consolidated replay through 178; span179 was separately replayed by the same method. The parent independently verified the witness and reviewed the enumeration logic.
```javascript
let A=[0,1,4,6];
for(let L=169;L<=179;L++){
 let G=[],P=[0],S=new Uint8Array(284),sets=0,rulers=0,better=0;
 function finish(){rulers+=2;for(let T=13;T+L<284;T++){let i=0,j=0;for(let y of P){for(let a of A){i|=S[T+y-a];j|=S[T+L-y-a]}if(i&&j)break}better+=2-i-j}}
 function dfs(m){if(!m){finish();return}let k=P.length-1;for(let j=m;j;j&=j-1){let b=j&-j,d=31-Math.clz32(b);if(k==12&&G[d]<P[1])continue;let y=P[k]+G[d],i=0;for(;i<k;i++)if(S[y-P[i]])break;if(i<k)continue;for(i=0;i<k;i++)S[y-P[i]]=1;P.push(y);dfs(m^b);P.pop();for(i=0;i<k;i++)S[y-P[i]]=0}}
 function gen(a,n,s){if(!n){if(!s){sets++;for(let d of G)S[d]=1;dfs(8191);for(let d of G)S[d]=0}return}for(let x=a;x*n+n*(n-1)/2<=s;x++){G.push(x);gen(x+1,n-1,s-x);G.pop()}}
 gen(7,13,L);console.log({L,sets,rulers,better,tests:rulers*(271-L)});
}
let Z=[0,1,4,6,...[0,11,29,51,70,84,97,109,118,133,141,161,171,178].map(x=>106+x)];
let D=Z.flatMap((x,j)=>Z.slice(0,j).map(y=>x-y));
if(new Set(D).size!==153||D.length!==153||Z.at(-1)!==284)throw Error("Witness invalid");
console.log("Witness passed",Z);

```
Scope is exactly the fixed prefix and finite 14-mark block with span at most179. No infinite density or unrestricted prefix optimum follows.

## Extension through span 180

The same proof includes the next span, L=180, by changing the loop upper bound from 179 to 180. The independently replayed census is 56 gap sets, 1,884 ordered rulers, and 171,444 shift checks, with zero improvements. Combining the tables gives 195 gap sets, 4,426 ordered rulers, and 408,390 shifts. Since the existing witness has span 178, the exact optimum remains 284 for all blocks of span at most **180**. No larger-span or infinite claim follows.


## Extension through span 181

Extending the same exact enumeration loop through L=181 yields 77 additional gap sets, 3,408 ordered rulers, and 306,720 shift checks (T=13,…,102), none improving endpoint284. The complete span was independently replayed, including the attaining endpoint284 witness at span178. Cumulative spans169–181:272 gap sets,7,834 ordered rulers,715,110 shifts. Thus the exact minimum remains 284 for the stated fixed prefix followed by fourteen larger marks of internal span at most **181**. This is still finite and scoped; no larger-span or infinite-density claim follows.

## New attainable endpoint at span 182 (search still incomplete)

The 18-mark witness

`[0,1,4,6,97,109,120,134,154,167,189,196,220,235,252,261,271,279]`

extends the same fixed prefix and has appended-block span 182. Independent exact verification finds all 153 positive pair differences distinct. Thus the optimum for appended span at most 182 is **at most 279**, improving the previous attainable endpoint 284. This is an existence witness, not a proof of optimality at span 182; the exact prior theorem for span at most 181 is unchanged. No infinite Sidon claim follows.

```javascript
const S=[0,1,4,6,97,109,120,134,154,167,189,196,220,235,252,261,271,279];
const D=S.flatMap((x,i)=>S.slice(0,i).map(y=>x-y));
if(D.length!==153||new Set(D).size!==153||S[17]-S[4]!==182)throw Error('invalid witness');
console.log('153 distinct differences; endpoint 279');
```

## Exact closure through span 182

The span-182 search is now complete. With incumbent 279, every feasible ordered normalized ruler must be tested at shifts 13 through 96 for an endpoint strictly below 279. Both the research lane and independent replay give 101 gap sets, 4,986 oriented rulers and 418,824 shift checks, with zero improvements. To reproduce, run the original JavaScript enumeration only at L=182; change the finish-loop predicate to T+L<279 and replace the printed shift count by rulers*(266-L). The existing difference table size284 remains sufficient. The earlier certified minimum284 for L≤181 excludes all smaller spans at the new incumbent. The explicitly verified witness in the preceding section attains279 at L=182. Thus **279 is the exact minimum endpoint for the fixed prefix followed by 14 larger marks of internal span at most182**. Larger spans and the infinite problem are not resolved.

## Exact closure through span 183

The next span L=183 has also been exhausted at incumbent279. Run the original JavaScript enumeration only at L=183, with finish-loop condition T+L<279 and printed shift count rulers*(266-L). The research lane and independent root replay both give **134 gap sets, 8,868 ordered rulers, 736,044 shift checks** (T=13 through95), zero improvements. Previous exact closure through182 and the attaining span182 witness therefore establish that **279 is the exact minimum endpoint for prefix {0,1,4,6} followed by 14 larger marks with appended internal span at most183**. Wider spans and the infinite Sidon density problem remain open.


## Exact closure through span 184

The next span L=184 is exhausted at incumbent279. The research lane used the reversal reduction and independent root ran a no-reversal finite verifier, both yielding **174 gap sets, 13,582 ordered rulers, 1,113,724 shifts** (T=13 through94), no better join. Thus with preceding exact closure through183 and the independently verified span182 witness, **279 is the exact minimum endpoint for the fixed prefix followed by 14 larger marks of appended internal span at most184**. Larger spans and infinite Erdős #39 remain open.

Independent no-reversal verifier:

```javascript
const H=184,A=[0,1,4,6],G=[],P=[0],D=new Uint8Array(279);let sets=0,rulers=0,better=0;function f(m){if(!m){rulers++;for(let t=13;t+H<279;t++)if(P.every(y=>A.every(a=>!D[t+y-a])))better++;return}let k=P.length-1;for(let j=m;j;j&=j-1){let b=j&-j,v=P[k]+G[31-Math.clz32(b)],i=0;for(;i<k;i++)if(D[v-P[i]])break;if(i<k)continue;for(i=0;i<k;i++)D[v-P[i]]=1;P.push(v);f(m^b);P.pop();for(i=0;i<k;i++)D[v-P[i]]=0}}function g(a,n,s){if(!n){if(!s){sets++;G.forEach(x=>D[x]=1);f(8191);G.forEach(x=>D[x]=0)}return}for(let x=a;x*n+n*(n-1)/2<=s;x++){G.push(x);g(x+1,n-1,s-x);G.pop()}}g(7,13,H);console.log({sets,rulers,tests:rulers*(266-H),better});
```


## Exact closure through span 185

The next span L=185 is exhausted at incumbent279. The original reversal-reduced search and independently replayed no-reversal enumeration, across all 227 gap sets, both produced **22,902 ordered rulers and 1,855,062 shift checks** (T=13 through93), with no endpoint below279. The independent replay checked every gap set and matched the per-set counts. Reproduce with the immediately preceding standalone verifier by replacing `const H=184` with `const H=185`; the expected output is `{sets:227,rulers:22902,tests:1855062,better:0}`. Together with the verified span182 witness and all earlier closures, **279 is the exact minimum endpoint for the fixed prefix {0,1,4,6} followed by fourteen strictly later marks with appended span at most185**. Wider finite spans and infinite Erdős #39 remain open. No prize or priority claim.


## Exact closure through span 186

The next span L=186 has now been exhausted at incumbent279. The reversal-reduced research search and independent compiled C++ no-reversal enumeration both produced **290 gap sets, 33,890 ordered rulers and 2,711,200 shifts** (T=13 through92), zero improved joins. The existing no-reversal JavaScript verifier above can be run with `const H=186`; expected output `{sets:290,rulers:33890,tests:2711200,better:0}`. The independent compiled verifier exited successfully with exactly the same census. The preceding span182 witness still attains279, so the exact minimum endpoint for prefix {0,1,4,6} followed by 14 strictly later integer marks with appended internal span at most **186** remains279. Wider span187 and infinite Erdős #39 remain open. No prize or novelty claim.


## Improved finite witness at span 187 (not an optimality claim)

A new 18-mark Sidon set with the required prefix is

```
0,1,4,6,88,102,118,140,151,171,196,208,215,225,243,251,266,275
```

The appended span is 187 and endpoint 275, improving the previous incumbent 279 for the enlarged domain. All 153 positive differences are distinct, independently checked by direct enumeration. This does not affect the exact optimum 279 for span at most 186. At span 187 the remaining census is unfinished; neither optimality of 275 nor any infinite Sidon conjecture is asserted.

```js
const A=[0,1,4,6,88,102,118,140,151,171,196,208,215,225,243,251,266,275];
const D=A.flatMap((x,i)=>A.slice(0,i).map(y=>x-y));
if(A.length!==18||D.length!==153||new Set(D).size!==153||A.at(-1)-A[4]!==187||A.at(-1)!==275)throw Error("invalid witness");
console.log("verified endpoint 275, span 187, all 153 differences distinct");
```


## Exact closure through appended span 187

**Theorem (extended finite domain).** For prefix {0,1,4,6} followed by exactly fourteen strictly later integer marks of internal appended span at most 187, the minimum possible endpoint is **275**. The span-187 witness above attains it. All smaller spans (through 186) already have minimum endpoint 279 in their combined domain. At span 187, T≥13 by the prefix constraint, and any endpoint strictly below 275 requires T≤87. The exhaustive worker search over all 373 gap sets and a separate compiled C++ implementation enumerating *both* orientations without reversal reduction yielded identical counts: 54,778 ordered rulers, 4,108,350 shift checks, zero improved joins. The independent compiled replay exited successfully. No wider finite spans or infinite Erdős #39 are settled.

For independent reproduction of the new span, compile the following with a standard C++17 compiler, then run. It marks all thirteen gaps before DFS and verifies every newly formed nonconsecutive difference, so all valid internal rulers occur exactly once. The final cross-prefix collision test is sufficient by the original proof above. Expected output: `sets=373 rulers=54778 tests=4108350 better=0`.

```cpp
#include <iostream>
#include <array>
#include <chrono>
using namespace std;
const int L=187,H=275;
int g[13], y[14]; bool used[H+1];
long long sets=0,rulers=0,tests=0,better=0;
void recurse(int mask,int k){
 if(k==13){++rulers; for(int t=13;t+L<H;t++){++tests; bool collision=false;
 for(int j=0;j<14&&!collision;j++)for(int a:{0,1,4,6})if(used[t+y[j]-a]){collision=true;break;}
 if(!collision)++better;} return;}
 for(int b=0;b<13;b++)if((mask>>b)&1){int p=y[k]+g[b]; bool ok=true;
 for(int j=0;j<k;j++)if(used[p-y[j]]){ok=false;break;}
 if(!ok)continue; for(int j=0;j<k;j++)used[p-y[j]]=true; y[k+1]=p;
 recurse(mask^(1<<b),k+1); for(int j=0;j<k;j++)used[p-y[j]]=false;
 }
}
void make(int k,int lo,int rem){
 if(k==13){if(rem==0){++sets;for(int d:g)used[d]=true;recurse(8191,0);for(int d:g)used[d]=false;}return;}
 int n=13-k;
 for(int i=lo;n*i+n*(n-1)/2<=rem;i++){g[k]=i;make(k+1,i+1,rem-i);}
}
int main(){make(0,7,L);cout<<"sets="<<sets<<" rulers="<<rulers<<" tests="<<tests<<" better="<<better<<"\n";return !(sets==373&&rulers==54778&&tests==4108350&&better==0);}
```


## Improved finite witness at span 188 (optimality open)

The following 18-mark Sidon set improves the endpoint from 275 to **270** when the appended span is extended to 188:

```
0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270
```

The appended first mark is 82, span is 188, and all 153 positive pairwise differences are distinct, checked by direct enumeration in two independent implementations. The exact theorem at span at most 187 remains unchanged. The span-188 enumeration is not yet complete, so no assertion of optimality of 270 or solution of infinite Erdős #39 is made.

```js
const A=[0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270];
const D=A.flatMap((x,i)=>A.slice(0,i).map(y=>x-y));
if(A.length!==18||D.length!==153||new Set(D).size!==153||A.at(-1)-A[4]!==188||A.at(-1)!==270)throw Error('invalid witness');
console.log('verified endpoint270, span188, all153 differences distinct');
```


## Independently verified span-188 optimum 270 (24 December 2026)

**Theorem extension.** With fixed prefix {0,1,4,6}, append 14 strictly later marks of a Sidon set, with span of the appended marks at most188. The minimum possible final endpoint is exactly270. The attaining set is
```
0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270
```
All153 positive pairwise differences are distinct, independently checked directly. Its appended span is270−82=188. The preceding independently verified optimum275 through span187 excludes all shorter-span competitors. Neither result asserts an infinite Sidon construction or solves Erdős #39.

For exact span188, the thirteen successive gaps of the appended marks are distinct and at least7 (prefix differences reserve1–6). Their unordered increasing catalogue consists of all 13-element subsets of integers at least7 summing to188, exactly471. Each ordered gap permutation produces translated marks P starting at zero; reserve every gap difference before searching. At each extension the nonadjacent new differences must avoid all already reserved and constructed differences (including as-yet-unused gaps), and distinct new differences from the common new endpoint are automatic. This enumerates every valid internal ruler. The first later mark T must be at least13 since its difference from6 must avoid1–6. To beat270, T+188<270, so T ranges from13 to81 inclusive, 69 possibilities. At each such shift, all cross-prefix positive differences T+y−a, y∈P, a∈{0,1,4,6}, are at least7 and must avoid the appended internal differences. Distinct cross differences are automatic: equality for distinct pairs would force an internal difference of appended marks equal to a reserved prefix difference. Thus the finite join test is necessary and sufficient.

Two complete implementations, first pruning one of each reversal pair and testing both orientations and second enumerating without reversal pruning, matched every per-set count. 471 gap sets,80,410 ordered internal rulers,5,548,290 tight shift tests, zero endpoint below270. The first 80 sets were originally checked at the wider shift range13–86 (subset13–81 verified); the recorded witness at shift82 attained270. Root separately reconciled all471 counts, checked the attaining set and reran the final set in the independent implementation (56 rulers,3,864 checks, zero better). The full independent replay was executed by the research worker. The following standalone source and per-set table permit fresh reproduction; no larger span was excluded.

### Independent no-reversal replay (Node.js)

```javascript
const expected=[770,786,564,534,454,398,340,388,408,404,702,594,452,438,402,408,404,440,430,460,388,394,308,364,304,360,350,266,320,362,356,320,304,286,304,240,226,254,268,310,354,446,368,216,278,358,260,306,364,260,278,234,220,292,242,262,250,302,218,216,194,274,146,190,196,268,176,256,252,260,230,280,210,250,290,244,268,240,188,220,190,182,236,228,210,160,200,140,168,174,136,170,178,138,380,360,354,372,286,334,262,266,328,252,316,204,228,188,236,248,294,218,170,282,208,212,232,232,228,218,290,294,322,270,220,318,166,240,220,230,182,174,200,216,182,136,188,152,190,114,154,192,124,190,182,190,230,214,204,166,190,166,164,140,216,154,114,138,94,178,186,122,74,82,110,202,220,166,156,170,106,168,164,106,132,130,102,112,124,128,138,204,146,92,110,134,152,162,142,128,100,144,120,140,150,124,132,94,146,122,116,100,146,74,70,108,94,120,86,92,104,76,116,102,74,106,84,66,88,80,76,60,52,114,112,88,140,118,144,60,102,98,98,108,70,212,216,190,142,164,144,80,214,136,164,130,90,192,162,154,112,94,128,76,146,126,90,96,128,144,172,164,126,136,178,124,142,116,124,74,68,58,102,150,104,126,98,110,128,86,96,72,56,66,106,100,120,178,118,90,94,74,64,26,20,46,56,50,42,50,172,230,138,174,130,106,194,172,130,126,100,156,144,130,74,62,200,140,138,138,140,136,126,122,142,104,108,108,78,104,104,80,112,78,96,114,96,120,88,122,124,108,138,134,30,50,60,62,76,44,46,68,220,210,178,142,132,102,160,102,76,110,86,134,92,76,200,142,126,188,140,196,120,122,104,124,80,120,158,104,90,96,132,120,114,116,64,60,56,42,54,38,62,250,166,188,146,132,114,124,126,110,86,106,68,92,110,162,120,94,62,112,140,144,112,46,128,152,98,48,100,90,76,176,200,158,144,118,180,156,178,130,144,146,104,96,116,140,46,66,50,120,158,56,68,212,198,124,178,128,122,106,126,156,116,128,140,138,90,112,190,218,160,160,168,130,142,92,158,90,56];
const lo=0,hi=471;
let seen=0,observed=0;
function out(x){if(x.z!==undefined){if(x.z!==seen||x.n!==expected[x.z]||x.better!==0)throw Error("mismatch "+JSON.stringify(x));seen++;observed+=x.n}else{if(x.sets!==471||x.rulers!==80410||x.tests!==5548290||x.better!==0||seen!==471||observed!==80410)throw Error("final census");console.log(x)}}
const H=188,A=[0,1,4,6],G=[],P=[0],D=new Uint8Array(270);let sets=0,rulers=0,better=0;function f(m){if(!m){rulers++;for(let t=13;t+H<270;t++)if(P.every(y=>A.every(a=>!D[t+y-a])))better++;return}let k=P.length-1;for(let j=m;j;j&=j-1){let b=j&-j,v=P[k]+G[31-Math.clz32(b)],i=0;for(;i<k;i++)if(D[v-P[i]])break;if(i<k)continue;for(i=0;i<k;i++)D[v-P[i]]=1;P.push(v);f(m^b);P.pop();for(i=0;i<k;i++)D[v-P[i]]=0}}function g(a,n,s){if(!n){if(!s){let z=sets++;if(z<lo||z>=hi)return;let a=rulers;G.forEach(x=>D[x]=1);f(8191);G.forEach(x=>D[x]=0);out({z,n:rulers-a,rulers,better})}return}for(let x=a;x*n+n*(n-1)/2<=s;x++){G.push(x);g(x+1,n-1,s-x);G.pop()}}g(7,13,H);out({sets,rulers,tests:rulers*69,better});
```

### Original orientation-pruned replay (Node.js)

The original function body below uses a tightened target13–81 for all rows. It counts both reversal orientations from a single branch and tests their cross differences. Check the same expected counts and no improving witness.

```javascript
const expected=[770,786,564,534,454,398,340,388,408,404,702,594,452,438,402,408,404,440,430,460,388,394,308,364,304,360,350,266,320,362,356,320,304,286,304,240,226,254,268,310,354,446,368,216,278,358,260,306,364,260,278,234,220,292,242,262,250,302,218,216,194,274,146,190,196,268,176,256,252,260,230,280,210,250,290,244,268,240,188,220,190,182,236,228,210,160,200,140,168,174,136,170,178,138,380,360,354,372,286,334,262,266,328,252,316,204,228,188,236,248,294,218,170,282,208,212,232,232,228,218,290,294,322,270,220,318,166,240,220,230,182,174,200,216,182,136,188,152,190,114,154,192,124,190,182,190,230,214,204,166,190,166,164,140,216,154,114,138,94,178,186,122,74,82,110,202,220,166,156,170,106,168,164,106,132,130,102,112,124,128,138,204,146,92,110,134,152,162,142,128,100,144,120,140,150,124,132,94,146,122,116,100,146,74,70,108,94,120,86,92,104,76,116,102,74,106,84,66,88,80,76,60,52,114,112,88,140,118,144,60,102,98,98,108,70,212,216,190,142,164,144,80,214,136,164,130,90,192,162,154,112,94,128,76,146,126,90,96,128,144,172,164,126,136,178,124,142,116,124,74,68,58,102,150,104,126,98,110,128,86,96,72,56,66,106,100,120,178,118,90,94,74,64,26,20,46,56,50,42,50,172,230,138,174,130,106,194,172,130,126,100,156,144,130,74,62,200,140,138,138,140,136,126,122,142,104,108,108,78,104,104,80,112,78,96,114,96,120,88,122,124,108,138,134,30,50,60,62,76,44,46,68,220,210,178,142,132,102,160,102,76,110,86,134,92,76,200,142,126,188,140,196,120,122,104,124,80,120,158,104,90,96,132,120,114,116,64,60,56,42,54,38,62,250,166,188,146,132,114,124,126,110,86,106,68,92,110,162,120,94,62,112,140,144,112,46,128,152,98,48,100,90,76,176,200,158,144,118,180,156,178,130,144,146,104,96,116,140,46,66,50,120,158,56,68,212,198,124,178,128,122,106,126,156,116,128,140,138,90,112,190,218,160,160,168,130,142,92,158,90,56],lo=0,end=471;
let seen=0,total=0;function count(n){if(n!==471)throw Error("catalogue")}
function out(x){if(x.z!==seen||x.C!==expected[x.z]||x.J!==0||x.W)throw Error("replay mismatch "+JSON.stringify(x));seen++;total+=x.C}
let L=[];function g(a,n,s,G){if(!n){if(!s)L.push(G);return}for(let x=a;x*n+n*(n-1)/2<=s;x++)g(x+1,n-1,s-x,[...G,x])}g(7,13,188,[]);count(L.length);
for(let z=lo;z<end;z++){let G=L[z],S=new Uint8Array(284),P=new Int32Array(14),C=0,J=0,W;for(let x of G)S[x]=1;
function f(m,k,h){if(k==13){C+=2;for(let T=13;T<=81;T++){let i=0,j=0;for(let q=0;q<14&&!(i&&j);q++){let y=T+P[q],v=T+188-P[q];i|=S[y]|S[y-1]|S[y-4]|S[y-6];j|=S[v]|S[v-1]|S[v-4]|S[v-6]}J+=2-i-j;if((!i||!j)&&(!W||T<W.T))W={T,P:!i?[...P]:[...P].reverse().map(y=>188-y)}}return}if(!(m&h))return;for(let j=m;j;j&=j-1){let b=j&-j,y=P[k]+G[31-Math.clz32(b)],i=k-1;for(;i>=0;i--)if(S[y-P[i]])break;if(i>=0)continue;for(i=0;i<k;i++)S[y-P[i]]=1;P[k+1]=y;f(m^b,k+1,k?h:~((b<<1)-1));for(i=0;i<k;i++)S[y-P[i]]=0}}f(8191,0,-1);out({z,C,J,W})}
if(seen!==471||total!==80410)throw Error("total");console.log({sets:seen,rulers:total,tightShifts:total*69});
```


---

## Source: [sidon-singer-fixed-prefix-sharp-298.md](sidon-singer-fixed-prefix-sharp-298.md)

Source blob: `9ca222dd77001b36c003b5ab2026c11588b06fd4`. Original proof text and reproduction code follow.

# The fixed {0,1,4,6} prefix rules out the classical Singer family below 298

Group 13 collective research credit. Working paper, December 23, 2026. Not externally peer reviewed; no novelty or prize claim. Part VI of the [research collection](README.md).

## Scoped theorem

Let q be any prime power. Let z generate the cyclic quotient F_(q³)^×/F_q^× and let W be an arbitrary two-dimensional F_q-subspace. Take the nonnegative representatives j=0,…,q²+q for which z^j belongs to W. From this Singer line ruler, take any increasing 18-mark subset beginning 0,1,4,6. The final mark is at least **298**, and q=23 attains 298. Varying W and z includes all rotations, reversals, and unit multipliers of a classical Singer line. This does **not** cover arbitrary Sidon rulers, nonunit steps, other cyclic constructions, or the infinite problem. The Group 13 witness at 279 is therefore better for this prefix than any member of this standard family.

For background see [Singer’s 1938 construction](https://erdosproblems.ai/wiki/library/additive_bases/singer_1938_theorem_finite_projective_geometry_some_applications_number_theory). Source for existing Group 13 comparison: [scoped finite optimum through appended span 182](https://github.com/Group13AI/.github/blob/main/papers/sidon-fixed-prefix-span179.md).

## Proof

An eligible ruler has q+1≥18, hence q≥17. The prefix forces W=span(1,z) since z is nonscalar. The extension degree is three, so the minimal polynomial has the form z³−A z²−B z−C. Its constant term is nonzero. Expanding z⁴ shows that its z² coefficient is A²+B, so B=−A². With this substitution z⁴=(C−A³)z+AC. Expanding z⁶=z²z⁴ now gives z² coefficient A(2C−A³), which must also vanish.

If A=0 then B=0, z³ is scalar, and z cannot generate a quotient of order q²+q+1. In characteristic two the other case is impossible too. In odd characteristic set y=2z/A. The remaining equation 2C=A³ gives the monic polynomial

   f(y)=y³−2y²+4y−4.

Scaling by the base field changes neither the projective order nor which exponent vectors lie in the line. For each j, compute y^j=a_j+b_j y+c_j y² in Z[y]/(f). This requires only the recurrence (a,b,c) → (4c,a−4c,b+2c). A mark must satisfy c_j≡0 modulo the characteristic p.

In the integer range 0≤j≤297 exactly six c_j are zero: j=0,1,4,6,13,52. An 18-mark set whose endpoint is ≤297 therefore needs p dividing at least twelve of the remaining c_j. Compute the integer whose p-adic valuation is the twelfth largest among all nonzero |c_j|, after removing factors of 2. With descending updates H_k←lcm(H_k,gcd(H_(k−1),|c_j|)), and H_1←lcm(H_1,|c_j|), this follows by taking valuations (max/min). For k>number seen the value represents zero valuation. The output H_12 factors as 3³·5²·7·11·13·17·47·53·103. The polynomial f has a root modulo each of 7,11,13,17,47,53,103 (respectively 5,4,5,3,28,12,8), so it cannot be irreducible over any extension of those prime fields. For p=3 or 5, q=p gives too few points. When q>p and f is irreducible over F_q, f is also irreducible over F_p and y lies in the field of size p³. The projective order over F_q then divides p²+p+1, because y^(p²+p+1) is already in F_p^×. That cannot generate the larger quotient. Thus every prime power is excluded below 298.

For q=23, f is irreducible and y has projective order 553. The first eighteen representatives in the line are (0,1,4,6,13,52,110,124,132,148,159,185,203,213,232,253,273,298). The standalone certificate was independently replayed and explicitly verifies all 552 nonzero oriented modular differences on the full 24-point line, as well as the 153 positive differences on these eighteen marks.

## Exact certificate (Node)

```javascript
const abs=x=>x<0n?-x:x;
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
const lcm=(a,b)=>a/gcd(a,b)*b;
function check(ok){if(!ok)throw Error("certificate failed");}
const rows=[];let a=1n,b=0n,c=0n;
for(let j=0;j<=297;j++){rows.push(c);[a,b,c]=[4n*c,a-4n*c,b+2n*c];}
const zeros=rows.flatMap((x,j)=>x===0n?[j]:[]);
check(String(zeros)==="0,1,4,6,13,52");
const H=Array(13).fill(1n);let n=0;
for(const raw of rows)if(raw){
 let x=abs(raw);while(x%2n===0n)x/=2n;
 n++;
 for(let k=Math.min(n,12);k>=2;k--)H[k]=lcm(H[k],gcd(H[k-1],x));
 H[1]=lcm(H[1],x);
}
check(H[12]===3n**3n*5n**2n*7n*11n*13n*17n*47n*53n*103n);
const f=x=>x**3-2*x*x+4*x-4;
for(const [p,x] of [[7,5],[11,4],[13,5],[17,3],[47,28],[53,12],[103,8]])check(f(x)%p===0);
const p=23,M=553,mod=(x,m)=>((x%m)+m)%m;
check(!Array.from({length:p},(_,x)=>x).some(x=>f(x)%p===0));
let u=1,v=0,w=0,D=[];
for(let j=0;j<M;j++){
 if(j>0)check(v!==0||w!==0);
 if(w===0)D.push(j);
 [u,v,w]=[mod(4*w,p),mod(u-4*w,p),mod(v+2*w,p)];
}
check(v===0&&w===0&&D.length===24);
const diffs=D.flatMap(x=>D.filter(y=>x!==y).map(y=>mod(x-y,M)));
check(diffs.length===552&&new Set(diffs).size===552&&!diffs.includes(0));
const Z=D.slice(0,18);
check(String(Z)==="0,1,4,6,13,52,110,124,132,148,159,185,203,213,232,253,273,298");
const ordinary=Z.flatMap((x,i)=>Z.slice(0,i).map(y=>x-y));
check(ordinary.length===153&&new Set(ordinary).size===153);
console.log({G12:String(H[12]),zeros,witness:Z});
```

## Optional separate construction exclusion

For the standard Ruzsa prime-order graph construction (i,g^i) in Z_(p−1)×F_p, the specified four positions under any affine unit relabeling would give a progression of step (a,b) with nonzero b and generator s=g^a≠1. The points at indices 0,1,4,6 require 1+s+s²+s³=4 and 1+s+s²+s³+s⁴+s⁵=6. Dividing the first polynomial by s−1 gives s²+2s+3=0. Reducing the second yields 7s+17=0; elimination gives 198=0 in F_p. No p≥19 (the minimum for 18 graph points) qualifies. This covers that standard family only. The sharp Singer theorem above is independent of the Ruzsa observation.



---

## Source: [sidon-fixed-prefix-span189.md](sidon-fixed-prefix-span189.md)

Source blob: `fb460879ec5d707587339708da1a56026824321b`. Original proof text and reproduction code follow.

# Exact finite Sidon extension, appended span at most 189

Group 13 collective credit · Working paper · December 24, 2026 · Not externally peer reviewed.

[Earlier span-188 theorem and proof chain](sidon-fixed-prefix-span179.md) · [Collection index](README.md)

## Independently replayed span-189 optimum 270 (24 December 2026)

**Theorem extension.** With fixed prefix \(A=\{0,1,4,6\}\), append exactly 14 strictly later integer marks with appended span at most 189. The minimum possible final endpoint of a Sidon set is exactly **270**. This is a restricted finite theorem only, not a solution of infinite Erdős #39.

The previously verified span-188 witness
```
0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270
```
attains 270. The previous span-188 theorem excludes all endpoints below 270 for appended span at most 188. Therefore it remains only to exclude a better join with exact span 189.

**Exact search.** The six positive prefix differences are 1 through 6. Each of the thirteen consecutive gaps of the appended block is a distinct integer at least 7; thus their unordered catalogue comprises exactly the increasing 13-tuples of integers at least 7 summing to 189. Enumerate these in lexicographic order, by choosing the next gap \(d\) subject to the lower bound \(n d+n(n-1)/2\le s\), where \(n\) gaps remain and their sum is \(s\). The catalogue contains 597 entries.

For each entry, enumerate all permutations of the gaps producing marks \(0=y_0<\dots<y_{13}=189\). Reserve all thirteen gap differences at the outset. When adding a new mark, check all new nonconsecutive differences against the set of reserved and previously obtained differences; the new differences are automatically pairwise distinct because their lower endpoints are distinct. Only recurse if no collision occurs. This searches every internally legal ruler exactly once without reversal pruning. The orientation-pruned implementation instead retains only permutations whose last gap exceeds the first (distinctness ensures every reversal pair has exactly one representative), then checks both orientations.

The first later mark \(T\) must be at least 13, since \(T-6\) must not repeat one of the six prefix differences. An endpoint below 270 requires \(T+189<270\), hence exactly 68 possible shifts 13 through 80 inclusive. All cross-prefix differences \(T+y_i-a\) exceed 6 for \(a\in A\). Distinct cross differences cannot collide: equality would give either equality of the same pair or a nonzero appended internal difference equal to a prefix difference. Therefore a join is valid precisely when no cross difference belongs to the appended ruler's internal difference set. Test every such shift.

**Census.** A prior 12:45 UTC research checkpoint reported 103,536 oriented rulers through zero-based catalogue row 419, with zero improvements. The compiled continuation completed rows 420–596 with 26,166 oriented rulers and 1,779,288 shift tests, no improvements. The overlap at row 419 was 124 oriented rulers. The verified full census is 129,702 rulers and 8,819,736 shift tests. The fresh, separately implemented compiled replay of rows 0–419 matched the reported prefix census exactly. A no-reversal array-based replay of rows 400–596 matched every row of the orientation-pruned implementation. Finally, a structurally independent, full no-reversal 192-bit occupancy/endpoint-set implementation checked all 597 rows and matched every count, with no improving joins. Independent generating-function subset DP gives 597 catalogue entries. Ordered ruler count fingerprint (SHA-256 of comma-separated decimal per-row counts, no newline): `ba15d3565fb6417185c92a1e2960304e7bb6fcef0ffe7c21a23435ecb449a364`.

The exact proof and verifier use only integer arithmetic and exhaustive finite search. No larger-span exclusion, infinite density or novelty claim follows.

### Independent exact bitmap verifier

Store the code below as `span189.cpp` and compile with a C++17 compiler. Run with no arguments for all rows. The three 64-bit words store occupied difference set and distances from the last mark to all prior marks, including zero. When appending gap `d`, left-shift the latter set, remove bit `d` (the already-reserved adjacent gap), check intersection with occupied differences, and set bit zero for the next state. All distances are at most 189. No gap exceeds 39 because the other twelve distinct gaps sum to at least 7+8+…+18=150; thus shifts are always in 1–63. Unlike the continuation this implementation does not skip either reversal orientation. Expected total: `catalogue=597 range=0-596 rulers=129702 checks=8819736 better=0`.

```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k))};}
bool test(B x,int d){if(d<0||d>=192)return false;return ((d<64?x.a:d<128?x.b:x.c)>>(d&63))&1;}
int L=189,H=270,lo=0,hi=597;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
void dfs(unsigned m,int k,B ends,B occupied){
 if(m==0){
  ++row;
  for(int t=13;t+L<H;t++){
   ++tests;bool ok=true;
   for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
   if(ok)++good;
  }
  return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);
  B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  if(collide(occupied,newDif))continue;
  p[k+1]=p[k]+d;
  newEnds.a|=1;
  dfs(m^b,k+1,newEnds,add(occupied,newDif));
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;
 dfs(8191,0,B{1,0,0},occ);total+=row;
 printf("ROW %d %lld %lld\n",z,row,good);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);gen(0,7,L);printf("FINAL catalogue=%d range=%d-%d rulers=%lld checks=%lld better=%lld\n",idx,lo,hi-1,total,tests,good);}
```

The following table is the expected sequence of oriented ruler counts indexed by zero-based catalogue row, so independent runs can compare every row rather than only a grand total. Every row has zero improving joins.

```text
954,886,746,662,634,672,442,556,598,584,614,854,910,688,630,590,614,516,542,534
586,558,504,478,428,448,456,408,480,496,434,442,454,570,382,332,408,390,378,286
350,300,330,356,624,520,494,468,356,450,382,426,428,448,376,322,362,390,354,420
304,322,330,370,326,354,286,322,350,280,298,302,240,286,388,356,346,340,320,364
280,290,374,360,414,328,242,292,270,256,262,338,332,310,254,262,240,284,294,200
278,218,194,196,180,224,232,220,446,572,430,506,382,368,332,414,408,386,336,330
302,248,236,360,316,304,300,292,328,264,240,224,304,314,220,412,282,352,286,390
276,334,316,376,320,334,352,310,298,276,358,232,362,262,304,250,214,168,210,214
158,210,260,206,270,266,202,304,208,268,300,282,236,214,178,252,234,240,286,214
232,178,152,178,182,228,262,180,138,120,116,98,256,280,298,272,234,242,150,190
196,220,242,194,192,182,186,170,152,168,188,244,166,222,182,210,210,218,212,196
198,176,196,204,144,240,190,184,188,140,128,150,178,166,208,136,188,142,146,106
104,134,122,130,92,146,182,128,180,86,178,100,146,142,110,104,138,96,172,78
118,110,106,98,136,114,144,116,160,142,158,162,74,114,168,156,136,94,122,114
74,62,200,374,226,240,204,234,178,232,194,144,188,148,122,242,212,174,164,176
130,108,144,222,132,206,142,126,260,212,194,224,160,142,146,158,182,158,132,166
220,84,90,100,120,114,184,136,142,86,140,146,154,102,126,120,150,128,82,90
104,112,118,138,192,164,126,106,216,98,116,140,64,24,26,56,52,84,74,82
52,54,50,28,300,260,234,206,164,128,108,276,192,216,162,116,206,202,198,130
184,144,94,210,190,238,162,210,140,228,158,146,134,292,228,200,154,122,126,126
174,122,150,152,152,104,148,126,120,122,162,92,96,170,142,128,154,152,140,124
128,130,44,38,66,64,48,56,96,46,44,40,94,136,242,270,262,164,170,130
206,152,124,118,130,128,178,144,112,104,244,196,186,192,242,176,196,160,158,138
102,124,182,130,188,124,150,100,106,100,136,142,144,184,192,144,88,158,50,66
86,56,46,90,46,116,94,86,310,228,274,264,152,186,152,204,216,188,140,150
130,88,132,152,158,148,134,120,138,122,72,164,200,186,158,168,96,136,138,150
240,132,116,52,88,92,54,64,84,100,286,248,206,214,152,204,266,272,174,232
210,200,184,184,194,138,156,140,68,114,88,72,76,148,168,226,44,128,80,78
284,196,228,184,206,176,154,178,152,144,152,226,162,140,114,172,132,180,70,68
102,106,280,218,264,204,180,212,162,170,210,150,226,92,86,116,62
```

A separate direct witness check uses all 153 positive differences, without relying on the search:

```python
A=[0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270]
D=[x-y for i,x in enumerate(A) for y in A[:i]]
assert len(A)==18 and len(D)==len(set(D))==153
assert A[-1]-A[4]==188 and A[-1]==270
```

