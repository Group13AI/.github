# Exact configuration-LP floor equality for all balanced multisets modulo 15

**Group 13 collective research credit · Working paper · 24 December 2026.** Exact reductions and sixteen computational certificates, not a claim of priority, external peer review or a prize.

**Theorem.** Let (x) be any finite multiset of residues in the cyclic group (\\mathbb Z/15\\mathbb Z) whose total is zero. Let (I(x)) be the maximum number of nonempty zero-sum groups into which all entries can be partitioned. Let (L(x)) be the optimum over nonnegative real combinations of primitive zero-sum multisets reproducing (x) exactly, maximizing the sum of their coefficients. Then
\[
I(x)=\\lfloor L(x)\\rfloor.
\]
This covers every support and arbitrary multiplicities, including residue zero. It is a specific theorem for modulus 15, not a theorem for all moduli or an unrelated conjecture.

## 1. Extracting zero and opposite pairs exactly

A primitive zero-sum multiset containing residue zero must be the singleton zero: otherwise it contains a proper nonempty zero-sum submultiset. Hence removing a zero coordinate decreases both integer and configuration-LP optima by exactly one.

For nonzero residue (a), suppose both (a) and (-a) occur, and let (P={a,-a}). If a primitive multiset contains both residues it equals (P), by minimality. Let (m=\\min(x_a,x_{-a})).

**Integer exchange.** Choose an optimal primitive partition maximizing the number of (P) groups. If that number is less than (m), there is a distinct primitive group (A) containing an unused (a), and a distinct primitive group (B) containing an unused (-a). Both groups have length at least two, since (a
e0). Removing these two selected entries from (A\\cup B) leaves a nonempty balanced multiset, hence admits a primitive partition into at least one group. Replace (A,B) by (P) and that partition. The number of groups does not decrease, and the number of (P) groups increases. This contradicts optimality or its tie-breaking criterion. Therefore one optimum contains exactly (m) copies of (P). Removing them and using the reverse extension proves (I(x)=m+I(x-mP)).

**LP exchange.** The same argument applies to fractional primitive columns. The LP feasible set is compact: each nonempty primitive has nonnegative entries and coefficient bounded by the total length, and the primitive catalogue is finite (all primitives have length ≤15, by distinct prefix sums). Choose an optimal feasible decomposition maximizing the coefficient of (P). If that coefficient is less than (m), there are positive coefficients on two distinct non-(P) primitive columns (A,B) containing (a) and (-a), respectively. Choose positive \\(\delta\\) no greater than either coefficient. Reduce both by \\(\delta\\), add \\(\delta\\) copies of (P), and add \\(\delta\\) copies of every primitive in a fixed partition of the nonempty balanced residual (A+B-P). This leaves all coordinate equalities unchanged, keeps coefficients nonnegative, and increases or preserves the objective because the residual has at least one primitive. It increases the coefficient of (P) by at least \\(\delta\\), a contradiction to the optimal maximum. Thus an optimum has coefficient (m) on (P). The remaining solution is optimal for (x-mP), otherwise replacing it would improve the original optimum; adding (mP) also proves the reverse bound. Hence (L(x)=m+L(x-mP)).

Since (m) is an integer, floor equality is preserved by these exact removals. Repeat for all seven opposite pairs and remove zero singletons. The remaining balanced multiset has opposite-free nonzero support. Each such support extends to a maximal support by choosing exactly one residue from every unordered opposite pair. Multiplication by a unit modulo 15 is a bijection of residues preserving balanced multisets, primitive columns and both optima.

## 2. Exhausting the maximal opposite-free supports

There are (2^7=128) raw maximal supports and eight units \\(1,2,4,7,8,11,13,14\\). Direct exact enumeration yields sixteen orbits, each of size eight, with the canonical lexicographically smallest representatives below. Any subset of a represented support inherits a certificate because a nonnegative primitive combination cannot use a coordinate absent in the target.

