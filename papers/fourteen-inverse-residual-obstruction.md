# Fourteen finite small-complement inverse failures: exact slack-five obstruction

**Reproduction note:** Run embedded Python verifiers with assertions enabled (not `python -O`). Independent algorithms are research-lane replays; conclusions remain limited to the stated sparse model.

**Group 13 mathematical research grid.** Scope fourteen D≥13 inverse-inadmissible small-complement profiles listed in broad small-complement theorem (extra6 a4 D13; a5 D13,16,21,26,31; extra2+5 a2 D13; a3 D14,17; a4 D13,17,21; extra3+4 a3 D13; extra2+2+4 a3 D13). D=d+5,s=D−3, primitive balanced integral residual, augmented cyclic quotient, positive dual and nonnegative integer relation atom columns supported on at most two rows. All fourteen excluded. Tiny D≤12 remain separate. No private target data.

## Matching and unique positive class

Signed Hall row-box criterion (minimal deficient S has each strict witness row intersection count 0 or≥2) certifies strict matching on every profile. Exact fractional knapsack class search finds fourteen certificates, independently replayed by grouped polytope vertex enumeration (199 row patterns,1,234 vertices, zero unresolved). Baseline strong inverse rows checked explicitly including duplicate copies; ordinary strong, other weak strict affine. For each profile select positive class j whose only possible rejecting role is large B=D−a. This checked exactly: every other row i has δ_i≤0 and for positive child δ_k its baseline slope satisfies `−δ_i slope(i,k)≥δ_k`, strict intercept positive, so cannot reject. B alone forces `δ_B B_B≥D+Σ(-δ_k)W_k`. Affine slopes positive, leaf D/gcd(D,h). Verifier searches all unique classes, chooses a proven strongest comparison, no heuristic feasibility assumption. Chosen classes and all difference vectors embedded.

## Cycle and path compensation

Weak extras lcm≤12,D≥13,a/B units ⇒prime p with exponent greater than all numerator exponents, mod-p defect budget≤2 as prior. Test every compressed cycle subset/order of special roles with optional O in each cyclic gap. Collapsing longer O runs removes only slope Q=2D−1. All compressed products verify enough for any even actual cycle: even compression product≥1, odd compression multiplied by Q≥1 if expanded to even; pure O trivial. Thus necessary deletion payment at every negative cycle recipient, attached cut retaining one child, bare strong cut at strong row with original affine slope, branch splits. Pure weak-only cycle unit lower monotone (product slopes≥1 checked for even; odd sign immediate), remainder contains strong O and cuts to one path. No modified graph feasibility claim.

Exact count-state DP all one/two path orders and pure weak subsets gives strict lower in all fourteen, closest D13 a3 extra3+4 path334039062500/3>95954625000 (ratio1.160406329), pure417548828125/2. Every comparison exact Fraction/integer. Thus all fourteen finite inverse failures closed; together with broad small-complement theorem all D≥13 small complement profiles excluded. Remaining D≤12 tiny scope separate.

## Appendix: exact complete sources and receipts

### `hall.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F

def certify(D,sp):
 h=tuple(sp)+(1,)*(D-3-len(sp));n=len(h);q=tuple(D-k for k in h);T=[]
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


out=[]
for D,sp in ((13, [4, 6, 9]), (13, [5, 6, 8]), (16, [5, 6, 11]), (21, [5, 6, 16]), (26, [5, 6, 21]), (31, [5, 6, 26]), (13, [2, 2, 5, 11]), (14, [2, 3, 5, 11]), (17, [2, 3, 5, 14]), (13, [2, 4, 5, 9]), (17, [2, 4, 5, 13]), (21, [2, 4, 5, 17]), (13, [3, 3, 4, 10]), (13, [2, 2, 3, 4, 10])):
 r=certify(D,sp);out.append(r);print(D,sp,r["certified"],r["miss"],flush=True)
open("math-radio-five-slack-small-residual/hall_results.json","w").write(json.dumps(out,indent=2))

```

### `hall_replay.py`

```python
import json,itertools,collections
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-five-slack-small-residual');data=json.loads((p/'hall_results.json').read_text())
S=collections.Counter()
for z in data:
 D=z['D'];h=tuple(z['sp'])+(1,)*(D-3-len(z['sp']));n=len(h);q=tuple(D-k for k in h)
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

