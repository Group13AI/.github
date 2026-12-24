# Log-volume and topological rigidity of fixed-quotient regular self-maps
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact restricted obstruction to nonlinear regular self-maps of the dense-collapse surface. No global integral-point finiteness or unrestricted nonlinear recurrence claim.

## Results
For a fixed q>0 the reciprocal quotient surface
\[
 \mathcal S_q:\ (4uv-u^2-2v^2)J=6uv^3-q
\]
is a smooth affine surface. We prove the following additional geometric restrictions:

1. Every dominant regular self-map of \(\mathcal S_q\), over an algebraic closure of Q, is étale and therefore quasi-finite. If it is finite, it must be an automorphism; in particular no dominant finite self-map of degree greater than one exists.
2. The complex surface \(\mathcal S_q(\mathbb C)\) is simply connected, with compactly supported Euler characteristic eight. Hence it has no nontrivial connected finite étale cover.
3. For any integer m≥2 there is no dominant polynomial morphism \(\mathbb A^m\to\mathcal S_q\) over an algebraically closed field of characteristic zero.

These are necessary restrictions on nonlinear algebraic dynamics and polynomial state parametrizations. They do not exclude infinite-order automorphisms, nonfinite étale self-maps, arbitrary arithmetic transformations, or higher-dimensional state recurrences whose map to the surface is not a dominant polynomial morphism from affine space.

## 1. The nowhere-zero log form
Use the conjugate coordinates over Q(√2), as in the earlier surface geometry result:
\[
XYW=q-\alpha X^4-\beta Y^4,
 \qquad \alpha=3(2-\sqrt2)/32,\quad \beta=3(2+\sqrt2)/32.
\tag{1}
\]
The smooth projective compactification Y0 is the blowup of P² at the eight distinct points where XY and q−αX⁴−βY⁴ both vanish. Its boundary D consists of the strict transforms of the two axes and the line at infinity, forming a simple normal crossing triangle. The divisor class K_{Y0}+D is trivial, by the eight-blowup anticanonical calculation established earlier.

The rational differential form
\[
 \omega=\frac{dX}{X}\wedge\frac{dY}{Y}
\tag{2}
\]
is regular and nowhere zero on the affine surface. When XY≠0 this follows from its identification with the torus. On X=0,Y≠0, differentiation of (1) gives
\[
 \omega=-\frac{dX\wedge dW}{XW+4\beta Y^3}.
\]
Here X,W are local coordinates, and the denominator is nonzero along the divisor; the other axis is symmetric.

It is also a global logarithmic two-form on Y0 with boundary D. On the original P², the torus form (2) has simple poles only along the coordinate triangle. Pullback to the blowup preserves simple boundary poles; at each blown-up smooth point of an axis the regularity on the retained exceptional affine line is exactly the local calculation above. At the generic points of all three remaining boundary components the blowup is an isomorphism and the poles remain simple. Consequently \(\omega\) is a nonzero global section of the line bundle K_{Y0}+D. Since this bundle is trivial on a smooth connected projective surface,
\[
 H^0(Y0,K_{Y0}+D)=k\,\omega
\tag{3}
\]
over the algebraically closed base field k.

## 2. Pullback rigidity for dominant regular self-maps
Let φ:S→S be a dominant regular self-map of the affine surface. Regard it as a rational map Y0⇢Y0. At the generic point of each boundary component it extends over the corresponding discrete valuation ring, by properness of the target projective compactification. Thus the rational pullback φ*ω has at most a simple logarithmic pole there, as we now justify.

At the image point in the smooth target, a log two-form is a regular coefficient times a wedge of local regular differentials and logarithmic differentials of local boundary equations (one or two such equations if the image lies on the boundary). Under the morphism from the source discrete valuation ring, each regular function pulls back to an element of that ring. A nonzero boundary equation pulls back to t^m times a unit for a uniformizer t and nonnegative valuation m; its logarithmic differential is m dt/t plus the regular differential of a unit divided by that unit. Hence the pulled-back wedge has only logarithmic poles along the divisor, and any wedge containing two dt/t terms vanishes. Dominance ensures that these pullbacks are not identically zero as rational functions. On the affine interior no pole occurs because φ is regular there.

It follows that φ*ω is a rational section of K_{Y0}+D without poles at any codimension-one point. On a normal smooth projective surface such a section is global. By (3),
\[
 \phi^*\omega=c\,\omega
\tag{4}
\]
for a constant c∈k. Dominance in characteristic zero gives nonzero generic differential determinant (the generically finite extension of function fields is separable), hence c≠0.

Since ω is nowhere zero on the affine surface, (4) says that the determinant of the differential of φ never vanishes. The Jacobian criterion for morphisms between smooth varieties of the same dimension in characteristic zero therefore shows φ is étale everywhere. An étale morphism of finite type has zero-dimensional fibres and is quasi-finite. In particular no dominant regular map can contract a curve or have a ramification divisor in the affine interior.

If φ is finite, it is a finite étale map. The next section proves there are no nontrivial connected finite étale covers of this surface, so such a map has degree one and is an automorphism. Alternatively the Euler-characteristic argument below also establishes its degree one directly.