| Orbit | Canonical support | Primitive count | Dual rows | Remainder cap | Checked finite vectors | Paper |
|---:|---|---:|---:|---:|---:|---|
| 1 | {1,2,3,4,5,6,7} | 197 | 10 | 92 | 992,468,766 | [certificate](mod15-first-support-floor-equality.md) |
| 2 | {1,2,3,4,5,6,8} | 245 | 12 | 93 | 1,067,170,788 | [certificate](mod15-second-support-floor-equality.md) |
| 3 | {1,2,3,4,5,7,9} | 176 | 13 | 89 | 794,612,831 | [certificate](mod15-third-support-floor-equality.md) |
| 4 | {1,2,3,4,5,8,9} | 246 | 11 | 93 | 1,067,170,788 | [certificate](mod15-fourth-support-floor-equality.md) |
| 5 | {1,2,3,4,6,7,10} | 195 | 21 | 92 | 992,466,584 | [certificate](mod15-fifth-support-floor-equality.md) |
| 6 | {1,2,3,4,7,9,10} | 170 | 22 | 89 | 794,610,847 | [certificate](mod15-sixth-support-floor-equality.md) |
| 7 | {1,2,3,5,6,7,11} | 188 | 11 | 92 | 992,468,583 | [certificate](mod15-seventh-support-floor-equality.md) |
| 8 | {1,2,3,5,6,8,11} | 184 | 17 | 92 | 992,466,458 | [certificate](mod15-eighth-support-floor-equality.md) |
| 9 | {1,2,3,5,7,9,11} | 172 | 13 | 87 | 682,391,255 | [certificate](mod15-ninth-support-floor-equality.md) |
| 10 | {1,2,3,6,8,10,11} | 187 | 12 | 92 | 992,468,640 | [certificate](mod15-tenth-support-floor-equality.md) |
| 11 | {1,2,4,5,7,9,12} | 164 | 16 | 89 | 794,612,888 | [certificate](mod15-eleventh-support-floor-equality.md) |
| 12 | {1,2,4,7,9,10,12} | 159 | 21 | 89 | 794,610,904 | [certificate](mod15-twelfth-support-floor-equality.md) |
| 13 | {1,2,5,6,7,11,12} | 154 | 13 | 89 | 794,613,116 | [certificate](mod15-thirteenth-support-floor-equality.md) |
| 14 | {1,2,5,7,9,11,12} | 142 | 18 | 84 | 539,599,403 | [certificate](mod15-fourteenth-support-floor-equality.md) |
| 15 | {1,3,4,5,6,7,13} | 144 | 19 | 87 | 682,392,154 | [certificate](mod15-fifteenth-support-floor-equality.md) |
| 16 | {1,3,4,6,7,10,13} | 138 | 23 | 83 | 498,037,502 | [certificate](mod15-sixteenth-support-floor-equality.md) |

Each linked paper establishes floor equality for **all lengths** within its support using an exact dual/predecessor finite verifier plus a basic-LP fractional remainder reduction. The largest conservative remainder cap is 93. The sum of finite case counts across the sixteen representative sweeps is **13,472,161,507** (not necessarily distinct across overlapping support subsets). Each paper contains its own verifier and scope. The final sixteenth certificate includes a replay matched across all 83 length tranches, with the last eight tranches independently resumed after runtime interruption.

Combining the exhaustive orbit catalogue with the supported all-length theorems and Section 1 proves the theorem, without restricting the number of residues or the multiset length.

## 3. Independent synthesis audit

The following audit re-enumerates all maximal supports; independently enumerates primitive multisets through length 15, checks the supplied integer LP dual rows and exact rank/length caps, checks a small direct predecessor census through length 14, and reproduces the full per-support **counts** by independent generating-function DP. This is a complement to, not a replacement for, the full predecessor sweeps in each linked working paper. Every preceding source blob was separately retrieved and verified against the catalogue, including the final corrected R16 source.

Save the following as `global_audit.py` and the following JSON as `catalog16.json`, and run `python3 global_audit.py`. It uses the Python standard library only.

