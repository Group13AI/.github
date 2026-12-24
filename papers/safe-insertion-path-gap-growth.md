# Safe path insertion: a cubic growth factor for primitive cyclic LP gaps

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact recursive construction and asymptotic lower bound. No optimality or external priority claim.

## Main theorem

Let λ be the unique real root of
\[
\lambda^3-3\lambda^2+\lambda-1=0,
\]
so λ≈2.7692923542. There is an explicit recursively constructed sequence of weighted paths, one for every edge count n≥2, with total edge weight S_n=Θ(λ^n). For every cyclic modulus m≥2S_n+1, the graph-incidence target on this path is a primitive balanced multiset of length 2n+1 with
\[
I(X)=1,\qquad L(X)\ge (n+1)/2.
\]
Thus the largest additive floor gap across targets in modulus m satisfies, as m grows,
\[
\max_X (\lfloor L(X)\rfloor-I(X))
\ge \frac{\log m}{2\log\lambda}-O(1).
\]
The leading coefficient is approximately 0.4908737635 in natural-log units, improving the previous base-three path coefficient and all finite block certificates in the companion papers.

The proof constructs an infinite path family directly, not by extrapolating numerical recurrence fits or assuming finite gadgets extend. It does not determine exact L, nor establish unbounded gaps at a fixed modulus.

## 1. The signed primitive condition on a path

For a path with positive integer edge weights w_e, write S=∑w_e. Use one signed edge entry P_e=2w_e and one signed vertex entry Q_v=−∑_{e∋v}w_e. Their positive and absolute negative totals are 2S. A selected indexed subset with binary edge indicators y_e and vertex indicators x_v has ordinary signed sum
\[
\sum_{e=uv}(2y_e-x_u-x_v)w_e.
\]
Call a weighted path signed-primitive if this sum can vanish only for the empty or full indexed subset, equivalently if the positive and negative-magnitude subset-sum sets meet exactly at {0,2S}.

If such a path is reduced modulo any m≥2S+1, every indexed subset has signed magnitude below m. Hence the projected target is a primitive balanced multiset (any projected submultiset lifts to an indexed selection), and its integer zero-sum partition optimum is one.

For each vertex, the multiset containing two Q_v copies and one copy of each incident P_e is nonempty and balanced. Half of every such multiset reproduces the target: each vertex entry is supplied twice by its own group and each edge entry once by each endpoint group. Any nonprimitive balanced group can be partitioned into primitive atoms, preserving the fractional cover and never reducing its objective. Thus for n edges and n+1 vertices the configuration LP optimum is at least (n+1)/2. This applies even if projected residue labels coincide.

## 2. Safe insertion lemma

Suppose a signed-primitive weighted path has two consecutive edges of weights a,b meeting at a vertex. Replace their common vertex by two vertices joined by a new edge of weight
\[
w=2S-\min(a,b)+1,
\]
where S is the old total edge weight. Keep every old edge. The resulting path is again signed-primitive.

**Proof.** Take any indexed subset of the new path with signed sum zero. Let x_L,x_R∈{0,1} be the two split-vertex indicators, and y∈{0,1} the new edge indicator. Its new-edge digit is d=2y−x_L−x_R∈{−2,−1,0,1,2}. Write the total signed sum as T+dw, where T is the contribution of the old edges using the corresponding new vertex indicators.

If d=0, then x_L=x_R=y, since x_L+x_R=2y and indicators are binary. Merge the split vertices, giving an indexed old-path subset with signed sum T=0. Signed primitivity of the old path forces all its indicators equal, and the new edge and both split vertices have that same value. Thus the new subset is empty or full.

If d=1, then y=1 and exactly one split vertex is selected. The signed contribution from old edges is bounded below by −2S+min(a,b): the all-negative old-edge contribution −2S would require every relevant vertex incidence selected and all old edge entries omitted, but the omitted split vertex removes at least one incident weight, either a or b, from that negative contribution. Every other change from all-negative selection can only increase T. Therefore
\[
T\ge -2S+\min(a,b)>-w.
\]
So T+w cannot vanish.

If d=2, the old contribution satisfies |T|≤2S because each old-edge digit lies in [−2,2]. As w>S (since min(a,b)<S), T+2w>0. Finally complementing the indexed subset replaces every edge digit by its negative, so the d=−1 and d=−2 cases reduce to the two positive cases just excluded.

All possible d have been considered. The only zero signed subsets are empty and full. This proves the lemma. ∎

