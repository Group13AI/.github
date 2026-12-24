# Six-low rank-five actual span five excluded at thirty midpoint valuations

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local feature rank and repeated singular anchor obstruction; not externally peer reviewed.

[Thirty midpoint bound](r8-positive37-one-zero-thirty-midpoint-valuations.md) · [Six-high exclusion](r8-positive37-one-zero-thirty-midpoint-six-high-exclusion.md) · [Full mixed reference exclusions](r8-positive37-one-zero-thirty-midpoint-two-four-five-one-exclusions.md).

**Theorem (restricted).** In the algebraic one-zero positive R8 reduction with thirty midpoint valuations and six low valuations, the branch whose low residue Gram has rank five and whose actual low residue coordinate span also has dimension five is impossible. The rank-five but six-dimensional radical span and the rank-six all-nonsingular low-only branch remain open.

## 1. Feature rank and a forced long singular repeat

Choose five independent low references with Gram theta*A (theta²=6, A normalized sign matrix). The sixth low vector, because it lies in their span, is theta-normalized projection q with q^T A^-1 q=0. There are 90 such normalized low-extension records. Every allowed midpoint normalized projection s satisfies s^T A^-1 q=±1; exactly six patterns qualify in every record, all with r=s^T A^-1 s!=0 (also verified in the preceding thirty-midpoint paper). Let V=A^-1 s. The normal complement has dimension at most two; pad and choose hyperbolic coordinates L,N with <L,N>=1, both null. Every midpoint
    X=omega V+aL+bN, u=omega²!=0, 2ab=1−theta*r*omega².
Its feature vector is (upper-triangular X_i X_j,X,u). Use ab=(1−theta*r*omega²)/2 to expand it in the nine formal monomials 1,omega,a,b,omega²,a²,b²,omega*a,omega*b. This bounds the actual span over any field extension by the coefficient matrix rank. Exact census gives rank23 for all90 records.

Any nonsingular midpoint feature is orthogonal to all other features and has nonzero norm. If s_count midpoint nodes are singular and their feature span has rank k, then 30−s_count+k≤23, i.e. s_count≥k+7. In particular a singular anchor exists. For singular u0=3 or4, its normal product p0=(1−theta*r0*u0)/2 is nonzero. Normalize its normal to (1,p0) by hyperbolic scaling, and fix omega0 sign by low reflection. For any singular companion u=3 or4, choose both square roots omega, put p=(1−theta*r*u)/2, and h=theta*(s^T A^-1 s0)*omega0*omega. Pair c is in {1,5} when u=u0 or {2,4} otherwise. Thus
    p0*a²−(c−h)*a+p=0, b=p/a.
All roots are recovered exactly in F2401, no a=0 since p!=0. The complete singular compatibility graph is finite over arbitrary extension. For all 1080 anchors (90×6×2), maximal anchored clique size and feature rank are (2,2):26640, (3,3):17280, (4,4):111600. Each maximal clique contains at most four independent singular features, so every support subset is independent. If all singular geometric types occurred at most twice, then s_count≤2k and k≤4, contradicting s_count≥k+7. Therefore some singular type repeats at least three times.

## 2. Repeated-anchor finite model

Normalize this repeated singular anchor as above. If a companion normal is not collinear with that of the anchor, its presence ensures residue rank seven. The earlier repeated-type proof yields a nonzero first splitting direction perpendicular to the five-dimensional low span and to the anchor; it is a one-dimensional normal tangent. The exact comparison with the companion forces this tangent perpendicular to the companion unless 9c+1=0; noncollinearity would then force it vanish. Hence c=3 and u=−1/u0=2 or5. For each low projection and both omega roots, the same quadratic above in a applies (p still!=0).

If companion normal is collinear to the anchor, choose a unit vector along the anchor normal by dividing by a square root a0unit of 2p0. Its scalar coefficient aunit has norm condition aunit²=1−theta*r*u. The pair equation now reduces to the codimension-one quartic used in the earlier low-only six-rank proof:
    K=theta*(s^T A^-1 s0)*omega0,
    c=K*omega+a0unit*aunit,
    W(c)=−P(c)/(2u0),
    N(c)=c²+(K²+a0unit²*theta*r)W(c)−a0unit².
