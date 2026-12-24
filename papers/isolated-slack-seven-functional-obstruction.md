# All sixty isolated slack-seven carry profiles: exact weighted obstruction

**Group 13 mathematical research grid.** Scope all sixty isolated nonordinary profiles of complete seventh-slack carry theorem, D=d+7,s=D−5,H=2D, primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom columns supported on at most two rows. Every weighted functional graph in these sixty profiles strictly exceeds previous sparse reference. No arbitrary support, global optimum or private target claim.

## 1. Exact strict matching

Signed Hall row-box criterion (minimal deficient S forces each strict T to intersect S in0 or≥2; normalize q·v=D; signed class λ≡−j h modD safe in every possible row contradicts primitive). 31 certificates verified by independent grouped vertex enumeration439 row patterns,2,776 vertices. Four unresolved single pair masks: D10(2,2,7,8),D12(9,10),D14(9,12),(10,11). Use two-sparse support: both strict only at common r, each at most one other row, enumerate neither/one/shared/distinct spare rows and all possible outside strict types, at most one empty row. Classes safe in all outside rows with neither high coefficient, explicitly require 0≤λ_i≤q_i for every outside role (pure strict outside row would otherwise violate); hence identical outside roles have identical λ and can safely collapse representative strict type. This explicit check handles duplicate2 in D10. Exhaust all signed violation assignments; exact rational vertex positive slack and independent strict Fourier–Motzkin give identical layout decisions, all48 layouts impossible. Thus strict matching unconditional in all60, no assumed matching.

## 2. Baseline and marked weighted comparisons

Safe strong inverse rows if h unit and g_k=−k h^−1 modD upper/parent admissible; otherwise strict affine `[D+Σ(D−k)W]/h`; O strong; leaf D/gcd(D,h). General rank budget `2+min_p #{h_i:p^v_p(D)|h_i}` (not assumed prime for every instance). Exact compressed even-cycle slope test including actual O→O slope D−1 for parity extensions, paid attached and strong cycle cuts, branch splitting to up to rank budget paths; bare pure weak cycles unit signed factors with multiple disjoint cycles permitted when larger budget. Baseline53 of56 pass. Three D13 baseline misses strengthened by unique positive-class rejected role affine bounds, at most one marked copy per type, valid convex mixtures with strict (or two class bounds only if unique role). All3 pass, minimum ratio1.1804839566. Independent exact complementary multiset path partition DP and actual even-cycle count-state enumeration (76,808 endpoint states) replay all56 bounds, including exact selected class/mixture checks.

## 3. Four remaining profiles

For D12(9,10), D14(9,12),(10,11), only bad even cycles are the high-pair 2cycle. Incomparable atoms orient larger diagonals, factor≥3, remove pair (no cycle columns in offcycle rows), use full original path budget as safe relaxation. Exact no-bad and pair lower factors pass; independent actual even states130 and complementary path partition DP match. Remaining D10(2,2,7,8) relaxed highpair bound undershoots, so no claim from it: complete canonical strict-matched graph gate, common p5 rank≤2, exact row strict/congruence/strong bounds, monotone shape caps, positive-class continuous rejection, absence-only row compression with abort on any survivor. Independent diagonal-first and weight-first exact match1,093 canonical shapes,64 below shape,42 continuous reject,22 exact processed, zero positive survivors. All60 weighted profiles closed.

## Appendix: exact sources and receipts

### `common.py` SHA-256 `5b47045e1b2a88df03fe7ab0e166618f7f3628f71477618331aa0a19de978b2c`

```python
import itertools,math
from fractions import Fraction as F
def comp(n):
 # p[j] parent of child j; root = -1
 yield tuple([-1]+list(range(n-1))),1
 # rooted Y: trunk length r, arms x,y
 for r in range(1,n-1):
  for x in range(1,n-r):
   y=n-r-x
   p=[-1]+list(range(r-1))+[r-1]+list(range(r,r+x-1))+[r-1]+list(range(r+x,n-1));assert len(p)==n
   yield tuple(p),2
 # cyclic shapes
 for c in range(2,n+1):
  base=[(i+1)%c for i in range(c)];z=n-c
  if not z:yield tuple(base),1;continue
  yield tuple(base+[0]+list(range(c,n-1))),1
  for x in range(1,z):
   y=z-x
   for j in range(c):
    p=base+[0]+list(range(c,c+x-1))+[j]+list(range(c+x,n-1));assert len(p)==n
    yield tuple(p),2
  for r in range(1,z-1):
   for x in range(1,z-r):
    y=z-r-x
    p=base+[0]+list(range(c,c+r-1))+[c+r-1]+list(range(c+r,c+r+x-1))+[c+r-1]+list(range(c+r+x,n-1));assert len(p)==n
    yield tuple(p),2

def graphs(n):
 for p,b in comp(n):yield p
 for n1 in range(1,n):
  for p1,b1 in comp(n1):
   if b1!=1:continue
   for p2,b2 in comp(n-n1):
    if b2!=1:continue
    yield p1+tuple(x+n1 if x>=0 else -1 for x in p2)

def shapes(n):
 yield tuple([-1]+list(range(n-1)))
 for i in range(1,n):yield tuple([-1]+list(range(i-1))+[-1]+list(range(i,n-1)))
 for r in range(1,n-1):
  for u in range(1,n-r):yield tuple([-1]+list(range(r-1))+[r-1]+list(range(r,r+u-1))+[r-1]+list(range(r+u,n-1)))

def canon(p,h=None):
 ch=[[] for _ in p]
 for i,j in enumerate(p):
  if j>=0:ch[j].append(i)
 seen=set();cyc=[]
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in cur and j not in seen:cur.append(j);j=p[j]
  if j in cur:cyc.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 cset={j for c in cyc for j in c}
 def tree(i):return ('' if h is None else h[i])+'('+''.join(sorted(tree(j) for j in ch[i] if j not in cset))+')'
 out=['R'+tree(i) for i,j in enumerate(p) if j<0]
 for c in cyc:
  z=tuple(tree(i) for i in c);out.append('C'+min(''.join(z[j:]+z[:j]) for j in range(len(z))))
 return tuple(sorted(out))

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def box(D,A,x,h):
 n=len(h);m=[[F(A[i][j]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
 for i in range(n):
  k=next(j for j in range(i,n) if m[j][i]);m[i],m[k]=m[k],m[i];p=m[i][i];m[i]=[v/p for v in m[i]]
  for j in range(n):
   if i!=j:
    q=m[j][i];m[j]=[a-q*b for a,b in zip(m[j],m[i])]
 inv=[row[n:] for row in m];lo=[];hi=[]
 for i in range(n):
  a=sum(min(0,inv[i][j]*x[j]*D) for j in range(n));b=sum(max(0,inv[i][j]*x[j]*D) for j in range(n));lo.append(math.ceil(a));hi.append(math.floor(b))
 for j in range(D):
  ranges=[range(lo[i]+((-j*h[i]-lo[i])%D),hi[i]+1,D) for i in range(n)];count=0
  for lam in itertools.product(*ranges):
   if all(0<=sum(A[i][k]*lam[k] for k in range(n))<=D*x[i] for i in range(n)):
    count+=1
    if j not in (0,1) or count>1:return False,j,lam
  if count!=1 and j in (0,1):raise AssertionError((D,j,count))
 return True,None,None

```

### `hall.py` SHA-256 `85f98742b81c2f5aa5a61a99e1b6abb1a1053d645f288d3cf6366bf82a4a2d30`

```python
import math,itertools,functools,json
from fractions import Fraction as F

def certify(D,sp):
 h=tuple(sp)+(1,)*(D-5-len(sp));n=len(h);q=tuple(D-k for k in h);T=[]
 def collect(i,w,t):
  T.append(t)
  for k in range(i,n):
   if w+q[k]<D:collect(k+1,w+q[k],t|(1<<k))
 collect(0,0,0)
 # Minimal deficient Hall subset S must contain at least two high roles, each has partner within S.
 S=[s for s in range(1,1<<len(sp)) if s.bit_count()>=2 and all(any(i!=j and s>>j&1 and h[i]+h[j]>D for j in range(n)) for i in range(n) if s>>i&1)]
 # Also there must be enough compatible strict rows to cover S using |S|-1; superset of feasible Hall sets is fine.
 @functools.lru_cache(None)
 def bounds(lam,t):
  base=sum(lam[i] for i in range(n) if t>>i&1);rem=D-sum(q[i] for i in range(n) if t>>i&1)
  def opt(sign):
   z=F(base);r=rem
   for i in sorted(range(n),key=lambda i:sign*F(lam[i],q[i]),reverse=True):
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   raise AssertionError
  return opt(-1),opt(1)
 certificates=[];miss=[]
 for s in S:
  allowed=[t for t in T if (s&t).bit_count()!=1]
  ok=False
  for j in range(2,D):
   g=[(-j*k)%D for k in h]
   for m in range(1<<len(sp)):
    lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
    # signed class depends on no row, LP box uniform over T.
    if all(0<=bounds(lam,t)[0] and bounds(lam,t)[1]<=D for t in allowed):
     certificates.append((s,j,lam,len(allowed)));ok=True;break
   if ok:break
  if not ok:miss.append(s)
 return {'D':D,'sp':sp,'hall_sets':len(S),'certified':len(certificates),'miss':[(m,[h[i] for i in range(n) if m>>i&1]) for m in miss],'certificates':certificates}


from pathlib import Path
s=Path('math-radio-seven-slack-profile/classify_log.txt').read_text();A=json.loads(s[s.index('{\n'):]);out=[]
for D,sp in A['tiny_exceptions']:
 r=certify(D,sp);r['groups']=['isolated'];out.append(r);print(D,sp,r['certified'],r['miss'],flush=True)
Path('math-radio-seven-slack-isolated/hall_results.json').write_text(json.dumps(out,indent=2))

```

### `hall_replay.py` SHA-256 `d790de0954dab30faf909b4e38624a65fe883aa0c7298f2ce43b9829f80fdeab`

```python
import json,itertools,collections
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated');data=json.loads((p/'hall_results.json').read_text())
S=collections.Counter()
for z in data:
 D=z['D'];h=tuple(z['sp'])+(1,)*(D-5-len(z['sp']));n=len(h);q=tuple(D-k for k in h)
 # Independent enumerate by strict subset cardinality; weights sorted and positive allow early termination.
 T=[]
 for k in range(n+1):
  if sum(sorted(q)[:k])>=D:break
  for I in itertools.combinations(range(n),k):
   if sum(q[i] for i in I)<D:T.append(frozenset(I))
 for s,j,lam,n_allowed in z['certificates']:
  assert all((lam[i]+j*h[i])%D==0 for i in range(n));assert 2<=j<D
  H={i for i in range(n) if s>>i&1};allowed=[I for I in T if len(H&I)!=1];assert len(allowed)==n_allowed
  for I in allowed:
   # Aggregate equal q, lambda and strict-bound groups; vertices all but one group at a bound.
   G=collections.Counter((q[i],lam[i],i in I) for i in range(n));V=list(G);lo=[G[g] if g[2] else 0 for g in V];hi=[None if g[2] else G[g] for g in V]
   witness=0
   for free in range(len(V)):
    other=[i for i in range(len(V)) if i!=free]
    for x in itertools.product(*[(lo[i],) if hi[i] is None else (lo[i],hi[i]) for i in other]):
     rem=D-sum(V[i][0]*v for i,v in zip(other,x));w=F(rem,V[free][0])
     if w<lo[free] or (hi[free] is not None and w>hi[free]):continue
     y=sum(V[i][1]*v for i,v in zip(other,x))+V[free][1]*w
     assert 0<=y<=D,(D,h,H,I,y);witness+=1;S['vertices']+=1
   assert witness;S['row_patterns']+=1
  S['certificates']+=1
 S['profiles']+=1;S['unresolved_Hall_sets']+=len(z['miss'])
print(json.dumps(dict(S),indent=2))

```

### `hall_replay_log.json` SHA-256 `17441bf87193833f6da34c915db7bd042ff2ab09c9705e6135836523bd9402f2`

```json
{
  "profiles": 60,
  "unresolved_Hall_sets": 4,
  "vertices": 2776,
  "row_patterns": 439,
  "certificates": 31
}

```

### `pair_support_sat.py` SHA-256 `b1214674cc60a9eea33ff4ca9b20f4215f37aa8bb62aad892c799e2a40fdfe5d`

```python
import math,itertools,functools,collections,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated')

def linear(M,b):
 n=len(M);R=[list(map(F,row))+[F(x)] for row,x in zip(M,b)]
 for k in range(n):
  j=next((j for j in range(k,n) if R[j][k]),None)
  if j is None:return None
  R[k],R[j]=R[j],R[k];v=R[k][k];R[k]=[x/v for x in R[k]]
  for j in range(n):
   if j!=k and R[j][k]:v=R[j][k];R[j]=[x-v*y for x,y in zip(R[j],R[k])]
 return tuple(row[-1] for row in R)

def solve(D,sp,pair):
 h=tuple(sp)+(1,)*(D-5-len(sp));q=tuple(D-k for k in h);n=len(h);I=tuple(h.index(v) for v in pair);others=tuple(i for i in range(n) if i not in I);Q=sum(1<<i for i in I)
 # All other roles pairwise cannot share strict row. Pair deficiency gives unique shared strict row, not shared with another weak.
 assert all(h[i]+h[j]<=D for i,j in itertools.combinations(others,2));assert not any(all(h[k]+h[i]>D for i in I) for k in others)
 # Outside strict types collapse ordinary copies; each type at most singleton. Empty row allowed once.
 T=[0]+[1<<next(i for i in others if h[i]==v) for v in sorted(set(h[i] for i in others))];shared=(Q,Q)
 @functools.lru_cache(None)
 def bounds(lam,row):
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];order=sorted(J,key=lambda i:F(lam[i],q[i]));base=sum(lam[i] for i in J if t>>i&1);rem=D-sum(q[i] for i in J if t>>i&1)
  def opt(order):
   z=F(base);r=rem
   for i in order:
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   return None
  return opt(order),opt(order[::-1])
 C=[]
 for j in range(2,D):
  g=[(-j*k)%D for k in h]
  for m in range(1<<len(sp)):
   lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
   if all(0<=lam[i]<=q[i] for i in others) and all((l is None or 0<=l and u<=D) for t in T for l,u in [bounds(lam,(t,0))]):C.append((j,m,lam))
 S=collections.Counter();layouts=set();a,b=(1<<i for i in I)
 # Each pair column has at most one additional row. They may be absent, share one, or occupy separate rows.
 layouts.add((shared,))
 for t in T:
  for r in (a,b,Q):layouts.add((shared,(t,r)))
 for t,u in itertools.product(T,repeat=2):
  if t==u==0:continue # at most one nonstrict row from n−1 strict witness rows
  layouts.add((shared,(t,a),(u,b)))
 @functools.lru_cache(None)
 def feasible(row,assign):
  if not assign:return True
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];lam=[C[j][2] for j,s in assign];G=collections.Counter((q[i],bool(t>>i&1),tuple(v[i] for v in lam)) for i in J);V=list(G);g=len(V);N=g+1
  eq=tuple(v[0] for v in V)+(0,);ineq=[]
  for i,v in enumerate(V):
   z=[0]*N;z[i]=-1;ineq.append((tuple(z),-G[v] if v[1] else 0))
   if not v[1]:z[i]=1;ineq.append((tuple(z),G[v]))
  z=[0]*N;z[-1]=-1;ineq.append((tuple(z),0))
  for j,(_,s) in enumerate(assign):ineq.append((tuple(v[2][j] if s==0 else -v[2][j] for v in V)+(1,),0 if s==0 else -D))
  for active in itertools.combinations(ineq,g):
   x=linear((eq,*[v for v,b in active]),(D,*[b for v,b in active]));S['vertex_trials']+=1
   if x is None or x[-1]<=0:continue
   if all(sum(a*b for a,b in zip(v,x))<=rhs for v,rhs in ineq):return True
  return False
 out=[]
 for layout in sorted(layouts):
  options={}
  for j,(cl,m,lam) in enumerate(C):
   op=[]
   for k,row in enumerate(layout):
    l,u=bounds(lam,row)
    if l is None:continue
    if l<0:op.append((k,0))
    if u>D:op.append((k,1))
   options[j]=op
  order=sorted(options,key=lambda j:len(options[j]));asgn=[[] for _ in layout];states=0;answer=None
  # Backtracking with exact row-wise positive-slack feasibility. Any feasible assignment is a relaxation, not a matrix.
  def rec(k):
   nonlocal states,answer
   states+=1
   if k==len(order):answer=[tuple(v) for v in asgn];return True
   j=order[k]
   for row,side in options[j]:
    asgn[row].append((j,side));a=tuple(sorted(asgn[row]))
    if feasible(layout[row],a) and rec(k+1):return True
    asgn[row].pop()
   return False
  possible=rec(0);S['search_states']+=states;out.append(dict(layout=layout,states=states,possible=possible,assignment=answer));
  if possible:print('UNRESOLVED',D,sp,layout,states,flush=True)
 return dict(D=D,sp=sp,pair=pair,classes=C,layouts=out,stats=dict(S),excluded=not any(x['possible'] for x in out))
if __name__=='__main__':
 out=[]
 for D,sp,pair in [(10, [2, 2, 7, 8], (7, 8)), (12, [9, 10], (9, 10)), (14, [9, 12], (9, 12)), (14, [10, 11], (10, 11))]:
  r=solve(D,sp,pair);out.append(r);(p/'pair_support_sat_results.json').write_text(json.dumps(out,indent=2));print('REPORT',D,sp,r['excluded'],r['stats'],len(r['classes']),len(r['layouts']),flush=True)

```