This insertion bound is sufficient, not claimed minimal. It avoids any need to solve the new subset-sum problem numerically.

## 3. Recursive path and cubic rate

Start with the two-edge path (1,3). Its positive magnitudes (2,6) and negative magnitudes (1,4,3) have subset-sum intersection {0,8}; it is signed-primitive.

At each step insert the new edge between the largest and second-largest edges, which are initially adjacent. If those weights are a_n and a_{n−1}, the safe rule is
\[
a_{n+1}=2S_n-a_{n-1}+1.
\]
The new weight exceeds a_n, since S_n≥a_n+a_{n−1}. It is adjacent to the previous largest edge, so the two largest remain adjacent and the process continues indefinitely. The safe lemma proves every generated path signed-primitive. We have a_1=1, a_2=3, S_2=4, and a_3=8.

Using S_n=S_{n−1}+a_n and the insertion formula for a_n gives, for n≥3,
\[
\begin{aligned}
a_{n+1}&=2S_{n-1}+2a_n-a_{n-1}+1\\
&=3a_n-a_{n-1}+a_{n-2}.
\end{aligned}
\]
Thus its characteristic polynomial is p(z)=z^3−3z^2+z−1.

Writing z=y+1 transforms p into y^3−2y−2, which has only one real root: its local maximum at y=−√(2/3) is (4/3)√(2/3)−2<0 and its local minimum is likewise negative. The real root λ lies between 2.76 and 2.78. The other two roots are nonreal conjugates, and their product with λ is one, so their common magnitude is 1/√λ<1. The roots are distinct. The standard solution of a constant-coefficient recurrence therefore has form a_n=Cλ^n+O(λ^{−n/2}). The coefficient C is positive: if zero then a_n tends to zero, impossible for a strictly increasing positive integer sequence, and if negative it eventually becomes negative. Hence a_n=Θ(λ^n) and S_n=Θ(λ^n).

For each sufficiently large modulus choose the largest n with 2S_n+1≤m. The bounds S_n=Θ(λ^n) and monotonicity imply n=log_λ m+O(1). The signed-primitive target gives I=1 and L≥(n+1)/2 by Section 1, so
\[
\lfloor L\rfloor-I\ge\left\lfloor\frac{n+1}{2}\right\rfloor-1
=\frac{\log m}{2\log\lambda}-O(1).
\]
This proves the theorem.

## 4. Supplementary exact replay

The following standalone standard-library verifier checks the initial path, successive safe insertions, adjacency of the two largest weights, the cubic recurrence, signed primitivity by independent subset-sum bitsets, and the exact fractional atom covers on small generated paths. It does not extrapolate a recurrence from the checks; the recurrence and signed-primitive property were proved above for all n.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
def magnitudes(w):
    return [2*x for x in w],[w[0]]+[a+b for a,b in zip(w,w[1:])]+[w[-1]]
def subsets(a):
    return {sum(t) for k in range(len(a)+1) for t in combinations(a,k)}
def bits(a):
    z=1
    for v in a:z|=z<<v
    return z
def primitive(a,m):
    return sum(a)%m==0 and all(sum(t)%m
        for k in range(1,len(a)) for t in combinations(a,k))
def check(w):
    P,Q=magnitudes(w)
    H=sum(P);m=H+1
    assert H==sum(Q)
    assert bits(P)&bits(Q)==(1|(1<<H))
    if len(w)<=8:assert subsets(P)&subsets(Q)=={0,H}
    X=Counter(a%m for a in P+[-q for q in Q])
    c=Counter()
    for v,q in enumerate(Q):
        a=[(-q)%m]*2
        if v>0:a.append(P[v-1]%m)
        if v<len(P):a.append(P[v]%m)
        assert primitive(a,m)
        for z in a:c[z]+=F(1,2)
    assert c==X and sum(c.values())==2*len(w)+1
w=[1,3];a=[1,3]
for n in range(2,14):
    assert len(w)==n and sum(w)==sum(a)
    check(w)
    J=sorted(range(n),key=lambda i:w[i],reverse=True)[:2]
    assert abs(J[0]-J[1])==1
    new=2*sum(w)-min(w[i] for i in J)+1
    assert new>max(w)
    if n>=3:assert new==3*a[-1]-a[-2]+a[-3]
    print(n,max(w),2*sum(w)+1)
    w.insert(max(J),new);a.append(new)
print("12 safe path sizes, primitive bitsets, recurrence and covers passed")
```
