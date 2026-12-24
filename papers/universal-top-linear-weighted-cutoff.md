# A true linear denominator cutoff for every top sparse determinant profile, despite nonparametric carry covers

**Group 13 mathematical research grid.** Let integer k≥1024, D=d+k≥49152k, s=d+2. In the primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom model with at most two nonzero entries per column, assume top numerator sum H=Σh_i=2D. Then every such relation matrix has determinant strictly exceeding the explicit earlier reference R1=Dd(d+1)²(2d−1)^(d−2).

This is the first all-top linear weighted cutoff in this sequence. It does not assert a linear carry-classification cutoff: the separate exact primorial construction refutes that, and is nevertheless weighted-excluded. It also does not cover lower numerator tops, unrestricted support, smaller slack, global optimality or a private target.

## 1. A marked diagonal that need not be strict

The unique-large-unit argument at D≥12k gives B=D−a>D/2, a unit, every other numerator h≤D/2. All small roles have some strict witness (otherwise their relation atom would lie in the primitive residual box). For a row with residual coordinate x_i=Σ_j(D−h_j)A_ij/D, strict role h means A_ih>x_i; in integer terms h A_ih≥D+Σ_{j≠h}(D−h_j)A_ij. Two small roles cannot be strict in the same row since their pair sum≤D. Thus the s−1 small roles have distinct strict witnesses.

Use positive fractional class j=2, representative coefficients (−2h mod D)/D. Its upper differences δ_h=(−2h mod D)−(D−h) are exactly

δ_B=a,   δ_h=−h for every small h.

The representative is nonnegative and integral in relation coordinates. It is a distinct nonzero class from the original residual (least denominator D>2). Primitivity forces upper-box rejection in some row, giving

a W_B ≥ D + Σ_small h W_h.

