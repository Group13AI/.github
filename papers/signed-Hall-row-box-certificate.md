# A general exact row-box certificate for strict Hall matching

**Group 13 mathematical research grid.** Let A invertible nonnegative integer relation matrix, x=A f primitive integral balanced residual, f_i=(D−h_i)/D strictly between0 and1 and least denominator D. No column-support restriction is needed for this matching certificate. Every relation atom column has some strict witness row A_ri>x_r. We give a finite sufficient test excluding any minimal deficient strict Hall subset, and exact checked certificates for small slack-four profiles. This is a certificate, not a universal matching theorem or full matrix obstruction.

## Minimal Hall deficiency and row polytope

Let bipartite graph columns→strict witness rows. If no perfect matching, choose inclusion-minimal deficient column set S. Then |S|≥2, its neighbor union cardinal exactly |S|−1 (remove any single column to force lower bound). Every row in that union has ≥2 strict neighbors in S: otherwise removing its unique S neighbor removes the row, leaving a smaller deficient subset. Thus for every matrix row, its full strict role set T satisfies `|T∩S|≠1`. Moreover each S role has another potential overlap role in S with h_i+h_j>D, since they share at least one strict row. These necessary conditions can overapproximate feasible Hall sets safely.

All x_r>0 by invertibility and f>0. Normalize the row `v_i=A_ri/x_r`, q_i=D−h_i. Then v≥0, Σq_i v_i=D. For strict roles i∈T, v_i>1; nonstrict v_i≤1. Thus `Σ_{i∈T}q_i<D` if T nonempty; use closed polytope v_i≥1 for strict roles (relaxation), 0≤v_i≤1 otherwise. Empty T allowed. For j∈{2,…,D−1}, pick signed integer numerators λ_i≡−j h_i modD. The class image y=Aλ/D is integral balanced and distinct from 0,x by invertibility and least denominator D. If for every allowed T, the minimum and maximum of Σλ_i v_i on that row polytope lie in [0,D], then 0≤y≤x, contradicting primitivity. Therefore S cannot be deficient. Verify every possible minimal S to conclude strict matching, without any support assumption. It is enough to present one valid λ for each S; search failure is inconclusive.

## Exact row extrema and independent replay

One equality and bound constraints give exact extrema by weighted fractional knapsack: start at lower bounds, distribute remaining budget q_i v_i in order of λ_i/q_i, at most q_i additional for nonstrict, unlimited for strict. For minimum reverse sort. All arithmetic Fraction. Independently group coordinates by (q,λ,strict flag), sum their variables; this preserves exact interval feasibility and linear objective. Enumerate vertices of grouped polytope (all but one group at a bound, remaining determined by equality), check every vertex objective. This is independent of greedy ratio algorithm and exact.

For 38 small-complement candidate profiles D7…10 plus nine finite inverse-inadmissible larger profiles, 47 total, enumerate all potential minimal Hall sets. Search j2..D−1 and subtract D on any subset of coordinates (for larger profiles only nonordinary coordinates searched, which is safe for sufficiency). Found 75 signed certificates, all replayed on 542 row patterns and3,681 exact grouped vertices. Eleven potential minimal Hall sets unresolved by this particular certificate family; no claim of infeasibility there. Every one of the nine larger inverse-failure profiles has its sole Hall set certified. For tiny profiles see exact per-profile receipt; earlier individual ad hoc proofs can close some unresolved cases but are not attributed to this new certificate. This provides reusable exact sufficient matching criterion, not evidence for arbitrary Hall obstructions.

## Appendix: complete exact search and independent replay source

### `hall.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F

def certify(D,sp):
 h=tuple(sp)+(1,)*(D-2-len(sp));n=len(h);q=tuple(D-k for k in h);T=[t for t in range(1<<n) if sum(q[i] for i in range(n) if t>>i&1)<D]
 # Minimal deficient Hall subset S must contain at least two high roles, each has partner within S.
 S=[s for s in range(1,1<<n) if s.bit_count()>=2 and all(any(i!=j and s>>j&1 and h[i]+h[j]>D for j in range(n)) for i in range(n) if s>>i&1)]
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
   for m in range(1<<n):
    lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
    # signed class depends on no row, LP box uniform over T.
    if all(0<=bounds(lam,t)[0] and bounds(lam,t)[1]<=D for t in allowed):
     certificates.append((s,j,lam,len(allowed)));ok=True;break
   if ok:break
  if not ok:miss.append(s)
 return {'D':D,'sp':sp,'hall_sets':len(S),'certified':len(certificates),'miss':[(m,[h[i] for i in range(n) if m>>i&1]) for m in miss],'certificates':certificates}
