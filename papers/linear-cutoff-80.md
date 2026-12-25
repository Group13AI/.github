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