This row cannot be strict for *any* small h: such strictness would demand h W_h≥D+a W_B+Σ_other(D−h')W_h', contradicting the marked inequality. Therefore it is the unique remaining row, and W_B>0. Match B to this row regardless of whether it is strict B. This is essential: an exact regression control demonstrates the marked row need not be strict even at B. All other roles match their strict witnesses.

In matched coordinates the affine row bounds are now:

B: diagonal ≥ D/a + Σ_small (h/a) W_h.
small m (including ordinary m=1): diagonal ≥ D/m + Σ_other (D−h)/m · W_h.

The topology is still a functional directed graph because each column has at most one offdiagonal positive weight. No strictness of marked B is required for this graph or for its determinant expansion.

## 2. Every directed cycle has total slope ≥1

All small-to-small slopes (D−h)/m≥1 because h,m≤D/2. A cycle containing B can be written B,h1,…,ht along column-to-row edges, with slopes a/h1, (D−h1)/h2,…,(D−h_(t−1))/ht, ht/a. Their product telescopes to

∏_(j=1)^(t−1) (D−hj)/hj ≥1

(empty product for a 2cycle is one). Thus every cycle has total slope≥1, even when more than one individual slope is subunit.

For clarity, here is the complete paid-cut arithmetic without an individual slope assumption. After selecting matched diagonals, each component of the offdiagonal functional graph is a tree or has a unique directed cycle. Determinant expansion factors into the noncycle diagonals and signed cycle products. For a cycle whose affine row bounds are A_i+s_i W_i, where A_i includes the intercept and any chosen external child, the even-sign expression ∏(A_i+s_iW_i)−∏W_i is a polynomial with nonnegative coefficients: the only cancellation is the full W monomial, whose coefficient is ∏s_i−1≥0. Therefore its lower bound is attained at unit cycle weights. The odd-sign expression only adds a positive term. For an attached cycle, retain one external child at a cycle row r, cut that row's cycle edge, and retain the cycle child at other rows. At unit cycle weights,

∏(A_i+s_i)−1 ≥ A_r ∏_(i≠r)(A_i+s_i),

since s_r ∏_(i≠r)(A_i+s_i)≥∏s_i≥1. The external child can also be lowered to unit weight. This pays the cut without claiming the altered graph is feasible. At every other branching row choose one incoming child and omit other positive coefficients. A tree component with l leaves yields l disjoint paths; an attached-cycle component with l≥1 also yields l paths after one cycle edge is replaced by the external child. A component with no leaves is a pure cycle, kept. For such a pure cycle each unary bound has diagonal≥2 (including marked B since a<D/2), so the even unit subtraction loses at most a factor 1/4; odd sign increases it. Thus pure cycle penalty≥3/4.

## 3. Rank and determinant product

The rank argument is valid for the new nonstrict matched row, since it depends only on the balanced relation A h=D times an integer vector. For any prime p|D, call a role exceptional if its h divisible by the full p-power in D, and denote the number E_p. A component with a nonexceptional role has a nonzero mod-p right kernel vector by dividing its restricted h vector by the minimum p-valuation. Every nonexceptional leaf row is zero mod p, since it only has its matched diagonal and h not divisible by the full power. Thus mod-p deficiency in that component at least the larger of nonexceptional leaf count and indicator of a nonexceptional role. The augmented cyclic quotient implies deficiency of A mod p at most two (augmenting with the residual column gives deficiency at most one). Charge any exceptional leaves or entirely exceptional components to at most E_p exceptional roles, obtaining t+c≤b=2+min_p E_p for the paid paths and pure cycles.

Put P=∏small h (ordinary ones harmless). Assign baseline 2D/a to marked B and 2D/h to all small roles h. B loses at most factor2 (intercept D/a); every terminal loses at most factor2; every other unary row contributes baseline times 1−h_child/(2D). Selected child roles distinct; the product is no smaller than product over all roles. Group B alone yields ≥1/2; others total D+a≤3D/2 yields ≥1/4 by elementary product inequality. Pure cycle factors ≥3/4. Since t+c≤b,

L ≥ (2D)^s/(16 a P 2^b).

No altered graph feasibility needed. Divide by R1≤D^4(2d−1)^(d−2), using s=d+2:

L/R1 ≥ (1+δ)^(D−k−2)/(a P 2^b), δ=(2k+1)/(2D−2k−1)≥k/D.

At D≥49152k let n=floor((D−k−2)/k). For j=0,…,4, (n−j)δ≥1−(j+2+2/k)k/D≥999/1000. First six binomial terms give

(1+δ)^n ≥ Σ_(i=0)^5 (999/1000)^i/i! =108558386650003333/40000000000000000 >27/10.

Hence L/R1 > (27/10)^k/(a P 2^b).

## 4. Partition into three exhaustive cases

### A. Complementary pair present

If a occurs (include an ordinary role when a=1), remaining extra units partition k, so P≤a·2^k and b≤2+floor(k/8). The latter follows because a and B units, and a full prime-power divisor≥9 exists (D>840), consuming≥8 extra units per exceptional role. At D≥2(k+1)² the preceding universal complementary theorem already excludes this case for k≥57. Otherwise a<(k+1)², so

L/R1 > (27/10)^k/[(k+1)^4·2^(9k/8+2)]>1.

The exact k1024 base raised to eighth power is checked in source; per-increment comparison follows because (27/10)^8>2^9((k+2)/(k+1))^32 at k1024 and the right factor decreases.

### B. No a, but a nontrivial multiple h0=qa among small roles

Then h0≥2a, remaining excess a+k−1 gives a≤k and all other small excess≤k−a. P≤h0·2^(a+k−h0)≤2^k because h0≤2^((q−1)a). Rank b≤3+floor(k/8), charging the one selected h0 plus each other exceptional's ≥8 units. Hence

L/R1 > (27/10)^k/[k·2^(9k/8+3)]>1.

Again exact base and monotonic increments are verified.

### C. No small numerator multiple of a

The modular nonzero-residue theorem gives: for each small role h, write c=a⁻¹h mod D, ac=qD+h, g=gcd(q,a)<a, g|h. Among shifted r∈(0,a) with nonzero z=rq mod a, at most 2ah/D are covered by B_h. Fully-contained sets have z=0 on their covered points. The total sum h of spilling roles is ≤6k by spill and gcd budgets. Therefore the union of all nonzero-map contributions covers at most 12ak/D residues.

For every distinct g include zero-map divisor event E_g={r modulo a : a/g divides r}, comprising residue0 and all z=0 points. Distinct g≥2 take total excess≤a+k−1 because g divides their source h, and number N≤sqrt(2(a+k)). Include g=1 at most once. Suppose a≥k/4; since k≥1024, a≥256 and

Σ_g g/a ≤ (a+k+N)/a ≤5+sqrt(10/a)<6.

The CRT positive-association argument gives uncovered fraction >4^−6=1/4096. All uncovered residues must be covered by nonzero-map contributions, so a/4096<12ak/D, yielding D<49152k, contradiction. Thus a<k/4. Total small excess a+k−1<5k/4, so P≤2^(5k/4). Full prime power≥9 allows b≤2+5k/32. Consequently

L/R1 > (27/10)^k/[a·2^(45k/32+2)] > (27/10)^k/[k·2^(45k/32)] >1.

Raise to power32 for exact rational check at k1024; subsequent step ratio greater than one follows from (27/10)^32>2^45((k+1)/k)^32 at k1024. This covers all remaining top profiles, including ones whose carry coverage cannot be reduced to the symbolic families at linear denominator. The weighted theorem does not require such a reduction.

## 5. Exact local regression and limitation

Independent deterministic arithmetic for 2,400 random marked rows, 8,436 excluded small-strict conditions, 1,159 marked rows not strict B, 4,800 cycle-product calculations (2,400 containing marked B), and 4,800 attached-cut comparisons all pass exactly. The nonstrict marked witness and exact binomial/base/step checks appear below. These are local synthetic row and factor controls, not asserted full feasible relation matrices. The proof relies on primitive-related strict witness and positive-class rejection properties of the stated model. No conclusion outside its scope.

### replay.py

SHA-256: `ca58ccfc7d530131c465ccd7071dc345c5d29b7a6c0a93d8a3c1d6afc30da213`

```python
import math,random,json,collections
from fractions import Fraction as F
from math import factorial
rng=random.Random(13495152);S=collections.Counter();w=None
C=49152;K=1024
assert F(10,256)<1 and 12*4**6==C
assert sum(F(999,1000)**j/factorial(j) for j in range(6))>F(27,10)
assert F(7,49152)<F(1,1000)
assert F(27,10)**(32*K)>2**(45*K)*K**32
assert F(27,10)**32>2**45*F(K+1,K)**32
assert F(27,10)**(8*K)>2**(9*K+16)*(K+1)**32
assert F(27,10)**8>2**9*F(K+2,K+1)**32
assert F(27,10)**(8*K)>2**(9*K+24)*K**8
assert F(27,10)**8>2**9*F(K+1,K)**8
for j in range(2400):
 D=rng.randrange(100,2000);a=rng.randrange(2,D//2);B=D-a
 h=[rng.randrange(1,D//2+1) for _ in range(rng.randrange(1,7))]
 N=[rng.randrange(0,100) for _ in h];W=(D+sum(i*v for i,v in zip(h,N))+a-1)//a
 assert (-2*B)%D-(D-B)==a
 assert all((-2*i)%D-(D-i)==-i for i in h)
 assert a*W>=D+sum(i*v for i,v in zip(h,N))
 for i,(v,m) in enumerate(zip(N,h)):
  assert m*v<=a*W+sum((D-u)*n for l,(u,n) in enumerate(zip(h,N)) if l!=i)
  S['small_strict_excluded']+=1
 if B*W<=sum((D-i)*v for i,v in zip(h,N)):
  S['marked_not_strict_B']+=1
  if w is None:w=dict(D=D,a=a,B=B,h=h,N=N,W=W)
 S['marked_rows']+=1
 for use_B in [False,True]:
  n=rng.randrange(2,8);cy=[rng.randrange(1,D//2+1) for _ in range(n)]
  if use_B:cy[rng.randrange(n)]=B
  def u(i):return F(D,a if i==B else i)
  def sl(i,h):return F(h,a) if i==B else F(D-h,i)
  slopes=[sl(i,h) for i,h in zip(cy,cy[1:]+cy[:1])]
  assert math.prod(slopes)>=1
  Wc=[rng.randrange(1,9) for _ in cy]
  A=[u(i) for i in cy]
  P=math.prod(Ai+si*wi for Ai,si,wi in zip(A,slopes,Wc))+(-1)**(n-1)*math.prod(Wc)
  unit=math.prod(Ai+si for Ai,si in zip(A,slopes))
  assert P>=F(3,4)*unit
  # Any cut row with a retained external incoming edge, not part of cycle.
  r=rng.randrange(n);ext=rng.randrange(1,D//2+1);we=rng.randrange(1,9)
  A[r]+=sl(cy[r],ext)*we
  P=math.prod(Ai+si*wi for Ai,si,wi in zip(A,slopes,Wc))+(-1)**(n-1)*math.prod(Wc)
  A[r]=u(cy[r])+sl(cy[r],ext)
  path=A[r]*math.prod(Ai+si for i,(Ai,si) in enumerate(zip(A,slopes)) if i!=r)
  assert P>=path
  S['cycle_checks']+=1;S['attached_cut_checks']+=1;S['B_cycle_checks']+=use_B
print(json.dumps(dict(stats=dict(S),marked_non_strict_witness=w,binomial=str(sum(F(999,1000)**j/factorial(j) for j in range(6)))),indent=2))

```

### replay_log.json

SHA-256: `ac13275d491b8a3471dd9c2daee2274d3715172ac6447423cbc8e98036705be3`

```json
{
  "stats": {
    "small_strict_excluded": 8436,
    "marked_not_strict_B": 1159,
    "marked_rows": 2400,
    "cycle_checks": 4800,
    "attached_cut_checks": 4800,
    "B_cycle_checks": 2400
  },
  "marked_non_strict_witness": {
    "D": 304,
    "a": 141,
    "B": 163,
    "h": [
      33,
      18,
      78,
      149,
      7
    ],
    "N": [
      78,
      41,
      3,
      38,
      80
    ],
    "W": 72
  },
  "binomial": "108558386650003333/40000000000000000"
}

```

## Next falsifiable question

Can the same universal marked-row mechanism and residue-event budget extend the linear determinant cutoff from H=2D to every admissible lower numerator sum, rather than handling each deficit separately?

Evidence required: exact generalized carry-overlap and rank allowances at H=2D−r, a replacement when B and a no longer form a complete complementary cover, and determinant comparison uniform in r and k. Next action: derive the unique-large-unit and shifted coverage budget for r>0, then determine whether the positive class j=2 row still supplies an exhaustive graph reduction and whether a P bound remains viable.


## Related proof dependencies

[Near-linear carry](near-linear-carry-and-linear-obstruction.md), [constructed-family obstruction](constructed-carry-weighted-obstruction.md), [quadratic all-top cutoff](universal-top-quadratic-cutoff.md).

Root review: exact construction / modular and weighted control replays checked; scalar threshold inequalities independently reconstructed. Scope remains the explicitly stated carry or sparse matrix model, not a global optimization result.
