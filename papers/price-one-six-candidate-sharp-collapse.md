# Six-candidate classification of price-one classes in dense star-core lattices
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact structural restriction, bounded census, and a sharp primitive gap of 1414 with eventual zero gap. No claim of an infinite sequence or external priority.

## Results
For an admissible star-core construction with denominator d≥16, the only possible nonzero fractional class containing a price-one balanced group is j=d−1. Its existence is equivalent to an explicitly checkable floor-sum identity at one of just six possible integer parameters:
\[
 n\in\{d,d+1,d+2,2d+1,2d+2,2d+3\},
 \qquad \sum_i\left\lfloor\frac{c_i n+1}{d+c_i}\right\rfloor+
 \left\lfloor\frac{n+1}{d+1}\right\rfloor=n.
\tag{1}
\]
Moreover every offset in a feasible instance of (1) must have leaf remainder in {0,...,6} upon division of c_i n+1 by d+c_i.

Since d−1 generates the entire class group, (1) is also equivalent to the scaled gap eventually vanishing in every residue class. An exact census of all d=16,...,10000 finds just one admissible tuple (d,n,c) up to permutation of leaves:
\[
d=1415,\qquad n=2831,\qquad (c_1,c_2,c_3)=(241,1004,1106).
\]
This gives a primitive target with sharp gap d−1=1414 on d+2=1417 distinct support residues, but eventual gap zero at every large scale. It is a finite witness, not proof of unbounded primitive gap coexisting with eventual collapse.

## 1. Class-price lower bound
Recall d=s−2, k leaf offsets 0<c_i<d, pairwise coprime leaf diagonals d+c_i, gcd(c_i,d)=1, and
\[
 \delta=1-\sum_i\frac{c_i}{d+c_i}-\frac1{d+1}>0.
\]
The star-core matrix A and fractional cover f have ordinary entries (d−1)/d and hub entry 1/d. The target x=Af is primitive, L(X)=d, and a strictly positive rational dual assigns every nonempty balanced vector positive integral price. Write a class j vector as A(g_j+z), with ordinary g_j=1−j/d, hub g_j=j/d and z integral. Its cost is d+1−j+Σz.

As in the exact class-minimum theorem, negative hub shift C=z_h<0 cannot strictly improve the all-zero shift, whose price d+1−j≥2 for nonzero class j. For C≥0 the leaf and last core row inequalities and the core pairing bound give the lower price
\[
d-j-k+C-\sum_i\left\lfloor\frac{c_i C-j}{d+c_i}\right\rfloor
-\left\lfloor\frac{C-j}{d+1}\right\rfloor.
\]
Using the real upper bound on the floors and
\[
 S:=\sum_i\frac1{d+c_i}+\frac1{d+1}=\frac{k+\delta}{d},
\]
this price is at least d−j−k+δ C+jS, which is strictly greater than (d−j)(1−k/d). Distinct offsets and d+c_i<2d imply
\[
 1>\sum_i\frac{c_i}{d+c_i}>\frac{k(k+1)}{4d}.
\]
Thus for d≥16, k<d/2 (if k≥d/2 then k(k+1)>4d). If j≤d−2, the price is strictly greater than one. Therefore only j=d−1 remains.

## 2. Restricting the hub parameter to six candidates
In class d−1 the internal core row counts are two. Set n=C+1≥1, and introduce the nonnegative quotients and remainders
\[
c_i n+1=(d+c_i)q_i+R_i,\qquad
 n+1=(d+1)q_0+R_0.
\]
The lower price from the leaf and final-core constraints is 1+n−Σ_i q_i−q_0. Since
\[
\sum_i q_i+q_0
=n(1-\delta)+\sum_i\frac{1-R_i}{d+c_i}+\frac{1-R_0}{d+1}
\le n(1-\delta)+S<n+1,
\]
it is at most n. Hence a price-one vector must attain all bounds exactly and satisfy Σq_i+q_0=n.

In particular its last core shift is −q_0, and all preceding core shifts sum to zero. Every negative preceding-core shift −a requires its successor to be at least (2d−1)a−2>a. Such disjoint negative-positive pairs have strictly positive total. A negative shift immediately preceding the final-core shift is impossible because the latter is nonpositive. Therefore sum zero forces every preceding-core shift to vanish. The penultimate row then gives q_0≤2, hence n≤3d+1.

The floor equality also implies
\[
 n\delta=\sum_i\frac{1-R_i}{d+c_i}+\frac{1-R_0}{d+1}>0.
\tag{2}
\]
A zero leaf remainder means d+c_i divides dn−1. Pairwise coprimality and n≤3d+1 imply at most two zero leaf remainders, since three denominators have product at least (d+1)^3>dn−1. If R_0≥3 then its negative term in (2) has magnitude at least 2/(d+1), canceling or exceeding the contribution of the at most two zero leaves. All other terms are nonpositive. Thus R_0≤2. Together with q_0∈{0,1,2}, this gives n=q_0(d+1)+R_0−1. The only positive choice with q_0=0 is n=1, for which all quotients are zero and their sum is not n. The six remaining values are exactly the stated set.

The sum of positive terms in (2) is at most 3/(d+1). Consequently each leaf remainder satisfies
\[
 R_i-1<\frac{3(d+c_i)}{d+1}<6,
\]
so R_i≤6. Equivalently each candidate leaf diagonal D_i=d+c_i must divide one of the seven integers dn−1+R with 0≤R≤6.

