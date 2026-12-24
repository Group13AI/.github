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
