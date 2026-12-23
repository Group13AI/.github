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

