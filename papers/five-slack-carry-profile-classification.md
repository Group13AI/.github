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
