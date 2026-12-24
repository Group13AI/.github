# Eighteen prime isolated slack-five profiles: exact weighted obstruction with marked row mixtures

**Reproduction note:** Run the embedded Python verifiers with assertions enabled (never `python -O`). The reported independent methods are the research lane's separate algorithmic replays; claims remain limited to the stated model.

**Group 13 mathematical research grid.** Scope all eighteen prime-denominator isolated top profiles in slack-five classification (D11,13,17,19,23,29), support s=D−3, d=D−5; primitive balanced integral residual, augmented cyclic quotient, positive dual and nonnegative integer relation atom columns supported on at most two rows. Every weighted rooted/cyclic graph in these eighteen profiles exceeds earlier sparse reference. D10 nonunit isolated separately closed. No arbitrary support/private target statement.

## 1. Automatic matching and baseline affine bounds

Exact finite role test: all overlap profiles have unique potentially shared pair H,K. For one orientation, signed inverse H class with λ_H=−1/D, other g/D=−h_i H^(-1) modD divided byD, all upper-safe, shared positivity `g_K(D−H)≥K`, and max f numerator/g≤H. Thus negative row outside unique common strict witness has H weight W≥D+Σg weights, x≤(D−H)W/D+H(W−D)/D<W, alternative strict witness. Every overlap orientation checked in independent row verifier; disjoint profiles immediate. For matched graph any h inverse class satisfying both upper and parent safety (other identical h copies included) yields strong row D+ΣgW, O likewise. Weak roles use original strict affine. All primes ⇒leaf/component rank defect budget≤2. Four possible weak subunit cycle edges as previous isolated family (h7 receiving larger complement at D11,13,17,23); exact row verifier checks all possible next parent slopes compensate, so deletion of any cycle edge at attached recipient paid. Bare cycle with strong row cut there, branches split; pure weak subset all slopes≥1 lower factor at unit weights signed product, remainder one path. Exact count-state DP and independent direct compressed role sequence replay compare every one/two path and pure weak cycle. Fifteen profiles pass. Three baseline weak-path relaxations genuinely undershoot (D11 row list2,2,3,5,7; D13 row list2,2,2,2,3,5,7 and2,2,3,3,5,7), so no claim from baseline alone.

## 2. Unique positive-class marked row strengthening in three residual profiles

For positive fractional class j, define upper difference numerator δ_k=(-j h_k modD)−(D−h_k). Positive class must reject in some row. If δ_i≤0 and every positive-child δ_k paid by `−δ_i * slope_i(k)≥δ_k`, that row cannot reject (strict/strong affine intercept positive). Exact checks using baseline rows prove unique rejecting **role type** for selected classes:

- D11: j2 and j10 force unique h7; j6 forces at least one h2 copy.
- D13 both: j11 forces unique h5, j7 forces at least one h2 copy. In second profile j5 also forces at least one h3 copy.

Each rejected class gives `δ_i B_i≥D+Σ(-δ_k)W_k` with δ_i>0. For marked duplicated role i (δ_i=1), combine original strict affine f=D/i, slopes g=(D−k)/i, with class bound interceptD, slopes −δ_k. Let θ=2/(g_i+1), mixture θ·strict+(1−θ)·class. This makes slope on another same-role child exactly1 (since class coefficient−1), and other slopes checked ≥1 or compensated. Mark one chosen rejecting copy of h2 (and separately one h3 when required). For D11 unique h7 combine 2/3 class j2 and 1/3 class j10 actual affine bounds; only potential subunit slope h7 receiving5 again compensated. For D13 unique h5 directly adopt j11 bound (all slopes≥1). Every affine mixture valid since both constraints hold on the chosen row, and other copies keep baseline. Leaves D by congruence. All slope/compensation assertions checked exactly. Thus same path/pure-cycle reduction works with marked copies distinguished, preserving actual strengthened affine costs rather than asserting feasibility of comparison.

Exact marked count-state DP gives path lower/reference:

- D11:317549375/6 >47348994 (1.11776178); pure96535010 (2.03879749).
- D13 first:153940580352>95954625000 (1.6043060); pure293983747200 (3.0637788).
- D13 second:131008800000>95954625000 (1.3653203); pure750571250000/3 (2.60738257).

Independent direct O-run compressed role-permutation replay matches all strengthened values, 1,728,720 marked path motifs and47,616 pure remainder motifs; baseline replay2,701,860 path and22,487 pure remainder motifs across18. Every comparison exact rational/integer. Thus all eighteen prime isolated profiles excluded, including correct handling of three weak relaxation failures. Together with separate D10 all nineteen isolated top families closed in specified model.

## Appendix: complete exact source and outputs

### `verify.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
rows=[]
for D,sp in ((11, [2, 2, 2, 2, 5, 7]), (11, [2, 2, 3, 5, 7]), (13, [2, 2, 2, 2, 3, 5, 7]), (13, [2, 2, 3, 3, 5, 7]), (13, [2, 2, 7, 9]), (13, [2, 3, 4, 5, 7]), (17, [2, 2, 3, 7, 11]), (17, [2, 2, 5, 7, 9]), (17, [2, 2, 7, 13]), (17, [2, 3, 8, 11]), (17, [4, 5, 6, 9]), (19, [2, 2, 2, 2, 3, 5, 13]), (19, [2, 2, 3, 3, 5, 13]), (19, [2, 2, 3, 4, 7, 10]), (19, [2, 3, 4, 5, 13]), (19, [3, 3, 4, 7, 10]), (23, [2, 2, 3, 7, 17]), (29, [2, 2, 3, 7, 23])):
 d=D-5;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);h=sp+[1]*(D-3-len(sp));vals=sorted(set(h));strong={1};inv=[]
 for H in set(sp):
  other=h[:];other.remove(H);j=pow(H,-1,D);g={k:(-j*k)%D for k in set(other)};a=all(z<=D-k for k,z in g.items());b=all(z*(D-H)>=k for k,z in g.items());inv.append({'h':H,'g':g,'class':a,'parent':b})
  if a and b:strong.add(H)
 def c(H,k):return F(D) if not k else F(D+(-k*pow(H,-1,D))%D) if H in strong else F(2*D-k,H)
 def path(h,blocks):
  V=sorted(set(h));cnt=tuple(h.count(v) for v in V)
  @functools.lru_cache(None)
  def f(rem,last,b):
   if not any(rem):return c(last,0),()
   best=None
   for i,v in enumerate(V):
    if not rem[i]:continue
    q=rem[:i]+(rem[i]-1,)+rem[i+1:];z,p=f(q,v,1 if not last else b);z*=c(last,v) if last else 1;ans=(z,(v,)+p)
    if last and b<blocks:
     z,p=f(q,v,b+1);ans=min(ans,(z*c(last,0),(0,v)+p))
    best=ans if best is None else min(best,ans)
   return best
  return f(cnt,0,0)
 z,p=path(h,2);pure=[];weak=[v for v in sp if v not in strong]
 for n in range(2,len(weak)+1):
  for seq in set(itertools.permutations(weak,n)):
   rem=h[:]
   for v in seq:rem.remove(v)
   P=math.prod(c(v,seq[(i+1)%n]) for i,v in enumerate(seq))+(-1)**(n-1)
   z2,p2=path(rem,1);pure.append([seq,str(P*z2),float(P*z2/ref),p2])
 print(D,sp,'strong',strong,'path',float(z/ref),'pure',min([x[2] for x in pure],default=None),flush=True)
 rows.append({'D':D,'sp':sp,'inverse':inv,'path':str(z),'path_ratio':float(z/ref),'pure':pure,'reference':ref,'sequence':p})
open('math-radio-five-slack-isolated/results.json','w').write(json.dumps(rows,indent=2))

