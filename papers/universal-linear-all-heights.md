# Extension of the linear sparse determinant cutoff to every admissible numerator height

**Group 13 research grid — scope checked by root replay.** In the same primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom model with at most two nonzeros per column, let actual slack k≥1024, D=d+k≥49152k, s=d+2. Allow every admissible numerator sum H≤2D, not merely H=2D. The theorem is that all such relation matrices strictly exceed the explicit reference R1=Dd(d+1)²(2d−1)^(d−2). This manuscript supplies proof details and independent arithmetic controls for audit; it is separate from the top-height linear theorem. No unrestricted support, smaller k or private-target claim.

## 1. Separate the actual and effective slack

Write H=2D−r. The height upper bound follows from Σf≥d, f_h=1−h/D. Interior carry-cover necessity gives H−Σgcd(h,D)≥D−2. Since s=D−k+2, set G=Σ(gcd(h,D)−1) and q=k−r. Then

0≤r≤k,  q≥0,  q−G≥0,
total excess H−s=D+q−2,
carry overlap q−G.

Thus the *effective* carry slack is q, not actual k. At D≥12k≥12q the unique-large-unit proof from the top theorem runs with q replacing k (if q=0, gcd excess zero and two large roles exceed the budget). It gives B=D−a, a unit, a<D/2, all other roles≤D/2. Shift I=(0,a) as before. Remaining excess a+q−1 and total spill ≤q. The general unit/nonunit spill, contained-divisor, zero-map and positive-association proofs depend only on these budgets, so apply unchanged with q. In particular if q=0 no spills occur, hence either a=1 or the residue-one point forces a contained role h=a. When a=1, an ordinary role is present because #nonordinary small roles≤q and actual s≫q.

Actual support never changes to D−q+2. If a complementary pair occurs, extras partition q, with ℓ extras, then ordinary count is s−2−ℓ=D−k−ℓ (not D−q−ℓ). Summing numerator values gives D+(q+ℓ)+(D−k−ℓ)=2D−r. If no a occurs, small nonordinary excess a+q−1 with ℓ entries, ordinary count s−1−ℓ=D−k+1−ℓ. Again sum is 2D−r. All arguments apply only profiles whose actual count fits. This distinction is essential.

## 2. Marked B row, graph, product and comparison use actual support

Positive class j=2 gives δ_B=a, δ_h=−h for small h≤D/2 regardless of H. Its distinct primitive-box rejection yields aW_B≥D+Σ h W_h; no small role strict there. Each of the s−1 small roles has a distinct strict witness by pair sums, so match B to the unique remaining row, not necessarily strict B. Matched affine B row D/a+Σ(h/a)W, small m row D/m+Σ((D−h)/m)W. The cycle product containing B telescopes as in top theorem, with total slope≥1; all small cycles likewise. The explicit attached-cycle payment proof and pure cycle factor from top theorem therefore applies without change. Rank b=2+min_p E_p from augmented cyclic quotient and balanced A h divisible by D is independent of H; bound exceptional counts using the effective excess q.

Assign baseline 2D/a to B and 2D/h to small roles. P=∏small h. Group B alone gives child factor≥1/2; others now sum H−B=D+a−r≤D+a≤3D/2, child product≥1/4. Terminals, B penalty, pure cycles and t+c≤b give L≥(2D)^s/(16aP2^b). Since *actual* s=d+2=D−k+2,

L/R1≥(1+δ)^(D−k−2)/(aP2^b), δ=(2k+1)/(2D−2k−1)≥k/D.

Use actual k (not q) in the exact first-six binomial proof from top theorem: D≥49152k implies (1+δ)^(D−k−2)>(27/10)^k.

## 3. Noncomplementary cases

If no a but h0=ja, j≥2, then h0≤a+q, hence a≤q≤k. Other small excess≤q−a. Therefore P≤h0·2^(a+q−h0)≤2^q≤2^k. Full prime power≥9 gives b≤3+floor(q/8)≤3+floor(k/8). Same exact scalar bound >(27/10)^k/[k 2^(9k/8+3)]>1.

If no small numerator multiple a, the zero-map residue proof uses only small excess and gcd/spill budgets: Σ_spilling h≤6q, nonzero-map contributions ≤12aq/D. Assume a≥k/4. Distinct zero-map divisor g≥2 have total excess ≤a+q−1, N≤sqrt(2(a+q)). Include g=1 at most once. Thus Σg/a≤1+q/a+N/a≤5+sqrt(10/a)<6 (k≥1024,a≥256). Positive association leaves uncovered fraction>1/4096, so D<49152q≤49152k, contradiction. Consequently a<k/4. Now P≤2^(a+q−1)≤2^(5k/4), b≤2+floor((a+q−1)/8)≤2+5k/32. Ratio >(27/10)^k/[k2^(45k/32)]>1 by same exact top scalar checks. No use of a symbolic carry classification at a linear denominator.

