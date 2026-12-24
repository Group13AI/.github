# Residual extra-four slack-three profiles: exact finite weighted functional obstruction

**Group 13 mathematical research grid.** Scope: top slack-three profile at D=d+3 and support s=D−1, `{4,a,D−a,1^(D−4)}`, primitive residual with positive rational relation coefficients `(D−h_i)/D`, integral relation matrix with nonnegative entries, each column supported on at most two rows, augmented cyclic quotient, positive dual. The remaining cases D6 a1; D7 a1,a2,a3; D10/13 a3 cannot improve the earlier minimum-denominator sparse reference. D5 is covered by the earlier unrestricted support-four finite theorem. This completes the extra-four top profile when combined with the preceding generic, near and small-complement results. It is not an obstruction for dense matrices or other slack-three profiles. No private input data.

## 1. Matching strict witnesses

Write `f_i=(D−h_i)/D`, `x=Af`, and call row t a strict witness for column i when `A_ti>x_t`. Every column must have such a witness by primitive minimality. Distinct columns can share a strict witness only when their h sum exceeds D. A class j candidate has coefficients `((-j*h_i)%D)/D`; any integral translate by a signed unit of a column is also a class-j candidate. For j≠0,1, if all coordinates of its image are in [0,x], primitivity fails. Thus the following signed candidates force alternative witnesses when the initial strict witnesses fail to match. All numerator statements below are multiplied by D.

- D6 a1 (E4,B5,O1): only E/B can overlap, with weights M,N,S (ordinary total) at their unique common witness r. Class j2 signed λ_E=−2, λ_B=2, λ_O=4. Upper at r holds by strict E, `4M−N−5S≥6`; elsewhere B is not strict, so the sum of other weights is at least B's weight, absorbing its sole positive upper difference +1. Shared lower holds if N≥M−2S. If another row is negative it has E weight W satisfying `2W≥6+2N'+4S'`; the maximum ratio f numerator / positive class numerator is 5/4, so `x_t≤W/3+5(2W−6)/24<W`, alternative E witness. If shared lower fails, use j4 signed λ_B=−2, λ_E=λ_O=2, all upper differences nonpositive; shared lower is then positive (`M≥N−S`). A negative row involving B weight W satisfies `2W≥6+2Σother`, giving `x_t≤W/6+5(W−3)/6<W`. Either case contradicts failed matching.
- D7 a1 (E4,B6,O1): only E/B overlap. Class j2 signed λ_E=−1, λ_B=2, λ_O=5; shared upper by strict E, elsewhere B nonstrict absorbs its +1 difference. Shared lower positive by strict B (M<2N). Negative E row elsewhere W≥7+2Σother, so `x_t≤3W/7+6(W−7)/14<W`.
- D7 a2 (E4,A2,B5,O1): only E/B overlap. Signed inverse B class j3 gives λ_B=−1, λ_E=2, λ_A=1, λ_O=4, all upper-safe. Shared lower positive by strict E, `4M−2N−...≥7`. Negative B row W≥7+Σλ_other weights, and max f numerator / λ_other =5; hence `x_t≤2W/7+5(W−7)/7<W`.
- D7 a3 (E4 twice,A3,O1): only duplicate E pair can overlap. If matching fails, both have unique shared witness r; match all other columns to their strict rows, leaving one unused row s. Choose negative E as the one with greater or equal coefficient in s. Signed j2 gives λ_negE=−1, λ_posE=6, λ_A=1, λ_O=5; upper differences (−4,+3,−3,−1). Shared upper by strict negative E, shared lower by strict positive E. At assigned A or O strict rows upper follows from `3U≥7+3N+...` or `U≥7+3N+...` where N is positive E weight, and at s follows by choice of orientation. Negative E row W≥7+Σλ_other weights gives `x_t≤3W/7+4(W−7)/7<W`. Again alternative strict witness.

