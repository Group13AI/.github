# Exact sparse functional-graph obstruction for all isolated slack-three carry profiles

**Group 13 mathematical research grid.** Scope D=d+3=s+1, the four isolated top integer-value profiles D11 `{2,2,5,7}`, D13 `{2,2,3,5,7}`, D19 `{2,2,3,5,13}` and D19 `{3,4,7,10}`, with ordinary ones filling to s=D−1. Assume primitive integral balanced residual x=A f, exact augmented cyclic quotient, positive integer shared weights and at most two nonzero rows per column. We prove every such weighted rooted/cyclic graph exceeds the earlier minimum-denominator sparse reference. The two extra-2 inherited profiles and the new D19 profile are thereby excluded in this model; other slack-three profiles and larger supports remain distinct. No live or archived data.

## 1. Matching and inverse rows

At D13 and both D19 profiles no two numerators sum above D, so strict witness overlap impossible and matching automatic. D11 can only overlap h5/h7; the previously proved isolated D11 inverse class j9 alternate witness works with any number of extra2 roles: λ_5=−1/11, λ_7=3/11, λ_2=4/11 for each, ordinary2/11. All ≤f. Strict h7 in a shared row makes y_r positive; any negative row elsewhere with h5 coefficient W gives W≥11+2Σ other coefficients, and x≤6W/11+10(W−11)/22=W−5<W. Thus a second strict h5 witness contradicts failure of matching. This is support-independent, while subsequent determinant graph argument uses ≤2 entries.

For each special H check the local inverse class j=H^(-1) mod D. If all other g_k=−j k mod D satisfy `g_k≤D−k` and `g_k(D−H)≥k`, then λ_H=−1/D, λ_other=g/D defines integer balanced y≤x. Its only possible negative rows are H itself and its parent; strict parent bound `B_parent k≥D+W(D−H)` offsets the negative incoming coefficient. Therefore primitive forces H row negative, and row congruence gives `B_H≥D+Σ W g_child`. This establishes strong affine rows. For weak roles where class-coordinate condition fails use only original strict affine `B_H≥[D+Σ W(D−k)]/H`. Ordinary rows strong as usual.

Exact role checks give the following strong/weak assignments (ordinary always strong):

| D | strong specials | weak specials |
|---:|---|---|
|11|5,7|2,2|
|13|3,7|2,2,5|
|19 inherited|3,5,13|2,2|
|19 new|3,4,7,10|none|

Every weak slope `(D−child)/H≥1` in these profiles, including D13,h5 where largest child7 gives 6/5. Thus all diagonal lower bounds exceed every incoming weight.

## 2. Weighted graph reduction and pure weak cycles

All D here prime, unit numerators. Strict matched relation graph functional, components rooted or unicyclic, and raw mod-D defect ≥sum max(1,leaf count), at most two after adjoining x. Each cycle determinant factor is product of cycle diagonals ± product of incoming weights. At attached recipient cut its incoming cycle edge, retain one child at unit weight, and lower row to unary affine cost; saves at least the removed edge weight and hence pays negative cancellation because other diagonals exceed their weights. Pure cycle with any strong row cut there and set leaf D. Leaf budget preserved; remaining rooted branches cut retaining one child. Thus all graphs except pure cycles composed entirely of weak roles reduce to one/two path comparison with costs

`c(h,0)=D`, `c(h,k)=D+(-k h^(-1) mod D)` if strong, `c(h,k)=(2D−k)/h` if weak.

All costs may be used as arithmetic relaxations if rational. There is no weak-only pure cycle in new D19. In the other profiles, pure weak cycles have length two or three among their listed weak numerators, and because all diagonal affine slopes≥1, their determinant factor decreases when each incoming cycle weight is reduced to one (negative sign derivative positive by other diagonal>weight ratios; positive sign immediate). Its lower bound is therefore `∏ c(h_i,h_next)+(-1)^(length−1)`, keeping the signed term exactly. The pure weak cycle consumes one raw-defect component unit; all remaining vertices form one component with ≤1 leaf. That component still has strong vertices and at most one weak role (after removal of ≥2), so any cycle can be cut, yielding one path. Enumerate every ordered weak-role cycle subset of length≥2 and exact path minimum on the remainder. This covers all weights without claiming comparison feasibility.

## 3. Exact path and pure-cycle minima

Exact count-state DP over multiset, current role and number of paths, appending and closing paths at their displayed costs, yields the following determinant lower divided by the true preceding minimum-denominator reference determinant:

