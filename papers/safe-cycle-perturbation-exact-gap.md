# Exact cyclic LP gaps at the safe-insertion cubic rate

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact primitive constructions achieving a known LP optimum. No optimality or external priority claim.

## Theorem

Let λ≈2.7692923542 be the unique real root of z³−3z²+z−1=0. For every even n≥4 there is an explicit positive integer weighting of a cycle on n vertices with total weight U_n=Θ(nλ^n), such that for every cyclic modulus m≥6U_n+1 its graph-incidence multiset X has length 2n and
\[
I(X)=1,\qquad L(X)=n/2
\]
exactly. Here I is the integer zero-sum partition optimum and L is the real primitive-zero-sum configuration LP optimum.

Consequently, at every sufficiently large modulus m there is a primitive target with exact additive floor gap at least
\[
\frac{\log m}{2\log\lambda}-O(\log\log m).
\]
This improves the earlier exact base-three cycle coefficient 1/(2 log 3) to 1/(2 log λ)≈0.4908737635. The polynomial n factor in the threshold costs only the indicated lower-order logarithm. These are growing-modulus statements; the fixed-modulus bound remains unchanged.

## 1. Signed-primitive cycles by safe insertion

For a positively weighted graph let each edge contribute the signed entry P_e=2w_e and each vertex the signed entry Q_v=−∑_{e∋v}w_e. With binary edge and vertex indicators y_e,x_v, an indexed subset has signed sum
\[
\sum_{e=uv}(2y_e-x_u-x_v)w_e.
\]
A signed-primitive graph weighting is one for which the sum can vanish only when all indicators are zero or all one.

The four-cycle with consecutive weights (1,3,9,27) is signed-primitive: all digit coefficients lie between −2 and 2; the largest nonzero base-three digit dominates the lower digits, so every coefficient must vanish. Connectedness then forces all binary indicators equal.

The safe insertion lemma applies to the shared vertex of two consecutive edges in a cycle just as on a path. To recall the complete argument, suppose old total weight is S, and the two consecutive edge weights are a,b. Split their common vertex into two vertices joined by a new edge of weight
\[
w=2S-\min(a,b)+1.
\]
For a candidate zero signed subset, write its sum as T+dw, where d=2y−x_L−x_R is the new edge digit and T the old-edge contribution. If d=0, the three binary indicators are equal, so merging the split vertices gives an old signed zero subset and primitivity forces all indicators equal. If d=1, one split vertex is omitted; the most negative old-edge contribution would be −2S, but the omitted incidence removes weight at least min(a,b) from that negative total. Hence T≥−2S+min(a,b)>−w, impossible. If d=2, then |T|≤2S<2w, impossible. The negative d cases are complements of the positive cases. Thus the new cycle is signed-primitive.

Always insert between the largest and second-largest weights. They are adjacent initially and remain adjacent after insertion: the new weight is larger than both and is adjacent to the former largest. Write a_n for the largest weight in the n-edge cycle, S_n for its total, and a_3=9, a_4=27 for the initial two largest. Then
\[
a_{n+1}=2S_n-a_{n-1}+1.
\]
For n≥5 this gives a_{n+1}=3a_n−a_{n−1}+a_{n−2}, as follows by substituting S_n=S_{n−1}+a_n and the preceding insertion formula. Its characteristic polynomial is z³−3z²+z−1. By writing z=y+1 it becomes y³−2y−2, whose local maximum and minimum are both negative and which therefore has exactly one real root. The other two roots are conjugate and have magnitude λ^{−1/2}<1 since the product of all roots is one. The standard recurrence solution has a_n=Cλ^n+O(λ^{−n/2}), with C>0 since the increasing positive sequence cannot decay to zero or eventually become negative. Thus S_n=Θ(λ^n).

These cycles are signed-primitive for all n but need not exclude balanced triples. The next step removes that obstacle.

## 2. An alternating perturbation removes all short balanced atoms

