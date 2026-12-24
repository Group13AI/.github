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
