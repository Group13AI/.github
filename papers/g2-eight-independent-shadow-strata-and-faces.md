# Three uniform weighted-cycle equality strata and analytic faces in an eight-dimensional G₂ family

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Scope

Let G₂ have an outer cycle on vertices 0–4, shadows 5+i adjacent to outer i−1,i+1 modulo five, vertex 10 adjacent to all shadows, and vertex 11 adjacent to 3,5,6,8. Extend the [complete seven-dimensional normalized family](g2-seven-deviation-full-sparse-half.md) by allowing all three used shadows to vary independently:

$$w=(a,u,a,v,a,p,x,m,y,q,c,d),\qquad b=(p+m+q)/3,$$

with nonnegative real variables, $u+v+x+y=2(a+b)$, and $5a+5b+c+d=1$. This is an eight-dimensional normalized family. In the seven-dimensional predecessor $m=(p+q)/2=b$; here that constraint is removed.

**Theorem A.** The supports whose nonadjacent equal-open-neighborhood twin quotient is a uniformly weighted C5 form exactly these three closed families:

1. High rectangle: $a=1/5,p=m=q=c=d=0,u+x=v+y=1/5$.
2. Low rectangle: $a=u=0,v=c=d=1/5,p=4/25,m+q=1/5,x+y=1/25$.
3. New isolated point: $a=q=x=y=0,p=m=v=d=1/5,u=1/15,c=2/15$.

At every point of these families the exact minimum fractional-half edge cost is $1/50$. This is an exhaustive classification of **uniform weighted-twin five-cycle quotients**, not of all possible equality mechanisms of the entire eight-dimensional family.

**Theorem B.** On the whole face $a=0$, there is a half of cost at most $1/50$, strict except the low rectangle and new isolated point. On the whole face $c=d=0$, the same bound holds, strict except the high rectangle. Additionally it holds strictly (apart from the high rectangle) on the analytic region $3a+2b\ge1/2$ and $m\ge b$.

The remaining interior of the eight-dimensional family has not been closed; no claim for arbitrary G₂ weights or Erdős problem 128 is made.

## 1. Exact support classification

There are ten nonnegative variables $(a,p,m,q,u,v,x,y,c,d)$ before the two linear equalities. Their 1,023 nonempty positivity patterns identify vertex supports injectively. The normalization equations are

$$15a+5p+5m+5q+3c+3d=3,\qquad -6a-2p-2m-2q+3u+3v+3x+3y=0.$$

For each support, group vertices by identical open neighborhoods on that support. These groups are independent, and pairs of classes are completely joined or nonadjacent. A quotient with five classes each of degree two is exactly a five-cycle. Require each class to have summed capacity $1/5$; this yields five further rational equations. A candidate is admissible only when every active variable is positive.

The exact equality polytope is bounded by normalization. If its matrix has rank $r$, each vertex has at most $r$ nonzero coordinates, since a larger positive set admits a null-direction perturbation both ways. Enumerate all rank-$r$ column bases, solve the rational equalities, and reject inconsistent or negative solutions. A strictly positive active solution exists if every active variable is positive in some retained vertex: averaging all vertices gives such a solution. These are exact rational tests, not numerical sampling.

The primary enumerates 1,023 variable masks and uses SymPy rational elimination. The independent implementation enumerates all 4,095 nonempty vertex supports and independently filters compatibility, forms classes by adjacency comparison, and uses Fraction Gaussian elimination. Both match all statuses, classes and exact vertices: 47 candidate five-cycle supports, 13 inconsistent, 15 with no strictly positive solution, 19 positive. Their exact vertices are:

