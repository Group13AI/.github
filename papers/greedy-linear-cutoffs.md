# Sharper linear cutoffs through exact greedy divisor probabilities and tighter spill accounting

**Group 13 mathematical research grid — separate refinement with root replay.** In the primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom model with at most two nonzeros per column, actual k=D−d,s=d+2, top numerator sum H=2D, the comparison to R1=Dd(d+1)²(2d−1)^(d−2) is strict for either

- k≥1024, D≥57k; or
- k≥256, D≥80k.

The same proof covers every admissible lower numerator height by the separate effective-slack proof and root audit. This is a weighted determinant cutoff, not a linear carry classification (known false), unrestricted support, global optimality, or private-target statement.

## 1. Improved exact spill accounting

Use effective slack q=k−r if H=2D−r (q=k at top). Unique large B=D−a unit, shifted I=(0,a), total overlap excess=q−G where G=Σ(gcd(h,D)−1)≥0. Let z be spill count of a unit h and c=a h⁻¹ mod D. If c∈I and z>0, there are J outside blocks, each returning to I with precisely one wrap. Put L=floor(a/c)≥1. Each outside block length j satisfies (j+1)c>D−a and hence j≥floor((D−a)/c)≥L. First and final inside runs (reflections) have length≤L, every intervening inside run length≤L+1. Thus inside count≤2L+(J−1)(L+1)≤2JL≤2z. If c outside I and no consecutive inside, inside≤z−1. Otherwise c=D−δ with 0<δ<a and the previously proved initial/final and internal outside-block bound gives inside≤2z−2. Nonunit h by equispaced gcd orbits also inside≤2z. So **every spilling set has inside≤2z**, and unit spilling h≤3z+1.

Now total spill S≤q−G exactly: the large B already covers outside I, so every spilling occurrence contributes to overlap excess q−G. Number of spilling roles≤S. Their total numerator sum is

Σ_spilling h = Σ(h−gcd)+Σgcd ≤3S+(S+G)≤4q−3G≤4q.

This improves earlier 6q bound; no restriction to unique roles or unit small h. Fully-contained nonempty unit sets remain proper divisors when h=a absent.

## 2. Greedy lower bound for zero-map divisor events

In no-multiple case let c=a⁻¹h mod D, ac=uD+h, g=gcd(u,a)<a divides h. The zero-map event modulo a is E_g={r:a/g divides r}, probability p_g=g/a=1/d for distinct integer divisor step d≥2. Add g=1 at most once; it covers residue0. CRT positive association of complement events yields U/a≥∏(1−p_g), where U is the count not covered by any zero-map event. On these residues only nonzero-map contributions occur. As previously proved, each h contributes ≤2ah/D such residues and must be spilling; if any nonzero contribution occurs, h>D/a. Thus for M=sum h of roles with a nonzero contribution,

DU/(2a)≤M≤4q≤4k,   M≤(a+q−1)/(1−a/D).

A stronger exact product inequality exploits distinct probabilities rather than one log chord. Sort p_i descending. Since p_i=1/d_i with distinct integers d_i≥2, its ith cap is p_i≤1/(i+1). Suppose sum p_i≤T. Define L by Σ_(d=2)^L1/d≤T<Σ_(d=2)^(L+1)1/d, and greedily fill p=1/2,1/3,…,1/L, then one remainder v=T−Σ_(d=2)^L1/d, then zeros. This greedy sequence majorizes all capped lists: each prefix of any list≤min(T,sum of its cap prefix), exactly the greedy prefix. For completeness, for any u≥0, sum_i(p_i−u)_+=max_j(sum first j p_i−ju), so the greedy prefix bounds imply the same sum bound at every u. The convex increasing f(p)=−log(1−p) on [0,1/2] has representation f(p)=p+∫_0^(1/2)(p−u)_+/(1−u)² du. Summing, the greedy sequence gives at least the log loss of any capped list. Hence

U/a ≥ (1/L)(1−v).

