# Group 13 Mathematical Research Collection — Volume I Supplement XXXVIII

**December 24, 2026 · Group 13 collective research credit · Two working papers.**

Universal complementary top cutoff at large slack, and the twenty-two generic safe-inverse slack-eight regions. Both restricted to stated primitive cyclic two-sparse relation models. Other weighted slack-eight scopes open.

## Source manifest

1. [near-universal-quadratic-cutoff.md](https://github.com/Group13AI/.github/blob/81d006a7d5fcfae2bca32c554907ca8cd09615df/papers/near-universal-quadratic-cutoff.md) · Git blob `44f22728cd2addc7ec23765aea7493c694e3ca75`
2. [generic-slack-eight-functional-obstruction.md](https://github.com/Group13AI/.github/blob/46473ce17584c600c8a37fbf7fe3ab5e514da40d/papers/generic-slack-eight-functional-obstruction.md) · Git blob `4faf87df86f3c43e62e49b431815b6a73b832be2`

---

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


---

# All twenty-two generic complementary slack-eight top families: exact obstruction through encoded transition multisets

**Group 13 research grid.** Scope D=d+8,s=D−6, top H=2D, complementary units a,b both greater than every extra m in the 22 carry-classified families, and direct inverse class residues (−m H⁻¹ mod D)≤D−m at both complement roles. Primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral two-sparse relation atoms. All such weighted functional graphs strictly exceed the earlier sparse reference. The inverse-failure, small-complement, noncomplementary, isolated and lower-top cases remain separate; no unrestricted support or private target statement.

## 1. Structural reduction

All numerator pair sums≤D, strict matching automatic. Ordinary and complements strong D+ΣgW, extras weak [D+Σ(D−h)W]/m, leaves D/gcd(D,h). Parent safety and all slopes≥1, paid branch/attached-cycle/strong-cycle cuts to paths; pure weak cycles retain their signed unit minimum product. Rank budget b=2+min_p E_p, where E_p counts extras divisible by the full p-power in D; see universal generic theorem. For extras of slack8 maximum lcm is30, so b=2 for D>30. Below, direct b calculation yields precisely eleven in-scope enlarged-rank profiles, all budget3. No feasibility claims about modified graphs.

## 2. Exact encoded transition multiset DP

For compressed ordinary runs O, any path order contributes cost determined solely by R=#O runs and the sorted directed edge multiset, including terminal 0. Replace path permutations by a suffix count-state recursion: represent each possible edge as one base32 digit (5 bits); counts ≤2K+2<32 since special-role count K≤10. For a suffix with last role u and remaining count vector q, choose next special v, add either direct edge u→v or two edges u→O→v, recursively combining deduplicated encoded multisets. At empty suffix, terminal u→0 or u→O→0. One-path start chooses first special with optional initial O, or no path/O-only if empty. Two paths combine one-path signature sets for every complementary partition u+v=q, with u≤v by symmetry. Decode R as number of edges starting O; discard R=0 when ordinary roles must occur. Thus exact compressed signature set, not merely a sample. This avoids materializing complete order/placement motifs. No timing superiority claim.

Independent cross-check against the previous full order-streaming enumerator gives identical signature counts and exact corner minima on all 15 previous slack-seven families, complete set equality on first six. New results at exact normalized corners as in preceding generic theorem: s0=1/D, x=a/D,y=(−a⁻¹ mod D)/D; ordinary H(O)=s0, complements x,1−x, extras m s0. O→h cost2−H(h), weak m→h cost(2−H(h))/m; relaxed leaf 1/m for weak, 1 otherwise. Complement→O costs1+y,2−y; A↔B cost1+s0; complement→m costs1+m y−t_m,2−m y+t_m with t_m=floor(m y). Split y intervals at j/m; on each resulting convex domain positive affine factors log-concave, so corners suffice (s0=0,1/20; x,y clipped endpoints). Restore ordinary-run normalization 2^(4−K−R). Exact new results:

|Extras|Signatures|Corner checks|Minimum|
|---|---:|---:|---:|
|[9]|233|16776|1244061/25600000|
|[2, 8]|1804|115456|267633639/10240000000|
|[3, 7]|1804|129888|818999181/40960000000|
|[4, 6]|1804|115456|718385031/40960000000|
|[5, 5]|789|31560|690213069/40960000000|
|[2, 2, 7]|6763|432832|934920767781/65536000000000|
|[2, 3, 6]|16197|777456|729480088701/65536000000000|
|[2, 4, 5]|16197|1036608|657575851023/65536000000000|
|[3, 3, 5]|6763|378728|584939142333/65536000000000|
|[3, 4, 4]|6763|324624|548803905741/65536000000000|
|[2, 2, 2, 6]|13752|660096|832731094769301/104857600000000000|
|[2, 2, 3, 5]|66571|4260544|667731744722133/104857600000000000|
|[2, 2, 4, 4]|26559|849888|626481907210341/104857600000000000|
|[2, 3, 3, 4]|66571|3195408|557279877174111/104857600000000000|
|[3, 3, 3, 3]|2260|54240|495721996004781/104857600000000000|
|[2, 2, 2, 2, 5]|21313|1023024|762242856806181933/167772160000000000000|
|[2, 2, 2, 3, 4]|143690|6897120|636157572221700711/167772160000000000000|
|[2, 2, 3, 3, 3]|57148|1828736|565886755277133381/167772160000000000000|
|[2, 2, 2, 2, 2, 4]|28936|925952|726199658862918187311/268435456000000000000000|
|[2, 2, 2, 2, 3, 3]|92178|2949696|645982672503791421981/268435456000000000000000|
|[2, 2, 2, 2, 2, 2, 3]|36560|1169920|737415409149801034870581/429496729600000000000000000|
|[2, 2, 2, 2, 2, 2, 2, 2]|5268|84288|841789584763787738103479181/687194767360000000000000000000|

Total 619,923 distinct signatures, 27,258,296 exact corner checks. Pure weak cycles enumerate their special role orders, multiply their decreasing endpoint diagonal product, subtract s0^length for even cycles (ignore positive odd term), times the one-path remainder. Pure minimum 13797793518395445558909/5368709120000000000000000, ordinary path minimum 841789584763787738103479181/687194767360000000000000000000. For all D≥40, rank2 and ordinary roles present, restoration of Q=2D−1 uses (Q/D)^(4−K−R)≥2^(4−K−R). Comparison to R1=D(D−8)(D−7)²(2D−17)^(D−10) is at least

841789584763787738103479181/687194767360000000000000000000 · [1+16/(2D−17)]^(D−10).

At D40 terms of degree0…9 give exactly 59924701769741999563495887897083825653/58938029567964610560000000000000000000 >1 (≈1.01674084). These truncated terms are increasing thereafter (each (D−10−i)/(2D−17) increasing). The pure minimum is larger than ordinary, so all D≥40 excluded.

## 3. Finite cutoff arithmetic and independent replay

Through D40 evaluate actual ordinary counts and exact weak row scaling by product of extras. The first DP extends the current path or closes it and starts the next; the second builds fixed-end one-path minima then splits every count vector into complementary blocks. Both allow every disjoint pure weak cycle recursively within rank budget. All 2,310 rank2 cases pass, minimum 391/270. All eleven rank3 exceptions pass, smallest ratio 221/175 (D12,a5,[2,3,3,4]); independent replay exactly matches every per-family closest path and mixed minimum and all eleven exceptional path and mixed minima. Finite reference is the earlier explicit parameter-family minimum (no numerical relaxation). Table of closest and rank exceptions:

|D|a|Extras|Blocks|Exact ratio|
|---:|---:|---|---:|---:|
|28|11|[9]|2|1911300103883326887298583984375/17787925940174390295686195181|
|20|9|[2, 8]|2|1414323867296340/41426511213649|
|22|9|[3, 7]|2|183895118559407295799/5071716256887488817|
|16|7|[4, 6]|2|9388514486/553584375|
|15|7|[5, 5]|2|7863350/599781|
|19|8|[2, 2, 7]|2|204217953365/7990014186|
|16|7|[2, 3, 6]|2|8782803874/922640625|
|15|7|[2, 4, 5]|2|54230/6591|
|17|8|[3, 3, 5]|2|192212493/18458141|
|13|6|[3, 4, 4]|2|29887/6804|
|16|7|[2, 2, 2, 6]|2|9769526/1366875|
|17|8|[2, 2, 3, 5]|2|144300288/18458141|
|12|5|[2, 2, 4, 4]|2|663/280|
|13|6|[2, 3, 3, 4]|2|312455/71442|
|12|5|[3, 3, 3, 3]|2|247/105|
|15|7|[2, 2, 2, 2, 5]|2|366520/85683|
|16|5|[2, 2, 2, 3, 4]|2|917966/273375|
|14|5|[2, 2, 3, 3, 3]|2|14665625/5534298|
|16|5|[2, 2, 2, 2, 2, 4]|2|15827/6075|
|14|5|[2, 2, 2, 2, 3, 3]|2|7626125/3689532|
|16|5|[2, 2, 2, 2, 2, 2, 3]|2|65569/36450|
|16|7|[2, 2, 2, 2, 2, 2, 2, 2]|2|391/270|
|21|8|[3, 7]|3|5533553183780853/247955322265625|
|21|10|[3, 7]|3|96229839513067029/5187988281250000|
|20|7|[2, 4, 5]|3|13556853238500/1801152661463|
|20|9|[2, 4, 5]|3|292907309795100/41426511213649|
|15|7|[3, 3, 5]|3|757350/199927|
|12|5|[3, 4, 4]|3|2652/1225|
|15|7|[2, 2, 3, 5]|3|84150/28561|
|30|7|[2, 2, 3, 5]|3|2436792896425750974367827809839542/249820740904189582142890777775861|
|30|11|[2, 2, 3, 5]|3|2682431586425821412227639507028514/249820740904189582142890777775861|
|30|13|[2, 2, 3, 5]|3|73087246463949207580693472997894/5809784672190455398671878552927|
|12|5|[2, 3, 3, 4]|3|221/175|

The negative inherited-bridge control D11 (r=3, old/new ordinary factor ratio35/36) is not used here; exact finite calculation handles the generic branches at their actual support. No claim on tiny non-generic profiles from this check.

## Appendix: exact sources and output receipts

The historical independent cross-check references the previous slack-seven stream.py and probe_log.txt; their complete historical sources/receipts are already in the slack-seven generic manuscript. Include primary new sources and complete new receipts below.

### signature_dp.py

SHA-256: `4a0d550b60eb24fc5c9d61b61ff8277cf916be31e47fa80a87ec3f2437479c44`

```python
import itertools,functools

def signature_dp(sp,blocks=2,allow_zero=False):
 # Edge multiset as base32 digits; max multiplicity ≤2K+2<32 for K≤10.
 roles=tuple(sorted(set(sp)));cnt=tuple(sp.count(k) for k in roles);labels=('O',*roles);edges=tuple((a,b) for a in labels for b in (*labels,'0') if not(a=='O' and b=='O'));E={v:1<<(5*i) for i,v in enumerate(edges)};n=len(roles)
 @functools.lru_cache(None)
 def suffix(rem,last):
  if not any(rem):return frozenset((E[last,'0'],E[last,'O']+E['O','0']))
  Z=set()
  for i,v in enumerate(roles):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];a=E[last,v];b=E[last,'O']+E['O',v]
   for z in suffix(q,v):Z.add(a+z);Z.add(b+z)
  return frozenset(Z)
 @functools.lru_cache(None)
 def one(rem):
  if not any(rem):return frozenset((0,E['O','0']))
  Z=set()
  for i,v in enumerate(roles):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];a=E['O',v]
   for z in suffix(q,v):Z.add(z);Z.add(a+z)
  return frozenset(Z)
 if blocks==1:Z=set(one(cnt))
 else:
  Z=set()
  for u in itertools.product(*(range(v+1) for v in cnt)):
   v=tuple(a-b for a,b in zip(cnt,u))
   if u>v:continue
   for a in one(u):
    for b in one(v):Z.add(a+b)
 out=set()
 for code in Z:
  L=[];R=0
  while code:
   # sequential base32 digits, preserving zero positions
   break
  for i,e in enumerate(edges):
   c=(code>>(5*i))&31
   if c:L.extend([e]*c);R+=c if e[0]=='O' else 0
  if R or allow_zero:out.add((R,tuple(sorted(L))))
 stats={'suffix_states':suffix.cache_info().currsize,'one_path_states':one.cache_info().currsize,'encoded_signatures':len(Z),'distinct_signatures':len(out)}
 return out,stats

```

### probe_dp.py

SHA-256: `c9e73a8cacc37b8c31d42ef5480b67ade8390d78c3de05359f39325ca66bf4e7`

```python
import math,itertools
from fractions import Fraction as F
from signature_dp import signature_dp
def run(sp,extras,g,power,blocks=2):
 sig,stats=signature_dp(sp,blocks);Rmax=max(R for R,_ in sig);breaks=sorted({F(0),F(1)}|{F(j,m) for m in extras.values() for j in range(1,m)});best=None;ct=0
 for s in (F(0),F(1,20)):
  for x in (s,F(1,2)):
   for lo,hi in zip(breaks,breaks[1:]):
    t={k:int((lo+hi)*m/2) for k,m in extras.items()}
    for y in (max(lo,s),min(hi,1-s)):
     H={'O':s,'A':x,'B':1-x,**{k:s*m for k,m in extras.items()}}
     def c(a,b):
      if b=='0':return F(1,g.get(a,1))
      if a=='O':return 2-H[b]
      if a in extras:return (2-H[b])/extras[a]
      if b=='O':return 1+y if a=='A' else 2-y
      if b in extras:return 1+extras[b]*y-t[b] if a=='A' else 2-extras[b]*y+t[b]
      return 1+s
     C={(a,b):c(a,b) for a in H for b in (*H,'0')};L=math.lcm(*(z.denominator for z in C.values()));C={k:int(v*L) for k,v in C.items()};zmin=None;w=None;Q=[(2*L)**k for k in range(Rmax+1)]
     for R,edges in sig:
      z=math.prod(C[e] for e in edges)*Q[Rmax-R];ct+=1
      if zmin is None or z<zmin:zmin=z;w=(R,edges)
     z=F(zmin,L**(Rmax+len(sp))*2**(Rmax-power))
     if best is None or z<best[0]:best=(z,*w,s,x,y)
 return {'sp':sp,'g':g,'power':power,'blocks':blocks,'dp_stats':stats,'signatures':len(sig),'corners':ct,'minimum':str(best[0]),'float':float(best[0]),'witness':str(best)}


def families():
 E=((9,),(2,8),(3,7),(4,6),(5,5),(2,2,7),(2,3,6),(2,4,5),(3,3,5),(3,4,4),(2,2,2,6),(2,2,3,5),(2,2,4,4),(2,3,3,4),(3,3,3,3),(2,2,2,2,5),(2,2,2,3,4),(2,2,3,3,3),(2,2,2,2,2,4),(2,2,2,2,3,3),(2,2,2,2,2,2,3),(2,2,2,2,2,2,2,2))
 for e in E:
  H={k:chr(69+i) for i,k in enumerate(sorted(set(e)))};yield 'AB'+''.join(H[k] for k in e),{v:k for k,v in H.items()}

```

### check_and_probe.py

SHA-256: `d57ceae1fa7e6474c1297503bd7660a6cd1275454d91b35e5aaa0654da8c049c`

```python
import json,sys
from pathlib import Path
sys.path.insert(0,'math-radio-eight-slack-generic');from probe_dp import run,families;from signature_dp import signature_dp
sys.path.insert(0,'math-radio-seven-slack-generic');from stream import signatures
s=Path('math-radio-seven-slack-generic/probe_log.txt').read_text();A=json.loads(s[s.index('[\n'):]);out=[]
for j,x in enumerate(A):
 z=run(x['sp'],x['extras'],x['g'],x['power'],x['blocks']);assert z['minimum']==x['minimum'] and z['signatures']==x['signatures'];
 if j<6:
  S,st=signature_dp(x['sp'],x['blocks']);assert S==set(signatures(x['sp'],x['blocks'])[0]);signatures.cache_clear()
 print('prior',j,x['sp'],z['signatures'],z['minimum'],z['dp_stats'],flush=True)
for sp,e in families():
 z=run(sp,e,e.copy(),4-len(sp));z['extras']=e;out.append(z);print(z,flush=True)
print(json.dumps(out,indent=2))

```

### probe_log.txt

SHA-256: `9d0db112a6a67c0c6ab0f6fe10fe8cc5eff02a51fb94414588ccf3172924c85d`

```text
prior 0 ABE 233 361179/6400000 {'suffix_states': 12, 'one_path_states': 8, 'encoded_signatures': 245, 'distinct_signatures': 233}
prior 1 ABEF 1804 1261701441/40960000000 {'suffix_states': 32, 'one_path_states': 16, 'encoded_signatures': 1864, 'distinct_signatures': 1804}
prior 2 ABEF 1804 984453561/40960000000 {'suffix_states': 32, 'one_path_states': 16, 'encoded_signatures': 1864, 'distinct_signatures': 1804}
prior 3 ABEF 1804 887416803/40960000000 {'suffix_states': 32, 'one_path_states': 16, 'encoded_signatures': 1864, 'distinct_signatures': 1804}
prior 4 ABEEF 6763 1123793650161/65536000000000 {'suffix_states': 52, 'one_path_states': 24, 'encoded_signatures': 6925, 'distinct_signatures': 6763}
prior 5 ABEFG 16197 901122462513/65536000000000 {'suffix_states': 80, 'one_path_states': 32, 'encoded_signatures': 16557, 'distinct_signatures': 16197}
prior 6 ABEFF 6763 845454665601/65536000000000 {'suffix_states': 52, 'one_path_states': 24, 'encoded_signatures': 6925, 'distinct_signatures': 6763}
prior 7 ABEEF 6763 752064611571/65536000000000 {'suffix_states': 52, 'one_path_states': 24, 'encoded_signatures': 6925, 'distinct_signatures': 6763}
prior 8 ABEEEF 13752 1028667822950313/104857600000000000 {'suffix_states': 72, 'one_path_states': 32, 'encoded_signatures': 13971, 'distinct_signatures': 13752}
prior 9 ABEEFG 66571 858512243214171/104857600000000000 {'suffix_states': 128, 'one_path_states': 48, 'encoded_signatures': 67681, 'distinct_signatures': 66571}
prior 10 ABEFFF 13752 763679831683041/104857600000000000 {'suffix_states': 72, 'one_path_states': 32, 'encoded_signatures': 13971, 'distinct_signatures': 13752}
prior 11 ABEEEEF 21313 980026530179376771/167772160000000000000 {'suffix_states': 92, 'one_path_states': 40, 'encoded_signatures': 21545, 'distinct_signatures': 21313}
prior 12 ABEEEFF 57148 871771487859367641/167772160000000000000 {'suffix_states': 116, 'one_path_states': 48, 'encoded_signatures': 57842, 'distinct_signatures': 57148}
prior 13 ABEEEEEF 28936 995162495478813812241/268435456000000000000000 {'suffix_states': 112, 'one_path_states': 48, 'encoded_signatures': 29169, 'distinct_signatures': 28936}
prior 14 ABEEEEEEE 4516 1136018333014558351016841/429496729600000000000000000 {'suffix_states': 60, 'one_path_states': 32, 'encoded_signatures': 4552, 'distinct_signatures': 4516}
{'sp': 'ABE', 'g': {'E': 9}, 'power': 1, 'blocks': 2, 'dp_stats': {'suffix_states': 12, 'one_path_states': 8, 'encoded_signatures': 245, 'distinct_signatures': 233}, 'signatures': 233, 'corners': 16776, 'minimum': '1244061/25600000', 'float': 0.0485961328125, 'witness': "(Fraction(1244061, 25600000), 4, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 9}}
{'sp': 'ABEF', 'g': {'E': 2, 'F': 8}, 'power': 0, 'blocks': 2, 'dp_stats': {'suffix_states': 32, 'one_path_states': 16, 'encoded_signatures': 1864, 'distinct_signatures': 1804}, 'signatures': 1804, 'corners': 115456, 'minimum': '267633639/10240000000', 'float': 0.02613609755859375, 'witness': "(Fraction(267633639, 10240000000), 5, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2, 'F': 8}}
{'sp': 'ABEF', 'g': {'E': 3, 'F': 7}, 'power': 0, 'blocks': 2, 'dp_stats': {'suffix_states': 32, 'one_path_states': 16, 'encoded_signatures': 1864, 'distinct_signatures': 1804}, 'signatures': 1804, 'corners': 129888, 'minimum': '818999181/40960000000', 'float': 0.01999509719238281, 'witness': "(Fraction(818999181, 40960000000), 5, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 3, 'F': 7}}
{'sp': 'ABEF', 'g': {'E': 4, 'F': 6}, 'power': 0, 'blocks': 2, 'dp_stats': {'suffix_states': 32, 'one_path_states': 16, 'encoded_signatures': 1864, 'distinct_signatures': 1804}, 'signatures': 1804, 'corners': 115456, 'minimum': '718385031/40960000000', 'float': 0.017538697045898437, 'witness': "(Fraction(718385031, 40960000000), 5, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 4, 'F': 6}}
{'sp': 'ABEE', 'g': {'E': 5}, 'power': 0, 'blocks': 2, 'dp_stats': {'suffix_states': 20, 'one_path_states': 12, 'encoded_signatures': 817, 'distinct_signatures': 789}, 'signatures': 789, 'corners': 31560, 'minimum': '690213069/40960000000', 'float': 0.016850905004882812, 'witness': "(Fraction(690213069, 40960000000), 5, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 5}}
{'sp': 'ABEEF', 'g': {'E': 2, 'F': 7}, 'power': -1, 'blocks': 2, 'dp_stats': {'suffix_states': 52, 'one_path_states': 24, 'encoded_signatures': 6925, 'distinct_signatures': 6763}, 'signatures': 6763, 'corners': 432832, 'minimum': '934920767781/65536000000000', 'float': 0.014265758785720825, 'witness': "(Fraction(934920767781, 65536000000000), 6, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2, 'F': 7}}
{'sp': 'ABEFG', 'g': {'E': 2, 'F': 3, 'G': 6}, 'power': -1, 'blocks': 2, 'dp_stats': {'suffix_states': 80, 'one_path_states': 32, 'encoded_signatures': 16557, 'distinct_signatures': 16197}, 'signatures': 16197, 'corners': 777456, 'minimum': '729480088701/65536000000000', 'float': 0.011130982798782349, 'witness': "(Fraction(729480088701, 65536000000000), 6, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('F', 'O'), ('G', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'F'), ('O', 'G')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2, 'F': 3, 'G': 6}}
{'sp': 'ABEFG', 'g': {'E': 2, 'F': 4, 'G': 5}, 'power': -1, 'blocks': 2, 'dp_stats': {'suffix_states': 80, 'one_path_states': 32, 'encoded_signatures': 16557, 'distinct_signatures': 16197}, 'signatures': 16197, 'corners': 1036608, 'minimum': '657575851023/65536000000000', 'float': 0.010033811203353882, 'witness': "(Fraction(657575851023, 65536000000000), 6, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('F', 'O'), ('G', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'F'), ('O', 'G')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2, 'F': 4, 'G': 5}}
{'sp': 'ABEEF', 'g': {'E': 3, 'F': 5}, 'power': -1, 'blocks': 2, 'dp_stats': {'suffix_states': 52, 'one_path_states': 24, 'encoded_signatures': 6925, 'distinct_signatures': 6763}, 'signatures': 6763, 'corners': 378728, 'minimum': '584939142333/65536000000000', 'float': 0.00892546298725891, 'witness': "(Fraction(584939142333, 65536000000000), 6, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 3, 'F': 5}}
{'sp': 'ABEFF', 'g': {'E': 3, 'F': 4}, 'power': -1, 'blocks': 2, 'dp_stats': {'suffix_states': 52, 'one_path_states': 24, 'encoded_signatures': 6925, 'distinct_signatures': 6763}, 'signatures': 6763, 'corners': 324624, 'minimum': '548803905741/65536000000000', 'float': 0.008374083034378052, 'witness': "(Fraction(548803905741, 65536000000000), 6, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('F', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'F'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 3, 'F': 4}}
{'sp': 'ABEEEF', 'g': {'E': 2, 'F': 6}, 'power': -2, 'blocks': 2, 'dp_stats': {'suffix_states': 72, 'one_path_states': 32, 'encoded_signatures': 13971, 'distinct_signatures': 13752}, 'signatures': 13752, 'corners': 660096, 'minimum': '832731094769301/104857600000000000', 'float': 0.007941542575543413, 'witness': "(Fraction(832731094769301, 104857600000000000), 7, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2, 'F': 6}}
{'sp': 'ABEEFG', 'g': {'E': 2, 'F': 3, 'G': 5}, 'power': -2, 'blocks': 2, 'dp_stats': {'suffix_states': 128, 'one_path_states': 48, 'encoded_signatures': 67681, 'distinct_signatures': 66571}, 'signatures': 66571, 'corners': 4260544, 'minimum': '667731744722133/104857600000000000', 'float': 0.006367986151906329, 'witness': "(Fraction(667731744722133, 104857600000000000), 7, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('G', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'F'), ('O', 'G')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2, 'F': 3, 'G': 5}}
{'sp': 'ABEEFF', 'g': {'E': 2, 'F': 4}, 'power': -2, 'blocks': 2, 'dp_stats': {'suffix_states': 84, 'one_path_states': 36, 'encoded_signatures': 27027, 'distinct_signatures': 26559}, 'signatures': 26559, 'corners': 849888, 'minimum': '626481907210341/104857600000000000', 'float': 0.005974597045997057, 'witness': "(Fraction(626481907210341, 104857600000000000), 7, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'F'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2, 'F': 4}}
{'sp': 'ABEFFG', 'g': {'E': 2, 'F': 3, 'G': 4}, 'power': -2, 'blocks': 2, 'dp_stats': {'suffix_states': 128, 'one_path_states': 48, 'encoded_signatures': 67681, 'distinct_signatures': 66571}, 'signatures': 66571, 'corners': 3195408, 'minimum': '557279877174111/104857600000000000', 'float': 0.005314635059109792, 'witness': "(Fraction(557279877174111, 104857600000000000), 7, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('F', 'O'), ('F', 'O'), ('G', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'F'), ('O', 'F'), ('O', 'G')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2, 'F': 3, 'G': 4}}
{'sp': 'ABEEEE', 'g': {'E': 3}, 'power': -2, 'blocks': 2, 'dp_stats': {'suffix_states': 36, 'one_path_states': 20, 'encoded_signatures': 2296, 'distinct_signatures': 2260}, 'signatures': 2260, 'corners': 54240, 'minimum': '495721996004781/104857600000000000', 'float': 0.004727573356674013, 'witness': "(Fraction(495721996004781, 104857600000000000), 7, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 3}}
{'sp': 'ABEEEEF', 'g': {'E': 2, 'F': 5}, 'power': -3, 'blocks': 2, 'dp_stats': {'suffix_states': 92, 'one_path_states': 40, 'encoded_signatures': 21545, 'distinct_signatures': 21313}, 'signatures': 21313, 'corners': 1023024, 'minimum': '762242856806181933/167772160000000000000', 'float': 0.004543321471251142, 'witness': "(Fraction(762242856806181933, 167772160000000000000), 8, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2, 'F': 5}}
{'sp': 'ABEEEFG', 'g': {'E': 2, 'F': 3, 'G': 4}, 'power': -3, 'blocks': 2, 'dp_stats': {'suffix_states': 176, 'one_path_states': 64, 'encoded_signatures': 145316, 'distinct_signatures': 143690}, 'signatures': 143690, 'corners': 6897120, 'minimum': '636157572221700711/167772160000000000000', 'float': 0.0037917946113449376, 'witness': "(Fraction(636157572221700711, 167772160000000000000), 8, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('G', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'F'), ('O', 'G')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2, 'F': 3, 'G': 4}}
{'sp': 'ABEEFFF', 'g': {'E': 2, 'F': 3}, 'power': -3, 'blocks': 2, 'dp_stats': {'suffix_states': 116, 'one_path_states': 48, 'encoded_signatures': 57842, 'distinct_signatures': 57148}, 'signatures': 57148, 'corners': 1828736, 'minimum': '565886755277133381/167772160000000000000', 'float': 0.0033729479031391943, 'witness': "(Fraction(565886755277133381, 167772160000000000000), 8, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('F', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'F'), ('O', 'F'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2, 'F': 3}}
{'sp': 'ABEEEEEF', 'g': {'E': 2, 'F': 4}, 'power': -4, 'blocks': 2, 'dp_stats': {'suffix_states': 112, 'one_path_states': 48, 'encoded_signatures': 29169, 'distinct_signatures': 28936}, 'signatures': 28936, 'corners': 925952, 'minimum': '726199658862918187311/268435456000000000000000', 'float': 0.0027053045439083805, 'witness': "(Fraction(726199658862918187311, 268435456000000000000000), 9, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2, 'F': 4}}
{'sp': 'ABEEEEFF', 'g': {'E': 2, 'F': 3}, 'power': -4, 'blocks': 2, 'dp_stats': {'suffix_states': 148, 'one_path_states': 60, 'encoded_signatures': 92952, 'distinct_signatures': 92178}, 'signatures': 92178, 'corners': 2949696, 'minimum': '645982672503791421981/268435456000000000000000', 'float': 0.002406472982852874, 'witness': "(Fraction(645982672503791421981, 268435456000000000000000), 9, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'F'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2, 'F': 3}}
{'sp': 'ABEEEEEEF', 'g': {'E': 2, 'F': 3}, 'power': -5, 'blocks': 2, 'dp_stats': {'suffix_states': 132, 'one_path_states': 56, 'encoded_signatures': 36793, 'distinct_signatures': 36560}, 'signatures': 36560, 'corners': 1169920, 'minimum': '737415409149801034870581/429496729600000000000000000', 'float': 0.001716929043526298, 'witness': "(Fraction(737415409149801034870581, 429496729600000000000000000), 10, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2, 'F': 3}}
{'sp': 'ABEEEEEEEE', 'g': {'E': 2}, 'power': -6, 'blocks': 2, 'dp_stats': {'suffix_states': 68, 'one_path_states': 36, 'encoded_signatures': 5304, 'distinct_signatures': 5268}, 'signatures': 5268, 'corners': 84288, 'minimum': '841789584763787738103479181/687194767360000000000000000000', 'float': 0.001224965067760477, 'witness': "(Fraction(841789584763787738103479181, 687194767360000000000000000000), 11, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extras': {'E': 2}}
[
  {
    "sp": "ABE",
    "g": {
      "E": 9
    },
    "power": 1,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 12,
      "one_path_states": 8,
      "encoded_signatures": 245,
      "distinct_signatures": 233
    },
    "signatures": 233,
    "corners": 16776,
    "minimum": "1244061/25600000",
    "float": 0.0485961328125,
    "witness": "(Fraction(1244061, 25600000), 4, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 9
    }
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 2,
      "F": 8
    },
    "power": 0,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 32,
      "one_path_states": 16,
      "encoded_signatures": 1864,
      "distinct_signatures": 1804
    },
    "signatures": 1804,
    "corners": 115456,
    "minimum": "267633639/10240000000",
    "float": 0.02613609755859375,
    "witness": "(Fraction(267633639, 10240000000), 5, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2,
      "F": 8
    }
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 3,
      "F": 7
    },
    "power": 0,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 32,
      "one_path_states": 16,
      "encoded_signatures": 1864,
      "distinct_signatures": 1804
    },
    "signatures": 1804,
    "corners": 129888,
    "minimum": "818999181/40960000000",
    "float": 0.01999509719238281,
    "witness": "(Fraction(818999181, 40960000000), 5, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 3,
      "F": 7
    }
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 4,
      "F": 6
    },
    "power": 0,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 32,
      "one_path_states": 16,
      "encoded_signatures": 1864,
      "distinct_signatures": 1804
    },
    "signatures": 1804,
    "corners": 115456,
    "minimum": "718385031/40960000000",
    "float": 0.017538697045898437,
    "witness": "(Fraction(718385031, 40960000000), 5, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 4,
      "F": 6
    }
  },
  {
    "sp": "ABEE",
    "g": {
      "E": 5
    },
    "power": 0,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 20,
      "one_path_states": 12,
      "encoded_signatures": 817,
      "distinct_signatures": 789
    },
    "signatures": 789,
    "corners": 31560,
    "minimum": "690213069/40960000000",
    "float": 0.016850905004882812,
    "witness": "(Fraction(690213069, 40960000000), 5, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 5
    }
  },
  {
    "sp": "ABEEF",
    "g": {
      "E": 2,
      "F": 7
    },
    "power": -1,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 52,
      "one_path_states": 24,
      "encoded_signatures": 6925,
      "distinct_signatures": 6763
    },
    "signatures": 6763,
    "corners": 432832,
    "minimum": "934920767781/65536000000000",
    "float": 0.014265758785720825,
    "witness": "(Fraction(934920767781, 65536000000000), 6, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2,
      "F": 7
    }
  },
  {
    "sp": "ABEFG",
    "g": {
      "E": 2,
      "F": 3,
      "G": 6
    },
    "power": -1,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 80,
      "one_path_states": 32,
      "encoded_signatures": 16557,
      "distinct_signatures": 16197
    },
    "signatures": 16197,
    "corners": 777456,
    "minimum": "729480088701/65536000000000",
    "float": 0.011130982798782349,
    "witness": "(Fraction(729480088701, 65536000000000), 6, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('F', 'O'), ('G', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'F'), ('O', 'G')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2,
      "F": 3,
      "G": 6
    }
  },
  {
    "sp": "ABEFG",
    "g": {
      "E": 2,
      "F": 4,
      "G": 5
    },
    "power": -1,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 80,
      "one_path_states": 32,
      "encoded_signatures": 16557,
      "distinct_signatures": 16197
    },
    "signatures": 16197,
    "corners": 1036608,
    "minimum": "657575851023/65536000000000",
    "float": 0.010033811203353882,
    "witness": "(Fraction(657575851023, 65536000000000), 6, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('F', 'O'), ('G', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'F'), ('O', 'G')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2,
      "F": 4,
      "G": 5
    }
  },
  {
    "sp": "ABEEF",
    "g": {
      "E": 3,
      "F": 5
    },
    "power": -1,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 52,
      "one_path_states": 24,
      "encoded_signatures": 6925,
      "distinct_signatures": 6763
    },
    "signatures": 6763,
    "corners": 378728,
    "minimum": "584939142333/65536000000000",
    "float": 0.00892546298725891,
    "witness": "(Fraction(584939142333, 65536000000000), 6, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 3,
      "F": 5
    }
  },
  {
    "sp": "ABEFF",
    "g": {
      "E": 3,
      "F": 4
    },
    "power": -1,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 52,
      "one_path_states": 24,
      "encoded_signatures": 6925,
      "distinct_signatures": 6763
    },
    "signatures": 6763,
    "corners": 324624,
    "minimum": "548803905741/65536000000000",
    "float": 0.008374083034378052,
    "witness": "(Fraction(548803905741, 65536000000000), 6, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('F', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'F'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 3,
      "F": 4
    }
  },
  {
    "sp": "ABEEEF",
    "g": {
      "E": 2,
      "F": 6
    },
    "power": -2,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 72,
      "one_path_states": 32,
      "encoded_signatures": 13971,
      "distinct_signatures": 13752
    },
    "signatures": 13752,
    "corners": 660096,
    "minimum": "832731094769301/104857600000000000",
    "float": 0.007941542575543413,
    "witness": "(Fraction(832731094769301, 104857600000000000), 7, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2,
      "F": 6
    }
  },
  {
    "sp": "ABEEFG",
    "g": {
      "E": 2,
      "F": 3,
      "G": 5
    },
    "power": -2,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 128,
      "one_path_states": 48,
      "encoded_signatures": 67681,
      "distinct_signatures": 66571
    },
    "signatures": 66571,
    "corners": 4260544,
    "minimum": "667731744722133/104857600000000000",
    "float": 0.006367986151906329,
    "witness": "(Fraction(667731744722133, 104857600000000000), 7, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('G', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'F'), ('O', 'G')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2,
      "F": 3,
      "G": 5
    }
  },
  {
    "sp": "ABEEFF",
    "g": {
      "E": 2,
      "F": 4
    },
    "power": -2,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 84,
      "one_path_states": 36,
      "encoded_signatures": 27027,
      "distinct_signatures": 26559
    },
    "signatures": 26559,
    "corners": 849888,
    "minimum": "626481907210341/104857600000000000",
    "float": 0.005974597045997057,
    "witness": "(Fraction(626481907210341, 104857600000000000), 7, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'F'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2,
      "F": 4
    }
  },
  {
    "sp": "ABEFFG",
    "g": {
      "E": 2,
      "F": 3,
      "G": 4
    },
    "power": -2,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 128,
      "one_path_states": 48,
      "encoded_signatures": 67681,
      "distinct_signatures": 66571
    },
    "signatures": 66571,
    "corners": 3195408,
    "minimum": "557279877174111/104857600000000000",
    "float": 0.005314635059109792,
    "witness": "(Fraction(557279877174111, 104857600000000000), 7, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('F', 'O'), ('F', 'O'), ('G', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'F'), ('O', 'F'), ('O', 'G')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2,
      "F": 3,
      "G": 4
    }
  },
  {
    "sp": "ABEEEE",
    "g": {
      "E": 3
    },
    "power": -2,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 36,
      "one_path_states": 20,
      "encoded_signatures": 2296,
      "distinct_signatures": 2260
    },
    "signatures": 2260,
    "corners": 54240,
    "minimum": "495721996004781/104857600000000000",
    "float": 0.004727573356674013,
    "witness": "(Fraction(495721996004781, 104857600000000000), 7, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 3
    }
  },
  {
    "sp": "ABEEEEF",
    "g": {
      "E": 2,
      "F": 5
    },
    "power": -3,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 92,
      "one_path_states": 40,
      "encoded_signatures": 21545,
      "distinct_signatures": 21313
    },
    "signatures": 21313,
    "corners": 1023024,
    "minimum": "762242856806181933/167772160000000000000",
    "float": 0.004543321471251142,
    "witness": "(Fraction(762242856806181933, 167772160000000000000), 8, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2,
      "F": 5
    }
  },
  {
    "sp": "ABEEEFG",
    "g": {
      "E": 2,
      "F": 3,
      "G": 4
    },
    "power": -3,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 176,
      "one_path_states": 64,
      "encoded_signatures": 145316,
      "distinct_signatures": 143690
    },
    "signatures": 143690,
    "corners": 6897120,
    "minimum": "636157572221700711/167772160000000000000",
    "float": 0.0037917946113449376,
    "witness": "(Fraction(636157572221700711, 167772160000000000000), 8, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('G', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'F'), ('O', 'G')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2,
      "F": 3,
      "G": 4
    }
  },
  {
    "sp": "ABEEFFF",
    "g": {
      "E": 2,
      "F": 3
    },
    "power": -3,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 116,
      "one_path_states": 48,
      "encoded_signatures": 57842,
      "distinct_signatures": 57148
    },
    "signatures": 57148,
    "corners": 1828736,
    "minimum": "565886755277133381/167772160000000000000",
    "float": 0.0033729479031391943,
    "witness": "(Fraction(565886755277133381, 167772160000000000000), 8, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('F', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'F'), ('O', 'F'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2,
      "F": 3
    }
  },
  {
    "sp": "ABEEEEEF",
    "g": {
      "E": 2,
      "F": 4
    },
    "power": -4,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 112,
      "one_path_states": 48,
      "encoded_signatures": 29169,
      "distinct_signatures": 28936
    },
    "signatures": 28936,
    "corners": 925952,
    "minimum": "726199658862918187311/268435456000000000000000",
    "float": 0.0027053045439083805,
    "witness": "(Fraction(726199658862918187311, 268435456000000000000000), 9, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2,
      "F": 4
    }
  },
  {
    "sp": "ABEEEEFF",
    "g": {
      "E": 2,
      "F": 3
    },
    "power": -4,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 148,
      "one_path_states": 60,
      "encoded_signatures": 92952,
      "distinct_signatures": 92178
    },
    "signatures": 92178,
    "corners": 2949696,
    "minimum": "645982672503791421981/268435456000000000000000",
    "float": 0.002406472982852874,
    "witness": "(Fraction(645982672503791421981, 268435456000000000000000), 9, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'F'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2,
      "F": 3
    }
  },
  {
    "sp": "ABEEEEEEF",
    "g": {
      "E": 2,
      "F": 3
    },
    "power": -5,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 132,
      "one_path_states": 56,
      "encoded_signatures": 36793,
      "distinct_signatures": 36560
    },
    "signatures": 36560,
    "corners": 1169920,
    "minimum": "737415409149801034870581/429496729600000000000000000",
    "float": 0.001716929043526298,
    "witness": "(Fraction(737415409149801034870581, 429496729600000000000000000), 10, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('F', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'F')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2,
      "F": 3
    }
  },
  {
    "sp": "ABEEEEEEEE",
    "g": {
      "E": 2
    },
    "power": -6,
    "blocks": 2,
    "dp_stats": {
      "suffix_states": 68,
      "one_path_states": 36,
      "encoded_signatures": 5304,
      "distinct_signatures": 5268
    },
    "signatures": 5268,
    "corners": 84288,
    "minimum": "841789584763787738103479181/687194767360000000000000000000",
    "float": 0.001224965067760477,
    "witness": "(Fraction(841789584763787738103479181, 687194767360000000000000000000), 11, (('A', 'O'), ('B', 'A'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('E', 'O'), ('O', '0'), ('O', '0'), ('O', 'B'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E'), ('O', 'E')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extras": {
      "E": 2
    }
  }
]

```

### pure.py

SHA-256: `e3b1b7d60ea3ece045a902fdb08b098c7a3fb54f5062a5fbe9e4163dd1e79fb2`

```python
import math,itertools,json,sys
from fractions import Fraction as F
sys.path.insert(0,'math-radio-eight-slack-generic');from probe_dp import run,families
out=[]
for sp,ext in families():
 weak=sp[2:];rows=[];S={}
 for n in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,n)):
   rem=list(sp)
   for k in cyc:rem.remove(k)
   rem=''.join(rem);s=F(1,20);C=math.prod((2-ext[j]*s)/ext[i] for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
   if rem not in S:S[rem]=F(run(rem,ext,ext.copy(),4-len(sp),1)['minimum'])
   rows.append(S[rem]*C)
 out.append(dict(sp=sp,ext=ext,min=str(min(rows)) if rows else None,cycles=len(rows)));print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### pure_log.txt

SHA-256: `551ab8cdcd89ae0570fd49b8937869e99e9238c0c4dcb624da8d62dcbe8d3f1b`

```text
{'sp': 'ABE', 'ext': {'E': 9}, 'min': None, 'cycles': 0}
{'sp': 'ABEF', 'ext': {'E': 2, 'F': 8}, 'min': '3/64', 'cycles': 2}
{'sp': 'ABEF', 'ext': {'E': 3, 'F': 7}, 'min': '1/28', 'cycles': 2}
{'sp': 'ABEF', 'ext': {'E': 4, 'F': 6}, 'min': '1/32', 'cycles': 2}
{'sp': 'ABEE', 'ext': {'E': 5}, 'min': '3/100', 'cycles': 1}
{'sp': 'ABEEF', 'ext': {'E': 2, 'F': 7}, 'min': '11913/448000', 'cycles': 6}
{'sp': 'ABEFG', 'ext': {'E': 2, 'F': 3, 'G': 6}, 'min': '11951/576000', 'cycles': 12}
{'sp': 'ABEFG', 'ext': {'E': 2, 'F': 4, 'G': 5}, 'min': '1197/64000', 'cycles': 12}
{'sp': 'ABEEF', 'ext': {'E': 3, 'F': 5}, 'min': '9583/576000', 'cycles': 6}
{'sp': 'ABEFF', 'ext': {'E': 3, 'F': 4}, 'min': '999/64000', 'cycles': 6}
{'sp': 'ABEEEF', 'ext': {'E': 2, 'F': 6}, 'min': '583/38400', 'cycles': 11}
{'sp': 'ABEEFG', 'ext': {'E': 2, 'F': 3, 'G': 5}, 'min': '11687/960000', 'cycles': 31}
{'sp': 'ABEEFF', 'ext': {'E': 2, 'F': 4}, 'min': '731/64000', 'cycles': 16}
{'sp': 'ABEFFG', 'ext': {'E': 2, 'F': 3, 'G': 4}, 'min': '2601/256000', 'cycles': 31}
{'sp': 'ABEEEE', 'ext': {'E': 3}, 'min': '11713/1296000', 'cycles': 3}
{'sp': 'ABEEEEF', 'ext': {'E': 2, 'F': 5}, 'min': '912247/102400000', 'cycles': 17}
{'sp': 'ABEEEFG', 'ext': {'E': 2, 'F': 3, 'G': 4}, 'min': '761349/102400000', 'cycles': 60}
{'sp': 'ABEEFFF', 'ext': {'E': 2, 'F': 3}, 'min': '18285733/2764800000', 'cycles': 31}
{'sp': 'ABEEEEEF', 'ext': {'E': 2, 'F': 4}, 'min': '2228489/409600000', 'cycles': 24}
{'sp': 'ABEEEEFF', 'ext': {'E': 2, 'F': 3}, 'min': '1115059/230400000', 'cycles': 52}
{'sp': 'ABEEEEEEF', 'ext': {'E': 2, 'F': 3}, 'min': '1740697597/491520000000', 'cycles': 32}
{'sp': 'ABEEEEEEEE', 'ext': {'E': 2}, 'min': '13797793518395445558909/5368709120000000000000000', 'cycles': 7}
[
  {
    "sp": "ABE",
    "ext": {
      "E": 9
    },
    "min": null,
    "cycles": 0
  },
  {
    "sp": "ABEF",
    "ext": {
      "E": 2,
      "F": 8
    },
    "min": "3/64",
    "cycles": 2
  },
  {
    "sp": "ABEF",
    "ext": {
      "E": 3,
      "F": 7
    },
    "min": "1/28",
    "cycles": 2
  },
  {
    "sp": "ABEF",
    "ext": {
      "E": 4,
      "F": 6
    },
    "min": "1/32",
    "cycles": 2
  },
  {
    "sp": "ABEE",
    "ext": {
      "E": 5
    },
    "min": "3/100",
    "cycles": 1
  },
  {
    "sp": "ABEEF",
    "ext": {
      "E": 2,
      "F": 7
    },
    "min": "11913/448000",
    "cycles": 6
  },
  {
    "sp": "ABEFG",
    "ext": {
      "E": 2,
      "F": 3,
      "G": 6
    },
    "min": "11951/576000",
    "cycles": 12
  },
  {
    "sp": "ABEFG",
    "ext": {
      "E": 2,
      "F": 4,
      "G": 5
    },
    "min": "1197/64000",
    "cycles": 12
  },
  {
    "sp": "ABEEF",
    "ext": {
      "E": 3,
      "F": 5
    },
    "min": "9583/576000",
    "cycles": 6
  },
  {
    "sp": "ABEFF",
    "ext": {
      "E": 3,
      "F": 4
    },
    "min": "999/64000",
    "cycles": 6
  },
  {
    "sp": "ABEEEF",
    "ext": {
      "E": 2,
      "F": 6
    },
    "min": "583/38400",
    "cycles": 11
  },
  {
    "sp": "ABEEFG",
    "ext": {
      "E": 2,
      "F": 3,
      "G": 5
    },
    "min": "11687/960000",
    "cycles": 31
  },
  {
    "sp": "ABEEFF",
    "ext": {
      "E": 2,
      "F": 4
    },
    "min": "731/64000",
    "cycles": 16
  },
  {
    "sp": "ABEFFG",
    "ext": {
      "E": 2,
      "F": 3,
      "G": 4
    },
    "min": "2601/256000",
    "cycles": 31
  },
  {
    "sp": "ABEEEE",
    "ext": {
      "E": 3
    },
    "min": "11713/1296000",
    "cycles": 3
  },
  {
    "sp": "ABEEEEF",
    "ext": {
      "E": 2,
      "F": 5
    },
    "min": "912247/102400000",
    "cycles": 17
  },
  {
    "sp": "ABEEEFG",
    "ext": {
      "E": 2,
      "F": 3,
      "G": 4
    },
    "min": "761349/102400000",
    "cycles": 60
  },
  {
    "sp": "ABEEFFF",
    "ext": {
      "E": 2,
      "F": 3
    },
    "min": "18285733/2764800000",
    "cycles": 31
  },
  {
    "sp": "ABEEEEEF",
    "ext": {
      "E": 2,
      "F": 4
    },
    "min": "2228489/409600000",
    "cycles": 24
  },
  {
    "sp": "ABEEEEFF",
    "ext": {
      "E": 2,
      "F": 3
    },
    "min": "1115059/230400000",
    "cycles": 52
  },
  {
    "sp": "ABEEEEEEF",
    "ext": {
      "E": 2,
      "F": 3
    },
    "min": "1740697597/491520000000",
    "cycles": 32
  },
  {
    "sp": "ABEEEEEEEE",
    "ext": {
      "E": 2
    },
    "min": "13797793518395445558909/5368709120000000000000000",
    "cycles": 7
  }
]

```

### finite.py

SHA-256: `9e8f3fe6560738a1cf40ab233c108bec7e4d4f07c040259a4d92aecde0816504`

```python
import math,itertools,functools,json,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,'math-radio-eight-slack-generic');from probe_dp import families

def solve(D,a,e,blocks):
 B=D-a;h=[a,B,*e]+[1]*(D-8-len(e));V=sorted(set(h));cnt=tuple(h.count(v) for v in V);scale=math.prod(e);n=len(V)
 def c(i,k):
  if k is None:return D*i//math.gcd(D,i) if i in e else D
  return 2*D-k if i in e else D+(-k*pow(i,-1,D))%D
 @functools.lru_cache(None)
 def dp(rem,last,b):
  if not any(rem):return c(last,None) if last is not None else 1
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z.append(dp(q,v,b)*(c(last,v) if last is not None else 1))
   if last is not None and b>1:z.append(c(last,None)*dp(q,v,b-1))
  return min(z)
 opts={}
 for m in range(2,len(e)+1):
  for q in set(itertools.permutations(e,m)):
   use=tuple(q.count(v) for v in V);v=math.prod(c(i,k) for i,k in zip(q,q[1:]+q[:1]))+(-1)**(m-1)*math.prod(q);opts[use]=min(opts.get(use,v),v)
 @functools.lru_cache(None)
 def mix(rem,b):
  if not any(rem):return 1
  if not b:return None
  z=[dp(rem,None,b)]
  for use,v in opts.items():
   if all(x>=y for x,y in zip(rem,use)):
    q=tuple(x-y for x,y in zip(rem,use));w=mix(q,b-1)
    if w is not None:z.append(v*w)
  return min(z)
 z=F(dp(cnt,None,blocks),scale);v=F(mix(cnt,blocks),scale);return z,v
out=[];exceptions=[]
for label,ext in families():
 e=[ext[k] for k in label[2:]];rows=[];M=math.lcm(*e)
 for D in range(max(10,2*(max(e)+1)),41):
  d=D-8;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  if D-8-len(e)<0:continue
  for a in range(max(e)+1,D//2+1):
   if math.gcd(a,D)!=1 or any((-k*pow(h,-1,D))%D>D-k for h in (a,D-a) for k in e):continue
   blocks=2+min(sum(v%q==0 for v in e) for q in [p**next(i-1 for i in range(1,D+2) if D%p**i) for p in range(2,D+1) if D%p==0 and all(p%t for t in range(2,math.isqrt(p)+1))])
   z,v=solve(D,a,e,blocks);r=dict(D=D,a=a,ext=e,blocks=blocks,path=str(z),mixed=str(v),ref=ref,ratio=float(v/ref));
   if v<=ref:print('NEGATIVE',r,flush=True)
   if blocks>2:exceptions.append(r)
   else:rows.append((v/F(ref),r))
 t=min(rows,key=lambda x:x[0]);out.append(dict(label=label,ext=e,count=len(rows),minimum=t[1],exact_ratio=str(t[0])));print(out[-1],flush=True)
print(json.dumps(dict(families=out,rank_exceptions=exceptions),indent=2))

```

### finite_log.txt

SHA-256: `c01c7d9c07ceadd9c7dbe2e865c22eb263715c13af01d92568bc108e2c52d2bc`

```text
{'label': 'ABE', 'ext': [9], 'count': 35, 'minimum': {'D': 28, 'a': 11, 'ext': [9], 'blocks': 2, 'path': '1071398386232837719944094238281250000', 'mixed': '1071398386232837719944094238281250000', 'ref': 9971199765024156224149853570661360, 'ratio': 107.44929511802256}, 'exact_ratio': '1911300103883326887298583984375/17787925940174390295686195181'}
{'label': 'ABEF', 'ext': [2, 8], 'count': 50, 'minimum': {'D': 20, 'a': 9, 'ext': [2, 8], 'blocks': 2, 'path': '57364976057539550400', 'mixed': '57364976057539550400', 'ref': 1680259294825603440, 'ratio': 34.14054975574085}, 'exact_ratio': '1414323867296340/41426511213649'}
{'label': 'ABEF', 'ext': [3, 7], 'count': 52, 'minimum': {'D': 22, 'a': 9, 'ext': [3, 7], 'blocks': 2, 'path': '364112334747626445682020', 'mixed': '364112334747626445682020', 'ref': 10041998188637227857660, 'ratio': 36.25895244231658}, 'exact_ratio': '183895118559407295799/5071716256887488817'}
{'label': 'ABEF', 'ext': [4, 6], 'count': 80, 'minimum': {'D': 16, 'a': 7, 'ext': [4, 6], 'blocks': 2, 'path': '6008649271040/3', 'mixed': '6008649271040/3', 'ref': 118098000000, 'ratio': 16.959500502520505}, 'exact_ratio': '9388514486/553584375'}
{'label': 'ABEE', 'ext': [5, 5], 'count': 94, 'minimum': {'D': 15, 'a': 7, 'ext': [5, 5], 'blocks': 2, 'path': '28308060000', 'mixed': '28308060000', 'ref': 2159211600, 'ratio': 13.110368617878859}, 'exact_ratio': '7863350/599781'}
{'label': 'ABEEF', 'ext': [2, 2, 7], 'count': 59, 'minimum': {'D': 19, 'a': 8, 'ext': [2, 2, 7], 'blocks': 2, 'path': '3530121344329151520/7', 'mixed': '3530121344329151520/7', 'ref': 19730824105696704, 'ratio': 25.559147782594437}, 'exact_ratio': '204217953365/7990014186'}
{'label': 'ABEFG', 'ext': [2, 3, 6], 'count': 92, 'minimum': {'D': 16, 'a': 7, 'ext': [2, 3, 6], 'blocks': 2, 'path': '1124198895872', 'mixed': '1124198895872', 'ref': 118098000000, 'ratio': 9.519203507866349}, 'exact_ratio': '8782803874/922640625'}
{'label': 'ABEFG', 'ext': [2, 4, 5], 'count': 82, 'minimum': {'D': 15, 'a': 7, 'ext': [2, 4, 5], 'blocks': 2, 'path': '17765748000', 'mixed': '17765748000', 'ref': 2159211600, 'ratio': 8.22788651191018}, 'exact_ratio': '54230/6591'}
{'label': 'ABEEF', 'ext': [3, 3, 5], 'count': 86, 'minimum': {'D': 17, 'a': 8, 'ext': [3, 3, 5], 'blocks': 2, 'path': '54993916372230', 'mixed': '54993916372230', 'ref': 5281058721510, 'ratio': 10.413426411684688}, 'exact_ratio': '192212493/18458141'}
{'label': 'ABEFF', 'ext': [3, 4, 4], 'count': 124, 'minimum': {'D': 13, 'a': 6, 'ext': [3, 4, 4], 'blocks': 2, 'path': '13598585/2', 'mixed': '13598585/2', 'ref': 1547910, 'ratio': 4.392563198118753}, 'exact_ratio': '29887/6804'}
{'label': 'ABEEEF', 'ext': [2, 2, 2, 6], 'count': 92, 'minimum': {'D': 16, 'a': 7, 'ext': [2, 2, 2, 6], 'blocks': 2, 'path': '844087046400', 'mixed': '844087046400', 'ref': 118098000000, 'ratio': 7.147344124371285}, 'exact_ratio': '9769526/1366875'}
{'label': 'ABEEFG', 'ext': [2, 2, 3, 5], 'count': 83, 'minimum': {'D': 17, 'a': 8, 'ext': [2, 2, 3, 5], 'blocks': 2, 'path': '41285755399680', 'mixed': '41285755399680', 'ref': 5281058721510, 'ratio': 7.817704285604926}, 'exact_ratio': '144300288/18458141'}
{'label': 'ABEEFF', 'ext': [2, 2, 4, 4], 'count': 133, 'minimum': {'D': 12, 'a': 5, 'ext': [2, 2, 4, 4], 'blocks': 2, 'path': '139230', 'mixed': '139230', 'ref': 58800, 'ratio': 2.367857142857143}, 'exact_ratio': '663/280'}
{'label': 'ABEFFG', 'ext': [2, 3, 3, 4], 'count': 124, 'minimum': {'D': 13, 'a': 6, 'ext': [2, 3, 3, 4], 'blocks': 2, 'path': '20309575/3', 'mixed': '20309575/3', 'ref': 1547910, 'ratio': 4.3735477730186725}, 'exact_ratio': '312455/71442'}
{'label': 'ABEEEE', 'ext': [3, 3, 3, 3], 'count': 153, 'minimum': {'D': 12, 'a': 5, 'ext': [3, 3, 3, 3], 'blocks': 2, 'path': '138320', 'mixed': '138320', 'ref': 58800, 'ratio': 2.3523809523809525}, 'exact_ratio': '247/105'}
{'label': 'ABEEEEF', 'ext': [2, 2, 2, 2, 5], 'count': 94, 'minimum': {'D': 15, 'a': 7, 'ext': [2, 2, 2, 2, 5], 'blocks': 2, 'path': '9236304000', 'mixed': '9236304000', 'ref': 2159211600, 'ratio': 4.27762800088699}, 'exact_ratio': '366520/85683'}
{'label': 'ABEEEFG', 'ext': [2, 2, 2, 3, 4], 'count': 124, 'minimum': {'D': 16, 'a': 5, 'ext': [2, 2, 2, 3, 4], 'blocks': 2, 'path': '396561312000', 'mixed': '396561312000', 'ref': 118098000000, 'ratio': 3.3579003200731594}, 'exact_ratio': '917966/273375'}
{'label': 'ABEEFFF', 'ext': [2, 2, 3, 3, 3], 'count': 152, 'minimum': {'D': 14, 'a': 5, 'ext': [2, 2, 3, 3, 3], 'blocks': 2, 'path': '1437231250/9', 'mixed': '1437231250/9', 'ref': 60262356, 'ratio': 2.6499521709889855}, 'exact_ratio': '14665625/5534298'}
{'label': 'ABEEEEEF', 'ext': [2, 2, 2, 2, 2, 4], 'count': 130, 'minimum': {'D': 16, 'a': 5, 'ext': [2, 2, 2, 2, 2, 4], 'blocks': 2, 'path': '307676880000', 'mixed': '307676880000', 'ref': 118098000000, 'ratio': 2.605267489711934}, 'exact_ratio': '15827/6075'}
{'label': 'ABEEEEFF', 'ext': [2, 2, 2, 2, 3, 3], 'count': 150, 'minimum': {'D': 14, 'a': 5, 'ext': [2, 2, 2, 2, 3, 3], 'blocks': 2, 'path': '373680125/3', 'mixed': '373680125/3', 'ref': 60262356, 'ratio': 2.0669626933714085}, 'exact_ratio': '7626125/3689532'}
{'label': 'ABEEEEEEF', 'ext': [2, 2, 2, 2, 2, 2, 3], 'count': 149, 'minimum': {'D': 16, 'a': 5, 'ext': [2, 2, 2, 2, 2, 2, 3], 'blocks': 2, 'path': '212443560000', 'mixed': '212443560000', 'ref': 118098000000, 'ratio': 1.798875171467764}, 'exact_ratio': '65569/36450'}
{'label': 'ABEEEEEEEE', 'ext': [2, 2, 2, 2, 2, 2, 2, 2], 'count': 172, 'minimum': {'D': 16, 'a': 7, 'ext': [2, 2, 2, 2, 2, 2, 2, 2], 'blocks': 2, 'path': '171023400000', 'mixed': '171023400000', 'ref': 118098000000, 'ratio': 1.4481481481481482}, 'exact_ratio': '391/270'}
{
  "families": [
    {
      "label": "ABE",
      "ext": [
        9
      ],
      "count": 35,
      "minimum": {
        "D": 28,
        "a": 11,
        "ext": [
          9
        ],
        "blocks": 2,
        "path": "1071398386232837719944094238281250000",
        "mixed": "1071398386232837719944094238281250000",
        "ref": 9971199765024156224149853570661360,
        "ratio": 107.44929511802256
      },
      "exact_ratio": "1911300103883326887298583984375/17787925940174390295686195181"
    },
    {
      "label": "ABEF",
      "ext": [
        2,
        8
      ],
      "count": 50,
      "minimum": {
        "D": 20,
        "a": 9,
        "ext": [
          2,
          8
        ],
        "blocks": 2,
        "path": "57364976057539550400",
        "mixed": "57364976057539550400",
        "ref": 1680259294825603440,
        "ratio": 34.14054975574085
      },
      "exact_ratio": "1414323867296340/41426511213649"
    },
    {
      "label": "ABEF",
      "ext": [
        3,
        7
      ],
      "count": 52,
      "minimum": {
        "D": 22,
        "a": 9,
        "ext": [
          3,
          7
        ],
        "blocks": 2,
        "path": "364112334747626445682020",
        "mixed": "364112334747626445682020",
        "ref": 10041998188637227857660,
        "ratio": 36.25895244231658
      },
      "exact_ratio": "183895118559407295799/5071716256887488817"
    },
    {
      "label": "ABEF",
      "ext": [
        4,
        6
      ],
      "count": 80,
      "minimum": {
        "D": 16,
        "a": 7,
        "ext": [
          4,
          6
        ],
        "blocks": 2,
        "path": "6008649271040/3",
        "mixed": "6008649271040/3",
        "ref": 118098000000,
        "ratio": 16.959500502520505
      },
      "exact_ratio": "9388514486/553584375"
    },
    {
      "label": "ABEE",
      "ext": [
        5,
        5
      ],
      "count": 94,
      "minimum": {
        "D": 15,
        "a": 7,
        "ext": [
          5,
          5
        ],
        "blocks": 2,
        "path": "28308060000",
        "mixed": "28308060000",
        "ref": 2159211600,
        "ratio": 13.110368617878859
      },
      "exact_ratio": "7863350/599781"
    },
    {
      "label": "ABEEF",
      "ext": [
        2,
        2,
        7
      ],
      "count": 59,
      "minimum": {
        "D": 19,
        "a": 8,
        "ext": [
          2,
          2,
          7
        ],
        "blocks": 2,
        "path": "3530121344329151520/7",
        "mixed": "3530121344329151520/7",
        "ref": 19730824105696704,
        "ratio": 25.559147782594437
      },
      "exact_ratio": "204217953365/7990014186"
    },
    {
      "label": "ABEFG",
      "ext": [
        2,
        3,
        6
      ],
      "count": 92,
      "minimum": {
        "D": 16,
        "a": 7,
        "ext": [
          2,
          3,
          6
        ],
        "blocks": 2,
        "path": "1124198895872",
        "mixed": "1124198895872",
        "ref": 118098000000,
        "ratio": 9.519203507866349
      },
      "exact_ratio": "8782803874/922640625"
    },
    {
      "label": "ABEFG",
      "ext": [
        2,
        4,
        5
      ],
      "count": 82,
      "minimum": {
        "D": 15,
        "a": 7,
        "ext": [
          2,
          4,
          5
        ],
        "blocks": 2,
        "path": "17765748000",
        "mixed": "17765748000",
        "ref": 2159211600,
        "ratio": 8.22788651191018
      },
      "exact_ratio": "54230/6591"
    },
    {
      "label": "ABEEF",
      "ext": [
        3,
        3,
        5
      ],
      "count": 86,
      "minimum": {
        "D": 17,
        "a": 8,
        "ext": [
          3,
          3,
          5
        ],
        "blocks": 2,
        "path": "54993916372230",
        "mixed": "54993916372230",
        "ref": 5281058721510,
        "ratio": 10.413426411684688
      },
      "exact_ratio": "192212493/18458141"
    },
    {
      "label": "ABEFF",
      "ext": [
        3,
        4,
        4
      ],
      "count": 124,
      "minimum": {
        "D": 13,
        "a": 6,
        "ext": [
          3,
          4,
          4
        ],
        "blocks": 2,
        "path": "13598585/2",
        "mixed": "13598585/2",
        "ref": 1547910,
        "ratio": 4.392563198118753
      },
      "exact_ratio": "29887/6804"
    },
    {
      "label": "ABEEEF",
      "ext": [
        2,
        2,
        2,
        6
      ],
      "count": 92,
      "minimum": {
        "D": 16,
        "a": 7,
        "ext": [
          2,
          2,
          2,
          6
        ],
        "blocks": 2,
        "path": "844087046400",
        "mixed": "844087046400",
        "ref": 118098000000,
        "ratio": 7.147344124371285
      },
      "exact_ratio": "9769526/1366875"
    },
    {
      "label": "ABEEFG",
      "ext": [
        2,
        2,
        3,
        5
      ],
      "count": 83,
      "minimum": {
        "D": 17,
        "a": 8,
        "ext": [
          2,
          2,
          3,
          5
        ],
        "blocks": 2,
        "path": "41285755399680",
        "mixed": "41285755399680",
        "ref": 5281058721510,
        "ratio": 7.817704285604926
      },
      "exact_ratio": "144300288/18458141"
    },
    {
      "label": "ABEEFF",
      "ext": [
        2,
        2,
        4,
        4
      ],
      "count": 133,
      "minimum": {
        "D": 12,
        "a": 5,
        "ext": [
          2,
          2,
          4,
          4
        ],
        "blocks": 2,
        "path": "139230",
        "mixed": "139230",
        "ref": 58800,
        "ratio": 2.367857142857143
      },
      "exact_ratio": "663/280"
    },
    {
      "label": "ABEFFG",
      "ext": [
        2,
        3,
        3,
        4
      ],
      "count": 124,
      "minimum": {
        "D": 13,
        "a": 6,
        "ext": [
          2,
          3,
          3,
          4
        ],
        "blocks": 2,
        "path": "20309575/3",
        "mixed": "20309575/3",
        "ref": 1547910,
        "ratio": 4.3735477730186725
      },
      "exact_ratio": "312455/71442"
    },
    {
      "label": "ABEEEE",
      "ext": [
        3,
        3,
        3,
        3
      ],
      "count": 153,
      "minimum": {
        "D": 12,
        "a": 5,
        "ext": [
          3,
          3,
          3,
          3
        ],
        "blocks": 2,
        "path": "138320",
        "mixed": "138320",
        "ref": 58800,
        "ratio": 2.3523809523809525
      },
      "exact_ratio": "247/105"
    },
    {
      "label": "ABEEEEF",
      "ext": [
        2,
        2,
        2,
        2,
        5
      ],
      "count": 94,
      "minimum": {
        "D": 15,
        "a": 7,
        "ext": [
          2,
          2,
          2,
          2,
          5
        ],
        "blocks": 2,
        "path": "9236304000",
        "mixed": "9236304000",
        "ref": 2159211600,
        "ratio": 4.27762800088699
      },
      "exact_ratio": "366520/85683"
    },
    {
      "label": "ABEEEFG",
      "ext": [
        2,
        2,
        2,
        3,
        4
      ],
      "count": 124,
      "minimum": {
        "D": 16,
        "a": 5,
        "ext": [
          2,
          2,
          2,
          3,
          4
        ],
        "blocks": 2,
        "path": "396561312000",
        "mixed": "396561312000",
        "ref": 118098000000,
        "ratio": 3.3579003200731594
      },
      "exact_ratio": "917966/273375"
    },
    {
      "label": "ABEEFFF",
      "ext": [
        2,
        2,
        3,
        3,
        3
      ],
      "count": 152,
      "minimum": {
        "D": 14,
        "a": 5,
        "ext": [
          2,
          2,
          3,
          3,
          3
        ],
        "blocks": 2,
        "path": "1437231250/9",
        "mixed": "1437231250/9",
        "ref": 60262356,
        "ratio": 2.6499521709889855
      },
      "exact_ratio": "14665625/5534298"
    },
    {
      "label": "ABEEEEEF",
      "ext": [
        2,
        2,
        2,
        2,
        2,
        4
      ],
      "count": 130,
      "minimum": {
        "D": 16,
        "a": 5,
        "ext": [
          2,
          2,
          2,
          2,
          2,
          4
        ],
        "blocks": 2,
        "path": "307676880000",
        "mixed": "307676880000",
        "ref": 118098000000,
        "ratio": 2.605267489711934
      },
      "exact_ratio": "15827/6075"
    },
    {
      "label": "ABEEEEFF",
      "ext": [
        2,
        2,
        2,
        2,
        3,
        3
      ],
      "count": 150,
      "minimum": {
        "D": 14,
        "a": 5,
        "ext": [
          2,
          2,
          2,
          2,
          3,
          3
        ],
        "blocks": 2,
        "path": "373680125/3",
        "mixed": "373680125/3",
        "ref": 60262356,
        "ratio": 2.0669626933714085
      },
      "exact_ratio": "7626125/3689532"
    },
    {
      "label": "ABEEEEEEF",
      "ext": [
        2,
        2,
        2,
        2,
        2,
        2,
        3
      ],
      "count": 149,
      "minimum": {
        "D": 16,
        "a": 5,
        "ext": [
          2,
          2,
          2,
          2,
          2,
          2,
          3
        ],
        "blocks": 2,
        "path": "212443560000",
        "mixed": "212443560000",
        "ref": 118098000000,
        "ratio": 1.798875171467764
      },
      "exact_ratio": "65569/36450"
    },
    {
      "label": "ABEEEEEEEE",
      "ext": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "count": 172,
      "minimum": {
        "D": 16,
        "a": 7,
        "ext": [
          2,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ],
        "blocks": 2,
        "path": "171023400000",
        "mixed": "171023400000",
        "ref": 118098000000,
        "ratio": 1.4481481481481482
      },
      "exact_ratio": "391/270"
    }
  ],
  "rank_exceptions": [
    {
      "D": 21,
      "a": 8,
      "ext": [
        3,
        7
      ],
      "blocks": 3,
      "path": "2212535905002936263520",
      "mixed": "2212535905002936263520",
      "ref": 99142456054687500000,
      "ratio": 22.316734858600736
    },
    {
      "D": 21,
      "a": 10,
      "ext": [
        3,
        7
      ],
      "blocks": 3,
      "path": "1838952233094710924190",
      "mixed": "1838952233094710924190",
      "ref": 99142456054687500000,
      "ratio": 18.548584595083415
    },
    {
      "D": 20,
      "a": 7,
      "ext": [
        2,
        4,
        5
      ],
      "blocks": 3,
      "path": "12646917249131880000",
      "mixed": "12646917249131880000",
      "ref": 1680259294825603440,
      "ratio": 7.52676523681693
    },
    {
      "D": 20,
      "a": 9,
      "ext": [
        2,
        4,
        5
      ],
      "blocks": 3,
      "path": "11880320485289256000",
      "mixed": "11880320485289256000",
      "ref": 1680259294825603440,
      "ratio": 7.0705280559226615
    },
    {
      "D": 15,
      "a": 7,
      "ext": [
        3,
        3,
        5
      ],
      "blocks": 3,
      "path": "8179380000",
      "mixed": "8179380000",
      "ref": 2159211600,
      "ratio": 3.788132668423975
    },
    {
      "D": 12,
      "a": 5,
      "ext": [
        3,
        4,
        4
      ],
      "blocks": 3,
      "path": "127296",
      "mixed": "127296",
      "ref": 58800,
      "ratio": 2.1648979591836737
    },
    {
      "D": 15,
      "a": 7,
      "ext": [
        2,
        2,
        3,
        5
      ],
      "blocks": 3,
      "path": "6361740000",
      "mixed": "6361740000",
      "ref": 2159211600,
      "ratio": 2.946325408774203
    },
    {
      "D": 30,
      "a": 7,
      "ext": [
        2,
        2,
        3,
        5
      ],
      "blocks": 3,
      "path": "1166005400939721841235005607008220847000",
      "mixed": "1166005400939721841235005607008220847000",
      "ref": 119539224522654715055373237165749488500,
      "ratio": 9.754165677381854
    },
    {
      "D": 30,
      "a": 11,
      "ext": [
        2,
        2,
        3,
        5
      ],
      "blocks": 3,
      "path": "1283543514104755545750925504113143949000",
      "mixed": "1283543514104755545750925504113143949000",
      "ref": 119539224522654715055373237165749488500,
      "ratio": 10.737425470427928
    },
    {
      "D": 30,
      "a": 13,
      "ext": [
        2,
        2,
        3,
        5
      ],
      "blocks": 3,
      "path": "1503806639618986920576558553668167997000",
      "mixed": "1503806639618986920576558553668167997000",
      "ref": 119539224522654715055373237165749488500,
      "ratio": 12.58002672866587
    },
    {
      "D": 12,
      "a": 5,
      "ext": [
        2,
        3,
        3,
        4
      ],
      "blocks": 3,
      "path": "74256",
      "mixed": "74256",
      "ref": 58800,
      "ratio": 1.262857142857143
    }
  ]
}

```

### finite_replay.py

SHA-256: `7b740b425e45e97fb730db854aebe32be2588622f363db0e603a553b2279cb1f`

```python
import math,itertools,functools,json,sys
from fractions import Fraction as F
from pathlib import Path

def solve(D,a,e,blocks):
 h=[a,D-a,*e]+[1]*(D-8-len(e));V=sorted(set(h));cnt=tuple(h.count(v) for v in V);n=len(V);scale=math.prod(e)
 def c(i,k):return 2*D-k if i in e else D+(-k*pow(i,-1,D))%D
 C={(i,k):c(V[i],V[k]) for i in range(n) for k in range(n) if i!=k or cnt[i]>1};L=[D*v//math.gcd(D,v) if v in e else D for v in V]
 def sub(q,i):return q[:i]+(q[i]-1,)+q[i+1:]
 @functools.lru_cache(None)
 def chain(q,last):
  if sum(q)==1:return 1
  z=sub(q,last);return min(chain(z,i)*C[i,last] for i in range(n) if z[i])
 @functools.lru_cache(None)
 def one(q):return min(chain(q,i)*L[i] for i in range(n) if q[i]) if any(q) else 1
 @functools.lru_cache(None)
 def split(q,b):
  if b==1 or not any(q):return one(q)
  return min(one(t)*split(tuple(x-y for x,y in zip(q,t)),b-1) for t in itertools.product(*(range(v+1) for v in q)))
 weak=[V.index(k) for k in e];opts={}
 for m in range(2,len(weak)+1):
  for q in set(itertools.permutations(weak,m)):
   use=tuple(q.count(i) for i in range(n));v=math.prod(C[i,k] for i,k in zip(q,q[1:]+q[:1]))+(-1)**(m-1)*math.prod(V[i] for i in q);opts[use]=min(opts.get(use,v),v)
 @functools.lru_cache(None)
 def mix(q,b):
  if not any(q):return 1
  if not b:return None
  Z=[split(q,b)]
  for use,v in opts.items():
   if all(x>=y for x,y in zip(q,use)):
    t=mix(tuple(x-y for x,y in zip(q,use)),b-1)
    if t is not None:Z.append(v*t)
  return min(Z)
 return F(split(cnt,blocks),scale),F(mix(cnt,blocks),scale)

if __name__=='__main__':
 s=Path('math-radio-eight-slack-generic/finite_log.txt').read_text()
 B=json.loads(s[s.index('{\n'):]);A=[x['minimum'] for x in B['families']]+B['rank_exceptions']
 out=[]
 for r in A:
  D,a,e,b=r['D'],r['a'],r['ext'],r['blocks'];d=D-8;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d)%d))*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1);z,v=solve(D,a,e,b)
  assert z==F(r['path']) and v==F(r['mixed'])
  out.append(dict(D=D,a=a,ext=e,blocks=b,path=str(z),mixed=str(v),ref=ref,ratio=str(v/ref)));print(out[-1],flush=True)
 print(json.dumps(out,indent=2))