| Mask | Active variables | Twin classes | Dimension | Exact vertices |
|---:|---|---|---:|---|
| 49 | a,u,v | 0; 1; 2; 3; 4 | 0 | (1/5,1/5,1/5) |
| 97 | a,v,x | 0; 2; 3; 4; 6 | 0 | (1/5,1/5,1/5) |
| 113 | a,u,v,x | 0; 1,6; 2; 3; 4 | 1 | (1/5,0,1/5,1/5); (1/5,1/5,1/5,0) |
| 145 | a,u,y | 0; 1; 2; 4; 8 | 0 | (1/5,1/5,1/5) |
| 177 | a,u,v,y | 0; 1; 2; 3,8; 4 | 1 | (1/5,1/5,0,1/5); (1/5,1/5,1/5,0) |
| 193 | a,x,y | 0; 2; 4; 6; 8 | 0 | (1/5,1/5,1/5) |
| 209 | a,u,x,y | 0; 1,6; 2; 4; 8 | 1 | (1/5,0,1/5,1/5); (1/5,1/5,0,1/5) |
| 225 | a,v,x,y | 0; 2; 3,8; 4; 6 | 1 | (1/5,0,1/5,1/5); (1/5,1/5,1/5,0) |
| 241 | a,u,v,x,y | 0; 1,6; 2; 3,8; 4 | 2 | (1/5,0,0,1/5,1/5); (1/5,0,1/5,1/5,0); (1/5,1/5,0,0,1/5); (1/5,1/5,1/5,0,0) |
| 822 | p,m,u,v,c,d | 1,10; 3; 5; 7; 11 | 0 | (1/5,1/5,1/15,1/5,2/15,1/5) |
| 870 | p,m,v,x,c,d | 3; 5,6; 7; 10; 11 | 0 | (4/25,1/5,1/5,1/25,1/5,1/5) |
| 874 | p,q,v,x,c,d | 3; 5,6; 9; 10; 11 | 0 | (4/25,1/5,1/5,1/25,1/5,1/5) |
| 878 | p,m,q,v,x,c,d | 3; 5,6; 7,9; 10; 11 | 1 | (4/25,0,1/5,1/5,1/25,1/5,1/5); (4/25,1/5,0,1/5,1/25,1/5,1/5) |
| 934 | p,m,v,y,c,d | 3; 5,8; 7; 10; 11 | 0 | (4/25,1/5,1/5,1/25,1/5,1/5) |
| 938 | p,q,v,y,c,d | 3; 5,8; 9; 10; 11 | 0 | (4/25,1/5,1/5,1/25,1/5,1/5) |
| 942 | p,m,q,v,y,c,d | 3; 5,8; 7,9; 10; 11 | 1 | (4/25,0,1/5,1/5,1/25,1/5,1/5); (4/25,1/5,0,1/5,1/25,1/5,1/5) |
| 998 | p,m,v,x,y,c,d | 3; 5,6,8; 7; 10; 11 | 1 | (4/25,1/5,1/5,0,1/25,1/5,1/5); (4/25,1/5,1/5,1/25,0,1/5,1/5) |
| 1002 | p,q,v,x,y,c,d | 3; 5,6,8; 9; 10; 11 | 1 | (4/25,1/5,1/5,0,1/25,1/5,1/5); (4/25,1/5,1/5,1/25,0,1/5,1/5) |
| 1006 | p,m,q,v,x,y,c,d | 3; 5,6,8; 7,9; 10; 11 | 2 | (4/25,0,1/5,1/5,0,1/25,1/5,1/5); (4/25,0,1/5,1/5,1/25,0,1/5,1/5); (4/25,1/5,0,1/5,0,1/25,1/5,1/5); (4/25,1/5,0,1/5,1/25,0,1/5,1/5) |

The first nine rows are the nine faces of the high rectangle. Masks 870–1006 are the nine faces of the low rectangle. Mask822 is the new isolated point. Their union is exactly Theorem A. Weighted nonadjacent twins may be merged, preserving both feasible class masses and original edge cost; the uniform C5 minimum is exactly $1/50$ by the lemma below.

## 2. Weighted five-cycle lemma

