# Quartic exchange mutations cannot return to the large admissible slope sector
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact restricted dynamical obstruction to a natural mutation mechanism. No unrestricted surface non-density or finiteness claim.

## Result
The fixed-q surface in conjugate coordinates is
\[
XYW=q-\alpha X^4-\beta Y^4,
\qquad
\alpha=3(2-\sqrt2)/32,\quad \beta=3(2+\sqrt2)/32.
\tag{1}
\]
There are natural coefficient-toggling birational involutions
\[
 \mu_X:\quad X'=(q-\beta Y^4)/X,\quad Y'=Y,\quad
 \alpha'=1/(\alpha q^2),\quad\beta'=\beta
\tag{2}
\]
and the corresponding Y involution. We show that they extend to polynomial isomorphisms between the respective affine surfaces over Q(√2). Nevertheless, for each positive q there is an explicit slope threshold beyond which **no nonempty reduced word in these two mutations returns an admissible slope to the admissible sector**, even if coefficients are allowed to toggle. Furthermore a nonempty reduced word returning the original coefficients cannot return a sufficiently large conjugation-fixed initial point to any conjugation-fixed point.

This excludes this particular quartic exchange recurrence as a way to generate an unbounded sequence of admissible integer points. It does not exclude other arithmetic transformations or arbitrary sequences.

## 1. The mutation and its coefficient toggle
Put α'=1/(α q²). On the affine surface (1), formula (2) is actually polynomial, since
\[
 X'=YW+\alpha X^3.
\]
Define
\[
 W'=(X-\alpha' X'^3)/Y.
\]
This expression also extends polynomially to Y=0: expanding X'=YW+αX³ and using q−αX⁴=Y(XW+βY³) gives
\[
 W'=\frac{X(XW+\beta Y^3)(q+\alpha X^4)
 -3\alpha X^6 W-3X^3YW^2-Y^2W^3/\alpha}{q^2}.
\tag{3}
\]
Consequently the map is regular everywhere and
\[
 X'Y W'=XX'-\alpha' X'^4=q-\beta Y^4-\alpha' X'^4.
\]
It maps to the same type of surface with new coefficient α'. Applying (2) again toggles α' back to α and recovers X; the remaining coordinate is then recovered on the dense chart XY≠0 and hence everywhere by polynomial equality. Thus it is an isomorphism with inverse the same mutation using the new coefficient. The symmetric proof applies to the Y mutation.

Repeated mutations range over just four coefficient states, and every coefficient appearing is positive. Let
\[
 c=\min\{\alpha,\beta,1/(\alpha q^2),1/(\beta q^2)\}>0,
 \qquad R_0=3+2\sqrt2.
\]
Any word can be reduced by cancellation of adjacent identical involutions, so a nonempty reduced word is alternating.

## 2. Uniform real escape from the admissible sector
An admissible integer slope u,v has v≤u<2v, v>0, and conjugate coordinates
\[
 X=u-(2+\sqrt2)v<0,\quad Y=u-(2-\sqrt2)v>0.
\]
Their magnitudes satisfy
\[
 1\le |X|/|Y|\le R_0,
 \qquad |Y|\ge(\sqrt2-1)v.
\tag{4}
\]
Choose any B>0 so that
\[
 cB^4\ge 2q,\qquad cB^2\ge4R_0^2.
\tag{5}
\]
For example take the maximum of the positive fourth root of 2q/c and twice R_0/√c. Suppose the initial v is at least B/(√2−1).

At its first mutation, let m be the magnitude of the unchanged coordinate. The changed coordinate had magnitude at most R_0 m, by (4), and m≥B. Its new magnitude satisfies
\[
 |X'| \text{ or }|Y'|\ \ge
 \frac{c m^4-q}{R_0m}
 \ge \frac{c m^3}{2R_0}
 \ge 2R_0m.
\]
Thus the new changed coordinate is strictly larger in magnitude than both original coordinates and exceeds the unchanged coordinate by a factor >R_0.

Every subsequent mutation in an alternating word updates the smaller coordinate, using the unchanged larger coordinate of magnitude M≥B. The new magnitude is at least
\[
 (cM^4-q)/M\ge cM^3/2>R_0M,
\]
by (5). Hence the maximum magnitude increases strictly at each step, and the ratio of the larger to smaller stays >R_0. No denominator vanishes during these steps because the bounds are positive.

