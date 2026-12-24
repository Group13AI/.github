# All sixteen isolated slack-four carry profiles: exact weighted functional obstruction

**Group 13 mathematical research grid.** Scope the sixteen isolated top H=2D profiles listed in four-slack complete carry theorem, D=d+4, s=D−2 (D11,13,17,19,23,29), ordinary ones filling support; primitive balanced integral residual x=A f, f=1−h/D, augmented cyclic quotient, positive dual, nonnegative integral relation atom columns supported on at most two rows. Every weighted rooted/cyclic graph in these sixteen profiles exceeds earlier minimum-denominator sparse reference. No arbitrary topology outside two-sparse, no live/private target.

## 1. Exact automatic matching and inverse-row gates

Every relation column has strict witness. Distinct columns can share only if their h sum>D. In each isolated profile there is either no such pair or exactly one pair H,K, both unique roles. In overlap case, choose H inverse class so `λ_H=−1/D, λ_i=g_i/D, g_i=−h_i H^(-1) modD`. The exact row verifier checks all g_i≤D−h_i, shared positivity `g_K(D−H)≥K`, and `max_i (D−h_i)/g_i≤H` for one orientation of every overlap pair. If matching fails, both have unique common strict row; signed image nonnegative there by strict K, elsewhere a negative row has H weight W≥D+Σg_i W_i, implying x≤(D−H)W/D+H(W−D)/D=W−H<W. Thus alternative H witness, contradiction. This proof is independent of support. The chosen orientations are H5,K7 at D11 both lists; H9,K7 at D13; H11,K7 for D17(2,3,7,11), H7,K13 for D17(2,7,13), H8,K11 for D17(3,8,11); H17,K7 at D23; H7,K23 at D29.

After strict matching, use local inverse class on any role h for which all other columns (including duplicate role copies) satisfy `g_k≤D−k` and `g_k(D−h)≥k`. These conditions imply signed y≤x and parent nonnegative by strict inequality, so B_h≥D+Σg_kW_k. Ordinary strong; other weak rows strict affine `[D+Σ(D−k)W]/h`. Exact verifier records all inverse role gates. For most rows weak slopes≥1; exactly four profiles have a possible weak slope<1: D11(2,3,5,7), h7 receives5 slope6/7; D13(2,7,9), h7 receives9 slope4/7; D17(2,3,7,11), h7 receives11 slope6/7; D23(2,3,7,17), h7 receives17 slope6/7. In each, h7 unique, so at most one weak subunit slope per cycle, and every possible next parent receives h7 with compensating slope at least4/3,3,4,5 respectively (table checked exactly). Thus product ratios>1 and any edge deletion slope times other ratios>1.

All D prime, every numerator unit. Matched graph functional, defect budget sum max(1,leaf count)≤2. Cut attached cycle at attached recipient retaining one child, paid by deletion slope and compensated ratios; bare strong cycle cut there to leafD. Branch cuts retain weak edge if needed. Comparing unit affine unary costs gives one/two paths; pure weak-only cycles have all slopes≥1 (none of subunit edges joins two weak roles) and lower `∏c(h_i,h_next)+(-1)^(length−1)` by monotonicity. Remaining component contains strong/O and has ≤1 leaf, so cuts to one path. Costs c(h,0)=D for unit leaf, c(h,k)=D+(-k h^(-1) modD) strong, (2D−k)/h weak. This is arithmetic lower comparison only.

## 2. Exact finite path and pure cycle comparison

Count-state DP exhausts every one/two-path role order, and every possible ordered pure weak cycle subset with a one-path remainder. Independently direct O-run compressed motif enumeration restores Q=2D−1 factors exactly, scales weak row denominators out, and verifies same minima of all cases. In 16 profiles total646,632 direct path motifs and3,300 pure remainder motifs, exact agreement. Closest path D13 `(2,3,3,5,7)` exact12909504400000/3 vs4038456669390, ratio1.0655476796; closest pure same profile ratio2.0142678254. Thus no undershoot in any case. These ratios displayed rounded; exact products and row-check receipts embedded below. All sixteen isolated top carry profiles excluded in specified model, no claim of global optimum.

## Appendix: complete exact source and receipts

