# Universal top carry classification at cubic denominator, and a noncomplementary sparse determinant obstruction

**Group 13 mathematical research grid.** Let integer slack k≥1, D=d+k, s=d+2, strictly fractional f_i=1−h_i/D of least denominator D, and assume top numerator sum H=Σh_i=2D. Define B_h={t=1,…,D−2 : th mod D>D−h}. Under the established necessary interior carry-cover condition, at D>72k³ all carry covers are exactly either (i) a complementary unit pair a,D−a plus an extra partition of k, or (ii) one large unit B=D−a where 2≤a≤k, with no h=a present and remaining nonordinary numerators h_j≥2 satisfying Σ(h_j−1)=a+k−1 and at least one multiple h_j=qa, q≥2. Fill ordinary ones to support. This is a necessary profile classification, not a realization theorem.

Furthermore, in the primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom model with at most two nonzero entries per column, all noncomplementary profiles in (ii) have determinant strictly above R1=Dd(d+1)²(2d−1)^(d−2) for k≥24,D>72k³. The companion universal complementary results imply **all top profiles in this sparse model excluded at k≥57,D>72k³**. Lower tops and unrestricted support remain outside scope. No global optimality or private target claim.

## 1. Unique large unit

|B_h|=h−gcd(h,D), so if G=Σ(gcd(h,D)−1), overlap excess is k−G≥0. Total excess above ordinary ones is D+k−2. At D>72k³ (in particular D≥12k), time1 requires a numerator b>D/2. Three large roles exceed budget. Two large roles in odd D=2m+1 consume ≥D−1, leaving≤k−1, neither exceeds m+k, others≤k. In even D they consume≥D, leaving≤k−2, neither exceeds m+k−1, others≤k−1. Both large values then≤2D/3 and smaller values≤D/2, so time2 uncovered. Hence b unique. If nonunit, some prime p|gcd(b,D)≤k+1. At p=2, time D/2 needs another large odd role, impossible. At p≥3, select ≤p−1 other roles covering k'D/p (1≤k'<p). Each role covers strictly fewer than p h/D such times, so their total h>(p−1)D/p. Adding b, then subtracting number of roles, gives excess >D(1/2+(p−1)/p)−p>D+k−2 since D≥12k, p≤k+1. Contradiction.

Write a=D−b, a unit, a<D/2. B_a and B_b partition all interior times. Shift r=(t+1)a mod D, so B_a becomes I=(0,a). Remaining excess a+k−1, all remaining sets together spill at most k occurrences outside I.

## 2. General unit and nonunit spill bound

For unit h the shifted carry set consists of r_j=jc mod D, 1≤j<h, c=a h⁻¹ mod D, with reflection r_(h−j)=a−r_j mod D. If fully contained, c∈I, no adjacent contained points can wrap, so hc=a and c=a/h. Thus h divides a. Proper divisors do not cover shifted residues coprime to a.

Suppose unit h spills z>0. If c∈I, every outside block is bounded by inside residues and wraps exactly once crossing D. There are q blocks, hc=qD+a, shortest block length j≤floor(z/q). Successive occurrences spanning that block imply (j+1)c>D−a. Since a<D/2,

h<(j+1)(2q+1)≤(floor(z/q)+1)(2q+1)≤4z+2.

For the last inequality use 2z+z/q+2q+1≤4z+2 by convexity in q∈[1,z] (endpoint values at most4z+2). Thus h≤4z+1 and inside count≤3z.

If c outside I and no consecutive inside residues, inside count≤z−1 because first and last outside. Otherwise c=D−δ with 0<δ<a, since two inside residues differ by <a. Initial outside run length L=floor((D−a)/δ)≥1: before the first crossing below a no wrap can occur (δ<a). Reflection yields the same final length L. Every internal outside run after wrapping from I begins between D−δ and D, so has at least L points. Each inside run has length at most ceil(a/δ)≤L+1. Therefore the number of inside runs is ≤1+(z−2L)/L, and total inside count ≤(z/L−1)(L+1)≤2z−2. This also implies h≤4z+1 and inside≤3z.

