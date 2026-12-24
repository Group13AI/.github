# A resultant obstruction excludes all fixed-quotient polynomial slope families
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact algebraic obstruction strengthening the previous degree-divisibility result. No unrestricted finiteness or external priority claim.

## Result
For the three-leaf dense-collapse pattern n=2d+1 with remainders (0,0,R;0), fix any positive integer reciprocal quotient q. Let u,v be the coprime reduced-slope integers defined by a/(d+1)=u/v, so v≤u<2v. From the exact reconstruction theorem,
\[
 L=4uv-u^2-2v^2\quad\text{divides}\quad 6uv^3-q.
\tag{1}
\]

There do not exist rational polynomials u(x),v(x) in an integer parameter x, realizing admissible solutions for unbounded d at infinitely many distinct integer x with this fixed q. This includes every polynomial degree, not just degrees that fail the earlier multiple-of-four necessary condition. It also excludes rational functions of an integer parameter that take the required integral values at infinitely many integer x.

In particular the very large q=1 integer witness with reduced slope (5643,4502) does not extend into such a polynomial slope family. It may still be part of a nonpolynomial recurrence or another infinite family; this theorem makes no assertion of finiteness over all integer pairs u,v.

## 1. From integer divisibility to polynomial divisibility
Suppose a proposed rational-polynomial family realizes infinitely many admissible parameter values with d unbounded. Then v must be unbounded: if v were bounded along those values, u would be bounded by the ratio interval, and the reconstruction with fixed q and R∈{1,...,6} would give only finitely many d.

Since v≤u<2v on that infinite set, u and v have the same positive degree m, and their leading-coefficient ratio is rational within [1,2]. Consequently the polynomial L has degree 2m (its leading coefficient is nonzero).

The pointwise integer divisibility (1) implies
\[
 L(x)\mid6u(x)v(x)^3-q\quad\text{in }\mathbb Q[x].
\tag{2}
\]
Indeed perform polynomial division in Q[x]. The quotient polynomial takes values in a fixed lattice (1/D)Z at all integer x, for some positive integer D. The rational remainder term tends to zero as |x|→∞. At each admissible x, the total quotient is integral, so the remainder term belongs to (1/D)Z. For all sufficiently large admissible |x| it is smaller than 1/D in absolute value and hence zero. Thus the remainder polynomial vanishes at infinitely many values and is identically zero.

## 2. Resultant and conjugation
Let F=Q(√2), with field conjugation σ, and write
\[
 \lambda=2+\sqrt2,\quad\lambda'=2-\sqrt2,\quad
 g=u-\lambda v,\quad g^\sigma=u-\lambda' v.
\]
The leading-coefficient ratio of u,v is rational, so both g and its conjugate have degree m. Let k∈F be the nonzero leading coefficient of g. They satisfy
\[
 L=-g g^\sigma.
\]
By (2), at every root ξ of g (with multiplicities understood), u(ξ)=λv(ξ) and
\[
 v(\xi)^4=c:=\frac{q}{6\lambda}\ne0.
\]
At those same roots,
\[
 g^\sigma(\xi)=(\lambda-\lambda')v(\xi)=2\sqrt2\,v(\xi).
\]
In particular g and its conjugate have no common root. Their resultant \(\mathcal R=\operatorname{Res}(g,g^\sigma)\) is nonzero. Using the defining root-product formula for the resultant and raising to the fourth power gives the exact identity
\[
\mathcal R^4
= k^{4m}\prod_{g(\xi)=0} g^\sigma(\xi)^4
= k^{4m}(2\sqrt2)^{4m}c^m.
\tag{3}
\]
Conjugation interchanges the two polynomials. By the standard sign identity of resultants,
\[
\sigma(\mathcal R)=\operatorname{Res}(g^\sigma,g)=(-1)^{m^2}\mathcal R.
\]
Therefore \(\sigma(\mathcal R^4)=\mathcal R^4\). Apply σ to (3) and divide the two nonzero expressions, obtaining
\[
\left((k/\sigma(k))^4\frac{c}{\sigma(c)}\right)^m=1.
\]
The quantity inside parentheses is strictly positive in the real field F, since c and σ(c) are positive. As m≥1, it must equal one. Hence
\[
 (k/\sigma(k))^4=\frac{\sigma(c)}c
 =\frac{\lambda}{\lambda'}=3+2\sqrt2=(1+\sqrt2)^2.
\]
The square of a nonzero real number is positive, so this requires
\[
 (k/\sigma(k))^2=1+\sqrt2.
\]
Take the field norm from F to Q. The left side has norm one, since k/σ(k) has norm one, whereas the right side has norm (1+√2)(1−√2)=−1. This contradiction proves the theorem. No assumption about m being a multiple of four was necessary.

## 3. Rational functions of an integer parameter
If u(x),v(x) are rational functions in Q(x) taking integral values at infinitely many integer x, divide their numerator polynomials by their denominator polynomials. For each function the polynomial quotient takes values in a fixed denominator lattice at integer x; the proper rational-function remainder tends to zero as |x|→∞. The same discreteness argument as in Section 1 forces this remainder to be identically zero. Thus any such rational functions are already polynomials and are covered by the obstruction.

The proof does **not** extend directly to rational parameter values of unbounded denominator, varying q, nonpolynomial sequences, or integer recurrences. It does not answer whether any fixed-q congruence has infinitely many admissible integer solutions.

## 4. Exact replay and witnessed consistency
The following small symbolic replay checks the field identities used in the contradiction and verifies that the known finite q=1 witness satisfies (1). The general resultant argument above is algebraic, rather than an inference from the finite checks.

```python
import sympy as S
r=S.sqrt(2);lam=2+r;lamp=2-r
assert S.simplify(lam/lamp-(1+r)**2)==0
assert S.expand((1+r)*(1-r))==-1
# The polynomial factorization is exact.
u,v=S.symbols("u v")
assert S.expand(4*u*v-u*u-2*v*v+(u-lam*v)*(u-lamp*v))==0
# A generic field coefficient has norm-one conjugate quotient.
a,b=S.symbols("a b")
k=a+b*r;ks=a-b*r
assert S.cancel((k/ks)**2*(ks/k)**2)==1
# The known q=1 witness is a finite solution, not contradicted.
u,v,q=5643,4502,1
L=4*u*v-u*u-2*v*v
assert (6*u*v**3-q)%L==0
print("PASS exact field identities and finite congruence witness")
```

## RIP-13 continuation
The evidence gate for an infinite fixed-q family is now a genuinely nonpolynomial admissible recurrence, parameterization at rational values of unbounded denominator, or an arithmetic existence theorem. The next executable action is to exploit the norm-coordinate resultant congruence at q=1: with x=2v−u and L=2v²−x², derive L dividing 9x⁸−12x⁴+2 from L|3x³(x−v)−1, and investigate whether its factorization or modular constraints permit an unbounded integer construction.

Does the q=1 norm-coordinate divisor condition, together with the exact reconstruction, admit an infinite integer recurrence despite the resultant obstruction to every polynomial slope family?