For any nonnegative capacity vector on a five-cycle with total one, let $t$ be the largest independent-pair mass. The five pair masses sum to two, so $t\ge2/5$. If $t\ge1/2$, the pair supports a zero-cost half. Otherwise its weights $\alpha\le\beta$ sum to $t$. Each has a private neighbor; excluding that neighbor, the other two unselected vertices form an independent pair of mass at most $t$. Thus either private neighbor has capacity at least $1-2t=2(1/2-t)$. Saturate the pair and add the remaining $1/2-t$ to the private neighbor of the smaller selected vertex. Its cost satisfies

$$C\le\alpha(1/2-t)\le (t/2)(1/2-t)\le1/50.$$

Strictness holds unless $t=2/5$, forcing every independent-pair mass and hence every vertex weight uniform. For uniform capacities $1/5$, a transfer between two partial vertices makes the cost affine or concave along the feasible line, so choose a nonincreasing endpoint repeatedly until at most one partial coordinate remains. There are then two full masses $1/5$ and one $1/10$. Any three vertices contain an edge contributing at least $1/50$; the witness above attains it. The uniform minimum is exactly $1/50$.

A graph subgraph of a complete five-cycle blow-up inherits this upper bound: lift any quotient half within the original capacity bounds, and its actual cost cannot exceed quotient cost.

## 3. Whole face $a=0$

Partition the support into $V=\{3\},B=\{7,9\},C=\{1,10\},A=\{5,6,8\},D=\{11\}$. Every support edge lies in the cycle blow-up $V-B-C-A-D-V$. The lemma gives strictness unless every class has mass $1/5$.

For uniform classes, $v=d=1/5,c+u=1/5,p+x+y=1/5,m+q=1/5$. Solving the constraint gives

$$p=4/25+3u/5,\quad x+y=1/25-3u/5,\quad0\le u\le1/15.$$

If $u>0$ and $q>0$, saturate C,D and use the remaining $1/10$ in B including positive mass at vertex 9. The quotient cost $1/50$ is reduced by the absent edge 1–9. If $u>0,q=0,x+y>0$, saturate C,V and fill the residual in A including positive mass at 6 or 8; missing edge 1–6 or 1–8 gives strictness. If $u=0$ the equations give exactly the low rectangle; otherwise $q=x+y=0$ forces $u=1/15$ and the isolated point. Both have the exact uniform weighted-twin quotient of Theorem A. This proves the whole face including its zero-coordinate boundaries.

## 4. Whole face $c=d=0$

The support is a subgraph of the cycle blow-up in order $\{0,5\},\{1,6\},\{2,7\},\{3,8\},\{4,9\}$. The bound is strict unless all five class masses are $1/5$. In that case $a+p=a+m=a+q=1/5$, so $p=m=q=b=1/5-a$ and $u+x=v+y=1/5$. If $b>0$, saturate groups $\{0,5\},\{2,7\}$ and place the residual $1/10$ in $\{4,9\}$ including positive mass at vertex 9. Missing edge 5–9 saves a positive product from the quotient cost $1/50$. If $b=0$, this is the known high rectangle with exact equality. This proves the whole face.

## 5. High analytic region with $m\ge b$

Assume $3a+2b\ge1/2$ and $m\ge b$. Set $Q=a+b$, $\delta=c+d=1-5Q$, $r=3Q-1/2-b$ and $K=a-r$. Then $Q\ge1/6$, $0\le r\le a$, $b\le1/10-3\delta/5$, and $d\le\delta\le K$ because $\delta-K=1/2-3Q\le0$.

Use the two explicit halves with outer masses $(a,0,a,0,r)$ or $(r,0,a,0,a)$, all three masses $p,m,q$ at vertices 5,7,9, and full $c,d$ at 10,11. Both fit and have mass $1/2$. Put $\tau=(p+q)/2$, $s=(p-q)/2$. The assumption $m\ge b$ implies $\tau\le b$. The two costs are

$$C_A=ar+a q+r p+3bc+dp,\qquad C_B=ar+a p+r q+3bc+dp.$$

Their minimum equals $ar+(a+r+d)\tau+3bc+ds-K|s|$, no more than $ar+(a+r+d)b+3bc$ because $d\le K$. As in the seven-dimensional high theorem, the latter is