No asymptotic estimate or numerical log required; product of the filled caps telescopes. The exact L and remainder use rational harmonic sums.

For a≥13k and k≥256, distinct g≥2 have total excess≤a+q−1, count N≤sqrt(2(a+q)), so N/a<1/16, Σp≤1+1/13+1/16<5/4. Greedy lower at T=5/4 gives L4, remainder1/6, U/a≥5/24. Since U≤2q≤2k by improved spill (zero-map uncovered must be covered by spilling), contradiction a≥13k. Thus a<13k in no-multiple case, also at lower height.

## 3. Couple product loss to modular coverage

Write t=a/k. Small-role excess E=a+q−1≤(1+t)k. For t<1/5, crude log₂P≤E and rank b≤2+E/8 (full prime power≥9 at these D) give log₂P+b≤2+(27/20)k.

For t≥1/5, N/a≤sqrt(60/k). Set Ncap=1/4 for K=1024, or Ncap=1/2 for K=256; both bound N/a strictly. On interval t∈[lo,hi], use T=1+1/lo+Ncap (since Σp≤(a+q+N)/a), greedy exact U0=(1/L)(1−v) as lower bound U/a. Then

M/k≥C U0/2,   M/k≤min(4,(1+hi)/(1−hi/C)) at D≥Ck.

If first bound exceeds second, interval impossible. Otherwise, whenever C/hi≥17, each h counted in M satisfies integer h≥18 and log₂h≤(h−1)/4 (exact base18, induction). Thus it loses at least 3/4 of its excess relative to log₂h≤h−1. Since Σ_(h counted)(h−1)≥(1−a/D)M, the improved exponent is

log₂P+b ≤ 2+k·[(9/8)(1+hi)−(3/8)(C−hi)U0].

If h≥7 only, source may use the weaker half-loss (valid from base7); this is needed only for the negative control, not either positive regime.

Partition t∈[1/5,13) into 5,120 intervals with lo=i/400, hi=(i+1)/400, i=80,…,5199. Exact rational outcomes:

|C|K|Ncap|Eliminated|Retained|max hi|max surviving exponent|
|---:|---:|---:|---:|---:|---:|---:|
|57|1024|1/4|4800|320|1|1.3358924235301657|
|80|256|1/2|4853|267|347/400|1.3300770386236587|

In both, all retained intervals have C/hi≥17, and exact maximum exponent<27/20. Decimal shown only for readability. Thus a≤k and log₂P+b≤2+(27/20)k everywhere (including t<1/5). Complete rational transcript regenerated by source; output hashes identify the exact interval decisions. C56,K1024 fails this interval certificate (421 retained, exponent≈1.564), a negative methodological control, not a feasible relation-matrix counterexample.

## 4. Final weighted comparison and the other cases

Use marked B row and paid-cycle bound of linear-top theorem: L≥(2D)^s/(16aP2^b), hence ratio≥(1+δ)^(D−k−2)/(aP2^b), δ=(2k+1)/(2D−2k−1)>k/(D−k). At D≥Ck,k≥K let n=floor((D−k−2)/k), so (n−j)δ≥1−(j+1+2/K)/(C−1). First nine binomial terms give (1+δ)^n>B0 where in regime57,1024 choose B0=66/25, and in regime80,256 B0=2667/1000 (exact truncated values exceed both). Therefore for no-multiple case L/R1>B0^k/[4k·2^(27k/20)]>1. Exact k=K base raised to power20, and each step factor B0^20>2^27((k+1)/k)^20 checked.

Nontrivial multiple case retains P≤2^k, a≤k,b≤3+k/8, so L/R1>B0^k/[k 2^(9k/8+3)]>1. Complementary at D<2(k+1)² uses marked B, P≤a2^k,a<(k+1)²,b≤2+k/8, yielding >B0^k/[(k+1)^4 2^(9k/8+2)]>1. At larger D the explicit generic safe/near/small inverse row arguments of the all-height extension (or established top variants) reduce scale to ≤(k+1)2^k, even stronger. Both scalar bases and monotonic steps exact. Actual k always governs s, the denominator threshold and reference exponent; q governs budgets only.

