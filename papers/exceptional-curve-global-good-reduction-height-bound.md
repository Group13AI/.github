# Coprime-degree polynomial curves admit global reduction normalization and effective height bounds
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact root-cluster lemma, global normalization of the degree-(25,26) candidate, and a finite-field consistency witness. No actual characteristic-zero curve or full self-map is claimed.

## Results
For coprime positive degrees m,n and coprime polynomials P,Q over a number field with fixed nonzero leading coefficients, suppose
\[
 P\mid q-\beta Q^4,\qquad Q\mid q-\alpha P^4
\tag{1}
\]
with nonzero constants q,α,β. Then the pair is subject to an exact root-cluster bound at every place. At nonarchimedean places where both leading coefficients and q/α,q/β are units, a single explicit translation makes the roots integral simultaneously at all such places. Archimedean bounds are effective as well. In particular there are only finitely many such pairs over the fixed number field up to translation, for fixed coprime degrees and leading coefficients.

For the q=1, p=15,s=10 minimal-bend candidate (degrees 25,26) we obtain global integral normalization with unit leading coefficients, an explicit finite trace-dual coefficient-search box, and good reduction at **every** finite place. This makes the as-yet unsolved polynomial coefficient problem effectively finite in principle. The bound is very large; no exhaustive characteristic-zero enumeration has been performed.

The simplest reduction obstruction at the prime above two fails: we found and independently replayed a monic coprime pair of degrees 25,26 over F₂ satisfying the necessary reduced divisibilities and the normalized root-sum equality. It is not an immersed characteristic-two curve, nor claimed to lift to the desired characteristic-zero curve.

## 1. Cross-root distance lemma
Let P,Q have degrees m,n with gcd(m,n)=1 and leading coefficients k,l. Their roots are disjoint because of (1) and q≠0. List their roots with multiplicities p_i (1≤i≤m), q_j (1≤j≤n). At each P-root the value Q(p_i) has fourth power q/β, and at each Q-root P(q_j) has fourth power q/α.

For any absolute value on an algebraic closure extending a place of the coefficient field, the row and column products of cross distances are therefore constant:
\[
 \prod_j |p_i-q_j|=|q/\beta|^{1/4}/|l|=R_0^n,
\qquad
 \prod_i |p_i-q_j|=|q/\alpha|^{1/4}/|k|=R_0^m.
\tag{2}
\]
The same positive real R_0 occurs in both equations because multiplying the row products and multiplying the column products give the same total product.

### Nonarchimedean case
Let D be the maximum distance between any two roots in the union (including within each root set). If D>R_0, partition the root multiset into equivalence classes at distance strictly less than D. The ultrametric inequality ensures these are clusters, and all distances between distinct clusters are exactly D. There are at least two clusters.

Take a nonempty proper cluster containing a P-roots and b Q-roots, counting multiplicities. Let I be the sum of log distances of cross pairs inside that cluster, with empty sum zero. Summing the row logarithms in (2) over the a P-roots and the column logarithms over the b Q-roots gives
\[
I+a(n-b)\log D=an\log R_0,
\qquad
I+b(m-a)\log D=bm\log R_0.
\]
Subtracting yields (an−bm)(log D−log R_0)=0. Coprimality of m,n means an=bm only for the full or empty cluster within 0≤a≤m,0≤b≤n. This contradiction proves D≤R_0. As every cross distance is at most R_0 but their row products equal R_0^n, every individual cross distance equals R_0. Thus the diameter is exactly R_0 and all within-set distances are at most R_0.

### Archimedean case
Divide all distances by R_0 (equivalently scale the complex root configuration). The new cross products are one. Put N=m+n, and let D be the normalized diameter. If D≤1 there is nothing to prove. Otherwise join any two roots whose distance is strictly below D/(N−1), and take the graph's connected components. The graph cannot be connected, since a path between diameter endpoints would use at most N−1 edges and have length less than D. Hence there is a nonempty proper cluster; cross-cluster distances lie between D/(N−1) and D.

For a cluster of counts a,b as above, each intercluster log distance differs from log D by an error in [−log(N−1),0]. Summing row and column equations and subtracting shows
\[
 |an-bm|\log D
 \le\max\{a(n-b),b(m-a)\}\log(N-1).
\tag{3}
\]
Indeed the two total errors are both nonpositive, so their difference in absolute value is bounded by the larger of their individual absolute bounds. The nonzero integer an−bm therefore gives, for example, the general bound D≤(N−1)^{mn}.

For consecutive degrees n=m+1 this improves to
\[
 D\le (2m)^m.
\tag{4}
\]
To check the exponent, if b=a the ratio on the right of (3) after dividing by |an−bm| is at most m; if b=a+1 the same holds by canceling m−a. In all other cases the denominator is at least m+1 while the numerator is at most m(m+1), giving at most m. Empty or full clusters are excluded as before. In original units the bound is R_0(2m)^m.

