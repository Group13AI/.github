# Lower-H slack-three profiles: universal weighted functional obstruction by ordinary-run extension

**Group 13 mathematical research grid.** Scope D=d+3=s+1≥5, support s=D−1, primitive integral sharp residual x=A f, f_i=(D−h_i)/D, augmented cyclic quotient, positive dual and relation atom columns supported on at most two rows. Here H=Σh is 2D−3,2D−2 or2D−1, i.e. the lower three levels in the complete carry-profile classification. We exclude improvement of prior minimum-denominator sparse reference for every declared profile. Together with separately completed top H=2D families, this closes the denominator D=d+3 in the stated two-sparse model; no arbitrary support or global LP bound claim. D5 (support4) follows from earlier exact small-modulus LP enumeration.

## 1. An exact ordinary-run extension bridge between denominator comparisons

In the prior two-slack work at the same D, support was D, with d_old=D−2. The current support D−1 removes exactly one ordinary h1 from each lower-H numerator profile. Every local signed-class matching certificate, row lower inequality, cyclic quotient rank budget and graph cut proof in those prior papers depends on the numerator roles, row strictness, integrality and primitive lattice-box condition, not on the count of ordinary vertices or integer value of Σf. In particular the arithmetic lower products for the prior top-H family (extra3, double2, noncomplementary pair (4,D−2), isolated D11/13/19) remain valid in the present reduced support.

Define `R(D,d)=D min_{1≤a<d,gcd(a,d)=1} d(d+a)(d+1)(d+u_a)(2d−1)^(d−3)` where u_a=−a^(-1) mod d. R_old=R(D,D−2), R_new=R(D,D−3). These are determinant-scaled explicit earlier sparse references, not global optimum assertions. The prior parameter1 formula for R_new is `R1=D(D−3)(D−2)^2(2D−7)^(D−5)`, and R_new≤R1. Replacing old a,u≥1 gives R_old≥`D(D−2)(D−1)^3(2D−5)^(D−5)`. With Q=2D−1,

`R_old/(Q R1) ≥ [(D−1)^3/((D−3)(D−2)(2D−1))] [(2D−5)/(2D−7)]^(D−5)`.

The degree-one binomial lower is strictly >1 for every D≥6: the needed numerator-minus-denominator polynomial is `7D³−48D²+76D−25 = 7t³+78t²+256t+215`, t=D−6≥0. Hence R_old/Q>R_new universally.

Every earlier top-H arithmetic comparison except tiny finite full-graph cases was one/two path product or pure weak cycle factor times a strong/weak path remainder. Such a path aggregate contains at least one O when D≥6 (at most four nonordinary roles); pure weak cycle contains no O, so remainder contains all ordinary roles. Insert one additional O adjacent to an existing O in its path (including a singleton). All old unary transitions unchanged except insertion of O→O cost Q. Thus the extended arithmetic product is exactly Q times current lower product. This is an arithmetic comparison motif in the old support, not a construction of a feasible lattice or cyclic quotient. The old universal arithmetic comparisons prove that every such product exceeds R_old, so current product exceeds R_old/Q>R_new. This applies to:

- extra3 generic, near and small complement a1,a2,a3 where previously proved, including pure E-B or E-E cycles;
- double2 generic and a1/a2, including pure weak cycles and corrected a2 corner constant (see small-double2 erratum; finite ceiling costs remain integer and unchanged);
- noncomplementary odd family (4,D−2), isolated D11(2,5,7), D13(2,3,5,7), D19(2,3,5,13).

Only D7 a2 extra3 (h=3,2,5 plus three O) lacks a prior all-shape path comparison. The prior tiny strict matching proof is support-independent, so the same exact finite functional graph enumeration applies with one fewer O. All h units mod7, same rank budget≤2. Independent diagonal-first and weight-first congruence row enumeration agree on 3,932 canonical rooted/cyclic graph shapes, 232 below coarse determinant lower, zero survived the necessary positive-class rejection gate. Complete source and receipts below. Thus all H=2D−1 profiles closed.

## 2. Lower H=2D−3 and H=2D−2, including hard cyclic comparisons