### `pair_support_fm.py` SHA-256 `08ea4c05c4078507edfa3acf4e5d1afdc8aac07d079026103e686f396419d789`

```python
import math,itertools,functools,collections,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated')

def linear(M,b):
 n=len(M);R=[list(map(F,row))+[F(x)] for row,x in zip(M,b)]
 for k in range(n):
  j=next((j for j in range(k,n) if R[j][k]),None)
  if j is None:return None
  R[k],R[j]=R[j],R[k];v=R[k][k];R[k]=[x/v for x in R[k]]
  for j in range(n):
   if j!=k and R[j][k]:v=R[j][k];R[j]=[x-v*y for x,y in zip(R[j],R[k])]
 return tuple(row[-1] for row in R)

def solve(D,sp,pair):
 h=tuple(sp)+(1,)*(D-5-len(sp));q=tuple(D-k for k in h);n=len(h);I=tuple(h.index(v) for v in pair);others=tuple(i for i in range(n) if i not in I);Q=sum(1<<i for i in I)
 # All other roles pairwise cannot share strict row. Pair deficiency gives unique shared strict row, not shared with another weak.
 assert all(h[i]+h[j]<=D for i,j in itertools.combinations(others,2));assert not any(all(h[k]+h[i]>D for i in I) for k in others)
 # Outside strict types collapse ordinary copies; each type at most singleton. Empty row allowed once.
 T=[0]+[1<<next(i for i in others if h[i]==v) for v in sorted(set(h[i] for i in others))];shared=(Q,Q)
 @functools.lru_cache(None)
 def bounds(lam,row):
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];order=sorted(J,key=lambda i:F(lam[i],q[i]));base=sum(lam[i] for i in J if t>>i&1);rem=D-sum(q[i] for i in J if t>>i&1)
  def opt(order):
   z=F(base);r=rem
   for i in order:
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   return None
  return opt(order),opt(order[::-1])
 C=[]
 for j in range(2,D):
  g=[(-j*k)%D for k in h]
  for m in range(1<<len(sp)):
   lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
   if all(0<=lam[i]<=q[i] for i in others) and all((l is None or 0<=l and u<=D) for t in T for l,u in [bounds(lam,(t,0))]):C.append((j,m,lam))
 S=collections.Counter();layouts=set();a,b=(1<<i for i in I)
 # Each pair column has at most one additional row. They may be absent, share one, or occupy separate rows.
 layouts.add((shared,))
 for t in T:
  for r in (a,b,Q):layouts.add((shared,(t,r)))
 for t,u in itertools.product(T,repeat=2):
  if t==u==0:continue # at most one nonstrict row from n−1 strict witness rows
  layouts.add((shared,(t,a),(u,b)))
 @functools.lru_cache(None)
 def feasible(row,assign):
  if not assign:return True
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];lam=[C[j][2] for j,s in assign];G=collections.Counter((q[i],bool(t>>i&1),tuple(v[i] for v in lam)) for i in J);V=list(G);g=len(V);ineq=[]
  def add(v,b,strict=False):ineq.append((tuple(map(F,v)),F(b),strict))
  add([v[0] for v in V],D);add([-v[0] for v in V],-D)
  for i,v in enumerate(V):
   a=[0]*g;a[i]=-1;add(a,-G[v] if v[1] else 0)
   if not v[1]:a[i]=1;add(a,G[v])
  for j,(_,s) in enumerate(assign):add([v[2][j] if s==0 else -v[2][j] for v in V],0 if s==0 else -D,True)
  def reduce(R):
   M={}
   for a,b,t in R:
    if not any(a):
     if b<0 or b==0 and t:return None
     continue
    k=abs(next(v for v in a if v));a=tuple(v/k for v in a);b/=k
    if a not in M or b<M[a][0] or b==M[a][0] and t:M[a]=(b,t)
   return [(a,b,t) for a,(b,t) in M.items()]
  R=reduce(ineq)
  while R is not None and R:
   g=len(R[0][0]);k=min(range(g),key=lambda i:sum(a[i]>0 for a,b,t in R)*sum(a[i]<0 for a,b,t in R));P=[z for z in R if z[0][k]>0];N=[z for z in R if z[0][k]<0];Z=[(a[:k]+a[k+1:],b,t) for a,b,t in R if not a[k]];S['elimination_pairs']+=len(P)*len(N)
   for a,b,t in P:
    for c,d,u in N:
     x=-c[k];y=a[k];v=tuple(x*i+y*j for i,j in zip(a,c));Z.append((v[:k]+v[k+1:],x*b+y*d,t or u))
   R=reduce(Z)
  return R is not None
 out=[]
 for layout in sorted(layouts):
  options={}
  for j,(cl,m,lam) in enumerate(C):
   op=[]
   for k,row in enumerate(layout):
    l,u=bounds(lam,row)
    if l is None:continue
    if l<0:op.append((k,0))
    if u>D:op.append((k,1))
   options[j]=op
  order=sorted(options,key=lambda j:len(options[j]));asgn=[[] for _ in layout];states=0;answer=None
  # Backtracking with exact row-wise positive-slack feasibility. Any feasible assignment is a relaxation, not a matrix.
  def rec(k):
   nonlocal states,answer
   states+=1
   if k==len(order):answer=[tuple(v) for v in asgn];return True
   j=order[k]
   for row,side in options[j]:
    asgn[row].append((j,side));a=tuple(sorted(asgn[row]))
    if feasible(layout[row],a) and rec(k+1):return True
    asgn[row].pop()
   return False
  possible=rec(0);S['search_states']+=states;out.append(dict(layout=layout,states=states,possible=possible,assignment=answer));
  if possible:print('UNRESOLVED',D,sp,layout,states,flush=True)
 return dict(D=D,sp=sp,pair=pair,classes=C,layouts=out,stats=dict(S),excluded=not any(x['possible'] for x in out))
if __name__=='__main__':
 out=[]
 for D,sp,pair in [(10, [2, 2, 7, 8], (7, 8)), (12, [9, 10], (9, 10)), (14, [9, 12], (9, 12)), (14, [10, 11], (10, 11))]:
  r=solve(D,sp,pair);out.append(r);(p/'pair_support_fm_results.json').write_text(json.dumps(out,indent=2));print('REPORT',D,sp,r['excluded'],r['stats'],len(r['classes']),len(r['layouts']),flush=True)

```

### `pair_support_sat_results.json` SHA-256 `485476b173e8f2c831c4df502faf1f29f7bca143fc60f0656a84da26bd1c1432`

```json
[
  {
    "D": 10,
    "sp": [
      2,
      2,
      7,
      8
    ],
    "pair": [
      7,
      8
    ],
    "classes": [
      [
        2,
        0,
        [
          6,
          6,
          6,
          4,
          8
        ]
      ],
      [
        2,
        4,
        [
          6,
          6,
          -4,
          4,
          8
        ]
      ],
      [
        2,
        8,
        [
          6,
          6,
          6,
          -6,
          8
        ]
      ],
      [
        2,
        12,
        [
          6,
          6,
          -4,
          -6,
          8
        ]
      ],
      [
        3,
        0,
        [
          4,
          4,
          9,
          6,
          7
        ]
      ],
      [
        3,
        4,
        [
          4,
          4,
          -1,
          6,
          7
        ]
      ],
      [
        3,
        8,
        [
          4,
          4,
          9,
          -4,
          7
        ]
      ],
      [
        3,
        12,
        [
          4,
          4,
          -1,
          -4,
          7
        ]
      ],
      [
        4,
        0,
        [
          2,
          2,
          2,
          8,
          6
        ]
      ],
      [
        4,
        4,
        [
          2,
          2,
          -8,
          8,
          6
        ]
      ],
      [
        4,
        8,
        [
          2,
          2,
          2,
          -2,
          6
        ]
      ],
      [
        4,
        12,
        [
          2,
          2,
          -8,
          -2,
          6
        ]
      ],
      [
        5,
        0,
        [
          0,
          0,
          5,
          0,
          5
        ]
      ],
      [
        5,
        4,
        [
          0,
          0,
          -5,
          0,
          5
        ]
      ],
      [
        5,
        8,
        [
          0,
          0,
          5,
          -10,
          5
        ]
      ],
      [
        5,
        12,
        [
          0,
          0,
          -5,
          -10,
          5
        ]
      ],
      [
        6,
        0,
        [
          8,
          8,
          8,
          2,
          4
        ]
      ],
      [
        6,
        4,
        [
          8,
          8,
          -2,
          2,
          4
        ]
      ],
      [
        6,
        8,
        [
          8,
          8,
          8,
          -8,
          4
        ]
      ],
      [
        6,
        12,
        [
          8,
          8,
          -2,
          -8,
          4
        ]
      ],
      [
        7,
        0,
        [
          6,
          6,
          1,
          4,
          3
        ]
      ],
      [
        7,
        4,
        [
          6,
          6,
          -9,
          4,
          3
        ]
      ],
      [
        7,
        8,
        [
          6,
          6,
          1,
          -6,
          3
        ]
      ],
      [
        7,
        12,
        [
          6,
          6,
          -9,
          -6,
          3
        ]
      ],
      [
        8,
        0,
        [
          4,
          4,
          4,
          6,
          2
        ]
      ],
      [
        8,
        4,
        [
          4,
          4,
          -6,
          6,
          2
        ]
      ],
      [
        8,
        8,
        [
          4,
          4,
          4,
          -4,
          2
        ]
      ],
      [
        8,
        12,
        [
          4,
          4,
          -6,
          -4,
          2
        ]
      ],
      [
        9,
        0,
        [
          2,
          2,
          7,
          8,
          1
        ]
      ],
      [
        9,
        4,
        [
          2,
          2,
          -3,
          8,
          1
        ]
      ],
      [
        9,
        8,
        [
          2,
          2,
          7,
          -2,
          1
        ]
      ],
      [
        9,
        12,
        [
          2,
          2,
          -3,
          -2,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            12,
            12
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            4
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            4
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            4
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            8
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            12
          ]
        ],
        "states": 2,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ],
          [
            0,
            8
          ]
        ],
        "states": 5,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            12
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ],
          [
            0,
            8
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            12
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "vertex_trials": 2100,
      "search_states": 61
    },
    "excluded": true
  },
  {
    "D": 12,
    "sp": [
      9,
      10
    ],
    "pair": [
      9,
      10
    ],
    "classes": [
      [
        2,
        0,
        [
          6,
          4,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        2,
        1,
        [
          -6,
          4,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        2,
        2,
        [
          6,
          -8,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        2,
        3,
        [
          -6,
          -8,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        3,
        0,
        [
          9,
          6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        3,
        1,
        [
          -3,
          6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        3,
        2,
        [
          9,
          -6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        3,
        3,
        [
          -3,
          -6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        4,
        0,
        [
          0,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        4,
        1,
        [
          -12,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        4,
        2,
        [
          0,
          -4,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        4,
        3,
        [
          -12,
          -4,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        5,
        0,
        [
          3,
          10,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        5,
        1,
        [
          -9,
          10,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        5,
        2,
        [
          3,
          -2,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        5,
        3,
        [
          -9,
          -2,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        6,
        0,
        [
          6,
          0,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        6,
        1,
        [
          -6,
          0,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        6,
        2,
        [
          6,
          -12,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        6,
        3,
        [
          -6,
          -12,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        7,
        0,
        [
          9,
          2,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        7,
        1,
        [
          -3,
          2,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        7,
        2,
        [
          9,
          -10,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        7,
        3,
        [
          -3,
          -10,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        8,
        0,
        [
          0,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        8,
        1,
        [
          -12,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        8,
        2,
        [
          0,
          -8,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        8,
        3,
        [
          -12,
          -8,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        9,
        0,
        [
          3,
          6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        9,
        1,
        [
          -9,
          6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        9,
        2,
        [
          3,
          -6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        9,
        3,
        [
          -9,
          -6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        10,
        0,
        [
          6,
          8,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        10,
        1,
        [
          -6,
          8,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        10,
        2,
        [
          6,
          -4,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        10,
        3,
        [
          -6,
          -4,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        11,
        0,
        [
          9,
          10,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        11,
        1,
        [
          -3,
          10,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        11,
        2,
        [
          9,
          -2,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        11,
        3,
        [
          -3,
          -2,
          1,
          1,
          1,
          1,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            3,
            3
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ]
        ],
        "states": 7,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 7,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            2
          ]
        ],
        "states": 8,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            0,
            2
          ]
        ],
        "states": 8,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            2
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            3
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "vertex_trials": 2465,
      "search_states": 88
    },
    "excluded": true
  },
  {
    "D": 14,
    "sp": [
      9,
      12
    ],
    "pair": [
      9,
      12
    ],
    "classes": [
      [
        2,
        0,
        [
          10,
          4,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        1,
        [
          -4,
          4,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        2,
        [
          10,
          -10,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        3,
        [
          -4,
          -10,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        3,
        0,
        [
          1,
          6,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        1,
        [
          -13,
          6,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        2,
        [
          1,
          -8,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        3,
        [
          -13,
          -8,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        4,
        0,
        [
          6,
          8,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        1,
        [
          -8,
          8,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        2,
        [
          6,
          -6,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        3,
        [
          -8,
          -6,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        5,
        0,
        [
          11,
          10,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        1,
        [
          -3,
          10,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        2,
        [
          11,
          -4,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        3,
        [
          -3,
          -4,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        6,
        0,
        [
          2,
          12,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        1,
        [
          -12,
          12,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        2,
        [
          2,
          -2,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        3,
        [
          -12,
          -2,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        7,
        0,
        [
          7,
          0,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        1,
        [
          -7,
          0,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        2,
        [
          7,
          -14,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        3,
        [
          -7,
          -14,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        8,
        0,
        [
          12,
          2,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        1,
        [
          -2,
          2,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        2,
        [
          12,
          -12,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        3,
        [
          -2,
          -12,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        9,
        0,
        [
          3,
          4,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        1,
        [
          -11,
          4,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        2,
        [
          3,
          -10,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        3,
        [
          -11,
          -10,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        10,
        0,
        [
          8,
          6,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        1,
        [
          -6,
          6,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        2,
        [
          8,
          -8,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        3,
        [
          -6,
          -8,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        11,
        0,
        [
          13,
          8,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        1,
        [
          -1,
          8,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        2,
        [
          13,
          -6,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        3,
        [
          -1,
          -6,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        12,
        0,
        [
          4,
          10,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        1,
        [
          -10,
          10,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        2,
        [
          4,
          -4,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        3,
        [
          -10,
          -4,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        13,
        0,
        [
          9,
          12,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        1,
        [
          -5,
          12,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        2,
        [
          9,
          -2,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        3,
        [
          -5,
          -2,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            3,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            2
          ]
        ],
        "states": 10,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            0,
            2
          ]
        ],
        "states": 10,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "vertex_trials": 818,
      "search_states": 44
    },
    "excluded": true
  },
  {
    "D": 14,
    "sp": [
      10,
      11
    ],
    "pair": [
      10,
      11
    ],
    "classes": [
      [
        2,
        0,
        [
          8,
          6,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        1,
        [
          -6,
          6,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        2,
        [
          8,
          -8,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        3,
        [
          -6,
          -8,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        3,
        0,
        [
          12,
          9,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        1,
        [
          -2,
          9,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        2,
        [
          12,
          -5,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        3,
        [
          -2,
          -5,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        4,
        0,
        [
          2,
          12,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        1,
        [
          -12,
          12,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        2,
        [
          2,
          -2,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        3,
        [
          -12,
          -2,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        5,
        0,
        [
          6,
          1,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        1,
        [
          -8,
          1,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        2,
        [
          6,
          -13,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        3,
        [
          -8,
          -13,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        6,
        0,
        [
          10,
          4,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        1,
        [
          -4,
          4,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        2,
        [
          10,
          -10,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        3,
        [
          -4,
          -10,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        7,
        0,
        [
          0,
          7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        1,
        [
          -14,
          7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        2,
        [
          0,
          -7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        3,
        [
          -14,
          -7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        8,
        0,
        [
          4,
          10,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        1,
        [
          -10,
          10,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        2,
        [
          4,
          -4,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        3,
        [
          -10,
          -4,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        9,
        0,
        [
          8,
          13,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        1,
        [
          -6,
          13,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        2,
        [
          8,
          -1,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        3,
        [
          -6,
          -1,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        10,
        0,
        [
          12,
          2,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        1,
        [
          -2,
          2,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        2,
        [
          12,
          -12,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        3,
        [
          -2,
          -12,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        11,
        0,
        [
          2,
          5,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        1,
        [
          -12,
          5,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        2,
        [
          2,
          -9,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        3,
        [
          -12,
          -9,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        12,
        0,
        [
          6,
          8,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        1,
        [
          -8,
          8,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        2,
        [
          6,
          -6,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        3,
        [
          -8,
          -6,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        13,
        0,
        [
          10,
          11,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        1,
        [
          -4,
          11,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        2,
        [
          10,
          -3,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        3,
        [
          -4,
          -3,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            3,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            2
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            3
          ]
        ],
        "states": 2,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            0,
            2
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "vertex_trials": 424,
      "search_states": 35
    },
    "excluded": true
  }
]
```

