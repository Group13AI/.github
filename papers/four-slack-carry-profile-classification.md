# Complete slack-four carry-cover classification by shifted residue bounds

**Group 13 mathematical research grid — necessary profile theorem.** Let d=s−2, D=d+4=s+2≥6, least denominator of primitive sharp-support fractional residual, `f_i=1−h_i/D`, `h_i∈{1,…,D−1}`, sum f≥d. Let H=Σh. The established necessary carry-cover condition is that the sets `B_h={t=1,…,D−2:th mod D>D−h}` cover all interior times. Lower H levels 2D−4,…,2D−1 have exactly previous zero/one/two/three-slack classifications (their carry identities are independent of ordinary-one count); retain only profiles fitting s=D−2 after filling ones. At top H=2D the complete list is:

1. complementary unit pair a,D−a plus extras partitioning four excess units: `{5}`, `{4,2}`, `{3,3}`, `{3,2,2}`, `{2,2,2,2}`;
2. additional parametric families `{3,4,D−2}`, `{6,D−2}` for odd D; `{2,6,D−3}` for D coprime3; `{8,D−4}` for odd D. Require all entries <D and fit support (including any overlaps already in family1);
3. sixteen isolated nonordinary lists:

|D|additional profiles|
|---|---|
|11| (2,2,2,5,7); (2,3,5,7) |
|13| (2,2,2,3,5,7); (2,3,3,5,7); (2,7,9); (3,4,5,7) |
|17| (2,3,7,11); (2,5,7,9); (2,7,13); (3,8,11) |
|19| (2,2,2,3,5,13); (2,3,3,5,13); (2,3,4,7,10); (3,4,5,13) |
|23| (2,3,7,17) |
|29| (2,3,7,23) |

Every listed profile meets carry cover; this is not realization of a primitive matrix, sparse quotient or positive dual. No live target data.

## 1. Large numerator unique and unit at D≥31

`|B_h|=h−gcd(h,D)`. Set G=Σ(gcd(h,D)−1). Then cover overlap excess is H−2D+4−G; hence H lies in five levels, G≤4. Top total excess above ones H−s=D+2. Time1 forces b>D/2. Three such roles exceed total excess for D≥31. If two, for odd D=2m+1 their combined excess≥2m=D−1, leaving≤3, so both≤m+4; even D=2m excess≥D leaving≤2, both≤m+3. Neither can exceed2D/3 for D≥31, remaining roles≤4, so time2 uncovered, contradiction. Thus unique b. If b nonunit, its gcd has prime p=2,3,5 (G≤4). For p2, time D/2 needs another odd h>D/2, contradiction. For p3/5, cover times kD/p (k=1,…,p−1) with at most p−1 selected roles other than b, which never covers these. A role h covers strictly fewer than p h/D such times (residue values are distinct multiples of D/p unless h divisible by p, then none). Thus selected sum h>(p−1)D/p, contributing excess > (p−1)D/p−(p−1). Add b−1>D/2−1 to get total >`D(1/2+(p−1)/p)−p>D+2` at D≥31, contradiction. Thus b unit, a=D−b unit<D/2, and B_a,B_b partition interior. Remaining numerator excess a+3, at most four total spill occurrences outside B_a because each contributes overlap with B_b.

## 2. Four-spill bound and totient reduction

Use shifted coordinate r=(t+1)a mod D; B_a is interval I=(0,a). A small unit h entirely contained has h|a by prior exact containment lemma; if h≠a it covers no r coprime to a, because its inside progression is multiples of a/h. Nonunit h with gcd g≥2 has g-point periodic orbits spaced D/g, and each orbit has at least floor(g/2) outsiders since width a<D/2. Hence nonunit contained sets are empty, and any spilling nonunit has `h−g≤g·4/floor(g/2)`, h≤15 (g=2…5). Its inside points number at most twice its spill count.