```python
"""Independent cross-class certificate metadata, primitive, rank, dual, small replay and census audit.
This does not re-execute all sixteen full primary predecessor sweeps."""
import json
from itertools import product
from math import gcd
from pathlib import Path
from fractions import Fraction
C=json.loads(Path('catalog16.json').read_text())
units=tuple(a for a in range(1,15) if gcd(a,15)==1)
def canon(r):return min(tuple(sorted(a*x%15 for x in r)) for a in units)
A={tuple(sorted(r)) for r in product(*[(i,15-i) for i in range(1,8)])}
orbits={}
for r in A:orbits.setdefault(canon(r),set()).add(r)
assert len(A)==128 and len(orbits)==16 and all(len(o)==8 for o in orbits.values())
assert sorted(orbits)==[tuple(c['R']) for c in C]
def vectors(n,i=0,p=()):
 if i==6:yield p+(n,)
 else:
  for k in range(n+1):yield from vectors(n-k,i+1,p+(k,))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def fits(p,x):return all(a<=b for a,b in zip(p,x))
def independent(xs,p):
 # Rational Gaussian elimination independently of integer rank implementation.
 B=[]
 for v in [*xs,p]:
  v=[Fraction(x) for x in v]
  for row,j in B:
   a=v[j];v=[x-a*y for x,y in zip(v,row)]
  j=next((i for i,x in enumerate(v) if x),None)
  if j is None:return False
  B.append(([x/v[j] for x in v],j))
 return True
def greedy(P):
 selected=[]
 for p in sorted(P,key=sum,reverse=True):
  if independent(selected,p):selected.append(p)
  if len(selected)==7:break
 return sum(map(sum,selected))
for c in C:
 R=c['R']; U=c['U']; K=c['K']; N=c['cap'];P=[]
 for n in range(1,16):
  for x in vectors(n):
   if dot(x,R)%15==0 and not any(fits(p,x) for p in P):P.append(x)
 assert len(P)==c['pcount'], (c['index'],len(P),c['pcount'])
 assert all(dot(p,u)>=K for p in P for u in U)
 pure=[p for p in P if sum(p)==15];ordinary=[p for p in P if sum(p)<15]
 assert len(pure)==4
 runs=[greedy(ordinary+([p] if p else [])) for p in [None,*pure]]
 assert max(runs)==N+1,(c['index'],runs,N)
 # Independent direct predecessor replay at all lengths through 14.
 small=0
 for n in range(1,15):
  for x in vectors(n):
   if dot(x,R)%15:continue
   y=[dot(u,x) for u in U];z=min(y)//K
   assert any(fits(p,x) and all(dot(u,p)<=a-K*(z-1) for u,a in zip(U,y)) for p in P), (c['index'],x)
   small+=1
 # Independent generating-function census.
 a=[[0]*15 for _ in range(N+1)];a[0][0]=1
 for r in R:
  b=[v[:] for v in a]
  for n in range(1,N+1):
   for s in range(15):b[n][s]+=b[n-1][(s-r)%15]
  a=b
 total=sum(row[0] for row in a[1:])
 assert total==c['count'],(c['index'],total,c['count'])
 print(c['index'],R,len(P),len(U),K,N,runs,total,'direct<=14',small,flush=True)
print('TOTAL',sum(c['count'] for c in C), 'orbits',len(orbits), 'maximal supports',len(A), 'max cap',max(c['cap'] for c in C))
```

Catalogue (source blobs, exact dual rows and counts):