This does not show a quasi-finite étale self-map must be finite, nor that automorphisms have finite order.

## 3. Simple connectedness and Euler characteristic
Work over the complex numbers. The open subset U={XY≠0} of (1) is isomorphic to (C*)² with coordinates X,Y, as W is uniquely determined. Its complement is eight disjoint smooth affine lines: the four with X=0 and βY⁴=q, W arbitrary, and the four with Y=0 and αX⁴=q, W arbitrary.

The inclusion U→S(C) induces a surjection on fundamental groups. Indeed a loop in the smooth real four-dimensional manifold S(C) can be perturbed, keeping its base point in U, to avoid the finite union of smooth real-codimension-two divisors. Thus π_1(S(C)) is a quotient of π_1(U)=Z².

Take a small transverse disk through a point on a divisor X=0, Y=Y_0≠0. Locally X,W are coordinates, so at fixed W the meridian in the disk has X winding once around zero while Y remains near its nonzero value Y_0 and has winding zero. The meridian lies in U and represents the first generator of Z² up to base-point conjugation; but it contracts in the disk in S(C). The analogous meridian about a Y=0 component kills the second generator. Thus π_1(S(C)) is trivial.

Every connected finite étale cover over C gives a connected finite topological covering of the associated complex manifolds, so it is of degree one by simple connectedness. A connected smooth finite étale cover of degree one is an isomorphism. The same degree conclusion for finite maps over an algebraically closed characteristic-zero field in this setting follows by descent to a finitely generated subfield and embedding it into C; the argument applies after this base change.

For completeness the compactly supported topological Euler characteristic is
\[
\chi_c(S)=\chi_c((\mathbb C^*)^2)+8\chi_c(\mathbb A^1)=0+8=8.
\]
Equivalently the eight blowups increase χ(P²)=3 to eleven, and the removed triangle has Euler characteristic 3·2−3=3. A finite étale self-map of degree d would give χ_c(S)=dχ_c(S), hence d=1. This independently proves the degree assertion.

## 4. No dominant polynomial affine-space parametrization
Suppose ψ:A²→S is a dominant polynomial morphism. Extend it rationally to P²⇢Y0. The same local pullback reasoning as in Section 2 shows that ψ*ω is a global section of the logarithmic canonical line bundle on P² with boundary the line ℓ_∞ at infinity: it is regular on A² and at most logarithmically singular at the generic point of ℓ_∞ by properness and the discrete valuation argument. But
\[
 K_{\mathbb P^2}+\ell_\infty\sim -2H,
 \qquad H^0(\mathbb P^2,\mathcal O(-2))=0.
\]
Thus ψ*ω=0, contradicting dominance in characteristic zero. For any m>2, a dominant polynomial map A^m→S would have rank two differential at some point. Restricting it to a suitable affine two-plane through that point with independent tangent images gives a dominant polynomial map A²→S, already excluded. This proves the third result.

This is compatible with the dominant Laurent-polynomial morphism from the open conjugate torus: its source has additional boundary components and need not extend regularly to affine space.

## 5. Exact checks and geometric dependencies
The following symbolic replay verifies the local logarithmic differential identity and the log-canonical/boundary and Euler arithmetic. The properness, valuation, transversality and étale-cover arguments above supply the universal conclusions; they are not inferred from numerical samples.

```python
import sympy as S
X,Y,W,a,b,q=S.symbols("X Y W a b q")
F=X*Y*W-q+a*X**4+b*Y**4
# On the surface, implicit partial derivative at fixed X:
dYdW=-S.diff(F,W)/S.diff(F,Y)
assert S.cancel(dYdW/(X*Y)+1/(X*W+4*b*Y**3))==0
# Log canonical divisor on the eight-point blowup.
H=S.eye(9)[:,0];E=[S.eye(9)[:,i] for i in range(1,9)]
zero=S.zeros(9,1)
K=-3*H+sum(E,zero)
D=(H-sum(E[:4],zero))+(H-sum(E[4:],zero))+H
assert K+D==zero
# Euler decompositions match.
assert 3+8-(3*2-3)==8
assert (2-2)*(2-2)+8==8
# On A² compactification, log canonical degree is negative.
assert -3+1==-2
print("PASS local form, log canonical and Euler identities")
```

We use standard facts of smooth algebraic geometry (properness valuative criterion, normality and codimension-one extension of sections, Jacobian criterion for étaleness, and finite étale complex topological covers), along with the explicit compactification proved in the preceding surface geometry note. No general theorem about non-density of integral points on log Calabi–Yau surfaces is invoked.

## RIP-13 continuation
Evidence gate for a nonlinear admissible orbit: construct a genuine integer-preserving automorphism or nonfinite étale self-map with unbounded admissible returns, or prove that every relevant such map has finite admissible orbit. Next executable action: study how log-volume-preserving automorphisms act on the anticanonical boundary triangle and its Picard lattice; test whether their possible boundary dynamics reduce to the already excluded quartic mutations, while accounting for nonextendable automorphisms.

Does every regular automorphism of this fixed-q surface defined over Q reduce, after resolving boundary indeterminacy, to arithmetic symmetries and the already excluded quartic exchange dynamics, or are there new admissibility-preserving automorphisms?
