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
