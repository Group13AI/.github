# Nine small-complement inverse failures: exact weighted functional obstruction

**Group 13 mathematical research grid.** Scope nine finite small-complement cases left by broad slack-four theorem: extra5 a2 D11,13; a3 D11,14,17; a4 D13,17,21; extra2+4 a3 D13. D=d+4,s=D−2, primitive integral balanced residual x=A f, augmented cyclic quotient, positive dual and nonnegative integral relation atom columns supported on at most two rows. All nine excluded from strict improvement over prior sparse reference. Tiny D≤10 still separate. No private target data.

## 1. Matching and actual positive-class bounds

The companion signed Hall row-box theorem gives exact matching for all nine (one potential minimal deficient set each, every signed class uniform row polytope bound independently verified). Name B=D−a, A=a, extras weak. A inverse-class upper/parent safety checked exactly; A and O strong D+Σg_kW_k. Set m=max extra, r=m B^(-1) modD, l=ceil(m/r), j=1−l B^(-1) modD. Exact upper difference vector δ_k=−j k modD−(D−k) in verifier: δ_B=l, δ_A=−l, all extras and O negative. O row cannot reject since `−δ_O·(D−B)≥l`, A strong α_A(B)=1 pays it, weak extra k strict slope on B a/k pays because `−δ_k·a≥l k`, all exact finite checks. Hence B alone must reject positive class, giving `l B_B≥D+Σ(-δ_k)W_k`. E weak strict `[D+Σ(D−k)W]/k`, leaves D/gcd(D,h). These are necessary affine costs; B→O sometimes subunit slope, so cannot assume all individual ratios >1.

## 2. Exact compressed cycle slope compensation

All h unit in these profiles, so mod-prime defect budget sum max(1,leaf count)≤2. Enumerate every cyclic order of a nonempty subset of special roles, inserting optional O into each cyclic gap; collapse any longer O run to this representation, removing only O→O slope D−1≥1. Pure O cycle trivial. Exact compressed slope-product enumeration verifies min1 and no miss in every case (75 cycles per three-special profile,628 for last four-special case). Thus every actual cycle has product slopes≥1; positive affine intercepts yield any deletion slope times other diagonal/weight ratios>1, paying negative cycle term. Cut attached cycle retaining another child at unit weight, pure strong cycle at A/O leafD. Branch cuts reduce products, even if discarded slope<1; if cycle recipient the deletion compensation just proved pays its actual slope. Pure all-weak cycle factor monotone in weights because product slopes≥1 makes each derivative positive even in negative sign. Thus lower unit factor product unary costs + sign. Remainder has strong A/O and ≤1 leaf, cuts to one path. Again comparisons are arithmetic, not feasible modified graph assertions.

## 3. Exact finite results

Count-state DP over role multiset, last role, path count, exact unary affine costs; evaluate all one/two paths and all ordered pure weak cycle subsets and single-path remainder. All nine path lower/reference ratios>1, closest D11 a3 extra5 exact15499876392/5>1583421840, ratio1.9577696859; all pure ratios≥4.16842. No numerical tolerance. This closes nine finite inverse-inadmissible small complements.

## Appendix: exact source and receipts (matching companion certificate separate)

### `residual9.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[]
for D,a,ext in ((11,2,(5,)),(13,2,(5,)),(11,3,(5,)),(14,3,(5,)),(17,3,(5,)),(13,4,(5,)),(17,4,(5,)),(21,4,(5,)),(13,3,(2,4))):
 B=D-a;d=D-4;sp=(a,B,*ext);h=sp+(1,)*(D-2-len(sp));vals=tuple(sorted(set(h)));cnt=tuple(h.count(v) for v in vals)
 ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 r=(max(ext)*pow(B,-1,D))%D;l=(max(ext)+r-1)//r;j=(1-l*pow(B,-1,D))%D;delta={k:(-j*k)%D-(D-k) for k in vals};assert delta[B]==l and delta[a]==-l and all(delta[k]<0 and (-delta[k])*a>=l*k for k in ext)
 # O strong offsets any positive class (actual inequality check for B child).
 assert -delta[1]*(D-B)>=l
 G={k:(-k*pow(a,-1,D))%D for k in vals if k!=a};assert all(v<=D-k and v*(D-a)>=k for k,v in G.items())
 def sl(i,k):return F(-delta[k],l) if i==B else F((-k*pow(i,-1,D))%D) if i in (1,a) else F(D-k,i)
 def c(i,k):return F(D,math.gcd(D,i)) if k is None else sl(i,k)+F(D,l if i==B else 1 if i in (1,a) else i)
 cycprod=[]
 for n in range(1,len(sp)+1):
  for q in set(itertools.permutations(sp,n)):
   for bits in itertools.product((0,1),repeat=n):
    seq=tuple(v for k,b in zip(q,bits) for v in ((k,1) if b else (k,)))
    if len(seq)<2 or seq.count(1)>h.count(1):continue
    z=math.prod(sl(i,k) for i,k in zip(seq,seq[1:]+seq[:1]));cycprod.append((z,seq))
 # only single-special all O if odd compression with >1 ordinary represented by inserting O-O, factor D-1.
 bad=[(str(z),q) for z,q in cycprod if z<1]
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
 z=dp(cnt,None,0,2);pure=[];weak=(B,*ext)
 for n in range(2,len(weak)+1):
  for q in set(itertools.permutations(weak,n)):
   assert math.prod(sl(i,k) for i,k in zip(q,q[1:]+q[:1]))>=1
   rem=list(cnt)
   for k in q:rem[vals.index(k)]-=1
   v=(math.prod(c(i,k) for i,k in zip(q,q[1:]+q[:1]))+(-1)**(n-1))*dp(tuple(rem),None,0,1);pure.append(v)
 out.append({'D':D,'a':a,'ext':ext,'delta':delta,'min_slope':str(min(cycprod)[0]),'cycle_miss':bad,'compressed_cycles':len(cycprod),'path':str(z),'pure':str(min(pure)),'ref':ref,'ratios':[float(z/ref),float(min(pure)/ref)]});print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### `residual9_log.txt`

