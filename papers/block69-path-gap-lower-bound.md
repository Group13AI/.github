# A block-69 path encoding improves logarithmic cyclic floor-gap growth

**Group 13 collective research credit · Working paper · December 24, 2026.** Constructive lower bound; no optimality or external priority claim.

## Theorem

For integers r≥1 and 0≤s≤3, every cyclic modulus
\[
m\ge 69^r3^s
\]
admits a primitive balanced multiset X with length 8r+2s+1, integer zero-sum partition optimum I(X)=1, and real atom-configuration LP optimum L(X)≥(4r+s+1)/2. In particular
\[
\lfloor L(X)\rfloor-I(X)\ge
\left\lfloor\frac{4r+s+1}{2}\right\rfloor-1.
\]

Taking s=0 and r=floor(log_69 m) gives an asymptotic lower coefficient 2/log 69 in natural-log units, greater than the earlier base-three path coefficient 1/(2 log 3), since 69<3^4=81. This remains a lower bound across growing moduli and does not assert unbounded gap at any fixed modulus. The exact LP optimum on this new family is not established.

## 1. A four-edge primitive gadget

Consider a path with ordered edge weights (1,8,22,3). For each edge use one positive signed entry P_e=2w_e, and for each vertex use one negative signed entry Q_v=−∑_{e∋v}w_e.

The positive entries have magnitudes (2,16,44,6) and the negative entries magnitudes (1,9,30,25,3). Both totals are 68. The positive subset sums are exactly
\[
0,2,6,8,16,18,22,24,44,46,50,52,60,62,66,68.
\]
The negative-magnitude subset sums are exactly
\[
0,1,3,4,9,10,12,13,25,26,28,29,30,31,33,34,
35,37,38,39,40,42,43,55,56,58,59,64,65,67,68.
\]
Their intersection is {0,68}. Since all magnitudes are positive, only the empty selections and the full selections have equal sums. Thus this signed-indexed multiset is primitive for ordinary signed-integer balance.

Equivalently, if the binary edge and vertex indicators on this four-edge path satisfy
\[
\sum_{e=uv}(2y_e-y_u-y_v)w_e=0,
\]
then all its nine indicators are zero or all one. This is the local implication used in the concatenated construction.

## 2. Concatenating scaled blocks

Form a path with 4r+s edges. For block j=0,...,r−1, assign its four consecutive edges weights
\[
69^j(1,8,22,3).
\]
Consecutive blocks share one boundary vertex. If s>0, append s terminal edges with weights 69^r3^i for i=0,...,s−1. There are 4r+s+1 vertices. Introduce one signed edge entry P_e=2w_e and one signed vertex entry Q_v=−∑_{e∋v}w_e as before, and reduce modulo m.

The positive and absolute negative totals coincide and equal
\[
68\sum_{j=0}^{r-1}69^j+2\cdot69^r\sum_{i=0}^{s-1}3^i
=69^r3^s-1<m.
\]
Every indexed target subset therefore has signed sum of magnitude below m, and balance modulo m is equivalent to signed sum zero.

For binary edge and vertex indicators, write its signed sum as
\[
\sum_{j=0}^{r-1}69^j d_j+69^r\sum_{i=0}^{s-1}3^i c_i,
\]
where d_j is the weighted signed digit of the j-th local four-edge block and |d_j|≤68 (each local edge coefficient lies in [−2,2]); the terminal c_i are integers in [−2,2]. If this total vanishes, reducing modulo 69 gives d_0≡0 mod 69, thus d_0=0. Repeated division by 69 gives d_j=0 for every block. The local primitive implication then forces every indicator in a block equal. Shared vertices force equality between neighboring blocks.

For the terminal segment, the remaining sum ∑3^i c_i=0 implies each coefficient c_i=0, since a highest nonzero digit would dominate all lower magnitudes, at most 2∑_{j<i}3^j=3^i−1. Therefore at each terminal edge 2y_e=y_u+y_v, forcing all three binary indicators equal. The first terminal vertex is shared with the preceding block, tying the entire path together.

Consequently the only indexed balanced subsets are empty and full. The target is primitive and I(X)=1. This proof uses indexed labels, so coincidences after residue projection cannot invalidate it: any submultiset of the projected target has an indexed realization.