if __name__=='__main__':
 out=[]
 for D in (7,8,9,10):
  P=set()
  for a in range(1,D//2+1):
   if math.gcd(a,D)>1:continue
   for ext in ((5,),(2,4),(3,3),(2,2,3)):
    if a>max(ext):continue
    h=tuple(sorted(k for k in (a,D-a,*ext) if k>1))
    if len(h)<=D-2 and max(h)<D:P.add(h)
  for h in sorted(P):
   r=certify(D,h);out.append(r);print(D,h,r['hall_sets'],r['certified'],r['miss'],flush=True)
 open('math-radio-four-slack-small-tiny/hall_results.json','w').write(json.dumps(out,indent=2))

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

### `hall_replay.py`

```python
import json,itertools,collections
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-four-slack-small-tiny');data=[]
for name in ('hall_results.json','hall_large_results.json'):
 data.extend(json.loads((p/name).read_text()))
S=collections.Counter()
for z in data:
 D=z['D'];h=tuple(z['sp'])+(1,)*(D-2-len(z['sp']));n=len(h);q=tuple(D-k for k in h)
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

### `hall_results.json`

```json
[
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      3,
      5
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        24,
        2,
        [
          3,
          3,
          3,
          1,
          4
        ],
        5
      ]
    ]
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      3,
      3,
      4
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      3,
      6
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          3,
          3,
          1,
          2,
          5
        ],
        5
      ],
      [
        10,
        2,
        [
          3,
          3,
          1,
          2,
          5
        ],
        5
      ],
      [
        11,
        2,
        [
          3,
          3,
          1,
          2,
          5
        ],
        5
      ],
      [
        12,
        2,
        [
          3,
          3,
          1,
          2,
          5
        ],
        5
      ],
      [
        13,
        2,
        [
          3,
          3,
          1,
          2,
          5
        ],
        5
      ],
      [
        14,
        2,
        [
          3,
          3,
          1,
          2,
          5
        ],
        5
      ],
      [
        15,
        2,
        [
          3,
          3,
          1,
          2,
          5
        ],
        5
      ]
    ]
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      4,
      5
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        3,
        [
          1,
          1,
          2,
          -1,
          4
        ],
        5
      ]
    ]
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      3,
      5
    ],
    "hall_sets": 3,
    "certified": 0,
    "miss": [
      [
        10,
        [
          3,
          5
        ]
      ],
      [
        12,
        [
          3,
          5
        ]
      ],
      [
        14,
        [
          3,
          3,
          5
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      4,
      4
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        12,
        [
          4,
          4
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 7,
    "sp": [
      2,
      4,
      6
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        3,
        [
          1,
          2,
          3,
          4,
          4
        ],
        5
      ],
      [
        6,
        2,
        [
          3,
          -1,
          2,
          5,
          5
        ],
        5
      ],
      [
        7,
        2,
        [
          3,
          -1,
          2,
          5,
          5
        ],
        5
      ]
    ]
  },
  {
    "D": 7,
    "sp": [
      2,
      5,
      5
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        6,
        [
          5,
          5
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 7,
    "sp": [
      3,
      3,
      3,
      4
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 7,
    "sp": [
      3,
      3,
      6
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          1,
          1,
          2,
          5,
          5
        ],
        5
      ],
      [
        6,
        2,
        [
          1,
          1,
          2,
          5,
          5
        ],
        5
      ],
      [
        7,
        2,
        [
          1,
          1,
          2,
          5,
          5
        ],
        5
      ]
    ]
  },
  {
    "D": 7,
    "sp": [
      3,
      4,
      5
    ],
    "hall_sets": 3,
    "certified": 2,
    "miss": [
      [
        6,
        [
          4,
          5
        ]
      ]
    ],
    "certificates": [
      [
        5,
        3,
        [
          5,
          2,
          -1,
          4,
          4
        ],
        5
      ],
      [
        7,
        3,
        [
          5,
          2,
          -1,
          4,
          4
        ],
        5
      ]
    ]
  },
  {
    "D": 7,
    "sp": [
      5,
      6
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        3,
        [
          5,
          6
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      3,
      3,
      5
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      3,
      7
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          4,
          4,
          2,
          2,
          6,
          6
        ],
        6
      ],
      [
        10,
        2,
        [
          4,
          4,
          2,
          2,
          6,
          6
        ],
        6
      ],
      [
        11,
        2,
        [
          4,
          4,
          2,
          2,
          6,
          6
        ],
        6
      ],
      [
        12,
        2,
        [
          4,
          4,
          2,
          2,
          6,
          6
        ],
        6
      ],
      [
        13,
        2,
        [
          4,
          4,
          2,
          2,
          6,
          6
        ],
        6
      ],
      [
        14,
        2,
        [
          4,
          4,
          2,
          2,
          6,
          6
        ],
        6
      ],
      [
        15,
        2,
        [
          4,
          4,
          2,
          2,
          6,
          6
        ],
        6
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      2,
      3,
      4,
      5
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        4,
        [
          0,
          4,
          0,
          4,
          4,
          4
        ],
        6
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      2,
      4,
      7
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          4,
          0,
          2,
          6,
          6,
          6
        ],
        6
      ],
      [
        6,
        2,
        [
          4,
          0,
          2,
          6,
          6,
          6
        ],
        6
      ],
      [
        7,
        2,
        [
          4,
          0,
          2,
          6,
          6,
          6
        ],
        6
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      3,
      3,
      3,
      5
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 8,
    "sp": [
      3,
      3,
      7
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          2,
          2,
          2,
          6,
          6,
          6
        ],
        6
      ],
      [
        6,
        2,
        [
          2,
          2,
          2,
          6,
          6,
          6
        ],
        6
      ],
      [
        7,
        2,
        [
          2,
          2,
          2,
          6,
          6,
          6
        ],
        6
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      3,
      5,
      5
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        6,
        [
          5,
          5
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 8,
    "sp": [
      5,
      7
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        3,
        [
          5,
          7
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      3,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        24,
        4,
        [
          1,
          1,
          1,
          6,
          -1,
          5,
          5
        ],
        7
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      3,
      8
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          5,
          5,
          3,
          2,
          7,
          7,
          7
        ],
        7
      ],
      [
        10,
        2,
        [
          5,
          5,
          3,
          2,
          7,
          7,
          7
        ],
        7
      ],
      [
        11,
        2,
        [
          5,
          5,
          3,
          2,
          7,
          7,
          7
        ],
        7
      ],
      [
        12,
        2,
        [
          5,
          5,
          3,
          2,
          7,
          7,
          7
        ],
        7
      ],
      [
        13,
        2,
        [
          5,
          5,
          3,
          2,
          7,
          7,
          7
        ],
        7
      ],
      [
        14,
        2,
        [
          5,
          5,
          3,
          2,
          7,
          7,
          7
        ],
        7
      ],
      [
        15,
        2,
        [
          5,
          5,
          3,
          2,
          7,
          7,
          7
        ],
        7
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      4,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        3,
        [
          3,
          3,
          6,
          -3,
          6,
          6,
          6
        ],
        7
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      3,
      7
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        10,
        4,
        [
          1,
          6,
          6,
          -1,
          5,
          5,
          5
        ],
        7
      ],
      [
        12,
        4,
        [
          1,
          6,
          6,
          -1,
          5,
          5,
          5
        ],
        7
      ],
      [
        14,
        4,
        [
          1,
          6,
          6,
          -1,
          5,
          5,
          5
        ],
        7
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      4,
      5
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      8
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          5,
          1,
          2,
          7,
          7,
          7,
          7
        ],
        7
      ],
      [
        6,
        2,
        [
          5,
          1,
          2,
          7,
          7,
          7,
          7
        ],
        7
      ],
      [
        7,
        2,
        [
          5,
          1,
          2,
          7,
          7,
          7,
          7
        ],
        7
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      5,
      7
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        6,
        [
          5,
          7
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 9,
    "sp": [
      3,
      3,
      8
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          3,
          3,
          2,
          7,
          7,
          7,
          7
        ],
        7
      ],
      [
        6,
        2,
        [
          3,
          3,
          2,
          7,
          7,
          7,
          7
        ],
        7
      ],
      [
        7,
        2,
        [
          3,
          3,
          2,
          7,
          7,
          7,
          7
        ],
        7
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      4,
      5,
      5
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        6,
        [
          5,
          5
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 9,
    "sp": [
      5,
      8
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        3,
        2,
        [
          -1,
          2,
          7,
          7,
          7,
          7,
          7
        ],
        7
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      3,
      3,
      7
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      3,
      9
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          6,
          6,
          4,
          2,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        10,
        2,
        [
          6,
          6,
          4,
          2,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        11,
        2,
        [
          6,
          6,
          4,
          2,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        12,
        2,
        [
          6,
          6,
          4,
          2,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        13,
        2,
        [
          6,
          6,
          4,
          2,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        14,
        2,
        [
          6,
          6,
          4,
          2,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        15,
        2,
        [
          6,
          6,
          4,
          2,
          8,
          8,
          8,
          8
        ],
        8
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      2,
      3,
      4,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        5,
        [
          0,
          5,
          0,
          5,
          5,
          5,
          5,
          5
        ],
        8
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      2,
      4,
      9
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          6,
          2,
          2,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        6,
        2,
        [
          6,
          2,
          2,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        7,
        2,
        [
          6,
          2,
          2,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      3,
      3,
      3,
      7
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 10,
    "sp": [
      3,
      3,
      9
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          4,
          4,
          2,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        6,
        2,
        [
          4,
          4,
          2,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        7,
        2,
        [
          4,
          4,
          2,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      3,
      5,
      7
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
          5,
          -1,
          7,
          7,
          7,
          7,
          7
        ],
        8
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      5,
      9
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        3,
        2,
        [
          0,
          2,
          8,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ]
    ]
  }
]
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

### `hall_replay_log.json`

```json
{
  "vertices": 3681,
  "row_patterns": 542,
  "certificates": 75,
  "profiles": 47,
  "unresolved_Hall_sets": 11
}

```