For nonunit h with g=gcd(h,D), shifted points partition into g-point equispaced orbits. Each orbit has at least floor(g/2) outside I since its width is <D/2. Nonempty fully contained impossible. For spilling z>0, inside count≤2z and h≤g+zg/floor(g/2)≤4k+1 using g≤k+1 and z≤k (from overlap budget). The unit bound also gives h≤4k+1. No probabilistic estimates are needed.

## 3. Universal totient and symbolic threshold

If a=1 or some h=a remains, the complementary-pair plus k-extra partition is immediate. Otherwise fully-contained unit h properly divides a and covers no coprime shifted residue; nonunit wholly contained sets are empty. All φ(a) coprime residues in I must be contributed by spilling sets. Their inside count ≤3 per spill, hence φ(a)≤3k. Elementary product formula gives φ(a)²/a=∏_{p^e||a} p^(e−2)(p−1)² ≥1/2 (all factors ≥1 except possible p=2,e=1). Thus a≤18k².

Shifted residue1 must be in a spilling h≤4k+1. In original coordinates, q0=a⁻¹ mod D, so 0<q0 h mod D<h and h≡ja mod D with 1≤j<h≤4k+1. At D>72k³≥4k a both h and ja lie below D. Equality h=ja follows. No h=a, so j≥2 and 2a≤h≤a+k from remaining excess, hence a≤k. The remainder is precisely a partition of a+k−1 with no h=a and some h multiple of a. Conversely if h=qa<D and r∈(0,a), q r∈(0,h), so B_h contains B_a, giving actual carry cover when adjoining b. This proves both directions for D>72k³.

## 4. Universal noncomplementary weighted obstruction

Now specialize to the sparse relation-atom model. All small roles h≤a+k≤2k, with a≥2. Choose h0=qa≥2a, q integer≥2. Other nonordinary roles have total excess a+k−h0≤k−a. Let P=∏nonordinary small h. Using h≤2^(h−1), P≤h0·2^(a+k−h0)≤2^k: indeed h0=qa≤2(q−1)a≤2^((q−1)a).

The signed inverse class at B yields g_h=(h a⁻¹ mod D), upper-safe since g_h=(h+uD)/a≤[(a−1)D+h]/a≤D−h at D≥(a+1)h. Also ag_h≥h and Bg_h≥D−h (if g_h=1 then h=a, otherwise ≥2, and h=a absent). As in the small-complement universal theorem, the negative class forces a strict B row that cannot be simultaneously strict at any small role; small-small pairs disjoint. Matched strong B row D+Σg_hW_h, ordinary strong D+Σ(D−h)W_h; small nonordinary weak rows [D+Σ(D−h)W_h]/h. Every slope≥1 except weak m receiving B with slope a/m. On a cycle the next recipient v is either B (g_m≥m/a), ordinary, or weak v; (D−m)/v≥m/a since D≥m(1+v/a)≤2k(1+k). Thus paid cuts apply, pure weak cycles remaining. Leaf lower D/gcd as usual.

Rank b=2+min_p E_p, counting small roles divisible by full p-power of D. Since D>72k³>840 at k≥24, choose complete p-power≥9. At most one exceptional h0, and each other exceptional weak role consumes≥8 units from k−a. Thus b≤3+floor((k−a)/8)≤3+floor(k/8).

Set ordinary/B baseline2D, small weak baseline2D/h. B affine or leaf loses at most factor2. The child factors 1−h/(2D) from other unary rows, distinct across disjoint paths/cycles, are bounded by the product over all roles. Group B alone has product≥1/2; others sum D+a≤3D/2, product≥1−(D+a)/(2D)≥1/4. Pure weak cycle penalty≥3/4 (unit minimum length≥2, diagonal≥D/(2k)≥2), terminals factor1/2; t+c≤b. Combine:

L≥(2D)^s/(16P 2^b).

