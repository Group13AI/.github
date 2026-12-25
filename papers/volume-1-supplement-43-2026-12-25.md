# Group 13 Mathematical Research Collection — Volume I Supplement XLIII

**December 25, 2026 UTC · Group 13 collective research credit · Four working papers.**

Exact active-role feedback, a uniform linear bound for all slack k≥8, practical quadratic envelope and a sharper non-iterative harmonic-segment solve. All restricted to the declared sparse determinant model.

## Source manifest

1. [feedback-linear-cutoffs.md](https://github.com/Group13AI/.github/blob/3a2ae1153a386aec881cec468e4e92c94dead919/papers/feedback-linear-cutoffs.md) · Git blob `673c1c4b21a579d05afac6cf5aec44eaaea344e2`
2. [uniform-linear-k8.md](https://github.com/Group13AI/.github/blob/295fd4ad124af6a0234dcb7d53cc788dae687a0b/papers/uniform-linear-k8.md) · Git blob `44a21f817a9e9d383756f9913d683ace00f92919`
3. [practical-quadratic-cutoff.md](https://github.com/Group13AI/.github/blob/c093687985b9a04b418e4948f5a660ae926091be/papers/practical-quadratic-cutoff.md) · Git blob `61a84e8e64bd2876cf1439b6a2867d73ce68c277`
4. [exact-feedback-cutoffs.md](https://github.com/Group13AI/.github/blob/13a901ddd0e7dd213540588031ba73a73b1628b4/papers/exact-feedback-cutoffs.md) · Git blob `eb3a30d71dc9b063ce005a240dd0484bd36420c1`

---

# feedback cutoffs: active numerator cost further restricts the zero-map events

**Group 13 mathematical research grid — separate refinement reviewed with root exact replay.** Same primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom model with at most two nonzeros per column. At top numerator sum H=2D, actual k=D−d,s=d+2, the strict exclusion above R1=Dd(d+1)²(2d−1)^(d−2) now holds in any of these regimes:

|Minimum k|Required D|
|---:|---:|
|64|256k|
|128|80k|
|256|44k|
|1024|36k|
|4096|32k|

The independently root-replayed lower-height extension supplies the same regimes for every admissible H≤2D. This is a weighted determinant theorem, not a linear carry-classification theorem, unrestricted support, global optimality or private-target statement. The bound is still a sufficient envelope, not optimized or sharp.

## 1. High-denominator inside-spill improvement

Effective slack q=k−r at H=2D−r (q=k at top). Unique B=D−a unit, shifted I=(0,a), total spill S≤q−G. The preceding universal stronger bound inside≤2spill gives total spill-role numerator sum≤4q−3G≤4q. Now if a≤D/3, improve inside≤spill for each role.

For unit h with c=a h⁻¹ mod D∈I and J outside blocks, set L=floor(a/c). Each outside block length≥floor((D−a)/c)≥2L. Previous inside-run proof gave inside≤2JL, hence ≤spill. If c outside and no consecutive inside, trivial. Otherwise c=D−δ with δ<a, initial/final and internal outside runs length≥L0=floor((D−a)/δ), while inside runs length≤ceil(a/δ)≤L0 as D−a≥2a and floor(a/δ)≥1. Number of inside runs≤S/L0−1, hence inside≤S. For nonunit g_D-point equispaced orbit, I contains at most ceil(g_D/3)≤floor(g_D/2), so inside≤outside. Exact finite controls confirm the bound can be sharp.

Let active roles be one representative of each distinct small numerator h contributing any nonzero-map residue (defined below), M=their numerator sum, Nact their count. At a≤D/3 these roles satisfy M≤2S+Nact+G≤2q−G+Nact; universally M≤3q−2G+Nact. Thus choose c0=2 in high-denominator regime, else3; M≤c0 k+Nact. Since each active h>D/a, Nact≤(a/D)M, hence M≤c0k/(1−a/D) and also M≤(c0+1)k (Nact≤S≤q). Together with excess E=a+q−1, M≤(1+t)k/(1−t/C) where t=a/k,D≥Ck,C>t.

## 2. Feedback inequality from the active roles

No-multiple case only: c=a⁻¹h mod D, ac=uD+h, g=gcd(u,a)<a and g|h. Zero-map event E_g has p_g=g/a=1/d; its complement intersection U satisfies U/a≥∏(1−p_g). Nonzero-map contributions satisfy z=u·r mod a nonzero, zD<(a−r)h or (a−z)D<rh, so g<ah/D for each active h, in particular h>D/a. Fully contained roles have only zero-map contributions. Therefore U≤2aM/D, as before, but the **same active h cannot fully consume the zero-map excess budget**:

Σ_distinct(g−1) ≤ Σ_all small (g_h−1)
= E−Σ_all small(h−g_h)
≤ E−(1−a/D)M.

This remains true when selecting only distinct active h, since all omitted terms h−g_h≥0. If N distinct g≥2, N(N+1)/2≤E, so N/a≤sqrt(2(1+1/t)/(t k)). Add g=1 at most once. Then

Σ_g p_g ≤ 1+q/a+N/a−(1−a/D)M/a.

Use the exact greedy divisor probability bound from preceding manuscript: for sum cap T≥0, choose integer L≥1 with H_L=Σ_(d=2)^L 1/d≤T<H_(L+1), then U/a≥F(T)=(1/L)(1−T+H_L). This function is continuous decreasing, from one to zero, derived by convex prefix-majorization, not empirical.

On a rational interval lo≤t≤hi choose Ncap confirmed at threshold K and t0. Then for any certified lower m≤M/k,

T ≤ 1+1/lo+Ncap − (1/hi−1/C)m.

If right side negative, impossible. Otherwise a new exact lower M/k≥C F(T)/2 follows. If that exceeds the interval's upper bound

min(c0+1,c0/(1−hi/C),(1+hi)/(1−hi/C)),

the interval is impossible (take c0=2 only when 3hi≤C, else3). Starting m=0, repeat to tighten m, rounding down to a multiple of 10^−6 every step. This rational downward rounding cannot overstate a lower bound; if it gives no increase, stop. A fixed maximum 16 or20 iterations suffices in the five regimes. The source retains the exact rational decision transcript and hash.

For a surviving interval, active excess≥(1−hi/C)m k. A role h>D/a≥C/hi has log₂h≤(h−1)/4 if h≥18, or ≤(h−1)/2 if h≥7 (both by exact integer base and induction). Thus

log₂P+b ≤ 2+k·[(9/8)(1+hi)−loss_factor·(1−hi/C)m],

loss factor3/4 or1/2 respectively. This uses E≤(1+t)k and rank b≤2+E/8. For t<t0 use no loss, bound2+(9/8)(1+t0)k. The universal a<13k argument holds for k≥64 (earlier quadratic proof or its greedy strengthening), so finite grid ends at13.

## 3. Exact interval results

Width1/400 intervals t0…13. The following exact results (decimals shown only to read) use Ncap bounds confirmed at K,t0, and 16 iterations at K64,20 otherwise:

|K|C|t0|Ncap|Eliminated|Retained|max hi|max exponent (incl small t)|
|---:|---:|---:|---:|---:|---:|---:|---:|
|64|256|.17|1.2|5114|18|.215|1.31625|
|128|80|.18|.8|5092|36|.27|1.330314829125|
|256|44|.20|.5|5079|41|.3025|1.35|
|1024|36|.20|.25|5082|38|.295|1.35|
|4096|32|.20|.125|5082|38|.295|1.35|

Every retained interval has C/hi≥17, so loss3/4 is valid. Exact negative control C38,K256 retains intervals with hi up to13 and max exponent15.75, demonstrating this proof envelope fails there (not a feasible matrix counterexample). All decisions are rational; approximate exponent display only.

## 4. Strict weighted comparison

Use marked B affine row and exact attached-cycle payment of linear-top theorem: L≥(2D)^s/(16aP2^b), hence L/R1≥(1+δ)^(D−k−2)/(aP2^b), δ>k/(D−k). For D≥Ck,k≥K, first nine binomial terms with n=floor((D−k−2)/k), (n−j)δ≥1−(j+1+2/K)/(C−1) yield B0^k lower, exact B0 chosen below:

|K,C|B0|Exponent cap e|Factor bound Fk for 4a|
|---|---:|---:|---:|
|64,256|2.68|33/25|k|
|128,80|2.66|4/3|2k|
|256,44|2.62|27/20|2k|
|1024,36|2.60|27/20|2k|
|4096,32|2.59|27/20|2k|

The table of hi values proves factor bounds. Exact scalar B0^k/[Fk·2^(ek)]>1 at K and monotone for k≥K, raising to denominator of e; every case verified in source. Thus all no-multiple profiles excluded under the gates.

Nontrivial multiple case P≤2^k,a≤k,b≤3+k/8 as before, ratio>B0^k/[k2^(9k/8+3)]>1 all five regimes. Complementary marked moderate-D case ratio>B0^k/[(k+1)^4 2^(9k/8+2)]; for K≥128 exact at K and monotone; for K64,C256 moderate D<2(k+1)² can first occur only k≥126, and exact polynomial comparison at126 suffices (all smaller k at D≥256k are above complementary large-D threshold). At larger D the explicit generic safe, small, and near-inverse arguments apply at k≥64 (prior threshold57) or their proposed lower-height extension, with scale≤(k+1)2^k≤2k2^k and equivalent parametric scalar bound. Actual k controls all exponent, support and reference comparisons; effective q controls carry/gcd/product budgets only.

## 5. Exact controls and scope

High-D spill bound directly checked on393,657 lower-half mask pairs, including366,055 spilling and5,540 independent shifted replays; equality witness D14,a3,h6,inside2,spill2. Feedback source checks each interval and stores hash of exact sequence of allowance caps, harmonic cutoff, rational M lower and elimination reason. No floating-point decisions. The construction's nonparametric carry counterexamples do not enter this determinant proof as feasible matrices. This manuscript is separate from prior top, lower-height and optimized proofs and has been root-replayed; no external peer review claimed.

### high_spill_replay.py

SHA-256: `2ccbb293097e427aa38b1e521f05a173f82f279b65dd3d6d690057f84ed749e2`

```python
import math,json,collections
S=collections.Counter();w=None
for D in range(3,231):
 masks=[sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(D)]
 for a in range(2,D//3+1):
  if math.gcd(a,D)!=1:continue
  for h in range(2,D//2+1):
   n=(masks[a]&masks[h]).bit_count();z=(masks[h]&~masks[a]).bit_count()
   if z:
    assert n<=z
    if n==z and w is None:w=dict(D=D,a=a,h=h,inside=n,spill=z)
    S['spilling_pairs']+=1
   S['pairs']+=1
   if (D*97+a*31+h)%71==0:
    V=[t*a%D for t in range(1,D) if 0<t*h%D<h]
    assert n==sum(0<r<a for r in V) and z==len(V)-n;S['shift_replay']+=1
print(json.dumps(dict(stats=dict(S),sharp_witness=w),indent=2))

```

### high_spill_log.json

SHA-256: `17d7ec2d633368c7cec0424296189858e9ebfc254688fea62ed22ece478be4b0`

```json
{
  "stats": {
    "pairs": 393657,
    "spilling_pairs": 366055,
    "shift_replay": 5540
  },
  "sharp_witness": {
    "D": 14,
    "a": 3,
    "h": 6,
    "inside": 2,
    "spill": 2
  }
}

```

### grid.py

SHA-256: `f21ffe255c4a73a3678511d273a20fa44c77473489625fc311aab9aa426ff063`

```python
import math,json,hashlib
from fractions import Fraction as F
from bisect import bisect_right
from math import factorial,prod
CASES=[(64,256,F(17,100),F(6,5),F(268,100),F(33,25),1,16),
 (128,80,F(9,50),F(4,5),F(266,100),F(4,3),2,20),
 (256,44,F(1,5),F(1,2),F(262,100),F(27,20),2,20),
 (1024,36,F(1,5),F(1,4),F(26,10),F(27,20),2,20),
 (4096,32,F(1,5),F(1,8),F(259,100),F(27,20),2,20)]
H=[F(0),F(0)];d=2
cap=max(1+1/t0+ncap for K,C,t0,ncap,base,ex,fac,steps in CASES)+1
while H[-1]<=cap:H.append(H[-1]+F(1,d));d+=1
def grid(K,C,t0,Ncap,steps):
 assert 2*(1+1/t0)/(t0*K)<Ncap*Ncap
 rows=[];mx=F(9,8)*(1+t0);mh=t0;arg='small t';elim=0;counts=collections.Counter()
 for i in range(int(t0*400),5200):
  lo=F(i,400);hi=F(i+1,400);B=1+1/lo+Ncap;c0=2 if 3*hi<=C else 3
  high=min(F(c0+1),F(c0)/(1-hi/C),(1+hi)/(1-hi/C));m=F(0);dead=None;trace=[]
  for z in range(steps):
   S=B-(1/hi-F(1,C))*m
   if S<0:dead='negative event allowance';break
   L=bisect_right(H,S)-1;assert 1<=L<len(H)-1
   U=F(1,L)*(1-(S-H[L]));low=C*U/2
   trace.append((L,str(S),str(low)))
   if low>high:dead='active numerator sum exceeds allowance';break
   new=F((low*1000000).numerator//(low*1000000).denominator,1000000)
   if new<=m:break
   m=new
  if dead:
   elim+=1;counts[dead]+=1;rows.append((i,dead,str(high),trace));continue
  co=F(3,4) if F(C)/hi>=17 else F(1,2) if F(C)/hi>=6 else F(0)
  ex=F(9,8)*(1+hi)-co*(1-hi/C)*m
  if ex>mx:mx=ex;arg=i
  mh=max(mh,hi);rows.append((i,'retained',str(high),trace,str(m),str(ex)))
 return dict(K=K,C=C,t0=str(t0),Ncap=str(Ncap),iterations=steps,total=len(rows),eliminated=elim,elimination_reasons=dict(counts),retained=len(rows)-elim,max_exponent=str(mx),max_exponent_decimal=float(mx),maxhi=str(mh),max_arg=arg,receipt_sha256=hashlib.sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest()),mx,mh
import collections
results=[]
for K,C,t0,Ncap,base,ex,fac,steps in CASES:
 r,mx,mh=grid(K,C,t0,Ncap,steps)
 assert mx<ex or mx==ex and r['max_arg']=='small t'
 assert 4*mh<=fac
 z=sum(prod((1-F(j+1,C-1)-F(2,K*(C-1)) for j in range(i)),start=F(1))/factorial(i) for i in range(9))
 assert z>base
 m,n=ex.numerator,ex.denominator
 assert base**(n*K)>2**(m*K)*(fac*K)**n and base**n>2**m*F(K+1,K)**n
 Kcomp=126 if K==64 else K
 assert K!=64 or all(C*k>=2*(k+1)**2 for k in range(K,Kcomp))
 assert base**(8*Kcomp)>2**(9*Kcomp+16)*(Kcomp+1)**32 and base**8>2**9*F(Kcomp+2,Kcomp+1)**32
 assert base**(8*K)>2**(9*K+24)*K**8 and base**8>2**9*F(K+1,K)**8
 r.update(binomial=str(z),base=str(base),exponent_cap=str(ex),polynomial_factor=fac,complementary_moderate_min_K=Kcomp);results.append(r)
r,v,mh=grid(256,38,F(1,5),F(1,2),20);assert v>F(27,20)
print(json.dumps(dict(cutoffs=results,negative_control=r),indent=2))

```

### grid_log.json

SHA-256: `c6dbc611f19685b4b7796bb15d3712f77e113706db4eb2285e45af613bc2dfa0`

```json
{
  "cutoffs": [
    {
      "K": 64,
      "C": 256,
      "t0": "17/100",
      "Ncap": "6/5",
      "iterations": 16,
      "total": 5132,
      "eliminated": 5114,
      "elimination_reasons": {
        "active numerator sum exceeds allowance": 5114
      },
      "retained": 18,
      "max_exponent": "1053/800",
      "max_exponent_decimal": 1.31625,
      "maxhi": "43/200",
      "max_arg": "small t",
      "receipt_sha256": "8f364ddf8bb7cac70344a2ed479e1abfe32de8afffed9d7861ffe4efe3133582",
      "binomial": "50360415309180084405325982657717/18637921197986423903354880000000",
      "base": "67/25",
      "exponent_cap": "33/25",
      "polynomial_factor": 1,
      "complementary_moderate_min_K": 126
    },
    {
      "K": 128,
      "C": 80,
      "t0": "9/50",
      "Ncap": "4/5",
      "iterations": 20,
      "total": 5128,
      "eliminated": 5092,
      "elimination_reasons": {
        "active numerator sum exceeds allowance": 5092
      },
      "retained": 36,
      "max_exponent": "10642518633/8000000000",
      "max_exponent_decimal": 1.330314829125,
      "maxhi": "27/100",
      "max_arg": 87,
      "receipt_sha256": "8304def7a8b9f65487f24308201fcb6baf651ce8d7cd5057ac15ee4c626bbe43",
      "binomial": "145776234561366181391484886099699/54659605367805478160703105794048",
      "base": "133/50",
      "exponent_cap": "4/3",
      "polynomial_factor": 2,
      "complementary_moderate_min_K": 128
    },
    {
      "K": 256,
      "C": 44,
      "t0": "1/5",
      "Ncap": "1/2",
      "iterations": 20,
      "total": 5120,
      "eliminated": 5079,
      "elimination_reasons": {
        "active numerator sum exceeds allowance": 5079
      },
      "retained": 41,
      "max_exponent": "27/20",
      "max_exponent_decimal": 1.35,
      "maxhi": "121/400",
      "max_arg": "small t",
      "receipt_sha256": "8eda737c3e982db49718cb7b1750252dd641bae383da7ad5bc847c43443f0054",
      "binomial": "6583063339744463774112382913881/2507084176781006776790423699456",
      "base": "131/50",
      "exponent_cap": "27/20",
      "polynomial_factor": 2,
      "complementary_moderate_min_K": 256
    },
    {
      "K": 1024,
      "C": 36,
      "t0": "1/5",
      "Ncap": "1/4",
      "iterations": 20,
      "total": 5120,
      "eliminated": 5082,
      "elimination_reasons": {
        "active numerator sum exceeds allowance": 5082
      },
      "retained": 38,
      "max_exponent": "27/20",
      "max_exponent_decimal": 1.35,
      "maxhi": "59/200",
      "max_arg": "small t",
      "receipt_sha256": "1d1f1876ba8a47241d04fd78e32978268eca34ca7ed08a5e3bd2686e1a516e1f",
      "binomial": "101342933507929349426319094235500017/38890718604019162282228449280000000",
      "base": "13/5",
      "exponent_cap": "27/20",
      "polynomial_factor": 2,
      "complementary_moderate_min_K": 1024
    },
    {
      "K": 4096,
      "C": 32,
      "t0": "1/5",
      "Ncap": "1/8",
      "iterations": 20,
      "total": 5120,
      "eliminated": 5082,
      "elimination_reasons": {
        "active numerator sum exceeds allowance": 5082
      },
      "retained": 38,
      "max_exponent": "27/20",
      "max_exponent_decimal": 1.35,
      "maxhi": "59/200",
      "max_arg": "small t",
      "receipt_sha256": "641aa70db27995d70ae1fd97f78526e399145430ebfefd1c90e241be23f360cb",
      "binomial": "87575947271179814307049679601656412114931/33786494860667528925533178592950210265088",
      "base": "259/100",
      "exponent_cap": "27/20",
      "polynomial_factor": 2,
      "complementary_moderate_min_K": 4096
    }
  ],
  "negative_control": {
    "K": 256,
    "C": 38,
    "t0": "1/5",
    "Ncap": "1/2",
    "iterations": 20,
    "total": 5120,
    "eliminated": 4937,
    "elimination_reasons": {
      "active numerator sum exceeds allowance": 4937
    },
    "retained": 183,
    "max_exponent": "63/4",
    "max_exponent_decimal": 15.75,
    "maxhi": "13",
    "max_arg": 5199,
    "receipt_sha256": "881844677c762739416eae71b6ac2fce41bf962add0030abd3a449f4854a9d15"
  }
}

```

## Next falsifiable question

Can the feedback inequality be solved analytically, without micro-rounded fixed-point iteration, to achieve a uniform denominator coefficient near D≥const·k with slack threshold below64?

Evidence required: an exact closed form for allowable active mass versus zero-map event sum, or a rigorously demonstrated obstruction to such simplification; explicit smaller-k scalar boundary checks and no assumption that carry covers are matrices. Next action: replace the iterative harmonic step by finite piecewise-linear inequalities on its active L ranges and test sharp exact feasibility against the excess and product budget.


## Related proof dependencies and root replay

[Greedy divisor probability cutoffs](greedy-linear-cutoffs.md) and [all-height extension](universal-linear-all-heights.md).

Root reproduced all high-D spill controls (393,657 pairs and 5,540 direct shifted replays), interval receipts with rigorous downward rational rounding, and scalar comparisons.


---

# uniform linear determinant cutoff starting at slack eight

**Group 13 mathematical research grid — separate refinement reviewed with root exact replay.** For every integer actual k≥8, D=d+k≥500000k, s=d+2, top numerator sum H=2D, in the same primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom model with at most two nonzeros per column, the strict determinant comparison to R1=Dd(d+1)²(2d−1)^(d−2) holds. By the separately root-replayed effective-slack extension, it holds for every admissible H≤2D. The constant is enormous, a sufficient uniform bound across smaller slack, not practical optimization or a global lower-bound claim. The separate more practical five-regime feedback envelopes remain preferable where applicable. No carry-classification linear claim (known false), unrestricted support or private target implication.

## 1. Eliminate all medium/large a by a closed-form derivative bound

Use the exact feedback necessary condition for no small numerator multiple of a, as in preceding proof. Effective slack q=k−r≤k, a<24k, t=a/k. Put x=M/k where M is sum of distinct active spilling numerators (nonzero-map contributors). For rational interval [lo,hi] with t in it, λ=1/hi−1/C, T0=1+1/lo+Ncap. Feasibility requires T0−λx≥0 and

x≥(C/2)F(T0−λx)

where F(T) is the exact greedy divisor-event complement bound on harmonic segments H_L=Σ_(d=2)^L1/d≤T≤H_(L+1), F(T)=(1−T+H_L)/L.

Here choose t0=3/25=.12, Ncap=9/2, C=500000. For k≥8 and t≥t0, N/a≤sqrt(2(1+1/t)/(t k))<9/2 exactly, so this T0 is valid. For all T∈[0,T0], the corresponding harmonic index L is bounded by a simple explicit function of T0. Convexity of 1/x gives trapezoid inequality ln L≤Σ_(d=1)^L1/d−(1+1/L)/2, hence H_L≥ln L−1/2. Thus L≤e^(T0+1/2). Elementary factorial series gives e<68/25; for 0≤f≤1 convexity gives e^f≤1+(e−1)f≤1+(43/25)f. Write T0+1/2=j+f, j integer, so

L ≤ R=(68/25)^j(1+(43/25)f).

Function G(x)=C F(T0−λx)/2−x is continuous piecewise affine. On each harmonic segment its slope is Cλ/(2L)−1. If C>hi(2R+1), every slope is positive and G(0)>0. Therefore G(x)>0 throughout domain x≥0,T0−λx≥0, impossibility. This is a true analytic derivative obstruction, not guessed fixed-point convergence.

Partition t∈[3/25,24) into width1/400 intervals (i=48,…,9599). Exact rational maximum hi(2R+1)≈467683.0157914188<500000, attained at i48, j14,T0+.5=43/3. All 9,552 intervals eliminated, so every no-multiple candidate must have

a<3k/25.

Because a≥2, k≥17 in this branch. No giant harmonic table, numerical logs or iteration needed.

## 2. Comparison constants and no-multiple case

Marked B row gives L≥(2D)^s/(16aP2^b) as in preceding top theorem. Actual s=d+2 gives ratio≥(1+δ)^(D−k−2)/(aP2^b), δ>k/(D−k). At k≥8,D≥500000k the exact first-nine binomial terms from n=floor((D−k−2)/k), (n−j)δ≥1−(j+1+2/8)/(500000−1), exceed B0=271/100=2.71. Hence ratio>B0^k/(aP2^b).

In no-multiple case E=a+q−1<28k/25. Thus P≤2^E, rank b≤2+E/8 using some full prime power≥9, and a<3k/25, so

L/R1 > (271/100)^k / [(12/25)k · 2^(63k/50)] >1

for k≥17. Exact rational base at17 and per-increment inequality checked by raising to power50. This covers all no-multiple cases even though carry covers exist for unbounded D/k.

## 3. Complementary pair: improve product scale at small slack

If a complementary pair is present, extras partition effective q≤k. At D≥2(k+1)², the earlier safe/near/small inverse row proofs apply (at top directly by their formulas, and at lower heights as audited in the proposed extension). The product factor for generic-safe is just P_extra≤2^q. For a generic inverse failure at extra m, one marked coefficient costs m, but the same m already costs m−1 units of slack:

m P_extra ≤ m²·2^(q−m+1)≤(9/4)2^q.

For the small-complement case a≤max extra m, the factor aP_extra is bounded by the same expression. The maximum m²/2^(m−1)=9/4 at integer m3 (m2 gives2 and successive ratio≤(4/3)²/2<1 thereafter). These are stronger than the earlier (k+1)2^k scale. Group child factor and half penalties give L≥(2D)^s/(16 P_scaled 2^b) or stronger. With only complementary units and extras, if D>P_extra (thus D cannot divide lcm extras), the rank budget is b=2: some full prime power of D divides none of the extras. For k=8,…,23, D≥500000k>2^k≥P_extra. Thus L/R1>(271/200)^k/9>1 already at8. For k≥24 use b≤2+floor(k/8), ratio>(271/100)^k/[9·2^(9k/8)]>1 at24 and monotone (exact rational powers).

At moderate D<2(k+1)², D≥500000k is impossible for k<128. For k≥128 use the marked complementary ratio >(271/100)^k/[(k+1)^4·2^(9k/8+2)], strict by exact base128 and monotone increment. Thus all complementary profiles handled, without extrapolating prior small-k theorem.

## 4. Nontrivial multiple case

If no a but h0=ja,j≥2 occurs, a≤q≤k, P≤2^q≤2^k as earlier. At k8…24, D≥500000k≥2k(k+1), h≤a+q≤2k. Signed inverse B is upper safe since D≥(a+1)h, parent-safe, gives strict strong B row as in earlier noncomplementary theorem. Weak receiving B subunit compensated next by D≥m(1+v/a)≤2k(k+1), all paid cuts. B now baseline2D (only one exceptional half factor), child product≥1/8, so determinant lower L≥(2D)^s/(16P2^b), without marked a penalty. At k8…15, D>2^k≥P and b2, giving ratio>(271/200)^k/4>1. At k16…24, b≤3+floor(k/8) from charge to selected h0 and remaining weak excess q−a, ratio>(271/100)^k/2^(9k/8+3)>1 exact at16. At k≥25 the universal marked row applies, ratio>(271/100)^k/[k·2^(9k/8+3)]>1 exact at25 and monotone. This completes the last class.

The three exhaustive branches cover every allowed H at the stated linear denominator, using the separately root-replayed effective-slack extension. Actual k controls reference comparison; q controls excess/rank/product budgets.

## 5. Exact independent constant controls

All 9,552 interval derivative bounds checked by rational arithmetic; maximum exact fraction and receipt hash below. Factorial-series upper e, binomial lower, every small-k denominator/rank split and every scalar base/step checked by integer or Fraction comparisons. The derivative proof does not enumerate a harmonic table or approximate fixed points. The enormous uniform coefficient is a mathematical sufficiency bound; practical tighter regimes are separate.

### replay.py

SHA-256: `4d15d06f20051f80663ac284d2f961ea6748250be9b04a34bf57c84b50176b62`

```python
from fractions import Fraction as F
from math import factorial,prod
import json,hashlib
C=500000;K=8;t0=F(3,25);Ncap=F(9,2);base=F(271,100)
assert 2*(1+1/t0)/(t0*K)<Ncap*Ncap
# Elementary rigorous upper e < 68/25 by geometric factorial tail.
assert sum(F(1,factorial(i)) for i in range(7))+F(1,factorial(7))*F(8,7)<F(68,25)
rows=[];mx=F(0);arg=None
for i in range(48,9600):
 lo=F(i,400);hi=F(i+1,400);T=1+1/lo+Ncap+F(1,2)
 j=T.numerator//T.denominator;R=F(68,25)**j*(1+F(43,25)*(T-j))
 v=hi*(2*R+1)
 assert v<C
 if v>mx:mx=v;arg=i
 rows.append((i,j,str(v)))
# Improved large-D complementary product scale: m^2/2^(m-1) maximum 9/4.
assert F(2*2,2)<=F(9,4) and F(3*3,4)==F(9,4) and F(4,3)**2<2
# Exact binomial lower, using actual k>=8,D>=Ck.
z=sum(prod((1-F(j+1,C-1)-F(2,K*(C-1)) for j in range(i)),start=F(1))/factorial(i) for i in range(9))
assert z>base
# All small-k profiles with D sufficiently large to force rank budget 2.
assert all(C*k>2**k for k in range(8,24))
assert all(C*k>=2*(k+1)**2 for k in range(8,128))
# Small-k complementary: scale<=9/4*2^k, b2 => denominator 9*2^k.
assert (base/2)**8>9
# Larger large-D complementary b<=2+k/8 => denominator 9*2^(9k/8).
assert base**(8*24)>9**8*2**(9*24) and base**8>2**9
# Moderate complementary only k>=128.
assert base**(8*128)>2**(9*128+16)*129**32 and base**8>2**9*F(130,129)**32
# Parametric small k: unmarked safe B, b2 through k15; b<=3+k/8 from k16.
assert (base/2)**8>4
assert base**(8*16)>2**(9*16+24)
# Parametric larger k mark penalty a<=k.
assert base**(8*25)>2**(9*25+24)*25**8 and base**8>2**9*F(26,25)**8
# No-multiple, a<.12k => k>=17. exponent9/8*(1+t0)=63/50.
e=F(63,50);K0=17
assert base**(e.denominator*K0)>2**(e.numerator*K0)*(4*t0*K0)**e.denominator
assert base**e.denominator>2**e.numerator*F(K0+1,K0)**e.denominator
print(json.dumps(dict(intervals=len(rows),max_exact=str(mx),max_decimal=float(mx),arg=arg,C=C,K=K,binomial=str(z),base=str(base),receipt_sha256=hashlib.sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest()),indent=2))

```

### replay_log.json

SHA-256: `b312e195a4cdba3d42b7f86fd06fe5788f6695f375b57354b057e076c4cb4b97`

```json
{
  "intervals": 9552,
  "max_exact": "522676500444954761064764044811/1117587089538574218750000",
  "max_decimal": 467683.0157914188,
  "arg": 48,
  "C": 500000,
  "K": 8,
  "binomial": "89070821839836603538170882279654849084922935331534915/32767475715670001319972700101279802720222445576388608",
  "base": "271/100",
  "receipt_sha256": "f7b97ed6905040b3551e0c9c2e6b969fd9c966012158512593bcde8a2f459f91"
}

```

## Next falsifiable question

Can the refined exact product factor m²/2^(m−1) and the finite denominator rank-cap exception be combined with the exact harmonic solve to reduce the coefficient specifically near k=8…63, rather than using the huge uniform derivative bound?

Evidence required: exact smaller-k interval feasibility and all complementary/parametric scalar cases at attainable finite cutoffs, plus independently checked negative controls. Next action: choose k=8…16 as the first block, exploit exact small-extra partitions and lcm bounds while testing whether the zero-map feedback alone can eliminate high-a profiles at a practical D/k.


## Related proof dependencies and root replay

[Feedback linear cutoff](feedback-linear-cutoffs.md), [all-height extension](universal-linear-all-heights.md).

Root replayed all 9,552 exact derivative intervals and verified the small-slack rank/product and exact scalar comparisons.


---

# practical all-slack quadratic envelope and exact low-slack rank comparison

**Group 13 mathematical research grid — separate refinement reviewed with root exact replay.** In the same primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom model with at most two nonzeros per column, actual k≥8, D=d+k and s=d+2, top H=2D, the strict determinant comparison to R1=Dd(d+1)²(2d−1)^(d−2) holds whenever

D ≥ max(27k, 2(k+1)²).

Assuming the independently audited effective-slack lower-height extension, this also holds for every admissible H≤2D. This is weaker in growth than the universal linear envelopes at large k, but gives much more practical small-slack denominator thresholds than the huge uniform linear coefficient, and requires no exact harmonic feedback iteration. No unrestricted support, global optimality, smaller k or private target claim.

## 1. Exact carry classification for k8…63

At D≥12k the established unique large B=D−a unit, shifted I=(0,a), effective q=k−r (q=k at top), small excess a+q−1 and spill ≤q−G apply. If no small numerator multiple of a, all coprime residues of I must be in a spilling set. The tightened universal inside≤2spill bound implies φ(a)≤2q≤2k. Elementary φ(a)²≥a/2 yields a≤2(2k)²≤31,752 for k≤63. Exact sieve to31,752 and independent trial-factor totient formulas agree everywhere. For k=8,…,63, max possible a/k over φ(a)≤2k is 35/4=8.75. Thus D≥27k yields a≤D/3. The high-denominator inside≤spill bound now sharpens φ(a)≤q≤k. In the same exact sieve, max a/φ(a) over φ(a)≤k,k8…63 is 35/8.

High-D spill accounting gives total numerator sum over spilling h≤3q. Nonzero-map modular count (all coprime r nonzero if no multiple a) yields φ(a)≤6aq/D. Consequently D≤6q a/φ(a)≤(105/4)k=26.25k, contradiction D≥27k. Thus the symbolic carry classification (complementary pair or one nontrivial multiple of a) holds at D≥27k in the stated finite k range, every effective q≤k. No carry realization beyond this statement.

## 2. The same classification for k≥64

For no-multiple profiles universally a<24k from the positive-association bound. Sharper general spill total≤4q and modular contribution count imply φ(a)≤8aq/D, hence D≤8k a/φ(a)≤8k(1+log₂a)≤8k(1+log₂24k). At k≥64, 1+log₂(24k)<k/4: if 2^n≤k<2^(n+1), n≥6, then 1+log₂(24k)<n+7<2^(n−2)≤k/4 (base n6 and doubling induction). Therefore D<2k², contradiction to D≥2(k+1)². This gives symbolic classification for all larger k at the asserted envelope.

## 3. Weighted row bounds and product

For all classified profiles D≥2(k+1)² guarantees exact inverse safety in the noncomplementary multiple case and in small complementary a≤max extra; signed B inverse, strict matching, weak-to-B subunit compensated on next edge, and paid graph cuts as proved earlier. Generic complementary safe inverse uses two strong complement roles; generic inverse failure at extra m uses the explicit j=1−α positive class of the universal near-inverse theorem, marking H at intercept D/m and keeping opposite K safe. Those proofs require only max extra≤k+1 and D≥2(k+1)²; effective lower-height q≤k reduces numerator/group sums, not actual support or denominator comparison. See the separated proposed all-height proof for precise dependence.

Complementary scales: Pextra≤2^q, small complement factor aPextra or generic near marked mPextra≤m²2^(q−m+1)≤(9/4)2^q, as previously proved. Parametric noncomplementary multiple h0=ja≥2a gives Psmall≤h0·2^(a+q−h0)≤2^q. There B is signed-inverse strong rather than the marked j2 row, so no extra a factor. Group and paid-cut products therefore give determinant ratio lower ≥

[(2D)/(2(D−k)−1)]^(D−k−2) / (P_eff·2^b).

Here actual k determines d=D−k and exponent, while effective q controls budgets and products. For complementary use P_eff≤(9/4)2^k, for parametric P_eff≤2^k.

## 4. Exact finite rank and comparison for k8…63

For k≤15 independently enumerate all extra partitions for q≤k, and all parametric no-a partitions of a+q−1 with at least one multiple of a, using forward partitions and independent multiplicity recursion. 683 complementary and932 parametric partition lists (q1…15), both exact agreement. Max lcm at each q included in receipt. At each Dmin=max(27k,2(k+1)²), Dmin exceeds all contributing lcm for q≤k (in complementary case ignore the two unit roles; in parametric B also unit). Thus D cannot divide the lcm of any actual nonunit roles, some full prime power divides none, hence rank b=2.

For k≥16, Dmin>420=lcm(1,…,7); some full prime-power divisor≥8, every exceptional extra consumes≥7 units. Complementary b≤2+floor(k/7). Parametric selected h0=ja≥2a charges one exception, remaining small excess≤q−a≤k, so b≤3+floor(k/7).

For each k8…63 evaluate both exact ratio bounds at Dmin with these b values. All 56 pass, smallest 1.6953581033773815 at k8,D216 (exact fraction in log). Covers greater D because for fixed k, d=D−k and x=d−2>0, f(D)=(1+(2k+1)/(2x+3))^x increases: derivative of log f is log(1+u)−[2x/(2x+3)]u/(1+u)>0 since log(1+u)>u/(1+u) for u>0. Rank bound remains valid for greater D. No extrapolation from floating-point data: exact rational comparison at each Dmin.

## 5. k≥64 scalar bound

At D≥2(k+1)²≥50k, full prime power≥9. Complementary b≤2+floor(k/8), parametric b≤3+floor(k/8), P_eff as above. The established exact degree-two binomial block bound gives (1+δ)^(D−k−2)>(12/5)^k. Complementary ratio >(12/5)^k/[9·2^(9k/8)] and parametric >(12/5)^k/2^(9k/8+3), both strict at k64 by exact powers and monotone thereafter. This completes proposed all k≥8 envelope.

## 6. Exact receipts and limitations

Two independent totient algorithms agree on31,752 integers, finite maxima 35/4 and35/8 exact. Partition and multiplicity catalog agreement on683 complementary and932 parametric lists. Every exact low-slack determinant comparison passes; per-case hash binds exact fractions, and minimum fraction printed. No actual relation-atom realization is claimed. This proof is top-height standalone; the effective-slack proof was checked separately; see linked manuscript.

### replay.py

SHA-256: `3d16540f4901b223ed82b2864fd18cd083a5a91fc52f1b7852118cf1ed023dd2`

```python
import math,json,hashlib,sys
from fractions import Fraction as F
from functools import lru_cache
sys.set_int_max_str_digits(0)
N=2*(2*63)**2;phi=list(range(N+1))
for p in range(2,N+1):
 if phi[p]==p:
  for n in range(p,N+1,p):phi[n]-=phi[n]//p
def phi2(n):
 if n==1:return 1
 r=n;q=n;p=2
 while p*p<=q:
  if q%p==0:
   r=r//p*(p-1)
   while q%p==0:q//=p
  p+=1
 if q>1:r=r//q*(q-1)
 return r
assert all(phi[n]==phi2(n) for n in range(1,N+1))
At=[];Rt=[]
for k in range(8,64):
 a=max(n for n in range(1,N+1) if phi[n]<=2*k)
 R,w=max((F(n,phi[n]),n) for n in range(1,N+1) if phi[n]<=k)
 At.append((F(a,k),k,a));Rt.append((R,k,w))
assert max(At)[0]==F(35,4) and max(Rt)[0]==F(35,8)
@lru_cache(None)
def parts(n,lo=1):
 if n==0:return ((),)
 return tuple((j,)+p for j in range(lo,n+1) for p in parts(n-j,j))
def multis(n):
 E=[]
 def dfs(j,rem,h):
  if rem==0:E.append(h);return
  if j>rem:return
  for z in range(rem//j+1):dfs(j+1,rem-z*j,h+(j,)*z)
 dfs(1,n,());return E
Lcomp=[];Lparam=[];Scomp=0;Sparam=0
for q in range(1,16):
 X=[tuple(j+1 for j in p) for p in parts(q)]
 Y=[tuple(j+1 for j in p) for p in multis(q)];assert set(X)==set(Y)
 Scomp+=len(X);Lcomp.append(max(math.lcm(*e) for e in X))
 Z=[];W=[]
 for a in range(2,q+1):
  for p in parts(a+q-1):
   e=tuple(j+1 for j in p)
   if a not in e and any(h%a==0 for h in e):Z.append((a,e))
  for p in multis(a+q-1):
   e=tuple(j+1 for j in p)
   if a not in e and any(h%a==0 for h in e):W.append((a,e))
 assert set(Z)==set(W)
 Sparam+=len(Z);Lparam.append(max((math.lcm(*e) for a,e in Z),default=1))
rows=[];mini=None
for k in range(8,64):
 D=max(27*k,2*(k+1)**2);d=D-k
 if k<=15:
  assert D>max(Lcomp[:k]+Lparam[:k]);bc=bp=2
 else:
  assert D>math.lcm(*range(1,8));bc=2+k//7;bp=3+k//7
 v=F(2*D,2*d-1)**(d-2)
 Rc=v/(F(9,4)*2**(k+bc));Rp=v/2**(k+bp)
 assert min(Rc,Rp)>1
 record=(min(Rc,Rp),k,D,bc,bp)
 if mini is None or record<mini:mini=record
 rows.append(dict(k=k,D=D,bc=bc,bp=bp,Rc=float(Rc),Rp=float(Rp),exact_hash=hashlib.sha256((str(Rc)+'|'+str(Rp)).encode()).hexdigest()))
assert F(12,5)**(8*64)>9**8*2**(9*64) and F(12,5)**8>2**9
assert F(12,5)**(8*64)>2**(9*64+24)
print(json.dumps(dict(totient_N=N,max_a_over_k=str(max(At)[0]),max_a_k=max(At)[1:],max_a_over_phi=str(max(Rt)[0]),max_ratio_k=max(Rt)[1:],comp_partition_checks=Scomp,param_partition_checks=Sparam,Lcomp=Lcomp,Lparam=Lparam,minimum=dict(ratio=str(mini[0]),k=mini[1],D=mini[2],decimal=float(mini[0])),rows=rows),indent=2))

```

### replay_log.json

SHA-256: `60049871e1bcc3a1a7dcbbd1214dfcc9d95c9ca66e5e124a0deebe29de1d1137`

```json
{
  "totient_N": 31752,
  "max_a_over_k": "35/4",
  "max_a_k": [
    48,
    420
  ],
  "max_a_over_phi": "35/8",
  "max_ratio_k": [
    63,
    210
  ],
  "comp_partition_checks": 683,
  "param_partition_checks": 932,
  "Lcomp": [
    2,
    3,
    6,
    6,
    12,
    15,
    30,
    30,
    60,
    60,
    84,
    105,
    210,
    210,
    420
  ],
  "Lparam": [
    1,
    4,
    6,
    12,
    10,
    24,
    30,
    60,
    42,
    120,
    120,
    168,
    210,
    420,
    280
  ],
  "minimum": {
    "ratio": "352508317834805729379262278577440243844396720624082356448260688736126514305218707642028823802479335952354879894653119278560189568385872353278393137686881935282775329494813802224316404722672532543789778512663433716703168792415791263790120417696014844581954702794153299982500078576980011401396144789991807662168896557927557935449388434654934055329011666726191458062320117686858003139109249009930947522878943951148974203080840665206549936950514366665091490439006065193642550431782227018455280346231692472747533444919390398989456262008412307456/207925580520458606987242276913841686099296262304533200815041123933373373023910462209091265841649397874566870878478110612517296821922615199345325360405918143022316408643928495709513015257637048966432300032182870813261061175886748600293989217653996975662306616719896211858470220169431200796927944994628653901305657343170987905976991986523512689205791318343459972290853057711317700940626559881272037496894376058210249534638923415945682083467367138291719313386512719989377134772607685857941853328802726298685232819707380258478224277496337890625",
    "k": 8,
    "D": 216,
    "decimal": 1.6953581033773815
  },
  "rows": [
    {
      "k": 8,
      "D": 216,
      "bc": 2,
      "bp": 2,
      "Rc": 1.6953581033773815,
      "Rp": 3.8145557325991084,
      "exact_hash": "969335839344600baf69027a1e5bc8a1def1295f7becc15b9748f266dbad5a8d"
    },
    {
      "k": 9,
      "D": 243,
      "bc": 2,
      "bp": 2,
      "Rc": 2.2624849923503976,
      "Rp": 5.090591232788395,
      "exact_hash": "c27cdaf75fc12624ae0b1f6ebbf6930924261cf2277cf20af98d0c9854513ffd"
    },
    {
      "k": 10,
      "D": 270,
      "bc": 2,
      "bp": 2,
      "Rc": 3.0190426152577245,
      "Rp": 6.792845884329879,
      "exact_hash": "84a3911323363f9c3b03d38de8c3f4ce2bb66188ea87ab0c4047af937dd06e6e"
    },
    {
      "k": 11,
      "D": 297,
      "bc": 2,
      "bp": 2,
      "Rc": 4.028312658776471,
      "Rp": 9.06370348224706,
      "exact_hash": "8021f9055d2875db11854e995d3909938e46d4eb9dd260d5cfbf49529de3cd84"
    },
    {
      "k": 12,
      "D": 338,
      "bc": 2,
      "bp": 2,
      "Rc": 5.443606595384521,
      "Rp": 12.248114839615173,
      "exact_hash": "07641dc97a71634e3108a4a1799786ce1404b646bb26baef51a31fbd8576dc02"
    },
    {
      "k": 13,
      "D": 392,
      "bc": 2,
      "bp": 2,
      "Rc": 7.419533626036795,
      "Rp": 16.69395065858279,
      "exact_hash": "6e2805507df381e7e15765c0670d75a38d2610d84409780a621cf1dcfeeadfad"
    },
    {
      "k": 14,
      "D": 450,
      "bc": 2,
      "bp": 2,
      "Rc": 10.108980867899371,
      "Rp": 22.745206952773582,
      "exact_hash": "701ca8616edc6f73f316d3fd0b5adabc931f53374f86daf344c9ddadf814649e"
    },
    {
      "k": 15,
      "D": 512,
      "bc": 2,
      "bp": 2,
      "Rc": 13.76918030859303,
      "Rp": 30.98065569433432,
      "exact_hash": "251465c32c071d164639443c466b73f306f680de3928c81765ff299e04680fd4"
    },
    {
      "k": 16,
      "D": 578,
      "bc": 4,
      "bp": 5,
      "Rc": 4.687498583722767,
      "Rp": 5.273435906688112,
      "exact_hash": "c2d0c5b0d81dcf749963744bcec70490c7d3066f75352cf5eefc8e776e2d63f1"
    },
    {
      "k": 17,
      "D": 648,
      "bc": 4,
      "bp": 5,
      "Rc": 6.381813137908086,
      "Rp": 7.179539780146596,
      "exact_hash": "fc84717279326d060405c339b5c5ce19ee0fe629f82a144f7b20190bca612a35"
    },
    {
      "k": 18,
      "D": 722,
      "bc": 4,
      "bp": 5,
      "Rc": 8.687020134157688,
      "Rp": 9.7728976509274,
      "exact_hash": "2320caff44c1c4d2a5abe89f3840d76d57b699c7fd468ea46a10c447ce061377"
    },
    {
      "k": 19,
      "D": 800,
      "bc": 4,
      "bp": 5,
      "Rc": 11.82313326978605,
      "Rp": 13.301024928509305,
      "exact_hash": "94899ca2b5edf89f13734f92e74885612c7a4f1fece2ba291846848167306a22"
    },
    {
      "k": 20,
      "D": 882,
      "bc": 4,
      "bp": 5,
      "Rc": 16.089348733660415,
      "Rp": 18.100517325367967,
      "exact_hash": "0add338c65be5fec92d6aa6689928c17308571c89d441147a2a5ac9529043186"
    },
    {
      "k": 21,
      "D": 968,
      "bc": 5,
      "bp": 6,
      "Rc": 10.9462649971861,
      "Rp": 12.314548121834363,
      "exact_hash": "eca29f8336fe106138b10be72feb72d8104a8758a100ce59f75b17b4f0ce831b"
    },
    {
      "k": 22,
      "D": 1058,
      "bc": 5,
      "bp": 6,
      "Rc": 14.892968146526087,
      "Rp": 16.75458916484185,
      "exact_hash": "d88be8d0d1e3bcaad3376682606c1fc97788ed1fd861fd8335c92483bbb2158d"
    },
    {
      "k": 23,
      "D": 1152,
      "bc": 5,
      "bp": 6,
      "Rc": 20.26093891691759,
      "Rp": 22.793556281532286,
      "exact_hash": "2ecb9e770a9faa454e57bfb43dbebde97324b733cfce6b37ec0fe66f1914b360"
    },
    {
      "k": 24,
      "D": 1250,
      "bc": 5,
      "bp": 6,
      "Rc": 27.56165230161152,
      "Rp": 31.00685883931296,
      "exact_hash": "26ace9c787f457484cda599fb847137d9cf81222e75218c5403c89c7d08c7622"
    },
    {
      "k": 25,
      "D": 1352,
      "bc": 5,
      "bp": 6,
      "Rc": 37.49056777216447,
      "Rp": 42.176888743685026,
      "exact_hash": "e6592ccd682f36d802739e6eb148c590fcf944316cbd35a13bed2779c17c11c6"
    },
    {
      "k": 26,
      "D": 1458,
      "bc": 5,
      "bp": 6,
      "Rc": 50.99329073963817,
      "Rp": 57.36745208209294,
      "exact_hash": "db6ef36c3b0ccc42c74af76b294d2ebc504566954e022cdb8c640036d4854a82"
    },
    {
      "k": 27,
      "D": 1568,
      "bc": 5,
      "bp": 6,
      "Rc": 69.35552059220612,
      "Rp": 78.02496066623188,
      "exact_hash": "d1261b51c084094863915dfd9d9679aeefc702f76b30b152150c112d1a8a2754"
    },
    {
      "k": 28,
      "D": 1682,
      "bc": 6,
      "bp": 7,
      "Rc": 47.16266784705731,
      "Rp": 53.05800132793947,
      "exact_hash": "f9e2d13637e1d3bd4101065c0f0122461b378f275c9e71965f1dd8c0b332e299"
    },
    {
      "k": 29,
      "D": 1800,
      "bc": 6,
      "bp": 7,
      "Rc": 64.13971943654545,
      "Rp": 72.15718436611363,
      "exact_hash": "ede270c29f62264b715be10a6c11b650716804e8199401ee13cce9224dde2018"
    },
    {
      "k": 30,
      "D": 1922,
      "bc": 6,
      "bp": 7,
      "Rc": 87.22458224328265,
      "Rp": 98.12765502369298,
      "exact_hash": "bd2162c878989d82fcb2798e14f51f02b70ffd34651b245ed20a1db4e786173a"
    },
    {
      "k": 31,
      "D": 2048,
      "bc": 6,
      "bp": 7,
      "Rc": 118.61386350675093,
      "Rp": 133.4405964450948,
      "exact_hash": "f1f858a2124fd01413ef39e921d6d9850ffd7f3aa158a2dc5c3866b65be6139e"
    },
    {
      "k": 32,
      "D": 2178,
      "bc": 6,
      "bp": 7,
      "Rc": 161.29395537291518,
      "Rp": 181.45569979452958,
      "exact_hash": "074b931527c487d7598aecfa6f0dc387e416da0f4b94073a789cb3469916109b"
    },
    {
      "k": 33,
      "D": 2312,
      "bc": 6,
      "bp": 7,
      "Rc": 219.32494693667022,
      "Rp": 246.74056530375398,
      "exact_hash": "89dd680bc615ec86fce1e327efc69c1087265b2bce8ede595a665c47534fdb50"
    },
    {
      "k": 34,
      "D": 2450,
      "bc": 6,
      "bp": 7,
      "Rc": 298.2265824413249,
      "Rp": 335.5049052464905,
      "exact_hash": "02f7a7c95b631490dc7a3cdadd65c0963c3469d78f04d5f71843fc582a27c753"
    },
    {
      "k": 35,
      "D": 2592,
      "bc": 7,
      "bp": 8,
      "Rc": 202.75146992559988,
      "Rp": 228.09540366629986,
      "exact_hash": "ee4d838c1d1c4427b75f0682982b9277a7737e91dfae5ebfae513384a5dcfb1c"
    },
    {
      "k": 36,
      "D": 2738,
      "bc": 7,
      "bp": 8,
      "Rc": 275.6778415623775,
      "Rp": 310.1375717576747,
      "exact_hash": "2b79426836b9a2fe37c29a0ffec714ce06987fa76782030d07b382c517e4164b"
    },
    {
      "k": 37,
      "D": 2888,
      "bc": 7,
      "bp": 8,
      "Rc": 374.8268281395041,
      "Rp": 421.68018165694207,
      "exact_hash": "96a3f809ae7661bf1338f83e8533d2511acbc55098aa40b15dc933069a40bf66"
    },
    {
      "k": 38,
      "D": 3042,
      "bc": 7,
      "bp": 8,
      "Rc": 509.6254696557849,
      "Rp": 573.328653362758,
      "exact_hash": "ddbfa5e3cac0ef67b275e71ecbabe06ec400e908eed08a27e8a69fe6ee38f21a"
    },
    {
      "k": 39,
      "D": 3200,
      "bc": 7,
      "bp": 8,
      "Rc": 692.8892940745576,
      "Rp": 779.5004558338773,
      "exact_hash": "b94a0a6609c2ab31f95472f00d4d5e0a5afa8bc007e94079655a9127cc69738d"
    },
    {
      "k": 40,
      "D": 3362,
      "bc": 7,
      "bp": 8,
      "Rc": 942.0401384670558,
      "Rp": 1059.795155775438,
      "exact_hash": "7fe073e0f31e07f170eeffc9a537bc6dec6c28d62412189bd4a00e28910aa5da"
    },
    {
      "k": 41,
      "D": 3528,
      "bc": 7,
      "bp": 8,
      "Rc": 1280.7616123061327,
      "Rp": 1440.8568138443993,
      "exact_hash": "c4f61cb117e15a8b80e76c6598229fd0df43c2148d782392c7add03267c62d40"
    },
    {
      "k": 42,
      "D": 3698,
      "bc": 8,
      "bp": 9,
      "Rc": 870.624731943736,
      "Rp": 979.452823436703,
      "exact_hash": "b259ad600b3e7def7ca4a8dcf6ddca469fed6cad03e7195489ae54447c3061a3"
    },
    {
      "k": 43,
      "D": 3872,
      "bc": 8,
      "bp": 9,
      "Rc": 1183.635308461942,
      "Rp": 1331.5897220196848,
      "exact_hash": "6c19e5e8093cda5ebdaa498c8dd828f1230ab16084b89d92be9f917a39bbbe9d"
    },
    {
      "k": 44,
      "D": 4050,
      "bc": 8,
      "bp": 9,
      "Rc": 1609.1607263856563,
      "Rp": 1810.3058171838634,
      "exact_hash": "667b724f1ea278768790300576a77ee6751c24f92b4197259f41aa49dd04cb79"
    },
    {
      "k": 45,
      "D": 4232,
      "bc": 8,
      "bp": 9,
      "Rc": 2187.64015935375,
      "Rp": 2461.095179272969,
      "exact_hash": "d94cf225c1422964cd67046ef51737f3714129bdd92c33b2f8258c1a75ad2bf4"
    },
    {
      "k": 46,
      "D": 4418,
      "bc": 8,
      "bp": 9,
      "Rc": 2974.045579477705,
      "Rp": 3345.801276912418,
      "exact_hash": "f8e9932edd90352e24b0a4b43037c618bd5fcbd1b3cd24e46148043f4f5a49d1"
    },
    {
      "k": 47,
      "D": 4608,
      "bc": 8,
      "bp": 9,
      "Rc": 4043.104034740997,
      "Rp": 4548.492039083622,
      "exact_hash": "c27a12dc0f0f2a772b060a814322acfdd09521d7baec6a513adbaa697c701685"
    },
    {
      "k": 48,
      "D": 4802,
      "bc": 8,
      "bp": 9,
      "Rc": 5496.39639420889,
      "Rp": 6183.445943485001,
      "exact_hash": "dcdfeecff6ab96d9bddcbe554119791e215709e13c8311dc9869ba346ed053f2"
    },
    {
      "k": 49,
      "D": 5000,
      "bc": 9,
      "bp": 10,
      "Rc": 3736.0033876623147,
      "Rp": 4203.003811120104,
      "exact_hash": "47d52bbdab866433612545d94779a1dbe0bca4097e9a8215fccbf88ed7af53ee"
    },
    {
      "k": 50,
      "D": 5202,
      "bc": 9,
      "bp": 10,
      "Rc": 5078.819550588845,
      "Rp": 5713.671994412452,
      "exact_hash": "6dc0ce456b7637fe0a84f234f8a49427b85bf333f24a076cd7fd577bd90e51c7"
    },
    {
      "k": 51,
      "D": 5408,
      "bc": 9,
      "bp": 10,
      "Rc": 6904.223248081644,
      "Rp": 7767.2511540918495,
      "exact_hash": "e5d141bbebae6c0f00a08f2ae831bc6e87520aec69b87d35c415944584ec0202"
    },
    {
      "k": 52,
      "D": 5618,
      "bc": 9,
      "bp": 10,
      "Rc": 9385.633390444944,
      "Rp": 10558.837564250562,
      "exact_hash": "00bdbb35d261a7751fa5ff04258cfb872d936560fcec200468d41c0aad3e53ce"
    },
    {
      "k": 53,
      "D": 5832,
      "bc": 9,
      "bp": 10,
      "Rc": 12758.782834165007,
      "Rp": 14353.630688435633,
      "exact_hash": "f721a6c79b175f11cdb818d3009cc29f8a3764eead3323b12832d2ca334b5462"
    },
    {
      "k": 54,
      "D": 6050,
      "bc": 9,
      "bp": 10,
      "Rc": 17344.108078272642,
      "Rp": 19512.12158805672,
      "exact_hash": "b1a5eaea6a3548809177105c47095ca48dab3f74cbc101bab189304aa9d52353"
    },
    {
      "k": 55,
      "D": 6272,
      "bc": 9,
      "bp": 10,
      "Rc": 23577.183286686733,
      "Rp": 26524.331197522577,
      "exact_hash": "20de57e5afa82f3467bf16a5593bd8d643a46f623fcec5273ce62cba6d640483"
    },
    {
      "k": 56,
      "D": 6498,
      "bc": 10,
      "bp": 11,
      "Rc": 16025.04436881081,
      "Rp": 18028.17491491216,
      "exact_hash": "e164cd67731227675874bfb80498d6bf7fa99c35ab84c323ac71c8c705351e8c"
    },
    {
      "k": 57,
      "D": 6728,
      "bc": 10,
      "bp": 11,
      "Rc": 21783.821048382597,
      "Rp": 24506.798679430423,
      "exact_hash": "8675398261117da60c4a482601f89ae30d22b925e65b6c54194690c201ae88cf"
    },
    {
      "k": 58,
      "D": 6962,
      "bc": 10,
      "bp": 11,
      "Rc": 29611.91610627788,
      "Rp": 33313.40561956262,
      "exact_hash": "a8bedf2bbea4b3dd777256b5911e386fed3e2f47cd7f669bc6b807eb2bb918b0"
    },
    {
      "k": 59,
      "D": 7200,
      "bc": 10,
      "bp": 11,
      "Rc": 40252.85671888557,
      "Rp": 45284.46380874626,
      "exact_hash": "31cbb6f5fd2a1af94558a0077f77a55367e3d9e6fd6efc36462c58b91358fe0a"
    },
    {
      "k": 60,
      "D": 7442,
      "bc": 10,
      "bp": 11,
      "Rc": 54717.31296317461,
      "Rp": 61556.97708357144,
      "exact_hash": "e6292d9d8006f537828a60364ba808a974873ce6813792ed10cdba3234fb5000"
    },
    {
      "k": 61,
      "D": 7688,
      "bc": 10,
      "bp": 11,
      "Rc": 74379.0757502064,
      "Rp": 83676.46021898219,
      "exact_hash": "ffcfb593d0ee6739128caa13af7dc70181d1ab9ea39f662e37ec3ecb2c31e1f3"
    },
    {
      "k": 62,
      "D": 7938,
      "bc": 10,
      "bp": 11,
      "Rc": 101105.5160117615,
      "Rp": 113743.70551323169,
      "exact_hash": "77a3e8b0e822b37287f3dd40de3e326bf67da487a173880dfcd7ae264fc97c4c"
    },
    {
      "k": 63,
      "D": 8192,
      "bc": 11,
      "bp": 12,
      "Rc": 68717.45628071566,
      "Rp": 77307.13831580512,
      "exact_hash": "f58b94ab1812e2bae566ba3bcd3544f597ba6d3868dad0f30c2ad77f1334a941"
    }
  ]
}

```

## Next falsifiable question

Can the exact finite low-slack classification threshold be pushed below 27k by enumerating only necessary modular denominators and using the sharpened spill budgets, then pairing it with exact inverse-failure row gates at lower D?

Evidence required: independent full nonparametric residue-cover exclusion across the proposed reduced denominator range, and exact weighted comparisons that do not assume D≥2(k+1)². Next action: use the completed k8…24 a>k candidate scan (including global-budget negative controls) as a starting point, extend to no-multiple a≤k, and test the smallest useful D/k where all symbolic families emerge.


## Related proof dependencies and root replay

[Feedback spill refinement](feedback-linear-cutoffs.md), [uniform k≥8 cutoff](uniform-linear-k8.md), [all-height extension](universal-linear-all-heights.md).

Root reran two independent totient formula tables on 31,752 entries, both partition catalog implementations, and all 56 exact small-slack bounds. The comparison at k8,D216 strictly exceeds one.


---

# exact harmonic-segment feedback solve, and improved linear determinant envelopes

**Group 13 mathematical research grid — separate refinement reviewed with independent exact root reconstruction.** In the same primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom model with at most two nonzeros per column, actual k=D−d,s=d+2, at top height H=2D the strict comparison to R1=Dd(d+1)²(2d−1)^(d−2) holds under any of these sufficient linear envelopes:

|Minimum k|Required D|
|---:|---:|
|64|196k|
|128|64k|
|256|42k|
|1024|34k|
|4096|30k|

The separately root-replayed effective-slack proof gives the same bounds for all admissible H≤2D. The contribution here is an **exact piecewise-linear solve** of the prior feedback constraint, eliminating micro-rounding and finite iteration approximations; the envelope remains a sufficient proof condition, not a statement of optimality or unrestricted support, and no private-target implication.

## 1. Exact feedback feasibility, not fixed-point iteration

From the preceding feedback proof, consider no-multiple profiles at t=a/k∈[lo,hi]. Let C be the candidate denominator coefficient, B=1+1/lo+Ncap, λ=1/hi−1/C>0, x=M/k actual active numerator mass scaled by k. There is a rigorous upper allowance

high=min(c0+1,c0/(1−hi/C),(1+hi)/(1−hi/C)),

with c0=2 if 3hi≤C (high-D inside≤spill), else3. The active mass deduction in the zero-map sum gives Σp_g≤B−λx. Thus x necessarily satisfies 0≤x≤high, B−λx≥0, and

x ≥ (C/2)F(B−λx),

where F is the exact greedy bound: at harmonic partials H_L=Σ_(d=2)^L1/d with H_1=0, F(T)=(1−T+H_L)/L whenever H_L≤T≤H_(L+1). This expression agrees at adjacent endpoints, is decreasing, continuous and piecewise affine.

At fixed L the feasible x range is the intersection

[max(0,(B−H_(L+1))/λ), min(high,(B−H_L)/λ,B/λ)]

and the **single linear inequality**

(1−Cλ/(2L)) x ≥ C(1−B+H_L)/(2L).

If the left coefficient positive, impose its resulting lower bound; if negative, impose resulting upper bound; if zero, the right side must be nonpositive. On each segment exact rational endpoints therefore suffice. Scan L from largest to smallest, which scans x ascending; first nonempty interval yields the exact least admissible x, or all empty means impossible. This is an exact solve of the necessary relaxed inequality, not admission of a carry cover or feasible relation matrix. No rounding, stopping criterion, or asymptotic estimate. Code independently verifies every returned lower endpoint satisfies the direct F inequality and upper allowance.

For feasible intervals, the same loss proof holds: each active h>D/a, so if threshold C/hi≥17, h≥18 and log loss≥3/4 of its excess. More generally h≥7 gives half loss. Then log₂P+b≤2+k[(9/8)(1+hi)−loss·(1−hi/C)x_min]. For t<t0 naive bound2+(9/8)(1+t0)k. All finite intervals here width1/400 from t0 to13, with Ncap bound verified at threshold K and t0. The prior a<13k bound applies for k≥64.

## 2. Exact interval receipts

|K|C|t0|Ncap|Eliminated|Retained|max hi|max bracket|Harmonic segments tested|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|64|196|.17|1.2|5109|23|.2275|1.31625|92531|
|128|64|.18|.8|5085|43|.2875|1.343972079993911|50368|
|256|42|.20|.5|5079|41|.3025|1.352539471017735|36369|
|1024|34|.20|.25|5081|39|.2975|1.35|29320|
|4096|30|.20|.125|5081|39|.2975|1.35|26695|

Every decision and max exact fraction is reproducible from source; decimals display only. All retained intervals have C/hi≥17. Negative control K256,C38 retains181 relaxed intervals including hi13, exponent15.75; it fails this certificate, not a counterexample relation matrix.

## 3. Exact scalar comparison for every regime

Marked B graph/rank bound gives weighted ratio >B0^k/(aP2^b), where B0 lower-bounds first nine binomial terms at D≥Ck,K actual slack as in preceding proof. Use these exact thresholds:

|K,C|B0|exponent e|bound 4a≤Fk|
|---|---:|---:|---:|
|64,196|2.68|33/25|k|
|128,64|2.65|269/200|(6/5)k|
|256,42|2.621|271/200|(5/4)k|
|1024,34|2.59|27/20|(6/5)k|
|4096,30|2.58|27/20|(6/5)k|

Each exact bracket ≤e, a bound from max hi, so ratio >B0^k/(Fk·2^(ek))>1. All exact base comparisons at K, monotone step factors and all nine-term binomial constants checked. Nontrivial multiple case unchanged. Complementary moderate D<2(k+1)² in K64,C196 can only arise at k≥96 (for 64≤k<96, D≥196k already above threshold); its polynomial scalar comparison checked at96, monotone thereafter. Other complementary moderate and large-D branches as in earlier proofs. Thus the exact solve allows the tighter stated regimes, without changing model assumptions.

## 4. Scope and sources

The feedback problem is only a necessary relaxed scalar constraint; exact feasibility within the interval is not a carry-cover witness and not a primitive relation-atom matrix. No empirical extrapolation, no runtime claim. Each source transcript hash records all intervals, exact least x where feasible, exponent, and harmonic segment count. The high-D spill and marked row/cycle proofs are separate preserved manuscripts.

### replay.py

SHA-256: `1c663ab1c405f91b76cf0aa205121080f5683efc91430aeb1ad3aca44e2f5757`

```python
import math,json,hashlib
from fractions import Fraction as F
from bisect import bisect_right
from math import factorial,prod
CASES=[(64,196,F(17,100),F(6,5),F(268,100),F(33,25),F(1),96),
 (128,64,F(9,50),F(4,5),F(265,100),F(269,200),F(6,5),128),
 (256,42,F(1,5),F(1,2),F(2621,1000),F(271,200),F(5,4),256),
 (1024,34,F(1,5),F(1,4),F(259,100),F(27,20),F(6,5),1024),
 (4096,30,F(1,5),F(1,8),F(258,100),F(27,20),F(6,5),4096)]
H=[F(0),F(0)];d=2
cap=max(1+1/t0+ncap for K,C,t0,ncap,base,exp,fac,Kc in CASES)+F(1,10)
while H[-1]<=cap:H.append(H[-1]+F(1,d));d+=1
def greedy(T):
 L=bisect_right(H,T)-1
 assert 1<=L<len(H)-1
 return F(1,L)*(1-T+H[L])
def least(C,B,lam,high):
 high=min(high,B/lam)
 if high<0:return None,0
 Lmax=bisect_right(H,B)-1
 Lmin=max(1,bisect_right(H,B-lam*high)-1)
 tested=0
 for L in range(Lmax,Lmin-1,-1):
  lo=max(F(0),(B-H[L+1])/lam);hi=min(high,(B-H[L])/lam)
  if lo>hi:continue
  tested+=1
  coef=1-F(C,2*L)*lam;rhs=F(C,2*L)*(1-B+H[L])
  if coef>0:lo=max(lo,rhs/coef)
  elif coef<0:hi=min(hi,rhs/coef)
  elif rhs>0:continue
  if lo<=hi:
   assert 0<=B-lam*lo and lo>=C*greedy(B-lam*lo)/2 and lo<=high
   return lo,tested
 return None,tested
def grid(K,C,t0,Ncap):
 assert 2*(1+1/t0)/(t0*K)<Ncap*Ncap
 rows=[];mx=F(9,8)*(1+t0);mh=t0;arg='small t';el=0;segments=0
 for i in range(int(t0*400),5200):
  lo=F(i,400);hi=F(i+1,400);B=1+1/lo+Ncap;c0=2 if 3*hi<=C else 3;high=min(F(c0+1),F(c0)/(1-hi/C),(1+hi)/(1-hi/C));m,n=least(C,B,1/hi-F(1,C),high);segments+=n
  if m is None:el+=1;rows.append((i,'infeasible',n));continue
  co=F(3,4) if F(C)/hi>=17 else F(1,2) if F(C)/hi>=6 else F(0)
  ex=F(9,8)*(1+hi)-co*(1-hi/C)*m
  if ex>mx:mx=ex;arg=i
  mh=max(mh,hi);rows.append((i,'feasible',str(m),str(ex),n))
 return dict(K=K,C=C,t0=str(t0),Ncap=str(Ncap),intervals=len(rows),eliminated=el,retained=len(rows)-el,segments_tested=segments,max_exponent=str(mx),max_exponent_decimal=float(mx),maxhi=str(mh),max_arg=arg,receipt_sha256=hashlib.sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest()),mx,mh
results=[]
for K,C,t0,Ncap,base,ex,fac,Kc in CASES:
 r,mx,mh=grid(K,C,t0,Ncap);assert mx<=ex and 4*mh<=fac
 z=sum(prod((1-F(j+1,C-1)-F(2,K*(C-1)) for j in range(i)),start=F(1))/factorial(i) for i in range(9));assert z>base
 n=ex.denominator;m=ex.numerator
 assert base**(n*K)>2**(m*K)*(fac*K)**n and base**n>2**m*F(K+1,K)**n
 assert all(C*k>=2*(k+1)**2 for k in range(K,Kc))
 assert base**(8*Kc)>2**(9*Kc+16)*(Kc+1)**32 and base**8>2**9*F(Kc+2,Kc+1)**32
 assert base**(8*K)>2**(9*K+24)*K**8 and base**8>2**9*F(K+1,K)**8
 r.update(binomial=str(z),base=str(base),exponent_cap=str(ex),factor=str(fac),complementary_min_K=Kc);results.append(r)
r,mx,mh=grid(256,38,F(1,5),F(1,2));assert mx>F(27,20)
print(json.dumps(dict(cutoffs=results,negative_control=r),indent=2))

```

### replay_log.json

SHA-256: `229ecc7bbdb941c7f7121824ee7762bf648dca97ae18927050a89a57e01ffb93`

```json
{
  "cutoffs": [
    {
      "K": 64,
      "C": 196,
      "t0": "17/100",
      "Ncap": "6/5",
      "intervals": 5132,
      "eliminated": 5109,
      "retained": 23,
      "segments_tested": 92531,
      "max_exponent": "1053/800",
      "max_exponent_decimal": 1.31625,
      "maxhi": "91/400",
      "max_arg": "small t",
      "receipt_sha256": "ee8dcc46042c0708217f8fa856d7f8a6a12cc306339692525aabe0b59739f8d7",
      "binomial": "271302782623896004067007133279/100591391689977611943936000000",
      "base": "67/25",
      "exponent_cap": "33/25",
      "factor": "1",
      "complementary_min_K": 96
    },
    {
      "K": 128,
      "C": 64,
      "t0": "9/50",
      "Ncap": "4/5",
      "intervals": 5128,
      "eliminated": 5085,
      "retained": 43,
      "segments_tested": 50368,
      "max_exponent": "5060523447635288898399462466642195260507467898525866326252510816963624820813935225765188330182277298704278926559545131644888606734563178549326313432566173625435315417787285923856984013888174777124568823841070845368055763/3765348643000244508498746661159702796122108773662129225998761672807250162291546768569988667377853537778877699350206517464041802654727794126642728260012374668976446257380773450592505182356704820282667804845556421928960000",
      "max_exponent_decimal": 1.343972079993911,
      "maxhi": "23/80",
      "max_arg": 94,
      "receipt_sha256": "9ef946d81f246c56e31f287f7eb4dbe58eb2921e00eec1d3d5fb723f0d59beb7",
      "binomial": "878916498381543255379326308873/331139045790412521416492580864",
      "base": "53/20",
      "exponent_cap": "269/200",
      "factor": "6/5",
      "complementary_min_K": 128
    },
    {
      "K": 256,
      "C": 42,
      "t0": "1/5",
      "Ncap": "1/2",
      "intervals": 5120,
      "eliminated": 5079,
      "retained": 41,
      "segments_tested": 36369,
      "max_exponent": "551524450550653071886139461851882891202325329935519159606739801097765428737403114981941821275571708950644131092617420764777277109/407769578906005430632989097102704549207768479353855806830509691432797309363760308339655623348979862670491686272846410044997120000",
      "max_exponent_decimal": 1.3525394710177348,
      "maxhi": "121/400",
      "max_arg": 99,
      "receipt_sha256": "4a0b8347863ab25a09430290654206c45b6c447ca4857fbf1998d010a948c4fc",
      "binomial": "4708820771508850918819728969915/1796291123771971833534085070848",
      "base": "2621/1000",
      "exponent_cap": "271/200",
      "factor": "5/4",
      "complementary_min_K": 256
    },
    {
      "K": 1024,
      "C": 34,
      "t0": "1/5",
      "Ncap": "1/4",
      "intervals": 5120,
      "eliminated": 5081,
      "retained": 39,
      "segments_tested": 29320,
      "max_exponent": "27/20",
      "max_exponent_decimal": 1.35,
      "maxhi": "119/400",
      "max_arg": "small t",
      "receipt_sha256": "df1e1c74e38feac265d51b3a66321f89166a447bc649ddbe97927f62546fdb43",
      "binomial": "245523182978489637161013637970374427/94457982862226612928228843073830912",
      "base": "259/100",
      "exponent_cap": "27/20",
      "factor": "6/5",
      "complementary_min_K": 1024
    },
    {
      "K": 4096,
      "C": 30,
      "t0": "1/5",
      "Ncap": "1/8",
      "intervals": 5120,
      "eliminated": 5081,
      "retained": 39,
      "segments_tested": 26695,
      "max_exponent": "27/20",
      "max_exponent_decimal": 1.35,
      "maxhi": "119/400",
      "max_arg": "small t",
      "receipt_sha256": "87623a7ec7aaa82cda22e252e90bc4c3ea121f8fb48c4ca2d7c60ed920a5b7fd",
      "binomial": "1765547839253933962177541198240385364815/683338001780205135809225930125619494912",
      "base": "129/50",
      "exponent_cap": "27/20",
      "factor": "6/5",
      "complementary_min_K": 4096
    }
  ],
  "negative_control": {
    "K": 256,
    "C": 38,
    "t0": "1/5",
    "Ncap": "1/2",
    "intervals": 5120,
    "eliminated": 4939,
    "retained": 181,
    "segments_tested": 35372,
    "max_exponent": "63/4",
    "max_exponent_decimal": 15.75,
    "maxhi": "13",
    "max_arg": 5199,
    "receipt_sha256": "5a4d7e6ef27a94f952a406d7cac52f1774091d4ac5c1ea2ce827abfdd552b402"
  }
}

```

## Next falsifiable question

Can the same exact harmonic-segment solve lower the minimum slack toward k=32 while maintaining a meaningful absolute coefficient, by using sharper actual reference comparisons for the complementary moderate-denominator branch and actual finite exponent rather than coarse binomial blocks?

Evidence required: exact scalar denominator comparison with verified monotonicity, a feasible harmonic interval certificate for each new threshold or rigorous negative control, and no realization assumption. Next action: test smaller k with tighter t-dependent polynomial penalty, retaining large-D complementary scope only where independently justified.


## Related proof dependencies and root receipt

[Feedback linear cutoff](feedback-linear-cutoffs.md), [all-height extension](universal-linear-all-heights.md).

Root independently reconstructed the scalar feasible interval by evaluating endpoint signs of each piecewise-linear segment and solving the first crossing. All five retained interval counts (23,43,41,39,39), and exact exponent comparisons, agree with the supplied exact replay. No empirical extrapolation or external peer review claim.