Thus strict matching always exists in these tiny profiles. Every support column can be relabeled to its strict matched row, yielding positive diagonal B and at most one off-diagonal weight/parent. Choose prime p=3 for D6, or p=7 for D7: all h values are units modulo p, so every leaf diagonal is divisible by p and each leaf independent in mod-p rank deficiency. Every connected component contributes at least one rank defect because Ah=0 mod p with h units there. The augmented quotient permits at most two defects (adding one residual column to the matrix has cyclic quotient). Consequently total sum of component leaf counts, counting bare cycles as one, is at most two. Functional components are rooted trees or a single directed cycle with attached rooted trees; this gives the complete finite topology inventory in Appendix.

## 2. Exact tiny enumeration

For a row h_i, incoming roles k and positive weights w, strictness and integrality require `B h_i≥D+Σw(D−k)` and `B h_i+Σwk≡0 modD`. These are necessary even without dual or cyclic quotient constraints. For a rooted component determinant is product of diagonals; for a cycle, its factor is product of cycle diagonals plus `(-1)^(cycle length−1)` times product of cycle weights. For 2cycles the two columns have identical support and, by primitive minimality, incomparable. Rematch to the larger coefficient in each row (if already strict both? If a strict coefficient is not the largest, the larger is also strict, and incomparability makes the swap consistent); then X>u,Y>v, so cycle determinant at least X+Y−1. Odd cycles have determinant ≥product of diagonals. For even cycles length≥4, row strictness implies product of diagonal/weight ratios > L=`∏(D−h_i)/h_i`; all enumerated shapes verify L>1, so determinant≥(1−1/L) times product of diagonals. The product bound is monotone in every diagonal and unbounded when any grows. Compute each row's necessary local minimum diagonal, reject a shape if its bound meets/exceeds reference, or else derive a finite row-specific cap by monotone binary search. Exhaust all local rows in cap, requiring every positive fractional class j2..D−1 rejected by at least one row. This positive-class test is necessary, not sufficient. If any full below-cap matrix survived, an exact inverse box enumeration would test all signed coefficient classes. None survive the cyclic positive-class gate. The rooted enumeration yields only four below-cap matrices at D7 a2, all rejected by exact signed class2. The two independent row algorithms (diagonal-first and weight-first congruence enumeration) agree on all 5,374 canonical cyclic shapes, and all 581 below-bound shapes. No surviving primitive candidate.

## 3. D10 and D13 a3 tail

Let E=4,A=3,B=D−3, O=1. Only E/B can share. For D10 class j5 positive fractions have upper differences δ_E=−6,δ_B=2,δ_A=−2,δ_O=−4. Under failed matching E/B are at their sole common strict row; assigned A and ordinary rows cannot reject because their strict inequalities include B weights with coefficient3, and shared E strict implies N<4M/3. Thus an unused row must reject, with B weight W satisfying `2W≥10+6W_E+2W_A+4W_O`. Its x≤.3W+.35(2W−10)=W−3.5<W, alternative strict B witness. For D13 use signed inverse B j4, λ_B=−1,λ_E=10,λ_A=1,λ_O=9. Shared upper by strict B, other E nonwitness rows have other sum≥E weight/3, enough to absorb its +1 difference as each remaining difference≤−3 (except B negative); shared lower positive by strict E. Negative B row W≥13+Σλ_other weights gives x≤3W/13+10(W−13)/13<W. Matching follows.