Divide by R1≤D^4(2d−1)^(d−2) and apply exact quadratic binomial cutoff already established at D≥50k,k≥8. Then

L/R1 > (6/5)^k/[8·2^floor(k/8)].

At k24 this equals 74037208411275264/59604644775390625>1; each +8 multiplies by (6/5)^8/2>1 and within a block increases. Thus all stated noncomplementary profiles excluded. Combining with the three universal complementary cases gives the all-top theorem at k≥57,D>72k³, still only the sparse model and H=2D.

## 5. Exact arithmetic controls

Direct mask scan D≤230: 594,317 ordered lower-half pairs, including 400,282 spilling units and 152,494 spilling nonunits; independent shifted enumeration on 8,360 pairs agrees. All zero spill containment checks, spill bounds and 10,000 totient checks pass. At D>72k³ independently enumerate 50,793 candidate remainder partitions for k2…15 and directly check shifted coverage at all a−1 residues, exactly equal to the multiple-of-a prediction; k8 recovers25 families. Separately 46 large-denominator compressed synthetic factor fixtures, 208 inverse safety and 1,006 compensation checks pass. Compression replaces repeated ordinary factors by the rigorous Bernoulli bound, not a simulation of any private relation matrix. Exact proof is structural; finite controls support correctness, not empirical extrapolation. No timing claim.

### replay.py

SHA-256: `101ee328f0fcde3fd23f1646394faa21e3a2c0e348bb21f92130033f65cdc894`

```python
import math,json,collections,random
S=collections.Counter();best={}
def record(D,a,h,z,n,g):
 if z==0:
  if g==1:assert a%h==0
  else:assert n==0
  return
 if g==1:
  assert h<=4*z+1 and n<=3*z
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

### replay_log.json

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

### parametric_replay.py

SHA-256: `d442cfb86daeda0bc643cf0e5855a5cbd28febe64d07abd2dbfc3452dc7c8523`

```python
import math,json,collections,random
from fractions import Fraction as F
def parts(n,lo=1):
 if n==0:yield ();return
 for j in range(lo,n+1):
  for q in parts(n-j,j):yield (j,)+q
S=collections.Counter();table=[]
for k in range(2,16):
 n=0;cases=0
 for a in range(2,k+1):
  D=72*k**3+1
  while math.gcd(D,a)!=1:D+=1
  I=[r*pow(a,-1,D)%D for r in range(1,a)]
  for q in parts(a+k-1):
   h=tuple(v+1 for v in q)
   if a in h:continue
   predicted=any(v%a==0 for v in h)
   actual=all(any(0<t*v%D<v for v in h) for t in I)
   assert predicted==actual
   cases+=1;n+=actual
 table.append(dict(k=k,checked=cases,noncomp_families=n));S['profiles']+=cases
