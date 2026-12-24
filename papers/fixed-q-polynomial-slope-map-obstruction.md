# Polynomial slope-map rigidity and finite-height multiplier obstructions
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact restricted obstruction to alternative arithmetic transformations of the fixed-quotient surface. No global density, finiteness, or unrestricted automorphism claim.

## Results
For fixed q>0 consider the affine surface
\[
 \mathcal S_q:\quad L J=6uv^3-q,\qquad L=4uv-u^2-2v^2.
\]
In conjugate coordinates over F=Q(√2), λ=2+√2, λ'=2−√2, X=u−λv, Y=u−λ'v, this is
\[
 XYW=q-\alpha X^4-\beta Y^4,\qquad
 \alpha=3\lambda'/32,\quad\beta=3\lambda/32.
\tag{1}
\]
The following two transformation classes admit rigorous obstructions.

1. If a dominant polynomial map (u,v)↦(u',v') defined over Q has finite geometric fibres (is quasi-finite), and lifts to a regular self-map of \(\mathcal S_q\) with regular output J', then its slope map is either identity or simultaneous sign change (u,v)↦(−u,−v). Only identity preserves positive admissible slopes.
2. Even without a regular surface lift or norm-preservation, any fixed nonzero Q-linear transformation preserving the two null lines L=0 maps only finitely many admissible integer pairs for the fixed q into other such integer pairs, except the same diagonal sign cases. We provide an explicit norm-based bound on v.

These theorems concern polynomial base maps and fixed null-line-preserving multipliers, not all nonlinear surface transformations involving J, polynomial maps with contracted curves, or arbitrary arithmetic-only congruence maps.

## 1. Regular quasi-finite polynomial slope maps
Suppose u',v'∈Q[u,v] define a dominant polynomial plane map with finite geometric fibres. A regular lift means there is a regular function J' on \(\mathcal S_q\) such that L'J'=6u'v'^3−q, where L' is the same binary form evaluated at u',v'. Equivalently in the geometric coordinates (1), X',Y' are polynomials in X,Y, and there is a regular W' on the surface with
\[
 X'Y'W'=q-\alpha X'^4-\beta Y'^4.
\tag{2}
\]
Work first over an algebraic closure. If the zero locus of X' has an irreducible curve component not contained in the original axes XY=0, its generic point belongs to the open set XY≠0, where (1) uniquely solves for W. Evaluating (2) along this component gives βY'^4=q. Thus Y' is constant along the irreducible curve and X'=0 there; the plane map contracts this curve to a point, contradicting finite geometric fibres. The argument with X',Y' interchanged is identical.

Consequently the zeros of each of X',Y' lie only on the two original axes. By unique factorization of the plane polynomial ring over the algebraic closure, each is a nonzero scalar times a monomial in X,Y. Neither is constant by dominance. They cannot both contain X as a factor, or the line X=0 would be contracted; likewise for Y. Therefore each is a pure power of one variable, in distinct variables, possibly swapped.

The Q-defined condition corresponds to Galois conjugation σ on F together with exchanging X,Y. It forces their two exponents to be equal, say m≥1, and the coefficients to be r,σ(r) for r∈F nonzero. Hence either
\[
 X'=rX^m,\quad Y'=\sigma(r)Y^m
\tag{3a}
\]
or
\[
 X'=rY^m,\quad Y'=\sigma(r)X^m.
\tag{3b}
\]

We now use regularity on the exceptional fibres of (1), not just on the plane complement. Along X=0,Y⁴=q/β there are full affine W-lines on the source surface. Along Y=0,X⁴=q/α there are analogous lines. Evaluating (2) on these fibres forces its right-hand expression to vanish there, imposing exact coefficient normalization. In both (3a) and (3b) the normalized numerator of W' therefore becomes
\[
 q\left[1-\left(\frac{\alpha X^4}{q}\right)^m
           -\left(\frac{\beta Y^4}{q}\right)^m\right].
\tag{4}
\]
For example in case (3a), evaluating on Y=0 fixes αr⁴(q/α)^m=q, and evaluating on X=0 fixes βσ(r)⁴(q/β)^m=q. This gives (4); the swapped case exchanges the two evaluations.

