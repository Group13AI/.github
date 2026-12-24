# Noninteger-value two-slack carry profiles: complete sparse functional-graph obstruction

**Group 13 mathematical research grid.** Scope D=d+2=s≥4, the lower-H profiles `{a,D−a,1^(D−2)}` (H=2D−2, sum f=d+2/D) and `{2,a,D−a,1^(D−3)}` (H=2D−1, sum f=d+1/D), unit a, primitive positive residual x=A f integral, exact augmented cyclic quotient, positive integer weights and relation columns with at most two nonzero rows. We prove every weighted rooted/cyclic functional graph in these profiles exceeds the earlier minimum-denominator sparse reference. This is an arithmetic necessary determinant obstruction; it does not assume integer dual pricing for noninteger LP values. Combined with all top H=2D profile exclusions, **no carry-cover profile at denominator D=d+2 can strictly improve the previous minimum-denominator reference in the studied two-sparse relation model**. The statement is about this denominator and model, not arbitrary denominators or dense supports. D4 support-four excluded separately by exact finite LP certificate. No live or archived data.

## 1. Complementary profile H=2D−2

Strict matching is automatic since every h pair sums≤D. Local inverse class j=h^(-1) for any complementary H has g on its partner equal one and all other ordinary g≤D−1; parent absorbs the single negative coordinate by `g_parent(D−H)≥h_parent`. Thus primitive forces every special diagonal `B_H≥D+Σ W α_H(k)` with α_H(k)=−k H^(-1) mod D; ordinary strict rows have same bound. Every diagonal exceeds incoming weights. Every numerator is unit; at prime p|D the leaf rows vanish and each component has a numerator null vector. Raw rank defect budget after adjoining x gives sum max(1,leaf count)≤2. The standard weighted cycle-cut proof (cut pure cycle at any row, or attachment recipient retaining selected child; affine diagonal decrease ≥deleted weight pays negative determinant term) reduces all graphs to one/two paths. Unary cost `D+α_H(k)` and leaf D.

Let s0=1/D (use s0 to distinguish support size), R number of ordinary-run representatives after compression. There are two specials A,B and D−2 ordinary vertices. Across one/two paths R≤4. The 76 compressed motifs and unit row costs have normalized product M with exact corner minimum `2^(2−R)M≥1/2` over 0≤s0≤1/20, s0≤a/D≤1/2, s0≤(-a^(-1) mod D)/D≤1−s0. Factors are positive affine, so endpoint min extends by log-concavity. The complete verifier is provided. This is the only new corner enumeration; the extra-two profiles below reuse already proved marked/cyclic motif bounds unchanged.

## 2. Extra-two profile H=2D−1: reuse necessary HIGH structural proofs, not its LP pricing

The local matching and row inequalities for profile `{2,a,D−a}` plus ordinary ones depend on h roles and the primitive lattice-box condition, not the total sum f or number of ordinary ones. The preceding HIGH strict-matching theorem (D≥4) therefore applies verbatim. Its local inverse-class proof did not use integrality of Σf. Similarly all topology, parity and signed cycle arguments required only exact integer x, row congruence, strict witness, primitive residual and augmented cyclic quotient. Those hypotheses still hold in this profile, whose sole change from the earlier next-denominator HIGH count is one fewer ordinary vertex. We list exactly which earlier arithmetic lower certificates are reused:

- odd unique E2 with complementary a,b neither 1 nor2: full weighted cycle rewire to one/two paths, with strong complement rows and parity-dependent E unary costs; normalized rooted motif minimum `2^(1−R)M≥1/4`;
- even D all a: rooted/easy-cycle-cut comparison with doubled incoming E unary cost, normalized rooted min 1/4; hard mixed cycle retained rather than cut, mixed-prefix unit rows and mixed E diagonal `(3D−k−t)/2`, normalized motif min `2^(1−R)M≥3/8`, signed correction factor ≥1−1/D²;
- odd double-two (a=2): all weighted rows normalized and cyclic motif compression over E,E,B with ≤9 ordinary representatives, normalized min `2^(1−R)M≥3/8`, signed correction ≥`(1−1/(D−1)^2)^2`;
- odd a1: unique E2 plus B=D−1, compensated cycle weight monotonicity and motif compression, normalized min `2^(2−R)M≥1/2`, signed correction ≥`(1−2/[D(D+1)])²`.