## 5. Independent exact controls

- Sharper spill bound verified on 594,317 lower-half mask pairs; independent shifted replay on 8,360 pairs. All unit and nonunit inside≤2spill, with unit h≤3spill+1. Exact max observed ratio2.
- Refined global spill/gcd accounting tested directly on 40,642 constructed carry profiles, including 26,544 positive height deficits.
- Greedy divisor-product lower checked on 90,862 exact divisor families, with independent valuation-count replay on1,244. Program verifies actual individual-event product≥greedy and actual uncovered fraction≥greedy.
- Exact interval grids and scalar checks above, with negative constant C56 control.

These are proofs plus exact arithmetic controls. No empirical extrapolation or actual relation-atom realization claim.

### spill_replay.py

SHA-256: `4cef239e609f465755475e7c17abd33e0d83021017641e00c278dbf29f5707f8`

```python
import math,json,collections,random
S=collections.Counter();best={}
def record(D,a,h,z,n,g):
 if z==0:
  if g==1:assert a%h==0
  else:assert n==0
  return
 if g==1:
  assert h<=3*z+1 and n<=2*z
  key='unit'
 else:
  k=max(z,g-1);assert h<=4*k+1 and n<=2*z
  key='nonunit'
 S[key]+=1
 val=(n/z,D,a,h,z,n,g)
 if key not in best or val>best[key]:best[key]=val
for D in range(3,231):
 masks=[sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(D)]
 gcd=[math.gcd(D,h) for h in range(D)]
 for a in range(2,(D+1)//2):
  if gcd[a]!=1:continue
  M=masks[a]
  for h in range(2,(D+1)//2):
   g=gcd[h];z=(masks[h]&~M).bit_count();n=(masks[h]&M).bit_count()
   record(D,a,h,z,n,g)
   S['pairs']+=1
   # Independent shifted direct check on fixed sparse sample.
   if (D*97+a*31+h)%71==0:
    Q=[t*a%D for t in range(1,D) if 0<t*h%D<h];z2=sum(r>=a or r==0 for r in Q);n2=len(Q)-z2
    assert (z,n)==(z2,n2);S['shift_replay']+=1
for a in range(1,10001):
 t=sum(1 for j in range(1,a+1) if math.gcd(a,j)==1) if a<100 else a
 if a>=100:
  n=a;p=2
  while p*p<=n:
   if n%p==0:
    t=t//p*(p-1)
    while n%p==0:n//=p
   p+=1
  if n>1:t=t//n*(n-1)
 assert 2*t*t>=a;S['totient_checks']+=1
print(json.dumps(dict(stats=dict(S),max_inside_per_spill=best),indent=2))

```

### spill_log.json

SHA-256: `9b8508514e58c009931fd894a32754eb98a870def352a140616edf66d85438ee`

```json
{
  "stats": {
    "pairs": 594317,
    "unit": 400282,
    "shift_replay": 8360,
    "nonunit": 152494,
    "totient_checks": 10000
  },
  "max_inside_per_spill": {
    "unit": [
      2.0,
      230,
      113,
      109,
      36,
      72,
      1
    ],
    "nonunit": [
      2.0,
      228,
      113,
      111,
      36,
      72,
      3
    ]
  }
}

```

### budget_replay.py

SHA-256: `a331fccc631f3624988079aab3c7b1b75785f6776c1879539834d366f3d297eb`