$$1/50-7\delta/50+3\delta^2/25-b^2+bd+3bc.$$

Using $bd+3bc\le3b\delta$, maximize over $0\le b\le1/10-3\delta/5$. For $\delta\le1/21$, the excess is at most $\delta(-7/50+237\delta/100)\le-19\delta/700$; otherwise it is $-1/100+7\delta/25-51\delta^2/25<0$ (negative discriminant). If $\delta=0$, the bound is strict unless $b=0$, where the high rectangle is the exact equality boundary by Section 4. The guard is thus proved; $m<b$ is not covered by this argument.

## Next falsifiable question

Can the full eight-dimensional family be closed by deriving strict transverse neighborhoods of the two rectangles and the newly isolated equality point, then applying exact complementary masks to the remaining continuous region? The next evidence must retain all uncovered boxes and avoid treating a mask failure as a counterexample. The full eight-dimensional bound remains open here.

## Reproduction

Save the following sources as `classify.py` and `replay.py`, run `python classify.py >strata.json` (SymPy) and `python replay.py >replay.json` (standard library). The exact candidate lists and rational vertices must match. The analytic face/high proofs make no numerical assumption.

### Primary

```python
from itertools import combinations
from fractions import Fraction
import json
import sympy as S
names='a p m q u v x y c d'.split()
E=[(0,1),(1,2),(2,3),(3,4),(0,4),(5,1),(5,4),(6,2),(6,0),(7,3),(7,1),(8,4),(8,2),(9,0),(9,3),(10,5),(10,6),(10,7),(10,8),(10,9),(11,3),(11,5),(11,6),(11,8)]
N=[set() for _ in range(12)]
for i,j in E:N[i].add(j);N[j].add(i)
# Row vectors for twice vertex capacity in variables a,p,q,u,v,x,y,c,d.
W=[[0]*10 for _ in range(12)]
for v,j in enumerate([0,4,0,5,0,1,6,2,7,3,8,9]):
 W[v][j]=2
R0=[[15,5,5,5,0,0,0,0,3,3],[-6,-2,-2,-2,3,3,3,3,0,0]];T0=[S.Rational(3),S.Rational(0)]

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
 R=R0+[[sum(W[v][j] for v in A) for j in range(10)] for A in cls];t=T0+[S.Rational(2,5)]*5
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
 for mask in range(1,1024):
  active=[j for j in range(10) if mask>>j&1];support={v for v in range(12) if any(W[v][j] for j in active)}
  assert tuple(sorted(support)) not in supportsets;supportsets.add(tuple(sorted(support)))
  cls=classes_for(support)
  if cls is None:continue
  sol,status=solve(active,cls);counts[status]=counts.get(status,0)+1
  candidate.append({'mask':mask,'support':sorted(support),'classes':cls,'status':status})
  if sol:sol['mask']=mask;sol['support']=sorted(support);results.append(sol)
 data={'all_patterns':1023,'candidate_counts':counts,'candidates':candidate,'positive_strata':results}
 print(json.dumps(data,indent=2))
```

### Independent replay

```python
from fractions import Fraction as F
from itertools import combinations
import json
E={(0,1),(1,2),(2,3),(3,4),(0,4),(1,5),(4,5),(2,6),(0,6),(3,7),(1,7),(4,8),(2,8),(0,9),(3,9),(5,10),(6,10),(7,10),(8,10),(9,10),(3,11),(5,11),(6,11),(8,11)}
def adj(i,j):return tuple(sorted((i,j))) in E
names='a p m q u v x y c d'.split();rep=[0,5,7,9,1,3,6,8,10,11]
W=[[0]*10 for _ in range(12)]
for j,v in enumerate(rep):W[v][j]=2
W[2][0]=W[4][0]=2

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
 full=[[15,5,5,5,0,0,0,0,3,3],[-6,-2,-2,-2,3,3,3,3,0,0]]+[[sum(W[v][j] for v in C) for j in range(10)] for C in cls]
 targets=[F(3),F(0)]+[F(2,5)]*5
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