```

### `replay.py`

```python
import math,itertools,json
from fractions import Fraction as F

def path(D,h,strong,blocks):
 sp=[k for k in h if k!=1];O=h.count(1);Q=2*D-1;vals=set(h);scale=math.prod(k for k in h if k not in strong);C={}
 for a in vals:
  for b in vals|{0}:
   z=F(D) if not b else F(D+(-b*pow(a,-1,D))%D) if a in strong else F(2*D-b,a)
   if a not in strong:z*=a
   assert z.denominator==1;C[a,b]=int(z)
 maxR=min(O,len(sp)+blocks);best=None;n=0
 for q in set(itertools.permutations(sp)):
  for cut in (range(len(q)+1) if blocks==2 else [len(q)]):
   chunks=[q[:cut]]+([q[cut:]] if blocks==2 else [])
   for bits in itertools.product((0,1),repeat=sum(len(z)+1 for z in chunks)):
    off=0;ls=[];ok=True
    for z in chunks:
     w=tuple(v for i,k in enumerate(z) for v in ((1,k) if bits[off+i] else (k,)))+((1,) if bits[off+len(z)] else ());off+=len(z)+1
     if w:ls.append(w)
    if not ls:continue
    r=sum(z.count(1) for z in ls)
    if not 1<=r<=maxR:continue
    x=math.prod(C[a,b] for z in ls for a,b in zip(z,(*z[1:],0)))*Q**(maxR-r);best=x if best is None else min(best,x);n+=1
 return F(best*Q**(O-maxR),scale),n
P=json.load(open('math-radio-five-slack-isolated/results.json'));out=[]
for z in P:
 D=z['D'];sp=z['sp'];h=sp+[1]*(D-3-len(sp));strong={1}|{r['h'] for r in z['inverse'] if r['class'] and r['parent']};v,n=path(D,h,strong,2);assert v==F(z['path']);pure_n=0
 for seq,p,_,__ in z['pure']:
  rem=h[:]
  for k in seq:rem.remove(k)
  x,c=path(D,rem,strong,1);pure_n+=c
  # pure weak unit cycle strict affine product
  Pcycle=math.prod(F(2*D-seq[(i+1)%len(seq)],k) for i,k in enumerate(seq))+(-1)**(len(seq)-1)
  assert x*Pcycle==F(p)
 out.append({'D':D,'sp':sp,'path_motifs':n,'pure_motifs':pure_n,'minimum':str(v)})
print(json.dumps(out,indent=2))

```

### `row_checks.py`

```python
import json,itertools
from fractions import Fraction as F
R=json.load(open('math-radio-five-slack-isolated/results.json'));S=[]
for r in R:
 D=r['D'];sp=r['sp'];vals=set(sp+[1]);strong={1}|{z['h'] for z in r['inverse'] if z['class'] and z['parent']};overlap=[(x,y) for x,y in itertools.combinations(sp,2) if x+y>D];w=[];cs=[]
 for pair in overlap:
  for h,k in (pair,pair[::-1]):
   g={v:(-v*pow(h,-1,D))%D for v in vals if v!=h};m=max(F(D-v,z) for v,z in g.items())
   if all(z<=D-v for v,z in g.items()) and g[k]*(D-h)>=k and m<=h:w.append((h,k,g,str(m)))
  assert w
 for h in sp:
  if h in strong:continue
  for k in vals:
   if h==k and sp.count(h)==1:continue
   q=F(D-k,h)
   if q>=1:continue
   P={v:F((-h*pow(v,-1,D))%D) if v in strong else F(D-h,v) for v in vals if v!=h or sp.count(h)>1};assert min(P.values())*q>=1;cs.append((h,k,str(q),{v:str(z) for v,z in P.items()}))
 S.append({'D':D,'sp':sp,'matching':w,'compensation':cs})
print(json.dumps(S,indent=2))

```

### `marked.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[]
for D,sp,marks in ((11,[2,2,3,5,7],{2:6}),(13,[2,2,2,2,3,5,7],{2:7}),(13,[2,2,3,3,5,7],{2:7,3:5})):
 d=D-5;h=sp+[1]*(D-3-len(sp));ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);strong={1}
 for i in set(sp):
  oth=h[:];oth.remove(i);g={k:(-k*pow(i,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-i)>=k for k,v in g.items()):strong.add(i)
 roles=[(i,0) for i in h]
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V)
 def affine(I):
  i,marked=I
  if i in strong:return F(D),{k:F((-k*pow(i,-1,D))%D) for k in set(h)}
  f=F(D,i);g={k:F(D-k,i) for k in set(h)}
  if D==11 and i==7:
   de2={k:(-2*k)%D-(D-k) for k in set(h)};de10={k:(-10*k)%D-(D-k) for k in set(h)}
   return F(2,3)*F(D,de2[i])+F(1,3)*F(D,de10[i]),{k:F(2,3)*F(-de2[k],de2[i])+F(1,3)*F(-de10[k],de10[i]) for k in set(h)}
  if D==13 and i==5:
   de={k:(-11*k)%D-(D-k) for k in set(h)};return F(D,de[i]),{k:F(-de[k],de[i]) for k in set(h)}
  if marked:
   j=marks[i];de={k:(-j*k)%D-(D-k) for k in set(h)};assert de[i]==1;theta=F(2)/(g[i]+1)
   return theta*f+(1-theta)*D,{k:theta*g[k]+(1-theta)*(-de[k]) for k in set(h)}
  return f,g
 A={v:affine(v) for v in V}
 def c(i,k):return F(D) if k is None else A[i][0]+A[i][1][k[0]]
 # Check all inferred marked unique-role classes against baseline affine slopes, then all remaining weak edges and compensation.
 for j,target in ((*[(j,i) for i,j in marks.items()],(2,7),(10,7)) if D==11 else (*[(j,i) for i,j in marks.items()],(11,5))):
  delta={k:(-j*k)%D-(D-k) for k in set(h)}
  for i in set(h):
   if i==target:continue
   assert delta[i]<=0
   for k in set(h):
    if delta[k]>0:
     s=F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
     assert -delta[i]*s>=delta[k],(D,j,i,k)
 low=[]
 for i in V:
  for k in V:
   if i==k and cnt[V.index(i)]<2:continue
   s=A[i][1][k[0]]
   if s<1:
    G=[A[p][1][i[0]] for p in V if p!=i or cnt[V.index(i)]>1];assert s*min(G)>=1,(D,i,k,s,G);low.append((i,k,str(s),str(min(G))))
 @functools.lru_cache(None)
 def dp(rem,last,n,blocks):
  if not any(rem):return c(last,None)
  best=None
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=dp(q,v,1 if last is None else n,blocks)*(c(last,v) if last is not None else 1)
   if last is not None and n<blocks:z=min(z,c(last,None)*dp(q,v,n+1,blocks))
   best=z if best is None else min(z,best)
  return best
 z=dp(cnt,None,0,2);weak=[v for v in roles if v[0] not in strong];pure=[]
 for n in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,n)):
   rem=list(cnt)
   for i in cyc:rem[V.index(i)]-=1
   assert all(A[i][1][k[0]]>=1 for i,k in zip(cyc,cyc[1:]+cyc[:1]));C=math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);pure.append((C*dp(tuple(rem),None,0,1),cyc))
 print(D,sp,z,ref,float(z/ref),'pure',min(pure)[0],float(min(pure)[0]/ref),flush=True)
 out.append({'D':D,'sp':sp,'marks':marks,'affine':{str(k):[str(v[0]),{str(i):str(x) for i,x in v[1].items()}] for k,v in A.items()},'compensation':low,'path':str(z),'pure':str(min(pure)[0]),'ref':ref,'ratios':[float(z/ref),float(min(pure)[0]/ref)]})
