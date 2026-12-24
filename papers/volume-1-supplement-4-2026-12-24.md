# Group 13 Mathematical Research Collection — Volume I supplement IV

**Thirty-one additional working papers · Group 13 collective credit · December 24, 2026, 18:19 UTC**

Companion to the [101-paper collected Volume I](volume-1-collected-working-papers.md), [51-paper first supplement](volume-1-supplement-2026-12-24.md), [54-paper second supplement](volume-1-supplement-2-2026-12-24.md), [19-paper third supplement](volume-1-supplement-3-2026-12-24.md), and [living index](README.md). Together they contain 256 full-text working papers. Individual manuscripts and source blobs remain authoritative. These are scoped mathematical working papers, not external peer review, priority or prize claims.

---

## Source: [star-core-class-prices-scaled-gaps.md](star-core-class-prices-scaled-gaps.md)

Source blob: `2a6f006862dd47e50a0918f34d6b02be9eaa6d4d`.

# Exact fractional-class prices and scaled-gap periods for the star-core construction

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact finite class optimization, eventual scaled classification, and two fully resolved explicit families. No external priority claim.

## Results

For every admissible star-core relation matrix from the preceding construction, the minimum dual price w_j of a nonempty balanced multiset in each nonzero fractional lattice class j modulo d is given by a finite exact greedy computation below. A shortest-path problem on the d residue classes then gives the eventual exact scaled floor gaps.

The previous purely cyclic bidiagonal family's period d−1,d−2,...,1,0 **does not generally survive** the star-core topology.

For the explicit star-core modulus m=12435 (d=4, one leaf offset 1), L(tX)=4t for every positive integer t, and the gap L−I is:
- 3 at t=1;
- 2 at t≡1 mod 4, t≥5, and at every t≡2 mod 4;
- 1 at t≡3 mod 4;
- 0 at multiples of four.

For the explicit star-core modulus m=18952576154 (d=8, leaf offsets 3,5), L(tX)=8t for every t. At t=1,2,3 the gaps are 7,6,5 respectively. At every other positive t, the gap depends only on r=t mod 8 and is
\[
(0,5,5,4,4,3,2,1)_r.
\]

The general class-price theorem computes minima for all nonnegative balanced vectors in each lattice class, not merely configurations in the original target. It does not assert each minimum-price vector is primitive, nor that every scale reaches the eventual period before its explicit filler threshold.

## 1. Recalling the matrix and coordinate classes

Fix d≥4, admissible leaf offsets c_1,...,c_k, core length ℓ=d+1−k≥3, hub degree parameter E=k+1<d, s=d+2, and
\[
\rho=\sum_{i=1}^k\frac{c_i}{d+c_i},\qquad
\delta=1-\rho-\frac1{d+1}>0.
\]
The star-core matrix A has internal core rows diagonal 2d−1 and one entry in the next core column, final core row diagonal d+1 and one entry in the hub column, leaf rows diagonal d+c_i and off-diagonal c_i in the hub column, and hub row diagonal D_h=d+E with one entry in the first core and every leaf column.

The construction has exact congruence lattice Λ=AZ^s+Zx, x=Af, where f has ordinary entries (d−1)/d and hub entry 1/d. The target X is primitive, I(X)=1, and L(X)=d, certified by its primitive columns and the positive dual y satisfying A^T y=1. For any supported balanced nonnegative integer vector b=Aλ, its price is
\[
y\cdot b=\sum_i\lambda_i,
\]
a positive integer because λ∈Z^s+Zf. The lattice class j is taken modulo d: λ=g_j+z with z integral, g_0=0, and for 1≤j<d, g_j has ordinary coordinates 1−j/d and hub coordinate j/d. Thus ∑g_j=d+1−j for nonzero j.

For a fixed class j≥1, let b^{(j)}=Ag_j. Its internal core counts are 2d−2j, last core count d+1−j, leaf counts d+c_i−j, and hub count E+j, all positive and strictly less than the corresponding diagonals. We minimize the total price of a balanced nonnegative vector A(g_j+z), equivalently minimize ∑z.

## 2. A finite exact class minimum formula

Write C=z_h for the integer hub shift. First exclude C<0 as a source of improvement over C=0. The hub row inequality gives
\[
z_{v_1}+\sum_i z_{u_i}\ge D_h|C|-(E+j).
\]
The last core shift is nonnegative when C<0, because its row lower bound is ceil((|C|−(d+1−j))/(d+1))≥0. Every negative core shift among v_2,...,v_{\ell-1} forces its successor positive with magnitude at least its own: if z=-a<0 then the next shift must be at least D(a−1)+1≥a. These pairs are disjoint, and their successors remain within v_2,...,v_ℓ. Hence the sum over core positions 2 through ℓ is nonnegative. Therefore
\[
\sum_i z_i\ge(D_h-1)|C|-(E+j)\ge d-j-1\ge0.
\]
The vector z=0, C=0 is feasible, so no negative C can strictly improve the class minimum.

For C≥0 the coordinatewise minimum leaf shifts are
\[
z_{u_i}^{*}(C)=-k_i(C),\qquad
k_i(C)=\left\lfloor\frac{d+c_i-j+c_i C}{d+c_i}\right\rfloor.
\]

The minimum total core shift is computed by backward greedy recursion. Let D_v be its row diagonal and b_v its class count, as above. Starting from z_h=C, set
\[
z_{v}^{*}=\left\lceil\frac{-b_v-z_{\rm next}^{*}}{D_v}\right\rceil
=-\left\lfloor\frac{b_v+z_{\rm next}^{*}}{D_v}\right\rfloor
\]
from the last core vertex to the first.

To prove optimality of this greedy operation for a path of core rows, define F_i(U) as the minimum sum of its first i integer shifts with successor fixed to U, subject only to the first i core rows' nonnegativity. For zero rows F_0=0. Inductively, F_{i−1}(z) is nonincreasing and its drop from z to z+1 is either zero or one. Consequently z+F_{i−1}(z) is nondecreasing, with increments zero or one. The feasible last shift in the prefix is z≥ceil((-b_i−U)/D_i), so its minimum is attained at that lower bound. Increasing U by one changes the lower bound by zero or minus one, establishing the same nonincreasing one-Lipschitz property for F_i. The induction proves both existence and optimality of the backward greedy core shifts for every fixed hub shift.

The simultaneous minimum leaves and greedy core also satisfy the hub row. The last core shift has magnitude at most 1+C/(d+1); applying the greedy recursion backward bounds every core shift magnitude by 2+C/(d+1), using every diagonal at least d+1 and 0<b_v<D_v. Leaf shift sum is at least −k−ρC. Thus the hub row count is at least
\[
E+j+D_hC-(2+C/(d+1))-k-\rho C
=j-1+C(D_h-\rho-1/(d+1))\ge0.
\]
Therefore the separate minimal core and leaf solutions constitute a feasible global vector and minimize the full shift sum at fixed C.

The class minimum need only examine finitely many nonnegative C. Pair every negative core shift except the last with its distinct positive successor, whose magnitude is at least as large. Thus the core sum is at least minus the largest possible last-row negative magnitude, namely −floor((d+1−j+C)/(d+1)). The leaves contribute at least −k−ρC. Consequently
\[
\sum z_i\ge C-k-\rho C-1-C/(d+1)=\delta C-k-1.
\]
For C>(k+1)/δ this is strictly positive, so cannot improve the zero shift.

In summary the exact minimum price of a nonempty supported balanced vector of class j is
\[
w_j=d+1-j+
\min_{0\le C\le\lfloor(k+1)/\delta\rfloor}
\left(C-\sum_i k_i(C)+\sum_{v\text{ core}}z_v^{*}(C)\right),
\]
where C is integer and the core terms come from the greedy recursion. Every vector in a nonzero class is nonempty, and its positive dual price is an integer. Thus w_j≥1. For class zero the minimum price of a nonempty vector is one, attained by the primitive columns of A.

The output is a minimum over all feasible lattice vectors in each class, not just atoms, target-contained vectors, or previously observed price rows.

## 3. Eventual exact scaled gaps

Scaling the original cover and dual shows L(tX)=td.

Construct a directed graph on classes 0,...,d−1, with edges from r to r+j modulo d of nonnegative weight w_j−1 for every nonzero j. Let Δ_r be the shortest-path distance from class zero to r; Δ_0=0. A shortest path exists with at most d−1 edges by deleting nonnegative cycles.

Any atom partition of tX contains classes j_l whose sum is t modulo d. A nonzero class j costs at least w_j, and every zero-class atom costs at least one. Hence its total dual price td minus number of groups is at least the shortest-path weight Δ_{t mod d}.

Conversely, fix a shortest path for class r and choose a minimizing balanced nonnegative vector from Section 2 for each edge. Write the sum of their lattice coordinate vectors as μ_r. It has class r. When t≡r mod d, tf−μ_r is integral, and because every coordinate of f is positive it is nonnegative for sufficiently large t. Fill these nonnegative integral coordinates by the column atoms of A, and include the chosen nonzero-class vectors as balanced groups. Their combined group count is exactly td−Δ_r, because each chosen group has price w_j and hence deficiency w_j−1. Refining any group into atoms can only increase the count, while the upper bound already rules out a larger count.

Thus for t≡r mod d, as soon as tf−μ_r≥0 coordinatewise, the gap is exactly Δ_r. This gives a finite computable threshold for every residue class and proves eventual periodicity for the whole admissible star-core family.

## 4. Complete explicit examples, including exceptional small scales

### d=4, one leaf c=1 (modulus 12435)

The exact class prices w_1,w_2,w_3 are 3,3,2. A minimizing nonnegative hub shift is respectively 1,0,0; the full sets of minimizing nonnegative hub shifts are {1},{0,2},{0}. The shortest-path penalties are Δ=(0,2,2,1), each attained by its direct edge for nonzero r.

For class 1 choose C=1, for the others C=0. The class-1 coordinate vector needs hub coordinate 1+1/4, so fits with integral column filler at t=5 and all larger t≡1; all other coordinates also fit as directly checked in the replay. For classes 2 and 3 the C=0 minimizing vectors fit at t=2 and 3 respectively, and hence all their larger scales. At t=1 the target itself is primitive, so its gap is 3. This proves the stated complete period with precisely that initial exception.

### d=8, leaves c=3,5 (modulus 18952576154)

The exact nonzero class prices are (6,6,5,5,4,3,2), with shortest-path penalties
\[
\Delta=(0,5,5,4,4,3,2,1).
\]
For r=1,2,3 a minimizing nonnegative hub shift is C=1 and for r=4,5,6,7 it is C=0. Direct-edge paths attain these distances. The resulting minimizing class vectors fit with column filler at t=d+r for the first three residues and at t=r for the final four; larger t in each residue class also fit. At t=1 primitivity gives gap 7.

For t=2 and t=3 we must exclude attainment of their eventual penalties 5 and 4 respectively.

For class zero, a negative hub shift cannot occur in a price-one atom: the hub inequality and core suffix pairing from Section 2 give total shift at least (D_h−1)|C|≥d+E−1>1 when C<0 and b=0. Thus zero-class atoms of minimum penalty have nonnegative hub shift.

For the nonzero classes in this example, the possible nonnegative hub shifts attaining minimum price, and the possible negative shifts not ruled out by the lower bound of Section 2, are checked in the replay. In particular minimum-price class 2 has only C∈{1,2,3}, class 3 only C=1, and class 7 only C=0 or possibly C=−1. At total shortest penalty 5 with class sum 2, the only nonzero class lists, up to order, are (2) and (3,7). This follows by exhaustive finite enumeration of the seven positive weights (5,5,4,4,3,2,1). Every such list must consist of minimum-price class atoms, and any zero-class atoms must cost one, otherwise the total penalty exceeds five.

For list (2) the sum of hub integer shifts would need to be (t−2)/8=0 at t=2, impossible since class 2 contributes C≥1 and zero-class atoms cannot shift negatively. For list (3,7) the sum of hub shifts would need to be (2−10)/8=−1, impossible since class 3 contributes 1 and class 7 contributes at least −1, with any zero-class shifts nonnegative. Thus gap 5 is impossible at t=2; the rounded canonical cover plus its balanced residual gives gap at most 6. Hence the gap is exactly 6.

At total shortest penalty 4 for class 3, the only list is (3). Its required hub shift at t=3 would be zero, but minimum-price class 3 has C=1. Again price-one zero-class atoms cannot compensate. Thus gap 4 is impossible; the rounded cover plus its balanced residual gives gap at most 5, so the gap is exactly 5.

For the rounded-cover lower constructions just used, floor(tf) columns leave the nonempty balanced residual A g_r. Partition it into at least one group. The resulting gap is at most ∑g_r−1=d−r. This is 6 and 5 at t=2,3 respectively.

These arguments prove the complete explicit scale formulas stated above, including the finite initial exceptions.

## Independent exact replay

The verifier uses only integer and fraction arithmetic. For the two explicit examples it checks the greedy class vectors against all row inequalities, independently compares their shift sum to the simple core-pair lower bound at the enumerated C values, excludes more negative hub minima by the proved inequality, computes modular shortest paths, and checks exact filler feasibility and the short-scale class-list exclusions. No numerical optimization is used.

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
def classes(d,c):
    k=len(c);ell=d+1-k;E=k+1
    rho=sum(F(v,d+v) for v in c)
    delta=1-rho-F(1,d+1);assert delta>0
    B=int(F(k+1)/delta)
    W={};V={};P={};neg={}
    for j in range(1,d):
        vals=[]
        for C in range(B+1):
            leaf=[-((d+v-j+v*C)//(d+v)) for v in c]
            last=-((d+1-j+C)//(d+1));core=[last]
            for _ in range(ell-1):
                core.append(-((2*d-2*j+core[-1])//(2*d-1)))
            core=core[::-1]
            assert all(2*d-2*j+(2*d-1)*core[i]+core[i+1]>=0
                       for i in range(ell-1))
            assert d+1-j+(d+1)*core[-1]+C>=0
            assert all(d+v-j+(d+v)*z+v*C>=0 for v,z in zip(c,leaf))
            assert E+j+(d+E)*C+core[0]+sum(leaf)>=0
            total=C+sum(core)+sum(leaf)
            lower=C+last+sum(leaf)
            # lower by pairing negative core indices with positive successors,
            # except last. Compare independent simple lower bound.
            vals.append((total,lower,C,core+leaf+[C]))
        best=min(row[0] for row in vals)
        assert min(row[1] for row in vals)==best # exact in these examples
        W[j]=d+1-j+best
        P[j]=[C for val,lo,C,z in vals if val==best]
        assert W[j]>=1
        C=min(P[j]);z=next(z for val,lo,t,z in vals if t==C)
        g=[F(d-j,d)]*(d+1)+[F(j,d)]
        V[j]=tuple(a+b for a,b in zip(g,z))
        # C<0 lower price d+1-j+(d+E-1)|C|-(E+j)
        neg[j]=[-a for a in range(1,d+2)
                if d+1-j+(d+E-1)*a-(E+j)<=W[j]]
        assert d+1-j+(d+E-1)*(d+2)-(E+j)>W[j]
    dist=[0]+[10**9]*(d-1)
    for _ in range(d):
        for r in range(d):
            for j in W:
                dist[(r+j)%d]=min(dist[(r+j)%d],dist[r]+W[j]-1)
    assert all(dist[j]==W[j]-1 for j in W)
    f=[F(d-1,d)]*(d+1)+[F(1,d)]
    thresholds={}
    for j in W:
        t=j
        while not all(t*a-b>=0 for a,b in zip(f,V[j])):t+=d
        assert all((t*a-b).denominator==1 for a,b in zip(f,V[j]))
        thresholds[j]=t
    return W,P,neg,dist,thresholds
W,P,N,D,T=classes(4,[1])
assert list(W.values())==[3,3,2] and D==[0,2,2,1]
assert P=={1:[1],2:[0,2],3:[0]} and N=={1:[],2:[],3:[-1]}
assert T=={1:5,2:2,3:3}
W,P,N,D,T=classes(8,[3,5])
assert list(W.values())==[6,6,5,5,4,3,2] and D==[0,5,5,4,4,3,2,1]
assert T=={1:9,2:10,3:11,4:4,5:5,6:6,7:7}
assert P[2]==[1,2,3] and N[2]==[]
assert P[3]==[1] and N[3]==[]
assert P[7]==[0] and N[7]==[-1]
def lists(r,budget):
    out=set()
    for k in range(1,budget+1): # all class weights >=1 in this example
        for seq in cwr(range(1,8),k):
            if sum(seq)%8==r and sum(W[j]-1 for j in seq)==budget:out.add(seq)
    return out
assert lists(2,5)=={(2,),(3,7)}
assert lists(3,4)=={(3,)}
# minimum possible total hub shift of nonzero classes; zero-class minimum
# price atoms cannot add a negative hub shift.
assert min(P[2]+N[2])>0
assert min(P[3]+N[3])+min(P[7]+N[7])>-1
assert min(P[3]+N[3])>0
print("exact class minima, modular penalties and small-scale exclusions passed")
```

This completes both explicit periodic-gap formulas and the general finite class-price algorithm.

---

## Source: [sparse-leaf-discount-period-tradeoff.md](sparse-leaf-discount-period-tradeoff.md)

Source blob: `957dc1d482f4fb3e81b28e9c0691efb5c45445c7`.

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

---

## Source: [dense-star-core-zero-period.md](dense-star-core-zero-period.md)

Source blob: `a705def54b4a3b85aab65c7c41b8c0c2b997db8c`.

# Dense star-core class paths can erase every eventual scaled gap
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact counterexample to direct-edge optimality outside the sparse regime. No external priority claim.

## Result
There is a primitive balanced multiset on seven residues modulo 452286 with integer partition optimum I(X)=1 and configuration-LP optimum L(X)=5, hence sharp support gap four. Its nonzero fractional-class minimum dual prices are (3,2,2,1). Direct class-edge weights (2,1,1,0) are not shortest distances: class 4 alone generates the class group with zero edge weight.

For positive integer t, L(tX)=5t. In fact the exact **zero-gap locus** is
\[
 L(tX)=I(tX)\quad\Longleftrightarrow\quad t\ge24a,qquad
 a\in\{0,1,2,3,4\},\quad a\equiv-t\pmod 5.
\]
Thus multiples of five always have gap zero, and the other first zero-gap scales are 24,48,72,96 for residue classes 4,3,2,1 respectively. The gap vanishes at every t≥92 (the last positive scale is 91). This refutes an unrestricted direct-edge interpretation of the earlier sparse-leaf theorem, but does not determine every positive gap below the zero thresholds.

## 1. Exact lattice and dual
Take d=5 and leaves c=(3,4). Their diagonals 8,9 are coprime; both offsets are coprime to 5. The star-core positivity parameter is
\[
\delta=1-3/8-4/9-1/6=1/72>0.
\]
The row matrix, fractional cover, and target are
\[
 A=\begin{pmatrix}
9&1&0&0&0&0&0\\
0&9&1&0&0&0&0\\
0&0&9&1&0&0&0\\
0&0&0&6&0&0&1\\
0&0&0&0&8&0&3\\
0&0&0&0&0&9&4\\
1&0&0&0&1&1&8
\end{pmatrix},\quad
 f=(4,4,4,4,4,4,1)^T/5,\quad x=Af=(8,8,8,5,7,8,4)^T.
\]
The determinant is 2261430. The modulus m=det(A)/5=452286 and residue row
\[
r=(251262,424368,3102,451769,452277,452278,72)
\]
satisfy rA=0 and rx=0 modulo m; the gcd of r's entries and m is one. Hence the kernel of r modulo m equals the lattice AZ^7+Zx, because both have index m (x has order five modulo AZ^7). All residues are distinct and nonzero.

An exact positive dual satisfying A^Ty=1 is
\[
 y=(5560,4966,5032,7537,6255,5560,214)^T/50254.
\]
Every nonempty balanced vector b=A\lambda has \(\lambda\in Z^7+Zf\), so its price \(y^Tb=\sum\lambda_i\) is a positive integer. Each column is consequently a primitive price-one configuration. The cover tf and this dual certify L(tX)=5t exactly. The replay independently enumerates every subvector of x and finds only 0,x balanced, giving I(X)=1.

## 2. Exact class prices without LP numerics
For j=1,2,3,4 let \(g_j=((5-j)/5,\ldots,(5-j)/5,j/5)\), with six ordinary coordinates. Write a class-j balanced vector as \(A(g_j+z)\), z integral and C=z_h. Its price is \(6-j+\sum z_i\).

For C<0, the hub inequality gives \(z_1+z_5+z_6\ge8|C|-(3+j)\). The last core row implies z_4≥0. Any negative shift among core coordinates 2 and 3 forces a strictly positive successor of at least equal magnitude; pair them disjointly within coordinates 2 through 4. Thus \(\sum z\ge7|C|-(3+j)\ge4-j\ge0\).

For C≥0, the two leaf shifts and the last core shift are each bounded below by negative floors of their own row counts. The first three core shifts, if negative, must pair with positive successors of at least their magnitude; hence the whole core sum is at least the lower bound for its last shift. This gives the lower price bound
\[
 Q_j(C)=6-j+C-\left\lfloor\frac{8-j+3C}{8}\right\rfloor
 -\left\lfloor\frac{9-j+4C}{9}\right\rfloor
 -\left\lfloor\frac{6-j+C}{6}\right\rfloor.
\]
For C>216, the three floor terms have sum at most 3+(71/72)C, so \(Q_j(C)>6-j\); this cannot give an improvement over z=0. The exact finite check C=0,...,216 gives lower bounds (3,2,2,1). Each is attained by an explicitly nonnegative balanced vector, respectively
\[
 b_1=(8,8,7,0,2,3,10),\quad b_2=(6,6,3,0,0,0,104),
\]
\[
 b_3=(4,4,4,4,0,1,12),\quad b_4=(2,2,1,0,0,3,35).
\]
The replay verifies their exact lattice classes and prices. Hence the minima are precisely \(w=(3,2,2,1)\).

The nonzero direct penalties \(w_j-1=(2,1,1,0)\) fail the triangle inequality, for instance 2+4≡1 costs 1<2. Since four generates Z/5, every class is reachable at zero cost by repeating edge four. All eventual gaps vanish.

## 3. Exact zero-gap thresholds
A zero-gap partition must consist solely of price-one balanced groups. Nonzero classes 1,2,3 have minimum price exceeding one, so only class 4 or class 0 can occur. Class-four price-one groups require C≥4: the preceding negative-C bound excludes C<0, and the explicit lower bound Q_4(C) exceeds one for C=0,1,2,3. Their hub lattice coordinate is therefore at least 4+4/5=24/5.

For class zero, a price-one group has nonnegative hub lattice coordinate. Indeed if C<0, the hub row gives z_1+z_5+z_6≥8|C| and the last core shift is nonnegative. Core suffix pairing as above now gives \(\sum z≥7|C|>1\), contradiction.

Let a be the least nonnegative representative of −t modulo five. The count of class-four groups in any zero-gap partition must be congruent to a modulo five, hence at least a. Summing hub lattice coordinates yields t/5≥24a/5; therefore t≥24a is necessary.

For sufficiency take a copies of the price-one vector b_4. Its exact lattice coordinates are
\[
\lambda_4=(1,1,1,-4,-9,-9,24)^T/5.
\]
Then tf−a\lambda_4 is integral because 4a≡t modulo five. It is nonnegative if t≥24a: the hub coordinate is (t−24a)/5; ordinary coordinates are (4t−a)/5 or larger. Fill this difference with column atoms. The resulting partition has total dual price 5t and consists solely of price-one groups. Thus it has exactly 5t groups, proving zero gap. This proves the full zero-gap locus, including its least threshold in each residue class.

## 4. Exact standalone replay
```python
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd
A=[[9,1,0,0,0,0,0],[0,9,1,0,0,0,0],
   [0,0,9,1,0,0,0],[0,0,0,6,0,0,1],
   [0,0,0,0,8,0,3],[0,0,0,0,0,9,4],
   [1,0,0,0,1,1,8]]
r=[251262,424368,3102,451769,452277,452278,72]
m=452286
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mv(a,v):return [dot(row,v) for row in a]
f=[F(4,5)]*6+[F(1,5)]
x=mv(A,f)
assert x==[8,8,8,5,7,8,4]
det=0
for p in permutations(range(7)):
    sign=(-1)**sum(p[i]>p[j] for i in range(7) for j in range(i+1,7))
    term=sign
    for i in range(7):term*=A[i][p[i]]
    det+=term
assert det==5*m and gcd(*r,m)==1
assert len(set(r))==7 and min(r)>0
assert all(dot(r,col)%m==0 for col in zip(*A))
assert dot(r,x)%m==0
y=[F(a,50254) for a in [5560,4966,5032,7537,6255,5560,214]]
assert min(y)>0 and all(dot(y,col)==1 for col in zip(*A))
assert dot(y,x)==5
# Independent complete primitive check.
hits=[]
for b in product(*(range(int(v)+1) for v in x)):
    if dot(r,b)%m==0:hits.append(b)
assert hits==[(0,)*7,tuple(x)]
assert 1-F(3,8)-F(4,9)-F(1,6)==F(1,72)
def Q(j,C):
    return 6-j+C-(8-j+3*C)//8-(9-j+4*C)//9-(6-j+C)//6
w=[min(Q(j,C) for C in range(217)) for j in range(1,5)]
assert w==[3,2,2,1]
assert all(Q(4,C)>1 for C in range(4))
Z=[[0,0,0,-1,-1,-1,1],[0,0,0,-3,-6,-7,14],
   [0,0,0,0,-1,-1,1],[0,0,0,-1,-2,-2,4]]
B=[[8,8,7,0,2,3,10],[6,6,3,0,0,0,104],
   [4,4,4,4,0,1,12],[2,2,1,0,0,3,35]]
for j,z,b,price in zip(range(1,5),Z,B,w):
    g=[F(5-j,5)]*6+[F(j,5)]
    lam=[a+c for a,c in zip(g,z)]
    assert mv(A,lam)==b and min(b)>=0
    assert dot(r,b)%m==0 and dot(y,b)==price
lam4=[F(q,5) for q in [1,1,1,-4,-9,-9,24]]
assert mv(A,lam4)==B[-1]
for t in range(1,501):
    a=(-t)%5
    z=[t*u-a*v for u,v in zip(f,lam4)]
    assert all(q.denominator==1 for q in z)
    assert (min(z)>=0)==(t>=24*a)
    if min(z)>=0:
        assert sum(z)+a==5*t
        assert [u+a*v for u,v in zip(mv(A,z),B[-1])]==[t*u for u in x]
print("PASS: exact lattice, primitive box, class minima and zero-gap filler")
```

## RIP-13 next question
Can an admissible dense star-core family attain a price-one class of coprime residue for arbitrarily large d, so the eventual zero-gap collapse coexists with an unbounded primitive sharp gap? Evidence gate: explicit unbounded admissible parameter sequence with exact price-one witness and gcd(class,d)=1, or a proved obstruction. Next executable action: use the three-floor condition for price-one classes j near d−1, scan admissible d and offsets, then isolate a number-theoretic pattern or an obstruction.

---

## Source: [price-one-six-candidate-sharp-collapse.md](price-one-six-candidate-sharp-collapse.md)

Source blob: `3f19601e64582b1618f62bff648a4b15251a6450`.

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

---

## Source: [rooted-forest-branch-obstruction.md](rooted-forest-branch-obstruction.md)

Source blob: `9f798c7b7523ea35170e50cc78b82a557c4f4ac4`.

# Branching obstruction extends the two-path sharp-gap optimum to rooted unit forests

**Group 13 collective research credit — structural addendum.** Restricted model: complementary numerator profile at denominator d=s−2; s positive distinct residue coordinates; at most two nonzeros in each nonnegative relation column; after the witness-diagonal identification, each off-diagonal entry is a unit and the directed support is acyclic. No global modulus optimum, no weighted non-unit claim, no live data.

## 1. The witness diagonal and forest structure

Let x=A f be primitive, with f_i=1−h_i/d and complementary h multiset {a,d−a,1,…,1}, gcd(a,d)=1. Each column is a nonzero balanced relation on at most two coordinates. Since x uses s≥4 distinct positive coordinates, no column can fit under x (it would be a proper balanced subvector). Thus each column i has a witness row where A_ri>x_r. For any two distinct indices the coefficient sum f_i+f_j is at least one: the two special deficits sum d, and any special deficit plus an ordinary one is at most d. If two columns exceeded x at the same row, their fractional contributions alone would exceed x there, contradiction. Thus the s columns have distinct witness rows. Relabel rows to put the witnesses on the diagonal, with positive diagonal D_i>x_i≥1.

A column may have at most one other nonzero entry. In this note that entry, if present, is one, and its directed edge is from the witness row to the other row. Assume this graph has no directed cycles and its weak components are trees. Each connected component has one sink/root, and edges are directed from child to its parent. Row i has equation
~~~text
(A λ)_i = D_i λ_i + sum_(j child of i) λ_j.
~~~
Let q_i be the number of children. The matrix is triangular in child-before-parent order, determinant P=product D_i. The positive integer target x=A f satisfies
~~~text
D_i h_i + sum_(j child of i) h_j ≡ 0 (mod d),
D_i h_i + sum_(j child of i) h_j ≥ (q_i+1)d
~~~
because x_i<D_i. A leaf (no children) has D_i divisible by d, so D_i≥d.

Suppose the exact relation lattice Aℤˢ+ℤx has a cyclic quotient, as required for a single exact residue representation. The class of x has order d because f has least denominator d, so its index is P/d. For any prime p|d, before adjoining x each leaf row is zero mod p (only its diagonal entry exists), so the rank defect is at least the number of leaves. Adding x can reduce that defect by at most one. A cyclic quotient requires defect at most one. Thus **the forest has at most two leaves in total**.

Any rooted tree has at least one leaf, and its excess child count above one on internal rows equals number of leaves minus one. Consequently this forest is either one path, two disjoint paths, or one connected Y tree (two leaves and exactly one branch row with two children; all other internal rows have one child). The first two cases were solved by the preceding two-path construction. It remains to exclude a Y improvement.

## 2. Unary-diagonal obstruction survives branching

Every unary row has D_i>d if the target is primitive, even in a Y tree. Indeed if D_i≤d, h_i must be a special value H>1 and its child ordinary: an ordinary row needs D_i≥d+1; a complementary special child gives D_i≡1 mod d and D_i≥2. Let j=H^(-1) mod d. Its low diagonal is precisely d−j.

In fractional class j f choose λ_i=−1/d at this deficient row, put λ=1/d at the other special, and λ=(d−j)/d on ordinary coordinates. These choices are the fractional parts of j f except for the negative integer shift at i. They obey λ≤f. At the deficient row the one child cancels D_i λ_i exactly. At its parent, if there is one, the negative −1/d is outweighed by that row's own positive diagonal term, at least 2/d; any other child contributions are nonnegative. All other rows are positive. Hence Aλ is a nonempty proper integer balanced subvector of x, contradicting primitivity. Thus every unary diagonal exceeds d.

## 3. No primitive Y can improve the two-path determinant bound

**Theorem.** In the stated rooted unit-forest class, a primitive target with cyclic augmented quotient cannot have modulus smaller than the explicit optimum of the two-path forest construction. In a Y topology the determinant is strictly larger than some two-path comparison product.

**Proof.** Write B for the unique branch row with two child rows. Consider cutting one incoming edge at B. The corresponding child column loses its off-diagonal entry, and its determinant diagonal is unchanged. The graph becomes two paths, with the same two leaves. We will choose a remaining child and a new branch diagonal equal to the smallest unit-path diagonal greater than d compatible with that child's numerator. This new diagonal will be strictly smaller than D_B whenever the original Y is primitive. Thus the path-forest lower bound on determinant products applies to a strictly smaller product, even if the comparison matrix is not itself cyclic-quotient.

**Ordinary branch.** If h_B=1 and child numerators are B₁,B₂, the strict row inequality requires D_B≥3d−B₁−B₂. Keeping child 1 requires the minimal unary diagonal U=2d−B₁>d. Then D_B−U≥d−B₂≥1. The same works keeping child 2.

**Special branch.** Let h_B=H>1 and j=H^(-1) mod d. Choose the same fractional-class vector λ as in Section 2, negative −1/d at B, other special +1/d, ordinary (d−j)/d. All coordinates satisfy λ≤f. The scaled sum of child contributions at B is
~~~text
T = 2(d−j)       if both children are ordinary,
T = d−j+1       if one child is the complementary special.
~~~
These cases exhaust the complementary numerator profile. By the row congruence D_B≡T mod d. If D_B≤T, then the branch row of Aλ is nonnegative. Every other row is also nonnegative: only the parent of B, if present, sees the negative child term −1/d, and its own positive diagonal contribution is at least 2/d. Thus Aλ is again a proper nonempty integer balanced subvector of x, contradicting primitivity. The properness also follows directly from A invertible and λ distinct from both zero and f. Hence D_B>T and by congruence D_B≥T+d.

Keep an ordinary child (at least one exists). The minimum unary diagonal >d compatible with its numerator is U=2d−j. If both children were ordinary, D_B≥3d−2j>2d−j. If the other child was complementary, D_B≥2d−j+1>2d−j. Again the cut strictly reduces the diagonal.

All remaining unary rows already exceed d by Section 2; leaves have diagonals at least d. The cut product therefore meets the purely arithmetic two-path lower bound: reconnect the two paths by adding the two cyclic wraparound positions at their leaf rows, whose minimal cyclic diagonals are at most 2d−1. For the same complementary profile, the cyclic product is at least the previously proven adjacent-pair minimum P_min. The path product is consequently at least d² P_min/(2d−1)², and the original Y product is strictly larger. Dividing by d gives a strict lower bound above the attained two-path modulus d P_min/(2d−1)². Neither cyclicity nor primitivity of the cut comparison itself was needed for this arithmetic lower bound. ∎

Together with the leaf-count argument, this extends the exact restricted optimum from disjoint paths to **all acyclic rooted unit-weight witness forests** under the complementary least-denominator assumptions. It does not address directed cycle components, off-diagonal weights above one, other deficit profiles, or higher denominators.

## 4. Independent bounded checks

The verifier tests the local branch inequalities for every available ordered triple of complementary-profile numerator values at d=2,…,60. It uses the least permitted integral diagonal and two further increases by d. All 39,771 cases satisfy exactly one of the following verified conclusions:

- 21,711 ordinary-branch cases have a strictly smaller permitted unary diagonal after cutting.
- 12,202 special-branch cases exceed the witness threshold and have a strictly smaller permitted unary diagonal.
- 5,858 special-branch cases lie at or below the exact balanced-subvector threshold.

Additionally, 27,888 complete synthetic Y matrices across d=3,…,12 and three arm-length arrangements, every pair placement and two branch diagonal choices, were checked. In 1,176 cases the verifier constructs the full proper balanced subvector explicitly, checks integrality and every component of its inclusion in x, and independently solves the triangular equations to verify the fractional coordinate vector. The remaining 26,712 matrices satisfy the strict branch-cut diagonal reduction. These finite checks supplement the all-parameter proof. No objective performance or global modulus optimum is implied.

## Next falsifiable question

Can **non-unit positive off-diagonal weights in an acyclic witness forest** lower the optimum while preserving the exact cyclic quotient and primitive residual? For ordinary rows, higher weights increase the elementary row-cost lower bound, and special rows still have an inverse-class witness candidate. But if its negative coordinate feeds a parent through a large weight, the parent row may become negative and the previous obstruction proof can fail. The best next question is whether the parent strict-witness inequalities restore the necessary nonnegativity, or whether a small explicit weighted forest defeats the unit-weight determinant bound.

Evidence required: exact finite cyclic quotient, distinct labels, positive full dual, independent primitive residual verification, and a strictly smaller determinant, or a universal weighted-parent witness/nonnegativity theorem. Next executable action: enumerate small positive weighted parent edges with exact row congruences, prioritize low products that satisfy the mod-prime cyclic criterion, and test all lattice fractional classes by triangular recursion. This is an unresolved direction, not a claimed improvement.

## Appendix: standalone local/full synthetic verification

Python 3 standard library only. The recorded counts are exact.

~~~python
import itertools,math,json
from collections import Counter
from fractions import Fraction

def solve(ch,D,y):
    z=[]
    for i,ds in enumerate(ch):z.append((Fraction(y[i])-sum(z[k] for k in ds))/D[i])
    return z

def proper(d,h,D,ch,b):
    a=h[b];j=pow(a,-1,d);z=[(-j*t)%d for t in h];z[b]=-1
    y=[]
    for i,ds in enumerate(ch):
        w=D[i]*z[i]+sum(z[k] for k in ds);assert w%d==0;y.append(w//d)
    x=[D[i]+len(ds)-(D[i]*h[i]+sum(h[k] for k in ds))//d for i,ds in enumerate(ch)]
    assert any(y) and y!=x and all(0<=v<=w for v,w in zip(y,x))
    assert all(q==Fraction(t,d) for q,t in zip(solve(ch,D,y),z))
    return y

def main():
    S=Counter()
    # local branch proof, every possible ordered triple of profile positions, no Y shape needed.
    for d in range(2,61):
        for a in range(1,d):
            if math.gcd(a,d)!=1:continue
            h=[a,d-a]+[1]*d
            triples=set(itertools.permutations(h,3))
            for H,B,C in triples:
                # permutations of values with positions: Python permutations correctly limits multiplicity
                lo=max(2,(3*d-B-C+H-1)//H);r=(-(B+C)*pow(H,-1,d))%d
                D0=lo+(r-lo)%d
                for D in (D0,D0+d,D0+2*d):
                    S['local_cases']+=1
                    if H==1:
                        U=2*d-B;assert D>U;S['ordinary_cut']+=1
                    else:
                        j=pow(H,-1,d)
                        assert (B,C)==(1,1) or sorted((B,C))==[1,d-H]
                        T=(2*(d-j) if B==C==1 else d-j+1)
                        assert (D-T)%d==0
                        if D<=T:S['special_witness_threshold']+=1
                        else:
                            U=2*d-j;assert D>U;S['special_cut']+=1
    # exact full-row witness checks on a representative family of Y shapes,
    # for every placement of the complementary pair and minimum/larger diagonals.
    for d in range(3,13):
        n=d+2
        for l1,l2 in ((1,1),(1,2),(2,2)):
            t=n-l1-l2-1
            if t<0:continue
            b=l1+l2;ch=[[] for _ in range(n)]
            for k in range(l1-1):ch[k+1].append(k)
            ch[b].append(l1-1)
            for k in range(l1,b-1):ch[k+1].append(k)
            ch[b].append(b-1)
            for k in range(b,n-1):ch[k+1].append(k)
            for a in range(1,d):
                if math.gcd(a,d)!=1:continue
                for i,j in itertools.permutations(range(n),2):
                    h=[1]*n;h[i]=a;h[j]=d-a;D=[]
                    for k,ds in enumerate(ch):
                        nxt=sum(h[z] for z in ds);lo=max(2,((len(ds)+1)*d-nxt+h[k]-1)//h[k]);r=(-nxt*pow(h[k],-1,d))%d
                        D.append(lo+(r-lo)%d)
                    for extra in (0,d):
                        DD=D[:];DD[b]+=extra;H=h[b];S['full_cases']+=1
                        if H>1:
                            z=pow(H,-1,d);T=sum((-z*h[k])%d for k in ch[b])
                            if DD[b]<=T:
                                proper(d,h,DD,ch,b);S['explicit_full_witnesses']+=1;continue
                            U=2*d-z
                        else:U=2*d-h[ch[b][0]]
                        assert DD[b]>U;S['full_cut_checks']+=1
    print(json.dumps(dict(S),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "local_cases": 39771,
  "ordinary_cut": 21711,
  "special_cut": 12202,
  "special_witness_threshold": 5858,
  "full_cases": 27888,
  "full_cut_checks": 26712,
  "explicit_full_witnesses": 1176
}
~~~

---

## Source: [weighted-rooted-forest-unit-obstruction.md](weighted-rooted-forest-unit-obstruction.md)

Source blob: `a7e800f9954b06c0671b9b51eeb28a0b8bd379a9`.

# Positive edge weights cannot improve the complementary-profile rooted-forest optimum

**Group 13 mathematical research grid — exact structural addendum.** Scope: acyclic diagonal-witness rooted forests, at most two nonnegative entries per relation column, complementary least-denominator d=s−2 profile, positive primitive target and exact cyclic quotient after adjoining x. This extends the preceding unit-weight branching obstruction to arbitrary positive integer shared-edge weights. No global modulus claim, no live or archived target data.

## 1. Setup and leaf obstruction

As in the preceding proof, every relation column must exceed the positive primitive target x in some row. Complementary fractional coefficients have pairwise sums at least one, so these witnesses are distinct and can be made diagonal by row permutation. Write A's diagonal D_i and at most one additional positive integer weight W_i in the designated parent row of column i. Assume the directed graph is acyclic (hence its components are rooted trees). Row i has children C_i and
~~~text
(Aλ)_i = D_i λ_i + Σ_(k∈C_i) W_k λ_k.
~~~
Take h=(a,d−a,1,…,1), gcd(a,d)=1, f=1−h/d, x=A f integral and positive with x_i<D_i. The strict row inequality is equivalently
~~~text
D_i h_i ≥ d + Σ_(k∈C_i) W_k(d−h_k).
~~~
Also D_i h_i+Σ W_k h_k is divisible by d. All h_i are units modulo d.

Leaf rows (no children) have D_i divisible by d. At any prime p|d they are zero rows of A mod p; their count is a lower bound for the raw prime-field defect. Since adjoining x lowers that defect by at most one, a cyclic augmented quotient requires at most two leaves in the entire forest. Thus one path, two paths, or a connected Y are the only topologies, even with arbitrary positive weights.

## 2. Exact weighted-parent obstruction

Suppose i is a special nonordinary row with numerator H=h_i>1 and at least one child. Let j=H^(-1) mod d, and define λ in fractional class j f by replacing the coordinate at i with −1/d, leaving the other special coordinate +1/d and every ordinary coordinate (d−j)/d. Then λ≤f coordinatewise. Define scaled child contribution
~~~text
T = Σ_(k∈C_i) W_k ((−j h_k) mod d).
~~~
The row congruence implies D_i≡T modulo d: multiply D_i H+Σ W_k h_k≡0 by j. If D_i≤T, the witness row y_i=(T−D_i)/d is nonnegative. All rows other than i and its parent have only positive λ contributions, hence nonnegative.

The subtlety with non-unit weights is the parent p of i, if present: its row has the negative contribution −W_i/d. But its own strictly witnessed row inequality gives
~~~text
D_p h_p ≥ d + W_i(d−H).
~~~
If the parent is ordinary, h_p=1 and D_p>W_i; its λ_p=(d−j)/d≥1/d. If the parent is the complementary special, h_p=d−H and dividing the same inequality gives D_p>W_i; its λ_p=1/d. These are the only possibilities, since H>1 and the other nonordinary value, if present, is its complement. Thus D_p λ_p>W_i/d in both cases, and the weighted negative contribution is harmless. All other child contributions are nonnegative. If i has no parent there is no such row to check.

It follows that D_i≤T produces a nonnegative proper nonempty integer balanced subvector y=Aλ≤A f=x. Integrality and balance follow from λ∈ℤ^s+ℤf; properness and nonemptiness follow from invertibility and λ≠0,f. Primitivity therefore forces
~~~text
D_i ≥ T+d
~~~
by its congruence. This is an exact obstruction for arbitrary positive parent and child weights, not a heuristic about small weights.

## 3. Unit-reduction determinant theorem

**Theorem.** In the stated rooted weighted-forest subclass, the exact smallest modulus attaining the primitive sharp complementary-profile gap is the preceding unit-weight two-path forest minimum. Arbitrary positive off-diagonal weights cannot improve it.

**Proof.** For an ordinary nonleaf row i, the strict witness inequality gives
~~~text
D_i ≥ d + Σ W_k(d−h_k) ≥ 2d−h_j
~~~
for any retained child j (all W_k≥1). The last value is precisely the least unary diagonal >d for a unit edge to child numerator h_j. For a special nonleaf row H, the previous theorem gives D_i≥d+T. Keeping one selected child with weight reduced to one requires the unit unary diagonal
~~~text
U_i = d + ((−H^(-1) h_j) mod d),
~~~
whose residue is nonzero because each h_j is a unit. Since the corresponding term of T has weight at least one, U_i≤D_i. For a leaf the minimal diagonal d is also no larger than D_i.

There are at most two leaves. In the Y case remove one incoming branch edge, yielding two disjoint paths; other cases already consist of one or two paths. Replace every off-diagonal weight by one and every diagonal by the corresponding minimum unary or leaf value just derived. The resulting product cannot exceed the original P. It is not necessary for this comparison forest itself to have cyclic quotient: the preceding two-path determinant lower bound holds for every arrangement of complementary deficits and minimal unit-path diagonals, independent of that extra restriction. The attained two-path construction meets this arithmetic lower bound, with exact cyclic quotient, primitive residual and positive dual. Therefore no original weighted forest has a smaller modulus P/d. ∎

This extends the restricted optimum all the way through positive weighted **acyclic** witness forests. The proof says nothing about components with directed cycles, non-complementary profiles, larger denominators, additional relation generators, or columns touching more than two rows.

## 4. Exact bounded verification

Use 5,600 deterministic synthetic rooted forests across d=3,…,30, with one path, two paths or a Y; complementary deficits permuted; positive parent weights sampled in 1,…,9; and diagonals chosen at or above the least integral strict-witness condition (additional multiples of d allowed).

- 2,925 cases have a special nonleaf row at or below its exact witness threshold. The verifier explicitly constructs the proper balanced subvector and checks its full integer coordinate box. Independent triangular solving recovers the asserted fractional class.
- 2,675 have no such deficient special row. Every row's minimum unit-reduced diagonal is verified no larger, and the comparison product no larger.

All checks passed. The proof above, rather than finite sampling, establishes the all-parameter restricted optimum. No cyclicity or actual LP gap is asserted for these generic sampled input matrices; they are controls of the local obstruction/product comparison only.

## Next falsifiable question

Can a **directed cycle with trees attached, or a mixture of one cyclic and one rooted component**, lower the complementary-profile optimum? Unlike the acyclic case, a weighted cycle can introduce determinant cancellation between two cycle permutations, so a diagonal-wise lower bound is not enough. Required evidence: an exact product-minus-cycle determinant identity and mod-prime cyclic quotient certificate after adjoining x, plus primitive residual and positive LP dual; otherwise an inequality showing cancellation cannot offset the weighted-row constraints in the allowed topology. Next executable action: enumerate the smallest unicyclic witness graphs with one/two sources, compare determinant cancellations and exact lattice-box primitivity against the attained two-path bound. This is unresolved here.

## Appendix: exact synthetic verifier

Run Python 3 standard library only. No archived or live target data.

~~~python
import itertools,math,random,json
from fractions import Fraction
from collections import Counter

def run():
    rng=random.Random(20261224);S=Counter()
    for d in range(3,31):
      n=d+2
      for trial in range(200):
        a=rng.choice([i for i in range(1,d) if math.gcd(i,d)==1]);h=[a,d-a]+[1]*d;rng.shuffle(h)
        # one path, two paths, or two-leaf Y; parent indices larger than children.
        shape=trial%3;p=[None]*n
        if shape==0:
            for i in range(n-1):p[i]=i+1
        elif shape==1:
            cut=rng.randrange(n-1)
            for i in range(n-1):
                if i!=cut:p[i]=i+1
        else:
            l=rng.randrange(1,n-1);k=rng.randrange(1,n-l);b=l+k
            for i in range(l-1):p[i]=i+1
            p[l-1]=b
            for i in range(l,b-1):p[i]=i+1
            p[b-1]=b
            for i in range(b,n-1):p[i]=i+1
        w=[rng.randrange(1,10) for i in range(n)];ch=[[] for i in range(n)]
        for j,i in enumerate(p):
            if i is not None:ch[i].append(j)
        D=[]
        for i,ds in enumerate(ch):
            total=sum(w[j] for j in ds);nxt=sum(w[j]*h[j] for j in ds)
            lo=max(2,((total+1)*d-nxt+h[i]-1)//h[i]);r=(-nxt*pow(h[i],-1,d))%d
            D.append(lo+(r-lo)%d+rng.randrange(3)*d)
        x=[D[i]+sum(w[j] for j in ds)-(D[i]*h[i]+sum(w[j]*h[j] for j in ds))//d for i,ds in enumerate(ch)]
        assert all(0<v<D[i] for i,v in enumerate(x))
        S['fixtures']+=1;blocked=False
        for i,ds in enumerate(ch):
            if h[i]==1 or not ds:continue
            j=pow(h[i],-1,d);T=sum(w[k]*((-j*h[k])%d) for k in ds)
            assert (D[i]-T)%d==0
            if D[i]<=T:
                z=[(-j*v)%d for v in h];z[i]=-1
                y=[]
                for k,cs in enumerate(ch):
                    num=D[k]*z[k]+sum(w[u]*z[u] for u in cs);assert num%d==0;y.append(num//d)
                assert any(y) and y!=x and all(0<v<D[k] for k,v in enumerate(x)) and all(0<=v<=u for v,u in zip(y,x))
                # Independent triangular solve verifies the exact class.
                lam=[]
                for k,cs in enumerate(ch):lam.append((Fraction(y[k])-sum(w[u]*lam[u] for u in cs))/D[k])
                assert lam==[Fraction(v,d) for v in z]
                S['proper_witnesses']+=1;blocked=True;break
        if blocked:continue
        U=[]
        for i,ds in enumerate(ch):
            if not ds:U.append(d)
            else:
                k=ds[0];u=d+(-h[k]*pow(h[i],-1,d))%d
                assert D[i]>=u;U.append(u)
        assert math.prod(U)<=math.prod(D)
        S['unit_reductions']+=1
    print(json.dumps(dict(S),indent=2))
if __name__=='__main__':run()
~~~

~~~json
{
  "fixtures": 5600,
  "unit_reductions": 2675,
  "proper_witnesses": 2925
}
~~~

---

## Source: [functional-cycle-determinant-obstruction.md](functional-cycle-determinant-obstruction.md)

Source blob: `34b18419627fadf49fa631c3f3f9a2c8fc7c95a2`.

# Weighted cycle cancellation cannot beat the two-path optimum in the two-sparse complementary model

**Group 13 mathematical research grid — exact structural bridge.** Scope: square full-rank nonnegative relation matrices with at most two nonzero coordinates per column, the complementary least-denominator d=s−2 fractional profile, a positive primitive residual on distinct support labels, and an exact cyclic quotient after adjoining that residual. This includes all acyclic and cyclic directed witness topologies with arbitrary positive edge weights. It does **not** cover relation columns supported on three or more rows (for example the separate star-core hub construction), other deficit profiles/denominators, or global modulus optimality. No live optimizer or archived factors are used.

## 1. Restricted model and diagonal identification

Let d≥2, s=d+2, and h be a permutation of
~~~text
(a, d−a, 1,...,1),    gcd(a,d)=1
~~~
with d ordinary ones. Set f_i=1−h_i/d, a vector of least denominator d, with sum f_i=d. Let A be a nonnegative integer s×s matrix of full rank, every column having at most two nonzeros. Its positive integer residual x=A f is assumed primitive in a cyclic residue group with s distinct nonzero support labels and exact lattice
~~~text
Λ = A Z^s + Z x.
~~~
The order of x modulo A Z^s is d by invertibility, so the modulus/index is |det A|/d.

Every column is a nonzero balanced relation and cannot fit under x (otherwise it is a proper balanced subvector, because it uses at most two coordinates). Thus each column has a witness coordinate where its value is strictly greater than the target count. For any two columns, their coefficients f_i+f_j≥1: the two special deficits sum d, and any special plus ordinary deficit is at most d. Two witness columns cannot exceed x in the same row, because their fractional contributions alone would exceed that row. There are s rows and s columns, so the witness rows form a bijection. Relabel rows so that column i's witness is its diagonal D_i>x_i≥1. The column has at most one other nonzero, a positive integer W_i in row p_i≠i; draw a directed edge from i to its parent p_i if present. A column with no additional entry is a root. This is a functional directed graph: each weak component is a rooted tree or a unique directed cycle (length at least two) with in-trees attached.

For each row i let C_i be its children (incoming columns). Then
~~~text
(Aλ)_i = D_i λ_i + Σ_(j ∈ C_i) W_j λ_j.
~~~
Positivity, strict witness inequality x_i<D_i and integrality give
~~~text
D_i h_i ≥ d + Σ_(j ∈ C_i) W_j (d−h_j),
D_i h_i + Σ_(j ∈ C_i) W_j h_j ≡ 0 mod d.
~~~
All h_i are units modulo d. These are exact row constraints; no LP relaxation is used.

## 2. Universal primitive-row lower bound

Define nonzero residues
~~~text
α_ij = (−h_j h_i^(-1)) mod d,    in {1,…,d−1}
~~~
for every directed edge j→i.

**Lemma.** Primitivity implies, at every row i,
~~~text
D_i ≥ d + Σ_(j ∈ C_i) W_j α_ij.
~~~
This is valid whether the graph is acyclic or cyclic.

**Proof.** An ordinary row h_i=1 has α_ij=d−h_j and the strict row inequality already proves it. For a leaf C_i empty, the congruence implies d divides D_i, and D_i>0 gives D_i≥d. It remains a nonordinary special row with children. Write H=h_i>1, j=H^(-1) mod d and T=Σ_(k ∈ C_i) W_k ((−j h_k) mod d). The row congruence gives D_i≡T mod d. If D_i≤T, take λ in the fractional class j f with λ_i=−1/d, at the other special coordinate +1/d, and at all ordinary coordinates (d−j)/d. Thus λ≤f, and λ∈Z^s+Zf.

At row i the proposed balanced vector y=Aλ has coordinate (T−D_i)/d≥0. Elsewhere all contributions are nonnegative except for the possible negative contribution −W_i/d at parent p_i. Its strict witness inequality gives
~~~text
D_(p_i) h_(p_i) ≥ d + W_i(d−H).
~~~
If the parent is ordinary, D_(p_i)>W_i and λ_(p_i)=(d−j)/d≥1/d. If it is the complementary special, h_(p_i)=d−H and the same inequality gives D_(p_i)>W_i, while λ_(p_i)=1/d. Thus in either case the parent's own diagonal contribution outweighs the negative child term, irrespective of any additional incoming edges. All other contributions there are nonnegative. If no parent exists this check is vacuous. This argument does not use a topological order and applies also if the parent is on a cycle.

It follows that y is nonnegative, integral, balanced and at most x. Since A is invertible and λ differs from both zero and f, y is nonempty and proper. This contradicts primitivity. Hence D_i>T, and its congruence gives D_i≥T+d. ∎

The minimum diagonal vector for a fixed weighted graph that meets these necessary bounds will be denoted
~~~text
D_i^*(W) = d + Σ_(j ∈ C_i) W_j α_ij.
~~~
These values also meet the row congruences. We use them only as an arithmetic lower comparison; this comparison matrix need not itself be primitive or have a cyclic quotient.

## 3. Determinant cancellation and monotone weight reduction

In a rooted-tree component, repeated expansion at leaf rows proves the determinant is the product of its D_i. In a unicyclic component with directed cycle C of length ℓ, the same leaf expansions leave the cycle submatrix. The latter has just the diagonal and cyclic-shift determinant terms, so the component determinant equals
~~~text
P_off · (P_C + (−1)^(ℓ−1) Q_C),
P_off = product of D_i outside C,
P_C = product of D_i on C,
Q_C = product of W_i on the cycle edges.
~~~
Here every cycle row receives one cycle edge; the lemma gives D_i≥d+that incoming W times α, strictly greater than the corresponding W. Thus P_C>Q_C. Every admissible component determinant is strictly positive, even in the subtraction case of an even cycle, so the full determinant is positive.

With weights fixed, reducing each diagonal to D_i^*(W) cannot increase the determinant: tree factors are positive and increasing, the cycle factor P_C±Q_C is positive and increasing in its diagonals, and off-cycle products are increasing. Now gradually reduce every shared edge weight to one, updating D_i^* at its receiving row.

For a tree edge (including any edge attached to a cycle from outside), Q_C is unchanged, and decreasing the receiving diagonal cannot increase the determinant. For a cycle edge W with its receiving row i, after omitting common positive off-cycle factors the dependence on this one weight is affine, with slope
~~~text
α_i · product of other cycle diagonals
   + (−1)^(ℓ−1) · product of other cycle weights.
~~~
For an odd cycle it is positive by inspection. For an even cycle, each other cycle diagonal is strictly greater than its corresponding incoming cycle weight, and α_i≥1. Therefore the slope is still strictly positive. The argument holds at every intermediate positive weight vector, because D^*(W) always contains the positive d term. Thus **even determinant cancellation cannot make larger edge weights helpful**: minimization of each weight down to one never increases the determinant.

This is a comparison of determinants, not a claim that the modified matrix has the same cyclic quotient or primitive residual.

## 4. Cyclic quotient limits sources and components

Let L_c be the number of leaves (rows with no incoming columns) in each weak component c of the original graph. Each such row is a single D_i with d|D_i, so it vanishes modulo any prime p|d. Independently, the integral row equations give A h≡0 mod d, and every entry of h is a unit modulo d. On each component this gives a nonzero right-kernel vector modulo p, regardless of whether it has any leaves. Each square component therefore has both a rank defect at least one and a rank defect at least L_c. Their defects add over the block diagonal decomposition, giving
~~~text
defect_p(A) ≥ Σ_c max(1,L_c).
~~~
After adjoining x, one new column can reduce defect at most by one. Since the augmented quotient is cyclic, its mod-p defect is at most one (including the possibility p no longer divides the index). Hence
~~~text
Σ_c max(1,L_c) ≤ 2.
~~~
This is a necessary constraint on the topology; it does not assert cyclicity whenever that inequality holds.

## 5. Cutting cycles reduces to the attained path-forest optimum

After weight reduction let every shared edge have weight one and diagonal D_i^*=d+Σ α_ij. For a unicyclic component, delete one cycle edge and recompute the receiving row's minimum diagonal, now reduced by its α. If the cycle has any attached tree, choose its receiving vertex at a cycle vertex with a noncycle child, which exists. Otherwise choose any cycle edge.

With P_off and P_C as before, old component determinant is P_off(P_C+σ), σ=(−1)^(ℓ−1), and after the cut the component is a rooted tree whose determinant is the product of its new diagonals:
~~~text
P_off [P_C − α_i product of other cycle diagonals].
~~~
The reduction is P_off[α_i product of other cycle diagonals + σ], strictly positive since α_i≥1, ℓ≥2 and all other cycle diagonals are at least d+1. This comparison holds even when σ=−1. Thus cutting **strictly lowers** the determinant despite removing the subtraction term.

In a nonpure unicycle, choose the receiving vertex with a noncycle child as above; after the cut it still has an incoming edge, so the number of leaves does not increase. In a pure cycle the cut creates one leaf. Rooted components are unchanged. The resulting forest has exactly Σ_c max(1,L_c) leaves, hence at most two by the cyclic quotient constraint. Its components are therefore one path, two paths, or a single rooted Y tree. In the Y case cut one of the two incoming branch edges and reduce the branch diagonal by its α; this strictly decreases the product and produces two paths with the same two leaves. Every remaining leaf diagonal is d, and every remaining unary diagonal is d+α.

We have reduced to a comparison of unit directed path products with one or two blocks. The preceding path-forest theorem established the smallest possible such product, even without requiring the comparison forest itself to have a cyclic quotient. Reconnect the paths into a cycle in the same numerator order; the minimal consistent cyclic diagonal at each row is d+α≤2d−1. The previous complementary-profile cyclic optimum gave
~~~text
P_min = min_{a unit mod d} (d+a)(d+u)(d+1)(2d−1)^(d−1),
u = −a^(-1) mod d.
~~~
Cutting one or two unit edges to form paths replaces one or two cyclic diagonals by d. Thus a path product with k=1,2 components is at least d^k P_min/(2d−1)^k. Dividing by d, the smaller bound occurs at k=2. The explicit singleton-plus-path construction attains it, has a cyclic augmented quotient, distinct nonzero labels, primitive residual and exact positive LP dual as proved separately.

**Theorem (restricted complete topology optimum).** Among all matrices in Section 1 (complementary least-denominator profile, every nonnegative column supported on at most two rows, arbitrary positive integer edge weights, all functional weak component topologies), the minimum possible modulus of a primitive target with exact cyclic augmented lattice is
~~~text
m_min = d P_min/(2d−1)^2.
~~~
For d≥3 this is the minimum over a of d(d+a)(d+1)(d+u)(2d−1)^(d−3); for d=2 it is 18. Every genuine directed-cycle topology has a strictly larger determinant than the path comparison bound. The construction attains L(X)=d and I(X)=1, so the same restricted optimum holds if the sharp support gap is additionally required.

This does not bound relation matrices with columns on three or more rows. In particular the separate star-core construction uses a hub column with more than two nonzero entries and lies entirely outside the functional witness graph argument. Its reported different topology savings and scaled-gap questions do not conflict with this result.

## 6. Independent exact bounded controls

The verifier uses standard-library exact Bareiss determinants, rational Gaussian solving, modular rank, graph components/cycles, and integer row inequalities. All generated weighted graphs are synthetic.

**Functional graph controls (1,836 fixtures):** d=2,…,18, nine shape modes (pure cycle; one/two tails; Y tail; cycle plus path; two cycles; overleaf; tail-cycle plus path; general random functional graph), twelve seeds each. Complementary deficits are shuffled, positive weights sampled, and diagonals chosen integral with strict row box but not assumed primitive.

- All independently computed matrix determinants agree with the component formula.
- 2,484 prime-field rank defect checks agree with the component lower obstruction; 358 fixtures have more than two allowed leaf/component units and so cannot have a cyclic augmented quotient.
- 590 deficient special rows give an explicit proper balanced subvector, with independent full rational solve verifying its class.
- 1,246 fixtures pass all row bounds; every reduction to minimum diagonals and every subsequent 12,763 shared weight-to-one comparison is nonincreasing in determinant.
- 1,336 cycle cuts strictly decrease determinant and leave a forest with exactly the predicted leaf count.
- 956 of the row-bound fixtures meet the leaf/component limit and their reduced forest index is at least the attained path bound.

These tests control each proof step; a fixture passing the row bounds is not asserted primitive.

**Smaller-index controls:** another 1,350 weighted synthetics for d=3,…,7, with minimum strict row-congruence diagonals. Fifteen have index below the attained path bound; all fifteen fail cyclicity by exact submaximal-minor gcd, so none supports the required residue representation. This is a finite negative control, not the theorem's basis.

**More stringent cyclic/dual negative controls:** enumerate 1,868 unit pure-cycle arrangements d=3,…,20, all complementary a and separations, taking the minimum strict row-congruence diagonals without imposing the primitive-row bound. Of these, 676 have modulus below the valid path bound. Every one of those 676 has a cyclic quotient (consistent unit orientation and exact residue labels with r_s=1), distinct nonzero labels, a positive exact configuration dual of value d, and an independently verified proper balanced subvector. Thus none is primitive, despite retaining cyclicity and the LP value.

For example d=8, one undershooting pure cycle has
~~~text
h = (3,1,5,1,1,1,1,1,1,1),
D = (5,11,3,15,15,15,15,15,15,13),
x = (4,10,2,14,14,14,14,14,14,12),
m = 3054111328 < 7381125000 (valid path bound),
r = (1221644531,444234375,2906033203,9871875,3053453203,
     43875,3054108403,195,3054111315,1),
proper balanced y = (0,7,1,10,10,10,10,10,10,8).
~~~
The dual Aᵀz=1 is verified strictly positive and has z·x=8. The full relation lattice identity follows from the consistent unit cycle and exact denominator of f; its positive integral-valued dual on balanced vectors gives L=8. But y≤x is nonempty and proper, with zero residue sum, so I≥2. The gap is therefore not the sharp target seven. This explicit negative control separates smaller cyclic index and positive dual from primitive sharpness.

All exact checks pass. No general global optimum or objective/timing claim is made.

## Next falsifiable question

The complete topology obstruction still assumes **complementary numerator profiles at least denominator d=s−2**. In the preceding determinant note, primitive residuals at this denominator were shown to force all deficit numerators h_i coprime to d and their nonempty strict carry sets pairwise disjoint, covering the d−2 interior times. A bounded profile search through d=42 found only the ordinary ones plus a complementary pair. Is that complementary form actually forced for every d?

Evidence required: a proof that the carry-set partition with total numerator sum 2d and s=d+2 necessarily has a complementary pair and all remaining entries one, or an explicit higher-denominator interior-time partition with at least three nonordinary numerators and exact verification of all conditions. Next executable action: reformulate the carry sets as finite rational Beatty floor sets B_h={floor(kd/h):1≤k<h}; use exact set-packing and divisibility tests to seek a noncomplementary counterexample or a proof of forced containment structure. If complementarity is forced, the topology theorem would apply to all two-sparse minimal-denominator profiles; if not, the new profiles give a genuinely distinct route. This question is unresolved in this note.

## Appendix: complete exact synthetic verifier and aggregate output

Run with Python 3 standard library only. No network or archive input is needed.

~~~python
import itertools,math,json,random
from fractions import Fraction
from collections import Counter

def det(A):
    a=[list(x) for x in A];n=len(a)
    if n==0:return 1
    sign=1;prev=1
    for k in range(n-1):
        j=next((j for j in range(k,n) if a[j][k]),None)
        if j is None:return 0
        if j!=k:a[j],a[k]=a[k],a[j];sign=-sign
        p=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                z=a[i][j]*p-a[i][k]*a[k][j];assert z%prev==0;a[i][j]=z//prev
            a[i][k]=0
        prev=p
    return sign*a[-1][-1]

def solve(A,b):
    n=len(A);M=[list(map(Fraction,row))+[Fraction(v)] for row,v in zip(A,b)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j]);M[i],M[j]=M[j],M[i];q=M[j][j];M[j]=[v/q for v in M[j]]
        for i in range(n):
            if i!=j:
                q=M[i][j];M[i]=[a-q*b for a,b in zip(M[i],M[j])]
    return [r[-1] for r in M]

def rankmod(A,p):
    A=[[v%p for v in row] for row in A];r=0
    for j in range(len(A[0])):
        k=next((i for i in range(r,len(A)) if A[i][j]),None)
        if k is None:continue
        A[k],A[r]=A[r],A[k];z=pow(A[r][j],-1,p)
        for i in range(r+1,len(A)):
            q=A[i][j]*z%p;A[i]=[(a-q*b)%p for a,b in zip(A[i],A[r])]
        r+=1
        if r==len(A):break
    return r

def prime_factors(N):
    out=[];p=2
    while p*p<=N:
        if N%p==0:
            out.append(p)
            while N%p==0:N//=p
        p+=1 if p==2 else 2
    if N>1:out.append(N)
    return out

def childsets(parent):
    ch=[[] for _ in parent]
    for j,i in enumerate(parent):
        if i is not None:
            assert i!=j;ch[i].append(j)
    return ch

def components(parent):
    n=len(parent);ch=childsets(parent);seen=set();out=[]
    for i in range(n):
        if i in seen:continue
        S={i};stack=[i]
        while stack:
            j=stack.pop();adj=ch[j]+([parent[j]] if parent[j] is not None else [])
            for k in adj:
                if k not in S:S.add(k);stack.append(k)
        seen|=S;path=[];j=i
        while j is not None and j not in path:path.append(j);j=parent[j]
        cyc=[] if j is None else path[path.index(j):]
        out.append((S,cyc))
    return out

def matrix(parent,D,w):
    n=len(parent);return [[D[i]*int(i==j)+w[j]*int(parent[j]==i) for j in range(n)] for i in range(n)]

def formula(parent,D,w):
    z=1
    for S,cy in components(parent):
        if cy:
            z*=math.prod(D[i] for i in S-set(cy))*(math.prod(D[i] for i in cy)+(-1)**(len(cy)-1)*math.prod(w[i] for i in cy))
        else:z*=math.prod(D[i] for i in S)
    return z

def minimum(d,h,parent,w):
    ch=childsets(parent)
    return [d+sum(w[j]*((-h[j]*pow(h[i],-1,d))%d) for j in ds) for i,ds in enumerate(ch)]

def bound(d):
    if d==2:return 18
    return min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

def shape(n,mode,rng):
    p=[None]*n
    def cycle(ids):
        for i,j in zip(ids,ids[1:]+ids[:1]):p[i]=j
    def tail(ids,end):
        for i,j in zip(ids,ids[1:]):p[i]=j
        if ids:p[ids[-1]]=end
    def path(ids):
        for i,j in zip(ids,ids[1:]):p[i]=j
    if mode=='pure':cycle(list(range(n)))
    elif mode=='tail':
        c=rng.randrange(2,n);cycle(list(range(c)));tail(list(range(c,n)),rng.randrange(c))
    elif mode=='two_tails':
        c=rng.randrange(2,n-1);k=rng.randrange(c+1,n);cycle(list(range(c)));tail(list(range(c,k)),rng.randrange(c));tail(list(range(k,n)),rng.randrange(c))
    elif mode=='y_tail':
        if n<5:return shape(n,'two_tails',rng)
        c=rng.randrange(2,n-2);b=n-1;k=rng.randrange(c+1,b);cycle(list(range(c)));tail(list(range(c,k)),b);tail(list(range(k,b)),b);p[b]=rng.randrange(c)
    elif mode=='cycle_path':
        c=rng.randrange(2,n);cycle(list(range(c)));path(list(range(c,n)))
    elif mode=='two_cycles':
        c=rng.randrange(2,n-1);cycle(list(range(c)));cycle(list(range(c,n)))
    elif mode=='overleaf':
        c=2;cycle([0,1])
        for j in range(2,n):p[j]=rng.randrange(2)
    elif mode=='tail_cycle_path':
        if n<4:return shape(n,'cycle_path',rng)
        c=rng.randrange(2,n-1);k=rng.randrange(c+1,n);cycle(list(range(c)));tail(list(range(c,k)),rng.randrange(c));path(list(range(k,n)))
    else:
        # General functional graph, no self loops, including extra components.
        for i in range(n):
            if rng.random()<.85:p[i]=rng.choice([j for j in range(n) if i!=j])
    return p

def make(d,mode,seed,small=False):
    n=d+2;rng=random.Random(20261224+10000*d+100*['pure','tail','two_tails','y_tail','cycle_path','two_cycles','overleaf','tail_cycle_path','random'].index(mode)+seed)
    a=rng.choice([v for v in range(1,d) if math.gcd(v,d)==1]);h=[a,d-a]+[1]*d;rng.shuffle(h)
    parent=shape(n,mode,rng);ch=childsets(parent);w=[rng.randrange(1,4 if small else 8) for i in range(n)]
    D=[]
    for i,ds in enumerate(ch):
        S=sum(w[j] for j in ds);H=sum(w[j]*h[j] for j in ds);lo=max(2,((S+1)*d-H+h[i]-1)//h[i]);r=(-H*pow(h[i],-1,d))%d
        D.append(lo+(r-lo)%d+(0 if small else rng.randrange(3)*d))
    x=[D[i]+sum(w[j] for j in ds)-(D[i]*h[i]+sum(w[j]*h[j] for j in ds))//d for i,ds in enumerate(ch)]
    assert all(0<t<D[i] for i,t in enumerate(x))
    A=matrix(parent,D,w);return h,parent,w,D,x,A

def witness(d,h,parent,w,D,x,A,i):
    assert h[i]>1
    j=pow(h[i],-1,d);z=[(-j*t)%d for t in h];z[i]=-1
    y=[]
    for row in A:
        v=sum(t*u for t,u in zip(row,z));assert v%d==0;y.append(v//d)
    assert any(y) and y!=x and all(0<=v<=u for v,u in zip(y,x))
    assert solve(A,y)==[Fraction(v,d) for v in z]
    return y

def minor_gcd(A,k):
    n=len(A);m=len(A[0]);g=0
    for I in itertools.combinations(range(n),k):
        for J in itertools.combinations(range(m),k):
            g=math.gcd(g,det([[A[i][j] for j in J] for i in I]))
            if g==1:return 1
    return g

def in_lattice(d,h,lam):
    return any(all((x+Fraction(j*y,d)).denominator==1 for x,y in zip(lam,h)) for j in range(d))

def run():
    S=Counter();mode_stats={};ex=None;controls=Counter()
    modes=['pure','tail','two_tails','y_tail','cycle_path','two_cycles','overleaf','tail_cycle_path','random']
    for d,mode,seed in itertools.product(range(2,19),modes,range(12)):
        h,parent,w,D,x,A=make(d,mode,seed);n=len(h);ch=childsets(parent);N=det(A);assert N==formula(parent,D,w);S['fixtures']+=1
        st=mode_stats.setdefault(mode,Counter());st['fixtures']+=1
        if N==0:S['singular']+=1;st['singular']+=1;continue
        assert N%d==0
        comp=components(parent);L=sum(max(1,sum(not ch[i] for i in V)) for V,cy in comp)
        B=[row+[x[i]] for i,row in enumerate(A)]
        for p in prime_factors(d):
            assert n-rankmod(A,p)>=L and n-rankmod(B,p)>=L-1
            S['prime_defect_checks']+=1
        if L>2:S['leaf_component_obstruction']+=1;st['leaf_obstruction']+=1
        low=minimum(d,h,parent,w);deficient=[i for i in range(n) if D[i]<low[i]]
        if deficient:
            y=witness(d,h,parent,w,D,x,A,deficient[0]);S['explicit_proper_witnesses']+=1;st['proper_witnesses']+=1;continue
        assert N>0 and N>=formula(parent,low,w)>0
        S['diagonal_reductions']+=1;st['row_bounds_pass']+=1
        cur=w[:];last=formula(parent,low,cur)
        for j,k in enumerate(parent):
            if k is not None:
                cur[j]=1;val=formula(parent,minimum(d,h,parent,cur),cur)
                assert 0<val<=last;last=val;S['edge_weight_reductions']+=1
        Dunit=minimum(d,h,parent,cur);assert last==det(matrix(parent,Dunit,cur))
        pp=parent[:];old=last
        for V,cy in comp:
            if not cy:continue
            roots=[v for v in cy if any(j not in cy for j in ch[v])]
            v=roots[0] if roots else cy[0];j=next(u for u in cy if pp[u]==v);pp[j]=None
            val=formula(pp,minimum(d,h,pp,cur),cur)
            assert 0<val<old;old=val;S['cycle_cuts']+=1
        assert all(not cy for V,cy in components(pp))
        C=childsets(pp);assert sum(not ds for ds in C)==L
        assert old==math.prod(minimum(d,h,pp,cur))
        if L<=2:assert old//d>=bound(d) and N>=old;S['forest_lower_checks']+=1;st['forest_lower_checks']+=1
    # More targeted smaller-index negative controls, including exact cyclicity,
    # distinct nonzero labels via lattice membership, and exact positive dual.
    for d,mode,seed in itertools.product(range(3,8),modes,range(30)):
        h,parent,w,D,x,A=make(d,mode,seed,True);n=len(h);N=det(A);controls['fixtures']+=1
        if not N or abs(N)//d>=bound(d):continue
        controls['smaller_index']+=1;B=[row+[x[i]] for i,row in enumerate(A)]
        if minor_gcd(B,n-1)!=1:controls['noncyclic']+=1;continue
        controls['cyclic']+=1
        z=solve(list(zip(*A)),[1]*n)
        if min(z)<=0:controls['nonpositive_dual']+=1;continue
        controls['positive_dual']+=1
        assert sum(v*u for v,u in zip(z,x))==d
        e=[ [int(i==j) for i in range(n)] for j in range(n)]
        if any(in_lattice(d,h,solve(A,v)) for v in e) or any(in_lattice(d,h,solve(A,[a-b for a,b in zip(e[i],e[j])])) for i,j in itertools.combinations(range(n),2)):
            controls['label_collision']+=1;continue
        controls['cyclic_positive_distinct']+=1
        low=minimum(d,h,parent,w);i=next(i for i,v in enumerate(D) if v<low[i]);y=witness(d,h,parent,w,D,x,A,i);controls['proper_balanced']+=1
        if ex is None:ex=dict(d=d,mode=mode,index=abs(N)//d,forest_bound=bound(d),h=h,parent=parent,w=w,D=D,x=x,y=y,dual=[str(v) for v in z])
    # Deliberately constructed lower-index, cyclic, positive-dual pure cycle
    # using the minimally strict diagonal choices, as a nonprimitive control.
    pure=Counter();example=None
    for d in range(3,21):
      n=d+2;parent=[(i-1)%n for i in range(n)];w=[1]*n
      for a in range(1,d):
        if math.gcd(a,d)!=1:continue
        for k in range(d+1):
            h=[a]+[1]*k+[d-a]+[1]*(d-k);D=[]
            for i,v in enumerate(h):
                nxt=h[(i+1)%n];lo=max(2,(2*d-nxt+v-1)//v);D.append(lo+(-nxt*pow(v,-1,d)-lo)%d)
            A=matrix(parent,D,w);N=det(A);assert N%d==0 and N>0;m=N//d;pure['fixtures']+=1
            if m>=bound(d):continue
            pure['smaller_cyclic']+=1
            x=[D[i]+1-(D[i]*h[i]+h[(i+1)%n])//d for i in range(n)]
            r=[0]*n;r[-1]=1
            for i in range(n-2,-1,-1):r[i]=(-D[i+1]*r[i+1])%m
            assert all(sum(a*b for a,b in zip(c,r))%m==0 for c in zip(*A))
            assert sum(a*b for a,b in zip(x,r))%m==0
            assert len(set(r))==n and 0 not in r
            z=solve(list(zip(*A)),[1]*n);assert min(z)>0 and sum(a*b for a,b in zip(z,x))==d
            i=next(i for i,v in enumerate(D) if v<minimum(d,h,parent,w)[i]);y=witness(d,h,parent,w,D,x,A,i);assert sum(a*b for a,b in zip(y,r))%m==0
            pure['proper_balanced']+=1
            if example is None:example=dict(d=d,m=m,forest_bound=bound(d),h=h,D=D,x=x,r=r,y=y,dual=[str(v) for v in z])
    print(json.dumps(dict(main=dict(S),modes=mode_stats,smaller_controls=dict(controls),example=ex,pure_cycle_negative_controls=dict(pure),pure_cycle_example=example),indent=2))
if __name__=='__main__':run()
~~~

~~~json
{
  "main": {
    "fixtures": 1836,
    "prime_defect_checks": 2484,
    "diagonal_reductions": 1246,
    "edge_weight_reductions": 12763,
    "cycle_cuts": 1336,
    "forest_lower_checks": 956,
    "leaf_component_obstruction": 358,
    "explicit_proper_witnesses": 590
  },
  "modes": {
    "pure": {
      "fixtures": 204,
      "row_bounds_pass": 124,
      "forest_lower_checks": 124,
      "proper_witnesses": 80
    },
    "tail": {
      "fixtures": 204,
      "row_bounds_pass": 120,
      "forest_lower_checks": 120,
      "proper_witnesses": 84
    },
    "two_tails": {
      "fixtures": 204,
      "row_bounds_pass": 134,
      "forest_lower_checks": 134,
      "proper_witnesses": 70
    },
    "y_tail": {
      "fixtures": 204,
      "row_bounds_pass": 137,
      "forest_lower_checks": 137,
      "proper_witnesses": 67
    },
    "cycle_path": {
      "fixtures": 204,
      "row_bounds_pass": 130,
      "forest_lower_checks": 130,
      "proper_witnesses": 74
    },
    "two_cycles": {
      "fixtures": 204,
      "row_bounds_pass": 130,
      "forest_lower_checks": 130,
      "proper_witnesses": 74
    },
    "overleaf": {
      "fixtures": 204,
      "row_bounds_pass": 184,
      "forest_lower_checks": 12,
      "leaf_obstruction": 192,
      "proper_witnesses": 20
    },
    "tail_cycle_path": {
      "fixtures": 204,
      "row_bounds_pass": 134,
      "forest_lower_checks": 134,
      "proper_witnesses": 70
    },
    "random": {
      "fixtures": 204,
      "row_bounds_pass": 153,
      "forest_lower_checks": 35,
      "leaf_obstruction": 166,
      "proper_witnesses": 51
    }
  },
  "smaller_controls": {
    "fixtures": 1350,
    "smaller_index": 15,
    "noncyclic": 15
  },
  "example": null,
  "pure_cycle_negative_controls": {
    "fixtures": 1868,
    "smaller_cyclic": 676,
    "proper_balanced": 676
  },
  "pure_cycle_example": {
    "d": 8,
    "m": 3054111328,
    "forest_bound": 7381125000,
    "h": [
      3,
      1,
      5,
      1,
      1,
      1,
      1,
      1,
      1,
      1
    ],
    "D": [
      5,
      11,
      3,
      15,
      15,
      15,
      15,
      15,
      15,
      13
    ],
    "x": [
      4,
      10,
      2,
      14,
      14,
      14,
      14,
      14,
      14,
      12
    ],
    "r": [
      1221644531,
      444234375,
      2906033203,
      9871875,
      3053453203,
      43875,
      3054108403,
      195,
      3054111315,
      1
    ],
    "y": [
      0,
      7,
      1,
      10,
      10,
      10,
      10,
      10,
      10,
      8
    ],
    "dual": [
      "70846573/381763916",
      "28265213/381763916",
      "117832901/381763916",
      "17595401/381763916",
      "24277901/381763916",
      "23832401/381763916",
      "23862101/381763916",
      "23860121/381763916",
      "23860253/381763916",
      "27531051/381763916"
    ]
  }
}
~~~

---

## Source: [minimum-denominator-complementary-profile-theorem.md](minimum-denominator-complementary-profile-theorem.md)

Source blob: `b0766a5d9037e6d774c05fef66db03384dfd0c41`.

# Minimal-denominator primitive sharp residuals have a forced complementary fractional profile

**Group 13 mathematical research grid — exact structural theorem.** Scope: primitive balanced residuals on sharp support size s with a least-denominator rational optimum d=s−2. This resolves the complementary-profile question left open by the earlier determinant note. The profile theorem is independent of relation-matrix column sparsity. The final application to the sparse cyclic-quotient model is explicitly restricted. No global optimal modulus, external priority claim, archived factors or live optimizer action.

## 1. Statement

Let X be a primitive balanced multiset on s=d+2 distinct nonzero support residues, d≥2. Suppose its real primitive-atom configuration LP has optimum at least d, and an optimal vertex is represented by s strictly fractional positive atom coefficients f_i∈(0,1) of least common denominator **exactly d**:
~~~text
X = Σ_i f_i A_i,    f_i = 1 − h_i/d,
h_i ∈ {1,…,d−1}.
~~~
Here A_i is a nonempty primitive balanced residue multiset. Then necessarily
~~~text
Σ f_i = d,
{h_i} = {a, d−a, 1, …, 1}
~~~
as an unordered multiset, for some 1≤a<d with gcd(a,d)=1, and d ordinary ones. The case a=1 includes only one nonordinary numerator for d>2; at d=2 all four values are one.

In the sharp-support setting the hypotheses on s fractional positive coefficients follow from the earlier complementary rounding upper bound and optimal-vertex support argument: primitive I=1, sharp gap s−3 imply floor L=s−2=d, and all s positive columns must be fractional. The new theorem assumes the least denominator is the lower-bound case d; it does not assert every sharp primitive residual has that denominator.

## 2. Exact strict-carry partition

Since Σf_i≥d, Σh_i≤d(s−d)=2d. For t=0,…,d−1 let q_i(t)={t h_i/d}. Call t good if every q_i(t)≤f_i. For a good t, the combination
~~~text
Y_t = Σ_i q_i(t) A_i
    = t(Σ_i A_i − X) − Σ_i floor(t h_i/d) A_i
~~~
is an integer balanced nonnegative submultiset of X. The first expression gives its nonnegativity and box condition, the second integrality and balance. Since all A_i are nonempty and coefficients are nonnegative, Y_t=0 requires all q_i=0, and Y_t=X requires all q_i=f_i. The least denominator d implies these occur only at t=0 and t=d−1 respectively: in the latter case (t+1)h_i≡0 mod d for all i. Thus primitivity says that only t=0,d−1 are good.

Define the strict carry set for a numerator h by
~~~text
B_h = { t ∈ {1,…,d−2}: t h mod d > d−h }.
~~~
Every interior t must be covered by at least one B_(h_i). For g=gcd(h,d), over the full t range {0,…,d−1}, the residues t h mod d run through all multiples of g each g times. The strict ones greater than d−h number h−g; neither endpoint is bad. Hence
~~~text
d−2 ≤ |union_i B_(h_i)|
    ≤ Σ_i (h_i−gcd(h_i,d))
    ≤ Σ_i h_i−s
    ≤ 2d−(d+2)=d−2.
~~~
All inequalities are equalities. It follows that Σh_i=2d, hence Σf_i=d, every h_i is coprime to d, and the nonempty strict carry sets are pairwise disjoint and partition the entire interior. Repeated h>1 is impossible, since B_h then has h−1>0 elements.

These equalities, already identified in the earlier minimum-denominator argument, impose stronger structure than just the count of distinct numerators. The following containment lemma resolves it.

## 3. Strict carry-set containment is divisibility in the lower half

**Lemma.** Let h,a be coprime to d, with 2≤h≤a<d/2. Then
~~~text
B_h ⊆ B_a   if and only if   h divides a.
~~~

**Proof.** Shift each carry time by one: q=t+1. Since h is a unit, the condition t h mod d>d−h is equivalent to
~~~text
0 < q h mod d < h.
~~~
This holds over q=1,…,d−1 (q=1 is never selected). Multiplication by h modulo d is a bijection. Thus B_h⊆B_a is equivalent to the following exact range condition: for every k=1,…,h−1,
~~~text
0 < k c mod d < a,
c = a h^(-1) mod d, taken in {1,…,d−1}.
~~~
In particular 0<c<a from k=1. Every consecutive residue k c mod d lies below a; adding c<a cannot wrap around d, because 2a<d. By induction these residues are the actual integers k c, with (h−1)c<a. Then h c<2a<d. Since h c≡a mod d, it follows that h c=a as ordinary integers. Therefore h divides a.

Conversely if h divides a, c=a/h is an integer, and for every k=1,…,h−1 we have 0<k c<a<d. This implies the stated containment. ∎

A useful strengthening is obtained when h is a **proper** divisor of a: then c=a/h≥2, and the a-mapped residues of the shifted carry set B_h are exactly c,2c,…,(h−1)c. In particular they never contain residue one. This exact missing point will rule out every proper subdivision of a carry set.

The lower-half hypothesis is essential to the proof's no-wrap step; no general containment claim outside that range is made. For coprime h, an equivalent direct description is B_h={floor(k d/h):k=1,…,h−1}, because the strict carry occurs precisely when the step from t h/d to (t+1)h/d crosses a noninteger interior threshold. The proof above avoids any assumption about general Beatty-set partitions.

## 4. Forced complementary form

For d=2 the allowed numerator range has only 1, so the conclusion is immediate. Suppose d≥3.

The interior time t=1 is bad at h exactly when h>d/2. Because the bad sets partition the interior, there is **exactly one** numerator b>d/2. Let a=d−b, so a is a unit and 1≤a<d/2.

For each interior t, the residue r=t a mod d is neither zero nor d−a. The first exclusion follows from coprimality; the second would require t=d−1. Since b=d−a, the residue t b mod d is d−r. Thus
~~~text
t ∈ B_a iff r>d−a,
t ∈ B_b iff d−r>a iff r<d−a.
~~~
Therefore B_a and B_b partition the interior. All other nonempty carry sets must be contained in B_a and themselves partition B_a.

If a=1, B_a is empty, so all the remaining numerators equal one; this is the claimed complementary profile. If a>1, any other numerator h>1 has |B_h|=h−1≤|B_a|=a−1, hence h≤a, so the containment lemma applies. Every such h divides a. Now take the shifted carry point q=a^(-1) mod d, whose a-residue is one, and corresponding t=q−1. Since a>1, q≠1 and this point is in B_a. Every proper divisor h<a fails to cover it by the strengthened containment observation. Therefore some h=a must occur. Its carry set is all of B_a, so disjointness excludes every other h>1 except the designated b. The remaining d entries equal one. This proves the theorem. ∎

Conversely the complementary numerator profile always has this exact strict-carry partition: h=a and b=d−a give the two complementary interior sets, and all ordinary numerator-one sets are empty. This converse is a statement about the necessary profile/coverage criterion, not a general construction of residue atoms.

## 5. Consequence for the sparse cyclic-quotient optimum

The previous functional-cycle obstruction theorem established the exact minimum modulus within the following model: square nonnegative full-rank relation A, each column having at most two nonzeros, primitive residual x=A f on s=d+2 distinct nonzero residue labels, complementary least-denominator profile, and exact cyclic lattice Λ=A Z^s+Zx. Its attained minimum is the two-path forest construction
~~~text
m_min = min_{a unit mod d} d(d+a)(d+1)(d+u)(2d−1)^(d−3), d≥3,
u = −a^(-1) mod d;
m_min=18 at d=2.
~~~
The present theorem removes the complementary-profile **assumption** from that restricted optimality result: for every primitive sharp residual with a least-denominator d optimal vertex in this sparse relation model, the profile is forced, so the same exact optimum applies. In fact if the s columns are independent and the residual relation lattice is exactly the original cyclic kernel, the earlier model applies without modification.

The profile theorem itself allows atom columns with larger support, so it is compatible with the separate star-core construction whose hub touches more than two rows. That larger-support topology is outside the determinant optimum. Also, arbitrary sparse optimal vertices may generate a proper sublattice of the full relation lattice even after adjoining x; the present determinant optimum requires the exact augmented relation-lattice hypothesis, not merely existence of some congruence annihilating its columns. Larger least denominators are not characterized here.

## 6. Independent bounded verification

The standalone verifier uses integer bitsets to represent carry sets, direct modular remainders, independent floor-set construction and direct exhaustive profile checks.

- For d=2,…,512, compare the floor-set representation with the direct strict carry condition for the units below d/2, and verify complementarity against the upper-half unit d−a. All 39,925 complement checks pass.
- For every 2≤h≤a<d/2 with both units in that range, compare carry-set containment to ordinary divisibility. All 2,385,239 ordered containment checks match, including 129,927 contained pairs. For each contained pair directly verify its shifted residue multiplier c=a/h and its full interval of k values.
- For every a>1 in that range, form the union of all proper contained carry sets and independently verify that the shifted residue-one point of B_a is absent. All 39,415 such proper-union checks pass.
- Exhaust every numerator multiset with s=d+2 entries and total excess Σ(h_i−1)≤d−2 for d=2,…,34, using integer partitions to enumerate the multisets, without assuming equality of the total deficit or coprimality. Directly enumerate all good times modulo d, retaining only least-denominator d profiles with exactly good times 0,d−1. Of 217,270 profiles tested, 180 meet the criterion. Every one has total numerator sum 2d, unit numerators and the predicted complementary form.

These are finite independent controls supplementary to the all-parameter proof. In particular the theorem does not rest on the earlier finite noncomplementary-profile search. No live optimizer, archived factors or empirical objective ranking was involved.

## Next falsifiable question

Does the next possible least denominator D=d+1 already permit a smaller sparse sharp-support cyclic modulus, or is the optimum still forced by a near-complementary profile? The carry-count argument then has only one unit of slack: Σh_i≤2D, s=D+1, and D−2 interior times must be covered. It allows a precisely bounded combination of gcd losses, overlap and deficit slack. The required evidence is either a classification of these one-slack carry profiles plus an exact sparse determinant/primitive/dual obstruction, or a concrete profile and smaller modulus with independently checked exact lattice, primitive residual and full LP dual. Next executable action: exhaust and classify strict carry covers at D=d+1, separating deficit sum 2D−1 from 2D and tracking gcd loss/overlap; then test only the nontrivial surviving templates with exact box and dual certificates. This is open in the present note.

## Appendix: standalone exact verifier and output

Python 3 standard library only.

~~~python
import math,json
from collections import Counter

def partitions(n,lo=1):
    if not n:yield ();return
    for k in range(lo,n+1):
        for p in partitions(n-k,k):yield (k,)+p

def mask_direct(d,h):
    return sum(1<<t for t in range(1,d-1) if t*h%d>d-h)

def mask_floor(d,h):
    return sum(1<<(k*d//h) for k in range(1,h))

def main():
    C=Counter();examples=[]
    for d in range(2,513):
        half=[a for a in range(1,(d+1)//2) if math.gcd(a,d)==1]
        masks={a:mask_floor(d,a) for a in half}
        full=sum(1<<t for t in range(1,d-1))
        for a in half:
            assert masks[a]==mask_direct(d,a)
            b=d-a;B=mask_direct(d,b)
            assert not(B&masks[a]) and B|masks[a]==full
            C['complement_checks']+=1
            if a==1:continue
            union=0
            for h in half:
                if not 2<=h<=a:continue
                contained=not(masks[h]&~masks[a])
                assert contained==(a%h==0)
                C['containment_pairs']+=1
                if contained:
                    c=a*pow(h,-1,d)%d
                    assert c==a//h
                    # Direct shifted carry range check, independent of floor formula.
                    assert all(0<(k*c)%d<a for k in range(1,h))
                    C['contained_pairs']+=1
                    if h<a:union|=masks[h]
            # Test inability of every proper available subset to cover:
            # q=a^-1 has a-residue one, t=q-1.
            t=pow(a,-1,d)-1
            assert (masks[a]>>t)&1 and not((union>>t)&1)
            C['proper_union_checks']+=1
        if d==2:
            assert full==0
    P=Counter();summary=[]
    # Exhaust all nonnegative excess sums <=d-2, not assuming sum=2d
    # or coprimality. Test direct good-time condition first.
    for d in range(2,35):
        s=d+2;st=Counter()
        for excess in range(d-1):
            for p in partitions(excess):
                st['profiles']+=1
                h=[k+1 for k in p]+[1]*(s-len(p))
                if any(k>=d for k in h):continue
                good=[t for t in range(d) if all(t*k%d<=d-k for k in h)]
                # Restrict to least denominator d; actual numerator gcd.
                if math.gcd(d,*h)!=1 or good!=[0,d-1]:continue
                st['admissible']+=1
                assert sum(h)==2*d and all(math.gcd(k,d)==1 for k in h)
                assert len(p)<=2
                non=[k for k in h if k>1]
                if len(non)==2:assert sum(non)==d
                elif len(non)==1:assert non[0]==d-1
                else:assert d==2
                z=0
                for k in h:
                    B=mask_direct(d,k);assert not(z&B);z|=B
                assert z.bit_count()==d-2
        expected=1 if d==2 else sum(math.gcd(a,d)==1 for a in range(1,(d+1)//2))
        assert st['admissible']==expected
        P.update(st);summary.append(dict(d=d,**dict(st)))
    print(json.dumps(dict(containment=dict(C),profile_exhaustive=dict(P),profile_by_d=summary),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "containment": {
    "complement_checks": 39925,
    "containment_pairs": 2385239,
    "contained_pairs": 129927,
    "proper_union_checks": 39415
  },
  "profile_exhaustive": {
    "profiles": 217270,
    "admissible": 180
  },
  "profile_by_d": [
    {
      "d": 2,
      "profiles": 1,
      "admissible": 1
    },
    {
      "d": 3,
      "profiles": 2,
      "admissible": 1
    },
    {
      "d": 4,
      "profiles": 4,
      "admissible": 1
    },
    {
      "d": 5,
      "profiles": 7,
      "admissible": 2
    },
    {
      "d": 6,
      "profiles": 12,
      "admissible": 1
    },
    {
      "d": 7,
      "profiles": 19,
      "admissible": 3
    },
    {
      "d": 8,
      "profiles": 30,
      "admissible": 2
    },
    {
      "d": 9,
      "profiles": 45,
      "admissible": 3
    },
    {
      "d": 10,
      "profiles": 67,
      "admissible": 2
    },
    {
      "d": 11,
      "profiles": 97,
      "admissible": 5
    },
    {
      "d": 12,
      "profiles": 139,
      "admissible": 2
    },
    {
      "d": 13,
      "profiles": 195,
      "admissible": 6
    },
    {
      "d": 14,
      "profiles": 272,
      "admissible": 3
    },
    {
      "d": 15,
      "profiles": 373,
      "admissible": 4
    },
    {
      "d": 16,
      "profiles": 508,
      "admissible": 4
    },
    {
      "d": 17,
      "profiles": 684,
      "admissible": 8
    },
    {
      "d": 18,
      "profiles": 915,
      "admissible": 3
    },
    {
      "d": 19,
      "profiles": 1212,
      "admissible": 9
    },
    {
      "d": 20,
      "profiles": 1597,
      "admissible": 4
    },
    {
      "d": 21,
      "profiles": 2087,
      "admissible": 6
    },
    {
      "d": 22,
      "profiles": 2714,
      "admissible": 5
    },
    {
      "d": 23,
      "profiles": 3506,
      "admissible": 11
    },
    {
      "d": 24,
      "profiles": 4508,
      "admissible": 4
    },
    {
      "d": 25,
      "profiles": 5763,
      "admissible": 10
    },
    {
      "d": 26,
      "profiles": 7338,
      "admissible": 6
    },
    {
      "d": 27,
      "profiles": 9296,
      "admissible": 9
    },
    {
      "d": 28,
      "profiles": 11732,
      "admissible": 6
    },
    {
      "d": 29,
      "profiles": 14742,
      "admissible": 14
    },
    {
      "d": 30,
      "profiles": 18460,
      "admissible": 4
    },
    {
      "d": 31,
      "profiles": 23025,
      "admissible": 15
    },
    {
      "d": 32,
      "profiles": 28629,
      "admissible": 8
    },
    {
      "d": 33,
      "profiles": 35471,
      "admissible": 10
    },
    {
      "d": 34,
      "profiles": 43820,
      "admissible": 8
    }
  ]
}
~~~

---

## Source: [one-slack-deficit-profile-classification.md](one-slack-deficit-profile-classification.md)

Source blob: `ce4a02b1b2e59224a120b225fde6114594ac37e4`.

# Exact one-slack carry profiles at denominator one above the sharp minimum

**Group 13 mathematical research grid — theorem-level profile note.** Scope: primitive sharp-support residuals, least denominator D=d+1 where the sharp gap corresponds to d=s−2. This extends the exact minimum-denominator complementary-profile theorem. No new modulus construction, no claim that these necessary profiles all realize a primitive LP residual, and no live data.

## 1. Statement and exact carry slack

Let s=D+1, D≥3, and suppose a primitive residual has s strictly fractional positive optimal atom coefficients
~~~text
f_i = 1−h_i/D,   h_i ∈ {1,…,D−1},
~~~
of least denominator D. Suppose its LP value is at least d=D−1, as required for primitive sharp-support gap s−3. Then the deficit numerators necessarily have one of exactly two unordered forms:
~~~text
LOW:  {a, D−a, 1 repeated D−1 times},
      Σh_i=2D−1,   Σf_i=D−1+1/D.
HIGH: {2, a, D−a, 1 repeated D−2 times},
      Σh_i=2D,     Σf_i=D−1,
~~~
where a is a unit modulo D. Repeated ones or twos are counted with multiplicity. Conversely both forms satisfy the strict carry-cover condition below; no sufficiency for actual residue atoms, LP dual or primitivity of an arbitrary relation matrix is asserted.

**Proof of the initial reduction.** As in the preceding minimum-denominator theorem, primitivity forces every interior t∈{1,…,D−2} to be bad in at least one coordinate:
~~~text
B_h = {t : t h mod D > D−h}.
~~~
Indeed if all fractional parts {t h_i/D}≤f_i, the corresponding nonnegative atom combination equals an integer balanced vector from the complementary residual, and is nonempty proper because the least denominator is D; this contradicts primitivity. The exact cardinality is |B_h|=h−gcd(h,D). Write H=Σ h_i. The LP hypothesis gives H≤2D. Consequently
~~~text
D−2 ≤ |union B_(h_i)| ≤ H−Σ gcd(h_i,D) ≤ H−(D+1) ≤ D−1.
~~~
Therefore H≥2D−1. If H=2D−1, all inequalities are exact: all numerators are units and the nonempty carry sets are a disjoint partition. The earlier complementary-profile theorem's set-partition proof applies verbatim (it depends on this partition, not the number of ordinary ones), giving exactly the LOW form. For H=2D there is one unit of slack: either every numerator is a unit and total overlap multiplicity is exactly one, or exactly one numerator has gcd 2 with D, all others are units, and the nonempty carry sets partition disjointly.

We now classify the HIGH case completely.

## 2. Two elementary carry facts

For a unit h, the strict carry set is the rational floor set {floor(kD/h):1≤k<h}, symmetric under the reflection t↦D−1−t. If D is odd it contains its unique fixed midpoint t0=(D−1)/2 iff h is even.

For units 2≤h≤a<D/2, the preceding exact containment lemma states B_h⊆B_a iff h divides a. In shifted coordinates q=t+1, membership is 0<q h mod D<h. Multiplying a shifted B_h by a modulo D yields residues c,2c,…,(h−1)c for c=a h^(-1) mod D when containment holds; in fact c=a/h. Thus no proper divisor h<a covers the residue-one point of shifted B_a. For odd a, no proper divisor also covers its residue-two point, since a/h is then an odd integer at least three. These are exact integer range facts, not distribution estimates.

## 3. HIGH case with even D

If all numerators were units, all B_h would be reflection symmetric and the reflection has no fixed interior time when D is even. Total overlap multiplicity would therefore be even, contradicting the required value one. Thus exactly one numerator has gcd 2 and all others are units; the nonempty carry sets are disjoint.

Time t=1 forces a unique numerator b>D/2. This b must be a unit: at t=D/2, an even numerator has residue zero, and an odd numerator has residue D/2, so covering this time requires an odd numerator >D/2, necessarily b. Hence a=D−b is a unit below D/2. The sets B_a and B_b partition the interior, by the same complementary-residue proof as before. All remaining carry sets must be contained in B_a and partition it.

The exceptional gcd-two numerator h has a carry set periodic with period D/2, because h is even. If it is nonempty, it contains a pair of times separated by D/2; the shifted a-residues of that pair differ by D/2 modulo D because a is odd. Both cannot lie in the interval (0,a), which has width <D/2. Therefore its carry set is empty, and |B_h|=h−2 forces h=2.

The remaining nonempty unit carry sets partition B_a. The containment lemma and residue-one point force one numerator equal a, with all further values one (if a=1 this set is empty and the same statement is interpreted as an ordinary one). Thus the HIGH profile is the complementary pair plus one extra 2, as claimed.

## 4. HIGH case with odd D

Here gcd 2 is impossible, so all numerators are units and total overlap multiplicity equals one. By reflection symmetry the sole doubly covered time must be the fixed midpoint t0. For D≥5 there is exactly one numerator b>D/2: at least one covers time 1, and if two did then time D−2 would also overlap, distinct from time 1, contradiction. For D=3 the HIGH numerator multiset is directly forced to (2,2,1,1), which has the stated form.

For D≥5 let a=D−b<D/2. Again B_b and B_a partition the interior.

### a even

Then b is odd, so t0 is in B_a and not B_b. Every other carry set is contained in B_a, since an overlap with B_b would be away from the one allowed midpoint. The containment lemma and residue-one point force one h=a. Its carry set already covers B_a. The one remaining overlap permits exactly one additional bad-time occurrence, so the only additional nonempty carry set has cardinality one, hence h=2. All others are ones.

### a odd

Then b is even, so t0 lies in B_b, not B_a. Exactly one other carry set overlaps B_b at t0, coming from an even numerator h. Its only point outside B_a is t0. All other nonempty sets are contained in B_a and disjoint there. If h=2 its carry set consists solely of t0, and the usual containment argument forces a plus ones. We prove h>2 impossible.

Let c=a h^(-1) mod D, positive. In shifted carry coordinates, the h-1 test residues k c mod D for k=1,…,h−1 must all lie in (0,a) except k=h/2, the point corresponding to t0. If h≥4, k=1 is included, so c<a. For k up to h/2−1, the small residues and c<a ensure no wrap (2a<D). The next actual value (h/2)c is still <2a<D, and its residue is exactly (D+a)/2 because twice this residue is a modulo D and a is odd. Thus
~~~text
h c = D+a.
~~~
At k=h/2+1, the residue must return to (0,a). Adding c to (D+a)/2 cannot be in that interval without wrapping, so c>(D−a)/2. Combining,
~~~text
h < 2(D+a)/(D−a) < 6.
~~~
Since h is even and greater than two, h=4. The two allowed a-residues contributed by this near-contained set are then c and a−c: k=1 gives c, k=3 gives 3c mod D=a−c because 4c=D+a.

If a=1, B_a is empty and there cannot be two such included values, so already impossible. Otherwise the residue-one point of shifted B_a must be covered. Every other set contained in B_a comes from a divisor of a; a full B_a from h'=a would overlap these two included points (the only allowed overlap has already occurred at t0), so no other set can be the full B_a. Proper divisors cannot cover residue one. Hence one of c,a−c equals one. Here c>(D−a)/2>D/4≥1, so c=a−1. This implies D=3a−4, and a<D/2 forces a>4. Since a is odd, a≥5. The residue-two point in shifted B_a now cannot be covered: it is neither 1 nor a−1, while proper divisors h' of odd a have multiplier a/h' odd and at least three. Contradiction. Therefore h=2 only. All remaining carry sets partition B_a, so the containment argument forces a and ones.

This completes the HIGH classification for odd and even D. The stated LOW and HIGH forms do satisfy the carry-cover condition because the complementary pair alone covers all interior times; adding 2 produces the permitted one slack occurrence (or gcd-two loss in even D). ∎

## 5. Exact bounded controls

- Enumerate every numerator multiset with D+1 entries and total sum ≤2D for D=3,…,38 using integer partitions of the excess above all ones. Check least denominator and every interior time directly, without assuming the classification. Of 638,526 tested profiles, 224 LOW and 224 HIGH meet the condition. The exact sets equal the two claimed families in every D.
- For all even D up to 512, unit a<D/2 and gcd-two numerator h, independently compare B_h⊆B_a to h=2 on 1,438,103 pairs. All match.
- For odd D up to 512, unit odd a<D/2 and even unit h, identify all cases with B_h outside B_a exactly the midpoint. All 15,513 such near-containments have h=2 or 4, as proved. In h=4 cases the proof's residue-one/two obstruction independently replays: 2,130 miss residue one directly, and 84 cover it but then miss residue two even with all proper contained sets. Thus none can supply the needed full partition without additional overlap.

These exact finite tests supplement the all-parameter proof. They do not claim an LP optimum or a modulus for any candidate profile.

## Next falsifiable question

Can either of these two forced near-minimum-denominator profiles achieve a genuinely smaller valid sparse sharp-support modulus than the proved least-denominator d two-path optimum? The LOW profile retains complementary form but its optimal cover value is noninteger (d+1/D), so positive dual alone no longer automatically makes every balanced atom cost at least one. The HIGH profile retains integer value d but has an extra numerator 2, potentially admitting new sparse row/parent witness behavior and cyclic quotient constraints. Required evidence is an exact relation lattice, distinct nonzero residue labels, full LP dual feasibility and independently verified primitive residual at a lower modulus, or a structural determinant/dual obstruction. Next executable action: enumerate exact sparse cycle/path/forest templates for these two profiles, checking fractional classes and lattice-box primitivity; reject any smaller index lacking the full dual certificate. No modulus improvement is asserted here.

## Appendix: standalone exact verifier

Run Python 3 standard library only. The source and recorded output follow.

~~~python
import itertools,math,json
from collections import Counter

def partitions(n,lo=1):
    if n==0:yield ();return
    for j in range(lo,n+1):
        for p in partitions(n-j,j):yield (j,)+p

def mask(D,h):return sum(1<<t for t in range(1,D-1) if t*h%D>D-h)

def main():
    P=Counter();table=[]
    for D in range(3,39):
        s=D+1;st=Counter()
        good={2*D-1:set(),2*D:set()}
        for H in range(s,2*D+1):
            for p in partitions(H-s):
                h=tuple(sorted([v+1 for v in p]+[1]*(s-len(p))))
                if max(h)>=D:continue
                st['profiles']+=1
                if math.gcd(D,*h)!=1:continue
                if not all(any(t*v%D>D-v for v in h) for t in range(1,D-1)):continue
                assert H in good
                good[H].add(h)
        low={tuple(sorted([a,D-a]+[1]*(D-1))) for a in range(1,D) if math.gcd(a,D)==1}
        high={tuple(sorted([2,a,D-a]+[1]*(D-2))) for a in range(1,D) if math.gcd(a,D)==1}
        assert good[2*D-1]==low and good[2*D]==high
        st['low']=len(low);st['high']=len(high);P.update(st);table.append(dict(D=D,**dict(st)))
    S=Counter()
    for D in range(3,513):
        M={h:mask(D,h) for h in range(1,D) if math.gcd(h,D) in (1,2)}
        if D%2==0:
            for a in range(1,D//2):
                if math.gcd(a,D)!=1:continue
                for h,T in M.items():
                    if math.gcd(h,D)!=2:continue
                    assert (not (T&~M[a]))==(h==2)
                    S['even_gcd2_containment']+=1
        else:
            midpoint=1<<((D-1)//2)
            for a in range(1,(D+1)//2,2):
                if math.gcd(a,D)!=1:continue
                for h in range(2,D,2):
                    if math.gcd(h,D)!=1:continue
                    if M[h]&~M[a]!=midpoint:continue
                    S['odd_near_containment']+=1
                    assert h in (2,4)
                    if h==4:
                        c=a*pow(h,-1,D)%D
                        assert D+a==4*c and c>(D-a)/2
                        other=(M[h]&M[a])
                        t=pow(a,-1,D)-1
                        if (other>>t)&1:
                            assert c==a-1 and a>=5
                            t2=(2*pow(a,-1,D))%D-1
                            assert (M[a]>>t2)&1 and not((other>>t2)&1)
                            assert all(not((M[k]>>t2)&1) for k in range(2,a) if math.gcd(k,D)==1 and not(M[k]&~M[a]))
                            S['h4_missing_two']+=1
                        else:S['h4_missing_one']+=1
    print(json.dumps(dict(profile_exhaustive=dict(P),profile_by_D=table,independent_containment=dict(S)),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "profile_exhaustive": {
    "profiles": 638526,
    "low": 224,
    "high": 224
  },
  "profile_by_D": [
    {
      "D": 3,
      "profiles": 3,
      "low": 1,
      "high": 1
    },
    {
      "D": 4,
      "profiles": 6,
      "low": 1,
      "high": 1
    },
    {
      "D": 5,
      "profiles": 11,
      "low": 2,
      "high": 2
    },
    {
      "D": 6,
      "profiles": 18,
      "low": 1,
      "high": 1
    },
    {
      "D": 7,
      "profiles": 29,
      "low": 3,
      "high": 3
    },
    {
      "D": 8,
      "profiles": 44,
      "low": 2,
      "high": 2
    },
    {
      "D": 9,
      "profiles": 66,
      "low": 3,
      "high": 3
    },
    {
      "D": 10,
      "profiles": 96,
      "low": 2,
      "high": 2
    },
    {
      "D": 11,
      "profiles": 138,
      "low": 5,
      "high": 5
    },
    {
      "D": 12,
      "profiles": 194,
      "low": 2,
      "high": 2
    },
    {
      "D": 13,
      "profiles": 271,
      "low": 6,
      "high": 6
    },
    {
      "D": 14,
      "profiles": 372,
      "low": 3,
      "high": 3
    },
    {
      "D": 15,
      "profiles": 507,
      "low": 4,
      "high": 4
    },
    {
      "D": 16,
      "profiles": 683,
      "low": 4,
      "high": 4
    },
    {
      "D": 17,
      "profiles": 914,
      "low": 8,
      "high": 8
    },
    {
      "D": 18,
      "profiles": 1211,
      "low": 3,
      "high": 3
    },
    {
      "D": 19,
      "profiles": 1596,
      "low": 9,
      "high": 9
    },
    {
      "D": 20,
      "profiles": 2086,
      "low": 4,
      "high": 4
    },
    {
      "D": 21,
      "profiles": 2713,
      "low": 6,
      "high": 6
    },
    {
      "D": 22,
      "profiles": 3505,
      "low": 5,
      "high": 5
    },
    {
      "D": 23,
      "profiles": 4507,
      "low": 11,
      "high": 11
    },
    {
      "D": 24,
      "profiles": 5762,
      "low": 4,
      "high": 4
    },
    {
      "D": 25,
      "profiles": 7337,
      "low": 10,
      "high": 10
    },
    {
      "D": 26,
      "profiles": 9295,
      "low": 6,
      "high": 6
    },
    {
      "D": 27,
      "profiles": 11731,
      "low": 9,
      "high": 9
    },
    {
      "D": 28,
      "profiles": 14741,
      "low": 6,
      "high": 6
    },
    {
      "D": 29,
      "profiles": 18459,
      "low": 14,
      "high": 14
    },
    {
      "D": 30,
      "profiles": 23024,
      "low": 4,
      "high": 4
    },
    {
      "D": 31,
      "profiles": 28628,
      "low": 15,
      "high": 15
    },
    {
      "D": 32,
      "profiles": 35470,
      "low": 8,
      "high": 8
    },
    {
      "D": 33,
      "profiles": 43819,
      "low": 10,
      "high": 10
    },
    {
      "D": 34,
      "profiles": 53962,
      "low": 8,
      "high": 8
    },
    {
      "D": 35,
      "profiles": 66272,
      "low": 12,
      "high": 12
    },
    {
      "D": 36,
      "profiles": 81155,
      "low": 6,
      "high": 6
    },
    {
      "D": 37,
      "profiles": 99132,
      "low": 18,
      "high": 18
    },
    {
      "D": 38,
      "profiles": 120769,
      "low": 9,
      "high": 9
    }
  ],
  "independent_containment": {
    "odd_near_containment": 15513,
    "even_gcd2_containment": 1438103,
    "h4_missing_two": 84,
    "h4_missing_one": 2130
  }
}
~~~

---

## Source: [r8-positive37-one-zero-twentyseven-midpoint-valuations.md](r8-positive37-one-zero-twentyseven-midpoint-valuations.md)

Source blob: `c4bc80d7bddf6607c722af3be470acba7365a517`.

# A finite-field clique census forces at least twenty-seven midpoint-valuation defects in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact finite-field rank-factorization census with independent clique verification; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Sixteen-midpoint structural classification](r8-positive37-one-zero-sixteen-midpoint-valuations.md) · [Seventeen-midpoint necessary condition](r8-positive37-one-zero-seventeen-midpoint-valuations.md).

**Theorem (restricted).** Suppose the 36 signed nonzero defects of the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic belong to a common real number field F. At every place v above seven, with e=v(7) in integer normalization, at least twenty-seven defects must have valuation exactly e/2. If exactly twenty-seven do, the other nine nodes must consist of eight low nodes and one high node, with low block rank six and high block rank one. This advances the previous bound of seventeen by exact finite-field block classification. No sign-balance hypothesis is used. The theorem does not resolve unrestricted positive rank 37.

We also obtain sharp separate finite-field bounds, as stand-alone local matrix results, for the low and high residue Gram block of each rank r<=7. These bounds are not existence claims for full real or local-field designs: the witness matrices are only separate residue blocks satisfying their respective off-diagonal constraints.

## 1. Reduction to two finite-field matrix problems

Use the established one-zero reduction and preceding papers' notation. Let t_i=rho_i/sqrt(7) for 36 nonzero signed defects and let l,m,h count nodes whose t_i valuation is negative, zero or positive. After scaling low rows and columns of the ordinary Gram by 1/sqrt(t_i), its integral residue matrix R has rank at most seven over some characteristic-seven residue field k. The low block S has zero diagonal and all distinct squared entries 6. The high block C has diagonal one and every distinct entry lies in the two values (-1±eta)/2 with eta²=3. The low-high block is zero. Every low-middle squared pairing is 6u_i with u_i nonzero, and every high-middle pairing is in the same two values as high-high pairings.

Because 6 and 3 are nonsquares in F_7, their radicals lie in F_49 contained in k whenever the relevant block is nontrivial. Fix one square root sqrt(6). Then A=S/sqrt(6) is a matrix over F_7 with zero diagonal and off-diagonal entries ±1. Its rank equals the rank of S. The case of a single low node has rank zero, and any two low nodes have nonzero off-diagonal. The high block C is directly a matrix over F_49, with diagonal one and off-diagonals alpha=(-1+eta)/2 or beta=(-1−eta)/2. Its rank over F_49 equals its rank over k; an extension field cannot change matrix rank because rank is characterized by nonzero minors. Likewise the low matrix A can be analyzed over F_7 instead of k. Since the low-high block vanishes, the ranks r_L,r_H of these two blocks obey r_L+r_H<=7.

We classify the maximum sizes of such symmetric low/high matrices for every exact rank r=1,...,7 by finite enumeration of principal bases and their extensions. The calculations are entirely over finite fields F_7 and F_49, not finite approximations to the real design.

## 2. Complete enumeration of finite-field Gram extensions

The following construction applies to both cases. For any symmetric matrix of rank r over a characteristic-not-two field there is a nonsingular principal submatrix of size r. One proof is to take the nondegenerate quotient by the radical of the associated symmetric bilinear form, select r coordinate columns spanning this quotient, and use their principal Gram. Relabel the selected indices first, and denote this nonsingular principal matrix by Q. All additional columns are determined by their pairings s with the basis indices; in a rank-r bilinear representation their coordinate vectors are Q^(-1)s. Their diagonal condition is s^T Q^(-1)s=d, and the pairing between additional vectors s,t is s^T Q^(-1)t. Conversely, given Q, any family of these additional pairing vectors satisfying all the specified diagonal and pairwise constraints produces a rank-r symmetric matrix with the prescribed entries. Thus the maximum additional-node count for a basis Q is exactly a maximum clique size in a finite graph: vertices are allowed pairing vectors satisfying the diagonal condition, edges encode the allowed off-diagonal values.

**Low basis.** The matrix A has d=0 and pairings ±1 in F_7. By simultaneous sign changes on rows and columns at the selected basis nodes we may set the first row's off-diagonal entries of Q to +1 (choose the sign of each other basis node to achieve this). Remaining unordered pairs among the r−1 nodes are freely ±1, giving 2^((r−1)(r−2)/2) bases (and one basis for r=1, singular). Every nonsingular such basis is examined. For any additional node its basis pairings s are an element of {+1,−1}^r, and switching the node's sign sets its first coordinate +1, leaving 2^(r−1) possibilities. The zero diagonal ensures an additional node of a given normalized pairing vector cannot repeat: equal vectors would pair at zero rather than ±1. Sign switching of additional nodes preserves pairwise eligibility. We retain those s with s^T Q^(-1)s=0 and connect two if their pairing is ±1 in F_7. A clique is exactly a valid set of additional nodes after switching.

**High basis.** Here d=1 and the pairings are alpha,beta in F_49. There is no sign-switch reduction; instead the possible unordered basis choices are simple graphs on r vertices, labeling an edge by alpha and absence by beta. Vertex permutation preserves the pairing constraints. We enumerate one representative of each graph isomorphism class via canonical augmentation: starting with the one-vertex graph, for each representative of order r−1 adjoin a vertex with each possible neighbor subset, then deduplicate by canonical adjacency encoding. For canonicalization refine vertex colors starting with degree and iterating (previous color, sorted neighbor-color multiset) until the partition no longer refines; order the final colors canonically by their signatures; take the minimum full adjacency encoding over all permutations within the color cells. Isomorphic graphs give identical invariant color cells and encodings; equal complete encodings between graphs provide an explicit isomorphism. Every graph can be obtained by deleting a vertex and extending the representative of the smaller graph, so the augmentation is exhaustive. The counts through seven vertices are 1,2,4,11,34,156,1044. For each nonsingular basis, consider all 2^r pairing vectors s in {alpha,beta}^r, retaining those of norm s^T Q^(-1)s=1, and connect two if s^T Q^(-1)t belongs to {alpha,beta}. Duplicate vectors cannot be distinct nodes because their pairing would be 1, which is neither alpha nor beta.

Both clique computations use an exact include/exclude recurrence: for current candidate set M choose a vertex i, and take the larger of the optimum without i and one plus the optimum restricted to its neighbors in M. The empty-set value is zero. The stored witness satisfies the pairwise condition. Independently, for every basis we enumerate all subsets of size one more than the claimed maximum and verify that none is a clique, while explicitly checking the witness of the claimed size. The additional-clique maxima are small (at most three), making this independent upper-bound check feasible on every basis. All matrix inversions are exact finite-field Gaussian elimination. In the F_49 program a+b eta is encoded as a+7b with a,b in {0,...,6}; multiplication uses eta²=3.

## 3. Exact results and local witness scope

The exhaustive censuses give the following maxima:

| Rank r | Low maximum l | High maximum h |
|---:|---:|---:|
| 0 | 1 | 0 |
| 1 | impossible | 1 |
| 2 | 2 | 2 |
| 3 | 3 | 3 |
| 4 | 5 | 4 |
| 5 | 6 | 6 |
| 6 | 8 | 8 |
| 7 | 10 | 9 |

Here rank-zero low allows a single node of diagonal zero (two nodes have nonzero off-diagonal); rank-zero high allows no nodes because its diagonal is one. Rank-one low is impossible, since its nonempty nonsingular one-by-one principal basis would have zero diagonal. At rank seven the low program examines 32768 switched bases, of which 28736 are invertible. Their maximum additional clique sizes have counts 210 at zero, 912 at one, 13650 at two, and 13964 at three. At rank seven the high program examines 1044 unlabeled bases, of which 1008 are invertible. Their maximum additional clique sizes have counts 334 at zero, 642 at one, and 32 at two. The recurrence and independent forbidden-subset check agree in every basis case. The programs also print witnesses attaining every feasible maximum, and the smaller-rank census records in full.

These witnesses establish sharpness for the separate finite-field matrix problems. They do not certify a compatible low/high interaction, midpoint nodes, a residue of an actual local-field solution, or any positive real rank formula. The theorem below uses only the upper bounds.

## 4. Consequences for the number of midpoint nodes

Combine the maxima with r_L+r_H<=7. Their largest total l+h is ten; the only ways to attain ten are (l,h)=(10,0) with low rank seven, or (1,9) with high rank seven. All smaller rank combinations give at most nine, as an immediate table enumeration (replayed below). Since l+m+h=36, this first gives m>=26. For equality m=26, the low-full case is impossible by the established sixteen-midpoint full-low arithmetic classification: full low rank seven requires h=0, common nonsingular midpoint residue u with u²=5, and m divisible by seven. Here 26 is not divisible by seven. The (1,9) case is impossible because the high vectors span a full nondegenerate seven-dimensional residue space, and a low vector perpendicular to this space would be zero, contradicting its nonzero low-middle pairing. Thus m>=27.

There is one additional useful consequence of the high census: whenever even a single midpoint exists, h<=8. Indeed any one midpoint vector has norm one and pairs with every high node at one of alpha,beta, so the principal block consisting of all high nodes and that midpoint is a valid high-type finite-field matrix of rank at most seven. Its size is h+1, at most nine by the census. This assertion uses only the pairings with the high nodes and the midpoint's own norm, not the pairings between distinct midpoint nodes.

For equality m=27 there are nine non-midpoint nodes. From the table the only size possibilities before additional geometry are (9,0),(8,1),(1,8),(0,9), with corresponding rank restrictions r_L=7, r_L=6/r_H=1, r_H>=6, and r_H=7 respectively. The (9,0) full-low case fails the divisibility-seven condition, since m=27. The (0,9) case is excluded by adjoining one midpoint to the high block as just shown. The (1,8) case is impossible: high coordinate rank is at least six, and if seven, the low vector is orthogonal to the full high span. If six, its coordinate span in the residue representation is nondegenerate of dimension six (a larger span would be full seven in a nondegenerate rank-seven ambient representation, giving high Gram rank seven). Its perpendicular has dimension at most one and is nondegenerate, so the nonzero isotropic low vector cannot lie there. In both alternatives the nonzero low-middle pairing gives contradiction. Hence equality m=27 requires precisely (l,h)=(8,1), r_L=6, r_H=1. This remaining mixed case is not resolved here.

The proof uses exact residue ranks, exact finite arithmetic, and the established full-low classification only for its stated one-zero branch. It makes no claim about a general rank-37 representation, nonalgebraic defects, the zero-free branch, or realization of the remaining residue case.

## 5. Reproduction: low block census

Run the following standalone Python script. It implements the complete switched-basis enumeration over F_7 and checks the clique recurrence against every forbidden subset and explicit witness. The analogous high-block script follows in Section 6.

```python
from itertools import product,combinations
from collections import Counter
from functools import lru_cache
p=7

def inverse(A):
    n=len(A);M=[list(row)+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        i=next((i for i in range(j,n) if M[i][j]),None)
        if i is None:return None
        M[j],M[i]=M[i],M[j]
        t=pow(M[j][j],-1,p);M[j]=[t*x%p for x in M[j]]
        for i in range(n):
            if i!=j:
                t=M[i][j];M[i]=[(a-t*b)%p for a,b in zip(M[i],M[j])]
    return [row[n:] for row in M]

def dot(s,t):return sum(x*y for x,y in zip(s,t))%p

def maximum_clique(adj):
    @lru_cache(None)
    def rec(mask):
        if not mask:return 0,0
        vs=[i for i in range(len(adj)) if mask>>i&1]
        i=max(vs,key=lambda i:(mask&adj[i]).bit_count())
        a,wa=rec(mask^(1<<i))
        b,wb=rec(mask&adj[i]);b+=1;wb|=1<<i
        return (a,wa) if a>=b else (b,wb)
    return rec((1<<len(adj))-1)

def independent_clique_check(adj, k, mask):
    witness=[i for i in range(len(adj)) if mask>>i&1]
    assert len(witness)==k
    assert all(adj[i]>>j&1 for i,j in combinations(witness,2))
    assert not any(all(adj[i]>>j&1 for i,j in combinations(group,2))
                   for group in combinations(range(len(adj)),k+1))

def census(n):
    pairs=[(i,j) for i in range(1,n) for j in range(i+1,n)]
    signs=[(1,)+s for s in product((1,6),repeat=n-1)]
    counts=Counter();num_invertible=0;best=(-1,None,None)
    for bits in product((1,6),repeat=len(pairs)):
        A=[[0]*n for _ in range(n)]
        for j in range(1,n):A[0][j]=A[j][0]=1
        for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
        B=inverse(A)
        if B is None:continue
        num_invertible+=1
        cand=[];coords=[]
        for s in signs:
            x=tuple(dot(row,s) for row in B)
            if dot(s,x)==0:cand.append(s);coords.append(x)
        adj=[0]*len(cand)
        for i,x in enumerate(coords):
            for j in range(i):
                c=dot(cand[j],x)
                assert c==dot(cand[i],coords[j])
                if c in (1,6):adj[i]|=1<<j;adj[j]|=1<<i
        k,mask=maximum_clique(adj)
        independent_clique_check(adj,k,mask)
        counts[k]+=1
        if k>best[0]:best=(k,A,[cand[i]for i in range(len(cand)) if mask>>i&1])
    print('rank',n,'bases',2**len(pairs),'invertible',num_invertible,'cliques',sorted(counts.items()),'max low block',n+best[0] if best[0]>=0 else 'none',flush=True)
    return counts,best

expected=[None,0,2,3,5,6,8,10]
for n in range(1,8):
    counts,best=census(n)
    assert (n+best[0] if best[0]>=0 else 0)==expected[n]
    if best[0]>=0:
        print('witness',n,best[1],best[2],flush=True)

```

Exact low census output:

```text
rank 1 bases 1 invertible 0 cliques [] max low block none
rank 2 bases 1 invertible 1 cliques [(0, 1)] max low block 2
witness 2 [[0, 1], [1, 0]] []
rank 3 bases 2 invertible 2 cliques [(0, 2)] max low block 3
witness 3 [[0, 1, 1], [1, 0, 1], [1, 1, 0]] []
rank 4 bases 8 invertible 8 cliques [(0, 2), (1, 6)] max low block 5
witness 4 [[0, 1, 1, 1], [1, 0, 1, 1], [1, 1, 0, 6], [1, 1, 6, 0]] [(1, 6, 6, 1)]
rank 5 bases 64 invertible 52 cliques [(0, 2), (1, 50)] max low block 6
witness 5 [[0, 1, 1, 1, 1], [1, 0, 1, 1, 1], [1, 1, 0, 1, 1], [1, 1, 1, 0, 6], [1, 1, 1, 6, 0]] [(1, 6, 6, 6, 6)]
rank 6 bases 1024 invertible 934 cliques [(0, 32), (1, 362), (2, 540)] max low block 8
witness 6 [[0, 1, 1, 1, 1, 1], [1, 0, 1, 1, 1, 1], [1, 1, 0, 1, 1, 6], [1, 1, 1, 0, 6, 1], [1, 1, 1, 6, 0, 6], [1, 1, 6, 1, 6, 0]] [(1, 6, 1, 1, 6, 1), (1, 6, 6, 6, 6, 1)]
rank 7 bases 32768 invertible 28736 cliques [(0, 210), (1, 912), (2, 13650), (3, 13964)] max low block 10
witness 7 [[0, 1, 1, 1, 1, 1, 1], [1, 0, 1, 1, 1, 1, 1], [1, 1, 0, 1, 1, 1, 1], [1, 1, 1, 0, 1, 1, 6], [1, 1, 1, 1, 0, 1, 6], [1, 1, 1, 1, 1, 0, 6], [1, 1, 1, 6, 6, 6, 0]] [(1, 1, 6, 6, 6, 1, 6), (1, 6, 1, 6, 1, 6, 6), (1, 6, 6, 6, 1, 1, 1)]
```

## 6. Reproduction: high block census

```python
from itertools import product,permutations,combinations
from collections import Counter
from functools import lru_cache
# Encode a+b eta at a+7b, eta²=3.
ADD=[[(x%7+y%7)%7 + 7*((x//7+y//7)%7) for y in range(49)] for x in range(49)]
MUL=[[((x%7)*(y%7)+3*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7) for y in range(49)] for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7) for x in range(49)]
INV=[0]+[next(y for y in range(1,49) if MUL[x][y]==1) for x in range(1,49)]
ALPHA=3+7*4;BETA=3+7*3

# Canonical augmentation up to vertex permutation, not up to sign switching.
def canon(a):
    n=len(a);c=[x.bit_count() for x in a]
    while True:
        v=[(c[i],tuple(sorted(c[j] for j in range(n) if a[i]>>j&1))) for i in range(n)]
        idx={x:i for i,x in enumerate(sorted(set(v)))};c0=[idx[x] for x in v]
        if len(set(c0))==len(set(c)):c=c0;break
        c=c0
    groups=[[i for i in range(n) if c[i]==j] for j in sorted(set(c))]
    best=None
    for blocks in product(*(permutations(g) for g in groups)):
        p=sum(blocks,());z=0
        for i in range(n):
            for j in range(i):z=(z<<1)|((a[p[i]]>>p[j])&1)
        if best is None or z<best:best=z
    return (tuple(map(len,groups)),best)

def graphs_next(l):
    d={};k=len(l[0])
    for a in l:
        for s in range(1<<k):
            b=tuple(x|(((s>>i)&1)<<k) for i,x in enumerate(a))+(s,)
            key=canon(b)
            if key not in d:d[key]=b
    return list(d.values())

def inverse(A):
    n=len(A);M=[list(row)+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        i=next((i for i in range(j,n) if M[i][j]),None)
        if i is None:return None
        M[j],M[i]=M[i],M[j]
        t=INV[M[j][j]];M[j]=[MUL[t][x] for x in M[j]]
        for i in range(n):
            if i!=j:
                t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
    return [row[n:] for row in M]

def dot(s,t):
    x=0
    for a,b in zip(s,t):x=ADD[x][MUL[a][b]]
    return x

def maximum_clique(adj):
    @lru_cache(None)
    def rec(mask):
        if not mask:return 0,0
        vs=[i for i in range(len(adj)) if mask>>i&1]
        i=max(vs,key=lambda i:(mask&adj[i]).bit_count())
        a,wa=rec(mask^(1<<i));b,wb=rec(mask&adj[i]);b+=1;wb|=1<<i
        return (a,wa)if a>=b else (b,wb)
    return rec((1<<len(adj))-1)

def independent_clique_check(adj, k, mask):
    witness=[i for i in range(len(adj)) if mask>>i&1]
    assert len(witness)==k
    assert all(adj[i]>>j&1 for i,j in combinations(witness,2))
    assert not any(all(adj[i]>>j&1 for i,j in combinations(group,2))
                   for group in combinations(range(len(adj)),k+1))

expected_n=[0,1,2,4,11,34,156,1044]
expected_max=[0,1,2,3,4,6,8,9]
graphs=[(0,)]
for n in range(1,8):
    assert len(graphs)==expected_n[n]
    signs=list(product((ALPHA,BETA),repeat=n))
    counts=Counter();num_invertible=0;best=(-1,None,None)
    for g in graphs:
        A=[[1 if i==j else ALPHA if g[i]>>j&1 else BETA for j in range(n)] for i in range(n)]
        B=inverse(A)
        if B is None:continue
        num_invertible+=1;coords=[];cand=[]
        for s in signs:
            x=tuple(dot(row,s) for row in B)
            if dot(s,x)==1:cand.append(s);coords.append(x)
        adj=[0]*len(cand)
        for i,x in enumerate(coords):
            for j in range(i):
                c=dot(cand[j],x)
                assert c==dot(cand[i],coords[j])
                if c in (ALPHA,BETA):adj[i]|=1<<j;adj[j]|=1<<i
        k,mask=maximum_clique(adj);independent_clique_check(adj,k,mask);counts[k]+=1
        if k>best[0]:best=(k,g,[cand[i] for i in range(len(cand)) if mask>>i&1])
    assert n+best[0]==expected_max[n]
    print('rank',n,'unlabeled bases',len(graphs),'invertible',num_invertible,'cliques',sorted(counts.items()),'max high block',n+best[0],flush=True)
    print('witness',n,best[1],best[2],flush=True)
    if n<7:graphs=graphs_next(graphs)

```

Exact high census output:

```text
rank 1 unlabeled bases 1 invertible 1 cliques [(0, 1)] max high block 1
witness 1 (0,) []
rank 2 unlabeled bases 2 invertible 2 cliques [(0, 2)] max high block 2
witness 2 (0, 0) []
rank 3 unlabeled bases 4 invertible 4 cliques [(0, 4)] max high block 3
witness 3 (0, 0, 0) []
rank 4 unlabeled bases 11 invertible 11 cliques [(0, 11)] max high block 4
witness 4 (0, 0, 0, 0) []
rank 5 unlabeled bases 34 invertible 34 cliques [(0, 22), (1, 12)] max high block 6
witness 5 (16, 16, 0, 0, 3) [(31, 31, 24, 24, 31)]
rank 6 unlabeled bases 156 invertible 150 cliques [(0, 88), (1, 40), (2, 22)] max high block 8
witness 6 (48, 48, 32, 0, 3, 7) [(31, 31, 31, 24, 24, 31), (31, 31, 24, 24, 31, 24)]
rank 7 unlabeled bases 1044 invertible 1008 cliques [(0, 334), (1, 642), (2, 32)] max high block 9
witness 7 (112, 48, 96, 0, 67, 7, 21) [(31, 31, 31, 24, 24, 31, 24), (24, 31, 31, 24, 31, 24, 31)]
```

## 7. Reproduction: count consequences

```python
L=[1,None,2,3,5,6,8,10]
H=[0,1,2,3,4,6,8,9]
rows=[(l,h,r,s) for r in range(8) for s in range(8-r) if L[r] is not None
      for l in range(L[r]+1) for h in range(H[s]+1)]
assert max(l+h for l,h,r,s in rows)==10
assert sorted(set((l,h) for l,h,r,s in rows if l+h==10))==[(1,9),(10,0)]
assert sorted(set((l,h) for l,h,r,s in rows if l+h==9))==[(0,9),(1,8),(8,1),(9,0)]
assert all(r==7 for l,h,r,s in rows if l>=9)
assert all(s>=6 for l,h,r,s in rows if h>=8)
assert all(r==6 and s==1 for l,h,r,s in rows if (l,h)==(8,1))
assert 26%7!=0 and 27%7!=0
print('Maximum l+h=10; equality possibilities (10,0),(1,9).')
print('For l+h=9, after full-low, high-extension and low-isotropic exclusions, only (8,1) survives.')

```

Exact output:

```text
Maximum l+h=10; equality possibilities (10,0),(1,9).
For l+h=9, after full-low, high-extension and low-isotropic exclusions, only (8,1) survives.
```

---

## Source: [r8-positive37-one-zero-twentyeight-midpoint-valuations.md](r8-positive37-one-zero-twentyeight-midpoint-valuations.md)

Source blob: `fab73d76cc764fc53e63257e48f256c1974274ea`.

# The last twenty-seven-midpoint mixed residue case is impossible in one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact finite-field mixed compatibility census and scalar/low-row pole obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Seventeen-midpoint pole equations](r8-positive37-one-zero-seventeen-midpoint-valuations.md) · [Twenty-seven-midpoint block census](r8-positive37-one-zero-twentyseven-midpoint-valuations.md).

**Theorem (restricted).** Suppose a common real number field F contains all 36 signed nonzero defects of the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic. At every place above seven, with e=v(7) in integer normalization, at least twenty-eight defects have valuation exactly e/2. The previous exact residue-block census proved the lower bound twenty-seven and, at equality, the sole remaining size/rank case of eight low nodes (rank six), one high node (rank one) and twenty-seven midpoint nodes. Here we exclude that mixed case. No sign-balance hypothesis is used. This does not resolve unrestricted positive rank 37.

## 1. Remaining mixed residue case and its finite parametrization

Use the reduction and prior notation. There are 36 unit nodes, signed defects rho_i, weights alpha_i=(35+rho_i²)^(-1), t_i=rho_i/sqrt(7) and b_i=7alpha_i=(5+t_i²)^(-1). Low, middle and high refer to negative, zero and positive valuations of t_i. The exact identities sum b_i=7, sum t_i b_i=0 and ordinary Gram row equations G b=G diag(t)b=0 hold. Scale low rows/columns of G by delta_i=1/sqrt(t_i), leaving the others unchanged, obtaining an integral scaled matrix whose residue R has rank at most seven over k of characteristic seven. Low block S has diagonal zero and distinct pairing squares 6; low and high are perpendicular; low-middle pairing squares are 6u_i, where u_i!=0 is a midpoint t_i residue. High-middle pairings are (-1±eta)/2, eta²=3, while distinct middle pairings obey P(c)=−2u_i u_j, P(c)=2c²+2c−1. A midpoint is singular if u_i²=2 (its weight b_i has negative valuation), and nonsingular otherwise.

By the preceding census, equality m=27 forces eight low nodes of rank six and one high unit node H. Their orthogonal direct sum spans the entire rank-seven residue coordinate space. Denote their low span by L, a nondegenerate dimension-six space. Fix theta²=6 and choose eta=2theta (a root of 3 in characteristic seven). Every low Gram entry is theta times a value in F_7, and the distinct off-diagonal entries are ±theta. Choose six low basis nodes. Their Gram equals theta A for a nonsingular symmetric matrix A over F_7 with zero diagonal and off-diagonal ±1. Switch the low basis vector signs so the first row off-diagonal entries of A are +1; these switches only replace representatives of unoriented low directions, leaving all square-pairing conditions on middle nodes unchanged. There are 2^10=1024 such matrices; the preceding low block census found 934 invertible. For each, the remaining two low nodes are represented by their normalized basis pairing vectors p,q in {±1}^6 with first coordinate +1. In our basis their coordinates are A^(-1)p and A^(-1)q. They must have zero norm relative to A and pair at ±1, exactly a two-clique in the low extension graph already analyzed. The new finite census enumerates every such unordered two-clique for all normalized bases (including repetitions of isomorphic full low blocks). This covers all possible size-eight rank-six low blocks.

For a midpoint residue coordinate vector X, write X=y+cH with y in L and c the high pairing. Since c=(-1+epsilon eta)/2=3+epsilon theta for epsilon=±1, its low component has norm 1−c²=epsilon theta. Write y=sqrt(u)V. Its normalized low projection V must pair with each of the eight low vectors at ±theta, because their squared pairings with X are 6u. Normalize the square root sign so the first basis sign is +1, and let s in {±1}^6 be its normalized basis pairings after removing the theta factor. Then V=A^(-1)s over F_7. Let r=s^T A^(-1)s=V^T A V. The two additional low pairings require s^T A^(-1)p and s^T A^(-1)q each equal ±1. Its low norm condition is

    u theta r = epsilon theta,

so r!=0 and u=epsilon/r in F_7*. For each allowed V and each epsilon=±1, there are precisely two square roots of this nonzero u, in F_49=F_7(theta). Consequently all possible midpoint residue types are the finite list

    (V,epsilon,u,omega),   u=epsilon/r, omega²=u,
    X=omega V+(3+epsilon theta)H.

All entries lie in F_49, even when the given residue field is a larger extension. The enumeration cannot miss a geometry defined only over a larger field: its normalized projection coordinates were forced into F_7, its u into F_7 and its square roots into F_49. Different types are distinct (the high component fixes epsilon and the normalized low pairing pattern fixes V up to the normalization; omega fixes the orientation). The term "type" includes its signed defect residue.

For two types i,j, compute ordinary pairing in F_49 by

    c_ij=theta*omega_i*omega_j*(s_i^T A^(-1)s_j)+(3+epsilon_i theta)(3+epsilon_j theta).

They can coexist at distinct middle nodes only if P(c_ij)=−2u_i u_j. Connect two distinct types by an edge exactly when this equality holds. Repetition of one type is only possible if P(1)=3=−2u_i², i.e. u_i²=2, so only a singular type may repeat. Thus distinct midpoint types in a proposed full configuration form a clique, and repetitions can occur only at singular vertices. This finite graph is a necessary condition, not by itself a local or real realization.

## 2. Exact mixed compatibility census

The standalone verifier below enumerates every normalized basis matrix and every allowed low two-extension. It computes all midpoint types by the norm equation above, their exact F_49 pairings and their compatibility graph. Field arithmetic encodes a+b theta by a+7b, and multiplication uses theta²=6. We obtain:

- 1080 normalized low basis/two-extension records (some isomorphic low blocks may appear more than once, which does not affect exhaustiveness).
- Every record has exactly eight normalized candidate projections with nonzero r, and exactly 32 midpoint types (eight times two high signs times two orientations).
- Each of the 1080 compatibility graphs is triangle-free, every vertex has a neighbor, and no edge joins a singular to a nonsingular type.
- Each graph contains exactly 8 nonsingular edges and 24 singular edges. Thus across the census, the maximal clique counts are 8640 with (0 singular,2 nonsingular) and 25920 with (2 singular,0 nonsingular). Every singular edge joins two types with the same normalized low projection, opposite high signs and opposite u values.

The triangle and edge checks directly prove the clique restriction; an independent Bron–Kerbosch maximal-clique traversal agrees in all 1080 records. Every singular edge's common projection and opposite signs are checked explicitly. Thus no additional graph search assumption is needed. The census also prints a representative singular edge; it is only a feasible pair of residue geometry/defect types, not a completed one-zero residue configuration or a real design.

Because we need 27 midpoint nodes, a nonsingular maximal clique (at most two nodes, since they cannot repeat) cannot suffice. Every possible midpoint list must consist of one or both types on a singular edge. By the census their normalized low projection is common, with opposite high signs and u residues ±u for u²=2. Label the types plus/minus by their high signs, and let their counts be n_+,n_- with n_++n_-=27 (one may be zero). Write y_+,y_- for their low components. The common normalized projection and opposite u imply

    y_-=a y_+,   a²=−1,

where a is one of the two roots of −1 in F_49 (non-prime-field, with Frobenius a↦−a). The two projected coordinates are nonzero, because their low pairing squares are nonzero. We now show these residue counts violate necessary weighted local identities, independent of how pole orders are arranged.

## 3. Pole aggregates and the exact low-row contradiction

Choose t_0²=−5 with residue u (the plus high-sign type's residue). For every singular node of sign epsilon, the exact identity

    t_i b_i=epsilon t_0 b_i + 1/(t_i+epsilon t_0)

has integral correction (unit denominator). Low nodes have b_i and t_i b_i of positive valuation since their t_i have negative valuation; the high node has b residue 1/5 and t residue zero. From the exact scalar mass and defect identities, the two singular sign scalar aggregates are integral separately: the sum is integral by mass, and the difference times the unit t_0 is integral by the defect equation. Denote their residues B_+,B_-. With 27 midpoint nodes all covered by one or both of these two signs, these are precisely the type aggregates (if one type is absent its aggregate is zero).

Fix any low row j. As in the preceding seventeen-midpoint proof, scale its row equation by delta_j, so all low-column contributions to the residue vanish: the scaled Gram is integral, and the coefficients b_i/delta_i and t_i b_i/delta_i on low nodes have positive valuation. The high column also vanishes because the low-high residue pairing is zero and its coefficient b is integral. Only the middle poles enter the reduced equations. For each type with residue sign v=±u, let R_i=9delta_j G_ji+delta_j and choose R_0²=10/t_j−18epsilon t_0 with the common pairing residue of that type on this low row. Both radicals are units and agree in residue. The exact identity

    b_i(R_i−R_0)/9=−2/[(t_i+epsilon t_0)(R_i+R_0)]

has residue c, where c is the common scaled pairing of this type: R_0 residue is 9c, c²=6v and v²=2, so its residue is −1/(4v c)=c. Therefore the reduced mass contribution of a type of count n and aggregate B is (B+n)c; its reduced defect-weighted contribution is v(B+3n)c, by the exact pole identity (1/(2v²)=1/4=2 in F_7). This cancellation is exact through the local valuation identities; no pole-order bound is assumed.

The low span is nondegenerate of dimension six and y_+!=0, or use the corresponding formal y_+ if that type is absent. As y_-=a y_+, the reduced low-row equations then give

    B_++n_+ + a(B_-+n_-)=0,
    B_++3n_+−a(B_-+3n_-)=0.

Solving these linear equations yields

    B_+=−2n_+ +a n_-,
    B_-=a^(-1)n_+−2n_-,
    B_++B_-=−2(n_++n_-)+a(n_-−n_+).

The formulas apply equally when one count is zero (its aggregate is then zero; use the formal other type from the singular edge). The scalar mass equation in residue says 1/5+B_++B_-=0, since the sole high node contributes 1/5 and low b residues vanish. Its component in F_7 is necessarily

    1/5−2*27 = 3−54 = 5 !=0 in F_7,

whereas the remaining term is a times an element of F_7, and a²=−1 is nonsquare in F_7. Hence these two components cannot cancel. This is a contradiction for every possible count distribution between the two types. The last twenty-seven-midpoint case is excluded, proving the stated minimum of twenty-eight.

## 4. Exact reproduction and scope

Run the following standalone verifier with Python 3. It performs the entire switched-basis low census for the two low extension nodes and the mixed midpoint compatibility census, then checks the graph results both by direct independent forbidden-triangle/edge-status tests and by maximal clique traversal. No root sampling outside the finite parametrization is needed; the norm and pairings prove every allowable extension-field configuration lies in the enumerated F_49 list. The final scalar residue contradiction is exact and independent of pole orders or signs of singular aggregate residues. The proof is conditional on the one-zero reduction; larger midpoint counts, nonalgebraic defects, the zero-free branch and unrestricted positive rank 37 remain outside its scope.

```python
from itertools import product,combinations
from collections import Counter,defaultdict
from functools import lru_cache
n=6;p=7
pairs=[(i,j) for i in range(1,n) for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
# a+b theta, theta²=6
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
def fv(x):return (x%7,x//7)
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def inverse(A):
 M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]
def P(c):return ADD[ADD[MUL[2][MUL[c][c]]][MUL[2][c]]][6]
def pair_ok(A,B):
 # (s,x,u,c,sqrtu)
 a,x,u,c,t=A;b,y,v,d,w=B
 inner=ADD[MUL[MUL[7][MUL[t][w]]][dot(a,y)]][MUL[c][d]]
 return P(inner)==(-2*u*v)%7

def cliques(adj):
 # all maximal cliques Bron Kerbosch
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0
  mask=P&~adj[u]
  while mask:
   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi
   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi
 rec(0,(1<<len(adj))-1,0)
 return out
stats=Counter();summary=Counter();forms=Counter();max_types=0;examples={}
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 cand=[];coords=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  else:mid.append((s,x,r))
 for i,j in combinations(range(len(cand)),2):
  if dot(cand[i],coords[j])not in(1,6):continue
  stats['low bases/extensions']+=1
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[i])in(1,6)and dot(s,coords[j])in(1,6)]
  forms[len(M)]+=1
  types=[]
  for s,x,r in M:
   for eps in(1,6):
    u=eps*pow(r,-1,7)%7;c=3+7*eps;root=ROOT[u]
    for t in(root,NEG[root]):types.append((s,x,u,c,t))
  adj=[0]*len(types)
  for ii,jj in combinations(range(len(types)),2):
   if pair_ok(types[ii],types[jj]):adj[ii]|=1<<jj;adj[jj]|=1<<ii
  singular=[t[2]*t[2]%7==2 for t in types]
  # Independent direct check: no triangles; each pair edge has homogeneous
  # singular status. This proves every clique of size >=2 is exactly an edge.
  assert len(M)==8 and len(types)==32
  edges=Counter()
  for ii,jj in combinations(range(len(types)),2):
   if adj[ii]>>jj&1:
    assert not (adj[ii]&adj[jj])  # otherwise a triangle
    assert singular[ii]==singular[jj]
    edges[singular[ii]]+=1
    if singular[ii]:
     stats['singular pair same projection']+=int(types[ii][0]==types[jj][0])
     if types[ii][0]==types[jj][0]:
      assert types[ii][3]!=types[jj][3] and (types[ii][2]+types[jj][2])%7==0
      # Distinct high signs, opposite u, hence low projection ratio squares to -1.
      assert MUL[types[ii][4]][types[ii][4]]==types[ii][2]
      assert MUL[types[jj][4]][types[jj][4]]==types[jj][2]
  assert all(mask for mask in adj)
  assert edges=={False:8,True:24}
  for mask in cliques(adj):
   a=sum(singular[i] for i in range(len(types)) if mask>>i&1);b=mask.bit_count()-a
   summary[a,b]+=1
   assert (a,b) in {(0,2),(2,0)}
  max_types=max(max_types,len(types))
assert stats['low bases/extensions']==1080 and forms=={8:1080} and max_types==32
assert summary=={(0,2):8640,(2,0):25920}
print(stats,'projection counts',forms,'max types',max_types)
print('Maximal clique (singular,nonsingular) distribution:',sorted(summary.items()))
print('Every compatibility graph is triangle-free with no mixed singular/nonsingular edge.')

# Final prime-field scalar contradiction from the exact pole equations.
assert (pow(5,-1,7)-2*27)%7==5

```

Exact output:

```text
Counter({'singular pair same projection': 25920, 'low bases/extensions': 1080}) projection counts Counter({8: 1080}) max types 32
Maximal clique (singular,nonsingular) distribution: [((0, 2), 8640), ((2, 0), 25920)]
Every compatibility graph is triangle-free with no mixed singular/nonsingular edge.
```

---

## Source: [r8-positive37-one-zero-twentyeight-midpoint-seven-low-exclusion.md](r8-positive37-one-zero-twentyeight-midpoint-seven-low-exclusion.md)

Source blob: `fe3bbb18e5ca882c614ee695a4ac3a2d2369c034`.

# Seven-low, one-high residue branch excluded at twenty-eight midpoint defects in one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact mixed finite-field compatibility census and class-wise pole obstruction; not externally peer reviewed.

[Collection index](README.md) · [Twenty-seven-midpoint block census](r8-positive37-one-zero-twentyseven-midpoint-valuations.md) · [Twenty-eight-midpoint necessary condition](r8-positive37-one-zero-twentyeight-midpoint-valuations.md).

**Theorem (restricted).** In the algebraic one-zero spherical reduction of a hypothetical positive 37-term representation of the eight-dimensional radial quartic, at a place above seven with exactly twenty-eight midpoint-valuation defects, the low/high count pattern (l,h)=(7,1) is impossible. No sign balance is assumed. Other twenty-eight-midpoint size cases remain outside this result. This is a partial local exclusion, not a bound of twenty-nine midpoints or an unrestricted rank-37 exclusion.

## 1. Complete finite parametrization of the remaining branch

Use the prior twenty-eight-midpoint paper's notation: t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1), low scaling delta=1/sqrt(t_i), residue t_i=u_i for midpoint nodes. The singular criterion is u_i²=2. The exact block census implies a seven-node low block has rank at least six; the sole high unit is perpendicular to the low span, so low rank is exactly six and the full residue coordinate span is seven. The low span is nondegenerate. As before choose a nonsingular six-node low basis Gram theta A with theta²=6 and A over F_7 with diagonal zero and off-diagonal ±1. Choose eta=2theta, a root of 3. Switch basis-vector signs so A's first-row off-diagonals are +1 (all 1024 bases are examined, keeping the invertible ones). The seventh low node is given by a normalized sign-pairing vector p in {±1}^6, first coordinate +1, satisfying p^T A^(-1)p=0.

A midpoint X=y+cH, H the high unit, has c=3+epsilon theta with epsilon=±1. Its normalized low projection V=y/sqrt(u), with square-root orientation chosen to normalize its first low pairing, has V=A^(-1)s for s in {±1}^6 first coordinate +1. It must also satisfy s^T A^(-1)p in {±1}. Put r=s^T A^(-1)s. Then norm one gives u=epsilon/r, so r!=0. Allow both roots omega²=u and write

    X=omega V+(3+epsilon theta)H.

Thus the parameters of every possible residue type belong to F_49, independent of any larger residue extension. The type includes its residue u. Pair two types by

    c_ij=theta*omega_i*omega_j*s_i^T A^(-1)s_j+(3+epsilon_i theta)(3+epsilon_j theta),

and connect them in a finite graph if P(c_ij)=−2u_i u_j for P(c)=2c²+2c−1. Repetition of a type requires u_i²=2. The low/midpoint parametrization is exactly the one used in the preceding eight-low/one-high census, but here there is only one additional low basis sign vector instead of two.

## 2. Exact mixed compatibility census

The independent finite verifier below enumerates all switched bases and allowable seventh low node, and then all midpoint projections, orientations and high signs. The results are:

- 3492 switched low basis/one-extension records; their candidate projection counts are 5 in 42 records, 11 in 2160, and 12 in 1290. There are at most 48 oriented high-sign midpoint types in a graph.
- There is no mixed singular/nonsingular edge and no nonsingular triangle. The maximal clique counts across all records are 45480 of size one nonsingular, 77760 of size two nonsingular, 17280 of size two singular and 34560 of size four singular. No other maximal clique occurs.
- Every maximal singular clique consists of one or two complete pairs of common normalized low projection, with opposite high signs and opposite residue u in each pair. Direct independent subset checks show no singular triangle on three different projection classes; within each common projection every singular edge joins opposite high signs and opposite residues. Thus any singular clique has at most two independent projective low directions, with at most two opposite-sign types per direction.

All arithmetic is exact F_7 for normalized low projections and F_49=F_7(theta), theta²=6, for midpoint types and pairings. The direct subset checks and maximal-clique traversal agree. The census is exhaustive for arbitrary residue-field extensions because every allowed type has coordinates and residue fixed by the stated finite parametrization. These results describe necessary compatibility graphs, not local-field or real realizations.

Because 28 midpoint nodes must be supplied, no nonsingular clique suffices (such nodes cannot repeat), and mixed cliques are prohibited. Therefore all actual midpoint types must be singular, occupying one or two projection pairs as above. They may repeat with arbitrary counts. The next pole calculation excludes every such combination of counts.

## 3. Independent class-wise low pole equations

The possible projection directions in any clique number at most two and, if two, are linearly independent because they are distinct projective normalized low directions. For each class choose the plus-high-sign low projection y_+, and write its opposite-sign low projection y_-=a y_+ with a²=−1, as their defect residues are opposite and their normalized low projections are the same. The two residue signs in the class are u_0 and −u_0, u_0²=2.

For each residue sign as a whole, the scalar pole aggregate is integral by exact scalar mass and defect separation via t_i b_i=t_0 b_i+1/(t_i+t_0) at a root t_0²=−5 of that residue. The separate scaled low-row weighted pairing aggregates of each singular sign are integral too: their sum is integral by the mass row, their difference times a unit root t_0 by the defect row and integral correction terms. Contributions from low nodes vanish in residue, and the high coefficient is integral. Within either residue sign there are at most two independent low projection geometries from the two projective classes. If two occur, some row of the full low span distinguishes their pairings, which share the two possible opposite low-pairing signs. The exact low-row pole correction proved in the seventeen- and twenty-eight-midpoint papers is integral, and the scalar sign aggregate and sign-weighted row sum are integral. Their two coefficients have distinct residues, so splitting those two scalar aggregates is an integral solve with unit denominator. Thus every class/high-sign scalar pole aggregate is integral. If a sign has just one geometry this is already its total sign aggregate.

For a class, write n_+,n_- for the counts and B_+,B_- for residues of the corresponding integral pole aggregates, allowing a count and aggregate to be zero. The exact low-row pole cancellation for a repeated singular geometry gives contributions (B+n)c to the mass row and u(B+3n)c to the defect row, with c its low pairing residue: from R_i=9delta_j G_ji+delta_j and matching R_0²=10/t_j−18t_0 one has b_i(R_i−R_0)/9=−2/[(t_i+t_0)(R_i+R_0)] reducing to c, since c²=6u and u²=2. The defect correction follows from the displayed identity for t_i b_i. Low-column contributions vanish in residue, and the high column has zero low-high pairing. Independence of the projective low directions therefore separates the equations classwise:

    B_++n_+ + a(B_-+n_-)=0,
    B_++3n_+ − a(B_-+3n_-)=0.

The resulting class scalar residue is

    B_++B_-=−2(n_++n_-)+a(n_-−n_+),

since a^(-1)=−a. This equation remains valid with either sign absent. Every a is a root of −1 in F_49, anti-fixed by Frobenius on F_49 over F_7. Thus in the scalar mass equation, their combined a terms belong to the anti-fixed line, while the prime-field part of the total middle residue is −2m. The lone high coefficient contributes 1/5 and the low coefficients have positive valuation. Therefore the scalar mass residue demands prime-field component 1/5−2*28=3 equal to zero, contradiction. The (7,1) size case is excluded.

## 4. Scope and exact reproduction

The proof excludes only this mixed branch with twenty-eight midpoint nodes. The previously established global local midpoint minimum remains twenty-eight pending the other branches. The following exact verifier checks all finite records and includes an independent direct subset check: no nonsingular triangle, no mixed edge, no singular triangle with three distinct projection classes, and every same-projection singular edge has opposite high signs/residues. Those direct facts already suffice for the two-projective-class bound; the maximal-clique traversal additionally confirms the complete-pair structure. All field arithmetic is exact; no numerical real-coordinate search is involved.

```python
from itertools import product,combinations
from collections import Counter,defaultdict
from functools import lru_cache
n=6;p=7
pairs=[(i,j) for i in range(1,n) for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
# a+b theta, theta²=6
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
def fv(x):return (x%7,x//7)
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def inverse(A):
 M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]
def P(c):return ADD[ADD[MUL[2][MUL[c][c]]][MUL[2][c]]][6]
def pair_ok(A,B):
 # (s,x,u,c,sqrtu)
 a,x,u,c,t=A;b,y,v,d,w=B
 inner=ADD[MUL[MUL[7][MUL[t][w]]][dot(a,y)]][MUL[c][d]]
 return P(inner)==(-2*u*v)%7

def cliques(adj):
 # all maximal cliques Bron Kerbosch
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0
  mask=P&~adj[u]
  while mask:
   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi
   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi
 rec(0,(1<<len(adj))-1,0)
 return out
stats=Counter();summary=Counter();forms=Counter();max_types=0;examples={}
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 cand=[];coords=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  else:mid.append((s,x,r))
 for i in range(len(cand)):
  j=i
  stats['low bases/extensions']+=1
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[i])in(1,6)]
  forms[len(M)]+=1
  types=[]
  for s,x,r in M:
   for eps in(1,6):
    u=eps*pow(r,-1,7)%7;c=3+7*eps;root=ROOT[u]
    for t in(root,NEG[root]):types.append((s,x,u,c,t))
  adj=[0]*len(types)
  for ii,jj in combinations(range(len(types)),2):
   if pair_ok(types[ii],types[jj]):adj[ii]|=1<<jj;adj[jj]|=1<<ii
  singular=[t[2]*t[2]%7==2 for t in types]
  for ii,jj in combinations(range(len(types)),2):
   if adj[ii]>>jj&1:assert singular[ii]==singular[jj]
  # Independent finite checks needed for the obstruction, not relying on
  # maximal-clique listing: no mixed edges (above), no nonsingular triangle,
  # and no singular triangle using three different projection classes.
  ns=[i for i in range(len(types)) if not singular[i]]
  ss=[i for i in range(len(types)) if singular[i]]
  def triangle(group):return all(adj[a]>>b&1 for a,b in combinations(group,2))
  assert not any(triangle(g) for g in combinations(ns,3))
  assert not any(triangle(g) for g in combinations(ss,3)
                 if len({types[z][0] for z in g})==3)
  for a,b in combinations(ss,2):
   if (adj[a]>>b&1) and types[a][0]==types[b][0]:
    assert types[a][3]!=types[b][3] and (types[a][2]+types[b][2])%7==0
  for mask in cliques(adj):
   a=sum(singular[z] for z in range(len(types)) if mask>>z&1);b=mask.bit_count()-a
   summary[a,b]+=1
   assert (a,b) in {(0,1),(0,2),(2,0),(4,0)}
   if a:
    part=defaultdict(list)
    for z in range(len(types)):
     if mask>>z&1:part[types[z][0]].append(types[z])
    assert len(part) in (1,2)
    for ts in part.values():
     assert len(ts)==2 and ts[0][3]!=ts[1][3] and (ts[0][2]+ts[1][2])%7==0
    stats['singular cliques complete pairs']+=1
  max_types=max(max_types,len(types))
assert stats['low bases/extensions']==3492 and stats['singular cliques complete pairs']==51840
assert summary=={(0,1):45480,(0,2):77760,(2,0):17280,(4,0):34560}
print(stats,'projection counts',forms,'max types',max_types)
print('Maximal clique (singular,nonsingular) distribution:',sorted(summary.items()))
assert (pow(5,-1,7)-2*28)%7==3
print('All singular cliques consist of one or two complete opposite-sign projection pairs.')

```

Exact output:

```text
Counter({'singular cliques complete pairs': 51840, 'low bases/extensions': 3492}) projection counts Counter({11: 2160, 12: 1290, 5: 42}) max types 48
Maximal clique (singular,nonsingular) distribution: [((0, 1), 45480), ((0, 2), 77760), ((2, 0), 17280), ((4, 0), 34560)]
All singular cliques consist of one or two complete opposite-sign projection pairs.
```

---

## Source: [r8-positive37-one-zero-twentyeight-midpoint-high8-full-low-exclusions.md](r8-positive37-one-zero-twentyeight-midpoint-high8-full-low-exclusions.md)

Source blob: `aab02cf0b66a1a2e725534166d22a7fb131f76ac`.

# Two further residue branches excluded at twenty-eight midpoint defects in one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact finite-field high-extension census and integer graph obstruction; not externally peer reviewed.

[Collection index](README.md) · [Sixteen-midpoint full-low classification](r8-positive37-one-zero-sixteen-midpoint-valuations.md) · [Twenty-seven-midpoint block census](r8-positive37-one-zero-twentyseven-midpoint-valuations.md) · [Twenty-eight-midpoint necessary condition](r8-positive37-one-zero-twentyeight-midpoint-valuations.md) · [Seven-low, one-high exclusion](r8-positive37-one-zero-twentyeight-midpoint-seven-low-exclusion.md).

**Theorem (restricted).** At a place above seven of a common real number field for the signed defects in the one-zero positive R8 spherical reduction, suppose there are exactly twenty-eight midpoint-valuation defects. Then zero low/eight high nodes is impossible, whether the high block rank is six or seven; eight low/zero high nodes with full rank-seven low block is also impossible. This is a partial local exclusion; other twenty-eight-midpoint low/high cases and unrestricted positive rank 37 remain open.

## 1. Eight high nodes: exact projection-extension obstruction

Use the previously established residue Gram reduction. High nodes have norm one and pairwise values alpha=(-1+eta)/2 and beta=(-1−eta)/2, eta²=3. Their block entries belong to F_49. Every midpoint coordinate also has norm one and pairs with every high node at alpha or beta. The complete high-block census established that at rank five the maximum size is six, so a size-eight high block has rank six or seven (the full residue Gram rank is at most seven). Here there are no low nodes.

Choose an invertible principal basis Q of the high block, of size r=6 or 7. All high-block geometry is determined by its coordinate pairings with Q. As in the earlier verified census, enumerate the possible high basis graphs up to vertex permutation, with edges labeled alpha and nonedges beta. The exact canonical augmentation generates the unlabeled graphs (counts 156 at six vertices and 1044 at seven). For every nonsingular basis, enumerate all pairing vectors s in {alpha,beta}^r, compute x=Q^(-1)s, and record s^T x. A high extension must have norm s^T x=1. To obtain a size-eight high block choose two mutually compatible high extensions when r=6, or one when r=7. Their compatibility means s^T y in {alpha,beta}. By the rank-factorization proof of the preceding paper every possible high rank-six/seven residue block is included up to basis choice and permutation.

If r=6, the high coordinate span in any nondegenerate ambient rank-at-most-seven bilinear representation is nondegenerate dimension six (a larger coordinate span would be full seven, forcing rank seven). A midpoint may have a normal component outside that span. Nevertheless its projection onto the high span must have basis pairing vector among the same 2^6 possible vectors. It need not have norm one. Thus for every completed rank-six high-eight basis configuration, the possible midpoint projections are **all** sign pairing vectors, tested for pairing alpha or beta to both additional high nodes, without imposing the unit-norm test. The normal component cannot affect these pairings.

If r=7, the high span is full and no normal component remains. The midpoint coordinates are determined by their basis pairings, must have norm one, and must pair alpha or beta with the final high extension node.

The standalone verifier below checks every configuration with exact arithmetic over F_49 and gives the following counts (records may describe isomorphic full blocks repeatedly, harmless to exhaustiveness):

| High rank | Completed size-eight basis records | Possible midpoint projections/coordinates | Record count |
|---|---:|---:|---:|
|6|28|0 (without any norm constraint)|28|
|7|2400|0|2324|
|7|2400|1|76|

Thus rank six is impossible regardless of the unknown normal component. For rank seven, if any midpoints exist, all 28 must have exactly the same coordinate residue vector. Their distinct ordinary pairings then equal one, and the midpoint residue equation P(c_ij)=−2u_i u_j, P(c)=2c²+2c−1, forces u_i u_j=2 on every pair. With three or more nodes this forces all u_i equal to some root u²=2; all 28 singular nodes have one residue geometry and one residue sign.

The scalar aggregate of the singular midpoint b weights is integral by exact scalar mass separation (no low nodes, high b_i integral, total sum b_i=7), with residue −h/5 in F_7. On any high row all midpoint pairings have the same residue (-1±eta)/2. The exact high-row pole identity from the preceding papers gives their weighted sum with this common pairing up to positive-valuation terms: for high t_j and singular t_i of residue u, with t_0²=−5 of residue u and matching radical R_0,

    b_i(R_i−R_0)=−18 t_j/[(t_i+t_0)(R_i+R_0)],

of positive valuation because both denominators are units and j is high. The residue of the high mass row consequently has constant-part mismatch 3/10!=0 in F_7, with all other terms multiples of eta over F_7. Explicitly the high diagonal is one, off-diagonal entries have constant part −1/2, and the total singular aggregate is −h/5, so constant term is (1/5)(1−(h−1)/2)+(h/5)/2=3/10. This cannot vanish because eta is not in F_7. Both high rank cases are therefore impossible.

## 2. Full-rank low block with 28 midpoints: exact covariance

Now suppose eight low nodes, zero high, and low rank seven. The full-low arithmetic classification of the sixteen-midpoint paper is dimensionally applicable: every midpoint residue equals one common u with u²=5 in k, all are nonsingular, and all distinct ordinary middle pairings belong to {2,4} in F_7. We do not assume a solution from that classification; these were necessary conditions.

The full scaled K/7 feature argument established in the same paper at fourteen midpoints applies identically at twenty-eight. For completeness take a nondegenerate rank-seven representation of the scaled residue Gram, with coordinate vectors X_i, low/middle scaling residues lambda_i=(0,1), and defect scaling residues xi_i=(1,u) respectively. The 36-dimensional features

    (X_i⊗X_i, lambda_i X_i, xi_i)

have block-diagonal polynomial pairing with quadratic block the induced tensor form minus one-half trace-product, linear coefficient one and scalar coefficient one, giving a diagonal Gram with low diagonal 1 and middle diagonal 5+u²=3. These statements follow by multiplying the exact K(c) distinct-pair equation by both squared scaling factors and dividing by seven before reduction. All diagonal entries are nonzero; hence the square feature matrix Z is invertible, and its covariance with inverse diagonal coefficients equals the inverse feature pairing (Z D^(-1) Z^T=M^(-1)). The linear block and linear-scalar cross block yield

    sum_middle X_i⊗X_i=3 B^(-1),    sum_middle X_i=0,

where B is the residue coordinate metric, since all middle weights in the feature covariance are 1/3 and all their xi equal u!=0. Consequently the 28-node middle ordinary Gram C satisfies C²=3C, C E=0, with E its all-ones vector.

Let A be the simple graph adjacency of middle pairing 2 (absence corresponds to 4). Over F_7 we have C=4I+5A+4J. The row equation C E=0 puts the integer vertex degrees in {2,9,16,23}. In particular A J=J A=2J in F_7 and J²=28J=0. Expanding C²=3C gives

    A²=6I−A+3J    (in F_7).

Thus for an adjacent pair, their integer number of common neighbors is congruent to 2 modulo seven; for a nonadjacent pair it is congruent to 3 modulo seven. We now use the actual integer graph to contradict these congruences.

A degree-two vertex is impossible since its common-neighbor count with an adjacent vertex is at most one. A degree-23 vertex cannot have any neighbor of an allowed degree: for adjacent degrees d,e the two sets of other neighbors have sizes d−1,e−1 among the other 26 vertices, so the common-neighbor range is from max(0,d+e−28) to min(d−1,e−1). With degree 23 paired with 9, 16, or 23 the ranges are [4,8], [11,15], and [18,22] respectively. None contains an integer congruent to 2 modulo seven. Thus no degree-23 vertex exists.

All degrees are now 9 or 16. On adjacent pairs, the common-neighbor count is exactly 2 if a degree-nine vertex occurs (upper bound eight), and exactly 9 on two degree-16 adjacent vertices (bounds four through fifteen). On nonadjacent pairs the count is 3 if a degree-nine vertex occurs (upper bound nine), and 10 for two degree-16 vertices (bounds six through sixteen, using both neighbor sets in the other 26 vertices). These values are forced by the congruences.

For a degree-nine vertex i, the sum of its common-neighbor counts over all other vertices is 9*2+18*3=72. It also equals sum_{j adjacent i}(degree(j)−1)=9*8+7 times the number of degree-16 neighbors. Hence a degree-nine vertex has no degree-16 neighbor. If a degree-16 vertex exists, denote the number of such vertices N. Its 16 neighbors all have degree 16. Its common-neighbor sum is

    16*9+(N−17)*10+(28−N)*3=58+7N,

but also equals 16*15=240, so N=26. The two remaining degree-nine vertices cannot each have nine neighbors within their own size-two class. This is a contradiction, including the hypothetical all-degree-16 case (which would require N=28 not 26).

Therefore every vertex must have degree nine. The graph would then be strongly regular with parameters (28,9,2,3). In integer arithmetic its adjacency satisfies A²=6I−A+3J and A E=9E. Over the real numbers the restriction to E^perp has eigenvalues exactly among 2 and −3 (roots of X²+X−6). If their multiplicities are f,g, they are nonnegative integers with f+g=27 and trace zero equation 9+2f−3g=0. These force f=72/5, not an integer. No such integer graph exists. This contradicts the residue pairing pattern and excludes the full-low rank-seven branch at m=28.

## 3. Scope and independent exact checks

The high-extension argument is a finite exhaustive F_49 computation. The full-low argument passes from exact residue constraints to integer graph counts, not to a real tensor approximation. The next script reproduces the two high-extension censuses with exact canonical graph augmentation and finite-field inversion; the subsequent short arithmetic check reproduces the graph constants and impossible multiplicity. Other size/rank configurations at twenty-eight midpoint nodes are not excluded by this paper. In particular these two additional exclusions, together with the seven-low/one-high exclusion, do not yet extend the global midpoint minimum beyond twenty-eight.

```python
from itertools import product,permutations,combinations
from collections import Counter
from functools import lru_cache
# Encode a+b eta at a+7b, eta²=3.
ADD=[[(x%7+y%7)%7 + 7*((x//7+y//7)%7) for y in range(49)] for x in range(49)]
MUL=[[((x%7)*(y%7)+3*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7) for y in range(49)] for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7) for x in range(49)]
INV=[0]+[next(y for y in range(1,49) if MUL[x][y]==1) for x in range(1,49)]
ALPHA=3+7*4;BETA=3+7*3

# Canonical augmentation up to vertex permutation, not up to sign switching.
def canon(a):
    n=len(a);c=[x.bit_count() for x in a]
    while True:
        v=[(c[i],tuple(sorted(c[j] for j in range(n) if a[i]>>j&1))) for i in range(n)]
        idx={x:i for i,x in enumerate(sorted(set(v)))};c0=[idx[x] for x in v]
        if len(set(c0))==len(set(c)):c=c0;break
        c=c0
    groups=[[i for i in range(n) if c[i]==j] for j in sorted(set(c))]
    best=None
    for blocks in product(*(permutations(g) for g in groups)):
        p=sum(blocks,());z=0
        for i in range(n):
            for j in range(i):z=(z<<1)|((a[p[i]]>>p[j])&1)
        if best is None or z<best:best=z
    return (tuple(map(len,groups)),best)

def graphs_next(l):
    d={};k=len(l[0])
    for a in l:
        for s in range(1<<k):
            b=tuple(x|(((s>>i)&1)<<k) for i,x in enumerate(a))+(s,)
            key=canon(b)
            if key not in d:d[key]=b
    return list(d.values())

def inverse(A):
    n=len(A);M=[list(row)+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        i=next((i for i in range(j,n) if M[i][j]),None)
        if i is None:return None
        M[j],M[i]=M[i],M[j]
        t=INV[M[j][j]];M[j]=[MUL[t][x] for x in M[j]]
        for i in range(n):
            if i!=j:
                t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
    return [row[n:] for row in M]

def dot(s,t):
    x=0
    for a,b in zip(s,t):x=ADD[x][MUL[a][b]]
    return x

def maximum_clique(adj):
    @lru_cache(None)
    def rec(mask):
        if not mask:return 0,0
        vs=[i for i in range(len(adj)) if mask>>i&1]
        i=max(vs,key=lambda i:(mask&adj[i]).bit_count())
        a,wa=rec(mask^(1<<i));b,wb=rec(mask&adj[i]);b+=1;wb|=1<<i
        return (a,wa)if a>=b else (b,wb)
    return rec((1<<len(adj))-1)

def independent_clique_check(adj, k, mask):
    witness=[i for i in range(len(adj)) if mask>>i&1]
    assert len(witness)==k
    assert all(adj[i]>>j&1 for i,j in combinations(witness,2))
    assert not any(all(adj[i]>>j&1 for i,j in combinations(group,2))
                   for group in combinations(range(len(adj)),k+1))


# h=8, exact rank6 and rank7 high configurations. For rank6, two
# additional high nodes must be a compatible pair. For rank7, one suffices.
from itertools import combinations
graphs=[(0,)];given=[0,1,2,4,11,34,156,1044]
all_stats={}
for n in range(1,8):
 assert len(graphs)==given[n]
 if n in (6,7):
    stats=Counter();signs=list(product((ALPHA,BETA),repeat=n))
    for g in graphs:
        A=[[1 if i==j else ALPHA if g[i]>>j&1 else BETA for j in range(n)] for i in range(n)]
        B=inverse(A)
        if B is None:continue
        projections=[];units=[]
        for s in signs:
            x=tuple(dot(row,s) for row in B)
            projections.append((s,x))
            if dot(s,x)==1:units.append((s,x))
        for extras in combinations(units,8-n):
            if not all(dot(a[0],b[1])in(ALPHA,BETA) for a,b in combinations(extras,2)):continue
            candidates=projections if n==6 else units
            matches=[(s,x) for s,x in candidates if all(dot(s,y)in(ALPHA,BETA) for _,y in extras)]
            stats[len(matches)]+=1
    all_stats[n]=stats
 if n<7:graphs=graphs_next(graphs)
assert all_stats=={6:Counter({0:28}),7:Counter({0:2324,1:76})}
assert (pow(5,-1,7)*3*pow(2,-1,7))%7==1
print('Rank-six high8 basis/configurations and unrestricted projection counts:',sorted(all_stats[6].items()))
print('Rank-seven high8 basis/configurations and unit coordinate counts:',sorted(all_stats[7].items()))
print('Eight-high branch excluded by projection absence or repeated singular residue row contradiction.')

```

Exact high-extension output:

```text
Rank-six high8 basis/configurations and unrestricted projection counts: [(0, 28)]
Rank-seven high8 basis/configurations and unit coordinate counts: [(0, 2324), (1, 76)]
Eight-high branch excluded by projection absence or repeated singular residue row contradiction.
```

Integer graph arithmetic check:

```python
from fractions import Fraction as F
# Mod-7 C=4I+5A+4J, A J=J A=2J, J²=0, C²=3C.
# coefficient order I,A,A²,J:
C2=(16%7,40%7,25%7,(32+40*2)%7)
threeC=(12%7,15%7,0,12%7)
assert tuple((x-y)%7 for x,y in zip(C2,threeC))==(4,4,4,2)
assert [d for d in range(28) if (1+2*d+4*(27-d))%7==0]==[2,9,16,23]
def common_range(d,e,adj):
    a=d-int(adj);b=e-int(adj)
    return [x for x in range(max(0,a+b-26),min(a,b)+1) if x%7==(2 if adj else 3)]
assert all(common_range(23,e,True)==[] for e in (9,16,23))
assert all(common_range(2,e,True)==[] for e in (2,9,16,23))
assert [common_range(d,e,True)for d,e in ((9,9),(9,16),(16,16))]==[[2],[2],[9]]
assert [common_range(d,e,False)for d,e in ((9,9),(9,16),(16,16))]==[[3],[3],[10]]
assert 9*2+18*3==9*8==72
assert F(16*15-58,7)==26
assert F(3*27-9,5)==F(72,5) and F(72,5).denominator!=1
print('Degree candidates 2,9,16,23; only 9 survives common-neighbor counts.')
print('Strongly regular (28,9,2,3) multiplicity:',F(72,5),'not integer.')

```

Exact graph output:

```text
Degree candidates 2,9,16,23; only 9 survives common-neighbor counts.
Strongly regular (28,9,2,3) multiplicity: 72/5 not integer.
```

---

## Source: [r8-positive37-one-zero-twentyeight-midpoint-mixed-full-exclusions.md](r8-positive37-one-zero-twentyeight-midpoint-mixed-full-exclusions.md)

Source blob: `8cf16430d7c9fb734099f4e0b5f213504174b519`.

# Three mixed full-coordinate-rank residue branches excluded at twenty-eight midpoint defects in one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact mixed finite-field compatibility census over F_49 and F_2401, with independent edge and triangle checks; not externally peer reviewed.

[Collection index](README.md) · [Twenty-seven-midpoint block census](r8-positive37-one-zero-twentyseven-midpoint-valuations.md) · [Twenty-eight-midpoint necessary condition](r8-positive37-one-zero-twentyeight-midpoint-valuations.md) · [Seven-low one-high exclusion](r8-positive37-one-zero-twentyeight-midpoint-seven-low-exclusion.md) · [Eight-high and full-low exclusions](r8-positive37-one-zero-twentyeight-midpoint-high8-full-low-exclusions.md).

**Theorem (restricted).** At a place above seven of a common real number field for the signed defects in the one-zero positive R8 spherical reduction, suppose exactly twenty-eight defects have midpoint valuation e/2. The mixed low/high cases (l,h)=(2,6),(5,3),(6,2) are impossible. The census also proves no singular midpoint residue type can occur in any of these mixed full-coordinate-rank block configurations. Together with the preceding partial exclusions, the only remaining twenty-eight-midpoint size case is eight low, zero high, low rank six. This is a partial local exclusion, not a bound of twenty-nine midpoint defects or an unrestricted positive rank-37 exclusion.

## 1. Rank cases and direct-sum coordinate decomposition

Use the established local notation. Let the scaled integral Gram residue R have rank at most seven, low block diagonal zero and off-diagonal squares 6, high block diagonal one and off-diagonal values (-1±eta)/2 with eta²=3, and zero low-high block. Low-middle pairing squares are 6u_i, and distinct middle/high pairings satisfy P(c_ij)=−2u_i u_j, P(c)=2c²+2c−1, with u_i the nonzero midpoint t_i residue and high u_i=0. Midpoint unit norm holds, and a repeat of a midpoint residue geometry with the same signed defect residue u is permitted only if u²=2 (the singular case).

The exact block census gives the maximum sizes by rank. For the three cases in the theorem, the ranks (r_L,r_H) must respectively be (2,5),(4,3),(5,2): each lower bound from the table sums to seven, so any increase is impossible. Consequently the low and high coordinate spans are nondegenerate, mutually perpendicular, of dimensions r_L and r_H, and exhaust the full rank-seven residue coordinate space. The high block size equals its rank-specific maximum (six at rank five, three at rank three, two at rank two). We use this fact below to exclude degeneracy of the midpoint norm equation.

Choose theta²=6 and eta=2theta, and represent F_49 as F_7(theta). For a low basis its Gram is theta A with A symmetric diagonal zero and off-diagonal ±1 over F_7; normalize its first row by sign switching, exactly as in the previous low census. The low block's remaining nodes correspond to a clique of additional normalized sign pairing vectors satisfying zero norm under A^(-1) and pair values ±1. For a high basis its Gram Q is symmetric diagonal one, off-diagonal alpha=3+theta or beta=3−theta. Enumerate high bases up to permutation by the exact unlabeled graph augmentation; a high extension must have unit norm and pair allowed values with basis and other extensions. For each count/rank pair all bases and extensions are finite (we explicitly enumerate them below). Their direct orthogonal sum covers all possible configurations of the two blocks, up to the basis and low sign choices, since cross low-high pairings are zero. Repeated equivalent records do not affect exhaustiveness.

## 2. Complete midpoint parametrization and exclusion of free parameters

For the full-rank mixed ambient geometry, each midpoint vector X decomposes as y+z into the low and high spans. Its defect residue u is nonzero. Normalize its low projection V=y/sqrt(u) using one of the square roots (in an extension if needed) to make the first low basis pairing +theta. Then the normalized low basis signs s belong to {±1}^r_L with first coordinate +1, and V=A^(-1)s over F_7. Check its pairings to every extra low node remain ±theta; denote r=s^T A^(-1)s in F_7. For its high projection, choose the high basis pairing vector t among {alpha,beta}^r_H and coordinates z=Q^(-1)t over F_49. Check its pairings with all extra high nodes lie in {alpha,beta}, and write n=t^T Q^(-1)t in F_49.

The midpoint unit norm equation is

    theta * u * r + n = 1.

Here n cannot be one: otherwise z itself would provide an additional unit high node pairing allowed values with the entire high block, enlarging it beyond the exact maximum at its rank. (It cannot be an existing high node, since its pairing with itself would be one, not alpha/beta.) Hence r cannot be zero for a midpoint solution, and the unique nonzero defect residue is

    u=(1−n)/(theta r) in F_49*.

Every such u has square roots in F_2401, giving precisely two actual low orientations y=omega V, omega²=u. There are no free residue parameters in these mixed full-rank cases. To implement F_2401 choose a nonsquare Delta in F_49 and adjoin a root zeta²=Delta; the field is then represented by pairs of F_49 elements. All square roots of F_49 elements can be found by exact enumeration in this finite extension. A larger residue field yields no additional possible types, because the coordinate equations force V,z and u into the stated fields, and both roots of u are already present in F_2401.

Each candidate midpoint type thus consists of (V,z,u,omega). For two such types, with low basis signs s,s', low normalized coordinates V,V', high basis pairings t,t', high coordinates z,z' and roots omega,omega', compute their ordinary pairing exactly as

    c=theta*omega*omega'*(s^T V') + t^T z'.

Connect two distinct types precisely when P(c)=−2u u'. A repeat of a type is permitted only if it is singular (u²=2), since P(1)=3. If a coordinate geometry admitted two defect residues, the norm formula would assign the same residue to each (the low orientation normalization and high projection determine u), so repetitions really do correspond to the same type. In particular the absence of singular types means every midpoint must be a distinct vertex of a compatibility clique.

## 3. Exact finite censuses and contradictions

The standalone verifier below enumerates every allowable normalized low basis and extension clique, every unlabeled high basis and extension clique, and all combined midpoint types from the above formulas. It computes the F_2401 compatibility edges with exact F_7-based arithmetic. The results are:

| (l,h,r_L,r_H) | low block records | high block records | total combined records | midpoint types per record | maximal clique counts |
|---|---:|---:|---:|---|---|
| (2,6,2,5) | 1 | 26 | 26 | 12 | all size 1, 312 cliques total |
| (5,3,4,3) | 12 | 4 | 48 | 0 | empty |
| (6,2,5,2) | 90 | 2 | 180 | 48 | 2160 size 1, 17280 size 2 |

In all three cases **every midpoint type is nonsingular**, checked directly by u²!=2. Independent direct graph checks establish no edges in the first case, no types in the second, and no triangles in the third. An exact maximal-clique traversal agrees with these bounds. Thus at most one, zero, or two midpoint nodes could respectively occur in these residue configurations, since no vertex can repeat. Each contradicts the required twenty-eight midpoint nodes. This completes the three mixed exclusions without any pole-count or sign-balance assumption.

The census also verifies, separately for every actual high block record, that every projection pairing with it has n!=1. That is both an independent finite check of the nondegenerate norm division and a guard against a degenerate r=0,n=1 free-parameter case. Such a case cannot occur by the high extension bound and does not enter the enumeration.

## 4. Scope and exact reproduction

Run the following standalone Python verifier. Its field tables encode a+b theta in F_49 by a+7b and F_2401 by pairs of such elements in a quadratic extension with an explicitly verified nonsquare Delta. The high graph generator uses exact color-refinement canonical augmentation (as proved in the preceding census paper). Basis inverses, projection norms, pairings, and clique conditions are exact. The direct edge/triangle checks are independent of the maximal-clique recursion and suffice for the exclusions.

The sole remaining twenty-eight-midpoint size case after the preceding partial exclusions and this result is eight low, no high, low rank six (the full-low rank-seven case was separately excluded). Its ambient residue rank may be six or seven and is not decided here. The global proved midpoint minimum remains twenty-eight pending that branch. No claim about unrestricted positive rank 37 is made.

```python
from itertools import product,combinations,permutations
from collections import Counter,defaultdict
# GF49 theta^2=6 (and eta=2theta); encode a+7*b.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ALPHA=10;BETA=45

def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
DELTA=next(x for x in range(1,49)if pow49(x,24)==6)
# GF2401 = GF49[zeta]/(zeta²-DELTA), elements tuple.
def e(x):return(x,0)
def ea(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[DELTA][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
ROOT={}
for a in range(49):
 for b in range(49):
  x=(a,b);z=em(x,x)
  if z[1]==0 and z[0]not in ROOT:ROOT[z[0]]=x
assert len(ROOT)==49

def inverse(A):
 n=len(A);M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=INV[M[j][j]];M[j]=[MUL[t][x]for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]
def dot(s,t):
 x=0
 for a,b in zip(s,t):x=ADD[x][MUL[a][b]]
 return x

def canon(a):
 n=len(a);c=[x.bit_count()for x in a]
 while True:
  v=[(c[i],tuple(sorted(c[j]for j in range(n)if a[i]>>j&1)))for i in range(n)]
  idx={x:i for i,x in enumerate(sorted(set(v)))};c0=[idx[x]for x in v]
  if len(set(c0))==len(set(c)):c=c0;break
  c=c0
 groups=[[i for i in range(n)if c[i]==j]for j in sorted(set(c))];best=None
 for blocks in product(*(permutations(g)for g in groups)):
  p=sum(blocks,());z=0
  for i in range(n):
   for j in range(i):z=(z<<1)|((a[p[i]]>>p[j])&1)
  if best is None or z<best:best=z
 return tuple(map(len,groups)),best

def graphs(n):
 l=[(0,)]
 for k in range(1,n):
  d={}
  for a in l:
   for s in range(1<<k):
    b=tuple(x|(((s>>i)&1)<<k)for i,x in enumerate(a))+(s,);key=canon(b)
    if key not in d:d[key]=b
  l=list(d.values())
 return l

def low_configs(l,r):
 pairs=[(i,j)for i in range(1,r)for j in range(i+1,r)];signs=[(1,)+s for s in product((1,6),repeat=r-1)]
 out=[]
 for bits in product((1,6),repeat=len(pairs)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for(i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
  B=inverse(A)
  if B is None:continue
  proj=[(s,tuple(dot(row,s)for row in B))for s in signs]
  low=[(s,x)for s,x in proj if dot(s,x)==0]
  for extras in combinations(low,l-r):
   if not all(dot(s,y)in(1,6)for(s,x),(t,y)in combinations(extras,2)):continue
   mids=[(s,x,dot(s,x))for s,x in proj if dot(s,x)!=0 and all(dot(s,y)in(1,6)for _,y in extras)]
   out.append((A,extras,mids))
 return out

def high_configs(h,r):
 signs=list(product((ALPHA,BETA),repeat=r));out=[]
 for g in graphs(r):
  A=[[1 if i==j else ALPHA if g[i]>>j&1 else BETA for j in range(r)]for i in range(r)]
  B=inverse(A)
  if B is None:continue
  proj=[(s,tuple(dot(row,s)for row in B))for s in signs];high=[(s,x)for s,x in proj if dot(s,x)==1]
  for extras in combinations(high,h-r):
   if not all(dot(s,y)in(ALPHA,BETA)for(s,x),(t,y)in combinations(extras,2)):continue
   mids=[(s,x,dot(s,x))for s,x in proj if all(dot(s,y)in(ALPHA,BETA)for _,y in extras)]
   assert all(n!=1 for s,x,n in mids)
   out.append((g,extras,mids))
 return out

def P(c):return ea(ea(em(e(2),em(c,c)),em(e(2),c)),e(6))
def compatible(T,U):
 s,x,r,t,y,n,u,w=T;ss,xx,rr,tt,yy,nn,uu,ww=U
 c=ea(em(e(MUL[7][dot(s,xx)]),em(w,ww)),e(dot(t,yy)))
 return P(c)==e(NEG[MUL[2][MUL[u][uu]]])

def maximal_cliques(adj):
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0
  mask=P&~adj[u]
  while mask:
   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi
   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi
 rec(0,(1<<len(adj))-1,0);return out

expected={(2,6):(1,26,{12:26},{(0,1):312}), (5,3):(12,4,{0:48},{(0,0):48}), (6,2):(90,2,{48:180},{(0,1):2160,(0,2):17280})}
for l,h,rl,rh in [(2,6,2,5),(5,3,4,3),(6,2,5,2)]:
 L=low_configs(l,rl);H=high_configs(h,rh);stats=Counter();clstats=Counter();examples={}
 for A,lo,LP in L:
  for G,hi,HP in H:
   types=[]
   for s,x,r in LP:
    for t,y,n in HP:
     u=MUL[ADD[1][NEG[n]]][INV[MUL[7][r]]];assert u
     w=ROOT[u]
     for omega in(w,en(w)):types.append((s,x,r,t,y,n,u,omega))
   stats[len(types)]+=1
   adj=[0]*len(types)
   for i,j in combinations(range(len(types)),2):
    if compatible(types[i],types[j]):adj[i]|=1<<j;adj[j]|=1<<i
   sg=[MUL[t[6]][t[6]]==2 for t in types]
   assert not any(sg)
   if (l,h)==(2,6):assert not any(adj)
   elif (l,h)==(5,3):assert not types
   else:assert not any(all(adj[a]>>b&1 for a,b in combinations(g,2))for g in combinations(range(len(types)),3))
   for mask in maximal_cliques(adj):
    ss=sum(1 for i in range(len(types))if mask>>i&1 and sg[i]);nn=mask.bit_count()-ss
    clstats[ss,nn]+=1
    if ss and (ss,nn)not in examples:examples[ss,nn]=(A,lo,G,hi,[types[i]for i in range(len(types))if mask>>i&1])
 assert (len(L),len(H),dict(stats),dict(clstats))==expected[l,h]
 print((l,h,rl,rh),'basis configs',len(L),len(H),'types',sorted(stats.items()),'cliques',sorted(clstats.items()),flush=True)
 assert not examples
print('All three mixed full-rank cases excluded; no singular midpoint types.')

```

Exact output:

```text
(2, 6, 2, 5) basis configs 1 26 types [(12, 26)] cliques [((0, 1), 312)]
(5, 3, 4, 3) basis configs 12 4 types [(0, 48)] cliques [((0, 0), 48)]
(6, 2, 5, 2) basis configs 90 2 types [(48, 180)] cliques [((0, 1), 2160), ((0, 2), 17280)]
All three mixed full-rank cases excluded; no singular midpoint types.
```

---

## Source: [g2-seven-deviation-sharpness-obstruction.md](g2-seven-deviation-sharpness-obstruction.md)

Source blob: `735e0113bd23bd22c4efdc1762a499bbf99aca7b`.

# A new weighted-cycle equality stratum obstructing strict sparse-half extension on G₂

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Scope and exact result

Consider the G₂ graph and [coupled-deviation family](g2-coupled-deviations-sparse-half.md) enlarged by allowing one additional shadow deviation:

$$w=(a,u,a,v,a,\;b+s,x,b,y,b-s,\;c,d),$$

where all coordinates are nonnegative, $|s|\le b$, $u+v+x+y=2(a+b)$ and $5a+5b+c+d=1$. This is a seven-dimensional normalized capacity family. The conjectured strict inequality $C(h)<1/50$ except for the earlier pure-outer weighted-cycle equality boundary is **false** on this larger family. An entire new equality segment is proved below. The non-strict inequality $C(h)\le1/50$ for every capacity in the full seven-dimensional family remains open here; this result does not disprove it or settle Erdős problem 128.

## 1. Analytic high-outer-layer extension

For $a\ge19/100$, write $q=a+b$, $\delta=c+d$, and $r=3q-1/2-b$. The prior coupled-deviation proof shows $3/50\le r\le1/10\le a$ and gives the undeviated edge-cost bound

$$C_0\le1/50-(13/125)\delta-b^2.$$

Use the shadow capacities $b+s,b,b-s$ at vertices 5,7,9 respectively, the full masses $c,d$ at vertices 10,11, and zero on the four unused coordinates 1,3,6,8. For $s\ge0$, take outer masses $a,a,r$ at 0,2,4 respectively; the change from the undeviated cost is $s(r+d-a)\le0$, because $r+d\le.15<a$. For $s\le0$, take outer masses $r,a,a$ at 0,2,4 respectively; the undeviated cost is the same and the change is $s(a+d-r)\le0$. Both witnesses have mass one half and obey all capacity bounds. Thus the high-outer-layer analytic theorem extends, with the same sharp boundary as the earlier coupled-deviation family (when $b=0$ necessarily $s=0$).

## 2. New exact equality segment in the low-outer-layer region

Take

$$a=u=0,\qquad v=c=d=1/5,\qquad b=3/25,\qquad s=1/25,\qquad x,y\ge0,\quad x+y=1/25.$$

Then $b+s=4/25$, $b-s=2/25$, and $u+v+x+y=6/25=2(a+b)$. The normalization $5a+5b+c+d=1$ is exact. All coordinates are nonnegative.

On this support, the three shadows $A=\{5,6,8\}$ are pairwise nonadjacent and have identical neighbors 10 and 11 among positive-capacity vertices. Their combined capacity is $4/25+x+y=1/5$. The two shadows $B=\{7,9\}$ are pairwise nonadjacent and have identical neighbors 3 and 10, with combined capacity $3/25+2/25=1/5$. Vertices 3, 10, 11 each have capacity $1/5$. The remaining support edge 3–11 completes a five-cycle on the weighted-twin quotient, namely $3-B-10-A-11-3$.

Merging a nonadjacent twin class replaces its half masses by their sum. It preserves feasibility and edge cost: every class mass lies between zero and the summed capacity, and every admissible class mass can be distributed within the original capacity bounds. Therefore the minimum half cost equals the minimum for the uniform five-cycle quotient.

For that cycle, redistribute mass between two partial coordinates while keeping their sum fixed. The edge cost on this segment is affine for nonadjacent vertices or concave quadratic for adjacent vertices, so an endpoint never increases cost. Iterating yields at most one partial coordinate: two masses $1/5$, one mass $1/10$, and two zero masses. Any three cycle vertices contain an edge, contributing at least $1/50$. A choice of two nonadjacent full vertices and a partial vertex adjacent to only one gives exactly $1/50$. This proves equality for every member of the displayed segment, including endpoints $x=0$ or $y=0$.

This segment has $a=0$, unlike the earlier equality boundary at $a=1/5$. Hence it falsifies the proposed prior-boundary-only strictness extension.

## 3. Numerical diagnosis and next falsifiable question

The exact low-outer-layer seven-dimensional common box verifier is not a complete proof. A coarse run first found a width-one jointly empty box; adding the redundant linear equation $5(u+v+x+y)+2(c+d)=20000$ in 10,000 scale eliminated that obstruction. Its next unresolved width-one box was a finite-bound-resolution issue: the lower vector had best numerator 2,000,398, while a feasible rational point in that box had best numerator 1,989,601.5 on denominator $10^8$. Both primary and independent coarse arithmetic implementations reached the same unresolved box after 2,544,152 visits. A primary local-refinement run subsequently reached an unresolved box at scale 1000 after 5,683,105 visits, approaching the new weighted-cycle equality segment above. This is not a strict-cost counterexample above threshold; it is an exact equality obstruction.

A finite exact mask calculation at the rational point $x=3/200,y=1/40$ in the new segment independently gives minimum numerator 20,000 on denominator $10^6$, in agreement with the analytic quotient proof. The proof does not depend on that calculation.

**Next falsifiable question:** Which supports in the seven-dimensional family admit a weighted-twin quotient equal to a uniformly weighted five-cycle? Enumerate all induced supports, compute their nonadjacent open-neighborhood twin classes, test whether the quotient is a five-cycle, and solve the exact linear capacity constraints for mass $1/5$ per class and positive support coordinates. Determine whether those strata exhaust the equality obstruction to strict certificates; analytically bound neighborhoods of each verified stratum before attempting full non-strict coverage. Exact equality classification beyond the displayed segment and the high-outer boundary remains open.

---

## Source: [g2-seven-dimensional-twin-classification-neighborhood.md](g2-seven-dimensional-twin-classification-neighborhood.md)

Source blob: `bcbd7b92433623a5242acacd0caf09b3f016d663`.

# Exact uniform weighted-cycle strata and an analytic low-boundary neighborhood on G₂

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Statements and scope

In the seven-dimensional normalized family from [the additional shadow-deviation obstruction](g2-seven-deviation-sharpness-obstruction.md), write

$$w=(a,u,a,v,a,\;p,x,(p+q)/2,y,q,\;c,d),\qquad u+v+x+y=2a+p+q,$$

where all variables are nonnegative and $10a+5p+5q+2c+2d=2$. Put $b=(p+q)/2$. The graph G₂ has an outer cycle 0–4, shadows 5+i adjacent to outer i−1,i+1 modulo five, vertex 10 adjacent to all shadows and vertex 11 adjacent to 3,5,6,8.

**Theorem A (classification).** The capacities whose positive support merges by nonadjacent identical-open-neighborhood twin classes into a uniform weighted C5 are exactly the union of these two closed families:

* $a=1/5,\ p=q=c=d=0,\ u+x=v+y=1/5$ (a two-dimensional rectangle including all its faces).
* $a=u=0,\ v=c=d=1/5,\ p=4/25,\ q=2/25,\ x+y=1/25$ (a closed segment).

At every point of either family the exact minimum fractional-half edge cost is $1/50$ by the weighted-twin merging argument and uniform C5 minimum. This is an exhaustive classification of **uniform weighted-twin C5 quotients**, not a classification of every possible equality mechanism in the full seven-dimensional family.

**Theorem B (analytic low-boundary region).** Every capacity on the face $a=0$ has a half of cost at most $1/50$, strictly below that value except on the low equality segment in Theorem A. Every capacity with

$$0<a\le1/1000,\qquad 0\le u\le1/1000,\qquad b\ge11/100$$

has a strictly lower-cost half. This covers a full relative neighborhood of the low equality segment, including all shadow-split endpoints. The rest of the seven-dimensional family remains open, and neither theorem settles arbitrary G₂ weights or Erdős problem 128.

## 1. Exact support classification

Each variable $(a,p,q,u,v,x,y,c,d)$ is nonnegative. For an active subset of these nine variables, all active variables are strictly positive and all inactive ones zero. Because each variable occurs in at least one exclusive capacity coordinate, the 511 nonempty variable-support patterns map injectively to vertex supports; whether vertex 7 is present is decided by whether either $p$ or $q$ is active. Enumerate these patterns exactly.

For a vertex support $S$, group vertices by identical open neighborhoods restricted to $S$. Equal-neighborhood vertices cannot be adjacent and every two classes are either completely joined or nonadjacent. Test whether the quotient has five classes of degree two. In a simple graph on five vertices that condition yields a five-cycle. For each qualified support impose the two displayed linear equations and require sum of capacities exactly $1/5$ in each of the five classes. All coefficients and right-hand sides are rational; the computations use twice the vertex-capacity rows to avoid fractions in coefficients.

To determine whether a candidate has a strictly positive active solution, enumerate all vertices of its nonnegative equality polytope. The normalization implies boundedness. If the equality matrix has rank $r$, every vertex has at most $r$ positive variables: otherwise the corresponding columns are linearly dependent, so a nonzero null direction permits sufficiently small perturbations both ways within the positive variables, contradicting extremality. Every vertex therefore occurs among the basic solutions obtained by solving some rank-$r$ set of columns with all others zero. Enumerate these sets, reject negative or inconsistent solutions, and retain distinct exact vertices. A strictly positive point exists if and only if each active coordinate is positive in at least one retained vertex; averaging all vertices then produces a positive solution. This establishes exact feasibility, not merely a floating-point test.

The first implementation enumerates the 511 nonempty variable masks and uses SymPy rational elimination. The independent implementation enumerates all 4,095 nonempty vertex supports, filters on variable-support compatibility, forms twin classes directly by adjacency comparison, and performs its own Fraction-based Gaussian elimination and basis enumeration. They match every candidate status, twin class, and rational vertex.

| Classification | Exact count |
|---|---:|
| Admissible nonempty variable-support patterns | 511 |
| Twin-C5 quotient candidate supports | 29 |
| Inconsistent equality system | 10 |
| Consistent but no strictly positive active solution | 7 |
| Positive solution strata | 12 |

The 12 positive strata and their closed polytope vertices follow. A mask uses variable bits in order $(a,p,q,u,v,x,y,c,d)$. Vertices use the displayed active-variable order. Their relative interiors give the specified supports; boundary points are represented by lower-dimensional strata.

| Mask | Active variables | Twin classes | Dimension | Rational vertices |
|---:|---|---|---:|---|
| 25 | a,u,v | 0; 1; 2; 3; 4 | 0 | (1/5,1/5,1/5) |
| 49 | a,v,x | 0; 2; 3; 4; 6 | 0 | (1/5,1/5,1/5) |
| 57 | a,u,v,x | 0; 1,6; 2; 3; 4 | 1 | (1/5,0,1/5,1/5); (1/5,1/5,1/5,0) |
| 73 | a,u,y | 0; 1; 2; 4; 8 | 0 | (1/5,1/5,1/5) |
| 89 | a,u,v,y | 0; 1; 2; 3,8; 4 | 1 | (1/5,1/5,0,1/5); (1/5,1/5,1/5,0) |
| 97 | a,x,y | 0; 2; 4; 6; 8 | 0 | (1/5,1/5,1/5) |
| 105 | a,u,x,y | 0; 1,6; 2; 4; 8 | 1 | (1/5,0,1/5,1/5); (1/5,1/5,0,1/5) |
| 113 | a,v,x,y | 0; 2; 3,8; 4; 6 | 1 | (1/5,0,1/5,1/5); (1/5,1/5,1/5,0) |
| 121 | a,u,v,x,y | 0; 1,6; 2; 3,8; 4 | 2 | (1/5,0,0,1/5,1/5); (1/5,0,1/5,1/5,0); (1/5,1/5,0,0,1/5); (1/5,1/5,1/5,0,0) |
| 438 | p,q,v,x,c,d | 3; 5,6; 7,9; 10; 11 | 0 | (4/25,2/25,1/5,1/25,1/5,1/5) |
| 470 | p,q,v,y,c,d | 3; 5,8; 7,9; 10; 11 | 0 | (4/25,2/25,1/5,1/25,1/5,1/5) |
| 502 | p,q,v,x,y,c,d | 3; 5,6,8; 7,9; 10; 11 | 1 | (4/25,2/25,1/5,0,1/25,1/5,1/5); (4/25,2/25,1/5,1/25,0,1/5,1/5) |

Masks 25 through 121 in the table are the nine support faces of the high rectangle; masks 438,470,502 are the two endpoints and interior of the low segment. Reading the exact vertices gives precisely Theorem A. The uniform C5 minimum is $1/50$; merging weighted nonadjacent twins preserves the feasible half masses and edge cost, so the original supports have that exact value as well.

## 2. A weighted C5 inequality

For any nonnegative capacities on the five-cycle with total one, let $t$ be the largest mass of an independent pair. There are five pairs, each coordinate counted twice, so $t\ge2/5$. If $t\ge1/2$, the pair alone supports a zero-cost half.

Otherwise saturate such a largest pair, whose masses are $\alpha\le\beta$, $\alpha+\beta=t$. Each selected vertex has a private neighbor adjacent to it and not to the other selected vertex. The other two unselected vertices form an independent pair, with mass at most $t$. Thus each private neighbor has capacity at least $1-2t=2(1/2-t)$. Fill the remaining mass $1/2-t$ in the private neighbor of the smaller selected vertex. The resulting cost is

$$C\le\alpha(1/2-t)\le (t/2)(1/2-t)=1/50-(3/20)M-M^2/2,$$

where $M=t-2/5\ge0$. The bound is strict for $M>0$; if $M=0$, all independent pair masses equal $2/5$ (their average is $2/5$), which forces all five capacities to equal $1/5$. In the uniform case, moving mass between partial coordinates retains total mass and makes cost affine or concave quadratic along the feasible segment. Choose a nonincreasing endpoint repeatedly to reduce to two full masses $1/5$ and one partial mass $1/10$. Three vertices contain an edge, so every half has cost at least $1/50$; the witness above attains it. This supplies both the weighted upper bound and sharp equality used in Theorem A.

## 3. Entire face $a=0$

When $a=0$, the positive vertices partition into classes

$$V=\{3\},\ B=\{7,9\},\ C=\{1,10\},\ A=\{5,6,8\},\ D=\{11\}.$$

The induced graph is a subgraph of the complete blow-up of cycle $V-B-C-A-D-V$. In particular vertex 1 sees only a subset of the neighboring classes of vertex 10. For any quotient half, assign the class mass arbitrarily within the vertex capacity bounds. Its actual cost is at most the quotient cost, since every original edge lies between adjacent classes of the cycle. The weighted C5 inequality gives a strict half unless all five group masses equal $1/5$.

For uniform class masses, normalization gives $v=d=1/5$, $c+u=1/5$, $b+q=1/5$, $p+x+y=1/5$, and $u+v+x+y=2b$. Solving yields

$$b=3/25+u/5,\quad p=4/25+3u/5,\quad q=2/25-u/5,\quad x+y=1/25-3u/5.$$

Thus $0\le u\le1/15$ and $q\ge1/15>0$. If $u>0$, saturate independent classes C and D and fill the remaining $1/10$ in B, including a positive amount on vertex 9 (possible since $q>0$). The quotient cost is $1/50$, but vertex 1 does not see vertex 9, yielding strictly smaller original cost. If $u=0$, the equations give precisely the low equality segment from Theorem A. This completes the face proof.

## 4. Analytic relative neighborhood transverse to the low segment

Now assume $0<a\le1/1000$, $0\le u\le1/1000$, $b\ge11/100$. Partition all vertices into

$$V=\{3\},\ B=\{7,9\},\ C=\{0,1,10\},\ A=\{5,6,8\},\ D=\{2,4,11\}.$$

Write the class names also for their total capacities. They sum to one. The original graph lies in the complete blow-up of cycle $V-B-C-A-D-V$ **plus exactly three additional edges** 01,12,04 (these are the only original edges outside that cycle blow-up). Their total contribution to any half is at most

$$2au+a^2\le3a/1000.$$

Take a largest independent quotient pair of mass $t=2/5+M$. If $t\ge1/2$, lift its zero-cost half: the additional edges contribute at most $3a/1000<1/50$. If $M\ge a/50$ and $t<1/2$, the weighted C5 inequality shows that the strict quotient margin $3M/20+M^2/2$ exceeds the extra-edge cost bound, so any capacity-respecting lift of that witness is strict.

It remains to consider $0\le M<a/50$. Every independent pair mass lies in $[2/5-4M,2/5+M]$, because the five such masses have sum two and each is at most $2/5+M$. Each class mass lies in $[1/5-2M,1/5+3M]$: subtract the sum of two independent pair masses covering the other four classes from one to get the lower bound, and use the three remaining independent pair deviations, each at most $M$, to get the upper bound. In particular $C+D$ is an independent-pair mass and

$$r=1/2-C-D\in[1/10-M,1/10+4M].$$

Since $M<a/50\le1/50000$, this residual is positive and no more than $b\ge11/100$. Saturate C and D and put the entire residual at shadow vertex 7 in B. The quotient cost is $Cr$ (D is not adjacent to B). The actual cost additionally includes at most the three extra-edge products above, but vertex 0 (saturated with mass $a$ in C) is not adjacent to vertex 7. This missing edge saves exactly $ar$ relative to the complete blow-up. Therefore

$$\begin{aligned}
C(h)&\le(1/5+3M)(1/10+4M)+3a/1000-a(1/10-M)\\
&\le1/50-(3/40)a+(31/1250)a^2 <1/50,
\end{aligned}$$

where the second inequality substitutes $M<a/50$. The final strictness follows for $0<a\le1/1000$. This proves the transverse neighborhood claim and completes Theorem B. In particular these analytic inequalities cover both the exact low equality segment and a relative open neighborhood; they need no grid resolution.

## Next falsifiable question

Does a continuous seven-dimensional exact verifier, with analytic leaves for the face $a=0$ and the proved low-boundary neighborhood, now close the entire low-outer-layer region? It must independently replay all direct and analytic leaf checks and report any unresolved box, not turn a partial search into a theorem. A failure could reveal a new equality mechanism not represented by a uniform weighted-twin C5 quotient.

## Reproduction

Save the first source as `classify.py`, run `python classify.py >strata.json` (requires SymPy). Save the second as `replay.py` and run `python replay.py >replay.json` in the same directory (Python standard library only). The independent program checks the entire candidate list and exact vertices against the first result. Both should give 29 C5 candidates, with 12 positive, 7 no-positive and 10 inconsistent. The analytic proof is independent of these programs except for the finite classification in Theorem A.

### Primary support enumeration

```python
from itertools import combinations
from fractions import Fraction
import json
import sympy as S
names='a p q u v x y c d'.split()
E=[(0,1),(1,2),(2,3),(3,4),(0,4),(5,1),(5,4),(6,2),(6,0),(7,3),(7,1),(8,4),(8,2),(9,0),(9,3),(10,5),(10,6),(10,7),(10,8),(10,9),(11,3),(11,5),(11,6),(11,8)]
N=[set() for _ in range(12)]
for i,j in E:N[i].add(j);N[j].add(i)
# Row vectors for twice vertex capacity in variables a,p,q,u,v,x,y,c,d.
W=[[0]*9 for _ in range(12)]
for v,j in enumerate([0,3,0,4,0,1,5,None,6,2,7,8]):
 if j is None: W[v][1]=W[v][2]=1
 else:W[v][j]=2
R0=[[10,5,5,0,0,0,0,2,2],[-2,-1,-1,1,1,1,1,0,0]];T0=[S.Rational(2),S.Rational(0)]

def classes_for(support):
 groups={}
 for v in sorted(support):groups.setdefault(tuple(sorted(N[v]&support)),[]).append(v)
 cls=list(groups.values())
 if len(cls)!=5:return None
 for A in cls:
  for B in cls:
   es=[j in N[i] for i in A for j in B]
   assert len(set(es))==1
  if sum(B[0] in N[A[0]] for B in cls)!=2:return None
 return cls

def solve(active,cls):
 R=R0+[[sum(W[v][j] for v in A) for j in range(9)] for A in cls];t=T0+[S.Rational(2,5)]*5
 M=S.Matrix([[row[j] for j in active] for row in R]); rhs=S.Matrix(t);rank=M.rank()
 if M.row_join(rhs).rank()!=rank:return None,'inconsistent'
 vertices=set()
 for cols in combinations(range(len(active)),rank):
  A=M[:,cols]
  if A.rank()!=rank:continue
  z,params=A.gauss_jordan_solve(rhs);assert not params
  vec=[S.Rational(0)]*len(active)
  for k,x in zip(cols,z):vec[k]=x
  if min(vec)>=0:vertices.add(tuple(vec))
 if not vertices:return None,'no_nonnegative'
 if any(all(v[k]==0 for v in vertices) for k in range(len(active))):return None,'no_positive'
 mean=tuple(sum(v[k] for v in vertices)/len(vertices) for k in range(len(active)));assert min(mean)>0
 A=M.row_join(rhs).rref()[0];eq=[]
 for row in A.tolist():
  if not any(row[:-1]):assert row[-1]==0;continue
  eq.append([str(x) for x in row])
 return {'active':[names[j] for j in active],'classes':cls,'vertices':[[str(x) for x in v] for v in sorted(vertices)],'witness':[str(x) for x in mean],'rref':eq,'dimension':len(active)-rank},'positive'

if __name__=='__main__':
 counts={};results=[];candidate=[];supportsets=set()
 for mask in range(1,512):
  active=[j for j in range(9) if mask>>j&1];support={v for v in range(12) if any(W[v][j] for j in active)}
  assert tuple(sorted(support)) not in supportsets;supportsets.add(tuple(sorted(support)))
  cls=classes_for(support)
  if cls is None:continue
  sol,status=solve(active,cls);counts[status]=counts.get(status,0)+1
  candidate.append({'mask':mask,'support':sorted(support),'classes':cls,'status':status})
  if sol:sol['mask']=mask;sol['support']=sorted(support);results.append(sol)
 data={'all_patterns':511,'candidate_counts':counts,'candidates':candidate,'positive_strata':results}
 print(json.dumps(data,indent=2))
```

### Independent support and rational-elimination replay

```python
from fractions import Fraction as F
from itertools import combinations
import json
E={(0,1),(1,2),(2,3),(3,4),(0,4),(1,5),(4,5),(2,6),(0,6),(3,7),(1,7),(4,8),(2,8),(0,9),(3,9),(5,10),(6,10),(7,10),(8,10),(9,10),(3,11),(5,11),(6,11),(8,11)}
def adj(i,j):return tuple(sorted((i,j))) in E
names='a p q u v x y c d'.split();rep=[0,5,9,1,3,6,8,10,11]
W=[[0]*9 for _ in range(12)]
for j,v in enumerate(rep):W[v][j]=2
W[2][0]=W[4][0]=2;W[7][1]=W[7][2]=1

def gauss(rows,n):
 A=[[F(v) for v in row] for row in rows];i=0;piv=[]
 for j in range(n):
  k=next((k for k in range(i,len(A)) if A[k][j]),None)
  if k is None:continue
  A[i],A[k]=A[k],A[i];a=A[i][j];A[i]=[v/a for v in A[i]]
  for k in range(len(A)):
   if k==i:continue
   a=A[k][j]
   if a:A[k]=[v-a*w for v,w in zip(A[k],A[i])]
  piv.append(j);i+=1
 bad=any(not any(row[:n]) and row[n] for row in A)
 return A,piv,bad

def solve(active,cls):
 full=[[10,5,5,0,0,0,0,2,2],[-2,-1,-1,1,1,1,1,0,0]]+[[sum(W[v][j] for v in C) for j in range(9)] for C in cls]
 targets=[F(2),F(0)]+[F(2,5)]*5
 rows=[[r[j] for j in active]+[t] for r,t in zip(full,targets)];_,piv,bad=gauss(rows,len(active))
 if bad:return 'inconsistent',None
 rank=len(piv);vertices=set()
 for cols in combinations(range(len(active)),rank):
  A,p,bad=gauss([[r[j] for j in cols]+[r[-1]] for r in rows],rank)
  if bad or len(p)<rank:continue
  v=[F(0)]*len(active)
  for i,j in enumerate(cols):v[j]=A[i][-1]
  if min(v)>=0:
   assert all(sum(x*y for x,y in zip(row[:-1],v))==row[-1] for row in rows)
   vertices.add(tuple(v))
 if not vertices:return 'no_nonnegative',None
 if any(not any(v[j]>0 for v in vertices) for j in range(len(active))):return 'no_positive',None
 return 'positive',[[str(v) for v in z] for z in sorted(vertices)]

counts={};candidates=[];allowed=0;positive=[]
for smask in range(1,4096):
 S=[v for v in range(12) if smask>>v&1];active=[j for j,v in enumerate(rep) if v in S]
 if not active or any((v in S)!=any(W[v][j] for j in active) for v in range(12)):continue
 allowed+=1
 cls=[];rest=set(S)
 while rest:
  v=min(rest);C=[i for i in sorted(rest) if all(adj(i,k)==adj(v,k) for k in S)];cls.append(C);rest.difference_update(C)
 if len(cls)!=5:continue
 Q=[[int(adj(A[0],B[0])) for B in cls] for A in cls]
 if any(sum(row)!=2 for row in Q):continue
 assert all(adj(i,j)==bool(Q[x][y]) for x,A in enumerate(cls) for y,B in enumerate(cls) for i in A for j in B)
 mask=sum(1<<j for j in active);status,verts=solve(active,cls);counts[status]=counts.get(status,0)+1
 candidates.append({'mask':mask,'support':S,'classes':cls,'status':status})
 if status=='positive':positive.append({'mask':mask,'vertices':verts})
ref=json.load(open('strata.json'));assert allowed==ref['all_patterns'];assert counts==ref['candidate_counts'];assert sorted(candidates,key=lambda x:x['mask'])==ref['candidates'];assert sorted(positive,key=lambda x:x['mask'])==[{'mask':s['mask'],'vertices':s['vertices']} for s in ref['positive_strata']]
print(json.dumps({'vertex_supports_examined':4095,'allowed_patterns':allowed,'candidate_counts':counts,'positive_strata':sorted(positive,key=lambda x:x['mask'])},indent=2))
```

---

## Source: [sidon-fixed-prefix-span199.md](sidon-fixed-prefix-span199.md)

Source blob: `529825a7a0cf94cdaba591add17329410b50b229`.

# Independently verified finite Sidon optimum through appended span 199

**Group 13 collective research credit · Working paper · December 24, 2026**.

**Theorem.** Let the first four integer marks be 0,1,4,6 and append exactly fourteen strictly later integer marks, whose first-to-last appended span is at most 199. The least possible final endpoint for which all positive pairwise differences are distinct is exactly **263**. This is a finite bounded-span theorem, not a solution of infinite Erdős #39.

Attaining witness: `0,1,4,6,70,94,106,122,129,154,168,183,205,225,236,246,255,263` has 153 distinct positive pairwise differences and appended span 193. The prior [span-198 result](sidon-fixed-prefix-span198.md) proves endpoint 263 is optimal on all smaller spans.

## Exhaustive exact reduction

The first four marks already produce the six distinct positive differences 1 through 6. Every adjacent appended gap must therefore be distinct and at least 7. The thirteen adjacent gaps sum to 199 at the exact new span; their maximum is 49 since the other twelve sum to at least 150. Enumerate all sorted distinct gap sets using the bound n*a+n*(n−1)/2 <= remaining sum when n more gaps are required. An independent subset dynamic program below counts 4691 sets.

Each gap set is permuted into normalized positions y0=0<y1<...<y13=199. Premark all thirteen adjacent gaps as occupied differences. When appending another normalized position, reject if any new nonadjacent difference is already occupied; all new differences from a common endpoint are inherently distinct. This test enumerates exactly all valid internal rulers. Reversal preserves the difference set, and the first independent verifier visits one orientation (last gap larger than first gap), then tests both orientations. It can also reject adjacent pairs whose sum equals an already reserved gap, necessarily a collision. The second verifier performs no reversal pruning; its endpoint-distance and occupied-difference bitsets are shifted exactly using four 64-bit limbs and retain all distances up to 199.

The first appended mark T must be at least 13 because T−6 cannot equal any of the existing six differences. To improve upon prior endpoint 263 with exact appended span 199, test precisely T=13,...,63, i.e. 51 shifts. Cross-prefix differences all exceed 6. Two different cross-prefix differences cannot be equal: such equality would give an appended internal difference equal to a prefix difference (1..6), already excluded. Thus only collisions between a cross-prefix difference and an occupied internal difference remain. The two independent implementations test every potential shift.

## Independent full census

Both implementations matched all 4691 catalogue row counts and improving-join counts: **5,306,964 oriented rulers, 270,655,164 shift checks, 0 improving joins** below the prior endpoint 263. The optimal value follows by selecting the smallest exact verified endpoint, including the earlier witness. No conclusions follow for bigger spans or the infinite density problem.

SHA256 fingerprints of comma-delimited counts (no final newline): `c964dbee6ca1f96d4264c1d3ac26cbfb340008a05b1bfc5d611c082691c9d8f3`, and count:improvements pairs `cb69a6393046106b686ebe2b89f0d9aa46a11b631d038fd2c582090c1cce416a`.

## Reproduction

Independent catalogue count and attaining witness check:
```python
D=[[0]*200 for _ in range(14)]; D[0][0]=1
for g in range(7,50):
    for k in range(13,0,-1):
        for s in range(g,200): D[k][s]+=D[k-1][s-g]
assert D[13][199]==4691
W=[0, 1, 4, 6, 70, 94, 106, 122, 129, 154, 168, 183, 205, 225, 236, 246, 255, 263]
diff=[x-y for i,x in enumerate(W) for y in W[:i]]
assert W==sorted(set(W)) and len(W)==18 and len(diff)==len(set(diff))==153
assert W[:4]==[0,1,4,6] and W[-1]-W[4]<=199 and W[-1]==263
```

Independent array reversal verifier (save as verify.cpp, compile C++17 with -O3, run without arguments):
```cpp
#include <cstdio>
#include <cstdint>
#include <cstdlib>
using namespace std;
int L=199,H=263,lo=0,hi=4691;
int g[13], y[14];bool used[512];unsigned adjacency[13];
long long total=0,better=0,sets=0,row_rulers=0,row_better=0;int best=263;
void witness(int t,bool rev){
 int end=t+L;if(end>=best)return;best=end;
 printf("BEST %d T=%d reverse=%d P=",end,t,rev);
 for(int j=0;j<14;j++)printf("%d,",rev?L-y[13-j]:y[j]);puts("");fflush(stdout);
}
void visit(unsigned mask,int k,unsigned lim,int last){
 if(!mask){
  row_rulers+=2;
  for(int t=13;t+L<H;++t){
   bool a=false,b=false;
   for(int j=0;j<14&&!(a&&b);++j){
    int p=t+y[j],q=t+L-y[j];
    a|=used[p]||used[p-1]||used[p-4]||used[p-6];
    b|=used[q]||used[q-1]||used[q-4]||used[q-6];
   }
   row_better+=(!a)+(!b);if(!a)witness(t,false);if(!b)witness(t,true);
  }return;
 }
 if(!(mask&lim))return;
 for(unsigned m=mask&(last<0?8191u:adjacency[last]);m;m&=m-1){
  unsigned b=m&-m;int i=__builtin_ctz(b),p=y[k]+g[i],j=k-1;
  if(k==12&&!(b&lim))continue;
  for(;j>=0;--j)if(used[p-y[j]])break;if(j>=0)continue;
  for(j=0;j<k;j++)used[p-y[j]]=true;
  y[k+1]=p;visit(mask^b,k+1,k?lim:~((b<<1)-1),i);
  for(j=0;j<k;j++)used[p-y[j]]=false;
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=sets++;if(z<lo||z>=hi)return;
 row_rulers=0;row_better=0;for(int d:g)used[d]=true;
 for(int i=0;i<13;i++){adjacency[i]=0;for(int j=0;j<13;j++)if(i!=j&&!used[g[i]+g[j]])adjacency[i]|=1u<<j;}
 visit(8191,0,~0u,-1);for(int d:g)used[d]=false;total+=row_rulers;better+=row_better;
 printf("ROW %d %lld %lld cumulative=%lld best=%d\n",z,row_rulers,row_better,total,best);fflush(stdout);return;}
 int n=13-k;for(int i=a;n*i+n*(n-1)/2<=rem;i++){g[k]=i;gen(k+1,i+1,rem-i);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);if(argc>3)L=atoi(argv[3]);if(argc>4)H=atoi(argv[4]);best=H;gen(0,7,L);printf("FINAL spans=%d sets=%lld range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",L,sets,lo,hi-1,total,total*(H-L-13),better,best);}
```

Independent bitset full orientation verifier (same compilation, no arguments):
```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c,d;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c,x.d|y.d};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c)|(x.d&y.d))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k)),(x.d<<k)|(x.c>>(64-k))};}
bool test(B x,int d){if(d<0||d>=256)return false;return ((d<64?x.a:d<128?x.b:d<192?x.c:x.d)>>(d&63))&1;}
int L=199,H=263,lo=0,hi=4691;int best=263;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
void dfs(unsigned m,int k,B ends,B occupied){
 if(m==0){++row;
  for(int t=13;t+L<H;t++){
   ++tests;bool ok=true;
   for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
   if(ok){++good;if(t+L<best){best=t+L;printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",p[j]);puts("");fflush(stdout);}}
  }return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  if(collide(occupied,newDif))continue;
  p[k+1]=p[k]+d;newEnds.a|=1;dfs(m^b,k+1,newEnds,add(occupied,newDif));
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prior=good;
 dfs(8191,0,B{1,0,0,0},occ);total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prior,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);gen(0,7,L);printf("FINAL catalogue=%d range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

Expected final totals: `rulers=5306964 checks=270655164 better=0 best=263`.

Expected canonical row ordered-ruler counts (index 0..4690):
```text
6870,6452,5586,5416,5108,4794,4176,4462,4560,4604,4976,4320,4594,4516,4958,5016,5940,6210,5216,5534
4496,5216,4520,5374,4394,4972,4148,5038,4486,4548,4936,4616,4150,3866,4396,3912,4164,3826,3870,3754
3980,3532,4112,4192,3934,3538,4038,3672,4026,3422,3274,3266,4052,3472,3490,3306,3504,3122,3432,2826
3248,2856,2922,3416,2798,3070,2876,2998,2744,3466,2948,3652,2662,2346,2800,2654,3026,2872,2774,2678
3272,3010,3312,2890,3138,2950,2968,2854,3030,3518,2518,4374,4168,3936,3608,3662,3732,2972,3402,3306
3506,3000,3292,3758,3270,3892,3546,3098,3340,3276,3240,2970,2706,2670,2774,3092,2952,3308,3246,3358
2964,3050,3166,2778,2622,3006,2818,2494,2524,2622,2574,2626,2454,2290,2724,2356,2310,2438,2560,2460
2524,2198,2870,2156,1992,2194,2380,2566,2246,2378,2500,2340,2668,2126,2398,2476,2110,2024,2430,2324
2552,3450,3004,2970,3198,3312,3338,2364,3084,3174,2692,2392,2622,2886,3384,2816,3066,2736,2970,2612
2952,2594,2540,2352,2356,2272,2300,2270,2190,2194,1894,2434,1978,2638,2132,2006,2260,2358,2392,2308
2244,1790,2572,2202,2032,2298,2368,2638,2728,2192,2526,2226,2222,2784,2540,2444,2164,2516,2666,1606
2342,2136,2130,2378,1948,2090,2038,1898,1828,2114,1874,1790,2012,1774,1736,1804,2178,1840,1698,1908
1920,1762,2234,2048,2230,2090,2272,2254,1768,2000,1956,1758,1742,1852,1796,1770,1620,2086,1640,1580
1728,1814,1824,2100,1694,1726,2022,2076,1908,1992,2384,1846,2182,1656,1474,1762,1618,1710,1448,1386
1510,1708,1800,1330,1824,1766,1668,1754,1702,1840,1420,1368,1730,1830,1326,1188,1292,3920,4362,3728
4538,3608,3874,2984,3192,2874,3356,2964,3366,3206,3474,3216,3332,2862,3188,2658,2456,2432,2572,2902
2478,2874,2952,3670,2650,2950,2400,2594,2642,3042,2182,2510,2870,2240,2574,2120,2204,2296,2258,2454
1976,2390,2656,2300,2568,2524,3520,2350,2184,2132,1706,2246,2438,2016,1848,2598,1926,2336,1904,1732
2196,2034,3350,2908,3302,2910,3584,2574,3130,2628,2692,2404,2506,3088,3430,2598,2832,2294,2886,1902
2898,2492,2322,2852,2184,2628,2176,2560,2206,2346,2056,2626,2616,1980,2808,2386,2778,2272,2350,2304
2628,2094,2088,2278,2548,2164,2588,1956,1684,2124,2012,2730,2154,2204,1820,2432,1898,2044,1692,2326
1902,2076,1784,1492,1914,1562,1702,1790,2144,1880,2334,1858,2202,1620,1626,1626,1546,1656,1826,1980
2120,1888,1490,1904,1526,1532,1276,1844,1856,1682,1598,1708,1806,1950,1802,2050,1588,1602,1608,1532
1740,1916,1862,1850,1174,1786,1584,1650,1704,1472,1048,1538,1540,1594,1852,1308,1628,1516,1784,1764
1700,1098,2446,2064,2286,2462,2032,2020,2112,1842,1896,1632,1652,2138,2636,2396,2552,2182,2330,2012
1912,1670,2080,2010,1588,2150,1830,1634,1362,1494,1878,2176,2158,1652,1680,1666,1858,1882,1894,1628
1816,1592,1942,1530,1622,1540,1870,2100,1838,1840,1788,1786,1508,1400,1490,1526,1508,1360,1292,1386
1286,1456,1692,1426,1604,1588,1382,1616,1464,1456,1640,1338,1504,1430,1510,1678,1398,1458,1364,1358
1386,1466,1470,1242,1622,1388,1480,1528,1464,1478,1804,1710,1494,1576,1438,1182,1142,1216,1470,1596
1316,1246,1458,1602,1170,1504,1674,1130,1326,1224,1742,1990,1612,1582,1484,1666,1540,1560,1266,1400
1194,990,1298,1206,1166,1528,1252,1432,1484,1484,1540,1252,1630,1658,1384,1694,1534,1168,1146,956
1192,1384,1392,1324,1410,1378,1782,1730,1440,1536,1732,1668,1590,1036,1108,1492,1296,1210,1430,1238
1124,1560,1346,1286,1090,684,856,1016,1298,1366,994,962,1352,1802,1224,1588,1312,1030,940,1134
1360,1076,1230,842,964,864,994,1018,1078,752,750,736,842,530,2168,2162,2636,2300,2144,1912
1636,1896,1784,1522,2374,2166,2572,1950,2172,1988,1752,1860,1732,1264,1464,1512,1798,2156,2214,1778
1716,1550,1546,1498,1790,1434,1622,1814,2172,2036,1488,1906,1886,1738,1632,1594,1642,1534,1638,1728
1674,1472,1622,1404,1208,1540,1472,1558,1080,1338,1588,1336,1840,1590,1430,2010,2104,1994,1822,1888
1588,1410,1348,1616,1912,1714,1938,1938,1870,1816,1610,1826,1388,1360,1542,1796,1536,2082,1482,1578
1842,1320,1780,1536,1768,1308,2036,1594,1808,1500,1532,1226,1608,1344,1592,1914,1554,1462,1258,1452
1440,1226,1402,1450,1432,1084,912,1324,1514,1348,1458,1372,1590,1182,1140,1360,1474,1086,1296,1420
1150,1274,1184,1402,1104,1602,1566,1228,1160,1382,1224,1326,1272,1522,1280,986,1158,1308,1204,1544
1196,948,1162,1168,842,1328,1164,1328,1262,1076,1376,1532,1258,1354,1142,1234,1106,1508,1174,840
1228,1232,1182,1354,1218,1308,1574,1424,982,940,1052,1038,1010,1296,1374,1432,1446,1380,1134,1150
960,1084,1470,1408,1288,882,1420,1240,918,1370,1358,990,1384,1058,876,1362,944,1092,1122,1322
1304,1112,744,988,1276,964,1190,928,978,730,728,1034,1082,1130,1016,1062,782,934,1074,1032
1046,1214,790,1052,854,1154,896,1170,1058,1020,964,906,876,1118,1102,892,774,1248,1072,1094
778,1048,1056,1036,944,1146,986,1008,1118,1076,1098,864,1068,1128,934,848,1222,956,1232,884
1020,988,776,718,752,944,906,832,992,806,698,1012,1018,954,788,1054,1030,1038,796,1268
904,922,794,886,792,972,818,904,1058,1206,1036,982,778,990,1208,794,1108,1056,1176,876
1078,1164,1124,872,614,592,718,1028,904,734,870,792,828,794,642,1114,866,784,726,728
864,1030,628,954,1068,770,726,1214,1216,1526,1284,1146,976,1034,1050,860,1022,1192,1774,1248
1426,1052,1144,864,1008,1578,1372,1130,1258,1176,922,830,1362,1658,1102,1440,1044,1302,1152,1136
872,1176,976,776,1004,1144,1280,1158,934,772,932,692,1018,940,1104,1006,810,784,808,1190
1202,722,998,1100,990,732,934,862,1036,826,1070,840,782,938,1050,1194,830,1192,950,934
864,1106,878,1120,1018,1146,1190,920,814,1092,1022,1164,1216,940,908,774,1024,700,1088,1082
932,682,872,630,910,1148,874,974,1012,764,1084,916,1060,870,932,726,950,1170,1042,1082
1062,1028,728,1108,986,984,946,1014,1138,1304,564,474,744,626,1048,642,776,812,864,790
620,1012,850,1134,778,738,894,714,620,826,682,598,618,638,484,560,588,578,550,564
656,716,860,742,832,794,744,638,618,518,684,738,756,830,1102,920,1008,658,956,978
910,1082,364,516,510,546,672,754,822,844,538,800,696,708,622,430,432,528,812,714
718,544,678,588,466,182,1844,2790,2238,2082,1722,1686,1420,1352,1636,2002,1852,2180,2380,2168
1792,1744,1598,1544,1082,1454,1792,1694,1580,2518,2084,1840,1636,1756,1738,1914,2076,1774,1748,1582
1380,1470,1126,1838,1386,1544,1610,1362,1312,1452,1268,1798,860,1008,1088,1548,1778,976,1096,1346
1204,1668,2188,1962,1872,1396,1828,1520,1058,1442,1760,1476,2052,2066,2026,2090,1622,1596,1716,1766
1650,1870,1328,1566,1196,1434,1632,1422,1202,1308,1228,1318,1398,1390,1268,1286,1210,1336,1566,1252
1518,1196,1624,1490,1356,1916,1674,1486,1240,1492,1474,1124,1106,1572,1040,1142,1154,978,1404,1246
1056,1114,954,1024,1066,970,1268,1110,1116,1604,1230,1510,1400,1348,1330,1242,1236,1460,1296,1360
1568,1478,1340,1480,1452,1028,1302,1126,1444,1330,1018,950,1154,1080,1104,1126,1470,1336,1008,1502
1102,958,680,1106,1034,946,1480,1452,1360,1662,1192,1214,1230,1290,1162,1290,1280,704,998,1284
850,1056,826,760,1000,716,1276,1228,834,1224,858,1144,690,1300,1222,1020,1282,1048,1096,1100
672,996,1012,1074,1014,1004,870,920,880,978,694,1010,1084,932,1064,1112,768,1136,858,1170
1420,842,1162,934,1130,904,1120,1088,1148,882,1280,1034,858,1104,856,1266,966,1038,804,910
1116,996,1158,1134,1022,852,854,786,898,956,924,474,1054,890,772,776,750,1064,1144,704
1152,866,1046,1240,816,826,858,1106,920,916,1146,1426,1152,738,1194,866,1014,734,770,718
752,1036,1300,706,812,1086,854,804,784,1126,794,762,760,792,836,878,986,1364,964,1334
916,1146,928,852,830,784,1446,1808,1586,1358,1248,1002,1028,820,1540,1038,1246,1004,950,948
1398,1358,1134,1064,1232,968,1104,930,1106,834,984,1408,1044,1412,930,788,750,1006,750,800
764,702,654,994,1284,1042,902,1058,834,718,768,1196,918,1132,824,752,1290,1244,1084,992
1000,1064,854,1300,1128,1138,860,532,866,1106,1340,1180,1102,810,854,916,1180,916,844,704
712,806,1276,956,1014,964,756,834,1212,682,1186,946,902,1298,1392,1148,1150,1012,922,1346
946,850,1060,652,602,764,740,884,1128,982,892,842,822,614,694,906,650,760,742,776
598,564,596,714,416,580,534,790,666,704,756,736,614,662,770,978,1020,912,834,920
1010,708,814,494,576,626,636,878,782,862,678,598,750,650,742,628,676,660,644,590
464,564,636,432,412,392,362,308,474,884,918,632,622,532,576,468,768,834,670,596
642,448,660,690,482,536,622,404,392,302,816,754,578,496,762,414,340,768,566,546
724,364,638,438,610,436,508,442,292,746,778,442,676,636,680,560,548,476,598,784
566,744,638,412,546,682,362,818,474,358,614,442,774,544,398,434,688,462,414,404
640,532,758,602,594,820,746,674,602,920,872,534,360,512,624,376,770,522,700,602
754,310,376,294,436,194,244,356,366,440,214,480,326,260,412,320,454,686,396,476
650,636,540,552,318,280,506,486,644,496,760,332,290,654,524,542,220,434,316,276
258,310,264,432,228,524,564,372,390,338,556,666,792,718,346,268,372,678,740,450
374,710,304,258,2402,2502,2084,2042,1728,1492,1410,1386,1528,1784,1918,1872,2856,2202,1922,1708
1492,1490,1388,1690,1924,1642,1966,1774,1254,1460,1504,1372,1666,1774,1444,1424,1300,1068,1384,1630
1142,1524,1286,900,1056,1264,1254,1390,656,890,1148,1070,956,1098,1144,1500,2634,2030,2092,1870
1722,1550,1250,1868,1858,1564,2008,1988,1534,1530,1486,1830,1236,1958,1266,1280,1420,1070,1276,1618
1260,1216,1336,1218,1562,1200,920,1194,1112,1264,1092,1252,1304,2056,1684,1556,1258,1986,1822,1526
1422,1498,1390,1276,1458,1500,1170,1224,1132,1492,1456,1336,1106,1168,1512,1274,1256,1278,1288,1072
1528,1400,1168,770,1014,1078,1340,894,1202,1152,1040,672,740,1096,1160,1118,958,988,794,1038
1818,1316,1592,1322,1106,924,1030,1202,1200,1436,1328,1596,1256,1056,1288,1362,1262,1144,1036,710
672,1218,1008,794,1064,828,1090,1056,1042,754,866,790,880,1392,1420,1204,1130,1354,1214,1112
1074,864,986,1038,982,852,742,942,946,1238,832,1038,932,916,1228,1016,1126,1362,1070,848
1178,1206,1026,984,1104,988,566,808,896,768,966,728,1230,1330,1370,1006,1252,882,1134,784
790,836,658,770,1008,940,1170,784,958,1142,856,944,1006,718,858,954,1026,874,1130,1014
1064,708,814,660,680,852,1004,1068,860,1052,1162,870,1444,1106,630,886,616,954,788,1316
1368,1584,1350,1000,1112,1178,708,934,1454,1680,1034,1088,982,1086,836,1402,1042,808,1024,972
808,1024,1146,1098,1200,824,862,960,762,1316,1336,1210,1220,1124,866,810,1334,1190,864,924
982,942,1190,1266,984,936,704,734,982,770,902,1338,812,754,1122,942,612,844,1168,636
826,760,732,1240,1400,1056,902,928,1304,1152,878,690,744,910,1212,1090,1188,840,910,1176
940,1034,634,1386,794,1306,986,1014,978,682,832,994,824,914,808,1036,710,1094,812,682
800,838,788,566,690,702,592,514,374,560,894,614,968,812,990,832,456,892,880,874
918,874,710,710,678,834,1106,820,704,576,756,940,488,1082,492,666,612,790,550,510
486,366,504,800,624,654,466,508,592,414,974,558,654,572,396,572,506,444,674,444
414,244,792,744,738,526,608,416,700,630,518,670,574,666,478,660,512,410,710,622
626,846,508,522,542,364,810,484,450,836,690,684,624,574,342,656,576,620,736,674
806,622,416,602,490,612,676,504,480,632,532,686,676,662,704,720,590,762,580,342
570,464,360,414,330,312,288,308,428,490,452,420,496,390,674,410,410,548,494,576
670,518,436,502,530,402,368,402,250,282,448,386,292,552,668,496,456,516,602,752
562,570,680,700,428,264,636,576,558,520,392,362,312,408,946,956,672,626,586,638
460,388,514,242,530,330,390,438,362,222,1074,984,806,612,508,474,706,664,460,476
626,460,416,228,670,822,530,570,614,600,312,388,378,778,828,780,664,540,460,552
692,452,620,430,474,856,696,734,676,694,354,886,738,682,642,540,376,420,454,434
334,382,350,324,344,314,676,626,404,598,400,710,630,584,512,638,276,560,316,318
460,454,336,544,700,444,702,652,508,694,706,72,170,88,88,178,144,88,472,266
492,522,2766,3044,2424,1844,1724,1928,1402,1696,1840,2074,1916,2000,1752,1344,1300,1388,1174,1184
1438,1434,1212,1418,1378,1252,1358,1244,1650,1468,1590,1016,1130,988,1132,1166,1198,1272,966,800
900,1000,960,552,814,956,1092,860,1258,1316,3308,2220,2014,1856,1864,1952,2154,1678,1798,2154
1598,1926,1948,1746,2026,1744,1848,1388,1498,1800,1444,1708,1552,1284,1202,1182,1216,1182,1372,1430
1222,1530,1710,1288,1048,1360,1438,1330,1864,1002,968,1194,948,1088,1180,958,792,1086,738,986
1058,1024,1082,1042,920,1152,1216,838,1164,694,716,848,940,1072,868,1402,434,928,614,766
942,838,1660,1580,1260,1678,1460,1106,1242,1034,1250,1354,1112,1118,1268,1234,1184,1060,1038,1130
958,1052,1156,1062,886,932,862,846,1212,676,1084,820,1018,764,886,1004,1000,954,858,702
786,984,804,1084,766,700,800,770,1074,936,1136,756,816,882,678,812,764,712,658,844
1172,718,680,752,850,650,1360,970,1210,1602,1610,1284,858,1334,1228,1372,1116,972,1052,926
1090,1276,806,974,1028,860,738,880,912,1098,656,824,1032,638,810,718,670,532,824,1050
730,712,538,1774,1438,1452,1298,1438,1168,902,974,1732,1380,1386,1350,1200,1066,1156,1282,1012
1124,964,978,952,1180,1050,830,1104,1062,892,888,912,1110,1166,810,898,652,596,844,672
636,600,964,790,854,644,608,686,1260,764,980,876,800,886,584,638,686,1484,1182,1328
1370,1154,1308,930,1310,1012,918,940,1168,952,1088,1008,1312,1124,1136,1154,1140,1264,918,920
668,732,1050,780,738,526,614,960,882,1076,1092,862,746,996,666,876,600,732,1102,744
934,886,798,944,792,612,810,630,674,466,792,1014,756,782,994,852,736,588,648,518
492,716,824,658,716,548,686,716,816,772,538,704,676,486,480,584,418,596,466,482
462,462,408,450,586,402,584,392,426,302,314,312,354,482,532,480,518,406,656,404
706,586,722,696,546,638,662,1108,828,644,742,658,542,676,1036,626,682,560,272,544
486,318,488,460,388,320,406,456,424,542,652,576,402,386,468,612,318,674,456,456
482,516,764,408,426,518,652,360,570,508,436,588,542,766,204,594,610,330,1116,604
616,532,482,480,406,1234,824,796,736,672,668,634,744,552,470,576,316,330,306,626
638,576,492,666,254,276,332,296,448,210,252,706,552,508,564,446,320,962,818,798
780,998,460,802,590,474,538,846,828,900,730,558,548,670,552,510,400,558,656,384
466,486,370,488,636,498,390,468,514,516,528,548,644,306,368,458,754,798,468,768
216,218,188,216,240,460,296,1088,908,656,640,468,472,414,670,614,544,658,568,384
550,412,344,352,380,172,780,502,574,578,592,476,574,454,382,390,176,550,438,290
148,992,830,860,1034,768,678,752,606,608,658,466,740,606,576,532,854,770,606,378
382,418,476,452,682,610,602,606,630,486,504,466,352,204,284,332,254,434,262,148
3362,2732,2692,2494,2388,1876,1800,1740,1974,2140,2004,2300,2066,1876,1620,1746,1364,1638,1522,1702
1428,1402,1490,980,1316,1406,1300,1204,1310,1320,1080,1208,1206,1192,1156,834,1044,1196,1220,1010
1136,1300,1088,1036,1618,1958,1636,1286,1680,1094,1318,1034,1602,1468,1352,1336,1430,1006,1390,902
1320,1190,1434,1162,1244,1088,1142,1430,932,1432,1228,940,1162,1116,970,980,844,910,1204,1182
652,1098,870,1148,1170,872,874,1004,1100,1008,926,726,1224,762,660,920,830,974,636,826
800,838,870,614,820,858,990,734,1844,1688,1696,1606,1456,1204,1020,1308,1524,1308,1178,1172
1134,996,1166,1328,1354,1414,1088,1268,1274,1408,1162,1330,1630,1256,1172,910,908,722,1008,1016
850,900,1026,1088,876,866,1010,1076,946,820,904,654,664,720,808,646,900,804,744,658
804,842,762,808,676,940,984,572,940,886,1110,774,1172,940,626,846,814,822,906,780
920,886,988,864,866,544,452,656,620,646,748,418,1566,1718,1800,1454,1494,1042,1080,1218
1192,1644,1210,1106,784,1190,1268,966,1056,1124,1000,1494,1514,934,1336,898,894,944,994,964
632,940,870,1092,1028,868,1162,1092,1014,1144,572,792,928,570,816,734,850,552,666,736
966,636,910,578,1272,678,982,930,1052,1448,770,1072,512,876,964,756,692,704,598,604
672,756,852,1074,880,1014,756,1208,1020,910,1294,1048,922,804,742,924,1120,546,506,750
648,384,994,1044,1188,762,750,808,656,924,740,688,586,628,644,804,820,616,698,860
702,782,650,550,632,486,346,406,750,480,502,654,534,474,440,358,606,406,650,394
548,514,478,366,314,482,668,462,734,364,592,498,626,500,428,600,544,322,326,408
574,376,462,734,522,624,762,600,518,658,370,298,378,376,532,558,392,898,600,950
470,554,412,502,1030,1034,906,684,822,766,586,1052,1070,570,714,612,686,714,830,654
670,536,362,656,714,394,470,496,596,502,446,478,472,746,404,474,482,306,632,678
290,494,458,330,646,384,658,458,708,606,360,566,512,316,700,426,554,640,568,694
648,444,400,660,342,658,614,1028,458,198,340,172,464,492,1234,1240,836,956,698,702
768,408,810,468,598,712,688,574,624,442,688,560,610,560,588,698,596,426,462,624
226,626,430,646,590,496,684,602,316,452,396,696,592,752,602,778,458,506,820,548
716,776,542,398,182,520,378,386,1254,1102,1100,1130,828,800,614,856,716,684,548,564
518,478,286,306,408,448,346,416,268,194,242,376,680,620,592,832,514,148,512,586
1086,720,406,496,1046,746,404,426,450,454,3200,3104,2332,2338,1980,1854,1496,2142,1724,1810
2824,2478,2482,1940,2090,1954,1626,1404,1800,2214,2196,1632,1804,1820,2006,1562,1878,1562,1114,1566
1382,1478,1344,1356,1318,1638,1156,1206,1180,1172,1846,1804,1480,1288,1482,1462,1006,1248,1438,1566
1464,1430,1400,1270,1178,1346,866,1314,1020,1094,970,1060,1094,1076,1140,1006,1046,1170,1494,1060
1540,1462,1156,1450,1136,1430,1444,1154,1034,1242,1252,972,1040,1258,900,1016,1200,1054,1052,1074
1112,946,966,770,1150,1132,824,978,878,706,690,996,912,738,944,1062,706,902,652,846
672,444,806,738,628,406,736,612,606,800,808,912,832,652,746,782,936,666,792,658
760,796,666,702,536,800,628,970,748,704,430,566,478,622,866,436,406,682,660,402
562,478,632,464,558,624,564,544,396,302,464,576,394,570,2000,1376,1756,1254,1078,1024
1126,1416,1666,1278,1088,1068,1162,1380,894,646,812,1244,982,1272,848,1174,1510,1338,1304,1178
1236,1198,912,1052,1214,1114,884,1456,980,928,1254,986,962,1036,1256,1074,1062,856,1370,860
870,956,1090,1090,846,780,1020,688,1028,722,1014,566,684,688,616,460,708,374,600,772
636,652,528,542,452,884,1032,958,566,774,632,526,776,770,638,688,572,748,446,690
748,628,818,492,984,752,540,582,836,922,610,868,658,870,934,682,824,602,760,506
622,282,452,654,336,734,528,690,440,642,738,428,206,212,246,236,292,220,334,242
248,434,178,490,838,584,870,476,862,772,1218,698,654,606,770,454,1198,752,782,828
740,504,534,488,522,356,1058,922,590,788,686,558,634,620,898,1082,746,756,396,368
946,326,456,476,762,806,868,322,200,302,114,352,358,424,658,736,734,520,892,394
374,272,1366,744,718,784,546,478,746,772,636,630,616,440,286,430,1032,896,1124,1032
786,722,664,824,480,624,652,940,566,422,540,734,384,372,488,240,242,644,752,750
322,434,542,1084,1076,974,904,820,574,640,646,570,760,530,520,572,568,662,748,670
496,670,568,800,816,432,320,288,384,718,760,380,486,946,1016,970,676,752,870,1082
806,874,818,784,768,534,760,684,384,498,390,432,396,684,686,3690,2936,2576,2486,2118
1990,1848,1758,1652,1730,2114,1792,1614,1460,1632,1552,1384,1324,1864,1682,1582,1402,1528,1302,1356
1394,1260,1336,1264,1148,1198,1358,1156,1008,1068,880,1066,2044,1826,1752,1462,1630,1276,1324,1338
1544,1746,1310,1822,986,1604,1450,1006,1230,1144,1250,1172,1422,858,992,880,1154,1144,1146,1128
1100,1136,928,898,786,780,698,884,810,870,976,1062,1032,768,806,974,688,704,726,2100
1516,1370,1552,1310,1088,1240,1448,1596,1416,1184,1174,1208,1512,1198,956,1010,1232,1062,1172,1120
1052,1196,1122,1070,1168,784,970,676,970,718,832,778,1196,984,952,1028,766,684,1104,1270
1234,1198,1138,980,990,962,898,914,986,788,874,944,808,902,700,602,1120,974,1216,674
890,766,750,792,996,642,922,520,976,536,710,666,800,1132,554,472,542,592,628,636
516,422,386,402,680,694,522,612,600,498,460,770,414,792,702,408,708,374,680,264
594,370,410,574,672,764,676,714,596,602,698,550,398,416,1148,1000,996,758,752,692
1038,714,736,638,772,718,844,940,768,604,656,524,706,548,488,570,600,406,680,732
580,668,484,620,662,708,554,652,574,770,406,640,724,714,552,710,692,378,290,350
306,460,376,1172,720,598,624,652,530,816,1266,800,848,702,548,580,638,602,712,556
768,276,420,444,772,564,562,742,558,488,546,892,560,670,728,804,436,882,258,640
232,448,478,1012,1014,1020,922,656,618,538,710,518,856,566,528,848,700,696,888,626
504,908,556,726,764,602,708,628,912,300,404,488,560,1006,664,624,696,682,1032,1132
896,700,856,450,376,406,278,462,722,864,476,794,794,452,462,1032,1012,1084,810,846
608,646,822,878,732,730,642,402,836,568,988,770,822,836,760,858,650,822,870,814
556,3232,3756,2630,2662,2066,2054,1610,1730,1480,2284,2084,1750,1694,1490,1320,1524,1316,1528,2040
1528,1636,1224,1518,1516,1368,1200,1156,1174,1204,1332,1008,994,868,2224,1736,1728,1324,1404,1324
1430,1732,1882,1660,1366,1418,1466,1480,1230,1152,1112,1158,1018,1070,988,1208,1572,1034,1126,1054
1084,962,840,960,928,904,728,1194,886,1052,800,726,516,1590,992,1028,1012,1056,952,812
1028,1064,908,1178,944,968,812,932,810,728,834,796,638,834,594,848,772,712,596,698
738,636,608,536,668,544,536,604,814,660,962,552,658,588,574,710,614,612,494,402
1272,1012,870,1074,1102,768,860,1028,1004,1080,914,936,800,768,768,804,588,686,770,892
584,622,602,578,584,470,580,684,720,772,806,724,692,570,660,518,466,280,372,462
330,366,380,176,982,936,1054,808,728,644,792,1126,866,976,956,738,738,754,538,842
718,604,716,618,702,620,594,684,888,734,712,604,718,486,306,406,418,420,348,288
508,316,1114,784,896,720,656,970,1054,626,868,884,800,810,760,670,562,768,612,856
744,760,686,744,792,382,482,400,388,398,318,1032,870,718,660,488,1316,1138,896,766
730,960,702,662,512,850,740,678,544,428,398,450,502,1080,882,684,708,846,702,780
646,866,766,600,1004,828,504,404,982,1088,1038,1160,758,874,810,482,478,824,526,1154
972,1000,1030,962,900,650,1214,986,988,950,752
```

All rows had zero improving joins.

---

## Source: [three-leaf-quadratic-parameter-obstruction.md](three-leaf-quadratic-parameter-obstruction.md)

Source blob: `985cad33b3d896ae6bf5d31611ba6842e8230229`.

# A quadratic-parameter obstruction for the dense three-leaf collapse pattern
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact obstruction for a restricted polynomial ansatz. No unrestricted finiteness or external priority claim.

## Result
In the dense star-core price-one construction, consider the six-candidate choice n=2d+1 with exactly three leaves. Suppose their remainders in the class quotient identity are (0,0,R), where 1≤R≤6 (the last core remainder is zero). This includes the verified d=1415 witness with R=5.

There is no nonconstant rational-polynomial parameterization of this pattern in which d has degree at most two and all three leaf diagonals are rational polynomials in the same parameter, satisfying admissibility at infinitely many parameter values with d unbounded. This does **not** exclude polynomial degree three or higher, rational-function parameterizations, recurrence families, other remainder patterns, or infinite integer solutions without a polynomial description.

## 1. Exact divisor equations
Put t=d+1, M=t(2t−3)=dn−1, and let a,b be the two zero-remainder leaf diagonals. As each divides M and they are coprime, ab divides M. Both exceed d, so ab≥(d+1)^2>M/2, hence
\[
ab=M.
\]
Let e be the remaining leaf diagonal, with remainder R, and define K=(M+R)/e. The three quotient values are n−b, n−a, n−K. With final core quotient two, the price-one identity becomes
\[
a+b+K=4t,\qquad Ke=M+R.
\tag{1}
\]
All a,b,e lie strictly between d and 2d. Thus all have the same degree as t under a polynomial parameterization with d unbounded, and so does K because Ke has degree 2deg t. These identities hold as polynomials if they hold at infinitely many distinct parameter values.

R=1 is impossible for any admissible integer instance of this particular pattern, since e divides dn and gcd(e,d)=1 imply e divides n=2d+1. The integer n is odd and greater than 2d; every proper divisor is at most n/3<d for d≥2. No e strictly between d and 2d exists.

For R≥2, the polynomial 2t²−3t+R is irreducible over the reals as a polynomial in t because its discriminant 9−8R is negative. We show that even quadratic composition cannot give this particular factor structure with rational coefficients.

## 2. Linear and whole-factor cases
If t is degree one, the degree-one a,b are proportional to the two factors t,2t−3 (in either order). Then K=4t−a−b is affine in t with nonzero linear coefficient and must divide 2t²−3t+R. This contradicts the preceding irreducibility.

If t is quadratic and one of a,b is proportional to t or 2t−3, the same argument applies: K is affine in t, and substitution into the division algorithm shows that a nonzero constant remainder cannot be divisible by the nonconstant K. In particular, if either t or 2t−3 is irreducible over Q in the parameter, a,b must be in this whole-factor case, since each has degree two and ab equals their product.

The only remaining possibility is that both quadratics split into rational linear factors and a,b cross these factors.

## 3. Cross-factor quadratic case
Translate the parameter by a rational constant to center t and write
\[
 t=\alpha(u^2-A^2),\qquad2t-3=2\alpha(u^2-B^2),
 \qquad2\alpha(B^2-A^2)=3.
\]
Here α>0 because d is positive and unbounded, and A,B are rational (signed roots) with B²>A². Up to exchanging a,b, their cross-factor decomposition is
\[
a=r\alpha(u-A)(u-B),\qquad
b=\frac2r\alpha(u+A)(u+B).
\]
Admissibility for arbitrarily large |u| implies 1≤r≤2. Put
\[
s=r+2/r,\quad z=r-2/r,\quad H=4-s>0.
\]
Using (1),
\[
K(u)/\alpha=H u^2+z(A+B)u-4A^2-sAB.
\tag{2}
\]
Since r is rational, z≠0 (otherwise r²=2). Also A+B≠0 because B²>A². The linear coefficient in (2) is nonzero. The constant coefficient is nonzero because K divides the even polynomial M+R, whose value at u=0 is 2α²A²B²+R>0. Therefore K(u) and K(−u) are coprime: any common root must be zero by subtracting the polynomials, but zero is not a root. Since M+R is even of degree four and divisible by both degree-two polynomials, it is exactly
\[
M+R=\frac2{H^2}K(u)K(-u).
\tag{3}
\]
If A=0, K has zero constant coefficient, already ruled out. Hence w=B/A is defined and w²>1.

Divide (3) by 2α² and compare quadratic coefficients using (2). This yields
\[
-2(4+sw)H-z^2(1+w)^2+(1+w^2)H^2=0.
\]
Because z²=s²−8 and H=4−s, the left side factors as
\[
-8(w+1)((s-3)w+1).
\]
Since w≠−1, let τ=3−s; then w=1/τ. The leading-ratio interval 1≤r≤2 gives τ≥0, and the identity forces τ>0.

Comparing constant coefficients in (3) and using 2α(B²−A²)=3 gives
\[
\frac{(4+sw)^2}{H^2}=w^2+\frac{2R}9(w^2-1)^2.
\]
With s=3−τ, H=1+τ and w=1/τ, the left side is 9w². Consequently the necessary equation is
\[
\boxed{R=\frac{36\tau^2}{(1-\tau^2)^2},\qquad
\tau=3-r-2/r.}
\tag{4}
\]
Since τ is rational, R is a rational square. Among integers 1,...,6 only 1 and 4 are squares. If R=1 or 4, (4) requires \(\sqrt R\,\tau^2+6\tau-\sqrt R=0\); its discriminant 36+4R is 40 or 52, neither a rational square. This is impossible.

In fact for the admissible leading-ratio interval, s≥2√2, so 0<τ≤3−2√2<1/5. Then the right side of (4) is strictly below 25/16<2. Thus the R=5 witness, and indeed any R≥2, cannot satisfy this cross-factor coefficient identity even with a real leading ratio obeying the same nondegenerate factorization assumptions. The rational proof above handles all cases required for our polynomial ansatz.

## 4. Exact identity replay
The following short symbolic check verifies the factored coefficient identity, the constant-coefficient simplification, and the square obstruction. It does not substitute sampling for the algebraic proof.
```python
import sympy as S
s,w,tau=S.symbols("s w tau")
H=4-s
P=-2*(4+s*w)*H-(s*s-8)*(1+w)**2+(1+w*w)*H*H
assert S.expand(P+8*(w+1)*((s-3)*w+1))==0
constant=S.factor((((4+s*w)/H)**2).subs({s:3-tau,w:1/tau}))
assert S.simplify(constant-9/tau**2)==0
for R in range(1,7):
    if S.sqrt(R).is_Rational:
        assert not S.sqrt(36+4*R).is_Rational
# Exact finite witness remains valid; no contradiction to theorem.
d=1415;n=2*d+1;a,b,e=1656,2419,2521;R=5
t=d+1;M=t*(2*t-3);K=4*t-a-b
assert a*b==M and K*e==M+R
print("PASS coefficient identities, rational discriminants, finite witness")
```

## RIP-13 continuation
The evidence gate for unbounded primitive gap with eventual collapse remains an explicit infinite admissible integer family, or an obstruction not limited to a low-degree polynomial description. The next executable action is to inspect the exact divisor system (1) for higher-degree polynomial factors or recurrence-preserving integer transformations, beginning with the known d=1415 witness.

Can the integer equations ab=t(2t−3), (4t−a−b)e=t(2t−3)+5 admit an admissibility-preserving unbounded recurrence despite the quadratic-polynomial obstruction?

---

## Source: [three-leaf-divisor-separation-obstruction.md](three-leaf-divisor-separation-obstruction.md)

Source blob: `12633b41beaea6e3c0e69ff193e525a69ed0cd2e`.

# Quantized separation of the three-leaf collapse divisors
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact necessary separation laws for unbounded integer solutions, without assuming polynomial parameterizations.

## Result
In the three-leaf n=2d+1 price-one pattern with remainders (0,0,R;0), 1≤R≤6, write t=d+1, M=t(2t−3), a,b for the zero-remainder leaf diagonals and e for the third diagonal. The exact divisor equations are
\[
 ab=M,\qquad K=4t-a-b,\qquad Ke=M+R,
\tag{1}
\]
and admissibility requires t−1<a,b,e<2t−2.

For any sequence of admissible integer solutions with t→∞, the following necessary conditions hold:
\[
 \liminf\frac{(a-b)^2}{t}\ge 40\sqrt2-56>0,
\qquad
 \liminf\frac{e-a}{t^{1/3}}\ge1,
\qquad
 \liminf\frac{e-b}{t^{1/3}}\ge1.
\tag{2}
\]
In fact every finite subsequential limit of the first ratio belongs to
\[
 \{24+H(4-2\sqrt2): H\in\mathbb Z,\ H\ge-20\},
\]
and every finite subsequential limit of either of the last two ratios belongs to \(\{m^{2/3}:m=1,2,\ldots\}\). These are restrictions on a potential infinite sequence, not an existence theorem or a finite upper bound. They are independent of the previous degree-two polynomial obstruction.

## 1. Separation of the zero-remainder diagonals
Put s=a+b and h=a−b. From (1),
\[
s^2=h^2+4M=8t^2-12t+h^2.
\]
The identity
\[
(4t-s)(t+s/4)=4t^2-s^2/4=2t^2+3t-h^2/4
\]
and Ke=M+R imply
\[
H:=4e-4t-s=\frac{-24t+4R+h^2}{4t-s}\in\mathbb Z.
\tag{3}
\]
Consider any subsequence on which h²/t has a finite limit L≥0. Then s/t→2√2. Since R is bounded, (3) converges to
\[
H\longrightarrow\frac{L-24}{4-2\sqrt2}.
\]
A convergent integer sequence is eventually constant; thus some integer H satisfies L=24+H(4−2√2). Nonnegativity gives H≥ceil(−24/(4−2√2))=−20. The smallest possible finite L is therefore 24−20(4−2√2)=40√2−56>0.

An infinite liminf trivially obeys the inequality; a finite liminf can be realized by a convergent subsequence. This proves the first separation law and its stronger quantization claim.

## 2. Separation of the final diagonal from either zero-remainder diagonal
By symmetry it suffices to compare e with a. Define
\[
 h=e-a,\quad j=b-K,\quad A=2t-a,\quad B=b-t.
\]
Admissibility gives A≥3, 0≤B<t. The equations (1) become
\[
 j=2B-A,\quad (j+3)t=AB,\quad hK-aj=R.
\tag{4}
\]
In particular j≥−3, and
\[
A(A+j)=2(j+3)t.
\tag{5}
\]
Since e≤2t−3, K=(M+R)/e>t. Then h=(R+aj)/K>−6 using j≥−3 and a<2t. Thus the ratio h/t^{1/3} cannot have a negative finite limit or tend to minus infinity.

Consider a subsequence with finite limit L of h/t^{1/3}. Necessarily L≥0, and e/t−a/t→0. Along any convergent subsequence of the bounded ratios a/t,b/t, write their limits as α,β in [1,2]. Equations (1) and e/t→α give
\[
 \alpha\beta=2,\qquad \alpha(4-\alpha-\beta)=2.
\]
Hence (α−2)²=0, so α=2, β=1. This unique possible pair proves convergence a/t→2,b/t→1, and K/t→1 along the original subsequence.

From (4) it follows that j/t^{1/3}→L/2. Equation (5), after division by t^{4/3}, gives A/t^{2/3}→√L. Indeed A is the positive root of the quadratic, and j/t^{2/3}→0. Now use the exact integer identity
\[
 h-2j=\frac{R-j(2A-j)}{K}\in\mathbb Z,
\tag{6}
\]
which follows from hK−aj=R and 2K−a=3A−2B=2A−j. Its right side converges to −L^{3/2}. Accordingly L^{3/2} must be a nonnegative integer.

It cannot be zero. If L=0, then (6) is eventually zero, giving R=j(2A−j). But (j+3)t=AB with B<t implies j+3<A (since A>0), so 2A−j>A+3>0. Therefore R>0 forces j≥1, and the bounded positive integer R forces A,j both bounded. Then B=(A+j)/2 is bounded, whereas (j+3)t=AB with j+3≥4 would force t bounded, contradiction.

Thus every finite limit L equals m^{2/3} for a positive integer m, necessarily L≥1. An infinite positive liminf also obeys the bound. This proves the second inequality in (2), and exchanging a,b proves the third.

In particular no unbounded family can keep |a−b| bounded, or have a−b=o(√t); nor can either e−a or e−b be bounded, or o(t^{1/3}). The final diagonal eventually exceeds both other diagonals on every unbounded admissible sequence.

## 3. Algebraic identity verification
The exact identities used above can be verified symbolically, independently of any limiting approximations. The known finite witness is also tested. This is a proof by deterministic algebra and integer-limit discreteness, not a fitted asymptotic simulation.

```python
import sympy as S
t,s,h,R=S.symbols("t s h R")
M=t*(2*t-3)
assert S.expand((4*t-s)*(t+s/4)-(4*t*t-s*s/4))==0
assert S.simplify(S.expand(4*(M+R-(4*t-s)*(t+s/4))).subs(s**2,h*h+4*M)
                  -(-24*t+4*R+h*h))==0
A,B,j=S.symbols("A B j")
a=2*t-A;b=t+B;K=4*t-a-b
assert S.expand((a*b-M)-((2*B-A+3)*t-A*B))==0
assert S.expand(b-K-(2*B-A))==0
assert S.expand((2*K-a)-(2*A-j)).subs(j,2*B-A)==0
assert S.expand(A*(A+j)-2*A*B).subs(j,2*B-A).expand()==0
assert S.ceiling(-24/(4-2*S.sqrt(2)))==-20
assert S.simplify(40*S.sqrt(2)-56)>0
# Known finite solution, with exact integer identities.
t=1416;a,b,e=1656,2419,2521;R=5
M=t*(2*t-3);K=4*t-a-b;h=e-a;j=b-K;A=2*t-a;B=b-t
assert a*b==M and K*e==M+R
assert (j+3)*t==A*B and A*(A+j)==2*(j+3)*t
assert (h-2*j)*K==R-j*(2*A-j)
assert (4*e-4*t-a-b)*K==-24*t+4*R+(a-b)**2
print("PASS exact separation identities and finite witness")
```

## RIP-13 continuation
Evidence gate: construct an unbounded admissible sequence satisfying the exact divisor identities and these quantized separation laws, or prove that the remaining allowed separation regimes cannot occur. Next executable action: eliminate h² between (3) and s²=h²+4M to obtain a Pell-type equation for fixed integer H; test whether its simultaneous square condition permits infinitely many admissible triples.

Can the fixed-H Pell-type equation forced by the zero-remainder separation identity coexist with the second exact square condition for infinitely many admissible triples?

---

## Source: [three-leaf-genus-one-fixed-slices.md](three-leaf-genus-one-fixed-slices.md)

Source blob: `6da6fa352ebb6d4aad3d6fc48e6c6c5c29245ff1`.

# Genus-one fixed slices force supercritical divisor separation
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact application of classical Siegel finiteness to the three-leaf dense-collapse divisor system. No unrestricted finiteness or external priority claim.

## Results
In the three-leaf n=2d+1 price-one pattern with remainders (0,0,R;0) and integer 1≤R≤6, put t=d+1 and M=t(2t−3). Let a,b be the zero-remainder diagonals and e the third diagonal. The exact equations are
\[
 ab=M,\qquad K=4t-a-b,\qquad Ke=M+R,
\tag{1}
\]
with t−1<a,b,e<2t−2. Define
\[
H=4e-4t-a-b,\qquad p_a=(e-a)-2(b-K),\qquad
p_b=(e-b)-2(a-K).
\]
For each fixed integer H and each fixed R, only finitely many admissible integer solutions exist. Likewise each fixed integer p_a (or p_b) and fixed R gives only finitely many. This is a qualitative finiteness theorem, not an explicit bound on the finite slices.

Consequently, along any unbounded sequence of admissible solutions in this remainder pattern,
\[
\frac{(a-b)^2}{t}\to+\infty,\qquad
\frac{e-a}{t^{1/3}}\to+\infty,\qquad
\frac{e-b}{t^{1/3}}\to+\infty.
\tag{2}
\]
This strictly strengthens the earlier finite-cluster separation laws. The proof uses genus-one integral point finiteness, not simulations. It does not rule out sequences for which all the slice parameters grow; hence the unrestricted infinite-family question remains open.

## 1. Fixed-H reduction to a squarefree quartic
Let s=a+b and h=a−b. Then the previous exact identities yield
\[
s^2=8t^2-12t+h^2,\qquad H(4t-s)=-24t+4R+h^2.
\tag{3}
\]
For H≠0, substitute Hs=(4H+24)t−h²−4R into the first equation. This gives a quadratic equation A t²+B t+C=0 with
\[
\begin{aligned}
 A&=8(H^2+24H+72),\\
 B&=-4(-3H^2+8HR+2Hh^2+48R+12h^2),\\
 C&=(h^2+4R)^2-H^2h^2.
\end{aligned}
\]
Its discriminant satisfies
\[
 B^2-4AC=16H^2 F_{H,R}(h),
\]
where
\[
F_{H,R}(h)=2h^4+(2H^2+36H+16R+72)h^2+
9H^2-48HR+32R^2-288R.
\tag{4}
\]
As t is integral, (2At+B)²=B²−4AC, so the rational number (2At+B)/(4H) has integral square F_{H,R}(h). A rational square root of an integer must be an integer; thus there is an integral point (h,Y) on Y²=F_{H,R}(h).

When H=0, (3) instead directly gives t=(h²+4R)/24. Substitution shows F_{0,R}(h)=144s², yielding the same quartic with Y=12s integral.

Its quartic discriminant is
\[
512(H^2+24H+72)^2(H^2+12H+16R+18)^2
 (9H^2-48HR+32R^2-288R).
\tag{5}
\]
All factors are nonzero for every integer H and R in 1,...,6. Indeed H²+24H+72=(H+12)²−72 has no integer root. The second factor is (H+6)²+16R−18, positive if R≥2 and never zero if R=1. Finally the discriminant in H of the last factor is 576·2R(R+9). The six values of 2R(R+9) are 20,44,72,104,140,180, none a square. Thus the quadratic has no rational root.

A squarefree quartic in one variable defines a smooth absolutely irreducible affine curve Y²=F(h) whose smooth projective model has genus one: its degree-two map to the h-line branches at four simple roots, and is unramified at infinity. By the classical theorem of Siegel on integral points (reference below), there are finitely many integral (h,Y) for fixed H,R. For H≠0 each h gives at most two choices of t because A≠0; for H=0 t is uniquely determined. The identities then give only finitely many s,a,b,e,K. This proves the first fixed-slice finiteness theorem.

## 2. Fixed-p reduction to another squarefree quartic
It suffices by symmetry to use p=p_a. Put
\[
j=b-K,\quad A=2t-a,\quad B=b-t,\quad h=e-a.
\]
Here the letter A is a small deficit variable, unrelated to the earlier quadratic coefficient. The exact equations from (1) are
\[
 j=2B-A,\qquad A(A+j)=2(j+3)t,\qquad
 pK=R-j(2A-j),\qquad p=h-2j.
\tag{6}
\]
Admissibility implies A≥3, 0≤B<t, j≥−3 and 2A−j>A+3>0.

If p=0, the third equation gives R=j(2A−j). Therefore j≥1 and A,j bounded in terms of R, so B=(A+j)/2 and t=AB/(j+3) are bounded. This slice is finite by elementary algebra.

For p≠0 use K=t+(A−j)/2. Multiply the third equation in (6) by two, then by j+3, and substitute for 2(j+3)t from the second equation. This yields
\[
 p A^2+G_p(j)A-(j+3)(2R+pj+2j^2)=0,
\quad G_p(j)=4j^2+(2p+12)j+3p.
\]
Consequently the integral quantity Y=2pA+G_p(j) satisfies
\[
Y^2=D_{p,R}(j):=G_p(j)^2+4p(j+3)(2R+pj+2j^2).
\tag{7}
\]
The quartic has leading coefficient 16. Its discriminant is 4096 p³ times a degree-seven polynomial Q_R(p). The following table gives the coefficients of its primitive part in descending order, calculated symbolically and checked in the reference replay.

| R | Primitive coefficient vector |
|---|---|
|1| 288, 912, −16667, 29664, 761760, 55296, −9400320, −15482880 |
|2| 288, 528, −20651, −4464, 1167840, −107136, −26155008, −35278848 |
|3| 32, 16, −2723, −4032, 179424, 62208, −5806080, −6635520 |
|4| 288, −240, −28235, −65808, 2102688, 2263680, −89856000, −89137152 |
|5| 288, −624, −31835, −93024, 2631456, 5211648, −141281280, −123863040 |
|6| 32, −112, −3923, −13104, 355680, 1067904, −23224320, −18247680 |

No polynomial in the table has an integer root. For completeness, the elementary integer root theorem restricts every possible root to a positive or negative divisor of the nonzero constant coefficient. Enumerating these divisors gives respectively 240,208,150,224,288,260 positive divisors, and the smallest absolute evaluations across both signs are 55495,4923936,578016,841739,19936331,5679539. These are exact finite integer checks, not numerical root approximations. Therefore for each nonzero integer p the quartic (7) is squarefree.

As above it defines a genus-one curve, so Siegel yields finitely many integral (j,Y) for fixed p,R. Each j permits at most two choices of A from its quadratic. When j≠−3, t is determined by (6). If j=−3, then AB=(j+3)t=0, B=0 and A=3. The third equation of (6) becomes p(t+3)=R+27, determining t since p≠0. Thus there are finitely many admissible integer solutions for fixed p,R, including the exceptional recovery case.

## 3. Supercritical separation follows
Since K=(M+R)/e>t, equation (3) gives H>−24. Along an unbounded sequence of admissible solutions, H must tend to positive infinity, because any bounded interval of H contains finitely many integers and each of their slices is finite (R also takes only six values). Rearranging (3),
\[
 (a-b)^2/t=24+H K/t-4R/t\to+\infty.
\]
This proves the first limit of (2).

To prove the second, recall h=e−a>−6 from hK=R+aj, j≥−3, a<2t and K>t. If h/t^{1/3} did not tend to +∞ along an unbounded sequence, it would have a subsequence converging to a finite L≥0. The exact separation argument can be recalled briefly: e/t−a/t→0, and (1) implies a/t→2, b/t→1, K/t→1. Equation (6) and hK-aj=R give j/t^{1/3}→L/2 and A/t^{2/3}→√L. Consequently
\[
 p=(R-j(2A-j))/K\to-L^{3/2}.
\]
An integral convergent sequence p must eventually be constant. That would produce infinitely many solutions in a fixed p,R slice (select a fixed R from the finite set), contradicting Section 2. Thus the second limit holds; interchange a,b to prove the third.

These results force any surviving infinite family away from both previously quantized separation regimes. They may guide future integer searches; they do not supply a uniform bound across all H,p.

## 4. Exact reference replay
Requires SymPy only for polynomial algebra; the integer root check independently enumerates divisors and uses Horner evaluation. The finiteness implication itself uses the cited theorem.

```python
import sympy as S
from math import isqrt
H,R,h,t,p,j,A=S.symbols("H R h t p j A")
P=S.expand(((4*H+24)*t-h*h-4*R)**2
           -H*H*(8*t*t-12*t+h*h))
a,b,c=[P.coeff(t,i) for i in (2,1,0)]
F=2*h**4+(2*H**2+36*H+16*R+72)*h*h+9*H**2-48*H*R+32*R**2-288*R
assert S.expand(b*b-4*a*c-16*H*H*F)==0
assert S.expand(F.subs(H,0)-144*(8*((h*h+4*R)/24)**2
                            -12*((h*h+4*R)/24)+h*h))==0
disc=512*(H**2+24*H+72)**2*(H**2+12*H+16*R+18)**2*(9*H**2-48*H*R+32*R**2-288*R)
assert S.expand(S.discriminant(F,h)-disc)==0
assert all(isqrt(2*r*(r+9))**2!=2*r*(r+9) for r in range(1,7))
G=4*j*j+(2*p+12)*j+3*p
# Verify elimination before using the discriminant:
eq1=2*(j+3)*t-A*(A+j)
eq2=2*p*t+(p+4*j)*A-(2*R+p*j+2*j*j)
assert S.expand((j+3)*eq2-p*eq1-
    (p*A*A+G*A-(j+3)*(2*R+p*j+2*j*j)))==0
D=S.expand(G*G+4*p*(j+3)*(2*R+p*j+2*j*j))
Q=S.cancel(S.discriminant(D,j)/(4096*p**3))
assert S.Poly(Q,p,R).total_degree()>=7
expected=[(240,55495),(208,4923936),(150,578016),
          (224,841739),(288,19936331),(260,5679539)]
for r in range(1,7):
    poly=S.Poly(Q.subs(R,r),p).primitive()[1]
    coeff=list(map(int,poly.all_coeffs()))
    N=abs(coeff[-1]);assert N>0 and poly.degree()==7
    ds=set()
    for v in range(1,isqrt(N)+1):
        if N%v==0:ds.update([v,N//v])
    def ev(x):
        ans=0
        for k in coeff:ans=ans*x+k
        return ans
    m=min(abs(ev(x)) for v in ds for x in (v,-v))
    assert (len(ds),m)==expected[r-1] and m>0
    print(r,coeff,len(ds),m)
# Finite witnessed solution is compatible with both genus-one equations.
T=1416;aa,bb,ee=1656,2419,2521;rr=5
kk=4*T-aa-bb;hh=aa-bb;HH=4*ee-4*T-aa-bb
jj=bb-kk;AA=2*T-aa;pp=ee-aa-2*jj
assert aa*bb==T*(2*T-3) and kk*ee==T*(2*T-3)+rr
ff=int(F.subs({H:HH,R:rr,h:hh}))
dd=int(D.subs({p:pp,R:rr,j:jj}))
assert ff>=0 and isqrt(ff)**2==ff
assert dd==(2*pp*AA+int(G.subs({p:pp,j:jj})))**2
print("PASS quartic eliminations, squarefreeness, all integer-root tests")
```

**Classical reference:** K. Mahler, “A remark on Siegel's theorem on algebraic curves,” *Mathematika* 2(2) (1955), 116–127, Theorem 1, [DOI 10.1112/S0025579300000759](https://doi.org/10.1112/S0025579300000759). We use only the standard qualitative consequence that a positive-genus affine curve over Q has finitely many integral points. The elimination, nonsingularity checks, exact root census and consequences above are the scoped contribution of this note.

## RIP-13 continuation
Evidence gate: derive an admissible unbounded solution family with growing slice parameters, or a uniform relation that forces at least one slice parameter to remain bounded or otherwise excludes the remaining regime. Next executable action: investigate coupling between H,p_a,p_b, using their linear definitions together with (1) to bound feasible growth and congruence patterns.

Can the coupled exact relations among H, p_a and p_b force a uniform obstruction to their simultaneous divergence in an admissible three-leaf collapse family?

---

## Source: [r8-positive37-one-zero-twentyeight-midpoint-low8-anchored-residues.md](r8-positive37-one-zero-twentyeight-midpoint-low8-anchored-residues.md)

Source blob: `7b028c0baa2fb9dce3d104c6447ddf9684d58ee5`.

# The surviving twenty-eight-midpoint residue branch: singular anchoring, multiplicity constraints and a negative control

**Group 13 collective credit · Working paper · December 24, 2026.** Exact extension-field elimination, finite anchored compatibility census and a concrete residue-level witness; not externally peer reviewed.

[Collection index](README.md) · [Twenty-seven-midpoint block census](r8-positive37-one-zero-twentyseven-midpoint-valuations.md) · [Twenty-eight-midpoint bound](r8-positive37-one-zero-twentyeight-midpoint-valuations.md) · [Mixed full-rank exclusions](r8-positive37-one-zero-twentyeight-midpoint-mixed-full-exclusions.md).

**Theorem (restricted).** At a place above seven of a common real number field containing the defects in the one-zero positive R8 spherical reduction, suppose exactly twenty-eight nodes have midpoint valuation. After the earlier mixed and high-block exclusions, the only remaining size/rank case is eight low nodes of rank six, no high nodes and total residue Gram rank seven. In this case all twenty-eight midpoint weights must be singular. Their residue coordinate/defect types number at most two; if two, their defect residues are opposite. Each type's multiplicity is divisible by seven and its scalar pole aggregate has residue zero. The proof also gives an explicit rank-seven residue-level configuration with eight low nodes and twenty-eight copies of one singular midpoint type, satisfying the full scaled polynomial Gram residue and the leading scalar/low-row pole conditions tested here. Hence these local residue checks do not exclude the remaining case. The exhibited matrix is a **negative control for the sufficiency of these checks**, not a lift to a local field, a real spherical design, or a positive rank-37 representation. The global proved midpoint minimum remains twenty-eight.

## 1. Remaining branch and normalized projection census

We use the preceding local reduction and notation. Let t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1). Scale each low row/column of the ordinary Gram by delta_i=1/sqrt(t_i), leaving middle nodes unchanged, and reduce to R over residue field k of characteristic seven. Low pairings have square 6 and diagonal zero; a low-midpoint pairing has square 6u_i where u_i is the nonzero residue of t_i at that midpoint. Middle vectors have norm one and their distinct pairings satisfy P(c_ij)=−2u_i u_j, P(c)=2c²+2c−1. A midpoint is singular when u_i²=2.

With eight low nodes of rank six, if the total residue rank were just six, the full-low arithmetic classification would apply and force every midpoint nonsingular. This is impossible: the full scaled feature Gram has nonzero diagonal on all 36 nodes (low diagonal one, midpoint diagonal 5+u_i²), whereas the features (quadratic tensor, scaled linear coordinate, defect coordinate) in a six-dimensional ambient space have dimension only 21+6+1=28. Thus total residue rank is seven. The low span L is nondegenerate six-dimensional, with orthogonal unit normal H in the residue extension.

Choose a low basis as in the earlier exact census, of Gram theta A where theta²=6, A over F_7 symmetric diagonal zero and off-diagonal ±1, first row normalized positive by sign switching. The two remaining low nodes constitute a two-clique of the normalized sign-pairing extension graph. There are exactly 1080 switched low basis/extension records (all covered by the previous census and regenerated below). Each midpoint X decomposes as y+aH. Its normalized low projection V=y/sqrt(u_i) has basis coordinates over F_7, V=A^(-1)s, where s in {±1}^6 is normalized first sign +1. It must pair allowed signs to both remaining low nodes. Write r=s^T A^(-1)s. No such candidate can have r=0: it would be an extra isotropic low coordinate vector pairing allowed values to all eight low nodes, giving a rank-six low block of size nine, contrary to the exact maximum eight. The finite census finds exactly eight possible normalized projection patterns for every low configuration. Distinct normalized patterns have distinct projective directions: proportional normalized vectors with all basis pairings ±1 differ only by overall sign, fixed by first-pairing normalization. Any three distinct projective projections are independent if considered in a three-dimensional-or-smaller span as follows: if three projective points belonged to dimension two, choose two independent low pairing functionals restricted to that space (possible since the low span is nondegenerate and full six-dimensional). Their normalized pairings ±1 yield only four sign pairs, or two projective choices up to overall sign. This contradicts three distinct projective directions in dimension two.

A midpoint is therefore of form

    X=omega V+aH,   omega²=u!=0,
    a²+theta*r*omega²=1.

For the full set of eight projections, the homogeneous quadratic tensors of midpoint vectors lie in the span of eight V⊗V tensors, at most six symmetrized H⊗V tensors, and H⊗H, of dimension at most fifteen. The full scaled feature list (quadratic, linear, defect coordinate) thus spans dimension at most 15+7+1=23 on the midpoint nodes. Its Gram on these nodes has nonzero diagonal 5+u_i² for every nonsingular node and zero distinct pairings, as follows from the established scaled K-kernel identity. Therefore not all twenty-eight midpoint nodes can be nonsingular. At least one singular anchor is required.

## 2. Exhaustive anchored type solution over finite extensions

Choose a singular anchor X_0=omega_0 V_0+a_0 H with residue u_0²=2, so u_0=3 or 4 in F_7 and omega_0²=u_0 in F_49. Here a_0²=1−theta r_0 u_0 is nonzero, because theta is not in F_7 and r_0,u_0 are nonzero in F_7. We may choose one orientation root for omega_0 and one for a_0: reflecting the low components of **all** midpoint vectors or reflecting all their normal components preserves every midpoint-middle pairing, norm, signed-residue variable and low-middle squared pairing. These two independent operations can normalize the anchor orientations without losing any candidate configuration under the necessary residue constraints. All 8 anchor projection classes and both u_0 values are examined in each low block record (16 anchors per record).

For another midpoint projection V, r=s^T A^(-1)s, and r_cross=s^T A^(-1)s_0, put

    K=theta*r_cross*omega_0,   B=K²+a_0² theta*r.

Writing its anchor pairing as c=K omega+a_0 a, its distinct-node kernel equation and norm imply

    W(c)=omega²=−P(c)/(2u_0),
    N(c)=c²+B W(c)−a_0²=2K c omega.

If K!=0 and c!=0, solve omega=N(c)/(2Kc); the pairing must satisfy the quartic N(c)²−4K² c² W(c)=0. If K=0, solve N(c)=0 and then omega²=W(c). If c=0, solve N(0)=0 and omega²=W(0), because the division is not allowed. In all cases recover a=(c−K omega)/a_0, require omega!=0, and verify both original equations exactly. These cases explicitly cover the possible zero cross coefficient and zero pairing without division by them. The anchor itself, if repeated, is among the compatible types because singular u_0 makes P(1)=−2u_0².

All quartic/quadratic coefficients lie in F_49. Across the exact low configurations there are 56 distinct parameter quadruples (r_0,r,r_cross,u_0), representing 138240 ordered projection-anchor records. The verifier factors the degree-at-most-four polynomials over F_49 by exhaustive linear roots and exhaustive irreducible quadratic trials; any remaining cubic has no linear root, hence is irreducible. It checks reconstruction from the factors. The K=0 quadratics factor into two linear factors or a degree-two factor. The K!=0 quartics factor only into 1+1+1+1, 1+1+2 or 1+3 degrees; no degree-four factor remains. All square roots required in the K=0/c=0 cases lie in F_(49²), verified by exhaustive square table. Thus every possible type belongs to the common compositum F_(49^6) of the degree-two and degree-three extensions of F_49. The solver uses F_49(theta), theta²=6, a fixed irreducible cubic over it (verified by absence of all 49 roots), and a quadratic root of a nonsquare which remains nonsquare in the odd-degree cubic extension. For cubic factors it finds a root exactly in the degree-three field, then obtains its two other roots by Frobenius and verifies them. Quadratic roots are enumerated in the quadratic field. No limiting or numeric algebraic-root approximation is used. Each final type is checked against the norm and pairing equations, so the finite list is exhaustive for all algebraic residue extensions.

The verifier returns 180 distinct parameter-solution records; the 56 tuple types have 2,3,4 solutions respectively in 8,28,20 cases. Across actual low configurations the total anchored midpoint candidate count is 21 in 4320 anchors, 22 in 8640, and 32 in 4320. It then builds their compatibility graphs by exact midpoint-pairing equations. The anchor is in each graph; every other vertex pairs correctly with it by construction. The only maximal clique patterns containing the anchor, counted by distinct (singular,nonsingular) types, are

    (1,1): 306720;   (1,2): 8640;   (2,0): 77760.

Independent direct graph checks (instead of relying only on maximal clique traversal) establish no compatible edge between a non-anchor singular and a nonsingular vertex, no compatible pair of non-anchor singular vertices, and no nonsingular triangle. Every singular companion of the anchor has the opposite residue sign; among the anchored companion records, 51840 have different normalized projection and 25920 the same. These checks establish all properties used below. Each nonsingular type can occur at most once: repetition would require P(1)=−2u², i.e. u²=2. Thus any 28-midpoint configuration either has a single singular type and at most two nonsingular types, or consists entirely of at most two singular types of opposite residue signs.

## 3. Exclusion of nonsingular companions

Suppose a single singular type X_0 of residue u occupies n_s middle nodes. Write B for the residue of its integral scalar pole aggregate (integrality follows from the scalar mass/defect identities and the fact this is the only singular sign present). On low scaled rows the low-column contributions vanish by their positive coefficient valuations. For the singular class the exact low pole-correction identity from the prior papers gives mass coefficient (B+n_s)c and defect coefficient u(B+3n_s)c, where c is the ordinary scaled pairing residue with X_0 (c²=6u). Each nonsingular node has its regular b coefficient and defect-weighted b coefficient. Consequently if any nonsingular node has a different normalized low projection from the anchor, these vector equations force a contradiction: if one separate projection direction occurs only once, its nonzero scalar b coefficient cannot vanish under separation by the independent projective directions. Any three different normalized directions are independent as in Section 1. If both nonsingular companions share one distinct projection direction, the anchor class separately gives B+n_s=B+3n_s=0, so n_s is a multiple of seven; here n_s is 26, not. If one companion occurs alone on a distinct projection and the other at the anchor projection, the singleton contradiction applies. Thus all nonsingular companions must use the same normalized projection as the anchor.

Let z be the low projection coefficient of a nonsingular node relative to the anchor's low projection, so its defect residue w=u z² by the normalization. Hence z!=0 and z^4!=1. Its regular b residue is b=1/[2(z^4−1)] because u²=2. The exact scalar equations and low-row equations, reduced using the singular correction, now imply

    B+sum b=0,    B+n_s/4+sum z² b=0,
    B+n_s+sum z b=0,    B+3n_s+sum z³ b=0.

Eliminating B and simplifying nonzero denominators gives

    sum 1/(z²+1) = sum z/(z²+1) = −4 n_s,
    sum 1/[(z+1)(z²+1)] = −2 n_s.

For one nonsingular companion, equality of the first two sums gives z=1, impossible. For two companions n_s=26, so the three sums are respectively 1,1,4 in k. Clear denominators and adjoin saturation variable T with T*z_1*(z_1^4−1)*z_2*(z_2^4−1)=1. The resulting ideal over F_7 has exact lexicographic Gröbner basis [1], as checked by the verifier below. This excludes the two-companion case in all extension fields. Thus all 28 midpoint nodes must be singular.

By the anchored compatibility census, they consist of one or two types, the latter with opposite residue signs. If the two projective low directions are distinct, they are independent. The scalar aggregates of the two signs are integral by scalar mass/defect separation. On low rows the reduced equations independently force B_i+n_i=B_i+3n_i=0 for each type by low projective independence and the common residue pairing. Thus every multiplicity n_i is divisible by seven and B_i=0. For a single type the same two equations apply. If both types share a normalized low projection, their low vectors have ratio a with a²=−1. Their low equations are

    B_++n_+ + a(B_-+n_-)=0,
    B_++3n_+ − a(B_-+3n_-)=0,

which yield B_++B_-=−2(n_++n_-)+a(n_-−n_+). The scalar mass equation gives B_++B_-=0 since low coefficients vanish in residue and there are no highs. Here n_++n_-=28 is zero in k, so a(n_-−n_+)=0; both counts are zero modulo seven, and solving the same two low equations gives B_+=B_-=0. This proves the stated multiplicity and aggregate constraints for the two possible types in every case.

## 4. Explicit residue negative control

The following explicit matrix passes the residue rank and scaled polynomial Gram tests, and the leading scalar/low-row pole equations used above. We include it to distinguish this remaining obstacle from the preceding impossibility results.

Use the symmetric F_7 basis matrix

    A=[[0,1,1,1,1,1], [1,0,1,1,1,1], [1,1,0,1,1,6],
       [1,1,1,0,6,1], [1,1,1,6,0,6], [1,1,6,1,6,0]].

Work over F_2401=F_49(zeta) with theta²=6 and zeta²=2+theta (2+theta is nonsquare in F_49). Use metric diag(theta A,1) in dimension seven. The eight low coordinates consist of six basis vectors and the following two low component columns, each with zero normal coordinate:

    (4,6,4,6,6,0), (1,3,1,3,0,1).

Take one singular midpoint residue u=3 with sqrt(u)=2theta, normalized low vector V=(5,5,3,3,2,2), and normal coordinate a=5zeta. Repeat the midpoint X=(2theta V,5zeta) twenty-eight times. The independent witness script verifies that the resulting 36-node residue Gram has rank seven, low norms zero, low pairing squares 6, middle norms one, low-middle pairing squares 6u, and P(c_ij)=−2u² for every distinct middle pair. It also checks the **complete scaled polynomial Gram residue**: with lambda_i=0 low, 1 middle and xi_i=1 low, u middle, the matrix

    R∘R + diag(lambda) R diag(lambda) − (1/2)(lambda²)(lambda²)^T + xi xi^T

is diagonal with low entries one and middle entries zero, exactly the required singular scaled kernel residue. Its rank is eight. The scalar/low leading pole conditions are consistent with a single group of multiplicity 28 and aggregate residue B=0, since 28 vanishes in k and the defect correction count is also zero.

This is a genuine finite residue configuration passing the listed constraints. It is **not** an exhibited local lift: the individual pole coefficients are not constructed, and the higher-order Gram and mass equations are not asserted. Nor is it a real positive spherical design. It explains why the preceding first-order obstruction strategy alone does not give a midpoint bound of twenty-nine here.

## 5. Scope and exact reproduction

The standalone anchored solver below generates the low basis/extension records and parameter tuples, factors their quartics by exact polynomial division and checks factor reconstruction, embeds their quadratic/cubic roots in an explicitly verified finite field and checks roots and original equations, and performs both direct forbidden-subset tests and maximal-clique traversal. The final exact Gröbner consistency check handles the two nonsingular projection case with denominator saturation. An independent, much smaller witness script verifies the explicit residue matrix. This theorem gives necessary constraints and a negative control for these tests; it does not assert existence of a local solution or resolve the unrestricted rank-37 problem. The proven global midpoint lower bound remains twenty-eight.

```python
# Exact exploratory anchored midpoints in common residue field F49^6.
from itertools import product,combinations
from collections import Counter
p=7;n=6
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def inverse(A):
 M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]
params=Counter()
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 cand=[];coords=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  else:mid.append((s,x,r))
 for i,j in combinations(range(len(cand)),2):
  if dot(cand[i],coords[j])not in(1,6):continue
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[i])in(1,6)and dot(s,coords[j])in(1,6)]
  for s0,x0,r0 in M:
   for s,x,r in M:
    for u0 in(3,4):params[r0,r,dot(s,x0),u0]+=1

def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def pa(a,b):
 c=[0]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=ADD[c[i]][x]
 return trim(c)
def pm(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]
 return trim(c)
def ps(a,s):return trim([MUL[x][s]for x in a])
def pe(a,x):
 y=0
 for c in reversed(a):y=ADD[MUL[y][x]][c]
 return y
def div(a,b):
 a=trim(a);q=[0]*max(0,len(a)-len(b)+1)
 while len(a)>=len(b):
  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t
  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]
  a=trim(a)
 return trim(q),a
irreducible_quads=[(a,b,1)for a in range(1,49)for b in range(49)if not any(pe((a,b,1),x)==0 for x in range(49))]
def factor(a):
 a=ps(a,INV[a[-1]]);out=[]
 for x in range(49):
  f=(NEG[x],1)
  while len(a)>1 and pe(a,x)==0:
   q,r=div(a,f);assert not r;a=q;out.append(f)
 if len(a)>4:
  for f in irreducible_quads:
   q,r=div(a,f)
   if not r:out.append(f);a=q;break
 if len(a)>1:out.append(tuple(a))
 return out

# F49^3 irreducible cubic f0 from parameter census.
f0=(8,44,23,1)
assert not any(pe(f0,x)==0 for x in range(49))
Z=(0,0,0);O=(1,0,0)
def kb(x):return(x,0,0)
def ka(x,y):return tuple(ADD[a][b]for a,b in zip(x,y))
def kn(x):return tuple(NEG[a]for a in x)
def ks(x,a):return tuple(MUL[a][b]for b in x)
def km(x,y):
 c=[0]*5
 for i,a in enumerate(x):
  for j,b in enumerate(y):c[i+j]=ADD[c[i+j]][MUL[a][b]]
 for d in range(4,2,-1):
  for i,a in enumerate(f0[:3]):c[d-3+i]=ADD[c[d-3+i]][NEG[MUL[c[d]][a]]]
 return tuple(c[:3])
def kp(x,n):
 y=O
 while n:
  if n&1:y=km(y,x)
  x=km(x,x);n//=2
 return y
def ki(x):
 assert x!=Z;return kp(x,49**3-2)
def ke(f,x):
 y=Z
 for a in reversed(f):y=ka(km(y,x),kb(a))
 return y
# F49^6=K[zeta]/(zeta²-delta), delta nonsquare in F49 remains nonsquare in K.
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
assert kp(kb(delta),(49**3-1)//2)==kb(6)
LZ=(Z,Z);LO=(O,Z)
def lb(x):return(kb(x),Z)
def l2(x):return(kb(x[0]),kb(x[1]))
def l3(x):return(x,Z)
def la(x,y):return(ka(x[0],y[0]),ka(x[1],y[1]))
def ln(x):return(kn(x[0]),kn(x[1]))
def ls(x,a):return(ks(x[0],a),ks(x[1],a))
def lm(x,y):
 a,b=x;c,d=y
 return(ka(km(a,c),ks(km(b,d),delta)),ka(km(a,d),km(b,c)))
def li(x):
 a,b=x;den=ki(ka(km(a,a),kn(ks(km(b,b),delta))))
 return(km(a,den),kn(km(b,den)))
def le(f,x):
 y=LZ
 for a in reversed(f):y=la(lm(y,x),lb(a))
 return y
# E=F49² roots and evaluation.
def ea(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def ev(f,x):
 y=(0,0)
 for a in reversed(f):y=ea(em(y,x),(a,0))
 return y
esq={}
for a in range(49):
 for b in range(49):esq[em((a,b),(a,b))]=(a,b)
from functools import lru_cache
@lru_cache(None)
def roots(f):
 d=len(f)-1
 if d==1:return(lb(MUL[NEG[f[0]]][INV[f[1]]]),)
 if d==2:
  rr=tuple(l2((a,b))for a in range(49)for b in range(49) if ev(f,(a,b))==(0,0));assert len(rr)==2;return rr
 assert d==3
 for a in range(49):
  for b in range(49):
   for c in range(49):
    x=(a,b,c)
    if ke(f,x)==Z:
     y=kp(x,49);z=kp(y,49);rr=tuple(l3(v)for v in(x,y,z));assert len(set(rr))==3 and all(le(f,v)==LZ for v in rr);return rr
 raise AssertionError(f)
@lru_cache(None)
def types(r0,r,rc,u0):
 om0=lb(ROOT[u0]);a0sq=ADD[1][NEG[MUL[MUL[7][r0]][u0]]];assert a0sq
 a0=l2(esq[a0sq,0]);a0i=li(a0);K=MUL[MUL[7][rc]][ROOT[u0]];B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]]
 W=ps([6,2,2],NEG[INV[MUL[2][u0]]]);N=pa([NEG[a0sq],0,1],ps(W,B))
 F=pa(pm(N,N),ps([0,0]+W,NEG[MUL[4][MUL[K][K]]])) if K else N
 fs=factor(F)
 facprod=[1]
 for f in fs:
  facprod=pm(facprod,f)
  assert len(f)<=4
 assert facprod==ps(F,INV[F[-1]])
 cs=set(c for f in fs for c in roots(tuple(f)));out=set()
 for c in cs:
  assert le(F,c)==LZ
  ww=le(W,c)
  if ww==LZ:continue
  if K and c!=LZ:
   om=lm(le(N,c),li(ls(c,MUL[2][K])));oms=[om]
  else:
   assert ww[0][1:]==(0,0)and ww[1][1:]==(0,0);x=l2(esq[(ww[0][0],ww[1][0])]);oms=[x,ln(x)]
  for om in oms:
   if lm(om,om)!=ww:continue
   a=lm(la(c,ln(ls(om,K))),a0i)
   if la(lm(a,a),ls(ww,MUL[7][r]))!=LO:continue
   assert la(ls(lm(c,c),2),la(ls(c,2),lb(6)))==ls(ww,NEG[MUL[2][u0]])
   out.add((om,a,ww))
 return tuple(sorted(out))
all_types={p:types(*p)for p in params}
assert len(params)==56 and len(all_types)==56
assert Counter(map(len,all_types.values()))=={2:8,3:28,4:20}
print('roots factor cache',roots.cache_info(),'type count distribution',Counter(map(len,all_types.values())),flush=True)
print('total distinct param solution records',sum(map(len,all_types.values())),flush=True)
# all candidate types anchor-compatible by exact checks, now pair compatibility.
@lru_cache(None)
def compat(A,B,rc):
 om,a,u=A;om1,a1,u1=B;c=la(ls(lm(om,om1),MUL[7][rc]),lm(a,a1))
 return la(la(ls(lm(c,c),2),la(ls(c,2),lb(6))),ls(lm(u,u1),2))==LZ

def maximal_cliques(adj):
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0
  mask=P&~adj[u]
  while mask:
   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi
   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi
 rec(0,(1<<len(adj))-1,0);return out
stats=Counter();clstats=Counter();structures=Counter();examples={}
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 cand=[];coords=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  else:mid.append((s,x,r))
 for i,j in combinations(range(len(cand)),2):
  if dot(cand[i],coords[j])not in(1,6):continue
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[i])in(1,6)and dot(s,coords[j])in(1,6)]
  for s0,x0,r0 in M:
   for u0 in(3,4):
    # normalize anchor low and normal orientation by independent reflections of midpoint components.
    a0=l2(esq[(ADD[1][NEG[MUL[MUL[7][r0]][u0]]],0)]);anchor=(lb(ROOT[u0]),a0,lb(u0))
    tv=[(s0,x0,anchor)]
    for s,x,r in M:
     for ty in all_types[r0,r,dot(s,x0),u0]:
      if (s,x,ty)==tv[0]:continue
      tv.append((s,x,ty))
    stats[len(tv)]+=1
    adj=[0]*len(tv)
    for a,b in combinations(range(len(tv)),2):
     if compat(tv[a][2],tv[b][2],dot(tv[a][0],tv[b][1])):adj[a]|=1<<b;adj[b]|=1<<a
    sg=[lm(ty[2],ty[2])==lb(2)for s,x,ty in tv]
    assert sg[0]
    # Every candidate other than the anchor is anchor-compatible by the
    # exact solved pair equation; direct forbidden-subset checks independently
    # certify the claimed maximal patterns.
    assert adj[0]==((1<<len(tv))-2)
    SS=[i for i in range(1,len(tv)) if sg[i]];NN=[i for i in range(1,len(tv)) if not sg[i]]
    assert not any(adj[i]>>j&1 for i in SS for j in NN)
    assert not any(adj[i]>>j&1 for i,j in combinations(SS,2))
    assert not any(all(adj[i]>>j&1 for i,j in combinations(tr,2))for tr in combinations(NN,3))
    for i in SS:
     same=tv[i][0]==tv[0][0];opposite=tv[i][2][2]==ln(tv[0][2][2]);identical=tv[i][2][2]==tv[0][2][2]
     assert opposite and not identical
     structures[same,opposite,identical]+=1
    for mask in maximal_cliques(adj):
     if not mask&1:continue
     ss=sum(1 for i in range(len(tv))if mask>>i&1 and sg[i]);nn=mask.bit_count()-ss
     clstats[ss,nn]+=1
     key=(ss,nn)
     if key not in examples:examples[key]=(A,cand[i]if False else None, [tv[z]for z in range(len(tv))if mask>>z&1])
assert stats=={21:4320,22:8640,32:4320}
assert clstats=={(1,1):306720,(1,2):8640,(2,0):77760}
print('candidate count distribution',sorted(stats.items()))
print('anchored clique counts',sorted(clstats.items()))
print('compat cache',compat.cache_info())
assert structures=={(False,True,False):51840,(True,True,False):25920}
print('singular companion structure',sorted(structures.items()))

# Two nonsingular companions in the one-singular-type branch, same projection:
# saturated scalar/low pole equations in F7, valid over all extensions.
import sympy as S
x,y,T=S.symbols('x y T');zs=[x,y];n=26
f=[sum(1/(z*z+1)for z in zs)+4*n,sum(z/(z*z+1)for z in zs)+4*n,
   sum(1/((z+1)*(z*z+1))for z in zs)+2*n,T*S.prod(z*(z**4-1)for z in zs)-1]
G=S.groebner([S.fraction(S.cancel(x))[0]for x in f],T,x,y,modulus=7)
assert list(G)==[1]
print('Two nonsingular low projections: saturated Groebner basis [1].')

```

Exact anchored verification output:

```text
roots factor cache CacheInfo(hits=105, misses=27, maxsize=None, currsize=27) type count distribution Counter({3: 28, 4: 20, 2: 8})
total distinct param solution records 180
candidate count distribution [(21, 4320), (22, 8640), (32, 4320)]
anchored clique counts [((1, 1), 306720), ((1, 2), 8640), ((2, 0), 77760)]
compat cache CacheInfo(hits=5041924, misses=3836, maxsize=None, currsize=3836)
singular companion structure [((False, True, False), 51840), ((True, True, False), 25920)]
Two nonsingular low projections: saturated Groebner basis [1].
```

Independent residue witness:

```python
# Explicit *residue-level negative control*, not a lifted local solution.
# F49 theta^2=6, F2401 zeta^2=(2+theta).
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
assert pow49(9,24)==6
D=9;Z=(0,0);O=(1,0)
def e(x):return(x,0)
def add(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def neg(x):return(NEG[x[0]],NEG[x[1]])
def mul(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[D][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def inv(x):
 a,b=x;t=ADD[MUL[a][a]][NEG[MUL[D][MUL[b][b]]]]
 v=pow49(t,47);return(MUL[a][v],NEG[MUL[b][v]])
def rank(A):
 A=[row[:]for row in A];r=0
 for j in range(len(A[0])):
  i=next((i for i in range(r,len(A))if A[i][j]!=Z),None)
  if i is None:continue
  A[r],A[i]=A[i],A[r];v=inv(A[r][j]);A[r]=[mul(v,x)for x in A[r]]
  for i in range(r+1,len(A)):
   v=A[i][j];A[i]=[add(x,neg(mul(v,y)))for x,y in zip(A[i],A[r])]
  r+=1
 return r
A=[[0,1,1,1,1,1],[1,0,1,1,1,1],[1,1,0,1,1,6],[1,1,1,0,6,1],[1,1,1,6,0,6],[1,1,6,1,6,0]]
B=[[e(7*A[i][j])for j in range(6)]+[Z]for i in range(6)]+[[Z]*6+[O]]
low=[[e(int(i==j))for j in range(6)]+[Z]for i in range(6)]
low += [[e(x)for x in v]+[Z]for v in [(4,6,4,6,6,0),(1,3,1,3,0,1)]]
u=3;V=(5,5,3,3,2,2);omega=e(14);a=(0,5)
X=[mul(omega,e(x))for x in V]+[a]
assert mul(omega,omega)==e(u)
P=low+[X]*28

def inner(x,y):
 z=Z
 for i in range(7):
  for j in range(7):z=add(z,mul(mul(x[i],B[i][j]),y[j]))
 return z
G=[[inner(x,y)for y in P]for x in P]
assert rank(G)==7
for i in range(36):
 assert G[i][i]==(Z if i<8 else O)
 for j in range(i):
  if i<8:assert mul(G[i][j],G[i][j])==e(6)
  elif j<8:assert mul(G[i][j],G[i][j])==e(6*u%7)
  else:assert G[i][j]==O and (-2*u*u)%7==3
# Complete scaled polynomial Gram residue; low diagonal one, all middle zero.
for i in range(36):
 for j in range(36):
  lam_i=int(i>=8);lam_j=int(j>=8);xi_i=1 if i<8 else u;xi_j=1 if j<8 else u
  z=add(mul(G[i][j],G[i][j]),mul(e(lam_i*lam_j),G[i][j]))
  z=add(z,e((-4*lam_i*lam_j+xi_i*xi_j)%7))
  assert z==(O if i==j and i<8 else Z)
# Tested leading scalar/low pole sums for one repeated singular type.
n=28;B0=0
assert (B0+n)%7==0 and (B0+3*n)%7==0 and (B0+pow(4,-1,7)*n)%7==0
print('Explicit residue negative control: low8, repeated singular midpoint28, rank7.')
print('All low/middle squares and complete scaled polynomial Gram residue passed.')
print('Scalar/low leading pole equations allow aggregate residue zero.')
print('This is not a lift or a full positive rank representation.')

```

Exact witness output:

```text
Explicit residue negative control: low8, repeated singular midpoint28, rank7.
All low/middle squares and complete scaled polynomial Gram residue passed.
Scalar/low leading pole equations allow aggregate residue zero.
This is not a lift or a full positive rank representation.
```

---

## Source: [g2-expanded-low-boundary-criterion.md](g2-expanded-low-boundary-criterion.md)

Source blob: `26f9c6d4206e4fabbbb807c0d81ca22af654cdde`.

# Expanded analytic low-boundary criterion in the seven-dimensional G₂ family

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Statement

Use the graph and seven-dimensional capacity family of [the uniform weighted-cycle classification](g2-seven-dimensional-twin-classification-neighborhood.md):

$$w=(a,u,a,v,a,p,x,b,y,q,c,d),\qquad b=(p+q)/2,$$

with all variables nonnegative, $u+v+x+y=2(a+b)$, and $5a+5b+c+d=1$. If

$$0<a\le1/400,\quad 0\le u\le1/20,\quad b\ge11/100,\quad q\ge1/20,$$

there is a fractional half of edge cost strictly less than $1/50$. This provides an additional, substantially wider local criterion transverse to the new low equality segment. It is not a complete proof for the seven-dimensional family; the separate continuous certification tree uses the earlier neighborhood criterion, not this new one.

## Proof

Partition the vertices into five groups in cycle order

$$V=\{3\},\ B=\{7,9\},\ C=\{0,1,10\},\ A=\{5,6,8\},\ D=\{2,4,11\}.$$

Write each group name also for its summed capacity. The actual graph is a subgraph of the complete cycle blow-up $V-B-C-A-D-V$ plus the three extra edges 01,12,04. For any half these additional products are bounded by

$$J=a^2+2au=a(a+2u)\le41/160000.$$

Let the largest independent pair in the weighted cycle have mass $t=2/5+M$. The weighted C5 witness bound proved in the predecessor paper is zero if $t\ge1/2$, and otherwise at most

$$1/50-3M/20-M^2/2.$$

If $t\ge1/2$, lifting its zero-cost quotient witness costs at most $J<1/50$. If $t<1/2$ and $M\ge20J/3$, the quotient margin exceeds $J$ (since $J>0$ and hence $M>0$), so lifting again gives strict cost.

For the remaining case $M<20J/3$, every independent pair mass lies between $2/5-4M$ and $2/5+M$, and every group mass lies between $1/5-2M$ and $1/5+3M$, as established in the predecessor proof. Saturate the independent groups C,D. The residual $r=1/2-C-D$ lies in $[1/10-M,1/10+4M]$. Since $M<20J/3\le41/24000$, take precisely $1/20$ of the residual at vertex 9, and put $r-1/20$ at vertex 7. This is feasible: $q\ge1/20$ and $0\le r-1/20\le1/20+4M<11/100\le b$.

The complete blow-up cost is $Cr$. In the actual graph, vertex 1 does not see 9, and 0 does not see 7. Since C is saturated, these two absent edges save $u/20+a(r-1/20)$ compared with that cost. After the extra-edge bound,

$$\begin{aligned}
C(h)&\le(1/5+3M)(1/10+4M)+J-u/20-a(1/20-M)\\
&=1/50+11M/10+12M^2+J+aM-(a+u)/20\\
&<1/50+\left(25/3+(1600/3)J+(20/3)a\right)J-(a+u)/20\\
&<1/50+(17/2)J-(a+u)/20\\
&\le1/50+17a/800+17u/400-(a+u)/20<1/50.
\end{aligned}$$

The second strict inequality uses $J\le41/160000$ and $a\le1/400$; their substitution makes the parenthesized coefficient at most $1273/150<17/2$. The next line uses $J\le(a+2u)/400$. Finally both coefficients after subtracting $(a+u)/20$ are negative, and $a>0$.

This proves the criterion, including arbitrary admissible allocations of the other variables in the specified region. Together with the previous exact theorem on $a=0$, it certifies a larger relative neighborhood of the low equality segment without any finite-grid assumption or introduced numerical threshold.

## Next falsifiable question

Can a finite collection of quotient-group assignments and explicit missing-edge compensations cover every seven-dimensional capacity outside the two uniform weighted-C5 strata, so that the continuous tree can be replaced by a direct analytic proof? The next evidence should be exact inequalities or rational polyhedral regions covering a specified portion, with any uncovered point retained as a gap. Do not infer a global analytic proof from local criteria or from the computational tree.

---

## Source: [next-denominator-sparse-feasibility.md](next-denominator-sparse-feasibility.md)

Source blob: `4b1db209941053bd1bbe5f48f7968c9e37c789c9`.

# Next-denominator sharp profiles: an exact LOW obstruction and bounded HIGH sparse feasibility search

**Group 13 mathematical research grid — scoped result.** Let d=s−2 correspond to the primitive sharp gap d−1. The previous theorem classified the next least denominator D=d+1 into LOW/HIGH deficit profiles. Here we test whether moving to that denominator can beat the exact two-path modulus achieved at denominator d. No global modulus optimum, no archived target data, no live optimizer. The dense star-core construction with columns on more than two rows is outside scope.

## 1. The two profiles and comparison reference

Set s=D+1=d+2. For a unit a modulo D the forced deficit profiles h, with f=1−h/D, are
~~~text
LOW:  (a, D−a, D−1 ordinary ones),    sum f = d + 1/D.
HIGH: (2, a, D−a, D−2 ordinary ones), sum f = d.
~~~
These are the necessary carry profiles proved in the preceding one-slack note. They are not themselves certificates of a primitive LP residual. We compare against the constructive denominator-d modulus
~~~text
M_d^ref = min_{a unit mod d}
  d(d+a)(d+1)(d+u)(2d−1)^(d−3),   u=−a^(-1) mod d,
~~~
for d≥3, and M_2^ref=18. This is the restricted two-path exact-quotient optimum already proved at denominator d, not a global modulus optimum.

The relation model is a nonnegative full-rank square A of s columns, positive integral x=A f with exact cyclic relation lattice Λ=A Z^s+Zx and distinct nonzero support labels. Primitivity of x means only 0 and x are balanced integer vectors in [0,x]. The rational cover must use primitive atoms, and the configuration-LP dual must lower-bound the price of every nonempty primitive supported balanced multiset. These requirements cannot be inferred merely from a smaller index or positive A^(-T)1.

## 2. LOW: exact determinant obstruction for all two-sparse topologies

**Theorem 1.** In the LOW profile, no full-rank nonnegative relation matrix with at most two nonzeros per column, a primitive residual, and an exact cyclic augmented quotient can beat M_d^ref. This is independent of whether the nonintegral dual price is actually feasible. In fact
~~~text
m ≥ D · min_{a unit mod D}[(D+a)(D+1)(D+u)] · (2D−1)^(D−4),
u=−a^(-1) mod D,
~~~
and this bound is strictly greater than M_d^ref for every d≥2.

**Proof.** The LOW profile is complementary, now at denominator D with D−1 ordinary ones rather than D. Any two f coordinates sum to at least one. The witness argument from the preceding complete functional-topology theorem identifies a diagonal entry D_i>x_i in each distinct row, with at most one weighted off-diagonal column entry W_j into a parent row. Strict row inequalities, integrality, and the explicit inverse-class negative witness prove the same necessary row lower bounds
~~~text
D_i ≥ D + Σ_(j child of i) W_j α_ij,
α_ij=(−h_j h_i^(-1)) mod D ∈{1,…,D−1}.
~~~
That proof used complementarity, least denominator, and primitivity, not integrality of the total cover price. Its weighted-parent nonnegativity check uses the strict witness row inequality, so works without a dual hypothesis. For every prime p|D, each component has nonzero h kernel modulo p and every leaf row is zero; exact cyclic quotient after adjoining x forces the sum of max(1, leaf count) over components to be at most two. Weighted determinant monotonicity and cutting each cycle at an attachment (or any row of a pure cycle) reduce to a weakly smaller unit forest product with at most two leaves. A branching row can be cut further without increasing this product. Thus the same arithmetic lower bound from reconnecting one/two optimal unit paths into a cyclic arrangement applies with parameter D. The optimal complementary cyclic product now has D−1 ordinary numerators, so its adjacent-pair expression has exponent D−2 rather than D−1:
~~~text
P_c,min = min_a (D+a)(D+u)(D+1)(2D−1)^(D−2).
~~~
This follows by the same comparison of separated vs adjacent products; all factors differ only by the number of ordinary-to-ordinary transitions. Cutting two terminal positions costs at most two factors 2D−1 and inserts two D factors, then dividing determinant by D gives the stated lower. For a single path the bound is larger by factor (2D−1)/D.

For d=2 the displayed lower is at least 3·4³/5>18. For d≥3, since a,u≥1, the LOW lower is at least
~~~text
(d+1)(d+2)^3 (2d+1)^(d−3).
~~~
The prior reference is at most its a=1 construction
~~~text
d(d+1)^2 (2d−1)^(d−2).
~~~
Their ratio is greater than one if
~~~text
(d+2)^3 (1+2/(2d−1))^(d−3) > d(d+1)(2d−1).
~~~
Use the first three nonnegative binomial terms (the last zero if d<5) and multiply by (2d−1)^2. The resulting difference is
~~~text
2d^5 + 32d^4 − 35d^3 − 123d^2 + 117d + 248
 = 2t^5 + 62t^4 + 529t^3 + 1830t² + 2700t + 1625,
 t=d−3≥0,
~~~
strictly positive. This proves the claimed strict lower comparison. ∎

Thus LOW cannot improve in the entire two-sparse model. The nonintegral dual value is real and would need separate LP verification for a construction, but it cannot rescue a modulus beaten by this necessary inequality.

## 3. HIGH: exact unit-path/cycle finite model and primitive row obstruction

The HIGH profile has an extra h=2, possibly nonunit when D is even or repeated when a or D−a is 2. The preceding complementary topology theorem does not directly apply: the inverse-class witness can be blocked at the extra 2, and in some profiles distinct witness rows are not forced.

We therefore explicitly restrict the finite search to diagonal-witness nonnegative matrices arranged in disjoint **unit directed path or cycle blocks**, with positive integer diagonal entries v_i. Each row has its diagonal and, if not terminal, a single unit entry in the next column (cyclic closure in cycle blocks). All rows are constrained to give 0<x_i<v_i, not assumed automatically for arbitrary HIGH matrices.

### Why at most two blocks?

Every unit path or cycle block has a cyclic raw quotient of determinant order N_k. For every odd prime p|D, all h coordinates are units modulo p (the possible extra 2 is also a unit), so each block raw quotient has mod-p defect at least one via A h=0 mod p. If D has no odd prime, D=2^j≥4; take p=2. Each block containing a unit numerator has the same defect argument. A block containing only the nonunit extra h=2 would be a singleton with diagonal divisible by D/2, hence also has defect at least one. Thus there is always a prime divisor of D with total defect at least the number of blocks. Adjoining x can reduce it by at most one; exact cyclic quotient requires at most two blocks. This also covers odd D directly, including D=3.

### Necessary row bounds under primitive HIGH residual

At a nonterminal row i let the successor's deficit be h_next. Strict row witness imposes
~~~text
v_i h_i+h_next ≥ 2D,   divisible by D.
~~~
At a terminal replace h_next by zero and the required lower sum by D. For an ordinary row h_i=1 the nonterminal lower diagonal is v_i≥2D−h_next.

For a nonterminal special row with h_i=H≠1,2 (a unit), define j=H^(-1) mod D and α=(−j h_next mod D), in {1,…,D−1}; the successor h=2 cannot give zero because j is a unit and D≥3. Then **primitivity additionally requires v_i≥D+α.**

Indeed choose fractional-class numerators g_k=(−j h_k mod D) except at i replace g_i=D−1 by −1. Ordinary coordinates are at most their f numerators; the complementary special has g=1, at most its f numerator. The extra h=2 coordinate also satisfies g≤D−2: exceeding it would give −2j≡−1 mod D, so 2j≡1 and because j=H^(-1), would force H=2, excluded. Thus the constructed λ=g/D≤f coordinatewise. Every coordinate other than i is positive (even the extra 2 since j unit and D≥3). If v_i≤α the row y_i=(α−v_i)/D is nonnegative, while its predecessor row, if present, contributes a positive diagonal term at least 2/D to offset the one negative unit term −1/D. This works for both path and cycle closure. Other rows are positive. The vector y=Aλ is integral, balanced, nonempty proper, contradiction. Since v_i≡α mod D, strict v_i>α forces v_i≥D+α. ∎

This necessary bound is useful but does not yet resolve h=2 rows in general. In even D, a nonterminal h=2 row is impossible in the unit model unless its successor has even numerator (all other numerators are odd by coprimality), so the solitary extra 2 must be terminal. In odd D there may be one or two h=2 rows; a separate weighted-parent/branch argument would be needed to generalize this witness beyond unit paths/cycles.

## 4. Exact bounded search below the prior modulus

For HIGH D=3,…,10, enumerate every unit path/cycle block template under the stated diagonal-witness and at-most-two-block model:
- every coprime complementary pair (unordered a,D−a), all placements of these two numerators and the extra 2 among ordinary ones;
- one path, one cycle, or each split into two nonempty blocks with path or (length at least two) cycle independently;
- quotient by permutation of entire blocks and cyclic rotations within cycle blocks (path order remains oriented). These are canonical templates, not labeled candidate multiplicities.

For each row solve the strict witness integrality congruence for the smallest allowed integer diagonal ≥2. If no solution exists, discard the template. For terminal, require the least positive integral target at x_i<D_i. Each row's subsequent diagonals form an arithmetic progression of step D/gcd(D,h_i). Since every diagonal is at least two, block determinants (product of diagonals for paths, product plus the signed cycle permutation for cycles) are strictly increasing in each diagonal. Thus a recursive coordinate enumeration with the remaining diagonals at their minima is an exact pruning rule: stop increasing a diagonal as soon as even that minimum-completion index reaches the reference. This exhausts every allowed positive diagonal vector with index strictly below M_d^ref, not just its minimal diagonal vector.

The index is N/D (N the product of block determinants), because x=A f has exact order D modulo Aℤˢ. Each unit path/cycle block's raw quotient is cyclic of its determinant order N_k; signed recurrence labels with terminal label one witness this by the index. Let q_k be the residue of the x part of that block in Z/N_k. With two blocks the augmented quotient is cyclic iff gcd(gcd(N_1,N_2),q_1,q_2)=1: the mod-p defect before adjoining is two exactly at common prime divisors, and it falls to one iff at least one q_k is nonzero at p. This checks exact cyclicity, not just existence of a congruence containing the chosen columns.

For cyclic cases, check primitive residual directly by fractional classes in the exact augmented lattice. If y=Aλ lies in [0,x], choose t=−min λ for a negative minimum; a nonnegative interior row forces max λ≥v_min t (a terminal cannot be negative). At a maximizing row, including possible terminal, max λ≤F(1+1/v_min)+t/v_min for F=max f<1. Hence t≤F/(v_min−1)<1, using v_min≥2. The maximum is less than two; the all-nonnegative case is even simpler. Thus every λ coordinate lies in (−1,2). In each of D fractional classes, enumerate exactly the integer parts −1,0,1 satisfying this interval, and enforce 0≤Aλ≤x along each path or cycle, including its terminal/closing row. The components are independent conditional on the common fractional class. Class zero must admit only zero, class one only f, and every other class must have at least one component infeasible; otherwise a proper balanced subvector exists. This is complete within the model.

If any candidate passed primitivity, the validator would independently check label distinctness/nonzero via exact lattice membership of e_i and e_i−e_j, and solve the rational dual Aᵀz=1. For HIGH, sum f=d is integer, so a strictly positive such dual on a genuine exact distinct-label lattice certifies price≥1 for all nonzero balanced nonnegative vectors. It then gives full LP value d with the stated cover. No candidate reaches this final gate in the bounded undershoot search. For six small cyclic negative cases we still independently reconstruct residue labels, enumerate the entire residue box and verify positive rational covector and price d, including the explicit distinct-label failure example below. This avoids mistaking the positive covector alone for a valid dual when labels collide.

### Results

| D | Canonical templates | Integral strict-row templates | Smaller-min templates | All diagonal candidates smaller than reference | Noncyclic | Cyclic but nonprimitive | Valid primitive sharp |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 26 | 26 | 1 | 1 | 0 | 1 | 0 |
| 4 | 95 | 26 | 3 | 5 | 0 | 5 | 0 |
| 5 | 491 | 491 | 33 | 38 | 17 | 21 | 0 |
| 6 | 273 | 57 | 9 | 45 | 16 | 29 | 0 |
| 7 | 3865 | 3865 | 457 | 1124 | 542 | 582 | 0 |
| 8 | 4420 | 744 | 559 | 29715 | 16587 | 13128 | 0 |
| 9 | 9851 | 9851 | 1285 | 4622 | 3030 | 1592 | 0 |
| 10 | 10110 | 1430 | 628 | 4647 | 3086 | 1561 | 0 |
| **Total** | **29131** | **16490** | **2975** | **40197** | **23278** | **16919** | **0** |

Every one of the 16,919 cyclic failures comes with an exact proper nonempty balanced witness from the bounded class enumeration, directly checked in the original integer box. There are 44 independent augmented-minor cyclicity checks and six direct small residue-box/positive-covector checks. These are finite synthetic counts, not a proof for all denominators or weighted/branching graphs.

Explicit distinct-label negative example at D=4 (d=3):
~~~text
h=(1,1,1,3,2), diagonals=(4,7,5,2,2),
blocks: singleton followed by a four-row unit path,
m=140 < M_3^ref=240,
x=(3,6,4,1,1),    r=(35,120,4,138,1),
proper balanced y=(2,4,3,1,0),
z=(1/4,1/7,6/35,29/70,41/140).
~~~
All labels distinct; cyclic lattice exact by the unit block quotient and augmentation test; z is strictly positive and Aᵀz=1, z·x=3. Since HIGH has sum f=3 integral, every balanced supported nonnegative vector has positive integral price, so this is a valid full dual and L=3. But y is proper balanced, hence I≥2 and it does not attain sharp gap two. The smaller index and positive exact LP dual alone are insufficient.

### Stronger necessary-diagonal control

A separate scan imposes the proved primitive row bound v_i≥D+α on every nonterminal h_i not 1 or 2. Scan all canonical templates through D=12 using the minimum diagonals under this stronger requirement, without needing any cyclic or primitivity filter. All additional diagonal increases increase the index. In D=4,…,12 there is not **even a raw determinant** below the reference; D=3 has the already rejected m15 template. Across these ten denominators there are 96,188 canonical templates and 65,957 integral ones passing local congruences. The minima with the stronger row condition are listed in the supplemental output. This local bound explains much of the earlier negative search. It is not yet an all-parameter inequality for HIGH.

## Next falsifiable question

Can the HIGH profile's exceptional h=2 row permit an undershooting **weighted or branching** sparse relation topology, or can its finite row bound be strengthened enough to prove a denominator-uniform obstruction? The necessary special-row witness above handles every other nonordinary coordinate; h=2 is exceptional because the inverse-class negative witness can push another fractional coordinate above its target, especially if two 2 numerators are present or D is even. Moreover when a=1 one cannot automatically match witnesses bijectively because the extra 2 and numerator D−1 have pair sum exceeding D.

Evidence required: derive an exact all-parameter primitivity obstruction for h=2 or the unmatched-witness alternative, or exhibit a weighted/branched sparse matrix with exact cyclic index below reference, distinct labels, primitive residual and positive full configuration dual. Next executable action: test small weighted rooted/unicyclic HIGH templates filtered by the non-2 inverse-class bounds, then derive a symbolic determinant lower bound including the exceptional row or identify an explicit valid counterexample. This remains open; no global HIGH or next-denominator modulus optimum is claimed.

## Appendix: standalone bounded replay

The first executable script includes the LOW inequality arithmetic control for d=2,…,100, direct HIGH bounded validation and independent small cyclic/box controls. It uses standard Python 3 only. Its output is JSON lines. The second script is the stronger necessary-diagonal finite scan. Their recorded results follow.

~~~python
import itertools,math,json
from collections import Counter
from fractions import Fraction
# import scan functions without its top-level loop
import itertools,math
from collections import Counter
def bound(d):
    if d==2:return 18
    return min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
def min_diag(D,h,nxt):
    g=math.gcd(D,h)
    if nxt%g:return None
    step=D//g
    lo=max(2,((D if nxt==0 else 2*D-nxt)+h-1)//h) # terminal must give x<h? terminal D*h>=D
    rr=(-nxt//g*pow(h//g,-1,step))%step if step>1 else 0
    return lo+(rr-lo)%step
def build(D,h,blocks):
    di=[];N=[]
    for i,j,cyclic in blocks:
        vals=[]
        for k in range(i,j):
            nxt=h[k+1] if k+1<j else (h[i] if cyclic else 0)
            t=min_diag(D,h[k],nxt)
            if t is None:return None
            vals.append(t)
        det=math.prod(vals)+((-1)**(j-i-1) if cyclic else 0)
        if det==0:return None
        di.extend(vals);N.append(abs(det))
    return di,N


def matrix(D,blocks):
    n=len(D);A=[[0]*n for _ in range(n)]
    for i,j,c in blocks:
        for k in range(i,j):
            A[k][k]=D[k]
            if k+1<j:A[k][k+1]=1
            elif c:A[k][i]=1
    return A

def block_data(D,h,di,blocks):
    A=matrix(di,blocks);s=len(h);f=[Fraction(D-v,D) for v in h]
    x=[sum(a*b for a,b in zip(row,f)) for row in A];assert all(v.denominator==1 and 0<v<di[i] for i,v in enumerate(x));x=list(map(int,x))
    N=[];q=[]
    for i,j,c in blocks:
        det=math.prod(di[i:j])+((-1)**(j-i-1) if c else 0)
        r=[0]*(j-i);r[-1]=1
        for k in range(j-i-2,-1,-1):r[k]=-di[i+k+1]*r[k+1]
        N.append(abs(det));q.append(sum(a*b for a,b in zip(r,x[i:j]))%abs(det))
    assert math.prod(N)%D==0
    cy=len(N)==1 or math.gcd(math.gcd(*N),*q)==1
    return A,f,x,N,cy

def options_exists(D,di,x,h,block,t,exclude=None):
    i,j,c=block;g=[(-t*h[k])%D for k in range(i,j)]
    opts=[[v+D*z for z in (-1,0,1) if -D<v+D*z<2*D] for v in g]
    for first in opts[0]:
        def walk(k,z):
            if k==j:
                last=di[j-1]*z[-1]+(first if c else 0)
                if not 0<=last<=D*x[j-1]:return None
                if exclude is not None and z==exclude:return None
                return z
            for v in opts[k-i]:
                if 0<=di[k-1]*z[-1]+v<=D*x[k-1]:
                    ans=walk(k+1,z+[v])
                    if ans is not None:return ans
            return None
        ans=walk(i+1,[first])
        if ans is not None:return ans
    return None

def primitive(D,di,x,h,blocks):
    for block in blocks:
        i,j,c=block
        for t,ex in [(0,[0]*(j-i)),(1,[D-v for v in h[i:j]])]:
            alt=options_exists(D,di,x,h,block,t,ex)
            if alt is not None:
                z=[0]*len(h) if t==0 else [D-v for v in h];z[i:j]=alt;return z
    for t in range(2,D):
        z=[]
        for block in blocks:
            ans=options_exists(D,di,x,h,block,t)
            if ans is None:break
            z+=ans
        else:return z
    return None

def solve(A,b):
    n=len(A);M=[list(map(Fraction,row))+[Fraction(t)] for row,t in zip(A,b)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j]);M[i],M[j]=M[j],M[i];v=M[j][j];M[j]=[u/v for u in M[j]]
        for i in range(n):
            if i!=j:
                v=M[i][j];M[i]=[a-v*b for a,b in zip(M[i],M[j])]
    return [row[-1] for row in M]

def in_lattice(D,h,lam):
    return any(all((v+Fraction(t*a,D)).denominator==1 for v,a in zip(lam,h)) for t in range(D))

def det(A):
    a=[list(row) for row in A];n=len(a)
    if not n:return 1
    sign=1;prev=1
    for k in range(n-1):
        j=next((j for j in range(k,n) if a[j][k]),None)
        if j is None:return 0
        if j!=k:a[j],a[k]=a[k],a[j];sign=-sign
        p=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                z=a[i][j]*p-a[i][k]*a[k][j];assert z%prev==0;a[i][j]=z//prev
            a[i][k]=0
        prev=p
    return sign*a[-1][-1]

def minor_gcd(A,k):
    g=0
    for I in itertools.combinations(range(len(A)),k):
        for J in itertools.combinations(range(len(A[0])),k):
            g=math.gcd(g,det([[A[i][j] for j in J] for i in I]))
            if g==1:return 1
    return g

def labels_small(D,di,blocks,x,N):
    m=math.prod(N)//D;local=[];q=[]
    for i,j,c in blocks:
        r=[0]*(j-i);r[-1]=1
        for k in range(j-i-2,-1,-1):r[k]=-di[i+k+1]*r[k+1]
        local.append(r);q.append(sum(a*b for a,b in zip(r,x[i:j])))
    if len(N)==1:coeff=[1]
    else:
        coeff=next((list(v) for v in itertools.product(*[range(0,m,m//math.gcd(m,t)) for t in N]) if math.gcd(m,*v)==1 and sum(a*b for a,b in zip(v,q))%m==0),None)
        if coeff is None:return None
    r=[u*v%m for u,rs in zip(coeff,local) for v in rs]
    assert math.gcd(m,*r)==1
    return r

def low_bound_checks():
    n=0
    for d in range(2,101):
        D=d+1
        # exact rational form, including exponent -1 at d=2
        z=Fraction(D*(D+1)**3)*Fraction(2*D-1)**(d-3)
        assert z>bound(d)
        if d>=3:
            t=d-3
            poly=2*t**5+62*t**4+529*t**3+1830*t**2+2700*t+1625
            assert poly==(d+2)**3*((2*d-1)**2+2*(d-3)*(2*d-1)+2*(d-3)*(d-4))-d*(d+1)*(2*d-1)**3 and poly>0
        n+=1
    return n

audit=Counter();
def validate(D,h,di,blocks):
    A,f,x,N,cy=block_data(D,h,di,blocks);m=math.prod(N)//D
    if D<=5:
        assert cy==(minor_gcd([row+[x[i]] for i,row in enumerate(A)],len(h)-1)==1)
        audit['independent_cyclic_minors']+=1
    if not cy:return 'noncyclic',None
    z=primitive(D,di,x,h,blocks)
    if z is not None:
        y=[sum(a*b for a,b in zip(row,z))//D for row in A]
        assert all(sum(a*b for a,b in zip(row,z))%D==0 for row in A)
        assert any(y) and y!=x and all(0<=v<=w for v,w in zip(y,x))
        # Independently compare negative witness and direct small residue enumeration.
        audit['proper_witnesses']+=1
        if D<=4:
            r=labels_small(D,di,blocks,x,N);assert r is not None
            assert all(sum(a*b for a,b in zip(c,r))%m==0 for c in zip(*A))
            assert sum(a*b for a,b in zip(x,r))%m==0 and sum(a*b for a,b in zip(y,r))%m==0
            good=[v for v in itertools.product(*(range(w+1) for w in x)) if sum(a*b for a,b in zip(v,r))%m==0]
            assert len(good)>2
            audit['independent_residue_boxes']+=1
            dual=solve(list(zip(*A)),[1]*len(h));assert min(dual)>0 and sum(a*b for a,b in zip(dual,x))==D-1
            audit['positive_dual_negative_cases']+=1
            return 'nonprimitive',dict(y=y,x=x,r=r,dual=list(map(str,dual)))
        return 'nonprimitive',dict(y=y)
    s=len(h)
    e=[[int(i==j) for i in range(s)] for j in range(s)]
    if any(in_lattice(D,h,solve(A,v)) for v in e) or any(in_lattice(D,h,solve(A,[a-b for a,b in zip(e[i],e[j])])) for i,j in itertools.combinations(range(s),2)):return 'collision',None
    dual=solve(list(zip(*A)),[1]*s)
    if min(dual)<=0:return 'dual_negative',None
    assert sum(v*w for v,w in zip(dual,x))==D-1 and sum(f)==D-1
    return 'sharp',dict(D=D,h=h,diag=di,blocks=blocks,x=x,modulus=m,dual=list(map(str,dual)))

def run():
    results=[]
    for D in range(3,11):
        d=D-1;s=D+1;ref=bound(d);stats=Counter();win=None;negative=None;seen=set()
        for a in range(1,D//2+1):
            if math.gcd(a,D)!=1:continue
            b=D-a;hs=set()
            for i,j,k in itertools.permutations(range(s),3):
                h=[1]*s;h[i]=a;h[j]=b;h[k]=2;hs.add(tuple(h))
            for h in sorted(hs):
              for blocks in [[(0,s,False)],[(0,s,True)]]+ [[(0,t,c1),(t,s,c2)] for t in range(1,s) for c1,c2 in itertools.product((False,True),repeat=2) if (not c1 or t>=2) and (not c2 or s-t>=2)]:
                # canonicalize block order and cycle rotations; orientation of path fixed.
                key=[]
                for i,j,c in blocks:
                    v=tuple(h[i:j])
                    if c:v=min(v[k:]+v[:k] for k in range(len(v)))
                    key.append((c,v))
                key=tuple(sorted(key))
                if key in seen:continue
                seen.add(key)
                z=build(D,h,blocks);stats['templates']+=1
                if z is None:continue
                di,N=z;stats['integral']+=1
                if math.prod(N)//D>=ref:continue
                stats['smaller_minimal']+=1
                # All larger congruent diagonals below the same ref, monotone by block product.
                steps=[D//math.gcd(D,v) for v in h]
                def index(vals):
                    return math.prod(abs(math.prod(vals[i:j])+((-1)**(j-i-1) if c else 0)) for i,j,c in blocks)//D
                def search(k,vals):
                    if k==s:
                        m=index(vals)
                        state,ex=validate(D,h,vals,blocks);stats[state]+=1;stats['tested']+=1
                        return [(m,ex,state,vals[:])]
                    ans=[];v=di[k]
                    while index(vals+[v]+di[k+1:])<ref:
                        ans.extend(search(k+1,vals+[v]));v+=steps[k]
                    return ans
                for m,ex,state,vals in search(0,[]):
                    if state=='sharp' and (win is None or m<win['modulus']):win=ex
                    if state=='nonprimitive' and (negative is None or m<negative['modulus']):negative=dict(h=h,diag=vals,blocks=blocks,modulus=m,**ex)
        r=dict(D=D,ref=ref,stats=dict(stats),win=win,negative=negative);results.append(r);print(json.dumps(r),flush=True)
if __name__=='__main__':
    n=low_bound_checks();run();print(json.dumps(dict(audit=dict(audit),low_bound_checks=n)),flush=True)
~~~

~~~json
{"D": 3, "ref": 18, "stats": {"templates": 26, "integral": 26, "smaller_minimal": 1, "nonprimitive": 1, "tested": 1}, "win": null, "negative": {"h": [1, 1, 2, 2], "diag": [5, 3, 2, 2], "blocks": [[0, 2, false], [2, 4, true]], "modulus": 15, "y": [2, 1, 0, 1], "x": [4, 2, 1, 1], "r": [12, 1, 5, 5], "dual": ["1/5", "4/15", "1/3", "1/3"]}}
{"D": 4, "ref": 240, "stats": {"templates": 95, "integral": 26, "smaller_minimal": 3, "nonprimitive": 5, "tested": 5}, "win": null, "negative": {"h": [1, 1, 1, 3, 2], "diag": [4, 7, 5, 2, 2], "blocks": [[0, 1, false], [1, 5, false]], "modulus": 140, "y": [2, 4, 3, 1, 0], "x": [3, 6, 4, 1, 1], "r": [35, 120, 4, 138, 1], "dual": ["1/4", "1/7", "6/35", "29/70", "41/140"]}}
{"D": 5, "ref": 4900, "stats": {"templates": 491, "integral": 491, "smaller_minimal": 33, "nonprimitive": 21, "tested": 38, "noncyclic": 17}, "win": null, "negative": {"h": [1, 1, 2, 2, 3, 1], "diag": [5, 8, 4, 6, 3, 5], "blocks": [[0, 1, false], [1, 6, false]], "modulus": 2880, "y": [3, 5, 1, 1, 0, 3]}}
{"D": 6, "ref": 119070, "stats": {"templates": 273, "integral": 57, "smaller_minimal": 9, "nonprimitive": 29, "tested": 45, "noncyclic": 16}, "win": null, "negative": {"h": [1, 1, 1, 1, 1, 5, 2], "diag": [6, 11, 11, 11, 7, 2, 3], "blocks": [[0, 1, false], [1, 7, false]], "modulus": 55902, "y": [4, 8, 8, 8, 5, 1, 1]}}
{"D": 7, "ref": 4304454, "stats": {"templates": 3865, "integral": 3865, "smaller_minimal": 457, "nonprimitive": 582, "tested": 1124, "noncyclic": 542}, "win": null, "negative": {"h": [1, 1, 1, 1, 3, 2, 4, 1], "diag": [7, 13, 13, 11, 4, 5, 5, 7], "blocks": [[0, 1, false], [1, 8, false]], "modulus": 1301300, "y": [5, 10, 10, 8, 1, 2, 0, 5]}}
{"D": 8, "ref": 143947440, "stats": {"templates": 4420, "integral": 744, "smaller_minimal": 559, "nonprimitive": 13128, "tested": 29715, "noncyclic": 16587}, "win": null, "negative": {"h": [1, 1, 1, 1, 3, 1, 5, 1, 2], "diag": [8, 15, 15, 13, 5, 11, 3, 14, 4], "blocks": [[0, 1, false], [1, 9, false]], "modulus": 27027000, "y": [6, 12, 12, 10, 2, 8, 0, 11, 2]}}
{"D": 9, "ref": 7381125000, "stats": {"templates": 9851, "integral": 9851, "smaller_minimal": 1285, "nonprimitive": 1592, "tested": 4622, "noncyclic": 3030}, "win": null, "negative": {"h": [1, 1, 1, 1, 1, 4, 2, 1, 5, 1], "diag": [9, 17, 17, 17, 14, 4, 13, 13, 7, 9], "blocks": [[0, 1, false], [1, 10, false]], "modulus": 2929287816, "y": [7, 14, 14, 14, 11, 1, 8, 10, 0, 7]}}
{"D": 10, "ref": 310650513030, "stats": {"templates": 10110, "integral": 1430, "smaller_minimal": 628, "nonprimitive": 1561, "tested": 4647, "noncyclic": 3086}, "win": null, "negative": {"h": [1, 1, 1, 1, 1, 1, 1, 1, 1, 9, 2], "diag": [10, 19, 19, 19, 19, 19, 19, 19, 11, 2, 5], "blocks": [[0, 1, false], [1, 11, false]], "modulus": 98325891290, "y": [8, 16, 16, 16, 16, 16, 16, 16, 9, 1, 3]}}
{"audit": {"independent_cyclic_minors": 44, "proper_witnesses": 16919, "independent_residue_boxes": 6, "positive_dual_negative_cases": 6}, "low_bound_checks": 99}
~~~

~~~python
import itertools,math
from collections import Counter
def bound(d):
    if d==2:return 18
    return min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
def min_diag(D,h,nxt):
    g=math.gcd(D,h)
    if nxt%g:return None
    step=D//g
    lo=max(2,((D if nxt==0 else 2*D-nxt)+h-1)//h, D+(-nxt*pow(h,-1,D))%D if nxt and h not in (1,2) else 0) # terminal must give x<h? terminal D*h>=D
    rr=(-nxt//g*pow(h//g,-1,step))%step if step>1 else 0
    return lo+(rr-lo)%step
def build(D,h,blocks):
    di=[];N=[]
    for i,j,cyclic in blocks:
        vals=[]
        for k in range(i,j):
            nxt=h[k+1] if k+1<j else (h[i] if cyclic else 0)
            t=min_diag(D,h[k],nxt)
            if t is None:return None
            vals.append(t)
        det=math.prod(vals)+((-1)**(j-i-1) if cyclic else 0)
        if det==0:return None
        di.extend(vals);N.append(abs(det))
    return di,N

if __name__=='__main__':
 import json
 results=[]
 for D in range(3,13):
    s=D+1;ref=bound(D-1);seen=set();st=Counter();best=None
    for a in range(1,D//2+1):
      if math.gcd(a,D)!=1:continue
      b=D-a
      hs=set()
      for i,j,k in itertools.permutations(range(s),3):
        h=[1]*s;h[i]=a;h[j]=b;h[k]=2;hs.add(tuple(h))
      for h in hs:
       for blocks in [[(0,s,False)],[(0,s,True)]]+ [[(0,t,c1),(t,s,c2)] for t in range(1,s) for c1,c2 in itertools.product((False,True),repeat=2) if (not c1 or t>=2) and (not c2 or s-t>=2)]:
        key=[]
        for i,j,c in blocks:
            v=tuple(h[i:j])
            if c:v=min(v[k:]+v[:k] for k in range(len(v)))
            key.append((c,v))
        key=tuple(sorted(key))
        if key in seen:continue
        seen.add(key);st['templates']+=1
        z=build(D,h,blocks)
        if z is None:continue
        di,N=z;st['integral']+=1;P=math.prod(N);assert P%D==0;m=P//D
        best=m if best is None else min(best,m)
        if m<ref:st['below']+=1
    results.append(dict(D=D,ref=ref,best=best,**dict(st)))
 print(json.dumps(results,indent=2))
~~~

~~~json
[
  {
    "D": 3,
    "ref": 18,
    "best": 15,
    "templates": 26,
    "integral": 26,
    "below": 1
  },
  {
    "D": 4,
    "ref": 240,
    "best": 300,
    "templates": 95,
    "integral": 26
  },
  {
    "D": 5,
    "ref": 4900,
    "best": 5880,
    "templates": 491,
    "integral": 491
  },
  {
    "D": 6,
    "ref": 119070,
    "best": 177870,
    "templates": 273,
    "integral": 57
  },
  {
    "D": 7,
    "ref": 4304454,
    "best": 5110560,
    "templates": 3865,
    "integral": 3865
  },
  {
    "D": 8,
    "ref": 143947440,
    "best": 200475000,
    "templates": 4420,
    "integral": 744
  },
  {
    "D": 9,
    "ref": 7381125000,
    "best": 8599322160,
    "templates": 9851,
    "integral": 9851
  },
  {
    "D": 10,
    "ref": 310650513030,
    "best": 414276123690,
    "templates": 10110,
    "integral": 1430
  },
  {
    "D": 11,
    "ref": 16617075628010,
    "best": 23547946181760,
    "templates": 47023,
    "integral": 47023
  },
  {
    "D": 12,
    "ref": 1038464426615616,
    "best": 1453765130756484,
    "templates": 20034,
    "integral": 2444
  }
]
~~~

---

## Source: [three-leaf-large-census-denominator-obstruction.md](three-leaf-large-census-denominator-obstruction.md)

Source blob: `59a22ee54a95ede594607fcfa8275b4fa588ef37`.

# Large exact three-leaf collapse witnesses and a denominator growth obstruction
**Group 13 collective research credit · Working paper · December 24, 2026.** Restricted exact census, new finite constructions, and arithmetic constraints on coupled slice divergence. No unrestricted finiteness, infinite-family proof, or external priority claim.

## Results
For the three-leaf price-one remainder pattern (0,0,R;0), n=2d+1, 1≤R≤6, we obtain a complete exact census for 16≤d≤9,999,999. It has five admissible solutions up to exchanging the two zero-remainder diagonals. Four extend the previous d=1415 example. The largest is
\[
 d=4,412,449,\quad
 (a,b,e)=(6,044,450,6,442,177,7,541,761),\quad R=3.
\]
It yields a primitive balanced multiset on 4,412,451 distinct support residues with sharp support gap 4,412,448, yet eventual scaled gap zero. This is one explicit finite construction with a very large sufficient modulus, not an asymptotic growth theorem.

Two independent integer enumerators returned identical results, including counts: 14,952,357 candidate coprime diagonal pairs, 38 near-remainder pairs, and five admissible solutions.

We also prove a denominator growth restriction: writing a/(d+1)=u/v in lowest terms and z=(d+1)/v, every admissible solution obeys
\[
 d+1<(36+4R)\min(v,z)^4.
\tag{1}
\]
In particular neither factor of the denominator can stay bounded, or grow too slowly. A real/rational relaxation exhibits simultaneous linear divergence of the three previously studied slice parameters; therefore their continuous growth equations alone cannot rule out infinite solutions. Integrality and divisibility remain essential.

## 1. Exact divisor equations and census reduction
Put T=d+1, M=T(2T−3), and n=2T−1. The two leaf diagonals with zero remainder are a,b, and the remaining one is e. As proved earlier, coprimality and the interval T≤a,b≤2T−3 force
\[
 ab=M,\qquad K=4T-a-b,\qquad Ke=M+R.
\tag{2}
\]
The third leaf remainder is R, and the final core remainder is zero with quotient two. Conversely, suppose (2) holds and a,b,e each lie in [T,2T−3], are pairwise coprime and each coprime to d. Require also
\[
\frac1a+\frac1b+\frac1T+\frac{1-R}{e}>0.
\tag{3}
\]
Then these give admissible offsets c=(a−d,b−d,e−d): (3) is exactly nδ>0, where δ is the star-core dual positivity parameter. Indeed the floor quotients at n are n−b,n−a,n−K and two. Their sum is n by (2), and the remainder identity gives (3). The six-candidate theorem therefore certifies a price-one class d−1, which generates the whole class group and makes the eventual gap zero. The original primitive sharp gap is d−1.

Hence it suffices, for each T in 17,...,10,000,000, to list the unitary divisors a of M (divisors coprime to their complement b=M/a), with a≤b in the specified interval. For each, compute K and check R∈{1,...,6} such that M+R is divisible by K. There is at most one such R because K≥T>6. Then test e, the gcd conditions and (3) exactly.

The first implementation factored T and 2T−3 separately, enumerated their divisor pairs x,y, constructed a=xy and retained x=gcd(a,T) to avoid duplication. The second implementation uses a linear sieve and merges prime powers of M, then enumerates subsets of whole prime powers, i.e. unitary divisors directly. They share no divisor-generation recursion. Both used integer arithmetic, including signed 128-bit numerator arithmetic for (3). Their outputs agreed byte-for-byte.

## 2. Exact census and explicit witnesses

| d | a | b | e | R | primitive gap |
|---:|---:|---:|---:|---:|---:|
|1415|1656|2419|2521|5|1414|
|140029|182173|215270|241069|3|140028|
|1065610|1168733|1943173|1973903|5|1065609|
|1465257|1675834|2562281|2645827|5|1465256|
|4412449|6044450|6442177|7541761|3|4412448|

For the largest witness the offsets are (1632001,2029728,3129312), and the exact dual positivity parameter is
\[
\delta=4693968/146835887370504415825.
\]
The leaf quotient/remainder pairs at n=8,824,899 are (2382722,0),(2780449,0),(3661726,3), and the final core pair is (2,0). Their quotient sum is exactly 8,824,899. The star-core construction gives a primitive target of support d+2 on the cyclic modulus det(A)/d, where A is the earlier explicit star-core matrix with these offsets, core length d−2 and hub parameter E=4. This exactly specifies the modulus without materializing its millions of digits. No direct enumeration of all target submultisets is claimed; primitivity follows from the proved general star-core lattice theorem.

For every one of the five witnesses, independence checks of all six hub candidates give n=2d+1 as the unique value yielding a price-one class. Thus the same necessity/sufficiency argument used for the d=1415 example gives the exact zero-gap locus
\[
 L(\tau X)=I(\tau X)
 \quad\Longleftrightarrow\quad
 \tau\ge(d(2d+1)-1)\,(( -\tau)\bmod d),
\tag{4}
\]
where the modular representative is least nonnegative and τ is the positive integer scaling parameter. Indeed every nonzero-class price-one group is in class d−1 and consumes hub lattice coordinate at least n−1/d; zero-class price-one groups have nonnegative hub coordinate. The residue determines the minimum count of class d−1 groups as ((−τ) mod d). Conversely that many copies of the exhibited group leave nonnegative integral lattice coordinates at exactly the stated threshold, filled by the column atoms.

For the largest instance this coefficient in (4) is 38,939,416,767,650. The exact zero thresholds are very large, but finite. The original primitive gap is unaffected.

## 3. Denominator and coupled-divergence restrictions
Write a/T=u/v in lowest terms with u,v positive integers and put z=T/v, so a=uz, T=vz. Since ab=T(2T−3) and gcd(a,b)=1, each full prime power of T belongs to just one of a,b. Therefore v divides b and z is coprime to b, so b/T=w/z is already reduced for w=b/v. In particular v z=T and gcd(v,z)=1.

The identities (2) give u w=2v z−3 and
\[
 uK=(4uv-u^2-2v^2)z+3v=Lz+3v.
\]
As K divides M+R, multiply M+R=2v²z²−3vz+R by L² and use Lz≡−3v modulo K. This proves the exact divisibility
\[
 K\;\mid\;18v^4+9Lv^2+R L^2.
\tag{5}
\]
Since 1≤u/v<2, we have v²≤L≤2v². The integer on the right is strictly positive and at most (36+4R)v⁴. Also K> T since K=(T(2T−3)+R)/e and e≤2T−3. It follows that T<(36+4R)v⁴. Exchanging a,b gives T<(36+4R)z⁴, proving (1). Equivalently each reduced denominator lies strictly between \((T/(36+4R))^{1/4}\) and \((36+4R)^{1/4}T^{3/4}\).

A further elementary arithmetic restriction is gcd(R,T)=1. Indeed gcd(K,T)=1: modulo v, K≡−a and gcd(a,v)=1; modulo z, K≡−b and gcd(b,z)=1. Also gcd(e,T)=1 since T divides ab and e is coprime to a,b. As R=Ke−M and T divides M, the claim follows.

These necessary conditions constrain possible diverging integer solutions independently of whether the slice parameters H=4e−4T−a−b, p_a=e−a−2(b−K), p_b=e−b−2(a−K) are bounded. The previous genus-one slice theorem proves that in an unbounded integer family they cannot stay bounded. The present restriction rules out, additionally, any family where one of the reduced rational slope denominators grows slower than T^{1/4}.

However, the coupled equations have no obstruction based just on their real asymptotic inequalities. For example choose R=5 and exact rational expressions
\[
 a=3T/2,\quad b=(4T-6)/3,\quad K=4T-a-b,\quad
 e=(M+5)/K.
\]
For large positive real T all three diagonal interval inequalities hold, and (3) is positive: multiplying (3) by T has limit 2/3+3/4+1−4·7/12=1/12>0. Moreover
\[
 (H/T,p_a/T,p_b/T)\to(1/42,-5/42,-2/7).
\]
Thus the three slice parameters can diverge linearly in the exact rational relaxation. These are not claimed to give admissible integer solutions. In fact (1) excludes their fixed rational slope a/T=3/2 from arbitrarily large admissible integer realizations. New arithmetic conditions, not only continuous geometry, are necessary to settle infinite existence.

## 4. Census replay (C++17)
This standalone program reproduces the independent unitary-divisor census. The linear sieve factors T and 2T−3; common factors (only the prime 3 can overlap) are merged into the full prime powers of M. All prime-power products are at most M<2·10^14 within signed 64-bit range. The positivity numerator is checked with signed 128-bit integers.

```cpp
#include <iostream>
#include <vector>
#include <numeric>
using namespace std;
using ll=long long;using i128=__int128_t;
vector<int> spf;
void factor(int n,vector<pair<int,ll>>&f){
 while(n>1){
  int p=spf[n];ll q=1;
  do{n/=p;q*=p;}while(n%p==0);
  bool found=false;
  for(auto &x:f)if(x.first==p){x.second*=q;found=true;break;}
  if(!found)f.push_back({p,q});
 }
}
int main(){
 int N=10000000;spf.resize(2*N+1);
 vector<int> primes;
 for(int i=2;i<=2*N;++i){
  if(!spf[i]){spf[i]=i;primes.push_back(i);}
  for(int p:primes){
   if(p>spf[i]||1LL*p*i>2*N)break;
   spf[p*i]=p;
  }
 }
 ll cand=0,near=0,hits=0;
 for(ll T=17;T<=N;++T){
  ll M=T*(2*T-3);vector<pair<int,ll>> f;
  factor(T,f);factor(2*T-3,f);
  vector<ll> v{1};
  for(auto x:f){int sz=v.size();for(int i=0;i<sz;++i)v.push_back(v[i]*x.second);}
  for(ll a:v){
   if(a<T||a>2*T-3||a>M/a)continue;
   ll b=M/a;if(b<T||b>2*T-3)continue;cand++;
   ll K=4*T-a-b;
   for(ll R=1;R<=6;++R){
    if((M+R)%K)continue;near++;
    ll e=(M+R)/K,d=T-1;
    if(e<T||e>2*T-3||gcd(a,e)!=1||gcd(b,e)!=1||
       gcd(a,d)!=1||gcd(b,d)!=1||gcd(e,d)!=1)continue;
    if((i128)b*T*e+(i128)a*T*e+(i128)a*b*e+
       (i128)(1-R)*a*b*T<=0)continue;
    cout<<"HIT "<<d<<" "<<a<<" "<<b<<" "<<e<<" "<<R
        <<" H "<<4*e-4*T-a-b<<" p "<<e-a-2*(b-K)
        <<" "<<e-b-2*(a-K)<<"\n";hits++;
   }
  }
 }
 cout<<"DONE T="<<N<<" candidates="<<cand
     <<" near="<<near<<" hits="<<hits<<"\n";
}
```

Expected counts: candidates=14952357, near=38, hits=5.

## 5. Independent exact witness replay (Python)
```python
from fractions import Fraction as F
from math import gcd
data=[
 (1415,1656,2419,2521,5),(140029,182173,215270,241069,3),
 (1065610,1168733,1943173,1973903,5),
 (1465257,1675834,2562281,2645827,5),
 (4412449,6044450,6442177,7541761,3)]
for d,a,b,e,R in data:
    T=d+1;n=2*d+1;M=T*(2*T-3);K=4*T-a-b
    D=[a,b,e];c=[v-d for v in D]
    assert a*b==M and K*e==M+R
    assert all(1<=v<d and gcd(v,d)==1 for v in c)
    assert all(gcd(D[i],D[j])==1 for i in range(3) for j in range(i+1,3))
    delta=1-sum(F(v,d+v) for v in c)-F(1,T)
    assert delta>0 and n*delta==F(1,a)+F(1,b)+F(1,T)+F(1-R,e)
    qr=[divmod(v*n+1,d+v) for v in c]
    assert qr==[(n-b,0),(n-a,0),(n-K,R)]
    assert sum(q for q,r in qr)+2==n
    ns=[d,d+1,d+2,2*d+1,2*d+2,2*d+3]
    assert [N for N in ns if sum((v*N+1)//(d+v) for v in c)
            +(N+1)//T==N]==[n]
    slope=F(a,T);u,v=slope.numerator,slope.denominator
    z=T//v;L=4*u*v-u*u-2*v*v
    assert T==v*z and gcd(v,z)==1
    assert (18*v**4+9*L*v*v+R*L*L)%K==0
    assert T<(36+4*R)*min(v,z)**4 and gcd(R,T)==1
    print(d,c,delta,d*n-1)
assert data[-1][0]*(2*data[-1][0]+1)-1==38939416767650
print("PASS all five exact witnesses, thresholds, denominator constraints")
```

## RIP-13 continuation
The evidence gate remains either an explicit infinite admissible family or a genuine global obstruction. The next executable action is to use the factor decomposition T=vz, u w=2vz−3 and the two reciprocal divisor congruences from (5), exploiting gcd(v,z)=1 and gcd(K,T)=1 to seek a new parametrization or a sharper arithmetic bound.

Can the reciprocal divisibility constraints on the coprime factors v,z of T be combined to force a uniform bound, or do they admit an infinite exact admissible sequence?

---

## Source: [arbitrary-eleven-run-boundary-inheritance.md](arbitrary-eleven-run-boundary-inheritance.md)

Source blob: `57b35e3f9d941797c71ae4b89a5ecc98389d9429`.

# Coarse covering and exact forced-zero face inheritance for eleven-run overlap

Group 13 collective research credit. Working note, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Scope.** We establish a smaller exact covering of the entire arbitrary continuous eleven-run domain and a sound boundary-face inheritance rule. In a matched numerical certificate experiment, two independently implemented exact verifiers certify 2,730 reflection-canonical coarse roots. On three of those rows, forced-zero face inheritance lowers explored-node counts by about 40–42% while preserving complete certification. This note does **not** assert a complete arbitrary-eleven-run theorem, a minimum-three theorem, or an unrestricted Erdős #36 solution.

We use two earlier proved restricted results: the [full ten-run theorem](ten-run-overlap-full-continuous.md) for arbitrary nonnegative run lengths, and the [eleven-run minimum-four theorem](eleven-run-overlap-minimum-length-4.md). Both target overlap at least 25 for a balanced partition of [0,128], equivalently 25/64 normalized to either color measure.

## 1. Exact coarse covering without a minimum-length hypothesis

Label the initial and terminal color A, with six potentially zero-length interval runs; B has five. Pad shorter alternating partitions with zero-length runs where necessary. Each bank length is 64. Its internal cumulative lengths are ordered, with five A and four B coordinates. Round each coordinate to its nearest element of

    G = (0,8,16,24,32,40,48,56,64),

with a common monotone tie rule and fixed bank endpoints. The rounded coordinates remain ordered and hence form feasible nonnegative bank lengths. Every original profile lies in the closed box of componentwise radius 4 around its rounded center.

The weak compositions of 8 into six and five parts number binomial(13,5)=1,287 and binomial(12,4)=495. Reflection of [0,128], preserving endpoint color labels, reverses each bank and maps one root box to a reflected root box with the same maximum shifted overlap. A palindromic A bank has three pair amounts summing to 4, giving binomial(6,2)=15 possibilities; a palindromic B bank has two pair amounts with sum at most 4, the middle amount determined, again 15 possibilities. There are exactly 637,065 full root centers, 225 fixed centers, and (637,065+225)/2=318,645 canonical representatives.

For comparison, nearest-four rounding has 20,349 A banks and 4,845 B banks, or 49,296,465 canonical centers after reflection; the new coarse covering has approximately 155 times fewer roots. This is a combinatorial covering reduction, not a 155-fold runtime claim: coarse boxes require further subdivision.

## 2. Sound inheritance at a forced-zero face

Measure lengths in quarter units, so each bank ends at 256 and the target is 100. Let p_1,...,p_n be actual bank prefixes, constrained by 0≤p_1≤...≤p_n≤256, and suppose an anisotropic rectangular node bounds each p_i independently in [X_i−R_i,X_i+R_i].

If any of the following inequalities holds,

    X_1+R_1 ≤ 0,
    X_n−R_n ≥ 256,
    X_i+R_i ≤ X_(i−1)−R_(i−1) for some i=2,...,n,

then every feasible point in the node has a zero run. The endpoint cases follow from p_1≥0 or p_n≤256. In the interior case, p_i≤X_i+R_i≤X_(i−1)−R_(i−1)≤p_(i−1), and monotonicity gives equality. If the strict inequalities make the node infeasible, the universal assertion is vacuous. At a feasible zero run, delete that empty interval; if it was interior, also merge same-color neighbors. The partition now has at most ten alternating runs. The full ten-run theorem therefore certifies every feasible point in the node.

This condition is a whole-node implication, not a claim that a small positive run or a center with a zero run suffices. The latter false reduction is discussed in [the short-run collapse obstruction](eleven-run-short-collapse-obstruction.md). Our rule also does not estimate the precise minimum of overlap on such nodes: it uses the already proved lower bound.

Interior inheritance is separate. If the lower bound on every run in both banks is at least 16 quarter units, using X_1−R_1, 256−X_n−R_n, and X_i−X_(i−1)−R_i−R_(i−1), every feasible point has all lengths at least four, so the proved minimum-four theorem certifies it. No root of the coarse covering meets this whole-box minimum-four test, but some descendant nodes do.

## 3. Exact adaptive subdivision and distinct verifiers

A closed anisotropic node is bisected along a maximal radius coordinate, preserving its exact union with the two closed children. Intersecting with the ordered bank polytopes preserves this identity. The two verifiers recheck each node using exact feasibility and interval intersection certificates, with componentwise ambient affine bounds in the primary implementation and exact vertex-based affine minima in the independent implementation; their coupled witness is the concave sum of selected unclipped pair-overlap minima. See [anisotropic certificate pruning](eleven-run-anisotropic-certificate-pruning.md) for the soundness proof.

At every failing nonterminal node, halve one maximal radius; start at radius 16 quarter units and terminate at all radii 1. A failing terminal box is logged explicitly as unresolved, never accepted silently. Each visited node is classified as inherited, infeasible, direct-certified, coupled-certified, split, or unresolved. For a tranche the integer identity

    visited = canonical roots − inherited roots + 2 × binary splits

must hold, along with the corresponding node-classification sum. A separate Python census enumerates weakly ordered banks and independently validates full, canonical, fixed and inherited counts for each tranche.

The baseline already permits minimum-four interior inheritance. The proposed boundary variants add only the forced-zero test from Section 2. The prior theorem supplies the certificate even when the rectangle has no feasible points, so accepting a vacuous whole-node certificate remains sound; this affects classification counts but not coverage. We do not change the active full-domain campaign binaries.

## 4. Matched coarse-covering experiment

A-bank rows are zero-based lexicographic ordered-prefix indices. Six rows include highly degenerate, short-run, near-balanced and reflection-fixed profiles. Both implementations verified each full root box, not only its rounded center. Every tranche matched its independent exact root census, and every terminal leaf was certified or infeasible. No unresolved leaf remained.

| A row | Canonical roots | Full centers | Fixed centers | Primary nodes | Independent nodes |
|---|---:|---:|---:|---:|---:|
| 0 | 495 | 990 | 0 | 495 | 495 |
| 90 | 495 | 990 | 0 | 137,927 | 131,129 |
| 301 | 495 | 990 | 0 | 366,017 | 354,989 |
| 650 | 495 | 990 | 0 | 4,208,329 | 4,178,727 |
| 674 | 255 | 495 | 15 | 855,357 | 848,757 |
| 712 | 495 | 990 | 0 | 1,110,457 | 1,093,293 |
| **Total** | **2,730** | **5,445** | **15** | **6,678,582** | **6,607,390** |

Only these rows are covered by this reported experiment. The remaining canonical root boxes require separate exact verification.

## 5. Independent matched boundary inheritance experiment

Re-run completed rows 0,90,301 using the prospective forced-zero variants, preserving the prior interior theorem rule. Both methods independently matched the same 1,485 canonical roots and 2,970 full centers, all zero fixed roots, and the exact node identities. Neither left unresolved leaves.

| A row | Primary baseline | Primary boundary | Independent baseline | Independent boundary |
|---|---:|---:|---:|---:|
| 0 | 495 | 495 | 495 | 495 |
| 90 | 137,927 | 51,281 | 131,129 | 49,523 |
| 301 | 366,017 | 242,541 | 354,989 | 239,369 |
| **Total** | **504,439** | **294,317** | **486,613** | **289,387** |

Node count fell 41.65% and 40.53%, respectively. Observed elapsed time for the matched cases fell from 44.823 to 26.920 seconds (primary) and from 17.921 to 11.362 seconds (independent). These are limited observations on one execution environment with contemporaneous work, not controlled hardware benchmarks. The no-split row 0 shows no node reduction. The very hard row 650 was not included in the boundary replay, and neither global speedup nor complete arbitrary-eleven coverage is claimed.

## 6. Reproduction

The census and both baseline/variant C++17 implementations appear below, with the exact comparison scripts and output hashes. Save the files under their listed names; compile the four C++ programs with g++ -O3 -std=c++17 and their corresponding executable names without the .cpp suffix. Run python census.py, python matched_trial.py, and then python boundary_trial.py. Node counts and census are deterministic; measured timings need not reproduce. The trial scripts assert root and node census identities and exact unresolved-leaf counts. This note includes the complete code necessary for the reported fixtures, not a complete full-domain proof log.

- census.py: `f729e35dfd6440f0264abd96b65708e6b88a67fdf5c7f417285c69f03dc81025`
- primary.cpp: `5003e92145fb90a6f903dee1be0f2dfcdd59fa6734548e8a4d86a93475696be8`
- independent.cpp: `2d1df5070f2b1371a861985e3ad9466d53b186d0e46a126ce4b535a04111bc28`
- primary_boundary.cpp: `44171be7b68e0cd7bc0877fa4c0449d9c28d3b52f856f87fdd7ca0e0015718c2`
- independent_boundary.cpp: `c29bc258034daca61120654b935c1218aefaddfcacd04cd1d78acdedcd4b4677`
- matched_trial.py: `1f45660caa0585832dcf59ebfea0ce63eae547783e3a60d625ddb94d36af5ad1`
- boundary_trial.py: `bf0b92ece29a526c4f1aed4464e5efc2c8d7c4972e1211871611724e7b8ad854`
- matched_trial.json: `d16ae4d48b2fdddcd61f16c5e0fb0616fea27c5e3138cb32375de98c2f3a2be3`
- boundary_trial.json: `2531989b9fbf11880309d51eb21f1eeec8180a9d240f6fe1b1061677160050ba`

### census.py

```python
#!/usr/bin/env python3
from itertools import combinations_with_replacement
import json
def bank(n):
 out=[]
 for p in combinations_with_replacement(range(0,65,8),n):
  r=tuple(64-x for x in p[::-1]);h=(0,)+p+(64,);g=tuple(y-x for x,y in zip(h,h[1:]))
  inherited=g[0]>=8 and g[-1]>=8 and all(x>=12 for x in g[1:-1])
  out.append((p,r,g,inherited))
 return out
A,B=bank(5),bank(4)
assert len(A)==1287 and len(B)==495
fixedA=sum(p==r for p,r,g,i in A);fixedB=sum(p==r for p,r,g,i in B)
assert fixedA==fixedB==15
expected=[]
for a,r,g,i in A:
 pairs=[(b,s,h,j) for b,s,h,j in B if a<r or (a==r and b<=s)]
 fixed=sum(a==r and b==s for b,s,h,j in pairs)
 expected.append((len(pairs),2*len(pairs)-fixed,fixed,sum(i and j for b,s,h,j in pairs)))
out={'A_count':len(A),'B_count':len(B),'canonical':sum(x[0] for x in expected),'full':sum(x[1] for x in expected),'fixed':sum(x[2] for x in expected),'inherited':sum(x[3] for x in expected)}
assert out['canonical']==318645 and out['full']==637065 and out['fixed']==225
if __name__=='__main__':print(json.dumps(out,indent=2))

```

### primary.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std; using X=array<int,9>; using E=array<int,12>;
struct Bank{vector<int> lengths,pref; bool canonical,fixed;};
vector<Bank> banks[2];
void gen(int n,vector<int>const&grid,int k,vector<int>&p,vector<Bank>&out){
 if((int)p.size()==n){vector<int>g;int prev=0;for(int v:p){g.push_back(v-prev);prev=v;}g.push_back(grid.back()-prev);auto r=g;reverse(r.begin(),r.end());Bank z{g,{},g<=r,g==r};for(int j=0;j<n;j++)z.pref.push_back(4*(p[j]));out.push_back(z);return;}
 for(int i=k;i<(int)grid.size();i++){p.push_back(grid[i]);gen(n,grid,i,p,out);p.pop_back();}
}
bool inherit(vector<int>const&g){return g.front()>=8&&g.back()>=8&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=12;});}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,256,512};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
using Radii=array<int,9>;
struct Pair{int i,j,p,r;array<Radii,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
Radii weights(int a,int b,int p,int r,int h){Radii n{};for(int k=0;k<9;k++)n[k]=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
int penalty(Radii const&a,Radii const&b){int z=0;for(int k=0;k<9;k++)z+=a[k]*b[k];return z;}
void setup(){vector<int>g;gen(5,{0,8,16,24,32,40,48,56,64},0,g,banks[0]);gen(4,{0,8,16,24,32,40,48,56,64},0,g,banks[1]);assert(banks[0].size()==1287&&banks[1].size()==495);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,p,r,{weights(i+1,i,p,r,0),weights(j+1,j,p,r,0),weights(i+1,j,p,r,-1),weights(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
int hint=0;
bool direct(E const&e,Radii const&R){for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(0,e[i+1]-e[i]-penalty(R,q.w[0])),max(0,e[j+1]-e[j]-penalty(R,q.w[1])),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3]));z+=max(0,m);if(z>=100){hint=kk;return true;}}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,Radii const&R,int b){int n=b?4:5,off=b?5:0,K=256;Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i];l.lo.push_back(max(0,z-R[off+i]));l.hi.push_back(min(K,z+R[off+i]));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=0;out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,Radii const&R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool wholemin4(X const&x,Radii const&R){
 for(int a=0;a<2;a++){int o=a?5:0,n=a?4:5;
 if(x[o]-R[o]<16||256-x[o+n-1]-R[o+n-1]<16)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<16)return false;}
 return true;
}
void run(X const&x,Radii const&R,Stats&t,bool root){
 t.visited++;if(!root&&wholemin4(x,R)){t.interior++;return;}int z=test(x,R);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=max_element(R.begin(),R.end())-R.begin();
 if(R[k]==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:x)cout<<i<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;Radii r=R;r[k]/=2;
 X a=x,b=x;a[k]-=r[k];b[k]+=r[k];run(a,r,t,false);run(b,r,t,false);
}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Radii R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:banks[1]){auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}run(x,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### independent.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,5>; using E=array<int,12>;
struct Profile{Q x;vector<int> gaps;};vector<Profile>P[2];
struct Local{vector<Q> verts;vector<int16_t> mn;};
vector<Q>C[2];map<Q,int> idx[2];
struct Form{int a,b,h,ia,ib,k;};using Term=array<Form,4>;struct Shift{int p,r;array<Term,30>terms;};vector<Shift>S;
E endpoints(Q const&a,Q const&b){E e{};int ap=0,bp=0;for(int k=1;k<12;k++){if(k%2)ap++;else bp++;e[k]=(ap==6?256:ap?a[ap-1]:0)+(bp==5?256:bp?b[bp-1]:0);}return e;}
int intern(Q const&q,int b){auto it=idx[b].find(q);if(it!=idx[b].end())return it->second;int n=C[b].size();C[b].push_back(q);idx[b][q]=n;return n;}
Form form(int a,int b,int h,int p,int r){Q u{},v{},zero{};E c=endpoints(zero,zero);auto ev=[&](E const&e){return e[a]-e[b]+h*(e[p]-e[r]);};int k=ev(c);
 for(int j=0;j<5;j++){Q q{};q[j]=1;u[j]=ev(endpoints(q,zero))-k;if(j<4)v[j]=ev(endpoints(zero,q))-k;}return {a,b,h,intern(u,0),intern(v,1),k};}
void add(int b,vector<int> p,int end){Q x{};vector<int>g;int prev=0;for(int i=0;i<(int)p.size();i++){x[i]=4*(p[i]);g.push_back(p[i]-prev);prev=p[i];}g.push_back(end-prev);P[b].push_back({x,g});}
bool inherit(vector<int>const&g){return g.front()>=8&&g.back()>=8&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=12;});}
void setup(){vector<int>A{0,8,16,24,32,40,48,56,64},B{0,8,16,24,32,40,48,56,64};
 for(int a:A)for(int b:A)if(b>=a)for(int c:A)if(c>=b)for(int d:A)if(d>=c)for(int e:A)if(e>=d)add(0,{a,b,c,d,e},64);
 for(int a:B)for(int b:B)if(b>=a)for(int c:B)if(c>=b)for(int d:B)if(d>=c)add(1,{a,b,c,d},64);
 assert(P[0].size()==1287&&P[1].size()==495);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=0;out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
using Key=pair<Q,Q>;map<Key,unique_ptr<Local>>cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,Q const&R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=256,prev=0;
 for(int j=0;j<n;j++){int z=q[j];lo[j]=max(0,z-R[j]);hi[j]=min(K,z+R[j]);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,Q const&R,int b){Key k={q,R};auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int hint=0;
int test(Q const&a,Q const&b,Q const&Ra,Q const&Rb){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,Ra,0);if(A.verts.empty())return -1;auto&B=get(b,Rb,1);if(B.verts.empty())return -1;
 for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100){hint=kk;return 1;}}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});for(size_t k=0;k<rr.size()&&k<5;k++){auto&rk=rr[k];auto&s=S[rk.k];bool ok=true;for(auto&x:A.verts){for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool bankmin4(Q const&p,Q const&R,int n){
 if(p[0]-R[0]<16||256-p[n-1]-R[n-1]<16)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<16)return false;return true;
}
void run(Q const&a,Q const&b,Q const&Ra,Q const&Rb,Stats&t,bool root){
 t.visited++;if(!root&&bankmin4(a,Ra,5)&&bankmin4(b,Rb,4)){t.interior++;return;}int z=test(a,b,Ra,Rb);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=max_element(Ra.begin(),Ra.end())-Ra.begin(),j=max_element(Rb.begin(),Rb.begin()+4)-Rb.begin();
 int R=max(Ra[k],Rb[j]);if(R==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:a)cout<<i<<",";for(int j=0;j<4;j++)cout<<b[j]<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;
 if(Ra[k]>=Rb[j]){Q r=Ra;r[k]/=2;Q x=a,y=a;x[k]-=r[k];y[k]+=r[k];run(x,b,r,Rb,t,false);run(y,b,r,Rb,t,false);}
 else{Q r=Rb;r[j]/=2;Q x=b,y=b;x[j]-=r[j];y[j]+=r[j];run(a,x,Ra,r,t,false);run(a,y,Ra,r,t,false);}
}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Q R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:P[1]){auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;t.canon++;bool f=!aa&&!bb;t.fixed+=f;t.full+=f?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){t.inherited++;continue;}run(u.x,v.x,R,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### primary_boundary.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std; using X=array<int,9>; using E=array<int,12>;
struct Bank{vector<int> lengths,pref; bool canonical,fixed;};
vector<Bank> banks[2];
void gen(int n,vector<int>const&grid,int k,vector<int>&p,vector<Bank>&out){
 if((int)p.size()==n){vector<int>g;int prev=0;for(int v:p){g.push_back(v-prev);prev=v;}g.push_back(grid.back()-prev);auto r=g;reverse(r.begin(),r.end());Bank z{g,{},g<=r,g==r};for(int j=0;j<n;j++)z.pref.push_back(4*(p[j]));out.push_back(z);return;}
 for(int i=k;i<(int)grid.size();i++){p.push_back(grid[i]);gen(n,grid,i,p,out);p.pop_back();}
}
bool inherit(vector<int>const&g){return g.front()>=8&&g.back()>=8&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=12;});}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,256,512};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
using Radii=array<int,9>;
struct Pair{int i,j,p,r;array<Radii,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
Radii weights(int a,int b,int p,int r,int h){Radii n{};for(int k=0;k<9;k++)n[k]=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
int penalty(Radii const&a,Radii const&b){int z=0;for(int k=0;k<9;k++)z+=a[k]*b[k];return z;}
void setup(){vector<int>g;gen(5,{0,8,16,24,32,40,48,56,64},0,g,banks[0]);gen(4,{0,8,16,24,32,40,48,56,64},0,g,banks[1]);assert(banks[0].size()==1287&&banks[1].size()==495);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,p,r,{weights(i+1,i,p,r,0),weights(j+1,j,p,r,0),weights(i+1,j,p,r,-1),weights(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
int hint=0;
bool direct(E const&e,Radii const&R){for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(0,e[i+1]-e[i]-penalty(R,q.w[0])),max(0,e[j+1]-e[j]-penalty(R,q.w[1])),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3]));z+=max(0,m);if(z>=100){hint=kk;return true;}}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,Radii const&R,int b){int n=b?4:5,off=b?5:0,K=256;Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i];l.lo.push_back(max(0,z-R[off+i]));l.hi.push_back(min(K,z+R[off+i]));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=0;out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,Radii const&R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool forcedzero(X const&x,Radii const&R){
 for(int a=0;a<2;a++){int o=a?5:0,n=a?4:5;
 if(x[o]+R[o]<=0||x[o+n-1]-R[o+n-1]>=256)return true;
 for(int j=1;j<n;j++)if(x[o+j]+R[o+j]<=x[o+j-1]-R[o+j-1])return true;}
 return false;
}
bool wholemin4(X const&x,Radii const&R){
 for(int a=0;a<2;a++){int o=a?5:0,n=a?4:5;
 if(x[o]-R[o]<16||256-x[o+n-1]-R[o+n-1]<16)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<16)return false;}
 return true;
}
void run(X const&x,Radii const&R,Stats&t,bool root){
 t.visited++;if(!root&&(wholemin4(x,R)||forcedzero(x,R))){t.interior++;return;}int z=test(x,R);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=max_element(R.begin(),R.end())-R.begin();
 if(R[k]==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:x)cout<<i<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;Radii r=R;r[k]/=2;
 X a=x,b=x;a[k]-=r[k];b[k]+=r[k];run(a,r,t,false);run(b,r,t,false);
}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Radii R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:banks[1]){auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}run(x,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### independent_boundary.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,5>; using E=array<int,12>;
struct Profile{Q x;vector<int> gaps;};vector<Profile>P[2];
struct Local{vector<Q> verts;vector<int16_t> mn;};
vector<Q>C[2];map<Q,int> idx[2];
struct Form{int a,b,h,ia,ib,k;};using Term=array<Form,4>;struct Shift{int p,r;array<Term,30>terms;};vector<Shift>S;
E endpoints(Q const&a,Q const&b){E e{};int ap=0,bp=0;for(int k=1;k<12;k++){if(k%2)ap++;else bp++;e[k]=(ap==6?256:ap?a[ap-1]:0)+(bp==5?256:bp?b[bp-1]:0);}return e;}
int intern(Q const&q,int b){auto it=idx[b].find(q);if(it!=idx[b].end())return it->second;int n=C[b].size();C[b].push_back(q);idx[b][q]=n;return n;}
Form form(int a,int b,int h,int p,int r){Q u{},v{},zero{};E c=endpoints(zero,zero);auto ev=[&](E const&e){return e[a]-e[b]+h*(e[p]-e[r]);};int k=ev(c);
 for(int j=0;j<5;j++){Q q{};q[j]=1;u[j]=ev(endpoints(q,zero))-k;if(j<4)v[j]=ev(endpoints(zero,q))-k;}return {a,b,h,intern(u,0),intern(v,1),k};}
void add(int b,vector<int> p,int end){Q x{};vector<int>g;int prev=0;for(int i=0;i<(int)p.size();i++){x[i]=4*(p[i]);g.push_back(p[i]-prev);prev=p[i];}g.push_back(end-prev);P[b].push_back({x,g});}
bool inherit(vector<int>const&g){return g.front()>=8&&g.back()>=8&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=12;});}
void setup(){vector<int>A{0,8,16,24,32,40,48,56,64},B{0,8,16,24,32,40,48,56,64};
 for(int a:A)for(int b:A)if(b>=a)for(int c:A)if(c>=b)for(int d:A)if(d>=c)for(int e:A)if(e>=d)add(0,{a,b,c,d,e},64);
 for(int a:B)for(int b:B)if(b>=a)for(int c:B)if(c>=b)for(int d:B)if(d>=c)add(1,{a,b,c,d},64);
 assert(P[0].size()==1287&&P[1].size()==495);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=0;out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
using Key=pair<Q,Q>;map<Key,unique_ptr<Local>>cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,Q const&R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=256,prev=0;
 for(int j=0;j<n;j++){int z=q[j];lo[j]=max(0,z-R[j]);hi[j]=min(K,z+R[j]);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,Q const&R,int b){Key k={q,R};auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int hint=0;
int test(Q const&a,Q const&b,Q const&Ra,Q const&Rb){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,Ra,0);if(A.verts.empty())return -1;auto&B=get(b,Rb,1);if(B.verts.empty())return -1;
 for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100){hint=kk;return 1;}}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});for(size_t k=0;k<rr.size()&&k<5;k++){auto&rk=rr[k];auto&s=S[rk.k];bool ok=true;for(auto&x:A.verts){for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool bankzero(Q const&p,Q const&R,int n){
 if(p[0]+R[0]<=0||p[n-1]-R[n-1]>=256)return true;
 for(int j=1;j<n;j++)if(p[j]+R[j]<=p[j-1]-R[j-1])return true;return false;
}
bool bankmin4(Q const&p,Q const&R,int n){
 if(p[0]-R[0]<16||256-p[n-1]-R[n-1]<16)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<16)return false;return true;
}
void run(Q const&a,Q const&b,Q const&Ra,Q const&Rb,Stats&t,bool root){
 t.visited++;if(!root&&((bankmin4(a,Ra,5)&&bankmin4(b,Rb,4))||bankzero(a,Ra,5)||bankzero(b,Rb,4))){t.interior++;return;}int z=test(a,b,Ra,Rb);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=max_element(Ra.begin(),Ra.end())-Ra.begin(),j=max_element(Rb.begin(),Rb.begin()+4)-Rb.begin();
 int R=max(Ra[k],Rb[j]);if(R==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:a)cout<<i<<",";for(int j=0;j<4;j++)cout<<b[j]<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;
 if(Ra[k]>=Rb[j]){Q r=Ra;r[k]/=2;Q x=a,y=a;x[k]-=r[k];y[k]+=r[k];run(x,b,r,Rb,t,false);run(y,b,r,Rb,t,false);}
 else{Q r=Rb;r[j]/=2;Q x=b,y=b;x[j]-=r[j];y[j]+=r[j];run(a,x,Ra,r,t,false);run(a,y,Ra,r,t,false);}
}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Q R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:P[1]){auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;t.canon++;bool f=!aa&&!bb;t.fixed+=f;t.full+=f?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){t.inherited++;continue;}run(u.x,v.x,R,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### matched_trial.py

```python
#!/usr/bin/env python3
import subprocess,json,time
from census import expected
rows=[0,90,301,650,674,712]
data=[]
for i in rows:
 record={'row':i}
 for mode in ('primary','independent'):
  t=time.monotonic();raw=subprocess.check_output(['./'+mode,str(i),str(i+1)],text=True)
  lines=raw.splitlines();r=json.loads(lines[-1])
  assert tuple(r[k] for k in ('canon','full','fixed','inherited'))==expected[i]
  assert r['visited']==r['canon']-r['inherited']+2*r['split']
  assert r['visited']==sum(r[k] for k in ('interior','empty','direct','couple','split','unresolved'))
  assert r['unresolved']==len(lines)-1
  r['elapsed_seconds']=time.monotonic()-t;r['residuals']=lines[:-1]
  record[mode]=r
 data.append(record);print(i,{m:(record[m]['visited'],record[m]['unresolved'],record[m]['elapsed_seconds']) for m in ('primary','independent')},flush=True)
 open('matched_trial.json','w').write(json.dumps(data,indent=2)+'\n')

```

### boundary_trial.py

```python
#!/usr/bin/env python3
import subprocess,time,json
from census import expected
prior={r['row']:r for r in json.load(open('matched_trial.json'))}
out=[]
for i in (0,90,301):
 record={'row':i}
 for mode in ('primary','independent'):
  t=time.monotonic();raw=subprocess.check_output(['./'+mode+'_boundary',str(i),str(i+1)],text=True);lines=raw.splitlines()
  r=json.loads(lines[-1]);old=prior[i][mode]
  assert tuple(r[k] for k in ('canon','full','fixed','inherited'))==expected[i]
  assert r['visited']==r['canon']-r['inherited']+2*r['split']
  assert r['visited']==sum(r[k] for k in ('interior','empty','direct','couple','split','unresolved'))
  assert len(lines)-1==r['unresolved']==old['unresolved']==0
  record[mode]={'baseline_nodes':old['visited'],'boundary_nodes':r['visited'],'baseline_seconds':old['elapsed_seconds'],'boundary_seconds':time.monotonic()-t,'root_canon':r['canon'],'inherited_leaves':r['interior']}
 out.append(record);print(record,flush=True);open('boundary_trial.json','w').write(json.dumps(out,indent=2)+'\n')

```


---

## Source: [reciprocal-quotient-reconstruction-large-witnesses.md](reciprocal-quotient-reconstruction-large-witnesses.md)

Source blob: `75f676c7e485cec767fa76729bcce5e63a6abe39`.

# Reciprocal quotient reconstruction gives gigantic finite collapse witnesses
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact reconstruction, bounded reduced-slope census, and polynomial degree obstruction. No infinite-family or unrestricted finiteness claim.

## Results
In the three-leaf price-one pattern n=2d+1, remainders (0,0,R;0), 1≤R≤6, write T=d+1, M=T(2T−3). The exact divisor equations are
\[
 ab=M,\quad K=4T-a-b,\quad Ke=M+R,
\]
where a,b are the zero-remainder diagonals and e is the third. Set a/T=u/v in lowest terms, T=vz and b=vw. Then
\[
 uw=2vz-3,\qquad L=4uv-u^2-2v^2,\qquad
 C=18v^4+9Lv^2+R L^2,qquad q=C/K\in\mathbb Z_{>0}.
\]
We prove the additional exact congruence
\[
 q\equiv 6uv^3\pmod L.
\tag{1}
\]
In combination with q dividing C, (1) gives an explicit reconstruction of T,a,b,e from the much smaller integers u,v,q,R; the remaining admissibility tests are direct.

A complete census of these reconstructed solutions over 1≤v≤10,000, 1≤q≤100, odd v≤u<2v and gcd(u,v)=1, with d≥16, gives six oriented hits, four of which lie far beyond the previous d≤9,999,999 census. The largest denominator is
\[
d=14,772,748,454,813,993,
\]
with primitive sharp gap 14,772,748,454,813,992 and eventual scaled gap zero. Its reduced slope is (u,v)=(5643,4502) and q=1. This is an explicitly specified finite large-dimensional lattice construction, not an assertion that we have materialized the enormous configuration or its modulus.

We also prove that any unbounded polynomial parameterization of reduced slopes u,v with fixed positive q, rational coefficients and infinitely many integer parameter values giving admissible solutions, must have common degree divisible by four. This excludes all other polynomial degrees for this fixed quotient ansatz but not arbitrary recurrence families.

## 1. Reciprocal identities and reconstruction
For an admissible solution, u,v are coprime and u,w are odd since uw=2vz−3. From the divisor equations,
\[
 uK=Lz+3v.
\tag{2}
\]
The earlier congruence implies K divides C. Multiplying (2) by q gives qLz=uC−3vq. Reducing modulo L yields L dividing 3v(6uv³−q). Because gcd(L,v)=1, and gcd(L,3)=1, this implies (1). The latter gcd follows directly: modulo three the homogeneous form 4uv−u²−2v²≡uv−u²+v² never vanishes for a nonzero pair (u,v) mod three. Moreover L is odd because u is odd, and gcd(u,L)=1 since any common divisor of u,L divides 2v². Hence gcd(L,6uv)=1.

For the reverse direction choose odd u, positive v with v≤u<2v and gcd(u,v)=1, a positive q, and R∈{1,...,6}, satisfying (1) and q|C. Put K=C/q. Since gcd(q,L)=1 by (1), the congruence
\[
 uqK=uC\equiv18uv^4\equiv3vq\pmod L
\]
implies L divides uK−3v. Thus
\[
 z=(uK-3v)/L,\quad T=vz,\quad d=T-1.
\]
Require z>0,d≥16. Reducing (2) modulo u, with L≡−2v² there and gcd(u,v)=1, proves 2vz≡3 mod u. Thus w=(2vz−3)/u is integral. Put a=uz,b=vw; then ab=T(2T−3) and (2) gives K=4T−a−b.

By (2), gcd(K,L)=1 since a common divisor divides 3v and L is coprime to 3v. Expanding L²(M+R) using Lz=uK−3v shows it is congruent to C modulo K. Since K divides C, we obtain K|M+R. Consequently e=(M+R)/K is integral. This proves the reconstruction equations. It remains to check a,b,e all between T and 2T−3, pairwise coprimality and coprimality with d, and positive dual condition
\[
\frac1a+\frac1b+\frac1T+\frac{1-R}{e}>0.
\]
These are precisely the prior admissibility conditions; when satisfied, the reconstructed instance gives the desired price-one atom.

An additional exact reciprocal identity is useful for future work. Put L'=4wz−w²−2z². Then wK=L'v+3z. Multiplying the two slope identities after subtracting their 3v,3z terms gives
\[
 T(LL'-9)=K((2T-3)K-3(a+b))=2TK(K-6).
\]
Therefore
\[
 LL'=2K(K-6)+9.
\tag{3}
\]
This is stronger than the earlier congruence LL'≡9 mod K. We do not yet have a uniform obstruction from it.

## 2. Exact restricted census
For each v≤10,000 and odd u in [v,2v) coprime to v, compute q modulo L using (1), then retain all positive q≤100 in that congruence class. For each q and R=1,...,6 test q|C and reconstruct. Two independent implementations were used:

- A direct modular residue scan in (u,v) with signed 128-bit arithmetic for reconstruction and exact cross-multiplied positivity.
- A norm-coordinate scan in (x,v), x=2v−u, x odd and 1≤x≤v, gcd(x,v)=1. Here L=2v²−x² and the independent residue expression is \(6uv^3\equiv3x^3(x-v)\pmod L\). This generated candidate triples for a separate arbitrary-precision Python rational reconstruction and verification.

Both enumerators gave 20,265,820 slopes, 320 positive quotient candidates, 87 cases with q|C, and six admissible oriented hits:

| d | a | b | e | R | u | v | q |
|---:|---:|---:|---:|---:|---:|---:|---:|
|1065610|1943173|1168733|1973903|5|31|17|4|
|4412449|6442177|6044450|7541761|3|73|50|51|
|7767152436|8180613023|14749177549|14824916407|5|277|263|20|
|54691956836|74271865653|80547596759|93550793537|5|789|581|80|
|307935067357163|436689936762300|434285279900441|525682878545267|5|3975|2803|8|
|14772748454813993|18516796874836821|23571473876864290|25670487726245503|5|5643|4502|1|

The first two lie in the earlier denominator census. The last four are new. This census is bounded by reduced slope and reciprocal quotient, **not** by a contiguous interval of d, and does not supersede the separate complete five-witness denominator census.

For the largest solution the reconstructed factors are
\[
z=3281374601247,\qquad w=5235778293395,
\]
and the exact positivity parameter is
\[
\delta=1573860452333272/5602175706156127076526156325450692192895749580635.
\]
The star-core theorem gives a primitive target of distinct support size d+2=14,772,748,454,813,995 on the exact modulus det(A)/d, where A is the explicit general star-core matrix with leaf offsets (a−d,b−d,e−d), core length d−2 and hub parameter E=4. The sharp gap is d−1. No direct huge configuration has been enumerated or deployed; the theorem is a symbolic certificate.

For each of the six solutions, the six-candidate theorem was replayed exactly and gives unique price-one parameter n=2d+1. Therefore the previous exact zero-gap argument applies to all six:
\[
L(\tau X)=I(\tau X)\iff
\tau\ge(d(2d+1)-1)((-\tau)\bmod d),
\]
with least nonnegative modular representative. The largest coefficient d(2d+1)−1 is 436468193818418450335340912022090.

## 3. Fixed-q polynomial degree obstruction
Suppose a positive integer q is fixed and reduced slopes u=u(x),v=v(x) are rational polynomials of an integer parameter x, giving admissible solutions at infinitely many distinct integer values with d unbounded. Then v must be unbounded; otherwise the reconstruction determines only finitely many possibilities (u also bounded, and R has six possibilities). Since v≤u<2v at these values, the two polynomials have the same positive degree m, with leading-ratio limit rational in [1,2].

The congruence (1) at these integer parameter values implies the polynomial divisibility
\[
 L(x)\mid 6u(x)v(x)^3-q \quad\hbox{in }\mathbb Q[x].
\tag{4}
\]
To justify passing from integer values to polynomials, divide the numerator by L in Q[x], obtaining a rational-polynomial quotient and a lower-degree remainder. The quotient takes values in a fixed denominator lattice (1/D)Z at integer x, for some positive integer D. The remainder divided by L tends to zero as |x|→∞. Since the total quotient is integral on the infinite set, the remainder ratio belongs to (1/D)Z and must be zero for all sufficiently large admissible values. Therefore the remainder polynomial vanishes identically.

Work over the real quadratic field F=Q(√2), and put λ=2+√2 (the other conjugate works as well). Then
\[
 L=-(u-(2+\sqrt2)v)(u-(2-\sqrt2)v).
\]
Because the leading ratio u/v is rational, u−λv has degree m. From (4), it divides the polynomial v⁴−q/(6λ) over F.

The polynomial Y⁴−q/(6λ) is irreducible over F. Indeed the positive constant c=q/(6λ) has field norm q²/72, which is not a rational square. Thus c cannot be a square in F; in particular the quartic has no linear root. If it factored into monic quadratics (Y²+AY+B)(Y²−AY+D), coefficient comparison gives A(D−B)=0. If A=0, then B+D=0 and c=B², impossible. If B=D, their product requires B²=−c, impossible over the real field. The quartic is therefore irreducible.

Let g be any irreducible factor of u−λv over F and ξ one of its roots. By (4), v(ξ) is a root of this irreducible quartic, so F(ξ) contains a degree-four extension F(v(ξ)) of F. By the field-degree tower, deg g=[F(ξ):F] is divisible by four. Summing all irreducible factor degrees with multiplicities proves m divisible by four.

This is an exact restriction on a fixed-q polynomial description of the **reduced slope integers** u,v, not on arbitrary polynomials in d and the original diagonals. It does not rule out common degree four or higher multiples, varying q, nonpolynomial families, or infinite solutions in general.

## 4. Independent census replay
The first block generates all candidates by the independent norm-coordinate residue calculation. Compile using C++17, save output as candidates.txt. Its loops use signed 64-bit arithmetic; the largest cubic-product expression is within 3·10^16. Expected stderr: 20265820 320.

```cpp
#include <iostream>
#include <numeric>
using namespace std;using ll=long long;
int main(){
 ll slopes=0,quotients=0;
 for(ll v=1;v<=10000;++v)
  for(ll x=1;x<=v;x+=2){
   if(gcd(x,v)!=1)continue;slopes++;
   ll L=2*v*v-x*x,n=3*x*x*x*(x-v);
   ll q0=(n%L+L)%L;if(!q0)q0=L;
   for(ll q=q0;q<=100;q+=L){
    cout<<2*v-x<<" "<<v<<" "<<q<<"\n";quotients++;
   }
  }
 cerr<<slopes<<" "<<quotients<<"\n";
}
```

The second block reconstructs using arbitrary precision integers and fractions, independently tests all six class candidates, and checks the reciprocal identities.

```python
from fractions import Fraction as F
from math import gcd
hits=[];divs=0;num=0
for row in open("candidates.txt"):
    u,v,q=map(int,row.split());num+=1;L=4*u*v-u*u-2*v*v
    assert (6*u*v**3-q)%L==0 and gcd(L,6*u*v*q)==1
    for R in range(1,7):
        C=18*v**4+9*L*v*v+R*L*L
        K,rem=divmod(C,q)
        if rem:continue
        divs+=1
        z,rem=divmod(u*K-3*v,L)
        assert rem==0
        if z<=0:continue
        T=v*z;d=T-1
        if d<16:continue
        w,rem=divmod(2*T-3,u);assert rem==0
        a=u*z;b=v*w;M=T*(2*T-3)
        assert a*b==M and K==4*T-a-b and gcd(L,K)==1
        e,rem=divmod(M+R,K);assert rem==0
        D=[a,b,e]
        if not all(T<=x<=2*T-3 and gcd(x,d)==1 for x in D):continue
        if any(gcd(D[i],D[j])!=1 for i in range(3) for j in range(i+1,3)):continue
        c=[x-d for x in D];delta=1-sum(F(v,d+v) for v in c)-F(1,T)
        if delta<=0:continue
        n=2*d+1
        assert [N for N in (d,d+1,d+2,2*d+1,2*d+2,2*d+3)
                if sum((v*N+1)//(d+v) for v in c)+(N+1)//T==N]==[n]
        assert n*delta==F(1,a)+F(1,b)+F(1,T)+F(1-R,e)
        assert [(divmod(v*n+1,d+v)) for v in c]==[(n-b,0),(n-a,0),(n-K,R)]
        Lp=4*w*z-w*w-2*z*z
        assert L*Lp==2*K*(K-6)+9
        hits.append((d,a,b,e,R,u,v,q,z,w))
        print(d,a,b,e,R,u,v,q,z,w,delta,d*n-1)
assert num==320 and divs==87
assert [a[0] for a in hits]==[1065610,4412449,7767152436,54691956836,
                              307935067357163,14772748454813993]
assert hits[-1][5:]==(5643,4502,1,3281374601247,5235778293395)
print("PASS all six reconstructed exact witnesses")
```

## RIP-13 continuation
Evidence gate: produce an explicit admissible infinite sequence satisfying q|C and q≡6uv³ mod L, or establish a stronger obstruction to the remaining fixed-q parameterizations and growth regimes. The next executable action is to inspect the norm-coordinate congruence at q=1 for an integer transformation or factorization that preserves admissibility, starting from (u,v)=(5643,4502).

Does the q=1 congruence L\mid 6uv³−1 admit an admissibility-preserving infinite recurrence or rational-polynomial parameterization of reduced slope degree four?


---

## Source: [odd-high-two-path-improvement.md](odd-high-two-path-improvement.md)

Source blob: `722bc33b819d4d81b09f8863604cce3bea91aaa0`.

# Odd next-denominator HIGH path families with smaller sharp-support moduli

**Group 13 collective research credit — constructive theorem.** This is a different denominator from the proved minimum-denominator two-sparse optimum. It provides explicit primitive sharp-support cyclic configurations that beat the preceding denominator-d two-path reference at some supports. It does not claim the smallest possible modulus at those supports, nor superiority over larger-column-support constructions such as the separate star-core family. No live or archived target data is used.

## 1. Construction and main result

Let D≥7 be odd, d=D−1, s=D+1=d+2. Choose an **odd** integer a with 1≤a<D and gcd(a,D)=1. Define u=−a^(-1) mod D in {1,…,D−1}, Q=2D−1, and
~~~text
U = Q^(D−5),
V = (2D−2)·((D+a)/2)·(D+1)·(D+u).
~~~
Assume gcd(Q,V)=1. There is a balanced multiset X on s distinct nonzero residues modulo
~~~text
m = D U V
~~~
with I(X)=1, L(X)=d and sharp floor gap d−1=s−3. Its optimal fractional cover has least denominator D=d+1, with the HIGH profile from the one-slack classification.

The explicit relation matrix is two disjoint upper-bidiagonal unit paths (no wraparound). The long block has D−4 ordinary coordinates, and the short block has five. Their deficit numerators h and diagonals are:
~~~text
h_L = (1 repeated D−4 times),
diag_L = (Q repeated D−5 times, D),

h_S = (1, 2, D−a, a, 1),
diag_S = (2D−2, (D+a)/2, D+1, D+u, D).
~~~
Let f_i=1−h_i/D and x=A f. The HIGH profile has one extra numerator 2, a complementary pair and D−2 ordinary ones altogether, so all f_i lie in (0,1), least denominator D, and sum f_i=D−1=d. Since D and a are odd, the exceptional diagonal (D+a)/2 is integral. Crucially it is **less than D**, unlike the allowed nonterminal diagonals in the minimum-denominator complementary theorem. Its position and the HIGH profile change the primitive box argument.

All row integrality congruences hold. The long rows are ordinary→ordinary and ordinary terminal. In the short path, the first two deficit sums are
~~~text
(2D−2)·1 + 2 = 2D,
((D+a)/2)·2 + (D−a) = 2D;
~~~
the next row gives (D+1)(D−a)+a=D(D−a+1); the fourth gives (D+u)a+1 divisible by D. The terminal gives D. Consequently x is positive integral, with
~~~text
x_L = (2D−2 repeated D−5 times, D−1),
x_S = (2D−3, (D+a)/2−1, a+1,
       D+u+1−[a(D+u)+1]/D, D−1).
~~~
Every coordinate is strictly below its diagonal (at the fourth row the deficit quotient is a+(au+1)/D ≥2). This yields a positive residual on all s coordinates.

## 2. Explicit cyclic residue lattice and injective labels

For a unit path with diagonal sequence D_i, assign signed local labels from its end: last label 1; previous label minus the next diagonal times the next label. The signed sum against every column except the first is exactly zero; the first column has signed sum equal to the path determinant up to the sign (−1)^(length−1).

The long path length D−4 and the short path length 5 are both odd. Their determinants are DU and DV. Let R_L,R_S be their signed local suffix-product labels just defined. Their first fractional cover entries are both (D−1)/D, so
~~~text
R_L · x_L = (D−1) U,
R_S · x_S = (D−1) V.
~~~
Define the full residue vector by the signed labels
~~~text
r = (V R_L, −U R_S), reduced modulo m=D U V.
~~~
Every column annihilates modulo m (the two first columns have signed sums +m and −m, respectively). The target signed dot product is exactly zero by the displayed cancellation. The final labels of each block are V and −U, and gcd(U,V)=1 by hypothesis; hence the residue map is surjective.

All labels are nonzero and distinct. Within each block the signed suffix-product magnitudes strictly decrease. The largest unscaled long magnitude is DU/Q<U, and the largest short magnitude is DV/(2D−2)<V. After scaling, both sets of signed magnitudes are less than UV=m/D. Therefore every label is nonzero modulo m and no modular equality can occur without signed equality, since the magnitude of a signed difference is less than 2m/D<m. Within blocks signed magnitudes differ. Across blocks a signed equality would force V R_Li=−U R_Sj, hence U divides a nonzero R_Li of magnitude <U, impossible. Thus all s support residues are distinct and nonzero.

The relation lattice Aℤˢ has index (DU)(DV)=D m. Since x=A f and f has exact denominator D, the class of x has exact order D modulo Aℤˢ. Therefore Aℤˢ+ℤx has index m. It lies in the displayed cyclic residue kernel, whose index is also m by surjectivity; hence
~~~text
Λ = A Z^s + Z x = {b : r·b ≡ 0 mod m}.
~~~
Every balanced vector b=Aλ has λ∈ℤ^s+ℤf. This is exact lattice equality. The raw block quotient need not be cyclic; the augmented quotient is cyclic by the explicit labels.

## 3. Analytic primitive-residual proof

Let y be a balanced integer submultiset of x. Write its unique rational coordinate vector λ=A^(-1)y. It lies in ℤˢ+ℤf, so all coordinates are integer multiples of 1/D and share one fractional class t f modulo the integer lattice, t∈{0,…,D−1}. The row box is 0≤y_i≤x_i.

### Long path

The terminal row gives 0≤λ_last≤f_last=(D−1)/D<1. On all other rows the diagonal is Q=2D−1>D.

Suppose the minimum over the long block is −t₀<0. It is an interior row, and t₀≥1/D. Its row nonnegativity forces the successor at least Q t₀>1; hence the maximum is an interior row too. With F=(D−1)/D, its upper row box gives max λ≤F(1+1/Q)+t₀/Q. Combining with max λ≥Q t₀ gives
~~~text
t₀ ≤ F/(Q−1) = 1/(2D),
~~~
contradiction. Thus all long coordinates are nonnegative. Any coordinate ≥1 would exceed the corresponding row's strict target upper bound x_i<D_i. Therefore they all lie in [0,1), and are uniquely their class fractional parts. In each class these ordinary fractional parts are at most (D−1)/D, so the long block alone permits all D classes, uniquely. It gives zero in class 0 and x_L in class 1.

### Short path, where the small exceptional diagonal occurs

Write the short coordinates as λ₁,…,λ₅. The terminal row forces 0≤λ₅≤(D−1)/D<1, so it is uniquely its fractional part.

Row 4 has diagonal D+u>D. Nonnegativity and λ₅<1 give λ₄>−1/D. Since λ₄ is an integer multiple of 1/D, λ₄≥0. The upper row bound x₄<D+u gives λ₄<1. Thus this coordinate too is its class fractional part. Row 3, diagonal D+1>D, gives the same conclusion for λ₃.

If t≠0, these two special coordinates are nonzero complementary fractions: λ₃+λ₄=1, because h₃=D−a and h₄=a, both coprime to D. Row 3 therefore gives
~~~text
y₃=(D+1)λ₃+λ₄ = D λ₃+1 ≤ x₃=a+1,
~~~
hence λ₃≤a/D=f₃. If strict inequality held, λ₄≥f₄+1/D. Then row 4 would give
~~~text
y₄−x₄ = (D+u)(λ₄−f₄)+(λ₅−f₅)
        ≥ (D+u)/D − (D−1)/D > 0,
~~~
contradiction. Thus λ₃=a/D. Since λ₃={t a/D} and gcd(a,D)=1, necessarily t=1.

In class 1, λ₃=f₃, λ₄=f₄, λ₅=f₅. The exceptional row 2 has diagonal (D+a)/2, which is **greater than a**, even though below D. Therefore its nonnegative inequality gives
~~~text
λ₂ ≥ −(a/D)/((D+a)/2) > −1/D.
~~~
It follows λ₂≥0, and its strict upper row bound with λ₃≥0 gives λ₂<1. Hence λ₂=f₂ exactly. Row 1 has diagonal >D, so the same argument fixes λ₁=f₁. Thus the entire short block equals f in class one.

In class zero, the terminal λ₅ is zero; working backwards through nonnegative successor coordinates, nonnegativity gives each preceding integer λ_i≥0 and strict row bound gives λ_i<1, hence zero. No other class survives.

The complete blocks share the same fractional class in Λ. Consequently the only feasible class zero vector is λ=0, and the only feasible class one vector is λ=f. Thus only y=0,x are possible. The target X is primitive, I(X)=1. This is an all-parameter analytic proof of primitivity for this family, not an inference from a small example.

## 4. Exact full dual and floor gap

The column equations Aᵀz=1 on either unit path are solved by the simple positive recurrence: first z=1/diag_first; each next z=(1−z_previous)/diag_current. Every diagonal is at least two and induction gives 0<z_i<1. For any nonempty nonnegative balanced vector b=Aλ supported on the chosen residues,
~~~text
z·b = sum λ_i
~~~
is a positive integer because λ∈ℤˢ+ℤf, and sum f=d is integer. Thus every nonempty balanced atom has price at least one; z is a feasible dual for the **full** primitive-atom configuration LP. Each column of A is nonzero balanced of price one, hence itself primitive (a proper balanced decomposition would have price at least two). The fractional cover f therefore gives a valid primal objective d, and z·x=d is its matching dual cost. Thus L(X)=d exactly and the floor gap is d−1=s−3.

## 5. Explicit strict improvements

The previously proved exact minimum-denominator sparse reference in support s=d+2 is
~~~text
M_d = d(d+1)(2d−1)^(d−3) · min_{v unit mod d} (d+v)(d+w),
w = −v^(-1) mod d.
~~~
The new modulus belongs to denominator D=d+1, outside that minimum-denominator theorem. Exact comparisons produce these strict improvements:

| D | support s | a,u | new factored modulus | prior reference minimizing pair | ratio m/M_d |
|---:|---:|---|---|---|---:|
| 31 | 32 | 5,6 | 31·61^26·1278720 | 7,17 | <0.988385 |
| 85 | 86 | 7,12 | 85·169^80·64466976 | 5,67 | <0.886326 |
| 91 | 92 | 9,10 | 91·181^86·83628000 | 17,37 | <0.993266 |

Each gcd condition gcd(2D−1,V)=1 holds. In D=31 the ratio simplifies exactly to
~~~text
1152·61^26/(47·59^27) < 1.
~~~
The new modulus is 1039232839759237928128870931978188972797811855964939520 versus prior reference 1051445689447580349367285990537976494578405769021988130. The other two comparisons are also exact integer inequalities in the verifier; decimal ratios in the table are only concise displays.

These are improvements relative to the **proved denominator-minimum two-sparse model reference**, not global or all-topology record claims. In particular a separate dense star-core relation model is outside the reference class.

## 6. Exact independent checks

The standalone verifier constructs the specified labels and residuals, verifies congruence relations, determinant/index, order, coordinate distinctness and explicit positive dual. It also independently checks the short-block primitivity conclusion in two ways.

- For every short fractional class j, enumerate all five integer parts in {-1,0,1} consistent with −1<λ<2. This interval is independently justified by the min/max row-box inequality with minimum diagonal ≥2 and F<1; terminal rows have no negative coordinates. Test each short row exactly. Only classes zero and one survive, with one vector each.
- Independently enumerate all local short-block submultisets by residue meet-in-the-middle modulo V: the short A block has cyclic raw quotient DV, adjoining its x_short of order D gives exact kernel mod V. Thus this direct residue enumeration tests primitive short residual without using the fractional coordinate argument. Count all zero-sum combinations, require exactly two (empty and full).

For D=31, a separate dedicated replay checks 7,322 exact short-coordinate choices, direct short-box split 1,080×7,161 partial choices and confirms exactly two balanced vectors, verifies all 31 long fractional classes, explicit labels and dual. The general verifier independently checks 81 eligible small family cases through D≤41, with 533,304 short-coordinate choices all exact. The strict-improvement parameter search checks every odd D from 7 through 999 and odd unit a: 101,327 parameters, 52,985 meeting the gcd condition. Its exact minimum over this **particular** family beats the previous reference at precisely D=31,85,91 in this bounded scan. Each winner is independently constructed, has its short-block all-class primitive check replayed (7,322; 20,444; 21,902 choices), and direct short residue meet-in-the-middle confirms exactly two zero-sum choices (left/right counts 1080/7161; 7728/69615; 9000/93093). All replay checks pass.

No general optimum for next-denominator profiles is shown, and the bounded search is not evidence that these are the only future winning denominators.

## Next falsifiable question

Can the even-denominator HIGH profile, or a different short-path ordering of the odd-denominator HIGH profile, yield a larger and more systematic modulus improvement than this five-row block? Evidence required: an explicit cyclic augmented quotient with distinct labels, analytic or independently exhaustive primitive short-block certificate, positive exact full dual and exact modulus comparison. The next executable action is to index the small HIGH-profile short paths with their exceptional numerator-2 row, including even-D divisibility/edge-weight constraints, then search factored product savings under exact cyclicity and prove any winning local box analytically. No larger improvement is claimed here.

## Appendix: general verifier and independent D=31 replay

Both scripts use Python 3 standard library. Complete source and recorded aggregate output follow.

~~~python
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import gcd,prod
import json

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def path(di,f):return [di[i]*f[i]+(f[i+1] if i+1<len(di) else 0) for i in range(len(di))]
def labels(di):
    r=[0]*len(di);r[-1]=1
    for i in range(len(di)-2,-1,-1):r[i]=-di[i+1]*r[i+1]
    return r
def dual(di):
    z=[]
    for i,t in enumerate(di):z.append(F(1 if i==0 else 1-z[-1],t))
    assert all(0<v<1 for v in z)
    assert all(di[i]*v+(z[i-1] if i else 0)==1 for i,v in enumerate(z))
    return z

def construct(D,a):
    assert D>=7 and D%2 and a%2 and gcd(D,a)==1 and 1<=a<D
    u=(-pow(a,-1,D))%D;Q=2*D-1
    hL=[1]*(D-4);hS=[1,2,D-a,a,1]
    DL=[Q]*(D-5)+[D];DS=[2*D-2,(D+a)//2,D+1,D+u,D]
    U=Q**(D-5);V=prod(DS[:-1])
    if gcd(U,V)!=1:return None
    m=D*U*V;assert prod(DL)*prod(DS)==D*m
    fL=[1-F(v,D) for v in hL];fS=[1-F(v,D) for v in hS]
    xL=path(DL,fL);xS=path(DS,fS)
    assert all(v.denominator==1 and 0<v<di for X,DI in [(xL,DL),(xS,DS)] for v,di in zip(X,DI))
    xL=list(map(int,xL));xS=list(map(int,xS));assert sum(fL)+sum(fS)==D-1
    assert xS==[2*D-3,(D+a)//2-1,a+1,D+u+1-(a*(D+u)+1)//D,D-1]
    rL=labels(DL);rS=labels(DS);r=[V*t for t in rL]+[-U*t for t in rS]
    assert dot(rL,xL)==(D-1)*U and dot(rS,xS)==(D-1)*V
    assert dot(r,xL+xS)==0 and gcd(m,*r)==1
    assert len(set(v%m for v in r))==D+1 and all(v%m for v in r)
    for di,r0 in [(DL,r[:len(DL)]),(DS,r[len(DL):])]:
        assert all((di[j]*r0[j]+(r0[j-1] if j else 0))%m==0 for j in range(len(di)))
    zL=dual(DL);zS=dual(DS);assert dot(zL,xL)+dot(zS,xS)==D-1
    return dict(D=D,a=a,u=u,U=U,V=V,m=m,hS=hS,DS=DS,xS=xS,rS=rS)

def short_check(z):
    D=z['D'];h=z['hS'];di=z['DS'];x=z['xS'];checks=0;counts={}
    for j in range(D):
        g=[(-j*a)%D for a in h];good=[]
        for k in product((-1,0,1),repeat=5):
            v=[a+D*b for a,b in zip(g,k)]
            if not all(-D<t<2*D for t in v):continue
            checks+=1;y=path(di,v);assert all(w%D==0 for w in y)
            if all(0<=a<=D*b for a,b in zip(y,x)):good.append(v)
        if j==0:assert good==[[0]*5]
        elif j==1:assert good==[[D-a for a in h]]
        else:assert not good
        counts[j]=len(good)
    return checks,counts

def direct_short(z):
    x=z['xS'];r=z['rS'];m=z['V']
    def hist(x,r):return Counter(dot(y,r)%m for y in product(*(range(v+1) for v in x)))
    a=hist(x[:2],r[:2]);b=hist(x[2:],r[2:])
    total=sum(n*b.get((-k)%m,0) for k,n in a.items())
    assert total==2 and dot(x,r)%m==0
    return prod(v+1 for v in x[:2]),prod(v+1 for v in x[2:]),total

def ref(D):
    d=D-1
    P,a,u=min(((d+a)*(d+(-pow(a,-1,d))%d),a,(-pow(a,-1,d))%d) for a in range(1,d) if gcd(a,d)==1)
    return d*(d+1)*P*(2*d-1)**(d-3),(a,u)

def main():
    S=Counter();wins=[]
    for D in range(7,1001,2):
        M,pair=ref(D);best=None;arg=None
        for a in range(1,D,2):
            if gcd(D,a)!=1:continue
            u=(-pow(a,-1,D))%D;V=(2*D-2)*((D+a)//2)*(D+1)*(D+u);S['param_candidates']+=1
            if gcd(2*D-1,V)!=1:continue
            S['coprime_cases']+=1
            m=D*(2*D-1)**(D-5)*V
            if best is None or m<best:best=m;arg=a
            if D<=41:
                z=construct(D,a);assert z['m']==m
                n,_=short_check(z);S['independent_small_family_checks']+=1;S['short_integer_checks']+=n
        if best is not None and best<M:
            z=construct(D,arg);n,cts=short_check(z);l,r,tot=direct_short(z)
            z.update(reference=M,old_pair=pair,ratio=str(F(best,M)),short_checks=n,short_class_counts=cts,mitm_left=l,mitm_right=r,mitm_zero=tot)
            wins.append(z)
    print(json.dumps(dict(stats=dict(S),wins=wins),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "stats": {
    "param_candidates": 101327,
    "coprime_cases": 52985,
    "independent_small_family_checks": 81,
    "short_integer_checks": 533304
  },
  "wins": [
    {
      "D": 31,
      "a": 5,
      "u": 6,
      "U": 26216560304236644107032206903934907003722771561,
      "V": 1278720,
      "m": 1039232839759237928128870931978188972797811855964939520,
      "hS": [
        1,
        2,
        26,
        5,
        1
      ],
      "DS": [
        60,
        18,
        32,
        37,
        31
      ],
      "xS": [
        59,
        17,
        6,
        32,
        30
      ],
      "rS": [
        660672,
        -36704,
        1147,
        -31,
        1
      ],
      "reference": 1051445689447580349367285990537976494578405769021988130,
      "old_pair": [
        7,
        17
      ],
      "ratio": "30201477470480614011301102353333012868288632838272/30556398995861097046419238318453254710212315286893",
      "short_checks": 7322,
      "short_class_counts": {
        "0": 1,
        "1": 1,
        "2": 0,
        "3": 0,
        "4": 0,
        "5": 0,
        "6": 0,
        "7": 0,
        "8": 0,
        "9": 0,
        "10": 0,
        "11": 0,
        "12": 0,
        "13": 0,
        "14": 0,
        "15": 0,
        "16": 0,
        "17": 0,
        "18": 0,
        "19": 0,
        "20": 0,
        "21": 0,
        "22": 0,
        "23": 0,
        "24": 0,
        "25": 0,
        "26": 0,
        "27": 0,
        "28": 0,
        "29": 0,
        "30": 0
      },
      "mitm_left": 1080,
      "mitm_right": 7161,
      "mitm_zero": 2
    },
    {
      "D": 85,
      "a": 7,
      "u": 12,
      "U": 17019091339299243249937504722072749606507551708779196027375507115726426737901805724288862136675319788307329044899407678579812295906343018100162865372568208504490934514404899830401,
      "V": 64466976,
      "m": 93259394997555034570010065065508802626622201285433330665669533618476005881636289998673378856750307649736361283738808164483740235999424655628615028235489789261871102242405548190153553676960,
      "hS": [
        1,
        2,
        78,
        7,
        1
      ],
      "DS": [
        168,
        46,
        86,
        97,
        85
      ],
      "xS": [
        167,
        45,
        8,
        90,
        84
      ],
      "rS": [
        32617220,
        -709070,
        8245,
        -85,
        1
      ],
      "reference": 105220249839157458802301932815634052060497792374786732560626740104466754484426290789658530722999356878028915589398390124256949728150119706702704061926573573195125352604860954194243421962820,
      "old_pair": [
        5,
        67
      ],
      "ratio": "13061539915623954421570037124020840704008711664626516899953716193063866369977071428385627290861387626013495978114679014633577063865465638043223393310292687571690630566163242043438873064/14736729669349784145980662859332500288585124982463127809611588249925315754121329242249093938795428134177719270223864163061197440917383712423347907832853441623967136219168200867541095513",
      "short_checks": 20444,
      "short_class_counts": {
        "0": 1,
        "1": 1,
        "2": 0,
        "3": 0,
        "4": 0,
        "5": 0,
        "6": 0,
        "7": 0,
        "8": 0,
        "9": 0,
        "10": 0,
        "11": 0,
        "12": 0,
        "13": 0,
        "14": 0,
        "15": 0,
        "16": 0,
        "17": 0,
        "18": 0,
        "19": 0,
        "20": 0,
        "21": 0,
        "22": 0,
        "23": 0,
        "24": 0,
        "25": 0,
        "26": 0,
        "27": 0,
        "28": 0,
        "29": 0,
        "30": 0,
        "31": 0,
        "32": 0,
        "33": 0,
        "34": 0,
        "35": 0,
        "36": 0,
        "37": 0,
        "38": 0,
        "39": 0,
        "40": 0,
        "41": 0,
        "42": 0,
        "43": 0,
        "44": 0,
        "45": 0,
        "46": 0,
        "47": 0,
        "48": 0,
        "49": 0,
        "50": 0,
        "51": 0,
        "52": 0,
        "53": 0,
        "54": 0,
        "55": 0,
        "56": 0,
        "57": 0,
        "58": 0,
        "59": 0,
        "60": 0,
        "61": 0,
        "62": 0,
        "63": 0,
        "64": 0,
        "65": 0,
        "66": 0,
        "67": 0,
        "68": 0,
        "69": 0,
        "70": 0,
        "71": 0,
        "72": 0,
        "73": 0,
        "74": 0,
        "75": 0,
        "76": 0,
        "77": 0,
        "78": 0,
        "79": 0,
        "80": 0,
        "81": 0,
        "82": 0,
        "83": 0,
        "84": 0
      },
      "mitm_left": 7728,
      "mitm_right": 69615,
      "mitm_zero": 2
    },
    {
      "D": 91,
      "a": 9,
      "u": 10,
      "U": 144662990526783284497871756027788737870790846485064946319603415930324594307088277604241782652974236491595734510075644656807493730719387299737853373336531855455850953196251478876634009768663717481,
      "V": 83628000,
      "m": 1100906768031418758954909748391364407929923218796624031104237296535327850716899241633365393772966579888044295790383147033714234799846683820325425373390261226733633219764546799470058556172976652260597188000,
      "hS": [
        1,
        2,
        82,
        9,
        1
      ],
      "DS": [
        180,
        50,
        92,
        101,
        91
      ],
      "xS": [
        179,
        49,
        10,
        92,
        90
      ],
      "rS": [
        42278600,
        -845572,
        9191,
        -91,
        1
      ],
      "reference": 1108370850706137923085952609441010638054911118579081573545726776544192731829291208326413197834945386455678525272550889221702466797020920695896789368251172795292928742043497819770562168062253026779118892690,
      "old_pair": [
        17,
        37
      ],
      "ratio": "134420850797487027955422435701021295229538854553922348120175494082457613030146427549861464441143660547990756506762289015105523174584454678916413354504305400089576705709956874172168321877042326283345200/135332216203435643844438658051405450311954959533465393595326834742880675437031893568548620004266835953074301010079473653443524639440893857862855844719312917618184217587728671522657163377564472134202551",
      "short_checks": 21902,
      "short_class_counts": {
        "0": 1,
        "1": 1,
        "2": 0,
        "3": 0,
        "4": 0,
        "5": 0,
        "6": 0,
        "7": 0,
        "8": 0,
        "9": 0,
        "10": 0,
        "11": 0,
        "12": 0,
        "13": 0,
        "14": 0,
        "15": 0,
        "16": 0,
        "17": 0,
        "18": 0,
        "19": 0,
        "20": 0,
        "21": 0,
        "22": 0,
        "23": 0,
        "24": 0,
        "25": 0,
        "26": 0,
        "27": 0,
        "28": 0,
        "29": 0,
        "30": 0,
        "31": 0,
        "32": 0,
        "33": 0,
        "34": 0,
        "35": 0,
        "36": 0,
        "37": 0,
        "38": 0,
        "39": 0,
        "40": 0,
        "41": 0,
        "42": 0,
        "43": 0,
        "44": 0,
        "45": 0,
        "46": 0,
        "47": 0,
        "48": 0,
        "49": 0,
        "50": 0,
        "51": 0,
        "52": 0,
        "53": 0,
        "54": 0,
        "55": 0,
        "56": 0,
        "57": 0,
        "58": 0,
        "59": 0,
        "60": 0,
        "61": 0,
        "62": 0,
        "63": 0,
        "64": 0,
        "65": 0,
        "66": 0,
        "67": 0,
        "68": 0,
        "69": 0,
        "70": 0,
        "71": 0,
        "72": 0,
        "73": 0,
        "74": 0,
        "75": 0,
        "76": 0,
        "77": 0,
        "78": 0,
        "79": 0,
        "80": 0,
        "81": 0,
        "82": 0,
        "83": 0,
        "84": 0,
        "85": 0,
        "86": 0,
        "87": 0,
        "88": 0,
        "89": 0,
        "90": 0
      },
      "mitm_left": 9000,
      "mitm_right": 93093,
      "mitm_zero": 2
    }
  ]
}
~~~

~~~python
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import gcd,prod
import json

D=31;d=30;s=32
hL=[1]*27;hS=[1,2,26,5,1]
DL=[61]*26+[31];DS=[60,18,32,37,31]
def path_product(di,f):
    return tuple(di[i]*f[i]+(f[i+1] if i+1<len(di) else 0) for i in range(len(di)))
def signed_labels(di):
    r=[0]*len(di);r[-1]=1
    for i in range(len(di)-2,-1,-1):r[i]=-di[i+1]*r[i+1]
    return r
def dot(a,b):return sum(x*y for x,y in zip(a,b))
fL=[1-F(h,D) for h in hL];fS=[1-F(h,D) for h in hS]
xL=path_product(DL,fL);xS=path_product(DS,fS)
assert all(v.denominator==1 and 0<v<di for X,DI in [(xL,DL),(xS,DS)] for v,di in zip(X,DI))
xL=list(map(int,xL));xS=list(map(int,xS))
assert xL==[60]*26+[30] and xS==[59,17,6,32,30]
assert sum(fL)+sum(fS)==d
U=61**26;V=60*18*32*37;m=D*U*V
assert prod(DL)==D*U and prod(DS)==D*V and gcd(U,V)==1
rL=signed_labels(DL);rS=signed_labels(DS);r=[V*v for v in rL]+[-U*v for v in rS]
assert dot(rL,xL)==d*U and dot(rS,xS)==d*V
assert dot(r,xL+xS)==0 and gcd(m,*r)==1
assert len({v%m for v in r})==s and all(v%m for v in r)
for di,h,r0 in [(DL,hL,r[:len(DL)]),(DS,hS,r[len(DL):])]:
    for j in range(len(di)):assert (di[j]*r0[j]+(r0[j-1] if j>0 else 0))%m==0
# Independent exact short-box replay in fractional coordinates:
# if 0<=A lambda<=x and lambda fractional class j, min t<1,max<2.
checks=0;classes={}
for j in range(D):
    g=[(-j*h)%D for h in hS];good=[]
    for z in product((-1,0,1),repeat=len(DS)):
        v=[a+D*b for a,b in zip(g,z)]
        if not all(-D<t<2*D for t in v):continue
        checks+=1
        L=path_product(DS,v);assert all(w%D==0 for w in L)
        if all(0<=t<=D*w for t,w in zip(L,xS)):good.append(v)
    classes[j]=good
assert classes[0]==[[0]*5] and classes[1]==[[D-h for h in hS]]
assert all(not classes[j] for j in range(2,D))
# Separate direct residue meet-in-the-middle on the local short path
# kernel mod V. This does not use rational-coordinate class enumeration.
def hist(x,r,m):
    return Counter(dot(y,r)%m for y in product(*(range(v+1) for v in x)))
left=hist(xS[:2],rS[:2],V);right=hist(xS[2:],rS[2:],V)
zero=sum(n*right.get((-k)%V,0) for k,n in left.items())
assert zero==2 and dot(xS,rS)%V==0
# Long path class identity: unique g_j=(D-j)/D for all ordinary rows;
# no negative coordinate can meet its nonterminal diagonal 61 and max bound.
for j in range(D):
    g=F((-j)%D,D);y=path_product(DL,[g]*len(DL))
    assert all(t.denominator==1 and 0<=t<=u for t,u in zip(y,xL))
# Explicit positive full dual recurrence, exactly A^T z=one.
def dual(di):
    z=[]
    for i,t in enumerate(di):z.append(F(1 if i==0 else 1-z[-1],t))
    assert all(0<v<1 for v in z)
    assert all(di[i]*v+(z[i-1] if i else 0)==1 for i,v in enumerate(z))
    return z
zL=dual(DL);zS=dual(DS)
assert dot(zL,xL)+dot(zS,xS)==d
# Exact denominator-minimum two-path reference at d=30.
pairs=[((d+a)*(d+(-pow(a,-1,d))%d),a,(-pow(a,-1,d))%d) for a in range(1,d) if gcd(a,d)==1]
P,a,u=min(pairs);assert (P,a,u)==(1739,7,17)
ref=d*(d+1)*P*(2*d-1)**(d-3)
assert m<ref and F(m,ref)==F(1152*61**26,47*59**27)
print(json.dumps(dict(D=D,s=s,modulus=m,reference=ref,ratio=str(F(m,ref)),U=U,V=V,short_box_coordinate_checks=checks,short_class_counts={j:len(v) for j,v in classes.items()},short_residue_mitm_left=prod(v+1 for v in xS[:2]),short_residue_mitm_right=prod(v+1 for v in xS[2:]),short_residue_box_zero_count=zero,long_classes_feasible=D,dual_cost=d,minimum_old_pair=[a,u],h_short=hS,diag_short=DS,x_short=xS,labels_short_signed=rS),indent=2))
~~~

~~~json
{
  "D": 31,
  "s": 32,
  "modulus": 1039232839759237928128870931978188972797811855964939520,
  "reference": 1051445689447580349367285990537976494578405769021988130,
  "ratio": "30201477470480614011301102353333012868288632838272/30556398995861097046419238318453254710212315286893",
  "U": 26216560304236644107032206903934907003722771561,
  "V": 1278720,
  "short_box_coordinate_checks": 7322,
  "short_class_counts": {
    "0": 1,
    "1": 1,
    "2": 0,
    "3": 0,
    "4": 0,
    "5": 0,
    "6": 0,
    "7": 0,
    "8": 0,
    "9": 0,
    "10": 0,
    "11": 0,
    "12": 0,
    "13": 0,
    "14": 0,
    "15": 0,
    "16": 0,
    "17": 0,
    "18": 0,
    "19": 0,
    "20": 0,
    "21": 0,
    "22": 0,
    "23": 0,
    "24": 0,
    "25": 0,
    "26": 0,
    "27": 0,
    "28": 0,
    "29": 0,
    "30": 0
  },
  "short_residue_mitm_left": 1080,
  "short_residue_mitm_right": 7161,
  "short_residue_box_zero_count": 2,
  "long_classes_feasible": 31,
  "dual_cost": 30,
  "minimum_old_pair": [
    7,
    17
  ],
  "h_short": [
    1,
    2,
    26,
    5,
    1
  ],
  "diag_short": [
    60,
    18,
    32,
    37,
    31
  ],
  "x_short": [
    59,
    17,
    6,
    32,
    30
  ],
  "labels_short_signed": [
    660672,
    -36704,
    1147,
    -31,
    1
  ]
}
~~~


---

## Source: [fixed-reciprocal-quotient-resultant-obstruction.md](fixed-reciprocal-quotient-resultant-obstruction.md)

Source blob: `72b4557b0c328836da95584e1e8205c9af1e3b6b`.

# A resultant obstruction excludes all fixed-quotient polynomial slope families
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact algebraic obstruction strengthening the previous degree-divisibility result. No unrestricted finiteness or external priority claim.

## Result
For the three-leaf dense-collapse pattern n=2d+1 with remainders (0,0,R;0), fix any positive integer reciprocal quotient q. Let u,v be the coprime reduced-slope integers defined by a/(d+1)=u/v, so v≤u<2v. From the exact reconstruction theorem,
\[
 L=4uv-u^2-2v^2\quad\text{divides}\quad 6uv^3-q.
\tag{1}
\]

There do not exist rational polynomials u(x),v(x) in an integer parameter x, realizing admissible solutions for unbounded d at infinitely many distinct integer x with this fixed q. This includes every polynomial degree, not just degrees that fail the earlier multiple-of-four necessary condition. It also excludes rational functions of an integer parameter that take the required integral values at infinitely many integer x.

In particular the very large q=1 integer witness with reduced slope (5643,4502) does not extend into such a polynomial slope family. It may still be part of a nonpolynomial recurrence or another infinite family; this theorem makes no assertion of finiteness over all integer pairs u,v.

## 1. From integer divisibility to polynomial divisibility
Suppose a proposed rational-polynomial family realizes infinitely many admissible parameter values with d unbounded. Then v must be unbounded: if v were bounded along those values, u would be bounded by the ratio interval, and the reconstruction with fixed q and R∈{1,...,6} would give only finitely many d.

Since v≤u<2v on that infinite set, u and v have the same positive degree m, and their leading-coefficient ratio is rational within [1,2]. Consequently the polynomial L has degree 2m (its leading coefficient is nonzero).

The pointwise integer divisibility (1) implies
\[
 L(x)\mid6u(x)v(x)^3-q\quad\text{in }\mathbb Q[x].
\tag{2}
\]
Indeed perform polynomial division in Q[x]. The quotient polynomial takes values in a fixed lattice (1/D)Z at all integer x, for some positive integer D. The rational remainder term tends to zero as |x|→∞. At each admissible x, the total quotient is integral, so the remainder term belongs to (1/D)Z. For all sufficiently large admissible |x| it is smaller than 1/D in absolute value and hence zero. Thus the remainder polynomial vanishes at infinitely many values and is identically zero.

## 2. Resultant and conjugation
Let F=Q(√2), with field conjugation σ, and write
\[
 \lambda=2+\sqrt2,\quad\lambda'=2-\sqrt2,\quad
 g=u-\lambda v,\quad g^\sigma=u-\lambda' v.
\]
The leading-coefficient ratio of u,v is rational, so both g and its conjugate have degree m. Let k∈F be the nonzero leading coefficient of g. They satisfy
\[
 L=-g g^\sigma.
\]
By (2), at every root ξ of g (with multiplicities understood), u(ξ)=λv(ξ) and
\[
 v(\xi)^4=c:=\frac{q}{6\lambda}\ne0.
\]
At those same roots,
\[
 g^\sigma(\xi)=(\lambda-\lambda')v(\xi)=2\sqrt2\,v(\xi).
\]
In particular g and its conjugate have no common root. Their resultant \(\mathcal R=\operatorname{Res}(g,g^\sigma)\) is nonzero. Using the defining root-product formula for the resultant and raising to the fourth power gives the exact identity
\[
\mathcal R^4
= k^{4m}\prod_{g(\xi)=0} g^\sigma(\xi)^4
= k^{4m}(2\sqrt2)^{4m}c^m.
\tag{3}
\]
Conjugation interchanges the two polynomials. By the standard sign identity of resultants,
\[
\sigma(\mathcal R)=\operatorname{Res}(g^\sigma,g)=(-1)^{m^2}\mathcal R.
\]
Therefore \(\sigma(\mathcal R^4)=\mathcal R^4\). Apply σ to (3) and divide the two nonzero expressions, obtaining
\[
\left((k/\sigma(k))^4\frac{c}{\sigma(c)}\right)^m=1.
\]
The quantity inside parentheses is strictly positive in the real field F, since c and σ(c) are positive. As m≥1, it must equal one. Hence
\[
 (k/\sigma(k))^4=\frac{\sigma(c)}c
 =\frac{\lambda}{\lambda'}=3+2\sqrt2=(1+\sqrt2)^2.
\]
The square of a nonzero real number is positive, so this requires
\[
 (k/\sigma(k))^2=1+\sqrt2.
\]
Take the field norm from F to Q. The left side has norm one, since k/σ(k) has norm one, whereas the right side has norm (1+√2)(1−√2)=−1. This contradiction proves the theorem. No assumption about m being a multiple of four was necessary.

## 3. Rational functions of an integer parameter
If u(x),v(x) are rational functions in Q(x) taking integral values at infinitely many integer x, divide their numerator polynomials by their denominator polynomials. For each function the polynomial quotient takes values in a fixed denominator lattice at integer x; the proper rational-function remainder tends to zero as |x|→∞. The same discreteness argument as in Section 1 forces this remainder to be identically zero. Thus any such rational functions are already polynomials and are covered by the obstruction.

The proof does **not** extend directly to rational parameter values of unbounded denominator, varying q, nonpolynomial sequences, or integer recurrences. It does not answer whether any fixed-q congruence has infinitely many admissible integer solutions.

## 4. Exact replay and witnessed consistency
The following small symbolic replay checks the field identities used in the contradiction and verifies that the known finite q=1 witness satisfies (1). The general resultant argument above is algebraic, rather than an inference from the finite checks.

```python
import sympy as S
r=S.sqrt(2);lam=2+r;lamp=2-r
assert S.simplify(lam/lamp-(1+r)**2)==0
assert S.expand((1+r)*(1-r))==-1
# The polynomial factorization is exact.
u,v=S.symbols("u v")
assert S.expand(4*u*v-u*u-2*v*v+(u-lam*v)*(u-lamp*v))==0
# A generic field coefficient has norm-one conjugate quotient.
a,b=S.symbols("a b")
k=a+b*r;ks=a-b*r
assert S.cancel((k/ks)**2*(ks/k)**2)==1
# The known q=1 witness is a finite solution, not contradicted.
u,v,q=5643,4502,1
L=4*u*v-u*u-2*v*v
assert (6*u*v**3-q)%L==0
print("PASS exact field identities and finite congruence witness")
```

## RIP-13 continuation
The evidence gate for an infinite fixed-q family is now a genuinely nonpolynomial admissible recurrence, parameterization at rational values of unbounded denominator, or an arithmetic existence theorem. The next executable action is to exploit the norm-coordinate resultant congruence at q=1: with x=2v−u and L=2v²−x², derive L dividing 9x⁸−12x⁴+2 from L|3x³(x−v)−1, and investigate whether its factorization or modular constraints permit an unbounded integer construction.

Does the q=1 norm-coordinate divisor condition, together with the exact reconstruction, admit an infinite integer recurrence despite the resultant obstruction to every polynomial slope family?


---

## Source: [fixed-q-curve-finiteness-laurent-resultant.md](fixed-q-curve-finiteness-laurent-resultant.md)

Source blob: `9de2b22631213784312ac8d1bef901a57312b3a8`.

# Every fixed-quotient algebraic curve contains only finitely many admissible slopes
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact application of classical Siegel finiteness and conjugate Laurent resultants. No global finiteness or proof of infinite existence.

## Result
Fix a positive integer reciprocal quotient q. Let u,v be the reduced slope integers of an admissible three-leaf dense-collapse construction with n=2d+1 and remainders (0,0,R;0). They satisfy
\[
 v\le u<2v,\quad v>0,\qquad
 L=4uv-u^2-2v^2\mid6uv^3-q.
\tag{1}
\]
For **every nonzero polynomial P(U,V)∈Q[U,V]**, only finitely many distinct integer pairs u,v obey (1) and P(u,v)=0. In fact the proof needs only the displayed inequalities and congruence, not coprimality or the remaining reconstruction conditions.

Consequently if there are infinitely many admissible reduced-slope pairs for any fixed q, they must be Zariski dense in the slope plane: no polynomial curve, finite union of algebraic curves, rational-function parameterization, or algebraic-curve-bound Pell-style family can contain infinitely many of them. This theorem does not rule out an infinite sequence with no such invariant curve. The fixed-q global existence question remains open.

## 1. Reduce the curve to at most two poles
Assume for contradiction that a nonzero rational polynomial curve contains infinitely many pairs obeying (1). Select an irreducible component over Q containing infinitely many such rational points. It is geometrically irreducible: otherwise rational points lie in intersections of distinct Galois-conjugate components, and these intersections are finite. Remove the finitely many singular points and restrict to L≠0, which holds in the interval v≤u<2v.

Introduce the rational function
\[
 J=(6u v^3-q)/L.
\]
It takes integral values at our points. The graph closure in affine three-space with coordinates u,v,J is an irreducible algebraic curve with the same function field as the chosen slope curve. Apply the classical theorem of Siegel on integral points: infinitely many integral points on an affine curve imply that the smooth projective model has genus zero and at most two geometric points removed at infinity (equivalently, here, at most two points at which any of the three coordinate functions has a pole). This standard consequence is stated, for example, in Zannier (2022), Section 1.2; reference below.

The smooth projective model has a rational point because it has infinitely many rational preimages of nonsingular affine rational points. A genus-zero smooth projective curve over Q with a rational point is Q-isomorphic to P¹ (e.g. Riemann–Roch for the degree-one rational divisor gives a degree-one map). Thus choose a rational coordinate y on this model, so u,v,J are rational functions in Q(y), with a union of at most two geometric poles. The equation
\[
 L J=6uv^3-q
\tag{2}
\]
is an exact rational-function identity.

The distinct integer pairs have unbounded v on some subsequence since v≤u<2v. In particular at least one pole exists and is real: otherwise u,v would be bounded on the compact real projective line. Along a further subsequence the rational parameters approach a real pole, at which u,v both diverge with bounded positive ratio in [1,2]. Their pole orders there are therefore equal and positive.

There are now three cases: one rational pole, two rational poles, or two conjugate real quadratic poles.

## 2. A single pole
A single Galois-invariant pole is rational. Move it to infinity by a rational fractional linear change of coordinate. Then u,v,J are polynomials, so (2) directly gives polynomial divisibility L|6uv³−q. By the bounded slope ratio along our unbounded subsequence, u,v have the same positive degree. The fixed-quotient polynomial resultant obstruction applies without any assumption that the new rational parameter values are integers.

For completeness recall its essential algebra. Put F=Q(√2), λ=2+√2, λ'=2−√2, with σ their conjugation. Then g=u−λv and gbar=u−λ'v have degree m>0, since their leading coefficient ratios would otherwise equal an irrational λ or λ'. For every root ξ of g, divisibility gives v(ξ)^4=c=q/(6λ), and gbar(ξ)=2√2 v(ξ). If k is the leading coefficient of g, the nonzero resultant \(\mathcal R=\operatorname{Res}(g,\bar g)\) obeys
\[
 \mathcal R^4=k^{4m}(2\sqrt2)^{4m}c^m.
\]
Under σ, g and gbar interchange, so σ(\mathcal R⁴)=\mathcal R⁴. It follows by division and positivity that (k/σk)^4=λ/λ'=(1+√2)^2. Hence (k/σk)^2=1+√2. Its field norm would be one on the left and minus one on the right, a contradiction.

## 3. Two rational poles
Move the two rational poles to zero and infinity by a rational fractional linear change of coordinate z. Then u,v,J are Laurent polynomials over Q. Among them there is one with a negative exponent and one with a positive exponent, since both poles belong to the union.

There can be only finitely many rational z at which all three Laurent polynomials take integer values. Here is an elementary valuation proof. Fix one Laurent polynomial with negative lowest exponent. At any prime outside the finite set dividing a numerator or denominator of its nonzero coefficients, the coefficients are p-adic units. If the valuation of z is positive, its lowest-exponent term then has unique minimum valuation, strictly negative, so the polynomial value is not integral. At each of the finitely many exceptional primes, for sufficiently large positive valuation of z, the lowest exponent still gives a unique negative minimum, bounding the valuation above. Apply the symmetric argument to a Laurent polynomial with positive highest exponent for negative valuations of z.

Thus the possible primes dividing the numerator and denominator of reduced rational z belong to a fixed finite set, and all their valuations are bounded. There are only finitely many such z (up to sign), contradiction.

## 4. Two conjugate quadratic poles
The only remaining pole set is a real quadratic conjugate pair α,α'. Let E=Q(α). Choose
\[
 z=(y-\alpha)/(y-\alpha'),
\]
so E-conjugation acts on z by inversion. The coordinate functions are then Laurent polynomials in z over E. At the approached pole, u and v have a common positive pole order r by the slope interval; at its conjugate pole their orders are both r by rationality. Thus each has nonzero extremal coefficients at exponents −r and r.

Work over the real compositum EF with F=Q(√2), and again put g=u−λv, gbar=u−λ'v. Neither has cancellation at the approached pole: its leading ratio is in [1,2], while λ and λ' both lie outside this interval. Neither has cancellation at the other pole either. If E≠F, the leading ratio there lies in E, which intersects F in Q and hence cannot equal λ or λ'. If E=F, the two ratios are conjugate, so cancellation at the other pole would force one of λ or λ' at the approached pole, already excluded.

Therefore G=z^r g and Gbar=z^r gbar are ordinary polynomials of degree 2r, both with nonzero constant terms. Let k,l denote the leading and constant coefficients of G, respectively. At each root ξ of G, we have ξ≠0. Since J is a Laurent polynomial, it has no pole at ξ; equation (2) gives v(ξ)^4=c=q/(6λ) as before. Also
\[
 \bar G(\xi)=\xi^r(2\sqrt2)v(\xi).
\]
The polynomials have no common root. In the root-product resultant formula, the product of all roots of G is l/k because its degree 2r is even. Raising to the fourth power gives
\[
\begin{aligned}
\mathcal R^4&:=\operatorname{Res}(G,\bar G)^4\\
&=k^{8r}(2\sqrt2)^{8r}c^{2r}(l/k)^{4r}
=(2\sqrt2)^{8r}c^{2r}(kl)^{4r}.
\end{aligned}
\tag{3}
\]

We show in both subcases that S=kl belongs to F and the fourth power of this resultant is invariant under an automorphism σ restricting to F-conjugation.

**Distinct fields E≠F.** Since E and F are distinct quadratic fields their compositum has two independent conjugations. Choose σ to fix E and conjugate F; in the z-coordinate it interchanges G,Gbar, so σ(\mathcal R⁴)=\mathcal R⁴ by the resultant sign identity. Choose τ to conjugate E and fix F. Because coefficients of the original functions in y are rational, conjugating their coefficients in the z-coordinate inverts z. Hence τ(G)(z)=z^{2r}G(1/z), implying τ(k)=l. Thus S=kl is fixed by τ and belongs to F.

**Equal fields E=F.** Now coefficient conjugation σ simultaneously swaps λ,λ' and the two poles. Consequently
\[
 \sigma(G)(z)=z^{2r}\bar G(1/z),\qquad
 \sigma(\bar G)(z)=z^{2r}G(1/z).
\]
For ordinary polynomials P,Q of degrees m,n with nonzero leading and constant coefficients, the reciprocal transformation P*(z)=z^mP(1/z), Q*(z)=z^nQ(1/z) changes the resultant by the factor (−1)^{mn}. This follows immediately from the root-difference formula, since all roots are nonzero. Interchanging P,Q also changes the resultant by (−1)^{mn}; the two factors cancel. Therefore σ(\mathcal R)=\mathcal R in this subcase, in particular the fourth power is invariant. Here S=kl lies in F automatically.

In either subcase, apply σ to (3) and divide the two nonzero expressions. Since S,σ(S) are real nonzero, c and σ(c) positive, taking the positive r-th root yields
\[
 (S/\sigma(S))^4=(\sigma(c)/c)^2
 = (\lambda/\lambda')^2=(1+\sqrt2)^4.
\]
Thus S/σ(S)=±(1+√2). Taking the norm from F to Q gives one on the left and minus one on the right. This contradiction excludes the two conjugate pole case and completes the proof.

## 5. Exact algebraic replay
The symbolic replay checks the norm identities and the reciprocal-resultant sign formula for illustrative polynomials. The general proof above uses the exact resultant root formula and does not infer any result from sampling.

```python
import sympy as S
z=S.symbols("z");r=S.sqrt(2);lam=2+r;lamp=2-r
assert S.simplify(lam/lamp-(1+r)**2)==0
assert S.expand((1+r)*(1-r))==-1
# Reciprocal and swap signs checked directly in even and odd degrees.
for P,Q in [(2*z+3,5*z+7),(3*z*z+2*z+1,z*z-4*z+5),
            (2*z**3+z+9,5*z*z-3*z+2)]:
    m=S.degree(P,z);n=S.degree(Q,z)
    Ps=S.Poly(S.cancel(z**m*P.subs(z,1/z)),z).as_expr()
    Qs=S.Poly(S.cancel(z**n*Q.subs(z,1/z)),z).as_expr()
    R=S.resultant(P,Q,z)
    assert S.resultant(Ps,Qs,z)==(-1)**(m*n)*R
    assert S.resultant(Qs,Ps,z)==R
# Exact previously verified q=1 witness does not violate any curve-finiteness claim.
u,v,q=5643,4502,1;L=4*u*v-u*u-2*v*v
assert (6*u*v**3-q)%L==0
print("PASS norm and reciprocal-resultant identities; finite witness")
```

**Classical reference:** U. Zannier, “Integral points on curves (f(X)−f(Y))/(X−Y),” *Mathematische Zeitschrift* 301 (2022), 3609–3616, Section 1.2, [DOI 10.1007/s00209-022-03030-7](https://doi.org/10.1007/s00209-022-03030-7). We use only the standard Siegel consequence of genus zero and at most two geometric points at infinity for a curve with infinitely many integral points, not Zannier's special theorem about polynomial differences.

## RIP-13 continuation
Evidence gate: either produce infinitely many admissible fixed-q pairs with no invariant algebraic curve, or prove that all such pairs lie in a finite union of algebraic curves (or another non-Zariski-dense set). By the present theorem, any latter proof would establish global finiteness for fixed q. Next executable action: analyze the affine surface LJ=6uv³−q and its boundary/divisor structure to seek a Zariski non-density theorem based on integral-point geometry, without assuming an unproved conjecture.

Can the integral points of the fixed-q surface (4uv−u²−2v²)J=6uv³−q be shown to be non-Zariski-dense in the admissible slope sector?


---

## Source: [high-weighted-rooted-path-lower.md](high-weighted-rooted-path-lower.md)

Source blob: `41dea33c68362fdfe52d5367327a1bf3c594f95a`.

# Necessary determinant reduction for HIGH-profile weighted rooted forests

**Group 13 mathematical research grid — restricted lower-bound addendum.** Scope: next denominator HIGH profile h={2,a,D−a,1,...,1} at s=D+1, with a unit mod D; a given strict witness diagonal matching, arbitrary positive integer off-diagonal weights, at most two nonzero coordinates per column, and an acyclic directed parent graph. Assume exact augmented cyclic quotient and primitive residual. This does not cover unmatched witness configurations, cycles, or columns with more than two entries. No live or archived data.

## 1. Rows other than exceptional numerator two

Let f=1−h/D and x=A f be positive integral. By the assumed witness diagonal, D_i>x_i. Each row has the form
~~~text
(Aλ)_i = D_i λ_i + Σ_(j child of i) W_j λ_j.
~~~
Strictness and integrality give
~~~text
D_i h_i ≥ D + Σ W_j(D−h_j),
D_i h_i + Σ W_j h_j ≡0 mod D.
~~~
At an ordinary row h_i=1 this directly implies D_i≥D+ΣW_j(D−h_j). At a nonordinary nonexceptional row H=h_i≠1,2 (one of the complementary units), let j=H^(-1) mod D and α_k=(−j h_k) mod D for its children.

**Lemma.** Primitivity forces D_i≥D+Σ W_k α_k.

**Proof.** In class j f choose λ_i=−1/D, all other entries their fractional parts g_k/D with g_k=(−j h_k) mod D. The other complementary numerator has g=1, ordinary numerators have g≤D−1, and the extra h=2 has g≤D−2: otherwise g=D−1 implies 2j≡1, hence H=2, excluded. Also its residue is nonzero, since j is a unit and D≥3. Thus λ≤f, and all other coordinates positive.

Put T=Σ W_k α_k. If D_i≤T, row i is nonnegative. Only its parent, if any, receives a negative child contribution −W_i/D. If h_parent≤D−H, the parent strict row inequality gives D_parent h_parent≥D+W_i(D−H) and thus D_parent>W_i; its positive λ is at least 1/D. The only possible larger parent numerator in HIGH is h_parent=2 with H=D−1 (a complementary value 1). In this case j=D−1 gives parent λ=2/D and its strict inequality 2D_parent≥D+W_i, again outweighing the negative contribution. Every other row is nonnegative. Hence Aλ is a proper nonempty balanced integer subvector, contradicting primitivity. Since D_i≡T mod D, strict D_i>T implies the lemma. ∎

This removes the parent-weight obstacle for every non-2 row under the stated HIGH model.

## 2. Exceptional row two

If h_i=2 is a leaf, integrality gives D_i≥D/gcd(D,2). If it has children, let S=Σ W_k and H=Σ W_k h_k. Strict witness and integrality require an integer q≥S+1 with
~~~text
2 D_i + H = q D.
~~~

- **Odd D, some even child numerator h.** Its own contribution gives D_i≥[D+Σ W_k(D−h_k)]/2≥D−h/2. The last is precisely the minimal strict integral diagonal for a unit edge to that one even child.
- **Odd D, all children odd.** H has the same parity as S, so q≡S mod 2 and q≥S+2. Thus D_i≥D+ΣW_k(D−h_k)/2≥(3D−h)/2 for any chosen child h, again exactly the minimal strict integral diagonal for a unit edge to that odd child.
- **Even D.** There is exactly one numerator 2, all other numerators odd. Integrality forces S even, hence S≥2 if nonleaf. Choose a child of maximum numerator h. Then
~~~text
D_i ≥ D/2 + Σ W_k(D−h_k)/2 ≥ 3D/2−h.
~~~
The last value is the minimum strict integral diagonal for a single **doubled** incoming edge of weight two from that child.

These are necessary arithmetic reductions, not a complete primitivity characterization of the exceptional row. In particular the odd HIGH construction exploits a legitimately low even-successor diagonal at numerator 2.

## 3. At most two leaves and weighted-rooted-path lower model

Choose a prime p|D. If D is odd or has an odd prime, take such p; every leaf has h_i unit mod p, so its diagonal is divisible by p and its row zero mod p. If D is a power of two, D≥4, the exceptional leaf h=2 has diagonal a multiple of D/2, also even; all other leaf diagonals are multiples of D. Thus at some p every leaf is a zero row. Before adjoining x the mod-p defect is at least the number of leaves. One additional relation can reduce defect at most one; exact cyclic quotient implies defect at most one afterward. Therefore the rooted forest has at most two leaves total.

Such a forest is one path, two paths, or a Y. In a Y retain just one child at the branch and delete the other edge, producing two paths. At each row replace weights and diagonal by the following exact comparison costs for current numerator h and retained child k (k=0 denotes leaf):
~~~text
c(h,0) = D/gcd(D,h)
c(1,k) = 2D−k
c(h,k) = D+((-k h^(-1)) mod D)        if h≠1,2
c(2,k) = D−k/2                       if D odd and k even
c(2,k) = (3D−k)/2                    if D odd and k odd
c(2,k) = 3D/2−k                      if D even (one doubled edge)
~~~
All are no larger than the original corresponding diagonal by Sections 1–2, with the specified choice of retained child where needed. Internal rows h≠2 reduce to one unit edge; odd-D exceptional rows also to a unit edge, even-D exceptional row to a doubled edge. The comparison need not have cyclic quotient or primitive residual: it is used only for its arithmetic product. Since the original rooted graph is triangular, determinant equals product of diagonal entries, and its modulus is product divided by D (order of x in the raw quotient is D). Therefore the minimum of comparison path products divided by D is a rigorous **lower bound** for every matched weighted rooted-forest candidate in this model. It does not require the comparison matrix's feasibility.

## 4. Exact dynamic program and replay

Compute the exact minimum comparison product over one or two ordered paths of the numerator multiset {2,a,D−a,1,...,1}. A state consists of the remaining multiset counts, the last numerator of the current path, and number of paths started. Appending k multiplies accumulated cost by c(last,k). If only one path has started, it may be closed at cost c(last,0), then start the second path at any remaining numerator. Upon exhausting the multiset close the final path. Initial cost is one. Taking exact minima over these transitions is exhaustive by induction on remaining count, since every path sequence has precisely this append/close decomposition. Integer products are used; no heuristic search cut.

For every D=3,…,100 and every unordered coprime complementary pair, perform the DP and minimize across profiles. There are 1,521 profile evaluations. Independently enumerate all distinct permutations and one/two cut placements for the eight smallest profiles (D≤7), matching DP exactly. The resulting necessary lower is at least the preceding denominator-d reference for every D in that range **except D=31,85,91**. At those three denominators it equals the modulus already attained by the independently proved odd HIGH two-path family. Thus within the matched weighted rooted-forest class and this finite denominator range, no other denominator can improve upon the prior reference, and at these three the exhibited modulus is optimal in the class. This is a bounded denominator search, not an all-parameter product formula.

Synthetic weighted reduction control: 4,480 sampled one-path, two-path, Y graphs (D=3,…,30, weights1–9, shuffled HIGH profiles); 3,387 pass row integrality. For 1,980 the explicit non-2 inverse-class proper subvector is verified with an independent triangular rational solve. The remaining 1,407 all have rowwise comparison costs no larger than their actual diagonals and comparison product no larger. These are weighting/reduction controls, not assertions that all remaining candidates are primitive or cyclic.

## Next falsifiable question

Can the HIGH exceptional numerator-2 row obstruct the determinant cycle-cut argument, or can one prove that cyclic functional components also reduce to this rooted lower-bound DP (and thereby close remaining matched topology escape routes)? At h=2 a cut may change parity and the minimal congruent diagonal, so the complementary unit-row argument does not transfer automatically. Required evidence: an exact cycle-cut inequality including this parity case, or a smaller cyclic weighted witness with distinct labels, primitive residual and full positive dual. Next executable action: enumerate small cycles incident to h=2, compare exact determinant change with the best allowed rooted cost including doubled edges, and analyze the one/two-leaf branch-cut cases. The unmatched witness case a=1 remains separately open.

## Appendix: exact bounded DP and synthetic reduction verifier

Run Python 3 standard library only.

~~~python
import math,functools,random,json
from fractions import Fraction
from collections import Counter

def ref(d):
 if d==2:return 18
 return min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
def cost(D,h,k):
 if k==0:return D//math.gcd(h,D)
 if h==1:return 2*D-k
 if h!=2:return D+(-k*pow(h,-1,D))%D
 if D%2==0:return 3*D//2-k
 return D-k//2 if k%2==0 else (3*D-k)//2

def dp(D,a):
 vals=sorted(set([1,2,a,D-a]));cnt=[([2,a,D-a].count(v)+(D-2 if v==1 else 0)) for v in vals]
 @functools.lru_cache(None)
 def solve(rem,last,blocks):
    if not any(rem):return (cost(D,last,0),()) if last else (1,())
    best=None
    for i,r in enumerate(rem):
     if not r:continue
     q=rem[:i]+(r-1,)+rem[i+1:];v=vals[i]
     if not last:
        c,path=solve(q,v,1);arg=(c,(v,)+path)
     else:
        c,path=solve(q,v,blocks);arg=(c*cost(D,last,v),(v,)+path)
        if blocks<2:
            c,path=solve(q,v,blocks+1);alt=(c*cost(D,last,0),(0,v)+path)
            if alt[0]<arg[0]:arg=alt
     if best is None or arg[0]<best[0]:best=arg
    return best
 return solve(tuple(cnt),0,0)

def brute(D,a):
 h=[2,a,D-a]+[1]*(D-2);best=None
 for seq in set(__import__('itertools').permutations(h)):
    for k in range(1,len(seq)+1):
        p=math.prod(cost(D,seq[i],0 if i==k-1 or i==len(seq)-1 else seq[i+1]) for i in range(len(seq)))
        if best is None or p<best:best=p
 return best

def synthetic():
 rng=random.Random(20261224);S=Counter()
 for D in range(3,31):
  n=D+1
  for trial in range(160):
    a=rng.choice([i for i in range(1,D) if math.gcd(i,D)==1]);h=[a,D-a,2]+[1]*(D-2);rng.shuffle(h)
    p=[None]*n;mode=trial%3
    if mode==0:
      for i in range(n-1):p[i]=i+1
    elif mode==1:
      cut=rng.randrange(n-1)
      for i in range(n-1):
        if i!=cut:p[i]=i+1
    else:
      b=rng.randrange(1,n-1)
      for i in range(b-1):p[i]=i+1
      p[b-1]=n-1
      for i in range(b,n-1):p[i]=i+1
    w=[rng.randrange(1,10) for i in range(n)];ch=[[] for i in range(n)]
    for j,i in enumerate(p):
        if i is not None:ch[i].append(j)
    di=[];ok=True
    for i,ds in enumerate(ch):
        S0=sum(w[j] for j in ds);T=sum(w[j]*h[j] for j in ds);g=math.gcd(D,h[i])
        if T%g:ok=False;break
        step=D//g;r=(-T//g*pow(h[i]//g,-1,step))%step
        lo=max(2,((S0+1)*D-T+h[i]-1)//h[i])
        di.append(lo+(r-lo)%step+rng.randrange(2)*step)
    if not ok:continue
    x=[di[i]+sum(w[j] for j in ds)-(di[i]*h[i]+sum(w[j]*h[j] for j in ds))//D for i,ds in enumerate(ch)]
    assert all(0<v<di[i] for i,v in enumerate(x))
    S['integral_fixtures']+=1;blocked=False
    for i,ds in enumerate(ch):
        if h[i] in (1,2) or not ds:continue
        j=pow(h[i],-1,D);T=sum(w[k]*((-j*h[k])%D) for k in ds)
        if di[i]<=T:
            z=[(-j*v)%D for v in h];z[i]=-1
            y=[]
            for k,cs in enumerate(ch):
                val=di[k]*z[k]+sum(w[u]*z[u] for u in cs);assert val%D==0;y.append(val//D)
            assert any(y) and y!=x and all(0<=v<=q for v,q in zip(y,x))
            lam=[]
            for k,cs in enumerate(ch):lam.append((Fraction(y[k])-sum(w[u]*lam[u] for u in cs))/di[k])
            assert lam==[Fraction(v,D) for v in z]
            S['proper_witnesses']+=1;blocked=True;break
    if blocked:continue
    U=[]
    for i,ds in enumerate(ch):
        if not ds:U.append(cost(D,h[i],0))
        else:
            # choose the child maximizing h when even h2, an even child
            # when odd h2 if available, otherwise any child.
            if h[i]==2 and D%2==0:j=max(ds,key=lambda k:h[k])
            elif h[i]==2:j=next((k for k in ds if h[k]%2==0),ds[0])
            else:j=ds[0]
            u=cost(D,h[i],h[j]);assert di[i]>=u;U.append(u)
    assert math.prod(U)<=math.prod(di)
    S['path_reductions']+=1
 return dict(S)

def main():
 S=Counter();wins=[];table=[]
 for D in range(3,101):
    best=None;arg=None
    for a in range(1,D//2+1):
      if math.gcd(a,D)!=1:continue
      P,h=dp(D,a);S['profile_dp']+=1
      if D<=7:assert P==brute(D,a);S['brute_sequence_replays']+=1
      if best is None or P<best:best=P;arg=(a,h)
    m=best//D;assert best%D==0
    row=dict(D=D,lower=m,ref=ref(D-1),a=arg[0]);table.append(row)
    if m<row['ref']:wins.append(dict(row,sequence=arg[1]))
 print(json.dumps(dict(stats=dict(S),synthetic=synthetic(),wins=wins,table=table),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "stats": {
    "profile_dp": 1521,
    "brute_sequence_replays": 8
  },
  "synthetic": {
    "integral_fixtures": 3387,
    "path_reductions": 1407,
    "proper_witnesses": 1980
  },
  "wins": [
    {
      "D": 31,
      "lower": 1039232839759237928128870931978188972797811855964939520,
      "ref": 1051445689447580349367285990537976494578405769021988130,
      "a": 5,
      "sequence": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        0,
        1,
        2,
        26,
        5,
        1
      ]
    },
    {
      "D": 85,
      "lower": 93259394997555034570010065065508802626622201285433330665669533618476005881636289998673378856750307649736361283738808164483740235999424655628615028235489789261871102242405548190153553676960,
      "ref": 105220249839157458802301932815634052060497792374786732560626740104466754484426290789658530722999356878028915589398390124256949728150119706702704061926573573195125352604860954194243421962820,
      "a": 7,
      "sequence": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        0,
        1,
        2,
        78,
        7,
        1
      ]
    },
    {
      "D": 91,
      "lower": 1100906768031418758954909748391364407929923218796624031104237296535327850716899241633365393772966579888044295790383147033714234799846683820325425373390261226733633219764546799470058556172976652260597188000,
      "ref": 1108370850706137923085952609441010638054911118579081573545726776544192731829291208326413197834945386455678525272550889221702466797020920695896789368251172795292928742043497819770562168062253026779118892690,
      "a": 9,
      "sequence": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        0,
        1,
        2,
        82,
        9,
        1
      ]
    }
  ],
  "table": [
    {
      "D": 3,
      "lower": 24,
      "ref": 18,
      "a": 1
    },
    {
      "D": 4,
      "lower": 300,
      "ref": 240,
      "a": 1
    },
    {
      "D": 5,
      "lower": 5880,
      "ref": 4900,
      "a": 2
    },
    {
      "D": 6,
      "lower": 177870,
      "ref": 119070,
      "a": 1
    },
    {
      "D": 7,
      "lower": 5110560,
      "ref": 4304454,
      "a": 2
    },
    {
      "D": 8,
      "lower": 200475000,
      "ref": 143947440,
      "a": 3
    },
    {
      "D": 9,
      "lower": 8599322160,
      "ref": 7381125000,
      "a": 2
    },
    {
      "D": 10,
      "lower": 414276123690,
      "ref": 310650513030,
      "a": 3
    },
    {
      "D": 11,
      "lower": 23547946181760,
      "ref": 16617075628010,
      "a": 2
    },
    {
      "D": 12,
      "lower": 1453765130756484,
      "ref": 1038464426615616,
      "a": 5
    },
    {
      "D": 13,
      "lower": 90644531250000000,
      "ref": 84012964741280172,
      "a": 3
    },
    {
      "D": 14,
      "lower": 6615282074201072370,
      "ref": 4721069335937500000,
      "a": 3
    },
    {
      "D": 15,
      "lower": 528677537654364584640,
      "ref": 456454463119873993530,
      "a": 2
    },
    {
      "D": 16,
      "lower": 41362967709195352481520,
      "ref": 31758414940522901120160,
      "a": 3
    },
    {
      "D": 17,
      "lower": 3878843855974661825301600,
      "ref": 2649987464569115582316048,
      "a": 2
    },
    {
      "D": 18,
      "lower": 395391609181056335449218750,
      "ref": 245106695129996758807798434,
      "a": 5
    },
    {
      "D": 19,
      "lower": 33903374595533221223430018000,
      "ref": 28491454190987882995605468750,
      "a": 3
    },
    {
      "D": 20,
      "lower": 3597113912346376704238763914380,
      "ref": 2578539990071387769715316369000,
      "a": 3
    },
    {
      "D": 21,
      "lower": 382936739673406244404674441846000,
      "ref": 356114277322291293719637627523620,
      "a": 5
    },
    {
      "D": 22,
      "lower": 44863157238654696588544246185702294,
      "ref": 32185832969549794842212886837156300,
      "a": 5
    },
    {
      "D": 23,
      "lower": 5910251096304869562570190429687500000,
      "ref": 3984640817421823835179107905524982950,
      "a": 2
    },
    {
      "D": 24,
      "lower": 755300558365717675980054207096475473000,
      "ref": 544011748637152766554756164550781250000,
      "a": 11
    },
    {
      "D": 25,
      "lower": 91773684960047092997671342670830440014400,
      "ref": 91673567770871997046150535355830457135000,
      "a": 3
    },
    {
      "D": 26,
      "lower": 12189172032512468697921961182076296389443050,
      "ref": 8932783514275644398826686304276913507424350,
      "a": 5
    },
    {
      "D": 27,
      "lower": 1958945095393809046440224144459663399639192640,
      "ref": 1268161458262597243331800841383217876357654922,
      "a": 2
    },
    {
      "D": 28,
      "lower": 268426302828045061815446479960298538208007812500,
      "ref": 211641414344661908132714985453353634214865081760,
      "a": 3
    },
    {
      "D": 29,
      "lower": 40039648915380382627047026830054953368270801419680,
      "ref": 30073687631660604147841688958514928817749023437500,
      "a": 7
    },
    {
      "D": 30,
      "lower": 6445934626977593198429088293958023948010421230931770,
      "ref": 4646029261645387969831278220387447981911136921876440,
      "a": 7
    },
    {
      "D": 31,
      "lower": 1039232839759237928128870931978188972797811855964939520,
      "ref": 1051445689447580349367285990537976494578405769021988130,
      "a": 5
    },
    {
      "D": 32,
      "lower": 178712375617222259533019025135937972186407901989664732128,
      "ref": 128899513224804144352250957929694705592688597201517998464,
      "a": 5
    },
    {
      "D": 33,
      "lower": 35561571582397297226557847900505869185924530029296875000000,
      "ref": 25608746205621790552742158655930275254825281397913024353312,
      "a": 2
    },
    {
      "D": 34,
      "lower": 5910774859260860513834269081973151041216512076828987662328850,
      "ref": 4153164536850374581753059010475761297741904854774475097656250,
      "a": 3
    },
    {
      "D": 35,
      "lower": 1206499793685249076770660873886220173459158358805485215331928160,
      "ref": 804044495249151601412182845726590152243058264026828048975582050,
      "a": 2
    },
    {
      "D": 36,
      "lower": 201295187376681942205151148142498917562594526702530357542740101260,
      "ref": 168945456403984436897209306487420418995266263125673973829273822640,
      "a": 5
    },
    {
      "D": 37,
      "lower": 40379508993367795478308936681152918474179672400107999012143234052496,
      "ref": 28992258273310104875890483936752486955229685974498729496370081441476,
      "a": 9
    },
    {
      "D": 38,
      "lower": 8265103789727520489375773736148711456905857630772516131401062011718750,
      "ref": 5860025096236004476112384975375196709863946680704379476468866841896046,
      "a": 9
    },
    {
      "D": 39,
      "lower": 1885040506146861943241662987748934850339120243225111828947120395460696000,
      "ref": 1431320025591870759520318263273777614763559995481045916676521301269531250,
      "a": 7
    },
    {
      "D": 40,
      "lower": 380715865462331462438176332573669259140932207036586465129397345171798667160,
      "ref": 294115925288019591091574206693774598096332734791623369311249390123328068000,
      "a": 3
    },
    {
      "D": 41,
      "lower": 78796645594157553425857806342860133573972370599476876482335855611815749393120,
      "ref": 60924300419241298899401499784417175546116869336290669971091508492748602096040,
      "a": 5
    },
    {
      "D": 42,
      "lower": 17853489928025627667083271066016078558210941141828115357584916843961171840838450,
      "ref": 12924619793581692700676326685387633409470818087579194665015138716728078294206508,
      "a": 5
    },
    {
      "D": 43,
      "lower": 4048141494496384078557238023811075135426339719568532455014064908027648925781250000,
      "ref": 3971330299590020618266002815924616514488441747588245980141188902770723064276104818,
      "a": 7
    },
    {
      "D": 44,
      "lower": 961491567603057845460075180614797532998198610012519025974522607165233519580537724500,
      "ref": 696376721374675594466096302905595663177507249378158261606586165726184844970703125000,
      "a": 7
    },
    {
      "D": 45,
      "lower": 236269354495606314268943320584275842848812917457235236903226598207875880484702278211520,
      "ref": 225099881141027417801016518578804093495971208229730895448091823271373105799397466000060,
      "a": 11
    },
    {
      "D": 46,
      "lower": 57108158229821576224723691846963381555321461292695314430992543125418000299531006011078950,
      "ref": 42533853567265854893734091871546567072851070890426370716146770100104201120893789675305680,
      "a": 5
    },
    {
      "D": 47,
      "lower": 16891759378011176391809012970946200524315864566727685125883375191063041986335563162738720320,
      "ref": 10509170184470054949265264270771194725769267132551331084512205547146365788453694683949884110,
      "a": 2
    },
    {
      "D": 48,
      "lower": 4325147025099330728763933493459020776251290471837757598478966992843197658658027648925781250000,
      "ref": 3176017975226492708972959851863341050756693752991907579429680696250092394343832299881025914080,
      "a": 5
    },
    {
      "D": 49,
      "lower": 1040591633370422235262964519403193615225178525191000768161412533595508285646502147690339428528000,
      "ref": 830520253223860847384989356988673670333359500177356645239844193838507635518908500671386718750000,
      "a": 3
    },
    {
      "D": 50,
      "lower": 258267482195478625201014558386175473685977883201011942663737876547406516435625614205832156680512450,
      "ref": 189192277716521938574533074249307653814869109781446411018382274452424993441791715041812719096816750,
      "a": 7
    },
    {
      "D": 51,
      "lower": 71588717156040912777154616471824839219148789623614302918181356007361501012167531977735380924636321600,
      "ref": 51658767204038489910104973198834812604005494556186082654026427102880229950725849894517570767871480050,
      "a": 5
    },
    {
      "D": 52,
      "lower": 20123455078718785172228830108083877012160002322387682186936226353193162421690750331295812896478522647772,
      "ref": 14605530074175467024795084852581703697490736059009790081367360252621893436502419874097572416244302332832,
      "a": 5
    },
    {
      "D": 53,
      "lower": 5823420079909160198890479918403193637524787793803554533443341231976042024598427815362811088562011718750000,
      "ref": 4451588420172604607836257077984361214430199495068765790402131770270463663385732282540217217906059606776660,
      "a": 13
    },
    {
      "D": 54,
      "lower": 1699879491017163011711093257231861336680349438855115206672273929017914152377545431841313297290457138527466790,
      "ref": 1234677045788432522937837328853754035648284335128542090984862251587228140792262820468749850988388061523437500,
      "a": 13
    },
    {
      "D": 55,
      "lower": 482813252530961177417806453764508421635568514796164825330125340109171961703890365576229854280528896132351073280,
      "ref": 439693121315447642440941604799964816637917313757264511299096633541891032829518479459277095027761532796703927870,
      "a": 9
    },
    {
      "D": 56,
      "lower": 146262445342841728249425672962009410247152585065734363625027489354727861865111172119173143732274055104867536633480,
      "ref": 106227856542969439794462194021780084397262768968393227587911466034019853277850396915021979605684515091638205585920,
      "a": 9
    },
    {
      "D": 57,
      "lower": 44326482347272015274954759724189875692745177568106426187736896694453867475742695008387861583889652497278442155330560,
      "ref": 32929519685805235688560646411377817878160049768320523175701784485457954158878778665046020280968859065364214425079224,
      "a": 7
    },
    {
      "D": 58,
      "lower": 13912035615801097641179701973775392765990231303489715217733018745683701852772646279099433286319253966212272644042968750,
      "ref": 10107229519505649340105309409253223620011842363699124214128793462347882746388544152894725081512267370316936212168141440,
      "a": 7
    },
    {
      "D": 59,
      "lower": 4834028416164989027887787627467028609159031562474881333245568815985972376931059981164754776855420085919856415712456474880,
      "ref": 3503335943148271280359637258575593137302309272604422901368101976957939381950773310436808571921574184671044349670410156250,
      "a": 9
    },
    {
      "D": 60,
      "lower": 1592140909363858484910081195682863550862711486262360184195797028259414793663839519560534018093652889232854432227265801561540,
      "ref": 1140914051532457496599240083317175079840999707908942251220665371069516825307056553140764278282307682002705421977376149735040,
      "a": 7
    },
    {
      "D": 61,
      "lower": 472846641029126032552629751093176160156255823582700218267357141740704371912610142279958218352991457296295158765998884357223760,
      "ref": 382140803686467796691723047662119165148590802660360721498248842664094455814807312482995292037698619736041552792717135862931660,
      "a": 5
    },
    {
      "D": 62,
      "lower": 158673802425543187152975744269620816468570140767080443004190459509436120177079179371710838778623207540172342115978214916299487406,
      "ref": 113921620563198646368004425237434098205177481588814553762343822521300089724414355430939429859307270254913685293095862185426718814,
      "a": 5
    },
    {
      "D": 63,
      "lower": 62471876642398775303848413677111030300414519537922876162008137820761046276707255386906325611562351696193218231201171875000000000000,
      "ref": 47827766041721060113102985281108275347207472139847391699800813274279308148171839373145071200627965411135650801779677951122180103650,
      "a": 5
    },
    {
      "D": 64,
      "lower": 18089835820829108456464309998731198186804293505176739475962705102060048918423940051484601235484508606658241562509764598380223397392320,
      "ref": 15743920524798078453590830059755804007160917222258789355344792797570828194734691377748569962591318471822887659072875976562500000000000,
      "a": 7
    },
    {
      "D": 65,
      "lower": 7706663934994266507051332165968268936679498329467869725781870380054316704054506357520147041402119778117597079880201127854896481131053440,
      "ref": 4631285110383376036417664380468817389761372221349137000123848739541690936591424271276113227414756179631599653360634812813882907564138560,
      "a": 2
    },
    {
      "D": 66,
      "lower": 2295971907362807279702915579245060937902165030815470771120833090322858737512605077140909236651691990598183589941991494087791432836543603970,
      "ref": 1643103992719059589652566389493084673668270936953993201715640635856489025442374484859884585357406875788999120034092671266365565984171635810,
      "a": 5
    },
    {
      "D": 67,
      "lower": 817234803702465595945775227965922586275211826425714921412373058606055831352298656062845477112004448367536688145312522827237767299031162112336,
      "ref": 606171906188509780415103603929607550082139293751142983126224871738931981453135626597156052464302865394698901338377169692932135060121919811218,
      "a": 11
    },
    {
      "D": 68,
      "lower": 300987183101354952508744999411178787990205253501148238447781748247668981074638216550820264494002940960232228562176715058740228414535522460937500,
      "ref": 219031309737771423131588151628624312554882151479461685528234348995189721224103195865085964312640101320808431463673230549863770693220639797047144,
      "a": 11
    },
    {
      "D": 69,
      "lower": 115982817029952567105758264021375744064378595538733121966301956357239365321448154396158073202081534365350185455718079843910037983588353736924589520,
      "ref": 88842705019535591070905766102283233183759575655829005442753806247644571274882563690317982176345647422639056900450782450207043439149856567382812500,
      "a": 17
    },
    {
      "D": 70,
      "lower": 43959645567554738206555319929751655781029457014840716956229378586485990949362794964230814824083744348502049968459444974160979032524199438995605365230,
      "ref": 32012963129929113705999659667900019710945909700977675973316491453956259525268535439139571704851004683871435747329009420446286807558379577769670892660,
      "a": 17
    },
    {
      "D": 71,
      "lower": 15948870877106042223359171536079595431337562341755771378287441930487153688991115098469890654255014500122724243167394817535173756311446991438822210701920,
      "ref": 12887058928977927107212881426973803902621885284452238027586807679430823723260682847682714276439245452965292946811460981115708370488084438892954927186070,
      "a": 7
    },
    {
      "D": 72,
      "lower": 6221811541243193425499714680908730408712248696631764595944306802483920558431161878917898978266581841353373861969544522224774293073086857857159796868748984,
      "ref": 4529707170110646077751481275839977668148886813092092725310466186000215749869033703895427087103484903956284009691585376677382706417541109097074633870926736,
      "a": 7
    },
    {
      "D": 73,
      "lower": 2427784305177526086316878952287439873773271525199532248564638495907529023544359784005217812449887575826351258315854986236104195995721966028213500976562500000,
      "ref": 1937933899523406710471370685876809602897648280743255692833390886782321862976737921881601158601085239079027947284935021430780153498357447623360147720898562440,
      "a": 9
    },
    {
      "D": 74,
      "lower": 973572649047645796535382964315467422646131405511704524645065404526878188381737445768551864446841456609173779417978721503505951316580256689755268873698751415850,
      "ref": 708946736338298416177949721831158657584486580796113410084326727450774968333613395259857007038317865024292155640150709522417926677917421329766511917114257812500,
      "a": 9
    },
    {
      "D": 75,
      "lower": 482896560520766792288302502334710186970361053717688192242989667351915171305381652151437797894802396147344166683808655596377437005922465627712242863565780684003200,
      "ref": 323617780064643037742564346409023128750370623366337716315055953074242188057839564455710834483400357409731430559899471204676259012935499870251842114462958608671750,
      "a": 2
    },
    {
      "D": 76,
      "lower": 164913135818062239623374652064283209259900803156693624541671804958117596744361315524742478983987444723912536118920398822792240171235127746009007243670019479311116900,
      "ref": 136055962913748529021374195545182150492440730485471433598154088505243156665720979013931199846210531681898652335700596800080269712690162676890699652430958766114724300,
      "a": 5
    },
    {
      "D": 77,
      "lower": 70459278373133259468124311542536346800037160053465140937155459188837408302968390039666527079404970290653157199254359070763329478183328372071093762100381048576178967296,
      "ref": 50135792130501828342034205889569619391133309503676951108995450998000524311575764737062043510851969695332396480633386847446478241924428636490018322172268188636970352492,
      "a": 19
    },
    {
      "D": 78,
      "lower": 28134248424389307977980413728764028563428492083452841203548027487635833399227828500958108461554819599811176028362560949492519315681682279262076917802914977073669433593750,
      "ref": 21702384834693111459070026432884649240027235259099545844708844001993353828476145295244128057918301967551312590491385414309194470457809656076476761539576578501575966387264,
      "a": 7
    },
    {
      "D": 79,
      "lower": 12094633491987879773289743234881103097127450114476564425637373873938776481749320047647508144812994876579694056972648698501097990266219457315267953698369119044261225426812800,
      "ref": 8778250888259131482739992725111114106965837952012396232665472212862998667746085451110630594660448582928097455602734114435815279990291126743784388963831588625907897949218750,
      "a": 13
    },
    {
      "D": 80,
      "lower": 5244545509594082259274265631690261558145065568924353919716535052128321376873166266920506475305765409162471651546021279007975459307358330546289448786623260416039220394600710320,
      "ref": 3822059242871913442715626679443388592834545100919651750353020879727139762803063972493120875147378342471959984747677150889148261052205684658513330650142313016948653148019342400,
      "a": 13
    },
    {
      "D": 81,
      "lower": 2319666882502294051999276858574654549385200374700648531220872669769238632387600527873328134389025689347128217195169871385998301621374596588723964131742285233142814389350722064320,
      "ref": 2068337799108909379051985268146280819915804940016890717233623775430775278373489586409586419815129794414535247201278476011587212892793267724304716619106792470768740011991264531280,
      "a": 5
    },
    {
      "D": 82,
      "lower": 995188359170578209910721822735077213607815284638534671490425844898187803157079033311722160618174142189386583789422859434180800265552459549407734725604463269669134606716837887148978,
      "ref": 729707148363115211314809841612576739741364474066879975080031424705621001776213328037421718248863843657094234423102477995317588027867484995070076222163097114006923292642247332219798,
      "a": 9
    },
    {
      "D": 83,
      "lower": 484476603493538622142520928171791167055953797512846286061593559891323030727146010205953119497035085365817700158905747941122680993613670592107256496205991425085812807083129882812500000,
      "ref": 326434068083988795791579853188250203559827707377299107244804003371604342494820158469866001055114429429997680798779950028478391138956337009484124739809691168047397992171106985477298722,
      "a": 11
    },
    {
      "D": 84,
      "lower": 240181890817369797102361748033582325061580176355095047307612970898080251383704451079426378091614540969170581182075741042612306508634519007570669915136541300379504632996691044581174306220,
      "ref": 160852140611116938875977222798500177110955391918137074853986398390747189165201830827525288759838782915663254717392792532891036464038197339879512903770830689609283581376075744628906250000,
      "a": 25
    },
    {
      "D": 85,
      "lower": 93259394997555034570010065065508802626622201285433330665669533618476005881636289998673378856750307649736361283738808164483740235999424655628615028235489789261871102242405548190153553676960,
      "ref": 105220249839157458802301932815634052060497792374786732560626740104466754484426290789658530722999356878028915589398390124256949728150119706702704061926573573195125352604860954194243421962820,
      "a": 7
    },
    {
      "D": 86,
      "lower": 43488836088612586603199961362897156545582614520524476990501893807107979573531430614851441378317255767417123900592594527993050465651761686018819612432050528099798636887257555496427322935473634,
      "ref": 31709304530061539789929255575428534664511389177538825680264137496158252428397786650620361589614827818858573983629334523640715534290232947492962783588497903227479768466016010260225900554376840,
      "a": 7
    },
    {
      "D": 87,
      "lower": 23316567136283599986428990899146132138403848020005613763792367906592159186341294664132731715862738686693154081533997115372472662011672086603285081326276090540217662840932375277537074776096404800,
      "ref": 15295845330834923720350371664057141378011529438018385517723852723686185829449951054457633918512939686343673490621790747281168620690965009963199858431573237125165582318645891281814850545641263446,
      "a": 13
    },
    {
      "D": 88,
      "lower": 10783934129613322138669144051488491405575806956132843753421554921381618163440015249042065022196923890002313992562527231177523013690950722614289516111869306203008278544075437821447849273681640625000,
      "ref": 8114436486300370511556200797913309171747543806869162957401648593911589910325681488404982878186696583186504750072453484488171329085434114883136269755978105974164818967049593717225664081090573247200,
      "a": 3
    },
    {
      "D": 89,
      "lower": 4619992780419608427019057563358020777823820981791129779178955412712519050097506417352774942054463888039673079468244362777325915051880794608756554350758400617367613984401660238052905888734204722776000,
      "ref": 3796068766889747017203937202032586773514472276224923447684311718015081106383338701171416566721618323348515701404912602928869451658452481380030073918689626465139408395543796359561383724212646484375000,
      "a": 11
    },
    {
      "D": 90,
      "lower": 2255080345606792785222840633145837085505716349548198780346822506832551398096456668249754634801622211511509687869400756181040904419675845491195109165881808842226029985793336259094096469638846992794393510,
      "ref": 1644769929747339913750909709118675374414119176574253464226107887782619424096645210786875979086639763049942248939325314107395949916595152435201523764260340147062613392242268336340448733956294315452833000,
      "a": 11
    },
    {
      "D": 91,
      "lower": 1100906768031418758954909748391364407929923218796624031104237296535327850716899241633365393772966579888044295790383147033714234799846683820325425373390261226733633219764546799470058556172976652260597188000,
      "ref": 1108370850706137923085952609441010638054911118579081573545726776544192731829291208326413197834945386455678525272550889221702466797020920695896789368251172795292928742043497819770562168062253026779118892690,
      "a": 9
    },
    {
      "D": 92,
      "lower": 549361502345187567416015455250799978220036509280410219951863705238520682844391980704706968239005173490639353878728659640039536475476071526701502357261661038384071924629206477530267021452875545028047738130196,
      "ref": 400742295860858999579131091856105437424357939677735554255621311908820841303737067279452040726623979152357990826541580888572356069753080095974236229529314978322450643474514641082650981764254312274549160845200,
      "a": 9
    },
    {
      "D": 93,
      "lower": 293589454801636648389634898207049994180900890218085126799716404167663005193563556424440140068078028899168865618656322601695134786259093911061033280723426876653557333202160251062196039129048585891723632812500000,
      "ref": 202881410500624176214710728070620857419588847030961979278029712389761078851610211418142786852365745768518905706308939682266086127790914137870581908694136841079876579526940408485471559096191682425486272865268860,
      "a": 23
    },
    {
      "D": 94,
      "lower": 149615982532189245144123673713930342850392166190738126402816673915253298898272584828955031974769962571863368054810196203343358259554145298530064606110384953841394464516255368625666389706170452604363494836628382810,
      "ref": 109218468375934937947122330338437891856971010518630037660003194919981156008149051289418084715543158033413635063027311315684956391953450968544172435138687878842043475313521028180474559121648781001567840576171875000,
      "a": 23
    },
    {
      "D": 95,
      "lower": 78736552657685318844872791349738080560324361442062864250990238334745887134861518385227169407288229440339292050675771383340953943827839624677989680290477247149295548227623495745175086469305262301883407261429475153920,
      "ref": 56878735337374581711658884528938683636366120762292148163796075099980086542700440353381311331507328078830914481935810303897400868014018204424698736795480961298275181318020378874779436833900734152175330811792954981450,
      "a": 9
    },
    {
      "D": 96,
      "lower": 38532058083579110608525255149790063321709585815312836445461577406619578001171734689331548098029194030261565096254894878762933878377195573635417070448202298528993046873563003606014686616668635298799514879552357988637600,
      "ref": 29920727632821034834656393402170148677610069309275825254357684080377211003663705300411699131890881317429360120661587548769385274760364459926834780528256784525744534874882328633121268763511205049846565859420449808225280,
      "a": 5
    },
    {
      "D": 97,
      "lower": 21985238536614798446057261215732002495436135778560028322469268640312053937582247257188129297156207668952775043186995467215867943547268971892998883658341381789890045765930851185586782269250552590296231239312636248981830400,
      "ref": 14796715904705784569574840348626224210939867369772921961756671635483040263797326875805307433307400288610233223962892842864743061232404965492564738389693347922486266768362651942642334552238826150900053708641574439826192480,
      "a": 3
    },
    {
      "D": 98,
      "lower": 11098218823418932413620335850685571854658688253423944737221687254050850184871271702221694077051123294449457878493803954455666384243976664698521000594748334744749837323940805512933983553724992532352189300581812858581542968750,
      "ref": 7568340342066717667672161122431243197756273913428893455335887741349522297763128158034514042015451975879446743172747538066873897980543427030938549702861347546178557680994740363911052885734017137979960201084039774322206456330,
      "a": 13
    },
    {
      "D": 99,
      "lower": 5559949387916266807902742440978249587900847942436398601064391391329699467843650225855822650610548116084073810001526470367128273146740620846889003110486113719694546993514537305102977394823948774115801521242171621423029393276400,
      "ref": 4350616193407267062143435780642462574983470317901499985905718122013232765770413468834844508039886219293202431234297890393574373823476419331559392243456756996588789322091228140508399222993740629306103073759004473686218261718750,
      "a": 7
    },
    {
      "D": 100,
      "lower": 2976790726209322603929100989495852914364293260338269334661261430759027680149365707664401982202094834489572034895885171456614271018822121107112975663376334044407752687149713118270241214617275676496478862376145056506058866054109900,
      "ref": 2201796691792269372937729912162498859763714365285859115394979239858309251505553281788149196403517977929661433595400416208957970944406701575988931854233220279057404839503119166058586221589006407904695318753953453630677017588406200,
      "a": 9
    }
  ]
}
~~~


---

## Source: [pure-double-two-cycle-obstruction.md](pure-double-two-cycle-obstruction.md)

Source blob: `a6b791c886a75cc70f70670dd173d353a546b685`.

# The pure double-numerator-two cycle cannot beat the HIGH reference

**Group 13 mathematical research grid — exact subcase of the HIGH cycle question.** Scope: next denominator D=d+1 odd with D≥5, complementary-plus-two HIGH profile, strict diagonal witness matching, arbitrary positive shared weights, and exact cyclic augmented relation quotient. A connected component is the pure two-row directed cycle whose two deficits are both 2. No general cyclic HIGH theorem or live data.

The HIGH profile with two values 2 has its complementary special numerator D−2 and D−2 ordinary ones. The pure double-2 cycle consumes one connected component; since all deficit numerators are units modulo odd D, every component contributes at least one mod-p defect before adjoining the residual, and each leaf adds a zero-row defect. A cyclic quotient after adjoining one relation therefore permits at most one additional component, with at most one leaf.

The two cycle edge weights W₁,W₂ are positive integers. Row integrality and the strict witness x_i<D_i give
~~~text
D₁ = k₁ D − W₂,   2k₁ ≥ W₂+1,
D₂ = k₂ D − W₁,   2k₂ ≥ W₁+1.
~~~
Indeed the row congruence is 2(D_i+W_in)≡0 mod D and D is odd, and strictness requires 2D_i≥D+W_in(D−2). Hence
~~~text
det(cycle) = D₁D₂−W₁W₂
           = D[k₁k₂D−k₁W₁−k₂W₂]
           ≥ D[(D−4)k₁k₂+k₁+k₂] ≥ D(D−2).
~~~
The bound is positive for D≥5 and attained by both weights one, both k one. This is an exact determinant inequality, allowing the cycle cancellation term.

The remaining component has no exceptional h=2 row. All its ordinary and non-2 special rows obey the already proved inverse-class primitive row lower bound. Thus ordinary/non-2 unit reductions and the weighted cycle cut theorem apply to it. If it is cyclic, cut a cycle edge entering a row with attached tree when present, otherwise any edge; this reduces determinant and yields a rooted topology with at most one leaf, hence a single path. If it is already rooted it is a path. This comparison is purely arithmetic and need not preserve cyclic quotient. The remaining path has length D−1, one special numerator b=D−2, and D−2 ordinary ones. Its diagonal minimum is h=1 row followed by b: D+2; b followed by ordinary: D+(D+1)/2 (because −(D−2)^(-1)=(D+1)/2 mod D); any other nonterminal ordinary 2D−1; terminal D. Placing b in the interior minimizes the product, because both special adjacency values are less than 2D−1 for D≥5. The minimum is
~~~text
P_path = D(D+2)(3D+1)/2 · (2D−1)^(D−4).
~~~
Consequently total determinant divided by D is at least
~~~text
m ≥ D(D−2)(D+2)(3D+1)/2 · (2D−1)^(D−4).
~~~
This strictly exceeds the known denominator-d reference upper bound at d=D−1 using complementary parameter a=1:
~~~text
M_ref ≤ (D−1)D²(2D−3)^(D−3).
~~~
To prove the strict comparison, use (1+2/(2D−3))^(D−4)≥1+2(D−4)/(2D−3). After multiplying positive denominators the required difference is
~~~text
(D²−4)(3D+1)(4D−11) − 2(D−1)D(2D−3)²
= 4t^4+83t³+544t²+1349t+1064 > 0,  t=D−5≥0.
~~~
Thus even this exceptional cycle, which cannot always be cut to a lower-product terminal path locally, does not beat the valid prior construction. Its small-coefficient D=3 case is not covered.

The verifier independently enumerates bounded positive edge weights and diagonal increments, every location of the remaining special numerator in the comparison path, and exact polynomial inequalities. This is one subcase; a cycle entering an exceptional branching row still requires separate parity/cap analysis.

## Next falsifiable question

When an exceptional numerator-2 row has both a cycle incoming edge and attached-tree children, can the cycle be cut without losing the determinant lower bound after the parity-dependent unary comparison? The hard odd-D case has an even-numerator deleted cycle child and only odd retained tree children. Required evidence: a local inequality controlling that parity loss with another row's savings, or an explicit valid weighted cyclic undershoot. Next action: enumerate the exact local branch weights and neighboring deficits, then check the whole minimal block product, not merely a single row difference.

## Appendix: exact bounded checks

~~~python
import math,json,itertools
from collections import Counter
S=Counter()
for D in range(5,82,2):
    for W1,W2 in itertools.product(range(1,16),repeat=2):
        k1=(W2+2)//2;k2=(W1+2)//2
        for i,j in itertools.product(range(2),repeat=2):
            a=k1+i;b=k2+j;D1=a*D-W2;D2=b*D-W1
            assert 2*D1>=D+W2*(D-2) and 2*D2>=D+W1*(D-2)
            det=D1*D2-W1*W2
            assert det==D*(a*b*D-a*W1-b*W2) and det>=D*((D-4)*a*b+a+b)>=D*(D-2)
            S['double2_determinants']+=1
    # independent enumeration of b=D-2 in every position of remaining path
    n=D-1;best=None
    for i in range(n):
        h=[1]*n;h[i]=D-2
        di=[D+(-h[j+1]*pow(h[j],-1,D))%D for j in range(n-1)]+[D]
        p=math.prod(di);best=p if best is None else min(best,p)
    target=D*(D+2)*((3*D+1)//2)*(2*D-1)**(D-4)
    assert best==target
    m=(D-2)*target
    d=D-1;upper=d*D*D*(2*D-3)**(D-3)
    t=D-5
    poly=4*t**4+83*t**3+544*t*t+1349*t+1064
    assert poly==(D*D-4)*(3*D+1)*(4*D-11)-2*(D-1)*D*(2*D-3)**2 and poly>0
    assert m>upper;S['remaining_path_minima']+=1
print(json.dumps(dict(S),indent=2))
~~~

~~~json
{
  "double2_determinants": 35100,
  "remaining_path_minima": 39
}
~~~