Then N(c)=2K*c*omega, and N=0 for K=0 or N²−4K²*c²*W=0 otherwise. The exact saturation yields all candidate roots; convert back to hyperbolic coordinates a=aunit/a0unit and b=p0*a. The polynomial degrees are ≤4, and F49^12 includes all required roots; denominator-zero square roots lie in F49^4. The finite candidates are checked against the original pair and norm constraints. This also covers residue rank at most six, since in that case every companion normal is collinear and no leading-split argument is required.

## 3. Exact repeated-anchor pole census

The full six-reference low Gram switching/permutation classification reduces the 90 low-extension records to two equivalence classes, 45 records each. Relabeling and reorienting scaled low references preserves all equations (low scaling square-root signs can be chosen independently), and any five-element independent basis of the actual rank-five span produces the same compatible geometric supports. Thus it suffices to test one extension record per orbit.

For the two records there are 32 quartic parameter tuples, all saturated; 18 yield three types and14 yield four. Include both collinear candidates and exceptional normal-noncollinear candidates. Exact candidate counts for 24 repeated anchors are 42:16 and48:8. Maximal anchored clique sizes are 2:680,3:224,4:192. Every actual support is a subset of one of these maximal anchored cliques.

Use scalar and six low pole moment equations established in earlier papers. Group singular types by identical defect residue and all low pairing roots, including sixth low pairing determined by its projection. Scalar contributions B,u*(B+2*n_count); low contributions c*(B+n_count),u*c*(B+3*n_count). Low reference terms vanish because normalized coefficients b_l/delta_l and t_l*b_l/delta_l have positive valuation. Nonsingular terms b*c,u*b*c. Explicitly test full column rank of aggregate coefficients before reducing, so a unit minor proves aggregate integrality for arbitrary ramification and pole orders. Rank deficiency remains a survivor. Allow all positive integer group count residues mod7 with sum30 and minimum total <=30, a safe relaxation. The exact orbit-reduced test gives 1132 distinct moment systems, zero survivors. Thus no long singular repeat, contradiction.

## 4. Exact standalone verification

All three verifiers use standard-library exact finite field arithmetic. Feature-span and singular-clique censuses reproduce the full 90 labeled records. The repeat-anchor test independently constructs the two canonical full-low-Gram orbits and saturates all needed roots, checks aggregate rank, and explicitly conservatively retains any feasible relaxed residue system.

### Verifier 1

```python
from itertools import product,combinations
from collections import Counter
p=7;n=5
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

def rank(M):
 M=[list(r)for r in M];p=0
 for j in range(len(M[0])):
  i=next((i for i in range(p,len(M))if M[i][j]),None)
  if i is None:continue
  M[p],M[i]=M[i],M[p];v=INV[M[p][j]];M[p]=[MUL[v][x]for x in M[p]]
  for i in range(p+1,len(M)):
   v=M[i][j]
   if v:M[i]=[ADD[a][NEG[MUL[v][b]]]for a,b in zip(M[i],M[p])]
  p+=1
  if p==len(M):break
 return p
stats=Counter()
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 coords=[];cand=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  else:mid.append((s,x,r))
 for q,y in zip(cand,coords):
  M=[(s,x,r)for s,x,r in mid if dot(s,y)in(1,6)];cols=[]
  for s,x,r in M:
   # omega,a,b. ab=(1−theta*r*omega^2)/2.
   # monomials 1,w,a,b,w²,a²,b²,wa,wb
   C=[[0]*36 for _ in range(9)];coords=[(1,v)for v in x]+[(2,1),(3,1)]
   for k,(i,j)in enumerate(( (i,j)for i in range(7)for j in range(i,7))):
    m,v=coords[i];p,w=coords[j];f=MUL[v][w]
    if (m,p)==(2,3):
     C[0][k]=MUL[INV[2]][f];C[4][k]=NEG[MUL[MUL[INV[2]][MUL[7][r]]][f]]
    else:C[{(1,1):4,(2,2):5,(3,3):6,(1,2):7,(1,3):8}[m,p]][k]=f
   for i,(m,v)in enumerate(coords,28):C[m][i]=v
   C[4][35]=1;cols+=C
  stats[rank(cols)]+=1
print(stats)

assert stats==Counter({23:90})

```

### Verifier 2

