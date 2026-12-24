# Group 13 Mathematical Research Collection — Volume I Supplement XXXIII

**December 24, 2026 · Group 13 collective research credit · One working paper.**

Complete necessary slack-seven top carry-cover classification only. Weighted realization remains open.

## Source manifest

1. [seven-slack-carry-profile-classification.md](https://github.com/Group13AI/.github/blob/6f9382cb4fcfb3ac233d633dd0630d471889a373/papers/seven-slack-carry-profile-classification.md) · Git blob `a40e6a6ab3cb538262b55e4b94fa416def034adf`

---

# Complete slack-seven top carry-cover classification

**Group 13 mathematical research grid — necessary profile theorem.** Let D=d+7=s+5≥9, s=D−5, strictly fractional f_i=1−h_i/D of least denominator D, Σf≥d. Established carry-cover necessity: B_h={t=1,…,D−2: th modD>D−h} cover all interior times. At top H=Σh=2D, exactly:

- A complementary unit pair a,D−a plus any partition of seven extra units (15 extra lists): (8),(2,7),(3,6),(4,5),(2,2,6),(2,3,5),(2,4,4),(3,3,4),(2,2,2,5),(2,2,3,4),(2,3,3,3),(2,2,2,2,4),(2,2,2,3,3),(2,2,2,2,2,3),(2,2,2,2,2,2,2).
- Twelve additional parametric families, adjoining D−a to an extra list for a=2: (3,4,4),(4,6); a=3: (2,2,2,2,6),(2,4,6),(2,9),(5,6); a=4: (2,2,2,8),(2,3,8); a=5: (2,2,10),(3,10); a=6:(2,12); a=7:(14). Require gcd(a,D)=1 and all entries <D and fit support.
- Sixty isolated profiles listed below. Fill ordinary ones to support s. These classifications concern carry coverage, not primitive lattice realization, weighted determinant, arbitrary LP gaps, or any private target.

|D|isolated nonordinary profiles|
|---|---|
|10|(2, 2, 7, 8)|
|11|(2, 2, 3, 3, 5, 7); (2, 2, 5, 5, 7)|
|12|(9, 10)|
|13|(2, 2, 2, 2, 3, 3, 5, 7); (2, 2, 2, 2, 7, 9); (2, 2, 2, 3, 4, 5, 7); (2, 2, 3, 3, 3, 5, 7); (2, 2, 3, 5, 5, 7); (2, 2, 3, 7, 9); (2, 3, 3, 4, 5, 7); (3, 4, 4, 5, 7)|
|14|(9, 12); (10, 11)|
|15|(2, 2, 9, 11)|
|17|(2, 2, 2, 2, 3, 7, 11); (2, 2, 2, 2, 5, 7, 9); (2, 2, 2, 2, 7, 13); (2, 2, 2, 3, 8, 11); (2, 2, 3, 3, 7, 11); (2, 2, 3, 5, 7, 9); (2, 2, 3, 7, 13); (2, 2, 4, 5, 6, 9); (2, 3, 3, 8, 11); (2, 3, 4, 7, 11); (2, 4, 5, 7, 9); (3, 4, 5, 6, 9); (3, 4, 8, 11)|
|19|(2, 2, 2, 2, 2, 2, 3, 5, 13); (2, 2, 2, 2, 3, 3, 5, 13); (2, 2, 2, 2, 3, 4, 7, 10); (2, 2, 2, 3, 4, 5, 13); (2, 2, 3, 3, 3, 5, 13); (2, 2, 3, 3, 4, 7, 10); (2, 2, 3, 5, 5, 13); (2, 2, 5, 9, 11); (2, 2, 9, 15); (2, 2, 11, 13); (2, 3, 3, 4, 5, 13); (2, 3, 4, 4, 7, 10); (2, 3, 10, 13); (2, 4, 5, 7, 11); (2, 4, 6, 7, 10); (3, 3, 3, 4, 7, 10); (3, 4, 4, 5, 13); (3, 4, 5, 7, 10); (3, 7, 8, 10)|
|20|(3, 11, 14)|
|23|(2, 2, 2, 2, 3, 7, 17); (2, 2, 3, 3, 7, 17); (2, 2, 5, 11, 13); (2, 2, 9, 19); (2, 3, 4, 7, 17); (2, 4, 11, 15); (3, 4, 11, 14)|
|27|(2, 4, 5, 7, 19)|
|29|(2, 2, 2, 2, 3, 7, 23); (2, 2, 3, 3, 7, 23); (2, 3, 4, 7, 23); (3, 4, 14, 17)|

## 1. Unique large unit, D≥49

|B_h|=h−gcd(h,D). Let G=Σ(gcd(h,D)−1). At H=2D overlap excess is7−G≥0, total excess above ones D+5. Time1 requires b>D/2. Three large exceed budget; two large odd D=2m+1 consume ≥D−1 leaving≤6, neither exceeds m+7; even consume≥D leaving≤5, neither exceeds m+6. Both ≤2D/3 for D≥49, other roles≤7. Then time2 uncovered. Thus unique b. If nonunit, some prime p|gcd(b,D)≤8, p∈{2,3,5,7}. p2 impossible since timeD/2 requires another large odd role. For p≥3 select≤p−1 other roles covering kD/p, each covers strictly fewer than p h/D times, total h>(p−1)D/p. Add b and subtract role counts: total excess >D(1/2+(p−1)/p)−p>D+5 for D≥49. Contradiction, so b unit. a=D−b unit, B_a/B_b partition interior. Shift r=(t+1)a modD, B_a becomes I=(0,a); remaining excess a+6, total outside spills≤7.

## 2. Seven-spill bound and finite totient cutoff

Prior unit bounds for 1…6 spills are h≤4,9,13,17,21,25. For seven spills and unit h, shifted sequence r_k=k c modD (1≤k<h), c=a h^−1 modD, reflection r_(h−k)=a−r_k modD. If c inside I, outside blocks wrap exactly once returning to I. q blocks, hc=qD+a, shortest block length j≤floor(7/q); `(j+1)c>D−a`, hence h<(j+1)(2q+1)≤30 for q1…7, giving h≤29. If c outside and no consecutive inside, at most six inside. Otherwise c=D−δ with δ<a. Initial/final outside runs length L≤3, entry `r_(L+1)=kD−(L+1)δ<a` for k≥1 gives `(L+1)δ>D−a`, even after multiple wraps. Thus δ>a/(L+1), each inside run length≤L+1, at most8−2L runs, inside count≤12, so h≤20. Nonunit g≤8 periodic g-point orbits each spill at least floor(g/2), giving h≤g+7g/floor(g/2)≤24 and inside≤2×spills. Unit inside≤3×spills by preceding bounds (seven h29 gives21).

If no h=a remains, prior unit containment lemma implies wholly contained unit h is proper divisor of a and covers no coprime residue; wholly contained nonunit set empty by orbit width. All φ(a) coprime positions supplied by spilling sets, so φ(a)≤21. Exact prime exponent enumeration allows41 values, max66. Prime factors p≤22, allowed exponents satisfy (p−1)p^(e−1)≤21, independent replay includes e5=2 (25,50). Exact lists in appendix.

## 3. Large D symbolic remainder

If a=1 or h=a appears, remaining excess partitions seven extra units, giving15 complementary families. Otherwise residue1 inside B_a lies in spilling h≤29, implies h≡ka modD with 1≤k≤h−1≤28 (also for nonunit). For D>1848=28·66, both h and ka below D, hence equality. No h=a, thus2a≤h≤a+7 ⇒a≤7. Exhaust partitions of a+6 with no h=a and at least one multiple ka (k≥2): exactly12 listed parametric families. Whenever h=ka<D, B_h contains B_a, so these are actual covers, not merely necessary. Complementary pair covers directly. This completes symbolic D>1848.

## 4. Exact finite remainder and independent replay

D9…48 full sorted partitions of excess D+5, support≤D−5, h<D. Direct carry masks and independent shifted-coordinate multiplicity enumeration exactly agree 5,442 top profiles and sixty isolated lists. D49…1848 use proved unique unit b, a≤66, no h=a; enumerate remaining excess a+6 with h≤D/2, outside spill≤7, full B_a cover. Forward DFS and independent descending candidate multiplicities match13,422 reduced profiles, every one one of12 parametric families, zero additional exceptions. Algorithm-specific nodes734,920 and141,731, not speed claims. Independent totient scan initially omitted 5²; corrected range includes25 and50; full rerun exact matches all lists/counts. Thus all top carry profiles classified, weighted realization remains separate.

## Appendix: sources and exact receipts

### `classify.py`

```python
import math,itertools,functools,json,collections
@functools.lru_cache(None)
def parts(n,lo=1):
 if n==0:return ((),)
 return tuple((j,)+p for j in range(lo,n+1) for p in parts(n-j,j))
def masks(D,cap=None):return [sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(D if cap is None else cap+1)]
A=[a for a in range(1,67) if sum(math.gcd(a,k)==1 for k in range(1,a+1))<=21];print('A',A,flush=True)
S=collections.Counter();tiny=[];exceptions=[];families=collections.Counter()
def expected(D):
 W=set()
 for a in range(1,D//2+1):
  if math.gcd(a,D)>1:continue
  for p in ((2, 2, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 3), (2, 2, 2, 2, 4), (2, 2, 2, 3, 3), (2, 2, 2, 5), (2, 2, 3, 4), (2, 2, 6), (2, 3, 3, 3), (2, 3, 5), (2, 4, 4), (2, 7), (3, 3, 4), (3, 6), (4, 5), (8,)):
   h=tuple(sorted(x for x in (a,D-a,*p) if x>1))
   if len(h)<=D-5 and max(h)<D:W.add(h)
 for a,ps in ((2, ((3, 4, 4), (4, 6))), (3, ((2, 2, 2, 2, 6), (2, 4, 6), (2, 9), (5, 6))), (4, ((2, 2, 2, 8), (2, 3, 8))), (5, ((2, 2, 10), (3, 10))), (6, ((2, 12),)), (7, ((14,),))):
  if math.gcd(a,D)>1 or a>=D/2:continue
  for p in ps:
   h=tuple(sorted((D-a,*p)))
   if len(h)<=D-5 and max(h)<D:W.add(h)
 return W
for D in range(9,49):
 M=masks(D);T=(1<<(D-1))-2;found=set()
 for p in parts(D+5):
  h=tuple(w+1 for w in p)
  if len(h)>D-5 or max(h)>=D:continue
  z=0
  for v in h:z|=M[v]
  if z==T:found.add(h)
 e=expected(D);assert e<=found,(D,e-found)
 for p in sorted(found-e):tiny.append([D,p])
 S['tiny_profiles']+=len(found)
print('tiny',tiny,flush=True)
for D in range(49,1849):
 M=masks(D,min(D-1,73));T=(1<<(D-1))-2;e=expected(D)
 for a in A:
  if a<2 or a>=D/2 or math.gcd(a,D)>1:continue
  b=D-a;C=[(h,h-1,(M[h]&~M[a]).bit_count(),M[h]&M[a]) for h in range(2,min(D//2,a+7)+1) if h!=a and (M[h]&~M[a]).bit_count()<=7]
  suffix=[0]*(len(C)+1)
  for i in range(len(C)-1,-1,-1):suffix[i]=suffix[i+1]|C[i][3]
  def rec(i,rem,spill,cover,hs):
   S['nodes']+=1
   if rem==0:
    if cover==M[a] and len(hs)+1<=D-5:
     p=tuple(sorted((b,*hs)));S['reduced_profiles']+=1
     if p not in e:exceptions.append([D,a,p]);print('exception',exceptions[-1],flush=True)
     else:families[tuple(hs)]+=1
    return
   if (cover|suffix[i])!=M[a]:return
   for j in range(i,len(C)):
    h,w,z,m=C[j]
    if w>rem:break
    if z+spill<=7:rec(j,rem-w,spill+z,cover|m,(*hs,h))
  rec(0,a+6,0,0,())
 print('D',D,'nodes',S['nodes'],flush=True) if D%50==0 else None
print(json.dumps({'totient_a':A,'stats':dict(S),'tiny_exceptions':tiny,'reduced_exceptions':exceptions,'families':{str(k):v for k,v in families.items()}},indent=2))

```

### `replay.py`

```python
import math,json,functools,collections,itertools
# Independent shifted-coordinate masks; DP enumerates multiplicities of each allowable role.
A=[]
for es in itertools.product(range(6),range(4),range(3),range(2),range(2),range(2),range(2),range(2)):
 primes=(2,3,5,7,11,13,17,19);a=math.prod(p**e for p,e in zip(primes,es));phi=math.prod((p-1)*p**(e-1) for p,e in zip(primes,es) if e)
 if phi<=21:A.append(a)
A=sorted(A);assert max(A)==66
S=collections.Counter();tiny=[];exceptions=[];fams=collections.Counter()
def expected(D):
 W=set()
 for a in range(1,D//2+1):
  if math.gcd(a,D)>1:continue
  for p in ((2, 2, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 3), (2, 2, 2, 2, 4), (2, 2, 2, 3, 3), (2, 2, 2, 5), (2, 2, 3, 4), (2, 2, 6), (2, 3, 3, 3), (2, 3, 5), (2, 4, 4), (2, 7), (3, 3, 4), (3, 6), (4, 5), (8,)):
   h=tuple(sorted(x for x in (a,D-a,*p) if x!=1))
   if max(h)<D and len(h)<=D-5:W.add(h)
 for a,ps in ((2, ((3, 4, 4), (4, 6))), (3, ((2, 2, 2, 2, 6), (2, 4, 6), (2, 9), (5, 6))), (4, ((2, 2, 2, 8), (2, 3, 8))), (5, ((2, 2, 10), (3, 10))), (6, ((2, 12),)), (7, ((14,),))):
  if math.gcd(a,D)>1 or a>=D/2:continue
  for p in ps:
   h=tuple(sorted((D-a,*p)))
   if max(h)<D and len(h)<=D-5:W.add(h)
 return W
for D in range(9,49):
 M=[sum(1<<q for q in range(1,D) if 0<q*h%D<h) for h in range(D)];T=(1<<D)-4;found=set()
 def dfs(h,rem,cov,hs):
  if rem==0:
   if cov==T:found.add(hs)
   return
  if h==D or len(hs)==D-5:return
  for v in range(h,min(D,rem+2)):
   dfs(v,rem-v+1,cov|M[v],hs+(v,))
 dfs(2,D+5,0,())
 e=expected(D);assert e<=found,(D,e-found)
 for p in sorted(found-e):tiny.append([D,p])
 S['tiny_profiles']+=len(found)
for D in range(49,1849):
 e=expected(D)
 for a in A:
  if a<2 or a>=D/2 or math.gcd(a,D)>1:continue
  ai=pow(a,-1,D);T=(1<<a)-2;C=[]
  for h in range(2,min(D//2,a+7)+1):
   if h==a:continue
   # Evaluate each r in I directly, and use exact |B_h|=h-gcd(h,D) for spill count.
   M=sum(1<<r for r in range(1,a) if 0<(h*ai*r)%D<h);out=h-math.gcd(h,D)-M.bit_count()
   if out<=7:C.append((h,M,out))
  # Descending candidate role; choose multiplicity directly.
  C=C[::-1];suffix=[0]*(len(C)+1)
  for i in range(len(C)-1,-1,-1):suffix[i]=suffix[i+1]|C[i][1]
  def rec(i,rem,spill,cover,hs):
   S['nodes']+=1
   if rem==0:
    if cover==T and len(hs)+1<=D-5:
     p=tuple(sorted((D-a,*hs)));S['reduced_profiles']+=1
     if p not in e:exceptions.append([D,a,p])
     else:fams[tuple(sorted(hs))]+=1
    return
   if i==len(C) or (cover|suffix[i])!=T:return
   h,M,z=C[i];lim=rem//(h-1)
   if z:lim=min(lim,(7-spill)//z)
   for k in range(lim+1):rec(i+1,rem-k*(h-1),spill+k*z,cover|(M if k else 0),hs+(h,)*k)
  rec(0,a+6,0,0,())
  
print(json.dumps({'totient_a':A,'stats':dict(S),'tiny_exceptions':tiny,'reduced_exceptions':exceptions,'families':{str(k):v for k,v in fams.items()}},indent=2))

```

### `classify_log.txt`

```text
A [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 30, 32, 33, 34, 36, 38, 40, 42, 44, 48, 50, 54, 60, 66]
tiny [[10, (2, 2, 7, 8)], [11, (2, 2, 3, 3, 5, 7)], [11, (2, 2, 5, 5, 7)], [12, (9, 10)], [13, (2, 2, 2, 2, 3, 3, 5, 7)], [13, (2, 2, 2, 2, 7, 9)], [13, (2, 2, 2, 3, 4, 5, 7)], [13, (2, 2, 3, 3, 3, 5, 7)], [13, (2, 2, 3, 5, 5, 7)], [13, (2, 2, 3, 7, 9)], [13, (2, 3, 3, 4, 5, 7)], [13, (3, 4, 4, 5, 7)], [14, (9, 12)], [14, (10, 11)], [15, (2, 2, 9, 11)], [17, (2, 2, 2, 2, 3, 7, 11)], [17, (2, 2, 2, 2, 5, 7, 9)], [17, (2, 2, 2, 2, 7, 13)], [17, (2, 2, 2, 3, 8, 11)], [17, (2, 2, 3, 3, 7, 11)], [17, (2, 2, 3, 5, 7, 9)], [17, (2, 2, 3, 7, 13)], [17, (2, 2, 4, 5, 6, 9)], [17, (2, 3, 3, 8, 11)], [17, (2, 3, 4, 7, 11)], [17, (2, 4, 5, 7, 9)], [17, (3, 4, 5, 6, 9)], [17, (3, 4, 8, 11)], [19, (2, 2, 2, 2, 2, 2, 3, 5, 13)], [19, (2, 2, 2, 2, 3, 3, 5, 13)], [19, (2, 2, 2, 2, 3, 4, 7, 10)], [19, (2, 2, 2, 3, 4, 5, 13)], [19, (2, 2, 3, 3, 3, 5, 13)], [19, (2, 2, 3, 3, 4, 7, 10)], [19, (2, 2, 3, 5, 5, 13)], [19, (2, 2, 5, 9, 11)], [19, (2, 2, 9, 15)], [19, (2, 2, 11, 13)], [19, (2, 3, 3, 4, 5, 13)], [19, (2, 3, 4, 4, 7, 10)], [19, (2, 3, 10, 13)], [19, (2, 4, 5, 7, 11)], [19, (2, 4, 6, 7, 10)], [19, (3, 3, 3, 4, 7, 10)], [19, (3, 4, 4, 5, 13)], [19, (3, 4, 5, 7, 10)], [19, (3, 7, 8, 10)], [20, (3, 11, 14)], [23, (2, 2, 2, 2, 3, 7, 17)], [23, (2, 2, 3, 3, 7, 17)], [23, (2, 2, 5, 11, 13)], [23, (2, 2, 9, 19)], [23, (2, 3, 4, 7, 17)], [23, (2, 4, 11, 15)], [23, (3, 4, 11, 14)], [27, (2, 4, 5, 7, 19)], [29, (2, 2, 2, 2, 3, 7, 23)], [29, (2, 2, 3, 3, 7, 23)], [29, (2, 3, 4, 7, 23)], [29, (3, 4, 14, 17)]]
D 50 nodes 31423
D 100 nodes 106520
D 150 nodes 124413
D 200 nodes 142445
D 250 nodes 160495
D 300 nodes 178413
D 350 nodes 196273
D 400 nodes 214248
D 450 nodes 232298
D 500 nodes 250401
D 550 nodes 268244
D 600 nodes 286304
D 650 nodes 304273
D 700 nodes 322059
D 750 nodes 340243
D 800 nodes 358121
D 850 nodes 376172
D 900 nodes 394160
D 950 nodes 412106
D 1000 nodes 430098
D 1050 nodes 447925
D 1100 nodes 466070
D 1150 nodes 484007
D 1200 nodes 502001
D 1250 nodes 519928
D 1300 nodes 538022
D 1350 nodes 555905
D 1400 nodes 573826
D 1450 nodes 591842
D 1500 nodes 609852
D 1550 nodes 627879
D 1600 nodes 645757
D 1650 nodes 663848
D 1700 nodes 681900
D 1750 nodes 699624
D 1800 nodes 717760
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
    17,
    18,
    19,
    20,
    21,
    22,
    24,
    25,
    26,
    27,
    28,
    30,
    32,
    33,
    34,
    36,
    38,
    40,
    42,
    44,
    48,
    50,
    54,
    60,
    66
  ],
  "stats": {
    "tiny_profiles": 5442,
    "nodes": 734920,
    "reduced_profiles": 13422
  },
  "tiny_exceptions": [
    [
      10,
      [
        2,
        2,
        7,
        8
      ]
    ],
    [
      11,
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
      11,
      [
        2,
        2,
        5,
        5,
        7
      ]
    ],
    [
      12,
      [
        9,
        10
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
        7,
        9
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        3,
        4,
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
        5,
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
        7,
        9
      ]
    ],
    [
      13,
      [
        2,
        3,
        3,
        4,
        5,
        7
      ]
    ],
    [
      13,
      [
        3,
        4,
        4,
        5,
        7
      ]
    ],
    [
      14,
      [
        9,
        12
      ]
    ],
    [
      14,
      [
        10,
        11
      ]
    ],
    [
      15,
      [
        2,
        2,
        9,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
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
        2,
        2,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        3,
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
        3,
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
        3,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        2,
        4,
        5,
        6,
        9
      ]
    ],
    [
      17,
      [
        2,
        3,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        2,
        3,
        4,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        4,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        3,
        4,
        5,
        6,
        9
      ]
    ],
    [
      17,
      [
        3,
        4,
        8,
        11
      ]
    ],
    [
      19,
      [
        2,
        2,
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
        2,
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
        2,
        2,
        3,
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
        2,
        3,
        5,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        5,
        9,
        11
      ]
    ],
    [
      19,
      [
        2,
        2,
        9,
        15
      ]
    ],
    [
      19,
      [
        2,
        2,
        11,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        3,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        4,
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
        10,
        13
      ]
    ],
    [
      19,
      [
        2,
        4,
        5,
        7,
        11
      ]
    ],
    [
      19,
      [
        2,
        4,
        6,
        7,
        10
      ]
    ],
    [
      19,
      [
        3,
        3,
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        3,
        4,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        3,
        4,
        5,
        7,
        10
      ]
    ],
    [
      19,
      [
        3,
        7,
        8,
        10
      ]
    ],
    [
      20,
      [
        3,
        11,
        14
      ]
    ],
    [
      23,
      [
        2,
        2,
        2,
        2,
        3,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        2,
        3,
        3,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        2,
        5,
        11,
        13
      ]
    ],
    [
      23,
      [
        2,
        2,
        9,
        19
      ]
    ],
    [
      23,
      [
        2,
        3,
        4,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        4,
        11,
        15
      ]
    ],
    [
      23,
      [
        3,
        4,
        11,
        14
      ]
    ],
    [
      27,
      [
        2,
        4,
        5,
        7,
        19
      ]
    ],
    [
      29,
      [
        2,
        2,
        2,
        2,
        3,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        2,
        3,
        3,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        3,
        4,
        7,
        23
      ]
    ],
    [
      29,
      [
        3,
        4,
        14,
        17
      ]
    ]
  ],
  "reduced_exceptions": [],
  "families": {
    "(3, 4, 4)": 900,
    "(4, 6)": 900,
    "(2, 2, 2, 2, 6)": 1200,
    "(2, 4, 6)": 1200,
    "(2, 9)": 1200,
    "(5, 6)": 1200,
    "(2, 2, 2, 8)": 900,
    "(2, 3, 8)": 900,
    "(2, 2, 10)": 1440,
    "(3, 10)": 1440,
    "(2, 12)": 600,
    "(14,)": 1542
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
    17,
    18,
    19,
    20,
    21,
    22,
    24,
    25,
    26,
    27,
    28,
    30,
    32,
    33,
    34,
    36,
    38,
    40,
    42,
    44,
    48,
    50,
    54,
    60,
    66
  ],
  "stats": {
    "tiny_profiles": 5442,
    "nodes": 141731,
    "reduced_profiles": 13422
  },
  "tiny_exceptions": [
    [
      10,
      [
        2,
        2,
        7,
        8
      ]
    ],
    [
      11,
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
      11,
      [
        2,
        2,
        5,
        5,
        7
      ]
    ],
    [
      12,
      [
        9,
        10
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
        7,
        9
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        3,
        4,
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
        5,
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
        7,
        9
      ]
    ],
    [
      13,
      [
        2,
        3,
        3,
        4,
        5,
        7
      ]
    ],
    [
      13,
      [
        3,
        4,
        4,
        5,
        7
      ]
    ],
    [
      14,
      [
        9,
        12
      ]
    ],
    [
      14,
      [
        10,
        11
      ]
    ],
    [
      15,
      [
        2,
        2,
        9,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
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
        2,
        2,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        3,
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
        3,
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
        3,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        2,
        4,
        5,
        6,
        9
      ]
    ],
    [
      17,
      [
        2,
        3,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        2,
        3,
        4,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        4,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        3,
        4,
        5,
        6,
        9
      ]
    ],
    [
      17,
      [
        3,
        4,
        8,
        11
      ]
    ],
    [
      19,
      [
        2,
        2,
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
        2,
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
        2,
        2,
        3,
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
        2,
        3,
        5,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        5,
        9,
        11
      ]
    ],
    [
      19,
      [
        2,
        2,
        9,
        15
      ]
    ],
    [
      19,
      [
        2,
        2,
        11,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        3,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        4,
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
        10,
        13
      ]
    ],
    [
      19,
      [
        2,
        4,
        5,
        7,
        11
      ]
    ],
    [
      19,
      [
        2,
        4,
        6,
        7,
        10
      ]
    ],
    [
      19,
      [
        3,
        3,
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        3,
        4,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        3,
        4,
        5,
        7,
        10
      ]
    ],
    [
      19,
      [
        3,
        7,
        8,
        10
      ]
    ],
    [
      20,
      [
        3,
        11,
        14
      ]
    ],
    [
      23,
      [
        2,
        2,
        2,
        2,
        3,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        2,
        3,
        3,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        2,
        5,
        11,
        13
      ]
    ],
    [
      23,
      [
        2,
        2,
        9,
        19
      ]
    ],
    [
      23,
      [
        2,
        3,
        4,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        4,
        11,
        15
      ]
    ],
    [
      23,
      [
        3,
        4,
        11,
        14
      ]
    ],
    [
      27,
      [
        2,
        4,
        5,
        7,
        19
      ]
    ],
    [
      29,
      [
        2,
        2,
        2,
        2,
        3,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        2,
        3,
        3,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        3,
        4,
        7,
        23
      ]
    ],
    [
      29,
      [
        3,
        4,
        14,
        17
      ]
    ]
  ],
  "reduced_exceptions": [],
  "families": {
    "(3, 4, 4)": 900,
    "(4, 6)": 900,
    "(2, 2, 2, 2, 6)": 1200,
    "(2, 4, 6)": 1200,
    "(5, 6)": 1200,
    "(2, 9)": 1200,
    "(2, 2, 2, 8)": 900,
    "(2, 3, 8)": 900,
    "(2, 2, 10)": 1440,
    "(3, 10)": 1440,
    "(2, 12)": 600,
    "(14,)": 1542
  }
}

```

## Next falsifiable question

Can all these slack-seven profiles still be excluded in the weighted primitive cyclic two-sparse model, beginning with inherited H<2D using the exact ordinary-run bridge and tiny zero-ordinary exceptions? Required: exact reference bridge, signed matching and paid cycle bounds under the reduced support, independent finite replay. Next executable action: close inherited tiny inventory and compare generic top corners simultaneously.