### `pair_support_fm_results.json` SHA-256 `5256099d1099491e7c5ebe85e5335a1881cf13320c12359d2130af3376283b8e`

```json
[
  {
    "D": 10,
    "sp": [
      2,
      2,
      7,
      8
    ],
    "pair": [
      7,
      8
    ],
    "classes": [
      [
        2,
        0,
        [
          6,
          6,
          6,
          4,
          8
        ]
      ],
      [
        2,
        4,
        [
          6,
          6,
          -4,
          4,
          8
        ]
      ],
      [
        2,
        8,
        [
          6,
          6,
          6,
          -6,
          8
        ]
      ],
      [
        2,
        12,
        [
          6,
          6,
          -4,
          -6,
          8
        ]
      ],
      [
        3,
        0,
        [
          4,
          4,
          9,
          6,
          7
        ]
      ],
      [
        3,
        4,
        [
          4,
          4,
          -1,
          6,
          7
        ]
      ],
      [
        3,
        8,
        [
          4,
          4,
          9,
          -4,
          7
        ]
      ],
      [
        3,
        12,
        [
          4,
          4,
          -1,
          -4,
          7
        ]
      ],
      [
        4,
        0,
        [
          2,
          2,
          2,
          8,
          6
        ]
      ],
      [
        4,
        4,
        [
          2,
          2,
          -8,
          8,
          6
        ]
      ],
      [
        4,
        8,
        [
          2,
          2,
          2,
          -2,
          6
        ]
      ],
      [
        4,
        12,
        [
          2,
          2,
          -8,
          -2,
          6
        ]
      ],
      [
        5,
        0,
        [
          0,
          0,
          5,
          0,
          5
        ]
      ],
      [
        5,
        4,
        [
          0,
          0,
          -5,
          0,
          5
        ]
      ],
      [
        5,
        8,
        [
          0,
          0,
          5,
          -10,
          5
        ]
      ],
      [
        5,
        12,
        [
          0,
          0,
          -5,
          -10,
          5
        ]
      ],
      [
        6,
        0,
        [
          8,
          8,
          8,
          2,
          4
        ]
      ],
      [
        6,
        4,
        [
          8,
          8,
          -2,
          2,
          4
        ]
      ],
      [
        6,
        8,
        [
          8,
          8,
          8,
          -8,
          4
        ]
      ],
      [
        6,
        12,
        [
          8,
          8,
          -2,
          -8,
          4
        ]
      ],
      [
        7,
        0,
        [
          6,
          6,
          1,
          4,
          3
        ]
      ],
      [
        7,
        4,
        [
          6,
          6,
          -9,
          4,
          3
        ]
      ],
      [
        7,
        8,
        [
          6,
          6,
          1,
          -6,
          3
        ]
      ],
      [
        7,
        12,
        [
          6,
          6,
          -9,
          -6,
          3
        ]
      ],
      [
        8,
        0,
        [
          4,
          4,
          4,
          6,
          2
        ]
      ],
      [
        8,
        4,
        [
          4,
          4,
          -6,
          6,
          2
        ]
      ],
      [
        8,
        8,
        [
          4,
          4,
          4,
          -4,
          2
        ]
      ],
      [
        8,
        12,
        [
          4,
          4,
          -6,
          -4,
          2
        ]
      ],
      [
        9,
        0,
        [
          2,
          2,
          7,
          8,
          1
        ]
      ],
      [
        9,
        4,
        [
          2,
          2,
          -3,
          8,
          1
        ]
      ],
      [
        9,
        8,
        [
          2,
          2,
          7,
          -2,
          1
        ]
      ],
      [
        9,
        12,
        [
          2,
          2,
          -3,
          -2,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            12,
            12
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            4
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            4
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            4
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            8
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            12
          ]
        ],
        "states": 2,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ],
          [
            0,
            8
          ]
        ],
        "states": 5,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            12
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ],
          [
            0,
            8
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            12
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "elimination_pairs": 229,
      "search_states": 61
    },
    "excluded": true
  },
  {
    "D": 12,
    "sp": [
      9,
      10
    ],
    "pair": [
      9,
      10
    ],
    "classes": [
      [
        2,
        0,
        [
          6,
          4,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        2,
        1,
        [
          -6,
          4,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        2,
        2,
        [
          6,
          -8,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        2,
        3,
        [
          -6,
          -8,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        3,
        0,
        [
          9,
          6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        3,
        1,
        [
          -3,
          6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        3,
        2,
        [
          9,
          -6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        3,
        3,
        [
          -3,
          -6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        4,
        0,
        [
          0,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        4,
        1,
        [
          -12,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        4,
        2,
        [
          0,
          -4,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        4,
        3,
        [
          -12,
          -4,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        5,
        0,
        [
          3,
          10,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        5,
        1,
        [
          -9,
          10,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        5,
        2,
        [
          3,
          -2,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        5,
        3,
        [
          -9,
          -2,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        6,
        0,
        [
          6,
          0,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        6,
        1,
        [
          -6,
          0,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        6,
        2,
        [
          6,
          -12,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        6,
        3,
        [
          -6,
          -12,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        7,
        0,
        [
          9,
          2,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        7,
        1,
        [
          -3,
          2,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        7,
        2,
        [
          9,
          -10,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        7,
        3,
        [
          -3,
          -10,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        8,
        0,
        [
          0,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        8,
        1,
        [
          -12,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        8,
        2,
        [
          0,
          -8,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        8,
        3,
        [
          -12,
          -8,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        9,
        0,
        [
          3,
          6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        9,
        1,
        [
          -9,
          6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        9,
        2,
        [
          3,
          -6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        9,
        3,
        [
          -9,
          -6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        10,
        0,
        [
          6,
          8,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        10,
        1,
        [
          -6,
          8,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        10,
        2,
        [
          6,
          -4,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        10,
        3,
        [
          -6,
          -4,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        11,
        0,
        [
          9,
          10,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        11,
        1,
        [
          -3,
          10,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        11,
        2,
        [
          9,
          -2,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        11,
        3,
        [
          -3,
          -2,
          1,
          1,
          1,
          1,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            3,
            3
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ]
        ],
        "states": 7,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 7,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            2
          ]
        ],
        "states": 8,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            0,
            2
          ]
        ],
        "states": 8,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            2
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            3
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "elimination_pairs": 538,
      "search_states": 88
    },
    "excluded": true
  },
  {
    "D": 14,
    "sp": [
      9,
      12
    ],
    "pair": [
      9,
      12
    ],
    "classes": [
      [
        2,
        0,
        [
          10,
          4,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        1,
        [
          -4,
          4,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        2,
        [
          10,
          -10,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        3,
        [
          -4,
          -10,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        3,
        0,
        [
          1,
          6,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        1,
        [
          -13,
          6,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        2,
        [
          1,
          -8,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        3,
        [
          -13,
          -8,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        4,
        0,
        [
          6,
          8,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        1,
        [
          -8,
          8,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        2,
        [
          6,
          -6,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        3,
        [
          -8,
          -6,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        5,
        0,
        [
          11,
          10,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        1,
        [
          -3,
          10,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        2,
        [
          11,
          -4,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        3,
        [
          -3,
          -4,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        6,
        0,
        [
          2,
          12,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        1,
        [
          -12,
          12,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        2,
        [
          2,
          -2,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        3,
        [
          -12,
          -2,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        7,
        0,
        [
          7,
          0,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        1,
        [
          -7,
          0,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        2,
        [
          7,
          -14,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        3,
        [
          -7,
          -14,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        8,
        0,
        [
          12,
          2,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        1,
        [
          -2,
          2,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        2,
        [
          12,
          -12,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        3,
        [
          -2,
          -12,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        9,
        0,
        [
          3,
          4,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        1,
        [
          -11,
          4,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        2,
        [
          3,
          -10,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        3,
        [
          -11,
          -10,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        10,
        0,
        [
          8,
          6,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        1,
        [
          -6,
          6,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        2,
        [
          8,
          -8,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        3,
        [
          -6,
          -8,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        11,
        0,
        [
          13,
          8,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        1,
        [
          -1,
          8,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        2,
        [
          13,
          -6,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        3,
        [
          -1,
          -6,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        12,
        0,
        [
          4,
          10,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        1,
        [
          -10,
          10,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        2,
        [
          4,
          -4,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        3,
        [
          -10,
          -4,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        13,
        0,
        [
          9,
          12,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        1,
        [
          -5,
          12,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        2,
        [
          9,
          -2,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        3,
        [
          -5,
          -2,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            3,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            2
          ]
        ],
        "states": 10,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            0,
            2
          ]
        ],
        "states": 10,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "elimination_pairs": 236,
      "search_states": 44
    },
    "excluded": true
  },
  {
    "D": 14,
    "sp": [
      10,
      11
    ],
    "pair": [
      10,
      11
    ],
    "classes": [
      [
        2,
        0,
        [
          8,
          6,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        1,
        [
          -6,
          6,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        2,
        [
          8,
          -8,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        3,
        [
          -6,
          -8,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        3,
        0,
        [
          12,
          9,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        1,
        [
          -2,
          9,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        2,
        [
          12,
          -5,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        3,
        [
          -2,
          -5,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        4,
        0,
        [
          2,
          12,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        1,
        [
          -12,
          12,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        2,
        [
          2,
          -2,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        3,
        [
          -12,
          -2,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        5,
        0,
        [
          6,
          1,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        1,
        [
          -8,
          1,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        2,
        [
          6,
          -13,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        3,
        [
          -8,
          -13,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        6,
        0,
        [
          10,
          4,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        1,
        [
          -4,
          4,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        2,
        [
          10,
          -10,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        3,
        [
          -4,
          -10,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        7,
        0,
        [
          0,
          7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        1,
        [
          -14,
          7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        2,
        [
          0,
          -7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        3,
        [
          -14,
          -7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        8,
        0,
        [
          4,
          10,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        1,
        [
          -10,
          10,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        2,
        [
          4,
          -4,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        3,
        [
          -10,
          -4,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        9,
        0,
        [
          8,
          13,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        1,
        [
          -6,
          13,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        2,
        [
          8,
          -1,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        3,
        [
          -6,
          -1,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        10,
        0,
        [
          12,
          2,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        1,
        [
          -2,
          2,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        2,
        [
          12,
          -12,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        3,
        [
          -2,
          -12,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        11,
        0,
        [
          2,
          5,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        1,
        [
          -12,
          5,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        2,
        [
          2,
          -9,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        3,
        [
          -12,
          -9,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        12,
        0,
        [
          6,
          8,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        1,
        [
          -8,
          8,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        2,
        [
          6,
          -6,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        3,
        [
          -8,
          -6,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        13,
        0,
        [
          10,
          11,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        1,
        [
          -4,
          11,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        2,
        [
          10,
          -3,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        3,
        [
          -4,
          -3,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            3,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            2
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            3
          ]
        ],
        "states": 2,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            0,
            2
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "elimination_pairs": 152,
      "search_states": 35
    },
    "excluded": true
  }
]
```