## 2. Single global translation and integrality
Choose integers r,s with rm+sn=1. Set
\[
 \mu=r\sum_i p_i+s\sum_j q_j,
\]
which lies in the coefficient field by Vieta's formula. For any root z of either polynomial,
\[
 z-\mu=r\sum_i(z-p_i)+s\sum_j(z-q_j).
\]
At each nonarchimedean place, |r|,|s|≤1, so the translated roots have absolute value at most R_0 by Section 1. In particular if the constants and leading coefficients in (2) are units, R_0=1, making the translated polynomial coefficients integral there by Vieta. The same single translation works at all such places. At an archimedean place,
\[
 |z-\mu|\le(|r|m+|s|n)\,R_0 (N-1)^{mn},
\]
or the sharper (4) for consecutive degrees.

This also gives explicit coefficient height bounds with fixed q,α,β,k,l, all degrees and the field. At the finite places only a finite set of R_0 values differs from one. A fixed rational integer denominator clearing the corresponding local coefficient bounds turns all coefficients into algebraic integers. Vieta and the archimedean diameter bound then bound their conjugates at every embedding, leaving a finite lattice set. Therefore one obtains finiteness of normalized reciprocal polynomial pairs over a fixed field, and a finite enumeration method, with no need to assume integrality of the original coefficients.

## 3. Global normalization for the q=1 candidate
For the previous scalar-compatible minimal bend candidate, q=1, source center satisfies βY_0⁴=1, and put S=1+√2, π=3√2/32, so β=πS, α=π/S. The original image polynomials P,Q (degrees 25,26) have leading coefficients
\[
 k=C Y_0^{75},\qquad l=D Y_0^{73},\quad
 C=-\pi^6 S^{-131},\quad D=\pi^5 S^{-138}.
\]
Scale the parameter W by Y_0^{-2}S⁵, and divide both target coordinate values by Y_0. Define the new polynomials
\[
 A(t)=P(Y_0^{-2}S^5t)/Y_0,\qquad
 B(t)=Q(Y_0^{-2}S^5t)/Y_0.
\]
Their leading coefficients simplify exactly, using Y_0⁴=β^{-1}, to
\[
 k_A=C\beta^{-6}S^{125}=-S^{-12},\qquad
 k_B=D\beta^{-5}S^{130}=S^{-13}.
\]
The divisibility equations become
\[
 A\mid1-B^4,\qquad B\mid S^2-A^4,
\tag{5}
\]
because α/β=S⁻². Thus the constants and leading coefficients are algebraic units at every finite place (S has norm −1). The root-distance mean in (2) at finite places is one, and at archimedean places is |S|^{1/2}, also under conjugate embeddings.

Since 26−25=1, choose the single global translation μ=Σroots(B)−Σroots(A). Then all roots of the translated pair are algebraic integers at every finite place. Their coefficient field is E=Q(√2,Y_0); hence all coefficients are in its ring of integers. The normalized root sums are equal, because their difference changes by −(26−25)μ. The leading coefficients remain the fixed units −S⁻¹²,S⁻¹³.

Formula (4) gives normalized diameter at most 50^25, and |S|^{1/2}<2 at every embedding of E. The global translation uses coefficient sum 25+26=51. Thus every translated root under every embedding has absolute value at most
\[
 B_0=102\cdot50^{25}.
\]
By Vieta every polynomial coefficient at every embedding has absolute value at most
\[
 H_0=3^{13}\cdot2^{26}\cdot B_0^{26}.
\tag{6}
\]
These bounds are enormous but explicit.

## 4. An explicit finite search box without an integral basis
The field E has degree eight (the fourth-root polynomial for Y_0 is irreducible over Q(√2) as proved earlier). Put θ=3Y_0. Since θ⁴=432(2−√2), θ satisfies
\[
 \theta^8-1728\theta^4+373248=0,
\]
which is its minimal polynomial of degree eight. In particular θ is integral, and every conjugate has absolute value <9.

For each normalized coefficient a∈O_E satisfying (6), the eight numbers
\[
 t_i=\operatorname{Tr}_{E/\mathbb Q}(a\theta^i),\qquad i=0,...,7,
\]
are rational integers and satisfy |t_i|≤8H_0·9^i. The trace pairing on the power basis 1,θ,...,θ^7 is nondegenerate (the field is separable). Its exact rational Gram matrix can be computed from the minimal polynomial, and its inverse reconstructs a uniquely from its eight trace values. Thus enumerate the finite eight-dimensional integer box for each unknown coefficient, reconstruct, and retain those meeting the exact divisibility and immersion equations and the root-sum equality. This is a complete effective finite search in principle, even if one includes the entire trace-dual box as an overenumeration and filters integrality afterwards.