### `finite.py`

```python
import math,itertools,functools,json,ast
from pathlib import Path
from fractions import Fraction as F
text=Path('math-radio-five-slack-small-general/finite_log.txt').read_text();res=ast.literal_eval(next(l[len('residual '):] for l in text.splitlines() if l.startswith('residual ')));out=[]
for ext,a,D,*_ in res:
 B=D-a;d=D-5;h=[a,B,*ext]+[1]*(D-5-len(ext));V=sorted(set(h));cnt=tuple(h.count(k) for k in V);ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1);strong={1}
 for i in V:
  if math.gcd(i,D)>1:continue
  oth=h[:];oth.remove(i);g={k:(-k*pow(i,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-i)>=k for k,v in g.items()):strong.add(i)
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 J={}
 for j in range(2,D):
  de={k:(-j*k)%D-(D-k) for k in V};pos={k:v for k,v in de.items() if v>0};reject=[]
  for i in V:
   if de[i]>0 or any(-de[i]*base(i,k)<v for k,v in pos.items() if k!=i or h.count(i)>1):reject.append(i)
  if len(reject)==1 and de[reject[0]]>0:J.setdefault(reject[0],[]).append((j,de))
 best=[]
 for j,de in J.get(B,[]):
  def sl(i,k):return F(-de[k],de[B]) if i==B else base(i,k)
  def c(i,k):return F(D,math.gcd(D,i)) if k is None else sl(i,k)+F(D,de[B] if i==B else 1 if i in strong else i)
  # Skip candidate if nonpositive slope; need cycle product compensation.
  if any(sl(i,k)<=0 for i in V for k in V if i!=k or h.count(i)>1):continue
  sp=[k for k in h if k!=1];cyc=[]
  for n in range(1,len(sp)+1):
   for q in set(itertools.permutations(sp,n)):
    for bits in itertools.product((0,1),repeat=n):
     seq=tuple(v for k,b in zip(q,bits) for v in ((k,1) if b else (k,)))
     if len(seq)<2 or seq.count(1)>h.count(1):continue
     cyc.append((math.prod(sl(i,k) for i,k in zip(seq,seq[1:]+seq[:1])),seq))
  if any((z if len(q)%2==0 else z*(2*D-1))<1 for z,q in cyc):continue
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
  z=dp(cnt,None,0,2);pure=[];weak=[i for i in sp if i not in strong]
  for n in range(2,len(weak)+1):
   for q in set(itertools.permutations(weak,n)):
    rem=list(cnt)
    for i in q:rem[V.index(i)]-=1
    if n%2==0:assert math.prod(sl(i,k) for i,k in zip(q,q[1:]+q[:1]))>=1
    pure.append((math.prod(c(i,k) for i,k in zip(q,q[1:]+q[:1]))+(-1)**(n-1))*dp(tuple(rem),None,0,1))
  v=min(z,*pure) if pure else z;best.append((v,j,de,z,min(pure) if pure else None,len(cyc)))
 if best:
  v,j,de,z,p,n=max(best,key=lambda z:z[0]);out.append({'D':D,'a':a,'ext':ext,'strong':sorted(strong),'j':j,'delta':de,'path':str(z),'pure':str(p),'ref':ref,'ratio':float(v/ref),'cycles':n})
 else:out.append({'D':D,'a':a,'ext':ext,'strong':sorted(strong),'no_compensated_class':J})
 print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### `hall_results.json`

```json
[
  {
    "D": 13,
    "sp": [
      4,
      6,
      9
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        3,
        [
          1,
          8,
          -1,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        10
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      5,
      6,
      8
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        4,
        [
          6,
          2,
          7,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ],
        10
      ]
    ]
  },
  {
    "D": 16,
    "sp": [
      5,
      6,
      11
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        6,
        [
          2,
          12,
          -2,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        13
      ]
    ]
  },
  {
    "D": 21,
    "sp": [
      5,
      6,
      16
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        6,
        [
          12,
          6,
          9,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15
        ],
        18
      ]
    ]
  },
  {
    "D": 26,
    "sp": [
      5,
      6,
      21
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        7,
        [
          17,
          10,
          9,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19
        ],
        23
      ]
    ]
  },
  {
    "D": 31,
    "sp": [
      5,
      6,
      26
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        6,
        [
          1,
          26,
          -1,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25
        ],
        28
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      5,
      11
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        6,
        [
          1,
          1,
          9,
          -1,
          7,
          7,
          7,
          7,
          7,
          7
        ],
        10
      ]
    ]
  },
  {
    "D": 14,
    "sp": [
      2,
      3,
      5,
      11
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        4,
        [
          6,
          2,
          8,
          -2,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        11
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      5,
      14
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        5,
        [
          7,
          2,
          9,
          -2,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ],
        14
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      4,
      5,
      9
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        5,
        [
          3,
          6,
          1,
          7,
          8,
          8,
          8,
          8,
          8,
          8
        ],
        10
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      4,
      5,
      13
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        6,
        [
          5,
          10,
          4,
          7,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ],
        14
      ]
    ]
  },
  {
    "D": 21,
    "sp": [
      2,
      4,
      5,
      17
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        5,
        [
          11,
          1,
          17,
          -1,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16
        ],
        18
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      3,
      3,
      4,
      10
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        4,
        [
          1,
          1,
          10,
          -1,
          9,
          9,
          9,
          9,
          9,
          9
        ],
        10
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      4,
      10
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        24,
        4,
        [
          5,
          5,
          1,
          10,
          -1,
          9,
          9,
          9,
          9,
          9
        ],
        10
      ]
    ]
  }
]
```

### `hall_replay_log.json`

```json
{
  "vertices": 1234,
  "row_patterns": 199,
  "certificates": 14,
  "profiles": 14,
  "unresolved_Hall_sets": 0
}

