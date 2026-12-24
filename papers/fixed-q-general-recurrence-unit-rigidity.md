# Arbitrary-order recurrence rigidity: only simple algebraic-unit spectra can survive
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact partial extension of the fixed-quotient recurrence obstruction. No claim excluding all arbitrary-order recurrences or proving global finiteness.

## Results
Let fixed q>0 and let u_n,v_n be integer linear recurrence sequences of arbitrary finite orders (rational constant-coefficient recurrences). Suppose that at every sufficiently large index,
\[
 v_n>0,\quad v_n\le u_n<2v_n,\quad
 L_n=4u_nv_n-u_n^2-2v_n^2\mid6u_nv_n^3-q.
\tag{1}
\]
Then, on their exponential-polynomial tails, **every nonzero characteristic base actually occurring in u_n or v_n is an algebraic unit, and every associated coefficient polynomial has degree zero**. The same holds for the quotient sequence J_n=(6u_nv_n³−q)/L_n.

There is also a Galois restriction: after taking a subsequence annihilating all root-of-unity torsion, a nontrivial quadratic character component of the slope-base group is impossible unless its quadratic field is Q(√2). In particular no unbounded sequence as in (1) can have all its nonzero bases in a multiquadratic number field (including rational or quadratic fields). A surviving arbitrary-order sequence would have to be a simple exponential sequence of algebraic units with more complicated Galois structure.

These are restrictions on recurrence spectra and on a class of potential infinite families. They do not exclude all simple-unit recurrences with higher-degree base fields, nonlinear recurrences, or sequences satisfying the congruence only on isolated indices.

## 1. Exponential polynomial identity
The polynomials in the integer recurrence sequences u_n,v_n that occur in (1) are themselves rational-generating-function sequences. Since L_n>0 and J_n is integral on a tail, van der Poorten's classical Hadamard quotient theorem gives a rational generating function for J_n as well.

After dropping a finite initial segment, write each of u_n,v_n,J_n as a finite sum of terms P_γ(n)γ^n over distinct nonzero algebraic bases γ. The powers with possible zero roots only affect a finite initial segment.

All these bases are algebraic integers. Here is a short proof applicable to every integer-valued rational recurrence. Its rational generating function A(t)=P(t)/Q(t) in reduced form has Taylor coefficients in Z after discarding a finite initial segment. In the completion at any finite place of a number field containing a root of Q, this Taylor series converges for |t|<1, because its coefficients have absolute value ≤1. If a pole t=1/γ lay in that disk, the formal identity Q(t)A(t)=P(t) would hold by convergence there, forcing P(1/γ)=0 despite coprimality. Thus at every finite place |γ|≤1, which is exactly algebraic integrality.

Choose a finite normal extension K/Q containing all bases and coefficient polynomials. Their representations are Galois equivariant: if σ∈Gal(K/Q), uniqueness of exponential-polynomial representation of a sequence implies that its support is carried to itself and P_{σγ}=σ(P_γ). The uniqueness follows from the distinct poles of their rational generating functions, or independence of sequences n^j γ^n.

Let Γ be the finitely generated multiplicative group of all the nonzero bases. Pass to residue subsequences modulo an integer annihilating its finite torsion subgroup. We prove the restrictions on each such subsequence, which still satisfies (1). The resulting group of bases is torsion-free and Galois stable. Independence of exponential polynomials identifies the abstract Laurent group algebra K[n][Γ] with a subring of tail sequences. In it the exact identity is
\[
 (4uv-u^2-2v^2)J=6uv^3-q.
\tag{2}
\]
Here u,v,J denote the corresponding finite group-algebra expressions, whose coefficient polynomials in n lie in K.

## 2. A polynomial-specialization obstruction
We will use the following earlier resultant result in a slightly more general form:

**Lemma.** There are no u(x),v(x),J(x)∈Q[x], with u or v nonconstant and q≠0 a fixed positive rational number, satisfying (2) as a polynomial identity.

For completeness this version does not need a real slope interval or equal degrees. Put F=Q(√2), λ=2+√2, λ'=2−√2, and g=u−λv, gbar=u−λ'v. With m=max(deg u,deg v)>0, both g,gbar have degree m: rational leading coefficients cannot cancel against irrational λ or λ'. They have no common root because (2) would force q=0 there. Each root ξ of g satisfies v(ξ)^4=c=q/(6λ), and gbar(ξ)=2√2 v(ξ). If k is the leading coefficient of g and σ denotes conjugation of F, the resultant satisfies
\[
 \operatorname{Res}(g,\bar g)^4=k^{4m}(2\sqrt2)^{4m}c^m.
\]
Its fourth power is σ-invariant by the resultant exchange identity. Taking the ratio with its conjugate and using positivity yields (k/σk)^4=λ/λ'=(1+√2)^2. Hence (k/σk)^2=1+√2, impossible by field norms (one versus minus one). This proves the lemma.