```

### finite_replay_log.txt

SHA-256: `7105707c6d1a6555c9b89ba5e177308148f9b08c99f39289f16afa355a0ae00b`

```text
{'D': 28, 'a': 11, 'ext': [9], 'blocks': 2, 'path': '1071398386232837719944094238281250000', 'mixed': '1071398386232837719944094238281250000', 'ref': 9971199765024156224149853570661360, 'ratio': '1911300103883326887298583984375/17787925940174390295686195181'}
{'D': 20, 'a': 9, 'ext': [2, 8], 'blocks': 2, 'path': '57364976057539550400', 'mixed': '57364976057539550400', 'ref': 1680259294825603440, 'ratio': '1414323867296340/41426511213649'}
{'D': 22, 'a': 9, 'ext': [3, 7], 'blocks': 2, 'path': '364112334747626445682020', 'mixed': '364112334747626445682020', 'ref': 10041998188637227857660, 'ratio': '183895118559407295799/5071716256887488817'}
{'D': 16, 'a': 7, 'ext': [4, 6], 'blocks': 2, 'path': '6008649271040/3', 'mixed': '6008649271040/3', 'ref': 118098000000, 'ratio': '9388514486/553584375'}
{'D': 15, 'a': 7, 'ext': [5, 5], 'blocks': 2, 'path': '28308060000', 'mixed': '28308060000', 'ref': 2159211600, 'ratio': '7863350/599781'}
{'D': 19, 'a': 8, 'ext': [2, 2, 7], 'blocks': 2, 'path': '3530121344329151520/7', 'mixed': '3530121344329151520/7', 'ref': 19730824105696704, 'ratio': '204217953365/7990014186'}
{'D': 16, 'a': 7, 'ext': [2, 3, 6], 'blocks': 2, 'path': '1124198895872', 'mixed': '1124198895872', 'ref': 118098000000, 'ratio': '8782803874/922640625'}
{'D': 15, 'a': 7, 'ext': [2, 4, 5], 'blocks': 2, 'path': '17765748000', 'mixed': '17765748000', 'ref': 2159211600, 'ratio': '54230/6591'}
{'D': 17, 'a': 8, 'ext': [3, 3, 5], 'blocks': 2, 'path': '54993916372230', 'mixed': '54993916372230', 'ref': 5281058721510, 'ratio': '192212493/18458141'}
{'D': 13, 'a': 6, 'ext': [3, 4, 4], 'blocks': 2, 'path': '13598585/2', 'mixed': '13598585/2', 'ref': 1547910, 'ratio': '29887/6804'}
{'D': 16, 'a': 7, 'ext': [2, 2, 2, 6], 'blocks': 2, 'path': '844087046400', 'mixed': '844087046400', 'ref': 118098000000, 'ratio': '9769526/1366875'}
{'D': 17, 'a': 8, 'ext': [2, 2, 3, 5], 'blocks': 2, 'path': '41285755399680', 'mixed': '41285755399680', 'ref': 5281058721510, 'ratio': '144300288/18458141'}
{'D': 12, 'a': 5, 'ext': [2, 2, 4, 4], 'blocks': 2, 'path': '139230', 'mixed': '139230', 'ref': 58800, 'ratio': '663/280'}
{'D': 13, 'a': 6, 'ext': [2, 3, 3, 4], 'blocks': 2, 'path': '20309575/3', 'mixed': '20309575/3', 'ref': 1547910, 'ratio': '312455/71442'}
{'D': 12, 'a': 5, 'ext': [3, 3, 3, 3], 'blocks': 2, 'path': '138320', 'mixed': '138320', 'ref': 58800, 'ratio': '247/105'}
{'D': 15, 'a': 7, 'ext': [2, 2, 2, 2, 5], 'blocks': 2, 'path': '9236304000', 'mixed': '9236304000', 'ref': 2159211600, 'ratio': '366520/85683'}
{'D': 16, 'a': 5, 'ext': [2, 2, 2, 3, 4], 'blocks': 2, 'path': '396561312000', 'mixed': '396561312000', 'ref': 118098000000, 'ratio': '917966/273375'}
{'D': 14, 'a': 5, 'ext': [2, 2, 3, 3, 3], 'blocks': 2, 'path': '1437231250/9', 'mixed': '1437231250/9', 'ref': 60262356, 'ratio': '14665625/5534298'}
{'D': 16, 'a': 5, 'ext': [2, 2, 2, 2, 2, 4], 'blocks': 2, 'path': '307676880000', 'mixed': '307676880000', 'ref': 118098000000, 'ratio': '15827/6075'}
{'D': 14, 'a': 5, 'ext': [2, 2, 2, 2, 3, 3], 'blocks': 2, 'path': '373680125/3', 'mixed': '373680125/3', 'ref': 60262356, 'ratio': '7626125/3689532'}
{'D': 16, 'a': 5, 'ext': [2, 2, 2, 2, 2, 2, 3], 'blocks': 2, 'path': '212443560000', 'mixed': '212443560000', 'ref': 118098000000, 'ratio': '65569/36450'}
{'D': 16, 'a': 7, 'ext': [2, 2, 2, 2, 2, 2, 2, 2], 'blocks': 2, 'path': '171023400000', 'mixed': '171023400000', 'ref': 118098000000, 'ratio': '391/270'}
{'D': 21, 'a': 8, 'ext': [3, 7], 'blocks': 3, 'path': '2212535905002936263520', 'mixed': '2212535905002936263520', 'ref': 99142456054687500000, 'ratio': '5533553183780853/247955322265625'}
{'D': 21, 'a': 10, 'ext': [3, 7], 'blocks': 3, 'path': '1838952233094710924190', 'mixed': '1838952233094710924190', 'ref': 99142456054687500000, 'ratio': '96229839513067029/5187988281250000'}
{'D': 20, 'a': 7, 'ext': [2, 4, 5], 'blocks': 3, 'path': '12646917249131880000', 'mixed': '12646917249131880000', 'ref': 1680259294825603440, 'ratio': '13556853238500/1801152661463'}
{'D': 20, 'a': 9, 'ext': [2, 4, 5], 'blocks': 3, 'path': '11880320485289256000', 'mixed': '11880320485289256000', 'ref': 1680259294825603440, 'ratio': '292907309795100/41426511213649'}
{'D': 15, 'a': 7, 'ext': [3, 3, 5], 'blocks': 3, 'path': '8179380000', 'mixed': '8179380000', 'ref': 2159211600, 'ratio': '757350/199927'}
{'D': 12, 'a': 5, 'ext': [3, 4, 4], 'blocks': 3, 'path': '127296', 'mixed': '127296', 'ref': 58800, 'ratio': '2652/1225'}
{'D': 15, 'a': 7, 'ext': [2, 2, 3, 5], 'blocks': 3, 'path': '6361740000', 'mixed': '6361740000', 'ref': 2159211600, 'ratio': '84150/28561'}
{'D': 30, 'a': 7, 'ext': [2, 2, 3, 5], 'blocks': 3, 'path': '1166005400939721841235005607008220847000', 'mixed': '1166005400939721841235005607008220847000', 'ref': 119539224522654715055373237165749488500, 'ratio': '2436792896425750974367827809839542/249820740904189582142890777775861'}
{'D': 30, 'a': 11, 'ext': [2, 2, 3, 5], 'blocks': 3, 'path': '1283543514104755545750925504113143949000', 'mixed': '1283543514104755545750925504113143949000', 'ref': 119539224522654715055373237165749488500, 'ratio': '2682431586425821412227639507028514/249820740904189582142890777775861'}
{'D': 30, 'a': 13, 'ext': [2, 2, 3, 5], 'blocks': 3, 'path': '1503806639618986920576558553668167997000', 'mixed': '1503806639618986920576558553668167997000', 'ref': 119539224522654715055373237165749488500, 'ratio': '73087246463949207580693472997894/5809784672190455398671878552927'}
{'D': 12, 'a': 5, 'ext': [2, 3, 3, 4], 'blocks': 3, 'path': '74256', 'mixed': '74256', 'ref': 58800, 'ratio': '221/175'}
[
  {
    "D": 28,
    "a": 11,
    "ext": [
      9
    ],
    "blocks": 2,
    "path": "1071398386232837719944094238281250000",
    "mixed": "1071398386232837719944094238281250000",
    "ref": 9971199765024156224149853570661360,
    "ratio": "1911300103883326887298583984375/17787925940174390295686195181"
  },
  {
    "D": 20,
    "a": 9,
    "ext": [
      2,
      8
    ],
    "blocks": 2,
    "path": "57364976057539550400",
    "mixed": "57364976057539550400",
    "ref": 1680259294825603440,
    "ratio": "1414323867296340/41426511213649"
  },
  {
    "D": 22,
    "a": 9,
    "ext": [
      3,
      7
    ],
    "blocks": 2,
    "path": "364112334747626445682020",
    "mixed": "364112334747626445682020",
    "ref": 10041998188637227857660,
    "ratio": "183895118559407295799/5071716256887488817"
  },
  {
    "D": 16,
    "a": 7,
    "ext": [
      4,
      6
    ],
    "blocks": 2,
    "path": "6008649271040/3",
    "mixed": "6008649271040/3",
    "ref": 118098000000,
    "ratio": "9388514486/553584375"
  },
  {
    "D": 15,
    "a": 7,
    "ext": [
      5,
      5
    ],
    "blocks": 2,
    "path": "28308060000",
    "mixed": "28308060000",
    "ref": 2159211600,
    "ratio": "7863350/599781"
  },
  {
    "D": 19,
    "a": 8,
    "ext": [
      2,
      2,
      7
    ],
    "blocks": 2,
    "path": "3530121344329151520/7",
    "mixed": "3530121344329151520/7",
    "ref": 19730824105696704,
    "ratio": "204217953365/7990014186"
  },
  {
    "D": 16,
    "a": 7,
    "ext": [
      2,
      3,
      6
    ],
    "blocks": 2,
    "path": "1124198895872",
    "mixed": "1124198895872",
    "ref": 118098000000,
    "ratio": "8782803874/922640625"
  },
  {
    "D": 15,
    "a": 7,
    "ext": [
      2,
      4,
      5
    ],
    "blocks": 2,
    "path": "17765748000",
    "mixed": "17765748000",
    "ref": 2159211600,
    "ratio": "54230/6591"
  },
  {
    "D": 17,
    "a": 8,
    "ext": [
      3,
      3,
      5
    ],
    "blocks": 2,
    "path": "54993916372230",
    "mixed": "54993916372230",
    "ref": 5281058721510,
    "ratio": "192212493/18458141"
  },
  {
    "D": 13,
    "a": 6,
    "ext": [
      3,
      4,
      4
    ],
    "blocks": 2,
    "path": "13598585/2",
    "mixed": "13598585/2",
    "ref": 1547910,
    "ratio": "29887/6804"
  },
  {
    "D": 16,
    "a": 7,
    "ext": [
      2,
      2,
      2,
      6
    ],
    "blocks": 2,
    "path": "844087046400",
    "mixed": "844087046400",
    "ref": 118098000000,
    "ratio": "9769526/1366875"
  },
  {
    "D": 17,
    "a": 8,
    "ext": [
      2,
      2,
      3,
      5
    ],
    "blocks": 2,
    "path": "41285755399680",
    "mixed": "41285755399680",
    "ref": 5281058721510,
    "ratio": "144300288/18458141"
  },
  {
    "D": 12,
    "a": 5,
    "ext": [
      2,
      2,
      4,
      4
    ],
    "blocks": 2,
    "path": "139230",
    "mixed": "139230",
    "ref": 58800,
    "ratio": "663/280"
  },
  {
    "D": 13,
    "a": 6,
    "ext": [
      2,
      3,
      3,
      4
    ],
    "blocks": 2,
    "path": "20309575/3",
    "mixed": "20309575/3",
    "ref": 1547910,
    "ratio": "312455/71442"
  },
  {
    "D": 12,
    "a": 5,
    "ext": [
      3,
      3,
      3,
      3
    ],
    "blocks": 2,
    "path": "138320",
    "mixed": "138320",
    "ref": 58800,
    "ratio": "247/105"
  },
  {
    "D": 15,
    "a": 7,
    "ext": [
      2,
      2,
      2,
      2,
      5
    ],
    "blocks": 2,
    "path": "9236304000",
    "mixed": "9236304000",
    "ref": 2159211600,
    "ratio": "366520/85683"
  },
  {
    "D": 16,
    "a": 5,
    "ext": [
      2,
      2,
      2,
      3,
      4
    ],
    "blocks": 2,
    "path": "396561312000",
    "mixed": "396561312000",
    "ref": 118098000000,
    "ratio": "917966/273375"
  },
  {
    "D": 14,
    "a": 5,
    "ext": [
      2,
      2,
      3,
      3,
      3
    ],
    "blocks": 2,
    "path": "1437231250/9",
    "mixed": "1437231250/9",
    "ref": 60262356,
    "ratio": "14665625/5534298"
  },
  {
    "D": 16,
    "a": 5,
    "ext": [
      2,
      2,
      2,
      2,
      2,
      4
    ],
    "blocks": 2,
    "path": "307676880000",
    "mixed": "307676880000",
    "ref": 118098000000,
    "ratio": "15827/6075"
  },
  {
    "D": 14,
    "a": 5,
    "ext": [
      2,
      2,
      2,
      2,
      3,
      3
    ],
    "blocks": 2,
    "path": "373680125/3",
    "mixed": "373680125/3",
    "ref": 60262356,
    "ratio": "7626125/3689532"
  },
  {
    "D": 16,
    "a": 5,
    "ext": [
      2,
      2,
      2,
      2,
      2,
      2,
      3
    ],
    "blocks": 2,
    "path": "212443560000",
    "mixed": "212443560000",
    "ref": 118098000000,
    "ratio": "65569/36450"
  },
  {
    "D": 16,
    "a": 7,
    "ext": [
      2,
      2,
      2,
      2,
      2,
      2,
      2,
      2
    ],
    "blocks": 2,
    "path": "171023400000",
    "mixed": "171023400000",
    "ref": 118098000000,
    "ratio": "391/270"
  },
  {
    "D": 21,
    "a": 8,
    "ext": [
      3,
      7
    ],
    "blocks": 3,
    "path": "2212535905002936263520",
    "mixed": "2212535905002936263520",
    "ref": 99142456054687500000,
    "ratio": "5533553183780853/247955322265625"
  },
  {
    "D": 21,
    "a": 10,
    "ext": [
      3,
      7
    ],
    "blocks": 3,
    "path": "1838952233094710924190",
    "mixed": "1838952233094710924190",
    "ref": 99142456054687500000,
    "ratio": "96229839513067029/5187988281250000"
  },
  {
    "D": 20,
    "a": 7,
    "ext": [
      2,
      4,
      5
    ],
    "blocks": 3,
    "path": "12646917249131880000",
    "mixed": "12646917249131880000",
    "ref": 1680259294825603440,
    "ratio": "13556853238500/1801152661463"
  },
  {
    "D": 20,
    "a": 9,
    "ext": [
      2,
      4,
      5
    ],
    "blocks": 3,
    "path": "11880320485289256000",
    "mixed": "11880320485289256000",
    "ref": 1680259294825603440,
    "ratio": "292907309795100/41426511213649"
  },
  {
    "D": 15,
    "a": 7,
    "ext": [
      3,
      3,
      5
    ],
    "blocks": 3,
    "path": "8179380000",
    "mixed": "8179380000",
    "ref": 2159211600,
    "ratio": "757350/199927"
  },
  {
    "D": 12,
    "a": 5,
    "ext": [
      3,
      4,
      4
    ],
    "blocks": 3,
    "path": "127296",
    "mixed": "127296",
    "ref": 58800,
    "ratio": "2652/1225"
  },
  {
    "D": 15,
    "a": 7,
    "ext": [
      2,
      2,
      3,
      5
    ],
    "blocks": 3,
    "path": "6361740000",
    "mixed": "6361740000",
    "ref": 2159211600,
    "ratio": "84150/28561"
  },
  {
    "D": 30,
    "a": 7,
    "ext": [
      2,
      2,
      3,
      5
    ],
    "blocks": 3,
    "path": "1166005400939721841235005607008220847000",
    "mixed": "1166005400939721841235005607008220847000",
    "ref": 119539224522654715055373237165749488500,
    "ratio": "2436792896425750974367827809839542/249820740904189582142890777775861"
  },
  {
    "D": 30,
    "a": 11,
    "ext": [
      2,
      2,
      3,
      5
    ],
    "blocks": 3,
    "path": "1283543514104755545750925504113143949000",
    "mixed": "1283543514104755545750925504113143949000",
    "ref": 119539224522654715055373237165749488500,
    "ratio": "2682431586425821412227639507028514/249820740904189582142890777775861"
  },
  {
    "D": 30,
    "a": 13,
    "ext": [
      2,
      2,
      3,
      5
    ],
    "blocks": 3,
    "path": "1503806639618986920576558553668167997000",
    "mixed": "1503806639618986920576558553668167997000",
    "ref": 119539224522654715055373237165749488500,
    "ratio": "73087246463949207580693472997894/5809784672190455398671878552927"
  },
  {
    "D": 12,
    "a": 5,
    "ext": [
      2,
      3,
      3,
      4
    ],
    "blocks": 3,
    "path": "74256",
    "mixed": "74256",
    "ref": 58800,
    "ratio": "221/175"
  }
]

```

## Next falsifiable question

Can all large-D generic inverse-failure slack-eight modes be paid by one explicit positive class choice, with finite residual graph checks for exceptions, without relying on the much larger universal k≥57 theorem?

Evidence required: exact residue-mode inequalities, normalized corner minima and finite independent profile replay, recording every unmatched branch. Next action: reuse the exact mod-class formula with l=ceil(m/r) or l=m, check every extra pattern and p,t mode.