print(json.dumps(out,indent=2))

```

### `marked_replay.py`

```python
import ast,itertools,math,json
from fractions import Fraction as F
from functools import lru_cache
s=open('math-radio-five-slack-isolated/marked_log.txt').read();R=json.loads(s[s.index('[\n'):]);out=[]
for z in R:
 D=z['D'];sp=z['sp'];h=sp+[1]*(D-3-len(sp));roles=[(i,0) for i in h]
 for i in map(int,z['marks']):roles.remove((i,0));roles.append((i,1))
 A={ast.literal_eval(k):(F(v[0]),{int(i):F(x) for i,x in v[1].items()}) for k,v in z['affine'].items()}
 def c(i,k):return F(D) if k is None else A[i][0]+A[i][1][k[0]]
 @lru_cache(None)
 def path(hh,blocks):
  sp=[k for k in hh if k!=(1,0)];O=hh.count((1,0));best=None;n=0
  for q in set(itertools.permutations(sp)):
   for cut in (range(len(q)+1) if blocks==2 else [len(q)]):
    chunks=[q[:cut]]+([q[cut:]] if blocks==2 else [])
    for bits in itertools.product((0,1),repeat=sum(len(z)+1 for z in chunks)):
     off=0;ls=[]
     for z in chunks:
      w=tuple(v for i,k in enumerate(z) for v in (((1,0),k) if bits[off+i] else (k,)))+(((1,0),) if bits[off+len(z)] else ());off+=len(z)+1
      if w:ls.append(w)
     R=sum(z.count((1,0)) for z in ls)
     if not 1<=R<=O:continue
     v=math.prod(c(i,k) for ls0 in ls for i,k in zip(ls0,(*ls0[1:],None)))*(2*D-1)**(O-R);best=v if best is None else min(best,v);n+=1
  return best,n
 q,n=path(tuple(sorted(roles)),2);assert q==F(z['path']);weak=[v for v in roles if v[0] not in ({1,5} if D==11 else {1,3,7} if len(sp)==7 else {1,7})]
 p=[];total=0
 for ncyc in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,ncyc)):
   rem=roles[:]
   for v in cyc:rem.remove(v)
   x,m=path(tuple(sorted(rem)),1);total+=m;p.append((math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(ncyc-1))*x)
 assert min(p)==F(z['pure']);out.append({'D':D,'sp':sp,'path':str(q),'path_motifs':n,'pure':str(min(p)),'pure_motifs':total})
print(json.dumps(out,indent=2))

