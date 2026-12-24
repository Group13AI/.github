# Unmatched strict-witness branch at D7: exact weighted obstruction

**Group 13 mathematical research grid.** Scope D=7=d+4, s=5, top profile h=(3,4,5,1,1); primitive integral balanced residual x=A f, f=(D−h)/D, augmented cyclic quotient, positive dual, nonnegative relation atom columns supported on at most two rows. We **do not assume strict witness matching**. This note excludes every matrix in this profile for which strict matching fails. The already matched finite cases are separate. No higher-support or global claim.

## Signed class forces a support matching with one nonstrict diagonal

Write E3,F4,B5, ordinary O. Strict witnesses can overlap only B/E or B/F. If strict matching fails, every B strict witness overlaps E or F and all overlapping partners reachable in the strict Hall component have no alternate strict row outside that component (otherwise augment). E,F,O pairwise disjoint. Signed class j3 has numerator coordinates λ_E=5,λ_F=2,λ_B=−1,λ_O=4; upper differences +1,−1,−3,−2. On a nonwitness E row of weight M, x≥M implies other contributions numerator≥3M; all other negative differences at least 1/3 of their f numerators, so upper-safe. On E/B shared strict row, strict B gives M<5N/4 (B weight N), so upper safe. On any shared E or F strict row y≥0 because N<3M/2 or N<2M respectively. Negative elsewhere containing B weight W implies W≥7+5W_E+2W_F+4W_O, x≤2W/7+(3/2)(W−7)/7<W, strict B not shared with E/F (O cannot overlap B). Thus if E is reachable in failed Hall component, all its strict witnesses must share B (otherwise augment), candidate upper-safe everywhere and alternative B witness contradiction. Therefore only F reachable. B and F must have unique common strict row r; E and both O strict at disjoint other rows.

Signed class j6 numerator λ_E=3,λ_F=4,λ_B=−2,λ_O=1; upper differences −1,+1,−4,−5. Other F nonwitness rows x≥F weight M imply other numerator contributions≥4M, and all deficits≥1/4 of other f numerators, so upper-safe. Shared F/B row upper by strict B `5N≥7+3M+...`, hence M<5N/3. Thus this signed class universally ≤x. It is integral, distinct from 0 and x, so primitive forces negative somewhere. At every strict E row, strict inequality `3M≥7+2W_B+...` makes signed y positive; F row similarly `4M≥7+2W_B+...`, and ordinary strict `M≥7+2W_B+...` also. Therefore negative occurs on a row s with no strict witness. There must be exactly one such row, since four distinct strict rows already accounted for; in particular each other strict column has unique strict row. B has positive coefficient N at s, so match B to s, F to r, remaining columns to their strict rows. This is a valid support matching with exactly one nonstrict diagonal. At B row negativity gives

`2 B_B≥7+3W_E+4W_F+W_O`.

Return to signed j3. It cannot be upper-safe everywhere or preceding alternative witness contradicts failed matching. Its only possible upper failure is E's unique strict row, giving by integrality

`B_E≥7+W_F+3W_B+2W_O`.

F and O strict yield usual affine bounds `[7+Σ(7−k)W]/4` and `7+Σ(7−k)W` respectively. For all matched rows leaf cost7 by integral congruence. Thus exact affine costs in verifier, despite B row not strict.

## Weighted cycle reduction with nonstrict matched diagonal

Functional graph still valid: one nonzero offdiagonal per column by support≤2. All h units modulo7, row congruence and rank budget sum max(1,leaves)≤2 as usual. Even cycle slope products need not individually exceed1, but full cycle product must. Exact enumeration of all 73 ordered distinct-role even cycles (length2,4, ordinary repeated allowed) gives min slope product1. Positive affine intercepts imply any deletion slope times all competing diagonal/weight ratios exceeds1, paying negative cancellation when even cycle cut. Odd cycles have positive sign and need no cancellation compensation. At attached cycle retain attached child, other discarded weights positive; at bare strong cycle cut to leaf7 using strong affine bound (E or O); split branches retaining child, lower all remaining weights to unit. This results in one/two arithmetic path lower, except pure weak B-F cycle where opposing slope product exactly1 and intercepts positive make determinant factor monotone, lower at unit weights. Other component contains strong E/O and cuts to one path. Exact comparison over all role orders and path boundaries: min path3528, pure B-F factor times remainder63063/8, both strictly > reference1680. Hence unmatched strict Hall branch excluded, without claiming strict matching for this profile.

## Exact verifier and receipt

### `unmatched.py`

```python
import itertools,math,json
from fractions import Fraction as F
h=[1,1,3,4,5];D=7;d=3
ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
def slope(i,k):
 if i==1:return F(D-k)
 if i==3:return F({1:2,4:1,5:3}[k])
 if i==4:return F(D-k,4)
 return F({1:1,3:3,4:4}[k],2)
def c(i,k):
 if not k:return F(D)
 return slope(i,k)+F(D,4 if i==4 else 2 if i==5 else 1)
cycle=[]
for n in (2,4):
 for q in set(itertools.permutations(h,n)):
  z=math.prod(slope(i,k) for i,k in zip(q,q[1:]+q[:1]));assert z>=1;cycle.append((z,q))
z=min((math.prod(c(v,0 if i==len(q)-1 or i+1==cut else q[i+1]) for i,v in enumerate(q)),q,cut) for q in set(itertools.permutations(h)) for cut in range(1,len(h)+1))
p=(c(4,5)*c(5,4)-1)*min(math.prod(c(v,0 if i==2 else q[i+1]) for i,v in enumerate(q)) for q in set(itertools.permutations([1,1,3])))
assert z[0]>ref and p>ref
print(json.dumps({'even_cycles':len(cycle),'min_even_slope_product':str(min(cycle)[0]),'path':str(z[0]),'path_witness':z[1:],'pure':str(p),'ref':ref},indent=2))

```

### `unmatched_log.json`

```json
{
  "even_cycles": 73,
  "min_even_slope_product": "1",
  "path": "3528",
  "path_witness": [
    [
      1,
      3,
      4,
      5,
      1
    ],
    1
  ],
  "pure": "63063/8",
  "ref": 1680
}

```
