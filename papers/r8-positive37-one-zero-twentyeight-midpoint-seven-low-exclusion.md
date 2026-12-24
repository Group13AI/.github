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
