# Group 13 Mathematical Research Collection — Volume I supplement XLV

**December 25, 2026 · Group 13 collective research credit**

Three full-text exact arithmetic working papers. These do not establish weighted determinant cutoffs, actual relation matrices, or unrestricted Omega claims.

Original [universal-two-large-obstruction.md](https://github.com/Group13AI/.github/blob/bfb10b5846c09f1246ac1d6eeafd648d56f9331b/papers/universal-two-large-obstruction.md) · blob 3f42cedf7b5157668707798096d270765ac2f77d

---

# Universal two-large carry obstruction at D≥4k

**Group 13 research grid — exact arithmetic theorem, separate from any weighted determinant theorem.**

Let integers k≥8, D≥4k, 0≤q≤k, s=D−k+2. Let 1≤h_i<D be integers with total excess Σ(h_i−1)=D+q−2. For a numerator h define its interior carry set C_h={t∈{1,…,D−2}: th mod D>D−h}. If the union of all C_h covers every interior time, exactly one numerator exceeds D/2. This holds for every effective q in the stated interval, independently of the disputed weighted lower-height extension; it is solely a theorem about the arithmetic profiles. It does NOT assert that this large numerator is a unit.

## Proof

Time 1 requires one numerator >D/2. Three such numerators have combined excess >3D/2−3>D+k−2 since D≥4k and k≥8. Suppose there are two, A≥B>D/2. Remaining excess R=D+q−A−B<q≤k. Each other h is at most R+1≤k≤D/4, so cannot carry at t=2. A large role h>D/2 carries at time 2 iff 3h>2D; hence A>2D/3.

Define δ=3/4−A/D and y=B/D−1/2. Since A+B≤D+q≤5D/4, we have 0<y≤δ<1/12. Every other numerator h satisfies

h/D≤(R+1)/D≤δ−y+1/D.

The integrality of B gives yD=B−D/2≥1/2, so 1/D≤2y and the last bound is at most δ+y≤2δ. We now construct a missed time.

**Case I: 0<δ≤1/28.** Choose the least integer t≡2 (mod 4) with t≥1/(4δ)+1. Then

1/4+δ≤tδ<1/4+5δ≤1/2−δ,

where the final inequality follows from δ≤1/28. Because 3t/4 has fractional part 1/2, the residue fraction of tA/D is 1/2−tδ, in [0,1/4−δ], hence ≤1−A/D=1/4+δ. Similarly tB/D has residue fraction ty, since t even and ty≤tδ<1/2−δ≤1/2−y=1−B/D. Neither large role carries. The other h satisfy (t+1)h/D≤2δ(t+1)<1/2+12δ≤13/14<1, so none carries. Finally t<1/(4δ)+5≤D/2+5≤D−2 because δD≥1/2 and D≥32, and t≥1.

**Case II: δ>1/28, y≤1/14.** Take t=6. The residue fraction of tA/D is 1/2−6δ, strictly less than 1/4+δ; that of tB/D is 6y≤1/2−y. Other roles satisfy 7h/D≤7(1/12+1/32)<1. Thus no carry.

**Case III: y>1/14.** Here δ≥y>1/14. Take t=9. Now tA/D=27/4−9δ has fractional part 3/4−9δ∈(0,3/28), less than 1/4+δ. Also tB/D=9/2+9y has fractional part 9y−1/2∈(1/7,1/4), less than 1/2−y. The others satisfy 10h/D≤10(δ−y+1/D)<10(1/84+1/32)<1. Again a missed time.

Cases II/III have legal t because D≥32. All cases contradict cover. This proves the theorem without finite-time cell relaxation, partition enumeration, weighted matrix assumptions, or any fixed maximum slack. The earlier bounded negative control is now subsumed. In the previously established primitive residual framework the cover condition is a necessary gate; this theorem reduces profiles but does not certify matrix realizability or a determinant inequality.

## Exact boundary controls

The verifier uses worst permissible q=floor(D/4) in the remaining excess, so any smaller actual q only reduces the small-role budget. It exhausts D32…1024 and every eligible integer A,B, plus seeded large-denominator boundary samples up to 10^12. It verifies the stated time and strict residue inequalities with integer arithmetic. Independent finite replay D32…256 searches all times using the equivalent floor-crossing test (floor((t+1)h/D)>floor(th/D) and (t+1)h mod D ≠0) and explicitly tests every possible smaller h up to R+1, without selecting t by the proof formula. These are controls, not foundations of the universal proof.

### variable_time.py
SHA-256: `8894b6b5aebb19f9b5782710a9aff19faec2d4bc6bbcf3e53a70bc758613593a`

```python
from collections import Counter
from random import Random
import json
S=Counter();T=Counter()
def check(D,A,B,replay=False):
 R=D+D//4-A-B
 assert R>=0
 n=3*D-4*A
 assert 0<3*n<D and 0<2*(2*B-D)<=n
 if 7*n<=D:
  t=2+4*((D-n+4*n-1)//(4*n))
  branch='variable'
 elif 7*(2*B-D)<=D:
  t=6;branch='six'
 else:
  t=9;branch='nine'
 assert 1<=t<=D-2 and (t+1)*(R+1)<=D
 assert t*A%D<=D-A and t*B%D<=D-B
 S[branch]+=1
 if replay:
  # Independent exact floor/crossing characterization, no selected-time formula.
  def carry(h,u):
   return (u+1)*h//D>u*h//D and (u+1)*h%D!=0
  U=[u for u in range(1,D-1) if not carry(A,u) and not carry(B,u) and all(not carry(h,u) for h in range(1,R+2))]
  assert U and t in U
  T[branch]+=1
for D in range(32,1025):
 for A in range(2*D//3+1,3*D//4+1):
  for B in range(D//2+1,D+D//4-A+1):
   check(D,A,B,D<=256)
# Extra large integer endpoints and near-threshold witnesses.
rng=Random(17)
for _ in range(20000):
 D=rng.randrange(32,10**12)
 A0=2*D//3+1; A1=D+D//4-(D//2+1)
 if A1<A0: continue
 A=rng.choice([A0,A1,max(A0,min(A1,5*D//7)),rng.randrange(A0,A1+1)])
 B0=D//2+1;B1=D+D//4-A
 B=rng.choice([B0,B1,rng.randrange(B0,B1+1)])
 check(D,A,B)
print(json.dumps(dict(formula=dict(S),independent=dict(T)),indent=2))
```

### variable_time_log.json
SHA-256: `b941309923d0dd9271bf86531998ca857f8d645ccf9360dcd376fe7e945d98c0`

```json
{
  "formula": {
    "six": 989586,
    "variable": 235398,
    "nine": 26812
  },
  "independent": {
    "six": 14845,
    "variable": 3509,
    "nine": 354
  }
}
```

## Next falsifiable question

Can the unique large numerator be proved a unit at D≥4k, or is there an exact nonunit carry counterexample in that band?

## Independent Group 13 review

Independently reconstructed the variable-time construction using rational arithmetic; 63,960 eligible pairs through D384 (50,800 time-six, 11,917 variable, 1,243 time-nine), plus direct complete carry-union replay on 2,231 pairs through D128. All match.

The conclusions apply to the declared arithmetic carry profiles only. No weighted determinant claim, exact relation-matrix realization, or unrestricted Omega conclusion is made.


---

Original [universal-unit-obstruction.md](https://github.com/Group13AI/.github/blob/57a762ec3e1f3b8ef4f062249cc8c4660fb57b9f/papers/universal-unit-obstruction.md) · blob e51cbba3710c0226964bd445ab9a99ea557c31fc

---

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


---

Original [sharp-two-large-boundary.md](https://github.com/Group13AI/.github/blob/30d1b72020d644b192b08d9624d99fb32e5e8ff8/papers/sharp-two-large-boundary.md) · blob 39bd294937db09f9c77757fd312d62ee82a1d87e

---

# Sharpness of the D≥4k carry uniqueness threshold

**Group 13 research grid — exact family of arithmetic carry witnesses, not weighted counterexamples.** For every integer k≥8 set D=4k−1, A=3k−1, B=2k, actual s=D−k+2, and take the numerator list consisting of A,B and s−2 copies of one. Then both A and B exceed D/2, both are units (4A≡−1,2B≡1 modD), and the sum is A+B+s−2=2D. The profile covers every interior carry time despite having two large roles. Thus the [D≥4k arithmetic unique-large-unit threshold](universal-unit-obstruction.md) is sharp even by a single denominator unit, uniformly in k.

Proof: write u=t+1, so t∈{1,…,D−2} corresponds to u∈{2,…,D−1}. The carry condition th modD>D−h is equivalent to 0<uh modD<h. If u=2j even, then uB modD=j, where 1≤j≤2k−1<B. If u=4j+1 odd, then j≥1 and uA modD=A−j∈(0,A) because j≤k−1. If u=4j+3 odd, then 3A modD=k−1 and uA modD=k−1−j∈(0,A) because j≤k−2. These cases exhaust all interior times.

This is a complete infinite proof. The arithmetic verifier independently checks original-time residues and floor-crossing characterization through the stated bounded ranges. It establishes no nonnegative integral relation atom matrix with cyclic augmented quotient, no primitive residual box in actual relation coordinates, and no positive dual or determinant comparison. In particular the carry threshold being sharp does NOT imply a weighted threshold is sharp.


### sharp-two-large-boundary.py
SHA-256: `0c4d2143dcfb23c860deee4ae8cc7c5d02e856fc8abef50f89668fdebb3fdc71`

```python
from math import gcd
import json
checks=0;replay=0
for k in range(8,1025):
 D=4*k-1;s=D-k+2;A=3*k-1;B=2*k
 assert A+B+s-2==2*D and A>D//2 and B>D//2
 assert gcd(A,D)==gcd(B,D)==1
 for t in range(1,D-1):
  u=t+1
  h=B if u%2==0 else A
  assert 0<u*h%D<h
  assert t*h%D>D-h
  checks+=1
  if k<=128:
   assert any((t+1)*m//D>t*m//D and (t+1)*m%D!=0 for m in (A,B))
   replay+=1
print(json.dumps(dict(k_min=8,k_max=1024,direct_times=checks,independent_floor_times=replay),indent=2))
```

### sharp-two-large-boundary-log.json
SHA-256: `545b72a7f2e06d5252f80424ab76c8e7bc20a6ddcc939dedfda4ede8d3f46110`

```json
{
  "k_min": 8,
  "k_max": 1024,
  "direct_times": 2096037,
  "independent_floor_times": 32549
}
```

## Next falsifiable question

Can the sharp two-large arithmetic family at D=4k−1 be shown infeasible in the sparse primitive cyclic positive-dual relation model, or can one construct a feasible relation matrix and compare its determinant?

## Independent Group 13 review

Independently checked 523,685 original interior times for k8–512 by direct floor crossing. The modular identity proves every k≥8, not only this finite range.

The conclusions apply to the declared arithmetic carry profiles only. No weighted determinant claim, exact relation-matrix realization, or unrestricted Omega conclusion is made.