```

### `results.json`

```json
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      5,
      7
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 5,
          "2": 10,
          "5": 3,
          "7": 2
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 2,
          "2": 4,
          "7": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 3,
          "2": 6,
          "5": 4
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "140390250",
    "path_ratio": 2.965010196415155,
    "pure": [
      [
        [
          2,
          2
        ],
        "252702450",
        5.337018353547279,
        [
          2,
          2,
          5,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          2,
          2
        ],
        "255510255",
        5.396318557475582,
        [
          2,
          5,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          2,
          2,
          2
        ],
        "300269970",
        6.341633573038532,
        [
          5,
          1,
          7,
          1
        ]
      ]
    ],
    "reference": 47348994,
    "sequence": [
      2,
      2,
      2,
      5,
      1,
      0,
      2,
      7,
      1
    ]
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      5,
      7
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 5,
          "2": 10,
          "3": 4,
          "5": 3,
          "7": 2
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 7,
          "2": 3,
          "5": 2,
          "7": 5
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 2,
          "2": 4,
          "3": 6,
          "7": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 3,
          "2": 6,
          "3": 9,
          "5": 4
        },
        "class": false,
        "parent": true
      }
    ],
    "path": "254039500/7",
    "path_ratio": 0.7664652208420129,
    "pure": [
      [
        [
          2,
          7
        ],
        "66050270",
        1.3949667019324634,
        [
          1,
          1,
          2,
          3,
          5,
          1
        ]
      ],
      [
        [
          3,
          7
        ],
        "64178400",
        1.355433232646928,
        [
          1,
          1,
          2,
          2,
          5,
          1
        ]
      ],
      [
        [
          7,
          3
        ],
        "64178400",
        1.355433232646928,
        [
          1,
          1,
          2,
          2,
          5,
          1
        ]
      ],
      [
        [
          2,
          3
        ],
        "68189550",
        1.440147809687361,
        [
          1,
          1,
          2,
          7,
          5,
          1
        ]
      ],
      [
        [
          7,
          2
        ],
        "66050270",
        1.3949667019324634,
        [
          1,
          1,
          2,
          3,
          5,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "68590665",
        1.4486192673914045,
        [
          1,
          1,
          3,
          7,
          5,
          1
        ]
      ],
      [
        [
          3,
          2
        ],
        "68189550",
        1.440147809687361,
        [
          1,
          1,
          2,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          2,
          3
        ],
        "69392895",
        1.465562182799491,
        [
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          7,
          3,
          2
        ],
        "69794010",
        1.4740336405035341,
        [
          1,
          1,
          2,
          5,
          1
        ]
      ],
      [
        [
          2,
          7,
          2
        ],
        "69606823",
        1.4700802935749806,
        [
          1,
          1,
          3,
          5,
          1
        ]
      ],
      [
        [
          3,
          2,
          7
        ],
        "69794010",
        1.4740336405035341,
        [
          1,
          1,
          2,
          5,
          1
        ]
      ],
      [
        [
          7,
          2,
          3
        ],
        "69794010",
        1.4740336405035341,
        [
          1,
          1,
          2,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          2
        ],
        "69392895",
        1.465562182799491,
        [
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          3,
          2,
          2
        ],
        "69392895",
        1.465562182799491,
        [
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          2,
          7
        ],
        "69606823",
        1.4700802935749806,
        [
          1,
          1,
          3,
          5,
          1
        ]
      ],
      [
        [
          3,
          7,
          2
        ],
        "69794010",
        1.4740336405035341,
        [
          1,
          1,
          2,
          5,
          1
        ]
      ],
      [
        [
          7,
          2,
          2
        ],
        "69606823",
        1.4700802935749806,
        [
          1,
          1,
          3,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          7
        ],
        "69794010",
        1.4740336405035341,
        [
          1,
          1,
          2,
          5,
          1
        ]
      ],
      [
        [
          2,
          7,
          3
        ],
        "69794010",
        1.4740336405035341,
        [
          1,
          1,
          2,
          5,
          1
        ]
      ],
      [
        [
          2,
          2,
          7,
          3
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          2,
          2,
          3,
          7
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          3,
          7,
          2,
          2
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          2,
          7
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          2,
          7,
          3,
          2
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          7,
          2,
          2,
          3
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          7,
          2,
          3,
          2
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          3,
          2,
          7,
          2
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          2,
          7,
          2,
          3
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          7,
          2
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          7,
          3,
          2,
          2
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          3,
          2,
          2,
          7
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ]
    ],
    "reference": 47348994,
    "sequence": [
      1,
      0,
      1,
      2,
      2,
      3,
      7,
      5,
      1
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      7
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 6,
          "2": 12,
          "3": 5,
          "5": 4,
          "7": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 4,
          "2": 8,
          "5": 7,
          "7": 2
        },
        "class": true,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 5,
          "2": 10,
          "3": 2,
          "7": 9
        },
        "class": false,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 11,
          "2": 9,
          "3": 7,
          "5": 3
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "416545099776/5",
    "path_ratio": 0.8682126573388202,
    "pure": [
      [
        [
          5,
          2
        ],
        "179220038400",
        1.8677582075903063,
        [
          1,
          1,
          2,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          5
        ],
        "179220038400",
        1.8677582075903063,
        [
          1,
          1,
          2,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "159097086720",
        1.6580450053345526,
        [
          1,
          1,
          2,
          2,
          7,
          5,
          3,
          1
        ]
      ],
      [
        [
          2,
          5,
          2
        ],
        "183150302400",
        1.9087178174058832,
        [
          1,
          1,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          5
        ],
        "183150302400",
        1.9087178174058832,
        [
          1,
          1,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          2,
          2
        ],
        "183150302400",
        1.9087178174058832,
        [
          1,
          1,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2
        ],
        "160302367680",
        1.6706059523446628,
        [
          1,
          1,
          2,
          7,
          5,
          3,
          1
        ]
      ],
      [
        [
          5,
          2,
          2,
          2
        ],
        "182822780400",
        1.9053045165879186,
        [
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2,
          2
        ],
        "160201927600",
        1.669559206760487,
        [
          1,
          1,
          7,
          5,
          3,
          1
        ]
      ],
      [
        [
          2,
          5,
          2,
          2
        ],
        "182822780400",
        1.9053045165879186,
        [
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2,
          5
        ],
        "182822780400",
        1.9053045165879186,
        [
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          5,
          2
        ],
        "182822780400",
        1.9053045165879186,
        [
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          5,
          2,
          2,
          2
        ],
        "182850073900",
        1.905588958322749,
        [
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          5,
          2,
          2
        ],
        "182850073900",
        1.905588958322749,
        [
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          2,
          2,
          2,
          2
        ],
        "182850073900",
        1.905588958322749,
        [
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2,
          2,
          5
        ],
        "182850073900",
        1.905588958322749,
        [
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2,
          5,
          2
        ],
        "182850073900",
        1.905588958322749,
        [
          1,
          1,
          7,
          3,
          1
        ]
      ]
    ],
    "reference": 95954625000,
    "sequence": [
      1,
      0,
      1,
      2,
      2,
      2,
      2,
      7,
      5,
      3,
      1
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 6,
          "2": 12,
          "3": 5,
          "5": 4,
          "7": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 4,
          "2": 8,
          "3": 12,
          "5": 7,
          "7": 2
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 5,
          "2": 10,
          "3": 2,
          "7": 9
        },
        "class": false,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 11,
          "2": 9,
          "3": 7,
          "5": 3
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "54355808000",
    "path_ratio": 0.5664740808481092,
    "pure": [
      [
        [
          2,
          3
        ],
        "103394200000",
        1.0775322190045555,
        [
          1,
          1,
          1,
          2,
          3,
          7,
          5,
          1
        ]
      ],
      [
        [
          3,
          3
        ],
        "102752000000",
        1.070839472302664,
        [
          1,
          1,
          1,
          2,
          2,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "934240450000/9",
        1.0818081405085418,
        [
          1,
          1,
          1,
          3,
          3,
          7,
          5,
          1
        ]
      ],
      [
        [
          5,
          3
        ],
        "115596000000",
        1.204694406340497,
        [
          1,
          1,
          1,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          2
        ],
        "103394200000",
        1.0775322190045555,
        [
          1,
          1,
          1,
          2,
          3,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          5
        ],
        "350801750000/3",
        1.2186376286361045,
        [
          1,
          1,
          1,
          2,
          3,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          5
        ],
        "115596000000",
        1.204694406340497,
        [
          1,
          1,
          1,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          2
        ],
        "350801750000/3",
        1.2186376286361045,
        [
          1,
          1,
          1,
          2,
          3,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          3
        ],
        "313875250000/3",
        1.0903599835165145,
        [
          1,
          1,
          1,
          3,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          5,
          2
        ],
        "1075484312500/9",
        1.2453621380360191,
        [
          1,
          1,
          1,
          3,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          3,
          3
        ],
        "126272575000",
        1.3159613202594456,
        [
          1,
          1,
          1,
          2,
          7,
          2,
          1
        ]
      ],
      [
        [
          2,
          3,
          3
        ],
        "104678600000",
        1.090917712408339,
        [
          1,
          1,
          1,
          2,
          7,
          5,
          1
        ]
      ],
      [
        [
          3,
          2,
          3
        ],
        "104678600000",
        1.090917712408339,
        [
          1,
          1,
          1,
          2,
          7,
          5,
          1
        ]
      ],
      [
        [
          3,
          5,
          3
        ],
        "126272575000",
        1.3159613202594456,
        [
          1,
          1,
          1,
          2,
          7,
          2,
          1
        ]
      ],
      [
        [
          5,
          2,
          2
        ],
        "1075484312500/9",
        1.2453621380360191,
        [
          1,
          1,
          1,
          3,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          3,
          2
        ],
        "119609750000",
        1.2465240732273197,
        [
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          3,
          2
        ],
        "313875250000/3",
        1.0903599835165145,
        [
          1,
          1,
          1,
          3,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          2,
          5
        ],
        "1075484312500/9",
        1.2453621380360191,
        [
          1,
          1,
          1,
          3,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          2,
          2
        ],
        "313875250000/3",
        1.0903599835165145,
        [
          1,
          1,
          1,
          3,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          5
        ],
        "119609750000",
        1.2465240732273197,
        [
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          2,
          5
        ],
        "119609750000",
        1.2465240732273197,
        [
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          5,
          2
        ],
        "119609750000",
        1.2465240732273197,
        [
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          3,
          5
        ],
        "126272575000",
        1.3159613202594456,
        [
          1,
          1,
          1,
          2,
          7,
          2,
          1
        ]
      ],
      [
        [
          2,
          5,
          3
        ],
        "119609750000",
        1.2465240732273197,
        [
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          3,
          2
        ],
        "104678600000",
        1.090917712408339,
        [
          1,
          1,
          1,
          2,
          7,
          5,
          1
        ]
      ],
      [
        [
          5,
          2,
          3
        ],
        "119609750000",
        1.2465240732273197,
        [
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          2,
          3,
          2
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          2,
          5,
          3
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          2,
          5,
          3,
          3
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          2,
          2,
          3,
          5
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          3,
          2,
          2
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          3,
          2,
          5
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          2,
          2,
          3
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          5,
          2,
          3
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          3,
          5,
          3,
          2
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          3,
          2,
          3,
          5
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          3,
          2,
          5,
          2
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          5,
          3,
          2
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          2,
          3,
          2
        ],
        "104518050000",
        1.089244525732866,
        [
          1,
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          3,
          2,
          2,
          3
        ],
        "104518050000",
        1.089244525732866,
        [
          1,
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          5,
          2,
          3
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          3,
          5,
          3
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          3,
          5,
          2,
          2
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          3,
          5,
          2
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          5,
          2,
          3,
          3
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          5,
          3,
          3,
          2
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          2,
          3,
          3,
          2
        ],
        "104518050000",
        1.089244525732866,
        [
          1,
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          3,
          5
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          2,
          2,
          3,
          3
        ],
        "104518050000",
        1.089244525732866,
        [
          1,
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          2,
          5,
          3
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          2,
          2,
          5
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          3,
          2,
          3
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          2,
          3,
          2,
          3
        ],
        "104518050000",
        1.089244525732866,
        [
          1,
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          5,
          2
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          3,
          2,
          2
        ],
        "104518050000",
        1.089244525732866,
        [
          1,
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          3,
          3,
          2,
          5
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          3,
          3,
          5,
          2,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          5,
          2,
          3,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          5,
          2,
          2,
          3,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          2,
          2,
          3,
          5
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          5,
          2,
          2,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          3,
          3,
          2,
          5
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          5,
          3,
          3,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          5,
          3,
          2,
          3,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          2,
          3,
          2,
          5
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          5,
          2,
          3,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          5,
          3,
          2,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          5,
          3,
          2,
          2,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          3,
          5,
          3,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          5,
          3,
          2,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          5,
          3,
          3,
          2,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          2,
          3,
          3,
          5
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          2,
          3,
          5,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          3,
          5,
          2,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          3,
          2,
          5,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          5,
          2,
          3,
          3,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          3,
          3,
          5,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          5,
          2,
          3,
          2,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          2,
          5,
          3,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          3,
          2,
          5,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          3,
          2,
          2,
          5
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          2,
          2,
          5,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          2,
          5,
          3,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          2,
          3,
          5,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          3,
          2,
          3,
          5
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          2,
          5,
          2,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ]
    ],
    "reference": 95954625000,
    "sequence": [
      1,
      0,
      1,
      1,
      2,
      2,
      3,
      3,
      7,
      5,
      1
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      7,
      9
    ],
    "inverse": [
      {
        "h": 9,
        "g": {
          "1": 10,
          "2": 7,
          "7": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "9": 2,
          "2": 12,
          "1": 6,
          "7": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "9": 8,
          "2": 9,
          "1": 11
        },
        "class": false,
        "parent": true
      }
    ],
    "path": "2558765625000/7",
    "path_ratio": 3.8094875200499345,
    "pure": [
      [
        [
          7,
          2
        ],
        "4769628906250/7",
        7.101018403601851,
        [
          1,
          1,
          1,
          1,
          1,
          9,
          2,
          1
        ]
      ],
      [
        [
          2,
          7
        ],
        "4769628906250/7",
        7.101018403601851,
        [
          1,
          1,
          1,
          1,
          1,
          9,
          2,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "5394730859375/7",
        8.031669521438612,
        [
          1,
          1,
          1,
          1,
          1,
          7,
          9,
          1
        ]
      ],
      [
        [
          7,
          2,
          2
        ],
        "5446355078125/7",
        8.108527602983479,
        [
          1,
          1,
          1,
          1,
          1,
          9,
          1
        ]
      ],
      [
        [
          2,
          7,
          2
        ],
        "5446355078125/7",
        8.108527602983479,
        [
          1,
          1,
          1,
          1,
          1,
          9,
          1
        ]
      ],
      [
        [
          2,
          2,
          7
        ],
        "5446355078125/7",
        8.108527602983479,
        [
          1,
          1,
          1,
          1,
          1,
          9,
          1
        ]
      ]
    ],
    "reference": 95954625000,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      2,
      7,
      9,
      2,
      1
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      4,
      5,
      7
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 6,
          "3": 5,
          "4": 11,
          "5": 4,
          "7": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 4,
          "2": 8,
          "4": 3,
          "5": 7,
          "7": 2
        },
        "class": true,
        "parent": true
      },
      {
        "h": 4,
        "g": {
          "1": 3,
          "2": 6,
          "3": 9,
          "5": 2,
          "7": 8
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 5,
          "2": 10,
          "3": 2,
          "4": 7,
          "7": 9
        },
        "class": false,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 11,
          "2": 9,
          "3": 7,
          "4": 5,
          "5": 3
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "165726132000",
    "path_ratio": 1.727130213890159,
    "pure": [
      [
        [
          2,
          4
        ],
        "313875250000",
        3.271079950549544,
        [
          1,
          1,
          1,
          1,
          7,
          5,
          3,
          1
        ]
      ],
      [
        [
          5,
          4
        ],
        "347992125000",
        3.6266321190875375,
        [
          1,
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          4,
          2
        ],
        "313875250000",
        3.271079950549544,
        [
          1,
          1,
          1,
          1,
          7,
          5,
          3,
          1
        ]
      ],
      [
        [
          4,
          5
        ],
        "347992125000",
        3.6266321190875375,
        [
          1,
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          5
        ],
        "670908346875/2",
        3.4959666971498247,
        [
          1,
          1,
          1,
          1,
          7,
          4,
          3,
          1
        ]
      ],
      [
        [
          5,
          2
        ],
        "670908346875/2",
        3.4959666971498247,
        [
          1,
          1,
          1,
          1,
          7,
          4,
          3,
          1
        ]
      ],
      [
        [
          2,
          4,
          5
        ],
        "365050562500",
        3.8044082033565343,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          4,
          2,
          5
        ],
        "365050562500",
        3.8044082033565343,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          4,
          2
        ],
        "365050562500",
        3.8044082033565343,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          5,
          4
        ],
        "365050562500",
        3.8044082033565343,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          2,
          4
        ],
        "365050562500",
        3.8044082033565343,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          4,
          5,
          2
        ],
        "365050562500",
        3.8044082033565343,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ]
    ],
    "reference": 95954625000,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      2,
      4,
      7,
      5,
      3,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      7,
      11
    ],
    "inverse": [
      {
        "h": 11,
        "g": {
          "1": 3,
          "2": 6,
          "3": 9,
          "7": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "1": 8,
          "2": 16,
          "3": 7,
          "7": 5,
          "11": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 11,
          "2": 5,
          "11": 2,
          "7": 9
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "11": 13,
          "1": 12,
          "2": 7,
          "3": 2
        },
        "class": false,
        "parent": true
      }
    ],
    "path": "25291666092993664320/7",
    "path_ratio": 2.529788227797068,
    "pure": [
      [
        [
          7,
          2
        ],
        "48300056774814289500/7",
        4.8311927961402334,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          2,
          11,
          1
        ]
      ],
      [
        [
          2,
          7
        ],
        "48300056774814289500/7",
        4.8311927961402334,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          2,
          11,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "58761887254102127700/7",
        5.877632974908948,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          7,
          3,
          11,
          1
        ]
      ],
      [
        [
          7,
          2,
          2
        ],
        "59052069413381644380/7",
        5.90665832293319,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          11,
          1
        ]
      ],
      [
        [
          2,
          7,
          2
        ],
        "59052069413381644380/7",
        5.90665832293319,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          11,
          1
        ]
      ],
      [
        [
          2,
          2,
          7
        ],
        "59052069413381644380/7",
        5.90665832293319,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          11,
          1
        ]
      ]
    ],
    "reference": 1428220400601762924,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      3,
      2,
      7,
      11,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      5,
      7,
      9
    ],
    "inverse": [
      {
        "h": 9,
        "g": {
          "1": 15,
          "2": 13,
          "5": 7,
          "7": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "1": 8,
          "2": 16,
          "5": 6,
          "7": 5,
          "9": 4
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "9": 5,
          "2": 3,
          "1": 10,
          "7": 2
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "9": 6,
          "2": 7,
          "5": 9,
          "1": 12
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "21431110235414220000",
    "path_ratio": 15.005464301157222,
    "pure": [
      [
        [
          2,
          2
        ],
        "61078664170930527000",
        42.76557325829808,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          9,
          5,
          7,
          1
        ]
      ]
    ],
    "reference": 1428220400601762924,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      5,
      2,
      9,
      7,
      2,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      7,
      13
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 8,
          "2": 16,
          "13": 2,
          "7": 5
        },
        "class": false,
        "parent": true
      },
      {
        "h": 13,
        "g": {
          "1": 13,
          "2": 9,
          "7": 6
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 12,
          "2": 7,
          "13": 3
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "35951500324088697348",
    "path_ratio": 25.172235537975077,
    "pure": [
      [
        [
          2,
          2
        ],
        "85397616510566813145",
        59.79302387403624,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          7,
          1
        ]
      ]
    ],
    "reference": 1428220400601762924,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      7,
      2,
      13,
      2,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      8,
      11
    ],
    "inverse": [
      {
        "h": 8,
        "g": {
          "11": 5,
          "1": 2,
          "2": 4,
          "3": 6
        },
        "class": true,
        "parent": true
      },
      {
        "h": 11,
        "g": {
          "8": 7,
          "1": 3,
          "2": 6,
          "3": 9
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "8": 13,
          "11": 3,
          "3": 7,
          "1": 8
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "8": 3,
          "1": 11,
          "2": 5,
          "11": 2
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "28921488541525162440",
    "path_ratio": 20.25001780491264,
    "pure": [],
    "reference": 1428220400601762924,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      3,
      2,
      8,
      1,
      11,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      6,
      9
    ],
    "inverse": [
      {
        "h": 9,
        "g": {
          "1": 15,
          "4": 9,
          "5": 7,
          "6": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 4,
        "g": {
          "9": 2,
          "5": 3,
          "6": 7,
          "1": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "9": 5,
          "4": 6,
          "6": 9,
          "1": 10
        },
        "class": true,
        "parent": true
      },
      {
        "h": 6,
        "g": {
          "9": 7,
          "4": 5,
          "5": 2,
          "1": 14
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "62166847268228714550",
    "path_ratio": 43.527488643934426,
    "pure": [],
    "reference": 1428220400601762924,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      9,
      6,
      5,
      4,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      13
    ],
    "inverse": [
      {
        "h": 13,
        "g": {
          "1": 16,
          "2": 13,
          "3": 10,
          "5": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "1": 9,
          "2": 18,
          "3": 8,
          "5": 7,
          "13": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "2": 12,
          "13": 2,
          "5": 11
        },
        "class": true,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 15,
          "2": 11,
          "3": 7,
          "13": 5
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "36340321742227112220000",
    "path_ratio": 4.190228527235357,
    "pure": [
      [
        [
          2,
          2
        ],
        "70549575234138436995000",
        8.134733776639012,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          2,
          2,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2
        ],
        "70780129401570261952500",
        8.16131787394829,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          2,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2,
          2
        ],
        "70767320836712938343750",
        8.15984097965333,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          3,
          1
        ]
      ]
    ],
    "reference": 8672634799277605877070,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      2,
      2,
      2,
      13,
      5,
      3,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      13
    ],
    "inverse": [
      {
        "h": 13,
        "g": {
          "1": 16,
          "2": 13,
          "3": 10,
          "5": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "1": 9,
          "2": 18,
          "3": 8,
          "5": 7,
          "13": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "2": 12,
          "3": 18,
          "5": 11,
          "13": 2
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 15,
          "2": 11,
          "3": 7,
          "13": 5
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "23885411745937065597000",
    "path_ratio": 2.7541124812411817,
    "pure": [
      [
        [
          2,
          3
        ],
        "46292202764744693799900",
        5.337732285072195,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          2,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          3,
          2
        ],
        "46292202764744693799900",
        5.337732285072195,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          2,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          3,
          3
        ],
        "51795471624889167888000",
        5.972287871409449,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          2,
          13,
          5,
          2,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "417331221894289285014250/9",
        5.346718366360196,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          3
        ],
        "139578005305821122214850/3",
        5.364690528936197,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          2,
          3,
          3
        ],
        "52200123746958614512125",
        6.018946370404835,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          2,
          1
        ]
      ],
      [
        [
          3,
          2,
          3
        ],
        "52200123746958614512125",
        6.018946370404835,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          2,
          1
        ]
      ],
      [
        [
          2,
          3,
          2
        ],
        "139578005305821122214850/3",
        5.364690528936197,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          3,
          2,
          2
        ],
        "139578005305821122214850/3",
        5.364690528936197,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          3,
          3,
          2
        ],
        "52200123746958614512125",
        6.018946370404835,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          2,
          1
        ]
      ],
      [
        [
          3,
          2,
          2,
          3
        ],
        "57536428037816776389550",
        6.63425007157102,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          1
        ]
      ],
      [
        [
          2,
          2,
          3,
          3
        ],
        "57536428037816776389550",
        6.63425007157102,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          2,
          3
        ],
        "57536428037816776389550",
        6.63425007157102,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          1
        ]
      ],
      [
        [
          3,
          2,
          3,
          2
        ],
        "57536428037816776389550",
        6.63425007157102,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          1
        ]
      ],
      [
        [
          3,
          3,
          2,
          2
        ],
        "57536428037816776389550",
        6.63425007157102,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          3,
          2
        ],
        "57536428037816776389550",
        6.63425007157102,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          1
        ]
      ]
    ],
    "reference": 8672634799277605877070,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      2,
      3,
      13,
      5,
      3,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 9,
          "2": 18,
          "3": 8,
          "4": 17,
          "7": 6,
          "10": 14
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "2": 12,
          "4": 5,
          "7": 4,
          "10": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 4,
        "g": {
          "1": 14,
          "2": 9,
          "3": 4,
          "7": 3,
          "10": 7
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 8,
          "2": 16,
          "3": 5,
          "4": 13,
          "10": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 10,
        "g": {
          "1": 17,
          "2": 15,
          "3": 13,
          "4": 11,
          "7": 5
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "106449188611077571795200",
    "path_ratio": 12.274146332086339,
    "pure": [
      [
        [
          2,
          2
        ],
        "206655986531999360059200",
        23.82851247803181,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          4,
          3,
          1,
          10,
          7,
          1
        ]
      ]
    ],
    "reference": 8672634799277605877070,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      2,
      4,
      3,
      1,
      10,
      7,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      4,
      5,
      13
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 9,
          "3": 8,
          "4": 17,
          "5": 7,
          "13": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "2": 12,
          "4": 5,
          "5": 11,
          "13": 2
        },
        "class": true,
        "parent": true
      },
      {
        "h": 4,
        "g": {
          "1": 14,
          "2": 9,
          "3": 4,
          "5": 13,
          "13": 11
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 15,
          "2": 11,
          "3": 7,
          "4": 3,
          "13": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 13,
        "g": {
          "1": 16,
          "2": 13,
          "3": 10,
          "4": 7,
          "5": 4
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "63158540674352817684375",
    "path_ratio": 7.282508964820432,
    "pure": [
      [
        [
          2,
          4
        ],
        "140279402317408163030000",
        16.17494631840059,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          4,
          2
        ],
        "140279402317408163030000",
        16.17494631840059,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          3,
          1
        ]
      ]
    ],
    "reference": 8672634799277605877070,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      13,
      5,
      4,
      3,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
      3,
      3,
      4,
      7,
      10
    ],
    "inverse": [
      {
        "h": 10,
        "g": {
          "1": 17,
          "3": 13,
          "4": 11,
          "7": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "3": 18,
          "4": 5,
          "7": 4,
          "10": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 4,
        "g": {
          "1": 14,
          "10": 7,
          "3": 4,
          "7": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 8,
          "10": 4,
          "3": 5,
          "4": 13
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "65745718649192650439168",
    "path_ratio": 7.580824071442394,
    "pure": [
      [
        [
          3,
          3
        ],
        "166466141848339447403520",
        19.194413889329848,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          10,
          4,
          7,
          1
        ]
      ]
    ],
    "reference": 8672634799277605877070,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      4,
      3,
      10,
      7,
      3,
      1
    ]
  },
  {
    "D": 23,
    "sp": [
      2,
      2,
      3,
      7,
      17
    ],
    "inverse": [
      {
        "h": 17,
        "g": {
          "1": 4,
          "2": 8,
          "3": 12,
          "7": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "1": 11,
          "2": 22,
          "3": 10,
          "7": 8,
          "17": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "17": 2,
          "2": 7,
          "1": 15,
          "7": 13
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "17": 14,
          "2": 3,
          "3": 16,
          "1": 13
        },
        "class": false,
        "parent": true
      }
    ],
    "path": "15805731565385904451530761718750/7",
    "path_ratio": 3.445673397000261,
    "pure": [
      [
        [
          7,
          2
        ],
        "30671961604157961435662841796875/7",
        6.686534039633373,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          2,
          17,
          1
        ]
      ],
      [
        [
          2,
          7
        ],
        "30671961604157961435662841796875/7",
        6.686534039633373,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          2,
          17,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "5460161813496948810528808593750",
        8.332264760018813,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          1,
          7,
          17,
          1
        ]
      ],
      [
        [
          7,
          2,
          2
        ],
        "38314468793854657892685058593750/7",
        8.35261217091019,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          1,
          17,
          1
        ]
      ],
      [
        [
          2,
          7,
          2
        ],
        "38314468793854657892685058593750/7",
        8.35261217091019,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          1,
          17,
          1
        ]
      ],
      [
        [
          2,
          2,
          7
        ],
        "38314468793854657892685058593750/7",
        8.35261217091019,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          1,
          17,
          1
        ]
      ]
    ],
    "reference": 655303446392721308898925781250,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      3,
      2,
      7,
      17,
      1
    ]
  },
  {
    "D": 29,
    "sp": [
      2,
      2,
      3,
      7,
      23
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 14,
          "2": 28,
          "3": 13,
          "7": 11,
          "23": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 19,
          "2": 9,
          "23": 2,
          "7": 17
        },
        "class": true,
        "parent": true
      },
      {
        "h": 23,
        "g": {
          "1": 5,
          "2": 10,
          "3": 15,
          "7": 6
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 4,
          "2": 8,
          "3": 12,
          "23": 5
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "34879796414408807727569385647413377721037400",
    "path_ratio": 13.11993881925705,
    "pure": [
      [
        [
          2,
          2
        ],
        "84970331114800403787462262780164920162527200",
        31.961354717588602,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          1,
          7,
          1,
          23,
          1
        ]
      ]
    ],
    "reference": 2658533465355287914338365525319083256915000,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      3,
      2,
      7,
      1,
      23,
      1
    ]
  }
]
```

### `verify_log.txt`

```text
11 [2, 2, 2, 2, 5, 7] strong {1, 5, 7} path 2.965010196415155 pure 5.337018353547279
11 [2, 2, 3, 5, 7] strong {1, 5} path 0.7664652208420129 pure 1.355433232646928
13 [2, 2, 2, 2, 3, 5, 7] strong {1, 3, 7} path 0.8682126573388202 pure 1.6580450053345526
13 [2, 2, 3, 3, 5, 7] strong {1, 7} path 0.5664740808481092 pure 1.070839472302664
13 [2, 2, 7, 9] strong {1, 9} path 3.8094875200499345 pure 7.101018403601851
13 [2, 3, 4, 5, 7] strong {1, 3, 7} path 1.727130213890159 pure 3.271079950549544
17 [2, 2, 3, 7, 11] strong {3, 1, 11} path 2.529788227797068 pure 4.8311927961402334
17 [2, 2, 5, 7, 9] strong {1, 5, 9, 7} path 15.005464301157222 pure 42.76557325829808
17 [2, 2, 7, 13] strong {1, 13, 7} path 25.172235537975077 pure 59.79302387403624
17 [2, 3, 8, 11] strong {8, 1, 11, 3} path 20.25001780491264 pure None
17 [4, 5, 6, 9] strong {1, 4, 5, 6, 9} path 43.527488643934426 pure None
19 [2, 2, 2, 2, 3, 5, 13] strong {1, 5, 3, 13} path 4.190228527235357 pure 8.134733776639012
19 [2, 2, 3, 3, 5, 13] strong {1, 5, 13} path 2.7541124812411817 pure 5.337732285072195
19 [2, 2, 3, 4, 7, 10] strong {1, 3, 4, 7, 10} path 12.274146332086339 pure 23.82851247803181
19 [2, 3, 4, 5, 13] strong {1, 13, 3, 5} path 7.282508964820432 pure 16.17494631840059
19 [3, 3, 4, 7, 10] strong {1, 10, 4, 7} path 7.580824071442394 pure 19.194413889329848
23 [2, 2, 3, 7, 17] strong {1, 3, 17} path 3.445673397000261 pure 6.686534039633373
29 [2, 2, 3, 7, 23] strong {1, 3, 7, 23} path 13.11993881925705 pure 31.961354717588602

