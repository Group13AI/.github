# Exact weighted rooted-forest obstruction for the isolated two-slack carry profiles

**Group 13 mathematical research grid.** Scope: D=d+2=s, the three isolated carry-cover profiles D11 `{2,5,7,1^8}`, D13 `{2,3,5,7,1^9}`, D19 `{2,3,5,13,1^15}`; primitive residual x=A f, exact augmented cyclic quotient, positive integer offdiagonal weights, columns with at most two nonzero rows, and rooted (acyclic) functional topology after strict witness matching. We prove no such weighted rooted forest has modulus smaller than the known preceding minimum-denominator sparse reference. We also prove the assumed matching exists for these three profiles, without any support restriction. Cyclic topologies remain open; no determinant result for dense matrices. No live or archived data.

## 1. Matching is automatic for these profiles

Every relation column needs a strict witness row A_ij>x_i (otherwise the nonzero balanced column is contained in primitive x, hence equals x, impossible by invertibility and strictly fractional f). A row can strictly witness two columns only if their f-sum<1, equivalently their h-sum>D. At D13 and D19 no pair of numerators sums above D, hence all witnesses are distinct and a matching exists. At D11 only the pair h5,h7 can overlap. If matching fails, their witness sets must both be the same singleton row r, with all other witness choices distinct.

At D11 take class j=9 with λ_5=−1/11, λ_7=3/11, λ_2=4/11, λ_O=2/11. These are congruent to 9f modulo integers and componentwise ≤f. Thus y=Aλ is an integral balanced vector ≤x, neither zero nor x by invertibility. Primitivity forces some negative row. At shared r put M,N for h5,h7 coefficients, E for h2 coefficient, O for sum ordinary coefficients. The strict h7 witness gives `6M+4N+9E+10O≤11N−11`, hence M<7N/6. Therefore `11 y_r=−M+3N+4E+2O>0`. Negative row t must differ from r and contain h5 with coefficient W. Since y_t is a negative integer and every other λ numerator ≥2, `W≥11+2Σ_(other columns)A_tj`. The original f5=6/11 and all other fractions ≤10/11 imply `x_t≤6W/11+(10/11)(W−11)/2=W−5<W`. Thus t is another strict h5 witness, contradiction to failure of matching. This support-independent argument covers all three isolated profiles; subsequent graph proof explicitly uses the ≤2-row column restriction.

## 2. Positive-class primitivity gate

For each class j=2,…,D−1, test only the nonnegative fractional coordinate vector `λ_i=(-j h_i mod D)/D`, rather than all signed integer shifts. It is congruent to j f modulo integers, so y=Aλ lies in the balanced lattice. Because A≥0, y≥0. Since each profile includes ordinary numerator one, f has exact denominator D and this class differs from classes 0,1; y cannot equal 0 or x by invertibility. Therefore a primitive residual must have at least one row with y_i>x_i **for every** such class. This is a necessary test; passing it is not sufficient for primitivity.

Write `δ_h(j)=(-j h mod D)−(D−h)`. In row with diagonal B, incoming weights W and child numerators k, class j is rejected exactly when `B δ_h(j)+Σ W δ_k(j)>0`. For an ordinary row h=1, δ_1=1−j<0. Every child satisfies `δ_k(j)≤(j−1)(D−k)` because the residue `j(D−k) mod D` is at most j(D−k). The original strict witness forces `B≥D+Σ W(D−k)`; multiplying by negative δ_1 and combining the child bounds shows the row difference is at most `−D(j−1)<0`. Thus **no ordinary row can reject a positive class**, regardless of its positive weights or branching. All required rejection masks must be supplied by special rows. This avoids assuming prior complementary inverse-class diagonal bounds, which are not justified for these isolated profiles.

## 3. Complete weighted rooted shape reduction

All three D are prime and every numerator is a unit. Each leaf row of the relation matrix is zero modulo D by the row deficit congruence; adjoining x reduces rank defect at most one, and cyclic augmented quotient allows defect at most one afterward. Thus there are at most two leaves. In a rooted graph the components are one path, two paths, or one Y, because a rooted tree with L leaves has sum of branch indegree excess L−1. A nonsingular matrix with one optional offdiagonal per column gives one outgoing parent per vertex, and rooted topology means triangular after reordering, so absolute determinant equals the product of diagonals.

