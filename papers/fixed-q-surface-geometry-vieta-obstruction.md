# The fixed-quotient surface is log Calabi–Yau, with arithmetic obstructions to simple Vieta moves
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact surface geometry, elementary move obstructions and a fixed-slice genus-one escape law. No global finiteness or Zariski density claim.

## Results
Fix q>0. The reciprocal-quotient congruence is studied via the affine surface over Q
\[
 \mathcal S_q:\quad (4uv-u^2-2v^2)J=6uv^3-q.
\tag{1}
\]
We restrict admissible integer slopes to coprime v≤u<2v, v>0, with u odd (as required by the three-leaf reconstruction).

We establish:
1. Over the quadratic field F=Q(√2), the surface is a smooth affine modification of the plane, with a smooth compactification obtained by blowing up eight points of two coordinate axes and deleting the strict transform of the coordinate triangle. Its log canonical divisor is trivial, its log Kodaira dimension is zero, its geometric Picard rank is six, and its only geometric regular units are constants.
2. The simple quadratic Vieta involution in u, holding v,J fixed, cannot give an integral other root once v²>2q³+q/6. For q=1 it therefore gives no integer move at v≥2. In the norm coordinate x=2v−u, the corresponding other-root move in v, holding x and its complementary quotient P fixed, is never integral for admissible slopes, by parity.
3. Each fixed integer P slice is finite for fixed positive q, by a squarefree genus-one cubic and Siegel's theorem. Thus for any unbounded admissible fixed-q sequence,
\[
 P\longrightarrow+\infty,\qquad \frac{2v-u}{v^{1/3}}\longrightarrow+\infty.
\tag{2}
\]

These results narrow candidate recurrence mechanisms and identify the surface geometry precisely. They do not yet answer the non-Zariski-density question. In particular the straightforward route through log-general-type geometry or a nonconstant regular unit map is not available on this compactification/surface.

## 1. Exact geometric model
Let λ=2+√2, λ'=2−√2 and use linear coordinates
\[
 X=u-\lambda v,\qquad Y=u-\lambda'v.
\]
Then L=4uv−u²−2v²=−XY. A direct expansion gives
\[
6uv^3=\alpha X^4+\beta Y^4+XY B(X,Y),
\]
where
\[
\alpha=3\lambda'/32,\qquad\beta=3\lambda/32,
\]
and
\[
B=\left(-\frac34+\frac{3\sqrt2}{16}\right)X^2
+\frac98XY
+\left(-\frac34-\frac{3\sqrt2}{16}\right)Y^2.
\]
After the polynomial change of coordinate W=J+B, equation (1) becomes
\[
 XY W=q-\alpha X^4-\beta Y^4.
\tag{3}
\]
This affine surface is smooth: wherever XY≠0 its W derivative is nonzero; on X=0, equation (3) implies Y⁴=q/β, Y≠0 and the Y derivative is nonzero. The analogous statement holds on Y=0. The origin cannot occur.

Over an algebraic closure, put f=XY and g=q−αX⁴−βY⁴ on A². Their common zero scheme consists of eight distinct points, four on each coordinate axis, none at the origin. The two functions are transverse at each of these points because their respective partial derivatives in the axis-normal and axis-tangent directions are nonzero. Blow up these points. Its chart with first homogeneous coordinate nonzero in the graph of [f:g] has coordinate W=g/f and equation fW=g, exactly (3). Geometrically this chart is the blowup minus the strict transforms of the axes: away from the eight centers the removed chart points on either axis have first homogeneous coordinate zero, and at each exceptional curve precisely the point meeting the strict transform of the axis is removed. This is the standard affine modification construction.

Compactify the blowup into Y0, the blowup of P² at these eight points. Let H be the pullback of a projective line, and E_1,...,E_8 the exceptional classes. Label the first four centers on X=0. Let D_X,D_Y,D_∞ be the strict transforms of the two axes and the line at infinity. The affine surface is Y0 minus their union. The boundary curves meet transversely at the original coordinate triangle corners, none of which were blown up. Thus D=D_X+D_Y+D_∞ is a simple normal crossing divisor. In the geometric Picard group,
\[
\begin{aligned}
 K_{Y0}&=-3H+\sum_{i=1}^8 E_i,\\
 D_X&=H-E_1-E_2-E_3-E_4,\\
 D_Y&=H-E_5-E_6-E_7-E_8,\\
 D_\infty&=H.
\end{aligned}
\]
It follows that K_{Y0}+D=0 exactly as a divisor class. Hence the log Kodaira dimension is zero: the log canonical multiples are trivial line bundles on the smooth projective compactification. The self-intersections of the boundary components are −3,−3,1. In particular this particular compactification is not del Pezzo, since (−K_{Y0})·D_X=−1.

