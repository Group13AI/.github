# Group 13 Mathematical Research Collection — Volume I Supplement XXII

**December 24, 2026 · Group 13 collective research credit · Three additional working papers.**

Scoped exact sparse relation and carry-profile results; carry covers do not assert matrix realization, no global optimum claim.

## Source manifest

1. [five-slack-carry-profile-classification.md](https://github.com/Group13AI/.github/blob/5b54d360a9f95c18c705da75f8f8d42a8d1c02ff/papers/five-slack-carry-profile-classification.md) · Git blob `2c799e4b6f74ae7a32687c8890b1e00ec7fefaf8`
2. [five-slack-inherited-profile-obstruction.md](https://github.com/Group13AI/.github/blob/2dc354ac2cdb419525c4b6dc358e6b58adae82c4/papers/five-slack-inherited-profile-obstruction.md) · Git blob `6cfc349de903ccaf22dfaf1dce16e83ecf6c2879`
3. [generic-slack-five-functional-obstruction.md](https://github.com/Group13AI/.github/blob/40bd93967312bb92f12460e8b5a4de1b04fb1a95/papers/generic-slack-five-functional-obstruction.md) · Git blob `6e9a3138fe9311ebf0eae1fb330043d35f02da52`

---

## Source five-slack-carry-profile-classification.md

# Complete slack-five carry-cover classification

**Group 13 mathematical research grid — necessary profile theorem.** Let D=d+5=s+3≥7, s=D−3, f_i=1−h_i/D strictly fractional least denominator D, sum f≥d=s−2. Established carry-cover necessity: sets `B_h={t=1,…,D−2:th modD>D−h}` must cover interior. Lower H=Σh levels 2D−5,…,2D−1 are the previous zero through four-slack carry classifications (with current ordinary count restriction). At top H=2D the complete list is:

- complementary unit pair a,D−a plus any partition of five extra units: extras `{6}`, `{2,5}`, `{3,4}`, `{2,2,4}`, `{2,3,3}`, `{2,2,2,3}`, `{2,2,2,2,2}`;
- four additional parametric families `{4,4,D−2}` (D odd), `{2,2,6,D−3}` (gcd(D,3)=1), `{2,8,D−4}` (D odd), `{10,D−5}` (gcd(D,5)=1), with all entries <D and fitting support;
- nineteen isolated profiles (nonordinary lists):

|D|profiles|
|---|---|
|10|(7,8)|
|11|(2,2,2,2,5,7); (2,2,3,5,7)|
|13|(2,2,2,2,3,5,7); (2,2,3,3,5,7); (2,2,7,9); (2,3,4,5,7)|
|17|(2,2,3,7,11); (2,2,5,7,9); (2,2,7,13); (2,3,8,11); (4,5,6,9)|
|19|(2,2,2,2,3,5,13); (2,2,3,3,5,13); (2,2,3,4,7,10); (2,3,4,5,13); (3,3,4,7,10)|
|23|(2,2,3,7,17)|
|29|(2,2,3,7,23)|

Fill ordinary ones to support s. These carry covers are necessary/sufficient for carry coverage alone, not primitive relation realization or cyclic quotient, and no live/private target statement.

## 1. Large unit and five-spill bound

Cardinality `|B_h|=h−gcd(h,D)`. With G=Σ(gcd(h,D)−1), overlap excess H−2D+5−G≥0; top G≤5 and total excess above ones D+3. At D≥37 time1 gives some b>D/2. Three such roles overrun total excess. Two large roles odd D=2m+1 consume≥D−1 excess, remaining≤4 so each ≤m+5; even D=2m consume≥D, remainder≤3 giving each≤m+4. Neither can exceed2D/3 at D≥37 and other roles≤5, so time2 uncovered. Hence unique b. If nonunit prime factor p in{2,3,5} because gcd≤6. If p2, time D/2 requires another large odd role; impossible. For p3/5, times kD/p covered by ≤p−1 selected other roles whose total h>(p−1)D/p (each covers strictly fewer than p h/D such times). Add b−1 and subtract other count≤p−1, total excess >`D(1/2+(p−1)/p)−p>D+3` for D≥37, contradiction. Thus b unit. Set a=D−b; B_a/B_b partition interior. Shift r=(t+1)a modD, B_a becomes interval I=(0,a), small roles remaining excess a+4 and total ≤5 spill occurrences outside I.

Previously established unit spill bounds for1,2,3,4 spills are h≤4,9,13,17 respectively. For five spills and unit h, shifted progression r_k=k c modD for k1..h−1, c=a h^(-1), with reflection r_(h−k)=a−r_k modD. If c∈I, outside blocks each wrap once when returning from preceding inside point to following inside point. If q blocks, h c=qD+a and shortest block j≤floor(5/q) requires `(j+1)c>D−a`. Hence `h<(j+1)(qD+a)/(D−a)<(j+1)(2q+1)≤22` for q1..5, so h≤21. If c outside I, first and last spill. If no consecutive inside, at most four inside points and h≤10. Otherwise c=D−δ,δ<a; initial outside run L≤2 by reflection and total five spills. Its entry `(L+1)δ` lies below D (if >D then wrap residue >D/2 outside), so δ>(D−a)/(L+1)≥(D−a)/3. Inside runs length≤3, at most four runs; h≤18. Thus unit h≤21. For nonunit gcd g≤6, periodic g-point orbits each spill at least floor(g/2), so h≤g+g·5/floor(g/2)≤18, inside points≤2 times spills.

If no h=a remains, contained unit sets are proper divisors of a by established containment lemma, hence none covers any residue coprime to a; wholly contained nonunit sets empty by periodic orbit width. All φ(a) coprime residues supplied by spilling sets. Unit sets with 1..5 spills have at most2,6,9,12,15 inside positions; nonunit at most twice spills, so φ(a)≤15. Prime exponent product with 2,3,5,7,11,13 lists same 26 possible a as slack-four (max42); exact independent source checks. Thus a≤42.

## 2. All D>840 symbolically

If a=1 or h=a appears, remaining excess partition gives seven obvious pair families. Otherwise residue1 lies in spilling h≤21, unit or not; shifted membership gives `h≡k a modD` for k1..h−1≤20. For D>840 both terms smaller than D, hence h=ka. Since h≠a, h≥2a but h≤a+5 implies a≤5. At a2, h4 or6: budget a+4=6, h4 leaves excess3 (another h4 or partitions containing h2); h6 leaves excess1 requiring h2. At a3 h6 leaves excess2 (two h2 or h3 itself, the latter excluded); a4 h8 leaves excess1 (h2); a5 h10 uses all. Thus four additional families exactly. Whenever h=ka<D, B_h contains B_a, so listed parametric family genuinely covers; complementary families cover directly.

## 3. Exact finite scan, independent replay

D7…36 exhaustive sorted integer partitions of excess D+3; all h<D and at most D−3 nonordinary roles; direct carry masks. 1,412 top profiles, nineteen isolated exceptions exactly table above. D37…840 use proved unique unit b and a≤42, no h=a. Enumerate remaining excess a+4 with h≤D/2, total spill≤5 and full B_a cover. Primary exact DFS visited30,184,403 states, found1,983 reduced profiles, all four parametric families counts402,536,402,643. Independent shifted-coordinates mask and descending multiplicity recursion with suffix union prune visited24,002 states and independently matched all tiny profiles, nineteen isolated lists, reduced family counts and no new exceptions. Thus complete carry-profile classification across all D≥7.

## Appendix: exact independent source and receipts

### `classify.py`

```python
import math,itertools,functools,json,collections
@functools.lru_cache(None)
def parts(n,lo=1):
 if n==0:return ((),)
 return tuple((j,)+p for j in range(lo,n+1) for p in parts(n-j,j))
def masks(D):return [sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(D)]
A=[a for a in range(1,43) if sum(math.gcd(a,k)==1 for k in range(1,a+1))<=15];print('A',A,flush=True)
S=collections.Counter();tiny=[];exceptions=[];families=collections.Counter()
def expected(D):
 W=set()
 for a in range(1,D//2+1):
  if math.gcd(a,D)>1:continue
  for p in ((6,),(2,5),(3,4),(2,2,4),(2,3,3),(2,2,2,3),(2,2,2,2,2)):
   h=tuple(sorted(x for x in (a,D-a,*p) if x>1))
   if len(h)<=D-3 and max(h)<D:W.add(h)
 for a,ps in ((2,((4,4),)),(3,((6,2,2),)),(4,((8,2),)),(5,((10,),))):
  if math.gcd(a,D)>1 or a>=D/2:continue
  for p in ps:
   h=tuple(sorted((D-a,*p)))
   if len(h)<=D-3 and max(h)<D:W.add(h)
 return W
for D in range(7,37):
 M=masks(D);T=(1<<(D-1))-2;found=set()
 for p in parts(D+3):
  h=tuple(w+1 for w in p)
  if len(h)>D-3 or max(h)>=D:continue
  z=0
  for v in h:z|=M[v]
  if z==T:found.add(h)
 e=expected(D);assert e<=found,(D,e-found)
 for p in sorted(found-e):tiny.append([D,p])
 S['tiny_profiles']+=len(found)
print('tiny',tiny,flush=True)
for D in range(37,841):
 M=masks(D);T=(1<<(D-1))-2;e=expected(D)
 for a in A:
  if a<2 or a>=D/2 or math.gcd(a,D)>1:continue
  b=D-a;C=[(h,h-1,(M[h]&~M[a]).bit_count(),M[h]&M[a]) for h in range(2,min(D//2,a+5)+1) if h!=a and (M[h]&~M[a]).bit_count()<=5]
  def rec(i,rem,spill,cover,hs):
   S['nodes']+=1
   if rem==0:
    if cover==M[a] and len(hs)+1<=D-3:
     p=tuple(sorted((b,*hs)));S['reduced_profiles']+=1
     if p not in e:exceptions.append([D,a,p]);print('exception',exceptions[-1],flush=True)
     else:families[tuple(hs)]+=1
    return
   for j in range(i,len(C)):
    h,w,z,m=C[j]
    if w>rem:break
    if z+spill<=5:rec(j,rem-w,spill+z,cover|m,(*hs,h))
  rec(0,a+4,0,0,())
 print('D',D,'nodes',S['nodes'],flush=True) if D%50==0 else None
print(json.dumps({'totient_a':A,'stats':dict(S),'tiny_exceptions':tiny,'reduced_exceptions':exceptions,'families':{str(k):v for k,v in families.items()}},indent=2))

```

### `replay.py`

```python
import math,json,functools,collections,itertools
# Independent shifted-coordinate masks; DP enumerates multiplicities of each allowable role.
A=[]
for es in itertools.product(range(5),range(3),range(2),range(2),range(2),range(2)):
 primes=(2,3,5,7,11,13);a=math.prod(p**e for p,e in zip(primes,es));phi=math.prod((p-1)*p**(e-1) for p,e in zip(primes,es) if e)
 if phi<=15:A.append(a)
A=sorted(A);assert max(A)==42
S=collections.Counter();tiny=[];exceptions=[];fams=collections.Counter()
def expected(D):
 W=set()
 for a in range(1,D//2+1):
  if math.gcd(a,D)>1:continue
  for p in ((6,),(2,5),(3,4),(2,2,4),(2,3,3),(2,2,2,3),(2,2,2,2,2)):
   h=tuple(sorted(x for x in (a,D-a,*p) if x!=1))
   if max(h)<D and len(h)<=D-3:W.add(h)
 for a,ps in ((2,((4,4),)),(3,((6,2,2),)),(4,((8,2),)),(5,((10,),))):
  if math.gcd(a,D)>1 or a>=D/2:continue
  for p in ps:
   h=tuple(sorted((D-a,*p)))
   if max(h)<D and len(h)<=D-3:W.add(h)
 return W
for D in range(7,37):
 M=[sum(1<<q for q in range(1,D) if 0<q*h%D<h) for h in range(D)];T=(1<<D)-4;found=set()
 def dfs(h,rem,cov,hs):
  if rem==0:
   if cov==T:found.add(hs)
   return
  if h==D or len(hs)==D-3:return
  for v in range(h,min(D,rem+2)):
   dfs(v,rem-v+1,cov|M[v],hs+(v,))
 dfs(2,D+3,0,())
 e=expected(D);assert e<=found,(D,e-found)
 for p in sorted(found-e):tiny.append([D,p])
 S['tiny_profiles']+=len(found)
for D in range(37,841):
 e=expected(D)
 for a in A:
  if a<2 or a>=D/2 or math.gcd(a,D)>1:continue
  ai=pow(a,-1,D);T=(1<<a)-2;C=[]
  for h in range(2,min(D//2,a+5)+1):
   if h==a:continue
   # Evaluate each r in I directly, and use exact |B_h|=h-gcd(h,D) for spill count.
   M=sum(1<<r for r in range(1,a) if 0<(h*ai*r)%D<h);out=h-math.gcd(h,D)-M.bit_count()
   if out<=5:C.append((h,M,out))
  # Descending candidate role; choose multiplicity directly.
  C=C[::-1];suffix=[0]*(len(C)+1)
  for i in range(len(C)-1,-1,-1):suffix[i]=suffix[i+1]|C[i][1]
  def rec(i,rem,spill,cover,hs):
   S['nodes']+=1
   if rem==0:
    if cover==T and len(hs)+1<=D-3:
     p=tuple(sorted((D-a,*hs)));S['reduced_profiles']+=1
     if p not in e:exceptions.append([D,a,p])
     else:fams[tuple(sorted(hs))]+=1
    return
   if i==len(C) or (cover|suffix[i])!=T:return
   h,M,z=C[i];lim=rem//(h-1)
   if z:lim=min(lim,(5-spill)//z)
   for k in range(lim+1):rec(i+1,rem-k*(h-1),spill+k*z,cover|(M if k else 0),hs+(h,)*k)
  rec(0,a+4,0,0,())
  
print(json.dumps({'totient_a':A,'stats':dict(S),'tiny_exceptions':tiny,'reduced_exceptions':exceptions,'families':{str(k):v for k,v in fams.items()}},indent=2))

```

### `classify_log.txt`

```text
A [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 20, 21, 22, 24, 26, 28, 30, 36, 42]
tiny [[10, (7, 8)], [11, (2, 2, 2, 2, 5, 7)], [11, (2, 2, 3, 5, 7)], [13, (2, 2, 2, 2, 3, 5, 7)], [13, (2, 2, 3, 3, 5, 7)], [13, (2, 2, 7, 9)], [13, (2, 3, 4, 5, 7)], [17, (2, 2, 3, 7, 11)], [17, (2, 2, 5, 7, 9)], [17, (2, 2, 7, 13)], [17, (2, 3, 8, 11)], [17, (4, 5, 6, 9)], [19, (2, 2, 2, 2, 3, 5, 13)], [19, (2, 2, 3, 3, 5, 13)], [19, (2, 2, 3, 4, 7, 10)], [19, (2, 3, 4, 5, 13)], [19, (3, 3, 4, 7, 10)], [23, (2, 2, 3, 7, 17)], [29, (2, 2, 3, 7, 23)]]
D 50 nodes 77870
D 100 nodes 1634937
D 150 nodes 3806873
D 200 nodes 5711513
D 250 nodes 7619530
D 300 nodes 9569359
D 350 nodes 11503709
D 400 nodes 13364673
D 450 nodes 15281459
D 500 nodes 17211583
D 550 nodes 19118241
D 600 nodes 20996782
D 650 nodes 22955724
D 700 nodes 24814090
D 750 nodes 26780779
D 800 nodes 28709584
{
  "totient_a": [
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
    11,
    12,
    13,
    14,
    15,
    16,
    18,
    20,
    21,
    22,
    24,
    26,
    28,
    30,
    36,
    42
  ],
  "stats": {
    "tiny_profiles": 1412,
    "nodes": 30184403,
    "reduced_profiles": 1983
  },
  "tiny_exceptions": [
    [
      10,
      [
        7,
        8
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        2,
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        2,
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        2,
        3,
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        2,
        7,
        9
      ]
    ],
    [
      13,
      [
        2,
        3,
        4,
        5,
        7
      ]
    ],
    [
      17,
      [
        2,
        2,
        3,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        2,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        4,
        5,
        6,
        9
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        2,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        3,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        3,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        3,
        3,
        4,
        7,
        10
      ]
    ],
    [
      23,
      [
        2,
        2,
        3,
        7,
        17
      ]
    ],
    [
      29,
      [
        2,
        2,
        3,
        7,
        23
      ]
    ]
  ],
  "reduced_exceptions": [],
  "families": {
    "(4, 4)": 402,
    "(2, 2, 6)": 536,
    "(2, 8)": 402,
    "(10,)": 643
  }
}

```

### `replay_log.txt`

```text
{
  "totient_a": [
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
    11,
    12,
    13,
    14,
    15,
    16,
    18,
    20,
    21,
    22,
    24,
    26,
    28,
    30,
    36,
    42
  ],
  "stats": {
    "tiny_profiles": 1412,
    "nodes": 24002,
    "reduced_profiles": 1983
  },
  "tiny_exceptions": [
    [
      10,
      [
        7,
        8
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        2,
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        2,
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        2,
        3,
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        2,
        7,
        9
      ]
    ],
    [
      13,
      [
        2,
        3,
        4,
        5,
        7
      ]
    ],
    [
      17,
      [
        2,
        2,
        3,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        2,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        4,
        5,
        6,
        9
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        2,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        3,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        3,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        3,
        3,
        4,
        7,
        10
      ]
    ],
    [
      23,
      [
        2,
        2,
        3,
        7,
        17
      ]
    ],
    [
      29,
      [
        2,
        2,
        3,
        7,
        23
      ]
    ]
  ],
  "reduced_exceptions": [],
  "families": {
    "(4, 4)": 402,
    "(2, 2, 6)": 536,
    "(2, 8)": 402,
    "(10,)": 643
  }
}

```


---

## Source five-slack-inherited-profile-obstruction.md

# Slack-five inherited carry levels: exact weighted obstruction by degree-two reference bridge

**Group 13 mathematical research grid.** Scope D=d+5=s+3, s=D−3, H=Σh<2D, primitive balanced integral residual, augmented cyclic quotient, positive dual, integer nonnegative relation atom columns supported on at most two rows. All five inherited H levels 2D−5,…,2D−1 excluded from strict improvement over earlier sparse reference. New top H2D profiles remain separate, no arbitrary support or private target claim.

## 1. Ordinary-run extension survives at d+5

Same D prior slack-four support D−2 has one more ordinary h1. Local matching/row/cut/primitive quotient hypotheses independent of ordinary count. For inherited conventional profile families whose prior arithmetic comparison reduces to one/two paths or bare weak cycle plus path remainder, insert one O adjacent existing O on a path, multiplying product exactly Q=2D−1 (no feasibility claim). For D≥10, support≥7 and previous top has ≤6 nonordinary roles, so at least one O. All inherited previous top/high arithmetic families covered except prior tiny matched graph cases at D8/9 handled below. For unmatched tiny previous branches, no larger denominator count transfer required as D7 support4 case covered by earlier LP and D8/9 profiles automatic matching by prior support-independent matching proofs.

Let r=d=D−5≥3. Reference R(D,d) as prior. Old R≥`D(r+1)(r+2)^3(2r+1)^(r−2)`, new≤parameter1 `D r(r+1)^2(2r−1)^(r−2)`. Hence old/(Q new)≥`(r+2)^3/[r(r+1)(2r+9)]·[(2r+1)/(2r−1)]^(r−2)`. Degree-two binomial numerator-minus-denominator polynomial after clearing denominators and substituting r=4+t is `2t^5+40t^4+319t³+1187t²+1867t+836>0` for t≥0. For r3 D8 direct optimized R_old39200,R_new1920,Q15 gives49/36>1. Therefore ordinary-run transfer proves all inherited upper arithmetic levels H=2D−1,2D−2,2D−3 at D≥10, including previous marked tiny arithmetic, without repeating large motif searches. These are necessary comparison bounds, not global optimum claims.

## 2. Lowest two levels and hard cyclic comparisons

Complementary pair and extra2 inherited structural bounds from HIGH and previous lower-H theorems apply with reduced O count. Normalized motif constants after earlier signed correction at least1/4; denominator prefactor `(1−5/D)(1−4/D)^2` smaller still, so pays previous parity/cycle correction. Ordinary scaled motif exponents unchanged. Common exponential factor `[1+10/(2D−11)]^(D−7)` at D21 degree-two monotone binomial >4. Thus D≥21 excluded, including hard mixed even cycles and odd compressed cycle comparisons. Exact finite D10…21 path DP24 cases min26.69765684; six each odd a1 and double2 signatures min34.07963937 and28.12922615; even mixed prefix/tail recurrence through D100 (514 unit profiles,421,928 mixed states, two direct small controls) min39.18778870. All exact comparisons strict, no failures.

## 3. Tiny D8/9 exact inherited graph gate

D8 support5, D9 support6, enumerate all inherited carry partitions (H below top) independent of prior path reductions. D8 counts2,2,4,7,10 across five levels; D9 3,3,7,9,17; total64. Prior profile matching certificates apply independent of reduced ordinary count (no D7 unmatched high cases). Choose p2 at D8 or p3 at D9; exponent of D exceeds every h exponent, so leaf diagonals vanish modp and each component has nonzero kernel after dividing by minimal component h p-exponent. Thus rank budget max(1,leaf count) sum≤2. Exact canonical rooted/cyclic topology and row strict/congruence plus safe inverse strong bounds. Primitive 2cycle incomparable orientation implies diagonals exceed incoming weights, odd product lower, even length≥4 product times `(1−1/L)` L>1 verified. Monotone shape caps each row finitely. Continuous positive-class upper rejection and exact row enumeration, compress min diagonal per mask/cycle-weight (only for necessary absence gate, abort if any survivor), as previously proved. Independent diagonal-first and weight-first congruence enumeration match146,213 canonical graph/profile combinations,1,800 below coarse bound,37 continuous-gate rejected,1,763 exact compressed shape choices, zero positive class survivor. Thus all 64 tiny profiles excluded. D7 support4 by earlier exact LP certificate. This completes inherited five lower levels, leaving new top slack-five families only.

## Appendix: exact sources and receipts

### `math-radio-two-slack-tiny/common.py`

```python
import itertools,math
from fractions import Fraction as F
def comp(n):
 # p[j] parent of child j; root = -1
 yield tuple([-1]+list(range(n-1))),1
 # rooted Y: trunk length r, arms x,y
 for r in range(1,n-1):
  for x in range(1,n-r):
   y=n-r-x
   p=[-1]+list(range(r-1))+[r-1]+list(range(r,r+x-1))+[r-1]+list(range(r+x,n-1));assert len(p)==n
   yield tuple(p),2
 # cyclic shapes
 for c in range(2,n+1):
  base=[(i+1)%c for i in range(c)];z=n-c
  if not z:yield tuple(base),1;continue
  yield tuple(base+[0]+list(range(c,n-1))),1
  for x in range(1,z):
   y=z-x
   for j in range(c):
    p=base+[0]+list(range(c,c+x-1))+[j]+list(range(c+x,n-1));assert len(p)==n
    yield tuple(p),2
  for r in range(1,z-1):
   for x in range(1,z-r):
    y=z-r-x
    p=base+[0]+list(range(c,c+r-1))+[c+r-1]+list(range(c+r,c+r+x-1))+[c+r-1]+list(range(c+r+x,n-1));assert len(p)==n
    yield tuple(p),2

def graphs(n):
 for p,b in comp(n):yield p
 for n1 in range(1,n):
  for p1,b1 in comp(n1):
   if b1!=1:continue
   for p2,b2 in comp(n-n1):
    if b2!=1:continue
    yield p1+tuple(x+n1 if x>=0 else -1 for x in p2)

def shapes(n):
 yield tuple([-1]+list(range(n-1)))
 for i in range(1,n):yield tuple([-1]+list(range(i-1))+[-1]+list(range(i,n-1)))
 for r in range(1,n-1):
  for u in range(1,n-r):yield tuple([-1]+list(range(r-1))+[r-1]+list(range(r,r+u-1))+[r-1]+list(range(r+u,n-1)))

def canon(p,h=None):
 ch=[[] for _ in p]
 for i,j in enumerate(p):
  if j>=0:ch[j].append(i)
 seen=set();cyc=[]
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in cur and j not in seen:cur.append(j);j=p[j]
  if j in cur:cyc.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 cset={j for c in cyc for j in c}
 def tree(i):return ('' if h is None else h[i])+'('+''.join(sorted(tree(j) for j in ch[i] if j not in cset))+')'
 out=['R'+tree(i) for i,j in enumerate(p) if j<0]
 for c in cyc:
  z=tuple(tree(i) for i in c);out.append('C'+min(''.join(z[j:]+z[:j]) for j in range(len(z))))
 return tuple(sorted(out))

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def box(D,A,x,h):
 n=len(h);m=[[F(A[i][j]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
 for i in range(n):
  k=next(j for j in range(i,n) if m[j][i]);m[i],m[k]=m[k],m[i];p=m[i][i];m[i]=[v/p for v in m[i]]
  for j in range(n):
   if i!=j:
    q=m[j][i];m[j]=[a-q*b for a,b in zip(m[j],m[i])]
 inv=[row[n:] for row in m];lo=[];hi=[]
 for i in range(n):
  a=sum(min(0,inv[i][j]*x[j]*D) for j in range(n));b=sum(max(0,inv[i][j]*x[j]*D) for j in range(n));lo.append(math.ceil(a));hi.append(math.floor(b))
 for j in range(D):
  ranges=[range(lo[i]+((-j*h[i]-lo[i])%D),hi[i]+1,D) for i in range(n)];count=0
  for lam in itertools.product(*ranges):
   if all(0<=sum(A[i][k]*lam[k] for k in range(n))<=D*x[i] for i in range(n)):
    count+=1
    if j not in (0,1) or count>1:return False,j,lam
  if count!=1 and j in (0,1):raise AssertionError((D,j,count))
 return True,None,None

```

### `math-radio-high-odd-double-compress/probe.py`

```python
import itertools,math
from fractions import Fraction as F

def comp(n):
 # p[j] parent of child j; root = -1
 yield tuple([-1]+list(range(n-1))),1
 # rooted Y: trunk length r, arms x,y
 for r in range(1,n-1):
  for x in range(1,n-r):
   y=n-r-x
   p=[-1]+list(range(r-1))+[r-1]+list(range(r,r+x-1))+[r-1]+list(range(r+x,n-1));assert len(p)==n
   yield tuple(p),2
 # cyclic shapes
 for c in range(2,n+1):
  base=[(i+1)%c for i in range(c)];z=n-c
  if not z:yield tuple(base),1;continue
  yield tuple(base+[0]+list(range(c,n-1))),1
  for x in range(1,z):
   y=z-x
   for j in range(c):
    p=base+[0]+list(range(c,c+x-1))+[j]+list(range(c+x,n-1));assert len(p)==n
    yield tuple(p),2
  for r in range(1,z-1):
   for x in range(1,z-r):
    y=z-r-x
    p=base+[0]+list(range(c,c+r-1))+[c+r-1]+list(range(c+r,c+r+x-1))+[c+r-1]+list(range(c+r+x,n-1));assert len(p)==n
    yield tuple(p),2

def graphs(n):
 for p,b in comp(n):yield p
 for n1 in range(1,n):
  for p1,b1 in comp(n1):
   if b1!=1:continue
   for p2,b2 in comp(n-n1):
    if b2!=1:continue
    yield p1+tuple(x+n1 if x>=0 else -1 for x in p2)

def score(s,h,children):
 H={'O':s,'B':1-2*s,'E':2*s};M=F(1)
 for i,k in enumerate(h):
  child=[h[j] for j in children[i]]
  if k=='O':z=1+sum(1-H[k] for k in child)
  elif k=='B':z=1+sum(F(1,2)+s/2 if k=='O' else s for k in child)
  else:z=(F(1,2) if 'E' in child else F(1))+sum((1-H[k])/2 for k in child)
  M*=z
 return M*F(2)**(1-h.count('O'))

if __name__=='__main__':
 best=None;cnt=0;shapes=0;mins=[]
 for n in range(4,13):
  for p in set(graphs(n)):
   ch=[[] for _ in p]
   for j,i in enumerate(p):
    if i>=0:ch[i].append(j)
   shapes+=1
   for b in range(n):
    for e1,e2 in itertools.combinations([i for i in range(n) if i!=b],2):
     h=['O']*n;h[b]='B';h[e1]=h[e2]='E'
     if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
     cnt+=1
     for s in (F(0),F(1,20)):
      v=score(s,h,ch)
      if best is None or v<best:best=v;mins=[]
      if v==best and len(mins)<8:mins.append((p,h,s,v))
 print(shapes,cnt,best,float(best));print(*mins,sep='\n')

```

### `math-radio-five-slack-low/finite.py`

```python
import math,functools,json
from fractions import Fraction as F

def ref(D):
 d=D-5;return D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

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
for D in range(10,22):
 R=ref(D)
 for kind in (0,1):
  z,a=min((path(D,[a,D-a]+([2] if kind else [])+[1]*(D-5-kind),kind),a) for a in range(1,D//2+1) if math.gcd(a,D)==1)
  assert z>R,(D,kind,z,R)
  rows.append({'D':D,'kind':kind,'a':a,'minimum':z,'ref':R,'ratio':z/R})
print(json.dumps(rows,indent=2))

```

### `math-radio-five-slack-low/odd_a1.py`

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
for D in range(11,22,2):
 d=D-5;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-5:continue
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-5-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'marked':S,'cost_signatures':len(M),'fails':fails,'rows':rows},indent=2))