Reduce every ordinary row's diagonal to the arithmetic lower `D+Σ(D−k)` with incoming weights replaced by one. This cannot increase the product and removes no rejection mask (ordinary rows never reject). Delete a unary ordinary vertex receiving an ordinary child, redirecting its child to its parent or making the child root. Each deletion contributes factor Q=2D−1 to the original comparison product; parent's incoming child numerator stays ordinary and all special row child lists are unchanged. If there are K special vertices, retained ordinary vertices can only be leaves (≤2), branch (≤1) or unary recipients of special children (≤K); hence at most K+3 ordinary vertices remain. Enumerate every compressed one/two-path or Y shape up to K+min(original ordinary count,K+3) vertices, assign the K distinct special numerators to arbitrary distinct vertices, reject motifs with remaining deletable unary ordinary rows, and fill removed ordinary factors Q. This exhausts every possible arithmetic comparison signature. The signature consists of ordinary lower product O and the multiset of special row current numerator and child numerator list. A special row has zero, one or two children; in a Y only one can have two.

## 4. Exact bounded special-row mask minimization

For each special row h and child list k, allow every positive integer incoming weight vector and diagonal B satisfying the necessary strict and integral row conditions

`B h ≥ D+Σ W(D−k)`, `B h+Σ W k ≡0 mod D`.

Let m(h,k) be the smallest possible diagonal; it exists (choose weights multiples D and diagonal a sufficiently large multiple D). At a leaf m=D. For a signature the minimum arithmetic product before any primitive gate is P=O∏m. Let C=D times the exact previous minimum-denominator reference modulus. If P≥C the signature cannot improve; otherwise any actual improving row must satisfy `B≤floor((C−1)/(P/m))`. Taking the maximum of this finite cap across retained signatures gives a complete finite bound for every local row type considered. For these profiles the maximum B is only 47,155,233 respectively.

Enumerate every B up to this cap and every possible positive W vector by the congruence and strict linear inequality. Compute exact rejection mask over classes j=2,…,D−1, and retain smallest B for each identical mask. A mask contained in another with no larger B may be deleted safely: later masks combine by set union and diagonals multiply. Starting from ordinary product O and empty mask, append each special row's candidate and keep the least product for each union mask. This finite-state DP is exhaustive by induction, with all product states ≥C discarded. If the full class mask does not occur, no primitive residual under the cap exists. This is a necessary arithmetic obstruction, not a claim that any surviving comparison would realize a valid lattice.

The primary B-first enumerator and independent W-first replay (without superset Pareto pruning, applying the original row-value inequality Y>X directly instead of δ) produce exactly matching shape signatures/caps/local vector counts and no surviving full masks:

| D | compressed marked tuples | all cost signatures | below-reference signatures | local special weight vectors | surviving full masks |
|---:|---:|---:|---:|---:|---:|
|11|2,472|729|115|146|0|
|13|32,088|6,941|2,253|4,579|0|
|19|32,088|6,941|2,607|4,179|0|

The replay retains more intermediate masks, as expected when Pareto pruning is omitted. All row arithmetic, bound calculations and mask unions are exact integer operations. Ordinary expansions, ordinary weight increases and diagonal increments cannot rescue a signature: they increase determinant without contributing any rejection masks; special weight/diagonal choices were all enumerated under the rigorous product cap. Thus every weighted rooted forest in these profiles fails a necessary primitivity condition before it can improve the preceding modulus. The distinct graph case of cyclic components is not covered by this product cap because signed cycle cancellation may reduce determinant.

## Appendix: exact independently replayed forest mask certificate

### forest_gate.py

