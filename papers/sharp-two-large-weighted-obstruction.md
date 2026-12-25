# The sharp two-large carry family is feasible but determinant-obstructed

**Group 13 research grid — exact scoped theorem, independently reviewed and tested.** Let k≥8, D=4k−1, d=D−k=3k−1, s=d+2. Take h=(A,B,1,…,1), A=3k−1, B=2k. Let M be a nonsingular nonnegative integral s×s relation-atom matrix, each column supported on at most two rows, x=Mf integral and primitive in Λ=M(Z^s+Zf), f_i=(D−h_i)/D; each column primitive, positive dual, augmented cyclic quotient Z^s/Λ cyclic. Then
     
|det M|≥(2D−1)^d/4 > R1=Dd(d+1)^2(2d−1)^(d−2).

This is an obstruction for this explicit numerator family only, not every D=4k−1 profile or unrestricted optimum. The separate unit-carry-cyclic-construction.md proves the family is feasible at much higher determinant.

## 1. Strict matching without assuming large roles distinct

Every column has a strict row (entry > corresponding x_i): otherwise the column would lie in the primitive x-box, and cannot equal x because M invertible and f strictly fractional. Since any ordinary role has numerator 1 and other role h≤D−1, their sum≤D, so no two roles including an ordinary can share a strict row (add the row inequalities, or use normalization below). Therefore the only possible Hall failure is that both A and B have exactly the same single strict row. We exclude it.

For each row i, x_i>0 (nonsingularity and f positive). Define u=M_{i,A}/x_i, v=M_{i,B}/x_i, w=Σ_ordinary M_{i,j}/x_i. Balance gives k u+(2k−1)v+(4k−2)w=D. The positive class j=5 has numerator representative λ=(k+1,2k−3,4k−6,…,4k−6)≡−5h modD. Differences from D−h are (1,−2,−4,…,−4). If this is the shared strict row, u,v>1 and balance yields u≤2, so u−2v−4w≤0. Every other row has u,v≤1; balance gives 2v+4w=2(D−k u)/(2k−1)>u. Thus λ lies componentwise between 0 and the original residual after applying M/D: all λ positive, and Mλ/D≤x. It is integral in Λ and neither 0 nor x (j=5 distinct class). This contradicts primitivity. Strict witness matching therefore exists; relabel rows by matched roles. Write diagonal a_i and offdiagonal weights W>0, one per column at most.

## 2. Functional graph, rank and paid cycles

Orient an offdiagonal edge j→i when column j enters row i. Each component is a tree directed toward a terminal, or contains a unique directed cycle. Strict row inequality is

h_i a_i ≥ D + Σ_{j→i}(D−h_j) W_j.

For any prime p|D, all h_i units (A inverse −4, B inverse2, ordinary1). In each weak component the restricted h vector is a nonzero mod-p right null vector, since M h divisible by D. Every leaf row (no incoming offdiag) has h_i a_i≡0 hence a_i≡0 modp, giving a zero mod-p row. Thus deficiency in each component is at least max(1, number of leaves). Since x augments M by one column and the augmented quotient is cyclic, overall mod-p deficiency of M≤2. So the sum over components of max(1,leaves)≤2, bounding path count plus pure cycles after paid cuts.

In a directed cycle, product of row slopes (D−h_child)/h_i equals ∏(D−h_i)/h_i. For every cycle except the two-cycle composed of exactly A,B, that product≥1: ordinary factor D−1, A factor k/(3k−1)>1/3, B factor (2k−1)/(2k)≥15/16, so a cycle with both highs and at least one ordinary pays; cycles with one high also pay. For such cycles, determinant cycle factor is ∏a_i±∏W (minus when length even). Replacing each a_i by its affine lower bound is legitimate because ∏a_i increases in a_i regardless of sign. In the minus case, expansion has nonnegative coefficients since total cycle slope≥1; plus case trivially. Reduce all cycle weights to 1, and retain at most one external input where needed. In an attached cycle, select a row r with retained external child and drop its cycle edge: if A_i denotes affine intercept including the retained external input, slopes s_i, then
     
∏(A_i+s_i)−1≥ A_r∏_{i≠r}(A_i+s_i)
     
because s_r∏_{i≠r}(A_i+s_i)≥∏s_i≥1. Thus the cycle cut is paid algebraically, not a claim that the altered graph is feasible. At noncycle rows retain one incoming child, if present, lower the weight to 1. This produces disjoint paths and pure cycles, at most two in total from rank bound. A pure cycle after reduction has every unary affine row≥2: for any ordinary row obvious; for A receiving B exactly (D+D−B)/A=2, for B receiving A >2, and ordinary child is larger. Hence the unit even subtraction costs at most factor 1/4 (pure cycle factor≥3/4). Odd cycles only increase it. No assumption of individual slopes≥1.

## 3. Determinant product, including the exceptional high two-cycle

