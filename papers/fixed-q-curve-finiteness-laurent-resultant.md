# Every fixed-quotient algebraic curve contains only finitely many admissible slopes
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact application of classical Siegel finiteness and conjugate Laurent resultants. No global finiteness or proof of infinite existence.

## Result
Fix a positive integer reciprocal quotient q. Let u,v be the reduced slope integers of an admissible three-leaf dense-collapse construction with n=2d+1 and remainders (0,0,R;0). They satisfy
\[
 v\le u<2v,\quad v>0,\qquad
 L=4uv-u^2-2v^2\mid6uv^3-q.
\tag{1}
\]
For **every nonzero polynomial P(U,V)∈Q[U,V]**, only finitely many distinct integer pairs u,v obey (1) and P(u,v)=0. In fact the proof needs only the displayed inequalities and congruence, not coprimality or the remaining reconstruction conditions.

Consequently if there are infinitely many admissible reduced-slope pairs for any fixed q, they must be Zariski dense in the slope plane: no polynomial curve, finite union of algebraic curves, rational-function parameterization, or algebraic-curve-bound Pell-style family can contain infinitely many of them. This theorem does not rule out an infinite sequence with no such invariant curve. The fixed-q global existence question remains open.

## 1. Reduce the curve to at most two poles
Assume for contradiction that a nonzero rational polynomial curve contains infinitely many pairs obeying (1). Select an irreducible component over Q containing infinitely many such rational points. It is geometrically irreducible: otherwise rational points lie in intersections of distinct Galois-conjugate components, and these intersections are finite. Remove the finitely many singular points and restrict to L≠0, which holds in the interval v≤u<2v.

Introduce the rational function
\[
 J=(6u v^3-q)/L.
\]
It takes integral values at our points. The graph closure in affine three-space with coordinates u,v,J is an irreducible algebraic curve with the same function field as the chosen slope curve. Apply the classical theorem of Siegel on integral points: infinitely many integral points on an affine curve imply that the smooth projective model has genus zero and at most two geometric points removed at infinity (equivalently, here, at most two points at which any of the three coordinate functions has a pole). This standard consequence is stated, for example, in Zannier (2022), Section 1.2; reference below.

The smooth projective model has a rational point because it has infinitely many rational preimages of nonsingular affine rational points. A genus-zero smooth projective curve over Q with a rational point is Q-isomorphic to P¹ (e.g. Riemann–Roch for the degree-one rational divisor gives a degree-one map). Thus choose a rational coordinate y on this model, so u,v,J are rational functions in Q(y), with a union of at most two geometric poles. The equation
\[
 L J=6uv^3-q
\tag{2}
\]
is an exact rational-function identity.

The distinct integer pairs have unbounded v on some subsequence since v≤u<2v. In particular at least one pole exists and is real: otherwise u,v would be bounded on the compact real projective line. Along a further subsequence the rational parameters approach a real pole, at which u,v both diverge with bounded positive ratio in [1,2]. Their pole orders there are therefore equal and positive.

There are now three cases: one rational pole, two rational poles, or two conjugate real quadratic poles.

## 2. A single pole
A single Galois-invariant pole is rational. Move it to infinity by a rational fractional linear change of coordinate. Then u,v,J are polynomials, so (2) directly gives polynomial divisibility L|6uv³−q. By the bounded slope ratio along our unbounded subsequence, u,v have the same positive degree. The fixed-quotient polynomial resultant obstruction applies without any assumption that the new rational parameter values are integers.

For completeness recall its essential algebra. Put F=Q(√2), λ=2+√2, λ'=2−√2, with σ their conjugation. Then g=u−λv and gbar=u−λ'v have degree m>0, since their leading coefficient ratios would otherwise equal an irrational λ or λ'. For every root ξ of g, divisibility gives v(ξ)^4=c=q/(6λ), and gbar(ξ)=2√2 v(ξ). If k is the leading coefficient of g, the nonzero resultant \(\mathcal R=\operatorname{Res}(g,\bar g)\) obeys
\[
 \mathcal R^4=k^{4m}(2\sqrt2)^{4m}c^m.
\]
Under σ, g and gbar interchange, so σ(\mathcal R⁴)=\mathcal R⁴. It follows by division and positivity that (k/σk)^4=λ/λ'=(1+√2)^2. Hence (k/σk)^2=1+√2. Its field norm would be one on the left and minus one on the right, a contradiction.