```python
from itertools import product,combinations
from collections import Counter
p=7;n=5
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

from functools import lru_cache
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
def ea(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def e49(x):return(x,0)
def ei(x):
 a,b=x;t=INV[ADD[MUL[a][a]][NEG[MUL[delta][MUL[b][b]]]]];assert t
 return(MUL[a][t],NEG[MUL[b][t]])
def ep(c):return ea(ea(em(e49(2),em(c,c)),em(e49(2),c)),e49(6))
ROOT2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=em(x,x)
 if y[1]==0:ROOT2.setdefault(y[0],x)
assert len(ROOT2)==49
def roots(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]]
 rr=set(em(ea(e49(NEG[b]),z),e49(INV[MUL[2][a]]))for z in (ROOT2[d],en(ROOT2[d])))
 for x in rr:assert ea(ea(em(e49(a),em(x,x)),em(e49(b),x)),e49(c))==(0,0)
 return rr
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
def rank(M):
 M=[list(r)for r in M];p=0
 for j in range(len(M[0])):
  i=next((i for i in range(p,len(M))if M[i][j]!=(0,0)),None)
  if i is None:continue
  M[p],M[i]=M[i],M[p];v=ei(M[p][j]);M[p]=[em(v,x)for x in M[p]]
  for i in range(p+1,len(M)):
   v=M[i][j]
   if v!=(0,0):M[i]=[ea(a,en(em(v,b)))for a,b in zip(M[i],M[p])]
  p+=1
  if p==len(M):break
 return p
def feats(t):
 s,x,om,a,b,u=t
 Y=[em(e49(v),om)for v in x]+[a,b]
 return [em(Y[i],Y[j])for i in range(7)for j in range(i,7)]+Y+[e49(u)]
stats=Counter();clstats=Counter();possible=Counter();examples={};records=0
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 coords=[];cand=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  else:mid.append((s,x,r))
 for q,y in zip(cand,coords):
  M=[(s,x,r)for s,x,r in mid if dot(s,y)in(1,6)];records+=1
  assert len(M)==6
  for s0,x0,r0 in M:
   for u0 in(3,4):
    om0=ROOT[u0];p0=MUL[INV[2]][ADD[1][NEG[MUL[MUL[7][r0]][u0]]]]
    anchor=(s0,x0,e49(om0),e49(1),e49(p0),u0);types=[anchor]
    for s,x,r in M:
     for u in (3,4):
      p=MUL[INV[2]][ADD[1][NEG[MUL[MUL[7][r]][u]]]]
      for om in (ROOT[u],NEG[ROOT[u]]):
       h=MUL[MUL[7][dot(s,x0)]][MUL[om][om0]]
       for c in ((1,5)if u==u0 else(2,4)):
        for a in roots(p0,ADD[h][NEG[c]],p):
         b=em(e49(p),ei(a));t=(s,x,e49(om),a,b,u)
         if t!=anchor:types.append(t)
    types=list(dict.fromkeys(types));stats[len(types)]+=1;N=len(types);adj=[0]*N
    for i,j in combinations(range(N),2):
     s,x,om,a,b,u=types[i];t,y,oo,aa,bb,v=types[j]
     c=ea(em(e49(MUL[7][dot(s,y)]),em(om,oo)),ea(em(a,bb),em(b,aa)))
     if ep(c)==e49(MUL[5][MUL[u][v]]):adj[i]|=1<<j;adj[j]|=1<<i
    for mask in maximal_cliques(adj):
     if not mask&1:continue
     chosen=[types[i]for i in range(N)if mask>>i&1];k=rank([feats(t)for t in chosen]);m=len(chosen);clstats[m,k]+=1
     # At most twice per type: s<=2m, and dimension constraint needs s>=k+3.
     # For a subset of maximal clique use direct subset check.
     for j in range(1,m+1):
      for sub in combinations(range(m),j):
       kk=rank([feats(chosen[i])for i in sub])
       if 2*j>=kk+3 and j>=kk:possible[j,kk]+=1
 print('record',records,'stats',clstats,'possible',possible,flush=True) if records%10==0 else None
print('records',records,'candidate stats',stats,'clique ranks',clstats,'possible finite supports',possible)

assert records==90 and clstats==Counter({(4,4):111600,(2,2):26640,(3,3):17280})

```

### Verifier 3