```python
import math,itertools,json,functools
from collections import Counter

def shapes(n):
 yield tuple([-1]+list(range(n-1)))
 for i in range(1,n):yield tuple([-1]+list(range(i-1))+[-1]+list(range(i,n-1)))
 for r in range(1,n-1):
  for u in range(1,n-r):yield tuple([-1]+list(range(r-1))+[r-1]+list(range(r,r+u-1))+[r-1]+list(range(r+u,n-1)))

def signatures(D,sp):
 k=len(sp);ordinary=D-k;Q=2*D-1;out=set();marked=0
 for n in range(k+1,k+min(ordinary,k+3)+1):
  for p in shapes(n):
   if len(p)!=n:raise ValueError(p)
   ch=[[] for _ in p]
   for j,i in enumerate(p):
    if i>=0:ch[i].append(j)
   for ids in itertools.permutations(range(n),k):
    h=[1]*n
    for i,H in zip(ids,sp):h[i]=H
    if any(h[i]==1 and len(ch[i])==1 and h[ch[i][0]]==1 for i in range(n)):continue
    O=Q**(ordinary-(n-k))*math.prod(D+sum(D-h[j] for j in ch[i]) for i in range(n) if h[i]==1)
    rows=tuple(sorted((h[i],tuple(sorted(h[j] for j in ch[i]))) for i in range(n) if h[i]!=1));out.add((O,rows));marked+=1
 return out,marked

def run(D,sp):
 d=D-2;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();M={}
 delta={j:{h:(-j*h)%D-(D-h) for h in [1,*sp]} for j in range(2,D)};target=(1<<(D-2))-1
 def weights(h,ks,B):
  cap=B*h-D
  if not ks:
   if B*h%D==0 and cap>=0:yield ()
   return
  if len(ks)==1:
   k=ks[0];w=(-B*h*pow(k,-1,D))%D or D
   for t in range(w,cap//(D-k)+1,D):yield (t,)
  else:
   k,l=ks;inv=pow(l,-1,D)
   for w in range(1,(cap-(D-l))//(D-k)+1):
    v=(-B*h-w*k)*inv%D or D
    for t in range(v,(cap-w*(D-k))//(D-l)+1,D):yield (w,t)
 @functools.lru_cache(None)
 def first(h,ks):
  if not ks:return D
  for B in range(1,1+D*(1+len(ks)*D)):
   if next(weights(h,ks,B),None) is not None:return B
  assert False
 sig,marked=signatures(D,sp);S['marked']=marked;S['signatures']=len(sig)
 for O,rows in sig:
  P=O*math.prod(first(h,ks) for h,ks in rows)
  if P<ref:M[O,rows]=P
 S['below_reference']=len(M);Bmax={}
 for (O,rows),P in M.items():
  for h,ks in rows:
   b=first(h,ks);Bmax[h,ks]=max(Bmax.get((h,ks),0),(ref-1)//(P//b))
 S['max_diag']=max(Bmax.values())
 @functools.lru_cache(None)
 def choices(h,ks):
  opt={};lo=first(h,ks)
  if not ks:return [(lo,sum(1<<(j-2) for j in delta if delta[j][h]>0),())]
  for B in range(lo,Bmax[h,ks]+1):
   for W in weights(h,ks,B):
    S['local_weight_vectors']+=1;mask=sum(1<<(j-2) for j in delta if B*delta[j][h]+sum(w*delta[j][k] for w,k in zip(W,ks))>0)
    if mask not in opt or B<opt[mask][0]:opt[mask]=(B,W)
  return [(B,mask,W) for mask,(B,W) in opt.items() if not any(m!=mask and m|mask==m and bb<=B for m,(bb,ww) in opt.items())]
 surv=[]
 for (O,rows),P in M.items():
  dp={0:(O,[])}
  for h,ks in rows:
   nxt={}
   for mask,(v,path) in dp.items():
    for B,m,w in choices(h,ks):
     p=v*B
     if p>=ref:continue
     z=mask|m
     if z not in nxt or p<nxt[z][0]:nxt[z]=(p,path+[(h,ks,B,w)])
   dp=nxt
  S['mask_states']+=len(dp)
  if target in dp:surv.append((dp[target][0],rows,dp[target][1]));S['survivors']+=1
 print(D,dict(S),flush=True)
 if surv:print(min(surv),ref,flush=True)
 return {'D':D,'stats':dict(S),'best':min(surv) if surv else None,'ref':ref}
if __name__=='__main__':
 out=[]
 for D,sp in ((11,[2,5,7]),(13,[2,3,5,7]),(19,[2,3,5,13])):out.append(run(D,sp))
 open('math-radio-two-slack-isolated/forest_results.json','w').write(json.dumps(out,indent=2))
```

### forest_replay.py

