# Sparse-leaf compression versus scaled gap: exact class discounts and eventual periods

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact structural refinement of the star-core class-price theorem. No external priority claim.

## Main results

Use an admissible star-core construction with d=s−2, k leaf offsets c_i>0, core length ℓ=d+1−k≥3, hub degree parameter E=k+1<d,
\[
\rho=\sum_i\frac{c_i}{d+c_i},\qquad
\delta=1-\rho-\frac1{d+1}>0.
\]
Let X be its primitive sharp-gap target. The preceding exact class theorem gives L(tX)=td and a finite computation of the minimum dual price w_j of a nonempty balanced vector in each nonzero fractional lattice class j modulo d. Define the class discount h_j=d+1−j−w_j.

**Universal star-core facts:**
\[
0\le h_j\le k,\quad h_1=k,\quad h_1\ge h_2\ge\cdots\ge h_{d-1}.
\]
Thus class one's minimum dual price is exactly d−k for every admissible star-core construction.

**Sparse-leaf period theorem.** Put c_max=max c_i and B=floor((k+1)/δ). Suppose
\[
c_{\max}B<d,\qquad 2(kc_{\max}+k)<d+1.
\tag{S}
\]
Then the discounts have the direct counting formula
\[
h_j=\max_{0\le C\le k}
\left(\#\{i:c_i C\ge j\}+\mathbf1_{C\ge j}-C\right),
\]
and the exact eventual scaled gap period is
\[
\Delta_0=0,\qquad \Delta_j=d-j-h_j\quad(1\le j<d).
\]
In particular for every t≡1 mod d with t≥d+1 the gap is exactly d−k−1. The original primitive target has gap d−1, so each compressed leaf removes exactly one unit from the large-scale class-one gap.

The factorial-offset compression family satisfies (S) for every k≥3. The prime-window compression family satisfies (S) for all sufficiently large parameters. Thus their modulus saving and class-one scaled-gap tradeoff are both exact. No scaled period is claimed by this sparse theorem when its stated conditions fail.

## 1. Fractional class minimum formula recalled

For nonzero class j, write any balanced nonnegative supported vector as A(g_j+z), with integer shifts z, where g_j has ordinary coordinates 1−j/d and hub coordinate j/d. Its dual price is d+1−j+∑z.

The previous exact star-core class theorem proves that a minimum is attained with nonnegative integer hub shift C=z_h in the bounded range 0≤C≤B; negative shifts cannot strictly improve the zero-shift vector.

For fixed C, the minimal leaf shifts are z_i=−k_i(C), where
\[
k_i(C)=\left\lfloor\frac{d+c_i-j+c_i C}{d+c_i}\right\rfloor,
\]
and minimum core sum is given by backward greedy shifts
\[
z_{v}=-\left\lfloor\frac{b_v+z_{\rm next}}{D_v}\right\rfloor,
\]
starting at successor C. Here internal core b_v=2d−2j,D_v=2d−1; last core b_v=d+1−j,D_v=d+1. The simultaneous minima are feasible including the hub row.

For an independent lower estimate on their total shift, any negative core shift except the last may be paired with a distinct positive successor of at least its magnitude (by its row inequality). Thus core sum is at least −k_ℓ(C), where
\[
k_\ell(C)=\left\lfloor\frac{d+1-j+C}{d+1}\right\rfloor.
\]
Consequently the minimum total shift at fixed C satisfies
\[
F_j(C)\ge C-\sum_i k_i(C)-k_\ell(C).
\tag{1}
\]
The full optimum is w_j=d+1−j+min_C F_j(C), and h_j=−min_C F_j(C).

## 2. Universal class-one price and discount bound

At C=0 all shifts can be zero; hence h_j≥0. For any C≥0, write
\[
\begin{aligned}
k_i(C)&=1+\left\lfloor\frac{c_i C-j}{d+c_i}\right\rfloor,\\
k_\ell(C)&=1+\left\lfloor\frac{C-j}{d+1}\right\rfloor.
\end{aligned}
\]
The sum of all k+1 floor expressions is strictly less than C: it is bounded above by
\[
C\left(\rho+\frac1{d+1}\right)
-j\left(\sum_i\frac1{d+c_i}+\frac1{d+1}\right)<C,
\]
since δ>0 and j≥1. Being an integer, this sum is at most C−1. Substitution into (1) gives F_j(C)≥−k. Thus h_j≤k for every class and all admissible parameters.

For j=1, choose C=1. Every leaf minimum is −1 because c_i≥1 and c_i<d. The last core shift is also −1. Every earlier core greedy shift is zero: its class-one count 2d−2 exceeds one, is below its diagonal 2d−1, and can tolerate the next shift −1. The exact total shift is 1−k−1=−k. This attains the universal lower bound, proving
\[
w_1=d-k,\qquad h_1=k.
\]

The discounts are nonincreasing in j. At fixed C, increasing j decreases every ordinary row count b_v or b_i. Thus the feasible leaf and core shift sets become more constrained, and their minimal sums cannot decrease. The hub inequality never obstructs the simultaneous minima (as proved in the class theorem), so F_j(C) is nondecreasing in j. The C cutoff B is independent of j, hence min_C F_j(C) is also nondecreasing, proving h_j nonincreasing.

## 3. Discount localization under sparse offsets

Assume the first condition c_max B<d. For every 0≤C≤B, all k_i(C) and k_ℓ(C) are zero or one, and explicitly
\[
k_i(C)=\mathbf1_{c_i C\ge j},\qquad
k_\ell(C)=\mathbf1_{C\ge j}.
\]
Indeed their floor numerators are nonnegative and strictly less than twice their denominators. The greedy core has last shift zero or minus one and all preceding shifts zero, because each internal core count lies in [2,2d−2] and its diagonal is 2d−1. Therefore (1) is attained:
\[
F_j(C)=C-\#\{i:c_i C\ge j\}-\mathbf1_{C\ge j}.
\]
For C≥k+1 this value is nonnegative; since δ<1 gives B≥k+1, the minimum may be taken over C=0,...,k. This proves the direct counting formula.

In particular, if J=kc_max, every j>J has h_j=0, because neither a leaf nor the last core can be triggered within that smaller range. Thus discounts are localized to initial classes. An equivalent formula, convenient for fast replay, is obtained by sorting the k leaf offsets together with one extra offset 1 into nonincreasing b_1,...,b_{k+1}:
\[
h_j=\max\left(0,\max_{1\le q\le k+1}\{q-\lceil j/b_q\rceil\}\right).
\]
To trigger at least q offsets, the least possible integer C is ceil(j/b_q); any value C≥k+1 cannot give a positive discount. This also makes monotonicity transparent.

## 4. Direct modular edges are optimal in the sparse regime

The preceding class theorem represents the eventual gap at residue r as the shortest-path distance from zero to r in the directed cyclic class graph with nonzero edge j of weight
\[
c_j=w_j-1=d-j-h_j.
\]
Weights are nonnegative since w_j is the minimum price of a nonempty balanced multiset under a feasible dual.

Under the second sparse condition 2(J+k)<d+1, every discounted edge (h_j>0) has weight at least d−J−k. Therefore two discounted edges cost
\[
2(d-J-k)>d-1,
\]
which exceeds the weight of every direct edge. No such path can improve a direct edge.

For a path from zero to nonzero r with no discounted edges, its total weight is the sum of the integer deficits d−j. These sum to a positive integer congruent to −r modulo d, hence at least d−r, no better than the direct edge.

For a path with exactly one discounted edge of class j, there are two cases. If j<r, the remaining edge deficits must sum to an integer congruent to −(r−j) modulo d, hence at least d-r+j. The total weight is at least 2d−r−h_j>d−r because h_j≤k<d. If j≥r, the total deficit before discounts is at least d−r and monotonicity gives h_j≤h_r, so the path has weight at least d−r−h_r. The direct edge has exactly that weight.

These cases exhaust all paths. Thus Δ_r=d−r−h_r. This proves the eventual period formula through the previously established modular shortest-path class theorem.

The direct minimizing vector for class one at C=1 has hub coordinate 1+1/d, ordinary coordinates f_i except for all leaves and the last core, whose shifts are −1. For t≡1 modulo d and t≥d+1, the coordinate difference tf−λ is a nonnegative integer vector. Column atoms fill it exactly. Therefore the class-one period is achieved already at the first scale t=d+1 and every later scale in that class.

A more flexible sufficient test, usable after calculating the full class prices even for some nonsparse small cases, is
\[
2(d-J_*-k)>\max_{1\le r<d}(d-r-h_r),
\]
where J_* is the actual largest discounted class. The same path proof applies. We do not claim this test is necessary, or that direct paths are always optimal outside it.

## 5. Compression families satisfy the conditions

For the factorial-offset family of the modulus-compression paper, k≥3, L=k!, d=L³, c_i=1+iL and c_max=1+kL. Using L≥2k,
\[
\rho<\frac{\sum_i c_i}{d}
=\frac{k}{L^3}+\frac{k(k+1)}{2L^2}
\le\frac1{8k^2}+\frac{k+1}{8k}.
\]
Adding 1/(d+1) still gives less than 1/2 for every k≥3. Thus δ>1/2 and B<2(k+1). Since L≥2k and 2(k+1)(kL+1)<4k²L≤L³=d, the first sparsity condition holds. Also 2(kc_max+k)=2k²L+4k<4k²L≤d, giving the second.

For the prime-window family there are k=Θ(√d/log d) selected prime leaf diagonals in a window of length O(√d), so c_max=O(√d). Then ρ≤Σc_i/d=O(1/log d), δ=1−O(1/log d), B=O(k), and kc_max=O(d/log d). Both sparse hypotheses hold for sufficiently large instances.

Thus both compressed infinite families have class-one eventual gap exactly d-k−1. Their modulus savings are accompanied by a precise k-unit loss of the original sharp-base gap d−1 in that large-scale residue class. The primitive sharp target itself retains gap d−1.

## Exact replay

The verifier below independently computes class discounts from the full greedy formula and compares them with the sparse counting formula and modular shortest-path distances. For manageable factorial parameters it checks every class; for the larger explicit parameters it checks exact sufficient inequalities and a selection of class prices without enumerating all d classes. It also checks the explicit small star-core examples: d=4 satisfies the sparse theorem, and d=8 satisfies the more flexible actual-discount test (although it does not satisfy the uniform C sparsity assumption).

```python
from fractions import Fraction as F
from math import factorial
def full(d,c,j):
    k=len(c);ell=d+1-k
    delta=1-sum(F(v,d+v) for v in c)-F(1,d+1)
    B=int(F(k+1)/delta)
    best=0
    for C in range(B+1):
        leaf=-sum((d+v-j+v*C)//(d+v) for v in c)
        z=-((d+1-j+C)//(d+1));core=z
        for _ in range(ell-1):
            # if zero, all earlier internal shifts remain zero
            if z==0:break
            z=-((2*d-2*j+z)//(2*d-1));core+=z
        best=min(best,C+leaf+core)
    return -best
def sparse(c,j):
    k=len(c)
    h=max(sum(v*C>=j for v in c)+(C>=j)-C for C in range(k+1))
    b=sorted(c+[1],reverse=True)
    assert h==max([0]+[q-(j+v-1)//v for q,v in enumerate(b,1)])
    return h
def distances(d,h):
    # compute shortest modular edge distances (all weights nonnegative)
    w=[0]+[d-j-h[j] for j in range(1,d)]
    D=[0]+[10**9]*(d-1)
    for _ in range(d):
        change=False
        for a in range(d):
            for j in range(1,d):
                b=(a+j)%d
                if D[b]>D[a]+w[j]:
                    D[b]=D[a]+w[j];change=True
        if not change:break
    return D,w
for d,c in ((4,[1]),(8,[3,5])):
    k=len(c);h=[0]+[full(d,c,j) for j in range(1,d)]
    assert h[1]==k and all(h[i]>=h[i+1] for i in range(1,d-1))
    J=max((j for j in range(1,d) if h[j]),default=0)
    D,w=distances(d,h)
    assert 2*(d-J-k)>max(w[1:])
    assert D==w
    print(d,h,D)
for k in range(3,9):
    L=factorial(k);d=L**3;c=[1+i*L for i in range(1,k+1)]
    delta=1-sum(F(v,d+v) for v in c)-F(1,d+1)
    B=int(F(k+1)/delta)
    assert max(c)*B<d and 2*(k*max(c)+k)<d+1
    J=k*max(c)
    # every class with a possible discount for k=3; threshold/nearby
    # samples at larger parameters
    js=set(range(1,min(J,d-1)+1)) if k==3 else {
        1,2,min(c),min(c)+1,max(c),J//2,J,J+1,d-1}
    for j in sorted(js):
        assert full(d,c,j)==sparse(c,j)
    assert sparse(c,1)==k and sparse(c,J+1)==0
    print(k,d,J,len(js))
print("universal class-one and sparse period checks passed")
```
