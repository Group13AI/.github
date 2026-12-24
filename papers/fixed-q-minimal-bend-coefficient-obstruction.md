# Minimal tropical bend patterns: exact quartic-width tests and coefficient obstructions
**Group 13 collective research credit · Working paper · December 24, 2026.** Restricted tropical tests and exact coefficient eliminations. No claim that a compatible tropical pattern lifts to a map, or that all degree-greater-than-one maps are excluded.

## Results
Consider a hypothetical orientation-preserving dominant Q-regular self-map of the fixed-q surface in conjugate coordinates
\[
 XYW=q-\alpha X^4-\beta Y^4,
 \quad \alpha=3(2-\sqrt2)/32,\quad\beta=3(2+\sqrt2)/32.
\]
The earlier theorems give a toric tropical homeomorphism F with common positive integer determinant c (its function-field degree), commuting with swap of X,Y and fixing the diagonal rays. A degree-greater-than-one map sends each original positive axis ray into the closed negative quadrant. We first exclude the negative-axis possibility in the orientation-preserving case by a field norm; hence only strict negative images remain. Since the square of an orientation-reversing map is orientation-preserving of squared degree, this is the essential remaining case for excluding higher degrees.

In the strict-negative case, the positive-sector matrix is
\[
 A_0=\begin{pmatrix}p&-s\\-s&p\end{pmatrix},
 \quad p>s>0,\quad c=p^2-s^2.
\]
The tropical bend at the positive target X-axis preimage has normalized width at most four, and strict-negative source-axis images force p<4s. We study a precise minimal-bend pattern saturating the quartic and exceptional widths. The integer tropical matrices with p=26,s=13 satisfy all those width, concavity and orientation constraints, but **no actual map realizing this pattern, or any positive integral scaling of it, exists** by an exact coefficient norm obstruction.

On the other hand a different minimal pattern p=15,s=10 satisfies these tropical tests and also the derived leading coefficient/norm equations (explicit scalar choices for q=1 below). Thus these necessary tests alone do not settle global finiteness or exclude every higher-degree map. No full Laurent-polynomial map is constructed.

## 1. Orientation-preserving negative-axis exclusion
At source X-axis, let a=ord X', b=ord Y', with Laurent leading coefficients f(Y),g(Y). The residue identity from log-volume preservation is
\[
 g^a/f^b=C Y^c.
\tag{2}
\]
If the orientation is positive and the image ray is a negative axis, it must be the negative Y-axis, so a=0,b<0. Equation (2) makes f(Y)=C_0Y^j with j=c/(-b) a positive integer and C_0∈F=Q(√2).

On each original exceptional line X=0,Y=Y_0, βY_0^4=q, the target X' is the nonzero constant f(Y_0). Since Y',W' restrict to polynomials in the affine exceptional coordinate W, equation (1) for their image would make Y' divide the constant q−α f(Y_0)^4. If this constant were nonzero, Y' and W' would both be constant, contracting an affine line, contrary to étaleness. Hence α f(Y_0)^4=q. This gives
\[
 C_0^4=(\beta/\alpha)(\beta/q)^{j-1}.
\]
The rational norm of β/q equals 9/(512q²), whose 2-adic valuation is odd (q is rational nonzero). Taking norms shows j−1 divisible by four. Dividing by the resulting fourth power, we require a fourth power in F equal to β/α=(1+√2)^2. This is impossible: it would give a square root of 1+√2 in F, contradicting its norm −1. Thus in orientation + every degree-greater-than-one map sends both original positive axes strictly inside the negative quadrant.

## 2. Positive-axis quartic factor bound
The preimage of the positive target quadrant is inside the first source quadrant and contains (1,1). There are no bends there or in either mixed-sign target cone, as proved earlier. By Galois symmetry its matrix is
\[
 A_0=\begin{pmatrix}p&-s\\-s&p\end{pmatrix}.
\]
Indeed it is symmetric, p>|s| by positive determinant and positive (1,1) scaling; if the off-diagonal entries were nonnegative then the original axes would map into the positive sector/axes, already excluded. Thus s>0 and p>s.

Move clockwise from the positive diagonal towards e_1. The positive target X-axis preimage is the ray (p,s), and the leading second row there is (-s,p). In the strictly mixed sector immediately afterwards, absence of bends and continuity give a matrix
\[
 A_1=\begin{pmatrix}p-ts&-s+tp\\-s&p\end{pmatrix}
\qquad(t\ge0).
\]
The jump of the first row is t times the second row, since its difference is normal to that preimage ray and concavity fixes the sign; the second row cannot jump by determinant equality at a positive X-axis image.