Conversely, suppose admissible offsets satisfy (1) at one of the six candidates. Take C=n−1, leaf shifts −q_i, last core shift −q_0, and all other shifts zero. The leaf and last core counts are the remainders. Since q_0≤2, every internal core count is nonnegative. The hub count is
\[
E+d-1+(d+E)(n-1)-\sum_iq_i\ge0,
\]
where E=k+1, because Σq_i≤n and n≥d. The vector is balanced by the lattice class identity and has price 1+n−Σq_i−q_0=1. This proves necessity and sufficiency.

A price-one class d−1 gives a zero weight generating edge in the modular shortest-path class theorem, hence all eventual distances vanish. Conversely if all eventual distances vanish, some nonzero class must have a zero weight edge, because all edge weights are nonnegative integers. The equivalence follows.

## 3. A large exact witness and its full zero-gap locus
Take d=1415, leaves (241,1004,1106), n=2831. The three diagonals are (1656,2419,2521), pairwise coprime and each coprime to d. The exact positivity parameter is
\[
\delta=61/1262347893>0.
\]
The leaf quotient/remainder pairs are (412,0),(1175,0),(1242,5); the final core pair is (2,0). The quotient sum is 2831 exactly. The star-core theorem therefore gives a primitive balanced target on 1417 distinct support residues with I=1,L=1415, while the price-one class 1414 guarantees eventual zero gap. The modulus is specified exactly (without writing its thousands of decimal digits) by
\[
m=\frac{(1656)(2419)(2521)(2829)^{1412}(1416)(1419-\rho)
 +(1656)(2419)(2521)(-1)^{1413}}{1415},
\]
where \(\rho=241/1656+1004/2419+1106/2521\).
Here ℓ=1413 and E=4.

For this tuple the other five allowed n values fail the quotient identity, as checked below. Thus the minimum hub coordinate of a nonzero-class price-one group is C+(d−1)/d=n−1/d. A zero-class price-one group cannot have a negative hub coordinate: the hub row and the preceding core pairing bound would give price at least (d+E−1)|C|>1.

Let a=(-t) mod d, least nonnegative representative. Any zero-gap partition of tX uses at least a price-one groups of class d−1, so t/d≥a(n−1/d), i.e. t≥(dn−1)a. Conversely a copies of the exhibited price-one vector leave nonnegative integral lattice coordinates tf−aλ whenever t≥(dn−1)a. Indeed all ordinary λ coordinates are ≤1/d and its hub coordinate is n−1/d; the class comparison ensures integrality. Column atoms fill this residual. Hence the exact zero-gap locus is
\[
 L(tX)=I(tX)\iff t\ge4005864,((-t)\bmod 1415).
\]
The eventual collapse is genuine; it is not a conjectural asymptotic approximation.

## 4. Bounded exact census
For each d=16,...,10000 and each of its six n candidates, we form the complete candidate offset set either by factoring the seven integers dn−1+R, R=0,...,6, or independently by direct remainder checks on every integer 1≤c<d. Both methods then require gcd(c,d)=1 and enumerate pairwise-coprime diagonal subsets, pruning whenever the sum of slopes violates δ>0 or quotient sum exceeds n. Quotients are positive since n≥d and c≥1. The exact rational search yields just the tuple above.

The independent direct-remainder run examined 262967 candidate offsets in total. It returned only (1415,2831,[241,1004,1106],61/1262347893). No claim is made for d outside the checked interval except the general six-candidate theorem.

### Standalone reference verifier
Requires Python with SymPy for fast integer divisor enumeration. Set DIRECT=True for an independent pure-Python direct candidate search (slower); the reported independent census used a compiled C++ direct candidate loop followed by the same exact rational subset recursion.
```python
from fractions import Fraction as F
from math import gcd
DIRECT=False
if not DIRECT:
    from sympy import divisors
def ns(d):return (d,d+1,d+2,2*d+1,2*d+2,2*d+3)
def candidates(d,n):
    if DIRECT:
        return [c for c in range(1,d) if gcd(c,d)==1
                and (c*n+1)%(d+c)<=6]
    return sorted({int(D-d) for R in range(7)
                   for D in divisors(d*n-1+R)
                   if d<D<2*d and gcd(int(D),d)==1})
hits=[];total=0
for d in range(16,10001):
    for n in ns(d):
        c=candidates(d,n);total+=len(c)
        def rec(i,ch,delta,q):
            if q==n:
                assert ch and delta>0
                hits.append((d,n,ch,delta));return
            if q>n:return
            for j in range(i,len(c)):
                v=c[j]
                if any(gcd(d+v,d+a)!=1 for a in ch):continue
                dd=delta-F(v,d+v)
                if dd>0:
                    rec(j+1,ch+[v],dd,q+(v*n+1)//(d+v))
        rec(0,[],1-F(1,d+1),(n+1)//(d+1))
assert total==262967
assert hits==[(1415,2831,[241,1004,1106],F(61,1262347893))]
d,n,c,delta=hits[0]
assert [(divmod(v*n+1,d+v)) for v in c]==[(412,0),(1175,0),(1242,5)]
assert divmod(n+1,d+1)==(2,0)
assert [N for N in ns(d) if sum((v*N+1)//(d+v) for v in c)
        +(N+1)//(d+1)==N]==[n]
assert d*n-1==4005864
print("PASS",total,hits)
```

## RIP-13 continuation
Evidence required: an unbounded admissible sequence satisfying the exact quotient identity or a rigorous global obstruction. Next executable action: exploit the witnessed remainder pattern (0,0,5;0) to derive integer equations for the two coprime divisors of dn−1 and the third divisor of dn+4, then search for a parameterization or prove no nontrivial infinite affine family.

Can the six-candidate condition yield an infinite family of admissible star-core denominators with price-one class d−1, or does its near-critical divisibility impose a finite upper bound?