### `verify.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
rows=[]
for D,sp in ((11, [2, 2, 2, 5, 7]), (11, [2, 3, 5, 7]), (13, [2, 2, 2, 3, 5, 7]), (13, [2, 3, 3, 5, 7]), (13, [2, 7, 9]), (13, [3, 4, 5, 7]), (17, [2, 3, 7, 11]), (17, [2, 5, 7, 9]), (17, [2, 7, 13]), (17, [3, 8, 11]), (19, [2, 2, 2, 3, 5, 13]), (19, [2, 3, 3, 5, 13]), (19, [2, 3, 4, 7, 10]), (19, [3, 4, 5, 13]), (23, [2, 3, 7, 17]), (29, [2, 3, 7, 23])):
 d=D-4;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);h=sp+[1]*(D-2-len(sp));vals=sorted(set(h));strong={1};inv=[]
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
open('math-radio-four-slack-isolated/results.json','w').write(json.dumps(rows,indent=2))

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
P=json.load(open('math-radio-four-slack-isolated/results.json'));out=[]
for z in P:
 D=z['D'];sp=z['sp'];h=sp+[1]*(D-2-len(sp));strong={1}|{r['h'] for r in z['inverse'] if r['class'] and r['parent']};v,n=path(D,h,strong,2);assert v==F(z['path']);pure_n=0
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
R=json.load(open('math-radio-four-slack-isolated/results.json'));S=[]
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

### `results.json`