### `path_base.py` SHA-256 `bfce7153cbaf627ae51b8e1576519fcb9f8e0054a4b4bf8c69e4fe3c7f67ba03`

```python
import itertools,math,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated');A=json.loads((p/'hall_results.json').read_text());out=[]

def solve(D,sp,marks=None):
 h=list(sp)+[1]*(D-5-len(sp));V0=sorted(set(h));strong={1};d=D-7;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 for H in V0:
  if math.gcd(H,D)>1:continue
  oth=h[:];oth.remove(H);g={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in g.items()):strong.add(H)
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 marks=marks or {};roles=[(i,0) for i in h]
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);O=roles.count((1,0));special=[v for v in roles if v[0]!=1]
 def affine(v,k):
  i,t=v
  if t:return marks[i][0],marks[i][1][k]
  return F(D,1 if i in strong else i),base(i,k)
 S={(i,k):affine(i,k[0])[1] for i in V for k in V if i!=k or cnt[V.index(i)]>1};C={(i,k):sum(affine(i,k[0])) for i,k in S};L={v:F(D,math.gcd(D,v[0])) for v in V}
 if min(S.values())<=0:return {'reason':'nonpositive-slope','strong':sorted(strong)}
 mc=F(10**20);ct=0
 for m in range(1,len(special)+1):
  for q in set(itertools.permutations(special,m)):
   for bits in itertools.product((0,1),repeat=m):
    seq=tuple(v for k,b in zip(q,bits) for v in ((k,(1,0)) if b else (k,)));r=sum(bits)
    if len(seq)<2 or r>O:continue
    z=math.prod(S[i,k] for i,k in zip(seq,seq[1:]+seq[:1]));ct+=1
    if len(seq)%2 and 0<r<O:z*=D-1
    elif len(seq)%2:continue
    if z<1:return {'reason':'even-cycle','cycle':seq,'slope':str(z),'strong':sorted(strong)}
    mc=min(mc,z)
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 def sub(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def path(rem,last,b):
  if not any(rem):return L[last] if last is not None else F(1)
  if b==0:return None
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=sub(rem,i);p=path(q,v,b);z.append(p*(C[last,v] if last is not None else 1))
   if last is not None and b>1:z.append(L[last]*path(q,v,b-1))
  return min(z)
 weak=[v for v in special if v[0] not in strong];cycle_options={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   use=tuple(cyc.count(v) for v in V);z=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1)
   old=cycle_options.get(use);cycle_options[use]=z if old is None else min(z,old)
 @functools.lru_cache(None)
 def mixed(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[path(rem,None,b)]
  if b>1:
   for use,z in cycle_options.items():
    if all(x>=y for x,y in zip(rem,use)):
     q=tuple(x-y for x,y in zip(rem,use));r=mixed(q,b-1)
     if r is not None:vals.append(z*r)
  else:
   if rem in cycle_options:vals.append(cycle_options[rem])
  return min(vals)
 z=path(cnt,None,blocks);v=mixed(cnt,blocks)
 return {'strong':sorted(strong),'blocks':blocks,'even_cycles':ct,'min_even_slope':str(mc),'path':str(z),'mixed_min':str(v),'reference':ref,'ratio':float(v/ref),'passed':v>ref}

if __name__=='__main__':
 for z in A:
  if z['miss']:continue
  r=solve(z['D'],z['sp']);r.update(D=z['D'],sp=z['sp'],groups=z['groups']);out.append(r);print(r,flush=True)
 (p/'path_base_results.json').write_text(json.dumps(out,indent=2))

```

### `path_fast.py` SHA-256 `b356770078a53f0c60df2228887bb5638ea1dc43b93e9e8b1212f4e2b29744c7`

```python
import itertools,math,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated');A=json.loads((p/'hall_results.json').read_text());out=[]

def solve(D,sp,marks=None):
 h=list(sp)+[1]*(D-5-len(sp));V0=sorted(set(h));strong={1};d=D-7;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 for H in V0:
  if math.gcd(H,D)>1:continue
  oth=h[:];oth.remove(H);g={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in g.items()):strong.add(H)
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 marks=marks or {};roles=[(i,0) for i in h]
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);O=roles.count((1,0));special=[v for v in roles if v[0]!=1]
 def affine(v,k):
  i,t=v
  if t:return marks[i][0],marks[i][1][k]
  return F(D,1 if i in strong else i),base(i,k)
 S={(i,k):affine(i,k[0])[1] for i in V for k in V if i!=k or cnt[V.index(i)]>1};C={(i,k):sum(affine(i,k[0])) for i,k in S};L={v:F(D,math.gcd(D,v[0])) for v in V}
 if min(S.values())<=0:return {'reason':'nonpositive-slope','strong':sorted(strong)}
 mc=None;ct=0
 for first in V:
  fi=V.index(first)
  @functools.lru_cache(None)
  def cyc(rem,last):
   if sum(rem)==1:return F(1) if last==first and rem[fi] else None
   j=V.index(last);q=rem[:j]+(rem[j]-1,)+rem[j+1:];z=[]
   for k,v in enumerate(V):
    if q[k] and (v,last) in S:
     x=cyc(q,v)
     if x is not None:z.append(x*S[v,last])
   return min(z) if z else None
  for rem in itertools.product(*(range(x+1) for x in cnt)):
   if not rem[fi] or sum(rem)<2 or sum(rem)%2:continue
   for j,last in enumerate(V):
    if not rem[j] or (last,first) not in S:continue
    x=cyc(rem,last)
    if x is None:continue
    z=x*S[last,first];ct+=1
    if z<1:return {'reason':'even-cycle','slope':str(z),'strong':sorted(strong)}
    mc=z if mc is None else min(mc,z)
 if mc is None:mc=F(1)
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 def sub(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def path(rem,last,b):
  if not any(rem):return L[last] if last is not None else F(1)
  if b==0:return None
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=sub(rem,i);p=path(q,v,b);z.append(p*(C[last,v] if last is not None else 1))
   if last is not None and b>1:z.append(L[last]*path(q,v,b-1))
  return min(z)
 weak=[v for v in special if v[0] not in strong];cycle_options={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   use=tuple(cyc.count(v) for v in V);z=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1)
   old=cycle_options.get(use);cycle_options[use]=z if old is None else min(z,old)
 @functools.lru_cache(None)
 def mixed(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[path(rem,None,b)]
  if b>1:
   for use,z in cycle_options.items():
    if all(x>=y for x,y in zip(rem,use)):
     q=tuple(x-y for x,y in zip(rem,use));r=mixed(q,b-1)
     if r is not None:vals.append(z*r)
  else:
   if rem in cycle_options:vals.append(cycle_options[rem])
  return min(vals)
 z=path(cnt,None,blocks);v=mixed(cnt,blocks)
 return {'strong':sorted(strong),'blocks':blocks,'even_cycles':ct,'min_even_slope':str(mc),'path':str(z),'mixed_min':str(v),'reference':ref,'ratio':float(v/ref),'passed':v>ref}


```

### `path_marked.py` SHA-256 `9a93882352aa7ac6c751190f8b02a4c189ab953176e84b8f690db06c986b975a`

```python
import math,itertools,functools,json,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,'math-radio-seven-slack-isolated');from path_fast import solve
p=Path('math-radio-seven-slack-isolated');A=json.loads((p/'path_base_results.json').read_text());out=[]
for r in A:
 if r.get('passed'):continue
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));strong=set(r['strong'])
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 J={}
 for j in range(2,D):
  de={k:(-j*k)%D-(D-k) for k in V};pos={k:v for k,v in de.items() if v>0};rej=[]
  for i in V:
   if de[i]>0 or any(-de[i]*base(i,k)<v for k,v in pos.items() if k!=i or h.count(i)>1):rej.append(i)
  if len(rej)==1 and de[rej[0]]>0 and rej[0] not in strong:J.setdefault(rej[0],[]).append((j,de))
 opts={}
 for i,L in J.items():
  Q=[('strict',F(D,i),{k:base(i,k) for k in V})]+[(str(j),F(D,de[i]),{k:F(-de[k],de[i]) for k in V}) for j,de in L];C={}
  for u,v in itertools.combinations(Q,2):
   if h.count(i)>1 and u[0]!='strict':continue
   theta={F(0),F(1,4),F(1,3),F(1,2),F(2,3),F(3,4),F(1)}
   for k in V:
    if u[2][k]!=v[2][k]:
     t=(1-v[2][k])/(u[2][k]-v[2][k]);
     if 0<=t<=1:theta.add(t)
   for t in theta:
    a=t*u[1]+(1-t)*v[1];c={k:t*u[2][k]+(1-t)*v[2][k] for k in V}
    if all(z>0 for k,z in c.items() if k!=i or h.count(i)>1):
     if a==Q[0][1] and c==Q[0][2]:continue
     C[(a,tuple(c.items()))]=(a,c,u[0],v[0],str(t))
  opts[i]=sorted(C.values(),key=lambda z:(z[0],min(q for k,q in z[1].items() if k!=i or h.count(i)>1)),reverse=True)
 # Try one mark, then small combinations; stop on rigorously passing witness.
 best=None;marks0=None;tested=0
 for m in range(1,len(opts)+1):
  if best and best.get('passed') or tested>=1200:break
  for I in itertools.combinations(opts,m):
   if best and best.get('passed') or tested>=1200:break
   for comb in itertools.product(*(opts[i] for i in I)):
    marks={i:(x[0],x[1]) for i,x in zip(I,comb)};z=solve(D,sp,marks);tested+=1
    if z.get('ratio',0)>(best or {}).get('ratio',0):best=z;marks0={i:x for i,x in zip(I,comb)}
    if z.get('passed') or tested>=1200:break
 if best:
  best.update(D=D,sp=sp,groups=r['groups'],tested=tested,marks={str(i):[str(x[0]),{str(k):str(v) for k,v in x[1].items()},x[2],x[3],x[4]] for i,x in marks0.items()})
 else:best={'D':D,'sp':sp,'groups':r['groups'],'tested':tested,'no_paid_mark':True,'class_options':{str(i):len(v) for i,v in opts.items()}}
 out.append(best);print(best,flush=True)
 (p/'path_marked_results.json').write_text(json.dumps(out,indent=2))

```

### `path_all_replay.py` SHA-256 `0fa906c66c4d508a6ad5a0a3f9310fcd8aef1512b3171e2a9d3ec5ded5fc673d`

```python
import math,itertools,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated');A=[]
for name in ['path_base_results.json','path_marked_results.json']:
 for r in json.loads((p/name).read_text()):
  if r.get('passed'):A.append((name,r))
out=[]
for name,r in A:
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V0=sorted(set(h));strong=set(r['strong']);marks={int(k):v for k,v in r.get('marks',{}).items()};roles=[(i,0) for i in h]
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 for i,x in marks.items():
  roles.remove((i,0));roles.append((i,1));t=F(x[4]);assert 0<=t<=1
  def check(label):
   if label=='strict':return F(D,i),{k:base(i,k) for k in V0}
   j=int(label);de={k:(-j*k)%D-(D-k) for k in V0};pos={k:v for k,v in de.items() if v>0};rej=[]
   for k in V0:
    if de[k]>0 or any(-de[k]*base(k,v)<w for v,w in pos.items() if v!=k or h.count(k)>1):rej.append(k)
   assert rej==[i] and de[i]>0
   return F(D,de[i]),{k:F(-de[k],de[i]) for k in V0}
  if h.count(i)>1:assert 'strict' in x[2:4]
  a,b=check(x[2]);c,d=check(x[3]);assert t*a+(1-t)*c==F(x[0]);assert all(t*b[k]+(1-t)*d[k]==F(x[1][str(k)]) for k in V0)
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);blocks=r['blocks']
 def aff(i,k):
  H,M=V[i];K=V[k][0]
  if M:return F(marks[H][0]),F(marks[H][1][str(K)])
  return F(D,1 if H in strong else H),base(H,K)
 C={(i,k):sum(aff(i,k)) for i in range(n) for k in range(n) if i!=k or cnt[i]>1};S={(i,k):aff(i,k)[1] for i,k in C};L=[F(D,math.gcd(D,v[0])) for v in V]
 def sub(q,i):return q[:i]+(q[i]-1,)+q[i+1:]
 @functools.lru_cache(None)
 def chain(q,last):
  if sum(q)==1:return F(1)
  z=sub(q,last);return min(chain(z,i)*C[i,last] for i in range(n) if z[i])
 @functools.lru_cache(None)
 def one(q):return min(chain(q,i)*L[i] for i in range(n) if q[i]) if any(q) else F(1)
 @functools.lru_cache(None)
 def split(q,b):
  if b==1 or not any(q):return one(q)
  return min(one(z)*split(tuple(x-y for x,y in zip(q,z)),b-1) for z in itertools.product(*(range(x+1) for x in q)))
 z=split(cnt,blocks);assert z==F(r['path'])
 # Independent actual even-cycle DP, no O-run compression.
 best=None;ct=0
 for first in range(n):
  @functools.lru_cache(None)
  def cyc(q,last):
   if sum(q)==1:return F(1) if q[first] and last==first else None
   z=sub(q,last);vals=[u*S[i,last] for i in range(n) if z[i] and (u:=cyc(z,i)) is not None];return min(vals) if vals else None
  for q in itertools.product(*(range(x+1) for x in cnt)):
   if not q[first] or sum(q)<2 or sum(q)%2:continue
   for last in range(n):
    if not q[last] or (last,first) not in S:continue
    v=cyc(q,last)
    if v is not None:v*=S[last,first];best=v if best is None else min(best,v);ct+=1
 assert best is None or best>=1
 weak=[V.index(v) for v in roles if v[0] not in strong];cycopts={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   use=tuple(cyc.count(i) for i in range(n));v=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1);cycopts[use]=min(cycopts.get(use,v),v)
 @functools.lru_cache(None)
 def mix(q,b):
  if not any(q):return F(1)
  if b==0:return None
  z=[split(q,b)]
  for use,v in cycopts.items():
   if all(x>=y for x,y in zip(q,use)):
    t=mix(tuple(x-y for x,y in zip(q,use)),b-1)
    if t is not None:z.append(v*t)
  return min(z)
 v=mix(cnt,blocks);assert v==F(r['mixed_min']) and v>r['reference'];out.append(dict(D=D,sp=sp,source=name,path=str(z),mixed=str(v),cycle_endpoint_states=ct,min_even_slope=str(best),marks=len(marks)))
 print(out[-1],flush=True)
(p/'path_all_replay_results.json').write_text(json.dumps(out,indent=2))

```

### `path_base_results.json` SHA-256 `042cb2cea704fd3eb40bbc7deab78b150c386d1c955f6162f83de7f03ee6146b`