```text
{'D': 11, 'a': 2, 'ext': (5,), 'delta': {1: -1, 2: -2, 5: -5, 9: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '4528427904', 'pure': '13554547776', 'ref': 1583421840, 'ratios': [2.8598998634501593, 8.560288505304436]}
{'D': 13, 'a': 2, 'ext': (5,), 'delta': {1: -1, 2: -2, 5: -5, 11: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '13275478125000', 'pure': '37628906250000', 'ref': 4038456669390, 'ratios': [3.2872652133730167, 9.317645162621929]}
{'D': 11, 'a': 3, 'ext': (5,), 'delta': {1: -1, 3: -3, 5: -5, 8: 3}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '15499876392/5', 'pure': '50970747366/5', 'ref': 1583421840, 'ratios': [1.9577696859353664, 6.438050313364378]}
{'D': 14, 'a': 3, 'ext': (5,), 'delta': {1: -10, 3: -2, 5: -8, 11: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '4740129974645856/5', 'pure': '3065092695543060', 'ref': 232639058792140, 'ratios': [4.075093837859017, 13.175314203285533]}
{'D': 17, 'a': 3, 'ext': (5,), 'delta': {1: -12, 3: -2, 5: -9, 14: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '353215808739657757278', 'pure': '1152598954834672681644', 'ref': 80258178710937500000, 'ratios': [4.400994570432756, 14.361140177201625]}
{'D': 13, 'a': 4, 'ext': (5,), 'delta': {1: -4, 4: -3, 5: -7, 9: 3}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '9401892500000', 'pure': '72617187500000/3', 'ref': 4038456669390, 'ratios': [2.328090473586816, 5.993806829756797]}
{'D': 17, 'a': 4, 'ext': (5,), 'delta': {1: -9, 4: -2, 5: -11, 13: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '3259218598825023851247/10', 'pure': '948105591880133980062', 'ref': 80258178710937500000, 'ratios': [4.060917717262952, 11.81319595221424]}
{'D': 21, 'a': 4, 'ext': (5,), 'delta': {1: -11, 4: -2, 5: -13, 17: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '22566886444108745697497981715', 'pure': '66104270890569073178287859952', 'ref': 5147240597729931934963767114, 'ratios': [4.384268816589093, 12.842661934187182]}
{'D': 13, 'a': 3, 'ext': (2, 4), 'delta': {1: -5, 2: -10, 3: -2, 4: -7, 10: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 628, 'path': '8888343750000', 'pure': '16833984375000', 'ref': 4038456669390, 'ratios': [2.2009258678866956, 4.168420204330863]}
[
  {
    "D": 11,
    "a": 2,
    "ext": [
      5
    ],
    "delta": {
      "1": -1,
      "2": -2,
      "5": -5,
      "9": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "4528427904",
    "pure": "13554547776",
    "ref": 1583421840,
    "ratios": [
      2.8598998634501593,
      8.560288505304436
    ]
  },
  {
    "D": 13,
    "a": 2,
    "ext": [
      5
    ],
    "delta": {
      "1": -1,
      "2": -2,
      "5": -5,
      "11": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "13275478125000",
    "pure": "37628906250000",
    "ref": 4038456669390,
    "ratios": [
      3.2872652133730167,
      9.317645162621929
    ]
  },
  {
    "D": 11,
    "a": 3,
    "ext": [
      5
    ],
    "delta": {
      "1": -1,
      "3": -3,
      "5": -5,
      "8": 3
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "15499876392/5",
    "pure": "50970747366/5",
    "ref": 1583421840,
    "ratios": [
      1.9577696859353664,
      6.438050313364378
    ]
  },
  {
    "D": 14,
    "a": 3,
    "ext": [
      5
    ],
    "delta": {
      "1": -10,
      "3": -2,
      "5": -8,
      "11": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "4740129974645856/5",
    "pure": "3065092695543060",
    "ref": 232639058792140,
    "ratios": [
      4.075093837859017,
      13.175314203285533
    ]
  },
  {
    "D": 17,
    "a": 3,
    "ext": [
      5
    ],
    "delta": {
      "1": -12,
      "3": -2,
      "5": -9,
      "14": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "353215808739657757278",
    "pure": "1152598954834672681644",
    "ref": 80258178710937500000,
    "ratios": [
      4.400994570432756,
      14.361140177201625
    ]
  },
  {
    "D": 13,
    "a": 4,
    "ext": [
      5
    ],
    "delta": {
      "1": -4,
      "4": -3,
      "5": -7,
      "9": 3
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "9401892500000",
    "pure": "72617187500000/3",
    "ref": 4038456669390,
    "ratios": [
      2.328090473586816,
      5.993806829756797
    ]
  },
  {
    "D": 17,
    "a": 4,
    "ext": [
      5
    ],
    "delta": {
      "1": -9,
      "4": -2,
      "5": -11,
      "13": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "3259218598825023851247/10",
    "pure": "948105591880133980062",
    "ref": 80258178710937500000,
    "ratios": [
      4.060917717262952,
      11.81319595221424
    ]
  },
  {
    "D": 21,
    "a": 4,
    "ext": [
      5
    ],
    "delta": {
      "1": -11,
      "4": -2,
      "5": -13,
      "17": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "22566886444108745697497981715",
    "pure": "66104270890569073178287859952",
    "ref": 5147240597729931934963767114,
    "ratios": [
      4.384268816589093,
      12.842661934187182
    ]
  },
  {
    "D": 13,
    "a": 3,
    "ext": [
      2,
      4
    ],
    "delta": {
      "1": -5,
      "2": -10,
      "3": -2,
      "4": -7,
      "10": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 628,
    "path": "8888343750000",
    "pure": "16833984375000",
    "ref": 4038456669390,
    "ratios": [
      2.2009258678866956,
      4.168420204330863
    ]
  }
]

```