**Case I: no A↔B cycle.** Set T=2D−1. Ordinary rows with selected ordinary child contribute at least T; those with high child A or B contribute at least (2D−A)>(5/8)T or (2D−B)>(3/4)T respectively. Each high child selected at most once, so aggregate exceptional-child penalty≥15/32. Ordinary rows without selected child are path leaf rows, diagonal≥D>T/2. Each high row contributes at least its intercept D/h, independent of child selection. Their product D²/(AB)>(4/3)(31/16)=31/12 for k≥8. Each path leaf or pure cycle costs at most factor 1/2; at most two in total. Multiply all bounds:

|det M| ≥ T^d ·(15/32)·(31/12)·(1/4) > T^d/4.

**Case II: the A↔B cycle exists (pure or attached).** Both high columns spend their sole offdiag on the other high row. The cycle block determinant is a_A a_B−W_A W_B, a nonzero integer because the whole functional matrix nonsingular and determinant factors on directed cycles. Its absolute value≥1, even if negative. Do not apply paid cut to this block or use a slope≥1 claim there. Remove the two high rows and columns in determinant factorization: remaining ordinary roles have no incoming high column. Every ordinary cycle outside the high component pays by previous argument. Ordinary trees attached to the high cycle have only ordinary entering offdiag and may retain one incoming edge at each nonleaf. Each ordinary row with retained child contributes ≥T, leaves ≥D>T/2; pure cycle pays ≥3/4. The number of original ordinary leaves plus pure ordinary cycles≤2 by rank (if the high component has leaves they were already counted in rank, otherwise it consumes a pure component allowance). Dropping high determinant to 1 thus gives |det M|≥T^d/4. This covers attached high cycles without unjustified cut of their exceptional slope.

## 4. Exact comparison to the reference

T=8k−3, d=3k−1. Then
     
T^d/(4R1) = T²/[4(4k−1)(3k−1)(3k)^2] · [T/(6k−3)]^(3k−3).
     
At k8 direct exact integer inequality passes. For k≥9, T≥7k, T/(6k−3)>4/3; thus the ratio exceeds (49/(432k²))(64/27)^(k−1). This exceeds 1 at k9 by integer powers, and its per-increment ratio ≥(64/27)(9/10)^2>1. Therefore all k≥8 strictly exceed R1. No numerical extrapolation.

## 5. Independent exact controls

The verifier checks class-five safety at all rational vertices of both normalized polygons (shared strict pair versus outside) across k8…1024: 7,119 vertex checks and 1,017 exact scalar checks. It independently generates 243 strict-matched balanced integer functional matrices at k8…16, with weighted paths, branches, attached cycles, two components, and pure/attached high pair cycles. Rank-budget graph inventory verified directly. Bareiss determinants exactly agree with cycle-product factorization, and every determinant satisfies the stated lower bound. These synthetic matrices are controls of the arithmetic argument, not asserted primitive or positive-dual realizations; the theorem uses primitivity for Hall matching and the augmented quotient for rank. The separate high-diagonal feasibility theorem supplies actual primitive examples.

No conclusion about other two-large carry profiles, other thresholds, arbitrary column support, or live targets follows.

### sharp_weighted_obstruction_replay.py
SHA-256: `d08b7e380895d6845e5792f220f9fbf4d66b6e800c6ae906e0132234502f8440`