## 4. Complementary cases at moderate and arbitrarily large D

If a occurs, extras have total q units. P≤a 2^q and b≤2+floor(q/8) (a,B units). At D<2(k+1)², a<(k+1)² and marked B ratio >(27/10)^k/[(k+1)^4 2^(9k/8+2)]>1. This uses actual k in the polynomial cap.

At D≥2(k+1)², we cannot simply cite the previous complementary *top-height* theorem because H is lower. Instead repeat its row reductions using effective extras ≤q+1≤k+1 and actual denominator and support:

**Small complement** a≤max extra≤q+1. Signed inverse B coefficient g_h=(h a⁻¹ mod D)=(h+uD)/a, 0≤u<a, is upper-safe g_h≤D−h since D≥(a+1)h. Also ag_h≥h and Bg_h≥D−h (g=1 iff h=a). Its negative-class rejecting row is strict B: W_B≥D+Σg_hN_h and x_i≤aW_B/D+B(W_B−D)/D<W_B, and ag_h≥h prevents simultaneous small strictness. Thus strong B, ordinary strong, small a if >1 weak, extras weak. Only subunit slope a/m when weak m receives B; next recipient weak v has slope (D−m)/v≥m/a at D≥m(1+v/a), ordinary also suffices, B has g_m≥m/a. Hence paid cycles and rank bound. Small-role scale P≤a2^q≤(k+1)2^k; B now strong not marked, product denominator≤8 P2^b (child groups complement sum D, rest D−r≤D, only B exceptional half). This is at least as good as the comparison using denominator16 P2^b.

**Generic safe complement** both complementary units >max extra (take max empty extras=0), direct inverse classes upper-safe. Strong complement rows parent-safe since opposite complement >every extra, opposite residue1, all other slopes≥1. Ordinary strong, extras weak. Scale P≤2^q≤2^k. Group complementary pair sum D, rest D−r≤D, child product≥1/4, two complement halves, giving L≥(2D)^s/(16P2^b). If q=0 this includes a=1 as ordinary strong and no extras.

**Generic inverse failure** select failing H and extra m, α=mH⁻¹ mod D with 2≤α<m (H>m), αH=pD+m. Positive class j=1−α mod D has upper differences δ_H=m, δ_K=−m and δ_h=αh−D for small roles, K=D−H. Since D≥2(k+1)², H/m≥2 and D−αh≥D/2, so any rejecting row is strict H by multiplying the positive-class inequality by H/m. K inverse coefficient g_h=[(t h mod m)D+αh]/m, mH⁻¹=tD+α, upper-safe from D≥(m+α)h; parent safety as above. H marked intercept D/m, slopes≥1, K strong, extras weak, ordinary strong. Scale extra product times m≤(k+1)2^k. Both H and K half, groups sum D and D−r, hence L≥(2D)^s/(16mP2^b). This proof uses only max extra≤k+1 and height-independent primitivity and strict matching; no step requires H=2D.

Throughout these three large-D branches b≤2+floor(q/8)≤2+floor(k/8) from exempt complementary units. The largest effective P scale ≤(k+1)2^k. Actual s=d+2 yields same ratio >(27/10)^k/[(k+1)2^(9k/8+2)]≥(27/10)^k/[k2^(9k/8+3)]>1. Thus the proposed extension covers all admissible r, not solely fixed deficits.

## 5. Exact independent controls and limitations

Construct finite complementary and parametric noncomplementary carry covers of all effective heights q≤k for k1…8 and D in [12k,12k+8]. Independently direct carry masks, support, H, gcd and spill budgets: 40,642 profiles checked, 26,544 with positive deficit. Separately construct 36 large-D complementary lower-height arithmetic profiles over k1024,2048,30000, including 12 generic safe, 12 small complement, 12 genuine inverse failures; 405 near inverse checks,401 small inverse checks and exact group-product comparisons pass. These are carry and arithmetic controls, not realized feasible relation matrices. The proof depends on prior strict witness, primitive signed/positive class and carry necessities in the declared model. Root replay and effective-versus-actual slack review completed; no external peer review claimed.

### replay.py

SHA-256: `3a0504dec38d6e1b4804e289f28a070ff420fc0e8d73ef1cc599ec90660d02be`