### `hall_large.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F

def certify(D,sp):
 h=tuple(sp)+(1,)*(D-2-len(sp));n=len(h);q=tuple(D-k for k in h);T=[]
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
for D,sp in ((11,[2,5,9]),(13,[2,5,11]),(11,[3,5,8]),(14,[3,5,11]),(17,[3,5,14]),(13,[4,5,9]),(17,[4,5,13]),(21,[4,5,17]),(13,[2,3,4,10])):
 r=certify(D,sp);out.append(r);print(D,sp,r['certified'],r['miss'],flush=True)
open('math-radio-four-slack-small-tiny/hall_large_results.json','w').write(json.dumps(out,indent=2))

```

### `hall_large_results.json`

```json
[
  {
    "D": 11,
    "sp": [
      2,
      5,
      9
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        5,
        [
          1,
          8,
          -1,
          6,
          6,
          6,
          6,
          6,
          6
        ],
        9
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      5,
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
          1,
          9,
          -1,
          7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ],
        11
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      3,
      5,
      8
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        3,
        [
          2,
          7,
          -2,
          8,
          8,
          8,
          8,
          8,
          8
        ],
        9
      ]
    ]
  },
  {
    "D": 14,
    "sp": [
      3,
      5,
      11
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        4,
        [
          2,
          8,
          -2,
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
        12
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      3,
      5,
      14
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        5,
        [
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
          12,
          12,
          12
        ],
        15
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      4,
      5,
      9
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        5,
        [
          6,
          1,
          7,
          8,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ],
        11
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      13
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        6,
        [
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
          11,
          11,
          11
        ],
        15
      ]
    ]
  },
  {
    "D": 21,
    "sp": [
      4,
      5,
      17
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        5,
        [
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
          16,
          16,
          16
        ],
        19
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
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
        12,
        4,
        [
          5,
          1,
          10,
          -1,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ],
        11
      ]
    ]
  }
]
```

### `hall_large_log.txt`

```text
11 [2, 5, 9] 1 []
13 [2, 5, 11] 1 []
11 [3, 5, 8] 1 []
14 [3, 5, 11] 1 []
17 [3, 5, 14] 1 []
13 [4, 5, 9] 1 []
17 [4, 5, 13] 1 []
21 [4, 5, 17] 1 []
13 [2, 3, 4, 10] 1 []

```
