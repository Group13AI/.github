# A linear denominator cutoff for every generic complementary slack k ≥ 8

**Group 13 mathematical research grid.** Theorem in the same sparse integral relation-atom model as the preceding slack-seven papers: primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom columns supported on at most two rows. Write D=d+k, s=d+2. Assume the top numerator sum 2D, a complementary pair of units a+b=D with a,b strictly larger than each extra m, and extras satisfying Σ(m−1)=k (all remaining numerators are one). Assume the inverse residues (−m H⁻¹ mod D)≤D−m for both H=a,b and all extras. Then for every integer k≥8, D≥50k the determinant of the sparse relation matrix strictly exceeds the parameter-one reference

R1 = D d(d+1)²(2d−1)^(d−2).

The result does not cover failed inverse classes, small complements, noncomplementary profiles, lower numerator sums, or arbitrary dense support. It does not assert global optimality or anything about a private target.

## 1. Reduction and rank allowance

All distinct-role numerator pairs sum≤D (including repeated extras), so strict-row matching holds. In the matched coordinates take the standard strong row bound D+Σg_j W_j (ordinary and both complement roles), and weak row bound [D+Σ(D−h_j)W_j]/m for each extra m. Leaf bound D/gcd(D,h). For ordinary g_j=D−h_j; for a complement H, the signed inverse class has coefficient −1 at H and nonnegative g_j elsewhere, with g_j upper-safe by assumption. Opposite complement residue is one. Parent safety g_j(D−H)≥h_j follows from D−H>m and g_j≥1 for extras, and holds with equality for the opposite complement. Every directed edge slope is at least one: a weak receiving row sees D−h_j≥m; strong slopes are positive integers. The signed inverse and strict-row matching argument and paid branch/cycle reduction are the same as in the preceding generic slack-seven theorem, without a fixed-k restriction.

For any prime p|D, let e=v_p(D), E_p=# extras divisible by p^e, and b=2+min E_p. Choose the minimizing prime. Every original functional graph component with at least one nonexceptional role contributes a mod-p right kernel by reducing its numerator-vector relation after dividing by its minimum p-valuation. A component consisting exclusively of exceptional roles might not; charge it to one such role. Every nonexceptional leaf contributes a zero row in the matched matrix mod p; exceptional leaves pay at most one each. Taking the larger of one and leaf count in each component, total ≤2+E_p: rank deficiency of A mod p is at most two because adding the primitive residual column produces a cyclic quotient, and component blocks are disjoint. Thus paid branch and cycle cuts produce t paths and c disjoint pure weak cycles with t+c≤b. The arithmetic bound is not a claim that the graph after cutting is feasible: cut a branch to retain an edge, use its slope≥1; for a cycle with another retained child, or a bare strong cycle, complementary slope product≥1 pays the signed subtraction, retaining paths. Pure weak cycles remain with signed determinant product and unit minimum weights. These standard reductions preserve a lower bound on the original determinant.

## 2. Product certificate independent of transition signatures

Set P=∏m over extras, so P≤2^k since m≤2^(m−1). Assign baseline 2D to ordinary and complement rows and 2D/m to weak rows. A terminal loses a factor at most 2, and each complement strong unary or leaf row loses at most 2 (double-charging a complement terminal is harmless). All other nonterminal rows with child h contribute their baseline times 1−h/(2D). In the disjoint paths/cycles each child occurs at most once. Omitting any factors ≤1 only increases their product, so bound the loss by the product over all roles. The complementary pair has numerator sum D, and all remaining roles sum D, hence each group has product ≥1−sum h/(2D)=1/2, by the elementary product inequality on [0,1]. Total child loss at most 4.

Pure weak cycles have length ≥2, each unary diagonal lower ≥D/m≥D/(k+1)≥2. For even sign, subtraction of the unit edge product loses at most 1/4 of the product, and odd sign only increases it. Consequently terminal and cycle factor 2^(−t)(3/4)^c≥2^(−b). Combining the four contributions gives

L ≥ (2D)^s / (16 P 2^b).

This product argument holds for every allowed topology and multiplicity, not merely the sampled paths in the replay.

## 3. Exact cutoff D≥50k

R1≤D^4(2d−1)^(d−2). The preceding bound implies

