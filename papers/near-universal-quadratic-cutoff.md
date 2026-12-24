# Removing generic inverse-admissibility at large slack: universal complementary cutoff

**Group 13 research grid.** Let D=d+k, s=d+2. In the same sparse integral relation-atom model (primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom columns supported on at most two rows), assume top numerator sum 2D, complementary units H,K=D−H, both greater than every extra, and extras Σ(m−1)=k. Assume at least one direct inverse class fails. For all k≥57 and D≥max(50k,2(k+1)²), every such relation matrix has determinant strictly exceeding R1=Dd(d+1)²(2d−1)^(d−2).

Combined with the generic safe-inverse linear cutoff and the small-complement quadratic cutoff, this proves the same exclusion for **every complementary top profile** when k≥57 and D≥2(k+1)². No lower tops, noncomplementary profiles, smaller k,D, unrestricted supports or private targets are claimed.

## 1. A single explicit positive class

A failing direct inverse class at H gives some extra m with r=mH⁻¹ mod D<m; r≠1 since H>m, so 2≤r≤m−1. Write rH=pD+m, 1≤p<r. Choose positive class j=1−r mod D (in 2,…,D−1). Its upper differences are δ_h=(−jh mod D)−(D−h). Because H>m, K>m, and (r−1)h<D for all small h (ordinary or extra), direct modular reduction gives

δ_H=m,  δ_K=−m,  δ_h=rh−D   (h small).

There is one sign-positive role. The positive fractional class cannot be in the primitive box. Its representative coefficients are nonnegative, so it must violate the upper box bound in some row, yielding

m W_H ≥ D + m W_K + Σ_small (D−rh)W_h.

This is a strict H witness: H/m≥D/(rm)≥2, D−rh≥D/2, hence (H/m)(D−rh)≥D≥D−h for small h; K has coefficient exactly H after multiplying by H/m. Thus H W_H> Σ_other (D−h)W_h, strictly, and the rejecting row is strict H. Since all numerator pairs sum≤D, strict matching applies and this row is the unique matched H row. Its affine diagonal lower is D/m + W_K + Σ_small(D−rh)W_h/m. All slopes ≥1; its leaf may also retain the usual unit strict lower D.

## 2. The opposite complement is automatically inverse-safe

Write H⁻¹=j0 and m j0=tD+r. For small h, the inverse K residue g_h=(−hK⁻¹ mod D)=(h H⁻¹ mod D) equals [(th mod m)D+rh]/m provided rh<D. Consequently g_h≤[(m−1)D+rh]/m≤D−h because D≥(m+r)h. Also g_H=1 and parent safety g_h(D−K)≥h follows from H>every extra, and holds at the opposite complement. Hence K and O have strong affine rows; extras weak strict rows with slopes≥1. Every H marked edge has slope≥1, so all ordinary paid cuts apply, pure weak cycles remaining, with b=2+min E_p as before. This uses the same exact rank bound and cut arithmetic as the generic theorem; no modified graph feasibility claim.

## 3. Exact product and threshold

Scale the extra role costs by P=∏extra m, and in addition scale the marked H role by m (a factor already contributing to the extras but now charged a second time for the different H row). Assign baseline 2D/m to H as well as 2D/h to each extra h; others 2D. Both H and K lose at most a factor 2 regardless of child, since H affine intercept D/m and K strong D. Other nonterminal rows lose 1−h_child/(2D), whose product is ≥1/4 by disjoint child roles and both numerator-sum-D groups. Terminals and pure weak cycles lose at most 2^b, for t+c≤b, as before. Therefore L≥(2D)^s/(16mP 2^b). Since m≤k+1, P≤2^k, and b≤2+⌊k/8⌋ by the complete prime-power argument, combine the universal quadratic binomial bound at D≥50k:

L/R1 > (6/5)^k/[4(k+1)2^⌊k/8⌋] := q(k).

Exact q(k)>1 for all k=57,…,64. Each increase by 8 multiplies by (6/5)^8(k+1)/(2(k+9))>1; hence all k≥57. The ratio q(56)<1 is a negative control for this particular scalar method, not a feasible counterexample or a statement about optimal cutoff.

