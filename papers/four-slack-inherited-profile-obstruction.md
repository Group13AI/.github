# Slack-four inherited carry levels: exact weighted functional obstruction

**Group 13 research grid.** Scope D=d+4=s+2, s=D−2, H=Σh<2D; primitive balanced integral residual x=A f, f=1−h/D, augmented cyclic quotient, positive dual and nonnegative integer relation atom columns supported on at most two rows. The four inherited H levels 2D−4,…,2D−1 are excluded from strict improvement over prior minimum-denominator sparse reference. The new slack-four top H=2D profiles are not covered. No private or live target data.

## 1. Generalized ordinary-run extension

At same D the previous slack-three model has D−1 vertices. All local signed-class, strict matching, affine bounds, rank budget and cycle reduction arguments depend on roles and primitive lattice-box hypotheses, not on ordinary multiplicity. For H=2D−1 (old top slack-three) and H=2D−2 (old top slack-two), the earlier proofs give one/two-path arithmetic products or bare weak cycle times path remainder, except their explicitly finite tiny cases. At D≥8 there is at least one ordinary O: nonordinary count ≤5 and support D−2≥6. Insert one O in a path's O run to multiply the lower arithmetic product by Q=2D−1 exactly. In pure-weak-cycle case the path remainder includes all O and cycle factor unchanged. This is an arithmetic lower comparison in previous support, not a feasible graph construction.

Let R(D,d) denote D times previous explicit optimized sparse reference as in prior theorem. R_old=R(D,D−3) and R_new≤ its parameter1 R1=`D(D−4)(D−3)^2(2D−9)^(D−6)`. Because old a,u≥1, R_old≥`D(D−3)(D−2)^3(2D−7)^(D−6)`. Therefore

`R_old/(Q R1) ≥ [(D−2)^3/((D−4)(D−3)(2D−1))] [(2D−7)/(2D−9)]^(D−6)>1`

by the degree-one binomial bound: polynomial numerator difference `3D³−23D²+19D+60 =3t³+40t²+138t+95`, t=D−7≥0. Every earlier arithmetic product exceeded R_old; hence current product >R_old/Q>R_new. This excludes all inherited extra3, double2, extra4, extra2+3, triple2, family (4,D−2), family (6,D−3), and isolated profile path/cycle comparisons at D≥8, including previous D10/13 extra4 tail arithmetic and D8 extra2+3 compensated path result. The earlier small-double2 symbolic correction is accounted for. Old tiny full-graph cases at D7 instead handled below, and D6 support4 excluded by earlier exact small-modulus LP theorem (d=2).

## 2. Lowest two inherited levels and hard cycles

At H=2D−4 complementary pair and H=2D−3 extra2 profiles, earlier HIGH matching/row/rewire arguments and arithmetic comparisons remain unchanged apart from one fewer O. Normalized motif bound after signed correction is at least1/4 exactly as in previous lower-H theorem; the current denominator prefactor `(1−4/D)(1−3/D)^2` is even smaller, so pays prior signed correction factors. The ordinary exponent compression is unchanged, and common exponential becomes `[1+8/(2D−9)]^(D−6)`. At D21 its degree-two binomial lower exceeds4 and is nondecreasing thereafter. All D≥21 excluded. Finite exact path DP with ordinary counts reduced and new reference for D8…21 (28 cases) min ratio12.12244898. Odd a1 and odd double2 retained cyclic product signatures (seven D9…21 each) min17.4754346 and14.6999244. Even hard mixed prefix/tail recurrence through D100 (516 profiles,428,718 states, four independent direct small checks) min17.77795918. No exact comparison misses. These reruns do not incorrectly presume hard cyclic graphs reducible to paths.

## 3. D7 all inherited profiles independently exhausted

At D7 support5, enumerate all inherited carry partitions at H10,11,12,13; 3,3,7,9 respectively, 22 total (explicit lists in sources). Prior strict-witness matching proofs depend only on h role profile, not ordinary multiplicity, so apply including tiny overlap cases. All h unit mod7, hence total component/leaf rank defect budget≤2. Full exact canonical functional shape enumeration with row strict/congruence necessary conditions, 2cycle incomparable atom orientation, odd-cycle product bounds and even length≥4 factor `(1−1/L)` with L>1 checked, gives 13,470 canonical shape/profile combinations,259 below coarse determinant reference. Both independent diagonal-first and weight-first congruence row algorithms agree; no full below-reference matrix survives even positive fractional class gate. Full exact cyclic-quotient and signed primitive fallback included but unused. Thus all 22 inherited profiles excluded, including no-ordinary path cases. This completes four inherited levels, leaving only genuinely new top slack-four enumeration families.

## Appendix: complete exact source and receipts

### `math-radio-two-slack-tiny/common.py`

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

### `math-radio-high-odd-double-compress/probe.py`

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