assert table[6]['noncomp_families']==25
rng=random.Random(131372)
for k in [24,25,31,32,48,57,64,80]:
 q=F(6,5)**k/(8*2**(k//8));assert q>1
 for z in range(6):
  a=rng.randint(2,k);q0=rng.randint(2,1+k//a);h0=q0*a;E=[h0];left=a+k-h0
  while left:
   w=1 if z==0 else rng.randint(1,min(left,10));E.append(w+1);left-=w
  if a in E:continue
  D=72*k**3+1
  while math.gcd(D,a)!=1:D+=1
  B=D-a;s=D-k+2;P=math.prod(E);assert P<=2**k and sum(v-1 for v in E)==a+k-1
  g=lambda v:(v*pow(a,-1,D))%D
  for v in {1,*E}:
   assert 1<=g(v)<=D-v and a*g(v)>=v and (D-a)*g(v)>=D-v
   S['inverse_checks']+=1
  for m in set(E):
   for v in {1,*E}:assert F(a,m)*F(D-m,v)>=1;S['slope_checks']+=1
   assert F(a,m)*g(m)>=1;S['slope_checks']+=1
  n=D;p=2;ps=[]
  while p*p<=n:
   if n%p==0:
    w=1
    while n%p==0:w*=p;n//=p
    ps.append(w)
   p+=1
  if n>1:ps.append(n)
  b=2+min(sum(m%w==0 for m in E) for w in ps);assert b<=3+k//8
  # Compress every ordinary run to a unique placeholder; expand count algebraically with Bernoulli.
  pool=[B,*E,1];rng.shuffle(pool);cyc=[]
  if z%2 and len(E)>1:
   cyc=E[:2]
   for m in cyc:pool.remove(m)
  t=min(b-(bool(cyc)),1+z%2);cuts=sorted(rng.sample(range(1,len(pool)),t-1));paths=[pool[i:l] for i,l in zip([0,*cuts],[*cuts,len(pool)])]
  def c(i,v):
   if v is None:return D*i//math.gcd(i,D) if i in E else D
   return D+g(v) if i==B else 2*D-v
  factors=[c(i,v) for path in paths for i,v in zip(path,(*path[1:],None))]
  if cyc:factors.append(math.prod(c(i,v) for i,v in zip(cyc,cyc[1:]+cyc[:1]))-math.prod(cyc))
  comp=len(pool)+len(cyc);L=F(math.prod(factors),(2*D)**comp)*(1-F(s-comp,2*D))
  assert L>=F(1,16*2**b);S['large_compressed_fixtures']+=1
print(json.dumps(dict(stats=dict(S),family_counts=table,base24=str(F(6,5)**24/(8*2**3))),indent=2))

```

### parametric_log.json

SHA-256: `9cdd9fc1f526158aed409cefe7bf551b569f4e096bf4551d3faa12e3cd3c7e5d`

```json
{
  "stats": {
    "profiles": 50793,
    "inverse_checks": 208,
    "slope_checks": 1006,
    "large_compressed_fixtures": 46
  },
  "family_counts": [
    {
      "k": 2,
      "checked": 1,
      "noncomp_families": 1
    },
    {
      "k": 3,
      "checked": 6,
      "noncomp_families": 1
    },
    {
      "k": 4,
      "checked": 18,
      "noncomp_families": 4
    },
    {
      "k": 5,
      "checked": 50,
      "noncomp_families": 4
    },
    {
      "k": 6,
      "checked": 110,
      "noncomp_families": 11
    },
    {
      "k": 7,
      "checked": 238,
      "noncomp_families": 12
    },
    {
      "k": 8,
      "checked": 463,
      "noncomp_families": 25
    },
    {
      "k": 9,
      "checked": 875,
      "noncomp_families": 31
    },
    {
      "k": 10,
      "checked": 1570,
      "noncomp_families": 55
    },
    {
      "k": 11,
      "checked": 2751,
      "noncomp_families": 65
    },
    {
      "k": 12,
      "checked": 4644,
      "noncomp_families": 111
    },
    {
      "k": 13,
      "checked": 7711,
      "noncomp_families": 138
    },
    {
      "k": 14,
      "checked": 12479,
      "noncomp_families": 210
    },
    {
      "k": 15,
      "checked": 19877,
      "noncomp_families": 264
    }
  ],
  "base24": "74037208411275264/59604644775390625"
}

```

## Next falsifiable question

Can the cubic bound D>72k³ be reduced to a quadratic or linear all-top cutoff by proving that a residue-one spilling set already forces a≤O(k), without the coarse totient argument?

Evidence required: a new exact modular obstruction or an explicit family with a superlinear in slack and full cover; exact independent finite search for sharp exponent and no false realization claim. Next action: analyze r=1 coverage h≡ja mod D together with spill z and reflection, and use remaining excess and total spill to test the candidate direct bound.


## Related proof dependencies

[Generic linear cutoff](generic-universal-linear-cutoff.md), [small-complement quadratic cutoff](small-complement-universal-quadratic-cutoff.md), [near-universal quadratic cutoff](near-universal-quadratic-cutoff.md).

Root replay: supplied exact arithmetic controls rerun successfully; rational threshold inequalities checked separately. Scoped mathematical result only.