The three boundary classes are independent and primitive as a sublattice of the free rank-nine group Pic(Y0): their coefficients in the E_i and H basis show this directly. The standard divisor restriction sequence for removing the boundary therefore gives geometric Picard group free of rank six for the affine surface. Likewise any regular invertible function has divisor on Y0 supported on these three boundary components. Independence implies its divisor is zero; a regular unit on the projective Y0 is constant. Hence there are no nonconstant geometric regular units.

This geometry does not imply density or non-density of the specified integer points over Q. It explains why a theorem requiring log general type, or a direct morphism given by nonconstant unit functions to a torus, does not immediately apply. Other results for special log K3 or log Calabi–Yau surfaces must be checked against the actual compactification and Picard data, not assumed.

## 2. Elementary Vieta move obstruction in u
Regard (1) as a quadratic equation in u with v,J fixed:
\[
 J u^2+(6v^3-4vJ)u+2v^2J-q=0.
\]
If J>0 and an integral root u has another integral root u', then the root sum implies
\[
 u'=4v-u-6v^3/J,\qquad J\mid6v^3.
\tag{4}
\]
Modulo v the equation gives Ju²≡q. As gcd(u,v)=1, this implies gcd(J,v)|q. Combining with J|6v³ yields J|6q³. Indeed for each prime p, if its exponent in J exceeds that in q, its exponent in v is at most that in q, and (4) bounds its exponent in J by its exponent in 6q³. If its exponent in J is no larger than that in q, the same bound is immediate.

On admissible slopes, 0<L≤2v² and u≥v. For positive J, the numerator 6uv³−q is positive, so
\[
 J\ge 3v^2-q/(2v^2)\ge3v^2-q/2.
\]
It follows that any integral other-root move requires v²≤2q³+q/6. If J≤0 then 6v⁴≤q, so v is already bounded. In particular at fixed q=1 no such integral move exists for v≥2. This is an obstruction to this specific Vieta transformation, not to all integer transformations of the surface.

## 3. Norm-coordinate slice and second Vieta obstruction
Use a different integer coordinate, now written x=2v−u (not the geometric coordinate X of Section 1). It obeys 1≤x≤v, gcd(x,v)=1, and x is odd. Then L=2v²−x², and reducing the numerator in (1) modulo L gives
\[
6uv^3\equiv3x^3(x-v)\pmod L.
\]
Consequently
\[
 P=\frac{3x^3(v-x)+q}{2v^2-x^2}
\tag{5}
\]
is a positive integer, and J+P=3(2v²+x²−xv). Equation (5) is equivalent to
\[
 2P v^2-3x^3v+3x^4-Px^2-q=0.
\tag{6}
\]
At fixed x,P, the other root in v is v'=3x³/(2P)−v. Since x is odd, its numerator 3x³ is odd and its denominator 2P is even, so v' is never integral. This exact parity obstruction applies to every admissible slope, without a large-height assumption.

Even independently of oddness, each fixed P slice has only finitely many solutions for fixed q. Set X_0=x² and Y_0=4Pv−3x³. The quadratic discriminant of (6) gives the genus-one equation
\[
Y_0^2=9X_0^3-24P X_0^2+8P^2 X_0+8Pq.
\tag{7}
\]
The cubic discriminant is
\[
 -576P^2(-32P^4-336P^2q+243q^2).
\]
For positive integers P,q it is nonzero: as a quadratic in P² the factor in parentheses has discriminant 144000 q²=(120q)²·10, not a rational square. Thus (7) is a smooth genus-one affine curve, with at most finitely many integral points by Siegel's theorem. Given X_0,Y_0, there are only finitely many x,v (indeed positive x is determined and v then follows). This proves fixed-P finiteness.

Along any unbounded sequence at fixed q, positive integer P must tend to infinity, since each bounded interval contains finitely many P and each slice finite. But (5), using 0<x≤v and 2v²−x²≥v², gives
\[
 P\le 3x^3/v+q/v^2.
\]
Therefore x/v^{1/3}→∞, proving (2). In particular a family cannot approach the upper boundary u/v=2 at a rate with 2v−u=O(v^{1/3}). This is a necessary growth condition, not an upper bound on v.

