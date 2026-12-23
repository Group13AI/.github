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