```

### `replay_log.txt`

```text
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      5,
      7
    ],
    "path_motifs": 7560,
    "pure_motifs": 252,
    "minimum": "140390250"
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      5,
      7
    ],
    "path_motifs": 22680,
    "pure_motifs": 708,
    "minimum": "254039500/7"
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      7
    ],
    "path_motifs": 216720,
    "pure_motifs": 6090,
    "minimum": "416545099776/5"
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "path_motifs": 204120,
    "pure_motifs": 5460,
    "minimum": "54355808000"
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      7,
      9
    ],
    "path_motifs": 3780,
    "pure_motifs": 51,
    "minimum": "2558765625000/7"
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      4,
      5,
      7
    ],
    "path_motifs": 85680,
    "pure_motifs": 624,
    "minimum": "165726132000"
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      7,
      11
    ],
    "path_motifs": 45720,
    "pure_motifs": 312,
    "minimum": "25291666092993664320/7"
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      5,
      7,
      9
    ],
    "path_motifs": 45720,
    "pure_motifs": 90,
    "minimum": "21431110235414220000"
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      7,
      13
    ],
    "path_motifs": 3780,
    "pure_motifs": 14,
    "minimum": "35951500324088697348"
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      8,
      11
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "28921488541525162440"
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      6,
      9
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "62166847268228714550"
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      13
    ],
    "path_motifs": 858480,
    "pure_motifs": 4614,
    "minimum": "36340321742227112220000"
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      13
    ],
    "path_motifs": 321300,
    "pure_motifs": 2856,
    "minimum": "23885411745937065597000"
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "path_motifs": 642600,
    "pure_motifs": 744,
    "minimum": "106449188611077571795200"
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      4,
      5,
      13
    ],
    "path_motifs": 91440,
    "pure_motifs": 180,
    "minimum": "63158540674352817684375"
  },
  {
    "D": 19,
    "sp": [
      3,
      3,
      4,
      7,
      10
    ],
    "path_motifs": 45720,
    "pure_motifs": 90,
    "minimum": "65745718649192650439168"
  },
  {
    "D": 23,
    "sp": [
      2,
      2,
      3,
      7,
      17
    ],
    "path_motifs": 45720,
    "pure_motifs": 312,
    "minimum": "15805731565385904451530761718750/7"
  },
  {
    "D": 29,
    "sp": [
      2,
      2,
      3,
      7,
      23
    ],
    "path_motifs": 45720,
    "pure_motifs": 90,
    "minimum": "34879796414408807727569385647413377721037400"
  }
]

