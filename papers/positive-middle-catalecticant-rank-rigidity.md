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
