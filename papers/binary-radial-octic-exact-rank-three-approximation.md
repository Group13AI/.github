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