At a generic point of an exceptional divisor X=0,Y=Y_0 with βY_0⁴=q, the coordinate X vanishes to order one and W is generically nonzero. Indeed the partial derivative in Y of (1) is nonzero there, so X,W are local parameters and Y is a unit. Equation (1) gives
\[
 \beta Y^4/q=1-XYW/q-\alpha X^4/q.
\]
Modulo X² the expression (4) is thus exactly mXYW, of order one. But X'Y'=rσ(r) X^mY^m has order m. Since W' in (2) is regular, m≤1. Therefore m=1.

For (3a), the fibre tests then require r⁴=σ(r)⁴=1, and the field is real, so r=±1 with the same conjugate. These give identity and simultaneous sign change of u,v, which indeed lift regularly. For (3b), testing the X=0 fibre requires
\[
r^4=\beta/\alpha=\lambda/\lambda'=(1+\sqrt2)^2.
\]
This would give r²=1+√2, impossible because its right side has field norm −1 while a square has nonnegative rational-square norm. Thus no swapped case exists. This proves the first rigidity theorem.

## 2. Arithmetic bound without a regular lift
Consider an arbitrary fixed invertible Q-linear slope map preserving the union L=0. In X,Y coordinates, the same conjugation argument shows it has one of the forms (3a), (3b) with m=1 and a nonzero scalar ε∈F. We do not assume it lifts to the affine surface, and do not require preservation of the value L. We ask only whether it can send an admissible integer pair satisfying L|6uv³−q to another such pair.

Let O=Z[√2] and write ε=η/m_0 for fixed η∈O nonzero and positive integer m_0. For integral u,v, both X,Y are in O, are conjugate, and their product is −L. The exact expansion of 6uv³ in geometric coordinates, after multiplying by 32, gives the following two divisibilities in O whenever L|6uv³−q:
\[
 X\mid3\lambda Y^4-32q,\qquad
 Y\mid3\lambda' X^4-32q.
\tag{5}
\]
Indeed the other quartic term is a multiple of X (respectively Y), and the mixed terms are multiples of XY after clearing the denominator 32.

### Diagonal multiplier
Here X'=(η/m_0)X and Y'=(σ(η)/m_0)Y. If the target pair is integral and satisfies the same fixed-q congruence, apply (5) to its coordinates. Since m_0 X'=η X, the first target divisibility implies that X divides m_0(3λ(Y')⁴−32q) in O. Multiply by m_0⁴, then subtract m_0σ(η)^4 times the source first divisibility. This gives
\[
 X\mid C_d:=32q m_0(\sigma(\eta)^4-m_0^4).
\tag{6}
\]
If C_d≠0, then the absolute integer norm L of X divides the absolute norm of C_d, and thus
\[
 v^2\le L\le |N_{F/\mathbb Q}(C_d)|.
\tag{7}
\]
The first inequality holds throughout v≤u<2v because L=2v²−(u−2v)²≥v². This explicit bound gives only finitely many source pairs. If C_d=0, then ε⁴=1, and ε=±1 as F is real. These are the two trivial signs, only the positive one respecting the positive slope sector.

