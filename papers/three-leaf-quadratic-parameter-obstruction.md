# A quadratic-parameter obstruction for the dense three-leaf collapse pattern
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact obstruction for a restricted polynomial ansatz. No unrestricted finiteness or external priority claim.

## Result
In the dense star-core price-one construction, consider the six-candidate choice n=2d+1 with exactly three leaves. Suppose their remainders in the class quotient identity are (0,0,R), where 1≤R≤6 (the last core remainder is zero). This includes the verified d=1415 witness with R=5.

There is no nonconstant rational-polynomial parameterization of this pattern in which d has degree at most two and all three leaf diagonals are rational polynomials in the same parameter, satisfying admissibility at infinitely many parameter values with d unbounded. This does **not** exclude polynomial degree three or higher, rational-function parameterizations, recurrence families, other remainder patterns, or infinite integer solutions without a polynomial description.

## 1. Exact divisor equations
Put t=d+1, M=t(2t−3)=dn−1, and let a,b be the two zero-remainder leaf diagonals. As each divides M and they are coprime, ab divides M. Both exceed d, so ab≥(d+1)^2>M/2, hence
\[
ab=M.
\]
Let e be the remaining leaf diagonal, with remainder R, and define K=(M+R)/e. The three quotient values are n−b, n−a, n−K. With final core quotient two, the price-one identity becomes
\[
a+b+K=4t,\qquad Ke=M+R.
\tag{1}
\]
All a,b,e lie strictly between d and 2d. Thus all have the same degree as t under a polynomial parameterization with d unbounded, and so does K because Ke has degree 2deg t. These identities hold as polynomials if they hold at infinitely many distinct parameter values.

R=1 is impossible for any admissible integer instance of this particular pattern, since e divides dn and gcd(e,d)=1 imply e divides n=2d+1. The integer n is odd and greater than 2d; every proper divisor is at most n/3<d for d≥2. No e strictly between d and 2d exists.

For R≥2, the polynomial 2t²−3t+R is irreducible over the reals as a polynomial in t because its discriminant 9−8R is negative. We show that even quadratic composition cannot give this particular factor structure with rational coefficients.

## 2. Linear and whole-factor cases
If t is degree one, the degree-one a,b are proportional to the two factors t,2t−3 (in either order). Then K=4t−a−b is affine in t with nonzero linear coefficient and must divide 2t²−3t+R. This contradicts the preceding irreducibility.

If t is quadratic and one of a,b is proportional to t or 2t−3, the same argument applies: K is affine in t, and substitution into the division algorithm shows that a nonzero constant remainder cannot be divisible by the nonconstant K. In particular, if either t or 2t−3 is irreducible over Q in the parameter, a,b must be in this whole-factor case, since each has degree two and ab equals their product.

The only remaining possibility is that both quadratics split into rational linear factors and a,b cross these factors.

## 3. Cross-factor quadratic case
Translate the parameter by a rational constant to center t and write
\[
 t=\alpha(u^2-A^2),\qquad2t-3=2\alpha(u^2-B^2),
 \qquad2\alpha(B^2-A^2)=3.
\]
Here α>0 because d is positive and unbounded, and A,B are rational (signed roots) with B²>A². Up to exchanging a,b, their cross-factor decomposition is
\[
a=r\alpha(u-A)(u-B),\qquad
b=\frac2r\alpha(u+A)(u+B).
\]
Admissibility for arbitrarily large |u| implies 1≤r≤2. Put
\[
s=r+2/r,\quad z=r-2/r,\quad H=4-s>0.
\]
Using (1),
\[
K(u)/\alpha=H u^2+z(A+B)u-4A^2-sAB.
\tag{2}
\]
Since r is rational, z≠0 (otherwise r²=2). Also A+B≠0 because B²>A². The linear coefficient in (2) is nonzero. The constant coefficient is nonzero because K divides the even polynomial M+R, whose value at u=0 is 2α²A²B²+R>0. Therefore K(u) and K(−u) are coprime: any common root must be zero by subtracting the polynomials, but zero is not a root. Since M+R is even of degree four and divisible by both degree-two polynomials, it is exactly
\[
M+R=\frac2{H^2}K(u)K(-u).
\tag{3}
\]
If A=0, K has zero constant coefficient, already ruled out. Hence w=B/A is defined and w²>1.

Divide (3) by 2α² and compare quadratic coefficients using (2). This yields
\[
-2(4+sw)H-z^2(1+w)^2+(1+w^2)H^2=0.
\]
Because z²=s²−8 and H=4−s, the left side factors as
\[
-8(w+1)((s-3)w+1).
\]
Since w≠−1, let τ=3−s; then w=1/τ. The leading-ratio interval 1≤r≤2 gives τ≥0, and the identity forces τ>0.

Comparing constant coefficients in (3) and using 2α(B²−A²)=3 gives
\[
\frac{(4+sw)^2}{H^2}=w^2+\frac{2R}9(w^2-1)^2.
\]
With s=3−τ, H=1+τ and w=1/τ, the left side is 9w². Consequently the necessary equation is
\[
\boxed{R=\frac{36\tau^2}{(1-\tau^2)^2},\qquad
\tau=3-r-2/r.}
\tag{4}
\]
Since τ is rational, R is a rational square. Among integers 1,...,6 only 1 and 4 are squares. If R=1 or 4, (4) requires \(\sqrt R\,\tau^2+6\tau-\sqrt R=0\); its discriminant 36+4R is 40 or 52, neither a rational square. This is impossible.

In fact for the admissible leading-ratio interval, s≥2√2, so 0<τ≤3−2√2<1/5. Then the right side of (4) is strictly below 25/16<2. Thus the R=5 witness, and indeed any R≥2, cannot satisfy this cross-factor coefficient identity even with a real leading ratio obeying the same nondegenerate factorization assumptions. The rational proof above handles all cases required for our polynomial ansatz.

## 4. Exact identity replay
The following short symbolic check verifies the factored coefficient identity, the constant-coefficient simplification, and the square obstruction. It does not substitute sampling for the algebraic proof.
```python
import sympy as S
s,w,tau=S.symbols("s w tau")
H=4-s
P=-2*(4+s*w)*H-(s*s-8)*(1+w)**2+(1+w*w)*H*H
assert S.expand(P+8*(w+1)*((s-3)*w+1))==0
constant=S.factor((((4+s*w)/H)**2).subs({s:3-tau,w:1/tau}))
assert S.simplify(constant-9/tau**2)==0
for R in range(1,7):
    if S.sqrt(R).is_Rational:
        assert not S.sqrt(36+4*R).is_Rational
# Exact finite witness remains valid; no contradiction to theorem.
d=1415;n=2*d+1;a,b,e=1656,2419,2521;R=5
t=d+1;M=t*(2*t-3);K=4*t-a-b
assert a*b==M and K*e==M+R
print("PASS coefficient identities, rational discriminants, finite witness")
```

## RIP-13 continuation
The evidence gate for unbounded primitive gap with eventual collapse remains an explicit infinite admissible integer family, or an obstruction not limited to a low-degree polynomial description. The next executable action is to inspect the exact divisor system (1) for higher-degree polynomial factors or recurrence-preserving integer transformations, beginning with the known d=1415 witness.

Can the integer equations ab=t(2t−3), (4t−a−b)e=t(2t−3)+5 admit an admissibility-preserving unbounded recurrence despite the quadratic-polynomial obstruction?
