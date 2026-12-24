# Four noncomplementary slack-four parametric profiles: universal weighted obstruction

**Group 13 mathematical research grid.** Scope D=d+4, s=D−2, top numerator profiles `(3,4,D−2)` and `(6,D−2)` odd D≥9, `(2,6,D−3)` D≥8 coprime3, `(8,D−4)` odd D≥11, ordinary ones filling support. Primitive balanced integral residual x=A f, f=1−h/D, augmented cyclic quotient, positive dual and relation atom columns supported on at most two rows. All weighted rooted/cyclic graphs in these four ranges exceed earlier minimum-denominator sparse reference. Tiny D7 and D9 exceptions outside declared bounds remain separate, as do isolated/new small/near complementary profiles. No private target data.

## 1. Strict matching, strong B and compensation

Name B=D−a, where a=2,2,3,4 respectively, with other special roles weak. Strict witness sets cannot overlap except B with weak role h>a. Use signed inverse B class λ_B=−1/D, other g_k/D where g_k=k a^(-1) modD. For first profile g_3=(D+3)/2,g_4=2,g_O=(D+1)/2; second g_6=3,g_O=(D+1)/2; third g_6=2,g_2=2·3^(-1) modD,g_O=3^(-1) modD; fourth g_8=2,g_O=4^(-1) modD. All upper-safe in declared ranges (g≤D−k), parent-safe a g≥k (for a3,k2 g≥2). At any shared strict weak row h, with coefficient M and B coefficient N, strict gives N<hM/a≤g_h M, hence signed image positive. If a negative elsewhere, B coefficient W≥D+Σg_k W_k. Since all f numerators /g_k≤D−a, its x≤aW/D+(D−a)(W−D)/D<W, yielding alternative B strict witness not overlapping a weak strict row. Thus matching (other pairs disjoint) and strong B inverse affine `B_B≥D+Σg_k W_k`. Ordinary rows strong, weak h strict affine `[D+Σ(D−k)W]/h`. Leaf D/gcd(D,h).

Weak slopes≥1 except when B child of a role h>a. At most one such weak edge per cycle. Compensation:

- (3,4,B): h3→B slope2/3, its parent receives 3 with slope≥3/2 (h4:(D−3)/4≥3/2; B g3 or O D−3 stronger). h4→B slope1/2, parent receives4 slope≥2 except h3 at D9 where slope5/3; then next parent receives3 with slope≥6 (B or O, only two weak roles). All compensating products≥1 and strict intercepts strengthen.
- (6,B) with a2: weak slope1/3, next parent receives6 with slope≥3 (B3,O D−6≥3).
- (2,6,B) with a3: h2→B slope3/2 already safe. Weak h6→B slope1/2, next parent receives6 slope≥2 except h2 at D8 slope1; then next parent receives2 with slope≥2 (B g2 or O D−2). Weak-to-weak slopes≥1 throughout.
- (8,B) with a4: weak slope1/2, next parent receives8 slope≥2 (B2,O D−8≥3).

Every edge deletion slope times all other diagonal/weight ratios exceeds1, including in compensating triple: if delete any one of compensating rows its slope is used, all remaining ratios strictly larger than their slopes. Thus cutting cycle at attached recipient and retaining one child pays negative cycle determinant cancellation. Pure cycle containing strong row cuts there to leaf D. At branches retain weak B-child if needed, other deleted slopes≥1. Rank budget via unified p-adic argument: choose p|D whose exponent exceeds max exponent in all h. It exists because weak-role lcm respectively12,6,6,8 <D except D9/11 first case, where p3² or p11 works. Every leaf diagonal divisible by p and each component has nonzero mod-p h vector after dividing by its minimum component exponent. Thus sum max(1,leaf count)≤2. This gives one/two path arithmetic lower comparisons, except pure E/F or E/C cycle in two-weak-role cases. Such weak-only cycle slopes≥1; exact determinant lower at unit weights product unary costs−1, monotone in weights. Remainder contains B/O and cuts to one path. No claim modified graph feasible.

## 2. Exact universal and finite comparison

Normalize s0=1/D, H(O)=s0,H(B)=1−a s0,H(weak m)=m s0. Ordinary2−H(child), weak unary `(2−H(child))/m`, B unary1+g_child/D, leaf1/gcd(D,h). In each D mod3/4 class costs positive affine. Endpoint s0=0,1/20 via log concavity, compressed O-run motif scaled `2^(4−K−R) M` gives minima respectively1/12,1/6,1/12,1/8. Pure weak cycle normalized lower times scaled one-path remainder gives33/160 and8/45 for applicable profiles. The only possible correction replacing (2−s0) by2 at R=1,K=2 loses factor≤39/40. Hence ratio to explicit earlier R1=`D(D−4)(D−3)^2(2D−9)^(D−6)` at least `(39/480)[1+8/(2D−9)]^(D−6)`, degree-three monotone binomial at D21 exceeds1.404. Exact finite count-state DP for all declared scopes through D51 (22,22,29,21 profiles) compares path and pure lower to optimized prior reference, no undershoot, minimum ratios3.3039494,6.7280423,2.3047619,5.4616424. All exact Fraction/integer comparisons, rounded printed ratios only. This closes four claimed broad families.