At this ray the initial form of Y' is a single Laurent monomial (no jump), of exponent (-s,p). The target equation has initial identity
\[
 \operatorname{in}(X')\operatorname{in}(W')=q-\beta\,\operatorname{in}(Y')^4.
\]
Along the primitive kernel direction of the ray, the binomial on the right has width four times the exponent length of Y'. Consequently the initial X' factor has width at most that, so t≤4. Since F(e_1) is strictly negative in the hypothetical case, the target negative Y-axis preimage is strictly between e_1 and the positive X-axis preimage. In the mixed cone the first row therefore reaches zero before e_1, requiring p−ts<0, i.e.
\[
 1<p/s<t\le4.
\tag{4}
\]
This is an exact tropical factor bound.

## 3. A precise minimal-bend test pattern
Restrict now to the following particular subclass (no assertion that every map is of this type):

- The positive X-axis preimage uses the full quartic jump t=4.
- The negative Y-axis preimage uses a jump h≥0 of the second row by the first.
- The only subsequent bend before the negative diagonal is at source e_1; both source exceptional root widths are saturated.
- The opposite half is the conjugate reflection.

Put
\[
 A=4s-p>0,\qquad j=4p-s,
\]
so the mixed-cone first row is (−A,j). The next second row is (−B,j') with
\[
 B=s+hA,\quad j'=p+h j.
\]
Saturation of the two exceptional-axis widths at e_1 means the next two rows are (−A,j+4A),(−B,j'+4B), because the four roots require width at least four times the negative valuation. Consequently the four clockwise matrices in this half-circle are
\[
 A_0=\begin{pmatrix}p&-s\\-s&p\end{pmatrix},\quad
 A_1=\begin{pmatrix}-A&j\\-s&p\end{pmatrix},\quad
 A_2=\begin{pmatrix}-A&j\\-B&j'\end{pmatrix},\quad
 A_3=\begin{pmatrix}-A&j+4A\\-B&j'+4B\end{pmatrix}.
\]
The negative diagonal (−1,−1) is fixed as a ray, so the row sums of A_3 agree. This yields
\[
 h=\frac{8s}{p+11s},\qquad \ell=p+11s,\qquad
 \Delta=B-A=\frac{c}{\ell}>0,
\tag{5}
\]
where ℓ is the common row sum. These formulas describe this restricted minimal-bend model exactly.

### A tropical example that passes the width tests
Take p=26,s=13. Then the matrices are
\[
\begin{pmatrix}26&-13\\-13&26\end{pmatrix},
\begin{pmatrix}-26&91\\-13&26\end{pmatrix},
\begin{pmatrix}-26&91\\-29&82\end{pmatrix},
\begin{pmatrix}-26&195\\-29&198\end{pmatrix}.
\]
They all have determinant 507. Their break rays on this half-circle, in order, are (2,1),(7,2),(1,0),(−1,−1). At the negative diagonal continue by conjugate reflection S A_3 S with S the coordinate swap, then reflect the other matrices/rays.

The row jumps are nonnegative integer multiples of the clockwise crossing normal (−w_2,w_1). Thus the resulting piecewise linear pair is concave in both coordinates and is representable by minimum supports of integer Laurent polynomials. Its circle direction map has degree one and respects the specified quadrant order. The induced piecewise linear function for W',
\[
 F_W=\min(0,4F_1,4F_2)-F_1-F_2,
\]
also satisfies the same concavity tests. At e_1 its width is 244=4·61, in addition to the X',Y' saturated widths 104=4·26 and 116=4·29. Thus the currently derived numerical quadrant, width, determinant and initial-factor **width** tests alone are insufficient to exclude all higher-degree candidate data.

This is just a tropical candidate, not a self-map. We next show why it and its scalings fail the stricter coefficient test.

## 4. Exact coefficient equations for the minimal-bend pattern
Write κ∈F* for the coefficient of the minimizing X' monomial in the positive-sector A_0 piece. Its conjugate σ(κ) is the Y' coefficient. At the full quartic +X-axis bend, the initial form of X' divides the binomial q−β(in Y')⁴ and has the full binomial width; the other factor is a monomial. Therefore the new X' endpoint coefficient is
\[
 C=-(\beta/q)\,\kappa\,\sigma(\kappa)^4.
\tag{6}
\]
It remains the X' coefficient in A_2 (the next bend changes only Y'). Write D∈F* for the Y' endpoint coefficient of A_2.

At the source X-axis with leading valuations −A,−B, saturation of the exceptional widths means that the leading Laurent coefficient polynomials have precisely the forms
\[
 C Y^j (1-\beta Y^4/q)^A,\qquad
 D Y^{j'} (1-\beta Y^4/q)^B.
\tag{7}
\]
Indeed the four exceptional roots must each vanish at order at least A or B, and the corresponding minimal-to-maximal exponent widths are exactly 4A or 4B. Their root factors exhaust these widths, so no additional nonzero root factor is possible. Thus the endpoint coefficients in A_3 are C(-β/q)^A,D(-β/q)^B.

At the negative diagonal the leading coordinate valuations are equal (−ℓ,−ℓ). The residue monomial identity, now along infinity, forces their leading coefficient polynomials to differ by a monomial factor. Their endpoint ratios must coincide. Since their reflected endpoint coefficients are the conjugates of the opposite ones, this gives
\[
 N(D)=N(C)N(\beta/q)^{A-B},
\qquad N(C)=N(\kappa)^5N(\beta/q),
\tag{8}
\]
where N denotes norm from F to Q. Here there are, by the minimal-pattern assumption, no intervening bends between A_3 and the negative diagonal; otherwise the coefficients in this identity would not be the coefficients from (7).

Now restrict the map to any exceptional line X=0,Y=Y_0 with βY_0⁴=q. In its affine parameter W, the image coordinate polynomials have exact degrees A,B, with leading coefficients
\[
 K_X=C q^{-A}Y_0^{j+A},\qquad
 K_Y=D q^{-B}Y_0^{j'+B}.
\]
This follows from (7) and \,((1−βY⁴/q)/X)|_{E_X}=Y_0W/q. The top powers W^A,W^B cannot cancel against the contributions of higher X exponents, whose W-degrees are smaller, by the same local leading-coefficient argument as before.

The two image polynomials have no common root because the target equation has q≠0. The equation X'Y'W'=q−αX'^4−βY'^4 gives the exact resultant identity
\[
 K_X^{4B}(q/\beta)^A=K_Y^{4A}(q/\alpha)^B.
\]
Since Bj−Aj'=c, substitution and Y_0⁴=q/β yield
\[
 \left(\frac{C^B}{D^A}\right)^4
 =(q/\beta)^{\Delta-c}(\beta/\alpha)^B.
\tag{9}
\]
This equality is in the quadratic field F itself, despite using a line over a larger field.

Put t_0=β/q. Its norm is 9/(512q²), and write ν=v_2(N(t_0)), an odd integer. Taking norm valuations in (9) gives c≡Δ (mod 4). Dividing (9) by the resulting fourth power of t_0 shows that (β/α)^B must be a fourth power in F. Since β/α=(1+√2)^2 has no fourth root in F by norm, B must be even (otherwise a fourth root would give a square root of 1+√2).

Combining the norms of (8) and (9), we obtain
\[
 N(\kappa)^{20\Delta} =N(t_0)^{c-(4A+5)\Delta}.
\]
Using (5) and ℓ−4A−5=5(p−s−1), this simplifies at the 2-adic valuation to
\[
 4v_2(N(\kappa))=\nu(p-s-1).
\tag{10}
\]
Consequently p−s≡1 (mod 4) is necessary, together with B even and c≡Δ (mod 4).

### Elimination of the scaled p:s=2:1 pattern
For the tropical example above and any positive integral scaling of its matrices, p=26m,s=13m, A=26m, B=29m, c=507m², for positive integer m. Condition (10) requires 13m≡1 (mod 4), hence m≡1 (mod 4). But B even requires m even. Contradiction. Therefore none of these tropical candidate matrices can arise from a regular Q-self-map under the stated minimal-bend and saturation assumptions.

More generally any integer matrix pattern with p=2s uses h=8/13, so integrality of A_2 requires 13|s; it is exactly one of the scaled patterns just excluded.

## 5. Why these tests are still not sufficient
Consider p=15,s=10. Then c=125, Δ=1, ℓ=125, A=25, B=26; the four matrices are
\[
\begin{pmatrix}15&-10\\-10&15\end{pmatrix},
\begin{pmatrix}-25&50\\-10&15\end{pmatrix},
\begin{pmatrix}-25&50\\-26&47\end{pmatrix},
\begin{pmatrix}-25&150\\-26&151\end{pmatrix}.
\]
Their clockwise break rays are (3,2),(2,1),(1,0),(−1,−1). They pass the same determinant, concavity, quadrant and saturation checks. The W' width at e_1 is 212=4·53. They also satisfy p−s≡1 mod4, B even, c≡Δ mod4.

Even the scalar equations (6),(8),(9) can be satisfied for q=1. Put U=1+√2, π=3√2/32, so β=πU, α=π/U. Choose
\[
 \kappa=\pi U^{44},\qquad C=-\pi^6 U^{-131},\qquad
 D=\pi^5 U^{-138}.
\]
Since σπ=−π and σU=−1/U, equation (6) holds. Norms N(U)=−1 and N(π)<0 show N(D)=N(C)/N(β), as required with Δ=1. Also
\[
 (C^{26}/D^{25})^4=\pi^{124}U^{176}
 =\beta^{124}(\beta/\alpha)^{26},
\]
which is precisely (9). The two examples demonstrate the distinction between tropical width tests, leading scalar compatibility and the full Laurent-polynomial identity. We have not constructed image polynomials on the entire surface or even on the exceptional affine lines for the p=15,s=10 candidate.

## 6. Exact replay
The following checks both tropical matrix patterns, including concavity of the induced W-coordinate minimum form, saturation and coefficient congruences. Scalar compatibility for the second example is checked by exact exponent arithmetic, not floating-point evaluation of large units.

```python
import sympy as S
from math import gcd
R=S.Matrix([[0,1],[1,0]])
def prim(x,y):
    g=gcd(abs(int(x)),abs(int(y)))
    return S.Matrix([int(x)//g,int(y)//g])
def jump(P,Q,w):
    normal=S.Matrix([-w[1],w[0]])
    for i in range(P.rows):
        d=(Q-P)[i,:].T
        assert S.Matrix.hstack(d,normal).det()==0
        assert d.dot(normal)>=0
def test(p,s):
    c=p*p-s*s;A=4*s-p;j=4*p-s
    h=S.Rational(8*s,p+11*s);B=s+h*A;jp=p+h*j
    T0=S.Matrix([[p,-s],[-s,p]])
    T1=S.Matrix([[-A,j],[-s,p]])
    T2=S.Matrix([[-A,j],[-B,jp]])
    T3=S.Matrix([[-A,j+4*A],[-B,jp+4*B]])
    Ts=[T0,T1,T2,T3,R*T3*R]
    assert all(v.is_Integer for T in Ts for v in T)
    assert all(T.det()==c for T in Ts)
    rays=[prim(p,s),prim(j,A),S.Matrix([1,0]),S.Matrix([-1,-1])]
    for i,w in enumerate(rays):
        jump(Ts[i],Ts[i+1],w)
    assert (T1*rays[0])[0]>0 and (T1*rays[0])[1]==0
    assert (T2*rays[1])[0]==0 and (T2*rays[1])[1]<0
    assert all(v<0 for v in T2*rays[2])
    assert T3*rays[3]==S.Matrix([-p-11*s,-p-11*s])
    H0=-T0[0,:]-T0[1,:]
    H1=3*T1[1,:]-T1[0,:]
    H2=3*T2[1,:]-T2[0,:]
    H3=3*T3[1,:]-T3[0,:]
    H4=3*Ts[4][0,:]-Ts[4][1,:]
    Hs=[H0,H1,H2,H3,H4]
    for i,w in enumerate(rays):
        jump(Hs[i],Hs[i+1],w)
    assert T3[0,1]-T2[0,1]==4*A
    assert T3[1,1]-T2[1,1]==4*B
    assert H3[0,1]-H2[0,1]==4*(3*B-A)
    assert B-A==S.Rational(c,p+11*s)
    return A,B,c
assert test(26,13)==(26,29,507)
A,B,c=test(15,10);assert (A,B,c)==(25,26,125)
assert (15-10)%4==1 and B%2==0 and (B-A-c)%4==0
# Exponents of (pi,U) and external sign for q=1.
# k=pi U^44, sigma(k)= -pi U^-44, beta=pi U.
C=(-1,6,-131);D=(1,5,-138)
assert C==(-1,1+1+4,1+44-4*44)  # -beta*k*sigma(k)^4
# Norm relation: N(pi)<0, N(U)=-1, N(beta)=-N(pi).
assert C[1]-1==D[1]
assert (C[1]+C[2])%2==(D[1]+D[2])%2
# (C^B/D^A)^4 = beta^(c-Delta)*(beta/alpha)^B.
Delta=B-A
assert 4*(B*C[1]-A*D[1])==c-Delta
assert 4*(B*C[2]-A*D[2])==c-Delta+2*B
print("PASS both exact tropical tests and second-pattern scalar compatibility")
```

## RIP-13 continuation
Evidence gate: either derive a universal coefficient obstruction covering additional bend patterns and all leading coefficients, or construct a fully regular degree-greater-than-one self-map. Next executable action: test stronger global algebraic restrictions beyond leading coefficients, beginning with the exceptional affine-line image polynomials of degrees 25 and 26 required by the scalar-compatible p=15,s=10 pattern. Their divisibility, coprimality, immersion and parametrization impose simultaneous identities that are not captured by the resultant alone.

Can an exceptional affine line admit the required coprime polynomial image pair of degrees 25 and 26 satisfying the quartic divisibility and immersion conditions over the center field, or does its full polynomial structure give a stronger obstruction?