## 3. Nonunit bases are impossible
Suppose a base γ occurring in u or v on one torsion-free subsequence is not an algebraic unit. Since it is an algebraic integer, its norm from K to Q has absolute value greater than one. Choose a rational prime p dividing this norm and define the additive homomorphism
\[
 h(\alpha)=\operatorname{ord}_p(N_{K/\mathbb Q}\alpha),\qquad \alpha\in\Gamma.
\]
This is Galois invariant, is nonnegative on every actually occurring base of u,v,J (all algebraic integers), and is strictly positive on the chosen γ.

For integers a≥0 and b, apply the specialization homomorphism
\[
 n\mapsto b,\qquad \alpha\mapsto\alpha^a x^{h(\alpha)}
\]
to the group algebra identity (2). Its images U,V,\widehat J are polynomials in x, because the exponents on all actually occurring bases are nonnegative. They have rational coefficients: Galois conjugation permutes the bases and coefficient polynomials, and h is Galois invariant, so it fixes every specialized coefficient.

Choose b such that the coefficient of γ in its slope sequence is nonzero. Within its positive h-exponent group, the resulting coefficient of x^{h(γ)} is a finite sum of distinct powers α^a with fixed coefficients not all zero. By their independence (a Vandermonde matrix on finitely many distinct nonzero α suffices), some a≥0 gives a nonzero sum. Thus U or V is nonconstant. The specialization respects (2), contradicting the lemma. No nonunit base can occur in a slope sequence.

## 4. Nonconstant coefficient polynomials are impossible
Suppose a coefficient P_γ(n) in u or v is nonconstant. Instead specialize
\[
 n\mapsto x,\qquad \alpha\mapsto\alpha^a
\]
with a a nonnegative integer. This again gives polynomial images of all three sequences with rational coefficients by Galois equivariance. Choosing a by the same independence of distinct powers ensures that the coefficient of some positive power of x in the slope sequence does not vanish. This contradicts the lemma.

Therefore on every torsion-free residue subsequence, u,v have only unit bases and constant coefficients. We also prove this for J there. Let Γ_0 be the subgroup generated by bases of u,v. Decompose J in (2) into cosets of Γ_0. Multiplication by the nonzero L preserves cosets, and the group algebra is a domain since Γ is torsion-free. Since the right side of (2) lies in the identity coset, the other components of J vanish. Thus all its bases lie in Γ_0 and are algebraic units. In the polynomial variable n, L and the right side have degree zero. The domain degree rule then forces J to have degree zero in n as well.

These restrictions also hold on the original exponential-polynomial tails before the residue restriction. Indeed if bases collide after raising them to a fixed torsion-annihilating power N, their ratios are distinct N-th roots of unity ζ_i. In a collision class with representative γ, the coefficient of (γ^N)^k on residue r is γ^rΣ_i ζ_i^r P_i(Nk+r). A nonzero highest-degree coefficient cannot cancel for all r=0,...,N−1, by independence of the distinct characters ζ_i^r. Consequently a nonunit base would survive on some residue (all colliding bases share unit status), and a positive coefficient polynomial degree would also survive on some residue. Both have been excluded. This proves the first main theorem for u,v,J.

## 5. Quadratic-character obstruction
We now use simple unit bases on a torsion-free subsequence. Let G=Gal(K/Q). Suppose there is a homomorphism h:Γ→Z transforming under a nontrivial quadratic character χ:G→{1,−1} according to
\[
 h(\sigma\gamma)=\chi(\sigma)h(\gamma),
\]
and not identically zero on the bases occurring in the slopes. Let E be the quadratic field fixed by ker χ.

Specialize the group algebra by γ↦γ^a z^{h(γ)}. As before choose an integer a≥0 so that a nonzero exponent of at least one slope survives. This gives Laurent polynomials U,V,\widehat J, not both slopes constant. Galois equivariance now gives, for each σ,
\[
 \sigma(U)(z)=U(z^{\chi(\sigma)}),
\]
and the same for V and \widehat J, where σ acts on coefficients. Therefore their coefficients belong to E and its nontrivial conjugation acts by inversion of z. Each nonconstant slope has equal pole orders at zero and infinity, because coefficient conjugation exchanges extremal exponents.

We show that E must equal F=Q(√2). Otherwise E and F are distinct quadratic fields. Work over EF and put g=U−λV and gbar=U−λ'V, with λ,λ' as above. Let r be the maximum pole order of U,V at either end; r≥1 and is the same at both ends. There is no cancellation at either end in g or gbar, because their potential leading ratio belongs to E and λ,λ' do not belong to E.