## Appendix: exact complete source and receipts

### `math-radio-three-slack-generic/probe.py`

```python
import itertools,math,json
from fractions import Fraction as F

def motifs(sp,blocks=2):
 out=set()
 for q in set(itertools.permutations(sp)):
  for cut in (range(len(q)+1) if blocks==2 else [len(q)]):
   chunks=[q[:cut]]+([q[cut:]] if blocks==2 else [])
   for bits in itertools.product((0,1),repeat=sum(len(z)+1 for z in chunks)):
    off=0;bs=[]
    for z in chunks:
     w=tuple(v for i,k in enumerate(z) for v in (('O',k) if bits[off+i] else (k,)))+(('O',) if bits[off+len(z)] else ());off+=len(z)+1
     if w:bs.append(w)
    R=sum(z.count('O') for z in bs)
    if R:out.add((R,tuple(bs)))
 return out

def score(s,x,y,t,R,bs,extras,g,power):
 H={'O':s,'A':x,'B':1-x,**{k:s*m for k,m in extras.items()}}
 def c(a,b):
  if b=='0':return F(1,g.get(a,1))
  if a=='O':return 2-H[b]
  if a in extras:return (2-H[b])/extras[a]
  if b=='O':return 1+y if a=='A' else 2-y
  if b in extras:return 1+extras[b]*y-t[b] if a=='A' else 2-extras[b]*y+t[b]
  return 1+s
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(power-R)

def run(sp,extras,g,power,blocks=2):
 M=motifs(sp,blocks);sig={(R,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))))):bs for R,bs in M};Rmax=max(R for R,_ in sig);breaks=sorted({F(0),F(1)}|{F(j,m) for m in extras.values() for j in range(1,m)});best=None;ct=0
 for s in (F(0),F(1,20)):
  for x in (s,F(1,2)):
   for lo,hi in zip(breaks,breaks[1:]):
    t={k:int((lo+hi)*m/2) for k,m in extras.items()}
    for y in (max(lo,s),min(hi,1-s)):
     H={'O':s,'A':x,'B':1-x,**{k:s*m for k,m in extras.items()}}
     def c(a,b):
      if b=='0':return F(1,g.get(a,1))
      if a=='O':return 2-H[b]
      if a in extras:return (2-H[b])/extras[a]
      if b=='O':return 1+y if a=='A' else 2-y
      if b in extras:return 1+extras[b]*y-t[b] if a=='A' else 2-extras[b]*y+t[b]
      return 1+s
     C={(a,b):c(a,b) for a in H for b in (*H,'0')};L=math.lcm(*(z.denominator for z in C.values()));C={k:int(v*L) for k,v in C.items()};zmin=None;w=None
     for (R,edges),bs in sig.items():
      # common denominator L^(Rmax+len(sp))*2^(Rmax-power)
      z=math.prod(C[e] for e in edges)*(2*L)**(Rmax-R);ct+=1
      if zmin is None or z<zmin:zmin=z;w=(R,bs)
     z=F(zmin,L**(Rmax+len(sp))*2**(Rmax-power))
     if best is None or z<best[0]:best=(z,*w,s,x,y)
 return {'sp':sp,'g':g,'power':power,'blocks':blocks,'motifs':len(M),'signatures':len(sig),'corners':ct,'minimum':str(best[0]),'float':float(best[0]),'witness':str(best)}
if __name__=='__main__':
 out=[]
 for g in (1,2,4):out.append(run('ABF',{'F':4},{'F':g},1))
 for e,f in itertools.product((1,2),(1,3)):out.append(run('ABEF',{'E':2,'F':3},{'E':e,'F':f},0))
 for e in (1,2):out.append(run('ABEEE',{'E':2},{'E':e},-1))
 print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-parametric/probe.py`