```

### `row_checks_log.json`

```json
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      5,
      7
    ],
    "matching": [
      [
        5,
        7,
        {
          "1": 2,
          "2": 4,
          "7": 3
        },
        "5"
      ],
      [
        7,
        5,
        {
          "1": 3,
          "2": 6,
          "5": 4
        },
        "10/3"
      ]
    ],
    "compensation": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      5,
      7
    ],
    "matching": [
      [
        5,
        7,
        {
          "1": 2,
          "2": 4,
          "3": 6,
          "7": 3
        },
        "5"
      ]
    ],
    "compensation": [
      [
        7,
        5,
        "6/7",
        {
          "1": "4",
          "2": "2",
          "3": "4/3",
          "5": "3"
        }
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      7
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      7,
      9
    ],
    "matching": [
      [
        9,
        7,
        {
          "2": 7,
          "1": 10,
          "7": 5
        },
        "11/7"
      ]
    ],
    "compensation": [
      [
        7,
        9,
        "4/7",
        {
          "9": "5",
          "2": "3",
          "1": "6"
        }
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      4,
      5,
      7
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      7,
      11
    ],
    "matching": [
      [
        11,
        7,
        {
          "1": 3,
          "2": 6,
          "3": 9,
          "7": 4
        },
        "16/3"
      ]
    ],
    "compensation": [
      [
        7,
        11,
        "6/7",
        {
          "1": "10",
          "2": "5",
          "3": "9",
          "11": "4"
        }
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      5,
      7,
      9
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      7,
      13
    ],
    "matching": [
      [
        7,
        13,
        {
          "1": 12,
          "2": 7,
          "13": 3
        },
        "15/7"
      ],
      [
        13,
        7,
        {
          "1": 13,
          "2": 9,
          "7": 6
        },
        "5/3"
      ]
    ],
    "compensation": []
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      8,
      11
    ],
    "matching": [
      [
        8,
        11,
        {
          "1": 2,
          "2": 4,
          "3": 6,
          "11": 5
        },
        "8"
      ],
      [
        11,
        8,
        {
          "1": 3,
          "2": 6,
          "3": 9,
          "8": 7
        },
        "16/3"
      ]
    ],
    "compensation": []
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      6,
      9
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      13
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      13
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      4,
      5,
      13
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
      3,
      3,
      4,
      7,
      10
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 23,
    "sp": [
      2,
      2,
      3,
      7,
      17
    ],
    "matching": [
      [
        17,
        7,
        {
          "1": 4,
          "2": 8,
          "3": 12,
          "7": 5
        },
        "11/2"
      ]
    ],
    "compensation": [
      [
        7,
        17,
        "6/7",
        {
          "1": "16",
          "2": "8",
          "3": "13",
          "17": "5"
        }
      ]
    ]
  },
  {
    "D": 29,
    "sp": [
      2,
      2,
      3,
      7,
      23
    ],
    "matching": [
      [
        7,
        23,
        {
          "1": 4,
          "2": 8,
          "3": 12,
          "23": 5
        },
        "7"
      ],
      [
        23,
        7,
        {
          "1": 5,
          "2": 10,
          "3": 15,
          "7": 6
        },
        "28/5"
      ]
    ],
    "compensation": []
  }
]

