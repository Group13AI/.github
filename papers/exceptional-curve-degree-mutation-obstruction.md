# Exceptional-line polynomial curves: degree-orbit isolation and exact immersion constraints
**Group 13 collective research credit · Working paper · December 24, 2026.** Scoped necessary tests for the remaining minimal tropical candidate. No construction or nonexistence proof for the full degree-(25,26) curve.

## Problem and results
The scalar-compatible minimal-bend tropical candidate with p=15,s=10 would require each source X=0 exceptional affine line to have image coordinate polynomials P(t),Q(t),R(t) of degrees 25,26,53 respectively over its center field
\[
 E=\mathbb Q(\sqrt2,Y_0),\qquad\beta Y_0^4=q,
\]
satisfying
\[
 P Q R=q-\alpha P^4-\beta Q^4,
 \qquad \alpha=3(2-\sqrt2)/32,\ \beta=3(2+\sqrt2)/32.
\tag{1}
\]
The map on the affine line must be an immersion, as the potential ambient self-map is étale. The earlier leading-coefficient/resultant tests are necessary, but do not establish existence of these polynomials.

We obtain two exact partial restrictions:

- A degree-(25,26) solution, if it exists, is a reduced, isolated degree pair under the known coefficient-toggling polynomial curve mutations. It cannot come from an exceptional affine-line seed or any lower-maximum-degree pair by such mutations.
- The ambient log-volume condition gives a bounded-degree Bézout identity for the first normal derivatives. We identify exactly its basic solvability criterion, and derive local root-multiplicity restrictions for immersion. These are additional tests, but the Bézout identity alone is not a contradiction.

The full polynomial coefficient equations remain unresolved.

## 1. Degree mutation invariant and reduction
For a polynomial solution of (1) with P,Q both nonconstant, put m=deg P,n=deg Q. They are coprime because q≠0. The mutation
\[
 P'=(q-\beta Q^4)/P,\qquad Q'=Q,\qquad
 \alpha'=1/(\alpha q^2)
\]
is polynomial by exact divisibility, and extends to the new surface as proved in the earlier quartic mutation theorem. Its new degree is m'=4n−m≥0. The other mutation is symmetric with n'=4m−n. The integer quadratic form
\[
 \mathcal I(m,n)=m^2+n^2-4mn
\]
is preserved by both degree updates, by direct expansion.

If one coordinate in a polynomial solution is a nonzero constant and the other nonconstant, its center condition must hold (otherwise the nonconstant coordinate divides a nonzero constant), and the degree invariant is the square of the positive degree, nonnegative. If one coordinate is identically zero, the other is a center constant. Its first mutation creating a nonconstant coordinate gives a pair with one center constant (the new coordinate is a constant multiple of the exceptional-line parameter polynomial); its invariant is again nonnegative. Mutations staying in the identically-zero center state do not produce a pair of two nonconstant coordinates. Conversely a mutation taking a pair of two nonconstant coordinates to a constant coordinate has m'=0 or n'=0 and therefore nonnegative invariant.

For the candidate degrees (25,26), \(\mathcal I=-1299\), so it cannot be in a mutation orbit of an exceptional-line seed or any pair with nonnegative invariant.

Moreover this degree pair is strictly reduced, because 1/2<m/n<2. Mutating either coordinate first increases the maximum degree strictly: the new coordinate degree is larger than the unchanged one and both previous degrees. Thereafter any reduced alternating word updates the smaller degree s using the larger degree M, giving 4M−s>3M. Thus the maximum degree increases strictly at every step away from a reduced pair. Since each mutation is involutive including its coefficient state, adjacent equal mutations cancel. Therefore no different point in this mutation orbit can have maximum degree below 26. In particular a potential curve of degrees 25,26 requires a new reduced polynomial seed rather than a mutation of a lower-degree curve. This statement is about the known mutation orbit only, not a classification of all polynomial curves.