| profile | one/two-path ratio | least pure-weak-cycle ratio |
|---|---:|---:|
|D11 inherited+2|3.0501435757|5.7647713580|
|D13 inherited+2|1.0461443631|1.9978451379|
|D19 inherited+2|4.1749687932|8.1051091695|
|D19 new|12.2294470497|not present|

All ratios >1 by exact rational/integer comparison (individual minima in receipt). D13 is the closest; the rational weak row relaxation is intentionally conservative. An independent direct compressed sequence replay enumerates ordinary representatives and special permutations with every path cut, restores Q factors, and scales each weak row denominator h out of the integer product. It verifies the exact same minima of every one/two path and every pure-cycle remainder. No optimization-library tolerance or numerical candidate success assumed.

This rules out the four isolated slack-three profiles completely within the sparse functional model. It does not rule out analogous profiles at other denominators or dense relation matrices.

## Appendix: complete exact verifiers and receipts

### verify.py

```python
import math,itertools,functools,json
from fractions import Fraction as F
rows=[]
for D,sp in ((11,[2,2,5,7]),(13,[2,2,3,5,7]),(19,[2,2,3,5,13]),(19,[3,4,7,10])):
 d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);h=sp+[1]*(D-1-len(sp));vals=sorted(set(h));strong={1};inv=[]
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
open('math-radio-three-slack-isolated/results.json','w').write(json.dumps(rows,indent=2))
```

### replay.py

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
P=json.load(open('math-radio-three-slack-isolated/results.json'));out=[]
for z in P:
 D=z['D'];sp=z['sp'];h=sp+[1]*(D-1-len(sp));strong={1}|{r['h'] for r in z['inverse'] if r['class'] and r['parent']};v,n=path(D,h,strong,2);assert v==F(z['path']);pure_n=0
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

### results.json

```json
[
  {
    "D": 11,
    "sp": [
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
    "path": "247648401000",
    "path_ratio": 3.05014357567444,
    "pure": [
      [
        [
          2,
          2
        ],
        "468055477890",
        5.764771358024691,
        [
          1,
          1,
          1,
          1,
          5,
          1,
          7,
          1
        ]
      ]
    ],
    "reference": 81192375000,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      2,
      2,
      5,
      1,
      7,
      1
    ]
  },
  {
    "D": 13,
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
    "path": "225990180000000",
    "path_ratio": 1.0461443631331555,
    "pure": [
      [
        [
          5,
          2
        ],
        "486165468750000",
        2.250537013080837,
        [
          1,
          1,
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
        "486165468750000",
        2.250537013080837,
        [
          1,
          1,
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
          2
        ],
        "431578468750000",
        1.997845137927901,
        [
          1,
          1,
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
          2,
          5,
          2
        ],
        "496826992187500",
        2.299890894946645,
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
          2,
          2,
          5
        ],
        "496826992187500",
        2.299890894946645,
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
          2,
          2
        ],
        "496826992187500",
        2.299890894946645,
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
    "reference": 216021983164130,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      2,
      2,
      7,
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
    "path": "210208684372636132300455000",
    "path_ratio": 4.174968793212679,
    "pure": [
      [
        [
          2,
          2
        ],
        "408090316266630022274648750",
        8.10510916953943,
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
          13,
          5,
          3,
          1
        ]
      ]
    ],
    "reference": 50349761826813196064004912,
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
          "10": 3,
          "4": 5,
          "7": 4
        },
        "class": true,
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
    "path": "615749746223844916769332800",
    "path_ratio": 12.229447049656834,
    "pure": [],
    "reference": 50349761826813196064004912,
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
      4,
      3,
      1,
      10,
      7,
      1
    ]
  }
]
```

### replay_results.json

```json
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      5,
      7
    ],
    "path_motifs": 3780,
    "pure_motifs": 14,
    "minimum": "247648401000"
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      5,
      7
    ],
    "path_motifs": 45720,
    "pure_motifs": 312,
    "minimum": "225990180000000"
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      5,
      13
    ],
    "path_motifs": 45720,
    "pure_motifs": 90,
    "minimum": "210208684372636132300455000"
  },
  {
    "D": 19,
    "sp": [
      3,
      4,
      7,
      10
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "615749746223844916769332800"
  }
]
```

## Next falsifiable question

Can all generic complementary slack-three extras (one4, 2+3, or triple2) be reduced to uniform weighted path/cycle lower bounds while handling the additional exceptional row(s)? Evidence required: exact inverse-class admissibility regions, signed pure-weak cycle lower and normalized motif comparison, or actual primitive cyclic undershoot. Next action: classify parameter values where complementary inverse classes fail because an extra4/3 residue exceeds its fractional bound; solve the generic region first and retain near/small cases explicitly.