The proofs and exhaustive finite corner verifiers of those bounds are already supplied in the companion HIGH papers. These numerical motif bounds include normalized motifs independent of the expansion count: removing one ordinary vertex simply restricts which motifs can be realized. The exact augmentation order x=D is unchanged because the fractional vector retains denominator D, even though sum f is noninteger. Hence the determinant is D times the quotient modulus exactly as before. No assertion of positive dual integer pricing is used or needed; all bounds are necessary arithmetic comparisons before any full LP realization.

## 3. Common large-D comparison

For d=D−2, explicit preceding parameter1 construction gives determinant `R1=D(D−2)(D−1)^2(2D−5)^(D−4)`. A compressed graph/path with ordinary count D−2 and R representatives has normalized product `D^D(2−s0)^(D−2−R)M`. An extra-two profile with three nonordinary roles has ordinary count D−3, exponent D−3−R (for odd a1 the complement 1 is ordinary, so count is again D−2). Thus ratio to R1 has ordinary factor `(2−s0)^(2−R)` or `(2−s0)^(1−R)` respectively, the denominator prefactor `1/[(1−2s0)(1−s0)^2]`, and the common exponential `[1+4/(2D−5)]^(D−4)`. For odd a1 and complementary profile if R=1, replacing 2−s0 by 2 loses only factor ≥39/40; for R≥2 no loss. For three-special profiles no such loss. The earlier signed correction factors in extra-two cyclic subcases are paid by the present denominator prefactor, which is even stronger than the prior factor 1/(1−s0); e.g. `(1−1/(D−1)^2)^2≥1−1/D` and `(1−2/[D(D+1)])²≥1−1/D` for D≥5. Thus the weakest remaining normalized lower factor is 1/4 (the 1/2 bounds with small R correction remain larger). For D≥21 the binomial through degree two of the common power is monotone in D and at D21 equals 6061/1369>4. Therefore every comparison determinant strictly exceeds R1, which in turn is no less than the optimized true preceding reference.

## 4. Exact finite residual comparisons

For D5,…,21 evaluate exact one/two path DP for complementary and extra-two profiles across all units (costs above), restoring the changed number of ordinary vertices and exact preceding d=D−2 reference. Every lower > reference, minimum ratio across these exact checks ≈2.916340924 at D14, extra-two. Odd uniqueness rewire already closed all cyclic topologies reducible to paths. For remaining special mixed/cyclic subcases rerun the prior complete compressed shape/mixed-prefix recurrences with exactly one fewer ordinary vertex and new reference:

- Odd double-two D5,…,21: same 11,424 marked tuples and 3,676 cost signatures, discard if too many ordinary vertices; use exact compressed negative cycle product−1 and Q^(D−3−R); minimum ratio3.1666667 at D5.
- Odd a1 D5,…,21: same 1,680 marked tuples/673 signatures, Q^(D−2−R); minimum ratio3 at D5.
- Even mixed cycles D6,…,20: exact prefix recurrence with ordinary count D−3, 21 profiles, 2,592 mixed states, five direct permutation checks; minimum ratio4.320458 at D14.

All strict comparisons hold. D4 previously excluded by exact LP certificate: all modulus<18 primitive full-support-four residuals have LP<2, while these required covers have LP≥2. Together large symbolic bound and exact finite remainder exclude both lower-H profiles. Alongside the completed top-H profile classification and topology obstructions, this proves **no strict improvement at denominator D=d+2 in this two-sparse model**. The earlier next-denominator D=d+1 remains distinct, with three known HIGH improvement denominators (31,85,91). There is no conclusion about denominators D≥d+3, larger column support, or smallest modulus without those restrictions.

## Appendix: exact new finite checks

These adaptations use the previously verified odd-double/odd-a1 graph generator `probe.py` in `math-radio-high-odd-double-compress` (already included in that companion paper). The local row cost signatures, all altered ordinary counts and comparison formula are present below. Run from the common workspace with Python standard library. No floating tolerance controls any comparison; displayed ratios are approximate only.

### probe.py

```python
import itertools,math,json
from fractions import Fraction as F

def motifs(sp,blocks=2):
 for R in range(1,len(sp)+blocks+1):
  for seq in set(itertools.permutations(sp+'O'*R)):
   for cut in (range(1,len(seq)+1) if blocks==2 else [len(seq)]):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def score(s,x,y,t,R,bs):
 H={'O':s,'A':x,'B':1-x}
 def c(a,b):
  if b=='0':return F(1)
  if a=='O':return 2-H[b]
  if b=='O':return 1+y if a=='A' else 2-y
  return 1+s
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(2-R)
best=None;n=0
for R,bs in motifs('AB'):
 z=min(score(s,x,y,0,R,bs) for s in (F(0),F(1,20)) for x in (s,F(1,2)) for y in (s,1-s));best=z if best is None else min(best,z);n+=1
print(n,best,float(best))
```