def score(s,h,children):
 H={'O':s,'B':1-2*s,'E':2*s};M=F(1)
 for i,k in enumerate(h):
  child=[h[j] for j in children[i]]
  if k=='O':z=1+sum(1-H[k] for k in child)
  elif k=='B':z=1+sum(F(1,2)+s/2 if k=='O' else s for k in child)
  else:z=(F(1,2) if 'E' in child else F(1))+sum((1-H[k])/2 for k in child)
  M*=z
 return M*F(2)**(1-h.count('O'))

if __name__=='__main__':
 best=None;cnt=0;shapes=0;mins=[]
 for n in range(4,13):
  for p in set(graphs(n)):
   ch=[[] for _ in p]
   for j,i in enumerate(p):
    if i>=0:ch[i].append(j)
   shapes+=1
   for b in range(n):
    for e1,e2 in itertools.combinations([i for i in range(n) if i!=b],2):
     h=['O']*n;h[b]='B';h[e1]=h[e2]='E'
     if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
     cnt+=1
     for s in (F(0),F(1,20)):
      v=score(s,h,ch)
      if best is None or v<best:best=v;mins=[]
      if v==best and len(mins)<8:mins.append((p,h,s,v))
 print(shapes,cnt,best,float(best));print(*mins,sep='\n')

```

### `math-radio-four-slack-low/finite.py`

```python
import math,functools,json
from fractions import Fraction as F

def ref(D):
 d=D-4;return D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

def path(D,h,extra):
 vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
 def c(H,k):
  if not k:return D//math.gcd(H,D)
  if not extra or H!=2:return D+(-k*pow(H,-1,D))%D
  if D%2==0:return 3*D//2-k
  return D-k//2 if k%2==0 else (3*D-k)//2
 @functools.lru_cache(None)
 def f(rem,last,b):
  if not any(rem):return c(last,0)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if not last else b)*(c(last,v) if last else 1)
   if last and b==1:z=min(z,c(last,0)*f(q,v,2))
   best=z if best is None else min(z,best)
  return best
 return f(cnt,0,0)
rows=[]
for D in range(8,22):
 R=ref(D)
 for kind in (0,1):
  z,a=min((path(D,[a,D-a]+([2] if kind else [])+[1]*(D-4-kind),kind),a) for a in range(1,D//2+1) if math.gcd(a,D)==1)
  assert z>R,(D,kind,z,R)
  rows.append({'D':D,'kind':kind,'a':a,'minimum':z,'ref':R,'ratio':z/R})
print(json.dumps(rows,indent=2))

```

### `math-radio-four-slack-low/odd_a1.py`

```python
import math,itertools,json,sys
from collections import Counter
import sys;sys.path.insert(0,'math-radio-high-odd-double-compress');from probe import graphs

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def terms(h,ch):
 out=[]
 for k,cc in zip(h,ch):
  co=Counter(h[j] for j in cc);o,e,b=co['O'],co['E'],co['B']
  if k=='O':z=(2+2*(o+e),-2*o-4*e+2*b)
  elif k=='B':z=(2+2*b,2*o+4*e-2*b)
  else:z=((1 if b else 2)+o+e,-o-2*e+b)
  out.append(z)
 return out
M=set();S=0
for n in range(3,11):
 for p in set(graphs(n)):
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cs=cycles(p);ci={i for c in cs for i in c}
  for b,e in itertools.permutations(range(n),2):
   h=['O']*n;h[b]='B';h[e]='E'
   if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
   a=terms(h,ch);M.add((n-2,tuple(sorted(a[i] for i in range(n) if i not in ci)),tuple(sorted(tuple(sorted(a[i] for i in c)) for c in cs))));S+=1
rows=[];fails=[]
for D in range(9,22,2):
 d=D-4;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-4:continue
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-4-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'marked':S,'cost_signatures':len(M),'fails':fails,'rows':rows},indent=2))

```

### `math-radio-four-slack-low/odd_double.py`

```python
import math,itertools,json,sys
import sys;sys.path.insert(0,'math-radio-high-odd-double-compress');from probe import graphs
from collections import Counter

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def terms(h,ch):
 out=[]
 for k,cc in zip(h,ch):
  co=Counter(h[j] for j in cc);o,e,b=co['O'],co['E'],co['B']
  if k=='O':z=(2+2*(o+e),-2*o-4*e+4*b)
  elif k=='B':z=(2+o,o+2*e)
  else:z=((1 if e else 2)+o+e,-o-2*e+2*b)
  out.append(z)
 return out
M=set();S=Counter()
for n in range(4,13):
 for p in set(graphs(n)):
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cs=cycles(p);ci={i for c in cs for i in c}
  for b in range(n):
   for es in itertools.combinations([i for i in range(n) if i!=b],2):
    h=['O']*n;h[b]='B';h[es[0]]=h[es[1]]='E'
    if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
    a=terms(h,ch);M.add((n-3,tuple(sorted(a[i] for i in range(n) if i not in ci)),tuple(sorted(tuple(sorted(a[i] for i in c)) for c in cs))))
    S['marked_motifs']+=1
S['cost_signatures']=len(M)
rows=[];fails=[]
for D in range(9,22,2):
 d=D-4;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-5:continue
  # Compressed diag integer and cycle cancellation negative safe.
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-5-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'stats':dict(S),'fails':fails,'rows':rows},indent=2))

