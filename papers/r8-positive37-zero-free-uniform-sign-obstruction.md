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
