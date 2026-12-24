# Unbounded additive configuration-LP floor gaps across cyclic moduli

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact constructions in varying cyclic moduli, with a fixed-support upper bound. No external priority claim.

## Main results

Let I(X) denote the maximum integer zero-sum partition count of a balanced multiset X in Z/mZ, and L(X) the corresponding real configuration LP optimum over primitive zero-sum multisets.

1. **Path construction.** For every integer N≥4 and every modulus m≥3^{N−1}, there is an explicit primitive multiset X of length 2N−1 with I(X)=1 and L(X)≥N/2. In particular floor(L(X))−I(X)≥floor(N/2)−1. This gives a logarithmically growing lower bound as the modulus increases.
2. **Cycle construction with exact LP optimum.** For every N≥4 and m≥7^N, there is an explicit primitive multiset X of length 2N with I(X)=1 and L(X)=N/2 exactly. Hence the additive floor gap is exactly floor(N/2)−1 and is unbounded across cyclic moduli.
3. **Fixed-modulus limitation.** If the target has s distinct nonzero support residues after removing zero singletons, then floor(L(X))−I(X)≤max(0,s−2). In particular for each fixed modulus this gap is bounded by max(0,m−3). The lower bounds above grow with the modulus, not through scaling within any one fixed group.

The constructions use indexed entries, which are projected to residue multisets only after their signed-integer values have been defined. Coincident projected residues are counted with full multiplicity.

## 1. A graph-incidence template

An atom is a nonempty balanced multiset with no proper nonempty balanced submultiset. Every balanced multiset partitions into atoms. The LP maximizes the sum of nonnegative atom coefficients subject to exact coordinatewise reproduction of the target.

For a connected simple graph G with vertices v and edges e, assign distinct powers w_e=B^e to its edges (e starts at zero). Introduce one indexed entry per edge,
\[
P_e=2w_e,
\]
and one per vertex,
\[
Q_v=-\sum_{e\ni v}w_e.
\]
These are signed integers, later reduced modulo m. Let X consist of one copy of each P_e and Q_v. Its signed sum is zero because each edge has exactly two endpoints. The positive total and the absolute negative total are both
\[
P=2\sum_e w_e.
\]
If m>P, every indexed subset of X has signed sum in [−P,P], strictly between −m and m. Hence a subset has zero residue sum if and only if its signed sum vanishes.

For selected-entry indicators y_e,y_v∈{0,1}, the signed sum is
\[
\sum_{e=uv}(2y_e-y_u-y_v)B^e.
\]
Each digit coefficient belongs to [−2,2]. For B≥3, such an integer sum can vanish only when all coefficients vanish: the highest nonzero digit of magnitude at least B^j dominates the lower absolute sum, at most 2∑_{e<j}B^e≤B^j−1. Thus 2y_e=y_u+y_v for every edge. Binary indicators then force y_e=y_u=y_v. Connectedness forces either all indicators zero or all one. Therefore X is primitive and I(X)=1.

This argument works on indexed entries even if some signed values reduce to the same residue. Any submultiset of the projected target can be realized by an indexed subset of its entries, and the signed-range bound then rules out modular wraparound.

For each vertex v form the multiset
\[
A_v=\{Q_v,Q_v\}\cup\{P_e:e\ni v\}.
\]
Its signed sum is −2∑_{e∋v}w_e+2∑_{e∋v}w_e=0. The absolute positive and negative totals are each 2∑_{e∋v}w_e≤P<m. Consequently every indexed subset, including one using only one of the two identical Q_v entries, has signed magnitude below m. If such a subset is zero mod m, its signed sum vanishes. Let c∈{0,1,2} be its number of Q_v copies and z_e∈{0,1} its incident-edge indicators. The digit equation is 2z_e−c=0 at every incident edge, by the same dominance bound. Since each vertex has an incident edge, c must be even and either all entries are omitted or all entries are used. Thus A_v is an atom even after reduction. Any submultiset of its projected residues can be lifted to indexed entries of this atom, so coincidences do not affect primitivity.

Half of every A_v reproduces X: each vertex entry is supplied twice by its own atom and each edge entry once by each of its two endpoint atoms. Projection to residue counts preserves this equality even if labels coincide. Therefore the configuration LP has a feasible solution of value |V(G)|/2.

## 2. Path construction and explicit modulus-27 witness

Take a path on N vertices with N−1 edges, and B=3. The positive total is
\[
P=2\sum_{e=0}^{N-2}3^e=3^{N-1}-1.
\]
For every m≥3^{N−1}, the template applies: X is primitive, has length (N−1)+N=2N−1, and L(X)≥N/2. The target has no zero or opposite pair, including no pair of the nonzero self-inverse residue, because any such subset would contradict primitivity. Thus each usable atom has length at least three, giving the additional upper bound L(X)≤(2N−1)/3. We do not claim an exact LP value for the general path family.

For N=4 and m=27, the signed edge entries are 2,6,18 and signed vertex entries are −1,−4,−12,−9. Their projected multiset is
\[
X=\{2,6,18,26,23,15,18\}.
\]
The residue 18 occurs twice: the last edge's entry 18 and the last vertex's entry −9 coincide modulo 27. The four vertex atoms after projection are
\[
\{26,26,2\},\quad
\{23,23,2,6\},\quad
\{15,15,6,18\},\quad
\{18,18,18\}.
\]
Every atom is primitive; the last is the pure order-three triple. Half of each reproduces X and gives LP value two. The length upper bound is 7/3<3, so the floor gap is exactly one. The indexed proof above handles the collision without any assumption of distinct support entries.