```python
import math,itertools,json,functools
from forest_gate import signatures
from collections import Counter

def local(D,h,ks,limit):
 if not ks:
  if D<=limit:yield D,()
  return
 cap=limit*h-D
 if cap<sum(D-k for k in ks):return
 ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
 inv=pow(h,-1,D)
 for W in itertools.product(*ranges):
  burden=sum(w*(D-k) for w,k in zip(W,ks))
  if burden>cap:continue
  lo=(D+burden+h-1)//h;r=(-sum(w*k for w,k in zip(W,ks))*inv)%D
  B=lo+(r-lo)%D
  for q in range(B,limit+1,D):yield q,W

def replay(D,sp):
 d=D-2;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter()
 @functools.lru_cache(None)
 def first(h,ks):
  if not ks:return D
  lo=(D+sum(D-k for k in ks)+h-1)//h;r=(-sum(ks)*pow(h,-1,D))%D;unit=lo+(r-lo)%D
  return min(B for B,W in local(D,h,ks,unit))
 sig,marked=signatures(D,sp);S['marked']=marked;S['signatures']=len(sig)
 M={};caps={}
 for O,rows in sig:
  P=O*math.prod(first(h,ks) for h,ks in rows)
  if P>=ref:continue
  M[O,rows]=P
  for h,ks in rows:caps[h,ks]=max(caps.get((h,ks),0),(ref-1)//(P//first(h,ks)))
 S['below_reference']=len(M);S['max_diag']=max(caps.values())
 @functools.lru_cache(None)
 def masks(h,ks):
  ans={}
  for B,W in local(D,h,ks,caps[h,ks]):
   S['local_weight_vectors']+=bool(ks)
   # independent positive-fractional row comparison y_i>x_i, not delta formula
   X=B*(D-h)+sum(w*(D-k) for w,k in zip(W,ks))
   m=0
   for j in range(2,D):
    Y=B*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))
    if Y>X:m|=1<<(j-2)
   if m not in ans or B<ans[m]:ans[m]=B
  return ans
 target=(1<<(D-2))-1
 for O,rows in M:
  dp={0:O}
  for h,ks in reversed(rows):
   nex={}
   for mask,v in dp.items():
    for m,B in masks(h,ks).items():
     z=m|mask;p=B*v
     if p<ref and (z not in nex or p<nex[z]):nex[z]=p
   dp=nex
  if target in dp:S['survivors']+=1
  S['mask_states']+=len(dp)
 return {'D':D,'stats':dict(S)}
print(json.dumps([replay(D,sp) for D,sp in ((11,[2,5,7]),(13,[2,3,5,7]),(19,[2,3,5,13]))],indent=2))
```

### forest_results.json

```json
[
  {
    "D": 11,
    "stats": {
      "marked": 2472,
      "signatures": 729,
      "below_reference": 115,
      "max_diag": 47,
      "local_weight_vectors": 146,
      "mask_states": 124
    },
    "best": null,
    "ref": 3417155643330
  },
  {
    "D": 13,
    "stats": {
      "marked": 32088,
      "signatures": 6941,
      "below_reference": 2253,
      "max_diag": 155,
      "local_weight_vectors": 4579,
      "mask_states": 3583
    },
    "best": null,
    "ref": 13500037546003008
  },
  {
    "D": 19,
    "stats": {
      "marked": 32088,
      "signatures": 6941,
      "below_reference": 2607,
      "max_diag": 233,
      "local_weight_vectors": 4179,
      "mask_states": 5163
    },
    "best": null,
    "ref": 4657027207469938417348170246
  }
]
```

### forest_replay_results.json

```json
[
  {
    "D": 11,
    "stats": {
      "marked": 2472,
      "signatures": 729,
      "below_reference": 115,
      "max_diag": 47,
      "local_weight_vectors": 146,
      "mask_states": 126
    }
  },
  {
    "D": 13,
    "stats": {
      "marked": 32088,
      "signatures": 6941,
      "below_reference": 2253,
      "max_diag": 155,
      "local_weight_vectors": 4579,
      "mask_states": 3812
    }
  },
  {
    "D": 19,
    "stats": {
      "marked": 32088,
      "signatures": 6941,
      "below_reference": 2607,
      "max_diag": 233,
      "local_weight_vectors": 4179,
      "mask_states": 6715
    }
  }
]
```

## Next falsifiable question

Can the same positive-class mask gate be combined with a rigorous cycle determinant/weight bound for the isolated profiles, closing the remaining unicycle topologies or producing an actual primitive cyclic improvement? Evidence required: exact weight bounds under a signed determinant cap and a complete compressed cyclic mask enumeration, or a verified concrete lattice/kernel/dual undershoot. Next action: analyze special-only cycles that evade simple diagonal>incoming-weight ratios, bound cancellation via strict deficit ratios and exact integer congruences, then derive a safe cap for cycle rows. No weighted cyclic exclusion from rooted evidence alone.
