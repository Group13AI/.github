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