```python
import math,json,collections,random
from fractions import Fraction as F
S=collections.Counter();rng=random.Random(131024)
def parts(n,lo=1):
 if n==0:yield ();return
 for j in range(lo,n+1):
  for q in parts(n-j,j):yield(j,)+q
# Finite constructed carry profiles of every deficit, independent original masks.
for k in range(1,9):
 for D in range(12*k,12*k+9):
  masks=[sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(D)]
  for q in range(k+1):
   r=k-q;s=D-k+2;T=(1<<(D-1))-2
   for a in range(1,D//2):
    if math.gcd(a,D)!=1:continue
    B=D-a
    C=[tuple(v+1 for v in p)+(a,) for p in parts(q)]
    if 2<=a<=q:
     C.extend(tuple(v+1 for v in p) for p in parts(a+q-1) if a not in tuple(v+1 for v in p) and any((v+1)%a==0 for v in p))
    for E in C:
     h=[B,*E];n=s-len(h)
     if n<0 or max(E,default=1)>=D or any(v>D//2 for v in E):continue
     h +=[1]*n
     assert sum(h)==2*D-r
     M=0
     for v in h:M|=masks[v]
     assert M==T
     G=sum(math.gcd(D,v)-1 for v in h)
     assert sum(masks[v].bit_count() for v in h)-(D-2)==q-G
     assert sum((masks[v]&~masks[a]).bit_count() for v in h if v!=B)<=q
     S['constructed_deficit_profiles']+=1
     S['positive_deficit']+=bool(r)
# Large denominator generic safe, near and small complementary rows with lower H, exact signed classes.
for k in [1024,2048,30000]:
 for j in range(12):
  q=rng.randrange(1,k);r=k-q;E=[];rem=q
  while rem:
   v=rng.randrange(1,min(rem,50)+1);E.append(v+1);rem-=v
  base=max(49152*k,2*(k+1)**2)
  if j%3==0:
   # Genuine inverse failure, using r0 H=p D+m with p=1.
   m=next((v for v in E if v>=3),None)
   if m is None:continue
   r0=m-1;H=(base+m+r0-1)//r0
   while math.gcd(H,m)>1:H+=1
   D=r0*H-m;J=D-H;a=H
   assert D>=base and min(H,J)>max(E) and m*pow(H,-1,D)%D==r0
   delta=lambda h:((r0-1)*h)%D-(D-h)
   assert delta(H)==m and delta(J)==-m
   for h in {1,*E}:
    assert delta(h)==r0*h-D and F(H,m)*(-delta(h))>=D-h
    assert 1<=(-h*pow(J,-1,D))%D<=D-h
    S['near_inverse_checks']+=1
  elif j%3==1:
   D=base+1;a=next(a for a in range(2,min(E)+1) if math.gcd(a,D)==1) if min(E)>2 else 1
   B=D-a
   for h in {1,a,*E}:
    g=h*pow(a,-1,D)%D
    assert 1<=g<=D-h and a*g>=h
    S['small_inverse_checks']+=1
  else:
   D=base+1
   a=next(a for a in range(max(E)+1,10000) if math.gcd(a,D)==1 and all((-h*pow(A,-1,D))%D<=D-h for h in E for A in (a,D-a)))
   assert min(a,D-a)>max(E)
   S['generic_profiles']+=1
  s=D-k+2;ordinary=s-2-len(E)
  assert ordinary>=0 and D+sum(E)+ordinary==2*D-r
  # Group product Bernoulli bound: remaining numerators sum D-r.
  assert F(1,2)*(1-F(D-r,2*D))>=F(1,4)
  S['large_lower_profiles']+=1
print(json.dumps(dict(stats=dict(S)),indent=2))

```

### replay_log.json

SHA-256: `0e9e72426fc50fbfb4d1541492bc1c4941ce6a222f631b74e79c3e8cc231df4d`

```json
{
  "stats": {
    "constructed_deficit_profiles": 40642,
    "positive_deficit": 26544,
    "near_inverse_checks": 405,
    "large_lower_profiles": 36,
    "small_inverse_checks": 401,
    "generic_profiles": 12
  }
}

```

## Next falsifiable question

Can the large linear constant 49152 be reduced to a practical absolute bound, while keeping the proof uniform across all effective deficits and no inverse assumptions?

Evidence required: sharper uncovered fraction or sharper product P exponent, an exact marked-row cycle payment comparison with improved binomial constants, and genuine negative cases where each proposed tighter scalar criterion fails. Next action: optimize the carry-to-product tradeoff instead of separately bounding a/k and P, using the modular nonzero coverage lower bound on total excess of spilling roles.


## Related proof dependencies and root receipt

[Universal top linear cutoff](universal-top-linear-weighted-cutoff.md).

Root reran 40,642 carry profiles, 26,544 positive-deficit cases, 36 large complementary profiles and 806 inverse checks, and checked actual-support versus effective-slack algebra.
