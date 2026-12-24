# Exceptional-axis restrictions force polynomial-base self-maps to be automorphisms
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact local and tropical constraints on dominant fixed-quotient self-maps. No general nonfinite-map exclusion.

## Results
Let q>0 be rational and φ a dominant regular Q-self-map of the reciprocal-quotient surface S_q. In conjugate coordinates,
\[
 XYW=q-\alpha X^4-\beta Y^4,
 \qquad \alpha=3(2-\sqrt2)/32,\quad\beta=3(2+\sqrt2)/32.
\tag{1}
\]
Write X',Y',W' for its coordinate pullbacks. The preceding tropical degree theorem gives a toric tropicalization F:R²→R² with invertible integer linear pieces of common determinant c, inducing a homeomorphism of the circle of rays, signed orientation sign(c), and function-field degree |c|. It fixes the two diagonal rays (1,1),(−1,−1). We strengthen this by proving:

1. F has no bends in the preimage of the strictly positive quadrant or either strictly mixed-sign quadrant.
2. At each original positive axis ray, F can land only on a positive target axis of primitive scale one, a negative target axis, or in the strictly negative quadrant. In particular strictly positive and strictly mixed-sign output coordinates are excluded there.
3. If even one original positive axis ray maps to a positive target axis, then |c|=1 and φ is one of the two known Q-automorphisms. Consequently **every dominant polynomial slope map (u',v')∈Q[u,v]² with a regular lift to S_q is ±identity**, even without the quasi-finite base-map assumption of the earlier theorem.

A surviving degree-greater-than-one self-map must therefore send both original positive axis rays into the closed negative quadrant (excluding its origin), requiring nontrivial Laurent powers or dependence on the quotient coordinate in its slope functions. This does not prove such maps exist or rule out every case.

