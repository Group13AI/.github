# Tiny extra-two/three slack-three cases: exact weighted functional obstruction

**Group 13 mathematical research grid.** Scope D=d+3,s=D−1 and top profile `{2,3,a,D−a,1^(D−5)}`: D6 a1; D7 a1,a2,a3; D8 a1. Primitive integral residual, positive dual, augmented cyclic quotient, relation matrix nonnegative integral with atom columns supported on at most two rows. These last small cases are excluded from improving prior sparse reference. D5 follows from earlier support-four exact LP theorem. Combined with generic, small and near complementary prior results this closes entire extra-two/three top profile. No unrestricted column-support claim or private target data.

## Witness matching

For a1, B=D−1 may share strict witness with E2 or F3, but every other pair disjoint. Signed inverse B class j=D−1 has λ_B=−1/D, λ_E=2/D, λ_F=3/D, λ_O=1/D, upper-safe for D≥6. Shared strict E/F row implies B coefficient N<mM, where m=2 or3 and M is E/F weight, so signed image nonnegative there. Elsewhere negative B row weight W yields W≥D+Σg_k W_k, x≤W/D+(D−1)(W−D)/D<W, yielding alternative strict B row not overlapping E/F. Hence matching. D7a3 no overlap, immediate. D7a2 with E2 twice,F3,B5,O1: only F/B can overlap. Signed inverse B class j3 has λ_B=−1,λ_F=5,λ_E=1,λ_O=4 (numerator units). Upper differences F+1,B−3,E−4,O−2. At shared row strict B gives M<5N/4 (M F weight,N B weight), hence upper safe. Other F nonwitness rows have x≥F coefficient W, so sum of other weights≥W/2, absorbing sole positive difference. Shared lower positive by strict F N<3M/2. If any other row negative, B weight W≥7+Σg_kW_k, and x≤2W/7+5(W−7)/7<W, alternative strict B. Matching follows, independent of support restriction.

## Exact finite D6/7 enumeration

Match strict columns to rows, offdiagonal at most one per column. D7 each h unit modulo7; raw mod-p rank defect from leaves/components limits sum max(1,leaves)≤2. Use complete rooted/unicyclic one/two-leaf topology generator; at D6 nonunit leaves complicate rank, so exhaust **all** labeled parent assignments (5 choices per vertex, including root, excluding self) and deduplicate by canonical topology with h labels. Local strict and integral row bounds `B h≥D+Σ(D−k)W`, `B h+ΣkW≡0 modD`. For 2cycles rematch incomparable primitive atom pair to larger coefficient in each shared row, then cycle determinant≥sum diagonals−1. Odd cycle factor ≥product diagonals. Even length≥4 factor ≥(1−1/L) times diagonal product, L=∏(D−h)/h>1 checked for every topology. Monotone product bound from minimal feasible diagonal caps each row finitely below exact prior reference; enumerate all rows within caps and require positive-class rejection for every j2..D−1. Full below-reference positive-gate matrices undergo exact augmented cyclicity test: factor q=|det A|, for each prime p dividing q, rank(A|x) modp≥s−1 necessary and sufficient for cyclic quotient. Then signed coefficient box inverse enumeration checks primitive residual. All algorithms exact integer/Fraction. Independent diagonal-first and weight-first row algorithms match 17,254 canonical graph topologies, 1,729 below coarse bound. D6 one positive-gate matrix (diagonal6,3,6,6,2 in appropriate order) is primitive but augmented quotient noncyclic. D7a2 four positive-gate candidates, all signed class3 rejected. D7a1 and a3 zero positive-gate candidates. No primitive cyclic survivor. Complete exact sources and matching receipts below.

## D8 a1 direct compensated cycle comparison

The universal small-complement a1 proof used D≥9 for immediate adjacent ratio compensation. At D7/8 compensation also holds over up to three rows: if weak E receives B slope1/2 and F is next parent, F receives E with slope (D−2)/3≥5/3, and the next parent receives F with slope at least3 (B or ordinary). If weak F receives B slope1/3 and E is next parent, E receives F with slope (D−3)/2≥2, and next parent receives E with slope≥2 (B or ordinary). Products exceed1; direct B/ordinary parent immediate compensation also holds. Every recipient deletion slope times other cycle ratios exceeds1 as before, including when cut at any one of this compensating triple. Thus same path reduction and pure E-F cycle bound applies at D7/8; rank budget at D7 prime7, D8 prime2 with leaf E diagonal4 even and nonzero remaining numerator kernel. Exact finite path and pure cycle comparisons at D7/8 both > reference, min ratio2.01142857 at D7 (68992 vs34300), so D8 excluded independently without waiting for larger graph inventory. This finishes tiny scope.

