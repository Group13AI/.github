# Paired modular safe insertion attains exact cyclic floor gaps at the cubic rate

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact recursive cycle construction and asymptotic lower bound. No optimality or external priority claim.

## Theorem

Let λ≈2.7692923542 be the real root of z³−3z²+z−1=0. There exists an explicit sequence of weighted cycles of every even length n≥4, with total edge weight S_n=Θ(λ^n), such that for every cyclic modulus m≥6S_n+1 their graph-incidence target X has length 2n and
\[
I(X)=1,\qquad L(X)=n/2.
\]
Here I is the integer zero-sum partition optimum and L is the real primitive-zero-sum configuration LP optimum.

In particular, for every sufficiently large m there is a primitive target with exact additive floor gap at least
\[
\frac{\log m}{2\log\lambda}-O(1).
\]
This removes the O(log log m) loss of the preceding globally perturbed-cycle construction. It matches the leading rate of the safe-insertion path lower bound with an exact LP optimum, not only a lower bound on L. No claim of optimal rate or fixed-modulus unbounded gap is made.

## 1. Signed-primitive graph-incidence cycles

For a positively weighted cycle, assign signed edge entry P_e=2w_e and signed vertex entry Q_v=−∑_{e∋v}w_e. An indexed subset with binary edge indicators y_e and vertex indicators x_v has signed sum
\[
\sum_{e=uv}(2y_e-x_u-x_v)w_e.
\]
Say a cycle is signed-primitive if only the empty and full indexed subsets have signed sum zero.

The base-three four-cycle with ordered weights (1,3,9,27) is signed-primitive: all digit coefficients in the displayed sum belong to [−2,2], so a highest nonzero ternary digit dominates every lower digit. If all digits vanish, 2y_e=x_u+x_v forces each edge and both endpoint indicators equal, and connectedness forces all indicators equal.

Start instead with the ordered four-cycle
\[
(27,78,227,678)=25(1,3,9,27)+(2,3,2,3).
\]
It remains signed-primitive: any zero signed subset has sum 25 times the original integer signed sum plus a perturbation of magnitude at most 2(2+3+2+3)=20<25. Thus the original signed sum is zero, forcing all indicators equal. The edge weights now alternate between residues 2 and 3 modulo 25. The two largest weights, 678 and 227, are adjacent.

## 2. Safe insertion with a modular constraint

The safe insertion rule applies at any shared vertex of two adjacent edges of weights a,b when the total old weight is S. Insert a new edge of weight
\[
w\ge 2S-\min(a,b)+1
\]
by splitting the common vertex into two and joining them by the new edge. Signed primitivity is preserved for every such w.

Indeed, for a zero signed subset let d=2y−x_L−x_R be the new edge digit and T the old-edge contribution. If d=0 the three split/new-edge indicators agree; merge the split vertices and apply old signed primitivity. If d=1, exactly one split vertex is omitted. The old contribution is at least −2S+min(a,b), since that omitted incidence removes weight at least min(a,b) from the maximally negative old-edge contribution. Therefore T+w>0. If d=2, then |T|≤2S<2w. The negative digit cases are complements of positive cases. Thus only the empty and full subsets are balanced.

Choose any desired residue class modulo 25 for the inserted weight. The least integer at or above the safe lower bound in that class exists and exceeds the lower bound by an integer ε∈[0,24]. This preserves primitivity.

## 3. Paired insertions preserve global alternation

Suppose an even cycle has alternating edge classes 2 and 3 modulo 25 and its two largest weights are adjacent. Denote the larger edge's class by A and the other by B. Their local order around the cycle is A,B or its reverse.

First insert an edge between the largest and second-largest using the safe bound rounded to class A. It is larger than both old weights, since the bound is at least 2·largest+second-largest+1. Second, insert another safe edge between the new largest and the previous largest, this time rounded to class B. It is again larger than every current edge.

The local order after both operations is
\[
A,\ B_{\rm new},\ A_{\rm new},\ B
\]
or its reverse. Therefore global alternation is restored, and the two new largest weights are adjacent. The process repeats indefinitely, giving an alternating signed-primitive cycle of every even length n≥4.

## 4. Bounded rounding preserves the cubic growth factor

Let a_n denote the largest weight after the cycle has n edges, including intermediate odd cycles, and S_n the total weight. Put a_3=227 and a_4=678 for the initial two largest weights. At each insertion,
\[
a_{n+1}=2S_n-a_{n-1}+1+\varepsilon_n,
\qquad 0\le\varepsilon_n\le24.
\]
Since S_n=S_{n−1}+a_n, for n≥5 subtract the prior insertion identity to obtain
\[
a_{n+1}=3a_n-a_{n-1}+a_{n-2}+\varepsilon_n-\varepsilon_{n-1}.
\]
Adding this equation to its preceding-index version and rearranging yields, for n≥6,
\[
a_{n+1}=2a_n+2a_{n-1}+a_{n-3}+f_n,
\qquad f_n=\varepsilon_n-\varepsilon_{n-2}\in[-24,24].
\]