```

### `finite_log.txt`

```text
{'D': 13, 'a': 4, 'ext': (6,), 'strong': [1, 4], 'j': 8, 'delta': {1: -7, 4: -2, 6: -3, 9: 2}, 'path': '448906250000', 'pure': '2904687500000/3', 'ref': 95954625000, 'ratio': 4.678318007078866, 'cycles': 75}
{'D': 13, 'a': 5, 'ext': (6,), 'strong': [1, 5], 'j': 4, 'delta': {1: -3, 5: -2, 6: -5, 8: 2}, 'path': '479115000000', 'pure': '1247695312500', 'ref': 95954625000, 'ratio': 4.9931412894375855, 'cycles': 75}
{'D': 16, 'a': 5, 'ext': (6,), 'strong': [1, 5], 'j': 8, 'delta': {1: -7, 5: -3, 6: -10, 11: 3}, 'path': '231377122857078016/3', 'pure': '205348869302594688', 'ref': 16615430825849856, 'ratio': 4.641812085849488, 'cycles': 75}
{'D': 21, 'a': 5, 'ext': (6,), 'strong': [1, 5], 'j': 14, 'delta': {1: -13, 5: -2, 6: -15, 16: 2}, 'path': '446279890127397739568186850', 'pure': '1383699837710123760716152725', 'ref': 55649736755951427228637008, 'ratio': 8.019442968518096, 'cycles': 75}
{'D': 26, 'a': 5, 'ext': (6,), 'strong': [1, 5], 'j': 17, 'delta': {1: -16, 5: -2, 6: -18, 21: 2}, 'path': '7448995197059980444040215966161278664', 'pure': '23253670540531561873045198329147626172', 'ref': 836831657208294665897535057766063800, 'ratio': 8.901426150523678, 'cycles': 75}
{'D': 31, 'a': 5, 'ext': (6,), 'strong': [1, 5], 'j': 20, 'delta': {1: -19, 5: -2, 6: -21, 26: 2}, 'path': '373254200260283475263380370958798066459749071368', 'pure': '1170458923435250399973641368888655192172210967845', 'ref': 39313005206140514543285826082879754167087302582, 'ratio': 9.494420441863927, 'cycles': 75}
{'D': 13, 'a': 2, 'ext': (2, 5), 'strong': [1], 'j': 2, 'delta': {1: -1, 2: -2, 5: -5, 11: 2}, 'path': '167690250000', 'pure': '316082812500', 'ref': 95954625000, 'ratio': 1.747599451303155, 'cycles': 319}
{'D': 14, 'a': 3, 'ext': (2, 5), 'strong': [1, 3], 'j': 11, 'delta': {1: -10, 2: -6, 3: -2, 5: -8, 11: 2}, 'path': '79174284253344/5', 'pure': '184739996591136/5', 'ref': 4349107182420, 'ratio': 3.6409442643024756, 'cycles': 628}
{'D': 17, 'a': 3, 'ext': (2, 5), 'strong': [1, 3], 'j': 13, 'delta': {1: -12, 2: -7, 3: -2, 5: -9, 14: 2}, 'path': '4927012243121729178', 'pure': '11676555660815132472', 'ref': 1428220400601762924, 'ratio': 3.4497562428360453, 'cycles': 628}
{'D': 13, 'a': 4, 'ext': (2, 5), 'strong': [1, 4], 'j': 5, 'delta': {1: -4, 2: -8, 4: -3, 5: -7, 9: 3}, 'path': '180516336000', 'pure': '1020776900000/3', 'ref': 95954625000, 'ratio': 1.881267692932988, 'cycles': 628}
{'D': 17, 'a': 4, 'ext': (2, 5), 'strong': [1, 4], 'j': 10, 'delta': {1: -9, 2: -1, 4: -2, 5: -11, 13: 2}, 'path': '4253003826217951959', 'pure': '8168467666228129953', 'ref': 1428220400601762924, 'ratio': 2.9778343905646505, 'cycles': 628}
{'D': 21, 'a': 4, 'ext': (2, 5), 'strong': [1, 4], 'j': 12, 'delta': {1: -11, 2: -1, 4: -2, 5: -13, 17: 2}, 'path': '243978960081666081306524490', 'pure': '2364377922245964024297773694/5', 'ref': 55649736755951427228637008, 'ratio': 4.3841889342913, 'cycles': 628}
{'D': 13, 'a': 3, 'ext': (3, 4), 'strong': [1], 'j': 6, 'delta': {1: -5, 3: -2, 4: -7, 10: 2}, 'path': '334039062500/3', 'pure': '417548828125/2', 'ref': 95954625000, 'ratio': 1.160406329206817, 'cycles': 319}
{'D': 13, 'a': 3, 'ext': (2, 2, 4), 'strong': [1, 3], 'j': 6, 'delta': {1: -5, 2: -10, 3: -2, 4: -7, 10: 2}, 'path': '170656200000', 'pure': '323212500000', 'ref': 95954625000, 'ratio': 1.778509373571102, 'cycles': 3200}
[
  {
    "D": 13,
    "a": 4,
    "ext": [
      6
    ],
    "strong": [
      1,
      4
    ],
    "j": 8,
    "delta": {
      "1": -7,
      "4": -2,
      "6": -3,
      "9": 2
    },
    "path": "448906250000",
    "pure": "2904687500000/3",
    "ref": 95954625000,
    "ratio": 4.678318007078866,
    "cycles": 75
  },
  {
    "D": 13,
    "a": 5,
    "ext": [
      6
    ],
    "strong": [
      1,
      5
    ],
    "j": 4,
    "delta": {
      "1": -3,
      "5": -2,
      "6": -5,
      "8": 2
    },
    "path": "479115000000",
    "pure": "1247695312500",
    "ref": 95954625000,
    "ratio": 4.9931412894375855,
    "cycles": 75
  },
  {
    "D": 16,
    "a": 5,
    "ext": [
      6
    ],
    "strong": [
      1,
      5
    ],
    "j": 8,
    "delta": {
      "1": -7,
      "5": -3,
      "6": -10,
      "11": 3
    },
    "path": "231377122857078016/3",
    "pure": "205348869302594688",
    "ref": 16615430825849856,
    "ratio": 4.641812085849488,
    "cycles": 75
  },
  {
    "D": 21,
    "a": 5,
    "ext": [
      6
    ],
    "strong": [
      1,
      5
    ],
    "j": 14,
    "delta": {
      "1": -13,
      "5": -2,
      "6": -15,
      "16": 2
    },
    "path": "446279890127397739568186850",
    "pure": "1383699837710123760716152725",
    "ref": 55649736755951427228637008,
    "ratio": 8.019442968518096,
    "cycles": 75
  },
  {
    "D": 26,
    "a": 5,
    "ext": [
      6
    ],
    "strong": [
      1,
      5
    ],
    "j": 17,
    "delta": {
      "1": -16,
      "5": -2,
      "6": -18,
      "21": 2
    },
    "path": "7448995197059980444040215966161278664",
    "pure": "23253670540531561873045198329147626172",
    "ref": 836831657208294665897535057766063800,
    "ratio": 8.901426150523678,
    "cycles": 75
  },
  {
    "D": 31,
    "a": 5,
    "ext": [
      6
    ],
    "strong": [
      1,
      5
    ],
    "j": 20,
    "delta": {
      "1": -19,
      "5": -2,
      "6": -21,
      "26": 2
    },
    "path": "373254200260283475263380370958798066459749071368",
    "pure": "1170458923435250399973641368888655192172210967845",
    "ref": 39313005206140514543285826082879754167087302582,
    "ratio": 9.494420441863927,
    "cycles": 75
  },
  {
    "D": 13,
    "a": 2,
    "ext": [
      2,
      5
    ],
    "strong": [
      1
    ],
    "j": 2,
    "delta": {
      "1": -1,
      "2": -2,
      "5": -5,
      "11": 2
    },
    "path": "167690250000",
    "pure": "316082812500",
    "ref": 95954625000,
    "ratio": 1.747599451303155,
    "cycles": 319
  },
  {
    "D": 14,
    "a": 3,
    "ext": [
      2,
      5
    ],
    "strong": [
      1,
      3
    ],
    "j": 11,
    "delta": {
      "1": -10,
      "2": -6,
      "3": -2,
      "5": -8,
      "11": 2
    },
    "path": "79174284253344/5",
    "pure": "184739996591136/5",
    "ref": 4349107182420,
    "ratio": 3.6409442643024756,
    "cycles": 628
  },
  {
    "D": 17,
    "a": 3,
    "ext": [
      2,
      5
    ],
    "strong": [
      1,
      3
    ],
    "j": 13,
    "delta": {
      "1": -12,
      "2": -7,
      "3": -2,
      "5": -9,
      "14": 2
    },
    "path": "4927012243121729178",
    "pure": "11676555660815132472",
    "ref": 1428220400601762924,
    "ratio": 3.4497562428360453,
    "cycles": 628
  },
  {
    "D": 13,
    "a": 4,
    "ext": [
      2,
      5
    ],
    "strong": [
      1,
      4
    ],
    "j": 5,
    "delta": {
      "1": -4,
      "2": -8,
      "4": -3,
      "5": -7,
      "9": 3
    },
    "path": "180516336000",
    "pure": "1020776900000/3",
    "ref": 95954625000,
    "ratio": 1.881267692932988,
    "cycles": 628
  },
  {
    "D": 17,
    "a": 4,
    "ext": [
      2,
      5
    ],
    "strong": [
      1,
      4
    ],
    "j": 10,
    "delta": {
      "1": -9,
      "2": -1,
      "4": -2,
      "5": -11,
      "13": 2
    },
    "path": "4253003826217951959",
    "pure": "8168467666228129953",
    "ref": 1428220400601762924,
    "ratio": 2.9778343905646505,
    "cycles": 628
  },
  {
    "D": 21,
    "a": 4,
    "ext": [
      2,
      5
    ],
    "strong": [
      1,
      4
    ],
    "j": 12,
    "delta": {
      "1": -11,
      "2": -1,
      "4": -2,
      "5": -13,
      "17": 2
    },
    "path": "243978960081666081306524490",
    "pure": "2364377922245964024297773694/5",
    "ref": 55649736755951427228637008,
    "ratio": 4.3841889342913,
    "cycles": 628
  },
  {
    "D": 13,
    "a": 3,
    "ext": [
      3,
      4
    ],
    "strong": [
      1
    ],
    "j": 6,
    "delta": {
      "1": -5,
      "3": -2,
      "4": -7,
      "10": 2
    },
    "path": "334039062500/3",
    "pure": "417548828125/2",
    "ref": 95954625000,
    "ratio": 1.160406329206817,
    "cycles": 319
  },
  {
    "D": 13,
    "a": 3,
    "ext": [
      2,
      2,
      4
    ],
    "strong": [
      1,
      3
    ],
    "j": 6,
    "delta": {
      "1": -5,
      "2": -10,
      "3": -2,
      "4": -7,
      "10": 2
    },
    "path": "170656200000",
    "pure": "323212500000",
    "ref": 95954625000,
    "ratio": 1.778509373571102,
    "cycles": 3200
  }
]

```