## 3. Two rational poles
Move the two rational poles to zero and infinity by a rational fractional linear change of coordinate z. Then u,v,J are Laurent polynomials over Q. Among them there is one with a negative exponent and one with a positive exponent, since both poles belong to the union.

There can be only finitely many rational z at which all three Laurent polynomials take integer values. Here is an elementary valuation proof. Fix one Laurent polynomial with negative lowest exponent. At any prime outside the finite set dividing a numerator or denominator of its nonzero coefficients, the coefficients are p-adic units. If the valuation of z is positive, its lowest-exponent term then has unique minimum valuation, strictly negative, so the polynomial value is not integral. At each of the finitely many exceptional primes, for sufficiently large positive valuation of z, the lowest exponent still gives a unique negative minimum, bounding the valuation above. Apply the symmetric argument to a Laurent polynomial with positive highest exponent for negative valuations of z.

Thus the possible primes dividing the numerator and denominator of reduced rational z belong to a fixed finite set, and all their valuations are bounded. There are only finitely many such z (up to sign), contradiction.

## 4. Two conjugate quadratic poles
The only remaining pole set is a real quadratic conjugate pair α,α'. Let E=Q(α). Choose
\[
 z=(y-\alpha)/(y-\alpha'),
\]
so E-conjugation acts on z by inversion. The coordinate functions are then Laurent polynomials in z over E. At the approached pole, u and v have a common positive pole order r by the slope interval; at its conjugate pole their orders are both r by rationality. Thus each has nonzero extremal coefficients at exponents −r and r.

Work over the real compositum EF with F=Q(√2), and again put g=u−λv, gbar=u−λ'v. Neither has cancellation at the approached pole: its leading ratio is in [1,2], while λ and λ' both lie outside this interval. Neither has cancellation at the other pole either. If E≠F, the leading ratio there lies in E, which intersects F in Q and hence cannot equal λ or λ'. If E=F, the two ratios are conjugate, so cancellation at the other pole would force one of λ or λ' at the approached pole, already excluded.

Therefore G=z^r g and Gbar=z^r gbar are ordinary polynomials of degree 2r, both with nonzero constant terms. Let k,l denote the leading and constant coefficients of G, respectively. At each root ξ of G, we have ξ≠0. Since J is a Laurent polynomial, it has no pole at ξ; equation (2) gives v(ξ)^4=c=q/(6λ) as before. Also
\[
 \bar G(\xi)=\xi^r(2\sqrt2)v(\xi).
\]
The polynomials have no common root. In the root-product resultant formula, the product of all roots of G is l/k because its degree 2r is even. Raising to the fourth power gives
\[
\begin{aligned}
\mathcal R^4&:=\operatorname{Res}(G,\bar G)^4\\
&=k^{8r}(2\sqrt2)^{8r}c^{2r}(l/k)^{4r}
=(2\sqrt2)^{8r}c^{2r}(kl)^{4r}.
\end{aligned}
\tag{3}
\]

We show in both subcases that S=kl belongs to F and the fourth power of this resultant is invariant under an automorphism σ restricting to F-conjugation.

**Distinct fields E≠F.** Since E and F are distinct quadratic fields their compositum has two independent conjugations. Choose σ to fix E and conjugate F; in the z-coordinate it interchanges G,Gbar, so σ(\mathcal R⁴)=\mathcal R⁴ by the resultant sign identity. Choose τ to conjugate E and fix F. Because coefficients of the original functions in y are rational, conjugating their coefficients in the z-coordinate inverts z. Hence τ(G)(z)=z^{2r}G(1/z), implying τ(k)=l. Thus S=kl is fixed by τ and belongs to F.

**Equal fields E=F.** Now coefficient conjugation σ simultaneously swaps λ,λ' and the two poles. Consequently
\[
 \sigma(G)(z)=z^{2r}\bar G(1/z),\qquad
 \sigma(\bar G)(z)=z^{2r}G(1/z).
\]
For ordinary polynomials P,Q of degrees m,n with nonzero leading and constant coefficients, the reciprocal transformation P*(z)=z^mP(1/z), Q*(z)=z^nQ(1/z) changes the resultant by the factor (−1)^{mn}. This follows immediately from the root-difference formula, since all roots are nonzero. Interchanging P,Q also changes the resultant by (−1)^{mn}; the two factors cancel. Therefore σ(\mathcal R)=\mathcal R in this subcase, in particular the fourth power is invariant. Here S=kl lies in F automatically.

In either subcase, apply σ to (3) and divide the two nonzero expressions. Since S,σ(S) are real nonzero, c and σ(c) positive, taking the positive r-th root yields
\[
 (S/\sigma(S))^4=(\sigma(c)/c)^2
 = (\lambda/\lambda')^2=(1+\sqrt2)^4.
\]
Thus S/σ(S)=±(1+√2). Taking the norm from F to Q gives one on the left and minus one on the right. This contradiction excludes the two conjugate pole case and completes the proof.

## 5. Exact algebraic replay
The symbolic replay checks the norm identities and the reciprocal-resultant sign formula for illustrative polynomials. The general proof above uses the exact resultant root formula and does not infer any result from sampling.

```python
import sympy as S
z=S.symbols("z");r=S.sqrt(2);lam=2+r;lamp=2-r
assert S.simplify(lam/lamp-(1+r)**2)==0
assert S.expand((1+r)*(1-r))==-1
# Reciprocal and swap signs checked directly in even and odd degrees.
for P,Q in [(2*z+3,5*z+7),(3*z*z+2*z+1,z*z-4*z+5),
            (2*z**3+z+9,5*z*z-3*z+2)]:
    m=S.degree(P,z);n=S.degree(Q,z)
    Ps=S.Poly(S.cancel(z**m*P.subs(z,1/z)),z).as_expr()
    Qs=S.Poly(S.cancel(z**n*Q.subs(z,1/z)),z).as_expr()
    R=S.resultant(P,Q,z)
    assert S.resultant(Ps,Qs,z)==(-1)**(m*n)*R
    assert S.resultant(Qs,Ps,z)==R
# Exact previously verified q=1 witness does not violate any curve-finiteness claim.
u,v,q=5643,4502,1;L=4*u*v-u*u-2*v*v
assert (6*u*v**3-q)%L==0
print("PASS norm and reciprocal-resultant identities; finite witness")
```

**Classical reference:** U. Zannier, “Integral points on curves (f(X)−f(Y))/(X−Y),” *Mathematische Zeitschrift* 301 (2022), 3609–3616, Section 1.2, [DOI 10.1007/s00209-022-03030-7](https://doi.org/10.1007/s00209-022-03030-7). We use only the standard Siegel consequence of genus zero and at most two geometric points at infinity for a curve with infinitely many integral points, not Zannier's special theorem about polynomial differences.

## RIP-13 continuation
Evidence gate: either produce infinitely many admissible fixed-q pairs with no invariant algebraic curve, or prove that all such pairs lie in a finite union of algebraic curves (or another non-Zariski-dense set). By the present theorem, any latter proof would establish global finiteness for fixed q. Next executable action: analyze the affine surface LJ=6uv³−q and its boundary/divisor structure to seek a Zariski non-density theorem based on integral-point geometry, without assuming an unproved conjecture.

Can the integral points of the fixed-q surface (4uv−u²−2v²)J=6uv³−q be shown to be non-Zariski-dense in the admissible slope sector?