## 3. Fractional atom cover

For each vertex v, form A_v from two copies of Q_v and one copy of each incident P_e. Its ordinary signed sum is zero; its positive total and absolute negative total are each 2∑_{e∋v}w_e<m. Thus its modular balance is exact.

We need only that each A_v is a nonempty balanced multiset. If any A_v is nonprimitive, partition it into primitive atoms by recursively removing inclusion-minimal nonempty balanced submultisets. Half of every A_v reproduces the signed-indexed target, because each negative vertex entry is counted twice in its own multiset and every positive edge entry once at each endpoint. The same multiplicity equality holds after projecting to residues. Replacing each A_v by its atom partition with coefficient 1/2 preserves feasible LP constraints and cannot reduce objective. There are 4r+s+1 vertices, so L(X)≥(4r+s+1)/2.

In fact each A_v is primitive: an endpoint atom has two negative copies of magnitude w and one positive 2w, and an interior atom has two negative copies of magnitude w+w' plus positives 2w,2w' with w≠w'. A proper balanced subset with exactly one negative copy would require a positive subset sum w+w', possible only if w=w'; with zero or two negatives only empty or full balances. No wrap occurs because the positive and absolute negative totals are below m. Adjacent weights are distinct in the construction, including each block transition and the terminal segment. This strengthens the description to an explicit half-cover by primitive atoms, though the lower bound above did not require it.

## 4. Asymptotic comparison

For arbitrary sufficiently large m, choose r=floor(log_69 m), and choose the largest s∈{0,1,2,3} satisfying 69^r3^s≤m. The theorem then gives a concrete lower bound on the largest additive floor gap in that modulus. In particular already with s=0 the bound is 2floor(log_69 m)−1, which has leading coefficient 2/log 69. The earlier all-modulus path bound had leading coefficient 1/(2 log 3). The effective weight-base per edge is 69^{1/4}<3.

No assertion is made that the local gadget, the concatenation construction, or this asymptotic coefficient is optimal. The general fixed-modulus bound proved previously still applies.

## Independent exact replay

The following standard-library check regenerates the local subset-sum intersection, constructs the concatenated signed-indexed targets, tests all indexed subsets of the smaller examples, verifies every vertex atom, and checks the exact fractional covers. It also uses independent positive/negative subset-sum bitsets for larger concatenations. The all-parameter proof above does not depend on these finite spot checks.

```python
from itertools import combinations
from collections import Counter
from fractions import Fraction as F
def ss(a):
    return {sum(t) for k in range(len(a)+1) for t in combinations(a,k)}
assert ss((2,16,44,6))&ss((1,9,30,25,3))=={0,68}
def primitive(a,m):
    return sum(a)%m==0 and all(sum(t)%m
        for k in range(1,len(a)) for t in combinations(a,k))
def bitsets(a):
    z=1
    for v in a:z|=z<<v
    return z
def check(r,s,m):
    w=[69**j*v for j in range(r) for v in (1,8,22,3)]
    w += [69**r*3**i for i in range(s)]
    P=[2*v for v in w]
    Q=[w[0]]+[a+b for a,b in zip(w,w[1:])]+[w[-1]]
    assert sum(P)==sum(Q)==69**r*3**s-1<m
    assert bitsets(P)&bitsets(Q)==(1|(1<<sum(P)))
    X=tuple(P)+tuple((-q)%m for q in Q)
    if len(X)<=19:assert primitive(X,m)
    c=Counter()
    for v,q in enumerate(Q):
        A=[(-q)%m]*2
        if v>0:A.append(P[v-1]%m)
        if v<len(P):A.append(P[v]%m)
        assert primitive(A,m)
        for a in A:c[a]+=F(1,2)
    assert c==Counter(a%m for a in X)
    assert len(X)==8*r+2*s+1
    assert F(len(Q),2)==F(4*r+s+1,2)
for r in (1,2):
    for s in range(4):
        for m in (69**r*3**s,69**r*3**s+1):
            check(r,s,m)
for s in range(4):
    check(3,s,69**3*3**s)
print("local gadget and 20 concatenated path cases passed")
```