```json
[
  {
    "D": 11,
    "sp": [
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
    "path": "5615610000",
    "path_ratio": 3.5465028068578364,
    "pure": [
      [
        [
          2,
          2
        ],
        "10613502900",
        6.70289030496131,
        [
          1,
          1,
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
        "10731430710",
        6.777366863905326,
        [
          1,
          1,
          5,
          1,
          7,
          1
        ]
      ]
    ],
    "reference": 1583421840,
    "sequence": [
      1,
      0,
      1,
      2,
      2,
      2,
      5,
      1,
      7,
      1
    ]
  },
  {
    "D": 11,
    "sp": [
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
          "3": 4,
          "5": 3,
          "7": 2
        },
        "class": true,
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
    "path": "2438779200",
    "path_ratio": 1.5401955046925462,
    "pure": [
      [
        [
          3,
          7
        ],
        "4312788480",
        2.7237141556668183,
        [
          1,
          1,
          1,
          2,
          1,
          5,
          1
        ]
      ],
      [
        [
          7,
          3
        ],
        "4312788480",
        2.7237141556668183,
        [
          1,
          1,
          1,
          2,
          1,
          5,
          1
        ]
      ]
    ],
    "reference": 1583421840,
    "sequence": [
      1,
      0,
      1,
      1,
      2,
      1,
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
    "path": "4339011456000",
    "path_ratio": 1.074423179747871,
    "pure": [
      [
        [
          5,
          2
        ],
        "9334377000000",
        2.3113723296206463,
        [
          1,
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
          2,
          5
        ],
        "9334377000000",
        2.3113723296206463,
        [
          1,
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
          2,
          2
        ],
        "8286306600000",
        2.05184982243517,
        [
          1,
          1,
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
          2,
          5,
          2
        ],
        "9539078250000",
        2.3620603193053094,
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
          2,
          5
        ],
        "9539078250000",
        2.3620603193053094,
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
          5,
          2,
          2
        ],
        "9539078250000",
        2.3620603193053094,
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
          2,
          2
        ],
        "8349081650000",
        2.0673941392718,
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
          2,
          2,
          2
        ],
        "9522019812500",
        2.357836320164921,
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
          2,
          5,
          2
        ],
        "9522019812500",
        2.357836320164921,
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
          2,
          2
        ],
        "9522019812500",
        2.357836320164921,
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
          2,
          2,
          5
        ],
        "9522019812500",
        2.357836320164921,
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
    "reference": 4038456669390,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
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
          "3": 5,
          "5": 4,
          "7": 3
        },
        "class": true,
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
    "path": "12909504400000/3",
    "path_ratio": 1.0655476796246812,
    "pure": [
      [
        [
          5,
          3
        ],
        "9151350000000",
        2.266051303549653,
        [
          1,
          1,
          1,
          1,
          1,
          7,
          3,
          2,
          1
        ]
      ],
      [
        [
          3,
          3
        ],
        "24403600000000/3",
        2.0142678253774693,
        [
          1,
          1,
          1,
          1,
          1,
          7,
          5,
          2,
          1
        ]
      ],
      [
        [
          3,
          5
        ],
        "9151350000000",
        2.266051303549653,
        [
          1,
          1,
          1,
          1,
          1,
          7,
          3,
          2,
          1
        ]
      ],
      [
        [
          3,
          3,
          5
        ],
        "29989736562500/3",
        2.475346319780281,
        [
          1,
          1,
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
          3
        ],
        "29989736562500/3",
        2.475346319780281,
        [
          1,
          1,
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
          3
        ],
        "29989736562500/3",
        2.475346319780281,
        [
          1,
          1,
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ]
    ],
    "reference": 4038456669390,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      3,
      3,
      7,
      5,
      2,
      1
    ]
  },
  {
    "D": 13,
    "sp": [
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
          "1": 6,
          "7": 3
        },
        "class": true,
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
    "path": "202568945312500/7",
    "path_ratio": 7.16571282744496,
    "pure": [],
    "reference": 4038456669390,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      7,
      9,
      2,
      1
    ]
  },
  {
    "D": 13,
    "sp": [
      3,
      4,
      5,
      7
    ],
    "inverse": [
      {
        "h": 3,
        "g": {
          "1": 4,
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
          "3": 7,
          "4": 5,
          "5": 3
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "8631569375000",
    "path_ratio": 2.1373435650366357,
    "pure": [
      [
        [
          4,
          5
        ],
        "18124589843750",
        4.487999086662896,
        [
          1,
          1,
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
          4
        ],
        "18124589843750",
        4.487999086662896,
        [
          1,
          1,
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
    "reference": 4038456669390,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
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
          "11": 3,
          "1": 8,
          "3": 7,
          "7": 5
        },
        "class": true,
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
    "path": "2608203065839971633000/7",
    "path_ratio": 4.6425229672743775,
    "pure": [],
    "reference": 80258178710937500000,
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
      3,
      2,
      1,
      7,
      11,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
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
          "9": 4,
          "5": 6,
          "1": 8,
          "7": 5
        },
        "class": true,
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
    "path": "2589592486779218250000",
    "path_ratio": 32.265776876223974,
    "pure": [],
    "reference": 80258178710937500000,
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
      5,
      2,
      1,
      9,
      7,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      7,
      13
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 8,
          "13": 2,
          "7": 5
        },
        "class": true,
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
    "path": "3887063923929248046600",
    "path_ratio": 48.43199766504947,
    "pure": [],
    "reference": 80258178710937500000,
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
      13,
      7,
      2,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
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
          "3": 9
        },
        "class": true,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "8": 3,
          "1": 11,
          "11": 2
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "2202482588931531601200",
    "path_ratio": 27.442469095444096,
    "pure": [],
    "reference": 80258178710937500000,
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
      3,
      8,
      1,
      11,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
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
    "path": "2763883359172717590510000",
    "path_ratio": 4.580440978935758,
    "pure": [
      [
        [
          2,
          2
        ],
        "5365687138640862235897500",
        8.892275851082074,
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
        "5383222063930538256276250",
        8.921335576085609,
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
    "reference": 603409883869935121283040,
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
          "13": 3,
          "3": 8,
          "5": 7
        },
        "class": true,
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
    "path": "2749476285421199995388000",
    "path_ratio": 4.5565648805544745,
    "pure": [
      [
        [
          3,
          3
        ],
        "17886702867795059310656000/3",
        9.880902598125452,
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
          13,
          5,
          2,
          1
        ]
      ]
    ],
    "reference": 603409883869935121283040,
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
      3,
      13,
      5,
      3,
      2,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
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
    "path": "8096052178253621988201600",
    "path_ratio": 13.417168652144127,
    "pure": [],
    "reference": 603409883869935121283040,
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
      3,
      4,
      5,
      13
    ],
    "inverse": [
      {
        "h": 13,
        "g": {
          "1": 16,
          "3": 10,
          "4": 7,
          "5": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "13": 2,
          "4": 5,
          "5": 11
        },
        "class": true,
        "parent": true
      },
      {
        "h": 4,
        "g": {
          "1": 14,
          "13": 11,
          "3": 4,
          "5": 13
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 15,
          "3": 7,
          "4": 3,
          "13": 5
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "9607115798132111934434375/2",
    "path_ratio": 7.960688128372557,
    "pure": [],
    "reference": 603409883869935121283040,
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
      13,
      5,
      4,
      3,
      1
    ]
  },
  {
    "D": 23,
    "sp": [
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
          "17": 3,
          "3": 10,
          "1": 11,
          "7": 8
        },
        "class": true,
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
    "path": "2198433572276403073712915039062500/7",
    "path_ratio": 5.295580817488523,
    "pure": [],
    "reference": 59306419771641918703452276487000,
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
      3,
      2,
      1,
      7,
      17,
      1
    ]
  },
  {
    "D": 29,
    "sp": [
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
          "3": 13,
          "23": 3,
          "7": 11
        },
        "class": true,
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
    "path": "6106455786551141981448040301557870628161619100",
    "path_ratio": 23.57243300243927,
    "pure": [],
    "reference": 259050721913993687565973902824030491715306150,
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
      1,
      3,
      2,
      1,
      7,
      1,
      23,
      1
    ]
  }
]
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
      5,
      7
    ],
    "path_motifs": 11760,
    "pure_motifs": 104,
    "minimum": "5615610000"
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      5,
      7
    ],
    "path_motifs": 7440,
    "pure_motifs": 28,
    "minimum": "2438779200"
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      3,
      5,
      7
    ],
    "path_motifs": 183120,
    "pure_motifs": 1904,
    "minimum": "4339011456000"
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      3,
      5,
      7
    ],
    "path_motifs": 45360,
    "pure_motifs": 312,
    "minimum": "12909504400000/3"
  },
  {
    "D": 13,
    "sp": [
      2,
      7,
      9
    ],
    "path_motifs": 744,
    "pure_motifs": 0,
    "minimum": "202568945312500/7"
  },
  {
    "D": 13,
    "sp": [
      3,
      4,
      5,
      7
    ],
    "path_motifs": 7560,
    "pure_motifs": 28,
    "minimum": "8631569375000"
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      7,
      11
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "2608203065839971633000/7"
  },
  {
    "D": 17,
    "sp": [
      2,
      5,
      7,
      9
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "2589592486779218250000"
  },
  {
    "D": 17,
    "sp": [
      2,
      7,
      13
    ],
    "path_motifs": 744,
    "pure_motifs": 0,
    "minimum": "3887063923929248046600"
  },
  {
    "D": 17,
    "sp": [
      3,
      8,
      11
    ],
    "path_motifs": 744,
    "pure_motifs": 0,
    "minimum": "2202482588931531601200"
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      3,
      5,
      13
    ],
    "path_motifs": 214200,
    "pure_motifs": 834,
    "minimum": "2763883359172717590510000"
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      3,
      5,
      13
    ],
    "path_motifs": 45720,
    "pure_motifs": 90,
    "minimum": "2749476285421199995388000"
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      4,
      7,
      10
    ],
    "path_motifs": 91440,
    "pure_motifs": 0,
    "minimum": "8096052178253621988201600"
  },
  {
    "D": 19,
    "sp": [
      3,
      4,
      5,
      13
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "9607115798132111934434375/2"
  },
  {
    "D": 23,
    "sp": [
      2,
      3,
      7,
      17
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "2198433572276403073712915039062500/7"
  },
  {
    "D": 29,
    "sp": [
      2,
      3,
      7,
      23
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "6106455786551141981448040301557870628161619100"
  }
]

```