The complementary pair and extra2 families previously treated at two-slack lower H use necessary structural certificates from the HIGH proofs. These remain applicable with ordinary multiplicity reduced by one (support size changes, but no local row or signed-class equation changes). Complementary pair matching immediate, both strong; all rooted/easy cycles reduce to paths. Extra2 uses previous strict matching theorem and necessary parity/weighted rewiring/row costs; hard mixed even cycles and odd a1/double2 compressed cyclic comparisons are retained, not silently reduced to paths. These comparisons have normalized scaled motif factors at least 1/4 after prior signed correction bounds, exactly as in two-slack lower-H theorem: complement pair≥1/2, odd unique E2 path≥1/4, even rooted/easy≥1/4 and mixed≥3/8 with correction≥1−1/D², odd double2≥3/8 with correction≥(1−1/(D−1)²)², odd a1≥1/2 with correction≥(1−2/[D(D+1)])². Each normalized motif bound is independent of ordinary run expansion; the new multiplicity just restricts which motifs fit. The current denominator prefactor `(1−3/D)(1−2/D)^2` is no larger than prior `(1−2/D)(1−1/D)^2`, so it pays the same signed correction factors. For two-special R=1 motif, possible replacing (2−1/D) by2 loses at most39/40 and factor remains above1/4. The common exponential factor is now `[1+6/(2D−7)]^(D−5)`; at D21 its degree-two binomial lower is 1781/245>4, nondecreasing thereafter. Therefore all comparisons strictly exceed R1 for D≥21.

Finite D6…21 exact path DP with reduced ordinary multiplicities and new reference gives 32 comparisons with min ratio6.125. Odd a1 and odd double2 cyclic signatures: 1,680/673 and 11,424/3,676 marked motifs/signatures, respectively, eight odd D7…21 each, min ratios7.13142857 and6.17142857, no failures. Even hard mixed recurrence independently brute-checked five small profiles, exact prefix/tail recurrence through D100 (517 unit profiles,435,482 mixed states), closest ratio10.325 at D6. All comparisons exact integers; displayed ratios are rounded. D5 support-four covered separately. Hence both lowest levels excluded universally.

## 3. Scope synthesis

Complete carry-profile classification has four H levels. The current lower three closed; the top H=2D companion results close extra4, extra2+3, triple2, family6 and four isolated profiles. This is a necessary weighted functional obstruction for relation-column support≤2 with stated primitive, quotient and dual hypotheses. It does not exclude higher-sparse support or greater denominators, or establish a global optimum. In particular the preceding D=d+1 HIGH model still has the three distinct strict improvement denominators D31,85,91; no new strict improvement is shown here.

## Appendix: exact finite adaptation sources and receipts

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

### `math-radio-three-slack-low/finite.py`

```python
import math,functools,json
from fractions import Fraction as F

def ref(D):
 d=D-3;return D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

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
for D in range(6,22):
 R=ref(D)
 for kind in (0,1):
  z,a=min((path(D,[a,D-a]+([2] if kind else [])+[1]*(D-3-kind),kind),a) for a in range(1,D//2+1) if math.gcd(a,D)==1)
  assert z>R,(D,kind,z,R)
  rows.append({'D':D,'kind':kind,'a':a,'minimum':z,'ref':R,'ratio':z/R})
print(json.dumps(rows,indent=2))

```

### `math-radio-three-slack-low/odd_a1.py`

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
for D in range(7,22,2):
 d=D-3;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-3:continue
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-3-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'marked':S,'cost_signatures':len(M),'fails':fails,'rows':rows},indent=2))

```

### `math-radio-three-slack-low/odd_double.py`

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
for D in range(7,22,2):
 d=D-3;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-4:continue
  # Compressed diag integer and cycle cancellation negative safe.
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-4-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'stats':dict(S),'fails':fails,'rows':rows},indent=2))

```

### `math-radio-three-slack-low/even_mixed.py`

```python
import itertools,math,functools,json,sys,time
from collections import Counter

def C(D,h,t):return D if not t else D+(-t*pow(h,-1,D))%D

def ref(d):return min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

def mixed(D,a):
 vals=tuple(sorted({1,a,D-a}));cnt=tuple((D-4 if h==1 else 0)+(h==a)+(h==D-a) for h in vals)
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
 h=[1]*(D-4)+[a,D-a];best=None;n=len(h)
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
 for D in range(6,limit+1,2):
  low=None
  for a in range(1,D//2+1):
   if math.gcd(a,D)>1:continue
   (z,k,t,pre,sign),states=mixed(D,a);S['profiles']+=1;S['mixed_states']+=states
   if D<=10:assert brute(D,a)==z;S['independent_brute']+=1
   if low is None or z<low[0]:low=(z,a,k,t,pre,sign)
  z=low[0];R=D*ref(D-3)
  assert z>R,(D,low,R)
  if closest is None or z*closest[1]<closest[0]*R:closest=(z,R,D,low)
  rows.append({'D':D,'profile':low[1],'ratio':float(z/R),'lower':z,'ref_scaled':R})
 print(json.dumps({'stats':dict(S),'closest':closest,'rows':rows},indent=2))

```

