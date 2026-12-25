# Complete large-role structural reduction at the sharp boundary D=4k−1

**Group 13 research grid — exact arithmetic theorem.** Under the same carry hypotheses as sharp-two-large-unique-at-boundary.md (k≥8,D=4k−1,s=D−k+2,0≤q≤k, total excess D+q−2, full interior carry cover), either there is exactly one large role B>D/2 and it is a unit, or the profile is exactly (3k−1,2k,1,…,1),q=k. The latter has a separate weighted obstruction; this theorem does not classify or exclude every unique-large unit profile.

## Proof for a unique large B

Time1 requires a large role, and the previous uniqueness theorem handles two or more. Assume exactly one. Carry count gives G=Σ(gcd(h_i,D)−1)≤q. If p divides gcd(B,D), p prime, then p≤q+1≤k+1. D odd excludes p2.

**p≥5:** As in universal-unit-obstruction.md, B≥D/2+p/2, select at most p−1 other covering roles at jD/p. Each covers strictly fewer than ph/D of these times, so combined sum>(p−1)D/p. Total excess then exceeds D(1/2+(p−1)/p)−p/2. This exceeds D+k−2 because
     
D(1/2−1/p)−p/2−k+2
≥ k+2−p/2−4k/p−1/2.
     
Concavity in p yields endpoint minimum at 5,k+1. At p5 right side k/5−1>0; at p=k+1 it is k/2+1−4k/(k+1)>k/2−3>0. Contradiction.

**p3:** B divisible3 contributes neither D/3 nor 2D/3, hence choose two distinct small roles A,C>D/3 in complementary residue classes modulo3, each covering one of those times. Write B/D=1/2+y,A/D=1/3+x,C/D=1/3+z, all deviations positive, remaining excess R=D+q+1−B−A−C. Then
     
y+x+z+R/D ≤1/12+5/(4D).
     
For D≥105 this is at most 2/21. If y≤1/14, time6 fails on all three (residues 6y,6x,6z; x,z<2/21), and all other h/D≤1/12+9/(4D)≤1/12+9/420<1/7. If y>1/14, time9 fails on all three (residue of B 9y−1/2≤5/14<1/2−y, other residues 9x,9z<3/14), and remaining h/D≤1/42+1/D<1/10. These are legal missed times.

Finite D<105 divisible3 with D=4k−1,k≥8 are exactly 39,51,63,75,87,99. Enumerate B multiple of3 >D/2, pair A,C in (D/3,D/2] with complementary residues, remaining excess worst q=k. Exactly seven triples survive this necessary budget check. Each misses time4 even allowing every smaller individual h≤R+1 simultaneously. Independent floor-crossing enumeration over all possible small A,C, requiring both special times covered directly, reproduces exactly seven triples and missing times. Thus p3 excluded. The unique large role is unit.

The preceding two-large uniqueness theorem now exhausts both branches. The finite controls additionally tested 26,281 prime inequalities and 1,303,659 large p3 triples through k512. Complete source and receipt follow. This does not infer matrix realizability of arbitrary arithmetic profiles or any weighted cutoff for their unique-large branch.

### sharp_boundary_unit_replay.py
SHA-256: `b353672c9b87f91c0076789f404e1211fd8b07573a796b875040b06d2f00a76d`

```python
from fractions import Fraction as F
from collections import Counter
from math import isqrt
import json
S=Counter();small=[];ind=[]
def carry(h,t,D):return t*h%D>D-h
def alt(h,t,D):return (t+1)*h//D>t*h//D and (t+1)*h%D!=0
for k in range(8,513):
 D=4*k-1
 for p in range(5,k+2):
  if any(p%j==0 for j in range(2,isqrt(p)+1)):continue
  assert D*(F(1,2)-F(1,p))-F(p,2)-k+2>0
  S['prime']+=1
 if D%3:continue
 for B in range(3*(D//6+1),min(D-1,D+k+1-2*(D//3+1))+1,3):
  for A in range(D//3+1,D//2+1):
   for C in range(A,min(D//2,D+k+1-B-A)+1):
    if A%3+C%3!=3:continue
    R=D+k+1-B-A-C
    if D<105:
     t=next(t for t in range(1,D-1) if not any(carry(h,t,D) for h in (B,A,C,*range(1,R+2))))
     small.append([k,D,B,A,C,R,t])
    else:
     t=6 if 7*(2*B-D)<=D else 9
     assert all(not carry(h,t,D) for h in (B,A,C)) and (t+1)*(R+1)<=D
     S['large_p3']+=1
for k in range(8,27):
 D=4*k-1
 if D%3:continue
 for B in range(D//2+1,D):
  if B%3:continue
  for A in range(1,D//2+1):
   for C in range(A,D//2+1):
    R=D+k+1-B-A-C
    if R<0:continue
    if not all(alt(A,t,D) or alt(C,t,D) for t in (D//3,2*D//3)):continue
    t=next(t for t in range(1,D-1) if all(not alt(h,t,D) for h in (B,A,C,*range(1,R+2))))
    ind.append([k,D,B,A,C,R,t])
assert small==ind and len(small)==7
print(json.dumps(dict(checks=dict(S),small=small,independent=ind),indent=2))
```

### sharp_boundary_unit_replay_log.json
SHA-256: `c249204b50eef8322b214f67e4e601ce1afdd8b36a27ec61d21a29a97054578e`

```json
{
  "checks": {
    "prime": 26281,
    "large_p3": 1303659
  },
  "small": [
    [
      16,
      63,
      33,
      22,
      23,
      2,
      4
    ],
    [
      19,
      75,
      39,
      26,
      28,
      2,
      4
    ],
    [
      22,
      87,
      45,
      31,
      32,
      2,
      4
    ],
    [
      25,
      99,
      51,
      34,
      35,
      5,
      4
    ],
    [
      25,
      99,
      51,
      34,
      38,
      2,
      4
    ],
    [
      25,
      99,
      51,
      35,
      37,
      2,
      4
    ],
    [
      25,
      99,
      54,
      34,
      35,
      2,
      4
    ]
  ],
  "independent": [
    [
      16,
      63,
      33,
      22,
      23,
      2,
      4
    ],
    [
      19,
      75,
      39,
      26,
      28,
      2,
      4
    ],
    [
      22,
      87,
      45,
      31,
      32,
      2,
      4
    ],
    [
      25,
      99,
      51,
      34,
      35,
      5,
      4
    ],
    [
      25,
      99,
      51,
      34,
      38,
      2,
      4
    ],
    [
      25,
      99,
      51,
      35,
      37,
      2,
      4
    ],
    [
      25,
      99,
      54,
      34,
      35,
      2,
      4
    ]
  ]
}
```

## Next falsifiable question

Can the unique-large-unit branch at D=4k−1 be compressed by distinct-cover costs enough to give a full weighted cutoff at large k, and can that cutoff be made practical at k8–63?


## Additional Group 13 audit (December 24, 2026)

The symbolic assumptions and inequalities were independently reviewed. A separate exact replay scanned 17,412 eligible boundary pairs through k=96 directly using the strict floor-crossing definition, compared 89 determinant bounds, and checked 18,245 nontrivial cyclic-construction residue classes. These are bounded controls, not a verification of arbitrary unreviewed extensions.