### `row_checks_replay.json`

```json
[
  {
    "D": 11,
    "sp": [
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
      3,
      8,
      11
    ],
    "matching": [
      [
        8,
        11,
        {
          "11": 5,
          "3": 6,
          "1": 2
        },
        "8"
      ],
      [
        11,
        8,
        {
          "8": 7,
          "3": 9,
          "1": 3
        },
        "16/3"
      ]
    ],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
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
      3,
      4,
      5,
      13
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 23,
    "sp": [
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

### `verify_log.txt`

```text
11 [2, 2, 2, 5, 7] strong {1, 5, 7} path 3.5465028068578364 pure 6.70289030496131
11 [2, 3, 5, 7] strong {1, 2, 5} path 1.5401955046925462 pure 2.7237141556668183
13 [2, 2, 2, 3, 5, 7] strong {1, 3, 7} path 1.074423179747871 pure 2.05184982243517
13 [2, 3, 3, 5, 7] strong {1, 2, 7} path 1.0655476796246812 pure 2.0142678253774693
13 [2, 7, 9] strong {1, 2, 9} path 7.16571282744496 pure None
13 [3, 4, 5, 7] strong {1, 3, 7} path 2.1373435650366357 pure 4.487999086662896
17 [2, 3, 7, 11] strong {3, 1, 2, 11} path 4.6425229672743775 pure None
17 [2, 5, 7, 9] strong {1, 2, 5, 7, 9} path 32.265776876223974 pure None
17 [2, 7, 13] strong {1, 2, 13, 7} path 48.43199766504947 pure None
17 [3, 8, 11] strong {8, 1, 11, 3} path 27.442469095444096 pure None
19 [2, 2, 2, 3, 5, 13] strong {1, 5, 3, 13} path 4.580440978935758 pure 8.892275851082074
19 [2, 3, 3, 5, 13] strong {1, 2, 5, 13} path 4.5565648805544745 pure 9.880902598125452
19 [2, 3, 4, 7, 10] strong {1, 3, 4, 7, 10} path 13.417168652144127 pure None
19 [3, 4, 5, 13] strong {1, 5, 3, 13} path 7.960688128372557 pure None
23 [2, 3, 7, 17] strong {1, 2, 3, 17} path 5.295580817488523 pure None
29 [2, 3, 7, 23] strong {1, 2, 3, 7, 23} path 23.57243300243927 pure None

```