## Appendix: complete exact sources and receipts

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

### `math-radio-three-slack-extra23-small/graph_tiny.py`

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
 d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-1;seen=set()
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
 for D,sp in ((6,[2,3,5]),(7,[2,3,6]),(7,[2,2,3,5]),(7,[2,3,3,4])):
  out.append(run(D,sp));open('math-radio-three-slack-extra23-small/graph_tiny_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-three-slack-extra23-small/graph_replay_tiny.py`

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
 d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-1;seen=set()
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
 for D,sp in ((6,[2,3,5]),(7,[2,3,6]),(7,[2,2,3,5]),(7,[2,3,3,4])):
  out.append(run(D,sp));open('math-radio-three-slack-extra23-small/graph_replay_tiny_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-three-slack-extra23-small/finite_tiny.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
res=[]
for a,label in ((1,(2,3)),):
 rows=[];bad=[]
 for D in range(7,9):
  if math.gcd(a,D)!=1:continue
  d=D-3;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  B=D-a;h=label+(B,)+(1,)*(D-2-len(label));vals=(1,2,3,B);cnt=tuple(h.count(i) for i in vals)
  def c(i,k):
   if k is None:return F(D,math.gcd(i,D))
   if i in (2,3):return F(2*D-k,i)
   return F(D+(-k*pow(i,-1,D))%D)
  # recursion depth ~D; count state small, Fraction exact.
  @functools.lru_cache(None)
  def dp(rem,last,n,blocks):
   if not any(rem):return c(last,None)
   best=None
   for i,v in enumerate(vals):
    if not rem[i]:continue
    q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=dp(q,v,1 if last is None else n,blocks)*(c(last,v) if last is not None else 1)
    if last is not None and n<blocks:z=min(z,c(last,None)*dp(q,v,n+1,blocks))
    best=z if best is None else min(z,best)
   return best
  z=dp(cnt,None,0,2);pure=[]
  for k in range(2,len(label)+1):
   for cyc in set(itertools.permutations(label,k)):
    rem=list(cnt)
    for i in cyc:rem[vals.index(i)]-=1
    C=math.prod(c(i,j) for i,j in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(k-1)
    pure.append(C*dp(tuple(rem),None,0,1))
  v=min(z,*pure);r=(float(v/ref),D,str(v),ref);rows.append(r)
  if v<=ref:bad.append((D,float(z/ref),float(min(pure)/ref)))
 res.append({'a':a,'cases':len(rows),'min':min(rows),'bad':bad});print(res[-1],flush=True)
print(json.dumps(res,indent=2))

```

### `math-radio-three-slack-extra23-small/graph_tiny_results.json`

```json
[
  {
    "D": 6,
    "sp": [
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1630,
      "below_shape_bounds": 347,
      "positive_gate_matrices": 1,
      "noncyclic": 1,
      "shape_rows_processed": 347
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
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 297,
      "shape_rows_processed": 297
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
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 582,
      "shape_rows_processed": 582,
      "positive_gate_matrices": 4,
      "witness_class_3": 4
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
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 503,
      "shape_rows_processed": 503
    },
    "found": []
  }
]
```

### `math-radio-three-slack-extra23-small/graph_replay_tiny_results.json`

```json
[
  {
    "D": 6,
    "sp": [
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1630,
      "below_shape_bounds": 347,
      "positive_gate_matrices": 1,
      "noncyclic": 1,
      "shape_rows_processed": 347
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
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 297,
      "shape_rows_processed": 297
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
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 582,
      "shape_rows_processed": 582,
      "positive_gate_matrices": 4,
      "witness_class_3": 4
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
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 503,
      "shape_rows_processed": 503
    },
    "found": []
  }
]
```

### `math-radio-three-slack-extra23-small/finite_tiny_results.txt`

```text
{'a': 1, 'cases': 2, 'min': (2.0114285714285716, 7, '68992', 34300), 'bad': []}
[
  {
    "a": 1,
    "cases": 2,
    "min": [
      2.0114285714285716,
      7,
      "68992",
      34300
    ],
    "bad": []
  }
]

```
