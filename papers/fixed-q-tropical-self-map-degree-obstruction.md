# Tropical circle rigidity and degree formula for dominant fixed-q self-maps
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact necessary conditions on potentially nonfinite étale self-maps. No full self-map classification.

## Results
Fix q>0 rational and let S_q be the affine reciprocal-quotient surface, in conjugate coordinates
\[
XYW=q-\alpha X^4-\beta Y^4,
\qquad \alpha=3(2-\sqrt2)/32,\quad\beta=3(2+\sqrt2)/32.
\]
Suppose φ:S_q→S_q is a dominant regular self-map defined over Q. The previous log-volume theorem gives φ*ω=cω for ω=dlog X∧dlog Y and nonzero constant c. We prove:

1. The tropicalization of the two coordinate functions X',Y' of φ is a homogeneous piecewise-integral-linear map F:R²→R², every maximal linear piece of determinant c. In particular c is a nonzero integer. It induces a homeomorphism of the circle of rays, not a multiple cover.
2. The function-field degree of φ is exactly |c|.
3. The induced ray homeomorphism fixes both Galois-fixed rays (1,1) and (−1,−1) in toric valuation coordinates. A key new auxiliary result is that every nonconstant regular Laurent function on S_q has strictly positive maximum total exponent degree, i.e. a pole at the original line at infinity.
4. If |c|=1, φ is an automorphism and thus equals one of the two Q-automorphisms already classified. Both of those have c=1.

These restrictions hold even for a potentially nonfinite dominant regular self-map. The remaining case |c|≥2 is not excluded. We do not assume that the tropical map is globally linear in the **developed** affine boundary structure; the raw toric piecewise-linear result below is strictly weaker.

## 1. Log Jacobian and tropical circle
Work over an algebraic closure. The open set XY≠0 is isomorphic to the two-dimensional algebraic torus, with W determined by (1). Since X',Y' are regular functions on S_q, their restrictions to this torus are Laurent polynomials. They are nonzero and nonconstant because φ is dominant.

