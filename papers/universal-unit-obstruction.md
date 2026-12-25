# Unique-large unit carry theorem at D≥4k

**Group 13 research grid — arithmetic theorem only.** For integers k≥8,D≥4k,0≤q≤k,s=D−k+2 and 1≤h_i<D with Σ(h_i−1)=D+q−2, assume interior times C_h={t=1,…,D−2: th mod D>D−h} are covered by the union. Then precisely one numerator B>D/2 exists and gcd(B,D)=1. The companion [two-large obstruction](universal-two-large-obstruction.md) proves uniqueness. This further rules out every nonunit large numerator, including all effective lower q; no determinant inequality or actual relation matrix realization is implied.

## 1. Prime p≥5

For any numerator h, exactly h−gcd(h,D) interior times carry (count positive residues 0<((t+1)h mod D)<h). Thus cover yields G=Σ(gcd(h,D)−1)≤q. Suppose p prime divides gcd(B,D). Then p≤q+1≤k+1. The p−1 times jD/p,1≤j<p, are interior, and B covers none. For p=2, every smaller h≤D/2 has residue at most D/2, so the midpoint is uncovered.

For p≥5 a small h covers strictly fewer than ph/D of these p−1 times: if p∣h it covers none; otherwise its residues permute jD/p, and the number of integers j with p−ph/D<j<p is strictly smaller than ph/D. Select at most p−1 distinct covering roles (one per time, deduplicated). Their sum exceeds (p−1)D/p. Since D and B are multiples of p and B>D/2, B≥D/2+p/2. Including B and deducting at most p roles, total excess strictly exceeds

D(1/2+(p−1)/p)−p/2.

This exceeds D+k−2 whenever D(1/2−1/p)−p/2−k+2≥0. At D≥4k its lower bound is f(p)=k+2−p/2−4k/p. This is concave, so minimum on [5,k+1] is at an endpoint. f(5)=k/5−1/2>0; f(k+1)=k/2+3/2−4k/(k+1)>0 for k≥8. Contradiction.

## 2. Prime p=3

At D/3 and 2D/3, B contributes no carry. For h≤D/2, the only possible carrying residue is 2D/3, requiring h>D/3. A role covers at most one of the two times, so choose two distinct roles A,C>D/3, with residues 1 and 2 mod3 respectively (in either order). Write B/D=1/2+y, A/D=1/3+x, C/D=1/3+z. All deviations positive. Other roles have total excess R=D+q+1−B−A−C, giving

y+x+z+R/D≤1/12+1/D.

If D≥84, right side ≤2/21. If y≤1/14, take time6. Fractional residues are 6y,6x,6z (all <1). First ≤1/2−y, others <2/3−x and 2/3−z since x,z<2/21. Every remaining role h/D≤R/D+1/D≤1/12+2/D≤3/28, so 7h/D<1. Time6 uncovered.

If y>1/14, take time9. Then x+z+R/D<1/42. B residue fraction is 9y−1/2∈(1/7,5/14], lying below 1/2−y≥17/42. A,C residues are 9x,9z<3/14, below their corresponding thresholds. For all remaining roles h/D≤R/D+1/D<1/42+1/84=1/28, so 10h/D<1. Time9 uncovered.

It remains D33…81 divisible3 (D≥32). Use worst q=floor(D/4), and enumerate B multiples of3 in (D/2,D), A,C in (D/3,D/2] with A≤C and complementary residues, retaining R_max=D+floor(D/4)+1−B−A−C≥0. Exactly ten triples occur (complete table in receipt). All miss time4 even allowing every remaining individual h≤R_max+1. The finite check is independently replayed by direct floor-crossing coverage at D/3,2D/3 over all small A,C before inspecting the missing times, rather than assuming residue restrictions. All ten tuples and first missing times match. This closes p3; every prime divisor is excluded.

## Provenance and scope

Exact verifier checks 94,230 prime inequalities (k8…1024), 318,294 larger triples (D84…1023 divisible3) against the symbolic time formula, and all ten small triples with independent exact replay. Larger controls are not a universal induction. The finite ten-triple case is a complete necessary arithmetic enumeration, independent of relation-atom realization. All effective q≤k included by worst-budget relaxation. The theorem benefits subsequent carry analyses, but the previously proved/proposed weighted cutoffs remain separate and no weighted result below D≥6k+7 for k8…63 follows from uniqueness alone.

### unit_replay.py
SHA-256: `68378117fa4510fe336ba198d3c6977c548d8fd8d21a1312f6552bba1cdd2db2`