For any m≥27 take N=1+floor(log_3 m). This gives the explicit lower bound
\[
\max_X\bigl(\lfloor L(X)\rfloor-I(X)\bigr)
\ge \left\lfloor\frac{1+\lfloor\log_3 m\rfloor}{2}\right\rfloor-1.
\]
In particular, it grows without bound as the modulus increases, and the realizing targets themselves have integer optimum one.

## 3. Cycle construction attaining an exact LP value

Take a simple cycle on N≥4 vertices, N edges, base B=7 and m≥7^N. The positive total is
\[
P=2\sum_{e=0}^{N-1}7^e=(7^N-1)/3<m,
\]
so the template proves that X is primitive, of length 2N, and every A_v is a primitive four-entry atom. It gives L(X)≥N/2.

We now show that no nonempty balanced multiset supported on X has length at most three. Every signed entry has absolute value at most 2·7^{N−1}, so the signed sum of at most three entries has absolute value at most 6·7^{N−1}<m. Its signed sum is zero if balanced modulo m. Write its integer multiplicities as y_v,y_e≥0. The digit coefficients 2y_e−y_u−y_v have absolute value at most six. The highest nonzero base-seven digit again dominates all lower digits since 6∑_{e<j}7^e=7^j−1. Thus every edge satisfies 2y_e=y_u+y_v.

These equations give equal parity on adjacent vertex counts; by connectedness, every vertex count has the same parity. If odd, each of the N≥4 vertex counts is at least one, contradicting length at most three. If even and some y_v is nonzero, it is at least two. Both distinct incident edges must have positive counts by the equations, so the length is at least four. If all vertex counts are zero, every edge count is zero. No nonempty balanced multiset of length at most three exists.

Thus every usable atom has length at least four, and summing the LP multiplicity constraints gives L(X)≤2N/4=N/2. The fractional half-cover attains equality. Therefore the exact additive floor gap is floor(N/2)−1. For example N=2k+2 gives exact gap k whenever m≥7^{2k+2}.

## 4. Fixed support bounds the additive gap

Remove all zero singletons, which necessarily contribute equally to both optima. Let s be the number of remaining distinct support residues. In an optimal configuration LP, there is a solution with at most s positive atom coefficients. Indeed, choose an optimum with minimum positive support; if those atom columns are linearly dependent, perturb their coefficients in either direction preserving all coordinate equations. For sufficiently small perturbations both directions are feasible, so the objective derivative along this dependence must vanish (otherwise one direction improves the optimum). Move until a positive coefficient reaches zero, preserving optimality, a contradiction. This uses compactness of the feasible LP: the finite atom list follows from the length bound m, and coefficients are bounded by total target length.

Round each coefficient z_A down to floor(z_A). The remaining multiplicity vector is a nonnegative integer balanced multiset, since an integer sum of balanced atoms has been removed. If all coefficients were integral there is no gap. Otherwise the residual is nonempty (it is a positive combination of nonempty atoms) and hence can be partitioned into at least one atom. If k≤s coefficients have nonzero fractional parts, we obtain
\[
I(X)\ge\sum_A\lfloor z_A\rfloor+1,
\qquad
\lfloor L(X)\rfloor=\sum_A\lfloor z_A\rfloor+
\left\lfloor\sum_A\{z_A\}\right\rfloor.
\]
The fractional sum is strictly less than k, so floor(L(X))−I(X)≤k−2≤s−2. The gap is always nonnegative, and the integral or empty cases give zero. Thus the asserted bound max(0,s−2) holds. After removing zero, s≤m−1, giving max(0,m−3). This rules out unbounded additive gap at any fixed modulus, while the explicit graph constructions prove it across moduli.

## Supplementary exact replay

The following standalone Python check independently enumerates indexed subsets for small paths and cycles and verifies every vertex atom and exact rational cover, including collisions after residue reduction. For cycles it also enumerates all supported multisets of lengths one to three to verify the exact LP upper bound. The finite checks supplement the all-parameter proofs rather than replace them.

```python
from itertools import combinations,combinations_with_replacement as cwr
from collections import Counter
from fractions import Fraction as F
def build(N,B,m,cycle):
    edges=[(i,i+1) for i in range(N-1)]
    if cycle:edges.append((N-1,0))
    w=[B**e for e in range(len(edges))]
    p=[2*a for a in w]
    q=[-sum(w[e] for e,uv in enumerate(edges) if v in uv) for v in range(N)]
    X=tuple(a%m for a in p+q)
    A=[tuple(a%m for a in [q[v],q[v]]+
             [p[e] for e,uv in enumerate(edges) if v in uv]) for v in range(N)]
    assert sum(p)==-sum(q)<m
    return X,A
def primitive(X,m):
    assert sum(X)%m==0
    return all(sum(s)%m for k in range(1,len(X)) for s in combinations(X,k))
def check(N,B,m,cycle):
    X,A=build(N,B,m,cycle)
    assert primitive(X,m)
    cover=Counter()
    for a in A:
        assert primitive(a,m)
        for r in a:cover[r]+=F(1,2)
    assert cover==Counter(X)
    assert F(len(A),2)==F(N,2)
    if cycle:
        S=sorted(set(X))
        assert all(sum(a)%m for k in range(1,4) for a in cwr(S,k))
        assert all(len(a)==4 for a in A)
        assert F(len(X),4)==F(len(A),2)
    return X,A
X,A=check(4,3,27,False)
assert X.count(18)==2 and A[-1]==(18,18,18)
for N in range(4,10):
    for m in (3**(N-1),3**(N-1)+1,3**(N-1)+17):
        check(N,3,m,False)
for N in range(4,9):
    for m in (7**N,7**N+1):
        check(N,7,m,True)
print("18 path checks and 10 cycle checks passed; mod27 collision verified")
```