For spilling unit h, shifted sequence r_k=k c modD, k=1…h−1, c=a h^(-1) modD, and h c≡a; reflection r_(h−k)=a−r_k modD. Previous one/two/three spill bounds h≤4,9,13 apply. For four spills, if c∈I, first and last inside, and every outside block of j consecutive points traverses one wrap between inside neighbors: `(j+1)c>D−a`. If q outside blocks, h c=qD+a. Choose shortest block j≤floor(4/q), giving `h<(j+1)(qD+a)/(D−a)<(j+1)(2q+1)≤18`, so h≤17. If c outside I, first/last spill. If no two consecutive inside then at most three inside and h≤8. Otherwise c=D−δ with δ<a. The initial outside block length L≤2 by symmetry and total four spills. At entry r_(L+1) inside, `(L+1)δ<D` (otherwise since δ<D/2, the wrapped residue exceeds D/2), and `(L+1)δ>D−a`. Thus δ>(D−a)/3. Any consecutive inside run has ≤3 points, since `(length−1)δ<a`, and at most three such runs occur (first/last outside). This gives h≤14. So the universal unit bound h≤17 at four spills.

If no h=a remains, all φ(a) coprime residues in I must be covered by spilling sets. Unit sets with one/two/three/four spills have at most2,6,9,12 inside points respectively. Nonunit inside≤2 times spills, so with total≤4 spills, always φ(a)≤12. Enumerate primes p with p−1≤12 (2,3,5,7,11,13) and exponents limited by `p^(e−1)(p−1)≤12`. Exact list `1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,20,21,22,24,26,28,30,36,42`; hence a≤42.

## 3. All D>672 analytically

If a=1 or a appears among remaining roles, remaining excess partition gives obvious pair+extras. Otherwise residue1 in I must come from a spilling set h≤17, whether unit or nonunit. Shifted membership means `0<h a^(-1) modD<h`, i.e. `h≡k a modD` with 1≤k≤h−1≤16. For D>672=16·42 both terms below D, so h=ka. Since h≠a, h≥2a and h≤a+4 by excess budget; therefore a≤4. For a2, h4 leaves excess2 giving extra3 or2+2 (latter has a present and is obvious), h6 uses all. For a3,h6 leaves excess1, extra2. For a4,h8 uses all. These are exactly four additional parametric families. Multiples h=ka<D contain B_a (multiplying a residue r>D−a by k modulo D yields kr−(k−1)D>D−h), ensuring actual cover whenever listed roles fit. This also proves family cover for smaller D with valid b role and h<D; complement pairs always cover. 

## 4. Complete finite residual scan and independent replay

At D6…30 exhaustive integer partitions of total excess D+2, at most D−2 nonordinary entries and all h<D, directly compute carry masks and union. All 730 top profiles counted, sixteen outside families, exactly table above. At D31…672 use proved unique b and list of possible a≤42, restrict to no h=a, then enumerate remaining excess a+3 via sorted positive role multiplicities, h≤D/2 and total spill≤4, require cover of I. Primary carry mask DFS visited20,789,481 nodes and found1,391 reduced profiles, all in the four parametric families, counts321,321,428,321 respectively. Independent replay computes shifted masks on I directly using inverse a and exact set cardinality for spill; enumerates descending multiplicities with suffix-cover prune. It visits14,345 reduced states, independently finds same 730 tiny profiles, same sixteen exceptional lists, exactly same 1,391 reduced family profiles and no further exception. Both algorithms use exact integer arithmetic. This and large-D symbolic result close all carry profiles. Necessary carry-cover alone says nothing about primitive cyclic quotient or relation topology.

## Appendix: complete independent exact source and outputs

### `classify.py`