After matching, D10 j5 or D13 j6 has δ_B=2, δ_A=−2, δ_E=−(D//2+1), δ_O=−4 or−5. Ordinary, A, E rows cannot reject by strictness (for E strict `4M≥D+3W_B+...`, so the negative E difference pays the positive B difference). Thus B row must reject, giving its diagonal lower `[D+2W_A+(D//2+1)W_E+J W_O]/2`, J=4 or5. A's inverse class is upper-safe and parent-safe: if its candidate negative only at a row containing A coefficient, strict A-parent inequality prevents negative except in A's own row. Hence A strong inverse bound `D+Σ((-k/A)%D) W` (mod inverse notation). O strong and E strict `[D+Σ(D−k)W]/4`. E receiving B has weak slope3/4, but E's parent receives it with slope≥3 (B), ≥2 (A), or D−4 (O). The ratio product then >1, and a strong recipient can absorb cycle cancellation by subtracting its deleted incoming weight. Other slopes≥1; retain a weak B-child edge if branching at E and cut another edge, paying its full weight. Rank budget applies at p5 or13, giving one/two paths, except possibly a bare E-B cycle; cut any other bare cycle at strong row. These reductions bound determinant without asserting modified graph feasibility. Leaf B≥D/gcd(D,h); unary costs in tail verifier use the displayed affine unit bounds. Pure E-B cycle weights u,v give `X≥(D+3u)/4,Y≥(D+(D−4)v)/2`. Thus `XY−uv≥[D²+3Du+(D−4)Dv+(3(D−4)−8)uv]/8`, nonnegative coefficients, minimum at u=v=1, namely 25 (D10) or43 (D13). The remaining strong component must be one path. Two independent exact path DPs (count-state and explicit special placements with path separator) give D10 lower/reference ratios 1.932657 and pure5.001989, D13 2.142997 and pure6.175479. Both strictly exceed reference. This closes this finite scope; no claim for arbitrary nonfunctional weighted graphs.

## Appendix: complete exact verifier and receipts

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

### `math-radio-three-slack-tiny/root.py`

```python
import sys,math,itertools,json
from collections import Counter
from fractions import Fraction as F
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import shapes,box

def run(D,sp):
 d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];N=D-1
 def choices(h,ks,lim):
  for B in range(1,lim+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
   for ws in itertools.product(*ranges):
    if B*h<D+sum(w*(D-k) for w,k in zip(ws,ks)) or (B*h+sum(w*k for w,k in zip(ws,ks)))%D:continue
    yield B,ws
 for p in set(shapes(N)):
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   mins=[]
   for i,k in enumerate(h):
    r=next(choices(k,[h[j] for j in ch[i]],D*(1+len(ch[i])*D)));mins.append(r[0])
   P=math.prod(mins)
   if P>=ref:continue
   S['shapes_below']+=1
   opts=[list(choices(h[i],[h[j] for j in ch[i]],(ref-1)//(P//mins[i]))) for i in range(N)]
   for row in itertools.product(*opts):
    q=math.prod(v[0] for v in row)
    if q>=ref:continue
    A=[[0]*N for _ in h]
    for i,(B,W) in enumerate(row):
     A[i][i]=B
     for j,w in zip(ch[i],W):A[i][j]=w
    x=[sum(v*(D-k) for v,k in zip(a,h))//D for a in A];assert all(0<v<A[i][i] for i,v in enumerate(x));S['full_matrices']+=1
    ok,j,lam=box(D,A,x,h)
    if ok:found.append((p,h,row,x,q));S['primitive']+=1
    else:S['witness_class_'+str(j)]+=1
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':print(json.dumps([run(D,sp) for D,sp in ((6,[4,5]),(7,[4,6]),(7,[4,2,5]),(7,[4,4,3]))],indent=2))

```

### `math-radio-three-slack-tiny/graph.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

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
 for p in set(graphs(N)):
  cs=cycles(p)
  if not cs:continue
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
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x));ok,j,lam=box(D,A,x,h)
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
   if found:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((6,[4,5]),(7,[4,6]),(7,[4,2,5]),(7,[4,4,3])):
  out.append(run(D,sp));open('math-radio-two-slack-tiny/../math-radio-three-slack-tiny/graph_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-three-slack-tiny/graph_replay.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def run(D,sp):
 d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;seen=set();N=D-1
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
 for p in set(graphs(N)):
  cs=cycles(p)
  if not cs:continue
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
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x));ok,j,lam=box(D,A,x,h)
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
   if found:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((6,[4,5]),(7,[4,6]),(7,[4,2,5]),(7,[4,4,3])):
  out.append(run(D,sp));open('math-radio-three-slack-tiny/graph_replay_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-three-slack-tiny/tail.py`

```python
import math,functools,itertools,json
from fractions import Fraction as F
out=[]
for D in (10,13):
 d=D-3;A,E,B=3,4,D-3;vals=(1,A,E,B);n=D-1;h=(1,)*(D-4)+(A,E,B)
 ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 j=5 if D==10 else 6
 delta={k:(-j*k)%D-(D-k) for k in vals}
 assert delta=={1:-(D-2)//2 if D==10 else -5,3:-2,4:-(D//2+1),B:2},delta
 def c(i,k):
  if k is None:return F(D,math.gcd(i,D))
  if i==E:return F(2*D-k,4)
  if i==B:return F(D-delta[k],2)
  return F(D+(-k*pow(i,-1,D))%D)
 @functools.lru_cache(None)
 def dp(rem,last,n):
  if not any(rem):return c(last,None)
  best=None
  for i,v in enumerate(vals):
   if rem[i]==0:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=dp(q,v,1 if last is None else n)*(c(last,v) if last is not None else 1)
   if last is not None and n==1:z=min(z,c(last,None)*dp(q,v,2))
   best=z if best is None else min(z,best)
  return best
 z=dp(tuple(h.count(v) for v in vals),None,0)
 # Independent explicit placements of special letters and separator in ordinary sequence.
 m=None
 for ids in itertools.permutations(range(n),3):
  row=[1]*n
  for i,v in zip(ids,(A,E,B)):row[i]=v
  for cut in range(n):
   y=math.prod(c(v,None if i==n-1 or i+1==cut else row[i+1]) for i,v in enumerate(row));m=y if m is None else min(m,y)
 assert z==m
 # Pure E-B cycle: min of affine local strict + class bound product minus weight product; coefficients nonnegative.
 pure_cycle=F(D*D+3*D+(D-4)*D+3*(D-4)-8,8)
 # Remaining strong one path; independent placements.
 q=min(math.prod(c(v,None if i==n-3 else row[i+1]) for i,v in enumerate(row)) for row in {(1,)*i+(A,)+(1,)*(D-4-i) for i in range(D-3)})
 pure=pure_cycle*q
 assert z>ref and pure>ref,(D,z/ref,pure/ref)
 out.append({'D':D,'path':str(z),'pure_cycle':str(pure_cycle),'remainder':str(q),'pure':str(pure),'ref':ref,'ratios':[float(z/ref),float(pure/ref)]})
print(json.dumps(out,indent=2))

```

### `math-radio-three-slack-tiny/root_results.json`

```json
[
  {
    "D": 6,
    "sp": [
      4,
      5
    ],
    "stats": {},
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      6
    ],
    "stats": {},
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      2,
      5
    ],
    "stats": {
      "shapes_below": 2,
      "full_matrices": 4,
      "witness_class_2": 4
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      4,
      3
    ],
    "stats": {},
    "found": []
  }
]

```

### `math-radio-three-slack-tiny/graph_results.json`

```json
[
  {
    "D": 6,
    "sp": [
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 254,
      "below_shape_bounds": 23,
      "shape_rows_processed": 23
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
      "canonical_cyclic_shapes": 754,
      "below_shape_bounds": 49,
      "shape_rows_processed": 49
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 2900,
      "below_shape_bounds": 401,
      "shape_rows_processed": 401
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      4,
      3
    ],
    "stats": {
      "canonical_cyclic_shapes": 1466,
      "below_shape_bounds": 108,
      "shape_rows_processed": 108
    },
    "found": []
  }
]
```

### `math-radio-three-slack-tiny/graph_replay_results.json`

```json
[
  {
    "D": 6,
    "sp": [
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 254,
      "below_shape_bounds": 23,
      "shape_rows_processed": 23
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
      "canonical_cyclic_shapes": 754,
      "below_shape_bounds": 49,
      "shape_rows_processed": 49
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 2900,
      "below_shape_bounds": 401,
      "shape_rows_processed": 401
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      4,
      3
    ],
    "stats": {
      "canonical_cyclic_shapes": 1466,
      "below_shape_bounds": 108,
      "shape_rows_processed": 108
    },
    "found": []
  }
]
```

### `math-radio-three-slack-tiny/tail_results.json`

```json
[
  {
    "D": 10,
    "path": "2782010400",
    "pure_cycle": "25",
    "remainder": "288009410",
    "pure": "7200235250",
    "ref": 1439474400,
    "ratios": [
      1.9326570865032404,
      5.001989094074893
    ]
  },
  {
    "D": 13,
    "path": "462934570312500",
    "pure_cycle": "43",
    "remainder": "31024169921875",
    "pure": "1334039306640625",
    "ref": 216021983164130,
    "ratios": [
      2.1429975020679715,
      6.175479398441794
    ]
  }
]

```