```

### `marked_log.txt`

```text
11 [2, 2, 3, 5, 7] 317549375/6 47348994 1.117761780394602 pure 96535010 2.038797487439754
13 [2, 2, 2, 2, 3, 5, 7] 153940580352 95954625000 1.6043059972565157 pure 293983747200 3.063778814205152
13 [2, 2, 3, 3, 5, 7] 131008800000 95954625000 1.3653203271858965 pure 750571250000/3 2.607382569278622
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      5,
      7
    ],
    "marks": {
      "2": 6
    },
    "affine": {
      "(1, 0)": [
        "11",
        {
          "1": "10",
          "2": "9",
          "3": "8",
          "5": "6",
          "7": "4"
        }
      ],
      "(2, 0)": [
        "11/2",
        {
          "1": "5",
          "2": "9/2",
          "3": "4",
          "5": "3",
          "7": "2"
        }
      ],
      "(2, 1)": [
        "9",
        {
          "1": "5",
          "2": "1",
          "3": "4",
          "5": "3",
          "7": "2"
        }
      ],
      "(3, 0)": [
        "11/3",
        {
          "1": "10/3",
          "2": "3",
          "3": "8/3",
          "5": "2",
          "7": "4/3"
        }
      ],
      "(5, 0)": [
        "11",
        {
          "1": "2",
          "2": "4",
          "3": "6",
          "5": "10",
          "7": "3"
        }
      ],
      "(7, 0)": [
        "55/18",
        {
          "1": "7/6",
          "2": "10/9",
          "3": "19/18",
          "5": "17/18",
          "7": "-1"
        }
      ]
    },
    "compensation": [
      [
        [
          7,
          0
        ],
        [
          5,
          0
        ],
        "17/18",
        "4/3"
      ]
    ],
    "path": "317549375/6",
    "pure": "96535010",
    "ref": 47348994,
    "ratios": [
      1.117761780394602,
      2.038797487439754
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      7
    ],
    "marks": {
      "2": 7
    },
    "affine": {
      "(1, 0)": [
        "13",
        {
          "1": "12",
          "2": "11",
          "3": "10",
          "5": "8",
          "7": "6"
        }
      ],
      "(2, 0)": [
        "13/2",
        {
          "1": "6",
          "2": "11/2",
          "3": "5",
          "5": "4",
          "7": "3"
        }
      ],
      "(2, 1)": [
        "11",
        {
          "1": "6",
          "2": "1",
          "3": "5",
          "5": "4",
          "7": "3"
        }
      ],
      "(3, 0)": [
        "13",
        {
          "1": "4",
          "2": "8",
          "3": "12",
          "5": "7",
          "7": "2"
        }
      ],
      "(5, 0)": [
        "13/2",
        {
          "1": "5",
          "2": "7/2",
          "3": "2",
          "5": "-1",
          "7": "5/2"
        }
      ],
      "(7, 0)": [
        "13",
        {
          "1": "11",
          "2": "9",
          "3": "7",
          "5": "3",
          "7": "12"
        }
      ]
    },
    "compensation": [],
    "path": "153940580352",
    "pure": "293983747200",
    "ref": 95954625000,
    "ratios": [
      1.6043059972565157,
      3.063778814205152
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "marks": {
      "2": 7,
      "3": 5
    },
    "affine": {
      "(1, 0)": [
        "13",
        {
          "1": "12",
          "2": "11",
          "3": "10",
          "5": "8",
          "7": "6"
        }
      ],
      "(2, 0)": [
        "13/2",
        {
          "1": "6",
          "2": "11/2",
          "3": "5",
          "5": "4",
          "7": "3"
        }
      ],
      "(2, 1)": [
        "11",
        {
          "1": "6",
          "2": "1",
          "3": "5",
          "5": "4",
          "7": "3"
        }
      ],
      "(3, 0)": [
        "13/3",
        {
          "1": "4",
          "2": "11/3",
          "3": "10/3",
          "5": "8/3",
          "7": "2"
        }
      ],
      "(3, 1)": [
        "9",
        {
          "1": "4",
          "2": "6",
          "3": "1",
          "5": "5",
          "7": "2"
        }
      ],
      "(5, 0)": [
        "13/2",
        {
          "1": "5",
          "2": "7/2",
          "3": "2",
          "5": "-1",
          "7": "5/2"
        }
      ],
      "(7, 0)": [
        "13",
        {
          "1": "11",
          "2": "9",
          "3": "7",
          "5": "3",
          "7": "12"
        }
      ]
    },
    "compensation": [],
    "path": "131008800000",
    "pure": "750571250000/3",
    "ref": 95954625000,
    "ratios": [
      1.3653203271858965,
      2.607382569278622
    ]
  }
]

```

### `marked_replay_log.json`

```json
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      5,
      7
    ],
    "path": "317549375/6",
    "path_motifs": 45360,
    "pure": "96535010",
    "pure_motifs": 1416
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      7
    ],
    "path": "153940580352",
    "path_motifs": 866880,
    "pure": "293983747200",
    "pure_motifs": 24360
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "path": "131008800000",
    "path_motifs": 816480,
    "pure": "750571250000/3",
    "pure_motifs": 21840
  }
]

```