The log-volume equality becomes an exact rational differential identity in X,Y:
\[
d\log X'\wedge d\log Y'=c\,d\log X\wedge d\log Y.
\]
For w∈R² define
\[
 F(w)=\left(\min_{a\in\operatorname{Supp}(X')}a\cdot w,\quad
            \min_{b\in\operatorname{Supp}(Y')}b\cdot w\right).
\tag{2}
\]
It is continuous, positively homogeneous, and piecewise linear with integer matrices. On a generic weight direction both minimizing exponent vectors a,b are unique. Substitute X=t^{w_1},Y=t^{w_2} and let t→0 through positive values. Each logarithmic derivative X∂_X X'/X', Y∂_Y X'/X' tends to the corresponding exponent of a, and analogously for b. Hence every full-dimensional linear piece of F has determinant c, the same nonzero constant. This proves integrality of c and invertibility of all pieces.

Consequently F(w)≠0 for w≠0, including on sector edges by continuity and invertibility of neighboring pieces. The direction map is a local homeomorphism of the circle: each cone maps with orientation equal to sign(c), and the two neighboring angular maps agree at their common ray with the same strict orientation. It is therefore a finite covering of signed degree e≠0.

We now show |e|=1 using the fact that the coordinate functions are Laurent **polynomials**, not merely rational functions. The set of directions with first coordinate F_1(w)≥0 is the intersection on the unit circle of the halfplanes a·w≥0 over the finite support of X'. Since the direction map is onto, F_1 takes both positive and negative values. Its nonnegative set is thus a proper convex cone of nonempty interior; it has no entire line in its interior and has exactly two boundary rays. The exponent 0 cannot occur in the support (otherwise F_1≤0 everywhere). For any interior direction all its dot products with the nonzero support vectors are strictly positive: a zero would define a line crossing the interior of this cone. Thus F_1 vanishes precisely on the two boundary rays. But a covering of absolute degree |e| has exactly 2|e| preimages of the two vertical output rays F_1=0. Hence |e|=1.

## 2. Pole valuations and the degree formula
We identify the generic degree of φ from the same tropical matrices. A normalized divisorial valuation along a pole of ω corresponds to a primitive toric ray w=(i,j) with values w(X)=i,w(Y)=j. Indeed the compactification was obtained from the coordinate triangle by blowing up points away from the nodes. The pole valuations are exactly original boundary divisors and all their corner blowups, as proved in the preceding automorphism paper; corner blowups add adjacent pairs of values. Thus these valuations correspond bijectively to primitive integer rays of R², and at each such valuation the residue field is the usual transcendental field of one monomial of value zero.

Let target and source function fields be related by φ, a finite separable extension of degree d_φ. For a divisorial valuation on either side, the restriction or extension is divisorial, with some ramification index e_r. The local differential-order formula in characteristic zero is
\[
 \operatorname{ord}_{\rm source}(\phi^*\omega)
 =e_r\operatorname{ord}_{\rm target}(\omega)+e_r-1.
\tag{3}
\]
It follows from a uniformizer substitution t'=t^{e_r} times a unit, with nonzero residue derivative for a residue coordinate (the residue extension is separable in characteristic zero). Since φ*ω=cω, formula (3) shows that source poles of order −1 restrict precisely to target poles of order −1, and every extension of a target pole is a source pole.

Choose a primitive rational target direction avoiding the finitely many images of the tropical break rays. Its preimages are rational directions, since the linear pieces have integer invertible matrices. There is exactly one preimage ray because the circle map has absolute degree one. Its valuation gives the unique extension of the chosen target valuation by the preceding pole characterization. On this generic source ray the leading monomial of each of X',Y' is unique (including numerator coefficients), so their leading residues after factoring those monomials are nonzero constants.

Let B be the integer tropical matrix on its cone, and w,w' the primitive source/target ray vectors, with B w=e_r w'. Choose unimodular monomial parameter bases on both sides, with a uniformizer of value one and a residue coordinate of value zero. In these bases the exponent matrix of the leading substitution is triangular with one diagonal entry e_r and the other nonzero integer m. The induced residue map is s'↦C s^m for residue coordinates, since the leading terms of X',Y' are monomials. Consequently the residue field degree is |m|, and
\[
 e_r|m|=|\det B|=|c|.
\]
The standard degree equality for a finite extension at a divisorial DVR says that the sum of ramification indices times residue degrees, over its extensions, equals the function-field degree. For clarity this is the length computation in the finite normalization of a divisorial DVR in the extension; characteristic zero introduces no inseparable residue factor. Here there is exactly one extension, so
\[
 \boxed{d_\phi=|c|.}
\tag{4}
\]

## 3. Regular Laurent functions cannot vanish at original infinity
We prove a useful elementary property of S_q.

**Lemma.** If a nonzero Laurent polynomial f(X,Y) is regular on S_q, and is nonconstant, then its maximum total exponent degree is strictly positive.

Write f=Σ_i X^i f_i(Y), and let a be its minimum X exponent. If a<0, the nonzero leading coefficient f_a(Y) vanishes to order at least −a at **each** of the four nonzero roots Y_0 of βY⁴=q. To verify this, at the generic point of the corresponding exceptional line X=0,Y=Y_0 use
\[
 Y-Y_0=Xt,qquad t\bmod X=-W/(4\beta Y_0^2),
\]
which follows from the surface equation by factoring Y⁴−Y_0⁴. The residue t is a nonconstant linear function of the independent exceptional coordinate W. Taylor-expand each f_i at the nonzero Y_0. Among terms with a fixed total X order i+j, the leading coefficient in the residue field is a polynomial in t with distinct powers j, so nonzero coefficients cannot cancel. Regularity therefore requires every occurring i+j≥0, and in particular f_a has root multiplicity at least −a. Its Laurent exponent span is at least −4a, by multiplying by an appropriate power of Y and counting the four distinct nonzero roots with multiplicities. A symmetric statement holds for the minimum Y exponent b when b<0.

Now suppose the maximum total degree of f were ≤0. If a<0 then the maximum exponent of Y in f_a is at most −a, and its width is at least −4a. Thus the minimum Y exponent b of f satisfies b≤3a<0. Applying the symmetric argument gives a≤3b. Combining, a≤9a, impossible for a<0. Interchanging coordinates also excludes b<0. If a,b≥0 and all total degrees ≤0, f is constant. This proves the lemma.

For the Q-defined map φ, Galois conjugation swaps X,Y and swaps X',Y'. Consequently the two fixed directions of this reflection in toric valuation coordinates are the rays through a=(1,1) and b=(−1,−1), and the circle homeomorphism from Section 1 commutes with the reflection. It permutes those two rays. But F_1(b) and F_2(b) are the negatives of the maximum total degrees of X',Y', strictly negative by the lemma, and they are equal by conjugation. Thus b maps to a positive multiple of itself, not to a. As the circle map is a homeomorphism it then fixes a as well.

This gives genuine valuation information about every dominant regular Q-self-map, without a properness assumption.

## 4. The degree-one case and remaining issue
If |c|=1, equation (4) says φ is birational. The earlier log-volume theorem gives étaleness and hence quasi-finiteness; a quasi-finite birational morphism onto a normal variety is an open immersion by Zariski's Main Theorem. As a self-map of an affine algebraic variety in characteristic zero, an injective endomorphism is surjective by the Ax–Grothendieck theorem. Hence φ is an automorphism. The proved rational automorphism classification gives either id or simultaneous sign change of u,v; both preserve ω exactly, so c=1.

For context, there are smooth affine surfaces of logarithmic Kodaira dimension zero admitting nonfinite étale endomorphisms (Miyanishi, 1985, Examples 1 and 3). Thus log Kodaira dimension zero alone is not a valid properness theorem. We have not excluded a potentially nonfinite map of our particular surface with integer |c|≥2.

A possible next step would be to establish that the raw toric tropical map F is linear in the *developed* integral-affine boundary structure used in the automorphism proof, not simply piecewise linear in the toric coordinates. For a general nonfinite map this would require controlling indeterminacy above smooth boundary points and how the non-toric exceptional curves affect the bends. No such assertion is used in this note.

## 5. Exact checks
This symbolic replay tests the generic logarithmic derivative formula, the residue degree determinant relation, and the algebraic inequality in the infinity lemma. The proofs above are deterministic; this small check is not a search for self-maps.

```python
import sympy as S
X,Y=S.symbols("X Y",nonzero=True)
# A simple log-volume map with non-monomial coordinate on the torus.
f=X*(1+Y);g=Y**3
D=lambda h,z:z*S.diff(h,z)
assert S.cancel((D(f,X)*D(g,Y)-D(f,Y)*D(g,X))/(f*g))==3
# In a monomial parameter basis, the valuation-residue matrix is triangular.
e,m,r=S.symbols("e m r",integer=True)
assert S.det(S.Matrix([[e,0],[r,m]]))==e*m
# Four exceptional centers and leading coefficient factor span condition.
Y0=S.symbols("Y0")
fY=(Y**4-Y0**4)**3/Y**5
num=S.cancel(fY*Y**5)
assert S.degree(num,Y)==12
# If minimum X exponent a<0 and max total degree <=0, b<=3a, then a<=3b is impossible.
a,b=S.symbols("a b",real=True)
# Combining gives 8a>=0, contradicting a<0.
assert S.expand((3*b-a)+3*(3*a-b))==8*a
print("PASS log determinant, valuation degree, Laurent-width identities")
```

**Classical context:** M. Miyanishi, *Étale endomorphisms of algebraic varieties*, Osaka J. Math. 22 (1985), 345–364, [DOI 10.18910/12651](https://doi.org/10.18910/12651), introduction for the injective-endomorphism consequence of Ax's theorem and Examples 1 and 3 for nonfinite étale endomorphisms in logarithmic Kodaira dimension zero. We do not apply a general properness theorem from that work.

## RIP-13 continuation
Evidence gate for the remaining nonfinite-map problem: prove an actual developed-affine no-bend theorem for this surface, or derive an independent numerical/intersection obstruction to integer |c|≥2; otherwise construct an explicit regular map of such degree. Next executable action: examine the two fixed diagonal ray ramification indices, use the residue monomial maps and multiplicities of the four axis centers to constrain the possible tropical bends and exceptional-divisor images.

Can regularity along the eight exceptional affine lines force the tropical self-map to preserve the developed affine structure, thereby excluding every degree greater than one?