## 2. Field resultant and the even-degree necessary condition
For any coprime nonconstant P,Q in (1), let k,l be their respective leading coefficients and m,n their degrees. Comparing the two ordinary resultant root products gives
\[
 (k^n/l^m)^4=(q/\alpha)^n/(q/\beta)^m.
\tag{2}
\]
The source center field E is a real pure quartic extension of F=Q(√2), because the positive constant q/β has nonsquare field norm and its fourth-root binomial is irreducible by the elementary quadratic-factor argument. Choose the real fourth root Y_0. The extension E/F is not Galois (it is real and omits the imaginary conjugate of Y_0), so its only quadratic subfield over F is F(Y_0²): two distinct quadratic subfields would make the degree-four extension biquadratic and Galois.

The number U=1+√2 is not a square in F since its norm is −1. Nor is it a square in E. If its square root belonged to E, the resulting quadratic extension over F would have to equal F(Y_0²), requiring U/(q/β) to be a square in F. But that ratio has negative norm, again impossible. Now
\[
 q/\alpha=(q/\beta)U^2=Y_0^4U^2.
\]
It is a square but not a fourth power in E. From (2), n must be even. In our case n=26 passes this restriction. The earlier minimal-bend note verifies that even the prescribed leading scalar equations are compatible for q=1 in the p=15,s=10 candidate, so this test does not exclude it.

## 3. Ambient immersion: first normal derivative identity
Suppose the image (P(t),Q(t),R(t)) is obtained by an étale self-map restricted to the source exceptional line X=0,Y=Y_0, with t=W its affine parameter. The source surface has local coordinates X,W there, and its regular form is
\[
 \omega=-\frac{dX\wedge dW}{XW+4\beta Y^3}.
\]
Let A(t),B(t) be respectively the first normal derivatives of X',Y' in X at X=0. The log-volume identity φ*ω=cω, at the generic point where P,Q are nonzero, yields the necessary polynomial identity
\[
 A Q'-B P'=-\frac{c}{4\beta Y_0^3}P Q.
\tag{3}
\]

For the saturated tropical valuations a=−25,b=−26, the Laurent expansions in X show deg A≤26, deg B≤27. Here is the precise degree argument. In the formal expansion of Y about X=0 with W=t, each coefficient of X^k has polynomial degree at most k in t. Inductively expand βY⁴=q−XYt−αX⁴, solve linearly for the k-th coefficient via the nonzero constant 4βY_0³, and use the lower-degree bound on each product of prior coefficients. The same degree bound holds for Taylor expansions of any Laurent polynomial in Y since Y_0≠0. Thus a term X^i f_i(Y) contributes a polynomial of degree at most 1−i to the first normal derivative, and i≥−25 (respectively −26) gives the stated bound.

Equation (3) implies
\[
 \gcd(P',Q')\mid P Q.
\tag{4}
\]
In fact (4) is already sufficient for solvability of the bounded-degree linear Bézout equation (3), **without** any assertion that its solution extends to an actual surface map. To see this in general degrees m,n>0, set D_0=gcd(P',Q'), p=P'/D_0, r=Q'/D_0, H=C_0PQ/D_0 where C_0 is the nonzero right-side scalar. Since p,r are coprime, choose A_0 of degree less than deg p with A_0 r≡H mod p (or A_0=0 when p is constant), and set B_0=(A_0r−H)/p. If d_0=deg D_0, then deg H=m+n−d_0, deg p=m−1−d_0. The degree of B_0 is at most n+1, and deg A_0≤m+1. This is a solution to A_0Q'−B_0P'=C_0PQ. The same solution space permits changing A_0 by pT and B_0 by rT; the equation remains satisfied. Thus the first normal derivative relation, considered alone, supplies the genuine criterion (4) but cannot be treated as an automatic nonexistence certificate for degrees 25,26.

