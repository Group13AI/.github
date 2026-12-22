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