```python
import sys,itertools,math
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for a,lab,ext,gs in [(2,'BEF',{'E':3,'F':4},[(1,1),(3,1)]),(2,'BC',{'C':6},[(1,),(3,)]),(3,'BEC',{'E':2,'C':6},[(1,1),(2,2)]),(4,'BC',{'C':8},[(1,)])]:
 def c(i,j,s,t,g):
  H={'O':s,'B':1-a*s,**{k:v*s for k,v in ext.items()}}
  if j=='0':return F(1,g.get(i,1))
  if i=='O':return 2-H[j]
  if i in ext:return (2-H[j])/ext[i]
  if j=='O':return (3+s)/2 if a==2 else (4+s)/3 if a==3 and t==2 else (5+s)/3 if a==3 else (5+s)/4 if t==2 else (7+s)/4
  k=ext[j]
  if k%a==0:return 1+F(k,a)*s
  if a==2:return (3+k*s)/2
  if a==3:return (5+2*s)/3 if t==2 else (4+2*s)/3
  assert False
 best=None
 for R,bs in motifs(lab):
  for s in (F(0),F(1,20)):
   for t in (1,2):
    for g0 in gs:
     z=math.prod(c(i,j,s,t,dict(zip(ext,g0))) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(lab)-R)
     if best is None or z<best[0]:best=(z,R,bs,s,t,g0)
 print(lab,a,best,float(best[0]),flush=True)
 if len(ext)==2:
  e,f=ext;s=F(1,20);C=(2-ext[f]*s)/ext[e]*(2-ext[e]*s)/ext[f]-s*s
  m=min(math.prod(c(i,j,s,t,{}) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(lab)-R) for R,bs in motifs('B',1) for s in (F(0),F(1,20)) for t in (1,2))
  print('pure',lab,m,C,m*C,float(m*C))

```

### `math-radio-four-slack-parametric/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[]
for a,ext,start in ((2,(3,4),9),(2,(6,),9),(3,(2,6),8),(4,(8,),11)):
 rows=[]
 for D in range(start,52):
  if math.gcd(a,D)!=1:continue
  B=D-a;d=D-4;h=[B,*ext]+[1]*(D-3-len(ext));vals=sorted(set(h));cnt=tuple(h.count(i) for i in vals)
  ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  def c(i,k):
   if k is None:return F(D,math.gcd(i,D))
   if i in ext:return F(2*D-k,i)
   return F(D+(-k*pow(i,-1,D))%D)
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
  if len(ext)==2:
   rem=list(cnt)
   for i in ext:rem[vals.index(i)]-=1
   C=c(*ext)*c(*ext[::-1])-1;pure.append(C*dp(tuple(rem),None,0,1))
  v=min(z,*pure) if pure else z
  rows.append((float(v/ref),D,str(v),ref,float(z/ref),float(min(pure)/ref) if pure else None))
 bad=[r for r in rows if r[0]<=1];out.append({'a':a,'ext':ext,'profiles':len(rows),'min':min(rows),'bad':bad});print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-parametric/probe_log.txt`

```text
BEF 2 (Fraction(1, 12), 4, (('O', 'E', 'O', 'B', 'F', 'O'), ('O',)), Fraction(0, 1), 1, (1, 1)) 0.08333333333333333
pure BEF 3/4 11/40 33/160 0.20625
BC 2 (Fraction(1, 6), 3, (('O',), ('O', 'B', 'C', 'O')), Fraction(0, 1), 1, (1,)) 0.16666666666666666
BEC 3 (Fraction(1, 12), 3, (('E', 'O'), ('O', 'B', 'C', 'O')), Fraction(0, 1), 1, (1, 1)) 0.08333333333333333
pure BEC 2/3 4/15 8/45 0.17777777777777778
BC 4 (Fraction(1, 8), 3, (('O',), ('O', 'B', 'C', 'O')), Fraction(0, 1), 1, (1,)) 0.125

```

### `math-radio-four-slack-parametric/finite_log.txt`

```text
{'a': 2, 'ext': (3, 4), 'profiles': 22, 'min': (3.303949357520786, 9, '14162445/4', 1071630, 3.303949357520786, 6.167372134038801), 'bad': []}
{'a': 2, 'ext': (6,), 'profiles': 22, 'min': (6.728042328042328, 9, '7209972', 1071630, 6.728042328042328, None), 'bad': []}
{'a': 3, 'ext': (2, 6), 'profiles': 29, 'min': (2.3047619047619046, 8, '271040/3', 39200, 2.3047619047619046, 3.951020408163265), 'bad': []}
{'a': 4, 'ext': (8,), 'profiles': 21, 'min': (5.461642405728091, 11, '17296167735/2', 1583421840, 5.461642405728091, None), 'bad': []}
[
  {
    "a": 2,
    "ext": [
      3,
      4
    ],
    "profiles": 22,
    "min": [
      3.303949357520786,
      9,
      "14162445/4",
      1071630,
      3.303949357520786,
      6.167372134038801
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      6
    ],
    "profiles": 22,
    "min": [
      6.728042328042328,
      9,
      "7209972",
      1071630,
      6.728042328042328,
      null
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      6
    ],
    "profiles": 29,
    "min": [
      2.3047619047619046,
      8,
      "271040/3",
      39200,
      2.3047619047619046,
      3.951020408163265
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      8
    ],
    "profiles": 21,
    "min": [
      5.461642405728091,
      11,
      "17296167735/2",
      1583421840,
      5.461642405728091,
      null
    ],
    "bad": []
  }
]

```
