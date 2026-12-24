# Complete exact obstruction for the three tiny complementary-extra3 profiles

**Group 13 mathematical research grid.** Scope: top integer-value two-slack profile at D=d+2=s, the three tiny cases (D5,a1) h={3,4,1,1,1}, (D5,a2) h={3,3,2,1,1}, and (D7,a2) h={3,2,5,1,1,1,1}. Assume an invertible nonnegative integral relation matrix A whose columns are primitive balanced atoms, primitive integral balanced residual x=A f, exact augmented cyclic quotient, f=1−h/D, and at most two nonzero rows per column. We prove none improves the earlier minimum-denominator sparse reference. In the sharp optimal atom-cover model the column primitivity assumption is automatic (columns are atoms; splitting a nonprimitive column of positive fractional coefficient into two atoms would improve objective). The initial strict-matching proof below does not require column support restriction. D4 support-four case was already excluded by the exact small-modulus LP theorem. Combined with previous generic/near/small extra3 exclusions, universal extra2+2 and noncomplementary/isolated two-slack exclusions, this completes all **top H=2D integer-value** carry profiles at this denominator in the stated two-sparse model. Lower-H noninteger profiles and dense columns remain separate.

## 1. Tiny automatic strict witness matching by compensated inverse classes

Every relation column must have a strict witness row `A_ij>x_i` (otherwise primitive x would force equality to that column, impossible by nonsingular A and f strictly fractional). Shared witness pair must have h_i+h_j>D. In each of the three profiles there is exactly one potential pair of roles (the two 3's for D5,a2). If matching fails, their witness sets must be the same singleton r, and all remaining ordinary/special witness choices disjoint. Assign those others to distinct rows, leaving one unassigned row s. We show the failure is impossible even when a fractional-coordinate test vector has one positive coordinate above f, by controlling upper row boxes directly.

**D5,a1:** name E=h3, B=h4, O=h1. Take class j2, λ_E=−1/5, λ_B=2/5, λ_O=3/5. These are congruent to 2f modulo integers, so y=Aλ integral balanced and distinct from 0,x. At shared row r with coefficients M on E, N on B, S on ordinary, strict E gives `2M+N+4S≤5M−5`, so upper difference `5(y−x)=−3M+N−S≤0`. Any other B row is not a B strict witness, hence x≥N there; others contribute at least 4N/5 in x, and f≤4/5, so sum of other coefficients ≥N. All other coordinate differences ≤−1/5, offsetting the B excess +1/5. Rows without B have no positive coordinate excess. Thus y≤x everywhere. Shared y positive by strict B, which gives `M<2N`, hence `5 y_r=−M+2N+3S>0`. A negative row elsewhere (required by primitivity) contains E weight W≥5+2Σother entries by integral y. Then x≤2W/5+4(W−5)/10=4W/5−2<W, an alternate E strict witness contradiction.

**D5,a2:** E1,E2=h3, A=h2, O=h1. Use class j2, pick negative E (λ=−1/5) to be the one with greater coefficient at unassigned row s, other E λ=4/5, A λ=1/5, O λ=3/5. Only positive E has coordinate excess, +2/5; negative E difference −3/5, A −2/5, O −1/5. Shared row upper paid by strict negative-E witness `2N≤3M−3A−4S−5`. At any assigned ordinary witness U, `U≥5+2N` so ordinary negative difference offsets positive E; at assigned A witness U, `2U≥5+2N` similarly. At s orientation M≥N makes 2N−3M≤0. Thus all upper boxes hold. Shared y>0 by strict positive-E witness (M<3N/2). A negative row elsewhere involving negative E with weight W requires `W≥5+Σ g_i A_ti`, g_i=4 on other E,1 on A,3 on O; every other f_i/g_i≤3/5. Hence x≤2W/5+3(W−5)/5=W−3<W, another strict witness.

**D7,a2:** E=h3, B=h5,A=h2,O=h1. In B inverse class j3 take λ_B=−1/7, λ_E=5/7, λ_A=1/7, λ_O=4/7. Only E excess is +1/7; other deltas ≤−2/7. At shared r strict B implies `4M≤5N−5A−6S−7`, so upper difference `M−3N−4A−2S≤0`. Any other E row nonwitness x≥M implies other contribution≥3M/7 and hence Σother coefficients≥M/2; their deltas offset E excess. Shared y positive by strict E (N<3M/2). Negative row elsewhere involving B weight W satisfies `W≥7+Σ g_i A_ti`, g_E=5,g_A=1,g_O=4, and other f/g≤5/7. Then x≤2W/7+5(W−7)/7=W−5<W, alternate strict witness. This completes matching in all tiny cases.

## 2. General finite graph bounds and two-cycle rematching

With a strict matching, columns have one diagonal and at most one offdiagonal, so connected components are rooted or unicyclic. D prime here, all h units, raw mod-D rank defect at least sum over components max(1,leaf count), bounded by two after adjoining x. Thus graphs enumerated by paths/Y and cycles of length≥2 with zero/one/two attached leaves (two paths at same/different rows or attached Y), plus optional second component each with budget one. These are the same complete shape grammar as prior papers; tiny n is exactly D, so no compression is needed. All assignments of special roles to distinct vertices are enumerated. In independent replay we canonicalize rooted child multisets and cycle rotations, preserving all isomorphism classes.

For a two-cycle its two columns are primitive atoms with the same two-row support, hence componentwise incomparable (otherwise one contains the other proper nonempty balanced subvector). Assign each column to the row where it has the larger coefficient. This reassigns its strict witness only if both alternate entries are larger, in which case they exceed the old strict witness threshold too. By such a rematching we may assume the two diagonals X,Y exceed the incoming offdiagonal weights u,v at their respective rows. Thus determinant `XY−uv≥XY−(X−1)(Y−1)=X+Y−1>0`. The rematched numerator roles may swap rows, but every assignment is enumerated. This supplies a linear lower bound and avoids assuming diagonal dominance on all tiny rows.

For any row the strict condition is `B h≥D+Σ W(D−k)` and congruence `B h+Σ W k≡0 mod D`. For a longer even cycle, taking product of strict slope ratios gives `L=∏_cycle (D−h)/h`; in the two D5 profiles every even cycle of length≥4 has L>1 (verified exactly per enumerated shape). Hence its signed factor is ≥`(1−1/L)∏B`. Odd cycles have positive sign and are ≥∏B. Off-cycle diagonals multiply component factors. These are monotone arithmetic lower bounds in the row diagonals.

## 3. Exhaustive exact D5 cyclic and rooted checks

For each graph and numerator placement compute independent minimum strict integral B for each row, enumerating positive incoming integer weights satisfying row congruence and strict inequality (and incoming cycle weight<B for rematched two-cycles). Minima exist: choose weights D and a sufficiently large multiple-D diagonal, including >D if required. Because the graph determinant lower from Section2 grows unbounded as any individual diagonal increases, combining actual other-row minima gives a finite upper bound for each B under determinant cap C=D times earlier reference modulus; exact binary search on that monotone bound gives the cap. For D5, d=3 reference modulus 240, C=1200. No artificial coefficient truncation.

Enumerate every local diagonal and weight tuple up to this safe cap. Primary loops B first and weights second, independent replay loops weights first and derives the smallest congruent B then increments by D. For each row, form a mask of rejected positive fractional classes j=2,…,D−1 by comparing exact `B(-j h mod D)+Σ W(-j k mod D)` to D x_i. Every primitive residual must reject all those classes in at least one row. Combine options by exhaustive Cartesian branching, pruning only if (a) necessary determinant lower reaches C or (b) union of all remaining possible masks cannot reject all classes. As each cycle completes, use its exact signed determinant factor. If any full matrix survived positive masks, it would be tested by direct signed inverse-coordinate boxes; no survivor occurred.

Primary full labeled scan had 84 cyclic below-coarse-bound shape assignments at D5,a1 and 137 at a2; all processed, no positive-gate matrices. Independent canonical replay covered 254 cyclic shapes at a1 (33 below coarse bound), 372 at a2 (50 below), again none. The rooted minimum strict arithmetic product at both D5 profiles already exceeds C, so no rooted shape qualifies (explicit full-root oracle below).

## 4. D7,a2 cyclic exclusion via sharper affine bound

For D7 A=h2, its local inverse j4 yields g_O=3,g_E=2,g_B=1, all≤f numerators and parent inequality `g_k(7−2)≥k`. Thus primitive forces `B_A≥7+Σ W g_k` by the established single-negative-coordinate proof. For class j2 positive fractions, δ_A=−2,δ_E=−3,δ_B=2,δ_O=−1. Ordinary rows cannot reject; A strong bound absorbs any B positive child; E strict gives `3B_E≥7+2W_B+...` and its negative δ_E also absorbs B. So only B row can reject this class, requiring the integer inequality

`2B_B≥7+2 W_A+3 W_E+W_O`.

Together with strict E and ordinary bounds, all rows satisfy an affine lower `B_i≥c_i+α_i W_cycle` for its incoming cycle weight. Intercepts are c_O=c_A=7,c_E=7/3,c_B=7/2. Slopes at O receiving k are 7−k; at A they are g_k; at E they are (7−k)/3; at B they are 1/2,1,3/2 for O,A,E respectively. For every even cycle in the finite shapes, exact product L=∏α_i≥1 (checked directly). Therefore the signed factor has stronger monotone lower

`∏ B_i − (1/L) ∏(B_i−c_i)`.

Indeed `W_cycle≤(B_i−c_i)/α_i`, and all B_i−c_i≥0. The lower is increasing in every B_i because L≥1 and all c_i>0. Odd cycles still lower bounded by ∏B. Evaluate at exact integral local minimum rows including the necessary A and B inequalities and two-cycle orientation. The independent checker enumerates local weights first and computes smallest congruent diagonal, using a guaranteed feasible cap with all weights D and a sufficiently high multiple-D diagonal. All 8,965 canonical cyclic shapes exceed reference determinant 833490; the exact least arithmetic lower is 905520, ratio 1.086419753. No further signed box enumeration needed for cycles.

For D7 rooted graphs, a separate complete finite oracle uses only strict row bounds and congruence, computes all row options under triangular determinant cap, and finds exactly 24 full matrices smaller than reference. It computes A inverse by exact Fraction Gauss-Jordan; from row boxes `0≤y≤x` derive each λ numerator's integral lower/upper using signed inverse row coefficients. Iterate all coordinate grid values within these bounds for every fractional class j mod D and test row boxes exactly. Every one of the 24 matrices has a forbidden balanced subvector (18 in class3, 6 in class2). Thus no primitive residual below reference survives.

## 5. Conclusion

All three tiny profiles have automatic matching and all their matched functional topologies are closed by exact finite certificates. Combined with the analogous theorems for the other top-profile families and D4 direct LP result, this excludes any modulus improvement at denominator D=d+2 with integer LP cover d in the two-sparse model. The profile classification is necessary for actual residuals, and graph arguments use strict matching and primitive atoms, not merely arbitrary relation matrices. Lower-H profiles at this denominator (noninteger cover) remain outside the determinant conclusion. No result for larger denominator or unrestricted column support.

## Appendix: complete standard-library exact source and receipts

### common.py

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

### root_exact.py

```python
import sys,math,itertools,json
from collections import Counter
from fractions import Fraction as F
from common import shapes,box

def run(D,sp):
 d=D-2;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[]
 def choices(h,ks,lim):
  for B in range(1,lim+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
   for ws in itertools.product(*ranges):
    if B*h<D+sum(w*(D-k) for w,k in zip(ws,ks)) or (B*h+sum(w*k for w,k in zip(ws,ks)))%D:continue
    yield B,ws
 for p in set(shapes(D)):
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  H=set()
  for ids in itertools.permutations(range(D),len(sp)):
   h=[1]*D
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   mins=[]
   for i,k in enumerate(h):
    r=next(choices(k,[h[j] for j in ch[i]],D*(1+len(ch[i])*D)));mins.append(r[0])
   P=math.prod(mins)
   if P>=ref:continue
   S['shapes_below']+=1
   opts=[list(choices(h[i],[h[j] for j in ch[i]],(ref-1)//(P//mins[i]))) for i in range(D)]
   for row in itertools.product(*opts):
    q=math.prod(v[0] for v in row)
    if q>=ref:continue
    A=[[0]*D for _ in h]
    for i,(B,W) in enumerate(row):
     A[i][i]=B
     for j,w in zip(ch[i],W):A[i][j]=w
    x=[sum(v*(D-k) for v,k in zip(a,h))//D for a in A];assert all(0<v<A[i][i] for i,v in enumerate(x));S['full_matrices']+=1
    ok,j,lam=box(D,A,x,h)
    if ok:found.append((p,h,row,x,q));S['primitive']+=1
    else:S['witness_class_'+str(j)]+=1
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':print(json.dumps([run(D,sp) for D,sp in ((5,[3,4]),(5,[3,3,2]),(7,[3,2,5]))],indent=2))
```

### D5_primary.py

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
from common import graphs,cycles,canon,box

def run(D,sp):
 d=D-2;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1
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
 for p in set(graphs(D)):
  cs=cycles(p)
  if not cs:continue
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(D) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(D),len(sp)):
   h=[1]*D
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   ks=[tuple(h[j] for j in ch[i]) for i in range(D)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(D)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(D)];partial=[None]*D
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
   for i in range(D):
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
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(D)]
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(D),key=lambda i:len(O[i]));remaining=[0]*(D+1)
   for z in range(D-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==D:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     A=[[0]*D for _ in h]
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
 for D,sp in ((5,[3,4]),(5,[3,3,2])):
  out.append(run(D,sp));open('math-radio-two-slack-tiny/D5_primary_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)
```

### D5_independent.py

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
from common import graphs,cycles,canon,box

def run(D,sp):
 d=D-2;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;seen=set()
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[];cap=limit*h-D
  ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
  if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,limit))
  for W in itertools.product(*ranges):
   lo=(D+sum(w*(D-k) for w,k in zip(W,ks))+h-1)//h
   if ci>=0:lo=max(lo,W[ci]+1)
   r=(-sum(w*k for w,k in zip(W,ks))*pow(h,-1,D))%D;B=lo+(r-lo)%D
   for q in range(B,limit+1,D):
    X=q*(D-h)+sum(w*(D-k) for w,k in zip(W,ks));mask=sum(1<<(j-2) for j in range(2,D) if q*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>X)
    out.append((q,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  # weights all D, diagonal divisible by D, and >D when needed gives a finite feasible cap
  cap=D
  while cap*h<D+sum(D*(D-k) for k in ks) or (ci>=0 and cap<=D):cap+=D
  return min(q for q,W,m in opts(h,ks,cap,ci))
 for p in set(graphs(D)):
  cs=cycles(p)
  if not cs:continue
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(D) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(D),len(sp)):
   h=[1]*D
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(D)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(D)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(D)];partial=[None]*D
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
   for i in range(D):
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
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(D)]
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(D),key=lambda i:len(O[i]));remaining=[0]*(D+1)
   for z in range(D-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==D:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     A=[[0]*D for _ in h]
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
 for D,sp in ((5,[3,4]),(5,[3,3,2])):
  out.append(run(D,sp));open('math-radio-two-slack-tiny/D5_independent_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)
```

### D7_exact.py

```python
import math,itertools,functools,json
from fractions import Fraction as F
from collections import Counter
from common import graphs,cycles,canon
def extra_row(D,h,ks,B,W):
 if D!=7:return True
 if h==2:return B>=D+sum(w*{1:3,3:2,5:1}[k] for w,k in zip(W,ks))
 if h==5:return 2*B>=D+sum(w*{1:1,2:2,3:3}[k] for w,k in zip(W,ks))
 return True

def slope(D,h,k):
 if D==7 and h==2:return F({1:3,3:2,5:1}[k])
 if D==7 and h==5:return F({1:1,2:2,3:3}[k],2)
 return F(D-k,h)


D=7;ref=833490;seen=set();S=Counter();best=None
@functools.lru_cache(None)
def least(h,ks,ci):
 # Independent weight-first search with guaranteed finite upper by picking all weights D.
 cap=1
 while not (cap%7==0 and cap>7 and cap*h>=7+sum(7*(7-k) for k in ks) and extra_row(7,h,ks,cap,[7]*len(ks))):cap+=1
 ranges=[range(1,(cap*h-7-sum(7-v for j,v in enumerate(ks) if j!=i))//(7-k)+1) for i,k in enumerate(ks)]
 z=cap
 for W in itertools.product(*ranges):
  lo=(7+sum(w*(7-k) for w,k in zip(W,ks))+h-1)//h
  if ci>=0:lo=max(lo,W[ci]+1)
  r=(-sum(w*k for w,k in zip(W,ks))*pow(h,-1,7))%7;B=lo+(r-lo)%7
  while B<=z and not extra_row(7,h,ks,B,W):B+=7
  if B<z:z=B
 return z
for p in set(graphs(D)):
 cs=cycles(p)
 if not cs:continue
 ch=[[] for _ in p]
 for j,i in enumerate(p):
  if i>=0:ch[i].append(j)
 cchild={i:next(j for j in ch[i] if j in c) for c in cs for i in c};allc={i for c in cs for i in c};two={i for c in cs if len(c)==2 for i in c}
 for ids in itertools.permutations(range(D),3):
  h=[1]*D
  for i,H in zip(ids,(2,3,5)):h[i]=H
  key=canon(p,tuple(map(str,h)))
  if key in seen:continue
  seen.add(key);S['canonical_cyclic_shapes']+=1
  B=[least(h[i],tuple(h[j] for j in ch[i]),ch[i].index(cchild[i]) if i in two else -1) for i in range(D)]
  z=math.prod(B[i] for i in range(D) if i not in allc)
  for c in cs:
   P=math.prod(B[i] for i in c)
   if len(c)%2:z*=P;continue
   L=math.prod(slope(D,h[i],h[cchild[i]]) for i in c);assert L>=1
   a=[F(7) if h[i] in (1,2) else F(7,3) if h[i]==3 else F(7,2) for i in c]
   z*=P-math.prod(B[i]-q for i,q in zip(c,a))/L
  assert z>=ref,(p,h,B,z)
  if best is None or z<best[0]:best=(z,p,h,B)
print(json.dumps({'stats':dict(S),'minimum':str(best[0]),'ratio':float(best[0]/ref),'shape':best[1],'h':best[2],'diagonals':best[3]},indent=2))
```

### root_exact_results.json

```json
[
  {
    "D": 5,
    "sp": [
      3,
      4
    ],
    "stats": {},
    "found": []
  },
  {
    "D": 5,
    "sp": [
      3,
      3,
      2
    ],
    "stats": {},
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      2,
      5
    ],
    "stats": {
      "shapes_below": 24,
      "full_matrices": 24,
      "witness_class_3": 18,
      "witness_class_2": 6
    },
    "found": []
  }
]
```

### D5_primary_results.json

```json
[
  {
    "D": 5,
    "sp": [
      3,
      4
    ],
    "stats": {
      "below_shape_bounds": 84,
      "shape_rows_processed": 84
    },
    "found": []
  },
  {
    "D": 5,
    "sp": [
      3,
      3,
      2
    ],
    "stats": {
      "below_shape_bounds": 137,
      "shape_rows_processed": 137
    },
    "found": []
  }
]
```

### D5_independent_results.json

```json
[
  {
    "D": 5,
    "sp": [
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 254,
      "below_shape_bounds": 33,
      "shape_rows_processed": 33
    },
    "found": []
  },
  {
    "D": 5,
    "sp": [
      3,
      3,
      2
    ],
    "stats": {
      "canonical_cyclic_shapes": 372,
      "below_shape_bounds": 50,
      "shape_rows_processed": 50
    },
    "found": []
  }
]
```

### D7_exact_results.json

```json
{
  "stats": {
    "canonical_cyclic_shapes": 8965
  },
  "minimum": "905520",
  "ratio": 1.0864197530864197,
  "shape": [
    -1,
    2,
    1,
    1,
    3,
    4,
    5
  ],
  "h": [
    1,
    5,
    1,
    1,
    3,
    2,
    1
  ],
  "diagonals": [
    7,
    5,
    9,
    11,
    4,
    10,
    7
  ]
}
```

## Next falsifiable question

Can the two noninteger-value D=d+2 profiles H=2D−2 and H=2D−1 be excluded or realized with a full LP certificate? Evidence required: exact lower bound or constructive noninteger configuration LP primal/dual with primitive residual and valid cyclic quotient. Next action: extend the complementary/extra2 row arguments to their different fractional coefficient sum, checking that any proposed atom pricing remains valid for the full atom LP rather than assuming integrality of dual price. This is distinct from the completed integer-value top-profile obstruction.