```python
from itertools import product,combinations
from collections import Counter,defaultdict
p=7;n=5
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

params=Counter();records=[];seen=set();fullcount=0
from itertools import permutations
p6=list(combinations(range(1,6),2))
def canon(G):
 best=None
 for p in permutations(range(6)):
  d=[1]+[G[p[0]][p[i]]for i in range(1,6)]
  key=tuple(d[i]*d[j]*G[p[i]][p[j]]%7 for i,j in p6)
  if best is None or key<best:best=key
 return best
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
 for q,y in zip(cand,coords):
  M=[(s,x,r)for s,x,r in mid if dot(s,y)in(1,6)];assert len(M)==6
  fullcount+=1;key=canon([row+[q[i]]for i,row in enumerate(A)]+[list(q)+[0]])
  if key in seen:continue
  seen.add(key);records.append((M,y))
  for s0,x0,r0 in M:
   for s,x,r in M:
    for u0 in(3,4):params[r0,r,dot(s,x0),u0]+=1
print('full records',fullcount,'orbits',len(records),'params',len(params),flush=True)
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
 @lru_cache(None)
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

def equation(r0,r,rc,u0):
 K=MUL[MUL[7][rc]][ROOT[u0]];a0sq=ADD[1][NEG[MUL[MUL[7][r0]][u0]]];assert a0sq
 B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]];W=ps([6,2,2],NEG[INV[MUL[2][u0]]])
 N=pa([NEG[a0sq],0,1],ps(W,B));F=pa(pm(N,N),ps([0,0]+W,NEG[MUL[4][MUL[K][K]]]))if K else N
 assert F
 fs=factor(F);facprod=[1]
 for f in fs:facprod=pm(facprod,f)
 assert facprod==ps(F,INV[F[-1]])
 return K,a0sq,W,N,fs,F
Eq={p:equation(*p)for p in params}
@lru_cache(None)
def types(r0,r,rc,u0):
 K,a0sq,W,N,fs,F=Eq[r0,r,rc,u0];a0=sqrt4(E(a0sq));a0i=FF.i(a0)
 cs=set(c for f in fs for c in roots(tuple(f)));out=set()
 assert all(pe0([E(a)for a in F],c,FF)==FF.zero for c in cs)
 for c in cs:
  u=pe0([E(a)for a in W],c,FF)
  if u==FF.zero:continue
  if K and c!=FF.zero:
   om=FF.m(pe0([E(a)for a in N],c,FF),FF.i(FF.m(E(MUL[2][K]),c)));oms=[om]
  else:
   om=sqrt4(u);oms=[om,FF.n(om)]
  for om in oms:
   if FF.m(om,om)!=u:continue
   a=FF.m(FF.a(c,FF.n(FF.m(E(K),om))),a0i)
   if FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))!=FF.one:continue
   assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
   out.add((om,a,u))
 return tuple(sorted(out))
all_types={p:types(*p)for p in params}
print('param solution counts',Counter(map(len,all_types.values())),'roots',roots.cache_info(),flush=True)

@lru_cache(None)
def compat(A,B,rc):
 om,a,b,u=A;oo,aa,bb,v=B
 c=FF.a(FF.m(E(MUL[7][rc]),FF.m(om,oo)),FF.a(FF.m(a,bb),FF.m(b,aa)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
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
def quad(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]];r=sqrt4(E(d))
 out=set(FF.m(FF.a(E(NEG[b]),z),E(INV[MUL[2][a]]))for z in (r,FF.n(r)))
 assert all(pe0([E(c),E(b),E(a)],z,FF)==FF.zero for z in out)
 return out
def moment(recs,extra):
 # Group by defect sign and low pairing roots; scalar mass zero, low columns vanish.
 sg=list(set((s,om,u)for s,x,(om,a,b,u)in recs if FF.m(u,u)==E(2)))
 non=[(s,om,u)for s,x,(om,a,b,u)in recs if FF.m(u,u)!=E(2)];ns=len(sg);rows=[]
 for row in range(7):
  def pair(v):
   s,om,u=v
   return E(1)if row==0 else FF.m(E(MUL[7][s[row-1]if row<=5 else dot(s,extra)]),om)
  ca=cd=FF.zero
  for v in non:
   u=v[2];c=pair(v);b=FF.i(FF.a(E(5),FF.m(u,u)));bc=FF.m(b,c);ca=FF.a(ca,bc);cd=FF.a(cd,FF.m(u,bc))
  ma=[];md=[];na=[];nd=[]
  for v in sg:
   u=v[2];c=pair(v);uc=FF.m(u,c);ma.append(c);md.append(uc);na.append(c if row else FF.zero);nd.append(FF.m(E(3 if row else 2),uc))
  rows.extend((ma+na+[FF.n(ca)],md+nd+[FF.n(cd)]))
 rank=0
 for j in range(ns):
  i=next((i for i in range(rank,len(rows))if rows[i][j]!=FF.zero),None)
  if i is None:continue
  rows[rank],rows[i]=rows[i],rows[rank];v=FF.i(rows[rank][j]);rows[rank]=[FF.m(v,x)for x in rows[rank]]
  for i in range(rank+1,len(rows)):
   v=rows[i][j]
   if v!=FF.zero:rows[i]=[FF.a(a,FF.n(FF.m(v,b)))for a,b in zip(rows[i],rows[rank])]
  rank+=1
 if rank<ns:return ('rank',rank,ns)
 def flat(x):
  if isinstance(x,int):return (x%7,x//7)
  return sum((flat(y)for y in x),())
 mat=[]
 for row in rows[rank:]:
  assert all(x==FF.zero for x in row[:ns])
  mat.extend(tuple(q)for q in zip(*(flat(x)for x in row[ns:]))if any(q))
 mat.append((1,)*ns+((30-len(non))%7,))
 for cnt in product(range(7),repeat=ns):
  if sum(v or 7 for v in cnt)+len(non)>30:continue
  if all((sum(a*b for a,b in zip(r,cnt))-r[-1])%7==0 for r in mat):return cnt
 return ()
stats=Counter();clstats=Counter();tested=set();surv=Counter();examples={}
for k,(M,extra)in enumerate(records):
 for s0,x0,r0 in M:
  for u0 in(3,4):
   p0=MUL[INV[2]][ADD[1][NEG[MUL[MUL[7][r0]][u0]]]];a0unit=sqrt4(E(MUL[2][p0]));a0i=FF.i(a0unit)
   anchor=(s0,x0,(E(ROOT[u0]),E(1),E(p0),E(u0)));tv=[anchor]
   for s,x,r in M:
    for om,aunit,u in all_types[r0,r,dot(s,x0),u0]:
     a=FF.m(aunit,a0i);b=FF.m(E(p0),a);t=(s,x,(om,a,b,u))
     if t!=anchor:tv.append(t)
    # Noncollinear companion exceptional c=3, u=-1/u0.
    u=MUL[6][INV[u0]];p=MUL[INV[2]][ADD[1][NEG[MUL[MUL[7][r]][u]]]]
    for om in (ROOT[u],NEG[ROOT[u]]):
     h=MUL[MUL[7][dot(s,x0)]][MUL[om][ROOT[u0]]]
     for a in quad(p0,ADD[h][NEG[3]],p):
      b=FF.m(E(p),FF.i(a));tv.append((s,x,(E(om),a,b,E(u))))
   tv=list(dict.fromkeys(tv));stats[len(tv)]+=1;adj=[0]*len(tv)
   for i,j in combinations(range(len(tv)),2):
    if compat(tv[i][2],tv[j][2],dot(tv[i][0],tv[j][1])):adj[i]|=1<<j;adj[j]|=1<<i
   for mask in maximal_cliques(adj):
    if not mask&1:continue
    chosen=[i for i in range(len(tv))if mask>>i&1];clstats[len(chosen)]+=1
    for j in range(1,len(chosen)+1):
     for sub in combinations(chosen,j):
      if 0 not in sub:continue
      rr=[tv[i]for i in sub];key=tuple(sorted((v[0],dot(v[0],extra),v[2][0],v[2][3]) for v in rr))
      if key in tested:continue
      tested.add(key);v=moment(rr,extra)
      if v:surv[len(rr)]+=1;examples.setdefault(len(rr),(rr,v))
 if k%10==0:print('record',k,'cliques',clstats,'tested',len(tested),'surv',surv,flush=True)
print('anchor counts',stats,'clique counts',clstats,'distinct systems',len(tested),'survivors',surv)
for z in examples.items():print('example',z)

assert fullcount==90 and len(records)==2 and sum(stats.values())==24 and len(tested)==1132 and not surv

```

## Scope and next falsifiable question

The rank-five actual span-six radical case has a larger midpoint feature span (rank30 in both orbits), so a singular anchor is not automatic. Its sixth low vector is W+L with L nonzero isotropic, and low pairings determine b=theta*omega*(sigma−s^T W). When b!=0, a=(1−theta*r*omega²)/(2b); when b=0, u=1/(theta*r). The next exact test is singular anchor saturation of these rational parameter families, followed by separate nonsingular covariance.

```
Can all singular-anchor supports in the six-low rank-five radical span-six branch be excluded by the finite quartic pairing census, including the b=0 exceptional companions?
```