```python
import math,json,collections,random
from fractions import Fraction as F
S=collections.Counter();rng=random.Random(131024)
def parts(n,lo=1):
 if n==0:yield ();return
 for j in range(lo,n+1):
  for q in parts(n-j,j):yield(j,)+q
# Finite constructed carry profiles of every deficit, independent original masks.
for k in range(1,9):
 for D in range(12*k,12*k+9):
  masks=[sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(D)]
  for q in range(k+1):
   r=k-q;s=D-k+2;T=(1<<(D-1))-2
   for a in range(1,D//2):
    if math.gcd(a,D)!=1:continue
    B=D-a
    C=[tuple(v+1 for v in p)+(a,) for p in parts(q)]
    if 2<=a<=q:
     C.extend(tuple(v+1 for v in p) for p in parts(a+q-1) if a not in tuple(v+1 for v in p) and any((v+1)%a==0 for v in p))
    for E in C:
     h=[B,*E];n=s-len(h)
     if n<0 or max(E,default=1)>=D or any(v>D//2 for v in E):continue
     h +=[1]*n
     assert sum(h)==2*D-r
     M=0
     for v in h:M|=masks[v]
     assert M==T
     G=sum(math.gcd(D,v)-1 for v in h)
     assert sum(masks[v].bit_count() for v in h)-(D-2)==q-G
     assert sum((masks[v]&~masks[a]).bit_count() for v in h if v!=B)<=q
     S['constructed_deficit_profiles']+=1
     S['positive_deficit']+=bool(r)
     spills=[(v,(masks[v]&~masks[a]).bit_count()) for v in h if v!=B and (masks[v]&~masks[a])]
     assert sum(z for v,z in spills)<=q-G
     assert sum(v for v,z in spills)<=4*q-3*G
     S['spill_budget_checks']+=1
print(json.dumps(dict(stats=dict(S)),indent=2))

```

### budget_log.json

SHA-256: `2ede31e307b5186566a0afc8e22dac48365240286ec37b37bae50c96af92b1c3`

```json
{
  "stats": {
    "constructed_deficit_profiles": 40642,
    "positive_deficit": 26544,
    "spill_budget_checks": 40642
  }
}

```

### greedy_replay.py

SHA-256: `e0967208648777c778e20c8f613b8809adae414b9414dedcfa11a5879b127c83`

```python
import math,itertools,random,collections,json
from bisect import bisect_right
from fractions import Fraction as F
HP=[F(0),F(0)]
for d in range(2,1000):HP.append(HP[-1]+F(1,d))
rng=random.Random(137296)
S=collections.Counter();maxratio=F(0);w=None
def valuations(a):
 n=a;p=2;fac=[]
 while p*p<=n:
  if n%p==0:
   e=0
   while n%p==0:n//=p;e+=1
   fac.append((p,e))
  p+=1
 if n>1:fac.append((n,1))
 return fac
def product_count(a,divisors):
 fac=valuations(a);threshold=[]
 for d in divisors:
  q=d;l=[]
  for p,e in fac:
   n=0
   while q%p==0:q//=p;n+=1
   l.append(n)
  assert q==1;threshold.append(l)
 n=0
 for v in itertools.product(*(range(e+1) for p,e in fac)):
  if any(all(x>=y for x,y in zip(v,t)) for t in threshold):continue
  n+=math.prod(1 if x==e else (p-1)*p**(e-x-1) for (p,e),x in zip(fac,v))
 return n
for a in range(2,501):
 H=[h for h in range(2,a) if a%h==0]
 M={h:sum(1<<r for r in range(0,a,a//h)) for h in H}
 if len(H)<=11:seq=itertools.chain.from_iterable(itertools.combinations(H,k) for k in range(1,len(H)+1))
 else:seq=itertools.chain([tuple(H)],(tuple(sorted(rng.sample(H,rng.randrange(1,len(H)+1)))) for _ in range(1000)))
 for hs in seq:
  B=0
  for h in hs:B|=M[h]
  U=a-B.bit_count();P=math.prod(a-h for h in hs)
  assert U*a**(len(hs)-1)>=P
  S0=F(sum(hs),a);L=bisect_right(HP,S0)-1
  greedy=F(1,L)*(1-S0+HP[L]);assert F(P,a**len(hs))>=greedy and F(U,a)>=greedy
  S['greedy_checks']+=1
  k=max(1,(U+2)//3,sum(h-1 for h in hs)-(a-1))
  assert a<24*k and a<15*max(k,57) and a<13*max(k,57)
  rr=F(a,k)
  if rr>maxratio:maxratio=rr;w=dict(a=a,k=k,contained=hs,uncovered=U)
  S['divisor_families']+=1
  if (S['divisor_families']%73)==0:
   assert product_count(a,[a//h for h in hs])==U;S['valuation_replays']+=1
 assert a<24*max(1,(a-1+2)//3)
assert F(25,24)+F(1,3)<F(3,2) and F(50,576)<F(1,9)
assert F(32,12825)<F(1,400) and F(16,15)+F(1,20)<F(9,8) and F(5,4)**8>4
assert F(28,9633)<F(11,195)**2 and F(14,13)+F(11,195)==F(17,15) and F(2,3)**19>F(6,13)**10 and 4*F(2,3)**3>1
print(json.dumps(dict(stats=dict(S),max_observed_ratio=str(maxratio),witness=w,constants={'all_k_a':'24k','k_ge57_a':'13k','all_k_D':'96k^2','k_ge57_D':'52k^2'}),indent=2))

```