## 4. Companion scopes and independent replay

Safe generic complementary theorem covers D≥50k at k≥8. Small-complement theorem covers D≥max(50k,(k+1)(k+2)) at k≥44. At k≥57, 2(k+1)² dominates both required denominators. The three disjoint cases thus give universal complementary top obstruction. Their respective source documents are generic-universal-linear-cutoff.md and small-complement-universal-quadratic-cutoff.md.

Regression independently generated 50 genuine failing inverse residue profiles, using compatible gcd congruences, arbitrary selected r,m,p (not only p=1); checked modular formulas, strict-row coefficient comparisons, 275 signed/inverse checks, and 51 paths with 19 pure weak cycles. Every exact integer-scaled product certificate and comparison passed. These are arithmetic controls, not actual feasible relation matrices or the proof. No timing claim.

### replay.py

SHA-256: `1314711c43f3bb1b507fe1a261ece6624b52e2081d885568f4398b42de0d2a73`

```python
import math,random,json,collections
from fractions import Fraction as F
def q(k):return F(6,5)**k/(4*(k+1)*2**(k//8))
assert q(56)<1 and all(q(k)>1 and F(6,5)**8*F(k+1,2*(k+9))>1 for k in range(57,65))
rng=random.Random(131357);S=collections.Counter();rows=[]
for k in [57,58,59,60,61,62,63,64,72,80]:
 for z in range(5):
  m=rng.randint(3,k+1);r=rng.randint(2,m-1);p=rng.choice([j for j in range(1,r) if math.gcd(j,r*m)==1]);e=[m];left=k-m+1
  while left:
   w=1 if z==0 else rng.randint(1,min(left,9));e.append(w+1);left-=w
  cut=max(50*k,2*(k+1)**2);H=(p*cut+m+r-1)//r
  while (r*H-m)%p or math.gcd(H,m)!=1:H+=1
  D=(r*H-m)//p;K=D-H
  assert D>=cut and math.gcd(H,D)==1 and min(H,K)>max(e) and (m*pow(H,-1,D))%D==r
  j=(1-r)%D
  delta=lambda h:(-j*h)%D-(D-h)
  g=lambda h:(-h*pow(K,-1,D))%D
  assert delta(H)==m and delta(K)==-m and g(H)==1
  for h in {1,*e}:
   assert delta(h)==r*h-D and delta(h)<=-m and g(h)<=D-h and g(h)>=1
   assert F(H,m)*(-delta(h))>=D-h
   S['signed_inverse_checks']+=1
  assert H*(-delta(K))//m==D-K
  E=[*e];P=math.prod(E)*m;h=[H,K,*E]+[1]*(D-k-len(E));s=D-k+2
  assert len(h)==s and sum(h)==2*D
  ps=[];n=D;l=2
  while l*l<=n:
   if n%l==0:
    v=1
    while n%l==0:v*=l;n//=l
    ps.append(v)
   l+=1
  if n>1:ps.append(n)
  b=2+min(sum(v%u==0 for v in e) for u in ps)
  def cost(i,v):
   if v is None:
    if i==H:return D*m
    if i in E:return D*i//math.gcd(D,i)
    return D
   if i==H:return D-delta(v)
   if i==K:return D+g(v)
   return 2*D-v
  pool=h[:];cycs=[]
  if z%2 and len(E)>=2:
   cyc=E[:2];cycs.append(cyc)
   for v in cyc:pool.remove(v)
  rng.shuffle(pool);t=min(b-len(cycs),1+z%2);cuts=sorted(rng.sample(range(1,len(pool)),t-1))
  paths=[pool[i:l] for i,l in zip([0,*cuts],[*cuts,len(pool)])]
  factors=[cost(i,v) for path in paths for i,v in zip(path,(*path[1:],None))]
  factors.extend(math.prod(cost(i,v) for i,v in zip(c,c[1:]+c[:1]))+(-1)**(len(c)-1)*math.prod(c) for c in cycs)
  L=math.prod(pow(v,n) for v,n in collections.Counter(factors).items())
  assert L*16*2**b>=(2*D)**s
  d=D-k;R=D*d*(d+1)**2*(2*d-1)**(d-2);assert L>R*P
  S['fixtures']+=1;S['cycles']+=len(cycs);S['paths']+=t
  rows.append(dict(k=k,D=D,H=H,K=K,m=m,r=r,p=p,extras=e,b=b,paths=t,cycles=len(cycs)))
print(json.dumps(dict(q56=str(q(56)),q57=str(q(57)),q64=str(q(64)),stats=dict(S),rows=rows),indent=2))

```