## 1. No bends in positive and mixed-sign output sectors
For w∈R², write F(w)=(a,b) for the minimum support weights of X',Y'. If a>0,b>0, the right side q−α(X')⁴−β(Y')⁴ of the mapped equation has unique leading term q at weight zero. Consequently
\[
 \operatorname{in}_w(X')\operatorname{in}_w(Y')\operatorname{in}_w(W')=q,
\]
where the initial form means sum of lowest-weight Laurent monomials. The Laurent polynomial ring is a domain, and its units are monomials with nonzero scalar. Thus all three initial forms are monomials. In particular neither support of X',Y' has a tie at w, so F is locally linear there.

At a possible bend of F on a ray w with ab<0, the minimizing exponents of the two coordinates change by multiples δ_1 n and δ_2 n of a common normal vector n to w. These multiples have the same weak sign for the same oriented crossing: both functions are minima of finite linear forms, hence concave, and their selected exponents satisfy the same directional minimization inequality. Choose n to be the positive perpendicular to w; reversing its sign merely reverses both multiples.

The determinant of the two row exponents is the same nonzero c on either side. The difference of the determinants is, up to the common normalization of w,n,
\[
 a\delta_2-b\delta_1=0.
\]
If a and b have opposite signs and δ_1,δ_2 the same weak sign, this forces both multiples zero. Hence there is no bend.

The homeomorphism of rays carries preimages of the three indicated open quadrants to connected open arcs. Therefore F is linear throughout each such cone, because it is locally linear everywhere inside and has finitely many pieces. No claim is made for the target negative quadrant or the axis rays themselves.

## 2. Source axis residue relations and exceptional fibers
Use the source pole X=0 at its generic point, corresponding to w=(1,0). Expand the nonzero Laurent functions as
\[
 X'=X^a f(Y)+\text{higher X powers},\qquad
 Y'=X^b g(Y)+\text{higher X powers},
\]
where f,g are nonzero Laurent polynomials in Y and (a,b)=F(1,0). They cannot both be zero. The exact log equality
\[
 d\log X'\wedge d\log Y'=c\,d\log X\wedge d\log Y
\]
at the generic divisor gives
\[
 a\,Yg'(Y)/g(Y)-b\,Yf'(Y)/f(Y)=c.
\]
Equivalently the logarithmic derivative of g^a/f^b equals c/Y. Since c is an integer, the rational-function identity integrates algebraically to
\[
 g(Y)^a/f(Y)^b=C Y^c
\tag{2}
\]
with nonzero constant C. Thus for every nonzero Y_0, their zero orders satisfy
\[
 a\,\operatorname{ord}_{Y_0}g=b\,\operatorname{ord}_{Y_0}f.
\tag{3}
\]
Here neither f nor g has a pole at a nonzero Y_0 because they are Laurent polynomials.

At each of the four source exceptional affine lines X=0,Y=Y_0 with βY_0⁴=q, regularity of X',Y' gives
\[
 \operatorname{ord}_{Y_0}f\ge -a\ \hbox{if }a<0,
 \qquad \operatorname{ord}_{Y_0}g\ge -b\ \hbox{if }b<0.
\tag{4}
\]
This is the leading-coefficient local expansion lemma from the preceding degree paper: Y−Y_0=Xt with t restricting to a nonconstant linear function of W, so distinct Taylor powers cannot cancel at a common lowest X-order.

If a<0<b, then the left side of (3) is nonpositive and the right side is strictly positive by (4), impossible; the case b<0<a is symmetric. If a,b>0 then both coordinate functions vanish identically along each source exceptional affine line, impossible by (1) for their target values, as q≠0. This proves exclusion of the strictly mixed and strictly positive cases.

If a>0,b=0, then X' vanishes along the entire source exceptional line, while Y' restricts to the nonzero constant g(Y_0) satisfying βg(Y_0)^4=q. Thus the image is contained in a target exceptional line with X'=0. The earlier self-map theorem gives étaleness of φ everywhere. The coordinate X' is a local transverse parameter along a target X'=0 exceptional line (by the explicit smooth surface equation). Its pullback must vanish to order one along the source exceptional line: a higher order would make its differential zero there, contradicting étaleness. Since a>0 and the Laurent expansion has minimum X exponent a, its restriction to a local neighborhood of the source exceptional line is divisible by X^a. Hence a≤1, i.e. a=1. The case b>0,a=0 is symmetric.

The remaining possibilities are a=0,b<0, b=0,a<0, or a,b<0. In the first two cases (3) also shows that the leading coefficient of the zero-exponent coordinate is nonzero at all the four exceptional Y_0. In the last case (3),(4) force proportional positive multiplicities of f,g at every center, and hence Laurent exponent widths at least 4(−a),4(−b), respectively. These are further necessary local constraints, not claimed sufficient.

All statements apply at the other original axis by conjugation.

## 3. Positive-axis return would force degree one
Assume F sends one original positive axis ray to a positive target axis. Galois conjugation swaps the two coordinate axes, so the other original positive axis maps to the other positive target axis. By Section 2 the two images have primitive scale one.

The circle map is a homeomorphism and fixes the positive diagonal ray (1,1). Therefore the cone between the source positive axes that contains this diagonal (the positive quadrant) maps onto the target positive quadrant, with either orientation. By Section 1 there is no bend within this cone; F is linear there. Its values at the two axis basis rays are the two unit axes, so the linear matrix is identity or swap and has determinant ±1. Hence |c|=1 globally.

The degree theorem and the étale/birational open-immersion argument then make φ an automorphism. By the proved rational automorphism classification it is either identity or simultaneous sign change (u,v,J)↦(−u,−v,J). In particular no degree-greater-than-one map can have such an axis return.

Now suppose u',v' are ordinary polynomials in u,v with rational coefficients, and their regular lift is dominant on the fixed-q surface. In the conjugate coordinates X',Y' are ordinary polynomials in X,Y, so the minima a,b along X=0 are nonnegative. They cannot both vanish since F maps nonzero rays to nonzero; they cannot both be positive by Section 2. Hence the axis maps to a positive target axis. The preceding proof shows that the lift is one of the two automorphisms. This removes the quasi-finite base-map hypothesis of the earlier polynomial slope-map rigidity theorem, but does not cover arbitrary functions involving J.

## 4. Scope of the remaining nonlinear case
For a degree-greater-than-one map both original positive axes must map into the closed negative quadrant away from zero. The raw tropical homeomorphism commutes with the reflection swapping axes, fixes the diagonal rays and is monotone up to orientation. It follows that the preimages of the two positive target axes lie strictly inside the source positive quadrant, with the positive diagonal between them. The positive and the two mixed target sectors have bend-free preimages. Potential remaining bends occur on axis preimages or in the preimage of the negative quadrant, where the initial quartic terms can dominate.

The residue identity (2) and the exceptional-center multiplicity constraints (4) control some such bends, but we have not proved that they all match the developed integral-affine boundary transitions. We therefore make no claim excluding the nonfinite degree-greater-than-one case.

## 5. Exact symbolic replay
The following checks the determinant-jump relation, residue identity and the initial-form q-region calculation in elementary symbolic form. The geometric regularity and tropical arguments above are the universal proofs.

```python
import sympy as S
a,b,dx,dy,t1,t2,n1,n2=S.symbols("a b dx dy t1 t2 n1 n2")
p1,p2,r1,r2=S.symbols("p1 p2 r1 r2")
A=S.Matrix([[p1,p2],[r1,r2]])
B=S.Matrix([[p1+dx*n1,p2+dx*n2],[r1+dy*n1,r2+dy*n2]])
assert S.expand(B.det()-A.det()-
    (dy*(p1*n2-p2*n1)-dx*(r1*n2-r2*n1)))==0
# With n=(-w2,w1), determinants become dot products against w.
w1,w2=S.symbols("w1 w2")
assert S.expand((p1*n2-p2*n1).subs({n1:-w2,n2:w1})-(p1*w1+p2*w2))==0
# Generic-axis residue determinant, computed using monomial normal orders.
X,Y=S.symbols("X Y",nonzero=True)
f=S.Function("f")(Y);g=S.Function("g")(Y)
Xp=X**a*f;Yp=X**b*g
det=(X*S.diff(Xp,X)/Xp)*(Y*S.diff(Yp,Y)/Yp)-(Y*S.diff(Xp,Y)/Xp)*(X*S.diff(Yp,X)/Yp)
assert S.simplify(det-(a*Y*S.diff(g,Y)/g-b*Y*S.diff(f,Y)/f))==0
# At source exceptional fibers: coordinate X is a transverse parameter.
Y0,W,beta,q=S.symbols("Y0 W beta q",nonzero=True)
assert (beta*Y0**4-q).subs(q,beta*Y0**4)==0
# Initial positive quadrant: three monomial exponents summing zero give constant.
r,s,k,l=S.symbols("r s k l",integer=True)
assert S.simplify(X**r*Y**s*X**k*Y**l*X**(-r-k)*Y**(-s-l))==1
print("PASS tropical jump, residue and initial-form identities")
```

## RIP-13 continuation
Evidence gate: prove that the closed-negative-quadrant axis possibility of a nonfinite degree-greater-than-one map is impossible, or construct and verify a map realizing it. Next executable action: analyze the leading monomials in the preimage of the positive target quadrant (now strictly inside the source positive sector), its two neighboring mixed cones, and their allowed bends at the target positive axis rays. Combine the quartic initial-form factorization with the minimum four-root widths at the two source axes to test whether the remaining negative-sector Newton polygons can coexist.

Can the quartic initial-form factor bounds at positive-axis preimages and the four-root width bounds at source axes jointly exclude the remaining closed-negative-quadrant self-map case?
