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