L/R1 ≥ (1+δ)^(D−k−2)/(P 2^b),  δ=(2k+1)/(2D−2k−1)≥k/D.

Let n=⌊(D−k−2)/k⌋. At k≥8 and D≥50k, nδ≥1−(2k+2)/D≥191/200 and (n−1)δ≥1−(3k+2)/D≥187/200. The quadratic binomial truncation gives

(1+δ)^n ≥ 1+nδ+n(n−1)δ²/2 ≥192117/80000 >12/5.

There are k full n-blocks, so L/R1 > (6/5)^k / 2^b using P≤2^k.

For 8≤k≤16, exhaustive partition recursion and independent multiplicity enumeration give respective maximum lcm of extras 30,60,60,84,105,210,210,420,420; each is <50k. Thus b=2. Already (6/5)^8/4=419904/390625>1.

For k≥17, D≥850>lcm(1,…,8)=840, so D has a complete prime-power divisor ≥9. Every extra divisible by it costs at least 8 units of slack. Hence b≤2+⌊k/8⌋. At k=16 the weaker ratio (6/5)^16/16=176319369216/152587890625>1; each complete increment by eight multiplies the lower ratio by (6/5)^8/2>1, and intermediate increments only improve it. This proves strict exclusion at all stated k and D. No shared prime divisor assumption is needed.

## 4. Exact independent arithmetic replay

The following replay compares two distinct finite lcm enumeration procedures and checks all exact constants. It then independently constructs 68 deterministic synthetic path/cycle factorizations, including rank budgets 2,3,4,5, cycles and repeated prime factors; all satisfy the exact integer-scaled product certificate and strict comparison. These are illustrative regression controls, not the proof or actual relation realizations. No timing or feasibility claim.

### replay.py

SHA-256: `41bb3cb91897fa2b983c1b5c93fe614d765992104979d0a397b93e56635ddbae`

```python
import math,itertools,functools,json,random,collections
from fractions import Fraction as F
@functools.lru_cache(None)
def partitions(k,lo=1):
 if k==0:return ((),)
 return tuple((j,)+q for j in range(lo,k+1) for q in partitions(k-j,j))
def multiplicities(k):
 best=1;arg=None
 def dfs(j,rem,L,e):
  nonlocal best,arg
  if rem==0:
   if L>best:best=L;arg=e
   return
  if j>rem:return
  for n in range(rem//j+1):dfs(j+1,rem-n*j,math.lcm(L,j+1) if n else L,e+(j+1,)*n)
 dfs(1,k,1,());return best,arg
lcm=[]
for k in range(8,17):
 a=max(math.lcm(*(v+1 for v in p)) for p in partitions(k));b,w=multiplicities(k);assert a==b<50*k;lcm.append(dict(k=k,max_lcm=a,witness=w,partitions=len(partitions(k))))
quadratic=1+F(191,200)+F(191*187,2*200*200);assert quadratic==F(192117,80000)>F(12,5);assert F(6,5)**8/4>1 and F(6,5)**16/16>1 and F(6,5)**8/2>1
rng=random.Random(131378);fixtures=[]
for k in range(8,21):
 P=partitions(k)
 for j in range(5):
  e=tuple(v+1 for v in P[rng.randrange(len(P))]);D=50*k+1+2*j;fixtures.append((k,D,e))
# Genuine higher-rank allowances: min exceptional counts 1,2,3.
for e,D in [((2,3,5,7,11,3),2310),((2,3,5,7,11)*2,2310),((2,3,5,7,11,13)*3,30030)]:
 k=sum(v-1 for v in e);assert D>=50*k;fixtures.append((k,D,e))
S=collections.Counter();rows=[]
def prod_counts(vals):
 C=collections.Counter(vals);return math.prod(pow(v,n) for v,n in C.items())
for z,(k,D,e) in enumerate(fixtures):
 A=next(a for a in range(max(e)+1,D//2+1) if math.gcd(a,D)==1 and all((-m*pow(H,-1,D))%D<=D-m for H in (a,D-a) for m in e));B=D-A;d=D-k;s=d+2;h=[A,B,*e]+[1]*(D-k-len(e));assert len(h)==s and sum(h)==2*D;P=math.prod(e);assert P<=2**k
 primes=[];q=D;p=2
 while p*p<=q:
  if q%p==0:
   r=1
   while q%p==0:q//=p;r*=p
   primes.append(r)
  p+=1
 if q>1:primes.append(q)
 b=2+min(sum(m%r==0 for m in e) for r in primes);assert b<=2+k//8 if k>=17 else b==2
 # All ordinary and complement rows strong; all extras weak.
 def cost(i,j):
  if j is None:return D*i//math.gcd(D,i) if i in e else D
  return 2*D-j if i in e else D+(-j*pow(i,-1,D))%D
 weak=list(e);rng.shuffle(weak);cnum=min(b-1,len(weak)//2,z%max(1,b));cycs=[]
 for _ in range(cnum):cycs.append((weak.pop(),weak.pop()))
 remaining=h[:]
 for c in cycs:
  for m in c:remaining.remove(m)
 rng.shuffle(remaining);t=min(b-cnum,1+(z%(b-cnum)));cuts=sorted(rng.sample(range(1,len(remaining)),t-1));chunks=[remaining[i:j] for i,j in zip([0,*cuts],[*cuts,len(remaining)])]
 path_factors=[cost(i,j) for path in chunks for i,j in zip(path,(*path[1:],None))];cycle_factors=[prod_counts(cost(i,k) for i,k in zip(c,c[1:]+c[:1]))+(-1)**(len(c)-1)*math.prod(c) for c in cycs];L=prod_counts(path_factors+cycle_factors)
 assert L*(16*2**b)>=pow(2*D,s)
 R=D*d*(d+1)**2*pow(2*d-1,d-2);assert L>R*P
 # Recalculate exact factored base loss using all-child normalized factor (avoid enormous decimal output).
 assert t+cnum<=b;S['fixtures']+=1;S['path_blocks']+=t;S['weak_cycles']+=cnum;S['rank_budget_'+str(b)]+=1;rows.append(dict(k=k,D=D,a=A,extras=e,rank_budget=b,paths=t,cycles=cnum,scaled_lower_bit_length=L.bit_length(),reference_product_bit_length=(R*P).bit_length()))
print(json.dumps(dict(lcm=lcm,quadratic=str(quadratic),base_k8=str(F(6,5)**8/4),base_k16=str(F(6,5)**16/16),stats=dict(S),rows=rows),indent=2))

```