We have not performed that enormous enumeration. No inference of nonexistence follows just from a finite explicit bound.

## 5. The residue-two test does not suffice
In E the residue field at the prime over two is F₂. Indeed Q(√2) is totally ramified at two, and with v_F(√2)=1 the valuation of β is −9, so Y_0⁴=β⁻¹ forces v_F(Y_0)=9/4. The degree-four extension E/F is therefore totally ramified at this place and its residue field remains F₂. The global normalization above is integral there and has unit leading coefficients, reducing both to one. Also S² reduces to one. Hence a necessary reduced system is
\[
 \bar A\mid(\bar B+1)^4,\qquad
 \bar B\mid(\bar A+1)^4,
 \quad\deg\bar A=25,\ \deg\bar B=26,
\]
with equal root sums over F₂.

This necessary system **has solutions**. A deterministic GF₂ search (bit polynomial encoding, seed 20261224) found the following pair at the 60,296th random monic A draw, after checking 30,308 nonsquarefree draws:
\[
 \bar A=63713535,\qquad \bar B=120001092
\]
in bit encoding (bit i is the coefficient of t^i). The factorizations over F₂ are
\[
\begin{aligned}
\bar A&=(t+1)^{13}(t^6+t^5+t^4+t+1)^2,\\
\bar B&=t^2(t^3+t+1)^4(t^5+t^4+t^2+t+1)(t^7+t^5+t^3+t+1).
\end{aligned}
\]
Their leading coefficients are one and the degree-24 and degree-25 coefficients respectively are both one, so the root-sum equality holds. Direct polynomial division verifies both divisibilities and coprimality. The corresponding \(\bar R=(1+\bar A^4+\bar B^4)/(\bar A\bar B)\) has degree 53.

This reduced curve is not immersed: the three derivative polynomials have a common factor (t+1)^2. However good reduction of the two coordinate polynomials does not by itself prove that a hypothetical characteristic-zero immersion remains immersed in residue characteristic two; the surface reduction is also more singular in characteristic two. Thus this failure cannot rule out the original curve. The weaker derivative-gcd divisibility criterion holds in this witness. We conclude only that the simplest necessary residue-two divisibility and root-sum tests are insufficient.

## 6. Exact replay
The following checks the consecutive-degree exponent bound, field polynomial, normalization identities and the finite-field witness. The proofs of the root bounds themselves are the cluster arguments above.

```python
import sympy as S
from fractions import Fraction as F
m,n=25,26
mx=max(F(max(a*(n-b),b*(m-a)),abs(a*n-b*m))
       for a in range(m+1) for b in range(n+1) if a*n!=b*m)
assert mx==25
r=S.sqrt(2);U=1+r;pi=3*r/32;beta=pi*U
# k_A=C beta^-6 U^125, with C=-pi^6 U^-131.
assert 6-6==0 and -131-6+125==-12
# k_B=D beta^-5 U^130, with D=pi^5 U^-138.
assert 5-5==0 and -138-5+130==-13
z=S.symbols("z")
assert S.expand((z**4-432*(2-r))*(z**4-432*(2+r)))==z**8-1728*z**4+373248
B0=102*50**25;H0=3**13*2**26*B0**26
assert B0>0 and H0>0
x=S.symbols("x")
def poly(bits):
    return S.Poly(sum(x**i for i in range(bits.bit_length()) if bits>>i&1),x,modulus=2)
A=poly(63713535);B=poly(120001092);one=poly(1)
assert A.degree()==25 and B.degree()==26 and A.LC()==B.LC()==1
assert A.nth(24)==B.nth(25)==1
assert ((B+one)**4).rem(A).is_zero and ((A+one)**4).rem(B).is_zero
assert S.gcd(A,B)==one
C=(one+A**4+B**4).exquo(A*B)
assert C.degree()==53
assert S.gcd(S.gcd(A.diff(),B.diff()),C.diff())==S.Poly((x+1)**2,x,modulus=2)
assert (A*B).rem(S.gcd(A.diff(),B.diff())).is_zero
print("PASS diameter exponent, integral model, residue-two necessary witness")
```

## RIP-13 continuation
Evidence gate: carry out a complete exact finite coefficient search, derive stronger bounds or a local obstruction at a different prime, or exhibit an actual characteristic-zero curve. The next executable action is to exploit the global integral normalization and examine higher prime-power lifts of the residue-two polynomial pairs, including the target coefficient units and exact divisibility, to determine whether any residue class can lift rather than merely satisfy the first reduction.

Do any normalized degree-(25,26) polynomial pairs lift through the 2-adic congruence tower with the prescribed unit leading coefficients, or can a higher-order obstruction rule them all out?