Consequently if the most recently mutated coordinate is X then |X|/|Y|>R_0; if Y then |X|/|Y|<1/R_0. Both exclude (4). This proves that no nonempty reduced word can return to the admissible slope sector from such an initial point. The threshold is independent of the word length, and the argument is over real magnitudes, so integer or rational realizability does not rescue this mechanism.

## 3. Conjugation and coefficient return
Let σ be the nontrivial automorphism of Q(√2). Define an involution on coefficient states and coordinates by applying σ and swapping X,Y and α,β (while applying σ to W). This fixes the original coefficient pair because ασ=β. It also fixes the rational points of the original (u,v,J) surface in the conjugate coordinate representation, including the original admissible solutions. The polynomial shift B used to define W in (1) respects this conjugation.

The involution interchanges μ_X with μ_Y. Both coefficient toggles are nontrivial because αq and βq cannot be ±1 (they are nonrational positive numbers for positive rational q). Therefore a word returning the original coefficient pair has even counts of both mutation types. Its reduced word is either empty, or has positive even length and is alternating.

For a nonempty reduced even alternating word w, swapping the letters is the reverse word, hence the inverse transformation, considered on the four coefficient states with each individual mutation involutive. If the original point p and the image w(p) were both conjugation-fixed with original coefficients, conjugation of the application would imply w(p)=w⁻¹(p), and hence w²(p)=p.

But the concatenated word w² remains alternating with positive length. For an admissible p beyond the explicit threshold of Section 2, its maximum magnitude strictly increases along this word. Thus it cannot return to p. This proves the stronger conjugation-return obstruction.

The existence of coefficient-toggling polynomial mutations is therefore not a sufficient source of admissible orbits. The large-slope growth regime prevents them from forming the desired recurrence; no conclusion is drawn about other birational maps or integer sequences not generated by these mutations.

## 4. Exact algebraic replay
The verifier checks the polynomial mutation extension and transformed equation in the original coordinate ring by reduction using the surface identity. It also tests explicit valid thresholds for q=1 and the known finite q=1 slope.

```python
import sympy as S
X,Y,W,a,b,q=S.symbols("X Y W a b q", nonzero=True)
F=X*Y*W-q+a*X**4+b*Y**4
Xp=Y*W+a*X**3
ap=1/(a*q*q)
Wp=(X*(X*W+b*Y**3)*(q+a*X**4)-3*a*X**6*W
    -3*X**3*Y*W**2-Y**2*W**3/a)/q**2
assert S.simplify(Y*Wp-(X-ap*Xp**3)-X*(a*X**4+q)*F/q**2)==0
assert S.simplify(X*Xp-(q-b*Y**4)-F)==0
assert S.simplify(Xp*Y*Wp-(q-b*Y**4-ap*Xp**4)-F*(Xp*X*(a*X**4+q)/q**2+1))==0
assert S.simplify(1/(ap*q*q)-a)==0
# Exact rational lower bound c=1/20 for q=1: all four coefficients exceed it.
r=S.sqrt(2);alpha=3*(2-r)/32;beta=3*(2+r)/32
c=S.Rational(1,20);R0=3+2*r;B=S.Integer(60)
assert all(S.simplify(A-c)>0 for A in (alpha,beta,1/alpha,1/beta))
assert c*B**4>=2 and S.simplify(c*B**2-4*R0**2)>0
u,v=5643,4502;X0=u-(2+r)*v;Y0=u-(2-r)*v
assert S.simplify(Y0-B)>0 and S.simplify(-X0/Y0-R0)<=0
print("PASS exact mutation identities and explicit escape threshold")
```

## RIP-13 continuation
The evidence gate remains an admissibility-preserving unbounded sequence or a genuine uniform finiteness theorem. The next executable action is to examine whether the log-Calabi–Yau surface admits other arithmetic transformations, or whether additional divisibility constraints from the two reciprocal quotients can prove non-density of rational integral slopes. In particular the natural quartic mutations now have an explicit escape obstruction; they cannot supply the desired conjugate orbit at large slopes.

Can a different arithmetic transformation, not generated by the quartic exchange mutations or the simple Vieta moves, preserve the reciprocal quotient congruence and return to the admissible rational slope sector?
