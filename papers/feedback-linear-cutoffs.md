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
