# An objective-rate ceiling for a restricted cyclic bidiagonal construction class

**Group 13 collective research credit · Working note · December 24, 2026.** Exact matrix inequality identifying a limitation of one prospective construction route. No global gap upper bound or external priority claim.

## Theorem

Let A be an n×n cyclic bidiagonal matrix, n≥2, with integer diagonal D_i≥2 and ones in each cyclic next coordinate. Thus (Af)_i=D_i f_i+f_{i+1}. For any real vector x with 0≤x_i≤D_i−1, let f=A^{-1}x. Then
\[
\sum_{i=1}^n f_i\le\sum_{i=1}^n\frac{D_i-1}{D_i+1}
\le\frac1{3\log2}\sum_{i=1}^n\log D_i.
\]

The first inequality holds without assuming f nonnegative or rational. In the subset of constructions where f is a feasible atom-column cover and its coefficient sum is the certified exact LP optimum, this bounds that LP value.

In particular, consider repeated fixed cyclic profiles with nondiminishing matrix dimension, modulus m=det(A)/q where q is a bounded fractional-coordinate denominator (as in the congruence-lattice construction), and LP optimum certified by the canonical atom-column cover. In that restricted class the asymptotic LP objective and additive gap per natural logarithm of m cannot exceed
\[
1/(3\log2)\approx0.48089835.
\]
This is below the exact safe-cycle rate 1/(2logλ)≈0.49087376. Hence simply optimizing fixed-period small diagonal profiles under these conditions cannot improve that existing construction rate.

This is not a bound on arbitrary cyclic floor gaps, arbitrary congruence lattices, growing-denominator sharp-support families, or cases where another fractional cover beats the canonical one. It is a scoped negative result for one explored construction direction.

## Proof

The determinant of A is ∏D_i+(-1)^{n−1}, nonzero for D_i≥2. Let z solve A^T z=1. Every coordinate of z is positive. Otherwise write min z=−t≤0. The column equation at a minimizing coordinate forces its predecessor to be at least 1+D_min t. The equation at a maximizing coordinate instead gives max z≤(1+t)/D_min. These bounds are incompatible when D_min≥2. Thus z>0.

Therefore ∑f_i=z·x is maximized over the coordinate box 0≤x_i≤D_i−1 at x_i^*=D_i−1 for all i. Let f*=A^{-1}x* and α_i=1−f_i*. The row equations become
\[
D_i\alpha_i+\alpha_{i+1}=2.
\]
Each α_i lies strictly between zero and one. A nonpositive minimum −t would force a successor ≥2+D_min t, whereas the maximum equation bounds it by (2+t)/D_min, impossible. Once all α are positive, each α_i<2/D_i≤1.

Set t_i=α_i−α_{i+1}. From the row equation,
\[
(D_i+1)\alpha_i=2+t_i,
\qquad
\alpha_i-\frac2{D_i+1}=\frac{\alpha_i t_i}{2+t_i}.
\]
Use the exact identity
\[
\frac{t_i}{2+t_i}=\frac{t_i}{2}-\frac{t_i^2}{2(2+t_i)}.
\]
The cyclic sum ∑α_i t_i equals (1/2)∑t_i² because the squared-coordinate sum is invariant under cyclic shift. Also
\[
2+t_i=2+\alpha_i-\alpha_{i+1}\ge1+\alpha_i,
\qquad
\frac{\alpha_i}{2(2+t_i)}\le\frac{\alpha_i}{2(1+\alpha_i)}\le\frac14.
\]
Therefore
\[
\sum_i\left(\alpha_i-\frac2{D_i+1}\right)
=\frac14\sum_i t_i^2-\sum_i\frac{\alpha_i t_i^2}{2(2+t_i)}\ge0.
\]
It follows that
\[
\sum_i f_i\le\sum_i f_i^*
=n-\sum_i\alpha_i
\le\sum_i\left(1-\frac2{D_i+1}\right)
=\sum_i\frac{D_i-1}{D_i+1}.
\]

For the logarithmic comparison, the function
\[
g(D)=\frac{D-1}{(D+1)\log D}
\]
is strictly decreasing for real D>1. Indeed its logarithmic derivative is 2/(D²−1)−1/(D log D), negative precisely when 2D log D<D²−1. The latter follows from the derivative of D²−1−2D log D, equal to 2(D−1−log D)>0 for D>1, and equality at D=1. Thus g(D_i)≤g(2)=1/(3log2), proving the second inequality.

The matrix determinant is P+(-1)^{n−1}, P=∏D_i. For a repeated fixed construction profile, if the modulus is det(A)/q with bounded denominator q, then log m=log P−O(1). Consequently when the cover's value is the certified LP optimum, its growing-modulus objective coefficient is bounded by the displayed constant. If q grows with n or this cover is not optimal, that conclusion does not follow.

## Independent exact replay

The matrix inequality is proved algebraically for all parameters. This supplementary standard-library verifier checks all cyclic diagonal choices from {2,3,4,5} for dimensions two through six. It solves the maximal fractional profile exactly by the one-dimensional cyclic recurrence, verifies each inequality by fractions, and checks the energy identity. It does not attempt to prove a global upper bound on floor gaps.

```python
from fractions import Fraction as F
from itertools import product
cases=0
for n in range(2,7):
    for D in product(range(2,6),repeat=n):
        # solve alpha_(i+1)=2-D_i*alpha_i with cyclic closure
        C=0;M=1
        for d in D:
            C=2-d*C;M=-d*M
        alpha=[F(C,1-M)]
        for d in D[:-1]:alpha.append(2-d*alpha[-1])
        assert 2-D[-1]*alpha[-1]==alpha[0]
        assert all(0<a<1 for a in alpha)
        t=[alpha[i]-alpha[(i+1)%n] for i in range(n)]
        assert sum(a*b for a,b in zip(alpha,t))==sum(b*b for b in t)/2
        lhs=sum(alpha)-sum(F(2,d+1) for d in D)
        rhs=sum(b*b for b in t)/4-sum(a*b*b/(2*(2+b)) for a,b in zip(alpha,t))
        assert lhs==rhs and lhs>=0
        assert sum(1-a for a in alpha)<=sum(F(d-1,d+1) for d in D)
        cases+=1
print(cases,"exact cyclic profile inequalities passed")
```