### finite.py

```python
import math,functools,json
from fractions import Fraction as F

def ref(D):
 d=D-2;return D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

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
for D in range(5,22):
 R=ref(D)
 for kind in (0,1):
  z,a=min((path(D,[a,D-a]+([2] if kind else [])+[1]*(D-2-kind),kind),a) for a in range(1,D//2+1) if math.gcd(a,D)==1)
  assert z>R,(D,kind,z,R)
  rows.append({'D':D,'kind':kind,'a':a,'minimum':z,'ref':R,'ratio':z/R})
print(json.dumps(rows,indent=2))
```

### finite_results.json

```json
[
  {
    "D": 5,
    "kind": 0,
    "a": 2,
    "minimum": 7350,
    "ref": 1200,
    "ratio": 6.125
  },
  {
    "D": 5,
    "kind": 1,
    "a": 1,
    "minimum": 3600,
    "ref": 1200,
    "ratio": 3.0
  },
  {
    "D": 6,
    "kind": 0,
    "a": 1,
    "minimum": 213444,
    "ref": 29400,
    "ratio": 7.26
  },
  {
    "D": 6,
    "kind": 1,
    "a": 1,
    "minimum": 97020,
    "ref": 29400,
    "ratio": 3.3
  },
  {
    "D": 7,
    "kind": 0,
    "a": 2,
    "minimum": 5962320,
    "ref": 833490,
    "ratio": 7.1534391534391535
  },
  {
    "D": 7,
    "kind": 1,
    "a": 2,
    "minimum": 2751840,
    "ref": 833490,
    "ratio": 3.3015873015873014
  },
  {
    "D": 8,
    "kind": 0,
    "a": 1,
    "minimum": 262440000,
    "ref": 34435632,
    "ratio": 7.621175647364335
  },
  {
    "D": 8,
    "kind": 1,
    "a": 3,
    "minimum": 106920000,
    "ref": 34435632,
    "ratio": 3.1049234118891733
  },
  {
    "D": 9,
    "kind": 0,
    "a": 2,
    "minimum": 9674237430,
    "ref": 1295526960,
    "ratio": 7.467414981468236
  },
  {
    "D": 9,
    "kind": 1,
    "a": 2,
    "minimum": 4552582320,
    "ref": 1295526960,
    "ratio": 3.5140776383379935
  },
  {
    "D": 10,
    "kind": 0,
    "a": 3,
    "minimum": 460306804100,
    "ref": 73811250000,
    "ratio": 6.2362689170011345
  },
  {
    "D": 10,
    "kind": 1,
    "a": 3,
    "minimum": 218040065100,
    "ref": 73811250000,
    "ratio": 2.954022118579485
  },
  {
    "D": 11,
    "kind": 0,
    "a": 2,
    "minimum": 25902740799936,
    "ref": 3417155643330,
    "ratio": 7.58020514824836
  },
  {
    "D": 11,
    "kind": 1,
    "a": 2,
    "minimum": 12334638476160,
    "ref": 3417155643330,
    "ratio": 3.6096214991658853
  },
  {
    "D": 12,
    "kind": 0,
    "a": 1,
    "minimum": 1905776137798416,
    "ref": 199404907536120,
    "ratio": 9.557318128959317
  },
  {
    "D": 12,
    "kind": 1,
    "a": 5,
    "minimum": 758486155177296,
    "ref": 199404907536120,
    "ratio": 3.8037486867764505
  },
  {
    "D": 13,
    "kind": 0,
    "a": 3,
    "minimum": 98198242187500000,
    "ref": 13500037546003008,
    "ratio": 7.273923635610466
  },
  {
    "D": 13,
    "kind": 1,
    "a": 3,
    "minimum": 47135156250000000,
    "ref": 13500037546003008,
    "ratio": 3.491483345093024
  },
  {
    "D": 14,
    "kind": 0,
    "a": 3,
    "minimum": 8765929332891955980,
    "ref": 1176181506377922408,
    "ratio": 7.452871249342148
  },
  {
    "D": 14,
    "kind": 1,
    "a": 3,
    "minimum": 3430146260696852340,
    "ref": 1176181506377922408,
    "ratio": 2.916340923655623
  },
  {
    "D": 15,
    "kind": 0,
    "a": 2,
    "minimum": 566440218915390626400,
    "ref": 70816040039062500000,
    "ratio": 7.998755911837759
  },
  {
    "D": 15,
    "kind": 1,
    "a": 2,
    "minimum": 273453898786740302400,
    "ref": 70816040039062500000,
    "ratio": 3.8614683712320215
  },
  {
    "D": 16,
    "kind": 0,
    "a": 3,
    "minimum": 44120498889808375980288,
    "ref": 7303271409917983896480,
    "ratio": 6.041196665632867
  },
  {
    "D": 16,
    "kind": 1,
    "a": 3,
    "minimum": 21348628495068569022720,
    "ref": 7303271409917983896480,
    "ratio": 2.9231596769191293
  },
  {
    "D": 17,
    "kind": 0,
    "a": 4,
    "minimum": 3826275314242373645300802,
    "ref": 539893053988889319042720,
    "ratio": 7.087098613276688
  },
  {
    "D": 17,
    "kind": 1,
    "a": 2,
    "minimum": 1998192289441492455458400,
    "ref": 539893053988889319042720,
    "ratio": 3.70108908547398
  },
  {
    "D": 18,
    "kind": 0,
    "a": 5,
    "minimum": 418649939132883178710937500,
    "ref": 47699774362244080481688864,
    "ratio": 8.77676980091248
  },
  {
    "D": 18,
    "kind": 1,
    "a": 5,
    "minimum": 203344256150257543945312500,
    "ref": 47699774362244080481688864,
    "ratio": 4.263002474728919
  },
  {
    "D": 19,
    "kind": 0,
    "a": 3,
    "minimum": 35786895406396177958065019000,
    "ref": 4657027207469938417348170246,
    "ratio": 7.684493521745694
  },
  {
    "D": 19,
    "kind": 1,
    "a": 3,
    "minimum": 17409841008517059547166766000,
    "ref": 4657027207469938417348170246,
    "ratio": 3.7384022538222292
  },
  {
    "D": 20,
    "kind": 0,
    "a": 3,
    "minimum": 4682633495362147188949870184400,
    "ref": 569829083819757659912109375000,
    "ratio": 8.217610557841075
  },
  {
    "D": 20,
    "kind": 1,
    "a": 3,
    "minimum": 1844673801203270104737827648400,
    "ref": 569829083819757659912109375000,
    "ratio": 3.237240522785878
  },
  {
    "D": 21,
    "kind": 0,
    "a": 4,
    "minimum": 402083576657076556624908163938300,
    "ref": 54149339791499143164021643749000,
    "ratio": 7.425456676023948
  },
  {
    "D": 21,
    "kind": 1,
    "a": 5,
    "minimum": 196138330076622710548735689726000,
    "ref": 54149339791499143164021643749000,
    "ratio": 3.622173988304365
  }
]
```