```

### `math-radio-four-slack-low/even_mixed.py`

```python
import itertools,math,functools,json,sys,time
from collections import Counter

def C(D,h,t):return D if not t else D+(-t*pow(h,-1,D))%D

def ref(d):return min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

def mixed(D,a):
 vals=tuple(sorted({1,a,D-a}));cnt=tuple((D-5 if h==1 else 0)+(h==a)+(h==D-a) for h in vals)
 cost={(h,t):C(D,h,t) for h in vals for t in (*vals,0,2)}
 def take(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def prefix(rem,last):
  if not any(rem):return cost[last,2]
  return min(cost[last,v]*prefix(take(rem,i),v) for i,v in enumerate(vals) if rem[i])
 @functools.lru_cache(None)
 def tail(rem,last,split):
  if not any(rem):return cost[last,0]
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=take(rem,i);w=cost[last,v]*tail(q,v,split)
   if split:w=min(w,cost[last,0]*tail(q,v,False))
   best=w if best is None else min(best,w)
  return best
 best=None;states=0
 for pre in itertools.product(*(range(r+1) for r in cnt)):
  if not any(pre) or pre==cnt:continue
  rem=tuple(c-p for c,p in zip(cnt,pre))
  for i,k in enumerate(vals):
   if not pre[i]:continue
   P=prefix(take(pre,i),k)
   for j,t in enumerate(vals):
    if not rem[j]:continue
    E=(3*D-k-t)//2
    assert E*2==3*D-k-t
    T=tail(take(rem,j),t,True)
    # minus only for even cycle length; plus exact for odd
    sign=(-1)**sum(pre) # length = sum(pre)+1; + when odd
    z=(E*P+sign)*T
    if best is None or z<best[0]:best=(z,k,t,pre,sign)
    states+=1
 return best,states

def brute(D,a):
 h=[1]*(D-5)+[a,D-a];best=None;n=len(h)
 for seq in set(itertools.permutations(h)):
  for ic in range(1,n):
   k,t=seq[0],seq[ic];E=(3*D-k-t)//2
   P=math.prod(C(D,seq[i],seq[i+1] if i+1<ic else 2) for i in range(ic))
   for cut in range(ic+1,n+1):
    T=math.prod(C(D,seq[i],seq[i+1] if i+1<n and i+1!=cut else 0) for i in range(ic,n))
    z=(E*P+(-1)**ic)*T;best=z if best is None else min(best,z)
 return best

if __name__=='__main__':
 limit=int(sys.argv[1]) if len(sys.argv)>1 else 100
 S=Counter();closest=None;rows=[]
 for D in range(8,limit+1,2):
  low=None
  for a in range(1,D//2+1):
   if math.gcd(a,D)>1:continue
   (z,k,t,pre,sign),states=mixed(D,a);S['profiles']+=1;S['mixed_states']+=states
   if D<=10:assert brute(D,a)==z;S['independent_brute']+=1
   if low is None or z<low[0]:low=(z,a,k,t,pre,sign)
  z=low[0];R=D*ref(D-4)
  assert z>R,(D,low,R)
  if closest is None or z*closest[1]<closest[0]*R:closest=(z,R,D,low)
  rows.append({'D':D,'profile':low[1],'ratio':float(z/R),'lower':z,'ref_scaled':R})
 print(json.dumps({'stats':dict(S),'closest':closest,'rows':rows},indent=2))

```

### `math-radio-four-slack-low/graph.py`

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
 d=D-4;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-2;seen=set()
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[]
  for B in range(1,limit+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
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
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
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
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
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
   rec(0,0)
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((7, [2, 5]), (7, [3, 4]), (7, [6]), (7, [2, 2, 5]), (7, [2, 3, 4]), (7, [2, 6]), (7, [2, 2, 2, 5]), (7, [2, 2, 3, 4]), (7, [2, 2, 6]), (7, [2, 3, 5]), (7, [3, 3, 4]), (7, [3, 6]), (7, [4, 5]), (7, [2, 2, 2, 2, 5]), (7, [2, 2, 2, 3, 4]), (7, [2, 2, 2, 6]), (7, [2, 2, 3, 5]), (7, [2, 3, 3, 4]), (7, [2, 3, 6]), (7, [2, 4, 5]), (7, [3, 4, 4]), (7, [4, 6])):
  out.append(run(D,sp));open('math-radio-four-slack-low/graph_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-four-slack-low/graph_replay.py`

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
 d=D-4;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-2;seen=set()
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[];cap=limit*h-D
  ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
  if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,limit))
  for W in itertools.product(*ranges):
   lo=(D+sum(w*(D-k) for w,k in zip(W,ks))+h-1)//h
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
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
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
   rec(0,0)
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((7, [2, 5]), (7, [3, 4]), (7, [6]), (7, [2, 2, 5]), (7, [2, 3, 4]), (7, [2, 6]), (7, [2, 2, 2, 5]), (7, [2, 2, 3, 4]), (7, [2, 2, 6]), (7, [2, 3, 5]), (7, [3, 3, 4]), (7, [3, 6]), (7, [4, 5]), (7, [2, 2, 2, 2, 5]), (7, [2, 2, 2, 3, 4]), (7, [2, 2, 2, 6]), (7, [2, 2, 3, 5]), (7, [2, 3, 3, 4]), (7, [2, 3, 6]), (7, [2, 4, 5]), (7, [3, 4, 4]), (7, [4, 6])):
  out.append(run(D,sp));open('math-radio-four-slack-low/graph_replay_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-four-slack-low/finite_log.txt`

```json
[
  {
    "D": 8,
    "kind": 0,
    "a": 1,
    "minimum": 1166400,
    "ref": 39200,
    "ratio": 29.755102040816325
  },
  {
    "D": 8,
    "kind": 1,
    "a": 3,
    "minimum": 475200,
    "ref": 39200,
    "ratio": 12.122448979591837
  },
  {
    "D": 9,
    "kind": 0,
    "a": 2,
    "minimum": 33474870,
    "ref": 1071630,
    "ratio": 31.237339380196524
  },
  {
    "D": 9,
    "kind": 1,
    "a": 2,
    "minimum": 15752880,
    "ref": 1071630,
    "ratio": 14.699924414210129
  },
  {
    "D": 10,
    "kind": 0,
    "a": 3,
    "minimum": 1275088100,
    "ref": 43044540,
    "ratio": 29.62252819985996
  },
  {
    "D": 10,
    "kind": 1,
    "a": 3,
    "minimum": 603989100,
    "ref": 43044540,
    "ratio": 14.03172388414419
  },
  {
    "D": 11,
    "kind": 0,
    "a": 2,
    "minimum": 58736373696,
    "ref": 1583421840,
    "ratio": 37.09458352298589
  },
  {
    "D": 11,
    "kind": 1,
    "a": 2,
    "minimum": 27969701760,
    "ref": 1583421840,
    "ratio": 17.664087391898043
  },
  {
    "D": 12,
    "kind": 0,
    "a": 1,
    "minimum": 3602601394704,
    "ref": 88573500000,
    "ratio": 40.67358063872377
  },
  {
    "D": 12,
    "kind": 1,
    "a": 5,
    "minimum": 1433811257424,
    "ref": 88573500000,
    "ratio": 16.187813030127522
  },
  {
    "D": 13,
    "kind": 0,
    "a": 3,
    "minimum": 157117187500000,
    "ref": 4038456669390,
    "ratio": 38.90525524042139
  },
  {
    "D": 13,
    "kind": 1,
    "a": 3,
    "minimum": 75416250000000,
    "ref": 4038456669390,
    "ratio": 18.674522515402266
  },
  {
    "D": 14,
    "kind": 0,
    "a": 3,
    "minimum": 12024594420976620,
    "ref": 232639058792140,
    "ratio": 51.687771105197086
  },
  {
    "D": 14,
    "kind": 1,
    "a": 3,
    "minimum": 4705276077773460,
    "ref": 232639058792140,
    "ratio": 20.225649562903207
  },
  {
    "D": 15,
    "kind": 0,
    "a": 2,
    "minimum": 673531770410690400,
    "ref": 15576966399234240,
    "ratio": 43.23895636340341
  },
  {
    "D": 15,
    "kind": 1,
    "a": 2,
    "minimum": 325153268474126400,
    "ref": 15576966399234240,
    "ratio": 20.87397893405682
  },
  {
    "D": 16,
    "kind": 0,
    "a": 3,
    "minimum": 45911029021652836608,
    "ref": 1344207435860482752,
    "ratio": 34.15472031834379
  },
  {
    "D": 16,
    "kind": 1,
    "a": 3,
    "minimum": 22215014042735243520,
    "ref": 1344207435860482752,
    "ratio": 16.526477573392157
  },
  {
    "D": 17,
    "kind": 0,
    "a": 4,
    "minimum": 3513567781673437690818,
    "ref": 80258178710937500000,
    "ratio": 43.77831441114689
  },
  {
    "D": 17,
    "kind": 1,
    "a": 2,
    "minimum": 1834887318128092245600,
    "ref": 80258178710937500000,
    "ratio": 22.86230945679354
  },
  {
    "D": 18,
    "kind": 0,
    "a": 5,
    "minimum": 341755052353374023437500,
    "ref": 8216180336157731883540,
    "ratio": 41.59536893918696
  },
  {
    "D": 18,
    "kind": 1,
    "a": 5,
    "minimum": 165995311143067382812500,
    "ref": 8216180336157731883540,
    "ratio": 20.203464913319383
  },
  {
    "D": 19,
    "kind": 0,
    "a": 3,
    "minimum": 26140902415190780100851000,
    "ref": 603409883869935121283040,
    "ratio": 43.3219659040677
  },
  {
    "D": 19,
    "kind": 1,
    "a": 3,
    "minimum": 12717195769552271400414000,
    "ref": 603409883869935121283040,
    "ratio": 21.07555098035726
  },
  {
    "D": 20,
    "kind": 0,
    "a": 3,
    "minimum": 3078654500566829184056456400,
    "ref": 52999749291382311646320960,
    "ratio": 58.08809554250881
  },
  {
    "D": 20,
    "kind": 1,
    "a": 3,
    "minimum": 1212803288102084224022240400,
    "ref": 52999749291382311646320960,
    "ratio": 22.88318915310953
  },
  {
    "D": 21,
    "kind": 0,
    "a": 4,
    "minimum": 239193085459295988474067914300,
    "ref": 5147240597729931934963767114,
    "ratio": 46.47015831449309
  },
  {
    "D": 21,
    "kind": 1,
    "a": 5,
    "minimum": 116679553882583409011740446000,
    "ref": 5147240597729931934963767114,
    "ratio": 22.668369909508826
  }
]

```

### `math-radio-four-slack-low/odd_a1_log.txt`

```json
{
  "marked": 1680,
  "cost_signatures": 673,
  "fails": [],
  "rows": [
    {
      "D": 9,
      "lower": 18727200,
      "ref": 1071630,
      "ratio": 17.47543461829176,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 11,
      "lower": 33886369440,
      "ref": 1583421840,
      "ratio": 21.40072126326109,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 13,
      "lower": 97042968750000,
      "ref": 4038456669390,
      "ratio": 24.029716472024976,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 15,
      "lower": 403398707411750400,
      "ref": 15576966399234240,
      "ratio": 25.897128944926106,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 17,
      "lower": 2294574877827551145024,
      "ref": 80258178710937500000,
      "ratio": 28.589919615442867,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 19,
      "lower": 17110408853579419702375200,
      "ref": 603409883869935121283040,
      "ratio": 28.356195864480675,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 21,
      "lower": 161915319387831130659369049680,
      "ref": 5147240597729931934963767114,
      "ratio": 31.45672255134917,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    }
  ]
}

```

### `math-radio-four-slack-low/odd_double_log.txt`

```json
{
  "stats": {
    "marked_motifs": 11424,
    "cost_signatures": 3676
  },
  "fails": [],
  "rows": [
    {
      "D": 9,
      "lower": 15752880,
      "ref": 1071630,
      "ratio": 14.699924414210129,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 11,
      "lower": 27969701760,
      "ref": 1583421840,
      "ratio": 17.664087391898043,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 13,
      "lower": 79020703125000,
      "ref": 4038456669390,
      "ratio": 19.56705484150605,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 15,
      "lower": 325153268474126400,
      "ref": 15576966399234240,
      "ratio": 20.87397893405682,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 17,
      "lower": 1834887318128092245600,
      "ref": 80258178710937500000,
      "ratio": 22.86230945679354,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 19,
      "lower": 13595838386357701060806240,
      "ref": 603409883869935121283040,
      "ratio": 22.531679957181943,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 21,
      "lower": 127988495258895339423647596920,
      "ref": 5147240597729931934963767114,
      "ratio": 24.865458069968913,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    }
  ]
}

```

### `math-radio-four-slack-low/even_mixed_log.txt`

```json
{
  "stats": {
    "profiles": 516,
    "mixed_states": 428718,
    "independent_brute": 4
  },
  "closest": [
    696896,
    39200,
    8,
    [
      696896,
      3,
      1,
      1,
      [
        1,
        1,
        1
      ],
      -1
    ]
  ],
  "rows": [
    {
      "D": 8,
      "profile": 3,
      "ratio": 17.77795918367347,
      "lower": 696896,
      "ref_scaled": 39200
    },
    {
      "D": 10,
      "profile": 3,
      "ratio": 20.596273069708726,
      "lower": 886557100,
      "ref_scaled": 43044540
    },
    {
      "D": 12,
      "profile": 5,
      "ratio": 23.929355609612355,
      "lower": 2119506779088,
      "ref_scaled": 88573500000
    },
    {
      "D": 14,
      "profile": 3,
      "ratio": 29.963598873960326,
      "lower": 6970703440063356,
      "ref_scaled": 232639058792140
    },
    {
      "D": 16,
      "profile": 3,
      "ratio": 24.48761945820902,
      "lower": 32916440162246414592,
      "ref_scaled": 1344207435860482752
    },
    {
      "D": 18,
      "profile": 5,
      "ratio": 29.982621039430278,
      "lower": 246342621410636132812500,
      "ref_scaled": 8216180336157731883540
    },
    {
      "D": 20,
      "profile": 3,
      "ratio": 34.03131606359245,
      "lower": 1803651219426191230796360400,
      "ref_scaled": 52999749291382311646320960
    },
    {
      "D": 22,
      "profile": 5,
      "ratio": 29.47681317303288,
      "lower": 18476419988747038281435177335036,
      "ref_scaled": 626811992201733425903320312500
    },
    {
      "D": 24,
      "profile": 11,
      "ratio": 30.42541305074816,
      "lower": 260038175539185369974198072433674304,
      "ref_scaled": 8546742655734991049271303060566880
    },
    {
      "D": 26,
      "profile": 5,
      "ratio": 34.347037067038485,
      "lower": 3558375752225369974912490620183110940428,
      "ref_scaled": 103600661252967419714656805543649556700
    },
    {
      "D": 28,
      "profile": 3,
      "ratio": 26.226952386792348,
      "lower": 67320912317513159990922804541320800781250000,
      "ref_scaled": 2566859897584415917292214989963252799780000
    },
    {
      "D": 30,
      "profile": 7,
      "ratio": 36.913541971361965,
      "lower": 1404369936481199323859758438743870016510734891900,
      "ref_scaled": 38044843747877917299954025241496536290729647660
    },
    {
      "D": 32,
      "profile": 5,
      "ratio": 35.459564710873835,
      "lower": 34124795925423205740733442859121399156902467094021120,
      "ref_scaled": 962358004213139332730934046672477722167968750000000
    },
    {
      "D": 34,
      "profile": 3,
      "ratio": 27.88860154476815,
      "lower": 996993895884898428975338809143595474338986497454094158700,
      "ref_scaled": 35749153441217731878487723678291200815665796146747596420
    },
    {
      "D": 36,
      "profile": 5,
      "ratio": 32.77935998766441,
      "lower": 30219779185445217272887335220342201197751618448256884541220944,
      "ref_scaled": 921914863402384459898717711613489909173710130324868876719232
    },
    {
      "D": 38,
      "profile": 9,
      "ratio": 36.38656820115706,
      "lower": 1111743954799630160413855678447347941073530819267034530639648437500,
      "ref_scaled": 30553690819467760853662948137610425785236214033019465861072117900
    },
    {
      "D": 40,
      "profile": 3,
      "ratio": 39.77390129490141,
      "lower": 46125408755156989438262293391444170290749623057143698710029335718209600,
      "ref_scaled": 1159690330932404195035619357470099478209187438979949179854803257659040
    },
    {
      "D": 42,
      "profile": 5,
      "ratio": 32.59084506666183,
      "lower": 1959213026184754391963625026267273448607390493110970000944084935965611638444,
      "ref_scaled": 60115441074858571899853367057498659820069519810203928500413894653320312500
    },
    {
      "D": 44,
      "profile": 7,
      "ratio": 35.8113928168179,
      "lower": 95998498393744048375900749880580728484702656461958603809829249029862873398886224,
      "ref_scaled": 2680669218446617151573665990514355724029142250796789478728026373680938492225760
    },
    {
      "D": 46,
      "profile": 5,
      "ratio": 28.51441821405266,
      "lower": 5209047959317848891838678370255668378855448742159894170944534399916321325217034436540,
      "ref_scaled": 182681193781140948440236129532532359666468320389059315086494689527453260956700821628
    },
    {
      "D": 48,
      "profile": 5,
      "ratio": 33.493031286776635,
      "lower": 361885313361894393923483001286714312000177197363308272309786174446344375610351562500000000,
      "ref_scaled": 10804794294769316054448792891782596487806617995027082981508407517025909078371078368002880
    },
    {
      "D": 50,
      "profile": 7,
      "ratio": 37.858408268431795,
      "lower": 19893022770304902505189508917257657690413896679503214568294091673156771580215008309847143627500,
      "ref_scaled": 525458509223502747463263213538559736288463356627566554225610277357318289422684734197494205500
    },
    {
      "D": 52,
      "profile": 5,
      "ratio": 33.153097648090196,
      "lower": 1431784590800057354857765204419944138567343507702860032374753687410613953690334062716307001031080272,
      "ref_scaled": 43187053167640764064019446563411030857334694009222545552471898079602397046983242034912109375000000
    },
    {
      "D": 54,
      "profile": 13,
      "ratio": 40.166033193553794,
      "lower": 112046098945795826629226111646524961043006691299273362084234648337569174656398069320617470790787976049916,
      "ref_scaled": 2789573429018078455145668552737079880616296706034048463317427063555532417339195894303948821465059922700
    },
    {
      "D": 56,
      "profile": 9,
      "ratio": 35.92807727577215,
      "lower": 8956472714554051578283172569458256748371083713292463150147771592487354158811459645409081032748595537862540864,
      "ref_scaled": 249288951529665858038830396367124228008091171723850884262519379135145965149601007822252164202739337979492960
    },
    {
      "D": 58,
      "profile": 7,
      "ratio": 31.115592480293547,
      "lower": 793516094795904995762190687902557554743431800001943680232967949177707940698216404484810482244938611984252929687500,
      "ref_scaled": 25502201036295963261574613078397959364999204197921341655347604745429679904112071808638071511610168902208827816460
    },
    {
      "D": 60,
      "profile": 7,
      "ratio": 42.91280534766461,
      "lower": 84785884108142995917590687951486611318597594847000224614047510240925552321896984209461877781399872382675327994493251600,
      "ref_scaled": 1975771181148314141313638784682669072689602986099231390542107069127477249532726719902761216858131543921852865504753440
    },
    {
      "D": 62,
      "profile": 5,
      "ratio": 36.410010695338876,
      "lower": 7908502947882407827436540920591025096429793152686379590226527290603207027412536558803273196280296663770947953793085526348732,
      "ref_scaled": 217206828475192819382297510031686774512743174901474219884822322571392241680947945247082131459137599449604749679565429687500
    },
    {
      "D": 64,
      "profile": 7,
      "ratio": 34.57113566424593,
      "lower": 845506660293686409056516925343001811440020906082859049147021003221564792432690517994968849314583490389988350154782133974755184640,
      "ref_scaled": 24457011435933938988270275050375626569509811370263086175887925930502045172147667998911698690412711663106659378733896695227626240
    },
    {
      "D": 66,
      "profile": 5,
      "ratio": 31.94649908077486,
      "lower": 100843359136565552777800844050229649363092823878829684728158725337764964952149303926589864729034612265687929683030266621945297523354572,
      "ref_scaled": 3156632558753589967464797028553146172915693161229927852186853676102434337779341398627574699241445717134952952917458744774063886840900
    },
    {
      "D": 68,
      "profile": 11,
      "ratio": 39.52417099282775,
      "lower": 12447243914114418169046804767518409621039689348500673096451158242677134214516282231369952086316679751298863720876397565007209777832031250000,
      "ref_scaled": 314927387506069570476401177871879582503773311051741316008421714288834983688216850446775699464203420214948776428523167271344037714361422080
    },
    {
      "D": 70,
      "profile": 17,
      "ratio": 40.407548459041394,
      "lower": 1714574447167519101274229858898926210732297003051276977088841326997413655085253359369594413993001898237263133021896796792998138580862198628763900,
      "ref_scaled": 42432033433195684629057252275072528505749750562580008818835741021725238701719493861800923672501200577628923093686401878505249454208534386785260
    },
    {
      "D": 72,
      "profile": 7,
      "ratio": 35.83972708662221,
      "lower": 229255077710695431454425043837198030848875183726956638918904001445913740584481541357875888932975935107462752727721549931810653789577318167755599834688,
      "ref_scaled": 6396674761406562557105215159364392789230689447219688391878274049830409131791544585702894716696886614430012096832456336414907127618789672851562500000
    },
    {
      "D": 74,
      "profile": 9,
      "ratio": 35.593269608088185,
      "lower": 33943249655667934832828602568265228326345525331120544561307730637387996486615066745222509044566285759391033873308655409147959557014523055161396595518076396,
      "ref_scaled": 953642360744366605933753225596061488794019511049465614041423768277880955521290530728520856456504163519431678064048112602562419416118248478078664611769180
    },
    {
      "D": 76,
      "profile": 5,
      "ratio": 36.99059501549304,
      "lower": 5448084931348979711471045987946176249768211658687909904730917961824714874500083854639997514857628412435940541353781914371848678515515126251787495245393423177808,
      "ref_scaled": 147282976363778909995824172126637529820221269336487432655337707395456461586232082063001688053682478170006123993655061628739291665875166019375371226788290745440
    },
    {
      "D": 78,
      "profile": 7,
      "ratio": 34.94136154211413,
      "lower": 881996376666215253089764902420624301403108175477294488031857328207241263316096641035385697749684723211788309651374555048122111378106069423665758222341537475585937500,
      "ref_scaled": 25242186845042156943920019019903804042528908622574341872574364339790890668511486027545445089705227877959051583672158753964748203008968989879643684928110771476396500
    },
    {
      "D": 80,
      "profile": 13,
      "ratio": 38.95367454549658,
      "lower": 156237866378578953713091003030836347921836059427847091171216254288600853589746896304652837159026564827418040074347616949890577652402258430946377768212053518633494607366400,
      "ref_scaled": 4010863370440146267362736471165569551290664760294156088719636079840041944926061178964963480868157575626591718450670947795718259353954290919201465773781455090957628199360
    },
    {
      "D": 82,
      "profile": 9,
      "ratio": 39.18453816052334,
      "lower": 28205679966918300292694724506976368304416302402060848278617935581658405935957174092080333160953606426726156359589444347798007833816290429998547879279995548084761905865761303628,
      "ref_scaled": 719816572837248781584679403459111356771198712065016491078568721454765890755179006991071708762156783800103991359424197383736852959203872392990319895034190267324447631835937500
    },
    {
      "D": 84,
      "profile": 25,
      "ratio": 37.32440650539066,
      "lower": 6484756387570102793001705989039168806278740367560099070754775834876589510608525275448684512115021978947147215809212896024514710640659745103801380988596090078638755014738965263834064,
      "ref_scaled": 173740375125148387840366762524287588872927614961418820247624397136185123383373125258405259264470902730820960764907391984973325882994634488841596196004970567544574161007266220627520
    },
    {
      "D": 86,
      "profile": 7,
      "ratio": 39.88759272151408,
      "lower": 1119777547601858345448376564387377633700847571963892245553195670500254033342617823174019544094551385449700628623024718532609398521891558126509439913594737994618748955953200698302034364668,
      "ref_scaled": 28073329855223036438075867374189517506145182834447723223053144289957973454554533628408476090739840930979800548695075702449141637950244982815634727623633440452076227326715200751047690092
    },
    {
      "D": 88,
      "profile": 3,
      "ratio": 28.62911617673536,
      "lower": 265087922597551590072269586457545123192588092183965001557248772293426491223597739057426018527311517982105480500464712820051284476594092283258130050838108360267142415978014469146728515625000000,
      "ref_scaled": 9259381985845856374602570087775796581323805728981232465335153129193074394629513589489950703623943405266544571867058330934611576077210534189837957449538474441171031029227763969093421132728160
    },
    {
      "D": 90,
      "profile": 11,
      "ratio": 38.48674682010131,
      "lower": 52981859398254519833604244206708870213444507972599537366208297720683306311785363079821250844934055428977256688379388102003328239710794303887899413596923337501857093018990656963662709193164928633100,
      "ref_scaled": 1376626079775143134831533449765142724021037649421654696595146745131756724650495594901187052666164571770930614155961167255305175862186850896687987258841591341264902408678130215363336549107713710140
    },
    {
      "D": 92,
      "profile": 9,
      "ratio": 35.3565882931791,
      "lower": 12347875728163549838907961939081365950468001444956978032767448731460725623366550285234388916890985444999744690063387983211852555556969315695572955944380150082896446093768021223705434213011996154351594064,
      "ref_scaled": 349238326553856725582762222586997983163331449412692957186956678057387461787267160507770324138388885748063444529251959469455989552577628286962766800519445634792825572390029265079647302627563476562500000
    },
    {
      "D": 94,
      "profile": 23,
      "ratio": 30.908967339738574,
      "lower": 3220308251930661949209091091312488671347773981515310576136024734351376764549154245328979104549436537465353945750397322760514628879945389053535536600848395713067612209786537889665565827714869110549755546743676,
      "ref_scaled": 104186859966376964770079545287454999977161645146433667913298316995154116791953373582682840596484866326833781375619783586840031878919966545414298200615610242757535301752088795058432843797851784517237175912860
    },
    {
      "D": 96,
      "profile": 5,
      "ratio": 40.8128130844222,
      "lower": 794895464166327046147571972842356540463911149886048393395847781391736271347260115263249523079873360733267250484234441019386191651954525937951500256094141914562896412282220612913244462043011575500409046893294494720,
      "ref_scaled": 19476615408059920916612229894779602312280529314972350010690852389417063569754580296141707537827111593777814947805658209497544268267927757235575863234637136743668151634586279214605269673234401512846682195065810560
    },
    {
      "D": 98,
      "profile": 13,
      "ratio": 39.403284520591754,
      "lower": 219638481183660672018688453253966827916061727858487415071615840857831967910512912875675557291485400099887377979545083477989326157142752942359672382054892734377488592574237055449898337045055995986331254243850708007812500,
      "ref_scaled": 5574116063062709007742570683835990996363879834704630520052015359798048481184643154631368510487718151725429619229709409781945285065373784033620476205957134207230967769165997129728384809722271946913182419555709588182100
    },
    {
      "D": 100,
      "profile": 9,
      "ratio": 38.227175103779416,
      "lower": 56563664985006589081509399494013781251337871840638497602472115688519579800426892810601039852223539545082823437550835975572399147606324649636059237779315180615633282008787363813737433237176717096665278990074821862370893010000,
      "ref_scaled": 1479671590470578456957484034862622421093986736977292196175667163548304026379732687580530743330740028861023322396289284286474306123240496549256473838969334792248626676836265194264233455223882615090005370864157443982619248000
    }
  ]
}

```

### `math-radio-four-slack-low/graph_results.json`

```json
[
  {
    "D": 7,
    "sp": [
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 101
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 11,
      "shape_rows_processed": 11
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 6,
      "shape_rows_processed": 6
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 28,
      "shape_rows_processed": 28
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 13,
      "shape_rows_processed": 13
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 13,
      "shape_rows_processed": 13
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 5,
      "shape_rows_processed": 5
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 101,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 26,
      "shape_rows_processed": 26
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 23,
      "shape_rows_processed": 23
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 25,
      "shape_rows_processed": 25
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 27,
      "shape_rows_processed": 27
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 26,
      "shape_rows_processed": 26
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 28,
      "shape_rows_processed": 28
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      4,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 8,
      "shape_rows_processed": 8
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  }
]
```

### `math-radio-four-slack-low/graph_replay_results.json`

```json
[
  {
    "D": 7,
    "sp": [
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 101
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 11,
      "shape_rows_processed": 11
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 6,
      "shape_rows_processed": 6
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 28,
      "shape_rows_processed": 28
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 13,
      "shape_rows_processed": 13
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 13,
      "shape_rows_processed": 13
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 5,
      "shape_rows_processed": 5
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 101,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 26,
      "shape_rows_processed": 26
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 23,
      "shape_rows_processed": 23
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 25,
      "shape_rows_processed": 25
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 27,
      "shape_rows_processed": 27
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 26,
      "shape_rows_processed": 26
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 28,
      "shape_rows_processed": 28
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      4,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 8,
      "shape_rows_processed": 8
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  }
]
```
