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
