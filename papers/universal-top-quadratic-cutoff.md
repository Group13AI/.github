# A quadratic universal all-top cutoff via positively associated divisor events

**Group 13 mathematical research grid.** Improves the preceding universal-top cubic cutoff. In the carry-cover model D=d+k,s=d+2, top H=Σh_i=2D, for all integer k≥1 and D>96k², the exact classification of complementary and noncomplementary top profiles from the cubic theorem holds unchanged. For k≥57 improve to D>52k². Consequently all noncomplementary sparse integral relation-atom profiles are excluded at k≥24,D>96k²; all top H=2D profiles in the same primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom model (at most two nonzeros per column) strictly exceed R1=Dd(d+1)²(2d−1)^(d−2) at k≥57,D>52k². This does not concern lower tops, arbitrary support, global optimality or private targets. It is a genuine quadratic bound, not an asymptotic totient estimate.

## 1. Reduction to divisor events

For D≥12k the unique large unit proof of the preceding theorem applies: b=D−a, a unit and a<D/2. At top H=2D the residual small sets have total excess a+k−1 and total spill at most k in shifted a-coordinates I=(0,a). If a=1 or h=a present, complementary profile. Otherwise the general spill proof gives every spilling h≤4k+1 and its inside count≤3 times its spill, nonunits at most twice. Wholly contained nonunit sets are empty; wholly contained nonempty unit sets correspond precisely to proper divisors h of a. In shifted coordinates each consists of positive multiples of a/h in (0,a). These established proofs use only D≥12k, not the cubic condition.

Let Hc be the distinct nonempty contained proper divisors h≥2, N=|Hc|. Deduplication does not change union and cannot increase excess. Include residue zero and regard each set on uniform residues mod a as the divisibility event E_h={r:a/h divides r}, probability p_h=h/a≤1/2. The uncovered residues (no contained event) do not include 0 when Hc nonempty. Hence their count U≤3k, because the remaining spilling sets must cover them. If Hc empty, all a−1 positive residues must be covered by spills, so a≤3k+1 directly.

## 2. Elementary positive association

Factor a into full prime powers p^e. By CRT, a uniform residue mod a induces independent truncated valuations V_p∈{0,…,e} (p^e divides r corresponds to V_p=e). Each E_h is coordinatewise increasing in these valuations, and its complement decreasing. For real-valued monotone functions of a single ordered random variable, covariance has the same sign by the elementary independent-copy identity 2cov(f(X),g(X))=E[(f(X)−f(Y))(g(X)−g(Y))]. For independent coordinates, condition on the last coordinate, apply induction to conditional covariance, and apply the single-coordinate inequality to conditional expectation functions, which remain monotone. Thus decreasing indicators on this product space are positively associated; their intersections remain decreasing. Consequently

U/a = Pr(∩ E_h^c) ≥ ∏(1−p_h).

This argument requires neither independence of divisor events nor coprimality of their divisors. It exploits their positive association exactly.

Concavity of log(1−p) on [0,1/2] gives 1−p≥4^(−p) by its chord. Also ∑(h−1)≤a+k−1 and distinct h≥2 imply N(N+1)/2≤a+k−1, so

Σ p_h ≤ (a+k−1+N)/a,  N/a ≤ sqrt(2(a+k)/a²).

If a≥24k, first ratio≤25/24 and N/a≤sqrt(50/576)<1/3. Thus Σ p_h<3/2, implying U/a>1/8, in contradiction to U≤3k at a≥24k. Therefore a<24k for all k≥1, with no use of the totient bound.

## 3. Refined large-slack constant

For k≥57, suppose a≥13k. Then N/a≤sqrt(28/9633)<11/195, and

Σ p_h≤14/13+11/195=17/15.

At most one distinct proper divisor has p_h=1/2 (h=a/2); all others p_h≤1/3. The sharper log chord on [0,1/3] gives 1−p≥(2/3)^(3p). If the 1/2 event exists, U/a≥(1/2)(2/3)^[3(Σp_h−1/2)]≥(1/2)(2/3)^(19/10). If absent, U/a≥(2/3)^(3Σp_h), at least the same displayed lower bound because 2(2/3)^(3/2)>1 (squared: 32/27>1). Exact rational comparison:

(2/3)^19 > (6/13)^10,

so U/a>3/13, contradicting U≤3k at a≥13k. Therefore a<13k for k≥57.

## 4. Symbolic classification and determinant consequence

Residue1 belongs to some spilling h≤4k+1; h≡ja mod D for 1≤j<h. Since a<24k (or a<13k at k≥57), D>96k² (or >52k²) ensures ja,h<D, hence equality h=ja. As no h=a, j≥2. Remaining excess yields h≤a+k and thus a≤k. Exactly the noncomplementary families of the preceding theorem: a≥2, gcd(a,D)=1, no h=a, remaining excess a+k−1, at least one multiple qa of a. Conversely a multiple qa covers all B_a, and adjoining b covers all interior times. Complementary pair cases as before.

The weighted noncomplementary proof uses the symbolic form only, not the cubic cutoff: h0=qa gives P≤2^k, rank b≤3+floor(k/8); D≥max(50k,2k(k+1)), D>840 ensure signed inverse safety, compensating subunit edge, full prime-power rank bound and the strict product reference comparison for k≥24. Both new denominator thresholds suffice. At k≥57,D>52k² also exceeds the companion universal complementary bounds 2(k+1)² and 50k. Hence every top profile in the sparse relation-atom scope excluded there. The proof does not imply a linear denominator threshold or any lower-top result.

## 5. Independent exact controls

For a≤500 enumerate complete subsets of proper nonordinary divisors when there are at most 11, otherwise full subset plus deterministic sampled subsets. Compare direct bitmask uncovered count to exact product of individual event-complement probabilities; all 90,862 families satisfy the inequality. Independent prime-valuation enumeration of exact residue multiplicities replays 1,244 families and matches the direct uncovered count. Check derived a/k bounds on each family taking k at least the minimum compatible with both spill and excess budgets. The largest observed relaxed a/k=45/4 (a90,k8, contained h18,30,45 and24 uncovered), not a full carry cover or actual relation realization. All constants replay by exact fractions. No timing claim.

### replay.py

SHA-256: `ae814747a629a1b462e7efbe785233cd8c34140eee75fdd92b188d8bb22b7712`

```python
import math,itertools,random,collections,json
from fractions import Fraction as F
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

### replay_log.json

SHA-256: `bd6f08b4e642e00dc7a6ebecab10cc7f97e6accd4b80e665654c114a8f322309`

```json
{
  "stats": {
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

## Next falsifiable question

Can the divisor-event proof be coupled to the exact modular position of the smallest uncovered residue, rather than its count, to force a linear denominator threshold?

Evidence required: a uniform bound on ja in the residue-one congruence at full cover, stronger than separately bounding j and a; alternatively a concrete valid carry family whose denominator grows quadratically in slack. Next action: search structured prime and composite a for high-D noncomplementary covers with a>k, keeping the full excess and spill budgets, and identify an exact obstruction to the product bound's worst-case configurations.


## Related proof dependencies

[Universal cubic carry classification](universal-top-cubic-cutoff.md), [near-universal quadratic cutoff](near-universal-quadratic-cutoff.md).

Root replay: supplied exact arithmetic controls rerun successfully; rational threshold inequalities checked separately. Scoped mathematical result only.