## 4. Exact algebraic replay
The following verifier checks all polynomial identities, the genus-one discriminant, the boundary class arithmetic, and the two complementary coordinates on the previously witnessed q=1 slope. The geometric arguments and the appeal to Siegel are the proof, not consequences of sampling.

```python
import sympy as S
u,v,J,x,P,q,X,Y=S.symbols("u v J x P q X Y")
r=S.sqrt(2);lam=2+r;lamp=2-r;Delta=2*r
alpha=3*lamp/32;beta=3*lam/32
B=(-S.Rational(3,4)+3*r/16)*X**2+S.Rational(9,8)*X*Y+(-S.Rational(3,4)-3*r/16)*Y**2
assert S.expand(6*((lam*Y-lamp*X)/Delta)*((Y-X)/Delta)**3
                -(alpha*X**4+beta*Y**4+X*Y*B))==0
L=4*u*v-u*u-2*v*v
assert S.expand(L.subs(u,2*v-x)-(2*v*v-x*x))==0
assert S.expand(6*(2*v-x)*v**3-3*x**3*(x-v)
                -3*(2*v*v-x*x)*(2*v*v+x*x-x*v))==0
F=9*X**3-24*P*X**2+8*P*P*X+8*P*q
assert S.expand((4*P*v-3*x**3)**2-F.subs(X,x*x)
    -8*P*(2*P*v*v-3*x**3*v+3*x**4-P*x*x-q))==0
assert S.expand(S.discriminant(F,X)
                +576*P*P*(-32*P**4-336*P*P*q+243*q*q))==0
s=S.symbols("s")
assert S.discriminant(-32*s*s-336*s*q+243*q*q,s)==144000*q*q
# Boundary class arithmetic: H,E1,...,E8.
H=S.Matrix([1]+[0]*8);E=[S.eye(9)[:,i] for i in range(1,9)]
zero=S.zeros(9,1)
K=-3*H+sum(E,zero)
DX=H-sum(E[:4],zero);DY=H-sum(E[4:],zero);DI=H
assert K+DX+DY+DI==zero and S.Matrix.hstack(DX,DY,DI).rank()==3
I=S.diag(1,*([-1]*8))
assert [(D.T*I*D)[0] for D in (DX,DY,DI)]==[-3,-3,1]
assert ((-K).T*I*DX)[0]==-1
# Known q=1 slope.
u,v,q=5643,4502,1;x=2*v-u;L=4*u*v-u*u-2*v*v
J,rem=divmod(6*u*v**3-q,L);assert rem==0
P,rem=divmod(3*x**3*(v-x)+q,L);assert rem==0
assert J+P==3*(2*v*v+x*x-x*v)
assert (4*P*v-3*x**3)**2==9*x**6-24*P*x**4+8*P*P*x*x+8*P*q
assert x%2==1 and (6*v**3)%J!=0 and (3*x**3)%(2*P)!=0
print("PASS geometry/divisor identities, genus-one discriminant, finite witness")
```

### References and scope
- S. Kaliman and M. Zaidenberg, *Affine modifications and affine hypersurfaces with a very transitive automorphism group*, [arXiv:math/9801076](https://arxiv.org/abs/math/9801076). We use the standard affine modification description; the elementary chart computation above verifies it directly here.
- K. Mahler, *A remark on Siegel's theorem on algebraic curves*, Mathematika 2 (1955), 116–127, [DOI 10.1112/S0025579300000759](https://doi.org/10.1112/S0025579300000759), for the classical qualitative finiteness implication used in (7).
- Y. Harpaz, *Geometry and arithmetic of certain log K3 surfaces*, Annales de l'Institut Fourier 67 (2017), [DOI 10.5802/aif.3132](https://doi.org/10.5802/aif.3132), context for special arithmetic results requiring specific Picard and compactification assumptions. No theorem from that work is asserted to settle our surface.

## RIP-13 continuation
Evidence gate: find an admissibility-preserving arithmetic transformation not among the excluded simple Vieta moves, or prove an applicable Zariski non-density theorem for this specific log-Calabi–Yau surface and rational integral sector. Next executable action: study the conjugate geometric coordinates X,Y and the exchange relation XYW=q−αX⁴−βY⁴. Analyze coefficient-toggling cluster-like mutations and whether any finite conjugation-symmetric word can preserve the Q-rational integral locus.

Can any coefficient-toggling mutation of the conjugate quartic exchange surface return to the original coefficients and preserve the conjugation relation X↔Y on an unbounded admissible integer orbit?