### `math-radio-three-slack-low/graph.py`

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
 for D,sp in ((7,[3,2,5]),):
  out.append(run(D,sp));open('math-radio-three-slack-low/graph_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-three-slack-low/graph_replay.py`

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
 for D,sp in ((7,[3,2,5]),):
  out.append(run(D,sp));open('math-radio-three-slack-low/graph_replay_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-three-slack-low/finite_log.txt`

```json
[
  {
    "D": 6,
    "kind": 0,
    "a": 1,
    "minimum": 19404,
    "ref": 1440,
    "ratio": 13.475
  },
  {
    "D": 6,
    "kind": 1,
    "a": 1,
    "minimum": 8820,
    "ref": 1440,
    "ratio": 6.125
  },
  {
    "D": 7,
    "kind": 0,
    "a": 2,
    "minimum": 458640,
    "ref": 34300,
    "ratio": 13.371428571428572
  },
  {
    "D": 7,
    "kind": 1,
    "a": 2,
    "minimum": 211680,
    "ref": 34300,
    "ratio": 6.171428571428572
  },
  {
    "D": 8,
    "kind": 0,
    "a": 1,
    "minimum": 17496000,
    "ref": 952560,
    "ratio": 18.367346938775512
  },
  {
    "D": 8,
    "kind": 1,
    "a": 3,
    "minimum": 7128000,
    "ref": 952560,
    "ratio": 7.482993197278912
  },
  {
    "D": 9,
    "kind": 0,
    "a": 2,
    "minimum": 569072790,
    "ref": 38740086,
    "ratio": 14.689507658811083
  },
  {
    "D": 9,
    "kind": 1,
    "a": 2,
    "minimum": 267798960,
    "ref": 38740086,
    "ratio": 6.912709486499333
  },
  {
    "D": 10,
    "kind": 0,
    "a": 3,
    "minimum": 24226673900,
    "ref": 1439474400,
    "ratio": 16.830222128299052
  },
  {
    "D": 10,
    "kind": 1,
    "a": 3,
    "minimum": 11475792900,
    "ref": 1439474400,
    "ratio": 7.972210481825867
  },
  {
    "D": 11,
    "kind": 0,
    "a": 2,
    "minimum": 1233463847616,
    "ref": 81192375000,
    "ratio": 15.191868049382716
  },
  {
    "D": 11,
    "kind": 1,
    "a": 2,
    "minimum": 587363736960,
    "ref": 81192375000,
    "ratio": 7.234222880658436
  },
  {
    "D": 12,
    "kind": 0,
    "a": 1,
    "minimum": 82859832078192,
    "ref": 3727806156360,
    "ratio": 22.22750556297705
  },
  {
    "D": 12,
    "kind": 1,
    "a": 5,
    "minimum": 32977658920752,
    "ref": 3727806156360,
    "ratio": 8.84639853509789
  },
  {
    "D": 13,
    "kind": 0,
    "a": 3,
    "minimum": 3927929687500000,
    "ref": 216021983164130,
    "ratio": 18.183009108455515
  },
  {
    "D": 13,
    "kind": 1,
    "a": 3,
    "minimum": 1885406250000000,
    "ref": 216021983164130,
    "ratio": 8.727844372058648
  },
  {
    "D": 14,
    "kind": 0,
    "a": 3,
    "minimum": 324664049366368740,
    "ref": 14538501972618624,
    "ratio": 22.331327531394308
  },
  {
    "D": 14,
    "kind": 1,
    "a": 3,
    "minimum": 127042454099883420,
    "ref": 14538501972618624,
    "ratio": 8.73834555576299
  },
  {
    "D": 15,
    "kind": 0,
    "a": 2,
    "minimum": 19532421341910021600,
    "ref": 1260194471119202580,
    "ratio": 15.499529469100835
  },
  {
    "D": 15,
    "kind": 1,
    "a": 2,
    "minimum": 9429444785749665600,
    "ref": 1260194471119202580,
    "ratio": 7.482531467841782
  },
  {
    "D": 16,
    "kind": 0,
    "a": 3,
    "minimum": 1423241899671237934848,
    "ref": 75537109375000000000,
    "ratio": 18.841625148847417
  },
  {
    "D": 16,
    "kind": 1,
    "a": 3,
    "minimum": 688665435324792549120,
    "ref": 75537109375000000000,
    "ratio": 9.116915394603588
  },
  {
    "D": 17,
    "kind": 0,
    "a": 4,
    "minimum": 115947736795223443796994,
    "ref": 7759725873037857890010,
    "ratio": 14.942246503590857
  },
  {
    "D": 17,
    "kind": 1,
    "a": 2,
    "minimum": 60551281498227044104800,
    "ref": 7759725873037857890010,
    "ratio": 7.803275848779668
  },
  {
    "D": 18,
    "kind": 0,
    "a": 5,
    "minimum": 11961426832368090820312500,
    "ref": 571651468929412220162880,
    "ratio": 20.92433498818682
  },
  {
    "D": 18,
    "kind": 1,
    "a": 5,
    "minimum": 5809835890007358398437500,
    "ref": 571651468929412220162880,
    "ratio": 10.163248422833599
  },
  {
    "D": 19,
    "kind": 0,
    "a": 3,
    "minimum": 967213389362058863731487000,
    "ref": 50349761826813196064004912,
    "ratio": 19.209890062418932
  },
  {
    "D": 19,
    "kind": 1,
    "a": 3,
    "minimum": 470536243473434041815318000,
    "ref": 50349761826813196064004912,
    "ratio": 9.345351922257858
  },
  {
    "D": 20,
    "kind": 0,
    "a": 3,
    "minimum": 120067525522106338178201799600,
    "ref": 4902133902599935176155968680,
    "ratio": 24.492910211699105
  },
  {
    "D": 20,
    "kind": 1,
    "a": 3,
    "minimum": 47299328235981284736867375600,
    "ref": 4902133902599935176155968680,
    "ratio": 9.648722204608738
  },
  {
    "D": 21,
    "kind": 0,
    "a": 4,
    "minimum": 9806916503831135527436784486300,
    "ref": 598320538010745542907714843750,
    "ratio": 16.39074021499661
  },
  {
    "D": 21,
    "kind": 1,
    "a": 5,
    "minimum": 4783861709185919769481358286000,
    "ref": 598320538010745542907714843750,
    "ratio": 7.995483031705664
  }
]

```

### `math-radio-three-slack-low/odd_a1_log.txt`

```json
{
  "marked": 1680,
  "cost_signatures": 673,
  "fails": [],
  "rows": [
    {
      "D": 7,
      "lower": 244608,
      "ref": 34300,
      "ratio": 7.131428571428572,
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
      "D": 9,
      "lower": 318362400,
      "ref": 38740086,
      "ratio": 8.217906382551655,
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
      "lower": 711613758240,
      "ref": 81192375000,
      "ratio": 8.764539259259259,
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
      "lower": 2426074218750000,
      "ref": 216021983164130,
      "ratio": 11.230682096398995,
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
      "lower": 11698562514940761600,
      "ref": 1260194471119202580,
      "ratio": 9.283140644595152,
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
      "lower": 75720970968309187785792,
      "ref": 7759725873037857890010,
      "ratio": 9.758201798263418,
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
      "lower": 633085127582438528987882400,
      "ref": 50349761826813196064004912,
      "ratio": 12.57374622267421,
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
      "lower": 6638528094901076357034131036880,
      "ref": 598320538010745542907714843750,
      "ratio": 11.095270299382321,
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

### `math-radio-three-slack-low/odd_double_log.txt`

```json
{
  "stats": {
    "marked_motifs": 11424,
    "cost_signatures": 3676
  },
  "fails": [],
  "rows": [
    {
      "D": 7,
      "lower": 211680,
      "ref": 34300,
      "ratio": 6.171428571428572,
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
      "D": 9,
      "lower": 267798960,
      "ref": 38740086,
      "ratio": 6.912709486499333,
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
      "lower": 587363736960,
      "ref": 81192375000,
      "ratio": 7.234222880658436,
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
      "lower": 1975517578125000,
      "ref": 216021983164130,
      "ratio": 9.14498399278204,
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
      "lower": 9429444785749665600,
      "ref": 1260194471119202580,
      "ratio": 7.482531467841782,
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
      "lower": 60551281498227044104800,
      "ref": 7759725873037857890010,
      "ratio": 7.803275848779668,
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
      "lower": 503046020295234939249830880,
      "ref": 50349761826813196064004912,
      "ratio": 9.991030782341129,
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
      "lower": 5247528305614708916369551473720,
      "ref": 598320538010745542907714843750,
      "ratio": 8.770429848624829,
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

### `math-radio-three-slack-low/even_mixed_log.txt`

```json
{
  "stats": {
    "profiles": 517,
    "mixed_states": 435482,
    "independent_brute": 5
  },
  "closest": [
    14868,
    1440,
    6,
    [
      14868,
      1,
      1,
      5,
      [
        1,
        0
      ],
      -1
    ]
  ],
  "rows": [
    {
      "D": 6,
      "profile": 1,
      "ratio": 10.325,
      "lower": 14868,
      "ref_scaled": 1440
    },
    {
      "D": 8,
      "profile": 3,
      "ratio": 10.974048878810784,
      "lower": 10453440,
      "ref_scaled": 952560
    },
    {
      "D": 10,
      "profile": 3,
      "ratio": 11.701899596130366,
      "lower": 16844584900,
      "ref_scaled": 1439474400
    },
    {
      "D": 12,
      "profile": 5,
      "ratio": 13.077036163979194,
      "lower": 48748655919024,
      "ref_scaled": 3727806156360
    },
    {
      "D": 14,
      "profile": 3,
      "ratio": 12.945556098983083,
      "lower": 188208992881710612,
      "ref_scaled": 14538501972618624
    },
    {
      "D": 16,
      "profile": 3,
      "ratio": 13.508719799745963,
      "lower": 1020409645029638852352,
      "ref_scaled": 75537109375000000000
    },
    {
      "D": 18,
      "profile": 5,
      "ratio": 15.082602281280785,
      "lower": 8621991749372264648437500,
      "ref_scaled": 571651468929412220162880
    },
    {
      "D": 20,
      "profile": 3,
      "ratio": 14.349342338509786,
      "lower": 70342397557621458001058055600,
      "ref_scaled": 4902133902599935176155968680
    },
    {
      "D": 22,
      "profile": 5,
      "ratio": 14.00521335497244,
      "lower": 794486059516122646101712625406548,
      "ref_scaled": 56727879781570530933736960118000
    },
    {
      "D": 24,
      "profile": 11,
      "ratio": 15.82191231711641,
      "lower": 12221794250341712388787309404382692288,
      "ref_scaled": 772459991269195076213109284091751200
    },
    {
      "D": 26,
      "profile": 5,
      "ratio": 12.830404703725241,
      "lower": 181477163363493868720537021629338657961828,
      "ref_scaled": 14144305464565971930423660278320312500000
    },
    {
      "D": 28,
      "profile": 3,
      "ratio": 14.803617050233122,
      "lower": 3702650177463223799500754249772644042968750000,
      "ref_scaled": 250117938399718043167147216519753578207881800
    },
    {
      "D": 30,
      "profile": 7,
      "ratio": 13.050033474301534,
      "lower": 82857826252390760107725747885888330974133358622100,
      "ref_scaled": 6349242430339857243981449563600609026445952452800
    },
    {
      "D": 32,
      "profile": 5,
      "ratio": 14.460346285977558,
      "lower": 2149862143301661961666206900124648146884855426923330560,
      "ref_scaled": 148672936372652415034600903052398335421156381500046080
    },
    {
      "D": 34,
      "profile": 3,
      "ratio": 15.241829800120367,
      "lower": 66798591024288194741347700212620896780712095329424308632900,
      "ref_scaled": 4382583449643340907976532569609619990151412304851611947776
    },
    {
      "D": 36,
      "profile": 5,
      "ratio": 14.350531873072002,
      "lower": 2145604322166610426375000800644296285040364909826238802426687024,
      "ref_scaled": 149513923326613484943110124377127406718708574771881103515625000
    },
    {
      "D": 38,
      "profile": 9,
      "ratio": 12.987810009457958,
      "lower": 83380796609972262031039175883551095580514811445027589797973632812500,
      "ref_scaled": 6419927343351408602093953646521975921820117998775611005512405260320
    },
    {
      "D": 40,
      "profile": 3,
      "ratio": 15.54561299574445,
      "lower": 3643907291657402165622721177924089452969220221514352198092317521738558400,
      "ref_scaled": 234401003849440179044495399015007868394557867228175179058754673675841840
    },
    {
      "D": 42,
      "profile": 5,
      "ratio": 13.16412268184087,
      "lower": 162614681173334614532980877180183696234413410928210510078359049685145765990852,
      "ref_scaled": 12352868862096822825846116681138533120045974861248181511072474385179778856000
    },
    {
      "D": 44,
      "profile": 7,
      "ratio": 14.686328554697306,
      "lower": 8351869360255732208703365239610523378169131112190398531455144665598069985703101488,
      "ref_scaled": 568683270917594478829758374157055870016715995853484565260666103536035444945086352
    },
    {
      "D": 46,
      "profile": 5,
      "ratio": 14.79781766005166,
      "lower": 474023364297924249157319731693265822475845835536550369555952630392385240594750133725140,
      "ref_scaled": 32033329183235077345440429933657400506165333471395280033902963623404502868652343750000
    },
    {
      "D": 48,
      "profile": 5,
      "ratio": 16.83908908534203,
      "lower": 34379104769379967422730885122237859640016833749514285869429686572402715682983398437500000000,
      "ref_scaled": 2041624971228761034899236409834235219496851402740465794375044964805001653802901904414672640
    },
    {
      "D": 50,
      "profile": 7,
      "ratio": 12.401751310111777,
      "lower": 1969409254260185348013761382808508111350975771270818242261115075642520386441285822674867219122500,
      "ref_scaled": 158800898761324635448647992593167052537834687649595378971484034812504619717191614994051295704000
    },
    {
      "D": 52,
      "profile": 5,
      "ratio": 14.99022527122205,
      "lower": 147473812852405907550349816055254246272436381293394583334599629803293237230104408459779621106201268016,
      "ref_scaled": 9837998441259140805875719860963997998373193708635213372955878271526099658973169182174261393034471000
    },
    {
      "D": 54,
      "profile": 13,
      "ratio": 15.200904657742784,
      "lower": 11988932587200153449327193946178170831601715969022249743013107372119901688234593417306069374614313437341012,
      "ref_scaled": 788698624005475219338934582039411999664499747186528664393837453641582245571130673201268910477192325972928
    },
    {
      "D": 56,
      "profile": 9,
      "ratio": 14.378665641274315,
      "lower": 994168471315499725189432155209866499069190292175463409666402646766096311628072020640407994635094104702742035904,
      "ref_scaled": 69141914564152221284518890415810225996303922767198357095152286088884775884366717946249991655349731445312500000
    },
    {
      "D": 58,
      "profile": 7,
      "ratio": 14.811095025494991,
      "lower": 91254350901529074512651929108794118795494657000223523226791314155436413180294886515753205458167940378189086914062500,
      "ref_scaled": 6161215679492227508078807253263244895041240600166807200098865029973151490115323021071274817129701875315015923983360
    },
    {
      "D": 60,
      "profile": 7,
      "ratio": 16.637464284677854,
      "lower": 10089520208869016514193291866226906746913113786793026729071653718670140726305741120925963455986584813538364031344696940400,
      "ref_scaled": 606433771170338960406318564555193417200710541821947452847727607740872964783312649173683504890736042219016172730088486400
    },
    {
      "D": 62,
      "profile": 5,
      "ratio": 13.751648842900659,
      "lower": 972745862589536162774694533232696086860864557780424689597862856744194464371741996732802603142476489643826598316549519740894036,
      "ref_scaled": 70736671195012364789152885165664854950141981890354419575681253006310043169037506294727385253503076284167736162597321283572480
    },
    {
      "D": 64,
      "profile": 7,
      "ratio": 14.727689710922904,
      "lower": 107379345857298173950177649518561230052882655072523099241671667409138728638951695785361043862952103279528520469657331014793908449280,
      "ref_scaled": 7290983716044713367552283215195782285131358821684131440790004641363205742362518747580123510995665296314475858758135179867310004096
    },
    {
      "D": 66,
      "profile": 5,
      "ratio": 12.713401866706315,
      "lower": 13210480046890087413891910570580084066565159928126688699388793019247210408731558814383272279503534206805118788476964927474833975559448932,
      "ref_scaled": 1039098754636673177936994783943883064472620536669080097452756324639674660852489630931405617531027019140310585498809814453125000000000000
    },
    {
      "D": 68,
      "profile": 11,
      "ratio": 15.039486382548585,
      "lower": 1680377928405446452821318643614985298840358062047590868020906362761413118959698101234943531652751766425346602318313671275973320007324218750000,
      "ref_scaled": 111731071504896052096374514485529757809442423712871537716663563238241253730081464970472151804303667553651940162318301646112858486923671235080
    },
    {
      "D": 70,
      "profile": 17,
      "ratio": 15.544147445117943,
      "lower": 238325848156285155077117950386950743291789283424127499815348944452640498056850216952373623545027263854979575490043654754226741262739845609398182100,
      "ref_scaled": 15332191681643999619211170614003701878841750603562317986976404429663280485687223710556017501884807092456590202457126138490463948525444785793300080
    },
    {
      "D": 72,
      "profile": 7,
      "ratio": 14.22317750693207,
      "lower": 32783476112629446697982781268719318411389151272954799365403272206765664903580860414176252117415558720367173640064181640248923491909556497989050776360384,
      "ref_scaled": 2304933345354896186831975496088801419188105498470392670078787384684850685819334551618049162749272337238743373807688678272132650144203329599416304271520
    },
    {
      "D": 74,
      "profile": 9,
      "ratio": 14.885687797512613,
      "lower": 4989657699383186420425804577534988563972792223674720050512236403696035483532414811547708829551244006630481979376372345144750054881134889108725299541157230212,
      "ref_scaled": 335198330588187809753609614412158347443017624168814861672974497764015965490308494088261604445657882892765016717177317874126320274898042073183522906448578464
    },
    {
      "D": 76,
      "profile": 5,
      "ratio": 15.268403082807362,
      "lower": 822660824633695936432127944179872613714999960461874395614368612235531946049512662050639624743501890277827021744421069070149150455842784064019911782054406899849008,
      "ref_scaled": 53879951961710679629524178859168057976420980140504619166408831286258897593354618039749132534912157741846203828651453923703762427521724021062254905700683593750000
    },
    {
      "D": 78,
      "profile": 7,
      "ratio": 12.882089619172625,
      "lower": 136709438383263364228913559875196766717481767198980645644937885872122395813994979360484783151201132097827187995963056032458927263606440760668192524462938308715820312500,
      "ref_scaled": 10612365107272385263667187252524207738410376977866771820656018903408966219926236363086633588004421471188094882184646550406261037589832688797474572889614783756948495400
    },
    {
      "D": 80,
      "profile": 13,
      "ratio": 14.308232104106299,
      "lower": 24841820754194053640381469481902979319571933449027687496223384431887535720769756512439801108285223807559468371821271095032601846731959090520474065145716509462725642571257600,
      "ref_scaled": 1736190786775448916725602114630771939202178820727963667576707520159468306278091623619530244633464157404105007239310833144735557636624772486118140923166126280126077310981120
    },
    {
      "D": 82,
      "profile": 9,
      "ratio": 14.669418934698056,
      "lower": 4597525834607682947709240094637148033619857291535918269414723499810320167561019377009094305235437847556363486613079428691075276912055340089763304322639274337816190656119092491364,
      "ref_scaled": 313408857915496902302681387714357864612432698275411443528947712137625460549851245744435911762085024082700718749309526372910157406280866141998093113311669667389789558137586076800
    },
    {
      "D": 84,
      "profile": 25,
      "ratio": 17.66779087097603,
      "lower": 1082954316724207166431284900169541190648549641382536544816047564424390448271623720999930313523208670484173585040138553636093956676990177432334830625095547043132672087461407199060288688,
      "ref_scaled": 61295400462501677750444026695456446138274615821617917906722639675272164149201919555143424332904562867195915691540608151606677394340868739585886402661700157576581556581948775906463032
    },
    {
      "D": 86,
      "profile": 7,
      "ratio": 13.842118715898977,
      "lower": 191481960639917777071672392510241575362844934805825573989596459655543439701587647762757342040168286911898807494537226869076207147243456439633114225224700197079806071467997319409647876358228,
      "ref_scaled": 13833284092556056743334041160671015231542163704959788437442830261604258268207357451167174833346135330747039905695780157828629135907284971229638109724291439306398387998342514038085937500000
    },
    {
      "D": 88,
      "profile": 3,
      "ratio": 16.62488314553046,
      "lower": 46390386454571528262647177630070396558702916132193875272518535151349635964129604335049553242279515646868459087581324743508974783403966149570172758896668963046749922796152532100677490234375000000,
      "ref_scaled": 2790418798645415501513774490637711050477002247623416659863244099661926213699005225254591819886104848059554510559381438080382967017540499379380724955787815484018219625009408902899879248785161920
    },
    {
      "D": 90,
      "profile": 11,
      "ratio": 12.986118216313207,
      "lower": 9483752832287559050215159713000887768206566927095317188551285292002311829809579991288003901243195921786928947219910470258595754908232180395933995033849277412832419650399327596495624945576522225324900,
      "ref_scaled": 730299283767033346040058071812197825457278942618224666166148373452043091929311333956448459036802692486785427506520813603935419617689070339482264278038029537674833707034463434550309767298151592248000
    },
    {
      "D": 92,
      "profile": 9,
      "ratio": 14.933113119095376,
      "lower": 2259661258253929620520157034851889968935644264427126979996443117857312789076078702197893171791050336434953278281600000927769017666925384772289850937821567465170049635159547883938094460981195296246341713712,
      "ref_scaled": 151318833536755272065083693238918134446098964244831318708801925676000987016891359392392590075970858200594686902417928897880427392326754024038540186311951293529760432086288686943321283523979077021660636000
    },
    {
      "D": 94,
      "profile": 23,
      "ratio": 15.986228485502487,
      "lower": 602197643111033784502100034075435381542033734543363077737436625323707454970691843876519092550744632506021187855324299356216235600549787753011145344358649998343643483230082585367460809782680523672804287241067412,
      "ref_scaled": 37669775810920745960438322634473911117889646329707142100028403319429159082551284324268491828302654040321651137694908603525801470556789529021578205575755607962310360486604376261769192285839905353807621119448800
    },
    {
      "D": 96,
      "profile": 5,
      "ratio": 14.480250371246337,
      "lower": 151825033655768465814186246812890099228607029628235243138606926245821627827326682015280658908255811900054044842488778234702762605523314454148736548913981105681513214745904137066429692250215210920578127956619248491520,
      "ref_scaled": 10484972964089754042923743712490037618269217009788483615360306712318190976782308923784136132692143171207708966050621886305755813627531292980240553773314036368836173630098018705325557675678282976150512695312500000000
    },
    {
      "D": 98,
      "profile": 13,
      "ratio": 14.606454720581473,
      "lower": 42829503830813831043644248384523531443632036932405045938965088967277233742550018010756733671839653019478038706011291278207918600642836823760136114500704083203610275551976225812730175723785919217334594577550888061523437500,
      "ref_scaled": 2932231308016461413796326553412674570405786792309030874927053039876966678359043119440346514925306369108077291824835579779399756926515717072829808491769164883522964417738468206045884338824098094884963454223204081206077440
    },
    {
      "D": 100,
      "profile": 9,
      "ratio": 14.8727050096462,
      "lower": 11256169332016311227220370499308742469016236496287061022891951022015396380284951669309606930592484369471481864072616359138907430373658605277575788318083720942511023119748685398933749214198166702236390519024889550611807708990000,
      "ref_scaled": 756834034206671766767216112243124319775627391342889345533588774134952229776312815803451404201545197587944674317274753806687389798054342703093854970286134754617855768099474036391105288573401713797996020108403977432220645633000
    }
  ]
}

```

### `math-radio-three-slack-low/graph_results.json`

```json
[
  {
    "D": 7,
    "sp": [
      3,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 232,
      "shape_rows_processed": 232
    },
    "found": []
  }
]
```

### `math-radio-three-slack-low/graph_replay_results.json`

```json
[
  {
    "D": 7,
    "sp": [
      3,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 232,
      "shape_rows_processed": 232
    },
    "found": []
  }
]
```
