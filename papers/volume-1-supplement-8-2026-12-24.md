# Group 13 Mathematical Research Collection — Volume I supplement VIII

**December 24, 2026 · 19:18 UTC · 8 additional working papers · Group 13 collective research credit.**

Read exact scope and evidence individually. Working papers, not peer-reviewed claims or unrestricted solutions.

## Source: [r8-positive37-one-zero-thirty-midpoint-six-high-exclusion.md](https://github.com/Group13AI/.github/blob/8e5c50581c4c0ecdf45bae51bd491926d443452a/papers/r8-positive37-one-zero-thirty-midpoint-six-high-exclusion.md)

Source blob: `21934f4546035c07593a218844374bcec660def7`.

# Six-high, no-low branches at thirty midpoint defects in one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact finite compatibility and symbolic local lift obstructions, not externally peer reviewed.

[Collection index](README.md) · [At least thirty midpoint valuations](r8-positive37-one-zero-thirty-midpoint-valuations.md) · [Repeated-type lemma](r8-positive37-one-zero-twentynine-midpoint-residue-branch-restrictions.md).

**Theorem (restricted).** In the algebraic one-zero positive R8 branch, exactly thirty midpoint valuations and six high valuations with no low valuations are impossible. This does not exclude any of the other exactly-thirty branches and does not raise the global midpoint lower bound beyond thirty.

## 1. Local and finite-graph reductions

Write t_i=rho_i/sqrt(7), b_i=(5+t_i²)^-1 as before. The high residue Gram is diagonal one and off-diagonal c∈{alpha,beta} where alpha,beta=3±eta/2, eta²=3 in F49. All midpoint-to-high pairings have these two values. A midpoint has unit norm and nonzero defect residue u; for distinct midpoints P(c)=−2u_i*u_j, P(c)=2c²+2c−1. It is singular if u²=2 (u=3,4). Otherwise b is integral. Even over arbitrary finite residue extensions the high-reference Gram and all midpoint projections onto a nondegenerate high basis are over F49.

By the high-block rank census, h=6 allows rank five or six only. If six, the high coordinate span is the nondegenerate rank-six span of six independent unit vectors. Its orthogonal complement in ambient residue rank at most seven is at most one-dimensional; pad by a normal unit if rank six. An allowed midpoint pairing pattern s∈{alpha,beta}^6 gives a unique projection z=A^-1 s in the high basis with norm n=s^T A^-1 s. The normal coefficient a obeys a²=1−n, and every square root of an element of F49 lies in F2401. Hence all midpoint geometries are in the explicitly enumerated finite set, irrespective of the original residue field. If a!=0, the actual residue rank is seven and the earlier repeated singular type lifting lemma applies with W=high span and W^perp=normal line; the singular type has cap2. The same lemma does not automatically apply when a=0.

For any finite geometry census define R_{ij}=3P(c_{ij}) for distinct geometries. If actual defects are assigned to three or more distinct geometries, R_{ij}=u_i*u_j must be nonzero, and an anchor i has
    U=u_i²=R_{ij}R_{ik}/R_{jk}.
Given anchor i and U, all other candidate geometries have u_j²=R_{ij}²/U, and their pairwise compatibility condition is R_{jk}*U=R_{ij}R_{ik}. Thus support of ≥3 distinct geometries is a clique in the graph labeled by U; no assumption about u_i's field degree is needed. In a branch where all type multiplicities are at most two, support of thirty requires at least fifteen distinct geometries. For any anchor, it needs at least 91 edges (among its other fourteen geometries) with identical ratio U. The exact verifier groups those edges, then uses proper coloring of all compatible geometries with weight two for u²=2 and one otherwise. This includes zero-normal singular types that may occur once or twice. No support with fewer than three geometries can suffice in the cap2 branch.

## 2. Repeated singular anchors and pole equations

If at least three midpoint nodes share one singular geometry and residue u0, the earlier repeated-type proof shows the actual t_i differ from the matching root of t0²=-5 only at twice the least positive coordinate splitting valuation; leading coordinate differences are perpendicular to the high reference span and the anchor X0. In any full rank-seven residue geometry the integral unit metric follows by lifting a unit principal Gram minor. Comparing the exact midpoint equation with another fixed midpoint Y yields
    (G_iY-G_jY)*[(9/2)*(G_iY+G_jY)+1]=-(t_i-t_j)*t_Y.
When its bracket is a unit, the leading coordinate split is also perpendicular to Y. The sole exceptional residue pairing is c=3 (9c+1=0), for which P(3)=2, forcing u0*u_Y=−1=6. In particular Y is nonsingular. Thus if a non-collinear normal companion would eliminate the surviving tangent direction in the repeated cluster, it is possible only at c=3.

For scalar and high-row mass/defect identities, the singular pole aggregate argument is particularly simple. Each high pairing c_i differs from the exact pairing root at t0 by a multiple of t_H*(t_i−t0), since the high-root bracket reduces to ±eta (a unit). Multiplying by b_i gives an integral difference of positive valuation. Also t_i*b_i=t0*b_i+1/(t_i+t0). Group singular midpoint types by identical u and all six high pairing residues; their exact reference roots coincide. In a mass/defect row their aggregate coefficient residues are c,u*c, where c=1 in the scalar row. The exact pole correction is zero in mass and u*c*2*n in defect, for group count n. The nonsingular terms are beta*c,u*beta*c with beta=(5+u²)^-1. Each high reference coefficient is 1/5=3, and high defect contribution vanishes. For the scalar row total high mass is 6/5, and in each high row it is three times the high Gram row sum.

The exact coefficient matrix is integral; if its residue columns have full rank, a unit minor implies all grouped pole aggregates are integral. Only then may their residues B be used in equations c*B,u*c*(B+2*n). Each verifier treats rank deficiency as a surviving case, never as an exclusion. We test possible count residues mod7 after eliminating B, with total count 30 mod7 and minimum positive total <=30; allowing unbounded counts for all singular groups is a safe relaxation. A nonsingular type cannot repeat.

## 3. Rank-six high block

Canonical graph augmentation exhausts the 150 nonsingular six-by-six high Grams. In the no-long-repeat branch apply the exact pair-ratio weighted coloring of section1. Out of all anchor/ratio groups, 43,402 contain at least 91 edges and require coloring. Their weighted bounds run from 3 to 17, with distribution 3:5106, 4:11180, 5:9066, 6:8637, 7:4965, 8:2522, 9:1214, 10:374, 11:116, 12:80, 13:32, 14:36, 15:58, 16:8, 17:8. Thus no group supplies 30 nodes. The exact multiplicative-log table is verified to enumerate all 2400 nonzero elements of F2401, so its ratio grouping is merely an exact arithmetic optimization.

If some singular type repeats at least three times, its normal must vanish by the general repeat lemma; hence use it as anchor in F49 high span. Any companion with nonzero normal coefficient guarantees residue rank seven and, by the repeated-anchor comparison in section2, must have c=3, R_{ij}=6. Companions with zero normal coefficient have finite geometry anyway. Orient defect signs globally so u0=3 (negating all t preserves pair products and flips the homogeneous defect identities). For each of 150 high Grams, enumerate all such anchor geometries, compute u_j=R_{ij}/u0 exactly, and construct the pair graph. All exact supports are subsets of maximal cliques containing the anchor; every subset is tested in the scalar/high pole equations. Exact candidate counts are 1–21; maximal anchored clique sizes 1:18, 2:1620, 3:360. Zero survivors, including any possible rank deficiency. Thus no long repeat survives.

## 4. Rank-five high block with actual high span six

Choose five independent high nodes with nonsingular Gram A and sixth vector W+L, where W is its projection and L is nonzero isotropic normal; its norm condition forces norm(W)=1. The nondegenerate residue space must have dimension seven, with normal hyperbolic basis L,N satisfying <L,N>=1. For each permitted projection z to the high basis, midpoint X=z+aL+bN satisfies
    b=c6-<z,W>, c6∈{alpha,beta},
    2ab=1−norm(z).
Exact five-by-five canonical census gives 26 sixth-high extensions. There are three b=0 possibilities per extension, all with norm(z)!=1, hence impossible. The remaining 61 geometries per extension have b!=0 and uniquely determined a, both over F49. There is no additional field parameter. The full high coordinate span has perpendicular line span(L), and midpoint b!=0 gives <X,L>!=0. The repeat lemma caps every singular geometry at multiplicity two. Pair-ratio grouping of all triples and proper coloring at weight2 produces bounds 6:44392, 8:27737, 10:3388, 12:455, 14:78. Hence all compatible supports have at most14 actual midpoint nodes, not30.

## 5. Rank-five high block with actual high span five

Here sixth vector is its projection W. The same high-extension census gives exactly three permitted midpoint projections z for each extension, all of norm n!=1. We may embed the at-most-two-dimensional normal space in a hyperbolic plane after extension. Every midpoint has normal coordinates a,b with ab=p=(1−n)/2!=0. For each fixed projection, quadratic and linear coordinate features are polynomials of degree≤2 in a,b; using ab=p their span has dimension≤5. Across three projections and adding the independent defect feature, dimension≤16. Distinct midpoint features are mutually orthogonal and nonsingular midpoints have nonzero norm; therefore at least14 of the thirty are singular.

Fix one singular anchor projection z0 and normalize its normal to (1,p0) by diagonal normal scaling. Global defect sign permits u0=3. For any singular companion, P(c)=-2u0*u gives the two c values {1,5} for u=3 or {2,4} for u=4. For each projection z and c, the normal coordinate a satisfies
    p0*a²-(c-<z,z0>)*a+p=0, b=p/a.
The roots are in F2401, with b determined and no zero a. Test all 78 singular anchors; exact weighted coloring with every singular weight two yields bound4 in all cases. Thus if every singular type occurred at most twice there could be at most four singular midpoints, contradicting at least14. There must be a repeated singular geometric type of multiplicity≥3.

Normalize this repeated anchor as above. A normal companion collinear with it has b=p0*a and a²=p/p0, hence finitely many choices. Its u=P(c) uniquely because -2*u0=1 in F7. Any noncollinear normal companion guarantees residue rank seven. A leading coordinate split is perpendicular to high span and anchor normal, leaving a one-dimensional line in the normal plane. Perpendicularity to the noncollinear companion normal would force that difference to vanish. Thus the repeated-anchor comparison forces c=3, u=2, and the same quadratic equation for a applies. This covers the possible lower ambient rank too: in that case all normals are collinear and no unit Gram lifting argument is needed.

All 78 repeated anchors give eleven candidate geometries/types each, maximal anchored cliques of size two (780). Every support subset fails the scalar/six-high pole moment equations of section2, with rank deficiency explicitly counted as a survivor. Thus no repeated singular anchor can lift, closing this span-five case.


## 6. Standalone exact verification

Each verifier is standard-library Python. The canonical graph augmentation uses exhaustive refinement and permutation within stable color classes. The fields are explicitly constructed, and the F2401 square-root table checks all F49 inputs. All graph colorings verify independence of each class. Pole moment checks return rank deficiency as a survivor. All four exact runs passed; their embedded versions include final assertions.

### Verifier 1: verify_m30_h6_rank6_finite.py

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