```json
[
  {
    "strong": [
      1,
      5
    ],
    "blocks": 2,
    "even_cycles": 518,
    "min_even_slope": "32/21",
    "path": "1687675/21",
    "mixed_min": "1563320/21",
    "reference": 53900,
    "ratio": 1.3811467444120504,
    "passed": true,
    "D": 11,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 429,
    "min_even_slope": "36/25",
    "path": "104907",
    "mixed_min": "104907",
    "reference": 53900,
    "ratio": 1.9463265306122448,
    "passed": true,
    "D": 11,
    "sp": [
      2,
      2,
      5,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 2642,
    "min_even_slope": "18/5",
    "path": "263416608/5",
    "mixed_min": "255235968/5",
    "reference": 55957902,
    "ratio": 0.9122428071016673,
    "passed": false,
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      9
    ],
    "blocks": 2,
    "even_cycles": 1493,
    "min_even_slope": "20/7",
    "path": "982566000/7",
    "mixed_min": "982566000/7",
    "reference": 55957902,
    "ratio": 2.508431631846588,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      7,
      9
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      7
    ],
    "blocks": 2,
    "even_cycles": 16880,
    "min_even_slope": "18/5",
    "path": "870062193/10",
    "mixed_min": "870062193/10",
    "reference": 55957902,
    "ratio": 1.5548513470001073,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      2,
      2,
      3,
      4,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 8588,
    "min_even_slope": "18/5",
    "path": "546955318/15",
    "mixed_min": "546955318/15",
    "reference": 55957902,
    "ratio": 0.6516271440388646,
    "passed": false,
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      3,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      7
    ],
    "blocks": 2,
    "even_cycles": 8316,
    "min_even_slope": "64/25",
    "path": "2531090016/25",
    "mixed_min": "2531090016/25",
    "reference": 55957902,
    "ratio": 1.8092815674183067,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      2,
      3,
      5,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      9
    ],
    "blocks": 2,
    "even_cycles": 2780,
    "min_even_slope": "20/7",
    "path": "1113574800/7",
    "mixed_min": "1113574800/7",
    "reference": 55957902,
    "ratio": 2.842889182759466,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      2,
      3,
      7,
      9
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 16385,
    "min_even_slope": "18/5",
    "path": "373696180/9",
    "mixed_min": "373696180/9",
    "reference": 55957902,
    "ratio": 0.7420184870007774,
    "passed": false,
    "D": 13,
    "sp": [
      2,
      3,
      3,
      4,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      7
    ],
    "blocks": 2,
    "even_cycles": 2780,
    "min_even_slope": "18/5",
    "path": "607662484/5",
    "mixed_min": "607662484/5",
    "reference": 55957902,
    "ratio": 2.171855849777928,
    "passed": true,
    "D": 13,
    "sp": [
      3,
      4,
      4,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      11
    ],
    "blocks": 2,
    "even_cycles": 319,
    "min_even_slope": "8/3",
    "path": "905975744100",
    "mixed_min": "905975744100",
    "reference": 110716875000,
    "ratio": 8.182815348608782,
    "passed": true,
    "D": 15,
    "sp": [
      2,
      2,
      9,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      11
    ],
    "blocks": 2,
    "even_cycles": 44246,
    "min_even_slope": "24/7",
    "path": "5459610311147520/7",
    "mixed_min": "5459610311147520/7",
    "reference": 282490285676170,
    "ratio": 2.7609598266257307,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      7,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      5,
      7,
      9
    ],
    "blocks": 2,
    "even_cycles": 44246,
    "min_even_slope": "18",
    "path": "4626247633920000",
    "mixed_min": "4626247633920000",
    "reference": 282490285676170,
    "ratio": 16.37666096321363,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      2,
      2,
      5,
      7,
      9
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      7,
      13
    ],
    "blocks": 2,
    "even_cycles": 3351,
    "min_even_slope": "18",
    "path": "7760705884259328",
    "mixed_min": "7760705884259328",
    "reference": 282490285676170,
    "ratio": 27.472469949482573,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      2,
      2,
      7,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      8,
      11
    ],
    "blocks": 2,
    "even_cycles": 13000,
    "min_even_slope": "18",
    "path": "6243165494691840",
    "mixed_min": "6243165494691840",
    "reference": 282490285676170,
    "ratio": 22.10046083442541,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      2,
      3,
      8,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      11
    ],
    "blocks": 2,
    "even_cycles": 19308,
    "min_even_slope": "24/7",
    "path": "3525998325949440/7",
    "mixed_min": "3525998325949440/7",
    "reference": 282490285676170,
    "ratio": 1.7831198880291177,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      3,
      3,
      7,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      5,
      7,
      9
    ],
    "blocks": 2,
    "even_cycles": 38297,
    "min_even_slope": "20/3",
    "path": "5035863309840000",
    "mixed_min": "5035863309840000",
    "reference": 282490285676170,
    "ratio": 17.826677819331504,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      3,
      5,
      7,
      9
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      7,
      13
    ],
    "blocks": 2,
    "even_cycles": 3200,
    "min_even_slope": "20/3",
    "path": "8447851717761456",
    "mixed_min": "8447851717761456",
    "reference": 282490285676170,
    "ratio": 29.904928226259678,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      3,
      7,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      5,
      6,
      9
    ],
    "blocks": 2,
    "even_cycles": 38297,
    "min_even_slope": "18",
    "path": "10939978914480000",
    "mixed_min": "10939978914480000",
    "reference": 282490285676170,
    "ratio": 38.72692077992706,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      4,
      5,
      6,
      9
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      8,
      11
    ],
    "blocks": 2,
    "even_cycles": 3200,
    "min_even_slope": "18",
    "path": "4032044381988480",
    "mixed_min": "4032044381988480",
    "reference": 282490285676170,
    "ratio": 14.273214288899743,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      3,
      3,
      8,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      11
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "24/7",
    "path": "10886564261791350/7",
    "mixed_min": "10886564261791350/7",
    "reference": 282490285676170,
    "ratio": 5.50540512303849,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      3,
      4,
      7,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      5,
      9
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "24/7",
    "path": "12299764827487500/7",
    "mixed_min": "12299764827487500/7",
    "reference": 282490285676170,
    "ratio": 6.2200696808522755,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      4,
      5,
      7,
      9
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      5,
      6,
      9
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "18",
    "path": "17875469713805550",
    "mixed_min": "17875469713805550",
    "reference": 282490285676170,
    "ratio": 63.27817493270165,
    "passed": true,
    "D": 17,
    "sp": [
      3,
      4,
      5,
      6,
      9
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      8,
      11
    ],
    "blocks": 2,
    "even_cycles": 628,
    "min_even_slope": "18",
    "path": "13928937439329000",
    "mixed_min": "13928937439329000",
    "reference": 282490285676170,
    "ratio": 49.30766877872856,
    "passed": true,
    "D": 17,
    "sp": [
      3,
      4,
      8,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      5,
      13
    ],
    "blocks": 2,
    "even_cycles": 366019,
    "min_even_slope": "20",
    "path": "6282418770042480000",
    "mixed_min": "6282418770042480000",
    "reference": 1596246330084323268,
    "ratio": 3.935745161406639,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      2,
      3,
      5,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      5,
      13
    ],
    "blocks": 2,
    "even_cycles": 358484,
    "min_even_slope": "20",
    "path": "4129246850021748000",
    "mixed_min": "4129246850021748000",
    "reference": 1596246330084323268,
    "ratio": 2.5868481400383967,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      3,
      5,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      4,
      7,
      10
    ],
    "blocks": 2,
    "even_cycles": 713617,
    "min_even_slope": "20",
    "path": "18402654366401356800",
    "mixed_min": "18402654366401356800",
    "reference": 1596246330084323268,
    "ratio": 11.528705826643447,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      5,
      13
    ],
    "blocks": 2,
    "even_cycles": 180641,
    "min_even_slope": "21/2",
    "path": "10918681574576737500",
    "mixed_min": "10918681574576737500",
    "reference": 1596246330084323268,
    "ratio": 6.840223447216914,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      2,
      3,
      4,
      5,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      5,
      13
    ],
    "blocks": 2,
    "even_cycles": 90868,
    "min_even_slope": "20",
    "path": "5501414270347905000",
    "mixed_min": "5501414270347905000",
    "reference": 1596246330084323268,
    "ratio": 3.446469486985312,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      3,
      3,
      3,
      5,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      7,
      10
    ],
    "blocks": 2,
    "even_cycles": 269085,
    "min_even_slope": "20",
    "path": "11365946064579520512",
    "mixed_min": "11365946064579520512",
    "reference": 1596246330084323268,
    "ratio": 7.120421109428081,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      3,
      3,
      4,
      7,
      10
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      13
    ],
    "blocks": 2,
    "even_cycles": 19308,
    "min_even_slope": "24/5",
    "path": "5386549576791190500",
    "mixed_min": "5386549576791190500",
    "reference": 1596246330084323268,
    "ratio": 3.3745102339603443,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      3,
      5,
      5,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      9
    ],
    "blocks": 2,
    "even_cycles": 3200,
    "min_even_slope": "112/55",
    "path": "14803515679609572804/5",
    "mixed_min": "14803515679609572804/5",
    "reference": 1596246330084323268,
    "ratio": 1.8547908804059787,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      5,
      9,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      15
    ],
    "blocks": 2,
    "even_cycles": 319,
    "min_even_slope": "28/9",
    "path": "19749624680929251744",
    "mixed_min": "19749624680929251744",
    "reference": 1596246330084323268,
    "ratio": 12.372541949641294,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      9,
      15
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      11,
      13
    ],
    "blocks": 2,
    "even_cycles": 319,
    "min_even_slope": "20",
    "path": "164333458739366337600",
    "mixed_min": "164333458739366337600",
    "reference": 1596246330084323268,
    "ratio": 102.94993676238258,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      11,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      5,
      13
    ],
    "blocks": 2,
    "even_cycles": 38297,
    "min_even_slope": "21/2",
    "path": "7176524384716658125",
    "mixed_min": "7176524384716658125",
    "reference": 1596246330084323268,
    "ratio": 4.4958752602660965,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      3,
      3,
      4,
      5,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      7,
      10
    ],
    "blocks": 2,
    "even_cycles": 38297,
    "min_even_slope": "225/16",
    "path": "13126432275669283200",
    "mixed_min": "13126432275669283200",
    "reference": 1596246330084323268,
    "ratio": 8.223312422573192,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      3,
      4,
      4,
      7,
      10
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      13
    ],
    "blocks": 2,
    "even_cycles": 628,
    "min_even_slope": "24/5",
    "path": "31306017383719375500",
    "mixed_min": "31306017383719375500",
    "reference": 1596246330084323268,
    "ratio": 19.612272112203136,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      3,
      10,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      11
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "24/5",
    "path": "274081560508278289008/35",
    "mixed_min": "274081560508278289008/35",
    "reference": 1596246330084323268,
    "ratio": 4.905822855294693,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      4,
      5,
      7,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      7,
      10
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "21/2",
    "path": "40854090100333045536",
    "mixed_min": "40854090100333045536",
    "reference": 1596246330084323268,
    "ratio": 25.593850604608683,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      4,
      6,
      7,
      10
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      7,
      10
    ],
    "blocks": 2,
    "even_cycles": 13000,
    "min_even_slope": "20",
    "path": "45428704177871848960/3",
    "mixed_min": "45428704177871848960/3",
    "reference": 1596246330084323268,
    "ratio": 9.486569276449965,
    "passed": true,
    "D": 19,
    "sp": [
      3,
      3,
      3,
      4,
      7,
      10
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      5,
      13
    ],
    "blocks": 2,
    "even_cycles": 3200,
    "min_even_slope": "21/2",
    "path": "87143510385845134375/4",
    "mixed_min": "87143510385845134375/4",
    "reference": 1596246330084323268,
    "ratio": 13.648192754379222,
    "passed": true,
    "D": 19,
    "sp": [
      3,
      4,
      4,
      5,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      4,
      7,
      10
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "24/5",
    "path": "51107292200105830080",
    "mixed_min": "51107292200105830080",
    "reference": 1596246330084323268,
    "ratio": 32.01717130801863,
    "passed": true,
    "D": 19,
    "sp": [
      3,
      4,
      5,
      7,
      10
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      7,
      10
    ],
    "blocks": 2,
    "even_cycles": 628,
    "min_even_slope": "27/8",
    "path": "49082077829187618600",
    "mixed_min": "49082077829187618600",
    "reference": 1596246330084323268,
    "ratio": 30.748435817293192,
    "passed": true,
    "D": 19,
    "sp": [
      3,
      7,
      8,
      10
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      11
    ],
    "blocks": 2,
    "even_cycles": 75,
    "min_even_slope": "17/7",
    "path": "26786277570192469477200/7",
    "mixed_min": "26786277570192469477200/7",
    "reference": 94421386718750000000,
    "ratio": 40.52695278511713,
    "passed": true,
    "D": 20,
    "sp": [
      3,
      11,
      14
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      17
    ],
    "blocks": 2,
    "even_cycles": 46136,
    "min_even_slope": "30/7",
    "path": "1865562951415156897921875000/7",
    "mixed_min": "1865562951415156897921875000/7",
    "reference": 60949711685089658393269104,
    "ratio": 4.372604655396675,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      7,
      17
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      17
    ],
    "blocks": 2,
    "even_cycles": 19308,
    "min_even_slope": "30/7",
    "path": "1215442528952299191070312500/7",
    "mixed_min": "1215442528952299191070312500/7",
    "reference": 60949711685089658393269104,
    "ratio": 2.848818184576621,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      2,
      3,
      3,
      7,
      17
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      5,
      11,
      13
    ],
    "blocks": 2,
    "even_cycles": 3200,
    "min_even_slope": "24",
    "path": "4893033921239122312500000000",
    "mixed_min": "4893033921239122312500000000",
    "reference": 60949711685089658393269104,
    "ratio": 80.2798534391775,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      2,
      5,
      11,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      9,
      19
    ],
    "blocks": 2,
    "even_cycles": 319,
    "min_even_slope": "24",
    "path": "7072088534312458495781250000",
    "mixed_min": "7072088534312458495781250000",
    "reference": 60949711685089658393269104,
    "ratio": 116.03153384632873,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      2,
      9,
      19
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      17
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "30/7",
    "path": "1064359027972114777880859375/2",
    "mixed_min": "1064359027972114777880859375/2",
    "reference": 60949711685089658393269104,
    "ratio": 8.731452524922219,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      3,
      4,
      7,
      17
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      11,
      15
    ],
    "blocks": 2,
    "even_cycles": 628,
    "min_even_slope": "24",
    "path": "8719692693774410003906250000",
    "mixed_min": "8719692693774410003906250000",
    "reference": 60949711685089658393269104,
    "ratio": 143.06372339916317,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      4,
      11,
      15
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      4,
      11
    ],
    "blocks": 2,
    "even_cycles": 628,
    "min_even_slope": "30/7",
    "path": "1470707681609732343750000000",
    "mixed_min": "1470707681609732343750000000",
    "reference": 60949711685089658393269104,
    "ratio": 24.12985461208534,
    "passed": true,
    "D": 23,
    "sp": [
      3,
      4,
      11,
      14
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      5,
      7,
      19
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "28",
    "path": "1331883845655193566097827616891837440",
    "mixed_min": "1331883845655193566097827616891837440",
    "reference": 9615085487701864930430215943137740,
    "ratio": 138.52022921259868,
    "passed": true,
    "D": 27,
    "sp": [
      2,
      4,
      5,
      7,
      19
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      7,
      23
    ],
    "blocks": 2,
    "even_cycles": 46136,
    "min_even_slope": "30",
    "path": "2590541663353054367692310596368083721600",
    "mixed_min": "2590541663353054367692310596368083721600",
    "reference": 115554583705232891220194129260224505550,
    "ratio": 22.418337553456492,
    "passed": true,
    "D": 29,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      7,
      23
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      7,
      23
    ],
    "blocks": 2,
    "even_cycles": 19308,
    "min_even_slope": "30",
    "path": "1696187993862118931227108128574340532000",
    "mixed_min": "1696187993862118931227108128574340532000",
    "reference": 115554583705232891220194129260224505550,
    "ratio": 14.678673398096514,
    "passed": true,
    "D": 29,
    "sp": [
      2,
      2,
      3,
      3,
      7,
      23
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      7,
      23
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "30",
    "path": "5176067928533162998748919516335582368575",
    "mixed_min": "5176067928533162998748919516335582368575",
    "reference": 115554583705232891220194129260224505550,
    "ratio": 44.79327225769552,
    "passed": true,
    "D": 29,
    "sp": [
      2,
      3,
      4,
      7,
      23
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      4,
      14,
      17
    ],
    "blocks": 2,
    "even_cycles": 628,
    "min_even_slope": "30",
    "path": "34845600359828246387910729684099955172280",
    "mixed_min": "34845600359828246387910729684099955172280",
    "reference": 115554583705232891220194129260224505550,
    "ratio": 301.55100076960656,
    "passed": true,
    "D": 29,
    "sp": [
      3,
      4,
      14,
      17
    ],
    "groups": [
      "isolated"
    ]
  }
]
```