```python
from collections import Counter
from fractions import Fraction as F
from math import isqrt
import json
S=Counter();small=[]
# Endpoint reduction and integer prime checks (not needed as induction).
for k in range(8,1025):
 for p in range(5,k+2):
  if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
  assert F(k+2)-F(p,2)-F(4*k,p)>0
  S['prime']+=1
def carry(h,t,D):
 return t*h%D>D-h
def alternate(h,t,D):
 return (t+1)*h//D>t*h//D and (t+1)*h%D!=0
def check(D,B,A,C):
 R=D+D//4+1-B-A-C
 if R<0:return
 assert A>D//3 and C>D//3 and B>D//2
 if D<84:
  T=[t for t in range(1,D-1) if not any(carry(h,t,D) for h in (B,A,C,*range(1,R+2)))]
  assert T
  small.append([D,B,A,C,R,T[0]])
  S['small']+=1
 else:
  t=6 if 7*(2*B-D)<=D else 9
  assert all(not carry(h,t,D) for h in (B,A,C))
  assert (t+1)*(R+1)<=D
  S['large_formula']+=1
for D in range(33,1025,3):
 for B in range(3*(D//6+1),min(D,D+D//4+1-2*(D//3+1))+1,3):
  for A in range(D//3+1,D//2+1):
   for C in range(A,min(D//2,D+D//4+1-B-A)+1):
    if A%3+C%3==3:check(D,B,A,C)
# Independent all-triples inventory for small D; classify by actual coverage at D/3,2D/3.
replayed=[]
for D in range(33,84,3):
 for B in range(D//2+1,D):
  if any(alternate(B,t,D) for t in (D//3,2*D//3)):continue
  if B%3:continue
  for A in range(1,D//2+1):
   for C in range(A,D//2+1):
    R=D+D//4+1-B-A-C
    if R<0:continue
    if not all(alternate(A,t,D) or alternate(C,t,D) for t in (D//3,2*D//3)):continue
    T=[t for t in range(1,D-1) if all(not alternate(h,t,D) for h in (B,A,C,*range(1,R+2)))]
    assert T
    replayed.append([D,B,A,C,R,T[0]])
assert sorted(replayed)==sorted(small)
print(json.dumps(dict(checks=dict(S),small=small,independent=replayed),indent=2))
```

### unit_replay_log.json
SHA-256: `571c832e37f1adc736fb65543088484f16a067a73afbd89c0ce381327d4e0a74`

```json
{
  "checks": {
    "prime": 94230,
    "small": 10,
    "large_formula": 318294
  },
  "small": [
    [
      45,
      24,
      16,
      17,
      0,
      4
    ],
    [
      57,
      30,
      20,
      22,
      0,
      4
    ],
    [
      63,
      33,
      22,
      23,
      1,
      4
    ],
    [
      69,
      36,
      25,
      26,
      0,
      4
    ],
    [
      72,
      39,
      25,
      26,
      1,
      4
    ],
    [
      75,
      39,
      26,
      28,
      1,
      4
    ],
    [
      81,
      42,
      28,
      29,
      3,
      4
    ],
    [
      81,
      42,
      28,
      32,
      0,
      4
    ],
    [
      81,
      42,
      29,
      31,
      0,
      4
    ],
    [
      81,
      45,
      28,
      29,
      0,
      4
    ]
  ],
  "independent": [
    [
      45,
      24,
      16,
      17,
      0,
      4
    ],
    [
      57,
      30,
      20,
      22,
      0,
      4
    ],
    [
      63,
      33,
      22,
      23,
      1,
      4
    ],
    [
      69,
      36,
      25,
      26,
      0,
      4
    ],
    [
      72,
      39,
      25,
      26,
      1,
      4
    ],
    [
      75,
      39,
      26,
      28,
      1,
      4
    ],
    [
      81,
      42,
      28,
      29,
      3,
      4
    ],
    [
      81,
      42,
      28,
      32,
      0,
      4
    ],
    [
      81,
      42,
      29,
      31,
      0,
      4
    ],
    [
      81,
      45,
      28,
      29,
      0,
      4
    ]
  ]
}
```

## Next falsifiable question

Does the new unique-unit threshold D≥4k allow the previously proposed asymptotic weighted comparison to R1 to reach D≥4k at k≥2^20, using exact reference growth rather than a coarse quadratic logarithmic truncation?

## Independent Group 13 review

Independently enumerated all ten small p=3 triples using floor-crossing rather than residue-type restrictions; every first missing time is 4. Verified the carry-cardinality formula over 8,128 (h,D) pairs through D128. Prime endpoint and symbolic D≥84 inequalities checked algebraically.

The conclusions apply to the declared arithmetic carry profiles only. No weighted determinant claim, exact relation-matrix realization, or unrestricted Omega conclusion is made.