```

### `math-radio-five-slack-low/odd_double.py`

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
for D in range(11,22,2):
 d=D-5;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-6:continue
  # Compressed diag integer and cycle cancellation negative safe.
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-6-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'stats':dict(S),'fails':fails,'rows':rows},indent=2))

```

### `math-radio-five-slack-low/even_mixed.py`

```python
import itertools,math,functools,json,sys,time
from collections import Counter

def C(D,h,t):return D if not t else D+(-t*pow(h,-1,D))%D

def ref(d):return min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

def mixed(D,a):
 vals=tuple(sorted({1,a,D-a}));cnt=tuple((D-6 if h==1 else 0)+(h==a)+(h==D-a) for h in vals)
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
 h=[1]*(D-6)+[a,D-a];best=None;n=len(h)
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
 for D in range(10,limit+1,2):
  low=None
  for a in range(1,D//2+1):
   if math.gcd(a,D)>1:continue
   (z,k,t,pre,sign),states=mixed(D,a);S['profiles']+=1;S['mixed_states']+=states
   if D<=10:assert brute(D,a)==z;S['independent_brute']+=1
   if low is None or z<low[0]:low=(z,a,k,t,pre,sign)
  z=low[0];R=D*ref(D-5)
  assert z>R,(D,low,R)
  if closest is None or z*closest[1]<closest[0]*R:closest=(z,R,D,low)
  rows.append({'D':D,'profile':low[1],'ratio':float(z/R),'lower':z,'ref_scaled':R})
 print(json.dumps({'stats':dict(S),'closest':closest,'rows':rows},indent=2))

```

