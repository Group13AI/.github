# Group 13 Mathematical Research Collection — Volume I Supplement XLII

**December 25, 2026 UTC · Group 13 collective research credit · Four working papers and notes.**

All admissible heights in the restricted sparse determinant model, improved linear cutoff constants, and finite Sidon endpoint257 witness only. No unrestricted rank or infinite Sidon theorem.

## Source manifest

1. [universal-linear-all-heights.md](https://github.com/Group13AI/.github/blob/dc4cab5b69994c61992676b8b250e67b7b361404/papers/universal-linear-all-heights.md) · Git blob `13e3a838a33435937207d71d6dc375d43852c188`
2. [linear-cutoff-80.md](https://github.com/Group13AI/.github/blob/1bdcb378b9358f7fe2c5153d7a74b7f0b502e0c7/papers/linear-cutoff-80.md) · Git blob `f7bc3ae673a13005229e0c8da64e3a9f8d982e0d`
3. [greedy-linear-cutoffs.md](https://github.com/Group13AI/.github/blob/57ca06a2d1892122c3a7423fbfd6fdd9bda25143/papers/greedy-linear-cutoffs.md) · Git blob `4fbb28361ff4ad54b23bca500bc3a466273af12d`
4. [sidon-fixed-prefix-endpoint257-witness.md](https://github.com/Group13AI/.github/blob/16a22cb07f2ca850b2af3051a403172dd266db0b/papers/sidon-fixed-prefix-endpoint257-witness.md) · Git blob `e883f558f3c36ce057e120540e8c95e31482e0ab`

---

# Extension of the linear sparse determinant cutoff to every admissible numerator height

**Group 13 research grid — scope checked by root replay.** In the same primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom model with at most two nonzeros per column, let actual slack k≥1024, D=d+k≥49152k, s=d+2. Allow every admissible numerator sum H≤2D, not merely H=2D. The theorem is that all such relation matrices strictly exceed the explicit reference R1=Dd(d+1)²(2d−1)^(d−2). This manuscript supplies proof details and independent arithmetic controls for audit; it is separate from the top-height linear theorem. No unrestricted support, smaller k or private-target claim.

## 1. Separate the actual and effective slack

Write H=2D−r. The height upper bound follows from Σf≥d, f_h=1−h/D. Interior carry-cover necessity gives H−Σgcd(h,D)≥D−2. Since s=D−k+2, set G=Σ(gcd(h,D)−1) and q=k−r. Then

0≤r≤k,  q≥0,  q−G≥0,
total excess H−s=D+q−2,
carry overlap q−G.

Thus the *effective* carry slack is q, not actual k. At D≥12k≥12q the unique-large-unit proof from the top theorem runs with q replacing k (if q=0, gcd excess zero and two large roles exceed the budget). It gives B=D−a, a unit, a<D/2, all other roles≤D/2. Shift I=(0,a) as before. Remaining excess a+q−1 and total spill ≤q. The general unit/nonunit spill, contained-divisor, zero-map and positive-association proofs depend only on these budgets, so apply unchanged with q. In particular if q=0 no spills occur, hence either a=1 or the residue-one point forces a contained role h=a. When a=1, an ordinary role is present because #nonordinary small roles≤q and actual s≫q.

Actual support never changes to D−q+2. If a complementary pair occurs, extras partition q, with ℓ extras, then ordinary count is s−2−ℓ=D−k−ℓ (not D−q−ℓ). Summing numerator values gives D+(q+ℓ)+(D−k−ℓ)=2D−r. If no a occurs, small nonordinary excess a+q−1 with ℓ entries, ordinary count s−1−ℓ=D−k+1−ℓ. Again sum is 2D−r. All arguments apply only profiles whose actual count fits. This distinction is essential.

## 2. Marked B row, graph, product and comparison use actual support

Positive class j=2 gives δ_B=a, δ_h=−h for small h≤D/2 regardless of H. Its distinct primitive-box rejection yields aW_B≥D+Σ h W_h; no small role strict there. Each of the s−1 small roles has a distinct strict witness by pair sums, so match B to the unique remaining row, not necessarily strict B. Matched affine B row D/a+Σ(h/a)W, small m row D/m+Σ((D−h)/m)W. The cycle product containing B telescopes as in top theorem, with total slope≥1; all small cycles likewise. The explicit attached-cycle payment proof and pure cycle factor from top theorem therefore applies without change. Rank b=2+min_p E_p from augmented cyclic quotient and balanced A h divisible by D is independent of H; bound exceptional counts using the effective excess q.

Assign baseline 2D/a to B and 2D/h to small roles. P=∏small h. Group B alone gives child factor≥1/2; others now sum H−B=D+a−r≤D+a≤3D/2, child product≥1/4. Terminals, B penalty, pure cycles and t+c≤b give L≥(2D)^s/(16aP2^b). Since *actual* s=d+2=D−k+2,

L/R1≥(1+δ)^(D−k−2)/(aP2^b), δ=(2k+1)/(2D−2k−1)≥k/D.

Use actual k (not q) in the exact first-six binomial proof from top theorem: D≥49152k implies (1+δ)^(D−k−2)>(27/10)^k.

## 3. Noncomplementary cases

If no a but h0=ja, j≥2, then h0≤a+q, hence a≤q≤k. Other small excess≤q−a. Therefore P≤h0·2^(a+q−h0)≤2^q≤2^k. Full prime power≥9 gives b≤3+floor(q/8)≤3+floor(k/8). Same exact scalar bound >(27/10)^k/[k 2^(9k/8+3)]>1.

If no small numerator multiple a, the zero-map residue proof uses only small excess and gcd/spill budgets: Σ_spilling h≤6q, nonzero-map contributions ≤12aq/D. Assume a≥k/4. Distinct zero-map divisor g≥2 have total excess ≤a+q−1, N≤sqrt(2(a+q)). Include g=1 at most once. Thus Σg/a≤1+q/a+N/a≤5+sqrt(10/a)<6 (k≥1024,a≥256). Positive association leaves uncovered fraction>1/4096, so D<49152q≤49152k, contradiction. Consequently a<k/4. Now P≤2^(a+q−1)≤2^(5k/4), b≤2+floor((a+q−1)/8)≤2+5k/32. Ratio >(27/10)^k/[k2^(45k/32)]>1 by same exact top scalar checks. No use of a symbolic carry classification at a linear denominator.

## 4. Complementary cases at moderate and arbitrarily large D

If a occurs, extras have total q units. P≤a 2^q and b≤2+floor(q/8) (a,B units). At D<2(k+1)², a<(k+1)² and marked B ratio >(27/10)^k/[(k+1)^4 2^(9k/8+2)]>1. This uses actual k in the polynomial cap.

At D≥2(k+1)², we cannot simply cite the previous complementary *top-height* theorem because H is lower. Instead repeat its row reductions using effective extras ≤q+1≤k+1 and actual denominator and support:

**Small complement** a≤max extra≤q+1. Signed inverse B coefficient g_h=(h a⁻¹ mod D)=(h+uD)/a, 0≤u<a, is upper-safe g_h≤D−h since D≥(a+1)h. Also ag_h≥h and Bg_h≥D−h (g=1 iff h=a). Its negative-class rejecting row is strict B: W_B≥D+Σg_hN_h and x_i≤aW_B/D+B(W_B−D)/D<W_B, and ag_h≥h prevents simultaneous small strictness. Thus strong B, ordinary strong, small a if >1 weak, extras weak. Only subunit slope a/m when weak m receives B; next recipient weak v has slope (D−m)/v≥m/a at D≥m(1+v/a), ordinary also suffices, B has g_m≥m/a. Hence paid cycles and rank bound. Small-role scale P≤a2^q≤(k+1)2^k; B now strong not marked, product denominator≤8 P2^b (child groups complement sum D, rest D−r≤D, only B exceptional half). This is at least as good as the comparison using denominator16 P2^b.

**Generic safe complement** both complementary units >max extra (take max empty extras=0), direct inverse classes upper-safe. Strong complement rows parent-safe since opposite complement >every extra, opposite residue1, all other slopes≥1. Ordinary strong, extras weak. Scale P≤2^q≤2^k. Group complementary pair sum D, rest D−r≤D, child product≥1/4, two complement halves, giving L≥(2D)^s/(16P2^b). If q=0 this includes a=1 as ordinary strong and no extras.

**Generic inverse failure** select failing H and extra m, α=mH⁻¹ mod D with 2≤α<m (H>m), αH=pD+m. Positive class j=1−α mod D has upper differences δ_H=m, δ_K=−m and δ_h=αh−D for small roles, K=D−H. Since D≥2(k+1)², H/m≥2 and D−αh≥D/2, so any rejecting row is strict H by multiplying the positive-class inequality by H/m. K inverse coefficient g_h=[(t h mod m)D+αh]/m, mH⁻¹=tD+α, upper-safe from D≥(m+α)h; parent safety as above. H marked intercept D/m, slopes≥1, K strong, extras weak, ordinary strong. Scale extra product times m≤(k+1)2^k. Both H and K half, groups sum D and D−r, hence L≥(2D)^s/(16mP2^b). This proof uses only max extra≤k+1 and height-independent primitivity and strict matching; no step requires H=2D.

Throughout these three large-D branches b≤2+floor(q/8)≤2+floor(k/8) from exempt complementary units. The largest effective P scale ≤(k+1)2^k. Actual s=d+2 yields same ratio >(27/10)^k/[(k+1)2^(9k/8+2)]≥(27/10)^k/[k2^(9k/8+3)]>1. Thus the proposed extension covers all admissible r, not solely fixed deficits.

## 5. Exact independent controls and limitations

Construct finite complementary and parametric noncomplementary carry covers of all effective heights q≤k for k1…8 and D in [12k,12k+8]. Independently direct carry masks, support, H, gcd and spill budgets: 40,642 profiles checked, 26,544 with positive deficit. Separately construct 36 large-D complementary lower-height arithmetic profiles over k1024,2048,30000, including 12 generic safe, 12 small complement, 12 genuine inverse failures; 405 near inverse checks,401 small inverse checks and exact group-product comparisons pass. These are carry and arithmetic controls, not realized feasible relation matrices. The proof depends on prior strict witness, primitive signed/positive class and carry necessities in the declared model. Root replay and effective-versus-actual slack review completed; no external peer review claimed.

### replay.py

SHA-256: `3a0504dec38d6e1b4804e289f28a070ff420fc0e8d73ef1cc599ec90660d02be`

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
# Large denominator generic safe, near and small complementary rows with lower H, exact signed classes.
for k in [1024,2048,30000]:
 for j in range(12):
  q=rng.randrange(1,k);r=k-q;E=[];rem=q
  while rem:
   v=rng.randrange(1,min(rem,50)+1);E.append(v+1);rem-=v
  base=max(49152*k,2*(k+1)**2)
  if j%3==0:
   # Genuine inverse failure, using r0 H=p D+m with p=1.
   m=next((v for v in E if v>=3),None)
   if m is None:continue
   r0=m-1;H=(base+m+r0-1)//r0
   while math.gcd(H,m)>1:H+=1
   D=r0*H-m;J=D-H;a=H
   assert D>=base and min(H,J)>max(E) and m*pow(H,-1,D)%D==r0
   delta=lambda h:((r0-1)*h)%D-(D-h)
   assert delta(H)==m and delta(J)==-m
   for h in {1,*E}:
    assert delta(h)==r0*h-D and F(H,m)*(-delta(h))>=D-h
    assert 1<=(-h*pow(J,-1,D))%D<=D-h
    S['near_inverse_checks']+=1
  elif j%3==1:
   D=base+1;a=next(a for a in range(2,min(E)+1) if math.gcd(a,D)==1) if min(E)>2 else 1
   B=D-a
   for h in {1,a,*E}:
    g=h*pow(a,-1,D)%D
    assert 1<=g<=D-h and a*g>=h
    S['small_inverse_checks']+=1
  else:
   D=base+1
   a=next(a for a in range(max(E)+1,10000) if math.gcd(a,D)==1 and all((-h*pow(A,-1,D))%D<=D-h for h in E for A in (a,D-a)))
   assert min(a,D-a)>max(E)
   S['generic_profiles']+=1
  s=D-k+2;ordinary=s-2-len(E)
  assert ordinary>=0 and D+sum(E)+ordinary==2*D-r
  # Group product Bernoulli bound: remaining numerators sum D-r.
  assert F(1,2)*(1-F(D-r,2*D))>=F(1,4)
  S['large_lower_profiles']+=1
print(json.dumps(dict(stats=dict(S)),indent=2))

```

### replay_log.json

SHA-256: `0e9e72426fc50fbfb4d1541492bc1c4941ce6a222f631b74e79c3e8cc231df4d`

```json
{
  "stats": {
    "constructed_deficit_profiles": 40642,
    "positive_deficit": 26544,
    "near_inverse_checks": 405,
    "large_lower_profiles": 36,
    "small_inverse_checks": 401,
    "generic_profiles": 12
  }
}

```

## Next falsifiable question

Can the large linear constant 49152 be reduced to a practical absolute bound, while keeping the proof uniform across all effective deficits and no inverse assumptions?

Evidence required: sharper uncovered fraction or sharper product P exponent, an exact marked-row cycle payment comparison with improved binomial constants, and genuine negative cases where each proposed tighter scalar criterion fails. Next action: optimize the carry-to-product tradeoff instead of separately bounding a/k and P, using the modular nonzero coverage lower bound on total excess of spilling roles.


## Related proof dependencies and root receipt

[Universal top linear cutoff](universal-top-linear-weighted-cutoff.md).

Root reran 40,642 carry profiles, 26,544 positive-deficit cases, 36 large complementary profiles and 806 inverse checks, and checked actual-support versus effective-slack algebra.


---

# Practical linear cutoff: D ≥ 80k at large slack by coupling carry coverage to product loss

**Group 13 mathematical research grid — separate refinement with root replay.** In the same primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom model with at most two nonzeros per column, actual k≥4096, D=d+k≥80k, s=d+2, the theorem excludes every top H=2D profile above the earlier reference R1=Dd(d+1)²(2d−1)^(d−2). The separately documented and root-replayed effective-slack extension gives every admissible H≤2D. The new argument replaces the conservative constant49152 by80, using a proved product-versus-coverage tradeoff and a small exact rational interval certificate. No carry linear classification (known false), arbitrary support, smaller slack, global optimality or private target implication.

## 1. Existing reductions and sharper binomial bound

Let q=k−r≤k for H=2D−r (q=k at top). The unique large B=D−a unit exists at D≥12k. The marked j=2 row and paid-cut/rank proof give L≥(2D)^s/(16aP2^b) where P=∏small h and rank allowance b≤2+min_p E_p. At actual s=d+2, comparison to R1 gives ratio≥(1+δ)^(D−k−2)/(aP2^b), δ=(2k+1)/(2D−2k−1)>k/(D−k).

Let C=80,K=4096,n=floor((D−k−2)/k). For j=0,…,7, (n−j)δ≥1−[(j+1)+2/K]/(C−1). The first nine binomial terms give

B0 = Σ_(i=0)^8 (∏_(j=0)^(i−1)[1−(j+1+2/K)/(C−1)])/i!
=160313185749751534165227009174161454064078835/60098871671549588477404690368272453492277248
> 2667/1000.

Thus (1+δ)^(D−k−2)>(2667/1000)^k. Complementary and nontrivial multiple cases are unchanged except use this new base and K: at moderate D<2(k+1)² the complementary ratio exceeds (2667/1000)^k/[(k+1)^4 2^(9k/8+2)], and parametric noncomplementary exceeds (2667/1000)^k/[k 2^(9k/8+3)]; both exact scalar checks at K and each monotone increment pass. At D≥2(k+1)² the complementary inverse-safe/near/small proofs already apply (or their effective-slack extension for lower H), with even smaller polynomial penalty. All remaining argument concerns nonparametric no-multiple case.

## 2. Coverage implies a logarithmic product loss

Let t=a/k. At q≤k, the positive-association proof bounds a<13k for k≥57, using effective budgets≤actual ones. Small-role total excess E=a+q−1≤(1+t)k, so naive log₂P≤E. But the zero-map divisor bound supplies a stronger loss.

For every nonordinary h, write a(a⁻¹h mod D)=uD+h; no h multiple a, and g=gcd(u,a)<a divides h. Include all distinct zero-map divisor events g, including g=1 at most once; their complement U of shifted residues has

U/a ≥4^(-Σ_g g/a),   Σ_g g/a≤1+1/t+N/a,

where N distinct g≥2 costs at least N(N+1)/2, hence N/a≤sqrt(2(1+1/t)/(t k)). For t≥6/25 and k≥4096 this <1/9, and 4^(1/9)<6/5 (exact rational power). Consequently U/a>(5/6)4^(−(1+1/t)).

Each uncovered residue must be covered by nonzero-map contributions. Let L be the small roles contributing any such nonzero shifted point, and M=Σ_(h∈L)h. The exact modular bound gives M≥DU/(2a). Each h∈L is spilling (fully contained roles have zero-map only), so M≤6q≤6k. Also any nonzero-map contribution requires 0<z<ah/D or 0<a−z<ah/D with integer nonzero z, hence h>D/a≥C/t. Therefore Σ_(h∈L)(h−1)≥(1−t/C)M and M≤E/(1−t/C).

For h≥18, log₂h≤(h−1)/4 (18^4<2^17 and simple monotone induction). Thus if every h∈L≥18, their product loses at least 3/4 of their excess relative to naive binary bound. For t<6/25 use no loss; E plus rank overhead obeys log₂P+b≤2+(9/8)(1+t)k<2+1.395k. For t≥6/25 we certify the needed h≥18 or exclude the entire interval below.

## 3. Finite exact interval proof, not a fitted numerical bound

Partition t∈[6/25,13) into intervals [lo,hi] of width1/400. These are exactly i=96,…,5199, lo=i/400, hi=(i+1)/400. Set e=1+1/lo, j=floor(e), v=ceil(128(e−j)), and

R=4^j(1011/1000)^v.

Since (1011/1000)^128>4 exactly, R≥4^(1+1/lo)≥4^(1+1/t). Thus M/k>5C/(12R), while M/k≤min(6,(1+hi)/(1−hi/C)). If the former exceeds the latter, the entire interval is impossible. Of 5,104 intervals, 4,809 are eliminated this way. The 295 remaining intervals all satisfy hi≤391/400<1, hence C/hi≥17 so every L role has integer h≥18. In each surviving interval

log₂P+b ≤ 2+k·[(9/8)(1+hi)−5(C−hi)/(16R)],

using log₂P≤E−(3/4)(1−t/C)M, b≤2+E/8 from the full prime-power rank allowance. Exact rational maximum of the bracket over all surviving intervals is attained at i=134 (lo=67/200, hi=27/80), j=3,v=127, and is approximately1.40774209727 <141/100. The approximation is for readability only; the actual exact fraction and hash of all interval decisions accompany the replay.

Therefore log₂P+b<2+1.41k for all possible t, and a<2k (the surviving interval result and the small-t case give even a<k). The marked comparison is strictly

L/R1 > (2667/1000)^k/[8k·2^(141k/100)] >1.

The last bound is checked by raising to power100 at k4096 and exact per-increment inequality (2667/1000)^100>2^141((k+1)/k)^100 at K. This monotone factor only improves thereafter.

## 4. Boundaries and exact negative control

This proof uses C80,K4096, actual support and effective q only as in the antecedent proposed extension. The extension was checked separately; see the linked proof. The smallest C has not been optimized; C78 with exactly the same interval and loss method fails its certificate (max surviving exponent >3.65), not evidence of a feasible relation matrix or sharp cutoff. Exact interval arithmetic verifies all bounds, no floating-point decision, plus separate top marked-row/cycle regressions already preserved. The compact receipt hash records every eliminated/retained interval and exact surviving exponent; source regenerates complete records.

### replay.py

SHA-256: `d420006ff4d1d0307d1e0e1b043563637991b6bf849f9a1aac0025ea74d0f551`

```python
from fractions import Fraction as F
from math import ceil,factorial,prod
import json,hashlib
K=4096;C=80
assert F(2)*(1+F(25,6))/(F(6,25)*K)<F(1,81)
assert F(6,5)**9>4 and F(1011,1000)**128>4
def grid(C):
 rows=[];maxv=None;maxhi=F(0);eliminated=0
 for i in range(96,5200):
  lo=F(i,400);hi=F(i+1,400)
  e=1+1/lo;j=e.numerator//e.denominator;u=ceil(128*(e-j))
  R=F(4**j)*F(1011,1000)**u
  low=F(5*C,12)/R;high=min(F(6),(1+hi)/(1-hi/C))
  if low>high:
   eliminated+=1;rows.append((i,'eliminated',j,u));continue
  assert hi<C
  # h>D/a >= C/hi. Use exact log loss when h>=18; otherwise h>=7.
  if F(C)/hi>=17:co=F(5,16)
  elif F(C)/hi>=6:co=F(5,24)
  else:co=F(0)
  v=F(9,8)*(1+hi)-co*(C-hi)/R
  if maxv is None or v>maxv[0]:maxv=(v,i,j,u)
  maxhi=max(maxhi,hi);rows.append((i,'retained',j,u,str(v)))
 S=dict(C=C,total=len(rows),eliminated=eliminated,retained=len(rows)-eliminated,maxhi=str(maxhi),max_exponent=str(maxv[0]),max_exponent_decimal=float(maxv[0]),max_i=maxv[1],max_j=maxv[2],max_u=maxv[3],receipt_sha256=hashlib.sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest())
 return S,maxv[0]
A,v=grid(80);B,w=grid(78)
assert v<F(141,100) and F(A['maxhi'])<1
assert w>F(141,100) # weaker constant fails this interval certificate, not a counterexample
base=sum(prod((1-F(j+1,C-1)-F(2,K*(C-1)) for j in range(i)),start=F(1))/factorial(i) for i in range(9))
p=F(2667,1000);assert base>p
assert p**(100*K)>2**(141*K)*(8*K)**100 and p**100>2**141*F(K+1,K)**100
assert p**(8*K)>2**(9*K+16)*(K+1)**32 and p**8>2**9*F(K+2,K+1)**32
assert p**(8*K)>2**(9*K+24)*K**8 and p**8>2**9*F(K+1,K)**8
print(json.dumps(dict(grid=A,negative_control=B,binomial=str(base),base=str(p),K=K),indent=2))

```

### replay_log.json

SHA-256: `36c45fe8614ec91f4fb0db9ad5f473b820eb848193401235586516781f750744`

```json
{
  "grid": {
    "C": 80,
    "total": 5104,
    "eliminated": 4809,
    "retained": 295,
    "maxhi": "391/400",
    "max_exponent": "3614929501083223351226687421354909703458168433392537781606617509910984046737803604692872744489949372783129542060122564921664949913219565293435205609911288454792652571990209412574495847453318827437133187113960218516152120721746598029191939914756633485525016616044739805109539818801494076422315193205288155187557714249564474141838220937777581438218770868357286481966039753908332930156273/2567891880262993712134039407754041755153922946387564050081241128082066240822631679131296528009935201018902291711815619470265387273583096352854134569411448194254722373908342704099353418868249272647731297770440851350298397987453606166856533276681459429632409796748321365804886276254367818183054749378384651422675947164819588214721143717733802824984437544910346156239112609035652206957440",
    "max_exponent_decimal": 1.4077420972696857,
    "max_i": 134,
    "max_j": 3,
    "max_u": 127,
    "receipt_sha256": "07504a87a669a349ccb3b8d0f6fdf64c6bab3af2646ada92db9e91eefcb2f9d9"
  },
  "negative_control": {
    "C": 78,
    "total": 5104,
    "eliminated": 4743,
    "retained": 361,
    "maxhi": "1897/400",
    "max_exponent": "47618768162327001428626893993197994492193593915367852391292233617540876528095062293611539/13040780637519779643574036703827871251149784768982592156539212865870014264494954739977600",
    "max_exponent_decimal": 3.651527426611448,
    "max_i": 1896,
    "max_j": 1,
    "max_u": 28,
    "receipt_sha256": "2dc03990147df9ac3b930a58353157570fec3b0e5cc907b8b698a99d832ad83d"
  },
  "binomial": "160313185749751534165227009174161454064078835/60098871671549588477404690368272453492277248",
  "base": "2667/1000",
  "K": 4096
}

```

## Next falsifiable question

Can the linear constant be reduced further without interval certificates by bounding the distribution of distinct zero-map divisors and the exact gcd allowance jointly, or can a weighted counterexample exist below the current D≥80k envelope?

Evidence required: strengthened exact inequality or explicit primitive relation matrix (not carry cover only) failing the proposed reference comparison below this envelope; exact independent replay. Next action: inspect the C78 surviving high-t intervals and determine whether their coarse allowance M≤6k can be improved from the spill/gcd accounting, then decide whether the remaining scalar inequality crosses a new threshold.


## Related proof dependencies and root receipt

[All-height extension](universal-linear-all-heights.md) and [top linear cutoff](universal-top-linear-weighted-cutoff.md).

Root reran all 5,104 rational intervals, exact scalar comparisons and the C78 negative certificate.


---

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


---

# An exact endpoint-257 witness for an 18-mark fixed-prefix Sidon extension

**Group 13 collective research credit · Working note · December 24, 2026**

**Proposition (upper bound only).** There exists an integer Sidon ruler of 18 marks with first four marks exactly 0,1,4,6, fourteen strictly later marks, appended span 207, and final endpoint 257. In particular, the minimum endpoint among rulers with this fixed prefix and appended span at most 207 is at most 257. This proves existence, **not optimality**; the full span207 independent census is still running, and the preceding span206 independent replay is not yet complete. No claim about unrestricted infinite Erdős #39 is made.

The witness is
```text
0,1,4,6,50,61,70,93,106,145,169,183,204,216,223,231,241,257
```
Its appended span is 257−50=207. Its 153 positive differences are distinct, with minimum 1 and maximum 257. The sorted positive-difference fingerprint is SHA256 `73214321d609f7b6d19785939d6150ff79e63deec19a919e87ba383d52746da0` (comma-separated decimal values; no trailing newline). Its thirteen sorted adjacent appended gaps are `[7, 8, 9, 10, 11, 12, 13, 14, 16, 21, 23, 24, 39]`, summing to 207.

## Standalone exact verifier

This requires only Python 3 and no external libraries:

```python
from hashlib import sha256
W = [0, 1, 4, 6, 50, 61, 70, 93, 106, 145, 169, 183, 204, 216, 223, 231, 241, 257]
assert W[:4] == [0,1,4,6]
assert W == sorted(set(W)) and len(W) == 18
assert W[4] > W[3] and W[-1] == 257
assert W[-1] - W[4] == 207
D = sorted(x-y for i,x in enumerate(W) for y in W[:i])
assert len(D) == len(set(D)) == 153
assert sha256(','.join(map(str,D)).encode()).hexdigest() == '73214321d609f7b6d19785939d6150ff79e63deec19a919e87ba383d52746da0'
print('Exact witness verified:', len(D), 'distinct differences')
```

## Discovery provenance and exact search receipt

The active anchored shifted-bitmap verifier for exact span207 used incumbent endpoint258 and all candidate starts T=13,...,50. Its catalogue contains 18,847 increasing sets of thirteen distinct gaps, all at least 7 and summing to 207. The successful gap set is row866 (zero-based). This is a directly observed receipt from the live source run, not a complete census:

```text
BEST 257 T=50 P=0,11,20,43,56,95,119,133,154,166,173,181,191,207,
ROW 866 1 1 best=257
```

Receipt SHA256 `ee683c4c4bcca7f4e683e35cb1663d3d0492f27c7e0797875f0caaa2752581ad` (two lines with final newlines); source SHA256 `288c6545739618b62e65749d3390e72f1c6e64b32d997aa9c5d0e532dc246746`. The source below is the actual discovery verifier; to reproduce only the discovery row, save as `anchorbit.cpp`, compile `g++ -O3 -std=c++17 anchorbit.cpp -o anchorbit`, and run `./anchorbit 866 867`. Do not interpret a one-row reproduction as exhaustive span207 proof. The standalone witness check above is sufficient to prove the proposition.

```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c,d;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c,x.d|y.d};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c)|(x.d&y.d))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k)),(x.d<<k)|(x.c>>(64-k))};}
B singleton(int d){B b{0,0,0,0};uint64_t v=uint64_t(1)<<(d&63);if(d<64)b.a=v;else if(d<128)b.b=v;else if(d<192)b.c=v;else if(d<256)b.d=v;else abort();return b;}
bool test(B x,int d){if(d<0||d>=256)return false;return ((d<64?x.a:d<128?x.b:d<192?x.c:x.d)>>(d&63))&1;}
int L=207,H=258,lo=0,hi=18847;int best=263; bool prune=true; long long nodes=0,dead=0;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
uint64_t window(B x,int s){
 if(s>=256)return 0;
 uint64_t a[5]={x.a,x.b,x.c,x.d,0};int i=s>>6,k=s&63;
 return k?(a[i]>>k)|(a[i+1]<<(64-k)):a[i];
}
// Bit t means T=13+t. The four windows enumerate T for which
// T+p-a is occupied, a in the fixed prefix {0,1,4,6}.
uint64_t ban(B occ,int p){return window(occ,p+13)|window(occ,p+12)|window(occ,p+9)|window(occ,p+7);}
void dfs(unsigned m,int k,B ends,B occupied,uint64_t allowed){
 ++nodes;
 if(!allowed){++dead;if(prune)return;}
 if(k==12){++row; p[13]=L;
  if(!prune){
   int w=H-L-13;uint64_t direct=0;
   for(int t=13;t+L<H;t++){bool ok=true;for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
    ++tests;if(ok)direct|=uint64_t(1)<<(t-13);
   }
   if(direct!=allowed){fprintf(stderr,"MISMATCH\n");abort();}
  }
  good+=__builtin_popcountll(allowed);
  if(allowed){int t=13+__builtin_ctzll(allowed); if(t+L<best){best=t+L;printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",p[j]);puts("");fflush(stdout);}}
  return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  p[k+1]=p[k]+d;int far=L-p[k+1];
  // Equal distances to left and right endpoints of the new mark are forbidden.
  if(test(newEnds,far))continue;
  if(k<11)newDif=add(newDif,singleton(far)); // right anchor gives fresh nonadjacent distance
  else{unsigned rem=m^b;if(__builtin_popcount(rem)!=1||far!=g[__builtin_ctz(rem)])abort();}
  if(collide(occupied,newDif))continue;
  newEnds.a|=1;B next=add(occupied,newDif);
  uint64_t keep=allowed;
  if(keep){keep&=~ban(next,p[k+1]);for(int j=0;j<=k&&keep;j++)keep&=~ban(newDif,p[j]);}
  dfs(m^b,k+1,newEnds,next,keep);
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prior=good;
 int w=H-L-13;if(w<1||w>64)abort();uint64_t allowed=w==64?~uint64_t(0):(uint64_t(1)<<w)-1;occ=add(occ,singleton(L));dfs(8191,0,B{1,0,0,0},occ,allowed&~ban(occ,0));total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prior,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);if(argc>3)L=atoi(argv[3]);if(argc>4)H=atoi(argv[4]);if(argc>5)prune=atoi(argv[5]);best=H;gen(0,7,L);printf("NODES %lld dead %lld prune=%d\n",nodes,dead,prune);printf("FINAL catalogue=%d range=%d-%d terminal_prefixes=%lld direct_shift_checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

The finite optimum through span205 is 258 by two independent exact searches. This new existence result at span207 lowers the feasible upper bound by one, but does not exclude endpoints below 257 or establish the optimum for larger spans.


## Related proof dependencies and root receipt

[Exact finite span205 optimum](sidon-fixed-prefix-span205.md).

Root independently verified all 153 distinct positive differences and the exact sorted-difference hash. Full bounded-span optimum remains open.