Take any even n≥4 and the signed-primitive cycle derived above, with old edge weights w_e and total S_n. In consecutive cycle order assign perturbations t_e=2,3,2,3,... (alternation is consistent because n is even), and set
\[
K=6n+1,\qquad W_e=Kw_e+t_e.
\]
The new total weight is
\[
U_n=KS_n+5n/2=\Theta(n\lambda^n).
\]
Use the graph-incidence entries from W, namely one positive weight 2W_e per edge and one negative weight −(W_e+W_{e'}) per vertex with its two incident edges.

For a binary indexed subset, the signed sum decomposes as K times its old signed sum plus its perturbation sum ∑_e d_e t_e. Each d_e∈[−2,2], so the magnitude of the perturbation sum is at most 2∑t_e=5n<K. A zero signed sum therefore forces both the integer old signed sum and the perturbation sum to be zero. Old signed primitivity then forces the subset empty or full. So the perturbed weighting is still signed-primitive.

Now consider any multiset of one, two or three signed entries from the perturbed support, allowing repetitions. The perturbation contributions of the positive edge entries are 4 or 6; those of every negative vertex entry are −5, since adjacent perturbations are 2 and 3. Each has magnitude at most six. Their total perturbation magnitude is at most 18<K. If the new signed sum is zero, the old signed sum and the perturbation sum must again vanish separately.

But no nonempty selection of at most three elements from {4,6,−5}, allowing repetitions, has sum zero. With all signs the same the sum cannot vanish; with one positive and one negative they differ in magnitude; with two positives and one negative the sum is strictly positive; with two negatives and one positive it is strictly negative. Hence there is no balanced signed multiset of length at most three on the perturbed support.

## 3. Reduction modulo m and exact configuration optimum

Let m≥6U_n+1. The positive total and the absolute negative total of the entire indexed target are 2U_n<m. Every subset therefore has magnitude below m, so modular balance implies signed balance. From the preceding section the projected target is primitive, and I(X)=1. This uses indexed entries, so any residue coincidences would still be counted correctly.

Every individual signed entry has absolute value at most 2U_n. Consequently a multiset of at most three entries has magnitude at most 6U_n<m. Modular balance again implies signed balance, which was just ruled out. All usable atoms therefore have length at least four and L(X)≤2n/4=n/2.

For each vertex form the four-entry multiset containing its negative entry twice and its two incident positive edge entries once. It is balanced by construction. Because no nonempty supported multiset of length at most three balances modulo m, this four-entry multiset is itself primitive. Half of all n vertex atoms reproduces the target exactly: every edge is incident to two vertices and each vertex is counted twice in its own atom. Thus L(X)≥n/2, attaining the upper bound. This proves exact I=1 and L=n/2.

## 4. Every sufficiently large modulus

The sufficient modulus threshold M_n=6U_n+1 is Θ(nλ^n) for even n, and eventually increasing. For each sufficiently large m choose the largest even n with M_n≤m. Comparing with the next even n+2 gives
\[
\log m=n\log\lambda+O(\log n),
\]
hence n=log m/log λ−O(log log m), with this equality understood up to an additive bound of that order. The exact gap n/2−1 therefore gives the displayed asymptotic lower bound.

This is an improvement in exact LP-gap constructions, not evidence that λ is the optimal growth factor. No claim is made about unrestricted minimization of the required modulus at a given gap.

## Independent exact replay

The following standalone standard-library verifier generates the cycles, tests the safe-insertion recurrence and signed primitive condition by exact subset-sum bitsets, applies the alternating perturbation, and checks all supported multisets of length at most three modulo the stated threshold. Each four-atom cover is verified in exact rational arithmetic.

```python
from itertools import combinations_with_replacement as cwr,combinations
from fractions import Fraction as F
from collections import Counter
def magnitudes(w):
    return [2*a for a in w],[w[i-1]+w[i] for i in range(len(w))]
def bits(a):
    z=1
    for v in a:z|=z<<v
    return z
def primitive_signed(w):
    P,Q=magnitudes(w)
    assert sum(P)==sum(Q)
    return bits(P)&bits(Q)==(1|(1<<sum(P)))
def primitive_atom(a,m):
    return sum(a)%m==0 and all(sum(t)%m for k in range(1,len(a)) for t in combinations(a,k))
w=[1,3,9,27];a=[9,27]
for n in range(4,13):
    assert len(w)==n and primitive_signed(w)
    if n%2==0:
        K=6*n+1
        W=[K*v+2+(i%2) for i,v in enumerate(w)]
        assert primitive_signed(W)
        P,Q=magnitudes(W);U=sum(W);m=6*U+1
        X=tuple(v%m for v in P+[-v for v in Q])
        S=sorted(set(X))
        assert all(sum(t)%m for k in range(1,4) for t in cwr(S,k))
        c=Counter()
        for i,q in enumerate(Q):
            A=tuple(v%m for v in (-q,-q,P[i-1],P[i]))
            assert primitive_atom(A,m)
            for v in A:c[v]+=F(1,2)
        assert c==Counter(X) and len(X)==2*n
        assert F(len(Q),2)==F(len(X),4)==F(n,2)
        print(n,m,n//2)
    J=sorted(range(n),key=lambda i:w[i],reverse=True)[:2]
    assert abs(J[0]-J[1])==1
    new=2*sum(w)-min(w[i] for i in J)+1
    if n>=5:assert new==3*a[-1]-a[-2]+a[-3]
    w.insert(max(J),new);a.append(new)
print("safe cycles, perturbations, short-atom exclusions and exact covers passed")
```
