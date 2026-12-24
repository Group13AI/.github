# Exact periodic gaps for the sharp support hierarchy

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact scaled classification of the preceding sharp-support construction. No external priority claim.

## Theorem

For every support size s≥4, let d=s−2 and take the cyclic modulus and primitive multiset X of the sharp support hierarchy construction. Then for every positive integer t, writing r for the remainder t modulo d,
\[
L(tX)=td,\qquad
I(tX)=\begin{cases}
td,&r=0,\\
td-(d-r),&1\le r<d.
\end{cases}
\]

Thus the additive floor gaps on the fixed constructed support follow the exact periodic sequence d−1,d−2,...,1,0. The general support upper bound s−3=d−1 is attained infinitely often, namely whenever t≡1 mod d. This is a bounded oscillation at a fixed modulus, not unbounded growth from scaling.

Here tX scales multiplicities, not residue values. I is the largest integer zero-sum partition count and L the real primitive-atom configuration LP optimum.

## 1. Construction recalled

Put D_i=2d−1 for i≤s−2 and D_{s−1}=D_s=d+1. Let A be the s×s cyclic bidiagonal matrix with diagonal D_i and ones immediately above the diagonal cyclically (last row col 1). Thus
\[
(A\lambda)_i=D_i\lambda_i+\lambda_{i+1}.
\]

Define
\[
m=\det(A)/d=\bigl(\prod_i D_i+(-1)^{s-1}\bigr)/d,
\qquad r_s=1,\quad r_j=-D_{j+1}r_{j+1}\pmod m.
\]
These are s distinct nonzero residues. The fractional cover vector and target counts are
\[
f=((d-1)/d,\ldots,(d-1)/d,1/d),
\qquad x=Af,
\]
with ∑f_i=d. The support hierarchy theorem proves:
- the congruence lattice Λ={b∈Z^s:r·b≡0 mod m} equals AZ^s+Zx;
- x is a primitive balanced multiset;
- the unique solution y of A^Ty=1 is strictly positive and is a feasible configuration-LP dual;
- every column A_i is a primitive balanced atom of price one, and L(X)=d.

In particular, because the LP constraints are homogeneous in the target multiplicities, scaling this cover and dual proves L(tX)=td exactly.

We now classify the integer partition optimum.

## 2. Minimum price of a nonzero fractional lattice class

Every multiset vector b∈Λ can be uniquely written b=Aλ over the rationals, with λ∈Z^s+Zf. Let j∈{0,...,d−1} be the fractional class, so write
\[
\lambda=g_j+z,\qquad z\in\mathbb Z^s,
\]
where g_0=0, and for 1≤j≤d−1,
\[
g_j=(1-j/d,\ldots,1-j/d,j/d).
\]
These are exactly the coordinatewise fractional parts of j f. For nonzero j their sum is
\[
\sum_i(g_j)_i=s-1-(s-2)j/d=d+1-j.
\]

**Lemma.** If b=Aλ is nonnegative, then ∑_i z_i≥0.

**Proof.** If all z_i≥0 there is nothing to show. Otherwise let z_i=−k with k a positive integer. Since each coordinate of g_j lies in [0,(d−1)/d], nonnegativity of row i implies
\[
\lambda_{i+1}\ge D_i(k-(g_j)_i)
\ge(d+1)(k-1+1/d).
\]
Subtracting the next fractional part, which is at most (d−1)/d, yields
\[
z_{i+1}\ge(d+1)(k-1)+2/d.
\]
The right side is strictly positive, and its ceiling is at least k for every k≥1. Thus each negative integer coordinate z_i=−k has a positive next coordinate z_{i+1}≥k. Distinct negative indices have distinct positive successors in the cyclic index order. No successor is itself negative. Summing over these disjoint negative-positive pairs and over all remaining nonnegative coordinates proves ∑z_i≥0. ∎

As a consequence, the positive dual y of the construction gives, for every nonzero balanced nonnegative b of nonzero class j,
\[
y\cdot b=\mathbf1^T\lambda
=\sum_i(g_j)_i+\sum_i z_i\ge d+1-j.
\]
For class zero the price is at least one, by the existing full dual feasibility. This lemma is valid for all balanced supported multiset vectors, whether primitive or not, and it does not require a bound on their multiplicities.

In particular the only possible price-one atoms are class zero. There λ is integral, and if any coordinate were negative the disjoint-pair proof would give sum λ≥D_min−1≥d>1: for integer class a negative coordinate −k forces its successor at least D_min k. Thus a price-one atom has a nonnegative integer coordinate vector summing to one, so is precisely one of the columns A_i.

## 3. Exact integer upper bound by modular class accounting

