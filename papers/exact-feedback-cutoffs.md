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