### `path_marked_results.json` SHA-256 `22f39570b619a5c488d0100090b00eba67a276ac3222ab42ee9fd76393686ef9`

```json
[
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 164,
    "min_even_slope": "16/3",
    "path": "97349616",
    "mixed_min": "95713488",
    "reference": 55957902,
    "ratio": 1.710455263315626,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "groups": [
      "isolated"
    ],
    "tested": 1,
    "marks": {
      "5": [
        "13/2",
        {
          "2": "7/2",
          "3": "2",
          "5": "-1",
          "7": "5/2"
        },
        "3",
        "11",
        "0"
      ]
    }
  },
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 364,
    "min_even_slope": "16/3",
    "path": "202135661/3",
    "mixed_min": "202135661/3",
    "reference": 55957902,
    "ratio": 1.2040936357239889,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      3,
      5,
      7
    ],
    "groups": [
      "isolated"
    ],
    "tested": 1,
    "marks": {
      "5": [
        "13/2",
        {
          "1": "5",
          "2": "7/2",
          "3": "2",
          "5": "-1",
          "7": "5/2"
        },
        "3",
        "11",
        "0"
      ]
    }
  },
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 712,
    "min_even_slope": "1",
    "path": "594516650/9",
    "mixed_min": "594516650/9",
    "reference": 55957902,
    "ratio": 1.1804839565921459,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      3,
      3,
      4,
      5,
      7
    ],
    "groups": [
      "isolated"
    ],
    "tested": 1,
    "marks": {
      "5": [
        "13/2",
        {
          "1": "5",
          "2": "7/2",
          "3": "2",
          "4": "1/2",
          "5": "-1",
          "7": "5/2"
        },
        "3",
        "11",
        "0"
      ]
    }
  }
]
```

### `path_all_replay_results.json` SHA-256 `65eb0177c75a9be9faa0f0c98f758c5847ac0f8b415da4256b928c0feffdec98`

```json
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "source": "path_base_results.json",
    "path": "1687675/21",
    "mixed": "1563320/21",
    "cycle_endpoint_states": 86,
    "min_even_slope": "32/21",
    "marks": 0
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      5,
      5,
      7
    ],
    "source": "path_base_results.json",
    "path": "104907",
    "mixed": "104907",
    "cycle_endpoint_states": 86,
    "min_even_slope": "36/25",
    "marks": 0
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      7,
      9
    ],
    "source": "path_base_results.json",
    "path": "982566000/7",
    "mixed": "982566000/7",
    "cycle_endpoint_states": 164,
    "min_even_slope": "20/7",
    "marks": 0
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      3,
      4,
      5,
      7
    ],
    "source": "path_base_results.json",
    "path": "870062193/10",
    "mixed": "870062193/10",
    "cycle_endpoint_states": 592,
    "min_even_slope": "18/5",
    "marks": 0
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      5,
      5,
      7
    ],
    "source": "path_base_results.json",
    "path": "2531090016/25",
    "mixed": "2531090016/25",
    "cycle_endpoint_states": 442,
    "min_even_slope": "64/25",
    "marks": 0
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      7,
      9
    ],
    "source": "path_base_results.json",
    "path": "1113574800/7",
    "mixed": "1113574800/7",
    "cycle_endpoint_states": 364,
    "min_even_slope": "20/7",
    "marks": 0
  },
  {
    "D": 13,
    "sp": [
      3,
      4,
      4,
      5,
      7
    ],
    "source": "path_base_results.json",
    "path": "607662484/5",
    "mixed": "607662484/5",
    "cycle_endpoint_states": 364,
    "min_even_slope": "18/5",
    "marks": 0
  },
  {
    "D": 15,
    "sp": [
      2,
      2,
      9,
      11
    ],
    "source": "path_base_results.json",
    "path": "905975744100",
    "mixed": "905975744100",
    "cycle_endpoint_states": 242,
    "min_even_slope": "8/3",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      7,
      11
    ],
    "source": "path_base_results.json",
    "path": "5459610311147520/7",
    "mixed": "5459610311147520/7",
    "cycle_endpoint_states": 1080,
    "min_even_slope": "24/7",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      2,
      2,
      5,
      7,
      9
    ],
    "source": "path_base_results.json",
    "path": "4626247633920000",
    "mixed": "4626247633920000",
    "cycle_endpoint_states": 1080,
    "min_even_slope": "18",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      2,
      2,
      7,
      13
    ],
    "source": "path_base_results.json",
    "path": "7760705884259328",
    "mixed": "7760705884259328",
    "cycle_endpoint_states": 456,
    "min_even_slope": "18",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      2,
      3,
      8,
      11
    ],
    "source": "path_base_results.json",
    "path": "6243165494691840",
    "mixed": "6243165494691840",
    "cycle_endpoint_states": 988,
    "min_even_slope": "18",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      3,
      7,
      11
    ],
    "source": "path_base_results.json",
    "path": "3525998325949440/7",
    "mixed": "3525998325949440/7",
    "cycle_endpoint_states": 1190,
    "min_even_slope": "24/7",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      5,
      7,
      9
    ],
    "source": "path_base_results.json",
    "path": "5035863309840000",
    "mixed": "5035863309840000",
    "cycle_endpoint_states": 1896,
    "min_even_slope": "20/3",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      7,
      13
    ],
    "source": "path_base_results.json",
    "path": "8447851717761456",
    "mixed": "8447851717761456",
    "cycle_endpoint_states": 804,
    "min_even_slope": "20/3",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      4,
      5,
      6,
      9
    ],
    "source": "path_base_results.json",
    "path": "10939978914480000",
    "mixed": "10939978914480000",
    "cycle_endpoint_states": 1896,
    "min_even_slope": "18",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      3,
      8,
      11
    ],
    "source": "path_base_results.json",
    "path": "4032044381988480",
    "mixed": "4032044381988480",
    "cycle_endpoint_states": 804,
    "min_even_slope": "18",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      4,
      7,
      11
    ],
    "source": "path_base_results.json",
    "path": "10886564261791350/7",
    "mixed": "10886564261791350/7",
    "cycle_endpoint_states": 1296,
    "min_even_slope": "24/7",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      4,
      5,
      7,
      9
    ],
    "source": "path_base_results.json",
    "path": "12299764827487500/7",
    "mixed": "12299764827487500/7",
    "cycle_endpoint_states": 1296,
    "min_even_slope": "24/7",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      3,
      4,
      5,
      6,
      9
    ],
    "source": "path_base_results.json",
    "path": "17875469713805550",
    "mixed": "17875469713805550",
    "cycle_endpoint_states": 1296,
    "min_even_slope": "18",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      3,
      4,
      8,
      11
    ],
    "source": "path_base_results.json",
    "path": "13928937439329000",
    "mixed": "13928937439329000",
    "cycle_endpoint_states": 528,
    "min_even_slope": "18",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      2,
      3,
      5,
      13
    ],
    "source": "path_base_results.json",
    "path": "6282418770042480000",
    "mixed": "6282418770042480000",
    "cycle_endpoint_states": 1576,
    "min_even_slope": "20",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      3,
      5,
      13
    ],
    "source": "path_base_results.json",
    "path": "4129246850021748000",
    "mixed": "4129246850021748000",
    "cycle_endpoint_states": 2180,
    "min_even_slope": "20",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "source": "path_base_results.json",
    "path": "18402654366401356800",
    "mixed": "18402654366401356800",
    "cycle_endpoint_states": 3448,
    "min_even_slope": "20",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      3,
      4,
      5,
      13
    ],
    "source": "path_base_results.json",
    "path": "10918681574576737500",
    "mixed": "10918681574576737500",
    "cycle_endpoint_states": 3088,
    "min_even_slope": "21/2",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      3,
      3,
      5,
      13
    ],
    "source": "path_base_results.json",
    "path": "5501414270347905000",
    "mixed": "5501414270347905000",
    "cycle_endpoint_states": 1948,
    "min_even_slope": "20",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      3,
      4,
      7,
      10
    ],
    "source": "path_base_results.json",
    "path": "11365946064579520512",
    "mixed": "11365946064579520512",
    "cycle_endpoint_states": 3676,
    "min_even_slope": "20",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      5,
      5,
      13
    ],
    "source": "path_base_results.json",
    "path": "5386549576791190500",
    "mixed": "5386549576791190500",
    "cycle_endpoint_states": 1564,
    "min_even_slope": "24/5",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      5,
      9,
      11
    ],
    "source": "path_base_results.json",
    "path": "14803515679609572804/5",
    "mixed": "14803515679609572804/5",
    "cycle_endpoint_states": 1024,
    "min_even_slope": "112/55",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      9,
      15
    ],
    "source": "path_base_results.json",
    "path": "19749624680929251744",
    "mixed": "19749624680929251744",
    "cycle_endpoint_states": 398,
    "min_even_slope": "28/9",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      11,
      13
    ],
    "source": "path_base_results.json",
    "path": "164333458739366337600",
    "mixed": "164333458739366337600",
    "cycle_endpoint_states": 398,
    "min_even_slope": "20",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      3,
      4,
      5,
      13
    ],
    "source": "path_base_results.json",
    "path": "7176524384716658125",
    "mixed": "7176524384716658125",
    "cycle_endpoint_states": 2488,
    "min_even_slope": "21/2",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      4,
      4,
      7,
      10
    ],
    "source": "path_base_results.json",
    "path": "13126432275669283200",
    "mixed": "13126432275669283200",
    "cycle_endpoint_states": 2488,
    "min_even_slope": "225/16",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      10,
      13
    ],
    "source": "path_base_results.json",
    "path": "31306017383719375500",
    "mixed": "31306017383719375500",
    "cycle_endpoint_states": 656,
    "min_even_slope": "24/5",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      4,
      5,
      7,
      11
    ],
    "source": "path_base_results.json",
    "path": "274081560508278289008/35",
    "mixed": "274081560508278289008/35",
    "cycle_endpoint_states": 1648,
    "min_even_slope": "24/5",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      4,
      6,
      7,
      10
    ],
    "source": "path_base_results.json",
    "path": "40854090100333045536",
    "mixed": "40854090100333045536",
    "cycle_endpoint_states": 1648,
    "min_even_slope": "21/2",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      3,
      3,
      3,
      4,
      7,
      10
    ],
    "source": "path_base_results.json",
    "path": "45428704177871848960/3",
    "mixed": "45428704177871848960/3",
    "cycle_endpoint_states": 1300,
    "min_even_slope": "20",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      3,
      4,
      4,
      5,
      13
    ],
    "source": "path_base_results.json",
    "path": "87143510385845134375/4",
    "mixed": "87143510385845134375/4",
    "cycle_endpoint_states": 1024,
    "min_even_slope": "21/2",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      3,
      4,
      5,
      7,
      10
    ],
    "source": "path_base_results.json",
    "path": "51107292200105830080",
    "mixed": "51107292200105830080",
    "cycle_endpoint_states": 1648,
    "min_even_slope": "24/5",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      3,
      7,
      8,
      10
    ],
    "source": "path_base_results.json",
    "path": "49082077829187618600",
    "mixed": "49082077829187618600",
    "cycle_endpoint_states": 656,
    "min_even_slope": "27/8",
    "marks": 0
  },
  {
    "D": 20,
    "sp": [
      3,
      11,
      14
    ],
    "source": "path_base_results.json",
    "path": "26786277570192469477200/7",
    "mixed": "26786277570192469477200/7",
    "cycle_endpoint_states": 266,
    "min_even_slope": "17/7",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      7,
      17
    ],
    "source": "path_base_results.json",
    "path": "1865562951415156897921875000/7",
    "mixed": "1865562951415156897921875000/7",
    "cycle_endpoint_states": 2292,
    "min_even_slope": "30/7",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      2,
      3,
      3,
      7,
      17
    ],
    "source": "path_base_results.json",
    "path": "1215442528952299191070312500/7",
    "mixed": "1215442528952299191070312500/7",
    "cycle_endpoint_states": 2312,
    "min_even_slope": "30/7",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      2,
      5,
      11,
      13
    ],
    "source": "path_base_results.json",
    "path": "4893033921239122312500000000",
    "mixed": "4893033921239122312500000000",
    "cycle_endpoint_states": 1464,
    "min_even_slope": "24",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      2,
      9,
      19
    ],
    "source": "path_base_results.json",
    "path": "7072088534312458495781250000",
    "mixed": "7072088534312458495781250000",
    "cycle_endpoint_states": 554,
    "min_even_slope": "24",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      3,
      4,
      7,
      17
    ],
    "source": "path_base_results.json",
    "path": "1064359027972114777880859375/2",
    "mixed": "1064359027972114777880859375/2",
    "cycle_endpoint_states": 2352,
    "min_even_slope": "30/7",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      4,
      11,
      15
    ],
    "source": "path_base_results.json",
    "path": "8719692693774410003906250000",
    "mixed": "8719692693774410003906250000",
    "cycle_endpoint_states": 912,
    "min_even_slope": "24",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      3,
      4,
      11,
      14
    ],
    "source": "path_base_results.json",
    "path": "1470707681609732343750000000",
    "mixed": "1470707681609732343750000000",
    "cycle_endpoint_states": 912,
    "min_even_slope": "30/7",
    "marks": 0
  },
  {
    "D": 27,
    "sp": [
      2,
      4,
      5,
      7,
      19
    ],
    "source": "path_base_results.json",
    "path": "1331883845655193566097827616891837440",
    "mixed": "1331883845655193566097827616891837440",
    "cycle_endpoint_states": 3056,
    "min_even_slope": "28",
    "marks": 0
  },
  {
    "D": 29,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      7,
      23
    ],
    "source": "path_base_results.json",
    "path": "2590541663353054367692310596368083721600",
    "mixed": "2590541663353054367692310596368083721600",
    "cycle_endpoint_states": 3504,
    "min_even_slope": "30",
    "marks": 0
  },
  {
    "D": 29,
    "sp": [
      2,
      2,
      3,
      3,
      7,
      23
    ],
    "source": "path_base_results.json",
    "path": "1696187993862118931227108128574340532000",
    "mixed": "1696187993862118931227108128574340532000",
    "cycle_endpoint_states": 3434,
    "min_even_slope": "30",
    "marks": 0
  },
  {
    "D": 29,
    "sp": [
      2,
      3,
      4,
      7,
      23
    ],
    "source": "path_base_results.json",
    "path": "5176067928533162998748919516335582368575",
    "mixed": "5176067928533162998748919516335582368575",
    "cycle_endpoint_states": 3408,
    "min_even_slope": "30",
    "marks": 0
  },
  {
    "D": 29,
    "sp": [
      3,
      4,
      14,
      17
    ],
    "source": "path_base_results.json",
    "path": "34845600359828246387910729684099955172280",
    "mixed": "34845600359828246387910729684099955172280",
    "cycle_endpoint_states": 1296,
    "min_even_slope": "30",
    "marks": 0
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "source": "path_marked_results.json",
    "path": "97349616",
    "mixed": "95713488",
    "cycle_endpoint_states": 164,
    "min_even_slope": "16/3",
    "marks": 1
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      3,
      5,
      7
    ],
    "source": "path_marked_results.json",
    "path": "202135661/3",
    "mixed": "202135661/3",
    "cycle_endpoint_states": 364,
    "min_even_slope": "16/3",
    "marks": 1
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      3,
      4,
      5,
      7
    ],
    "source": "path_marked_results.json",
    "path": "594516650/9",
    "mixed": "594516650/9",
    "cycle_endpoint_states": 712,
    "min_even_slope": "1",
    "marks": 1
  }
]
```