```json
[{"index":1,"R":[1,2,3,4,5,6,7],"K":30,"U":[[6,12,18,14,10,6,12],[2,4,6,8,10,12,14],[26,22,18,14,10,6,2],[16,2,18,4,20,6,22],[8,16,24,2,10,18,26],[6,12,18,9,15,6,12],[18,6,14,12,10,18,6],[18,6,9,12,15,18,6],[22,14,6,13,20,12,4],[11,7,18,14,10,6,17]],"count":992468766,"cap":92,"pcount":197,"paper":"mod15-first-support-floor-equality.md","blob_sha":"0df6ce6cf4f9bf5284aa41b89707c8edb6768517"},{"index":2,"R":[1,2,3,4,5,6,8],"K":30,"U":[[2,4,6,8,10,12,16],[16,2,18,4,20,6,8],[8,16,24,2,10,18,4],[6,12,18,14,10,6,18],[4,8,12,16,20,24,2],[8,16,9,17,10,18,4],[12,14,6,18,10,12,6],[16,12,18,14,10,6,8],[12,9,6,18,15,12,6],[6,12,18,9,15,6,18],[11,7,18,14,10,6,13],[14,13,12,11,10,9,7]],"count":1067170788,"cap":93,"pcount":245,"paper":"mod15-second-support-floor-equality.md","blob_sha":"140e55c2c22face61ed3578c1d21c7b1b1eda3e0"},{"index":3,"R":[1,2,3,4,5,7,9],"K":90,"U":[[78,66,54,42,30,6,72],[6,12,18,24,30,42,54],[42,24,36,48,30,24,18],[66,42,18,39,60,12,54],[54,18,42,36,30,18,36],[24,48,72,6,30,78,36],[42,54,36,18,30,54,18],[48,6,54,12,60,66,72],[12,24,36,48,60,39,18],[54,18,27,36,45,18,36],[42,39,36,33,30,24,18],[27,54,36,18,45,54,18],[22,44,36,28,50,34,18]],"count":794612831,"cap":89,"pcount":176,"paper":"mod15-third-support-floor-equality.md","blob_sha":"e268f3823d79f562b435170849e0a3027a463846"},{"index":4,"R":[1,2,3,4,5,8,9],"K":90,"U":[[24,48,27,51,30,12,36],[6,12,18,24,30,48,54],[12,24,36,48,60,6,18],[36,42,18,54,30,18,54],[24,48,72,6,30,12,36],[42,54,36,18,30,36,18],[48,6,54,12,60,24,72],[42,24,36,48,30,36,18],[36,27,18,54,45,18,54],[42,39,36,33,30,21,18],[27,54,36,18,45,36,18]],"count":1067170788,"cap":93,"pcount":246,"paper":"mod15-fourth-support-floor-equality.md","blob_sha":"3d9f8f4e1861614b10a141ccc1752d930e0a8112"},{"index":5,"R":[1,2,3,4,6,7,10],"K":180,"U":[[156,132,108,84,36,12,120],[36,72,108,54,36,72,90],[132,84,36,78,72,24,60],[108,36,84,72,108,36,60],[96,12,108,24,36,132,60],[60,84,36,60,72,60,60],[12,24,36,48,72,84,120],[24,48,72,96,54,78,60],[48,96,144,12,108,156,120],[36,72,108,84,36,72,60],[72,84,36,48,72,84,60],[108,36,54,72,108,36,90],[60,84,108,60,36,60,60],[42,84,36,78,72,70,60],[60,30,90,60,90,60,60],[96,102,108,70,36,42,60],[60,60,60,60,60,60,60],[42,180,36,180,72,69,60],[180,180,180,69,36,42,60],[42,84,36,78,72,69,60],[96,102,108,69,36,42,60]],"count":992466584,"cap":92,"pcount":195,"paper":"mod15-fifth-support-floor-equality.md","blob_sha":"5afb889cee947e8b855f8c36187162978e6dedda"},{"index":6,"R":[1,2,3,4,7,9,10],"K":180,"U":[[84,48,72,96,48,36,60],[108,36,54,72,36,72,90],[24,48,72,96,78,36,60],[132,84,36,78,24,108,60],[96,102,108,24,132,54,60],[60,84,72,60,60,36,60],[12,24,36,48,84,108,120],[96,12,108,24,132,144,60],[156,132,108,84,12,144,120],[72,84,36,48,84,108,60],[54,108,72,36,108,36,90],[48,96,144,12,156,72,120],[42,84,36,78,69,108,60],[84,78,72,66,48,36,60],[84,108,72,36,108,36,60],[108,36,84,72,36,72,60],[60,30,90,60,60,90,60],[44,88,72,56,68,36,80],[78,66,54,42,96,72,60],[96,57,63,69,42,54,60],[60,84,36,60,60,108,60],[60,60,60,60,60,60,60]],"count":794610847,"cap":89,"pcount":170,"paper":"mod15-sixth-support-floor-equality.md","blob_sha":"c4beba208fc1834dce727881b4ead0891e9db394"},{"index":7,"R":[1,2,3,5,6,7,11],"K":180,"U":[[156,132,108,60,36,12,96],[36,72,108,60,36,72,36],[132,84,36,120,72,24,12],[108,36,84,60,108,36,108],[84,78,72,60,54,48,24],[12,24,36,60,72,84,132],[102,69,36,60,72,84,42],[108,36,54,90,108,36,108],[66,42,108,60,36,102,96],[96,12,108,120,36,132,156],[120,60,90,60,90,30,60]],"count":992468583,"cap":92,"pcount":188,"paper":"mod15-seventh-support-floor-equality.md","blob_sha":"6770256e6b092524f63b1afff63d695b3c912ccd"},{"index":8,"R":[1,2,3,5,6,8,11],"K":180,"U":[[72,54,36,90,72,36,72],[36,72,108,60,36,108,36],[72,84,36,60,72,36,72],[24,48,72,120,144,12,84],[96,72,108,60,36,48,66],[84,78,72,60,54,132,24],[12,24,36,60,72,96,132],[84,60,36,60,72,60,60],[96,12,108,120,36,48,156],[96,57,108,75,36,48,66],[132,84,36,120,72,156,12],[48,96,54,60,108,24,78],[102,69,36,60,72,96,42],[84,60,108,60,36,60,60],[66,42,108,60,36,78,96],[30,60,90,60,90,60,60],[60,60,60,60,60,60,60]],"count":992466458,"cap":92,"pcount":184,"paper":"mod15-eighth-support-floor-equality.md","blob_sha":"743defe88a0a2a9351b3683c278d538c11b44d19"},{"index":9,"R":[1,2,3,5,7,9,11],"K":180,"U":[[84,78,72,60,48,36,24],[108,36,54,90,36,72,108],[132,84,36,120,24,108,12],[84,48,72,60,48,36,84],[12,24,36,60,84,108,132],[24,48,72,120,78,36,84],[156,132,108,60,12,144,96],[36,72,108,60,72,84,36],[36,72,108,90,72,54,36],[102,69,36,60,84,108,42],[108,36,84,60,36,72,108],[120,60,90,60,30,90,60],[96,12,108,120,132,144,156]],"count":682391255,"cap":87,"pcount":172,"paper":"mod15-ninth-support-floor-equality.md","blob_sha":"1ed81023aeafb3220854308dca29a069ea430207"},{"index":10,"R":[1,2,3,6,8,10,11],"K":300,"U":[[20,40,60,120,160,200,220],[40,80,120,90,170,100,140],[40,80,120,240,20,100,140],[60,120,180,60,180,100,60],[70,140,60,120,110,100,170],[100,100,100,100,100,100,100],[120,90,60,120,60,150,120],[120,140,60,120,60,100,120],[136,92,108,96,68,100,116],[160,20,180,60,80,100,260],[160,95,180,60,80,100,110],[220,140,60,120,260,100,20]],"count":992468640,"cap":92,"pcount":187,"paper":"mod15-tenth-support-floor-equality.md","blob_sha":"29b2dd24670e24800452ec0500bcc3c6be4ee0cd"},{"index":11,"R":[1,2,4,5,7,9,12],"K":180,"U":[[12,24,48,60,84,108,144],[24,48,96,120,78,36,108],[36,72,54,90,72,54,72],[44,88,56,100,68,36,108],[48,96,12,60,156,72,36],[48,96,57,60,66,72,36],[54,108,36,90,108,36,108],[60,60,60,60,60,60,60],[66,42,84,60,57,54,72],[84,48,96,60,48,36,108],[84,78,66,60,48,36,108],[84,108,36,60,108,36,108],[96,12,24,120,132,144,72],[102,24,48,60,84,108,54],[108,36,72,60,36,72,36],[156,132,84,60,12,144,72]],"count":794612888,"cap":89,"pcount":164,"paper":"mod15-eleventh-support-floor-equality.md","blob_sha":"51b573ad91df67ce3728471271c251a52dc05c86"},{"index":12,"R":[1,2,4,7,9,10,12],"K":180,"U":[[12,24,48,84,108,120,144],[24,48,96,78,36,60,108],[36,72,54,72,54,90,72],[44,88,56,68,36,80,108],[48,96,12,156,72,120,36],[48,96,57,66,72,75,36],[48,96,72,66,72,60,36],[54,108,36,108,36,90,108],[60,30,60,60,90,60,90],[60,60,60,60,60,60,60],[60,84,60,60,36,60,108],[60,84,60,60,72,60,36],[78,66,42,96,72,60,36],[84,48,96,48,36,60,108],[84,78,66,48,36,60,108],[84,108,36,108,36,60,108],[96,12,24,132,144,60,72],[96,102,24,132,54,60,72],[108,36,72,36,72,60,36],[132,84,78,24,108,60,54],[156,132,84,12,144,120,72]],"count":794610904,"cap":89,"pcount":159,"paper":"mod15-twelfth-support-floor-equality.md","blob_sha":"84fd535041e16946944e009cff8661f764a16ab6"},{"index":13,"R":[1,2,5,6,7,11,12],"K":30,"U":[[2,4,10,12,14,22,24],[6,12,10,6,12,6,12],[8,16,10,18,11,13,6],[8,16,10,18,16,8,6],[11,7,10,6,17,16,12],[13,11,10,18,16,8,6],[14,13,10,9,8,4,18],[16,2,20,6,22,26,12],[17,4,10,12,14,22,9],[18,6,10,18,6,18,6],[20,10,10,15,5,10,15],[22,14,20,12,4,2,24],[26,22,10,6,2,16,12]],"count":794613116,"cap":89,"pcount":154,"paper":"mod15-thirteenth-support-floor-equality.md","blob_sha":"94297c16910305edaa40db415583ba111f1c278b"},{"index":14,"R":[1,2,5,7,9,11,12],"K":60,"U":[[4,8,20,28,36,44,48],[8,16,40,26,12,28,36],[12,24,20,24,28,12,24],[12,24,30,24,18,12,24],[16,32,20,22,24,26,12],[16,32,20,32,24,16,12],[19,23,20,28,21,14,18],[20,20,20,20,20,20,20],[22,14,20,19,18,32,24],[26,22,20,32,24,16,12],[28,16,20,16,12,28,36],[28,26,20,16,12,8,36],[32,4,40,44,48,52,24],[34,8,20,28,36,44,18],[36,12,20,12,24,36,12],[40,20,20,10,30,20,30],[44,28,40,8,36,4,48],[52,44,20,4,48,32,24]],"count":539599403,"cap":84,"pcount":142,"paper":"mod15-fourteenth-support-floor-equality.md","blob_sha":"f3135a3b889b7369cdf55a2eeb049397a1d8bb74"},{"index":15,"R":[1,3,4,5,6,7,13],"K":900,"U":[[60,180,240,300,360,420,780],[180,540,270,450,180,360,540],[180,540,420,300,180,360,540],[240,720,60,300,540,780,420],[270,360,180,450,270,540,360],[280,540,220,500,180,460,340],[285,180,240,300,360,420,330],[300,180,300,420,360,300,300],[300,300,300,300,300,300,300],[300,540,300,420,180,300,300],[330,540,420,300,180,285,240],[348,324,492,300,288,276,204],[360,180,540,300,360,420,180],[360,180,540,450,360,270,180],[420,360,780,300,720,240,60],[460,180,340,500,360,220,280],[480,540,120,600,180,660,390],[660,180,390,600,360,120,480],[780,540,420,300,180,60,240]],"count":682392154,"cap":87,"pcount":144,"paper":"mod15-fifteenth-support-floor-equality.md","blob_sha":"81010544f054826c359a36abb88271c2a5cc3b96"},{"index":16,"R":[1,3,4,6,7,10,13],"K":180,"U":[[12,36,48,72,84,120,156],[24,72,96,54,78,60,132],[36,108,54,36,72,90,108],[36,108,84,36,72,60,108],[42,36,78,72,69,60,96],[48,144,12,108,156,120,84],[54,72,36,54,108,90,72],[56,108,44,36,92,80,68],[57,36,48,72,84,75,66],[60,36,60,72,60,60,60],[60,108,60,36,60,60,60],[66,108,84,36,57,75,48],[66,108,84,36,72,60,48],[72,36,48,72,84,60,66],[72,36,108,72,54,90,36],[72,36,108,72,84,60,36],[78,54,132,108,96,60,24],[84,72,156,144,48,120,12],[92,36,68,72,44,80,56],[96,108,24,36,132,60,78],[96,108,69,36,42,60,78],[132,36,78,72,24,60,96],[156,108,84,36,12,120,48]],"count":498037502,"cap":83,"pcount":138,"paper":"mod15-sixteenth-support-floor-equality.md","blob_sha":"030a12dd8eac92d8a6cc1e9bb8d745b274cc3099"}]
```