### `math-radio-five-slack-low/graph_gate.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def run(D,sp):
 d=D-5;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-3;seen=set()
 allh=sp+[1]*(N-len(sp));strong={1}
 for H in set(sp):
  if math.gcd(H,D)!=1:continue
  oth=allh[:];oth.remove(H);G={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in G.items()):strong.add(H)
 def sr(h,ks):return tuple((-k*pow(h,-1,D))%D for k in ks) if h in strong else None
 def tighten(ranges,h,ks,B):
  G=sr(h,ks)
  if G is None:return ranges
  if B<D:return None
  return [range(1,min(r.stop,(B-D-sum(v for j,v in enumerate(G) if j!=i))//G[i]+1)) for i,r in enumerate(ranges)]
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[]
  for B in range(1,limit+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   ranges=tighten(ranges,h,ks,B)
   if ranges is None:continue
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if h in strong and B<D+sum(w*v for w,v in zip(W,sr(h,ks))):continue
    if B*h<D+sum(w*(D-k) for w,k in zip(W,ks)) or (B*h+sum(w*k for w,k in zip(W,ks)))%D:continue
    x=(B*(D-h)+sum(w*(D-k) for w,k in zip(W,ks)))//D
    mask=sum(1<<(j-2) for j in range(2,D) if B*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>D*x)
    out.append((B,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  for B in range(1,10000):
   # find existence without repeated option lists
   cap=B*h-D;ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   ranges=tighten(ranges,h,ks,B)
   if ranges is None:continue
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if h in strong and B<D+sum(w*v for w,v in zip(W,sr(h,ks))):continue
    if B*h>=D+sum(w*(D-k) for w,k in zip(W,ks)) and (B*h+sum(w*k for w,k in zip(W,ks)))%D==0:return B
  raise AssertionError
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==6 else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   # Necessary continuous row-mask upper bounds; congruences and integer weights only further restrict.
   def row_upper(i,j):
    dh=(-j*h[i])%D-(D-h[i]);ds=[(-j*k)%D-(D-k) for k in ks[i]]
    def bound(co,intercept,slope):
     ratio=max([F(0),*(F(v,w) for v,w in zip(ds,co))]);base=sum(ds)-ratio*(intercept+sum(co));a=dh+ratio*slope
     return max(a*mins[i]+base,a*limits[i]+base)
    z=bound([D-k for k in ks[i]],D,h[i]);G=sr(h[i],ks[i]);return min(z,bound(G,D,1)) if G is not None else z
   if any(all(row_upper(i,j)<D for i in range(N)) for j in range(2,D)):
    S['continuous_gate_rejected']+=1;continue
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # Compress row alternatives for necessary positive-class feasibility; retain minimum diagonal
   # at fixed class mask and cycle weight. If a below-cap positive candidate occurs, rerun full rows.
   fullO=O;small=[]
   for i,oo in enumerate(O):
    best={}
    for q,W,m in oo:
     k=(m,W[cycidx[i]] if i in allc else 0)
     if k not in best or q<best[k][0]:best[k]=(q,W,m)
    small.append(list(best.values()))
   O=small
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     return
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   # The compressed row lists can only certify absence of a positive gate, not signed primitive survival.
   # Track any such candidate, then fully replay the exact row lists for that shape.
   before=S['positive_gate_matrices'];rec(0,0)
   if S['positive_gate_matrices']!=before:
    raise RuntimeError(('positive gate requires full row replay',D,sp,p,h))
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((8, [3, 5]), (8, [7]), (8, [2, 3, 5]), (8, [2, 7]), (8, [2, 2, 3, 5]), (8, [2, 2, 7]), (8, [3, 3, 5]), (8, [3, 7]), (8, [2, 2, 2, 3, 5]), (8, [2, 2, 2, 7]), (8, [2, 3, 3, 5]), (8, [2, 3, 7]), (8, [3, 4, 5]), (8, [4, 7]), (8, [5, 6]), (8, [2, 2, 2, 2, 7]), (8, [2, 2, 3, 3, 5]), (8, [2, 2, 3, 7]), (8, [2, 3, 4, 5]), (8, [2, 4, 7]), (8, [2, 5, 6]), (8, [3, 3, 3, 5]), (8, [3, 3, 7]), (8, [3, 5, 5]), (8, [5, 7]), (9, [2, 7]), (9, [4, 5]), (9, [8]), (9, [2, 2, 7]), (9, [2, 4, 5]), (9, [2, 8]), (9, [2, 2, 2, 7]), (9, [2, 2, 4, 5]), (9, [2, 2, 8]), (9, [2, 3, 7]), (9, [3, 4, 5]), (9, [3, 8]), (9, [4, 7]), (9, [2, 2, 2, 2, 7]), (9, [2, 2, 2, 4, 5]), (9, [2, 2, 2, 8]), (9, [2, 2, 3, 7]), (9, [2, 3, 4, 5]), (9, [2, 3, 8]), (9, [2, 4, 7]), (9, [4, 4, 5]), (9, [4, 8]), (9, [2, 2, 2, 2, 2, 7]), (9, [2, 2, 2, 2, 4, 5]), (9, [2, 2, 2, 2, 8]), (9, [2, 2, 2, 3, 7]), (9, [2, 2, 3, 4, 5]), (9, [2, 2, 3, 8]), (9, [2, 2, 4, 7]), (9, [2, 3, 3, 7]), (9, [2, 4, 4, 5]), (9, [2, 4, 8]), (9, [2, 5, 7]), (9, [3, 3, 4, 5]), (9, [3, 3, 8]), (9, [3, 4, 7]), (9, [4, 5, 5]), (9, [5, 8]), (9, [6, 7])):
  out.append(run(D,sp));open('math-radio-five-slack-low/graph_gate_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-five-slack-low/graph_replay_gate.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def run(D,sp):
 d=D-5;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-3;seen=set()
 allh=sp+[1]*(N-len(sp));strong={1}
 for H in set(sp):
  if math.gcd(H,D)!=1:continue
  oth=allh[:];oth.remove(H);G={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in G.items()):strong.add(H)
 def sr(h,ks):return tuple((-k*pow(h,-1,D))%D for k in ks) if h in strong else None
 def tighten(ranges,h,ks,B):
  G=sr(h,ks)
  if G is None:return ranges
  if B<D:return None
  return [range(1,min(r.stop,(B-D-sum(v for j,v in enumerate(G) if j!=i))//G[i]+1)) for i,r in enumerate(ranges)]
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[];cap=limit*h-D
  ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
  ranges=tighten(ranges,h,ks,limit)
  if ranges is None:return out
  if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,limit))
  for W in itertools.product(*ranges):
   lo=(D+sum(w*(D-k) for w,k in zip(W,ks))+h-1)//h
   if h in strong:lo=max(lo,D+sum(w*v for w,v in zip(W,sr(h,ks))))
   if ci>=0:lo=max(lo,W[ci]+1)
   g=math.gcd(h,D);v=-sum(w*k for w,k in zip(W,ks))
   if v%g:continue
   period=D//g;r=(v//g*pow(h//g,-1,period))%period;B=lo+(r-lo)%period
   for q in range(B,limit+1,period):
    X=q*(D-h)+sum(w*(D-k) for w,k in zip(W,ks));mask=sum(1<<(j-2) for j in range(2,D) if q*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>X)
    out.append((q,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  # weights all D, diagonal divisible by D, and >D when needed gives a finite feasible cap
  cap=1
  while not opts(h,ks,cap,ci):cap*=2
  return min(q for q,W,m in opts(h,ks,cap,ci))
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==6 else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   # Necessary continuous row-mask upper bounds; congruences and integer weights only further restrict.
   def row_upper(i,j):
    dh=(-j*h[i])%D-(D-h[i]);ds=[(-j*k)%D-(D-k) for k in ks[i]]
    def bound(co,intercept,slope):
     ratio=max([F(0),*(F(v,w) for v,w in zip(ds,co))]);base=sum(ds)-ratio*(intercept+sum(co));a=dh+ratio*slope
     return max(a*mins[i]+base,a*limits[i]+base)
    z=bound([D-k for k in ks[i]],D,h[i]);G=sr(h[i],ks[i]);return min(z,bound(G,D,1)) if G is not None else z
   if any(all(row_upper(i,j)<D for i in range(N)) for j in range(2,D)):
    S['continuous_gate_rejected']+=1;continue
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # Compress row alternatives for necessary positive-class feasibility; retain minimum diagonal
   # at fixed class mask and cycle weight. If a below-cap positive candidate occurs, rerun full rows.
   fullO=O;small=[]
   for i,oo in enumerate(O):
    best={}
    for q,W,m in oo:
     k=(m,W[cycidx[i]] if i in allc else 0)
     if k not in best or q<best[k][0]:best[k]=(q,W,m)
    small.append(list(best.values()))
   O=small
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     return
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   # The compressed row lists can only certify absence of a positive gate, not signed primitive survival.
   # Track any such candidate, then fully replay the exact row lists for that shape.
   before=S['positive_gate_matrices'];rec(0,0)
   if S['positive_gate_matrices']!=before:
    raise RuntimeError(('positive gate requires full row replay',D,sp,p,h))
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((8, [3, 5]), (8, [7]), (8, [2, 3, 5]), (8, [2, 7]), (8, [2, 2, 3, 5]), (8, [2, 2, 7]), (8, [3, 3, 5]), (8, [3, 7]), (8, [2, 2, 2, 3, 5]), (8, [2, 2, 2, 7]), (8, [2, 3, 3, 5]), (8, [2, 3, 7]), (8, [3, 4, 5]), (8, [4, 7]), (8, [5, 6]), (8, [2, 2, 2, 2, 7]), (8, [2, 2, 3, 3, 5]), (8, [2, 2, 3, 7]), (8, [2, 3, 4, 5]), (8, [2, 4, 7]), (8, [2, 5, 6]), (8, [3, 3, 3, 5]), (8, [3, 3, 7]), (8, [3, 5, 5]), (8, [5, 7]), (9, [2, 7]), (9, [4, 5]), (9, [8]), (9, [2, 2, 7]), (9, [2, 4, 5]), (9, [2, 8]), (9, [2, 2, 2, 7]), (9, [2, 2, 4, 5]), (9, [2, 2, 8]), (9, [2, 3, 7]), (9, [3, 4, 5]), (9, [3, 8]), (9, [4, 7]), (9, [2, 2, 2, 2, 7]), (9, [2, 2, 2, 4, 5]), (9, [2, 2, 2, 8]), (9, [2, 2, 3, 7]), (9, [2, 3, 4, 5]), (9, [2, 3, 8]), (9, [2, 4, 7]), (9, [4, 4, 5]), (9, [4, 8]), (9, [2, 2, 2, 2, 2, 7]), (9, [2, 2, 2, 2, 4, 5]), (9, [2, 2, 2, 2, 8]), (9, [2, 2, 2, 3, 7]), (9, [2, 2, 3, 4, 5]), (9, [2, 2, 3, 8]), (9, [2, 2, 4, 7]), (9, [2, 3, 3, 7]), (9, [2, 4, 4, 5]), (9, [2, 4, 8]), (9, [2, 5, 7]), (9, [3, 3, 4, 5]), (9, [3, 3, 8]), (9, [3, 4, 7]), (9, [4, 5, 5]), (9, [5, 8]), (9, [6, 7])):
  out.append(run(D,sp));open('math-radio-five-slack-low/graph_replay_gate_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-five-slack-low/finite_log.txt`

```json
[
  {
    "D": 10,
    "kind": 0,
    "a": 3,
    "minimum": 67109900,
    "ref": 1190700,
    "ratio": 56.36171999664063
  },
  {
    "D": 10,
    "kind": 1,
    "a": 3,
    "minimum": 31788900,
    "ref": 1190700,
    "ratio": 26.697656840513982
  },
  {
    "D": 11,
    "kind": 0,
    "a": 2,
    "minimum": 2796970176,
    "ref": 47348994,
    "ratio": 59.07137490608565
  },
  {
    "D": 11,
    "kind": 1,
    "a": 2,
    "minimum": 1331890560,
    "ref": 47348994,
    "ratio": 28.129226145755073
  },
  {
    "D": 12,
    "kind": 0,
    "a": 1,
    "minimum": 156634843248,
    "ref": 1727369280,
    "ratio": 90.67826148210763
  },
  {
    "D": 12,
    "kind": 1,
    "a": 5,
    "minimum": 62339619888,
    "ref": 1727369280,
    "ratio": 36.08934152632377
  },
  {
    "D": 13,
    "kind": 0,
    "a": 3,
    "minimum": 6284687500000,
    "ref": 95954625000,
    "ratio": 65.49645209910413
  },
  {
    "D": 13,
    "kind": 1,
    "a": 3,
    "minimum": 3016650000000,
    "ref": 95954625000,
    "ratio": 31.438297007569986
  },
  {
    "D": 14,
    "kind": 0,
    "a": 3,
    "minimum": 445355348925060,
    "ref": 4349107182420,
    "ratio": 102.40155743350714
  },
  {
    "D": 14,
    "kind": 1,
    "a": 3,
    "minimum": 174269484361980,
    "ref": 4349107182420,
    "ratio": 40.07017464789409
  },
  {
    "D": 15,
    "kind": 0,
    "a": 2,
    "minimum": 23225233462437600,
    "ref": 249256134420150,
    "ratio": 93.17818201933913
  },
  {
    "D": 15,
    "kind": 1,
    "a": 2,
    "minimum": 11212181671521600,
    "ref": 249256134420150,
    "ratio": 44.98257063002579
  },
  {
    "D": 16,
    "kind": 0,
    "a": 3,
    "minimum": 1481000936182349568,
    "ref": 16615430825849856,
    "ratio": 89.13406770519887
  },
  {
    "D": 16,
    "kind": 1,
    "a": 3,
    "minimum": 716613356217265920,
    "ref": 16615430825849856,
    "ratio": 43.12938759928978
  },
  {
    "D": 17,
    "kind": 0,
    "a": 4,
    "minimum": 106471750959801142146,
    "ref": 1428220400601762924,
    "ratio": 74.5485437086185
  },
  {
    "D": 17,
    "kind": 1,
    "a": 2,
    "minimum": 55602646003881583200,
    "ref": 1428220400601762924,
    "ratio": 38.93141841445067
  },
  {
    "D": 18,
    "kind": 0,
    "a": 5,
    "minimum": 9764430067239257812500,
    "ref": 84979248046875000000,
    "ratio": 114.90370051113122
  },
  {
    "D": 18,
    "kind": 1,
    "a": 5,
    "minimum": 4742723175516210937500,
    "ref": 84979248046875000000,
    "ratio": 55.81036881969231
  },
  {
    "D": 19,
    "kind": 0,
    "a": 3,
    "minimum": 706510876086237300023000,
    "ref": 8672634799277605877070,
    "ratio": 81.46438682568377
  },
  {
    "D": 19,
    "kind": 1,
    "a": 3,
    "minimum": 343707993771683010822000,
    "ref": 8672634799277605877070,
    "ratio": 39.631323320602924
  },
  {
    "D": 20,
    "kind": 0,
    "a": 3,
    "minimum": 78939858988893056001447600,
    "ref": 635168298810458022403200,
    "ratio": 124.28179922822262
  },
  {
    "D": 20,
    "kind": 1,
    "a": 3,
    "minimum": 31097520207745749333903600,
    "ref": 635168298810458022403200,
    "ratio": 48.95949666566346
  },
  {
    "D": 21,
    "kind": 0,
    "a": 4,
    "minimum": 5833977694129170450587022300,
    "ref": 55649736755951427228637008,
    "ratio": 104.83387764642497
  },
  {
    "D": 21,
    "kind": 1,
    "a": 5,
    "minimum": 2845842777623985585652206000,
    "ref": 55649736755951427228637008,
    "ratio": 51.13847690069511
  }
]

```

### `math-radio-five-slack-low/odd_a1_log.txt`

```json
{
  "marked": 1680,
  "cost_signatures": 673,
  "fails": [],
  "rows": [
    {
      "D": 11,
      "lower": 1613636640,
      "ref": 47348994,
      "ratio": 34.07963936889557,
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
      "lower": 3881718750000,
      "ref": 95954625000,
      "ratio": 40.45369100238785,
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
      "lower": 13910300255577600,
      "ref": 249256134420150,
      "ratio": 55.807253401957134,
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
      "lower": 69532572055380337728,
      "ref": 1428220400601762924,
      "ratio": 48.68476323828147,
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
      "lower": 462443482529173505469600,
      "ref": 8672634799277605877070,
      "ratio": 53.32214410408393,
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
      "lower": 3949154131410515381935830480,
      "ref": 55649736755951427228637008,
      "ratio": 70.96447102219537,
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

### `math-radio-five-slack-low/odd_double_log.txt`

```json
{
  "stats": {
    "marked_motifs": 11424,
    "cost_signatures": 3676
  },
  "fails": [],
  "rows": [
    {
      "D": 11,
      "lower": 1331890560,
      "ref": 47348994,
      "ratio": 28.129226145755073,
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
      "lower": 3160828125000,
      "ref": 95954625000,
      "ratio": 32.94086267337296,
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
      "lower": 11212181671521600,
      "ref": 249256134420150,
      "ratio": 44.98257063002579,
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
      "lower": 55602646003881583200,
      "ref": 1428220400601762924,
      "ratio": 38.93141841445067,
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
      "lower": 367455091523181109751520,
      "ref": 8672634799277605877070,
      "ratio": 42.369487477299124,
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
      "lower": 3121670616070618034723112120,
      "ref": 55649736755951427228637008,
      "ratio": 56.094975431070175,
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

### `math-radio-five-slack-low/even_mixed_log.txt`

```json
{
  "stats": {
    "profiles": 514,
    "mixed_states": 421928,
    "independent_brute": 2
  },
  "closest": [
    46660900,
    1190700,
    10,
    [
      46660900,
      3,
      1,
      1,
      [
        1,
        0,
        0
      ],
      -1
    ]
  ],
  "rows": [
    {
      "D": 10,
      "profile": 3,
      "ratio": 39.1877886957252,
      "lower": 46660900,
      "ref_scaled": 1190700
    },
    {
      "D": 12,
      "profile": 5,
      "ratio": 53.34844709985811,
      "lower": 92152468656,
      "ref_scaled": 1727369280
    },
    {
      "D": 14,
      "profile": 3,
      "ratio": 59.362575042395385,
      "lower": 258174201483828,
      "ref_scaled": 4349107182420
    },
    {
      "D": 16,
      "profile": 3,
      "ratio": 63.90569474389389,
      "lower": 1061820650395045632,
      "ref_scaled": 16615430825849856
    },
    {
      "D": 18,
      "profile": 5,
      "ratio": 82.82446330720724,
      "lower": 7038360611732460937500,
      "ref_scaled": 84979248046875000000
    },
    {
      "D": 20,
      "profile": 3,
      "ratio": 72.8113592120172,
      "lower": 46247467164774134122983600,
      "ref_scaled": 635168298810458022403200
    },
    {
      "D": 22,
      "profile": 5,
      "ratio": 79.68407123067996,
      "lower": 429684185784814843754306449652,
      "ref_scaled": 5392347292859928693771565548
    },
    {
      "D": 24,
      "profile": 11,
      "ratio": 89.40342145224379,
      "lower": 5532727139131603616472299413482432,
      "ref_scaled": 61884959761713306473167592856000
    },
    {
      "D": 26,
      "profile": 5,
      "ratio": 83.37647479280244,
      "lower": 69772073573046470096323345493786489028,
      "ref_scaled": 836831657208294665897535057766063800
    },
    {
      "D": 28,
      "profile": 3,
      "ratio": 80.35649641348542,
      "lower": 1224016587591148363471323718933105468750000,
      "ref_scaled": 15232328961840277463533172607421875000000
    },
    {
      "D": 30,
      "profile": 7,
      "ratio": 88.82218419115962,
      "lower": 23802880279342361421351837944811356212046354100,
      "ref_scaled": 267983505428269331964800589128307405222730500
    },
    {
      "D": 32,
      "profile": 5,
      "ratio": 79.97953594422114,
      "lower": 541663427387669932392594331097165065982578842762240,
      "ref_scaled": 6772525259029181060246879534507316294875682616320
    },
    {
      "D": 34,
      "profile": 3,
      "ratio": 94.2012875607796,
      "lower": 14880505908729827298139385211098439915507261156031256100,
      "ref_scaled": 157964994895943190974263459493173231384978655343798960
    },
    {
      "D": 36,
      "profile": 5,
      "ratio": 91.72319198807007,
      "lower": 425630692752749539054751200286509876024670682369815275228464,
      "ref_scaled": 4640382476092949196681034485469009401336789499254647944704
    },
    {
      "D": 38,
      "profile": 9,
      "ratio": 93.9249082751576,
      "lower": 14823252730661735472184742379297972547647077590227127075195312500,
      "ref_scaled": 157820252400314234106616242398078929314192384481430053710937500
    },
    {
      "D": 40,
      "profile": 3,
      "ratio": 86.39858479138894,
      "lower": 583865933609582144788130296094230003680374975406882262152270072382400,
      "ref_scaled": 6757818256159377475888372259496816759810650525026958953170952905600
    },
    {
      "D": 42,
      "profile": 5,
      "ratio": 95.90799255667787,
      "lower": 23604976219093426409200301521292451188040849314590000011374517300790501668,
      "ref_scaled": 246121054041912187996720168965758261814285760589583938011692407359633932
    },
    {
      "D": 44,
      "profile": 7,
      "ratio": 85.26562311191095,
      "lower": 1103431016020046533056330458397479637755202947838604641492290218734056016079152,
      "ref_scaled": 12941100712672862008029265094526082316238640330831428249694973165426434992000
    },
    {
      "D": 46,
      "profile": 5,
      "ratio": 96.28116924780183,
      "lower": 57242285267229108701523938134677674492917019144614221658731147251827706870516861940,
      "ref_scaled": 594532510504757864231111027527831136835657632028642954590696380969491601533499368
    },
    {
      "D": 48,
      "profile": 5,
      "ratio": 113.96247447371208,
      "lower": 3809319088019940988668242118807519073686075761719034445366170257329940795898437500000000,
      "ref_scaled": 33426082625984428534372622539468591832520347970151596557116135954856872558593750000000
    },
    {
      "D": 50,
      "profile": 7,
      "ratio": 94.48456092730677,
      "lower": 200939623942473762678681908255127855458726229085891056245394865385421935153686952624718622500,
      "ref_scaled": 2126692678363292744686704593577328353642553544521318535807338505005210056044689483765284000
    },
    {
      "D": 52,
      "profile": 5,
      "ratio": 84.1693869634407,
      "lower": 13900821269903469464638497130290719791915956385464660508492754246704989841653728764235990301272624,
      "ref_scaled": 165152934711777620866593912296893734639348075155579194130343396205004804505879279593813347532160
    },
    {
      "D": 54,
      "profile": 13,
      "ratio": 102.49809581050177,
      "lower": 1047159803231736697469402912584345430308473750460498711067613535865132473424281021688013745708298841588,
      "ref_scaled": 10216382996692184683024786009462613306002931928198106194992642820430949645856752612257886831228104500
    },
    {
      "D": 56,
      "profile": 9,
      "ratio": 98.65263235981624,
      "lower": 80688943374360825029578131256380691426766519939571740091421365698084271701004140949631360655392752593356224,
      "ref_scaled": 817909684153826153388524751744575407059481219304548244556572174146826032444135512949464055309680930638592
    },
    {
      "D": 58,
      "profile": 7,
      "ratio": 96.35550499627925,
      "lower": 6900139954746999963149484242630935258638537391321249393330156079806156006071446995520091149955987930297851562500,
      "ref_scaled": 71611268655729086330394565073517734067600491437455441277122010592059232165951243587187491357326507568359375000
    },
    {
      "D": 60,
      "profile": 7,
      "ratio": 111.78587303802453,
      "lower": 712486421076831898467148638247786649736114242411766593395357228915340775814260371508083006566385482207355697432716400,
      "ref_scaled": 6373671392578166387667731641306805063835766138103593655274687962041191196671023814901318776341070905498292335155200
    },
    {
      "D": 62,
      "profile": 5,
      "ratio": 102.60425041418068,
      "lower": 64296771934003315670215779842203456068534903680377069839240059273196805100914931372384334929108102957487381738155166880884,
      "ref_scaled": 626648230209350259086529183373699864440734226549345701275985194665568730276089737479472955053760576959650045154424769280
    },
    {
      "D": 64,
      "profile": 7,
      "ratio": 91.17597351652651,
      "lower": 6657532758218003220917456105063006389291503197502827158637960655287911751438508015708416136335303073936916142951040424998072320,
      "ref_scaled": 73018499298077279782351365332299205109823981306172304078122583748449076819651619401008913810067691648173147006552073583042560
    },
    {
      "D": 66,
      "profile": 5,
      "ratio": 102.38254438028726,
      "lower": 769796634630271395250388122520837018038876518159005226932509353723396679024040487989235608618584826455633051015498218488132042163012,
      "ref_scaled": 7518826957171110660288292065670650481541713784861760548314692286405805921811347458442002370714279836824303229344326904238163441724
    },
    {
      "D": 68,
      "profile": 11,
      "ratio": 86.12269866139557,
      "lower": 92201806771217912363309664944580812007701402581486467381119690686497290477898386899036682120864294454065657191677019000053405761718750000,
      "ref_scaled": 1070586595686269334844176444063394672486942371113597676163445910234816317241959013686902757456209656083956360816955566406250000000000000
    },
    {
      "D": 70,
      "profile": 17,
      "ratio": 107.24534626356352,
      "lower": 12335067965233950368879351502869972739081273403246596957473678611492184568958657261651758374050373368613403834689905012899267184034979846250100,
      "ref_scaled": 115017279490334171275679647264515927156778965586779524120094844509954231780966213940191920975018481305229938402386486988645589618892014506700
    },
    {
      "D": 72,
      "profile": 7,
      "ratio": 101.65862458536535,
      "lower": 1603182361613254765415559747113272942999127158929766705726601408712683500590780009495635586943887658094145123970080768753920655871170057117172026816,
      "ref_scaled": 15770254301119542465474346917260950503951514906521241358032873127653659928135430102286189430510087295098207065384472599590191489911886065387394368
    },
    {
      "D": 74,
      "profile": 9,
      "ratio": 97.47168852136751,
      "lower": 230906460242639012468221786178675022628200852592656765723181841070666642766088889423282374452831875914224720226589492579237820115745054797016303370871268,
      "ref_scaled": 2368959271614754414243974815424601458609997317872348022025420367592763204869871622496328306158974346606486245302346697113025223759320088754955646056840
    },
    {
      "D": 76,
      "profile": 5,
      "ratio": 104.80528961067635,
      "lower": 36080032657940262989874476741365405627604050719787482812787536171024601817881350030728460363295552400238016830157496121667872043149106796369453610896645186608,
      "ref_scaled": 344257744928409101909112576963838302779315397794999047123595430136016396990046561496052458619864852700677584736560488627481085687733124291377672174190431936
    },
    {
      "D": 78,
      "profile": 7,
      "ratio": 102.90272902313873,
      "lower": 5690299204298162923159773564004027750987794680498674116334563407788653311716752522808939985481836923947021352589513258374981363729716576926875859498977661132812500,
      "ref_scaled": 55297845434387276461880078302830375291589953302096845986577484741160447530021844830268846548988793471894788139931755342748598280877558863721787929534912109375000
    },
    {
      "D": 80,
      "profile": 13,
      "ratio": 90.27793319266743,
      "lower": 982628090431314174296169830382618540388906034137403089127146253387426752136772932733665642509601036650427924995896961948997343725800367490228790995044361752411915769600,
      "ref_scaled": 10884477033099882321709935643614572039395258438837714687852327080419452533257678321114495987696842534551892186856047744006421577015213014151255972194476701289177944000
    },
    {
      "D": 82,
      "profile": 9,
      "ratio": 97.23612804351303,
      "lower": 173040981392136811611624076729916369965744186515710725635692856329192674453724994429940694238979180532062308954536468391398821066357609999991091283926353055734735618808351556,
      "ref_scaled": 1779595556444835139643742167496541237682233291246162759266125208163455013935043914210018500749300761339207632420293603973353946577540391798271094446245279437129229243755648
    },
    {
      "D": 84,
      "profile": 25,
      "ratio": 120.94850204330952,
      "lower": 38830876572276064628752730473288435965740960284791012399729196616027482099452247158375356359970191490701480334186903569009070123596764940741325634662252036399034461166101588406192,
      "ref_scaled": 321052976401240729188112641073244641798101788477250747029653753897079740075457373689422153512379780767644638718804880674688453928385277511315119774611954293423686864433624761600
    },
    {
      "D": 86,
      "profile": 7,
      "ratio": 104.34907243764998,
      "lower": 6548406711121978628353079323902793179537120303882410792708746611112596686214139316807131836810242020173687886684355079138066658022757649862628303588273321605957596233644448528082072308,
      "ref_scaled": 62754814759227908173073646378681599617757344769751677856882702524683406152754346211218267769402290554510104160386813107597312570396603709576026555106026351804595403167233270570902628
    },
    {
      "D": 88,
      "profile": 3,
      "ratio": 107.01443824107746,
      "lower": 1514788129128866228984397636900257846814789098194085723184278698819579949849129937471005820156065817040602745716941216114578768437680527332903600290503476344383670948445796966552734375000000,
      "ref_scaled": 14154988373778290621085995606268015585764074488796062587150803058385752646537761112822225410865812896578366415130565742894411208835361365909397135531833100685616955161094665527343750000000
    },
    {
      "D": 90,
      "profile": 11,
      "ratio": 103.71580403699409,
      "lower": 295988041331030837059241587746976928566729094818991828861498869947951431909415436200118719804100868318308696583125073195549319774920638569206141975401806354758978173290450597562361503872429768900,
      "ref_scaled": 2853837407705538581093633001788568119806025025978494311223772374654242718555800798555832543065334503697271658526640107127664398086120965274366650522964811290473179161941440923420331049893915600
    },
    {
      "D": 92,
      "profile": 9,
      "ratio": 90.38470973376182,
      "lower": 67474730754992075622447879448532054374142084398672011108018845527107790291620493361936551458420685491801883552258950727933620522169231233309141835761640164387412273736437274446477782584765006307932208,
      "ref_scaled": 746528156739634087063170473408024443800774030231962992080951670639866271749962696933258424793176085653158437006665720572911762275859938569248536817549985749623163344968562621984761095460332738742400
    },
    {
      "D": 94,
      "profile": 23,
      "ratio": 111.38400440194019,
      "lower": 17220899742944716305930968402740581130201999901151393455272859541985972002936653718336786655344580414253229656419237020109703897753718658040296987170312276540468514490837101014254362715052775992244682068148,
      "ref_scaled": 154608373396249951892585512657155485194927202597979825637254141451566225865084649813966342034144137726694571400296579526095219292159944328908943233840471973823885658870773223616002180991891665652566302000
    },
    {
      "D": 96,
      "profile": 5,
      "ratio": 108.17832099428453,
      "lower": 4161756356891764639516083627446892882010006020345803106784543358071917651032775472582458236020279375566844243372955188583173778282484428994510472544995507406088462891529950852948923885041945421468110193158609920,
      "ref_scaled": 38471260402642463959596584818186121992738362209062613208539645943246800765158758458827395909755901998626367119347991765302946182696295689213526678034814237918955261773553405543934494249368413978356719441139200
    },
    {
      "D": 98,
      "profile": 13,
      "ratio": 105.23293006546145,
      "lower": 1126351185557234215480453606430599117518265271069166231136491491578625476464168783977823370725566154358396810151513248605073467472526938165947037856691757612192249192688395156153324805359261517878621816635131835937500,
      "ref_scaled": 10703409900841623918817988373166913401983159030825743690680313102158153288798607026362972302123229487274536236176676508937125726411438194917328898643591412126520260580725060761686506793921580538153648376464843750000
    },
    {
      "D": 100,
      "profile": 9,
      "ratio": 94.99753014894257,
      "lower": 284239522537721553173414067809114478649939054475570339710915154213666230152898958847241406292580600729059414259049427012926628882443842460482709737584498395053433577933604843285112729835058879882740095427511667650104990000,
      "ref_scaled": 2992072763282103483465639340217014867761006930927582525435768408037721100366370530041169913189088131742936012066158754876938527476036445992683478052825678452574453487488232863312126876351120504984656585942044980822528000
    }
  ]
}

```

### `math-radio-five-slack-low/graph_gate_results.json`

```json
[
  {
    "D": 8,
    "sp": [
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 101
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 1,
      "continuous_gate_rejected": 1
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 8,
      "shape_rows_processed": 8
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 9,
      "shape_rows_processed": 9
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      3,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 101,
      "below_shape_bounds": 8,
      "shape_rows_processed": 8
    },
    "found": []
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
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 11,
      "shape_rows_processed": 11
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 18,
      "shape_rows_processed": 18
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 2154,
      "below_shape_bounds": 28,
      "shape_rows_processed": 28
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 18,
      "shape_rows_processed": 18
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 7,
      "continuous_gate_rejected": 1,
      "shape_rows_processed": 6
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      3,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      5,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 4,
      "continuous_gate_rejected": 3,
      "shape_rows_processed": 1
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 5,
      "continuous_gate_rejected": 3,
      "shape_rows_processed": 2
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 216
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 6,
      "shape_rows_processed": 6
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 5,
      "shape_rows_processed": 5
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 31,
      "shape_rows_processed": 31
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 33,
      "shape_rows_processed": 33
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 10,
      "shape_rows_processed": 10
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 22,
      "shape_rows_processed": 22
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 35,
      "shape_rows_processed": 35
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 26,
      "shape_rows_processed": 26
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 70,
      "shape_rows_processed": 70
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 11594,
      "below_shape_bounds": 113,
      "shape_rows_processed": 113
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 47,
      "shape_rows_processed": 47
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 16,
      "shape_rows_processed": 16
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 2,
      "shape_rows_processed": 2
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 216,
      "below_shape_bounds": 8,
      "shape_rows_processed": 8
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 30,
      "shape_rows_processed": 30
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      2,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 30,
      "shape_rows_processed": 30
    },
    "found": []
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
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 93,
      "shape_rows_processed": 93
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 11594,
      "below_shape_bounds": 193,
      "shape_rows_processed": 193
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 117,
      "shape_rows_processed": 117
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 90,
      "shape_rows_processed": 90
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 137,
      "shape_rows_processed": 137
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 85,
      "shape_rows_processed": 85
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 35,
      "shape_rows_processed": 35
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 95,
      "continuous_gate_rejected": 23,
      "shape_rows_processed": 72
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 142,
      "shape_rows_processed": 142
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 54,
      "shape_rows_processed": 54
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 47,
      "shape_rows_processed": 47
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      5,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 35,
      "shape_rows_processed": 29,
      "continuous_gate_rejected": 6
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      5,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 12,
      "shape_rows_processed": 12
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      6,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 11,
      "shape_rows_processed": 11
    },
    "found": []
  }
]
```

### `math-radio-five-slack-low/graph_replay_gate_results.json`

```json
[
  {
    "D": 8,
    "sp": [
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 101
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 1,
      "continuous_gate_rejected": 1
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 8,
      "shape_rows_processed": 8
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 9,
      "shape_rows_processed": 9
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      3,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 101,
      "below_shape_bounds": 8,
      "shape_rows_processed": 8
    },
    "found": []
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
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 11,
      "shape_rows_processed": 11
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 18,
      "shape_rows_processed": 18
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 2154,
      "below_shape_bounds": 28,
      "shape_rows_processed": 28
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 18,
      "shape_rows_processed": 18
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 7,
      "continuous_gate_rejected": 1,
      "shape_rows_processed": 6
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      3,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      5,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 4,
      "continuous_gate_rejected": 3,
      "shape_rows_processed": 1
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 5,
      "continuous_gate_rejected": 3,
      "shape_rows_processed": 2
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 216
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 6,
      "shape_rows_processed": 6
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 5,
      "shape_rows_processed": 5
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 31,
      "shape_rows_processed": 31
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 33,
      "shape_rows_processed": 33
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 10,
      "shape_rows_processed": 10
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 22,
      "shape_rows_processed": 22
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 35,
      "shape_rows_processed": 35
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 26,
      "shape_rows_processed": 26
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 70,
      "shape_rows_processed": 70
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 11594,
      "below_shape_bounds": 113,
      "shape_rows_processed": 113
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 47,
      "shape_rows_processed": 47
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 16,
      "shape_rows_processed": 16
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 2,
      "shape_rows_processed": 2
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 216,
      "below_shape_bounds": 8,
      "shape_rows_processed": 8
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 30,
      "shape_rows_processed": 30
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      2,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 30,
      "shape_rows_processed": 30
    },
    "found": []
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
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 93,
      "shape_rows_processed": 93
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 11594,
      "below_shape_bounds": 193,
      "shape_rows_processed": 193
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 117,
      "shape_rows_processed": 117
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 90,
      "shape_rows_processed": 90
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 137,
      "shape_rows_processed": 137
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 85,
      "shape_rows_processed": 85
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 35,
      "shape_rows_processed": 35
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 95,
      "continuous_gate_rejected": 23,
      "shape_rows_processed": 72
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 142,
      "shape_rows_processed": 142
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 54,
      "shape_rows_processed": 54
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 47,
      "shape_rows_processed": 47
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      5,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 35,
      "shape_rows_processed": 29,
      "continuous_gate_rejected": 6
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      5,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 12,
      "shape_rows_processed": 12
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      6,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 11,
      "shape_rows_processed": 11
    },
    "found": []
  }
]
```


---

## Source generic-slack-five-functional-obstruction.md

# All seven generic slack-five top partitions: exact universal weighted obstruction

**Group 13 mathematical research grid.** Scope D=d+5,s=D−3, top complementary units a,b plus one of seven extra lists {6},{2,5},{3,4},{2,2,4},{2,3,3},{2,2,2,3},{2,2,2,2,2}. Both complements exceed every extra and their direct inverse-class residues satisfy `(-k H^(-1) modD)≤D−k` on all extras. Primitive balanced integral residual, augmented cyclic quotient, positive dual and nonnegative integer relation columns supported on at most two rows. Every weighted rooted/cyclic graph in these generic regions exceeds preceding sparse reference. Small/near and noncomplementary/isolated profiles remain separate. No wider support/private target statement.

## Strong rows, weak rows, rank budget

All h pairs sum≤D; strict matching automatic. Complement H inverse class λ_H=−1/D, g_k=−kH^(-1) modD upper-safe by scope and parent-safe because D−H exceeds every extra and g_k≥1, complementary residue1 exact. Ordinary and both complements strong `D+Σg_k W_k`, weak extras m strict `[D+Σ(D−k)W]/m`, slopes≥1. Leaf D/gcd(D,h). Functional graph after matching, weighted cycles cut at attached recipient retaining a child or bare strong row, paid by original affine deletion slope≥1 and complementary ratios >1. Branches split yielding paths. Pure weak-only cycles factor monotone in incoming weights, lower at unit weights `∏ c(i,k)+(-1)^(length−1)`; remaining strong component cuts to one path.

Unified p-adic rank budget choose p|D with v_p(D)>max v_p(h), possible when D does not divide lcm extras. All leaf diagonals then zero modp; each component divided by minimum numerator exponent gives nonzero modp right kernel. Cyclic augmented quotient => sum max(1,leaf count)≤2. In generic ranges only exception D12, extras3+4 (lcm12), a5,b7. For p2, h4 unique and all other roles odd; at most one component/leaf deficiency unit unaccounted (if h4 leaf or singleton), so total≤3. This case allows up to three paths; pure weak 3/4 cycle consumes one unit so remainder ≤2 paths. Exact separate DP and direct permutation/separator replay agree three-path min5644641600 vs1727369280, pure min10875342816, both strictly larger. Thus exceptional rank case safely closed without applying incorrect two-path constraint.

## Exact generic normalized corners

Normalize s0=1/D, x=a/D,y=(−a^(-1) modD)/D. H(O)=s0,H(A)=x,H(B)=1−x,H(extra m)=m s0. O→k=2−H(k), weak m→k=(2−H(k))/m; leaves1/gcd(D,h). Strong A/B→O=1+y,2−y; A↔B=1+s0; A/B→extra m=1+m y−t_m,2−m y+t_m with t_m=floor(m y). Split y branches at j/m, all factors positive affine, log concavity corners in x,y then endpoints s0=0,1/20. Compress O runs and scale `2^(4−K−R) M`, K special count, R ordinary runs. Exact integer common-denominator corner comparison uses maximum possible leaf divisor m simultaneously (valid monotone relaxation). Minima:

|Extras|motifs|signatures|exact minimum|
|---|---:|---:|---:|
|6|654|233|2046681/25600000|
|2+5|6,816|1,804|1873435473/40960000000|
|3+4|6,816|1,804|1563543891/40960000000|
|2+2+4|41,940|6,763|1784848738491/65536000000000|
|2+3+3|41,940|6,763|1587691957761/65536000000000|
|2+2+2+3|198,960|13,752|1812414735674361/104857600000000000|
|five2|160,986|3,012|2068944897045350961/167772160000000000000|

Pure weak cycles normalized lower at s0=1/20 using decreasing weak unary factors and subtraction `(1/20)^length` for even sign, dropping positive odd term; exact one-path remainder corner minima times cycle lower respectively33/400,11/160,3249/64000,26011/576000,12689/384000,2476099/102400000, all >.024. Overall path min .01233187256. Restore ordinary run factors with s=D−3. Ratio to reference parameter1 `R1=D(D−5)(D−4)^2(2D−11)^(D−7)` at least `(2068944897045350961/167772160000000000000)[1+10/(2D−11)]^(D−7)`. At D41 degree-eight monotone binomial lower exceeds1.067, hence all larger excluded. Finite exact transition signatures, weak scaling, O-run restoration (including R0 for zero O) and all pure weak cycles through D41:104,106,138,148,171,171,203 profiles respectively, 1,041 total; zero misses. These do not include separate D12 rank case above. Closest generic ratios12.5539222,6.8424917,4.6300213,3.4785551,2.1887755,2.0198613,1.6688756. Exact rational comparisons; displayed ratios only rounded. Thus every declared generic region excluded.

## Appendix: complete exact source and receipts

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

### `math-radio-five-slack-generic/probe.py`

```python
import sys,itertools,json
sys.path.insert(0,'math-radio-three-slack-generic');from probe import run
out=[]
for sp,ext in [('ABF',{'F':6}),('ABEF',{'E':2,'F':5}),('ABEF',{'E':3,'F':4}),('ABEEF',{'E':2,'F':4}),('ABEFF',{'E':2,'F':3}),('ABEEEF',{'E':2,'F':3}),('ABEEEEE',{'E':2})]:
 # Largest divisor relaxation simultaneously is sufficient; factor monotone in divisor.
 g=ext.copy();z=run(sp,ext,g,4-len(sp));z['extra']=ext;out.append(z);print(z,flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-five-slack-generic/pure.py`

```python
import sys,math,itertools,json
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import run
out=[]
for sp,ext in [('ABF',{'F':6}),('ABEF',{'E':2,'F':5}),('ABEF',{'E':3,'F':4}),('ABEEF',{'E':2,'F':4}),('ABEFF',{'E':2,'F':3}),('ABEEEF',{'E':2,'F':3}),('ABEEEEE',{'E':2})]:
 weak=sp[2:];rows=[]
 for n in range(2,len(weak)+1):
  for cyc in sorted(set(itertools.permutations(weak,n))):
   rem=list(sp)
   for ch in cyc:rem.remove(ch)
   rem=''.join(rem);s=F(1,20);C=math.prod((2-ext[j]*s)/ext[i] for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
   m=run(rem,ext,ext.copy(),4-len(sp),1);v=F(m['minimum'])*C;rows.append((str(v),cyc,m['minimum'],str(C)))
 out.append({'sp':sp,'ext':ext,'minimum':str(min(F(x[0]) for x in rows)) if rows else None,'rows':rows});print(sp,ext,out[-1]['minimum'],flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-five-slack-generic/finite.py`

```python
import math,itertools,json
from fractions import Fraction as F
import sys;sys.path.insert(0,"math-radio-three-slack-generic");from probe import motifs

def signature(labels,blocks):
 S={(R,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))))) for R,bs in motifs(labels,blocks)}
 for q in set(itertools.permutations(labels)):
  for cut in (range(1,len(q)+1) if blocks==2 else (len(q),)):
   bs=[q[:cut],q[cut:]];S.add((0,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))))))
 return S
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
 Qp=[Q**k for k in range(Rmax+1)];best=min(math.prod(C[e] for e in sig)*Qp[Rmax-r] for r,sig in S if r<=O and (r>0 or O==0))
 return F(best*Q**(O-Rmax),scale) if O>=Rmax else F(best,scale*Q**(Rmax-O))
out=[]
for label,extras in (('ABF',{'F':6}),('ABEF',{'E':2,'F':5}),('ABEF',{'E':3,'F':4}),('ABEEF',{'E':2,'F':4}),('ABEFF',{'E':2,'F':3}),('ABEEEF',{'E':2,'F':3}),('ABEEEEE',{'E':2})):
 rows=[];bad=[]
 for D in range(max(7,2*(max(extras.values())+1)),42):
  d=D-5;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  for a in range(max(extras.values())+1,D//2+1):
   if D==12 and extras=={"E":3,"F":4}:continue
   if math.gcd(a,D)>1:continue
   b=D-a
   if any((-k*pow(h,-1,D))%D>D-k for h in (a,b) for k in extras.values()):continue
   O=D-3-len(label);
   if O<0:continue
   g={k:math.gcd(v,D) for k,v in extras.items()};z=path(D,label,extras,g,O,a,b,2);pure=[]
   weak=label[2:]
   for n in range(2,len(weak)+1):
    for cyc in set(itertools.permutations(weak,n)):
     rem=list(label)
     for k in cyc:rem.remove(k)
     rem=''.join(rem);P=math.prod(F(2*D-extras[cyc[(i+1)%n]],extras[k]) for i,k in enumerate(cyc))+(-1)**(n-1)
     pure.append(P*path(D,rem,extras,g,O,a,b,1))
   val=min([z,*pure]);rows.append((float(val/ref),D,a,str(val),ref))
   if val<ref:bad.append(rows[-1])
 out.append({'label':label,'extras':extras,'profiles':len(rows),'minimum':min(rows),'undershoots':bad});print(label,len(rows),min(rows),len(bad),flush=True)
open('math-radio-five-slack-generic/finite_results.json','w').write(json.dumps(out,indent=2))

```

### `math-radio-five-slack-generic/D12.py`

```python
import itertools,math,functools,json
from fractions import Fraction as F
D=12;d=7;h=[5,7,3,4]+[1]*5;vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals);ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
def c(i,k):return F(D,math.gcd(i,D)) if k is None else F(2*D-k,i) if i in (3,4) else F(D+(-k*pow(i,-1,D))%D)
@functools.lru_cache(None)
def dp(rem,last,n,blocks):
 if not any(rem):return c(last,None)
 z=[]
 for i,v in enumerate(vals):
  if rem[i]:
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z.append(dp(q,v,1 if not last else n,blocks)*(c(last,v) if last else 1))
   if last and n<blocks:z.append(c(last,None)*dp(q,v,n+1,blocks))
 return min(z)
z=dp(cnt,0,0,3);q=list(cnt);q[vals.index(3)]-=1;q[vals.index(4)]-=1;p=(c(3,4)*c(4,3)-1)*dp(tuple(q),0,0,2)
# Direct role permutation and up-to-three separators independently.
v=min(math.prod(c(k,None if i==len(seq)-1 or i+1 in cut else seq[i+1]) for i,k in enumerate(seq)) for seq in set(itertools.permutations(h)) for n in (0,1,2) for cut in itertools.combinations(range(1,len(seq)),n));assert v==z
assert z>ref and p>ref
print(json.dumps({'D':D,'path3':str(z),'pure2':str(p),'ref':ref,'ratios':[float(z/ref),float(p/ref)]},indent=2))

```

### `math-radio-five-slack-generic/probe_log.txt`

```text
{'sp': 'ABF', 'g': {'F': 6}, 'power': 1, 'blocks': 2, 'motifs': 654, 'signatures': 233, 'corners': 11184, 'minimum': '2046681/25600000', 'float': 0.0799484765625, 'witness': "(Fraction(2046681, 25600000), 4, (('O', 'B', 'A', 'O', 'F', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'F': 6}}
{'sp': 'ABEF', 'g': {'E': 2, 'F': 5}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 86592, 'minimum': '1873435473/40960000000', 'float': 0.045738170727539065, 'witness': "(Fraction(1873435473, 40960000000), 5, (('O',), ('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2, 'F': 5}}
{'sp': 'ABEF', 'g': {'E': 3, 'F': 4}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 86592, 'minimum': '1563543891/40960000000', 'float': 0.038172458276367185, 'witness': "(Fraction(1563543891, 40960000000), 5, (('O',), ('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 3, 'F': 4}}
{'sp': 'ABEEF', 'g': {'E': 2, 'F': 4}, 'power': -1, 'blocks': 2, 'motifs': 41940, 'signatures': 6763, 'corners': 216416, 'minimum': '1784848738491/65536000000000', 'float': 0.027234630409103393, 'witness': "(Fraction(1784848738491, 65536000000000), 6, (('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O'), ('O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2, 'F': 4}}
{'sp': 'ABEFF', 'g': {'E': 2, 'F': 3}, 'power': -1, 'blocks': 2, 'motifs': 41940, 'signatures': 6763, 'corners': 216416, 'minimum': '1587691957761/65536000000000', 'float': 0.024226256679702757, 'witness': "(Fraction(1587691957761, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O'), ('O', 'E', 'O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2, 'F': 3}}
{'sp': 'ABEEEF', 'g': {'E': 2, 'F': 3}, 'power': -2, 'blocks': 2, 'motifs': 198960, 'signatures': 13752, 'corners': 440064, 'minimum': '1812414735674361/104857600000000000', 'float': 0.017284533840888607, 'witness': "(Fraction(1812414735674361, 104857600000000000), 7, (('O', 'E', 'O', 'F', 'O', 'B', 'A', 'O'), ('O', 'E', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2, 'F': 3}}
{'sp': 'ABEEEEE', 'g': {'E': 2}, 'power': -3, 'blocks': 2, 'motifs': 160986, 'signatures': 3012, 'corners': 48192, 'minimum': '2068944897045350961/167772160000000000000', 'float': 0.012331872564824528, 'witness': "(Fraction(2068944897045350961, 167772160000000000000), 8, (('O', 'E', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2}}
[
  {
    "sp": "ABF",
    "g": {
      "F": 6
    },
    "power": 1,
    "blocks": 2,
    "motifs": 654,
    "signatures": 233,
    "corners": 11184,
    "minimum": "2046681/25600000",
    "float": 0.0799484765625,
    "witness": "(Fraction(2046681, 25600000), 4, (('O', 'B', 'A', 'O', 'F', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "F": 6
    }
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 2,
      "F": 5
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 86592,
    "minimum": "1873435473/40960000000",
    "float": 0.045738170727539065,
    "witness": "(Fraction(1873435473, 40960000000), 5, (('O',), ('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2,
      "F": 5
    }
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 3,
      "F": 4
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 86592,
    "minimum": "1563543891/40960000000",
    "float": 0.038172458276367185,
    "witness": "(Fraction(1563543891, 40960000000), 5, (('O',), ('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 3,
      "F": 4
    }
  },
  {
    "sp": "ABEEF",
    "g": {
      "E": 2,
      "F": 4
    },
    "power": -1,
    "blocks": 2,
    "motifs": 41940,
    "signatures": 6763,
    "corners": 216416,
    "minimum": "1784848738491/65536000000000",
    "float": 0.027234630409103393,
    "witness": "(Fraction(1784848738491, 65536000000000), 6, (('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O'), ('O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2,
      "F": 4
    }
  },
  {
    "sp": "ABEFF",
    "g": {
      "E": 2,
      "F": 3
    },
    "power": -1,
    "blocks": 2,
    "motifs": 41940,
    "signatures": 6763,
    "corners": 216416,
    "minimum": "1587691957761/65536000000000",
    "float": 0.024226256679702757,
    "witness": "(Fraction(1587691957761, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O'), ('O', 'E', 'O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2,
      "F": 3
    }
  },
  {
    "sp": "ABEEEF",
    "g": {
      "E": 2,
      "F": 3
    },
    "power": -2,
    "blocks": 2,
    "motifs": 198960,
    "signatures": 13752,
    "corners": 440064,
    "minimum": "1812414735674361/104857600000000000",
    "float": 0.017284533840888607,
    "witness": "(Fraction(1812414735674361, 104857600000000000), 7, (('O', 'E', 'O', 'F', 'O', 'B', 'A', 'O'), ('O', 'E', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2,
      "F": 3
    }
  },
  {
    "sp": "ABEEEEE",
    "g": {
      "E": 2
    },
    "power": -3,
    "blocks": 2,
    "motifs": 160986,
    "signatures": 3012,
    "corners": 48192,
    "minimum": "2068944897045350961/167772160000000000000",
    "float": 0.012331872564824528,
    "witness": "(Fraction(2068944897045350961, 167772160000000000000), 8, (('O', 'E', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2
    }
  }
]

```

### `math-radio-five-slack-generic/pure_log.txt`

```text
ABF {'F': 6} None
ABEF {'E': 2, 'F': 5} 33/400
ABEF {'E': 3, 'F': 4} 11/160
ABEEF {'E': 2, 'F': 4} 3249/64000
ABEFF {'E': 2, 'F': 3} 26011/576000
ABEEEF {'E': 2, 'F': 3} 12689/384000
ABEEEEE {'E': 2} 2476099/102400000
[
  {
    "sp": "ABF",
    "ext": {
      "F": 6
    },
    "minimum": null,
    "rows": []
  },
  {
    "sp": "ABEF",
    "ext": {
      "E": 2,
      "F": 5
    },
    "minimum": "33/400",
    "rows": [
      [
        "33/400",
        [
          "E",
          "F"
        ],
        "1/4",
        "33/100"
      ],
      [
        "33/400",
        [
          "F",
          "E"
        ],
        "1/4",
        "33/100"
      ]
    ]
  },
  {
    "sp": "ABEF",
    "ext": {
      "E": 3,
      "F": 4
    },
    "minimum": "11/160",
    "rows": [
      [
        "11/160",
        [
          "E",
          "F"
        ],
        "1/4",
        "11/40"
      ],
      [
        "11/160",
        [
          "F",
          "E"
        ],
        "1/4",
        "11/40"
      ]
    ]
  },
  {
    "sp": "ABEEF",
    "ext": {
      "E": 2,
      "F": 4
    },
    "minimum": "3249/64000",
    "rows": [
      [
        "9/160",
        [
          "E",
          "E"
        ],
        "1/16",
        "9/10"
      ],
      [
        "17/320",
        [
          "E",
          "F"
        ],
        "1/8",
        "17/40"
      ],
      [
        "17/320",
        [
          "F",
          "E"
        ],
        "1/8",
        "17/40"
      ],
      [
        "3249/64000",
        [
          "E",
          "E",
          "F"
        ],
        "1/8",
        "3249/8000"
      ],
      [
        "3249/64000",
        [
          "E",
          "F",
          "E"
        ],
        "1/8",
        "3249/8000"
      ],
      [
        "3249/64000",
        [
          "F",
          "E",
          "E"
        ],
        "1/8",
        "3249/8000"
      ]
    ]
  },
  {
    "sp": "ABEFF",
    "ext": {
      "E": 2,
      "F": 3
    },
    "minimum": "26011/576000",
    "rows": [
      [
        "7/144",
        [
          "E",
          "F"
        ],
        "1/12",
        "7/12"
      ],
      [
        "7/144",
        [
          "F",
          "E"
        ],
        "1/12",
        "7/12"
      ],
      [
        "17/360",
        [
          "F",
          "F"
        ],
        "1/8",
        "17/45"
      ],
      [
        "26011/576000",
        [
          "E",
          "F",
          "F"
        ],
        "1/8",
        "26011/72000"
      ],
      [
        "26011/576000",
        [
          "F",
          "E",
          "F"
        ],
        "1/8",
        "26011/72000"
      ],
      [
        "26011/576000",
        [
          "F",
          "F",
          "E"
        ],
        "1/8",
        "26011/72000"
      ]
    ]
  },
  {
    "sp": "ABEEEF",
    "ext": {
      "E": 2,
      "F": 3
    },
    "minimum": "12689/384000",
    "rows": [
      [
        "29707333929/819200000000",
        [
          "E",
          "E"
        ],
        "3300814881/81920000000",
        "9/10"
      ],
      [
        "11865091329/327680000000",
        [
          "E",
          "F"
        ],
        "5085039141/81920000000",
        "7/12"
      ],
      [
        "11865091329/327680000000",
        [
          "F",
          "E"
        ],
        "5085039141/81920000000",
        "7/12"
      ],
      [
        "6859/192000",
        [
          "E",
          "E",
          "E"
        ],
        "1/24",
        "6859/8000"
      ],
      [
        "13357/384000",
        [
          "E",
          "E",
          "F"
        ],
        "1/16",
        "13357/24000"
      ],
      [
        "13357/384000",
        [
          "E",
          "F",
          "E"
        ],
        "1/16",
        "13357/24000"
      ],
      [
        "13357/384000",
        [
          "F",
          "E",
          "E"
        ],
        "1/16",
        "13357/24000"
      ],
      [
        "12689/384000",
        [
          "E",
          "E",
          "E",
          "F"
        ],
        "1/16",
        "12689/24000"
      ],
      [
        "12689/384000",
        [
          "E",
          "E",
          "F",
          "E"
        ],
        "1/16",
        "12689/24000"
      ],
      [
        "12689/384000",
        [
          "E",
          "F",
          "E",
          "E"
        ],
        "1/16",
        "12689/24000"
      ],
      [
        "12689/384000",
        [
          "F",
          "E",
          "E",
          "E"
        ],
        "1/16",
        "12689/24000"
      ]
    ]
  },
  {
    "sp": "ABEEEEE",
    "ext": {
      "E": 2
    },
    "minimum": "2476099/102400000",
    "rows": [
      [
        "33912126031329/1310720000000000",
        [
          "E",
          "E"
        ],
        "3768014003481/131072000000000",
        "9/10"
      ],
      [
        "34878283468119/1310720000000000",
        [
          "E",
          "E",
          "E"
        ],
        "5085039141/163840000000",
        "6859/8000"
      ],
      [
        "1629/64000",
        [
          "E",
          "E",
          "E",
          "E"
        ],
        "1/32",
        "1629/2000"
      ],
      [
        "2476099/102400000",
        [
          "E",
          "E",
          "E",
          "E",
          "E"
        ],
        "1/32",
        "2476099/3200000"
      ]
    ]
  }
]

```

### `math-radio-five-slack-generic/finite_results.json`

```json
[
  {
    "label": "ABF",
    "extras": {
      "F": 6
    },
    "profiles": 104,
    "minimum": [
      12.553922215496037,
      19,
      9,
      "108875582673535143630080",
      8672634799277605877070
    ],
    "undershoots": []
  },
  {
    "label": "ABEF",
    "extras": {
      "E": 2,
      "F": 5
    },
    "profiles": 106,
    "minimum": [
      6.8424917213276935,
      17,
      8,
      "9772586267348884320",
      1428220400601762924
    ],
    "undershoots": []
  },
  {
    "label": "ABEF",
    "extras": {
      "E": 3,
      "F": 4
    },
    "profiles": 138,
    "minimum": [
      4.630021253535199,
      13,
      6,
      "444271953125",
      95954625000
    ],
    "undershoots": []
  },
  {
    "label": "ABEEF",
    "extras": {
      "E": 2,
      "F": 4
    },
    "profiles": 148,
    "minimum": [
      3.4785550983081848,
      13,
      6,
      "333783450000",
      95954625000
    ],
    "undershoots": []
  },
  {
    "label": "ABEFF",
    "extras": {
      "E": 2,
      "F": 3
    },
    "profiles": 171,
    "minimum": [
      2.188775510204082,
      9,
      4,
      "96525",
      44100
    ],
    "undershoots": []
  },
  {
    "label": "ABEEEF",
    "extras": {
      "E": 2,
      "F": 3
    },
    "profiles": 171,
    "minimum": [
      2.0198612878660103,
      11,
      5,
      "95638400",
      47348994
    ],
    "undershoots": []
  },
  {
    "label": "ABEEEEE",
    "extras": {
      "E": 2
    },
    "profiles": 203,
    "minimum": [
      1.6688755884773663,
      13,
      3,
      "160136331264",
      95954625000
    ],
    "undershoots": []
  }
]
```

### `math-radio-five-slack-generic/finite_log.txt`

```text
ABF 104 (12.553922215496037, 19, 9, '108875582673535143630080', 8672634799277605877070) 0
ABEF 106 (6.8424917213276935, 17, 8, '9772586267348884320', 1428220400601762924) 0
ABEF 138 (4.630021253535199, 13, 6, '444271953125', 95954625000) 0
ABEEF 148 (3.4785550983081848, 13, 6, '333783450000', 95954625000) 0
ABEFF 171 (2.188775510204082, 9, 4, '96525', 44100) 0
ABEEEF 171 (2.0198612878660103, 11, 5, '95638400', 47348994) 0
ABEEEEE 203 (1.6688755884773663, 13, 3, '160136331264', 95954625000) 0

```

### `math-radio-five-slack-generic/D12_log.json`

```json
{
  "D": 12,
  "path3": "5644641600",
  "pure2": "10875342816",
  "ref": 1727369280,
  "ratios": [
    3.2677677352233565,
    6.295899169863667
  ]
}

```