### `path_conditional.py` SHA-256 `31b3c35a3229c4065ecf191f0ad36b57f5820ae39da545d67d2e0ed4b8efb748`

```python
import itertools,math,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated');A=json.loads((p/'hall_results.json').read_text());out=[]

def solve(D,sp,marks=None):
 h=list(sp)+[1]*(D-5-len(sp));V0=sorted(set(h));strong={1};d=D-7;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 for H in V0:
  if math.gcd(H,D)>1:continue
  oth=h[:];oth.remove(H);g={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in g.items()):strong.add(H)
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 marks=marks or {};roles=[(i,0) for i in h]
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);O=roles.count((1,0));special=[v for v in roles if v[0]!=1]
 def affine(v,k):
  i,t=v
  if t:return marks[i][0],marks[i][1][k]
  return F(D,1 if i in strong else i),base(i,k)
 S={(i,k):affine(i,k[0])[1] for i in V for k in V if i!=k or cnt[V.index(i)]>1};C={(i,k):sum(affine(i,k[0])) for i,k in S};L={v:F(D,math.gcd(D,v[0])) for v in V}
 if min(S.values())<=0:return {'reason':'nonpositive-slope','strong':sorted(strong)}
 mc=F(10**20);ct=0
 for m in range(1,len(special)+1):
  for q in set(itertools.permutations(special,m)):
   for bits in itertools.product((0,1),repeat=m):
    seq=tuple(v for k,b in zip(q,bits) for v in ((k,(1,0)) if b else (k,)));r=sum(bits)
    if len(seq)<2 or r>O:continue
    z=math.prod(S[i,k] for i,k in zip(seq,seq[1:]+seq[:1]));ct+=1
    if len(seq)%2 and 0<r<O:z*=D-1
    elif len(seq)%2:continue
    if z<1:return {'reason':'even-cycle','cycle':seq,'slope':str(z),'strong':sorted(strong)}
    mc=min(mc,z)
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 def sub(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def path(rem,last,b):
  if not any(rem):return L[last] if last is not None else F(1)
  if b==0:return None
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=sub(rem,i);p=path(q,v,b);z.append(p*(C[last,v] if last is not None else 1))
   if last is not None and b>1:z.append(L[last]*path(q,v,b-1))
  return min(z)
 weak=[v for v in special if v[0] not in strong];cycle_options={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   use=tuple(cyc.count(v) for v in V);z=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1)
   old=cycle_options.get(use);cycle_options[use]=z if old is None else min(z,old)
 @functools.lru_cache(None)
 def mixed(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[path(rem,None,b)]
  if b>1:
   for use,z in cycle_options.items():
    if all(x>=y for x,y in zip(rem,use)):
     q=tuple(x-y for x,y in zip(rem,use));r=mixed(q,b-1)
     if r is not None:vals.append(z*r)
  else:
   if rem in cycle_options:vals.append(cycle_options[rem])
  return min(vals)
 z=path(cnt,None,blocks);v=mixed(cnt,blocks)
 return {'strong':sorted(strong),'blocks':blocks,'even_cycles':ct,'min_even_slope':str(mc),'path':str(z),'mixed_min':str(v),'reference':ref,'ratio':float(v/ref),'passed':v>ref}

if __name__=='__main__':
 for z in A:
  if not z['miss']:continue
  r=solve(z['D'],z['sp']);r.update(D=z['D'],sp=z['sp'],groups=z['groups']);out.append(r);print(r,flush=True)
 (p/'path_conditional_results.json').write_text(json.dumps(out,indent=2))

```

### `path_conditional_marked.py` SHA-256 `a74c7e82080c6e886d67bbb34266204c010116891f2230aad6396927c937fd04`

```python
import math,itertools,functools,json,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,'math-radio-seven-slack-isolated');from path_fast import solve
p=Path('math-radio-seven-slack-isolated');A=json.loads((p/'path_conditional_results.json').read_text());out=[]
for r in A:
 if r.get('passed'):continue
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));strong=set(r['strong'])
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 J={}
 for j in range(2,D):
  de={k:(-j*k)%D-(D-k) for k in V};pos={k:v for k,v in de.items() if v>0};rej=[]
  for i in V:
   if de[i]>0 or any(-de[i]*base(i,k)<v for k,v in pos.items() if k!=i or h.count(i)>1):rej.append(i)
  if len(rej)==1 and de[rej[0]]>0 and rej[0] not in strong:J.setdefault(rej[0],[]).append((j,de))
 opts={}
 for i,L in J.items():
  Q=[('strict',F(D,i),{k:base(i,k) for k in V})]+[(str(j),F(D,de[i]),{k:F(-de[k],de[i]) for k in V}) for j,de in L];C={}
  for u,v in itertools.combinations(Q,2):
   if h.count(i)>1 and u[0]!='strict':continue
   theta={F(0),F(1,4),F(1,3),F(1,2),F(2,3),F(3,4),F(1)}
   for k in V:
    if u[2][k]!=v[2][k]:
     t=(1-v[2][k])/(u[2][k]-v[2][k]);
     if 0<=t<=1:theta.add(t)
   for t in theta:
    a=t*u[1]+(1-t)*v[1];c={k:t*u[2][k]+(1-t)*v[2][k] for k in V}
    if all(z>0 for k,z in c.items() if k!=i or h.count(i)>1):
     if a==Q[0][1] and c==Q[0][2]:continue
     C[(a,tuple(c.items()))]=(a,c,u[0],v[0],str(t))
  opts[i]=sorted(C.values(),key=lambda z:(z[0],min(q for k,q in z[1].items() if k!=i or h.count(i)>1)),reverse=True)
 # Try one mark, then small combinations; stop on rigorously passing witness.
 best=None;marks0=None;tested=0
 for m in range(1,len(opts)+1):
  if best and best.get('passed') or tested>=1200:break
  for I in itertools.combinations(opts,m):
   if best and best.get('passed') or tested>=1200:break
   for comb in itertools.product(*(opts[i] for i in I)):
    marks={i:(x[0],x[1]) for i,x in zip(I,comb)};z=solve(D,sp,marks);tested+=1
    if z.get('ratio',0)>(best or {}).get('ratio',0):best=z;marks0={i:x for i,x in zip(I,comb)}
    if z.get('passed') or tested>=1200:break
 if best:
  best.update(D=D,sp=sp,groups=r['groups'],tested=tested,marks={str(i):[str(x[0]),{str(k):str(v) for k,v in x[1].items()},x[2],x[3],x[4]] for i,x in marks0.items()})
 else:best={'D':D,'sp':sp,'groups':r['groups'],'tested':tested,'no_paid_mark':True,'class_options':{str(i):len(v) for i,v in opts.items()}}
 out.append(best);print(best,flush=True)
 (p/'path_conditional_marked_results.json').write_text(json.dumps(out,indent=2))

```

### `highpair_general.py` SHA-256 `372561a727b022e3ad7d22dfa13bf4b3fd79b27791a44337637d83a16e950853`

```python
import math,itertools,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated');A=json.loads((p/'path_conditional_results.json').read_text());M={(x['D'],tuple(x['sp'])):x for x in json.loads((p/'path_conditional_marked_results.json').read_text())};out=[]
for r in A:
 D,sp=r['D'],r['sp'];key=(D,tuple(sp))
 if M[key].get('passed'):continue
 h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));cnt=tuple(h.count(v) for v in V);strong=set(r['strong']);O=h.count(1);d=D-7;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 def sl(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 def c(i,k):return F(D,math.gcd(D,i)) if k is None else sl(i,k)+F(D,1 if i in strong else i)
 bad=set();long=[];ct=0
 for n in range(1,len(sp)+1):
  for q in set(itertools.permutations(sp,n)):
   for bits in itertools.product((0,1),repeat=n):
    seq=tuple(v for k,b in zip(q,bits) for v in ((k,1) if b else (k,)));o=sum(bits)
    if len(seq)<2 or o>O:continue
    z=math.prod(sl(i,k) for i,k in zip(seq,seq[1:]+seq[:1]));ct+=1
    if len(seq)%2 and 0<o<O:z*=D-1
    elif len(seq)%2:continue
    if z<1:
     if len(seq)==2:bad.add(tuple(sorted(seq)))
     else:long.append((seq,str(z)))
 if long:out.append(dict(D=D,sp=sp,long_cycle=long[0],bad_pairs=sorted(bad)));continue
 if any(all(h.count(v)>=list(a+b).count(v) for v in a+b) for a,b in itertools.combinations_with_replacement(sorted(bad),2)):out.append(dict(D=D,sp=sp,disjoint_bad_pairs=sorted(bad)));continue
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 @functools.lru_cache(None)
 def dp(rem,last,b):
  if not any(rem):return c(last,None) if last is not None else F(1)
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z.append(dp(q,v,b)*(c(last,v) if last is not None else 1))
   if last is not None and b>1:z.append(c(last,None)*dp(q,v,b-1))
  return min(z)
 weak=[k for k in sp if k not in strong];cycopts={}
 for n in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,n)):
   if n==2 and tuple(sorted(cyc)) in bad:continue
   use=tuple(cyc.count(v) for v in V);z=math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);cycopts[use]=min(cycopts.get(use,z),z)
 @functools.lru_cache(None)
 def mix(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[dp(rem,None,b)]
  for use,z in cycopts.items():
   if all(x>=y for x,y in zip(rem,use)):
    q=tuple(x-y for x,y in zip(rem,use));v=mix(q,b-1)
    if v is not None:vals.append(z*v)
  return min(vals)
 no=mix(cnt,blocks);P=[]
 for i,k in sorted(bad):
  rem=list(cnt);rem[V.index(i)]-=1;rem[V.index(k)]-=1
  factor=max(2,math.ceil(F(2*D-k,i)))+max(2,math.ceil(F(2*D-i,k)))-1
  z=factor*mix(tuple(rem),blocks);P.append((i,k,factor,str(z)))
 v=min([no,*[F(q[-1]) for q in P]]);out.append(dict(D=D,sp=sp,blocks=blocks,checked_cycles=ct,bad_pairs=P,no_bad_pair=str(no),reference=ref,ratio=float(v/ref),passed=v>ref));print(out[-1],flush=True)
(p/'highpair_general_results.json').write_text(json.dumps(out,indent=2))

```

### `highpair_replay.py` SHA-256 `9946bd0faddb24618bc37f6675e91c7b21c547e9b8a7a808af51c32e6bcf9433`

```python
import math,itertools,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated');A=json.loads((p/'highpair_general_results.json').read_text());base={(x['D'],tuple(x['sp'])):x for x in json.loads((p/'path_conditional_results.json').read_text())};out=[]
for r in A:
 if not r.get('passed'):continue
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));cnt=tuple(h.count(i) for i in V);n=len(V);strong=set(base[D,tuple(sp)]['strong']);blocks=r['blocks'];bad={tuple(sorted((i,k))) for i,k,_,__ in r['bad_pairs']}
 def sl(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 C={(i,k):sl(V[i],V[k])+F(D,1 if V[i] in strong else V[i]) for i in range(n) for k in range(n) if i!=k or cnt[i]>1};L=[F(D,math.gcd(D,v)) for v in V]
 def sub(q,i):return q[:i]+(q[i]-1,)+q[i+1:]
 @functools.lru_cache(None)
 def chain(q,last):
  if sum(q)==1:return F(1)
  z=sub(q,last);return min(chain(z,i)*C[i,last] for i in range(n) if z[i])
 @functools.lru_cache(None)
 def one(q):return min(chain(q,i)*L[i] for i in range(n) if q[i]) if any(q) else F(1)
 @functools.lru_cache(None)
 def split(q,b):
  if b==1 or not any(q):return one(q)
  return min(one(t)*split(tuple(x-y for x,y in zip(q,t)),b-1) for t in itertools.product(*(range(v+1) for v in q)))
 # Exact independent count-cycle DP, every even length/ordinary multiplicity.
 ct=0;minsl=None;seen_bad=set()
 for first in range(n):
  @functools.lru_cache(None)
  def cyc(q,last):
   if sum(q)==1:return F(1) if q[first] and last==first else None
   z=sub(q,last);a=[v*sl(V[i],V[last]) for i in range(n) if z[i] and (v:=cyc(z,i)) is not None];return min(a) if a else None
  for q in itertools.product(*(range(x+1) for x in cnt)):
   if not q[first] or sum(q)<2 or sum(q)%2:continue
   for last in range(n):
    if not q[last]:continue
    v=cyc(q,last)
    if v is None:continue
    v*=sl(V[last],V[first]);ct+=1
    if v<1:assert sum(q)==2 and tuple(sorted((V[first],V[last]))) in bad;seen_bad.add(tuple(sorted((V[first],V[last]))))
    else:minsl=v if minsl is None else min(minsl,v)
 assert seen_bad==bad
 weak=[V.index(v) for v in sp if v not in strong];opts={}
 for m in range(2,len(weak)+1):
  for q in set(itertools.permutations(weak,m)):
   if m==2 and tuple(sorted(V[i] for i in q)) in bad:continue
   use=tuple(q.count(i) for i in range(n));v=math.prod(C[i,k] for i,k in zip(q,q[1:]+q[:1]))+(-1)**(m-1);opts[use]=min(opts.get(use,v),v)
 @functools.lru_cache(None)
 def mix(q,b):
  if not any(q):return F(1)
  if b==0:return None
  z=[split(q,b)]
  for use,v in opts.items():
   if all(x>=y for x,y in zip(q,use)):
    t=mix(tuple(x-y for x,y in zip(q,use)),b-1)
    if t is not None:z.append(v*t)
  return min(z)
 no=mix(cnt,blocks);assert no==F(r['no_bad_pair']);B=[]
 for i,k,f,v in r['bad_pairs']:
  q=sub(sub(cnt,V.index(i)),V.index(k));x=f*mix(q,blocks);assert x==F(v);B.append(str(x))
 assert min(no,*map(F,B))>r['reference'];out.append(dict(D=D,sp=sp,no_bad=str(no),bad_bounds=B,even_cycle_endpoint_states=ct,min_nonbad_slope=str(minsl)))
print(json.dumps(out,indent=2))

```