```python
import math,itertools,functools,json,collections
@functools.lru_cache(None)
def parts(n,lo=1):
 if n==0:return ((),)
 return tuple((j,)+p for j in range(lo,n+1) for p in parts(n-j,j))
def masks(D):return [sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(D)]
A=[a for a in range(1,43) if sum(math.gcd(a,k)==1 for k in range(1,a+1))<=12];print('A',A,flush=True)
S=collections.Counter();tiny=[];exceptions=[];families=collections.Counter()
def expected(D):
 W=set()
 for a in range(1,D//2+1):
  if math.gcd(a,D)>1:continue
  for p in ((5,),(2,4),(3,3),(2,2,3),(2,2,2,2)):
   h=tuple(sorted(x for x in (a,D-a,*p) if x>1))
   if len(h)<=D-2 and max(h)<D:W.add(h)
 for a,ps in ((2,((4,3),(4,2,2),(6,))),(3,((6,2),)),(4,((8,),))):
  if math.gcd(a,D)>1 or a>=D/2:continue
  for p in ps:
   h=tuple(sorted((D-a,*p)))
   if len(h)<=D-2 and max(h)<D:W.add(h)
 return W
for D in range(6,31):
 M=masks(D);T=(1<<(D-1))-2;found=set()
 for p in parts(D+2):
  h=tuple(w+1 for w in p)
  if len(h)>D-2 or max(h)>=D:continue
  z=0
  for v in h:z|=M[v]
  if z==T:found.add(h)
 e=expected(D);assert e<=found,(D,e-found)
 for p in sorted(found-e):tiny.append([D,p])
 S['tiny_profiles']+=len(found)
print('tiny',tiny,flush=True)
for D in range(31,673):
 M=masks(D);T=(1<<(D-1))-2;e=expected(D)
 for a in A:
  if a<2 or a>=D/2 or math.gcd(a,D)>1:continue
  b=D-a;C=[(h,h-1,(M[h]&~M[a]).bit_count(),M[h]&M[a]) for h in range(2,min(D//2,a+4)+1) if h!=a and (M[h]&~M[a]).bit_count()<=4]
  def rec(i,rem,spill,cover,hs):
   S['nodes']+=1
   if rem==0:
    if cover==M[a] and len(hs)+1<=D-2:
     p=tuple(sorted((b,*hs)));S['reduced_profiles']+=1
     if p not in e:exceptions.append([D,a,p]);print('exception',exceptions[-1],flush=True)
     else:families[tuple(hs)]+=1
    return
   for j in range(i,len(C)):
    h,w,z,m=C[j]
    if w>rem:break
    if z+spill<=4:rec(j,rem-w,spill+z,cover|m,(*hs,h))
  rec(0,a+3,0,0,())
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
 if phi<=12:A.append(a)
A=sorted(A);assert max(A)==42
S=collections.Counter();tiny=[];exceptions=[];fams=collections.Counter()
def expected(D):
 W=set()
 for a in range(1,D//2+1):
  if math.gcd(a,D)>1:continue
  for p in ((5,),(4,2),(3,3),(3,2,2),(2,2,2,2)):
   h=tuple(sorted(x for x in (a,D-a,*p) if x!=1))
   if max(h)<D and len(h)<=D-2:W.add(h)
 for a,ps in ((2,((4,3),(4,2,2),(6,))),(3,((6,2),)),(4,((8,),))):
  if math.gcd(a,D)>1 or a>=D/2:continue
  for p in ps:
   h=tuple(sorted((D-a,*p)))
   if max(h)<D and len(h)<=D-2:W.add(h)
 return W
for D in range(6,31):
 M=[sum(1<<q for q in range(1,D) if 0<q*h%D<h) for h in range(D)];T=(1<<D)-4;found=set()
 def dfs(h,rem,cov,hs):
  if rem==0:
   if cov==T:found.add(hs)
   return
  if h==D or len(hs)==D-2:return
  for v in range(h,min(D,rem+2)):
   dfs(v,rem-v+1,cov|M[v],hs+(v,))
 dfs(2,D+2,0,())
 e=expected(D);assert e<=found,(D,e-found)
 for p in sorted(found-e):tiny.append([D,p])
 S['tiny_profiles']+=len(found)
for D in range(31,673):
 e=expected(D)
 for a in A:
  if a<2 or a>=D/2 or math.gcd(a,D)>1:continue
  ai=pow(a,-1,D);T=(1<<a)-2;C=[]
  for h in range(2,min(D//2,a+4)+1):
   if h==a:continue
   # Evaluate each r in I directly, and use exact |B_h|=h-gcd(h,D) for spill count.
   M=sum(1<<r for r in range(1,a) if 0<(h*ai*r)%D<h);out=h-math.gcd(h,D)-M.bit_count()
   if out<=4:C.append((h,M,out))
  # Descending candidate role; choose multiplicity directly.
  C=C[::-1];suffix=[0]*(len(C)+1)
  for i in range(len(C)-1,-1,-1):suffix[i]=suffix[i+1]|C[i][1]
  def rec(i,rem,spill,cover,hs):
   S['nodes']+=1
   if rem==0:
    if cover==T and len(hs)+1<=D-2:
     p=tuple(sorted((D-a,*hs)));S['reduced_profiles']+=1
     if p not in e:exceptions.append([D,a,p])
     else:fams[tuple(sorted(hs))]+=1
    return
   if i==len(C) or (cover|suffix[i])!=T:return
   h,M,z=C[i];lim=rem//(h-1)
   if z:lim=min(lim,(4-spill)//z)
   for k in range(lim+1):rec(i+1,rem-k*(h-1),spill+k*z,cover|(M if k else 0),hs+(h,)*k)
  rec(0,a+3,0,0,())
  
print(json.dumps({'totient_a':A,'stats':dict(S),'tiny_exceptions':tiny,'reduced_exceptions':exceptions,'families':{str(k):v for k,v in fams.items()}},indent=2))

```