Thus G_1=z^r g,G_2=z^r gbar are degree-2r polynomials with nonzero constants. Let k,l be the leading and constant coefficients of G_1. At every root ξ of G_1, ξ≠0 and the specialized exact identity (2), with Laurent \widehat J regular at ξ, gives V(ξ)^4=c=q/(6λ). Moreover G_2(ξ)=ξ^r(2√2)V(ξ). The resultant root product therefore gives
\[
 \mathcal R^4:=\operatorname{Res}(G_1,G_2)^4
 =(2\sqrt2)^{8r}c^{2r}(kl)^{4r}.
\tag{4}
\]
The E-conjugation τ extended to EF fixing F sends G_1(z) to z^{2r}G_1(1/z), so τ(k)=l. Hence S=kl lies in F. The F-conjugation σ extended fixing E interchanges G_1,G_2, preserving \(\mathcal R^4\). Applying it to (4) yields
\[
 (S/\sigma(S))^4=(\lambda/\lambda')^2=(1+\sqrt2)^4,
\]
where we use positivity after taking the r-th root. This says S/σ(S)=±(1+√2), impossible by taking norms in F (one versus minus one). Thus a nonzero χ-component of this type cannot occur for E≠F. This proof needs no assumption that the specialized Laurent curves themselves contain admissible integer points.

## 6. Consequence for multiquadratic base fields
Suppose all recurring slope bases lie in a multiquadratic number field E_0/Q. Following the torsion removal, the subgroup Γ_0 they generate is free abelian and its Galois action factors through the elementary abelian 2-group Gal(E_0/Q).

On Γ⊗Q (using additive notation for its exponent lattice), quadratic-character projectors are elementary:
\[
 e_\chi=|G|^{-1}\sum_{\sigma\in G}\chi(\sigma)\sigma.
\]
If a character component is nonzero on the slope-base span, take any rational linear functional nonzero on its projection and compose with e_χ. After clearing denominators this gives a homomorphism h with the sign transformation law of Section 5. The trivial character component is zero on the slope bases because they are algebraic units: the sum of their conjugates in the exponent lattice represents their norm, which is a root of unity and hence zero after torsion removal.

Every rational representation of an elementary abelian 2-group decomposes into these sign components. This follows directly from the character projectors summing to the identity. All nontrivial components except possibly the character belonging to F=Q(√2) are excluded by Section 5. If F is not a subfield of E_0, no components remain and all slope bases are trivial. Otherwise the kernel of the F-character acts trivially on the slope subgroup, and the bases therefore lie in F itself (a torsion-free abelian group injects in its rational exponent span).

The unit group of Q(√2) has rank one after torsion removal. This can be seen elementarily for its ring of integers Z[√2]: after taking a further even subsequence the units are positive with norm one. The smallest norm-one positive unit exceeding one is 3+2√2, because in a+b√2 with a²−2b²=1 and b>0 one has b≥2. Any such unit is a power of the smallest one, by dividing it into the interval [1,3+2√2). Hence the resulting slope sequences are Laurent polynomials in a single exponential base (or constants), since the coefficient polynomials are already constant.

Their image lies on an algebraic curve over algebraic numbers, hence on one over Q for rational orbit points. An unbounded such orbit contradicts the earlier fixed-q curve finiteness theorem. This proves the multiquadratic consequence, including all rational-base and quadratic-base recurrence pairs.

The proof does not exclude higher-dimensional Galois representations of unit groups, and does not treat variable q or congruence only at isolated indices.

## 7. Exact algebraic checks
The proof uses the Hadamard quotient theorem and the previously established curve finiteness theorem, together with linear independence of exponential polynomials and exact Galois specializations. The following symbolic checks verify the basic null/resultant field identities, Vandermonde separation, and the reciprocal Laurent resultant sign rule used above.

```python
import sympy as S
u,v,x=S.symbols("u v x")
r=S.sqrt(2);lam=2+r;lamp=2-r
assert S.expand(4*u*v-u*u-2*v*v+(u-lam*v)*(u-lamp*v))==0
assert S.simplify(lam/lamp-(1+r)**2)==0
assert S.expand((1+r)*(1-r))==-1
a,b,c=S.symbols("a b c")
V=S.Matrix([[1,1,1],[a,b,c],[a*a,b*b,c*c]])
assert S.expand(V.det()-(b-a)*(c-a)*(c-b))==0
P=3*x*x+2*x+1;Q=x*x-4*x+5
Ps=S.expand(x*x*P.subs(x,1/x));Qs=S.expand(x*x*Q.subs(x,1/x))
assert S.resultant(Ps,Qs,x)==S.resultant(P,Q,x)
# Elementary quadratic unit threshold: no b=1 solution, b=2 gives a=3.
assert not S.sqrt(3).is_Integer and 3*3-2*2*2==1
print("PASS field norms, Vandermonde, reciprocal resultant and unit identities")
```

**Classical reference:** A. J. van der Poorten, *p-adic methods in the study of Taylor coefficients of rational functions*, Bulletin of the Australian Mathematical Society, [DOI 10.1017/S0004972700021328](https://doi.org/10.1017/S0004972700021328), Hadamard quotient theorem. We use its established univariate rational-function form.

## RIP-13 continuation
The evidence gate for an unrestricted linear-recurrence obstruction is now the genuinely higher-dimensional algebraic-unit case. Next executable action: examine the Galois unit lattice for nonquadratic character representations and seek a multivariate resultant or specialization argument that cannot be reduced to a quadratic sign-character morphism. In particular test cubic field unit spectra whose standard Galois representation has no sign quotient.

Can simple algebraic-unit recurrence spectra with genuinely higher-dimensional Galois representations satisfy the fixed-q divisibility identity, or can multivariate conjugation and resultant rigidity exclude them too?