### `highpair_general_results.json` SHA-256 `15ba1f6211cdbcb4415ac10017a997fb04cf4a37331b1b08670fcbd38e47462f`

```json
[
  {
    "D": 10,
    "sp": [
      2,
      2,
      7,
      8
    ],
    "blocks": 2,
    "checked_cycles": 132,
    "bad_pairs": [
      [
        7,
        8,
        3,
        "1350"
      ]
    ],
    "no_bad_pair": "8775/7",
    "reference": 2400,
    "ratio": 0.5223214285714286,
    "passed": false
  },
  {
    "D": 12,
    "sp": [
      9,
      10
    ],
    "blocks": 2,
    "checked_cycles": 10,
    "bad_pairs": [
      [
        9,
        10,
        3,
        "5256144"
      ]
    ],
    "no_bad_pair": "4088112",
    "reference": 1428840,
    "ratio": 2.86114050558495,
    "passed": true
  },
  {
    "D": 14,
    "sp": [
      9,
      12
    ],
    "blocks": 2,
    "checked_cycles": 10,
    "bad_pairs": [
      [
        9,
        12,
        3,
        "8437157316"
      ]
    ],
    "no_bad_pair": "7916345136",
    "reference": 2015264160,
    "ratio": 3.9281922901859176,
    "passed": true
  },
  {
    "D": 14,
    "sp": [
      10,
      11
    ],
    "blocks": 2,
    "checked_cycles": 10,
    "bad_pairs": [
      [
        10,
        11,
        3,
        "8437157316"
      ]
    ],
    "no_bad_pair": "430295023116/55",
    "reference": 2015264160,
    "ratio": 3.8821441030521595,
    "passed": true
  }
]
```

### `highpair_replay_log.json` SHA-256 `2e1525c916b0f7b47fc5a0383cdcd2234e426880a14891793bb6d1271d1c5ba1`

```json
[
  {
    "D": 12,
    "sp": [
      9,
      10
    ],
    "no_bad": "4088112",
    "bad_bounds": [
      "5256144"
    ],
    "even_cycle_endpoint_states": 34,
    "min_nonbad_slope": "11/5"
  },
  {
    "D": 14,
    "sp": [
      9,
      12
    ],
    "no_bad": "7916345136",
    "bad_bounds": [
      "8437157316"
    ],
    "even_cycle_endpoint_states": 48,
    "min_nonbad_slope": "13/6"
  },
  {
    "D": 14,
    "sp": [
      10,
      11
    ],
    "no_bad": "430295023116/55",
    "bad_bounds": [
      "8437157316"
    ],
    "even_cycle_endpoint_states": 48,
    "min_nonbad_slope": "39/11"
  }
]

```

### `graph_gate.py` SHA-256 `29cb545974ebc5f1ff8c520501dbd30bf4f315329099ebcf1c71ad43d1e4ce25`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def run(D,sp):
 d=D-7;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-5;seen=set()
 allh=sp+[1]*(N-len(sp));strong={1}
 for H in set(sp):
  if math.gcd(H,D)!=1:continue
  oth=allh[:];oth.remove(H);G={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in G.items()):strong.add(H)
 def sr(h,ks):return tuple((-k*pow(h,-1,D))%D for k in ks) if h in strong else None
 def tighten(ranges,h,ks,B):
  G=sr(h,ks)
  if G is None:return ranges
  if B<D:return None
  return [range(1,min(r.stop,(B-D-sum(v for j,v in enumerate(G) if j!=i))//G[i]+1)) for i,r in enumerate(ranges)]
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[]
  for B in range(1,limit+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   ranges=tighten(ranges,h,ks,B)
   if ranges is None:continue
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if h in strong and B<D+sum(w*v for w,v in zip(W,sr(h,ks))):continue
    if B*h<D+sum(w*(D-k) for w,k in zip(W,ks)) or (B*h+sum(w*k for w,k in zip(W,ks)))%D:continue
    x=(B*(D-h)+sum(w*(D-k) for w,k in zip(W,ks)))//D
    mask=sum(1<<(j-2) for j in range(2,D) if B*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>D*x)
    out.append((B,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  for B in range(1,10000):
   # find existence without repeated option lists
   cap=B*h-D;ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   ranges=tighten(ranges,h,ks,B)
   if ranges is None:continue
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if h in strong and B<D+sum(w*v for w,v in zip(W,sr(h,ks))):continue
    if B*h>=D+sum(w*(D-k) for w,k in zip(W,ks)) and (B*h+sum(w*k for w,k in zip(W,ks)))%D==0:return B
  raise AssertionError
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==6 else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   # Necessary continuous row-mask upper bounds; congruences and integer weights only further restrict.
   def row_upper(i,j):
    dh=(-j*h[i])%D-(D-h[i]);ds=[(-j*k)%D-(D-k) for k in ks[i]]
    def bound(co,intercept,slope):
     ratio=max([F(0),*(F(v,w) for v,w in zip(ds,co))]);base=sum(ds)-ratio*(intercept+sum(co));a=dh+ratio*slope
     return max(a*mins[i]+base,a*limits[i]+base)
    z=bound([D-k for k in ks[i]],D,h[i]);G=sr(h[i],ks[i]);return min(z,bound(G,D,1)) if G is not None else z
   if any(all(row_upper(i,j)<D for i in range(N)) for j in range(2,D)):
    S['continuous_gate_rejected']+=1;continue
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # Compress row alternatives for necessary positive-class feasibility; retain minimum diagonal
   # at fixed class mask and cycle weight. If a below-cap positive candidate occurs, rerun full rows.
   fullO=O;small=[]
   for i,oo in enumerate(O):
    best={}
    for q,W,m in oo:
     k=(m,W[cycidx[i]] if i in allc else 0)
     if k not in best or q<best[k][0]:best[k]=(q,W,m)
    small.append(list(best.values()))
   O=small
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     return
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   # The compressed row lists can only certify absence of a positive gate, not signed primitive survival.
   # Track any such candidate, then fully replay the exact row lists for that shape.
   before=S['positive_gate_matrices'];rec(0,0)
   if S['positive_gate_matrices']!=before:
    raise RuntimeError(('positive gate requires full row replay',D,sp,p,h))
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((10,[2,2,7,8]),):
  out.append(run(D,sp));open('math-radio-seven-slack-isolated/graph_gate_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `graph_replay_gate.py` SHA-256 `e0cb396285cee60baf9f5962f10b4fbfcb107091f00dd65cd24df83c3c6c6daf`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def run(D,sp):
 d=D-7;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-5;seen=set()
 allh=sp+[1]*(N-len(sp));strong={1}
 for H in set(sp):
  if math.gcd(H,D)!=1:continue
  oth=allh[:];oth.remove(H);G={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in G.items()):strong.add(H)
 def sr(h,ks):return tuple((-k*pow(h,-1,D))%D for k in ks) if h in strong else None
 def tighten(ranges,h,ks,B):
  G=sr(h,ks)
  if G is None:return ranges
  if B<D:return None
  return [range(1,min(r.stop,(B-D-sum(v for j,v in enumerate(G) if j!=i))//G[i]+1)) for i,r in enumerate(ranges)]
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[];cap=limit*h-D
  ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
  ranges=tighten(ranges,h,ks,limit)
  if ranges is None:return out
  if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,limit))
  for W in itertools.product(*ranges):
   lo=(D+sum(w*(D-k) for w,k in zip(W,ks))+h-1)//h
   if h in strong:lo=max(lo,D+sum(w*v for w,v in zip(W,sr(h,ks))))
   if ci>=0:lo=max(lo,W[ci]+1)
   g=math.gcd(h,D);v=-sum(w*k for w,k in zip(W,ks))
   if v%g:continue
   period=D//g;r=(v//g*pow(h//g,-1,period))%period;B=lo+(r-lo)%period
   for q in range(B,limit+1,period):
    X=q*(D-h)+sum(w*(D-k) for w,k in zip(W,ks));mask=sum(1<<(j-2) for j in range(2,D) if q*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>X)
    out.append((q,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  # weights all D, diagonal divisible by D, and >D when needed gives a finite feasible cap
  cap=1
  while not opts(h,ks,cap,ci):cap*=2
  return min(q for q,W,m in opts(h,ks,cap,ci))
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==6 else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   # Necessary continuous row-mask upper bounds; congruences and integer weights only further restrict.
   def row_upper(i,j):
    dh=(-j*h[i])%D-(D-h[i]);ds=[(-j*k)%D-(D-k) for k in ks[i]]
    def bound(co,intercept,slope):
     ratio=max([F(0),*(F(v,w) for v,w in zip(ds,co))]);base=sum(ds)-ratio*(intercept+sum(co));a=dh+ratio*slope
     return max(a*mins[i]+base,a*limits[i]+base)
    z=bound([D-k for k in ks[i]],D,h[i]);G=sr(h[i],ks[i]);return min(z,bound(G,D,1)) if G is not None else z
   if any(all(row_upper(i,j)<D for i in range(N)) for j in range(2,D)):
    S['continuous_gate_rejected']+=1;continue
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # Compress row alternatives for necessary positive-class feasibility; retain minimum diagonal
   # at fixed class mask and cycle weight. If a below-cap positive candidate occurs, rerun full rows.
   fullO=O;small=[]
   for i,oo in enumerate(O):
    best={}
    for q,W,m in oo:
     k=(m,W[cycidx[i]] if i in allc else 0)
     if k not in best or q<best[k][0]:best[k]=(q,W,m)
    small.append(list(best.values()))
   O=small
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     return
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   # The compressed row lists can only certify absence of a positive gate, not signed primitive survival.
   # Track any such candidate, then fully replay the exact row lists for that shape.
   before=S['positive_gate_matrices'];rec(0,0)
   if S['positive_gate_matrices']!=before:
    raise RuntimeError(('positive gate requires full row replay',D,sp,p,h))
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((10,[2,2,7,8]),):
  out.append(run(D,sp));open('math-radio-seven-slack-isolated/graph_replay_gate_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `graph_gate_results.json` SHA-256 `26810f933a8565d0cf97972a1ad6e0982fee391a7fedee1264af4a9baa998498`

```json
[
  {
    "D": 10,
    "sp": [
      2,
      2,
      7,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 64,
      "continuous_gate_rejected": 42,
      "shape_rows_processed": 22
    },
    "found": []
  }
]
```

### `graph_replay_gate_results.json` SHA-256 `26810f933a8565d0cf97972a1ad6e0982fee391a7fedee1264af4a9baa998498`

```json
[
  {
    "D": 10,
    "sp": [
      2,
      2,
      7,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 64,
      "continuous_gate_rejected": 42,
      "shape_rows_processed": 22
    },
    "found": []
  }
]
```

### Compact exact Hall certificates

[D,sp,certificates,miss], certificate [S mask,j,negative shift mask,allowed count].

```json
[10,[2,2,7,8],[],[[12,[7,8]]]]
[11,[2,2,3,3,5,7],[[48,3,0,6]],[]]
[11,[2,2,5,5,7],[[20,4,0,6],[24,4,0,6],[28,4,0,6]],[]]
[12,[9,10],[],[[3,[9,10]]]]
[13,[2,2,2,2,3,3,5,7],[],[]]
[13,[2,2,2,2,7,9],[[48,3,32,8]],[]]
[13,[2,2,2,3,4,5,7],[],[]]
[13,[2,2,3,3,3,5,7],[],[]]
[13,[2,2,3,5,5,7],[],[]]
[13,[2,2,3,7,9],[[24,3,16,8]],[]]
[13,[2,3,3,4,5,7],[],[]]
[13,[3,4,4,5,7],[],[]]
[14,[9,12],[],[[3,[9,12]]]]
[14,[10,11],[],[[3,[10,11]]]]
[15,[2,2,9,11],[[12,5,0,10]],[]]
[17,[2,2,2,2,3,7,11],[[96,4,0,12]],[]]
[17,[2,2,2,2,5,7,9],[],[]]
[17,[2,2,2,2,7,13],[[48,4,32,12]],[]]
[17,[2,2,2,3,8,11],[[48,3,0,12]],[]]
[17,[2,2,3,3,7,11],[[48,4,0,12]],[]]
[17,[2,2,3,5,7,9],[],[]]
[17,[2,2,3,7,13],[[24,4,16,12]],[]]
[17,[2,2,4,5,6,9],[],[]]
[17,[2,3,3,8,11],[[24,3,0,12]],[]]
[17,[2,3,4,7,11],[[24,4,0,12]],[]]
[17,[2,4,5,7,9],[],[]]
[17,[3,4,5,6,9],[],[]]
[17,[3,4,8,11],[[12,3,0,12]],[]]
[19,[2,2,2,2,2,2,3,5,13],[],[]]
[19,[2,2,2,2,3,3,5,13],[],[]]
[19,[2,2,2,2,3,4,7,10],[],[]]
[19,[2,2,2,3,4,5,13],[],[]]
[19,[2,2,3,3,3,5,13],[],[]]
[19,[2,2,3,3,4,7,10],[],[]]
[19,[2,2,3,5,5,13],[],[]]
[19,[2,2,5,9,11],[[24,3,0,14]],[]]
[19,[2,2,9,15],[[12,5,0,14]],[]]
[19,[2,2,11,13],[[12,3,8,14]],[]]
[19,[2,3,3,4,5,13],[],[]]
[19,[2,3,4,4,7,10],[],[]]
[19,[2,3,10,13],[[12,3,8,14]],[]]
[19,[2,4,5,7,11],[],[]]
[19,[2,4,6,7,10],[],[]]
[19,[3,3,3,4,7,10],[],[]]
[19,[3,4,4,5,13],[],[]]
[19,[3,4,5,7,10],[],[]]
[19,[3,7,8,10],[],[]]
[20,[3,11,14],[[6,3,4,15]],[]]
[23,[2,2,2,2,3,7,17],[[96,5,0,18]],[]]
[23,[2,2,3,3,7,17],[[48,5,0,18]],[]]
[23,[2,2,5,11,13],[[24,3,0,18]],[]]
[23,[2,2,9,19],[[12,6,0,18]],[]]
[23,[2,3,4,7,17],[[24,5,0,18]],[]]
[23,[2,4,11,15],[[12,3,0,18]],[]]
[23,[3,4,11,14],[[12,3,0,18]],[]]
[27,[2,4,5,7,19],[],[]]
[29,[2,2,2,2,3,7,23],[[96,5,0,24]],[]]
[29,[2,2,3,3,7,23],[[48,5,0,24]],[]]
[29,[2,3,4,7,23],[[24,5,0,24]],[]]
[29,[3,4,14,17],[[12,3,0,24]],[]]
```

## Next falsifiable question

Can the same support-aware Hall matching plus exact weighted path/high-pair/graph gates close all338 remaining tiny, inverse and parametric residual lists? Required: independently replay every unresolved Hall mask and every weighted case, including genuine relaxed-bound failures. Next executable action: finish pair support replay and graph checks currently running, then combine disjoint residual inventories.