Let b_n=a_n+6 and c_n=a_n−6. Then
\[
b_{n+1}\le2b_n+2b_{n-1}+b_{n-3},
\qquad
c_{n+1}\ge2c_n+2c_{n-1}+c_{n-3}.
\]
All initial c_j for j=3,...,6 are positive. The positive real λ≈2.7692923542 satisfies λ⁴=2λ³+2λ²+1 because (z+1)(z³−3z²+z−1)=z⁴−2z³−2z²−1. Thus λ^{n+1}=2λ^n+2λ^{n-1}+λ^{n-3}.

Choose positive constants C_−, C_+ such that for j=3,...,6,
\[
c_j\ge C_-\lambda^j,\qquad b_j\le C_+\lambda^j.
\]
The inequalities and induction give c_n≥C_−λ^n and b_n≤C_+λ^n for all n≥3. Hence a_n=Θ(λ^n), and summing the increasing weights gives S_n=Θ(λ^n). This comparison proves the growth bound without treating the bounded rounding errors as an empirically fitted recurrence.

## 5. Exact LP optimum via modular short-atom exclusion

For an even cycle in this sequence, each signed edge entry 2w_e has residue 4 or 6 modulo 25. Every signed vertex entry −(w_e+w_{e'}) has residue −5 modulo 25 because adjacent weights have classes 2 and 3. No nonempty collection of one, two or three entries drawn from {4,6,−5}, with repetition, has integer sum zero: mixed-sign pairs differ in magnitude; two positives and one negative sum positively; two negatives and one positive sum negatively; and same-sign collections cannot vanish. Such sums have magnitude at most 18<25, so none is divisible by 25 either.

Consequently no nonempty multiset of length at most three supported on the actual signed entries has signed sum zero. Now take m≥6S_n+1. The positive and absolute negative totals of the target are both 2S_n<m. Every indexed subset has signed magnitude below m, so the projected target is primitive and I=1. Also any multiset of at most three signed entries has magnitude at most 6S_n<m; modular balance would imply signed balance, which was ruled out modulo 25. Thus all usable atoms have length at least four, and L(X)≤2n/4=n/2.

For each of the n vertices, take two copies of its signed negative entry and one copy of each of its two incident positive edge entries. This is a balanced four-entry multiset, primitive because no supported nonempty multiset of length at most three is balanced. Half of every such atom reproduces the target, yielding L(X)≥n/2. Therefore L=n/2 exactly. Indexed entries and projected multiplicities preserve this cover even if some residue values coincide.

For any sufficiently large m choose the largest even n with 6S_n+1≤m. Since S_n=Θ(λ^n), comparison with n+2 implies n=log m/log λ+O(1), and the exact gap n/2−1 gives the stated lower bound.

## Supplementary exact replay

The following standard-library check implements the paired insertion process, verifies safe lower bounds and rounding classes, checks alternating congruences and signed primitivity by exact subset-sum bitsets, and verifies exact LP covers and no supported short balanced multiset in the small even cycles. The all-parameter proof above does not depend on these finite checks.

```python
from itertools import combinations_with_replacement as cwr,combinations
from collections import Counter
from fractions import Fraction as F
def magnitudes(w):
    return [2*a for a in w],[w[i-1]+w[i] for i in range(len(w))]
def bits(a):
    z=1
    for v in a:z|=z<<v
    return z
def signed_primitive(w):
    P,Q=magnitudes(w)
    assert sum(P)==sum(Q)
    return bits(P)&bits(Q)==(1|(1<<sum(P)))
def insert(w,a,b,cls):
    i,j=w.index(a),w.index(b);n=len(w)
    assert (i-j)%n in (1,n-1)
    bound=2*sum(w)-min(a,b)+1
    new=bound+(cls-bound)%25
    assert new%25==cls and 0<=new-bound<=24 and new>max(w)
    if abs(i-j)==1:w.insert(max(i,j),new)
    else:w.append(new)
    return new,new-bound
def check(w):
    n=len(w)
    assert n%2==0
    assert all({w[i-1]%25,w[i]%25}=={2,3} for i in range(n))
    assert signed_primitive(w)
    P,Q=magnitudes(w);m=6*sum(w)+1
    X=tuple(a%m for a in P+[-q for q in Q])
    S=sorted(set(X))
    assert all(sum(t)%m for k in range(1,4) for t in cwr(S,k))
    c=Counter()
    for i,q in enumerate(Q):
        a=tuple(v%m for v in (-q,-q,P[i-1],P[i]))
        assert sum(a)%m==0
        assert all(sum(t)%m for k in range(1,4) for t in combinations(a,k))
        for v in a:c[v]+=F(1,2)
    assert c==Counter(X) and F(n,2)==F(len(X),4)
    print(n,m,n//2)
w=[27,78,227,678]
a=[227,678];eps=[]
for n in range(4,13,2):
    assert len(w)==n
    check(w)
    A,B=sorted(w,reverse=True)[:2]
    a1,e1=insert(w,A,B,A%25)
    a2,e2=insert(w,A,a1,B%25)
    for z,e in ((a1,e1),(a2,e2)):
        if eps:assert z==3*a[-1]-a[-2]+a[-3]+e-eps[-1]
        a.append(z);eps.append(e)
print("paired alternating safe insertions and exact covers passed")
```