Let a partition of tX into atoms b_1,...,b_N have fractional classes j_1,...,j_N. Their coordinate vectors sum to t f. Since f has order exactly d modulo the integer coordinate lattice, the classes satisfy
\[
\sum_{\ell=1}^N j_\ell\equiv t\pmod d.
\]

The total dual cost is td. The preceding lemma gives for each j_ell>0 a price deficiency relative to one group of at least d−j_ell; for zero class the deficiency is nonnegative. Therefore
\[
td-N=\sum_{\ell=1}^N(y\cdot b_\ell-1)
\ge\sum_{\ell:j_\ell>0}(d-j_\ell).
\]
The right-hand side is a nonnegative integer congruent to −t modulo d. If r=t mod d is nonzero, its smallest possible value is d−r. Consequently every partition satisfies N≤td−(d−r). If r=0, the general LP upper bound gives N≤td.

## 4. Exact matching integer constructions

If r=0, the coefficient vector tf is integral, so the column atoms themselves give an integer partition into td groups.

Otherwise write t=q d+r, 1≤r≤d−1. Round each coordinate of tf down. These nonnegative integer coefficients give an integer sum of column atoms. The remaining count vector is
\[
B_r=A g_r=tx-A\lfloor tf\rfloor.
\]
It is an integer balanced nonnegative multiset: the right-hand expression proves integrality and balance, and the left-hand expression nonnegativity and nonzeroness. Hence it contributes at least one balanced group, which can if necessary be refined into atoms.

The number of extracted column groups is ∑floor(tf)=td−∑g_r=td−(d+1−r). Adding B_r as at least one group attains td−(d−r), exactly the upper bound. Thus the scaled integer optimum is as stated. In particular B_r is itself primitive: if it were not, refining it into multiple groups would exceed the upper bound.

For r=1 the residual is the original X and the gap d−1=s−3 is attained. For r=d−1 the gap is exactly one. For r=0 it vanishes. The full sequence is therefore exactly periodic.

## Supplementary exact replay

The following standalone standard-library verifier reconstructs the matrix and dual, verifies every fractional-class atom B_j is balanced and has the claimed cost, checks their primitivity by indexed count-vector enumeration for smaller sizes, and checks the exact lower constructions over a range of scales. The upper theorem for every scale is the class-accounting proof above, rather than a finite numerical search.

```python
from fractions import Fraction as F
from itertools import product
from math import prod
def solve(A,b):
    n=len(A);M=[list(map(F,row))+[F(t)] for row,t in zip(A,b)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j])
        M[i],M[j]=M[j],M[i]
        v=M[j][j];M[j]=[u/v for u in M[j]]
        for i in range(n):
            if i!=j:
                v=M[i][j];M[i]=[a-v*b for a,b in zip(M[i],M[j])]
    return [row[-1] for row in M]
def mul(A,q):return tuple(sum(a*b for a,b in zip(row,q)) for row in A)
for s in range(4,11):
    d=s-2;D=[2*d-1]*(s-2)+[d+1,d+1]
    A=[[D[i]*(i==j)+int(j==(i+1)%s) for j in range(s)] for i in range(s)]
    m=(prod(D)+(-1)**(s-1))//d
    rr=[0]*s;rr[-1]=1
    for i in range(s-2,-1,-1):rr[i]=-D[i+1]*rr[i+1]
    rr=[r%m for r in rr]
    y=solve(list(zip(*A)),[1]*s)
    f=[F(d-1,d)]*(s-1)+[F(1,d)]
    x=mul(A,f);assert all(a.denominator==1 for a in x)
    x=tuple(map(int,x))
    assert min(y)>0 and sum(a*b for a,b in zip(x,y))==d
    B={}
    for j in range(1,d):
        g=[F(d-j,d)]*(s-1)+[F(j,d)]
        b=mul(A,g);assert min(b)>0 and all(a.denominator==1 for a in b)
        b=tuple(map(int,b));B[j]=b
        assert sum(a*r for a,r in zip(b,rr))%m==0
        assert sum(a*c for a,c in zip(b,y))==d+1-j
        if s<=6:
            zero=[c for c in product(*(range(a+1) for a in b))
                  if sum(a*r for a,r in zip(c,rr))%m==0]
            assert set(zero)=={(0,)*s,b}
    for t in range(1,3*d+1):
        q=[(t*a).numerator//(t*a).denominator for a in f]
        low=mul(A,q);rem=tuple(t*a-b for a,b in zip(x,low))
        r=t%d
        assert rem==(B[r] if r else (0,)*s)
        groups=sum(q)+int(bool(r))
        assert groups==t*d-(d-r if r else 0)
        assert sum(t*a*b for a,b in zip(x,y))==t*d
    print(s,m,d,"period verified")
print("exact scaled lower covers and small residual primitivity passed")
```
