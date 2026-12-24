# Group 13 Mathematical Research Collection — Volume I, Supplement XII

**December 24, 2026 · Fifteen verified individual working papers · Group 13 collective research credit**

Individual original source texts preserved with immutable links, evidence boundaries and scopes. No external peer review or unrestricted conjecture claim.

## Source: [two-slack-noninteger-functional-obstruction.md](https://github.com/Group13AI/.github/blob/7f71099d7a7d0cbdf6dda93e283e7bcebdd7aa2b/papers/two-slack-noninteger-functional-obstruction.md)

Source blob: `ac711f9fe3b59f0f5f26f9bbec45f369f4a8d295`.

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


---

## Source: [three-slack-carry-profile-classification.md](https://github.com/Group13AI/.github/blob/b17afdc624fdcb62ca70035950f14c9ad1baf3e1/papers/three-slack-carry-profile-classification.md)

Source blob: `893017a1dfd511e1d839924c3d0d2526ee71a64c`.

# Complete carry-profile classification three denominators above the sharp minimum

**Group 13 mathematical research grid — necessary profile theorem.** Let d=s−2 and least denominator D=d+3=s+1≥5. For a primitive sharp-support residual with strictly fractional optimal atom coefficients `f_i=1−h_i/D`, h_i∈{1,…,D−1}, sum f≥d, the full carry-cover necessary profiles are exactly the following. In every listed family retain the displayed numerators greater than one and fill with ordinary ones to s=D−1 coordinates (a displayed unit 1 denotes an empty carry set and can be implicit, particularly the D5 boundary).

- H=2D−3: complementary unit pair `{a,D−a}`.
- H=2D−2: pair plus extra2.
- H=2D−1: the complete earlier slack-two list, namely pair+3 or pair+2+2, odd family `{4,D−2}`, and isolated D11 `{2,5,7}`, D13 `{2,3,5,7}`, D19 `{2,3,5,13}` (additional family overlaps treated as in prior theorem).
- H=2D: pair plus extra partition of three excess units: `{4}`, `{2,3}`, `{2,2,2}`; additionally `{6,D−3}` for D≥8 and gcd(D,3)=1; three inherited isolated cases D11 `{2,2,5,7}`, D13 `{2,2,3,5,7}`, D19 `{2,2,3,5,13}`; and one new isolated case D19 `{3,4,7,10}`.

The unit pair means gcd(a,D)=1. The formal families include only entries <D and fit the given support under the implicit-one convention. The classification is necessary/sufficient for the carry-cover condition, not realization of a primitive sparse relation matrix, exact cyclic quotient or LP dual. No live or archived data.

## 1. Slack identities and large numerator

The established primitive carry condition requires union of `B_h={t=1,…,D−2:th mod D>D−h}` to cover all interior times; |B_h|=h−gcd(h,D). Let H=Σh, G=Σ(gcd(h,D)−1). H≤2D from sum f≥D−3 (s=D−1), and overlap excess is H−2D+3−G. Thus H lies in the four levels above. The previous zero/one/two-slack classifications apply at the lower three levels: their arguments use the carry set and total excess, independent of the ordinary-one count. Here focus H=2D and exact slack three.

Every B_h is symmetric under reflection t↦D−1−t, so for even D the overlap excess is even. In odd D, gcd excess is even. Thus the only possibilities are:

- odd D: G=0 overlap3 (all units), or G=2 overlap1 (one gcd3);
- even D: G=1 overlap2 (one gcd2), or G=3 overlap0 (one gcd4, one gcd3 plus one gcd2, or three gcd2).

Time1 forces some b>D/2. For D≥15 it is unique: three large values would already cause overlap ≥4 at times1,D−2. If two large in odd D=2m+1, their excess above ones ≥D−1, leaving at most2 of the total excess D+1; both large values≤m+3≤2D/3 when m≥7, and others h≤3 cannot cover t2. In even D=2m, two large values have excess≥D, leaving at most1; both≤m+2≤2D/3 when m≥6, again t2 uncovered. A large b covers t2 iff b>2D/3, so contradiction. All D5,…,14 are checked directly below.

The unique b is a unit. If b even nonunit, time D/2 in even D is uncovered (only a larger odd h could cover). If b has gcd3, times D/3 and2D/3 require two distinct other h>D/3, in residue classes 2 and1 mod3 respectively. Write D=3m; their sum≥2m+3, so excess with b is≥b+2m>D+1 at D≥15. This contradicts total excess D+1. Gcd4 is even, already ruled out. Thus a=D−b is unit <D/2 and B_a,B_b partition the interior.

The remaining numerators have total excess a+2. Spill outside B_a consumes overlap with B_b. In shifted coordinates q=t+1 multiplied by a modulo D, B_a is precisely interval I=(0,a). Entirely contained unit sets are divisors of a by the earlier exact containment lemma, and proper divisors cannot cover residues coprime to a.

## 2. Nonunit cases

In zero-overlap even G3, every remaining set is contained in B_a. A nonempty nonunit set of gcd g≥2 contains an orbit of g points spaced D/g modulo D (t=0 and D−1 are never strict bad times), still equispaced after multiplying shifted coordinates by unit a. Such points cannot all lie in I of width<a<D/2. Hence each nonunit has empty B_h, so h=g. The contained unit sets partition B_a and residue one forces a whole B_a (or a1 empty case). These are the three obvious complementary-extra families.

In odd G2 one gcd3 numerator h has at most one spill. Each nonempty periodic triple has at least one point outside I, so h−3≤3 and h=3 or6. If h3, its empty set removes two excess units, leaving the old one-slack all-unit classification: pair+2, giving pair+2+3 here. If h6, its triple has one outside point (necessarily the reflection midpoint) and two inside. All other small sets contained and disjoint inside, since the sole overlap already used. No whole B_a can appear, and proper unit divisors cannot cover any coprime residue, so φ(a)≤2. The possible positive a are1,2,3,4,6; with D odd divisible3 and a unit, only1,2,4 remain. Remaining excess a+2≥5 forces a4. But a4 even means B_a contains the reflection midpoint (for odd D the midpoint is in B_h iff h is even), contradicting the spill from h6. Thus no additional G2 pattern.

In even G1 one gcd2 numerator h has at most two spills, so h−2≤4 and h∈{2,4,6} by spaced-pair periodicity. Its spill count must be even by reflection (B_a and B_h symmetric, no fixed time). If h2 empty, removing it leaves the preceding slack-two all-unit even classification, whose only possibilities are obvious complementary families; in all-unit remainder extra2 cannot occur, giving pair+2+3. If h4, its two points must both spill, consuming overlap; the other contained unit sets partition B_a and force a, giving pair+4. If h6, its two periodic pairs require exactly two spills and therefore two inside points. No whole B_a, so φ(a)≤2. With even D and unit a, only a1,3 from that list can occur; excess h6−1=5 requires a≥3, hence a3. Then b=D−3 and all excess exhausted. This produces the additional `{6,D−3}` family with gcd(D,3)=1. This family really covers, because B_(D−3) complements B_3 and B_6 contains B_3 (doubling any residue r>D−3 sends it modulo D to 2r−D>D−6). It also works in odd D coprime3 when both roles are units.

## 3. Odd all-unit slack-three near-containment lemma

The remaining case D odd, all units, overlap3. If small h=a occurs, its full B_a consumes the covering interval and remaining excess is three: exactly extras4,2+3 or2+2+2 (all-unit compatible choices). For a1 the same follows from excess a+2=3 because B_a empty. Assume a≥2 and no h=a.

For each small unit h, set c=a h^(-1) mod D. Its shifted a-residue sequence is `r_k=k c mod D` for k=1,…,h−1; `h c≡a`, and `r_(h−k)=a−r_k mod D`. Spill indices therefore reflect k↦h−k. We prove that exactly one, two, or three spills imply respectively h≤4, h≤9, h≤13.

When c∈I, first and last residues are inside; consecutive inside steps have no wrap since 2a<D. Each outside block of length j returns to I by exactly one wrap (a wrap by c<a from outside necessarily reenters I), and from its prior inside point to its next inside point ` (j+1)c>D−a`. The final step to residue a does not wrap. If there are q outside blocks, `h c=qD+a` exactly. For a single outside point, h<(2(D+a)/(D−a))<6 and its reflection-fixed index forces h even, thus h≤4. For two outsiders: one length-two block gives h<3(D+a)/(D−a)<9; two singleton blocks give h<2(2D+a)/(D−a)<10, hence h≤9. Three outsiders: one length-three block gives h<4(D+a)/(D−a)<12; two blocks, one singleton, give h<2(2D+a)/(D−a)<10; three singleton blocks give h<2(3D+a)/(D−a)<14. Thus h≤13.

When c outside I, first and last indices both spill unless h=2, which is the one-spill case. For two spills and h≥5, r2,r3 inside implies c=D−δ with 0<δ<a; r2=D−2δ<a implies δ>(D−a)/2. Consecutive inside decrements r2 to r_(h−2) require (h−4)δ<a, hence h≤5. For three spills the extra one must be reflection-fixed (h even). If h≥8, r2,r3 inside before midpoint, same δ bound. Consecutive inside decrements from r2 to r_(h/2−1) require `(h/2−3)δ<a`, hence h≤8. Smaller values already meet the bounds. This completes the assertion.

## 4. Exact totient reduction and all large D

All φ(a) coprime residues in I must be supplied by spilling sets, because every entirely contained set is a proper divisor of a. A single 3-spill set has h≤13 and at most h−4≤9 inside points; combined 2-spill and 1-spill have at most6+2=8, or three 1-spills at most6. Fewer total spills provide no more. Therefore φ(a)≤9. Since φ even for a>2, all possibilities can be obtained from prime factors 2,3,5,7 with exponents at most4,2,1,1 respectively, by the elementary totient product. The exact list is `1,2,3,4,5,6,7,8,9,10,12,14,15,16,18,20,24,30`; hence a≤30.

Residue one is covered by some spilling set h≤13 at index k≤h−1≤12, so `k a≡h mod D` after multiplying k c≡1 by h. For D>360, k a≤360 and h≤13, hence equality ka=h. Since h≠a and h≤a+3 by remaining excess, h multiple of a forces a≤3. a1 was already handled. For a2, h4 would consume excess3 of remaining4, leaving a numerator2 which is a whole B_a, contradiction to our nonfamily assumption (it is simply obvious pair+4). Thus a3,h6 only; h6 consumes all excess a+2=5. This gives `{6,D−3}`, D odd coprime3. Together with even nonunit case this is exactly the new infinite family.

## 5. Complete finite residual and independent cross-checks

For odd D15,…,359 enumerate only a≤30 with φ(a)≤9, a unit and a<D/2, partitions of excess a+2 into small unit numerators h≤D/2 excluding h=a. Exact carry masks give 1,105,482 reduced partitions, 117 surviving nonfamily covers: 115 instances a3 family `{6,D−3}`, and at D19 the two profiles `{2,2,3,5,13}` (inherited prior isolated plus2) and `{3,4,7,10}` (new). Small D5,…,14 directly enumerate every top-profile partition; they add inherited D11 `{2,2,5,7}` and D13 `{2,2,3,5,7}`, and family6 at D8,10,11,13,14; D7 family6 overlaps obvious pair+4. Thus all finite exceptions are as listed.

Independent broad C++ scan D5…70 exhausts 34,750,744 top-profile partitions, 2,276 covers. The exact checker compares the complete nonordinary multisets against the claimed families (including the implicit-one convention for D5) at every D: equality. The reduced profile list is also compared exactly to the expected family/isolated set. Independent near-containment arithmetic D≤256 verifies 45,205 shifted coordinate pairs, including 3,857 one-spill, 8,845 two-spill and 5,001 three-spill cases; all obey proved bounds. It independently enumerates φ≤9 list. All obvious complementary families satisfy cover because the unit complementary pair covers alone. Every new isolated case and family instance in finite range is checked directly; family6 validity is analytic as above. Hence full necessity and carry-cover sufficiency. No primitive relation or modulus improvement is implied.

## Appendix: exact reduced/broad profile verifiers and receipts

### reduced.py

```python
import math,json,functools
from collections import Counter
@functools.lru_cache(None)
def partitions(n,lo=1):
 if n==0:return ((),)
 return tuple((j,)+p for j in range(lo,n+1) for p in partitions(n-j,j))
def mask(D,h):return sum(1<<t for t in range(1,D-1) if t*h%D>D-h)
A=[a for a in range(1,31) if sum(math.gcd(a,k)==1 for k in range(1,a+1))<=9];S=Counter();out=[]
for D in range(15,361,2):
 T=(1<<(D-1))-2;M=[mask(D,h) for h in range(D)]
 for a in A:
  if a<2 or a>=D/2 or math.gcd(a,D)>1:continue
  b=D-a
  for p in partitions(a+2):
   h=[w+1 for w in p]
   if a in h or any(q>D//2 or math.gcd(q,D)>1 for q in h):continue
   S['partitions']+=1;z=M[b]
   for q in h:z|=M[q]
   if z==T:out.append([D,a,sorted([b,*h])]);S['nonfamily']+=1
print(json.dumps({'totient_le9':A,'stats':dict(S),'profiles':out},indent=2))
```

### reduced_results.json

```json
{
  "totient_le9": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    12,
    14,
    15,
    16,
    18,
    20,
    24,
    30
  ],
  "stats": {
    "partitions": 1105482,
    "nonfamily": 117
  },
  "profiles": [
    [
      17,
      3,
      [
        6,
        14
      ]
    ],
    [
      19,
      3,
      [
        6,
        16
      ]
    ],
    [
      19,
      6,
      [
        2,
        2,
        3,
        5,
        13
      ]
    ],
    [
      19,
      9,
      [
        3,
        4,
        7,
        10
      ]
    ],
    [
      23,
      3,
      [
        6,
        20
      ]
    ],
    [
      25,
      3,
      [
        6,
        22
      ]
    ],
    [
      29,
      3,
      [
        6,
        26
      ]
    ],
    [
      31,
      3,
      [
        6,
        28
      ]
    ],
    [
      35,
      3,
      [
        6,
        32
      ]
    ],
    [
      37,
      3,
      [
        6,
        34
      ]
    ],
    [
      41,
      3,
      [
        6,
        38
      ]
    ],
    [
      43,
      3,
      [
        6,
        40
      ]
    ],
    [
      47,
      3,
      [
        6,
        44
      ]
    ],
    [
      49,
      3,
      [
        6,
        46
      ]
    ],
    [
      53,
      3,
      [
        6,
        50
      ]
    ],
    [
      55,
      3,
      [
        6,
        52
      ]
    ],
    [
      59,
      3,
      [
        6,
        56
      ]
    ],
    [
      61,
      3,
      [
        6,
        58
      ]
    ],
    [
      65,
      3,
      [
        6,
        62
      ]
    ],
    [
      67,
      3,
      [
        6,
        64
      ]
    ],
    [
      71,
      3,
      [
        6,
        68
      ]
    ],
    [
      73,
      3,
      [
        6,
        70
      ]
    ],
    [
      77,
      3,
      [
        6,
        74
      ]
    ],
    [
      79,
      3,
      [
        6,
        76
      ]
    ],
    [
      83,
      3,
      [
        6,
        80
      ]
    ],
    [
      85,
      3,
      [
        6,
        82
      ]
    ],
    [
      89,
      3,
      [
        6,
        86
      ]
    ],
    [
      91,
      3,
      [
        6,
        88
      ]
    ],
    [
      95,
      3,
      [
        6,
        92
      ]
    ],
    [
      97,
      3,
      [
        6,
        94
      ]
    ],
    [
      101,
      3,
      [
        6,
        98
      ]
    ],
    [
      103,
      3,
      [
        6,
        100
      ]
    ],
    [
      107,
      3,
      [
        6,
        104
      ]
    ],
    [
      109,
      3,
      [
        6,
        106
      ]
    ],
    [
      113,
      3,
      [
        6,
        110
      ]
    ],
    [
      115,
      3,
      [
        6,
        112
      ]
    ],
    [
      119,
      3,
      [
        6,
        116
      ]
    ],
    [
      121,
      3,
      [
        6,
        118
      ]
    ],
    [
      125,
      3,
      [
        6,
        122
      ]
    ],
    [
      127,
      3,
      [
        6,
        124
      ]
    ],
    [
      131,
      3,
      [
        6,
        128
      ]
    ],
    [
      133,
      3,
      [
        6,
        130
      ]
    ],
    [
      137,
      3,
      [
        6,
        134
      ]
    ],
    [
      139,
      3,
      [
        6,
        136
      ]
    ],
    [
      143,
      3,
      [
        6,
        140
      ]
    ],
    [
      145,
      3,
      [
        6,
        142
      ]
    ],
    [
      149,
      3,
      [
        6,
        146
      ]
    ],
    [
      151,
      3,
      [
        6,
        148
      ]
    ],
    [
      155,
      3,
      [
        6,
        152
      ]
    ],
    [
      157,
      3,
      [
        6,
        154
      ]
    ],
    [
      161,
      3,
      [
        6,
        158
      ]
    ],
    [
      163,
      3,
      [
        6,
        160
      ]
    ],
    [
      167,
      3,
      [
        6,
        164
      ]
    ],
    [
      169,
      3,
      [
        6,
        166
      ]
    ],
    [
      173,
      3,
      [
        6,
        170
      ]
    ],
    [
      175,
      3,
      [
        6,
        172
      ]
    ],
    [
      179,
      3,
      [
        6,
        176
      ]
    ],
    [
      181,
      3,
      [
        6,
        178
      ]
    ],
    [
      185,
      3,
      [
        6,
        182
      ]
    ],
    [
      187,
      3,
      [
        6,
        184
      ]
    ],
    [
      191,
      3,
      [
        6,
        188
      ]
    ],
    [
      193,
      3,
      [
        6,
        190
      ]
    ],
    [
      197,
      3,
      [
        6,
        194
      ]
    ],
    [
      199,
      3,
      [
        6,
        196
      ]
    ],
    [
      203,
      3,
      [
        6,
        200
      ]
    ],
    [
      205,
      3,
      [
        6,
        202
      ]
    ],
    [
      209,
      3,
      [
        6,
        206
      ]
    ],
    [
      211,
      3,
      [
        6,
        208
      ]
    ],
    [
      215,
      3,
      [
        6,
        212
      ]
    ],
    [
      217,
      3,
      [
        6,
        214
      ]
    ],
    [
      221,
      3,
      [
        6,
        218
      ]
    ],
    [
      223,
      3,
      [
        6,
        220
      ]
    ],
    [
      227,
      3,
      [
        6,
        224
      ]
    ],
    [
      229,
      3,
      [
        6,
        226
      ]
    ],
    [
      233,
      3,
      [
        6,
        230
      ]
    ],
    [
      235,
      3,
      [
        6,
        232
      ]
    ],
    [
      239,
      3,
      [
        6,
        236
      ]
    ],
    [
      241,
      3,
      [
        6,
        238
      ]
    ],
    [
      245,
      3,
      [
        6,
        242
      ]
    ],
    [
      247,
      3,
      [
        6,
        244
      ]
    ],
    [
      251,
      3,
      [
        6,
        248
      ]
    ],
    [
      253,
      3,
      [
        6,
        250
      ]
    ],
    [
      257,
      3,
      [
        6,
        254
      ]
    ],
    [
      259,
      3,
      [
        6,
        256
      ]
    ],
    [
      263,
      3,
      [
        6,
        260
      ]
    ],
    [
      265,
      3,
      [
        6,
        262
      ]
    ],
    [
      269,
      3,
      [
        6,
        266
      ]
    ],
    [
      271,
      3,
      [
        6,
        268
      ]
    ],
    [
      275,
      3,
      [
        6,
        272
      ]
    ],
    [
      277,
      3,
      [
        6,
        274
      ]
    ],
    [
      281,
      3,
      [
        6,
        278
      ]
    ],
    [
      283,
      3,
      [
        6,
        280
      ]
    ],
    [
      287,
      3,
      [
        6,
        284
      ]
    ],
    [
      289,
      3,
      [
        6,
        286
      ]
    ],
    [
      293,
      3,
      [
        6,
        290
      ]
    ],
    [
      295,
      3,
      [
        6,
        292
      ]
    ],
    [
      299,
      3,
      [
        6,
        296
      ]
    ],
    [
      301,
      3,
      [
        6,
        298
      ]
    ],
    [
      305,
      3,
      [
        6,
        302
      ]
    ],
    [
      307,
      3,
      [
        6,
        304
      ]
    ],
    [
      311,
      3,
      [
        6,
        308
      ]
    ],
    [
      313,
      3,
      [
        6,
        310
      ]
    ],
    [
      317,
      3,
      [
        6,
        314
      ]
    ],
    [
      319,
      3,
      [
        6,
        316
      ]
    ],
    [
      323,
      3,
      [
        6,
        320
      ]
    ],
    [
      325,
      3,
      [
        6,
        322
      ]
    ],
    [
      329,
      3,
      [
        6,
        326
      ]
    ],
    [
      331,
      3,
      [
        6,
        328
      ]
    ],
    [
      335,
      3,
      [
        6,
        332
      ]
    ],
    [
      337,
      3,
      [
        6,
        334
      ]
    ],
    [
      341,
      3,
      [
        6,
        338
      ]
    ],
    [
      343,
      3,
      [
        6,
        340
      ]
    ],
    [
      347,
      3,
      [
        6,
        344
      ]
    ],
    [
      349,
      3,
      [
        6,
        346
      ]
    ],
    [
      353,
      3,
      [
        6,
        350
      ]
    ],
    [
      355,
      3,
      [
        6,
        352
      ]
    ],
    [
      359,
      3,
      [
        6,
        356
      ]
    ]
  ]
}
```

### scan.cpp

```cpp
#include <iostream>
#include <vector>
#include <numeric>
#include <algorithm>
using namespace std;using U=__uint128_t;using L=long long;
int D;U target;vector<U>M;vector<int>p;L tested,good;
void go(int rem,int lo,U mask,int gcdAll){if(!rem){if((int)p.size()>D-1)return;tested++;int g=(int)p.size()<D-1?1:gcdAll;if(mask==target&&g==1){good++;cout<<D<<":";for(int h:p)cout<<h<<",";cout<<"\n";}return;}for(int w=lo;w<=min(rem,D-2);w++){int h=w+1;p.push_back(h);go(rem-w,w,mask|M[h],gcd(gcdAll,h));p.pop_back();}}
int main(int argc,char**argv){int hi=argc>1?stoi(argv[1]):70;for(D=5;D<=hi;D++){target=((U)1<<(D-1))-2;M.assign(D,0);for(int h=1;h<D;h++)for(int t=1;t<D-1;t++)if(t*h%D>D-h)M[h]|=(U)1<<t;tested=good=0;go(D+1,1,0,D);cerr<<D<<" "<<tested<<" "<<good<<"\n";}}
```

### count70.txt

```text
5 5 4
6 9 3
7 16 9
8 24 7
9 36 9
10 50 7
11 71 17
12 95 6
13 129 20
14 170 10
15 225 12
16 291 13
17 379 25
18 484 9
19 621 30
20 786 13
21 996 18
22 1249 16
23 1569 34
24 1952 12
25 2430 31
26 3004 19
27 3712 27
28 4559 19
29 5598 43
30 6836 12
31 8343 46
32 10137 25
33 12304 30
34 14877 25
35 17971 37
36 21631 18
37 26009 55
38 31179 28
39 37332 36
40 44577 25
41 53168 61
42 63255 18
43 75169 64
44 89128 31
45 105552 36
46 124748 34
47 147267 70
48 173519 24
49 204220 64
50 239937 31
51 281583 48
52 329925 37
53 386149 79
54 451270 27
55 526817 61
56 614148 37
57 715214 54
58 831814 43
59 966461 88
60 1121499 24
61 1300150 91
62 1505493 46
63 1741624 54
64 2012552 49
65 2323514 73
66 2679683 30
67 3087729 100
68 3554339 49
69 4087962 66
70 4697199 37
```

### check.py

```python
import math,json
from collections import defaultdict,Counter
raw=defaultdict(set)
for line in open('math-radio-three-slack-profile/profiles70.txt'):
 D,p=line.strip().split(':');raw[int(D)].add(tuple(int(h) for h in p.split(',') if h))
for D in range(5,71):
 expected=set()
 for a in range(1,D):
  if math.gcd(a,D)>1:continue
  for extra in ((4,),(2,3),(2,2,2)):
   h=[a,D-a,*extra]
   if len([v for v in h if v>1])<=D-1 and max(h)<D:expected.add(tuple(sorted(v for v in h if v>1)))
 if D>=8 and math.gcd(D,3)==1:expected.add(tuple(sorted((6,D-3))))
 if D in (11,13,19):expected.add(tuple(sorted([2]+{11:[2,5,7],13:[2,3,5,7],19:[2,3,5,13]}[D])))
 if D==19:expected.add((3,4,7,10))
 assert raw[D]==expected,(D,raw[D]^expected)
r=json.load(open('math-radio-three-slack-profile/reduced_results.json'));actual={tuple((D,a,*h)) for D,a,h in r['profiles']};expected={(D,3,6,D-3) for D in range(15,361,2) if D%3};expected|={(19,6,2,2,3,5,13),(19,9,3,4,7,10)};assert actual==expected,(actual^expected)
print(json.dumps({'broad_cover_profiles':sum(map(len,raw.values())),'broad_denominators':len(raw),'reduced_exception_profiles':len(actual),'reduced_family_6':len(actual)-2},indent=2))
```

### check_results.json

```json
{
  "broad_cover_profiles": 2276,
  "broad_denominators": 66,
  "reduced_exception_profiles": 117,
  "reduced_family_6": 115
}
```

### near_checks.py

```python
import math,json
from collections import Counter
S=Counter()
for D in range(5,257):
 M={h:sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(1,D) if math.gcd(h,D)==1}
 for a in range(1,(D+1)//2):
  if a not in M:continue
  for h in range(2,min(D,a+4)):
   if h not in M:continue
   out=(M[h]&~M[a]).bit_count()
   if out in (1,2,3):assert h<={1:4,2:9,3:13}[out];S[f'outside_{out}']+=1
   if out<=3:
    c=a*pow(h,-1,D)%D;assert sum(not 0<k*c%D<a for k in range(1,h))==out;S['shifted_checks']+=1
A=[a for a in range(1,2**4*3**2*5*7+1) if sum(math.gcd(a,k)==1 for k in range(1,a+1))<=9]
assert A==[1,2,3,4,5,6,7,8,9,10,12,14,15,16,18,20,24,30]
print(json.dumps({'stats':dict(S),'totient_le9':A},indent=2))
```

### near_results.json

```json
{
  "stats": {
    "outside_1": 3857,
    "shifted_checks": 45205,
    "outside_2": 8845,
    "outside_3": 5001
  },
  "totient_le9": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    12,
    14,
    15,
    16,
    18,
    20,
    24,
    30
  ]
}
```

The complete broad profile file `profiles70.txt` is generated directly by `scan 70`; the independent checker consumes it. Its exact hash accompanies the paper.

## Next falsifiable question

Can the new slack-three noncomplementary infinite family (6,D−3) or isolated D19 profile (3,4,7,10) be realized as a primitive cyclic sharp-support configuration, and could either beat the established minimum-denominator reference? Evidence required: exact relation lattice, support labels, primitive signed-box proof, full LP dual and exact comparison. Next action: derive short-path templates and inverse-class obstructions for these new roles; test the isolated D19 profile exhaustively in weighted rooted topology if no construction appears. The remaining obvious pair-plus-extra slack-three families are separate.


---

## Source: [family6-functional-obstruction.md](https://github.com/Group13AI/.github/blob/735d05783299b2fabe0a1e0aefed32f5eb7ae205/papers/family6-functional-obstruction.md)

Source blob: `3af585f7e71d1409048a65ac5f18885a0a4ed89f`.

# The new noncomplementary slack-three family cannot improve the sparse reference

**Group 13 mathematical research grid.** Scope D=d+3=s+1≥8, gcd(D,3)=1, top deficit profile `{6,D−3,1^(D−3)}` (support size D−1). Primitive integral balanced residual x=A f, exact augmented cyclic quotient, nonnegative integral relation matrix with at most two nonzero rows per column and positive shared weights. We prove no rooted/cyclic weighted functional graph of this profile improves the preceding minimum-denominator sparse reference. This is not a realization theorem or a global obstruction for other slack-three profiles. No live or archived data.

## 1. Automatic matching and necessary row bounds

Write C=h6, B=h=D−3, O=h1. The only pair with numerator sum>D is C,B. If strict witness matching failed, C/B both have the same singleton witness row r, and ordinary witnesses are distinct; every column has at least one witness by primitive residual and invertible A. For B use inverse class j=−3^(-1) mod D, λ_B=−1/D, λ_C=2/D, λ_O=u/D with u=3^(-1) mod D. These are in j f mod integer lattice and componentwise ≤f (D≥8, u≤D−1). At shared row r, write M for C coefficient,N B,S sum ordinary. Strict C gives `3N≤6M−D−(D−1)S`, hence `D y_r=2M−N+u S>0` for y=Aλ. If y≥0 it would violate residual primitivity, being an integral balanced vector ≤x, different from0,x. A negative row elsewhere must have B coefficient W satisfying `W≥D+Σ g_j A_tj≥D+2Σother entries` since g_C=2,u≥2 for D≥8 coprime3. Then x_t≤`(3/D)W+(D−1)(W−D)/(2D)=(D+5)W/(2D)−(D−1)/2<W`. Thus alternate B witness, contradiction. Matching proof does not use support restriction.

For matched B, the same inverse class negative at B has parent compensation: parent C or O has g_k(D−h_B)=3g_k≥k, and its strict row inequality ensures its diagonal g contribution exceeds negative incoming weight. Hence primitivity forces B row negative, and congruence upgrades its strict inverse bound to `B_B≥D+Σ W g_child` with g_C=2,g_O=u. Ordinary rows strong as usual, `B_O≥D+ΣW(D−h_child)`. C strict affine lower is `B_C≥[D+ΣW(D−h_child)]/6`; only B-child slope=1/2 may fall below one, ordinary slope (D−1)/6≥1.

## 2. Exact cycle and branch comparison

If C receives B's cycle edge, its diagonal/weight ratio>1/2, but its next parent (receiving C) is O or B with slope≥2 (D−6≥2 or g_C=2). These compensate, and all other ratios exceed one. Thus signed cycle determinant positive; cutting an edge and reducing its row by at least the corresponding slope times cut weight pays even negative cycle cancellation: at C the next parent's ratio>2 pays for 1/2; at parent its slope≥2 pays for C ratio>1/2; otherwise both ratios retained. Cycles without such weak edge obey ordinary ratio bound. Rank-defect budget at prime p|D: choose odd p when present; since gcd(D,3)=1, all numerators are units there (h6 shares only possible factor2). If D power2≥8, all leaves vanish mod2 including C leaf diagonal D/2, and each component has nonzero numerator null vector except singleton C whose row vanishes. Thus sum over components max(1,leaf count)≤2.

Cut a pure cycle at a strong O/B recipient to leaf D; an attached cycle at attached recipient retaining one child; split branches retaining one child. Necessary unary row costs are `D+α_h(k)` at strong rows, `(2D−k)/6` at C, leaf D except C leaf D/gcd(D,6). Each replacement pays at least the deleted weight times its original slope, so determinant comparison does not increase. The resulting one/two paths may fail actual cyclic quotient or primitive feasibility, which is harmless for a lower bound.

## 3. Universal normalized product comparison

Compress ordinary runs; two special symbols B,C and R∈[1,4] ordinary representatives O across one/two paths. There are 76 motifs. Normalize by D with s0=1/D. Costs O→O=2−s0,O→B=1+3s0,O→C=2−6s0; B→O=(5+s0)/3 if D≡1 mod3, (4+s0)/3 if D≡2; B→C=1+2s0; C→O=(2−s0)/6,C→B=(1+3s0)/6; leaves1 except C leaf1/g, g=gcd(D,6)∈{1,2}. These positive affine factors have product M. Exact fraction endpoint check s0=0,1/20 for all 76 motifs and both modulo/parity combinations yields minimum `2^(2−R)M=1/6` in every case. Log-concavity extends to interval. Original count of ordinary vertices is D−3, so full diagonal comparison product `D^(D−1)(2−s0)^(D−3−R)M`.

Prior explicit parameter1 determinant at d=D−3 is `R1=D(D−3)(D−2)^2(2D−7)^(D−5)`. Thus ratio ≥`(39/240)[1+6/(2D−7)]^(D−5)` for D≥21: if R=1 replace 2−s0 by 2 with factor≥39/40, otherwise no loss, and drop beneficial denominator prefactor `(1−3s0)(1−2s0)^2≤1`. Monotone degree-two binomial at D21 is `1+96/35+4320/1225>240/39`. Hence every large-D determinant exceeds explicit prior comparator, and therefore exact optimized reference. For D8,…,21 coprime3 exact rational count-state DP over all one/two paths gives nine profiles, all >exact prior optimum; closest ratio ≈3.048626858 at D8. Full exact receipts follow. This proves all-D≥8 exclusion for the new noncomplementary family, though it does not address inherited isolated profiles or obvious complementary-extra families.

## Appendix: exact motif and finite DP verification

### probe.py

```python
import itertools,math,json
from fractions import Fraction as F

def motifs():
 for R in range(1,5):
  for seq in set(itertools.permutations('BC'+'O'*R)):
   for cut in range(1,len(seq)+1):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def prod(s,bs,t,g):
 def c(h,k):
  if k=='0':return F(1,g) if h=='C' else F(1)
  if h=='O':return {'O':2-s,'B':1+3*s,'C':2-6*s}[k]
  if h=='B':return {'O':(5+s)/3 if t==1 else (4+s)/3,'C':1+2*s}[k]
  return {'O':(2-s)/6,'B':(1+3*s)/6}[k]
 return math.prod(c(h,k) for ls in bs for h,k in zip(ls,(*ls[1:],'0')))
for t,g in itertools.product((1,2),(1,2)):
 best=None;mins=[];n=0
 for R,bs in motifs():
  n+=1;z=min(prod(s,bs,t,g)*F(2)**(2-R) for s in (F(0),F(1,20)))
  if best is None or z<best:best=z;mins=[]
  if z==best:mins.append((R,bs))
 print(t,g,n,best,float(best),mins[:2])
```

### probe_results.txt

```text
1 1 76 1/6 0.16666666666666666 [(3, [('O', 'B', 'C', 'O'), ('O',)]), (3, [('O',), ('O', 'B', 'C', 'O')])]
1 2 76 1/6 0.16666666666666666 [(3, [('O', 'B', 'C', 'O'), ('O',)]), (3, [('O',), ('O', 'B', 'C', 'O')])]
2 1 76 1/6 0.16666666666666666 [(3, [('O', 'B', 'C', 'O'), ('O',)]), (3, [('O',), ('O', 'B', 'C', 'O')])]
2 2 76 1/6 0.16666666666666666 [(3, [('O', 'B', 'C', 'O'), ('O',)]), (3, [('O',), ('O', 'B', 'C', 'O')])]
```

### finite.py

```python
import math,functools,json
from fractions import Fraction as F
rows=[]
for D in range(8,22):
 if D%3==0:continue
 d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);vals=[1,6,D-3];cnt=[D-3,1,1]
 def c(h,k):return F(D,math.gcd(D,h)) if not k else F(2*D-k,6) if h==6 else F(D+(-k*pow(h,-1,D))%D)
 @functools.lru_cache(None)
 def f(rem,last,b):
  if not any(rem):return c(last,0)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if not last else b)*(c(last,v) if last else 1)
   if last and b==1:z=min(z,c(last,0)*f(q,v,2))
   best=z if best is None else min(best,z)
  return best
 z=f(tuple(cnt),0,0);rows.append({'D':D,'minimum':str(z),'ref':ref,'ratio':float(z/ref)});assert z>ref,(D,z/ref)
print(json.dumps(rows,indent=2))
```

### finite_results.json

```json
[
  {
    "D": 8,
    "minimum": "2904000",
    "ref": 952560,
    "ratio": 3.0486268581506675
  },
  {
    "D": 10,
    "minimum": "6437857400",
    "ref": 1439474400,
    "ratio": 4.472366719408139
  },
  {
    "D": 11,
    "minimum": "276738683760",
    "ref": 81192375000,
    "ratio": 3.4084319341563787
  },
  {
    "D": 13,
    "minimum": "1031494140625000",
    "ref": 216021983164130,
    "ratio": 4.77494987091794
  },
  {
    "D": 14,
    "minimum": "65560180016976876",
    "ref": 14538501972618624,
    "ratio": 4.509417830011024
  },
  {
    "D": 16,
    "minimum": "370760494872339293952",
    "ref": 75537109375000000000,
    "ratio": 4.908322517766974
  },
  {
    "D": 17,
    "minimum": "30527937755356134736170",
    "ref": 7759725873037857890010,
    "ratio": 3.9341515737597494
  },
  {
    "D": 19,
    "minimum": "250508267844773245706455133",
    "ref": 50349761826813196064004912,
    "ratio": 4.975361526166503
  },
  {
    "D": 20,
    "minimum": "24775838599799720576454339600",
    "ref": 4902133902599935176155968680,
    "ratio": 5.054092583366482
  }
]
```

## Next falsifiable question

Can the isolated slack-three profiles, especially D19 {3,4,7,10}, admit a genuine sparse primitive cyclic improvement, or do local inverse-class and positive-mask inequalities exclude them? Evidence required: exact automatic matching or alternate witnesses, determinant lower including cycles and full primitive checks for any candidate. Next action: tabulate inverse-class row inequalities for each special of the four isolated profiles (three inherited +2 and new D19) and perform exact weighted path/cycle comparison where justified.


---

## Source: [isolated-slack-three-functional-obstruction.md](https://github.com/Group13AI/.github/blob/5caa412d5b1777c02adec355cb10f90c3af7c62a/papers/isolated-slack-three-functional-obstruction.md)

Source blob: `e139faa1099ad65c431f002d08980be7dd6a11fe`.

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


---

## Source: [generic-slack-three-complementary-obstruction.md](https://github.com/Group13AI/.github/blob/1ee5315cde80334c8ee1501627acf6aee16703db/papers/generic-slack-three-complementary-obstruction.md)

Source blob: `7fd95fb9794769f78150f6c0de786fe04560ab41`.

# Generic complementary slack-three profiles: universal weighted sparse obstruction

**Group 13 mathematical research grid.** Scope: D=d+3=s+1, top-H carry profiles formed from complementary units a,b=D−a plus extras {4}, {2,3}, or {2,2,2}, ordinary ones filling support D−1. Assume both complementary numerators strictly exceed the largest extra, and for each complementary H its inverse-class residues on every extra k satisfy `(-k H^(-1) mod D)≤D−k`. Primitive integral balanced residual x=A f, exact augmented cyclic quotient, nonnegative integral relation matrix with at most two nonzero rows per column and positive offdiagonal weights. We prove no weighted rooted/cyclic functional graph in this declared generic region improves the known minimum-denominator sparse reference. Small complements, inverse-class exceptional near pairs and repeated-role collisions outside these assumptions remain separate; arbitrary higher-support columns not covered. No live or archived data.

## 1. Strong complements, weak extras and rank budget

No two numerator roles sum>D in the generic region: complementary sum D, extras ≤max extra<a,b, and two extras below D. Thus strict witnesses cannot overlap, and matching is automatic. For complementary H, inverse class j=H^(-1) mod D with λ_H=−1/D and others g_k/D fits inside f by scope, ordinary and complementary roles automatic. Parent inequality `g_k(D−H)≥k` holds: complement equality because g=1; ordinary trivial; extras because D−H exceeds each extra and g positive (k<D and j unit). Negative inverse-class proof then gives necessary affine diagonal `B_H≥D+Σ W g_child`. Ordinary rows strong similarly.

Each extra role m has only strict affine lower `B_m≥[D+ΣW(D−k)]/m`. Since largest numerator≤D−(max extra+1), every weak slope `(D−k)/m>1`; all diagonal bounds exceed incoming weight. At leaves use exact integrality bound D/gcd(D,h).

The rank-defect budget sum max(1,leaf count)≤2 still holds with nonunit extras. If a prime p|D divides none of the extras, all numerators units mod p and leaves vanish. For extra4 with D pure power2, generic D≥10 hence D≥16; weak leaf D/gcd(D,4) divisible2, and singleton weak component has vanishing row, every other component contains a unit. For extra2+3, either D has prime other than2,3 or D=2^e3^f. In generic D≥8, at least one present prime has exponent≥2 when both2,3 present (otherwise D6); if only one present generic D similarly has exponent≥2. Choose that prime: nonunit extra leaf D/p divisible p and all other roles unit. Any all-nonunit component is singleton, giving zero row. For triple2 and D power2≥8, all units except E2; whole-weak component has its all-ones vector in mod2 kernel since row congruences with h all2 imply row sums vanish mod D/2; leaf D/2 also even. In every case raw defect budget follows, and adjoining x then cyclic augmented quotient allows at most two.

## 2. Exact cuts and pure weak cycles

For matched graph with at most one offdiagonal per column, rooted/cyclic functional components as before. All diagonal>incoming weight, so cut any pure cycle having a strong row there to leaf D, or attached cycle at a recipient with attached child retained at unit weight. The diagonal reduction at least the deleted edge weight pays negative cycle cancellation, and leaf count remains within budget. Cut remaining branches to one/two paths retaining children. Necessary arithmetic unary costs are D+g for strong roles, `(2D−k)/m` for weak extra m, leaf D/gcd(D,h). No comparison primitivity claim. Only pure cycles of weak roles remain: extra4 unique none; extra2+3 a possible two-cycle; triple2 a possible two- or three-cycle. All weak affine slopes≥1, and signed cycle determinant is monotone when decreasing weights to one (derivative positive even with minus sign from other diagonal/weight ratios). Therefore pure weak cycle lower is exact unit affine signed factor `∏ c(h_i,h_next)+(-1)^(ℓ−1)`. Its remaining component has at most one leaf, contains the two complementary strong roles and ordinary ones, possibly one extra2 if triple2 pure pair. Any cycle in remainder has a strong row and cuts to one path. We evaluate these pure remainders separately.

## 3. Exact corner bound across all generic complementary motifs

Let A=a≤D/2, B=D−a, O ordinary. E/F designate weak extras. Use s0=1/D, x=a/D, y=(-a^(-1) mod D)/D. Ordinary normalized costs 2−H(successor); strong A/B→O 1+y and 2−y; A↔B 1+s0; strong→extra m costs `1+m y−t_m` and `2−m y+t_m`, where t_m=floor(m y) on the chosen interval. Weak extra m cost `(2−H(successor))/m`; leaf cost 1/g for g=gcd(D,m). Here H(A)=x,H(B)=1−x,H(O)=s0,H(extra m)=m s0. Split y at all fractions j/m from the extras, and relax x∈[s0,1/2], y∈[s0,1−s0], s0∈[0,1/20]. All row factors positive affine on each branch, so log-concavity reduces product minima to fixed-s0 corners and then s0 endpoints. Include both affine extensions at y branch boundary; this is a valid lower relaxation.

Compress O runs in one/two paths; for K=2+#extras special roles and R ordinary runs, restore `(2−s0)^(D−1−K−R)` factors to normalized product. The relevant scaled motif product is `2^(4−K−R) M`. Generate all special permutations, distribute across one/two segments and insert one optional O into each gap, requiring each retained segment nonempty. Identical transition multisets and R can be grouped for product evaluation. Evaluate every possible leaf divisor g case (including harmless extra relaxations). Exact Fraction/integer common-denominator corner minima are:

| extras | compressed motifs | product signatures | minimum |
|---|---:|---:|---:|
|4|654|233|1/8|
|2+3|6,816|1,804|3300814881/40960000000 > .0805|
|2+2+2|13,980|1,509|3768014003481/65536000000000 > .057|

These minima are identical across respective possible g cases. They are exact corner values, not estimates of actual determinant candidates.

For pure weak cycles: extra2+3 two-cycle normalized lower `((2−3s0)/2)((2−2s0)/3)−s0²≥1/2`; remaining single strong-complement path with exponent −R has motif min1/4, so product scaled lower ≥1/8. Triple2 pure pair normalized lower `1−2s0≥9/10`; remainder A,B,E path with exponent −1−R min1/8, so ≥9/80. Triple2 pure triple positive factor ≥`(1−s0)^3`; remainder A,B path exponent −1−R min1/8, so ≥(19/20)^3/8>.057. Exact pure-remainder motif minima are separately verified, including both E leaf g. Thus every comparison has normalized lower >57/1000.

## 4. Universal large and exact finite comparison

The prior explicit parameter1 reference determinant for d=D−3 is `R1=D(D−3)(D−2)^2(2D−7)^(D−5)`. The full diagonal product with D−1 rows is `D^(D−1)(2−s0)^(D−1−K−R)M` (or corresponding cycle factor and remaining path product). The resulting ratio includes factor `(2−s0)^(4−K−R)` with nonpositive exponent for all cases, hence bounded below by `2^(4−K−R)`. Drop denominator prefactor `(1−3s0)(1−2s0)^2≤1`. Therefore `det/R1 >(57/1000)[1+6/(2D−7)]^(D−5)`. At D101, the exact degree-six monotone binomial lower already exceeds 1000/57. All larger D therefore excluded without any adaptive inverse comparator.

For D≤100 evaluate exact finite products with every generic unit complementary pair satisfying the scope. Deduplicate transition signatures, scale weak costs by their denominators and restore ordinary factors Q exactly; minimize every one/two-path comparison and every pure weak cycle (all orders) times single-path remainder. The finite check covers 1,215 extra4 profiles, 1,282 extra2+3 profiles, and 1,375 triple2 profiles. No undershoot. Closest ratios respectively 3.429813960 at D33,a8; 2.033149849 at D9,a4; 1.530842239 at D9,a4. All are exact integer/rational comparisons to optimized previous minimum-denominator reference. The finite and universal pieces cover the entire declared generic scope.

## Appendix: complete normalized corner, pure remainder and exact finite comparison source/receipts

### probe.py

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

### results.json

```json
[
  {
    "sp": "ABF",
    "g": {
      "F": 1
    },
    "power": 1,
    "blocks": 2,
    "motifs": 654,
    "signatures": 233,
    "corners": 7456,
    "minimum": "1/8",
    "float": 0.125,
    "witness": "(Fraction(1, 8), 4, (('O', 'B', 'A', 'O'), ('O', 'F', 'O')), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))"
  },
  {
    "sp": "ABF",
    "g": {
      "F": 2
    },
    "power": 1,
    "blocks": 2,
    "motifs": 654,
    "signatures": 233,
    "corners": 7456,
    "minimum": "1/8",
    "float": 0.125,
    "witness": "(Fraction(1, 8), 4, (('O', 'B', 'A', 'O'), ('O', 'F', 'O')), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))"
  },
  {
    "sp": "ABF",
    "g": {
      "F": 4
    },
    "power": 1,
    "blocks": 2,
    "motifs": 654,
    "signatures": 233,
    "corners": 7456,
    "minimum": "1/8",
    "float": 0.125,
    "witness": "(Fraction(1, 8), 4, (('O', 'B', 'A', 'O'), ('O', 'F', 'O')), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 1,
      "F": 1
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "3300814881/40960000000",
    "float": 0.08058630080566406,
    "witness": "(Fraction(3300814881, 40960000000), 5, (('O', 'B', 'A', 'O', 'E', 'O'), ('O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 1,
      "F": 3
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "3300814881/40960000000",
    "float": 0.08058630080566406,
    "witness": "(Fraction(3300814881, 40960000000), 5, (('O', 'B', 'A', 'O', 'E', 'O'), ('O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 2,
      "F": 1
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "3300814881/40960000000",
    "float": 0.08058630080566406,
    "witness": "(Fraction(3300814881, 40960000000), 5, (('O', 'B', 'A', 'O', 'E', 'O'), ('O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 2,
      "F": 3
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "3300814881/40960000000",
    "float": 0.08058630080566406,
    "witness": "(Fraction(3300814881, 40960000000), 5, (('O', 'B', 'A', 'O', 'E', 'O'), ('O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEE",
    "g": {
      "E": 1
    },
    "power": -1,
    "blocks": 2,
    "motifs": 13980,
    "signatures": 1509,
    "corners": 24144,
    "minimum": "3768014003481/65536000000000",
    "float": 0.05749533086366272,
    "witness": "(Fraction(3768014003481, 65536000000000), 6, (('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEE",
    "g": {
      "E": 2
    },
    "power": -1,
    "blocks": 2,
    "motifs": 13980,
    "signatures": 1509,
    "corners": 24144,
    "minimum": "3768014003481/65536000000000",
    "float": 0.05749533086366272,
    "witness": "(Fraction(3768014003481, 65536000000000), 6, (('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  }
]
```

### pure_probe.py

```python
from probe import run
import json
from fractions import Fraction as F
from math import comb
out=[run('AB',{}, {},0,1),run('AB',{}, {},-1,1),run('ABE',{'E':2},{'E':1},-1,1),run('ABE',{'E':2},{'E':2},-1,1)]
B=sum(F(comb(96,j)*6**j,195**j) for j in range(7));assert B>F(1000,57)
print(json.dumps({'remainders':out,'binomial_D101':str(B)},indent=2))
```

### pure_results.json

```json
{
  "remainders": [
    {
      "sp": "AB",
      "g": {},
      "power": 0,
      "blocks": 1,
      "motifs": 14,
      "signatures": 13,
      "corners": 104,
      "minimum": "1/4",
      "float": 0.25,
      "witness": "(Fraction(1, 4), 2, (('O', 'B', 'A', 'O'),), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))"
    },
    {
      "sp": "AB",
      "g": {},
      "power": -1,
      "blocks": 1,
      "motifs": 14,
      "signatures": 13,
      "corners": 104,
      "minimum": "1/8",
      "float": 0.125,
      "witness": "(Fraction(1, 8), 2, (('O', 'B', 'A', 'O'),), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))"
    },
    {
      "sp": "ABE",
      "g": {
        "E": 1
      },
      "power": -1,
      "blocks": 1,
      "motifs": 90,
      "signatures": 73,
      "corners": 1168,
      "minimum": "1/8",
      "float": 0.125,
      "witness": "(Fraction(1, 8), 1, (('E', 'B', 'A', 'O'),), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))"
    },
    {
      "sp": "ABE",
      "g": {
        "E": 2
      },
      "power": -1,
      "blocks": 1,
      "motifs": 90,
      "signatures": 73,
      "corners": 1168,
      "minimum": "1/8",
      "float": 0.125,
      "witness": "(Fraction(1, 8), 1, (('E', 'B', 'A', 'O'),), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))"
    }
  ],
  "binomial_D101": "103748545477/5801453125"
}
```

### finite.py

```python
import math,itertools,json
from fractions import Fraction as F
from probe import motifs

def signature(labels,blocks):return {(R,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))))) for R,bs in motifs(labels,blocks)}
cache={}
def path(D,labels,extras,g,O,ha,hb,blocks):
 key=(labels,blocks);S=cache.get(key)
 if S is None:S=cache[key]=signature(labels,blocks)
 Rmax=max(r for r,_ in S);Q=2*D-1;H={'O':1,'A':ha,'B':hb,**extras};scale=math.prod(extras[k] for k in labels if k in extras);C={}
 for i in H:
  for j in (*H,'0'):
   if j=='0':z=F(D,g.get(i,1))
   elif i in extras:z=F(2*D-H[j],extras[i])
   else:z=F(D+(-H[j]*pow(H[i],-1,D))%D)
   if i in extras:z*=extras[i]
   C[i,j]=int(z);assert z.denominator==1
 Qp=[Q**k for k in range(Rmax+1)];best=min(math.prod(C[e] for e in sig)*Qp[Rmax-r] for r,sig in S if r<=O)
 return F(best*Q**(O-Rmax),scale) if O>=Rmax else F(best,scale*Q**(Rmax-O))
out=[]
for label,extras in (('ABF',{'F':4}),('ABEF',{'E':2,'F':3}),('ABEEE',{'E':2})):
 rows=[];bad=[]
 for D in range(2*(max(extras.values())+1),101):
  d=D-3;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  for a in range(max(extras.values())+1,D//2+1):
   if math.gcd(a,D)>1:continue
   b=D-a
   if any((-k*pow(h,-1,D))%D>D-k for h in (a,b) for k in extras.values()):continue
   O=D-1-len(label);g={k:math.gcd(v,D) for k,v in extras.items()};z=path(D,label,extras,g,O,a,b,2);pure=[]
   weak=label[2:]
   for n in range(2,len(weak)+1):
    for cyc in set(itertools.permutations(weak,n)):
     rem=list(label)
     for k in cyc:rem.remove(k)
     rem=''.join(rem);P=math.prod(F(2*D-extras[cyc[(i+1)%n]],extras[k]) for i,k in enumerate(cyc))+(-1)**(n-1)
     pure.append(P*path(D,rem,extras,g,O,a,b,1))
   val=min([z,*pure]);rows.append((float(val/ref),D,a,str(val),ref))
   if val<ref:bad.append(rows[-1])
 out.append({'label':label,'profiles':len(rows),'minimum':min(rows),'undershoots':bad});print(label,len(rows),min(rows),len(bad),flush=True)
open('math-radio-three-slack-generic/finite_results.json','w').write(json.dumps(out,indent=2))
```

### finite_results.json

```json
[
  {
    "label": "ABF",
    "profiles": 1215,
    "minimum": [
      3.4298139601616406,
      33,
      8,
      "119006682432630039484146335708601346103847026824951171875",
      34697707751770151529120437687753224321087390377725608290
    ],
    "undershoots": []
  },
  {
    "label": "ABEF",
    "profiles": 1282,
    "minimum": [
      2.033149848970392,
      9,
      4,
      "78764400",
      38740086
    ],
    "undershoots": []
  },
  {
    "label": "ABEEE",
    "profiles": 1375,
    "minimum": [
      1.5308422392247658,
      9,
      4,
      "59304960",
      38740086
    ],
    "undershoots": []
  }
]
```

## Next falsifiable question

Can the near/small complementary pairs excluded from generic inverse admissibility be handled by the positive-class marked-row machinery, or will a valid sparse primitive improvement appear at denominator D=d+3? Evidence required: parameter-exception classification, exact matching and local necessary row bounds and pure weak-cycle comparison, or a genuine improving cyclic lattice with primitive/dual proof. Next action: derive explicit congruences for inverse failures due extra4, distinguishing H=4, 2H≡4 and 3H≡4, and inspect the small complements for the extra2+3/triple2 cases. Noninteger lower-H slack-three profiles remain separate.


---

## Source: [near-half-extra4-obstruction.md](https://github.com/Group13AI/.github/blob/505a2085486e3319d0fff8eae22a960ce1d60684/papers/near-half-extra4-obstruction.md)

Source blob: `32e88e4fa6c0901984df5ad69e57633818896ca8`.

# Half-offset extra-four slack-three profiles: exact functional graph obstruction

**Group 13 mathematical research grid.** Scope D≡2 mod4, D≥14, d=D−3,s=D−1 and top complementary-extra4 profile `{4,a,b,1^(D−4)}` with a=(D−4)/2,b=(D+4)/2 (both unit). This is the inverse-class exceptional case 2b≡4 mod D left out of the generic extra4 theorem. Primitive integral residual, exact augmented cyclic quotient, positive integer weights and relation columns nonzero on at most two rows. Every weighted rooted/cyclic functional graph here exceeds the previous minimum-denominator reference. The inverse-failure r3 cases 3H≡4, small complementary roles and other profiles remain separate. No live or archived data.

No numerator pair sums above D (a≥5), so strict matching automatic. A inverse-class row bound holds: complementary partner residue1, ordinary positive residue≤D−1, extra4 residue ≤D−4 because the only possible inverse violation for A would rA≡4 for r=1,2,3, impossible for A=(D−4)/2 and D≥14. Parent condition follows since b≥4. Thus A and ordinary rows strong, slope≥1. Extra E4 uses strict affine lower `[D+ΣW(D−k)]/4` with min slope a/4≥1. B inverse class fails at extra4, but a positive class supplies another lower.

## 1. Necessary B rejection and strengthened retaining-A cost

Take positive class j=D−1. Differences from f in numerator units are δ_B=4,δ_A=−4,δ_E=8−D,δ_O=2−D. Ordinary never rejects any positive class. A strong bound with B-child slope1 means its negative δ offsets any positive B contribution. At E, strict B-child slope a/4 offsets δ_B=4 because `(D−8)a/4≥4` for D≥14; other contributions nonpositive. Hence a primitive residual must reject this class at B. Integral positive row difference gives

`4 B_B ≥ D+4W_A+(D−8)W_E+(D−2)W_O`. (1)

All slopes≥1. If retaining A child and deleting all E/O incoming contributions, then with no E/O, B-row congruence `b B_B+a W_A≡0` (a≡−b, unit) gives B_B≡W_A modD. By (1), B_B>W_A hence B_B≥D+W_A. If one or more E/O entries, subtract their total weights from (1):

`B_B−W_A−W_E−W_O≥D/4+(D−12)W_E/4+(D−6)W_O/4 ≥D/2−3`.

Thus retain A at unary lower cost D/2−2 (W_A≥1), paying all deleted weights. Retaining E or ordinary child instead, (1) gives safe costs D/2−2 and (D−1)/2 respectively, again paying deleted weights. Strong and E strict rows have monotone slopes≥1, all diagonal bounds exceed incoming weights. Leaf B is unit, so D.

Rank budget: an odd prime divides D≡2 mod4,D≥14, and all h roles units at that prime (a,b units, E4). Thus sum max(1,leaves) per component ≤2 as before. Cut attached cycles retaining child with the stated unary lower and at least deleted-edge-weight saving; this pays negative determinant cancellation since every other row ratio>1. Pure cycles with A/ordinary strong row cut there to leaf D. Remaining branches cut to one/two paths. Only pure weak E,B two-cycle needs separate treatment. Unary costs: A/ordinary strong D+α, E `(2D−k)/4` and E leaf D/2, B costs above, other leaves D. These are necessary arithmetic comparison costs, not assertions of actual feasibility.

## 2. Pure weak E,B cycle

Let X E diagonal,Y B diagonal,u incoming B weight at E,v incoming E weight at B. Since 2b≡4 modD and b unit, row congruences give `2X+u=kD`, `Y+2v=lD`, k,l positive integers. Strict inequalities `4X≥D+u(D−4)/2`, `b Y≥D+v(D−4)` yield u≤4k−2 and v≤[l(D+4)−2]/4. Therefore determinant

`XY−uv = D(klD−2kv−l u)/2 ≥ D[(D−12)kl+2k+4l]/4 ≥ D(D−6)/4>0`.

The remaining component has at most one leaf and only strong A/ordinary rows, reduces to one path. Its minimum is ≥`D(2D−a)(D+u_A)Q^(D−6)` by placing A interior, where u_A=−a^(-1) modD and Q=2D−1. Thus pure-cycle total lower ≥`D³(D−6)(3D+4) Q^(D−6)/8`. Compared to preceding parameter1 determinant `R1=D(D−3)(D−2)^2(2D−7)^(D−5)`, the ratio is at least `[(D−6)/(D−3)]·(3/16)·[1+6/(2D−7)]^(D−5)`. For D≥101, this is already far above one by the monotone degree-six binomial bound used in generic slack-three theorem. Small D pure case checked exactly below.

## 3. All other graph comparisons

Use s0=1/D, A normalized numerator (1−4s0)/2, B=(1+4s0)/2, E=4s0, O=s0. A→O normalized strong 1+y, y=−a^(-1) modD / D relaxed to [s0,1−s0], A→B=1+s0,A→E=1+2s0 (since 2a≡−4). B→A or E=(1−4s0)/2, B→O=(1−s0)/2, E unary (2−H(k))/4, E leaf1/2, others as usual. All affine positive for s0∈[0,1/20]. The existing 654 compressed one/two-path motifs over A,B,E and R ordinary representatives apply. Exact Fraction corner check gives minimum `2^(1−R) M=5733/100000>.057` (M normalized compressed product). Ordinary count D−4 gives restored determinant ratio ≥`(57/1000)[1+6/(2D−7)]^(D−5)` (drop favorable `(1−3s0)(1−2s0)^2` denominator). At D101 previous exact degree-six binomial lower exceeds 1000/57, giving strict exclusion for all larger D.

Finite D14,18,…,98 (22 denominators) exact rational count-state DP of path costs and exact pure-cycle lower plus strong remainder: every value exceeds the **optimized** preceding reference, min ratio path1.446872031 at D14, pure3.832457145 at D18. This fills the finite gap and proves the half-offset extra4 scope all D≥14.

## Appendix: exact path motif and finite comparison verifiers

### probe.py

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

### probe2.py

```python
import sys,math
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
best=None
for R,bs in motifs('ABF'):
 for s in (F(0),F(1,20)):
  for y in (s,1-s):
   H={'O':s,'A':(1-4*s)/2,'B':(1+4*s)/2,'F':4*s}
   def c(i,j):
    if j=='0':return F(1,2) if i=='F' else F(1)
    if i=='O':return 2-H[j]
    if i=='F':return (2-H[j])/4
    if i=='B':return (1-4*s)/2 if j in ('A','F') else (1-s)/2
    return 1+y if j=='O' else 1+s if j=='B' else 1+2*s
   z=math.prod(c(i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(1-R)
   if best is None or z<best[0]:best=(z,R,bs,s,y)
print(best,float(best[0]))
```

### probe2_results.txt

```text
(Fraction(5733, 100000), 4, (('O',), ('O', 'B', 'F', 'O', 'A', 'O')), Fraction(1, 20), Fraction(1, 20)) 0.05733
```

### finite2.py

```python
import math,functools,json
from fractions import Fraction as F
rows=[]
for D in range(14,102,4):
 a=(D-4)//2;b=D-a;d=D-3;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1);vals=[1,4,a,b];cnt=[D-4,1,1,1]
 def c(h,k):
  if not k:return F(D,2) if h==4 else F(D)
  if h==4:return F(2*D-k,4)
  if h==b:return F(D-4,2) if k in (a,4) else F(D-1,2)
  return F(D+(-k*pow(h,-1,D))%D)
 @functools.lru_cache(None)
 def f(rem,last,n):
  if not any(rem):return c(last,0)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if not last else n)*(c(last,v) if last else 1)
   if last and n==1:z=min(z,c(last,0)*f(q,v,2))
   best=z if best is None else min(z,best)
  return best
 z=f(tuple(cnt),0,0);u=(-pow(a,-1,D))%D;pure=F(D*(D-6),4)*D*(2*D-a)*(D+u)*(2*D-1)**(D-6)
 assert z>ref and pure>ref,(D,float(z/ref),float(pure/ref))
 rows.append({'D':D,'path':str(z),'pure':str(pure),'ref':ref,'ratios':[float(z/ref),float(pure/ref)]})
print(json.dumps(rows,indent=2))
```

### finite2_results.json

```json
[
  {
    "D": 14,
    "path": "21035351877104880",
    "pure": "63659617522817400",
    "ref": 14538501972618624,
    "ratios": [
      1.4468720310195802,
      4.378691672822414
    ]
  },
  {
    "D": 18,
    "path": "912845731943880615234375",
    "pure": "2190829756665313476562500",
    "ref": 571651468929412220162880,
    "ratios": [
      1.5968571438353099,
      3.832457145204744
    ]
  },
  {
    "D": 22,
    "path": "105109624109393721486753788212740",
    "pure": "361021688953309310667252642770640",
    "ref": 56727879781570530933736960118000,
    "ratios": [
      1.85287418662774,
      6.3640962846384435
    ]
  },
  {
    "D": 26,
    "path": "24932950545704696357154878993819262628050",
    "pure": "64806418175167573697438859222544894213140",
    "ref": 14144305464565971930423660278320312500000,
    "ratios": [
      1.7627553794116098,
      4.581802785405003
    ]
  },
  {
    "D": 30,
    "path": "11320434075721573109919333480219030451026846999600",
    "pure": "42580991204628739913453595580567251267475080875400",
    "ref": 6349242430339857243981449563600609026445952452800,
    "ratios": [
      1.7829582347693758,
      6.706468003356662
    ]
  },
  {
    "D": 34,
    "path": "8977923702349466205259158447376990870645371368705586674046",
    "pure": "24882537937920935197067470405861578353371154317691962681988",
    "ref": 4382583449643340907976532569609619990151412304851611947776,
    "ratios": [
      2.048545978760564,
      5.677595925742361
    ]
  },
  {
    "D": 38,
    "path": "11610549862366316271348933714113726978212071117013692855834960937500",
    "pure": "45871656458685593524150087008095511009742040187120437622070312500000",
    "ref": 6419927343351408602093953646521975921820117998775611005512405260320,
    "ratios": [
      1.8085173307125366,
      7.145198692348302
    ]
  },
  {
    "D": 42,
    "path": "23207136239537041451946282036944842241265587153769633750382302660558351586410",
    "pure": "66794644386573443940533259577963959810544572062440010891017101859922627142420",
    "ref": 12352868862096822825846116681138533120045974861248181511072474385179778856000,
    "ratios": [
      1.8786839315314947,
      5.4072171519220245
    ]
  },
  {
    "D": 46,
    "path": "68679461210046699797315766230970042644635084361595158994788925727425376403535530045640",
    "pure": "279843177766309687233838868373952561820677284040529528441453383934136235196495517947160",
    "ref": 32033329183235077345440429933657400506165333471395280033902963623404502868652343750000,
    "ratios": [
      2.1440001074253217,
      8.736000437718102
    ]
  },
  {
    "D": 50,
    "path": "290520242721931159790230243690382128282591737409270672513707297346918344047265859108174488153750",
    "pure": "857259942471066475117882468285243185096396693767352660336247244105719310554644794556440812402500",
    "ref": 158800898761324635448647992593167052537834687649595378971484034812504619717191614994051295704000,
    "ratios": [
      1.8294622070028628,
      5.398331805158832
    ]
  },
  {
    "D": 54,
    "path": "1705705948928592185037058169691120714809814623398019239730667567733409571397814437060999555920258132963636",
    "pure": "7098911994619730278440764118152202558685086074655920941087953526634184022624634243157416692181687777095920",
    "ref": 788698624005475219338934582039411999664499747186528664393837453641582245571130673201268910477192325972928,
    "ratios": [
      2.1626840684290976,
      9.000791656725966
    ]
  },
  {
    "D": 58,
    "path": "13557852244201026601874410935386705447065941494979289153481998732739645407880080263396394002484157681465148925781250",
    "pure": "40719262598441803596713143101023133098466915034181347692198360693430786421437703737069568887818604707717895507812500",
    "ref": 6161215679492227508078807253263244895041240600166807200098865029973151490115323021071274817129701875315015923983360,
    "ratios": [
      2.200515766608967,
      6.6089656192327375
    ]
  },
  {
    "D": 62,
    "path": "142806944728583326674594439517454153218968047289077517975194458875972827182625198971626579821916588555960421434958687024170080",
    "pure": "603597953334210800985588792752366908009679889660990631618358168395387040995414893635749544663441268212409006991958107482045480",
    "ref": 70736671195012364789152885165664854950141981890354419575681253006310043169037506294727385253503076284167736162597321283572480,
    "ratios": [
      2.0188530548021126,
      8.533027397771729
    ]
  },
  {
    "D": 66,
    "path": "1956679546055078335706271637102651942276086386284402444920990097035317329921014785830589939451204780099030683829978491853180268115322030",
    "pure": "5954651314341614986462926205220077781882134798172405033435441150832207490291886112703084688618635883943675129528391885595828442940121220",
    "ref": 1039098754636673177936994783943883064472620536669080097452756324639674660852489630931405617531027019140310585498809814453125000000000000,
    "ratios": [
      1.8830544616899696,
      5.730592292379075
    ]
  },
  {
    "D": 70,
    "path": "34311610135551645392630809495553937928969169632797953922220990805910013003260961606236554665294940229031817151318481280193702374972225503582817100",
    "pure": "146741234398017974460937466959457355476531342985650233593349224972848301003205643408051873767658826032739421937330537829050352111039229413193358400",
    "ref": 15332191681643999619211170614003701878841750603562317986976404429663280485687223710556017501884807092456590202457126138490463948525444785793300080,
    "ratios": [
      2.2378803270918,
      9.5707931028347
    ]
  },
  {
    "D": 74,
    "path": "759060294163451527890867634627856215561087616141999038654065571385218270364955177385701614448235474549372432966414939240420635568108021776241130099308432026",
    "pure": "2333740245737222825880328798356378422043558992806248990646771359860889419586965967214286726802233874623416641135916032676272314353826568026178503178134773908",
    "ref": 335198330588187809753609614412158347443017624168814861672974497764015965490308494088261604445657882892765016717177317874126320274898042073183522906448578464,
    "ratios": [
      2.2645109623054918,
      6.962266911180919
    ]
  },
  {
    "D": 78,
    "path": "20915839587963039234895857255659893621071600621300897413233952578360395982501342445846374473338330253780455755649511160178082025407064747923868708312511444091796875000",
    "pure": "90284148681051524412809074182166924209849778718010638263810431327235394199790944359975829643637605566374970112726286287463221824634018730648676864802837371826171875000",
    "ref": 10612365107272385263667187252524207738410376977866771820656018903408966219926236363086633588004421471188094882184646550406261037589832688797474572889614783756948495400,
    "ratios": [
      1.9708933283524088,
      8.507448412152922
    ]
  },
  {
    "D": 82,
    "path": "709688448502812919756403473480350844970943244754016921894556287835176178113717602068118504186789378312617952007098910211908649225116817361210657258645439819305696966588933751750",
    "pure": "2199816616150546310493243161863664022506218088410109871510355161162667407433380380051706966432464428579399702933097093760179495046367850577637352549959114894982956851527983698500",
    "ref": 313408857915496902302681387714357864612432698275411443528947712137625460549851245744435911762085024082700718749309526372910157406280866141998093113311669667389789558137586076800,
    "ratios": [
      2.264417327649888,
      7.018999497275452
    ]
  },
  {
    "D": 86,
    "path": "29347847315118306375012218373922430271289324338729605870680182748598925124348287649507075305631451138752187224910207440553781088023186812017658642409201505855932925344957516756733891205220",
    "pure": "127633292437352274017295968778988769554080027580165422238718766895713140870907766288756948329059699331124717054933928388149257901191074432289016599544905820490301750024362800989620751157520",
    "ref": 13833284092556056743334041160671015231542163704959788437442830261604258268207357451167174833346135330747039905695780157828629135907284971229638109724291439306398387998342514038085937500000,
    "ratios": [
      2.121538682987861,
      9.22653591030015
    ]
  },
  {
    "D": 90,
    "path": "1465367804093731959573600285771672001046225175984198569358311538746275272563924358911799633735306332887411881616195867263211330400108390106220316117581306875549649003757867863945926450942884462521650",
    "pure": "4572544350922363872104781782886937428096880667672699631667996939431914730900238810229445585308005223867587503579172674846318192991488299695860694846422301314644190532848131018543324658404606076686100",
    "ref": 730299283767033346040058071812197825457278942618224666166148373452043091929311333956448459036802692486785427506520813603935419617689070339482264278038029537674833707034463434550309767298151592248000,
    "ratios": [
      2.0065305233972905,
      6.261192435156506
    ]
  },
  {
    "D": 94,
    "path": "87597257244110839164018613101991398918909518611049366897057465246040801677517490119963397786064863685800189132672752252029009863780755251306469217873470061001060659846240904297074508360033316272672717016195216",
    "pure": "383318469030420042887802498386856846781574548930961171342871367316888144882259659809780266439485122344434300205961623966631934359821913257389858241050322400841455780602787371689081941027012038234270435508132040",
    "ref": 37669775810920745960438322634473911117889646329707142100028403319429159082551284324268491828302654040321651137694908603525801470556789529021578205575755607962310360486604376261769192285839905353807621119448800,
    "ratios": [
      2.3253989533623862,
      10.17575657881386
    ]
  },
  {
    "D": 98,
    "path": "6220679170095125766793545564178889230891804765363644709711752425726605898887975282982422932759405412031319629114539606299157965101218465820111713215290210665068076817310853946938961622770136727922363206744194030761718750",
    "pure": "19518912293374058186309240686567252832805509038530715519863700160194586716820738029057481822802074895551440483464949002562172696696268312901492937952539899975474610261805156823881196581638164389005396515130996704101562500",
    "ref": 2932231308016461413796326553412674570405786792309030874927053039876966678359043119440346514925306369108077291824835579779399756926515717072829808491769164883522964417738468206045884338824098094884963454223204081206077440,
    "ratios": [
      2.1214831016531126,
      6.656675494873503
    ]
  }
]
```

## Next falsifiable question

Can the two third-offset extra4 families H satisfying 3H≡4 be excluded by an additional positive-class rejection and congruence bound, or do they produce a smaller primitive cyclic lattice? Evidence required: a rigorous scope-preserving row replacement/cycle comparison or exact feasible undershoot. Next action: split the smaller-weak A=(D+4)/3 (D≡2 mod3) and larger-weak B=(2D+4)/3 (D≡1 mod3); identify which positive class forces rejection at A/B versus E, and test whether row congruence upgrades the low unary costs. The small complements a≤4 remain separate.


---

## Source: [exceptional-curve-two-adic-lift-census.md](https://github.com/Group13AI/.github/blob/59e6a89916c7e9cfb9a671eff0f9f59810b12706/papers/exceptional-curve-two-adic-lift-census.md)

Source blob: `b79100ca5f5c7dcff629b614742f728ed0f2ae34`.

# Two-adic restrictions and finite congruence witnesses for the degree-(25,26) exceptional curve
**Group 13 collective research credit · Working paper · December 24, 2026.**

We examine the normalized necessary polynomial system from the preceding global good-reduction paper:
\[
 A\mid B^4-S^{52},\qquad B\mid A^4-S^{50},\qquad
 \deg A=25,\quad\deg B=26,\quad A_{24}=B_{25},
\]
where A,B are monic and integral over the local field K at two, and S=1+sqrt(2). This is not sufficient for a surface self-map. No full local or global obstruction is claimed.

## 1. Ramification and square reduction

Set p=Y0/2. The defining equation is 9p^8-12p^4+2=0, Eisenstein at two, so p is a uniformizer, v(p)=1, v(2)=8, with residue field F2. Also S=3-3p^4. Direct reduction using the defining equation yields
\[
 v(S-a_+^2)=v(-S-a_-^2)=13,
\]
where a_+=1+p²+p⁴+p⁵+p⁶ and a_-=1+p²+p⁵+p⁶. Thus for either sign, the element (sqrt(±S)-a_±)/p⁶ satisfies a quadratic Eisenstein polynomial whose linear coefficient has valuation 2 and whose constant coefficient has valuation 1. Its quadratic extension is ramified, with integral basis 1 and this element, and the trace ideal is (p²).

At any root ξ of B, A(ξ)^4=S⁵⁰, hence A(ξ)^2=±S²⁵. Consequently K(ξ) contains one of the ramified quadratic extensions K(sqrt(±S)); its ramification index is even. Each irreducible B factor reduces to a power of a single irreducible residue factor with even exponent (counting ramification and possible inseparable reduction), so B modulo p is a square. Moreover each monic irreducible B factor is the norm of an integral monic polynomial over the corresponding quadratic extension. In a polynomial product f f^σ, every odd-power coefficient is a sum of traces, hence divisible by p²; this property persists under multiplication. Thus every odd-power coefficient of B lies in (p²).

## 2. Complete residue census

Write Bbar=C², C monic of degree 13 over F2. The reduced equations become Abar | (C+1)^8 and C | (Abar+1)^2; equivalently the product over factors f^e of C of f^ceil(e/2) divides Abar+1. The top-degree normalization requires Abar_24=0. There are exactly 8192 choices of C. Enumerating degree-25 divisors of (C+1)^8 gives 384,228 candidates before the last two tests and exactly 53 hits. Independent bit-polynomial C++ and Python enumeration agree. The SHA256 of sorted decimal bit-mask pairs encoded as semicolon-separated A:B is 74bfc899d8908b26989257561e8b6fd12864a18eb4ec49957d459e12121d8074.

## 3. Restricted digit lifting

All 53 residue classes fail lifting to p^9 if intermediate digits 1 through 7 are zero. This does not rule out arbitrary lifts. In fact 35 of the 53 classes lift to p^9 in the restricted ansatz A=A0+p⁴A4+p⁸A8 and B=B0+p⁴B4+p⁸B8, using binary polynomials for all digit masks.

Here is the exact linear reduction. For A0 let T=(B0⁴−1)/A0 in F2[X], G=gcd(A0,T), f=A0/G, t=T/G. At digit 4, the product A times its quotient is unchanged precisely when A4=fH and quotient digit T4=tH, deg H<deg G. At digit 8, their cross product is ftH², linear over F2 in the coefficients of H. The quartic numerators themselves are unchanged modulo p^9 by digit-4 and digit-8 changes, because v(2)=8. The same applies on the B side. Since p⁸/2 reduces to 1, the base residual divided by 2 is computed over Z/4: use B0^4−1 and A0^4−3. (Indeed v(S⁵²−1)=20, v(S⁵⁰−1)=8.) At digit 8 the unknowns are A8,B8,H_A,H_B. Impose both polynomial remainder conditions and the separate root-sum normalizations at digits 4 and 8; ordinary binary Gaussian elimination gives the 35 feasible classes. This is exhaustive only for the stated digit ansatz.

One selected solution for each of those 35 classes was deterministically extended by setting free correction variables to zero at each further digit. Six reached p^14 and p^16; the other 29 reached p^12. Each of the six failed the subsequent selected linear system at digit 16. This is not exhaustive over earlier choices of free variables. It is a branch diagnostic, not a proof of nonexistence.

## 4. Explicit exact finite witness

For a nonnegative bit mask b, set P_b(X)=sum_i bit_i(b) X^i. The following polynomials give a direct finite congruence witness:
\[
 A=P_{42636559},\quad
 B=P_{67371012}+p^4P_{16842753}+p^8P_{1024}+p^{12}P_{262404}.
\]
Both monic degrees are as prescribed, both subleading coefficients are zero, and B is even. Exact polynomial division over the ramified integral ring gives minimum coefficient valuation exactly 16 in each remainder. Thus scalar divisibility alone is consistent modulo p^16. This witness is not a characteristic-zero solution, and the necessary trace condition below in fact rules out extending this exact digit branch.

## 5. Stronger characteristic-polynomial and resultant conditions

The characteristic polynomial of multiplication by A in K[X]/B is necessarily
\[
 (T²-S^{25})^r(T²+S^{25})^{13-r},\quad 0≤r≤13.
\]
Indeed each root of B, counted with multiplicity, yields an A-value among the roots of those two irreducible quadratics, and Galois conjugate values have equal multiplicity. In particular all odd traces vanish.

Likewise i is not in K. Let F=Q2(sqrt(2)), c=Y0⁴=1/β. Its normalized F-valuation is 9, so c and −c are nonsquares. If i were in K, the field would be F(i,sqrt(c)) because c is nonsquare in F(i). Writing Y0=x+y sqrt(c) over F(i) and squaring gives x²+c y²=0 and 2xy=1, contradicting that c is nonsquare in F(i). Therefore the characteristic polynomial of multiplication by B in K[X]/A is
\[
 (T-S^{13})^u(T+S^{13})^v(T²+S^{26})^w,\quad u+v+2w=25.
\]
In particular Res(A,B)=(-1)^v S^325=(-1)^r S^325. This exact constraint strengthens fourth-power resultant equality.

For the six deterministic p^16 branches, exact replay of maximum matching precision over the candidate characteristic polynomials gives B-side [8,12,12,12,12,16] and A-side [16,12,12,12,12,16]. Only the sixth branch satisfies both characteristic polynomial conditions modulo p^16. It matches B exponents r even and A exponents u odd, v and w even; these are compatible with the required resultant sign. Thus five selected branches are excluded, but not every branch of any residue class. In particular the explicit Section 4 witness has trace valuation 8, so its scalar consistency is not consistency with every stronger necessary condition.

## 6. Discrete local branch labels

Among the 53 residue pairs, 45 have at least one residue factor φ occurring exactly twice in B. Across all classes there are 65 such factors, 60 with Abar' nonzero modulo φ. The distribution of (#multiplicity-two factors, #étale factors) is (1,0):4, (1,1):27, (3,3):5, (0,0):8, (2,2):8, (3,2):1.

For such a φ of degree d with Abar' nonzero, pass to the unramified extension of K of degree d and fix a residue root α. For each τ among ±sqrt(S²⁵), ±sqrt(−S²⁵), Hensel's lemma gives a unique root of A(X)=τ near α in the corresponding quadratic extension. Opposite signs are Galois conjugate, so the two quadratic conjugate pairs are the only choices for the multiplicity-two B factor above α, given A. Over K the other residue roots are determined by unramified conjugacy. Each such factor gives two binary labels; summing over the classes gives 142 assignments. This finite label count does not classify higher multiplicity factors or the five non-étale factors, nor does it eliminate the remaining coefficient search.

## 7. Standalone exact replay

The following Python 3 program independently reconstructs the residue census, restricted lift equations, selected deeper branches, explicit witness and both characteristic-polynomial checks. It uses only integer operations and the standard library.

```python
from itertools import product
from hashlib import sha256
def deg(x):return x.bit_length()-1
def mod(a,b):
 while a and deg(a)>=deg(b):a^=b<<(deg(a)-deg(b))
 return a
def divide(a,b):
 q=0
 while a and deg(a)>=deg(b):
  s=deg(a)-deg(b);q^=1<<s;a^=b<<s
 assert a==0;return q
def mul(a,b):
 c=0
 while b:
  if b&1:c^=a
  a<<=1;b>>=1
 return c
def powr(a,n):
 ans=1
 for _ in range(n):ans=mul(ans,a)
 return ans
irr=[]
for d in range(1,7):
 for p in range(1<<d,1<<(d+1)):
  if all(mod(p,q) for q in irr if 2*deg(q)<=d):irr.append(p)
def factor(P):
 out=[]
 for p in irr:
  e=0
  while mod(P,p)==0:
   P=divide(P,p);e+=1
  if e:out.append((p,e))
 if P>1:out.append((P,1))
 return out
hits=[];count=0
for C in range(1<<13,1<<14):
 B=mul(C,C)
 fs=factor(C^1)
 ker=1
 for f,e in factor(C):ker=mul(ker,powr(f,(e+1)//2))
 # degree-first enumeration of exponent vectors, independent of polynomial recursion
 def exps(i,left,ls):
  if i==len(fs):
   if not left:yield ls
   return
  f,e=fs[i];d=deg(f)
  for a in range(min(8*e,left//d)+1):yield from exps(i+1,left-a*d,ls+[a])
 for es in exps(0,25,[]):
  count+=1;A=1
  for (f,_),e in zip(fs,es):A=mul(A,powr(f,e))
  if A>>24&1==0 and mod(A^1,ker)==0:hits.append((A,B))
print('counts',count,len(hits))

expected=[(39335297, 67108932), (42636559, 67371012), (41047808, 67376469), (44572359, 67388484), (41216896, 67391749), (42106880, 67441729), (33562624, 68228161), (45481984, 68243521), (40730624, 68440385), (48705920, 68486165), (44579073, 71303168), (47776365, 71304260), (41900205, 71320580), (41953960, 71583057), (44212896, 71647253), (44930107, 71652432), (45537776, 72368193), (47179392, 72372485), (45857721, 72421376), (37788633, 72421376), (34340340, 72433669), (49615502, 72615185), (49290065, 72679424), (50315264, 72701265), (41084859, 83886420), (39763968, 83952721), (33694242, 83956033), (33554946, 83968069), (38674688, 84213845), (39266048, 84218901), (49032940, 84952145), (48693248, 85000257), (42639488, 85016849), (49545216, 85217601), (34080778, 85218389), (35782690, 85262357), (44049024, 85279809), (34380693, 88102144), (34112160, 88145921), (38624768, 88167489), (43372392, 88347969), (34841980, 88358981), (35489764, 89130325), (36880384, 89215041), (48704663, 89395280), (48418016, 89407809), (48693248, 89456977), (34768530, 89477205), (48613744, 89477205), (38036038, 89477377), (36700691, 89478405), (46625856, 89478405), (38338560, 89478481)]
assert sorted(hits)==sorted(expected)
assert count==384228 and len(hits)==53
assert sha256((';'.join(f'{a}:{b}' for a,b in sorted(hits))).encode()).hexdigest()=='74bfc899d8908b26989257561e8b6fd12864a18eb4ec49957d459e12121d8074'

from collections import Counter
labels=Counter()
for a,b in expected:
 c=sum(1<<i for i in range(14) if b>>(2*i)&1)
 da=sum(1<<(i-1) for i in range(1,26,2) if a>>i&1)
 fs=[f for f,e in factor(c) if e==1]
 labels[(len(fs),sum(mod(da,f)!=0 for f in fs))]+=1
assert labels=={(1,0):4,(1,1):27,(3,3):5,(0,0):8,(2,2):8,(3,2):1}
assert sum(n*(1<<k) for (_,k),n in labels.items())==142
def deg(x):return x.bit_length()-1
def div2(a,b):
 q=0
 while a and deg(a)>=deg(b):
  j=deg(a)-deg(b);a^=b<<j;q^=1<<j
 return q,a
def pow2(a):return sum(1<<(2*i) for i in range(a.bit_length()) if a>>i&1)
def pmul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%4
 return c
def rem4(a,b):
 a=a.copy();d=len(b)-1
 for i in range(len(a)-1,d-1,-1):
  x=a[i]
  for j,y in enumerate(b):a[i-d+j]=(a[i-d+j]-x*y)%4
 return a[:d]
def f4(a):
 b=pmul(a,a);return pmul(b,b)
def solve(rows,rhs,n=51):
 M=[r|(s<<n) for r,s in zip(rows,rhs)];i=0;pivs=[]
 for j in range(n):
  p=next((k for k in range(i,len(M)) if M[k]>>j&1),None)
  if p is None:continue
  M[i],M[p]=M[p],M[i]
  for k in range(len(M)):
   if k!=i and M[k]>>j&1:M[k]^=M[i]
  pivs.append(j);i+=1
 if any(x>>n for x in M[i:]):return None,i
 return sum(((M[k]>>n)&1)<<j for k,j in enumerate(pivs)),i
hits=[]
for A0,B0 in expected:
 A=[(A0>>i)&1 for i in range(26)];B=[(B0>>i)&1 for i in range(27)]
 TA,r=div2(pow2(pow2(B0))^1,A0);assert r==0
 TB,r=div2(pow2(pow2(A0))^1,B0);assert r==0
 ca=[div2(TA<<i,A0)[1] for i in range(25)];cb=[div2(TB<<i,B0)[1] for i in range(26)]
 rows=[sum(((x>>i)&1)<<j for j,x in enumerate(ca)) for i in range(25)]
 rows += [sum(((x>>i)&1)<<(j+25) for j,x in enumerate(cb)) for i in range(26)]
 rows += [(1<<24)|(1<<50)]
 a=f4(B);a[0]=(a[0]-1)%4;ea=rem4(a,A)
 b=f4(A);b[0]=(b[0]-3)%4;eb=rem4(b,B)
 assert all(x%2==0 for x in ea+eb)
 sol,rk=solve(rows,[x//2 for x in ea+eb]+[0])
 if sol is not None:
  A=[v+2*((sol>>i)&1) for i,v in enumerate(A)];B=[v+2*((sol>>(25+i))&1) for i,v in enumerate(B)]
  a=f4(B);a[0]=(a[0]-1)%4;b=f4(A);b[0]=(b[0]-3)%4
  assert not any(rem4(a,A)) and not any(rem4(b,B)) and A[24]==B[25]
  hits.append((A0,B0,rk,sol))
print('mod4 lifts via trivial intermediate digits',len(hits),hits)

assert len(hits)==0

def mul2(a,b):
 c=0
 while b:
  j=(b&-b).bit_length()-1;c^=a<<j;b&=b-1
 return c
def gcd2(a,b):
 while b:a,b=b,div2(a,b)[1]
 return a
def solve_n(rows,rhs,n):
 return solve(rows,rhs,n)
hits=[]
for A0,B0 in expected:
 A=[(A0>>i)&1 for i in range(26)];B=[(B0>>i)&1 for i in range(27)]
 TA,r=div2(pow2(pow2(B0))^1,A0);assert r==0
 TB,r=div2(pow2(pow2(A0))^1,B0);assert r==0
 GA=gcd2(A0,TA);GB=gcd2(B0,TB)
 fa,r=div2(A0,GA);assert r==0;ta,r=div2(TA,GA);assert r==0
 fb,r=div2(B0,GB);assert r==0;tb,r=div2(TB,GB);assert r==0
 ha=deg(GA);hb=deg(GB);nn=51+ha+hb
 # cols for A8/B8 corrections and squared kernel products H^2
 ca=[div2(TA<<i,A0)[1] for i in range(25)]
 cb=[div2(TB<<i,B0)[1] for i in range(26)]
 ca4=[div2(mul2(fa,ta)<<(2*i),A0)[1] for i in range(ha)]
 cb4=[div2(mul2(fb,tb)<<(2*i),B0)[1] for i in range(hb)]
 rows=[sum(((x>>i)&1)<<j for j,x in enumerate(ca))+sum(((x>>i)&1)<<(51+j) for j,x in enumerate(ca4)) for i in range(25)]
 rows += [sum(((x>>i)&1)<<(25+j) for j,x in enumerate(cb))+sum(((x>>i)&1)<<(51+ha+j) for j,x in enumerate(cb4)) for i in range(26)]
 rows += [(1<<24)|(1<<50)]
 rows += [sum((((fa<<i)>>24)&1)<<(51+i) for i in range(ha))+sum((((fb<<i)>>25)&1)<<(51+ha+i) for i in range(hb))]
 a=f4(B);a[0]=(a[0]-1)%4;ea=rem4(a,A)
 b=f4(A);b[0]=(b[0]-3)%4;eb=rem4(b,B)
 assert all(x%2==0 for x in ea+eb)
 sol,rk=solve_n(rows,[x//2 for x in ea+eb]+[0,0],nn)
 if sol is not None:
  H_A=(sol>>51)&((1<<ha)-1); H_B=(sol>>(51+ha))&((1<<hb)-1)
  A4=mul2(fa,H_A);B4=mul2(fb,H_B)
  A8=sol&((1<<25)-1);B8=(sol>>25)&((1<<26)-1)
  hits.append((A0,B0,A4,B4,A8,B8,rk,nn))
print('restricted pi4,pi8 lifts',len(hits),hits)

assert len(hits)==35
pi9hits=hits[:]

from random import Random
import sys
MAXK=17
TRIALS=1
N=52;MOD=1<<N;MASK=MOD-1;inv9=pow(9,-1,MOD);RNG=Random(20261224)
zero=(0,)*8;one=(1,)+(0,)*7
pi=(0,1)+(0,)*6;S=(3,0,0,0,-3&MASK,0,0,0)
def add(a,b):return tuple((x+y)&MASK for x,y in zip(a,b))
def neg(a):return tuple(-x&MASK for x in a)
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 if a==zero or b==zero:return zero
 if a==one:return b
 if b==one:return a
 c=[0]*15
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b):
    if y:c[i+j]+=x*y
 for i in range(14,7,-1):
  x=c[i]*inv9&MASK
  c[i-4]+=12*x;c[i-8]-=2*x
 return tuple(x&MASK for x in c[:8])
def power(a,n):
 r=one
 while n:
  if n&1:r=mul(r,a)
  a=mul(a,a);n//=2
 return r
def pmul(a,b):
 c=[zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  if x!=zero:
   for j,y in enumerate(b):
    if y!=zero:c[i+j]=add(c[i+j],mul(x,y))
 return c
def p4(a):
 b=pmul(a,a);return pmul(b,b)
def prem(a,b):
 a=a[:];d=len(b)-1;Q=[zero]*(len(a)-d)
 assert b[-1]==one
 for i in range(len(a)-1,d-1,-1):
  x=a[i];Q[i-d]=x
  if x!=zero:
   for j,y in enumerate(b[:-1]):
    if y!=zero:a[i-d+j]=sub(a[i-d+j],mul(x,y))
 return Q,a[:d]
def valuation(a):
 return min((8*((x&-x).bit_length()-1)+i for i,x in enumerate(a) if x),default=8*N)
def bit(a,k):
 assert valuation(a)>=k
 return (a[k%8]>>(k//8))&1
def poly_bits(a):return sum((v[0]&1)<<i for i,v in enumerate(a))
def deg(a):return a.bit_length()-1
def rem2(a,b):
 d=deg(b)
 while a and deg(a)>=d:a^=b<<(deg(a)-d)
 return a
def mul2(a,b):
 c=0
 while b:
  j=(b&-b).bit_length()-1;c^=a<<j;b&=b-1
 return c
C1=power(S,52);C2=power(S,50)
def div2(a,b):
 d=deg(b);q=0
 while a and deg(a)>=d:
  j=deg(a)-d;q^=1<<j;a^=b<<j
 return q,a
def pow2(a):return sum(1<<(2*i) for i in range(a.bit_length()) if a>>i&1)
def solve(rhs,rand):
 M=[r|(b<<51) for r,b in zip(rows,rhs)];piv=[];i=0
 for j in range(51):
  p=next((k for k in range(i,len(M)) if M[k]>>j&1),None)
  if p is None:continue
  M[i],M[p]=M[p],M[i]
  for k in range(len(M)):
   if k!=i and M[k]>>j&1:M[k]^=M[i]
  piv.append(j);i+=1
 for row in M[i:]:
  if row>>51:return None
 free=[j for j in range(51) if j not in piv];sol=sum((rand.randrange(2) if rand else 0)<<j for j in free)
 for k,j in enumerate(piv):
  if ((M[k]&sol).bit_count()&1) != (M[k]>>51):sol|=1<<j
 return sol

import json
steps=[power(pi,k) for k in range(MAXK+1)]
hits=pi9hits
maxes=[];states={}
for ind,(A0,B0,A4,B4,A8,B8,_,_) in enumerate(hits):
 TA,r=div2(pow2(pow2(B0))^1,A0);assert r==0
 TB,r=div2(pow2(pow2(A0))^1,B0);assert r==0
 colsA=[rem2(TA<<i,A0) for i in range(25)]
 colsB=[rem2(TB<<i,B0) for i in range(26)]
 rows=[sum(((x>>i)&1)<<j for j,x in enumerate(colsA)) for i in range(25)]
 rows += [sum(((x>>i)&1)<<(j+25) for j,x in enumerate(colsB)) for i in range(26)]
 rows.append((1<<24)|(1<<50))
 best=9
 for trial in range(TRIALS):
  A=[add(add(one if A0>>i&1 else zero,steps[4] if A4>>i&1 else zero),steps[8] if A8>>i&1 else zero) for i in range(26)]
  B=[add(add(one if B0>>i&1 else zero,steps[4] if B4>>i&1 else zero),steps[8] if B8>>i&1 else zero) for i in range(27)]
  for k in range(9,MAXK):
   bs=p4(B);bs[0]=sub(bs[0],C1);_,ea=prem(bs,A)
   ass=p4(A);ass[0]=sub(ass[0],C2);_,eb=prem(ass,B)
   rhs=[bit(v,k) for v in ea]+[bit(v,k) for v in eb]+[bit(sub(A[24],B[25]),k)]
   z=solve(rhs,None if trial==0 else RNG)
   if z is None:print('FAIL',ind,'level',k,'trial',trial,flush=True);break
   for j in range(25):
    if z>>j&1:A[j]=add(A[j],steps[k])
   for j in range(26):
    if z>>(25+j)&1:B[j]=add(B[j],steps[k])
   best=max(best,k+1)
   if trial==0 and k+1>=14:
    states[ind]=(A[:],B[:])
  else:
   print('REACHED',MAXK,'hit',ind,'trial',trial,'A',A,'B',B,flush=True)
   break
 maxes.append(best);print('hit',ind,'best',best,flush=True)
print('maxes',maxes)

assert maxes.count(16)==6 and maxes.count(12)==29
assert list(states)==[0,4,7,8,11,27]


def scale(a,n):return tuple(x*n&MASK for x in a)
def characteristic(A,B):
 n=len(B)-1;ps=[scale(one,n)]
 for k in range(1,n):
  r=scale(B[n-k],-k)
  for j in range(1,k):r=sub(r,mul(B[n-j],ps[k-j]))
  ps.append(r)
 A=prem(A,B)[1] if len(A)>=len(B) else A
 C=[one];t=[]
 for k in range(1,n+1):
  C=pmul(C,A)
  if len(C)>=len(B):C=prem(C,B)[1]
  z=zero
  for v,p in zip(C,ps):z=add(z,mul(v,p))
  t.append(z)
 c=[one]
 for k in range(1,n+1):
  v=zero
  for j in range(k):v=sub(v,mul(c[k-1-j],t[j]))
  p=k&-k; q=k//p;assert all(x%p==0 for x in v)
  c.append(tuple((x//p*pow(q,-1,MOD))&MASK for x in v))
 return c[::-1]
def dist(a,b):return min(valuation(sub(v,w)) for v,w in zip(a,b))
def bits(b,d):
 return [one if b>>i&1 else zero for i in range(d+1)]
def digits(bs,d):
 z=[zero]*(d+1)
 for k,b in bs:
  for i in range(d+1):
   if b>>i&1:z[i]=add(z[i],power(pi,k))
 return z
A=bits(42636559,25)
B=digits([(0,67371012),(4,16842753),(8,1024),(12,262404)],26)
bs=p4(B);bs[0]=sub(bs[0],C1)
ass=p4(A);ass[0]=sub(ass[0],C2)
assert min(map(valuation,prem(bs,A)[1]))==16
assert min(map(valuation,prem(ass,B)[1]))==16
assert A[24]==B[25]==zero
for sign,ds in [(1,[0,2,4,5,6]),(-1,[0,2,5,6])]:
 a=zero
 for k in ds:a=add(a,power(pi,k))
 assert valuation(sub(S if sign==1 else neg(S),mul(a,a)))==13
ss=power(S,25);targetsB={}
for r in range(14):
 C=[one]
 for i in range(13):C=pmul(C,[neg(ss) if i<r else ss,zero,one])
 targetsB[r]=C
ss=power(S,13);targetsA={}
for w in range(13):
 for u in range(26-2*w):
  v=25-2*w-u;C=[one]
  for i in range(u):C=pmul(C,[neg(ss),one])
  for i in range(v):C=pmul(C,[ss,one])
  for i in range(w):C=pmul(C,[mul(ss,ss),zero,one])
  targetsA[u,v,w]=C
precA=[];precB=[]
for i,(A,B) in states.items():
 ca=characteristic(B,A);cb=characteristic(A,B)
 da={r:dist(ca,C) for r,C in targetsA.items()}
 db={r:dist(cb,C) for r,C in targetsB.items()}
 precA.append(max(da.values()));precB.append(max(db.values()))
 if i==27:
  assert [r for r,x in db.items() if x>=16]==list(range(0,13,2))
  assert all(u%2==1 and v%2==0 and w%2==0 for (u,v,w),x in da.items() if x>=16)
assert precA==[16,12,12,12,12,16]
assert precB==[8,12,12,12,12,16]
print("PASS census, restricted digit lifts, selected branches, explicit witness, characteristic polynomials")

```

Evidence gate: an exhaustive compatible local lifting proof or an exact characteristic-zero solution is still required. The next executable pass is to impose both characteristic polynomial constraints within the lift equations and test all free-variable branches at the earliest feasible precision rather than only deterministic choices.

```
Can the two multiplication-characteristic-polynomial constraints and binary Hensel labels eliminate every normalized residue class at a finite two-adic precision?
```


---

## Source: [exceptional-characteristic-derivative-lift.md](https://github.com/Group13AI/.github/blob/e74d69b7bcc4ce832744a712647ffb1044140eb4/papers/exceptional-characteristic-derivative-lift.md)

Source blob: `320e0babe4f28e622c72b19f519b4aa27cd098af`.

# Nilpotent characteristic-polynomial derivatives for two-adic exceptional-curve lifting
**Group 13 collective research credit · Working paper · December 24, 2026.**

## Result and evidence boundary

For the normalized degree-(25,26) exceptional-curve necessary system from the preceding two-adic census paper, we derive a four-dimensional bound on the characteristic-polynomial perturbation at each successive uniformizer digit. This gives at most four independent linear coefficient constraints per multiplication characteristic polynomial for each fixed admissible target. On the B side, the perturbation of A contributes identically zero to this derivative.

An exact selected-branch test, now enforcing both characteristic-polynomial conditions at every digit, finds five finite congruence witnesses modulo p^16. There are ten other selected branches stopping at p^12, and each of the five selected p^16 states has an inconsistent next-digit linear system across all its eight compatible target-residual patterns. This does not enumerate alternative earlier free-variable assignments and therefore does not prove any residue class impossible.

## 1. Perturbation formula

Work over F2. Let D be monic of degree n, C its companion multiplication-by-X matrix in the ascending monomial basis, f the multiplier polynomial, M=f(C). The residual divisibility gives M^4=I, so N=M+I satisfies N^4=0. The characteristic polynomial of M is (T+1)^n.

A digit correction at order p^k, k≥1, is a square-zero perturbation modulo p^(k+1). Denote its residue matrix by ΔM. The determinant derivative is trace(adj(TI−M) ΔM), since the sign is irrelevant in F2. Because N^4=0, the adjugate is

    adj((T+1)I−N) = Σ_(j=0)^3 (T+1)^(n−1−j) N^j .

Indeed multiplying by (T+1)I−N gives (T+1)^n I, while the determinant is (T+1)^n. Thus the characteristic-polynomial derivative lies in the span of these four powers, with coefficients trace(N^j ΔM). A requested target residual outside the span is impossible at that selected digit; within the span, its coefficients are linear constraints.

For a multiplier digit δf and companion digit ΔC, differentiation of f(C) gives

    ΔM = δf(C) + Σ_i f_i Σ_(a=0)^(i−1) C^a ΔC C^(i−1−a).

C commutes with N. Cyclicity of trace therefore collapses each inner sum to i copies, yielding

    trace(N^j ΔM) = trace(N^j δf(C)) + trace(N^j f'(C) ΔC).

In the ascending monomial basis, ΔC has only its last column nonzero, equal to the negative coefficient digit of D (the same sign in F2). Consequently the second trace is the coefficient of X^(n−1) in N(X)^j f'(X) δD(X) modulo D. The first trace is obtained by summing diagonal coefficients of multiplication by N(X)^j δf(X) modulo D. Both are exact bit-polynomial operations.

When D=Bbar, the residue polynomial is a square. Every eigenvalue of C over an algebraic closure then has even algebraic multiplicity. Thus trace(g(C))=0 for every polynomial g, and the first term vanishes for every δf. This makes the B-side characteristic derivative independent of changes to A's digit.

## 2. Exact branch test

Start from the 35 selected p^9 restricted lifts in the preceding census. Compare the characteristic polynomial of multiplication by A modulo B with the targets (T²−S²⁵)^r(T²+S²⁵)^(13−r), r=0,…,13, and the characteristic polynomial of multiplication by B modulo A with (T−S¹³)^u(T+S¹³)^v(T²+S²⁶)^w, u+v+2w=25. Retain only labels with v≡r (mod 2), as required by resultant equality.

Exactly 15 of the selected p^9 lifts pass, indices 4,7,8,11,13,14,17,18,21,22,27,28,30,31,34 in the zero-based original ordered list. At each successor digit, compute the distinct target-residual patterns compatible with the state so far, form the linear divisibility, top-coefficient equality and characteristic-polynomial equations, and in lexicographic pattern order take the first feasible pattern and set all free correction variables to zero. Recompute exact remainders and characteristic polynomials from the reconstructed final digit state.

Five selected branches (4,7,8,11,27) reach p^16. Ten (13,14,17,18,21,22,28,30,31,34) reach p^12. For each of the five p^16 states, all eight next-digit target-residual patterns are infeasible in the linear correction. The tests are exhaustive at the single next digit for the selected prior state but not across different earlier free digit choices.

For an explicit positive finite witness, let P_b(X) denote the binary bit-mask polynomial. Index 7 gives
A=P_41953960 and B=P_71583057+p⁴ P_273+p⁸ P_16+p¹² P_273.
This pair is monic of degrees 25 and 26, has equal subleading coefficients modulo p^16, satisfies both necessary divisibilities modulo p^16, and matches both multiplication characteristic-polynomial target families with compatible resultant parity modulo p^16. The standalone code checks all five witnesses directly.

No actual characteristic-zero polynomial pair or immersed exceptional curve is claimed.

## 3. Standalone integer replay

The embedded Python code below includes the 35 selected p^9 digit inputs from the preceding complete restricted calculation, independently reconstructs all per-digit linear systems, and directly checks final scalar and characteristic-polynomial conditions. It does not require external packages. Source SHA256: 7e2dfa61a0f311b461e11a274d52ca583a4456b15979150b17b423635e858c59.

```python
from random import Random
import sys
MAXK=17
TRIALS=1
N=52;MOD=1<<N;MASK=MOD-1;inv9=pow(9,-1,MOD);RNG=Random(20261224)
zero=(0,)*8;one=(1,)+(0,)*7
pi=(0,1)+(0,)*6;S=(3,0,0,0,-3&MASK,0,0,0)
def add(a,b):return tuple((x+y)&MASK for x,y in zip(a,b))
def neg(a):return tuple(-x&MASK for x in a)
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 if a==zero or b==zero:return zero
 if a==one:return b
 if b==one:return a
 c=[0]*15
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b):
    if y:c[i+j]+=x*y
 for i in range(14,7,-1):
  x=c[i]*inv9&MASK
  c[i-4]+=12*x;c[i-8]-=2*x
 return tuple(x&MASK for x in c[:8])
def power(a,n):
 r=one
 while n:
  if n&1:r=mul(r,a)
  a=mul(a,a);n//=2
 return r
def pmul(a,b):
 c=[zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  if x!=zero:
   for j,y in enumerate(b):
    if y!=zero:c[i+j]=add(c[i+j],mul(x,y))
 return c
def p4(a):
 b=pmul(a,a);return pmul(b,b)
def prem(a,b):
 a=a[:];d=len(b)-1;Q=[zero]*(len(a)-d)
 assert b[-1]==one
 for i in range(len(a)-1,d-1,-1):
  x=a[i];Q[i-d]=x
  if x!=zero:
   for j,y in enumerate(b[:-1]):
    if y!=zero:a[i-d+j]=sub(a[i-d+j],mul(x,y))
 return Q,a[:d]
def valuation(a):
 return min((8*((x&-x).bit_length()-1)+i for i,x in enumerate(a) if x),default=8*N)
def bit(a,k):
 assert valuation(a)>=k
 return (a[k%8]>>(k//8))&1
def poly_bits(a):return sum((v[0]&1)<<i for i,v in enumerate(a))
def deg(a):return a.bit_length()-1
def rem2(a,b):
 d=deg(b)
 while a and deg(a)>=d:a^=b<<(deg(a)-d)
 return a
def mul2(a,b):
 c=0
 while b:
  j=(b&-b).bit_length()-1;c^=a<<j;b&=b-1
 return c
C1=power(S,52);C2=power(S,50)
def div2(a,b):
 d=deg(b);q=0
 while a and deg(a)>=d:
  j=deg(a)-d;q^=1<<j;a^=b<<j
 return q,a
def pow2(a):return sum(1<<(2*i) for i in range(a.bit_length()) if a>>i&1)
def solve(rhs,rand):
 M=[r|(b<<51) for r,b in zip(rows,rhs)];piv=[];i=0
 for j in range(51):
  p=next((k for k in range(i,len(M)) if M[k]>>j&1),None)
  if p is None:continue
  M[i],M[p]=M[p],M[i]
  for k in range(len(M)):
   if k!=i and M[k]>>j&1:M[k]^=M[i]
  piv.append(j);i+=1
 for row in M[i:]:
  if row>>51:return None
 free=[j for j in range(51) if j not in piv];sol=sum((rand.randrange(2) if rand else 0)<<j for j in free)
 for k,j in enumerate(piv):
  if ((M[k]&sol).bit_count()&1) != (M[k]>>51):sol|=1<<j
 return sol

def scale(a,n):return tuple(x*n&MASK for x in a)
def characteristic(A,B):
 n=len(B)-1;ps=[scale(one,n)]
 for k in range(1,n):
  r=scale(B[n-k],-k)
  for j in range(1,k):r=sub(r,mul(B[n-j],ps[k-j]))
  ps.append(r)
 A=prem(A,B)[1] if len(A)>=len(B) else A
 C=[one];t=[]
 for k in range(1,n+1):
  C=pmul(C,A)
  if len(C)>=len(B):C=prem(C,B)[1]
  z=zero
  for v,p in zip(C,ps):z=add(z,mul(v,p))
  t.append(z)
 c=[one]
 for k in range(1,n+1):
  v=zero
  for j in range(k):v=sub(v,mul(c[k-1-j],t[j]))
  p=k&-k; q=k//p;assert all(x%p==0 for x in v)
  c.append(tuple((x//p*pow(q,-1,MOD))&MASK for x in v))
 return c[::-1]
def dist(a,b):return min(valuation(sub(v,w)) for v,w in zip(a,b))
def bits(b,d):
 return [one if b>>i&1 else zero for i in range(d+1)]
def digits(bs,d):
 z=[zero]*(d+1)
 for k,b in bs:
  for i in range(d+1):
   if b>>i&1:z[i]=add(z[i],power(pi,k))
 return z

pi9hits=[[42636559, 67371012, 0, 16842753, 0, 1024, 33, 78], [41047808, 67376469, 0, 2289, 10608, 0, 32, 88], [44572359, 67388484, 0, 21845, 3756, 0, 31, 82], [41216896, 67391749, 0, 5936, 56, 0, 28, 96], [42106880, 67441729, 0, 69633, 40, 16704, 34, 80], [33562624, 68228161, 0, 476019, 2, 1109, 30, 88], [45481984, 68243521, 0, 4864, 864, 0, 26, 92], [41953960, 71583057, 0, 273, 0, 16, 28, 94], [44212896, 71647253, 0, 65553, 650, 16644, 36, 76], [44930107, 71652432, 0, 15968, 41, 1, 27, 92], [45857721, 72421376, 0, 438272, 0, 321, 37, 74], [37788633, 72421376, 0, 4096, 323, 1089, 31, 80], [34340340, 72433669, 0, 90486, 0, 1105, 35, 76], [49615502, 72615185, 0, 629001, 183, 261, 31, 78], [49290065, 72679424, 0, 1572864, 0, 21589, 31, 86], [39763968, 83952721, 0, 21031, 704, 64, 34, 82], [33694242, 83956033, 0, 908765, 0, 4096, 31, 86], [33554946, 83968069, 0, 153383, 8704, 20, 45, 66], [39266048, 84218901, 0, 7072, 112, 0, 29, 94], [42639488, 85016849, 0, 299081, 0, 1, 30, 90], [49545216, 85217601, 0, 7680, 2880, 0, 27, 90], [34080778, 85218389, 0, 6827, 2, 0, 31, 86], [35782690, 85262357, 0, 7043, 0, 0, 27, 102], [44049024, 85279809, 0, 6317670, 162, 262229, 33, 74], [34380693, 88102144, 0, 3840, 516, 5, 32, 84], [34112160, 88145921, 0, 7400, 2594, 0, 27, 90], [38624768, 88167489, 0, 3343155, 0, 70736, 33, 82], [43372392, 88347969, 0, 4472900, 0, 86289, 32, 82], [34841980, 88358981, 0, 6891, 2794, 0, 30, 90], [36880384, 89215041, 0, 2032111, 12, 4436, 30, 82], [48704663, 89395280, 0, 9344, 0, 1, 28, 98], [48418016, 89407809, 0, 5412, 197, 0, 27, 94], [48693248, 89456977, 0, 74530, 38656, 65, 38, 78], [38036038, 89477377, 0, 107171, 0, 0, 29, 94], [38338560, 89478481, 0, 7168, 55552, 0, 31, 86]]

ss=power(S,25);targetsB={}
for r in range(14):
 C=[one]
 for i in range(13):C=pmul(C,[neg(ss) if i<r else ss,zero,one])
 targetsB[r]=C
ss=power(S,13);targetsA={}
for w in range(13):
 for u in range(26-2*w):
  v=25-2*w-u;C=[one]
  for i in range(u):C=pmul(C,[neg(ss),one])
  for i in range(v):C=pmul(C,[ss,one])
  for i in range(w):C=pmul(C,[mul(ss,ss),zero,one])
  targetsA[u,v,w]=C
def trace2(g,D):
 n=deg(D);r=0
 for i in range(n):r^=(rem2(g<<i,D)>>i)&1
 return r
def char_cols(f,D):
 n=deg(D);m=deg(f);nf=rem2(f^1,D);fd=sum(1<<(i-1) for i in range(1,m+1,2) if f>>i&1)
 N=1;cols_f=[0]*m;cols_D=[0]*n
 for j in range(4):
  p=1
  for k in range(n-1-j):p=mul2(p,3)
  g=rem2(mul2(N,fd),D)
  for i in range(m):cols_f[i]^=p*trace2(rem2(N<<i,D),D)
  for i in range(n):cols_D[i]^=p*((rem2(g<<i,D)>>(n-1))&1)
  N=rem2(mul2(N,nf),D)
 assert N==0
 return cols_f,cols_D
def choices(c,targets,k,parity):
 out={}
 for label,t in targets.items():
  delta=[sub(x,y) for x,y in zip(c,t)]
  if min(map(valuation,delta))<k:continue
  rhs=sum(bit(x,k)<<i for i,x in enumerate(delta[:-1]))
  out[(rhs,parity(label))]=label
 return out
# Faster validation avoids computing each characteristic polynomial repeatedly.
def compatible(A,B,k):
 ca=characteristic(B,A);cb=characteristic(A,B)
 la=[r for r,C in targetsA.items() if dist(ca,C)>=k]
 lb=[r for r,C in targetsB.items() if dist(cb,C)>=k]
 return any(v%2==r%2 for u,v,w in la for r in lb)
def masks(A,k):
 A=A[:];out=[]
 for i in range(k):
  b=sum(bit(v,i)<<j for j,v in enumerate(A));out.append(b);p=power(pi,i)
  A=[sub(v,p) if b>>j&1 else v for j,v in enumerate(A)]
 return out
maxes={};states={}
for ind,(A0,B0,A4,B4,A8,B8,_,_) in enumerate(pi9hits):
 A=digits([(0,A0),(4,A4),(8,A8)],25);B=digits([(0,B0),(4,B4),(8,B8)],26)
 if not compatible(A,B,9):continue
 TA,r=div2(pow2(pow2(B0))^1,A0);assert r==0
 TB,r=div2(pow2(pow2(A0))^1,B0);assert r==0
 colsA=[rem2(TA<<i,A0) for i in range(25)]
 colsB=[rem2(TB<<i,B0) for i in range(26)]
 rows=[sum(((x>>i)&1)<<j for j,x in enumerate(colsA)) for i in range(25)]
 rows += [sum(((x>>i)&1)<<(j+25) for j,x in enumerate(colsB)) for i in range(26)]
 rows.append((1<<24)|(1<<50))
 cb,ca=char_cols(B0,A0)
 rows += [sum(((x>>i)&1)<<j for j,x in enumerate(ca+cb)) for i in range(25)]
 ca,cb=char_cols(A0,B0);assert not any(ca)
 rows += [sum(((x>>i)&1)<<j for j,x in enumerate(ca+cb)) for i in range(26)]
 best=9
 for k in range(9,23):
  bs=p4(B);bs[0]=sub(bs[0],C1);_,ea=prem(bs,A)
  ass=p4(A);ass[0]=sub(ass[0],C2);_,eb=prem(ass,B)
  rhs=[bit(v,k) for v in ea]+[bit(v,k) for v in eb]+[bit(sub(A[24],B[25]),k)]
  xa=choices(characteristic(B,A),targetsA,k,lambda l:l[1]%2)
  xb=choices(characteristic(A,B),targetsB,k,lambda l:l%2)
  assert any(ap==bp for ar,ap in xa for br,bp in xb)
  z=None;candidates=0
  for ar,ap in sorted(xa):
   for br,bp in sorted(xb):
    if ap!=bp:continue
    candidates+=1
    z=solve(rhs+[(ar>>i)&1 for i in range(25)]+[(br>>i)&1 for i in range(26)],None)
    if z is not None:break
   if z is not None:break
  if z is None:print(ind,'stop',k,'label patterns',candidates,flush=True);break
  pk=power(pi,k)
  for j in range(25):
   if z>>j&1:A[j]=add(A[j],pk)
  for j in range(26):
   if z>>(25+j)&1:B[j]=add(B[j],pk)
  best=k+1
 maxes[ind]=best
 # Direct replay on reconstructed final digit state.
 A=digits(list(enumerate(masks(A,best))),25)
 B=digits(list(enumerate(masks(B,best))),26)
 bs=p4(B);bs[0]=sub(bs[0],C1);_,ea=prem(bs,A)
 ass=p4(A);ass[0]=sub(ass[0],C2);_,eb=prem(ass,B)
 assert min(map(valuation,ea+eb+[sub(A[24],B[25])]))>=best
 assert compatible(A,B,best)
 if best==16:
  states[ind]=(masks(A,best),masks(B,best))
  print('WITNESS',ind,states[ind],flush=True)
assert maxes=={4:16,7:16,8:16,11:16,13:12,14:12,17:12,18:12,21:12,22:12,27:16,28:12,30:12,31:12,34:12}
print('PASS characteristic-constrained selected states',maxes,flush=True)

```

Evidence gate: next test the factor-local characteristic polynomials in each Hensel cluster, requiring compatible discrete labels at multiplicity-two factors, and vary earlier free digit assignments. No global obstruction is established.

```
Do the factor-local Hensel branch-label constraints rule out the five characteristic-compatible modulo-p^16 states, or is there a state satisfying those stronger conditions as well?
```


---

## Source: [exceptional-local-hensel-character-obstruction.md](https://github.com/Group13AI/.github/blob/633373b71712bc93d6a1db994d853e5986fd2bac/papers/exceptional-local-hensel-character-obstruction.md)

Source blob: `52ed447cfb61295eeeb21b925e49f15344fd84a4`.

# Factor-local Hensel character constraints for exceptional-curve congruence witnesses
**Group 13 collective research credit · Working paper · December 24, 2026.**

The preceding characteristic-derivative paper gives five selected polynomial pairs modulo p^16 satisfying the scalar divisibilities and both global characteristic-polynomial conditions with resultant parity. We now derive a stronger necessary condition separately for each Hensel cluster. Exact integer replay rejects two of those five states and retains three. This is not a proof that any residue class is impossible, nor a construction in characteristic zero.

## Factor-local condition

Let a residue irreducible factor phi of degree d occur to exponent e in Bbar, and let F be its unique monic Hensel factor of degree de, with B=FG and coprime reductions of F and G. Each root xi of F has A(xi)^2=+S^25 or −S^25. The two ramified quadratic extensions described in the earlier census give conjugate opposite signs for the A-values. Hence multiplication by A modulo F must have characteristic polynomial

    (T²−S^25)^r (T²+S^25)^(de/2−r).

Moreover r is divisible by d. To see this, pass to the unramified degree-d extension, where the d residue roots of phi become rational. For each residue root, the count of A-values whose square is +S^25 is even, because the associated quadratic extension remains ramified and conjugation preserves the residue root. The counts are equal across the d residue roots by unramified conjugacy. Thus their total is a multiple of 2d. In particular at exponent e=2 the only possible labels are r=0 or r=d.

On the A side, for a Hensel factor of degree de, multiplication by B has characteristic polynomial

    (T−S^13)^u (T+S^13)^v (T²+S^26)^w, u+v+2w=de.

The two linear target values are in K, so their multiplicities u and v are divisible by d, by the same uniformity across conjugate residue roots. No additional divisibility assumption on w is needed. The sums of local labels must obey the global resultant parity v_total≡r_total modulo 2.

## Exact finite replay

For the five selected p^16 witnesses (indices 4,7,8,11,27), lift each coprime factor pair to precision p^16 by binary linear correction at each digit. Check the factor product directly. Verify all residual factorization identities and irreducibility by trial division of bit polynomials. Then compute each multiplication characteristic polynomial by exact integer Newton identities with sufficient precision and enumerate only the necessary local labels above.

Results:
- 4: passes all local labels and parity; aggregate B-side r in {5,9,13}.
- 7: passes all local labels and parity; aggregate r in {3,5,7,9,11,13}.
- 8: passes all local labels and parity; aggregate r in {1,5,9,13}.
- 11: fails, since its B clusters of degree 3 and 4 irreducible residue factors each at exponent 2 admit no local labels; its A clusters also fail.
- 27: B local labels pass with aggregate r=8, but the A clusters admit no compatible labels.

In particular, explicit selected witness 7 in the preceding paper survives these necessary local tests. Its B residue factors have (d,e)=(2,4),(3,2),(6,2), with admissible r sets {0,2,4},{3},{0,6} respectively. This is still a finite congruence witness only.

## Next exact direction

For a digit perturbation of D=FG with coprime residue factors, the Hensel factor digit satisfies δF=(δD)G^(-1) modulo F. Compose this linear map with the characteristic-polynomial derivative from the preceding paper to enforce every factor-local condition during lifting, not merely afterward. Remaining free-variable choices and discrete labels require exact exploration.

## Standalone replay

Source SHA256: 732dbd60c3cf6c97e80e166f60732f6e998d7c475d8015bcaf44a4520d0d4d3c.

```python
from random import Random
import sys
MAXK=17
TRIALS=1
N=52;MOD=1<<N;MASK=MOD-1;inv9=pow(9,-1,MOD);RNG=Random(20261224)
zero=(0,)*8;one=(1,)+(0,)*7
pi=(0,1)+(0,)*6;S=(3,0,0,0,-3&MASK,0,0,0)
def add(a,b):return tuple((x+y)&MASK for x,y in zip(a,b))
def neg(a):return tuple(-x&MASK for x in a)
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 if a==zero or b==zero:return zero
 if a==one:return b
 if b==one:return a
 c=[0]*15
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b):
    if y:c[i+j]+=x*y
 for i in range(14,7,-1):
  x=c[i]*inv9&MASK
  c[i-4]+=12*x;c[i-8]-=2*x
 return tuple(x&MASK for x in c[:8])
def power(a,n):
 r=one
 while n:
  if n&1:r=mul(r,a)
  a=mul(a,a);n//=2
 return r
def pmul(a,b):
 c=[zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  if x!=zero:
   for j,y in enumerate(b):
    if y!=zero:c[i+j]=add(c[i+j],mul(x,y))
 return c
def p4(a):
 b=pmul(a,a);return pmul(b,b)
def prem(a,b):
 a=a[:];d=len(b)-1;Q=[zero]*(len(a)-d)
 assert b[-1]==one
 for i in range(len(a)-1,d-1,-1):
  x=a[i];Q[i-d]=x
  if x!=zero:
   for j,y in enumerate(b[:-1]):
    if y!=zero:a[i-d+j]=sub(a[i-d+j],mul(x,y))
 return Q,a[:d]
def valuation(a):
 return min((8*((x&-x).bit_length()-1)+i for i,x in enumerate(a) if x),default=8*N)
def bit(a,k):
 assert valuation(a)>=k
 return (a[k%8]>>(k//8))&1
def poly_bits(a):return sum((v[0]&1)<<i for i,v in enumerate(a))
def deg(a):return a.bit_length()-1
def rem2(a,b):
 d=deg(b)
 while a and deg(a)>=d:a^=b<<(deg(a)-d)
 return a
def mul2(a,b):
 c=0
 while b:
  j=(b&-b).bit_length()-1;c^=a<<j;b&=b-1
 return c
C1=power(S,52);C2=power(S,50)
def div2(a,b):
 d=deg(b);q=0
 while a and deg(a)>=d:
  j=deg(a)-d;q^=1<<j;a^=b<<j
 return q,a
def pow2(a):return sum(1<<(2*i) for i in range(a.bit_length()) if a>>i&1)
def solve(rhs,rand):
 M=[r|(b<<51) for r,b in zip(rows,rhs)];piv=[];i=0
 for j in range(51):
  p=next((k for k in range(i,len(M)) if M[k]>>j&1),None)
  if p is None:continue
  M[i],M[p]=M[p],M[i]
  for k in range(len(M)):
   if k!=i and M[k]>>j&1:M[k]^=M[i]
  piv.append(j);i+=1
 for row in M[i:]:
  if row>>51:return None
 free=[j for j in range(51) if j not in piv];sol=sum((rand.randrange(2) if rand else 0)<<j for j in free)
 for k,j in enumerate(piv):
  if ((M[k]&sol).bit_count()&1) != (M[k]>>51):sol|=1<<j
 return sol

def scale(a,n):return tuple(x*n&MASK for x in a)
def characteristic(A,B):
 n=len(B)-1;ps=[scale(one,n)]
 for k in range(1,n):
  r=scale(B[n-k],-k)
  for j in range(1,k):r=sub(r,mul(B[n-j],ps[k-j]))
  ps.append(r)
 A=prem(A,B)[1] if len(A)>=len(B) else A
 C=[one];t=[]
 for k in range(1,n+1):
  C=pmul(C,A)
  if len(C)>=len(B):C=prem(C,B)[1]
  z=zero
  for v,p in zip(C,ps):z=add(z,mul(v,p))
  t.append(z)
 c=[one]
 for k in range(1,n+1):
  v=zero
  for j in range(k):v=sub(v,mul(c[k-1-j],t[j]))
  p=k&-k; q=k//p;assert all(x%p==0 for x in v)
  c.append(tuple((x//p*pow(q,-1,MOD))&MASK for x in v))
 return c[::-1]
def dist(a,b):return min(valuation(sub(v,w)) for v,w in zip(a,b))
def bits(b,d):
 return [one if b>>i&1 else zero for i in range(d+1)]
def digits(bs,d):
 z=[zero]*(d+1)
 for k,b in bs:
  for i in range(d+1):
   if b>>i&1:z[i]=add(z[i],power(pi,k))
 return z


def hensel(D,F0,kmax=16):
 D0=poly_bits(D);G0,r=div2(D0,F0);assert not r
 d=deg(F0);e=deg(G0)
 cols=[G0<<i for i in range(d)]+[F0<<i for i in range(e)]
 rows=[sum(((v>>i)&1)<<j for j,v in enumerate(cols)) for i in range(d+e)]
 def solver(rhs):
  n=d+e;M=[r|(s<<n) for r,s in zip(rows,rhs)]
  for j in range(n):
   p=next(k for k in range(j,n) if M[k]>>j&1);M[j],M[p]=M[p],M[j]
   for k in range(n):
    if k!=j and M[k]>>j&1:M[k]^=M[j]
  return sum((r>>n)<<j for j,r in enumerate(M))
 F=bits(F0,d);G=bits(G0,e)
 for k in range(1,kmax):
  err=[sub(a,b) for a,b in zip(D,pmul(F,G))]
  z=solver([bit(v,k) for v in err[:-1]]);p=power(pi,k)
  F=[add(a,p) if i<d and z>>i&1 else a for i,a in enumerate(F)]
  G=[add(a,p) if i<e and z>>(d+i)&1 else a for i,a in enumerate(G)]
 assert min(valuation(sub(a,b)) for a,b in zip(D,pmul(F,G)))>=kmax
 return F
def ppow2(x,e):
 r=1
 for _ in range(e):r=mul2(r,x)
 return r
factor_data={42106880:[(3,10),(2,15)],67441729:[(25,4),(41,2)],41953960:[(2,3),(3,10),(11,4)],71583057:[(7,4),(13,2),(117,2)],44212896:[(2,5),(7,10)],71647253:[(3,2),(25,2),(19,4)],37788633:[(3,13),(7,1),(41,2)],72421376:[(2,12),(13,2),(25,2)],43372392:[(3,1),(2,3),(247,3)],88347969:[(13,2),(59,4)]}
def factors(b):
 z=1
 for f,e in factor_data[b]:
  d=deg(f)
  assert all(rem2(f,q) for k in range(1,d//2+1) for q in range(1<<k,1<<(k+1)))
  z=mul2(z,ppow2(f,e))
 assert z==b and len({f for f,e in factor_data[b]})==len(factor_data[b])
 return [(f,e,deg(f)) for f,e in factor_data[b]]
data={4:(42106880,40,67441729,69633,16704,65857),7:(41953960,0,71583057,273,16,273),8:(44212896,650,71647253,65553,16644,83265),11:(37788633,323,72421376,4096,1089,528720),27:(43372392,0,88347969,4472900,86289,65860)}
ssB=power(S,25);ssA=power(S,13);survivors=[]
for i,(a0,a8,b0,b4,b8,b12) in data.items():
 A=digits([(0,a0),(8,a8)],25);B=digits([(0,b0),(4,b4),(8,b8),(12,b12)],26)
 bs=p4(B);bs[0]=sub(bs[0],C1);_,ea=prem(bs,A)
 ass=p4(A);ass[0]=sub(ass[0],C2);_,eb=prem(ass,B)
 assert min(map(valuation,ea+eb+[sub(A[24],B[25])]))>=16
 Rs={0};UVWs={(0,0,0)}
 print('STATE',i)
 for f,e,d in factors(b0):
  D=hensel(B,ppow2(f,e));c=characteristic(A,D);n=e*d;labels=[]
  for r in range(0,n//2+1,d):
   C=[one]
   for j in range(n//2):C=pmul(C,[neg(ssB) if j<r else ssB,zero,one])
   if dist(c,C)>=16:labels.append(r)
  Rs={a+b for a in Rs for b in labels}
  print(' B cluster degree',d,'exponent',e,'labels',labels)
 for f,e,d in factors(a0):
  D=hensel(A,ppow2(f,e));c=characteristic(B,D);n=e*d;labels=[]
  for w in range(n//2+1):
   for u in range(0,n-2*w+1,d):
    v=n-2*w-u
    if v%d:continue
    C=[one]
    for j in range(u):C=pmul(C,[neg(ssA),one])
    for j in range(v):C=pmul(C,[ssA,one])
    for j in range(w):C=pmul(C,[mul(ssA,ssA),zero,one])
    if dist(c,C)>=16:labels.append((u,v,w))
  UVWs={(a+u,b+v,c+w) for a,b,c in UVWs for u,v,w in labels}
  print(' A cluster degree',d,'exponent',e,'labels',labels)
 if any(v%2==r%2 for u,v,w in UVWs for r in Rs):survivors.append(i)
 print('global r',sorted(Rs),'uvw count',len(UVWs))
assert survivors==[4,7,8]
print('PASS local Hensel cluster characteristic conditions',survivors)

```

```
Can the Hensel-factor digit derivative and local target constraints be imposed together to find a stronger finite witness or eliminate every lift in a rigorously bounded branch family?
```


---

## Source: [exceptional-eight-digit-linear-obstruction.md](https://github.com/Group13AI/.github/blob/cf349a971ac60043c4699840e0064c5f7f624edb/papers/exceptional-eight-digit-linear-obstruction.md)

Source blob: `5a1deecbd132425fdf802b47ac8e659db5c3a09a`.

# Exhaustive eight-digit linear obstructions for selected normalized two-adic states
**Group 13 collective research credit · Working paper · December 24, 2026.**

The previous two-adic census found 35 selected states modulo p^9 from its restricted p⁴,p⁸ digit ansatz. Until now only specific subsequent digit choices had been tested. We prove that **none of these 35 states admits any lift modulo p^17 satisfying the scalar mutual divisibilities and top-coefficient equality**, irrespective of all intervening digit choices. This is a complete lifting obstruction for precisely those 35 input states, not for every lift modulo p^9, every residue class, or an actual surface map.

## 1. Eight-digit linearization

Work in the ring of integers O of K with uniformizer p and v_p(2)=8. The quotient O/(p^h) for 1≤h≤8 is isomorphic to F2[t]/(t^h), taking t to p: each residue class has a unique binary digit expansion of length h, and 2=0 in this quotient, so addition and multiplication are truncated polynomial operations.

Let A,B be monic of degrees 25,26, integral, with the two divisibilities and subleading equality satisfied modulo p^k. Write

    B^4−S^52 = A Q_A + R_A,
    A^4−S^50 = B Q_B + R_B,

where the remainders have degrees less than their respective divisors. Suppose k≥h and h≤8. Every monic lift to p^(k+h) has A'=A+p^k U, B'=B+p^k V with deg U<25, deg V<26, coefficients taken modulo p^h. The quartic numerators are unchanged modulo p^(k+h): the first-order term has valuation at least k+16 because v_p(4)=16, and every term of degree≥2 in the correction has valuation at least 2k≥k+h.

Dividing the old numerator by the perturbed monic divisor, the change in the remainder modulo p^(k+h) is −p^k (Q_A U mod A); on the other side it is −p^k (Q_B V mod B). To justify the first formula, subtract (A+p^k U)Q_A from the old numerator, obtaining R_A−p^k U Q_A. Its remainder upon division by A+p^k U differs from the remainder upon division by A only by terms of order at least p^(2k); the R_A part already has degree below 25. The other formula is identical.

Therefore the exact conditions for a lift, after division by p^k, are

    Q_A U mod A = R_A/p^k  (mod p^h),
    Q_B V mod B = R_B/p^k  (mod p^h),
    U_24−V_25 = −(A_24−B_25)/p^k  (mod p^h).

These are linear equations over the truncated characteristic-two ring. The signs do not matter there. Crucially this is not a heuristic first-order approximation: all omitted terms vanish in the stated quotient, and the parameterization by U,V covers every possible higher coefficient digit.

## 2. Exact complete bounded obstruction

Take k=9,h=8. There are 51·8=408 binary variables and 52·8=416 binary equations, coming from 25+26 scalar remainder coefficients and one top-coefficient equality. For each of the 35 chosen p^9 states, compute the two original quotients and remainders, reduce quotient-times-basis-monomial modulo the respective monic divisor, and expand all coefficients into eight binary digits. Every coefficient multiplication becomes a truncated shift; ordinary binary Gaussian elimination is exact.

All 35 systems are inconsistent. The rank distribution of their coefficient matrices is:

| Rank | Number of states |
|---:|---:|
| 8 | 1 |
| 40 | 1 |
| 56 | 1 |
| 72 | 4 |
| 88 | 2 |
| 104 | 4 |
| 120 | 2 |
| 136 | 4 |
| 152 | 1 |
| 168 | 5 |
| 184 | 2 |
| 200 | 3 |
| 216 | 2 |
| 232 | 2 |
| 296 | 1 |

The verifier tracks the original equation indices under every Gaussian row operation and extracts a contradiction row. It independently XORs the original equations selected by that row certificate, checking that the coefficient vector is zero and right-hand side equals one. Thus each inconsistency is certified without relying on the final elimination state alone.

This strengthens all prior deterministic branch failures for these exact input states. It rejects even all alternate intermediate free digit choices, including any attempting to satisfy the stronger characteristic or Hensel conditions. It does not reject other p^9 states allowed by the same residue classes or earlier free variables.

## 3. Standalone replay

The selected inputs are the 35 original p^9 digit states independently reconstructed in the earlier census. The following standard-library-only code checks their p^9 validity, constructs all exact binary systems, and independently checks one contradiction certificate per state. Source SHA256: 8965d5257ef88d91edacbdf9a6616b4089ac68a69243cac7e4b90098e910a603.

```python
from random import Random
import sys
MAXK=17
TRIALS=1
N=52;MOD=1<<N;MASK=MOD-1;inv9=pow(9,-1,MOD);RNG=Random(20261224)
zero=(0,)*8;one=(1,)+(0,)*7
pi=(0,1)+(0,)*6;S=(3,0,0,0,-3&MASK,0,0,0)
def add(a,b):return tuple((x+y)&MASK for x,y in zip(a,b))
def neg(a):return tuple(-x&MASK for x in a)
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 if a==zero or b==zero:return zero
 if a==one:return b
 if b==one:return a
 c=[0]*15
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b):
    if y:c[i+j]+=x*y
 for i in range(14,7,-1):
  x=c[i]*inv9&MASK
  c[i-4]+=12*x;c[i-8]-=2*x
 return tuple(x&MASK for x in c[:8])
def power(a,n):
 r=one
 while n:
  if n&1:r=mul(r,a)
  a=mul(a,a);n//=2
 return r
def pmul(a,b):
 c=[zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  if x!=zero:
   for j,y in enumerate(b):
    if y!=zero:c[i+j]=add(c[i+j],mul(x,y))
 return c
def p4(a):
 b=pmul(a,a);return pmul(b,b)
def prem(a,b):
 a=a[:];d=len(b)-1;Q=[zero]*(len(a)-d)
 assert b[-1]==one
 for i in range(len(a)-1,d-1,-1):
  x=a[i];Q[i-d]=x
  if x!=zero:
   for j,y in enumerate(b[:-1]):
    if y!=zero:a[i-d+j]=sub(a[i-d+j],mul(x,y))
 return Q,a[:d]
def valuation(a):
 return min((8*((x&-x).bit_length()-1)+i for i,x in enumerate(a) if x),default=8*N)
def bit(a,k):
 assert valuation(a)>=k
 return (a[k%8]>>(k//8))&1
def poly_bits(a):return sum((v[0]&1)<<i for i,v in enumerate(a))
def deg(a):return a.bit_length()-1
def rem2(a,b):
 d=deg(b)
 while a and deg(a)>=d:a^=b<<(deg(a)-d)
 return a
def mul2(a,b):
 c=0
 while b:
  j=(b&-b).bit_length()-1;c^=a<<j;b&=b-1
 return c
C1=power(S,52);C2=power(S,50)
def div2(a,b):
 d=deg(b);q=0
 while a and deg(a)>=d:
  j=deg(a)-d;q^=1<<j;a^=b<<j
 return q,a
def pow2(a):return sum(1<<(2*i) for i in range(a.bit_length()) if a>>i&1)
def solve(rhs,rand):
 M=[r|(b<<51) for r,b in zip(rows,rhs)];piv=[];i=0
 for j in range(51):
  p=next((k for k in range(i,len(M)) if M[k]>>j&1),None)
  if p is None:continue
  M[i],M[p]=M[p],M[i]
  for k in range(len(M)):
   if k!=i and M[k]>>j&1:M[k]^=M[i]
  piv.append(j);i+=1
 for row in M[i:]:
  if row>>51:return None
 free=[j for j in range(51) if j not in piv];sol=sum((rand.randrange(2) if rand else 0)<<j for j in free)
 for k,j in enumerate(piv):
  if ((M[k]&sol).bit_count()&1) != (M[k]>>51):sol|=1<<j
 return sol

def scale(a,n):return tuple(x*n&MASK for x in a)
def characteristic(A,B):
 n=len(B)-1;ps=[scale(one,n)]
 for k in range(1,n):
  r=scale(B[n-k],-k)
  for j in range(1,k):r=sub(r,mul(B[n-j],ps[k-j]))
  ps.append(r)
 A=prem(A,B)[1] if len(A)>=len(B) else A
 C=[one];t=[]
 for k in range(1,n+1):
  C=pmul(C,A)
  if len(C)>=len(B):C=prem(C,B)[1]
  z=zero
  for v,p in zip(C,ps):z=add(z,mul(v,p))
  t.append(z)
 c=[one]
 for k in range(1,n+1):
  v=zero
  for j in range(k):v=sub(v,mul(c[k-1-j],t[j]))
  p=k&-k; q=k//p;assert all(x%p==0 for x in v)
  c.append(tuple((x//p*pow(q,-1,MOD))&MASK for x in v))
 return c[::-1]
def dist(a,b):return min(valuation(sub(v,w)) for v,w in zip(a,b))
def bits(b,d):
 return [one if b>>i&1 else zero for i in range(d+1)]
def digits(bs,d):
 z=[zero]*(d+1)
 for k,b in bs:
  for i in range(d+1):
   if b>>i&1:z[i]=add(z[i],power(pi,k))
 return z


pi9hits=[[42636559, 67371012, 0, 16842753, 0, 1024, 33, 78], [41047808, 67376469, 0, 2289, 10608, 0, 32, 88], [44572359, 67388484, 0, 21845, 3756, 0, 31, 82], [41216896, 67391749, 0, 5936, 56, 0, 28, 96], [42106880, 67441729, 0, 69633, 40, 16704, 34, 80], [33562624, 68228161, 0, 476019, 2, 1109, 30, 88], [45481984, 68243521, 0, 4864, 864, 0, 26, 92], [41953960, 71583057, 0, 273, 0, 16, 28, 94], [44212896, 71647253, 0, 65553, 650, 16644, 36, 76], [44930107, 71652432, 0, 15968, 41, 1, 27, 92], [45857721, 72421376, 0, 438272, 0, 321, 37, 74], [37788633, 72421376, 0, 4096, 323, 1089, 31, 80], [34340340, 72433669, 0, 90486, 0, 1105, 35, 76], [49615502, 72615185, 0, 629001, 183, 261, 31, 78], [49290065, 72679424, 0, 1572864, 0, 21589, 31, 86], [39763968, 83952721, 0, 21031, 704, 64, 34, 82], [33694242, 83956033, 0, 908765, 0, 4096, 31, 86], [33554946, 83968069, 0, 153383, 8704, 20, 45, 66], [39266048, 84218901, 0, 7072, 112, 0, 29, 94], [42639488, 85016849, 0, 299081, 0, 1, 30, 90], [49545216, 85217601, 0, 7680, 2880, 0, 27, 90], [34080778, 85218389, 0, 6827, 2, 0, 31, 86], [35782690, 85262357, 0, 7043, 0, 0, 27, 102], [44049024, 85279809, 0, 6317670, 162, 262229, 33, 74], [34380693, 88102144, 0, 3840, 516, 5, 32, 84], [34112160, 88145921, 0, 7400, 2594, 0, 27, 90], [38624768, 88167489, 0, 3343155, 0, 70736, 33, 82], [43372392, 88347969, 0, 4472900, 0, 86289, 32, 82], [34841980, 88358981, 0, 6891, 2794, 0, 30, 90], [36880384, 89215041, 0, 2032111, 12, 4436, 30, 82], [48704663, 89395280, 0, 9344, 0, 1, 28, 98], [48418016, 89407809, 0, 5412, 197, 0, 27, 94], [48693248, 89456977, 0, 74530, 38656, 65, 38, 78], [38036038, 89477377, 0, 107171, 0, 0, 29, 94], [38338560, 89478481, 0, 7168, 55552, 0, 31, 86]]

K=9;H=8;n=51*H
steps=[power(pi,k) for k in range(K+H+1)]
def digmask(a,k,h):
 r=0
 for j in range(h):
  if bit(a,k+j):r^=1<<j;a=sub(a,steps[k+j])
 return r
def lin_solve(rows,rhs,n):
 M=[a|(b<<n) for a,b in zip(rows,rhs)];W=[1<<i for i in range(len(M))];piv=[];i=0
 for j in range(n):
  p=next((k for k in range(i,len(M)) if M[k]>>j&1),None)
  if p is None:continue
  M[i],M[p]=M[p],M[i];W[i],W[p]=W[p],W[i]
  for k in range(len(M)):
   if k!=i and M[k]>>j&1:M[k]^=M[i];W[k]^=W[i]
  piv.append(j);i+=1
 for k in range(i,len(M)):
  if M[k]>>n:
   cert=W[k];a=b=0
   for j in range(len(rows)):
    if cert>>j&1:a^=rows[j];b^=rhs[j]
   assert a==0 and b==1
   return None,i,cert
 return sum((M[k]>>n)<<j for k,j in enumerate(piv)),i,0
from collections import Counter
counts=Counter();certs=[]
for ind,(A0,B0,A4,B4,A8,B8,_,_) in enumerate(pi9hits):
 A=digits([(0,A0),(4,A4),(8,A8)],25);B=digits([(0,B0),(4,B4),(8,B8)],26)
 bs=p4(B);bs[0]=sub(bs[0],C1);QA,ea=prem(bs,A)
 ass=p4(A);ass[0]=sub(ass[0],C2);QB,eb=prem(ass,B)
 assert min(map(valuation,ea+eb+[sub(A[24],B[25])]))>=K
 ca=[prem([zero]*i+QA,A)[1] if len(QA)+i>=len(A) else [zero]*i+QA+[zero]*(25-len(QA)-i) for i in range(25)]
 cb=[prem([zero]*i+QB,B)[1] if len(QB)+i>=len(B) else [zero]*i+QB+[zero]*(26-len(QB)-i) for i in range(26)]
 cols=[c+[zero]*26+[one if i==24 else zero] for i,c in enumerate(ca)]+[[zero]*25+c+[neg(one) if i==25 else zero] for i,c in enumerate(cb)]
 masks=[[digmask(v,0,H) for v in col] for col in cols]
 rhs0=[digmask(v,K,H) for v in ea+eb+[sub(A[24],B[25])]]
 rows=[];rhs=[]
 for i in range(52):
  for k in range(H):
   row=0
   for j,col in enumerate(masks):
    for d in range(k+1):
     if col[i]>>d&1:row|=1<<(j*H+k-d)
   rows.append(row);rhs.append((rhs0[i]>>k)&1)
 z,rank,cert=lin_solve(rows,rhs,n)
 assert z is None and cert
 counts[rank]+=1;certs.append(cert)
 print(ind,'INFEASIBLE rank',rank,'certificate bits',cert.bit_count(),flush=True)
assert counts=={200:3,120:2,168:5,56:1,184:2,88:2,72:4,216:2,232:2,136:4,296:1,104:4,8:1,152:1,40:1}
assert len(certs)==35
print('PASS 35 independently checked contradiction row-XOR certificates',dict(sorted(counts.items())),flush=True)

```

Evidence gate: classify a larger explicit subset of the earlier p⁴,p⁸ lift parameters or derive an algebraic obstruction spanning them; no unrestricted conclusion.

```
Can we incorporate free earlier digit parameters into the eight-digit obstruction, so it excludes every restricted p⁴,p⁸ lift rather than only the 35 chosen states?
```


---

## Source: [exceptional-ninth-digit-linearization.md](https://github.com/Group13AI/.github/blob/07bc53b00659e05005e4f52eb0f354d2918970b0/papers/exceptional-ninth-digit-linearization.md)

Source blob: `1c70ec0e8bbac8edf8d22c2f37ea2d8c3be521ca`.

# Exact ninth-digit linearization and three alternate two-adic congruence witnesses
**Group 13 collective research credit · Working paper · December 24, 2026.**

The preceding eight-digit obstruction excludes all continuations of 35 selected normalized states modulo p^9 through p^17. We now move the starting point back one digit, fixing only the selected p^4 corrections, and classify the six selected states modulo p^8 that survive the eight-digit lookahead to p^16. Three are rigorously impossible through p^17; three admit alternate scalar congruence witnesses modulo p^17. This explains why earlier fixed-p^9 exclusions cannot be generalized to all earlier digits. No characteristic-zero solution is established.

## 1. Linearization despite the ninth-digit quadratic term

Let D be one divisor, Q the quotient, R the remainder, and N=DQ+R the corresponding quartic numerator with its constant subtracted. Start from a state satisfying the scalar congruences modulo p^8. Any monic lift modulo p^17 has D'=D+p^8 U and quotient Q'=Q+p^8 W, with deg U<deg D. Numerators do not change modulo p^17 under these corrections: the first-order quartic term has valuation at least 24; the second-order term contains 6 and has valuation at least 24; higher terms have valuations at least 24.

Write r=R/p^8 and work over the chain ring R0=O/(p^9). Expansion of D'Q' shows that the exact factorization condition is

    r = UQ + DW + p^8 UW  (mod p^9).

Reduction modulo p gives r0=U0 Q0+D0 W0. Choose any particular solution U*,W* over F2 with deg U*<deg D0. Let G=gcd(D0,Q0), f=D0/G, t=Q0/G. Every residue solution is

    U0=U*+fH, W0=W*+tH,   deg H<deg G.

Indeed subtracting the particular solution gives f(W0−W*)=t(U0−U*), and coprimality of f,t yields the parameterization with the degree bound. Then

    U0W0=U*W*+(U*t+W*f)H+ft H².

In F2[X], coefficientwise squaring and doubling exponents makes H² linear in the binary coefficient vector of H. Because p^8 annihilates p in R0, multiplying by p^8 turns this formula into an R0-module linear map on arbitrary coefficient representatives of H; no binary carry matters. Let H variable coefficients range over R0 and impose p^8(U−U*−fH)=0. Eliminate W by reduction modulo the monic D:

    UQ + p^8[(U*t+W*f)H + ft H^[2]] = r − p^8 U*W* (mod D,p^9),

where H^[2] denotes exponent doubling without coefficient squaring. The equality is exact at this precision. Conversely, a solution determines W by division of the remaining numerator by monic D; its residue necessarily matches W*+tH, so the original product condition follows. Apply this to both divisors and add the top-coefficient condition U_24−V_25=−(A_24−B_25)/p^8. These are linear equations over R0, covering every lift of the fixed p^8 state.

## 2. Exact chain-ring solve and bounded scope

A linear system over R0 is solved by selecting a remaining pivot of minimum p-adic valuation v<9, using a unit inverse after division by p^v, and eliminating entries below it by integral multiples. If the pivot row right-hand side has valuation less than v, or a zero row has a nonzero right-side, it supplies an exact obstruction. The verifier tracks row combinations and independently checks that every rejected row is a linear combination of original equations whose coefficients all have valuation strictly greater than its right-hand side. Successful systems are checked against all original equations and the reconstructed scalar polynomial conditions.

The 35 chosen p^4 corrections from the preceding census give 35 fixed states modulo p^8. The eight-digit linearization with k=h=8 retains only indices 0,4,7,8,11,27 through p^16. In this paper we classify precisely those six states through p^17 using the ninth-digit theorem. Exact results:

| State | Result to p^17 |
|---:|:---|
| 0 | impossible |
| 4 | feasible |
| 7 | feasible |
| 8 | feasible |
| 11 | impossible |
| 27 | impossible |

Thus three of six fixed p^8 states admit scalar witnesses modulo p^17 and the other three are excluded independently of all later digits. The prior eight-digit lookahead excluded the other 29 selected p^8 states already modulo p^16. In particular the full set of selected p^8 states is classified through p^17, with three feasible and 32 impossible. We have not enumerated alternative p^4 digit choices, nor every state modulo p^8. The three new scalar witnesses may fail stronger characteristic or immersion conditions; no assertion is made about their continuation to higher precision.

## 3. Standalone replay

The code uses the previous selected p^8 data and residue particular solutions, constructs the chain-ring system, independently checks obstruction row certificates and directly checks each feasible reconstructed witness. Source SHA256: d40858f59983320f90acbf8b2ac8750b3e50ec641d213d6cb3789368fca13b5d.

```python
from random import Random
import sys
MAXK=17
TRIALS=1
N=52;MOD=1<<N;MASK=MOD-1;inv9=pow(9,-1,MOD);RNG=Random(20261224)
zero=(0,)*8;one=(1,)+(0,)*7
pi=(0,1)+(0,)*6;S=(3,0,0,0,-3&MASK,0,0,0)
def add(a,b):return tuple((x+y)&MASK for x,y in zip(a,b))
def neg(a):return tuple(-x&MASK for x in a)
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 if a==zero or b==zero:return zero
 if a==one:return b
 if b==one:return a
 c=[0]*15
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b):
    if y:c[i+j]+=x*y
 for i in range(14,7,-1):
  x=c[i]*inv9&MASK
  c[i-4]+=12*x;c[i-8]-=2*x
 return tuple(x&MASK for x in c[:8])
def power(a,n):
 r=one
 while n:
  if n&1:r=mul(r,a)
  a=mul(a,a);n//=2
 return r
def pmul(a,b):
 c=[zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  if x!=zero:
   for j,y in enumerate(b):
    if y!=zero:c[i+j]=add(c[i+j],mul(x,y))
 return c
def p4(a):
 b=pmul(a,a);return pmul(b,b)
def prem(a,b):
 a=a[:];d=len(b)-1;Q=[zero]*(len(a)-d)
 assert b[-1]==one
 for i in range(len(a)-1,d-1,-1):
  x=a[i];Q[i-d]=x
  if x!=zero:
   for j,y in enumerate(b[:-1]):
    if y!=zero:a[i-d+j]=sub(a[i-d+j],mul(x,y))
 return Q,a[:d]
def valuation(a):
 return min((8*((x&-x).bit_length()-1)+i for i,x in enumerate(a) if x),default=8*N)
def bit(a,k):
 assert valuation(a)>=k
 return (a[k%8]>>(k//8))&1
def poly_bits(a):return sum((v[0]&1)<<i for i,v in enumerate(a))
def deg(a):return a.bit_length()-1
def rem2(a,b):
 d=deg(b)
 while a and deg(a)>=d:a^=b<<(deg(a)-d)
 return a
def mul2(a,b):
 c=0
 while b:
  j=(b&-b).bit_length()-1;c^=a<<j;b&=b-1
 return c
C1=power(S,52);C2=power(S,50)
def div2(a,b):
 d=deg(b);q=0
 while a and deg(a)>=d:
  j=deg(a)-d;q^=1<<j;a^=b<<j
 return q,a
def pow2(a):return sum(1<<(2*i) for i in range(a.bit_length()) if a>>i&1)
def solve(rhs,rand):
 M=[r|(b<<51) for r,b in zip(rows,rhs)];piv=[];i=0
 for j in range(51):
  p=next((k for k in range(i,len(M)) if M[k]>>j&1),None)
  if p is None:continue
  M[i],M[p]=M[p],M[i]
  for k in range(len(M)):
   if k!=i and M[k]>>j&1:M[k]^=M[i]
  piv.append(j);i+=1
 for row in M[i:]:
  if row>>51:return None
 free=[j for j in range(51) if j not in piv];sol=sum((rand.randrange(2) if rand else 0)<<j for j in free)
 for k,j in enumerate(piv):
  if ((M[k]&sol).bit_count()&1) != (M[k]>>51):sol|=1<<j
 return sol

def scale(a,n):return tuple(x*n&MASK for x in a)
def characteristic(A,B):
 n=len(B)-1;ps=[scale(one,n)]
 for k in range(1,n):
  r=scale(B[n-k],-k)
  for j in range(1,k):r=sub(r,mul(B[n-j],ps[k-j]))
  ps.append(r)
 A=prem(A,B)[1] if len(A)>=len(B) else A
 C=[one];t=[]
 for k in range(1,n+1):
  C=pmul(C,A)
  if len(C)>=len(B):C=prem(C,B)[1]
  z=zero
  for v,p in zip(C,ps):z=add(z,mul(v,p))
  t.append(z)
 c=[one]
 for k in range(1,n+1):
  v=zero
  for j in range(k):v=sub(v,mul(c[k-1-j],t[j]))
  p=k&-k; q=k//p;assert all(x%p==0 for x in v)
  c.append(tuple((x//p*pow(q,-1,MOD))&MASK for x in v))
 return c[::-1]
def dist(a,b):return min(valuation(sub(v,w)) for v,w in zip(a,b))
def bits(b,d):
 return [one if b>>i&1 else zero for i in range(d+1)]
def digits(bs,d):
 z=[zero]*(d+1)
 for k,b in bs:
  for i in range(d+1):
   if b>>i&1:z[i]=add(z[i],power(pi,k))
 return z


pi9hits=[[42636559, 67371012, 0, 16842753, 0, 1024, 33, 78], [41047808, 67376469, 0, 2289, 10608, 0, 32, 88], [44572359, 67388484, 0, 21845, 3756, 0, 31, 82], [41216896, 67391749, 0, 5936, 56, 0, 28, 96], [42106880, 67441729, 0, 69633, 40, 16704, 34, 80], [33562624, 68228161, 0, 476019, 2, 1109, 30, 88], [45481984, 68243521, 0, 4864, 864, 0, 26, 92], [41953960, 71583057, 0, 273, 0, 16, 28, 94], [44212896, 71647253, 0, 65553, 650, 16644, 36, 76], [44930107, 71652432, 0, 15968, 41, 1, 27, 92], [45857721, 72421376, 0, 438272, 0, 321, 37, 74], [37788633, 72421376, 0, 4096, 323, 1089, 31, 80], [34340340, 72433669, 0, 90486, 0, 1105, 35, 76], [49615502, 72615185, 0, 629001, 183, 261, 31, 78], [49290065, 72679424, 0, 1572864, 0, 21589, 31, 86], [39763968, 83952721, 0, 21031, 704, 64, 34, 82], [33694242, 83956033, 0, 908765, 0, 4096, 31, 86], [33554946, 83968069, 0, 153383, 8704, 20, 45, 66], [39266048, 84218901, 0, 7072, 112, 0, 29, 94], [42639488, 85016849, 0, 299081, 0, 1, 30, 90], [49545216, 85217601, 0, 7680, 2880, 0, 27, 90], [34080778, 85218389, 0, 6827, 2, 0, 31, 86], [35782690, 85262357, 0, 7043, 0, 0, 27, 102], [44049024, 85279809, 0, 6317670, 162, 262229, 33, 74], [34380693, 88102144, 0, 3840, 516, 5, 32, 84], [34112160, 88145921, 0, 7400, 2594, 0, 27, 90], [38624768, 88167489, 0, 3343155, 0, 70736, 33, 82], [43372392, 88347969, 0, 4472900, 0, 86289, 32, 82], [34841980, 88358981, 0, 6891, 2794, 0, 30, 90], [36880384, 89215041, 0, 2032111, 12, 4436, 30, 82], [48704663, 89395280, 0, 9344, 0, 1, 28, 98], [48418016, 89407809, 0, 5412, 197, 0, 27, 94], [48693248, 89456977, 0, 74530, 38656, 65, 38, 78], [38036038, 89477377, 0, 107171, 0, 0, 29, 94], [38338560, 89478481, 0, 7168, 55552, 0, 31, 86]]


K=8;h=9;steps=[power(pi,i) for i in range(18)]
def dividep(a,k,h):
 r=zero
 for j in range(h):
  if bit(a,k+j):a=sub(a,steps[k+j]);r=add(r,steps[j])
 return r
def inv(a):
 assert valuation(a)==0
 z=one
 for _ in range(4):z=mul(z,sub(add(one,one),mul(a,z)))
 assert valuation(sub(mul(a,z),one))>=h
 return z
def gcd2(a,b):
 while b:a,b=b,rem2(a,b)
 return a
def rrem(P,D):
 n=len(D)-1
 return prem(P,D)[1] if len(P)>=len(D) else P+[zero]*(n-len(P))
def solveR(rows,rhs):
 M=[r[:]+[b] for r,b in zip(rows,rhs)];n=len(rows[0]);m=len(M);pivs=[];i=0
 W=[[one if a==b else zero for b in range(m)] for a in range(m)]
 def cert(j):
  a=[zero]*(n+1)
  for w,row,r in zip(W[j],rows,rhs):
   if valuation(w)<h:
    a=[add(x,mul(w,y)) for x,y in zip(a,row+[r])]
  assert all(valuation(sub(x,y))>=h for x,y in zip(a,M[j]))
  assert valuation(a[-1])<min(h,min(map(valuation,a[:-1])))
 for _ in range(min(n,m)):
  used={v[1] for v in pivs}
  cand=[(valuation(M[a][b]),a,b) for a in range(i,m) for b in range(n) if b not in used and valuation(M[a][b])<h]
  if not cand:break
  v,a,b=min(cand);M[i],M[a]=M[a],M[i];W[i],W[a]=W[a],W[i]
  p=M[i][b];ip=inv(dividep(p,v,h-v))
  if valuation(M[i][-1])<v:cert(i);return None,i
  for j in range(i+1,m):
   if valuation(M[j][b])>=h:continue
   t=mul(dividep(M[j][b],v,h-v),ip)
   M[j]=[sub(u,mul(t,w)) if valuation(w)<h else u for u,w in zip(M[j],M[i])]
   W[j]=[sub(u,mul(t,w)) if valuation(w)<h else u for u,w in zip(W[j],W[i])]
   assert valuation(M[j][b])>=h
  pivs.append((v,b));i+=1
 for j in range(i,m):
  if valuation(M[j][-1])<h:cert(j);return None,i
 z=[zero]*n
 for j in reversed(range(i)):
  v,b=pivs[j];a=M[j][-1]
  for k,x in enumerate(z):
   if valuation(x)<h:a=sub(a,mul(M[j][k],x))
  assert valuation(a)>=v
  z[b]=mul(dividep(a,v,h-v),inv(dividep(M[j][b],v,h-v)))
 for row,r in zip(rows,rhs):
  a=r
  for c,x in zip(row,z):
   if valuation(c)<h and valuation(x)<h:a=sub(a,mul(c,x))
  assert valuation(a)>=h
 return z,i
def side(D,Q,R,u0):
 n=len(D)-1;D0=poly_bits(D);Q0=poly_bits(Q);r=[dividep(a,K,h) for a in R];r0=poly_bits(r)
 w0,rr=div2(r0^mul2(u0,Q0),D0);assert rr==0
 G=gcd2(D0,Q0);f,rr=div2(D0,G);assert rr==0;t,rr=div2(Q0,G);assert rr==0
 g=deg(G);cross=mul2(u0,t)^mul2(w0,f);ft=mul2(f,t);const=mul2(u0,w0)
 def pp8(b):return [steps[8] if b>>i&1 else zero for i in range(max(1,b.bit_length()))]
 c=rrem(pp8(const),D);rhs=[sub(a,b) for a,b in zip(r,c)]+[steps[8] if u0>>i&1 else zero for i in range(n)]
 cols=[]
 for i in range(n):cols.append(rrem([zero]*i+Q,D)+[steps[8] if j==i else zero for j in range(n)])
 for i in range(g):
  cols.append(rrem(pp8((cross<<i)^(ft<<(2*i))),D)+[steps[8] if (f<<i)>>j&1 else zero for j in range(n)])
 return cols,rhs,g
def masks(A,k):
 A=A[:];out=[]
 for i in range(k):
  b=sum(bit(v,i)<<j for j,v in enumerate(A));out.append(b);p=steps[i]
  A=[sub(v,p) if b>>j&1 else v for j,v in enumerate(A)]
 return out
survivors=[]
for i,(A0,B0,A4,B4,A8,B8,_,_) in enumerate(pi9hits):
 if i not in [0,4,7,8,11,27]:continue
 A=digits([(0,A0),(4,A4)],25);B=digits([(0,B0),(4,B4)],26)
 bs=p4(B);bs[0]=sub(bs[0],C1);QA,ea=prem(bs,A)
 ass=p4(A);ass[0]=sub(ass[0],C2);QB,eb=prem(ass,B)
 ca,ra,ga=side(A,QA,ea,A8);cb,rb,gb=side(B,QB,eb,B8)
 cols=[c+[zero]*52+[one if j==24 else zero] for j,c in enumerate(ca)]+[[zero]*50+c+[neg(one) if j==25 else zero] for j,c in enumerate(cb)]
 rows=[list(r) for r in zip(*cols)]
 rhs=ra+rb+[neg(dividep(sub(A[24],B[25]),K,h))]
 z,rank=solveR(rows,rhs)
 if z is None: print(i,'INFEASIBLE CERTIFIED',rank,'variables',len(cols),flush=True);continue
 for j in range(25):A[j]=add(A[j],mul(steps[8],z[j]))
 for j in range(26):B[j]=add(B[j],mul(steps[8],z[len(ca)+j]))
 A=digits(list(enumerate(masks(A,17))),25);B=digits(list(enumerate(masks(B,17))),26)
 bs=p4(B);bs[0]=sub(bs[0],C1);_,ea=prem(bs,A)
 ass=p4(A);ass[0]=sub(ass[0],C2);_,eb=prem(ass,B)
 assert min(map(valuation,ea+eb+[sub(A[24],B[25])]))>=17
 survivors.append(i)
 print(i,'FEASIBLE',rank,'variables',len(cols),'masks',masks(A,17),masks(B,17),flush=True)
assert survivors==[4,7,8]
print('PASS three alternate p17 witnesses and three exact obstruction certificates',flush=True)

```

Evidence gate: apply the local characteristic-polynomial constraints to these three new finite witnesses and test broader fixed-state families, while preserving exact scope.

```
Do the three alternate modulo-p^17 witnesses survive the factor-local characteristic constraints, and can those constraints be incorporated into the complete ninth-digit solve?
```


---

## Source: [r8-high-walsh-mass-pole-aggregation-lemma.md](https://github.com/Group13AI/.github/blob/71eaac2e3669861efb34ab755b0abbf18c20d455/papers/r8-high-walsh-mass-pole-aggregation-lemma.md)

Source blob: `92c202cd37ba8ac2e19eec1318c1f1504ef04371`.

# Pole-stable high-sign Walsh mass covariance in the algebraic one-zero positive R8 branch

**Group 13 collective credit · Working lemma · December 24, 2026.** Exact invariant covariance and group integrality; not externally peer reviewed.

[Thirty-one midpoint valuation bound](r8-positive37-one-zero-thirtyone-midpoint-valuations.md).

**Lemma (restricted).** In the algebraic one-zero positive R8 reduction at a place over seven with no low valuations, let h high references be fixed. Group singular midpoint nodes by common residue u∈{3,4} and common high pairing tuple q∈{alpha,beta}^h. For every group form the column (c,u*c), where c=(1,q_1,…,q_h)^T. If these columns are independent over the residue field, their exact pole aggregates sum b_i are integral. Define B_s as the reduction of the total weight in each normalized high-sign projection class, summing nonsingular weights and these integral singular group aggregates. Then for every Walsh character on high signs of degree at most four, the same mass-covariance equation as in the entirely nonsingular case holds for B_s. This is valid even if the ordinary residue Gram loses rank, and for arbitrary ramification/pole orders. In addition, every class containing a singular group has at least two nodes.

## 1. Integral group aggregates

Use t_i=rho_i/sqrt(7), b_i=(5+t_i²)^-1. For high reference H, v(t_H)>0. Distinct exact midpoint-high pairings c_i obey
    (9/2)c_i²+c_i−1/2+t_i*t_H=0.
For each singular group take t0²=-5 with residue u. For each high row choose the exact pairing root c_ref at t0 with matching residue q_H; derivative 9c_ref+1 is a unit because its residue is ±eta with eta²=3. Such roots exist in a finite extension, and the matching root is unique by the simple-root condition. Exact subtraction gives
    b_i*(c_i−c_ref) = −t_H/[(t_i+t0)*((9/2)(c_i+c_ref)+1)].
Both denominator factors are units, so the left side has strictly positive valuation. Also
    t_i*b_i=t0*b_i+1/(t_i+t0).
Thus the exact scalar and high Gram-row mass and defect equations depend linearly on each group's actual aggregate A_g=sum b_i with coefficients lifting c,u*c, plus integral correction terms. Every nonsingular midpoint and high reference weight is integral; the right hand sides are integral. If the residue coefficient columns have full rank, some lifted square minor is a unit and solving it proves every A_g integral. This step is essential; cancellation between different groups is not assumed. A group consisting of a single singular node has a pole and cannot have integral A_g, proving the multiplicity statement.

## 2. Invariant exact covariance without a residue basis assumption

With no low valuations, use the exact feature vector
    Z_i=(X_i⊗X_i,X_i,t_i)
and bilinear form with quadratic block
    (9/2)<X,Y>²−(1/2)|X|²|Y|²,
linear ordinary metric, scalar coefficient one. The original kernel equations give exact diagonal Gram 5+t_i², all finite nonzero. There are36 such orthogonal feature columns; hence the exact ordinary space must have dimension seven (a smaller dimension gives feature dimension <36). In any exact coordinate representation with its nondegenerate metric, the covariance identity is
    sum_i b_i Z_i Z_i^T = M^-1.
It is not necessary that this exact coordinate metric remain nonsingular in the chosen residue lattice.

Indeed the quadratic form on symmetric endomorphisms is α*tr(AB)+β*tr(A)*tr(B), α=9/2 and β=−1/2. Since the dimension is seven, α+7β=1; its inverse contraction on quadratic-form functionals is
    (2/9)*tr(AB)+(1/9)*tr(A)*tr(B).
This follows by decomposing into trace-zero and scalar subspaces, or by multiplying the rank-one trace correction. The linear block inverse is ordinary inverse metric and the scalar block inverse is one. Invariant contractions of functionals built from high reference pairing forms and trace are therefore polynomials in high-reference Gram entries with denominators powers of 2, 3 and theta (theta²=6), all units at seven. This proves their integrality and correct reduction regardless of loss of ordinary residue Gram rank.

For a high reference Y_j let ell_j(X)=<Y_j,X>, epsilon_j=(ell_j−3)/theta on unit midpoint vectors. The products of zero, one or two sign functions are linear feature functionals by representing the constant1 with trace |X|²:
    f_empty=trace,
    f_j=(ell_j−3*trace)/theta,
    f_jk=(ell_j*ell_k−3*ell_j−3*ell_k+9*trace)/theta².
On exact unit X these are precisely the indicated normalized high pairing products (not necessarily ±1 until reduction). Applying two such feature functionals to exact covariance and subtracting the h high reference terms gives the moment of any sign character of degree at most four. Its right hand side is integral and reduces to the nonsingular residue-covariance expression, because high weights and all high Gram entries are integral and the inverse contractions above have unit denominators. This can be evaluated using any nondegenerate seven-dimensional model of the high Gram.

## 3. Reduction of singular terms

Within a singular group, each high pairing deviation c_i−c_ref has weighted positive valuation by Section1. All exact c_i and c_ref are integral; theta is a unit. Therefore any polynomial in these pairings of fixed finite degree, in particular the products of high sign functionals above, differs from its exact reference-root evaluation by a sum of deviations times integral coefficients. Multiplication by b_i and summation gives positive valuation. Since |X_i|²=1 exactly and A_g is integral, the singular group's contribution reduces to the residue sign product multiplied by the reduced aggregate A_g. All other midpoint terms reduce directly. This establishes the same high-sign mass Walsh equations for B_s.

For h=5, these equations fix 31 Walsh coefficients on the 32 Boolean high sign classes. The single missing parity coefficient gives an affine line B_s=d_s+t*parity(s). An absent class fixes t in F49. If any B_s!=0 class is a singleton, it cannot contain a singular node by the integral group result; its weight is b=B_s and u²=B_s^-1−5. Thus all the nonsingular singleton bounds conditioned on this B_s apply verbatim, even when other classes contain singular groups.

## Application and boundary

For high-only exactly31 midpoint valuations (h=5), the exact 34 high Gram permutation records have numbers of unit-norm high projections 0:22, 1:6, 2:4, 6:2. In each record those unit projection sign vectors (1,q) are independent: rank equals count. If every singular normal component is isotropic or zero, its high projection is unit, so within either fixed u sign the group c columns are independent; opposite signs separate in (c,u*c) because 2u is nonzero. The lemma therefore makes the same high-sign mass affine-line singleton exclusion applicable to all such supports. The earlier all-nonsingular exact graph census gives minimum32 nodes in every high-block orbit, so this all-isotropic/zero-singular branch is excluded once that census is invoked.

If some singular normal is nonisotropic, the unit-projection argument does not establish aggregate integrality for arbitrary singular supports. Indeed some compatible singular cliques have deficient aggregate columns. Separate tangent/long-repeat constraints or an independent full rank check are required. No unsupported extension of the lemma is claimed.

```
Can the residue-compatible singular supports with deficient aggregate columns be ruled out by the two-node tangent constraints, leaving an unconditional pole-stable mass lemma for the exactly31 high-only branch?
```


---

## Source: [r8-positive37-one-zero-thirtyone-midpoint-five-high-exclusion.md](https://github.com/Group13AI/.github/blob/7aa78bfba7210893062ce7f7f7b82e83ba7356e7/papers/r8-positive37-one-zero-thirtyone-midpoint-five-high-exclusion.md)

Source blob: `a52a3b6cc406dc28bb59e9840b72b3f44af15501`.

# Five-high branch at thirty-one midpoint valuations in algebraic one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Local residue mass and repeated-pair tangent obstructions; not externally peer reviewed.

[Thirty-one midpoint valuation bound](r8-positive37-one-zero-thirtyone-midpoint-valuations.md) · [Pole-stable high-sign mass lemma](r8-high-walsh-mass-pole-aggregation-lemma.md).

**Theorem (restricted).** Exactly thirty-one midpoint valuations, five high valuations and no low valuations are impossible in the algebraic one-zero positive R8 branch. This excludes only one size/rank case; no global m≥32 statement.

The only possible five-high Gram rank is5, so choose five independent high references with metric C, diagonal one, off-diagonal alpha,beta=3±theta in F49, theta²=6. Every midpoint projection Z=C^-1 q to the high span has q∈{alpha,beta}^5, n=<Z,Z>. In a hyperbolic normal plane (padding a lower residue rank if necessary) write X=Z+aL+bN and p=ab=(1−n)/2. Defect u!=0 is independent of a,b. High permutation and Frobenius interchange reduce 34 canonical nonsingular high Grams to18; high Gram automorphisms reduce anchor classes, and global defect sign reversal preserves all pair equations and weights. The shared exact code checks these reductions.

## Pole-stable covariance note

For a group with common singular u and high pairing residues, choose exact root t0²=-5 of that residue and exact high pairing reference root c_ref for t0. Exact high-pair subtraction yields
    b_i*(c_i-c_ref)=−t_H/[(t_i+t0)*((9/2)*(c_i+c_ref)+1)].
The bracket and t_i+t0 are units, t_H has positive valuation, so weighted high pairing deviations vanish in residue. Also t_i*b_i=t0*b_i+1/(t_i+t0) has integral correction. Thus full residue column rank of (c,u*c) yields integral group aggregates by a unit minor, for arbitrary pole orders. A single singular pole cannot be integral.

With no low valuation nodes, the exact feature pairing on quadratic forms is alpha*tr(AB)+beta*tr(A)*tr(B), alpha=9/2,beta=−1/2. Exact feature covariance follows from the orthogonal Gram with finite diagonals5+t_i², forcing exact ordinary dimension seven. Invariant inverse contraction is (2/9)*tr(AB)+(1/9)*tr(A)*tr(B), since alpha+7beta=1; all denominators are units. On linear forms it is the ordinary inverse metric. For high-pairing and trace functionals these contractions depend polynomially on the high Gram entries with unit-denominator coefficients. Thus their reduction is valid even if the ordinary residue dimension falls. Applying two high-sign-polynomial feature functionals gives the Walsh mass coefficient as before: within singular groups the weighted deviations from reference high-root products vanish, and integral aggregates reduce to their sign-pattern contribution. This proves the pole-stable extension used below without assuming an integral coordinate basis in a lower residue rank.

## 1. Mass-affine family: nonsingular and all-isotropic singular branches

Apply the pole-stable high-sign mass covariance lemma. For all-nonsingular supports its hypothesis is vacuous. If all singular normal components are isotropic or zero, their high projection is unit (n=1). Exact all34 high Gram census gives unit projection counts and ranks of their (1,q) vectors: 0/0 (22), 1/1 (6), 2/2 (4), 6/6 (2). Within either singular defect sign the corresponding columns are independent; opposite signs separate in paired mass/defect rows. Thus singular aggregates integral and each class containing a singular group has at least two nodes. This excludes singleton singular classes even with arbitrary inter-node pole cancellations, and covariance reduction is valid at lower ordinary residue rank by invariant contraction (unit denominators) from that lemma.

In both situations, B_s total mass over each of32 high-sign classes has affine parity line from 31 fixed Walsh coefficients. At least one absent class among31 nodes fixes the parameter in F49. Every nonzero B class occupied. Any singleton is nonsingular and u²=B^-1−5 (finite roots); each non-singleton occupied class counts ≥2. Define N_B=#nonzero B classes.

Choose a nonisotropic-normal singleton anchor if present: its p0!=0, normalize normal coordinates (1,p0), u0 one of finite square roots; choose one sign by global reversal. For each candidate singleton class with known p,u, g=<Z,Z0>, solve
    P(c)=-2u0*u, p0*a²−(c−g)*a+p=0, b=c−g−p0*a.
All c lie in F49^4 and a,b in F49^8. Even p=0 gives a finite quadratic without dividing by a. Check original equations and build singleton compatibility graph, excluding edges within a class. Its clique bound S implies total≥2*N_B−S. If no such anchor, singleton classes are limited to unit high projections. More efficiently choose entire eligible-class automorphism orbits covering at least 32−N_B classes (or all eligible if fewer). If none selected singleton, total≥32 when threshold met; otherwise an orbit representative is a singleton anchor. The verifier explicitly checks invariance of mass pattern under each Gram automorphism.

Exact all18 orbit masses and anchored singleton graphs give minimum count32 in every high block, zero exceptions. Independent batched graph and direct-pair implementations match the full census exactly. This excludes all-nonsingular supports and all supports whose singular normals are isotropic/zero. It remains to analyze supports with at least one nonisotropic singular type.

## 2. Long repeats incompatible with a nonisotropic singular type

First choose any singular anchor with p0!=0, u0=3 (sign reversal allowed), normal (1,p0). A singular companion u=3 or4 has c∈{1,5} or {2,4}, respectively. Thus p0*a²−(c−g)*a+p=0 gives finite normal geometries in F2401. All277 nonisotropic anchors across18 orbits are saturated exactly (nine unit-projection anchor reps omitted here). Maximal anchored singular clique size/feature-rank counts are (2,2):3066,(3,3):119872,(4,4):19938,(5,5):1694; every such clique has independent feature vectors and at most five types.

Suppose some singular type occurs at least three times. If its normal is nonisotropic, the established repeat-cluster argument gives a nonzero leading split D perpendicular to the high span and anchor. When any noncollinear normal companion exists the full residue rank is seven and its coordinate metric can be taken integral with unit determinant. Comparing to that companion in exact pair equation forces D perpendicular to it unless c=3, u0*u=-1. The two-dimensional normal space then forces a contradiction unless exceptional. If every normal collinear, no lift argument is needed. The finite companion model is: collinear normals with a²=p/p0, b=p0*a and u=P(c) (u0=3), or exceptional c=3,u=2 with the same quadratic in a. All candidate roots in F2401.

Exact graph census across all277 anchors gives maximal clique sizes 2:15689,3:23250,4:1275,5:71,6:34. Apply scalar and five high pole moment equations to every anchored support subset. Group by common u and high pairing roots; require full aggregate column rank before reducing, rank deficiency counted as survivor. Singular mass and defect contributions c*B,u*c*(B+2*n_count), nonsingular b*c,u*b*c, reference high mass three times Gram row sum (scalar 5/5=1 mod7), reference defect zero. Allow all singular counts mod7 with total31 and min possible total≤31, a safe relaxation. All40,802 distinct systems fail, so no nonisotropic singular type occurs≥3 times.

A singular type with nonzero isotropic normal cannot occur≥3 alongside a nonisotropic singular companion: its leading tangent D lies on its own isotropic normal line, and nonisotropic companion normal is not perpendicular to that line. Both singular gives c≠3, contradiction by the same comparison. Presence of such companion ensures actual residue rank seven.

If a repeated≥3 singular anchor has zero normal, any nonzero first split D is in the hyperbolic complement and all nonexceptional companion normals must lie in D^perp. In lower ambient rank all normals already collinear. A nonisotropic singular companion forces that line nonisotropic; fix unit direction and choose its scalar normal a1 with a1²=1−n1. The repeated zero-normal anchor fixes *every* companion u=P(g0) (g0 high projection pairing). Nonexceptional normals are collinear (a²=1−n,b=0); exceptional g0=3 gives u=2, and the fixed nonisotropic singular companion then fixes possible a from P(c1)=-2u*u1 and c1=g1+a1*a, leaving at most two b roots by unit norm. All roots in F49^4. There are15 possible anchor/companion contexts, finite graphs with 96 anchored cliques size3 and9 size2, and39 distinct pole support systems, zero survivors. Thus no long repeat can coexist any nonisotropic singular type.

## 3. Two-repeat tangent and algebraic companion bound

In the remaining case all singular geometric types occur at most twice, and at least one nonisotropic singular anchor exists. Its finite singular-clique census above proves distinct singular features independent, k=number of types≤5. Orthogonality in the 36-dimensional nondegenerate feature pairing gives s_count≥2k: five high and31−s_count nonsingular features are a nondegenerate orthogonal subspace, and the remaining s_count-dimensional nondegenerate complement contains the k-dimensional totally isotropic singular span. Hence s_count≤2k forces equality and every type is repeated exactly twice.

If there are at least two distinct singular types, choose a repeated nonisotropic anchor X0 with normal (1,p0), u0=3. If actual residue rank is below seven, all normals are collinear, so the tangent equation below holds with lambda=0 directly. Otherwise choose integral unit coordinates by lifting a residue unit Gram minor. For its two exact repeated nodes, their exact coordinates cannot coincide: comparison to another midpoint with nonzero t forces equal t, then the pair equation gives t²=-5 and impossible finite weights. Let k0 be minimal positive coordinate valuation of their difference and D its nonzero leading residue. The exact pair comparison with any other midpoint Y shows v(t_i−t_j)≥k0 (unit t_Y and integral bracket). High row differences have extra positive valuation t_H, so D perpendicular to high span. Norm difference makes D perpendicular to anchor. Thus D=(d,−p0*d) in hyperbolic normal coordinates with d!=0. Let tau be leading residue of (t_i−t_j)/pi^k0 (possibly zero). For each distinct companion,
    (2c+1)*d*(b−p0*a) = −u*tau,  u=−P(c)/(2u0).
Hence defining lambda=tau/(2u0*d),
    (2c+1)*(b−p0*a)=lambda*P(c).
A second distinct singular companion has c∈{1,5,2,4} and its finite normal coordinates fix lambda∈F2401 by the displayed identity. It also fixes a second pair constraint for every other midpoint.

Write S=c−g_i (g_i high projection cross with anchor), Dn=b−p0*a, p=ab. Then Dn²=S²−4p0*p. Put T=2c+1. The tangent condition gives necessary polynomial
    Q(c)=T²*(S²−4p0*p)−lambda²*P(c)².
This polynomial cannot vanish identically: if lambda!=0 its evaluation at c=3 is nonzero; otherwise leading coefficient of T²*S² nonzero. For a second singular companion normal (A_j,B_j), define alpha=(A_j+B_j/p0)/2, beta=(A_j−B_j/p0)/2. Its ordinary inner product to a candidate is c_j=g_j+alpha*S+beta*Dn, and P(c_j)=(u_j/u0)*P(c). When T!=0, substitute Dn=lambda*P(c)/T. Multiplying by T² yields
    Num=(g_j+alpha*S)*T+beta*lambda*P(c),
    F=2Num²+2Num*T−T²−(u_j/u0)*P(c)*T².
Compute gcd(Q,F) over F2401. Remove all factors supported on T=0 or P(c)=0 (invalid u=0) or P(c)=±4 (singular u). The remaining degree bounds nonsingular candidate count, because c uniquely determines u,a,b. When c=3 (T=0) possible only lambda=0, test both Dn roots from norm and original companion pair relation; these contribute explicitly at most2. The exact census across49,351 distinct contexts gives maximum22 nonsingular candidates. Therefore with two to four distinct doubled singular types, actual nonsingular count≥31−8=23, impossible.

If five types are doubled, all four companions have same lambda. An integrated exact clique audit (same graph, independent restriction of equal-lambda edges) finds exactly eight tangent-consistent five-type supports. Intersect Q with all four companion F polynomials and test exceptional c=3 against all four. Every one of those eight contexts has zero nonsingular candidates; yet twenty-one actual nonsingular nodes required. This also fails. Thus with a nonisotropic singular normal, the only remaining possibility is a single singular type appearing exactly twice.

## 4. Single nonisotropic singular pair and pole-stable mass

There is only one singular aggregate, integral directly from scalar mass (also by the pole lemma); high sign covariance is therefore exactly the same B_s affine parity line. There are31 total nodes and a repeated geometric pair, so at most30 occupied classes, at least2 absent. Every critical B pattern is finite F49. Choose singular anchor projection index i with p0!=0, u0=3 and normal (1,p0). Its projection class contains at least two nodes irrespective of B_i, and may harmlessly be omitted for further singleton counting. For each other nonzero-B class, a singleton's b=B,u²=B^-1−5, u≠0 nonsingular, and its normal geometries are the finite quadratic candidates determined by this singular anchor exactly as in Section1. Build the singleton graph among those candidates and require pair compatibility with the anchor. If S is its singleton bound, total count≥2+2*N_other−S where N_other counts other nonzero-B classes. Unit coefficient aggregate integrity and invariant covariance justify this even if exact singular weights have high-order poles.

The exact 18 high-orbit reference census tests 1577 critical anchor/pattern systems, with minimum total bound32 in 17 blocks and41 in one block. No exception. This eliminates the final single nonisotropic repeated singular pair case and completes every high-only five-high branch at exactly31 midpoints.


## Exact verification bundle

The following standalone Python verifiers and exact F49^8 C++ multiplication source reproduce the finite computations. The compiled acceleration uses multiplication tensors built from all 64 basis pairs and checks a deterministic random sample against direct field arithmetic; the independent nonsingular verifier constructs every graph edge using Python field operations rather than the batched evaluator. The pure field/polynomial verifiers use only Python standard library. Compile the optional accelerator with `g++ -O3 -shared -fPIC fast_field8.cpp -o fast_field8.so`. The two-repeat polynomial audit has its own isolated namespace, and the integrated five-type test explicitly compares the full maximum-clique subset and restricted tangent graph before evaluating exactly eight supports.

### verify_m31_h5_unit_projection_rank.py

```python
from itertools import product,combinations
from collections import Counter
# F49 theta²=6; alpha,beta=3±theta.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
def dot(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
def inv(A):
 n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [a[n:]for a in M]
def low(r):
 ps=list(combinations(range(1,r),2))
 for bits in product((1,6),repeat=len(ps)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]
def high(h):
 for bits in product((10,45),repeat=h*(h-1)//2):
  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]

pairs7=[(i,j)for i in range(7)for j in range(i,7)]
from itertools import permutations
def refs1():
 seen=set();hp=list(combinations(range(5),2))
 for bits in product((10,45),repeat=10):
  C=[[1 if i==j else 0 for j in range(5)]for i in range(5)]
  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
  sig=min(tuple(C[p[i]][p[j]]for i,j in hp)for p in permutations(range(5)))
  if sig in seen:continue
  seen.add(sig);D=inv(C)
  if D is None:continue
  G=[row+[0,0]for row in C]+[[0]*5+[0,1],[0]*5+[1,0]]
  ref=[]
  for i in range(5):
   x=[0]*7;x[i]=1;ref.append((x,1,0,3))
  ref.append(([0]*5+[1,0],0,1,1));M=[]
  for s in product((10,45),repeat=5):
   Z=[dot(row,s)for row in D]+[0,0];n=dot(s,Z[:5]);C0=ADD[1][NEG[n]]
   U=[0]*6+[7];Y=[0]*5+[MUL[INV[MUL[2][7]]][C0],0]
   M.append((U,Y,Z,n))
  yield G,ref,M


def rank(M):
 M=[list(r)for r in M];p=0
 if not M:return 0
 for j in range(len(M[0])):
  i=next((i for i in range(p,len(M))if M[i][j]),None)
  if i is None:continue
  M[p],M[i]=M[i],M[p];v=INV[M[p][j]];M[p]=[MUL[v][x]for x in M[p]]
  for i in range(p+1,len(M)):
   v=M[i][j]
   if v:M[i]=[ADD[a][NEG[MUL[v][b]]]for a,b in zip(M[i],M[p])]
  p+=1
 return p
st=Counter()
for G,ref,M in refs1():
 U=[(1,)+tuple(dot(row[:5],Z[:5])for row in G[:5])for X,Y,Z,n in M if n==1]
 st[len(U),rank(U)]+=1
assert st==Counter({(0,0):22,(1,1):6,(2,2):4,(6,6):2})
print(st)
# Invariant trace pairing: alpha=9/2, beta=-1/2, dimension 7.
from fractions import Fraction as F
a,b=F(9,2),F(-1,2);assert a+7*b==1 and 1/a==F(2,9) and -b/(a*(a+7*b))==F(1,9)

```

### verify_m31_h5_long_repeat_nonisotropic.py

```python
from itertools import product,combinations
from collections import Counter,defaultdict
p=7;n=4
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def inverse(A):
 M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]




from itertools import permutations
def dot49(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
records=[];seen=set();hp=list(combinations(range(5),2))
for bits in product((10,45),repeat=10):
 C=[[1 if i==j else 0 for j in range(5)]for i in range(5)]
 for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
 sig=min(tuple(C[p[i]][p[j]] if flip==0 else (45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(5))for flip in (0,1))
 if sig in seen:continue
 seen.add(sig)
 Z=[row[:]+[int(i==j)for j in range(5)]for i,row in enumerate(C)]
 for j in range(5):
  i=next((i for i in range(j,5)if Z[i][j]),None)
  if i is None:break
  Z[i],Z[j]=Z[j],Z[i];v=INV[Z[j][j]];Z[j]=[MUL[v][x]for x in Z[j]]
  for i in range(5):
   if i!=j:
    v=Z[i][j];Z[i]=[ADD[a][NEG[MUL[v][b]]]for a,b in zip(Z[i],Z[j])]
 else:
  D=[row[5:]for row in Z];M=[]
  for s in product((10,45),repeat=5):
   z=tuple(dot49(row,s)for row in D);M.append((s,z,dot49(s,z)))
  autos=[p for p in permutations(range(5))if all(C[p[i]][p[j]]==C[i][j]for i,j in hp)]
  anchors=[v for v in M if v[0]==min(tuple(v[0][p[i]]for i in range(5))for p in autos)]
  records.append((M,anchors))
print('graphs',len(seen),'nonsing high blocks',len(records),flush=True)
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
def ea(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def e49(x):return(x,0)
def ei(x):
 a,b=x;t=INV[ADD[MUL[a][a]][NEG[MUL[delta][MUL[b][b]]]]];assert t
 return(MUL[a][t],NEG[MUL[b][t]])
def ep(c):return ea(ea(em(e49(2),em(c,c)),em(e49(2),c)),e49(6))
ROOT2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=em(x,x)
 if y[1]==0:ROOT2.setdefault(y[0],x)
assert len(ROOT2)==49
def roots(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]]
 rr=set(em(ea(e49(NEG[b]),z),e49(INV[MUL[2][a]]))for z in (ROOT2[d],en(ROOT2[d])))
 for x in rr:assert ea(ea(em(e49(a),em(x,x)),em(e49(b),x)),e49(c))==(0,0)
 return rr
def maximal_cliques(adj):
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0
  mask=P&~adj[u]
  while mask:
   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi
   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi
 rec(0,(1<<len(adj))-1,0);return out
def rank(M):
 M=[list(r)for r in M];p=0
 for j in range(len(M[0])):
  i=next((i for i in range(p,len(M))if M[i][j]!=(0,0)),None)
  if i is None:continue
  M[p],M[i]=M[i],M[p];v=ei(M[p][j]);M[p]=[em(v,x)for x in M[p]]
  for i in range(p+1,len(M)):
   v=M[i][j]
   if v!=(0,0):M[i]=[ea(a,en(em(v,b)))for a,b in zip(M[i],M[p])]
  p+=1
  if p==len(M):break
 return p
def feats(t):
 s,z,a,b,u=t;Y=[e49(v)for v in z]+[a,b]
 return [em(Y[i],Y[j])for i in range(7)for j in range(i,7)]+Y+[e49(u)]


ZERO=(0,0);ONE=(1,0)
def moment(recs,C):
 sg=list(set((s,u)for s,z,a,b,u in recs if em(u,u)==e49(2)))
 non=[(s,u)for s,z,a,b,u in recs if em(u,u)!=e49(2)];ns=len(sg)
 sums=[dot49(row,[1]*5)for row in C];rows=[]
 for row in range(6):
  ca=e49(1 if row==0 else MUL[3][sums[row-1]]);cd=ZERO
  for s,u in non:
   c=e49(1 if row==0 else s[row-1]);beta=ei(ea(e49(5),em(u,u)));bc=em(beta,c);ca=ea(ca,bc);cd=ea(cd,em(u,bc))
  ma=[];md=[];na=[];nd=[]
  for s,u in sg:
   c=e49(1 if row==0 else s[row-1]);ma.append(c);md.append(em(u,c));na.append(ZERO);nd.append(em(e49(2),em(u,c)))
  rows.extend((ma+na+[en(ca)],md+nd+[en(cd)]))
 rk=0
 for j in range(ns):
  i=next((i for i in range(rk,len(rows))if rows[i][j]!=ZERO),None)
  if i is None:continue
  rows[rk],rows[i]=rows[i],rows[rk];v=ei(rows[rk][j]);rows[rk]=[em(v,x)for x in rows[rk]]
  for i in range(rk+1,len(rows)):
   v=rows[i][j]
   if v!=ZERO:rows[i]=[ea(a,en(em(v,b)))for a,b in zip(rows[i],rows[rk])]
  rk+=1
 if rk<ns:return ('rank',rk,ns)
 mat=[]
 def flat(v):return (v[0]%7,v[0]//7,v[1]%7,v[1]//7)
 for row in rows[rk:]:
  assert all(x==ZERO for x in row[:ns])
  mat.extend(tuple(q)for q in zip(*(flat(x)for x in row[ns:]))if any(q))
 mat.append((1,)*ns+((31-len(non))%7,))
 for cnt in product(range(7),repeat=ns):
  if sum(v or 7 for v in cnt)+len(non)>31:continue
  if all((sum(a*b for a,b in zip(r,cnt))-r[-1])%7==0 for r in mat):return cnt
 return ()
stats=Counter();clstats=Counter();surv=Counter();examples={};tested=set()
for k,(M,anchors)in enumerate(records):
 base=M[0][1];q0=M[0][0];D=[[0]*5 for _ in range(5)]
 for j in range(5):
  ss=list(q0);ss[j]=45 if ss[j]==10 else 10
  z=next(v[1]for v in M if v[0]==tuple(ss));v=INV[ADD[ss[j]][NEG[q0[j]]]]
  for i in range(5):D[i][j]=MUL[v][ADD[z[i]][NEG[base[i]]]]
 C0=[row[:]+[int(i==j)for j in range(5)]for i,row in enumerate(D)]
 for j in range(5):
  i=next(i for i in range(j,5)if C0[i][j]);C0[i],C0[j]=C0[j],C0[i];v=INV[C0[j][j]];C0[j]=[MUL[v][x]for x in C0[j]]
  for i in range(5):
   if i!=j:
    v=C0[i][j];C0[i]=[ADD[a][NEG[MUL[v][b]]]for a,b in zip(C0[i],C0[j])]
 C=[row[5:]for row in C0]
 for s0,z0,n0 in anchors:
  p0=MUL[INV[2]][ADD[1][NEG[n0]]]
  if not p0:continue
  anchor=(s0,z0,ONE,e49(p0),e49(3));types=[anchor]
  for s,z,n in M:
   p=MUL[INV[2]][ADD[1][NEG[n]]];h=dot49(s,z0)
   for a in set((ROOT2[MUL[p][INV[p0]]],en(ROOT2[MUL[p][INV[p0]]]))):
    b=em(e49(p0),a);c=ea(e49(h),ea(b,em(e49(p0),a)));u=ep(c)
    if u!=ZERO:types.append((s,z,a,b,u))
   for a in roots(p0,ADD[h][NEG[3]],p):
    b=ea(e49(ADD[3][NEG[h]]),en(em(e49(p0),a)));types.append((s,z,a,b,e49(2)))
  types=list(dict.fromkeys(types));stats[len(types)]+=1;N=len(types);adj=[0]*N
  for i,j in combinations(range(N),2):
   s,x,a,b,u=types[i];t,y,aa,bb,v=types[j]
   c=ea(e49(dot49(s,y)),ea(em(a,bb),em(b,aa)))
   if ep(c)==em(e49(5),em(u,v)):adj[i]|=1<<j;adj[j]|=1<<i
  for mask in maximal_cliques(adj):
   if not mask&1:continue
   rr=[types[i]for i in range(N)if mask>>i&1];clstats[len(rr)]+=1
   for j in range(1,len(rr)+1):
    for sub in combinations(range(len(rr)),j):
     if 0 not in sub:continue
     tt=[rr[i]for i in sub];key=(tuple(tuple(row)for row in C),tuple(sorted((s,u)for s,z,a,b,u in tt)))
     if key in tested:continue
     tested.add(key);v=moment(tt,C)
     if v:surv[len(tt)]+=1;examples.setdefault(len(tt),(C,tt,v))
 print('block',k+1,'cliques',clstats,'tested',len(tested),'survivors',surv,flush=True)
print('candidate counts',stats,'cliques',clstats,'tested',len(tested),'survivors',surv,'examples',examples)

assert len(tested)==40802 and not surv and sum(stats.values())==277

```

### verify_m31_h5_long_repeat_zero_with_nonisotropic.py

```python
from itertools import product,combinations
from collections import Counter,defaultdict
p=7;n=4
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def inverse(A):
 M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]




from itertools import permutations
def dot49(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
records=[];seen=set();hp=list(combinations(range(5),2))
for bits in product((10,45),repeat=10):
 C=[[1 if i==j else 0 for j in range(5)]for i in range(5)]
 for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
 sig=min(tuple(C[p[i]][p[j]] if flip==0 else (45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(5))for flip in (0,1))
 if sig in seen:continue
 seen.add(sig)
 Z=[row[:]+[int(i==j)for j in range(5)]for i,row in enumerate(C)]
 for j in range(5):
  i=next((i for i in range(j,5)if Z[i][j]),None)
  if i is None:break
  Z[i],Z[j]=Z[j],Z[i];v=INV[Z[j][j]];Z[j]=[MUL[v][x]for x in Z[j]]
  for i in range(5):
   if i!=j:
    v=Z[i][j];Z[i]=[ADD[a][NEG[MUL[v][b]]]for a,b in zip(Z[i],Z[j])]
 else:
  D=[row[5:]for row in Z];M=[]
  for s in product((10,45),repeat=5):
   z=tuple(dot49(row,s)for row in D);M.append((s,z,dot49(s,z)))
  autos=[p for p in permutations(range(5))if all(C[p[i]][p[j]]==C[i][j]for i,j in hp)]
  anchors=[v for v in M if v[0]==min(tuple(v[0][p[i]]for i in range(5))for p in autos)]
  records.append((M,anchors))
print('graphs',len(seen),'nonsing high blocks',len(records),flush=True)
def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def pa(a,b):
 c=[0]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=ADD[c[i]][x]
 return trim(c)
def pm(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]
 return trim(c)
def ps(a,s):return trim([MUL[x][s]for x in a])
def pe(a,x):
 y=0
 for c in reversed(a):y=ADD[MUL[y][x]][c]
 return y
def div(a,b):
 a=trim(a);q=[0]*max(0,len(a)-len(b)+1)
 while len(a)>=len(b):
  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t
  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]
  a=trim(a)
 return trim(q),a
irreducible_quads=[(a,b,1)for a in range(1,49)for b in range(49)if not any(pe((a,b,1),x)==0 for x in range(49))]
def factor(a):
 a=ps(a,INV[a[-1]]);out=[]
 for x in range(49):
  f=(NEG[x],1)
  while len(a)>1 and pe(a,x)==0:
   q,r=div(a,f);assert not r;a=q;out.append(f)
 if len(a)>4:
  for f in irreducible_quads:
   q,r=div(a,f)
   if not r:out.append(f);a=q;break
 if len(a)>1:out.append(tuple(a))
 return out

from collections import defaultdict
from functools import lru_cache
from random import Random
rng=Random(29061)
# Generic exact finite-field tower, normalized immutable tuples.
class Base:
 size=49;zero=0;one=1
 def a(self,x,y):return ADD[x][y]
 def n(self,x):return NEG[x]
 def m(self,x,y):return MUL[x][y]
 def i(self,x):assert x;return INV[x]
 def embed(self,x):return x
 def rand(self):return rng.randrange(49)
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
class Ext:
 def __init__(self,F,f):
  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d
  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)
 def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))
 def n(self,x):return tuple(self.F.n(a)for a in x)
 def m(self,x,y):
  F=self.F;d=self.d;c=[F.zero]*(2*d-1)
  for i,a in enumerate(x):
   if a==F.zero:continue
   for j,b in enumerate(y):
    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))
  for j in range(2*d-2,d-1,-1):
   if c[j]==F.zero:continue
   for i,a in enumerate(self.f[:-1]):
    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))
  return tuple(c[:d])
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
 @lru_cache(None)
 def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)
 def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)
 def rand(self):return tuple(self.F.rand()for _ in range(self.d))
F=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)
E2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2
D2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))
E4=Ext(E2,[E2.n(D2),E2.zero,E2.one])
# fixed cubic irreducible over F49
f3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))
K3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)
E6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])
# polynomial arithmetic and exact splitting in fields containing all roots.
def tr(a,F):
 a=list(a)
 while a and a[-1]==F.zero:a.pop()
 return a
def pa0(a,b,F):
 c=[F.zero]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=F.a(c[i],x)
 return tr(c,F)
def pm0(a,b,F):
 c=[F.zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))
 return tr(c,F)
def ps0(a,s,F):return tr([F.m(x,s)for x in a],F)
def div0(a,b,F):
 a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t
  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))
  a=tr(a,F)
 return tr(q,F),a
def gcd0(a,b,F):
 while b:a,b=b,div0(a,b,F)[1]
 return ps0(a,F.i(a[-1]),F) if a else []
def powmod(a,k,f,F):
 y=[F.one]
 while k:
  if k&1:y=div0(pm0(y,a,F),f,F)[1]
  a=div0(pm0(a,a,F),f,F)[1];k//=2
 return y
def pe0(a,x,F):
 y=F.zero
 for c in reversed(a):y=F.a(F.m(y,x),c)
 return y
def split(f,F):
 if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]
 for _ in range(1000):
  a=[F.rand(),F.one]
  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)
  h=gcd0(g,f,F)
  if 1<len(h)<len(f):
   q,r=div0(f,h,F);assert not r
   return split(h,F)+split(q,F)
 raise AssertionError('split exhausted')


FF=E4;E=FF.embed
sq2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);v=E2.m(x,x)
 if v[1]==0:sq2.setdefault(v[0],x)
assert len(sq2)==49
def emb2(x):return(x,E2.zero)
@lru_cache(None)
def sqrt4(x):
 if x==FF.zero:return FF.zero
 rr=split([FF.n(x),FF.zero,FF.one],FF);assert len(rr)==2 and all(FF.m(a,a)==x for a in rr)
 return rr[0]
def P(c):return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.zero)
@lru_cache(None)
def compat(A,B,g):
 a,b,u=A;aa,bb,v=B;c=FF.a(E(g),FF.a(FF.m(a,aa),FF.m(b,bb)))
 return FF.a(P(c),FF.m(E(2),FF.m(u,v)))==FF.zero
def maximal_cliques(adj):
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  z=P|X;i=max((j for j in range(len(adj))if z>>j&1),key=lambda j:(P&adj[j]).bit_count())if z else 0
  m=P&~adj[i]
  while m:
   v=m&-m;j=v.bit_length()-1;m^=v;rec(R|v,P&adj[j],X&adj[j]);P^=v;X|=v
 rec(0,(1<<len(adj))-1,0);return out
def moment(rr,C):
 sg=list(set((s,u)for s,z,(a,b,u)in rr if FF.m(u,u)==E(2)));non=[(s,u)for s,z,(a,b,u)in rr if FF.m(u,u)!=E(2)];ns=len(sg);rows=[]
 sums=[dot49(row,[1]*5)for row in C]
 for row in range(6):
  ca=E(1 if row==0 else MUL[3][sums[row-1]]);cd=FF.zero
  for s,u in non:
   c=E(1 if row==0 else s[row-1]);beta=FF.i(FF.a(E(5),FF.m(u,u)));bc=FF.m(beta,c);ca=FF.a(ca,bc);cd=FF.a(cd,FF.m(u,bc))
  ma=[];md=[];na=[];nd=[]
  for s,u in sg:
   c=E(1 if row==0 else s[row-1]);ma.append(c);md.append(FF.m(u,c));na.append(FF.zero);nd.append(FF.m(E(2),FF.m(u,c)))
  rows.extend((ma+na+[FF.n(ca)],md+nd+[FF.n(cd)]))
 rank=0
 for j in range(ns):
  i=next((i for i in range(rank,len(rows))if rows[i][j]!=FF.zero),None)
  if i is None:continue
  rows[rank],rows[i]=rows[i],rows[rank];v=FF.i(rows[rank][j]);rows[rank]=[FF.m(v,x)for x in rows[rank]]
  for i in range(rank+1,len(rows)):
   v=rows[i][j]
   if v!=FF.zero:rows[i]=[FF.a(a,FF.n(FF.m(v,b)))for a,b in zip(rows[i],rows[rank])]
  rank+=1
 if rank<ns:return ('rank',rank,ns)
 def flat(x):
  if isinstance(x,int):return (x%7,x//7)
  return sum((flat(y)for y in x),())
 mat=[]
 for row in rows[rank:]:
  assert all(x==FF.zero for x in row[:ns]);mat.extend(tuple(q)for q in zip(*(flat(x)for x in row[ns:]))if any(q))
 mat.append((1,)*ns+((31-len(non))%7,))
 for cnt in product(range(7),repeat=ns):
  if sum(v or 7 for v in cnt)+len(non)>31:continue
  if all((sum(a*b for a,b in zip(r,cnt))-r[-1])%7==0 for r in mat):return cnt
 return ()
stats=Counter();clstats=Counter();surv=Counter();tested=set();examples={}
for M,anchors in records:
 base=M[0][1];q0=M[0][0];D=[[0]*5 for _ in range(5)]
 for j in range(5):
  ss=list(q0);ss[j]=45 if ss[j]==10 else 10;z=next(v[1]for v in M if v[0]==tuple(ss));v=INV[ADD[ss[j]][NEG[q0[j]]]]
  for i in range(5):D[i][j]=MUL[v][ADD[z[i]][NEG[base[i]]]]
 C0=[row[:]+[int(i==j)for j in range(5)]for i,row in enumerate(D)]
 for j in range(5):
  i=next(i for i in range(j,5)if C0[i][j]);C0[i],C0[j]=C0[j],C0[i];v=INV[C0[j][j]];C0[j]=[MUL[v][x]for x in C0[j]]
  for i in range(5):
   if i!=j:
    v=C0[i][j];C0[i]=[ADD[a][NEG[MUL[v][b]]]for a,b in zip(C0[i],C0[j])]
 C=[row[5:]for row in C0]
 for s0,z0,n0 in anchors:
  if n0!=1:continue
  anchor=(s0,z0,(FF.zero,FF.zero,E(3)))
  for s1,z1,n1 in M:
   if n1==1:continue
   u1=P(E(dot49(s1,z0)))
   if FF.m(u1,u1)!=E(2):continue
   a1=sqrt4(E(ADD[1][NEG[n1]]));comp=(s1,z1,(a1,FF.zero,u1));tv=[anchor,comp]
   for s,z,n in M:
    g0=dot49(s,z0);u=P(E(g0))
    if u==FF.zero:continue
    C0=E(ADD[1][NEG[n]])
    if g0!=3:
     a=sqrt4(C0)
     for v in set((a,FF.n(a))):tv.append((s,z,(v,FF.zero,u)))
    else:
     # exceptional normal arbitrary but c1 gives a via pair to fixed nonisotropic singular companion.
     g1=dot49(s,z1)
     # c²+c−1/2+u*u1=0 -> discr =1−4*(−1/2+u*u1)
     disc=FF.a(E(3),FF.n(FF.m(E(4),FF.m(u,u1))))
     root=sqrt4(disc)
     for c in set(FF.m(FF.a(E(6),v),E(INV[2]))for v in (root,FF.n(root))):
      assert FF.a(P(c),FF.m(E(2),FF.m(u,u1)))==FF.zero
      a=FF.m(FF.a(c,FF.n(E(g1))),FF.i(a1));b=sqrt4(FF.a(C0,FF.n(FF.m(a,a))))
      for v in set((b,FF.n(b))):tv.append((s,z,(a,v,u)))
   tv=list(dict.fromkeys(tv));stats[len(tv)]+=1;adj=[0]*len(tv)
   for i,j in combinations(range(len(tv)),2):
    if compat(tv[i][2],tv[j][2],dot49(tv[i][0],tv[j][1])):adj[i]|=1<<j;adj[j]|=1<<i
   for mask in maximal_cliques(adj):
    if mask&3!=3:continue
    rr=[tv[i]for i in range(len(tv))if mask>>i&1];clstats[len(rr)]+=1
    for j in range(2,len(rr)+1):
     for sub in combinations(range(len(rr)),j):
      if 0 not in sub or 1 not in sub:continue
      ss=[rr[i]for i in sub];key=(tuple(tuple(row)for row in C),tuple(sorted((s,u)for s,z,(a,b,u)in ss)))
      if key in tested:continue
      tested.add(key);v=moment(ss,C)
      if v:surv[len(ss)]+=1;examples.setdefault(len(ss),(C,ss,v))
print('candidate counts',stats,'cliques',clstats,'tested',len(tested),'survivors',surv,'examples',examples)

assert sum(stats.values())==15 and len(tested)==39 and not surv

```

### verify_m31_h5_tangent_multigcd.py

```python
from itertools import product,combinations
from collections import Counter,defaultdict
p=7;n=4
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def inverse(A):
 M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]




from itertools import permutations
def dot49(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
records=[];seen=set();hp=list(combinations(range(5),2))
for bits in product((10,45),repeat=10):
 C=[[1 if i==j else 0 for j in range(5)]for i in range(5)]
 for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
 sig=min(tuple(C[p[i]][p[j]] if flip==0 else (45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(5))for flip in (0,1))
 if sig in seen:continue
 seen.add(sig)
 Z=[row[:]+[int(i==j)for j in range(5)]for i,row in enumerate(C)]
 for j in range(5):
  i=next((i for i in range(j,5)if Z[i][j]),None)
  if i is None:break
  Z[i],Z[j]=Z[j],Z[i];v=INV[Z[j][j]];Z[j]=[MUL[v][x]for x in Z[j]]
  for i in range(5):
   if i!=j:
    v=Z[i][j];Z[i]=[ADD[a][NEG[MUL[v][b]]]for a,b in zip(Z[i],Z[j])]
 else:
  D=[row[5:]for row in Z];M=[]
  for s in product((10,45),repeat=5):
   z=tuple(dot49(row,s)for row in D);M.append((s,z,dot49(s,z)))
  autos=[p for p in permutations(range(5))if all(C[p[i]][p[j]]==C[i][j]for i,j in hp)]
  anchors=[v for v in M if v[0]==min(tuple(v[0][p[i]]for i in range(5))for p in autos)]
  records.append((M,anchors))
print('graphs',len(seen),'nonsing high blocks',len(records),flush=True)
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
def ea(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def e49(x):return(x,0)
def ei(x):
 a,b=x;t=INV[ADD[MUL[a][a]][NEG[MUL[delta][MUL[b][b]]]]];assert t
 return(MUL[a][t],NEG[MUL[b][t]])
def ep(c):return ea(ea(em(e49(2),em(c,c)),em(e49(2),c)),e49(6))
ROOT2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=em(x,x)
 if y[1]==0:ROOT2.setdefault(y[0],x)
assert len(ROOT2)==49
def roots(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]]
 rr=set(em(ea(e49(NEG[b]),z),e49(INV[MUL[2][a]]))for z in (ROOT2[d],en(ROOT2[d])))
 for x in rr:assert ea(ea(em(e49(a),em(x,x)),em(e49(b),x)),e49(c))==(0,0)
 return rr
def maximal_cliques(adj):
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0
  mask=P&~adj[u]
  while mask:
   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi
   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi
 rec(0,(1<<len(adj))-1,0);return out
def rank(M):
 M=[list(r)for r in M];p=0
 for j in range(len(M[0])):
  i=next((i for i in range(p,len(M))if M[i][j]!=(0,0)),None)
  if i is None:continue
  M[p],M[i]=M[i],M[p];v=ei(M[p][j]);M[p]=[em(v,x)for x in M[p]]
  for i in range(p+1,len(M)):
   v=M[i][j]
   if v!=(0,0):M[i]=[ea(a,en(em(v,b)))for a,b in zip(M[i],M[p])]
  p+=1
  if p==len(M):break
 return p
def feats(t):
 s,z,a,b,u=t;Y=[e49(v)for v in z]+[a,b]
 return [em(Y[i],Y[j])for i in range(7)for j in range(i,7)]+Y+[e49(u)]

# Keep polynomial namespace isolated from geometry loop variables.
poly_src='from functools import lru_cache\n# Exact polynomial arithmetic in F2401, elements pairs over F49.\nZERO=(0,0);ONE=(1,0)\ndef tr(a):\n a=list(a)\n while a and a[-1]==ZERO:a.pop()\n return a\ndef pa(a,b):\n c=[ZERO]*max(len(a),len(b))\n for i,x in enumerate(a):c[i]=x\n for i,x in enumerate(b):c[i]=ea(c[i],x)\n return tr(c)\ndef pm(a,b):\n if not a or not b:return []\n c=[ZERO]*(len(a)+len(b)-1)\n for i,x in enumerate(a):\n  for j,y in enumerate(b):c[i+j]=ea(c[i+j],em(x,y))\n return tr(c)\ndef ps(a,s):return tr([em(x,s)for x in a])\ndef pd(a,b):\n a=tr(a);q=[ZERO]*max(0,len(a)-len(b)+1);v=ei(b[-1])\n while len(a)>=len(b):\n  k=len(a)-len(b);t=em(a[-1],v);q[k]=t\n  for j,x in enumerate(b):a[k+j]=ea(a[k+j],en(em(t,x)))\n  a=tr(a)\n return tr(q),a\ndef gcd(a,b):\n while b:a,b=b,pd(a,b)[1]\n return ps(a,ei(a[-1]))if a else []\nP=[e49(6),e49(2),e49(2)];T=[ONE,e49(2)]\nbad=pm(T,pm(P,pm(pa(P,[e49(4)]),pa(P,[e49(3)]))))\n@lru_cache(None)\ndef ub(p0,lam,alpha,beta,ratio,p,gi,gj):\n S=[e49(NEG[gi]),ONE]\n Q=pa(pm(pm(T,T),pa(pm(S,S),[e49(NEG[MUL[4][MUL[p0][p]]])])),ps(pm(P,P),en(em(lam,lam))))\n assert Q\n Num=pa(pm(pa([e49(gj)],ps(S,alpha)),T),ps(P,em(beta,lam)))\n F=pa(pa(ps(pm(Num,Num),e49(2)),ps(pm(Num,T),e49(2))),ps(pm(T,T),e49(6)))\n F=pa(F,ps(pm(P,pm(T,T)),en(e49(ratio))))\n G=gcd(Q,F)\n while len(G)>1:\n  d=gcd(G,bad)\n  if len(d)<=1:break\n  G,r=pd(G,d);assert not r\n count=max(0,len(G)-1)\n # Exceptional c=3 is possible only lambda=0, and u=2 nonsingular.\n if lam==ZERO:\n  sg=e49(ADD[3][NEG[gi]]);disc=ADD[MUL[ADD[3][NEG[gi]]][ADD[3][NEG[gi]]]][NEG[MUL[4][MUL[p0][p]]]]\n  for z in set((ROOT2[disc],en(ROOT2[disc]))):\n   cj=ea(e49(gj),ea(em(alpha,sg),em(beta,z)))\n   if ep(cj)==e49(MUL[ratio][2]):count+=1\n return count\n\ndef ubmulti(p0,lam,companions,p,gi,gs):\n S=[e49(NEG[gi]),ONE]\n Q=pa(pm(pm(T,T),pa(pm(S,S),[e49(NEG[MUL[4][MUL[p0][p]]])])),ps(pm(P,P),en(em(lam,lam))))\n assert Q\n G=Q\n for (alpha,beta,ratio),gj in zip(companions,gs):\n  Num=pa(pm(pa([e49(gj)],ps(S,alpha)),T),ps(P,em(beta,lam)))\n  F=pa(pa(ps(pm(Num,Num),e49(2)),ps(pm(Num,T),e49(2))),ps(pm(T,T),e49(6)))\n  F=pa(F,ps(pm(P,pm(T,T)),en(e49(ratio))))\n  G=gcd(G,F)\n while len(G)>1:\n  h=gcd(G,bad)\n  if len(h)<=1:break\n  G,r=pd(G,h);assert not r\n count=max(0,len(G)-1)\n if lam==ZERO:\n  sg=e49(ADD[3][NEG[gi]]);disc=ADD[MUL[ADD[3][NEG[gi]]][ADD[3][NEG[gi]]]][NEG[MUL[4][MUL[p0][p]]]]\n  for z in set((ROOT2[disc],en(ROOT2[disc]))):\n   if all(ep(ea(e49(gj),ea(em(alpha,sg),em(beta,z))))==e49(MUL[ratio][2])for (alpha,beta,ratio),gj in zip(companions,gs)):count+=1\n return count\n'
poly_ns=globals().copy();exec(poly_src,poly_ns);ubmulti=poly_ns['ubmulti'];multi=Counter()
stats=Counter();clstats=Counter();lambdas=Counter();recstats=Counter();zero_anchor=0;consistent=Counter()
for k,(M,anchors)in enumerate(records):
 for s0,z0,n0 in anchors:
  p0=MUL[INV[2]][ADD[1][NEG[n0]]]
  if not p0:zero_anchor+=1;continue
  u0=3;anchor=(s0,z0,e49(1),e49(p0),u0);types=[anchor];lm=set();lmap={}
  for s,z,n in M:
   p=MUL[INV[2]][ADD[1][NEG[n]]];h=dot49(s,z0)
   for u,cl in ((3,(1,5)),(4,(2,4))):
    for c in cl:
     for a in roots(p0,ADD[h][NEG[c]],p):
      b=ea(e49(ADD[c][NEG[h]]),en(em(e49(p0),a)))
      assert em(a,b)==e49(p)
      t=(s,z,a,b,u)
      if t!=anchor:
       types.append(t)
       # lambda=(9c+1)*(b−p0*a)/P(c)
       lam=em(em(e49(ADD[MUL[2][c]][1]),ea(b,en(em(e49(p0),a)))),ei(ep(e49(c))));lm.add(lam);lmap[t]=lam
  types=list(dict.fromkeys(types));stats[len(types)]+=1;lambdas[len(lm)]+=1;N=len(types);adj=[0]*N
  for i,j in combinations(range(N),2):
   s,x,a,b,u=types[i];t,y,aa,bb,v=types[j]
   c=ea(e49(dot49(s,y)),ea(em(a,bb),em(b,aa)))
   if ep(c)==e49(MUL[5][MUL[u][v]]):adj[i]|=1<<j;adj[j]|=1<<i
  org=maximal_cliques(adj);restrict=adj[:]
  for i,j in combinations(range(1,N),2):
   if lmap[types[i]]!=lmap[types[j]]:restrict[i]&=~(1<<j);restrict[j]&=~(1<<i)
  p1={mask for mask in org if mask&1 and mask.bit_count()==5 and len(set(lmap[types[i]]for i in range(1,N)if mask>>i&1))==1}
  p2={mask for mask in maximal_cliques(restrict)if mask&1 and mask.bit_count()==5}
  assert p1==p2,(k,s0,len(p1),len(p2))
  for mask in p1:
   rrr=[types[j]for j in range(1,N)if mask>>j&1];lam0=lmap[rrr[0]];comp=[]
   for ss,zz,aa,bb,uu in rrr:
    al=em(e49(INV[2]),ea(aa,em(bb,e49(INV[p0]))));be=em(e49(INV[2]),ea(aa,en(em(bb,e49(INV[p0])))))
    comp.append((al,be,MUL[uu][INV[3]]))
   total=sum(ubmulti(p0,lam0,comp,MUL[INV[2]][ADD[1][NEG[nn]]],dot49(ss,z0),[dot49(ss,zz)for tt,zz,aa,bb,uu in rrr])for ss,xx,nn in M)
   multi[total]+=1
  for mask in org:
   if not mask&1:continue
   rr=[types[i]for i in range(N)if mask>>i&1];m=len(rr);r=rank([feats(t)for t in rr]);clstats[m,r]+=1
   cc=Counter(lmap[t]for t in rr if t!=anchor)
   consistent[max(cc.values(),default=0)+1]+=1
 if k%3==0:print('record',k+1,'cliques',clstats,'lambda counts',lambdas,flush=True)
print('candidate counts',stats,'lambda counts',lambdas,'clique ranks',clstats,'zero/nonisotropic omitted anchors',zero_anchor,'tangent consistent subsets',consistent)

print("integrated audited five-type bounds",multi)
assert sum(multi.values())==consistent[5] and max(multi,default=0)<21

assert clstats==Counter({(3,3):119872,(4,4):19938,(2,2):3066,(5,5):1694}) and multi==Counter({0:8})

```

### verify_m31_h5_two_singular_tangent_gcd.py

```python
from itertools import product,combinations
from collections import Counter,defaultdict
p=7;n=4
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def inverse(A):
 M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]




from itertools import permutations
def dot49(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
records=[];seen=set();hp=list(combinations(range(5),2))
for bits in product((10,45),repeat=10):
 C=[[1 if i==j else 0 for j in range(5)]for i in range(5)]
 for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
 sig=min(tuple(C[p[i]][p[j]] if flip==0 else (45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(5))for flip in (0,1))
 if sig in seen:continue
 seen.add(sig)
 Z=[row[:]+[int(i==j)for j in range(5)]for i,row in enumerate(C)]
 for j in range(5):
  i=next((i for i in range(j,5)if Z[i][j]),None)
  if i is None:break
  Z[i],Z[j]=Z[j],Z[i];v=INV[Z[j][j]];Z[j]=[MUL[v][x]for x in Z[j]]
  for i in range(5):
   if i!=j:
    v=Z[i][j];Z[i]=[ADD[a][NEG[MUL[v][b]]]for a,b in zip(Z[i],Z[j])]
 else:
  D=[row[5:]for row in Z];M=[]
  for s in product((10,45),repeat=5):
   z=tuple(dot49(row,s)for row in D);M.append((s,z,dot49(s,z)))
  autos=[p for p in permutations(range(5))if all(C[p[i]][p[j]]==C[i][j]for i,j in hp)]
  anchors=[v for v in M if v[0]==min(tuple(v[0][p[i]]for i in range(5))for p in autos)]
  records.append((M,anchors))
print('graphs',len(seen),'nonsing high blocks',len(records),flush=True)
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
def ea(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def e49(x):return(x,0)
def ei(x):
 a,b=x;t=INV[ADD[MUL[a][a]][NEG[MUL[delta][MUL[b][b]]]]];assert t
 return(MUL[a][t],NEG[MUL[b][t]])
def ep(c):return ea(ea(em(e49(2),em(c,c)),em(e49(2),c)),e49(6))
ROOT2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=em(x,x)
 if y[1]==0:ROOT2.setdefault(y[0],x)
assert len(ROOT2)==49
def roots(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]]
 rr=set(em(ea(e49(NEG[b]),z),e49(INV[MUL[2][a]]))for z in (ROOT2[d],en(ROOT2[d])))
 for x in rr:assert ea(ea(em(e49(a),em(x,x)),em(e49(b),x)),e49(c))==(0,0)
 return rr
def maximal_cliques(adj):
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0
  mask=P&~adj[u]
  while mask:
   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi
   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi
 rec(0,(1<<len(adj))-1,0);return out
def rank(M):
 M=[list(r)for r in M];p=0
 for j in range(len(M[0])):
  i=next((i for i in range(p,len(M))if M[i][j]!=(0,0)),None)
  if i is None:continue
  M[p],M[i]=M[i],M[p];v=ei(M[p][j]);M[p]=[em(v,x)for x in M[p]]
  for i in range(p+1,len(M)):
   v=M[i][j]
   if v!=(0,0):M[i]=[ea(a,en(em(v,b)))for a,b in zip(M[i],M[p])]
  p+=1
  if p==len(M):break
 return p
def feats(t):
 s,z,a,b,u=t;Y=[e49(v)for v in z]+[a,b]
 return [em(Y[i],Y[j])for i in range(7)for j in range(i,7)]+Y+[e49(u)]


poly_ns=globals().copy();exec('from functools import lru_cache\n# Exact polynomial arithmetic in F2401, elements pairs over F49.\nZERO=(0,0);ONE=(1,0)\ndef tr(a):\n a=list(a)\n while a and a[-1]==ZERO:a.pop()\n return a\ndef pa(a,b):\n c=[ZERO]*max(len(a),len(b))\n for i,x in enumerate(a):c[i]=x\n for i,x in enumerate(b):c[i]=ea(c[i],x)\n return tr(c)\ndef pm(a,b):\n if not a or not b:return []\n c=[ZERO]*(len(a)+len(b)-1)\n for i,x in enumerate(a):\n  for j,y in enumerate(b):c[i+j]=ea(c[i+j],em(x,y))\n return tr(c)\ndef ps(a,s):return tr([em(x,s)for x in a])\ndef pd(a,b):\n a=tr(a);q=[ZERO]*max(0,len(a)-len(b)+1);v=ei(b[-1])\n while len(a)>=len(b):\n  k=len(a)-len(b);t=em(a[-1],v);q[k]=t\n  for j,x in enumerate(b):a[k+j]=ea(a[k+j],en(em(t,x)))\n  a=tr(a)\n return tr(q),a\ndef gcd(a,b):\n while b:a,b=b,pd(a,b)[1]\n return ps(a,ei(a[-1]))if a else []\nP=[e49(6),e49(2),e49(2)];T=[ONE,e49(2)]\nbad=pm(T,pm(P,pm(pa(P,[e49(4)]),pa(P,[e49(3)]))))\n@lru_cache(None)\ndef ub(p0,lam,alpha,beta,ratio,p,gi,gj):\n S=[e49(NEG[gi]),ONE]\n Q=pa(pm(pm(T,T),pa(pm(S,S),[e49(NEG[MUL[4][MUL[p0][p]]])])),ps(pm(P,P),en(em(lam,lam))))\n assert Q\n Num=pa(pm(pa([e49(gj)],ps(S,alpha)),T),ps(P,em(beta,lam)))\n F=pa(pa(ps(pm(Num,Num),e49(2)),ps(pm(Num,T),e49(2))),ps(pm(T,T),e49(6)))\n F=pa(F,ps(pm(P,pm(T,T)),en(e49(ratio))))\n G=gcd(Q,F)\n while len(G)>1:\n  d=gcd(G,bad)\n  if len(d)<=1:break\n  G,r=pd(G,d);assert not r\n count=max(0,len(G)-1)\n # Exceptional c=3 is possible only lambda=0, and u=2 nonsingular.\n if lam==ZERO:\n  sg=e49(ADD[3][NEG[gi]]);disc=ADD[MUL[ADD[3][NEG[gi]]][ADD[3][NEG[gi]]]][NEG[MUL[4][MUL[p0][p]]]]\n  for z in set((ROOT2[disc],en(ROOT2[disc]))):\n   cj=ea(e49(gj),ea(em(alpha,sg),em(beta,z)))\n   if ep(cj)==e49(MUL[ratio][2]):count+=1\n return count\n',poly_ns);ub=poly_ns["ub"];ZERO=(0,0);ONE=(1,0)
stats=Counter();paircounts=Counter();examples={}
for k,(M,anchors)in enumerate(records):
 for s0,z0,n0 in anchors:
  p0=MUL[INV[2]][ADD[1][NEG[n0]]]
  if not p0:continue
  context=set()
  for s,z,n in M:
   p=MUL[INV[2]][ADD[1][NEG[n]]];h=dot49(s,z0)
   for u,cl in ((3,(1,5)),(4,(2,4))):
    for c in cl:
     for a in roots(p0,ADD[h][NEG[c]],p):
      b=ea(e49(ADD[c][NEG[h]]),en(em(e49(p0),a)))
      if (s,a,b,u)==(s0,ONE,e49(p0),3):continue
      lam=em(em(e49(ADD[MUL[2][c]][1]),ea(b,en(em(e49(p0),a)))),ei(ep(e49(c))))
      ratio=MUL[u][INV[3]]
      alpha=em(e49(INV[2]),ea(a,em(b,e49(INV[p0]))))
      beta=em(e49(INV[2]),ea(a,en(em(b,e49(INV[p0])))))
      # candidate projection profile; sort to dedup reference automorphisms
      prof=tuple(sorted((MUL[INV[2]][ADD[1][NEG[n2]]],dot49(s2,z0),dot49(s2,z))for s2,z2,n2 in M))
      context.add((p0,lam,alpha,beta,ratio,prof))
  for p0,lam,alpha,beta,ratio,prof in context:
   total=sum(ub(p0,lam,alpha,beta,ratio,p,gi,gj)for p,gi,gj in prof)
   stats[total]+=1
   if total>=21:examples.setdefault(total,(p0,lam,alpha,beta,ratio,prof))
  paircounts[len(context)]+=1
 print('record',k+1,'max possible nonsing candidate count',max(stats,default=0),'cache',ub.cache_info(),flush=True)
print('nonsing candidate bound stats',stats,'contexts',sum(k*v for k,v in paircounts.items()),'examples>=21',examples)

assert max(stats,default=0)<=22

```

### verify_m31_h5_nonsingular.py

```python
from itertools import product,combinations
from collections import Counter
# F49 theta²=6; alpha,beta=3±theta.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
def dot(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
def inv(A):
 n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [a[n:]for a in M]
def low(r):
 ps=list(combinations(range(1,r),2))
 for bits in product((1,6),repeat=len(ps)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]
def high(h):
 for bits in product((10,45),repeat=h*(h-1)//2):
  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]

pairs7=[(i,j)for i in range(7)for j in range(i,7)]
from itertools import permutations
def refs1():
 seen=set();hp=list(combinations(range(5),2))
 for bits in product((10,45),repeat=10):
  C=[[1 if i==j else 0 for j in range(5)]for i in range(5)]
  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
  sig=min(tuple(C[p[i]][p[j]]if flip==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(5))for flip in(0,1))
  if sig in seen:continue
  seen.add(sig);D=inv(C)
  if D is None:continue
  G=[row+[0,0]for row in C]+[[0]*5+[0,1],[0]*5+[1,0]]
  ref=[]
  for i in range(5):
   x=[0]*7;x[i]=1;ref.append((x,1,0,3))
  ref.append(([0]*5+[1,0],0,1,1));M=[]
  for s in product((10,45),repeat=5):
   Z=[dot(row,s)for row in D]+[0,0];n=dot(s,Z[:5]);C0=ADD[1][NEG[n]]
   U=[0]*6+[7];Y=[0]*5+[MUL[INV[MUL[2][7]]][C0],0]
   M.append((U,Y,Z,n))
  yield G,ref,M

from functools import lru_cache
def pe(f,x):
 y=0
 for c in reversed(f):y=ADD[MUL[y][x]][c]
 return y
from collections import defaultdict
from functools import lru_cache
from random import Random
rng=Random(29061)
# Generic exact finite-field tower, normalized immutable tuples.
class Base:
 size=49;zero=0;one=1
 def a(self,x,y):return ADD[x][y]
 def n(self,x):return NEG[x]
 def m(self,x,y):return MUL[x][y]
 def i(self,x):assert x;return INV[x]
 def embed(self,x):return x
 def rand(self):return rng.randrange(49)
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
class Ext:
 def __init__(self,F,f):
  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d
  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)
 def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))
 def n(self,x):return tuple(self.F.n(a)for a in x)
 def m(self,x,y):
  F=self.F;d=self.d;c=[F.zero]*(2*d-1)
  for i,a in enumerate(x):
   if a==F.zero:continue
   for j,b in enumerate(y):
    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))
  for j in range(2*d-2,d-1,-1):
   if c[j]==F.zero:continue
   for i,a in enumerate(self.f[:-1]):
    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))
  return tuple(c[:d])
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
 def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)
 def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)
 def rand(self):return tuple(self.F.rand()for _ in range(self.d))
F=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)
E2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2
D2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))
E4=Ext(E2,[E2.n(D2),E2.zero,E2.one])
# fixed cubic irreducible over F49
f3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))
K3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)
E6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])
# polynomial arithmetic and exact splitting in fields containing all roots.
def tr(a,F):
 a=list(a)
 while a and a[-1]==F.zero:a.pop()
 return a
def pa0(a,b,F):
 c=[F.zero]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=F.a(c[i],x)
 return tr(c,F)
def pm0(a,b,F):
 c=[F.zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))
 return tr(c,F)
def ps0(a,s,F):return tr([F.m(x,s)for x in a],F)
def div0(a,b,F):
 a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t
  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))
  a=tr(a,F)
 return tr(q,F),a
def gcd0(a,b,F):
 while b:a,b=b,div0(a,b,F)[1]
 return ps0(a,F.i(a[-1]),F) if a else []
def powmod(a,k,f,F):
 y=[F.one]
 while k:
  if k&1:y=div0(pm0(y,a,F),f,F)[1]
  a=div0(pm0(a,a,F),f,F)[1];k//=2
 return y
def pe0(a,x,F):
 y=F.zero
 for c in reversed(a):y=F.a(F.m(y,x),c)
 return y
def split(f,F):
 if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]
 for _ in range(1000):
  a=[F.rand(),F.one]
  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)
  h=gcd0(g,f,F)
  if 1<len(h)<len(f):
   q,r=div0(f,h,F);assert not r
   return split(h,F)+split(q,F)
 raise AssertionError('split exhausted')


FF=E4;E=FF.embed
sq2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=E2.m(x,x)
 if y[1]==0:sq2.setdefault(y[0],x)
assert len(sq2)==49
def emb2(x):return(x,E2.zero)
@lru_cache(None)
def sqrt4(x):
 if x==FF.zero:return FF.zero
 rr=split([FF.n(x),FF.zero,FF.one],FF);assert len(rr)==2 and all(FF.m(y,y)==x for y in rr)
 return rr[0]
@lru_cache(None)
def omegas(b):
 assert b
 k=ADD[INV[b]][NEG[5]]
 if not k:return ()
 us=set((emb2(sq2[k]),FF.n(emb2(sq2[k]))));out=[]
 for u in us:
  assert FF.m(u,u)==E(k) and u!=FF.zero
  om=sqrt4(u)
  for w in (om,FF.n(om)):out.append((w,u))
 return tuple(out)
@lru_cache(None)
def pair_ok(A,B,g):
 a,b,u=A;aa,bb,v=B
 c=FF.a(E(g),FF.a(FF.m(a,bb),FF.m(b,aa)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
def maxclique(adj):
 @lru_cache(None)
 def rec(mask):
  if not mask:return 0
  i=max((j for j in range(len(adj))if mask>>j&1),key=lambda j:(mask&adj[j]).bit_count())
  return max(rec(mask^(1<<i)),1+rec(mask&adj[i]))
 return rec((1<<len(adj))-1)

def direct_mass(G,ref):
 M=[[0]*36 for _ in range(36)];tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in pairs7]
 for t,(i,j)in enumerate(pairs7):
  for w,(k,l)in enumerate(pairs7):
   a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1;Mi=inv(M);assert Mi
 assert all(dot(row,[Mi[k][j]for k in range(36)])==int(i==j)for i,row in enumerate(M)for j in range(36))
 zz=[]
 for x,l,u,w in ref:
  z=[MUL[x[i]][x[j]]for i,j in pairs7]+[MUL[l][a]for a in x]+[u];zz.append((z,w))
 def f(S):
  if not S:return tr+[0]*8
  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]]]+[0]
  i,j=S;a=G[i];b=G[j];q=[]
  for k,l in pairs7:
   v=MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]
   q.append(v)
  return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(q,tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(G[i],G[j])]+[0]
 moments={}
 for d in range(5):
  for J in combinations(range(5),d):
   a=f(J[:2]);b=f(J[2:]);v=dot(a,[dot(row,b)for row in Mi])
   for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]
   moments[J]=v
 assert len(moments)==31
 signs=list(product((1,6),repeat=5))
 def ch(s,J):
  a=1
  for j in J:a=a*s[j]%7
  return a
 d=[MUL[INV[32%7]][dot(list(moments.values()),[ch(s,J)for J in moments])]for s in signs]
 v=[ch(s,range(5))for s in signs]
 for J,m in moments.items():assert dot(d,[ch(s,J)for s in signs])==m
 return d,v

# m31 conditional high-only nonsingular branch: 31 mids plus five high refs.
# Low projector in refs1 contributes zero to all high Walsh functionals;
# recompute direct_mass with the actual ref list omitting low L.
D4=next((a,b)for a in (E2.zero,E2.one)for b in ((j,0)for j in range(1,49))if E4.p((a,b),(E4.size-1)//2)==E4.n(E4.one))
E8=Ext(E4,[E4.n(D4),E4.zero,E4.one]);F8=E8

import ctypes
lib=ctypes.CDLL('./fast_field8.so')
lib.init8.argtypes=[ctypes.c_char_p];lib.mul8.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_void_p];lib.graph8.argtypes=[ctypes.c_int,ctypes.c_char_p,ctypes.c_char_p,ctypes.c_void_p]
@lru_cache(None)
def flat(x):
 if isinstance(x,int):return bytes([x])
 return b''.join(flat(y)for y in x)
@lru_cache(None)
def unflat(x):
 return tuple(tuple(tuple(x[i*4+j*2+k]for k in range(2))for j in range(2))for i in range(2))
oldmul=F8.m;basis=[unflat(bytes(int(i==j)for i in range(8)))for j in range(8)]
lib.init8(b''.join(flat(oldmul(a,b))for a in basis for b in basis))
def fm(a,b):
 out=ctypes.create_string_buffer(8);lib.mul8(flat(a),flat(b),out);return unflat(out.raw)
for a in basis:
 for b in basis:assert fm(a,b)==oldmul(a,b)
for _ in range(1000):
 a=F8.rand();b=F8.rand();assert fm(a,b)==oldmul(a,b)
F8.m=fm;F8.i=lru_cache(None)(F8.i)

old4=E4.m
def fast4(a,b):
 z=fm((a,E4.zero),(b,E4.zero));assert z[1]==E4.zero;return z[0]
for _ in range(200):
 a=E4.rand();b=E4.rand();assert fast4(a,b)==old4(a,b)
E4.m=fast4;E4.i=lru_cache(None)(E4.i)
print('exact field accelerator validated',flush=True)
def e8(x):return F8.embed(x)
def em4(x):return(x,E4.zero)
def em2(x):return em4((x,E2.zero))

qod=E4.size-1;ss=0
while qod%2==0:qod//=2;ss+=1
@lru_cache(None)
def ts(x):
 if x==E4.zero:return x
 assert E4.p(x,(E4.size-1)//2)==E4.one
 c=E4.p(D4,qod);r=E4.p(x,(qod+1)//2);t=E4.p(x,qod);m=ss
 while t!=E4.one:
  i=1;z=E4.m(t,t)
  while z!=E4.one:z=E4.m(z,z);i+=1
  assert i<m
  b=E4.p(c,1<<(m-i-1));r=E4.m(r,b);c=E4.m(b,b);t=E4.m(t,c);m=i
 assert E4.m(r,r)==x
 return r
@lru_cache(None)
def sqrt8(x):
 assert x[1]==E4.zero
 a=x[0]
 if a==E4.zero:return F8.zero
 if E4.p(a,(E4.size-1)//2)==E4.one:z=(ts(a),E4.zero)
 else:z=(E4.zero,ts(E4.m(a,E4.i(D4))))
 assert F8.m(z,z)==x
 return z
@lru_cache(None)
def us(b):
 if not b:return ()
 x=ADD[INV[b]][NEG[5]]
 if not x:return ()
 return tuple(set((em2(sq2[x]),F8.n(em2(sq2[x])))))
def qa(a,b,c):
 assert a!=F8.zero
 d=F8.a(F8.m(b,b),F8.n(F8.m(e8(4),F8.m(a,c))));r=sqrt8(d);ii=F8.i(F8.m(e8(2),a))
 out=set(F8.m(F8.a(F8.n(b),v),ii)for v in(r,F8.n(r)))
 assert all(F8.a(F8.a(F8.m(a,F8.m(x,x)),F8.m(b,x)),c)==F8.zero for x in out)
 return out
@lru_cache(None)
def ct(p0,p,g,u0,u):
 out=[]
 for c in qa(e8(2),e8(2),F8.a(e8(6),F8.m(e8(2),F8.m(u0,u)))):
  h=F8.a(c,F8.n(e8(g)))
  for a in qa(e8(p0),F8.n(h),e8(p)):
   b=F8.a(h,F8.n(F8.m(e8(p0),a)))
   assert F8.m(a,b)==e8(p);out.append((a,b,u))
 return tuple(out)
@lru_cache(None)
def good(A,B,g):
 a,b,u=A;aa,bb,v=B;c=F8.a(e8(g),F8.a(F8.m(a,bb),F8.m(b,aa)))
 return F8.a(F8.a(F8.m(e8(2),F8.m(c,c)),F8.a(F8.m(e8(2),c),e8(6))),F8.m(e8(2),F8.m(u,v)))==F8.zero
stats=Counter();bounds=Counter();ex={}
for k,(G,ref,M)in enumerate(refs1()):
 d,v=direct_mass(G,ref[:-1]);assert (d,v)==direct_mass(G,ref)
 crit=set(MUL[NEG[a]][INV[b]]for a,b in zip(d,v));GH=[row[:5]for row in G[:5]];record=[]
 signs=list(product((10,45),repeat=5));index={s:i for i,s in enumerate(signs)}
 autos=[p for p in permutations(range(5))if all(GH[p[i]][p[j]]==GH[i][j]for i in range(5)for j in range(5))]
 maps=[[index[tuple(s[p[i]]for i in range(5))]for s in signs]for p in autos]
 for t in crit:
  B=[ADD[a][MUL[b][t]]for a,b in zip(d,v)];nz=sum(z!=0 for z in B)
  if nz>31:record.append(nz);continue
  P=[MUL[INV[2]][ADD[1][NEG[n]]]for U,Y,Z,n in M]
  # No singleton of nonisotropic normal norm -> only unit high projections may be singleton.
  S0=sum(bool(b)and not p and bool(us(b))for b,p in zip(B,P))
  low=2*nz-S0
  # For every possible nonunit-projection singleton anchor, bound singleton count.
  assert all(B[i]==B[j] for mp in maps for i,j in enumerate(mp))
  # Immediate count bound using the number of classes even eligible for singleton.
  S_all=sum(bool(b)and bool(us(b))for b in B)
  if 2*nz-S_all>31:record.append(2*nz-S_all);continue
  elig=set(i for i,b0 in enumerate(B)if b0 and P[i] and us(b0))
  # Cover at least 32-nz eligible classes with full automorphism orbits;
  # test a single representative per orbit. If no covered class is singleton
  # count >=32; otherwise its orbit representative can be taken as anchor.
  choose=[];covered=0
  while elig and covered<32-nz:
   i=min(elig);o={mp[i]for mp in maps};assert o<=elig
   elig-=o;choose.append(i);covered+=len(o)
  if covered>=32-nz:low=32
  for i in choose:
   b0=B[i]
   z0=M[i][2][:5];p0=P[i]
   for u0 in us(b0)[:1]:
    anchor=(i,(e8(1),e8(p0),u0));tv=[anchor]
    for j,b in enumerate(B):
     if not b or j==i:continue
     z=M[j][2][:5];g=dot(z,[dot(row,z0)for row in GH])
     for u in us(b):
      for ty in ct(p0,P[j],g,u0,u):tv.append((j,ty))
    N=len(tv);types=b''.join(flat(a)+flat(b)+flat(u)for j,(a,b,u)in tv)
    gs=bytes(dot(M[i][2][:5],[dot(row,M[j][2][:5])for row in GH])for i,A in tv for j,B0 in tv)
    out=ctypes.create_string_buffer(N*N);lib.graph8(N,types,gs,out);rr=out.raw
    adj=[sum(1<<j for j in range(N)if tv[i][0]!=tv[j][0]and rr[i*N+j])for i in range(N)]
    for ii,jj in list(combinations(range(N),2))[::max(1,N*N//40)]:
     if tv[ii][0]!=tv[jj][0]:assert bool(adj[ii]>>jj&1)==good(tv[ii][1],tv[jj][1],gs[ii*N+jj])
    bins=[]
    for a in sorted(range(len(tv)),key=lambda j:-adj[j].bit_count()):
     for j,m in enumerate(bins):
      if not adj[a]&m:bins[j]|=1<<a;break
     else:bins.append(1<<a)
    assert all(not(adj[a]&m)for m in bins for a in range(len(tv))if m>>a&1)
    S=len(bins);lower=2*nz-S
    if lower<=31:S=maxclique(adj);lower=2*nz-S
    low=min(low,lower);stats[nz,S,lower]+=1
  record.append(low)
  if low<=31:ex.setdefault(low,(G,t,B))
 bounds[min(record)]+=1
 print('high block',k+1,'min lower',min(record),flush=True)
print('bounds',bounds,'singleton stats',stats,'exceptions',ex)

assert bounds==Counter({32:18}) and not ex

```

### verify_m31_h5_nonsingular_independent.py

```python
from itertools import product,combinations
from collections import Counter
# F49 theta²=6; alpha,beta=3±theta.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
def dot(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
def inv(A):
 n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [a[n:]for a in M]
def low(r):
 ps=list(combinations(range(1,r),2))
 for bits in product((1,6),repeat=len(ps)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]
def high(h):
 for bits in product((10,45),repeat=h*(h-1)//2):
  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]

pairs7=[(i,j)for i in range(7)for j in range(i,7)]
from itertools import permutations
def refs1():
 seen=set();hp=list(combinations(range(5),2))
 for bits in product((10,45),repeat=10):
  C=[[1 if i==j else 0 for j in range(5)]for i in range(5)]
  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
  sig=min(tuple(C[p[i]][p[j]]if flip==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(5))for flip in(0,1))
  if sig in seen:continue
  seen.add(sig);D=inv(C)
  if D is None:continue
  G=[row+[0,0]for row in C]+[[0]*5+[0,1],[0]*5+[1,0]]
  ref=[]
  for i in range(5):
   x=[0]*7;x[i]=1;ref.append((x,1,0,3))
  ref.append(([0]*5+[1,0],0,1,1));M=[]
  for s in product((10,45),repeat=5):
   Z=[dot(row,s)for row in D]+[0,0];n=dot(s,Z[:5]);C0=ADD[1][NEG[n]]
   U=[0]*6+[7];Y=[0]*5+[MUL[INV[MUL[2][7]]][C0],0]
   M.append((U,Y,Z,n))
  yield G,ref,M

from functools import lru_cache
def pe(f,x):
 y=0
 for c in reversed(f):y=ADD[MUL[y][x]][c]
 return y
from collections import defaultdict
from functools import lru_cache
from random import Random
rng=Random(29061)
# Generic exact finite-field tower, normalized immutable tuples.
class Base:
 size=49;zero=0;one=1
 def a(self,x,y):return ADD[x][y]
 def n(self,x):return NEG[x]
 def m(self,x,y):return MUL[x][y]
 def i(self,x):assert x;return INV[x]
 def embed(self,x):return x
 def rand(self):return rng.randrange(49)
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
class Ext:
 def __init__(self,F,f):
  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d
  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)
 def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))
 def n(self,x):return tuple(self.F.n(a)for a in x)
 def m(self,x,y):
  F=self.F;d=self.d;c=[F.zero]*(2*d-1)
  for i,a in enumerate(x):
   if a==F.zero:continue
   for j,b in enumerate(y):
    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))
  for j in range(2*d-2,d-1,-1):
   if c[j]==F.zero:continue
   for i,a in enumerate(self.f[:-1]):
    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))
  return tuple(c[:d])
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
 def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)
 def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)
 def rand(self):return tuple(self.F.rand()for _ in range(self.d))
F=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)
E2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2
D2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))
E4=Ext(E2,[E2.n(D2),E2.zero,E2.one])
# fixed cubic irreducible over F49
f3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))
K3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)
E6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])
# polynomial arithmetic and exact splitting in fields containing all roots.
def tr(a,F):
 a=list(a)
 while a and a[-1]==F.zero:a.pop()
 return a
def pa0(a,b,F):
 c=[F.zero]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=F.a(c[i],x)
 return tr(c,F)
def pm0(a,b,F):
 c=[F.zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))
 return tr(c,F)
def ps0(a,s,F):return tr([F.m(x,s)for x in a],F)
def div0(a,b,F):
 a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t
  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))
  a=tr(a,F)
 return tr(q,F),a
def gcd0(a,b,F):
 while b:a,b=b,div0(a,b,F)[1]
 return ps0(a,F.i(a[-1]),F) if a else []
def powmod(a,k,f,F):
 y=[F.one]
 while k:
  if k&1:y=div0(pm0(y,a,F),f,F)[1]
  a=div0(pm0(a,a,F),f,F)[1];k//=2
 return y
def pe0(a,x,F):
 y=F.zero
 for c in reversed(a):y=F.a(F.m(y,x),c)
 return y
def split(f,F):
 if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]
 for _ in range(1000):
  a=[F.rand(),F.one]
  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)
  h=gcd0(g,f,F)
  if 1<len(h)<len(f):
   q,r=div0(f,h,F);assert not r
   return split(h,F)+split(q,F)
 raise AssertionError('split exhausted')


FF=E4;E=FF.embed
sq2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=E2.m(x,x)
 if y[1]==0:sq2.setdefault(y[0],x)
assert len(sq2)==49
def emb2(x):return(x,E2.zero)
@lru_cache(None)
def sqrt4(x):
 if x==FF.zero:return FF.zero
 rr=split([FF.n(x),FF.zero,FF.one],FF);assert len(rr)==2 and all(FF.m(y,y)==x for y in rr)
 return rr[0]
@lru_cache(None)
def omegas(b):
 assert b
 k=ADD[INV[b]][NEG[5]]
 if not k:return ()
 us=set((emb2(sq2[k]),FF.n(emb2(sq2[k]))));out=[]
 for u in us:
  assert FF.m(u,u)==E(k) and u!=FF.zero
  om=sqrt4(u)
  for w in (om,FF.n(om)):out.append((w,u))
 return tuple(out)
@lru_cache(None)
def pair_ok(A,B,g):
 a,b,u=A;aa,bb,v=B
 c=FF.a(E(g),FF.a(FF.m(a,bb),FF.m(b,aa)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
def maxclique(adj):
 @lru_cache(None)
 def rec(mask):
  if not mask:return 0
  i=max((j for j in range(len(adj))if mask>>j&1),key=lambda j:(mask&adj[j]).bit_count())
  return max(rec(mask^(1<<i)),1+rec(mask&adj[i]))
 return rec((1<<len(adj))-1)

def direct_mass(G,ref):
 M=[[0]*36 for _ in range(36)];tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in pairs7]
 for t,(i,j)in enumerate(pairs7):
  for w,(k,l)in enumerate(pairs7):
   a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1;Mi=inv(M);assert Mi
 assert all(dot(row,[Mi[k][j]for k in range(36)])==int(i==j)for i,row in enumerate(M)for j in range(36))
 zz=[]
 for x,l,u,w in ref:
  z=[MUL[x[i]][x[j]]for i,j in pairs7]+[MUL[l][a]for a in x]+[u];zz.append((z,w))
 def f(S):
  if not S:return tr+[0]*8
  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]]]+[0]
  i,j=S;a=G[i];b=G[j];q=[]
  for k,l in pairs7:
   v=MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]
   q.append(v)
  return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(q,tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(G[i],G[j])]+[0]
 moments={}
 for d in range(5):
  for J in combinations(range(5),d):
   a=f(J[:2]);b=f(J[2:]);v=dot(a,[dot(row,b)for row in Mi])
   for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]
   moments[J]=v
 assert len(moments)==31
 signs=list(product((1,6),repeat=5))
 def ch(s,J):
  a=1
  for j in J:a=a*s[j]%7
  return a
 d=[MUL[INV[32%7]][dot(list(moments.values()),[ch(s,J)for J in moments])]for s in signs]
 v=[ch(s,range(5))for s in signs]
 for J,m in moments.items():assert dot(d,[ch(s,J)for s in signs])==m
 return d,v

# m31 conditional high-only nonsingular branch: 31 mids plus five high refs.
# Low projector in refs1 contributes zero to all high Walsh functionals;
# recompute direct_mass with the actual ref list omitting low L.
D4=next((a,b)for a in (E2.zero,E2.one)for b in ((j,0)for j in range(1,49))if E4.p((a,b),(E4.size-1)//2)==E4.n(E4.one))
E8=Ext(E4,[E4.n(D4),E4.zero,E4.one]);F8=E8

import ctypes
lib=ctypes.CDLL('./fast_field8.so')
lib.init8.argtypes=[ctypes.c_char_p];lib.mul8.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_void_p];lib.graph8.argtypes=[ctypes.c_int,ctypes.c_char_p,ctypes.c_char_p,ctypes.c_void_p]
@lru_cache(None)
def flat(x):
 if isinstance(x,int):return bytes([x])
 return b''.join(flat(y)for y in x)
@lru_cache(None)
def unflat(x):
 return tuple(tuple(tuple(x[i*4+j*2+k]for k in range(2))for j in range(2))for i in range(2))
oldmul=F8.m;basis=[unflat(bytes(int(i==j)for i in range(8)))for j in range(8)]
lib.init8(b''.join(flat(oldmul(a,b))for a in basis for b in basis))
def fm(a,b):
 out=ctypes.create_string_buffer(8);lib.mul8(flat(a),flat(b),out);return unflat(out.raw)
for a in basis:
 for b in basis:assert fm(a,b)==oldmul(a,b)
for _ in range(1000):
 a=F8.rand();b=F8.rand();assert fm(a,b)==oldmul(a,b)
F8.m=fm;F8.i=lru_cache(None)(F8.i)

old4=E4.m
def fast4(a,b):
 z=fm((a,E4.zero),(b,E4.zero));assert z[1]==E4.zero;return z[0]
for _ in range(200):
 a=E4.rand();b=E4.rand();assert fast4(a,b)==old4(a,b)
E4.m=fast4;E4.i=lru_cache(None)(E4.i)
print('exact field accelerator validated',flush=True)
def e8(x):return F8.embed(x)
def em4(x):return(x,E4.zero)
def em2(x):return em4((x,E2.zero))

qod=E4.size-1;ss=0
while qod%2==0:qod//=2;ss+=1
@lru_cache(None)
def ts(x):
 if x==E4.zero:return x
 assert E4.p(x,(E4.size-1)//2)==E4.one
 c=E4.p(D4,qod);r=E4.p(x,(qod+1)//2);t=E4.p(x,qod);m=ss
 while t!=E4.one:
  i=1;z=E4.m(t,t)
  while z!=E4.one:z=E4.m(z,z);i+=1
  assert i<m
  b=E4.p(c,1<<(m-i-1));r=E4.m(r,b);c=E4.m(b,b);t=E4.m(t,c);m=i
 assert E4.m(r,r)==x
 return r
@lru_cache(None)
def sqrt8(x):
 assert x[1]==E4.zero
 a=x[0]
 if a==E4.zero:return F8.zero
 if E4.p(a,(E4.size-1)//2)==E4.one:z=(ts(a),E4.zero)
 else:z=(E4.zero,ts(E4.m(a,E4.i(D4))))
 assert F8.m(z,z)==x
 return z
@lru_cache(None)
def us(b):
 if not b:return ()
 x=ADD[INV[b]][NEG[5]]
 if not x:return ()
 return tuple(set((em2(sq2[x]),F8.n(em2(sq2[x])))))
def qa(a,b,c):
 assert a!=F8.zero
 d=F8.a(F8.m(b,b),F8.n(F8.m(e8(4),F8.m(a,c))));r=sqrt8(d);ii=F8.i(F8.m(e8(2),a))
 out=set(F8.m(F8.a(F8.n(b),v),ii)for v in(r,F8.n(r)))
 assert all(F8.a(F8.a(F8.m(a,F8.m(x,x)),F8.m(b,x)),c)==F8.zero for x in out)
 return out
@lru_cache(None)
def ct(p0,p,g,u0,u):
 out=[]
 for c in qa(e8(2),e8(2),F8.a(e8(6),F8.m(e8(2),F8.m(u0,u)))):
  h=F8.a(c,F8.n(e8(g)))
  for a in qa(e8(p0),F8.n(h),e8(p)):
   b=F8.a(h,F8.n(F8.m(e8(p0),a)))
   assert F8.m(a,b)==e8(p);out.append((a,b,u))
 return tuple(out)
@lru_cache(None)
def good(A,B,g):
 a,b,u=A;aa,bb,v=B;c=F8.a(e8(g),F8.a(F8.m(a,bb),F8.m(b,aa)))
 return F8.a(F8.a(F8.m(e8(2),F8.m(c,c)),F8.a(F8.m(e8(2),c),e8(6))),F8.m(e8(2),F8.m(u,v)))==F8.zero
stats=Counter();bounds=Counter();ex={}
for k,(G,ref,M)in enumerate(refs1()):
 d,v=direct_mass(G,ref[:-1]);assert (d,v)==direct_mass(G,ref)
 crit=set(MUL[NEG[a]][INV[b]]for a,b in zip(d,v));GH=[row[:5]for row in G[:5]];record=[]
 signs=list(product((10,45),repeat=5));index={s:i for i,s in enumerate(signs)}
 autos=[p for p in permutations(range(5))if all(GH[p[i]][p[j]]==GH[i][j]for i in range(5)for j in range(5))]
 maps=[[index[tuple(s[p[i]]for i in range(5))]for s in signs]for p in autos]
 for t in crit:
  B=[ADD[a][MUL[b][t]]for a,b in zip(d,v)];nz=sum(z!=0 for z in B)
  if nz>31:record.append(nz);continue
  P=[MUL[INV[2]][ADD[1][NEG[n]]]for U,Y,Z,n in M]
  # No singleton of nonisotropic normal norm -> only unit high projections may be singleton.
  S0=sum(bool(b)and not p and bool(us(b))for b,p in zip(B,P))
  low=2*nz-S0
  # For every possible nonunit-projection singleton anchor, bound singleton count.
  assert all(B[i]==B[j] for mp in maps for i,j in enumerate(mp))
  # Immediate count bound using the number of classes even eligible for singleton.
  S_all=sum(bool(b)and bool(us(b))for b in B)
  if 2*nz-S_all>31:record.append(2*nz-S_all);continue
  elig=set(i for i,b0 in enumerate(B)if b0 and P[i] and us(b0))
  # Cover at least 32-nz eligible classes with full automorphism orbits;
  # test a single representative per orbit. If no covered class is singleton
  # count >=32; otherwise its orbit representative can be taken as anchor.
  choose=[];covered=0
  while elig and covered<32-nz:
   i=min(elig);o={mp[i]for mp in maps};assert o<=elig
   elig-=o;choose.append(i);covered+=len(o)
  if covered>=32-nz:low=32
  for i in choose:
   b0=B[i]
   z0=M[i][2][:5];p0=P[i]
   for u0 in us(b0)[:1]:
    anchor=(i,(e8(1),e8(p0),u0));tv=[anchor]
    for j,b in enumerate(B):
     if not b or j==i:continue
     z=M[j][2][:5];g=dot(z,[dot(row,z0)for row in GH])
     for u in us(b):
      for ty in ct(p0,P[j],g,u0,u):tv.append((j,ty))
    adj=[0]*len(tv)
    for a,b in combinations(range(len(tv)),2):
     i0,A=tv[a];j0,B0=tv[b]
     if i0==j0:continue
     z=M[i0][2][:5];w=M[j0][2][:5];g=dot(z,[dot(row,w)for row in GH])
     if good(A,B0,g):adj[a]|=1<<b;adj[b]|=1<<a
    bins=[]
    for a in sorted(range(len(tv)),key=lambda j:-adj[j].bit_count()):
     for j,m in enumerate(bins):
      if not adj[a]&m:bins[j]|=1<<a;break
     else:bins.append(1<<a)
    assert all(not(adj[a]&m)for m in bins for a in range(len(tv))if m>>a&1)
    S=len(bins);lower=2*nz-S
    if lower<=31:S=maxclique(adj);lower=2*nz-S
    low=min(low,lower);stats[nz,S,lower]+=1
  record.append(low)
  if low<=31:ex.setdefault(low,(G,t,B))
 bounds[min(record)]+=1
 print('high block',k+1,'min lower',min(record),flush=True)
print('bounds',bounds,'singleton stats',stats,'exceptions',ex)

assert bounds==Counter({32:18}) and not ex

```

### verify_m31_h5_single_singular_pair_mass.py

```python
from itertools import product,combinations
from collections import Counter
# F49 theta²=6; alpha,beta=3±theta.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
def dot(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
def inv(A):
 n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [a[n:]for a in M]
def low(r):
 ps=list(combinations(range(1,r),2))
 for bits in product((1,6),repeat=len(ps)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]
def high(h):
 for bits in product((10,45),repeat=h*(h-1)//2):
  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]

pairs7=[(i,j)for i in range(7)for j in range(i,7)]
from itertools import permutations
def refs1():
 seen=set();hp=list(combinations(range(5),2))
 for bits in product((10,45),repeat=10):
  C=[[1 if i==j else 0 for j in range(5)]for i in range(5)]
  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
  sig=min(tuple(C[p[i]][p[j]]if flip==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(5))for flip in(0,1))
  if sig in seen:continue
  seen.add(sig);D=inv(C)
  if D is None:continue
  G=[row+[0,0]for row in C]+[[0]*5+[0,1],[0]*5+[1,0]]
  ref=[]
  for i in range(5):
   x=[0]*7;x[i]=1;ref.append((x,1,0,3))
  ref.append(([0]*5+[1,0],0,1,1));M=[]
  for s in product((10,45),repeat=5):
   Z=[dot(row,s)for row in D]+[0,0];n=dot(s,Z[:5]);C0=ADD[1][NEG[n]]
   U=[0]*6+[7];Y=[0]*5+[MUL[INV[MUL[2][7]]][C0],0]
   M.append((U,Y,Z,n))
  yield G,ref,M

from functools import lru_cache
def pe(f,x):
 y=0
 for c in reversed(f):y=ADD[MUL[y][x]][c]
 return y
from collections import defaultdict
from functools import lru_cache
from random import Random
rng=Random(29061)
# Generic exact finite-field tower, normalized immutable tuples.
class Base:
 size=49;zero=0;one=1
 def a(self,x,y):return ADD[x][y]
 def n(self,x):return NEG[x]
 def m(self,x,y):return MUL[x][y]
 def i(self,x):assert x;return INV[x]
 def embed(self,x):return x
 def rand(self):return rng.randrange(49)
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
class Ext:
 def __init__(self,F,f):
  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d
  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)
 def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))
 def n(self,x):return tuple(self.F.n(a)for a in x)
 def m(self,x,y):
  F=self.F;d=self.d;c=[F.zero]*(2*d-1)
  for i,a in enumerate(x):
   if a==F.zero:continue
   for j,b in enumerate(y):
    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))
  for j in range(2*d-2,d-1,-1):
   if c[j]==F.zero:continue
   for i,a in enumerate(self.f[:-1]):
    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))
  return tuple(c[:d])
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
 def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)
 def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)
 def rand(self):return tuple(self.F.rand()for _ in range(self.d))
F=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)
E2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2
D2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))
E4=Ext(E2,[E2.n(D2),E2.zero,E2.one])
# fixed cubic irreducible over F49
f3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))
K3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)
E6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])
# polynomial arithmetic and exact splitting in fields containing all roots.
def tr(a,F):
 a=list(a)
 while a and a[-1]==F.zero:a.pop()
 return a
def pa0(a,b,F):
 c=[F.zero]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=F.a(c[i],x)
 return tr(c,F)
def pm0(a,b,F):
 c=[F.zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))
 return tr(c,F)
def ps0(a,s,F):return tr([F.m(x,s)for x in a],F)
def div0(a,b,F):
 a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t
  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))
  a=tr(a,F)
 return tr(q,F),a
def gcd0(a,b,F):
 while b:a,b=b,div0(a,b,F)[1]
 return ps0(a,F.i(a[-1]),F) if a else []
def powmod(a,k,f,F):
 y=[F.one]
 while k:
  if k&1:y=div0(pm0(y,a,F),f,F)[1]
  a=div0(pm0(a,a,F),f,F)[1];k//=2
 return y
def pe0(a,x,F):
 y=F.zero
 for c in reversed(a):y=F.a(F.m(y,x),c)
 return y
def split(f,F):
 if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]
 for _ in range(1000):
  a=[F.rand(),F.one]
  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)
  h=gcd0(g,f,F)
  if 1<len(h)<len(f):
   q,r=div0(f,h,F);assert not r
   return split(h,F)+split(q,F)
 raise AssertionError('split exhausted')


FF=E4;E=FF.embed
sq2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=E2.m(x,x)
 if y[1]==0:sq2.setdefault(y[0],x)
assert len(sq2)==49
def emb2(x):return(x,E2.zero)
@lru_cache(None)
def sqrt4(x):
 if x==FF.zero:return FF.zero
 rr=split([FF.n(x),FF.zero,FF.one],FF);assert len(rr)==2 and all(FF.m(y,y)==x for y in rr)
 return rr[0]
@lru_cache(None)
def omegas(b):
 assert b
 k=ADD[INV[b]][NEG[5]]
 if not k:return ()
 us=set((emb2(sq2[k]),FF.n(emb2(sq2[k]))));out=[]
 for u in us:
  assert FF.m(u,u)==E(k) and u!=FF.zero
  om=sqrt4(u)
  for w in (om,FF.n(om)):out.append((w,u))
 return tuple(out)
@lru_cache(None)
def pair_ok(A,B,g):
 a,b,u=A;aa,bb,v=B
 c=FF.a(E(g),FF.a(FF.m(a,bb),FF.m(b,aa)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
def maxclique(adj):
 @lru_cache(None)
 def rec(mask):
  if not mask:return 0
  i=max((j for j in range(len(adj))if mask>>j&1),key=lambda j:(mask&adj[j]).bit_count())
  return max(rec(mask^(1<<i)),1+rec(mask&adj[i]))
 return rec((1<<len(adj))-1)

def direct_mass(G,ref):
 M=[[0]*36 for _ in range(36)];tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in pairs7]
 for t,(i,j)in enumerate(pairs7):
  for w,(k,l)in enumerate(pairs7):
   a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1;Mi=inv(M);assert Mi
 assert all(dot(row,[Mi[k][j]for k in range(36)])==int(i==j)for i,row in enumerate(M)for j in range(36))
 zz=[]
 for x,l,u,w in ref:
  z=[MUL[x[i]][x[j]]for i,j in pairs7]+[MUL[l][a]for a in x]+[u];zz.append((z,w))
 def f(S):
  if not S:return tr+[0]*8
  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]]]+[0]
  i,j=S;a=G[i];b=G[j];q=[]
  for k,l in pairs7:
   v=MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]
   q.append(v)
  return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(q,tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(G[i],G[j])]+[0]
 moments={}
 for d in range(5):
  for J in combinations(range(5),d):
   a=f(J[:2]);b=f(J[2:]);v=dot(a,[dot(row,b)for row in Mi])
   for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]
   moments[J]=v
 assert len(moments)==31
 signs=list(product((1,6),repeat=5))
 def ch(s,J):
  a=1
  for j in J:a=a*s[j]%7
  return a
 d=[MUL[INV[32%7]][dot(list(moments.values()),[ch(s,J)for J in moments])]for s in signs]
 v=[ch(s,range(5))for s in signs]
 for J,m in moments.items():assert dot(d,[ch(s,J)for s in signs])==m
 return d,v

# m31 conditional high-only nonsingular branch: 31 mids plus five high refs.
# Low projector in refs1 contributes zero to all high Walsh functionals;
# recompute direct_mass with the actual ref list omitting low L.
D4=next((a,b)for a in (E2.zero,E2.one)for b in ((j,0)for j in range(1,49))if E4.p((a,b),(E4.size-1)//2)==E4.n(E4.one))
E8=Ext(E4,[E4.n(D4),E4.zero,E4.one]);F8=E8

import ctypes
lib=ctypes.CDLL('./fast_field8.so')
lib.init8.argtypes=[ctypes.c_char_p];lib.mul8.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_void_p];lib.graph8.argtypes=[ctypes.c_int,ctypes.c_char_p,ctypes.c_char_p,ctypes.c_void_p]
@lru_cache(None)
def flat(x):
 if isinstance(x,int):return bytes([x])
 return b''.join(flat(y)for y in x)
@lru_cache(None)
def unflat(x):
 return tuple(tuple(tuple(x[i*4+j*2+k]for k in range(2))for j in range(2))for i in range(2))
oldmul=F8.m;basis=[unflat(bytes(int(i==j)for i in range(8)))for j in range(8)]
lib.init8(b''.join(flat(oldmul(a,b))for a in basis for b in basis))
def fm(a,b):
 out=ctypes.create_string_buffer(8);lib.mul8(flat(a),flat(b),out);return unflat(out.raw)
for a in basis:
 for b in basis:assert fm(a,b)==oldmul(a,b)
for _ in range(1000):
 a=F8.rand();b=F8.rand();assert fm(a,b)==oldmul(a,b)
F8.m=fm;F8.i=lru_cache(None)(F8.i)

old4=E4.m
def fast4(a,b):
 z=fm((a,E4.zero),(b,E4.zero));assert z[1]==E4.zero;return z[0]
for _ in range(200):
 a=E4.rand();b=E4.rand();assert fast4(a,b)==old4(a,b)
E4.m=fast4;E4.i=lru_cache(None)(E4.i)
print('exact field accelerator validated',flush=True)
def e8(x):return F8.embed(x)
def em4(x):return(x,E4.zero)
def em2(x):return em4((x,E2.zero))

qod=E4.size-1;ss=0
while qod%2==0:qod//=2;ss+=1
@lru_cache(None)
def ts(x):
 if x==E4.zero:return x
 assert E4.p(x,(E4.size-1)//2)==E4.one
 c=E4.p(D4,qod);r=E4.p(x,(qod+1)//2);t=E4.p(x,qod);m=ss
 while t!=E4.one:
  i=1;z=E4.m(t,t)
  while z!=E4.one:z=E4.m(z,z);i+=1
  assert i<m
  b=E4.p(c,1<<(m-i-1));r=E4.m(r,b);c=E4.m(b,b);t=E4.m(t,c);m=i
 assert E4.m(r,r)==x
 return r
@lru_cache(None)
def sqrt8(x):
 assert x[1]==E4.zero
 a=x[0]
 if a==E4.zero:return F8.zero
 if E4.p(a,(E4.size-1)//2)==E4.one:z=(ts(a),E4.zero)
 else:z=(E4.zero,ts(E4.m(a,E4.i(D4))))
 assert F8.m(z,z)==x
 return z
@lru_cache(None)
def us(b):
 if not b:return ()
 x=ADD[INV[b]][NEG[5]]
 if not x:return ()
 return tuple(set((em2(sq2[x]),F8.n(em2(sq2[x])))))
def qa(a,b,c):
 assert a!=F8.zero
 d=F8.a(F8.m(b,b),F8.n(F8.m(e8(4),F8.m(a,c))));r=sqrt8(d);ii=F8.i(F8.m(e8(2),a))
 out=set(F8.m(F8.a(F8.n(b),v),ii)for v in(r,F8.n(r)))
 assert all(F8.a(F8.a(F8.m(a,F8.m(x,x)),F8.m(b,x)),c)==F8.zero for x in out)
 return out
@lru_cache(None)
def ct(p0,p,g,u0,u):
 out=[]
 for c in qa(e8(2),e8(2),F8.a(e8(6),F8.m(e8(2),F8.m(u0,u)))):
  h=F8.a(c,F8.n(e8(g)))
  for a in qa(e8(p0),F8.n(h),e8(p)):
   b=F8.a(h,F8.n(F8.m(e8(p0),a)))
   assert F8.m(a,b)==e8(p);out.append((a,b,u))
 return tuple(out)
@lru_cache(None)
def good(A,B,g):
 a,b,u=A;aa,bb,v=B;c=F8.a(e8(g),F8.a(F8.m(a,bb),F8.m(b,aa)))
 return F8.a(F8.a(F8.m(e8(2),F8.m(c,c)),F8.a(F8.m(e8(2),c),e8(6))),F8.m(e8(2),F8.m(u,v)))==F8.zero

stats=Counter();bounds=Counter();ex={};tested=0
for k,(G,ref,M)in enumerate(refs1()):
 d,v=direct_mass(G,ref[:-1]);crit=set(MUL[NEG[a]][INV[b]]for a,b in zip(d,v));GH=[row[:5]for row in G[:5]]
 signs=list(product((10,45),repeat=5));index={s:i for i,s in enumerate(signs)}
 autos=[p for p in permutations(range(5))if all(GH[p[i]][p[j]]==GH[i][j]for i in range(5)for j in range(5))]
 maps=[[index[tuple(s[p[i]]for i in range(5))]for s in signs]for p in autos]
 P=[MUL[INV[2]][ADD[1][NEG[n]]]for U,Y,Z,n in M];anchors=[i for i in range(32)if P[i]and i==min(mp[i]for mp in maps)]
 record=[]
 for t in crit:
  B=[ADD[a][MUL[b][t]]for a,b in zip(d,v)];nz=sum(x!=0 for x in B)
  if nz>30:record.append(nz+1);continue
  for i in anchors:
   p0=P[i];z0=M[i][2][:5];u0=e8(3);anchor=(i,(e8(1),e8(p0),u0));tv=[anchor]
   nz_other=nz-int(B[i]!=0);base=2+2*nz_other
   if base-sum(bool(b)and bool(us(b))for j,b in enumerate(B)if j!=i)>31:record.append(base-sum(bool(b)and bool(us(b))for j,b in enumerate(B)if j!=i));continue
   for j,b in enumerate(B):
    if not b or j==i:continue
    z=M[j][2][:5];g=dot(z,[dot(row,z0)for row in GH])
    for u in us(b):
     if F8.m(u,u)==e8(2):continue
     for ty in ct(p0,P[j],g,u0,u):tv.append((j,ty))
   N=len(tv);types=b''.join(flat(a)+flat(b)+flat(u)for j,(a,b,u)in tv)
   gs=bytes(dot(M[ii][2][:5],[dot(row,M[jj][2][:5])for row in GH])for ii,A in tv for jj,B0 in tv)
   out=ctypes.create_string_buffer(N*N);lib.graph8(N,types,gs,out);rr=out.raw
   adj=[sum(1<<j for j in range(N)if tv[q][0]!=tv[j][0]and rr[q*N+j])for q in range(N)]
   for ii,jj in list(combinations(range(N),2))[::max(1,N*N//40)]:
    if tv[ii][0]!=tv[jj][0]:assert bool(adj[ii]>>jj&1)==good(tv[ii][1],tv[jj][1],gs[ii*N+jj])
   # Anchor already present; color only compatible singleton companions.
   ids=[j for j in range(1,N)if adj[0]>>j&1];bins=[]
   for j in sorted(ids,key=lambda j:-adj[j].bit_count()):
    for q,m in enumerate(bins):
     if not adj[j]&m:bins[q]|=1<<j;break
    else:bins.append(1<<j)
   assert all(not(adj[j]&m)for m in bins for j in ids if m>>j&1)
   S=len(bins);lower=base-S
   if lower<=31:
    sub=[sum(1<<l for l,j in enumerate(ids)if adj[q]>>j&1)for q in ids];S=maxclique(sub);lower=base-S
   stats[nz_other,S,lower]+=1;record.append(lower);tested+=1
   if lower<=31:ex.setdefault(lower,(G,t,i,B))
 bounds[min(record)]+=1;print('block',k+1,'min lower',min(record),'tested',tested,flush=True)
print('bounds',bounds,'stats',stats,'exceptions',ex)

assert bounds==Counter({32:17,41:1}) and tested==1577 and not ex

```

### fast_field8.cpp

```cpp
#include <cstdint>
static uint8_t addtab[49][49],multab[49][49],tc[8][8][8];
extern "C" void init8(const uint8_t* coeff){
 for(int x=0;x<49;x++)for(int y=0;y<49;y++){
  int a=x%7,b=x/7,c=y%7,d=y/7;
  addtab[x][y]=(a+c)%7+7*((b+d)%7);
  multab[x][y]=(a*c+6*b*d)%7+7*((a*d+b*c)%7);
 }
 for(int i=0;i<8;i++)for(int j=0;j<8;j++)for(int k=0;k<8;k++)tc[i][j][k]=coeff[(i*8+j)*8+k];
}
extern "C" void mul8(const uint8_t*x,const uint8_t*y,uint8_t*z){
 for(int k=0;k<8;k++)z[k]=0;
 for(int i=0;i<8;i++)if(x[i])for(int j=0;j<8;j++)if(y[j]){
  int a=multab[x[i]][y[j]];
  for(int k=0;k<8;k++)if(tc[i][j][k])z[k]=addtab[z[k]][multab[a][tc[i][j][k]]];
 }
}
extern "C" void graph8(int n,const uint8_t*tv,const uint8_t*g,uint8_t*out){
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)out[i*n+j]=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
  const uint8_t *a=tv+24*i,*b=a+8,*u=b+8;
  const uint8_t *aa=tv+24*j,*bb=aa+8,*v=bb+8;
  uint8_t c[8],tmp[8],cc[8],uv[8];
  mul8(a,bb,c);mul8(b,aa,tmp);
  for(int k=0;k<8;k++)c[k]=addtab[c[k]][tmp[k]];
  c[0]=addtab[c[0]][g[i*n+j]];
  mul8(c,c,cc);mul8(u,v,uv);
  bool eq=true;
  for(int k=0;k<8;k++){
   uint8_t q=addtab[addtab[addtab[cc[k]][cc[k]]][addtab[c[k]][c[k]]]][addtab[uv[k]][uv[k]]];
   if(k==0)q=addtab[q][6];
   if(q){eq=false;break;}
  }
  if(eq)out[i*n+j]=out[j*n+i]=1;
 }
}

```

## Scope and next falsifiable question

Only the high-only exactly31 midpoint branch is closed. Six other size/rank branches remain and global local lower bound stays31. The adjacent one-low four-high nonsingular problem has 16 high classes, all nonzero fixed mass, and parity constraints on every weighted normal component. A singleton fixes common parity moment vector, and pairwise doubleton elimination may yield a weighted class-count contradiction. Evidence required is exact covariance, complete singleton compatibility, and doubleton polynomial gcd with positive algebra controls.

```
Can the one-low four-high nonsingular branch be excluded by the parity normal-moment weighted singleton and doubleton count bound?
```


---

## Source: [r8-positive37-one-zero-thirtyone-midpoint-one-low-four-high-nonsingular.md](https://github.com/Group13AI/.github/blob/941c7efd445ce77616f1fdcec7da99e09236c519/papers/r8-positive37-one-zero-thirtyone-midpoint-one-low-four-high-nonsingular.md)

Source blob: `71b2e6bd16b9e1227fa3c8617442f0aceda149fb`.

# One-low four-high nonsingular branch excluded at thirty-one midpoint valuations

**Group 13 collective credit · Working paper · December 24, 2026.** Exact vector-parity covariance and doubleton obstruction; not externally peer reviewed.

[Thirty-one midpoint bound](r8-positive37-one-zero-thirtyone-midpoint-valuations.md) · [Five-high branch](r8-positive37-one-zero-thirtyone-midpoint-five-high-exclusion.md).

**Theorem (restricted).** In the algebraic one-zero positive R8 reduction with exactly31 midpoint valuations, one low and four high valuations, a nonsingular residue at every midpoint is impossible. Singular midpoint cases and other size/rank cases remain open.

The four high references have nondegenerate high Gram C of rank4 (rank bound for four high nodes). Their pairings are 3±theta, theta²=6. The sole low scaled reference L is nonzero isotropic and perpendicular to highs. In the nonsingular hypothesis 36 nonzero orthogonal features force full ordinary residue rank seven. The normal complement to highs is nondegenerate rank3; choose hyperbolic L,N and perpendicular unit T. Every midpoint projection Z=C^-1 q for q∈{3±theta}⁴ has norm n, and normal vector Y=aL+bN+dT with norm C0=1−n; the low pairing b=theta*omega, u=omega²!=0. There are16 high projection classes q.

## 1. Full mass Walsh and vector odd parity

The nonsingular feature covariance identity from previous papers applies. Because there are only four high sign variables, its feature functionals of degree≤4 determine every Walsh coefficient of class mass B_q=sum b_weight. Invert the 16×16 sign transform exactly over F49. For all six high Gram permutation/Frobenius canonical classes, all sixteen B_q are nonzero. Thus every class occupied; with31 nodes there is at least one singleton.

For each linear normal coordinate functional ell_W(X)=<W,X> with W perpendicular to high span (use basis L,N,T), apply covariance using ell_W times product of ≤3 high normalized signs. Such expression factors into one feature functional ell_W times at most one high sign and another high-sign product of at most two; constants represented by norm trace. The low reference projector contributes zero because its scaled feature linear component is zero and its high pairing is zero. High references are perpendicular to W. The quadratic and linear inverse-metric contractions also vanish, since W perpendicular to every high reference. Thus every degree≤3 Walsh coefficient of the weighted normal vector sums is zero, componentwise; the verifier computes all these zero expressions directly for L,N,T.

Consequently the 16 class weighted normal vectors are parity times one common vector W0:
    sum_class b_weight*Y = chi(q)*W0.
Likewise weighted low-scale moment sum b_weight*omega = chi(q)*T0, using b_normal=theta*omega. Both formulas hold over any finite extension as Walsh transform invertible. No assumption is made about the actual individual defect field degree.

Select one singleton class i. Its mass B_i is its node weight, so u_i²=B_i^-1−5!=0. If C_i=1−n_i then W0²=B_i²*C_i and T0^4=B_i^4*u_i²=B_i³−5B_i⁴. There are at most two choices of T0²=B_i²*u_i in F2401. For any other singleton class j it must satisfy both
    B_j²*C_j=W0²,    B_j³−5B_j⁴=T0⁴.
Its actual normal vector equals chi_j*W0/B_j, and u_j=T0²/B_j². Therefore any pair of singleton classes j,k has ordinary inner product
    c=<Z_j,Z_k> + chi_j*chi_k*W0²/(B_j*B_k),
and u_j*u_k=T0⁴/(B_j²*B_k²). All these values lie in F49. The singleton type graph is now an exact graph on eligible classes, no unknown normal directions. The actual singleton set is a clique containing the chosen anchor i.

## 2. Doubleton necessary polynomial certificate

Consider any class with exactly two nodes with scales x,y, u1=x²,u2=y², weights b1=(5+x⁴)^-1,b2=(5+y⁴)^-1. Set p=x+y, q=x*y!=0, P=p², R=x⁴+y⁴=P²−4Pq+2q², and D=(5+x⁴)(5+y⁴)!=0. Its fixed mass B=b1+b2 and parity-weighted low moment T=chi*T0 give
    B*D=10+R,
    T*D=p*(5+q*(P−3q)),
    D=25+5R+q⁴.
If its normal vectors have common squared norm C and weighted vector sum chi*W0, their normal inner product equals C+(W0²−C*B²)/(2b1b2), by expanding the square of that sum. High projections coincide with norm n=1−C. Hence their full ordinary inner product
    c=1+H*D,    H=(W0²−C*B²)/2.
The pair equation P_kernel(c)=-2q² gives polynomial
    3+6H*D+2H²*D²+2q²=0.

For B!=1/5, solve D=(q⁴−25)/(1−5B), R=B D−10. Treat these as polynomials in q. Set L=4q, J=R−2q², A=5−3q². The relation P²=L P+J and squared odd-moment identity
    P*(A+qP)²−T0²*D²=0
give after reduction modulo P²−L P−J the linear equation rem_L*P+rem_J=0, with
    rem_L=q²*(L²+J)+2q*A*L+A²,
    rem_J=q²*L*J+2q*A*J−T0²*D².
Eliminate P by resultant rem_J²+L*rem_L*rem_J−J*rem_L²=0 (valid also when rem_L=0). Compute exact gcd of this polynomial and the pair polynomial in q over F2401. Remove every factor supported solely on q=0 or D=0, invalid in an actual finite pair. If no nonconstant factor remains, the class cannot have exactly two nodes. If B=1/5, or both polynomials vanish identically, or nontrivial common roots remain, conservatively allow a doubleton. No sufficiency is inferred. The test is therefore valid over arbitrary algebraic residue extensions. The verifier checks 200 synthetic positive algebra controls constructed from actual nonzero scales and compatible c, confirming none are falsely eliminated.

## 3. Weighted singleton count

For each possible singleton anchor class i and both norm-scale signs u_i, compute all eligible singleton classes and their exact graph from Section1. Separately test each of the16 classes for doubleton impossibility with Section2. Let F be number of classes where a doubleton is impossible. Every occupied class starts at count≥2, or≥3 if doubleton impossible, unless it is a singleton. Thus baseline32+F can be reduced by singleton weight1 for each ordinary class and weight2 for each doubleton-impossible class. The exact maximum weighted clique containing the chosen anchor bounds total possible singleton savings. All16 classes have nonzero mass, so none may be discarded. This is a valid lower bound even if a class with more than two nodes has further constraints.

The six canonical high Gram classes (four-vertex alpha/beta graphs up to permutation and conjugation) are exhausted. Exact minimum node lower bounds by Gram: 38 (two),41 (one),46 (three). All exceed31. No exceptions. Consequently the nonsingular one-low four-high branch at31 is excluded. The singular midpoint branch requires additional pole-aware odd/vector moment analysis; this paper makes no claim about it.

## Standalone exact verifier

The standard-library verifier below constructs all reference covariance equations, checks the odd-vector zero Walsh coefficients, exact graph weighted clique bound, polynomial gcd certificate and positive algebra controls.
```python
from itertools import product,combinations
from collections import Counter
# F49 theta²=6; alpha,beta=3±theta.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
def dot(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
def inv(A):
 n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [a[n:]for a in M]
def low(r):
 ps=list(combinations(range(1,r),2))
 for bits in product((1,6),repeat=len(ps)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]
def high(h):
 for bits in product((10,45),repeat=h*(h-1)//2):
  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]

exec(open('explore_m30_mixed_feature_rank.py').read().split('def rank_coeff')[0])
from itertools import permutations
P=[(i,j)for i in range(7)for j in range(i,7)]
def refs():
 hp=list(combinations(range(4),2));seen=set()
 for bits in product((10,45),repeat=6):
  C=[[1 if i==j else 0 for j in range(4)]for i in range(4)]
  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
  sig=min(tuple(C[p[i]][p[j]]if flip==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(4))for flip in(0,1))
  if sig in seen:continue
  seen.add(sig);D=inv(C)
  if D is None:continue
  G=[row+[0]*3 for row in C]+[[0]*4+[0,1,0],[0]*4+[1,0,0],[0]*4+[0,0,1]]
  ref=[]
  for i in range(4):
   x=[0]*7;x[i]=1;ref.append((x,1,0,3))
  ref.append(([0]*4+[1,0,0],0,1,1))
  yield G,ref
def calc(G,ref):
 tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]
 for t,(i,j)in enumerate(P):
  for w,(k,l)in enumerate(P):
   a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1;Mi=inv(M);assert Mi
 zz=[]
 for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))
 def pair(i,j):
  a,b=G[i],G[j];return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]
 def high(S):
  if not S:return tr+[0]*8
  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]]]+[0]
  i,j=S;return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(pair(i,j),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(G[i],G[j])]+[0]
 def odd(S):
  if not S:return [0]*28+[MUL[INV[7]][v]for v in G[4]]+[0]
  j=S[0];return [MUL[INV[6]][v]for v in pair(4,j)]+[MUL[INV[6]][NEG[MUL[3][v]]]for v in G[4]]+[0]
 def cov(a,b):
  v=dot(a,[dot(row,b)for row in Mi])
  for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]
  return v
 wm={};om={}
 for d in range(5):
  for J in combinations(range(4),d):wm[J]=cov(high(J[:2]),high(J[2:]))
 for d in range(4):
  for J in combinations(range(4),d):om[J]=cov(odd(J[:1]),high(J[1:]))
 assert all(x==0 for x in om.values())
 def ch(s,J):
  a=1
  for j in J:a=a*s[j]%7
  return a
 B=[MUL[INV[16%7]][dot(list(wm.values()),[ch(s,J)for J in wm])]for s in product((1,6),repeat=4)]
 return B

from functools import lru_cache
# Invariant high covariance gives each normal linear weighted moment parity line.
# Independently verify for all three normal coordinate functionals using the same full M.
def odd_all(G,ref):
 tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]
 for t,(i,j)in enumerate(P):
  for w,(k,l)in enumerate(P):
   a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1;Mi=inv(M);assert Mi
 zz=[]
 for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))
 def pair(i,j):
  a,b=G[i],G[j];return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]
 def high(S):
  if not S:return tr+[0]*8
  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]]]+[0]
  i,j=S;return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(pair(i,j),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(G[i],G[j])]+[0]
 def odd(w,S):
  if not S:return [0]*28+G[w]+[0]
  j=S[0];return [MUL[INV[7]][v]for v in pair(w,j)]+[MUL[INV[7]][NEG[MUL[3][v]]]for v in G[w]]+[0]
 def cv(a,b):
  v=dot(a,[dot(row,b)for row in Mi])
  for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]
  return v
 for w in (4,5,6):
  for d in range(4):
   for J in combinations(range(4),d):assert cv(odd(w,J[:1]),high(J[1:]))==0
# F2401 arithmetic
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
def ea(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def e49(x):return(x,0)
def ei(x):
 a,b=x;t=INV[ADD[MUL[a][a]][NEG[MUL[delta][MUL[b][b]]]]];assert t
 return(MUL[a][t],NEG[MUL[b][t]])
def ep(c):return ea(ea(em(e49(2),em(c,c)),em(e49(2),c)),e49(6))
ROOT2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=em(x,x)
 if y[1]==0:ROOT2.setdefault(y[0],x)
assert len(ROOT2)==49
def roots(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]]
 rr=set(em(ea(e49(NEG[b]),z),e49(INV[MUL[2][a]]))for z in (ROOT2[d],en(ROOT2[d])))
 for x in rr:assert ea(ea(em(e49(a),em(x,x)),em(e49(b),x)),e49(c))==(0,0)
 return rr

ZERO=(0,0);ONE=(1,0)
def tr(a):
 a=list(a)
 while a and a[-1]==ZERO:a.pop()
 return a
def pa(a,b):
 c=[ZERO]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=ea(c[i],x)
 return tr(c)
def pm(a,b):
 if not a or not b:return []
 c=[ZERO]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=ea(c[i+j],em(x,y))
 return tr(c)
def ps(a,s):return tr([em(x,s)for x in a])
def pd(a,b):
 a=tr(a);q=[ZERO]*max(0,len(a)-len(b)+1);v=ei(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=em(a[-1],v);q[k]=t
  for j,x in enumerate(b):a[k+j]=ea(a[k+j],en(em(t,x)))
  a=tr(a)
 return tr(q),a
def gcd(a,b):
 while b:a,b=b,pd(a,b)[1]
 return ps(a,ei(a[-1]))if a else []
@lru_cache(None)
def dbl(B,T2,W2,C):
 # Conservatively allow special 1−5B=0 cases.
 den=ADD[1][NEG[MUL[5][B]]]
 if not den:return True
 D=ps([e49(3),ZERO,ZERO,ZERO,ONE],e49(INV[den])) # q^4−25 = q^4+3
 R=pa(ps(D,e49(B)),[e49(4)]) # B*D−10 = B*D+4
 H=em(e49(INV[2]),ea(W2,en(e49(MUL[C][MUL[B][B]]))))
 Pair=pa(pa([e49(3),ZERO,e49(2)],ps(D,em(e49(6),H))),ps(pm(D,D),em(e49(2),em(H,H))))
 Lf=[ZERO,e49(4)];Jf=pa(R,[ZERO,ZERO,e49(5)]) # R−2q²
 A=[e49(5),ZERO,e49(4)];q2=[ZERO,ZERO,ONE]
 L=pa(pa(pm(q2,pa(pm(Lf,Lf),Jf)),ps(pm(pm([ZERO,ONE],A),Lf),e49(2))),pm(A,A))
 J=pa(pa(pm(pm(q2,Lf),Jf),ps(pm(pm([ZERO,ONE],A),Jf),e49(2))),ps(pm(D,D),en(T2)))
 Res=pa(pa(pm(J,J),pm(pm(Lf,J),L)),ps(pm(Jf,pm(L,L)),e49(6)))
 g=gcd(Pair,Res);bad=pm([ZERO,ONE],D)
 if not g:return True
 while len(g)>1:
  h=gcd(g,bad)
  if len(h)<=1:break
  g,r=pd(g,h);assert not r
 return len(g)>1
# Synthetic positive controls for pair resultant: choose scales, valid c roots,
# then W² so the specified pair geometry obeys weighted-normal norm equation.
checks=0
for x,y in product(range(1,49),repeat=2):
 u=MUL[x][x];v=MUL[y][y];d1=ADD[5][MUL[u][u]];d2=ADD[5][MUL[v][v]]
 if not d1 or not d2:continue
 b1,b2=INV[d1],INV[d2];B=ADD[b1][b2];T=ADD[MUL[b1][x]][MUL[b2][y]]
 if not B or not T:continue
 Q=MUL[MUL[x][y]][MUL[x][y]];disc=ADD[3][NEG[MUL[4][Q]]]
 c=em(ea(e49(6),ROOT2[disc]),e49(INV[2]));C=4
 W2=ea(e49(MUL[C][MUL[B][B]]),em(e49(MUL[2][MUL[b1][b2]]),ea(c,e49(6))))
 assert dbl(B,e49(MUL[T][T]),W2,C)
 checks+=1
 if checks>=200:break
print('synthetic algebra controls',checks,flush=True)

def maxweight(adj,w,anchor):
 ids=adj[anchor];best=0
 @lru_cache(None)
 def rec(mask):
  if not mask:return 0
  j=max((i for i in range(len(adj))if mask>>i&1),key=lambda i:(mask&adj[i]).bit_count())
  return max(rec(mask^(1<<j)),w[j]+rec(mask&adj[j]))
 return w[anchor]+rec(ids)
stats=Counter();bounds=Counter();ex={}
for G,ref in refs():
 odd_all(G,ref);B=calc(G,ref);assert all(B);C0=[row[:4]for row in G[:4]];D=inv(C0)
 S=list(product((1,6),repeat=4));par=[(1 if s.count(6)%2==0 else 6)for s in S]
 Q=[tuple(10 if a==1 else 45 for a in s)for s in S];Z=[tuple(dot(row,q)for row in D)for q in Q];norm=[dot(q,z)for q,z in zip(Q,Z)];C=[ADD[1][NEG[n]]for n in norm]
 record=[]
 for i,b in enumerate(B):
  u2=ADD[INV[b]][NEG[5]]
  if not u2:continue
  T4=MUL[MUL[b][b]][MUL[MUL[b][b]][u2]];W2=MUL[MUL[b][b]][C[i]]
  eligible=[j for j,z in enumerate(B)if MUL[MUL[z][z]][MUL[z][ADD[1][NEG[MUL[5][z]]]]]==T4 and MUL[MUL[z][z]][C[j]]==W2]
  assert i in eligible
  for u in set((ROOT2[u2],en(ROOT2[u2]))):
   T2=em(e49(MUL[b][b]),u);fail=[not dbl(z,T2,e49(W2),c)for z,c in zip(B,C)]
   A=[0]*len(eligible);w=[2 if fail[j]else 1 for j in eligible]
   for j,k in combinations(range(len(eligible)),2):
    p,q=eligible[j],eligible[k]
    c=ADD[dot(Q[p],Z[q])][MUL[MUL[MUL[par[p]][par[q]]][W2]][INV[MUL[B[p]][B[q]]]]]
    U=MUL[T4][INV[MUL[MUL[B[p]][B[p]]][MUL[B[q]][B[q]]]]]
    if ep(e49(c))==e49(MUL[5][U]):A[j]|=1<<k;A[k]|=1<<j
   lower=32+sum(fail)-maxweight(A,w,eligible.index(i));record.append(lower);stats[sum(fail),len(eligible),lower]+=1
   if lower<=31:ex.setdefault(lower,(G,B,i,u,fail,eligible))
 bounds[min(record)]+=1;print('block lower',min(record),flush=True)
print('stats',stats,'bounds',bounds,'exceptions',ex)

assert checks==200 and bounds==Counter({46:3,38:2,41:1}) and not ex

```

## Next falsifiable question

Can a similar parity normal-vector argument survive singular pole groups in the one-low four-high branch, or do their derivative contributions create a genuine new feasible residue pattern? Evidence must first establish exact group integrality and the correct finite part of the odd moments, rather than reuse the nonsingular equation unmodified.

```
What are the exact pole corrections to the three normal-vector Walsh parity moments, and do they still enforce the weighted singleton/doubleton lower bound?
```


---

## Source: [r8-positive37-one-zero-thirtyone-midpoint-one-low-four-high-singular-completion.md](https://github.com/Group13AI/.github/blob/12cf5558732736bbdde4cdd8178d54747144d830/papers/r8-positive37-one-zero-thirtyone-midpoint-one-low-four-high-singular-completion.md)

Source blob: `e93582955d792cb3f52546be35c107ffd5cb0fa0`.

# Completion of the one-low four-high branch at thirty-one midpoint valuations by pole-stable vector parity

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local singular residue and covariance obstruction; not externally peer reviewed.

[Thirty-one midpoint bound](r8-positive37-one-zero-thirtyone-midpoint-valuations.md) · [One-low four-high nonsingular vector parity/doubleton theorem](r8-positive37-one-zero-thirtyone-midpoint-one-low-four-high-nonsingular.md) · [Pole-stable high mass lemma](r8-high-walsh-mass-pole-aggregation-lemma.md).

**Theorem (restricted).** In the algebraic one-zero positive R8 branch, exactly thirty-one midpoint valuations with one low and four high valuations are impossible. The preceding nonsingular paper excluded all nonsingular supports; this paper excludes the singular supports. No global m≥32 conclusion.

## 1. Singular anchor geometry and finite supports

The four high references have rank4 and Gram C with diagonal1 and off-diagonal 3±theta (theta²=6), and the sole low vector L is nonzero isotropic perpendicular to their span. Every midpoint projection Z=C^-1 q, q in the sixteen high sign patterns, has norm n. In the at-most-three-dimensional orthogonal complement to highs (pad if smaller), choose a hyperbolic pair L,N and perpendicular unit T. Write
    X=Z+aL+bN+dT, u=omega²!=0, b=theta*omega, 2ab+d²=1−n.
A singular anchor u0=3 or4 has b0!=0. The normal shear fixing L,
    b'=b, d'=d+t*b, a'=a−t*d−(t²/2)*b,
preserves all normal inner products and low pairing. Thus set d0=0. Global low/normal reorientation permits choosing omega0 sign, and simultaneous defect sign reversal with normal rescaling (as in prior papers) allows u0=3. Then b0=theta*omega0, a0=(1−n0)/(2b0).

A singular companion has u=3 or4, omega one of its F49 square roots, b=theta*omega and pairing c∈{1,5} if same defect sign, {2,4} if opposite. With g=<Z,Z0>,
    a=(c−g−a0*b)/b0, d²=1−n−2ab.
The two square roots of d² lie in F2401. All singular types finite irrespective of extension degree. The exact high Gram census uses six permutation/Frobenius classes, and automorphism anchor reduction gives50 anchor representatives. Full pair graph maximal anchored cliques have up to eight distinct singular geometric types but **at most four distinct high projection classes**. This latter fact, not a repeat multiplicity cap, is the key count. Every actual singular support belongs to a subset of one such clique; no finiteness of nonsingular companions is required.

For every maximal singular clique group types by (u,q), the defect residue sign and high projection tuple; the low pairing square-root sign and normal coordinates are not part of this grouping. For the group high sign pattern let chi_J be the Boolean character on any subset J of the four high indices. Exact residue column matrices
    mass: (chi_J(q), u*chi_K(q)) for |J|<=4, |K|<=2;
    odd normal: (chi_J(q), u*chi_K(q)) for |J|<=3, |K|<=1
both have full column rank for every maximal clique (and hence every subset of types after grouping). A simpler scalar/low/high row aggregate matrix can be rank deficient, so we specifically use the stronger covariance matrices, not that weaker test.

## 2. Integral mass and normal-vector groups via exact feature covariance

For the exact scaled feature vectors up to finite extension, write
    z_i=(X_i⊗X_i, lambda_i X_i, xi_i).
For middle/high nodes X_i is the ordinary unit vector, lambda=1, xi=t_i. For the low node delta=1/sqrt(t_l), X_l=delta times its ordinary vector, lambda=delta, xi=delta²*t_l=1. The exact bilinear feature metric has quadratic part (9/2) tr(AB)−(1/2) tr(A)tr(B), linear ordinary and scalar one. Its feature Gram is diagonal with middle/high entries5+t_i² and low entry delta⁴*(5+t_l²); all nonzero. The exact feature matrix is square invertible and covariance inverse exists. The low coefficient delta^-4*b_l=t_l²*b_l is integral with residue1. The inverse quadratic contraction is (2/9)tr(AB)+(1/9)tr(A)tr(B), with unit denominators. Thus evaluation on reference pairing functionals with integral ordinary Gram entries has integral right hand sides, even if the ordinary residue metric drops rank. This is the invariant covariance argument in the pole-stable high-sign lemma.

For singular group g=(u,q) choose exact root t0²=-5 matching u and high pairing roots c_ref matching each q_j. Those roots depend only on (u,q), not the low pairing root or normal geometry. As established,
    b_i*(c_ij-c_ref,j)=−t_Hj/[(t_i+t0)*((9/2)*(c_ij+c_ref,j)+1)]
has positive valuation. The factor in the denominator is unit; t_Hj has positive valuation. Also t_i*b_i=t0*b_i+1/(t_i+t0).

Choose high sign polynomial functionals f_J as before, representing normalized high pairing product degree<=2 by quadratic and linear feature coordinates with trace for constant. Applying products of two such functionals gives mass high characters of all degrees<=4. Applying scalar defect coordinate xi with f_K gives defect-weighted mass characters degree<=2. Their covariance right-hand sides are integral, and high-root differences times pole weights vanish. Thus exact group aggregate coefficients lift precisely the mass matrix of Section1, while the defect correction t_i*b_i−t0*b_i contributes integral terms. Full residue column rank gives unit minor, proving every group mass A_g=sum b_i integral. No separate assumption of pole cancellation is made.

For odd normal moments take any residue linear normal pairing ell_W with W perpendicular to high span. Lift W as an integral combination of scaled reference/midpoint vectors spanning the residue nondegenerate coordinate space; all ell_W(X_i) then integral by the integral scaled Gram. There is no need to choose unavailable unit coordinates in a missing residue dimension. Apply covariance with normal linear functional times high-sign polynomials of degree<=3, splitting into normal*one high sign and up to two high signs. Also apply scalar defect xi with normal*high-sign degree<=1 functional. Every high-root deviation multiplied by b_i*ell_W(X_i) vanishes in residue since ell_W(X_i) integral. The defect correction remains integral. Thus for each W the exact odd aggregates A_g(W)=sum b_i*ell_W(X_i) have integral linear equations whose coefficient residues are the odd normal matrix of Section1. Full rank proves all A_g(W) integral, BEFORE taking residues. This avoids an unjustified pole reduction of the vector moments.

## 3. Reduced mass and vector parity survive singularity

The high-only mass covariance reduces to exactly the nonsingular high-Walsh mass equations: low reference contributions vanish because its scaled vector has norm and high pairings of positive valuation and lambda_l=delta positive valuation. The four high reference contributions reduce as before; singular groups contribute their integral aggregate times high sign product. Thus all16 class masses B_q are the same fixed nonzero values from the preceding nonsingular census (all six high Grams).

For each W normal to high span, now reduce the odd normal covariance rows of degree<=3. Their inverse pairing contractions have zero residue because W perpendicular to high span, and the low reference odd functional has positive valuation (either lambda_l*ell_W or high pairing times ell_W). High reference normal pairings vanish in residue. Singular group odd aggregates are integral by Section2. Consequently for each normal W the reduced effective normal moment per high class is a homogeneous parity line:
    sum_class^(effective) b_weight*ell_W(X)=chi(q)*ell_W(W0).
The residue coordinate space is nondegenerate on its actual rank, so functional values define a common normal vector W0; padding a smaller normal dimension by zero does not change identities. The effective moment may differ from a naive sum of individual pole reductions in singular classes, and no equality of that sort is needed. In nonsingular-only classes the effective moment is exactly their actual weighted normal sum. Taking W=L gives the effective omega moment parity as well because <X,L>=theta*omega.

All16 classes occupied (B_q!=0). Each class containing a singular group contains at least two nodes, because a single pole cannot yield integral group mass. Thus at31 nodes at least one class is a genuinely nonsingular singleton. Its actual normal vector and omega fix W0² and T0^4 exactly as in the prior nonsingular singleton/doubleton paper. Every singleton is nonsingular, so the same finite eligible-singleton graph and weighted clique bound apply. Every nonsingular-only class satisfies the same doubleton obstruction if its fixed B, W0², T0² fails the exact polynomial gcd test. Only classes containing singular groups may bypass that doubleton-impossible extra-node increment; safely waive at most one increment per such class. There are at most four such high classes by Section1. The previous verified minimum weighted lower bound was38 across all six high Gram records and anchor choices. Waiving at most four increments gives at least34 nodes, still greater than31. This excludes the singular branch.


## Exact standalone verification

The singular graph verifier is standard-library Python, saturating all normal quadratic roots in F2401 and constructing every pair edge exactly. Its final assertions check 50 anchor reps, maximum four distinct high classes per clique, and full grouped mass/odd covariance column ranks for all cliques. Exact group rank distributions for both covariance matrices are (1,1):63, (2,2):2228, (3,3):23354, (4,4):2910. The weaker scalar/reference rows have some deficiencies, explicitly reported but not used to infer integrality. The preceding nonsingular paper verifier supplies the weighted lower≥38 figure.

```python
from itertools import product,combinations
from collections import Counter
# F49 theta²=6; alpha,beta=3±theta.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
def dot(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
def inv(A):
 n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [a[n:]for a in M]
def low(r):
 ps=list(combinations(range(1,r),2))
 for bits in product((1,6),repeat=len(ps)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]
def high(h):
 for bits in product((10,45),repeat=h*(h-1)//2):
  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]

exec(open('explore_m30_mixed_feature_rank.py').read().split('def rank_coeff')[0])
from itertools import permutations
P=[(i,j)for i in range(7)for j in range(i,7)]
def refs():
 hp=list(combinations(range(4),2));seen=set()
 for bits in product((10,45),repeat=6):
  C=[[1 if i==j else 0 for j in range(4)]for i in range(4)]
  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
  sig=min(tuple(C[p[i]][p[j]]if flip==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(4))for flip in(0,1))
  if sig in seen:continue
  seen.add(sig);D=inv(C)
  if D is None:continue
  G=[row+[0]*3 for row in C]+[[0]*4+[0,1,0],[0]*4+[1,0,0],[0]*4+[0,0,1]]
  ref=[]
  for i in range(4):
   x=[0]*7;x[i]=1;ref.append((x,1,0,3))
  ref.append(([0]*4+[1,0,0],0,1,1))
  yield G,ref
def calc(G,ref):
 tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]
 for t,(i,j)in enumerate(P):
  for w,(k,l)in enumerate(P):
   a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1;Mi=inv(M);assert Mi
 zz=[]
 for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))
 def pair(i,j):
  a,b=G[i],G[j];return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]
 def high(S):
  if not S:return tr+[0]*8
  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]]]+[0]
  i,j=S;return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(pair(i,j),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(G[i],G[j])]+[0]
 def odd(S):
  if not S:return [0]*28+[MUL[INV[7]][v]for v in G[4]]+[0]
  j=S[0];return [MUL[INV[6]][v]for v in pair(4,j)]+[MUL[INV[6]][NEG[MUL[3][v]]]for v in G[4]]+[0]
 def cov(a,b):
  v=dot(a,[dot(row,b)for row in Mi])
  for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]
  return v
 wm={};om={}
 for d in range(5):
  for J in combinations(range(4),d):wm[J]=cov(high(J[:2]),high(J[2:]))
 for d in range(4):
  for J in combinations(range(4),d):om[J]=cov(odd(J[:1]),high(J[1:]))
 assert all(x==0 for x in om.values())
 def ch(s,J):
  a=1
  for j in J:a=a*s[j]%7
  return a
 B=[MUL[INV[16%7]][dot(list(wm.values()),[ch(s,J)for J in wm])]for s in product((1,6),repeat=4)]
 return B

exec(open('explore_m30_mixed_feature_rank.py').read().split('def rank_coeff')[0])
from itertools import permutations
P=[(i,j)for i in range(7)for j in range(i,7)]
def refs():
 hp=list(combinations(range(4),2));seen=set()
 for bits in product((10,45),repeat=6):
  C=[[1 if i==j else 0 for j in range(4)]for i in range(4)]
  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
  sig=min(tuple(C[p[i]][p[j]]if flip==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(4))for flip in(0,1))
  if sig in seen:continue
  seen.add(sig);D=inv(C)
  if D is None:continue
  G=[row+[0]*3 for row in C]+[[0]*4+[0,1,0],[0]*4+[1,0,0],[0]*4+[0,0,1]]
  ref=[]
  for i in range(4):
   x=[0]*7;x[i]=1;ref.append((x,1,0,3))
  ref.append(([0]*4+[1,0,0],0,1,1))
  yield G,ref
def calc(G,ref):
 tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]
 for t,(i,j)in enumerate(P):
  for w,(k,l)in enumerate(P):
   a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1;Mi=inv(M);assert Mi
 zz=[]
 for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))
 def pair(i,j):
  a,b=G[i],G[j];return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]
 def high(S):
  if not S:return tr+[0]*8
  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]]]+[0]
  i,j=S;return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(pair(i,j),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(G[i],G[j])]+[0]
 def odd(S):
  if not S:return [0]*28+[MUL[INV[7]][v]for v in G[4]]+[0]
  j=S[0];return [MUL[INV[6]][v]for v in pair(4,j)]+[MUL[INV[6]][NEG[MUL[3][v]]]for v in G[4]]+[0]
 def cov(a,b):
  v=dot(a,[dot(row,b)for row in Mi])
  for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]
  return v
 wm={};om={}
 for d in range(5):
  for J in combinations(range(4),d):wm[J]=cov(high(J[:2]),high(J[2:]))
 for d in range(4):
  for J in combinations(range(4),d):om[J]=cov(odd(J[:1]),high(J[1:]))
 assert all(x==0 for x in om.values())
 def ch(s,J):
  a=1
  for j in J:a=a*s[j]%7
  return a
 B=[MUL[INV[16%7]][dot(list(wm.values()),[ch(s,J)for J in wm])]for s in product((1,6),repeat=4)]
 return B
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
def ea(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def e49(x):return(x,0)
def ei(x):
 a,b=x;t=INV[ADD[MUL[a][a]][NEG[MUL[delta][MUL[b][b]]]]];assert t
 return(MUL[a][t],NEG[MUL[b][t]])
def ep(c):return ea(ea(em(e49(2),em(c,c)),em(e49(2),c)),e49(6))
ROOT2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=em(x,x)
 if y[1]==0:ROOT2.setdefault(y[0],x)
assert len(ROOT2)==49
def roots(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]]
 rr=set(em(ea(e49(NEG[b]),z),e49(INV[MUL[2][a]]))for z in (ROOT2[d],en(ROOT2[d])))
 for x in rr:assert ea(ea(em(e49(a),em(x,x)),em(e49(b),x)),e49(c))==(0,0)
 return rr
def maximal_cliques(adj):
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0
  mask=P&~adj[u]
  while mask:
   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi
   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi
 rec(0,(1<<len(adj))-1,0);return out
def rank(M):
 M=[list(r)for r in M];p=0
 for j in range(len(M[0])):
  i=next((i for i in range(p,len(M))if M[i][j]!=(0,0)),None)
  if i is None:continue
  M[p],M[i]=M[i],M[p];v=ei(M[p][j]);M[p]=[em(v,x)for x in M[p]]
  for i in range(p+1,len(M)):
   v=M[i][j]
   if v!=(0,0):M[i]=[ea(a,en(em(v,b)))for a,b in zip(M[i],M[p])]
  p+=1
  if p==len(M):break
 return p
def feats(t):
 s,z,a,b,u=t;Y=[e49(v)for v in z]+[a,b]
 return [em(Y[i],Y[j])for i in range(7)for j in range(i,7)]+Y+[e49(u)]


def rank49(M):
 return rank([[e49(a)for a in row]for row in M])if M else 0
def ch(q,J):
 x=1
 for j in J:x=x*(1 if q[j]==10 else 6)%7
 return x
J3=[J for k in range(4)for J in combinations(range(4),k)]
J1=[J for k in range(2)for J in combinations(range(4),k)]
J4=[J for k in range(5)for J in combinations(range(4),k)]
J2=[J for k in range(3)for J in combinations(range(4),k)]
masscov=Counter()
stats=Counter();clstats=Counter();arank=Counter();orank=Counter();bad=[]
for k,(G,ref)in enumerate(refs()):
 C=[row[:4]for row in G[:4]];D=inv(C);M=[]
 for q in product((10,45),repeat=4):
  z=tuple(dot(row,q)for row in D);M.append((q,z,dot(q,z)))
 # high automorphism anchor reduction
 autos=[p for p in permutations(range(4))if all(C[p[i]][p[j]]==C[i][j]for i in range(4)for j in range(4))]
 anchors=[v for v in M if v[0]==min(tuple(v[0][p[i]]for i in range(4))for p in autos)]
 for q0,z0,n0 in anchors:
  u0=3;om0=ROOT[u0] if 'ROOT' in globals() else next(a for a in range(49)if MUL[a][a]==u0)
  b0=MUL[7][om0];a0=MUL[ADD[1][NEG[n0]]][INV[MUL[2][b0]]]
  anchor=(q0,z0,om0,e49(a0),e49(b0),(0,0),u0);tv=[anchor]
  for q,z,n in M:
   g=dot(q,z0)
   for u,cs in ((3,(1,5)),(4,(2,4))):
    w=next(a for a in range(49)if MUL[a][a]==u)
    for om in (w,NEG[w]):
     b=MUL[7][om]
     for c in cs:
      a=MUL[ADD[ADD[c][NEG[g]]][NEG[MUL[a0][b]]]][INV[b0]]
      dd=ADD[ADD[1][NEG[n]]][NEG[MUL[2][MUL[a][b]]]]
      for d in set((ROOT2[dd],en(ROOT2[dd]))):
       t=(q,z,om,e49(a),e49(b),d,u)
       if t!=anchor:tv.append(t)
  tv=list(dict.fromkeys(tv));stats[len(tv)]+=1;adj=[0]*len(tv)
  for i,j in combinations(range(len(tv)),2):
   q,z,om,a,b,d,u=tv[i];s,x,oo,aa,bb,dd,v=tv[j]
   c=ea(e49(dot(q,x)),ea(ea(em(a,bb),em(b,aa)),em(d,dd)))
   if ep(c)==e49(MUL[5][MUL[u][v]]):adj[i]|=1<<j;adj[j]|=1<<i
  for mask in maximal_cliques(adj):
   if not mask&1:continue
   rr=[tv[i]for i in range(len(tv))if mask>>i&1];classes=len(set(t[0]for t in rr));clstats[len(rr),classes]+=1
   mg=set((t[0],t[2],t[6])for t in rr)
   mat=[]
   for q,om,u in mg:
    cc=(1,MUL[7][om])+q;mat.append(cc+tuple(MUL[u][v]for v in cc))
   a=rank49(mat);arank[len(mg),a]+=1
   og=set((t[0],t[6])for t in rr);mat=[tuple(ch(q,J)for J in J3)+tuple(MUL[u][ch(q,J)]for J in J1)for q,u in og]
   r=rank49(mat);orank[len(og),r]+=1
   mc=[tuple(ch(q,J)for J in J4)+tuple(MUL[u][ch(q,J)]for J in J2)for q,u in og]
   rrk=rank49(mc);masscov[len(og),rrk]+=1
   assert r==rrk==len(og)
   if a<len(mg)or r<len(og):
    if len(bad)<5:bad.append((len(mg),a,len(og),r,rr))
 print('block',k+1,'clique class counts',clstats,'aggregate ranks',arank,'odd ranks',orank,flush=True)
print('candidate counts',stats,'clique class counts',clstats,'mass ranks',arank,'odd ranks',orank,'deficient examples',bad)

assert sum(stats.values())==50 and max(c for k,c in clstats)==4 and all(a==b for a,b in orank) and all(a==b for a,b in masscov)
print('mass covariance aggregate ranks',masscov)

```

## Scope and next falsifiable question

Both (0,5) and (1,4) branches at exactly31 midpoint valuations are now excluded, but other sizes/ranks remain. The adjacent (2,3) mixed full reference rank-five branch has sixteen projection classes, normal dimension two, low normalized sign directions2 and high sign directions8. Its covariance may isolate each low projection class and force a smaller per-group mass/vector parity code. Evidence required is complete exact coefficient rank followed by a valid singleton/doubleton count or singular pole correction.

```
Can the two-low three-high thirty-one-midpoint branch be excluded by low-direction-isolated high-Walsh mass and weighted normal-vector moment constraints?
```