### `classify_log.txt`

```text
A [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 20, 21, 22, 24, 26, 28, 30, 36, 42]
tiny [[11, (2, 2, 2, 5, 7)], [11, (2, 3, 5, 7)], [13, (2, 2, 2, 3, 5, 7)], [13, (2, 3, 3, 5, 7)], [13, (2, 7, 9)], [13, (3, 4, 5, 7)], [17, (2, 3, 7, 11)], [17, (2, 5, 7, 9)], [17, (2, 7, 13)], [17, (3, 8, 11)], [19, (2, 2, 2, 3, 5, 13)], [19, (2, 3, 3, 5, 13)], [19, (2, 3, 4, 7, 10)], [19, (3, 4, 5, 13)], [23, (2, 3, 7, 17)], [29, (2, 3, 7, 23)]]
D 50 nodes 75737
D 100 nodes 1422439
D 150 nodes 3325596
D 200 nodes 4992994
D 250 nodes 6659945
D 300 nodes 8366936
D 350 nodes 10059834
D 400 nodes 11686782
D 450 nodes 13365361
D 500 nodes 15051644
D 550 nodes 16720748
D 600 nodes 18363290
D 650 nodes 20077988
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
    "tiny_profiles": 730,
    "nodes": 20789481,
    "reduced_profiles": 1391
  },
  "tiny_exceptions": [
    [
      11,
      [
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
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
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
        7,
        9
      ]
    ],
    [
      13,
      [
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
        3,
        7,
        11
      ]
    ],
    [
      17,
      [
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
        7,
        13
      ]
    ],
    [
      17,
      [
        3,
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
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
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
        5,
        13
      ]
    ],
    [
      23,
      [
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
        3,
        7,
        23
      ]
    ]
  ],
  "reduced_exceptions": [],
  "families": {
    "(3, 4)": 321,
    "(6,)": 321,
    "(2, 6)": 428,
    "(8,)": 321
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
    "tiny_profiles": 730,
    "nodes": 14345,
    "reduced_profiles": 1391
  },
  "tiny_exceptions": [
    [
      11,
      [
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
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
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
        7,
        9
      ]
    ],
    [
      13,
      [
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
        3,
        7,
        11
      ]
    ],
    [
      17,
      [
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
        7,
        13
      ]
    ],
    [
      17,
      [
        3,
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
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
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
        5,
        13
      ]
    ],
    [
      23,
      [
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
        3,
        7,
        23
      ]
    ]
  ],
  "reduced_exceptions": [],
  "families": {
    "(3, 4)": 321,
    "(6,)": 321,
    "(2, 6)": 428,
    "(8,)": 321
  }
}

```