### replay_log.json

SHA-256: `3802215e7778c3cf5b11b90c232f6ef21f3d6e02033e614f2c9724cf7a907496`

```json
{
  "lcm": [
    {
      "k": 8,
      "max_lcm": 30,
      "witness": [
        2,
        2,
        3,
        5
      ],
      "partitions": 22
    },
    {
      "k": 9,
      "max_lcm": 60,
      "witness": [
        3,
        4,
        5
      ],
      "partitions": 30
    },
    {
      "k": 10,
      "max_lcm": 60,
      "witness": [
        2,
        3,
        4,
        5
      ],
      "partitions": 42
    },
    {
      "k": 11,
      "max_lcm": 84,
      "witness": [
        3,
        4,
        7
      ],
      "partitions": 56
    },
    {
      "k": 12,
      "max_lcm": 105,
      "witness": [
        3,
        5,
        7
      ],
      "partitions": 77
    },
    {
      "k": 13,
      "max_lcm": 210,
      "witness": [
        2,
        3,
        5,
        7
      ],
      "partitions": 101
    },
    {
      "k": 14,
      "max_lcm": 210,
      "witness": [
        2,
        2,
        3,
        5,
        7
      ],
      "partitions": 135
    },
    {
      "k": 15,
      "max_lcm": 420,
      "witness": [
        3,
        4,
        5,
        7
      ],
      "partitions": 176
    },
    {
      "k": 16,
      "max_lcm": 420,
      "witness": [
        2,
        3,
        4,
        5,
        7
      ],
      "partitions": 231
    }
  ],
  "quadratic": "192117/80000",
  "base_k8": "419904/390625",
  "base_k16": "176319369216/152587890625",
  "stats": {
    "fixtures": 68,
    "path_blocks": 69,
    "weak_cycles": 38,
    "rank_budget_2": 65,
    "rank_budget_3": 1,
    "rank_budget_4": 1,
    "rank_budget_5": 1
  },
  "rows": [
    {
      "k": 8,
      "D": 401,
      "a": 5,
      "extras": [
        3,
        4,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 3808,
      "reference_product_bit_length": 3801
    },
    {
      "k": 8,
      "D": 403,
      "a": 4,
      "extras": [
        2,
        2,
        2,
        2,
        3,
        3
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 3830,
      "reference_product_bit_length": 3824
    },
    {
      "k": 8,
      "D": 405,
      "a": 4,
      "extras": [
        2,
        2,
        2,
        2,
        3,
        3
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 3852,
      "reference_product_bit_length": 3847
    },
    {
      "k": 8,
      "D": 407,
      "a": 8,
      "extras": [
        3,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 3874,
      "reference_product_bit_length": 3866
    },
    {
      "k": 8,
      "D": 409,
      "a": 10,
      "extras": [
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 3896,
      "reference_product_bit_length": 3887
    },
    {
      "k": 9,
      "D": 451,
      "a": 9,
      "extras": [
        3,
        8
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 4356,
      "reference_product_bit_length": 4346
    },
    {
      "k": 9,
      "D": 453,
      "a": 8,
      "extras": [
        2,
        2,
        2,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 4378,
      "reference_product_bit_length": 4370
    },
    {
      "k": 9,
      "D": 455,
      "a": 6,
      "extras": [
        2,
        3,
        4,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 4401,
      "reference_product_bit_length": 4393
    },
    {
      "k": 9,
      "D": 457,
      "a": 6,
      "extras": [
        3,
        4,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 4423,
      "reference_product_bit_length": 4415
    },
    {
      "k": 9,
      "D": 459,
      "a": 7,
      "extras": [
        2,
        2,
        4,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 4446,
      "reference_product_bit_length": 4438
    },
    {
      "k": 10,
      "D": 501,
      "a": 13,
      "extras": [
        11
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 4911,
      "reference_product_bit_length": 4899
    },
    {
      "k": 10,
      "D": 503,
      "a": 5,
      "extras": [
        3,
        3,
        4,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 4936,
      "reference_product_bit_length": 4926
    },
    {
      "k": 10,
      "D": 505,
      "a": 6,
      "extras": [
        2,
        2,
        2,
        4,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 4957,
      "reference_product_bit_length": 4949
    },
    {
      "k": 10,
      "D": 507,
      "a": 4,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 4980,
      "reference_product_bit_length": 4974
    },
    {
      "k": 10,
      "D": 509,
      "a": 8,
      "extras": [
        3,
        3,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 5003,
      "reference_product_bit_length": 4993
    },
    {
      "k": 11,
      "D": 551,
      "a": 7,
      "extras": [
        2,
        2,
        2,
        4,
        6
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 5474,
      "reference_product_bit_length": 5465
    },
    {
      "k": 11,
      "D": 553,
      "a": 8,
      "extras": [
        2,
        5,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 5497,
      "reference_product_bit_length": 5487
    },
    {
      "k": 11,
      "D": 555,
      "a": 7,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        4,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 5520,
      "reference_product_bit_length": 5513
    },
    {
      "k": 11,
      "D": 557,
      "a": 4,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        3,
        3,
        3
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 5544,
      "reference_product_bit_length": 5536
    },
    {
      "k": 11,
      "D": 559,
      "a": 8,
      "extras": [
        3,
        4,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 5567,
      "reference_product_bit_length": 5556
    },
    {
      "k": 12,
      "D": 601,
      "a": 6,
      "extras": [
        2,
        2,
        4,
        4,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 6044,
      "reference_product_bit_length": 6034
    },
    {
      "k": 12,
      "D": 603,
      "a": 7,
      "extras": [
        2,
        2,
        6,
        6
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 6067,
      "reference_product_bit_length": 6056
    },
    {
      "k": 12,
      "D": 605,
      "a": 12,
      "extras": [
        3,
        3,
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 6090,
      "reference_product_bit_length": 6078
    },
    {
      "k": 12,
      "D": 607,
      "a": 12,
      "extras": [
        3,
        11
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 6114,
      "reference_product_bit_length": 6100
    },
    {
      "k": 12,
      "D": 609,
      "a": 10,
      "extras": [
        2,
        4,
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 6137,
      "reference_product_bit_length": 6125
    },
    {
      "k": 13,
      "D": 651,
      "a": 8,
      "extras": [
        2,
        2,
        2,
        5,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 6619,
      "reference_product_bit_length": 6607
    },
    {
      "k": 13,
      "D": 653,
      "a": 6,
      "extras": [
        2,
        2,
        3,
        3,
        4,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 6642,
      "reference_product_bit_length": 6632
    },
    {
      "k": 13,
      "D": 655,
      "a": 11,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 6666,
      "reference_product_bit_length": 6654
    },
    {
      "k": 13,
      "D": 657,
      "a": 8,
      "extras": [
        2,
        2,
        2,
        3,
        3,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 6689,
      "reference_product_bit_length": 6679
    },
    {
      "k": 13,
      "D": 659,
      "a": 10,
      "extras": [
        2,
        3,
        3,
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 6713,
      "reference_product_bit_length": 6700
    },
    {
      "k": 14,
      "D": 701,
      "a": 6,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        3,
        3,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 7199,
      "reference_product_bit_length": 7190
    },
    {
      "k": 14,
      "D": 703,
      "a": 4,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        3
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 7223,
      "reference_product_bit_length": 7215
    },
    {
      "k": 14,
      "D": 705,
      "a": 7,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 7247,
      "reference_product_bit_length": 7238
    },
    {
      "k": 14,
      "D": 707,
      "a": 6,
      "extras": [
        2,
        3,
        3,
        3,
        4,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 7270,
      "reference_product_bit_length": 7259
    },
    {
      "k": 14,
      "D": 709,
      "a": 13,
      "extras": [
        2,
        2,
        2,
        12
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 7294,
      "reference_product_bit_length": 7280
    },
    {
      "k": 15,
      "D": 751,
      "a": 9,
      "extras": [
        4,
        6,
        8
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 7785,
      "reference_product_bit_length": 7770
    },
    {
      "k": 15,
      "D": 753,
      "a": 5,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        3,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 7809,
      "reference_product_bit_length": 7800
    },
    {
      "k": 15,
      "D": 755,
      "a": 8,
      "extras": [
        2,
        5,
        5,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 7833,
      "reference_product_bit_length": 7819
    },
    {
      "k": 15,
      "D": 757,
      "a": 12,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        11
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 7857,
      "reference_product_bit_length": 7843
    },
    {
      "k": 15,
      "D": 759,
      "a": 10,
      "extras": [
        2,
        2,
        2,
        2,
        3,
        3,
        8
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 7881,
      "reference_product_bit_length": 7868
    },
    {
      "k": 16,
      "D": 801,
      "a": 10,
      "extras": [
        3,
        4,
        4,
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 8375,
      "reference_product_bit_length": 8360
    },
    {
      "k": 16,
      "D": 803,
      "a": 8,
      "extras": [
        2,
        2,
        4,
        6,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 8399,
      "reference_product_bit_length": 8385
    },
    {
      "k": 16,
      "D": 805,
      "a": 12,
      "extras": [
        2,
        3,
        4,
        11
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 8423,
      "reference_product_bit_length": 8407
    },
    {
      "k": 16,
      "D": 807,
      "a": 13,
      "extras": [
        3,
        3,
        3,
        11
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 8447,
      "reference_product_bit_length": 8432
    },
    {
      "k": 16,
      "D": 809,
      "a": 5,
      "extras": [
        3,
        3,
        3,
        3,
        3,
        4,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 8472,
      "reference_product_bit_length": 8460
    },
    {
      "k": 17,
      "D": 851,
      "a": 3,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 8970,
      "reference_product_bit_length": 8961
    },
    {
      "k": 17,
      "D": 853,
      "a": 10,
      "extras": [
        2,
        2,
        2,
        4,
        4,
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 8994,
      "reference_product_bit_length": 8979
    },
    {
      "k": 17,
      "D": 855,
      "a": 11,
      "extras": [
        5,
        7,
        8
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 9018,
      "reference_product_bit_length": 9001
    },
    {
      "k": 17,
      "D": 857,
      "a": 6,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        4,
        4,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 9043,
      "reference_product_bit_length": 9031
    },
    {
      "k": 17,
      "D": 859,
      "a": 11,
      "extras": [
        5,
        5,
        10
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 9067,
      "reference_product_bit_length": 9049
    },
    {
      "k": 18,
      "D": 901,
      "a": 8,
      "extras": [
        7,
        7,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 9569,
      "reference_product_bit_length": 9550
    },
    {
      "k": 18,
      "D": 903,
      "a": 8,
      "extras": [
        2,
        5,
        5,
        5,
        6
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 9593,
      "reference_product_bit_length": 9577
    },
    {
      "k": 18,
      "D": 905,
      "a": 6,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        4,
        4,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 9617,
      "reference_product_bit_length": 9606
    },
    {
      "k": 18,
      "D": 907,
      "a": 7,
      "extras": [
        2,
        2,
        2,
        2,
        3,
        3,
        6,
        6
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 9642,
      "reference_product_bit_length": 9627
    },
    {
      "k": 18,
      "D": 909,
      "a": 7,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        5,
        5,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 9666,
      "reference_product_bit_length": 9653
    },
    {
      "k": 19,
      "D": 951,
      "a": 10,
      "extras": [
        2,
        2,
        4,
        7,
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 10171,
      "reference_product_bit_length": 10153
    },
    {
      "k": 19,
      "D": 953,
      "a": 8,
      "extras": [
        3,
        3,
        4,
        4,
        4,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 10196,
      "reference_product_bit_length": 10180
    },
    {
      "k": 19,
      "D": 955,
      "a": 12,
      "extras": [
        4,
        4,
        4,
        11
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 10221,
      "reference_product_bit_length": 10202
    },
    {
      "k": 19,
      "D": 957,
      "a": 13,
      "extras": [
        2,
        3,
        3,
        5,
        11
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 10245,
      "reference_product_bit_length": 10227
    },
    {
      "k": 19,
      "D": 959,
      "a": 8,
      "extras": [
        2,
        2,
        2,
        2,
        5,
        6,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 10270,
      "reference_product_bit_length": 10253
    },
    {
      "k": 20,
      "D": 1001,
      "a": 5,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        4,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 10778,
      "reference_product_bit_length": 10766
    },
    {
      "k": 20,
      "D": 1003,
      "a": 6,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        5,
        5,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 10802,
      "reference_product_bit_length": 10788
    },
    {
      "k": 20,
      "D": 1005,
      "a": 16,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        14
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 10827,
      "reference_product_bit_length": 10808
    },
    {
      "k": 20,
      "D": 1007,
      "a": 8,
      "extras": [
        2,
        2,
        4,
        5,
        6,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 10852,
      "reference_product_bit_length": 10834
    },
    {
      "k": 20,
      "D": 1009,
      "a": 6,
      "extras": [
        2,
        2,
        2,
        2,
        3,
        3,
        3,
        3,
        3,
        3,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 10877,
      "reference_product_bit_length": 10863
    },
    {
      "k": 25,
      "D": 2310,
      "a": 13,
      "extras": [
        2,
        3,
        5,
        7,
        11,
        3
      ],
      "rank_budget": 3,
      "paths": 1,
      "cycles": 2,
      "scaled_lower_bit_length": 27838,
      "reference_product_bit_length": 27814
    },
    {
      "k": 46,
      "D": 2310,
      "a": 13,
      "extras": [
        2,
        3,
        5,
        7,
        11,
        2,
        3,
        5,
        7,
        11
      ],
      "rank_budget": 4,
      "paths": 1,
      "cycles": 2,
      "scaled_lower_bit_length": 27582,
      "reference_product_bit_length": 27538
    },
    {
      "k": 105,
      "D": 30030,
      "a": 17,
      "extras": [
        2,
        3,
        5,
        7,
        11,
        13,
        2,
        3,
        5,
        7,
        11,
        13,
        2,
        3,
        5,
        7,
        11,
        13
      ],
      "rank_budget": 5,
      "paths": 2,
      "cycles": 2,
      "scaled_lower_bit_length": 475061,
      "reference_product_bit_length": 474954
    }
  ]
}

```

## Next falsifiable question

Does an analogous universal cutoff exclude complementary profiles with a small complement a≤k+1, without assuming inverse admissibility?

Evidence required: an exact signed inverse safety and subunit-cycle compensation argument, with explicit dependence on k; exact product constants and a failed-bound control. Next action: derive a quadratic denominator cutoff and establish the first valid slack block, then separately test sharpness of the constants. Such a theorem would remain distinct from the generic scope here.
