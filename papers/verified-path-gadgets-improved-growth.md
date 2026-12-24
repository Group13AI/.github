# Verified path-gadget blocks improve the logarithmic gap coefficient further

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact finite gadget certificates and an infinite concatenation theorem. No optimality, extrapolated recurrence or external priority claim.

## Result

For every integer r≥1 and every cyclic modulus m≥75195^r, there is an explicit primitive balanced multiset X of length 22r+1 satisfying
\[
I(X)=1,\qquad L(X)\ge(11r+1)/2.
\]
Here I is the maximum integer zero-sum partition count and L is the real primitive-atom configuration LP optimum. Thus
\[
\lfloor L(X)\rfloor-I(X)\ge
\left\lfloor\frac{11r+1}{2}\right\rfloor-1.
\]
With r=floor(log_75195 m), this improves the asymptotic logarithmic lower coefficient to 11/(2 log 75195)≈0.48985 (natural logarithms), compared with the earlier base-three path coefficient 1/(2 log 3)≈0.45512 and block-69 coefficient 2/log 69≈0.47235. Equivalently the effective radix per edge is 75195^(1/11)≈2.77517<3.

All claims concern increasing moduli, not unbounded gap at any fixed modulus. The exact LP value of these targets is not established.

## 1. General finite gadget criterion

A path gadget with k positive integer edge weights w=(w_1,...,w_k) defines positive entries P_i=2w_i and negative entry magnitudes
\[
Q=(w_1,w_1+w_2,\ldots,w_{k-1}+w_k,w_k).
\]
Their totals are both H=2∑w_i. Suppose their two indexed subset-sum sets intersect exactly at {0,H}. Since all magnitudes are positive, this means the only signed balanced subsets of the local gadget are the empty and full subsets.

Assign such a gadget radix B=H+1. Concatenate any finite sequence of certified gadgets, sharing one vertex at each neighboring path boundary. For gadget j, scale its edge weights by the product of all preceding radices. Let B_1,...,B_r be the corresponding local radices. The global signed edge and vertex entries are P_e=2w_e and Q_v=−∑_{e∋v}w_e.

The positive total and absolute negative total of the whole target are
\[
\sum_{j=1}^r(B_j-1)\prod_{i<j}B_i
=\prod_{j=1}^r B_j-1.
\]
For a modulus m≥∏B_j, every indexed subset has signed magnitude below m, so zero-sum residue balance is equivalent to signed sum zero.

For binary edge and vertex indicators the signed subset sum takes the mixed-radix form
\[
\sum_{j=1}^r d_j\prod_{i<j}B_i,
\]
where each local digit satisfies |d_j|≤B_j−1, because it is a signed subset sum of the local gadget (with its two boundary vertex indicators inherited from the global path). If the total vanishes, reduce modulo B_1: d_1 must be a multiple of B_1 in [−B_1+1,B_1−1], so it is zero. Divide by B_1 and repeat. Every local digit is zero, and the gadget certificate forces all its edge and vertex indicators equal. Shared boundary vertices tie neighboring gadgets. Hence all global indicators are zero or all one. The reduced target is primitive and I=1.

For each vertex v, the balanced multiset consisting of two copies of its negative entry and one of every incident edge entry gives a fractional cover: half of all vertex multisets supplies each target entry exactly once. Any such balanced multiset may be partitioned into primitive atoms without lowering its contribution to the fractional coefficient count. If the path has K edges, its K+1 vertices give L≥(K+1)/2. As throughout the graph construction, indexed-entry projection preserves multiplicities even when residues coincide.

This proves the stated mixed-radix concatenation theorem for any finite list of exactly certified local gadgets. It is a sufficient construction criterion, not a necessary characterization of primitive graph encodings.

## 2. Verified local gadgets

The following weights were found by finite search and successive insertions. Every row has its positive and negative subset-sum intersection exactly {0,B−1}, independently checked below. We do not claim any row is optimal among gadgets of its edge count.

| k | Ordered weights | Radix B=2∑w+1 |
|---:|---|---:|
| 4 | 1, 8, 22, 3 | 69 |
| 5 | 2, 5, 6, 54, 21 | 177 |
| 6 | 2, 5, 6, 54, 147, 21 | 471 |
| 7 | 2, 5, 6, 54, 408, 147, 21 | 1287 |
| 8 | 2, 5, 6, 54, 408, 1131, 147, 21 | 3549 |
| 9 | 2, 5, 6, 54, 408, 3132, 1131, 147, 21 | 9813 |
| 10 | 2, 5, 6, 54, 408, 3132, 8673, 1131, 147, 21 | 27159 |
| 11 | 2, 5, 6, 54, 408, 3132, 24018, 8673, 1131, 147, 21 | 75195 |

Using the 11-edge row r times gives K=11r and modulus threshold B^r=75195^r, proving the main result. Other combinations are permitted by the same theorem; selection of an optimal finite mixture is outside this paper.

## 3. Standalone exact verifier

The verifier uses two independent exact local checks: ordinary subset-sum set enumeration and integer bitset convolution. It checks the complete gadget table without relying on the insertion search. The all-parameter mixed-radix proof above supplies the infinite extension.

```python
from itertools import combinations
from fractions import Fraction as F
from collections import Counter
G={
 4:((1,8,22,3),69),
 5:((2,5,6,54,21),177),
 6:((2,5,6,54,147,21),471),
 7:((2,5,6,54,408,147,21),1287),
 8:((2,5,6,54,408,1131,147,21),3549),
 9:((2,5,6,54,408,3132,1131,147,21),9813),
 10:((2,5,6,54,408,3132,8673,1131,147,21),27159),
 11:((2,5,6,54,408,3132,24018,8673,1131,147,21),75195),
}
def local(w):
    return [2*a for a in w],[w[0]]+[a+b for a,b in zip(w,w[1:])]+[w[-1]]
def subsets(a):
    return {sum(t) for k in range(len(a)+1) for t in combinations(a,k)}
def bits(a):
    z=1
    for v in a:z|=z<<v
    return z
for k,(w,B) in G.items():
    P,Q=local(w)
    assert len(w)==k and sum(P)==sum(Q)==B-1
    assert subsets(P)&subsets(Q)=={0,B-1}
    assert bits(P)&bits(Q)==(1|(1<<(B-1)))
    print(k,B,len(subsets(P)),len(subsets(Q)))
def mixed(keys):
    W=[];M=1
    for k in keys:
        w,B=G[k]
        W += [M*a for a in w]
        M*=B
    P,Q=local(W)
    assert sum(P)==sum(Q)==M-1
    X=Counter([a%M for a in P]+[(-a)%M for a in Q])
    cover=Counter()
    for v,q in enumerate(Q):
        a=[-q,-q]
        if v>0:a.append(P[v-1])
        if v<len(P):a.append(P[v])
        assert sum(a)==0
        for t in a:cover[t%M]+=F(1,2)
    assert cover==X and sum(X.values())==2*len(W)+1
    # Independent whole-target subset-sum replay for manageable moduli.
    if M<=2000000:
        assert bits(P)&bits(Q)==(1|(1<<(M-1)))
for ks in ((4,5),(5,4),(4,4,4),(6,7),(11,11),(4,7,11)):
    mixed(ks)
print("all eight local gadgets and six mixed covers passed")
```