```python
from fractions import Fraction as F
from math import prod
from random import Random
from collections import Counter
import json
rng=Random(20261225);S=Counter()
def det(M):
 a=[r[:] for r in M];n=len(a);prev=1;sign=1
 for j in range(n-1):
  piv=next((i for i in range(j,n) if a[i][j]),None)
  if piv is None:return 0
  if piv!=j:a[piv],a[j]=a[j],a[piv];sign=-sign
  x=a[j][j]
  for i in range(j+1,n):
   for l in range(j+1,n):
    num=a[i][l]*x-a[i][j]*a[j][l];assert num%prev==0
    a[i][l]=num//prev
   a[i][j]=0
  prev=x
 return sign*a[-1][-1]
def vertices(k,shared):
 D=4*k-1;qa=k;qb=2*k-1;qo=D-1
 lx,ly=(1,1) if shared else (0,0)
 ux,uy=(F(D,qa),F(D,qb)) if shared else (1,1)
 V=set()
 for x in [lx,ux]:
  for y in [ly,uy]:
   if qa*x+qb*y<=D:V.add((F(x),F(y)))
  y=F(D-qa*x,qb)
  if ly<=y<=uy:V.add((F(x),y))
 for y in [ly,uy]:
  x=F(D-qb*y,qa)
  if lx<=x<=ux:V.add((x,F(y)))
 return [(x,y,F(D-qa*x-qb*y,qo)) for x,y in V]
for k in range(8,1025):
 D=4*k-1;d=D-k;R=D*d*(d+1)**2*(2*d-1)**(d-2)
 assert (2*D-1)**d>4*R
 # independent exact vertex maximum for class 5.
 for shared in (True,False):
  for x,y,z in vertices(k,shared):
   lam=(k+1)*x+(2*k-3)*y+(4*k-6)*z
   assert 0<=lam<=D
   S['hall_vertices']+=1
 S['scalar']+=1
assert F(49,432*81)*F(64,27)**8>1
assert F(64,27)>F(10,9)**2
def graph(k,mode):
 D=4*k-1;d=D-k;s=d+2
 O=list(range(2,s));rng.shuffle(O)
 perm=list(range(s));rng.shuffle(perm)
 e={}
 def path(L,terminal=None):
  for a,b in zip(L,L[1:]):e[a]=b
  if L and terminal is not None:e[L[-1]]=terminal
 def cycle(L):path(L,L[0])
 if mode=='path':path(perm)
 elif mode=='cycle':cycle(perm)
 elif mode=='lollipop':
  m=rng.randrange(2,s-1);cycle(perm[:m]);path(perm[m:],perm[0])
 elif mode=='two_paths':
  m=rng.randrange(1,s);path(perm[:m]);path(perm[m:])
 elif mode=='two_cycles':
  m=rng.randrange(2,s-1);cycle(perm[:m]);cycle(perm[m:])
 elif mode=='high_pure':
  cycle([0,1]);path(O)
 elif mode=='high_attached':
  cycle([0,1]);path(O,0)
 elif mode=='high_two_arms':
  cycle([0,1]);m=rng.randrange(1,len(O));path(O[:m],0);path(O[m:],1)
 elif mode=='branch':
  m=rng.randrange(2,s-1);path(perm[:m]);path(perm[m:],perm[m-1])
 else:raise ValueError(mode)
 h=[3*k-1,2*k]+[1]*d
 incoming=[[] for _ in h]
 for i,j in e.items():incoming[j].append((i,rng.randrange(1,20)))
 # rank budget t+c; independently walk weak components and count leaves.
 left=set(range(s));b=0
 while left:
  q=[next(iter(left))];C=set()
  while q:
   i=q.pop()
   if i in C:continue
   C.add(i)
   if i in e:q.append(e[i])
   q.extend(j for j,_ in incoming[i])
  left-=C;b+=max(1,sum(not incoming[i] for i in C))
 assert b<=2
 M=[[0]*s for _ in h];a=[]
 for i,m in enumerate(h):
  rhs=D+sum((D-h[j])*w for j,w in incoming[i])
  lo=(rhs+m-1)//m
  residue=(-sum(h[j]*w for j,w in incoming[i])*pow(m,-1,D))%D
  ai=lo+(residue-lo)%D;a.append(ai);M[i][i]=ai
  for j,w in incoming[i]:M[i][j]=w
  assert m*ai>=rhs and sum(v*z for v,z in zip(M[i],h))%D==0
 L=det(M)
 # independent cycle factor signed product:
 visited=set();cycles=[]
 for i in range(s):
  P=[];j=i
  while j not in visited and j not in P and j in e:P.append(j);j=e[j]
  if j in P:cycles.append(P[P.index(j):])
  visited.update(P)
 cycset=set(sum(cycles,[]));p=prod(a[i] for i in range(s) if i not in cycset)
 for C in cycles:
  wprod=prod(next(w for j,w in incoming[e[i]] if j==i) for i in C)
  p*=prod(a[i] for i in C)+(-1)**(len(C)-1)*wprod
 assert p==L
 S['graphs']+=1
 if L==0:S['singular']+=1;return
 if L<0:S['negative_det']+=1
 assert abs(L)*4>=(2*D-1)**d
 S['bound']+=1
for k in range(8,17):
 for mode in ('path','cycle','lollipop','two_paths','two_cycles','high_pure','high_attached','high_two_arms','branch'):
  for _ in range(3):graph(k,mode)
print(json.dumps(dict(stats=dict(S),seed=20261225,graph_k=[8,16],scalar_k=[8,1024]),indent=2))
```

### sharp_weighted_obstruction_replay_log.json
SHA-256: `74f4f9fca472d194f40b5212c59bc55440fc312d9cc8fddfbea634426b6d5b55`

```json
{
  "stats": {
    "hall_vertices": 7119,
    "scalar": 1017,
    "graphs": 243,
    "bound": 243
  },
  "seed": 20261225,
  "graph_k": [
    8,
    16
  ],
  "scalar_k": [
    8,
    1024
  ]
}
```

## Next falsifiable question

At D=4k−1, is the sharp two-large profile unique among arithmetic carry covers containing two large roles, or can additional profiles be characterized and weighted-excluded?


## Additional Group 13 audit (December 24, 2026)

The symbolic assumptions and inequalities were independently reviewed. A separate exact replay scanned 17,412 eligible boundary pairs through k=96 directly using the strict floor-crossing definition, compared 89 determinant bounds, and checked 18,245 nontrivial cyclic-construction residue classes. These are bounded controls, not a verification of arbitrary unreviewed extensions.