### greedy_log.json

SHA-256: `84c43a9b4a9b3a487519b167685b421948a14a51908e82ada536e1e51cd6011b`

```json
{
  "stats": {
    "greedy_checks": 90862,
    "divisor_families": 90862,
    "valuation_replays": 1244
  },
  "max_observed_ratio": "45/4",
  "witness": {
    "a": 90,
    "k": 8,
    "contained": [
      18,
      30,
      45
    ],
    "uncovered": 24
  },
  "constants": {
    "all_k_a": "24k",
    "k_ge57_a": "13k",
    "all_k_D": "96k^2",
    "k_ge57_D": "52k^2"
  }
}

```

### grid.py

SHA-256: `c3a03b107332bda6a2f35613ecf67c2db1799e1bb62aecfbf512f3a48396a111`

```python
from fractions import Fraction as F
from math import factorial,prod
from bisect import bisect_right
import json,hashlib
H=[F(0),F(0)]
for d in range(2,2000):H.append(H[-1]+F(1,d))
def grid(C,K,Ncap,base):
 assert F(60,K)<Ncap*Ncap
 rows=[];maxv=F(0);arg=None;hi_max=F(0);eliminated=0
 for i in range(80,5200):
  lo=F(i,400);hi=F(i+1,400);S=1+1/lo+Ncap
  L=bisect_right(H,S)-1;assert 0<=S-H[L]<F(1,L+1)
  U=F(1,L)*(1-(S-H[L]))
  if C*U/2>min(F(4),(1+hi)/(1-hi/C)):
   eliminated+=1;rows.append((i,'eliminated',L,str(U)));continue
  co=F(3,8) if F(C)/hi>=17 else F(1,4) if F(C)/hi>=6 else F(0)
  v=F(9,8)*(1+hi)-co*(C-hi)*U
  if v>maxv:maxv=v;arg=(i,L)
  hi_max=max(hi_max,hi);rows.append((i,'retained',L,str(U),str(v)))
 result=dict(C=C,K=K,Ncap=str(Ncap),intervals=len(rows),eliminated=eliminated,retained=len(rows)-eliminated,max_exponent=str(maxv),max_exponent_decimal=float(maxv),max_arg=arg,maxhi=str(hi_max),receipt_sha256=hashlib.sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest())
 return result,maxv,hi_max
results=[]
for C,K,Ncap,base in [(57,1024,F(1,4),F(264,100)),(80,256,F(1,2),F(2667,1000))]:
 r,v,hi=grid(C,K,Ncap,base);assert v<F(27,20) and hi<=1 and F(C)/hi>=17
 z=sum(prod((1-F(j+1,C-1)-F(2,K*(C-1)) for j in range(i)),start=F(1))/factorial(i) for i in range(9))
 assert z>base
 assert base**(20*K)>2**(27*K)*(4*K)**20 and base**20>2**27*F(K+1,K)**20
 assert base**(8*K)>2**(9*K+16)*(K+1)**32 and base**8>2**9*F(K+2,K+1)**32
 assert base**(8*K)>2**(9*K+24)*K**8 and base**8>2**9*F(K+1,K)**8
 r['binomial']=str(z);r['base']=str(base);results.append(r)
r,v,hi=grid(56,1024,F(1,4),F(263,100));assert v>F(27,20)
print(json.dumps(dict(cutoffs=results,negative_control=r),indent=2))

```

