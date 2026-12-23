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