There is a further local immersion requirement. At a multiple root t_0 of P of multiplicity m_0≥2, relation (1) forces Q(t_0)=Q_0≠0 with βQ_0⁴=q. Put n_0=ord_{t_0}(Q−Q_0). The factorization of Q⁴−Q_0⁴ at this nonzero root gives n_0≥m_0 by divisibility. If n_0≥m_0+2 then (q−\beta Q^4-\alpha P^4) vanishes to order at least m_0+2 (since 4m_0≥m_0+2), so R vanishes to order at least two. Hence P',Q',R' all vanish at t_0, contradicting immersion. Therefore every multiple P-root requires
\[
 m_0\le n_0\le m_0+1.
\]
The analogous statement holds at every multiple Q-root. Away from roots of P Q, immersion is equivalent to the absence of a simultaneous zero of P',Q', since R is a rational function of P,Q there. These give exact local tests additional to the leading scalar conditions. They are not known to exclude the entire degree-(25,26) coefficient system.

## 4. Exact finite equation system for the unresolved candidate
The existence test for the curve alone can be formulated without numerical approximations. In E[t], fix P and Q of degrees 25,26 with the candidate leading coefficients from the earlier scalar test. Impose the vanishing of all coefficients of the remainders
\[
 (q-\beta Q^4)\bmod P,\qquad (q-\alpha P^4)\bmod Q.
\]
There are respectively 25 and 26 remainder coefficients, with polynomial equations after clearing the fixed nonzero leading coefficients. Their common vanishing gives (1) for the polynomial
\[
 R=(q-\alpha P^4-\beta Q^4)/(PQ)
]
because P,Q are coprime (a shared root is incompatible with the two divisibilities). Its degree is 3·26−25=53 since the Q quartic dominates. Immersion is further equivalent to gcd(P',Q',R')=1 over the algebraic closure, and the exact first-normal derivative criterion is (4).

This is a concrete finite algebraic system with a specified field; it has not been solved. Treating just its leading scalar equations, or assuming the image polynomial curve is embedded and applying an embedding theorem, would not be valid. A regular étale surface map may identify two different points of the exceptional line, and no injectivity of the image curve has been proved.

## 5. Exact checks
The replay verifies the mutation degree invariant, degree growth, first-normal local coordinate identities, and the explicit degree count. It is an algebra check of the scoped restrictions, not an enumeration of the unsolved polynomial system.

```python
import sympy as S
m,n=S.symbols("m n",integer=True)
Q=lambda m,n:m*m+n*n-4*m*n
assert S.expand(Q(4*n-m,n)-Q(m,n))==0
assert S.expand(Q(m,4*m-n)-Q(m,n))==0
assert Q(25,26)==-1299
for a,b in [(4*26-25,26),(25,4*25-26)]:
    assert max(a,b)>26
    for _ in range(8):
        if a<b:a=4*b-a;assert a>b
        else:b=4*a-b;assert b>a
    assert Q(a,b)==-1299
X,t,Y,W,alpha,beta=S.symbols("X t Y W alpha beta",nonzero=True)
F=X*Y*W-1+alpha*X**4+beta*Y**4
assert S.cancel((-S.diff(F,W)/S.diff(F,Y))/(X*Y)+1/(X*W+4*beta*Y**3))==0
r=S.sqrt(2);lam=2+r;lamp=2-r
assert S.simplify(lam/lamp-(1+r)**2)==0 and S.expand((1+r)*(1-r))==-1
assert 4*26-25-26==53
print("PASS degree invariant, reduced orbit, normal form and field norm identities")
```

## RIP-13 continuation
Evidence gate: solve the exact degree-(25,26) polynomial divisibility and immersion system over E, find an additional rigorous obstruction to its solutions, or construct a concrete valid curve. Next executable action: investigate whether an integral model of the candidate curve can be normalized by affine reparameterization to good reduction at a useful prime, so that a finite-field impossibility or factor-degree constraint could be lifted without assuming unproved integrality of all coefficients.

Can the prescribed leading coefficients and mutual polynomial divisibility force a good-reduction normalization at a prime where the degree-(25,26) exceptional curve becomes arithmetically impossible?