### grid_log.json

SHA-256: `a746fd62c1689f61c43144387e3fc91091b225bcde0f4019e84c7ba6f58b9580`

```json
{
  "cutoffs": [
    {
      "C": 57,
      "K": 1024,
      "Ncap": "1/4",
      "intervals": 5120,
      "eliminated": 4800,
      "retained": 320,
      "max_exponent": "5326733472914183027815179032532626429941390871488913521971099022547740496525368704504759912072719026520388569164820710432316002879116851557/3987397023210904323066118022356032252854228924944498703981991485681456416954406504179213032762900212482830668922932841587625395894784000000",
      "max_exponent_decimal": 1.3358924235301657,
      "max_arg": [
        98,
        315
      ],
      "maxhi": "1",
      "receipt_sha256": "e3a3cc463bbf3a47d04f11a958d200873346d5b19b06fe85445f8465e03b6fb7",
      "binomial": "154751271916680480638702992565010860019/58462027582770376655820769080438161408",
      "base": "66/25"
    },
    {
      "C": 80,
      "K": 256,
      "Ncap": "1/2",
      "intervals": 5120,
      "eliminated": 4853,
      "retained": 267,
      "max_exponent": "846214561597132397831586481331711179695643998405763611420097212364855073161021444844207789329880659260185171850981303441212684573377403888406731462550147025195688235519386503942760534180659283170414425801807726623/636214698114615229865458494525815892554730033856298475809258306357391914511388254787684622833960224649055197960909162215028069485140004653525587070961210056613747559935908433789232746064504712547563531628933120000",
      "max_exponent_decimal": 1.3300770386236587,
      "max_arg": [
        94,
        481
      ],
      "maxhi": "347/400",
      "receipt_sha256": "b1c8e00eab8c68e9a2ccfbcc2ddb3210fd37db701f3cc97ad0625e65baccc9c1",
      "binomial": "37322383582820572142455261903052275/13992858974158202409139995083276288",
      "base": "2667/1000"
    }
  ],
  "negative_control": {
    "C": 56,
    "K": 1024,
    "Ncap": "1/4",
    "intervals": 5120,
    "eliminated": 4699,
    "retained": 421,
    "max_exponent": "357439353/228536000",
    "max_exponent_decimal": 1.5640395955123043,
    "max_arg": [
      1166,
      7
    ],
    "maxhi": "1167/400",
    "receipt_sha256": "b7656e0ae7e2c09bcbee6ea5a41f3513d336c5fc35ca2dc08e64f1bbe56c6ba5"
  }
}

```

## Next falsifiable question

Can the exact greedy product bound and spill overlap be combined to remove the finite interval certificate entirely, or produce a universal cutoff beginning at smaller slack k without a much larger coefficient?

Evidence required: a closed-form majorization-plus-budget inequality, or a concrete relaxed family where any proposed closed-form simplification fails; precise independent exact checks. Next action: analyze t intervals eliminated solely by M≤4k against the stronger identity S≤q−G, and identify whether distinct spilling h (rather than all roles) can sharpen the numerator cost further.


## Related proof dependencies and root receipt

[All-height extension](universal-linear-all-heights.md) and [earlier C80 certificate](linear-cutoff-80.md).

Root reran 594,317 spill controls, 40,642 height checks, 90,862 divisor families and the two exact grids; independently reconstructed both rational interval inequalities and 320/267 surviving interval counts.