### odd_double.py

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
for D in range(5,22,2):
 d=D-2;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-3:continue
  # Compressed diag integer and cycle cancellation negative safe.
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-3-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'stats':dict(S),'fails':fails,'rows':rows},indent=2))
```

### odd_double_results.json

```json
{
  "stats": {
    "marked_motifs": 11424,
    "cost_signatures": 3676
  },
  "fails": [],
  "rows": [
    {
      "D": 5,
      "lower": 3800,
      "ref": 1200,
      "ratio": 3.1666666666666665,
      "signature": [
        2,
        [
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            3,
            1
          ]
        ],
        [
          [
            [
              2,
              -2
            ],
            [
              2,
              0
            ]
          ]
        ]
      ]
    },
    {
      "D": 7,
      "lower": 2751840,
      "ref": 833490,
      "ratio": 3.3015873015873014,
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
      "lower": 4552582320,
      "ref": 1295526960,
      "ratio": 3.5140776383379935,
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
      "lower": 12334638476160,
      "ref": 3417155643330,
      "ratio": 3.6096214991658853,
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
      "lower": 49387939453125000,
      "ref": 13500037546003008,
      "ratio": 3.658355710851146,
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
      "lower": 273453898786740302400,
      "ref": 70816040039062500000,
      "ratio": 3.8614683712320215,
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
      "lower": 1998192289441492455458400,
      "ref": 539893053988889319042720,
      "ratio": 3.70108908547398,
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
      "lower": 18612702750923692752243742560,
      "ref": 4657027207469938417348170246,
      "ratio": 3.9966918640863103,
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
      "lower": 215148660530203065571151610422520,
      "ref": 54149339791499143164021643749000,
      "ratio": 3.9732462364015575,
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

### odd_a1.py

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
for D in range(5,22,2):
 d=D-2;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-2:continue
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-2-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'marked':S,'cost_signatures':len(M),'fails':fails,'rows':rows},indent=2))
```

### odd_a1_results.json

```json
{
  "marked": 1680,
  "cost_signatures": 673,
  "fails": [],
  "rows": [
    {
      "D": 5,
      "lower": 3600,
      "ref": 1200,
      "ratio": 3.0,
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
      "D": 7,
      "lower": 3179904,
      "ref": 833490,
      "ratio": 3.815167548500882,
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
      "lower": 5412160800,
      "ref": 1295526960,
      "ratio": 4.177574814807405,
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
      "lower": 14943888923040,
      "ref": 3417155643330,
      "ratio": 4.373195277835592,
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
      "lower": 60651855468750000,
      "ref": 13500037546003008,
      "ratio": 4.492717539641759,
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
      "lower": 339258312933282086400,
      "ref": 70816040039062500000,
      "ratio": 4.7906987279456095,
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
      "lower": 2498792041954203196931136,
      "ref": 539893053988889319042720,
      "ratio": 4.628309298466409,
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
      "lower": 23424149720550225572551648800,
      "ref": 4657027207469938417348170246,
      "ratio": 5.029850305142635,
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
      "lower": 272179651890944130638399372512080,
      "ref": 54149339791499143164021643749000,
      "ratio": 5.026462980693134,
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

### even_mixed.py

```python
import itertools,math,functools,json,sys,time
from collections import Counter

def C(D,h,t):return D if not t else D+(-t*pow(h,-1,D))%D

def ref(d):return min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

def mixed(D,a):
 vals=tuple(sorted({1,a,D-a}));cnt=tuple((D-3 if h==1 else 0)+(h==a)+(h==D-a) for h in vals)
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
 h=[1]*(D-3)+[a,D-a];best=None;n=len(h)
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
  z=low[0];R=D*ref(D-2)
  assert z>R,(D,low,R)
  if closest is None or z*closest[1]<closest[0]*R:closest=(z,R,D,low)
  rows.append({'D':D,'profile':low[1],'ratio':float(z/R),'lower':z,'ref_scaled':R})
 print(json.dumps({'stats':dict(S),'closest':closest,'rows':rows},indent=2))
```

### even_mixed_results.json

```json
{
  "stats": {
    "profiles": 21,
    "mixed_states": 2592,
    "independent_brute": 5
  },
  "closest": [
    5081642807806186524,
    1176181506377922408,
    14,
    [
      5081642807806186524,
      3,
      1,
      1,
      [
        1,
        1,
        1
      ],
      -1
    ]
  ],
  "rows": [
    {
      "D": 6,
      "profile": 1,
      "ratio": 4.74,
      "lower": 139356,
      "ref_scaled": 29400
    },
    {
      "D": 8,
      "profile": 3,
      "ratio": 4.553469499267503,
      "lower": 156801600,
      "ref_scaled": 34435632
    },
    {
      "D": 10,
      "profile": 3,
      "ratio": 4.3360207705464955,
      "lower": 320047113100,
      "ref_scaled": 73811250000
    },
    {
      "D": 12,
      "profile": 5,
      "ratio": 5.622825937393018,
      "lower": 1121219086137552,
      "ref_scaled": 199404907536120
    },
    {
      "D": 14,
      "profile": 3,
      "ratio": 4.320458007757001,
      "lower": 5081642807806186524,
      "ref_scaled": 1176181506377922408
    },
    {
      "D": 16,
      "profile": 3,
      "ratio": 4.331305413757592,
      "lower": 31632698995918804422912,
      "ref_scaled": 7303271409917983896480
    },
    {
      "D": 18,
      "profile": 5,
      "ratio": 6.3264389666985466,
      "lower": 301769711228029262695312500,
      "ref_scaled": 47699774362244080481688864
    },
    {
      "D": 20,
      "profile": 3,
      "ratio": 4.814344480905762,
      "lower": 2743353504747236862041264168400,
      "ref_scaled": 569829083819757659912109375000
    }
  ]
}
```

## Next falsifiable question

Can denominator D=d+3 admit fundamentally new carry-profile patterns whose sparse primitive cyclic moduli improve the existing reference, or does another finite near-containment classification constrain them? Evidence required: exact slack-three profile classification or a rigorously verified new family, then structural primitive/row/dual checks rather than a numerical determinant alone. Next action: derive G/overlap budgets and classify unit near-contained sets with up to three outside points; run an exact finite partition scan to expose possible new exceptional structures. This is a new denominator regime, not a general extrapolation from D=d+2.
