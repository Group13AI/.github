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