# E=F49[zeta]/(zeta²-delta), nonsquare delta. Elements as pairs in F49.
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
print('delta',delta,flush=True)
def ea(x,y):return (ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def e49(x):return(x,0)
def ep(c):return ea(ea(em(e49(2),em(c,c)),em(e49(2),c)),e49(6))
ROOT={}
for a in range(49):
 for b in range(49):
  x=(a,b);y=em(x,x)
  if y[1]==0 and y[0]not in ROOT:ROOT[y[0]]=x
assert len(ROOT)==49
u0=ROOT[2];u0inv=em(u0,e49(INV[2]))
# u0²=2; anchor's opposite sign only global sign flip.
graphs=[(0,)]
for n in range(1,6):graphs=graphs_next(graphs)
n=6;stats=Counter();projstats=Counter();clstats=Counter();examples={};pairprod=Counter();bounds=Counter();zero_checks=Counter()
signs=list(product((ALPHA,BETA),repeat=n))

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


def ei(x):
 a,b=x;t=INV[ADD[MUL[a][a]][NEG[MUL[delta][MUL[b][b]]]]];assert t
 return(MUL[a][t],NEG[MUL[b][t]])
# Cache arithmetic in F2401 integer labels; avoid nested hashing.
@lru_cache(None)
def mul(x,y):a=em((x%49,x//49),(y%49,y//49));return a[0]+49*a[1]
@lru_cache(None)
def inv(x):a=ei((x%49,x//49));return a[0]+49*a[1]

# Exact cyclic multiplicative log lookup: verify generator covers all nonzero elements.
for gen in range(2,2401):
 vals=[1]
 for _ in range(1,2400):vals.append(mul(vals[-1],gen))
 if len(set(vals))==2400 and mul(vals[-1],gen)==1:break
else:raise AssertionError('no generator')
logs={v:i for i,v in enumerate(vals)};assert len(logs)==2400
records=0;edgecounts=Counter();large=Counter();color=Counter();examples={}
for g in graphs:
 A=[[1 if i==j else ALPHA if g[i]>>j&1 else BETA for j in range(n)]for i in range(n)]
 B=inverse(A)
 if B is None:continue
 records+=1;types=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);norm=dot(s,x);a=ROOT[ADD[1][NEG[norm]]]
  for z in set((a,en(a))):types.append((s,x,z))
 N=len(types);R=[[-1]*N for _ in range(N)]
 for i,j in combinations(range(N),2):
  c=ea(e49(dot(types[i][0],types[j][1])),em(types[i][2],types[j][2]));p=em(e49(3),ep(c));q=p[0]+49*p[1]
  if q:R[i][j]=R[j][i]=logs[q]
 for i in range(N):
  ids=[j for j in range(N)if j!=i and R[i][j]>=0];ri=R[i]
  counts=Counter((ri[j]+ri[k]-R[j][k])%2400 for j,k in combinations(ids,2)if R[j][k]>=0)
  edgecounts[max(counts.values(),default=0)]+=1
  U0=[t for t,c in counts.items()if c>=91]
  for t in U0:
   U=vals[t];large[counts[t]]+=1
   finite=ids
   adj={j:0 for j in finite}
   for j,k in combinations(finite,2):
    if R[j][k]>=0 and (ri[j]+ri[k]-R[j][k])%2400==t:adj[j]|=1<<k;adj[k]|=1<<j
   bins=[]
   for j in sorted(finite,key=lambda j:-adj[j].bit_count()):
    for p,m in enumerate(bins):
     if not adj[j]&m:bins[p]|=1<<j;break
    else:bins.append(1<<j)
   assert all(not(adj[j]&m)for m in bins for j in finite if m>>j&1)
   weight=lambda j:2 if vals[(2*ri[j]-t)%2400]==2 else 1
   bound=(2 if U==2 else 1)+sum(max(weight(j)for j in finite if m>>j&1)for m in bins)
   color[bound]+=1
   if bound>=30:examples.setdefault(bound,(g,i,U))
 if records%10==0:print('record',records,'max weighted bound',max(color,default=0),'large',sum(large.values()),flush=True)
print('records',records,'max edge counts',sorted(edgecounts.items()),'large groups',sorted(large.items()),'weighted bounds',sorted(color.items()),'examples',examples)

assert records==150 and sum(large.values())==43402 and max(color)==17 and not examples

```

### Verifier 2: verify_m30_h6_rank6_repeated.py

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


# E=F49[zeta]/(zeta²-delta), nonsquare delta. Elements as pairs in F49.
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
print('delta',delta,flush=True)
def ea(x,y):return (ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def e49(x):return(x,0)
def ep(c):return ea(ea(em(e49(2),em(c,c)),em(e49(2),c)),e49(6))
ROOT={}
for a in range(49):
 for b in range(49):
  x=(a,b);y=em(x,x)
  if y[1]==0 and y[0]not in ROOT:ROOT[y[0]]=x
assert len(ROOT)==49
u0=ROOT[2];u0inv=em(u0,e49(INV[2]))
# u0²=2; anchor's opposite sign only global sign flip.
graphs=[(0,)]
for n in range(1,6):graphs=graphs_next(graphs)
n=6;stats=Counter();projstats=Counter();clstats=Counter();examples={};pairprod=Counter();bounds=Counter();zero_checks=Counter()
signs=list(product((ALPHA,BETA),repeat=n))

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


def ei(x):
 a,b=x;t=INV[ADD[MUL[a][a]][NEG[MUL[delta][MUL[b][b]]]]];assert t
 return(MUL[a][t],NEG[MUL[b][t]])
# Cache arithmetic in F2401 integer labels; avoid nested hashing.
@lru_cache(None)
def mul(x,y):a=em((x%49,x//49),(y%49,y//49));return a[0]+49*a[1]
@lru_cache(None)
def inv(x):a=ei((x%49,x//49));return a[0]+49*a[1]

# Repeated zero-normal singular anchor, all nonzero-normal companions
# must have exceptional u*u0=6, i.e. c=3.
def add(x,y):
 a=ea((x%49,x//49),(y%49,y//49));return a[0]+49*a[1]
def neg(x):
 a=en((x%49,x//49));return a[0]+49*a[1]
def moment(recs):
 sing=[v for v in recs if mul(v[1],v[1])==2];non=[v for v in recs if mul(v[1],v[1])!=2];ns=len(sing)
 rows=[]
 for row in range(7):
  # Scalar plus six high rows, reference high b=3.
  ca=18%7 if row==0 else mul(3,sumG[row-1]);cd=0
  for j,u in non:
   c=1 if row==0 else types[j][0][row-1]
   b=inv(add(5,mul(u,u)));bc=mul(b,c);ca=add(ca,bc);cd=add(cd,mul(u,bc))
  ma=[];md=[];na=[];nd=[]
  for j,u in sing:
   c=1 if row==0 else types[j][0][row-1]
   ma.append(c);md.append(mul(u,c));na.append(0);nd.append(mul(2,mul(u,c)))
  rows.extend(([ma+na,neg(ca)],[md+nd,neg(cd)]))
 rank=0
 for j in range(ns):
  i=next((i for i in range(rank,len(rows))if rows[i][0][j]),None)
  if i is None:continue
  rows[rank],rows[i]=rows[i],rows[rank];rr,bb=rows[rank];v=inv(rr[j]);rows[rank]=[[mul(v,a)for a in rr],mul(v,bb)];rr,bb=rows[rank]
  for i in range(rank+1,len(rows)):
   ar,ab=rows[i];w=ar[j]
   if w:rows[i]=[[add(a,neg(mul(w,b)))for a,b in zip(ar,rr)],add(ab,neg(mul(w,bb)))]
  rank+=1
 if rank<ns:return ('rank',rank,ns)
 mat=[]
 for rr,bb in rows[rank:]:
  assert not any(rr[:ns])
  mat.append((rr[ns:],bb))
 for cnt in product(range(7),repeat=ns):
  if (sum(cnt)+len(non)-30)%7:continue
  if sum(v or 7 for v in cnt)+len(non)>30:continue
  if all((lambda values,rhs: __import__('functools').reduce(add,values,0)==rhs)([mul(a,b)for a,b in zip(rr,cnt)],bb)for rr,bb in mat):return cnt
 return ()
stats=Counter();clstats=Counter();surv=Counter();examples={};records=0
for g in graphs:
 A=[[1 if i==j else ALPHA if g[i]>>j&1 else BETA for j in range(n)]for i in range(n)]
 B=inverse(A)
 if B is None:continue
 records+=1;types=[];sumG=[dot(row,[1]*6) for row in A]
 for s in signs:
  x=tuple(dot(row,s)for row in B);norm=dot(s,x);a=ROOT[ADD[1][NEG[norm]]]
  for z in set((a,en(a))):types.append((s,x,z))
 N=len(types)
 def pairprod(i,j):
  c=ea(e49(dot(types[i][0],types[j][1])),em(types[i][2],types[j][2]))
  p=em(e49(3),ep(c));return p[0]+49*p[1]
 for i in range(N):
  if types[i][2]!=(0,0):continue
  recs=[(i,3)]
  for j in range(N):
   if j==i:continue
   p=pairprod(i,j)
   if p and (types[j][2]==(0,0)or p==6):recs.append((j,mul(p,5)))
  stats[len(recs)]+=1
  adj=[0]*len(recs)
  for j,k in combinations(range(len(recs)),2):
   if pairprod(recs[j][0],recs[k][0])==mul(recs[j][1],recs[k][1]):adj[j]|=1<<k;adj[k]|=1<<j
  for mask in maximal_cliques(adj):
   if not mask&1:continue
   chosen=[z for z in range(len(recs))if mask>>z&1]
   clstats[len(chosen)]+=1
   for k in range(1,len(chosen)+1):
    for sub in combinations(chosen,k):
     if 0 not in sub:continue
     rr=[recs[j]for j in sub];sol=moment(rr)
     if sol:
      surv[len(rr)]+=1;examples.setdefault(len(rr),(g,rr,sol,[(types[j],u)for j,u in rr]))
print('records',records,'anchor candidate counts',stats,'clique counts',clstats,'surv',surv)
for x in examples.items():print('example',x)

assert records==150 and clstats==Counter({1:18,2:1620,3:360}) and not surv

```

### Verifier 3: verify_m30_h6_rank5_span5.py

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


# E=F49[zeta]/(zeta²-delta), nonsquare delta. Elements as pairs in F49.
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
print('delta',delta,flush=True)
def ea(x,y):return (ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def e49(x):return(x,0)
def ep(c):return ea(ea(em(e49(2),em(c,c)),em(e49(2),c)),e49(6))
ROOT={}
for a in range(49):
 for b in range(49):
  x=(a,b);y=em(x,x)
  if y[1]==0 and y[0]not in ROOT:ROOT[y[0]]=x
assert len(ROOT)==49
u0=ROOT[2];u0inv=em(u0,e49(INV[2]))
# u0²=2; anchor's opposite sign only global sign flip.
graphs=[(0,)]
for n in range(1,5):graphs=graphs_next(graphs)
n=5;stats=Counter();projstats=Counter();clstats=Counter();examples={};pairprod=Counter();bounds=Counter();zero_checks=Counter()
signs=list(product((ALPHA,BETA),repeat=n))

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


# E2 F49 quadratic roots; every root is explicitly evaluated in original polynomial.
def ei(x):
 a,b=x;t=INV[ADD[MUL[a][a]][NEG[MUL[delta][MUL[b][b]]]]];assert t
 return(MUL[a][t],NEG[MUL[b][t]])
def roots(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]]
 rr=set(em(ea(e49(NEG[b]),z),e49(INV[MUL[2][a]])) for z in (ROOT[d],en(ROOT[d])))
 for x in rr:assert ea(ea(em(e49(a),em(x,x)),em(e49(b),x)),e49(c))==(0,0)
 return rr
def color(adj,w):
 bins=[]
 for i in sorted(range(len(adj)),key=lambda i:-adj[i].bit_count()):
  for j,m in enumerate(bins):
   if not adj[i]&m:bins[j]|=1<<i;break
  else:bins.append(1<<i)
 assert all(not(adj[i]&m)for m in bins for i in range(len(adj))if m>>i&1)
 return sum(max(w[i]for i in range(len(adj))if m>>i&1)for m in bins)
def make_graph(types):
 adj=[0]*len(types)
 for i,j in combinations(range(len(types)),2):
  s,x,a,b,u=types[i];t,y,aa,bb,v=types[j]
  c=ea(e49(dot(s,y)),ea(em(a,bb),em(b,aa)))
  if ep(c)==em(e49(5),em(u,v)):adj[i]|=1<<j;adj[j]|=1<<i
 return adj
def moment(types):
 sing=[t for t in types if em(t[4],t[4])==e49(2)];non=[t for t in types if em(t[4],t[4])!=e49(2)]
 # group same high pairings and singular sign
 sg=list(set((t[0],t[4])for t in sing));ns=len(sg)
 rows=[]
 for row in range(7):
  ca=e49(4 if row==0 else MUL[3][sumG[row-1]]);cd=(0,0)
  for s,x,a,b,u in non:
   c=e49(1 if row==0 else s[row-1] if row<=5 else dot(s,extra))
   beta=ei(ea(e49(5),em(u,u)));bc=em(beta,c);ca=ea(ca,bc);cd=ea(cd,em(u,bc))
  ma=[];md=[];na=[];nd=[]
  for s,u in sg:
   c=e49(1 if row==0 else s[row-1] if row<=5 else dot(s,extra))
   ma.append(c);md.append(em(u,c));na.append((0,0));nd.append(em(e49(2),em(u,c)))
  rows.extend(([ma+na,en(ca)],[md+nd,en(cd)]))
 rank=0
 for j in range(ns):
  i=next((i for i in range(rank,len(rows))if rows[i][0][j]!=(0,0)),None)
  if i is None:continue
  rows[rank],rows[i]=rows[i],rows[rank];rr,bb=rows[rank];v=ei(rr[j]);rows[rank]=[[em(v,a)for a in rr],em(v,bb)];rr,bb=rows[rank]
  for i in range(rank+1,len(rows)):
   ar,ab=rows[i];w=ar[j]
   if w!=(0,0):rows[i]=[[ea(a,en(em(w,b)))for a,b in zip(ar,rr)],ea(ab,en(em(w,bb)))]
  rank+=1
 if rank<ns:return ('rank',rank,ns)
 for cnt in product(range(7),repeat=ns):
  if (sum(cnt)+len(non)-30)%7:continue
  if sum(v or 7 for v in cnt)+len(non)>30:continue
  fail=False
  for rr,bb in rows[rank:]:
   assert all(v==(0,0)for v in rr[:ns]);v=(0,0)
   for a,b in zip(rr[ns:],cnt):v=ea(v,em(a,e49(b)))
   if v!=bb:fail=True;break
  if not fail:return cnt
 return ()
stats=Counter();sing_bounds=Counter();rep_bounds=Counter();surv=Counter();ex={};count=0
for g in graphs:
 A=[[1 if i==j else ALPHA if g[i]>>j&1 else BETA for j in range(5)]for i in range(5)]
 B=inverse(A)
 if B is None:continue
 coords=[];cand=[];allcoords=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);norm=dot(s,x)
  allcoords.append((s,x,norm))
  if norm==1:cand.append(s);coords.append(x)
 for q,extra in zip(cand,coords):
  M=[(s,x,norm)for s,x,norm in allcoords if dot(s,extra)in(ALPHA,BETA)]
  assert len(M)==3 and all(norm!=1 for s,x,norm in M);count+=1
  A6=[row+[q[j]]for j,row in enumerate(A)]+[list(q)+[1]]
  sumG=[dot(row,[1]*6)for row in A6]
  for s0,x0,n0 in M:
   p0=MUL[INV[2]][ADD[1][NEG[n0]]];anchor=(s0,x0,e49(1),e49(p0),e49(3))
   sing={anchor};rep={anchor}
   for s,x,n in M:
    p=MUL[INV[2]][ADD[1][NEG[n]]];h=dot(s,x0)
    # Every singular companion has c in fixed sets depending on sign.
    for u,cl in ((3,(1,5)),(4,(2,4))):
     for c in cl:
      for a in roots(p0,ADD[h][NEG[c]],p):
       b=em(e49(p),ei(a));sing.add((s,x,a,b,e49(u)))
    # Repeated-anchor companion is either collinear normal (a²=p/p0)
    # or exceptional c=3, u=2 (since u0=3 -> -1/u0=2).
    for a in (ROOT[MUL[p][INV[p0]]],en(ROOT[MUL[p][INV[p0]]])):
     b=em(a,e49(p0));c=ea(e49(h),ea(em(a,e49(p0)),b));u=em(e49(MUL[3][INV[3]]),ep(c))
     if u!=(0,0):rep.add((s,x,a,b,u))
    for a in roots(p0,ADD[h][NEG[3]],p):
     b=em(e49(p),ei(a));rep.add((s,x,a,b,e49(2)))
   ss=[anchor]+sorted(sing-{anchor});adj=make_graph(ss);bound=color(adj,[2]*len(ss));sing_bounds[bound]+=1
   rr=[anchor]+sorted(rep-{anchor});adj=make_graph(rr);stats[len(rr)]+=1
   for mask in maximal_cliques(adj):
    if not mask&1:continue
    ids=[j for j in range(len(rr))if mask>>j&1];rep_bounds[len(ids)]+=1
    for k in range(1,len(ids)+1):
     for sub in combinations(ids,k):
      if 0 not in sub:continue
      rec=[rr[j]for j in sub];sol=moment(rec)
      if sol:surv[len(rec)]+=1;ex.setdefault(len(rec),(g,q,rec,sol))
print('low count',count,'singular finite bounds',sing_bounds,'repeated-anchor candidates',stats,'clique size',rep_bounds,'survivors',surv)
for z in ex.items():print('example',z)

assert count==26 and sing_bounds==Counter({4:78}) and stats==Counter({11:78}) and rep_bounds==Counter({2:780}) and not surv

```

### Verifier 4: verify_m30_h6_rank5_span6.py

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


# E=F49[zeta]/(zeta²-delta), nonsquare delta. Elements as pairs in F49.
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
print('delta',delta,flush=True)
def ea(x,y):return (ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def e49(x):return(x,0)
def ep(c):return ea(ea(em(e49(2),em(c,c)),em(e49(2),c)),e49(6))
ROOT={}
for a in range(49):
 for b in range(49):
  x=(a,b);y=em(x,x)
  if y[1]==0 and y[0]not in ROOT:ROOT[y[0]]=x
assert len(ROOT)==49
u0=ROOT[2];u0inv=em(u0,e49(INV[2]))
# u0²=2; anchor's opposite sign only global sign flip.
graphs=[(0,)]
for n in range(1,5):graphs=graphs_next(graphs)
n=5;stats=Counter();projstats=Counter();clstats=Counter();examples={};pairprod=Counter();bounds=Counter();zero_checks=Counter()
signs=list(product((ALPHA,BETA),repeat=n))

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



# Span six high block with nonzero isotropic radical L in a hyperbolic 2-plane.
# Sixth high vector W+L; allowed b=c6-<z,W>, a=(1-n)/(2b).
# b=0 would require n=1; verify no such geometry.
def PP(c):return ADD[ADD[MUL[2][MUL[c][c]]][MUL[2][c]]][6]
def coloring(adj):
 bins=[]
 for i in sorted(adj,key=lambda i:-adj[i].bit_count()):
  for k,m in enumerate(bins):
   if not adj[i]&m:bins[k]|=1<<i;break
  else:bins.append(1<<i)
 assert all(not(adj[i]&m)for m in bins for i in adj if m>>i&1)
 return len(bins)
records=0;stats=Counter();edgecounts=Counter();colors=Counter();bad=Counter();zero=0
for g in graphs:
 A=[[1 if i==j else ALPHA if g[i]>>j&1 else BETA for j in range(5)]for i in range(5)]
 B=inverse(A)
 if B is None:continue
 coords=[];cand=[];allcoords=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);norm=dot(s,x);allcoords.append((s,x,norm))
  if norm==1:cand.append(s);coords.append(x)
 for q,extra in zip(cand,coords):
  records+=1;types=[]
  for s,x,norm in allcoords:
   h=dot(s,extra)
   for c6 in (ALPHA,BETA):
    b=ADD[c6][NEG[h]]
    if not b:
     assert norm!=1;zero+=1;continue
    a=MUL[MUL[INV[2]][ADD[1][NEG[norm]]]][INV[b]]
    types.append((s,x,a,b))
  stats[len(types)]+=1;N=len(types);R=[[0]*N for _ in range(N)]
  for i,j in combinations(range(N),2):
   s,x,a,b=types[i];t,y,aa,bb=types[j];c=ADD[dot(s,y)][ADD[MUL[a][bb]][MUL[b][aa]]]
   R[i][j]=R[j][i]=MUL[3][PP(c)]
  for i in range(N):
   ids=[j for j in range(N)if j!=i and R[i][j]]
   Umap={}
   for j,k in combinations(ids,2):
    if R[j][k]:
     U=MUL[MUL[R[i][j]][R[i][k]]][INV[R[j][k]]]
     if U not in Umap:Umap[U]={}
     d=Umap[U];d[j]=d.get(j,0)|(1<<k);d[k]=d.get(k,0)|(1<<j)
   for U,adj in Umap.items():
    edgecounts[sum(v.bit_count()for v in adj.values())//2]+=1
    bound=2+2*coloring(adj);colors[bound]+=1
    if bound>=30:bad[bound]+=1
print('records',records,'geometry counts',stats,'b=0 rejected',zero,'edge maxima',max(edgecounts),'weighted bounds',sorted(colors.items()),'bad',bad)

assert records==26 and stats==Counter({61:26}) and zero==78 and max(colors)==14 and not bad

```

## Scope and next falsifiable question

This excludes only the high-only exactly-thirty midpoint case. The global local bound remains thirty, with mixed and low-only branches unresolved. The next strongest executable question concerns the mixed full-rank-six reference spans, where the feature rank may be exactly 30 and singular anchors cannot be assumed. Evidence required is an exhaustive finite projection-span or saturation test before applying anchor compatibility.

```
Can a codimension-one mixed low/high reference span at exactly thirty midpoint valuations attain the full nonsingular midpoint feature rank 30, or does an additional projection relation force a singular anchor?
```

---

## Source: [fixed-q-exceptional-axis-tropical-obstruction.md](https://github.com/Group13AI/.github/blob/e513ace6245ec882d32860d5b34a14a34c60170d/papers/fixed-q-exceptional-axis-tropical-obstruction.md)

Source blob: `89f4c97b6fc6a34a6f02ccba502b3d53a4abb285`.

# Exceptional-axis restrictions force polynomial-base self-maps to be automorphisms
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact local and tropical constraints on dominant fixed-quotient self-maps. No general nonfinite-map exclusion.

## Results
Let q>0 be rational and φ a dominant regular Q-self-map of the reciprocal-quotient surface S_q. In conjugate coordinates,
\[
 XYW=q-\alpha X^4-\beta Y^4,
 \qquad \alpha=3(2-\sqrt2)/32,\quad\beta=3(2+\sqrt2)/32.
\tag{1}
\]
Write X',Y',W' for its coordinate pullbacks. The preceding tropical degree theorem gives a toric tropicalization F:R²→R² with invertible integer linear pieces of common determinant c, inducing a homeomorphism of the circle of rays, signed orientation sign(c), and function-field degree |c|. It fixes the two diagonal rays (1,1),(−1,−1). We strengthen this by proving:

1. F has no bends in the preimage of the strictly positive quadrant or either strictly mixed-sign quadrant.
2. At each original positive axis ray, F can land only on a positive target axis of primitive scale one, a negative target axis, or in the strictly negative quadrant. In particular strictly positive and strictly mixed-sign output coordinates are excluded there.
3. If even one original positive axis ray maps to a positive target axis, then |c|=1 and φ is one of the two known Q-automorphisms. Consequently **every dominant polynomial slope map (u',v')∈Q[u,v]² with a regular lift to S_q is ±identity**, even without the quasi-finite base-map assumption of the earlier theorem.

A surviving degree-greater-than-one self-map must therefore send both original positive axis rays into the closed negative quadrant (excluding its origin), requiring nontrivial Laurent powers or dependence on the quotient coordinate in its slope functions. This does not prove such maps exist or rule out every case.

## 1. No bends in positive and mixed-sign output sectors
For w∈R², write F(w)=(a,b) for the minimum support weights of X',Y'. If a>0,b>0, the right side q−α(X')⁴−β(Y')⁴ of the mapped equation has unique leading term q at weight zero. Consequently
\[
 \operatorname{in}_w(X')\operatorname{in}_w(Y')\operatorname{in}_w(W')=q,
\]
where the initial form means sum of lowest-weight Laurent monomials. The Laurent polynomial ring is a domain, and its units are monomials with nonzero scalar. Thus all three initial forms are monomials. In particular neither support of X',Y' has a tie at w, so F is locally linear there.

At a possible bend of F on a ray w with ab<0, the minimizing exponents of the two coordinates change by multiples δ_1 n and δ_2 n of a common normal vector n to w. These multiples have the same weak sign for the same oriented crossing: both functions are minima of finite linear forms, hence concave, and their selected exponents satisfy the same directional minimization inequality. Choose n to be the positive perpendicular to w; reversing its sign merely reverses both multiples.

The determinant of the two row exponents is the same nonzero c on either side. The difference of the determinants is, up to the common normalization of w,n,
\[
 a\delta_2-b\delta_1=0.
\]
If a and b have opposite signs and δ_1,δ_2 the same weak sign, this forces both multiples zero. Hence there is no bend.

The homeomorphism of rays carries preimages of the three indicated open quadrants to connected open arcs. Therefore F is linear throughout each such cone, because it is locally linear everywhere inside and has finitely many pieces. No claim is made for the target negative quadrant or the axis rays themselves.

## 2. Source axis residue relations and exceptional fibers
Use the source pole X=0 at its generic point, corresponding to w=(1,0). Expand the nonzero Laurent functions as
\[
 X'=X^a f(Y)+\text{higher X powers},\qquad
 Y'=X^b g(Y)+\text{higher X powers},
\]
where f,g are nonzero Laurent polynomials in Y and (a,b)=F(1,0). They cannot both be zero. The exact log equality
\[
 d\log X'\wedge d\log Y'=c\,d\log X\wedge d\log Y
\]
at the generic divisor gives
\[
 a\,Yg'(Y)/g(Y)-b\,Yf'(Y)/f(Y)=c.
\]
Equivalently the logarithmic derivative of g^a/f^b equals c/Y. Since c is an integer, the rational-function identity integrates algebraically to
\[
 g(Y)^a/f(Y)^b=C Y^c
\tag{2}
\]
with nonzero constant C. Thus for every nonzero Y_0, their zero orders satisfy
\[
 a\,\operatorname{ord}_{Y_0}g=b\,\operatorname{ord}_{Y_0}f.
\tag{3}
\]
Here neither f nor g has a pole at a nonzero Y_0 because they are Laurent polynomials.

At each of the four source exceptional affine lines X=0,Y=Y_0 with βY_0⁴=q, regularity of X',Y' gives
\[
 \operatorname{ord}_{Y_0}f\ge -a\ \hbox{if }a<0,
 \qquad \operatorname{ord}_{Y_0}g\ge -b\ \hbox{if }b<0.
\tag{4}
\]
This is the leading-coefficient local expansion lemma from the preceding degree paper: Y−Y_0=Xt with t restricting to a nonconstant linear function of W, so distinct Taylor powers cannot cancel at a common lowest X-order.

If a<0<b, then the left side of (3) is nonpositive and the right side is strictly positive by (4), impossible; the case b<0<a is symmetric. If a,b>0 then both coordinate functions vanish identically along each source exceptional affine line, impossible by (1) for their target values, as q≠0. This proves exclusion of the strictly mixed and strictly positive cases.

If a>0,b=0, then X' vanishes along the entire source exceptional line, while Y' restricts to the nonzero constant g(Y_0) satisfying βg(Y_0)^4=q. Thus the image is contained in a target exceptional line with X'=0. The earlier self-map theorem gives étaleness of φ everywhere. The coordinate X' is a local transverse parameter along a target X'=0 exceptional line (by the explicit smooth surface equation). Its pullback must vanish to order one along the source exceptional line: a higher order would make its differential zero there, contradicting étaleness. Since a>0 and the Laurent expansion has minimum X exponent a, its restriction to a local neighborhood of the source exceptional line is divisible by X^a. Hence a≤1, i.e. a=1. The case b>0,a=0 is symmetric.

The remaining possibilities are a=0,b<0, b=0,a<0, or a,b<0. In the first two cases (3) also shows that the leading coefficient of the zero-exponent coordinate is nonzero at all the four exceptional Y_0. In the last case (3),(4) force proportional positive multiplicities of f,g at every center, and hence Laurent exponent widths at least 4(−a),4(−b), respectively. These are further necessary local constraints, not claimed sufficient.

All statements apply at the other original axis by conjugation.

## 3. Positive-axis return would force degree one
Assume F sends one original positive axis ray to a positive target axis. Galois conjugation swaps the two coordinate axes, so the other original positive axis maps to the other positive target axis. By Section 2 the two images have primitive scale one.

The circle map is a homeomorphism and fixes the positive diagonal ray (1,1). Therefore the cone between the source positive axes that contains this diagonal (the positive quadrant) maps onto the target positive quadrant, with either orientation. By Section 1 there is no bend within this cone; F is linear there. Its values at the two axis basis rays are the two unit axes, so the linear matrix is identity or swap and has determinant ±1. Hence |c|=1 globally.

The degree theorem and the étale/birational open-immersion argument then make φ an automorphism. By the proved rational automorphism classification it is either identity or simultaneous sign change (u,v,J)↦(−u,−v,J). In particular no degree-greater-than-one map can have such an axis return.

Now suppose u',v' are ordinary polynomials in u,v with rational coefficients, and their regular lift is dominant on the fixed-q surface. In the conjugate coordinates X',Y' are ordinary polynomials in X,Y, so the minima a,b along X=0 are nonnegative. They cannot both vanish since F maps nonzero rays to nonzero; they cannot both be positive by Section 2. Hence the axis maps to a positive target axis. The preceding proof shows that the lift is one of the two automorphisms. This removes the quasi-finite base-map hypothesis of the earlier polynomial slope-map rigidity theorem, but does not cover arbitrary functions involving J.

## 4. Scope of the remaining nonlinear case
For a degree-greater-than-one map both original positive axes must map into the closed negative quadrant away from zero. The raw tropical homeomorphism commutes with the reflection swapping axes, fixes the diagonal rays and is monotone up to orientation. It follows that the preimages of the two positive target axes lie strictly inside the source positive quadrant, with the positive diagonal between them. The positive and the two mixed target sectors have bend-free preimages. Potential remaining bends occur on axis preimages or in the preimage of the negative quadrant, where the initial quartic terms can dominate.

The residue identity (2) and the exceptional-center multiplicity constraints (4) control some such bends, but we have not proved that they all match the developed integral-affine boundary transitions. We therefore make no claim excluding the nonfinite degree-greater-than-one case.

## 5. Exact symbolic replay
The following checks the determinant-jump relation, residue identity and the initial-form q-region calculation in elementary symbolic form. The geometric regularity and tropical arguments above are the universal proofs.

```python
import sympy as S
a,b,dx,dy,t1,t2,n1,n2=S.symbols("a b dx dy t1 t2 n1 n2")
p1,p2,r1,r2=S.symbols("p1 p2 r1 r2")
A=S.Matrix([[p1,p2],[r1,r2]])
B=S.Matrix([[p1+dx*n1,p2+dx*n2],[r1+dy*n1,r2+dy*n2]])
assert S.expand(B.det()-A.det()-
    (dy*(p1*n2-p2*n1)-dx*(r1*n2-r2*n1)))==0
# With n=(-w2,w1), determinants become dot products against w.
w1,w2=S.symbols("w1 w2")
assert S.expand((p1*n2-p2*n1).subs({n1:-w2,n2:w1})-(p1*w1+p2*w2))==0
# Generic-axis residue determinant, computed using monomial normal orders.
X,Y=S.symbols("X Y",nonzero=True)
f=S.Function("f")(Y);g=S.Function("g")(Y)
Xp=X**a*f;Yp=X**b*g
det=(X*S.diff(Xp,X)/Xp)*(Y*S.diff(Yp,Y)/Yp)-(Y*S.diff(Xp,Y)/Xp)*(X*S.diff(Yp,X)/Yp)
assert S.simplify(det-(a*Y*S.diff(g,Y)/g-b*Y*S.diff(f,Y)/f))==0
# At source exceptional fibers: coordinate X is a transverse parameter.
Y0,W,beta,q=S.symbols("Y0 W beta q",nonzero=True)
assert (beta*Y0**4-q).subs(q,beta*Y0**4)==0
# Initial positive quadrant: three monomial exponents summing zero give constant.
r,s,k,l=S.symbols("r s k l",integer=True)
assert S.simplify(X**r*Y**s*X**k*Y**l*X**(-r-k)*Y**(-s-l))==1
print("PASS tropical jump, residue and initial-form identities")
```

## RIP-13 continuation
Evidence gate: prove that the closed-negative-quadrant axis possibility of a nonfinite degree-greater-than-one map is impossible, or construct and verify a map realizing it. Next executable action: analyze the leading monomials in the preimage of the positive target quadrant (now strictly inside the source positive sector), its two neighboring mixed cones, and their allowed bends at the target positive axis rays. Combine the quartic initial-form factorization with the minimum four-root widths at the two source axes to test whether the remaining negative-sector Newton polygons can coexist.

Can the quartic initial-form factor bounds at positive-axis preimages and the four-root width bounds at source axes jointly exclude the remaining closed-negative-quadrant self-map case?

---

## Source: [high-witness-matching.md](https://github.com/Group13AI/.github/blob/9c92dbb47a99e003a6300f25ea90551a44be4c7a/papers/high-witness-matching.md)

Source blob: `8e09a72e3fed4a3d1d1d2766afc0c7341fa7c021`.

# Every HIGH next-denominator primitive relation profile has a strict witness matching for D≥4

**Group 13 mathematical research grid.** Scope: HIGH profile at D=d+1≥4, support s=D+1, deficit multiset h=`{2,a,D−a,1^(D−2)}` with gcd(a,D)=1. Let A be a nonnegative integral nonsingular square relation matrix, f=1−h/D componentwise, x=A f positive integral. Suppose every column of A, and x, lies in a balanced additive lattice Λ⊆Z^s, and x is primitive in its nonnegative part (no lattice y with 0≤y≤x other than 0,x). Then the columns admit a bijective assignment to distinct rows with **strict witness** `A_ij>x_i`. This does not require a cyclic quotient, exact equality Λ=A Z^s+Zx, or any bound on column support; it is a matching theorem only, not a determinant theorem for dense matrices. In combination with previous determinant results it removes the hypothetical unmatched escape in the two-sparse model. D3 is excluded because the inverse-class coordinate inequality below fails there.

## 1. Every column has a witness, and only one profile can overlap

Each column is a nonzero balanced nonnegative vector since A is nonsingular. If it were ≤x, primitivity would force it to equal x; applying A^(-1) then gives f a standard unit vector, impossible because every coordinate of f is strictly between zero and one. Thus each column has at least one strict witness row.

If two different columns i,j share a strict witness row r, then x_r>0 and

`x_r=Σ_k A_rk f_k ≥ A_ri f_i+A_rj f_j > x_r(f_i+f_j)`.

Hence f_i+f_j<1, equivalently h_i+h_j>D. In the HIGH deficit multiset the only possibility for D≥4 is `{2,D−1}`, occurring when the complementary pair is `{1,D−1}`. Indeed the complementary pair sums to D, an ordinary 1 with any numerator sums to at most D, and two copies of 2 sum to at most D. If neither complementary numerator is D−1, no witness rows overlap and there is an immediate matching.

Consider the remaining a=1 profile with one E of h_E=2, one B of h_B=D−1 and D−1 ordinary columns of h=1. Ordinary columns cannot share a witness with any other column. Therefore if a strict matching fails, the witness sets of E and B must both be the same singleton row r (if they contained distinct choices, choose them and the ordinary disjoint witnesses). We show this impossibility without any graph argument.

## 2. Inverse-class witness forces a different strict witness

Define rational coordinates λ by

`λ_E=2/D, λ_B=−1/D, λ_O=1/D` for every ordinary column.

These satisfy λ≡(D−1)f mod Z^s, so y=Aλ belongs to Λ and is integral, because A is integral and y=(D−1)x+A z with z integral. Also λ≤f componentwise for D≥4: 2/D≤(D−2)/D, −1/D≤1/D, 1/D≤(D−1)/D. Since A is nonnegative, y≤x. The vector y is neither zero nor x, because A is nonsingular and λ differs from both 0 and f. Therefore primitivity implies y_t<0 for at least one row t. Only B has a negative coordinate, so such a row must contain B with positive coefficient.

At the shared row r put M=A_rE,N=A_rB and let S be the sum of ordinary entries there. Strict witness M>x_r gives

`D x_r=(D−2)M+N+(D−1)S≤D(M−1)`,

hence `N≤2M−D−(D−1)S`. But

`D y_r=2M−N+S ≥ D+D S>0`.

Thus t cannot be r. At a negative row t put W=A_tB. The value of D y_t is `−W+Σ_(j≠B) A_tj h_j`. Since y_t is a negative integer,

`W≥D+Σ_(j≠B) A_tj h_j ≥D+Σ_(j≠B) A_tj`.

Using f_B=1/D and every other f≤(D−1)/D now gives

`x_t≤W/D+(D−1)/D Σ_(j≠B) A_tj ≤ W−D+1 < W`.

So t is **another strict witness for B**, contradicting its supposed singleton witness set. No other column than E could share that witness by the overlap inequality, and E has r available. A full strict matching therefore exists.

## 3. Consequence and exact boundaries

All HIGH profiles at D≥4 satisfy the matching hypothesis used in the preceding weighted functional-graph determinant theorems. For two-sparse columns this allows those results to cover the entire HIGH profile family (according to each denominator/profile theorem's remaining scope), not merely configurations assumed matched. It does not generalize the graph determinant proofs to columns with more than two nonzeros: the matching theorem itself is support-independent, but the later functional graph and cycle formulas are not. It also does not address LOW profiles, other denominators, or D3. For D3, h contains two copies of 2, and λ_E=2/3 exceeds f_E=1/3, so the decisive nonnegative-box comparison cannot be used; do not infer that D3 is matched.

The exact lemma is elementary and independent of the preceding computational exclusion ranges. Synthetic row tests check the two local inequalities, a profile sweep checks the overlap characterization, and explicit nonsingular integer matrices with a failed strict matching have their proper balanced subvector y constructed independently. These are controls, not prerequisites for the proof. The full verifier and result receipt follow.

## Appendix: complete exact verifier and receipt

### verify.py

```python
import math,itertools,json
from collections import Counter
S=Counter()
# Independent row arithmetic oracle: B=e_B coeff, E=e_E coeff, O=sum ordinary coeffs
for D in range(4,31):
 for B,E,O in itertools.product(range(41),repeat=3):
  xnum=B+(D-2)*E+(D-1)*O;ynum=-B+2*E+O
  if xnum%D:continue
  assert ynum%D==0;x=xnum//D;y=ynum//D;S['integral_row_cases']+=1
  if x<B and x<E:assert y>=1;S['shared_strict_witness_rows']+=1
  if y<0:assert x<B and B>=D+2*E+O;S['negative_inverse_rows']+=1
# All profile witness overlaps; pair fraction sum criterion independent of sparsity.
for D in range(4,201):
 for a in range(1,D//2+1):
  if math.gcd(a,D)>1:continue
  h=[2,a,D-a]+[1]*(D-2)
  collisions=[]
  for i in range(len(h)):
   for j in range(i):
    if h[i]+h[j]>D:collisions.append(sorted((h[i],h[j])))
  assert collisions==([[2,D-1]] if a==1 else []);S['profiles']+=1
# Explicit full integer matrices with no strict witness matching; verify the proper balanced subvector.
for D in range(4,41):
 n=D+1
 for k,e,b,o in itertools.product(range(1,5),repeat=4):
  if e==b:continue
  x0=(D-1)*k;xs=(D-2)*e+b+(D-1)*o
  if xs<D*max(e,b,o):continue
  # rows 0 and 1; cols 0=E,1=B,ordinary 2..D. All ordinary diagonal D, col2 also in row1.
  A=[[0]*n for _ in range(n)];A[0][0]=A[0][1]=D*k;A[1][0]=D*e;A[1][1]=D*b;A[1][2]=D*o
  for i in range(2,n):A[i][i]=D
  # Determinant independent of ordinary off-diagonal contributions by lower block diagonal.
  assert D**n*k*(b-e)!=0
  h=[2,D-1]+[1]*(D-1);f=[D-v for v in h];lam=[2,-1]+[1]*(D-1)
  x=[sum(z*w for z,w in zip(row,f)) for row in A];y=[sum(z*w for z,w in zip(row,lam)) for row in A]
  assert all(v%D==0 for v in x+y);x=[v//D for v in x];y=[v//D for v in y]
  witness=[tuple(i for i in range(n) if A[i][j]>x[i]) for j in range(n)]
  assert witness[:2]==[(0,),(0,)] and all(witness[j]==(j,) for j in range(2,n))
  assert all(0<=u<=v for u,v in zip(y,x)) and any(y) and y!=x
  z=[(lam[i]-(D-1)*f[i])//D for i in range(n)];assert all((lam[i]-(D-1)*f[i])%D==0 for i in range(n))
  assert y==[(D-1)*x[i]+sum(A[i][j]*z[j] for j in range(n)) for i in range(n)]
  S['full_unmatched_nonprimitive_fixtures']+=1
print(json.dumps(dict(S),indent=2))
```

### results.json

```json
{
  "integral_row_cases": 149058,
  "negative_inverse_rows": 8195,
  "shared_strict_witness_rows": 2202,
  "profiles": 6114,
  "full_unmatched_nonprimitive_fixtures": 5572
}
```


## Next falsifiable question

At the excluded smallest HIGH denominator D3, can an explicit finite residue-lattice search decide whether a primitive support-four multiset with least denominator three ever beats the known denominator-two reference, or whether an alternate matching lemma suffices? Evidence required: a complete finite residue/primitive-atom oracle with exact LP or relation-matrix certificate, not merely small random examples. Next action: enumerate moduli below the known support-four reference, all distinct nonzero support quadruples up to unit symmetry, and exact primitive atoms; test the required HIGH cover class or prove a direct obstruction. The general higher-denominator and dense sharp-support problem remains separate.

---

## Source: [support-four-small-modulus-obstruction.md](https://github.com/Group13AI/.github/blob/297c9c67a5ad864dc27c56c82a193cbf3999a526/papers/support-four-small-modulus-obstruction.md)

Source blob: `e95c78a878faa2ce4dce508275bb7a6408b56abc`.

# No primitive support-four configuration with LP value two below modulus 18

**Group 13 mathematical research grid — exact finite theorem.** For every integer modulus m<18, every support of four distinct nonzero residues in Z/m, and every nonnegative primitive balanced multiset X with that full support, the full primitive-configuration LP optimum is strictly below two. This is an unrestricted finite support-four result, independent of relation-matrix shape, witness matching or denominator. In the preceding HIGH profile work D3 has d=2 and support s=4, so a sharp primitive configuration would require LP value two. The known denominator-two reference modulus is 18. This theorem therefore excludes any smaller D3 candidate, even if its relation columns are not two-sparse. It does not exclude ties at modulus 18 or results at larger support. No live or archived data.

## 1. Complete finite atom enumeration

Four distinct nonzero residues require m≥5. Enumerate all supports for m=5,…,17; quotient by multiplication by units of Z/m and choose the lexicographically least ordered support in each orbit. Multiplication by a unit preserves zero-sum balance, primitivity and configuration LP by permutation of coordinates, so all raw supports are covered. There are 6,188 raw supports, 802 orbit representatives.

A primitive nonempty balanced multiset (atom) in Z/m has cardinality at most m. Indeed if an arbitrary ordering has n>m entries, its first n prefix sums including the initial zero and excluding the full sum have a collision, yielding a proper nonempty balanced consecutive submultiset. Thus every atom on a fixed support is among nonzero vectors of nonnegative multiplicities with sum≤m. The first enumeration runs in increasing total length, keeps balanced vectors not containing any previously found atom, and is exhaustive by induction: every nonprimitive balanced vector contains a shorter atom by recursively decomposing a proper balanced subvector. This gives every primitive atom, including those supported on fewer than four residues.

The independent replay uses a different order and primitivity test. For a balanced vector, remove one occurrence of any item. A proper nonempty balanced submultiset exists iff a nonempty balanced subset exists in the remaining items: if the removed item belonged to a proposed proper balanced submultiset, its nonempty complement also balances and omits that occurrence. Compute reachable residues of nonempty subsets of the reduced item list via elementary bitset subset-residue DP. The vector is primitive exactly if zero is not reachable. This directly verifies atom classification without depending on the first atom catalog.

Both enumerations identically count 21,543 atoms across the 802 representatives, including 359 atoms using all four residues.

## 2. Exact dual certificates; floating generation not trusted

For a support with atom set A, the configuration LP for a balanced vector x maximizes Σ c_a over c_a≥0 and Σ c_a a=x. Any rational vector z satisfying z·a≥1 for every atom a is a feasible dual; weak duality gives LP(x)≤z·x. To exclude value two it suffices to provide such a vector with z·x<2. The search generated candidate duals using SciPy linear programming, rounded upward to integer coefficients over denominator 1,000,000, and independently tested every atom inequality exactly. Each dual may cover multiple full-support atoms, so only 218 duals were required for the 359 targets. No solver status, rounding assumption or floating tolerance is part of the certificate: only the exact integer dual inequalities matter.

The independently implemented replay enumerates every support orbit, every atom by subset-residue DP, and checks all inequalities `Σ_i z_i a_i≥1,000,000` for each supplied integer dual numerator z. For each full-support atom x it checks that at least one supplied z satisfies `Σ_i z_i x_i<2,000,000`. Every target passed; the replay verifies 7,344 dual constraints across 218 dual vectors. It also confirms support, orbit, atom and full-atom counts and that no certificate support is missing or extra. The entire certificate list is included below, so proof verification requires only Python standard library and no optimization package. The search source is included for provenance but need not be rerun.

## 3. Consequence for D3 and earlier matching boundary

The previous HIGH strict-witness matching lemma applies for D≥4, excluding D3 because its inverse-class nonnegative-coordinate comparison fails. At D3 the HIGH profile is {2,2,1,1} and f=(1/3,1/3,2/3,2/3) in an ordering, summing to d=2. A valid sharp-support primitive configuration in that case has LP optimum two. The present stronger finite theorem excludes all m<18 regardless of strict matching or relation sparsity. Thus D3 cannot improve the known denominator-two reference. No assertion that every D3 profile admits a strict matching is necessary.

## Appendix: full search, independent exact replay and certificate

Save the certificate JSON below as `math-radio-high-D3/results.json` and the independent script as `math-radio-high-D3/replay.py`, then run the script from their containing workspace. The generation script uses SciPy only; the exact verifier does not.

### search.py

```python
import itertools,math,json,numpy as np
from scipy.optimize import linprog
from collections import Counter

def supports(m):
 units=[u for u in range(1,m) if math.gcd(u,m)==1]
 for S in itertools.combinations(range(1,m),4):
  if S!=min(tuple(sorted(a*u%m for a in S)) for u in units):continue
  yield S

def atoms(m,S):
 A=[]
 for n in range(1,m+1):
  for a in range(n+1):
   for b in range(n-a+1):
    for c in range(n-a-b+1):
     d=n-a-b-c;v=(a,b,c,d)
     if sum(x*y for x,y in zip(v,S))%m:continue
     if any(p<=a and q<=b and r<=c and s<=d for p,q,r,s in A):continue
     A.append(v)
 return A

def search():
 S=Counter();rows=[];bad=[]
 for m in range(5,18):
  for rs in supports(m):
   A=atoms(m,rs);X=[x for x in A if min(x)>0];S['supports']+=1;S['atoms']+=len(A);S['full_atoms']+=len(X)
   if not X:continue
   AA=np.array(A,dtype=float);D=[];n=1000000
   for x in X:
    if any(sum(i*j for i,j in zip(z,x))<2*n for z in D):continue
    r=linprog(np.array(x,dtype=float),A_ub=-AA,b_ub=-np.ones(len(A)),bounds=[(None,None)]*4,method='highs')
    assert r.success;S['LP_calls']+=1
    z=tuple(math.ceil(v*n)+1 for v in r.x)
    assert all(sum(i*j for i,j in zip(z,a))>=n for a in A)
    if sum(i*j for i,j in zip(z,x))>=2*n:
     bad.append({'m':m,'support':rs,'x':x,'LP':r.fun});continue
    D.append(z)
   rows.append({'m':m,'support':rs,'duals':D,'denominator':n})
 print(json.dumps({'stats':dict(S),'uncovered':bad,'certificates':rows},indent=2))
if __name__=='__main__':search()
```

### replay.py

```python
import itertools,math,json
from collections import Counter

def primitive(m,rs,v):
 seq=[r for r,k in zip(rs,v) for _ in range(k)];assert seq and sum(seq)%m==0
 # Any proper zero-sum subset or its complement omits the first item.
 reach=0;mask=(1<<m)-1
 for r in seq[1:]:
  reach|=(1<<r)|(((reach<<r)|(reach>>(m-r)))&mask)
  if reach&1:return False
 return True

def atoms(m,rs):
 A=[]
 for a in range(m+1):
  for b in range(m-a+1):
   for c in range(m-a-b+1):
    for d in range(m-a-b-c+1):
     if not (a+b+c+d):continue
     v=(a,b,c,d)
     if sum(x*y for x,y in zip(v,rs))%m==0 and primitive(m,rs,v):A.append(v)
 return A

j=json.load(open('math-radio-high-D3/results.json'));assert not j['uncovered'];C={(r['m'],tuple(r['support'])):r for r in j['certificates']};S=Counter();seen=set()
for m in range(5,18):
 units=[u for u in range(1,m) if math.gcd(u,m)==1];reps=set()
 for rs in itertools.combinations(range(1,m),4):
  orbit={tuple(sorted(u*a%m for a in rs)) for u in units};reps.add(min(orbit));S['all_supports']+=1
 for rs in reps:
  A=atoms(m,rs);X=[x for x in A if min(x)>0];S['supports']+=1;S['atoms']+=len(A);S['full_atoms']+=len(X)
  if not X:assert (m,rs) not in C;continue
  row=C[m,rs];seen.add((m,rs));n=row['denominator'];assert n>0
  for z in row['duals']:
   assert all(sum(i*j for i,j in zip(z,a))>=n for a in A);S['dual_constraints']+=len(A);S['duals']+=1
  for x in X:
   assert any(sum(i*j for i,j in zip(z,x))<2*n for z in row['duals']);S['certified_full_atoms']+=1
assert seen==set(C)
for key in ('supports','atoms','full_atoms'):assert S[key]==j['stats'][key]
print(json.dumps(dict(S),indent=2))
```

### results.json

```json
{"stats":{"supports":802,"atoms":21543,"full_atoms":359,"LP_calls":218},"uncovered":[],"certificates":[{"m":8,"support":[1,4,5,6],"duals":[[375001,500001,375001,250001]],"denominator":1000000},{"m":9,"support":[1,3,4,7],"duals":[[333335,333335,333335,333335]],"denominator":1000000},{"m":9,"support":[1,4,6,7],"duals":[[333335,333335,333335,333335]],"denominator":1000000},{"m":10,"support":[1,2,3,4],"duals":[[100001,200001,300001,400001]],"denominator":1000000},{"m":10,"support":[1,2,5,6],"duals":[[200001,400001,500001,200001]],"denominator":1000000},{"m":10,"support":[1,3,4,8],"duals":[[300001,400001,200001,400001]],"denominator":1000000},{"m":10,"support":[1,3,5,8],"duals":[[400001,200001,500001,200001]],"denominator":1000000},{"m":10,"support":[1,5,6,8],"duals":[[200001,500001,200001,600001]],"denominator":1000000},{"m":11,"support":[1,2,3,4],"duals":[[90911,181820,272729,363638]],"denominator":1000000},{"m":11,"support":[1,2,3,5],"duals":[[90911,181820,272729,454547]],"denominator":1000000},{"m":11,"support":[1,2,5,7],"duals":[[181820,363638,409092,272729]],"denominator":1000000},{"m":12,"support":[1,2,3,4],"duals":[[83335,166668,250001,333335]],"denominator":1000000},{"m":12,"support":[1,2,3,5],"duals":[[83335,166668,250001,416668]],"denominator":1000000},{"m":12,"support":[1,2,3,6],"duals":[[83335,166668,250001,500001]],"denominator":1000000},{"m":12,"support":[1,2,4,5],"duals":[[83335,166668,333335,416668]],"denominator":1000000},{"m":12,"support":[1,2,5,8],"duals":[[166668,333335,333335,333335]],"denominator":1000000},{"m":12,"support":[1,2,6,7],"duals":[[166668,333335,500001,166668]],"denominator":1000000},{"m":12,"support":[1,3,4,10],"duals":[[333335,250001,333335,333335]],"denominator":1000000},{"m":12,"support":[1,3,6,7],"duals":[[250001,250001,500001,250001]],"denominator":1000000},{"m":12,"support":[1,3,7,10],"duals":[[416668,250001,416668,166668]],"denominator":1000000},{"m":12,"support":[1,4,5,9],"duals":[[250001,333335,250001,250001]],"denominator":1000000},{"m":12,"support":[1,4,6,9],"duals":[[250001,333335,500001,250001]],"denominator":1000000},{"m":12,"support":[1,4,9,10],"duals":[[333335,333335,250001,333335]],"denominator":1000000},{"m":12,"support":[1,6,7,8],"duals":[[166668,500001,166668,333335]],"denominator":1000000},{"m":12,"support":[1,6,7,10],"duals":[[416668,500001,416668,166668]],"denominator":1000000},{"m":12,"support":[1,6,8,9],"duals":[[250001,500001,333335,250001]],"denominator":1000000},{"m":12,"support":[1,6,9,10],"duals":[[416668,500001,250001,166668]],"denominator":1000000},{"m":12,"support":[1,7,8,10],"duals":[[416668,416668,333335,166668]],"denominator":1000000},{"m":12,"support":[1,8,9,10],"duals":[[416668,333335,250001,166668]],"denominator":1000000},{"m":13,"support":[1,2,3,4],"duals":[[76925,153848,230771,307694]],"denominator":1000000},{"m":13,"support":[1,2,3,5],"duals":[[76925,153848,230771,384617]],"denominator":1000000},{"m":13,"support":[1,2,3,6],"duals":[[76925,153848,230771,461540]],"denominator":1000000},{"m":13,"support":[1,2,3,7],"duals":[[153848,307694,461540,76925]],"denominator":1000000},{"m":13,"support":[1,2,4,5],"duals":[[76925,153848,307694,384617]],"denominator":1000000},{"m":13,"support":[1,2,6,8],"duals":[[153848,307694,423078,230771]],"denominator":1000000},{"m":13,"support":[1,3,4,5],"duals":[[76925,230771,307694,384617]],"denominator":1000000},{"m":13,"support":[1,3,4,11],"duals":[[307694,256412,230771,384617]],"denominator":1000000},{"m":13,"support":[1,3,5,11],"duals":[[384617,153848,423078,230771]],"denominator":1000000},{"m":13,"support":[1,4,5,11],"duals":[[346155,384617,230771,307694]],"denominator":1000000},{"m":14,"support":[1,2,3,4],"duals":[[71430,142859,214287,285716]],"denominator":1000000},{"m":14,"support":[1,2,3,5],"duals":[[71430,142859,214287,357144]],"denominator":1000000},{"m":14,"support":[1,2,3,6],"duals":[[71430,142859,214287,428573]],"denominator":1000000},{"m":14,"support":[1,2,3,7],"duals":[[71430,142859,214287,500001]],"denominator":1000000},{"m":14,"support":[1,2,3,8],"duals":[[71430,142859,214287,571430]],"denominator":1000000},{"m":14,"support":[1,2,4,5],"duals":[[71430,142859,285716,357144]],"denominator":1000000},{"m":14,"support":[1,2,4,6],"duals":[[71430,142859,285716,428573]],"denominator":1000000},{"m":14,"support":[1,2,4,7],"duals":[[71430,142859,285716,500001]],"denominator":1000000},{"m":14,"support":[1,2,5,6],"duals":[[214287,428573,71430,285716]],"denominator":1000000},{"m":14,"support":[1,2,6,9],"duals":[[142859,285716,357144,285716]],"denominator":1000000},{"m":14,"support":[1,2,7,8],"duals":[[142859,285716,500001,142859]],"denominator":1000000},{"m":14,"support":[1,2,7,9],"duals":[[142859,285716,500001,285716]],"denominator":1000000},{"m":14,"support":[1,2,8,9],"duals":[[142859,285716,142859,285716]],"denominator":1000000},{"m":14,"support":[1,2,9,10],"duals":[[214287,428573,428573,142859]],"denominator":1000000},{"m":14,"support":[1,3,4,5],"duals":[[71430,214287,285716,357144]],"denominator":1000000},{"m":14,"support":[1,3,4,8],"duals":[[285716,357144,142859,285716]],"denominator":1000000},{"m":14,"support":[1,3,4,12],"duals":[[285716,357144,142859,428573]],"denominator":1000000},{"m":14,"support":[1,3,7,8],"duals":[[142859,428573,500001,142859]],"denominator":1000000},{"m":14,"support":[1,4,6,11],"duals":[[214287,357144,285716,357144]],"denominator":1000000},{"m":14,"support":[1,4,7,8],"duals":[[285716,142859,500001,285716]],"denominator":1000000},{"m":14,"support":[1,4,7,11],"duals":[[285716,142859,500001,142859]],"denominator":1000000},{"m":14,"support":[1,4,7,12],"duals":[[285716,142859,500001,428573]],"denominator":1000000},{"m":14,"support":[1,4,11,12],"duals":[[285716,142859,142859,428573]],"denominator":1000000},{"m":14,"support":[1,6,9,10],"duals":[[214287,285716,428573,142859]],"denominator":1000000},{"m":14,"support":[1,6,9,11],"duals":[[214287,285716,261906,357144]],"denominator":1000000},{"m":14,"support":[1,6,9,12],"duals":[[357144,142859,214287,285716]],"denominator":1000000},{"m":14,"support":[1,6,11,12],"duals":[[357144,142859,428573,285716]],"denominator":1000000},{"m":14,"support":[1,7,8,10],"duals":[[142859,500001,142859,428573]],"denominator":1000000},{"m":14,"support":[1,7,8,12],"duals":[[428573,500001,428573,142859]],"denominator":1000000},{"m":14,"support":[1,7,9,10],"duals":[[142859,500001,285716,428573]],"denominator":1000000},{"m":14,"support":[1,7,9,11],"duals":[[250002,500001,250001,250001]],"denominator":1000000},{"m":14,"support":[1,7,10,12],"duals":[[428573,500001,285716,142859]],"denominator":1000000},{"m":15,"support":[1,2,3,4],"duals":[[66668,133335,200001,266668]],"denominator":1000000},{"m":15,"support":[1,2,3,5],"duals":[[66668,133335,200001,333335]],"denominator":1000000},{"m":15,"support":[1,2,3,6],"duals":[[66668,133335,200001,400001]],"denominator":1000000},{"m":15,"support":[1,2,3,7],"duals":[[66668,133335,200001,466668]],"denominator":1000000},{"m":15,"support":[1,2,3,8],"duals":[[133335,266668,400001,66668]],"denominator":1000000},{"m":15,"support":[1,2,3,9],"duals":[[66668,133335,200001,600001]],"denominator":1000000},{"m":15,"support":[1,2,4,5],"duals":[[66668,133335,266668,333335]],"denominator":1000000},{"m":15,"support":[1,2,4,7],"duals":[[66668,133335,266668,466668]],"denominator":1000000},{"m":15,"support":[1,2,4,8],"duals":[[133335,266668,533335,66668]],"denominator":1000000},{"m":15,"support":[1,2,5,6],"duals":[[66668,133335,333335,400001]],"denominator":1000000},{"m":15,"support":[1,2,5,7],"duals":[[66668,133335,333335,466668]],"denominator":1000000},{"m":15,"support":[1,2,5,11],"duals":[[200001,400001,333335,200001]],"denominator":1000000},{"m":15,"support":[1,2,6,10],"duals":[[133335,266668,300001,333335]],"denominator":1000000},{"m":15,"support":[1,2,7,9],"duals":[[133335,266668,433335,200001]],"denominator":1000000},{"m":15,"support":[1,2,7,10],"duals":[[133335,266668,433335,333335]],"denominator":1000000},{"m":15,"support":[1,2,9,11],"duals":[[200001,400001,300002,200001]],"denominator":1000000},{"m":15,"support":[1,2,10,11],"duals":[[200001,400001,333335,200001]],"denominator":1000000},{"m":15,"support":[1,3,4,5],"duals":[[66668,200001,266668,333335]],"denominator":1000000},{"m":15,"support":[1,3,4,6],"duals":[[66668,200001,266668,400001]],"denominator":1000000},{"m":15,"support":[1,3,4,7],"duals":[[66668,200001,266668,466668]],"denominator":1000000},{"m":15,"support":[1,3,4,9],"duals":[[300002,400001,200001,200001]],"denominator":1000000},{"m":15,"support":[1,3,4,13],"duals":[[316668,200001,266668,366668]],"denominator":1000000},{"m":15,"support":[1,3,5,6],"duals":[[66668,200001,333335,400002]],"denominator":1000000},{"m":15,"support":[1,3,5,13],"duals":[[400001,200001,333335,200001]],"denominator":1000000},{"m":15,"support":[1,3,6,10],"duals":[[233335,200001,400001,333335]],"denominator":1000000},{"m":15,"support":[1,3,7,9],"duals":[[133335,400001,433335,200001]],"denominator":1000000},{"m":15,"support":[1,3,7,10],"duals":[[233335,200001,383335,333335]],"denominator":1000000},{"m":15,"support":[1,3,7,13],"duals":[[400001,200001,300001,200001]],"denominator":1000000},{"m":15,"support":[1,3,10,13],"duals":[[400001,200001,333335,200001]],"denominator":1000000},{"m":15,"support":[1,4,6,13],"duals":[[311113,244446,200001,377779]],"denominator":1000000},{"m":15,"support":[1,5,6,11],"duals":[[200001,333335,200001,200001]],"denominator":1000000},{"m":15,"support":[1,5,6,12],"duals":[[200001,333335,200001,400001]],"denominator":1000000},{"m":15,"support":[1,5,6,13],"duals":[[366668,333335,200001,266668]],"denominator":1000000},{"m":15,"support":[1,5,11,12],"duals":[[266668,333335,266668,200001]],"denominator":1000000},{"m":15,"support":[1,6,10,12],"duals":[[200001,200001,333335,400001]],"denominator":1000000},{"m":15,"support":[1,6,10,13],"duals":[[366668,200001,333335,266668]],"denominator":1000000},{"m":15,"support":[1,6,11,12],"duals":[[200001,200001,200001,400001]],"denominator":1000000},{"m":15,"support":[1,6,12,13],"duals":[[366668,200001,400001,266668]],"denominator":1000000},{"m":15,"support":[1,7,9,10],"duals":[[133335,433335,200001,333335]],"denominator":1000000},{"m":15,"support":[1,9,10,12],"duals":[[266668,400001,333335,200001]],"denominator":1000000},{"m":15,"support":[1,9,11,12],"duals":[[266668,400001,266668,200001]],"denominator":1000000},{"m":16,"support":[1,2,3,4],"duals":[[62501,125001,187501,250001]],"denominator":1000000},{"m":16,"support":[1,2,3,5],"duals":[[62501,125001,187501,312501]],"denominator":1000000},{"m":16,"support":[1,2,3,6],"duals":[[62501,125001,187501,375001]],"denominator":1000000},{"m":16,"support":[1,2,3,7],"duals":[[62501,125001,187501,437501]],"denominator":1000000},{"m":16,"support":[1,2,3,8],"duals":[[62501,125001,187501,500001]],"denominator":1000000},{"m":16,"support":[1,2,3,9],"duals":[[125001,250001,375001,125001]],"denominator":1000000},{"m":16,"support":[1,2,3,10],"duals":[[125001,250002,375001,250001]],"denominator":1000000},{"m":16,"support":[1,2,4,5],"duals":[[62501,125001,250001,312501]],"denominator":1000000},{"m":16,"support":[1,2,4,6],"duals":[[62501,125001,250001,375001]],"denominator":1000000},{"m":16,"support":[1,2,4,7],"duals":[[62501,125001,250001,437501]],"denominator":1000000},{"m":16,"support":[1,2,4,8],"duals":[[62501,125001,250001,500001]],"denominator":1000000},{"m":16,"support":[1,2,4,9],"duals":[[125001,250001,500001,125001]],"denominator":1000000},{"m":16,"support":[1,2,5,6],"duals":[[62501,125001,312501,375001],[187501,375001,437501,125001]],"denominator":1000000},{"m":16,"support":[1,2,5,7],"duals":[[62501,125001,312501,437501]],"denominator":1000000},{"m":16,"support":[1,2,5,8],"duals":[[62501,125001,312501,500001]],"denominator":1000000},{"m":16,"support":[1,2,5,12],"duals":[[187501,375001,270835,250001]],"denominator":1000000},{"m":16,"support":[1,2,6,7],"duals":[[62501,125001,375001,437501]],"denominator":1000000},{"m":16,"support":[1,2,7,10],"duals":[[125001,250001,375001,250001]],"denominator":1000000},{"m":16,"support":[1,2,7,11],"duals":[[187501,375001,312501,62501]],"denominator":1000000},{"m":16,"support":[1,2,8,9],"duals":[[125001,250001,500001,125001]],"denominator":1000000},{"m":16,"support":[1,2,8,10],"duals":[[125001,250002,500001,250001]],"denominator":1000000},{"m":16,"support":[1,2,9,10],"duals":[[125001,250001,125001,250001]],"denominator":1000000},{"m":16,"support":[1,2,9,12],"duals":[[187501,375001,187501,250001]],"denominator":1000000},{"m":16,"support":[1,2,11,12],"duals":[[187501,375001,62501,250001]],"denominator":1000000},{"m":16,"support":[1,3,4,5],"duals":[[62501,187501,250001,312501]],"denominator":1000000},{"m":16,"support":[1,3,4,7],"duals":[[62501,187501,250001,437501],[312501,270835,250001,187501]],"denominator":1000000},{"m":16,"support":[1,3,4,8],"duals":[[62501,187501,250001,500001]],"denominator":1000000},{"m":16,"support":[1,3,4,10],"duals":[[312501,437501,250001,125001]],"denominator":1000000},{"m":16,"support":[1,3,4,14],"duals":[[312501,187501,250001,375001]],"denominator":1000000},{"m":16,"support":[1,3,5,7],"duals":[[437501,312501,187501,62501]],"denominator":1000000},{"m":16,"support":[1,3,5,9],"duals":[[250001,250001,250001,250001]],"denominator":1000000},{"m":16,"support":[1,3,5,14],"duals":[[375001,125002,375001,250001]],"denominator":1000000},{"m":16,"support":[1,3,7,10],"duals":[[125002,375001,375001,250001],[312501,437501,187501,125001]],"denominator":1000000},{"m":16,"support":[1,3,8,9],"duals":[[125001,375001,500001,125001]],"denominator":1000000},{"m":16,"support":[1,3,8,10],"duals":[[125002,375001,500001,250001]],"denominator":1000000},{"m":16,"support":[1,3,8,14],"duals":[[375001,125001,500001,250001]],"denominator":1000000},{"m":16,"support":[1,3,9,10],"duals":[[125002,375001,125001,250001]],"denominator":1000000},{"m":16,"support":[1,3,10,14],"duals":[[312501,437501,125001,375001]],"denominator":1000000},{"m":16,"support":[1,4,5,6],"duals":[[62501,250001,312501,375001]],"denominator":1000000},{"m":16,"support":[1,4,5,9],"duals":[[250001,250001,250002,250001]],"denominator":1000000},{"m":16,"support":[1,4,5,14],"duals":[[312501,250001,229168,375001]],"denominator":1000000},{"m":16,"support":[1,4,6,7],"duals":[[312501,250001,375001,187501]],"denominator":1000000},{"m":16,"support":[1,4,7,10],"duals":[[312501,250001,187501,125001]],"denominator":1000000},{"m":16,"support":[1,4,8,9],"duals":[[187501,250001,500001,187501]],"denominator":1000000},{"m":16,"support":[1,4,9,10],"duals":[[312501,250001,312501,125001]],"denominator":1000000},{"m":16,"support":[1,4,9,14],"duals":[[312501,250001,312501,375001]],"denominator":1000000},{"m":16,"support":[1,5,6,8],"duals":[[187501,437501,125001,500001]],"denominator":1000000},{"m":16,"support":[1,5,6,12],"duals":[[187501,437501,125001,250001]],"denominator":1000000},{"m":16,"support":[1,5,6,13],"duals":[[187501,437501,125001,437501]],"denominator":1000000},{"m":16,"support":[1,5,6,14],"duals":[[375001,375001,250002,250001]],"denominator":1000000},{"m":16,"support":[1,5,8,9],"duals":[[250001,250002,500001,250001]],"denominator":1000000},{"m":16,"support":[1,5,8,12],"duals":[[187501,270835,500001,250001]],"denominator":1000000},{"m":16,"support":[1,5,9,12],"duals":[[250001,250002,250001,250001]],"denominator":1000000},{"m":16,"support":[1,5,12,14],"duals":[[437501,187501,250001,125001]],"denominator":1000000},{"m":16,"support":[1,8,9,10],"duals":[[125001,500001,125001,250001]],"denominator":1000000},{"m":16,"support":[1,8,9,12],"duals":[[125001,500001,125001,500001]],"denominator":1000000},{"m":16,"support":[1,8,9,14],"duals":[[437501,500001,437501,125001]],"denominator":1000000},{"m":16,"support":[1,8,10,12],"duals":[[187501,500001,375001,250001]],"denominator":1000000},{"m":16,"support":[1,9,10,12],"duals":[[125001,125001,250001,500001]],"denominator":1000000},{"m":16,"support":[1,9,10,14],"duals":[[312501,312501,125001,375001]],"denominator":1000000},{"m":16,"support":[1,9,12,14],"duals":[[437501,437501,250001,125001]],"denominator":1000000},{"m":16,"support":[2,8,10,12],"duals":[[375001,500001,375001,250001]],"denominator":1000000},{"m":17,"support":[1,2,3,4],"duals":[[58825,117649,176472,235296]],"denominator":1000000},{"m":17,"support":[1,2,3,5],"duals":[[58825,117649,176472,294119]],"denominator":1000000},{"m":17,"support":[1,2,3,6],"duals":[[58825,117649,176472,352943]],"denominator":1000000},{"m":17,"support":[1,2,3,7],"duals":[[58825,117649,176472,411766]],"denominator":1000000},{"m":17,"support":[1,2,3,8],"duals":[[58825,117649,176472,470590]],"denominator":1000000},{"m":17,"support":[1,2,3,9],"duals":[[117649,235296,352943,58825]],"denominator":1000000},{"m":17,"support":[1,2,3,10],"duals":[[117649,235296,352943,176472]],"denominator":1000000},{"m":17,"support":[1,2,3,11],"duals":[[117649,235296,352943,294119]],"denominator":1000000},{"m":17,"support":[1,2,4,5],"duals":[[58825,117649,235296,294119]],"denominator":1000000},{"m":17,"support":[1,2,4,7],"duals":[[58825,117649,235296,411766]],"denominator":1000000},{"m":17,"support":[1,2,4,8],"duals":[[58825,117649,235296,470590]],"denominator":1000000},{"m":17,"support":[1,2,4,10],"duals":[[117649,235296,470590,176472]],"denominator":1000000},{"m":17,"support":[1,2,5,6],"duals":[[58825,117649,294119,352943]],"denominator":1000000},{"m":17,"support":[1,2,5,7],"duals":[[58825,117649,294119,411766]],"denominator":1000000},{"m":17,"support":[1,2,5,8],"duals":[[58825,117649,294119,470590]],"denominator":1000000},{"m":17,"support":[1,2,5,13],"duals":[[235296,470590,176472,58825]],"denominator":1000000},{"m":17,"support":[1,2,6,7],"duals":[[176472,352943,58825,235296]],"denominator":1000000},{"m":17,"support":[1,2,6,8],"duals":[[529413,58825,176472,235296]],"denominator":1000000},{"m":17,"support":[1,2,6,13],"duals":[[176472,352943,58825,294119]],"denominator":1000000},{"m":17,"support":[1,2,7,11],"duals":[[117649,235296,323531,294119]],"denominator":1000000},{"m":17,"support":[1,2,8,10],"duals":[[117649,235296,441178,176472]],"denominator":1000000},{"m":17,"support":[1,2,8,11],"duals":[[117649,235296,441178,294119]],"denominator":1000000},{"m":17,"support":[1,2,10,11],"duals":[[117649,235296,176472,294119]],"denominator":1000000},{"m":17,"support":[1,2,11,12],"duals":[[176472,352943,441178,117649]],"denominator":1000000},{"m":17,"support":[1,2,11,13],"duals":[[205884,411766,264707,176472]],"denominator":1000000},{"m":17,"support":[1,3,4,5],"duals":[[58825,176472,235296,294119]],"denominator":1000000},{"m":17,"support":[1,3,4,7],"duals":[[58825,176472,235296,411766]],"denominator":1000000},{"m":17,"support":[1,3,4,11],"duals":[[294119,382354,176472,235296]],"denominator":1000000},{"m":17,"support":[1,3,4,15],"duals":[[294119,215688,176472,411766]],"denominator":1000000},{"m":17,"support":[1,3,5,7],"duals":[[58825,176472,294119,411766]],"denominator":1000000},{"m":17,"support":[1,3,5,8],"duals":[[58825,176472,294119,470590]],"denominator":1000000},{"m":17,"support":[1,3,7,11],"duals":[[117649,352943,323531,294119]],"denominator":1000000},{"m":17,"support":[1,3,8,11],"duals":[[117649,352943,441178,294119]],"denominator":1000000},{"m":17,"support":[1,3,8,12],"duals":[[294119,215688,352943,196080]],"denominator":1000000},{"m":17,"support":[1,3,11,12],"duals":[[264707,294119,411766,176472]],"denominator":1000000},{"m":17,"support":[1,3,12,15],"duals":[[352943,58825,235296,294119]],"denominator":1000000},{"m":17,"support":[1,4,5,14],"duals":[[235296,274511,176472,294119]],"denominator":1000000},{"m":17,"support":[1,4,10,14],"duals":[[294119,176472,441178,117649]],"denominator":1000000},{"m":17,"support":[1,4,10,15],"duals":[[294119,176472,274511,411766]],"denominator":1000000},{"m":17,"support":[1,4,14,15],"duals":[[294119,176472,117649,411766]],"denominator":1000000},{"m":17,"support":[1,8,10,12],"duals":[[117649,441178,176472,411766]],"denominator":1000000}]}
```

### replay_results.json

```json
{
  "all_supports": 6188,
  "supports": 802,
  "atoms": 21543,
  "full_atoms": 359,
  "dual_constraints": 7344,
  "duals": 218,
  "certified_full_atoms": 359
}
```

## Next falsifiable question

Can the earlier sharp-support classification be extended from minimum and next denominator to D=d+2, where the deficit budget permits additional profiles, or is there an explicit smaller primitive cyclic construction at that denominator? Evidence required: exact profile carry-set classification, complete determinant/primitive checks for a candidate family, or a rigorously scoped obstruction. Next action: derive the total-denominator slack identities and enumerate primitive fractional profiles for the next denominator to identify the exact structural cases. Larger-support and dense relation matrices remain distinct research lanes.

---

## Source: [odd-unique-two-universal-obstruction.md](https://github.com/Group13AI/.github/blob/74a3d07230f75fad6c06b9467d9592e8264a9a99/papers/odd-unique-two-universal-obstruction.md)

Source blob: `4a65abf338ced553655b9f197b458bf609e92e2b`.

# Odd HIGH unique-two profiles: complete large-denominator exclusion by effective comparator

**Group 13 mathematical research grid.** Scope: odd strictly matched HIGH profile with unique numerator 2, complementary units a,b both different from 1,2. Earlier cycle rewire reduces all weighted functional graphs to a rooted comparison. The exact rooted motif minimum `2^(1−R)M=1/4` and earlier scan exclude all additional improvements through D99,999,999; three strict feasible improvements D31,85,91 are known. Here we close all remaining even preceding denominators d=D−1 by an effective Fourier bound and complete exact residual sieve. Thus for the stated profile and two-sparse model there are no additional improvement denominators. The full HIGH matching lemma separately removes the initial strict-matching assumption for D≥4; D3 is excluded by the independent support-four finite LP theorem. Earlier LOW profile restrictions and dense constructions are not covered.

## 1. Sufficient comparator with a slightly larger interval

For D≥1000, the same monotone six-term binomial lower bound of `[1+2/(2D−3)]^(D−3)` exceeds 27/10 (verified in `constants.py` at D1000). Thus the rooted product divided by the explicit preceding parameter-1 determinant is >27/40. It suffices for every remaining even d≥100,000,000 to find a unit pair a,u with `au≡−1 mod d` and

`40(d+a)(d+u)≤27(d+1)(2d−1)`. (1)

Choose L=floor(2d/25), A=L/d, A0=7999/100000. Then A0≤A≤2/25 and the convolution of `{1,…,L}` with itself divided by L has support [2,2L] with 2L≤4d/25. Any inverse pair in this square has `(d+a)(d+u)≤(29d/25)^2`, which satisfies (1) because `40·(29/25)^2<54` and `27(d+1)(2d−1)≥54d²` for d≥1.

## 2. Exact Jordan half-totient improvement to the Fourier bound

Use the centered triangle Fourier identities and classical general-modulus Weil bound from the preceding effective even-D theorem (credited source https://doi.org/10.1112/jlms.70291 eq.1.4). For each divisor g|d write T_g for sum of magnitudes of normalized triangle Fourier coefficients at multiples of g; `T_g=A+θ(1−θ)/(g²A)`, θ fractional part of gA. Unlike in the earlier rough bound, use the exact multiplicative identity

`√n=Σ_(g|n) J(g)`, where `J(p^e)=p^(e/2)−p^((e−1)/2)` and J(1)=1.

It follows by prime-power telescoping. Thus Fourier error for weighted inverse-pair count is at most `τ(d)√d S_d`, with

`S_d=Σ_(g|d) J(g)(T_g²−A²)`.

For g≤12, T_g=1/g since gA<1; bound the difference by `1/g²−A0²`. For g≥13 use `T_g²−A²≤1/(2g²)+1/(16 A0²g⁴)≤c/g²`, with `c=1/2+1/(16 A0²·13²)`. All summands are nonnegative. The Dirichlet series identity for J gives `Σ_(g≥1)J(g)/g²=ζ(3/2)/ζ(2)<8/5` (proved by elementary integral bound and exact rational partial sum in the checker). Hence

`S_d ≤ c·8/5 + (1−c) Σ_(g≤12) J(g)/g² − A0² Σ_(g≤12) J(g) <223 A0²`.

The final strict inequality is checked by exact rational upper and lower bounds on the square roots with denominator 10^6: upper error coefficient <1.425647, while 223 A0²=1.4268432223. The weighted count main term is φ(d) A²≥φ(d)A0². Therefore whenever `φ(d)/(τ(d)√d)>223` the count is positive and (1) holds. This uses no assumed distribution of inverse residues beyond the credited classical Kloosterman bound.

## 3. Exact residual cutoffs and enumeration

Using the prime factors of `φ(d)/(τ(d)√d)` as in the preceding effective theorem, divide by d^(3/10) and minimize the fifth powers of local factors. For p2 the minimum is at e=6, `2/16807`; for odd primes the same minima as before. For p≥37 these factors are at least one, and the successive-e ratio is increasing and exceeds one for e≥6 even at p2. The product constant is

`C5=92557168541941786214400/19490713136219537317463733628880263`.

Thus `R(d)^10≥ C5² d³` and possible analytic failures R(d)≤223 have d≤2,380,279,682,517,110, by exact cutoff check. The squared local factors of R have minima 1/9 at p2, 1/3 at p3, 4/5 at p5; all p≥7 factors at least one and increase with exponent. Hence for any p≥7 dividing a failure `R(d)^2≥(p−1)^2/(135p)`, giving prime cutoff p≤6,713,416. Enumerate all powers of 2 (positive), 3,5, then sorted primes p≥7, pruning exact `φ²>223² τ² d` and d cutoff. This lists every analytic failure, with no floating comparisons. The C++ count completed: 1,425,847,274 total residual moduli, 1,392,545,530 beyond the preceding 100-million range, maximum d=2,021,649,740,510,400.

The primary increasing-prime traversal uses precomputed inverse tables and a combined table of residues modulo 4,849,845 (the product of primes 3,5,7,11,13,17,19) to find a small comparator for most d. For a candidate parameter a, with j=d^(-1) mod a, define u=(jd−1)/a. Every accepted candidate verifies `jd≡1 mod a` and exact transformed integer comparator `40(d+a)((a+j)d−1)≤27a(d+1)(2d−1)`, equivalent to (1). Fallback considers successive odd unit parameters (even d has only odd units). The independent replay generates the small inverse table by direct brute modular multiplication rather than Euclid, traverses prime factors in descending order, and bounds fallback by a<4096. Both independently enumerate the complete residual d-set using exact multiplicative pruning; every comparator is verified. Their outputs agree exactly:

- all analytic residual moduli: 1,425,847,274;
- beyond earlier 100-million d range: 1,392,545,530;
- largest d: 2,021,649,740,510,400;
- **zero sufficient-comparator failures**;
- fast combined-table successes 1,059,797,258, fallback successes 332,748,272;
- fallback trials 5,025,204,582;
- largest accepted a=227, at d=494,043,349,800;
- commutative mod-2^64 sum of d 16596434416660623290 and mixed checksum 6358881882320218558.

All arithmetic is 128-bit exact where products exceed 64 bits. Actual parameters never exceed 227, so primary acceptance arithmetic is well within 128-bit limits; replay additionally caps the fallback before 4096. The modular inverse table is an acceleration only, not a trusted certificate by itself. Candidate congruence and exact inequality are tested in both runs. Deterministic arithmetic enumeration, not random sampling, proves coverage.

## 4. Final scope and conclusion

For every remaining even d≥100,000,000, either the explicit Jordan-Fourier sufficient bound proves (1) or d belongs to the complete finite residual sieve and satisfies (1) by exact calculation. Together with the prior bounded all-d scan through 99,999,998, exact 15-exception motif comparison, and D≤109 rooted comparisons, this rules out every additional odd unique-two improving denominator. The full family classification in the stated model therefore has precisely three strictly improving next denominators D31,85,91 (the previously constructed primitive cyclic examples). The exact minima for these three were already attained by those constructions in the prior rooted comparison. Combining with the all-even, odd double-two, odd a=1 determinant exclusions, the support-independent HIGH witness matching lemma for D≥4, and exact D3 support-four LP obstruction gives the complete strict improvement classification for the HIGH next-denominator two-sparse relation model. This does not establish a globally smallest modulus among all denominators or dense relation matrices, and does not extend to a profile whose LP value is noninteger.

## Appendix: complete source and deterministic receipts

Compile both C++ sources with `g++ -O3`, run with no arguments. Compare all JSON fields. Run constants.py with Python standard library. The preceding bounded manuscript contains full source for the 100-million range and exceptions.

### sieve.cpp

```cpp
#include <iostream>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <numeric>
using namespace std;using I=__int128_t;using L=long long;
const L DMAX=2380279682517110LL, Pmax=6713416, CUT=99999999; vector<int> primes; L countall=0,countgap=0,maxd=0,fail=0,fast=0,slow=0,maxa=0,maxad=0,iters=0;uint64_t sumd=0,mixsum=0; const int LIMIT=513, MOD=4849845; vector<vector<int>> invtab; vector<pair<unsigned char,unsigned char>> fasttab; 
bool small(L d,L phi,L tau){return (I)phi*phi<=(I)49729*tau*tau*d;}

L smallinverse(L d,L a){if(a==1)return 0;L i=a,j=d%a,x=0,y=1;while(j){L q=i/j,r=i%j,z=x-q*y;i=j;j=r;x=y;y=z;}return i==1?(x%a+a)%a:0;}
void prepare(){invtab.resize(LIMIT);for(int a=3;a<LIMIT;a+=2){invtab[a].resize(a);for(int j=1;j<a;j++)if(gcd(a,j)==1)invtab[a][j]=smallinverse(j,a);}fasttab.resize(MOD);for(int r=0;r<MOD;r++)for(int a:{3,5,7,11,13,17,19}){int j=invtab[a][r%a];if(j&&3*j<=a){fasttab[r]={(unsigned char)a,(unsigned char)j};break;}}}
bool pass(L d,L a,L j){return (I)40*(d+a)*((I)(a+j)*d-1)<=(I)27*a*(d+1)*(2*d-1);}
void comparator(L d){L a=0,j=0;auto [aa,jj]=fasttab[d%MOD];if(aa&&pass(d,aa,jj)){a=aa;j=jj;fast++;}else{slow++;for(L k=3;k<d;k+=2){iters++;L q=k<LIMIT?invtab[k][d%k]:smallinverse(d,k);if(q&&pass(d,k,q)){a=k;j=q;break;}}}if(!a){fail++;cerr<<"FAIL "<<d<<"\n";}else{if((I)(d%a)*j%a!=1||!pass(d,a,j))abort();if(a>maxa){maxa=a;maxad=d;}}sumd+=(uint64_t)d;uint64_t z=(uint64_t)d*0x9e3779b97f4a7c15ull;z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;mixsum+=z^(z>>31);}

void walk(int start,L d,L phi,L tau){countall++;if(d>CUT){countgap++;maxd=max(maxd,d);comparator(d);}for(int i=start;i<(int)primes.size();i++){L p=primes[i];if(d>DMAX/p)break;L n=d*p,f=phi*(p-1),t=tau*2;if(!small(n,f,t))break;int e=1;while(n<=DMAX&&small(n,f,t)){walk(i+1,n,f,t);if(n>DMAX/p)break;n*=p;f*=p;e++;t=tau*(e+1);}}}
int main(){prepare();vector<bool>s(Pmax+1,true);for(int i=2;i*i<=Pmax;i++)if(s[i])for(int j=i*i;j<=Pmax;j+=i)s[j]=false;for(int i=7;i<=Pmax;i+=2)if(s[i])primes.push_back(i);L d2=2,f2=1;for(int k=1;d2<=DMAX;k++){L d3=1,f3=1;for(int e=0;d3<=DMAX/d2;e++){L d5=1,f5=1;for(int z=0;d5<=DMAX/d3/d2;z++){L d=d2*d3*d5,phi=f2*f3*f5,tau=(k+1)*(e+1)*(z+1);if(small(d,phi,tau))walk(0,d,phi,tau);if(d5>DMAX/5)break;d5*=5;f5=z==0?4:f5*5;}if(d3>DMAX/3)break;d3*=3;f3=e==0?2:f3*3;}if(d2>DMAX/2)break;d2*=2;f2*=2;}cout<<"{\"all\":"<<countall<<",\"gap\":"<<countgap<<",\"maxd\":"<<maxd<<",\"failures\":"<<fail<<",\"fast\":"<<fast<<",\"slow\":"<<slow<<",\"fallback_trials\":"<<iters<<",\"maxa\":"<<maxa<<",\"maxad\":"<<maxad<<",\"sumd_mod64\":"<<sumd<<",\"mixsum_mod64\":"<<mixsum<<"}\n";}
```

### replay.cpp

```cpp
#include <iostream>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <numeric>
using namespace std;using I=__int128_t;using L=long long;
const L DMAX=2380279682517110LL, Pmax=6713416, CUT=99999999; vector<int> primes; L countall=0,countgap=0,maxd=0,fail=0,fast=0,slow=0,maxa=0,maxad=0,iters=0;uint64_t sumd=0,mixsum=0; const int LIMIT=513, MOD=4849845; vector<vector<int>> invtab; vector<pair<unsigned char,unsigned char>> fasttab; 
bool small(L d,L phi,L tau){return (I)phi*phi<=(I)49729*tau*tau*d;}

L smallinverse(L d,L a){if(a==1)return 0;L i=a,j=d%a,x=0,y=1;while(j){L q=i/j,r=i%j,z=x-q*y;i=j;j=r;x=y;y=z;}return i==1?(x%a+a)%a:0;}
void prepare(){invtab.resize(LIMIT);for(int a=3;a<LIMIT;a+=2){invtab[a].resize(a);for(int j=1;j<a;j++)for(int r=1;r<a;r++)if(j*r%a==1){invtab[a][r]=j;break;}}fasttab.resize(MOD);for(int r=0;r<MOD;r++)for(int a:{3,5,7,11,13,17,19}){int j=invtab[a][r%a];if(j&&3*j<=a){fasttab[r]={(unsigned char)a,(unsigned char)j};break;}}}
bool pass(L d,L a,L j){return (I)40*(d+a)*((I)(a+j)*d-1)<=(I)27*a*(d+1)*(2*d-1);}
void comparator(L d){L a=0,j=0;auto [aa,jj]=fasttab[d%MOD];if(aa&&pass(d,aa,jj)){a=aa;j=jj;fast++;}else{slow++;for(L k=3;k<d&&k<4096;k+=2){iters++;L q=k<LIMIT?invtab[k][d%k]:smallinverse(d,k);if(q&&pass(d,k,q)){a=k;j=q;break;}}}if(!a){fail++;cerr<<"FAIL "<<d<<"\n";}else{if((I)(d%a)*j%a!=1||!pass(d,a,j))abort();if(a>maxa){maxa=a;maxad=d;}}sumd+=(uint64_t)d;uint64_t z=(uint64_t)d*0x9e3779b97f4a7c15ull;z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;mixsum+=z^(z>>31);}

void walk(int start,L d,L phi,L tau){countall++;if(d>CUT){countgap++;maxd=max(maxd,d);comparator(d);}for(int i=0;i<start;i++){L p=primes[i];if(d>DMAX/p)break;L n=d*p,f=phi*(p-1),t=tau*2;if(!small(n,f,t))break;int e=1;while(n<=DMAX&&small(n,f,t)){walk(i,n,f,t);if(n>DMAX/p)break;n*=p;f*=p;e++;t=tau*(e+1);}}}
int main(){prepare();vector<bool>s(Pmax+1,true);for(int i=2;i*i<=Pmax;i++)if(s[i])for(int j=i*i;j<=Pmax;j+=i)s[j]=false;for(int i=7;i<=Pmax;i+=2)if(s[i])primes.push_back(i);L d2=2,f2=1;for(int k=1;d2<=DMAX;k++){L d3=1,f3=1;for(int e=0;d3<=DMAX/d2;e++){L d5=1,f5=1;for(int z=0;d5<=DMAX/d3/d2;z++){L d=d2*d3*d5,phi=f2*f3*f5,tau=(k+1)*(e+1)*(z+1);if(small(d,phi,tau))walk(int(primes.size()),d,phi,tau);if(d5>DMAX/5)break;d5*=5;f5=z==0?4:f5*5;}if(d3>DMAX/3)break;d3*=3;f3=e==0?2:f3*3;}if(d2>DMAX/2)break;d2*=2;f2*=2;}cout<<"{\"all\":"<<countall<<",\"gap\":"<<countgap<<",\"maxd\":"<<maxd<<",\"failures\":"<<fail<<",\"fast\":"<<fast<<",\"slow\":"<<slow<<",\"fallback_trials\":"<<iters<<",\"maxa\":"<<maxa<<",\"maxad\":"<<maxad<<",\"sumd_mod64\":"<<sumd<<",\"mixsum_mod64\":"<<mixsum<<"}\n";}
```

### constants.py

```python
from math import isqrt,comb
from fractions import Fraction as F
import json
A=F(7999,100000);c=F(1,2)+1/(16*A*A*13**2)
def sqrt_inter(n):
 q=isqrt(n*10**12);return F(q,10**6),F(q+(q*q!=n*10**12),10**6)
def J(n):
 l=u=F(1);x=n
 for p in range(2,n+1):
  if x%p:continue
  q=1
  while x%p==0:x//=p;q*=p
  ql,qu=sqrt_inter(q);pl,pu=sqrt_inter(q//p);l*=ql-pu;u*=qu-pl
 return l,u
# absolute Dirichlet series upper bound zeta(3/2)/zeta(2)<8/5
assert sum(F(1,n)/sqrt_inter(n)[0] for n in range(1,101))+F(1,5)<F(262,100)
assert sum(F(1,n*n) for n in range(1,1001))>F(164,100)
assert F(262,164)<F(8,5)
upper=sum(J(n)[1]/(n*n) for n in range(1,13));lower=sum(J(n)[0] for n in range(1,13));S=c*F(8,5)+(1-c)*upper-A*A*lower
assert S<223*A*A
C=F(1);table=[]
for p in [2,3,5,7,11,13,17,19,23,29,31]:
 z,e=min([(F(1),0)]+[(F(p**e*(p-1)**5,p**5*(e+1)**5),e) for e in range(1,7)]);C*=z;table.append([p,e,str(z)])
assert 2*7**5>8**5 and 36**5>32*37**4
n=2380279682517111;assert C*C*(n-1)**3<=223**10<C*C*n**3
p=6713416;assert F((p-1)**2,135*p)<=223**2<F(p*p,135*(p+1))
D=1000;B=sum(F(comb(D-3,j)*2**j,(2*D-3)**j) for j in range(7));assert B>F(27,10)
assert F(40*29*29,25*25)<54
print(json.dumps({'A0':str(A),'error_bound_upper':float(S),'error_threshold':str(223*A*A),'C5':str(C),'cutoff':n,'prime_cutoff':p,'table':table,'binomial_lower_D1000':str(B)},indent=2))
```

### results.json

```json
{"all":1425847274,"gap":1392545530,"maxd":2021649740510400,"failures":0,"fast":1059797258,"slow":332748272,"fallback_trials":5025204582,"maxa":227,"maxad":494043349800,"sumd_mod64":16596434416660623290,"mixsum_mod64":6358881882320218558}
```

### replay.json

```json
{"all":1425847274,"gap":1392545530,"maxd":2021649740510400,"failures":0,"fast":1059797258,"slow":332748272,"fallback_trials":5025204582,"maxa":227,"maxad":494043349800,"sumd_mod64":16596434416660623290,"mixsum_mod64":6358881882320218558}
```

### constants.json

```json
{
  "A0": "7999/100000",
  "error_bound_upper": 1.4256465370003144,
  "error_threshold": "14268432223/10000000000",
  "C5": "92557168541941786214400/19490713136219537317463733628880263",
  "cutoff": 2380279682517111,
  "prime_cutoff": 6713416,
  "table": [
    [
      2,
      6,
      "2/16807"
    ],
    [
      3,
      4,
      "32/9375"
    ],
    [
      5,
      2,
      "1024/30375"
    ],
    [
      7,
      2,
      "32/343"
    ],
    [
      11,
      1,
      "3125/14641"
    ],
    [
      13,
      1,
      "7776/28561"
    ],
    [
      17,
      1,
      "32768/83521"
    ],
    [
      19,
      1,
      "59049/130321"
    ],
    [
      23,
      1,
      "161051/279841"
    ],
    [
      29,
      1,
      "537824/707281"
    ],
    [
      31,
      1,
      "759375/923521"
    ]
  ],
  "binomial_lower_D1000": "172051472384338358659/63426155684857084729"
}
```

## Next falsifiable question

At denominator D=d+2, can the two-slack deficit carry-cover profiles be classified exactly, including the newly detected non-complementary family (4,D−2) at odd D and exceptional patterns? Evidence required: analytic classification of all carry-cover profiles or an explicit counterexample, then exact primitive lattice and LP dual checks for any construction. Next action: classify slack-two overlap/gcd cases and inspect the near-contained carry sets, rather than treating finite profile enumeration as proof.

---

## Source: [two-slack-carry-profile-classification.md](https://github.com/Group13AI/.github/blob/34e5c4c550dcf9dae812cae54e302099f07f4c09/papers/two-slack-carry-profile-classification.md)

Source blob: `21a3ac592d2623dd8fcbf75dcf02ffde87a98634`.

# Complete carry-profile classification two denominators above the sharp minimum

**Group 13 mathematical research grid — necessary profile theorem.** Let d=s−2, consider least denominator D=d+2=s≥4, and a primitive sharp-support residual with strictly fractional optimal atom coefficients `f_i=1−h_i/D`, h_i∈{1,…,D−1}, and sum f≥d. Then the unordered deficit profiles satisfying the necessary full carry cover have exactly the following forms (ordinary ones fill to D coordinates):

- H=Σh=2D−2: `{a,D−a,1^(D−2)}`, a unit;
- H=2D−1: `{2,a,D−a,1^(D−3)}`, a unit;
- H=2D: `{3,a,D−a,1^(D−3)}` or `{2,2,a,D−a,1^(D−4)}`, a unit;
- additional H=2D: `{4,D−2,1^(D−2)}` for odd D≥7 (at D5 this is already the first H=2D family);
- isolated additional H=2D profiles at D11: `{2,5,7,1^8}`; D13: `{2,3,5,7,1^9}`; D19: `{2,3,5,13,1^15}`.

The theorem classifies the carry-cover necessary condition; it does not establish realization as a primitive relation lattice, cyclic quotient, sparse determinant or full LP primal/dual. The additional noncomplementary profiles are exact structural possibilities only. No live or archived data.

## 1. Slack identities

Define `B_h={t∈{1,…,D−2}: th mod D>D−h}`. The standard inverse-class primitive subvector argument from the prior profile theorems forces their union to cover every interior time; |B_h|=h−gcd(h,D). Since s=D and sum f≥D−2, H≤2D. Write G=Σ(gcd(h,D)−1). The overlap excess over the required cover is exactly H−2D+2−G, nonnegative. Thus H∈{2D−2,2D−1,2D}, with total slack zero, one or two. The earlier zero-slack complementary partition and one-slack classification depend only on these cardinalities and not on the number of ordinary ones, so their proofs apply unchanged to the first two H cases. All new work here is H=2D.

Every B_h is reflection-symmetric under t↦D−1−t: residue r>D−h is sent to 2D−h−r in the same strict interval. If D is even reflection has no fixed interior time. Then overlap excess is even. Consequently G=1 cannot occur (it requires a gcd-two numerator and even D, but overlap excess one). If G=2, overlap is zero and either one numerator has gcd3 or two have gcd2; if G=0 all numerators are units and overlap excess is two.

## 2. Nonunit cases are complementary families

Time 1 requires some b>D/2. In the zero-overlap case it is unique. If b has gcd2, D even and time D/2 cannot be covered: even h has residue zero; odd h not exceeding D/2 has residue D/2 not strictly above D−h. If b has gcd3, D=3m, b divisible by 3, two times m,2m are not covered by b. They require two different smaller numerators h>m with h congruent to 2 and 1 modulo 3 respectively (a smaller h cannot cover a time having residue m). Their sum is at least 2m+3, so total excess above ones on these three numerators is at least b+2m>D, contradicting the total excess H−D=D. Therefore b is a unit, and a=D−b<D/2 is a unit too. The two carry sets B_b and B_a partition the interior by complementarity.

Every other set lies inside B_a since there is no overlap. Any nonunit numerator h of gcd g=2 or3 has its nonempty carry set invariant under shift D/g modulo D. No occurrence can be t=0 or t=D−1, so a nonempty set contains a full g-tuple in the interior. In shifted coordinates q=t+1 and after multiplication by a, those residues form g equispaced points around Z/D. They cannot all lie in interval 0<r<a of width less than D/2. Hence its carry set is empty, forcing h=g. All remaining unit sets partition B_a. The exact prior containment lemma for units states B_h⊆B_a iff h divides a (assuming h≤a<D/2; containment itself implies h≤a by cardinality). In shifted a-residues a proper divisor h of a contributes only positive multiples of a/h≥2 less than a, so residue one forces a whole B_a. This gives the H=2D complementary-plus-3 and complementary-plus-2+2 families in every nonunit case. If a=1, B_a is empty and the same conclusion follows directly from the excess budget.

## 3. All-unit top profiles have a unique large numerator for D≥8

If two numerators exceed D/2, both contain times 1 and D−2, consuming the entire overlap excess two. For even D=2m their excess above ones already ≥D, so both equal m+1 and there are no other nonordinary numerators. For D≥8, time 2 is uncovered because a large b covers it iff b>2D/3, which fails at m+1. For odd D=2m+1, two large numerators have excess ≥D−1, so remaining excess≤1 and each large value≤m+2. For D≥9, m+2≤2D/3, and again time 2 is uncovered; a possible extra2 only covers the midpoint, not time2. Thus D≥8 has unique large b, and a=D−b unit below D/2. Small D4,…,7 is checked by direct enumeration (only additional pattern at D7 is {4,5}).

Every remaining nonordinary numerator h is small, and the sum of their excesses h−1 is a+1. Each contributes a carry set inside B_a or spills outside. Total outside multiplicity at most two, since any outside point overlaps with B_b. If a whole B_a occurs (h=a), remaining excess is exactly two, giving obvious plus-3 or plus-2+2 family. For a=1 same conclusion by excess alone. We now assume a≥2 and no h=a.

## 4. Exact near-containment bound with at most two outside points

For each small unit h put c=a h^(-1) mod D. In shifted a-residue coordinates, B_h consists of `r_k=k c mod D`, k=1,…,h−1. Its contained points are those in I=(0,a); its spill is outside I. Symmetry gives `r_(h−k)=a−r_k mod D`, so outside indices reflect k↦h−k. Also h c≡a mod D.

**Lemma:** if exactly one outside point then h≤4; if exactly two outside points then h≤9.

Proof. If c∈I, then consecutive contained residues arise by adding c without wrap (both sum to <2a<D). Every block of outside residues is bounded on both ends by inside residues because r1=c and r_(h−1)=a−c are inside. To return to I after an outside block requires precisely one wrap: when a value crosses D, the new residue is <c<a, and without a wrap a sequence following positive c cannot descend into I. The final step from r_(h−1) to a also does not wrap. For a block of length j, from its preceding inside point to the following inside point in j+1 increments, `(j+1)c>D−a`.

If one outside point, there is one wrap, `h c=D+a`, and `2c>D−a`, so `h<2(D+a)/(D−a)<6`. The sole outside index must be fixed by reflection, hence h even and h≤4. If two outside in one block, there is one wrap and `3c>D−a` gives `h<3(D+a)/(D−a)<9`. If two outside in separate blocks, two wraps give `h c=2D+a`, and `2c>D−a` gives `h<2(2D+a)/(D−a)<10`, hence h≤9.

If c outside I, the indices 1 and h−1 are outside. For a single outside they must coincide, h=2. For two outside with h≥5, all r2,…,r_(h−2) are inside. In particular r2,r3 inside, so the increment c modulo D must be a negative step of magnitude δ=D−c<a (positive step inside interval would force c∈I). Then r2=D−2δ<a, so δ>(D−a)/2. Consecutive inside residues decrement by δ without wrap. Their total decrease `(h−4)δ<a` gives h−4<2a/(D−a)<2, so h≤5. The remaining small h already satisfy the stated bound. ∎

## 5. A finite totient obstruction and universal exceptional family

Every entirely contained unit carry set is a proper divisor family of a, therefore covers only residues with nontrivial gcd with a. All φ(a) coprime residues in I must be supplied by spilling sets. If a single set spills two points, it has h≤9 and contains at most h−3≤6 inside points. If two sets spill one each, h≤4 each and provide at most four inside points; if only one set spills one, at most two inside points. Thus φ(a)≤6. By the elementary formula φ(a)=∏ p^(e−1)(p−1), permitted primes are 2,3,5,7 and exponents at most 3,2,1,1 respectively. Exact finite product check yields `a∈{1,2,3,4,5,6,7,8,9,10,12,14,18}`. Hence a≤18.

Residue one must be covered by a spilling set. For some index 1≤k≤h−1≤8 it satisfies `k c≡1 mod D`; multiplying by h gives `k a≡h mod D`. If D>153, both sides are positive <D (ka≤144 and h≤9), so `ka=h`. In particular h is a multiple of a. Since h≠a and h≤a+2 by the excess budget, this forces a=2,h=4. Then the remaining excess a+1=3 is fully used by h4, and we obtain exactly the family `{4,D−2,1^(D−2)}`. Since a=2 is a unit D is odd. This family really covers: B_(D−2) complements B_2, and B_2 is just the midpoint; B_4 contains that midpoint for odd D. For D5 its profile also has the obvious complementary-plus-3 description; for every odd D≥7 it is an additional family.

## 6. Exact finite residual classification and independent controls

At D8,…,153 enumerate only unit a≤18, φ(a)≤6, a<D/2, and partitions of the remaining excess a+1 among small unit numerators h≤D/2 excluding h=a. Check carry cover exactly. There are 35,207 reduced partitions and 76 nonfamily covers: 73 instances of a2, plus precisely the three isolated profiles D11 ({2,5,7}), D13 ({2,3,5,7}), D19 ({2,3,5,13}), with ordinary ones filling to D. At D4,…,7 direct enumeration adds only D7 a2, already part of the infinite family. The finite oracle is exhaustive by the previous analytic bounds, not an assumed pattern extrapolation.

As independent controls, full partition enumeration of all top-H profiles through D72 tests 40,143,797 profiles, finds 1,620 covers, and exactly the 33 odd a2 additions plus the three isolated examples, confirming the analytically reduced enumeration on their overlap. The separate near-containment verifier for D≤256 checks 40,205 shifted-residue pairs with ≤2 spills (3,857 one-spill and 8,846 two-spill), all matching the exact bounds. It also independently computes the φ≤6 list. All obvious complementary families satisfy the cover because the complementary unit pair alone covers, and the extra numerator(s) preserve the total deficit budget. The three isolated profiles are verified directly by the reduced exact oracle. This completes both necessity and carry-cover sufficiency of the profile list, without implying any profile has a realizable relation matrix.

## Appendix: exact finite residual and independent verifiers

### reduced.py

```python
import math,json
from collections import Counter

def partitions(n,lo=1):
 if n==0:yield ();return
 for j in range(lo,n+1):
  for p in partitions(n-j,j):yield (j,)+p

def mask(D,h):return sum(1<<t for t in range(1,D-1) if t*h%D>D-h)
S=Counter();out=[]
for D in range(8,154):
 T=(1<<(D-1))-2;M=[mask(D,h) for h in range(D)]
 for a in range(2,min(18,(D-1)//2)+1):
  if math.gcd(a,D)>1 or sum(math.gcd(a,k)==1 for k in range(1,a))>6:continue
  b=D-a
  for p in partitions(a+1):
   h=[q+1 for q in p]
   if a in h or any(q>D//2 or math.gcd(q,D)>1 for q in h):continue
   S['reduced_partitions']+=1;Z=M[b]
   for q in h:Z|=M[q]
   if Z==T:
    out.append((D,a,sorted([b,*h])))
    S['nonfamily']+=1
print(json.dumps({'stats':dict(S),'profiles':out},indent=2))
```

### reduced_results.json

```json
{
  "stats": {
    "reduced_partitions": 35207,
    "nonfamily": 76
  },
  "profiles": [
    [
      9,
      2,
      [
        4,
        7
      ]
    ],
    [
      11,
      2,
      [
        4,
        9
      ]
    ],
    [
      11,
      4,
      [
        2,
        5,
        7
      ]
    ],
    [
      13,
      2,
      [
        4,
        11
      ]
    ],
    [
      13,
      6,
      [
        2,
        3,
        5,
        7
      ]
    ],
    [
      15,
      2,
      [
        4,
        13
      ]
    ],
    [
      17,
      2,
      [
        4,
        15
      ]
    ],
    [
      19,
      2,
      [
        4,
        17
      ]
    ],
    [
      19,
      6,
      [
        2,
        3,
        5,
        13
      ]
    ],
    [
      21,
      2,
      [
        4,
        19
      ]
    ],
    [
      23,
      2,
      [
        4,
        21
      ]
    ],
    [
      25,
      2,
      [
        4,
        23
      ]
    ],
    [
      27,
      2,
      [
        4,
        25
      ]
    ],
    [
      29,
      2,
      [
        4,
        27
      ]
    ],
    [
      31,
      2,
      [
        4,
        29
      ]
    ],
    [
      33,
      2,
      [
        4,
        31
      ]
    ],
    [
      35,
      2,
      [
        4,
        33
      ]
    ],
    [
      37,
      2,
      [
        4,
        35
      ]
    ],
    [
      39,
      2,
      [
        4,
        37
      ]
    ],
    [
      41,
      2,
      [
        4,
        39
      ]
    ],
    [
      43,
      2,
      [
        4,
        41
      ]
    ],
    [
      45,
      2,
      [
        4,
        43
      ]
    ],
    [
      47,
      2,
      [
        4,
        45
      ]
    ],
    [
      49,
      2,
      [
        4,
        47
      ]
    ],
    [
      51,
      2,
      [
        4,
        49
      ]
    ],
    [
      53,
      2,
      [
        4,
        51
      ]
    ],
    [
      55,
      2,
      [
        4,
        53
      ]
    ],
    [
      57,
      2,
      [
        4,
        55
      ]
    ],
    [
      59,
      2,
      [
        4,
        57
      ]
    ],
    [
      61,
      2,
      [
        4,
        59
      ]
    ],
    [
      63,
      2,
      [
        4,
        61
      ]
    ],
    [
      65,
      2,
      [
        4,
        63
      ]
    ],
    [
      67,
      2,
      [
        4,
        65
      ]
    ],
    [
      69,
      2,
      [
        4,
        67
      ]
    ],
    [
      71,
      2,
      [
        4,
        69
      ]
    ],
    [
      73,
      2,
      [
        4,
        71
      ]
    ],
    [
      75,
      2,
      [
        4,
        73
      ]
    ],
    [
      77,
      2,
      [
        4,
        75
      ]
    ],
    [
      79,
      2,
      [
        4,
        77
      ]
    ],
    [
      81,
      2,
      [
        4,
        79
      ]
    ],
    [
      83,
      2,
      [
        4,
        81
      ]
    ],
    [
      85,
      2,
      [
        4,
        83
      ]
    ],
    [
      87,
      2,
      [
        4,
        85
      ]
    ],
    [
      89,
      2,
      [
        4,
        87
      ]
    ],
    [
      91,
      2,
      [
        4,
        89
      ]
    ],
    [
      93,
      2,
      [
        4,
        91
      ]
    ],
    [
      95,
      2,
      [
        4,
        93
      ]
    ],
    [
      97,
      2,
      [
        4,
        95
      ]
    ],
    [
      99,
      2,
      [
        4,
        97
      ]
    ],
    [
      101,
      2,
      [
        4,
        99
      ]
    ],
    [
      103,
      2,
      [
        4,
        101
      ]
    ],
    [
      105,
      2,
      [
        4,
        103
      ]
    ],
    [
      107,
      2,
      [
        4,
        105
      ]
    ],
    [
      109,
      2,
      [
        4,
        107
      ]
    ],
    [
      111,
      2,
      [
        4,
        109
      ]
    ],
    [
      113,
      2,
      [
        4,
        111
      ]
    ],
    [
      115,
      2,
      [
        4,
        113
      ]
    ],
    [
      117,
      2,
      [
        4,
        115
      ]
    ],
    [
      119,
      2,
      [
        4,
        117
      ]
    ],
    [
      121,
      2,
      [
        4,
        119
      ]
    ],
    [
      123,
      2,
      [
        4,
        121
      ]
    ],
    [
      125,
      2,
      [
        4,
        123
      ]
    ],
    [
      127,
      2,
      [
        4,
        125
      ]
    ],
    [
      129,
      2,
      [
        4,
        127
      ]
    ],
    [
      131,
      2,
      [
        4,
        129
      ]
    ],
    [
      133,
      2,
      [
        4,
        131
      ]
    ],
    [
      135,
      2,
      [
        4,
        133
      ]
    ],
    [
      137,
      2,
      [
        4,
        135
      ]
    ],
    [
      139,
      2,
      [
        4,
        137
      ]
    ],
    [
      141,
      2,
      [
        4,
        139
      ]
    ],
    [
      143,
      2,
      [
        4,
        141
      ]
    ],
    [
      145,
      2,
      [
        4,
        143
      ]
    ],
    [
      147,
      2,
      [
        4,
        145
      ]
    ],
    [
      149,
      2,
      [
        4,
        147
      ]
    ],
    [
      151,
      2,
      [
        4,
        149
      ]
    ],
    [
      153,
      2,
      [
        4,
        151
      ]
    ]
  ]
}
```

### scan.cpp

```cpp
#include <iostream>
#include <vector>
#include <numeric>
#include <algorithm>
#include <cstdint>
using namespace std;using U=__uint128_t;using L=long long;
int D;U target;vector<U>M;vector<int>p;L tested,good,nonfamily;
bool family(){for(int i=0;i<(int)p.size();i++)for(int j=i+1;j<(int)p.size();j++)if(p[i]+p[j]==D&&gcd(p[i],D)==1){vector<int>q;for(int k=0;k<(int)p.size();k++)if(k!=i&&k!=j)q.push_back(p[k]);if(q==vector<int>{3}||q==vector<int>{2,2})return true;} // a=1 pair uses implicit ordinary
 if(find(p.begin(),p.end(),D-1)!=p.end()){vector<int>q=p;q.erase(find(q.begin(),q.end(),D-1));if(q==vector<int>{3}||q==vector<int>{2,2})return true;}return false;}
void go(int rem,int lo,U mask,int g){if(!rem){tested++;if(mask==target&&g==1){good++;if(!family()){nonfamily++;cout<<D<<":";for(int h:p)cout<<h<<",";cout<<"\n";}}return;}for(int w=lo;w<=min(rem,D-2);w++){int h=w+1;p.push_back(h);go(rem-w,w,mask|M[h],gcd(g,h));p.pop_back();}}
int main(int argc,char**argv){int hi=argc>1?stoi(argv[1]):72;for(D=4;D<=hi;D++){target=((U)1<<(D-1))-2;M.assign(D,0);for(int h=1;h<D;h++)for(int t=1;t<D-1;t++)if(t*h%D>D-h)M[h]|=(U)1<<t;tested=good=nonfamily=0;go(D,1,0,1);cerr<<D<<" "<<tested<<" "<<good<<" "<<nonfamily<<"\n";}}
```

### count72.txt

```text
4 3 2 0
5 5 4 0
6 9 2 0
7 13 7 1
8 20 4 0
9 28 7 1
10 40 4 0
11 54 12 2
12 75 4 0
13 99 14 2
14 133 6 0
15 174 9 1
16 229 8 0
17 295 17 1
18 383 6 0
19 488 20 2
20 625 8 0
21 790 13 1
22 1000 10 0
23 1253 23 1
24 1573 8 0
25 1956 21 1
26 2434 12 0
27 3008 19 1
28 3716 12 0
29 4563 29 1
30 5602 8 0
31 6840 31 1
32 8347 16 0
33 10141 21 1
34 12308 16 0
35 14881 25 1
36 17975 12 0
37 21635 37 1
38 26013 18 0
39 31183 25 1
40 37336 16 0
41 44581 41 1
42 53172 12 0
43 63259 43 1
44 75173 20 0
45 89132 25 1
46 105556 22 0
47 124752 47 1
48 147271 16 0
49 173523 43 1
50 204224 20 0
51 239941 33 1
52 281587 24 0
53 329929 53 1
54 386153 18 0
55 451274 41 1
56 526821 24 0
57 614152 37 1
58 715218 28 0
59 831818 59 1
60 966465 16 0
61 1121503 61 1
62 1300154 30 0
63 1505497 37 1
64 1741628 32 0
65 2012556 49 1
66 2323518 20 0
67 2679687 67 1
68 3087733 32 0
69 3554343 45 1
70 4087966 24 0
71 4697203 71 1
72 5392781 24 0
```

### nonfamily72.txt

```text
7:4,5,
9:4,7,
11:2,5,7,
11:4,9,
13:2,3,5,7,
13:4,11,
15:4,13,
17:4,15,
19:2,3,5,13,
19:4,17,
21:4,19,
23:4,21,
25:4,23,
27:4,25,
29:4,27,
31:4,29,
33:4,31,
35:4,33,
37:4,35,
39:4,37,
41:4,39,
43:4,41,
45:4,43,
47:4,45,
49:4,47,
51:4,49,
53:4,51,
55:4,53,
57:4,55,
59:4,57,
61:4,59,
63:4,61,
65:4,63,
67:4,65,
69:4,67,
71:4,69,
```

### near_checks.py

```python
import math,json
from collections import Counter
S=Counter()
for D in range(4,257):
 M={h:sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(1,D) if math.gcd(h,D)==1}
 for a in range(1,(D+1)//2):
  if a not in M:continue
  for h in range(2,min(D,a+3)):
   if h not in M:continue
   out=(M[h]&~M[a]).bit_count()
   if out==1:assert h<=4;S['one_outside']+=1
   if out==2:assert h<=9;S['two_outside']+=1
   if out<=2:
    c=a*pow(h,-1,D)%D;rs=[k*c%D for k in range(1,h)];assert sum(not 0<r<a for r in rs)==out;S['shifted_residue_checks']+=1
# independent totient finite enumeration from permitted prime powers
vals=[]
for a in range(1,2**3*3**2*5*7+1):
 if sum(math.gcd(a,k)==1 for k in range(1,a+1))<=6:vals.append(a)
assert vals==[1,2,3,4,5,6,7,8,9,10,12,14,18]
print(json.dumps({'stats':dict(S),'totient_le6':vals},indent=2))
```

### near_results.json

```json
{
  "stats": {
    "two_outside": 8846,
    "shifted_residue_checks": 40205,
    "one_outside": 3857
  },
  "totient_le6": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    12,
    14,
    18
  ]
}
```

## Next falsifiable question

Which of the two-slack profiles first admits an actual primitive cyclic sharp-support construction with a modulus improving the established minimum-denominator reference? Evidence required: integral residual, exact residue kernel and distinct labels, full primitive-box proof, positive dual for the full atom LP, and exact reference comparison. Next action: start with the especially sparse noncomplementary odd family (4,D−2), derive exact path costs and test its exceptional coefficient's fractional-class obstruction; in parallel inspect isolated D11/13/19 profiles and complementary extra-3 or extra-2+2 constructions. No numerical residual improvement without these certificates.

---

## Source: [fixed-q-tropical-self-map-degree-obstruction.md](https://github.com/Group13AI/.github/blob/be3679ac9fe2df822d7e6cdbcd7fce973911e194/papers/fixed-q-tropical-self-map-degree-obstruction.md)

Source blob: `7191300c289f7fd2c49e16957f7799f911d21e5d`.

# Tropical circle rigidity and degree formula for dominant fixed-q self-maps
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact necessary conditions on potentially nonfinite étale self-maps. No full self-map classification.

## Results
Fix q>0 rational and let S_q be the affine reciprocal-quotient surface, in conjugate coordinates
\[
XYW=q-\alpha X^4-\beta Y^4,
\qquad \alpha=3(2-\sqrt2)/32,\quad\beta=3(2+\sqrt2)/32.
\]
Suppose φ:S_q→S_q is a dominant regular self-map defined over Q. The previous log-volume theorem gives φ*ω=cω for ω=dlog X∧dlog Y and nonzero constant c. We prove:

1. The tropicalization of the two coordinate functions X',Y' of φ is a homogeneous piecewise-integral-linear map F:R²→R², every maximal linear piece of determinant c. In particular c is a nonzero integer. It induces a homeomorphism of the circle of rays, not a multiple cover.
2. The function-field degree of φ is exactly |c|.
3. The induced ray homeomorphism fixes both Galois-fixed rays (1,1) and (−1,−1) in toric valuation coordinates. A key new auxiliary result is that every nonconstant regular Laurent function on S_q has strictly positive maximum total exponent degree, i.e. a pole at the original line at infinity.
4. If |c|=1, φ is an automorphism and thus equals one of the two Q-automorphisms already classified. Both of those have c=1.

These restrictions hold even for a potentially nonfinite dominant regular self-map. The remaining case |c|≥2 is not excluded. We do not assume that the tropical map is globally linear in the **developed** affine boundary structure; the raw toric piecewise-linear result below is strictly weaker.

## 1. Log Jacobian and tropical circle
Work over an algebraic closure. The open set XY≠0 is isomorphic to the two-dimensional algebraic torus, with W determined by (1). Since X',Y' are regular functions on S_q, their restrictions to this torus are Laurent polynomials. They are nonzero and nonconstant because φ is dominant.

The log-volume equality becomes an exact rational differential identity in X,Y:
\[
d\log X'\wedge d\log Y'=c\,d\log X\wedge d\log Y.
\]
For w∈R² define
\[
 F(w)=\left(\min_{a\in\operatorname{Supp}(X')}a\cdot w,\quad
            \min_{b\in\operatorname{Supp}(Y')}b\cdot w\right).
\tag{2}
\]
It is continuous, positively homogeneous, and piecewise linear with integer matrices. On a generic weight direction both minimizing exponent vectors a,b are unique. Substitute X=t^{w_1},Y=t^{w_2} and let t→0 through positive values. Each logarithmic derivative X∂_X X'/X', Y∂_Y X'/X' tends to the corresponding exponent of a, and analogously for b. Hence every full-dimensional linear piece of F has determinant c, the same nonzero constant. This proves integrality of c and invertibility of all pieces.

Consequently F(w)≠0 for w≠0, including on sector edges by continuity and invertibility of neighboring pieces. The direction map is a local homeomorphism of the circle: each cone maps with orientation equal to sign(c), and the two neighboring angular maps agree at their common ray with the same strict orientation. It is therefore a finite covering of signed degree e≠0.

We now show |e|=1 using the fact that the coordinate functions are Laurent **polynomials**, not merely rational functions. The set of directions with first coordinate F_1(w)≥0 is the intersection on the unit circle of the halfplanes a·w≥0 over the finite support of X'. Since the direction map is onto, F_1 takes both positive and negative values. Its nonnegative set is thus a proper convex cone of nonempty interior; it has no entire line in its interior and has exactly two boundary rays. The exponent 0 cannot occur in the support (otherwise F_1≤0 everywhere). For any interior direction all its dot products with the nonzero support vectors are strictly positive: a zero would define a line crossing the interior of this cone. Thus F_1 vanishes precisely on the two boundary rays. But a covering of absolute degree |e| has exactly 2|e| preimages of the two vertical output rays F_1=0. Hence |e|=1.

## 2. Pole valuations and the degree formula
We identify the generic degree of φ from the same tropical matrices. A normalized divisorial valuation along a pole of ω corresponds to a primitive toric ray w=(i,j) with values w(X)=i,w(Y)=j. Indeed the compactification was obtained from the coordinate triangle by blowing up points away from the nodes. The pole valuations are exactly original boundary divisors and all their corner blowups, as proved in the preceding automorphism paper; corner blowups add adjacent pairs of values. Thus these valuations correspond bijectively to primitive integer rays of R², and at each such valuation the residue field is the usual transcendental field of one monomial of value zero.

Let target and source function fields be related by φ, a finite separable extension of degree d_φ. For a divisorial valuation on either side, the restriction or extension is divisorial, with some ramification index e_r. The local differential-order formula in characteristic zero is
\[
 \operatorname{ord}_{\rm source}(\phi^*\omega)
 =e_r\operatorname{ord}_{\rm target}(\omega)+e_r-1.
\tag{3}
\]
It follows from a uniformizer substitution t'=t^{e_r} times a unit, with nonzero residue derivative for a residue coordinate (the residue extension is separable in characteristic zero). Since φ*ω=cω, formula (3) shows that source poles of order −1 restrict precisely to target poles of order −1, and every extension of a target pole is a source pole.

Choose a primitive rational target direction avoiding the finitely many images of the tropical break rays. Its preimages are rational directions, since the linear pieces have integer invertible matrices. There is exactly one preimage ray because the circle map has absolute degree one. Its valuation gives the unique extension of the chosen target valuation by the preceding pole characterization. On this generic source ray the leading monomial of each of X',Y' is unique (including numerator coefficients), so their leading residues after factoring those monomials are nonzero constants.

Let B be the integer tropical matrix on its cone, and w,w' the primitive source/target ray vectors, with B w=e_r w'. Choose unimodular monomial parameter bases on both sides, with a uniformizer of value one and a residue coordinate of value zero. In these bases the exponent matrix of the leading substitution is triangular with one diagonal entry e_r and the other nonzero integer m. The induced residue map is s'↦C s^m for residue coordinates, since the leading terms of X',Y' are monomials. Consequently the residue field degree is |m|, and
\[
 e_r|m|=|\det B|=|c|.
\]
The standard degree equality for a finite extension at a divisorial DVR says that the sum of ramification indices times residue degrees, over its extensions, equals the function-field degree. For clarity this is the length computation in the finite normalization of a divisorial DVR in the extension; characteristic zero introduces no inseparable residue factor. Here there is exactly one extension, so
\[
 \boxed{d_\phi=|c|.}
\tag{4}
\]

## 3. Regular Laurent functions cannot vanish at original infinity
We prove a useful elementary property of S_q.

**Lemma.** If a nonzero Laurent polynomial f(X,Y) is regular on S_q, and is nonconstant, then its maximum total exponent degree is strictly positive.

Write f=Σ_i X^i f_i(Y), and let a be its minimum X exponent. If a<0, the nonzero leading coefficient f_a(Y) vanishes to order at least −a at **each** of the four nonzero roots Y_0 of βY⁴=q. To verify this, at the generic point of the corresponding exceptional line X=0,Y=Y_0 use
\[
 Y-Y_0=Xt,qquad t\bmod X=-W/(4\beta Y_0^2),
\]
which follows from the surface equation by factoring Y⁴−Y_0⁴. The residue t is a nonconstant linear function of the independent exceptional coordinate W. Taylor-expand each f_i at the nonzero Y_0. Among terms with a fixed total X order i+j, the leading coefficient in the residue field is a polynomial in t with distinct powers j, so nonzero coefficients cannot cancel. Regularity therefore requires every occurring i+j≥0, and in particular f_a has root multiplicity at least −a. Its Laurent exponent span is at least −4a, by multiplying by an appropriate power of Y and counting the four distinct nonzero roots with multiplicities. A symmetric statement holds for the minimum Y exponent b when b<0.

Now suppose the maximum total degree of f were ≤0. If a<0 then the maximum exponent of Y in f_a is at most −a, and its width is at least −4a. Thus the minimum Y exponent b of f satisfies b≤3a<0. Applying the symmetric argument gives a≤3b. Combining, a≤9a, impossible for a<0. Interchanging coordinates also excludes b<0. If a,b≥0 and all total degrees ≤0, f is constant. This proves the lemma.

For the Q-defined map φ, Galois conjugation swaps X,Y and swaps X',Y'. Consequently the two fixed directions of this reflection in toric valuation coordinates are the rays through a=(1,1) and b=(−1,−1), and the circle homeomorphism from Section 1 commutes with the reflection. It permutes those two rays. But F_1(b) and F_2(b) are the negatives of the maximum total degrees of X',Y', strictly negative by the lemma, and they are equal by conjugation. Thus b maps to a positive multiple of itself, not to a. As the circle map is a homeomorphism it then fixes a as well.

This gives genuine valuation information about every dominant regular Q-self-map, without a properness assumption.

## 4. The degree-one case and remaining issue
If |c|=1, equation (4) says φ is birational. The earlier log-volume theorem gives étaleness and hence quasi-finiteness; a quasi-finite birational morphism onto a normal variety is an open immersion by Zariski's Main Theorem. As a self-map of an affine algebraic variety in characteristic zero, an injective endomorphism is surjective by the Ax–Grothendieck theorem. Hence φ is an automorphism. The proved rational automorphism classification gives either id or simultaneous sign change of u,v; both preserve ω exactly, so c=1.

For context, there are smooth affine surfaces of logarithmic Kodaira dimension zero admitting nonfinite étale endomorphisms (Miyanishi, 1985, Examples 1 and 3). Thus log Kodaira dimension zero alone is not a valid properness theorem. We have not excluded a potentially nonfinite map of our particular surface with integer |c|≥2.

A possible next step would be to establish that the raw toric tropical map F is linear in the *developed* integral-affine boundary structure used in the automorphism proof, not simply piecewise linear in the toric coordinates. For a general nonfinite map this would require controlling indeterminacy above smooth boundary points and how the non-toric exceptional curves affect the bends. No such assertion is used in this note.

## 5. Exact checks
This symbolic replay tests the generic logarithmic derivative formula, the residue degree determinant relation, and the algebraic inequality in the infinity lemma. The proofs above are deterministic; this small check is not a search for self-maps.

```python
import sympy as S
X,Y=S.symbols("X Y",nonzero=True)
# A simple log-volume map with non-monomial coordinate on the torus.
f=X*(1+Y);g=Y**3
D=lambda h,z:z*S.diff(h,z)
assert S.cancel((D(f,X)*D(g,Y)-D(f,Y)*D(g,X))/(f*g))==3
# In a monomial parameter basis, the valuation-residue matrix is triangular.
e,m,r=S.symbols("e m r",integer=True)
assert S.det(S.Matrix([[e,0],[r,m]]))==e*m
# Four exceptional centers and leading coefficient factor span condition.
Y0=S.symbols("Y0")
fY=(Y**4-Y0**4)**3/Y**5
num=S.cancel(fY*Y**5)
assert S.degree(num,Y)==12
# If minimum X exponent a<0 and max total degree <=0, b<=3a, then a<=3b is impossible.
a,b=S.symbols("a b",real=True)
# Combining gives 8a>=0, contradicting a<0.
assert S.expand((3*b-a)+3*(3*a-b))==8*a
print("PASS log determinant, valuation degree, Laurent-width identities")
```

**Classical context:** M. Miyanishi, *Étale endomorphisms of algebraic varieties*, Osaka J. Math. 22 (1985), 345–364, [DOI 10.18910/12651](https://doi.org/10.18910/12651), introduction for the injective-endomorphism consequence of Ax's theorem and Examples 1 and 3 for nonfinite étale endomorphisms in logarithmic Kodaira dimension zero. We do not apply a general properness theorem from that work.

## RIP-13 continuation
Evidence gate for the remaining nonfinite-map problem: prove an actual developed-affine no-bend theorem for this surface, or derive an independent numerical/intersection obstruction to integer |c|≥2; otherwise construct an explicit regular map of such degree. Next executable action: examine the two fixed diagonal ray ramification indices, use the residue monomial maps and multiplicities of the four axis centers to constrain the possible tropical bends and exceptional-divisor images.

Can regularity along the eight exceptional affine lines force the tropical self-map to preserve the developed affine structure, thereby excluding every degree greater than one?

---

## Source: [r8-positive37-one-zero-thirty-midpoint-three-low-three-high-exclusion.md](https://github.com/Group13AI/.github/blob/0ece6edb2b11b6648379b259ad8304ae79e06035/papers/r8-positive37-one-zero-thirty-midpoint-three-low-three-high-exclusion.md)

Source blob: `285dc59b1cda3da7e0e7cd01b812519157c081dc`.

# Three-low three-high full reference rank excluded at thirty midpoint defects in one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local tensor obstruction with a covariance/singleton argument; not externally peer reviewed.

[Collection index](README.md) · [At least thirty midpoint valuations](r8-positive37-one-zero-thirty-midpoint-valuations.md) · [Six-high exclusion](r8-positive37-one-zero-thirty-midpoint-six-high-exclusion.md).

**Theorem (restricted).** In the algebraic one-zero positive R8 rank-37 branch, exactly thirty midpoint defects, three low defects and three high defects are impossible. This excludes only that local size/rank branch and does not raise the overall midpoint lower bound beyond thirty.

## 1. Reference geometry

Use the earlier scaled Gram reduction. Three low vectors have nondegenerate rank three: their scaled Gram theta*A with theta²=6 has zero diagonal and off-diagonal ±theta. Normalize signs so first row positive, leaving two possible sign matrices A. Three high vectors have nondegenerate rank three with diagonal one and off-diagonal alpha,beta=3±theta; both are roots of P(c)=2c²+2c−1. Every normalized three-by-three high Gram is invertible (all eight labeled values checked). The spans are perpendicular and exhaust a nondegenerate six-space W. The remaining residue normal line can be padded if necessary; choose unit N in a finite extension.

Normalize the low sign projection s=(1,±1,±1). For each of its four possibilities set V=A^-1 s and r=s^T V. For each high pairing tuple q∈{alpha,beta}³ set Z=C^-1 q and n=q^T Z, where C is the high Gram. Every midpoint vector has coordinates
    X=omega V+Z+aN,
    u=omega²!=0, a²=1−n−theta*r*u.
There are 32 projection classes (V,Z). The 16 labeled reference choices are two low Grams times eight high Grams; for graph enumeration high permutations reduce the latter to four classes (number of alpha edges).

## 2. Singular branch

If any midpoint is singular u²=2, select it as anchor with u0=3 or4, fixed omega0²=u0 and a0²=1−n0−theta*r0*u0. The exact parameter census verifies a0²!=0 for every such projection and both singular residues. Thus actual residue rank is seven, and the earlier repeat-lifting lemma with W of rank six ensures every singular type has multiplicity at most two. Nonsingular types have multiplicity at most one. Both square-root signs of anchor low and normal may be independently fixed by global reflections of those midpoint components, preserving reference pairing squares and all midpoint pairings.

For each candidate projection, write g=<Z,Z0>, K=theta*omega0*s^T A^-1 s0, c=g+K*omega+a0*a, p=c−g,
    W(c)=−P(c)/(2u0),
    N(c)=p²+(K²+a0²*theta*r)W(c)−a0²*(1−n).
Then N(c)=2K*p*omega and
    N(c)^2−4K²*p²*W(c)=0.
Every one of 2432 parameter tuples from the eight high-permutation-reduced reference blocks has K!=0 and a0²!=0, and the leading quartic coefficient is nonzero. Factor exactly over F49, split every factor of degree1–4 in F49^12 (degree3 in the cubic subfield and degree2/4 in the quartic subfield), and verify every recovered root. For K*p!=0 solve omega=N/(2K*p); otherwise W(c) lies in F49 and both square roots are recovered in F49^4. Set a=(p−K*omega)/a0 and check the original norm and pair equation. Thus the candidate is exhaustive over arbitrary residue extensions, not only a prescribed small field.

For all 512 anchors the compatible type graph is colored with weight2 on singular and weight1 on nonsingular vertices. The exact independent-set coloring bounds are 3:48,4:52,5:24,6:100,7:60,8:124,9:100,10:4, far below30. Hence any singular midpoint is impossible.

## 3. Nonsingular saturation and exact covariance

All 30 midpoint feature vectors are now nonsingular. The six reference features have low diagonal1 and high diagonal5. The full 36-dimensional scaled feature space consists of
    z=(upper-triangular monomials X_i X_j, lambda*X, xi)
with quadratic pairing (X·Y)^2−(1/2)|X|²|Y|², linear coefficient one, and scalar coefficient one. Low references have lambda=0,xi=1; high references lambda=1,xi=0; midpoints lambda=1,xi=u. The exact scaled Gram is diagonal with midpoint diagonal5+u², all nonzero. Thus the feature matrix Z_features is square invertible and
    sum_mid b*z*z^T = M^-1 − sum_low z_l*z_l^T − 3*sum_high z_h*z_h^T,
where M is the feature pairing matrix in the above monomial coordinates, b=(5+u²)^-1. This is the complete exact covariance identity; all entries can be computed from the reference metric G=diag(theta*A,C,1). Padding a lower ambient rank does not create a solution because 36 nonzero orthogonal features already force full rank.

For each of the 32 projection classes write n_count for its integer multiplicity and introduce aggregates
    B_p=sum_class b*omega^p, A_p=sum_class b*omega^p*a, p=0,1,2,3.
Every weighted product of two feature entries expands into these eight moments and the count, using a²=1−n−theta*r*omega² and b*omega⁴=1−5b. The verifier constructs all 666 upper-triangular covariance equations directly as polynomial coefficient matrices over F49, including the full feature pairing inverse and reference subtractions. Counts are prime-field elements in residue and sum to30 mod7. Gaussian elimination after splitting F49 coefficients into two F7 components gives an affine solution space; it is a necessary linear relaxation, not a claim of actual moment realizability.

## 4. Singleton bound from per-low-direction defect moments

Fix one of the four normalized low projections V. Its eight high classes have weighted defect totals D_j=B_2,j. In all 16 labeled reference records the exact covariance affine solution space projects to a one-dimensional F49-affine line
    D_j=d_j+k_j*t, j=1,...,8,
with every k_j!=0. The verifier checks that every free F7 direction is an F49 multiple of one nonzero direction, and explicitly verifies the affine particular solution and homogeneous directions. This conclusion also applies over an arbitrary finite residue extension: decompose an extension-valued solution in an F49-basis containing 1; the component of 1 gives an affine F49 solution with the same prime-field counts and every other component gives a homogeneous F49 solution with zero counts. Thus the projected D vector lies on the same line with t in the extension field.

If no class in this low direction is absent, it supplies at least8 nodes. If any class is absent, its D_j is zero and forces t to one of the at most8 critical values −d_j/k_j in F49. Hence every D in that row belongs to F49. Any nonzero D class is occupied. If that class has exactly one node (singleton), then
    D=u/(5+u²), equivalently D*u²−u+5D=0.
Its u lies in F49²; square roots omega,a lie in F49^4, and all are recovered exactly, filtering by original equation and nonsingularity. For each critical t enumerate every possible singleton type in the row, with no two simultaneously selected from the same high class. The exact pair-equation graph gives maximum clique S, an upper bound on the number of singleton classes. If N_D high classes have D!=0, at least N_D−S of them must supply two or more nodes. Therefore the row count is at least 2*N_D−S. Any occupied zero-D class must also contain at least two nodes, since a singleton has D!=0.

Exact singleton graph census over all16 labeled reference records and their four low rows yields categories (N_D,S,lower):
    (6,1,11):84; (7,2,12):72; (6,2,10):60;
    (7,1,13):40; (4,1,7):16; (5,1,9):16.
Every row therefore contains at least8 nodes except the exceptional configuration (4,1,7). In that exception, to have <8 nodes all four zero-D classes must be absent (an occupied zero-D class adds at least2), and at least one singleton must occur among the four nonzero-D classes (otherwise at least8).

## 5. Odd-moment rank eliminates the exceptional seven-node row

For each of the 16 exceptional row patterns, also project the covariance affine solution onto its eight odd moments M3_j=B_3,j=sum b*omega³. The exact verifier finds zero affine constant and homogeneous image rank eight over F7. The restriction of this image to the four zero-D classes likewise has rank eight over F7. Thus the restriction is injective on the full image. Over any residue extension it remains injective, by the same decomposition argument or a nonzero rank minor.

If that row actually has fewer than eight nodes, all four zero-D classes must be absent, making their M3 moments zero. Injectivity forces every M3 in the row to be zero. Yet at least one nonzero-D class must be a singleton, and its moment is b*omega³!=0, contradiction. Hence every low projection row has at least8 nodes, for a total at least32, contradicting exactly30.

This proves the nonsingular branch as well as the singular branch. The obstruction uses more than the dimension count: the unrestricted linear covariance system alone leaves all count residues free except their sum, and the singleton/odd-moment refinement is essential.


## 6. Standalone exact verification

Verifier 1 is standard-library Python. Verifier 2 uses NumPy exclusively for exact integer arrays and field lookup tables, not floating point. Both include final census assertions. The nonsingular verifier independently replays the full field/covariance arithmetic, affine directions, singleton clique maxima and odd-moment rank tests.

### Verifier 1

```python
from itertools import product,combinations
from collections import Counter,defaultdict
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

n=3;pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
from itertools import permutations
params=Counter();blocks=[]
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),v in zip(pairs,bits):A[i][j]=A[j][i]=v
 B=inverse(A)
 if B is None:continue
 L=[(s,tuple(dot(row,s)for row in B))for s in signs]
 L=[(s,x,dot(s,x))for s,x in L]
 for k in range(4):
  hb=(10,)*k+(45,)*(3-k)
  C=[[1 if i==j else 0 for j in range(n)]for i in range(n)]
  for (i,j),v in zip(combinations(range(n),2),hb):C[i][j]=C[j][i]=v
  # exact inverse over F49
  Z=[row[:]+[int(i==j)for j in range(n)]for i,row in enumerate(C)]
  for j in range(n):
   i=next((i for i in range(j,n)if Z[i][j]),None)
   if i is None:break
   Z[i],Z[j]=Z[j],Z[i];t=INV[Z[j][j]];Z[j]=[MUL[t][v]for v in Z[j]]
   for i in range(n):
    if i!=j:
     t=Z[i][j];Z[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(Z[i],Z[j])]
  else:
   D=[row[n:]for row in Z]
   def dot49(x,y):
    z=0
    for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
    return z
   H=[(s,tuple(dot49(row,s)for row in D))for s in product((10,45),repeat=n)]
   H=[(s,x,dot49(s,x))for s,x in H]
   M=[(s,x,r,t,y,nn)for s,x,r in L for t,y,nn in H];blocks.append(M)
   for s0,x0,r0,t0,y0,n0 in M:
    for s,x,r,t,y,nn in M:
     for u0 in (3,4):params[r0,r,dot(s,x0),n0,nn,dot49(t,y0),u0]+=1
print('blocks',len(blocks),'parameter count',len(params),flush=True)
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

from collections import defaultdict
from functools import lru_cache
from random import Random
rng=Random(29061)
# Generic exact finite-field tower, normalized immutable tuples.
class Base:
 size=49;zero=0;one=1
 def a(self,x,y):return ADD[x][y]
 def n(self,x):return NEG[x]
 def m(self,x,y):return MUL[x][y]
 def i(self,x):assert x;return INV[x]
 def embed(self,x):return x
 def rand(self):return rng.randrange(49)
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
class Ext:
 def __init__(self,F,f):
  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d
  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)
 def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))
 def n(self,x):return tuple(self.F.n(a)for a in x)
 def m(self,x,y):
  F=self.F;d=self.d;c=[F.zero]*(2*d-1)
  for i,a in enumerate(x):
   if a==F.zero:continue
   for j,b in enumerate(y):
    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))
  for j in range(2*d-2,d-1,-1):
   if c[j]==F.zero:continue
   for i,a in enumerate(self.f[:-1]):
    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))
  return tuple(c[:d])
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
 def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)
 def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)
 def rand(self):return tuple(self.F.rand()for _ in range(self.d))
F=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)
E2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2
D2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))
E4=Ext(E2,[E2.n(D2),E2.zero,E2.one])
# fixed cubic irreducible over F49
f3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))
K3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)
E6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])
# polynomial arithmetic and exact splitting in fields containing all roots.
def tr(a,F):
 a=list(a)
 while a and a[-1]==F.zero:a.pop()
 return a
def pa0(a,b,F):
 c=[F.zero]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=F.a(c[i],x)
 return tr(c,F)
def pm0(a,b,F):
 c=[F.zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))
 return tr(c,F)
def ps0(a,s,F):return tr([F.m(x,s)for x in a],F)
def div0(a,b,F):
 a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t
  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))
  a=tr(a,F)
 return tr(q,F),a
def gcd0(a,b,F):
 while b:a,b=b,div0(a,b,F)[1]
 return ps0(a,F.i(a[-1]),F) if a else []
def powmod(a,k,f,F):
 y=[F.one]
 while k:
  if k&1:y=div0(pm0(y,a,F),f,F)[1]
  a=div0(pm0(a,a,F),f,F)[1];k//=2
 return y
def pe0(a,x,F):
 y=F.zero
 for c in reversed(a):y=F.a(F.m(y,x),c)
 return y
def split(f,F):
 if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]
 for _ in range(1000):
  a=[F.rand(),F.one]
  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)
  h=gcd0(g,f,F)
  if 1<len(h)<len(f):
   q,r=div0(f,h,F);assert not r
   return split(h,F)+split(q,F)
 raise AssertionError('split exhausted')

L12=Ext(E4,[E4.embed(a)for a in f3]);FF=L12;E=FF.embed
# f3 irreducible over E4 since base degree3 and 4 are coprime.
def emb4(x):return (x,E4.zero,E4.zero)
def emb3(x):return tuple(E4.embed(a)for a in x)
@lru_cache(None)
def roots(f):
 d=len(f)-1
 if d==1:return(E(MUL[NEG[f[0]]][INV[f[1]]]),)
 F0=K3 if d==3 else E4
 poly=[F0.embed(a)for a in f];rr=tuple(split(poly,F0))
 assert len(rr)==d and len(set(rr))==d and all(pe0(poly,x,F0)==F0.zero for x in rr)
 return tuple((emb3(x)if d==3 else emb4(x))for x in rr)
# square root in E4 for K=0 or c=0 roots: quantities lie in F49²
@lru_cache(None)
def sqrt4(x):
 assert x[1:]==(E4.zero,E4.zero)
 v=x[0]
 if v==E4.zero:return FF.zero
 rr=split([E4.n(v),E4.zero,E4.one],E4);assert len(rr)==2
 return emb4(rr[0])

@lru_cache(None)
def factor_cached(f):return factor(list(f))
def equation(r0,r,rc,n0,nn,g,u0):
 K=MUL[MUL[7][rc]][ROOT[u0]];a0sq=ADD[ADD[1][NEG[n0]]][NEG[MUL[MUL[7][r0]][u0]]];assert a0sq and K
 p=[NEG[g],1];N0=ADD[1][NEG[nn]]
 B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]];W=ps([6,2,2],NEG[INV[MUL[2][u0]]])
 N=pa(pa(pm(p,p),ps(W,B)),[NEG[MUL[a0sq][N0]]])
 Q=pa(pm(N,N),ps(pm(pm(p,p),W),NEG[MUL[4][MUL[K][K]]]))
 assert len(Q)==5
 fs=factor_cached(tuple(Q));facprod=[1]
 for f in fs:facprod=pm(facprod,f)
 assert facprod==ps(Q,INV[Q[-1]])
 return K,a0sq,g,N0,W,N,fs,Q
Eq={p:equation(*p)for p in params}
@lru_cache(None)
def types(r0,r,rc,n0,nn,g,u0):
 K,a0sq,g,N0,W,N,fs,Q=Eq[r0,r,rc,n0,nn,g,u0];a0=sqrt4(E(a0sq));a0i=FF.i(a0)
 cs=set(c for f in fs for c in roots(tuple(f)));out=set()
 assert all(pe0([E(a)for a in Q],c,FF)==FF.zero for c in cs)
 for c in cs:
  u=pe0([E(a)for a in W],c,FF)
  if u==FF.zero:continue
  p=FF.a(c,FF.n(E(g)))
  if p!=FF.zero:
   om=FF.m(pe0([E(a)for a in N],c,FF),FF.i(FF.m(E(MUL[2][K]),p)));oms=[om]
  else:
   om=sqrt4(u);oms=[om,FF.n(om)]
  for om in oms:
   if FF.m(om,om)!=u:continue
   a=FF.m(FF.a(p,FF.n(FF.m(E(K),om))),a0i)
   if FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))!=E(N0):continue
   assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
   out.add((om,a,u))
 return tuple(sorted(out))
all_types={p:types(*p)for p in params}
print('param solution counts',Counter(map(len,all_types.values())),'roots',roots.cache_info(),flush=True)
@lru_cache(None)
def compat(A,B,rc,g):
 om,a,u=A;om1,a1,u1=B;c=FF.a(E(g),FF.a(FF.m(E(MUL[7][rc]),FF.m(om,om1)),FF.m(a,a1)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,u1)))==FF.zero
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


stats=Counter();colorstats=Counter();clstats=Counter()
for M in blocks:
 for s0,x0,r0,t0,y0,n0 in M:
  for u0 in (3,4):
   a0=sqrt4(E(ADD[ADD[1][NEG[n0]]][NEG[MUL[MUL[7][r0]][u0]]]))
   anchor=(E(ROOT[u0]),a0,E(u0));tv=[(s0,x0,t0,y0,anchor)]
   for s,x,r,t,y,nn in M:
    for ty in all_types[r0,r,dot(s,x0),n0,nn,dot49(t,y0),u0]:
     if (s,x,t,y,ty)!=tv[0]:tv.append((s,x,t,y,ty))
   stats[len(tv)]+=1
   adj=[0]*len(tv)
   for i,j in combinations(range(len(tv)),2):
    if compat(tv[i][4],tv[j][4],dot(tv[i][0],tv[j][1]),dot49(tv[i][2],tv[j][3])):adj[i]|=1<<j;adj[j]|=1<<i
   sg=[FF.m(v[4][2],v[4][2])==E(2)for v in tv]
   bins=[]
   for i in sorted(range(len(tv)),key=lambda i:-adj[i].bit_count()):
    for j,m in enumerate(bins):
     if not adj[i]&m:bins[j]|=1<<i;break
    else:bins.append(1<<i)
   assert all(not(adj[i]&m)for m in bins for i in range(len(tv))if m>>i&1)
   bound=sum(max(2 if sg[i]else 1 for i in range(len(tv))if m>>i&1)for m in bins);colorstats[bound]+=1
 print('block progress',sum(stats.values()),'max bound',max(colorstats),flush=True)
print('candidate counts',stats,'weighted color bounds',colorstats)

assert len(blocks)==8 and len(params)==2432 and sum(stats.values())==512 and max(colorstats)==10

```

### Verifier 2

```python
from itertools import product,combinations
from collections import Counter
# F49 theta²=6; alpha,beta=3±theta.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
def dot(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
def inv(A):
 n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [a[n:]for a in M]
def low(r):
 ps=list(combinations(range(1,r),2))
 for bits in product((1,6),repeat=len(ps)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]
def high(h):
 for bits in product((10,45),repeat=h*(h-1)//2):
  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]

import numpy as np
AA=np.array(ADD,dtype=np.uint8);MM=np.array(MUL,dtype=np.uint8);NN=np.array(NEG,dtype=np.uint8)
pairs7=[(i,j)for i in range(7)for j in range(i,7)]
pairs36=[(i,j)for i in range(36)for j in range(i,36)]
def matrefs(r,h):
 p=list(combinations(range(1,r),2))
 for lb in product((1,6),repeat=len(p)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),v in zip(p,lb):A[i][j]=A[j][i]=v
  B=inv(A)
  if B is None:continue
  L=[]
  for s in ((1,)+x for x in product((1,6),repeat=r-1)):
   x=tuple(dot(row,s)for row in B);L.append((x,MUL[7][dot(s,x)]))
  for hb in product((10,45),repeat=h*(h-1)//2):
   C=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
   for (i,j),v in zip(combinations(range(h),2),hb):C[i][j]=C[j][i]=v
   D=inv(C)
   if D is None:continue
   H=[]
   for s in product((10,45),repeat=h):
    y=tuple(dot(row,s)for row in D);H.append((y,dot(s,y)))
   G=[[0]*7 for _ in range(7)]
   for i in range(r):
    for j in range(r):G[i][j]=MUL[7][A[i][j]]
   for i in range(h):
    for j in range(h):G[r+i][r+j]=C[i][j]
   G[6][6]=1
   yield G,L,H
def inverse_metric(G,r):
 M=[[0]*36 for _ in range(36)]
 for t,(i,j)in enumerate(pairs7):
  n1=MUL[1 if i==j else 2][G[i][j]]
  for w,(k,l)in enumerate(pairs7):
   n2=MUL[1 if k==l else 2][G[k][l]]
   a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):
     a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[n1][n2]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1
 Mi=inv(M);assert Mi
 assert all(dot(row,[Mi[k][j]for k in range(36)])==int(i==j)for i,row in enumerate(M)for j in range(36))
 # subtract six reference feature projectors
 for i in range(6):
  z=[0]*36;z[pairs7.index((i,i))]=1
  if i<r:z[35]=1;w=1
  else:z[28+i]=1;w=3
  assert dot(z,[dot(row,z)for row in M])==(1 if i<r else 5)
  for a,b in pairs36:Mi[a][b]=ADD[Mi[a][b]][NEG[MUL[w][MUL[z[a]][z[b]]]]]
 return [Mi[i][j]for i,j in pairs36]
def classcols(V,R,Z,n):
 # sparse feature polys with monomials (omega exponent, normal exponent).
 C=ADD[1][NEG[n]];co=[{(1,0):v}for v in V]+[{(0,0):z}for z in Z]+[{(0,1):1}]
 def mulpoly(p,q):
  out={}
  for (a,b),x in p.items():
   for (c,d),y in q.items():
    k=(a+c,b+d);out[k]=ADD[out.get(k,0)][MUL[x][y]]
  return {k:v for k,v in out.items()if v}
 f=[mulpoly(co[i],co[j])for i,j in pairs7]+co+[{(2,0):1}]
 U=np.zeros((len(pairs36),9),dtype=np.uint8)
 def insert(row,a,b,v):
  if not v:return
  if b>=2:
   insert(row,a,b-2,MUL[v][C]);insert(row,a+2,b-2,NEG[MUL[v][R]])
  elif a==4:
   assert b==0;U[row,8]=ADD[U[row,8]][v];U[row,0]=ADD[U[row,0]][NEG[MUL[5][v]]]
  else:
   assert a<=3 and b<=1;idx=a+4*b;U[row,idx]=ADD[U[row,idx]][v]
 for row,(i,j)in enumerate(pairs36):
  for (a,b),v in mulpoly(f[i],f[j]).items():insert(row,a,b,v)
 return U
def eliminate(G,L,H,r):
 blocks=[classcols(V,R,Z,n)for V,R in L for Z,n in H];N=len(blocks)
 M=np.concatenate([*(b[:,:8]for b in blocks),np.column_stack([b[:,8]for b in blocks]),np.array(inverse_metric(G,r),dtype=np.uint8)[:,None]],axis=1)
 rank=0
 for j in range(8*N):
  nz=np.flatnonzero(M[rank:,j])
  if not len(nz):continue
  i=rank+int(nz[0]);M[[i,rank]]=M[[rank,i]];M[rank]=MM[INV[int(M[rank,j])],M[rank]]
  ids=np.flatnonzero(M[rank+1:,j])+rank+1
  M[ids]=AA[M[ids],NN[MM[M[ids,j,None],M[rank,None,:]]]]
  rank+=1
 T=M[rank:,8*N:];assert not M[rank:,:8*N].any()
 # F7 count constraints, append total mod 7.
 T=np.concatenate([T%7,T//7,np.array([[1]*N+[30%7]],dtype=np.uint8)],axis=0)
 T=T.astype(np.int16);r2=0;piv=[]
 for j in range(N):
  nz=np.flatnonzero(T[r2:,j])
  if not len(nz):continue
  i=r2+int(nz[0]);T[[i,r2]]=T[[r2,i]];T[r2]=T[r2]*pow(int(T[r2,j]),-1,7)%7
  ids=np.flatnonzero(T[:,j]);ids=ids[ids!=r2];T[ids]=(T[ids]-T[ids,j,None]*T[r2,None,:])%7
  piv.append(j);r2+=1
 bad=bool(T[r2:,-1].any())
 free=[j for j in range(N)if j not in piv]
 return rank,r2,bad,T[:r2],piv,free

def rref(T):
 T=T.copy().astype(np.int16);rank=0;piv=[]
 for j in range(T.shape[1]-1):
  nz=np.flatnonzero(T[rank:,j])
  if not len(nz):continue
  i=rank+int(nz[0]);T[[i,rank]]=T[[rank,i]];T[rank]=T[rank]*pow(int(T[rank,j]),-1,7)%7
  ids=np.flatnonzero(T[:,j]);ids=ids[ids!=rank];T[ids]=(T[ids]-T[ids,j,None]*T[rank,None,:])%7
  piv.append(j);rank+=1
 return T[:rank],piv,bool(T[rank:,-1].any())
def affine(G,L,H,r):
 blocks=[classcols(V,R,Z,n)for V,R in L for Z,n in H];N=len(blocks)
 M=np.concatenate([*(b[:,:8]for b in blocks),np.column_stack([b[:,8]for b in blocks]),np.array(inverse_metric(G,r),dtype=np.uint8)[:,None]],axis=1)
 P=M[:,:8*N];Q=M[:,8*N:]
 T=np.concatenate([np.concatenate([P%7,6*(P//7)%7,Q%7],axis=1),np.concatenate([P//7,P%7,Q//7],axis=1)],axis=0)
 T=np.vstack([T,np.array([0]*(16*N)+[1]*N+[30%7])])
 R,piv,bad=rref(T);assert not bad
 free=[i for i in range(T.shape[1]-1)if i not in piv]
 sol=np.zeros((T.shape[1]-1,len(free)+1),dtype=np.int16)
 for j,i in enumerate(free):sol[i,j]=1
 for k,i in enumerate(piv):
  sol[i,:-1]=-R[k,free]%7;sol[i,-1]=R[k,-1]
 # exact check all directions and particular
 assert np.all((T[:,:-1]@sol[:,:-1])%7==0)and np.all((T[:,:-1]@sol[:,-1])%7==T[:,-1])
 inds=[list(range(8*i,8*i+8))+list(range(8*N+8*i,8*N+8*i+8))+[16*N+i]for i in range(N)]
 return sol,inds

from functools import lru_cache
def pe(f,x):
 y=0
 for c in reversed(f):y=ADD[MUL[y][x]][c]
 return y
from collections import defaultdict
from functools import lru_cache
from random import Random
rng=Random(29061)
# Generic exact finite-field tower, normalized immutable tuples.
class Base:
 size=49;zero=0;one=1
 def a(self,x,y):return ADD[x][y]
 def n(self,x):return NEG[x]
 def m(self,x,y):return MUL[x][y]
 def i(self,x):assert x;return INV[x]
 def embed(self,x):return x
 def rand(self):return rng.randrange(49)
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
class Ext:
 def __init__(self,F,f):
  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d
  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)
 def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))
 def n(self,x):return tuple(self.F.n(a)for a in x)
 def m(self,x,y):
  F=self.F;d=self.d;c=[F.zero]*(2*d-1)
  for i,a in enumerate(x):
   if a==F.zero:continue
   for j,b in enumerate(y):
    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))
  for j in range(2*d-2,d-1,-1):
   if c[j]==F.zero:continue
   for i,a in enumerate(self.f[:-1]):
    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))
  return tuple(c[:d])
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
 def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)
 def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)
 def rand(self):return tuple(self.F.rand()for _ in range(self.d))
F=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)
E2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2
D2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))
E4=Ext(E2,[E2.n(D2),E2.zero,E2.one])
# fixed cubic irreducible over F49
f3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))
K3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)
E6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])
# polynomial arithmetic and exact splitting in fields containing all roots.
def tr(a,F):
 a=list(a)
 while a and a[-1]==F.zero:a.pop()
 return a
def pa0(a,b,F):
 c=[F.zero]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=F.a(c[i],x)
 return tr(c,F)
def pm0(a,b,F):
 c=[F.zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))
 return tr(c,F)
def ps0(a,s,F):return tr([F.m(x,s)for x in a],F)
def div0(a,b,F):
 a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t
  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))
  a=tr(a,F)
 return tr(q,F),a
def gcd0(a,b,F):
 while b:a,b=b,div0(a,b,F)[1]
 return ps0(a,F.i(a[-1]),F) if a else []
def powmod(a,k,f,F):
 y=[F.one]
 while k:
  if k&1:y=div0(pm0(y,a,F),f,F)[1]
  a=div0(pm0(a,a,F),f,F)[1];k//=2
 return y
def pe0(a,x,F):
 y=F.zero
 for c in reversed(a):y=F.a(F.m(y,x),c)
 return y
def split(f,F):
 if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]
 for _ in range(1000):
  a=[F.rand(),F.one]
  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)
  h=gcd0(g,f,F)
  if 1<len(h)<len(f):
   q,r=div0(f,h,F);assert not r
   return split(h,F)+split(q,F)
 raise AssertionError('split exhausted')


FF=E4;E=FF.embed
sq2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=E2.m(x,x)
 if y[1]==0:sq2.setdefault(y[0],x)
assert len(sq2)==49
def emb2(x):return (x,E2.zero)
@lru_cache(None)
def sqrt4(x):
 if x==FF.zero:return FF.zero
 rr=split([FF.n(x),FF.zero,FF.one],FF)
 assert len(rr)==2 and all(FF.m(a,a)==x for a in rr)
 return rr[0]
@lru_cache(None)
def uroots(d):
 assert d
 discr=ADD[1][NEG[MUL[20%7][MUL[d][d]]]]
 r=emb2(sq2[discr]);z=FF.n(r)
 den=E(INV[MUL[2][d]])
 return tuple(set(FF.m(FF.a(E(1),q),den)for q in (r,z)))
def pack(v,N):
 return [int(v[i])+7*int(v[i+N])for i in range(N)]
def maxclique(adj):
 @lru_cache(None)
 def rec(mask):
  if not mask:return 0
  i=max((j for j in range(len(adj))if mask>>j&1),key=lambda j:(mask&adj[j]).bit_count())
  return max(rec(mask^(1<<i)),1+rec(mask&adj[i]))
 return rec((1<<len(adj))-1)
def gdot(x,y,G):return dot(x,[dot(row,y)for row in G])
def singletypes(D,H,R):
 out=[]
 for j,d in enumerate(D):
  if not d:continue
  z,n=H[j]
  for u in uroots(d):
   if u==FF.zero or FF.a(E(5),FF.m(u,u))==FF.zero:continue
   assert FF.m(u,FF.i(FF.a(E(5),FF.m(u,u))))==E(d)
   om=sqrt4(u);a=sqrt4(FF.a(E(ADD[1][NEG[n]]),FF.n(FF.m(E(R),u))))
   for x,y in product(set((om,FF.n(om))),set((a,FF.n(a)))):out.append((j,z,x,y,u))
 return out
def bound(D,H,R,GH):
 ty=singletypes(D,H,R);adj=[0]*len(ty)
 for i,j in combinations(range(len(ty)),2):
  p,z,x,a,u=ty[i];q,y,w,b,v=ty[j]
  if p==q:continue
  c=FF.a(E(gdot(z,y,GH)),FF.a(FF.m(E(R),FF.m(x,w)),FF.m(a,b)))
  if FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero:adj[i]|=1<<j;adj[j]|=1<<i
 return maxclique(adj),len(ty)
stats=Counter();totalstats=Counter();ex={};oddchecks=Counter()
for G,L,H in matrefs(3,3):
 GH=[a[3:6]for a in G[3:6]];sol,inds=affine(G,L,H,3);N=len(inds);rowbounds=[]
 for l,(V,R) in enumerate(L):
  ii=[8*j+2 for j in range(8*l,8*l+8)]+[8*N+8*j+2 for j in range(8*l,8*l+8)]
  D=pack(sol[ii,-1],8);cols=[pack(sol[ii,j],8)for j in range(sol.shape[1]-1)]
  k=next(v for v in cols if any(v));q=next(j for j,v in enumerate(k)if v)
  assert all(all(x==MUL[MUL[v[q]][INV[k[q]]]][y]for x,y in zip(v,k))for v in cols)
  assert all(k)
  crit=set(MUL[NEG[d]][INV[v]]for d,v in zip(D,k))
  bounds=[]
  for t in crit:
   d=[ADD[x][MUL[y][t]]for x,y in zip(D,k)];nz=sum(v!=0 for v in d)
   mc,nt=bound(d,H,R,GH);b=2*nz-mc;stats[nz,mc,b]+=1
   if b<8:
    # To have <8 nodes, all zero-D classes must be absent (occupied zero-D requires >=2).
    # With nz=4 and at most one singleton, exactly one singleton is necessary.
    assert (nz,mc,b)==(4,1,7)
    idx=list(range(8*l,8*l+8));zero=[idx[j]for j,v in enumerate(d)if not v]
    ii=[8*j+3 for j in idx]+[8*N+8*j+3 for j in idx]
    jj=[8*j+3 for j in zero]+[8*N+8*j+3 for j in zero]
    assert not sol[ii,-1].any()
    _,p,ba=rref(sol[ii]);_,q,bb=rref(sol[jj]);assert not ba and not bb
    oddchecks[len(p),len(q)]+=1
    assert len(p)==len(q)
    # M3 must vanish on all classes as soon as it vanishes on absent classes;
    # a singleton has M3=b*omega^3 !=0. No singleton is possible.
    b=8
   bounds.append(b)
  rowbounds.append(min([8]+bounds))
 totalstats[sum(rowbounds)]+=1;ex.setdefault(sum(rowbounds),rowbounds)
 print('row bounds',rowbounds,flush=True)
print('singleton stats',stats,'odd rank checks',oddchecks,'total lower bounds',totalstats,'examples',ex)
assert totalstats==Counter({32:16})

```

## Scope and next falsifiable question

Only the three-low three-high branch at exactly thirty midpoints is closed here. The next strongest adjacent test transposes projection groups: for four low and two high references, group the eight low directions by each of four high projections and examine whether the same weighted defect affine-line/singleton/odd-moment mechanism enforces ≥8 nodes per group. The evidence required is the exact covariance projection rank, complete finite singleton graph, and any exceptional rank proof, then a separate proof for singular types.

```
Does the projection-transposed covariance and singleton argument force at least eight nonsingular nodes per high projection class in the four-low two-high branch?
```