### replay_log.json

SHA-256: `0b4307fca1a68e384c804eaa82cc3c61b0acb5caaeba5c6999fc4d62ff27328e`

```json
{
  "q56": "24551543802992208342035365363867289911296/26367796834847467835061252117156982421875",
  "q57": "220963894226929875078318288274805609201664/201227923213309622951783239841461181640625",
  "q64": "61855748694309841509924108346495983017477013504/35236570605778894105242216028273105621337890625",
  "stats": {
    "signed_inverse_checks": 275,
    "fixtures": 50,
    "cycles": 19,
    "paths": 51
  },
  "rows": [
    {
      "k": 57,
      "D": 6729,
      "H": 5923,
      "K": 806,
      "m": 37,
      "r": 25,
      "p": 22,
      "extras": [
        37,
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
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 57,
      "D": 6749,
      "H": 5715,
      "K": 1034,
      "m": 56,
      "r": 13,
      "p": 11,
      "extras": [
        56,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 57,
      "D": 6758,
      "H": 2367,
      "K": 4391,
      "m": 34,
      "r": 20,
      "p": 7,
      "extras": [
        34,
        10,
        8,
        7,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 57,
      "D": 6742,
      "H": 2531,
      "K": 4211,
      "m": 22,
      "r": 8,
      "p": 3,
      "extras": [
        22,
        3,
        6,
        7,
        6,
        6,
        5,
        5,
        3,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 57,
      "D": 6735,
      "H": 5777,
      "K": 958,
      "m": 29,
      "r": 7,
      "p": 6,
      "extras": [
        29,
        10,
        10,
        3,
        2,
        8,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 58,
      "D": 6965,
      "H": 1167,
      "K": 5798,
      "m": 37,
      "r": 6,
      "p": 1,
      "extras": [
        37,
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
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 58,
      "D": 6973,
      "H": 2221,
      "K": 4752,
      "m": 51,
      "r": 22,
      "p": 7,
      "extras": [
        51,
        9
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 58,
      "D": 6962,
      "H": 1399,
      "K": 5563,
      "m": 33,
      "r": 5,
      "p": 1,
      "extras": [
        33,
        2,
        2,
        6,
        10,
        9,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 58,
      "D": 6968,
      "H": 6101,
      "K": 867,
      "m": 32,
      "r": 8,
      "p": 7,
      "extras": [
        32,
        4,
        5,
        4,
        3,
        8,
        2,
        4,
        5
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 58,
      "D": 6980,
      "H": 2837,
      "K": 4143,
      "m": 44,
      "r": 32,
      "p": 13,
      "extras": [
        44,
        10,
        5,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 59,
      "D": 7217,
      "H": 345,
      "K": 6872,
      "m": 28,
      "r": 21,
      "p": 1,
      "extras": [
        28,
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
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 59,
      "D": 7232,
      "H": 2111,
      "K": 5121,
      "m": 40,
      "r": 24,
      "p": 7,
      "extras": [
        40,
        5,
        5,
        4,
        5,
        4,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 59,
      "D": 7267,
      "H": 2213,
      "K": 5054,
      "m": 30,
      "r": 23,
      "p": 7,
      "extras": [
        30,
        5,
        6,
        5,
        2,
        3,
        4,
        7,
        2,
        2,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 59,
      "D": 7205,
      "H": 1288,
      "K": 5917,
      "m": 39,
      "r": 28,
      "p": 5,
      "extras": [
        39,
        10,
        8,
        6
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 59,
      "D": 7225,
      "H": 6977,
      "K": 248,
      "m": 33,
      "r": 29,
      "p": 28,
      "extras": [
        33,
        5,
        6,
        10,
        8,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 60,
      "D": 7457,
      "H": 934,
      "K": 6523,
      "m": 15,
      "r": 8,
      "p": 1,
      "extras": [
        15,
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
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 60,
      "D": 7455,
      "H": 416,
      "K": 7039,
      "m": 33,
      "r": 18,
      "p": 1,
      "extras": [
        33,
        8,
        8,
        4,
        9,
        3,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 60,
      "D": 7443,
      "H": 4975,
      "K": 2468,
      "m": 39,
      "r": 3,
      "p": 2,
      "extras": [
        39,
        6,
        3,
        8,
        3,
        2,
        5,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 60,
      "D": 7471,
      "H": 5113,
      "K": 2358,
      "m": 24,
      "r": 19,
      "p": 13,
      "extras": [
        24,
        6,
        9,
        6,
        3,
        3,
        5,
        5,
        3,
        4,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 60,
      "D": 7445,
      "H": 2867,
      "K": 4578,
      "m": 46,
      "r": 13,
      "p": 5,
      "extras": [
        46,
        5,
        2,
        8,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 61,
      "D": 7767,
      "H": 7159,
      "K": 608,
      "m": 60,
      "r": 51,
      "p": 47,
      "extras": [
        60,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 61,
      "D": 7693,
      "H": 2138,
      "K": 5555,
      "m": 19,
      "r": 18,
      "p": 5,
      "extras": [
        19,
        6,
        8,
        7,
        7,
        4,
        8,
        5,
        4,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 61,
      "D": 7771,
      "H": 191,
      "K": 7580,
      "m": 60,
      "r": 41,
      "p": 1,
      "extras": [
        60,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 61,
      "D": 7766,
      "H": 4591,
      "K": 3175,
      "m": 44,
      "r": 22,
      "p": 13,
      "extras": [
        44,
        3,
        10,
        3,
        6
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 61,
      "D": 7700,
      "H": 2789,
      "K": 4911,
      "m": 62,
      "r": 58,
      "p": 21,
      "extras": [
        62
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 62,
      "D": 7939,
      "H": 995,
      "K": 6944,
      "m": 21,
      "r": 8,
      "p": 1,
      "extras": [
        21,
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
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 62,
      "D": 7961,
      "H": 4289,
      "K": 3672,
      "m": 30,
      "r": 13,
      "p": 7,
      "extras": [
        30,
        5,
        8,
        3,
        2,
        3,
        2,
        4,
        10,
        3,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 62,
      "D": 7947,
      "H": 2929,
      "K": 5018,
      "m": 22,
      "r": 19,
      "p": 7,
      "extras": [
        22,
        2,
        2,
        6,
        7,
        10,
        4,
        2,
        3,
        9,
        3,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 62,
      "D": 7941,
      "H": 7739,
      "K": 202,
      "m": 63,
      "r": 39,
      "p": 38,
      "extras": [
        63
      ],
      "b": 2,
      "paths": 2,
      "cycles": 0
    },
    {
      "k": 62,
      "D": 7939,
      "H": 2648,
      "K": 5291,
      "m": 5,
      "r": 3,
      "p": 1,
      "extras": [
        5,
        8,
        7,
        4,
        10,
        5,
        9,
        6,
        9,
        3,
        3,
        5
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 63,
      "D": 8213,
      "H": 3361,
      "K": 4852,
      "m": 25,
      "r": 22,
      "p": 9,
      "extras": [
        25,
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
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 63,
      "D": 8245,
      "H": 3361,
      "K": 4884,
      "m": 52,
      "r": 27,
      "p": 11,
      "extras": [
        52,
        3,
        3,
        3,
        7
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 63,
      "D": 8194,
      "H": 6149,
      "K": 2045,
      "m": 14,
      "r": 4,
      "p": 3,
      "extras": [
        14,
        10,
        10,
        10,
        5,
        7,
        10,
        3,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 63,
      "D": 8210,
      "H": 2417,
      "K": 5793,
      "m": 39,
      "r": 17,
      "p": 5,
      "extras": [
        39,
        10,
        10,
        7,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 63,
      "D": 8193,
      "H": 4921,
      "K": 3272,
      "m": 26,
      "r": 5,
      "p": 3,
      "extras": [
        26,
        4,
        7,
        7,
        6,
        6,
        7,
        5,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 64,
      "D": 8453,
      "H": 3389,
      "K": 5064,
      "m": 39,
      "r": 5,
      "p": 2,
      "extras": [
        39,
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
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 64,
      "D": 8596,
      "H": 8011,
      "K": 585,
      "m": 48,
      "r": 44,
      "p": 41,
      "extras": [
        48,
        8,
        3,
        9
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 64,
      "D": 8457,
      "H": 6295,
      "K": 2162,
      "m": 61,
      "r": 43,
      "p": 32,
      "extras": [
        61,
        4,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 64,
      "D": 8457,
      "H": 167,
      "K": 8290,
      "m": 60,
      "r": 51,
      "p": 1,
      "extras": [
        60,
        4,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 64,
      "D": 8455,
      "H": 1693,
      "K": 6762,
      "m": 10,
      "r": 5,
      "p": 1,
      "extras": [
        10,
        5,
        8,
        3,
        7,
        8,
        6,
        10,
        6,
        6,
        4,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 72,
      "D": 10666,
      "H": 7299,
      "K": 3367,
      "m": 23,
      "r": 19,
      "p": 13,
      "extras": [
        23,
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
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 72,
      "D": 10687,
      "H": 8831,
      "K": 1856,
      "m": 60,
      "r": 23,
      "p": 19,
      "extras": [
        60,
        9,
        2,
        5
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 72,
      "D": 10664,
      "H": 5357,
      "K": 5307,
      "m": 50,
      "r": 2,
      "p": 1,
      "extras": [
        50,
        7,
        10,
        8,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 72,
      "D": 10658,
      "H": 7107,
      "K": 3551,
      "m": 5,
      "r": 3,
      "p": 2,
      "extras": [
        5,
        5,
        3,
        10,
        3,
        2,
        7,
        4,
        8,
        5,
        6,
        4,
        2,
        4,
        4,
        8,
        8,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 72,
      "D": 10661,
      "H": 2669,
      "K": 7992,
      "m": 15,
      "r": 4,
      "p": 1,
      "extras": [
        15,
        4,
        5,
        6,
        9,
        6,
        10,
        4,
        9,
        4,
        6,
        4,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 80,
      "D": 13123,
      "H": 5626,
      "K": 7497,
      "m": 13,
      "r": 7,
      "p": 3,
      "extras": [
        13,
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
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 80,
      "D": 13165,
      "H": 12629,
      "K": 536,
      "m": 66,
      "r": 49,
      "p": 47,
      "extras": [
        66,
        5,
        2,
        9,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 80,
      "D": 13127,
      "H": 5471,
      "K": 7656,
      "m": 17,
      "r": 12,
      "p": 5,
      "extras": [
        17,
        6,
        2,
        8,
        10,
        4,
        7,
        4,
        5,
        2,
        6,
        9,
        6,
        4,
        5
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 80,
      "D": 13143,
      "H": 10357,
      "K": 2786,
      "m": 63,
      "r": 33,
      "p": 26,
      "extras": [
        63,
        4,
        3,
        6,
        8,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 80,
      "D": 13124,
      "H": 8751,
      "K": 4373,
      "m": 5,
      "r": 3,
      "p": 2,
      "extras": [
        5,
        6,
        6,
        3,
        8,
        4,
        4,
        9,
        2,
        7,
        3,
        9,
        6,
        3,
        2,
        3,
        3,
        7,
        2,
        4,
        4,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    }
  ]
}

```

## Next falsifiable question

Can a uniform carry-overlap bound reduce every noncomplementary top profile at large k to a finite family with small a and explicit residue coverage, making a universal determinant bound possible beyond complementary profiles?

Evidence required: a proved spill bound depending only on k, arithmetic totient cutoff, symbolic parametric classification threshold and independent exact comparisons for representative k; counterexamples to overstrong claims retained. Next action: extract the general unit/nonunit spill argument rather than repeat fixed slack sweeps.