### Swapped multiplier
Here X'=(η/m_0)Y and Y'=(σ(η)/m_0)X. Apply the same first target divisibility, now deducing that Y divides m_0[3λσ(η)^4 X⁴−32q m_0^4]. Multiply this expression by λ' and subtract m_0 λσ(η)^4 times the source second divisibility in (5). It follows that
\[
 Y\mid C_s:=32q m_0(\lambda\sigma(\eta)^4-\lambda' m_0^4).
\tag{8}
\]
If C_s≠0, the same bound (7) with C_s applies. If C_s=0, then σ(ε)^4=λ'/λ=(√2−1)^2, which would require σ(ε)^2=√2−1 of norm −1. This is impossible. Hence every fixed swapped multiplier has finite height bound.

The argument uses field norms of explicitly given algebraic integers and does not require irreducibility of L as an integer or absence of small prime factors. It also does not use the conjectural finiteness of the whole fixed-q surface.

## 3. Exact algebraic replay
The replay checks the coordinate expansion underlying (5), the monomial-fibre normalization and local first-order obstruction, and both multiplier elimination identities via formal polynomials. The argument in Section 1 is geometric and applies uniformly; the finite witness check verifies compatibility with the arithmetic congruences.

```python
import sympy as S
X,Y,W,r,s,q,m0,h=S.symbols("X Y W r s q m0 h")
z=S.sqrt(2);lam=2+z;lamp=2-z
alpha=3*lamp/32;beta=3*lam/32
N=S.expand(6*((lam*Y-lamp*X)/(2*z))*((Y-X)/(2*z))**3)
assert S.expand((32*N).subs(X,0)-3*lam*Y**4)==0
assert S.expand((32*N).subs(Y,0)-3*lamp*X**4)==0
assert S.simplify(beta/alpha-(1+z)**2)==0
assert S.expand((1+z)*(1-z))==-1
# First-order numerator for each exponent; use binomial first-order identity symbolically.
m=S.symbols("m",integer=True,positive=True);t=S.symbols("t")
A=alpha*X**4/q;B=1-X*t-A
expr=q*(1-A**m-B**m)
assert S.simplify(expr.subs(X,0))==0
# Because A has order 4m>=4, its first-order derivative is zero;
# use derivative of B^m directly, avoiding 0**(m-1) symbolic ambiguity.
assert S.simplify((-q*m*B**(m-1)*S.diff(B,X)).subs(X,0)-q*m*t)==0
# Elimination after clearing rational multiplier denominator (h denotes conjugate eta).
source=3*lam*Y**4-32*q
target=m0*(3*lam*h**4*Y**4-32*q*m0**4)
assert S.expand(target-m0*h**4*source-32*q*m0*(h**4-m0**4))==0
source2=3*lamp*X**4-32*q
target2=m0*(3*lam*h**4*X**4-32*q*m0**4)
assert S.expand(lamp*target2-m0*lam*h**4*source2
                 -32*q*m0*(lam*h**4-lamp*m0**4))==0
# Known q=1 integer slope.
u,v=5643,4502;L=4*u*v-u*u-2*v*v
assert (6*u*v**3-1)%L==0
XX=u-lam*v;YY=u-lamp*v
assert S.simplify((XX*YY)+L)==0
for f in (S.radsimp((3*lam*YY**4-32)/XX),
          S.radsimp((3*lamp*XX**4-32)/YY)):
    f=S.expand(f);b=f.coeff(z);a=f-b*z
    assert a.is_Integer and b.is_Integer
print("PASS expansion, order-one and multiplier elimination identities")
```

## RIP-13 continuation
Evidence gate: find an arithmetic transformation outside the plane-polynomial quasi-finite, null-line-preserving linear and quartic/Vieta mutation classes that produces an explicit unbounded admissible orbit, or establish a new obstruction to a larger class. The next executable action is to study fixed affine integer recurrences (u_{n+1},v_{n+1})=A(u_n,v_n)+b that do not preserve the null lines. An unbounded orbit in the admissible sector with fixed q must satisfy the congruence at every step; the earlier curve-finiteness theorem excludes such recurrences whenever their orbits lie on an algebraic curve, but not necessarily Zariski-dense orbits.

Can an affine integer recurrence that does not preserve the reciprocal null lines produce an unbounded fixed-q admissible orbit, or does the required quartic divisibility force a contradiction in its eigenvalue growth?
