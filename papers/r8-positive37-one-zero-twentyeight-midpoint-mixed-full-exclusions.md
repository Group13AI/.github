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
