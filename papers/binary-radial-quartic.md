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