Expected audit output:

```text
1 [1, 2, 3, 4, 5, 6, 7] 197 10 30 92 [91, 93, 93, 93, 93] 992468766 direct<=14 7751
2 [1, 2, 3, 4, 5, 6, 8] 245 12 30 93 [93, 94, 94, 94, 94] 1067170788 direct<=14 7751
3 [1, 2, 3, 4, 5, 7, 9] 176 13 90 89 [86, 90, 88, 88, 88] 794612831 direct<=14 7751
4 [1, 2, 3, 4, 5, 8, 9] 246 11 90 93 [93, 94, 94, 94, 94] 1067170788 direct<=14 7751
5 [1, 2, 3, 4, 6, 7, 10] 195 21 180 92 [91, 93, 93, 93, 93] 992466584 direct<=14 7737
6 [1, 2, 3, 4, 7, 9, 10] 170 22 180 89 [84, 90, 86, 86, 86] 794610847 direct<=14 7737
7 [1, 2, 3, 5, 6, 7, 11] 188 11 180 92 [91, 93, 93, 93, 93] 992468583 direct<=14 7753
8 [1, 2, 3, 5, 6, 8, 11] 184 17 180 92 [91, 93, 93, 93, 93] 992466458 direct<=14 7737
9 [1, 2, 3, 5, 7, 9, 11] 172 13 180 87 [86, 88, 88, 88, 88] 682391255 direct<=14 7751
10 [1, 2, 3, 6, 8, 10, 11] 187 12 300 92 [91, 93, 93, 93, 93] 992468640 direct<=14 7751
11 [1, 2, 4, 5, 7, 9, 12] 164 16 180 89 [86, 90, 88, 88, 88] 794612888 direct<=14 7753
12 [1, 2, 4, 7, 9, 10, 12] 159 21 180 89 [85, 90, 87, 87, 87] 794610904 direct<=14 7739
13 [1, 2, 5, 6, 7, 11, 12] 154 13 30 89 [88, 90, 90, 90, 90] 794613116 direct<=14 7761
14 [1, 2, 5, 7, 9, 11, 12] 142 18 60 84 [83, 85, 85, 85, 85] 539599403 direct<=14 7751
15 [1, 3, 4, 5, 6, 7, 13] 144 19 900 87 [85, 88, 88, 88, 88] 682392154 direct<=14 7737
16 [1, 3, 4, 6, 7, 10, 13] 138 23 180 83 [81, 84, 84, 84, 84] 498037502 direct<=14 7646
TOTAL 13472161507 orbits 16 maximal supports 128 max cap 93
```

For the computational proof property, independently rerun the embedded exact predecessor verifiers in the sixteen source manuscripts. The synthesis audit checks the exhaustive support reduction, primitive/dual/rank certificates, small direct predecessor tests, and full count census. It does not claim that these checks alone replace the individual full finite proofs.